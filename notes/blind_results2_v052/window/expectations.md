# Blind set 2: expectations (frozen c16f, single production run)

Written mechanically by `ofchill/blind2.py report` from `results_v050/blind2/`. Protocol: `notes/preregistration_blind2.md` §3 with its Deviations. E1: no station that completes in the data fails to complete in the model. E2: whole-section t_cd mean absolute relative error <= 15 % (capped at 1.0; a model that does not complete counts 1.0). E3 (UF-2017): mean station RMS <= 20 K. E4: no numeric criterion; for NBS-LEN and NBS Fig. 9, E2 is the pass criterion and local RMS is reported without pass or fail.

UF 2016 P2/P1 (per-test time mean, mean over ten tests): **0.9393**. NBS-LEN uniform initial wall T (mean first recorded wall T, NBS 9264 LN2 runs): **292.28 K**.

| set | tests | runs ok | E1 misses | E1 | E2 MARE | E2 | E3 mean RMS [K] | E3 | E4 |
|---|---|---|---|---|---|---|---|---|---|
| UF-2017 | 3 | 3 | 0 | PASS | -- | n/a: no data t_cd inside the window | 10.68 | PASS | n/a |
| NBS-LEN | 12 | 12 | 0 | PASS | 0.125 | PASS | -- | n/a | no numeric criterion (E2 applies) |
| NBS9 | 1 | 1 | 0 | PASS | 0.044 | PASS | 27.52 (reported) | n/a | no numeric criterion (E2 applies) |

VDS-LOWRE: excluded (deviation 2026-12-17, criterion (e)); the 0.124 cm³/s LH2 check was not run.

## Whole-section chilldown time per test

| set | test | t_cd data [s] | t_cd model [s] | |rel. error| |
|---|---|---|---|---|
| UF-2017 | case1 | -- | -- | -- |
| UF-2017 | case2 | -- | -- | -- |
| UF-2017 | case3 | -- | -- | -- |
| NBS-LEN | LN2_150ft_sub_01 | 163.46 | 181.86 | 0.113 |
| NBS-LEN | LN2_150ft_sub_02 | 166.41 | 179.96 | 0.081 |
| NBS-LEN | LN2_150ft_sub_03 | 90.91 | 101.78 | 0.120 |
| NBS-LEN | LN2_150ft_sub_04 | 100.97 | 111.50 | 0.104 |
| NBS-LEN | LN2_150ft_sub_05 | 66.85 | 76.76 | 0.148 |
| NBS-LEN | LN2_150ft_sub_06 | 66.82 | 79.93 | 0.196 |
| NBS-LEN | LN2_82ft_sub_01 | 75.26 | 73.83 | 0.019 |
| NBS-LEN | LN2_82ft_sub_02 | 47.31 | 41.67 | 0.119 |
| NBS-LEN | LN2_82ft_sub_03 | 29.94 | 25.72 | 0.141 |
| NBS-LEN | LN2_25ft_sub_01 | 24.14 | 21.77 | 0.098 |
| NBS-LEN | LN2_25ft_sub_02 | 19.78 | 15.83 | 0.200 |
| NBS-LEN | LN2_25ft_sub_03 | 13.00 | 15.03 | 0.157 |
| NBS9 | fig09 | 40.17 | 41.93 | 0.044 |

## Stations

