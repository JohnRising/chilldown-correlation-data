# KAIST 7 m horizontal line chilldown — LN2, LAr, LOX (Jin 2019 PhD thesis)

**Source:** Lingxue Jin, *Experimental and numerical investigation on heat transfer characteristics of cryogenic line
chill-down process*, PhD thesis, Korea Advanced Institute of Science and Technology (KAIST), August 2019
(advisor S. Jeong). Public full text via the KAIST library (record 871541; repository handle 10203/283367); local copy
`lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf` (git-ignored), text extract `lit/raw/jin2019_thesis.txt`.
The same experiments are published in Jin et al., Cryogenics 79 (2016) 96 (LN2), Cryogenics 89 (2018) 42 (LN2),
Cryogenics 97 (2019) 31 (LAr), IOP Conf. Ser. MSE 502 (2019) 012065 (LOX, open access) and IJHMT 150 (2020) 119204.

**Data availability:** no numeric data set has been published. The thesis charts are the source.

## Rigs
| | LN2, LAr (thesis §2.1) | LOX (thesis §2.2) |
|---|---|---|
| line | 7 m horizontal, SS304 inner pipe OD 12.7 mm, wall 1.25 mm (ID 10.2 mm) | 7 m horizontal, SS316, OD 12.7 mm, ID 10.2 mm |
| insulation | vacuum jacket, outer pipe OD 25.4 mm, < 0.07 Pa | rubber foam 21 mm, k = 0.036 W/m K (measured at 25 °C), vinyl-tape wrap |
| wall stations | A 1.0 m, B 6.5 m (outer wall of inner pipe, silicon diodes ±0.5 K) | A 1.0 m (side), C 5.0 m (C1 top, C2 side, C3 bottom), B 6.5 m (side); T-type TCs ±1 K |
| fluid / pressure | centre-line fluid T at A and B; P at A; P_in, P_out | P_in, P_out; inlet fluid T |
| flow | Coriolis meter CMF025M ahead of the subcooler (±0.1 % liquid) | Coriolis CMF010M ahead of the LOX bath |
| inlet | subcooled by a copper-coil subcooler in an atmospheric LN2/LAr bath | LOX bath |
| start | valves 2 and 3 opened, bypass valve 1 closed at t = 0 | same |

Test matrices (average P_in and G over the chill-down time): thesis Tables 2-3 (14 LN2), 2-4 (18 LAr), 2-5 (15 LOX).
Flow is controlled only by the supply-tank pressure.

Note on insulation: the open-access LOX paper (IOP MSE 502) calls the pipe "uninsulated, exposed to atmosphere";
the thesis (later, more detailed) states 21 mm rubber foam for the LOX line. The thesis is used.

## Files
| file | content | method |
|---|---|---|
| `fig2-8_LN2_case6.csv` | LN2 case 6: Tsat, Tf_A, Tf_B, Tw_A, Tw_B, P_in, P_out, mdot, 1 s grid, 0–224 s | exact vector extraction |
| `fig2-9_LAr_case12.csv` | LAr case 12: same columns, 0–260 s | exact vector extraction |
| `fig2-10_LOX_case1.csv` | LOX case 1: Tsat, Tw_A, Tw_C1 (top), Tw_C2 (side), Tw_C3 (bottom), Tw_B, P_in, P_out, mdot, 0–161 s | exact vector extraction |
| `*_vertices.csv` | the same series at the native plotted points (no resampling) | |
| `fig2-11_inlet_pressure.csv` | P_in(t) for LN2 cases 1, 3, 7, 9, 11, 14; LAr 1, 3, 5, 7, 9, 13, 17; LOX 1, 2, 5, 6, 11, 12, 14, 15 | exact vector extraction |
| `fig2-11_check.csv` | record-mean P_in against the table averages | |
| `qc_vector_*.png` | extracted series over the PDF render | |
| `fig4-4_*.csv`, `fig4-7_*`, `qc_fig4-4_*`, `README_fig4-4.md` | six average-condition cases (raster digitization) and the chill-down time plot; see `README_fig4-4.md` | raster digitization |

Scripts: `analysis/extract_kaist_vector.py write` (Figs 2-8 to 2-11), `analysis/digitize_kaist_fig44.py write` (Figs 4-4, 4-7).

## Vector extraction (Figs 2-8 to 2-11)
The charts are Office charts stored as PDF paths. Each series is a polyline whose vertices are the plotted data
points (about 1 s apart), so the values are read exactly; the only error is coordinate rounding (< 0.02 K, < 0.01 s).
- Calibration from the frame and tick strokes and the tick labels: tick residuals ≤ 0.05 s and ≤ 0.07 K.
- Series identity: polylines are drawn in legend order, and each assignment is checked physically by the script
  (fluid probe at A reaches saturation within seconds; Tw at A crosses 150 K before C and B; P_in > P_out).
- Independent check against the thesis tables: record-mean P_in and G reproduce Table 2-3/2-4 exactly for LN2 case 6
  (338 kPa, 47.5 kg/m² s) and LAr case 12 (383 kPa, 59.9 vs 60.0). LOX case 1: P_in 1104 vs 1102 kPa, G 82.0 vs 75.9
  (the table averages over the chill-down time, the record runs past it). All 21 Fig. 2-11 histories reproduce
  their table P_in within 1 %, and rank in the same order, which confirms the legend-order case assignment.
- Mass flow: line vertices (LN2, LAr). The LOX chart draws mass flow only as star markers; their vertex centroids are
  used. Where both exist the two agree to 0.04 and 0.13 g/s rms, so the LOX mass flow is good to about ±0.1 g/s.

## Boundary conditions for simulation (pre-registered rules, `notes/preregistration_expansion.md` §2)
- Full-history cases (LN2 6, LAr 12, LOX 1): measured mdot(t), P_in(t), P_out(t); inlet temperature from the
  inlet fluid T where plotted (not plotted in these figures; Tsat at P_in minus the subcooling of the bath, see the
  simulation builder); initial wall temperature = first recorded value at each station.
- Fig. 4-4 cases: table-average G as constant mass flow; P_in(t) from Fig. 2-11 where available (LOX 5 and 12),
  otherwise table-average P_in; outlet pressure from the mean P_out/P_in ratio of the same fluid's full-history case.

## Missing / caveats
- Inlet fluid temperature histories are not plotted in Figs 2-8 to 2-10 (only Tsat and the fluid T at A, B).
- The Tw_A series of LOX case 1 ends at 119 s (the chart line stops; the station has quenched by 77 s).
- Wall temperatures are outer-wall readings (as in all other data sets here).
