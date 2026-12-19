# Development baseline: variant `jin2019`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       30.9 |         1 |           0.53   |        0.476  |     0 |     nan    |    nan       |       nan    |        0 |       0 |    1.54 |   3.53  | 2.54  |
|      1 | KAIST      |         3 |         7 |       68.1 |         3 |           1      |        0.743  |     0 |     nan    |    nan       |       nan    |        5 |       0 |    3.4  |   6.67  | 5.03  |
|      1 | NBS-LH2    |         1 |         4 |       38.3 |         1 |           0.0194 |        0.0826 |     2 |       1.12 |      0.0171  |        42.1  |        0 |       0 |    1.91 |   0.129 | 1.02  |
|      1 | NBS-LH2sub |         5 |        20 |       29.7 |         5 |           0.0535 |        0.188  |    12 |       2.52 |      0.0422  |        48.1  |        0 |       0 |    1.49 |   0.357 | 0.922 |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.042  |        0.276  |     0 |     nan    |    nan       |       nan    |        0 |       0 |  nan    |   0.28  | 0.28  |
|      1 | UF         |        10 |        20 |       76.5 |         4 |           1      |        1      |     0 |     nan    |    nan       |       nan    |        8 |       0 |    3.83 |   6.67  | 5.25  |
|      2 | Darr       |         2 |         4 |      117   |         2 |           1      |        1      |     0 |     nan    |    nan       |       nan    |        4 |       0 |    5.86 |   6.67  | 6.27  |
|      2 | F2         |         1 |         1 |      106   |         1 |           1      |        1      |     0 |     nan    |    nan       |       nan    |        1 |       0 |    5.28 |   6.67  | 5.98  |
|      2 | KAIST      |         6 |        14 |       70.5 |         6 |           1      |        0.757  |     1 |       2    |      0.00771 |         9.95 |       10 |       0 |    3.52 |   6.67  | 5.1   |
|      1 | TIER 1     |        23 |        53 |       48.7 |       nan |           0.441  |        0.461  |   nan |       1.82 |      0.0297  |        45.1  |       13 |       0 |    2.43 |   2.94  | 2.51  |
|      2 | TIER 2     |         9 |        19 |       97.8 |       nan |           1      |        0.919  |   nan |       2    |      0.00771 |         9.95 |       15 |       0 |    4.89 |   6.67  | 5.78  |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.318 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     4.613 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     5.811 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     3.754 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     5.149 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     6.374 |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     5.666 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     4.952 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     4.584 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     3.317 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     4.333 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     2.302 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     2.565 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |    21.24  |  128    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |    11.66  |  400    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |    10.69  |  384    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |    14.06  |  208    |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    41.52  |  150    |          52 |                 1 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |    17.26  |  120    |           3 |                 0 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |    13.78  |  104    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |    14.34  |   70    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |     9.755 |   45    |           0 |                 0 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    23.34  |  291.2  |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    14.72  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    18.29  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    19.04  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    31.76  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    18.49  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    14.7   |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    27.98  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    35.02  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    19.73  |  150    |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |      z | local   |   rms_K |    bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|-------:|:--------|--------:|----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF         | c1          | up         |  0.149 | True    |  35.75  |  31.65    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c1          | dn         |  0.401 | True    |  27.27  |  24.4     | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c2          | up         |  0.149 | True    |  64.44  |  58.54    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c2          | dn         |  0.401 | True    |  52.98  |  48.32    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c3          | up         |  0.149 | True    |  70.28  |  61.22    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c3          | dn         |  0.401 | True    |  57.55  |  51.21    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c4          | up         |  0.149 | True    |  58.82  |  52.35    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c4          | dn         |  0.401 | True    |  52.2   |  46.39    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c5          | up         |  0.149 | True    |  48.06  |  41.31    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c5          | dn         |  0.401 | True    |  41.28  |  35.63    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c6          | up         |  0.149 | True    |  94.73  |  84.25    | nan     |  nan    |     nan       | none      |  23.25 | nan    |     149.1 |    nan    |
|      1 | UF         | c6          | dn         |  0.401 | True    |  78.57  |  70.56    | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c7          | up         |  0.149 | True    | 112     | 102.5     |  21.82  |  nan    |     nan       | miss      |  18.5  | nan    |     136.8 |    nan    |
|      1 | UF         | c7          | dn         |  0.401 | True    | 105.3   |  96.54    |  24.19  |  nan    |     nan       | miss      |  21.25 | nan    |     132.3 |    nan    |
|      1 | UF         | c8          | up         |  0.149 | True    | 109.1   |  98.49    |  18.94  |  nan    |     nan       | miss      |  17.25 | nan    |     126.2 |    nan    |
|      1 | UF         | c8          | dn         |  0.401 | True    |  99.88  |  90.32    |  20.81  |  nan    |     nan       | miss      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c9          | up         |  0.149 | True    | 116.6   | 106.1     |  16.78  |  nan    |     nan       | miss      |  14.25 | nan    |     142.4 |    nan    |
|      1 | UF         | c9          | dn         |  0.401 | True    | 113.4   | 103.2     |  17.77  |  nan    |     nan       | miss      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c10         | up         |  0.149 | True    | 104.4   |  95.98    |   8.405 |  nan    |     nan       | miss      |   8    | nan    |     143.4 |    nan    |
|      1 | UF         | c10         | dn         |  0.401 | True    |  87.4   |  80.4     |  12.98  |  nan    |     nan       | miss      | nan    | nan    |     nan   |    nan    |
|      2 | F2         | F2          | exit       |  0.61  | True    | 105.7   |  96.96    |  13.71  |  nan    |     nan       | miss      |  13.25 | nan    |     137.9 |    nan    |
|      2 | Darr       | t31         | up         |  0.149 | True    | 120.7   | 108.1     |  17.11  |  nan    |     nan       | miss      |  16.9  | nan    |     131.3 |    nan    |
|      2 | Darr       | t31         | dn         |  0.401 | True    | 117.8   | 104.5     |  18.1   |  nan    |     nan       | miss      |  17.65 | nan    |     129.1 |    nan    |
|      2 | Darr       | t40         | up         |  0.149 | True    | 117.5   | 104.6     |  15.47  |  nan    |     nan       | miss      |  15.15 | nan    |     130.3 |    nan    |
|      2 | Darr       | t40         | dn         |  0.401 | True    | 113.1   | 100.4     |  16.78  |  nan    |     nan       | miss      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02       | s1         |  6.1   | True    |  32.23  |  25.09    |  26.14  |   23.34 |      -0.1073  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02       | s2         | 24.4   | True    |  32.82  |  15.38    |  42.94  |   47.73 |       0.1115  | hit       |  35.5  | nan    |     122.6 |    nan    |
|      1 | NBS-LH2    | fig02       | s3         | 43     | True    |  28.09  | -26.59    |  65.56  |   59.53 |      -0.09206 | hit       |  58.5  |  57.25 |     130.6 |    114.5  |
|      1 | NBS-LH2    | fig02       | s4         | 60.35  | True    |  59.89  | -55.6     |  65.85  |   64.57 |      -0.0194  | hit       |  64.5  |  63.5  |     195   |    127    |
|      1 | NBS-LN2    | fig10       | s1         |  6.1   | False   |  54.65  |  40.64    |  84.49  |  161    |       0.905   | hit       |  81    | nan    |     131.8 |    nan    |
|      1 | NBS-LN2    | fig10       | s2         | 24.4   | False   |  18.76  |  -2.104   | 178.9   |  158.1  |      -0.1163  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig10       | s3         | 43     | False   |  40.3   |  22.69    | 223.2   |  230    |       0.03084 | hit       | 196.6  | 218.8  |     136.5 |    209.6  |
|      1 | NBS-LN2    | fig10       | s4         | 60.35  | False   |  28.9   |  14.41    | nan     |  256.8  |     nan       | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11       | s1         |  6.1   | False   |  56.63  |  43.86    |  79.31  |  131    |       0.6518  | hit       | nan    | 108.6  |     nan   |    181.5  |
|      1 | NBS-LN2    | fig11       | s2         | 24.4   | False   |  19.77  |  13.74    | 128.2   |  133.7  |       0.04244 | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s3         | 43     | False   |  41.31  |  26.36    | nan     |  188.3  |     nan       | none      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s4         | 60.35  | False   |  27.38  |   3.147   | 199.6   |  208.5  |       0.04448 | hit       | 192.7  | 205    |     231.2 |    157.5  |
|      1 | NBS-LN2    | fig12       | s1         |  6.1   | False   |  51.07  |  33.12    |  44.54  |   79.69 |       0.7891  | hit       | nan    |  69.02 |     nan   |    187.6  |
|      1 | NBS-LN2    | fig12       | s2         | 24.4   | False   |   7.556 |  -2.151   |  74.36  |   82.32 |       0.107   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12       | s3         | 43     | False   |  13.38  |  -3.183   | 115.7   |  111.6  |      -0.03531 | hit       | 102    | 105    |     166.1 |    204.4  |
|      1 | NBS-LN2    | fig12       | s4         | 60.35  | False   |  22.31  |  -9.928   | 119.1   |  124.1  |       0.04205 | hit       | 113.3  | 121    |     283.5 |    247.9  |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1   | True    |  24.91  |  21.56    |  39.44  |   47.58 |       0.2063  | hit       | nan    |  47    |     nan   |     48.24 |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4   | True    |  15.2   |   4.783   |  94.9   |   96.3  |       0.01473 | hit       | nan    |  95.5  |     nan   |     57.86 |
|      1 | NBS-LH2sub | fig03       | s3         | 43     | True    |  16.85  | -11.11    | 129.7   |  124.6  |      -0.03936 | hit       | 125.8  | 123.5  |     130.6 |    169.1  |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35  | True    |  23.66  | -13.69    | 139.5   |  136.1  |      -0.02378 | hit       | 137.2  | 134    |     212.8 |    228.2  |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1   | True    |  32.19  |  29.4     |  21.83  |   36.36 |       0.6656  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4   | True    |  24.78  |  10.94    |  49.43  |   54.54 |       0.1034  | hit       |  42.75 |  54    |     203.1 |     54.75 |
|      1 | NBS-LH2sub | fig04       | s3         | 43     | True    |   9.176 |  -3.834   |  71.95  |   69.53 |      -0.03374 | hit       |  68.5  |  66.25 |     235.4 |    194.2  |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35  | True    |  26.58  | -10.93    |  72.56  |   76.29 |       0.05135 | hit       |  69.75 |  69.5  |     248.8 |    219.1  |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1   | True    |  27.76  |  22.93    |  18.65  |   28.38 |       0.5221  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4   | True    |  21.8   |  -2.929   |  39.78  |   44.06 |       0.1077  | hit       | nan    |  36.75 |     nan   |    101.6  |
|      1 | NBS-LH2sub | fig05       | s3         | 43     | True    |  44.8   | -41.76    |  56.57  |   53.41 |      -0.05582 | hit       |  52.25 |  50    |     129.4 |    110.6  |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35  | True    |  83.22  | -79.14    |  58.67  |   56.63 |      -0.03472 | hit       |  57.5  |  55.5  |     224.2 |    147.1  |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1   | True    |  28.94  |  10.26    |  12.99  |   21.12 |       0.6265  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4   | True    |  33.19  |   8.122   |  26.56  |   31.14 |       0.1724  | hit       | nan    |  27    |     nan   |     97.34 |
|      1 | NBS-LH2sub | fig06       | s3         | 43     | True    |  31.63  |  -1.04    |  39.07  |   39.89 |       0.02109 | hit       |  33.5  |  36.5  |     224   |    132.6  |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35  | True    |  55.81  |   6.671   |  38.88  |   41.97 |       0.07933 | hit       |  37.5  |  38.75 |     234.2 |    178.4  |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1   | True    |  23.75  |  16.4     |   8.463 |   13.42 |       0.586   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4   | True    |  27.17  |   9.278   |  16.94  |   21.6  |       0.2751  | hit       |  15.5  |  17.75 |     132.4 |    134.1  |
|      1 | NBS-LH2sub | fig07       | s3         | 43     | True    |  18.69  |  -5.309   |  25.64  |   26.86 |       0.04775 | hit       |  22.5  |  22.75 |     228   |    200.2  |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35  | True    |  24.41  | -15.49    |  25.87  |   28.03 |       0.0837  | hit       |  22.5  |  22.5  |     271.2 |    239.5  |
|      1 | KAIST      | LN2_case6   | A          |  1     | True    | 126.7   | 118.3     | 131.4   |  nan    |     nan       | miss      | 129    | nan    |     127.4 |    nan    |
|      1 | KAIST      | LN2_case6   | B          |  6.5   | True    |  48.9   | -37.84    | 218.9   |  243.9  |       0.1142  | hit       | 217    | nan    |     133.4 |    nan    |
|      1 | KAIST      | LAr_case12  | A          |  1     | True    | 125.4   | 116.7     | 125     |  nan    |     nan       | miss      | 117    | nan    |     151.4 |    nan    |
|      1 | KAIST      | LAr_case12  | B          |  6.5   | True    |  28.37  |   2.863   | 249.4   |  nan    |     nan       | miss      | 234    | nan    |     153.8 |    nan    |
|      1 | KAIST      | LOX_case1   | A          |  1     | True    |  92.04  |  81.09    |  81.43  |  nan    |     nan       | miss      |  76    | nan    |     168   |    nan    |
|      1 | KAIST      | LOX_case1   | C2         |  5     | True    |  34.89  |  25.79    | 130.5   |  nan    |     nan       | miss      | 129    | nan    |     161   |    nan    |
|      1 | KAIST      | LOX_case1   | B          |  6.5   | True    |  20.16  |  -7.593   | 152.8   |  166.2  |       0.08782 | hit       | 150    | nan    |     162.9 |    nan    |
|      2 | KAIST      | LN2_case4   | A          |  1     | True    | 130.5   | 121.4     | 105.5   |  nan    |     nan       | miss      | 101    | nan    |     132.1 |    nan    |
|      2 | KAIST      | LN2_case4   | B          |  6.5   | True    |  40.41  | -25.5     | 191.6   |  247.4  |       0.2912  | hit       | 189.5  | nan    |     117.9 |    nan    |
|      2 | KAIST      | LN2_case13  | A          |  1     | True    | 118.3   | 109.1     | 165.8   |  nan    |     nan       | miss      | 165    | nan    |     124.8 |    nan    |
|      2 | KAIST      | LN2_case13  | B          |  6.5   | True    |  56.6   | -43.37    | 307.7   |  340.9  |       0.1079  | hit       | 295    | nan    |     133.5 |    nan    |
|      2 | KAIST      | LAr_case4   | A          |  1     | True    | 116.1   | 106.7     | 161.3   |  nan    |     nan       | miss      | 148    | nan    |     143.7 |    nan    |
|      2 | KAIST      | LAr_case4   | B          |  6.5   | True    |  29.74  |  -7.566   | 328.1   |  nan    |     nan       | miss      | 314    | nan    |     155.7 |    nan    |
|      2 | KAIST      | LAr_case10  | A          |  1     | True    | 114.8   | 104.7     | 138     |  nan    |     nan       | miss      | 124    | nan    |     145.5 |    nan    |
|      2 | KAIST      | LAr_case10  | B          |  6.5   | True    |  22.1   |  -0.04161 | 260.3   |  nan    |     nan       | miss      | nan    | nan    |     nan   |    nan    |
|      2 | KAIST      | LOX_case5   | A          |  1     | True    | 111.5   | 105       | 116.4   |  nan    |     nan       | miss      | 106    | nan    |     172   |    nan    |
|      2 | KAIST      | LOX_case5   | C2         |  5     | True    |  34.97  |  13.15    | 222.1   |  nan    |     nan       | miss      | 217    | nan    |     160.5 |    nan    |
|      2 | KAIST      | LOX_case5   | B          |  6.5   | True    |  35.01  | -28.11    | 259.5   |  265.8  |       0.0243  | hit       | 259    | 261    |     157.3 |    167.3  |
|      2 | KAIST      | LOX_case12  | A          |  1     | True    | 105.1   |  94.32    | 179.9   |  nan    |     nan       | miss      | 156    | nan    |     165.8 |    nan    |
|      2 | KAIST      | LOX_case12  | C2         |  5     | True    |  35.32  |   3.049   | 346.1   |  nan    |     nan       | miss      | 332    | nan    |     156.9 |    nan    |
|      2 | KAIST      | LOX_case12  | B          |  6.5   | True    |  36.24  | -22.52    | 407.7   |  476.2  |       0.168   | hit       | 401    | nan    |     154.9 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79  | False   |  28.98  |  -5.803   |  26.29  |   15.43 |      -0.413   | hit       |  24.34 | nan    |     187.3 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79  | False   |  28.84  |  -5.76    |  26.45  |   15.43 |      -0.4167  | hit       |  24.34 | nan    |     187   |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79  | True    |  29.12  |  -5.954   |  26.7   |   15.43 |      -0.4222  | hit       |  24.34 | nan    |     187.7 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11  | False   |  33.41  | -10.62    |  36.4   |   16.87 |      -0.5365  | hit       |  34.87 | nan    |     167.3 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11  | False   |  31.85  |  -8.672   |  34.95  |   16.87 |      -0.5174  | hit       |  34.37 | nan    |     157.1 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11  | True    |  32.63  | -10.22    |  35.86  |   16.87 |      -0.5296  | hit       |  34.57 | nan    |     162.2 |    nan    |
