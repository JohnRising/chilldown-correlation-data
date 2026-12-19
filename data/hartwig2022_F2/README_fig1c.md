# Hartwig et al. 2022, Fig 1c: test F2, all 15 wall thermocouples (station-wise quench)

**Database only.** The station-wise F2 data are outside the blind protocol (`notes/preregistration_blind2.md`, "Database only"). No OpenFLUME run was made.

These files were **added** to `data/hartwig2022_F2/`; the existing files and `README.md` are unchanged. The script is `analysis/digitize_hartwig2022_fig1c.py`. From `chilldown-lowg/`, `.venv050/bin/python analysis/digitize_hartwig2022_fig1c.py write` regenerates the files below, and `check` prints the report without writing anything.

## Source
- **Citation:** Hartwig et al., *npj Microgravity* 8, 33 (2022), doi:10.1038/s41526-022-00220-9.
- **Licence:** CC BY 4.0. Data availability is as in `README.md` (there are no public numeric data).
- **Figure:** Fig 1c, "Chilldown curve of all TCs", p. 4: `lit/raw/hartwig2022_figs/p4_img0.png`.
  - This is the PyMuPDF decode of the JPEG stream embedded in `lit/raw/hartwig2022_npj.pdf`. The figure is not vector.
- **Text, p. 4:** "Figure 1c illustrates the chilldown curve of all thermocouples (TCs) placed on the tube outer wall … Errors bars are plotted but barely discernable", and "the LFP occurs at later times for TCs located farther downstream".

## Files
| file | content |
|---|---|
| `F2_fig1c_15TC.csv` | 0.1 s grid. `TCn_K` and `TCn_flag` for the **12 published TCs** (all except TC5, TC10 and TC15). Also `stationN_mean_K` and `stationN_mean_flag` for N = 1–5; the mean is NaN unless all three TCs of the station are present, and its flag is the maximum of the three TC flags. **Station 5 is published only as `station5_mean_K`.** |
| `F2_fig1c_15TC_raw_columns.csv` | One row per tracked image column per published TC: run midpoint, run min/max, and `contested_by` (the other TC colours within ±2 px) |
| `F2_fig1c_quench_metrics.csv` | One row per published TC and per station mean: **`t_cd_Tsat_plus10K_s`** (database chilldown time), `secondary_t_cross_125K_s`, tracked span, initial value, contested and interpolated fractions, and `colour_confusable_with` (TC2 ↔ TC12) |
| `F2_fig1c_digitization_report.txt` | Calibration, reference colours, colour-confusion table, cross-checks and metrics |
| `qc_overlay_fig1c.png` | Left: tracked points over the raster (black = uncontested, magenta = contested). Right: all 15 gridded curves, the station-5 mean, and the existing F2 exit average. |
| `qc_overlay_fig1c_perTC.png` | Each TC's track over the raster, one panel per TC. TC5, TC10 and TC15 are shown for QC and labelled "not published". |

**`TCn_flag` values:**
- 0: own-colour pixels lie within 1 column, and no other colour is within ±2 px.
- 1: contested. Another TC's curve overlaps, so the value is a shared stroke and both TCs read the same within about 1 K, but which TC is on top cannot be decided.
- 2: interpolated across a gap longer than 0.1 s.
- −1: outside the tracked span.

## Conditions, geometry, sensors
- **Test:** F2 = Flight_Day1_2, from Table 1 (p. 3).
  - LN2, bare SS304 tube (OD 12.70 mm, wall 0.51 mm), continuous flow, 0.05 g, horizontal.
  - Inlet pressure 550 kPa (time-averaged); Re 67 324; t_cd 14.6 s.
  - Full conditions are in `README.md`.
- **Sensors (Fig 5d, e, p. 7; text p. 8):** "Fifteen TCs were soldered to the outside of each tested tube. Five stations … and three TCs were spaced out radially 90° (top, bottom, side)".
  - Station n holds TCn (bottom), TCn+5 (side) and TCn+10 (top).
  - Stations 1–5 are at 4, 6, 8, 16 and 24 in = 0.1016, 0.1524, 0.2032, 0.4064 and 0.6096 m from flange A.
