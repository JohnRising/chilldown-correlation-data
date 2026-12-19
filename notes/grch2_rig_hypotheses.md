# GRC-H2: two rig-specific hypotheses (inlet restriction / vapour lock; late wall temperature)

Session 2026-11-13. Diagnostic only: GRC-H2 is a discussion data set and nothing here changes closure c16f.
- Closure: c16f (`c16n3:C_r=0.28,K0=10`).
- Resolution: coarse (test section N = 23, i.e. 0.0996 m; dt = 0.05 s), closure state lagged, OpenFLUME 0.4.1.
- Script: `analysis/dev_grch2_rig.py`. Results tag: `results_dev/grch2_rig` (not committed).
- Figures and tables are copied to `notes/grch2_rig/`.

Observations to explain:
- **(a) Flow and quench order.** The Re-derived constant flow is about 2× the measured mean of 3b and 1.23× its final flow. With the 3b-shaped flow, the downstream station SD18 runs early and quenches sharply where the data show a rounded knee.
- **(b) Post-quench plateau.** After quench the walls level off at 26–27 K, while the model goes to Tsat of the imposed pressure (20–24 K).

## Data-only checks (no simulation)

`fig_data_checks.png`; `data_3b_apparent_density.csv`, `data_plateau_vs_tsat.csv`, `data_checks.json`

### 1. Apparent state at the restriction (3b)
Method:
- The end of the record is all liquid (flow still rising slowly, PT5 − PT3 = 46.3 kPa).
- That fixes Cd·A = 4.02e-6 m² (d_eq 2.26 mm at Cd = 1).
- From mdot² = 2 ρ_app (Cd·A)² (PT5 − PT3), with the meter flow, we get an apparent density at the restriction. From that, the apparent HEM quality is x_app = (1/ρ_app − 1/ρ_l)/(1/ρ_v − 1/ρ_l) at PT5.

Result: x_app ≈ 0.74 at 2 s, 0.47 at 3 s, 0.20 at 5–6 s, 0.09 at 8 s and 12 s, 0.03 at 14 s, and 0 from about 20 s. Each dip of the 5–13 s flow oscillation is a return to x_app 0.3–0.75 at almost constant PT5 − PT3.

A liquid-fed restriction (no vapour, same Cd·A, measured PT5 − PT3) would pass these flows:

| t [s] | liquid-fed restriction [g/s] | measured [g/s] | ratio |
|---|---|---|---|
| 2 | 12.8 | 2.9 | 4.4× |
| 5 | 11.4 | 4.6 | 2.5× |
| 10 | 10.4 | 3.0 | 3.5× |
| 15 | 10.1 | 8.4 | 1.2× |
| 21 | 10.2 | 10.3 | 1.0× |

So the low, rising flow cannot come from a liquid-filled restriction. The restriction is passing vapour or two-phase flow early and clears to liquid by about 20 s. This is the vapour-lock picture of H1, and it is why the Re-derived (end/steady liquid) flow is far above the record mean.

Caveats:
- The meter is upstream, and vapour generated in the manifold makes the restriction flow exceed the meter flow early.
- PT5 − PT3 also includes the dummy-valve and piping losses.
- Cd of a two-phase restriction differs from the liquid Cd.

All three caveats bias ρ_app low, so the x_app values are upper bounds. The trend is robust.

### 2. Energy check of H1
Heat picked up upstream of the restriction:
- ∫ mdot (x_app h_fg + Δh_subcool) dt = 8.0 kJ over 1.5–21.5 s.
- That is 13 g of vapour out of 125 g delivered.

Enthalpy available in SS304 cooled from 250 K to 23 K is 68.7 kJ/kg. So 8.0 kJ is the enthalpy of 0.12 kg of steel cooled completely, against about 0.91 kg of documented valve + orifice hardware. That 0.91 kg is Hartwig & Vera's warm section of 3.42 kg, minus the sight glass and can (1.93 kg) and minus 1.61 m of tube (0.54 kg).

H1 is therefore energetically plausible even if the hardware cools only partly in 20 s, consistent with the valve-body diode SD16 lagging the pipe diodes (Hartwig & Vera 2015).

### 3. Post-quench plateau vs saturation temperature (all 8 tests)

