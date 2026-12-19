# KAIST 7 m line, thesis Fig. 4-4 (average-condition cases) and Fig. 4-7: digitization notes

Source: Lingxue Jin, *Experimental and numerical investigation on heat transfer characteristics of cryogenic line
chill-down process*, PhD thesis, KAIST, 2019 (`lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf`).
This file covers only the `fig4-4_*` and `fig4-7_*` files in this folder. The vector figures 2-8 to 2-11 are
extracted separately and are not described here.
Regenerate everything here with `.venv/bin/python analysis/digitize_kaist_fig44.py write`. A run takes about 15 s and
needs no manual steps. The coarse guide polylines, the two exclusion windows and the Fig. 4-7 manual edits are
stored in the script. This README is also written by the script.

## Files

| file | content |
|---|---|
| `fig4-4_LN2_case13.csv` | panel (a), Tw_A and Tw_B (exp.) |
| `fig4-4_LN2_case4.csv` | panel (b), Tw_A and Tw_B (exp.) |
| `fig4-4_LAr_case4.csv` | panel (c), Tw_A and Tw_B (exp.) |
| `fig4-4_LAr_case10.csv` | panel (d), Tw_A and Tw_B (exp.) |
| `fig4-4_LOX_case12.csv` | panel (e), Tw_A, Tw_B and Tw_C2 (exp.) |
| `fig4-4_LOX_case5.csv` | panel (f), Tw_A, Tw_B and Tw_C2 (exp.) |
| `qc_fig4-4_<a..f>.png` | left: the raster with the digitized tracks drawn over it (orange dots = flag 1, yellow = flag 3); right: the gridded result (x = flag 2, + = flag 3) |
| `fig4-7_chilldown_times.csv`, `qc_fig4-7.png` | Fig. 4-7 exp./cal. chill-down times, for cross-checking only |

The CSV columns are `t_s` and `Tw_<station>_K`, with `flag_<station>` columns after them. Each station is empty
outside the time span it covers. The header of each file gives the source, case, table values, geometry, stations,
calibration, resolution, the low-confidence intervals and a quench-time summary.

## Panel to case mapping

The panel titles were read from the rendered rasters. Each panel was matched to the row of Table 2-3 (LN2), 2-4 (LAr)
or 2-5 (LOX) with the same average P_in **and** the same G. All six matches are exact and unique; no other row of
these tables has the same (P_in, G) pair. The Reynolds number in each title is a liquid Re (Re_l), not the vapour
Re_v listed in the tables, so Re was not used for matching. Table 2-5 has two rows with G = 24.5 (cases 12 and 13);
P_in = 557 kPa selects case 12 (case 13 has 522 kPa).

| panel | title (as printed) | fluid | case | table row: avg P_in [kPa], avg G [kg/m2s], Re_v | file |
|---|---|---|---|---|---|
| (a) | Re_l = 2794, P_in = 250 kPa, G = 32.3 kg/m2s | LN2 | 13 | Table 2-3: 250, 32.3, 53843 | `fig4-4_LN2_case13.csv` |
| (b) | Re_l = 5559, P_in = 373 kPa, G = 55.6 kg/m2s | LN2 | 4 | Table 2-3: 373, 55.6, 87189 | `fig4-4_LN2_case4.csv` |
| (c) | Re_l = 2415, P_in = 296 kPa, G = 44.4 kg/m2s | LAr | 4 | Table 2-4: 296, 44.4, 55086 | `fig4-4_LAr_case4.csv` |
| (d) | Re = 3309, P_in = 362 kPa, G = 56.9 kg/m2s | LAr | 10 | Table 2-4: 362, 56.9, 68527 | `fig4-4_LAr_case10.csv` |
| (e) | Re = 2071, P_in = 557 kPa, G = 24.5 kg/m2s | LOX | 12 | Table 2-5: 557, 24.5, 29105 | `fig4-4_LOX_case12.csv` |
| (f) | Re = 4010, P_in = 817 kPa, G = 41.6 kg/m2s | LOX | 5 | Table 2-5: 817, 41.6, 46704 | `fig4-4_LOX_case5.csv` |

