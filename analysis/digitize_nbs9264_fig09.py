"""Raster digitization of NBS Report 9264 Fig. 9: line (wall) temperature history with SATURATED liquid hydrogen at a driving pressure of
7.6 atm with the downstream portion of the line partially precooled (non-uniform initial wall temperature), 200-ft (61.0 m) copper line.
Cross-check: the same test's cooldown time in NBS 9264 Fig. 8 (triangle labelled 'initial line temperature not uniform (see Fig. 9)').

Source: Brennan, J.A., Brentari, E.G., Smith, R.V., Steward, W.G., 'Cooldown of Cryogenic Transfer Lines - An Experimental Report',
NBS Report 9264 (NASA-CR-81338), 7 Nov 1966; NTRS 19670007291 (lit/raw/ntrs/19670007291.pdf; image scan, ~300 dpi bilevel, OCR layer).
Fig. 9 = PDF page 31 (printed page 27); Fig. 8 = PDF page 30 (printed page 26). Both figures are printed landscape (rotated 90 deg).

Method (same family as analysis/digitize_nbs_cr91256.py; the data/nbs9264 runs were hand-clicked in another repo, with no script here):
  * page rendered at 300 dpi (= scan resolution), thresholded, rotated upright;
  * every grid line (Fig 9: 0-45 s every 5 s, 0-300 K every 50 K; Fig 8: 0-12 atm every 1 atm, 0-200 s every 20 s) is located from long
    straight ink runs and then fitted as a straight line (centre measured in 30-px windows along the line, robust least squares), so scan
    skew and rotation are followed exactly; pixel -> value is piecewise linear between the fitted lines evaluated at the point;
  * Fig 9 markers (open circles, ~23 px outer / ~10 px inner diameter) by FFT ring matching (score = ink cover of the annulus r 7-10 px
    minus ink cover of the disc r <= 4 px), threshold 0.85, plateau centroids; a few hand-verified additions/rejections (FIX, recorded in
    the raw file's note column); each marker is assigned to a station by the nearest of four coarse guide polylines (GUIDE, value space,
    read by eye only to separate the curves; never used as data), with an assignment-margin flag;
  * the drawn curve between consecutive markers is traced on the raw ink (column runs and row runs <= 18 px, i.e. a single stroke, within
    a corridor around the marker chord) so knees between markers follow the drawn line; the wall-T table = markers + traced points,
    linearly resampled at dt = 0.1 s from the first to the last marker of each station (no extrapolation).

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_nbs9264_fig09.py write | check
PyMuPDF is required (see data/nbs9264_fig09/README.md).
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

PDF = 'lit/raw/ntrs/19670007291.pdf'
OUT = 'data/nbs9264_fig09/'
CSV = 'nbs9264_fig09_lh2_7p6atm_nonuniform.csv'
RAW = 'nbs9264_fig09_markers_raw.csv'
META = 'nbs9264_fig09_metadata.csv'
ATM = 101325.0
P_DRIVE_ATM = 7.6
DT = 0.1
STATIONS = {1: 6.1, 2: 24.4, 3: 43.0, 4: 60.4}          # m from the supply dewar (20/80/141/198 ft; CR-91256 Fig 1; NBS 9264 Figs 16-19 L)

FIG9 = dict(page=31, x=(0, 45, 5), y=(0, 300, 50), frame=(430, 350, 2860, 1975), L=301)
FIG8 = dict(page=30, x=(0, 12, 1), y=(0, 200, 20), frame=(380, 300, 2960, 1830), L=101)   # Fig 8 grid lines are broken by lettering

RING_MIN = 0.85
# coarse guide polylines (t s, T K) per station, used only to tell the four curves apart
GUIDE = {
    1: [(0, 288), (5, 193), (9, 102), (10, 93), (12, 54), (14, 44), (30, 35)],
    2: [(12, 280), (16, 251), (20, 190), (24, 103), (26, 51), (27, 41)],
    3: [(0, 248), (10, 272), (20, 282), (25, 274), (28, 258), (32, 203), (35, 132), (37, 55), (38, 48)],
    4: [(0, 215), (3, 212), (6, 215), (10, 225), (20, 256), (25, 269), (30, 274), (33, 270), (36, 246), (38, 204), (39, 164),
        (40, 105), (40.2, 40), (41, 28)],
}
# hand-verified corrections (page pixels of the upright 300-dpi image, matched within 8 px)
FIX_ADD = [((446, 650), 3, 'filled (solid) symbol at t = 0 on the station-3 curve; centre = blob centroid; ring matcher cannot see it'),
           ((820, 1167), 1, 'open circle partly filled in the scan (ring score 0.69)'),
           ((1137, 1715), 1, 'open circle merged with the curve stroke in the scan (hole only partly open)'),
           ((2476, 1708), 3, 'last station-3 circle, partly filled by the curve end (ring score 0.80)')]
FIX_REJECT = []
# station 1 and 2 curves merge at t ~ 27.5 s; the circles after the merge lie on the common line and are given to both stations
SHARED_AFTER_MERGE = dict(stations=(1, 2), t_from=27.3)
T0_SNAP = 0.15           # symbols drawn on the t = 0 axis (centres read within +/-0.15 s = 8 px of it) are taken at t = 0
EXCL = [(2740, 1890, 2860, 1975, "'8H' drafting label")]

_D = {}


def page(pg):
    if pg not in _D:
        p = fitz.open(PDF)[pg - 1]
        pix = p.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
        g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
        _D[pg] = np.ascontiguousarray(np.rot90(g, -1)) < 128          # figure printed landscape: rotate clockwise to upright
    return _D[pg]


def groups(idx):
    out, cur = [], [idx[0]]
    for i in idx[1:]:
        if i - cur[-1] <= 2:
            cur.append(i)
        else:
            out.append(cur); cur = [i]
    out.append(cur)
    return [float(np.mean(g)) for g in out]


def candidates(a, axis, L):
    """approximate positions of straight lines longer than L px (opening with a 1 x L element)"""
    if axis == 'x':
        m = ndi.binary_opening(a, structure=np.ones((L, 1))); prof = m.sum(0)
    else:
        m = ndi.binary_opening(a, structure=np.ones((1, L))); prof = m.sum(1)
    return groups(np.where(prof > 2 * L)[0])


def pick(cands, n):
    """n evenly spaced lines out of the candidates: first/last = the pair whose spacing/(n-1) best explains the others"""
    best = None
    for i in range(len(cands)):
        for j in range(i + 1, len(cands)):
            if (cands[j] - cands[i]) / (n - 1) < 60:
                continue
            pred = cands[i] + (cands[j] - cands[i]) * np.arange(n) / (n - 1)
            d = np.array([min(abs(np.array(cands) - p)) for p in pred])
            sc = (d < 12).sum() - 1e-3 * d[d < 12].sum()
            if best is None or sc > best[0]:
                best = (sc, pred, d)
    pred = best[1]
    return [min(cands, key=lambda c: abs(c - p)) if min(abs(np.array(cands) - p)) < 12 else p for p in pred]


def fit_line(a, pos, axis, lo, hi, win=30, hw=14):
    """centre of a grid line in windows along it (the full-ink 2-8 px column group nearest the running estimate; windows crossed by
    curves or lettering drop out); robust straight-line fit pos(s) = c + k*s; returns c, k, residual rms, windows used / total"""
    S, C = [], []
    est = pos
    for s0 in range(int(lo), int(hi) - win, win):
        q = int(round(est))
        blk = a[s0:s0 + win, q - hw:q + hw + 1].mean(0) if axis == 'x' else a[q - hw:q + hw + 1, s0:s0 + win].mean(1)
        on = (blk > 0.9).astype(np.int8)
        d = np.diff(np.r_[0, on, 0]); g0 = np.where(d == 1)[0]; g1 = np.where(d == -1)[0]
        gr = [(q - hw + (u + w - 1) / 2) for u, w in zip(g0, g1) if 2 <= w - u <= 8]
        if gr:
            c = min(gr, key=lambda v: abs(v - est))
            if abs(c - est) <= 6:
                S.append(s0 + win / 2); C.append(c); est = c
    S, C = np.array(S), np.array(C)
    keep = np.ones(len(S), bool)
    for _ in range(3):
        k, c = np.polyfit(S[keep], C[keep], 1)
        r = C - (c + k * S)
        keep = np.abs(r) < max(1.0, 2.5 * np.std(r[keep]))
    k, c = np.polyfit(S[keep], C[keep], 1)
    r = C[keep] - (c + k * S[keep])
    return dict(c=float(c), k=float(k), rms=float(np.sqrt((r ** 2).mean())), n=int(keep.sum()), ntot=int((int(hi) - win - int(lo)) // win + 1))


def calibrate(F):
    a = page(F['page'])
    nx = (F['x'][1] - F['x'][0]) // F['x'][2] + 1; ny = (F['y'][1] - F['y'][0]) // F['y'][2] + 1
    sub = a.copy()
    if F['frame']:
        x0, y0, x1, y1 = F['frame']; mk = np.zeros_like(a); mk[y0:y1, x0:x1] = True; sub &= mk
    cx = pick(candidates(sub, 'x', F['L']), nx); cy = pick(candidates(sub, 'y', F['L']), ny)
    VX = [fit_line(a, p, 'x', cy[0], cy[-1]) for p in cx]
    VY = [fit_line(a, p, 'y', cx[0], cx[-1]) for p in cy]
    xv = np.arange(F['x'][0], F['x'][1] + 1e-9, F['x'][2]); yv = np.arange(F['y'][1], F['y'][0] - 1e-9, -F['y'][2])   # y top -> bottom

    def to_val(px, py):
        px = np.atleast_1d(np.asarray(px, float)); py = np.atleast_1d(np.asarray(py, float))
        X = np.array([np.interp(p, [L['c'] + L['k'] * q for L in VX], xv, left=np.nan, right=np.nan) for p, q in zip(px, py)])
        Y = np.array([np.interp(q, [L['c'] + L['k'] * p for L in VY], yv) for p, q in zip(px, py)])
        # extrapolate linearly just outside the frame (markers on the t = 0 axis)
        for i, (p, q) in enumerate(zip(px, py)):
            if np.isnan(X[i]):
                xl = [L['c'] + L['k'] * q for L in VX]
                j = 0 if p < xl[0] else -2
                X[i] = xv[j] + (p - xl[j]) * (xv[j + 1] - xv[j]) / (xl[j + 1] - xl[j])
        return X, Y

    def to_px(X, Y):
        """inverse map (for overlays and guides): fixed-point iteration on the fitted lines"""
        X = np.atleast_1d(np.asarray(X, float)); Y = np.atleast_1d(np.asarray(Y, float))
        py = np.interp(-Y, -yv, [L['c'] for L in VY]); px = np.interp(X, xv, [L['c'] for L in VX])
        for _ in range(4):
            px = np.array([np.interp(x, xv, [L['c'] + L['k'] * q for L in VX]) for x, q in zip(X, py)])
            py = np.array([np.interp(-y, -yv, [L['c'] + L['k'] * p for L in VY]) for y, p in zip(Y, px)])
        return px, py
    # intersections and a global affine fit (to quantify what a single linear calibration would get wrong)
    P, V = [], []
    for i, Lx in enumerate(VX):
        for j, Ly in enumerate(VY):
            # x = cx + kx*y ; y = cy + ky*x
            y = (Ly['c'] + Ly['k'] * Lx['c']) / (1 - Ly['k'] * Lx['k']); x = Lx['c'] + Lx['k'] * y
            P.append((x, y)); V.append((xv[i], yv[j]))
    P, V = np.array(P), np.array(V)
    A = np.c_[P, np.ones(len(P))]
    cxf = np.linalg.lstsq(A, V[:, 0], rcond=None)[0]; cyf = np.linalg.lstsq(A, V[:, 1], rcond=None)[0]
    res = np.c_[A @ cxf - V[:, 0], A @ cyf - V[:, 1]]
    sx = F['x'][2] / np.mean(np.diff([L['c'] for L in VX])); sy = F['y'][2] / np.mean(np.diff([L['c'] for L in VY]))
    H = cy[-1] - cy[0]; W = cx[-1] - cx[0]
    rep = dict(x_lines=[round(L['c'] + L['k'] * (cy[0] + cy[-1]) / 2, 1) for L in VX], y_lines=[round(L['c'] + L['k'] * (cx[0] + cx[-1]) / 2, 1) for L in VY],
               skew_x_px=[round(L['k'] * H, 2) for L in VX], skew_y_px=[round(L['k'] * W, 2) for L in VY],
               straight_rms_px=max(L['rms'] for L in VX + VY), windows=(min(L['n'] for L in VX + VY), max(L['ntot'] for L in VX + VY)),
               scale=(sx, sy), affine_res_units=(float(np.sqrt((res[:, 0] ** 2).mean())), float(np.abs(res[:, 0]).max()),
                                                 float(np.sqrt((res[:, 1] ** 2).mean())), float(np.abs(res[:, 1]).max())),
               spacing_x=(float(np.diff([L['c'] for L in VX]).min()), float(np.diff([L['c'] for L in VX]).max())),
               spacing_y=(float(np.diff([L['c'] for L in VY]).min()), float(np.diff([L['c'] for L in VY]).max())))
    return dict(to_val=to_val, to_px=to_px, VX=VX, VY=VY, rep=rep, box=(cx[0], cy[0], cx[-1], cy[-1]))


def ring_score(a):
    yy, xx = np.mgrid[-12:13, -12:13]; r = np.hypot(xx, yy)
    I = (r <= 4).astype(float); A = ((r >= 7) & (r <= 10)).astype(float)
    m = a.astype(float)
    return fftconvolve(m, A[::-1, ::-1], 'same') / A.sum() - fftconvolve(m, I[::-1, ::-1], 'same') / I.sum()


def seg_dist(p, poly):
    best = 1e9
    for (x0, y0), (x1, y1) in zip(poly[:-1], poly[1:]):
        dx, dy = x1 - x0, y1 - y0
        u = np.clip(((p[0] - x0) * dx + (p[1] - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        best = min(best, np.hypot(p[0] - x0 - u * dx, p[1] - y0 - u * dy))
    return best


def markers(C):
    a = page(FIG9['page'])
    s = ring_score(a)
    x0, y0, x1, y1 = C['box']
    msk = np.zeros_like(a); msk[int(y0) - 6:int(y1) + 6, int(x0) - 6:int(x1) + 6] = True
    for bx0, by0, bx1, by1, _ in EXCL:
        msk[by0:by1, bx0:bx1] = False
    lab, n = ndi.label((s >= RING_MIN) & msk)
    K = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i); w = s[ys, xs]
        K.append(dict(x=float((xs * w).sum() / w.sum()), y=float((ys * w).sum() / w.sum()), score=float(w.max()), how='ring', note=''))
    # merge plateaus closer than 6 px
    K2 = []
    for k in sorted(K, key=lambda k: -k['score']):
        if not any(np.hypot(k['x'] - q['x'], k['y'] - q['y']) < 6 for q in K2):
            K2.append(k)
    K = K2
    for (fx, fy), st, why in FIX_ADD:
        assert not any(np.hypot(k['x'] - fx, k['y'] - fy) < 8 for k in K), (fx, fy)
        if why.startswith('filled (solid)'):      # centroid of the solid blob
            yy, xx = np.mgrid[-7:8, -7:8]; disk = np.hypot(xx, yy) <= 7          # opening removes the axis, grid line and curve strokes
            w = ndi.binary_opening(a[fy - 20:fy + 21, fx - 20:fx + 21], structure=disk)
            lb, _ = ndi.label(w); g = lb == lb[20, 20]; assert lb[20, 20]
            yy, xx = np.where(g); fx, fy = fx - 20 + xx.mean(), fy - 20 + yy.mean()
        K.append(dict(x=float(fx), y=float(fy), score=float(s[int(round(fy)), int(round(fx))]), how='FIX add', note=why, force=st))
    for (fx, fy), why in FIX_REJECT:
        hit = [k for k in K if np.hypot(k['x'] - fx, k['y'] - fy) < 8]; assert len(hit) == 1; K.remove(hit[0])
    X, Y = C['to_val']([k['x'] for k in K], [k['y'] for k in K])
    G = {st: np.c_[C['to_px'](*np.array(g).T)] for st, g in GUIDE.items()}
    out = []
    for k, t, T in zip(K, X, Y):
        if abs(t) < T0_SNAP:
            k['note'] = (k['note'] + '; ' if k['note'] else '') + f'symbol on the t = 0 axis: t snapped to 0 (read {t:+.3f} s)'
            t = 0.0
        d = {st: seg_dist((k['x'], k['y']), G[st]) for st in G}
        order = sorted(d, key=d.get)
        st = k.get('force', order[0])
        k.update(t_s=float(t), T_K=float(T), d_guide_px=d[st], margin_px=d[order[1]] - d[order[0]] if st == order[0] else -1.0)
        stl = [st]
        if st in SHARED_AFTER_MERGE['stations'] and t >= SHARED_AFTER_MERGE['t_from']:
            stl = list(SHARED_AFTER_MERGE['stations'])
            k['note'] = (k['note'] + '; ' if k['note'] else '') + 'on the merged station 1/2 line after t~27.5 s: assigned to both'
        for q in stl:
            out.append(dict(k, station=q))
    far = [k for k in out if k['d_guide_px'] > 40]
    assert not far, far
    return sorted(out, key=lambda k: (k['station'], k['t_s']))


def path(a, A, B, pad=25, r_ring=(8.5, 13.5), step=5):
    """centre line of the drawn stroke from marker A to marker B: least-cost path over ink pixels (8-connected) in the padded bounding
    box, cost = step length / edt^2 (edt = distance to the nearest white pixel, so the path keeps to the middle of the 12-px stroke and
    avoids the thin grid lines); sources/targets = ink pixels of the two rings. Returns pixel points (ring interiors r <= 13 px removed)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    x0 = int(min(A[0], B[0]) - pad); x1 = int(max(A[0], B[0]) + pad) + 1
    y0 = int(min(A[1], B[1]) - pad); y1 = int(max(A[1], B[1]) + pad) + 1
    w = a[y0:y1, x0:x1]
    edt = ndi.distance_transform_edt(w)
    idx = -np.ones(w.shape, int); ys, xs = np.where(w); idx[ys, xs] = np.arange(len(ys))
    cost = 1.0 / np.maximum(edt, 1.0) ** 2
    rows, cols, vals = [], [], []
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        ya, xa = ys, xs; yb, xb = ys + dy, xs + dx
        ok = (yb < w.shape[0]) & (xb >= 0) & (xb < w.shape[1])
        ya, xa, yb, xb = ya[ok], xa[ok], yb[ok], xb[ok]
        ok = w[yb, xb]
        ya, xa, yb, xb = ya[ok], xa[ok], yb[ok], xb[ok]
        L = np.hypot(dy, dx) * 0.5 * (cost[ya, xa] + cost[yb, xb])
        rows += [idx[ya, xa], idx[yb, xb]]; cols += [idx[yb, xb], idx[ya, xa]]; vals += [L, L]
    G = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(ys), len(ys))).tocsr()
    dA = np.hypot(xs + x0 - A[0], ys + y0 - A[1]); dB = np.hypot(xs + x0 - B[0], ys + y0 - B[1])
    src = np.where((dA >= r_ring[0]) & (dA <= r_ring[1]))[0]; dst = np.where((dB >= r_ring[0]) & (dB <= r_ring[1]))[0]
    D, pred, _ = dijkstra(G, indices=src, min_only=True, return_predecessors=True)
    k = dst[np.argmin(D[dst])]
    if not np.isfinite(D[k]):
        return []
    chain = [k]
    while pred[chain[-1]] >= 0:
        chain.append(pred[chain[-1]])
    chain = chain[::-1]
    pts = [(xs[c] + x0, ys[c] + y0) for c in chain]
    pts = [p for p in pts if np.hypot(p[0] - A[0], p[1] - A[1]) > 13 and np.hypot(p[0] - B[0], p[1] - B[1]) > 13]
    return pts[::step]


