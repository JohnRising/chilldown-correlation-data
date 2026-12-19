"""Calibrated raster digitizer for the UF 2017 parabolic-flight LN2 chilldown campaign, data set UF-2017
(notes/preregistration_blind2.md, section 2).

Source: Chung, J.N., Dong, J., Wang, H., Darr, S.R., Hartwig, J.W., "An advance in transfer line chilldown heat
transfer of cryogenic propellants in microgravity using microfilm coating for enabling deep space exploration",
npj Microgravity 7, 21 (2021), doi:10.1038/s41526-021-00149-5 (CC BY 4.0). PDF: lit/raw/found/chung2021_npj.pdf.

The figures are rasters (no vector curves; page.get_drawings() holds only page furniture). The embedded images are
extracted byte-for-byte from the PDF (Fig. 3 is a FlateDecode PNG, i.e. lossless; Figs 2 and 5 are the publisher's
JPEG streams, extracted without re-encoding).

Method, per panel:
  * plot frame from the longest dark row/column runs near a nominal box;
  * axis calibration: inward tick marks on the left / bottom (and right, Fig. 3a g-axis) frame edges are detected
    automatically, matched to the printed tick values, and a linear least-squares fit pixel -> value is made;
    max residual is reported;
  * curve pixels: every pixel is fitted as an alpha blend of white and each reference colour of the panel
    (MATLAB default line colours); a pixel belongs to the colour with the smallest blend residual if alpha >= 0.45;
  * per image column the same-colour pixel runs are clustered and the run nearest to the series' predicted row is
    taken (continuity tracking; essential for black curves, which share colour with arrows, text and the dashed
    g-level line); the alpha-weighted centroid row is the value, run min/max are kept;
  * columns where a curve is hidden under a later-drawn curve are left empty. A separate "filled" value is given
    only where the hidden curve is within 3 px of a covering curve at both ends of the hidden stretch.
Original units: K, s, g/g_1g. No unit conversion of the plotted data.

Usage (from chilldown-lowg/):
  .venv050/bin/python analysis/digitize_uf2017.py write   # regenerate data/uf2017_npj/
  .venv050/bin/python analysis/digitize_uf2017.py check   # regenerate in memory, compare to files, print QC
"""
import hashlib
import io
import os
import re
import sys

import numpy as np
import pandas as pd
import pymupdf
from PIL import Image

PDF = 'lit/raw/found/chung2021_npj.pdf'
FIG = 'lit/raw/chung2021_figs/'
OUT = 'data/uf2017_npj/'
GRID_DT = 0.05
PSI = 6.894757  # kPa per psi
D_IN = 0.01168  # m

# (page, image index) -> file
IMAGES = {'fig2': (3, 0, 'p3_img0.jpeg'), 'fig3': (4, 0, 'p4_img0.png'), 'fig5': (5, 0, 'p5_img0.jpeg')}

C = dict(green=(20, 180, 90), blue=(0, 114, 189), purple=(126, 47, 142), red=(255, 0, 0),
         olive=(120, 85, 0), black=(0, 0, 0))

# ------------------------------------------------------------------------------------------------- panel table
# name: image, nominal frame (x0,x1,y0,y1), x ticks, y ticks, [right-axis ticks], series, masks
# series: key -> (colour, seed (t_s, value), axis 'L'|'R', description)
B = ('TC6', 'g', 'mug_TC3', '4L_60psig', '4L_30psig', 'TC3_inner')  # black series: text/arrow masks apply only to them
PANELS = {
    'fig3a': dict(img='fig3', box=(77, 850, 26, 409), xt=np.arange(0, 26, 5), yt=np.arange(50, 301, 50),
                  rt=np.round(np.arange(-0.2, 1.21, 0.2), 1),
                  series={'TC1': ('green', (17.6, 113.0), 'L'), 'TC2': ('blue', (0.3, 292.0), 'L'),
                          'TC3': ('purple', (0.3, 292.0), 'L'), 'TC4': ('red', (0.3, 292.0), 'L'),
                          'TC5': ('olive', (0.3, 292.0), 'L'), 'TC6': ('black', (0.3, 292.0), 'L'),
                          'g': ('black', [(0.15, 0.085, (0.1, 16.9)), (21.2, 0.93, (19.97, 21.6))], 'R', dict(maxjump=12))},
                  masks=[(750, 849, 28, 200), (555, 690, 30, 165), (78, 300, 255, 320, B), (200, 300, 370, 400, B),
                         (633, 712, 262, 322, ('TC6',)), (574, 583, 282, 295, ('TC6',)), (612, 628, 322, 340, ('TC6',)),
                         (543, 600, 330, 356, ('g',)), (565, 625, 372, 402, ('g',))]),
    'fig3b': dict(img='fig3', box=(77, 852, 550, 932), xt=np.arange(0, 26, 5), yt=np.arange(50, 301, 50),
                  series={'mug_TC1': ('red', (17.6, 116.0), 'L'), 'mug_TC2': ('olive', (17.4, 112.0), 'L'),
                          'mug_TC3': ('black', (0.3, 282.0), 'L'), '1g_TC1': ('green', (0.3, 282.0), 'L'),
                          '1g_TC2': ('blue', (0.3, 282.0), 'L'), '1g_TC3': ('purple', (0.3, 282.0), 'L')},
                  masks=[(555, 690, 555, 700), (78, 300, 840, 925, B), (608, 615, 798, 829, ('mug_TC3',))]),
}
for nm, box, xmax in [('fig5a', (78, 867, 26, 416), 25), ('fig5b', (1096, 1886, 26, 416), 25),
                      ('fig5c', (78, 867, 525, 914), 20), ('fig5d', (1096, 1886, 525, 915), 25),
                      ('fig5e', (78, 867, 1023, 1413), 25)]:
    PANELS[nm] = dict(img='fig5', box=box, xt=np.arange(0, xmax + 1, 5), yt=np.arange(50, 301, 50))
PANELS['fig5a'].update(series={'0L_100psig': ('green', (0.3, 260.0), 'L'), '1L_100psig': ('blue', (0.3, 260.0), 'L'),
                               '3L_100psig': ('purple', (0.3, 260.0), 'L'), '4L_100psig': ('red', (0.3, 260.0), 'L')},
                       masks=[(670, 866, 30, 140), (505, 610, 30, 170)])
PANELS['fig5b'].update(series={'0L_80psig': ('green', (0.3, 279.0), 'L'), '1L_80psig': ('blue', (0.3, 279.0), 'L'),
                               '3L_80psig': ('purple', (0.3, 279.0), 'L'), '4L_80psig': ('red', (0.3, 279.0), 'L')},
                       masks=[(1688, 1885, 30, 140), (1470, 1645, 30, 170)])
PANELS['fig5c'].update(series={'1L_40psig': ('blue', (0.3, 283.0), 'L'), '3L_40psig': ('purple', (0.3, 283.0), 'L'),
                               '4L_40psig': ('red', (0.3, 283.0), 'L')},
                       masks=[(680, 866, 528, 610), (500, 610, 528, 670)])
