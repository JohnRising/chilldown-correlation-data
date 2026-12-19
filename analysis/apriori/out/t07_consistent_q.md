Phase 2 / Task 1: ONE consistent heat-flux dataset from a lumped wall energy balance on the
station-mean outer-wall TC history, for all 10 cases; plus tests of the 0.75 anomaly.

Wall energy balance per unit INNER area (thin wall, Bi < 0.02):
    q''_E(t) = -m''_w cp(T_m) dT_m/dt + q''_par(T_m)
    m''_w = rho_w (Do^2 - Di^2)/(4 Di) = 4.20 kg/m2, cp = NIST 304SS cp(T)
    T_m   = mean of the three station TCs
    dT/dt : Savitzky-Golay, 2nd order, 9 points (0.60 s) [film boiling]; 5 points (0.33 s) used for
            CHF peaks (a01). Sensitivity to 5/9/15 points reported.
    q''_par(T) = a + b (293 - T): parasitic heat leak into the wall (radiation from the 293 K vacuum
            chamber + residual-gas conduction), fitted to (q_inverse - q_lump) of the five
            self-consistent cases (4,7,8,9,10) -- i.e. the authors' own parasitic model; compared with
            the radiation-only estimate eps sigma (T_ch^4 - T^4) Do/Di, eps = 0.453 (Kassemi et al.).
Inner-surface temperature (quasi-steady radial profile with uniform storage sink, adiabatic outer
surface):  T_i = T_m - q''_E r_i/k(T) [ r_o^2 ln(r_o/r_i)/(r_o^2 - r_i^2) - 1/2 ]  (= q'' * 0.254 mm / k,
0.2 K in film boiling, ~2.5 K at the CHF peak).  Radial diffusion time delta^2/alpha ~ 0.07 s
(one sample) -> no time-shift correction applied.

parasitic fit: q_par = 101.9 + 2.174 (293 - T) W/m2 (radiation-only eps=0.453: 97/177/198 W/m2 at 250/180/130 K; fit 195/348/456)

smoothing sensitivity (film boiling h_E): win 5: median h ratio to win9 0.9995, rms ln ratio 0.036; win 9: median h ratio to win9 1.0000, rms ln ratio 0.000; win 15: median h ratio to win9 1.0007, rms ln ratio 0.049

## consistent vs published (film boiling, t>1 s)

| case | st | n | hE_med | hpub_med | ratio_pub_E | Tw_minus_Tipub_med | phase1_k |
|---|---|---|---|---|---|---|---|
| 1 | up | 200 | 48.83 | 34.8 | 0.73 | -0.043 | 0.731 |
| 1 | dn | 200 | 37.49 | 26.85 | 0.727 | -0.034 | 0.731 |
| 2 | up | 169 | 87.94 | 65.05 | 0.731 | -0.069 | 0.731 |
| 2 | dn | 169 | 71.14 | 53.12 | 0.731 | -0.061 | 0.731 |
| 3 | up | 187 | 91.54 | 67.33 | 0.735 | -0.066 | 0.741 |
| 3 | dn | 187 | 76.68 | 56.34 | 0.735 | -0.058 | 0.741 |
| 4 | up | 231 | 81.41 | 81.45 | 0.996 | -0.007 | 1 |
| 4 | dn | 231 | 73.13 | 72.47 | 0.995 | -0.006 | 1 |
| 5 | up | 174 | 67.2 | 47.69 | 0.736 | -0.055 | 0.737 |
| 5 | dn | 174 | 58.31 | 39.92 | 0.738 | -0.046 | 0.737 |
| 6 | up | 176 | 113.2 | 83.02 | 0.733 | -0.078 | 0.735 |
| 6 | dn | 176 | 108.1 | 79.05 | 0.733 | -0.078 | 0.735 |
| 7 | up | 231 | 126.7 | 129.6 | 0.997 | -0.008 | 1 |
| 7 | dn | 231 | 124.4 | 124.6 | 0.996 | -0.007 | 1 |
| 8 | up | 186 | 157.5 | 156.6 | 0.995 | -0.009 | 1 |
| 8 | dn | 275 | 140 | 139.5 | 0.995 | -0.008 | 1 |
| 9 | up | 152 | 167.5 | 170.4 | 0.996 | -0.007 | 1 |
| 9 | dn | 189 | 173.5 | 174.2 | 0.996 | -0.007 | 1 |
| 10 | up | 72 | 272.5 | 269.7 | 0.996 | -0.008 | 1 |
| 10 | dn | 118 | 205.7 | 206.7 | 0.996 | -0.01 | 1 |

