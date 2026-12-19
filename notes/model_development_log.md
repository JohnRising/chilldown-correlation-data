# Closure development log (phase B/C of notes/model_development_plan.md)

Solver OpenFLUME 0.4.1, lagged closure inputs (`OFCHILL_CLOSURE_STATE=lagged`), development resolution `dev`
(ofchill/devset.py), scoring ofchill/devscore.py (J = 1 at 20 K station RMS / 15 % whole-section t_cd error; lower is
better; tier J = mean over data sets). Results in `results_dev/<variant>/` (git-ignored).

Baseline `spec11` (submitted paper), dev resolution: tier-1 J 1.02, tier-2 J 1.26. Per data set (J):
UF 0.54, KAIST 2.98, GRC-H2 3b 0.87, GRC-CH4O2 T10 0.41, NBS-LH2 1.01, NBS-LH2sub 0.77, NBS-LN2 0.54 (tier 1);
Darr 0.34, F2 0.23, GRC-H2 (7 tests) 3.07, KAIST Fig. 4-4 1.41 (tier 2).

## Infrastructure (2026-11-11)

* `ofchill/closures.py: make_closure12` - new, separate builder for the development family `c12*`; the spec11 path
  (`make_boiling_closure`) is untouched. `c12base` reproduces spec11 exactly: numerical evaluation on 20 000 random
  states for 10 case contexts (all orientations / fluids) gives max relative difference 0.0. spec11 config hashes
  re-verified after the change (`analysis/dev_hashcheck.py`: 40/40 identical).
* Options (structural, given as `c12:opt=value,...` on the devset command line): `vprop` (vapour property-ratio
  correction), `floor` (two-phase vapour floor), `grav`, `gmix` (gravity term and its combination), `strat`
  (stratified wetted fraction), `chf`, `dry` (dry-out treatment). Numeric parameters as before (`name:k=v`).
* `analysis/dev_regimes.py` - regime / term activity (share of conductor-time and of heat removed per regime),
  re-evaluating the closure on the saved node states; `analysis/dev_apriori12.py` - a-priori term magnitudes per
  data set (`results_dev/apriori12.md`); `analysis/dev_batch.sh` - sequential batch driver.

## Literature check for H1 (verified locally)

* Lienhard, A Heat Transfer Textbook v6.00 (lit/raw/AHTTv600.txt), Eq. (7.45), citing Petukhov (1970) and
  McEligot (1986): for gases, Nu = Nu_b (T_b/T_w)^n, n = 0.47 for heating (T_w > T_b), valid 0.27 <= T_b/T_w <= 2.7;
  n = 0 for cooling. Properties at the bulk temperature.
* Taylor, M. F. (1970) NASA TM X-2145, Eq. (5) (downloaded from NTRS, lit/raw/taylor1970_tmx2145.pdf, equation
  read from the page image): Nu_b = 0.023 Re_b^0.8 Pr_b^0.4 (T_s/T_b)^-(0.57 - 1.59/(x/D)), heat addition to H2, He,
  N2 for 1 < T_s/T_b < 23 and 2 < x/D < 252 (outside the near-critical region); 4900 coefficients, 90 % within
  +-25 %. Originally Taylor (1968) NASA TN D-4332 (not checked). For heat extraction (T_s/T_b < 1) no correction.
