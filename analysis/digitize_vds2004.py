"""Raster digitization of Van Dresar & Siegwarth, 'Cryogenic transfer line chilldown' (CEC 2003), data set VDS-LOWRE
(notes/preregistration_blind2.md, section 2).

Published version (cite this): Van Dresar, N.T., Siegwarth, J.D., AIP Conf. Proc. 710, 308-315 (2004), doi:10.1063/1.1774697.
Values are taken from the open author preprint NASA NTRS 20040027865 (lit/raw/ntrs/20040027865.pdf; the preprint asks not to be cited
without the authors' permission, so the published AIP version is cited). The preprint is an image-only scan: every page is a 600-dpi
CCITT bilevel bitmap, so the figures are digitized from the raster (no vector data exist).

Figures:
  Fig 2 (page 4)  wall temperature histories, LH2 at 0.74 cm3/s: preheater inlet (solid), test-section inlet (short dash), test section
                  (long-short dash); linear axes 0-25 min, 0-300 K.
  Fig 3 (page 5)  chilldown time [min] vs inlet volumetric flowrate [cm3/s], log-log; LN2 open diamonds, LH2 filled circles.
  Fig 4 (page 5)  consumed liquid volume [cm3] vs flowrate, log-log; same symbols.
  Fig 5 (page 7)  LN2 consumed volume (filled circles) vs flowrate, with model curves (not digitized).
  Fig 6 (page 7)  LH2 consumed volume (filled circles) vs flowrate, with model curves (not digitized).

Method:
  * page rendered at the scan's native 600 dpi (PyMuPDF, grey, threshold 128); the plot frame = the longest ink rows/columns;
  * axes: tick marks found as ink runs perpendicular to the frame (minor/major by length); linear axes fitted by least squares to all
    ticks; log axes calibrated piecewise-linearly in log10 between the major (decade) ticks and frame edges (the scan/plot decade
    spacing is uneven by up to 5 %, so one global log fit would leave ~6 px residuals); minor-tick residuals are reported;
  * markers: template matching (FFT correlation) with templates cut from the figure's own legend glyphs (Figs 3/4) or from an isolated
    marker (Figs 5/6); score = stroke coverage - 0.5 x interior ink - 0.5 x ink in a 5-px annulus; non-maximum suppression; markers
    hidden by overlapping symbols are recovered from the paired figure (Fig 3 <-> Fig 4 through V = Q t, which is how the authors
    computed V) and flagged;
  * Fig 2 curves: per image column, ink runs outside the legend box are assigned to the three curves by continuity tracking with the
    physical ordering T_test_section >= T_TS_inlet >= T_preheater_inlet (downstream stations cool later); dash gaps are bridged
    linearly (flagged).

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_vds2004.py write | check
PyMuPDF is required and is not part of requirements-v050.txt (see data/vds2004_lowre/README.md).
"""
import os, sys, warnings
import numpy as np, pandas as pd
from scipy import ndimage as ndi
from scipy.signal import fftconvolve
warnings.filterwarnings('ignore')
try:
    import pymupdf as fitz
except ImportError:
    import fitz

PDF = 'lit/raw/ntrs/20040027865.pdf'
OUT = 'data/vds2004_lowre/'
DPI = 600

FIGS = {
    'fig2': dict(page=4, clip=(150, 30, 480, 240), xs='lin', ys='lin', xlim=(0, 25), ylim=(0, 300), xstep=1, ystep=10,
                 xmajor=5, ymajor=50),
    'fig3': dict(page=5, clip=(60, 30, 280, 210), xs='log', ys='log', xlim=(-2, 2), ylim=(0, 3)),
    # Fig 4 y axis: labelled 10^3 and 10^4 only; the bottom frame edge is 4x10^2 (13 minor ticks = 5..9x10^2 and 2..9x10^3; checked)
    'fig4': dict(page=5, clip=(310, 30, 520, 210), xs='log', ys='log', xlim=(-2, 2), ylim=(float(np.log10(400)), 4)),
    'fig5': dict(page=7, clip=(60, 510, 280, 690), xs='log', ys='log', xlim=(-2, 2), ylim=(2, 4)),
    'fig6': dict(page=7, clip=(310, 510, 520, 690), xs='log', ys='log', xlim=(-1, 2), ylim=(2, 4)),
}
# template glyphs (centre, in 600-dpi clip pixels): legend markers of Figs 3/4; an isolated marker of Figs 5/6
TEMPLATES = {'fig3': dict(LN2=(1180, 387.5), LH2=(1180.5, 512.5)), 'fig4': dict(LN2=(1023.5, 328), LH2=(1024.5, 452.5)),
             'fig5': dict(LN2=(641, 834)), 'fig6': dict(LH2=(699, 770.5))}
NMS_FRAC = 0.40         # non-maximum suppression radius / glyph size

_DOC = {}


def doc():
    if 'd' not in _DOC:
        _DOC['d'] = fitz.open(PDF)
    return _DOC['d']


def ink(pno, clip):
    pix = doc()[pno - 1].get_pixmap(dpi=DPI, clip=fitz.Rect(*clip), colorspace=fitz.csGRAY)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w) < 128


def longest(v):
    best = cur = 0
    for b in v:
        cur = cur + 1 if b else 0
        best = max(best, cur)
    return best


def frame(a):
    rl = np.array([longest(r) for r in a]); cl = np.array([longest(c) for c in a.T])
    R = np.where(rl > 0.6 * rl.max())[0]; C = np.where(cl > 0.6 * cl.max())[0]
    sp = lambda I: [(x[0], x[-1]) for x in np.split(I, np.where(np.diff(I) > 3)[0] + 1)]
    R, C = sp(R), sp(C)
    return dict(top=R[0], bot=R[-1], left=C[0], right=C[-1])   # (first, last) pixel rows/cols of each frame line