- **Station 5 (TC5/TC10/TC15)** is the paper's "averaged exit wall temperature" in Figs 1a, 2a, 3a and 4a.

## Digitization method
- **Calibration:**
  - Frame ticks: y 648/750/853.5/956 px = 250/200/150/100 K; x 665.5/815.5/965 px = 5/10/15 s.
  - Least-squares residual 0.24 K and 0.006 s. The frame edges reproduce 300 K and t = 0/20 s within 0.04 s.
  - Resolution 0.49 K and 0.033 s per px.
- **Colour separation:**
  - Each TC's reference colour is the median RGB of its legend line, sampled in the script.
  - The same reference mixed with white at α = 0.3–1 forms a "blend family", which absorbs anti-aliasing.
  - Each plot pixel is assigned to the nearest family in **CIELAB** (dE76 < 12). It is kept only if α ≥ 0.6, i.e. it is the core of a line, not its pale edge.
  - Grey or brown-grey pixels that touch a black core are dropped, because they are the anti-aliased edges of TC5.
  - Hollow markers are filled (3×3 closing plus hole filling), so each marker becomes a blob centred on its curve.
- **Tracking:**
  - For each TC, dynamic programming over the column runs picks the longest physically plausible chain: T does not rise by more than 3 px, the drop is at most 12 px per column plus 6 px, and gaps are at most 90 columns.
  - The value in each column is the midpoint of the chosen run.
- **Contested points:** a column is contested if another class has pixels within ±2 px of the run. These columns are kept and flagged.

## Colour confusion (honest assessment)
- **Pairs closest in reference colour (dE76):**

  | pair | colours | dE76 |
  |---|---|---|
  | TC10 / TC15 | grey / brown-grey | **10.6** |
  | TC2 / TC12 | yellow / gold | **14.2** |
  | TC5 / TC15 | black / brown-grey | 32.7 |
  | TC6 / TC11 | cyan / sky blue | 36 |

  All other pairs are more than 40 apart.
- **Share of each class's pixels whose assignment margin is < 5 dE:**
  - TC10: 1.00; TC15: 0.78; TC5: 0.48; TC12: 0.27; TC9: 0.17; TC2: 0.13.
  - All other TCs: ≤ 0.06.
- **Consequence for station 5:** the individual TC5, TC10 and TC15 curves are **not reliably separable**.
  - All three lie on top of each other within 1–3 K for the whole test (Fig 1c), and their colours are confusable.
  - **They are therefore not published individually.** They are tracked only to form `station5_mean_K`, which is checked against the existing exit average.
- **TC2 / TC12** (station 2, bottom / top) are **published individually but flagged as colour-confusable**: see `colour_confusable_with` in the metrics file and the CSV header.
  - They are separated in the middle part of the run, where they are about 4 K apart: at 5 s, TC2 reads 186.6 K and TC12 181.8 K, matching the yellow square and gold triangle markers in the figure.
  - Where they meet, the points carry flag 1.
- **Contested shares:** because of overlaps, 26–77 % of each TC's tracked columns are contested (`frac_columns_contested`), and 9–45 % of the grid points are interpolated (`frac_grid_interpolated`).
  - The overlaps are worst for t < 1 s (all TCs at 288–250 K) and on the 95–105 K plateau.
  - Mid-transient, where the curves fan out, most TCs are uncontested.
  - TC9 (lavender, station 4 side) is largely hidden under TC4 and TC14 (45 % interpolated).
  - TC1 is not tracked after 14.1 s (hidden on the plateau).

## Cross-checks and error
- **Station-5 mean vs the existing F2 exit average:**

  | compared with | outside the 13–14 s knee | knee |
  |---|---|---|
  | Fig 2a digitization | 1.23 K rms, max 3.0 K, mean +0.9 K | 2.6 K rms |
  | Fig 1a digitization | 1.44 K rms, mean +1.2 K | 2.6 K rms |

  Each single station-5 TC agrees with the Fig 2a exit average to 1.4–1.8 K rms.
