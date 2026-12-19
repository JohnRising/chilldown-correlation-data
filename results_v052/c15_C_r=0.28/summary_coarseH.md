# Development baseline: variant `c15:C_r=0.28`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.7 |         3 |           0.0479 |        0.0845 |     5 |     11.4   |       0.0531 |         5.23 |        0 |       0 |   0.787 |   0.319 | 0.553 |
|      1 | UF        |        10 |        20 |       15.2 |         4 |           0.102  |        0.163  |     4 |      1.44  |       0.066  |         8.72 |        0 |       6 |   0.759 |   0.683 | 0.721 |
|      2 | Darr      |         2 |         4 |       11.9 |         2 |           0.0225 |        0.0401 |     3 |      0.917 |       0.051  |         1.47 |        0 |       0 |   0.595 |   0.15  | 0.373 |
|      2 | F2        |         1 |         1 |       18   |         1 |           0.0605 |        0.0605 |     1 |      0.5   |       0.0365 |         8.84 |        0 |       0 |   0.899 |   0.403 | 0.651 |
|      2 | KAIST     |         6 |        14 |       14.2 |         6 |           0.0497 |        0.0935 |    12 |     18.1   |       0.073  |        15    |        0 |       0 |   0.708 |   0.332 | 0.52  |
|      1 | TIER 1    |        13 |        27 |       15.5 |       nan |           0.0751 |        0.124  |   nan |      6.42  |       0.0595 |         6.97 |        0 |       6 |   0.773 |   0.501 | 0.637 |
|      2 | TIER 2    |         9 |        19 |       14.7 |       nan |           0.0443 |        0.0647 |   nan |      6.49  |       0.0535 |         8.42 |        0 |       0 |   0.734 |   0.295 | 0.515 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.644 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.235 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.86  |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.863 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.641 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.385 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.4   |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.798 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.941 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     2.007 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.48  |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.551 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.582 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.98  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.2   |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.675 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.26  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    13.2   |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    12.92  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.64  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    11.11  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    14.41  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   6.638 |  -3.854   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  13.27  |  -9.41    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   4.819 |  -4.535   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   6.532 |  -4.022   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  22.57  | -19.67    | nan     |   26.14 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  26.41  | -19.82    | nan     |   26.99 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   6.953 |  -6.21    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   8.891 |  -6.296   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  48.61  | -44.75    | nan     |   23.03 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  44.54  | -40.3     | nan     |   24.42 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.17  |  -3.517   | nan     |   28.2  |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |  10.72  |  -7.805   | nan     |   29.18 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  14.19  | -11.68    |  21.82  |   17.46 |     -0.1996   | hit       |  18.5  |  17.25 |     136.8 |     129.5 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  17.27  | -12.29    |  24.19  |   18.81 |     -0.2223   | hit       |  21.25 |  18.5  |     132.3 |     123.1 |
|      1 | UF        | c8         | up        | 0.149 | True    |   7.016 |  -5.923   |  18.94  |   17.45 |     -0.07851  | hit       |  17.25 |  17.25 |     126.2 |     129.9 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  14     | -10.66    |  20.81  |   18.18 |     -0.1264   | hit       | nan    |  17.75 |     nan   |     130.2 |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.067 |  -4.455   |  16.78  |   16.17 |     -0.03643  | hit       |  14.25 |  16    |     142.4 |     127.7 |
|      1 | UF        | c9         | dn        | 0.401 | True    |   6.275 |  -5.519   |  17.77  |   17.14 |     -0.03502  | hit       | nan    |  16.5  |     nan   |     126.6 |
|      1 | UF        | c10        | up        | 0.149 | True    |  20.26  |  14.29    |   8.405 |   13.32 |      0.5841   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   6.569 |  -2.593   |  12.98  |   13.26 |      0.02138  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  17.98  | -16.32    |  13.71  |   12.88 |     -0.0605   | hit       |  13.25 |  12.75 |     137.9 |     129.1 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  15.96  | -14.07    |  17.11  |   15.47 |     -0.09619  | hit       |  16.9  |  15.15 |     131.3 |     129   |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  11.59  | -10.82    |  18.1   |   17.33 |     -0.04205  | hit       |  17.65 |  16.9  |     129.1 |     129.5 |
|      2 | Darr      | t40        | up        | 0.149 | True    |  11     | -10.06    |  15.47  |   15.17 |     -0.01912  | hit       |  15.15 |  14.9  |     130.3 |     128.5 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   9.049 |  -7.387   |  16.78  |   16.83 |      0.003023 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  22.67  | -16.4     | 131.4   |   99.9  |     -0.2399   | hit       | 129    |  99    |     127.4 |     127.2 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  10.04  |   4.285   | 218.9   |  228.7  |      0.04506  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  13.2   |   6.438   | 125     |  137.5  |      0.09979  | hit       | 117    | 136    |     151.4 |     153   |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  18.31  |  11.4     | 249.4   |  265.7  |      0.06552  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  22.42  | -18.28    |  81.43  |   72.8  |     -0.106    | hit       |  76    |  72    |     168   |     154.4 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  11.77  |  -0.6297  | 130.5   |  130.8  |      0.002424 | hit       | 129    | 130    |     161   |     156.5 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.81  |   4.615   | 152.8   |  147.7  |     -0.033    | hit       | 150    | 147    |     162.9 |     156.7 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  15.97  | -11.79    | 105.5   |   92.25 |     -0.1257   | hit       | 101    |  92    |     132.1 |     126.1 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  13.86  |   5.237   | 191.6   |  212.4  |      0.1085   | hit       | 189.5  | 106.8  |     117.9 |     232.7 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  29.37  | -20.73    | 165.8   |  120.7  |     -0.2721   | hit       | 165    | 120    |     124.8 |     127.3 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   7.152 |  -2.414   | 307.7   |  294.1  |     -0.0442   | hit       | 295    | 294    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   5.078 |   0.07283 | 161.3   |  167    |      0.03518  | hit       | 148    | 152    |     143.7 |     154   |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.994 |   3.882   | 328.1   |  317.1  |     -0.03368  | hit       | 314    | 317    |     155.7 |     153.4 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   7.858 |   0.3384  | 138     |  145.8  |      0.05597  | hit       | 124    | 135    |     145.5 |     154.4 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  13.9   |   9.432   | 260.3   |  272.7  |      0.04763  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  20.1   | -11.99    | 116.4   |  101.1  |     -0.1319   | hit       | 106    | 100    |     172   |     155.2 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.047 |  -4.061   | 222.1   |  207.5  |     -0.06609  | hit       | 217    | 206    |     160.5 |     157.2 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |   9.986 |   0.7133  | 259.5   |  253.2  |     -0.02438  | hit       | 259    | 251    |     157.3 |     157.7 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  26.96  | -18.88    | 179.9   |  137.3  |     -0.2367   | hit       | 156    | 136    |     165.8 |     156.5 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.04  |   0.08796 | 346.1   |  316.1  |     -0.08661  | hit       | 332    | 316    |     156.9 |     158   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.96  |   7.951   | 407.7   |  391.4  |     -0.04003  | hit       | 401    | nan    |     154.9 |     nan   |
