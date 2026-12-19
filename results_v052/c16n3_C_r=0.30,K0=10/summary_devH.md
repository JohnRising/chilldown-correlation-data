# Development baseline: variant `c16n3:C_r=0.30,K0=10`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.6 |         3 |           0.0406 |        0.0891 |     5 |      13    |       0.0608 |       10.8   |        0 |       0 |   0.78  |   0.27  | 0.525 |
|      1 | UF        |        10 |        20 |       17   |         4 |           0.122  |        0.175  |     4 |       1.75 |       0.0769 |        7.16  |        0 |       6 |   0.851 |   0.812 | 0.832 |
|      2 | Darr      |         2 |         4 |       10.2 |         2 |           0.0309 |        0.0482 |     3 |       1    |       0.056  |        0.795 |        0 |       0 |   0.512 |   0.206 | 0.359 |
|      2 | F2        |         1 |         1 |       16.4 |         1 |           0.0724 |        0.0724 |     1 |       0.75 |       0.0547 |        7.91  |        0 |       0 |   0.822 |   0.482 | 0.652 |
|      2 | KAIST     |         6 |        14 |       15.2 |         6 |           0.0642 |        0.1    |    12 |      15.8  |       0.0498 |        5.97  |        0 |       0 |   0.762 |   0.428 | 0.595 |
|      1 | TIER 1    |        13 |        27 |       16.3 |       nan |           0.0812 |        0.132  |   nan |       7.38 |       0.0689 |        9     |        0 |       6 |   0.815 |   0.541 | 0.678 |
|      2 | TIER 2    |         9 |        19 |       14   |       nan |           0.0558 |        0.0736 |   nan |       5.83 |       0.0535 |        4.89  |        0 |       0 |   0.699 |   0.372 | 0.535 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.754 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.209 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.283 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.259 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.051 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     5.839 |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     6.814 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     5.905 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     6.033 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     4.593 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     6.437 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     6.295 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     6.314 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    39.15  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    41.16  |  338    |           0 |                 1 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    27.43  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    36.03  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    47.91  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    47.14  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    41.67  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    41.75  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    58.07  |  590.2  |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   9.499 |  -6.485  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  16.55  | -12.48   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   2.318 |  -1.469  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   9.878 |  -7.158  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  24.15  | -19.41   | nan     |   25.56 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  32.06  | -24.05   | nan     |   25.64 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   7.894 |  -5.88   | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |  12.52  |  -9.688  | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  49.31  | -43.68   | nan     |   22.55 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  48.49  | -42.24   | nan     |   23.61 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  11.48  |  -7.088  | nan     |   26.68 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |  19.26  | -14.47   | nan     |   27.1  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  15.59  | -11.42   |  21.82  |   16.96 |     -0.2227   | hit       |  18.5  |  16.75 |     136.8 |     129.4 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  20.39  | -13.73   |  24.19  |   17.8  |     -0.2641   | hit       |  21.25 |  17.5  |     132.3 |     127.8 |
|      1 | UF        | c8         | up        | 0.149 | True    |   7.887 |  -6.172  |  18.94  |   16.91 |     -0.107    | hit       |  17.25 |  16.75 |     126.2 |     129.6 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  15.02  | -10.01   |  20.81  |   17.71 |     -0.149    | hit       | nan    |  17.25 |     nan   |     128.2 |
|      1 | UF        | c9         | up        | 0.149 | True    |   7.496 |  -5.097  |  16.78  |   15.56 |     -0.07275  | hit       |  14.25 |  15.25 |     142.4 |     129   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   7.445 |  -4.803  |  17.77  |   16.65 |     -0.06271  | hit       | nan    |  16.5  |     nan   |     123.8 |
|      1 | UF        | c10        | up        | 0.149 | True    |  18.19  |  12.71   |   8.405 |   12.71 |      0.5126   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   5.082 |  -0.2542 |  12.98  |   13.13 |      0.0116   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  16.44  | -13.61   |  13.71  |   12.72 |     -0.07237  | hit       |  13.25 |  12.5  |     137.9 |     130   |
|      2 | Darr      | t31        | up        | 0.149 | True    |  15.11  | -12.92   |  17.11  |   15.33 |     -0.104    | hit       |  16.9  |  15.15 |     131.3 |     129.9 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |  10.27  |  -9.358  |  18.1   |   17.12 |     -0.0537   | hit       |  17.65 |  16.9  |     129.1 |     129.4 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   9.522 |  -8.932  |  15.47  |   15.05 |     -0.02707  | hit       |  15.15 |  14.65 |     130.3 |     129.6 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   6.056 |  -5.442  |  16.78  |   16.65 |     -0.008022 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  20.87  | -14.83   | 131.4   |  101.3  |     -0.2291   | hit       | 129    | 101    |     127.4 |     126.7 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  12.28  |   6.49   | 218.9   |  228.8  |      0.0455   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  12.94  |   7.243  | 125     |  143.3  |      0.1465   | hit       | 117    | 143    |     151.4 |     130.3 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  19.69  |  13.59   | 249.4   |  265.1  |      0.06298  | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  18.7   | -15.35   |  81.43  |   73.63 |     -0.0958   | hit       |  76    |  73    |     168   |     155.7 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  11.59  |   1.669  | 130.5   |  134.5  |      0.03066  | hit       | 129    | 134    |     161   |     157.2 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  13.08  |   9.441  | 152.8   |  154.8  |      0.01317  | hit       | 150    | 153    |     162.9 |     146.7 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |  11.88  |  -8.52   | 105.5   |   94.91 |     -0.1005   | hit       | 101    |  95    |     132.1 |     126.4 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  19.72  |  11.3    | 191.6   |  218.9  |      0.1424   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  28.95  | -20.45   | 165.8   |  120.2  |     -0.2751   | hit       | 165    | 120    |     124.8 |     127.5 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |   8.81  |  -1.213  | 307.7   |  291.9  |     -0.0512   | hit       | 295    | 291    |     133.5 |     129.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   5.855 |   0.6154 | 161.3   |  165.6  |      0.02652  | hit       | 148    | 165    |     143.7 |     133.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  12.91  |   4.124  | 328.1   |  310.3  |     -0.05441  | hit       | 314    | 310    |     155.7 |     150.7 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   6.923 |   0.3984 | 138     |  143.6  |      0.04073  | hit       | 124    | 143    |     145.5 |     134.7 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  15.07  |  10.98   | 260.3   |  269.8  |      0.03648  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  18.17  | -10.87   | 116.4   |  101.2  |     -0.1312   | hit       | 106    | 101    |     172   |     155.3 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  11.13  |  -3.753  | 222.1   |  203.2  |     -0.0851   | hit       | 217    | 203    |     160.5 |     158   |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  12.13  |   1.882  | 259.5   |  250.5  |     -0.03487  | hit       | 259    | 250    |     157.3 |     157.6 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  26.06  | -18.22   | 179.9   |  134.4  |     -0.2531   | hit       | 156    | 134    |     165.8 |     156.3 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  16.14  |   0.9253 | 346.1   |  309.6  |     -0.1054   | hit       | 332    | 309    |     156.9 |     158   |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  19.53  |   8.385  | 407.7   |  380.9  |     -0.06574  | hit       | 401    | 380    |     154.9 |     158.3 |