def tick_runs(lens, off, minlen=12):
    lab, n = ndi.label(lens >= minlen)
    out = []
    for k in range(1, n + 1):
        idx = np.where(lab == k)[0]
        L = lens[idx].max()
        core = idx[lens[idx] >= 0.75 * L]           # the long part only (separates a major tick merged with a neighbour)
        out.append(dict(pos=off + core.mean(), len=int(L), width=len(idx)))
    return out


def ticks(a, F, L=70):
    y0, y1 = F['top'][1] + 1, F['bot'][0]          # inner edges
    x0, x1 = F['left'][1] + 1, F['right'][0]
    # bottom axis: ink run length upward from the inner edge of the bottom frame line
    strip = a[y1 - L:y1, x0 + 10:x1 - 10][::-1]
    lens = np.array([longest_prefix(strip[:, j]) for j in range(strip.shape[1])])
    bot = tick_runs(lens, x0 + 10)
    strip = a[y0 + 10:y1 - 10, x0:x0 + L]
    lens = np.array([longest_prefix(strip[i]) for i in range(strip.shape[0])])
    left = tick_runs(lens, y0 + 10)
    strip = a[y0:y0 + L, x0 + 10:x1 - 10]
    lens = np.array([longest_prefix(strip[:, j]) for j in range(strip.shape[1])])
    top = tick_runs(lens, x0 + 10)
    strip = a[y0 + 10:y1 - 10, x1 - L:x1][:, ::-1]
    lens = np.array([longest_prefix(strip[i]) for i in range(strip.shape[0])])
    right = tick_runs(lens, y0 + 10)
    return dict(bottom=bot, left=left, top=top, right=right)


def longest_prefix(v):
    n = 0
    while n < len(v) and v[n]:
        n += 1
    return n


def cal_axis(tk, e0, e1, kind, lim, step=None, major=None):
    """returns (forward f(px)->value or log10 value, inverse, report dict). e0,e1 = frame-edge centres at lim[0], lim[1]."""
    pos = np.array([t['pos'] for t in tk]); ln = np.array([t['len'] for t in tk])
    big = ln >= 0.75 * ln.max()
    if kind == 'lin':
        # ticks are in ascending pixel order; for the y axis (pixel down) the values decrease
        vals = np.arange(lim[0] + step, lim[1] - step / 2, step)
        if e0 > e1: vals = vals[::-1]
        assert len(vals) == len(pos), (len(vals), len(pos))
        ismaj = np.isclose(np.mod(vals, major), 0) | np.isclose(np.mod(vals, major), major)
        assert (ismaj == big).all(), 'major-tick pattern mismatch'
        b, a = np.polyfit(pos, vals, 1)
        res = vals - (a + b * pos)
        f = lambda p: a + b * np.asarray(p, float)
        g = lambda v: (np.asarray(v, float) - a) / b
        return f, g, dict(n=len(pos), resid_max=float(np.abs(res).max()), resid_rms=float(np.sqrt(np.mean(res ** 2))), scale=abs(b), a=a, b=b)
    # log axis (values in log10): anchors = the two frame edges (lim) + the major (decade) ticks strictly inside
    inner = np.arange(np.floor(lim[0]) + 1, np.ceil(lim[1] - 1e-9))
    mp = np.sort(pos[big])
    assert len(mp) == len(inner), (len(mp), inner)
    if e0 < e1:
        ap = np.concatenate([[e0], mp, [e1]]); av = np.concatenate([[lim[0]], inner, [lim[1]]])
    else:                                             # y axis: pixel increases downward, value decreases
        ap = np.concatenate([[e1], mp, [e0]]); av = np.concatenate([[lim[1]], inner[::-1], [lim[0]]])
    f = lambda p: np.interp(np.asarray(p, float), ap, av)
    o = np.argsort(av)
    g = lambda v: np.interp(np.asarray(v, float), av[o], ap[o])
    # minor ticks: nearest m*10^n inside the axis range; report pixel residuals of the piecewise calibration
    allv = np.log10(np.array([m * 10.0 ** n for n in range(int(np.floor(lim[0])) - 1, int(np.ceil(lim[1])) + 1) for m in range(2, 10)]))
    allv = allv[(allv > lim[0] + 1e-6) & (allv < lim[1] - 1e-6)]
    mv = f(pos[~big]); k = np.abs(mv[:, None] - allv[None, :]).argmin(1)
    res_px = pos[~big] - g(allv[k])
    spacing = np.abs(np.diff(ap))
    dpx = float(np.median(spacing[1:-1])) if len(spacing) > 2 else float(np.abs(ap[-1] - ap[0]) / (lim[1] - lim[0]))
    return f, g, dict(n=len(pos), n_minor=int((~big).sum()), n_minor_expected=len(allv), minor_resid_px_max=float(np.abs(res_px).max()),
                      minor_resid_px_rms=float(np.sqrt(np.mean(res_px ** 2))), anchor_px=[round(float(s), 1) for s in ap],
                      anchor_val=[round(float(v), 4) for v in av], minor_resid_dec_rms=float(np.sqrt(np.mean((res_px / dpx) ** 2))),
                      minor_resid_dec_max=float(np.abs(res_px).max() / dpx))


def calibrate(name):
    P = FIGS[name]
    a = ink(P['page'], P['clip'])
    F = frame(a)
    T = ticks(a, F)
    ex = lambda e: (e[0] + e[1]) / 2
    fx, gx, rx = cal_axis(T['bottom'], ex(F['left']), ex(F['right']), P['xs'], P['xlim'], P.get('xstep'), P.get('xmajor'))
    fy, gy, ry = cal_axis(T['left'], ex(F['bot']), ex(F['top']), P['ys'], P['ylim'], P.get('ystep'), P.get('ymajor'))
    # skew: same ticks on the top and right axes
    tb = np.array([t['pos'] for t in T['bottom']]); tt = np.array([t['pos'] for t in T['top']])
    tl = np.array([t['pos'] for t in T['left']]); tr = np.array([t['pos'] for t in T['right']])
    sk = {}
    if len(tb) == len(tt): sk['top_minus_bottom_px'] = float(np.max(np.abs(tt - tb)))
    if len(tl) == len(tr): sk['right_minus_left_px'] = float(np.max(np.abs(tr - tl)))
    return dict(a=a, F=F, T=T, fx=fx, gx=gx, fy=fy, gy=gy, rx=rx, ry=ry, skew=sk)


