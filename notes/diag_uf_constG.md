# POST-HOC DIAGNOSTIC: UF 2016 run with constant time-averaged mass flux (UF-2017 boundary-condition rule)

**Not part of the blind protocol** (`notes/preregistration_blind2.md`). It was run after the blind set 2 results
(`notes/blind_results2/`) were known. It changes no reported number and tunes nothing. The closure is frozen c16f
(`c16n3:C_r=0.28,K0=10`, the paper's runs).

**Question.** On blind set 2, UF-2017 (same rig) was run with constant G_ave from t = 0, because only G_ave is published.
The model chilled down early in all three cases: −12.0, −31.3 and −8.0 % (mean signed −17.1 %). Does replacing the measured
G(t) with a constant G_ave from t = 0 by itself move the UF 2016 fitting set early by a similar amount?

Script: `analysis/diag_uf_constG.py`. Runs: `results_v050/diag_uf_constG/` (git-ignored). Scoring:
`chilldown-db-package/scoring/score.py`, scoring set `uf2016_lowg`, the paper's metrics.

## Method
- **G_ave definition.** Chung et al. 2021 (Table 2 and text) define G_ave as the mass flow rate over the
  cross-section, "time-averaged (over the duration of reduced gravity period)". They do not state the window bounds
  further. The UF 2016 records (Darr 2016 MOESM26) are the low-g test records, and in most tests flow is already
  running at t = 0. Two windows were therefore run, both over the recorded, unshifted flowmeter G:
  - **A**: mean over the whole record.
  - **B**: mean from t = 0 to the measured whole-section t_cd. Where the data do not chill down (tests 1–6), B uses the
    record end, so B = A there.
- **Runs.** All runs use N 20, dt 0.05 s, horizon 1.3 × record (test 4: 18.7 s), `.venv050`,
  `OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged`. The initial wall T, wall and inlet quality 0 are as in
  `build_uf_case`.
  - **ref**: the paper's pipeline, rebuilt: measured G(t + 2.5 s), measured P1(t) and P2(t), beta per test (phase2).
    - Its config hash equals today's `devset.uf_cases()` devH model.
    - It does not equal the hash stored for the paper runs. Both pipelines produce the same config today, so the
      mismatch comes from the environment: `.venv050` was rebuilt on 2026-12-17 around the time of those runs.
    - Its output matches the stored paper runs to ≤ 0.13 K max |ΔT| for tests 7–10 and ≤ 0.94 K for all tests
      (`ref_check.json`).
    - Its scores equal the paper's UF row: whole-section MARE 9.79 %, signed −4.37 %, station RMS 13.19 K.
  - **(a) gA, gB**: G = constant G_ave from t = 0 (no lag). Everything else is as ref.
  - **(b) bA, bB**: all UF-2017 rules of `blind2.build_u17` that apply to UF 2016:
    - constant G_ave;
    - constant P_in = mean recorded P1 over the same window;
    - P_out = P_in × 0.9393 (UF 2016 mean P2/P1);
    - beta = `blind2.uf_beta`(mean(P_in, P_out)).
    - UF-2017's subcooled T_in has no UF 2016 counterpart, because no inlet fluid T is recorded. The inlet therefore
      stays saturated liquid, as in the paper.

Window B G_ave is higher than A by 4.4 %, 0.7 %, 4.2 % and 4.3 % (tests 7–10).

## Per test
Signed whole-section t_cd error (model/data − 1) is given for the four tests that chill down in the data. For the other
tests, model t_cd is given where the model chills down within its horizon (score.py outcome "false" means the model
chills down within the data record and the data do not).

| test | G_A / G_B [kg/m²s] | data t_cd [s] | ref t_cd / err | gA | gB | bA | bB |
|---|---|---|---|---|---|---|---|
| 1 | 30.0 / 30.0 | -- | -- | -- | -- | -- | -- |
| 2 | 67.3 / 67.3 | -- | -- | -- | -- | -- | -- |
| 3 | 112.3 / 112.3 | -- | 27.33 (false) | 27.43 | 27.43 | 27.47 | 27.47 |
| 4 | 132.0 / 132.0 | -- | -- | -- | -- | -- | -- |
| 5 | 162.2 / 162.2 | -- | 25.13 (false/none) | 25.16 | 25.16 | 24.93 | 24.93 |
| 6 | 124.7 / 124.7 | -- | 29.06 (false) | 29.22 | 29.22 | 29.14 | 29.14 |
| 7 | 255.2 / 266.4 | 24.19 | 19.36 / **−20.0 %** | 20.44 / −15.5 % | 19.92 / −17.6 % | 20.35 / −15.9 % | 19.88 / −17.8 % |
| 8 | 289.7 / 291.6 | 20.81 | 19.06 / **−8.4 %** | 19.62 / −5.7 % | 19.56 / −6.0 % | 19.27 / −7.4 % | 19.21 / −7.7 % |
| 9 | 357.5 / 372.3 | 17.77 | 17.95 / **+1.0 %** | 18.48 / +4.0 % | 18.05 / +1.6 % | 18.08 / +1.8 % | 17.69 / −0.4 % |
| 10 | 469.1 / 489.2 | 12.98 | 14.25 / **+9.8 %** | 13.96 / +7.6 % | 13.68 / +5.4 % | 14.18 / +9.2 % | 13.85 / +6.7 % |

## Summary (UF 2016, 10 tests; whole section over tests 7–10)
| variant | whole t_cd signed | whole t_cd abs | station t_cd signed / abs (8 hits) | station RMS [K] | false | J | mean model t_cd shift vs ref (7 tests) |
|---|---|---|---|---|---|---|---|
| ref (paper, measured G) | −4.4 % | 9.8 % | +3.2 % / 15.3 % | 13.19 | 5 | 0.656 | -- |
| (a) const G, A | −2.4 % | 8.2 % | +5.4 % / 13.5 % | 14.01 | 5 | 0.624 | +1.5 % |
| (a) const G, B | −4.2 % | 7.7 % | +3.5 % / 12.9 % | 13.77 | 5 | 0.599 | +0.4 % |
| (b) all UF-2017 rules, A | −3.1 % | 8.6 % | +5.3 % / 14.1 % | 14.04 | 5 | 0.637 | +0.9 % |
| (b) all UF-2017 rules, B | −4.8 % | 8.2 % | +3.5 % / 13.4 % | 13.81 | 5 | 0.617 | −0.1 % |
| UF-2017 blind set 2 (for comparison) | −17.1 % | 17.1 % | | | | | |

Plot: `notes/diag_uf_constG.png`.
- Left: signed whole-section t_cd error per test, with the UF-2017 values.
- Right: model t_cd shift of each constant-G variant against the measured-G run.

![diagnostic](diag_uf_constG.png)

## Finding
On UF 2016, replacing the measured G(t + 2.5 s) with a constant G_ave from t = 0 moves the model chilldown time by
−4 % to +6 % per test. The mean shift is between −0.1 % and +1.5 % for every variant.

The mean signed whole-section error changes from −4.4 % (paper) to between −4.8 % and −2.4 %. Window A moves the
model slightly later, and window B leaves it about unchanged. Making the pressures constant as well (b) adds less than
1.5 percentage points.

Neither variant reproduces the size of the UF-2017 early shift (−17.1 % mean signed). Neither shows a consistent
early shift in sign either. On this set, the constant-G boundary-condition rule alone does not account for the
UF-2017 result.

Caveats:
- UF 2016 runs at lower flux in most tests, and only four tests chill down in the data.
- The UF-2017 G_ave window and the UF-2017 flow history are not published.

## Correction (2026-12-18)

The statement under "Runs" that `.venv050` "was rebuilt on 2026-12-17 around the time of those runs" is not exact.
The 32 stored c16f devH runs of the paper (`results_v050/_cache`, 2026-12-17 11:37-11:40) were made with an unpinned
CoolProp 8.1.0; CoolProp 7.2.0 (`requirements-v050.txt`) was installed into `.venv050` three seconds after the last of
them. Only the contact-rewet `beta` in the closure parameters differs (8.1.0 beta 0.06-0.5 % lower), which gives the
up-to-0.94 K differences above; the solver is bit-deterministic. Everything run later (C_r grid, ablations, grid
checks, supplement, blind set 2, this diagnostic) used 7.2.0. Commit 8c7c398 makes ofchill refuse to run unless
CoolProp is 7.2.0, and the affected c16f runs have been recomputed under 7.2.0. The diagnostic's conclusion stands:
its ref runs are the 7.2.0 paper pipeline.
