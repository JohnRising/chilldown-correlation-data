# Development baseline: variant `c16n3:C_r=0.26,K0=20`, resolution `coarse`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-H2     |         1 |         2 |       19.1 |         1 |           0.0954 |        0.211  |     0 |     nan    |     nan      |        nan   |        0 |       0 |   0.956 |   0.636 | 0.796 |
|      1 | NBS-LH2    |         1 |         4 |       45.5 |         1 |           0.0536 |        0.0633 |     2 |       2.88 |       0.0437 |         42.8 |        0 |       0 |   2.28  |   0.357 | 1.32  |
|      1 | NBS-LH2sub |         5 |        20 |       29.2 |         5 |           0.0431 |        0.089  |    12 |       3.17 |       0.0461 |         44   |        0 |       0 |   1.46  |   0.287 | 0.873 |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0366 |        0.063  |     0 |     nan    |     nan      |        nan   |        0 |       0 | nan     |   0.244 | 0.244 |
|      2 | GRC-H2     |         7 |        14 |       86.2 |         7 |           0.403  |        0.417  |     0 |     nan    |     nan      |        nan   |        0 |       0 |   4.31  |   2.69  | 3.5   |
|      1 | TIER 1     |        10 |        26 |       31.3 |       nan |           0.0572 |        0.107  |   nan |       3.02 |       0.0449 |         43.4 |        0 |       0 |   1.56  |   0.381 | 0.808 |
|      2 | TIER 2     |         7 |        14 |       86.2 |       nan |           0.403  |        0.417  |   nan |     nan    |     nan      |        nan   |        0 |       0 |   4.31  |   2.69  | 3.5   |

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
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarse         | ok       |  15 | 0.5  |     9.142 |   128   |           0 |                 1 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarse         | ok       |  15 | 2    |     3.001 |   400   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarse         | ok       |  15 | 2    |     2.945 |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarse         | ok       |  15 | 2    |     4.193 |   208   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarse      | ok       |  15 | 0.5  |    11.7   |   150   |           0 |                 2 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarse      | ok       |  15 | 0.5  |    12.53  |   120   |           0 |                 2 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarse      | ok       |  15 | 0.5  |     7.918 |   104   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarse      | ok       |  15 | 0.5  |     7.553 |    70   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarse      | ok       |  15 | 0.5  |     6.087 |    45   |           0 |                 0 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__coarse             | ok       |  12 | 0.1  |     7.101 |    39.4 |           0 |                 0 |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__coarse             | ok       |  12 | 0.1  |     7.12  |    21.5 |           0 |                 0 |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__coarse             | ok       |  12 | 0.1  |     6.911 |    32.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__coarse             | ok       |  12 | 0.1  |     6.963 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__coarse             | ok       |  12 | 0.1  |     6.412 |    26.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__coarse            | ok       |  12 | 0.1  |     7.098 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__coarse            | ok       |  12 | 0.1  |     6.478 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__coarse            | ok       |  12 | 0.1  |     7.116 |    29.8 |           0 |                 0 |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__coarse | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2    | fig02  | s1        |  6.1   | True    |   28.91 |   23.39  |  26.14  |  24.39  |     -0.06697  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02  | s2        | 24.4   | True    |   25.51 |    8.913 |  42.94  |  43.61  |      0.01548  | hit       |  35.5  | nan    |     122.6 |    nan    |
|      1 | NBS-LH2    | fig02  | s3        | 43     | True    |   38.56 |  -36.13  |  65.56  |  57.89  |     -0.117    | hit       |  58.5  |  55.5  |     130.6 |    116.5  |
|      1 | NBS-LH2    | fig02  | s4        | 60.35  | True    |   89.14 |  -78.58  |  65.85  |  62.32  |     -0.05361  | hit       |  64.5  |  61.75 |     195   |    123.6  |
|      1 | NBS-LN2    | fig10  | s1        |  6.1   | False   |   16.56 |   -7.068 |  84.49  |  85.02  |      0.006233 | hit       |  81    | nan    |     131.8 |    nan    |
|      1 | NBS-LN2    | fig10  | s2        | 24.4   | False   |   44.36 |   28.11  | 178.9   | 169.7   |     -0.05128  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig10  | s3        | 43     | False   |   56.41 |   35.18  | 223.2   | 241     |      0.07998  | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10  | s4        | 60.35  | False   |   45.85 |   26.2   | nan     | 267.6   |    nan        | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11  | s1        |  6.1   | False   |   15.6  |   -9.496 |  79.31  |  70.85  |     -0.1067   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s2        | 24.4   | False   |   70.97 |   65.4   | 128.2   | 141.8   |      0.1058   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s3        | 43     | False   |   63.58 |   50.24  | nan     | 197.5   |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s4        | 60.35  | False   |   50.59 |   23.46  | 199.6   | 213.1   |      0.06794  | hit       | 192.7  | 213.1  |     231.2 |    211    |
|      1 | NBS-LN2    | fig12  | s1        |  6.1   | False   |   10.37 |   -3.398 |  44.54  |  41.41  |     -0.0703   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12  | s2        | 24.4   | False   |   41.61 |   28.27  |  74.36  |  81.74  |      0.09923  | hit       | nan    |  81.12 |     nan   |    129.6  |
|      1 | NBS-LN2    | fig12  | s3        | 43     | False   |   18.3  |    7.821 | 115.7   | 114.9   |     -0.006189 | hit       | 102    | 107    |     166.1 |    222.7  |
|      1 | NBS-LN2    | fig12  | s4        | 60.35  | False   |   21.4  |   -5.092 | 119.1   | 123.5   |      0.03656  | hit       | 113.3  | 122.9  |     283.5 |    258.9  |
|      1 | NBS-LH2sub | fig03  | s1        |  6.1   | True    |   25.14 |   21.14  |  39.44  |  49.44  |      0.2533   | hit       | nan    |  37.75 |     nan   |     84.66 |
|      1 | NBS-LH2sub | fig03  | s2        | 24.4   | True    |    9.14 |   -2.245 |  94.9   |  90.62  |     -0.04516  | hit       | nan    |  90.5  |     nan   |    113.6  |
|      1 | NBS-LH2sub | fig03  | s3        | 43     | True    |   28    |  -17.31  | 129.7   | 121.7   |     -0.06189  | hit       | 125.8  | 117.5  |     130.6 |    173.8  |
|      1 | NBS-LH2sub | fig03  | s4        | 60.35  | True    |   42.89 |  -21.83  | 139.5   | 131.1   |     -0.06028  | hit       | 137.2  | 130.2  |     212.8 |    226.7  |
|      1 | NBS-LH2sub | fig04  | s1        |  6.1   | True    |   28.61 |   21.33  |  21.83  |  28.14  |      0.2891   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04  | s2        | 24.4   | True    |   24.63 |   11.98  |  49.43  |  51.56  |      0.04322  | hit       |  42.75 |  51.25 |     203.1 |    118.9  |
|      1 | NBS-LH2sub | fig04  | s3        | 43     | True    |    8.7  |   -5.075 |  71.95  |  68.77  |     -0.04429  | hit       |  68.5  |  66.25 |     235.4 |    195.9  |
|      1 | NBS-LH2sub | fig04  | s4        | 60.35  | True    |   23.41 |  -13.47  |  72.56  |  74.28  |      0.0236   | hit       |  69.75 |  69.5  |     248.8 |    217.2  |
|      1 | NBS-LH2sub | fig05  | s1        |  6.1   | True    |   25.25 |   20.23  |  18.65  |  21.05  |      0.1291   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05  | s2        | 24.4   | True    |   17.62 |   -8.666 |  39.78  |  38.46  |     -0.03298  | hit       | nan    |  38    |     nan   |     72.43 |
|      1 | NBS-LH2sub | fig05  | s3        | 43     | True    |   52.54 |  -47.91  |  56.57  |  51.25  |     -0.094    | hit       |  52.25 |  49.5  |     129.4 |     92.16 |
|      1 | NBS-LH2sub | fig05  | s4        | 60.35  | True    |   93.25 |  -86.81  |  58.67  |  55.79  |     -0.04914  | hit       |  57.5  |  55    |     224.2 |    140.7  |
|      1 | NBS-LH2sub | fig06  | s1        |  6.1   | True    |   26.55 |    3.409 |  12.99  |  15.12  |      0.1646   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06  | s2        | 24.4   | True    |   29.98 |    4.464 |  26.56  |  28.11  |      0.05824  | hit       | nan    |  27.5  |     nan   |     89.27 |
|      1 | NBS-LH2sub | fig06  | s3        | 43     | True    |   25.49 |   -8.19  |  39.07  |  37.52  |     -0.03968  | hit       |  33.5  |  36    |     224   |    137.1  |
|      1 | NBS-LH2sub | fig06  | s4        | 60.35  | True    |   46.46 |   -2.489 |  38.88  |  40.7   |      0.04672  | hit       |  37.5  |  38.75 |     234.2 |    181.3  |
|      1 | NBS-LH2sub | fig07  | s1        |  6.1   | True    |   19.76 |    7.583 |   8.463 |   9.933 |      0.1736   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4   | True    |   19.82 |    4.904 |  16.94  |  18.5   |      0.09221  | hit       |  15.5  |  18    |     132.4 |    136.6  |
|      1 | NBS-LH2sub | fig07  | s3        | 43     | True    |   14.84 |   -9.668 |  25.64  |  24.65  |     -0.03854  | hit       |  22.5  |  22.75 |     228   |    204.9  |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35  | True    |   21.9  |  -15.67  |  25.87  |  26.92  |      0.04058  | hit       |  22.5  |  22.5  |     271.2 |    243.2  |
|      2 | GRC-H2     | 1b     | SD17      |  0.371 | True    |   93.21 |  -84.48  |  26.82  |  13.73  |     -0.4881   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 1b     | SD18      |  1.286 | True    |  117.9  | -105.9   |  29.44  |  10.75  |     -0.635    | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD17      |  0.371 | True    |   21.3  |   18.68  |  10.91  |  14.65  |      0.3427   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD18      |  1.286 | True    |   16.94 |  -15.13  |  13.37  |  12.32  |     -0.07915  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD17      |  0.371 | True    |   83.25 |  -75.5   |  10.81  |   8.14  |     -0.2472   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD18      |  1.286 | True    |   93.4  |  -84.53  |  13.79  |   7.293 |     -0.4713   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD17      |  0.371 | True    |   53.17 |  -45.24  |   9.336 |   8.447 |     -0.09526  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD18      |  1.286 | True    |  101.6  |  -89.46  |  12.18  |   3.868 |     -0.6824   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD17      |  0.371 | True    |   66.74 |  -56.44  |   5.532 |   5.326 |     -0.03714  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD18      |  1.286 | True    |   86.41 |  -76.31  |   7.106 |   3.335 |     -0.5307   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD17      |  0.371 | True    |   87.88 |  -80.13  |  14.73  |   9.179 |     -0.3769   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD18      |  1.286 | True    |  106.2  |  -94.86  |  17.84  |   7.631 |     -0.5722   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD17      |  0.371 | True    |   65.36 |  -56.89  |   6.952 |   6.238 |     -0.1026   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD18      |  1.286 | True    |   73.3  |  -51.29  |   9.451 |   3.457 |     -0.6343   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD17      |  0.371 | True    |   76.7  |  -70.77  |  17.25  |  10.71  |     -0.3791   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD18      |  1.286 | True    |  101.7  |  -90.25  |  21.19  |   8.632 |     -0.5927   | hit       | nan    | nan    |     nan   |    nan    |
