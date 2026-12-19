# Development baseline: variant `c16n3:C_r=0.28,K0=10,m=1`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |      15.1  |         3 |           0.0844 |        0.0956 |     4 |      13.8  |       0.0621 |        10    |        0 |       0 |   0.757 |   0.562 | 0.66  |
|      1 | UF        |        10 |        20 |      12.5  |         4 |           0.107  |        0.166  |     2 |       0.75 |       0.031  |        14.1  |        0 |       4 |   0.626 |   0.712 | 0.669 |
|      2 | Darr      |         2 |         4 |       8.38 |         2 |           0.0536 |        0.0477 |     1 |       0.5  |       0.0276 |         6.29 |        0 |       0 |   0.419 |   0.358 | 0.388 |
|      2 | F2        |         1 |         1 |      12.3  |         1 |           0.0382 |        0.0382 |     1 |       0.75 |       0.0547 |        11.4  |        0 |       0 |   0.615 |   0.255 | 0.435 |
|      2 | KAIST     |         6 |        14 |      14    |         6 |           0.0726 |        0.0871 |    11 |      13.7  |       0.0425 |         9.17 |        0 |       0 |   0.7   |   0.484 | 0.592 |
|      1 | TIER 1    |        13 |        27 |      13.8  |       nan |           0.0956 |        0.131  |   nan |       7.25 |       0.0465 |        12.1  |        0 |       4 |   0.692 |   0.637 | 0.664 |
|      2 | TIER 2    |         9 |        19 |      11.6  |       nan |           0.0548 |        0.0577 |   nan |       4.98 |       0.0416 |         8.97 |        0 |       0 |   0.578 |   0.365 | 0.472 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     5.766 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.157 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.572 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.293 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.125 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     6.05  |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     6.857 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     5.927 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     6.12  |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     4.719 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     6.515 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     6.462 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     6.36  |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |   nan     |  nan    |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    39.91  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    41.72  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    28.66  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    37.51  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    46.48  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    48.18  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    45.59  |  340.5  |           0 |                 1 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    41.54  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    56.55  |  590.2  |           0 |                 0 |         |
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

