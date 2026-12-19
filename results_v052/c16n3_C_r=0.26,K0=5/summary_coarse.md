# Development baseline: variant `c16n3:C_r=0.26,K0=5`, resolution `coarse`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-H2     |         1 |         2 |       40   |         1 |           0.314  |        0.351  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    2    |   2.1   | 2.05  |
|      1 | NBS-LH2    |         1 |         4 |       52.4 |         1 |           0.0454 |        0.0491 |     3 |       3    |       0.0456 |         38.1 |        0 |       0 |    2.62 |   0.303 | 1.46  |
|      1 | NBS-LH2sub |         5 |        20 |       69.4 |         5 |           0.203  |        0.333  |     7 |       5.68 |       0.0784 |         44.8 |        0 |       0 |    3.47 |   1.35  | 2.41  |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.049  |        0.0665 |     0 |     nan    |     nan      |        nan   |        0 |       0 |  nan    |   0.327 | 0.327 |
|      2 | GRC-H2     |         7 |        14 |       58.8 |         7 |           0.227  |        0.256  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    2.94 |   1.51  | 2.23  |
|      1 | TIER 1     |        10 |        26 |       54   |       nan |           0.153  |        0.2    |   nan |       4.34 |       0.062  |         41.5 |        0 |       0 |    2.7  |   1.02  | 1.56  |
|      2 | TIER 2     |         7 |        14 |       58.8 |       nan |           0.227  |        0.256  |   nan |     nan    |     nan      |        nan   |        0 |       0 |    2.94 |   1.51  | 2.23  |

## Runs

