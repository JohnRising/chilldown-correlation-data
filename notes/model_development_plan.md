# Chilldown correlation: model development plan (after closing the pre-registration, 2026-11-11)

Goal: a parsimonious, physics-based correlation, written in the variables a 1-D network program has at each node,
that explains all good-quality chilldown data. The closure may be reformulated: terms may be added, dropped, or made
conditional on physical criteria. Few fitted constants, each with a physical meaning; parsimony is judged by
held-out error against the number of fitted constants, as in the submitted paper.

Solver: OpenFLUME 0.4.1, `closureFluidState: "lagged"` (OFCHILL_CLOSURE_STATE=lagged), results in `results_dev/`.

## Data (quality tiers)

| tier | use | data sets | reason |
|---|---|---|---|
| 1 | fitting and validation | UF low-g 10 tests (`data/uf2016`); KAIST full-history LN2 6, LAr 12, LOX 1 (`data/kaist_7m/fig2-*`); GRC-H2 3b; GRC-CH4O2 test 10 (LCH4, subcooled inlet); NBS 9264 LH2 saturated runs (+ LN2 saturated runs for total chilldown time only) | numeric or exactly extracted data with measured histories or complete tabulated boundary conditions |
| 2 | checks, not used to choose the model | F2 flight test; Darr 1-g upflow tests 31, 40; KAIST Fig. 4-4 cases (LN2 4, 13; LAr 4, 10; LOX 5, 12); GRC-H2 tests 1b, 6b, 7b, 8b, 12b, 15b, 16b | boundary conditions partly reconstructed (lagged or average flow, flow from a Reynolds number of unstated basis, ambiguous length) |
| excluded | — | GRC-CH4O2 tests 1–9 (LOX inside and outdoor legs, LCH4 6–9) | superheated inlet, flow hydraulically inconsistent, no flow meter on the outdoor line; called not salvageable by the authors |

## Known failure modes of spec11 (diagnosis, 2026-11-11)
1. Film boiling in 1 g horizontal flow at low mass flux (G = 25–80 kg/m² s, KAIST): h 2.3–4.4× too high; the Bromley
   (outside-a-cylinder) gravity term dominates. Recalibrating C cannot fix it.
2. CHF (Katto–Ohno with heated length z): far too low at large z (3–5 kW/m² at 6.5 m vs measured quench peaks
   16–36 kW/m²), so far stations cannot quench.
3. Vapour–liquid thermal non-equilibrium at far stations (structural limit of the homogeneous model; vapour 15–20 K
   too hot at KAIST B).
4. GRC-H2: downstream station SD18 chills before SD17 in the model in every test (not yet diagnosed).
5. Dry-out taper smoothstep(0.95, 1, x): numerically stiff; width has no physical basis.

## Phases
A. Development harness: one runner for all tier-1/2 cases with a closure registry, common scoring (station RMS,
   t_cd, quench time with the improved detector, knee temperature), dev resolution chosen from the grid studies.
   Baseline: spec11. Diagnose GRC-H2.
B. Closure experiments, one element at a time, each physically motivated: film-boiling gravity term for in-tube
   horizontal/vertical flow (stratified wetted fraction, combination rule with the forced term), CHF form and length,
   rewet rule, dry-out treatment, vapour convection / non-equilibrium.
C. Parsimony and cross-validation: candidate forms with 0..n fitted constants, leave-one-data-set-out error; choose.
D. Final runs at converged resolution, paper rewrite (data, closure, results, discussion of blind vs developed
   results), supplement, new Zenodo version.

## Status (2026-11-12)
Phases B and C done: see `notes/model_development_log.md` (experiments E1-E11, parsimony/LODO, final development
closure `c13`). Phase D (final-resolution runs) in progress.