* McEligot, Magee & Leppert (1965) (n = 0.5) - not checked (cited only via Taylor's reference list and Lienhard).

Chosen form (no fitted constant): Taylor's Eq. (5), because its validated range covers the LH2 temperature ratios
(T_w/T_b up to ~10 in GRC-H2 / NBS), with z (distance from the line inlet) as x. Sensitivity: n = 0.47 constant.

Consistency check (computed with CoolProp, D = 10.2 mm, G = 30 kg/m2 s): the classical reference-temperature
alternative - all properties at the film temperature T_f = (T_w + T_b)/2 with the Reynolds number formed with the
BULK velocity (Re_f = rho_f V_b D/mu_f) - gives the same reduction, because (rho_f/rho_b)^0.8 ~ (T_b/T_f)^0.8:
LH2 (T_b 22 K, T_w 150 K): film-props DB at the mass flux G = 1.13 x bulk DB, times (rho_f/rho_b)^0.8 -> ~0.38;
Taylor 0.37, Petukhov 0.41. N2 (T_b 90 K, T_w 200 K): Taylor 0.66, Petukhov 0.69. Using film properties with the
mass flux G (as an uncorrected "film-temperature DB" would) instead INCREASES h (x1.0-1.3) - that is not the
established variable-property result for gas heating.

## A-priori term magnitudes (`results_dev/apriori12.md`, c12 family at representative conditions)

* KAIST (1 g horizontal, G 25-80): forced film law 37-130 W/m2K, Bromley 140-245, cube sum 145-255 (spec11);
  data-implied film-boiling h 38-88. Zivi/Biberg wetted fraction at x = 0.1/0.3/0.6: 0.44-0.54 / 0.29-0.38 /
  0.19-0.24 (Steiner void fraction gives +0.01-0.07). Katto-Ohno CHF 20-31 kW/m2 at 1 m, 1.9-5 at 6.5 m;
  Jin Eq. 12 31-44 at both (measured quench peaks 16-36 at both stations).
* UF (low g): forced film law 50-230; vapour floor DB(G x) exceeds it at x >= 0.3 (not reached at the stations,
  x_eq ~ 0.02 during film boiling). Katto 115-195 kW/m2 vs measured 75-123 (a-priori t05: Katto/measured 1.66);
  Jin 61-72 (0.6-0.8 x measured).
* GRC-H2 (LH2, vertical): forced film 230-320, Bromley-vertical 130-180, vapour floor 140-590 (Taylor-corrected
  50-210), superheated-vapour DB 910 (Taylor 550-570) at T_w 150 K.
* NBS-LH2 (G ~ 250): vapour floor 930-3900 dominates the film law (630-830); Taylor x 0.38.
* Stratification at 0.05 g (F2, G 60): Froude blend s ~ 0.4, wetted fraction 0.35-0.74 - the strat option is
  NOT neutral for F2.

## Regime activity of spec11 (analysis/dev_regimes.py, first look: UF c7, KAIST LN2 6, GRC-H2 3b)

Share of heat removed within the data horizon:

| data set | vapour node DB | FB forced-dominated | FB gravity-dominated | FB vapour-floor | TB | NB | liquid |
|---|---|---|---|---|---|---|---|
| UF c7 | 0.013 | 0.779 | 0 | 0.013 | 0.151 | 0.041 | 0.002 |
| KAIST LN2 6 | 0.477 | 0 | 0.271 | 0.084 | 0.144 | 0.024 | 0 |
| GRC-H2 3b | 0.709 | 0.084 | 0.002 | 0.193 | 0.008 | 0.003 | 0 |

GRC-H2 3b is ~90 % vapour convection (superheated-vapour DB + two-phase floor) in spec11; KAIST ~50 % vapour-node
convection, and the gravity term dominates its film boiling. (Full table for all data sets: below, after the
experiments.)

## Round 1 - one hypothesis at a time (quick subset, dev resolution)

Quick subset: KAIST full histories LN2 6, LAr 12, LOX 1 (tier 1) + LOX 12 (tier 2, matched by the substring
filter), GRC-H2 3b (tier 1) + 7b (tier 2), UF 10 tests, GRC-CH4O2 T10. Table (`analysis/dev_table.py`,
aggregates recomputed on the common case subset): `results_dev/table_round1.md`. J per data set:

| tier / set | spec11 | c12v (H1) | c12s (H2) | c12j (H3) | c12u (H4) |
|---|---|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.351 | 0.551 | 0.486 | 0.397 |
| 1 GRC-H2 3b | 0.871 | **2.41** | 0.871 | 0.856 | 0.871 |
| 1 KAIST | 2.98 | 2.95 | 2.89 | **0.816** | 2.98 |
| 1 UF | 0.541 | 0.533 | 0.541 | 0.507 | 0.541 |
| 1 subset mean | 1.20 | 1.56 | 1.21 | **0.666** | 1.20 |
| 2 GRC-H2 7b | 1.88 | **0.537** | 1.88 | 1.87 | 1.88 |
| 2 KAIST LOX 12 | 0.67 | 0.676 | 0.853 | 1.17 | 0.682 |

Station diagnostics (KAIST t_cd model/data [s]; GRC-H2 SD18 - SD17 t_cd gap model/data [s], station RMS [K]):

| | spec11 | c12v | c12s | c12j | c12u |
|---|---|---|---|---|---|
| LN2 6 A / B | 71 / miss (131 / 219) | 78 / miss | 85 / miss | 69 / 215 | 71 / miss |
| LAr 12 A / B | 74 / miss (125 / 249) | 77 / miss | 95 / miss | 70 / 249 | 72 / miss |
| LOX 1 A / C2 / B | 54 / 134 / 154 (81 / 130 / 153) | 57 / 139 / 155 | 64 / 139 / 155 | 51 / 128 / 149 | 54 / 134 / 154 |
| H2 3b gap; RMS 17/18 | -1.8 (+2.5); 14/32 | -5.4; **57**/9 | as spec11 | -1.9; 14/33 | as spec11 |
| H2 7b gap; RMS 17/18 | -6.9 (+2.8); 24/71 | **+0.3**; 17/25 | as spec11 | -7.0; 24/71 | as spec11 |
| UF RMS / mean abs t130 err | 12.13 / 1.21 | 12.09 / 1.22 | 12.13 / 1.21 | 11.75 / 1.17 | 12.13 / 1.21 |

### E1 (H1) c12v: Taylor property-ratio correction on both vapour-DB terms
* Hypothesis: wall-to-vapour convection in strongly heated vapour is over-predicted by bulk-property DB; the
  established gas-heating correction (Taylor 1970 Eq. 5) removes the excess, in particular for LH2.
* Result: fixes the GRC-H2 station order in 7b (gap +0.3 s vs data +2.8 s; RMS 24/71 -> 17/25 K) and SD18 in 3b
  (RMS 32 -> 9 K), but SD17 in 3b becomes far too slow (t_cd 19.7 vs 10.9 s, RMS 57 K). Node inspection
  (`analysis/dev_node.py`) and the data-implied h (`analysis/dev_implied_h.py`): at SD17 the data need
  h = 500-950 W/m2K (rising as T_w falls) between 2 and 9 s; in spec11 that was supplied by the vapour terms
  (superheated-vapour DB 1000-1150 for 3 s, then the floor DB(G x) 500-1050); with the correction the node is in
  two-phase film boiling on the film law (forced 200-430 + vertical Bromley 160-200), about half the data. So
  spec11 got 3b SD17 right through the vapour terms that H1 identifies as too large elsewhere (SD18, 7b) - the LH2
  film boiling near the inlet is under-predicted by the N2-calibrated film law (failure mode 4b). KAIST, UF, CH4
  essentially unchanged (KAIST A +3-7 s).
* Decision: physically required (literature form, no constant), keep; the LH2 low-quality film law needs work.

### E2 (H2) c12s: stratified wetted fraction (Zivi/Biberg + Froude blend), area-weighted with vapour convection
* Result: KAIST A later (LN2 71 -> 85 s, LAr 74 -> 95 s, LOX 54 -> 64 s; data 131/125/81), KAIST RMS 29.9 ->
  26.0 K; B still misses (CHF). CH4O2 worse (J 0.41 -> 0.55: st2 slower). Less than the earlier spec11s
  (max(f h_film, h_V), LN2 A 109 s) because the dry part now adds h_V = DB(G x): node inspection at KAIST A shows
  x = 0.4-0.75 and f = 0.16-0.27 during film boiling, so the uncorrected vapour floor (60-120 W/m2K) dominates
  -> H1 and H2 must be combined.
* Decision: keep for combination (E5).

### E3 (H3) c12j: Jin (2019) Eq. 12 CHF (no heated length)
* Basis: Jin's thesis Sec. 3.1 - chilldown quench-peak CHF from six facilities (KAIST L = 1 and 6.5 m, Kawanami
  incl. microgravity, Johnson, Yuan, Darr 2015 = the UF tube, L/D 7-640), correlated without L because the
  heated-length forms failed across L/D; exponent sign corrected (+0.268, consistent with his ~35 kW/m2).
  Caveat: KAIST quench data were part of Jin's fit (not our fitted constant, but not independent of KAIST).
* Result: KAIST tier-1 J 2.98 -> 0.82 (B completes: LN2 215/219 s, LAr 249/249 s), UF slightly better (RMS 11.75,
  t_cd 0.064), GRC-H2 neutral, CH4O2 slightly worse (0.41 -> 0.49), LOX 12 (tier 2) worse (B 357 vs 408 s: with A
  still too fast, the earlier far-station quench now shows).
* Decision: adopt (largest single gain; physically argued; zero fitted constants).

### E4 (H4) c12u: dry-out without clip and taper (u_l = G(1-x)/rho_l -> 0)
* Result: neutral everywhere (largest change CH4O2 J 0.41 -> 0.40; LOX 12 0.67 -> 0.68); no solver stalls.
* Decision: adopt for parsimony (removes the two numerical parameters x_ul_max = 0.9, x_dry = 0.95).

### E5 (H1+H2) c12sv and (H1+H2+H3) c12svj; E6 (H2': no gravity term) c12gju

| | spec11 | c12sv | c12svj | c12gju (old horizon) |
|---|---|---|---|---|
| KAIST LN2 6 A / B t_cd (data 131 / 219) | 71 / miss | 111 / miss | 108 / miss | 102 / miss |
| KAIST LAr 12 A / B (125 / 249) | 74 / miss | 115 / miss | 107 / miss | 130 / miss |
| KAIST LOX 1 A / C2 / B (81 / 130 / 153) | 54 / 134 / 154 | 70 / 143 / 158 | 67 / 132 / 153 | 69 / 130 / 151 |
| KAIST A RMS LN2 / LAr / LOX [K] | 34 / 31 / 34 | 15 / 8 / 20 | 16 / 11 / 22 | 19 / 11 / 22 |

* Combining H1 with H2 removes most of the station-A error (the dry-part vapour floor is now Taylor-corrected).
* Jin's CHF did not rescue B in the combined variants. Node inspection at B (LN2 6): the model's mass flux at B
  oscillates strongly (G 3-260 kg/m2 s within 5 s, HEM density-wave-type oscillation), the wall is 40-50 K too hot
  when the liquid front arrives (~185 s; structural, failure mode 3: vapour 15-25 K too hot), and quench follows
  ~5-10 s after the end of the record (B at 122 K at 220 s in c12gju; data 97 K). The record ends at 224 s, 5 s
  after the data t_cd of 219 s, so a model a few per cent late is scored as a MISS (capped error 1.0 -> J_tcd 6.7
  for that case). This scoring artefact rewarded variants whose excessive film boiling (Bromley 140-245 W/m2K)
  compensates the too-hot wall at B.
