"""Raster digitizer for Hartwig et al. 2022, npj Microgravity 8:33, Fig 1c: test F2 (bare tube, continuous flow, 0.05 g),
outer-wall temperature of all 15 thermocouples.  DATABASE ONLY (station-wise F2 data are outside the blind protocol,
notes/preregistration_blind2.md).  Adds files to data/hartwig2022_F2/ without touching the existing ones.

Source raster: lit/raw/hartwig2022_figs/p4_img0.png = PyMuPDF decode of the JPEG stream embedded in the article PDF
(lit/raw/hartwig2022_npj.pdf, page 4).  The figure is not vector.

Method
  * calibration: frame tick marks detected on the frame (as in digitize_hartwig2022_pulse.py), LSQ line; residuals reported.
  * series separation: reference colour of each TC = median RGB of its legend line (core pixel row, sampled in the
    script).  Every non-white plot pixel is assigned to the nearest reference in CIELAB (D65) if dE76 < DE_MAX.  The
    margin (second-nearest minus nearest dE) is kept as a confusion measure; anti-aliased edges of dark curves look like
    the grey TC10, so TC5/TC10/TC15 (black / grey / brown-grey) are intrinsically confusable (see README_fig1c.md).
  * per TC: class mask -> 3x3 closing + hole filling (hollow markers become solid blobs centred on the curve) ->
    per image column the runs; continuity tracking from t = 0 (all curves start at ~288 K): the run whose midpoint
    is nearest the linear extrapolation of the last accepted points is taken if within a tolerance that widens with
    the gap length; value = run midpoint, min/max = run extent.
  * contested: a tracked column is 'contested' if pixels of another TC class lie within +/-2 px of the run in that
    column (overlapping curves; the value is then that of a shared stroke, i.e. both TCs read the same within ~1 K,
    but which one is on top is not decidable).
  * quench metrics per TC from the column data: first crossing of 150, 125, 110 K and the time of the steepest
    descent (max -dT/dt on a 5-column running mean).

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_hartwig2022_fig1c.py check | write
"""
import sys
import numpy as np, pandas as pd
from PIL import Image
from scipy import ndimage

SRC = 'lit/raw/hartwig2022_figs/p4_img0.png'
OUT = 'data/hartwig2022_F2/'
F2CSV = 'data/hartwig2022_F2/F2_bare_continuous_0p05g.csv'
FR = (516, 1116, 545, 965)
YT = {648: 250, 750: 200, 853.5: 150, 956: 100}
XT = {665.5: 5, 815.5: 10, 965: 15}
LEGEND = (986, 1106, 576, 934)            # legend box (masked)
LEG_ROWS = {1: 597, 2: 619, 3: 642, 4: 664, 5: 686, 6: 709, 7: 731, 8: 753, 9: 776, 10: 798, 11: 822, 12: 844, 13: 866, 14: 888, 15: 911}
LEG_X = (1000, 1012)
MAXGAP = 90                               # max column gap bridged by the tracker (3 s)
MAXSLOPE = 12.0                           # px per column (~180 K/s)                      # legend line samples (left of the marker)
DE_MAX = 12.0
ALPHAS = (1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3)
ALPHA_MIN = 0.6
# Fig 5d/e: 3 TCs per station, bottom 1-5, side 6-10, top 11-15; stations 4, 6, 8, 16, 24 in from flange A
STATION_Z = {1: 0.1016, 2: 0.1524, 3: 0.2032, 4: 0.4064, 5: 0.6096}
POS = {0: 'bottom', 1: 'side', 2: 'top'}