- **Spot checks at t = 5 s against marker centres read from the figure:**

  | TC | digitized | marker |
  |---|---|---|
  | TC1 | 165.0 K | ≈ 166 K |
  | TC6 | 173.5 K | ≈ 173 K |
  | TC7 | 182.1 K | ≈ 182 K |
  | TC2 | 186.6 K | ≈ 186 K |
  | TC8 | 197.6 K | ≈ 197 K |
  | station 5 | 206–209 K | ≈ 207 K |

- **Quoted uncertainty:**
  - Flag-0 points: ±1.5 K.
  - Flag 1/2 points: ±3 K, and they may belong to an overlapping TC of the same temperature.
  - Quench-time metrics: ±0.1 s where the knee is uncontested.
  - There is also a systematic +1 K bias relative to the Fig 1a/2a average (the run midpoint includes marker fill).

## Chilldown time by TC and station (`F2_fig1c_quench_metrics.csv`)
- **Definition (database/paper):** t_cd is the first time T_wall < T_sat + 10 K, using the rule in `chilldown-db-package/scoring/score.py`.
- **T_sat:** CoolProp "Nitrogen" at the **measured F2 exit pressure** P_exit(t), taken from `F2_bare_continuous_0p05g.csv` (the Fig 2b digitization). It is held at the end values outside 0.1–19.8 s. T_sat at 13.4 s is 94.7 K.
- **Secondary metric:** the 125 K crossing, kept only for comparison.

| station | z [m] | t_cd: bottom / side / top [s] | t_cd of station mean [s] | secondary 125 K crossing, station mean [s] |
|---|---|---|---|---|
| 1 | 0.1016 | 7.21 / — / 7.33 | 8.12 | 6.65 |
| 2 | 0.1524 | 8.74 / 8.35 / 8.32 | 8.59 | 7.87 |
| 3 | 0.2032 | 10.21 / 12.27 / 9.28 | 10.13 | 8.99 |
| 4 | 0.4064 | 12.11 / 12.17 / 12.02 | 12.12 | 11.63 |
| 5 | 0.6096 | not published | **13.98** | 13.39 |

- **Check of the rule on the existing set:** the same rule applied to the existing F2 exit average (Fig 2a) gives 13.81 s, against 13.98 s from the station-5 mean here.
- **The difference from Table 1 is expected.** Table 1's 14.6 s uses the authors' dT/dt ≈ 0 criterion.
- **TC6 has no t_cd (—).** Its plateau stays at about 105–108 K, just above T_sat + 10 K ≈ 104.7 K.
- **The rule is sensitive here.** The post-quench plateaus (about 100–108 K) lie within a few kelvin of T_sat + 10 K. A +1 K digitization bias, or the shared plateau strokes, can move or remove t_cd. This is why TC6 has none and TC8 crosses late (12.27 s), well after its knee (125 K crossing at 9.13 s). Where t_cd and the 125 K crossing differ by more than about 1 s, the TC was hovering near the threshold.

## Missing / caveats
- **No numeric data are published,** and error bars are "barely discernable".
- **The plateau after quench (95–105 K) is not resolvable per TC,** because the 15 curves overlap within about 5 K. Plateau values are shared-stroke values (flag 1/2).
- **The thermocouples are T-type at about 77–100 K.** The instrument uncertainty of about ±2–3 K exceeds the differences between TCs on the plateau.
- **Time origin:** the figure axis, the same as Figs 1a and 2a.

## Author decisions applied (2026-12-17)
1. Individual TCs are published except TC5, TC10 and TC15, which appear only as `station5_mean_K`. TC2 and TC12 are published but flagged as colour-confusable, and the per-point overlap flags are kept.
2. The chilldown time uses the database definition (T_sat + 10 K at the measured exit pressure). The 125 K crossing is kept only as `secondary_t_cross_125K_s`.