| dataset    |   tier | case        | run                            | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__coarse                | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__coarse              | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__coarse              | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarse         | ok       |  15 | 0.5  |    13.44  |   128   |           0 |                 3 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarse         | ok       |  15 | 2    |     3.71  |   400   |           0 |                 2 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarse         | ok       |  15 | 2    |     3.094 |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarse         | ok       |  15 | 2    |     4.68  |   208   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarse      | ok       |  15 | 0.5  |    20.73  |   150   |          39 |                 8 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarse      | ok       |  15 | 0.5  |    19.33  |   120   |          18 |                 8 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarse      | ok       |  15 | 0.5  |    14.39  |   104   |          25 |                 1 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarse      | ok       |  15 | 0.5  |    15.84  |    70   |          18 |                 2 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarse      | ok       |  15 | 0.5  |    12.31  |    45   |          18 |                 0 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__coarse             | ok       |  12 | 0.1  |     8.461 |    39.4 |           0 |                 0 |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__coarse             | ok       |  12 | 0.1  |     8.062 |    21.5 |           0 |                 0 |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__coarse             | ok       |  12 | 0.1  |     7.56  |    32.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__coarse             | ok       |  12 | 0.1  |     7.249 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__coarse             | ok       |  12 | 0.1  |     6.735 |    26.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__coarse            | ok       |  12 | 0.1  |     7.919 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__coarse            | ok       |  12 | 0.1  |     6.922 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__coarse            | ok       |  12 | 0.1  |     8.241 |    29.8 |           0 |                 0 |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__coarse | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2    | fig02  | s1        |  6.1   | True    |  36.26  |   29.53  |  26.14  |  25.49  |     -0.02481  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02  | s2        | 24.4   | True    |  40.89  |   -9.289 |  42.94  |  43.35  |      0.009428 | hit       |  35.5  |  39.5  |     122.6 |     153.4 |
|      1 | NBS-LH2    | fig02  | s3        | 43     | True    |  47.65  |  -44.09  |  65.56  |  57.92  |     -0.1166   | hit       |  58.5  |  55.5  |     130.6 |     148   |
|      1 | NBS-LH2    | fig02  | s4        | 60.35  | True    |  84.87  |  -76.6   |  65.85  |  62.86  |     -0.04544  | hit       |  64.5  |  62.5  |     195   |     128.7 |
|      1 | NBS-LN2    | fig10  | s1        |  6.1   | False   |  15.41  |   -5.741 |  84.49  |  86.31  |      0.02145  | hit       |  81    | nan    |     131.8 |     nan   |
|      1 | NBS-LN2    | fig10  | s2        | 24.4   | False   |  44.24  |   29.37  | 178.9   | 175.4   |     -0.01987  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig10  | s3        | 43     | False   |  58.38  |   36.44  | 223.2   | 248.7   |      0.1144   | hit       | 196.6  | nan    |     136.5 |     nan   |
|      1 | NBS-LN2    | fig10  | s4        | 60.35  | False   |  48.78  |   27.15  | nan     | 276.4   |    nan        | none      | 236.3  | nan    |     215.2 |     nan   |
|      1 | NBS-LN2    | fig11  | s1        |  6.1   | False   |  14.42  |   -8.698 |  79.31  |  72.64  |     -0.08407  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11  | s2        | 24.4   | False   |  69.62  |   63.94  | 128.2   | 142.9   |      0.1145   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11  | s3        | 43     | False   |  63.56  |   50.47  | nan     | 196.9   |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11  | s4        | 60.35  | False   |  52.19  |   25.42  | 199.6   | 214.4   |      0.07429  | hit       | 192.7  | 213.1  |     231.2 |     196.8 |
|      1 | NBS-LN2    | fig12  | s1        |  6.1   | False   |   9.841 |   -3.034 |  44.54  |  41.65  |     -0.06485  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig12  | s2        | 24.4   | False   |  41.86  |   28.31  |  74.36  |  81.88  |      0.1011   | hit       | nan    |  81.12 |     nan   |     132.2 |
|      1 | NBS-LN2    | fig12  | s3        | 43     | False   |  19.79  |    8.447 | 115.7   | 113.2   |     -0.02108  | hit       | 102    | 113    |     166.1 |     120.7 |
|      1 | NBS-LN2    | fig12  | s4        | 60.35  | False   |  21.42  |   -2.883 | 119.1   | 125     |      0.04905  | hit       | 113.3  | 121    |     283.5 |     266.3 |
|      1 | NBS-LH2sub | fig03  | s1        |  6.1   | True    |  40.43  |  -35.17  |  39.44  |  38.72  |     -0.01838  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig03  | s2        | 24.4   | True    |  22.38  |  -17.75  |  94.9   |  87     |     -0.08328  | hit       | nan    |  87    |     nan   |     125.3 |
|      1 | NBS-LH2sub | fig03  | s3        | 43     | True    |  45.79  |  -35.5   | 129.7   | 118     |     -0.09052  | hit       | 125.8  | 118    |     130.6 |     179   |
|      1 | NBS-LH2sub | fig03  | s4        | 60.35  | True    |  57.19  |  -38.09  | 139.5   | 128.3   |     -0.07999  | hit       | 137.2  | 128    |     212.8 |     190.8 |
|      1 | NBS-LH2sub | fig04  | s1        |  6.1   | True    |  45.22  |   32.47  |  21.83  |  31.46  |      0.4413   | hit       | nan    |  19.5  |     nan   |     141.7 |
|      1 | NBS-LH2sub | fig04  | s2        | 24.4   | True    |  43.2   |   12.47  |  49.43  |  55.35  |      0.1199   | hit       |  42.75 |  54.5  |     203.1 |     162   |
|      1 | NBS-LH2sub | fig04  | s3        | 43     | True    |  30.5   |   -9.421 |  71.95  |  72.46  |      0.007094 | hit       |  68.5  |  69.5  |     235.4 |     189.7 |
|      1 | NBS-LH2sub | fig04  | s4        | 60.35  | True    |  46.58  |  -27.57  |  72.56  |  78.45  |      0.08111  | hit       |  69.75 | nan    |     248.8 |     nan   |
|      1 | NBS-LH2sub | fig05  | s1        |  6.1   | True    | 113     |   98.36  |  18.65  |  33.79  |      0.8123   | hit       | nan    |  23.75 |     nan   |     153.4 |
|      1 | NBS-LH2sub | fig05  | s2        | 24.4   | True    |  76.07  |   48.17  |  39.78  |  49.02  |      0.2324   | hit       | nan    |  44.5  |     nan   |     147.3 |
|      1 | NBS-LH2sub | fig05  | s3        | 43     | True    |  67.55  |   22.38  |  56.57  |  61.32  |      0.08395  | hit       |  52.25 |  58.5  |     129.4 |     178.5 |
|      1 | NBS-LH2sub | fig05  | s4        | 60.35  | True    |  69.65  |  -13.26  |  58.67  |  65.8   |      0.1215   | hit       |  57.5  | nan    |     224.2 |     nan   |
|      1 | NBS-LH2sub | fig06  | s1        |  6.1   | True    |  81.73  |   51.03  |  12.99  |  24.99  |      0.924    | hit       | nan    |  18.25 |     nan   |     140.7 |
|      1 | NBS-LH2sub | fig06  | s2        | 24.4   | True    |  98.31  |   73.51  |  26.56  |  38.66  |      0.4555   | hit       | nan    |  36.75 |     nan   |     147.9 |
|      1 | NBS-LH2sub | fig06  | s3        | 43     | True    |  96.81  |   54     |  39.07  |  47.16  |      0.207    | hit       |  33.5  | nan    |     224   |     nan   |
|      1 | NBS-LH2sub | fig06  | s4        | 60.35  | True    | 118.3   |   59.41  |  38.88  |  50.98  |      0.3111   | hit       |  37.5  | nan    |     234.2 |     nan   |
|      1 | NBS-LH2sub | fig07  | s1        |  6.1   | True    | 120.1   |  108.9   |   8.463 |  21.74  |      1.569    | hit       | nan    |  15.5  |     nan   |     149.3 |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4   | True    | 101.9   |   66.92  |  16.94  |  30.44  |      0.7973   | hit       |  15.5  |  18.75 |     132.4 |     226.8 |
|      1 | NBS-LH2sub | fig07  | s3        | 43     | True    |  64.52  |   19.42  |  25.64  |  34.98  |      0.3644   | hit       |  22.5  |  22    |     228   |     215.1 |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35  | True    |  49.77  |  -40.15  |  25.87  |  36.95  |      0.4282   | hit       |  22.5  | nan    |     271.2 |     nan   |
|      2 | GRC-H2     | 1b     | SD17      |  0.371 | True    |  77     |  -70.49  |  26.82  |  16.03  |     -0.4021   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 1b     | SD18      |  1.286 | True    |  75.97  |  -67.84  |  29.44  |  18.75  |     -0.3629   | hit       | nan    |  12    |     nan   |     127.4 |
|      1 | GRC-H2     | 3b     | SD17      |  0.371 | True    |  28.25  |   25.75  |  10.91  |  15.15  |      0.3887   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | GRC-H2     | 3b     | SD18      |  1.286 | True    |  51.76  |   42.84  |  13.37  |  17.58  |      0.3143   | hit       | nan    |  13.25 |     nan   |     145.5 |
|      2 | GRC-H2     | 6b     | SD17      |  0.371 | True    |  62.98  |  -56.98  |  10.81  |   9.538 |     -0.1178   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 6b     | SD18      |  1.286 | True    |  36.21  |  -33.21  |  13.79  |  12.34  |     -0.1055   | hit       | nan    |   7.55 |     nan   |     144.7 |
|      2 | GRC-H2     | 7b     | SD17      |  0.371 | True    |  36.57  |  -26.27  |   9.336 |   9.645 |      0.03304  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 7b     | SD18      |  1.286 | True    |  84.47  |  -74.32  |  12.18  |   5.421 |     -0.5549   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 8b     | SD17      |  0.371 | True    |  45.8   |  -35.09  |   5.532 |   6.23  |      0.1263   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 8b     | SD18      |  1.286 | True    |  54.75  |  -48.01  |   7.106 |   4.989 |     -0.2979   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 12b    | SD17      |  0.371 | True    |  70.5   |  -64.58  |  14.73  |  10.76  |     -0.2694   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 12b    | SD18      |  1.286 | True    |  60.83  |  -53.58  |  17.84  |  13.07  |     -0.2674   | hit       | nan    |   7.75 |     nan   |     146.3 |
|      2 | GRC-H2     | 15b    | SD17      |  0.371 | True    |  45.66  |  -36.84  |   6.952 |   7.239 |      0.04135  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 15b    | SD18      |  1.286 | True    |  55.77  |  -39.5   |   9.451 |   5.135 |     -0.4567   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 16b    | SD17      |  0.371 | True    |  58.27  |  -54.23  |  17.25  |  12.72  |     -0.2625   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | GRC-H2     | 16b    | SD18      |  1.286 | True    |  58.96  |  -51.41  |  21.19  |  15.13  |     -0.2862   | hit       | nan    |   8.75 |     nan   |     137.6 |
