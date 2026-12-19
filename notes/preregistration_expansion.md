# Pre-registration: extending the chilldown correlation to new data sets

Status: **APPROVED by the author 2026-11-10; committed before any new data set was simulated.**
Once committed, this file is not edited; deviations are recorded in a dated "Deviations" section at the end.

## 1. What is frozen

- **Correlation:** closure `spec11` (film law of §3, rewet rule R5, transition/nucleate/CHF as in the submitted
  paper), constants C = 15.7, Λ = 0.098 m (8.4 D of the calibration tube), τ = 2.5 s flow-meter lag (UF data only),
  e_c as fitted; β = e_l/e_w at the rewet temperature from `contact_beta_spec(P_mean, fluid, wall)` (the rule
  already used for the NBS copper line), with the test's mean pressure, fluid and wall material. Code: `ofchill/` at commit `d03e6d4` (the last commit touching `ofchill/`
  before this file); any later change to closure code before §5 is complete is a deviation.
- **Position factor for a new line:** z measured from the test-section inlet as defined in §2 per data set, Λ in
  metres unchanged (not rescaled with D). Gravity term: the paper's buoyancy term at the local gravity vector.
- **Solver:** OpenFLUME 0.4.0, `.venv040`, results in `results_v040/`. All five existing data sets are rerun on 0.4.0
  first (`analysis/rerun_v040.sh`); those reruns are not tests and may be inspected before §5.
- **Numerics:** N chosen so the segment length is ≤ 0.03 m or N ≥ 20, whichever gives more segments, capped at 60;
  dt = 0.05 s (0.1 s for runs longer than 300 s). A grid check (N/2, 2N) on one test per data set is reported.

## 2. New data sets and test selection

Tests are selected by **boundary-condition completeness only**, before any simulation: a test is included if the
source gives (a) the wall-temperature history at ≥ 1 station, (b) mass flow or a driving pressure history,
(c) inlet temperature or subcooling, (d) outlet or line pressure, (e) geometry and wall material. Continuous-flow,
bare-tube tests only (no pulse flow, no coatings). Tests are excluded only for missing boundary conditions, and every
exclusion is listed with its reason.

| ID | Source used | Fluid | Orientation, g | Line | Class (§3) |
|---|---|---|---|---|---|
| GRC-H2 | Sakowski et al. 2018 (AIAA 2018-4884, NTRS 20180007316), with LeClair et al. 2025 and Hartwig & Vera 2015 for cross-checks | LH2 | vertical upflow, 1 g | SS304, 12.70/10.21 mm, 2.29 m | A |
| KAIST | Jin 2019 KAIST PhD thesis (all three fluids), Jin et al. 2019 IOP MSE 502 012065 for cross-checks | LN2, LAr (vacuum-jacketed SS304 12.7/10.2 mm); LO2 (foam-insulated SS316 12.7/10.2 mm) | horizontal, 1 g | 7 m; stations 1.0 and 6.5 m (+5.0 m top/side/bottom for LO2) | B |
| GRC-CH4O2 | Hartwig et al. 2022 ATE, accepted manuscript | LCH4, LO2 | horizontal, 1 g, outdoors and indoors, uninsulated | SS304; dimensions as given in the manuscript | B |

**Cases (selected now, before any simulation; all tests of each source whose wall-temperature history is published):**
- GRC-H2: tests 1b, 3b, 6b, 7b, 8b, 12b, 15b, 16b (Sakowski Figs 29–46).
- KAIST: full-history cases LN2 6, LAr 12, LO2 1 (thesis Figs 2-8 to 2-10, vector graphics, extracted from the PDF
  drawing commands); average-condition cases LN2 4 and 13, LAr 4 and 10, LO2 5 and 12 (thesis Fig. 4-4, raster,
  digitized; identified by their G and P_in against Tables 2-3 to 2-5).
- GRC-CH4O2: every test with a published wall-temperature history (Figs 6–9 of the manuscript), identified against
  Table 6.

