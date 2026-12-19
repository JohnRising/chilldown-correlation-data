Phase 3 / Tasks 2-3: (a) quench-front reset test on the downstream film h when the upstream
station rewets; (b) front-mechanism budget; (c) late-time / low-G behaviour (cases 1, 5).
Law reference: Phase-2 L0, h = 8.55 (k_vf/D) Pe_l^(1/3) (accounts for G, P, dT trends).
## (a) reset test: change of ln(h_meas/h_law) at the downstream station across the first upstream rewet (windows [-2,-0.2] s vs [+0.3,+2.3] s, truncated 0.5 s before downstream onset)

| case | t_up_onset | t_dn_onset | jump_station | jump_TC0 | jump_TC1 | jump_TC2 | G_pre | G_post |
|---|---|---|---|---|---|---|---|---|
| 8 | 16.6 |  | 0.073 | 0.073 | 0.093 | 0.056 | 307 | 280 |
| 9 | 13.6 | 16.5 | 0.09 | 0.065 | 0.105 | 0.101 | 330 | 290 |
| 10 | 7.74 | 11.7 | 0.027 | -0.005 | 0.038 | 0.049 | 471 | 338 |

placebo (same statistic at times in clear film boiling): n=36, mean 0.014, sd 0.098

expected ln-jump if L restarts at the front: {'pure_z': np.float64(0.155), 'L2': np.float64(0.063), 'L3': np.float64(0.045)}

## (b) front budget (mm/s, s)

| case | U_meas | dt_meas | U_supply_limited | U_conduction | Tdn_at_up_rewet | T_mfb_dn | dn_rate_K_s | dt_kinematic | part_from_hgrad | part_from_Tmfb_offset |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 77.7 | 3.24 | 2.43e+03 | 5.11 | 143 | 127 | 5.7 | 2.77 | 0.51 | 2.25 |
| 10 | 65.3 | 3.86 | 3.2e+03 | 4.78 | 156 | 133 | 6.55 | 3.51 | 2.1 | 1.4 |

## (c) early vs late film boiling (meas/law)

| case | st | G_early | G_late | Gcv_late | P_late_kPa | x_late | meas_over_law_early | meas_over_law_late | late_minus_early |
|---|---|---|---|---|---|---|---|---|---|
| 1 | up | 35.6 | 29.8 | 0.362 | 165 | 0.064 | 0.874 | 0.803 | -0.085 |
| 1 | dn | 35.6 | 29.8 | 0.362 | 163 | 0.165 | 0.678 | 0.632 | -0.069 |
| 2 | up | 86.2 | 54.2 | 0.268 | 219 | 0.056 | 1.18 | 1.16 | -0.019 |
| 2 | dn | 86.2 | 54.2 | 0.268 | 217 | 0.145 | 0.975 | 0.923 | -0.055 |
| 3 | up | 114 | 109 | 0.18 | 102 | 0.025 | 1.35 | 1.41 | 0.047 |
| 3 | dn | 114 | 109 | 0.18 | 86.3 | 0.064 | 1.23 | 1.26 | 0.025 |
| 4 | up | 142 | 157 | 0.093 | 139 | 0.014 | 1.08 | 0.972 | -0.101 |
| 4 | dn | 142 | 157 | 0.093 | 125 | 0.037 | 0.932 | 0.899 | -0.036 |
| 5 | up | 136 | 187 | 0.029 | 128 | 0.014 | 0.83 | 0.848 | 0.022 |
| 5 | dn | 136 | 187 | 0.029 | 117 | 0.038 | 0.701 | 0.763 | 0.085 |
| 6 | up | 147 | 142 | 0.082 | 289 | 0.024 | 1.06 | 1.12 | 0.053 |
| 6 | dn | 147 | 142 | 0.082 | 278 | 0.065 | 0.946 | 1.13 | 0.177 |
| 7 | up | 340 | 271 | 0.087 | 314 | 0.009 | 0.983 | 0.911 | -0.077 |
| 7 | dn | 340 | 271 | 0.087 | 299 | 0.024 | 0.934 | 0.842 | -0.103 |
| 8 | up | 312 | 320 | 0.091 | 366 | 0.012 | 1.06 | 1.09 | 0.033 |
| 8 | dn | 321 | 299 | 0.076 | 358 | 0.027 | 0.97 | 0.947 | -0.024 |
| 9 | up | 445 | 410 | 0.063 | 448 | 0.01 | 1.06 | 0.918 | -0.14 |
| 9 | dn | 445 | 378 | 0.101 | 438 | 0.025 | 0.983 | 1.01 | 0.024 |
| 10 | up | 673 | 603 | 0.069 | 772 | 0.01 | 1.55 | 0.974 | -0.463 |
| 10 | dn | 659 | 474 | 0.168 | 731 | 0.036 | 1.11 | 0.827 | -0.297 |