* Jin (2019, thesis Sec. 2.3/4.x) reports top-bottom wall differences < 10 K at location C (5 m) and argues that
  the flow is vapour-shear dominated (dispersed / inverted annular) for most of the chilldown; gravity-dominated
  patterns occur only briefly at each location. This argues against the stratified wetted-fraction picture
  (H2 as formulated) for KAIST (D = 10.2 mm) and for simply dropping the external-cylinder Bromley term (H2'):
  for the lowest-flow UF test the paper already noted the Bromley term predicts a 1-g/low-g ratio of 2.4 whereas
  Darr et al. (2016) report at most 1.33.

**Harness change (2026-11-12): KAIST model horizon = 1.3 x data record** (`devset.KAIST_HORIZON`; boundary
schedules held at their last value; RMS still over the data record; P_ref/beta unchanged). All KAIST runs are
repeated with the new horizon (spec11 included); earlier KAIST numbers above are with horizon 1.0.

### E7: H1 (c12v) on the seven GRC-H2 tests

t_cd model/data [s] (station RMS K):

| test | spec11 SD17 | spec11 SD18 | c12v SD17 | c12v SD18 |
|---|---|---|---|---|
| 1b | 11.8/26.8 (85) | 8.1/29.4 (127) | 22.4/26.8 (35) | 15.1/29.4 (99) |
| 3b (tier 1, measured mdot) | 12.2/10.9 (14) | 10.4/13.4 (32) | 19.7/10.9 (57) | 14.3/13.4 (9) |
| 6b | 7.0/10.8 (55) | 5.3/13.8 (74) | 13.7/10.8 (18) | 8.6/13.8 (54) |
| 7b | 9.7/9.3 (24) | 2.8/12.2 (71) | 11.9/9.3 (17) | 12.2/12.2 (25) |
| 8b | 5.4/5.5 (29) | 2.3/7.1 (56) | 8.8/5.5 (20) | 5.4/7.1 (31) |
| 12b | 8.0/14.7 (66) | 5.5/17.8 (92) | 15.1/14.7 (23) | 9.9/17.8 (69) |
| 15b | 6.5/7.0 (28) | 2.4/9.5 (62) | 9.7/7.0 (16) | 6.9/9.5 (33) |
| 16b | 9.9/17.2 (62) | 6.2/21.2 (101) | 17.6/17.2 (19) | 13.2/21.2 (68) |

* H1 removes most of spec11's over-prediction at SD17 in the six constant-mdot tests (SD17 RMS 24-85 -> 16-35 K,
  t_cd within -16 %...+60 %), but SD18 still chills first in 6 of 8 tests. Node inspection (12b, SD18): the
  model cools SD18 from 249 to 50 K within 9 s by superheated-/saturated-vapour convection at G = 84 kg/m2 s
  (h 750-890 after the Taylor factor), whereas the data show h rising slowly from 20-40 to 450 W/m2K over the same
  9 s. In the tier-2 tests the mass flux is a constant reconstructed from a Reynolds number (D2) and applied from
  t = 0; the slow initial cooling at SD18 in the data is consistent with a flow that ramps up (and an upstream feed
  line that delivers warm vapour first), which the constant-mdot BC cannot represent. In 3b (measured mdot) SD18 is
  right with H1 (RMS 9 K). The residual tier-2 SD18 error is therefore attributed mainly to the reconstructed BC,
  not used to tune the closure.
* 3b SD17 and 7b SD17 (both ~0.37 m from the test-section inlet): data-implied h 500-950 W/m2K, rising as T_w
  falls, at x_eq 0.03-0.85 in the model; the film law + vertical Bromley gives 300-560, falling as T_w falls
  (film-temperature properties of H2). This is the one place where H1 makes things worse; the likely causes are
  (i) the LH2 film law magnitude/trend (the film law was calibrated on LN2 only), (ii) the unknown inlet state
  (the feed line upstream of the vertical test section chills down at the same time; the model's inlet is
  saturated liquid from t = 0). Not resolved (see remaining failures).

## Regime activity of spec11, all tier-1/2 cases (`results_dev/spec11/regimes.md`)

Share of the heat removed from the wall within each case's data record (mean over cases), by the closure branch
that sets h (re-evaluation of the closure on the saved node states; median |h_re/h_saved - 1| 0.002-0.09, the
difference being G interpolated linearly between inlet and outlet):

| data set | vapour node DB | FB, forced film law | FB, gravity term dominant | FB, vapour floor DB(Gx) | transition | nucleate | liquid |
|---|---|---|---|---|---|---|---|
| UF | 0.013 | 0.859 | 0 | 0.017 | 0.087 | 0.024 | 0 |
| F2 | 0.016 | 0.747 | 0 | 0.052 | 0.118 | 0.066 | 0 |
| Darr | 0.018 | 0.789 | 0.002 | 0.018 | 0.138 | 0.035 | 0.002 |
| NBS-LH2 | 0.949 | 0.001 | 0 | 0.043 | 0.006 | 0.001 | 0 |
| NBS-LN2 | 0.635 | 0.010 | 0.011 | 0.188 | 0.140 | 0.017 | 0 |
| NBS-LH2sub | 0.936 | 0.005 | 0 | 0.050 | 0.007 | 0 | 0.002 |
| KAIST | 0.421 | 0.003 | 0.276 | 0.042 | 0.198 | 0.060 | 0 |
| GRC-H2 | 0.677 | 0.084 | 0 | 0.226 | 0.005 | 0.008 | 0 |
| GRC-CH4O2 | 0.009 | 0.021 | 0.429 | 0.032 | 0.430 | 0.079 | 0 |

Findings: (i) the film law (calibrated on UF) carries 75-86 % of the heat only in the three low-g/1-g UF-tube
sets; (ii) the vapour terms (superheated-vapour DB + two-phase floor) carry 65-99 % in NBS and GRC-H2 and ~46 %
in KAIST - their form matters as much as the film law; (iii) the gravity term dominates film boiling only in the
1-g horizontal sets KAIST and GRC-CH4O2 and is negligible in the vertical sets (Darr 0.2 %, GRC-H2 0 %);
(iv) transition boiling carries 9-43 % (largest in CH4O2, whose R5 T_MFB = 201 K is close to the initial wall
temperature).

## Round 2 - KAIST re-run with the 1.3 x horizon; combinations (quick subset, dev resolution)

`results_dev/table_round2.md` (common cases; c12u KAIST still at the old horizon). J:

| tier / set | spec11 | c12v | c12s | c12j | c12sv | c12svj | c12gju | c12gvju |
|---|---|---|---|---|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.351 | 0.551 | 0.486 | 0.414 | 0.428 | 0.872 | 0.995 |
| 1 GRC-H2 3b | 0.871 | 2.41 | 0.871 | 0.856 | 2.41 | 2.41 | 0.874 | 2.55 |
| 1 KAIST | 0.962 | 1.02 | 0.995 | 0.816 | 1.07 | 0.705 | 0.646 | 0.797 |
| 1 UF | 0.541 | 0.533 | 0.541 | 0.507 | 0.533 | 0.509 | 0.507 | 0.509 |
| 2 GRC-H2 7b | 1.88 | 0.537 | 1.88 | 1.87 | 0.537 | 0.530 | 1.84 | 0.555 |
| 2 KAIST LOX 12 | 0.67 | 0.676 | 0.853 | 1.17 | 0.854 | 0.592 | 0.803 | 0.352 |

