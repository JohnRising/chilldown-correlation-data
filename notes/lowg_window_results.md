# Low-g window rule: results (2026-12-18)

Windows and rule: `notes/lowg_window.md` (commit 2c93277). Code: `ofchill/lowg_score.py`. Numbers:
`notes/paper16_v720/` (paper pipeline, CoolProp 7.2.0, old scoring) and `notes/paper16_lowg/` (7.2.0, window rule),
both from `analysis/paper_c16.py numbers tables` with `OFCHILL_PAPER_OUT` (and `OFCHILL_LOWG_WINDOW=1`); the stored
paper numbers (CoolProp 8.1.0 runs) are `notes/paper16/`. Blind set 2: `notes/blind_results2/` (pre-registered, unchanged)
and `notes/blind_results2/window/`. No `paper/` file was changed.

Order of work, for the record: the windows were fixed from the data and sources first; one exploratory C_r-grid scoring
with the rule was run before `notes/lowg_window.md` was committed; the windows did not change after it.

## Runs

The 27 c16f devH runs made with CoolProp 8.1.0 that differ under 7.2.0 (UF 10, KAIST 6, NBS 7, Darr 2, F2, GRC-CH4O2) now
have 7.2.0 results in the `c16n3:C_r=0.28,K0=10` index (new hashes; UF from the 2026-12-18 10:16 diagnostic runs, the
rest rerun 15:43-15:45; GRC-H2sm 1b/3b/7b/12b/15b also got new hashes and were rerun). The other 7 entries have
unchanged config hashes (KAIST LOX 1/5/12, NBS LH2sub 4/6, GRC-H2sm 6b/8b/16b), so their stored results stand. The C_r grid (0.26, 0.27, 0.29, 0.30) was already 7.2.0. Rerunning
`ofchill.blind2 report` reproduces `notes/blind_results2/` byte for byte.

## C_r selection (fitting-set mean J, same grid, same objective)

| C_r | 0.26 | 0.27 | **0.28** | 0.29 | 0.30 |
|---|---|---|---|---|---|
| old scoring, 7.2.0 | 0.556 | 0.496 | **0.459** | 0.521 | 0.601 |
| window rule | 0.578 | 0.476 | **0.401** | 0.439 | 0.500 |
| UF alone, old | 0.651 | 0.649 | 0.656 | 0.723 | 0.820 |
| UF alone, window | 0.736 | 0.568 | 0.423 | **0.395** | 0.419 |

The optimum stays at C_r = 0.28; no rerun with a new constant is needed. F2, Darr and KAIST are unaffected.
Leave-one-data-set-out: F2 held out now picks 0.29 (J_held 0.477), the others 0.28; LODO mean J 0.444 (old 0.459).

What drove UF under the old scoring: tests 7 and 8, whose whole-line t_cd (24.2 and 20.8 s) are after the window, are
completed 20 % and 8 % early by the model at 0.28 (13-26 % and 1-15 % across the grid) and pulled UF toward low C_r;
the post-window wall data (bottom-first cooling under the pull-up) added RMS that grows with C_r. Split at 0.28 (UF J):
old 0.656, window on RMS only 0.569, on t_cd only 0.511, both 0.423. Fitting-set mean J at 0.28: 0.459 / 0.438 / 0.423 /
0.401. Test 9 is inside its window (Fig. 1b trace) and is kept.

## Headline numbers (c16f, C_r = 0.28)

| | stored paper (8.1.0) | 7.2.0, old scoring | 7.2.0, window rule |
|---|---|---|---|
| fitting set mean station RMS | 12.0 K | 12.0 K (11.97) | **11.1 K** |
| fitting set mean whole-line t_cd error | 4.8 % | 4.8 % | **3.7 %** |
| fitting set mean J | 0.460 | 0.459 | **0.401** |
| UF low g: RMS / t_cd / J | 13.19 K / 9.79 % / 0.656 (4 tests with t_cd) | 13.19 / 9.80 / 0.656 | **9.70 K / 5.42 % / 0.423** (tests 9, 10) |
| UF low g: false completions | 5 (tests 3 up/dn, 5 up, 6 up/dn) | 5 | **1** (test 8 dn) |
| F2 | 11.9 K / 0.19 % | 11.9 / 0.19 | unchanged (no window) |
| UF 1 g upflow | 7.9 K / 2.5 % | 7.9 / 2.5 | unchanged |
| KAIST | 14.87 K / 6.76 % / J 0.597 | 14.86 / 6.72 / 0.595 | unchanged |
| prediction set mean RMS / t_cd / J | 24.7 K / 12.7 % / 0.957 | 24.7 / 12.7 / 0.957 | unchanged |
| GRC-H2 (smoothed flow) | 26.0 K / 19.2 % | 26.0 / 19.2 | unchanged |
| NBS LH2 sat. / subc. / LN2 t_cd | 1.5 / 6.0 / 6.0 % | same | unchanged |
| NBS LH2 sat. / subc. RMS | 25.7 / 29.7 K | same | unchanged |
| stations complete in data / hits / within 10 % / within 25 % | 86 / 86 / 56 / 75 | 86 / 86 / 56 / 75 | **83 / 83 / 55 / 72** |
| UF quench front, data delay between the stations (130 K) | 2.4-5.4 s (tests 6-10), model 0.4-0.9 s | same | **2.4-3.8 s** (tests 9, 10; 6, 7, 8 cross after the window), model 0.6-0.9 s |

