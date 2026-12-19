"""Raster digitizer for Hartwig et al. 2022, npj Microgravity 8:33 (doi:10.1038/s41526-022-00220-9, CC BY 4.0):
pulse-flow tests F3, F4 (bare tube, Fig 3a,c,d,e) and F28 (4L-coated tube, pulse, Fig 4a,b). DATABASE ONLY (outside the
blind protocol, notes/preregistration_blind2.md "Database only").

Source rasters: the article PDF (lit/raw/hartwig2022_npj.pdf, Nature open-access PDF) embeds each figure as one JPEG (DCT)
stream; lit/raw/hartwig2022_figs/p6_img0.png (Fig 3, 1500x1544) and p6_img1.png (Fig 4, 1750x594) are PyMuPDF decodes of
those streams (identical to fitz.Pixmap of the embedded image; <=1 LSB from PIL's own JPEG decode). No figure is vector.

Method
  * calibration: frame tick marks (inner-side dark runs on the frame) detected automatically; their pixel positions
    are matched to the tick labels in PANELS; pixel->value = least-squares line; residuals reported; frame edges checked
    against the round axis limits.
  * series separation: three saturated primaries in every panel, blue (continuous F2), green (pulse 2 s 10 % = F3 in
    Fig 3; 4L pulse 3 s 10 % = F28 in Fig 4), red (pulse 3 s 10 % = F4).  RGB masks below; legends masked.  Only one
    series per colour per panel, so no curve tracking is needed: per image column the envelope (min/max row) of the
    colour's pixels is taken and the value is the envelope midpoint (steep pulse strokes are vertical runs inside a
    column).  The dashed/dash-dot pulse curves and occlusion by the other colours leave columns without pixels; these
    are linearly interpolated on the output grid and flagged.
  * blue F2 copies in Figs 3a, 3c, 3d, 4a are digitized too, only as a cross-check against data/hartwig2022_F2/ (Figs 1a,
    2a-c, same test, other rasters).
  * filled end-of-chilldown dots in Figs 3e and 4b: connected components of the colour mask, centroid.

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_hartwig2022_pulse.py check | write
"""
import sys
import numpy as np, pandas as pd
from PIL import Image
from scipy import ndimage

D = 'lit/raw/hartwig2022_figs/'
OUT = 'data/hartwig2022_pulse/'
F2CSV = 'data/hartwig2022_F2/F2_bare_continuous_0p05g.csv'

