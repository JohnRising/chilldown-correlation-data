# Development baseline: variant `c16n3:C_r=0.27,K0=10`, resolution `coarseH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15   |         3 |           0.0396 |        0.079  |     5 |     10.6   |       0.0469 |        5.59  |        0 |       0 |   0.751 |   0.264 | 0.508 |
|      1 | UF        |        10 |        20 |       13.2 |         4 |           0.0926 |        0.154  |     4 |      1.31  |       0.0635 |        8.17  |        0 |       5 |   0.661 |   0.617 | 0.639 |
|      2 | Darr      |         2 |         4 |       10.8 |         2 |           0.0233 |        0.0316 |     3 |      0.583 |       0.0322 |        0.981 |        0 |       0 |   0.538 |   0.156 | 0.347 |
|      2 | F2        |         1 |         1 |       15.4 |         1 |           0.0235 |        0.0235 |     1 |      0     |       0      |        8.77  |        0 |       0 |   0.771 |   0.157 | 0.464 |
|      2 | KAIST     |         6 |        14 |       13.9 |         6 |           0.0516 |        0.0886 |    12 |     17.7   |       0.0705 |       14.3   |        0 |       0 |   0.696 |   0.344 | 0.52  |
|      1 | TIER 1    |        13 |        27 |       14.1 |       nan |           0.0661 |        0.117  |   nan |      5.96  |       0.0552 |        6.88  |        0 |       5 |   0.706 |   0.44  | 0.573 |
|      2 | TIER 2    |         9 |        19 |       13.4 |       nan |           0.0328 |        0.0479 |   nan |      6.08  |       0.0342 |        8.03  |        0 |       0 |   0.668 |   0.219 | 0.444 |

## Runs

