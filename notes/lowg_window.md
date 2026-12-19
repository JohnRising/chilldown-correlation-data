# End of the low-gravity window in the parabolic-flight tests

Written 2026-12-18, before any scoring or refit run that uses it. Code: `ofchill/lowg_window.py` (windows, detector),
`ofchill/lowg_score.py` (scoring rule, opt-in). Only measured data and the sources' own statements set a window; no
model output is used.

## Why

After the low-g part of a parabola the aircraft pulls up to about 1.8 g. The horizontal tube flow stratifies and the
bottom wall rewets first. Quenches after the window end measure the pull-up, not low-g boiling.

- Chung et al. 2021 (UF-2017, `lit/raw/chung2021_npj.txt` lines 140-150): Case 1 stayed in film boiling "to 17.5 s when
  the microgravity period ended"; the 1.8 g then gives a stratified flow that "enables the rewetting of bottom surface
  (TC3) first". The window is "about 18 s in our flights" (line 459).
- Darr et al. 2016 (UF 2016, npj Microgravity 2:16033): "A majority of the tests, however, did not completely chill
  down in the 20–23 s window of reduced gravity"; "The first 5–10 s are within ±0.1 g, and the remainder of the
  reduced-gravity period is within ±0.02 g"; z-acceleration "very similar for each parabola"; and, in the paragraph on
  Fig. 2 (cases 1, 2, 4, 8, 10), "For cases 8 and 10, the test section reached the rewetting temperature before the
  reduced-gravity period ended". The supplement (`data/uf2016/`) has no acceleration column and does not state how its
  t = 0 sits in the parabola (the valve was operated by hand).
- **Author's decision:** data taken after the end of low gravity are excluded.

## Sources checked for every reduced-gravity test of the paper

| set | tests | what the source gives | affected |
|---|---|---|---|
| UF 2016 (fitting) | 1-10 | Fig. 1 a_z traces for cases 1 and 9 (downstream station, same clock as the supplement: Fig. 1a inner wall 248 K at 19.2 s, supplement `Ti_dn` 247.7 K; Fig. 1b TC5 quench 16.8 s, TC4/TC6 17.6 s, as in the supplement). Records run 14.3-30.7 s | yes |
| F2 (fitting), Hartwig et al. 2022 | F2 | 0.05 g by the rig accelerometers; no trace, no window time. Table 1 footnotes flag the tests "conducted over multi-parabolas" (F5, F6, F8-F10) and those where the "airplane accelerated to 1 g before end of chilldown" (F11, F12); F2 is in neither. Every station has quenched by 14.0 s (`F2_fig1c_quench_metrics.csv`; exit station t_cd 14.0 s) | no: the chilldown is inside the parabola by the source. The record after 14.0 s (to 19.8 s) is the liquid-cooled plateau; its window end is not known. F2 is scored as before (no window); the sensitivity of its RMS to a cut at 14.6 s is reported with the results |
| UF-2017 (blind set 2) | bare Cases 1-3 | Case 1: stated end 17.5 s; Fig. 3a a_z (digitized, `g_z_fig3a`): -0.04 to +0.08 g over 0-16.9 s, hidden 16.9-19.97 s, 0.30 g at 19.97 s rising to 1.02 g at 21.4 s. Cases 2, 3: same first flight, nothing stated | yes |
| UF 1 g upflow, KAIST, GRC, NBS | | 1 g | no |

Database-only material (Hartwig F3/F4/F28, coated UF-2017 curves) is outside the paper's scoring and is not treated
here. The a-priori film-boiling and coefficient analyses (supplement S3, S4; `analysis/apriori/`, `analysis/redesign/`)
also read the UF 2016 records; they are not part of this change and are flagged in the report.

## Acceleration traces digitized here (Darr 2016 Fig. 1)