| test | Tsat(Psat0) | Tsat(P_tank) | plateau SD17 / SD18 | plateau − Tsat(P_tank) | P needed for Tsat = plateau |
|---|---|---|---|---|---|
| 1b | 20.36 | 23.05 | 25.4 / 26.6 | +2.9 | 391 kPa (tank 207) |
| 3b | 21.46 | 23.05 | 26.5 / 27.1 | +3.7 | 458 kPa (tank 207) |
| 6b | 24.30 | 25.35 | 26.0 / 26.1 | +0.7 | 394 kPa (tank 345) |
| 7b | 20.36 | 23.05 | 26.2 / 26.2 | +3.1 | 408 kPa (tank 207) |
| 8b | 24.30 | 25.35 | 27.2 / 27.3 | +1.9 | 497 kPa (tank 345) |
| 12b | 23.05 | 24.30 | 25.9 / 25.9 | +1.6 | 387 kPa (tank 276) |
| 15b | 23.05 | 24.30 | 26.6 / 28.5 | +3.3 | 530 kPa (tank 276) |
| 16b | 21.46 | 23.05 | 25.7 / 28.6 | +4.1 | 490 kPa (tank 207) |

- **3b, measured pressures.** After quench, SD17 − Tsat(PT3(t)) = 4.56 ± 0.33 K (t ≥ 12.5 s) and SD18 − Tsat(PT3(t)) = 5.01 ± 0.21 K (t ≥ 14.5 s), while PT3 = 161–169 kPa (Tsat 22.0–22.2 K).
- **Across tests.** The plateau is 26.6 ± 0.7 K and does not track the saturation temperature. The regression slope on Tsat(Psat0) is 0.09 ± 0.16 (r = 0.23), and on Tsat(P_tank) it is 0.06 ± 0.26. Every plateau exceeds Tsat at the tank pressure, which is an upper bound for any line pressure.
- **Physical wall superheat is ruled out.** Parasitic flux ≤ 0.2 kW/m² gives < 0.2 K across a liquid film and 0.12 K across the 1.245 mm SS wall.
- **The sources contradict the plateau.** Rame et al. (2014) state that the final state is isothermal at the boiling temperature at the line pressure, and Hartwig & Vera (2015) that the SS diodes "achieve LH2 saturation temperatures". The plotted diode readings contradict both by 2–5 K.

## Hypothesis 1: inlet restriction with flashing / vapour lock

### Model (OpenFLUME network, `build_rig`)
- **Network:** tank boundary → isolation valve (Cd·A = 3× restriction) → warm hardware upstream of the restriction (m_up, 2 segments) → restriction → warm hardware downstream (dummy valve, m_dn, 1 segment) → 2.29 m test section → outlet.
  - Tank boundary: P_tank, or measured PT5 for 3b. Liquid at T = Tsat(Psat0), i.e. subcooled at the tank pressure.
  - Outlet: measured PT4 for 3b; the line-pressure rule for the others.
- **Sizing:** Cd·A is set so that the end-of-test single-phase liquid flow (with model pipe friction) equals the final measured flow (3b, 10.2 g/s) or the Re-derived flow (others). Nothing else is tuned.
- **Hardware mass:** m_up = m_dn = 0.5 kg, i.e. about half each of the 0.91 kg documented valve and orifice bodies. Sensitivities: 0.25/0.25 kg and 0/0 (tube mass only).
- **Null model:** the restriction fed directly by tank liquid, with no warm hardware ahead of it ("orifice-first").

What the OpenFLUME 0.4.1 components do (user manual §4.3.2/4.3.6; `src/core/solver/kernel.ts`):
- **Orifice law:** mdot = Cd A Y(r, κ) √(2 ρ ΔP).
  - Liquid or superheated vapour upstream: κ = a²ρ/P and the pressure-upstream density are used. Choking at r* applies for vapour; for liquid, Y ≈ 1 and flashing is not represented.
  - Two-phase upstream node: κ is undefined, so Y = 1 (no two-phase/HEM critical-flow law). The branch density is then used.
  - With `kineticEnergy` on, that branch density is the **harmonic mean of the upstream and downstream HEM node densities**.
- **Valve law:** the same Bernoulli with the branch density (harmonic mean), with no Y.
- **Implication:** a liquid-fed restriction discharging into a boiling line is throttled by the downstream vapour density even though P_down > Psat(T_in), i.e. no flashing occurs in the restriction. This is a solver convention, not physics.
- **Workability:**
  - The orifice law stalled (Y-factor branch switching), or failed with CoolProp "rhomolar < 0" when liquid-fed.
  - `kineticEnergy` off gives a spurious reverse-flow root.
  - Production runs therefore use the valve law with `kineticEnergy` on and maxOuterIterations 60.