The legends were checked in each panel: blue open triangles = Tw,A (exp.), red open circles = Tw,B (exp.), and (LOX only) dark-red open diamonds = Tw,C2 (exp.). The thick solid lines are (cal.). In panel (b) the legend draws the two (cal.) entries with markers, but the plot shows them as thick lines like the other panels. This is a legend error in the thesis, and the plotted curves were not affected.

## Method

1. **Source images.** Page 90 holds 8 image objects: three DCT/JPEG RGB rasters (xref 273, 275, 277), each with
   a JPX soft mask (272, 274, 276), plus the KAIST watermark PNG and its mask. Each JPEG holds two panels side by
   side: 273 = (a)|(b), 1079x434 px; 275 = (c)|(d), 1103x433 px; 277 = (e)|(f), 1128x429 px. They were extracted
   losslessly with PyMuPDF `extract_image`. Where the soft mask is transparent the RGB stream is black, so the RGB
   was composited onto white as rgb*alpha + 255*(1-alpha). The rasters are **low resolution**: each panel is about
   540x430 px with a plot area of about 410x300 px. They are also JPEG-compressed with 2x2 chroma subsampling, which
   blurs colour at the edges of the thin marker outlines.
2. **Calibration.** The frame lines were located as darkness-weighted centroids of the black axis lines. The inward
   ticks (major and minor) on the bottom and left axes were detected and matched to their nominal values. A linear
   least-squares fit maps pixel to value; the frame lines are assumed to be the axis limits (Origin default).
   Residuals are given in the table below.
3. **Model lines (cal.) used only as occlusion masks.** A "core" pixel is one that is fully opaque and saturated
   (blue/red: off-channels < 70 and saturation >= 170; LOX dark-red Tw,C (cal.): R < 175, G,B < 55). A pixel belongs
   to a model line if at least 45 % of its 5x5 neighbourhood are core pixels. These line masks are dilated by +-1 px
   vertically and +-2 px horizontally to form the occlusion mask. The legend block was also masked. Model-line values
   are **not** written out anywhere.
4. **Exp. pixels.** These are visibly non-white, non-neutral pixels outside the occlusion mask. Each is assigned to
   the blue or red family by the sign of the locally smoothed B-R. The masks are then closed (3x3) and holes are
   filled, so hollow markers become solid bands. In the LOX panels the red family holds both Tw,B (red circles) and
   Tw,C2 (dark-red diamonds). JPEG chroma does not separate these two reliably (tested: the estimated stroke colour
   overlaps), so they were separated by geometry (see step 5).
5. **Guided continuity tracking.** Each column is split into clusters of exp pixels. For each series a coarse
   guide polyline, read by eye from gridded and calibrated zooms (`GUIDES` in the script), decides which clusters can
   belong to that series. The gate is +-22 px for a family holding a single series and +-7 px for the LOX red
   family, widened by the local guide slope. Among the accepted clusters, the one nearest the previous tracked row is
   taken. The guide is only used to assign clusters to series: every value written out comes from the pixels.
   - Value = centre of the cluster (flag 0).
   - If the cluster touches the occlusion mask and is narrower than the local band width, value = visible edge +-
     half the local band width (flag 1).
   - If the B and C2 guides are less than 8 px apart, the two series share a cluster (flag 1).
   - A column whose cluster is taller than the band width + 14 px is part of a steep quench drop. It contributes
     two points, the entry and the exit (flag 1).
   - Isolated points that disagree with the left median, the right median and the straight line between those two
     medians by more than 5 px are discarded. These are picks of model-line fringe or of the other series.
6. **Gaps.** A gap is more than 2 columns without exp pixels.
   - **Flag 3:** if the model line of the same station can be followed through the whole gap, and both gap ends lie
     within 8 px of it, the gap is filled with the model-line centreline plus the exp-model offset, blended linearly
     between the two gap ends. The same is done backwards from the first visible point to the start of the guide
     (series start under the model line near t = 0). This is justified because the exp markers are 8-10 px tall.
     They can only disappear completely if their centre lies within about +-2 px of the 4-5 px model stroke plus the
     +-1-2 px occlusion margin.
   - **Flag 2:** all other gaps are filled by linear interpolation.
