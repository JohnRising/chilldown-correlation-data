# UF-2017: UF parabolic-flight LN2 chilldown, bare and coated tubes (Chung et al. 2021, npj Microgravity 7:21)

**Source:** Chung, J.N., Dong, J., Wang, H., Darr, S.R., Hartwig, J.W., "An advance in transfer line chilldown heat transfer of cryogenic propellants in microgravity using microfilm coating for enabling deep space exploration", *npj Microgravity* 7, 21 (2021), doi:10.1038/s41526-021-00149-5. Open access, CC BY 4.0. Received 27 Oct 2020, accepted 19 May 2021.
- Article PDF: `lit/raw/found/chung2021_npj.pdf` (git-ignored).
- Supplement: `lit/raw/found/chung2021_npj_MOESM1_ESM.pdf` (git-ignored).
- Existing text extract: `lit/raw/chung2021_npj.txt`.
- The brief's working title ("... low-thermal-conductivity coatings") is not the published title. The published title and author list are given above.

**Campaign:** University of Florida, four parabolic flights on the Zero-G Corp. Boeing 727, 20–24 March 2017 (Methods p.9–10). NASA STMD Flight Opportunities award NNX16AP68G.

**Pre-registration:** `notes/preregistration_blind2.md` §2, data set ID UF-2017. This set was digitized before any simulation of it. No model output of any kind was read or used.

## Data availability (checked 2026-12-17)
- The Data Availability statement (p.10) reads: "The authors declare that the data supporting the findings of this study are available within the paper."
- The only supplementary file is MOESM1, the Nature Research **Reporting Summary** (3 pages of form, no data).
- **No numeric time series is published.** All histories were therefore digitized from the figures.

## Files
| file | content |
|---|---|
| `case01_bare_100psig_lowg_fig3a.csv` | **Primary file for Case 1.** Fig. 3a: outer-wall T of all 6 TCs (2 stations) and the z-acceleration g/g_1g (dashed line). |
| `case01_bare_100psig_lowg_fig3b.csv` | Fig. 3b: the "µ-g" TC1–3 curves. These are the Fig. 3a data replotted, with t shifted by 0.40 s (see cross-checks). |
| `case01_bare_100psig_lowg_fig5_TC1.csv` | Fig. 5a and Fig. 5d: TC1 curve labelled "0L, 100 psig". **This curve conflicts with Fig. 3a TC1** (see Caveats). |
| `case02_bare_80psig_lowg_fig5b_TC1.csv` | Case 2, Fig. 5b: TC1 (the only published outer-wall history of Case 2). |
| `case03_bare_60psig_lowg_fig5d_TC1.csv` | Case 3, Fig. 5d: TC1 (the only published outer-wall history of Case 3). |
| `cases01-03_bare_lowg_fig2_inner_TC3_derived.csv` | Figs 2a, 2c and 2e: **inner**-wall TC3 for Cases 1–3, which the authors computed from the outer TC (Burggraf inverse method). Derived, not measured; for cross-checks only. |
| `ref28_bare_100psig_1g_horizontal_fig3b.csv` | Fig. 3b: the 1-g horizontal "terrestrial counterpart" TC1–3 (ground test of ref. 28). |
| `coated_TC1_fig5_database_only.csv` | **Database only (coated), outside the protocol.** All coated-tube TC1 curves of Figs 5a–e. |
| `uf2017_test_matrix.csv` | Table 2 (all 18 tests) plus the Table 1 η_CD and M_coolant values. Also: derived Tsat, subcooling and Re check, the list of published histories per test, and the blind-set flag. |
| `raw_columns_all_panels.csv` | Every digitized image column of every series, before resampling: pixel x/y, run extent, run length, calibrated value. |
| `digitization_qc.txt` | Image hashes, axis-fit residuals, all cross-checks, and the initial/final value and t(T<110 K) of every column. |
| `qc_overlay_fig2.png`, `qc_overlay_fig3.png`, `qc_overlay_fig5.png` | Digitized columns drawn over the source raster. Dots are visible pixels, x marks are filled values, dotted boxes are masks. |
| script | `analysis/digitize_uf2017.py`. `write` regenerates everything from the PDF; `check` regenerates in memory and verifies the files byte for byte. Run with `.venv050/bin/python`. PyMuPDF (`pymupdf` 2.2) was installed into `.venv050` with `uv pip`; it is needed to read the PDF. `requirements-v050.txt` was not changed. |

