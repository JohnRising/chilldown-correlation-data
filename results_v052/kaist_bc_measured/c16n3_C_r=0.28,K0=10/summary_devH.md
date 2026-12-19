# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `devH`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | KAIST     |         3 |         7 |       18.6 |         3 |           0.0613 |        0.0985 |     6 |       15.9 |       0.0795 |           17 |        0 |       0 |   0.929 |   0.409 | 0.669 |
|      1 | TIER 1    |         3 |         7 |       18.6 |       nan |           0.0613 |        0.0985 |   nan |       15.9 |       0.0795 |           17 |        0 |       0 |   0.929 |   0.409 | 0.669 |

## Runs

| dataset    |   tier | case        | run                          | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:-----------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__devH                 | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__devH                | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__devH                 | not run  | nan | 0.05 |    nan    |   nan   |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__devH              | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__devH              | not run  |  20 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__devH         | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__devH         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__devH         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__devH         | not run  |  30 | 2    |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__devH      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__devH      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__devH      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__devH      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__devH      | not run  |  30 | 0.5  |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__devH       | ok       |  28 | 0.25 |     31    |   291.2 |           0 |                 0 |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__devH      | ok       |  28 | 0.25 |     24.58 |   338   |           0 |                 0 |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__devH       | ok       |  28 | 0.25 |     27.91 |   209.2 |           0 |                 2 |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__devH       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__devH      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__devH       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__devH      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__devH       | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__devH      | not run  |  28 | 0.25 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__devH             | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__devH             | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__devH             | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__devH             | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__devH             | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__devH            | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__devH            | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__devH            | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__devH | not run  |  30 | 0.05 |    nan    |   nan   |         nan |               nan |         |

## Stations

|   tier | dataset   | case       | station   |   z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-----------|:----------|----:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | KAIST     | LN2_case6  | A         | 1   | True    |   10.92 |   -5.883 |  131.4  |  118.9  |      -0.09502 | hit       |    129 |  119   |     127.4 |     125.4 |
|      1 | KAIST     | LN2_case6  | B         | 6.5 | True    |   18.55 |   14.51  |  218.9  |  235.3  |       0.07502 | hit       |    217 |  184   |     133.4 |     213.3 |
|      1 | KAIST     | LAr_case12 | A         | 1   | True    |   19.04 |   11.68  |  125    |  154.5  |       0.2357  | hit       |    117 |  142   |     151.4 |     153.8 |
|      1 | KAIST     | LAr_case12 | B         | 6.5 | True    |   21.08 |   14.68  |  249.4  |  273.5  |       0.09665 | hit       |    234 |  nan   |     153.8 |     nan   |
|      1 | KAIST     | LOX_case1  | A         | 1   | True    |   13.79 |   -5.096 |   81.43 |   88.83 |       0.09079 | hit       |     76 |   88   |     168   |     156.8 |
|      1 | KAIST     | LOX_case1  | C2        | 5   | True    |   22.47 |   16.69  |  130.5  |  141.5  |       0.0841  | hit       |    129 |  141   |     161   |     158   |
|      1 | KAIST     | LOX_case1  | B         | 6.5 | True    |   24.14 |   20.55  |  152.8  |  154.7  |       0.01235 | hit       |    150 |  153.5 |     162.9 |     159.8 |
