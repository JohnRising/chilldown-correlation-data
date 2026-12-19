# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `dev`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-H2    |         1 |         2 |       10.7 |         1 |           0.0695 |         0.162 |     0 |        nan |          nan |          nan |        0 |       0 |   0.533 |   0.463 | 0.498 |
|      2 | GRC-H2    |         7 |        14 |       74.3 |         7 |           0.354  |         0.368 |     0 |        nan |          nan |          nan |        0 |       0 |   3.72  |   2.36  | 3.04  |
|      1 | TIER 1    |         1 |         2 |       10.7 |       nan |           0.0695 |         0.162 |   nan |        nan |          nan |          nan |        0 |       0 |   0.533 |   0.463 | 0.498 |
|      2 | TIER 2    |         7 |        14 |       74.3 |       nan |           0.354  |         0.368 |   nan |        nan |          nan |          nan |        0 |       0 |   3.72  |   2.36  | 3.04  |

## Runs

| dataset    |   tier | case        | run                         | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__dev                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__dev                | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__dev                 | not run  | nan | 0.05 |    nan    |   nan   |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__dev              | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__dev              | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__dev         | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__dev         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__dev         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__dev         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__dev      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__dev      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__dev      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__dev      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__dev      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__dev       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__dev      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__dev       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__dev       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__dev      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__dev       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__dev      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__dev       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__dev      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__dev             | ok       |  30 | 0.05 |     28.39 |    39.4 |           0 |                 0 |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__dev             | ok       |  30 | 0.05 |     13.38 |    21.5 |           0 |                 0 |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__dev             | ok       |  30 | 0.05 |     22.68 |    32.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__dev             | ok       |  30 | 0.05 |     21.36 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__dev             | ok       |  30 | 0.05 |     17.68 |    26.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__dev            | ok       |  30 | 0.05 |     23.7  |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__dev            | ok       |  30 | 0.05 |     18.91 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__dev            | ok       |  30 | 0.05 |     24.63 |    29.8 |           0 |                 0 |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__dev | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset   | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   | tq_d   | tq_m   | Tknee_d   | Tknee_m   |
|-------:|:----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|:-------|:-------|:----------|:----------|
|      2 | GRC-H2    | 1b     | SD17      | 0.371 | True    |  89.67  |  -81.55  |  26.82  |  13.79  |      -0.4856  | hit       |        |        |           |           |
|      2 | GRC-H2    | 1b     | SD18      | 1.286 | True    | 109     |  -97.76  |  29.44  |  12.3   |      -0.5823  | hit       |        |        |           |           |
|      1 | GRC-H2    | 3b     | SD17      | 0.371 | True    |  16.91  |   13.47  |  10.91  |  14.3   |       0.3109  | hit       |        |        |           |           |
|      1 | GRC-H2    | 3b     | SD18      | 1.286 | True    |   4.409 |   -1.808 |  13.37  |  13.19  |      -0.01351 | hit       |        |        |           |           |
|      2 | GRC-H2    | 6b     | SD17      | 0.371 | True    |  76.46  |  -69.54  |  10.81  |   8.342 |      -0.2285  | hit       |        |        |           |           |
|      2 | GRC-H2    | 6b     | SD18      | 1.286 | True    |  82.5   |  -75.02  |  13.79  |   7.977 |      -0.4217  | hit       |        |        |           |           |
|      2 | GRC-H2    | 7b     | SD17      | 0.371 | True    |  31.63  |  -21.69  |   9.336 |   9.595 |       0.0277  | hit       |        |        |           |           |
|      2 | GRC-H2    | 7b     | SD18      | 1.286 | True    |  90.62  |  -79.2   |  12.18  |   4.81  |      -0.605   | hit       |        |        |           |           |
|      2 | GRC-H2    | 8b     | SD17      | 0.371 | True    |  45.66  |  -35.74  |   5.532 |   5.948 |       0.07521 | hit       |        |        |           |           |
|      2 | GRC-H2    | 8b     | SD18      | 1.286 | True    |  72.99  |  -63.92  |   7.106 |   3.913 |      -0.4493  | hit       |        |        |           |           |
|      2 | GRC-H2    | 12b    | SD17      | 0.371 | True    |  81.35  |  -74.46  |  14.73  |   9.517 |      -0.3539  | hit       |        |        |           |           |
|      2 | GRC-H2    | 12b    | SD18      | 1.286 | True    |  95.11  |  -84.65  |  17.84  |   8.781 |      -0.5077  | hit       |        |        |           |           |
|      2 | GRC-H2    | 15b    | SD17      | 0.371 | True    |  43.96  |  -36.06  |   6.952 |   7.06  |       0.01557 | hit       |        |        |           |           |
|      2 | GRC-H2    | 15b    | SD18      | 1.286 | True    |  64.43  |  -45.08  |   9.451 |   4.194 |      -0.5563  | hit       |        |        |           |           |
|      2 | GRC-H2    | 16b    | SD17      | 0.371 | True    |  66.79  |  -62.09  |  17.25  |  11.59  |      -0.3282  | hit       |        |        |           |           |
|      2 | GRC-H2    | 16b    | SD18      | 1.286 | True    |  90.57  |  -80.08  |  21.19  |  10.17  |      -0.5203  | hit       |        |        |           |           |