All CSVs carry `#` header lines with the source, test, boundary conditions, geometry and digitization method.

Grid and units:
- Time series are on a 0.05 s grid in SI units (t_s, K).
- A value is left empty where the curve is not visible for more than 4 image columns (≈0.13 s).
- Native resolution is one column ≈ 0.032 s (Figs 3, 5) or 0.050 s (Fig. 2). For native sampling, use `raw_columns_all_panels.csv`.

Column conventions:
- `Tw_TC<n>_<pos>_z<mm>_K` holds only the pixels actually visible.
- `*_filled_K` also fills stretches where the curve is hidden under a curve drawn later. The rules are under "Digitization method".

## Test conditions (Table 2, PDF p.10; Table 1, PDF p.7)
| case | coating | P_in [psig] | Re_in | G_ave [kg/m²s] | t_end [s] | T_in [K] | Tsat quoted [K] | ΔT_sub [K] | η_CD [%] | M_coolant [kg] | in blind set 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | none | 100 | 63,030 | 455 | 21.0 | 95.95 | 100.23 | 4.28 | 25.57 | 1.1269 | **yes** |
| 2 | none | 80 | 58,909 | 436 | 21.5 | 89.82 | 97.53 | 7.71 | 24.38 | 1.1497 | **yes** |
| 3 | none | 60 | 35,073 | 300 | 21.55 | 90.96 | 94.73 | 3.77 | 27.21 | 0.8938 | **yes** |
| 4–8 | 1L | 100/80/60/40/30 | see CSV | | | | | | | | no (coated) |
| 9–13 | 3L | 100/80/60/40/30 | see CSV | | | | | | | | no (coated) |
| 14–18 | 4L | 100/80/60/40/30 | see CSV | | | | | | | | no (coated) |

Table notes from the source:
- Footnote: "Conditions are based on the upstream TC station."
- Re_in = G_ave·D/µ_l, with µ_l the saturated-liquid viscosity at the inlet pressure.
- G_ave is "the time-averaged (over the duration of reduced gravity period)" mass flux.
- The text calls T_in the "LN2 inlet degree of subcooling, Tin". The tabulated values (84–96 K) are inlet temperatures, not subcoolings.
- Case 4 has NA for Re, G and T_in.
- The bare tube was not run at 40 or 30 psig because the on-board LN2 ran out after the 60 psig test (first flight).

What is derived (`uf2017_test_matrix.csv`):
- ΔT_sub = Tsat quoted − T_in.
- P_abs = psig·6.894757 + 101.325 kPa. With CoolProp this reproduces the authors' printed Tsat at 100, 80, 40 and 30 psig to 0.01 K; at 60 psig it gives 94.37 K against the printed 94.73 K. So psig is relative to a standard atmosphere, not to the (unreported) cabin pressure.
- Re recomputed from G_ave and µ_l(sat, P_in) does **not** reproduce the tabulated Re_in: the differences reach 12 %.

## Geometry, sensors, environment (Methods p.9; Fig. 6c, d)
- **Test section:** 304SS, 57.2 cm long, OD 12.70 mm, ID 11.68 mm (wall 0.51 mm), horizontal.
  - "Mounted parallel to the plane floor": the acceleration vector is perpendicular to the flow.
  - 2.54 cm of tube protrudes from each side of the vacuum chamber.
- **Wall TCs:** 6 T-type TCs soldered to the **outside** of the tube.
  - Upstream station, z = 14.9 cm from the test-section inlet: TC1 top, TC2 side, TC3 bottom.
  - Downstream station, z = 40.1 cm: TC4 top, TC5 side, TC6 bottom.
- **Pressure:** two cryogenic PTs on short welded side tubes, one near each TC station. **Their histories are not published.**
- **Upstream of the test section:** a subcooler gives vapour-free, subcooled liquid at the inlet. A three-way globe valve sits at the inlet; 30 % of its mass is counted in the authors' chilldown mass, Eq. 2. The flow network and procedure are those of Darr et al. 2016 (npj Microgravity 2:16033, ref. 23).
- **Flow measurement:** "measured time-dependent coolant mass flow rate" (Eq. 4); relative uncertainty 2.57–4.91 %. Only G_ave is published.
- **Environment:**
  - 316SS vacuum chamber at about 1 Pa (diaphragm plus turbomolecular pump).
  - Parasitic heat is below 10 % of the lowest film-boiling flux and below 1 % for most points.
  - Measured z-acceleration within ±0.01 g during the microgravity window (text p.4).
  - Low-g window about 18 s, between two 1.8 g periods (Fig. 7).
  - The text says microgravity "ended" at 17.5 s in the Case 1 test.
