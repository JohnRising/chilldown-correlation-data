# Pre-registration: blind prediction set 2 for correlation c16f

Approved by the author on 2026-12-17. Committed before any test named here was digitized or simulated. This file is not edited after commit; deviations go in a dated "Deviations" section at the end.

## 1. What is frozen

- **Correlation:** c16f as stated in the paper (Section 3, Table 2): `ofchill/closures.py` entry `"c16f"`: `film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ne="ja3", C_r=0.28, K0=10.0`, with transition exponent 1/2. No constant is refitted on the data below.
- **Code:** `ofchill/` at commit `7e6989a` (the last commit touching `ofchill/` before this file). Any change to closure code before Section 5 is complete is a deviation. New data loaders and network builders for the new rigs are allowed. They may encode only geometry, materials, insulation and boundary conditions, never closure terms.
- **Solver and environment:** OpenFLUME 0.5.0, `.venv050` (`requirements-v050.txt`, CoolProp 7.2.0), `OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged`.
- **Numerics:** the rule the paper's runs use (supplement S6): segment count and time step as for the paper's existing sets of the same class. A grid check (N/2, 2N) is run on one test per new set.
- **Metrics:** the paper's metrics, computed by `chilldown-db-package/scoring/score.py` as validated against the paper on 2026-12-17:
  - station wall-temperature RMS;
  - chilldown time t_cd (first time T_wall < T_sat + 10 K) and its relative error;
  - misses;
  - J;
  - the 30 K scoring floor for LH2 stations whose sensors read a floor (only where the source shows one).

## 2. Data sets and test selection

**Scope.** Bare-tube, continuous-flow cryogenic line chilldown tests.

**Inclusion criteria.** Tests are selected by boundary-condition completeness only, before any simulation. A test is included if the source gives:

- (a) a wall-temperature history at one station or more, or a measured chilldown time;
- (b) mass flow or a driving pressure;
- (c) inlet temperature or subcooling;
- (d) outlet or line pressure;
- (e) geometry and wall material.

Tests with only chilldown times are scored on t_cd only. Every exclusion is listed with its reason when the data set is digitized.

| ID | Source | Fluid | Gravity, orientation | Tests |
|---|---|---|---|---|
| UF-2017 | Chung et al., npj Microgravity 7:21 (2021), doi:10.1038/s41526-021-00149-5 | LN2 | low g (parabolic flight) and 1 g horizontal | every bare-tube, continuous-flow test with a published wall history |
| WANL-H2 | Campi, Chi et al. 1963, WANL-TNR-102, NTRS 19660010244 | LH2 | 1 g horizontal, small-bore Cu and Al tubes | every test with a wall history and measured flow |
| VDS-LOWRE | Van Dresar & Siegwarth, AIP Conf. Proc. (2004), doi:10.1063/1.1774697 (values from NTRS 20040027865) | LH2, LN2 | 1 g, 4.4 m vertical and 1.5° line | the wall history and the chilldown-time points |
| NBS-LEN | Brennan, Smith, Steward, NASA-CR-91256, NTRS 19680009845 | LH2, LN2 | 1 g horizontal, NBS line shortened to 150, 82 and 25 ft | every test with a measured chilldown time |

**Not a new test.** GRC-H2 test 12b is also covered, with the measured mass-flow history from Ramé, Hartwig & McQuillen, AIAA 2014-1074 (NTRS 20140008545). It is reported as a boundary-condition sensitivity next to the paper's pre-stated smoothed-flow rule. It does not replace that rule in the paper's numbers.

**Database only, outside this protocol** (pulse flow or coated tubes): Hartwig et al. 2022 tests F3, F4 and F28, the station-wise F2 data (Fig. 1c), GRC-H2 test 35b, and the Hartwig & Vera 2015 pulse case.

**Boundary-condition reconstruction.** Fixed now, and never adjusted to improve wall temperatures. These are the same rules as the earlier pre-registration (`preregistration_expansion.md` §2):

- Mass flow: the measured history where it is published; otherwise the tabulated average, constant from t = 0.
- Pressure: the measured histories where they are published; otherwise the tabulated or stated values.
- Inlet temperature: measured where published; otherwise saturation at the inlet pressure, minus the stated subcooling.
- Initial wall temperature: the first recorded value at each station.
- Parasitic heat: from the stated insulation, as for the existing sets of the same type.

Digitization follows the existing data folders: a README with sources, boundary conditions and digitization error, a QC overlay, and the digitizing script in `analysis/`. Each data set's digitization is finished and committed before that set is simulated.

## 3. Expectations

These are stated in advance. Every item is reported pass or fail, whatever the outcome.

