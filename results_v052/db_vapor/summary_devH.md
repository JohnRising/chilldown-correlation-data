# Development baseline: variant `db_vapor`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       23.9 |         1 |           0.212  |        0.111  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    1.2  |   1.41  | 1.31  |
|      1 | KAIST      |         3 |         7 |       24.7 |         3 |           0.112  |        0.139  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    1.23 |   0.746 | 0.99  |
|      1 | NBS-LH2    |         1 |         4 |       39   |         1 |           0.048  |        0.124  |     3 |       3.17 |       0.0481 |         17.1 |        0 |       0 |    1.95 |   0.32  | 1.13  |
|      1 | NBS-LH2sub |         5 |        20 |       25.9 |         5 |           0.0438 |        0.0555 |    12 |       2.75 |       0.0385 |         32.5 |        0 |       0 |    1.29 |   0.292 | 0.792 |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0701 |        0.0787 |     0 |     nan    |     nan      |        nan   |        0 |       0 |  nan    |   0.467 | 0.467 |
|      1 | UF         |        10 |        20 |       72.2 |         4 |           0.697  |        0.68   |     0 |     nan    |     nan      |        nan   |        0 |       8 |    3.61 |   4.64  | 4.13  |
|      2 | Darr       |         2 |         4 |       70.5 |         2 |           0.57   |        0.583  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    3.53 |   3.8   | 3.67  |
|      2 | F2         |         1 |         1 |       70.5 |         1 |           0.744  |        0.744  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    3.52 |   4.96  | 4.24  |
|      2 | KAIST      |         6 |        14 |       24.2 |         6 |           0.0889 |        0.115  |     0 |     nan    |     nan      |        nan   |        0 |       0 |    1.21 |   0.593 | 0.903 |
|      1 | TIER 1     |        23 |        53 |       37.1 |       nan |           0.197  |        0.198  |   nan |       2.96 |       0.0433 |         24.8 |        0 |       8 |    1.86 |   1.31  | 1.47  |
|      2 | TIER 2     |         9 |        19 |       55.1 |       nan |           0.468  |        0.481  |   nan |     nan    |     nan      |        nan   |        0 |       0 |    2.75 |   3.12  | 2.94  |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     4.135 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     3.359 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     4.527 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     2.987 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     3.457 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     5.167 |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     4.073 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     3.436 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     3.507 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     2.547 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     3.515 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     1.826 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     1.951 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |     7.956 |  128    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |     6.146 |  400    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |     5.797 |  384    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |     4.488 |  208    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    12.62  |  150    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |     8.916 |  120    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |     3.269 |  104    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |     6.242 |   70    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |     5.054 |   45    |           0 |                 0 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    12.79  |  291.2  |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    13.79  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |     9.329 |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    11.6   |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    16.27  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    16.89  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    13.71  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    14.48  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    20.17  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    17.87  |  150    |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |      z | local   |   rms_K |    bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|-------:|:--------|--------:|----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF         | c1          | up         |  0.149 | True    |  55.24  |  -47.27   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c1          | dn         |  0.401 | True    |  63.02  |  -53.82   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | up         |  0.149 | True    |  71.74  |  -67.86   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | dn         |  0.401 | True    |  79.21  |  -73.81   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | up         |  0.149 | True    |  76.4   |  -71.87   | nan     |  15.68  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | dn         |  0.401 | True    |  80.93  |  -76.45   | nan     |  16.47  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | up         |  0.149 | True    |  76.87  |  -71.74   | nan     |  12.61  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | dn         |  0.401 | True    |  82.95  |  -76.91   | nan     |  13.29  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | up         |  0.149 | True    | 106.8   | -102.5    | nan     |  12.22  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | dn         |  0.401 | True    | 110.3   | -105      | nan     |  12.83  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c6          | up         |  0.149 | True    |  66.51  |  -59.67   | nan     |  12.99  |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF         | c6          | dn         |  0.401 | True    |  72.71  |  -68      | nan     |  13.44  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c7          | up         |  0.149 | True    |  61.23  |  -50.49   |  21.82  |   6.313 |     -0.7106   | hit       |  18.5  | nan    |     136.8 |     nan   |
|      1 | UF         | c7          | dn         |  0.401 | True    |  64.96  |  -55.72   |  24.19  |   6.773 |     -0.72     | hit       |  21.25 | nan    |     132.3 |     nan   |
|      1 | UF         | c8          | up         |  0.149 | True    |  64.96  |  -55.1    |  18.94  |   6.792 |     -0.6413   | hit       |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF         | c8          | dn         |  0.401 | True    |  69.97  |  -62.23   |  20.81  |   7.223 |     -0.6528   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c9          | up         |  0.149 | True    |  65.67  |  -53.23   |  16.78  |   5.245 |     -0.6874   | hit       |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF         | c9          | dn         |  0.401 | True    |  69.44  |  -58.34   |  17.77  |   5.61  |     -0.6842   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c10         | up         |  0.149 | True    |  47.15  |  -36.71   |   8.405 |   3.269 |     -0.6111   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF         | c10         | dn         |  0.401 | True    |  58.32  |  -52.27   |  12.98  |   3.517 |     -0.729    | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2         | F2          | exit       |  0.61  | True    |  70.47  |  -57.33   |  13.71  |   3.505 |     -0.7444   | hit       |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr       | t31         | up         |  0.149 | True    |  69.91  |  -58.35   |  17.11  |   6.297 |     -0.6321   | hit       |  16.9  | nan    |     131.3 |     nan   |
|      2 | Darr       | t31         | dn         |  0.401 | True    |  72.87  |  -62.15   |  18.1   |   7.709 |     -0.574    | hit       |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr       | t40         | up         |  0.149 | True    |  68.25  |  -57.28   |  15.47  |   6.832 |     -0.5584   | hit       |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr       | t40         | dn         |  0.401 | True    |  71.11  |  -61.46   |  16.78  |   7.266 |     -0.567    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s1         |  6.1   | True    |  25.12  |   13.71   |  26.14  |  18.92  |     -0.2762   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s2         | 24.4   | True    |  18.78  |    7.202  |  42.94  |  41.44  |     -0.03493  | hit       |  35.5  |  39.5  |     122.6 |     125.2 |
|      1 | NBS-LH2    | fig02       | s3         | 43     | True    |  36.62  |  -32.11   |  65.56  |  56.71  |     -0.135    | hit       |  58.5  |  55.5  |     130.6 |     131.7 |
|      1 | NBS-LH2    | fig02       | s4         | 60.35  | True    |  75.39  |  -65.04   |  65.85  |  62.69  |     -0.04804  | hit       |  64.5  |  62    |     195   |     147.4 |
|      1 | NBS-LN2    | fig10       | s1         |  6.1   | False   |  21.49  |   -6.598  |  84.49  |  82.2   |     -0.02711  | hit       |  81    | nan    |     131.8 |     nan   |
|      1 | NBS-LN2    | fig10       | s2         | 24.4   | False   |  47.99  |   30.36   | 178.9   | 177.7   |     -0.006657 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig10       | s3         | 43     | False   |  62.71  |   39.18   | 223.2   | 246.5   |      0.1048   | hit       | 196.6  | nan    |     136.5 |     nan   |
|      1 | NBS-LN2    | fig10       | s4         | 60.35  | False   |  53.17  |   31      | nan     | 271.5   |    nan        | none      | 236.3  | nan    |     215.2 |     nan   |
|      1 | NBS-LN2    | fig11       | s1         |  6.1   | False   |  20.26  |   -9.882  |  79.31  |  67.4   |     -0.1502   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s2         | 24.4   | False   |  75.03  |   67.67   | 128.2   | 143.1   |      0.1158   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s3         | 43     | False   |  69.37  |   55.65   | nan     | 196.9   |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s4         | 60.35  | False   |  59.25  |   31.65   | 199.6   | 216.1   |      0.083    | hit       | 192.7  | 208.9  |     231.2 |     237.4 |
|      1 | NBS-LN2    | fig12       | s1         |  6.1   | False   |  14.65  |   -4.016  |  44.54  |  40.62  |     -0.08806  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig12       | s2         | 24.4   | False   |  46.34  |   31.92   |  74.36  |  84.7   |      0.139    | hit       | nan    |  69.02 |     nan   |     235.3 |
|      1 | NBS-LN2    | fig12       | s3         | 43     | False   |  25.89  |   13.01   | 115.7   | 115.9   |      0.002328 | hit       | 102    | 105    |     166.1 |     248.9 |
|      1 | NBS-LN2    | fig12       | s4         | 60.35  | False   |  30.84  |    0.9936 | 119.1   | 127.5   |      0.07009  | hit       | 113.3  | 122.9  |     283.5 |     269.7 |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1   | True    |  19.17  |   14.55   |  39.44  |  37.9   |     -0.03921  | hit       | nan    |  37    |     nan   |      58.1 |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4   | True    |  12.32  |   -2.546  |  94.9   |  86.09  |     -0.09287  | hit       | nan    |  85    |     nan   |     144.6 |
|      1 | NBS-LH2sub | fig03       | s3         | 43     | True    |  27.59  |  -13.95   | 129.7   | 119     |     -0.08231  | hit       | 125.8  | 117.5  |     130.6 |     177.2 |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35  | True    |  36.09  |  -16.28   | 139.5   | 131.9   |     -0.05445  | hit       | 137.2  | 131    |     212.8 |     237.7 |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1   | True    |  22.25  |   11.69   |  21.83  |  21.88  |      0.002505 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4   | True    |  19.06  |   11.16   |  49.43  |  48.88  |     -0.01104  | hit       |  42.75 |  47.75 |     203.1 |     155.7 |
|      1 | NBS-LH2sub | fig04       | s3         | 43     | True    |   9.152 |   -2.339  |  71.95  |  67.2   |     -0.06608  | hit       |  68.5  |  66    |     235.4 |     203.7 |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35  | True    |  21.82  |   -3.263  |  72.56  |  74.43  |      0.02571  | hit       |  69.75 |  69.5  |     248.8 |     233.4 |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1   | True    |  19.31  |    7.873  |  18.65  |  16.55  |     -0.1125   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4   | True    |  16.59  |  -13.69   |  39.78  |  36.48  |     -0.08283  | hit       | nan    |  35.5  |     nan   |     105   |
|      1 | NBS-LH2sub | fig05       | s3         | 43     | True    |  52.7   |  -45.52   |  56.57  |  50.06  |     -0.1151   | hit       |  52.25 |  49    |     129.4 |     129.7 |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35  | True    |  82.14  |  -74.01   |  58.67  |  55.8   |     -0.04895  | hit       |  57.5  |  55.25 |     224.2 |     174.4 |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1   | True    |  24.12  |   -1.345  |  12.99  |  12.04  |     -0.07291  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4   | True    |  24.59  |    1.257  |  26.56  |  26.61  |      0.001857 | hit       | nan    |  26    |     nan   |     114.8 |
|      1 | NBS-LH2sub | fig06       | s3         | 43     | True    |  20.5   |   -5.813  |  39.07  |  36.69  |     -0.06091  | hit       |  33.5  |  35.75 |     224   |     156.8 |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35  | True    |  49.72  |    8.092  |  38.88  |  40.81  |      0.04954  | hit       |  37.5  |  38.75 |     234.2 |     204.6 |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1   | True    |  16.12  |    0.1092 |   8.463 |   8.06  |     -0.0476   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4   | True    |  13.91  |    2.993  |  16.94  |  17.69  |      0.04453  | hit       |  15.5  |  17    |     132.4 |     170.4 |
|      1 | NBS-LH2sub | fig07       | s3         | 43     | True    |  10.34  |   -6.575  |  25.64  |  24.27  |     -0.05334  | hit       |  22.5  |  22.75 |     228   |     210.8 |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35  | True    |  19.73  |  -11.49   |  25.87  |  27.04  |      0.04527  | hit       |  22.5  |  22.5  |     271.2 |     248.9 |
|      1 | KAIST      | LN2_case6   | A          |  1     | True    |  35.66  |  -25.51   | 131.4   |  87.93  |     -0.331    | hit       | 129    | nan    |     127.4 |     nan   |
|      1 | KAIST      | LN2_case6   | B          |  6.5   | True    |  15.6   |    5.145  | 218.9   | 238.2   |      0.0882   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST      | LAr_case12  | A          |  1     | True    |  24.52  |  -14.79   | 125     | 121.4   |     -0.02915  | hit       | 117    | nan    |     151.4 |     nan   |
|      1 | KAIST      | LAr_case12  | B          |  6.5   | True    |  14.62  |    3.911  | 249.4   | 292.5   |      0.1728   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST      | LOX_case1   | A          |  1     | True    |  40.27  |  -30.64   |  81.43  |  61.57  |     -0.244    | hit       |  76    | nan    |     168   |     nan   |
|      1 | KAIST      | LOX_case1   | C2         |  5     | True    |  20.57  |    4.006  | 130.5   | 134.9   |      0.03406  | hit       | 129    | nan    |     161   |     nan   |
|      1 | KAIST      | LOX_case1   | B          |  6.5   | True    |  21.53  |    9.205  | 152.8   | 164.2   |      0.07448  | hit       | 150    | nan    |     162.9 |     nan   |
|      2 | KAIST      | LN2_case4   | A          |  1     | True    |  33.14  |  -24.36   | 105.5   |  79.33  |     -0.2481   | hit       | 101    | nan    |     132.1 |     nan   |
|      2 | KAIST      | LN2_case4   | B          |  6.5   | True    |  16.64  |    9.476  | 191.6   | 215.4   |      0.1239   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST      | LN2_case13  | A          |  1     | True    |  38.85  |  -26.99   | 165.8   | 123.7   |     -0.2542   | hit       | 165    | nan    |     124.8 |     nan   |
|      2 | KAIST      | LN2_case13  | B          |  6.5   | True    |  15.31  |   -3.369  | 307.7   | 309.7   |      0.006544 | hit       | 295    | nan    |     133.5 |     nan   |
|      2 | KAIST      | LAr_case4   | A          |  1     | True    |  28.4   |  -17.22   | 161.3   | 160.5   |     -0.005302 | hit       | 148    | nan    |     143.7 |     nan   |
|      2 | KAIST      | LAr_case4   | B          |  6.5   | True    |  18.03  |   -1.535  | 328.1   | 354.7   |      0.08095  | hit       | 314    | nan    |     155.7 |     nan   |
|      2 | KAIST      | LAr_case10  | A          |  1     | True    |  30.05  |  -20.42   | 138     | 128.2   |     -0.07099  | hit       | 124    | nan    |     145.5 |     nan   |
|      2 | KAIST      | LAr_case10  | B          |  6.5   | True    |  17.67  |    0.5734 | 260.3   | 286.8   |      0.1019   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST      | LOX_case5   | A          |  1     | True    |  30.8   |  -14.8    | 116.4   | 117.1   |      0.006186 | hit       | 106    | nan    |     172   |     nan   |
|      2 | KAIST      | LOX_case5   | C2         |  5     | True    |  18.84  |   -3.357  | 222.1   | 231.2   |      0.04086  | hit       | 217    | nan    |     160.5 |     nan   |
|      2 | KAIST      | LOX_case5   | B          |  6.5   | True    |  19.82  |   -0.1405 | 259.5   | 273.9   |      0.05524  | hit       | 259    | nan    |     157.3 |     nan   |
|      2 | KAIST      | LOX_case12  | A          |  1     | True    |  32.91  |  -17.83   | 179.9   | 230.1   |      0.279    | hit       | 156    | nan    |     165.8 |     nan   |
|      2 | KAIST      | LOX_case12  | C2         |  5     | True    |  18.83  |    1.918  | 346.1   | 403.4   |      0.1655   | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST      | LOX_case12  | B          |  6.5   | True    |  20.16  |    6.714  | 407.7   | 475     |      0.165    | hit       | 401    | nan    |     154.9 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79  | False   |  21.42  |   -3.996  |  26.29  |  26.95  |      0.02521  | hit       |  24.34 | nan    |     187.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79  | False   |  21.25  |   -3.953  |  26.45  |  26.95  |      0.01878  | hit       |  24.34 | nan    |     187   |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79  | True    |  21.53  |   -4.153  |  26.7   |  26.95  |      0.00916  | hit       |  24.34 | nan    |     187.7 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11  | False   |  27.08  |   -9.127  |  36.4   |  28.25  |     -0.2237   | hit       |  34.87 | nan    |     167.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11  | False   |  25.53  |   -7.184  |  34.95  |  28.25  |     -0.1917   | hit       |  34.37 | nan    |     157.1 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11  | True    |  26.3   |   -8.729  |  35.86  |  28.25  |     -0.2122   | hit       |  34.57 | nan    |     162.2 |     nan   |