MASKS = {
    'blue':  lambda R, G, B: (B > 150) & (R < 100) & (G < 100),
    'green': lambda R, G, B: (G > 170) & (R < 150) & (B < 150) & (G - R > 70) & (G - B > 70),
    'red':   lambda R, G, B: (R > 170) & (G < 110) & (B < 110) & (R - G > 90),
}
# key: file, frame (X0,X1,Y0,Y1) [px, frame line positions], y ticks {px: value}, x ticks {px: value},
#      frame limits (t_left, t_right, v_top) expected from the axis labels, legend/annotation masks, series {colour: test}, quantity
PANELS = {
    'fig3a': dict(f='p6_img0.png', fr=(101, 702, 15, 436), yt={115: 250, 215: 200, 315.5: 150, 415.5: 100},
                  xt={251: 5, 401.5: 10, 551.5: 15}, lim=(0, 20, 300), masks=[(500, 685, 60, 152)],
                  series={'blue': 'F2', 'green': 'F3', 'red': 'F4'}, q='Twall_exit_avg_K'),
    'fig3c': dict(f='p6_img0.png', fr=(101, 701, 547, 968), yt={599: 800, 652: 700, 703.5: 600, 756: 500, 808: 400, 861: 300, 912: 200},
                  xt={251: 5, 401: 10, 551: 15}, lim=(0, 20, 900), masks=[(497, 680, 592, 684)],
                  series={'blue': 'F2', 'green': 'F3', 'red': 'F4'}, q='P_exit_kPa'),
    'fig3d': dict(f='p6_img0.png', fr=(886, 1486, 547, 967), yt={623: 1000, 699.5: 800, 775: 600, 851: 400, 927.5: 200},
                  xt={1036: 5, 1186: 10, 1336: 15}, lim=(0, 20, 1200), masks=[(1292, 1473, 590, 681)],
                  series={'blue': 'F2', 'green': 'F3', 'red': 'F4'}, q='G_kgm2s'),
    'fig3e': dict(f='p6_img0.png', fr=(503, 1104, 1055, 1475), yt={1138.5: 0.8, 1222.5: 0.6, 1306: 0.4, 1392: 0.2},
                  xt={653: 5, 803.5: 10, 953.5: 15}, lim=(0, 20, 1.0), masks=[(517, 698, 1070, 1158)],
                  series={'blue': 'F2', 'green': 'F3', 'red': 'F4'}, q='m_consumed_kg', dots=True),
    'fig4a': dict(f='p6_img1.png', fr=(117, 816, 17, 507), yt={130.5: 250, 245.5: 200, 360: 150, 473: 100},
                  xt={292: 5, 466.5: 10, 641: 15}, lim=(0, 20, 300), masks=[(470, 800, 72, 152)],
                  series={'blue': 'F2', 'green': 'F28'}, q='Twall_exit_avg_K'),
    'fig4b': dict(f='p6_img1.png', fr=(1029, 1734, 17, 513), yt={117: 0.8, 216: 0.6, 315.5: 0.4, 413: 0.2},
                  xt={1205: 5, 1381.5: 10, 1558: 15}, lim=(0, 20, 1.0), masks=[(1045, 1380, 40, 118)],
                  series={'blue': 'F2', 'green': 'F28'}, q='m_consumed_kg', dots=True),
}
TESTS = {  # Table 1 (verbatim, data/hartwig2022_F2/hartwig2022_flight_test_matrix_ln2_microgravity.csv) + Fig 3/4 captions
    'F3': dict(name='Flight_Day1_3', period=2, dc=10, on=0.2, off=1.8, coat='Bare', P=550, g=0.05, tcd=16, m=0.597, Re=53859, Gss=426.58, note='',
               panels=('fig3a', 'fig3c', 'fig3d', 'fig3e'), file='F3_bare_pulse_2s_10pct_0p05g.csv'),
    'F4': dict(name='Flight_Day1_4', period=3, dc=10, on=0.3, off=2.7, coat='Bare', P=550, g=0.05, tcd=16.7, m=0.614, Re=64092, Gss=507.63, note='',
               panels=('fig3a', 'fig3c', 'fig3d', 'fig3e'), file='F4_bare_pulse_3s_10pct_0p05g.csv'),
    'F28': dict(name='Flight_Day4_7', period=3, dc=10, on=0.3, off=2.7, coat='4L', P=550, g=0.05, tcd=7.25, m=0.274, Re=64048, Gss=500.43,
                note="Table 1 note d: 'Missing time-series mass flow rate data'.", panels=('fig4a', 'fig4b'), file='F28_4Lcoated_pulse_3s_10pct_0p05g.csv'),
}
GAP_PX = 3  # grid points farther than this many columns from a column with pixels are flagged as interpolated


def load(f):
    return np.asarray(Image.open(D + f).convert('RGB')).astype(int)


def group(v):
    g = []
    for p in v:
        if g and p - g[-1][-1] <= 2:
            g[-1].append(p)
        else:
            g.append([p])
    return [float(np.mean(q)) for q in g]


def detect_ticks(a, fr):
    X0, X1, Y0, Y1 = fr
    dark = a.sum(2) < 300
    L = group([y for y in range(Y0 + 3, Y1 - 2) if dark[y, X0 + 2:X0 + 7].all()])
    R = group([y for y in range(Y0 + 3, Y1 - 2) if dark[y, X1 - 6:X1 - 1].all()])
    B = group([x for x in range(X0 + 3, X1 - 2) if dark[Y1 - 6:Y1 - 1, x].all()])
    T = group([x for x in range(X0 + 3, X1 - 2) if dark[Y0 + 2:Y0 + 7, x].all()])
    return L, R, B, T