- **Agreement with other UF folders:**
  - Same tube and stations as `data/uf2016/` (Darr 2016 npj, meta.json: 304SS, L 0.572 m, ID 11.68 mm, OD 12.70 mm, TCs at 14.90 and 40.1 cm). The paper says the rig is the Darr et al. rig "with minor modifications and improvement".
  - **Differs** from `data/hartwig2022_F2/`, which is the later campaign with a new test section: 5 stations at 0.102–0.610 m, 3 TCs each, and a 0.61/0.676/0.914 m length inconsistency. It shares only the tube cross-section (12.70/11.68 mm SS304).

## Tests and inclusion (pre-registration §2: criteria a–e)
| test | published wall history | (a) | (b) flow | (c) T_in | (d) pressure | (e) | decision |
|---|---|---|---|---|---|---|---|
| Case 1, bare, 100 psig, low g | Fig. 3a TC1–6 (primary); Fig. 3b TC1–3; Fig. 5a/5d TC1 (conflicting); Fig. 2a inner TC3 | yes | G_ave | 95.95 K | P_in only (supply tank, stated) | yes | **include** |
| Case 2, bare, 80 psig, low g | Fig. 5b TC1; Fig. 2c inner TC3 | yes (1 station, 1 TC) | G_ave | 89.82 K | P_in only | yes | **include** |
| Case 3, bare, 60 psig, low g | Fig. 5d TC1; Fig. 2e inner TC3 | yes (1 station, 1 TC) | G_ave | 90.96 K | P_in only | yes | **include** |
| 1-g horizontal counterpart, bare, 100 psig (ref. 28 ground test) | Fig. 3b TC1–3 | yes | ref. 28 Table 2 case 1: Re 63,178, "G_ave 2,362 kg/m²s" (inconsistent with its own Re; Re implies ≈455) | **not published** (npj or ref. 28: "subcooled", no value) | 100 psig | yes | **exclude: fails (c)**; digitized, author to decide |
| Cases 4–18, coated | Fig. 5 TC1 (all except 11, 13); Fig. 4 (4, 9, 14) | | | | | | outside protocol scope (coated); database only |
| bare 40, 30 psig | not run | | | | | | n/a |

Case 1 "(d)": no outlet or line pressure history is published. Under the pre-registration's BC rule ("otherwise the tabulated or stated values"), P_in is the only stated pressure. See caveat 3.

## Digitization method
- **Images.** The figures are rasters (`get_drawings()` holds only page furniture). The script extracts the embedded images byte for byte into `lit/raw/chung2021_figs/`:
  - Fig. 2: `p3_img0.jpeg`, 1300×2196, grey JPEG;
  - Fig. 3: `p4_img0.png`, 950×1004, Flate, lossless;
  - Fig. 5: `p5_img0.jpeg`, 1900×1485.
  - SHA-256 prefixes are in `digitization_qc.txt`. The nature.com "full" PNGs are re-encodings of the same rasters, slightly cropped, and were not used.
- **Calibration.** For each panel:
  - the frame is taken from the dark row and column runs;
  - inward tick marks on the left and bottom (and right for the g axis) are detected and matched to the printed values;
  - a linear least-squares fit gives pixel → value.
  - All ticks matched (5–8 per axis). Max residual ≤ 0.51 px (≤ 0.23 K, ≤ 0.02 s).
  - Scales: Fig. 3 0.65 K/px and 0.032 s/px; Fig. 5 0.64 K/px and 0.032 s/px (Fig. 5c 0.025 s/px); Fig. 2 0.43 K/px and 0.050 s/px; Fig. 3a g axis 0.0037 g/px.
