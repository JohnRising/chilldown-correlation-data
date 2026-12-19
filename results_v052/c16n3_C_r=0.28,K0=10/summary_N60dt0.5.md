# Development baseline: variant `c16n3:C_r=0.28,K0=10`, resolution `N60dt0.5`

Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over data sets.

|   tier | dataset   |   n_cases |   n_local |   rms_mean |   n_whole |   tcd_whole_MARE |   tcd_st_MARE |   n_q |   tq_MAE_s |   tq_MAE_rel |   knee_MAE_K |   misses |   false |   J_rms |   J_tcd |     J |
|-------:|:----------|----------:|----------:|-----------:|----------:|-----------------:|--------------:|------:|-----------:|-------------:|-------------:|---------:|--------:|--------:|--------:|------:|
|      1 | NBS-LH2   |         1 |         4 |       22.1 |         1 |           0.0147 |        0.0898 |     3 |       1.75 |       0.0266 |         12.7 |        0 |       0 |    1.11 |   0.098 | 0.602 |
|      1 | TIER 1    |         1 |         4 |       22.1 |       nan |           0.0147 |        0.0898 |   nan |       1.75 |       0.0266 |         12.7 |        0 |       0 |    1.11 |   0.098 | 0.602 |

## Runs

| dataset    |   tier | case        | run                              | status   |   N |   dt |   solve_s |   t_end |   n_stalled |   outer_cap_steps | error   |
|:-----------|-------:|:------------|:---------------------------------|:---------|----:|-----:|----------:|--------:|------------:|------------------:|:--------|
| UF         |      1 | c1          | UF__c1__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c2          | UF__c2__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c3          | UF__c3__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c4          | UF__c4__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c5          | UF__c5__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c6          | UF__c6__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c7          | UF__c7__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c8          | UF__c8__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c9          | UF__c9__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| UF         |      1 | c10         | UF__c10__N60dt0.5                | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| F2         |      2 | F2          | F2__F2__N60dt0.5                 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t31         | Darr__t31__N60dt0.5              | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| Darr       |      2 | t40         | Darr__t40__N60dt0.5              | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2    |      1 | fig02       | NBS-LH2__fig02__N60dt0.5         | ok       |  60 |  0.5 |     82.33 |     128 |           0 |                 2 |         |
| NBS-LN2    |      1 | fig10       | NBS-LN2__fig10__N60dt0.5         | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig11       | NBS-LN2__fig11__N60dt0.5         | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LN2    |      1 | fig12       | NBS-LN2__fig12__N60dt0.5         | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig03       | NBS-LH2sub__fig03__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig04       | NBS-LH2sub__fig04__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig05       | NBS-LH2sub__fig05__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig06       | NBS-LH2sub__fig06__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| NBS-LH2sub |      1 | fig07       | NBS-LH2sub__fig07__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LN2_case6   | KAIST__LN2_case6__N60dt0.5       | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LAr_case12  | KAIST__LAr_case12__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      1 | LOX_case1   | KAIST__LOX_case1__N60dt0.5       | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case4   | KAIST__LN2_case4__N60dt0.5       | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LN2_case13  | KAIST__LN2_case13__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case4   | KAIST__LAr_case4__N60dt0.5       | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LAr_case10  | KAIST__LAr_case10__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case5   | KAIST__LOX_case5__N60dt0.5       | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| KAIST      |      2 | LOX_case12  | KAIST__LOX_case12__N60dt0.5      | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 1b          | GRC-H2__1b__N60dt0.5             | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      1 | 3b          | GRC-H2__3b__N60dt0.5             | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 6b          | GRC-H2__6b__N60dt0.5             | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 7b          | GRC-H2__7b__N60dt0.5             | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 8b          | GRC-H2__8b__N60dt0.5             | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 12b         | GRC-H2__12b__N60dt0.5            | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 15b         | GRC-H2__15b__N60dt0.5            | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-H2     |      2 | 16b         | GRC-H2__16b__N60dt0.5            | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |
| GRC-CH4O2  |      1 | T10_LCH4_in | GRC-CH4O2__T10_LCH4_in__N60dt0.5 | not run  |  60 |  0.5 |    nan    |     nan |         nan |               nan |         |

## Stations

|   tier | dataset   | case   | station   |     z | local   |   rms_K |   bias_K |   tcd_d |   tcd_m |   tcd_err_rel | outcome   |   tq_d |   tq_m |   Tknee_d |   Tknee_m |
|-------:|:----------|:-------|:----------|------:|:--------|--------:|---------:|--------:|--------:|--------------:|:----------|-------:|-------:|----------:|----------:|
|      1 | NBS-LH2   | fig02  | s1        |  6.1  | True    |   21.8  |    11.79 |   26.14 |   20.22 |      -0.2265  | hit       |  nan   | nan    |     nan   |     nan   |
|      1 | NBS-LH2   | fig02  | s2        | 24.4  | True    |   26.93 |    18.65 |   42.94 |   42.42 |      -0.01207 | hit       |   35.5 |  39.5  |     122.6 |     126.7 |
|      1 | NBS-LH2   | fig02  | s3        | 43    | True    |   15.3  |   -12.76 |   65.56 |   58.62 |      -0.1059  | hit       |   58.5 |  57.25 |     130.6 |     122.3 |
|      1 | NBS-LH2   | fig02  | s4        | 60.35 | True    |   24.5  |   -23.73 |   65.85 |   64.88 |      -0.0147  | hit       |   64.5 |  64.5  |     195   |     169.2 |