# ------------------------------------------------------------------------------------------------ markers
def glyph(a, cx, cy, half=40):
    y0, x0 = int(cy - half), int(cx - half)
    w = a[y0:y0 + 2 * half, x0:x0 + 2 * half]
    lab, n = ndi.label(w)
    k = lab[half, half] if lab[half, half] else np.bincount(lab.ravel())[1:].argmax() + 1
    g = lab == k
    ys, xs = np.where(g)
    return g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def template(g, ring=5):
    full = ndi.binary_fill_holes(g)
    P = ring + 2
    S = np.pad(g, P).astype(float); I = np.pad(full & ~g, P).astype(float); fp = np.pad(full, P)
    A = (ndi.binary_dilation(fp, iterations=ring) & ~ndi.binary_dilation(fp, iterations=1)).astype(float)
    return S, I, A


def score_map(m, T):
    S, I, A = T
    af = m.astype(float)
    c = lambda K: fftconvolve(af, K[::-1, ::-1], mode='same') / K.sum()
    sc = c(S) - 0.5 * c(A)
    if I.sum() > 0: sc = sc - 0.5 * c(I)
    return sc


def detect(name, C):
    a, F = C['a'], C['F']
    m = a.copy()
    m[:F['top'][1] + 9] = 0; m[F['bot'][0] - 8:] = 0; m[:, :F['left'][1] + 9] = 0; m[:, F['right'][0] - 8:] = 0
    out = {}
    for fl, (cx, cy) in TEMPLATES[name].items():
        g = glyph(a, cx, cy)
        sc = score_map(m, template(g))
        r = int(NMS_FRAC * max(g.shape))
        mx = ndi.maximum_filter(sc, size=2 * r + 1)
        ys, xs = np.where((sc == mx) & (sc > 0.45))
        L = []
        for x, y in zip(xs, ys):
            if np.hypot(x - cx, y - cy) < 5 and name in ('fig3', 'fig4'):
                continue                                   # the legend glyph itself
            L.append(dict(x=float(x), y=float(y), score=float(sc[y, x])))
        out[fl] = dict(cands=sorted(L, key=lambda d: d['x']), sc=sc, size=g.shape, fill=float(g.mean()))
    return out


# ------------------------------------------------------------------------------------------------ Fig 2 curves
CURVES2 = ['T_ts_K', 'T_tsi_K', 'T_pre_K']          # ordered top (warmest) to bottom: test section, TS inlet, preheater inlet
LABEL2 = dict(T_ts_K='test section (long-short dash)', T_tsi_K='test-section inlet (short dash)', T_pre_K='preheater inlet (solid)')


def legend_box(a, F):
    """the legend rectangle inside the frame: long horizontal ink rows other than the frame lines"""
    x0, x1 = F['left'][1] + 1, F['right'][0]
    y0, y1 = F['top'][1] + 1, F['bot'][0]
    yh = y0 + int(0.6 * (y1 - y0))                  # the legend sits in the upper part; the low-T plateaus are long rows too
    sub = a[y0 + 15:yh, x0 + 15:x1 - 15]
    rl = np.array([longest(r) for r in sub])
    R = np.where(rl > 0.3 * (x1 - x0))[0]
    g = np.split(R, np.where(np.diff(R) > 3)[0] + 1)
    assert len(g) == 2, len(g)
    top, bot = g[0][0] + y0 + 15, g[1][-1] + y0 + 15
    row = a[top + 2]
    xs = np.where(row[x0 + 15:x1 - 15])[0] + x0 + 15
    return (int(xs.min()) - 6, int(top) - 6, int(xs.max()) + 6, int(bot) + 6)


def runs_in_col(col, y0, y1):
    v = col[y0:y1]
    d = np.diff(np.concatenate([[0], v.astype(int), [0]]))
    s = np.where(d == 1)[0]; e = np.where(d == -1)[0]
    return [(y0 + a, y0 + b - 1) for a, b in zip(s, e)]