### Results, 3b (`fig_h1_3b.png`, `flow3b.md`, `summary.md`)

| BC | meter flow at 2 / 5 / 10 / 15 / 21 s [g/s] | record mean | t(50 % of final) | PT3 RMS | SD17 / SD18 RMS | t_cd error SD17 / SD18 | SD18 − SD17 gap |
|---|---|---|---|---|---|---|---|
| data | 2.9 / 4.6 / 3.0 / 8.4 / 10.3 | 5.9 | 6.2 s | – | – | – | +2.46 s |
| measured mdot, PT3/PT4 (ref) | imposed | 5.9 | 6.2 s | 8.3 kPa | 18.2 / 5.0 K | +3.5 / −0.3 s | −1.31 s |
| H1 rig, 0.5/0.5 kg | 0.1 / 0.6 / 0.6 / 0.6 / 0.6 | 0.6 | – | 15.5 kPa | 148 / 145 K | no quench | – |
| H1 rig, 0.25/0.25 kg | 0.4 / 0.5 / 0.9 / 0.6 / 0.8 | 0.7 | – | 13.8 kPa | 103 / 109 K | no quench | – |
| H1 rig, 0/0 (tube mass only) | 0.0 / 3.2 / 0.6 / 0.8 / 0.7 | 0.7 | – | 13.9 kPa | 102 / 108 K | no quench | – |
| null: liquid-fed restriction | 4.7 / 6.2 / 8.8 / 10.7 / 10.7 | 8.5 | 3.7 s | 8.7 kPa | 21.1 / 37.5 K | 0.0 / −3.8 s | −1.40 s |

Every H1 rig run with warm hardware upstream of the restriction **locks permanently**:
- The upstream HEM node stays superheated vapour (30–50 K) at the tank pressure, so there is no ΔP to admit liquid. The flow is 0.5–0.8 g/s (5–8 % of the measured end flow), and the walls never quench.
- Every step is unconverged (427–429 of 430 stalled), and the runs violate conservation: mass imbalance 30–63 % of the inflow, fluid energy gain off by 15–26 %.
- The inlet flow chatters (± each step) as vapour escapes back to the tank and liquid enters. This is the only "slip" available to the model.

The cause is structural for a no-slip, well-mixed HEM node:
- Incoming liquid is evaporated by the node's superheated vapour inventory instead of contacting the walls, so the hardware barely cools (in 21 s: 0.5 kg 250 → 210 K, 0.25 kg → 226 K).
- The generated vapour cannot vent upstream, and liquid cannot stratify under it. In the real horizontal manifold (lowest point of the chamber), liquid reaches the walls by gravity and vapour escapes as slugs. The data show the lock clearing in about 15–20 s.

The null model behaves differently:
- It gives a rising flow and PT3 within 8.7 kPa.
- But its flow is too high early (1.6× at 2 s, 2.9× at 10 s, mean 1.44×), and the rise comes from the harmonic-mean branch-density convention plus line pressurisation by vapour friction.
- A physical liquid-fed restriction would give the much higher, flat flow in the table of the data-only checks.

### Results, other tests (`fig_h1_all.png`, `summary.md`)
Station-mean RMS in K. Gap = SD18 − SD17 t_cd in s.

| test | const. Re flow: RMS / gap | 3b-shaped flow: RMS / gap | null liquid-fed restriction: RMS / gap / end flow ÷ target | data gap |
|---|---|---|---|---|
| 1b (MED) | 90.4 / −1.22 | 22.4 / −4.08 | 24.7 / −6.28 / 0.64 | +2.62 |
| 6b (MED) | 49.5 / +0.22 | 28.7 / −0.99 | 14.3 / −1.64 / 0.78 | +2.98 |
| 12b (MED) | 64.6 / −0.42 | 13.6 / −1.17 | 20.1 / −2.30 / 0.75 | +3.10 |
| 16b (MED) | 65.8 / −0.96 | 15.3 / −1.23 | 19.5 / −3.20 / 0.70 | +3.95 |
| 7b (HIGH) | 37.9 / −4.32 | 15.7 / −1.51 | locked (unconverged; outlet below Psat) | +2.84 |
| 8b (HIGH) | 31.4 / −1.62 | 29.7 / −0.96 | 14.8 / −0.26 / 0.78 | +1.57 |
| 15b (HIGH) | 35.7 / −2.56 | 21.5 / −1.03 | 19.6 / −0.72 / 0.74 | +2.50 |
| mean over the 6 tests with a valid null run | 56.2 / −1.10 | 21.9 / −1.58 | 18.8 / −2.40 | +2.79 |