def trace(C, M):
    """points on the drawn curve between consecutive markers of each station (see path)"""
    a = page(FIG9['page'])
    pts = []
    for st in STATIONS:
        mk = [m for m in M if m['station'] == st]
        for m0, m1 in zip(mk[:-1], mk[1:]):
            if st == 2 and m0['t_s'] >= SHARED_AFTER_MERGE['t_from']:
                continue                                   # segment on the merged line: traced once, on station 1
            pp = path(a, (m0['x'], m0['y']), (m1['x'], m1['y']))
            for k, (px, py) in enumerate(pp):
                pts.append(dict(station=st, x=float(px), y=float(py), u=(k + 1) / (len(pp) + 1), seg=(m0['t_s'], m1['t_s'])))
    if pts:
        X, Y = C['to_val']([p['x'] for p in pts], [p['y'] for p in pts])
        for p, t, T in zip(pts, X, Y):
            p['t_s'] = float(t); p['T_K'] = float(T)
    return pts


def series(M, P):
    """per station: markers + traced points ordered along the curve, made monotone in time, resampled at DT"""
    out = {}
    for st in STATIONS:
        mk = [m for m in M if m['station'] == st]
        seq = []
        for i, m in enumerate(mk):
            seq.append((i, m['t_s'], m['T_K']))
        for p in P:
            if p['station'] == st:
                i = next(j for j, m in enumerate(mk) if abs(m['t_s'] - p['seg'][0]) < 1e-9)
                seq.append((i + p['u'], p['t_s'], p['T_K']))
        seq.sort()
        t = np.maximum.accumulate(np.array([s[1] for s in seq])); T = np.array([s[2] for s in seq])
        # equal times (vertical drops): keep the order along the curve, step-interpolate in time by a tiny epsilon
        t = t + 1e-6 * np.arange(len(t))
        tg = np.round(np.arange(np.ceil(round(mk[0]['t_s'] / DT, 6)) * DT, mk[-1]['t_s'] + 1e-9, DT), 2)
        out[st] = dict(t=tg, T=np.interp(tg, t, T), t_raw=t, T_raw=T, mk=mk)
    return out


