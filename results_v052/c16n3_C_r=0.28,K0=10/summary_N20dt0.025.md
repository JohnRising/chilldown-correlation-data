# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N20dt0.025`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | UF        |         1 |         2 |      11.4  |         1 |          0.204   |        0.168  |     2 |      1.12  |       0.0465 |         7.38 |        0 |       0 |   0.571 |  1.36   | 0.966 |
|      2 | Darr      |         1 |         2 |       6.45 |         1 |          0.00258 |        0.0221 |     2 |      0.375 |       0.0207 |         2.07 |        0 |       0 |   0.322 |  0.0172 | 0.17  |
|      1 | TIER 1    |         1 |         2 |      11.4  |       nan |          0.204   |        0.168  |   nan |      1.12  |       0.0465 |         7.38 |        0 |       0 |   0.571 |  1.36   | 0.966 |
|      2 | TIER 2    |         1 |         2 |       6.45 |       nan |          0.00258 |        0.0221 |   nan |      0.375 |       0.0207 |         2.07 |        0 |       0 |   0.322 |  0.0172 | 0.17  |

## Runs

| dataset    |   tier | case        | run                                | status   |   N |    dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------------|:---------|----:|------:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N20dt0.025                 | ok       |  20 | 0.025 |     8.08  |   28.2  |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N20dt0.025                | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N20dt0.025                 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N20dt0.025              | ok       |  20 | 0.025 |     8.046 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__N20dt0.025              | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N20dt0.025         | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N20dt0.025         | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N20dt0.025         | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N20dt0.025         | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N20dt0.025       | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N20dt0.025       | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N20dt0.025       | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N20dt0.025       | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N20dt0.025       | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N20dt0.025      | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N20dt0.025             | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N20dt0.025             | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N20dt0.025             | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N20dt0.025             | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N20dt0.025             | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N20dt0.025            | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N20dt0.025            | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N20dt0.025            | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N20dt0.025 | not run  |  20 | 0.025 |   nan     |  nan    |         nan |               nan |         |

## Stations

|   tier | dataset   | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c7     | up        | 0.149 | True    |   7.482 |   -3.974 |   21.82 |   18.92 |     -0.1328   | hit       |  18.5  |  18.5  |     136.8 |     127.1 |
|      1 | UF        | c7     | dn        | 0.401 | True    |  15.35  |   -8.825 |   24.19 |   19.25 |     -0.2041   | hit       |  21.25 |  19    |     132.3 |     127.2 |
|      2 | Darr      | t31    | up        | 0.149 | True    |   7.369 |   -6.417 |   17.11 |   16.4  |     -0.04159  | hit       |  16.9  |  16.15 |     131.3 |     127.3 |
|      2 | Darr      | t31    | dn        | 0.401 | True    |   5.522 |   -4.063 |   18.1  |   18.14 |      0.002585 | hit       |  17.65 |  17.65 |     129.1 |     129.3 |
