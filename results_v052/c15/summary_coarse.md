# Development baseline: variant `c15`, resolution `coarse`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-H2     |         1 |         2 |       17.9 |         1 |           0.0666 |        0.198  |     0 |     nan    |     nan      |        nan   |        0 |       0 |   0.896 |   0.444 | 0.67  |
|      1 | NBS-LH2    |         1 |         4 |       45.8 |         1 |           0.0547 |        0.0637 |     2 |       2.88 |       0.0437 |         44   |        0 |       0 |   2.29  |   0.365 | 1.33  |
|      1 | NBS-LH2sub |         5 |        20 |       29.8 |         5 |           0.0444 |        0.0898 |    12 |       3.31 |       0.0482 |         42.1 |        0 |       0 |   1.49  |   0.296 | 0.894 |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0366 |        0.063  |     0 |     nan    |     nan      |        nan   |        0 |       0 | nan     |   0.244 | 0.244 |
|      2 | GRC-H2     |         7 |        14 |       86   |         7 |           0.391  |        0.411  |     0 |     nan    |     nan      |        nan   |        0 |       0 |   4.3   |   2.61  | 3.46  |
|      1 | TIER 1     |        10 |        26 |       31.2 |       nan |           0.0506 |        0.104  |   nan |       3.09 |       0.0459 |         43.1 |        0 |       0 |   1.56  |   0.337 | 0.784 |
|      2 | TIER 2     |         7 |        14 |       86   |       nan |           0.391  |        0.411  |   nan |     nan    |     nan      |        nan   |        0 |       0 |   4.3   |   2.61  | 3.46  |

## Runs

