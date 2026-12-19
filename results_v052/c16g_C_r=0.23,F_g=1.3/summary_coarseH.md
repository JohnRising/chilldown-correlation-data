# Development baseline: variant `c16g:C_r=0.23,F_g=1.3`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.4 |         3 |           0.0318 |        0.0814 |     5 |      10.6  |       0.0508 |        5.13  |        0 |       0 |   0.771 |   0.212 | 0.492 |
|      1 | UF        |        10 |        20 |       12.5 |         4 |           0.144  |        0.236  |     2 |       2.25 |       0.093  |        6.47  |        0 |       0 |   0.624 |   0.963 | 0.793 |
|      2 | Darr      |         2 |         4 |       10.3 |         2 |           0.0323 |        0.0374 |     2 |       0.5  |       0.0276 |        0.734 |        0 |       0 |   0.516 |   0.215 | 0.366 |
|      2 | F2        |         1 |         1 |       13.7 |         1 |           0.152  |        0.152  |     0 |     nan    |     nan      |      nan     |        0 |       0 |   0.684 |   1.01  | 0.849 |
|      2 | KAIST     |         6 |        14 |       15   |         6 |           0.0486 |        0.099  |    10 |      13.6  |       0.0465 |        6.38  |        0 |       0 |   0.751 |   0.324 | 0.538 |
|      1 | TIER 1    |        13 |        27 |       14   |       nan |           0.0881 |        0.159  |   nan |       6.42 |       0.0719 |        5.8   |        0 |       0 |   0.698 |   0.587 | 0.642 |
|      2 | TIER 2    |         9 |        19 |       13   |       nan |           0.0776 |        0.0961 |   nan |       7.03 |       0.0371 |        3.56  |        0 |       0 |   0.65  |   0.518 | 0.584 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.585 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.202 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.901 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.82  |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.734 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.668 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.386 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.806 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.958 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.981 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.528 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.671 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.666 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.95  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.25  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.511 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.26  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    12.91  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    12.92  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.5   |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.87  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.27  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.714 |   3.092  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   6.017 |  -2.469  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   6.827 |   4.233  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   5.293 |   5.044  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |   8.701 |  -4.114  | nan     |   31.17 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |   6.128 |  -5.142  | nan     |   32.25 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   3.358 |   2.365  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   3.287 |   2.551  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  31.68  | -30.81   | nan     |   27.75 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  30.35  | -28.14   | nan     |   29.32 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  16.63  |  11.5    | nan     |   34.24 |   nan         | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   8.072 |   6.2    | nan     |   35.43 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   8.902 |   1.651  |  21.82  |   21.83 |     0.0005223 | hit       |  18.5  |  21.5  |     136.8 |     129.4 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   6.376 |   2.606  |  24.19  |   23.52 |    -0.0275    | hit       |  21.25 |  22.75 |     132.3 |     126.8 |
|      1 | UF        | c8         | up        | 0.149 | True    |  15.43  |   9.018  |  18.94  |   21.29 |     0.1243    | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   8.8   |   4.867  |  20.81  |   22.02 |     0.05816   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  17.84  |  10.79   |  16.78  |   19.96 |     0.1897    | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |  16.11  |  11.02   |  17.77  |   21.08 |     0.1868    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  31.17  |  26.4    |   8.405 |   16.94 |     1.015     | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  14.92  |   9.339  |  12.98  |   16.85 |     0.2986    | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.68  |  -4.583  |  13.71  |   15.8  |     0.1521    | hit       |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr      | t31        | up        | 0.149 | True    |  12.41  | -11.13   |  17.11  |   16.13 |    -0.05739   | hit       |  16.9  |  15.9  |     131.3 |     130.4 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.213 |  -6.923  |  18.1   |   18.23 |     0.007263  | hit       |  17.65 |  17.65 |     129.1 |     128.5 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.698 |  -6.594  |  15.47  |   15.9  |     0.02771   | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.955 |  -2.921  |  16.78  |   17.74 |     0.05727   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  24.16  | -17.44   | 131.4   |   96.29 |    -0.2674    | hit       | 129    |  96    |     127.4 |     127.1 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  11.11  |   5.479  | 218.9   |  228.1  |     0.04231   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |   9.045 |   3.852  | 125     |  131.7  |     0.0538    | hit       | 117    | 128    |     151.4 |     154.1 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.39  |  11.09   | 249.4   |  258.9  |     0.03805   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  24.39  | -19.79   |  81.43  |   69.83 |    -0.1426    | hit       |  76    |  69    |     168   |     154.5 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  10.89  |   0.6603 | 130.5   |  131.9  |     0.01104   | hit       | 129    | 131    |     161   |     157   |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.01  |   7.381  | 152.8   |  150.5  |    -0.01499   | hit       | 150    | 150    |     162.9 |     157.7 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  17.96  | -13.24   | 105.5   |   88.48 |    -0.1614    | hit       | 101    |  88.5  |     132.1 |     126   |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  18.64  |  10.17   | 191.6   |  213.5  |     0.1142    | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  30.68  | -21.58   | 165.8   |  116.5  |    -0.2975    | hit       | 165    | 115    |     124.8 |     126.8 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.702 |  -1.29   | 307.7   |  294.7  |    -0.04228   | hit       | 295    | 294    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   4.081 |  -2.334  | 161.3   |  159.6  |    -0.01085   | hit       | 148    | 143    |     143.7 |     154.1 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  10.92  |   3.838  | 328.1   |  313    |    -0.04606   | hit       | 314    | 310    |     155.7 |     154.5 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   5.092 |  -1.878  | 138     |  139.2  |     0.008339  | hit       | 124    | 127    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.61  |   9.084  | 260.3   |  265.5  |     0.01997   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  22.37  | -13.28   | 116.4   |   96.06 |    -0.1749    | hit       | 106    |  95    |     172   |     155.2 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.2   |  -4.333  | 222.1   |  203.5  |    -0.08394   | hit       | 217    | 203    |     160.5 |     156.2 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.58  |   1.139  | 259.5   |  252    |    -0.02904   | hit       | 259    | 250    |     157.3 |     157.5 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  28.87  | -20.03   | 179.9   |  131.4  |    -0.2697    | hit       | 156    | 130    |     165.8 |     155.5 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.37  |   0.5313 | 346.1   |  315.9  |    -0.08715   | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  16.28  |   8.186  | 407.7   |  391.4  |    -0.04004   | hit       | 401    | nan    |     154.9 |     nan   |