def holes(w):
    """enclosed white regions of a binary crop: list of (bbox rows r0,r1, cols c0,c1, centroid col, area)"""
    h = ndi.binary_fill_holes(w) & ~w
    lab, n = ndi.label(h); out = []
    for k, sl in enumerate(ndi.find_objects(lab)):
        ys, xs = np.where(lab[sl] == k + 1)
        out.append(dict(r0=sl[0].start, r1=sl[0].stop - 1, c0=sl[1].start, c1=sl[1].stop - 1, cx=sl[1].start + xs.mean(), area=len(ys),
                        w_top=int((ys == 0).sum()), w_bot=int((ys == ys.max()).sum())))
    return out


def triangle_geometry(a, x, y, hw=30):
    """isolated open triangle near (x, y): interior hole bottom row and the outer apex / base rows along the hole's centre column"""
    w = a[int(y) - hw:int(y) + hw + 1, int(x) - hw:int(x) + hw + 1]
    H = [h for h in holes(w) if 40 <= h['area'] <= 250]
    h = min(H, key=lambda h: np.hypot(h['cx'] - hw, (h['r0'] + h['r1']) / 2 - hw))
    c = int(round(h['cx'])); col = w[:, c]
    top = h['r0'] - 1
    while col[top]: top -= 1
    bot = h['r1'] + 1
    while col[bot]: bot += 1
    return dict(hole_bottom=h['r1'] + int(y) - hw, apex=top + 1 + int(y) - hw, base=bot - 1 + int(y) - hw, x=h['cx'] + int(x) - hw)


