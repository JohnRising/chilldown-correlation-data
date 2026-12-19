# Development baseline: variant `c16n3:C_r=0.28,K0=10,chf=katto`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |      18.6  |         1 |          0.335   |       0.487   |     0 |    nan     |     nan      |      nan     |        0 |       0 |   0.928 |  2.24   | 1.58  |
|      1 | KAIST      |         3 |         7 |      15.4  |         3 |          0.253   |       0.184   |     2 |      9     |       0.0411 |       10.1   |        0 |       0 |   0.769 |  1.69   | 1.23  |
|      1 | NBS-LH2    |         1 |         4 |      25.7  |         1 |          0.0148  |       0.0819  |     3 |      1.58  |       0.024  |       17.2   |        0 |       0 |   1.29  |  0.0985 | 0.692 |
|      1 | NBS-LH2sub |         5 |        20 |      29.4  |         5 |          0.059   |       0.0612  |    11 |      2.3   |       0.0379 |       29     |        0 |       0 |   1.47  |  0.394  | 0.932 |
|      1 | NBS-LN2    |         3 |         0 |     nan    |         1 |          0.11    |       0.128   |     0 |    nan     |     nan      |      nan     |        0 |       0 | nan     |  0.731  | 0.731 |
|      1 | UF         |        10 |        20 |      14    |         4 |          0.102   |       0.161   |     4 |      1.38  |       0.0638 |        6.07  |        0 |       6 |   0.699 |  0.683  | 0.691 |
|      2 | Darr       |         2 |         4 |       8.15 |         2 |          0.0243  |       0.04    |     3 |      0.583 |       0.0322 |        0.976 |        0 |       0 |   0.407 |  0.162  | 0.285 |
|      2 | F2         |         1 |         1 |      11.9  |         1 |          0.00476 |       0.00476 |     1 |      0.25  |       0.0182 |        8.42  |        0 |       0 |   0.595 |  0.0317 | 0.313 |
|      2 | KAIST      |         6 |        14 |      13.7  |         6 |          0.17    |       0.128   |     2 |      3.5   |       0.0142 |       22     |        0 |       0 |   0.686 |  1.14   | 0.911 |
|      1 | TIER 1     |        23 |        53 |      20.6  |       nan |          0.146   |       0.184   |   nan |      3.56  |       0.0417 |       15.6   |        0 |       6 |   1.03  |  0.972  | 0.976 |
|      2 | TIER 2     |         9 |        19 |      11.3  |       nan |          0.0665  |       0.0576  |   nan |      1.44  |       0.0215 |       10.5   |        0 |       0 |   0.563 |  0.443  | 0.503 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | ok       |  20 | 0.05 |     6.153 |   30.75 |           0 |                 0 |         |
| UF         |      1 | c2          | UF__c2__devH                 | ok       |  20 | 0.05 |     5.373 |   26.85 |           0 |                 0 |         |
| UF         |      1 | c3          | UF__c3__devH                 | ok       |  20 | 0.05 |     7.576 |   38.15 |           0 |                 0 |         |
| UF         |      1 | c4          | UF__c4__devH                 | ok       |  20 | 0.05 |     4.636 |   18.7  |           0 |                 0 |         |
| UF         |      1 | c5          | UF__c5__devH                 | ok       |  20 | 0.05 |     7.819 |   32.25 |           0 |                 0 |         |
| UF         |      1 | c6          | UF__c6__devH                 | ok       |  20 | 0.05 |     6.176 |   39.95 |           0 |                 0 |         |
| UF         |      1 | c7          | UF__c7__devH                 | ok       |  20 | 0.05 |     8.091 |   36.65 |           0 |                 0 |         |
| UF         |      1 | c8          | UF__c8__devH                 | ok       |  20 | 0.05 |     6.581 |   30    |           0 |                 0 |         |
| UF         |      1 | c9          | UF__c9__devH                 | ok       |  20 | 0.05 |     7.075 |   28.35 |           0 |                 0 |         |
| UF         |      1 | c10         | UF__c10__devH                | ok       |  20 | 0.05 |     5.389 |   18.55 |           0 |                 0 |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     7.471 |   19.7  |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | ok       |  20 | 0.05 |     8.359 |   22.85 |           0 |                 0 |         |
| Darr       |      2 | t40         | Darr__t40__devH              | ok       |  20 | 0.05 |     7.948 |   20.35 |           0 |                 0 |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |    28.25  |  128    |           0 |                 1 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |    14.45  |  400    |           0 |                 1 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |     8.016 |  384    |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |    13.78  |  208    |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    22.76  |  150    |           3 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |    49.22  |  120    |           1 |                 4 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |    44.26  |  104    |           0 |                 3 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |    25.96  |   70    |           2 |                 1 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |    48.62  |   45    |           1 |                 5 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    37.35  |  291.2  |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    35.27  |  338    |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    26.37  |  209.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    32.99  |  259.2  |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    44.69  |  423.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    43.06  |  449.8  |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    35.83  |  340.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    37.35  |  387.5  |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    52.44  |  590.2  |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |  nan    |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    39.27  |  150    |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |      z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|-------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | UF         | c1          | up         |  0.149 | True    |   6.656 |  -3.743  | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c1          | dn         |  0.401 | True    |  13.52  |  -9.74   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | up         |  0.149 | True    |   2.367 |   2.09   | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c2          | dn         |  0.401 | True    |   6.332 |  -3.553  | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | up         |  0.149 | True    |  18.94  | -14.54   | nan     |  26.26  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c3          | dn         |  0.401 | True    |  26.35  | -18.66   | nan     |  26.7   |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | up         |  0.149 | True    |   4.552 |  -2.517  | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c4          | dn         |  0.401 | True    |   8.911 |  -6.309  | nan     | nan     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | up         |  0.149 | True    |  43.42  | -38.46   | nan     |  23.25  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c5          | dn         |  0.401 | True    |  41.48  | -36.52   | nan     |  24.4   |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c6          | up         |  0.149 | True    |  10.5   |  -2.219  | nan     |  27.44  |    nan        | false     |  23.25 | nan    |     149.1 |     nan   |
|      1 | UF         | c6          | dn         |  0.401 | True    |  12.68  |  -8.853  | nan     |  28.47  |    nan        | false     | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c7          | up         |  0.149 | True    |  11.7   |  -7.863  |  21.82  |  17.63  |     -0.1919   | hit       |  18.5  |  17.5  |     136.8 |     131.6 |
|      1 | UF         | c7          | dn         |  0.401 | True    |  15.99  |  -9.31   |  24.19  |  18.93  |     -0.2172   | hit       |  21.25 |  18.75 |     132.3 |     129.8 |
|      1 | UF         | c8          | up         |  0.149 | True    |   4.419 |  -2.014  |  18.94  |  17.54  |     -0.0738   | hit       |  17.25 |  17.5  |     126.2 |     131.3 |
|      1 | UF         | c8          | dn         |  0.401 | True    |  10.63  |  -5.136  |  20.81  |  18.59  |     -0.1065   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c9          | up         |  0.149 | True    |   6.853 |  -0.8416 |  16.78  |  16.23  |     -0.03293  | hit       |  14.25 |  16    |     142.4 |     130.9 |
|      1 | UF         | c9          | dn         |  0.401 | True    |   2.938 |   0.3627 |  17.77  |  17.59  |     -0.01013  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | UF         | c10         | up         |  0.149 | True    |  22.3   |  17.46   |   8.405 |  13.28  |      0.5799   | hit       |   8    | nan    |     143.4 |     nan   |
|      1 | UF         | c10         | dn         |  0.401 | True    |   9.047 |   5.16   |  12.98  |  13.97  |      0.0761   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | F2         | F2          | exit       |  0.61  | True    |  11.9   |  -9.583  |  13.71  |  13.65  |     -0.004761 | hit       |  13.25 |  13.5  |     137.9 |     129.5 |
|      2 | Darr       | t31         | up         |  0.149 | True    |  12.89  | -10.72   |  17.11  |  15.5   |     -0.09409  | hit       |  16.9  |  15.4  |     131.3 |     131.9 |
|      2 | Darr       | t31         | dn         |  0.401 | True    |   6.533 |  -5.867  |  18.1   |  17.57  |     -0.02924  | hit       |  17.65 |  17.4  |     129.1 |     130.1 |
|      2 | Darr       | t40         | up         |  0.149 | True    |   7.085 |  -6.492  |  15.47  |  15.2   |     -0.0174   | hit       |  15.15 |  15.15 |     130.3 |     131.6 |
|      2 | Darr       | t40         | dn         |  0.401 | True    |   6.091 |  -1.544  |  16.78  |  17.11  |      0.01944  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s1         |  6.1   | True    |  29.11  |  20.06   |  26.14  |  20.69  |     -0.2084   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2    | fig02       | s2         | 24.4   | True    |  27.98  |  19.14   |  42.94  |  43.04  |      0.002207 | hit       |  35.5  |  39    |     122.6 |     128.8 |
|      1 | NBS-LH2    | fig02       | s3         | 43     | True    |  14.38  | -13.41   |  65.56  |  58.86  |     -0.1022   | hit       |  58.5  |  57.75 |     130.6 |     121.5 |
|      1 | NBS-LH2    | fig02       | s4         | 60.35  | True    |  31.36  | -30.07   |  65.85  |  64.88  |     -0.01478  | hit       |  64.5  |  64    |     195   |     158.7 |
|      1 | NBS-LN2    | fig10       | s1         |  6.1   | False   |  20.28  | -10.84   |  84.49  |  79.48  |     -0.05934  | hit       |  81    | nan    |     131.8 |     nan   |
|      1 | NBS-LN2    | fig10       | s2         | 24.4   | False   |  45.85  |  31.08   | 178.9   | 193.4   |      0.08095  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig10       | s3         | 43     | False   |  62.19  |  38.88   | 223.2   | 262.6   |      0.1769   | hit       | 196.6  | nan    |     136.5 |     nan   |
|      1 | NBS-LN2    | fig10       | s4         | 60.35  | False   |  53.33  |  31.04   | nan     | 280.5   |    nan        | none      | 236.3  | nan    |     215.2 |     nan   |
|      1 | NBS-LN2    | fig11       | s1         |  6.1   | False   |  19.69  | -12.5    |  79.31  |  66.41  |     -0.1626   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s2         | 24.4   | False   |  71.62  |  64.84   | 128.2   | 153.7   |      0.1985   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s3         | 43     | False   |  67.76  |  54.44   | nan     | 211     |    nan        | none      | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig11       | s4         | 60.35  | False   |  57.37  |  33.61   | 199.6   | 221.4   |      0.1093   | hit       | 192.7  | 209.2  |     231.2 |     233.9 |
|      1 | NBS-LN2    | fig12       | s1         |  6.1   | False   |  11.8   |  -4.193  |  44.54  |  42.82  |     -0.03862  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LN2    | fig12       | s2         | 24.4   | False   |  44.79  |  32.53   |  74.36  |  92.29  |      0.241    | hit       | nan    |  66.82 |     nan   |     233.7 |
|      1 | NBS-LN2    | fig12       | s3         | 43     | False   |  31.09  |  17.89   | 115.7   | 128.1   |      0.1073   | hit       | 102    | 105    |     166.1 |     259   |
|      1 | NBS-LN2    | fig12       | s4         | 60.35  | False   |  38.05  |   4.618  | 119.1   | 132.2   |      0.1096   | hit       | 113.3  | 122.9  |     283.5 |     274.5 |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1   | True    |  20.17  |  16.84   |  39.44  |  41.57  |      0.05391  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4   | True    |  10.17  |   2.276  |  94.9   |  89.54  |     -0.05651  | hit       | nan    |  87.5  |     nan   |     148.6 |
|      1 | NBS-LH2sub | fig03       | s3         | 43     | True    |  17.72  |  -9.055  | 129.7   | 123.4   |     -0.04886  | hit       | 125.8  | 119.5  |     130.6 |     205.1 |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35  | True    |  20.05  |  -9.765  | 139.5   | 135.8   |     -0.02618  | hit       | 137.2  | 134.8  |     212.8 |     234.1 |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1   | True    |  25.63  |  16.64   |  21.83  |  24.37  |      0.1165   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4   | True    |  23.22  |  15.43   |  49.43  |  50.49  |      0.02156  | hit       |  42.75 |  48.5  |     203.1 |     168.9 |
|      1 | NBS-LH2sub | fig04       | s3         | 43     | True    |  10.64  |   2.777  |  71.95  |  69.05  |     -0.04038  | hit       |  68.5  |  67.5  |     235.4 |     225.6 |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35  | True    |  29.41  |   2.433  |  72.56  |  76.26  |      0.05091  | hit       |  69.75 |  69.5  |     248.8 |     242.5 |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1   | True    |  23.81  |  19.16   |  18.65  |  18.81  |      0.008681 | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4   | True    |  11.5   |   2.533  |  39.78  |  38.23  |     -0.03883  | hit       | nan    |  36.75 |     nan   |      84.5 |
|      1 | NBS-LH2sub | fig05       | s3         | 43     | True    |  30.51  | -26.18   |  56.57  |  52     |     -0.08071  | hit       |  52.25 |  50.75 |     129.4 |     132   |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35  | True    |  44.45  | -42.53   |  58.67  |  57.39  |     -0.02186  | hit       |  57.5  |  56.5  |     224.2 |     185.8 |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1   | True    |  30.63  |   4.974  |  12.99  |  14.21  |      0.09436  | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4   | True    |  38.85  |  14.42   |  26.56  |  28.28  |      0.06451  | hit       | nan    |  27.5  |     nan   |     110.7 |
|      1 | NBS-LH2sub | fig06       | s3         | 43     | True    |  40.42  |  18.43   |  39.07  |  38.49  |     -0.01481  | hit       |  33.5  |  36.75 |     224   |     186.8 |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35  | True    |  83.83  |  44.29   |  38.88  |  42.85  |      0.1022   | hit       |  37.5  |  38.5  |     234.2 |     236.7 |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1   | True    |  32.81  |  15.78   |   8.463 |   9.578 |      0.1317   | hit       | nan    | nan    |     nan   |     nan   |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4   | True    |  40.11  |  19.33   |  16.94  |  19.38  |      0.1444   | hit       |  15.5  |  18    |     132.4 |     212   |
|      1 | NBS-LH2sub | fig07       | s3         | 43     | True    |  25.66  |   2.757  |  25.64  |  25.85  |      0.008331 | hit       |  22.5  |  22.75 |     228   |     241   |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35  | True    |  28.55  | -13.5    |  25.87  |  28.44  |      0.09935  | hit       |  22.5  | nan    |     271.2 |     nan   |
|      1 | KAIST      | LN2_case6   | A          |  1     | True    |  17.16  | -12.25   | 131.4   | 110.9   |     -0.1561   | hit       | 129    | 111    |     127.4 |     118.4 |
|      1 | KAIST      | LN2_case6   | B          |  6.5   | True    |  10.61  |   4.55   | 218.9   | 271.6   |      0.2411   | hit       | 217    | nan    |     133.4 |     nan   |
|      1 | KAIST      | LAr_case12  | A          |  1     | True    |  18.14  |  11.17   | 125     | 154.5   |      0.2357   | hit       | 117    | nan    |     151.4 |     nan   |
|      1 | KAIST      | LAr_case12  | B          |  6.5   | True    |  17.54  |   9.91   | 249.4   | 326.3   |      0.3084   | hit       | 234    | nan    |     153.8 |     nan   |
|      1 | KAIST      | LOX_case1   | A          |  1     | True    |  15.49  | -12.38   |  81.43  |  80.64  |     -0.009783 | hit       |  76    |  76    |     168   |     156.9 |
|      1 | KAIST      | LOX_case1   | C2         |  5     | True    |  16.19  |  -1.035  | 130.5   | 146.6   |      0.1235   | hit       | 129    | nan    |     161   |     nan   |
|      1 | KAIST      | LOX_case1   | B          |  6.5   | True    |  12.57  |   9.079  | 152.8   | 185     |      0.2109   | hit       | 150    | nan    |     162.9 |     nan   |
|      2 | KAIST      | LN2_case4   | A          |  1     | True    |   6.801 |  -5.586  | 105.5   | 101.9   |     -0.03376  | hit       | 101    | 102    |     132.1 |     121   |
|      2 | KAIST      | LN2_case4   | B          |  6.5   | True    |  16.09  |   7.049  | 191.6   | 252.4   |      0.3169   | hit       | 189.5  | nan    |     117.9 |     nan   |
|      2 | KAIST      | LN2_case13  | A          |  1     | True    |  25.19  | -18      | 165.8   | 133.7   |     -0.1941   | hit       | 165    | nan    |     124.8 |     nan   |
|      2 | KAIST      | LN2_case13  | B          |  6.5   | True    |   9.224 |  -2.433  | 307.7   | 329.3   |      0.07043  | hit       | 295    | nan    |     133.5 |     nan   |
|      2 | KAIST      | LAr_case4   | A          |  1     | True    |  10.83  |   4.176  | 161.3   | 179.1   |      0.1103   | hit       | 148    | nan    |     143.7 |     nan   |
|      2 | KAIST      | LAr_case4   | B          |  6.5   | True    |  12.39  |   6.753  | 328.1   | 388.7   |      0.1848   | hit       | 314    | nan    |     155.7 |     nan   |
|      2 | KAIST      | LAr_case10  | A          |  1     | True    |  11.59  |   4.018  | 138     | 155.7   |      0.1279   | hit       | 124    | nan    |     145.5 |     nan   |
|      2 | KAIST      | LAr_case10  | B          |  6.5   | True    |  11.35  |   6.689  | 260.3   | 329.6   |      0.2665   | hit       | nan    | nan    |     nan   |     nan   |
|      2 | KAIST      | LOX_case5   | A          |  1     | True    |  15.15  |  -8.925  | 116.4   | 112.5   |     -0.03402  | hit       | 106    | 112    |     172   |     139.1 |
|      2 | KAIST      | LOX_case5   | C2         |  5     | True    |  10.78  |  -2.952  | 222.1   | 244.9   |      0.1022   | hit       | 217    | nan    |     160.5 |     nan   |
|      2 | KAIST      | LOX_case5   | B          |  6.5   | True    |  14.28  |  -0.4382 | 259.5   | 278.1   |      0.07164  | hit       | 259    | nan    |     157.3 |     nan   |
|      2 | KAIST      | LOX_case12  | A          |  1     | True    |  20.72  | -15      | 179.9   | 162.7   |     -0.09562  | hit       | 156    | nan    |     165.8 |     nan   |
|      2 | KAIST      | LOX_case12  | C2         |  5     | True    |  11.63  |   2.713  | 346.1   | 370.9   |      0.07164  | hit       | 332    | nan    |     156.9 |     nan   |
|      2 | KAIST      | LOX_case12  | B          |  6.5   | True    |  15.95  |   8.503  | 407.7   | 453.5   |      0.1123   | hit       | 401    | nan    |     154.9 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79  | False   |  22.82  |  12.58   |  26.29  |  43.74  |      0.6642   | hit       |  24.34 | nan    |     187.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79  | False   |  22.68  |  12.62   |  26.45  |  43.74  |      0.6537   | hit       |  24.34 | nan    |     187   |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79  | True    |  22.43  |  12.4    |  26.7   |  43.74  |      0.6381   | hit       |  24.34 | nan    |     187.7 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11  | False   |  13.98  |   7.669  |  36.4   |  47.89  |      0.3159   | hit       |  34.87 | nan    |     167.3 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11  | False   |  16.42  |   9.612  |  34.95  |  47.89  |      0.3702   | hit       |  34.37 | nan    |     157.1 |     nan   |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11  | True    |  14.69  |   8.091  |  35.86  |  47.89  |      0.3354   | hit       |  34.57 | nan    |     162.2 |     nan   |