## anomaly: decomposition q_pub = alpha q_store + beta q_par

| case | st | alpha_store | beta_par | rms_storefit | k_total | rms_totalfit | Ti_pub_minus_Tm |
|---|---|---|---|---|---|---|---|
| 1 | up | 0.753 | -0.234 | 506.9 | 0.735 | 512.7 | -0.106 |
| 1 | dn | 0.745 | 0.019 | 389.6 | 0.73 | 392.2 | -0.088 |
| 2 | up | 0.728 | 0.96 | 505.4 | 0.731 | 506.2 | -0.174 |
| 2 | dn | 0.728 | 0.933 | 410.4 | 0.73 | 411 | -0.148 |
| 3 | up | 0.729 | 0.988 | 393.4 | 0.735 | 394.3 | -0.16 |
| 3 | dn | 0.737 | 0.681 | 411.5 | 0.736 | 411.6 | -0.14 |
| 4 | up | 0.999 | 0.91 | 556.1 | 0.997 | 556.2 | -0.19 |
| 4 | dn | 0.998 | 0.938 | 547.1 | 0.996 | 547.1 | -0.18 |
| 5 | up | 0.82 | -2.941 | 908.7 | 0.745 | 952.4 | -0.133 |
| 5 | dn | 0.828 | -2.965 | 891.7 | 0.747 | 932.8 | -0.112 |
| 6 | up | 0.748 | -0.013 | 793 | 0.736 | 799.3 | -0.2 |
| 6 | dn | 0.762 | -0.682 | 815.4 | 0.737 | 830.1 | -0.203 |
| 7 | up | 1 | 0.87 | 474.3 | 0.998 | 475.1 | -0.241 |
| 7 | dn | 0.998 | 0.908 | 494.3 | 0.996 | 494.6 | -0.243 |
| 8 | up | 0.995 | 1.051 | 528.2 | 0.995 | 528.3 | -0.338 |
| 8 | dn | 0.997 | 0.922 | 516.6 | 0.996 | 516.8 | -0.253 |
| 9 | up | 0.997 | 0.97 | 737.1 | 0.996 | 737.1 | -0.344 |
| 9 | dn | 0.997 | 0.938 | 741.8 | 0.996 | 741.9 | -0.326 |
| 10 | up | 1.002 | 0.458 | 688.1 | 0.998 | 696.7 | -0.462 |
| 10 | dn | 0.999 | 0.781 | 529 | 0.997 | 531.2 | -0.334 |

storage factor bad/good = 0.7594 -> equivalent wall thickness 0.391 mm at the same OD

## hold-out arbiter (law fitted on cases 4,7-10, predicting 1,2,3,5,6)

| model | case | G | P_kPa | ratio_hE_over_pred | ratio_hpub_over_pred |
|---|---|---|---|---|---|
| free lnG,lnP,dn | 1 | 30.69 | 183.3 | 1.303 | 0.941 |
| free lnG,lnP,dn | 2 | 69.8 | 246.7 | 1.566 | 1.144 |
| free lnG,lnP,dn | 3 | 115.3 | 95.27 | 1.473 | 1.081 |
| free lnG,lnP,dn | 5 | 180.5 | 121.4 | 0.842 | 0.608 |
| free lnG,lnP,dn | 6 | 149.1 | 302.4 | 1.296 | 0.938 |
| F2 form sqrt(k_v cp_v G/D) | 1 | 30.69 | 183.3 | 1.003 | 0.724 |
| F2 form sqrt(k_v cp_v G/D) | 2 | 69.8 | 246.7 | 1.346 | 0.983 |
| F2 form sqrt(k_v cp_v G/D) | 3 | 115.3 | 95.27 | 1.168 | 0.858 |
| F2 form sqrt(k_v cp_v G/D) | 5 | 180.5 | 121.4 | 0.716 | 0.517 |
| F2 form sqrt(k_v cp_v G/D) | 6 | 149.1 | 302.4 | 1.214 | 0.879 |