KAIST t_cd model/data [s] (station RMS K), horizon 1.3:

| | spec11 | c12j | c12sv | c12svj | c12gju | c12gvju |
|---|---|---|---|---|---|---|
| LN2 6 A | 71/131 (34) | 69/131 (35) | 111/131 (15) | 108/131 (16) | 102/131 (19) | 131/131 (11) |
| LN2 6 B | 234/219 (23) | 215/219 (24) | 258/219 (19) | 233/219 (21) | 226/219 (21) | 252/219 (22) |
| LAr 12 A | 74/125 (31) | 70/125 (32) | 115/125 (8) | 107/125 (11) | 130/125 (11) | 148/125 (21) |
| LAr 12 B | 278/249 (23) | 249/249 (23) | 324/249 (24) | 267/249 (27) | 260/249 (22) | 278/249 (20) |
| LOX 1 A | 54/81 (34) | 51/81 (37) | 70/81 (20) | 67/81 (22) | 69/81 (22) | 83/81 (7) |
| LOX 1 B | 154/153 (31) | 149/153 (32) | 158/153 (28) | 153/153 (29) | 151/153 (30) | 150/153 (28) |

* With the 1.3 x horizon spec11's KAIST B completes 7-12 % late instead of "missing": spec11 KAIST tier-1 J
  2.98 -> 0.96. **Most of the KAIST "miss" failure mode (2) of spec11 was a scoring artefact of the record length**;
  the physical part is A being ~40 % early (A RMS 31-34 K) and B 7-12 % late.
* Jin's CHF (H3) still helps B (c12j: B on time) and is needed in combination with any reduction of the 1-g film h
  (c12sv -> c12svj: B +18 % -> +6 % LN2, +30 % -> +7 % LAr).
* Dropping the gravity term entirely (c12gju, c12gvju) is as good or better for KAIST but doubles the GRC-CH4O2
  error (st4 t_cd +19 %; J 0.41 -> 0.87-1.00): in CH4O2 the film-boiling stations run at low x_eq (0.1-0.2) with
  G ~ 140, where the wetted fraction is high (0.7) and the gravity term is a real contribution. The stratified form
  (c12s*: gravity film boiling on the wetted fraction from the void fraction, vapour convection elsewhere) keeps
  CH4O2 (0.41-0.43 with H1) and fixes KAIST A -> it is the physically consistent combination of both data sets.
* GRC-H2 3b (tier 1) dominates the tier-1 mean with H1 (J 0.87 -> 2.41 from SD17 alone), while H1 improves the other
  seven GRC-H2 tests and SD18 of 3b. The GRC facility has a flow-control manifold (11.4 kg, 4 orifices, 6 valves)
  between the liquid flow meter and the test section that the pre-registered case omits; the BC sensitivity is
  checked in `analysis/dev_grch2_bc.py` (results below), not used for J.

## Round 3 - full tiers 1 + 2 (dev resolution) for the two structural candidates

* c12gvju: H1 (Taylor) + H2' (no gravity term at all) + H3 (Jin CHF) + H4 (no clip/taper)
* c12svju: H1 + H2 (stratified wetted fraction; Bromley gravity term only on the wetted part, cube-sum with the
  forced law; vertical: spec11's vertical-wall Bromley term) + H3 + H4

J per data set (spec11 KAIST tier 2 still at the old horizon - re-run queued):

| tier / set | spec11 | c12gvju | c12svju |
|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.995 | 0.429 |
| 1 GRC-H2 3b | 0.871 | 2.55 | 2.41 |
| 1 KAIST | 0.962 | 0.797 | 0.705 |
| 1 NBS-LH2 | 1.01 | 1.00 | 1.00 |
| 1 NBS-LH2sub | 0.765 | 0.761 | 0.753 |
| 1 NBS-LN2 | 0.542 | 0.573 | 0.354 |
| 1 UF | 0.541 | 0.509 | 0.509 |
| **TIER 1** | **0.728** | 1.03 | 0.881 |
| TIER 1 without GRC-H2 3b | 0.705 | 0.773 | **0.625** |
| 2 Darr | 0.340 | 0.847 | 0.369 |
| 2 F2 | 0.232 | 0.458 | 0.364 |
| 2 GRC-H2 (7 tests) | 3.07 | 1.30 | 1.33 |
| 2 KAIST (6) | 1.41 (old horizon) | 0.523 | 0.678 |
| **TIER 2** | 1.26 | 0.782 | **0.686** |

Station RMS [K] / whole-section t_cd MARE: UF 12.1/0.071 -> 11.7/0.065 (both candidates; guardrail met: RMS
-0.4 K, mean |t130 error| 1.21 -> 1.16 s); KAIST tier 1 29.9/0.064 -> 22.1/0.046 (c12svju); NBS-LN2 t_cd
0.081 -> 0.053; Darr 10.2/0.025 -> 9.5/0.039; F2 9.0/0.002 -> 9.2/0.040.

* No gravity term (c12gvju) loses Darr (1-g vertical upflow: t_cd +3...+18 %, the vertical Bromley term adds
  ~15-20 % to the film h there, consistent with Darr et al.'s measured 1-g/low-g ratio <= 1.33), F2 and GRC-CH4O2.
  **Decision: keep a gravity term, in the stratified form for horizontal tubes (c12svju structure).**
* H1 is neutral on NBS (LH2 1.00 vs 1.01; LH2sub 0.753 vs 0.765) although NBS-LH2 heat removal is 95 %
  superheated-vapour convection: the NBS vapour is much warmer (T_w/T_b ~ 1.2-2.5 -> factor 0.6-0.9) than in the
  short GRC section (T_w/T_b ~ 5-10).
* Offline term checks on the c12gvju runs (`analysis/dev_termdiff.py`, heat-weighted |dh/h|): the laminar Nu floor
  4.36 k_vf/D changes h by < 1e-4 in every data set -> **dropped** (c12f = c12svju without it); the two-phase vapour
  floor DB(G x) matters (KAIST 9 %, GRC-H2 12 %, CH4O2 2 %, UF/Darr/F2 < 1.5 %) -> **kept** (H5: keep, Taylor-
  corrected); Taylor vs constant n = 0.47 (Petukhov / AHTT Eq. 7.45): 9 % in GRC-H2, 3 % KAIST, < 0.2 % elsewhere.

### E8: GRC-H2 boundary-condition sensitivity (not scored; `results_dev/dev_grch2_bc/summary.md`)

Upstream flow-control manifold (0.5 or 2 kg of SS at 250 K ahead of the test section, closure z still measured from
the test-section inlet) and a two-phase inlet x = 0.3:

| test / variant | base SD17 / SD18 t_cd (data 10.9 / 13.4; 7b 9.3 / 12.2) | manifold 0.5 kg | manifold 2 kg | x_in 0.3 |
|---|---|---|---|---|
| 3b spec11 | 12.2 / 10.4 | 8.3 / 10.5 | 8.2 / 10.4 | 8.2 / 10.2 |
| 3b c12svju | 19.7 / 14.3 | 17.7 / 12.4 | 16.4 / 12.4 | 18.0 / 12.3 |
| 7b spec11 | 9.7 / 2.8 | 2.8 / 2.7 | 2.6 / 2.7 | 2.3 / 2.6 |
| 7b c12svju | 11.9 / 12.2 | 12.3 / 6.1 | 11.5 / 5.8 | 7.6 / 4.7 |

* With H1 no plausible inlet/manifold BC brings 3b SD17 below 16 s (data 10.9 s): **the 3b SD17 failure is not a
  BC artefact; the closure under-predicts LH2 film boiling near the test-section inlet at low mass flux**
  (G 35-125 kg/m2 s in 3b vs 196 in 7b, where SD17 is within 2.6 s). The data-implied h at SD17 is about the same
  in 3b and 7b (500-950 W/m2K) despite the 4x lower G, i.e. at low G the LH2 data show a G-independent
  contribution that the G^(1/3) film law + laminar vertical Bromley term (160-200 W/m2K) do not supply.
* spec11's agreement on 3b SD17 arises from the over-predicted vapour terms (which in turn ruin SD18 and the other
  seven tests); the manifold/x_in variants make spec11 worse on 7b (SD17 2.3-2.8 s vs 9.3).
* A-priori check of a height-independent vertical film-boiling term (Bromley 0.62 with lambda_d1/sqrt(3) in place of
  D, Leonard, Sun & Dix via Lienhard AHTT Sec. 9.4; option grav='tall'): raises the 3b SD17 film h by only 11 %
  (366 -> 407 W/m2K at T_w 150 K, x 0.3) and Darr's by 22-35 %; run as E9 for the record.

### E9: height-independent vertical film-boiling term (c12ft = c12f with grav='tall') - rejected

| | Darr t31 up / dn t_cd (data 17.1 / 18.1) | Darr t40 up / dn (15.5 / 16.8) | Darr RMS [K] | GRC-H2 3b SD17 (10.9) |
|---|---|---|---|---|
| c12svju (vertical Bromley 0.943, L = z) | 15.2 / 18.3 | 15.0 / 17.9 | 6-15 | 19.7 |
| c12ft (0.62, L = 2 pi sqrt(sigma/(g drho))) | 12.6 / 13.7 | 12.4 / 13.4 | 25-29 | 18.4 |

The height-independent form makes the 1-g LN2 upflow tests 20-26 % too fast and barely helps 3b SD17. Darr's
own tests support the laminar vertical-wall Bromley term with L = z in the cube sum (as spec11). Rejected.

### E10: the GRC-H2 constant-flow BC confounds the H1 evidence (diagnostic set `grch2shape`, tier 3)

The tier-2 GRC-H2 tests use a constant flow derived from LeClair's Reynolds number from t = 0. In 3b, the only test
with a measured flow, that Re-derived flow is 1.23 x the end-of-record and 2.1 x the mean measured flow, i.e. the
tier-2 BC over-states the early flow ~2x. The pre-registered D2 sensitivity BC 'sens_3bshape' (the measured 3b flow
history, time-scaled to each record and scaled to the Re-derived flow at its end) is now available as the
diagnostic set `grch2shape` (not part of J). Also tested: c12fa = c12f with the Taylor correction on superheated-
vapour nodes only (two-phase floor uncorrected).

| GRC-H2 J (rms K / whole t_cd MARE, bias) | spec11 | c12svju (H1 on both vapour terms) | c12fa (H1 on vapour nodes only) |
|---|---|---|---|
| 3b, measured flow (tier 1) | 0.871 (23.2 / 0.087, -) | 2.41 (33.3 / 0.474, +) | **0.794** (17.3 / 0.108, +) |
| 7 tests, constant Re-derived flow (tier 2) | 3.07 (66.6 / 0.42, early) | **1.33** (37.6 / 0.118) | 2.75 (59.5 / 0.38, early) |
| 7 tests, 3b-shaped flow (tier 3 diag.) | **0.98** (20.8 / 0.138, -0.02) | 2.62 (33.9 / 0.532, +0.55 late) | 1.11 (19.5 / 0.188, +0.16) |

* With a realistic (ramping) flow, spec11 reproduces the seven tier-2 GRC-H2 tests well (station RMS 21 K, t_cd
  within 14 %, correct station order in most tests): **spec11's tier-2 GRC-H2 failure (J 3.07, failure mode 4
  "downstream SD18 chills first") is mainly the constant-flow BC, not the closure.** The apparent support for H1
  from these tests (E7) was the correction compensating an over-stated early flow.
