"""Exact vector extraction of the GRC LH2 vertical-upflow measured mass-flow history (test 12b, trickle) and the 3-3 pulse test 35b
from Rame, Hartwig & McQuillen, 'Flow visualization of liquid hydrogen line chilldown tests', AIAA 2014-1074 (52nd AIAA Aerospace
Sciences Meeting, National Harbor MD, 2014), doi:10.2514/6.2014-1074; author version NASA NTRS 20140008545 (lit/raw/ntrs/20140008545.pdf).

Figures 3, 4 and 5 (PDF pages 4-5) are VECTOR graphics (Igor Pro output). Each plotted series is ONE stroked PDF path whose straight
segments ('l' items) join consecutive plotted samples; a few runs of samples were replaced by cubic Bezier segments ('c' items) by the
PDF producer. Vertices of 'l' items are taken as the plotted samples (exact). Bezier segments are evaluated at 16 interior parameter
values and flagged src='bezier' (the drawn curve, not samples).
  * series identity: stroke colour, matched to the legend swatch (short horizontal stroke of the same colour) whose label is read
    visually from the figure (the labels are glyph outlines, not PDF text);
  * axis calibration: linear least-squares fit of the major tick marks (single black strokes, 4.6 pt Fig 3, 4.7 pt Fig 4, 3.7 pt Fig 5a,
    3.1 pt Fig 5b) to the tick-label values read from the figure; residuals reported. Labels are glyph outlines, so their values are
    constants below (checked against the rendered page; tick count must equal label count).
Original units: K, s, lb (Fig 5a), lb/min (Figs 3, 5b). Conversions: 1 lb = 0.45359237 kg; 1 lb/min = 0.45359237/60 kg/s.

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_rame2014.py write   (writes data/grc_lh2_upflow/rame2014_*)
                               .venv050/bin/python analysis/digitize_rame2014.py check   (calibration + cross-checks, no files)
PyMuPDF is required and is not part of requirements-v050.txt; install it outside .venv050, e.g.
  uv pip install --python .venv050/bin/python --target <dir> --no-deps pymupdf ; PYTHONPATH=<dir> .venv050/bin/python ...
"""
import os, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
try:
    import pymupdf as fitz
except ImportError:
    import fitz

PDF = 'lit/raw/ntrs/20140008545.pdf'
OUT = 'data/grc_lh2_upflow/'
EXISTING_12B = OUT + 'test12b_LH2_upflow.csv'
LB = 0.45359237
LBMIN = LB / 60.0
BLACK = (0.0, 0.01, 0.01)