def fig8_check():
    """Fig 8: the triangle (saturated LH2) at ~7.6 atm labelled 'initial line temperature not uniform (see Fig. 9)' is drawn under a stack of
    three circles (subcooled tests) and the calculated curve; only the lower part of its interior is visible. Its centre is placed from the
    bottom of the visible interior using the geometry (interior bottom -> outer apex/base) of the two isolated data triangles at 5.1 and
    5.9 atm on the same figure. The circles of the stack are reported from their interior holes."""
    C = calibrate(FIG8)
    a = page(FIG8['page'])
    ref = []
    for P, T in ((5.05, 68.0), (5.9, 65.0)):
        x, y = C['to_px']([P], [T]); g = triangle_geometry(a, x[0], y[0])
        ref.append(dict(g, P=P, Tguess=T, height=g['base'] - g['apex'], below=g['base'] - g['hole_bottom']))
    Hm = float(np.mean([r['height'] for r in ref])); Bm = float(np.mean([r['below'] for r in ref]))
    px76, py40 = C['to_px']([7.6], [40.0])
    x0, x1 = int(px76[0]) - 40, int(px76[0]) + 41; y0, y1 = int(py40[0]) - 100, int(py40[0]) + 40
    w = a[y0:y1, x0:x1]
    HL = [h for h in holes(w) if h['area'] >= 8]
    circ = [h for h in HL if h['w_bot'] < h['w_top'] + 4]              # the stacked circles' interiors (partly covered: centres approximate)
    tri_h = [h for h in HL if h['w_bot'] >= h['w_top'] + 4]           # interior widening downward = triangle
    assert len(tri_h) == 1, tri_h
    th = tri_h[0]
    hb = th['r1'] + y0; base = hb + Bm; apex = base - Hm
    tri = dict(x=th['cx'] + x0, hole_bottom=hb, apex=apex, base=base, centre_box=(apex + base) / 2, centroid=apex + 2 * Hm / 3)
    _, Tc = C['to_val']([tri['x']] * 4, [tri['centre_box'], tri['centroid'], apex, base])
    Pt, _ = C['to_val']([tri['x']], [tri['centre_box']])
    tri.update(P=float(Pt[0]), t_box=float(Tc[0]), t_centroid=float(Tc[1]), t_apex=float(Tc[2]), t_base=float(Tc[3]))
    cl = []
    for h in circ:
        cx, cy = h['cx'] + x0, (h['r0'] + h['r1']) / 2 + y0
        X, Y = C['to_val']([cx], [cy]); cl.append((cx, cy, h['area'], float(X[0]), float(Y[0])))
    return dict(C=C, circles=sorted(cl, key=lambda c: c[1]), tri=tri, ref=ref, box=(x0, y0, x1, y1))