* With realistic flow, correcting the two-phase vapour floor makes LH2 film boiling far too slow (SD17 t_cd +60 to
  +180 %). Correcting only superheated-vapour nodes (c12fa) is close to spec11 (J 1.11 vs 0.98; 3b 0.79 vs 0.87).
* KAIST (horizontal N2/Ar/O2) and GRC-CH4O2, however, favour the floor correction (c12fa vs c12svju on the quick
  subset: KAIST A t_cd 85/86/65 s vs 108/107/67 s, data 131/125/81; A RMS 26/22/31 vs 16/11/22 K; CH4O2 J 0.83 vs
  0.43). Physical reading: in the stratified horizontal tube the dry upper wall sees droplet-free vapour - single-
  phase gas heating, where Taylor's correction applies; in dispersed / inverted-annular flow (vertical, low-g, the
  wetted part) the near-wall vapour is droplet-laden, and dispersed-flow film-boiling practice (e.g. Groeneveld-
  Delorme) evaluates vapour properties at the film temperature without a T_w/T_b correction; for H2 that is within
  ~13 % of the saturated-vapour DB used here (computed in the H1 consistency check above). Variant c12fw implements
  this split (correction on superheated-vapour nodes and on the dry part only).

### E11: c12fw - property-ratio correction on droplet-free vapour only (superheated-vapour nodes + dry part)

Quick subset, J (KAIST horizon 1.3):

| tier / set | spec11 | c12svju | c12fa | **c12fw** |
|---|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.429 | 0.83 | 0.415 |
| 1 GRC-H2 3b | 0.871 | 2.41 | 0.794 | 0.794 |
| 1 KAIST | 0.962 | 0.705 | 0.674 | 0.672 |
| 1 UF | 0.541 | 0.509 | 0.508 | 0.508 |
| 1 subset mean | 0.695 | 1.01 | 0.702 | **0.598** |
| 3 GRC-H2shape (7, diag.) | 0.98 | 2.62 | 1.11 | 1.11 (= c12fa, vertical) |

