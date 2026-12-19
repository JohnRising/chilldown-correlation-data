# GRC-CH4O2 — NASA ICPTA LCH4 and LOX horizontal transfer-line chilldown (Hartwig et al. 2022 ATE)

**Source:** Hartwig, J., Meyerhofer, P., Stiegemeier, B., Morehead, R., "Liquid methane and liquid oxygen horizontal chilldown experiments of a 2.54 and 11.43 cm transfer line", *Applied Thermal Engineering* (2022) 118042, doi:10.1016/j.applthermaleng.2022.118042. Accepted manuscript, © 2022 Elsevier, made available under the Elsevier user licence (https://www.elsevier.com/open-access/userlicense/1.0/). PDF: `lit/raw/found/hartwig2022_ch4lox_ate_am.pdf`; text extract `…_am.txt`. Secondary: the Ellis 2027 review (`lit/raw/ellis2027_review.txt`), Table 2, which copies the manuscript's Table 7.

The tests were run at the NASA Armstrong Test Facility (ISPF, formerly Plum Brook B-2) during the Integrated Cryogenic Propulsion Test Article (ICPTA) campaign, January–March 2017.

Pre-registration: `notes/preregistration_expansion.md` §2 (data set ID GRC-CH4O2). Digitization was finished before any simulation of this set and without reference to any model output.

## Data availability
The paper publishes no numeric data. Figs 6–9 of the accepted manuscript are **vector graphics** (KaleidaGraph PDF output). Every data marker is a separate PDF drawing object, so the values were **extracted exactly from the drawing list** (PyMuPDF `page.get_drawings()`) rather than traced from a raster. Figs 1–5 are rasters (photo, CAD, and sensor-layout drawings), and were read at 300 dpi.

## Files
| file | content |
|---|---|
| `<date>_<fluid>_<line>_st<N>.csv` | One per plotted test/station. Columns: `t_s, Tw_top_K, Tw_side_K, Tw_bottom_K, Tsat_K, P_from_Tsat_kPa`. Header comments give source, test BCs, geometry, sensors, environment and digitization error. |
| `<date>_<fluid>_in_st<N>_avg.csv` | Fig 9 curves, which are the authors' **average** of top/side/bottom: `t_s, Tw_avg_K`. No Tsat line is plotted in Fig 9. |
| `grc_ch4o2_cases.csv` | Full transcription of Table 6 (10 tests, 15 rows), plus derived columns (diameter implied by Re, recommended ṁ, Tsat(P_in), subcooling) and flags for digitized histories, figures and files. |
| `grc_ch4o2_stations.csv` | Station positions, TC names, and geometry for each line. |
| `grc_ch4o2_raw_markers.csv` | Every extracted marker and line sample (26.7 k rows), with PDF coordinates, drawing sequence number and calibrated value. No resampling. |
| `digitization_summary.csv`, `digitization_qc.txt` | Per-file first/last values, t_cd per TC, top−bottom ΔT, axis-fit residuals, legend checks, and all cross-checks below. |
| `qc_overlay_fig6.png … fig9.png` | Extracted markers (colour) and the resampled CSV (black line) drawn over a 300-dpi render of the source panel. |
| script | `analysis/digitize_grc_ch4o2.py` (`.venv/bin/python analysis/digitize_grc_ch4o2.py write` regenerates everything). |

The wide CSVs are linear interpolations of the native markers onto a 0.25 s grid (Figs 6 and 9) or a 1 s grid (Figs 7 and 8). Where the bracketing native gap is larger than 3× the median spacing, the value is left empty. **Use `grc_ch4o2_raw_markers.csv` for the native sampling.** The LOX data were logged at a low scan rate: about 5 s per point outdoors and about 3 s indoors.

## Which tests have histories (mapping to Table 6)
| Fig | Test (Table 6) | Line | Station(s) | Series | File(s) |
|---|---|---|---|---|---|
| 6a, 6c | 10, 3/10/2017 LCH4, 448 kPa, G 150 | inside LCH4 | 2, 4 | top/side/bottom + Tsat | `20170310_LCH4_in_st2/4.csv` |
| 7a–d | 5, 3/2/2017 LOX | outdoor | 1–4 | top/side/bottom + Tsat | `20170302_LOX_out_st1..4.csv` |
| 8a | 2, 2/2/2017 LOX | outdoor and inside | 2 (both) | outside T/S/B + outside Tsat; inside T/S/B + inside Tsat | `20170202_LOX_out_st2.csv`, `20170202_LOX_in_st2.csv` |
| 8b | 3, 2/14/2017 LOX | outdoor and inside | 1 (both) | as 8a | `20170214_LOX_out_st1.csv`, `20170214_LOX_in_st1.csv` |
| 9a | 1 (32 psia = 220.6 kPa), 4 (35 psia = 241.3), 3 (50 psia = 344.7) | inside LOX | 1 | average of 3 TCs | `20170131/20170228/20170214_LOX_in_st1_avg.csv` |
| 9b | 6 (27 psia = 186.2 kPa), 9 (40 psia = 275.8), 10 (65 psia = 448.2) | inside **LCH4** | 2 | average of 3 TCs | `20170203/20170302/20170310_LCH4_in_st2_avg.csv` |

Tests **without** any wall history: LOX test 1 outdoor, LOX test 4 outdoor, LOX test 5 inside, LCH4 tests 7 and 8. The text says "the shape … for the other 4 LCH4 tests is qualitatively the same", but those curves are not shown.

**Fig 9b is LCH4, not LOX.** Its caption says "LOX … inside transfer line", but the dates and pressures in the caption (2/3 186 kPa, 3/2 276 kPa, 3/10 448 kPa) and the legend psia values match only LCH4 tests 6, 9 and 10. 2/3 and 3/10 were LCH4-only days, and LOX on 3/2 was at 310 kPa = 45 psia. The final temperatures (~124 K) are LCH4 values. The decisive check: the 65 psia series equals the mean of the Fig 6a top/side/bottom TCs (test 10, station 2) to 0.09 K rms at zero time shift. Fig 9a is LOX, consistent with its legend and Table 6.

**Time axes.** The paper does not define the origin. Fig 6/9b (test 10) share a clock. In Fig 8 the inside-line series are plotted on the **outdoor** clock: the inside chilldown starts at ≈595 s (2/2) and ≈794 s (2/14), after the outdoor leg was chilled to vent (procedure §2.2). Fig 9a "50 psia" matches the Fig 8b inside mean with t(Fig 8) = t(Fig 9) + 794.5 s (rms 0.62 K, 46 points), so it is the same data.

## Geometry (§2.1 text, Figs 3–5, Tables 1–3)
All lines are 304 SS, horizontal, with 4 TC stations of 3 Type E TCs each (top, side, bottom) on the **outer** wall. The plotted values are raw outer-wall readings. z is measured from the inlet station (PT plus stream TC).

| line | OD | wall | ID | length | stations z [m] | environment |
|---|---|---|---|---|---|---|
| inside LCH4 (3rd leg, MK1–12) | 2.54 cm (1") | 0.165 cm (0.065") | 2.21 cm | 4.11 m | 2.13, 2.79, 3.45, 4.11 | uninsulated; ISPF vacuum chamber at partial vacuum < 3.5 kPa (air) |
| inside LOX (3rd leg, OK1–12) | 2.54 cm **as stated, see below** | 0.165 cm | 2.21 cm | 5.92 m | 3.71, 4.45, 5.18, 5.92 | same chamber |
| outdoor LOX (1st leg, OK13–24) | 11.43 cm (4.5") | 0.602 cm (0.237") | 10.23 cm (4.026") | 5.08 m | 1.63, 2.79, 3.96, 5.08 | **outdoors, insulated**: 5.08 cm Foamglas (k = 0.0245 W/m K) with aluminium jacket (ε = 0.1) |

- Station 4 is the line exit in all three lines (411/508/592 cm = stated length). For the inside lines, the exit is the inlet of the ICPTA vehicle.
- Pressure and flow sensors:
  - inside LCH4: PT-MT1 (redundant PT-MT2) and TC-MW1 at z = 0, with flow meter FM-ML1 upstream of the isolation valve;
  - inside LOX: PT-OT1, TC-OW1 and FM-OL1;
  - outdoor LOX: PT120 and TIE123, with **no flow meter**.
- There are no PTs near stations 2–4. An exit PT sits inside the vehicle, and the authors say inlet and exit pressure "did not vary significantly".
- The second leg (facility to chamber wall) is existing VJ pipe and is not instrumented. It drops ≈14.3 m vertically to the inside lines.
- Table 5: pipe height above floor/ground is 7.62 cm.
- Table 4 emissivities used in the six-surface radiation model for the inside lines: line 0.5 ± 0.01, floor 0.8 ± 0.05, ICPTA 0.15 ± 0.1, lower side wall 0.92 ± 0.01, upper side wall 0.48 ± 0.01, ceiling 0.11 ± 0.01. Chamber surface temperatures are **not given**.
- Authors' outdoor parasitic-heat model:
  - solar 350 W/m² (annual mean in northern Ohio), absorptivity 0.08 for exposed SS and 1 for "black foam";
  - convection to 300 K air via Churchill–Chu (their Eq. 4);
  - gas conduction negligible.
- Authors' inside-line parasitic-heat model: gas convection negligible; gas conduction (air) plus radiation.
- Wind and actual ambient temperatures were not reported.

## Boundary conditions per test
These are all in `grc_ch4o2_cases.csv` and in each CSV header.
- **Mass flow:** only the Table 6 time-average G. No flow history is published for any test.
- **Pressure:** only the plotted saturation-temperature line, which the authors say was "calculated based on the measured pressure in the line". It is converted to `P_from_Tsat_kPa` with CoolProp; 0.23 K per coordinate quantum corresponds to ±3–4 kPa.
  - Plotted Tsat agrees with Table 6 P_in for LCH4 test 10 (455 vs 448 kPa) and LOX test 2 outdoor (178 vs 172 kPa).
  - It is lower for LOX test 5 outdoor (245 vs 262 kPa) and test 3 outdoor (177 vs 207 kPa).
  - For the inside LOX lines it rises from ~150–170 to 240–350 kPa during the test (Table 6: 255 and 345 kPa).
  - Figs 9a/b have no Tsat line, so only the Table 6 P_in is available.
- **Inlet temperature:** only the Table 6 average.
  - LOX-inside T_in is 109–117 K, i.e. 5–17 K **above** Tsat(P_in), and LCH4 tests 6 and 8 are 2–4 K above. These readings are not of subcooled liquid. The authors state that every inside test except LCH4 test 10 had a saturated inlet and was "not salvageable" for HTC correlation work.
  - The outdoor LOX inlet is subcooled by 1–6 K, and LCH4 test 10 by 2.4 K.
- **Initial wall temperature:**
  - outdoor LOX: 270–276 K;
  - inside LOX: 286–290 K;
  - LCH4 test 10: 261–262 K at t ≈ 0.1 s, already slowly falling. The test 10 wall did not start at ambient; the first marker is at t = 0.09 s.
- **Outlet:**
  - outdoor leg: during its chilldown the flow was routed to a **vent** through a three-way valve (§2.2). The vent pressure is not given; the plotted Tsat implies 180–250 kPa line pressure.
  - inside legs: discharge into the ICPTA vehicle, back pressure not reported.

### Mass flow / diameter inconsistency (inferred; affects ṁ by up to a factor 2.5)
- **Evidence:**
  - With the stated IDs, ṁ = G·A gives outdoor/inside LOX mass-flow ratios of 2.0–2.6, although the legs are in series.
  - Re = G·D/μ_l,sat(P_in) gives D = 3.46–3.50 cm for **all five LOX-inside rows**, versus a stated ID of 2.21 cm.
  - For the outdoor rows the same calculation gives 11.4–11.7 cm (tests 1–2) and 10.1–10.5 cm (tests 3–5). These outdoor values depend on the viscosity choice: subcooled-liquid μ gives 11.5–12.2 cm.
  - With D_in = 3.5 cm and D_out = 11.43 cm (tests 1–2) or 10.2 cm (tests 3–5), the in-series legs carry the same ṁ to 0–4 % in every test.
  - The same assumption reproduces the abstract's "flow rate 0.1–6 kg/s": max 5.58 kg/s for LOX test 2 inside, min 0.058 kg/s for LCH4 test 10. With 2.21 cm the maximum would be 2.2 kg/s.
- **Interpretation:** the authors converted the inside-line flow-meter ṁ to G with a **3.5 cm** diameter for the LOX inside line, and applied the same ṁ to the outdoor leg with an inconsistent area (OD 11.43 vs ID ≈10.2 cm). The section-3 phrase "3.5 cm and 10.2 cm transfer line" is this pair.
- **Recommended ṁ:** `mdot_recommended_kg_s` = G·π/4·D_used², which reproduces the measured ṁ. The stated-ID product is kept in `mdot_G_x_A_statedID_kg_s`.
- **Unresolved geometric question:** is the LOX inside line really 2.54 × 0.165 cm? The §2.1 sentence is word-for-word the LCH4 description. A 1.5" × 0.065" tube (ID 3.48 cm) would fit the 3.5 cm. This affects wall heat capacity and the station G. Nothing in the paper settles it, so the stated values are kept in the CSVs and flagged.
- **Outdoor-line flow (no meter):** Table 6 G_out describes ṁ_in/A_out. It does not necessarily describe the vented flow during the outdoor chilldown, which in Fig 8 occurs **before** flow is routed to the inside leg.
- **LCH4 rows:** Re-implied D is 2.0–2.8 cm with no consistent pattern, so the stated ID 2.21 cm is used.

## Other inconsistencies and how they were resolved
| item | sources | resolution |
|---|---|---|
| line diameters "2.54 and 11.43 cm" (title, §2.1, Table 7, Ellis) vs "3.5 cm and 10.2 cm" (§3 text, Ellis §3.2 prose) | OD of the LCH4 line and outdoor LOX line vs flow diameters used for the LOX G/Re | as above: geometry from §2.1; 3.5/10.2 cm explained as the G/Re reference diameters of the LOX legs |
| outdoor wall 0.602 cm (§2.1) vs 0.5 cm (Table 7 / Ellis) | §2.1 gives a self-consistent set (11.43 − 2×0.602 = 10.23 cm = 4.026") | 0.602 cm used. Note §2.1 calls it "schedule 10S", but these are schedule 40 dimensions (4" sch 10S wall is 0.120") |
| lengths "4.1 m, 5.1 m" (Table 7 / Ellis) | LCH4 4.11 m and LOX outdoor 5.08 m; omits LOX inside 5.92 m (Fig 5) | all three listed |
| G 100–6000 kg/m²s, Re 4×10⁴–1.32×10⁶, P 100–450 kPa (§3) vs G 105–190, Re 42 000–49 000, P 200–450 (Table 7 / Ellis) | §3 ranges cover all Table 6 rows. Table 7 describes only the 1 634 *salvaged* points: LCH4 test 10 (G 150, Re 3.9×10⁴) plus LOX outdoor film-boiling points | not a conflict; the Table 6 values are used |
| Table 6 G unit "kg/m^2" | typo | kg/m²s |
| "Black foam … absorptivity 1" vs "aluminium shielded covering ε = 0.1" | §2.3 | both recorded; unclear which surface faces the sun |
| Fig 9 caption "LOX" for panel (b) | see above | LCH4 tests 6/9/10 |
| §3.2 "stratification shown for all three tests…G = 550, 170, 210" | matches Table 6 outdoor rows of tests 2, 3, 5 | confirms the Fig 7/8 mapping |
| Fig 6a "~70 % of chilldown time in film boiling" | digitized: film boiling ends (T < 190 K, upper dashed line) at 22.6–22.8 s; t_cd(Tsat+10 K) 26.4–26.8 s; reaching Tsat+2 K takes 29 s | 77–86 % depending on the definition of chilldown end; the authors' end point is not defined |
| Fig 7d "top sensor still 100 K above saturation at end" | digitized 105 K (206.9 vs 101.9 K at 646 s) | consistent |
| "only station 1 shows full quench" (Fig 7) | final T − Tsat: st1 top/side/bottom +21/+2/+0 K; st2–4 top +82…+105 K | consistent, but the st1 top TC is still 21 K above Tsat at the end |

## Digitization method and error
- **Axis calibration:** per panel, a linear least-squares fit of the major tick marks (4.08-pt black strokes on the frame) to the numeric tick labels, which are real PDF text. Max residuals are ≤ 0.20 s and ≤ 0.16 K, which is ≤ ½ of the 0.12-pt coordinate quantum in every panel. Quantum per panel:

  | panel | time per quantum | temperature per quantum |
  |---|---|---|
  | Fig 6, Fig 9 | 0.10 s | 0.15–0.19 K |
  | Fig 7 | 0.42 s | 0.23 K |
  | Fig 8 | 0.65 s | 0.23 K |

- **Marker centres:** bbox centre of each glyph. For '+' the centre is taken from the vertical and horizontal strokes; for '×', from the '\' stroke midpoint; triangles carry a ≤ ½-quantum centroid offset.
- **Total extraction error:** ≤ ±0.2 K and ≤ ±0.4 s (Fig 7) / ±0.65 s (Fig 8). The 1-σ is smaller.
- **Independent check:** Fig 9b "65 psia" (author-averaged, 2 534 markers) against the mean of the Fig 6a top/side/bottom markers gives **0.09 K rms, mean −0.00 K, max 1.0 K** (max at the steep quench). This bounds the digitization and plotting error.
- **Saturation lines:**
  - black lines are chains of 0.84-pt filled squares or dashes, and bbox centres lie on the line to ≤ ½ quantum;
  - the Fig 8 green "Inside saturation" line is a stroked polyline with open squares.
- **Resampling** to the CSV grid adds linear-interpolation error between native samples. This matters only for the LOX data, sampled every 3–5 s, during fast quench drops.
- **Instrument uncertainty (Table 5):** T ±1 K, P ±1.33 kPa.

### Series identification
- Series were separated by glyph shape, colour and size. Each was checked automatically by locating the glyph in the legend box on the same row as its label (`legend glyph check` in the headers):
  - Figs 6/7 and the outside series of Fig 8: Top = blue open square, Side = red '+', Bottom = green triangle, Saturation = black line;
  - Fig 8 inside series: top = blue filled triangle, side = red '×', bottom = blue open circle, saturation = green line + squares;
  - Fig 9: blue circle / red '+' / green triangle.
- All checks resolved to the expected label, and no series is ambiguous.
- In Fig 8 the inside top and inside bottom series are both blue; they are distinguished by shape (filled triangle vs circle).
- In Fig 6 the three TCs overlap almost completely, but are separate drawing objects, so overlap does not cause confusion.

## Stratification (relevant to the 1-D model test)
Values are top − bottom outer-wall ΔT, from `digitization_qc.txt`.
- **Inside LCH4 (2.21 cm ID, test 10):**
  - station 2: ≤ 1.5 K;
  - station 4: up to 13.7 K, only during the quench front, where bottom/side/top reach Tsat+10 K at 34.9/35.9/36.5 s.
  - Essentially 1-D, as the authors say.
- **Inside LOX (2/2 st2, 2/14 st1):**
  - transient ΔT of 18–40 K during the quench, partly an artefact of 3 s sampling on a steep drop;
  - per-TC t_cd within 3–7 s;
  - after quench the 2/2 station-2 top TC drifts 10 K above the bottom TC (112 vs 102 K at ~997 s).
- **Outdoor LOX (10.23 cm ID): strong, persistent stratification at every station and test.**
  - Top−bottom ΔT reaches 100–126 K. At the end of the record it is still 21 K at Fig 7 station 1 (only 7 K at Fig 8b station 1) and 67–102 K at the downstream stations.
  - Bottom TCs reach Tsat+10 K at 146–312 s. Top TCs at stations 2–4 never do. Side TCs fall between.
  - A 1-D (circumferentially uniform) wall cannot represent these local histories. Any station-average comparison should state which TC(s) are used.

## Missing data
- No mass-flow histories for any test, and no flow meter at all on the outdoor LOX line.
- No inlet or exit pressure histories; only the plotted Tsat lines (Figs 6–8) and the Table 6 averages.
- No inlet-temperature histories.
- No vent or back pressure, ambient temperature, wind, or chamber surface temperatures.
- Histories are missing for LOX test 1 out, 4 out and 5 in, and for LCH4 tests 7 and 8. For LOX inside tests 1 and 4 and LCH4 tests 6 and 9 only the TC average at one station is available (Fig 9).
- Only stations 2 and 4 of test 10 are shown for LCH4. Fig 8 shows one station per line.
- Boiling curves (Fig 6b/6d, also vector) were **not** extracted. They are optional per the task and are derived quantities.

## Notes for the pre-registered BC reconstruction (for the orchestrator; nothing here was changed)
- Pre-registration §2 calls GRC-CH4O2 "uninsulated" outdoors and indoors, with "natural convection and radiation to the recorded ambient". The manuscript instead says:
  - the **outdoor LOX line is insulated** (5.08 cm Foamglas, k = 0.0245 W/m K, Al jacket ε = 0.1);
  - the **inside lines are in a partial vacuum (< 3.5 kPa)**, where the authors neglect convection and use gas conduction plus radiation;
  - no ambient temperature is recorded (the authors assume 300 K outdoors).
  This may need a dated deviation entry before simulation.
- The LOX-inside diameter (2.21 vs ~3.5 cm) and the derived ṁ (factor 2.5) must be settled, or reported as a sensitivity, before the inside LOX cases are run.

