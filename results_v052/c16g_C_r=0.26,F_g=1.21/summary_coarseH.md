# Development baseline: variant `c16g:C_r=0.26,F_g=1.21`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.7 |         3 |           0.0304 |        0.088  |     5 |     10.6   |       0.0526 |        5.49  |        0 |       0 |   0.787 |  0.203  | 0.495 |
|      1 | UF        |        10 |        20 |       11.9 |         4 |           0.0976 |        0.163  |     2 |      0.625 |       0.0258 |        6.89  |        0 |       4 |   0.596 |  0.651  | 0.623 |
|      2 | Darr      |         2 |         4 |       12.4 |         2 |           0.0286 |        0.0454 |     3 |      0.917 |       0.051  |        0.566 |        0 |       0 |   0.62  |  0.191  | 0.406 |
|      2 | F2        |         1 |         1 |       14.3 |         1 |           0.0103 |        0.0103 |     1 |      0.5   |       0.0365 |        9.04  |        0 |       0 |   0.714 |  0.0686 | 0.391 |
|      2 | KAIST     |         6 |        14 |       15.8 |         6 |           0.0495 |        0.111  |    11 |     15.9   |       0.0532 |        5.98  |        0 |       0 |   0.789 |  0.33   | 0.559 |
|      1 | TIER 1    |        13 |        27 |       13.8 |       nan |           0.064  |        0.125  |   nan |      5.61  |       0.0392 |        6.19  |        0 |       4 |   0.692 |  0.427  | 0.559 |
|      2 | TIER 2    |         9 |        19 |       14.2 |       nan |           0.0295 |        0.0556 |   nan |      5.78  |       0.0469 |        5.19  |        0 |       0 |   0.708 |  0.196  | 0.452 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.609 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.237 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.868 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.854 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.638 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.522 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.398 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.758 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.902 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.951 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.52  |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.507 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.494 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    11.01  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.21  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.53  |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.41  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.07  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13.18  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.36  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    11.02  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.44  |   590.2 |           0 |                 0 |         |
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
|      2 | F2        | F2         | exit      | 0.61  | True    |  14.27  | -12.34   |  13.71  |   13.86 |      0.01029  | hit       |  13.25 |  13.75 |     137.9 |     128.9 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  16.44  | -14.47   |  17.11  |   15.37 |     -0.1017   | hit       |  16.9  |  15.15 |     131.3 |     130.4 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  12.52  | -11.66   |  18.1   |   17.17 |     -0.05126  | hit       |  17.65 |  16.9  |     129.1 |     129.9 |
|      2 | Darr      | t40        | up        | 0.149 | True    |  11.31  | -10.38   |  15.47  |   15.12 |     -0.02276  | hit       |  15.15 |  14.9  |     130.3 |     130.3 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.357 |  -8.121  |  16.78  |   16.68 |     -0.005966 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  25.58  | -18.45   | 131.4   |   93.02 |     -0.2922   | hit       | 129    |  93    |     127.4 |     126.3 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  12.87  |   7.148  | 218.9   |  227.2  |      0.03826  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |   5.336 |   1.842  | 125     |  130.9  |      0.04725  | hit       | 117    | 122    |     151.4 |     153.4 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.82  |  12.09   | 249.4   |  256.8  |      0.02991  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  26.47  | -21.38   |  81.43  |   67.08 |     -0.1762   | hit       |  76    |  67    |     168   |     153.5 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |   9.385 |   2.323  | 130.5   |  131.6  |      0.008881 | hit       | 129    | 131    |     161   |     156.5 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  13.71  |   7.782  | 152.8   |  149.3  |     -0.02307  | hit       | 150    | 149    |     162.9 |     157.4 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  19.71  | -14.51   | 105.5   |   85.21 |     -0.1924   | hit       | 101    |  85    |     132.1 |     126   |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  19.57  |  11.25   | 191.6   |  214.5  |      0.1192   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  31.94  | -22.42   | 165.8   |  112.9  |     -0.319    | hit       | 165    | 112    |     124.8 |     126.4 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   6.71  |  -0.5804 | 307.7   |  294.7  |     -0.04215  | hit       | 295    | 294    |     133.5 |     129.8 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   6.157 |  -4.215  | 161.3   |  153.6  |     -0.04812  | hit       | 148    | 136    |     143.7 |     154.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  12.59  |   3.292  | 328.1   |  309    |     -0.05824  | hit       | 314    | 307    |     155.7 |     154.1 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   4.565 |  -3.505  | 138     |  133.9  |     -0.02996  | hit       | 124    | 120    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.72  |   9.388  | 260.3   |  262.2  |      0.007301 | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  23.95  | -14.19   | 116.4   |   92.41 |     -0.2063   | hit       | 106    |  92    |     172   |     154.6 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.17  |  -3.786  | 222.1   |  203.3  |     -0.08478  | hit       | 217    | 203    |     160.5 |     157.1 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  11.4   |   1.262  | 259.5   |  250.8  |     -0.03379  | hit       | 259    | 250    |     157.3 |     157.9 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  30.28  | -20.84   | 179.9   |  126.5  |     -0.2969   | hit       | 156    | 126    |     165.8 |     155.2 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  13.89  |   1.294  | 346.1   |  317.8  |     -0.08171  | hit       | 332    | 317    |     156.9 |     158.1 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  16.17  |   8.629  | 407.7   |  393    |     -0.03611  | hit       | 401    | nan    |     154.9 |     nan   |