- Mean t_cd errors:
  - SD17: constant-Re flow −4.7 s, 3b-shaped +4.9 s, null +2.8 s.
  - SD18: −8.6 s, +0.5 s and −2.4 s respectively.
- The null model's end flow falls short of the target by 22–36 %. The line-pressure rule puts the outlet at 0.91·Psat0, below the saturation pressure of the inlet liquid, so the line never becomes single-phase and the single-phase sizing cannot be met. In 3b the measured PT4 lies above Psat0 and the target is met (10.7 vs 10.2 g/s).

### Verdict H1: partly supported
**Supported as the cause of the low, rising, oscillating early flow.**
- The measured PT5 − PT3 and meter flow require vapour or two-phase flow at the restriction (x_app 0.7 → 0 over 20 s).
- A liquid-fed restriction would pass 2.5–4.4× the measured flow at 2–5 s.
- The energy needed is about 13 % of the documented valve and orifice hardware.
- The Re-derived flow is then an end-of-test liquid value, by construction about the all-liquid restriction flow; the remaining 1.23× in 3b is unexplained (later time or a different Re definition).

**Not a usable predictive BC with an HEM network.**
- Warm hardware upstream of the restriction locks permanently (no slip, no stratification), and those runs are unconverged and non-conservative.
- Without it, the flow is too high early, and the rise is a branch-density artefact.

**Does not explain the SD17/SD18 order.** Every BC gives SD18 − SD17 between −6.3 and +0.8 s against +1.6 to +4.0 s in the data. That includes the measured 3b flow and pressures (−1.3 s vs +2.5 s) and the 3b-shaped and pressure-driven flows. The inverted or compressed quench order is therefore not a flow-history artefact.

## Hypothesis 2: higher late temperature

### 2a. Line-pressure rise
**Bound:** the line pressure cannot exceed the tank pressure. Every plateau lies 0.7–4.1 K above Tsat(P_tank) and would need 387–530 kPa, against tanks of 207–345 kPa. Pressure alone therefore cannot produce the plateau.

**Ramp runs:** the outlet pressure follows 3b's relative PT4 rise, ×1.61 over the record (time-scaled), capped at P_tank − 20 kPa. It was applied to the constant-Re, 3b-shaped and null BCs (`summary.md`, rows `__ramp`). The 7b null-model ramp did not complete (see Runs).

| quantity (7-test mean) | without ramp | with ramp |
|---|---|---|
| model plateau | 22.1 K | 23.5 K (+1.4 K); data 26.6 K |
| knee width, 3b-shaped BC | 1.00 s | 1.09 s; data 1.92 s |
| gap, 3b-shaped BC | −1.57 s | −1.12 s |
| gap, constant-Re BC | −1.56 s | −1.15 s |
| station RMS, 3b-shaped BC | 21.0 K | 20.1 K |
| station RMS, constant-Re BC | 53.6 K | 54.5 K |

- In 3b, Tsat(PT3) rises only 21.5 → 22.2 K over the whole record, and by < 0.2 K across the knee (11–14 s).
- The rounded knee spans 10–15 K, so it **is not an approach to a rising Tsat**.

**Verdict 2a: not supported** for the plateau or the knee. A real but small effect: +1.4 K on the plateau and +0.4 s on the gap.