|   tier | dataset   | case       | station   |     z | local   |   rms_K |     bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|------:|:--------|--------:|-----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF        | c1         | up        | 0.149 | True    |   6.656 |  -3.743    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c1         | dn        | 0.401 | True    |  13.52  |  -9.74     | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | up        | 0.149 | True    |   2.367 |   2.09     | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c2         | dn        | 0.401 | True    |   6.332 |  -3.553    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | up        | 0.149 | True    |  12.54  | -11.44     | nan     |   28.33 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c3         | dn        | 0.401 | True    |  20.82  | -16        | nan     |   28.44 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | up        | 0.149 | True    |   4.552 |  -2.517    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c4         | dn        | 0.401 | True    |   8.911 |  -6.309    | nan     |  nan    |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | up        | 0.149 | True    |  38.31  | -35.62     | nan     |   25.1  |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c5         | dn        | 0.401 | True    |  39.19  | -35.23     | nan     |   26.14 |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c6         | up        | 0.149 | True    |   9.672 |   0.1653   | nan     |   29.61 |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF        | c6         | dn        | 0.401 | True    |   8.956 |  -7.125    | nan     |   30.09 |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c7         | up        | 0.149 | True    |   7.621 |  -6.012    |  21.82  |   19.15 |     -0.1222   | hit       |  18.5  |  18.75 |     136.8 |     122.9 |
|      1 | UF        | c7         | dn        | 0.401 | True    |  12.98  |  -7.969    |  24.19  |   20.14 |     -0.1676   | hit       |  21.25 |  20    |     132.3 |     117.9 |
|      1 | UF        | c8         | up        | 0.149 | True    |   4.42  |  -0.2837   |  18.94  |   18.8  |     -0.007024 | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF        | c8         | dn        | 0.401 | True    |   6.853 |  -3.784    |  20.81  |   19.66 |     -0.05513  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c9         | up        | 0.149 | True    |   8.058 |   0.8482   |  16.78  |   17.45 |      0.04001  | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF        | c9         | dn        | 0.401 | True    |   4.802 |   1.628    |  17.77  |   18.61 |      0.0474   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF        | c10        | up        | 0.149 | True    |  23.22  |  19.5      |   8.405 |   14.57 |      0.7331   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF        | c10        | dn        | 0.401 | True    |  10.56  |   6.183    |  12.98  |   15.02 |      0.1573   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2        | F2         | exit      | 0.61  | True    |  12.3   |  -8.596    |  13.71  |   14.24 |      0.0382   | hit       |  13.25 |  14    |     137.9 |     126.5 |
|      2 | Darr      | t31        | up        | 0.149 | True    |   9.624 |  -9.084    |  17.11  |   16.55 |     -0.03319  | hit       |  16.9  |  16.4  |     131.3 |     125   |
|      2 | Darr      | t31        | dn        | 0.401 | True    |   7.088 |  -4.342    |  18.1   |   18.6  |      0.02787  | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr      | t40        | up        | 0.149 | True    |   8.477 |  -4.762    |  15.47  |   16.25 |      0.05036  | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr      | t40        | dn        | 0.401 | True    |   8.322 |  -0.006272 |  16.78  |   18.11 |      0.07939  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | KAIST     | LN2_case6  | A         | 1     | True    |  16.92  | -12.07     | 131.4   |  111.5  |     -0.1517   | hit       | 129    | 111    |     127.4 |     119   |
|      1 | KAIST     | LN2_case6  | B         | 6.5   | True    |   9.962 |   3.369    | 218.9   |  238.8  |      0.09107  | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST     | LAr_case12 | A         | 1     | True    |  17.88  |  10.94     | 125     |  154.7  |      0.2377   | hit       | 117    | 147    |     151.4 |     149   |
|      1 | KAIST     | LAr_case12 | B         | 6.5   | True    |  17.5   |   9.359    | 249.4   |  276.3  |      0.1078   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1     | True    |  15.7   | -11.7      |  81.43  |   81.9  |      0.005744 | hit       |  76    |  82    |     168   |     149.8 |
|      1 | KAIST     | LOX_case1  | C2        | 5     | True    |  16.36  |  -4.249    | 130.5   |  127.8  |     -0.02067  | hit       | 129    | 128    |     161   |     149.9 |
|      1 | KAIST     | LOX_case1  | B         | 6.5   | True    |  11.7   |   7.831    | 152.8   |  161.1  |      0.05416  | hit       | 150    | nan    |     162.9 |     nan   |
|      2 | KAIST     | LN2_case4  | A         | 1     | True    |   6.589 |  -5.281    | 105.5   |  104.7  |     -0.00751  | hit       | 101    | 104.5  |     132.1 |     119.6 |
|      2 | KAIST     | LN2_case4  | B         | 6.5   | True    |  15.19  |   4.441    | 191.6   |  225.4  |      0.1761   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST     | LN2_case13 | A         | 1     | True    |  25.31  | -18.03     | 165.8   |  132.2  |     -0.2031   | hit       | 165    | 132    |     124.8 |     120.6 |
|      2 | KAIST     | LN2_case13 | B         | 6.5   | True    |  11.27  |  -3.56     | 307.7   |  288.2  |     -0.06334  | hit       | 295    | 288    |     133.5 |     125.7 |
|      2 | KAIST     | LAr_case4  | A         | 1     | True    |  10.71  |   4.198    | 161.3   |  180.2  |      0.1168   | hit       | 148    | 180    |     143.7 |     125.7 |
|      2 | KAIST     | LAr_case4  | B         | 6.5   | True    |   9.098 |   5.557    | 328.1   |  326    |     -0.006534 | hit       | 314    | 326    |     155.7 |     150.3 |
|      2 | KAIST     | LAr_case10 | A         | 1     | True    |  11.01  |   3.744    | 138     |  155.5  |      0.1267   | hit       | 124    | nan    |     145.5 |     nan   |
|      2 | KAIST     | LAr_case10 | B         | 6.5   | True    |  12.53  |   7.55     | 260.3   |  283.2  |      0.08797  | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST     | LOX_case5  | A         | 1     | True    |  15.14  |  -8.786    | 116.4   |  112.9  |     -0.03066  | hit       | 106    | 112    |     172   |     149.8 |
|      2 | KAIST     | LOX_case5  | C2        | 5     | True    |   9.076 |  -4.251    | 222.1   |  215.3  |     -0.03079  | hit       | 217    | 215    |     160.5 |     153.7 |
|      2 | KAIST     | LOX_case5  | B         | 6.5   | True    |  15.05  |  -1.375    | 259.5   |  245.7  |     -0.05336  | hit       | 259    | 245    |     157.3 |     153.3 |
|      2 | KAIST     | LOX_case12 | A         | 1     | True    |  21.62  | -15.48     | 179.9   |  150.4  |     -0.1642   | hit       | 156    | 150    |     165.8 |     149.8 |
|      2 | KAIST     | LOX_case12 | C2        | 5     | True    |  15.84  |  -0.2912   | 346.1   |  310.3  |     -0.1035   | hit       | 332    | 310    |     156.9 |     155.5 |
|      2 | KAIST     | LOX_case12 | B         | 6.5   | True    |  17.6   |   8.552    | 407.7   |  388.1  |     -0.04822  | hit       | 401    | 388    |     154.9 |     152.2 |
