# Development baseline: variant `c16n3:C_r=0.28,K0=10,n_vp0=0,n_vp1=0`, resolution `N28dt0.5`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |    J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|-----:|
|      1 | NBS-LH2sub |         1 |         4 |       45.4 |         1 |            0.115 |         0.215 |     3 |       5.33 |        0.206 |         21.9 |        0 |       0 |    2.27 |   0.767 | 1.52 |
|      1 | TIER 1     |         1 |         4 |       45.4 |       nan |            0.115 |         0.215 |   nan |       5.33 |        0.206 |         21.9 |        0 |       0 |    2.27 |   0.767 | 1.52 |

## Runs

| dataset    |   tier | case        | run                              | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:---------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N28dt0.5                | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N28dt0.5                 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N28dt0.5              | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N28dt0.5              | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N28dt0.5         | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N28dt0.5         | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N28dt0.5         | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N28dt0.5         | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N28dt0.5      | ok       |  28 |  0.5 |     56.03 |      45 |           8 |                 9 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N28dt0.5       | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N28dt0.5       | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N28dt0.5       | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N28dt0.5       | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N28dt0.5       | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N28dt0.5      | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N28dt0.5             | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N28dt0.5             | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N28dt0.5             | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N28dt0.5             | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N28dt0.5             | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N28dt0.5            | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N28dt0.5            | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N28dt0.5            | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N28dt0.5 | not run  |  28 |  0.5 |    nan    |     nan |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2sub | fig07  | s1        |  6.1  | True    |   67.26 |   48.6   |   8.463 |   13.04 |       0.5412  | hit       |  nan   |  11.5  |     nan   |     114.2 |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4  | True    |   43.66 |   14.96  |  16.94  |   20.05 |       0.1838  | hit       |   15.5 |  18.75 |     132.4 |     169.7 |
|      1 | NBS-LH2sub | fig07  | s3        | 43    | True    |   34.39 |   -5.092 |  25.64  |   26.15 |       0.02003 | hit       |   22.5 |  22.5  |     228   |     216.1 |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35 | True    |   36.1  |  -20.59  |  25.87  |   28.84 |       0.115   | hit       |   22.5 |   9.75 |     271.2 |     254.5 |