# panel: page, clip box (pt), axis tick lengths (pt), tick-label values (ascending coordinate order), series colour -> name
PANELS = {
    'fig3': dict(page=4, box=(150, 15, 460, 215), what='Fig 3: medium trickle-flow test (12b, see README): SD17, SD18, SD23, mass flow',
                 xtick=(4.4, 4.8), xlab=[0, 20, 40, 60, 80, 100, 120, 140, 160],
                 ytick=(4.4, 4.8), ylab=[300, 250, 200, 150, 100, 50, 0],             # left axis (top->bottom)
                 y2tick=(4.4, 4.8), y2lab=[2.0, 1.5, 1.0, 0.5, 0.0],                  # right axis, lb/min
                 series={(0.93, 0.13, 0.14): ('T_SD23_K', 'y'), (0.0, 0.01, 0.01): ('mdot_lb_min', 'y2'),
                         (0.05, 0.6, 0.28): ('Tw_SD17_K', 'y'), (0.22, 0.33, 0.64): ('Tw_SD18_K', 'y')},
                 legend_order=['T_SD23_K', 'mdot_lb_min', 'Tw_SD17_K', 'Tw_SD18_K']),
    'fig4': dict(page=5, box=(150, 15, 470, 230), what="Fig 4: medium-flow '3-3' pulse test (35b, see README): SD23, SD19, SD16, SD15",
                 xtick=(4.6, 4.8), xlab=[0, 100, 200, 300, 400],
                 ytick=(4.6, 4.8), ylab=[250, 200, 150, 100, 50, 0],
                 series={(0.93, 0.13, 0.14): ('T_SD23_K', 'y'), (0.28, 0.64, 0.85): ('T_SD19_K', 'y'),
                         (0.95, 0.34, 0.13): ('T_SD16_K', 'y'), (0.25, 0.71, 0.29): ('T_SD15_K', 'y')},
                 legend_order=['T_SD23_K', 'T_SD19_K', 'T_SD16_K', 'T_SD15_K']),
    'fig5a': dict(page=5, box=(95, 295, 300, 445), what='Fig 5a: cumulative mass, trickle (test 12b, black) and pulse (test 35b, red)',
                  xtick=(3.6, 3.8), xlab=[0, 100, 200, 300, 400],
                  ytick=(3.6, 3.8), ylab=[12, 10, 8, 6, 4, 2, 0],
                  series={(0.0, 0.01, 0.01): ('M12b_lb', 'y'), (0.93, 0.13, 0.14): ('M35b_lb', 'y')},
                  legend_order=['M12b_lb', 'M35b_lb']),
    'fig5b': dict(page=5, box=(315, 300, 515, 445), what='Fig 5b: mass flow rate, trickle (test 12b, black) and pulse (test 35b, red)',
                  xtick=(3.0, 3.2), xlab=[0, 100, 200, 300, 400],
                  ytick=(3.0, 3.2), ylab=[2.0, 1.5, 1.0, 0.5, 0.0, -0.5],
                  series={(0.0, 0.01, 0.01): ('mdot12b_lb_min', 'y'), (0.93, 0.13, 0.14): ('mdot35b_lb_min', 'y')},
                  legend_order=['mdot12b_lb_min', 'mdot35b_lb_min']),
}


def rc(c):
    return tuple(round(v, 2) for v in c) if c else None


_DOC = {}


def doc():
    if 'd' not in _DOC:
        _DOC['d'] = fitz.open(PDF)
    return _DOC['d']


def inbox(r, b):
    return b[0] <= r.x0 and r.x1 <= b[2] and b[1] <= r.y0 and r.y1 <= b[3]


def segments(drs, box):
    """single straight black strokes in the box: (orient, x0, y0, x1, y1, length)"""
    out = []
    for g in drs:
        it = g['items']
        if g['type'] == 's' and rc(g['color']) == BLACK and len(it) == 1 and it[0][0] == 'l' and inbox(g['rect'], box):
            a, b = it[0][1], it[0][2]
            o = 'H' if abs(a.y - b.y) < 1e-3 else ('V' if abs(a.x - b.x) < 1e-3 else 'D')
            out.append((o, a.x, a.y, b.x, b.y, abs(a.x - b.x) + abs(a.y - b.y)))
    return out


def calibrate(drs, P):
    S = segments(drs, P['box'])
    ax_v = sorted([s for s in S if s[0] == 'V' and s[5] > 80], key=lambda s: s[1])   # vertical axis lines (left [, right])
    ax_h = max([s for s in S if s[0] == 'H' and s[5] > 150], key=lambda s: s[5])     # x axis line
    xaxis_y = ax_h[2]
    left_x = ax_v[0][1]
    xt = sorted({round(s[1], 3) for s in S if s[0] == 'V' and P['xtick'][0] <= s[5] <= P['xtick'][1] and abs(max(s[2], s[4]) - xaxis_y) < 6})
    yt = sorted({round(s[2], 3) for s in S if s[0] == 'H' and P['ytick'][0] <= s[5] <= P['ytick'][1] and abs(max(s[1], s[3]) - left_x) < 0.6})
    cal = {}

    def fit(name, ticks, labs):
        assert len(ticks) == len(labs), (name, ticks, labs)
        c = np.array(ticks); v = np.array(labs, float)
        b, a = np.polyfit(c, v, 1)
        res = v - (a + b * c)
        cal[name] = dict(a=a, b=b, res=float(np.abs(res).max()), n=len(c), ticks=ticks)
    fit('x', xt, P['xlab']); fit('y', yt, P['ylab'])
    if 'y2lab' in P:
        right_x = ax_v[-1][1]
        y2 = sorted({round(s[2], 3) for s in S if s[0] == 'H' and P['y2tick'][0] <= s[5] <= P['y2tick'][1] and abs(min(s[1], s[3]) - right_x) < 0.6})
        fit('y2', y2, P['y2lab'])
    cal['frame'] = (left_x, xaxis_y)
    return cal


