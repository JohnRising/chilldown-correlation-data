# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.5 |         3 |           0.0477 |        0.0823 |     5 |     10.8   |       0.0496 |         5.01 |        0 |       0 |   0.777 |   0.318 | 0.547 |
|      1 | UF        |        10 |        20 |       15.2 |         4 |           0.102  |        0.163  |     4 |      1.44  |       0.066  |         8.71 |        0 |       6 |   0.759 |   0.682 | 0.721 |
|      2 | Darr      |         2 |         4 |       11.9 |         2 |           0.0225 |        0.0401 |     3 |      0.833 |       0.0464 |         1.48 |        0 |       0 |   0.594 |   0.15  | 0.372 |
|      2 | F2        |         1 |         1 |       17.8 |         1 |           0.0597 |        0.0597 |     1 |      0.5   |       0.0365 |         8.69 |        0 |       0 |   0.888 |   0.398 | 0.643 |
|      2 | KAIST     |         6 |        14 |       13.9 |         6 |           0.0489 |        0.0911 |    12 |     17.7   |       0.0716 |        14.7  |        0 |       0 |   0.696 |   0.326 | 0.511 |
|      1 | TIER 1    |        13 |        27 |       15.4 |       nan |           0.075  |        0.123  |   nan |      6.12  |       0.0578 |         6.86 |        0 |       6 |   0.768 |   0.5   | 0.634 |
|      2 | TIER 2    |         9 |        19 |       14.5 |       nan |           0.0437 |        0.0636 |   nan |      6.33  |       0.0515 |         8.29 |        0 |       0 |   0.726 |   0.291 | 0.509 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     3.958 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.522 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.254 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.071 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     4.937 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     5.805 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.69  |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     4.033 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.195 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.233 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.635 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.706 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.734 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    13.25  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    12.89  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.387 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    12.08  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.69  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    14.85  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    13.31  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    13.34  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    17.03  |   590.2 |           0 |                 0 |         |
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

|   tier | dataset   | case       | station   |     z | local   |   rms_K |    bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|------:|:--------|--------:|----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c1         | up        | 0.149 | True    |   6.637 |  -3.854   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  13.26  |  -9.396   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   4.78  |  -4.494   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   6.52  |  -4       | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  22.54  | -19.64    | nan     |   26.15 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  26.39  | -19.8     | nan     |   26.99 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   6.946 |  -6.202   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   8.889 |  -6.293   | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  48.57  | -44.7     | nan     |   23.04 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  44.7   | -40.47    | nan     |   24.4  |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.17  |  -3.508   | nan     |   28.2  |   nan         | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |  10.71  |  -7.794   | nan     |   29.18 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  14.18  | -11.67    |  21.82  |   17.46 |    -0.1995    | hit       |  18.5  |  17.25 |     136.8 |     129.5 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  17.26  | -12.28    |  24.19  |   18.81 |    -0.2222    | hit       |  21.25 |  18.5  |     132.3 |     123.1 |
|      1 | UF        | c8         | up        | 0.149 | True    |   7.014 |  -5.921   |  18.94  |   17.45 |    -0.0785    | hit       |  17.25 |  17.25 |     126.2 |     129.9 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  13.97  | -10.62    |  20.81  |   18.18 |    -0.1263    | hit       | nan    |  17.75 |     nan   |     130.3 |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.066 |  -4.454   |  16.78  |   16.17 |    -0.03642   | hit       |  14.25 |  16    |     142.4 |     127.7 |
|      1 | UF        | c9         | dn        | 0.401 | True    |   6.238 |  -5.481   |  17.77  |   17.14 |    -0.03495   | hit       | nan    |  16.5  |     nan   |     126.7 |
|      1 | UF        | c10        | up        | 0.149 | True    |  20.26  |  14.29    |   8.405 |   13.32 |     0.5841    | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   6.519 |  -2.444   |  12.98  |   13.27 |     0.02213   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  17.76  | -16.12    |  13.71  |   12.9  |    -0.05969   | hit       |  13.25 |  12.75 |     137.9 |     129.2 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  15.96  | -14.07    |  17.11  |   15.47 |    -0.09618   | hit       |  16.9  |  15.15 |     131.3 |     129   |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  11.55  | -10.79    |  18.1   |   17.34 |    -0.04188   | hit       |  17.65 |  17.15 |     129.1 |     129.5 |
|      2 | Darr      | t40        | up        | 0.149 | True    |  11     | -10.06    |  15.47  |   15.17 |    -0.01911   | hit       |  15.15 |  14.9  |     130.3 |     128.5 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.009 |  -7.345   |  16.78  |   16.83 |     0.003139  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  22     | -15.8     | 131.4   |  100.8  |    -0.2328    | hit       | 129    | 100    |     127.4 |     126.9 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.3   |   4.428   | 218.9   |  229.2  |     0.04716   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  13.22  |   6.468   | 125     |  137.5  |     0.09996   | hit       | 117    | 136    |     151.4 |     153.1 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  18.37  |  11.32    | 249.4   |  266.3  |     0.06773   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  21.8   | -17.77    |  81.43  |   73.28 |    -0.1002    | hit       |  76    |  73    |     168   |     154.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  11.8   |  -0.9181  | 130.5   |  130.5  |     0.0004198 | hit       | 129    | 130    |     161   |     157.2 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.3   |   4.915   | 152.8   |  148.5  |    -0.02813   | hit       | 150    | 148    |     162.9 |     157.2 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  15.35  | -11.3     | 105.5   |   92.81 |    -0.1204    | hit       | 101    |  92.5  |     132.1 |     126.3 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  14.19  |   5.343   | 191.6   |  212.6  |     0.1096    | hit       | 189.5  | 107    |     117.9 |     231.6 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  28.67  | -20.16    | 165.8   |  121.8  |    -0.2656    | hit       | 165    | 121    |     124.8 |     127.5 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.592 |  -2.144   | 307.7   |  295    |    -0.04108   | hit       | 295    | 294    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   5.07  |   0.07765 | 161.3   |  166.7  |     0.03349   | hit       | 148    | 152    |     143.7 |     154.1 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.912 |   3.859   | 328.1   |  317.2  |    -0.03311   | hit       | 314    | 317    |     155.7 |     153.8 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   7.85  |   0.3416  | 138     |  145.5  |     0.05398   | hit       | 124    | 135    |     145.5 |     154.4 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  13.88  |   9.324   | 260.3   |  272.5  |     0.04702   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  19.78  | -11.81    | 116.4   |  101.4  |    -0.1287    | hit       | 106    | 101    |     172   |     156.2 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   8.926 |  -4.123   | 222.1   |  208    |    -0.06372   | hit       | 217    | 207    |     160.5 |     157.3 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.03  |   0.5095  | 259.5   |  253    |    -0.02535   | hit       | 259    | 251    |     157.3 |     157.4 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  26.35  | -18.47    | 179.9   |  138.4  |    -0.2309    | hit       | 156    | 137    |     165.8 |     156.6 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  13.7   |   0.1338  | 346.1   |  316.8  |    -0.08479   | hit       | 332    | 316    |     156.9 |     158   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.62  |   8.017   | 407.7   |  392.4  |    -0.03756   | hit       | 401    | nan    |     154.9 |     nan   |