def track_fig2(C, lw=9):
    """Column-wise assignment. The preheater-inlet curve (solid, coldest) is always the lowest ink run of a column. The remaining
    runs belong to the two dashed curves with T_ts >= T_tsi (pixel row ts <= tsi): two runs -> top = test section, bottom = TS inlet;
    one run -> the curve whose value interpolated from the unambiguous columns is nearer (two passes). Where the falling test-section
    curve merges with the preheater plateau (one long run), the plateau line (bottom lw px) is the preheater and the rest the test
    section."""
    a, F = C['a'], C['F']
    lb = legend_box(a, F)
    y0, y1 = F['top'][1] + 60, F['bot'][0] - 4      # below the top tick band (curves stay below 270 K = row ~300)
    m = a.copy()
    m[lb[1]:lb[3] + 1, lb[0]:lb[2] + 1] = False
    for t in C['T']['left']:
        p = int(round(t['pos'])); m[p - 6:p + 7, :F['left'][1] + 60] = False
    for t in C['T']['right']:
        p = int(round(t['pos'])); m[p - 6:p + 7, F['right'][0] - 60:] = False
    for t in C['T']['bottom']:
        p = int(round(t['pos'])); m[F['bot'][0] - 60:, p - 6:p + 7] = False
    m[:, F['right'][0] - 62:] = False
    m[F['bot'][0] - 8:, :] = False
    xs = range(F['left'][1] + 30, F['right'][0] - 62)
    pre, up = {}, {}
    plateau = None
    for x in xs:
        R = [r for r in runs_in_col(m[:, x], y0, y1) if r[1] - r[0] >= 3]
        if not R:
            continue
        lo = R[-1]
        if plateau is not None and lo[1] - lo[0] > 2.5 * lw and abs(lo[1] - plateau) < lw:
            pre[x] = (lo[1] - lw / 2, 'plateau-split')
            R = R[:-1] + [(lo[0], lo[1] - lw - 2)]
        else:
            pre[x] = ((lo[0] + lo[1]) / 2, 'run')
            R = R[:-1]
            # the preheater has reached its plateau once its run is thin and the curve has been flat for a while
            if plateau is None and lo[1] - lo[0] <= 1.5 * lw and x > 600 and abs(pre.get(x - 40, (0,))[0] - pre[x][0]) < 3:
                plateau = lo[1]
        up[x] = R
    ts, tsi = {}, {}

    # sequential, left to right; prediction = linear fit of the curve's last 15 points within 100 px; a curve with no point for
    # > 100 px has ended (the TS-inlet record ends at ~18 min). Two runs -> ordered (top = test section) unless the TS-inlet curve
    # has ended or neither run is near it (then both pieces belong to the steep test-section drop: union midpoint).
    def predict(D, x):
        k = [i for i in sorted(D) if x - 100 <= i < x][-15:]
        if not k: return None
        if len(k) < 3 or k[-1] - k[0] < 5: return D[k[-1]][0]
        b, a0 = np.polyfit(k, [D[i][0] for i in k], 1)
        return a0 + b * x
    for x in sorted(up):
        R = up[x]
        if not R:
            continue
        pt, pi = predict(ts, x), predict(tsi, x)
        if not ts and not tsi and len(R) == 2:
            ts[x] = ((R[0][0] + R[0][1]) / 2, 'pair'); tsi[x] = ((R[1][0] + R[1][1]) / 2, 'pair'); continue
        if len(R) >= 2:
            yb = (R[-1][0] + R[-1][1]) / 2
            if pi is not None and abs(yb - pi) < 60:
                ts[x] = ((R[0][0] + R[0][1]) / 2, 'pair'); tsi[x] = (yb, 'pair')
            else:
                ts[x] = ((R[0][0] + R[-1][1]) / 2, 'union')
            continue
        y = (R[0][0] + R[0][1]) / 2
        dt = abs(pt - y) if pt is not None else np.inf
        di = abs(pi - y) if pi is not None else np.inf
        if min(dt, di) > 60:
            continue
        (ts if dt <= di else tsi)[x] = (y, 'single')
    # after its final drop the test-section curve lies on the preheater plateau line (indistinguishable): continue it on the
    # plateau to the end of the plotted record, flagged
    xl = max(ts)
    yp = np.array([pre[x][0] for x in sorted(pre)])
    plateau = float(np.median(yp[yp > C['gy'](40.0)])) if (yp > C['gy'](40.0)).sum() > 50 else None
    if plateau is not None and abs(ts[xl][0] - plateau) < 6 * lw:
        for x in sorted(pre):
            if x > xl and pre[x][1] in ('run', 'plateau-split') and abs(pre[x][0] - plateau) < lw:
                ts[x] = (pre[x][0], 'on-plateau')
    out = {}
    for c, D in (('T_ts_K', ts), ('T_tsi_K', tsi), ('T_pre_K', pre)):
        k = np.array(sorted(D)); y = np.array([D[i][0] for i in k]); how = np.array([D[i][1] for i in k])
        out[c] = dict(x=k.astype(float), y=y, how=how, t=C['fx'](k), T=C['fy'](y))
    return out, lb


# ------------------------------------------------------------------------------------------------ marker tables and test matching
# minimum template scores (per figure, per template). Diamonds partly covered by a circle or by a second diamond score 0.54-0.69;
# every candidate above these values was checked on the QC overlay to be a real marker (none is a line crossing or a label).
SCORE_MIN = {('fig3', 'LN2'): 0.65, ('fig3', 'LH2'): 0.70, ('fig4', 'LN2'): 0.50, ('fig4', 'LH2'): 0.70,
             ('fig5', 'LN2'): 0.80, ('fig6', 'LH2'): 0.80}


def markers(name, C):
    """detections above threshold, converted to data; a location detected by both templates keeps the higher-scoring one"""
    D = detect(name, C)
    rows = []
    for fl, d in D.items():
        for c in d['cands']:
            rows.append(dict(fig=name, template=fl, x_px=c['x'], y_px=c['y'], score=c['score']))
    keep = []
    for r in sorted(rows, key=lambda r: -r['score']):
        if r['score'] < SCORE_MIN[(name, r['template'])]:
            continue
        if any(np.hypot(r['x_px'] - k['x_px'], r['y_px'] - k['y_px']) < 20 for k in keep):
            continue
        keep.append(r)
    for r in keep:
        r['Q_cm3_s'] = float(10 ** C['fx'](r['x_px'])); r['value'] = float(10 ** C['fy'](r['y_px']))
    return sorted(keep, key=lambda r: (r['template'], r['x_px'])), D


