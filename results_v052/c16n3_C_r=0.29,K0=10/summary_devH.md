# Development baseline: variant `c16n3:C_r=0.29,K0=10`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       15.4 |         3 |           0.0481 |        0.086  |     5 |     12     |       0.0535 |         9    |        0 |       0 |   0.768 |   0.321 | 0.545 |
|      1 | UF        |        10 |        20 |       15   |         4 |           0.108  |        0.165  |     4 |      1.5   |       0.0686 |         8.66 |        0 |       6 |   0.75  |   0.717 | 0.733 |
|      2 | Darr      |         2 |         4 |        8.7 |         2 |           0.0241 |        0.0349 |     3 |      0.667 |       0.0368 |         2.59 |        0 |       0 |   0.435 |   0.16  | 0.298 |
|      2 | F2        |         1 |         1 |       13.9 |         1 |           0.0388 |        0.0388 |     1 |      0.25  |       0.0182 |         8.2  |        0 |       0 |   0.695 |   0.259 | 0.477 |
|      2 | KAIST     |         6 |        14 |       15   |         6 |           0.0688 |        0.0996 |    12 |     15.8   |       0.0493 |         6.24 |        0 |       0 |   0.752 |   0.459 | 0.605 |
|      1 | TIER 1    |        13 |        27 |       15.2 |       nan |           0.0778 |        0.125  |   nan |      6.75  |       0.061  |         8.83 |        0 |       6 |   0.759 |   0.519 | 0.639 |
|      2 | TIER 2    |         9 |        19 |       12.5 |       nan |           0.0439 |        0.0578 |   nan |      5.57  |       0.0348 |         5.68 |        0 |       0 |   0.627 |   0.293 | 0.46  |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.71  |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.188 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.241 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.257 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.028 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     5.873 |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     6.745 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     5.913 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     6.115 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     4.628 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     6.504 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     6.352 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     6.302 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    39.05  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    41.55  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    27.94  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    35.96  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    47.35  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    47.23  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    41.53  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    41.37  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    57.54  |  590.2  |           0 |                 0 |         |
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
|      1 | UF        | c1         | up        | 0.149 | True    |   8.061 |  -5.121  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  15.03  | -11.1    | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   1.305 |   0.3075 | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   8.093 |  -5.404  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  20.18  | -16.36   | nan     |   26.38 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  28.49  | -20.97   | nan     |   26.47 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   6.186 |  -4.214  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |  10.72  |  -8.012  | nan     |  nan    |   nan         | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  45.41  | -40.52   | nan     |   23.29 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  44.31  | -39      | nan     |   24.31 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |  10.48  |  -4.366  | nan     |   27.45 |   nan         | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |  15.77  | -11.59   | nan     |   27.93 |   nan         | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |  12.81  |  -9.343  |  21.82  |   17.59 |    -0.1938    | hit       |  18.5  |  17.25 |     136.8 |     128   |
|      1 | UF        | c7         | dn        | 0.401 | True    |  17.81  | -11.41   |  24.19  |   18.6  |    -0.2309    | hit       |  21.25 |  18.25 |     132.3 |     125.7 |
|      1 | UF        | c8         | up        | 0.149 | True    |   4.958 |  -3.831  |  18.94  |   17.48 |    -0.07709   | hit       |  17.25 |  17.25 |     126.2 |     129.8 |
|      1 | UF        | c8         | dn        | 0.401 | True    |  12.37  |  -7.465  |  20.81  |   18.34 |    -0.1184    | hit       | nan    |  17.75 |     nan   |     124.8 |
|      1 | UF        | c9         | up        | 0.149 | True    |   6.723 |  -2.7    |  16.78  |   16.15 |    -0.03768   | hit       |  14.25 |  16    |     142.4 |     126.8 |
|      1 | UF        | c9         | dn        | 0.401 | True    |   3.988 |  -2.103  |  17.77  |   17.3  |    -0.02618   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  20.34  |  15.47   |   8.405 |   13.26 |     0.5781    | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |   6.937 |   2.621  |  12.98  |   13.69 |     0.0548    | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  13.9   | -11.59   |  13.71  |   13.18 |    -0.03879   | hit       |  13.25 |  13    |     137.9 |     129.7 |
|      2 | Darr      | t31        | up        | 0.149 | True    |  13.27  | -11.46   |  17.11  |   15.66 |    -0.08491   | hit       |  16.9  |  15.4  |     131.3 |     127.6 |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   7.881 |  -7.382  |  18.1   |   17.54 |    -0.03079   | hit       |  17.65 |  17.15 |     129.1 |     128.5 |
|      2 | Darr      | t40        | up        | 0.149 | True    |   7.978 |  -7.344  |  15.47  |   15.37 |    -0.006647  | hit       |  15.15 |  15.15 |     130.3 |     126.8 |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   5.657 |  -3.273  |  16.78  |   17.07 |     0.01734   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  19.54  | -13.82   | 131.4   |  104    |    -0.2086    | hit       | 129    | 104    |     127.4 |     125.8 |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |  11.37  |   5.493  | 218.9   |  229.9  |     0.05064   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  15.11  |   8.87   | 125     |  147.5  |     0.1797    | hit       | 117    | 147    |     151.4 |     128.9 |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  19.16  |  12.58   | 249.4   |  267.9  |     0.07448   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  16.93  | -14.04   |  81.43  |   75.87 |    -0.06836   | hit       |  76    |  75    |     168   |     156   |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  13.02  |  -1.215  | 130.5   |  130.6  |     0.0006944 | hit       | 129    | 130    |     161   |     157.2 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  12.42  |   9.493  | 152.8   |  155.7  |     0.01928   | hit       | 150    | 153    |     162.9 |     157.7 |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |   9.843 |  -7.253  | 105.5   |   97.64 |    -0.0746    | hit       | 101    |  97.5  |     132.1 |     126.3 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  19.29  |  10.38   | 191.6   |  222.2  |     0.1595    | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  27.77  | -19.61   | 165.8   |  123.3  |    -0.2567    | hit       | 165    | 123    |     124.8 |     127.6 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |  11.55  |  -2.907  | 307.7   |  286.7  |    -0.06817   | hit       | 295    | 286    |     133.5 |     129.5 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |   7.569 |   2.124  | 161.3   |  170.4  |     0.05594   | hit       | 148    | 170    |     143.7 |     132.5 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |  11.98  |   4.912  | 328.1   |  312.8  |    -0.04667   | hit       | 314    | 312    |     155.7 |     151.1 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |   8.988 |   1.918  | 138     |  147.6  |     0.06929   | hit       | 124    | 147    |     145.5 |     133.1 |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  14.15  |   9.995  | 260.3   |  270.8  |     0.04036   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  16.64  | -10.04   | 116.4   |  104.3  |    -0.1042    | hit       | 106    | 104    |     172   |     155.3 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |  10.29  |  -3.862  | 222.1   |  204.8  |    -0.07802   | hit       | 217    | 205    |     160.5 |     157.7 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  11.59  |   1.734  | 259.5   |  251.3  |    -0.03169   | hit       | 259    | 251    |     157.3 |     157.5 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  24.55  | -17.27   | 179.9   |  138.6  |    -0.2294    | hit       | 156    | 138    |     165.8 |     156.2 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  16.8   |   0.1787 | 346.1   |  306.8  |    -0.1136    | hit       | 332    | 306    |     156.9 |     158.1 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  19.47  |   8.097  | 407.7   |  380.5  |    -0.06671   | hit       | 401    | 379    |     154.9 |     158.5 |