PANELS['fig5d'].update(series={'0L_100psig': ('green', (0.3, 260.0), 'L'), '0L_60psig': ('blue', (0.3, 260.0), 'L'),
                               '4L_100psig': ('olive', (0.3, 260.0), 'L', dict(xlim=(0.0, 7.3))),
                               '4L_60psig': ('black', (0.3, 260.0), 'L'),
                               '1L_100psig': ('purple', (0.3, 260.0), 'L'), '1L_60psig': ('red', (0.3, 260.0), 'L')},
                       masks=[(1580, 1885, 528, 640), (1370, 1545, 528, 670), (1300, 1316, 760, 780, ('4L_60psig',))])
PANELS['fig5e'].update(series={'4L_60psig': ('olive', (0.3, 285.0), 'L'), '1L_60psig': ('purple', (0.3, 283.0), 'L'),
                               '4L_30psig': ('black', (0.3, 283.0), 'L'), '1L_30psig': ('red', (0.3, 283.0), 'L')},
                       masks=[(560, 866, 1026, 1130), (350, 530, 1026, 1170)])
CHF_HEAD = {1: (436, 449, 476, 494), 2: (450, 461, 1220, 1238), 3: (424, 436, 1962, 1982)}  # arrowheads off the curve
LFP_HEAD = {1: (450, 458, 450, 462), 2: (462, 471, 1184, 1199), 3: (437, 443, 1924, 1940)}
for nm, box, case in [('fig2a', (98, 601, 38, 619), 1), ('fig2c', (98, 601, 778, 1359), 2),
                      ('fig2e', (108, 610, 1515, 2095), 3)]:
    x0, x1, y0, y1 = box
    PANELS[nm] = dict(img='fig2', box=box, xt=np.arange(0, 26, 5), yt=np.arange(50, 301, 50),
                      series={'TC3_inner': ('black', (0.2, {1: 292.0, 2: 289.0, 3: 258.0}[case]), 'L')},
                      masks=[(x0 + 300, x1, y0 + 2, y0 + 90), (x0 + 2, x0 + 60, y1 - 50, y1 - 2), CHF_HEAD[case], LFP_HEAD[case]],
                      hdash=True, amin_black=0.6)


# ------------------------------------------------------------------------------------------------- image access
def extract_images():
    doc = pymupdf.open(PDF)
    os.makedirs(FIG, exist_ok=True)
    info = {}
    for k, (pno, idx, fn) in IMAGES.items():
        xref = doc[pno - 1].get_images()[idx][0]
        x = doc.extract_image(xref)
        assert fn.endswith(x['ext']), (fn, x['ext'])
        with open(FIG + fn, 'wb') as fh:
            fh.write(x['image'])
        info[k] = (fn, x['width'], x['height'], x['ext'], hashlib.sha256(x['image']).hexdigest()[:16])
    return info


_cache = {}


def img(k):
    if k not in _cache:
        _cache[k] = np.asarray(Image.open(FIG + IMAGES[k][2]).convert('RGB')).astype(float)
    return _cache[k]


# ------------------------------------------------------------------------------------------------- calibration
def frame(dark, box):
    x0, x1, y0, y1 = box

    def col(x):
        return max((dark[y0 + 20:y1 - 20, xx].sum(), xx) for xx in range(x - 4, x + 5))[1]

    def row(y):
        return max((dark[yy, x0 + 20:x1 - 20].sum(), yy) for yy in range(y - 4, y + 5))[1]

    return col(x0), col(x1), row(y0), row(y1)


def group(v):
    g = []
    for p in v:
        if g and p - g[-1][-1] <= 2:
            g[-1].append(p)
        else:
            g.append([p])
    return [float(np.mean(q)) for q in g]


def ticks(dark, F):
    X0, X1, Y0, Y1 = F
    left = group([y for y in range(Y0 - 1, Y1 + 2) if dark[y, X0 + 2:X0 + 6].all()])
    right = group([y for y in range(Y0 - 1, Y1 + 2) if dark[y, X1 - 5:X1 - 1].all()])
    bottom = group([x for x in range(X0 - 1, X1 + 2) if dark[Y1 - 5:Y1 - 1, x].all()])
    return left, right, bottom


def fitaxis(cand, vals, e0, e1, name):
    """Match detected tick candidates to the printed tick values. The frame edges e0, e1 carry the first and last
    tick value (MATLAB axes limits = outer ticks); each interior tick is the candidate within 4 px of its position
    predicted from the edges. Returns (fit, max residual in units, max residual in px, n ticks used)."""
    vals = np.asarray(vals, float)
    cand = np.asarray(cand, float)
    pred = e0 + (vals - vals[0]) / (vals[-1] - vals[0]) * (e1 - e0)
    pix, used = [], []
    for v, pp in zip(vals, pred):
        if len(cand) and np.abs(cand - pp).min() <= 4:
            pix.append(cand[np.abs(cand - pp).argmin()])
            used.append(v)
    if len(used) < 3:
        raise RuntimeError(f'{name}: only {len(used)} ticks matched: {cand}')
    p = np.polyfit(pix, used, 1)
    res = np.asarray(used) - np.polyval(p, pix)
    return p, float(np.abs(res).max()), float(np.abs(res / p[0]).max()), len(used)


def calibrate(P):
    a = img(P['img'])
    F = frame(a.sum(2) < 300, P['box'])
    left, right, bottom = ticks(a.sum(2) < 450, F)
    X0, X1, Y0, Y1 = F
    cal = dict(F=F)
    yv = sorted(P['yt'], reverse=True)  # top of image = largest value
    cal['y'] = fitaxis(left, yv, Y0, Y1, 'y')
    cal['x'] = fitaxis(bottom, sorted(P['xt']), X0, X1, 'x')
    if 'rt' in P:
        cal['r'] = fitaxis(right, sorted(P['rt'], reverse=True), Y0, Y1, 'r')
    return cal


# ------------------------------------------------------------------------------------------------- pixel classes
def classify(a, colours, amin_black=0.45):
    """Return (label, alpha) arrays: label = index into colours or -1."""
    ink = 255.0 - a
    chroma = a.max(2) - a.min(2)  # grey (text, arrows, grid) has none; coloured line pixels keep >= 35
    best = np.full(a.shape[:2], np.inf)
    lab = np.full(a.shape[:2], -1)
    alp = np.zeros(a.shape[:2])
    for i, c in enumerate(colours):
        v = 255.0 - np.array(C[c], float)
        al = (ink * v).sum(2) / (v * v).sum()
        res = np.sqrt(((ink - al[..., None] * v) ** 2).mean(2))
        ok = (al >= (amin_black if c == 'black' else 0.45)) & (res < 45) & (res < best)
        if c != 'black':
            ok &= chroma >= 35
        best = np.where(ok, res, best)
        lab = np.where(ok, i, lab)
        alp = np.where(ok, np.clip(al, 0, 1), alp)
    return lab, alp


def runs1d(idx, join=2):
    out = []
    for p in idx:
        if out and p - out[-1][-1] <= join:
            out[-1].append(p)
        else:
            out.append([p])
    return out


