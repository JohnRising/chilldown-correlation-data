"""Raster digitization of the NBS transfer-line cooldown times vs driving pressure, including the line shortened to 150, 82 and 25 ft:
data set NBS-LEN (notes/preregistration_blind2.md, section 2).

Source: Steward, W.G., Smith, R.V., Brennan, J.A., 'Cooldown time for simple cryogenic pipelines', preprint of a paper presented at the
Tenth Midwestern Mechanics Conference, Colorado State University, Fort Collins, 21-23 Aug 1967; NBS Cryogenics Division, NASA (SNPO)
Contract R-45; NASA-CR-91256, NTRS 19680009845 (lit/raw/ntrs/19680009845.pdf; image-only scan, ~300 dpi CCITT bilevel).

Figures (all on PDF page 20):
  Fig 6  'Subcooled and saturated liquid hydrogen cooldown time -- 200 ft pipeline'   (triangle = saturated, circle = subcooled)
  Fig 7  'Subcooled and saturated liquid nitrogen cooldown time -- 200 ft pipeline'   (triangle = saturated, circle = subcooled)
  Fig 8  'Effect of pipe length on subcooled liquid nitrogen cooldown time'           (circle 200 ft, triangle 150, square 82, inverted
         triangle 25 ft)
  x = driving pressure [psig] (inlet tank pressure, constant during a run), y = cooldown time [s]. Only the 'experimental' symbols are
  digitized; the 'calculated' lines are model output and are ignored.

Method: page rendered at 300 dpi (= the scan resolution); grid lines (every 20 psig; every 50 s, Fig 6 every 50 s) located as peaks of the
ink projection inside each panel, measured separately in the left/right (top/bottom) thirds of the panel to follow the scan skew;
pixel->value is piecewise linear between the grid lines, bilinear across the panel. Markers by FFT template matching with templates cut
from each figure's own legend glyphs (score = stroke coverage - 0.5 x ink inside the glyph's hull), non-maximum suppression; every kept
marker is shown on qc_overlay_*.png. Stacked (overlapping) open symbols are resolved down to a centre spacing of ~0.5 glyph height.

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_nbs_cr91256.py write | check
PyMuPDF is required and is not part of requirements-v050.txt (see data/nbs_cr91256_length/README.md).
"""
import os, sys, warnings
import numpy as np, pandas as pd
from scipy import ndimage as ndi
from scipy.signal import fftconvolve, find_peaks
warnings.filterwarnings('ignore')
try:
    import pymupdf as fitz
except ImportError:
    import fitz

PDF = 'lit/raw/ntrs/19680009845.pdf'
OUT = 'data/nbs_cr91256_length/'
PAGE = 20
PSI = 6894.757
ATM = 101325.0
P_AMB_ATM = 0.82        # Boulder ambient, NBS 9264 sec. 3 ('approximately 620 mm Hg', '=0.82 atm')

# panel boxes (page pixels at 300 dpi: x0, y0, x1, y1, generous; the frame is found inside); axis values of the grid lines;
# tpl = template glyph per series (page pixels): an isolated DATA marker of the same figure where one exists (the Fig 6/7 legend glyphs are
# drawn in the larger lettering font and do not match the data symbols); lbox = legend block (excluded); masks = in-plot labels of the
# calculated curves ('SAT.', 'SUB.', '200 FT.', '150', '82', '25'), excluded. All boxes are drawn on qc_overlay_figs6-8.png.
PANELS = {
    'fig6': dict(box=(560, 430, 1990, 1170), x=(0, 160, 20), y=(0, 200, 50), fluid='LH2', length_ft=200,
                 tpl={'saturated': (934, 2205), 'subcooled': (1660, 1023)},
                 lbox=(1130, 540, 1965, 725), masks=[]),
    'fig7': dict(box=(480, 1395, 1220, 2800), x=(0, 80, 20), y=(0, 400, 50), fluid='LN2', length_ft=200,
                 tpl={'saturated': (934, 2205), 'subcooled': (719, 2009)},
                 lbox=(870, 1500, 1185, 1735), masks=[(835, 2105, 905, 2175), (858, 2232, 945, 2305)]),
    'fig8': dict(box=(1395, 1385, 2135, 2785), x=(0, 80, 20), y=(0, 400, 50), fluid='LN2', length_ft=None,
                 tpl={'L200ft': (1632, 1999), 'L150ft': (1832.5, 1611.0), 'L82ft': (1637, 2505), 'L25ft': (1852, 2689)},
                 lbox=(1760, 1490, 2100, 1840), masks=[(1752, 2185, 1835, 2290), (1752, 2305, 1812, 2378), (1700, 2522, 1752, 2572),
                                                        (1700, 2683, 1762, 2728)]),
}
SCORE_MIN = 0.62
# hand-verified corrections after visual inspection of zoomed crops (page pixels, matched within 6 px): series reassignments where the
# triangle template out-scored the circle template on a circle partly covered by a curve or by another circle, and rejections
FIX = {
    'fig8': [((1956, 2405), 'L200ft', 'circle (62 psig pair 2405/2421) on the calculated 200-ft curve; triangle template scored higher'),
             ((2066, 2496), 'L200ft', 'circle inside the 75-psig 200-ft stack'),
             ((1748, 2202), None, 'crossing of the calculated 200-ft curve with the 37-psig circle stack, not a marker')],
}
NMS = 0.45