**Boundary-condition reconstruction (fixed now; never adjusted to improve wall temperatures):**
- Mass flow: the measured history where published; otherwise the tabulated average, constant from t = 0.
- Pressure: measured inlet and outlet histories where published. Otherwise the tabulated average inlet pressure,
  and an outlet pressure set by the mean outlet/inlet ratio of the same data set's full-history cases (KAIST), or
  by the source's stated vent condition.
- Inlet temperature: measured where published; otherwise the value of the same fluid's full-history case in the
  same data set.
- Initial wall temperature: the first recorded value of each station.
- Parasitic heat: vacuum jacket — radiation only, as for the UF tube; foam (KAIST LO2) — 1-D conduction through the
  stated 21 mm foam (k = 0.036 W/m K) to 293 K; uninsulated outdoor/indoor lines (GRC-CH4O2) — natural convection
  and radiation to the recorded ambient, with the source's emissivity.

Digitization follows the existing data folders: README with sources and boundary conditions, `qc_overlay.png`,
the digitizing script in `analysis/`, and a stated digitization error. Digitization is finished and committed
for a data set before that data set is simulated.

## 3. Predictions and acceptance criteria (frozen correlation, no tuning)

Definitions as in `ofchill/chilldown.py`: t_cd = first time T_wall < T_sat + 10 K; whole-section t_cd = last
station; t_q = time of maximum cooling rate; station RMS over the record.

**All data sets (primary):**
- P1. No station that completes in the data fails to complete in the model ("miss"), per data set.
- P2. Whole-section t_cd: mean absolute relative error ≤ 15 % per data set (submitted paper: 2–9 %).

