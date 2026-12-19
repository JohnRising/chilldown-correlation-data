# Development baseline: variant `c16n3:C_r=0.30,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.6 |         3 |           0.0372 |        0.0898 |     5 |      11    |       0.0539 |        5.7   |        0 |       0 |   0.782 |   0.248 | 0.515 |
|      1 | UF        |        10 |        20 |       19.5 |         4 |           0.158  |        0.199  |     5 |       2.15 |       0.0918 |       10.4   |        0 |       6 |   0.977 |   1.05  | 1.01  |
|      2 | Darr      |         2 |         4 |       15.4 |         2 |           0.068  |        0.0815 |     3 |       1.5  |       0.084  |        0.777 |        0 |       0 |   0.771 |   0.453 | 0.612 |
|      2 | F2        |         1 |         1 |       22.4 |         1 |           0.125  |        0.125  |     1 |       1.5  |       0.109  |        8.03  |        0 |       0 |   1.12  |   0.835 | 0.977 |
|      2 | KAIST     |         6 |        14 |       14.9 |         6 |           0.049  |        0.0982 |    11 |      13.2  |       0.0441 |        5.95  |        0 |       0 |   0.743 |   0.327 | 0.535 |
|      1 | TIER 1    |        13 |        27 |       17.6 |       nan |           0.0975 |        0.144  |   nan |       6.58 |       0.0729 |        8.04  |        0 |       6 |   0.88  |   0.65  | 0.765 |
|      2 | TIER 2    |         9 |        19 |       17.6 |       nan |           0.0808 |        0.102  |   nan |       5.39 |       0.0791 |        4.92  |        0 |       0 |   0.878 |   0.538 | 0.708 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     4.039 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.574 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.328 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.12  |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     4.982 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     5.57  |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.684 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     4.115 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.263 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.227 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.717 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.725 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.742 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    13.55  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    13.31  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.305 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    12.39  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.88  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    15.43  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    13.61  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    13.54  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    17.54  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   9.478 |  -6.565  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  16.4   | -12.22   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   8.022 |  -7.925  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |  10.08  |  -7.507  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  30.03  | -25.65   | nan     |   24.36 |    nan        | false     | nan    |  24    |     nan   |     131.4 |
|      1 | UF        | c3         | dn        | 0.401 | True    |  33.49  | -25.86   | nan     |   25.38 |    nan        | false     | nan    |  24    |     nan   |     131.3 |
|      1 | UF        | c4         | up        | 0.149 | True    |  10.47  |  -9.44   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |  12.47  |  -9.648  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  55.63  | -50.66   | nan     |   21.57 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  52.96  | -46.94   | nan     |   22.87 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.41  |  -9.313  | nan     |   26.28 |    nan        | false     |  23.25 |  25.5  |     149.1 |     126.3 |
|      1 | UF        | c6         | dn        | 0.401 | True    |  18.81  | -13.96   | nan     |   27.18 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  19.3   | -15.57   |  21.82  |   16.22 |     -0.2563   | hit       |  18.5  |  16    |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  22.32  | -16.72   |  24.19  |   17.34 |     -0.2833   | hit       |  21.25 |  17    |     132.3 |     127.4 |
|      1 | UF        | c8         | up        | 0.149 | True    |  12.35  | -10.42   |  18.94  |   16.32 |     -0.138    | hit       |  17.25 |  16    |     126.2 |     129.5 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  19.11  | -15.46   |  20.81  |   16.9  |     -0.1878   | hit       | nan    |  16.5  |     nan   |     129.7 |
|      1 | UF        | c9         | up        | 0.149 | True    |  10.33  |  -9.119  |  16.78  |   14.97 |     -0.1077   | hit       |  14.25 |  14.75 |     142.4 |     128.6 |
|      1 | UF        | c9         | dn        | 0.401 | True    |  12.66  | -10.53   |  17.77  |   15.93 |     -0.1036   | hit       | nan    |  15.5  |     nan   |     121.6 |
|      1 | UF        | c10        | up        | 0.149 | True    |  16.25  |   9.02   |   8.405 |   12.25 |      0.4573   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   8.321 |  -7.61   |  12.98  |   12.21 |     -0.05895  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  22.38  | -19.73   |  13.71  |   12    |     -0.1253   | hit       |  13.25 |  11.75 |     137.9 |     129.9 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  19.17  | -16.76   |  17.11  |   14.86 |     -0.1317   | hit       |  16.9  |  14.65 |     131.3 |     130.2 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  15.97  | -14.57   |  18.1   |   16.49 |     -0.08862  | hit       |  17.65 |  16.15 |     129.1 |     128.1 |
|      2 | Darr      | t40        | up        | 0.149 | True    |  14.36  | -13.04   |  15.47  |   14.57 |     -0.05842  | hit       |  15.15 |  14.4  |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  12.21  | -11.43   |  16.78  |   15.99 |     -0.04735  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  23.92  | -17.17   | 131.4   |   96.37 |     -0.2668   | hit       | 129    |  96    |     127.4 |     125.5 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  12.1   |   6.307  | 218.9   |  229.8  |      0.05005  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |   8.639 |   3.666  | 125     |  134.3  |      0.07407  | hit       | 117    | 127    |     151.4 |     153.6 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  17.36  |  11.77   | 249.4   |  260.2  |      0.04361  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  24.5   | -19.85   |  81.43  |   69.51 |     -0.1464   | hit       |  76    |  69    |     168   |     153.2 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  10.44  |   2.16   | 130.5   |  134.4  |      0.02991  | hit       | 129    | 134    |     161   |     157.3 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.54  |   7.256  | 152.8   |  150    |     -0.01807  | hit       | 150    | 150    |     162.9 |     157   |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  17.95  | -13.21   | 105.5   |   88.19 |     -0.1642   | hit       | 101    |  88    |     132.1 |     125.9 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  19.22  |  10.53   | 191.6   |  214.9  |      0.1216   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  30.32  | -21.27   | 165.8   |  117    |     -0.2947   | hit       | 165    | 116    |     124.8 |     126.5 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.108 |  -1.054  | 307.7   |  295.7  |     -0.03897  | hit       | 295    | 295    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   4.236 |  -2.488  | 161.3   |  159    |     -0.01455  | hit       | 148    | 142    |     143.7 |     154.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  10.79  |   3.832  | 328.1   |  313.1  |     -0.0457   | hit       | 314    | 311    |     155.7 |     154.6 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   4.789 |  -2.08   | 138     |  138.7  |      0.004782 | hit       | 124    | 126    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  13.25  |   9.52   | 260.3   |  266.5  |      0.02379  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  22.01  | -13.07   | 116.4   |   96.36 |     -0.1723   | hit       | 106    |  96    |     172   |     154.5 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  10.68  |  -4.205  | 222.1   |  204.3  |     -0.08032  | hit       | 217    | 203    |     160.5 |     156.5 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.39  |   1.088  | 259.5   |  252.3  |     -0.02807  | hit       | 259    | 250    |     157.3 |     157.8 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  28.44  | -19.72   | 179.9   |  132.1  |     -0.266    | hit       | 156    | 132    |     165.8 |     156   |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  13.95  |   0.6713 | 346.1   |  317    |     -0.08413  | hit       | 332    | 317    |     156.9 |     158.2 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.81  |   8.399  | 407.7   |  393.1  |     -0.03581  | hit       | 401    | nan    |     154.9 |     nan   |
