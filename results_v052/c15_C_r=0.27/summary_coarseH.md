# Development baseline: variant `c15:C_r=0.27`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.2 |         3 |           0.0369 |        0.079  |     5 |     10.8   |       0.0478 |        5.22  |        0 |       0 |   0.76  |   0.246 | 0.503 |
|      1 | UF        |        10 |        20 |       13.2 |         4 |           0.0926 |        0.154  |     4 |      1.31  |       0.0635 |        8.18  |        0 |       5 |   0.662 |   0.617 | 0.64  |
|      2 | Darr      |         2 |         4 |       10.8 |         2 |           0.0233 |        0.0316 |     3 |      0.583 |       0.0322 |        0.991 |        0 |       0 |   0.539 |   0.156 | 0.347 |
|      2 | F2        |         1 |         1 |       15.6 |         1 |           0.0243 |        0.0243 |     1 |      0     |       0      |        8.92  |        0 |       0 |   0.782 |   0.162 | 0.472 |
|      2 | KAIST     |         6 |        14 |       14.2 |         6 |           0.053  |        0.0906 |    11 |     17.9   |       0.0739 |       15.7   |        0 |       0 |   0.71  |   0.353 | 0.532 |
|      1 | TIER 1    |        13 |        27 |       14.2 |       nan |           0.0647 |        0.117  |   nan |      6.06  |       0.0557 |        6.7   |        0 |       5 |   0.711 |   0.431 | 0.571 |
|      2 | TIER 2    |         9 |        19 |       13.5 |       nan |           0.0335 |        0.0488 |   nan |      6.16  |       0.0354 |        8.53  |        0 |       0 |   0.677 |   0.223 | 0.45  |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.671 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.269 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.893 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.879 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.691 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.648 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.489 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.827 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.982 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     2.047 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.517 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.71  |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.776 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    11.25  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.43  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.614 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.23  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.02  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.32  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.73  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    11.02  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.67  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   5.302 |  -2.483  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  11.71  |  -7.986  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.615 |  -2.836  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   4.893 |  -2.235  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  18.37  | -16.52   | nan     |   26.99 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  22.31  | -16.63   | nan     |   27.85 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   5.182 |  -4.55   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   7.109 |  -4.58   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  44.49  | -41.46   | nan     |   23.84 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  40.28  | -37.06   | nan     |   25.27 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.08  |  -0.1202 | nan     |   29.25 |   nan         | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   6.04  |  -4.102  | nan     |   30.37 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  10.95  |  -9.473  |  21.82  |   18.2  |    -0.1658    | hit       |  18.5  |  18    |     136.8 |     129.2 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  14.58  |  -9.926  |  24.19  |   19.5  |    -0.1939    | hit       |  21.25 |  19.25 |     132.3 |     123.5 |
|      1 | UF        | c8         | up        | 0.149 | True    |   5.866 |  -3.333  |  18.94  |   18.14 |    -0.0421    | hit       |  17.25 |  17.75 |     126.2 |     129.4 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  11.32  |  -8.117  |  20.81  |   18.73 |    -0.09953   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.122 |  -1.845  |  16.78  |   16.83 |     0.003263  | hit       |  14.25 |  16.5  |     142.4 |     129.3 |
|      1 | UF        | c9         | dn        | 0.401 | True    |   3.71  |  -2.659  |  17.77  |   17.84 |     0.00405   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  22.55  |  17.29   |   8.405 |   13.92 |     0.6567    | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   8.269 |   0.3356 |  12.98  |   13.86 |     0.06751   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  15.64  | -14.31   |  13.71  |   13.38 |    -0.02426   | hit       |  13.25 |  13.25 |     137.9 |     129   |
|      2 | Darr      | t31        | up        | 0.149 | True    |  14.31  | -12.69   |  17.11  |   15.77 |    -0.07836   | hit       |  16.9  |  15.4  |     131.3 |     129.8 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.855 |  -8.893  |  18.1   |   17.75 |    -0.01915   | hit       |  17.65 |  17.4  |     129.1 |     128.7 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.956 |  -8.512  |  15.47  |   15.49 |     0.001519  | hit       |  15.15 |  15.15 |     130.3 |     129.2 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   8.971 |  -5.297  |  16.78  |   17.24 |     0.02752   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  21.73  | -15.73   | 131.4   |  102.2  |    -0.2226    | hit       | 129    | 102    |     127.4 |     126.7 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   9.655 |   3.26   | 218.9   |  231.1  |     0.05594   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  15.56  |   8.103  | 125     |  141.7  |     0.1337    | hit       | 117    | 141    |     151.4 |     153.9 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.6   |   9.121  | 249.4   |  262.8  |     0.05403   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  20.96  | -17.12   |  81.43  |   74.91 |    -0.08014   | hit       |  76    |  75    |     168   |     154.7 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  12.12  |  -1.402  | 130.5   |  129.7  |    -0.006164  | hit       | 129    | 129    |     161   |     156.1 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |   9.782 |   6.387  | 152.8   |  152.9  |     0.0005799 | hit       | 150    | 152    |     162.9 |     158.1 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  14.44  | -10.68   | 105.5   |   94.83 |    -0.1012    | hit       | 101    |  95    |     132.1 |     126.4 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  14.8   |   5.032  | 191.6   |  213.8  |     0.1153    | hit       | 189.5  | 110.5  |     117.9 |     229   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  28.44  | -20.1    | 165.8   |  123.4  |    -0.2562    | hit       | 165    | 122    |     124.8 |     127.5 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   9.639 |  -3.247  | 307.7   |  289.9  |    -0.05767   | hit       | 295    | 289    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   7.738 |   1.485  | 161.3   |  168.7  |     0.04559   | hit       | 148    | 158    |     143.7 |     153.8 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   7.586 |   3.623  | 328.1   |  318.7  |    -0.0286    | hit       | 314    | 318    |     155.7 |     154.3 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   8.831 |   1.426  | 138     |  149.1  |     0.08008   | hit       | 124    | 139    |     145.5 |     154   |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.8   |   6.943  | 260.3   |  270.1  |     0.03759   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  18.96  | -11.33   | 116.4   |  103.8  |    -0.1083    | hit       | 106    | 103    |     172   |     155.7 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   8.423 |  -3.818  | 222.1   |  211.7  |    -0.04704   | hit       | 217    | 211    |     160.5 |     157.4 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  11.61  |  -0.6564 | 259.5   |  250.1  |    -0.03632   | hit       | 259    | 249    |     157.3 |     157.6 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  25.83  | -18.17   | 179.9   |  140.9  |    -0.217     | hit       | 156    | 141    |     165.8 |     156.6 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.74  |  -0.5235 | 346.1   |  313.3  |    -0.09487   | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  16     |   7.711  | 407.7   |  390.5  |    -0.04234   | hit       | 401    | nan    |     154.9 |     nan   |
