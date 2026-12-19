# Development baseline: variant `c16n3:C_r=0.26,K0=10`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |      15    |         3 |           0.0564 |        0.0972 |     6 |      37.5  |       0.191  |        37.5  |        0 |       0 |   0.752 |   0.376 | 0.564 |
|      1 | UF        |        10 |        20 |      11.4  |         4 |           0.111  |        0.181  |     2 |       0.75 |       0.031  |         8.17 |        0 |       3 |   0.569 |   0.738 | 0.654 |
|      2 | Darr      |         2 |         4 |       8.35 |         2 |           0.072  |        0.057  |     1 |       0.5  |       0.0276 |         1.19 |        0 |       0 |   0.418 |   0.48  | 0.449 |
|      2 | F2        |         1 |         1 |      11    |         1 |           0.082  |        0.082  |     1 |       1.25 |       0.0911 |         9.69 |        0 |       0 |   0.552 |   0.546 | 0.549 |
|      2 | KAIST     |         6 |        14 |      14.1  |         6 |           0.0692 |        0.0909 |    12 |      17.2  |       0.0562 |         6.19 |        0 |       0 |   0.706 |   0.461 | 0.583 |
|      1 | TIER 1    |        13 |        27 |      13.2  |       nan |           0.0836 |        0.139  |   nan |      19.1  |       0.111  |        22.8  |        0 |       3 |   0.661 |   0.557 | 0.609 |
|      2 | TIER 2    |         9 |        19 |      11.2  |       nan |           0.0744 |        0.0766 |   nan |       6.33 |       0.0583 |         5.69 |        0 |       0 |   0.558 |   0.496 | 0.527 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.781 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.238 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.639 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.273 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.365 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     6.08  |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     7.087 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     5.941 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     6.164 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     4.874 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     6.51  |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     6.741 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     6.596 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    40.38  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    43.2   |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    29.56  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    38.41  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    47.68  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    50.06  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    43.44  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    41.93  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    57.13  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |

## Stations

|   tier | dataset   | case       | station   |     z | local   |   rms_K |    bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|------:|:--------|--------:|----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c1         | up        | 0.149 | True    |   4.163 |  -0.9367  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  10.51  |  -6.956   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   6.078 |   5.698   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.641 |   0.07274 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |   7.63  |  -6.436   | nan     |   29.02 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  14.69  | -11       | nan     |   29.13 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   2.608 |   0.9541  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   5.383 |  -2.799   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  33.17  | -31.04    | nan     |   25.83 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  34.46  | -30.92    | nan     |   26.95 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  11.49  |   5.787   | nan     |   30.66 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   4.499 |  -1.665   | nan     |   31.04 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.184 |  -1.969   |  21.82  |   19.92 |     -0.08667  | hit       |  18.5  |  19.5  |     136.8 |     128.4 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   8.675 |  -3.468   |  24.19  |   21.11 |     -0.1275   | hit       |  21.25 |  20.75 |     132.3 |     124.4 |
|      1 | UF        | c8         | up        | 0.149 | True    |   8.451 |   4.405   |  18.94  |   19.52 |      0.03091  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   3.362 |   1.385   |  20.81  |   20.48 |     -0.01565  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  11.54  |   5.647   |  16.78  |   18.17 |      0.08285  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |  10.15  |   7.119   |  17.77  |   19.44 |      0.09419  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  27.32  |  23.68    |   8.405 |   15.18 |      0.8059   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  13.63  |  10.24    |  12.98  |   15.65 |      0.2056   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  11.04  |  -4.5     |  13.71  |   14.84 |      0.08197  | hit       |  13.25 |  14.5  |     137.9 |     128.2 |
|      2 | Darr      | t31        | up        | 0.149 | True    |   7.357 |  -6.977   |  17.11  |   16.64 |     -0.02775  | hit       |  16.9  |  16.4  |     131.3 |     130.1 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   7.389 |  -0.951   |  18.1   |   18.92 |      0.04561  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |   8.142 |  -2.398   |  15.47  |   16.34 |      0.05629  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  10.51  |   3.73    |  16.78  |   18.43 |      0.09838  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  14.88  | -10.27    | 131.4   |  113.6  |     -0.1359   | hit       | 129    | 113    |     127.4 |     127.3 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.41  |   1.883   | 218.9   |  236.7  |      0.08151  | hit       | 217    | 126    |     133.4 |     231.3 |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  21.93  |  14.41    | 125     |  162.3  |      0.2982   | hit       | 117    | 162    |     151.4 |     124.1 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  15.64  |   6.281   | 249.4   |  264.2  |      0.05966  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  14.45  |  -9.485   |  81.43  |   83.65 |      0.02722  | hit       |  76    |  83    |     168   |     154.4 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  17.01  |  -4.865   | 130.5   |  124    |     -0.05008  | hit       | 129    | 124    |     161   |     155.3 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.01  |   5.938   | 152.8   |  157.1  |      0.02804  | hit       | 150    |  89    |     162.9 |     243.1 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |   5.46  |  -3.114   | 105.5   |  107.1  |      0.0155   | hit       | 101    | 107    |     132.1 |     127.1 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  15.71  |   2.952   | 191.6   |  223.2  |      0.1648   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  23.7   | -16.7     | 165.8   |  133.7  |     -0.1935   | hit       | 165    | 133    |     124.8 |     127.6 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |  11.51  |  -3.669   | 307.7   |  286    |     -0.07046  | hit       | 295    | 286    |     133.5 |     129.5 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  14.9   |   7.366   | 161.3   |  187.2  |      0.1602   | hit       | 148    | 187    |     143.7 |     129.9 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.942 |   5.396   | 328.1   |  323.4  |     -0.01422  | hit       | 314    | 323    |     155.7 |     154.9 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  15.39  |   7.193   | 138     |  162.1  |      0.1741   | hit       | 124    | 162    |     145.5 |     129.8 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.54  |   5.462   | 260.3   |  275.4  |      0.05791  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  13.85  |  -7.667   | 116.4   |  115.3  |     -0.009872 | hit       | 106    | 115    |     172   |     156.1 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.656 |  -4.703   | 222.1   |  212.1  |     -0.04502  | hit       | 217    | 212    |     160.5 |     157.6 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  12.9   |  -0.5988  | 259.5   |  247.6  |     -0.04611  | hit       | 259    | 247    |     157.3 |     157.7 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  19.55  | -14.06    | 179.9   |  153.5  |     -0.147    | hit       | 156    | 153    |     165.8 |     156.7 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  16.14  |  -0.4959  | 346.1   |  307.1  |     -0.1128   | hit       | 332    | 307    |     156.9 |     158   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  18.34  |   8.049   | 407.7   |  382.6  |     -0.06152  | hit       | 401    | 381    |     154.9 |     157.8 |
