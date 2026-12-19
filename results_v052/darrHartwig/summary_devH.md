# Development baseline: variant `darrHartwig`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       18   |         1 |           0.194  |        0.108  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    0.9  |  1.3    | 1.1   |
|      1 | KAIST      |         3 |         7 |       69.3 |         3 |           1      |        1      |     0 |     nan    |     nan      |        nan   |        7 |       0 |    3.46 |  6.67   | 5.07  |
|      1 | NBS-LH2    |         1 |         4 |       36.9 |         1 |           0.0106 |        0.0797 |     3 |       1.42 |       0.0215 |         27.5 |        0 |       0 |    1.84 |  0.0707 | 0.957 |
|      1 | NBS-LH2sub |         5 |        20 |       33.2 |         5 |           0.053  |        0.0585 |    11 |       1.89 |       0.0339 |         36.1 |        0 |       0 |    1.66 |  0.353  | 1.01  |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0695 |        0.224  |     0 |     nan    |     nan      |        nan   |        0 |       2 |  nan    |  0.463  | 0.463 |
|      1 | UF         |        10 |        20 |       44.3 |         4 |           0.654  |        0.636  |     0 |     nan    |     nan      |        nan   |        0 |       4 |    2.22 |  4.36   | 3.29  |
|      2 | Darr       |         2 |         4 |       60.2 |         2 |           0.503  |        0.501  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    3.01 |  3.35   | 3.18  |
|      2 | F2         |         1 |         1 |       66.7 |         1 |           0.706  |        0.706  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    3.34 |  4.71   | 4.02  |
|      2 | KAIST      |         6 |        14 |       69.9 |         6 |           1      |        1      |     0 |     nan    |     nan      |        nan   |       14 |       0 |    3.5  |  6.67   | 5.08  |
|      1 | TIER 1     |        23 |        53 |       40.3 |       nan |           0.33   |        0.351  |   nan |       1.65 |       0.0277 |         31.8 |        7 |       6 |    2.02 |  2.2    | 1.98  |
|      2 | TIER 2     |         9 |        19 |       65.6 |       nan |           0.736  |        0.736  |   nan |     nan    |     nan      |        nan   |       14 |       0 |    3.28 |  4.91   | 4.1   |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     3.94  |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     3.44  |   26.85 |           0 |                 1 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     6.445 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     2.95  |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |    11.23  |   32.25 |           0 |                 2 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |    18.34  |   39.95 |           0 |                 5 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |    12.64  |   36.65 |           0 |                 3 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     3.828 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     3.761 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     3.023 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     4.557 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     2.185 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     2.164 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |    12.36  |  128    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |    24.76  |  400    |           2 |                 2 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |     4.862 |  384    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |    48.63  |  208    |           0 |                 7 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    13.48  |  150    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |    22.83  |  120    |           0 |                 2 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |    14.54  |  104    |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |    25.52  |   70    |           0 |                 3 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |    24.24  |   45    |           0 |                 3 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    13.6   |  291.2  |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    12.39  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |     9.342 |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    14.06  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    16.48  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    15.51  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    12.36  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    13.87  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    19.22  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    18.64  |  150    |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |      z | local   |   rms_K |      bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|-------:|:--------|--------:|------------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF         | c1          | up         |  0.149 | True    |  10.26  |   -6.655    | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c1          | dn         |  0.401 | True    |   4.135 |   -0.001665 | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c2          | up         |  0.149 | True    |  19.9   |  -18.63     | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c2          | dn         |  0.401 | True    |   7.753 |   -6.63     | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c3          | up         |  0.149 | True    |  30.6   |  -28.04     | nan     |  29.98  |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c3          | dn         |  0.401 | True    |  21.94  |  -18.9      | nan     |  37.5   |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c4          | up         |  0.149 | True    |  41.03  |  -35.95     | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c4          | dn         |  0.401 | True    |  32.95  |  -27.46     | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c5          | up         |  0.149 | True    |  83.23  |  -75.82     | nan     |  17.08  |    nan        | false     | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c5          | dn         |  0.401 | True    |  74.8   |  -65.61     | nan     |  20.56  |    nan        | false     | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c6          | up         |  0.149 | True    |  52.51  |  -46.74     | nan     |  16.58  |    nan        | false     |  23.25 | nan    |     149.1 |    nan    |
|      1 | UF         | c6          | dn         |  0.401 | True    |  51.1   |  -46.8      | nan     |  20.31  |    nan        | false     | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c7          | up         |  0.149 | True    |  56.26  |  -46.14     |  21.82  |   7.292 |     -0.6657   | hit       |  18.5  | nan    |     136.8 |    nan    |
|      1 | UF         | c7          | dn         |  0.401 | True    |  59.23  |  -50.35     |  24.19  |   7.827 |     -0.6764   | hit       |  21.25 | nan    |     132.3 |    nan    |
|      1 | UF         | c8          | up         |  0.149 | True    |  57.53  |  -48.8      |  18.94  |   7.802 |     -0.588    | hit       |  17.25 | nan    |     126.2 |    nan    |
|      1 | UF         | c8          | dn         |  0.401 | True    |  61.37  |  -54.45     |  20.81  |   8.357 |     -0.5983   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c9          | up         |  0.149 | True    |  59.98  |  -48.42     |  16.78  |   5.987 |     -0.6432   | hit       |  14.25 | nan    |     142.4 |    nan    |
|      1 | UF         | c9          | dn         |  0.401 | True    |  62.53  |  -52.35     |  17.77  |   6.475 |     -0.6356   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | UF         | c10         | up         |  0.149 | True    |  44.52  |  -35.04     |   8.405 |   3.529 |     -0.5801   | hit       |   8    | nan    |     143.4 |    nan    |
|      1 | UF         | c10         | dn         |  0.401 | True    |  55.25  |  -49.61     |  12.98  |   3.837 |     -0.7043   | hit       | nan    | nan    |     nan   |    nan    |
|      2 | F2         | F2          | exit       |  0.61  | True    |  66.72  |  -54.56     |  13.71  |   4.029 |     -0.7062   | hit       |  13.25 | nan    |     137.9 |    nan    |
|      2 | Darr       | t31         | up         |  0.149 | True    |  59.31  |  -49.67     |  17.11  |   8.425 |     -0.5077   | hit       |  16.9  | nan    |     131.3 |    nan    |
|      2 | Darr       | t31         | dn         |  0.401 | True    |  61.76  |  -52.53     |  18.1   |   8.921 |     -0.507    | hit       |  17.65 | nan    |     129.1 |    nan    |
|      2 | Darr       | t40         | up         |  0.149 | True    |  59.21  |  -49.56     |  15.47  |   7.862 |     -0.4918   | hit       |  15.15 | nan    |     130.3 |    nan    |
|      2 | Darr       | t40         | dn         |  0.401 | True    |  60.41  |  -51.95     |  16.78  |   8.403 |     -0.4992   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02       | s1         |  6.1   | True    |  42.35  |   30.97     |  26.14  |  21.58  |     -0.1746   | hit       | nan    |  20.75 |     nan   |     79.42 |
|      1 | NBS-LH2    | fig02       | s2         | 24.4   | True    |  41.73  |   20.31     |  42.94  |  44.37  |      0.03335  | hit       |  35.5  |  39.25 |     122.6 |    155.2  |
|      1 | NBS-LH2    | fig02       | s3         | 43     | True    |  23.29  |  -20.52     |  65.56  |  59     |     -0.1002   | hit       |  58.5  |  58    |     130.6 |    141.4  |
|      1 | NBS-LH2    | fig02       | s4         | 60.35  | True    |  40.06  |  -36.22     |  65.85  |  65.15  |     -0.0106   | hit       |  64.5  |  64.5  |     195   |    155.7  |
|      1 | NBS-LN2    | fig10       | s1         |  6.1   | False   |  46.57  |  -36.41     |  84.49  |  51.79  |     -0.3871   | hit       |  81    |  23.1  |     131.8 |    186.4  |
|      1 | NBS-LN2    | fig10       | s2         | 24.4   | False   |  41.45  |  -35.44     | 178.9   | 116.9   |     -0.3467   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig10       | s3         | 43     | False   |  73.28  |  -69.09     | 223.2   | 169.1   |     -0.2422   | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10       | s4         | 60.35  | False   | 132.5   | -124.1      | nan     | 185.3   |    nan        | false     | 236.3  | 177.5  |     215.2 |    149.2  |
|      1 | NBS-LN2    | fig11       | s1         |  6.1   | False   |  43.03  |  -31.45     |  79.31  |  45.1   |     -0.4314   | hit       | nan    |  22.8  |     nan   |    186.8  |
|      1 | NBS-LN2    | fig11       | s2         | 24.4   | False   |  68.74  |  -64.38     | 128.2   |  90.85  |     -0.2916   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s3         | 43     | False   | 123.2   | -116.2      | nan     | 124.6   |    nan        | false     | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s4         | 60.35  | False   | 123.7   |  -88.16     | 199.6   | 141     |     -0.2936   | hit       | 192.7  | nan    |     231.2 |    nan    |
|      1 | NBS-LN2    | fig12       | s1         |  6.1   | False   |   9.138 |   -2.424    |  44.54  |  43.36  |     -0.02649  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12       | s2         | 24.4   | False   |  44.89  |   31.13     |  74.36  |  85.68  |      0.1522   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig12       | s3         | 43     | False   |  25.03  |   11.57     | 115.7   | 115.4   |     -0.002583 | hit       | 102    | 105    |     166.1 |    250.9  |
|      1 | NBS-LN2    | fig12       | s4         | 60.35  | False   |  31.14  |   10.2      | 119.1   | 127.4   |      0.06945  | hit       | 113.3  | 122.9  |     283.5 |    251.3  |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1   | True    |  48.12  |   39.38     |  39.44  |  48.34  |      0.2255   | hit       | nan    |  47.5  |     nan   |     49.45 |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4   | True    |  22.93  |    3.455    |  94.9   |  95.02  |      0.001214 | hit       | nan    |  93.5  |     nan   |    148.1  |
|      1 | NBS-LH2sub | fig03       | s3         | 43     | True    |  19.31  |  -14.92     | 129.7   | 124.8   |     -0.03824  | hit       | 125.8  | 123.5  |     130.6 |    175.8  |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35  | True    |  19.95  |  -12.49     | 139.5   | 136.9   |     -0.01828  | hit       | 137.2  | 136.2  |     212.8 |    192.4  |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1   | True    |  43.08  |   29.42     |  21.83  |  25.41  |      0.164    | hit       | nan    |  24.5  |     nan   |     82.36 |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4   | True    |  36.73  |   15.47     |  49.43  |  52.41  |      0.06039  | hit       |  42.75 |  51.25 |     203.1 |    157.2  |
|      1 | NBS-LH2sub | fig04       | s3         | 43     | True    |  16.79  |   -2.48     |  71.95  |  69.73  |     -0.03095  | hit       |  68.5  |  68.5  |     235.4 |    192.1  |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35  | True    |  31.87  |   -8.167    |  72.56  |  76.95  |      0.06042  | hit       |  69.75 | nan    |     248.8 |    nan    |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1   | True    |  40.33  |   31.33     |  18.65  |  18.71  |      0.003112 | hit       | nan    |  18    |     nan   |     84.66 |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4   | True    |  24.79  |    0.8711   |  39.78  |  38.54  |     -0.03113  | hit       | nan    |  37.75 |     nan   |    129.4  |
|      1 | NBS-LH2sub | fig05       | s3         | 43     | True    |  42.59  |  -39.01     |  56.57  |  51.36  |     -0.09206  | hit       |  52.25 |  50.5  |     129.4 |    149.3  |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35  | True    |  65.65  |  -63.66     |  58.67  |  56.85  |     -0.03101  | hit       |  57.5  |  56.5  |     224.2 |    167.7  |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1   | True    |  30.95  |    3.246    |  12.99  |  12.82  |     -0.01243  | hit       | nan    |  12    |     nan   |     85.68 |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4   | True    |  36.83  |    7.694    |  26.56  |  27.74  |      0.04421  | hit       | nan    |  27    |     nan   |    144.7  |
|      1 | NBS-LH2sub | fig06       | s3         | 43     | True    |  35.78  |    1.46     |  39.07  |  37.7   |     -0.03495  | hit       |  33.5  |  36.75 |     224   |    167.5  |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35  | True    |  71.72  |   24.22     |  38.88  |  42.4   |      0.0904   | hit       |  37.5  |  38.5  |     234.2 |    204.1  |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1   | True    |  19.43  |    1.611    |   8.463 |   7.848 |     -0.07269  | hit       | nan    |   7    |     nan   |     94.85 |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4   | True    |  20.02  |    5.128    |  16.94  |  17.64  |      0.0415   | hit       |  15.5  |  17    |     132.4 |    177.3  |
|      1 | NBS-LH2sub | fig07       | s3         | 43     | True    |  13.67  |   -5.445    |  25.64  |  24.43  |     -0.04692  | hit       |  22.5  |  22.75 |     228   |    219.6  |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35  | True    |  23.55  |   -9.026    |  25.87  |  27.68  |      0.07011  | hit       |  22.5  |  22.25 |     271.2 |    245.4  |
|      1 | KAIST      | LN2_case6   | A          |  1     | True    |  66.39  |   63.66     | 131.4   | nan     |    nan        | miss      | 129    | nan    |     127.4 |    nan    |
|      1 | KAIST      | LN2_case6   | B          |  6.5   | True    |  64.72  |   45.13     | 218.9   | nan     |    nan        | miss      | 217    | nan    |     133.4 |    nan    |
|      1 | KAIST      | LAr_case12  | A          |  1     | True    |  91.96  |   86.62     | 125     | nan     |    nan        | miss      | 117    | nan    |     151.4 |    nan    |
|      1 | KAIST      | LAr_case12  | B          |  6.5   | True    |  62.33  |   44.11     | 249.4   | nan     |    nan        | miss      | 234    | nan    |     153.8 |    nan    |
|      1 | KAIST      | LOX_case1   | A          |  1     | True    |  52.24  |   46.55     |  81.43  | nan     |    nan        | miss      |  76    | nan    |     168   |    nan    |
|      1 | KAIST      | LOX_case1   | C2         |  5     | True    |  83.38  |   71.39     | 130.5   | nan     |    nan        | miss      | 129    | nan    |     161   |    nan    |
|      1 | KAIST      | LOX_case1   | B          |  6.5   | True    |  64.05  |   51.64     | 152.8   | nan     |    nan        | miss      | 150    | nan    |     162.9 |    nan    |
|      2 | KAIST      | LN2_case4   | A          |  1     | True    |  63.8   |   60.76     | 105.5   | nan     |    nan        | miss      | 101    | nan    |     132.1 |    nan    |
|      2 | KAIST      | LN2_case4   | B          |  6.5   | True    |  75.64  |   55.15     | 191.6   | nan     |    nan        | miss      | 189.5  | nan    |     117.9 |    nan    |
|      2 | KAIST      | LN2_case13  | A          |  1     | True    |  73.51  |   68.86     | 165.8   | nan     |    nan        | miss      | 165    | nan    |     124.8 |    nan    |
|      2 | KAIST      | LN2_case13  | B          |  6.5   | True    |  62.5   |   40.06     | 307.7   | nan     |    nan        | miss      | 295    | nan    |     133.5 |    nan    |
|      2 | KAIST      | LAr_case4   | A          |  1     | True    |  93.81  |   86.93     | 161.3   | nan     |    nan        | miss      | 148    | nan    |     143.7 |    nan    |
|      2 | KAIST      | LAr_case4   | B          |  6.5   | True    |  56.39  |   38.25     | 328.1   | nan     |    nan        | miss      | 314    | nan    |     155.7 |    nan    |
|      2 | KAIST      | LAr_case10  | A          |  1     | True    |  85.56  |   78.83     | 138     | nan     |    nan        | miss      | 124    | nan    |     145.5 |    nan    |
|      2 | KAIST      | LAr_case10  | B          |  6.5   | True    |  54.66  |   39.96     | 260.3   | nan     |    nan        | miss      | nan    | nan    |     nan   |    nan    |
|      2 | KAIST      | LOX_case5   | A          |  1     | True    |  68.68  |   64.75     | 116.4   | nan     |    nan        | miss      | 106    | nan    |     172   |    nan    |
|      2 | KAIST      | LOX_case5   | C2         |  5     | True    |  79.57  |   62.91     | 222.1   | nan     |    nan        | miss      | 217    | nan    |     160.5 |    nan    |
|      2 | KAIST      | LOX_case5   | B          |  6.5   | True    |  65.04  |   48.87     | 259.5   | nan     |    nan        | miss      | 259    | nan    |     157.3 |    nan    |
|      2 | KAIST      | LOX_case12  | A          |  1     | True    |  80.91  |   73.24     | 179.9   | nan     |    nan        | miss      | 156    | nan    |     165.8 |    nan    |
|      2 | KAIST      | LOX_case12  | C2         |  5     | True    |  71.68  |   56.22     | 346.1   | nan     |    nan        | miss      | 332    | nan    |     156.9 |    nan    |
|      2 | KAIST      | LOX_case12  | B          |  6.5   | True    |  47.47  |   32.63     | 407.7   | nan     |    nan        | miss      | 401    | nan    |     154.9 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79  | False   |  15.65  |   -2.089    |  26.29  |  27.3   |      0.0387   | hit       |  24.34 | nan    |     187.3 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79  | False   |  15.48  |   -2.046    |  26.45  |  27.3   |      0.03218  | hit       |  24.34 | nan    |     187   |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79  | True    |  15.77  |   -2.25     |  26.7   |  27.3   |      0.02243  | hit       |  24.34 | nan    |     187.7 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11  | False   |  21.18  |   -6.824    |  36.4   |  28.89  |     -0.2063   | hit       |  34.87 | nan    |     167.3 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11  | False   |  19.31  |   -4.88     |  34.95  |  28.89  |     -0.1735   | hit       |  34.37 | nan    |     157.1 |    nan    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11  | True    |  20.24  |   -6.422    |  35.86  |  28.89  |     -0.1945   | hit       |  34.57 | nan    |     162.2 |    nan    |