_D = {}


def page():
    """page rendered at 300 dpi (the scan bitmap is 2496 x 3310 px, i.e. ~300 dpi on the 601 x 796 pt page), thresholded"""
    if 'a' not in _D:
        p = fitz.open(PDF)[PAGE - 1]
        pix = p.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
        _D['a'] = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w) < 128
    return _D['a']


def longest(v):
    d = np.diff(np.concatenate([[0], v.astype(np.int8), [0]]))
    st, en = np.where(d == 1)[0], np.where(d == -1)[0]
    return int((en - st).max()) if len(st) else 0


def grid(a, box, nx, ny):
    """frame = first/last strong projection peak; interior grid lines = the row/column with the longest ink run within +/-15 px of
    the evenly spaced prediction (text rows have high ink sums but short runs)"""
    x0, y0, x1, y1 = box
    s = a[y0:y1, x0:x1]
    out = {}
    for ax, v, n, L in (('x', s.sum(0), nx, y1 - y0), ('y', s.sum(1), ny, x1 - x0)):
        pk, _ = find_peaks(v, height=0.25 * L, distance=40)
        e0, e1 = pk[0], pk[-1]
        pos = []
        for k in range(n):
            q = int(round(e0 + (e1 - e0) * k / (n - 1)))
            cand = range(max(q - 15, 0), min(q + 16, len(v)))
            runs = [longest(s[:, c] if ax == 'x' else s[c, :]) for c in cand]
            pos.append(list(cand)[int(np.argmax(runs))])
        o = x0 if ax == 'x' else y0
        out[ax + 'a'] = out[ax + 'b'] = o + np.array(pos)
    return out


def refine(a, pos, axis, lo, hi):
    """centre of the ink run of a grid line near pos, averaged over [lo, hi] along the line"""
    if axis == 'x':
        s = a[lo:hi, int(pos) - 6:int(pos) + 7].sum(0)
    else:
        s = a[int(pos) - 6:int(pos) + 7, lo:hi].sum(1)
    w = np.arange(len(s)) - 6
    return pos + float((s * w).sum() / s.sum())