def fit(d):
    px, v = np.array(list(d.keys()), float), np.array(list(d.values()), float)
    p = np.polyfit(px, v, 1)
    return p, np.abs(v - np.polyval(p, px)).max()


def panel(key):
    P = PANELS[key]
    a = load(P['f'])
    X0, X1, Y0, Y1 = P['fr']
    py, ey = fit(P['yt']); px, ex = fit(P['xt'])
    L, R, B, T = detect_ticks(a, P['fr'])
    tick_dev_y = max(min(abs(np.array(L + R) - k)) for k in P['yt'])
    tick_dev_x = max(min(abs(np.array(B + T) - k)) for k in P['xt'])
    frame_chk = (np.polyval(px, X0) - P['lim'][0], np.polyval(px, X1) - P['lim'][1], np.polyval(py, Y0) - P['lim'][2])
    Rr, Gg, Bb = a[..., 0], a[..., 1], a[..., 2]
    res = dict(key=key, py=py, px=px, ey=ey, ex=ex, tick_dev=(tick_dev_y, tick_dev_x), frame_chk=frame_chk,
               dv=abs(py[0]), dt=abs(px[0]), series={}, dots={})
    for col, test in P['series'].items():
        m = MASKS[col](Rr, Gg, Bb)
        for (mx0, mx1, my0, my1) in P['masks']:
            m[my0:my1, mx0:mx1] = False
        inner = np.zeros_like(m); inner[Y0 + 2:Y1 - 1, X0 + 2:X1 - 1] = True
        m &= inner
        if P.get('dots'):
            lab, n = ndimage.label(ndimage.binary_opening(m, np.ones((5, 5))))
            for i in range(1, n + 1):
                yy, xx = np.where(lab == i)
                if len(yy) > 40:
                    res['dots'][test] = (float(np.polyval(px, xx.mean())), float(np.polyval(py, yy.mean())), len(yy))
                    m[yy.min() - 3:yy.max() + 4, xx.min() - 3:xx.max() + 4] = False
        rows = []
        for x in range(X0 + 2, X1 - 1):
            ys = np.where(m[:, x])[0]
            if len(ys) == 0:
                continue
            nr = 1 + int((np.diff(ys) > 3).sum())
            rows.append((x, (ys.min() + ys.max()) / 2, ys.min(), ys.max(), len(ys), nr,
                         int(ys.max() >= Y1 - 3), int(ys.min() <= Y0 + 3)))
        c = np.array(rows, float)
        s = pd.DataFrame({'x_px': c[:, 0].astype(int), 't_s': np.polyval(px, c[:, 0]), 'value': np.polyval(py, c[:, 1]),
                          'value_min_in_column': np.polyval(py, c[:, 3]), 'value_max_in_column': np.polyval(py, c[:, 2]),
                          'n_px': c[:, 4].astype(int), 'n_runs': c[:, 5].astype(int),
                          'at_bottom_axis_limit': c[:, 6].astype(int), 'at_top_axis_limit': c[:, 7].astype(int)})
        res['series'][test] = s
    return res


def grid(s, tg, env=False):
    t, v = s.t_s.values, s.value.values
    out = {'v': np.where((tg >= t.min()) & (tg <= t.max()), np.interp(tg, t, v), np.nan)}
    dtpx = np.median(np.diff(t))
    near = np.array([np.abs(t - x).min() for x in tg])
    out['interp'] = ((near > GAP_PX * dtpx) & np.isfinite(out['v'])).astype(int)
    if env:
        lo, hi, clip = [], [], []
        for x in tg:
            w = np.abs(t - x) <= 0.05 + 1e-9
            lo.append(s.value_min_in_column.values[w].min() if w.any() else np.nan)
            hi.append(s.value_max_in_column.values[w].max() if w.any() else np.nan)
            clip.append(int(w.any() and (s.at_bottom_axis_limit.values[w].any() or s.at_top_axis_limit.values[w].any())))
        out['lo'], out['hi'], out['clip'] = np.array(lo), np.array(hi), np.array(clip)
    return out


