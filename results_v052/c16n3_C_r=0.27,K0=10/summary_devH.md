# Development baseline: variant `c16n3:C_r=0.27,K0=10`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.2 |         3 |           0.0583 |        0.0919 |     4 |      17    |       0.0765 |        10.8  |        0 |       0 |   0.761 |   0.389 | 0.575 |
|      1 | UF        |        10 |        20 |       12.1 |         4 |           0.105  |        0.165  |     2 |       0.75 |       0.031  |         6.31 |        0 |       4 |   0.604 |   0.703 | 0.653 |
|      2 | Darr      |         2 |         4 |        7.9 |         2 |           0.0453 |        0.0435 |     1 |       0.75 |       0.0414 |         1.78 |        0 |       0 |   0.395 |   0.302 | 0.348 |
|      2 | F2        |         1 |         1 |       11.1 |         1 |           0.0372 |        0.0372 |     1 |       0.75 |       0.0547 |         8.2  |        0 |       0 |   0.554 |   0.248 | 0.401 |
|      2 | KAIST     |         6 |        14 |       14.3 |         6 |           0.0707 |        0.0935 |    12 |      16.7  |       0.053  |         5.97 |        0 |       0 |   0.716 |   0.472 | 0.594 |
|      1 | TIER 1    |        13 |        27 |       13.6 |       nan |           0.0819 |        0.128  |   nan |       8.88 |       0.0538 |         8.56 |        0 |       4 |   0.682 |   0.546 | 0.614 |
|      2 | TIER 2    |         9 |        19 |       11.1 |       nan |           0.0511 |        0.058  |   nan |       6.06 |       0.0497 |         5.31 |        0 |       0 |   0.555 |   0.34  | 0.448 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.742 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.195 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.512 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.274 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.222 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     5.94  |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     6.907 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     5.995 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     6.179 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     4.819 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     6.48  |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     6.602 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     6.453 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    39.59  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    42.13  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    29.22  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    37.79  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    47.68  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    48.28  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    46.01  |  340.5  |           0 |                 2 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    41.84  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    57.17  |  590.2  |           0 |                 0 |         |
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

|   tier | dataset   | case       | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c1         | up        | 0.149 | True    |   5.323 |  -2.343  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  12.01  |  -8.35   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   4.149 |   3.88   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   4.768 |  -1.741  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  11.38  |  -9.939  | nan     |   28.08 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  20.21  | -14.51   | nan     |   28.19 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   3.179 |  -0.7955 | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   7.116 |  -4.573  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  36.3   | -33.67   | nan     |   24.94 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  36.85  | -33.1    | nan     |   25.98 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.23  |   2.121  | nan     |   29.47 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   7.134 |  -5.14   | nan     |   29.96 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   6.748 |  -4.635  |  21.82  |   19.09 |     -0.125    | hit       |  18.5  |  18.75 |     136.8 |     129.7 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  12.15  |  -6.352  |  24.19  |   20.16 |     -0.1666   | hit       |  21.25 |  20    |     132.3 |     126.8 |
|      1 | UF        | c8         | up        | 0.149 | True    |   5.526 |   1.467  |  18.94  |   18.79 |     -0.007447 | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   6.074 |  -1.77   |  20.81  |   19.7  |     -0.05291  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.86  |   2.654  |  16.78  |   17.45 |      0.04009  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   6.39  |   3.8    |  17.77  |   18.68 |      0.05147  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  25.14  |  21.46   |   8.405 |   14.5  |      0.7251   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  11.97  |   8.177  |  12.98  |   14.94 |      0.1508   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  11.08  |  -7.085  |  13.71  |   14.22 |      0.03715  | hit       |  13.25 |  14    |     137.9 |     129.7 |
|      2 | Darr      | t31        | up        | 0.149 | True    |   9.373 |  -8.511  |  17.11  |   16.3  |     -0.04782  | hit       |  16.9  |  16.15 |     131.3 |     129.5 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   6.224 |  -3.137  |  18.1   |   18.46 |      0.01999  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |   7.452 |  -4.059  |  15.47  |   16.02 |      0.03559  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   8.541 |   1.316  |  16.78  |   17.96 |      0.07059  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  16.56  | -11.51   | 131.4   |  110.2  |     -0.1619   | hit       | 129    | 110    |     127.4 |     127.4 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.07  |   3.562  | 218.9   |  231.8  |      0.05899  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  19.55  |  12.41   | 125     |  156.8  |      0.2546   | hit       | 117    | 157    |     151.4 |     126.1 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  18.02  |   9.761  | 249.4   |  270.9  |      0.08635  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  14.8   | -11.11   |  81.43  |   80.88 |     -0.006821 | hit       |  76    |  80    |     168   |     155.4 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  16.48  |  -4.32   | 130.5   |  124.6  |     -0.04516  | hit       | 129    | 124    |     161   |     155.7 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.07  |   7.428  | 152.8   |  157.3  |      0.02961  | hit       | 150    | nan    |     162.9 |     nan   |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |   5.673 |  -4.542  | 105.5   |  103.8  |     -0.01579  | hit       | 101    | 104    |     132.1 |     126.8 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  16.12  |   4.54   | 191.6   |  223    |      0.1638   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  25.17  | -17.75   | 165.8   |  130    |     -0.2162   | hit       | 165    | 130    |     124.8 |     126.8 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |  12     |  -3.587  | 307.7   |  285.1  |     -0.07328  | hit       | 295    | 285    |     133.5 |     128.8 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  12.47  |   5.538  | 161.3   |  181.3  |      0.1234   | hit       | 148    | 181    |     143.7 |     130.9 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   9.929 |   6.006  | 328.1   |  321.2  |     -0.0211   | hit       | 314    | 321    |     155.7 |     155   |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  12.86  |   5.226  | 138     |  156.9  |      0.1366   | hit       | 124    | 157    |     145.5 |     132.4 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.66  |   7.776  | 260.3   |  275.6  |      0.05889  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  14.42  |  -8.443  | 116.4   |  111.3  |     -0.04383  | hit       | 106    | 111    |     172   |     155.4 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.244 |  -4.182  | 222.1   |  210    |     -0.05468  | hit       | 217    | 210    |     160.5 |     157.5 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  12.86  |   0.1428 | 259.5   |  248.3  |     -0.04338  | hit       | 259    | 248    |     157.3 |     157.5 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  21.34  | -15.19   | 179.9   |  148.2  |     -0.1764   | hit       | 156    | 148    |     165.8 |     156.7 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  16.78  |  -0.4597 | 346.1   |  305.5  |     -0.1173   | hit       | 332    | 305    |     156.9 |     158.2 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  18.84  |   8.067  | 407.7   |  381.7  |     -0.0639   | hit       | 401    | 380    |     154.9 |     157.8 |