def match_tests(M):
    """M: dict fig -> marker list. Returns one row per identified test."""
    lq = lambda r: np.log10(r['Q_cm3_s'])
    near = lambda r, ref: int(np.argmin([abs(lq(r) - lq(q)) for q in ref]))
    tests = []
    # LH2: Fig 6 is clean (5 isolated markers); pair Fig 4 / Fig 3 circles by nearest Q
    f6 = [r for r in M['fig6']]
    f4h = [r for r in M['fig4'] if r['template'] == 'LH2']; f3h = [r for r in M['fig3'] if r['template'] == 'LH2']
    for i, r6 in enumerate(f6):
        g4 = [r for r in f4h if near(r, f6) == i]; g3 = [r for r in f3h if near(r, f6) == i]
        V4 = g4[0]['value'] if len(g4) == 1 else np.nan
        Q4 = g4[0]['Q_cm3_s'] if len(g4) == 1 else np.nan
        tV = r6['value'] / (60 * r6['Q_cm3_s'])
        # several LH2-template hits at one Q in Fig 3 (circle over a diamond -> black blob): take the one nearest V/(60Q)
        g3s = sorted(g3, key=lambda r: abs(np.log10(r['value'] / tV)))
        r3 = g3s[0] if g3s else None
        tests.append(dict(fluid='LH2', Q_fig6=r6['Q_cm3_s'], Q_fig4=Q4, Q_fig3=r3['Q_cm3_s'] if r3 else np.nan,
                          V_fig6_cm3=r6['value'], V_fig4_cm3=V4, V_fig5_cm3=np.nan,
                          tcd_fig3_min=r3['value'] if r3 else np.nan, n_fig3_hits=len(g3), n_fig4=len(g4),
                          note=('extra Fig 3 LH2-template hit(s) at this Q rejected (blob of circle over diamond(s))' if len(g3) > 1 else '')))
    # LN2: Fig 5 gives one marker per flow rate; Fig 4 diamonds (1 or 2 per flow rate) are the tests
    f5 = M['fig5']
    f4n = [r for r in M['fig4'] if r['template'] == 'LN2']; f3n = [r for r in M['fig3'] if r['template'] == 'LN2']
    for i, r5 in enumerate(f5):
        g4 = sorted([r for r in f4n if near(r, f5) == i], key=lambda r: r['value'])
        g3 = sorted([r for r in f3n if near(r, f5) == i], key=lambda r: r['value'])
        V4 = [r['value'] for r in g4]
        hidden = None
        if len(g4) == 1 and abs(np.log10(r5['value'] / V4[0])) > 0.02:
            # Fig 5 shows the MEAN of repeated tests (verified where both repeats are visible in Fig 4): a second test is hidden in Fig 4
            hidden = 2 * r5['value'] - V4[0]
        Vs = V4 + ([hidden] if hidden is not None else [])
        for j, V in enumerate(sorted(Vs)):
            src = 'Fig 4 diamond' if V in V4 else 'INFERRED: 2 x Fig5 - Fig4 (hidden in Fig 4 under the LH2 circle)'
            Q4 = g4[0]['Q_cm3_s'] if g4 else np.nan
            tV = V / (60 * (Q4 if np.isfinite(Q4) else r5['Q_cm3_s']))
            # Fig 3 diamond: the one nearest tV, used only if it agrees within 10 % and is not shared with another test of this group
            c3 = sorted(g3, key=lambda r: abs(np.log10(r['value'] / tV)))
            r3 = c3[0] if c3 and abs(np.log10(c3[0]['value'] / tV)) < np.log10(1.10) else None
            tests.append(dict(fluid='LN2', Q_fig5=r5['Q_cm3_s'], Q_fig4=Q4, Q_fig3=r3['Q_cm3_s'] if r3 else np.nan,
                              V_fig4_cm3=V, V_fig5_cm3=r5['value'], V_fig6_cm3=np.nan, V_source=src,
                              tcd_fig3_min=r3['value'] if r3 else np.nan, n_fig3_hits=len(g3), n_fig4=len(g4), _r3=id(r3) if r3 else None))
    # a Fig 3 diamond may serve only one test: keep it for the test whose t_V is nearest
    from collections import defaultdict
    use = defaultdict(list)
    for k, t in enumerate(tests):
        if t.get('_r3'): use[t['_r3']].append(k)
    for rid, ks in use.items():
        if len(ks) > 1:
            tv = [tests[k]['V_fig4_cm3'] / (60 * tests[k]['Q_fig4']) for k in ks]
            best = ks[int(np.argmin([abs(np.log10(tests[k]['tcd_fig3_min'] / v)) for k, v in zip(ks, tv)]))]
            for k in ks:
                if k != best: tests[k]['tcd_fig3_min'] = np.nan; tests[k]['Q_fig3'] = np.nan
    for t in tests: t.pop('_r3', None)
    return tests


# ------------------------------------------------------------------------------------------------ outputs
TEXT_Q = {'LN2': [0.049, 0.074, 0.12, 0.74, 2.5, 14.8], 'LH2': [0.124, 0.25, 0.74, 2.5, 7.4, 14.8]}   # flowrates named in the text (pp. 3-6)
CM3_PER_REV = 247.0   # bellows calibration, Van Dresar & Siegwarth NASA/TP-2001-210380 p. 8 (Daney): 247 cm3 per drive-screw revolution


def tsat(fluid, P_kPa):
    from CoolProp.CoolProp import PropsSI
    return PropsSI('T', 'P', P_kPa * 1e3, 'Q', 0, {'LN2': 'Nitrogen', 'LH2': 'Hydrogen'}[fluid])


def run():
    C = {k: calibrate(k) for k in FIGS}
    M, D = {}, {}
    for k in ('fig3', 'fig4', 'fig5', 'fig6'):
        M[k], D[k] = markers(k, C[k])
    T = pd.DataFrame(match_tests(M))
    T['Q_cm3_s'] = np.where(T['fluid'] == 'LH2', T['Q_fig6'], T['Q_fig5'])     # Figs 5/6 have the cleanest scan (tick residuals <= 2.7 px)
    V = np.where(T['fluid'] == 'LH2', T['V_fig6_cm3'], T['V_fig4_cm3'])          # LH2: Fig 6; LN2: individual tests only in Fig 4
    T['V_cm3'] = V
    T['tcd_from_V_min'] = V / (60 * T['Q_cm3_s'])
    T['tcd_min'] = np.where(np.isfinite(T['tcd_fig3_min']), T['tcd_fig3_min'], T['tcd_from_V_min'])
    T['tcd_source'] = np.where(np.isfinite(T['tcd_fig3_min']), 'Fig 3 marker',
                               'V/(60 Q): Fig 3 marker hidden by overlapping symbols')
    T['speed_rps_if_247cm3_per_rev'] = T['Q_cm3_s'] / CM3_PER_REV
    tq = []
    for f, q in zip(T['fluid'], T['Q_cm3_s']):
        c = [x for x in TEXT_Q[f] if abs(np.log10(x / q)) < 0.03]
        tq.append(c[0] if c else np.nan)
    T['Q_text_cm3_s'] = tq
    T = T.sort_values(['fluid', 'Q_cm3_s', 'V_cm3'], kind='stable').reset_index(drop=True)
    T.insert(0, 'test', [f"{f}_{i + 1:02d}" for f, i in zip(T['fluid'], T.groupby('fluid').cumcount())])
    c2, lb = track_fig2(C['fig2'])
    return dict(C=C, M=M, D=D, T=T, c2=c2, lb=lb)