7. **Manual exclusion (two windows).** Panel (e), Tw_B, 15-54 s, and panel (f), Tw_B, 12-44 s: the Tw,B exp band
   runs beneath, or merges with, the Tw,C (cal.) line and the Tw,C2 band, and the tracker alternated between them.
   The points in these windows were dropped, and the windows are bridged linearly (flag 2).
8. **Output.** The per-column polyline (time-sorted) was linearly interpolated onto a uniform grid: dt = 1 s, or
   0.5 s for (b). That is about one image column. The flag of a grid point is the larger of the flags of the two
   bracketing polyline points, or 2 inside an unfilled gap.

## Calibration residuals and resolution

| panel | frame px (x0, x1, y_top, y_bottom) | ticks used x, y (found/expected) | max tick residual x, y [px] | s/px | K/px |
|---|---|---|---|---|---|
| (a) | 106.0, 514.0, 51.0, 351.0 | 7/15, 14/15 | 0.65, 0.67 | 0.981 | 0.800 |
| (b) | 81.0, 500.0, 57.0, 361.0 | 6/13, 12/15 | 0.33, 0.92 | 0.501 | 0.790 |
| (c) | 110.0, 532.0, 52.5, 362.0 | 7/15, 12/13 | 0.40, 0.49 | 0.949 | 0.678 |
| (d) | 91.0, 515.0, 54.0, 365.0 | 5/11, 12/13 | 0.46, 0.53 | 0.708 | 0.674 |
| (e) | 128.0, 539.0, 49.0, 346.0 | 4/9, 12/13 | 0.60, 0.56 | 1.217 | 0.707 |
| (f) | 102.0, 521.0, 47.0, 349.0 | 5/11, 11/13 | 0.36, 0.72 | 0.716 | 0.695 |

Some ticks were not detected because curves or markers hide them, or because they sit under the legend; the fit used the detected ticks plus the two frame lines. All tick residuals are below 1 px.

## Coverage, confidence and overlap with the model lines

Flags: 0 = band fully visible; 1 = partly hidden (by a model line, the legend or the other series, or inside a steep drop); 2 = linear interpolation; 3 = beneath the model line of the same station (model centreline + offset).

| panel | station | t span [s] | first / last T [K] | rows flag 0/1/2/3 | flag-2 intervals >= 2 s | flag-3 intervals [s] | sensitivity rms / max [K] (n) |
|---|---|---|---|---|---|---|---|
| (a) | A | 3.0-308.0 | 284.2 / 86.2 | 20/261/6/19 | 299-304 | 97-115 | 0.92 / 9.2 (137) |
| (a) | B | 3.0-326.0 | 290.4 / 84.2 | 32/226/28/38 | 3-19; 302-312 | 126-144; 276-278; 280-295 | 1.80 / 3.1 (192) |
| (b) | A | 1.5-185.5 | 284.8 / 92.4 | 162/177/3/27 | - | 75-78; 85-92 | 0.88 / 8.5 (325) |
| (b) | B | 1.5-199.5 | 295.3 / 90.3 | 291/17/13/76 | 107-113 | 2-12; 78-90; 138-148; 150-151 | 0.83 / 4.9 (286) |
| (c) | A | 3.0-329.0 | 278.1 / 102.8 | 143/170/6/8 | 308-313 | 165-172 | 0.43 / 3.3 (308) |
| (c) | B | 3.0-346.0 | 287.5 / 100.6 | 109/134/0/101 | - | 3-9; 17-26; 28-70; 153-177; 189-204 | 0.09 / 0.7 (216) |
| (d) | A | 3.0-262.0 | 278.1 / 102.4 | 180/58/22/0 | 131-138; 248-251; 253-256 | - | 0.71 / 3.6 (227) |
| (d) | B | 3.0-262.0 | 289.7 / 110.3 | 82/104/3/71 | 248-250 | 3-7; 10-18; 59-70; 117-120; 122-160 | 0.23 / 1.7 (159) |
| (e) | A | 5.0-454.0 | 283.5 / 109.3 | 116/197/105/32 | 172-183; 319-329; 364-435; 443-452 | 5-29; 290-296 | 0.81 / 4.1 (277) |
| (e) | C2 | 11.0-450.0 | 280.7 / 110.8 | 124/278/9/29 | 412-420 | 156-170; 226-239 | 0.27 / 2.0 (343) |
| (e) | B | 4.0-450.0 | 281.6 / 110.8 | 242/137/17/51 | 402-409; 412-420 | 4-10; 15-58 | 0.44 / 3.2 (364) |
| (f) | A | 2.0-298.0 | 285.2 / 111.1 | 84/181/24/8 | 2-16; 113-119 | 103-105; 211-215 | 0.67 / 7.9 (245) |
| (f) | C2 | 8.0-298.0 | 285.4 / 117.4 | 107/144/17/23 | 206-213; 262-268 | 83-105 | 0.72 / 2.6 (239) |
| (f) | B | 3.0-298.0 | 285.9 / 117.0 | 165/46/38/47 | 12-44; 255-257 | 3-7; 155-168; 176-191; 244-246; 262-268 | 0.44 / 2.8 (186) |

