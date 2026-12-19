# GRC-H2: NASA Glenn LH2 vertical-upflow line chilldown (tests 1b, 3b, 6b, 7b, 8b, 12b, 15b, 16b)

This is the pre-registered data set **GRC-H2** (`notes/preregistration_expansion.md` §2). It was digitized blind to any model: only the measured "TEST" series were extracted, and no OpenFLUME run was made. The script is `analysis/digitize_grc_lh2.py`. Run `.venv/bin/python analysis/digitize_grc_lh2.py write` from `chilldown-lowg/` to regenerate every file in this folder; `check` prints the calibration and cross-checks without writing anything.

## Sources
- **Figures (primary):** Sakowski, B.A., Hauser, D.M., Hartwig, J.W., Kassemi, M., "Validation of Heat Transfer Correlations in Line Chill-down Tests of Cryogenic Fluid in SINDA/FLUINT", AIAA 2018-4884. Author version is NASA NTRS 20180007316 (`lit/raw/found/sakowski2018_sinda_lh2_ln2_ntrs20180007316.pdf`).
  - Figs 29a–c, 30, 33a/b, 35a/b, 37a/b, 39a/b, 41a/b, 43a/b, 45a/b.
  - Table 2 (an image) gives the geometry.
  - The embedded rasters were extracted byte-for-byte with PyMuPDF to `lit/raw/sakowski2018_figs/` (`p<page>_<i>.png|jpeg`). PNGs are lossless. JPEGs are the PDF's own DCT stream, not re-encoded.
- **Slide deck:** NTRS 20180007083 (`lit/raw/found/sakowski2018_sinda_lh2_slides_ntrs20180007083.pdf`).
  - Slides 27–36 reuse the paper's rasters (md5-identical).
  - **Exception: slide 28 holds Fig 30 at higher resolution** (1862×888 PNG, `lit/raw/sakowski2018_slides_figs/s28_3.png`). This is the version used.
  - The slides also label each figure with its test conditions (tank P / Tsat / flow level). These agree with Ellis Table 1 for 3b, 16b, 8b and 6b.
- **Cross-check, and the source of 16b:** LeClair, Majumdar, Hartwig, Darr, "Nodal Modeling of Cryogenic Chilldown of a Liquid Hydrogen Transfer Line", 31st Space Cryogenics Workshop 2025, NTRS 20250004455 (`lit/raw/ntrs/20250004455.pdf`).
  - Slides 11–14: SD17/SD18 "Test Data" for tests 16b and 15b. These are **vector** polylines, read exactly with `page.get_drawings()`.
  - Slide 15: chilldown times and Re for 11 cases.
- **Test matrix:** Ellis et al., IJHMT 272 (2027) 129522 (`lit/raw/ellis2027_review.txt`), Table 1 (tank P, initial Psat/Tsat, method, flow level) and Table 2 (ranges).
- **Rig description:** Hartwig & Vera 2015 (NTRS 20150011065) and Umemura et al. 2019 (NTRS 20190032460).
- **Original papers:** Hartwig et al., IJHMT 137 (2019) 703 and IJHMT 156 (2020) 119204. These are not in `lit/raw` and were not consulted.

## Data availability
No public numeric time series were found. All curves are digitized from the published figures.