def track(lab, alp, ci, F, seed_px, maxjump=6.0, xlim=None, corridor=False, maxgap=20, join=2):
    """Follow one curve column by column, forward and backward from the seed (x, y) pixel.
    In each column the pixel run nearest to the predicted row is taken. With corridor=True (black curves, which
    can touch arrows and text) a run longer than the line needs is trimmed to the rows within 2 px + |slope| of the
    prediction, extended through the run's end in the direction the curve is already moving."""
    X0, X1, Y0, Y1 = F
    xa, xb = X0 + 4, X1 - 9  # the right-hand 9 px hold tick marks
    if xlim is not None:
        xa, xb = max(xa, xlim[0]), min(xb, xlim[1])
    sx, sy = seed_px
    sx = int(np.clip(sx, xa, xb))
    res = {}
    for direction in (1, -1):
        last_y, last_x, slope = sy, sx, 0.0
        hist = []
        prev = None
        x = sx if direction == 1 else sx - 1
        while xa <= x <= xb:
            col = np.where(lab[Y0 + 2:Y1 - 1, x] == ci)[0] + Y0 + 2
            gap = abs(x - last_x)
            if maxgap is not None and gap > maxgap:  # black curves: ended, stop (never hidden: drawn last)
                break
            pred = last_y + slope * (x - last_x)
            best = None
            # a run touching the previous column's run is connected (steep / vertical segments)
            plo, phi = (min(pred, prev[0]), max(pred, prev[1])) if gap == 1 and prev else (pred, pred)
            for r in runs1d(col, join):
                if alp[r, x].sum() < 0.8:  # isolated antialiasing pixel
                    continue
                lo, hi = r[0], r[-1]
                d = 0.0 if (lo <= phi and hi >= plo) else min(abs(lo - phi), abs(hi - plo))
                if best is None or d < best[0]:
                    best = (d, r)
            tol = maxjump + 1.5 * min(gap, 20) if gap > 1 else maxjump
            if best is not None and best[0] <= tol:
                r = np.array(best[1])
                if corridor and len(r) > 4 + abs(slope):
                    h = 2.0 + abs(slope)
                    keep = np.abs(r - pred) <= h
                    if not keep.any():
                        keep = np.abs(r - pred) <= np.abs(r - pred).min() + 1
                    r = r[keep]
                w = alp[r, x]
                yc = float((r * w).sum() / w.sum())
                res[x] = (yc, r.min(), r.max(), len(r), float(w.sum()))
                if gap <= 3:
                    hist.append((x, yc))
                    hist = hist[-5:]
                    if len(hist) >= 3:
                        hx, hy = np.array(hist).T
                        slope = float(np.clip(np.polyfit(hx, hy, 1)[0], -25, 25))
                else:
                    hist = [(x, yc)]
                    slope = 0.0
                last_y, last_x = yc, x
                prev = (r.min(), r.max())
            x += direction
    return res


def px2v(p, v):
    return np.polyval(p, v)


def v2px(p, v):
    return (v - p[1]) / p[0]


def digitize_panel(name):
    P = PANELS[name]
    cal = calibrate(P)
    F = cal['F']
    colours = sorted(set(s[0] for s in P['series'].values()))
    labs = {}
    out = {}
    for key, spec in P['series'].items():
        col, seeds, ax = spec[:3]
        opt = spec[3] if len(spec) > 3 else {}
        mk = tuple(i for i, m in enumerate(P['masks']) if len(m) == 4 or key in m[4])
        if mk not in labs:
            a = img(P['img']).copy()
            for i in mk:
                mx0, mx1, my0, my1 = P['masks'][i][:4]
                a[my0:my1, mx0:mx1] = 255.0
            if P.get('hdash'):
                # Fig. 2: blank the horizontal dashed T_LFP / T_CHF guide lines (rows that are > 30 % dark across
                # the frame), +/- 1 row
                X0, X1, Y0, Y1 = F
                frac = (a[Y0 + 3:Y1 - 2, X0 + 5:X1 - 5].sum(2) < 400).mean(1)
                for yy in np.where(frac > 0.3)[0] + Y0 + 3:
                    a[yy - 1:yy + 2, X0 + 5:X1 - 5] = 255.0
                P.setdefault('_hdash_rows', sorted(set(int(v) for v in np.where(frac > 0.3)[0] + Y0 + 3)))
            labs[mk] = classify(a, colours, P.get('amin_black', 0.45))
        lab, alp = labs[mk]
        py = cal['r' if ax == 'R' else 'y'][0]
        px = cal['x'][0]
        tr = {}
        if col != 'black':
            # coloured curves can be hidden at t = 0: seed at the centre column of the largest connected
            # component of that colour inside the frame
            from scipy import ndimage
            X0, X1, Y0, Y1 = F
            m = np.zeros(lab.shape, bool)
            m[Y0 + 2:Y1 - 1, X0 + 4:X1 - 9] = lab[Y0 + 2:Y1 - 1, X0 + 4:X1 - 9] == colours.index(col)
            cc, n = ndimage.label(m, structure=np.ones((3, 3)))
            big = np.bincount(cc.ravel())[1:].argmax() + 1
            yy, xx = np.where(cc == big)
            xm = int(np.median(xx))
            seeds = [(float(px2v(px, xm)), float(px2v(py, yy[xx == xm].mean())))]
        for sd in ([seeds] if isinstance(seeds[0], (int, float)) else seeds):
            ts, vs = sd[:2]
            seed = (int(round(v2px(px, ts))), v2px(py, vs))
            xlim = sd[2] if len(sd) > 2 else opt.get('xlim')
            if xlim is not None:
                xlim = tuple(int(round(v2px(px, v))) for v in xlim)
            part = track(lab, alp, colours.index(col), F, seed, maxjump=opt.get('maxjump', 4.0 if col == 'black' else 6.0),
                         xlim=xlim, corridor=opt.get('corridor', False), maxgap=opt.get('maxgap', 20 if col == 'black' else None),
                         join=5 if P.get('hdash') else 2)
            # keep the seed's segment and segments of >= 5 columns (gap <= 3); drop isolated specks that the
            # tracker picked up while the curve was hidden
            xs_ = sorted(part)
            segs, cur = [], []
            for x_ in xs_:
                if cur and x_ - cur[-1] > 3:
                    segs.append(cur)
                    cur = []
                cur.append(x_)
            if cur:
                segs.append(cur)
            for sg in segs:
                if len(sg) >= 5 or sg[0] - 3 <= seed[0] <= sg[-1] + 3:
                    for x_ in sg:
                        tr.setdefault(x_, part[x_])
        tr = {x_: v_ + (seed[0],) for x_, v_ in tr.items()}
        out[key] = tr
    done = {key: {x_: v_[:5] for x_, v_ in tr.items()} for key, tr in out.items()}
    res = {}
    for key, tr in done.items():
        col, seeds, ax = P['series'][key][:3]
        py = cal['r' if ax == 'R' else 'y'][0]
        px = cal['x'][0]
        xs = np.array(sorted(tr))
        if len(xs) == 0:
            raise RuntimeError(f'{name} {key}: nothing tracked')
        yc = np.array([tr[x][0] for x in xs])
        res[key] = pd.DataFrame(dict(x_px=xs, y_px=np.round(yc, 3),
                                     y_top_px=[tr[x][1] for x in xs], y_bot_px=[tr[x][2] for x in xs],
                                     n_px=[tr[x][3] for x in xs],
                                     t_s=px2v(px, xs), value=px2v(py, yc),
                                     value_max=px2v(py, np.array([tr[x][1] for x in xs], float)),
                                     value_min=px2v(py, np.array([tr[x][2] for x in xs], float))))
    return cal, res


