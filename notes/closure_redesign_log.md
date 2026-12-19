# Closure redesign log (wall heat-transfer closure for 1-D HEM chilldown)

Goal: a closure that reproduces the measured wall-temperature histories (shape and timing) of all good data, with few
physically meaningful constants fitted across all good data at once (LODO-checked). Starting point: c13
(notes/model_development_log.md). Format: hypothesis -> change -> numbers -> decision (negative results kept).

Tools (all in `analysis/redesign/`):
* `db.py` - data-implied database: per good station, lumped-wall q'' = m''_w c_w(T)(-dT/dt) + q_par(T) (NIST c_w; SS316
  uses the SS304 fit), T_sat reference of the case, and the local HEM state (P, T_f, x_e, rho, G linear between inlet
  and outlet flow) of a stored reference run (c13, dev resolution; KAIST with the constant mean BC) -> `out/db.pkl`
* `props.py` - CoolProp tables (sat./superheated vapour) for vectorised a-priori evaluation
* `apriori.py` - adds properties / groups / branch masks (`out/dba.pkl`), group scatter plots
* `plot_curves.py` - q'' vs T_w - T_sat per data set, data vs reference model (`figs/curves_q_*.png`)
* `trace_apriori.py` - closure variants evaluated at the DATA wall temperature and the reference-run state, as q''(t)
  traces against the data (`figs/trace_<set>_<variants>.png`)
* `cand.py` - candidate film-branch laws vs data-implied h (median ratio / log-RMS per data set)

Coarse design resolution added to `ofchill/devset.py` (`--res coarse`; `coarse2` = N doubled): UF/F2/Darr N10 dt0.1,
KAIST N14 dt0.25, GRC-H2 / CH4O2 N12 dt0.1, NBS N15 dt 0.5 (LH2) / 2.0 (LN2).

## Step 1 - data-implied boiling curves (no simulations)

Smoothing window for dT/dt: UF 0.5 s, F2/Darr/GRC-H2 1 s, CH4O2 1.5 s, KAIST 5 s, NBS (PCHIP of the hand-digitized
points) 2 s (LH2) / 8 s (LN2). Plots: `analysis/redesign/figs/curves_q_<set>.png`, `curves_h_<set>.png`.

Findings (q'' vs T_w - T_sat):
* **N2 / Ar / O2 (UF, Darr, F2, KAIST)**: classical reverse boiling curve - film branch with h_sat roughly constant along
  the trace (UF 30-300 W/m2K rising with G; KAIST 20-100), a sharp knee (UF/Darr: dT 40-50 K, T 120-130 K; KAIST: dT
  45-55 K, T_knee LN2 ~138 K, LAr ~150 K, LOX ~165 K), transition peak 25-35 kW/m2 (KAIST) / 30-100 kW/m2 (UF), nucleate
  tail.
* **LH2 (GRC-H2, NBS)**: NO knee: q'' ~ dT^(1.0-1.3) smoothly from dT 230 K down to ~10 K, i.e. h_sat nearly constant
  over the whole trace (GRC-H2: 150-250 at G ~50, 500-900 at G 70-250); the wall reaches T_sat + 5-10 K without a
  transition peak. h rises slightly as T_w falls (3b SD17: 330 -> 970 W/m2K from 243 K to 65 K).
* **LCH4 (GRC-CH4O2 T10)**: three phases at st2: (i) 0-12 s slow (h_sat 35-80; warm vapour), (ii) 12-22 s fast cooling
  250 -> 190 K with h_sat 380-490, (iii) knee at ~185 K (st2) / ~180 K (st4), q peak 120 / 55 kW/m2, then nucleate.
* KAIST full histories with measured fluid T: at A the centre-line fluid is at T_sat from t ~ 10 s; at B the measured
  vapour is 20-45 K COLDER than the c13 HEM vapour from t ~ 90 s (e.g. LN2 6, t = 140 s: 167 vs 197 K) - the HEM puts
  too much of the wall heat into the vapour upstream of B (or the vapour carries droplets that keep it cold).
  With the measured T_f, h_f = q''/(T_w - T_f) at B is 110-155 W/m2K, the level of vapour Dittus-Boelter at G.

A-priori film-branch check (`cand.py`; T_w > knee + 8 K, two-phase HEM nodes, data/law median ratio / log-RMS):

| set | c13 film law (Pe_l^1/3, u_l = G(1-x)/rho_l) | DB(G, sat. vap.) x Taylor | DB(G x) x Taylor | Jin Eq. 28 (Re_m) |
|---|---|---|---|---|
| UF | 0.91 / 0.37 | 0.34 / 1.11 | 4.4 / 1.6 | 7.1 / 2.0 |
| Darr | 1.17 / 0.25 | 0.37 / 0.99 | 8.9 / 2.6 | 11.8 / 2.5 |
| F2 | 0.78 / 0.36 | 0.22 / 1.45 | 2.7 / 1.2 | 4.2 / 1.6 |
| KAIST | 0.99 / 0.49 | 0.65 / 0.57 | 1.12 / 0.96 | 2.5 / 1.2 |
| GRC-H2 | 1.10 / 0.47 | 0.67 / 0.52 | 4.4 / 1.9 | 5.2 / 1.8 |
| GRC-CH4O2 | 2.36 / 1.11 | 0.62 / 1.16 | 2.5 / 1.1 | 6.8 / 1.9 |
| NBS-LN2 | 1.81 / 0.84 | 0.47 / 1.21 | 0.64 / 1.5 | 1.75 / 1.3 |

At the data wall temperature and the c13 HEM state the c13 film law is already within ~10-20 % on average for UF,
Darr, KAIST and GRC-H2; methane needs ~2.4x more. Jin's Re_m law (fitted to KAIST in his model) is 2.5-12x too small at
the low HEM qualities of the c13 runs. Trace comparison at data T_w (`figs/trace_*_c13.png`): UF matches; KAIST A
matches within the flow-noise of the data, KAIST B is under-predicted from ~100 s because the HEM vapour at B is too hot;
GRC-H2 closure peaks at the first second (vapour node at hot wall) whereas the data q'' rises over 2-3 s; CH4O2 st2:
the c13 state has liquid (x 0.13) at 2.8 m already at t = 4 s whereas the data show vapour cooling until ~12 s.
=> most of c13's shape error is in the COUPLING (state the closure sees, front propagation), not in the film-law
magnitude at given state.

## Step 2a - first simulations of the comparison closures and a minimal universal law (coarse)

Coarse baseline c13 (`results_dev/c13/summary_coarse.md`): tier-1 J 0.645 (dev 0.647), tier-2 1.18. Coarse reproduces
the dev histories closely for KAIST/GRC/NBS (UF coarse is N20 dt0.1 after a first N10 trial that changed UF t_cd by
~5 %; N10 discarded).

* **Jin (2019) set** (`jin2019`, Eqs. 12-14 sign-corrected, Eq. 27-29 as printed; liquid DB below T_sat): fails in our
  HEM (KAIST J 5.0, UF 5.2, GRC-H2 4.8): Re_m = Re_v (x + (1-x) rho_v/rho_l) makes the film h ~2 W/m2K at x ~ 0, so the
  inlet region never cools (KAIST A: 290 -> 235 K in 230 s; data quench at 130 s). Jin's own Fig. 4-4 agreement must
  rest on something not stated in the thesis (inlet state / property choice). Negative result; kept as comparison row.
* **Darr-Hartwig LH2 set** (OpenFLUME named `darrHartwig`): GRC-H2 3b J 0.79 (rms 24 K; both stations linear,
  SD17 2.5 s late), but far outside its envelope for N2/Ar/O2 (KAIST J 5.1, UF 3.3: K = 5.26e-5 Re_l + 0.11 gives
  K < 1 for the dense cryogens -> huge non-equilibrium vapour temperature, q -> 0) and CH4 1.13.
* **c14r** (new builder `make_closure14`, film='renew'): ONE x-independent film-boiling law h = C_r sqrt(k_v cp_v G/D)
  (saturated-vapour properties; surface renewal of the near-wall vapour at the full mass flux, Nu = C_r Pe_v^1/2),
  C_r = 0.30, no stratification / gravity term / DB(Gx) floor; rest as c13. KAIST tier-1 J 0.57 -> 0.57 with station
  rms 19.3 -> 12.6 K (A now on time: LN2 6 A 120 vs data 129 s), KAIST tier 2 0.73 -> 0.44; UF worse (1.21: no low-g
  distinction); GRC-H2 3b much worse (SD17 t_cd 19 vs 10.5 s: renewal h ~350 W/m2K where 3b needs 700-1000).
  The KAIST B "stair steps" remain: node inspection (`analysis/redesign/node.py`, `results_dev/plots/node_c14r_KAIST__
  LN2_case6_coarse.png`) shows that each upstream quench (A at ~105 s) releases a vapour burst (mdot_out 2.4x mdot_in)
  that pushes a two-phase slug (x 0.4-0.9) down the line; the downstream walls drop 30-40 K within seconds (two-phase
  T_f = T_sat), then the nodes dry out again. This is the HEM no-slip transport of liquid, amplified by the jump of
  T_f from the superheated vapour value to T_sat when the slug arrives.