def tsat_N2(P_kPa):
    import CoolProp.CoolProp as CP
    return np.array([CP.PropsSI('T', 'P', float(p) * 1e3, 'Q', 0, 'Nitrogen') for p in np.atleast_1d(P_kPa)])


def tcd(t, T, Ts):
    """database/paper chilldown time (chilldown-db-package/scoring/score.py): first time T < Tsat + 10 K, linear interpolation."""
    ok = np.isfinite(T) & np.isfinite(Ts)
    t, T, Ts = np.asarray(t)[ok], np.asarray(T)[ok], np.asarray(Ts)[ok]
    dd = T - (Ts + 10.0)
    i = np.where(dd < 0)[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return float(t[0]) if i == 0 else float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def cross(t, T, lev):
    ok = np.isfinite(T); t, T = np.asarray(t)[ok], np.asarray(T)[ok]
    i = np.where((T[:-1] > lev) & (T[1:] <= lev))[0]
    return float(t[i[0]] + (lev - T[i[0]]) * (t[i[0] + 1] - t[i[0]]) / (T[i[0] + 1] - T[i[0]])) if len(i) else np.nan


def compare(t1, v1, t2, v2, mask=None):
    lo, hi = max(t1.min(), np.nanmin(t2)), min(t1.max(), np.nanmax(t2))
    tg = np.arange(np.ceil(lo * 10) / 10, hi, 0.1)
    d = np.interp(tg, t1, v1) - np.interp(tg, t2, v2)
    if mask is not None:
        d = d[mask(tg)]
    return np.sqrt(np.mean(d ** 2)), np.abs(d).max(), d.mean(), len(d)


def peaks(t, v, thr, mindist):
    """times of local maxima above thr separated by >= mindist s (pulse-cycle timing in P(t))."""
    order = np.argsort(-v); keep = []
    for i in order:
        if v[i] < thr:
            break
        if all(abs(t[i] - t[j]) >= mindist for j in keep):
            keep.append(i)
    return np.sort(t[keep])


def run():
    R = {k: panel(k) for k in PANELS}
    L = []
    L.append('CALIBRATION (tick-fit max residual; max deviation of the listed tick px from auto-detected ticks; frame-edge check vs round axis limits)')
    for k, r in R.items():
        L.append(f"  {k}: resid y {r['ey']:.3g} x {r['ex']:.3g} s; tick px dev y {r['tick_dev'][0]:.1f} x {r['tick_dev'][1]:.1f} px; "
                 f"frame t0 {r['frame_chk'][0]:+.3f} s, t20 {r['frame_chk'][1]:+.3f} s, top {r['frame_chk'][2]:+.3g}; "
                 f"res {r['dv']:.3g}/px, {r['dt']:.4f} s/px")
        for test, s in r['series'].items():
            L.append(f"     {test:4s} cols {len(s):4d}  t {s.t_s.min():6.2f}-{s.t_s.max():6.2f} s  "
                     f"multi-run cols {(s.n_runs > 1).sum():3d}  at-axis-limit cols {(s.at_bottom_axis_limit | s.at_top_axis_limit).sum():3d}")
        for test, d in r['dots'].items():
            L.append(f"     end-of-chilldown dot {test}: t = {d[0]:.2f} s, m = {d[1]:.3f} kg ({d[2]} px)")
    # cross-checks against the existing F2 digitization (same test, other rasters)
    f2 = pd.read_csv(F2CSV, comment='#')
    L.append('CROSS-CHECK: blue F2 copies vs data/hartwig2022_F2 (Figs 2a/2b/2c digitized independently)')
    knee = lambda tg: ~((tg >= 13) & (tg < 14))
    for k, col, m in [('fig3a', 'Twall_exit_avg_K', knee), ('fig4a', 'Twall_exit_avg_K', knee), ('fig3c', 'P_exit_kPa', None), ('fig3d', 'G_kgm2s', None)]:
        s = R[k]['series']['F2']
        rms, mx, bias, n = compare(s.t_s.values, s.value.values, f2.t_s.values, f2[col].values, m)
        L.append(f"  {k} F2 vs {col}{' (outside 13-14 s knee)' if m else ''}: rms {rms:.2f}, max {mx:.2f}, mean {bias:+.2f} (n={n})")
        if m is None:
            rms, mx, bias, n = compare(s.t_s.values, s.value.values, f2.t_s.values, f2[col].values, lambda tg: tg >= 1.5)
            L.append(f"  {k} F2 vs {col} (t >= 1.5 s, after start-up spikes): rms {rms:.2f}, max {mx:.2f}, mean {bias:+.2f} (n={n})")
        if m is not None:
            rms, mx, bias, n = compare(s.t_s.values, s.value.values, f2.t_s.values, f2[col].values, lambda tg: ~m(tg))
            L.append(f"  {k} F2 vs {col} (13-14 s knee): rms {rms:.2f}, max {mx:.2f}, mean {bias:+.2f} (n={n})")
    for k in ('fig3e', 'fig4b'):
        d = R[k]['dots'].get('F2')
        if d:
            L.append(f"  {k} F2 end dot t={d[0]:.2f} s m={d[1]:.3f} kg vs Table 1 tcd 14.6 s, 0.872 kg")
    s3, s4 = R['fig3e']['series']['F2'], R['fig4b']['series']['F2']
    rms, mx, bias, n = compare(s3.t_s.values, s3.value.values, s4.t_s.values, s4.value.values)
    L.append(f"  F2 consumed mass Fig 3e vs Fig 4b: rms {rms:.4f} kg, max {mx:.4f} kg")
    L.append('CROSS-CHECK vs Table 1 (end-of-chilldown dots; chilldown time & mass)')
    for test, T in TESTS.items():
        k = 'fig3e' if test != 'F28' else 'fig4b'
        d = R[k]['dots'].get(test)
        if d:
            L.append(f"  {test}: dot t={d[0]:.2f} s (Table 1 {T['tcd']} s), m={d[1]:.3f} kg (Table 1 {T['m']} kg)")
    L.append('PULSE TIMING observed in digitized exit pressure (local maxima > 380 kPa, >= 0.8*period apart); not stated in the paper')
    for test in ('F3', 'F4'):
        s = R['fig3c']['series'][test]
        pk = peaks(s.t_s.values, s.value_max_in_column.values, 380, 0.8 * TESTS[test]['period'])
        L.append(f"  {test} (period {TESTS[test]['period']} s): peaks at {np.round(pk, 2).tolist()}; mean spacing {np.diff(pk).mean():.2f} s")
    return R, L


HDR = """# SOURCE: Hartwig, J., Chung, J.N., Dong, J., Han, B., Wang, H., Darr, S., Taliaferro, M., Jain, S., Doherty, M. (author list per journal page),
#   'Nitrogen flow boiling and chilldown experiments in microgravity using pulse flow and low-thermally conductive coatings',
#   npj Microgravity 8, 33 (2022). DOI: 10.1038/s41526-022-00220-9 (CC BY 4.0). PDF: lit/raw/hartwig2022_npj.pdf
# DATA AVAILABILITY: only supplementary file is the Nature Reporting Summary (no data); no public numeric time series -> digitized from raster figures.
# DATABASE ONLY: pulse-flow / coated-tube test, outside the blind protocol (notes/preregistration_blind2.md, 'Database only').
# RIG: LN2, ZeroG parabolic flight, horizontal SS304 tube OD 12.70 mm, wall 0.51 mm (ID 11.68 mm), in vacuum chamber ~1 Pa; subcooled inlet (precooler),
#   inlet T not reported. Only the AVERAGED EXIT outer-wall T (mean of TC5/TC10/TC15 at 24 in = 0.610 m from flange A, Fig 5d) is plotted for this test.
#   Pulse flow: solenoid valve SV driven by a LabVIEW rectangular waveform; 'Period is the sum of valve on and off time ... duty cycle is the ratio of
#   the valve on time to the period' (Table 1 text). Valve phase relative to t = 0 NOT stated. 16 Hz DAQ. G from Alicat gas meters downstream of vaporizers.
"""
COMMON = """# DIGITIZATION: analysis/digitize_hartwig2022_pulse.py; embedded JPEG raster (PyMuPDF decode); tick-mark LSQ calibration; RGB colour mask of the
#   series (one series per colour per panel), per image column envelope midpoint; linear interpolation to the grid; columns without pixels (dash gaps,
#   occlusion by other curves) interpolated and flagged. See data/hartwig2022_pulse/README.md for errors and cross-checks.
"""


def write(R, L):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    # raw per-column files
    for k, r in R.items():
        P = PANELS[k]
        rows = []
        for test, s in r['series'].items():
            rows.append(s.assign(series=test, colour=[c for c, t in P['series'].items() if t == test][0]))
        df = pd.concat(rows)[['series', 'colour', 'x_px', 't_s', 'value', 'value_min_in_column', 'value_max_in_column', 'n_px', 'n_runs',
                              'at_bottom_axis_limit', 'at_top_axis_limit']]
        with open(f"{OUT}raw_{k}_{P['q']}_columns.csv", 'w') as fh:
            fh.write(HDR + COMMON + f"# PANEL: Fig {k[3:]} ({P['f']}), quantity {P['q']} (unit in name); one row per image column per series; "
                     f"{r['dt']:.4f} s/px, {r['dv']:.3g} per px; tick-fit max residual {r['ey']:.2g}.\n"
                     "# value = envelope midpoint of the colour's pixels in the column; min/max = envelope; n_runs > 1 = separated pixel groups in the column;\n"
                     "# at_*_axis_limit = curve touches the plot frame (value censored by the axis range). Series F2 = cross-check copy only.\n")
            df.round(4).to_csv(fh, index=False)
    # end-of-chilldown dots
    dots = [dict(panel=k, series=t, t_s=round(d[0], 3), m_consumed_kg=round(d[1], 4), n_px=d[2]) for k, r in R.items() for t, d in r['dots'].items()]
    with open(f'{OUT}end_of_chilldown_dots.csv', 'w') as fh:
        fh.write(HDR + COMMON + "# Filled 'End Of Chilldown' dots in Fig 3e / Fig 4b: centroid of the dot (connected component of the colour mask).\n"
                 "# Compare Table 1 chilldown time / total chilldown mass (README).\n")
        pd.DataFrame(dots).to_csv(fh, index=False)
    # per-test gridded files
    tg = np.round(np.arange(0.0, 20.0001, 0.1), 2)
    TCD = []
    for test, T in TESTS.items():
        out = pd.DataFrame({'t_s': tg})
        for k in T['panels']:
            q = PANELS[k]['q']
            g = grid(R[k]['series'][test], tg, env=True)
            out[q] = g['v']
            if q in ('P_exit_kPa', 'G_kgm2s'):
                out[q + '_bin_min'] = g['lo']
                out[q + '_bin_max'] = g['hi']
            out[q + '_at_axis_limit'] = g['clip']
            out[q + '_interp'] = g['interp']
        out = out.dropna(how='all', subset=[c for c in out.columns if c.endswith(('_K', '_kPa', '_kgm2s', '_kg'))])
        if 'P_exit_kPa' in out:
            okp = out.P_exit_kPa.notna()
            Pg = np.interp(out.t_s, out.t_s[okp], out.P_exit_kPa[okp])   # held constant beyond the plotted P span
            out['Tsat_ref_K'] = tsat_N2(Pg)
            pbasis = 'digitized exit pressure P_exit_kPa(t) (Fig 3c), pointwise, held at the end values outside its plotted span'
        else:
            out['Tsat_ref_K'] = tsat_N2(T['P'])[0]
            pbasis = f"Table 1 inlet pressure {T['P']} kPa (time-averaged; no exit pressure published for {test})"
        tc = tcd(out.t_s.values, out.Twall_exit_avg_K.values, out.Tsat_ref_K.values)
        k_m = 'fig3e' if test != 'F28' else 'fig4b'
        dot = R[k_m]['dots'].get(test, (np.nan, np.nan))
        TCD.append(dict(test=test, t_cd_Tsat_plus10K_s=round(tc, 3), Tsat_pressure_basis=pbasis,
                        Tsat_at_t_cd_K=round(float(np.interp(tc, out.t_s, out.Tsat_ref_K)), 2) if np.isfinite(tc) else np.nan,
                        secondary_t_cross_125K_s=round(cross(out.t_s.values, out.Twall_exit_avg_K.values, 125), 3),
                        table1_chilldown_time_s=T['tcd'], table1_chilldown_mass_kg=T['m'],
                        figure_end_dot_t_s=round(dot[0], 2), figure_end_dot_m_kg=round(dot[1], 3),
                        table1_definition="dT/dt of averaged exit outer-wall T reaching and remaining near 0 K/s (paper p. 2)",
                        note=T['note'] + (' Figure end dot disagrees with Table 1.' if test == 'F28' else '')))
        cols = "#   t_s [s, figure time axis; valve phase vs t=0 not stated]; Twall_exit_avg_K [K] averaged exit outer-wall T (TC5/10/15, 0.610 m)"
        if test != 'F28':
            cols += ";\n#   P_exit_kPa [kPa, Fig 3c 'Exit pressure', absolute as plotted]; G_kgm2s [kg/m2/s, Fig 3d, downstream gas meters: lagged/smoothed]"
            cols += ";\n#   *_bin_min/_bin_max = envelope of the plotted curve within +/-0.05 s (pulse spikes)"
        cols += f";\n#   Tsat_ref_K [K] LN2 saturation T (CoolProp 'Nitrogen') from {pbasis}"
        cols += ";\n#   m_consumed_kg [kg] total propellant consumed (Fig 3e/4b, authors' integral of G);\n#   *_at_axis_limit = 1 if the curve touches the plot frame within +/-0.05 s (value censored by the axis range); *_interp = 1 where the grid point is > 3 image columns from any curve pixel"
        tinfo = (f"# TEST: {test} = {T['name']} (Table 1): {T['coat']} tube{' (4 layers of low-k coating on inner wall: COATED)' if T['coat'] != 'Bare' else ''}, "
                 f"PULSE flow, period {T['period']} s, duty cycle {T['dc']} % (valve on {T['on']} s, off {T['off']} s; stated in Results text),\n"
                 f"#   {T['g']} g (ZeroG), inlet pressure (time-avg) {T['P']} kPa, chilldown time {T['tcd']} s, chilldown mass {T['m']} kg (Table 1), Re {T['Re']}, "
                 f"steady-state G {T['Gss']} kg/m2/s. {T['note']}\n"
                 + (f"#   DISCREPANCY: the Fig 4b 'End Of Chilldown' dot reads {dot[0]:.2f} s / {dot[1]:.3f} kg, vs Table 1 {T['tcd']} s / {T['m']} kg; both are reported,\n"
                    "#   neither is preferred (see README).\n" if test == 'F28' else '')
                 + f"#   DATABASE CHILLDOWN TIME t_cd (first T_wall < T_sat + 10 K; T_sat from {pbasis}): {tc:.2f} s; see chilldown_times.csv.\n")
        src = 'Fig 3a (T), 3c (P), 3d (G), 3e (mass)' if test != 'F28' else 'Fig 4a (T), 4b (mass); no P or G plotted'
        with open(OUT + T['file'], 'w') as fh:
            fh.write(HDR + tinfo + f"# PANELS: {src}.\n" + COMMON + "# COLUMNS:\n" + cols + "\n")
            out.round(4).to_csv(fh, index=False)
    TCD = pd.DataFrame(TCD)
    with open(OUT + 'chilldown_times.csv', 'w') as fh:
        fh.write(HDR + COMMON + "# t_cd_Tsat_plus10K_s = database/paper definition (chilldown-db-package/scoring/score.py): first time the averaged exit outer-wall T\n"
                 "#   falls below T_sat + 10 K (linear interpolation on the 0.1 s grid); T_sat from the pressure named in Tsat_pressure_basis (CoolProp 'Nitrogen').\n"
                 "#   secondary_t_cross_125K_s = first crossing of 125 K (secondary, not the database definition). table1_* = values tabulated by the authors\n"
                 "#   (their dT/dt criterion); figure_end_dot_* = 'End Of Chilldown' dot in Fig 3e / 4b.\n")
        TCD.to_csv(fh, index=False)
    L.append('CHILLDOWN TIMES (database definition t_cd = first T < Tsat + 10 K):')
    for r in TCD.itertuples():
        L.append(f"  {r.test}: t_cd {r.t_cd_Tsat_plus10K_s} s (Tsat {r.Tsat_at_t_cd_K} K at t_cd; {r.Tsat_pressure_basis}); secondary 125 K crossing {r.secondary_t_cross_125K_s} s; "
                 f"Table 1 {r.table1_chilldown_time_s} s / {r.table1_chilldown_mass_kg} kg; figure dot {r.figure_end_dot_t_s} s / {r.figure_end_dot_m_kg} kg")
    with open(OUT + 'digitization_report.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    # QC overlays
    for fimg, keys, name in [('p6_img0.png', ['fig3a', 'fig3c', 'fig3d', 'fig3e'], 'qc_overlay_fig3.png'), ('p6_img1.png', ['fig4a', 'fig4b'], 'qc_overlay_fig4.png')]:
        a = load(fimg)
        fig, ax = plt.subplots(figsize=(a.shape[1] / 100, a.shape[0] / 100), dpi=100)
        ax.imshow(a); ax.axis('off')
        for k in keys:
            r = R[k]
            for test, s in r['series'].items():
                xp = (s.t_s - r['px'][1]) / r['px'][0]; yp = (s.value - r['py'][1]) / r['py'][0]
                ax.plot(xp, yp, '.', ms=1.2, color={'F2': 'k', 'F3': 'm', 'F4': 'c', 'F28': 'm'}[test])
            for (mx0, mx1, my0, my1) in PANELS[k]['masks']:
                ax.add_patch(plt.Rectangle((mx0, my0), mx1 - mx0, my1 - my0, fill=False, ec='orange', lw=0.8))
            for kk, vv in PANELS[k]['yt'].items():
                ax.plot([PANELS[k]['fr'][0] - 8, PANELS[k]['fr'][0]], [kk, kk], 'c-', lw=1)
            for kk, vv in PANELS[k]['xt'].items():
                ax.plot([kk, kk], [PANELS[k]['fr'][3], PANELS[k]['fr'][3] + 8], 'c-', lw=1)
            for test, d in r['dots'].items():
                ax.plot((d[0] - r['px'][1]) / r['px'][0], (d[1] - r['py'][1]) / r['py'][0], 'x', color='k', ms=8)
        ax.set_title(f'{name}: digitized column midpoints (F2 black, F3/F28 magenta, F4 cyan); cyan ticks = calibration; orange = masks', fontsize=9)
        plt.savefig(OUT + name, dpi=100, bbox_inches='tight'); plt.close()
    # summary plot of gridded series
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    for test, T in TESTS.items():
        df = pd.read_csv(OUT + T['file'], comment='#')
        for i, q in enumerate(['Twall_exit_avg_K', 'P_exit_kPa', 'G_kgm2s', 'm_consumed_kg']):
            if q in df:
                ax.flat[i].plot(df.t_s, df[q], label=test); ax.flat[i].set_title(q); ax.flat[i].set_xlabel('t [s]')
    f2 = pd.read_csv(F2CSV, comment='#')
    for i, q in enumerate(['Twall_exit_avg_K', 'P_exit_kPa', 'G_kgm2s']):
        ax.flat[i].plot(f2.t_s, f2[q], 'k:', lw=0.8, label='F2 (existing set)')
    for x in ax.flat:
        x.legend(fontsize=7)
    plt.tight_layout(); plt.savefig(OUT + 'qc_all_tests.png', dpi=80); plt.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    R, L = run()
    print('\n'.join(L))
    if mode == 'write':
        write(R, L)