def calibrate(name):
    P = PANELS[name]; a = page()
    nx = (P['x'][1] - P['x'][0]) // P['x'][2] + 1; ny = (P['y'][1] - P['y'][0]) // P['y'][2] + 1
    G = grid(a, P['box'], nx, ny)
    x0, y0, x1, y1 = P['box']
    H, W = y1 - y0, x1 - x0
    xa = np.array([refine(a, p, 'x', y0, y0 + H // 3) for p in G['xa']]); xb = np.array([refine(a, p, 'x', y0 + 2 * H // 3, y1) for p in G['xb']])
    ya = np.array([refine(a, p, 'y', x0, x0 + W // 3) for p in G['ya']]); yb = np.array([refine(a, p, 'y', x0 + 2 * W // 3, x1) for p in G['yb']])
    xv = np.arange(P['x'][0], P['x'][1] + 1e-9, P['x'][2]); yv = np.arange(P['y'][1], P['y'][0] - 1e-9, -P['y'][2])   # y lines top->bottom
    yc_a, yc_b = y0 + H / 6, y0 + 5 * H / 6          # band centres (rows) where the x lines were measured
    xc_a, xc_b = x0 + W / 6, x0 + 5 * W / 6

    def to_val(px, py):
        px = np.asarray(px, float); py = np.asarray(py, float)
        wy = np.clip((py - yc_a) / (yc_b - yc_a), -0.5, 1.5); xl = xa[None, :] * (1 - wy[:, None]) + xb[None, :] * wy[:, None]
        wx = np.clip((px - xc_a) / (xc_b - xc_a), -0.5, 1.5); yl = ya[None, :] * (1 - wx[:, None]) + yb[None, :] * wx[:, None]
        X = np.array([np.interp(p, l, xv) for p, l in zip(px, xl)])
        Y = np.array([np.interp(q, l, yv) for q, l in zip(py, yl)])
        return X, Y
    sp = lambda v: np.diff(v)
    rep = dict(x_lines_top=np.round(xa, 1).tolist(), x_lines_bottom=np.round(xb, 1).tolist(), y_lines_left=np.round(ya, 1).tolist(),
               y_lines_right=np.round(yb, 1).tolist(), skew_x_px=float(np.abs(xb - xa).max()), skew_y_px=float(np.abs(yb - ya).max()),
               x_spacing_px=(float(sp(xa).min()), float(sp(xa).max())), y_spacing_px=(float(sp(ya).min()), float(sp(ya).max())),
               scale=(P['x'][2] / float(np.mean(sp(xa))), P['y'][2] / float(np.mean(sp(ya)))))
    return dict(to_val=to_val, rep=rep, frame=(xa[0], ya[0], xa[-1], ya[-1]), xa=xa, xb=xb, ya=ya, yb=yb)


def glyph(a, cx, cy, half=24):
    y0, x0 = int(cy - half), int(cx - half)
    w = a[y0:y0 + 2 * half, x0:x0 + 2 * half]
    lab, n = ndi.label(w)
    k = lab[half, half] if lab[half, half] else np.bincount(lab.ravel())[1:].argmax() + 1
    g = lab == k
    ys, xs = np.where(g)
    return g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def detect(name, C):
    P = PANELS[name]; a = page()
    fx0, fy0, fx1, fy1 = C['frame']
    m = a.copy()
    # inner plot area only; grid lines are thin (3-5 px) and are removed by subtracting long straight runs
    mask = np.zeros_like(m); mask[int(fy0) + 8:int(fy1) - 6, int(fx0) + 8:int(fx1) - 6] = True
    m &= mask
    hl = ndi.binary_opening(m, structure=np.ones((1, 61))); vl = ndi.binary_opening(m, structure=np.ones((61, 1)))
    m = m & ~hl & ~vl
    res = {}
    for ser, (cx, cy) in P['tpl'].items():
        g = glyph(a, cx, cy)
        full = ndi.binary_fill_holes(g)
        S = g.astype(float); I = (full & ~g).astype(float)
        cS = fftconvolve(m.astype(float), S[::-1, ::-1], mode='same') / S.sum()
        cI = fftconvolve(m.astype(float), I[::-1, ::-1], mode='same') / max(I.sum(), 1)
        sc = cS - 0.5 * cI
        r = max(3, int(NMS * min(g.shape)))
        mx = ndi.maximum_filter(sc, size=2 * r + 1)
        ys, xs = np.where((sc == mx) & (sc > 0.45))
        res[ser] = dict(c=[(float(x), float(y), float(sc[y, x])) for x, y in zip(xs, ys)], shape=g.shape, legend=(cx, cy))
    lbox = P['lbox']
    inb = lambda x, y, b: b[0] <= x <= b[2] and b[1] <= y <= b[3]
    # resolve: keep each location for the best-scoring series; a location = within 0.4 glyph of another
    allc = []
    for ser, d in res.items():
        for (x, y, s) in d['c']:
            if s >= SCORE_MIN and not inb(x, y, lbox) and not any(inb(x, y, b) for b in P['masks']):
                allc.append(dict(series=ser, x=x, y=y, score=s))
    keep = []
    for c in sorted(allc, key=lambda c: -c['score']):
        if any(np.hypot(c['x'] - k['x'], c['y'] - k['y']) < 9 for k in keep):
            continue
        keep.append(c)
    for (fx, fy), ser, why in FIX.get(name, []):
        hit = [k for k in keep if np.hypot(k['x'] - fx, k['y'] - fy) < 6]
        assert len(hit) == 1, (name, fx, fy, hit)
        if ser is None:
            keep.remove(hit[0])
        else:
            hit[0]['series'] = ser; hit[0]['fix'] = why
    X, Y = C['to_val']([k['x'] for k in keep], [k['y'] for k in keep])
    for k, xv, yv in zip(keep, X, Y):
        k['P_psig'] = float(xv); k['tcd_s'] = float(yv)
    return sorted(keep, key=lambda k: (k['series'], k['P_psig'], k['tcd_s'])), res, lbox


def run():
    R = {}
    for name in PANELS:
        C = calibrate(name)
        K, raw, lbox = detect(name, C)
        R[name] = dict(C=C, K=K, raw=raw, lbox=lbox)
    return R


def tsat(fluid, P_Pa):
    from CoolProp.CoolProp import PropsSI
    return PropsSI('T', 'P', P_Pa, 'Q', 0, {'LN2': 'Nitrogen', 'LH2': 'ParaHydrogen'}[fluid])


def table(R):
    rows = []
    for name, r in R.items():
        P = PANELS[name]
        for k in r['K']:
            ser = k['series']
            L = P['length_ft'] or int(ser[1:-2])
            state = ser if name != 'fig8' else 'subcooled'
            Pabs = k['P_psig'] * PSI + P_AMB_ATM * ATM
            rows.append(dict(fig=name, fluid=P['fluid'], line_length_ft=L, line_length_m=round(L * 0.3048, 3), liquid_state=state,
                             P_drive_psig=round(k['P_psig'], 2), P_drive_abs_Pa_assuming_0p82atm=round(Pabs, 0),
                             P_drive_abs_atm_assuming_0p82atm=round(Pabs / ATM, 3), tcd_s=round(k['tcd_s'], 2),
                             x_px=k['x'], y_px=k['y'], score=round(k['score'], 3), note=k.get('fix', '')))
    return pd.DataFrame(rows)


def crosschecks(R):
    L = []
    for name, r in R.items():
        c = r['C']['rep']
        L.append(f"{name}: x lines (top band) {c['x_lines_top']}, (bottom band) {c['x_lines_bottom']}; y lines (left) {c['y_lines_left']}, (right) {c['y_lines_right']}")
        L.append(f"   skew: x lines differ top/bottom by <= {c['skew_x_px']:.1f} px, y lines left/right by <= {c['skew_y_px']:.1f} px;"
                 f" grid spacing x {c['x_spacing_px'][0]:.1f}-{c['x_spacing_px'][1]:.1f} px, y {c['y_spacing_px'][0]:.1f}-{c['y_spacing_px'][1]:.1f} px;"
                 f" scale {c['scale'][0]:.4f} psi/px, {c['scale'][1]:.4f} s/px")
        cnt = pd.Series([k['series'] for k in r['K']]).value_counts().to_dict()
        L.append(f"   markers kept: {cnt}")
        for k in r['K']:
            L.append(f"      {k['series']:10s} x={k['x']:7.1f} y={k['y']:7.1f} score={k['score']:.3f}  P={k['P_psig']:6.2f} psig  t={k['tcd_s']:7.2f} s")
    T = table(R)
    # Fig 7 vs Fig 8 200-ft subcooled LN2 (the same tests plotted twice)
    a7 = T[(T.fig == 'fig7') & (T.liquid_state == 'subcooled')].sort_values(['P_drive_psig', 'tcd_s'])
    a8 = T[(T.fig == 'fig8') & (T.line_length_ft == 200)].sort_values(['P_drive_psig', 'tcd_s'])
    L.append(f"CHECK Fig 7 subcooled (n={len(a7)}) vs Fig 8 200 ft (n={len(a8)}) - same LN2 subcooled 200-ft tests:")
    d = []
    for q in sorted(set(np.round(a8.P_drive_psig / 12.5) * 12.5)):
        u = np.sort(a7[abs(a7.P_drive_psig - q) < 3].tcd_s.values); v = np.sort(a8[abs(a8.P_drive_psig - q) < 3].tcd_s.values)
        L.append(f"   {q:5.1f} psig: Fig 7 {', '.join(f'{x:.0f}' for x in u)} | Fig 8 {', '.join(f'{x:.0f}' for x in v)}")
        if len(u) == len(v): d += list(v - u)
    d = np.array(d)
    L.append(f"   groups with equal counts: Fig 8 - Fig 7 t_cd mean {d.mean():+.2f} s, rms {np.sqrt((d ** 2).mean()):.2f} s, max |d| {np.abs(d).max():.1f} s (n={len(d)})")
    # 200-ft tests vs the NBS 9264 wall histories in data/nbs9264 (station 60.4 m): knee = first time within 10 K of the record minimum
    L.append("CHECK 200-ft cooldown times vs data/nbs9264 station-4 (60.4 m) knees (first T < T_min + 10 K) of the digitized wall histories:")
    m9 = pd.read_csv('data/nbs9264/nbs9264_runs_metadata.csv', comment='#')
    for _, row in m9.iterrows():
        f = f"data/nbs9264/nbs9264_fig{int(row.figure):02d}_{row.fluid.lower()}_{str(row.P_drive_atm).replace('.', 'p')}atm.csv"
        if not os.path.exists(f): continue
        dd = pd.read_csv(f, comment='#'); g = dd[dd.station_m == 60.4]
        kn = g.time_s.values[np.where(g.T_wall_K.values < g.T_wall_K.min() + 10)[0][0]]
        psig = (row.P_drive_atm - P_AMB_ATM) * ATM / PSI
        fig = 'fig6' if row.fluid == 'LH2' else 'fig7'
        cand = T[(T.fig == fig) & (T.liquid_state == row.liquid_state) & (abs(T.P_drive_psig - psig) < 2.0)].tcd_s.values
        L.append(f"   NBS9264 Fig {int(row.figure):2d} {row.fluid} {row.liquid_state:9s} {row.P_drive_atm:4.1f} atm = {psig:5.1f} psig: knee {kn:6.1f} s;"
                 f" CR-91256 {fig} points at that pressure: {', '.join(f'{v:.0f}' for v in sorted(cand)) or 'none'}")
    # pressures cluster at the programme's nominal values
    for (f, s, Lft), g in T.groupby(['fig', 'liquid_state', 'line_length_ft']):
        cl = np.round(g.P_drive_psig / 2.5) * 2.5
        L.append(f"   {f} {s} {Lft} ft: P groups (psig, nearest 2.5) {dict((float(k), int(v)) for k, v in pd.Series(cl).value_counts().sort_index().items())};"
                 f" = abs atm (with 0.82 atm ambient) {sorted(set(np.round((g.P_drive_psig * PSI + P_AMB_ATM * ATM) / ATM, 1)))}")
    return '\n'.join(L), T


def write():
    R = run()
    chk, T = crosschecks(R)
    os.makedirs(OUT, exist_ok=True)
    T = T.sort_values(['fluid', 'line_length_ft', 'liquid_state', 'P_drive_psig', 'tcd_s'], ascending=[True, False, True, True, True]).reset_index(drop=True)
    T.insert(0, 'test', [f"{f}_{L}ft_{s[:3]}_{i + 1:02d}" for f, L, s, i in
                         zip(T.fluid, T.line_length_ft, T.liquid_state, T.groupby(['fig', 'fluid', 'line_length_ft', 'liquid_state']).cumcount())])
    T['in_protocol'] = np.where(T.line_length_ft < 200, 'yes (t_cd only)', 'no: 200-ft line = NBS Report 9264 set (data/nbs9264); database / cross-check')
    T['duplicate_of'] = ''
    T.loc[T.fig == 'fig7', 'duplicate_of'] = np.where(T.loc[T.fig == 'fig7', 'liquid_state'] == 'subcooled', 'same tests as fig8 200 ft', '')
    T['Tsat_at_P_drive_K'] = [round(tsat(f, p), 2) for f, p in zip(T.fluid, T.P_drive_abs_Pa_assuming_0p82atm)]
    T['T_inlet_K'] = [round(tsat(f, P_AMB_ATM * ATM), 2) if s == 'subcooled' else round(tsat(f, p), 2)
                      for f, s, p in zip(T.fluid, T.liquid_state, T.P_drive_abs_Pa_assuming_0p82atm)]
    with open(OUT + 'nbs_cr91256_cooldown_times.csv', 'w') as f:
        f.write("# SOURCE: Steward, W.G., Smith, R.V., Brennan, J.A., 'Cooldown time for simple cryogenic pipelines', preprint, 10th Midwestern Mechanics\n"
                "#   Conference, Fort Collins, Aug 1967; NBS Cryogenics Division; NASA-CR-91256, NTRS 19680009845 (lit/raw/ntrs/19680009845.pdf, image scan).\n"
                "#   US Government work (NBS/NASA contract); facts digitized from Figs 6-8 (PDF page 20).\n"
                "# RIG (CR-91256 p. 4 + Fig 1; NBS Report 9264): supply dewar (300 L, He/gas-pressurized) -> vacuum-insulated horizontal COPPER line,\n"
                "#   0.625 in (1.59 cm) ID x 0.75 in (1.90 cm) OD, 200 ft (61.0 m), discharging to the atmosphere (Boulder ~0.82 atm); 'tests were also\n"
                "#   conducted with the line shortened to 150, 82, and 25 ft'. Inlet valve and turbine flowmeter in the dewar (NBS 9264).\n"
                "# DEFINITION (p. 10): 'Cooldown time was essentially the time from the first admittance of liquid into the pipe until the discharge measuring\n"
                "#   station registered liquid saturation temperature. Actually the stabilization of the inlet flow rate was used as the indication because it\n"
                "#   was a more sharply defined point.' Driving pressure = inlet tank pressure, held constant during a run (psig).\n"
                "#   saturated = supply liquid warmed to Tsat(P_drive) before cooldown; subcooled = supply liquid close to its atmospheric boiling temperature.\n"
                "# COLUMNS: P_drive_psig as plotted; *_assuming_0p82atm = psig + 0.82 atm ambient (NBS 9264); tcd_s = cooldown time [s] as plotted;\n"
                "#   T_inlet_K = Tsat(0.82 atm) for subcooled, Tsat(P_drive) for saturated (CoolProp; para-H2 for LH2); x_px,y_px,score = marker in the scan.\n"
                "#   in_protocol: the 150/82/25-ft tests are NBS-LEN (t_cd only); 200-ft tests are the NBS 9264 line (fig7 subcooled = fig8 200 ft).\n"
                "# DIGITIZATION: analysis/digitize_nbs_cr91256.py; 300-dpi raster, piecewise-linear grid calibration with skew correction, template-matched\n"
                "#   markers. Uncertainty ~ +/-0.5 psi, +/-2 s (Figs 7/8) / +/-1 s (Fig 6); overlapping stacks see README.\n")
        T.to_csv(f, index=False)
    with open(OUT + 'digitization_report.txt', 'w') as f:
        f.write(chk + '\n')
    overlays(R)
    print(chk)


def overlays(R):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    a = page()
    cols = dict(saturated='r', subcooled='b', L200ft='b', L150ft='r', L82ft='g', L25ft='m')
    mk = dict(saturated='^', subcooled='o', L200ft='o', L150ft='^', L82ft='s', L25ft='v')
    fig, axs = plt.subplots(1, 3, figsize=(27, 13))
    for ax, (name, r) in zip(axs, R.items()):
        x0, y0, x1, y1 = PANELS[name]['box']
        ax.imshow(a[y0:y1, x0:x1], cmap='gray_r', alpha=0.45, extent=(x0, x1, y1, y0))
        for k in r['K']:
            ax.plot(k['x'], k['y'], mk[k['series']], mfc='none', mec=cols[k['series']], ms=13, mew=1.2)
            ax.text(k['x'] + 14, k['y'] + 4, f"{k['tcd_s']:.0f}", color=cols[k['series']], fontsize=7)
        C = r['C']
        for v in C['xa']: ax.plot([v, v], [y0, y0 + 30], 'c-')
        for v in C['ya']: ax.plot([x0, x0 + 30], [v, v], 'c-')
        for lb in [r['lbox']] + PANELS[name]['masks']:
            ax.add_patch(plt.Rectangle((lb[0], lb[1]), lb[2] - lb[0], lb[3] - lb[1], fill=False, ec='orange'))
        ax.set_title(f"{name}: kept markers (colour/shape = series; label = t_cd s); orange = excluded legend; cyan = grid lines", fontsize=9)
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay_figs6-8.png', dpi=55); plt.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        print(crosschecks(run())[0])
