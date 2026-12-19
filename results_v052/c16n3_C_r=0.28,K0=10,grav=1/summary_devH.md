# Development baseline: variant `c16n3:C_r=0.28,K0=10,grav=1`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset    |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:-----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | GRC-CH4O2  |         1 |         2 |       9.94 |         1 |           0.0216 |        0.109  |     2 |       5.25 |       0.146  |         18.9 |        0 |       0 |   0.497 |   0.144 | 0.321 |
|      1 | KAIST      |         3 |         7 |      32.4  |         3 |           0.052  |        0.251  |     6 |      24.5  |       0.113  |          6.2 |        0 |       0 |   1.62  |   0.347 | 0.984 |
|      1 | NBS-LH2    |         1 |         4 |      25.8  |         1 |           0.0153 |        0.0824 |     3 |       1.5  |       0.0228 |         17.2 |        0 |       0 |   1.29  |   0.102 | 0.695 |
|      1 | NBS-LH2sub |         5 |        20 |      29.8  |         5 |           0.0597 |        0.0622 |    11 |       2.23 |       0.0373 |         28.3 |        0 |       0 |   1.49  |   0.398 | 0.945 |
|      1 | NBS-LN2    |         3 |         0 |     nan    |         1 |           0.0535 |        0.102  |     0 |     nan    |     nan      |        nan   |        0 |       0 | nan     |   0.357 | 0.357 |
|      2 | F2         |         1 |         1 |      12.8  |         1 |           0.0241 |        0.0241 |     1 |       0    |       0      |          8.5 |        0 |       0 |   0.638 |   0.161 | 0.399 |
|      2 | KAIST      |         6 |        14 |      32.7  |         6 |           0.107  |        0.289  |    12 |      49.5  |       0.164  |         25.5 |        0 |       0 |   1.63  |   0.715 | 1.17  |
|      1 | TIER 1     |        13 |        33 |      24.5  |       nan |           0.0404 |        0.121  |   nan |       8.37 |       0.0799 |         17.6 |        0 |       0 |   1.22  |   0.27  | 0.66  |
|      2 | TIER 2     |         7 |        15 |      22.7  |       nan |           0.0657 |        0.157  |   nan |      24.8  |       0.082  |         17   |        0 |       0 |   1.14  |   0.438 | 0.787 |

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
| F2         |      2 | F2          | F2__F2__devH                 | ok       | nan | 0.05 |     7.547 |    19.7 |           0 |                 0 |         |
| Darr       |      2 | t31         | Darr__t31__devH              | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__devH              | not run  |  20 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | ok       |  30 | 0.5  |    34.32  |   128   |           0 |                 2 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | ok       |  30 | 2    |    27.55  |   400   |           0 |                 1 |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | ok       |  30 | 2    |    21.5   |   384   |           0 |                 0 |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | ok       |  30 | 2    |    20.59  |   208   |           0 |                 1 |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | ok       |  30 | 0.5  |    24.53  |   150   |           6 |                 0 |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | ok       |  30 | 0.5  |    58.6   |   120   |           4 |                 9 |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | ok       |  30 | 0.5  |    42.28  |   104   |           0 |                 3 |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | ok       |  30 | 0.5  |    25.37  |    70   |           2 |                 1 |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | ok       |  30 | 0.5  |    55.71  |    45   |           1 |                 7 |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |    49.36  |   291.2 |           0 |                 1 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |    51.45  |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |    34.79  |   209.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | ok       |  28 | 0.25 |    46.03  |   259.2 |           0 |                 0 |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | ok       |  28 | 0.25 |    59.59  |   423.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | ok       |  28 | 0.25 |    62.28  |   449.8 |           0 |                 0 |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | ok       |  28 | 0.25 |    52.38  |   340.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | ok       |  28 | 0.25 |    50.73  |   387.5 |           0 |                 0 |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | ok       |  28 | 0.25 |    68.28  |   590.2 |           0 |                 0 |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |   nan     |   nan   |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | ok       |  30 | 0.05 |    31.8   |   150   |           0 |                 0 |         |

## Stations