# ------------------------------------------------------------------------------------------------- post-processing
def grid_series(df, tgrid, gapcols=4):
    """Interpolate column data onto tgrid; empty where the bracketing column gap exceeds gapcols columns."""
    t = df.t_s.values
    v = df.value.values
    x = df.x_px.values
    out = np.interp(tgrid, t, v, left=np.nan, right=np.nan)
    k = np.searchsorted(t, tgrid)
    k = np.clip(k, 1, len(t) - 1)
    gap = x[k] - x[k - 1]
    exact = np.isclose(t[np.clip(np.searchsorted(t, tgrid), 0, len(t) - 1)], tgrid)
    out[(gap > gapcols) & ~exact] = np.nan
    return out


def filled(dfs, key, order, tol_px=3.0):
    """Fill hidden columns of `key` from covering curves (drawn later, `order`) when the hidden stretch starts and ends
    within tol_px of the covering curve."""
    me = dfs[key].set_index('x_px').y_px
    later = [k for k in order[order.index(key) + 1:] if k in dfs]
    allx = np.arange(int(me.index.min()), int(max(d.x_px.max() for d in dfs.values())) + 1)
    vals = {}
    src = {}
    vis = set(me.index)
    xs_sorted = sorted(vis)
    for x in allx:
        if x in vis:
            vals[x] = me[x]
            src[x] = key
    # hidden stretches between visible columns
    for a_, b_ in zip(xs_sorted[:-1], xs_sorted[1:]):
        if b_ - a_ <= 4:
            continue
        for k in reversed(later):
            cov = dfs[k].set_index('x_px').y_px
            if a_ in cov.index and b_ in cov.index and abs(cov[a_] - me[a_]) <= tol_px and abs(
                    cov[b_] - me[b_]) <= tol_px and all(x in cov.index for x in range(a_ + 1, b_)):
                for x in range(a_ + 1, b_):
                    vals[x] = cov[x]
                    src[x] = k
                break
    # leading hidden stretch (curve hidden from t=0): fill if first visible point is on a covering curve
    first = xs_sorted[0]
    for k in reversed(later):
        cov = dfs[k].set_index('x_px').y_px
        if first in cov.index and abs(cov[first] - me[first]) <= tol_px:
            for x in range(int(cov.index.min()), first):
                if x in cov.index:
                    vals[x] = cov[x]
                    src[x] = k
            break
    # trailing hidden stretch: the curve ends its quench under the common end plateau. Fill from the covering
    # curve only once that curve is flat (|slope| < 0.3 px/column over 10 columns) and below the last visible
    # point, starting no later than 15 columns after it; the columns in between stay empty.
    last = xs_sorted[-1]
    for k in reversed(later):
        cov = dfs[k].set_index('x_px').y_px
        for xj in range(last + 1, last + 16):
            win = [x for x in range(xj, xj + 10) if x in cov.index]
            if xj in cov.index and len(win) >= 8 and cov[xj] >= me[last]:
                if abs(np.polyfit(win, cov[win].values, 1)[0]) < 0.3:
                    for x in cov.index:
                        if x >= xj and x not in vals:
                            vals[x] = cov[x]
                            src[x] = k
                    break
        else:
            continue
        break
    xs = np.array(sorted(vals))
    return xs, np.array([vals[x] for x in xs]), [src[x] for x in xs]


# ------------------------------------------------------------------------------------------------- Table 2 / Table 1
def table2():
    doc = pymupdf.open(PDF)
    t = doc[9].get_text()
    body = t[t.index('Tin, K') + 6:t.index('Conditions are based on the upstream TC station')]
    tok = [s.strip() for s in body.strip().split('\n') if s.strip()]
    rows = []
    i = 0
    while i < len(tok):
        case = int(tok[i])
        rows.append(dict(case=case, coating=tok[i + 1], Pin_psig=float(tok[i + 2]),
                         Re_in=None if tok[i + 3] == 'NA' else float(tok[i + 3].replace(',', '')),
                         G_ave_kgm2s=None if tok[i + 4] == 'NA' else float(tok[i + 4]),
                         t_end_s=float(tok[i + 5]), T_in_K=None if tok[i + 6] == 'NA' else float(tok[i + 6])))
        i += 7
    df = pd.DataFrame(rows)
    assert list(df.case) == list(range(1, 19)), df
    return df


def table1():
    """Table 1 (PDF p.7): eta_CD and M_coolant per coating and Pin; '*' marks the authors' estimated values."""
    doc = pymupdf.open(PDF)
    t = doc[6].get_text()
    body = t[t.index('Pin psig'):t.index('J.N. Chung et al.\n7')]
    tok = [s.strip() for s in body.split('\n') if s.strip()]
    pins = [100, 80, 60, 40, 30]
    out = []
    i = tok.index('0 L (no coating)')
    blocks = {'0L': i}
    for lbl in ('1 L coating', '3L coating', '4L coating'):
        blocks[lbl.replace(' ', '')[:2]] = tok.index(lbl)
    for coat, start in blocks.items():
        j = start + 1
        while j < len(tok) and tok[j] not in ('1 L coating', '3L coating', '4L coating'):
            name = tok[j]
            vals = tok[j + 1:j + 7]
            for p, v in zip(pins, vals[:5]):
                out.append(dict(coating=coat, Pin_psig=p, quantity=name, value=v))
            j += 7
    return pd.DataFrame(out)


def tsat(P_kPa):
    from CoolProp.CoolProp import PropsSI
    return PropsSI('T', 'P', P_kPa * 1e3, 'Q', 0, 'Nitrogen')


def mu_l(P_kPa):
    from CoolProp.CoolProp import PropsSI
    return PropsSI('V', 'P', P_kPa * 1e3, 'Q', 0, 'Nitrogen')


# ------------------------------------------------------------------------------------------------- build all
CASE_OF = {('0L', 100): 1, ('0L', 80): 2, ('0L', 60): 3, ('1L', 100): 4, ('1L', 80): 5, ('1L', 60): 6, ('1L', 40): 7,
           ('1L', 30): 8, ('3L', 100): 9, ('3L', 80): 10, ('3L', 60): 11, ('3L', 40): 12, ('3L', 30): 13,
           ('4L', 100): 14, ('4L', 80): 15, ('4L', 60): 16, ('4L', 40): 17, ('4L', 30): 18}
DRAW_ORDER = {'fig3a': ['TC1', 'TC2', 'TC3', 'TC4', 'TC5', 'TC6'],
              'fig3b': ['1g_TC1', '1g_TC2', '1g_TC3', 'mug_TC1', 'mug_TC2', 'mug_TC3'],
              # Fig. 5: legend order for 5a,b; 5d has no legend, the bare curves are put first (any other curve may
              # cover them)
              'fig5a': ['0L_100psig', '1L_100psig', '3L_100psig', '4L_100psig'],
              'fig5b': ['0L_80psig', '1L_80psig', '3L_80psig', '4L_80psig'],
              'fig5d': ['0L_100psig', '0L_60psig', '4L_100psig', '4L_60psig', '1L_100psig', '1L_60psig']}
