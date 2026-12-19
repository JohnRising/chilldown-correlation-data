# NBS Report 9264 Fig. 9: saturated LH2 at 7.6 atm, 200-ft copper line, non-uniform initial wall temperature

This is one wall-temperature history from NBS Report 9264. It is **not** one of the runs in `data/nbs9264/`, which has no saturated 7.6 atm LH2 run. It is also outside the NBS-LEN set of `notes/preregistration_blind2.md`, which covers only the shortened lines. Whether it enters any protocol set is for the author to decide.

- **Blind status:** digitized from the source only. No OpenFLUME run was made and no model output was looked at.
- **Script:** `analysis/digitize_nbs9264_fig09.py`. From `chilldown-lowg/`, `write` regenerates every file here. `check` regenerates into a scratch directory, prints the report and says whether the tables here are byte-identical (they are; `write` was also run twice with identical hashes).
- **PyMuPDF:** the script needs PyMuPDF. It is not in `requirements-v050.txt`. In this checkout `.venv050` already has `pymupdf` 2.2 (nothing was installed for this folder). Otherwise install it outside the venv as `data/nbs_cr91256_length/README.md` describes, and run with `PYTHONPATH=<dir>`. CoolProp is used only for Tsat.

## Source, licence
- **Citation:** Brennan, J.A., Brentari, E.G., Smith, R.V., Steward, W.G., *Cooldown of Cryogenic Transfer Lines – An Experimental Report*, NBS Report 9264 (NASA-CR-81338), 7 Nov 1966. NTRS 19670007291 (`lit/raw/ntrs/19670007291.pdf`, git-ignored).
- **Licence:** US Government work (NBS, NASA contract R-45).
- **Data availability:** no numbers are published for this test. The PDF is a ~300-dpi bilevel scan with an OCR layer. The figures are printed landscape.

