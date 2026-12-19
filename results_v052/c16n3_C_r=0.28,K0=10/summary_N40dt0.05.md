# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N40dt0.05`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | UF        |         1 |         2 |      12.1  |         1 |          0.198   |         0.178 |     2 |       1.38 |       0.0568 |        7.37  |        0 |       0 |   0.603 |  1.32   | 0.96  |
|      2 | Darr      |         1 |         2 |       8.31 |         1 |          0.00136 |         0.032 |     2 |       0.5  |       0.0276 |        0.998 |        0 |       0 |   0.416 |  0.0091 | 0.212 |
|      1 | TIER 1    |         1 |         2 |      12.1  |       nan |          0.198   |         0.178 |   nan |       1.38 |       0.0568 |        7.37  |        0 |       0 |   0.603 |  1.32   | 0.96  |
|      2 | TIER 2    |         1 |         2 |       8.31 |       nan |          0.00136 |         0.032 |   nan |       0.5  |       0.0276 |        0.998 |        0 |       0 |   0.416 |  0.0091 | 0.212 |

## Runs

| dataset    |   tier | case        | run                               | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:----------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N40dt0.05                 | ok       |  40 | 0.05 |     15.66 |   28.2  |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N40dt0.05                | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N40dt0.05                 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N40dt0.05              | ok       |  40 | 0.05 |     15.19 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__N40dt0.05              | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N40dt0.05         | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N40dt0.05         | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N40dt0.05         | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N40dt0.05         | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N40dt0.05       | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N40dt0.05       | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N40dt0.05       | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N40dt0.05       | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N40dt0.05       | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N40dt0.05      | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N40dt0.05             | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N40dt0.05             | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N40dt0.05             | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N40dt0.05             | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N40dt0.05             | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N40dt0.05            | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N40dt0.05            | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N40dt0.05            | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N40dt0.05 | not run  |  40 | 0.05 |    nan    |  nan    |         nan |               nan |         |

## Stations

|   tier | dataset   | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c7     | up        | 0.149 | True    |   9.157 |   -6.623 |   21.82 |   18.38 |     -0.1574   | hit       |  18.5  |  18    |     136.8 |     127.5 |
|      1 | UF        | c7     | dn        | 0.401 | True    |  14.97  |   -8.637 |   24.19 |   19.41 |     -0.1976   | hit       |  21.25 |  19    |     132.3 |     126.9 |
|      2 | Darr      | t31    | up        | 0.149 | True    |  10.88  |   -9.54  |   17.11 |   16.04 |     -0.06269  | hit       |  16.9  |  15.9  |     131.3 |     129.4 |
|      2 | Darr      | t31    | dn        | 0.401 | True    |   5.741 |   -4.529 |   18.1  |   18.07 |     -0.001364 | hit       |  17.65 |  17.65 |     129.1 |     129   |