KAIST t_cd A / B: LN2 6 108/230 (data 131/219), LAr 12 107/265 (125/249), LOX 1 67/153 (81/153); A RMS 16/11/22 K.
c12fw combines c12svju's KAIST/CH4O2 behaviour with c12fa's LH2 behaviour; in vertical and low-g tubes it equals
c12fa. **Adopted as the development candidate** (zero additional fitted constants vs spec11; fitted constants still
C, Lambda, e_c from the paper's UF calibration). Full tiers + parsimony grid queued.

## Round 4 - full tiers for c12fw and the parsimony study

### Full tiers 1 + 2, dev resolution (`results_dev/table_round4.md`)

| tier / set | spec11 J | c12fw J | spec11 RMS / t_cd MARE | c12fw RMS / t_cd MARE |
|---|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.415 | 9.3 / 0.052 | 10.3 / 0.047 |
| 1 GRC-H2 3b | 0.871 | 0.794 | 23.2 / 0.087 | 17.3 / 0.108 |
| 1 KAIST | 0.962 | 0.672 | 29.9 / 0.064 | 21.8 / 0.038 |
| 1 NBS-LH2 | 1.01 | 1.00 | 33.9 / 0.048 | 33.9 / 0.047 |
| 1 NBS-LH2sub | 0.765 | 0.773 | 24.4 / 0.046 | 24.6 / 0.047 |
| 1 NBS-LN2 | 0.542 | 0.431 | - / 0.081 | - / 0.065 |
| 1 UF | 0.541 | 0.508 | 12.1 / 0.071 | 11.7 / 0.065 |
| **TIER 1** | **0.728** | **0.657** | 22.2 / 0.064 | 20.0 / 0.060 |
| 2 Darr | 0.340 | 0.371 | 10.2 / 0.025 | 9.6 / 0.039 |
| 2 F2 | 0.232 | 0.324 | 9.0 / 0.002 | 9.1 / 0.029 |
| 2 GRC-H2 (constant-flow BC) | 3.07 | 2.75 | 66.6 / 0.42 | 59.5 / 0.38 |
| 2 KAIST (6) | 0.912 | 0.678 | 30.6 / 0.044 | 19.3 / 0.059 |
| **TIER 2** | **1.14** | **1.03** | 29.1 / 0.123 | 24.4 / 0.127 |
| 3 GRC-H2shape (diag.) | 0.98 | 1.11 | 20.8 / 0.138 | 19.5 / 0.188 |

UF guardrail: station RMS 12.13 -> 11.71 K, mean |t130 error| 1.21 -> 1.16 s (met). Solver health: all runs ok;
NBS-LH2sub fig03 "conv=False" with 1 stalled step (spec11: 0 stalled, 3 outer-cap steps).

Regime activity of c12fw (`results_dev/c12fw/regimes.md`, heat shares; horizontal FB rows include the dry-part
vapour convection): UF 0.86 forced film law; KAIST 0.40 vapour nodes, 0.34 FB with gravity part dominant on the
wetted fraction, 0.17 transition; GRC-H2 0.61 vapour nodes, 0.29 FB vapour floor; NBS-LH2 0.94 vapour nodes;
CH4O2 0.47 FB (gravity dominant), 0.43 transition.

### Parsimony (tier 1, dev resolution; constants re-fitted by leave-one-data-set-out over coarse grids)

Versions (structure c12fw throughout; only the film law / rewet constants change):
* M0 - no fitted constant: Bromley-LeRoy-Robbers forced film law (2.70, u = u_l) and the homogeneous-nucleation
  contact rewet (e_c = 0)
* M1 - C only: z-independent Pe_l^(1/3) law (C = 8.55, paper), e_c = 0
* M2 - C, e_c: z-independent law + R5 rewet (e_c = 0.122)
* M3 - C, Lambda, e_c: c12fw (position factor, C 15.8, Lambda 0.101 m)

First result: **M2 (no Lambda) ties M3 on tier 1** (J 0.647 vs 0.657; per set: CH4O2 0.485 vs 0.415, GRC-H2 0.655
vs 0.794, KAIST 0.662 vs 0.672, NBS 1.00/0.78/0.43 both, UF 0.518 vs 0.508; UF station RMS 11.4 vs 11.7 K, UF
t_cd MARE 0.070 vs 0.065, mean |t130 error| 1.43 vs 1.16 s). Grid runs for the LODO refit of C (C_pe 6.84 /
10.26, +-20 %) and e_c (0.082 / 0.162, ~ +-5 K in T_MFB for N2) on the M2 structure are queued.

M0 (zero fitted constants) on tier 1: J 0.888 = UF 2.17 (the low-g calibration set: rewet at T_hn ~ 117 K is far too
late, and the Bromley-LeRoy-Robbers magnitude is off) but on the six non-UF tier-1 sets M0 is as good as the fitted
versions: mean J over CH4O2, GRC-H2, KAIST, NBS x3 = 0.674 (M0), 0.668 (M2), 0.681 (M3); per set M0: CH4O2 0.664,
GRC-H2 0.444, KAIST 0.772, NBS-LH2 1.00, LH2sub 0.728, LN2 0.437. **The UF-fitted film-law and rewet constants do
not transfer as an improvement to the 1-g / other-fluid data; on those data the closure's performance is set by the
vapour-convection, CHF, gravity/stratification and transition elements.** (Caveat: J is dominated by t_cd and
station RMS, which on long lines (NBS) and LH2 depend little on the film law.)

### Parsimony results (`results_dev/lodo_tier1.md`)

Tier-1 J per data set (dev resolution, structure c12fw; K = number of constants fitted to data):

| version | K | CH4O2 | GRC-H2 3b | KAIST | NBS-LH2 | NBS-LH2sub | NBS-LN2 | UF | tier-1 J | mean of the 6 non-UF sets |
|---|---|---|---|---|---|---|---|---|---|---|
| M0: Bromley-LeRoy-Robbers 2.70 film law, e_c = 0 | 0 | 0.664 | 0.444 | 0.772 | 1.00 | 0.728 | 0.437 | 2.17 | 0.888 | 0.674 |
| M1: Pe_l^(1/3) law C 8.55, e_c = 0 | 1 | 1.68 | 0.723 | 0.782 | 1.00 | 0.745 | 0.444 | 2.20 | 1.08 | 0.896 |
| **M2: C 8.55, e_c 0.122** | 2 | 0.485 | 0.655 | 0.662 | 1.00 | 0.780 | 0.428 | 0.518 | **0.647** | **0.668** |
| M3: position factor, C 15.8, Lambda 0.101 m, e_c 0.122 (= c12fw) | 3 | 0.415 | 0.794 | 0.672 | 1.00 | 0.773 | 0.431 | 0.508 | 0.657 | 0.681 |
| M2 grid: C_pe 6.84 (-20 %) | | 0.550 | 0.758 | 0.666 | 1.00 | 0.767 | 0.358 | 2.92 | 1.00 | 0.683 |
| M2 grid: C_pe 10.26 (+20 %) | | 0.383 | 0.450 | 0.665 | 1.00 | 0.778 | 0.351 | 1.30 | 0.705 | 0.605 |
| M2 grid: e_c 0.082 | | 0.494 | 0.679 | 0.733 | 1.00 | 0.738 | 0.377 | 0.510 | 0.648 | 0.670 |
| M2 grid: e_c 0.162 | | 0.326 | 0.634 | 0.633 | 1.01 | 0.789 | 0.364 | 0.760 | 0.645 | 0.626 |

(All constants of M1-M3 are the paper's UF fits, i.e. fitted on one tier-1 data set before this development.
UF J at +-20 % C is inflated by the record-length scoring: a UF run that completes after the end of its record is
a miss, capped error 1.0.)

Leave-one-data-set-out (refit over the grid points by minimising mean J on the other six sets, scored on the held-
out set):

| family | LODO J |
|---|---|
| M0 (nothing to refit) | 0.888 |
| M1 fixed | 1.08 |
| **M2 fixed at the UF values** | **0.647** |
| M2 refit C and e_c over the 5-point grid | 0.776 |
| M2 refit C only | 0.759 |
| M2 refit e_c only | 0.698 |
| M3 fixed | 0.657 |

* Lambda (M3 vs M2) is not supported by the tier-1 data (J 0.657 vs 0.647; within noise; UF alone: J 0.508 vs
  0.518, station RMS 11.7 vs 11.4 K, mean |t130 error| 1.16 vs 1.43 s - the front-speed benefit noted in the
  paper is real but small). **The most parsimonious form within noise of the best is M2 (two fitted constants,
  C = 8.55 and e_c = 0.122).** Removing e_c (M1) or C (M0) costs UF (and CH4O2 for e_c) heavily.
* Re-fitting the constants on the development data does not help held-out error: the six non-UF sets prefer a ~20 %
  higher film coefficient (C_pe 10.26: mean J 0.605 vs 0.668), which ruins UF (1.30); with UF held out the refit picks
  C_pe 10.26 and UF's held-out J is 1.30. The film-law constant is identified by the low-g UF data; on 1-g data the
  residual preference for a higher h is the same direction as the 1-g/low-g film-boiling ratio (Darr et al. <= 1.33)
  that the gravity term only partly carries. e_c is flat within +-0.04 on everything but UF.
* Recommended: keep C and e_c at the UF calibration (they are the constants with a clear meaning and their own
  calibration data); do not re-fit them on the transfer data.

**Final development closure: `c13` = c12fw with the z-independent film law (M2).** Same expression as
`c12fw:film=pe_l` (identical config hashes; dev tier-1 runs shared).

## The final development closure `c13` (equations; implemented in `ofchill/closures.py: make_closure12`, preset `c13`)

Node quantities: P, T_f, equilibrium quality x (from the node density), G, T_w, z (distance from the line inlet),
D, orientation and g. Subscripts l, v: saturated liquid / vapour at P; vf: vapour at T_film = (T_w + T_sat)/2.
h_DB(G', props) = Dittus-Boelter 0.023 Re^0.8 Pr^0.4 k/D (Nu 3.66 below Re 2000, linear blend to Re 4000).
Wall heat flux q = h (T_w - T_f).

1. Superheated-vapour node (rho < rho_v): h = h_DB(G; node props) (T_w/T_f)^(-n),
   n = 0.57 - 1.59/max(z/D, 2) for T_w > T_f (Taylor 1970, NASA TM X-2145 Eq. 5), else 1.
2. Two-phase or liquid node, with dT = T_w - T_sat (fluxes on the T_sat basis):
   * film boiling (T_w >= T_MFB): q = h_FB dT,
     - film law: h_f = C (k_vf/D) Pe_l^(1/3), Pe_l = u_l D rho_vf c_p,vf / k_vf, u_l = G (1 - x)/rho_l, C = 8.55
     - gravity term (g > 0): h_b = 0.62 [k_vf^3 rho_vf (rho_l - rho_vf) g (h_fg + 0.4 c_p,vf dT)/(D mu_v dT)]^(1/4)
       (horizontal; Bromley), 0.943 [... /(max(z, D) mu_v dT)]^(1/4) (vertical upflow); h_film = (h_f^3 + h_b^3)^(1/3)
     - vapour convection: h_V = h_DB(G x; sat. vapour)
     - vertical or g = 0: h_FB = max(h_film, h_V)
     - horizontal, g > 0 (stratified): h_FB = f max(h_film, h_V) + (1 - f) h_V (T_w/T_sat)^(-n),
       f = s + (1 - s) delta/pi, s = Fr^2/(1 + Fr^2), Fr = G (1 - x)/(rho_l sqrt(g D)),
       delta = pi eps + (3 pi/2)^(1/3) [1 - 2 eps + eps^(1/3) - (1 - eps)^(1/3)] (Biberg 1999 wetted half-angle),
       eps = 1 - alpha, alpha = [1 + (1 - x)/x (rho_v/rho_l)^(2/3)]^(-1) (Zivi 1964)
   * rewet (R5, unchanged): T* = T_c [0.905 + 0.095 (T_sat/T_c)^8] + e_c T_c, T_MFB = T* + beta (T* - min(T_f, T_sat)),
     beta = e_l/e_w, e_c = 0.122
   * CHF: q_CHF = 0.00608 h_fg G [sigma rho_l/(G^2 D)]^0.268 (Jin 2019 Eq. 12, exponent sign as consistent with his
     values; G >= 5 kg/m2 s)
   * nucleate boiling (unchanged): q = h_DB(G (1 - x); sat. liquid) dT + (A dT)^3, A from Cooper (1984);
     dT_CHF from q_NB = q_CHF; T_CHF = min(T_sat + dT_CHF, T_MFB - 1 K)
   * transition (unchanged): q = q_MFB + (q_CHF - q_MFB) theta^0.5, theta = (T_MFB - T_w)/(T_MFB - T_CHF),
     q_MFB = h_FB(T_MFB) (T_MFB - T_sat)
   * h = q/(T_w - T_f) (liquid DB for dT <= 0.01 K)

Constants: fitted (on UF, in the paper) C = 8.55 and e_c = 0.122; published: DB, Taylor (0.57, 1.59), Bromley (0.62,
0.943), Zivi (2/3), Biberg, Jin (0.00608, 0.268), Lienhard T_hn (0.905, 0.095), Cooper; selected in the paper:
transition exponent 0.5; structural choice without a constant: the Froude blend s = Fr^2/(1 + Fr^2) (inherited from
spec11s; no literature form - flagged).

Removed relative to spec11: the position factor and Lambda; the liquid-velocity clip x <= 0.9 and the dry-out taper
smoothstep(0.95, 1, x) (two numerical parameters); the laminar Nu floor (never active); Katto-Ohno with heated
length; the full-perimeter Bromley cylinder term for horizontal 1-g tubes.

### c13 at dev resolution, all tiers (`results_dev/c13/summary.md`, `results_dev/table_final_dev.md`, plots `results_dev/plots/c13_*.png`)

| tier / set | spec11 J | c12fw J | **c13 J** | c13 RMS [K] | c13 t_cd MARE |
|---|---|---|---|---|---|
| 1 GRC-CH4O2 | 0.407 | 0.415 | 0.485 | 10.8 | 0.064 |
| 1 GRC-H2 3b | 0.871 | 0.794 | 0.655 | 16.3 | 0.075 |
| 1 KAIST | 0.962 | 0.672 | 0.662 | 21.9 | 0.035 |
| 1 NBS-LH2 | 1.01 | 1.00 | 1.00 | 33.9 | 0.047 |
| 1 NBS-LH2sub | 0.765 | 0.773 | 0.780 | 24.8 | 0.048 |
| 1 NBS-LN2 | 0.542 | 0.431 | 0.428 | - | 0.064 |
| 1 UF | 0.541 | 0.508 | 0.518 | 11.4 | 0.070 |
| **TIER 1** | 0.728 | 0.657 | **0.647** | 19.8 | 0.058 |
| 2 Darr | 0.340 | 0.371 | 0.275 | | |
| 2 F2 | 0.232 | 0.324 | 0.376 | | |
| 2 GRC-H2 (constant-flow BC) | 3.07 | 2.75 | 2.79 | | |
| 2 KAIST | 0.912 | 0.678 | 0.679 | 19.4 | 0.058 |
| **TIER 2** | 1.14 | 1.03 | **1.03** | 24.3 | 0.127 |

Regime activity of c13 (`results_dev/c13/regimes.md`, share of heat removed): UF 0.88 forced film law, 0.08
transition; F2 0.75 film law, 0.13 transition; Darr 0.65 film law + 0.14 film boiling with the (vertical) gravity
part dominant, 0.15 transition; KAIST 0.40 superheated-vapour convection, 0.35 film boiling (gravity part dominant
on the wetted fraction; dry-part vapour convection included), 0.17 transition; GRC-H2 0.60 vapour nodes, 0.29
two-phase vapour floor; NBS-LH2 0.94 vapour nodes; NBS-LN2 0.64 vapour nodes, 0.20 floor; CH4O2 0.48 film boiling
(gravity dominant), 0.43 transition. Every retained term carries >= 3 % of the heat in at least one data set; the
laminar Nu floor (dropped) never did.

## Remaining failures and their likely structural causes (c13)

1. **NBS-LH2 / LH2sub far stations (s3, s4 at 43-60 m; station RMS 34 / 25 K, J 1.00 / 0.78, unchanged by every
   closure change).** 94 % of the heat is superheated-vapour convection; the error is set by the HEM vapour
   temperature/velocity along a 61 m copper line and by the hand-digitized data below 70 K, not by the boiling
   curve. Whole-line t_cd is within 5 %.
2. **KAIST far station B (6.5 m): late by 4-7 % (LN2 6 234 vs 219 s; LAr 12 ~265 vs 249 s) with stair-step
   histories.** The model's mass flux at B oscillates (G 3-260 kg/m2 s within 5 s, density-wave-type HEM
   oscillation at G ~ 50) and the vapour arriving at B is 15-25 K too hot (thermal non-equilibrium / no slip): a
   homogeneous-model limit. Station A is still ~15-20 % early (108 vs 131 s LN2; 107 vs 125 LAr; 67 vs 81 LOX).
3. **GRC-H2 near-inlet film boiling at low mass flux (3b SD17; tier-3 shape BC SD17 in 6b/7b/8b/15b).** The data
   show h ~ 500-950 W/m2K nearly independent of G (35-200 kg/m2 s) and rising as T_w falls; the G^(1/3) film law
   (calibrated on LN2) + laminar vertical Bromley term give 300-560, falling as T_w falls. Station order SD17/SD18 in
   3b is reversed (model gap -2.5 s vs data +2.5 s) although both stations are within 3.5 s. Neither the inlet state
   nor the upstream manifold explains it (E8). A hydrogen-specific film-boiling mechanism (or LH2 thermal-property
   scaling of the film law) is missing; no LH2 data with measured flow besides 3b to calibrate it.
4. **GRC-H2 tier-2 tests with constant Re-derived flow (J 2.79).** BC artefact (E10): with the measured 3b flow
   shape the same closure gives J 1.04 (spec11 0.98).
5. **F2 (0.05 g)**: t_cd error 0.2 % (spec11) -> ~3-4 % (c13): the Froude blend s = Fr^2/(1+Fr^2) gives partial
   stratification at 0.05 g (s ~ 0.5); the blend form has no literature basis (flagged); F2 is a single station.
6. **GRC-CH4O2 T10**: liquid arrives at st2 ~10 s earlier in the model than in the data (early h 15-130 W/m2K in the
   data = vapour cooling); BC (subcooled-inlet line upstream) rather than closure; J 0.49 (spec11 0.41).
7. H6 (rewet) not changed: R5 is within +6 K (LN2), +8-16 K (LAr), ~0 (LOX) of Jin's measured T_MHF; the e_c grid
   (+-0.04) changes tier-1 J by < 0.01 - the data do not support a change.

## Phase D - final resolution

Grid check for c13 on KAIST LN2 6 (`results_dev/c13/rescheck_KAIST__LN2_case6_*.md`; D11 criteria: model-model RMS
<= 2 K over the record and t_cd change <= 2 %):

| comparison | A: RMS diff / t_cd change | B: RMS diff / t_cd change | converged |
|---|---|---|---|
| N28 dt 0.25 (dev) vs N28 dt 0.05 | 0.57 K / 0.4 % | 0.62 K / 0.4 % | yes |
| N28 dt 0.05 vs N56 dt 0.05 (final) | 0.53 K / 0.04 % | 1.74 K / 1.7 % | yes |
| dev vs final | 0.61 K / 0.4 % | 2.27 K / 2.1 % | marginal at B |

Station metrics vs data change by < 1.3 K RMS and < 5 s t_cd between dev and final. Final-resolution KAIST runs take
65-175 min each (LN2 6 final: 18 stalled steps around t ~ 198 s, max scaled residual 0.063; all other final runs
converged). spec11 at final resolution (KAIST tier 1 + GRC-H2 3b) reproduces its dev numbers within 1 K / 3.5 s.

### Final-resolution results (KAIST N = 56, dt = 0.05 s; GRC-H2 N = 60; other sets as dev)

`results_dev/c13/summary_final.md`, `results_dev/table_final_res.md`, plots `results_dev/plots/c13_*_final.png`.
spec11 at final resolution: tier 1 only (tier-2 spec11 numbers are dev resolution; dev and final agree within
1 K / 3.5 s for spec11 on the cases run at both).

| tier / data set | spec11 J | c13 J | spec11 station RMS [K] | c13 station RMS [K] | spec11 t_cd MARE | c13 t_cd MARE |
|---|---|---|---|---|---|---|
| 1 UF (10) | 0.541 | 0.518 | 12.1 | 11.4 | 0.071 | 0.070 |
| 1 KAIST (3) | 0.986 | 0.726 | 30.5 | 22.3 | 0.067 | 0.051 |
| 1 GRC-H2 3b | 0.878 | 0.623 | 23.5 | 15.9 | 0.087 | 0.067 |
| 1 GRC-CH4O2 T10 | 0.407 | 0.485 | 9.3 | 10.8 | 0.052 | 0.064 |
| 1 NBS-LH2 | 1.01 | 1.00 | 33.9 | 33.9 | 0.048 | 0.047 |
| 1 NBS-LH2sub (5) | 0.765 | 0.780 | 24.4 | 24.8 | 0.046 | 0.048 |
| 1 NBS-LN2 (3, t_cd only) | 0.542 | 0.428 | - | - | 0.081 | 0.064 |
| **TIER 1** | **0.732** | **0.652** | 22.3 | 19.8 | 0.065 | 0.059 |
| 2 F2 | 0.232 (dev) | 0.376 | 9.0 | 10.8 | 0.002 | 0.032 |
| 2 Darr (2) | 0.340 (dev) | 0.275 | 10.2 | 7.6 | 0.025 | 0.025 |
| 2 KAIST Fig. 4-4 (6) | 0.912 (dev) | 0.672 | 30.6 | 19.3 | 0.044 | 0.057 |
| 2 GRC-H2 (7, constant-flow BC) | 3.07 (dev) | 2.66 | 66.6 | 58.1 | 0.42 | 0.36 |
| **TIER 2** | **1.14** (dev) | **1.00** | 29.1 | 24.0 | 0.12 | 0.12 |
| 3 GRC-H2 3b-shaped flow (diag., dev) | 0.98 | 1.04 | 20.8 | 19.1 | 0.138 | 0.169 |

c13 station t_cd model/data [s] (final): KAIST LN2 6 A 108/131, B 234/219; LAr 12 A 108/125, B 270/249; LOX 1 A
67/81, C2 132/130, B 153/153; Fig. 4-4: A 15-40 % early in all six (e.g. LOX 12 108/180), B -9...+10 %;
GRC-H2 3b SD17 14.3/10.9, SD18 11.8/13.4; CH4O2 st2 33.2/26.7, st4 38.2/35.9; Darr 15.5-18.0 vs 15.5-18.1;
F2 13.3/13.7. UF: station RMS 11.4 K (12.1), mean |t130 error| 1.43 s (1.21 s; guardrail +0.3 s: met, +0.22 s).

