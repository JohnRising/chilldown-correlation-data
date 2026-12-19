# Development baseline: variant `miropolskii`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       91.7 |         1 |           1      |        1      |     0 |     nan    |     nan      |        nan   |        2 |       0 |    4.59 |   6.67  | 5.63  |
|      1 | KAIST      |         3 |         7 |       62.3 |         3 |           1      |        1      |     0 |     nan    |     nan      |        nan   |        7 |       0 |    3.12 |   6.67  | 4.89  |
|      1 | NBS-LH2    |         1 |         4 |       38.8 |         1 |           0.0477 |        0.121  |     3 |       3.17 |       0.0481 |         17.1 |        0 |       0 |    1.94 |   0.318 | 1.13  |
|      1 | NBS-LH2sub |         5 |        20 |       25.7 |         5 |           0.0444 |        0.0515 |    12 |       2.77 |       0.0383 |         31.7 |        0 |       0 |    1.29 |   0.296 | 0.79  |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |           0.0621 |        0.483  |     0 |     nan    |     nan      |        nan   |        0 |       0 |  nan    |   0.414 | 0.414 |
|      1 | UF         |        10 |        20 |       68.2 |         4 |           1      |        1      |     0 |     nan    |     nan      |        nan   |        8 |       0 |    3.41 |   6.67  | 5.04  |
|      2 | Darr       |         2 |         4 |       88.6 |         2 |           1      |        0.764  |     1 |       3.75 |       0.207  |        132   |        3 |       0 |    4.43 |   6.67  | 5.55  |
|      2 | F2         |         1 |         1 |       69.5 |         1 |           1      |        1      |     0 |     nan    |     nan      |        nan   |        1 |       0 |    3.47 |   6.67  | 5.07  |
|      2 | KAIST      |         6 |        14 |       69.6 |         6 |           1      |        1      |     0 |     nan    |     nan      |        nan   |       14 |       0 |    3.48 |   6.67  | 5.07  |
|      1 | TIER 1     |        23 |        53 |       57.4 |       nan |           0.526  |        0.609  |   nan |       2.97 |       0.0432 |         24.4 |       17 |       0 |    2.87 |   3.5   | 2.98  |
|      2 | TIER 2     |         9 |        19 |       75.9 |       nan |           1      |        0.921  |   nan |       3.75 |       0.207  |        132   |       18 |       0 |    3.79 |   6.67  | 5.23  |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     3.265 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     2.534 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     3.724 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     2.348 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     3.014 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     4.22  |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     3.502 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     2.821 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     2.791 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     2.05  |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     3.598 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     3.373 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     2.601 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |     6.959 |  128    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |     5.789 |  400    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |     5.657 |  384    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |     4.223 |  208    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    14.1   |  150    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |     8.024 |  120    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |     4.357 |  104    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |     6.051 |   70    |           0 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |     4.787 |   45    |           0 |                 0 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    12.68  |  291.2  |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    11.29  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |     8.206 |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |     7.212 |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    14.29  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    14.23  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    11.27  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    13.46  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    18.34  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    33.23  |  150    |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF         | c1          | up         |  0.149 | True    |  36.59  |  32.57   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c1          | dn         |  0.401 | True    |  28.12  |  25.19   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | up         |  0.149 | True    |  60.76  |  54.63   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | dn         |  0.401 | True    |  50.92  |  46.3    | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | up         |  0.149 | True    |  69.24  |  59.48   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | dn         |  0.401 | True    |  60.77  |  54.03   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | up         |  0.149 | True    |  58.12  |  51.46   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | dn         |  0.401 | True    |  54.03  |  47.99   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | up         |  0.149 | True    |  45.04  |  37.14   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | dn         |  0.401 | True    |  43.82  |  37.69   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c6          | up         |  0.149 | True    |  86.07  |  76.12   | nan     | nan     |    nan        | none      |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF         | c6          | dn         |  0.401 | True    |  73.1   |  65.61   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c7          | up         |  0.149 | True    | 100.5   |  91.05   |  21.82  | nan     |    nan        | miss      |  18.5  | nan    |     136.8 |     nan   |
|      1 | UF         | c7          | dn         |  0.401 | True    |  96.27  |  88.14   |  24.19  | nan     |    nan        | miss      |  21.25 | nan    |     132.3 |     nan   |
|      1 | UF         | c8          | up         |  0.149 | True    |  96.12  |  85.89   |  18.94  | nan     |    nan        | miss      |  17.25 | nan    |     126.2 |     nan   |
|      1 | UF         | c8          | dn         |  0.401 | True    |  86.64  |  77.96   |  20.81  | nan     |    nan        | miss      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c9          | up         |  0.149 | True    |  91.3   |  81.41   |  16.78  | nan     |    nan        | miss      |  14.25 | nan    |     142.4 |     nan   |
|      1 | UF         | c9          | dn         |  0.401 | True    |  92.7   |  83.82   |  17.77  | nan     |    nan        | miss      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c10         | up         |  0.149 | True    |  76.89  |  70.01   |   8.405 | nan     |    nan        | miss      |   8    | nan    |     143.4 |     nan   |
|      1 | UF         | c10         | dn         |  0.401 | True    |  56.68  |  51.65   |  12.98  | nan     |    nan        | miss      | nan    | nan    |     nan   |     nan   |
|      2 | F2         | F2          | exit       |  0.61  | True    |  69.47  |  62.06   |  13.71  | nan     |    nan        | miss      |  13.25 | nan    |     137.9 |     nan   |
|      2 | Darr       | t31         | up         |  0.149 | True    |  43.52  |  24.8    |  17.11  |  16.16  |     -0.05601  | hit       |  16.9  |  13.15 |     131.3 |     263.1 |
|      2 | Darr       | t31         | dn         |  0.401 | True    | 105.7   |  93.2    |  18.1   | nan     |    nan        | miss      |  17.65 | nan    |     129.1 |     nan   |
|      2 | Darr       | t40         | up         |  0.149 | True    | 103.5   |  90.98   |  15.47  | nan     |    nan        | miss      |  15.15 | nan    |     130.3 |     nan   |
|      2 | Darr       | t40         | dn         |  0.401 | True    | 101.8   |  89.88   |  16.78  | nan     |    nan        | miss      | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s1         |  6.1   | True    |  24.96  |  13.9    |  26.14  |  19.02  |     -0.2724   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s2         | 24.4   | True    |  18.64  |   7.348  |  42.94  |  41.54  |     -0.03251  | hit       |  35.5  |  39.5  |     122.6 |     125.1 |
|      1 | NBS-LH2    | fig02       | s3         | 43     | True    |  36.4   | -31.98   |  65.56  |  56.84  |     -0.133    | hit       |  58.5  |  55.5  |     130.6 |     131.6 |
|      1 | NBS-LH2    | fig02       | s4         | 60.35  | True    |  75.22  | -64.96   |  65.85  |  62.71  |     -0.04767  | hit       |  64.5  |  62    |     195   |     147.3 |
|      1 | NBS-LN2    | fig10       | s1         |  6.1   | False   |  32.73  |  16.19   |  84.49  | 383.1   |      3.534    | hit       |  81    | nan    |     131.8 |     nan   |
|      1 | NBS-LN2    | fig10       | s2         | 24.4   | False   |  31.94  |  17.3    | 178.9   | 250.5   |      0.4      | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig10       | s3         | 43     | False   |  30.21  |  19.33   | 223.2   | 273.5   |      0.2257   | hit       | 196.6  | nan    |     136.5 |     nan   |
|      1 | NBS-LN2    | fig10       | s4         | 60.35  | False   |  10.98  |   4.424  | nan     | 289.5   |    nan        | none      | 236.3  | 235.1  |     215.2 |     230.7 |
|      1 | NBS-LN2    | fig11       | s1         |  6.1   | False   |  27.45  |  12.63   |  79.31  | 246.7   |      2.11     | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s2         | 24.4   | False   |  53.27  |  42.22   | 128.2   | 196.3   |      0.5309   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s3         | 43     | False   |  34.16  |  27.99   | nan     | 214.5   |    nan        | none      | nan    | 161.1  |     nan   |     235.1 |
|      1 | NBS-LN2    | fig11       | s4         | 60.35  | False   |  13.61  |   3.041  | 199.6   | 221.5   |      0.1097   | hit       | 192.7  | 193    |     231.2 |     226   |
|      1 | NBS-LN2    | fig12       | s1         |  6.1   | False   |  19.04  |   8.624  |  44.54  | 112.7   |      1.531    | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig12       | s2         | 24.4   | False   |  33.23  |  23.96   |  74.36  | 106.7   |      0.4342   | hit       | nan    |  62.97 |     nan   |     232.5 |
|      1 | NBS-LN2    | fig12       | s3         | 43     | False   |  11.15  |   5.726  | 115.7   | 123.6   |      0.0686   | hit       | 102    |  97.07 |     166.1 |     251.7 |
|      1 | NBS-LN2    | fig12       | s4         | 60.35  | False   |  15.68  |  -6.642  | 119.1   | 126.5   |      0.06209  | hit       | 113.3  | 116.9  |     283.5 |     269.9 |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1   | True    |  18.49  |  14.23   |  39.44  |  38.66  |     -0.01988  | hit       | nan    |  36    |     nan   |      59   |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4   | True    |  11.78  |  -2.934  |  94.9   |  87.07  |     -0.08251  | hit       | nan    |  84.25 |     nan   |     146   |
|      1 | NBS-LH2sub | fig03       | s3         | 43     | True    |  28.14  | -14.43   | 129.7   | 119.4   |     -0.07982  | hit       | 125.8  | 116.8  |     130.6 |     176.3 |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35  | True    |  34.57  | -15.93   | 139.5   | 132.6   |     -0.04913  | hit       | 137.2  | 131.2  |     212.8 |     233.5 |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1   | True    |  21.4   |  11.38   |  21.83  |  22     |      0.007964 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4   | True    |  20.66  |  12.34   |  49.43  |  49.51  |      0.001778 | hit       |  42.75 |  48    |     203.1 |     158.7 |
|      1 | NBS-LH2sub | fig04       | s3         | 43     | True    |   8.652 |  -0.3358 |  71.95  |  68.11  |     -0.05344  | hit       |  68.5  |  66.5  |     235.4 |     206   |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35  | True    |  24.89  |  -0.8963 |  72.56  |  75.14  |      0.03556  | hit       |  69.75 |  69.5  |     248.8 |     235.3 |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1   | True    |  19.25  |   8.694  |  18.65  |  16.86  |     -0.09596  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4   | True    |  16.28  | -13.47   |  39.78  |  36.57  |     -0.08068  | hit       | nan    |  35    |     nan   |     108.7 |
|      1 | NBS-LH2sub | fig05       | s3         | 43     | True    |  52.45  | -45.61   |  56.57  |  50.32  |     -0.1105   | hit       |  52.25 |  48.75 |     129.4 |     135.9 |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35  | True    |  78.92  | -71.44   |  58.67  |  55.9   |     -0.04724  | hit       |  57.5  |  55.25 |     224.2 |     171.4 |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1   | True    |  24.07  |  -1.255  |  12.99  |  12.17  |     -0.06307  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4   | True    |  24.56  |   1.326  |  26.56  |  26.69  |      0.00488  | hit       | nan    |  26    |     nan   |     114.8 |
|      1 | NBS-LH2sub | fig06       | s3         | 43     | True    |  20.39  |  -5.677  |  39.07  |  36.79  |     -0.05831  | hit       |  33.5  |  35.5  |     224   |     163.2 |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35  | True    |  49.61  |   8.29   |  38.88  |  40.83  |      0.05023  | hit       |  37.5  |  38.75 |     234.2 |     204.5 |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1   | True    |  16.09  |   0.137  |   8.463 |   8.066 |     -0.04693  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4   | True    |  13.83  |   2.97   |  16.94  |  17.7   |      0.04485  | hit       |  15.5  |  17    |     132.4 |     170.3 |
|      1 | NBS-LH2sub | fig07       | s3         | 43     | True    |  10.3   |  -6.601  |  25.64  |  24.28  |     -0.05281  | hit       |  22.5  |  22.75 |     228   |     210.7 |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35  | True    |  19.7   | -11.52   |  25.87  |  27.03  |      0.04485  | hit       |  22.5  |  22.5  |     271.2 |     248.9 |
|      1 | KAIST      | LN2_case6   | A          |  1     | True    | 106.1   |  99.43   | 131.4   | nan     |    nan        | miss      | 129    | nan    |     127.4 |     nan   |
|      1 | KAIST      | LN2_case6   | B          |  6.5   | True    |  45.05  | -35.43   | 218.9   | nan     |    nan        | miss      | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST      | LAr_case12  | A          |  1     | True    | 123.6   | 115      | 125     | nan     |    nan        | miss      | 117    | nan    |     151.4 |     nan   |
|      1 | KAIST      | LAr_case12  | B          |  6.5   | True    |  52.61  | -41.48   | 249.4   | nan     |    nan        | miss      | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST      | LOX_case1   | A          |  1     | True    |  55.12  |  46.53   |  81.43  | nan     |    nan        | miss      |  76    | nan    |     168   |     nan   |
|      1 | KAIST      | LOX_case1   | C2         |  5     | True    |  26.61  | -10.48   | 130.5   | nan     |    nan        | miss      | 129    | nan    |     161   |     nan   |
|      1 | KAIST      | LOX_case1   | B          |  6.5   | True    |  27.34  | -13.38   | 152.8   | nan     |    nan        | miss      | 150    | nan    |     162.9 |     nan   |
|      2 | KAIST      | LN2_case4   | A          |  1     | True    | 103.3   |  96.36   | 105.5   | nan     |    nan        | miss      | 101    | nan    |     132.1 |     nan   |
|      2 | KAIST      | LN2_case4   | B          |  6.5   | True    |  38.35  | -28.61   | 191.6   | nan     |    nan        | miss      | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST      | LN2_case13  | A          |  1     | True    | 114.1   | 105.2    | 165.8   | nan     |    nan        | miss      | 165    | nan    |     124.8 |     nan   |
|      2 | KAIST      | LN2_case13  | B          |  6.5   | True    |  56.02  | -43.57   | 307.7   | nan     |    nan        | miss      | 295    | nan    |     133.5 |     nan   |
|      2 | KAIST      | LAr_case4   | A          |  1     | True    | 116.1   | 106.8    | 161.3   | nan     |    nan        | miss      | 148    | nan    |     143.7 |     nan   |
|      2 | KAIST      | LAr_case4   | B          |  6.5   | True    |  57.71  | -46.26   | 328.1   | nan     |    nan        | miss      | 314    | nan    |     155.7 |     nan   |
|      2 | KAIST      | LAr_case10  | A          |  1     | True    | 114.5   | 104.3    | 138     | nan     |    nan        | miss      | 124    | nan    |     145.5 |     nan   |
|      2 | KAIST      | LAr_case10  | B          |  6.5   | True    |  54.51  | -46.2    | 260.3   | nan     |    nan        | miss      | nan    | nan    |     nan   |     nan   |
|      2 | KAIST      | LOX_case5   | A          |  1     | True    |  81.23  |  75.7    | 116.4   | nan     |    nan        | miss      | 106    | nan    |     172   |     nan   |
|      2 | KAIST      | LOX_case5   | C2         |  5     | True    |  36.7   | -17.76   | 222.1   | nan     |    nan        | miss      | 217    | nan    |     160.5 |     nan   |
|      2 | KAIST      | LOX_case5   | B          |  6.5   | True    |  37.09  | -23.29   | 259.5   | nan     |    nan        | miss      | 259    | nan    |     157.3 |     nan   |
|      2 | KAIST      | LOX_case12  | A          |  1     | True    |  93.38  |  83.36   | 179.9   | nan     |    nan        | miss      | 156    | nan    |     165.8 |     nan   |
|      2 | KAIST      | LOX_case12  | C2         |  5     | True    |  36.85  | -15.63   | 346.1   | nan     |    nan        | miss      | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST      | LOX_case12  | B          |  6.5   | True    |  33.96  | -20.4    | 407.7   | nan     |    nan        | miss      | 401    | nan    |     154.9 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79  | False   |  96.39  |  90.79   |  26.29  | nan     |    nan        | miss      |  24.34 | nan    |     187.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79  | False   |  96.38  |  90.83   |  26.45  | nan     |    nan        | miss      |  24.34 | nan    |     187   |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79  | True    |  96.21  |  90.61   |  26.7   | nan     |    nan        | miss      |  24.34 | nan    |     187.7 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11  | False   |  86.95  |  80.63   |  36.4   | nan     |    nan        | miss      |  34.87 | nan    |     167.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11  | False   |  88.66  |  82.57   |  34.95  | nan     |    nan        | miss      |  34.37 | nan    |     157.1 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11  | True    |  87.21  |  81.05   |  35.86  | nan     |    nan        | miss      |  34.57 | nan    |     162.2 |     nan   |
