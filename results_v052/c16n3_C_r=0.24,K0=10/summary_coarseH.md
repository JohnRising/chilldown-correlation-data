# Development baseline: variant `c16n3:C_r=0.24,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.6 |         3 |           0.0486 |        0.0869 |     6 |       33.6 |       0.171  |        30    |        0 |       0 |   0.78  |   0.324 | 0.552 |
|      1 | UF        |        10 |        20 |       11.4 |         4 |           0.116  |        0.204  |     2 |        1.5 |       0.062  |         6.92 |        0 |       0 |   0.569 |   0.771 | 0.67  |
|      2 | Darr      |         2 |         4 |       10.6 |         2 |           0.0853 |        0.0646 |     1 |        0.5 |       0.0276 |         2.33 |        0 |       0 |   0.531 |   0.569 | 0.55  |
|      2 | F2        |         1 |         1 |       13.3 |         1 |           0.109  |        0.109  |     0 |      nan   |     nan      |       nan    |        0 |       0 |   0.664 |   0.729 | 0.697 |
|      2 | KAIST     |         6 |        14 |       13.8 |         6 |           0.0516 |        0.0764 |    10 |       13.7 |       0.0472 |         6.09 |        0 |       0 |   0.69  |   0.344 | 0.517 |
|      1 | TIER 1    |        13 |        27 |       13.5 |       nan |           0.0821 |        0.146  |   nan |       17.5 |       0.116  |        18.4  |        0 |       0 |   0.675 |   0.548 | 0.611 |
|      2 | TIER 2    |         9 |        19 |       12.6 |       nan |           0.0821 |        0.0835 |   nan |        7.1 |       0.0374 |         4.21 |        0 |       0 |   0.628 |   0.547 | 0.588 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     3.926 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.479 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.263 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.028 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     5.031 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     6.053 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.778 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     3.987 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.156 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.209 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.623 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.809 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.834 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    13.06  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    12.9   |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.412 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    12.05  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.16  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    14.91  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    12.99  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    13.12  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    16.78  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.124 |   1.678  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   7.314 |  -3.801  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   5.147 |   2.465  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.856 |   3.227  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |   9.108 |  -6.319  | nan     |   29.97 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |   8.41  |  -7.24   | nan     |   30.97 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   1.955 |   0.6033 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   2.964 |   0.731  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  33.93  | -32.89   | nan     |   26.65 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  32.76  | -30.31   | nan     |   28.2  |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  14.66  |   9.096  | nan     |   32.73 |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   6.279 |   3.789  | nan     |   33.86 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   7.127 |  -1.553  |  21.82  |   20.75 |     -0.04879  | hit       |  18.5  |  20.5  |     136.8 |     129.5 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   4.827 |  -0.9299 |  24.19  |   22.36 |     -0.07545  | hit       |  21.25 |  22.25 |     132.3 |     125.8 |
|      1 | UF        | c8         | up        | 0.149 | True    |  12.14  |   5.519  |  18.94  |   20.39 |      0.07667  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.356 |   1.28   |  20.81  |   21.11 |      0.01471  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  14.79  |   7.208  |  16.78  |   19.08 |      0.1369   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |  12.5   |   7.191  |  17.77  |   20.17 |      0.1353   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  29.05  |  24.31   |   8.405 |   16.06 |      0.9105   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  13.39  |   7.459  |  12.98  |   16.04 |      0.2355   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.28  |  -6.878  |  13.71  |   15.21 |      0.1093   | hit       |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr      | t31        | up        | 0.149 | True    |   9.357 |  -8.449  |  17.11  |   16.73 |     -0.0223   | hit       |  16.9  |  16.4  |     131.3 |     128.9 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  10.24  |  -2.498  |  18.1   |   19.19 |      0.06062  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |  10.44  |  -3.752  |  15.47  |   16.48 |      0.06557  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  12.46  |   1.587  |  16.78  |   18.63 |      0.11     | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  17.76  | -12.73   | 131.4   |  111.2  |     -0.1539   | hit       | 129    | 111    |     127.4 |     126.7 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.73  |  -1.172  | 218.9   |  238.6  |      0.09028  | hit       | 217    | 137    |     133.4 |     226.7 |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  22.72  |  13.96   | 125     |  157.6  |      0.261    | hit       | 117    | 157    |     151.4 |     153.7 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  14.32  |   3.171  | 249.4   |  260.7  |      0.04559  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  18     | -12.72   |  81.43  |   82.66 |      0.01499  | hit       |  76    |  82    |     168   |     155.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  15.12  |  -4.233  | 130.5   |  126.2  |     -0.03273  | hit       | 129    | 126    |     161   |     154.6 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  10.55  |   3.128  | 152.8   |  154.3  |      0.009994 | hit       | 150    |  95.5  |     162.9 |     227.5 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |   9.441 |  -7.017  | 105.5   |  104.1  |     -0.01349  | hit       | 101    | 104    |     132.1 |     126.4 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  16.04  |   3.329  | 191.6   |  223.7  |      0.1673   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  25.02  | -17.7    | 165.8   |  133.1  |     -0.1973   | hit       | 165    | 132    |     124.8 |     128.2 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.478 |  -4.433  | 307.7   |  296.2  |     -0.03737  | hit       | 295    | 296    |     133.5 |     129.4 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  15.87  |   6.603  | 161.3   |  178.9  |      0.1087   | hit       | 148    | 177    |     143.7 |     154   |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.573 |   3.807  | 328.1   |  330.2  |      0.006233 | hit       | 314    | 330    |     155.7 |     154.3 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  17.05  |   6.947  | 138     |  157.7  |      0.1423   | hit       | 124    | 156    |     145.5 |     153.7 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  10.73  |   2.34   | 260.3   |  273.8  |      0.05203  | hit       | nan    | 155    |     nan   |     219.9 |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  16.17  |  -8.995  | 116.4   |  114.5  |     -0.01688  | hit       | 106    | 114    |     172   |     156.3 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.4   |  -6.519  | 222.1   |  209.4  |     -0.05734  | hit       | 217    | 209    |     160.5 |     157.2 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |   7.06  |  -0.7314 | 259.5   |  256    |     -0.01376  | hit       | 259    | 254    |     157.3 |     157.4 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  21.05  | -15.04   | 179.9   |  154.9  |     -0.1393   | hit       | 156    | 154    |     165.8 |     157   |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  12.96  |  -0.8464 | 346.1   |  316.7  |     -0.08491  | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  14.31  |   7.705  | 407.7   |  394.2  |     -0.03315  | hit       | 401    | nan    |     154.9 |     nan   |