|   tier | dataset    | case        | station    |     z | local   |   rms_K |    bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:-----------|:------------|:-----------|------:|:--------|--------:|----------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      2 | F2         | F2          | exit       |  0.61 | True    |  12.75  | -10.54    |  13.71  |  13.38  |     -0.02409  | hit       |  13.25 |  13.25 |     137.9 |    129.4  |
|      1 | NBS-LH2    | fig02       | s1         |  6.1  | True    |  29.17  |  20.1     |  26.14  |  20.69  |     -0.2084   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2    | fig02       | s2         | 24.4  | True    |  28.02  |  19.02    |  42.94  |  43.02  |      0.001772 | hit       |  35.5  |  39    |     122.6 |    128.8  |
|      1 | NBS-LH2    | fig02       | s3         | 43    | True    |  14.5   | -13.48    |  65.56  |  58.74  |     -0.104    | hit       |  58.5  |  57.75 |     130.6 |    121.5  |
|      1 | NBS-LH2    | fig02       | s4         | 60.35 | True    |  31.37  | -30.09    |  65.85  |  64.84  |     -0.01534  | hit       |  64.5  |  64.25 |     195   |    158.8  |
|      1 | NBS-LN2    | fig10       | s1         |  6.1  | False   |  22.53  | -10.44    |  84.49  |  70.67  |     -0.1636   | hit       |  81    |  66.6  |     131.8 |    128.4  |
|      1 | NBS-LN2    | fig10       | s2         | 24.4  | False   |  47.74  |  30.37    | 178.9   | 169.5   |     -0.05255  | hit       | nan    | 168.9  |     nan   |    129.2  |
|      1 | NBS-LN2    | fig10       | s3         | 43    | False   |  62.77  |  39.28    | 223.2   | 243.6   |      0.09172  | hit       | 196.6  | nan    |     136.5 |    nan    |
|      1 | NBS-LN2    | fig10       | s4         | 60.35 | False   |  53.04  |  30.87    | nan     | 269.6   |    nan        | none      | 236.3  | nan    |     215.2 |    nan    |
|      1 | NBS-LN2    | fig11       | s1         |  6.1  | False   |  21.6   | -13.1     |  79.31  |  59.52  |     -0.2495   | hit       | nan    |  58.8  |     nan   |    115.2  |
|      1 | NBS-LN2    | fig11       | s2         | 24.4  | False   |  73.57  |  66.79    | 128.2   | 136.9   |      0.06763  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s3         | 43    | False   |  67.59  |  54.29    | nan     | 192.8   |    nan        | none      | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LN2    | fig11       | s4         | 60.35 | False   |  58.99  |  31.17    | 199.6   | 215.5   |      0.07958  | hit       | 192.7  | 215.2  |     231.2 |    209.3  |
|      1 | NBS-LN2    | fig12       | s1         |  6.1  | False   |  13.76  |  -5.035   |  44.54  |  38.22  |     -0.1419   | hit       | nan    |  37.4  |     nan   |    122.3  |
|      1 | NBS-LN2    | fig12       | s2         | 24.4  | False   |  45.68  |  31.79    |  74.36  |  83.57  |      0.1238   | hit       | nan    |  83.05 |     nan   |    128.9  |
|      1 | NBS-LN2    | fig12       | s3         | 43    | False   |  25.9   |  13.13    | 115.7   | 115.5   |     -0.001084 | hit       | 102    | 114.9  |     166.1 |    130.3  |
|      1 | NBS-LN2    | fig12       | s4         | 60.35 | False   |  29.86  |  -0.07931 | 119.1   | 125.5   |      0.05353  | hit       | 113.3  | 124.6  |     283.5 |    267.5  |
|      1 | NBS-LH2sub | fig03       | s1         |  6.1  | True    |  20.13  |  16.86    |  39.44  |  41.6   |      0.05469  | hit       | nan    |  41.5  |     nan   |     37.71 |
|      1 | NBS-LH2sub | fig03       | s2         | 24.4  | True    |   9.926 |   1.699   |  94.9   |  89.58  |     -0.05608  | hit       | nan    |  89.5  |     nan   |     40.06 |
|      1 | NBS-LH2sub | fig03       | s3         | 43    | True    |  19.29  |  -9.808   | 129.7   | 122.4   |     -0.05667  | hit       | 125.8  | 120.2  |     130.6 |    196.9  |
|      1 | NBS-LH2sub | fig03       | s4         | 60.35 | True    |  22.82  | -10.66    | 139.5   | 135.2   |     -0.03076  | hit       | 137.2  | 134.5  |     212.8 |    235.8  |
|      1 | NBS-LH2sub | fig04       | s1         |  6.1  | True    |  25.68  |  16.62    |  21.83  |  24.37  |      0.1164   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig04       | s2         | 24.4  | True    |  23.59  |  15.68    |  49.43  |  50.5   |      0.02175  | hit       |  42.75 |  48.5  |     203.1 |    169.3  |
|      1 | NBS-LH2sub | fig04       | s3         | 43    | True    |  11.1   |   3.258   |  71.95  |  69.22  |     -0.03803  | hit       |  68.5  |  67.75 |     235.4 |    224.7  |
|      1 | NBS-LH2sub | fig04       | s4         | 60.35 | True    |  29.9   |   2.86    |  72.56  |  76.27  |      0.05112  | hit       |  69.75 |  69.5  |     248.8 |    244.7  |
|      1 | NBS-LH2sub | fig05       | s1         |  6.1  | True    |  23.7   |  18.98    |  18.65  |  18.8   |      0.00842  | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig05       | s2         | 24.4  | True    |  11.21  |   1.329   |  39.78  |  38.07  |     -0.04302  | hit       | nan    |  36.75 |     nan   |     77.34 |
|      1 | NBS-LH2sub | fig05       | s3         | 43    | True    |  31.75  | -27.11    |  56.57  |  51.8   |     -0.08439  | hit       |  52.25 |  50.75 |     129.4 |    129.7  |
|      1 | NBS-LH2sub | fig05       | s4         | 60.35 | True    |  46.19  | -43.92    |  58.67  |  57.33  |     -0.02281  | hit       |  57.5  |  56.5  |     224.2 |    183.6  |
|      1 | NBS-LH2sub | fig06       | s1         |  6.1  | True    |  30.65  |   4.985   |  12.99  |  14.22  |      0.0951   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig06       | s2         | 24.4  | True    |  38.94  |  14.4     |  26.56  |  28.28  |      0.06444  | hit       | nan    |  27.5  |     nan   |    110.9  |
|      1 | NBS-LH2sub | fig06       | s3         | 43    | True    |  40.56  |  18.39    |  39.07  |  38.49  |     -0.01482  | hit       |  33.5  |  36.75 |     224   |    187    |
|      1 | NBS-LH2sub | fig06       | s4         | 60.35 | True    |  83.94  |  44.08    |  38.88  |  42.77  |      0.1      | hit       |  37.5  |  38.5  |     234.2 |    236.7  |
|      1 | NBS-LH2sub | fig07       | s1         |  6.1  | True    |  32.79  |  15.87    |   8.463 |   9.591 |      0.1332   | hit       | nan    | nan    |     nan   |    nan    |
|      1 | NBS-LH2sub | fig07       | s2         | 24.4  | True    |  40.15  |  19.2     |  16.94  |  19.38  |      0.1442   | hit       |  15.5  |  18    |     132.4 |    212.1  |
|      1 | NBS-LH2sub | fig07       | s3         | 43    | True    |  25.7   |   2.774   |  25.64  |  25.85  |      0.008256 | hit       |  22.5  |  22.75 |     228   |    241    |
|      1 | NBS-LH2sub | fig07       | s4         | 60.35 | True    |  28.55  | -13.49    |  25.87  |  28.44  |      0.09925  | hit       |  22.5  | nan    |     271.2 |    nan    |
|      1 | KAIST      | LN2_case6   | A          |  1    | True    |  38.41  | -25.93    | 131.4   |  64.54  |     -0.5089   | hit       | 129    |  64    |     127.4 |    113.6  |
|      1 | KAIST      | LN2_case6   | B          |  6.5  | True    |  26.17  |  17.65    | 218.9   | 214.7   |     -0.0192   | hit       | 217    | 214    |     133.4 |    132.6  |
|      1 | KAIST      | LAr_case12  | A          |  1    | True    |  37.31  | -23.55    | 125     |  61.95  |     -0.5044   | hit       | 117    |  61    |     151.4 |    135.3  |
|      1 | KAIST      | LAr_case12  | B          |  6.5  | True    |  28.64  |  18.56    | 249.4   | 231.9   |     -0.07014  | hit       | 234    | 231    |     153.8 |    156.7  |
|      1 | KAIST      | LOX_case1   | A          |  1    | True    |  45.52  | -34.77    |  81.43  |  42.09  |     -0.4831   | hit       |  76    | nan    |     168   |    nan    |
|      1 | KAIST      | LOX_case1   | C2         |  5    | True    |  24.73  |   9.741   | 130.5   | 117     |     -0.1035   | hit       | 129    | 117    |     161   |    159.4  |
|      1 | KAIST      | LOX_case1   | B          |  6.5  | True    |  26.3   |  15.18    | 152.8   | 142.6   |     -0.06659  | hit       | 150    | 142    |     162.9 |    161    |
|      2 | KAIST      | LN2_case4   | A          |  1    | True    |  34.19  | -23.99    | 105.5   |  60.02  |     -0.4311   | hit       | 101    |  60    |     132.1 |    111.4  |
|      2 | KAIST      | LN2_case4   | B          |  6.5  | True    |  36.23  |  28.65    | 191.6   | 201.2   |      0.04995  | hit       | 189.5  | nan    |     117.9 |    nan    |
|      2 | KAIST      | LN2_case13  | A          |  1    | True    |  42.68  | -28.3     | 165.8   |  78.2   |     -0.5284   | hit       | 165    |  78    |     124.8 |    122.7  |
|      2 | KAIST      | LN2_case13  | B          |  6.5  | True    |  21.88  |   2.729   | 307.7   | 269     |     -0.1258   | hit       | 295    | 268    |     133.5 |    190.1  |
|      2 | KAIST      | LAr_case4   | A          |  1    | True    |  41.93  | -26.37    | 161.3   |  72.15  |     -0.5528   | hit       | 148    |  72    |     143.7 |    142.2  |
|      2 | KAIST      | LAr_case4   | B          |  6.5  | True    |  29.49  |   7.995   | 328.1   | 283.1   |     -0.1373   | hit       | 314    | 282    |     155.7 |    218.4  |
|      2 | KAIST      | LAr_case10  | A          |  1    | True    |  43.67  | -30.04    | 138     |  61.45  |     -0.5548   | hit       | 124    |  61    |     145.5 |    134.5  |
|      2 | KAIST      | LAr_case10  | B          |  6.5  | True    |  29.87  |  15.73    | 260.3   | 235.8   |     -0.0939   | hit       | nan    | 235    |     nan   |    221.5  |
|      2 | KAIST      | LOX_case5   | A          |  1    | True    |  35.55  | -19.88    | 116.4   |  61.21  |     -0.4742   | hit       | 106    |  61    |     172   |    150.7  |
|      2 | KAIST      | LOX_case5   | C2         |  5    | True    |  23.33  |   0.6201  | 222.1   | 184     |     -0.1716   | hit       | 217    | 184    |     160.5 |    202.9  |
|      2 | KAIST      | LOX_case5   | B          |  6.5  | True    |  25.51  |   3.112   | 259.5   | 227.4   |     -0.1239   | hit       | 259    | 227    |     157.3 |    201.4  |
|      2 | KAIST      | LOX_case12  | A          |  1    | True    |  39.98  | -24.04    | 179.9   |  87     |     -0.5164   | hit       | 156    |  87    |     165.8 |    154.6  |
|      2 | KAIST      | LOX_case12  | C2         |  5    | True    |  26.48  |   3.154   | 346.1   | 284.6   |     -0.1777   | hit       | 332    | 284    |     156.9 |    171.4  |
|      2 | KAIST      | LOX_case12  | B          |  6.5  | True    |  26.79  |   9.663   | 407.7   | 361.8   |     -0.1126   | hit       | 401    | 360    |     154.9 |    173.2  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_top    |  2.79 | False   |   9.139 |   4.752   |  26.29  |  31.94  |      0.2152   | hit       |  24.34 |  26.34 |     187.3 |    193.7  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2_bottom |  2.79 | False   |   9.038 |   4.795   |  26.45  |  31.94  |      0.2076   | hit       |  24.34 |  26.34 |     187   |    193.7  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st2        |  2.79 | True    |   8.927 |   4.584   |  26.7   |  31.94  |      0.1962   | hit       |  24.34 |  26.59 |     187.7 |    193.7  |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_top    |  4.11 | False   |  11.9   |  -0.5138  |  36.4   |  35.09  |     -0.03595  | hit       |  34.87 |  26.12 |     167.3 |    195    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4_bottom |  4.11 | False   |  10.45  |   1.429   |  34.95  |  35.09  |      0.003859 | hit       |  34.37 |  26.12 |     157.1 |    195    |
|      1 | GRC-CH4O2  | T10_LCH4_in | st4        |  4.11 | True    |  10.96  |  -0.1055  |  35.86  |  35.09  |     -0.02161  | hit       |  34.57 |  26.32 |     162.2 |    194    |