def bez(p0, p1, p2, p3, n=16):
    u = np.arange(1, n + 1) / (n + 1)
    return [((1 - t) ** 3 * p0.x + 3 * (1 - t) ** 2 * t * p1.x + 3 * (1 - t) * t ** 2 * p2.x + t ** 3 * p3.x,
             (1 - t) ** 3 * p0.y + 3 * (1 - t) ** 2 * t * p1.y + 3 * (1 - t) * t ** 2 * p2.y + t ** 3 * p3.y) for t in u]


def flatten(items):
    """path -> list of (x, y, src); src 'vertex' for every l/c end point, 'bezier' for interior Bezier samples"""
    pts = [(items[0][1].x, items[0][1].y, 'vertex')]
    for it in items:
        if it[0] == 'l':
            pts.append((it[2].x, it[2].y, 'vertex'))
        elif it[0] == 'c':
            pts += [(x, y, 'bezier') for x, y in bez(*it[1:5])]
            pts.append((it[4].x, it[4].y, 'vertex'))
        else:
            raise ValueError(it[0])
    return pts


def legend_swatches(drs, P):
    """short coloured horizontal strokes inside the plot = legend swatches; returns colour -> y (for order check)"""
    out = {}
    for g in drs:
        it = g['items']
        if g['type'] == 's' and len(it) == 1 and it[0][0] == 'l' and inbox(g['rect'], P['box']):
            a, b = it[0][1], it[0][2]
            if abs(a.y - b.y) < 1e-3 and 5 < abs(a.x - b.x) < 10:
                out.setdefault(rc(g['color']), []).append(a.y)
    return out


def extract(name):
    P = PANELS[name]
    page = doc()[P['page'] - 1]
    drs = page.get_drawings()
    cal = calibrate(drs, P)
    sw = legend_swatches(drs, P)
    # legend order (top to bottom) must equal the order of the visually read legend labels
    order = [P['series'][c][0] for c in sorted(P['series'], key=lambda c: min(sw.get(c, [1e9])))]
    assert order == P['legend_order'], (name, order)
    ser = {}
    for g in drs:
        c = rc(g.get('color'))
        if g['type'] == 's' and c in P['series'] and len(g['items']) > 3 and inbox(g['rect'], P['box']):
            col, axis = P['series'][c]
            assert col not in ser, (name, col)
            pts = flatten(g['items'])
            x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts]); src = np.array([p[2] for p in pts])
            t = cal['x']['a'] + cal['x']['b'] * x
            v = cal[axis]['a'] + cal[axis]['b'] * y
            ser[col] = dict(seq=g['seqno'], x=x, y=y, src=src, t=t, v=v, n_l=sum(i[0] == 'l' for i in g['items']),
                            n_c=sum(i[0] == 'c' for i in g['items']), axis=axis)
    assert set(ser) == {v[0] for v in P['series'].values()}, (name, list(ser))
    out = dict(cal=cal, ser=ser, page=P['page'], box=P['box'], what=P['what'])
    if name == 'fig4':  # the thin (0.25 pt) black leader of the '11:53:50' tag: its lower end marks the bottom-out time
        S = [g for g in drs if g['type'] == 's' and rc(g['color']) == BLACK and abs((g.get('width') or 0) - 0.25) < 0.02
             and len(g['items']) == 1 and inbox(g['rect'], P['box'])]
        assert len(S) == 1, len(S)
        a_, b_ = S[0]['items'][0][1], S[0]['items'][0][2]
        tip = a_ if a_.y > b_.y else b_
        out['tag_t'] = cal['x']['a'] + cal['x']['b'] * tip.x
    return out


def run():
    return {k: extract(k) for k in PANELS}


