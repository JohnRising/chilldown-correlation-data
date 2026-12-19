# Development baseline: variant `c16g:C_r=0.24,F_g=1.21`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.6 |         3 |           0.0351 |        0.0822 |     5 |     10.4   |       0.0483 |        5.07  |        0 |       0 |   0.78  |   0.234 | 0.507 |
|      1 | UF        |        10 |        20 |       11.4 |         4 |           0.117  |        0.204  |     2 |      1.38  |       0.0568 |        7.49  |        0 |       0 |   0.569 |   0.779 | 0.674 |
|      2 | Darr      |         2 |         4 |       10.3 |         2 |           0.0266 |        0.0338 |     3 |      0.333 |       0.0184 |        0.772 |        0 |       0 |   0.516 |   0.177 | 0.347 |
|      2 | F2        |         1 |         1 |       13.3 |         1 |           0.102  |        0.102  |     0 |    nan     |     nan      |      nan     |        0 |       0 |   0.667 |   0.682 | 0.675 |
|      2 | KAIST     |         6 |        14 |       14.4 |         6 |           0.0453 |        0.0938 |    12 |     18.4   |       0.0746 |       15.2   |        0 |       0 |   0.72  |   0.302 | 0.511 |
|      1 | TIER 1    |        13 |        27 |       13.5 |       nan |           0.0759 |        0.143  |   nan |      5.89  |       0.0526 |        6.28  |        0 |       0 |   0.674 |   0.506 | 0.59  |
|      2 | TIER 2    |         9 |        19 |       12.7 |       nan |           0.0581 |        0.0767 |   nan |      9.35  |       0.0465 |        8.01  |        0 |       0 |   0.634 |   0.387 | 0.511 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.611 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.219 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.897 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.845 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.729 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.65  |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.534 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.759 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.958 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     2.005 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.531 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.613 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.655 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.93  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.25  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.659 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.27  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.04  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.07  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.56  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.93  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.3   |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.124 |   1.677  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   7.318 |  -3.81   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   5.13  |   2.42   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.825 |   3.193  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |   9.13  |  -6.352  | nan     |   29.97 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |   8.424 |  -7.259  | nan     |   30.97 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   1.952 |   0.5944 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   2.963 |   0.7268 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  33.98  | -32.94   | nan     |   26.65 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  32.79  | -30.35   | nan     |   28.2  |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  14.65  |   9.088  | nan     |   32.73 |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   6.271 |   3.775  | nan     |   33.86 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   7.128 |  -1.569  |  21.82  |   20.75 |     -0.04889  | hit       |  18.5  |  20.5  |     136.8 |     129.5 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   4.871 |  -1.075  |  24.19  |   22.25 |     -0.08021  | hit       |  21.25 |  22    |     132.3 |     124.6 |
|      1 | UF        | c8         | up        | 0.149 | True    |  12.14  |   5.517  |  18.94  |   20.39 |      0.07667  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.34  |   1.218  |  20.81  |   21.11 |      0.01446  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  14.79  |   7.207  |  16.78  |   19.08 |      0.1369   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |  12.47  |   7.145  |  17.77  |   20.17 |      0.1352   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  29.05  |  24.31   |   8.405 |   16.06 |      0.9105   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  13.33  |   7.309  |  12.98  |   15.98 |      0.2313   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.34  |  -7.357  |  13.71  |   15.12 |      0.1024   | hit       |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr      | t31        | up        | 0.149 | True    |  12.7   | -11.39   |  17.11  |   16.08 |     -0.06029  | hit       |  16.9  |  15.9  |     131.3 |     130   |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.223 |  -7.302  |  18.1   |   18.13 |      0.001944 | hit       |  17.65 |  17.65 |     129.1 |     129.9 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.646 |  -7.009  |  15.47  |   15.81 |      0.02188  | hit       |  15.15 |  15.15 |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.702 |  -3.396  |  16.78  |   17.64 |      0.05125  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  23.51  | -16.99   | 131.4   |   97.89 |     -0.2552   | hit       | 129    |  97    |     127.4 |     127.1 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.34  |   4.706  | 218.9   |  228.2  |      0.04248  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  10.93  |   5.022  | 125     |  134.1  |      0.07261  | hit       | 117    | 131    |     151.4 |     153.6 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.8   |  10.81   | 249.4   |  260.7  |      0.04563  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  23.31  | -18.95   |  81.43  |   71.32 |     -0.1243   | hit       |  76    |  71    |     168   |     154.8 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  12.96  |  -1.756  | 130.5   |  128.2  |     -0.01785  | hit       | 129    | 128    |     161   |     156.4 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.3   |   6.46   | 152.8   |  150.2  |     -0.01721  | hit       | 150    | 150    |     162.9 |     157.8 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  16.89  | -12.44   | 105.5   |   90.32 |     -0.144    | hit       | 101    |  90.5  |     132.1 |     125.4 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  15.76  |   7.495  | 191.6   |  211.2  |      0.1019   | hit       | 189.5  | 104.5  |     117.9 |     236   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  30.12  | -21.22   | 165.8   |  118.3  |     -0.2867   | hit       | 165    | 117    |     124.8 |     127.4 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   8.104 |  -2.162  | 307.7   |  292.2  |     -0.05018  | hit       | 295    | 292    |     133.5 |     129.5 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   3.354 |  -1.268  | 161.3   |  162.8  |      0.009304 | hit       | 148    | 147    |     143.7 |     153.8 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   9.724 |   4.166  | 328.1   |  316.3  |     -0.03587  | hit       | 314    | 314    |     155.7 |     153.6 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   6.794 |  -0.7554 | 138     |  142    |      0.02861  | hit       | 124    | 130    |     145.5 |     154.3 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  10.99  |   7.596  | 260.3   |  264.7  |      0.01688  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  21.34  | -12.7    | 116.4   |   98.3  |     -0.1557   | hit       | 106    |  98    |     172   |     155.8 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  10.24  |  -4.254  | 222.1   |  204.8  |     -0.0779   | hit       | 217    | 204    |     160.5 |     157.3 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.61  |   0.8652 | 259.5   |  251.9  |     -0.0296   | hit       | 259    | 251    |     157.3 |     157.9 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  28.1   | -19.58   | 179.9   |  133.8  |     -0.2562   | hit       | 156    | 133    |     165.8 |     156.4 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  13.74  |   0.5684 | 346.1   |  317.7  |     -0.08216  | hit       | 332    | 317    |     156.9 |     157.9 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.95  |   8.201  | 407.7   |  392.4  |     -0.03762  | hit       | 401    | nan    |     154.9 |     nan   |