Figure fetched from nature.com (`41526_2016_Article_BFnpjmgrav201633_Fig1_HTML.jpg`, 1050 x 1499 px). Calibration:
frame x = 119.5 / 933.5 px for t = 0 / 20 s; right axis 0 g at y = 499.5 (a) and 1238.5 (b), 1 g at y = 38 (a),
461.5 px per g. The trace is the dash-dot line; values read as the lowest dark low-chroma pixel above the zero line
(clean only where no dashed temperature curve crosses, t > 18.6 s in (a), t > 19.0 s in (b)):

| t [s] | 18.6-19.1 | 19.2 | 19.3 | 19.4-19.5 | 19.7 | 19.8 |
|---|---|---|---|---|---|---|
| case 1, a_z/g0 | 0.01 (line width) | 0.02 | 0.04 | 0.045-0.07 | 0.095 | 0.12 |
| case 9, a_z/g0 | 0.01 | 0.016 | 0.023 | 0.04 | 0.09 | 0.11 |

Window end, first time a_z leaves ±0.02 g (the source's own bound for the late window): **case 1 19.2 s, case 9
19.3 s**.

## Detector (no trace available): onset of top/bottom divergence

Thermocouple positions: UF 2016 from Darr 2016 Fig. 1 (TC1/TC4 side, TC2/TC5 bottom, TC3/TC6 top); UF-2017 from Chung
2021 (TC1/TC4 top, TC2/TC5 side, TC3/TC6 bottom). Per station:

1. Smooth each thermocouple (centred running mean 0.5 s); S = T_bottom - T_top, smoothed again over 1 s; r = -dS/dt.
2. Film-boiling segment: from 10 s (the late, ±0.02 g part of the window per Darr; the window is 20-23 s long, so its
   end cannot fall earlier) to 0.5 s before the first time any thermocouple of the station cools faster than 10 K/s
   below 170 K (quench; measured LN2 rewet temperatures on this tube are 125-137 K). Divergence during a quench is not
   used: quench fronts are not uniform around the tube even in low g (case 9: bottom 0.8 s before top, inside the
   window by Fig. 1b).
3. Onset = start of the first run with r >= 0.4 K/s lasting >= 1 s (or reaching the segment end), after which S falls
   by >= 2 K to the segment end without recovering by more than 0.5 K ("exceeds a threshold and keeps growing").
4. Test window end from the detector = earliest station onset.

Before the onset, S drifts by at most about 0.2-0.35 K/s (sensor offsets of 0-4 K that change slowly with
temperature). After it, S falls at 1-3 K/s at both stations together, bottom colder, until the station quenches
bottom-first or the record ends (cases 1, 3, 5, 6, 7).

Sensitivity of the onsets (UF 2016 detected tests 1, 3, 5, 6, 7: 18.64, 18.00, 16.82, 17.00, 16.40 s): rate threshold
0.6 K/s: +0.1 to +0.3 s; smoothing 0.5 s / 2 s: ±0.1 / -0.2 to -0.3 s; DELTA 1 or 3 K, minimum run 2 s, search from 5 s:
unchanged (DELTA 1 K also detects test 4 at 17.6 s). Looser settings (0.3 K/s, or 0.5 s runs) produce spurious onsets
at 10-12 s from the slow drifts.

### Validation

- **UF 2016 case 1** (Fig. 1a trace 19.2 s): detector 18.64 s (downstream) and 18.82 s (upstream), 0.4-0.6 s before
  a_z leaves ±0.02 g; the trace is at the line-width level (about 0.01 g) from 18.6 s. The detector is not late.
- **UF 2016 case 9** (Fig. 1b trace 19.3 s): no detection. Both stations quench at 16.8-17.6 s, inside the window by
  the trace; no film-boiling segment remains to diverge. Consistent.
- **UF-2017 Case 1** (stated 17.5 s; trace within -0.04..+0.08 g to 16.9 s): no detection. The downstream bottom-top
  offset is a steady -4.6 to -3.7 K from 14 s with no growth; the film-boiling segments end at the quenches (17.1 s
  downstream) at the stated window end. The detector finds no divergence before 17.5 s, as the source implies, but it
  cannot resolve a window end that coincides with the quench; the stated 17.5 s is used.
- **Darr's statements.** Of the Fig. 2 cases, only 8 and 10 rewet inside the window: with the windows below, cases 1,
  2 and 4 are still in film boiling at their window ends (no rewet), case 10 rewets at 8-12 s, and case 8's window is
  bounded below by its last rewet (by construction). "A majority of the tests did not completely chill down" in the
  window: with the windows below only tests 9 and 10 (and test 8 upstream) complete. Consistent.

Detected onsets imply that the supplement t = 0 sits 16.4-19.3 s before the end of the window, i.e. the tests did not
all start at the same point of the parabola (manual valve).

## Adopted windows (t_w, supplement / figure clock)

Rule, in order: (1) the source's stated time or acceleration trace; (2) else the detector; (3) else the earliest
adopted window end of the same campaign, raised to a lower bound the source states (Darr: cases 8 and 10 rewet before
the end of low g, bound = quench onset of the last station to quench, step 2 above).

| test | record end [s] | detector [s] | source [s] | **t_w [s]** | basis |
|---|---|---|---|---|---|
| UF 1 | 23.64 | 18.64 | 19.2 | **19.2** | Fig. 1a trace |
| UF 2 | 20.64 | none | | **16.4** | campaign minimum |
| UF 3 | 29.36 | 18.00 | | **18.0** | detector |
| UF 4 | 20.20 | none (17.6 at DELTA 1 K) | | **16.4** | campaign minimum |
| UF 5 | 24.82 | 16.82 | | **16.82** | detector |
| UF 6 | 30.73 | 17.00 | | **17.0** | detector |
| UF 7 | 28.20 | 16.40 | | **16.4** | detector |
| UF 8 | 23.07 | none | rewet before end | **19.33** | Darr bound: downstream quench onset |
| UF 9 | 21.80 | none | 19.3 | **19.3** | Fig. 1b trace |
| UF 10 | 14.27 | none | rewet before end | **16.4** | campaign minimum (after the record end) |
| UF-2017 Case 1 | 21.40 | none | 17.5 | **17.5** | stated |
| UF-2017 Cases 2, 3 | 22.65, 24.70 | (one TC, not applicable) | | **17.5** | campaign minimum (Case 1) |

`python -m ofchill.lowg_window` prints the table from the data.

## Data excluded (measured chilldown times; T_sat + 10 K, whole record)

| test | station | data t_cd [s] | t_w [s] | |
|---|---|---|---|---|
| UF 7 | up / dn | 21.82 / 24.19 | 16.4 | excluded (both; no whole-line t_cd) |
| UF 8 | up / dn | 18.94 / 20.81 | 19.33 | up kept, dn excluded (no whole-line t_cd) |
| UF 9 | up / dn | 16.78 / 17.77 | 19.3 | kept |
| UF 10 | up / dn | 8.41 / 12.98 | 16.4 | kept |
| UF-2017 1, 2, 3 | | at or after 17.5 s (bare knees 17.3-18.8 s) | 17.5 | to be listed from the scored files |

UF tests 1-6 have no measured chilldown time in the record. Wall temperatures after t_w are not scored in any UF or
UF-2017 test.

## Scoring rule (`ofchill/lowg_score.py`)

For a test with a window: the data are cut at t <= t_w before the paper's scorer (`ofchill/devscore.py`, unchanged)
runs. So the station RMS covers the low-g record only; a data t_cd after t_w does not exist in the cut record (not
scored, and the test has no whole-line t_cd); and the censored check is devscore's "false" outcome: the data say "no
chilldown before t_w", and a model that completes the station at or before the last data sample before t_w is
counted as a false completion. Tests without a window are scored exactly as before. The rule is opt-in
(`OFCHILL_LOWG_WINDOW=1` for `analysis/paper_c16.py`).