- **E1.** No station that completes in the data fails to complete in the model (no misses), per data set.
- **E2.** Whole-section t_cd: mean absolute relative error ≤ 15 % per data set. The paper's prediction set has 12.7 %.
- **E3.** For short, vertical or low-gravity lines (UF-2017, VDS-LOWRE vertical): mean station RMS ≤ 20 K per data set. The paper's fitting set has 12.0 K.
- **E4.** For long horizontal 1 g lines (NBS-LEN), the paper's own limit applies: only t_cd is expected to be reliable.

## 4. What may change if expectations fail

Nothing in the correlation. Failures are reported as limits of c16f in the paper. Any boundary-condition question is resolved from the source documents alone, without reference to model output, and recorded as a deviation.

## 5. Order of work

1. Commit this file.
2. Digitize and commit each data set (Section 2).
3. Build networks and run frozen c16f once on every new test. Commit the raw results and the expectation table before any further analysis.
4. Update the paper's results and the database.

## Deviations

### 2026-12-17: UF-2017 boundary conditions, fixed from the sources before any simulation

- **Gravity.** The source says low gravity ended at 17.5 s, followed by about 1.8 g. The bare-tube quenches fall at 17.3–18.8 s. The rule for a set of the same type applies: UF-2017 is run like UF 2016 (same rig), with no gravity term over the whole record. Chilldown times at or after 17.5 s are reported as "at the end of the low-gravity period", not as low-gravity results.
- **Pressure.** Table 2 gives P_in at the upstream thermocouple station. The second pressure is set by the mean P2/P1 ratio of the ten UF 2016 tests (same tube, same transducer positions), computed from `data/uf2016/` measurements only.
- **Flow and inlet temperature.** Constant G_ave and tabulated T_in from t = 0 (rule of Section 2).
- **Case 1 history.** Fig. 3a is the Case 1 record, the figure dedicated to the bare case. The "bare 100 psig" curve in Figs 5a and 5d does not match it (start 262 K vs 295 K; 3.9 K rms after the best shift) and is not used.
- **1 g counterpart (from ref. 28).** Excluded under criterion (c): no inlet temperature or subcooling is published. Kept in the database as "not used".

### 2026-12-17: WANL-H2 excluded under Section 2

No WANL-TNR-102 test meets criteria (c) and (d). The report gives inlet pressure only as a range per tube, gives no inlet temperature, subcooling or outlet pressure for any test, and states that the inlet was not liquid at first (§4.4.6). The two Fig. 20 histories also lack a stated sensor station. The copper record ends before T_sat + 10 K. The digitized values stay in the database as "not used"; run 1-GH-1 (cold GH2) is database only. Blind set 2 has no small-bore LH2 test.

### 2026-12-17: VDS-LOWRE, NBS-LEN and GRC-H2 12b, fixed from the sources before any simulation

