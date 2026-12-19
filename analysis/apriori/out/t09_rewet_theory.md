Phase 2 / Task 3: zero-constant contact-temperature rewet rule
    rewet when the liquid-wall contact temperature falls to T_c:
    T_w,MFB = T_c + beta (T_c - T_l),  beta = e_l / e_w(T_w,MFB)  (iterated),  T_l = Tsat(P_local)
e_l = sqrt(k rho cp) of saturated liquid at P; e_w from NIST fits (304SS; OFHC copper RRR=50).
Compared with measured T_MFB, Henry(1974), T_hn+19 K, constant 134 K; upstream-offset diagnosis;
predictions for Cu/LN2, Cu/LH2, FEP-coated SS (Hartwig 2022 / Chung 2021), 1-g Darr tests,
and checks on digitized external data (Darr test 31/40 1 g, Hartwig F2 0.05 g, NBS 9264 Cu LN2).

Cu NIST fits at 30/77/130/293 K: k = [1444.  515.  416.  393.], cp = [ 26.5 195.9 303.2 389.1]

## per station

| case | st | P_kPa | Tsat | G_lag | T_mfb | T_mfb_TCmin | T_mfb_TCmax | Tc_rule | beta | Henry | Thn+19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | up | 382.3 | 90.69 | 289.5 | 129 | 124.4 | 131.6 | 129.1 | 0.08 | 133.5 | 133.9 |
| 9 | up | 449.7 | 92.66 | 293.3 | 140.1 | 132.6 | 142.1 | 128.9 | 0.08 | 132.6 | 134 |
| 9 | dn | 431.8 | 92.16 | 293.6 | 127.3 | 125.8 | 129.5 | 129 | 0.08 | 132.8 | 134 |
| 10 | up | 762 | 99.7 | 395.2 | 142.4 | 141.5 | 143.7 | 128.2 | 0.08 | 129.7 | 134.8 |
| 10 | dn | 573.2 | 95.77 | 235.4 | 133.3 | 132.5 | 134.5 | 128.6 | 0.08 | 131.3 | 134.3 |

## performance [K]

| model | mean_err | MAE | rmse | mean_err_up | mean_err_dn | MAE_up | MAE_dn |
|---|---|---|---|---|---|---|---|
| Tc_rule | -5.64 | 6.38 | 8.39 | -8.42 | -1.47 | 8.5 | 3.19 |
| Henry | -2.42 | 6.44 | 7.38 | -5.23 | 1.8 | 8.22 | 3.78 |
| Thn+19 | -0.21 | 5.26 | 5.74 | -2.95 | 3.89 | 6.18 | 3.89 |
| const134 | -0.41 | 5.4 | 5.99 | -3.18 | 3.74 | 6.51 | 3.74 |

## measured T_MFB under alternative definitions

| case | st | median_TC | first_TC | max_TC | min_TC | thr15 | thr3 | curv | station_mean_TC | Ti_inverse |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | up | 129 | 131.6 | 131.6 | 124.4 | 129.5 | 128.1 | 121 | 130.3 | 130.3 |
| 9 | dn | 127.3 | 127.3 | 129.5 | 125.8 | 127.3 | 127.1 | 125.3 | 116.4 | 116.5 |
| 9 | up | 140.1 | 142.1 | 142.1 | 132.6 | 140.7 | 139 | 131.9 | 142.9 | 142.9 |
| 10 | dn | 133.3 | 133.3 | 134.5 | 132.5 | 133.5 | 133.1 | 130.7 | 134.8 | 134.8 |
| 10 | up | 142.5 | 143.7 | 143.7 | 141.5 | 142.8 | 141.8 | 140.1 | 142.9 | 142.9 |

mean up-minus-dn offset by definition [K]: {'median_TC': 11.0, 'first_TC': 12.6, 'max_TC': 10.9, 'min_TC': 7.9, 'thr15': 11.3, 'thr3': 10.3, 'curv': 8.0, 'station_mean_TC': 17.3, 'Ti_inverse': 17.3}

## station differences (paired cases)

| case | dT_up_minus_dn | dP_kPa | dTsat | dG | t_mfb_up | t_mfb_dn | rule_up_minus_dn |
|---|---|---|---|---|---|---|---|
| 9 | 12.8 | 17.9 | 0.5 | -0.25 | 14 | 17.2 | -0.05 |
| 10 | 9.2 | 189 | 3.92 | 160 | 7.88 | 11.7 | -0.38 |

## predictions of the T_c-contact rule