def tsat():
    from CoolProp.CoolProp import PropsSI
    return {f: PropsSI('T', 'P', P_DRIVE_ATM * ATM, 'Q', 0, f) for f in ('Hydrogen', 'ParaHydrogen')}


def run():
    C = calibrate(FIG9)
    M = markers(C)
    P = trace(C, M)
    S = series(M, P)
    return C, M, P, S


def report(C, M, P, S, F8):
    L = []
    for name, c in (('Fig 9 (PDF p. 31)', C['rep']), ('Fig 8 (PDF p. 30)', F8['C']['rep'])):
        L.append(f"{name}: x grid lines (px, at mid-height) {c['x_lines']}")
        L.append(f"   y grid lines (px, at mid-width) {c['y_lines']}")
        L.append(f"   skew of each x line over the plot height (px) {c['skew_x_px']}; of each y line over the width (px) {c['skew_y_px']}")
        L.append(f"   line straightness: max rms residual {c['straight_rms_px']:.2f} px (windows used per line >= {c['windows'][0]} of <= {c['windows'][1]})")
        L.append(f"   spacing x {c['spacing_x'][0]:.1f}-{c['spacing_x'][1]:.1f} px, y {c['spacing_y'][0]:.1f}-{c['spacing_y'][1]:.1f} px;"
                 f" scale {c['scale'][0]:.5f} x-unit/px, {c['scale'][1]:.5f} y-unit/px")
        r = c['affine_res_units']
        L.append(f"   a single global affine map would leave residuals at the grid intersections of rms {r[0]:.3f} / max {r[1]:.3f} (x units),"
                 f" rms {r[2]:.3f} / max {r[3]:.3f} (y units); the piecewise map used is exact at the intersections")
    L.append(f"Fig 9 markers: {len(M)} station assignments ({sum(1 for m in M if m['how'] == 'ring')} ring-detected, "
             f"{sum(1 for m in M if m['how'] != 'ring')} FIX); per station {pd.Series([m['station'] for m in M]).value_counts().sort_index().to_dict()}")
    for m in M:
        L.append(f"   st{m['station']} x={m['x']:7.1f} y={m['y']:7.1f} score={m['score']:.2f} t={m['t_s']:6.2f} s T={m['T_K']:6.1f} K"
                 f"  d_guide={m['d_guide_px']:4.1f}px margin={m['margin_px']:5.1f}px {m['how']} {m['note']}")
    u = {}
    for m in M:
        u[(round(m['x'], 1), round(m['y'], 1))] = m['t_s']
    tt = np.array(sorted(u.values())); dd = tt - np.round(tt)
    L.append(f"CHECK marker times vs whole seconds (the symbols are drawn at 1-s readings of the record): n={len(tt)}, mean {dd.mean():+.3f} s,"
             f" rms {np.sqrt((dd ** 2).mean()):.3f} s, max |d| {np.abs(dd).max():.3f} s (= {np.abs(dd).max() / C['rep']['scale'][0]:.1f} px)")
    L.append(f"traced curve points: {pd.Series([p['station'] for p in P]).value_counts().sort_index().to_dict()}")
    # trace vs marker-only linear interpolation
    for st, s in S.items():
        tm = np.array([m['t_s'] for m in s['mk']]); Tm = np.array([m['T_K'] for m in s['mk']])
        lin = np.interp(s['t'], tm, Tm)
        d = s['T'] - lin
        L.append(f"   st{st}: span {s['t'][0]:.1f}-{s['t'][-1]:.1f} s, first marker T={Tm[0]:.1f} K at t={tm[0]:.2f} s, min T={s['T'].min():.1f} K;"
                 f" traced-curve minus marker-linear: rms {np.sqrt((d ** 2).mean()):.2f} K, max |d| {np.abs(d).max():.1f} K at t={s['t'][np.argmax(np.abs(d))]:.1f} s")
    ts = tsat()
    L.append(f"Tsat(7.6 atm) = {ts['Hydrogen']:.2f} K (normal H2), {ts['ParaHydrogen']:.2f} K (para-H2) [CoolProp]")
    for st, s in S.items():
        tm = np.array([m['t_s'] for m in s['mk']]); Tm = np.array([m['T_K'] for m in s['mk']])
        for lab, (t, T) in (('curve', (s['t'], s['T'])), ('markers-linear', (np.arange(tm[0], tm[-1], 0.01), np.interp(np.arange(tm[0], tm[-1], 0.01), tm, Tm)))):
            thr = ts['Hydrogen'] + 10
            i = np.where(T < thr)[0]
            kn = np.where(T < T.min() + 10)[0][0]
            L.append(f"   st{st} {lab:15s}: first T < Tsat+10 K ({thr:.1f} K): {t[i[0]]:.2f} s" if len(i) else f"   st{st} {lab:15s}: never < Tsat+10 K")
            L[-1] += f"; knee (first T < T_min + 10 K): {t[kn]:.2f} s"
    tri = F8['tri']
    for r in F8['ref']:
        L.append(f"Fig 8 isolated triangle near {r['P']} atm: outer apex row {r['apex']}, interior bottom row {r['hole_bottom']}, base row {r['base']}"
                 f" (height {r['height']} px, base stroke below interior {r['below']} px)")
    L.append(f"Fig 8 hidden triangle at x={tri['x']:.1f} (P={tri['P']:.2f} atm): visible interior bottom row {tri['hole_bottom']}, so apex ~{tri['apex']:.1f},"
             f" base ~{tri['base']:.1f}; t_cd = {tri['t_box']:.1f} s (box centre), {tri['t_centroid']:.1f} s (centroid); symbol spans {tri['t_base']:.1f}-{tri['t_apex']:.1f} s")
    for x, y, ar, X, Y in F8['circles']:
        L.append(f"   stacked-circle interior (area {ar} px, partly covered; approximate) x={x:.0f} y={y:.0f} -> P={X:.2f} atm, t={Y:.1f} s")
    return '\n'.join(L)


