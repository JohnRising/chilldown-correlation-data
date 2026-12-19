Phase 3 / Task 1: position-dependent (developing vapour layer) film-boiling laws on the consistent
dataset (a07/a08).  All laws use film-temperature vapour properties and the lag-corrected G.

  h = C k_v (u_l rho_v cp_v / (k_v L_eff))^(1/3)        (local Leveque-type, D-free)
  L0  : L_eff = D                                (Phase-2 law, C = 8.55)
  L1  : L_eff = z            (inlet = leading edge, 1 constant)
  L2  : L_eff = z + z0       (z0 fitted, 2 constants)
  L3  : L_eff = z Lam/(z + Lam) (saturation at renewal length Lam, z0 = 0; 2 constants)
  L4  : L_eff = (z+z0) Lam/(z+z0+Lam) (3 constants)
  L5  : D-law x Darr entrance factor [1 + (D/(z+0.1D))^0.7]   (1 constant)
  Xm  : D-law x (1 - x_eq)^m  (liquid-core depletion; 2 constants)  [x built from measured q: endogenous]

updn_resid = mean ln(pred/meas) upstream minus downstream (0 = no station bias; negative = law under-predicts upstream relative to downstream)

| law | n_fit | params | loco_range | rms | loco | sd_cs | updn_resid_mean | updn_resid_sd | updn_by_case |
|---|---|---|---|---|---|---|---|---|---|
| L0 L=D | 1 | 8.367 | 8.1-8.63 | 0.227 | 0.239 | 0.176 | -0.126 | 0.084 | [np.float64(-0.246), np.float64(-0.213), np.float64(-0.103), np.float64(-0.11), np.float64(-0.136), np.float64(-0.048), np.float64(-0.065), np.float64(-0.116), np.float64(0.014), np.float64(-0.233)] |
| L1 L=z | 1 | 23.06 | 22.3-23.8 | 0.241 | 0.252 | 0.195 | 0.204 | 0.084 | [np.float64(0.084), np.float64(0.117), np.float64(0.227), np.float64(0.22), np.float64(0.194), np.float64(0.282), np.float64(0.265), np.float64(0.214), np.float64(0.344), np.float64(0.097)] |
| L2 L=z+z0 | 2 | 32.18,-0.9132 | 30.9-34.5;-1.11--0.734 | 0.218 | 0.231 | 0.164 | -0 | 0.084 | [np.float64(-0.12), np.float64(-0.087), np.float64(0.023), np.float64(0.016), np.float64(-0.011), np.float64(0.078), np.float64(0.061), np.float64(0.009), np.float64(0.14), np.float64(-0.107)] |
| L3 L=z*Lam/(z+Lam) | 2 | 16.52,-1.904 | 15.8-17.2;-2.08--1.7 | 0.218 | 0.231 | 0.164 | 0 | 0.084 | [np.float64(-0.12), np.float64(-0.087), np.float64(0.023), np.float64(0.016), np.float64(-0.011), np.float64(0.078), np.float64(0.061), np.float64(0.009), np.float64(0.14), np.float64(-0.107)] |
| Lz power (D/z)^a | 2 | 7.993,0.1269 | 7.73-8.29;0.113-0.143 | 0.218 | 0.231 | 0.164 | 0 | 0.084 | [np.float64(-0.12), np.float64(-0.087), np.float64(0.023), np.float64(0.016), np.float64(-0.011), np.float64(0.078), np.float64(0.061), np.float64(0.009), np.float64(0.14), np.float64(-0.107)] |
| L5 D-law x Darr entrance | 1 | 7.438 | 7.2-7.67 | 0.22 | 0.232 | 0.166 | -0.052 | 0.084 | [np.float64(-0.172), np.float64(-0.139), np.float64(-0.029), np.float64(-0.036), np.float64(-0.062), np.float64(0.026), np.float64(0.009), np.float64(-0.042), np.float64(0.088), np.float64(-0.159)] |
| Xm D-law x (1-x)^m | 2 | 8.615,0.5221 | 8.35-8.92;-0.609-0.684 | 0.225 | 0.253 | 0.166 | -0.099 | 0.073 | [np.float64(-0.17), np.float64(-0.157), np.float64(-0.077), np.float64(-0.093), np.float64(-0.121), np.float64(-0.021), np.float64(-0.054), np.float64(-0.105), np.float64(0.026), np.float64(-0.219)] |
| L3x L3 with u_l=G(1-x)/rho_l [m=1/3, 0 extra] | 2 | 16.03,-2.135 | 15.2-16.7;-2.32--1.94 | 0.218 | 0.231 | 0.159 | -0 | 0.076 | [np.float64(-0.089), np.float64(-0.069), np.float64(0.023), np.float64(0.009), np.float64(-0.018), np.float64(0.078), np.float64(0.051), np.float64(-0.0), np.float64(0.13), np.float64(-0.115)] |
| L3m L3 x (1-x)^m | 3 | 16.32,-2.003,0.1452 | 15.4-17.9;-2.26--1.21;-1.7-0.36 | 0.218 | 0.267 | 0.162 | -0 | 0.081 | [np.float64(-0.107), np.float64(-0.079), np.float64(0.023), np.float64(0.013), np.float64(-0.014), np.float64(0.078), np.float64(0.056), np.float64(0.005), np.float64(0.136), np.float64(-0.111)] |
| P1 D-free sqrt(k rho cp u_l/(z+z0)) | 2 | 25.46,-0.1736 | 23.6-27.8;-0.334--0.00863 | 0.306 | 0.33 | 0.263 | 0 | 0.083 | [np.float64(-0.122), np.float64(-0.089), np.float64(0.037), np.float64(0.028), np.float64(-0.005), np.float64(0.076), np.float64(0.061), np.float64(-0.016), np.float64(0.129), np.float64(-0.099)] |
| P0 D-free sqrt(k rho cp u_l/z) | 1 | 11.95 | 11.3-12.4 | 0.361 | 0.381 | 0.327 | 0.382 | 0.083 | [np.float64(0.259), np.float64(0.293), np.float64(0.419), np.float64(0.41), np.float64(0.376), np.float64(0.457), np.float64(0.442), np.float64(0.365), np.float64(0.511), np.float64(0.283)] |

## measured h_up/h_dn at matched times

| case | G | h_up_over_dn | x_up | x_dn | dT_up_minus_dn |
|---|---|---|---|---|---|
| 1 | 30.7 | 1.27 | 0.066 | 0.168 | -10.4 |
| 2 | 69.8 | 1.23 | 0.059 | 0.154 | -9.79 |
| 3 | 115 | 1.17 | 0.027 | 0.069 | -1.82 |
| 4 | 153 | 1.15 | 0.016 | 0.044 | -9.23 |
| 5 | 180 | 1.18 | 0.016 | 0.042 | -4.74 |
| 6 | 149 | 1.06 | 0.028 | 0.074 | -5.06 |
| 7 | 298 | 1.08 | 0.011 | 0.03 | -5.08 |
| 8 | 327 | 1.11 | 0.014 | 0.039 | -6.72 |
| 9 | 437 | 1.01 | 0.012 | 0.034 | -6.07 |
| 10 | 646 | 1.18 | 0.012 | 0.032 | -12 |