Published correlations on UF low g (t_cd error, window rule vs old): vapor DB 70 % (69), Darr-Hartwig 67 % (65),
Miropolskii and Jin complete none (5 in-window stations instead of 8). Fitting-set mean J of the ablations falls by
0.05-0.08 each (this correlation 0.401, without non-equilibrium 0.401, without property ratio factor 0.407, factor also
on dispersed flow 0.414, Katto-Ohno CHF 0.498); no rank change.

F2 sensitivity (no window applied): cutting its record at 17.5 / 16.4 / 14.6 s gives station RMS 12.05 / 12.20 / 12.69 K
instead of 11.92 K; t_cd unchanged.

## Excluded data

| test | excluded |
|---|---|
| UF 1-6 | wall data after t_w (19.2, 16.4, 18.0, 16.4, 16.82, 17.0 s); no data t_cd in the record anyway |
| UF 7 | wall data after 16.4 s; t_cd up 21.82 s, dn 24.19 s (test has no whole-line t_cd) |
| UF 8 | wall data after 19.33 s; t_cd dn 20.81 s (up 18.94 s kept; no whole-line t_cd) |
| UF 9, 10 | nothing (records inside the window or wall data after 19.3 s / record end 14.3 s) |
| UF-2017 1-3 | wall data after 17.5 s; every data t_cd (1 up 17.66, 1 dn 17.98, 2 up 18.30, 3 up 17.74 s) |

Censored checks (data: no chilldown before t_w): UF 7 up/dn pass (model 18.35 / 19.36 s > 16.4 s); UF 8 dn fails (model
19.06 s < 19.33 s, a lower bound on that window); UF 3, 5, 6 pass (model completes at 24-29 s, after the window);
UF-2017 all four stations fail (model 15.1-17.0 s < 17.5 s).

## Blind set 2 under the window rule (same frozen runs)

| set | E1 misses | E2 whole-line t_cd | E3 mean station RMS |
|---|---|---|---|
| UF-2017, pre-registered scoring | 0, PASS | 0.112, PASS | 10.03 K, PASS |
| UF-2017, window rule | 0, PASS | n/a: no data t_cd inside the window | 10.68 K, PASS |
| NBS-LEN, NBS Fig. 9 | unchanged (1 g) | 0.125 / 0.044, PASS | -- / 27.5 K reported |

Under the window rule the UF-2017 chilldown times are not low-g results (as the 2026-12-17 deviation already said). The
censored check fails at all four stations: the model completes 0.5-2.4 s before the end of low g, while the data are
still in film boiling at 17.5 s.

## What changes in the paper's statements

- Fitting set: 12.0 K / 4.8 % becomes 11.1 K / 3.7 %; UF low g mean RMS 13.2 K becomes 9.7 K.
- "Tests 3 and 6 quench within the record in the model but stay above T_sat + 10 K in the data" no longer holds: inside
  the window neither model nor data complete them. The one remaining false completion is test 8 downstream, 0.27 s
  before a window end that is only a lower bound.
- "Every station that completes chilldown in the data, 86 in all ... 56 within ±10 % and 75 within ±25 %" becomes 83,
  55, 72.
- Quench front: data delay 2.4-3.8 s (two tests), model 0.6-0.9 s; the conclusion (model front too fast) stands.
- C_r = 0.28 and every conclusion stand. A new conclusion for blind set 2: in UF-2017 the model chills the tube down
  before the end of low g where the data do not.
- Not changed here: the a-priori film-boiling data set and the data-implied C (supplement S3, S4) also use UF 2016
  records that extend past the windows.