# ------------------------------------------------------------------------------------------------------------ resampling
def monotone(t, v):
    """drop backward steps in t (pen reversals of a few 1e-3 s at vertical drops), keep drawing order"""
    keep = np.ones(len(t), bool); tmax = -np.inf
    for i, x in enumerate(t):
        if x < tmax - 1e-9: keep[i] = False
        else: tmax = x
    return t[keep], v[keep]


def on_grid(s, grid):
    t, v = monotone(s['t'], s['v'])
    # duplicates in t (vertical segments): np.interp takes the later value; acceptable at the 0.1 s grid
    return np.interp(grid, t, v, left=np.nan, right=np.nan)


def cumtrapz(t, v):
    return np.concatenate([[0], np.cumsum(0.5 * (v[1:] + v[:-1]) * np.diff(t))])


def tcd(t, T, thr):
    ok = np.where(T < thr)[0]
    return float(t[ok[0]]) if len(ok) else np.nan


def crosschecks(R):
    L = []
    for k, r in R.items():
        c = r['cal']
        L.append(f"{k} (page {r['page']}): x fit {c['x']['n']} ticks, max residual {c['x']['res']:.2e}; y fit {c['y']['n']} ticks, max residual {c['y']['res']:.2e}"
                 + (f"; y2 fit {c['y2']['n']} ticks, max residual {c['y2']['res']:.2e}" if 'y2' in c else '')
                 + f"; scale {abs(c['x']['b']):.4f} s/pt, {abs(c['y']['b']):.4f} {'K' if k in ('fig3', 'fig4') else 'unit'}/pt")
        for n, s in r['ser'].items():
            vt = s['t'][s['src'] == 'vertex']
            L.append(f"   {n:16s} path #{s['seq']}: {s['n_l']} line + {s['n_c']} Bezier segments; t {s['t'].min():7.2f}..{s['t'].max():7.2f} s;"
                     f" median vertex dt {np.median(np.diff(np.unique(np.round(vt, 4)))):.3f} s; v {s['v'].min():8.3f}..{s['v'].max():8.3f}")
    g = np.round(np.arange(0, 440.01, 0.1), 2)
    a, b = R['fig5a']['ser'], R['fig5b']['ser']
    for tst in ('12b', '35b'):
        M = on_grid(a[f'M{tst}_lb'], g); md = on_grid(b[f'mdot{tst}_lb_min'], g)
        ok = np.isfinite(M) & np.isfinite(md)
        Mi = cumtrapz(g[ok], md[ok] / 60.0)
        Mi = Mi + (M[ok][0] - Mi[0])
        e = Mi - M[ok]
        L.append(f"CHECK cumulative mass {tst}: integral of Fig 5b mdot vs Fig 5a mass over {g[ok][0]:.1f}..{g[ok][-1]:.1f} s:"
                 f" final {Mi[-1]:.3f} vs {M[ok][-1]:.3f} lb ({100 * (Mi[-1] / M[ok][-1] - 1):+.2f} %), max |diff| {np.abs(e).max():.3f} lb")
        mpos = np.where(md > 0, md, 0)
        L.append(f"      {tst}: same with negative mdot clipped to 0: final {cumtrapz(g[ok], mpos[ok] / 60.0)[-1] + M[ok][0]:.3f} lb")
    # Fig 3 mdot vs Fig 5b trickle: time alignment
    f3 = R['fig3']['ser']
    m3 = on_grid(f3['mdot_lb_min'], g); m5 = on_grid(b['mdot12b_lb_min'], g)
    best = None
    for sh in np.round(np.arange(-5, 5.01, 0.1), 2):
        m5s = np.interp(g + sh, g, m5, left=np.nan, right=np.nan)
        ok = np.isfinite(m3) & np.isfinite(m5s) & (g <= 170)
        e = np.sqrt(np.mean((m3[ok] - m5s[ok]) ** 2))
        if best is None or e < best[1]: best = (sh, e)
    ok = np.isfinite(m3) & np.isfinite(m5) & (g <= 170)
    L.append(f"CHECK Fig 3 mdot vs Fig 5b trickle (12b) on 0..170 s: rms diff at zero shift {np.sqrt(np.mean((m3[ok] - m5[ok]) ** 2)):.4f} lb/min;"
             f" best shift t5b = t3 {best[0]:+.1f} s (rms {best[1]:.4f} lb/min); plateau mean 100-170 s: Fig 3 {np.nanmean(m3[(g >= 100) & (g <= 170)]):.3f},"
             f" Fig 5b {np.nanmean(m5[(g >= 100) & (g <= 170)]):.3f} lb/min")
    on = g[np.where(m5 > 0.05)[0][0]]; off = g[np.where((g > 300) & (m5 < 0.5))[0][0]]
    L.append(f"      12b flow (Fig 5b) first > 0.05 lb/min at {on:.1f} s; shut-off (first < 0.5 lb/min after 300 s) at {off:.1f} s;"
             f" mean 0..shut-off {np.nanmean(m5[g < off]):.3f} lb/min = {np.nanmean(m5[g < off]) * LBMIN:.5f} kg/s")
    # text claims
    p35 = on_grid(b['mdot35b_lb_min'], g)
    L.append(f"CHECK text: pulse peak plateau (95th pct of on-phases) {np.nanpercentile(p35, 95):.3f} lb/min (text 'about 1.6'),"
             f" ratio to trickle plateau {np.nanpercentile(p35, 95) / np.nanmean(m5[(g >= 150) & (g <= 380)]):.2f} (text 'about 80%');"
             f" final mass ratio 35b/12b {np.nanmax(a['M35b_lb']['v']) / np.nanmax(a['M12b_lb']['v']):.2f} (text 'only 30%')")
    # bottom-out of SD23 (Fig 3) and Mtot*tbot
    T23 = on_grid(f3['T_SD23_K'], g)
    i = np.where(np.isfinite(T23) & (T23 < np.nanmin(T23) + 1.0))[0][0]
    Mtot = np.nanmax(on_grid(a['M12b_lb'], g))
    L.append(f"CHECK text: Fig 3 SD23 bottom-out (first within 1 K of its minimum {np.nanmin(T23):.2f} K) at {g[i]:.1f} s;"
             f" Mtot(12b, Fig 5a) {Mtot:.3f} lb x t_bot = {Mtot * g[i] / 60:.1f} lb.min (text 28.3 lb.min)")
    f4 = R['fig4']['ser']; T23p = on_grid(f4['T_SD23_K'], g)
    j = np.where(np.isfinite(T23p) & (g > 300) & (T23p < 25))[0]
    tag = R['fig4']['tag_t']
    M35 = np.nanmax(on_grid(a['M35b_lb'], g)); M35t = np.interp(tag, *monotone(a['M35b_lb']['t'], a['M35b_lb']['v']))
    L.append(f"      35b: Fig 4 SD23 first < 25 K after 300 s at {g[j[0]]:.1f} s; the '11:53:50' bottom-out tag arrow points at t = {tag:.1f} s;"
             f" Mtot(35b) {M35:.3f} lb x {tag:.1f} s = {M35 * tag / 60:.1f} lb.min, M35b(tag) x tag = {M35t * tag / 60:.1f} lb.min (text 17 lb.min)")
    # wall temperatures vs every existing GRC-H2 CSV (12b = Sakowski Figs 37a/b; 16b = LeClair 2025 vector traces)
    L.append("CHECK Fig 3 SD17/SD18 vs the existing data/grc_lh2_upflow CSVs (rms over the overlap of the existing record, 0..~32 s):")
    L.append("   test sensor  rms@0[K]  rms@0 Rame-vertices-only[K]  best shift t_Rame=t_csv+s [s]  rms@best[K]  t(T<Tsat_i+10K) Rame/csv [s]  T0 Rame/csv [K]")
    for tst in ('1b', '3b', '6b', '7b', '8b', '12b', '15b', '16b'):
        path = OUT + f'test{tst}_LH2_upflow.csv'
        if not os.path.exists(path): continue
        ex = pd.read_csv(path, comment='#')
        tsat_i = TSAT_I[tst]
        for col in ('Tw_SD17_K', 'Tw_SD18_K'):
            s = f3[col]; tt, vv = monotone(s['t'], s['v'])
            te, ve = ex['t_s'].values, ex[col].values; okc = np.isfinite(ve)
            best = None
            for sh in np.round(np.arange(-5, 5.001, 0.05), 2):
                v3 = np.interp(te + sh, tt, vv, left=np.nan, right=np.nan)
                ok = np.isfinite(v3) & okc
                e = np.sqrt(np.mean((v3[ok] - ve[ok]) ** 2))
                if best is None or e < best[1]: best = (sh, e, ok.sum())
            v0 = np.interp(te, tt, vv, left=np.nan, right=np.nan); ok = np.isfinite(v0) & okc
            e0 = np.sqrt(np.mean((v0[ok] - ve[ok]) ** 2))
            vx = s['src'] == 'vertex'; tv, Tv = s['t'][vx], s['v'][vx]; m = (tv >= te[okc][0]) & (tv <= te[okc][-1])
            ev = np.sqrt(np.mean((Tv[m] - np.interp(tv[m], te[okc], ve[okc])) ** 2))
            t_r = tcd(tt, vv, tsat_i + 10.0); t_e = tcd(te[okc], ve[okc], tsat_i + 10.0)
            L.append(f"   {tst:4s} {col[3:7]}   {e0:7.2f}   {ev:7.2f}                      {best[0]:+6.2f}                     {best[1]:6.2f}"
                     f"        {t_r:6.2f} / {t_e:6.2f}          {vv[0]:.1f} / {ve[okc][0]:.1f}")
    return '\n'.join(L)