| set | test | station | RMS [K] | bias [K] | t_cd data | t_cd model | rel. error | outcome | note |
|---|---|---|---|---|---|---|---|---|---|
| UF-2017 | case1 | up | 8.53 | 1.24 | -- | 15.17 | -- | false |  |
| UF-2017 | case1 | dn | 9.62 | 2.79 | -- | 15.78 | -- | false |  |
| UF-2017 | case2 | up | 12.50 | 0.16 | -- | 15.12 | -- | false |  |
| UF-2017 | case3 | up | 12.08 | 9.98 | -- | 17.02 | -- | false |  |
| NBS-LEN | LN2_150ft_sub_01 | dis | -- | -- | 163.46 | 181.86 | +0.113 | hit |  |
| NBS-LEN | LN2_150ft_sub_02 | dis | -- | -- | 166.41 | 179.96 | +0.081 | hit |  |
| NBS-LEN | LN2_150ft_sub_03 | dis | -- | -- | 90.91 | 101.78 | +0.120 | hit |  |
| NBS-LEN | LN2_150ft_sub_04 | dis | -- | -- | 100.97 | 111.50 | +0.104 | hit |  |
| NBS-LEN | LN2_150ft_sub_05 | dis | -- | -- | 66.85 | 76.76 | +0.148 | hit |  |
| NBS-LEN | LN2_150ft_sub_06 | dis | -- | -- | 66.82 | 79.93 | +0.196 | hit |  |
| NBS-LEN | LN2_82ft_sub_01 | dis | -- | -- | 75.26 | 73.83 | -0.019 | hit |  |
| NBS-LEN | LN2_82ft_sub_02 | dis | -- | -- | 47.31 | 41.67 | -0.119 | hit |  |
| NBS-LEN | LN2_82ft_sub_03 | dis | -- | -- | 29.94 | 25.72 | -0.141 | hit |  |
| NBS-LEN | LN2_25ft_sub_01 | dis | -- | -- | 24.14 | 21.77 | -0.098 | hit |  |
| NBS-LEN | LN2_25ft_sub_02 | dis | -- | -- | 19.78 | 15.83 | -0.200 | hit |  |
| NBS-LEN | LN2_25ft_sub_03 | dis | -- | -- | 13.00 | 15.03 | +0.157 | hit |  |
| NBS9 | fig09 | s1 | 23.57 | 9.24 | 22.52 | 14.22 | -0.368 | hit |  |
| NBS9 | fig09 | s2 | 34.91 | 22.96 | 26.94 | 28.79 | +0.068 | hit | t_cd not scored (deviation 2026-12-17) |
| NBS9 | fig09 | s3 | 20.19 | -12.49 | -- | 38.22 | -- | none |  |
| NBS9 | fig09 | s4 | 31.43 | -19.73 | 40.17 | 41.93 | +0.044 | hit |  |

NBS-LEN: the data t_cd is the source's definition (inlet-flow stabilization, about the discharge station reaching T_sat); the model t_cd is T_sat(local model pressure) + 10 K at the discharge station. On the 200 ft line the source definition lies 0-7 s from the station knee (data cross-check): a known bias of the comparison (deviation 2026-12-17).

## Grid check (N/2, 2N at the same dt; first test of each set)

| test | res | N | dt | status | station | RMS diff vs standard [K] | t_cd std [s] | t_cd grid [s] | t_cd change |
|---|---|---|---|---|---|---|---|---|---|
| UF-2017__case1 | halfN | 10 | 0.05 | ok | up | 0.74 | 15.17 | 15.12 | -0.004 |
| UF-2017__case1 | halfN | 10 | 0.05 | ok | dn | 0.63 | 15.78 | 15.75 | -0.002 |
| UF-2017__case1 | twoN | 40 | 0.05 | ok | up | 0.84 | 15.17 | 15.24 | +0.004 |
| UF-2017__case1 | twoN | 40 | 0.05 | ok | dn | 0.40 | 15.78 | 15.81 | +0.002 |
| NBS-LEN__LN2_150ft_sub_01 | halfN | 15 | 2 | ok | dis | 5.46 | 181.86 | 181.67 | -0.001 |
| NBS-LEN__LN2_150ft_sub_01 | twoN | 60 | 2 | ok | dis | 25.55 | 181.86 | 193.81 | +0.066 |
| NBS9__fig09 | halfN | 15 | 0.5 | ok | s1 | 8.50 | 14.22 | 16.82 | +0.182 |
| NBS9__fig09 | halfN | 15 | 0.5 | ok | s2 | 7.30 | 28.79 | 29.39 | +0.021 |
| NBS9__fig09 | halfN | 15 | 0.5 | ok | s3 | 7.92 | 38.22 | 38.47 | +0.006 |
| NBS9__fig09 | halfN | 15 | 0.5 | ok | s4 | 9.46 | 41.93 | 41.47 | -0.011 |
| NBS9__fig09 | twoN | 60 | 0.5 | ok | s1 | 3.92 | 14.22 | 13.87 | -0.025 |
| NBS9__fig09 | twoN | 60 | 0.5 | ok | s2 | 5.95 | 28.79 | 28.30 | -0.017 |
| NBS9__fig09 | twoN | 60 | 0.5 | ok | s3 | 2.55 | 38.22 | 38.08 | -0.004 |
| NBS9__fig09 | twoN | 60 | 0.5 | ok | s4 | 3.10 | 41.93 | 41.97 | +0.001 |

## Runs