## Files
| file | content |
|---|---|
| `nbs9264_fig09_lh2_7p6atm_nonuniform.csv` | Long format `time_s, station_m, T_wall_K`, the same columns and header style as `data/nbs9264/nbs9264_fig0*_lh2_*.csv`. Uniform dt = 0.1 s from the first to the last marker of each station, with no extrapolation. |
| `nbs9264_fig09_metadata.csv` | One row with the same columns as `data/nbs9264/nbs9264_runs_metadata.csv`. |
| `nbs9264_fig09_markers_raw.csv` | Every plotted circle (`kind=marker`: t, T, page pixel, ring score, detection, guide margin, note) and the traced points of the drawn curve between markers (`kind=curve`). |
| `qc_overlay.png` | Markers by station (orange squares = hand-verified additions) and the resampled CSV over the scan, plus the fitted grid. Zooms show the station-4 knee and the station 1/2 merge; another panel shows the Fig 8 cluster at 7.6 atm; the last plots the digitized histories. |
| `digitization_report.txt` | Calibration, every marker, and the cross-checks (the script's output). |

## Test conditions (page refs: printed page / PDF page)
| item | value | source |
|---|---|---|
| figure | Fig 9, "Line temperature history with saturated liquid hydrogen at a driving pressure of 7.6 atm with the downstream portion of the line partially precooled" | p. 27 / PDF 31 |
| fluid, state | LH2, **saturated**: the dewar liquid is saturated at the driving pressure. The dewar liquid temperature "was only measured on runs in which the liquid was saturated at an elevated pressure", but the value is not given. The report says "otherwise the temperature was the saturation temperature at the indicated driving pressure". Tsat(7.6 atm) = 29.7 K for normal H2 (29.6 K para), from CoolProp. | p. 3 / PDF 7; p. 4 / PDF 8 |
| driving pressure | 7.6 atm. The dewar is "rapidly pressurized" and the inlet valve actuated pneumatically. The atmospheric pressure is about 0.82 atm (620 mm Hg). The 7.6 atm is taken as absolute, as in the `data/nbs9264` files: CR-91256 plots this test at 99.6 psig, which is 7.60 atm absolute with 0.82 atm ambient. | p. 4 / PDF 8; CR-91256 Fig 6 |
| line | Vacuum-insulated copper inner tube, 61.0 m (200 ft), OD 1.90 cm (3/4 in), ID 1.59 cm (5/8 in), horizontal | p. 2 / PDF 6; Fig 1, p. 19 / PDF 23 |
| stations | #1–#4 at **6.1, 24.4, 43.0 and 60.4 m (20/80/141/198 ft)** from the supply dewar; the line ends at 61.0 m. Independently, the pressure figures label the stations L = 610, 2438, 4298 and 6035 cm (Figs 16–19). Wall thermocouples are copper-constantan with an LN2 reference, on the inner-tube wall (Fig 1 detail). | Fig 1 / PDF 23; p. 3 / PDF 7; Figs 16–19 / PDF 38–41 |
| inlet | A 300-L supply dewar. Inside it are a turbine flowmeter (6.94 L/s) and the ball valve (when used). The globe and gate valves sat outside the dewar. | Fig 1; p. 3 / PDF 7 |
| outlet | The line discharges at its end, 0.6 m downstream of station 4, to the atmosphere (about 0.82 atm). There is no outlet pressure measurement; see the Fig 19 note below. | Fig 1; p. 4 |
| what the test is | "One test was run, however, in which the initial line temperature distribution was such that the upstream portion of the line was warmer than the downstream portion ... the heat from the upstream section of the line is transferred to the downstream section via the flowing stream and subsequently removed by the stream. Figure 9 shows the results of that test, and the cooldown time is included in figure 8 where it fits the data from uniformly warm lines very well." | pp. 5–6 / PDF 9–10 |
| run number, valve, flow | **None given** for Fig 9. No run number or flow rate appears anywhere in the report for this test. The valve is not stated ("valve type ... [had] an apparent effect on line pressures but not on line temperature histories", p. 4). | — |
| cooldown-time definition | "the time associated with the low temperature knee in the temperature vs. time curve 60.4 m from the supply dewar", "within a few seconds of the time taken to achieve steady flow and steady pressures" | p. 5 / PDF 9 |

**Initial wall temperature (first plotted value per station; this figure):**

| station | position | first value | notes |
|---|---|---|---|
| 1 | 6.1 m | **286.7 K** at t = 0 | Already falling at t = 0 (277 K at 0.95 s). |
| 2 | 24.4 m | **279.0 K at t = 12.1 s** | **Not plotted before 12 s.** The curve starts with a short stub just left of the 12-s marker. |
| 3 | 43.0 m | **248.0 K** at t = 0 | Solid (filled) symbol. Rises to 281.1 K at 20 s before cooling. |
| 4 | 60.4 m | **214.8 K** at t = 0 | Dips to 212.3 K at 3.5 s (drawn curve), then rises to 273.0 K at 30 s. |

The text gives no initial-temperature values. It says only that the upstream part was warmer than the downstream part, which is consistent with 287 > 248 > 215 K. The caption says "downstream portion of the line partially precooled". There is no initial value for station 2.

**Digitized span:** station 1 0–29.0 s, station 2 12.1–29.0 s, station 3 0–38.0 s, station 4 0–41.0 s. The markers are 21, 18, 24 and 23; the traced curve points are 344, 215, 429 and 523.

## Digitization method
- **Rendering:** PDF page 31 is rendered at 300 dpi (the scan resolution), thresholded and rotated upright.
- **Calibration:**
  - Every grid line is found from long straight ink runs: x every 5 s from 0 to 45 s; T every 50 K from 0 to 300 K.
  - Each line is then fitted as a straight line from its centre in 30-px windows along it (robust least squares), so skew and rotation are followed per line.
  - Pixel → value is piecewise-linear between the fitted lines, evaluated at the point.
  - Scale: 0.0188 s/px and 0.188 K/px.
- **Markers:**
  - The open circles (~23 px across, ~10 px hole) are found by FFT ring matching: the score is the ink cover of the annulus r = 7–10 px minus the ink cover of the disc r ≤ 4 px. Threshold 0.85.
  - Four hand-verified additions (`FIX_ADD` in the script, recorded in `note`): the solid station-3 symbol at t = 0, and three circles partly filled in the scan. None were rejected.
  - The three symbols on the t = 0 axis read −0.03, +0.03 and +0.09 s and are set to t = 0.
  - Stations are assigned by the nearest of four coarse guide polylines, which are used only to separate the curves. The smallest assignment margins (6 px) are at the crossings near 13 s (stations 2/3) and 26 s (stations 3/4). These were checked visually in the overlay.
- **Curve between markers:** a least-cost path through the ink between neighbouring rings, kept to the stroke centre by a cost of 1/edt². This follows knees the markers miss. The traced curve differs from straight lines between markers by 0.7–1.2 K rms at stations 1–3.
  - At station 4 the difference is 5.7 K rms (max 54 K at 40.1 s). The curve drops almost vertically just after the 40-s marker (along the 40-s grid line) and bends at about 40.2 s / 40 K.
  - Straight lines to the 41-s marker would put the station-4 Tsat+10 K crossing at 40.85 s instead of 40.20 s.

## Error and cross-checks
| check | result |
|---|---|
| grid-line fits (Fig 9) | Line straightness residual ≤ 0.75 px rms. Skew corrected: up to 2.4 px (x lines) and 7.2 px (T lines, = 1.4 K) across the plot. A single affine map would leave 0.07 s / 0.5 K max at the grid nodes; the piecewise map is exact there. |
| marker times vs whole seconds (the symbols are 1-s readings of the record) | n = 84, mean +0.002 s, rms 0.053 s, max 0.15 s |
| **cooldown time, Fig 9 vs Fig 8** | **Fig 9 station 4:** knee (first T < T_min + 10 K) at 40.3 s; first T < Tsat + 10 K at 40.2 s. **Fig 8 (PDF 30):** the triangle labelled "initial line temperature not uniform (see Fig. 9)" lies at 7.60 atm, **under a stack of three subcooled circles**, and only the lower part of its interior is visible. It was placed from that visible edge using the two isolated triangles on the same figure (height 28 px). That gives **t_cd = 42.1 s** (box centre) or 41.4 s (centroid); the symbol spans 40.1–44.0 s, so ±1.5 s. CR-91256 Fig 6 plots a saturated LH2 point at 99.6 psig (7.60 atm), 43.6 s (`data/nbs_cr91256_length`), which is presumably the same test. Fig 9 lies 1–3 s earlier than both. This is consistent with the "within a few seconds" definitions and the unknown t = 0 offset. |
| Fig 8 calibration | Grid lines are broken by lettering but fitted the same way. Skew up to 10 px (x) and 33 px (y, = 4.6 s over the width) is corrected. Line residual ≤ 1.4 px rms. The circles of the 7.6 atm stack read about 38.6, 43.5, 45 and 46.5 s (approximate; overlapping). CR-91256 has subcooled points at 7.6 atm at 38.2 and 46.9 s. |
| initial temperatures vs text | Only the qualitative statement exists (upstream warmer than downstream; downstream partially precooled). The first values agree with it. |

**Stated uncertainty:**
- Markers: ±0.05 s, ±0.5 K.
- Traced curve: ±0.1 s, ±1 K. At curve crossings and on the vertical station-4 drop: up to ±0.1 s, ±3 K.
- The plotted curves are the authors' fair drawing of oscillograph records. The report says the temperature accuracy was "sacrificed" to cover the range, and that low-temperature curve crossings are measurement error (p. 6).

## Boundary conditions available, and gaps
- **Available:**
  - P_drive = 7.6 atm, constant (dewar pressure).
  - Saturated inlet liquid at Tsat(7.6 atm).
  - Geometry and copper wall.
  - Vacuum insulation (no heat-leak value).
  - Discharge to the atmosphere.
  - Per-station initial wall temperature for stations 1, 3 and 4.
- **Missing:**
  - Mass-flow history and any flow value.
  - Run number.
  - Valve.
  - The station-2 initial temperature and its record from 0–12 s.
  - Initial wall temperature between stations: the profile along the line is known at three points only.
  - Inlet line temperature between the valve and station 1.
  - A visual or stream-temperature record.
- **Possibly the same test, not stated:** NBS 9264 Figs 18–19 (PDF 40–41) are "line pressure history with saturated liquid hydrogen at a driving pressure of 7.6 atm using the ball valve", at all four stations. Fig 18 covers 0–9.5 s; Fig 19 covers 10–48 s.
  - Evidence for the link: Fig 8 and CR-91256 Fig 6 show only one saturated 7.6 atm test. In Fig 19 the station-4 (6035 cm) pressure collapses at about 40 s and the station-3 pressure at about 38–40 s, close to the Fig 9 knees.
  - Evidence against certainty: the report says other saturated tests were run with the inlet partly precooled and are not in Fig 8.
  - These figures were **not digitized**. Read by eye only, the station-4 pressure is not at 0.82 atm: it rises from about 1 to about 3 atm before about 40 s. If the identity is accepted, Fig 19 would give a measured station-4 pressure history, an outlet-side boundary condition.
- **Inclusion criteria (§2 of the preregistration, if the author applies them):**
  - (a) wall history ✓
  - (b) driving pressure ✓ (no flow)
  - (c) saturated inlet ✓
  - (d) atmospheric discharge ✓
  - (e) geometry ✓

## Missing / caveats
1. **Station 2 starts at 12.1 s.** The protocol rule is "first recorded value", which here is 279 K at 12 s, not a t = 0 value. Its earlier temperature lies somewhere between stations 1 and 3 but is not shown. The author must decide how to initialize it (e.g. 279 K, or interpolate between stations 1 and 3 at t = 0, about 268 K by position). Neither is in the source.
2. **Station 1 and 2 curves merge at about 27.5 s.** The circles at 28.0 and 29.0 s lie on the common line and are given to both stations, so both end at 29.0 s, 35.3 K. Without them station 2 would end at 26.9 s, 40.8 K, just above Tsat + 10 K = 39.7 K.
3. **Low-temperature readings.**
   - Station 1 sits at 43–35 K for 15 s, a reading floor above Tsat = 29.7 K.
   - Station 3 ends at 47.4 K (38 s) and **never reaches Tsat + 10 K in the plotted record**.
   - Station 4 ends at 26.8 K, below Tsat.
   - The station-1 crossing of Tsat + 10 K is very sensitive to the ±1 K reading of the floor: 22.6 s on the traced curve, 21.5 s with straight lines between markers.
   - Whether the 30 K floor rule or any other floor treatment applies is for the author to decide.
4. **t = 0** is not defined in the caption. Station 1 is already cooling at t = 0, as in the Fig 6 flag of `data/nbs9264`.
5. **Fig 8 point** is partly hidden; see the cross-check above (±1.5 s).
6. The line is the NBS 9264 200-ft line (L/D ≈ 3800), 1 g horizontal.
7. This test is not part of any pre-registered set. Using it in blind set 2 would need a dated deviation entry.
