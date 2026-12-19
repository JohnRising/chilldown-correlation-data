# Development baseline: variant `c15:C_r=0.30`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.7 |         3 |           0.0341 |        0.0884 |     5 |      11    |       0.0535 |        5.32  |        0 |       0 |   0.784 |   0.227 | 0.506 |
|      1 | UF        |        10 |        20 |       19.6 |         4 |           0.159  |        0.199  |     5 |       2.15 |       0.0918 |       10.4   |        0 |       6 |   0.978 |   1.06  | 1.02  |
|      2 | Darr      |         2 |         4 |       15.4 |         2 |           0.0681 |        0.0816 |     3 |       1.5  |       0.084  |        0.788 |        0 |       0 |   0.772 |   0.454 | 0.613 |
|      2 | F2        |         1 |         1 |       22.6 |         1 |           0.126  |        0.126  |     1 |       1.5  |       0.109  |        8.19  |        0 |       0 |   1.13  |   0.842 | 0.985 |
|      2 | KAIST     |         6 |        14 |       15.1 |         6 |           0.0491 |        0.1    |    10 |      13.2  |       0.0457 |        6.33  |        0 |       0 |   0.754 |   0.327 | 0.541 |
|      1 | TIER 1    |        13 |        27 |       17.6 |       nan |           0.0964 |        0.144  |   nan |       6.58 |       0.0727 |        7.85  |        0 |       6 |   0.881 |   0.643 | 0.762 |
|      2 | TIER 2    |         9 |        19 |       17.7 |       nan |           0.0811 |        0.103  |   nan |       5.42 |       0.0797 |        5.1   |        0 |       0 |   0.885 |   0.541 | 0.713 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.662 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.256 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.89  |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.879 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.599 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.058 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.298 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.77  |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.882 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     2.024 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.453 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.465 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.465 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    11.1   |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.33  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.458 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.38  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.1   |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.16  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.5   |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    11.04  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.5   |   590.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__coarseH             | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__coarseH             | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__coarseH             | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__coarseH             | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__coarseH             | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__coarseH            | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__coarseH            | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__coarseH            | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__coarseH | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset   | case       | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c1         | up        | 0.149 | True    |   9.479 |   -6.566 | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  16.41  |  -12.24  | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   8.06  |   -7.964 | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |  10.09  |   -7.525 | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  30.05  |  -25.68  | nan     |   24.36 |     nan       | false     | nan    |  24    |     nan   |     131.4 |
|      1 | UF        | c3         | dn        | 0.401 | True    |  33.51  |  -25.88  | nan     |   25.38 |     nan       | false     | nan    |  24    |     nan   |     131.3 |
|      1 | UF        | c4         | up        | 0.149 | True    |  10.48  |   -9.448 | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |  12.47  |   -9.651 | nan     |  nan    |     nan       | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  55.68  |  -50.71  | nan     |   21.57 |     nan       | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  53.01  |  -47     | nan     |   22.87 |     nan       | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.42  |   -9.329 | nan     |   26.28 |     nan       | false     |  23.25 |  25.5  |     149.1 |     126.3 |
|      1 | UF        | c6         | dn        | 0.401 | True    |  18.82  |  -13.98  | nan     |   27.17 |     nan       | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  19.31  |  -15.58  |  21.82  |   16.22 |      -0.2564  | hit       |  18.5  |  16    |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  22.33  |  -16.73  |  24.19  |   17.34 |      -0.2833  | hit       |  21.25 |  17    |     132.3 |     127.3 |
|      1 | UF        | c8         | up        | 0.149 | True    |  12.35  |  -10.42  |  18.94  |   16.32 |      -0.138   | hit       |  17.25 |  16    |     126.2 |     129.5 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  19.14  |  -15.51  |  20.81  |   16.89 |      -0.188   | hit       | nan    |  16.5  |     nan   |     129.7 |
|      1 | UF        | c9         | up        | 0.149 | True    |  10.33  |   -9.12  |  16.78  |   14.97 |      -0.1077  | hit       |  14.25 |  14.75 |     142.4 |     128.6 |
|      1 | UF        | c9         | dn        | 0.401 | True    |  12.69  |  -10.56  |  17.77  |   15.92 |      -0.1037  | hit       | nan    |  15.5  |     nan   |     121.5 |
|      1 | UF        | c10        | up        | 0.149 | True    |  16.18  |    8.919 |   8.405 |   12.2  |       0.452   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   8.589 |   -7.856 |  12.98  |   12.16 |      -0.06347 | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  22.57  |  -19.93  |  13.71  |   11.98 |      -0.1263  | hit       |  13.25 |  11.75 |     137.9 |     129.7 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  19.17  |  -16.76  |  17.11  |   14.86 |      -0.1317  | hit       |  16.9  |  14.65 |     131.3 |     130.2 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  16     |  -14.6   |  18.1   |   16.49 |      -0.08871 | hit       |  17.65 |  16.15 |     129.1 |     128   |
|      2 | Darr      | t40        | up        | 0.149 | True    |  14.36  |  -13.04  |  15.47  |   14.57 |      -0.05843 | hit       |  15.15 |  14.4  |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  12.25  |  -11.47  |  16.78  |   15.98 |      -0.04746 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  24.44  |  -17.64  | 131.4   |   95.67 |      -0.2721  | hit       | 129    |  95    |     127.4 |     126.5 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  11.71  |    6.06  | 218.9   |  228.5  |       0.04396 | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |   8.621 |    3.647 | 125     |  134.1  |       0.07296 | hit       | 117    | 127    |     151.4 |     153.6 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.92  |   11.57  | 249.4   |  259.3  |       0.04002 | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  24.82  |  -20.11  |  81.43  |   69.28 |      -0.1492  | hit       |  76    |  69    |     168   |     154.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  10.62  |    1.6   | 130.5   |  133.4  |       0.02203 | hit       | 129    | 133    |     161   |     157.2 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.7   |    7.245 | 152.8   |  150    |      -0.01828 | hit       | 150    | 150    |     162.9 |     156.6 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  18.38  |  -13.55  | 105.5   |   87.74 |      -0.1684  | hit       | 101    |  87.5  |     132.1 |     126.1 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  18.68  |   10.34  | 191.6   |  214    |       0.1168  | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  30.85  |  -21.7   | 165.8   |  116.1  |      -0.3002  | hit       | 165    | 115    |     124.8 |     126.8 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.424 |   -1.111 | 307.7   |  295.2  |      -0.0405  | hit       | 295    | 295    |     133.5 |     129.6 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   4.254 |   -2.506 | 161.3   |  159    |      -0.01471 | hit       | 148    | 142    |     143.7 |     154.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  11.1   |    3.773 | 328.1   |  312.4  |      -0.04802 | hit       | 314    | 312    |     155.7 |     154.4 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   4.789 |   -2.091 | 138     |  138.7  |       0.0047  | hit       | 124    | 126    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.93  |    9.371 | 260.3   |  265.7  |       0.02083 | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  22.39  |  -13.29  | 116.4   |   95.87 |      -0.1766  | hit       | 106    |  95    |     172   |     155.9 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.2   |   -4.27  | 222.1   |  203.5  |      -0.084   | hit       | 217    | 203    |     160.5 |     156.2 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.58  |    1.187 | 259.5   |  252.1  |      -0.02879 | hit       | 259    | 250    |     157.3 |     157.6 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  29.02  |  -20.12  | 179.9   |  131    |      -0.2718  | hit       | 156    | 131    |     165.8 |     155.9 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.3   |    0.625 | 346.1   |  316.2  |      -0.0865  | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  16.24  |    8.262 | 407.7   |  391.6  |      -0.03944 | hit       | 401    | nan    |     154.9 |     nan   |