def write(overlay_png=True):
    C, M, P, S = run()
    F8 = fig8_check()
    rep = report(C, M, P, S, F8)
    os.makedirs(OUT, exist_ok=True)
    n_mk = {st: len(s['mk']) for st, s in S.items()}
    n_tr = {st: sum(1 for p in P if p['station'] == st) for st in STATIONS}
    with open(OUT + CSV, 'w') as f:
        f.write("# SOURCE: NBS Report 9264 (NASA-CR-81338), Fig. 9, PDF page 31 (printed page 27); scan at NTRS 19670007291\n"
                "# CITATION: Brennan, J.A., Brentari, E.G., Smith, R.V., Steward, W.G., 'Cooldown of Cryogenic Transfer Lines - An Experimental Report', NBS Report 9264 (NASA-CR-81338), Nov 7, 1966\n"
                "# FIGURE: 9 - line temperature history with saturated liquid hydrogen at a driving pressure of 7.6 atm with the downstream portion of the line partially precooled\n"
                f"# RUN CONDITIONS: fluid=LH2; state=saturated; P_drive=7.6 atm ({P_DRIVE_ATM * ATM:.0f} Pa); supply dewar 300 L; line 61.0 m x 1.59 cm ID x 1.90 cm OD copper, vacuum-jacketed, horizontal; INITIAL WALL TEMPERATURE NOT UNIFORM (upstream warmer than downstream, report p. 5-6; first values per station below); discharge to atmosphere (~0.82 atm Boulder). Saturated = liquid equilibrated at P_drive (T_L = Tsat(7.6 atm) ~29.7 K). Valve not stated for Fig 9 (Figs 18-19, saturated LH2 7.6 atm, used the ball valve; identity with Fig 9 not stated).\n"
                "# STATIONS: wall thermocouples (copper-constantan, LN2 reference) at 6.1 / 24.4 / 43.0 / 60.4 m from supply dewar (Fig. 1; 20/80/141/198 ft)\n"
                f"# DIGITIZATION METHOD: raster, analysis/digitize_nbs9264_fig09.py (300-dpi render; every grid line fitted as a straight line to follow skew; piecewise-linear map between fitted lines; ring-template markers + hand-verified FIX list; drawn curve traced between markers); markers + traced points, linear interpolation, uniform resample dt={DT} s from first to last marker per station (no extrapolation); native axes SI (seconds, degrees K)\n"
                "# UNCERTAINTY: calibration <0.05 s / <0.3 K; marker centres +/-1.5 px (+/-0.03 s, +/-0.3 K); traced curve +/-3 px (+/-0.06 s, +/-0.6 K), at curve crossings and on the vertical station-4 drop (drawn on the 40 s grid line) up to ~+/-0.1 s / +/-3 K; plotted symbols and curve are the authors' fair drawing of the oscillograph record. Figure flags: station 2 record starts at t=12 s (not plotted before); station 1 and 2 curves merge at t~27.5 s (common markers after the merge are given to both); low-T readings 28-43 K straddle Tsat~29.7 K (report sec.3.1: low-T TC errors); station 1 already falling at t=0\n"
                f"# MARKERS DIGITIZED per station (raw file {RAW}; CSV rows are the uniform resample of markers + traced points): {n_mk}; traced curve points {n_tr}\n")
        f.write('time_s,station_m,T_wall_K\n')
        for st, s in S.items():
            for t, T in zip(s['t'], s['T']):
                f.write(f"{t:g},{STATIONS[st]:g},{round(float(T), 2):g}\n")
    rows = []
    for m in M:
        rows.append(dict(kind='marker', station=m['station'], station_m=STATIONS[m['station']], t_s=round(m['t_s'], 3), T_K=round(m['T_K'], 2),
                         x_px=round(m['x'], 1), y_px=round(m['y'], 1), score=round(m['score'], 3), detection=m['how'],
                         guide_margin_px=round(m['margin_px'], 1), note=m['note']))
    for p in P:
        rows.append(dict(kind='curve', station=p['station'], station_m=STATIONS[p['station']], t_s=round(p['t_s'], 3), T_K=round(p['T_K'], 2),
                         x_px=round(p['x'], 1), y_px=round(p['y'], 1), score='', detection='trace', guide_margin_px='',
                         note=f"between markers at {p['seg'][0]:.2f} and {p['seg'][1]:.2f} s"))
    R = pd.DataFrame(rows).sort_values(['station', 'kind', 't_s'], ascending=[True, False, True], kind='mergesort')
    with open(OUT + RAW, 'w') as f:
        f.write("# NBS Report 9264 Fig. 9 (PDF p. 31), raw digitization: kind=marker (plotted circles; t_s,T_K at the circle centre) or curve\n"
                "#   (centre of the drawn line between two markers). x_px,y_px = upright 300-dpi page pixels (page rotated 90 deg clockwise).\n"
                "#   score = ring-template score (markers); guide_margin_px = distance to the 2nd-nearest station guide minus the nearest (-1 = forced by FIX).\n"
                "#   Produced by analysis/digitize_nbs9264_fig09.py write.\n")
        R.to_csv(f, index=False)
    with open(OUT + 'digitization_report.txt', 'w') as f:
        f.write(rep + '\n')
    ts = tsat()
    with open(OUT + META, 'w') as f:
        f.write("# SOURCE: Brennan et al., NBS Report 9264, 1966; NASA-CR-81338; NTRS 19670007291\n"
                "# CONTENTS: one row, same columns as data/nbs9264/nbs9264_runs_metadata.csv, for the Fig 9 run (saturated LH2, 7.6 atm, NON-UNIFORM initial\n"
                "#   wall temperature; see README.md). T_inlet_K = Tsat(P_drive) for normal hydrogen (CoolProp 'Hydrogen', as the nbs9264 metadata's 27.4 K\n"
                f"#   at 5.1 atm); para-hydrogen gives {ts['ParaHydrogen']:.2f} K. time_span_s = max time_s in the wall-T CSV. pdf_page = figure + 22.\n")
        f.write("figure,fluid,liquid_state,P_drive_atm,P_drive_Pa,T_inlet_K,line_length_m,ID_cm,material,stations_m,time_span_s,pdf_page\n")
        f.write(f"9,LH2,saturated,{P_DRIVE_ATM},{P_DRIVE_ATM * ATM:.0f},{ts['Hydrogen']:.1f},61.0,1.59,copper,"
                f"{';'.join(f'{v:.1f}' for v in STATIONS.values())},{max(s['t'][-1] for s in S.values()):g},31\n")
    if overlay_png:
        overlay(C, M, P, S, F8)
    print(rep)


