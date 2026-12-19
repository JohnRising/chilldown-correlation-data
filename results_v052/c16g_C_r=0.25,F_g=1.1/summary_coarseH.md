# Development baseline: variant `c16g:C_r=0.25,F_g=1.1`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.4 |         3 |           0.0453 |        0.0835 |     5 |     11     |       0.0503 |        5.29  |        0 |       0 |   0.77  |   0.302 | 0.536 |
|      1 | UF        |        10 |        20 |       11.2 |         4 |           0.103  |        0.18   |     2 |      0.625 |       0.0258 |        5.53  |        0 |       1 |   0.559 |   0.688 | 0.623 |
|      2 | Darr      |         2 |         4 |       10.3 |         2 |           0.0291 |        0.0351 |     3 |      0.333 |       0.0184 |        0.858 |        0 |       0 |   0.514 |   0.194 | 0.354 |
|      2 | F2        |         1 |         1 |       13.5 |         1 |           0.0542 |        0.0542 |     1 |      1     |       0.0729 |        8.65  |        0 |       0 |   0.675 |   0.361 | 0.518 |
|      2 | KAIST     |         6 |        14 |       14.1 |         6 |           0.0518 |        0.0921 |    12 |     18     |       0.0721 |       14.8   |        0 |       0 |   0.704 |   0.346 | 0.525 |
|      1 | TIER 1    |        13 |        27 |       13.3 |       nan |           0.0743 |        0.132  |   nan |      5.81  |       0.0381 |        5.41  |        0 |       1 |   0.664 |   0.495 | 0.58  |
|      2 | TIER 2    |         9 |        19 |       12.6 |       nan |           0.045  |        0.0604 |   nan |      6.44  |       0.0545 |        8.09  |        0 |       0 |   0.631 |   0.3   | 0.465 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.626 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.236 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.896 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.854 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.73  |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.652 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.411 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.756 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.938 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.988 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.515 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.648 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.679 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.87  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.15  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.629 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.11  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    12.91  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13     |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.47  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.91  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.35  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   3.321 |   0.2554  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   8.699 |  -5.165   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.776 |   0.6448  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   3.129 |   1.391   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  10.4   |  -9.713   | nan     |   28.88 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  11.33  |  -9.654   | nan     |   29.86 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   2.048 |  -1.148   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   3.874 |  -1.07    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  36.3   | -35.07    | nan     |   25.6  |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  35.17  | -32.51    | nan     |   27.12 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  12.72  |   6.589   | nan     |   31.41 |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   5.33  |   1.428   | nan     |   32.56 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.86  |  -4.432   |  21.82  |   19.83 |     -0.09119  | hit       |  18.5  |  19.5  |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |   7.119 |  -4.213   |  24.19  |   21.34 |     -0.1177   | hit       |  21.25 |  21    |     132.3 |     128.3 |
|      1 | UF        | c8         | up        | 0.149 | True    |   9.034 |   2.327   |  18.94  |   19.57 |      0.03363  | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   4.136 |  -2.085   |  20.81  |   20.29 |     -0.02475  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  12.03  |   3.92    |  16.78  |   18.26 |      0.08818  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   9.118 |   3.683   |  17.77  |   19.37 |      0.09032  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  27.04  |  22.28    |   8.405 |   15.32 |      0.8221   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  12     |   5.35    |  12.98  |   15.24 |      0.1746   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.5   |  -9.895   |  13.71  |   14.46 |      0.05418  | hit       |  13.25 |  14.25 |     137.9 |     129.3 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  12.64  | -11.33    |  17.11  |   16.09 |     -0.06015  | hit       |  16.9  |  15.9  |     131.3 |     130.1 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.157 |  -7       |  18.1   |   18.21 |      0.006132 | hit       |  17.65 |  17.65 |     129.1 |     128.1 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.618 |  -6.979   |  15.47  |   15.81 |      0.02202  | hit       |  15.15 |  15.15 |     130.3 |     130   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.68  |  -3.253   |  16.78  |   17.65 |      0.05199  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  22.03  | -15.92    | 131.4   |  101.4  |     -0.2288   | hit       | 129    | 101    |     127.4 |     127.2 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.5   |   4.375   | 218.9   |  231.4  |      0.05745  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  14.48  |   7.32    | 125     |  139.6  |      0.1169   | hit       | 117    | 138    |     151.4 |     153.8 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  17.04  |   9.846   | 249.4   |  263.3  |      0.05581  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  21.56  | -17.6     |  81.43  |   74.06 |     -0.09062  | hit       |  76    |  74    |     168   |     155.2 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  11.39  |  -0.06087 | 130.5   |  132    |      0.01187  | hit       | 129    | 132    |     161   |     156.3 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  10.75  |   4.605   | 152.8   |  149.3  |     -0.02271  | hit       | 150    | 149    |     162.9 |     156.4 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  15.09  | -11.15    | 105.5   |   93.76 |     -0.1114   | hit       | 101    |  93.5  |     132.1 |     126.2 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  14.03  |   4.705   | 191.6   |  213.6  |      0.1148   | hit       | 189.5  | 109    |     117.9 |     231   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  28.8   | -20.34    | 165.8   |  122.2  |     -0.263    | hit       | 165    | 121    |     124.8 |     127.2 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.348 |  -2.3     | 307.7   |  293.8  |     -0.04514  | hit       | 295    | 293    |     133.5 |     129.5 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   6.515 |   0.8139  | 161.3   |  168.9  |      0.04678  | hit       | 148    | 155    |     143.7 |     153.6 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.254 |   3.682   | 328.1   |  317.8  |     -0.03128  | hit       | 314    | 317    |     155.7 |     153.5 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   8.223 |   0.8663  | 138     |  147.6  |      0.06909  | hit       | 124    | 137    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.5   |   7.962   | 260.3   |  271.3  |      0.04243  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  19.43  | -11.6     | 116.4   |  102.6  |     -0.1189   | hit       | 106    | 102    |     172   |     155.1 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   8.343 |  -3.679   | 222.1   |  210.8  |     -0.05123  | hit       | 217    | 209    |     160.5 |     157.6 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  11.82  |  -0.4676  | 259.5   |  249.8  |     -0.03735  | hit       | 259    | 249    |     157.3 |     157.2 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  26.4   | -18.53    | 179.9   |  139.1  |     -0.2269   | hit       | 156    | 137    |     165.8 |     156.1 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.34  |  -0.1914  | 346.1   |  314.8  |     -0.09057  | hit       | 332    | 314    |     156.9 |     158   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.9   |   7.896   | 407.7   |  391.4  |     -0.04007  | hit       | 401    | nan    |     154.9 |     nan   |