def tc_station(tc):
    return (tc - 1) % 5 + 1, POS[(tc - 1) // 5]


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def group(v):
    g = []
    for p in v:
        if g and p - g[-1][-1] <= 2:
            g[-1].append(p)
        else:
            g.append([p])
    return [float(np.mean(q)) for q in g]


def fit(d):
    px, v = np.array(list(d.keys()), float), np.array(list(d.values()), float)
    p = np.polyfit(px, v, 1)
    return p, np.abs(v - np.polyval(p, px)).max()


def runs(col):
    ys = np.where(col)[0]
    if len(ys) == 0:
        return []
    br = np.where(np.diff(ys) > 1)[0]
    st = np.r_[ys[0], ys[br + 1]]; en = np.r_[ys[br], ys[-1]]
    return list(zip(st, en))


def classify(a):
    """nearest 'blend family' in CIELAB: each reference colour mixed with white at ALPHAS (anti-aliased line edges are such
    blends).  A pixel is kept for TC j if its best match is family j, dE < DE_MAX and alpha >= ALPHA_MIN (line core,
    not a pale edge).  Returns per-pixel class (0 = none), margin to the second-best family, and the unsorted distances."""
    X0, X1, Y0, Y1 = FR
    ref = {tc: np.median(a[y, LEG_X[0]:LEG_X[1]], 0) for tc, y in LEG_ROWS.items()}
    R = np.array([lab(ref[tc]) for tc in range(1, 16)])
    fam = np.array([[lab(al * ref[tc] + (1 - al) * 255.0) for al in ALPHAS] for tc in range(1, 16)])  # 15 x nA x 3
    sub = a[Y0 + 2:Y1 - 1, X0 + 2:X1 - 1]
    L = lab(sub)
    dd = np.linalg.norm(L[:, :, None, None, :] - fam[None, None], axis=-1)       # H x W x 15 x nA
    d = dd.min(-1); ia = dd.argmin(-1)
    k = d.argmin(-1) + 1
    s = np.sort(d, -1)
    alpha = np.take_along_axis(np.array(ALPHAS)[ia], (k - 1)[..., None], -1)[..., 0]
    cls = np.where((sub.min(-1) < 235) & (s[..., 0] < DE_MAX) & (alpha >= ALPHA_MIN), k, 0)
    # grey/brown-grey (TC10, TC15) pixels touching a black core pixel are anti-aliased edges of the black TC5 curve
    core5 = ndimage.binary_dilation(L[..., 0] < 22, np.ones((3, 3)))
    cls[np.isin(cls, (10, 15)) & core5] = 0
    dark = a.sum(2) < 300
    for y in range(Y0 + 3, Y1 - 2):          # frame tick marks (left/right edges) are not curve pixels
        for xa, xb in ((X0 + 2, X0 + 7), (X1 - 6, X1 - 1)):
            if dark[y, xa:xb].all():
                cls[max(y - 2 - (Y0 + 2), 0):y + 3 - (Y0 + 2), xa - (X0 + 2):xb - (X0 + 2) + 2] = 0
    for x in range(X0 + 3, X1 - 2):          # bottom/top tick marks
        for ya, yb in ((Y1 - 6, Y1 - 1), (Y0 + 2, Y0 + 7)):
            if dark[ya:yb, x].all():
                cls[ya - (Y0 + 2) - 1:yb - (Y0 + 2) + 1, max(x - 2 - (X0 + 2), 0):x + 3 - (X0 + 2)] = 0
    lx0, lx1, ly0, ly1 = LEGEND
    cls[ly0 - (Y0 + 2):ly1 - (Y0 + 2), lx0 - (X0 + 2):lx1 - (X0 + 2)] = 0
    margin = s[..., 1] - s[..., 0]
    return ref, R, cls, margin, k, d


def track(m):
    """dynamic programming over the column runs of mask m: longest chain of runs (one per column at most) that is
    physically plausible: T non-increasing within 3 px (small plateau bumps allowed), rise of the row bounded by
    MAXSLOPE px/column plus 6 px, column gaps <= MAXGAP.  Score = number of columns used minus a small gap penalty."""
    C = []
    for x in range(m.shape[1]):
        for (s_, e_) in runs(m[:, x]):
            C.append((x, (s_ + e_) / 2, s_, e_))
    if not C:
        return np.zeros((0, 4))
    C = np.array(C, float)
    n = len(C); score = np.ones(n); prev = -np.ones(n, int)
    for i in range(n):
        x, y = C[i, 0], C[i, 1]
        j = np.where((C[:, 0] < x) & (C[:, 0] >= x - MAXGAP))[0]
        if len(j) == 0:
            continue
        dx = x - C[j, 0]; dy = y - C[j, 1]
        ok = (dy >= -3) & (dy <= MAXSLOPE * dx + 6)
        if not ok.any():
            continue
        cand = score[j] - 0.05 * (dx - 1)
        cand[~ok] = -np.inf
        b = int(np.argmax(cand))
        if cand[b] + 1 > score[i]:
            score[i] = cand[b] + 1; prev[i] = j[b]
    i = int(np.argmax(score)); path = []
    while i >= 0:
        path.append(i); i = prev[i]
    return C[path[::-1]]


def run():
    a = np.asarray(Image.open(SRC).convert('RGB')).astype(int)
    X0, X1, Y0, Y1 = FR
    py, ey = fit(YT); px, ex = fit(XT)
    dark = a.sum(2) < 300
    Lt = group([y for y in range(Y0 + 3, Y1 - 2) if dark[y, X0 + 2:X0 + 7].all()])
    Bt = group([x for x in range(X0 + 3, X1 - 2) if dark[Y1 - 6:Y1 - 1, x].all()])
    Tt = group([x for x in range(X0 + 3, X1 - 2) if dark[Y0 + 2:Y0 + 7, x].all()])
    devy = max(min(abs(np.array(Lt) - k)) for k in YT); devx = max(min(abs(np.array(Bt + Tt) - k)) for k in XT)
    ref, Rlab, cls, margin, k, s_all = classify(a)
    off = np.array([X0 + 2, Y0 + 2])
    out, tracks = {}, {}
    for tc in range(1, 16):
        m = cls == tc
        m = ndimage.binary_fill_holes(ndimage.binary_closing(m, np.ones((3, 3))))
        p = track(m)
        tracks[tc] = p
        cont = []
        for (x, ym, y0, y1) in p:
            xi = int(x); lo, hi = int(max(y0 - 2, 0)), int(min(y1 + 3, cls.shape[0]))
            others = sorted(set(np.unique(cls[lo:hi, xi])) - {0, tc})
            cont.append(';'.join(f'TC{o}' for o in others))
        t = np.polyval(px, p[:, 0] + off[0]); v = np.polyval(py, p[:, 1] + off[1])
        out[tc] = pd.DataFrame({'x_px': (p[:, 0] + off[0]).astype(int), 't_s': t, 'T_K': v,
                                'T_min_in_run_K': np.polyval(py, p[:, 3] + off[1]), 'T_max_in_run_K': np.polyval(py, p[:, 2] + off[1]),
                                'contested_by': cont})
    # confusion: reference colour distances, and pixel-level margins
    dref = np.linalg.norm(Rlab[:, None] - Rlab[None], axis=-1)
    L = [f'CALIBRATION: y resid {ey:.3g} K, x resid {ex:.3g} s; listed tick px vs detected: y {devy:.1f}, x {devx:.1f} px; '
         f'frame top {np.polyval(py, Y0):.2f} K (axis 300), left {np.polyval(px, X0):+.3f} s, right {np.polyval(px, X1):.3f} s (axis 20); '
         f'resolution {abs(py[0]):.3f} K/px, {abs(px[0]):.4f} s/px']
    L.append('REFERENCE COLOURS (legend line median RGB) and nearest other reference (dE76 in CIELAB):')
    for i, tc in enumerate(range(1, 16)):
        dd = dref[i].copy(); dd[i] = np.inf; j = int(dd.argmin())
        L.append(f'  TC{tc:<2d} RGB {tuple(int(x) for x in ref[tc])}  nearest TC{j + 1} dE {dd[j]:.1f}')
    L.append(f'PIXELS per class (dE < {DE_MAX}) and fraction with margin < 5 dE (ambiguous assignment):')
    for tc in range(1, 16):
        mm = cls == tc
        second = np.argsort(s_all[mm], -1)[:, 1] + 1 if mm.any() else np.array([0])
        L.append(f'  TC{tc:<2d} {mm.sum():5d} px, ambiguous (margin<5) {np.mean(margin[mm] < 5):.2f}, '
                 f'second-nearest reference most often TC{np.bincount(second).argmax()}')
    return a, py, px, out, tracks, L


UNPUBLISHED = (5, 10, 15)    # station-5 TCs: colours not separable -> only their station mean is published (author decision 2026-12-17)
CONFUSABLE = {2: 'TC12', 12: 'TC2'}


def tsat_ref():
    """T_sat(t) of LN2 (CoolProp 'Nitrogen') at the measured F2 exit pressure, data/hartwig2022_F2/F2_bare_continuous_0p05g.csv
    P_exit_kPa (Fig 2b digitization, 0.1-19.8 s; held at the end values outside that span)."""
    import CoolProp.CoolProp as CP
    f2 = pd.read_csv(F2CSV, comment='#')
    return f2.t_s.values, np.array([CP.PropsSI('T', 'P', p * 1e3, 'Q', 0, 'Nitrogen') for p in f2.P_exit_kPa.values])


def tcd(t, T, TS):
    """database/paper chilldown time (chilldown-db-package/scoring/score.py): first time T < T_sat + 10 K, linear interpolation."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    ok = np.isfinite(T); t, T = t[ok], T[ok]
    dd = T - (np.interp(t, TS[0], TS[1]) + 10.0)
    i = np.where(dd < 0)[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return float(t[0]) if i == 0 else float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def cross(t, v, lev):
    ok = np.isfinite(v); t, v = np.asarray(t)[ok], np.asarray(v)[ok]
    i = np.where((v[:-1] > lev) & (v[1:] <= lev))[0]
    return float(t[i[0]] + (lev - v[i[0]]) * (t[i[0] + 1] - t[i[0]]) / (v[i[0] + 1] - v[i[0]])) if len(i) else np.nan


def summarize(out, L):
    tg = np.round(np.arange(0.0, 20.0001, 0.1), 2)
    TS = tsat_ref()
    G = pd.DataFrame({'t_s': tg})
    M = []
    for tc in range(1, 16):
        df = out[tc]
        t = df.t_s.values
        v = np.where((tg >= t.min()) & (tg <= t.max()), np.interp(tg, t, df.T_K.values), np.nan)
        near = np.array([np.abs(t - x).min() for x in tg]); idx = np.array([np.abs(t - x).argmin() for x in tg])
        flag = np.where(near > 3 * 0.0333, 2, np.where(df.contested_by.values[idx] != '', 1, 0))
        G[f'TC{tc}_K'] = v; G[f'TC{tc}_flag'] = np.where(np.isfinite(v), flag, -1)
        st, pos = tc_station(tc)
        M.append(dict(series=f'TC{tc}', station=st, z_from_flange_A_m=STATION_Z[st], position=pos,
                      t_cd_Tsat_plus10K_s=round(tcd(t, df.T_K.values, TS), 3), secondary_t_cross_125K_s=round(cross(t, df.T_K.values, 125), 3),
                      t_first_s=round(t.min(), 3), t_last_s=round(t.max(), 3), T_first_K=round(df.T_K.values[0], 2), n_columns=len(df),
                      frac_columns_contested=round(np.mean(df.contested_by.values != ''), 3),
                      frac_grid_interpolated=round(np.mean(flag[np.isfinite(v)] == 2), 3), colour_confusable_with=CONFUSABLE.get(tc, '')))
    for st in range(1, 6):
        cols = [f'TC{st}_K', f'TC{st + 5}_K', f'TC{st + 10}_K']
        G[f'station{st}_mean_K'] = G[cols].mean(axis=1, skipna=False)
        G[f'station{st}_mean_flag'] = np.where(G[f'station{st}_mean_K'].notna(),
                                               G[[c.replace('_K', '_flag') for c in cols]].max(axis=1), -1)
        sm = G[['t_s', f'station{st}_mean_K']].dropna()
        M.append(dict(series=f'station{st}_mean', station=st, z_from_flange_A_m=STATION_Z[st], position='mean of bottom/side/top',
                      t_cd_Tsat_plus10K_s=round(tcd(sm.t_s.values, sm.iloc[:, 1].values, TS), 3),
                      secondary_t_cross_125K_s=round(cross(sm.t_s.values, sm.iloc[:, 1].values, 125), 3),
                      t_first_s=sm.t_s.min(), t_last_s=sm.t_s.max(), T_first_K=round(sm.iloc[0, 1], 2), n_columns=np.nan,
                      frac_columns_contested=np.nan, frac_grid_interpolated=np.nan, colour_confusable_with=''))
    M = pd.DataFrame(M)
    f2 = pd.read_csv(F2CSV, comment='#')
    L.append('T_SAT REFERENCE: LN2 (CoolProp Nitrogen) at the measured F2 exit pressure P_exit_kPa(t) of F2_bare_continuous_0p05g.csv (Fig 2b), '
             f'held at end values outside 0.1-19.8 s; T_sat at 13.4 s = {np.interp(13.4, *TS):.2f} K')
    L.append(f"  existing F2 exit average (Fig 2a) t_cd by the same rule: {tcd(f2.t_s.values, f2.Twall_exit_avg_K.values, TS):.3f} s; Table 1 chilldown time 14.6 s (dT/dt rule)")
    L.append('CROSS-CHECK station 5 (TC5/TC10/TC15) mean vs data/hartwig2022_F2/F2_bare_continuous_0p05g.csv:')
    for col in ('Twall_exit_avg_K', 'Twall_exit_avg_fig1a_K'):
        mrg = G.merge(f2[['t_s', col]], on='t_s', how='inner').dropna(subset=['station5_mean_K', col])
        d = mrg.station5_mean_K - mrg[col]
        kn = (mrg.t_s >= 13) & (mrg.t_s < 14)
        L.append(f'  vs {col}: outside 13-14 s knee rms {np.sqrt((d[~kn] ** 2).mean()):.2f} K, max {d[~kn].abs().max():.2f} K, mean {d[~kn].mean():+.2f} K; '
                 f'knee rms {np.sqrt((d[kn] ** 2).mean()):.2f} K (n={len(d)})')
        for tc in (5, 10, 15):
            dd = (mrg[f'TC{tc}_K'] - mrg[col])
            L.append(f'     TC{tc} alone (not published) vs {col}: rms (outside knee) {np.sqrt((dd[~kn] ** 2).mean()):.2f} K')
    L.append('TRACKED-VALUE SPOT CHECKS at t = 5 s (compare markers read by eye in Fig 1c: TC1 circle ~166 K, TC6 triangle ~173 K, TC7 dot ~182 K, '
             'TC2 square ~186 K, TC8 square ~197 K, station 5 ~207 K):')
    L.append('  ' + ', '.join(f"TC{tc} {G.loc[G.t_s == 5.0, f'TC{tc}_K'].values[0]:.1f}" for tc in range(1, 16)))
    L.append('CHILLDOWN METRICS (t_cd = first T < T_sat + 10 K; secondary: 125 K crossing); TC5/TC10/TC15 rows are internal, not published:')
    L.append(M.to_string(index=False))
    return G, M


HDR = """# SOURCE: Hartwig, J., Chung, J.N., Dong, J., Han, B., Wang, H., Darr, S., Taliaferro, M., Jain, S., Doherty, M., npj Microgravity 8, 33 (2022),
#   doi:10.1038/s41526-022-00220-9 (CC BY 4.0). Fig 1c 'Chilldown curve of all TCs' (page 4; raster lit/raw/hartwig2022_figs/p4_img0.png).
# DATABASE ONLY: station-wise F2 data are outside the blind protocol (notes/preregistration_blind2.md). Test F2 = Flight_Day1_2: bare SS304 tube,
#   continuous flow, 0.05 g, horizontal, inlet pressure 550 kPa (time-avg), Re 67324, chilldown time 14.6 s (Table 1). See README_fig1c.md.
# SENSORS: T-type TCs soldered on the OUTER wall; 3 per station: bottom TC1-5, side TC6-10, top TC11-15; stations 1-5 at 4, 6, 8, 16, 24 in
#   (0.1016, 0.1524, 0.2032, 0.4064, 0.6096 m) from flange A (Fig 5d,e). TCn, TCn+5, TCn+10 share station n.
# DIGITIZATION: analysis/digitize_hartwig2022_fig1c.py; CIELAB nearest-legend-colour classification + continuity tracking (see README_fig1c.md).
"""


def write(a, py, px, out, tracks, L, G, M):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    raw = pd.concat([df.assign(tc=f'TC{tc}', station=tc_station(tc)[0], position=tc_station(tc)[1]) for tc, df in out.items() if tc not in UNPUBLISHED])
    Gp = G.drop(columns=[f'TC{tc}_{x}' for tc in UNPUBLISHED for x in ('K', 'flag')])
    Mp = M[~M.series.isin([f'TC{tc}' for tc in UNPUBLISHED])]
    raw = raw[['tc', 'station', 'position', 'x_px', 't_s', 'T_K', 'T_min_in_run_K', 'T_max_in_run_K', 'contested_by']]
    with open(OUT + 'F2_fig1c_15TC_raw_columns.csv', 'w') as fh:
        fh.write(HDR + f"# RAW: one row per tracked image column per TC ({abs(px[0]):.4f} s/px, {abs(py[0]):.3f} K/px). T_K = midpoint of the tracked run;\n"
                 "#   T_min/T_max = run extent (markers and vertical strokes widen it); contested_by = other TC colours within +/-2 px in that column.\n")
        fh.write("# TC5, TC10, TC15 (station 5) are NOT published individually (colours not separable; README_fig1c.md): see station5_mean_K in F2_fig1c_15TC.csv.\n")
        raw.round(3).to_csv(fh, index=False)
    with open(OUT + 'F2_fig1c_15TC.csv', 'w') as fh:
        fh.write(HDR + "# COLUMNS: t_s [s, figure time axis]; TCn_K [K] outer-wall T of TCn (linear interpolation of the tracked columns onto 0.1 s);\n"
                 "#   TCn_flag: 0 = own-colour pixels within 1 column and no other colour within +/-2 px; 1 = contested (overlapping curve of another TC);\n"
                 "#   2 = interpolated across a gap > 3 columns (0.1 s; curve hidden under others or dash/marker gap); -1 = outside tracked span (NaN);\n"
                 "#   stationN_mean_K = mean of the three TCs of station N (NaN unless all three present); stationN_mean_flag = max of the three TC flags.\n"
                 "#   Station 5 = paper's 'averaged exit wall temperature' (cross-check of F2_bare_continuous_0p05g.csv).\n"
                 "# NOT PUBLISHED INDIVIDUALLY: TC5, TC10, TC15 (black / grey / brown-grey, not separable by colour) -> only station5_mean_K.\n"
                 "# COLOUR-CONFUSABLE PAIR: TC2 (yellow) and TC12 (gold), reference dE76 = 14.2; published individually but flagged here and in\n"
                 "#   F2_fig1c_quench_metrics.csv (colour_confusable_with); where they meet their points are flag 1.\n"
                 "# CAUTION: the curves overlap at t < ~1 s (all ~288-250 K) and on the ~95-105 K plateau; there values are shared strokes (flag 1/2).\n")
        Gp.round(3).to_csv(fh, index=False)
    with open(OUT + 'F2_fig1c_quench_metrics.csv', 'w') as fh:
        fh.write(HDR + "# One row per published TC and per station mean. t_cd_Tsat_plus10K_s = database/paper chilldown time: first time T_wall < T_sat + 10 K\n"
                 "#   (chilldown-db-package/scoring/score.py rule, linear interpolation; TC rows on the tracked image columns, station means on the 0.1 s grid);\n"
                 "#   T_sat = LN2 saturation T (CoolProp 'Nitrogen') at the MEASURED F2 EXIT PRESSURE P_exit_kPa(t) from F2_bare_continuous_0p05g.csv (Fig 2b).\n"
                 "#   secondary_t_cross_125K_s = first crossing of 125 K (secondary metric only). frac_columns_contested = share of tracked columns with another\n"
                 "#   colour within +/-2 px; frac_grid_interpolated = share of 0.1 s grid points in gaps > 0.1 s; colour_confusable_with = TC2/TC12 pair.\n"
                 "#   TC5, TC10, TC15 rows omitted (only station5_mean published). Timing uncertainty ~ +/-0.1 s where uncontested.\n")
        Mp.to_csv(fh, index=False)
    with open(OUT + 'F2_fig1c_digitization_report.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    cmap = plt.get_cmap('tab20')
    fig, ax = plt.subplots(1, 2, figsize=(20, 8), dpi=90)
    ax[0].imshow(a[FR[2] - 10:FR[3] + 10, FR[0] - 10:FR[1] + 10], extent=(FR[0] - 10, FR[1] + 10, FR[3] + 10, FR[2] - 10))
    for tc, df in out.items():
        yp = (df.T_K - py[1]) / py[0]
        c = df.contested_by != ''
        ax[0].plot(df.x_px[~c], yp[~c], '.', ms=1.5, color='k')
        ax[0].plot(df.x_px[c], yp[c], '.', ms=1.5, color='m')
    ax[0].set_title('Fig 1c tracked columns over source (black = uncontested, magenta = contested; TC5/10/15 used only for station-5 mean)', fontsize=10)
    for tc in [x for x in range(1, 16) if x not in UNPUBLISHED]:
        ax[1].plot(G.t_s, G[f'TC{tc}_K'], color=cmap(tc - 1), label=f'TC{tc} (st {tc_station(tc)[0]}, {tc_station(tc)[1]})')
    f2 = pd.read_csv(F2CSV, comment='#')
    ax[1].plot(G.t_s, G.station5_mean_K, 'k-', lw=2, label='station 5 mean (this digitization)')
    ax[1].plot(f2.t_s, f2.Twall_exit_avg_K, 'y--', lw=1.5, label='F2 exit avg (existing, Fig 2a)')
    ax[1].legend(fontsize=7, ncol=2); ax[1].set_xlabel('t [s]'); ax[1].set_ylabel('T [K]'); ax[1].set_xlim(0, 20)
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay_fig1c.png'); plt.close()
    fig, axs = plt.subplots(3, 5, figsize=(25, 13), dpi=60)
    for tc in range(1, 16):
        x = axs.flat[tc - 1]
        x.imshow(a[FR[2]:FR[3], FR[0]:FR[1]], extent=(FR[0], FR[1], FR[3], FR[2]))
        df = out[tc]; yp = (df.T_K - py[1]) / py[0]
        x.plot(df.x_px, yp, '-', color='k', lw=1.2)
        x.set_title(f'TC{tc}' + (' (not published; station-5 mean only)' if tc in UNPUBLISHED else ''), fontsize=12); x.axis('off')
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay_fig1c_perTC.png'); plt.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    a, py, px, out, tracks, L = run()
    G, M = summarize(out, L)
    print('\n'.join(L))
    if mode == 'write':
        write(a, py, px, out, tracks, L, G, M)