def overlay(C, M, P, S, F8):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    a = page(FIG9['page'])
    col = {1: 'tab:red', 2: 'tab:blue', 3: 'tab:green', 4: 'tab:purple'}
    fig = plt.figure(figsize=(26, 13))
    ax = fig.add_axes([0.01, 0.03, 0.62, 0.94])
    x0, y0, x1, y1 = C['box']
    ax.imshow(a[int(y0) - 30:int(y1) + 30, int(x0) - 30:int(x1) + 30], cmap='gray_r', alpha=0.4,
              extent=(x0 - 30, x1 + 30, y1 + 30, y0 - 30))
    for st, s in S.items():
        px, py = C['to_px'](s['t'], s['T'])
        ax.plot(px, py, '-', color=col[st], lw=1.0, label=f"st{st} {STATIONS[st]} m: resampled CSV")
        mk = s['mk']
        ax.plot([m['x'] for m in mk], [m['y'] for m in mk], 'o', mfc='none', mec=col[st], ms=11, mew=1.5)
        for m in mk:
            if m['how'] != 'ring':
                ax.plot(m['x'], m['y'], 's', mfc='none', mec='orange', ms=16, mew=1.5)
    for L in C['VX']:
        ax.plot([L['c'] + L['k'] * y0, L['c'] + L['k'] * y1], [y0, y1], 'c-', lw=0.6)
    for L in C['VY']:
        ax.plot([x0, x1], [L['c'] + L['k'] * x0, L['c'] + L['k'] * x1], 'c-', lw=0.6)
    for bx0, by0, bx1, by1, _ in EXCL:
        ax.add_patch(plt.Rectangle((bx0, by0), bx1 - bx0, by1 - by0, fill=False, ec='orange'))
    ax.legend(loc='lower left', fontsize=9)
    ax.set_title('NBS 9264 Fig 9: markers (circles, colour = station; orange square = FIX), resampled CSV (lines), fitted grid (cyan)', fontsize=10)
    ax.set_xticks([]); ax.set_yticks([])
    # zoom on the station-4 knee and station 1/2 merge
    for k, (t0, t1, T0, T1) in enumerate([(39.2, 41.4, 20, 120), (25.5, 30.5, 28, 60)]):
        az = fig.add_axes([0.655, 0.53 - 0.5 * k, 0.16, 0.42])
        (pa, pb), (qa, qb) = C['to_px']([t0, t1], [T1, T0])
        az.imshow(a[int(qa):int(qb), int(pa):int(pb)], cmap='gray_r', alpha=0.4, extent=(pa, pb, qb, qa))
        for st, s in S.items():
            px, py = C['to_px'](s['t'], s['T']); az.plot(px, py, '.-', color=col[st], lw=0.8, ms=3)
            pp = [p for p in P if p['station'] == st]
            az.plot([p['x'] for p in pp], [p['y'] for p in pp], 'x', color=col[st], ms=3)
        az.set_xlim(pa, pb); az.set_ylim(qb, qa); az.set_xticks([]); az.set_yticks([])
        az.set_title(f"zoom t {t0}-{t1} s, T {T0}-{T1} K (x = traced curve points)", fontsize=9)
    # Fig 8 cluster
    a8 = page(FIG8['page']); bx0, by0, bx1, by1 = F8['box']
    a8x = fig.add_axes([0.835, 0.53, 0.16, 0.42])
    a8x.imshow(a8[by0:by1, bx0:bx1], cmap='gray_r', alpha=0.5, extent=(bx0, bx1, by1, by0))
    for x, y, ar, X, Y in F8['circles']:
        a8x.plot(x, y, 'o', mfc='none', mec='b', ms=14); a8x.text(x + 12, y, f"{Y:.1f}", color='b', fontsize=8)
    tri = F8['tri']
    a8x.plot([tri['x'] - 15, tri['x'], tri['x'] + 15, tri['x'] - 15], [tri['base'], tri['apex'], tri['base'], tri['base']], 'r-', lw=1)
    a8x.plot(tri['x'], tri['centre_box'], 'r+', ms=10)
    a8x.text(tri['x'] - 38, tri['centre_box'] + 4, f"{tri['t_box']:.1f}", color='r', fontsize=8)
    a8x.set_xticks([]); a8x.set_yticks([]); a8x.set_title('Fig 8 at 7.6 atm: circles (subcooled) and hidden triangle (red)', fontsize=9)
    # value-space plot
    av = fig.add_axes([0.85, 0.06, 0.14, 0.4])
    for st, s in S.items():
        av.plot(s['t'], s['T'], '-', color=col[st], lw=1)
        av.plot([m['t_s'] for m in s['mk']], [m['T_K'] for m in s['mk']], 'o', mfc='none', mec=col[st], ms=4)
    av.axhline(tsat()['Hydrogen'] + 10, color='k', lw=0.6, ls='--'); av.set_xlabel('t [s]'); av.set_ylabel('T [K]'); av.grid(alpha=0.3)
    av.set_title('digitized (dashed: Tsat+10 K)', fontsize=9)
    plt.savefig(OUT + 'qc_overlay.png', dpi=75); plt.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        # regenerate into a scratch directory and compare with the committed tables
        import tempfile, filecmp
        keep = OUT
        with tempfile.TemporaryDirectory() as d:
            OUT = d + '/'
            write(overlay_png=False)
            for f in (CSV, RAW, META, 'digitization_report.txt'):
                same = os.path.exists(keep + f) and filecmp.cmp(keep + f, OUT + f, shallow=False)
                print(f"CHECK {keep + f}: {'identical to a fresh regeneration' if same else 'DIFFERS from a fresh regeneration (or missing)'}")