TSAT_I = {'1b': 20.3, '3b': 21.4, '6b': 24.2, '7b': 20.3, '8b': 24.2, '12b': 22.9, '15b': 22.9, '16b': 21.4}  # Ellis 2027 Table 1


# ------------------------------------------------------------------------------------------------------------ outputs
SRC = ("# SOURCE: Rame, E., Hartwig, J.W., McQuillen, J.B., 'Flow visualization of liquid hydrogen line chilldown tests', AIAA 2014-1074, 52nd AIAA\n"
       "#   Aerospace Sciences Meeting, 2014, doi:10.2514/6.2014-1074; author version NASA NTRS 20140008545 (lit/raw/ntrs/20140008545.pdf), US Government work.\n"
       "# DATA AVAILABILITY: no numeric data published; values recovered EXACTLY from the vector figures (PDF path vertices), not traced from a raster.\n"
       "# RIG: NASA GRC SMiRF LH2 vertical-upflow line (same rig as data/grc_lh2_upflow/README.md): 0.5 in OD 304 SS tube, 2.26 m (89 in) long, sight glass at\n"
       "#   ~1.86 m; tank He-pressurized, liquid fed through the horizontal LAD outflow line; orifices limit LOW/MED flow. SD17/SD18/SD19/SD16 skin diodes\n"
       "#   (outer wall: SD17, SD18 on SS; SD19 on the Pyrex sight glass; SD16 on valve-2 body); SD23 = STREAM temperature just downstream of the sight glass;\n"
       "#   SD15 = sensor on the horizontal feed line upstream of the valves (Fig 1; reads ~23 K throughout, i.e. liquid in the feed line).\n"
       "#   Mass flow: liquid flow meter (FM) in the horizontal feed line upstream of the valve manifold (Fig 1).\n")


