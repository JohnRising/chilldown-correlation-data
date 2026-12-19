# Blind set 2: builder choices not fixed by the protocol (2026-12-17, before any production run)

Written while building the networks for `notes/preregistration_blind2.md`. No production run was made, and no model
output was compared with data. Smoke runs (Fig. 9 to 3 s, NBS-LEN 25 ft to 8 s; status only) are in
`results_v050/blind2_smoke/`. They are keyed by config hash, so they cannot be reused as production runs.
Code so far: `ofchill/blind2.py` (Fig. 9, NBS-LEN, chilldown-time helpers). Not committed.

Each item needs an author decision, recorded as a deviation, before production.

## UF-2017
- **U1. Initial wall T of Cases 2 and 3 at the downstream station.** Only TC1 (upstream, top) is published. The UF
  pipeline puts a straight line through the two station values. Options: (a) uniform at the TC1 first value;
  (b) the downstream value from Case 1, as the VDS deviation's "full-history case" rule does; (c) something else.
- **U2. Case 1 station series.** Fig. 3a TCs begin at different times. At the first row (0.15 s) only TC2 (filled),
  TC5 and TC6 have values. Two things are open: the columns that form the station mean (visible only, or
  `*_filled_K` for TC1/TC2), and "first recorded value" (the first value of each TC, then the mean; or the first row
  of the station mean).
- **U3. Cases 2 and 3 scored series.** TC1 is the only published history. Which column: `Tw_TC1_filled_K` (has the
  hidden start) or visible only?
- **U4. "Mean P2/P1 ratio of the ten UF 2016 tests".** The definitions give different values. Mean of the per-test
  time-mean ratios: 0.9393. Mean over tests of mean(P2)/mean(P1): 0.9431. Pooled over all samples: 0.9375
  (mean of ratios) or 0.9549 (ratio of sums).
- **U5. β (contact rewet).** The UF pipeline uses `phase2.variant_for_case` (`contact_beta`, P = mean P1). The other
  sets use `contact_beta_spec`. Which one, with P = P_in?
- **U6. t_cd reference.** UF 2016 uses the measured Tsat history at each station. Proposed: Tsat(P_in) upstream and
  Tsat(P_out) downstream, constant. Confirm.

## VDS-LOWRE (no builder written; the protocol fixes the wall mass only)
- **V1. Flow diameters.** Only "1.3 cm" (vertical, TP: 12.7 mm OD) and "0.95 cm" (9.5 mm OD) are given, with no wall
  thickness. The SS tubing ID is unknown. Other parts: brass TS ID 8.74 mm, viewport about 9.3 mm, preheater an oval
  3.82 × 1.28 cm shell. The stated internal volume of 430 cm³ is a possible constraint.
- **V2. Layout along the path.** The section lengths do not close. 1.3 + 3.1 = 4.4 m, but preheater inlet to TS
  midpoint is 2.7 m, which puts the TS downstream end at about 4.13 m. Open: the model line end (the 1.17 kg covers
  the path up to the TS downstream end), the positions of the preheater-inlet, TS-inlet and TS diodes, and which
  TS diode is "downstream" (6 diodes; not stated).
- **V3. Wall-mass distribution and materials.** The split is SS 0.562, Cu 0.222, brass 0.246 and MgO 0.129 kg. Open:
  the sections each material goes on, and whether mass is uniform per length within a section. The builder needs
  per-node materials (`build_pipe_chilldown` takes one), and MgO and brass need property specs.
- **V4. Gravity term.** The line is 1.3 m vertical plus 3.1 m at 1.5°. The closure context has one orientation. E3
  says "VDS-LOWRE vertical". Open: vertical term on the vertical section only, everywhere, or nowhere.
- **V5. Parasitic heat.** The line has a vacuum jacket and an unchilled Cu shield; the source estimates at most about
  6 W. The "same type" precedents differ: NBS vacuum line has none, while KAIST and GRC-H2 use ε 0.453 radiation to
  293 or 250 K. This decides the 0.124 cm³/s check: about 6 W against about 4 W of latent capacity.
- **V6. Numerics class.** The runs last 96 s to 3.6 h (LN2_01, 12 900 s). At the hydrogen-line class (N 30,
  dt 0.05 s) LN2_01 needs about 260 000 steps. Open: N, dt and timeout.
- **V7. Initial profile from the three Fig. 2 points.** Open: the interpolation in x, and the value between the
  bellows and the preheater inlet (the source mentions an axial gradient toward the bellows).
- **V8. Fig. 2 time origin for the 10 K scoring.** Fig. 2 may run from the motor start. The README suggests 1.2–2 min
  before liquid outflow, as an interpretation. Open: data t = model t, or a shift.
- **V9. Inlet boundary and model horizon.** For the flowSource inlet, saturated at 82.5 kPa? Normal H2 (CoolProp
  "Hydrogen") as in the existing sets? What horizon for the t_cd-only tests, and for declaring LH2_00 "not complete"?
- **V10. T_initial in the 1 % rule for the model.** The model's own initial wall T at the station?

## NBS-LEN
- **N1. Inlet state.** The deviation says "Saturated LN2 inlet". The source and README call these tests subcooled:
  T_in = Tsat(0.82 atm) = 75.7 K, in the CSV `T_inlet_K` column. The §2 rule takes T_in from the stated subcooling.
  Implemented literally as quality 0 at P_drive. Confirm.
- **N2. Horizon.** Implemented as 1.6 × the data t_cd (the NBS rule is 1.6 × the record; these tests have no record).
- **N3. "Reaches T_sat".** Implemented as Tsat(P_drive) (NBS convention; CSV `Tsat_at_P_drive_K`). The alternative is
  Tsat at the discharge pressure, about 75.6 K, which the model wall may never cross.

## NBS 9264 Fig. 9 (builder complete)
- **F1.** Horizon 1.6 × 41 s = 65.6 s (paper NBS rule). N 30, dt 0.5 s.
- **F2. Whole-line t_cd.** Station 3 has no data t_cd. `score.py`'s whole-line rule therefore gives no value for
  this test, and E2 would fall back to the station MARE (s1, s4). If model s3 completes within the record, it is
  scored as "false". Confirm.
- **F3. Grouping and E4.** Is Fig. 9 its own data set for E1–E4? E4 has no numeric pass criterion. Report it as "t_cd
  only (E2)"?