- **Curves.**
  - Each pixel is fitted as an alpha blend of white and each MATLAB line colour in the panel. A pixel is assigned to the colour with the smallest residual if α ≥ 0.45 (0.6 for black in Fig. 2). Coloured classes also need RGB chroma ≥ 35, which rejects grey text and arrows.
  - Per image column, pixel runs are clustered. The run nearest the series' predicted row is taken by continuity tracking, with runs touching the previous column's run counted as connected so that vertical knees are kept.
  - The value is the alpha-weighted centroid row.
  - Seeds: coloured curves start from the centre of their largest connected component; black curves start at t ≈ 0.
  - Short isolated specks (< 5 columns) away from the seed segment are dropped.
  - Masks (shown in the overlays): legends and insets for all series; text and arrowheads only for black series. In Fig. 2 the dashed T_LFP/T_CHF guide lines are blanked (rows more than 30 % dark).
  - One manual end limit: Fig. 5d "4L, 100 psig" is cut at t = 7.3 s, the visible end of the olive curve. Beyond it, olive-classified pixels are red/black blend fringes.
- **Hidden curves.** Curves overlap: legend draw order puts TC1 under TC2, under TC3, … under TC6. Visible-only columns are left empty. `*_filled_K` columns take the covering curve's value only in three cases:
  - (i) an interior hidden stretch whose visible ends are both within 3 px (≈2 K) of the covering curve;
  - (ii) a leading stretch, if the first visible point is within 3 px of the covering curve;
  - (iii) a trailing stretch, once the covering curve is flat (|slope| < 0.3 px/column) and colder than the last visible point, starting at most 15 columns later.
  - These rules apply to Fig. 3a TC1 and TC2, Fig. 3b µ-g TC1 and TC2, and the bare curves of Figs 5a, 5b and 5d.
  - The authors state that the upstream TCs "collapsed virtually into one single curve" until about 17 s (p.3–4).
- **Error estimate** (details in `digitization_qc.txt`):
  - Repeatability: the same curve digitized from Fig. 5a and Fig. 5d agrees to 0.17 K rms, max 0.50 K (0L); 0.25 K (4L); and 0.32 K rms, max 3.2 K at the 1L knee.
  - Fig. 3b µ-g TC3 = Fig. 3a TC3 shifted by +0.40 s: 0.61 K rms (n = 397). TC2 (filled): 0.32 K rms.
  - Fig. 2a inner TC3 vs Fig. 3a outer TC3 (t < 16.5 s): inner lower by 0.29 K mean, 0.33 K rms. This is the same clock, and the authors' inner-minus-outer offset is physically signed.
  - Fig. 5b Case 2 TC1 vs Fig. 2c Case 2 inner TC3: 1.6 K rms at +0.05 s (different TCs, consistent).
  - Annotation check: Fig. 2a gives T_LFP = 117.1 K at a film-boiling duration of 17.3 s (text). The digitized inner TC3 is 117.1 K at t = 17.20 s.
  - Suggested uncertainty:
    - visible columns ±1 K outside knees (line width 3–4 px);
    - filled columns ±2 K;
    - knee timing ±0.1 s (±0.15 s for Fig. 3b µ-g TC3, where the knee column is partly lost under an arrowhead);
    - plus the TC instrument uncertainty, which the paper does not state (it refers to Darr et al. 2016, IJHMT 103).

QC numbers (time of first T < 110 K, from the files, not a scoring metric):
- Case 1 (Fig. 3a): TC1 18.75 s, TC2 17.70 s, TC3 17.50 s, TC4 18.10 s, TC5 17.95 s, TC6 17.85 s.
- Case 2 TC1: 18.30 s. Case 3 TC1: 17.55 s.
- End plateaus: Case 1 97.7–100.3 K across TCs; Case 2 97.9 K; Case 3 93.6 K.
- Initial wall T: Case 1 ≈ 293–295 K (TC5/TC6 at 0.15 s; filled TC2 291.8 K at 0.15 s); Case 2 TC1 278.6 K (filled, 0.15 s); Case 3 TC1 259.2 K (filled, 0.15 s).