FILL_SERIES = {'fig3a': ['TC1', 'TC2'], 'fig3b': ['mug_TC1', 'mug_TC2'], 'fig5a': ['0L_100psig'],
               'fig5b': ['0L_80psig'], 'fig5d': ['0L_100psig', '0L_60psig']}

SRC = ("# SOURCE: Chung, J.N., Dong, J., Wang, H., Darr, S.R., Hartwig, J.W., 'An advance in transfer line chilldown heat "
       "transfer of cryogenic propellants\n#   in microgravity using microfilm coating for enabling deep space exploration', "
       "npj Microgravity 7, 21 (2021), doi:10.1038/s41526-021-00149-5, CC BY 4.0.\n"
       "#   PDF lit/raw/found/chung2021_npj.pdf. Data availability: 'available within the paper'; the only supplement "
       "(MOESM1) is the Nature Reporting Summary, no data.\n")
GEOM = ("# RIG: UF parabolic-flight rig (Zero-G Corp. Boeing 727, 20-24 March 2017). Test section 304SS, L = 57.2 cm, "
        "OD 12.70 mm, ID 11.68 mm, horizontal (parallel to cabin floor);\n"
        "#   2.54 cm protrudes from each side of the vacuum chamber (~1 Pa). Outer-wall T-type TCs soldered at z = 14.9 cm "
        "(TC1 top, TC2 side, TC3 bottom) and z = 40.1 cm (TC4 top, TC5 side, TC6 bottom)\n"
        "#   from the test-section inlet (Methods p.9, Fig. 6c,d). PTs near each TC station (histories not published).\n")
DIG = ("# DIGITIZATION: raster figure extracted byte-for-byte from the PDF; axis calibration = LSQ fit of detected tick "
       "marks; colour-blend pixel classification + continuity tracking;\n"
       "#   per-column alpha-weighted centroid, linearly interpolated to a 0.05 s grid (empty where the curve is not "
       "visible for > 4 image columns). Script analysis/digitize_uf2017.py.\n")


