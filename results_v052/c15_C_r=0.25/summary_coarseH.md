# Development baseline: variant `c15:C_r=0.25`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.3 |         3 |           0.0372 |        0.0774 |     6 |     24.7   |       0.112  |       20.9   |        0 |       0 |   0.763 |   0.248 | 0.506 |
|      1 | UF        |        10 |        20 |       11.2 |         4 |           0.103  |        0.18   |     2 |      0.625 |       0.0258 |        5.53  |        0 |       1 |   0.559 |   0.688 | 0.623 |
|      2 | Darr      |         2 |         4 |       10.2 |         2 |           0.0573 |        0.0498 |     1 |      0.75  |       0.0414 |        0.799 |        0 |       0 |   0.512 |   0.382 | 0.447 |
|      2 | F2        |         1 |         1 |       13.5 |         1 |           0.0552 |        0.0552 |     1 |      1     |       0.0729 |        8.57  |        0 |       0 |   0.674 |   0.368 | 0.521 |
|      2 | KAIST     |         6 |        14 |       14.2 |         6 |           0.0523 |        0.0811 |    11 |     18     |       0.0728 |       14.7   |        0 |       0 |   0.711 |   0.349 | 0.53  |
|      1 | TIER 1    |        13 |        27 |       13.2 |       nan |           0.0702 |        0.129  |   nan |     12.6   |       0.0687 |       13.2   |        0 |       1 |   0.661 |   0.468 | 0.564 |
|      2 | TIER 2    |         9 |        19 |       12.6 |       nan |           0.0549 |        0.0621 |   nan |      6.6   |       0.0624 |        8.01  |        0 |       0 |   0.632 |   0.366 | 0.499 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.66  |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.254 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.956 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.87  |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.806 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.784 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.522 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.835 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     3.04  |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     2.056 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.589 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.866 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.914 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    11.04  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.48  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.695 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.84  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.32  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.48  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.71  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    11.3   |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.54  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.321 |   0.2554 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   8.699 |  -5.165  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.776 |   0.6448 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.129 |   1.391  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  10.4   |  -9.713  | nan     |   28.88 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  11.33  |  -9.654  | nan     |   29.86 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   2.048 |  -1.148  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   3.874 |  -1.07   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  36.3   | -35.07   | nan     |   25.6  |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  35.17  | -32.51   | nan     |   27.12 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.72  |   6.589  | nan     |   31.41 |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   5.33  |   1.428  | nan     |   32.56 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.86  |  -4.432  |  21.82  |   19.83 |     -0.09119  | hit       |  18.5  |  19.5  |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   7.119 |  -4.213  |  24.19  |   21.34 |     -0.1177   | hit       |  21.25 |  21    |     132.3 |     128.3 |
|      1 | UF        | c8         | up        | 0.149 | True    |   9.034 |   2.327  |  18.94  |   19.57 |      0.03363  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.136 |  -2.085  |  20.81  |   20.29 |     -0.02475  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  12.03  |   3.92   |  16.78  |   18.26 |      0.08818  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   9.118 |   3.683  |  17.77  |   19.37 |      0.09032  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  27.04  |  22.28   |   8.405 |   15.32 |      0.8221   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  12     |   5.35   |  12.98  |   15.24 |      0.1746   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.48  |  -9.824  |  13.71  |   14.47 |      0.05525  | hit       |  13.25 |  14.25 |     137.9 |     129.3 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  10.88  |  -9.879  |  17.11  |   16.4  |     -0.04184  | hit       |  16.9  |  16.15 |     131.3 |     130.5 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.335 |  -4.702  |  18.1   |   18.7  |      0.03351  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.783 |  -5.409  |  15.47  |   16.13 |      0.04291  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  10.93  |  -0.8268 |  16.78  |   18.14 |      0.08109  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  19.46  | -14.05   | 131.4   |  107.6  |     -0.1813   | hit       | 129    | 107    |     127.4 |     126.3 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   8.316 |  -1.153  | 218.9   |  226.6  |      0.03543  | hit       | 217    | 131    |     133.4 |     231.9 |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  20.33  |  11.86   | 125     |  151.8  |      0.2147   | hit       | 117    | 151    |     151.4 |     153.8 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  15.6   |   5.477  | 249.4   |  264.4  |      0.06028  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  18.77  | -14.56   |  81.43  |   79.72 |     -0.02106  | hit       |  76    |  79    |     168   |     155.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  13.15  |  -1.781  | 130.5   |  132.2  |      0.01295  | hit       | 129    | 132    |     161   |     156   |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.21  |   1.856  | 152.8   |  150.3  |     -0.01603  | hit       | 150    | 150    |     162.9 |     157   |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  11.22  |  -8.565  | 105.5   |  100.3  |     -0.04929  | hit       | 101    | 100    |     132.1 |     126.3 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  16.37  |   4.407  | 191.6   |  223    |      0.1633   | hit       | 189.5  | 119    |     117.9 |     217   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  26.59  | -18.84   | 165.8   |  129.1  |     -0.2216   | hit       | 165    | 128    |     124.8 |     128.2 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.521 |  -4.069  | 307.7   |  294.8  |     -0.04171  | hit       | 295    | 294    |     133.5 |     129.6 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  13.02  |   4.629  | 161.3   |  172.6  |      0.0699   | hit       | 148    | 170    |     143.7 |     154.3 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  10.33  |   6.211  | 328.1   |  331    |      0.008865 | hit       | 314    | 328    |     155.7 |     154.1 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  14.35  |   4.897  | 138     |  152.6  |      0.1057   | hit       | 124    | 150    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  10.41  |   4.257  | 260.3   |  270.4  |      0.03874  | hit       | nan    | 149    |     nan   |     234.6 |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  17.06  |  -9.987  | 116.4   |  110.1  |     -0.0539   | hit       | 106    | 109    |     172   |     156.5 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.22  |  -6.25   | 222.1   |  208.6  |     -0.06078  | hit       | 217    | 207    |     160.5 |     157.1 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |   8.658 |  -0.6887 | 259.5   |  253.5  |     -0.02334  | hit       | 259    | 252    |     157.3 |     157.6 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  23.02  | -16.37   | 179.9   |  149.2  |     -0.1707   | hit       | 156    | 149    |     165.8 |     156.8 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.17  |  -0.9636 | 346.1   |  314.8  |     -0.09041  | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.06  |   7.532  | 407.7   |  392.3  |     -0.03777  | hit       | 401    | nan    |     154.9 |     nan   |