| system | P_kPa | Tsat | Tc | beta | T_wMFB | dT_MFB |
|---|---|---|---|---|---|---|
| LN2 / 304SS | 101.3 | 77.35 | 126.2 | 0.09 | 130.7 | 53.35 |
| LN2 / Cu (OFHC) | 101.3 | 77.35 | 126.2 | 0.01 | 126.9 | 49.55 |
| LH2 / Cu (OFHC) | 101.3 | 20.37 | 33.14 | 0.01 | 33.31 | 12.94 |
| LH2 / 304SS | 101.3 | 20.37 | 33.14 | 0.22 | 35.92 | 15.55 |
| LN2 / FEP surface (semi-inf.) | 101.3 | 77.35 | 126.2 | 0.9 | 170.2 | 92.84 |
| LN2 / 304SS | 300 | 87.91 | 126.2 | 0.08 | 129.4 | 41.53 |
| LN2 / Cu (OFHC) | 300 | 87.91 | 126.2 | 0.01 | 126.7 | 38.79 |
| LH2 / Cu (OFHC) | 300 | 24.68 | 33.14 | 0.01 | 33.26 | 8.58 |
| LH2 / 304SS | 300 | 24.68 | 33.14 | 0.25 | 35.23 | 10.55 |
| LN2 / FEP surface (semi-inf.) | 300 | 87.91 | 126.2 | 0.82 | 157.7 | 69.76 |
| LN2 / 304SS | 600 | 96.38 | 126.2 | 0.08 | 128.5 | 32.16 |
| LN2 / Cu (OFHC) | 600 | 96.38 | 126.2 | 0.01 | 126.6 | 30.18 |
| LH2 / Cu (OFHC) | 600 | 28.26 | 33.14 | 0.02 | 33.22 | 4.97 |
| LH2 / 304SS | 600 | 28.26 | 33.14 | 0.28 | 34.53 | 6.28 |
| LN2 / FEP surface (semi-inf.) | 600 | 96.38 | 126.2 | 0.76 | 148.9 | 52.53 |

## FEP-coated SS (Chung 2021 thicknesses; k=0.195, rho=2150, cp~700 assumed)

| coating | thickness_um | t_semiinf_ms | T_surface_MFB_550kPa | T_metal_at_rewet | bare_SS_550kPa |
|---|---|---|---|---|---|
| 1L | 15.3 | 1.81 | 150 | 150.7 | 128.7 |
| 2L | 25.8 | 5.14 | 150 | 151.1 | 128.7 |
| 3L | 45.3 | 15.84 | 150 | 151.9 | 128.7 |
| 4L | 64.8 | 32.41 | 150 | 152.7 | 128.7 |

## external digitized data (indicative; same 2x-rate onset definition)

| data | fluid | wall | P_kPa | T_mfb_meas | peak_rate_ratio | Tc_rule | beta |
|---|---|---|---|---|---|---|---|
| Darr 1g test 31 up | LN2 | 304SS | 314.6 | 128.8 | 9.54 | 129.4 | 0.08 |
| Darr 1g test 31 dn | LN2 | 304SS | 314.6 | 128.5 | 6.15 | 129.4 | 0.08 |
| Darr 1g test 40 up | LN2 | 304SS | 325.9 | 129.9 | 6.92 | 129.3 | 0.08 |
| Darr 1g test 40 dn | LN2 | 304SS | 325.9 | 128.5 | 6.07 | 129.3 | 0.08 |
| Hartwig 2022 F2 exit (0.05 g) | LN2 | 304SS | 555.6 | 135.7 | 6.48 | 128.7 | 0.08 |
| NBS9264 fig10 z=6.1 m | LN2 | Cu | 236.3 | 131.8 | 4.84 | 126.8 | 0.01 |
| NBS9264 fig10 z=24.4 m | LN2 | Cu | 185.2 | 124.9 | 5.61 | 126.8 | 0.01 |
| NBS9264 fig11 z=6.1 m | LN2 | Cu | 318.4 | 120.6 | 1.73 | 126.7 | 0.01 |
| NBS9264 fig11 z=24.4 m | LN2 | Cu | 239.9 | 140.8 | 7.27 | 126.8 | 0.01 |
| NBS9264 fig12 z=6.1 m | LN2 | Cu | 546.3 | 135.1 | 2.16 | 126.6 | 0.01 |
| NBS9264 fig12 z=24.4 m | LN2 | Cu | 391.9 | 128.8 | 2.14 | 126.7 | 0.01 |
