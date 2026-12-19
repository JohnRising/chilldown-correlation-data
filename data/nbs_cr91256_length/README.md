# NBS-LEN: NBS copper transfer line shortened to 150, 82 and 25 ft (LN2 cooldown times), with the 200-ft points

This is the pre-registered data set **NBS-LEN** (`notes/preregistration_blind2.md` §2).

- **Blind status:** digitized blind. Only the "experimental" symbols were extracted; the "calculated" lines (the authors' Fanno-flow model) were ignored. No OpenFLUME run was made.
- **Script:** `analysis/digitize_nbs_cr91256.py`. From `chilldown-lowg/`, run `write` to regenerate every file here, or `check` to print the calibration and cross-checks only.
- **PyMuPDF requirement:** the script needs PyMuPDF, which is not in `.venv050`. Install it outside the venv: `uv pip install --python .venv050/bin/python --target <dir> --no-deps pymupdf`, then run with `PYTHONPATH=<dir>`. CoolProp from `.venv050` is used only for Tsat.

## Source, licence, availability
- **Citation:** Steward, W.G., Smith, R.V., Brennan, J.A., "Cooldown time for simple cryogenic pipelines", preprint of a paper presented at the Tenth Midwestern Mechanics Conference, Colorado State University, Fort Collins, 21–23 Aug 1967. NBS Cryogenics Division, NASA (SNPO) contract R-45. **NASA-CR-91256, NTRS 19680009845** (`lit/raw/ntrs/19680009845.pdf`, git-ignored).
  - The NTRS record lists the authors as Brennan, Smith, Steward; the title page reads Steward, Smith, Brennan.
- **Licence:** US Government work. NTRS marks it "GOV_PUBLIC_USE_PERMITTED"/PUBLIC.
- **Data availability:** no numeric data are published. The PDF is an image-only scan (20 pages, about 300-dpi CCITT bilevel). All figures were raster-digitized from PDF page 20.

## Files
| file | content |
|---|---|
| `nbs_cr91256_cooldown_times.csv` | One row per plotted experimental symbol in Figs 6, 7 and 8 (66 rows). Columns: fluid, line length, liquid state, P_drive (psig as plotted; absolute assuming 0.82 atm ambient), **t_cd (s)**, T_inlet, marker pixel and score, `in_protocol`, `duplicate_of`, `note`. |
| `qc_overlay_figs6-8.png` | Kept markers (shape and colour by series, with the t_cd label) over the scan. Cyan marks the grid lines; orange marks the excluded legend and curve-label boxes. |
| `digitization_report.txt` | Grid calibration, all kept markers and all cross-checks (the script's console output). |

## Figures and tests
| figure (p. 20) | content | rows | protocol |
|---|---|---|---|
| Fig 8, "Effect of pipe length on subcooled liquid nitrogen cooldown time" | LN2 subcooled; 200 ft ○, **150 ft △, 82 ft □, 25 ft ▽** | 150 ft: 6; 82 ft: 3; 25 ft: 3; 200 ft: 18 | **150/82/25 ft: included (12 tests, t_cd only).** 200 ft: database only (= NBS 9264 line, the same tests as Fig 7 subcooled). |
| Fig 7, LN2, 200 ft | saturated △ (6), subcooled ○ (14) | 20 | database / cross-check (200-ft NBS 9264 line) |
| Fig 6, LH2, 200 ft | saturated △ (3), subcooled ○ (13) | 16 | database / cross-check |
| Fig 2, "typical line temperature history, subcooled LH2, 75 psig" | 200 ft, 4 stations | — | **not digitized: it is NBS 9264 Fig 5**, already in `data/nbs9264/nbs9264_fig05_lh2_5p9atm.csv`. Same run: 75 psig = 5.9 atm abs; same curve start times of 1, 18, 35 and 45 s at the four stations, and the same knee at about 57 s at station 4. |
| Figs 1, 3–5 | apparatus schematic; Moody chart; Mach number; model chart | — | no test data |

**The in-protocol tests** (Fig 8, LN2 subcooled, digitized values):

| line | P_drive psig (abs atm, with 0.82 atm ambient) | t_cd [s] |
|---|---|---|
| 150 ft (45.7 m) | 23.9 (2.45), 25.1 (2.53), 49.8 (4.21), 49.9 (4.22), 73.8 (5.84), 76.0 (5.99) | 163.5, 166.4, 90.9, 101.0, 66.9, 66.8 |
| 82 ft (25.0 m) | 24.7 (2.50), 49.7 (4.20), 74.7 (5.90) | 75.3, 47.3, 29.9 |
| 25 ft (7.62 m) | 24.8 (2.51), 49.9 (4.22), 74.9 (5.92) | 24.1, 19.8, 13.0 |

- The two 150-ft markers at 24 psig, and the two at 75 psig, are drawn side by side (offset about 1 and about 2 psi). They are read as two separate tests at the nominal 2.5 and 5.9 atm. Their x positions reflect drafting offsets, not measured pressure differences.
- **There are no LH2 tests on the shortened lines** in this source. The protocol table's "LH2, LN2" for NBS-LEN is satisfied only by the 200-ft LH2 points, which are outside the "shortened" scope.

## Boundary conditions (sources: CR-91256 pp. 4, 10–11, Fig 1; NBS Report 9264 §§2–3)
- **Line:** vacuum-insulated **copper**, ID 0.625 in (1.59 cm), OD 0.75 in (1.90 cm), wall 1.55 mm, horizontal. 200 ft (61.0 m) long, "shortened to 150, 82, and 25 ft" for Fig 8. The supply dewar (300 L) holds the inlet valve and a 6.94 L/s turbine flowmeter.
  - **This agrees with `data/nbs9264/README.md`** (61.0 m, ID 15.9 mm, OD 19.0 mm).
  - CR-91256 Fig 1 labels the instrument stations at **6.1, 24.4, 43.0 and 60.4 m (20/80/141/198 ft)**, with the line ending at 61.0 m. This settles the station-location inconsistency noted in the `nbs9264` README in favour of the metadata (20/80/141/198 ft).
  - For the shortened lines, the position of the "discharge measuring station" is not stated.
- **Driving pressure:** "the inlet tank pressure which was held constant during a run", in psig.
  - With Boulder ambient 0.82 atm (NBS 9264), the plotted psig maps onto the NBS 9264 absolute set: 24.7 → 2.5, 37.6 → 3.4, 49.7 → 4.2, 62.4 → 5.1, 74.7 → 5.9, 99.6 → 7.6, 124.6 → 9.3, 149.6 → 11.0 atm. The digitized pressure groups fall on these values within ±0.1 atm (report).
  - The 12.3 psig LN2 points (1.66 atm) are not in NBS 9264.
- **Inlet state:** "subcooled" means the supply liquid is close to its atmospheric boiling temperature, T_in = Tsat(0.82 atm) = 75.7 K for LN2 and about 19.5 K for LH2. "Saturated" means the liquid was warmed to Tsat(P_drive) before cooldown.
- **Outlet:** discharge to the atmosphere, about 0.82 atm.
- **Initial wall temperature:** **not given per test.** The line is "uncooled" and at ambient; the NBS 9264 histories start at 270–307 K.
- **Mass flow:** not plotted. The drive is pressure-driven (criterion (b) is met by the driving pressure).
- **Cooldown-time definition** (p. 10): "essentially the time from the first admittance of liquid into the pipe until the discharge measuring station registered liquid saturation temperature. Actually the stabilization of the inlet flow rate was used as the indication because it was a more sharply defined point."
  - NBS 9264 defines it as the low-temperature knee at 60.4 m, "within a few seconds of the time taken to achieve steady flow".

**Inclusion (§2 a–e) for the 12 shortened-line tests:**
- (a) t_cd ✓
- (b) driving pressure ✓
- (c) subcooled, saturated at 0.82 atm ✓
- (d) atmospheric outlet ✓
- (e) copper tube, diameters, length ✓

All 12 are **included, t_cd only**. No exclusions among the 150/82/25-ft tests.

## Digitization method
- **Rendering:** PDF page 20 rendered at 300 dpi (the scan resolution) and thresholded.
- **Calibration:**
  - Grid lines (every 20 psig and every 50 s) are located per panel. The frame is taken from projection peaks; each interior line is the row or column with the longest ink run within ±15 px of the evenly spaced prediction.
  - Positions are refined separately in the top/bottom (left/right) thirds to follow the scan skew, which is at most 4.9 px in x and 7.3 px in y.
  - Pixel → value is piecewise-linear between grid lines, interpolated across the panel.
  - Scale: 0.117 psi/px and 0.297 s/px (Figs 7/8); 0.296 s/px (Fig 6).
- **Markers:**
  - FFT template matching. Score = stroke coverage − 0.5 × ink inside the hull. Threshold 0.62, NMS radius 0.45 glyph, and a minimum centre spacing of 9 px between kept markers. Long horizontal and vertical lines (grid) are removed first.
  - Templates are isolated *data* markers of the same page. The Fig 6/7 legend glyphs are drawn in the lettering font and are 20 % larger, so they do not match. Fig 8 uses its 150-ft legend triangle.
  - The legend blocks and the in-plot curve labels ("SAT.", "SUB.", "200 FT.", "150", "82", "25") are excluded by explicit boxes, shown in the overlay.
  - Three hand-verified corrections (`FIX` in the script, recorded in `note`), all on 200-ft points: two circles re-labelled from triangle, and one curve crossing rejected.

## Digitization error and cross-checks (`digitization_report.txt`)
| check | result |
|---|---|
| Fig 8 200-ft vs Fig 7 subcooled (the same tests drawn twice, independently calibrated) | 6 pressure groups with equal counts: Δt mean +0.29 s, rms 0.46 s, max 0.7 s |
| 200-ft points vs the station-4 knees (first T < T_min + 10 K) of the 11 digitized NBS 9264 wall histories (`data/nbs9264`) | each NBS 9264 run has a CR-91256 point within 0–7 s. Examples: LH2 subcooled 2.5 atm knee 140 s vs points 139 and 145; 5.9 atm 59 vs 53 and 59; 11.0 atm 26 vs 26 and 33; LN2 saturated 2.5 atm 244 vs 251; LN2 subcooled 5.9 atm 80 vs 84 |
| digitized pressures vs the NBS 9264 nominal absolute pressures (0.82 atm ambient) | within ±0.1 atm (±1.5 psi) |

- **Stated uncertainty:** t_cd ±1 s (markers ±3 px; grid residual ≤ 1 px after skew correction) and P ±0.5 psi for isolated markers. The dominant error for the shortened lines is drafting offsets of side-by-side symbols (±2 psi in x).

## Missing / caveats
1. **Stacked 200-ft symbols are under-counted.**
   - Fig 7 at 75 psig shows about 5 overlapping circles; 1 was detected. Fig 8 at 75 psig: 3 of about 4. Fig 6 at 150 psig: 3 of about 4. At 37.5 psig, one Fig 7 subcooled circle is hidden under a saturated triangle; Fig 8 shows it at 207 s.
   - This affects only database/cross-check rows. It does **not** affect the 12 protocol tests, which are all isolated or resolvable.
2. **No per-test initial wall temperature, flow history or valve type** for the shortened-line tests. The initial wall temperature is ambient, about 270–300 K (NBS 9264).
3. **The t_cd definition differs from the protocol's.**
   - Source: inlet-flow stabilisation, about when the discharge station reaches Tsat.
   - Protocol: first T_wall < Tsat + 10 K.
   - For the shortened lines the discharge-station position is not given. The natural model choice is the line end (the 200-ft station 4 was 0.6 m from the end); the author must decide.
4. The 25-ft line has L/D ≈ 480. The authors note their model fails there; this is not relevant to digitization.

## NBS Report 9264 Figs 9 and 39–41 (checked; not digitized; decision for the author)
- **Fig 9** ("line temperature history with saturated LH2 at 7.6 atm with the downstream portion of the line partially precooled"): 4 stations, 0–41 s.
  - This is **not one of the runs in `data/nbs9264/`**, which has no saturated 7.6 atm LH2 run. It is a separate test with a non-uniform initial temperature (stations 3 and 4 start at about 250 and 215 K), and its cooldown time is in NBS 9264 Fig 8 (labelled "initial line temperature not uniform").
  - Per the instruction ("if they map to runs already in `data/nbs9264/`"), it was not digitized. It is a clean wall-history candidate, but it lies outside NBS-LEN (200-ft line).
- **Figs 39 and 40:** inlet flow (L/s) for the first 0.16 s and 2 s of subcooled LH2 at 7.6 atm, with the ball and globe valves; the same tests as the Fig 28 pressure traces.
  - `data/nbs9264/` has a subcooled 7.6 atm LH2 run (Fig 6), but NBS 9264 does not say which valve or test produced Fig 6 ("valve type did not affect temperature histories"). The mapping cannot be established.
  - These traces cover only 0.16–2 s of a 44 s cooldown, so they would not supply a flow BC.
- **Fig 41:** LN2 subcooled 5.9 atm, ball valve, 0–15 s inlet flow with reversals and station-2 pressure, taken "from [1]" (Steward 1965, an earlier test series). It does not map to the `data/nbs9264` Fig 14 run.
- **Result:** none of Figs 39–41 maps demonstrably to a run in `data/nbs9264`, so no `nbs9264_flow_*.csv` was written.
