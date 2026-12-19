# Development baseline: variant `c16n3:C_r=0.26,K0=10`, resolution `coarse`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-H2     |         1 |         2 |       13.7 |         1 |           0.0951 |        0.188  |     0 |    nan     |     nan      |        nan   |        0 |       0 |   0.686 |   0.634 | 0.66  |
|      1 | NBS-LH2    |         1 |         4 |       32.2 |         1 |           0.0212 |        0.0502 |     2 |      0.875 |       0.0133 |         33.8 |        0 |       0 |   1.61  |   0.142 | 0.875 |
|      1 | NBS-LH2sub |         5 |        20 |       32.8 |         5 |           0.0684 |        0.107  |    11 |      2.86  |       0.048  |         36.5 |        0 |       0 |   1.64  |   0.456 | 1.05  |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0365 |        0.0578 |     0 |    nan     |     nan      |        nan   |        0 |       0 | nan     |   0.243 | 0.243 |
|      2 | GRC-H2     |         7 |        14 |       79.8 |         7 |           0.379  |        0.376  |     0 |    nan     |     nan      |        nan   |        0 |       0 |   3.99  |   2.52  | 3.26  |
|      1 | TIER 1     |        10 |        26 |       26.2 |       nan |           0.0553 |        0.101  |   nan |      1.87  |       0.0306 |         35.2 |        0 |       0 |   1.31  |   0.369 | 0.707 |
|      2 | TIER 2     |         7 |        14 |       79.8 |       nan |           0.379  |        0.376  |   nan |    nan     |     nan      |        nan   |        0 |       0 |   3.99  |   2.52  | 3.26  |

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
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarse         | ok       |  15 | 0.5  |    10.84  |   128   |           0 |                 1 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarse         | ok       |  15 | 2    |     5.648 |   400   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarse         | ok       |  15 | 2    |     5.179 |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarse         | ok       |  15 | 2    |     4.216 |   208   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarse      | ok       |  15 | 0.5  |     8.344 |   150   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarse      | ok       |  15 | 0.5  |     8.364 |   120   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarse      | ok       |  15 | 0.5  |     8.274 |   104   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarse      | ok       |  15 | 0.5  |     8.037 |    70   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarse      | ok       |  15 | 0.5  |     9.73  |    45   |           1 |                 2 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__coarse             | ok       |  12 | 0.1  |     7.253 |    39.4 |           0 |                 0 |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__coarse             | ok       |  12 | 0.1  |     7.461 |    21.5 |           0 |                 0 |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__coarse             | ok       |  12 | 0.1  |     6.933 |    32.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__coarse             | ok       |  12 | 0.1  |     6.621 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__coarse             | ok       |  12 | 0.1  |     6.236 |    26.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__coarse            | ok       |  12 | 0.1  |     7.098 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__coarse            | ok       |  12 | 0.1  |     6.302 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__coarse            | ok       |  12 | 0.1  |     7.204 |    29.8 |           0 |                 0 |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__coarse | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2    | fig02  | s1        |  6.1   | True    |  32.78  |   26.85  |  26.14  |  24.54  |     -0.06144  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02  | s2        | 24.4   | True    |  31.08  |   19.7   |  42.94  |  44.17  |      0.02871  | hit       |  35.5  | nan    |     122.6 |    nan    |
|      1 | NBS-LH2    | fig02  | s3        | 43     | True    |  17.64  |  -17.34  |  65.56  |  59.7   |     -0.08942  | hit       |  58.5  |  57.25 |     130.6 |    121.4  |
|      1 | NBS-LH2    | fig02  | s4        | 60.35  | True    |  47.14  |  -44.17  |  65.85  |  64.45  |     -0.02124  | hit       |  64.5  |  64    |     195   |    136.6  |
|      1 | NBS-LN2    | fig10  | s1        |  6.1   | False   |  16.58  |   -7.285 |  84.49  |  84.22  |     -0.003198 | hit       |  81    | nan    |     131.8 |    nan    |
|      1 | NBS-LN2    | fig10  | s2        | 24.4   | False   |  43.64  |   27.72  | 178.9   | 172.8   |     -0.03414  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig10  | s3        | 43     | False   |  54.91  |   34.28  | 223.2   | 242.1   |      0.08475  | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10  | s4        | 60.35  | False   |  43.13  |   24.72  | nan     | 265.2   |    nan        | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11  | s1        |  6.1   | False   |  15.59  |   -9.588 |  79.31  |  70.79  |     -0.1074   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s2        | 24.4   | False   |  68.28  |   62.41  | 128.2   | 139.3   |      0.08603  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s3        | 43     | False   |  57.05  |   45.51  | nan     | 191.6   |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s4        | 60.35  | False   |  36.66  |   12.99  | 199.6   | 209.5   |      0.04956  | hit       | 192.7  | 208.9  |     231.2 |    150.7  |
|      1 | NBS-LN2    | fig12  | s1        |  6.1   | False   |  10.26  |   -3.384 |  44.54  |  41.4   |     -0.07055  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12  | s2        | 24.4   | False   |  41.49  |   28.13  |  74.36  |  81.75  |      0.09925  | hit       | nan    |  81.4  |     nan   |    129.6  |
|      1 | NBS-LN2    | fig12  | s3        | 43     | False   |  18.18  |    7.726 | 115.7   | 114.9   |     -0.006224 | hit       | 102    | 107    |     166.1 |    222.3  |
|      1 | NBS-LN2    | fig12  | s4        | 60.35  | False   |  21.32  |   -5.169 | 119.1   | 123.5   |      0.03652  | hit       | 113.3  | 122.9  |     283.5 |    258.8  |
|      1 | NBS-LH2sub | fig03  | s1        |  6.1   | True    |  27.6   |   23.79  |  39.44  |  49.66  |      0.259    | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig03  | s2        | 24.4   | True    |   9.453 |    1.958 |  94.9   |  91.57  |     -0.03514  | hit       | nan    |  91.5  |     nan   |    120.8  |
|      1 | NBS-LH2sub | fig03  | s3        | 43     | True    |  19.88  |  -12.56  | 129.7   | 124.2   |     -0.04275  | hit       | 125.8  | 119.5  |     130.6 |    198.5  |
|      1 | NBS-LH2sub | fig03  | s4        | 60.35  | True    |  30.68  |  -15.68  | 139.5   | 133.9   |     -0.04013  | hit       | 137.2  | 133.2  |     212.8 |    229.8  |
|      1 | NBS-LH2sub | fig04  | s1        |  6.1   | True    |  31.21  |   23.72  |  21.83  |  28.08  |      0.2863   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04  | s2        | 24.4   | True    |  28.71  |   16.8   |  49.43  |  52.13  |      0.05464  | hit       |  42.75 |  51.75 |     203.1 |    136.3  |
|      1 | NBS-LH2sub | fig04  | s3        | 43     | True    |  11.45  |    2.81  |  71.95  |  70.74  |     -0.01685  | hit       |  68.5  |  67.75 |     235.4 |    216.6  |
|      1 | NBS-LH2sub | fig04  | s4        | 60.35  | True    |  27.83  |   -1.736 |  72.56  |  76.8   |      0.05842  | hit       |  69.75 |  69.5  |     248.8 |    235.3  |
|      1 | NBS-LH2sub | fig05  | s1        |  6.1   | True    |  30.56  |   26.48  |  18.65  |  21.33  |      0.1441   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05  | s2        | 24.4   | True    |  14.92  |    3.996 |  39.78  |  39     |     -0.01962  | hit       | nan    |  38.5  |     nan   |     62.59 |
|      1 | NBS-LH2sub | fig05  | s3        | 43     | True    |  31.73  |  -29.61  |  56.57  |  52.61  |     -0.06992  | hit       |  52.25 |  50.5  |     129.4 |    119.9  |
|      1 | NBS-LH2sub | fig05  | s4        | 60.35  | True    |  58.55  |  -55.61  |  58.67  |  57.11  |     -0.02654  | hit       |  57.5  |  56.5  |     224.2 |    157.5  |
|      1 | NBS-LH2sub | fig06  | s1        |  6.1   | True    |  31.96  |    7.159 |  12.99  |  15.61  |      0.202    | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06  | s2        | 24.4   | True    |  42     |   17.6   |  26.56  |  29.18  |      0.09864  | hit       | nan    |  28.5  |     nan   |     95.57 |
|      1 | NBS-LH2sub | fig06  | s3        | 43     | True    |  38.05  |   13.57  |  39.07  |  39.03  |     -0.001098 | hit       |  33.5  |  36.75 |     224   |    168    |
|      1 | NBS-LH2sub | fig06  | s4        | 60.35  | True    |  72.86  |   32.64  |  38.88  |  42.55  |      0.09432  | hit       |  37.5  |  38.75 |     234.2 |    214.9  |
|      1 | NBS-LH2sub | fig07  | s1        |  6.1   | True    |  37.04  |   22.49  |   8.463 |  11.19  |      0.3217   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4   | True    |  47.56  |   23.69  |  16.94  |  20.27  |      0.1966   | hit       |  15.5  |  19.5  |     132.4 |    192.3  |
|      1 | NBS-LH2sub | fig07  | s3        | 43     | True    |  34.18  |    5.009 |  25.64  |  26.87  |      0.04792  | hit       |  22.5  |  22.5  |     228   |    234.1  |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35  | True    |  29.96  |  -12.33  |  25.87  |  29.18  |      0.1281   | hit       |  22.5  | nan    |     271.2 |    nan    |
|      2 | GRC-H2     | 1b     | SD17      |  0.371 | True    |  88.66  |  -80.32  |  26.82  |  14.34  |     -0.4652   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 1b     | SD18      |  1.286 | True    | 112.1   | -100.7   |  29.44  |  11.66  |     -0.6041   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD17      |  0.371 | True    |  21.59  |   19.3   |  10.91  |  14.65  |      0.3423   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD18      |  1.286 | True    |   5.862 |   -4.416 |  13.37  |  12.94  |     -0.03284  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD17      |  0.371 | True    |  77.66  |  -70.35  |  10.81  |   8.541 |     -0.2101   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD18      |  1.286 | True    |  80.92  |  -73.17  |  13.79  |   8.166 |     -0.408    | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD17      |  0.371 | True    |  47.96  |  -39.28  |   9.336 |   8.846 |     -0.05246  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD18      |  1.286 | True    |  94.39  |  -82.73  |  12.18  |   4.46  |     -0.6338   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD17      |  0.371 | True    |  61     |  -50.36  |   5.532 |   5.624 |      0.01676  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD18      |  1.286 | True    |  76.75  |  -67.53  |   7.106 |   3.812 |     -0.4636   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD17      |  0.371 | True    |  86.59  |  -78.86  |  14.73  |   9.264 |     -0.3712   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD18      |  1.286 | True    |  96.58  |  -85.76  |  17.84  |   8.52  |     -0.5223   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD17      |  0.371 | True    |  59.82  |  -51.24  |   6.952 |   6.631 |     -0.04612  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD18      |  1.286 | True    |  66.41  |  -46.6   |   9.451 |   4.1   |     -0.5662   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD17      |  0.371 | True    |  76.44  |  -70.55  |  17.25  |  10.7   |     -0.3796   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD18      |  1.286 | True    |  91.33  |  -80.83  |  21.19  |  10.21  |     -0.5182   | hit       | nan    | nan    |     nan   |    nan    |
