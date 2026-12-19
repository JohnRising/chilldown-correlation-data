## measured vs predicted T_MFB [K] per station

| case | st | P_kPa | Tsat | G_lag | We_D | x_eq | T_mfb | T_mfb_TCmin | T_mfb_TCmax | T_mfb_unc | dT_mfb | T_hn Lienhard | contact: T_c = T_hn(Lienhard) | T_spinodal vdW(P) | contact: T_c = T_sp,vdW | T_spinodal EOS(P) [indicative] | contact: T_c = T_sp,EOS | 27/32 Tc (Spiegler) | Henry(1974) on T_hn-contact base | Berenson 1g | Henry on Berenson 1g | Berenson 0.01g | Darr-Hartwig simpl.: 0.844Tc(1+0.060We^0.208) | Darr 2019 full (B-factor, S=1) | De Salve-Panella |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | up | 382.3 | 90.69 | 289.5 | 221.3 | 0.01 | 129 | 124.4 | 131.6 | 6.12 | 38.32 | 115.1 | 117.2 | 108.3 | 109.9 | 119.8 | 122.3 | 106.5 | 133.5 | 171.9 | 191.9 | 220.9 | 126.2 | 117.1 | 126.2 |
| 9 | up | 449.7 | 92.66 | 293.3 | 247.3 | 0.01 | 140.1 | 132.6 | 142.1 | 12.36 | 47.42 | 115.2 | 117.2 | 108.6 | 110 | 119.8 | 122.1 | 106.5 | 132.6 | 179 | 198.6 | 230.5 | 126.6 | 115.9 | 123.9 |
| 9 | dn | 431.8 | 92.16 | 293.6 | 242.3 | 0.02 | 127.3 | 125.8 | 129.5 | 4.08 | 35.09 | 115.2 | 117.2 | 108.5 | 110 | 119.8 | 122.2 | 106.5 | 132.8 | 177.2 | 196.9 | 228.1 | 126.5 | 116.2 | 124.5 |
| 10 | up | 762 | 99.7 | 395.2 | 636.7 | 0.01 | 142.4 | 141.5 | 143.7 | 2.97 | 42.76 | 116 | 117.3 | 110.1 | 111 | 120 | 121.6 | 106.5 | 129.7 | 201.2 | 219.1 | 260 | 131 | 111.4 | 116.9 |
| 10 | dn | 573.2 | 95.77 | 235.4 | 184.1 | 0.01 | 133.3 | 132.5 | 134.5 | 2.2 | 37.48 | 115.5 | 117.2 | 109.2 | 110.4 | 119.9 | 121.9 | 106.5 | 131.3 | 189.3 | 208.2 | 244.4 | 125.4 | 113.6 | 118 |

## model performance (K)

| model | mean_err_K | mae_K | max_abs_K | mape_dT | corr_with_meas |
|---|---|---|---|---|---|
| T_hn Lienhard | -19 | 19 | 26.4 | 46.5 | 0.7 |
| contact: T_c = T_hn(Lienhard) | -17.2 | 17.2 | 25.1 | 41.9 | 0.61 |
| T_spinodal vdW(P) | -25.5 | 25.5 | 32.3 | 62.7 | 0.7 |
| contact: T_c = T_sp,vdW | -24.2 | 24.2 | 31.4 | 59.4 | 0.7 |
| T_spinodal EOS(P) [indicative] | -14.6 | 14.6 | 22.5 | 35.2 | 0.7 |
| contact: T_c = T_sp,EOS | -12.4 | 12.4 | 20.9 | 29.8 | -0.7 |
| 27/32 Tc (Spiegler) | -27.9 | 27.9 | 36 | 68.9 | -0 |
| Henry(1974) on T_hn-contact base | -2.42 | 6.44 | 12.7 | 15.7 | -0.7 |
| Berenson 1g | 49.3 | 49.3 | 58.7 | 125 | 0.7 |
| Henry on Berenson 1g | 68.5 | 68.5 | 76.7 | 173 | 0.7 |
| Berenson 0.01g | 102 | 102 | 118 | 258 | 0.7 |
| Darr-Hartwig simpl.: 0.844Tc(1+0.060We^0.208) | -7.28 | 7.28 | 13.5 | 17.1 | 0.67 |
| Darr 2019 full (B-factor, S=1) | -19.6 | 19.6 | 31 | 47.7 | -0.69 |
| De Salve-Panella | -12.5 | 12.5 | 25.5 | 30 | -0.59 |

## data trends

```
dT_MFB = 58.1 + -9.56 ln G + 6.41 ln P[kPa] + -8.4*dn
T_MFB = 19.5 + 1.25 Tsat + -6.5*dn  (R2=0.77)
up - dn (cases [9, 10]): [12.8, 9.2] K, mean 11.0 K
all-trace T_MFB (2x): mean 134.0 K, sd 6.5 K; station medians: mean 134.4 K, sd 6.7 K

one-constant rewet rules (LOCO by case):
                       rule     mean     sd  loco_rmse_K
0                 T_MFB [K]  134.413  6.680        6.914
1          T_MFB - Tsat [K]   40.216  4.890        4.507
2          T_MFB - T_hn [K]   19.014  6.413        6.533
3      T_contact at MFB [K]  131.484  6.509        7.291
4                T_MFB / Tc    1.065  0.053        6.914
5  (T_MFB-Tsat)/(T_hn-Tsat)    1.943  0.446        9.843

quench-front velocity between stations (2x-onset times):
   case  dt_s  U_qf_mm_s  u_l_mm_s
0     9  3.24      77.71    401.26
1    10  3.86      65.26    571.74
```

contact-temperature amplification e_l/e_w (LN2 on 304SS at T_hn): 0.081-0.087; Baumeister B: 0.708-0.713