| dataset    |   tier | case        | run                             | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:--------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarseH                 | ok       |  20 | 0.1  |     3.963 |    30.7 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__coarseH                 | ok       |  20 | 0.1  |     3.513 |    26.8 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__coarseH                 | ok       |  20 | 0.1  |     5.178 |    38.2 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__coarseH                 | ok       |  20 | 0.1  |     3.051 |    18.7 |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__coarseH                 | ok       |  20 | 0.1  |     4.937 |    32.3 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__coarseH                 | ok       |  20 | 0.1  |     5.933 |    39.9 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__coarseH                 | ok       |  20 | 0.1  |     4.632 |    36.7 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__coarseH                 | ok       |  20 | 0.1  |     4.011 |    30   |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__coarseH                 | ok       |  20 | 0.1  |     4.152 |    28.3 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__coarseH                | ok       |  20 | 0.1  |     3.169 |    18.5 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__coarseH                 | ok       |  20 | 0.1  |     3.628 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__coarseH              | ok       |  20 | 0.1  |     4.714 |    22.9 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__coarseH              | ok       |  20 | 0.1  |     4.746 |    20.4 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarseH         | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarseH         | not run  |  15 | 2    |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarseH      | not run  |  15 | 0.5  |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarseH       | ok       |  14 | 0.25 |    13.14  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarseH      | ok       |  14 | 0.25 |    12.86  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarseH       | ok       |  14 | 0.25 |     9.25  |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarseH       | ok       |  14 | 0.25 |    11.78  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarseH      | ok       |  14 | 0.25 |    15.09  |   423.8 |           0 |                 1 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarseH       | ok       |  14 | 0.25 |    14.93  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarseH      | ok       |  14 | 0.25 |    13.29  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarseH       | ok       |  14 | 0.25 |    12.97  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarseH      | ok       |  14 | 0.25 |    16.84  |   590.2 |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   5.302 |  -2.482  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  11.7   |  -7.973  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   3.58  |  -2.795  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   4.883 |  -2.207  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  18.34  | -16.49   | nan     |   26.99 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  22.29  | -16.6    | nan     |   27.85 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   5.176 |  -4.542  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   7.108 |  -4.577  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  44.41  | -41.39   | nan     |   23.85 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  40.24  | -37.02   | nan     |   25.27 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.08  |  -0.1115 | nan     |   29.25 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   6.034 |  -4.092  | nan     |   30.37 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  10.94  |  -9.46   |  21.82  |   18.2  |     -0.1658   | hit       |  18.5  |  18    |     136.8 |     129.2 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  14.56  |  -9.907  |  24.19  |   19.5  |     -0.1938   | hit       |  21.25 |  19.25 |     132.3 |     123.5 |
|      1 | UF        | c8         | up        | 0.149 | True    |   5.865 |  -3.332  |  18.94  |   18.14 |     -0.0421   | hit       |  17.25 |  17.75 |     126.2 |     129.4 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  11.28  |  -8.067  |  20.81  |   18.74 |     -0.09934  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.121 |  -1.844  |  16.78  |   16.83 |      0.00327  | hit       |  14.25 |  16.5  |     142.4 |     129.3 |
|      1 | UF        | c9         | dn        | 0.401 | True    |   3.677 |  -2.617  |  17.77  |   17.84 |      0.004181 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  22.55  |  17.29   |   8.405 |   13.93 |      0.6567   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   8.274 |   0.4936 |  12.98  |   13.87 |      0.06841  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  15.43  | -14.09   |  13.71  |   13.39 |     -0.02348  | hit       |  13.25 |  13.25 |     137.9 |     129.1 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  14.31  | -12.69   |  17.11  |   15.77 |     -0.07835  | hit       |  16.9  |  15.4  |     131.3 |     129.8 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   9.823 |  -8.861  |  18.1   |   17.75 |     -0.01894  | hit       |  17.65 |  17.4  |     129.1 |     128.7 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.955 |  -8.511  |  15.47  |   15.49 |      0.001523 | hit       |  15.15 |  15.15 |     130.3 |     129.2 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   8.944 |  -5.25   |  16.78  |   17.25 |      0.02774  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  21.05  | -15.14   | 131.4   |  103.1  |     -0.2158   | hit       | 129    | 103    |     127.4 |     126.5 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   9.811 |   3.333  | 218.9   |  231.6  |      0.05812  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  15.58  |   8.123  | 125     |  141.7  |      0.1338   | hit       | 117    | 141    |     151.4 |     153.9 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  16.82  |   9.182  | 249.4   |  263.6  |      0.05718  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  20.35  | -16.64   |  81.43  |   75.38 |     -0.07438  | hit       |  76    |  75    |     168   |     154.8 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  11.95  |  -1.52   | 130.5   |  129.2  |     -0.009944 | hit       | 129    | 129    |     161   |     156.3 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |   9.598 |   5.914  | 152.8   |  152.3  |     -0.003458 | hit       | 150    | 152    |     162.9 |     156.2 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  14.04  | -10.41   | 105.5   |   95.23 |     -0.09741  | hit       | 101    |  95    |     132.1 |     126   |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  14.92  |   5.089  | 191.6   |  214.1  |      0.1169   | hit       | 189.5  | 110.5  |     117.9 |     228.3 |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  27.87  | -19.64   | 165.8   |  124.3  |     -0.2504   | hit       | 165    | 123    |     124.8 |     127.4 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   9.498 |  -3.266  | 307.7   |  290.2  |     -0.05679  | hit       | 295    | 290    |     133.5 |     129.4 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   7.747 |   1.505  | 161.3   |  169    |      0.04775  | hit       | 148    | 158    |     143.7 |     153.8 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   7.583 |   3.668  | 328.1   |  319.2  |     -0.02726  | hit       | 314    | 319    |     155.7 |     154.7 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   8.901 |   1.499  | 138     |  149.5  |      0.08348  | hit       | 124    | 139    |     145.5 |     154.2 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  11.75  |   6.804  | 260.3   |  270.5  |      0.03929  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  18.51  | -11.07   | 116.4   |  104.4  |     -0.1035   | hit       | 106    | 104    |     172   |     156   |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   8.487 |  -3.969  | 222.1   |  211.5  |     -0.04773  | hit       | 217    | 211    |     160.5 |     157.4 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  10.87  |  -0.4135 | 259.5   |  251.4  |     -0.03141  | hit       | 259    | 250    |     157.3 |     157.5 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  25.16  | -17.72   | 179.9   |  142.1  |     -0.2104   | hit       | 156    | 140    |     165.8 |     156.9 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  14.09  |  -0.3481 | 346.1   |  315    |     -0.08993  | hit       | 332    | 315    |     156.9 |     157.8 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  15.46  |   7.888  | 407.7   |  392.2  |     -0.03798  | hit       | 401    | nan    |     154.9 |     nan   |