A-priori regression on the film branch (two-phase HEM nodes; GRC-H2 = 3b only; data sets weighted equally):
Nu_v = 0.29 Re_v^0.50 (sat. vapour) already gives weighted log-RMS 0.55; adding a low-g indicator: factor 0.64 for the
low-g sets (UF, F2) -> 0.52 (1-g/low-g = 1.56; Darr et al. 2016 measured <= 1.33 in the same tube). Quality, z/D, Pr,
Ja, rho_l/rho_v, D add < 0.03. Remaining data-set offsets (log): GRC-H2 3b +0.45...+0.6 (needs ~2x), CH4O2 +0.46,
KAIST -0.25...-0.3, NBS-LH2 -0.2...-0.3; the two hydrogen sets disagree by a factor ~2 (no fluid-property group can
separate them) -> a facility/BC effect (3b measured mdot: the Re-derived flow is 2.1x the mean meter reading).
Candidate one-constant laws (+ low-g factor), weighted log-RMS: renewal sat 0.53, Pe_l^1/3 without x 0.53, BLR 0.58,
DB(G)xTaylor 0.64.

## Step 2b - structure search on the quick subset (coarse; KAIST tier 1 + LN2 13 + LOX 12, GRC-H2 3b, CH4O2, UF c1/c3/c7/c10, Darr t31, F2)

Station rms [K] / whole-section t_cd MARE (quick subset; `analysis/redesign/overlay.py`, plots
`results_dev/plots/overlay_r*_<set>_coarse.png`):

| variant | KAIST t1 | GRC-H2 3b | CH4O2 | UF | Darr | F2 | finding |
|---|---|---|---|---|---|---|---|
| c13 | 19.3 / 0.026 | 14.5 / 0.031 | 10.7 / 0.087 | 12.8 / 0.11 | 11.2 / 0.023 | 16.9 / 0.094 | A ~25 % early, B stair-steps, 3b convex |
| renew C_r 0.237, low-g factor 1.56, contact rewet | 14.0 / 0.054 | 28.0 / 0.26 | 10.2 / 0.056 | 10.6 / 0.52* | 24.4 / 0.19 | 19.4 / 0.10 | 1-g factor 1.56 too large for Darr |
| same, C_r 0.35 | 24.8 | 17.6 | 13.9 | 27.1 | 47.5 | 42.1 | N2 far too fast: 3b alone wants ~2x |
| + c_vap 0.6 (vapour-node DB x 0.6) | worse B (later) | | | | | | **rejected**: B is not set by vapour h |
| renew 0.40, F_g 1.3, a_x 1 + DB(Gx)T floor | 12.9 / 0.066 | 35 / 0.30 | 8.7 | 29 | 42 | 41 | quality decay: no help for B |
| renew 0.26, no gravity factor, vertical Bromley, contact rewet (R) | 16.5 / 0.116 | 43 / 0.56 | 21 / 0.38 | 12.3 / 0.57* | 10.4 / 0.008 | 11.7 / 0.044 | N2/Ar/O2 fine, 3b and CH4 2x slow |
| R + a_x 1 (no floor) | 34 / 1.0 | 71 / 1.0 | 27 | 9.8 | 10.2 | 11.5 | **rejected** (h -> 0 at x -> 1 starves the line) |
| R + c_vap 2 | 16.8 / 0.041 | 39.8 / 0.44 | 21 | 12.4 / 0.10 | 15.6 | 18.9 | rejected |
| R + DB(Gx) floor with Taylor factor | 15.6 / 0.110 | 36.6 / 0.56 | 20.7 | 12.4 | 10.5 | 12.5 | |
| **R + DB(Gx) floor, no property-ratio factor (c15)** | **15.0 / 0.038** | **15.5 / 0.067** | 19.4 / 0.32 | 12.4 | 10.8 / 0.007 | 14.2 / 0.016 | **adopted for the full runs** |

(* UF whole-section t_cd on the 4-case subset is dominated by c10, whose upstream station quenches at 8 s in the data
(knee 143 K at 724 kPa) - every closure tested so far quenches it at 11-14 s.)

Findings:
* The x-independent renewal law with ONE constant (C_r ~ 0.26) carries N2, Ar, O2 in low-g, 1-g vertical and 1-g
  horizontal tubes (UF, F2, Darr, KAIST); a separate low-g/1-g factor is not needed once the vertical-wall Bromley
  term (Darr's 1-g upflow) is kept; KAIST horizontal needs no gravity term at all (c13's stratified wetted fraction
  and horizontal Bromley term are dropped).
