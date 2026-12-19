# Development baseline: variant `c16n3:C_r=0.28,K0=10,grav=1,strat=1`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       11.9 |         1 |          0.00256 |        0.171  |     2 |       5.75 |       0.16   |        17.7  |        0 |       0 |   0.597 |  0.0171 | 0.307 |
|      1 | KAIST      |         3 |         7 |       16.9 |         3 |          0.0242  |        0.1    |     6 |      11.5  |       0.0569 |         8.21 |        0 |       0 |   0.844 |  0.161  | 0.503 |
|      1 | NBS-LH2    |         1 |         4 |       25.7 |         1 |          0.0154  |        0.0813 |     3 |       1.5  |       0.0228 |        17.8  |        0 |       0 |   1.29  |  0.103  | 0.694 |
|      1 | NBS-LH2sub |         5 |        20 |       28   |         5 |          0.0548  |        0.0596 |    11 |       1.95 |       0.0343 |        31.2  |        0 |       0 |   1.4   |  0.365  | 0.883 |
|      1 | NBS-LN2    |         3 |         0 |      nan   |         1 |          0.0565  |        0.0806 |     0 |     nan    |     nan      |       nan    |        0 |       0 | nan     |  0.376  | 0.376 |
|      2 | F2         |         1 |         1 |       12.4 |         1 |          0.0188  |        0.0188 |     1 |       0    |       0      |         8.13 |        0 |       0 |   0.622 |  0.126  | 0.374 |
|      2 | KAIST      |         6 |        14 |       19.4 |         6 |          0.0708  |        0.15   |    12 |      21.2  |       0.0676 |         9.02 |        0 |       0 |   0.968 |  0.472  | 0.72  |
|      1 | TIER 1     |        13 |        33 |       20.6 |       nan |          0.0307  |        0.0985 |   nan |       5.18 |       0.0686 |        18.7  |        0 |       0 |   1.03  |  0.205  | 0.553 |
|      2 | TIER 2     |         7 |        15 |       15.9 |       nan |          0.0448  |        0.0843 |   nan |      10.6  |       0.0338 |         8.57 |        0 |       0 |   0.795 |  0.299  | 0.547 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__devH                 | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__devH                | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     8.507 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__devH              | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |    40.55  |   128   |           0 |                 2 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |    28.66  |   400   |           0 |                 1 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |    19.94  |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |    22.41  |   208   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    35.14  |   150   |          14 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |    88.73  |   120   |           3 |                16 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |    19.97  |   104   |           1 |                 0 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |    25.24  |    70   |           2 |                 0 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |    56.1   |    45   |           1 |                 7 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    48.59  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    50.63  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    35.32  |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    44.67  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    60.07  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    60.94  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    52.06  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    53.48  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    72.57  |   590.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    35.7   |   150   |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |     z | local   |   rms_K |     bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|------:|:--------|--------:|-----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      2 | F2         | F2          | exit       |  0.61 | True    |  12.45  | -10.17     |  13.71  |  13.46  |     -0.01884  | hit       |  13.25 |  13.25 |     137.9 |    129.8  |
|      1 | NBS-LH2    | fig02       | s1         |  6.1  | True    |  29.09  |  20.12     |  26.14  |  20.82  |     -0.2037   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02       | s2         | 24.4  | True    |  27.99  |  19.08     |  42.94  |  43.07  |      0.002944 | hit       |  35.5  |  39    |     122.6 |    128.7  |
|      1 | NBS-LH2    | fig02       | s3         | 43    | True    |  14.36  | -13.43     |  65.56  |  58.8   |     -0.1031   | hit       |  58.5  |  57.5  |     130.6 |    126.6  |
|      1 | NBS-LH2    | fig02       | s4         | 60.35 | True    |  31.43  | -30.17     |  65.85  |  64.84  |     -0.01544  | hit       |  64.5  |  64.5  |     195   |    151.5  |
|      1 | NBS-LN2    | fig10       | s1         |  6.1  | False   |  20.32  | -12.25     |  84.49  |  77.6   |     -0.08163  | hit       |  81    | nan    |     131.8 |    nan    |
|      1 | NBS-LN2    | fig10       | s2         | 24.4  | False   |  45.12  |  30.77     | 178.9   | 179.5   |      0.003308 | hit       | nan    | 179.1  |     nan   |    111.5  |
|      1 | NBS-LN2    | fig10       | s3         | 43    | False   |  59.12  |  37.11     | 223.2   | 242.6   |      0.08719  | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10       | s4         | 60.35 | False   |  49.84  |  29.37     | nan     | 267.7   |    nan        | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11       | s1         |  6.1  | False   |  18.69  | -12.81     |  79.31  |  67.18  |     -0.153    | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s2         | 24.4  | False   |  70.1   |  63.87     | 128.2   | 145     |      0.1307   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s3         | 43    | False   |  62.35  |  50.49     | nan     | 190.3   |    nan        | none      | nan    | 168.9  |     nan   |    247.8  |
|      1 | NBS-LN2    | fig11       | s4         | 60.35 | False   |  53.33  |  26.56     | 199.6   | 213.5   |      0.06991  | hit       | 192.7  | 213.1  |     231.2 |    202.2  |
|      1 | NBS-LN2    | fig12       | s1         |  6.1  | False   |  12.76  |  -5.051    |  44.54  |  39.59  |     -0.1112   | hit       | nan    |  39.05 |     nan   |    127.9  |
|      1 | NBS-LN2    | fig12       | s2         | 24.4  | False   |  43.95  |  29.8      |  74.36  |  81.59  |      0.09711  | hit       | nan    |  81.12 |     nan   |    129.8  |
|      1 | NBS-LN2    | fig12       | s3         | 43    | False   |  25.39  |  12.4      | 115.7   | 113.9   |     -0.01513  | hit       | 102    | 113    |     166.1 |    135.1  |
|      1 | NBS-LN2    | fig12       | s4         | 60.35 | False   |  30.49  |   0.23     | 119.1   | 125.8   |      0.05646  | hit       | 113.3  | 124.6  |     283.5 |    267.5  |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1  | True    |  19.94  |  16.76     |  39.44  |  43.04  |      0.09111  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4  | True    |   9.586 |   2.813    |  94.9   |  91     |     -0.04111  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig03       | s3         | 43    | True    |  16.94  |  -8.81     | 129.7   | 123.8   |     -0.04545  | hit       | 125.8  | 121    |     130.6 |    201.9  |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35 | True    |  18.16  |  -9.231    | 139.5   | 136.2   |     -0.02341  | hit       | 137.2  | 135.5  |     212.8 |    232.2  |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1  | True    |  25.65  |  16.73     |  21.83  |  24.48  |      0.1214   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4  | True    |  24.25  |  16.13     |  49.43  |  50.91  |      0.03007  | hit       |  42.75 |  49    |     203.1 |    159.2  |
|      1 | NBS-LH2sub | fig04       | s3         | 43    | True    |  11.94  |   3.95     |  71.95  |  69.61  |     -0.03257  | hit       |  68.5  |  68    |     235.4 |    224.2  |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35 | True    |  30.97  |   3.708    |  72.56  |  76.47  |      0.0538   | hit       |  69.75 |  69.5  |     248.8 |    246.6  |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1  | True    |  23.67  |  19.06     |  18.65  |  18.79  |      0.00744  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4  | True    |  12.66  |   4.064    |  39.78  |  38.47  |     -0.03272  | hit       | nan    |  37    |     nan   |     85.83 |
|      1 | NBS-LH2sub | fig05       | s3         | 43    | True    |  22.62  | -20.48     |  56.57  |  52.92  |     -0.0646   | hit       |  52.25 |  51.5  |     129.4 |    101.4  |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35 | True    |  27.83  | -26.22     |  58.67  |  58.39  |     -0.004778 | hit       |  57.5  |  57.5  |     224.2 |    191.4  |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1  | True    |  30.43  |   4.709    |  12.99  |  14.1   |      0.08552  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4  | True    |  37.61  |  13.36     |  26.56  |  28.17  |      0.06046  | hit       | nan    |  27.25 |     nan   |    107.6  |
|      1 | NBS-LH2sub | fig06       | s3         | 43    | True    |  38.75  |  16.94     |  39.07  |  38.46  |     -0.01562  | hit       |  33.5  |  36.75 |     224   |    184    |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35 | True    |  81.88  |  42.08     |  38.88  |  42.69  |      0.09803  | hit       |  37.5  |  38.75 |     234.2 |    232.6  |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1  | True    |  32.79  |  15.85     |   8.463 |   9.588 |      0.1329   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4  | True    |  40.13  |  19.19     |  16.94  |  19.38  |      0.1441   | hit       |  15.5  |  18    |     132.4 |    212    |
|      1 | NBS-LH2sub | fig07       | s3         | 43    | True    |  25.68  |   2.765    |  25.64  |  25.85  |      0.008219 | hit       |  22.5  |  22.75 |     228   |    241    |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35 | True    |  28.55  | -13.49     |  25.87  |  28.44  |      0.09925  | hit       |  22.5  | nan    |     271.2 |    nan    |
|      1 | KAIST      | LN2_case6   | A          |  1    | True    |  18.73  | -10.93     | 131.4   | 101.5   |     -0.2275   | hit       | 129    |  99    |     127.4 |    121.8  |
|      1 | KAIST      | LN2_case6   | B          |  6.5  | True    |  15.67  |   9.829    | 218.9   | 228.5   |      0.04418  | hit       | 217    | nan    |     133.4 |    nan    |
|      1 | KAIST      | LAr_case12  | A          |  1    | True    |   9.607 |  -3.667    | 125     | 110.6   |     -0.1152   | hit       | 117    | 110    |     151.4 |    132.6  |
|      1 | KAIST      | LAr_case12  | B          |  6.5  | True    |  16.62  |  12.35     | 249.4   | 247.8   |     -0.006109 | hit       | 234    | 247    |     153.8 |    154.3  |
|      1 | KAIST      | LOX_case1   | A          |  1    | True    |  27.72  | -21.4      |  81.43  |  60.81  |     -0.2533   | hit       |  76    |  61    |     168   |    153.4  |
|      1 | KAIST      | LOX_case1   | C2         |  5    | True    |  12.32  |   4.788    | 130.5   | 126     |     -0.03439  | hit       | 129    | 126    |     161   |    156.6  |
|      1 | KAIST      | LOX_case1   | B          |  6.5  | True    |  17.53  |  11.03     | 152.8   | 149.4   |     -0.02233  | hit       | 150    | 149    |     162.9 |    157.7  |
|      2 | KAIST      | LN2_case4   | A          |  1    | True    |  11.4   |  -6.177    | 105.5   |  92.06  |     -0.1275   | hit       | 101    |  92    |     132.1 |    121.6  |
|      2 | KAIST      | LN2_case4   | B          |  6.5  | True    |  24.69  |  15.72     | 191.6   | 215.8   |      0.126    | hit       | 189.5  | nan    |     117.9 |    nan    |
|      2 | KAIST      | LN2_case13  | A          |  1    | True    |  26.16  | -17.41     | 165.8   | 122.8   |     -0.2598   | hit       | 165    | 123    |     124.8 |    108    |
|      2 | KAIST      | LN2_case13  | B          |  6.5  | True    |  10.09  |  -0.005314 | 307.7   | 289.1   |     -0.06021  | hit       | 295    | 289    |     133.5 |    129.3  |
|      2 | KAIST      | LAr_case4   | A          |  1    | True    |  17.8   | -10.47     | 161.3   | 125.6   |     -0.2217   | hit       | 148    | 125    |     143.7 |    135.9  |
|      2 | KAIST      | LAr_case4   | B          |  6.5  | True    |  16.29  |   5.543    | 328.1   | 305.5   |     -0.06895  | hit       | 314    | 305    |     155.7 |    154.6  |
|      2 | KAIST      | LAr_case10  | A          |  1    | True    |  15.24  |  -9.995    | 138     | 110     |     -0.2033   | hit       | 124    | 110    |     145.5 |    132    |
|      2 | KAIST      | LAr_case10  | B          |  6.5  | True    |  15.12  |   9.783    | 260.3   | 253     |     -0.02796  | hit       | nan    | 252    |     nan   |    154.5  |
|      2 | KAIST      | LOX_case5   | A          |  1    | True    |  26.91  | -15.74     | 116.4   |  85.48  |     -0.2658   | hit       | 106    |  85    |     172   |    141.2  |
|      2 | KAIST      | LOX_case5   | C2         |  5    | True    |  14.96  |  -1.347    | 222.1   | 197.6   |     -0.1104   | hit       | 217    | 197    |     160.5 |    157.9  |
|      2 | KAIST      | LOX_case5   | B          |  6.5  | True    |  18.44  |   2.257    | 259.5   | 240.3   |     -0.07421  | hit       | 259    | 240    |     157.3 |    157.7  |
|      2 | KAIST      | LOX_case12  | A          |  1    | True    |  33.35  | -22.17     | 179.9   | 114.9   |     -0.3616   | hit       | 156    | 114    |     165.8 |    150.5  |
|      2 | KAIST      | LOX_case12  | C2         |  5    | True    |  19.53  |   2.876    | 346.1   | 304.4   |     -0.1204   | hit       | 332    | 304    |     156.9 |    158.7  |
|      2 | KAIST      | LOX_case12  | B          |  6.5  | True    |  20.96  |   9.752    | 407.7   | 380.2   |     -0.0675   | hit       | 401    | 379    |     154.9 |    158.5  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79 | False   |  16.77  |   8.951    |  26.29  |  35.75  |      0.3601   | hit       |  24.34 |  34.84 |     187.3 |    192.6  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79 | False   |  16.63  |   8.994    |  26.45  |  35.75  |      0.3516   | hit       |  24.34 |  34.84 |     187   |    192.6  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79 | True    |  16.37  |   8.776    |  26.7   |  35.75  |      0.3388   | hit       |  24.34 |  34.84 |     187.7 |    192.6  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11 | False   |   7.524 |   3.067    |  36.4   |  35.77  |     -0.01719  | hit       |  34.87 |  33.62 |     167.3 |    192.4  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11 | False   |   8.68  |   5.01     |  34.95  |  35.77  |      0.0234   | hit       |  34.37 |  33.62 |     157.1 |    192.4  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11 | True    |   7.511 |   3.481    |  35.86  |  35.77  |     -0.002565 | hit       |  34.57 |  33.57 |     162.2 |    192.7  |