**Class A — short, vertical or low-gravity lines (local histories predicted by the paper's guideline):**
- A1. Mean station RMS wall-temperature error ≤ 20 K per data set (calibration set: 11.9 K).
- A2. Quench time t_q: mean absolute error ≤ 15 % of the measured t_cd.

**Class B — long or large horizontal 1-g lines with S ≤ 1.3 (guideline: only the total chilldown time is reliable):**
- B1. Prediction of the guideline: P2 holds while local histories do **not** meet A1 at downstream stations
  (mean station RMS > 20 K or t_q error > 15 % at the last station). If the local histories do meet A1, the
  guideline's restriction is too strict and the paper says so.

**Rewet rule (where the knee is resolved in the data):** R1. knee wall temperature MAE ≤ 10 K per fluid
(copper LN2: 4.5 K).

Every criterion is reported pass/fail as pre-registered, whatever the outcome.

## 4. What may change if criteria fail, and on which data

Order of permitted changes; stop at the first step that passes:
1. **Per-system recalibration of C** — the paper's own recipe ("keep the structure, e_c and Λ; recalibrate C from one
   wall-temperature trace"). For each new data set, C is fitted to the single test with the median mass flux and
   the remaining tests are predicted. This tests the recipe; it is not a change of the correlation.
2. **Structural change** (fluid-property dependence, the position factor, the rewet offset, a stratification term):
   allowed only if step 1 fails P2 or A1 on ≥ 2 data sets. A change must be physically motivated and written down
   here as a deviation before it is fitted. Fitting uses leave-one-data-set-out cross-validation over the fitting
   pool; the parsimony comparison (number of constants vs held-out error) is repeated.
3. **Held out from all fitting in step 2:** GRC-H2 and the KAIST LAr tests. They are evaluated once, after the final
   form is fixed, and reported as the independent test. (Step 1 may still be applied within them, because it
   predicts other tests of the same set.)

## 5. Order of work

1. Approve and commit this file.
2. Digitize and commit each data set (§2).
3. Rerun existing sets on 0.4.0 and report differences from the submitted numbers.
4. Run the frozen correlation on all new sets; commit the raw results and the pass/fail table **before** any change.
5. Apply §4 if needed.

## Deviations

(none yet)

### 2026-11-11 — Deviations and clarifications from digitization (recorded before any new data set was simulated)

All items below were decided from the source documents only; no simulation of GRC-H2, KAIST or GRC-CH4O2 had been
run when they were written.

**D1. GRC-H2 test 16b source.** Sakowski Fig. 45 (captioned 16b) carries the test data of 1b: it matches Fig. 33 (1b)
to 0.35 K and gives 1b's chilldown times, not 16b's; its model curves differ, so the test trace was mis-pasted. The
16b wall traces are taken from LeClair et al. 2025 (NTRS 20250004455, slides 11–12, exact vector data), the same
test from another NASA source. Test selection is unchanged (16b was pre-registered); only the source differs.

**D2. GRC-H2 boundary conditions.** Only test 3b has measured mass-flow and pressure histories (Sakowski Fig. 30).
For the other seven tests the sources give the tank pressure, initial saturation state and a Reynolds number
(LeClair 2025), which satisfy selection criteria (b) and (d), so they stay in. Primary mass flow, per the §2 rule:
constant, from the Reynolds number with saturated-liquid viscosity at the tank pressure (the Re basis is not stated;
for 3b this gives 1.23× the final measured flow, so it is a late-time value). Pre-declared sensitivity (reported,
not used for pass/fail): the measured 3b flow history shape scaled to each test's Re-derived final flow. Inlet:
saturated liquid at the measured PT3 (3b) or tank pressure (others); the tank liquid was 1.0–2.7 K subcooled but no
inlet stream temperature was measured. Station coordinate z from the Sakowski Table 2 inlet. SD19 is on the Pyrex
sight glass and is excluded from scoring (SD17, SD18 on the steel tube are scored).

**D3. GRC-CH4O2 thermal environment.** §2 assumed uninsulated lines. The manuscript states: outdoor LOX line
5.08 cm Foamglas (k = 0.0245 W/m K) with an aluminium jacket (ε = 0.1), solar load 350 W/m² and natural convection to
300 K air (the authors' model); indoor lines in a partial vacuum (< 3.5 kPa), radiation (Table 4 emissivities,
surrounding surfaces at 300 K, not reported) plus residual-gas conduction. These replace the "uninsulated"
assumption, consistent with §2's rule of taking the parasitic heat from the stated insulation type.

**D4. GRC-CH4O2 inside LOX line diameter.** The text gives 2.21 cm ID; every LOX-inside row of Table 6 implies a
3.5 cm flow diameter, and only that reading makes the two LOX legs (in series) carry the same mass flow (0–4 %
apart; with the stated diameters they differ 2.0–2.6×). Primary: tube geometry as stated (2.54 cm OD × 0.165 cm
wall), mass flow = mdot_recommended (from G with the area implied by series consistency). Sensitivity: mass flow from
G with the stated ID. Outdoor leg: 11.43 cm OD × 0.602 cm wall (self-consistent OD/ID; the text's "schedule 10S"
does not match). Fig. 9b is LCH4, not LOX as captioned (dates and pressures match only LCH4 tests 6, 9, 10).
Cases without a flow history use Table 6 G; line pressure from the plotted saturation line where given, otherwise
Table 6 P_inlet with outlet at atmospheric (vent; back pressure not reported).

**D5. KAIST inlet temperature and outlet pressure.** Inlet fluid temperature is not plotted. Rule: LN2 and LAr — the
median centre-line fluid temperature at station A (1 m) from 10 s to the end of the full-history case of the same
fluid (LN2 88.4 K, LAr 102.4 K; within 1 K of Tsat); LOX — saturated liquid at the measured P_in (no fluid
temperature plotted). Outlet pressure for the Fig. 4-4 cases: P_in × mean(P_out/P_in) of the same fluid's
full-history case (LN2 0.976, LAr 0.976, LOX 0.986). LOX cases 5 and 12 use their measured P_in(t) from Fig. 2-11.
KAIST LOX parasitic heat: 21 mm rubber foam per the thesis (the earlier IOP paper says uninsulated).

**D6. KAIST data quality classes.** The three vector-extracted cases (LN2 6, LAr 12, LOX 1) are scored at full weight.
The six Fig. 4-4 cases are raster-digitized under Jin's model lines (flags in the files); quench-drop bottoms that
are hidden (flag 2) are excluded from RMS scoring, but their quench times (±3 s) are scored.

**D7. Property fits and parasitic-heat parameters for the new fluids and rigs** (infrastructure; the correlation is
unchanged). Property-fit ranges are added for Argon and Methane in `ofchill/props.py` (same method as N2/O2/H2).
The contact-temperature β uses the SS304 effusivity for SS316 (NIST gives the same k; cp within 2 %). Parasitic heat
per unit inner area, linear q0 + h (T_amb − T_w), fixed now:
vacuum-jacketed or vacuum-chamber lines (KAIST LN2/LAr, GRC-H2 in its shroud at 250 K, GRC-CH4O2 indoor lines)
— radiation linearized over 80–300 K with tube emissivity 0.453 (the measured value for the UF tube, same material)
to the stated surroundings (KAIST jacket 293 K with jacket emissivity 0.453; GRC-H2 250 K; GRC-CH4O2 indoor 300 K,
line emissivity 0.5 from Table 4), plus residual-gas conduction h = 0.35 W/m² K on the outer area for the
GRC-CH4O2 indoor lines at < 3.5 kPa; foam (KAIST LO2: 21 mm, k 0.036) and Foamglas (GRC outdoor: 50.8 mm, k 0.0245,
with natural convection 5 W/m² K outside and a sol-air temperature 300 + 0.1·350/5 = 307 K) — series conduction.

**D8. Inlet state, GRC data sets.** Table 6 T_inlet above Tsat(P_inlet) (LOX inside rows, LCH4 tests 6 and 8) cannot be
a liquid inlet state; such rows use saturated liquid at P_inlet; subcooled rows use T_inlet. GRC-H2 tests without
pressure histories: inlet pressure = the initial saturation pressure of the tank liquid (Ellis Table 1), outlet =
inlet × mean(PT4/PT3) of test 3b; inlet saturated liquid.

**D9. Time origin and scoring definitions.** GRC-CH4O2: t = 0 is the figure's own time origin, except the Fig. 8
inside-line series, which are plotted on the outdoor clock and are shifted to start at their first plotted point
(595 s and 795 s; Fig. 9a confirms the 794.5 s shift for 14 Feb). Station histories are scored as the side
thermocouple where top/side/bottom exist (as KAIST LO2 C2), and as the authors' three-sensor average where only that
is plotted; top and bottom are reported for the stratification test (B1). t_cd uses the measured saturation
temperature where plotted, else Tsat at the boundary pressure, the same threshold for model and data. The quench
detector (`analysis/apriori/prep.py:detect_quench`) uses windows w = max(1 s, 2 × data sample interval) in place of
its fixed 1 s, applied identically to model and data, because the long-line quenches last several seconds.
Station RMS is evaluated over the data record where both exist.

**D10 (2026-11-11, recorded AFTER blind results existed for three KAIST cases).** Implementation error in the D5
inlet rule: the D5 temperatures (LN2 88.4 K, LAr 102.4 K, taken from the full-history cases at 338 and 383 kPa) were
applied to every case of the fluid. Where Tsat(P_in) is below that temperature the inlet becomes superheated vapour,
which contradicts the source (subcooled liquid enters the test section) and the D8 rule written for the GRC data:
LN2 case 13 (Tsat 85.9 K), LAr cases 4 (98.9 K) and 10 (101.4 K) received pure vapour; LN2 case 6 and LAr case 12
alternated between liquid and vapour as P_in oscillated (11 % and 48 % of the record). Found while investigating
solver run times and implausible traces (no liquid ever reaching station B), not by comparing wall-temperature fits.
Correction (identical to D8): the D5 temperature is used only where it is below Tsat at the lowest P_in of the record
minus 0.05 K; otherwise saturated liquid. Result: LN2 case 4 keeps 88.4 K (2.0 K subcooled); all other LN2/LAr
cases are saturated. The three runs made with the faulty inlet (LN2 13, LAr 4, LAr 10 at N = 60) are kept in
`results_v040/expansion/` under their original hashes and reported as invalid-input runs; they are not scored.
Diagnostic coarse runs (N = 10, dt = 0.25 s; variant `*_coarse_N10`, tag `expansion_coarse`) are used only to order
and diagnose; every pre-registered case is still run and scored at the §1 numerics.

**D11 (2026-11-11, before any scored N for the new data sets was chosen). Grid study replaces the fixed N rule.**
Reason: run cost (two-phase flow in the 4–7 m lines makes N = 60 runs take many hours each). For one case per data
set — KAIST LN2 case 6 (full histories), GRC-H2 3b (full histories), GRC-CH4O2 test 10 LCH4 — the frozen
correlation is run at N = 15 and N = 30 with the §1 time step. Convergence is judged on the model only, never on
agreement with data: at every scored station, (i) the RMS difference between the N = 15 and N = 30 wall histories
over the data record ≤ 2 K and (ii) the change in model t_cd ≤ 2 %. If both hold, the data set is scored at N = 30.
If not, the case is also run at N = 60; the data set is scored at N = 60 if the 30→60 change meets (i)–(ii), and
otherwise at N = 60 with the residual grid change reported as a numerical uncertainty. The grid runs and this
decision table are committed before the scored runs are launched.

**D12 (2026-11-11). OpenFLUME 0.4.1 with lagged closure inputs, for every data set.** Investigation of the run times
(delegated profiling, see OpenFLUME PR #62) found that on some steps the outer coupling loop oscillates and runs to
its 1000-iteration cap: the heat-transfer coefficient depends steeply on the iterate's own node quality through the
dry-out taper (smoothstep 0.95→1). No branch condition of the closure flips; widening the taper was considered and
rejected for lack of a physical argument for any particular width. OpenFLUME 0.4.1 (doi:10.5281/zenodo.24150072)
adds `closureFluidState: "lagged"`: every convection correlation is evaluated with the fluid-node state of the last
accepted step, while the wall temperature (and so the regime switches on it) stays implicit and the heat flux uses
the current temperatures. This removes the oscillation (no capped steps) and the ambiguity of the returned state, at
the cost of an O(dt) lag of h behind the fluid state. Applied to all eight data sets (the five of the submitted paper
are rerun), via OFCHILL_CLOSURE_STATE=lagged, results in `results_v041/`. The correlation and its constants are
unchanged. The D11 grid study is redone on 0.4.1 and extended: for each reference case also N = 30 at half the
registered dt, with the same 2 K / 2 % criteria; if the dt check fails, the scored runs use the halved dt. The 0.4.0
runs (`results_v040/`) are superseded and not scored. Confirmation before release (KAIST LN2 6, LN2 4, LOX 1, N = 10,
dt = 0.25 s): no capped steps; 50–70 s per case instead of hours; station RMS and t_cd within 0.5 K and about 1 s of
the 0.4.0 current-mode results.

## Closure of the pre-registration (2026-11-11, author decision)

The pre-registered protocol ends here. Blind results committed under it: GRC-CH4O2 and GRC-H2
(`notes/blind_results/`, frozen spec11 on OpenFLUME 0.4.1 with lagged closure inputs). KAIST was not scored under the
protocol; diagnostic runs (including sensitivity runs on the LAr cases) were made before closure. Diagnosis found
(i) GRC-CH4O2 boundary conditions unusable for most tests (superheated inlet, flow hydraulically inconsistent; the
authors call these tests not salvageable), and (ii) genuine closure failures on the KAIST line at low mass flux (film
coefficient dominated and over-predicted by the horizontal Bromley term; Katto CHF with heated length z far too low
downstream). From here on the work is exploratory model development: the aim is a parsimonious, physics-based
correlation that explains all good-quality data, and the closure may be reformulated. The paper will state which
results were blind (the submitted calibration/validation, the two blind tables above) and which come from this
development. Clarification: the frozen code (d03e6d4) and all runs use C = 15.8, Λ = 0.101 m, as the paper reports;
the 15.7 / 0.098 m in §1 above are the nested-fit values quoted alongside them in the paper.