"Sensitivity" compares this run with a re-digitization that uses a wider occlusion margin (5x5 instead of 3x5),
on grid points where both runs have flag <= 1. It measures how much the partly-hidden-band reconstruction depends on
the masking choice. The maximum values come from columns in the quench drops, where the pick shifts by one marker.

**Where the exp curve overlaps the model line.** Flag 1 means the exp band touches a model line. It applies to most
of the film-boiling part of panel (a) and much of panels (c) to (f), so flag 1 is the normal state rather than a
warning. The intervals where the exp curve is completely hidden under the model line of the same station are the
flag-3 intervals in the table above.

**Other low-confidence intervals.**
- The flag-2 intervals listed in the table. The most important are the bottoms of quench drops that are hidden
  where the exp and model drops coincide: (a) Tw_B about 302-312 s and (f) Tw_C2 about 206-213 s. In these intervals
  the temperature value is unreliable (up to about 15-20 K off in the middle of a drop) but the timing is good to
  about +-3 s. (e) Tw_B 15-54 s and (f) Tw_B 12-44 s are the manual exclusion windows (straight lines; within about
  +-2 K of a visual reading).
- The post-quench plateaus of the LOX panels after about 230 s in (f) and about 340 s in (e). There A, C2 and B
  all lie within 110-121 K, cross each other and the model lines, and the series assignment is uncertain to about
  +-3 K.
- The first 5-20 s of every series, where all curves start at the same point under the model lines. Check
  "first value" in the table before using it as the initial wall temperature.
- (b) Tw_B for t < 12 s (flag 3) is about 2-3 K higher than a visual reading (about 292-293 K).

## Error estimate

- Calibration: tick residuals < 1 px, which is below 0.7 K and below 1 s.
- Flag 0: +-1 px (about +-0.7-0.8 K; +-0.5-1.2 s in time). This is the band centre of a 8-10 px marker band. JPEG
  chroma bleeding moves the band edges by up to 1 px.
- Flag 1: +-2 px (about +-1.5 K).
- Flag 3: +-3 px (about +-2 K).
- Flag 2: on smooth stretches about +-1-2 K, judged by comparing with the model-line and visual readings. Inside
  hidden quench drops the value is not bounded; only use the timing there.
- Quench (rewetting) timing: +-2-3 px, which is about +-1.5 s in (b) and +-2-4 s in the other panels.
- Systematic: per-column picks inside steep drops are biased by the marker size (+-4 px), because a marker lying on
  a vertical segment appears in several columns. Treat the shape of each drop at the 5 K / 3 s level.
- Tw,C2 vs Tw,B (LOX) cannot be told apart by colour in these JPEGs. Their assignment rests on the guides and on
  Tw,B being the warmer curve until the plateau.

## Quench timing and cross-check with Fig. 4-7

t_steep is the time of steepest descent, from 3-point smoothed dT/dt on the grid. t_end is the first time T <= plateau + 5 K, where plateau is the median of Tw_A over its last 30 s. The Fig. 4-7 entries are the two exp. chill-down times of the same fluid/line series nearest to Tw_B t_steep.