### 2b. Wall-sensor reading high at liquid temperature
- **3b (measured pressures):** a constant offset of +4.6 K (SD17) and +5.0 K (SD18) above Tsat(PT3(t)), steady to ±0.2–0.3 K for 7–9 s.
- **Other tests (relative to the model's imposed Tsat):** +2.0 to +7.4 K, mean +4.5 K.
- **Effect of adding the per-test offset:** post-quench RMS falls from 4.8 K to 0.55 K (`post_quench_offset.csv`). It does not change timing or knee width.
- **Why it is not a mounting heat leak:** the plateau's independence of Tsat (slope 0.09 ± 0.16) is the signature of a **read-out/calibration error of the silicon diodes below about 30 K**, i.e. a reading floor near 26 K. That is the region where the Si-diode V(T) curve changes slope, so a curve mismatch matters most there. A mount heat leak would add a roughly constant ΔT and preserve the slope ≈ 1.
- **Size of a heat leak if it were one:** 5 K would need about 1–2 mW (leads plus 250 K shroud radiation) through about 3000 K/W, roughly 20× a normal epoxy mount. That is possible only for a poor mount.

Stream temperatures (T15, T23) are not published for these tests, so no independent fluid temperature exists. Johnson et al. (2025, GRC) note that vapour-pressure-derived saturation is more accurate than diode readings in LH2.

**Knee shape** (`fig_h2b_sensor.png`, `knee_width_sampling.csv`). Knee width is the time from plateau + 20 K to plateau + 2 K; medians over 16 sensors:

| case | median knee width |
|---|---|
| data | 1.46 s |
| model | 0.99 s |
| model re-sampled at the 0.71 s logging interval | 1.17 s |
| model with a first-order 1 s sensor lag | 2.03 s |

About 40 % of the rounding is the DAQ logging interval. The remainder is consistent with a sensor/mount response of a few tenths of a second, but that is not independently supported. The offset models (constant, or heat-leak with R ∝ T^-n) do not round the knee.

**Verdict 2b: supported for the plateau, not established for the knee.** The 26–27 K plateau is a measurement artefact of 2–5 K, plausibly a diode calibration floor below ~30 K. It should not be scored. Neither offset nor pressure explains the SD18 timing.

## Recommended wording (paper, rig-specific error sources, GRC-H2)
> GRC-H2. Two rig effects limit the comparison.
>
> First, the inlet flow history. The test section is fed through a warm valve and orifice manifold from a dewar whose liquid is close to saturation. The measured 3b flow and the pressure drop across the manifold (PT5 − PT3) imply that the restriction passes vapour or two-phase flow during the first ~15 s: an apparent HEM quality of 0.7 at 2 s that falls to zero at ~20 s. A liquid-filled restriction would have passed 2.5–4.4 times the measured flow. The heat required is only ~13 % of the enthalpy of the documented valve hardware. The reported Reynolds numbers therefore describe the end-of-test liquid flow, and a constant Re-derived flow overstates the early flow by about a factor of two.
>
> We could not predict the flow history from first principles. A homogeneous-equilibrium network with the hardware upstream of the restriction locks into a permanent vapour state, because it has no phase slip or stratification. We therefore use the measured 3b flow shape, scaled to each test's Re-derived end flow, as the best available boundary condition.
>
> None of the flow histories tested (constant, 3b-shaped, pressure-driven through a restriction, or measured for 3b) reproduces the 1.6–4 s delay of the downstream station SD18 behind SD17. That discrepancy is therefore not a boundary-condition artefact.
>
> Second, the post-quench wall readings. They level off at 26.6 ± 0.7 K in all eight tests, independent of the saturation temperature (20.4–24.3 K). In 3b they sit 4.6–5.0 K above Tsat at the measured line pressure, and in every test they exceed Tsat at the tank pressure, the upper bound of the line pressure. This is a sensor artefact (most likely the silicon-diode calibration below ~30 K), not a wall temperature, so the post-quench plateau is excluded from scoring. The modest rounding of the knee is about half explained by the ~0.7 s logging interval. The 1.5 K rise of Tsat with the measured line-pressure rise (3b) is too small to matter.

## Files
In `notes/grch2_rig/` (copied from `results_dev/grch2_rig/`):
- `fig_data_checks.png`: 3b flow and pressures with the liquid-fed-restriction flow, apparent quality at the restriction, and plateau vs saturation temperatures.
- `fig_h1_3b.png`: 3b flow, PT3, SD17 and SD18 for the measured-BC, rig and null runs.
- `fig_h1_all.png`: the other seven tests with constant-Re, 3b-shaped and null BCs, with and without the pressure ramp; walls and inlet flow.
- `fig_h2b_sensor.png`: sensor models applied to 3b (measured BC) and 1b (3b-shaped BC).
- Tables: `summary.md`, `scores.csv`, `flow3b.csv`, `data_plateau_vs_tsat.csv`, `data_3b_apparent_density.csv`, `data_checks.json`, `post_quench_offset.csv`, `knee_width_sampling.csv`, `sensor_study.md`.

Runs:
- 3b: ref, rig 0.5/0.5, 0.25/0.25 and 0/0, and the null model.
- Other 7 tests: ref, shape and null, plus three ramp variants.
- 47 runs in total. The 7b null-model ramp run was stopped (same locked class as the 7b null run).
- An earlier orifice-law attempt was stopped after it stalled; it is not reported.
