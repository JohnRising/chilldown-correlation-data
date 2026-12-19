Phase 5: family of pressure-dependent, corresponding-states rewet rules; one constant each fitted on
the 11 UF low-g stations (leave-one-TEST-out); pressure slopes; predictions for NBS 9264 copper lines.

Every rule defines a liquid-side contact temperature T* and the wall temperature follows from the
semi-infinite contact relation  T_MFB = T* + beta (T* - T_l),  beta = e_l/e_w(T_MFB) (iterated),
T_l = Tsat (saturated inlet).  T_hn = Tc (0.905 + 0.095 Tr^8), Tr = Tsat/Tc (Lienhard 1976, reduced).
  R0  T* = Tc                                    (Phase-2 rule, 0 constants)
  R1a T* = T_hn + a (Tc - T_hn)                  (a = 1 -> R0)
  R1b T* = Tsat + c (T_hn - Tsat)
  R2  T* = Tsat + k (Tc - Tsat)                  (reduced linear)
  R3  Henry (1974) on T_B = T_hn:  T* = T_B + A (T_B - T_l) X^0.6, X = (e_l/e_w) h_fg/(c_w (T_B - Tsat))  (A fitted; Henry 0.42)
  R4  T* = Tsat + d Tc                           (constant reduced superheat; slope 1)
  R5  T* = T_hn + e Tc                           (constant reduced offset above T_hn)

data slope dT_MFB/dTsat (station dummy; test bootstrap): {"all": 1.246916224005715, "all_ci": [0.6134897630921762, 5.616302034565898], "hiP": 1.246916224005715, "hiP_ci": [0.6134897630921762, 5.616302034565898]}

| rule | const | mean_err | MAE | rmse | loto_rmse | up_bias | dn_bias | slope_vs_Tsat | T_100kPa | T_300kPa | T_750kPa |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R0 |  | -5.641 | 6.375 | 8.386 | 8.386 | -8.424 | -1.465 | -0.101 | 130.7 | 129.4 | 128.2 |
| R1a | 1.476 | -0.155 | 5.704 | 6.34 | 7.407 | -2.955 | 4.046 | -0.157 | 136.7 | 135.2 | 133.4 |
| R1b | 1.72 | -0.857 | 6.708 | 7.688 | 9.096 | -3.696 | 3.403 | -0.673 | 146.8 | 138.1 | 130.1 |
| R2 | 1.15 | -0.507 | 5.798 | 6.611 | 7.645 | -3.315 | 3.705 | -0.262 | 138.6 | 135.6 | 132.5 |
| R3 | 0.505 | -0.46 | 6.094 | 7.043 | 8.342 | -3.282 | 3.772 | -0.437 | 142.2 | 136.8 | 131.7 |
| R4 | 0.295 | -0.002 | 3.955 | 4.401 | 4.529 | -2.624 | 3.931 | 0.964 | 118.2 | 128.4 | 139.5 |
| R5 | 0.127 | -0.004 | 5.456 | 5.944 | 6.869 | -2.752 | 4.119 | 0.013 | 135.4 | 134.5 | 134.5 |

## predictions, copper wall (NBS 9264 drive pressures)

| fluid | P_atm | Tsat | R0 | R1a | R1b | R2 | R3 | R4 | R5 | beta_Cu_R0 |
|---|---|---|---|---|---|---|---|---|---|---|
| Nitrogen | 1 | 77.35 | 126.9 | 132.6 | 142.1 | 134.3 | 123.6 | 115.2 | 131.3 | 0.01 |
| Nitrogen | 2.5 | 86.07 | 126.7 | 132.2 | 136.1 | 132.8 | 122.3 | 123.8 | 131.4 | 0.01 |
| Nitrogen | 3.4 | 89.47 | 126.7 | 132.1 | 133.9 | 132.3 | 121.9 | 127.2 | 131.6 | 0.01 |
| Nitrogen | 4.2 | 91.98 | 126.6 | 131.9 | 132.4 | 131.8 | 121.6 | 129.7 | 131.7 | 0.01 |
| Nitrogen | 5.9 | 96.33 | 126.6 | 131.7 | 129.9 | 131.1 | 121.3 | 134.1 | 132.1 | 0.01 |
| Hydrogen | 1 | 20.37 | 33.31 | 34.79 | 37.23 | 35.24 | 44.93 | 30.3 | 34.45 | 0.01 |
| Hydrogen | 2.5 | 23.92 | 33.27 | 34.67 | 34.91 | 34.67 | 43.55 | 33.84 | 34.59 | 0.01 |
| Hydrogen | 4.2 | 26.39 | 33.24 | 34.51 | 33.57 | 34.27 | 42.2 | 36.32 | 34.84 | 0.01 |
| Hydrogen | 5.1 | 27.42 | 33.23 | 34.41 | 33.12 | 34.1 | 41.54 | 37.35 | 35.02 | 0.02 |
| Hydrogen | 7.6 | 29.73 | 33.2 | 34.09 | 32.5 | 33.72 | 39.79 | 39.67 | 35.63 | 0.02 |
| Hydrogen | 11 | 32.12 | 33.17 | 33.51 | 32.69 | 33.33 | 37.33 | 42.1 | 36.76 | 0.02 |
