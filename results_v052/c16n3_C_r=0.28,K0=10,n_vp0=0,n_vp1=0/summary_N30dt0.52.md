# Development baseline: variant `c16n3:C_r=0.28,K0=10,n_vp0=0,n_vp1=0`, resolution `N30dt0.52`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | NBS-LH2sub |         1 |         4 |       31.7 |         1 |           0.0311 |        0.0913 |     3 |      0.667 |       0.0258 |           38 |        0 |       0 |    1.59 |   0.207 | 0.897 |
|      1 | TIER 1     |         1 |         4 |       31.7 |       nan |           0.0311 |        0.0913 |   nan |      0.667 |       0.0258 |           38 |        0 |       0 |    1.59 |   0.207 | 0.897 |

## Runs

| dataset    |   tier | case        | run                               | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:----------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N30dt0.52                | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N30dt0.52                 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N30dt0.52              | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N30dt0.52              | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N30dt0.52         | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N30dt0.52         | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N30dt0.52         | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N30dt0.52         | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N30dt0.52      | ok       |  30 | 0.52 |     50.47 |   45.24 |           1 |                 7 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N30dt0.52       | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N30dt0.52       | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N30dt0.52       | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N30dt0.52       | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N30dt0.52       | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N30dt0.52      | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N30dt0.52             | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N30dt0.52             | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N30dt0.52             | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N30dt0.52             | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N30dt0.52             | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N30dt0.52            | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N30dt0.52            | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N30dt0.52            | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N30dt0.52 | not run  |  30 | 0.52 |    nan    |  nan    |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2sub | fig07  | s1        |  6.1  | True    |   30.93 |   15.54  |   8.463 |   10.2  |       0.2047  | hit       |  nan   | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4  | True    |   32.13 |   -8.798 |  16.94  |   17.95 |       0.05975 | hit       |   15.5 |  17.25 |     132.4 |     175.7 |
|      1 | NBS-LH2sub | fig07  | s3        | 43    | True    |   29.84 |  -27.26  |  25.64  |   23.85 |      -0.06988 | hit       |   22.5 |  22.75 |     228   |     208.9 |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35 | True    |   34.1  |  -29.22  |  25.87  |   26.67 |       0.03105 | hit       |   22.5 |  22.5  |     271.2 |     219.5 |