* The hydrogen data need the two-phase vapour-convection term DB(G x) with saturated-vapour properties and NO property
  ratio correction (droplet-laden vapour, as c13's wetted part) - it supplies 600-800 W/m2K at 3b SD17 (x 0.3-0.5)
  where the renewal law gives ~350; it also helps KAIST (t_cd MARE 0.116 -> 0.038). With the Taylor factor on it,
  3b is lost again (0.56).
* Contact-temperature rewet T_MFB = T_c + beta (T_c - T_l) (beta = e_l/e_w, no fitted constant): data knees are
  1.00-1.08 T_c for N2/Ar/O2 (N2 125-137 K, Ar 144-156, O2 147-168); contact rule 129/154/157 K vs R5 133/158/163 K;
  CH4: data 163-188 K, contact 195 K, R5 199 K.
* Quality decay of the film law and vapour-node multipliers do NOT remove the KAIST B stair-steps (HEM vapour bursts at
  upstream quench events, see step 2a); the plateaus are smaller with c15 than with c13.

## Step 4 - full good-data runs of c15 (coarse), constant fit and LODO

A-priori support for the film law (`/tmp`-free version in `analysis/redesign/cand.py` / step 2): the renewal
coefficient C = h_sat / sqrt(k_v cp_v G/D) of the film branch, median per case: KAIST 0.23-0.36 (9 cases, N2/Ar/O2,
G 24-74), UF 0.20-0.28 (c5 0.14, the known slow outlier), Darr 0.30-0.32, F2 0.21, NBS-LN2 0.28-0.47, NBS-LH2 0.27-0.30;
outliers GRC-H2 3b 0.67 and GRC-CH4O2 T10 0.59 (the two GRC tests with unmeasured transient inlet state). One constant
collapses 8 of 10 good data sets (4 fluids incl. LH2, low-g and 1 g, vertical and horizontal, G 24-580) within +-20 %.

Grid on C_r (all tier-1/2 good data, coarse; J per data set with GRC-H2 = 3b only; `analysis/redesign/lodo.py`):

| data set | c13 | c15 C_r 0.22 | 0.26 | **0.28** | 0.30 |
|---|---|---|---|---|---|
| UF | 0.697 | 2.88 | 1.33 | **0.688** | 1.00 |
| F2 | 0.734 | 1.10 | 0.409 | 0.651 | 0.985 |
| Darr | 0.356 | 0.782 | 0.360 | 0.373 | 0.613 |
| KAIST (mean t1/t2) | 0.650 | 0.549 | 0.528 | 0.536 | 0.523 |
| GRC-H2 3b | 0.465 | 0.744 | 0.609 | 0.492 | 0.435 |
| GRC-CH4O2 | 0.556 | 2.33 | 1.55 | 1.25 | 0.985 |
| NBS-LH2 / LH2sub / LN2 | 1.18 / 0.81 / 0.24 | 1.18 / 0.83 / 0.24 | same | 1.18 / 0.84 / 0.24 | 1.18 / 0.80 / 0.24 |
| mean J | **0.632** | 1.18 | 0.783 | 0.694 | 0.752 |

LODO: every held-out data set selects C_r = 0.28 from the other eight -> LODO mean J = in-sample 0.694 (the constant is
identified by many data sets; no single set drives it). J of UF is erratic in C_r (0.26: 1.33, 0.28: 0.69, 0.30: 1.00)
because whole-section t_cd counts misses / false completions near the end of short UF records - station rms is the
more robust measure there (UF rms 11.8 / 14.9 / 19.3 K at 0.26 / 0.28 / 0.30; c13 12.8).

Station rms [K] (coarse): KAIST t1 19.3 (c13) -> 15.7, t2 20.3 -> 14.2; Darr 11.2 -> 11.9; F2 16.9 -> 18.0; UF 12.8 ->
14.9; GRC-H2 3b 14.5 -> 14.8; CH4O2 10.7 -> 16.6; NBS identical (vapour-node DB dominates: the closure change does not
reach NBS). Whole-section t_cd MARE: KAIST 0.026/0.066 -> 0.048/0.050, UF 0.113 -> 0.095, 3b 0.031 -> 0.036, CH4O2
0.087 -> 0.25.

Negative / side results: c15h (Taylor factor on the DB(Gx) term in horizontal 1-g tubes only): KAIST t2 rms 14.2 ->
11.9 but t1 t_cd 0.038 -> 0.110 (Ar A later) - rejected (adds an orientation switch for no net gain).
Dedicated closures at coarse, all good data: Jin set fails everywhere (mean rms 50-85 K), Darr-Hartwig good only on
LH2 (3b rms 24 K, NBS-LH2 t_cd 0.017 / LH2sub 0.050), outside its envelope on N2/Ar/O2 (KAIST, UF, Darr, F2 J 3-5).

## Resolution check (c15, C_r 0.28): coarse vs coarse2 (N doubled)

UF c7, Darr t31, GRC-H2 3b, CH4O2: station rms within 1.2 K, t_cd within 1 s. KAIST (N14 -> N28 = dev N): A t_cd
+6.6 s (LN2 6) / +5.5 s (LOX 1) / +5.5 s (LOX 12), rms 4-7 K better at A; B / C2 within 1-11 s. The coarse grid was
adequate for the design decisions (ranking unchanged); final numbers at the dev resolution below.

## Final: c15 (C_r = 0.28) at the dev resolution, comparison

Cells: station rms [K] / whole-section t_cd MARE / quench-time MAE [s] / knee MAE [K] / J. c13 and c15 at dev
(KAIST with the constant mean BC for both), all four at coarse; dedicated closures at coarse only.

| tier, set | c13 dev | **c15 dev** | c13 coarse | c15 coarse | Darr-Hartwig coarse | Jin 2019 coarse |
|---|---|---|---|---|---|---|
| 1 UF | 11.4 / 0.070 / 1.2 / 8.5 / 0.52 | 13.2 / 0.098 / 1.4 / 7.4 / 0.66 | 12.8 / 0.113 / 1.4 / 7.5 / 0.70 | 14.9 / 0.095 / 1.4 / 8.9 / 0.69 | 44.5 / 0.65 / - / - / 3.28 | 73.6 / 1.0 / - / - / 5.17 |
| 1 KAIST (3) | 18.8 / 0.027 / 14.8 / 5.7 / 0.56 | **15.5** / 0.050 / 16.0 / 11.0* / 0.55 | 19.3 / 0.026 / 16.2 / 6.1 / 0.57 | 15.7 / 0.048 / 11.4 / 5.2 / 0.55 | 70.2 / 1.0 / 5.09 | 65.6 / 1.0 / 4.97 |
| 1 GRC-H2 3b | 16.3 / 0.075 / 0.66 | **15.7 / 0.065 / 0.61** | 14.5 / 0.031 / 0.46 | 14.8 / 0.036 / 0.49 | 24.1 / 0.058 / 0.79 | 57.8 / 1.0 / 4.78 |
| 1 GRC-CH4O2 T10 | **10.8 / 0.064** / 5.8 / 23.1 / 0.48 | 17.2 / 0.306 / 8.1 / 20.7 / 1.45 | 10.7 / 0.087 / 0.56 | 16.6 / 0.250 / 1.25 | 18.4 / 0.201 / 1.13 | 31.1 / 0.54 / 2.56 |
| 1 NBS-LH2 | 33.9 / 0.047 / 1.00 | 33.9 / 0.047 / 1.01 | 39.8 / 0.055 / 1.18 | 39.8 / 0.055 / 1.18 | 38.7 / 0.017 / 1.02 | 40.4 / 0.025 / 1.09 |
| 1 NBS-LH2sub (5) | 24.8 / 0.048 / 0.78 | 24.8 / 0.049 / 0.78 | 26.6 / 0.042 / 0.81 | 27.5 / 0.047 / 0.84 | 32.4 / 0.050 / 0.98 | 31.5 / 0.056 / 0.97 |
| 1 NBS-LN2 (3, t_cd) | 0.064 / 0.43 | **0.057 / 0.38** | 0.036 / 0.24 | 0.036 / 0.24 | 0.049 / 0.33 | 0.022 / 0.14 |
| 2 Darr (2) | 7.6 / 0.025 / 0.27 | 7.9 / 0.025 / 0.28 | 11.2 / 0.023 / 0.36 | 11.9 / 0.023 / 0.37 | 60.7 / 0.51 / 3.20 | 112.8 / 1.0 / 6.15 |
| 2 F2 | 10.8 / 0.032 / 0.38 | 11.9 / **0.002** / 0.31 | 16.9 / 0.094 / 0.73 | 18.0 / 0.061 / 0.65 | 67.1 / 0.71 / 4.04 | 100.7 / 1.0 / 5.85 |
| 2 KAIST Fig. 4-4 (6) | 21.0 / 0.078 / 25.5 / 9.1 / 0.78 | **14.8 / 0.073** / 21.1 / 14.1* / 0.61 | 20.3 / 0.066 / 0.73 | 14.2 / 0.050 / 0.52 | 70.8 / 1.0 / 5.10 | 69.2 / 1.0 / 5.06 |
| 3 GRC-H2 3b-shaped flow (7, coarse, diag.) | rms 19.5 / t_cd 0.172 | 19.5 / 0.178 | | | 95.1 / 0.555 | |

(* the KAIST knee MAE of c15 is inflated by the quench detector picking the HEM plateau steps at B as "knees".)
Mean J over the nine good sets (GRC-H2 = 3b), dev: c13 0.577, c15 0.672; without CH4O2: c13 0.588, c15 0.575.
Constants fitted to data: c13 2 (C_pe, e_c, both from UF) + structural Froude blend; c15 1 (C_r, all good data,
LODO-stable). Expression size c15 197 kB vs c13 975 kB; solver time equal (39 min coarse, all good data).
Plots: `results_dev/plots/overlay_final_<set>_dev.png` (c13 vs c15, dev), `overlay_cmp_<set>_coarse.png` (c13, c15,
Darr-Hartwig, Jin), `overlay_shape_GRC-H2shape_coarse.png`, boiling curves `analysis/redesign/figs/curves_q_<set>.png`
(data vs c13) and `curves_q_<set>_c15.png` (data vs c15).

Remaining mismatches and causes:
1. GRC-CH4O2 T10 (c15 worse than c13): the data show ~12 s of no cooling at 2.8 m (cold fluid not yet arrived; unknown
   inlet transient), then film boiling at ~2x the universal renewal level and a knee at 163-188 K (contact rule 195 K).
   c13 matched it through its horizontal Bromley term on the stratified wetted fraction and R5; with c15's single law
   the CH4 film branch is too slow (t_cd +31 %). No fluid-property group distinguishes CH4 from N2/Ar/O2 (all groups
   checked within 10 %), so the excess is attributed to the unmeasured inlet transient / flow of this single test.
2. KAIST B / C2: HEM vapour bursts at upstream quench events push two-phase slugs downstream (stair-step plateaus);
   the data cool B smoothly from ~50 s with vapour 30-45 K colder than the HEM vapour. Not closure-fixable
   (insensitive to vapour-node h x0.6...2, film-law quality decay, Taylor on the floor): no-slip / thermal
   non-equilibrium limit of the homogeneous model.
3. KAIST A: N2/O2 film phase ~15 % fast, Ar ~15 % slow (renewal coefficient scatter 0.23-0.36 between cases).
4. NBS-LH2 / LH2sub far stations: unchanged by any film-boiling closure (vapour-node convection over 61 m dominates).
5. UF c10 (G 580, 724 kPa): upstream knee at 143 K in the data vs 129 K contact rule; quench late by ~3 s.

## Step 5 (session 2026-11-13) - fitting set, gravity term, vapour non-equilibrium

### Data used to derive constants (user decision A) and written justification

Rule: a test rig whose setup does not produce a representative, well-defined flow regime at the measuring stations is
not used to derive closure constants; it is kept for the discussion of where the model works and where not.

| role | data | justification |
|---|---|---|
| **fitting** | UF low-g 10 tests | measured G(t), P, T_sat at both stations; short (0.57 m) tube fed from a conditioned inlet; well-defined low-g film regime |
| **fitting** | F2 flight test (0.05 g) | same tube/instrumentation as UF; one station |
| **fitting** | Darr 1-g vertical upflow t31, t40 | same tube as UF in 1 g upflow (Darr et al. 2016) |
| **fitting** | KAIST full-history LN2 6, LAr 12, LOX 1 | 7 m horizontal SS tube, constant table-average G and P_in (as Jin's own simulations); measured fluid T at A, B |
| **fitting (included)** | KAIST Fig. 4-4 cases LN2 4/13, LAr 4/10, LOX 5/12 | same rig, stations, insulation and BC rule (table-average G, P_in) as the full-history cases; the only difference is lower digitising fidelity (raster figure) and no fluid T. The flow regime at A/B is as representative as in the full-history cases, and the six cases add pressure (250-820 kPa) and fluid coverage. Raster noise is random, not a regime defect -> included |
| discussion | NBS 9264 LH2 / LH2sub / LN2 (all stations) | flow not measured: set by friction over 61 m with an assumed outlet loss (K = 2) and outlet pressure; first station 6.1 m (384 D) downstream, far stations 24-60 m are mostly vapour-node convection (insensitive to every film-boiling closure tested, step 4); hand-digitised small plots. Kept for the discussion (LH2 extrapolation) |
| discussion | GRC-H2 (3b and 1b-16b) | heavy valve manifold upstream, flow meter far upstream, flow starting from zero and oscillating; droplet impingement behind valves/elbows; Re-derived constant flow 2.1x the 3b mean meter reading |
| discussion | GRC-CH4O2 test 10 | ~12 s of no cooling at st2 then abrupt start (slugs / flashing inlet); unknown inlet transient |

Consequence: the fitting set contains N2, Ar, O2 only (low g, 1 g vertical, 1 g horizontal; G 24-580 kg/m2 s, P 0.1-1.1
MPa). Hydrogen and methane are predictions (no constant has seen them).

### Rig-specific sources of error

Data-implied renewal coefficient C = h_sat / sqrt(k_v cp_v G/D) (film branch T_w > knee + 8 K, two-phase HEM nodes,
median [IQR]; `analysis/redesign/grav.py`, reference states of the c15 coarse/dev runs, c13 in brackets where different):
UF 0.238 [0.20-0.28] (cases 0.20-0.28, c5 0.14), F2 0.212, Darr 0.311 [0.28-0.34], KAIST N2 0.274 / Ar 0.316 / O2 0.239
(cases 0.22-0.36), NBS-LN2 0.46 (c13 ref 0.34; n = 50-150 only), NBS-LH2sub (0.30, c13 ref, n = 26), GRC-H2 all tests
0.35 [0.27-0.45] (3b 0.69, others 0.31-0.47), GRC-CH4O2 0.64 (c13 ref 0.59). The spread of C within one rig (case to
case, same fluid) is +-15-25 %, the same order as the differences between rigs; the hydrogen rigs disagree with each
other (GRC 3b 0.69 vs GRC others 0.35 vs NBS 0.30) by 1.2-2.3x.

Common to all rigs:
1. **Unmeasured local flow regime / effective mass flux and inlet state.** The closure sees the HEM node state; the
   real local G, quality and liquid distribution at a station are not measured anywhere. Largest where the flow is not
   metered at the test section (NBS: friction-set; GRC-H2: meter far upstream behind a valve manifold, flow from zero,
   oscillating; KAIST: table-average G and P_in instead of histories; CH4O2 T10: unknown inlet transient).
2. **Data-reduction artefacts** (q'' = m''_w c_w(T)(-dT/dt) + q_par):
   * wall mass per inner area m''_w (kg/m2): UF/F2/Darr 4.27, KAIST 11.26, GRC-H2 11.21, CH4O2 14.23, NBS 15.65 (copper).
     Flanges, sensor mounts and (GRC-H2) the Pyrex sight-glass section add local mass not in the uniform-tube value;
     a 10 % local mass excess lowers the data-implied q'' (and C) by 10 %.
   * thermocouple mounting and response time: outer-surface TCs lag the inner surface; smoothing windows 0.5-8 s
     (step 1) blunt the knee and transition peak; NBS points hand-digitised (PCHIP).
   * low-temperature c_p of the wall (NIST fits used): SS304 c_w = 470 / 275 / 96 / 31 / 14 J/kgK at 300 / 100 / 50 /
     30 / 20 K (copper 389 / 255 / 96 / 27 / 8): for LH2 the last 30-60 K of the trace carry a c_w known only to the fit
     accuracy and a 3-30x smaller heat capacity, so the late LH2 q'' is the least certain; SS316 (KAIST) uses the SS304 fit.
3. **Parasitic heat** (model q_par, D7): KAIST N2/Ar (vacuum/radiation) 0.10-0.20 kW/m2 = 3-6 % of the median film
   flux 3.4 kW/m2; KAIST LOX (foam) 0.4-0.8 kW/m2 = 10-25 % of the film flux late in the slow LOX trace (the only case
   where it matters); GRC-H2 <= 0.2 kW/m2 vs 28-110 kW/m2 (< 1 %); CH4O2 <= 0.4 kW/m2 vs 6-35 kW/m2 (~1-5 %);
   UF/F2/Darr film fluxes 5-36 kW/m2 (radiation-shielded, < 2 %).
4. **Roughness**: not reported for any rig; negligible for the vapour-film coefficient (film thickness >> roughness),
   may shift the rewet/knee temperature (contact-temperature rule has no roughness term).
5. **Entrance / upstream disturbances**: valves, elbows and manifolds upstream (GRC-H2, CH4O2) produce droplet
   impingement and slug flow at the first station; UF/Darr/F2 inlet conditioned; KAIST station A at 1 m (98 D).
6. **Pressure / flow oscillations**: GRC-H2 flow oscillates from zero; KAIST shows flow-noise in q'' at A; HEM vapour
   bursts at upstream quench events (model-side) at KAIST B.

Rig-specific:
* **UF (fitting)**: c5 is a slow outlier (C 0.14 vs 0.20-0.28); c10 (G 580, 724 kPa) knees at 143 K vs the 129 K contact
  rule; short records (t_cd near the record end).
* **F2 (fitting)**: one station at 0.61 m of a 0.676 m tube (exit effects); one test; 0.05 g residual.
* **Darr (fitting)**: 1-g upflow; C 0.31 vs 0.24 in the same tube at low g (ratio 1.31; Darr et al. measured <= 1.33).
* **KAIST (fitting)**: constant table-average BCs; LOX foam parasitic; B / C2 at 6.5 m see the HEM vapour bursts; measured
  centre-line fluid T at B is 20-45 K below the HEM vapour when the model's outlet flow collapses (a TC in a dispersed
  flow is also wetted by droplets, i.e. reads between T_sat and the vapour temperature).
* **NBS (discussion)**: friction-set unmeasured flow, 61 m copper line, stations at 6.1-60.4 m, hand-digitised; data
  C 0.30-0.46 (LN2 0.34-0.46) i.e. above every fitting-set rig.
* **GRC-H2 (discussion)**: valve manifold, far-upstream meter, flow from zero and oscillating, droplet impingement; 3b
  needs 2x the film coefficient of the other GRC tests and of NBS.
* **GRC-CH4O2 T10 (discussion)**: long no-cooling delay then abrupt start (slugs/flashing inlet); C 0.6 (2.5x the
  fitting-set level); knee 163-188 K (contact rule 195 K).

#### GRC-H2: rig hypotheses tested (2026-11-13, c16f, coarse N = 23 / dt 0.05; `analysis/dev_grch2_rig.py`, write-up `notes/grch2_rig_hypotheses.md`, figures `notes/grch2_rig/`)
* **H1 inlet restriction / vapour lock: partly supported.**
  - *Data (3b):* with Cd·A fixed by the all-liquid end state (4.0e-6 m2), PT5 - PT3 and the meter flow give an
    apparent HEM quality at the restriction of 0.74 / 0.47 / 0.20 / 0.09 / 0 at 2 / 3 / 5 / 8 / ~20 s. Each dip of
    the 5-13 s oscillation returns to x_app 0.3-0.75.
  - A liquid-fed restriction would pass 4.4 / 2.5 / 3.5x the measured flow at 2 / 5 / 10 s.
  - The heat needed upstream (8 kJ) equals 0.12 kg of SS304 cooled from 250 K, against ~0.9 kg of documented valve
    and orifice hardware.
  - So Re-derived flow = end-of-test liquid flow, and the early flow is vapour-limited.
  - *Simulation:* OpenFLUME HEM network (tank P / PT5 boundary with subcooled liquid; warm hardware 0.5/0.5,
    0.25/0.25 or 0/0 kg; restriction; Cd·A sized to the end liquid flow).
    - With warm hardware upstream of the restriction, every run locks permanently: flow 0.5-0.8 g/s vs 10.2 g/s
      measured at the end, no quench, every step unconverged, mass imbalance 30-63 %. The cause is no slip or
      stratification in a well-mixed node.
    - The liquid-fed restriction (null) is too high early in 3b: mean 8.5 vs 5.9 g/s, t50 3.7 vs 6.2 s, SD18
      3.8 s early. Its rise is mostly OpenFLUME's harmonic-mean (up/down HEM node) branch density with
      `kineticEnergy` on; the orifice law gives Y = 1 for two-phase inflow, with no two-phase critical flow.
    - Tests 1b-16b (6 valid; 7b null locked), station RMS: constant Re 56.2 K, 3b-shaped 21.9 K, null 18.8 K.
    - **SD18 - SD17 gap with every BC: -6.3 to +0.8 s (data +1.6 to +4.0 s)**, including the measured 3b BC
      (-1.3 vs +2.5 s). The quench-order discrepancy is not a flow-BC artefact.
    - Use the 3b-shaped flow as the best available BC; the pressure-driven rig is not usable with HEM.
* **H2a line-pressure rise: not supported.**
  - Plateaus 25.4-28.6 K exceed Tsat at the tank pressure (the upper bound of the line pressure) by 0.7-4.1 K.
    They would need 387-530 kPa against 207-345 kPa tanks.
  - The 3b-relative outlet ramp (x1.61) raises the model plateau by 1.4 K (22.1 -> 23.5 vs data 26.6), the gap by
    0.4 s and the knee width by 0.1 s.
  - Tsat(PT3) changes < 0.2 K across the 3b knee, so the rounded knee is not an approach to a rising Tsat.
* **H2b sensor reading: supported for the plateau, not established for the knee.**
  - 3b plateau - Tsat(PT3(t)) = +4.6 +- 0.3 K (SD17) and +5.0 +- 0.2 K (SD18).
  - Across 8 tests the plateau is 26.6 +- 0.7 K, independent of Tsat (slope 0.09 +- 0.16). That points to a diode
    read-out/calibration floor below ~30 K rather than a mount heat leak (which would keep slope ~1) or a real
    superheat (< 0.2 K possible).
  - A per-test offset reduces the post-quench RMS from 4.8 to 0.55 K. The plateau should be excluded from scoring.
  - Knee width (plateau + 20 -> + 2 K), median: data 1.46 s, model 0.99 s, model sampled at the 0.71 s DAQ interval
    1.17 s (~40 % of the gap), 1 s sensor lag 2.03 s. The offset models do not round the knee.

### Step 5a - gravity term, a priori (`analysis/redesign/grav.py`, film branch, two-phase nodes, constants fitted on the fitting set only, data sets weighted equally)

Data ordering of C: low g (UF 0.238, F2 0.212) < 1-g horizontal (KAIST 0.24-0.32, mean 0.276) < 1-g vertical upflow
(Darr 0.311). Within KAIST the ordering by fluid (Ar 0.32 > N2 0.27 > O2 0.24) is OPPOSITE to every buoyancy group
(Ri = g D (rho_l - rho_v) rho_v/G^2: O2 2.4 > Ar 0.9 > N2 0.47), so the within-KAIST scatter is case/BC noise, not
gravity. Candidates (data/law median ratio per set; fit log-RMS = mean over fitting sets):

| law | constants (fit) | fit log-RMS | UF | F2 | Darr | KAIST Ar/N2/O2 |
|---|---|---|---|---|---|---|
| c15 (vertical Bromley(z) only) C_r 0.28 | 1 (old) | 0.335 | 0.85 | 0.76 | 1.02 | 1.13/0.98/0.85 |
| c15 refit | C_r 0.259 | 0.328 | 0.92 | 0.82 | 1.08 | 1.22/1.06/0.92 |
| + horizontal Bromley cylinder, lower half of perimeter (0 new) | C_r 0.245 | 0.426 | 0.97 | 0.86 | 1.12 | 0.54/0.56/0.40 |
| + horizontal Bromley cylinder, full perimeter (0 new) | C_r 0.250 | 0.525 | | | | 0.34/0.37/0.25 |
| Bromley terms x c_g, both orientations | C_r 0.268, c_g 0.16 | 0.343 | | | | |
| h_r (1 + a Ri)^(1/4), all orientations | C_r 0.271, a 0.03 | 0.344 | | | | (a -> 0) |
| tall-surface Bromley (lambda_T) vertical + gated horizontal | C_r 0.231, 0.20 | 0.322 | 1.03 | 0.92 | 0.89 | 1.13/1.07/0.85 |
| gravity-level factor 1 + (F-1)(g/9.81)^(1/4) + vertical Bromley | C_r 0.230, F 1.21 | 0.318 | 1.04 | 0.84 | 1.02 | 1.13/0.98/0.86 |
| **Froude-gated factor 1 + (F_g-1)/(1+Fr_l^2), all orientations, + vertical Bromley(z)** | **C_r 0.243, F_g 1.21** | **0.320** | 0.98 | 0.87 | 1.07 | 1.07/0.93/0.81 |

Findings:
* Any Bromley-type buoyancy term for the horizontal tube is 0.66-1.0 x sqrt(k cp G/D) at KAIST, i.e. 3-5x what the
  data allow over the low-g level (needs ~0.2) -> external-boiling buoyancy physics does not transfer to the in-tube
  horizontal film (same conclusion as spec11 failure mode 1); a stratified tube's vapour-blanketed top cancels most of it.
* The vertical Bromley(z) term supplies about half of the Darr/low-g ratio (1.13 of the needed 1.31); the tall-surface
  form (lambda_T, z-independent) supplies 1.45x too much (Darr 0.89).
* The g^(1/4) level factor fits (0.318) but gives F2 (0.05 g) +10 % although F2 is the lowest set -> rejected.
* **Adopted for simulation: c16g** = c15 + h_r [1 + (F_g - 1)/(1 + Fr_l^2)], Fr_l = G(1 - x)/(rho_l sqrt(g D)): gate
  0.99 at KAIST (Fr_l ~ 0.1), 0.41 Darr, 0.011 F2, 0 UF. Predicted C_eff (C_r 0.243): UF 0.243, F2 0.243, KAIST 0.294,
  Darr 0.292 (with Bromley(z)) vs data 0.238 / 0.212 / 0.276 / 0.311: ordering low g < 1 g reproduced, horizontal vs
  vertical equal within 1 % (data: 13 % apart). One new constant (F_g; a priori 1.21; 1-g/low-g = 1.21 horizontal,
  1.23 vertical, Darr et al. <= 1.33). Gain a priori is small (0.328 -> 0.320).

### Step 6a - vapour thermal non-equilibrium, a priori

Darr & Hartwig (2019, NTRS 20190029114, read in full): x_a = (x_e^-K + 1)^(-1/K) (Eq. 7), K = 5.26e-5 Re_l,in + 0.11
(Table 1, fitted to GRC LH2 only), T_v = T_sat + (x_e - x_a)/x_a h_fg/cp_v (Eq. 9); dispersed-flow Nu on Re_tp = G x_a D/
(mu alpha); IAF term on T_sat... with q = h (T_w - T_v); x_a > 0.99 -> single-phase vapour. Groeneveld-Delorme (1976) and
Chen-Ozkaynak-Sundaram (1979) need the wall heat flux as input (their own statement, and Darr & Hartwig Sec. 3.2.1: unsuitable
for quenching); their exact forms could not be retrieved (paywalled; not reproduced from memory).
**Why Darr-Hartwig fails for dense cryogens**: (i) K from Re_l is an LH2 flow-rate proxy; mu_l of N2/Ar/O2 is 7-14x that of
LH2, so K = 0.2-0.4 at KAIST/UF and x_a(x_e 0.5) ~ 0.01; (ii) Eq. 9 converts a quality deficit into superheat with
h_fg/cp_v = 37 K (LH2) but 180-290 K (N2/O2/Ar) -> T_v - T_sat of 10^3 K, capped at T_w -> q -> 0 (UF J 3.3, KAIST 5.1).
**Physical fix (option ne='ja')**: K = K0/Ja_w, Ja_w = cp_v (T_w - T_sat)/h_fg - the vapour superheats appreciably only when
its sensible capacity at the wall superheat is comparable to h_fg. K0 = 10 makes K ~ 2 for LH2 at T_w - T_sat ~ 200 K
(Darr & Hartwig's high-G LH2 value; i.e. K0 is taken from their LH2 fit, not from our fitting set) and K >= 10 for
N2/Ar/O2. Implementation: dispersed term q_V = DB(G x_a)(T_w - T_v) (renewal film term keeps T_sat); superheated-vapour
nodes (x_e from T_f) h_vap x_a^0.8 (T_w - T_v)/(T_w - T_f) (droplets surviving beyond equilibrium dry-out).
A-priori checks:
* KAIST measured fluid T at A (two-phase HEM, x_e 0.15-0.76): measured T_f - T_sat = -0.6...+0.6 K (median); NE adds
  +0.7 / +0.8 / +1.3 K (K0 = 10 / 5 / 2) -> K0 >= 5 admissible, K0 = 2 too strong.
* KAIST B (HEM superheated, x_e median 1.6-2.0): HEM vapour minus measured median -1.5...+5 K but up to +30...+90 K in
  the windows where the model's outlet flow collapses (G at B 6-17 vs 47 kg/m2 s inlet after upstream quench events);
  NE (x_a < x_e) can only make the vapour HOTTER for a given enthalpy -> no closure-level non-equilibrium can produce the
  colder measured vapour: the B discrepancy is an enthalpy/flow (HEM transport) or TC-wetting issue (negative result).
* Film branch, closure at data T_w and the c15 reference state (`film_apriori.py`; log-RMS): NE leaves the fitting set
  unchanged (0.387 -> 0.385, K0 10) and improves GRC-H2 two-phase nodes 0.74 -> 0.66 (K0 5: 0.52); NBS-LH2 vapour nodes
  (data/closure 0.27-0.30, closure 3x too high) move the right way (0.62-0.70) but some points go to q = 0 where the
  model's T_f is close to the data T_w (meaningless a priori; simulations needed).

### Step 5b - scoring fix: UF long horizon (res `coarseH` / `devH`)

UF J jumped 0.69 <-> 1.33 between C_r 0.28 and 0.26 because c10's record (14.3 s) ends 1.3 s after its data t_cd:
a model > 10 % late was a capped miss (error 1.0 for one of four whole-section cases). As for KAIST (2026-11-12), the UF
model horizon is now 1.3 x record (schedules held at the last window mean; RMS still over the data record) in the
resolution variants `coarseH` / `devH` (same N, dt; other data sets identical to `coarse` / `dev`, served from cache);
c4 keeps its 18.7 s end override (its outlet-pressure record collapses to 11 kPa; boundary update fails at 19.2 s).
UF J vs C_r (c15 family, coarseH): 0.22 1.00, 0.25 0.60, 0.26 0.60, 0.27 0.61, 0.28 0.69, 0.30 1.00 (smooth now).

### Step 5c - gravity term, simulations (fitting set, coarseH; J per data set)

| variant | constants | UF | F2 | Darr | KAIST | mean J |
|---|---|---|---|---|---|---|
| c15 C_r 0.22 | 1 | 1.000 | 1.101 | 0.782 | 0.549 | 0.858 |
| c15 C_r 0.25 | 1 | 0.598 | 0.521 | 0.447 | 0.518 | 0.521 |
| **c15 C_r 0.26** | 1 | 0.597 | 0.409 | 0.360 | 0.528 | **0.474** |
| c15 C_r 0.27 | 1 | 0.608 | 0.472 | 0.347 | 0.517 | 0.486 |
| c15 C_r 0.28 (old final) | 1 | 0.688 | 0.651 | 0.373 | 0.536 | 0.562 |
| c15 C_r 0.30 | 1 | 1.001 | 0.985 | 0.613 | 0.523 | 0.781 |
| c16g C_r 0.23, F_g 1.30 | 2 | 0.811 | 0.849 | 0.366 | 0.515 | 0.635 |
| c16g C_r 0.24, F_g 1.21 (a-priori fit) | 2 | 0.677 | 0.675 | 0.347 | 0.509 | 0.552 |
| c16g C_r 0.25, F_g 1.10 | 2 | 0.598 | 0.518 | 0.354 | 0.530 | 0.500 |
| c16g C_r 0.25, F_g 1.21 | 2 | 0.598 | 0.516 | 0.354 | 0.529 | 0.499 |
| c16g C_r 0.26, F_g 1.21 | 2 | 0.597 | 0.391 | 0.406 | 0.527 | 0.480 |

Station rms [K] (coarse): KAIST 15.0 (c15 0.28) / 14.6 (c15 0.26) / 15.8 (c16g 0.26, 1.21) / 15.0 (c16g 0.24, 1.21).
LODO (fitting set, held-out J at the grid point chosen by the other three): c15 family alone 0.489 (Darr, KAIST, UF
choose 0.26, F2 0.27); with the c16g points added 0.502 (Darr held out picks c16g 0.26/1.21 -> 0.406) -> the second
constant does not generalise.
Findings:
* In the coupled simulations KAIST is insensitive to the film-law level (J 0.51-0.55 for C_eff 0.22-0.31) and its A
  station is ~25 % too fast for N2/O2 already at C_r 0.26 (Ar about right; `overlay_s5gn_KAIST_coarse.png`): the
  a-priori +16 % of horizontal 1 g over low g (step 5a) is not confirmed by the simulations. The early-A heat flux
  in the model is set by the DB(G x) term at the high HEM quality reached at 1 m (x 0.5-0.8 in the first 30 s; DB(Gx)
  ~110 vs renewal ~60 W/m2K vs data ~70), not by the renewal law, so a gravity factor on the renewal law does not
  act where KAIST is wrong.
* Darr (1-g upflow) is reproduced at the SAME C_r as UF/F2 (J 0.36 at 0.26) with the existing zero-constant vertical
  Bromley(z) term: in the simulations the vertical-wall buoyancy term already supplies the 1-g/low-g ratio (a priori it
  looked like half of it).
* **Decision: no gravity factor.** The gravity dependence that the fitting set supports is the vertical Bromley(z)
  term of c15 (zero constants); a Froude-gated factor (one more constant) does not improve J in-sample (0.480 vs 0.474)
  or LODO (0.502 vs 0.489). The a-priori ordering low g < horizontal 1 g is within the case-to-case scatter of
  KAIST (C 0.22-0.36) and is not reproduced as a need in the coupled runs. Negative result kept (c16g preset).

### Step 6b - non-equilibrium, simulations (coarse)

| set | c15 C_r 0.28 | c15 C_r 0.26 | c16n ('ja', C_r 0.28, K0 10) | c16n2 ('ja2', two-phase only) | **c16n3 ('ja3', C_r 0.26, K0 10)** |
|---|---|---|---|---|---|
| UF | 14.9 / 0.095 / 0.69 | 11.8 / 0.312* / 1.33* | 14.9 / 0.095 / 0.69 | 14.9 / 0.094 / 0.69 | 11.8 / 0.313* / 1.34* |
| F2 | 18.0 / 0.061 / 0.65 | 14.2 / 0.016 / 0.41 | 17.7 / 0.059 / 0.64 | 17.7 / 0.059 / 0.64 | 14.0 / 0.016 / 0.41 |
| Darr | 11.9 / 0.023 / 0.37 | 10.3 / 0.031 / 0.36 | 11.9 / 0.023 / 0.37 | 11.9 / 0.023 / 0.37 | 10.2 / 0.031 / 0.36 |
| KAIST (t1+t2) | 15.0 / 0.049 / 0.54 | 14.6 / 0.049 / 0.53 | 14.6 / 0.048 / 0.52 | 14.7 / 0.049 / 0.53 | 14.4 / 0.048 / 0.52 |
| GRC-H2 3b | 14.8 / 0.036 / 0.49 | 15.5 / 0.067 / 0.61 | 12.4 / 0.080 / 0.58 | 15.9 / 0.067 / 0.62 | 12.4 / 0.095 / 0.63 |
| GRC-H2 tier 2 (7) | 60.8 / 0.416 / 2.91 | 60.3 / 0.391 / 2.81 | 54.5 / 0.389 / 2.66 | 59.8 / 0.408 / 2.86 | 55.9 / 0.379 / 2.66 |
| GRC-CH4O2 | 16.6 / 0.250 / 1.25 | 19.4 / 0.321 / 1.55 | 16.6 / 0.250 / 1.25 | 16.6 / 0.250 / 1.25 | 19.4 / 0.321 / 1.56 |
| NBS-LH2 | 39.8 / 0.055 / 1.18 | 39.8 / 0.055 / 1.18 | 37.7 / 0.038 / 1.07 | 39.8 / 0.055 / 1.18 | **29.1 / 0.021 / 0.80** |
| NBS-LH2sub (5) | 27.5 / 0.047 / 0.84 | 27.3 / 0.045 / 0.83 | 58.9 / 0.261 / 2.34 | 26.1 / 0.043 / 0.80 | 30.8 / 0.066 / 0.99 |
| NBS-LN2 | 0.036 / 0.24 | 0.037 / 0.24 | 0.036 / 0.24 | 0.036 / 0.24 | 0.037 / 0.24 |

(cells rms K / whole-section t_cd MARE / J; * UF at res coarse, before the horizon fix: coarseH UF J 0.60 / 0.60.)
Findings:
* Fitting set: unchanged by every non-equilibrium form (<= 0.4 K rms), as required by the KAIST-A bound (K >= 10 for
  N2/Ar/O2): the option is inactive for dense cryogens.
* The two-phase part alone ('ja2') does nothing anywhere (the renewal term dominates the max in two-phase nodes): the
  effect is in the superheated-vapour nodes (droplets surviving beyond the equilibrium dry-out point).
* 'ja' (Darr-Hartwig cp_sat) starves near-critical LH2 (NBS fig06/07 at 0.77/1.11 MPa: cp_v,sat 28/80 kJ/kgK, Ja_w
  20-90, K << 1, x_a << 1 for x_e >> 1, T_v -> T_w, q -> 0; fig07 s1 rms 196 K). Fixed in 'ja3' by the mean (film-
  temperature) vapour cp (13 kJ/kgK): Ja_w 4.5-14.
* 'ja3' improves exactly where c15 is structurally wrong for LH2: the far stations whose vapour-node convection was too
  strong (NBS-LH2 fig02 s3 39 -> 18 K, s4 66 -> 35 K; LH2sub fig05 s4 94 -> 50 K, fig03 s4 39 -> 29 K; GRC-H2 3b SD18
  15.1 -> 5.6 K, i.e. the "SD18 chills before SD17" failure mode 4 reduced); the near stations s1/s2 get 2-6 K worse
  (bias more positive) and the near-critical subcooled runs fig06/07 overshoot (too slow by 1-3 s; rms +6...+26 K).
  Net discussion-set mean J 1.205 -> 1.145 (c15 0.26 -> c16n3).
* K0 = 10 comes from Darr & Hartwig's own LH2 fit (K ~ 2 at high G, T_w - T_sat ~ 200 K), checked against the
  KAIST-A bound (K0 >= 5); it was NOT tuned on any of our data. Sensitivity K0 = 5 / 20 on the hydrogen sets below
  (reported, not used for selection).
* KAIST B: unaffected (the B errors are HEM transport, step 6a).

K0 sensitivity on the hydrogen discussion sets (c16n3, C_r 0.26, coarse; reported only, not used for selection):

| set | c15 (C_r 0.26, no NE) | K0 = 5 | **K0 = 10** | K0 = 20 |
|---|---|---|---|---|
| GRC-H2 3b | 15.5 / 0.067 / 0.61 | 34.6 / 0.314 / 1.91 | 12.4 / 0.095 / 0.63 | 16.4 / 0.095 / 0.73 |
| GRC-H2 tier 2 | 60.3 / 0.391 / 2.81 | 41.1 / 0.227 / 1.78 | 55.9 / 0.379 / 2.66 | 60.3 / 0.403 / 2.85 |
| NBS-LH2 | 39.8 / 0.055 / 1.18 | 47.3 / 0.048 / 1.34 | 29.1 / 0.021 / 0.80 | 39.6 / 0.054 / 1.17 |
| NBS-LH2sub | 27.3 / 0.045 / 0.83 | 66.8 / 0.177 / 2.26 | 30.8 / 0.066 / 0.99 | 27.6 / 0.047 / 0.85 |
| NBS-LN2 | 0.037 / 0.24 | 0.049 / 0.33 | 0.037 / 0.24 | 0.037 / 0.24 |

K0 = 5 over-corrects (3b and LH2sub far too slow; only the GRC tier-2 runs, whose Re-derived constant flow is too
high, gain), K0 = 20 is practically inactive; the literature-anchored K0 = 10 lies between and is the best of the three
for 3b and NBS-LH2 - consistent, but this is a check on discussion data, not a fit.

### Step 8 - dev-resolution check of C_r (fitting set, res devH; final structure c16n3 = c15 + 'ja3', K0 10)

The coarse optimum C_r = 0.26 (step 5c) did not survive the resolution step (dev: UF/F2/Darr dt 0.05 instead of 0.1,
KAIST N28 instead of N14):

| C_r | UF | F2 | Darr | KAIST | mean J |
|---|---|---|---|---|---|
| 0.26 | 11.4 / 0.109 / 0.65 | 11.0 / 0.082 / 0.55 | 8.4 / 0.072 / 0.45 | 14.6 / 0.063 / 0.57 | 0.556 |
| 0.27 | 12.1 / 0.104 / 0.65 | 11.1 / 0.037 / 0.40 | 7.9 / 0.045 / 0.35 | 14.8 / 0.065 / 0.58 | 0.496 |
| **0.28** | 13.2 / 0.098 / 0.66 | 11.9 / 0.002 / 0.30 | 7.9 / 0.025 / 0.28 | 15.0 / 0.064 / 0.59 | **0.457** |
| 0.29 | 14.9 / 0.105 / 0.72 | 13.9 / 0.039 / 0.48 | 8.7 / 0.024 / 0.30 | 15.2 / 0.058 / 0.57 | 0.518 |
| 0.30 | 16.9 / 0.119 / 0.82 | 16.4 / 0.072 / 0.65 | 10.2 / 0.031 / 0.36 | 15.4 / 0.052 / 0.56 | 0.598 |

LODO at dev: every held-out data set selects C_r = 0.28 from the other three -> LODO mean J 0.457 = in-sample. The
coarse/dev shift (0.26 -> 0.28) is driven by the single-case F2 and Darr whole-section t_cd (one number each); station
rms prefers 0.26-0.27 for UF/F2/KAIST and 0.27-0.28 for Darr. So the fitting set determines C_r to about +-0.01
(+-4 %) once the resolution is fixed; the dev value 0.28 is adopted (= the c15f value obtained before from all nine
data sets, now from the fitting set alone).

## Final (session 2026-11-13): c16f = c15f + vapour non-equilibrium ('ja3'); constants from the fitting set only

Closure (preset `c16f`; runs stored as `c16n3:C_r=0.28,K0=10`), q'' to the fluid, T_sat(P), x_e from the node density:
* film boiling (T_w >= T_MFB), two-phase nodes: q = max(h_f (T_w - T_sat), DB(G x_a)(T_w - T_v))
  - renewal film law h_r = C_r sqrt(k_v cp_v G/D) (saturated vapour), **C_r = 0.28** (fitted: UF, F2, Darr, KAIST
    incl. Fig. 4-4; dev resolution; LODO: every held-out set selects 0.28);
  - vertical tubes in 1 g: h_f = (h_r^3 + h_Bv^3)^(1/3), h_Bv = 0.943 [k^3 rho_v (rho_l - rho_v) g h_fg'/(z mu dT)]^(1/4)
    (Bromley vertical wall, film props, no constant); horizontal and low-g tubes: h_f = h_r;
  - dispersed-flow vapour term DB(G x_a) with saturated-vapour properties (Dittus-Boelter, no property-ratio factor),
    vapour at T_v;
  - non-equilibrium: x_a = x_e (1 + x_e^K)^(-1/K) (Darr & Hartwig 2019 Eq. 7), K = K0/Ja_w,
    Ja_w = cp_vf (T_w - T_sat)/h_fg, T_v = T_sat + (x_e/x_a - 1) h_fg/cp_vf (their Eq. 9 with the film-temperature cp),
    **K0 = 10** (taken from Darr & Hartwig's LH2 K ~ 2 at T_w - T_sat ~ 200 K; KAIST-A admissibility K0 >= 5; not
    fitted to our data);
* superheated-vapour nodes: h = DB(G, node props) (T_w/T_f)^(-n_T) x_a^0.8 (T_w - T_v)/(T_w - T_f), Taylor (1970)
  n_T = 0.57 - 1.59/max(z/D, 2); x_e = 1 + cp_e (T_f - T_sat)/h_fg, x_a, T_v as above (cp at (T_f + T_sat)/2);
* rewet T_MFB = T_c + beta (T_c - T_l), beta = e_l/e_w (contact temperature at the critical point; no constant);
* CHF Jin (2019) Eq. 12 (sign corrected), transition q = q_CHF theta^0.5 + q_MFB (1 - theta^0.5), nucleate
  DB_l(G(1 - x)) dT + (A dT)^3 (Cooper-type A).
Fitted constants: 1 (C_r). Literature-transferred: K0 (1). Fixed exponents/coefficients from the cited correlations.
Rejected this session: Froude-gated gravity factor (c16g: no gain in coupled runs, LODO worse), any horizontal Bromley
term (3-5x too strong a priori), Darr-Hartwig K(Re_l) (starves dense cryogens), 'ja' with saturated cp (starves
near-critical LH2), 'ja2' (two-phase only; inactive).

Dev resolution, c15f (C_r 0.28, previous final) vs c16f (station rms K / whole-section t_cd MARE / J; UF with the 1.3x
horizon `devH`):

| set | c15f | **c16f** |
|---|---|---|
| UF (fit) | 13.2 / 0.098 / 0.66 | 13.2 / 0.098 / 0.66 |
| F2 (fit) | 11.9 / 0.002 / 0.31 | 11.9 / 0.002 / 0.30 |
| Darr (fit) | 7.9 / 0.025 / 0.28 | 7.9 / 0.025 / 0.28 |
| KAIST full history (fit, 3) | 15.5 / 0.050 / 0.55 | 15.4 / 0.053 / 0.56 |
| KAIST Fig. 4-4 (fit, 6) | 14.8 / 0.073 / 0.61 | 14.6 / 0.074 / 0.61 |
| fitting-set mean J (4 sets) | 0.457 | 0.457 |
| GRC-H2 3b (disc.) | 15.7 / 0.065 / 0.61 | **10.3** / 0.069 / **0.49** |
| GRC-H2 tier 2, 7 tests (disc.) | 58.4 / 0.382 / 2.73 | 52.8 / 0.354 / 2.50 |
| GRC-CH4O2 T10 (disc.) | 17.2 / 0.306 / 1.45 | 17.2 / 0.307 / 1.45 |
| NBS-LH2 (disc.) | 33.9 / 0.047 / 1.01 | **23.7 / 0.015 / 0.64** |
| NBS-LH2sub, 5 (disc.) | 24.8 / 0.049 / 0.78 | 28.9 / 0.062 / 0.93 |
| NBS-LN2, 3 (disc., t_cd only) | 0.057 / 0.38 | 0.060 / 0.40 |
| discussion-set mean J (6) | 1.160 | 1.069 |

KAIST measured fluid temperature (dev, model node T_f vs centre-line TC): LN2 6 A rms 16.3 / B 16.8-16.9 K, LAr 12
A 15.7-15.8 / B 22.6-22.9 K, identical for both closures (the B errors are HEM transport, not closure).
Solver time (dev, all 40 runs): 158 -> 188 min (expression 0.2 -> 2.0 MB for N2; the film-temperature cp fits are
duplicated in the expression language, which has no `let`).
Plots: `results_dev/plots/overlay_final16f_<set>_dev.png` (c15f vs c16f, dev, every data set), `overlay_s7_<set>_coarse.png`
(c15f, c16n3 C_r 0.26, c16g), `overlay_s5gn_<set>_coarse.png` (c15f, c16g, c16n 'ja', c16n2), boiling-coefficient
scatter `analysis/redesign/figs/grav_C_per_case.png`.

Remaining mismatches: KAIST A N2/O2 ~25 % fast and Ar on time in every variant (the early-A heat flux is set by DB(Gx)
at the high HEM quality at 1 m, case scatter of C 0.22-0.36); KAIST B stair-steps (HEM transport); UF c10 knee (143 K
vs 129 K contact rule); near-critical subcooled LH2 (NBS fig06/07) over-corrected by the non-equilibrium term
(too slow by 1-3 s); GRC-H2 tier 2 (Re-derived constant flow) and CH4O2 T10 remain rig/BC-limited.

## Paper runs (session 2026-11-14): c16f at devH on every set, smoothed GRC-H2 BC, comparison closures, ablations

Scripts: `analysis/redesign/run_paper16{,b,c,d}.sh`; numbers, tables and figures: `analysis/paper_c16.py`
(copied to `notes/paper16/`). Scoring change: LH2 wall readings below 30 K are not scored (GRC-H2 diode floor, NBS
low-T thermocouple readings), `DevCase.rms_min_T`.

* **GRC-H2 smoothed BC** (`grch2sm`): 3b meter flow -> isotonic (monotone, least-squares) fit -> Gaussian 0.5 s; mass
  0.1256 vs 0.1257 kg; 3b with its own smoothed flow and PT3/PT4, others the smoothed shape scaled to the Re flow at
  the record end; horizon 1.3x. c16f: station RMS 26.0 K, whole-line t_cd MARE 0.192, SD17 1.5-8.2 s late, SD18 within
  0.2-4.8 s, gap SD18-SD17 -3.7..-1.1 s (data +1.6..+4.0). Measured (unsmoothed) 3b: 16.9 / 4.4 K, gap -1.1 s.
* Comparison closures (devH, same BC): vapor DB at full G and Darr-Hartwig both put SD18 after SD17 in all eight GRC
  tests (gaps 1.6-5.4 / 0.4-7.0 s; RMS 29.8 / 41.2 K) -> the quench order is a limit of c16f, not of the HEM BC.
* Ablations (fit / prediction mean J): c16f 0.459 / 0.958; no NE 0.459 / 0.991; no Taylor on vapor nodes 0.466 /
  0.916; Taylor also on dispersed term 0.470 / 1.325; Katto CHF 0.573 / 1.050; horizontal Bromley full perimeter
  0.611 / 0.724; stratified wetted fraction + Bromley 0.490 / 0.722 (both gravity versions win the prediction mean
  only through CH4 T10; rejected on the fitting set).
* Grid / dt checks (`notes/paper16/grid.csv`): N doubled <= 5.6 K / 4.6 % (KAIST A); hydrogen N halved (N = 60 H2
  networks exceed the bridge string limit) GRC 5.0 K / 1.8 %, NBS-LH2 up to 12 K / 19 % (s1); dt halved <= 4.9 K
  (UF / Darr upstream) and 7.9 K (NBS s4), t_cd <= 3.3 %.

## Session 2026-11-14 (paper restructuring; reader review)

Paper cut and reordered (7 sections: intro, data, correlation with constants table + algorithm table, simulations/fit,
results, discussion [homogeneous model / boundary conditions / limitations], conclusions); model-selection table, Phi,
common error sources and per-case detail moved to the supplement (S5, S6, S8-S10). New analyses, all with c16f:

* **KAIST B flat sections are HEM mass conservation, not numerics** (`analysis/paper_c16.py kaist` ->
  `results_dev/paper16/kaist_starved.csv`, Fig. 3 lower row, supplement S9). When the plateau starts the first
  3.75-4.25 m (tier 1) have rewetted (film law independent of x and z -> near-simultaneous rewet); the rewetted section
  fills with liquid at the plug speed G/rho_l (0.06-0.09 m/s): mdot_out/mdot_in 0.10-0.17 for 21-34 s (tier 2: 0.09-0.26,
  7-44 s), 84-90 % of the inflow stored; before it a burst (5-s mean outflow 1.6-2.3x inflow) that drops the far wall by
  20-26 K in 12 s. Same interval with N = 56 and with dt = 0.125 s (LN2 case 6: 128-161 / 127-161 / 127-163 s).
* **Measured-flow BC** (`OFCHILL_KAIST_BC=measured`, runs in `results_dev/kaist_bc_measured/`, `analysis/dev_kaist_bc.py`):
  the flat sections remain (LN2 6 153-180 s, out/in 0.04; LAr 12 194-213 s, 0.04; LOX 1 106-116 s, 0.16); station rms
  10.9-24.1 K.
* **Transition exponent** (`c16n3:C_r=0.28,K0=10,m=1`, devH, fitting set; `analysis/dev_transition.py`): linear
  interpolation gives mean rms 11.9 K (m = 0.5: 12.0), whole-section t_cd MARE 6.8 % (4.8 %), mean J 0.52 (0.46);
  station rms changes <= 3.8 K, station t_cd <= 8.4 % of the data t_cd. The exponent is disclosed in the paper as set
  from the UF transition branch, not fitted in the simulations.
* **Algorithm table check** (`analysis/check_algorithm_table.py`): scalar implementation written from Table 3 vs the
  closure, 8 contexts x 4000 random states: max relative difference of q'' 4.9e-12.
* Darr & Hartwig constant count verified from the preprint text: "The coefficients c1 - c10 and p are fit to the data"
  (film-boiling law only; rewet and nucleate constants are inherited).

### Second cut (same day, reader feedback 2)
Paper cut to 19 pages (body 349 numbered lines): constants table dropped (Section 3.4 keeps the count in text), the
algorithm table replaced by a two-column table of regimes and their equations (Table 2; CHF, vapour-node and
film-boiling max formulas now only there; J and S inline), chilldown-time figure moved to the start of Results
(Fig. 2), comparison with published correlations is 5.1, term ablations only in supplement S5, limitations as one
paragraph, figure heights reduced. Supplement cross-references updated (Eq. 5 rewet, Fig. 4 KAIST, Table 2).

### Layout pass (same day, reader feedback 3)
Floats follow the paragraph that cites them (`flafter`); Table 2 is now only the five regimes with one equation per
line, its definitions and limits moved to a text subsection 3.5; Fig. 1 height 3.7 -> 3.05 in so that it fits on
page 2 after the regime paragraph; "data set" instead of "rig" in the fitting rule; Section 6 named with the two
questions in the introduction. Still 19 pages.