## Missing / caveats
1. **No mass-flow, pressure or inlet-temperature histories.** Only Table 2's G_ave, P_in and T_in are given, and G_ave is averaged over the reduced-gravity period only. Under the pre-registration BC rules this means a constant G from t = 0, P_in as stated, and T_in as tabulated. Table 1 M_coolant over the whole test (case 1: 1.127 kg over t_end = 21.0 s) implies a mean ṁ about 10 % higher than G_ave·A. This is a check only, not a BC.
2. **Low g covers only the film-boiling part of the bare tests.** The text says microgravity ended at 17.5 s, followed by 1.8 g (Fig. 7). It says the bare-tube rewetting order (TC3, then TC2, then TC1) is caused by the resulting stratification (p.3–4). The bare-tube knees are at 17.3–18.8 s, so they fall at or after the end of low g.
   - The Fig. 3a g trace was digitized for 0–16.9 s and 19.97–21.4 s. In between it is hidden by labels and arrows.
   - Over 0–16.9 s it reads −0.04 to +0.08 g (the text says ±0.01 g). It rises from 0.30 g at 19.97 s to 1.02 g at 21.4 s.
   - **Author decision:** what gravity history to impose (low g throughout, or a step or ramp after about 17.5 s), and whether the 10 K t_cd is meaningful as a low-g quantity for these three tests.
3. **Pressure.** P_in is the supply-tank setting (p.2: "Supply tank pressure, Pin = 100 psig"), while the Table 2 footnote says the conditions are at the upstream TC station.
   - The end-plateau wall temperatures (Case 1 97.7–100.3 K, Case 2 97.9 K, Case 3 93.6 K) sit between 2.5 K below and 0.4 K above Tsat(P_in). This is consistent with a line pressure at or a little below the tank setting.
   - No outlet pressure is given.
4. **Conflicting Case 1 curves.** Fig. 5a and Fig. 5d label a TC1 curve "No coating / 0L, 100 psig" (the two copies agree to 0.17 K).
   - It starts at about 262 K, against 295 K for Fig. 3a TC1, and its knee is at 17.3 s, against 18.6–19.0 s.
   - The best time shift against Fig. 3a TC1 (1.45 s) still leaves 3.9 K rms.
   - It also does not match Case 3's Fig. 2e curve (5.9 K rms).
   - Its source run cannot be identified from the paper. Fig. 3a is the primary Case 1 history because it agrees with Fig. 2a (0.33 K) and Fig. 3b (0.6 K at a 0.40 s shift).
   - **Author decision:** whether to use Fig. 3a only (recommended), or to flag Fig. 5a/5d as a possible repeat run.
5. **Time origin.** Fig. 3a and Fig. 2a share a clock, and Fig. 3b runs 0.40 s later. The figure t = 0 is not defined in the text; the curves start falling immediately, so it is probably valve opening.
   - Table 2 t_end (21.0, 21.5, 21.55 s) roughly matches the plotted end of Case 1 (21.4 s) and Case 2 (22.7 s). It does not match Case 3, whose TC1 curve runs past the 25 s axis limit.
6. **Single-station data for Cases 2 and 3.** Only TC1 (top, upstream) is published as outer-wall data. In Figs 5a, 5b and 5d the bare curve is hidden under the coated curves for the first 1–3 s; the `_filled_K` columns cover this.
7. **1-g counterpart.** Its BCs exist only in ref. 28 (Chung, Darr, Dong, Wang, Hartwig, Int. J. Therm. Sci. 147, 106117, 2020; the PMC text is in `lit/raw/chung2020_ijts_pmc.html`). It fails inclusion criterion (c). Its G column (2,362 kg/m²s at Re 63,178) is inconsistent with its own Re by a factor of about 5. After their knees, its TC1/TC2 final plateaus are hidden under the µ-g curves.
8. **Fig. 5d vs 5e (coated, database only).** "1L, 60 psig" and "4L, 60 psig" appear in both panels with different curves (17–22 K mean difference, different initial T). Both are kept and labelled by panel.
9. **Not digitized:** Fig. 4a–c (coated 1L/3L/4L at 100 psig, TC1–3, plus TC5/TC6 for 3L; TC4 malfunctioned). It is a separate coated-only figure, outside the protocol, and could be added to the database the same way.
10. **Coating data (database only).** FEP Teflon 959G-203, k = 0.195 W/m K. Thickness is 15.33 ± 0.6 µm (1L; the npj text prints "1533", corrected from ref. 28 Table 1), 45.28 ± 0.7 µm (3L) and 64.8 ± 0.7 µm (4L).
11. **Ends outside the vacuum.** The 2.54 cm protruding ends are not vacuum-insulated, and the paper gives no insulation for them.