def build():
    files = {}
    cals, digs = {}, {}
    for name in PANELS:
        cals[name], digs[name] = digitize_panel(name)
    t2 = table2()
    t1 = table1()

    # raw per-column file
    raw = []
    for name, d in digs.items():
        for key, df in d.items():
            q = df.copy()
            q.insert(0, 'series', key)
            q.insert(0, 'panel', name)
            raw.append(q)
    raw = pd.concat(raw, ignore_index=True)
    rawcsv = raw.rename(columns={'value': 'value_centroid', 'value_max': 'value_at_run_top',
                                 'value_min': 'value_at_run_bottom'})
    hdr = SRC + DIG + ("# RAW: one row per image column per series, before any resampling. value units: K "
                       "(temperature panels) or g/g_1g (series 'g', Fig. 3a right axis).\n"
                       "#   x_px, y_px = image pixel coordinates in lit/raw/chung2021_figs/<image>; y_top/y_bot = extent "
                       "of the selected pixel run; n_px = run length.\n")
    files['raw_columns_all_panels.csv'] = hdr + rawcsv.round(4).to_csv(index=False)

    # filled versions for overlapping Fig. 3 curves
    fills = {}
    for name in FILL_SERIES:
        cal = cals[name]
        for key in FILL_SERIES[name]:
            xs, ys, src = filled(digs[name], key, DRAW_ORDER[name])
            fills[(name, key)] = pd.DataFrame(dict(x_px=xs, t_s=px2v(cal['x'][0], xs), value=px2v(cal['y'][0], ys),
                                                   src=src))

    def gs(name, key, fill=False, tmax=None):
        df = fills[(name, key)] if fill else digs[name][key]
        g = np.round(np.arange(0, (tmax or 25.0) + 1e-9, GRID_DT), 3)
        return g, grid_series(df, g)

    def frame_of(cols, tmax):
        g = np.round(np.arange(0, tmax + 1e-9, GRID_DT), 3)
        d = pd.DataFrame({'t_s': g})
        for c, (name, key, fill) in cols.items():
            d[c] = gs(name, key, fill, tmax)[1]
        d = d.dropna(how='all', subset=list(cols))
        return d

    def bc(case):
        r = t2[t2.case == case].iloc[0]
        return (f"# TEST: Table 2 case {case}: {r.coating}, Pin = {r.Pin_psig:g} psig (supply tank setting; Tsat quoted by "
                f"the authors in Fig.5), Re_in = {r.Re_in}, G_ave = {r.G_ave_kgm2s} kg/m2/s\n"
                f"#   (time-averaged over the reduced-gravity period), t_end = {r.t_end_s} s, T_in = {r.T_in_K} K "
                f"('inlet degree of subcooling, Tin' in the text; the values are temperatures).\n"
                f"#   'Conditions are based on the upstream TC station.' No mass-flow, pressure or inlet-T history is "
                f"published.\n")

    # ---- Case 1 (bare, 100 psig, low g)
    c1 = frame_of({'Tw_TC1_top_z0149_K': ('fig3a', 'TC1', False), 'Tw_TC2_side_z0149_K': ('fig3a', 'TC2', False),
                   'Tw_TC3_bottom_z0149_K': ('fig3a', 'TC3', False), 'Tw_TC4_top_z0401_K': ('fig3a', 'TC4', False),
                   'Tw_TC5_side_z0401_K': ('fig3a', 'TC5', False), 'Tw_TC6_bottom_z0401_K': ('fig3a', 'TC6', False),
                   'Tw_TC1_filled_K': ('fig3a', 'TC1', True), 'Tw_TC2_filled_K': ('fig3a', 'TC2', True),
                   'g_z_fig3a': ('fig3a', 'g', False)}, 25.0)
    files['case01_bare_100psig_lowg_fig3a.csv'] = (
        SRC + bc(1) + GEOM + DIG +
        "# FIGURE: Fig. 3a (PDF p.4), outer-wall temperature, 6 TCs, Case 1; dashed line = z-acceleration g/g_1g "
        "(right axis, aircraft 'upward').\n"
        "# COLUMNS: t_s [s, figure time axis]; Tw_TCn_<pos>_z<m>_K [K] outer wall, visible pixels only (empty where "
        "hidden under a later-drawn curve);\n"
        "#   Tw_TC1_filled_K, Tw_TC2_filled_K: TC1 (hidden under TC2/TC3) and TC2 (hidden under TC3) with hidden stretches "
        "filled from the covering curve where the hidden curve meets it within 3 px (~2 K) at both ends\n"
        "#   (the authors state the three upstream curves 'collapsed virtually into one single curve' until ~17 s); "
        "g_z_fig3a [-]: z-acceleration (dashed; gaps are dash gaps).\n"
        "# PRIMARY wall history for Case 1 (both stations). See README for conflicts with Fig. 3b and Fig. 5a/5d.\n"
        + c1.round(3).to_csv(index=False))

    c1b = frame_of({'Tw_TC1_top_z0149_K': ('fig3b', 'mug_TC1', False),
                    'Tw_TC2_side_z0149_K': ('fig3b', 'mug_TC2', False),
                    'Tw_TC3_bottom_z0149_K': ('fig3b', 'mug_TC3', False),
                    'Tw_TC1_filled_K': ('fig3b', 'mug_TC1', True), 'Tw_TC2_filled_K': ('fig3b', 'mug_TC2', True)}, 25.0)
    files['case01_bare_100psig_lowg_fig3b.csv'] = (
        SRC + bc(1) + GEOM + DIG +
        "# FIGURE: Fig. 3b (PDF p.4), the 'three microgravity chilldown curves from Fig. 3a' re-plotted with 1-g "
        "counterparts. NB: initial T here ~285 K vs ~295 K in Fig. 3a (see README).\n"
        "# COLUMNS: as the Fig. 3a file; TC1 (red) and TC2 (olive) are hidden under TC3 (black) until ~17 s; "
        "*_filled_K = filled from the covering curve (3 px rule).\n" + c1b.round(3).to_csv(index=False))

    c1_5 = frame_of({'Tw_TC1_top_z0149_fig5a_K': ('fig5a', '0L_100psig', False),
                     'Tw_TC1_top_z0149_fig5d_K': ('fig5d', '0L_100psig', False),
                     'Tw_TC1_fig5a_filled_K': ('fig5a', '0L_100psig', True)}, 25.0)
    files['case01_bare_100psig_lowg_fig5_TC1.csv'] = (
        SRC + bc(1) + GEOM + DIG +
        "# FIGURE: Fig. 5a and Fig. 5d (PDF p.5), TC1 (top, z = 14.9 cm), labelled 'No coating layer'/'0L, 100psig'. "
        "NB: starts at ~262 K, unlike Fig. 3a TC1 (~295 K); see README.\n"
        + c1_5.round(3).to_csv(index=False))

    c2 = frame_of({'Tw_TC1_top_z0149_K': ('fig5b', '0L_80psig', False),
                   'Tw_TC1_filled_K': ('fig5b', '0L_80psig', True)}, 25.0)
    files['case02_bare_80psig_lowg_fig5b_TC1.csv'] = (
        SRC + bc(2) + GEOM + DIG + "# FIGURE: Fig. 5b (PDF p.5), TC1 outer wall (top, z = 14.9 cm), 'No coating layer', "
                                   "80 psig. Only published outer-wall history of Case 2.\n"
                                   "# Tw_TC1_filled_K: hidden stretches (under the coated-tube curves at the start) "
                                   "filled from the covering curve (3 px rule, see README).\n"
        + c2.round(3).to_csv(index=False))
    c3 = frame_of({'Tw_TC1_top_z0149_K': ('fig5d', '0L_60psig', False),
                   'Tw_TC1_filled_K': ('fig5d', '0L_60psig', True)}, 25.0)
    files['case03_bare_60psig_lowg_fig5d_TC1.csv'] = (
        SRC + bc(3) + GEOM + DIG + "# FIGURE: Fig. 5d (PDF p.5), TC1 outer wall (top, z = 14.9 cm), '0L, 60psig' (blue). "
                                   "Only published outer-wall history of Case 3; the curve runs past the 25 s axis "
                                   "limit.\n# Tw_TC1_filled_K: hidden stretches filled from the covering curve (3 px rule, "
                                   "see README).\n"
        + c3.round(3).to_csv(index=False))
    inn = frame_of({'Tw_inner_TC3_case1_fig2a_K': ('fig2a', 'TC3_inner', False),
                    'Tw_inner_TC3_case2_fig2c_K': ('fig2c', 'TC3_inner', False),
                    'Tw_inner_TC3_case3_fig2e_K': ('fig2e', 'TC3_inner', False)}, 25.0)
    files['cases01-03_bare_lowg_fig2_inner_TC3_derived.csv'] = (
        SRC + bc(1) + bc(2) + bc(3) + GEOM + DIG +
        "# FIGURE: Fig. 2a, 2c, 2e (PDF p.3): INNER-wall temperature at TC3 (bottom, z = 14.9 cm), DERIVED by the authors "
        "from the outer-wall TC via Burggraf's inverse series (Methods).\n"
        "#   Not a measurement; for cross-checks only. Annotations: case1 T_LFP 117.1 K, T_CHF 109.8 K; case2 118.8 / "
        "109 K; case3 117 / 104.6 K.\n" + inn.round(3).to_csv(index=False))

    g1 = frame_of({'Tw_TC1_top_z0149_K': ('fig3b', '1g_TC1', False), 'Tw_TC2_side_z0149_K': ('fig3b', '1g_TC2', False),
                   'Tw_TC3_bottom_z0149_K': ('fig3b', '1g_TC3', False)}, 25.0)
    files['ref28_bare_100psig_1g_horizontal_fig3b.csv'] = (
        SRC + "# TEST: 1-g horizontal 'terrestrial counterpart' of Case 1 (bare tube, Ptank = 100 psig), from the authors' "
              "ref. 28 = Chung, Darr, Dong, Wang, Hartwig, Int. J. Therm. Sci. 147, 106117 (2020).\n"
              "#   BCs are NOT in the npj paper. Ref. 28 Table 2 case 1 (bare, 100 psig) lists Re_ave 63,178 and "
              "'G_ave' 2,362 kg/m2/s (inconsistent with Re; see README); no inlet temperature or subcooling published.\n"
        + GEOM.replace('UF parabolic-flight rig (Zero-G Corp. Boeing 727, 20-24 March 2017)',
                       'UF ground rig (same test section per ref. 28 Sec. 2)')
        + DIG + "# FIGURE: Fig. 3b (PDF p.4), curves '1-g, TC1/TC2/TC3' (green/blue/purple).\n"
        + g1.round(3).to_csv(index=False))

    # coated, database only
    cols = {}
    for name in ('fig5a', 'fig5b', 'fig5c', 'fig5d', 'fig5e'):
        for key in PANELS[name]['series']:
            coat, p = key.split('_')
            if coat == '0L':
                continue
            case = CASE_OF[(coat, int(p[:-4]))]
            cols[f'case{case:02d}_{coat}_{p}_TC1_{name}_K'] = (name, key, False)
    cols = dict(sorted(cols.items()))
    co = frame_of(cols, 25.0)
    files['coated_TC1_fig5_database_only.csv'] = (
        SRC + "# DATABASE ONLY (COATED TUBES): outside the pre-registered protocol (notes/preregistration_blind2.md "
              "scope = bare tubes). FEP Teflon 959G-203 inner coating, k = 0.195 W/m/K;\n"
              "#   1L 15.33 +/- 0.6 um, 3L 45.28 +/- 0.7 um, 4L 64.8 +/- 0.7 um (Methods p.10; '1533' in the npj text is "
              "15.33 per ref. 28 Table 1). BCs per case: uf2017_test_matrix.csv.\n"
        + GEOM + DIG +
        "# FIGURE: Fig. 5a-e (PDF p.5), TC1 (top, z = 14.9 cm) outer wall. Column = case<Table 2 case>_<coating>_<Pin>_TC1_"
        "<panel>_K. Curve identity from legend (5a-c) or arrow labels (5d,e).\n"
        "#   NB: the 60 psig curves in Fig. 5d and Fig. 5e differ although labelled identically (see README).\n"
        + co.round(3).to_csv(index=False))

    # ---- test matrix
    m = t2.copy()
    m['Pin_kPa_abs_if_101.325'] = (m.Pin_psig * PSI + 101.325).round(2)
    m['Tsat_at_Pin_K_coolprop'] = [round(tsat(p), 2) for p in m['Pin_kPa_abs_if_101.325']]
    tsq = {100: 100.23, 80: 97.53, 60: 94.73, 40: 90.53, 30: 88.21}
    m['Tsat_quoted_fig5_K'] = m.Pin_psig.map(lambda p: tsq.get(int(p)))
    m['subcooling_vs_quoted_Tsat_K'] = (m.Tsat_quoted_fig5_K - m.T_in_K).round(2)
    m['Re_check_G_D_over_mu_l'] = [None if pd.isna(g) else round(g * D_IN / mu_l(p))
                                   for g, p in zip(m.G_ave_kgm2s, m['Pin_kPa_abs_if_101.325'])]
    e = t1.copy()
    for q, col in [('ηCD (%)', 'eta_CD_pct'), ('Mcoolant (kg)', 'M_coolant_kg')]:
        sub = e[e.quantity == q]
        mp = {(r.coating, r.Pin_psig): r.value for r in sub.itertuples()}
        m[col + '_table1'] = [mp.get(({'No coating': '0L'}.get(c, c.split()[0]), int(p))) for c, p in
                              zip(m.coating, m.Pin_psig)]
    figs = {1: 'Fig3a TC1-6; Fig3b TC1-3; Fig5a,5d TC1; Fig2a inner TC3', 2: 'Fig5b TC1; Fig2c inner TC3',
            3: 'Fig5d TC1; Fig2e inner TC3', 4: 'Fig4a TC1-3 (not digitized); Fig5a,5d TC1',
            5: 'Fig5b TC1', 6: 'Fig5d TC1; Fig5e TC1 (differ)', 7: 'Fig5c TC1', 8: 'Fig5e TC1',
            9: 'Fig4b TC1-3,5,6 (not digitized); Fig5a TC1', 10: 'Fig5b TC1', 11: 'none', 12: 'Fig5c TC1',
            13: 'none', 14: 'Fig4c TC1-3 (not digitized); Fig5a,5d TC1', 15: 'Fig5b TC1',
            16: 'Fig5d TC1; Fig5e TC1 (differ)', 17: 'Fig5c TC1', 18: 'Fig5e TC1'}
    m['published_wall_histories'] = m.case.map(figs)
    m['blind_set_2'] = m.case.map(lambda c: 'yes' if c <= 3 else 'no (coated; database only)')
    mhdr = (SRC + "# Table 2 (PDF p.10) transcribed by text extraction from the PDF, plus Table 1 (PDF p.7) eta_CD and "
                  "M_coolant ('*' = authors' estimate). Derived columns:\n"
                  "#   Pin_kPa_abs_if_101.325 = psig*6.894757 + 101.325 (cabin pressure not reported); "
                  "Tsat_at_Pin_K_coolprop (CoolProp 7.2.0, N2); Tsat_quoted_fig5_K = authors' value printed in Fig. 5;\n"
                  "#   subcooling = Tsat_quoted - T_in; Re_check = G_ave*D/mu_l(sat, Pin) with D = 11.68 mm, the "
                  "authors' stated definition; it does NOT reproduce their Re_in (differences up to 12 %).\n"
                  "#   The 101.325 kPa reference reproduces the authors' quoted Tsat at 100/80/40/30 psig to 0.01 K "
                  "(60 psig: 94.37 vs quoted 94.73 K).\n")
    files['uf2017_test_matrix.csv'] = mhdr + m.to_csv(index=False)

    return files, cals, digs, fills, raw


