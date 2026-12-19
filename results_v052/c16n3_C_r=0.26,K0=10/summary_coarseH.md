# Development baseline: variant `c16n3:C_r=0.26,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       14.9 |         3 |           0.0381 |        0.077  |     7 |     33.3   |       0.143  |       30     |        0 |       0 |   0.744 |   0.254 | 0.499 |
|      1 | UF        |        10 |        20 |       11.9 |         4 |           0.0976 |        0.163  |     2 |      0.625 |       0.0258 |        6.87  |        0 |       4 |   0.595 |   0.65  | 0.623 |
|      2 | Darr      |         2 |         4 |       10.2 |         2 |           0.0313 |        0.0361 |     3 |      0.333 |       0.0184 |        0.755 |        0 |       0 |   0.512 |   0.208 | 0.36  |
|      2 | F2        |         1 |         1 |       14   |         1 |           0.0164 |        0.0164 |     1 |      0.5   |       0.0365 |        8.7   |        0 |       0 |   0.702 |   0.109 | 0.406 |
|      2 | KAIST     |         6 |        14 |       13.9 |         6 |           0.0572 |        0.0847 |    11 |     17     |       0.07   |       14.8   |        0 |       0 |   0.694 |   0.381 | 0.537 |
|      1 | TIER 1    |        13 |        27 |       13.4 |       nan |           0.0679 |        0.12   |   nan |     17     |       0.0844 |       18.4   |        0 |       4 |   0.67  |   0.452 | 0.561 |
|      2 | TIER 2    |         9 |        19 |       12.7 |       nan |           0.0349 |        0.0457 |   nan |      5.96  |       0.0416 |        8.1   |        0 |       0 |   0.636 |   0.233 | 0.434 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     3.89  |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.452 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.131 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.009 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     4.924 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     5.872 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.591 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     3.955 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.114 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.137 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.576 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.605 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.664 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    12.72  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    12.64  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.166 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    11.97  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.03  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    14.8   |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    12.97  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    12.93  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    16.66  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   4.155 |  -1.133  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  10.18  |  -6.575  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.135 |  -1.065  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.59  |  -0.3822 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  14     | -13.21   | nan     |   27.89 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  17.01  | -13.07   | nan     |   28.86 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   3.459 |  -2.855  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   5.39  |  -2.835  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  39.75  | -37.88   | nan     |   24.71 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  37.47  | -34.6    | nan     |   26.18 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.81  |   3.271  | nan     |   30.23 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   4.812 |  -1.083  | nan     |   31.37 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   7.9   |  -7.031  |  21.82  |   18.98 |     -0.13     | hit       |  18.5  |  18.75 |     136.8 |     129.3 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  11.01  |  -7.127  |  24.19  |   20.43 |     -0.1553   | hit       |  21.25 |  20.25 |     132.3 |     126.1 |
|      1 | UF        | c8         | up        | 0.149 | True    |   6.689 |  -0.6152 |  18.94  |   18.82 |     -0.005979 | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   7.899 |  -5.208  |  20.81  |   19.46 |     -0.06465  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   9.579 |   0.8714 |  16.78  |   17.49 |      0.0426   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   5.575 |   0.3978 |  17.77  |   18.56 |      0.04494  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  24.99  |  20.2    |   8.405 |   14.61 |      0.7378   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  10.63  |   3.447  |  12.98  |   14.55 |      0.1208   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  14.05  | -11.9    |  13.71  |   13.94 |      0.01636  | hit       |  13.25 |  13.75 |     137.9 |     129.2 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  12.59  | -11.28   |  17.11  |   16.09 |     -0.06005  | hit       |  16.9  |  15.9  |     131.3 |     130.1 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.023 |  -6.804  |  18.1   |   18.22 |      0.006777 | hit       |  17.65 |  17.65 |     129.1 |     128.3 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.599 |  -6.969  |  15.47  |   15.81 |      0.02185  | hit       |  15.15 |  15.15 |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.791 |  -3.001  |  16.78  |   17.72 |      0.05577  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  19.94  | -14.31   | 131.4   |  105.6  |     -0.1963   | hit       | 129    | 105    |     127.4 |     126.5 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   8.428 |   0.6421 | 218.9   |  228.9  |      0.04606  | hit       | 217    | 127    |     133.4 |     233   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  17.96  |   9.929  | 125     |  146.5  |      0.1721   | hit       | 117    | 146    |     151.4 |     153.6 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  15.69  |   7.512  | 249.4   |  262.1  |      0.05101  | hit       | 234    | 145    |     153.8 |     237   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  19.11  | -15.41   |  81.43  |   77.73 |     -0.04544  | hit       |  76    |  77    |     168   |     155.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  13.12  |  -2.501  | 130.5   |  129.1  |     -0.01046  | hit       | 129    | 129    |     161   |     155.8 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |   9.932 |   3.599  | 152.8   |  150.1  |     -0.01732  | hit       | 150    | 150    |     162.9 |     156.4 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  12.34  |  -9.283  | 105.5   |   98    |     -0.0712   | hit       | 101    |  98    |     132.1 |     126   |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  15.46  |   3.059  | 191.6   |  219.5  |      0.1451   | hit       | 189.5  | 115    |     117.9 |     220.2 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  26.94  | -19.01   | 165.8   |  127.1  |     -0.2336   | hit       | 165    | 126    |     124.8 |     128.2 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.56  |  -3.432  | 307.7   |  293.9  |     -0.04479  | hit       | 295    | 293    |     133.5 |     129.8 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  10.33  |   3.028  | 161.3   |  168    |      0.04116  | hit       | 148    | 164    |     143.7 |     153.6 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   6.366 |   2.552  | 328.1   |  318.3  |     -0.02986  | hit       | 314    | 318    |     155.7 |     154.5 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  11.61  |   3.12   | 138     |  150.8  |      0.09286  | hit       | 124    | 144    |     145.5 |     153.9 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.58  |   6.087  | 260.3   |  271.6  |      0.04334  | hit       | nan    | 144    |     nan   |     238.4 |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  17.51  | -10.42   | 116.4   |  107.5  |     -0.07703  | hit       | 106    | 107    |     172   |     156.2 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.206 |  -4.773  | 222.1   |  212.1  |     -0.04531  | hit       | 217    | 212    |     160.5 |     157.2 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  11.74  |  -1.38   | 259.5   |  248.8  |     -0.04123  | hit       | 259    | 248    |     157.3 |     157.2 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  23.88  | -16.9    | 179.9   |  146    |     -0.1883   | hit       | 156    | 144    |     165.8 |     156.9 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.28  |  -0.7004 | 346.1   |  313.8  |     -0.09329  | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.4   |   7.702  | 407.7   |  392    |     -0.03857  | hit       | 401    | nan    |     154.9 |     nan   |