def write():
    R = run()
    os.makedirs(OUT, exist_ok=True)
    # raw vertices
    rows = []
    for k, r in R.items():
        for n, s in r['ser'].items():
            for i in range(len(s['t'])):
                rows.append((k, n, s['seq'], i, s['src'][i], round(s['x'][i], 4), round(s['y'][i], 4), round(s['t'][i], 4), round(s['v'][i], 5)))
    raw = pd.DataFrame(rows, columns=['panel', 'series', 'path_seqno', 'i', 'src', 'x_pt', 'y_pt', 't_s', 'value'])
    with open(OUT + 'rame2014_raw_vertices.csv', 'w') as f:
        f.write(SRC + "# FILE: every flattened path point of every digitized series, in drawing order. src='vertex' = end point of a PDF path segment (plotted\n"
                "#   sample); src='bezier' = interior point of a cubic Bezier segment evaluated at u=k/17, k=1..16 (drawn curve, not a sample).\n"
                "#   value is in the ORIGINAL axis unit named by the series (K, lb, lb/min). x_pt,y_pt = PDF page coordinates (pt, y down).\n"
                "# CALIBRATION: " + '; '.join(f"{k}: t = {r['cal']['x']['a']:.6f} + {r['cal']['x']['b']:.8f} x, "
                                              f"v = {r['cal']['y']['a']:.6f} + {r['cal']['y']['b']:.8f} y"
                                              + (f", mdot = {r['cal']['y2']['a']:.6f} + {r['cal']['y2']['b']:.8f} y" if 'y2' in r['cal'] else '')
                                              for k, r in R.items()) + "\n")
        raw.to_csv(f, index=False)
    g = np.round(np.arange(0, 440.0001, 0.1), 2)
    a, b, f3, f4 = R['fig5a']['ser'], R['fig5b']['ser'], R['fig3']['ser'], R['fig4']['ser']
    # 12b
    d = pd.DataFrame({'t_s': g})
    d['mdot_kg_s'] = np.round(on_grid(b['mdot12b_lb_min'], g) * LBMIN, 7)
    d['mass_cum_kg'] = np.round(on_grid(a['M12b_lb'], g) * LB, 5)
    gg = g <= 175
    d['mdot_fig3_kg_s'] = np.where(gg, np.round(on_grid(f3['mdot_lb_min'], g) * LBMIN, 7), np.nan)
    for c in ('Tw_SD17_K', 'Tw_SD18_K', 'T_SD23_K'):
        d[c] = np.where(gg, np.round(on_grid(f3[c], g), 3), np.nan)
    d = d[d.drop(columns='t_s').notna().any(axis=1)]
    chk = crosschecks(R)
    with open(OUT + 'rame2014_test12b_mdot.csv', 'w') as f:
        f.write(SRC + "# TEST: 12b (Fig 5 legend 'Trickle (test 12b)'): medium-flow continuous ('trickle') test; Ellis 2027 Table 1: tank 276 kPa, initial Psat 207 kPa,\n"
                "#   Tsat 22.9 K. Fig 3 ('a medium trickle flow test', test number not printed) is the same record as the Fig 5 trickle: its mdot equals\n"
                "#   Fig 5b black to 0.005 lb/min rms at zero time shift. CAUTION: Fig 3 SD17/SD18 do NOT reproduce test12b_LH2_upflow.csv (Sakowski Fig 37 '12b';\n"
                "#   13-14 K rms at the best shift, knees 4-6 s later); they lie closest to test16b_LH2_upflow.csv (LeClair 2025 '16b'; 4-6 K rms at +1.1 s).\n"
                "#   The test identity across sources is unresolved; see README_rame2014.md before using this mdot as the 12b BC.\n"
                "# TIME: t_s = figure elapsed time; Fig 3 origin = 'Time valve open 8:28:52.7 am'. Fig 5 and Fig 3 share the origin (best shift 0.0 s).\n"
                "# COLUMNS: mdot_kg_s = Fig 5b black (lb/min x 0.45359237/60), 0..~440 s; mass_cum_kg = Fig 5a black (lb x 0.45359237);\n"
                "#   mdot_fig3_kg_s, Tw_SD17_K, Tw_SD18_K (outer-wall skin diodes, SS), T_SD23_K (stream T after the sight glass) = Fig 3, 0..175 s.\n"
                "#   Uniform 0.1 s grid, linear interpolation between plotted vertices; NaN = outside the plotted span. Flow-meter reading (upstream, horizontal\n"
                "#   feed line), not the flow at the test-section inlet during the transient; mdot is ~0 before ~1 s and goes to 0 at shut-off (~385 s).\n"
                "# DIGITIZATION: analysis/digitize_rame2014.py (exact PDF vector vertices; Bezier runs sampled). Calibration residuals < 0.01 axis-unit; see README_rame2014.md.\n")
        d.to_csv(f, index=False, na_rep='NaN')
    # 35b
    e = pd.DataFrame({'t_s': g})
    e['mdot_kg_s'] = np.round(on_grid(b['mdot35b_lb_min'], g) * LBMIN, 7)
    e['mass_cum_kg'] = np.round(on_grid(a['M35b_lb'], g) * LB, 5)
    for c in ('T_SD15_K', 'T_SD16_K', 'T_SD19_K', 'T_SD23_K'):
        e[c] = np.round(on_grid(f4[c], g), 3)
    e = e[e.drop(columns='t_s').notna().any(axis=1)]
    with open(OUT + 'rame2014_test35b_pulse.csv', 'w') as f:
        f.write(SRC + "# TEST: 35b (Fig 5 legend 'Pulse (test 35b)'): medium-flow '3-3' PULSE test (3 s on, 3 s off). Fig 4 ('a medium flow 3-3 pulse test') is\n"
                "#   identified as 35b. DATABASE ONLY: pulse flow, outside notes/preregistration_blind2.md (not scored).\n"
                "# TIME: t_s = figure elapsed time (origin = valve opening per the paper's convention; Fig 4 tag '11:53:50' marks SD23 bottom-out).\n"
                "# COLUMNS: mdot_kg_s = Fig 5b red (flow meter; negative excursions to ~-0.3 lb/min during off-phases are as plotted); mass_cum_kg = Fig 5a red;\n"
                "#   T_SD15_K (feed line upstream of valves), T_SD16_K (valve-2 body skin diode), T_SD19_K (skin diode on the PYREX sight glass),\n"
                "#   T_SD23_K (stream T after the sight glass) = Fig 4. NO SS-wall sensor (SD17/SD18) is plotted for 35b.\n"
                "#   Uniform 0.1 s grid, linear interpolation between plotted vertices (plotted sample spacing ~0.8-1 s, so the 6 s pulses are resolved by ~7 points).\n"
                "# DIGITIZATION: analysis/digitize_rame2014.py (exact PDF vector vertices; Bezier runs sampled). See README_rame2014.md.\n")
        e.to_csv(f, index=False, na_rep='NaN')
    with open(OUT + 'rame2014_digitization_report.txt', 'w') as f:
        f.write(chk + '\n')
    overlays(R)
    print(chk)