# ------------------------------------------------------------------------------------------------- QC
def qc_text(cals, digs, fills, files):
    L = []
    for name, cal in cals.items():
        F = cal['F']
        s = f"{name}: frame x {F[0]}-{F[1]} y {F[2]}-{F[3]} px; "
        for ax in ('x', 'y', 'r'):
            if ax in cal:
                p, rv, rp, n = cal[ax]
                s += f"{ax}: {abs(p[0]):.4g} units/px, {n} ticks, fit max resid {rv:.3g} units ({rp:.2f} px); "
        L.append(s)
    L.append('')

    def load(fn):
        return pd.read_csv(io.StringIO(files[fn]), comment='#')

    def cmp(a, b, ca, cb, lbl, tmask=None):
        d = (a[['t_s', ca]].rename(columns={ca: 'A'}).merge(b[['t_s', cb]].rename(columns={cb: 'B'}),
                                                              on='t_s')).dropna()
        if tmask is not None:
            d = d[tmask(d.t_s)]
        x = d.A - d.B
        if len(d) == 0:
            L.append(f'{lbl}: no overlap')
            return x
        L.append(f"{lbl}: n={len(d)}, mean {x.mean():+.2f} K, rms {np.sqrt((x ** 2).mean()):.2f} K, "
                 f"max |d| {x.abs().max():.2f} K")
        return x

    c1 = load('case01_bare_100psig_lowg_fig3a.csv')
    c1b = load('case01_bare_100psig_lowg_fig3b.csv')
    c15 = load('case01_bare_100psig_lowg_fig5_TC1.csv')
    co = load('coated_TC1_fig5_database_only.csv')
    inn = load('cases01-03_bare_lowg_fig2_inner_TC3_derived.csv')
    L.append('Repeatability (same curve digitized from two panels):')
    cmp(c15, c15, 'Tw_TC1_top_z0149_fig5a_K', 'Tw_TC1_top_z0149_fig5d_K', '  Fig5a vs Fig5d 0L 100 psig TC1, all',
        )
    cmp(c15, c15, 'Tw_TC1_top_z0149_fig5a_K', 'Tw_TC1_top_z0149_fig5d_K', '  Fig5a vs Fig5d 0L 100 psig TC1, t<17 s',
        lambda t: t < 17)
    cmp(co, co, 'case04_1L_100psig_TC1_fig5a_K', 'case04_1L_100psig_TC1_fig5d_K', '  Fig5a vs Fig5d 1L 100 psig')
    cmp(co, co, 'case14_4L_100psig_TC1_fig5a_K', 'case14_4L_100psig_TC1_fig5d_K', '  Fig5a vs Fig5d 4L 100 psig')
    L.append('Consistency between figures that the text says show the same test:')
    for tc in ('TC1', 'TC2', 'TC3'):
        ca = [c for c in c1.columns if c.startswith(f'Tw_{tc}_') and 'filled' not in c][0]
        cmp(c1, c1b, ca, ca, f'  Fig3a vs Fig3b mu-g {tc} (visible pixels)')
    cmp(c1, c1b, 'Tw_TC3_bottom_z0149_K', 'Tw_TC3_bottom_z0149_K', '  Fig3a vs Fig3b mu-g TC3, t>10 s',
        lambda t: t > 10)
    cmp(c1, c15.rename(columns={'Tw_TC1_top_z0149_fig5a_K': 'x'}), 'Tw_TC1_filled_K', 'x',
        '  Fig3a TC1(filled) vs Fig5a 0L 100 psig TC1')
    x = cmp(co, co, 'case06_1L_60psig_TC1_fig5d_K', 'case06_1L_60psig_TC1_fig5e_K', '  Fig5d vs Fig5e 1L 60 psig')
    x = cmp(co, co, 'case16_4L_60psig_TC1_fig5d_K', 'case16_4L_60psig_TC1_fig5e_K', '  Fig5d vs Fig5e 4L 60 psig')
    c2 = load('case02_bare_80psig_lowg_fig5b_TC1.csv')
    c3 = load('case03_bare_60psig_lowg_fig5d_TC1.csv')

    def shift(a, ca, b, cb, lbl):
        """Best time shift dt such that a(t) ~ b(t + dt)."""
        A = a[['t_s', ca]].dropna()
        Bq = b[['t_s', cb]].dropna()
        best = None
        for dt in np.round(np.arange(-3, 3.0001, 0.05), 2):
            v = np.interp(A.t_s + dt, Bq.t_s, Bq[cb], left=np.nan, right=np.nan)
            d = (A[ca].values - v)
            d = d[~np.isnan(d)]
            if len(d) > 50:
                r = float(np.sqrt((d ** 2).mean()))
                if best is None or r < best[0]:
                    best = (r, dt, len(d))
        L.append(f'{lbl}: best dt = {best[1]:+.2f} s, rms {best[0]:.2f} K (n={best[2]})')

    L.append('Time-shift search, a(t) ~ b(t + dt), dt in [-3, 3] s:')
    shift(c1b, 'Tw_TC3_bottom_z0149_K', c1, 'Tw_TC3_bottom_z0149_K', '  Fig3b mu-g TC3 vs Fig3a TC3')
    shift(c1b, 'Tw_TC2_filled_K', c1, 'Tw_TC2_filled_K', '  Fig3b mu-g TC2 vs Fig3a TC2 (filled)')
    shift(c15, 'Tw_TC1_top_z0149_fig5a_K', c1, 'Tw_TC1_filled_K', '  Fig5a 0L 100 psig TC1 vs Fig3a TC1 (filled)')
    shift(c15, 'Tw_TC1_top_z0149_fig5a_K', c1, 'Tw_TC3_bottom_z0149_K', '  Fig5a 0L 100 psig TC1 vs Fig3a TC3')
    shift(c2, 'Tw_TC1_top_z0149_K', inn, 'Tw_inner_TC3_case2_fig2c_K', '  Fig5b 0L 80 psig TC1 vs Fig2c case 2 inner TC3')
    shift(c3, 'Tw_TC1_top_z0149_K', inn, 'Tw_inner_TC3_case3_fig2e_K', '  Fig5d 0L 60 psig TC1 vs Fig2e case 3 inner TC3')
    shift(c15, 'Tw_TC1_top_z0149_fig5a_K', inn, 'Tw_inner_TC3_case3_fig2e_K', '  Fig5a 0L 100 psig TC1 vs Fig2e case 3 inner TC3')
    cmp(inn.rename(columns={'Tw_inner_TC3_case1_fig2a_K': 'x'}), c1, 'x', 'Tw_TC3_bottom_z0149_K',
        '  Fig2a inner TC3 minus Fig3a outer TC3 (expected <= 0 in film boiling)', lambda t: t < 16.5)
    L.append('')

    def first_below(t, v, th):
        k = np.where(v < th)[0]
        return float(t[k[0]]) if len(k) else float('nan')

    L.append('Initial value, final value (last 1 s), time of first T < 110 K, last plotted time:')
    allf = [f for f in files if f.endswith('.csv') and not f.startswith(('raw_', 'uf2017_'))]
    for fn in sorted(allf):
        d = load(fn)
        for c in d.columns:
            if c in ('t_s', 'g_z_fig3a'):
                continue
            s = d[['t_s', c]].dropna()
            if len(s) < 5:
                L.append(f'  {fn}:{c}: only {len(s)} points')
                continue
            t, v = s.t_s.values, s[c].values
            L.append(f'  {fn}:{c}: T0 {v[0]:.1f} K at t={t[0]:.2f}; Tend {v[t > t[-1] - 1].mean():.1f} K; '
                     f't(T<110) {first_below(t, v, 110):.2f} s; t_last {t[-1]:.2f} s; n {len(s)}')
    return '\n'.join(L) + '\n'