## Files
| file | content |
|---|---|
| `test<ID>_LH2_upflow.csv` (8 files) | `t_s, Tw_SD17_K, Tw_SD18_K, Tw_SD19_K, mdot_kg_s, P_PT3_kPa, P_PT4_kPa, P_PT5_kPa` on a uniform **0.1 s** grid starting at t = 0, with `#` header lines. NaN means not plotted, or outside the plotted span (the first 1–4 samples of some columns, where the curve starts a fraction of a second after t = 0). |
| `grc_lh2_cases.csv` | one row per pre-registered test: status, figures, t_end, initial and final wall T, conditions, Re, chilldown times (LeClair and re-derived), derived ṁ |
| `qc_overlay_<ID>.png` | digitized track (red) and isolated-marker centroids (green) over each source raster. Cyan ticks mark the calibrated grid lines and orange boxes the masked legends. For 3b, Fig 30 is included; for 15b/16b, the LeClair vector render is included. |
| `qc_all_tests.png` | all digitized SD17/SD18 histories |
| `raw_column_tracks.csv` | one row per image column for every panel, including Fig 45 (kept for transparency), with the min/max of the curve band |
| `sakowski_marker_centroids.csv` | centroids of isolated plotted samples (sparse-marker panels) |
| `leclair2025_<ID>_<SD>_vector_vertices.csv` | exact LeClair polyline vertices (15b, 16b) |
| `digitization_report.txt` | calibration residuals, sample gaps and all cross-checks (the script's console output) |

## Per-test content
| test | Ellis T1: tank P / Psat / Tsat / flow | Re (LeClair) | wall-T source | quantities | span |
|---|---|---|---|---|---|
| 1b | 207 kPa / 101 kPa / 20.3 K / MED | 40 340 | Sakowski Fig 33a/b | SD17 (0–39.4 s), SD18 (0–31.5 s) | 39.4 s |
| 3b | 207 / 138 / 21.4 / HIGH | 126 620 | Figs 29a–c, 30 | SD17, SD18, **SD19 (Pyrex)**, **ṁ, PT3, PT4, PT5** | 21.5 s |
| 6b | 345 / 276 / 24.2 / MED | 91 642 | Fig 41a/b | SD17, SD18 | 32.1 s |
| 7b | 207 / 101 / 20.3 / HIGH | 148 420 | Fig 35a/b | SD17, SD18 | 32.2 s |
| 8b | 345 / 276 / 24.2 / HIGH | 247 010 | Fig 43a/b | SD17, SD18 | 26.1 s |
| 12b | 276 / 207 / 22.9 / MED | 78 825 | Fig 37a/b | SD17, SD18 | 32.2 s |
| 15b | 276 / 207 / 22.9 / HIGH | 209 400 | Fig 39a/b (checked against LeClair slides 13–14) | SD17, SD18 | 32.2 s |
| 16b | 207 / 138 / 21.4 / MED | 58 296 | **LeClair slides 11–12** (see "Fig 45" below) | SD17, SD18 | 29.8 s |

- All eight are continuous-flow, bare-tube tests (Ellis Table 1 "Continuous").
- Figs 31, 34, 36, 38, 40, 42, 44 and 46 (void fraction and quality) and Fig 32 (radial nodes) are **model-only**. They contain no test data.
- SD19 test data are plotted only for 3b (Fig 29c).
- ṁ and the pressures are plotted only for 3b (Fig 30). No source found gives ṁ(t) or P(t) for the other seven tests.

## Geometry and sensors
Sakowski Table 2, rendered and read; values are for the vertical portion of the line:
- **Tube:** 304 SS, OD 12.70 mm, ID 10.21 mm (wall 1.245 mm). Ellis Table 2 gives 0.125 cm and L/D 36–202, consistent with this.
- **Lengths:**
  - Straight vertical section 2.29 m.
  - Sight-glass (SG) can/housing 0.15 m, leaving 2.14 m of SS pipe.
  - Approximately 31 m from SD23/PT4 to the vent.
- **Masses:**
  - SS tubing 0.770 kg (ρ = 8030 kg/m³).
  - SG can 1.932 kg in total, 0.580 kg effective.
  - Flow-control manifold 11.4 kg (4 orifices, 6 valves, 6 blocks).
  - Transfer line 4.111 kg in total; effective vertical line 2.758 kg.
- **Distances from the "inlet":**

| sensor | z [m] | z/D | mounted on |
|---|---|---|---|
| PT3 | 0.308 | 30.2 | line pressure (SINDA inlet pressure BC) |
| **SD17** | **0.371** | 36.4 | outer wall, **SS pipe** |
| **SD18** | **1.286** | 125.9 | outer wall, **SS pipe** |
| SD19 | 2.064 | 202.1 | outer wall of the **Pyrex sight glass**, not SS |
| SD23 (stream T), PT4 | 2.29 | 224 | directly downstream of the SG; PT4 = SINDA outlet BC |

- **SD19 is on the Pyrex SG.** Three sources say so: Hartwig & Vera 2015 ("two measurements on the SS pipe (SD17 and SD18), and one on the Pyrex SG (SD19)"), Umemura 2019 and Ellis 2027. Sakowski also models it with Pyrex properties ("WALL 30 PYREX"). Only SD17 and SD18 are on the SS tube.
- **SD16 and the other sensors outside the vertical line:**
  - SD16 is on the body of valve 2 at the bottom of the vertical line (no data plotted).
  - PT5 is upstream of the valve manifold.
  - The flow meter is a liquid meter in the horizontal line upstream of the manifold, range 0.0011–0.045 kg/s.
- Stream temperatures T5/T6 (tank) and T15/T23 are not plotted for these tests.
- **Environment** (Hartwig & Vera 2015, Umemura 2019):
  - Vacuum chamber at 1.33×10⁻⁷ kPa; cryoshroud at 250 K.
  - Heaters reset the line to about 250 K before each test, but the initial wall temperatures are non-uniform (240–257 K here).

## Boundary conditions found
- **Inlet state.** The tank liquid is conditioned to Tsat_initial and then pressurized with He to the tank pressure.
  - It is therefore subcooled with respect to the tank pressure by 2.7 K (1b, 7b), 1.6 K (3b, 16b), 1.2 K (12b, 15b) and 1.0 K (6b, 8b). These values use parahydrogen properties from CoolProp.
  - No line-inlet stream temperature is reported.
  - Ellis Table 2 lists "Tsat − Tinlet: 0 K". Sakowski's SINDA model uses quality 0 at the PT3 pressure. Umemura imposes 0.25 K subcooling.
  - In the CSVs the inlet is described as liquid at Tsat_initial with the line-inlet state not measured. Unit conversions: Ellis gives Tsat in K [°R]; both are recorded. Pressures are in kPa throughout, and no psia or °R conversions were needed for any plotted axis (axes read K, KPA, KG/SEC, SEC).
- **3b histories (Fig 30):**
  - ṁ: 0 for t < 0.65 s. It then rises to about 0.0035 kg/s at 3 s, shows a **triangular oscillation of ±0.0015 kg/s with a period of about 1.4 s between 5 and 13 s**, and reaches 0.0102 kg/s at 21.4 s (still rising). Record mean 0.0059 kg/s.
  - PT3: 100 → about 165 kPa.
  - PT4: 100 → about 160 kPa.
  - PT5: 214 ± 4 kPa.
  - PT3/PT4 start at about 100 kPa with the line vented, so the labelled kPa are **absolute**.
  - The "LUMP 9999 (SF EXIT BOUNDARY)" model curve lies exactly on PT4, because it is set equal to PT4 by construction. The digitized PT4 band includes that overlay.
- **Other tests:** only Re (LeClair) and the tank P / Psat / flow level (Ellis) are available.
  - If LeClair's Re is a liquid Re with µ_l,sat at Psat_initial, it implies ṁ = 0.0044 (1b), 0.0058 (16b), 0.0069 (12b), 0.0073 (6b), 0.0126 (3b), 0.0161 (7b), 0.0184 (15b) and 0.0197 kg/s (8b). These are in `mdot_from_Re_kg_s`.
  - This is an interpretation, because the Re definition is not stated. For 3b it gives 1.23× the end-of-record flow and 2.1× the mean, which suggests Re is a late-time or steady-state value. That is the usual convention in Hartwig's tables, but it is unconfirmed.
  - Hartwig & Vera 2015 Table 1 lists nominal per-leg flow rates (for example MED at 20.3 K = 0.69 kg/min = 0.0115 kg/s), stored in `mdot_nominal_HV2015_kg_s`. These **do not match** the Re-derived values (2.6× for 1b). The HV2015 cases are GFSSP cases from that paper and cannot be mapped to the "b" test IDs; their Table 2 initial temperatures do not match the b-test traces either.
  - **For the orchestrator:** whether "Re + tank P" satisfies §2 criteria (b) and (d) for the seven tests without histories is a pre-registration decision. It is not decided here.

## Digitization method
- **Calibration.**
  - Dashed grid lines are detected as peaks of low-chroma grey pixels.
  - A regular lattice (origin + spacing) is fitted robustly. One labelled grid line per axis fixes the values (t = 0 line; 20 K or other labelled line); these anchors were read from the tick labels and are listed in `FIGS`.
  - Pixel→value is the least-squares line through all detected lines (17–39 per x axis, 21–24 per y axis).
  - **Residuals:** at most 0.03 s in x. In y, at most 0.43 K over interior grid lines; up to 0.75 K at the top frame line, which coincides with the 250 K tick.
  - **Resolution:** 0.39–0.47 K/px and 0.018–0.038 s/px for the wall plots. Fig 30 (slide 28): 0.0127 s/px, 6.35×10⁻⁵ kg/s/px and 0.57 kPa/px.
- **Identifying the test series.** Every wall plot uses the same style for the legend entry "TEST SDxx": a light-blue line (about RGB 128,128,255) with navy filled squares and black edges.
  - The mask is: navy squares (kept by a 4×4 morphological opening, which removes the ≤3 px pure-blue model line "SF WALL (UF)"), plus light-blue pixels more than 3 px from blue model lines, plus solid-black dense-marker bands that are not adjacent to the pink-filled markers of the "PRESSURE BOUNDARY PT5" model run.
  - Legend boxes are detected and masked. The search is limited to above 22.5 K, because the walls plateau at 25–29 K while the model curves sit at 20–21.5 K.
  - **Fig 30:** the cyan line is ṁ (legend "FLOW RATE (TEST DATA)"); red/black/blue are PT3/PT5/PT4 ("TEST DATA PTx"). The red flow curve (model) and the green/olive LUMP 2 curves (model) are excluded by colour or panel.
- **Tracking.**
  - Continuity tracking per image column, following `digitize_kassemi2024_darr_tests.py`: choose the run nearest the linear extrapolation of the previous points, value = run midpoint, reject jumps.
  - Then linear interpolation onto 0.1 s.
  - Every panel was inspected visually; see the `qc_overlay_*.png` files.

## Digitization error
| check | result |
|---|---|
| Same data in two rasters (Sakowski Fig 33 vs Fig 45; see below) | SD17 0.44 K rms (max 1.8 K); SD18 0.23 K rms (max 1.1 K). Fig 33a marker centroids lie on the Fig 45a curve to 0.35 K rms. |
| Sakowski 15b raster vs LeClair 15b **exact vector** trace | SD17 0.80 K rms (max 4.1 K, at the knee); SD18 0.65 K rms (max 2.4 K). Best time shift 0.00 s, so the time origins agree. LeClair's trace is decimated to 0.71 s, which cuts corners at the knee. |
| Fig 30 slide-28 vs paper raster (independent) | ṁ 2.4×10⁻⁵ kg/s rms (max 1.1×10⁻⁴); PT3 0.18, PT5 0.16, PT4 0.34 kPa rms (max 1.0 kPa) |
| LeClair slide-15 chilldown times vs the same rule applied to our curves | 15 of 16 sensors: mean +0.14 s, rms 0.35 s, max 0.57 s. The table's resolution is 0.711 s (every tabulated time is an integer multiple of 0.7107 s). Details below. |

- **Stated uncertainty:**
  - Wall T: ±0.5 K on dense bands and plateaus; ±1 K in film boiling where markers overlap model curves; ±2–4 K right at the knee, equivalent to ±0.1 s.
  - Time: ±0.03 s.
  - ṁ: ±6×10⁻⁵ kg/s.
  - P: ±0.6 kPa.
- **ṁ zero offset:** before flow onset the plotted zero (tick label "2.60e-18") reads −2×10⁻⁵ kg/s, which is 0.4 px.
- **Sample gaps.** In the sparse-marker panels the logged samples have gaps of 0.75–2.1 s during the transient. Inside a gap the plotted line is a straight join, so the CSV values there are interpolation, not data. The gaps occur at the same times on SD17 and SD18, so they are DAQ or record gaps. Examples:
  - 7b: 2.0–3.5 s and 3.5–5.4 s (163→114 K).
  - 6b: 3.4–5.4 s.
  - 8b: 1.2–5.3 s.
  - 15b: 2.6–3.7 s.
  - 1b SD17: several gaps in 0.5–5.3 s, plus 8.7–10.2 s and 23.3–24.8 s.
  - The full list is in `digitization_report.txt`.

### Chilldown-time cross-check (LeClair slide 15)
- **Rule:** LeClair defines the chilldown time as "the time until dT/dt < 1 K/s for at least 10 % of the elapsed run time". It was implemented as the first t_e such that |dT/dt| < 1 K/s throughout [0.9 t_e, t_e], with a guard that excludes the initial flat portion.
- **Checking the implementation:** applied to LeClair's own vector traces it returns 8.94 / 10.64 s for 15b (table 9.25 / 10.67) and 20.13 / 24.02 s for 16b (table 20.60 / 24.15).
- **Applied to our curves** after decimation to 0.7107 s:

| test | SD17 table / ours (s) | SD18 table / ours (s) |
|---|---|---|
| 1b | 31.27 / 31.44 | 33.40 / — (Fig 33b ends at 31.6 s; the Fig 45b copy gives 33.78) |
| 3b | 14.22 / 14.17 | 16.36 / 15.95 |
| 6b | 12.80 / 13.37 | 16.35 / 16.75 |
| 7b | 12.08 / 11.64 | 14.22 / 14.79 |
| 8b | 7.11 / 7.27 | 9.25 / 9.46 |
| 12b | 17.77 / 17.86 | 20.62 / 21.09 |
| 15b | 9.25 / 9.23 | 10.67 / 11.18 |
| 16b (LeClair trace) | 20.60 / 20.32 | 24.15 / 24.29 |

- This independently confirms the test identification and the time axes of all eight tests.
- The full-resolution rule is noisier (pixel jitter exceeds 1 K/s on the plateaus), so use the decimated values. Knee times (first time within 3 K of the plateau) are given in `grc_lh2_cases.csv`.

## Inconsistencies, ambiguities, caveats
1. **Sakowski Fig 45 ("16b") test data are test 1b's data.**
   - The "TEST SD17/SD18" curves of Fig 45 coincide with Fig 33 (1b) to within the digitization error (0.44 / 0.23 K rms; Fig 33a samples lie on Fig 45a to 0.35 K).
   - They give LeClair's 1b chilldown times (31.15 s SD17; 33.78 s SD18), not 16b's (20.60 / 24.15 s).
   - They differ from LeClair's 16b test-data traces by about 51 K rms, and no time shift within ±3 s reconciles them.
   - The SINDA model curves in Fig 45 differ from those in Fig 33, and slide 31 labels Fig 45 with 16b's conditions. So the model was run for 16b but the 1b test file was pasted in.
   - **Therefore `test16b_LH2_upflow.csv` uses LeClair 2025's 16b vector traces, which are the same test from a different source.** This is not a substitution of another test, but it is a deviation from "Sakowski Figs 29–46" as the source named in §2. It needs orchestrator approval or a dated deviation entry.
   - The Fig 45 digitization is kept in `raw_column_tracks.csv` (labelled `fig45*`). Fig 45 extends 1b's record to 45 s; it was **not** merged into the 1b CSV.
   - If this is not accepted, 16b would have to be recorded as "test data not plotted in Sakowski".
2. **Origin of the axial positions.**
   - Sakowski Table 2 measures from the "inlet"; Ellis's L/D 36–202 = 0.371/D … 2.064/D confirms that reference.
   - Sakowski's Fig 3 inset measures from SD16 / valve 2 instead: PT3 6.51 cm, SD17 13.1 cm, SD18 104.5 cm, SD19 182.2 cm, top 205.6 cm. These are consistently **0.24 m smaller**, so Table 2's inlet lies about 0.24 m upstream of SD16.
   - Sakowski's text puts the SINDA flow inlet "at SD16".
   - Other stated lengths: LeClair gives the total length as 198 cm; Hartwig & Vera / Umemura give 1.61–1.62 m and 3.42 kg for the "warm section"; Ellis's text says 2.2 m and its Table 2 says 2.29 m.
   - The z-origin for the position factor (§1) must be fixed by the orchestrator. Table 2 values are recorded here.
3. **1b record lengths.** SD18 (Fig 33b) ends at 31.6 s, about 2 s after the knee; this is enough for a plateau, but shorter than LeClair's 33.4 s. SD17 runs to 39.4 s.
4. **ṁ(3b) oscillation.** The 5–13 s zig-zag consists of straight segments with vertices every ~0.7 s. It could be a real flow oscillation or a sparse-sampling artefact; the source does not say. The flow meter sits upstream in the horizontal line, so ṁ is not the flow at SD16 during the transient.
5. **Not filtered, not model output.**
   - The test series show irregular sample spacing, gaps and small physical bumps (for example 3b SD17 rises from 28 to 29 K at 12 s), which is consistent with raw logged data.
   - LeClair's traces are the same data decimated to 0.711 s; they match Sakowski 15b to 0.8 K.
   - Nothing indicates that a plotted test series is model output, apart from the Fig 45 mix-up (item 1).
6. **Initial wall temperatures.** These are the first digitized values and are non-uniform: SD17 240–257 K, SD18 246–250 K, SD19 268 K (3b).
   - 7b SD17 starts at 240 K and 1b SD17 at 257 K; both are as plotted.
   - For 16b, LeClair's trace starts at 239.4 K (SD17) and 246.3 K (SD18). LeClair plots the first point at t ≈ −0.02 s.