def overlays(R):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    cols = ['#00e5ff', '#ff00ff', '#ffb000', '#7fff00']
    for tag, panels in (('12b', ['fig3', 'fig5a', 'fig5b']), ('35b', ['fig4', 'fig5a', 'fig5b'])):
        fig, axs = plt.subplots(1, 3, figsize=(21, 6))
        for ax, k in zip(axs, panels):
            r = R[k]; bx = fitz.Rect(*r['box']); dpi = 300; sc = dpi / 72
            pix = doc()[r['page'] - 1].get_pixmap(clip=bx, dpi=dpi)
            img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3]
            ax.imshow(img, alpha=0.5)
            cal = r['cal']
            for i, (n, s) in enumerate(r['ser'].items()):
                # back-project the written (resampled) series through the inverse calibration
                t, v = monotone(s['t'], s['v'])
                xs = (t - cal['x']['a']) / cal['x']['b']; ys = (v - cal[s['axis']]['a']) / cal[s['axis']]['b']
                ax.plot((xs - bx.x0) * sc, (ys - bx.y0) * sc, '-', lw=0.5, color='k', alpha=0.7)
                vv = s['src'] == 'vertex'
                ax.plot((s['x'][vv] - bx.x0) * sc, (s['y'][vv] - bx.y0) * sc, '.', ms=1.5, color=cols[i % 4], label=n)
            for tk in cal['x']['ticks']:
                ax.axvline((tk - bx.x0) * sc, color='c', lw=0.4, ymax=0.03)
            for tk in cal['y']['ticks']:
                ax.axhline((tk - bx.y0) * sc, color='c', lw=0.4, xmax=0.03)
            ax.set_title(r['what'], fontsize=8); ax.legend(fontsize=6, markerscale=5, loc='upper right'); ax.set_xticks([]); ax.set_yticks([])
        plt.tight_layout(); plt.savefig(OUT + f'qc_overlay_rame2014_{tag}.png', dpi=100); plt.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        print(crosschecks(run()))