**VDS-LOWRE**
- Wall: thickness is not published. The model wall is the stated 1.17 kg split by material (stainless steel, Cu, brass, MgO), distributed over the stated section lengths.
- Initial wall temperature: the Fig. 2 test uses its own first recorded values. The other tests use the Fig. 2 initial profile (the rule of the earlier pre-registration for a missing value: take it from the same data set's full-history case).
- Inlet: saturated liquid at the stated atmospheric pressure, constant volumetric flow. Outlet: atmospheric, 82.5 kPa (midpoint of the stated 80–85 kPa).
- Chilldown time: scored with the source's own definition applied to the model. That is the downstream test-section temperature reaching T_sat + 1 % of (T_initial − T_sat), with t = 0 when liquid leaves the bellows. The Fig. 2 history is also scored with the protocol's T_sat + 10 K.
- LN2_11 is excluded: both its time and volume are inferred, not read.
- The LH2 test at 0.124 cm³/s, which the source says never chilled down, is reported as a check (model completes or not). It is not counted under E1.

**NBS-LEN**
- Chilldown time: scored with the source's definition, the time the discharge station reaches T_sat. The discharge station is placed 0.6 m from the line end, as station 4 on the 200 ft line.
- Initial wall temperature: uniform, the mean first recorded wall temperature of the NBS 9264 LN2 runs in `data/nbs9264/`.
- Drive: the plotted pressure (absolute, 0.82 atm ambient). Saturated LN2 inlet, outlet as in the NBS 9264 runs.
- The set has no LH2 tests on the shortened lines.

**GRC-H2 test 12b flow sensitivity: dropped.** The SD17 and SD18 histories in Ramé et al. 2014 that are labelled 12b do not match the existing 12b record (13–14 K rms at the best shift). They are closest to 16b. The flow history therefore cannot be tied to a scored test. The digitized values stay in the database with the identity question stated.

### 2026-12-17: NBS 9264 Fig. 9 added to blind set 2 (before any simulation)

- **Test.** Saturated LH2, 7.6 atm, on the 200 ft copper line, with a non-uniform initial wall temperature. Data in `data/nbs9264_fig09/`. Added after the original commit and before any test in this file was simulated.
- **Network and drive.** Built exactly as the paper's NBS LH2 runs (`validate4.build_nbs`): driving pressure 7.6 atm, saturated inlet, the same inlet loss and outlet pressure (83.08 kPa).
- **Initial wall temperature.** First digitized point per station, linear in x, as the existing builder does, using only stations recorded at t = 0 (stations 1, 3, 4). Station 2 is first plotted at 12.1 s, so it does not enter the initial profile.
- **Scoring.** The NBS LH2 scoring rules of the paper's prediction set apply unchanged. In addition:
  - Station 2's chilldown time is not scored, because its last two markers are shared with station 1 after the curves merge.
  - Station 3 does not reach T_sat + 10 K in the record, so it has no measured chilldown time.
- **Not used.** Figs 18–19 are not used as a pressure record: the report does not say they are this test.

### 2026-12-17: choices raised while writing the builders (before any production run)

The builder raised these in `notes/blind2_open_choices.md`. They are decided from the sources and the existing rules, with no model output seen (two smoke runs checked status only).

**VDS-LOWRE is excluded under criterion (e).** The network cannot be built without choosing values the sources do not give: inner diameters (only outer diameters, an oval preheater, no wall thickness), section lengths that do not add up (1.3 + 3.1 m against about 4.13 m to the test-section end), sensor positions, and the placement of four wall materials. The earlier entry, which accepted the geometry "at the level given", is withdrawn. The data stay in the database as "not used".

**UF-2017**
- Initial wall temperature: the first recorded value at each recorded station. Cases 2 and 3 have only the upstream station, so the wall starts uniform at that value.
- Station values: visible digitized columns only. Values filled in for a hidden curve enter neither the station mean nor the initial value.
- P2/P1: for each UF 2016 test, the time mean of P2/P1 over its record; then the mean over the ten tests. The value is recorded with the results.
- Contact rewet β: computed exactly as the UF 2016 pipeline does for its cases (`contact_beta`, N2 on ss304, same iteration count), with P_mean the mean of P_in and P2.
- T_sat reference for chilldown time: T_sat(P_in) at the upstream station and T_sat(P2) at the downstream station.

**NBS-LEN**
- Inlet temperature: 75.7 K as the source states. This corrects the earlier entry, which said "saturated LN2 inlet" against the source.
- Run length: 1.6 times the measured chilldown time, the paper's NBS rule of 1.6 times the record.
- Chilldown time: the protocol's T_sat + 10 K at the discharge station (0.6 m from the line end), with T_sat at the model's local pressure there. The source's own definition (inlet-flow stabilization) is not computable from the model. Its offset from the station knee (0–7 s on the 200 ft line, from the data cross-check) is reported as a known bias of the comparison.

**Expectations**
- NBS Fig. 9: the whole-section chilldown time is station 4's (the last station), which has a measured time.
- E4 has no numeric criterion. For NBS-LEN and NBS Fig. 9, E2 is the pass criterion. Local RMS is reported without pass or fail.

### 2026-12-18: UF-2017 initial wall temperature corrected

The visible-columns rule took the first visible value, up to 2.65 s into the record, as the initial state. The initial wall temperature is now the station value at the first record time (t = 0.15 s), using the digitizer's filled values (±2 K) where the curve is hidden; the station means used for scoring are unchanged (visible columns). The correlation and all other settings are unchanged. The UF-2017 results in notes/blind_results2/ are replaced by this run.

Values used (t = 0.15 s; mean over the thermocouples with a value in that row):
- Case 1 upstream: 291.82 K (TC2 filled; TC1 and TC3 have no value, visible or filled, at 0.15 s). Previously 281.8 K (TC3 visible at 0.50 s).
- Case 1 downstream: 292.45 K (TC5 293.08 K, TC6 291.82 K, visible; TC4 has no value at 0.15 s). Unchanged.
- Case 2: 278.59 K (TC1 filled), uniform. Previously 234.1 K at 2.65 s.
- Case 3: 259.20 K (TC1 filled), uniform. Previously 249.8 K at 0.65 s.

Other sets checked for the same defect: NBS Fig. 9 uses only stations recorded at t = 0 (unchanged). NBS-LEN's uniform initial temperature (292.28 K) is the mean first recorded value of the NBS 9264 LN2 runs under its own rule (deviation 2026-12-17, the same practice as the paper's NBS builder); some of those stations are first plotted after t = 0 (Fig. 10 s3 10 s, s4 140 s; Fig. 11 s2 25 s, s3 90 s, s4 160 s; Fig. 14 s3 15 s), and the NBS 9264 files have no filled values. It is not the visible-columns rule and is unchanged.
