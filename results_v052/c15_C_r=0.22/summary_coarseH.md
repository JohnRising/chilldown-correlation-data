# Development baseline: variant `c15:C_r=0.22`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       17.8 |         3 |           0.0406 |        0.126  |     6 |      36.2  |       0.188  |        24.4  |        0 |       0 |   0.888 |   0.271 | 0.579 |
|      1 | UF        |        10 |        20 |       13.9 |         4 |           0.187  |        0.277  |     1 |       4.25 |       0.176  |         7.76 |        0 |       0 |   0.697 |   1.25  | 0.973 |
|      2 | Darr      |         2 |         4 |       12.3 |         2 |           0.142  |        0.101  |     1 |       0.25 |       0.0138 |         1.03 |        0 |       0 |   0.616 |   0.948 | 0.782 |
|      2 | F2        |         1 |         1 |       14.7 |         1 |           0.22   |        0.22   |     0 |     nan    |     nan      |       nan    |        0 |       0 |   0.734 |   1.47  | 1.1   |
|      2 | KAIST     |         6 |        14 |       14.2 |         6 |           0.0488 |        0.0822 |    10 |      17.9  |       0.0626 |         5.98 |        0 |       0 |   0.711 |   0.325 | 0.518 |
|      1 | TIER 1    |        13 |        27 |       15.9 |       nan |           0.114  |        0.201  |   nan |      20.2  |       0.182  |        16.1  |        0 |       0 |   0.793 |   0.76  | 0.776 |
|      2 | TIER 2    |         9 |        19 |       13.7 |       nan |           0.137  |        0.135  |   nan |       9.1  |       0.0382 |         3.51 |        0 |       0 |   0.687 |   0.914 | 0.8   |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     2.534 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     2.15  |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     3.868 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     1.781 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     3.646 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     4.615 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     3.383 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     2.836 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     2.972 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     1.93  |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     2.474 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     3.913 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     3.8   |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    10.84  |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    11.24  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     7.429 |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    10.42  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    12.96  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    13     |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    11.48  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    10.92  |   387.5 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   4.818 |   4.519  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |   4.83  |  -1.037  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   8.69  |   6.074  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   7.081 |   6.912  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |   8.459 |  -2.006  | nan     |   32.39 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |   3.823 |  -2.983  | nan     |   33.55 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   5.198 |   4.164  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   4.635 |   4.398  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  29.33  | -28.63   | nan     |   28.95 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  27.84  | -25.87   | nan     |   30.59 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  18.82  |  13.97   | nan     |   35.85 |   nan         | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |  10.29  |   8.723  | nan     |   37.05 |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  12.09  |   5.157  |  21.82  |   22.96 |     0.05232   | hit       |  18.5  |  22.75 |     136.8 |     129   |
|      1 | UF        | c7         | dn        | 0.401 | True    |   9.884 |   6.465  |  24.19  |   24.76 |     0.02378   | hit       |  21.25 | nan    |     132.3 |     nan   |
|      1 | UF        | c8         | up        | 0.149 | True    |  18.89  |  12.84   |  18.94  |   22.28 |     0.1766    | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |  13.12  |   8.794  |  20.81  |   23.01 |     0.1062    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |  21.19  |  14.72   |  16.78  |   20.94 |     0.248     | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |  19.87  |  14.98   |  17.77  |   22.09 |     0.2432    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  33.4   |  28.58   |   8.405 |   17.86 |     1.125     | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  16.71  |  11.44   |  12.98  |   17.77 |     0.3692    | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  14.68  |  -0.9948 |  13.71  |   16.73 |     0.2201    | hit       |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr      | t31        | up        | 0.149 | True    |   8.243 |  -5.623  |  17.11  |   17.38 |     0.01532   | hit       |  16.9  |  17.15 |     131.3 |     130.2 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  13.02  |   1.966  |  18.1   |   20.19 |     0.1157    | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |  12     |  -0.6156 |  15.47  |   17.11 |     0.1059    | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |  16.03  |   6.445  |  16.78  |   19.61 |     0.1688    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  15.54  | -11.2    | 131.4   |  116.9  |    -0.1104    | hit       | 129    | 117    |     127.4 |     127.4 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  12.23  |  -4.51   | 218.9   |  233.4  |     0.06637   | hit       | 217    | 148    |     133.4 |     214.1 |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  27.81  |  18.58   | 125     |  170.8  |     0.3664    | hit       | 117    | 170    |     151.4 |     153.9 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  13.77  |   0.5872 | 249.4   |  259    |     0.03853   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  18.1   |  -9.805  |  81.43  |   88.17 |     0.0827    | hit       |  76    |  88    |     168   |     155.6 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  24.23  |  -9.196  | 130.5   |  104.7  |    -0.1975    | hit       | 129    | 104    |     161   |     160.5 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.69  |   1.752  | 152.8   |  155.4  |     0.01685   | hit       | 150    | 104    |     162.9 |     212.9 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  10.14  |  -4.584  | 105.5   |  110.8  |     0.05043   | hit       | 101    | 110.5  |     132.1 |     127.1 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  15.33  |  -0.6378 | 191.6   |  227.2  |     0.1857    | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  23.51  | -16.7    | 165.8   |  139    |    -0.1616    | hit       | 165    | 138    |     124.8 |     128.1 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   8.132 |  -4.215  | 307.7   |  302.2  |    -0.01769   | hit       | 295    | 302    |     133.5 |     129.4 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  21.5   |  11.03   | 161.3   |  193.6  |     0.2       | hit       | 148    | 193    |     143.7 |     154   |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   8.186 |  -0.146  | 328.1   |  327.8  |    -0.0009802 | hit       | 314    | 325    |     155.7 |     154.3 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  22.63  |  11.76   | 138     |  170.6  |     0.236     | hit       | 124    | 170    |     145.5 |     153.7 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.04  |  -0.8882 | 260.3   |  268.9  |     0.03316   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  15.62  |  -8.143  | 116.4   |  121.9  |     0.04728   | hit       | 106    | 121    |     172   |     156   |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  10.55  |  -6.005  | 222.1   |  218.5  |    -0.01653   | hit       | 217    | 217    |     160.5 |     157.7 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.98  |  -4.077  | 259.5   |  249.8  |    -0.03735   | hit       | 259    | 249    |     157.3 |     157.2 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  18.96  | -13.08   | 179.9   |  165    |    -0.08313   | hit       | 156    | 165    |     165.8 |     157.2 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |   9.783 |   0.2488 | 346.1   |  324.3  |    -0.06292   | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  12.83  |   8.475  | 407.7   |  400.4  |    -0.018     | hit       | 401    | nan    |     154.9 |     nan   |
