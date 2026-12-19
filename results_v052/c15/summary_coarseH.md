# Development baseline: variant `c15`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15   |         3 |           0.0376 |        0.0778 |     7 |     33.6   |       0.145  |       29.8   |        0 |       0 |   0.751 |   0.251 | 0.501 |
|      1 | UF        |        10 |        20 |       11.9 |         4 |           0.0976 |        0.163  |     2 |      0.625 |       0.0258 |        6.89  |        0 |       4 |   0.596 |   0.651 | 0.623 |
|      2 | Darr      |         2 |         4 |       10.3 |         2 |           0.0312 |        0.0361 |     3 |      0.333 |       0.0184 |        0.769 |        0 |       0 |   0.513 |   0.208 | 0.36  |
|      2 | F2        |         1 |         1 |       14.2 |         1 |           0.016  |        0.016  |     1 |      0.5   |       0.0365 |        8.85  |        0 |       0 |   0.712 |   0.106 | 0.409 |
|      2 | KAIST     |         6 |        14 |       14.2 |         6 |           0.0601 |        0.0874 |    12 |     17.8   |       0.0702 |       13.9   |        0 |       0 |   0.711 |   0.401 | 0.556 |
|      1 | TIER 1    |        13 |        27 |       13.5 |       nan |           0.0676 |        0.12   |   nan |     17.1   |       0.0852 |       18.3   |        0 |       4 |   0.674 |   0.451 | 0.562 |
|      2 | TIER 2    |         9 |        19 |       12.9 |       nan |           0.0358 |        0.0465 |   nan |      6.21  |       0.0417 |        7.82  |        0 |       0 |   0.645 |   0.238 | 0.442 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.613 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.213 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.842 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.845 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.615 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.548 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.394 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.768 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.92  |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.992 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.495 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.715 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.76  |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.96  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.2   |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.634 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.33  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.05  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.22  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.51  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.99  |   387.5 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   4.155 |  -1.134  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  10.19  |  -6.594  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.154 |  -1.107  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.59  |  -0.4107 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  14.04  | -13.25   | nan     |   27.89 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  17.28  | -13.2    | nan     |   28.78 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   3.466 |  -2.863  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   5.391 |  -2.838  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  39.82  | -37.94   | nan     |   24.7  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  37.5   | -34.64   | nan     |   26.17 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.81  |   3.264  | nan     |   30.23 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   4.812 |  -1.094  | nan     |   31.37 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   7.912 |  -7.046  |  21.82  |   18.98 |     -0.1301   | hit       |  18.5  |  18.75 |     136.8 |     129.3 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  11.02  |  -7.145  |  24.19  |   20.43 |     -0.1553   | hit       |  21.25 |  20.25 |     132.3 |     126.1 |
|      1 | UF        | c8         | up        | 0.149 | True    |   6.688 |  -0.6185 |  18.94  |   18.82 |     -0.006024 | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   7.938 |  -5.261  |  20.81  |   19.46 |     -0.0649   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   9.579 |   0.8702 |  16.78  |   17.49 |      0.0426   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   5.573 |   0.3557 |  17.77  |   18.56 |      0.04478  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  24.99  |  20.2    |   8.405 |   14.61 |      0.7378   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  10.6   |   3.298  |  12.98  |   14.54 |      0.1201   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  14.24  | -12.12   |  13.71  |   13.93 |      0.01597  | hit       |  13.25 |  13.75 |     137.9 |     129.1 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  12.59  | -11.28   |  17.11  |   16.09 |     -0.06006  | hit       |  16.9  |  15.9  |     131.3 |     130.1 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.047 |  -6.832  |  18.1   |   18.22 |      0.006691 | hit       |  17.65 |  17.65 |     129.1 |     128.3 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.6   |  -6.97   |  15.47  |   15.81 |      0.02184  | hit       |  15.15 |  15.15 |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.811 |  -3.045  |  16.78  |   17.71 |      0.05566  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  20.52  | -14.82   | 131.4   |  104.9  |     -0.202    | hit       | 129    | 104    |     127.4 |     127.3 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   8.289 |   0.5181 | 218.9   |  228.3  |      0.04338  | hit       | 217    | 127    |     133.4 |     233.3 |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  17.95  |   9.908  | 125     |  146.5  |      0.172    | hit       | 117    | 146    |     151.4 |     153.5 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  15.49  |   7.535  | 249.4   |  261.4  |      0.04838  | hit       | 234    | 145    |     153.8 |     237.7 |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  19.62  | -15.89   |  81.43  |   77.27 |     -0.05109  | hit       |  76    |  77    |     168   |     155.5 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  12.88  |  -2.1    | 130.5   |  129.6  |     -0.00695  | hit       | 129    | 129    |     161   |     156.9 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  10.39  |   3.356  | 152.8   |  149.6  |     -0.02114  | hit       | 150    | 149    |     162.9 |     157.3 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  12.64  |  -9.484  | 105.5   |   97.74 |     -0.07363  | hit       | 101    |  97.5  |     132.1 |     126.1 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  16.01  |   4.053  | 191.6   |  220    |      0.1482   | hit       | 189.5  | 114.5  |     117.9 |     220.9 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  27.6   | -19.54   | 165.8   |  126.1  |     -0.2399   | hit       | 165    | 125    |     124.8 |     128.1 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   8.185 |  -3.685  | 307.7   |  292.6  |     -0.04886  | hit       | 295    | 292    |     133.5 |     129.6 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  10.28  |   2.96   | 161.3   |  167.4  |      0.03773  | hit       | 148    | 164    |     143.7 |     154.3 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   6.518 |   2.414  | 328.1   |  317.3  |     -0.03302  | hit       | 314    | 317    |     155.7 |     154.4 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  11.6   |   3.1    | 138     |  150.8  |      0.0926   | hit       | 124    | 144    |     145.5 |     153.9 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.57  |   6.175  | 260.3   |  271.3  |      0.04247  | hit       | nan    | 144    |     nan   |     238.7 |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  17.83  | -10.61   | 116.4   |  106.9  |     -0.08146  | hit       | 106    | 106    |     172   |     156   |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.164 |  -4.662  | 222.1   |  212    |     -0.04569  | hit       | 217    | 211    |     160.5 |     157.1 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  12.6   |  -1.659  | 259.5   |  247.2  |     -0.04749  | hit       | 259    | 245    |     157.3 |     157.6 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  24.45  | -17.29   | 179.9   |  145    |     -0.1938   | hit       | 156    | 143    |     165.8 |     156.9 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.89  |  -0.8587 | 346.1   |  312.2  |     -0.09791  | hit       | 332    | 312    |     156.9 |     157.9 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.71  |   7.673  | 407.7   |  391.1  |     -0.04066  | hit       | 401    | nan    |     154.9 |     nan   |