| panel | case | plateau [K] | Tw_A t_steep / t_end [s] | Tw_C2 t_steep / t_end [s] | Tw_B t_steep / t_end [s] | nearest Fig. 4-7 points, exp / cal [s] |
|---|---|---|---|---|---|---|
| (a) | LN2 13 | 87.0 | 165 / 170 | - | 295 / 310 | LN2_Vacuum: 292 / 283; 313 / 301 |
| (b) | LN2 4 | 92.4 | 101 / 107 | - | 189 / 192 | LN2_Vacuum: 191 / 188; 199 / 198 |
| (c) | LAr 4 | 99.9 | 149 / 165 | - | 314 / 336 | LAr_Vacuum: 308 / 281; 327 / 287 |
| (d) | LAr 10 | 103.8 | 124 / 139 | - | 251 / nan | LAr_Vacuum: 237 / 239; 274 / 257 |
| (e) | LOX 12 | 110.0 | 156 / 197 | 332 / 353 | 401 / 411 | LOX_Foam: 399 / 410; 413 / 408 |
| (f) | LOX 5 | 117.0 | 106 / 135 | 217 / 226 | 256 / 261 | LOX_Foam: 256 / 246; 252 / 261 |

In five of the six panels a Fig. 4-7 point of the matching series lies within 0-6 s of the Tw_B steepest-descent
time: (a) 292 vs 295 s, (b) 191 vs 189 s, (c) 308 vs 314 s, (e) 399 vs 401 s, (f) 256 vs 256 s. This fits the
reading that the "line chill-down time" in Fig. 4-7 is the time at Location B. For (d) (LAr case 10, 251 s) the
nearest LAr points are 14 s and 23 s away. That is consistent with the ~6 LAr markers hidden in the dense band, but
it is not a confirmation.
Panel (f) Tw_A: the digitized steepest descent (106 s) is about 3 s earlier than a visual reading of the exp drop
(109-110 s). At that point the exp drop runs alongside the model drop and is partly masked. The thesis defines it as the wall
reaching T_CHF (Eq. 13, a few kelvin above T_sat), so it falls between t_steep and t_end. Re-deriving T_CHF needs
fluid properties and was not done here. Fig. 4-7 does not label cases, so this is a plausibility check, not a
one-to-one match.

## Fig. 4-7 extraction

- Fig. 4-7 is a raster (xref 293, 974x740 px JPEG plus soft mask), composited onto white the same way. The frame
  (x 189.5-912.5 px, y 85.5-617.5 px) is taken as the axis limits 0-800 s on both axes, giving 1.107 s/px (x) and
  1.504 s/px (y). The major ticks fall on 100 s multiples within 0.5 px.
- Markers were found by greedy template matching on per-class colour masks, with the templates cut from the legend
  symbols. The black mask was opened 5x5 first to remove the y = x and +-10 % lines. Red triangles were found from
  the lower band that both triangle symbols share. They were then classed as filled (LN2_Vacuum) or open (LN2_Foam)
  by the red and white fractions in the apex region.
- After visual QC with 5x zooms: 5 markers were added by hand (one LOX circle, one LAr square, two open triangles,
  and the lowest Darr point); 7 triangles whose apex is hidden were reclassified from the fill of the visible body;
  one duplicate pick was deleted. All of these are listed in the `how` column.
- Counts:
  - LOX: 15, which is all 15 cases of Table 2-5.
  - LAr: 12 of the 18 cases in Table 2-4. The other 6 are probably hidden under other markers in the dense band at
    exp 200-350 s.
  - LN2: 10 vacuum + 7 foam. Table 2-3 lists 14 LN2 cases; the foam-line LN2 tests are not tabulated. The vacuum/foam
    split is uncertain for overlapping triangles.
  - Darr: 3, which matches the three tests of Fig. 4-6.
- Position uncertainty: +-1-2 s for isolated markers, +-3 s in the dense band.

## Caveats

- These are **average-condition** cases. The thesis gives only the average P_in, G and Re (Tables 2-3 to 2-5). It
  does not give the inlet temperature, the outlet pressure, or the G(t) and P(t) histories for these cases.
  Pre-registration §2 already defines how the boundary conditions are reconstructed for them.
- t = 0 is the plotted origin. The exp curves begin at t of about 1-5 s.
- Tw,C2 is the side thermocouple at 5 m. The thesis uses it as representative of Location C.
- The JPEG rasters limit the resolution to about 0.7-0.8 K/px and 0.5-1.2 s/px. If the same cases appear as vector
  graphics anywhere, for example in Jin et al. 2019 (IOP MSE 502 012065), that version should be preferred.