def crosschecks(R):
    L = []
    for k, c in R['C'].items():
        L.append(f"{k}: frame {dict((a, tuple(int(v) for v in b)) for a, b in c['F'].items())}; skew top-bottom/right-left tick offsets {c['skew']}")
        for ax in ('rx', 'ry'):
            r = c[ax]
            if 'resid_max' in r:
                L.append(f"   {ax[1]} (linear): {r['n']} ticks, LSQ residual max {r['resid_max']:.3f}, rms {r['resid_rms']:.3f} (axis units), scale {r['scale']:.4f}/px")
            else:
                L.append(f"   {ax[1]} (log, piecewise between anchors {r['anchor_val']} at px {r['anchor_px']}): {r['n_minor']}/{r['n_minor_expected']} minor ticks found;"
                         f" minor-tick residual rms {r['minor_resid_px_rms']:.1f} px = {r['minor_resid_dec_rms']:.4f} dec ({100 * (10 ** r['minor_resid_dec_rms'] - 1):.1f} %),"
                         f" max {r['minor_resid_px_max']:.1f} px = {100 * (10 ** r['minor_resid_dec_max'] - 1):.1f} %")
    T = R['T']
    L.append("markers kept (fig, template, x_px, y_px, score, Q, value):")
    for k, m in R['M'].items():
        for r in m:
            L.append(f"   {k} {r['template']} {r['x_px']:6.0f} {r['y_px']:6.0f} {r['score']:.3f}  Q={r['Q_cm3_s']:.4g}  v={r['value']:.4g}")
    # (1) Q of the same test in different figures
    for a, b in (('Q_fig3', 'Q_cm3_s'), ('Q_fig4', 'Q_cm3_s')):
        d = np.log10(T[a] / T[b]); d = d[np.isfinite(d)]
        L.append(f"CHECK Q {a} vs Figs 5/6: mean {100 * (10 ** d.mean() - 1):+.1f} %, rms {100 * (10 ** np.sqrt(np.mean(d ** 2)) - 1):.1f} %, max {100 * (10 ** np.abs(d).max() - 1):.1f} % (n={len(d)})")
    # (2) Fig 3 t vs V/(60 Q) (the authors computed V = Q t)
    d = np.log10(T['tcd_fig3_min'] / T['tcd_from_V_min']); ok = np.isfinite(d)
    for f in ('LH2', 'LN2'):
        dd = d[ok & (T['fluid'] == f)]
        L.append(f"CHECK {f} Fig 3 t_cd vs V/(60Q): mean {100 * (10 ** dd.mean() - 1):+.1f} %, rms {100 * (10 ** np.sqrt(np.mean(dd ** 2)) - 1):.1f} %, max {100 * (10 ** np.abs(dd).max() - 1):.1f} % (n={len(dd)})")
    # (3) LH2 Fig 4 vs Fig 6 (same data replotted)
    d = np.log10(T['V_fig4_cm3'] / T['V_fig6_cm3'])[T['fluid'] == 'LH2']
    L.append(f"CHECK LH2 V Fig 4 vs Fig 6: mean {100 * (10 ** d.mean() - 1):+.1f} %, max {100 * (10 ** np.abs(d).max() - 1):.1f} %")
    # (4) LN2 Fig 5 = mean of the Fig 4 repeats
    g = T[T['fluid'] == 'LN2'].groupby('Q_fig5')
    for q, gg in g:
        vis = gg[gg['V_source'] == 'Fig 4 diamond']['V_fig4_cm3']
        L.append(f"   LN2 Q={q:.3f}: Fig 4 tests {', '.join(f'{v:.0f}' for v in gg['V_fig4_cm3'])} ({len(vis)} visible) -> mean {gg['V_fig4_cm3'].mean():.0f}; Fig 5 {gg['V_fig5_cm3'].iloc[0]:.0f}"
                 f" ({100 * (gg['V_fig5_cm3'].iloc[0] / vis.mean() - 1):+.1f} % vs mean of visible)")
    L.append(f"COUNT: LN2 tests identified {int((T['fluid'] == 'LN2').sum())} (text: 16); LH2 chilldown points {int((T['fluid'] == 'LH2').sum())} (text: 6 tests, the"
             " 0.124 cm3/s test did not chill down and has no point)")
    # (5) Fig 2 vs Fig 3 (LH2 0.74 cm3/s)
    c2 = R['c2']
    ts = c2['T_ts_K']; Ti = ts['T'][0]
    for P in (80.0, 82.5, 85.0):
        Ts = tsat('LH2', P); thr = Ts + 0.01 * (Ti - Ts)
        k = np.where(ts['T'] < thr)[0]
        k10 = np.where(ts['T'] < Ts + 10)[0]
        L.append(f"CHECK Fig 2 test section (LH2 0.74): Tsat(n-H2, {P} kPa) = {Ts:.2f} K; author criterion Tsat + 1%(Ti - Tsat) = {thr:.2f} K first reached at"
                 f" {ts['t'][k[0]] if len(k) else np.nan:.2f} min; protocol T < Tsat+10 K at {ts['t'][k10[0]]:.2f} min; Fig 3 t_cd (0.74 LH2) = "
                 f"{T[(T['fluid'] == 'LH2') & (abs(np.log10(T['Q_cm3_s'] / 0.74)) < 0.03)]['tcd_min'].iloc[0]:.2f} min")
    for c in CURVES2:
        o = c2[c]
        L.append(f"   Fig 2 {c}: {len(o['t'])} columns, t {o['t'][0]:.2f}..{o['t'][-1]:.2f} min, T0 {o['T'][0]:.1f} K, Tend {o['T'][-1]:.1f} K,"
                 f" assignment {dict((h, int((o['how'] == h).sum())) for h in sorted(set(o['how'])))}; max column gap {np.diff(o['t']).max() * 60:.1f} s")
    return '\n'.join(L)