def overlays(cals, digs, fills):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    pngs = {}
    groups = {'qc_overlay_fig3.png': ['fig3a', 'fig3b'], 'qc_overlay_fig5.png': ['fig5a', 'fig5b', 'fig5c', 'fig5d',
                                                                                 'fig5e'],
              'qc_overlay_fig2.png': ['fig2a', 'fig2c', 'fig2e']}
    cyc = ['#00ffff', '#ff00ff', '#ffaa00', '#00ff00', '#ff0000', '#0000ff', '#888800']
    for fn, panels in groups.items():
        fig, axs = plt.subplots(len(panels), 1, figsize=(11, 5.2 * len(panels)))
        axs = np.atleast_1d(axs)
        for ax, name in zip(axs, panels):
            cal = cals[name]
            F = cal['F']
            a = img(PANELS[name]['img'])
            sub = a[F[2] - 10:F[3] + 10, F[0] - 10:F[1] + 10] / 255.0
            ax.imshow(sub, extent=(F[0] - 10, F[1] + 10, F[3] + 10, F[2] - 10), alpha=0.55)
            for i, (key, df) in enumerate(digs[name].items()):
                ax.plot(df.x_px, df.y_px, '.', ms=1.4, color=cyc[i % len(cyc)], label=key)
                if (name, key) in fills:
                    fdf = fills[(name, key)]
                    hid = fdf[fdf.src != key]
                    ax.plot(hid.x_px, v2px(cal['y'][0], hid.value), 'x', ms=1.5, color=cyc[i % len(cyc)], alpha=0.5)
            for m in PANELS[name]['masks']:
                mx0, mx1, my0, my1 = m[:4]
                ax.add_patch(plt.Rectangle((mx0, my0), mx1 - mx0, my1 - my0, fill=False, lw=0.6, ls=':',
                                           ec='0.5' if len(m) == 4 else 'k'))
            ax.set_xlim(F[0] - 10, F[1] + 10)
            ax.set_ylim(F[3] + 10, F[2] - 10)
            ax.set_title(f'{name}: digitized columns (dots; x = filled from covering curve) over source raster; '
                         f'dotted boxes = masks', fontsize=9)
            ax.legend(fontsize=7, loc='upper right', markerscale=6)
        fig.tight_layout()
        b = io.BytesIO()
        fig.savefig(b, dpi=110)
        plt.close(fig)
        pngs[fn] = b.getvalue()
    return pngs


def main(mode):
    info = extract_images()
    files, cals, digs, fills, raw = build()
    q = 'Embedded images (file, w, h, ext, sha256[:16]): ' + repr(info) + '\n\n' + qc_text(cals, digs, fills, files)
    files['digitization_qc.txt'] = q
    if mode == 'write':
        os.makedirs(OUT, exist_ok=True)
        for fn, txt in files.items():
            with open(OUT + fn, 'w') as fh:
                fh.write(txt)
        for fn, b in overlays(cals, digs, fills).items():
            with open(OUT + fn, 'wb') as fh:
                fh.write(b)
        print(q)
        print('wrote', len(files), 'text files to', OUT)
    else:
        bad = 0
        for fn, txt in files.items():
            p = OUT + fn
            if not os.path.exists(p) or open(p).read() != txt:
                print('DIFFERS:', fn)
                bad += 1
        print(q)
        print('check:', 'OK, all files reproduce exactly' if bad == 0 else f'{bad} files differ')
        sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'check')