| dataset    |   tier | case        | run                            | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__coarse                | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__coarse                 | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__coarse              | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__coarse              | not run  |  20 | 0.1  |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__coarse         | ok       |  15 | 0.5  |     5.874 |   128   |           0 |                 1 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__coarse         | ok       |  15 | 2    |     2.145 |   400   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__coarse         | ok       |  15 | 2    |     2.034 |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__coarse         | ok       |  15 | 2    |     3.246 |   208   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__coarse      | ok       |  15 | 0.5  |     2.596 |   150   |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__coarse      | ok       |  15 | 0.5  |     6.576 |   120   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__coarse      | ok       |  15 | 0.5  |     5.739 |   104   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__coarse      | ok       |  15 | 0.5  |     4.903 |    70   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__coarse      | ok       |  15 | 0.5  |     5.473 |    45   |           0 |                 2 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__coarse       | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__coarse      | not run  |  14 | 0.25 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__coarse             | ok       |  12 | 0.1  |     3.608 |    39.4 |           0 |                 0 |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__coarse             | ok       |  12 | 0.1  |     3.372 |    21.5 |           0 |                 0 |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__coarse             | ok       |  12 | 0.1  |     2.865 |    32.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__coarse             | ok       |  12 | 0.1  |     2.849 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__coarse             | ok       |  12 | 0.1  |     2.2   |    26.1 |           0 |                 0 |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__coarse            | ok       |  12 | 0.1  |     2.948 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__coarse            | ok       |  12 | 0.1  |     2.371 |    32.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__coarse            | ok       |  12 | 0.1  |     3.034 |    29.8 |           0 |                 0 |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__coarse | not run  |  12 | 0.1  |   nan     |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset    | case   | station   |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:-------|:----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2    | fig02  | s1        |  6.1   | True    |  28.65  |   23.11  |  26.14  |  24.38  |     -0.06751  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02  | s2        | 24.4   | True    |  25.25  |    8.593 |  42.94  |  43.58  |      0.01482  | hit       |  35.5  | nan    |     122.6 |    nan    |
|      1 | NBS-LH2    | fig02  | s3        | 43     | True    |  39.08  |  -36.56  |  65.56  |  57.85  |     -0.1177   | hit       |  58.5  |  55.5  |     130.6 |    115.6  |
|      1 | NBS-LH2    | fig02  | s4        | 60.35  | True    |  90.21  |  -79.41  |  65.85  |  62.25  |     -0.05473  | hit       |  64.5  |  61.75 |     195   |    122.1  |
|      1 | NBS-LN2    | fig10  | s1        |  6.1   | False   |  16.14  |   -6.694 |  84.49  |  85.03  |      0.006291 | hit       |  81    | nan    |     131.8 |    nan    |
|      1 | NBS-LN2    | fig10  | s2        | 24.4   | False   |  44.31  |   28.32  | 178.9   | 172.1   |     -0.0379   | hit       | nan    | 168.9  |     nan   |    125.8  |
|      1 | NBS-LN2    | fig10  | s3        | 43     | False   |  56.84  |   35.45  | 223.2   | 243.5   |      0.09111  | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10  | s4        | 60.35  | False   |  46.82  |   26.6   | nan     | 268.9   |    nan        | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11  | s1        |  6.1   | False   |  15.68  |   -9.568 |  79.31  |  70.85  |     -0.1067   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s2        | 24.4   | False   |  70.48  |   64.89  | 128.2   | 141.1   |      0.1006   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s3        | 43     | False   |  63.44  |   50.09  | nan     | 194.8   |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11  | s4        | 60.35  | False   |  52.94  |   25.55  | 199.6   | 214.5   |      0.07481  | hit       | 192.7  | 213.1  |     231.2 |    201    |
|      1 | NBS-LN2    | fig12  | s1        |  6.1   | False   |  10.4   |   -3.388 |  44.54  |  41.42  |     -0.0702   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12  | s2        | 24.4   | False   |  41.64  |   28.3   |  74.36  |  81.75  |      0.09927  | hit       | nan    |  81.12 |     nan   |    129.6  |
|      1 | NBS-LN2    | fig12  | s3        | 43     | False   |  18.33  |    7.842 | 115.7   | 114.9   |     -0.006174 | hit       | 102    | 107    |     166.1 |    222.8  |
|      1 | NBS-LN2    | fig12  | s4        | 60.35  | False   |  21.42  |   -5.077 | 119.1   | 123.5   |      0.03657  | hit       | 113.3  | 122.9  |     283.5 |    259    |
|      1 | NBS-LH2sub | fig03  | s1        |  6.1   | True    |  25.37  |   21.32  |  39.44  |  49.7   |      0.2599   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig03  | s2        | 24.4   | True    |   9.095 |   -1.811 |  94.9   |  91.04  |     -0.04071  | hit       | nan    |  91    |     nan   |    116.1  |
|      1 | NBS-LH2sub | fig03  | s3        | 43     | True    |  26.95  |  -16.84  | 129.7   | 122.2   |     -0.05773  | hit       | 125.8  | 116.5  |     130.6 |    173    |
|      1 | NBS-LH2sub | fig03  | s4        | 60.35  | True    |  39.85  |  -20.69  | 139.5   | 132     |     -0.0534   | hit       | 137.2  | 131.5  |     212.8 |    213.3  |
|      1 | NBS-LH2sub | fig04  | s1        |  6.1   | True    |  28.48  |   21.16  |  21.83  |  28.13  |      0.2887   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04  | s2        | 24.4   | True    |  24.37  |   11.69  |  49.43  |  51.53  |      0.04266  | hit       |  42.75 |  51.25 |     203.1 |    118.4  |
|      1 | NBS-LH2sub | fig04  | s3        | 43     | True    |   8.747 |   -5.14  |  71.95  |  68.74  |     -0.04469  | hit       |  68.5  |  66    |     235.4 |    193.4  |
|      1 | NBS-LH2sub | fig04  | s4        | 60.35  | True    |  23.31  |  -13.59  |  72.56  |  74.36  |      0.02471  | hit       |  69.75 |  69.5  |     248.8 |    216.8  |
|      1 | NBS-LH2sub | fig05  | s1        |  6.1   | True    |  24.4   |   19.28  |  18.65  |  20.97  |      0.1244   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05  | s2        | 24.4   | True    |  17.81  |  -11.7   |  39.78  |  38.1   |     -0.0422   | hit       | nan    |  37.75 |     nan   |     70.05 |
|      1 | NBS-LH2sub | fig05  | s3        | 43     | True    |  58.7   |  -52.85  |  56.57  |  50.63  |     -0.105    | hit       |  52.25 |  48.5  |     129.4 |    109.1  |
|      1 | NBS-LH2sub | fig05  | s4        | 60.35  | True    | 110.2   | -100.4   |  58.67  |  54.71  |     -0.06754  | hit       |  57.5  |  54    |     224.2 |    144    |
|      1 | NBS-LH2sub | fig06  | s1        |  6.1   | True    |  26.4   |    3.334 |  12.99  |  15.18  |      0.1688   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06  | s2        | 24.4   | True    |  28.97  |    3.389 |  26.56  |  27.96  |      0.05274  | hit       | nan    |  27.5  |     nan   |     86.36 |
|      1 | NBS-LH2sub | fig06  | s3        | 43     | True    |  25.13  |   -9.869 |  39.07  |  37.38  |     -0.04318  | hit       |  33.5  |  36    |     224   |    133.7  |
|      1 | NBS-LH2sub | fig06  | s4        | 60.35  | True    |  44.95  |   -4.278 |  38.88  |  40.62  |      0.04472  | hit       |  37.5  |  38.75 |     234.2 |    178.1  |
|      1 | NBS-LH2sub | fig07  | s1        |  6.1   | True    |  19.02  |    6.79  |   8.463 |   9.893 |      0.1689   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07  | s2        | 24.4   | True    |  18.7   |    3.321 |  16.94  |  18.4   |      0.08628  | hit       |  15.5  |  17.75 |     132.4 |    133.7  |
|      1 | NBS-LH2sub | fig07  | s3        | 43     | True    |  15.1   |  -10.21  |  25.64  |  24.52  |     -0.04373  | hit       |  22.5  |  22.75 |     228   |    198.2  |
|      1 | NBS-LH2sub | fig07  | s4        | 60.35  | True    |  21.02  |  -15.13  |  25.87  |  26.82  |      0.03683  | hit       |  22.5  |  22.5  |     271.2 |    245.2  |
|      2 | GRC-H2     | 1b     | SD17      |  0.371 | True    |  92.87  |  -84.15  |  26.82  |  13.82  |     -0.4847   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 1b     | SD18      |  1.286 | True    | 118.2   | -106.2   |  29.44  |  10.81  |     -0.6328   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD17      |  0.371 | True    |  17.27  |   14.18  |  10.91  |  14.27  |      0.3074   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | GRC-H2     | 3b     | SD18      |  1.286 | True    |  18.56  |  -16.46  |  13.37  |  12.2   |     -0.08764  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD17      |  0.371 | True    |  83.87  |  -76.19  |  10.81  |   8.137 |     -0.2474   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 6b     | SD18      |  1.286 | True    |  94.25  |  -85.26  |  13.79  |   7.235 |     -0.4755   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD17      |  0.371 | True    |  48.29  |  -39.34  |   9.336 |   8.936 |     -0.04288  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 7b     | SD18      |  1.286 | True    | 101.9   |  -89.86  |  12.18  |   4.015 |     -0.6703   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD17      |  0.371 | True    |  63.12  |  -52.47  |   5.532 |   5.526 |     -0.001026 | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 8b     | SD18      |  1.286 | True    |  88.2   |  -77.79  |   7.106 |   3.283 |     -0.538    | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD17      |  0.371 | True    |  90.42  |  -82.35  |  14.73  |   8.893 |     -0.3963   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 12b    | SD18      |  1.286 | True    | 107     |  -95.61  |  17.84  |   7.585 |     -0.5748   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD17      |  0.371 | True    |  61.48  |  -52.91  |   6.952 |   6.533 |     -0.06033  | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 15b    | SD18      |  1.286 | True    |  74.97  |  -52.3   |   9.451 |   3.333 |     -0.6474   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD17      |  0.371 | True    |  77.28  |  -71.31  |  17.25  |  10.62  |     -0.3842   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | GRC-H2     | 16b    | SD18      |  1.286 | True    | 102.6   |  -91.06  |  21.19  |   8.537 |     -0.5972   | hit       | nan    | nan    |     nan   |    nan    |
