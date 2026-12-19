# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N30dt0.025`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |    J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|-----:|
|      1 | GRC-CH4O2 |         1 |         2 |       17.3 |         1 |            0.317 |         0.481 |     2 |       8.38 |        0.234 |         20.1 |        0 |       0 |   0.863 |    2.12 | 1.49 |
|      1 | TIER 1    |         1 |         2 |       17.3 |       nan |            0.317 |         0.481 |   nan |       8.38 |        0.234 |         20.1 |        0 |       0 |   0.863 |    2.12 | 1.49 |

## Runs

| dataset    |   tier | case        | run                                | status   |   N |    dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------------|:---------|----:|------:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N30dt0.025                | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N30dt0.025                 | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N30dt0.025              | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N30dt0.025              | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N30dt0.025         | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N30dt0.025         | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N30dt0.025         | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N30dt0.025         | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N30dt0.025       | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N30dt0.025       | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N30dt0.025       | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N30dt0.025       | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N30dt0.025       | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N30dt0.025      | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N30dt0.025             | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N30dt0.025             | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N30dt0.025             | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N30dt0.025             | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N30dt0.025             | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N30dt0.025            | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N30dt0.025            | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N30dt0.025            | not run  |  30 | 0.025 |    nan    |     nan |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N30dt0.025 | ok       |  30 | 0.025 |     44.53 |     150 |           0 |                 0 |         |

## Stations

|   tier | dataset   | case        | station    |    z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:------------|:-----------|-----:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_top    | 2.79 | False   |   22.4  |   12.34  |   26.29 |   43.91 |        0.6704 | hit       |  24.34 |  37.84 |     187.3 |     194.7 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_bottom | 2.79 | False   |   22.26 |   12.38  |   26.45 |   43.91 |        0.6599 | hit       |  24.34 |  37.84 |     187   |     194.7 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2        | 2.79 | True    |   22.01 |   12.16  |   26.7  |   43.91 |        0.6442 | hit       |  24.34 |  37.84 |     187.7 |     194.7 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_top    | 4.11 | False   |   11.7  |    6.741 |   36.4  |   47.24 |        0.298  | hit       |  34.87 |  37.62 |     167.3 |     195.9 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_bottom | 4.11 | False   |   14.33 |    8.684 |   34.95 |   47.24 |        0.3516 | hit       |  34.37 |  37.62 |     157.1 |     195.9 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4        | 4.11 | True    |   12.51 |    7.162 |   35.86 |   47.24 |        0.3173 | hit       |  34.57 |  37.82 |     162.2 |     195.3 |
