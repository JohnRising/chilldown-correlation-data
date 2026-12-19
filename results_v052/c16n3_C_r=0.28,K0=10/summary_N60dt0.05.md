# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N60dt0.05`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |    J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|-----:|
|      1 | GRC-CH4O2 |         1 |         2 |       17.6 |         1 |            0.332 |         0.491 |     2 |       8.38 |        0.234 |         20.5 |        0 |       0 |   0.879 |    2.21 | 1.54 |
|      1 | TIER 1    |         1 |         2 |       17.6 |       nan |            0.332 |         0.491 |   nan |       8.38 |        0.234 |         20.5 |        0 |       0 |   0.879 |    2.21 | 1.54 |

## Runs

| dataset    |   tier | case        | run                               | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:----------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N60dt0.05                | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N60dt0.05                 | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N60dt0.05              | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N60dt0.05              | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N60dt0.05         | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N60dt0.05         | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N60dt0.05         | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N60dt0.05         | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N60dt0.05       | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N60dt0.05       | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N60dt0.05       | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N60dt0.05       | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N60dt0.05       | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N60dt0.05      | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N60dt0.05             | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N60dt0.05             | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N60dt0.05             | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N60dt0.05             | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N60dt0.05             | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N60dt0.05            | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N60dt0.05            | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N60dt0.05            | not run  |  60 | 0.05 |    nan    |     nan |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N60dt0.05 | ok       |  60 | 0.05 |     89.18 |     150 |           0 |                 0 |         |

## Stations

|   tier | dataset   | case        | station    |    z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:------------|:-----------|-----:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_top    | 2.79 | False   |   22.57 |   12.48  |   26.29 |   44.06 |        0.6761 | hit       |  24.34 |  38.09 |     187.3 |     195.1 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2_bottom | 2.79 | False   |   22.43 |   12.52  |   26.45 |   44.06 |        0.6656 | hit       |  24.34 |  38.09 |     187   |     195.1 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st2        | 2.79 | True    |   22.18 |   12.3   |   26.7  |   44.06 |        0.6498 | hit       |  24.34 |  38.09 |     187.7 |     195.1 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_top    | 4.11 | False   |   12.16 |    7.064 |   36.4  |   47.75 |        0.312  | hit       |  34.87 |  37.62 |     167.3 |     195.6 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4_bottom | 4.11 | False   |   14.77 |    9.007 |   34.95 |   47.75 |        0.3662 | hit       |  34.37 |  37.62 |     157.1 |     195.6 |
|      1 | GRC-CH4O2 | T10_LCH4_in | st4        | 4.11 | True    |   12.96 |    7.485 |   35.86 |   47.75 |        0.3316 | hit       |  34.57 |  37.57 |     162.2 |     195.7 |