| test             | set     | run                            |   N |   dt | status   |   t_end_model |   solve_s |   wall_s | converged   |   n_stalled |   outer_cap_steps | error   |
|:-----------------|:--------|:-------------------------------|----:|-----:|:---------|--------------:|----------:|---------:|:------------|------------:|------------------:|:--------|
| case1            | UF-2017 | UF-2017__case1__dev            |  20 | 0.05 | ok       |         27.8  |     4.49  |    4.57  | True        |           0 |                 0 |         |
| case2            | UF-2017 | UF-2017__case2__dev            |  20 | 0.05 | ok       |         29.45 |     3.864 |    3.941 | True        |           0 |                 0 |         |
| case3            | UF-2017 | UF-2017__case3__dev            |  20 | 0.05 | ok       |         32.1  |     5.007 |    5.088 | True        |           0 |                 0 |         |
| LN2_150ft_sub_01 | NBS-LEN | NBS-LEN__LN2_150ft_sub_01__dev |  30 | 2    | ok       |        262    |    18.07  |   18.12  | True        |           0 |                 0 |         |
| LN2_150ft_sub_02 | NBS-LEN | NBS-LEN__LN2_150ft_sub_02__dev |  30 | 2    | ok       |        266    |    17.64  |   17.69  | False       |           3 |                 0 |         |
| LN2_150ft_sub_03 | NBS-LEN | NBS-LEN__LN2_150ft_sub_03__dev |  30 | 2    | ok       |        146    |    31.58  |   31.62  | False       |           8 |                 3 |         |
| LN2_150ft_sub_04 | NBS-LEN | NBS-LEN__LN2_150ft_sub_04__dev |  30 | 2    | ok       |        162    |    20.93  |   20.97  | False       |           8 |                 1 |         |
| LN2_150ft_sub_05 | NBS-LEN | NBS-LEN__LN2_150ft_sub_05__dev |  30 | 2    | ok       |        106    |    14.95  |   15     | False       |           2 |                 1 |         |
| LN2_150ft_sub_06 | NBS-LEN | NBS-LEN__LN2_150ft_sub_06__dev |  30 | 2    | ok       |        106    |    25.25  |   25.3   | False       |          10 |                 2 |         |
| LN2_82ft_sub_01  | NBS-LEN | NBS-LEN__LN2_82ft_sub_01__dev  |  30 | 2    | ok       |        120    |     8.302 |    8.344 | True        |           0 |                 0 |         |
| LN2_82ft_sub_02  | NBS-LEN | NBS-LEN__LN2_82ft_sub_02__dev  |  30 | 2    | ok       |         76    |     8.305 |    8.348 | False       |           4 |                 0 |         |
| LN2_82ft_sub_03  | NBS-LEN | NBS-LEN__LN2_82ft_sub_03__dev  |  30 | 2    | ok       |         48    |    20.07  |   20.11  | True        |           0 |                 2 |         |
| LN2_25ft_sub_01  | NBS-LEN | NBS-LEN__LN2_25ft_sub_01__dev  |  30 | 2    | ok       |         38    |     4.096 |    4.141 | True        |           0 |                 0 |         |
| LN2_25ft_sub_02  | NBS-LEN | NBS-LEN__LN2_25ft_sub_02__dev  |  30 | 2    | ok       |         32    |     2.971 |    3.016 | True        |           0 |                 0 |         |
| LN2_25ft_sub_03  | NBS-LEN | NBS-LEN__LN2_25ft_sub_03__dev  |  30 | 2    | ok       |         20    |    10.04  |   10.09  | True        |           0 |                 1 |         |
| fig09            | NBS9    | NBS9__fig09__dev               |  30 | 0.5  | ok       |         65.5  |    53.42  |   53.56  | True        |           0 |                 9 |         |

## Low-g window rule (notes/lowg_window.md; post-hoc, author's decision 2026-12-18)

UF-2017 data cut at t <= t_w = 17.5 s before scoring. A data t_cd after t_w is not scored; censored check: the data say 'no chilldown before t_w', so the model should not complete before t_w.

| test | station | t_w | data t_cd (whole record) | model t_cd | censored check |
|---|---|---|---|---|---|
| case1 | up | 17.50 | 17.66 | 15.17 | FAIL: model completes before t_w |
| case1 | dn | 17.50 | 17.98 | 15.78 | FAIL: model completes before t_w |
| case2 | up | 17.50 | 18.30 | 15.12 | FAIL: model completes before t_w |
| case3 | up | 17.50 | 17.74 | 17.02 | FAIL: model completes before t_w |
