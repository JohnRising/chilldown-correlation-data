# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N15dt0.05`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |    J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|-----:|
|      1 | GRC-CH4O2 |         1 |         2 |       16.7 |         1 |            0.282 |          0.45 |     2 |          8 |        0.223 |         20.8 |        0 |       0 |   0.836 |    1.88 | 1.36 |
|      1 | TIER 1    |         1 |         2 |       16.7 |       nan |            0.282 |          0.45 |   nan |          8 |        0.223 |         20.8 |        0 |       0 |   0.836 |    1.88 | 1.36 |

## Runs

| dataset    |   tier | case        | run                               | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:----------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N15dt0.05                | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N15dt0.05                 | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N15dt0.05              | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N15dt0.05              | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N15dt0.05         | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N15dt0.05         | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N15dt0.05         | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N15dt0.05         | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N15dt0.05       | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N15dt0.05       | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N15dt0.05       | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N15dt0.05       | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N15dt0.05       | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N15dt0.05      | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N15dt0.05             | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N15dt0.05             | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N15dt0.05             | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N15dt0.05             | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N15dt0.05             | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N15dt0.05            | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N15dt0.05            | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N15dt0.05            | not run  |  15 | 0.05 |   nan     |     nan |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N15dt0.05 | ok       |  15 | 0.05 |     9.331 |     150 |           0 |                 0 |         |

## Stations

|   tier | dataset   | case        | station    |    z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:------------|:-----------|-----:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_top    | 2.79 | False   |   21.92 |   11.94  |   26.29 |   43.21 |        0.6439 | hit       |  24.34 |  37.59 |     187.3 |     195.6 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_bottom | 2.79 | False   |   21.78 |   11.98  |   26.45 |   43.21 |        0.6336 | hit       |  24.34 |  37.59 |     187   |     195.6 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2        | 2.79 | True    |   21.53 |   11.76  |   26.7  |   43.21 |        0.6182 | hit       |  24.34 |  37.59 |     187.7 |     195.6 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_top    | 4.11 | False   |   11.11 |    6.264 |   36.4  |   45.96 |        0.2628 | hit       |  34.87 |  37.37 |     167.3 |     195.8 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_bottom | 4.11 | False   |   13.74 |    8.207 |   34.95 |   45.96 |        0.315  | hit       |  34.37 |  37.37 |     157.1 |     195.8 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4        | 4.11 | True    |   11.92 |    6.683 |   35.86 |   45.96 |        0.2816 | hit       |  34.57 |  37.32 |     162.2 |     195.9 |