SRC = ("# SOURCE: Van Dresar, N.T., Siegwarth, J.D., 'Cryogenic transfer line chilldown', Advances in Cryogenic Engineering: Trans. CEC (Anchorage 2003),\n"
       "#   AIP Conf. Proc. 710, 308-315 (2004), doi:10.1063/1.1774697 (cite this). VALUES FROM the author preprint NASA NTRS 20040027865\n"
       "#   (lit/raw/ntrs/20040027865.pdf, image-only 600-dpi scan; the preprint is 'not to be cited without permission of the author').\n"
       "# DATA AVAILABILITY: no numeric data published; raster digitization (analysis/digitize_vds2004.py), see data/vds2004_lowre/README.md.\n")


def write():
    R = run()
    os.makedirs(OUT, exist_ok=True)
    chk = crosschecks(R)
    T = R['T']
    cols = ['test', 'fluid', 'Q_cm3_s', 'Q_text_cm3_s', 'tcd_min', 'tcd_source', 'V_cm3', 'tcd_fig3_min', 'tcd_from_V_min',
            'Q_fig3', 'Q_fig4', 'Q_fig5', 'Q_fig6', 'V_fig4_cm3', 'V_fig5_cm3', 'V_fig6_cm3', 'V_source', 'speed_rps_if_247cm3_per_rev']
    out = T[cols].copy()
    out['tcd_s'] = out['tcd_min'] * 60
    out = out.rename(columns={'Q_fig3': 'Q_fig3_cm3_s', 'Q_fig4': 'Q_fig4_cm3_s', 'Q_fig5': 'Q_fig5_cm3_s', 'Q_fig6': 'Q_fig6_cm3_s'})
    nc = pd.DataFrame([dict(test='LH2_00', fluid='LH2', Q_cm3_s=0.124, Q_text_cm3_s=0.124, tcd_min=np.nan, tcd_s=np.nan,
                            tcd_source="NOT ACHIEVED (text p. 4): 'chilldown could not be attained throughout the apparatus'; exiting flow superheated vapor;"
                                       " final steady test-section T = Tsat + 30 K. No marker plotted (Figs 3, 4 dotted curves diverge near 0.12).")])
    out = pd.concat([nc, out], ignore_index=True)
    num = [c for c in out.columns if out[c].dtype.kind == 'f']
    out[num] = out[num].round(4)
    with open(OUT + 'vds2004_chilldown_tests.csv', 'w') as f:
        f.write(SRC + "# CONTENT: one row per test with a published chilldown time (Figs 3/4/5/6), plus the LH2 0.124 cm3/s test that did not chill down.\n"
                "# DEFINITIONS (p. 3): flowrate = inlet liquid volumetric flowrate at the bellows exit (constant during a test; calibrated bellows x stepper speed);\n"
                "#   chilldown START = onset of liquid outflow from the bellows (bellows pressure sensor), not the motor start; chilldown COMPLETE = downstream\n"
                "#   test-section temperature reaches Tsat + 1% of (T_initial - Tsat). V = liquid consumed = Q x t_cd (authors).\n"
                "# COLUMNS: Q_cm3_s = flowrate digitized from Fig 6 (LH2) / Fig 5 (LN2) [cm3/s]; Q_text_cm3_s = the value where the text names it;\n"
                "#   tcd_min, tcd_s = chilldown time; tcd_source = 'Fig 3 marker' or derived V/(60 Q) where the Fig 3 marker is hidden by overlapping symbols;\n"
                "#   V_cm3 = consumed liquid volume (LH2: Fig 6; LN2: Fig 4, the only figure with the individual repeats); *_figN_* = per-figure readings;\n"
                "#   V_source: 'INFERRED' = repeat hidden in Fig 4, V = 2 x Fig5 - Fig4 because Fig 5 plots the mean of repeats (verified at 0.25 and 0.74);\n"
                "#   speed_rps_if_247cm3_per_rev = Q / 247 cm3/rev (bellows calibration, NASA/TP-2001-210380): all values are round motor speeds.\n"
                "# BCs (all tests, p. 3): dewar + bellows filled with SATURATED liquid at atmospheric pressure; discharge to atmosphere 80-85 kPa (Boulder);\n"
                "#   initially warm line 250-290 K, preheater inlet 210-230 K (axial gradient from the bellows); vacuum jacket 1e-4..1e-3 Pa; radiation shield\n"
                "#   NOT cooled, preheater and test-section heaters OFF; max total heat leak ~6 W (radiation model; 4 W in the consumption model).\n"
                "# UNCERTAINTY: Q and t +/-3 % (Figs 3/4 tick residual rms 2.8-3.7 px = 1-1.5 % per axis; markers +/-2 px), see README.\n")
        out.to_csv(f, index=False, na_rep='NaN')
    # raw markers
    rows = []
    for k, m in R['M'].items():
        for r in m:
            rows.append(dict(fig=k, template=r['template'], x_px=r['x_px'], y_px=r['y_px'], score=round(r['score'], 4),
                             Q_cm3_s=round(r['Q_cm3_s'], 5), value=round(r['value'], 4),
                             unit={'fig3': 'min', 'fig4': 'cm3', 'fig5': 'cm3', 'fig6': 'cm3'}[k]))
    with open(OUT + 'vds2004_raw_markers.csv', 'w') as f:
        f.write(SRC + "# FILE: every marker kept by the template matcher; x_px,y_px = 600-dpi pixel in the figure clip (FIGS in the script); template = the\n"
                "#   legend glyph that matched (LN2 open diamond / LH2 filled circle; Figs 5/6 use a filled circle of the figure itself); value in 'unit'.\n")
        pd.DataFrame(rows).to_csv(f, index=False)
    # Fig 2
    c2 = R['c2']
    g = np.arange(0, 25 * 60 + 0.1, 5.0)
    df = pd.DataFrame({'t_s': g})
    raw = []
    for c in CURVES2:
        o = c2[c]
        ts = o['t'] * 60
        v = np.interp(g, ts, o['T'], left=np.nan, right=np.nan)
        df[c] = np.round(v, 2)
        for i in range(len(ts)):
            raw.append(dict(curve=c, x_px=o['x'][i], y_px=round(o['y'][i], 1), how=o['how'][i], t_s=round(ts[i], 2), T_K=round(o['T'][i], 2)))
    df = df[df.drop(columns='t_s').notna().any(axis=1)]
    with open(OUT + 'vds2004_fig2_LH2_0p74cm3s_wallT.csv', 'w') as f:
        f.write(SRC + "# FIGURE 2 (page 4): 'Example temperature transients (LH2 flow at 0.74 cm3/s)'; wall temperatures (silicon diodes, NASA/TP-2001-210380):\n"
                "#   T_pre_K = preheater inlet (solid; ~at the elbow above the dewar, end of the 1.3 m vertical rise; diode on the line wall);\n"
                "#   T_tsi_K = test-section inlet (short dash; 15 cm copper tube, 9.5 mm OD, diode = average wall = fluid temperature);\n"
                "#   T_ts_K = test section (long-short dash; brass tube 26 cm, OD 12.5 mm, ID 8.74 mm, clamp-mounted diodes; which of the 6 is not stated).\n"
                "#   Preheater inlet -> test-section midpoint 2.7 m along the 1.5 deg inclined line (TP p. 4-5).\n"
                "# TIME: t_s = figure 'Elapsed Time' x 60. Origin NOT stated (motor start or onset of liquid outflow; see README: Fig 3 gives t_cd 19.1 min,\n"
                "#   the Fig 2 test section reaches the authors' criterion at ~20.4 min). The plotted curves start at 0.32 min; 5-s grid (= DAQ interval, p. 3).\n"
                "# COLUMNS: t_s [s]; T_ts_K, T_tsi_K, T_pre_K [K]; NaN = outside the plotted span. Dash gaps of the dashed curves (up to ~20 s) are linear\n"
                "#   interpolation. After ~20.3 min the test-section curve lies on the preheater plateau line (indistinguishable): T_ts_K there = plateau.\n"
                "# DIGITIZATION: 600-dpi raster, linear axes fitted to 24 (t) / 29 (T) ticks: residual max 0.03 min, 0.25 K; scale 0.63 s/px, 0.20 K/px.\n"
                "#   Uncertainty +/-1 K (line width 9 px = 1.8 K; value = run centre), +/-3 s. Raw column samples: vds2004_fig2_raw_columns.csv.\n")
        df.to_csv(f, index=False, na_rep='NaN')
    with open(OUT + 'vds2004_fig2_raw_columns.csv', 'w') as f:
        f.write(SRC + "# FILE: Fig 2, one row per image column per curve (600-dpi clip pixels); how = assignment rule (pair: two dashed-curve runs, ordered;\n"
                "#   single: one run, nearest prediction; union: steep test-section drop split by a dash gap; on-plateau: test section on the preheater line;\n"
                "#   run: preheater = lowest run).\n")
        pd.DataFrame(raw).to_csv(f, index=False)
    with open(OUT + 'digitization_report.txt', 'w') as f:
        f.write(chk + '\n')
    overlays(R)
    print(chk)


