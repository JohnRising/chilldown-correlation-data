# Correlation as stated in the paper (Section 3, Table 2) against the simulation correlation (analysis/check_algorithm_table.py)

| case | orientation, g | states | regimes vapor / film / transition / nucleate / liquid | max rel. diff. of q'' |
|---|---|---|---|---|
| UF__c8 | None, 0 | 4000 | 986 / 2407 / 268 / 283 / 56 | 6.55e-13 |
| Darr__t31 | vertical, 9.81 | 4000 | 966 / 2441 / 265 / 278 / 50 | 4.80e-13 |
| KAIST__LN2_case6 | horizontal, 9.81 | 4000 | 984 / 2424 / 297 / 254 / 41 | 4.30e-13 |
| KAIST__LAr_case12 | horizontal, 9.81 | 4000 | 959 / 2215 / 395 / 383 / 48 | 6.58e-13 |
| KAIST__LOX_case1 | horizontal, 9.81 | 4000 | 1018 / 2165 / 378 / 387 / 52 | 1.52e-12 |
| GRC-H2__3b | vertical, 9.81 | 4000 | 1043 / 2803 / 64 / 53 / 37 | 3.96e-13 |
| GRC-CH4O2__T10_LCH4_in | horizontal, 9.81 | 4000 | 984 / 1892 / 541 / 532 / 51 | 1.67e-12 |
| NBS-LH2__fig02 | horizontal, 9.81 | 4000 | 1032 / 2831 / 55 / 53 / 29 | 1.85e-12 |

Largest relative difference: 1.85e-12. (The regime counts are approximate: transition and nucleate are split at the middle of the interval between T_sat and T_MFB.)
