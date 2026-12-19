# Development baseline: variant `c16n3:C_r=0.25,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.1 |         3 |           0.0392 |        0.0764 |     6 |     24.7   |       0.112  |       20.7   |        0 |       0 |   0.757 |   0.261 | 0.509 |
|      1 | UF        |        10 |        20 |       11.2 |         4 |           0.103  |        0.18   |     2 |      0.625 |       0.0258 |        7.11  |        0 |       1 |   0.558 |   0.688 | 0.623 |
|      2 | Darr      |         2 |         4 |       10.2 |         2 |           0.0573 |        0.0498 |     1 |      0.75  |       0.0414 |        0.798 |        0 |       0 |   0.511 |   0.382 | 0.447 |
|      2 | F2        |         1 |         1 |       13.4 |         1 |           0.0595 |        0.0595 |     1 |      1     |       0.0729 |        8.42  |        0 |       0 |   0.669 |   0.397 | 0.533 |
|      2 | KAIST     |         6 |        14 |       14   |         6 |           0.0536 |        0.0796 |    12 |     18     |       0.0701 |       13.5   |        0 |       0 |   0.701 |   0.357 | 0.529 |
|      1 | TIER 1    |        13 |        27 |       13.2 |       nan |           0.0712 |        0.128  |   nan |     12.6   |       0.0688 |       13.9   |        0 |       1 |   0.658 |   0.474 | 0.566 |
|      2 | TIER 2    |         9 |        19 |       12.5 |       nan |           0.0568 |        0.063  |   nan |      6.57  |       0.0615 |        7.57  |        0 |       0 |   0.627 |   0.379 | 0.503 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     3.915 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.466 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.191 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.029 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     5.06  |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     6.056 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.68  |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     3.993 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.168 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.18  |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.581 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.733 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.68  |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    12.68  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    12.49  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.038 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    12.11  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.06  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    14.64  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    12.86  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    13.01  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    16.46  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.321 |   0.2564 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   8.691 |  -5.151  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.78  |   0.6888 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.147 |   1.423  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  10.37  |  -9.678  | nan     |   28.88 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  11.35  |  -9.677  | nan     |   29.86 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   2.043 |  -1.14   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   3.873 |  -1.067  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  36.25  | -35.02   | nan     |   25.61 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  35.14  | -32.48   | nan     |   27.12 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.73  |   6.597  | nan     |   31.41 |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   5.333 |   1.44   | nan     |   32.56 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.854 |  -4.417  |  21.82  |   19.83 |     -0.09114  | hit       |  18.5  |  19.5  |     136.8 |     129.8 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   7.112 |  -4.194  |  24.19  |   21.34 |     -0.1176   | hit       |  21.25 |  21    |     132.3 |     125.1 |
|      1 | UF        | c8         | up        | 0.149 | True    |   9.034 |   2.328  |  18.94  |   19.57 |      0.03362  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.094 |  -2.027  |  20.81  |   20.3  |     -0.02452  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  12.03  |   3.921  |  16.78  |   18.26 |      0.08819  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   9.128 |   3.724  |  17.77  |   19.37 |      0.0904   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  27.04  |  22.28   |   8.405 |   15.32 |      0.8221   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  12.04  |   5.496  |  12.98  |   15.26 |      0.1755   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.38  |  -9.517  |  13.71  |   14.53 |      0.05953  | hit       |  13.25 |  14.25 |     137.9 |     129.5 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  10.88  |  -9.877  |  17.11  |   16.4  |     -0.04184  | hit       |  16.9  |  16.15 |     131.3 |     130.5 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.318 |  -4.673  |  18.1   |   18.7  |      0.03365  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.783 |  -5.408  |  15.47  |   16.13 |      0.04292  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  10.92  |  -0.787  |  16.78  |   18.14 |      0.08093  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  18.88  | -13.55   | 131.4   |  108.4  |     -0.1754   | hit       | 129    | 108    |     127.4 |     127.3 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   8.393 |  -1.107  | 218.9   |  227.1  |      0.0378   | hit       | 217    | 131    |     133.4 |     231   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  20.35  |  11.88   | 125     |  151.9  |      0.2148   | hit       | 117    | 151    |     151.4 |     153.9 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  15.72  |   5.46   | 249.4   |  265.1  |      0.06295  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  18.37  | -14.1    |  81.43  |   80.16 |     -0.0157   | hit       |  76    |  80    |     168   |     155.2 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  13.15  |  -2.013  | 130.5   |  132    |      0.01151  | hit       | 129    | 132    |     161   |     156.4 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.12  |   1.702  | 152.8   |  150.2  |     -0.01685  | hit       | 150    | 150    |     162.9 |     156.4 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  10.51  |  -8.096  | 105.5   |  101    |     -0.04313  | hit       | 101    | 101    |     132.1 |     126.8 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  16.44  |   4.227  | 191.6   |  223.4  |      0.1659   | hit       | 189.5  | 119    |     117.9 |     216.6 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  25.95  | -18.32   | 165.8   |  130.1  |     -0.2155   | hit       | 165    | 129    |     124.8 |     128.2 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.26  |  -3.896  | 307.7   |  295.2  |     -0.04059  | hit       | 295    | 295    |     133.5 |     129.4 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  13.03  |   4.655  | 161.3   |  172.6  |      0.07011  | hit       | 148    | 170    |     143.7 |     154.3 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  10.31  |   6.09   | 328.1   |  331    |      0.008959 | hit       | 314    | 331    |     155.7 |     154.1 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  14.36  |   4.918  | 138     |  152.6  |      0.1058   | hit       | 124    | 150    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  10.54  |   4.325  | 260.3   |  271.5  |      0.04314  | hit       | nan    | 149    |     nan   |     233.9 |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  16.67  |  -9.712  | 116.4   |  110.9  |     -0.04774  | hit       | 106    | 110    |     172   |     155.9 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  10.88  |  -6.114  | 222.1   |  209.7  |     -0.05625  | hit       | 217    | 208    |     160.5 |     157.4 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |   9.082 |  -0.9019 | 259.5   |  252.7  |     -0.0262   | hit       | 259    | 251    |     157.3 |     157.7 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  22.52  | -16.03   | 179.9   |  150.1  |     -0.1656   | hit       | 156    | 150    |     165.8 |     156.7 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  13.84  |  -0.9465 | 346.1   |  315.6  |     -0.08829  | hit       | 332    | 315    |     156.9 |     157.6 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  14.79  |   7.519  | 407.7   |  392.7  |     -0.03681  | hit       | 401    | nan    |     154.9 |     nan   |