def overlays(R):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    C = R['C']
    # Fig 2
    fig, ax = plt.subplots(figsize=(16, 10))
    c = C['fig2']; ax.imshow(c['a'], cmap='gray_r', alpha=0.45)
    for k, col in zip(CURVES2, ('#ff0000', '#00a000', '#0000ff')):
        o = R['c2'][k]; ax.plot(o['x'], o['y'], '.', ms=1.2, color=col, label=LABEL2[k])
    lb = R['lb']; ax.add_patch(plt.Rectangle((lb[0], lb[1]), lb[2] - lb[0], lb[3] - lb[1], fill=False, ec='orange', lw=1))
    for t in c['T']['bottom']: ax.plot([t['pos']] * 2, [c['F']['bot'][0] - 70, c['F']['bot'][0]], 'c-', lw=0.6)
    for t in c['T']['left']: ax.plot([c['F']['left'][1], c['F']['left'][1] + 70], [t['pos']] * 2, 'c-', lw=0.6)
    ax.legend(loc='lower left', markerscale=8); ax.set_title('VDS Fig 2: digitized columns over the 600-dpi scan (orange = masked legend, cyan = calibrated ticks)')
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay_fig2.png', dpi=60); plt.close()
    # marker figures
    fig, axs = plt.subplots(2, 2, figsize=(16, 16))
    for ax, k in zip(axs.ravel(), ('fig3', 'fig4', 'fig5', 'fig6')):
        c = C[k]; ax.imshow(c['a'], cmap='gray_r', alpha=0.45)
        for r in R['M'][k]:
            col = 'r' if r['template'] == 'LH2' else 'b'
            ax.plot(r['x_px'], r['y_px'], '+', color=col, ms=14, mew=1.5)
            ax.text(r['x_px'] + 25, r['y_px'] - 12, f"{r['value']:.3g}", color=col, fontsize=7)
        for t in c['T']['bottom']: ax.plot([t['pos']] * 2, [c['F']['bot'][0] - 70, c['F']['bot'][0]], 'c-', lw=0.6)
        for t in c['T']['left']: ax.plot([c['F']['left'][1], c['F']['left'][1] + 70], [t['pos']] * 2, 'c-', lw=0.6)
        ax.set_title(f"{k}: kept markers (blue = LN2 diamond template, red = filled-circle template), value labels", fontsize=9)
        ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay_markers.png', dpi=60); plt.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        print(crosschecks(run()))
