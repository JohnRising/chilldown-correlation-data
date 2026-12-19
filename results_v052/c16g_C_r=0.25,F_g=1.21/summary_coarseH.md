# Development baseline: variant `c16g:C_r=0.25,F_g=1.21`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.8 |         3 |           0.0357 |        0.0897 |     5 |     11     |       0.054  |         5.73 |        0 |       0 |   0.788 |   0.238 | 0.513 |
|      1 | UF        |        10 |        20 |       11.2 |         4 |           0.103  |        0.18   |     2 |      0.625 |       0.0258 |         5.53 |        0 |       1 |   0.559 |   0.688 | 0.623 |
|      2 | Darr      |         2 |         4 |       11   |         2 |           0.0235 |        0.0323 |     3 |      0.583 |       0.0322 |         1.43 |        0 |       0 |   0.551 |   0.156 | 0.354 |
|      2 | F2        |         1 |         1 |       13.5 |         1 |           0.0534 |        0.0534 |     1 |      1     |       0.0729 |         8.74 |        0 |       0 |   0.676 |   0.356 | 0.516 |
|      2 | KAIST     |         6 |        14 |       15.2 |         6 |           0.0495 |        0.101  |     9 |     12.1   |       0.0442 |         6.2  |        0 |       0 |   0.76  |   0.33  | 0.545 |
|      1 | TIER 1    |        13 |        27 |       13.5 |       nan |           0.0694 |        0.135  |   nan |      5.81  |       0.0399 |         5.63 |        0 |       1 |   0.673 |   0.463 | 0.568 |
|      2 | TIER 2    |         9 |        19 |       13.3 |       nan |           0.0421 |        0.0623 |   nan |      4.55  |       0.0498 |         5.46 |        0 |       0 |   0.663 |   0.281 | 0.472 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.606 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.216 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.86  |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.834 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.721 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.645 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.402 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.748 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.942 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.982 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.534 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.535 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.609 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    11.03  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.2   |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.438 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.28  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.07  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.07  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.47  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.94  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.42  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.321 |   0.2554 | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   8.699 |  -5.165  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.776 |   0.6448 | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.129 |   1.391  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  10.4   |  -9.713  | nan     |   28.88 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  11.33  |  -9.654  | nan     |   29.86 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   2.048 |  -1.148  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   3.874 |  -1.07   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  36.3   | -35.07   | nan     |   25.6  |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  35.17  | -32.51   | nan     |   27.12 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.72  |   6.589  | nan     |   31.41 |   nan         | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   5.33  |   1.428  | nan     |   32.56 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.86  |  -4.432  |  21.82  |   19.83 |    -0.09119   | hit       |  18.5  |  19.5  |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   7.119 |  -4.213  |  24.19  |   21.34 |    -0.1177    | hit       |  21.25 |  21    |     132.3 |     128.3 |
|      1 | UF        | c8         | up        | 0.149 | True    |   9.034 |   2.327  |  18.94  |   19.57 |     0.03363   | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.136 |  -2.085  |  20.81  |   20.29 |    -0.02475   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  12.03  |   3.92   |  16.78  |   18.26 |     0.08818   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   9.118 |   3.683  |  17.77  |   19.37 |     0.09032   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  27.04  |  22.28   |   8.405 |   15.32 |     0.8221    | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  12     |   5.35   |  12.98  |   15.24 |     0.1746    | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.53  |  -9.965  |  13.71  |   14.45 |     0.05342   | hit       |  13.25 |  14.25 |     137.9 |     129.2 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  14.64  | -12.97   |  17.11  |   15.71 |    -0.08204   | hit       |  16.9  |  15.4  |     131.3 |     128.9 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  10.37  |  -9.502  |  18.1   |   17.65 |    -0.02475   | hit       |  17.65 |  17.4  |     129.1 |     129.8 |
|      2 | Darr      | t40        | up        | 0.149 | True    |  10.08  |  -8.678  |  15.47  |   15.47 |     0.0001885 | hit       |  15.15 |  15.15 |     130.3 |     129.1 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   8.982 |  -5.8    |  16.78  |   17.15 |     0.02218   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  24.58  | -17.74   | 131.4   |   95.37 |    -0.2744    | hit       | 129    |  95    |     127.4 |     125.5 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  11.94  |   6.269  | 218.9   |  228.8  |     0.04526   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |   8.178 |   3.374  | 125     |  133.6  |     0.06848   | hit       | 117    | 126    |     151.4 |     153.5 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  17.35  |  11.96   | 249.4   |  259.9  |     0.04213   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  24.94  | -20.2    |  81.43  |   69.1  |    -0.1515    | hit       |  76    |  69    |     168   |     153.8 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  10.5   |   2.054  | 130.5   |  133.9  |     0.0264    | hit       | 129    | 133    |     161   |     157   |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.79  |   7.235  | 152.8   |  149.8  |    -0.01963   | hit       | 150    | 149    |     162.9 |     156.4 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  18.49  | -13.63   | 105.5   |   87.53 |    -0.1705    | hit       | 101    |  87.5  |     132.1 |     125.2 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  18.73  |  10.38   | 191.6   |  214.2  |     0.1174    | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  31.04  | -21.83   | 165.8   |  115.5  |    -0.3034    | hit       | 165    | 114    |     124.8 |     126.8 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.964 |  -1.258  | 307.7   |  294.5  |    -0.04275   | hit       | 295    | 294    |     133.5 |     129.6 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   4.55  |  -2.791  | 161.3   |  158.3  |    -0.019     | hit       | 148    | 141    |     143.7 |     154.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  11.19  |   3.881  | 328.1   |  312.4  |    -0.048     | hit       | 314    | 312    |     155.7 |     154.6 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   4.486 |  -2.342  | 138     |  138    |    -0.0004268 | hit       | 124    | 125    |     145.5 |     154.4 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  13.17  |   9.608  | 260.3   |  265.6  |     0.02028   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  22.61  | -13.42   | 116.4   |   95.35 |    -0.181     | hit       | 106    |  95    |     172   |     154.4 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.32  |  -4.257  | 222.1   |  203.4  |    -0.0846    | hit       | 217    | 203    |     160.5 |     156.5 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.69  |   1.164  | 259.5   |  251.8  |    -0.02963   | hit       | 259    | 251    |     157.3 |     157.9 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  29.21  | -20.23   | 179.9   |  130.3  |    -0.2755    | hit       | 156    | nan    |     165.8 |     nan   |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.18  |   0.7654 | 346.1   |  316.6  |    -0.08526   | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  16.24  |   8.335  | 407.7   |  391.9  |    -0.03882   | hit       | 401    | nan    |     154.9 |     nan   |
