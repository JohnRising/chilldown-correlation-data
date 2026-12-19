"""Digitize the NASA GRC liquid-hydrogen vertical-upflow line-chilldown TEST DATA (data set GRC-H2 of
notes/preregistration_expansion.md, tests 1b 3b 6b 7b 8b 12b 15b 16b).

Sources
  Sakowski, Hauser, Hartwig, Kassemi, AIAA 2018-4884 author version, NTRS 20180007316
     lit/raw/found/sakowski2018_sinda_lh2_ln2_ntrs20180007316.pdf  -> Figs 29a-c, 30, 33, 35, 37, 39, 41, 43, 45
     (embedded SINDA/FLUINT EZ-XY rasters, extracted byte-for-byte with PyMuPDF to lit/raw/sakowski2018_figs/;
      PNG = lossless, JPEG = the PDF's own DCT stream, no re-encoding)
  Sakowski et al. slide deck NTRS 20180007083 -> slide 28 = Fig 30 at higher resolution (1862x888 PNG,
     lit/raw/sakowski2018_slides_figs/s28_3.png) and the per-figure test conditions (tank P, Tsat, flow level)
  LeClair, Majumdar, Hartwig, Darr, 31st Space Cryogenics Workshop 2025, NTRS 20250004455
     lit/raw/ntrs/20250004455.pdf  slides 11-14: tests 16b and 15b SD17/SD18 'Test Data' as VECTOR polylines
     (read exactly from the PDF drawing commands with page.get_drawings()); slide 15: chilldown-time table.

Method (raster figures)
  * axis calibration: dashed grid lines detected as column/row peaks of low-chroma grey pixels; a regular lattice
    (origin + spacing) is fitted robustly to the peaks; one labelled grid line per axis (read from the tick labels,
    see FIGS[...]['xa'], ['ya']) fixes the values; pixel->value is the least-squares line through all lattice
    lines; residuals are reported.
  * series separation: the measured series ('TEST SDxx') is drawn as a light-blue line (~(128,128,255)) with navy
    filled square markers (black edge).  Mask = navy squares (4x4 morphological opening of the dark-blue mask, which
    removes the <=3 px blue model line 'SF WALL (UF)') + light-blue pixels > 3 px from blue model lines + solid-black
    dense-marker bands not adjacent to the pink-filled markers of the 'PRESSURE BOUNDARY PT5' model run.  Orange,
    magenta, pink model curves excluded by colour; legend boxes detected and masked; search limited to T > 22.5 K
    (walls plateau at 25-29 K, model curves sit at 20-21.5 K).
  * curve tracking: per image column the runs of mask pixels are found; the run nearest to the linear
    extrapolation of the last tracked points is taken (continuity tracking as in digitize_kassemi2024_darr_tests.py),
    value = run midpoint (dense marker bands are symmetric about the data); jumps > MAXJ px are rejected.
  * marker centroids (actual logged samples) are detected separately as connected components of navy pixels of
    marker size; they are written to *_markers.csv for the sparsely-marked records (where the plotting program
    joins samples by straight lines).
  * resampled onto a uniform 0.1 s grid by linear interpolation; values outside the tracked span are NaN.

Usage:  .venv/bin/python analysis/digitize_grc_lh2.py write      (from chilldown-lowg/)
        .venv/bin/python analysis/digitize_grc_lh2.py check      (calibration + cross-checks only, no files)
"""
import sys, json
import numpy as np, pandas as pd
from PIL import Image

FIGD = 'lit/raw/sakowski2018_figs/'
SLD = 'lit/raw/sakowski2018_slides_figs/'
OUT = 'data/grc_lh2_upflow/'
SAK_PDF = 'lit/raw/found/sakowski2018_sinda_lh2_ln2_ntrs20180007316.pdf'
SLIDES_PDF = 'lit/raw/found/sakowski2018_sinda_lh2_slides_ntrs20180007083.pdf'
LEC_PDF = 'lit/raw/ntrs/20250004455.pdf'
DT = 0.1  # output grid [s]

# ----------------------------------------------------------------------------------------------------------------
# Figure table.  key -> raster, test id, sensor, figure number, x anchor (approx px of a labelled grid line, value),
# x grid step [s], y anchor (approx px, value [K]), y step [K].  Anchors read from the tick labels of each image.
FIGS = {
    'fig29a': dict(f='p26_0.png',  test='3b',  sd='SD17', xa=(61, 0), xs=1, ya=(588, 20), ys=10),
    'fig29b': dict(f='p26_1.jpeg', test='3b',  sd='SD18', xa=(66.6, 0), xs=1, ya=(585, 20), ys=10),
    'fig29c': dict(f='p27_0.jpeg', test='3b',  sd='SD19', xa=(77, 0), xs=1, ya=(579, 50), ys=10),
    'fig33a': dict(f='p30_0.jpeg', test='1b',  sd='SD17', xa=(72, 0), xs=2, ya=(634, 20), ys=10),
    'fig33b': dict(f='p30_1.jpeg', test='1b',  sd='SD18', xa=(68, 0), xs=1, ya=(635, 20), ys=10),
    'fig35a': dict(f='p32_0.jpeg', test='7b',  sd='SD17', xa=(86.7, 0), xs=2, ya=(578, 20), ys=10),
    'fig35b': dict(f='p32_1.jpeg', test='7b',  sd='SD18', xa=(78, 0), xs=1, ya=(589, 0), ys=10),
    'fig37a': dict(f='p34_0.jpeg', test='12b', sd='SD17', xa=(76, 0), xs=2, ya=(570, 30), ys=10),
    'fig37b': dict(f='p34_1.jpeg', test='12b', sd='SD18', xa=(74, 0), xs=1, ya=(585, 20), ys=10),
    'fig39a': dict(f='p36_0.jpeg', test='15b', sd='SD17', xa=(74, 0), xs=2, ya=(592, 20), ys=10),
    'fig39b': dict(f='p36_1.jpeg', test='15b', sd='SD18', xa=(72.7, 0), xs=1, ya=(588.5, 20), ys=10),
    'fig41a': dict(f='p38_0.jpeg', test='6b',  sd='SD17', xa=(77, 0), xs=2, ya=(588, 20), ys=10),
    'fig41b': dict(f='p38_1.jpeg', test='6b',  sd='SD18', xa=(76, 0), xs=1, ya=(584, 20), ys=10),
    'fig43a': dict(f='p40_0.jpeg', test='8b',  sd='SD17', xa=(73.7, 0), xs=1, ya=(581, 20), ys=10),
    'fig43b': dict(f='p40_1.jpeg', test='8b',  sd='SD18', xa=(66.4, 0), xs=1, ya=(588, 20), ys=10),
    'fig45a': dict(f='p42_0.jpeg', test='16b', sd='SD17', xa=(74, 0), xs=2, ya=(547, 20), ys=10),
    'fig45b': dict(f='p42_1.jpeg', test='16b', sd='SD18', xa=(74, 0), xs=2, ya=(591, 20), ys=10),
}
TESTS = ['1b', '3b', '6b', '7b', '8b', '12b', '15b', '16b']
FIGNO = {'1b': '33a,33b', '3b': '29a,29b,29c,30', '6b': '41a,41b', '7b': '35a,35b', '8b': '43a,43b',
         '12b': '37a,37b', '15b': '39a,39b', '16b': '45a,45b'}


def load(path):
    return np.asarray(Image.open(path).convert('RGB')).astype(int)


def runs(b):
    i = np.flatnonzero(np.diff(np.r_[0, b.astype(np.int8), 0]))
    return list(zip(i[::2], i[1::2]))


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


# ---------------------------------------------------------------- calibration
def grid_peaks(a, X0, X1, Y0, Y1, th=0.25):
    g = a.mean(2); ch = a.max(2) - a.min(2)
    sub = g[Y0:Y1, X0:X1]; c = ch[Y0:Y1, X0:X1]
    m = (sub < 228) & (sub > 120) & (c < 20)
    def peaks(v, off):
        idx = np.where(v > th)[0]; out = []; grp = []
        for i in idx:
            if grp and i - grp[-1] > 2:
                out.append(grp); grp = []
            grp.append(i)
        if grp: out.append(grp)
        return np.array([off + np.average(gp, weights=v[gp]) for gp in out])
    return peaks(m.mean(0), X0), peaks(m.mean(1), Y0)


def lattice(c, smin=15):
    """robust regular-lattice fit to candidate grid-line positions c; returns (p0, s, inlier positions, k)."""
    c = np.sort(np.asarray(c, float)); best = None
    d = np.diff(c); d = d[d > smin]
    for s0 in np.unique(np.round(d, 0)):
        for o in c:
            k = np.round((c - o) / s0); r = c - (o + k * s0); inl = np.abs(r) < 2.0
            if inl.sum() < 4: continue
            A = np.c_[np.ones(inl.sum()), k[inl]]; p, *_ = np.linalg.lstsq(A, c[inl], rcond=None)
            k2 = np.round((c - p[0]) / p[1]); r2 = c - (p[0] + k2 * p[1]); inl2 = np.abs(r2) < 1.5
            score = (inl2.sum(), -np.abs(r2[inl2]).mean())
            if best is None or score > best[0]:
                best = (score, p, c[inl2], k2[inl2])
    _, p, pos, k = best
    A = np.c_[np.ones(len(k)), k]; p, *_ = np.linalg.lstsq(A, pos, rcond=None)
    return p[0], p[1], pos, k


def calibrate_axis(cands, anchor_px, anchor_val, step):
    p0, s, pos, k = lattice(cands)
    ka = np.round((anchor_px - p0) / s)
    vals = anchor_val + (k - ka) * step
    cf = np.polyfit(pos, vals, 1)               # value = cf[0]*px + cf[1]
    res = vals - np.polyval(cf, pos)
    return dict(cf=cf, n=len(pos), res_max=float(np.abs(res).max()), res_rms=float(np.sqrt((res ** 2).mean())),
                per_px=float(abs(cf[0])), pos=pos, vals=vals, lat_res_px=float(np.abs(pos - (p0 + k * s)).max()))


# ---------------------------------------------------------------- legend detection
def legend_boxes(a, minlen=200):
    g = a.mean(2); H, W = g.shape; dark = g < 125; out = []
    for y in range(20, H // 2):
        for s, e in runs(dark[y]):
            if minlen <= e - s < 0.8 * W:
                # right border: vertical dark run upward from y near column e-1
                best = 0
                for x in range(e - 5, min(e + 3, W)):
                    yy = y
                    while yy > 0 and dark[yy, x]: yy -= 1
                    best = max(best, y - yy)
                if best > 40:
                    out.append((s - 4, e + 8, y - best - 4, y + 8))
    # merge duplicates
    merged = []
    for b in out:
        for m in merged:
            if abs(m[0] - b[0]) < 15 and abs(m[3] - b[3]) < 15:
                m[:] = [min(m[0], b[0]), max(m[1], b[1]), min(m[2], b[2]), max(m[3], b[3])]; break
        else:
            merged.append(list(b))
    return [tuple(m) for m in merged]


# ---------------------------------------------------------------- masks
def erode_sq(m, k):
    out = m.copy()
    for dy in range(k):
        for dx in range(k):
            out &= np.roll(np.roll(m, -dy, 0), -dx, 1)
    return out


def dilate_sq(m, k):
    out = m.copy()
    for dy in range(k):
        for dx in range(k):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def test_mask(a, k=4):
    """test series = navy square markers (kept by a k x k morphological opening of the dark-blue mask, which removes
    the <=3 px wide blue model line 'SF WALL (UF)') + the light-blue connecting line away from blue model lines."""
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    dark_blue = (B >= 50) & (R < 95) & (G < 95) & (B - R > 40)
    markers = dilate_sq(erode_sq(dark_blue, k), k)
    lines_blue = dark_blue & ~dilate(markers, 1)
    light = (B >= 215) & (R >= 95) & (R <= 215) & (G >= 95) & (G <= 215) & (np.abs(R - G) < 30) & (B - R >= 30)
    light &= ~dilate(lines_blue, 3)
    # dense marker bands can be solid black (overlapping black marker edges hide the navy fill). Black pixels are
    # kept unless they belong to the pink-filled square markers of the 'PRESSURE BOUNDARY PT5' model curve.
    pink = (R > 190) & (B > 190) & (G > 120) & (G < 230) & (R - G > 25)
    black = (a.max(2) < 60) & ~dilate(pink, 4)
    return markers | light | black, markers


def track(m, X0, X1, Y0, Y1, maxj=45, start='top', mingap=3):
    prev = []; out = []
    for x in range(X0, X1):
        ys = np.where(m[Y0:Y1, x])[0]
        if len(ys) == 0: continue
        ys = ys + Y0
        rr = np.split(ys, np.where(np.diff(ys) > mingap)[0] + 1)
        cand = [(r.min(), r.max()) for r in rr if len(r) >= 1]
        if not prev:
            c = min(cand, key=lambda r: r[0]) if start == 'top' else max(cand, key=lambda r: r[1])
        else:
            if len(prev) >= 3 and prev[-1][0] - prev[-3][0] > 0:
                slope = (prev[-1][1] - prev[-3][1]) / (prev[-1][0] - prev[-3][0])
                slope = float(np.clip(slope, -30, 30))
            else:
                slope = 0.0
            pred = prev[-1][1] + slope * (x - prev[-1][0])
            c = min(cand, key=lambda r: min(abs(r[0] - pred), abs(r[1] - pred), abs((r[0] + r[1]) / 2 - pred))
                    if not (r[0] <= pred <= r[1]) else 0)
            mid = (c[0] + c[1]) / 2
            gapx = x - prev[-1][0]
            if min(abs(c[0] - pred), abs(c[1] - pred)) > maxj + 2 * gapx and not (c[0] <= pred <= c[1]):
                continue
        prev.append((x, (c[0] + c[1]) / 2)); out.append((x, (c[0] + c[1]) / 2, c[0], c[1]))
    return np.array(out, float)


def marker_centroids(navy, X0, X1, Y0, Y1, smin=12, smax=120):
    """connected components (4-neighbour) of navy pixels with marker-like size -> centroids (sparse markers only)."""
    m = navy.copy(); m[:Y0] = False; m[Y1:] = False; m[:, :X0] = False; m[:, X1:] = False
    lab = np.zeros(m.shape, int); cur = 0; cents = []
    for y, x in zip(*np.nonzero(m)):
        if lab[y, x]: continue
        cur += 1; stack = [(y, x)]; lab[y, x] = cur; pts = []
        while stack:
            yy, xx = stack.pop(); pts.append((yy, xx))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = yy + dy, xx + dx
                if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = cur; stack.append((ny, nx))
        pts = np.array(pts)
        h = np.ptp(pts[:, 0]) + 1; w = np.ptp(pts[:, 1]) + 1
        if smin <= len(pts) <= smax and h <= 12 and w <= 12:
            cents.append((pts[:, 1].mean(), pts[:, 0].mean()))
    return np.array(cents)


# ---------------------------------------------------------------- one wall-T figure
def digitize_wall(key, verbose=False):
    F = FIGS[key]; a = load(FIGD + F['f']); H, W, _ = a.shape
    xc, yc = grid_peaks(a, 40, W - 10, 30, H - 45)
    cx = calibrate_axis(xc, F['xa'][0], F['xa'][1], F['xs'])
    cy = calibrate_axis(yc, F['ya'][0], F['ya'][1], -F['ys'])
    px_of_t = lambda t: (t - cx['cf'][1]) / cx['cf'][0]
    px_of_T = lambda T: (T - cy['cf'][1]) / cy['cf'][0]
    # plot interior: between t=0 line (or frame) and right frame; top frame .. bottom frame
    X0 = int(min(px_of_t(0), cx['pos'].min())) - 2; X1 = int(cx['pos'].max()) + 60
    X1 = min(X1, W - 12)
    # top frame = first row (25..95) where >50 % of the plot width is grey/dark (excludes the navy plot title)
    g = a.mean(2); Xa, Xb = int(px_of_t(0)) + 5, X1 - 5
    Y0 = next(y for y in range(25, 96) if (g[y, Xa:Xb] < 175).mean() > 0.5) + 1
    # lower search limit 22.5 K: the measured walls never go below ~25 K (Tsat >= 20.3 K, diode plateau 25-29 K), while
    # the model curves and the black/pink marker band of the PT5-boundary run sit at 20-21.5 K
    Y1 = min(H - 40, int(px_of_T(22.5)))
    m, navy = test_mask(a)
    boxes = legend_boxes(a)
    for (x0, x1, y0, y1) in boxes:
        m[max(0, y0):y1, max(0, x0):x1] = False; navy[max(0, y0):y1, max(0, x0):x1] = False
    tr = track(m, X0, X1, Y0, Y1)
    t = np.polyval(cx['cf'], tr[:, 0]); T = np.polyval(cy['cf'], tr[:, 1])
    Tlo = np.polyval(cy['cf'], tr[:, 3]); Thi = np.polyval(cy['cf'], tr[:, 2])
    mk = marker_centroids(navy, X0, X1, Y0, Y1)
    mk_tT = np.c_[np.polyval(cx['cf'], mk[:, 0]), np.polyval(cy['cf'], mk[:, 1])] if len(mk) else np.zeros((0, 2))
    return dict(key=key, F=F, a=a, cx=cx, cy=cy, boxes=boxes, tr=tr, t=t, T=T, Tlo=Tlo, Thi=Thi, mk=mk_tT,
                px_of_t=px_of_t, px_of_T=px_of_T, X0=X0, X1=X1, Y0=Y0, Y1=Y1)


# ---------------------------------------------------------------- Fig 30 (test 3b flow rate & pressures)
FIG30 = dict(f=SLD + 's28_3.png', f_paper=FIGD + 'p27_1.png')


def digitize_fig30(path, panels):
    a = load(path); H, W, _ = a.shape; R, G, B = a[..., 0], a[..., 1], a[..., 2]
    res = {}
    for name, P in panels.items():
        xc, yc = grid_peaks(a, P['box'][0], P['box'][1], P['box'][2], P['box'][3])
        cx = calibrate_axis(xc, P['xa'][0], P['xa'][1], P['xs'])
        cy = calibrate_axis(yc, P['ya'][0], P['ya'][1], -P['ys'])
        for s, col in P['series'].items():
            if col == 'cyan': m = (R < 90) & (G > 150) & (B > 150) & (np.abs(G - B) < 50)
            elif col == 'red': m = (R > 170) & (G < 90) & (B < 90)
            elif col == 'black': m = (a.max(2) < 85)
            elif col == 'blue': m = ((B > 170) & (R < 90) & (G < 90)) | ((R > 150) & (B > 150) & (G < 90))
            for (x0, x1, y0, y1) in P.get('mask', []) + legend_boxes(a, minlen=300):
                m[max(0, y0):y1, max(0, x0):x1] = False
            X0 = int(np.polyval(np.polyfit(cx['vals'], cx['pos'], 1), 0)) + 3
            X1 = int(P['box'][1]) - 4
            Y0, Y1 = int(cy['pos'].min()) - 25, int(cy['pos'].max()) + 2
            if col == 'black':
                m[:, :X0 + 3] = False   # left frame
            tr = track(m, X0, X1, max(Y0, P['box'][2] + 3), Y1 - 3, maxj=P.get('maxj', 30),
                       start=P['start'].get(s, 'top'))
            res[(name, s)] = dict(t=np.polyval(cx['cf'], tr[:, 0]), v=np.polyval(cy['cf'], tr[:, 1]),
                                  tr=tr, cx=cx, cy=cy, a=a)
    return res


# slide-28 version (1862x888 PNG). Panel boxes = approx frame (x0,x1,y0,y1) in px; anchors from tick labels.
F30_SLIDE = {
    'flow': dict(box=(140, 1828, 42, 402), xa=(218, 1), xs=1, ya=(320, 0.0), ys=0.002,
                 series={'mdot': 'cyan'}, start={'mdot': 'bottom'}, mask=[(938, 1740, 300, 350)], maxj=25),
    'pres': dict(box=(128, 1828, 505, 834), xa=(206, 1), xs=1, ya=(827, 100.0), ys=20,
                 series={'PT3': 'red', 'PT5': 'black', 'PT4': 'blue'},
                 start={'PT3': 'bottom', 'PT5': 'top', 'PT4': 'bottom'}, mask=[(1075, 1820, 474, 612)], maxj=20),
}
F30_PAPER = {
    'flow': dict(box=(97, 1276, 28, 282), xa=(152, 1), xs=1, ya=(223, 0.0), ys=0.002,
                 series={'mdot': 'cyan'}, start={'mdot': 'bottom'}, mask=[(655, 1215, 207, 245)], maxj=25),
    'pres': dict(box=(88, 1276, 352, 581), xa=(144, 1), xs=1, ya=(577, 100.0), ys=20,
                 series={'PT3': 'red', 'PT5': 'black', 'PT4': 'blue'},
                 start={'PT3': 'bottom', 'PT5': 'top', 'PT4': 'bottom'}, mask=[(748, 1272, 330, 430)], maxj=20),
}


# ---------------------------------------------------------------- LeClair 2025 vector traces
LEC_SLIDES = {('16b', 'SD17'): 11, ('16b', 'SD18'): 12, ('15b', 'SD17'): 13, ('15b', 'SD18'): 14}


def leclair_trace(slide):
    import pymupdf as fitz
    pg = fitz.open(LEC_PDF)[slide - 1]
    drs = pg.get_drawings()
    # axes: tick labels from page text; grid/frame from black lines
    words = pg.get_text('words')
    num = [(w[0], w[1], w[2], w[3], float(w[4])) for w in words if w[4].replace('.', '').isdigit()]
    # x labels lie just below the frame bottom; y labels left of the frame
    frame = [d for d in drs if d.get('color') == (0.0, 0.0, 0.0) and d.get('width') and d['width'] > 0.5]
    xs_frame = sorted({round(d['rect'][0], 1) for d in frame if abs(d['rect'][0] - d['rect'][2]) < 0.2 and d['rect'][3] - d['rect'][1] > 300})
    left, right = xs_frame[0], xs_frame[-1]
    hl = [d for d in frame if abs(d['rect'][1] - d['rect'][3]) < 0.2 and d['rect'][2] - d['rect'][0] > 300]
    top = min(d['rect'][1] for d in hl); bot = max(d['rect'][1] for d in hl)
    xl = [(0.5 * (w[0] + w[2]), w[4]) for w in num if w[1] > bot and w[1] < bot + 20]
    yl = [(0.5 * (w[1] + w[3]), w[4]) for w in num if w[2] < left and w[0] > left - 40]
    # snap labels to tick marks (short black lines) -> exact tick positions
    xt = sorted({round(0.5 * (d['rect'][0] + d['rect'][2]), 2) for d in frame
                 if abs(d['rect'][0] - d['rect'][2]) < 0.2 and 2 < d['rect'][3] - d['rect'][1] < 5})
    yt = sorted({round(d['rect'][1], 2) for d in frame
                 if abs(d['rect'][1] - d['rect'][3]) < 0.2 and 2 < d['rect'][2] - d['rect'][0] < 4})
    xt = sorted(set(xt + [left, right])); yt = sorted(set(yt + [top, bot]))
    xp = [min(xt, key=lambda p: abs(p - c)) for c, v in xl]; xv = [v for c, v in xl]
    yp = [min(yt, key=lambda p: abs(p - c)) for c, v in yl]; yv = [v for c, v in yl]
    cfx = np.polyfit(xp, xv, 1); cfy = np.polyfit(yp, yv, 1)
    rx = np.array(xv) - np.polyval(cfx, xp); ry = np.array(yv) - np.polyval(cfy, yp)
    # red 'Test Data' polyline: colour (1,0,0); polyline paths (>=2 segments or long), inside the frame
    pts = []
    for d in drs:
        if d.get('color') != (1.0, 0.0, 0.0) or d.get('fill') is not None: continue
        r = d['rect']
        if r[1] < top - 1: continue            # legend sample above the frame
        diag = np.hypot(r[2] - r[0], r[3] - r[1])
        if len(d['items']) < 2 and diag < 9: continue   # 'x' marker strokes
        for it in d['items']:
            if it[0] == 'l':
                pts += [(it[1].x, it[1].y), (it[2].x, it[2].y)]
    pts = np.array(sorted(set((round(x, 3), round(y, 3)) for x, y in pts)))
    pts = pts[pts[:, 0] <= right + 0.01]                   # line overruns the right frame (clipped in the plot)
    # markers: centres of the 'x' strokes
    mk = []
    for d in drs:
        if d.get('color') == (1.0, 0.0, 0.0) and len(d['items']) == 1 and d['rect'][1] >= top - 1:
            r = d['rect']
            if np.hypot(r[2] - r[0], r[3] - r[1]) < 9 and r[2] - r[0] > 3:
                mk.append((0.5 * (r[0] + r[2]), 0.5 * (r[1] + r[3])))
    mk = np.array(sorted(set((round(x, 2), round(y, 2)) for x, y in mk)))
    t = np.polyval(cfx, pts[:, 0]); T = np.polyval(cfy, pts[:, 1])
    o = np.argsort(t, kind='stable')
    return dict(t=t[o], T=T[o], mk=np.c_[np.polyval(cfx, mk[:, 0]), np.polyval(cfy, mk[:, 1])] if len(mk) else mk,
                res_x=float(np.abs(rx).max()), res_y=float(np.abs(ry).max()), sx=1 / cfx[0], sy=1 / abs(cfy[0]),
                frame=(left, right, top, bot), cfx=cfx, cfy=cfy, page=pg)


# ---------------------------------------------------------------- helpers
def resample(t, v, t0=0.0, dt=DT):
    o = np.argsort(t); t = np.asarray(t)[o]; v = np.asarray(v)[o]
    # average duplicate t
    tu, inv = np.unique(np.round(t, 4), return_inverse=True)
    vu = np.bincount(inv, v) / np.bincount(inv)
    tg = np.round(np.arange(t0, tu[-1] + 1e-9, dt), 3)
    vg = np.interp(tg, tu, vu, left=np.nan, right=np.nan)
    vg[tg < tu[0] - 1e-9] = np.nan
    return tg, vg


def t_cross(t, T, Tc):
    i = np.where(T <= Tc)[0]
    if len(i) == 0 or i[0] == 0: return np.nan
    i = i[0]; return float(np.interp(Tc, [T[i], T[i - 1]], [t[i], t[i - 1]]))


def knee_time(t, T, Tplateau_band=3.0):
    """time at which the wall first reaches (plateau + 3 K); plateau = minimum of the 1-s running median."""
    tg = np.arange(t[0], t[-1], 0.05); Tg = np.interp(tg, t, T)
    Tp = float(np.min(pd.Series(Tg).rolling(21, center=True).median().dropna()))
    return t_cross(t, T, Tp + Tplateau_band), float(Tp)


def leclair_tcd(t, T, rate=1.0, frac=0.10, win=0.71, guard=0.5):
    """LeClair 2025 slide 15: 'time until dT/dt < 1 K/s for at least 10 % of the elapsed run time'.
    Implemented as: the first time t_e such that |dT/dt| < rate throughout [(1-frac) t_e, t_e]  (t_e = end of the
    qualifying window, i.e. the time at which the condition has been met for 10 % of the elapsed time).
    dT/dt = centred difference over `win` s (0.71 s = LeClair's sample spacing). Guard: only after the wall has
    covered `guard` of its total drop (otherwise the initial flat portion would qualify at t ~ 1 s)."""
    tg = np.arange(t[0], t[-1], 0.01); Tg = np.interp(tg, t, T)
    h = int(round(win / 2 / 0.01)); d = np.full_like(Tg, np.nan)
    d[h:-h] = (Tg[2 * h:] - Tg[:-2 * h]) / (tg[2 * h:] - tg[:-2 * h])
    ok = np.abs(d) < rate
    Tg0, Tend = Tg[:20].mean(), np.median(Tg[-max(20, len(Tg) // 10):])
    t_guard = tg[np.argmax(Tg < Tg0 - guard * (Tg0 - Tend))]
    bad_t = tg[~ok]
    for i, te in enumerate(tg):
        if te < t_guard or not ok[i]: continue
        ts = (1 - frac) * te
        if ts < t_guard: continue
        if not np.any((bad_t >= ts) & (bad_t <= te)): return float(te)
    return np.nan


def compare(t1, T1, t2, T2, shift=0.0):
    lo = max(t1.min(), t2.min() + shift); hi = min(t1.max(), t2.max() + shift)
    tg = np.arange(lo, hi, 0.05)
    a = np.interp(tg, t1, T1); b = np.interp(tg - shift, t2, T2)
    return float(np.sqrt(np.mean((a - b) ** 2))), float(np.abs(a - b).max()), float(np.mean(a - b)), len(tg)


def best_shift(t1, T1, t2, T2, rng=np.arange(-3, 3.001, 0.05)):
    r = [(compare(t1, T1, t2, T2, s)[0], s) for s in rng]
    return min(r)[1]


# ---------------------------------------------------------------- raster extraction (byte-for-byte from the PDFs)
def extract_images():
    import os, pymupdf as fitz
    os.makedirs(FIGD, exist_ok=True); os.makedirs(SLD, exist_ok=True)
    d = fitz.open(SAK_PDF)
    for pn in [5, 6] + list(range(26, 44)):
        for j, info in enumerate(d[pn - 1].get_image_info(xrefs=True)):
            im = d.extract_image(info['xref'])
            fn = f"{FIGD}p{pn}_{j}.{im['ext']}"
            if not os.path.exists(fn): open(fn, 'wb').write(im['image'])
    d = fitz.open(SLIDES_PDF)
    for sn in range(27, 37):
        for j, info in enumerate(d[sn - 1].get_image_info(xrefs=True)):
            if info['width'] < 1000 or info['height'] < 300: continue
            im = d.extract_image(info['xref'])
            fn = f"{SLD}s{sn}_{j}.{im['ext']}"
            if not os.path.exists(fn): open(fn, 'wb').write(im['image'])


# ---------------------------------------------------------------- main
def run_all():
    extract_images()
    W = {k: digitize_wall(k) for k in FIGS}
    F30 = digitize_fig30(FIG30['f'], F30_SLIDE)
    F30p = digitize_fig30(FIG30['f_paper'], F30_PAPER)
    LEC = {k: leclair_trace(s) for k, s in LEC_SLIDES.items()}
    return W, F30, F30p, LEC


def report(W, F30, F30p, LEC):
    L = []
    L.append('== Axis calibration (lattice fit to detected grid lines) ==')
    L.append('fig     file          test sensor  x: n  s/px    res_max[s]  |  y: n  K/px   res_max[K]  lattice_res_px(x,y)  legend boxes')
    for k, w in W.items():
        L.append(f"{k:7s} {w['F']['f']:13s} {w['F']['test']:4s} {w['F']['sd']:5s}  {w['cx']['n']:3d} {w['cx']['per_px']:.4f} {w['cx']['res_max']:.4f}     |  "
                 f"{w['cy']['n']:3d} {w['cy']['per_px']:.3f}  {w['cy']['res_max']:.3f}       ({w['cx']['lat_res_px']:.2f},{w['cy']['lat_res_px']:.2f})   {w['boxes']}")
    for nm, R in (('fig30 slide28', F30), ('fig30 paper p27', F30p)):
        for (p, s), r in R.items():
            L.append(f"{nm:16s} {p:4s} {s:5s} x: n={r['cx']['n']} {r['cx']['per_px']:.4f} s/px res {r['cx']['res_max']:.4f} | y: n={r['cy']['n']} "
                     f"{r['cy']['per_px']:.4g}/px res {r['cy']['res_max']:.3g} | tracked {len(r['tr'])} cols t {r['t'].min():.2f}-{r['t'].max():.2f}")
    L.append('')
    L.append('== Gaps > 0.75 s between isolated plotted samples (marker centroids) during the transient (T > 35 K); sparse-marker panels only ==')
    L.append('   (inside a gap the plotted line - and hence the CSV - is a straight-line join, not data. Dense-band panels: samples <~0.1 s apart.)')
    for k, w in W.items():
        mk = w['mk'][np.argsort(w['mk'][:, 0])] if len(w['mk']) else w['mk']
        if len(mk) < 30: continue
        mk = mk[mk[:, 1] > 35]; g = np.diff(mk[:, 0]); idx = np.where(g > 0.75)[0]
        L.append(f"  {k} ({w['F']['test']} {w['F']['sd']}): " + '; '.join(f"{mk[i,0]:.2f}-{mk[i+1,0]:.2f} s ({mk[i,1]:.0f}->{mk[i+1,1]:.0f} K)" for i in idx))
    L.append('')
    L.append('== LeClair 2025 vector traces ==')
    for k, r in LEC.items():
        L.append(f"{k}: {len(r['t'])} polyline vertices, t {r['t'].min():.2f}-{r['t'].max():.2f} s, T0 {r['T'][0]:.1f} K, Tend {r['T'][-1]:.1f} K; "
                 f"{len(r['mk'])} markers; tick-label fit residual x {r['res_x']:.3g} s, y {r['res_y']:.3g} K; median vertex spacing {np.median(np.diff(np.unique(np.round(r['t'],3)))):.3f} s")
    return L


def crosschecks(W, LEC):
    L = ['', '== Cross-checks =='];  CC = {}
    # (1) Sakowski Fig45 ('16b') vs Fig33 ('1b'): duplicated test data?
    for sd, ka, kb in (('SD17', 'fig33a', 'fig45a'), ('SD18', 'fig33b', 'fig45b')):
        a, b = W[ka], W[kb]
        rms, mx, bias, n = compare(a['t'], a['T'], b['t'], b['T'])
        CC[f'dup_{sd}'] = (rms, mx, bias)
        L.append(f"Sakowski Fig33 (1b) vs Fig45 ('16b') {sd}: rms {rms:.2f} K, max {mx:.2f} K, mean {bias:+.2f} K over {n*0.05:.1f} s")
    # (2) LeClair vs Sakowski for 15b and 16b; and LeClair 16b vs Sakowski 1b
    for (test, sd), r in LEC.items():
        fk = [k for k, f in FIGS.items() if f['test'] == test and f['sd'] == sd][0]
        w = W[fk]
        s = best_shift(r['t'], r['T'], w['t'], w['T'])
        rms0, mx0, b0, _ = compare(r['t'], r['T'], w['t'], w['T'], 0.0)
        rms, mx, b, _ = compare(r['t'], r['T'], w['t'], w['T'], s)
        CC[f'lec_{test}_{sd}'] = dict(rms0=rms0, shift=s, rms=rms, mx=mx)
        L.append(f"LeClair {test} {sd} vs Sakowski {fk} ({test}): shift 0 -> rms {rms0:.1f} K (max {mx0:.1f}); best shift {s:+.2f} s -> rms {rms:.2f} K, max {mx:.2f} K, bias {b:+.2f} K")
    # (3) LeClair table chilldown times, applied to digitized Sakowski curves and LeClair traces
    TAB = {'1b': (31.27, 33.40), '16b': (20.60, 24.15), '12b': (17.77, 20.62), '6b': (12.80, 16.35), '3b': (14.22, 16.36),
           '7b': (12.08, 14.22), '15b': (9.25, 10.67), '8b': (7.11, 9.25)}
    L.append("LeClair slide-15 chilldown time ('dT/dt<1 K/s for >=10% of elapsed time') vs the same rule (leclair_tcd) applied to")
    L.append("  (a) the digitized curve decimated to LeClair's 0.7107 s sample spacing (mean +/- sd over 8 sampling phases),")
    L.append("  (b) the full-resolution digitized curve, (c) LeClair's own vector trace (15b, 16b); knee = first time within 3 K of the final plateau.")
    L.append("  test sensor  table[s]  (a)decimated      (b)full   (c)LeClair  knee[s] plateau[K]  source curve")
    TCD = {}
    for test in TESTS:
        for j, sd in enumerate(('SD17', 'SD18')):
            if test == '16b':
                r = LEC[('16b', sd)]; t, T, src = r['t'], r['T'], 'LeClair2025 vector'
            else:
                fk = [k for k, f in FIGS.items() if f['test'] == test and f['sd'] == sd][0]
                w = W[fk]; o = np.argsort(w['t']); t, T, src = w['t'][o], w['T'][o], 'Sakowski ' + fk
            dec = []
            for ph in np.arange(0, 0.71, 0.1):
                td = np.arange(t[0] + ph, t[-1], 0.7107); dec.append(leclair_tcd(td, np.interp(td, t, T)))
            dec = np.array(dec)
            tc = leclair_tcd(t, T); kn, Tp = knee_time(t, T)
            lt = leclair_tcd(LEC[(test, sd)]['t'], LEC[(test, sd)]['T']) if (test, sd) in LEC else np.nan
            dm = np.nanmean(dec) if np.any(~np.isnan(dec)) else np.nan
            TCD[(test, sd)] = dict(table=TAB[test][j], dec=dm, dec_sd=np.nanstd(dec) if np.any(~np.isnan(dec)) else np.nan,
                                   full=tc, knee=kn, plateau=Tp, lec=lt, src=src, t_end=float(t[-1]))
            L.append(f"  {test:4s} {sd}   {TAB[test][j]:6.2f}   {dm:6.2f} +/- {TCD[(test, sd)]['dec_sd']:4.2f}   {tc:6.2f}   {lt:6.2f}    {kn:6.2f}  {Tp:5.1f}   {src} (record ends {t[-1]:.1f} s)")
    # 1b SD18: Fig 33b ends at 31.6 s < tabulated 33.40 s; the Fig 45b copy of the same data runs to 45 s
    w = W['fig45b']; o = np.argsort(w['t']); t, T = w['t'][o], w['T'][o]
    dec = [leclair_tcd(np.arange(t[0] + ph, t[-1], 0.7107), np.interp(np.arange(t[0] + ph, t[-1], 0.7107), t, T)) for ph in np.arange(0, 0.71, 0.1)]
    L.append(f"  1b SD18 from the Fig 45b copy (same data, longer record): (a) {np.nanmean(dec):.2f} +/- {np.nanstd(dec):.2f} s vs table 33.40 s")
    w = W['fig45a']; o = np.argsort(w['t']); t, T = w['t'][o], w['T'][o]
    dec = [leclair_tcd(np.arange(t[0] + ph, t[-1], 0.7107), np.interp(np.arange(t[0] + ph, t[-1], 0.7107), t, T)) for ph in np.arange(0, 0.71, 0.1)]
    L.append(f"  Fig 45a ('16b' caption) SD17: (a) {np.nanmean(dec):.2f} s -> matches table 1b (31.27 s), not 16b (20.60 s)")
    ok = [(v['dec'] - v['table']) for k, v in TCD.items() if not np.isnan(v['dec'])]
    ok = np.array(ok)
    L.append(f"  (a)-table over {len(ok)} sensors: mean {ok.mean():+.2f} s, rms {np.sqrt((ok**2).mean()):.2f} s, max |{np.abs(ok).max():.2f}| s  (table resolution 0.71 s)")
    CC['tcd_dec_stats'] = (len(ok), ok.mean(), np.sqrt((ok ** 2).mean()), np.abs(ok).max())
    return L, CC, TCD


# ---------------------------------------------------------------- outputs
SOURCE_HDR = ("# SOURCE (figures): Sakowski, B.A., Hauser, D.M., Hartwig, J.W., Kassemi, M., 'Validation of Heat Transfer Correlations in Line Chill-down Tests of\n"
              "#   Cryogenic Fluid in SINDA/FLUINT', AIAA 2018-4884 (AIAA Propulsion & Energy Forum 2018), author version NASA NTRS 20180007316;\n"
              "#   PDF lit/raw/found/sakowski2018_sinda_lh2_ln2_ntrs20180007316.pdf; slides NTRS 20180007083 (lit/raw/found/sakowski2018_sinda_lh2_slides_ntrs20180007083.pdf).\n"
              "# ORIGINAL TESTS: Hartwig, J.W., et al., NASA GRC SMiRF LH2 transfer-line chilldown campaign ('b' series; Hartwig et al. IJHMT 137 (2019) 703-713 and\n"
              "#   IJHMT 156 (2020) 119204 [not in lit/raw]); test matrix as in Ellis et al. IJHMT 272 (2027) 129522, Table 1.\n"
              "# DATA AVAILABILITY: no public numeric time series found; curves digitized from the published figures (test-data series only, no model curves).\n")
GEOM_HDR = ("# FLUID: LH2. Tank liquid conditioned to Tsat_initial, then He-pressurized (subcooled 1.0-2.7 K w.r.t. tank P); line-inlet T NOT measured; treated as\n"
            "#   saturated by Ellis 2027 Table 2 ('Tsat - Tinlet: 0 K') and Sakowski's SINDA model (quality 0 at PT3). GRAVITY: 1 g, VERTICAL UPFLOW.\n"
            "#   Continuous ('trickle') flow, single inlet-valve opening (Ellis 2027 Table 1 'Continuous'); bare tube.\n"
            "# GEOMETRY (Sakowski Table 2, vertical portion): 304 SS, OD 12.70 mm, ID 10.21 mm (wall 1.245 mm), vertical section 2.29 m incl. 0.15 m sight-glass (SG) can\n"
            "#   -> SS pipe 2.14 m; SS tubing mass 0.770 kg; SG can total 1.932 kg (effective 0.580 kg); flow-control manifold 11.4 kg (4 orifices, 6 valves, 6 blocks);\n"
            "#   total effective vertical-line mass 2.758 kg; vent ~31 m downstream of SD23/PT4. Vacuum chamber 1.33e-7 kPa, cryoshroud 250 K (Hartwig & Vera 2015).\n"
            "# SENSORS (distance from 'inlet' per Sakowski Table 2 = reference used by Ellis 2027 L/D 36-202): PT3 0.308 m; SD17 0.371 m (outer wall, SS pipe);\n"
            "#   SD18 1.286 m (outer wall, SS pipe); SD19 2.064 m (on the PYREX sight glass, not SS; Hartwig & Vera 2015, Umemura 2019); SD23 (stream T) & PT4 2.29 m;\n"
            "#   PT5 upstream of the valve manifold (outside the vertical line); flow meter (liquid, upstream, in the horizontal line). Sakowski Fig 3 inset gives\n"
            "#   distances from SD16/valve 2 instead: PT3 6.51 cm, SD17 13.1 cm, SD18 104.5 cm, SD19 182.2 cm, top 205.6 cm (= Table 2 minus ~0.24 m).\n"
            "#   SD = silicon skin diode on the OUTER wall.\n")


def write(W, F30, F30p, LEC, TCD, CC, L):
    import os
    os.makedirs(OUT, exist_ok=True)
    COND = {  # Ellis 2027 Table 1; slide labels (Sakowski slides 27-35) where present
        '1b': (207, 101, 20.3, 36.5, 'MED'), '7b': (207, 101, 20.3, 36.5, 'HIGH'), '16b': (207, 138, 21.4, 38.5, 'MED'),
        '3b': (207, 138, 21.4, 38.5, 'HIGH'), '12b': (276, 207, 22.9, 41.2, 'MED'), '15b': (276, 207, 22.9, 41.2, 'HIGH'),
        '6b': (345, 276, 24.2, 43.6, 'MED'), '8b': (345, 276, 24.2, 43.6, 'HIGH')}
    RE = {'1b': 40340, '16b': 58296, '12b': 78825, '6b': 91642, '3b': 126620, '7b': 148420, '15b': 209400, '8b': 247010}
    # nominal per-leg flow rates (Hartwig & Vera 2015 Table 1, GFSSP cases; matched by condition, NOT by test id)
    HV = {('MED', 20.3): 0.69, ('HIGH', 20.3): 1.59, ('MED', 21.4): 0.66, ('MED', 22.9): 0.86, ('MED', 24.2): 1.01}
    rows = []
    # 3b flow & pressure series (slide-28 raster)
    f30 = {}
    for (p, s), r in F30.items():
        tg, vg = resample(r['t'], r['v'])
        f30[s] = (tg, vg)
    for test in TESTS:
        cols = {}
        for sd in ('SD17', 'SD18', 'SD19'):
            ks = [k for k, f in FIGS.items() if f['test'] == test and f['sd'] == sd]
            if ks and not (test == '16b'):
                w = W[ks[0]]; tg, vg = resample(w['t'], w['T']); cols[f'Tw_{sd}_K'] = (tg, vg)
        if test == '16b':   # Sakowski Fig 45 test data duplicate Fig 33 (1b) -> use LeClair 2025 vector traces of 16b
            for sd in ('SD17', 'SD18'):
                r = LEC[('16b', sd)]; tg, vg = resample(r['t'], r['T']); cols[f'Tw_{sd}_K'] = (tg, vg)
        if test == '3b':
            cols['mdot_kg_s'] = f30['mdot']; cols['P_PT3_kPa'] = f30['PT3']; cols['P_PT4_kPa'] = f30['PT4']; cols['P_PT5_kPa'] = f30['PT5']
        tend = max(c[0][-1] for c in cols.values())
        tg = np.round(np.arange(0, tend + 1e-9, DT), 3)
        df = pd.DataFrame({'t_s': tg})
        for c in ('Tw_SD17_K', 'Tw_SD18_K', 'Tw_SD19_K', 'mdot_kg_s', 'P_PT3_kPa', 'P_PT4_kPa', 'P_PT5_kPa'):
            if c in cols:
                t0, v0 = cols[c]; df[c] = np.interp(tg, t0, v0, left=np.nan, right=np.nan)
                df.loc[(tg < t0[0] - 1e-9) | (tg > t0[-1] + 1e-9), c] = np.nan
                df.loc[np.isin(np.round(tg, 3), np.round(t0[np.isnan(v0)], 3)), c] = np.nan
            else:
                df[c] = np.nan
        tp, ps, tsat, tsatR, lvl = COND[test]
        figs = FIGNO[test]
        if test == '16b':
            src_line = ("# THIS FILE (16b): Tw_SD17/SD18 from LeClair, Majumdar, Hartwig, Darr, 'Nodal Modeling of Cryogenic Chilldown of a Liquid Hydrogen Transfer Line',\n"
                        "#   31st Space Cryogenics Workshop 2025, NTRS 20250004455 (lit/raw/ntrs/20250004455.pdf) slides 11-12 'SD17/SD18 K Test Data', VECTOR polylines read\n"
                        "#   exactly from the PDF drawing commands. NOT from Sakowski Fig 45: its test-data curves are identical to Fig 33 (test 1b) within digitization\n"
                        f"#   error (rms {CC['dup_SD17'][0]:.2f} K SD17, {CC['dup_SD18'][0]:.2f} K SD18) and disagree with LeClair's 16b; see README. Time axis = LeClair 'relative time'.\n")
        else:
            src_line = f"# THIS FILE ({test}): Sakowski Figs {figs} ('TEST SDxx' series{'; Fig 30 FLOW RATE (TEST DATA), TEST DATA PT3/PT4/PT5' if test=='3b' else ''}).\n"
        bc = (f"# CONDITIONS (Ellis 2027 Table 1): tank pressure {tp} kPa, initial Psat {ps} kPa, initial Tsat {tsat} K [{tsatR} R], continuous flow, flow level {lvl}"
              f"{' (also on Sakowski slides 27/31/33/35)' if test in ('3b','16b','8b','6b') else ''}.\n"
              f"#   Re (LeClair 2025 slide 15) = {RE[test]}. Initial wall T = first value of each column (heaters reset line to ~250 K; cryoshroud 250 K).\n")
        if test == '3b':
            bc += ("#   mdot = measured liquid flow (flow meter upstream of the valve manifold, Sakowski: 'flow rate measured upstream'; used as the SINDA inlet BC at SD16);\n"
                   "#   plotted as straight segments between sparse samples (zig-zag 5-13 s) -> see README. PT3 = line pressure at 0.308 m (inlet BC in SINDA), PT4 = exit\n"
                   "#   pressure at 2.29 m (SINDA outlet BC; the 'LUMP 9999' model curve overlies it and equals it by construction), PT5 = upstream of the valve manifold.\n")
        else:
            bc += "#   mdot, PT3, PT4, PT5 histories NOT PLOTTED for this test in any source found (NaN columns).\n"
        cols_line = ("# COLUMNS: t_s [s, figure time axis]; Tw_SD17_K, Tw_SD18_K [K] outer-wall skin diodes on SS pipe; Tw_SD19_K [K] skin diode on PYREX sight glass (3b only);\n"
                     "#   mdot_kg_s [kg/s]; P_PT3_kPa, P_PT4_kPa, P_PT5_kPa [kPa abs as labelled 'PRESSURE (KPA)']. NaN = not plotted / outside plotted span.\n")
        if test == '16b':
            dig = (f"# DIGITIZATION: exact vector vertices (calibration from tick labels; residual <= {max(LEC[('16b','SD17')]['res_y'],LEC[('16b','SD18')]['res_y']):.2g} K); vertices ~0.7 s apart\n"
                   "#   (LeClair's plotted test data are decimated to ~0.711 s, not the raw DAQ rate; agree with Sakowski 15b to 0.8 K rms); linear interpolation to 0.1 s.\n")
        else:
            w = W[[k for k, f in FIGS.items() if f['test'] == test][0]]
            dig = (f"# DIGITIZATION: analysis/digitize_grc_lh2.py; raster, grid-lattice calibration (~{w['cy']['per_px']:.2f} K/px, ~{w['cx']['per_px']:.3f} s/px);\n"
                   "#   colour mask of the test series + continuity tracking; linear interpolation to 0.1 s. Error: see README (typ. +/-1 K, knee timing +/-0.1 s).\n")
        with open(f'{OUT}test{test}_LH2_upflow.csv', 'w') as fh:
            fh.write(SOURCE_HDR + src_line + GEOM_HDR + bc + cols_line + dig)
            df.round({'t_s': 3, 'Tw_SD17_K': 2, 'Tw_SD18_K': 2, 'Tw_SD19_K': 2, 'mdot_kg_s': 6,
                      'P_PT3_kPa': 2, 'P_PT4_kPa': 2, 'P_PT5_kPa': 2}).to_csv(fh, index=False, na_rep='NaN')
        # case row
        T0 = {sd: (df[f'Tw_{sd}_K'].dropna().iloc[0] if df[f'Tw_{sd}_K'].notna().any() else np.nan) for sd in ('SD17', 'SD18', 'SD19')}
        Tend = {sd: (df[f'Tw_{sd}_K'].dropna().iloc[-1] if df[f'Tw_{sd}_K'].notna().any() else np.nan) for sd in ('SD17', 'SD18', 'SD19')}
        mmean = float(df['mdot_kg_s'].mean()) if test == '3b' else np.nan
        mend = float(df['mdot_kg_s'].dropna().iloc[-10:].mean()) if test == '3b' else np.nan
        hv = HV.get((lvl, tsat), np.nan)
        import CoolProp.CoolProp as CP
        mu = CP.PropsSI('V', 'P', ps * 1e3, 'Q', 0, 'ParaHydrogen')
        m_re = RE[test] * mu * np.pi * 0.01021 / 4
        Tsat_tank = CP.PropsSI('T', 'P', tp * 1e3, 'Q', 0, 'ParaHydrogen')
        Tsat_ps = CP.PropsSI('T', 'P', ps * 1e3, 'Q', 0, 'ParaHydrogen')
        rows.append(dict(test=test, status=('digitized (wall T: LeClair 2025 vector; Sakowski Fig45 test data = duplicate of 1b)' if test == '16b'
                                             else 'digitized'),
                         sakowski_figs=figs, other_source=('LeClair2025 slides 11-12 (used), 15' if test == '16b' else
                                                           'LeClair2025 slides 13-14 (cross-check), 15' if test == '15b' else 'LeClair2025 slide 15'),
                         quantities=';'.join(c for c in df.columns[1:] if df[c].notna().any()),
                         t_end_s=float(df['t_s'].iloc[-1]),
                         Tw0_SD17_K=round(T0['SD17'], 1), Tw0_SD18_K=round(T0['SD18'], 1), Tw0_SD19_K=round(T0['SD19'], 1) if not np.isnan(T0['SD19']) else np.nan,
                         Tw_end_SD17_K=round(Tend['SD17'], 1), Tw_end_SD18_K=round(Tend['SD18'], 1),
                         inlet_state=('bulk liquid at Tsat_initial (subcooled w.r.t. tank P); line-inlet T not measured; treated as saturated by Ellis 2027 T2 '
                                      '(Tsat-Tin=0), Sakowski SINDA (x=0 at PT3), Umemura 2019 (0.25 K subcool)'), Psat_initial_kPa=ps, Tsat_initial_K=tsat,
                         tank_pressure_kPa=tp, flow_level=lvl, continuous=True,
                         Tsat_at_tank_pressure_K=round(Tsat_tank, 2), subcooling_in_tank_K=round(Tsat_tank - Tsat_ps, 2),
                         mdot_mean_digitized_kg_s=round(mmean, 5) if not np.isnan(mmean) else np.nan,
                         mdot_end_digitized_kg_s=round(mend, 5) if not np.isnan(mend) else np.nan,
                         mdot_from_Re_kg_s=round(m_re, 5),
                         mdot_nominal_HV2015_kg_s=round(hv / 60, 5) if not np.isnan(hv) else np.nan,
                         Re_LeClair2025=RE[test],
                         tcd_SD17_LeClair_s=TCD[(test, 'SD17')]['table'], tcd_SD18_LeClair_s=TCD[(test, 'SD18')]['table'],
                         tcd_rule_on_digitized_SD17_s=round(TCD[(test, 'SD17')]['dec'], 2),
                         tcd_rule_on_digitized_SD18_s=round(TCD[(test, 'SD18')]['dec'], 2),
                         knee_SD17_s=round(TCD[(test, 'SD17')]['knee'], 2), knee_SD18_s=round(TCD[(test, 'SD18')]['knee'], 2),
                         bc_histories=('mdot(t), PT3(t), PT4(t), PT5(t) published (Fig 30)' if test == '3b' else
                                       'NO mdot/pressure histories published; only Re (LeClair) + tank P / Psat / flow level (Ellis T1)')))
    cases = pd.DataFrame(rows)
    with open(f'{OUT}grc_lh2_cases.csv', 'w') as fh:
        fh.write("# GRC-H2 pre-registered cases (notes/preregistration_expansion.md §2). Sources: Ellis 2027 Table 1 (tank P, Psat, Tsat, flow level, method),\n"
                 "#   LeClair 2025 slide 15 (Re, chilldown times by 'dT/dt<1 K/s for >=10% of elapsed time'), digitized curves (initial/final wall T, mean mdot 3b).\n"
                 "# mdot_nominal_HV2015_kg_s: Hartwig & Vera 2015 Table 1 GFSSP-case flow rate for the same flow leg and Tsat (kg/min / 60) - nominal, NOT\n"
                 "#   the measured value of this test id. tcd_rule_on_digitized_*: LeClair's rule re-applied to the digitized curve decimated to 0.7107 s\n"
                 "#   (cross-check, see README); knee_*: first time within 3 K of the wall plateau. mdot_from_Re_kg_s = Re*pi*D*mu_l/4 with D = 10.21 mm and\n"
                 "#   mu_l = saturated-liquid parahydrogen viscosity at Psat_initial (CoolProp) - an INTERPRETATION of LeClair's Re (definition not stated);\n"
                 "#   for 3b it is 1.23x the digitized end-of-record flow (still rising) and 2.1x the record mean -> Re appears to be a late-time/steady value.\n"
                 "#   Tsat_at_tank_pressure_K, subcooling_in_tank_K: parahydrogen (CoolProp), liquid conditioned to Tsat_initial then He-pressurized.\n")
        cases.to_csv(fh, index=False, na_rep='NaN')
    # sparse markers (actual plotted samples) per figure
    mk_rows = []
    for k, w in W.items():
        for t, T in w['mk']:
            mk_rows.append(dict(fig=k, test=w['F']['test'], sensor=w['F']['sd'], t_s=round(t, 3), T_K=round(T, 2)))
    pd.DataFrame(mk_rows).to_csv(f'{OUT}sakowski_marker_centroids.csv', index=False)
    # raw per-column tracks (all Sakowski panels, incl. Fig 45 = 'duplicate' set, kept for transparency)
    raw = []
    for k, w in W.items():
        for (x, y, ylo, yhi), t, T, Tl, Th in zip(w['tr'], w['t'], w['T'], w['Tlo'], w['Thi']):
            raw.append(dict(fig=k, test_label=w['F']['test'], sensor=w['F']['sd'], t_s=round(t, 4), T_K=round(T, 2),
                            T_min_in_column=round(Tl, 2), T_max_in_column=round(Th, 2)))
    for (p, s), r in F30.items():
        for t, v in zip(r['t'], r['v']):
            raw.append(dict(fig='fig30_slide28', test_label='3b', sensor=s, t_s=round(t, 4), T_K=np.nan, value=v))
    pd.DataFrame(raw).to_csv(f'{OUT}raw_column_tracks.csv', index=False)
    for (test, sd), r in LEC.items():
        pd.DataFrame({'t_s': np.round(r['t'], 4), 'T_K': np.round(r['T'], 3)}).to_csv(
            f'{OUT}leclair2025_{test}_{sd}_vector_vertices.csv', index=False)
    with open(f'{OUT}digitization_report.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    qc(W, F30, F30p, LEC)


def qc(W, F30, F30p, LEC):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    for test in TESTS:
        keys = [k for k, f in FIGS.items() if f['test'] == test]
        extra = 2 if test in ('3b',) else (2 if test in ('15b', '16b') else 0)
        n = len(keys) + extra
        fig, ax = plt.subplots(n, 1, figsize=(13, 6.3 * n))
        ax = np.atleast_1d(ax); i = 0
        for k in keys:
            w = W[k]; ax[i].imshow(w['a'])
            ax[i].plot(w['tr'][:, 0], w['tr'][:, 1], 'r-', lw=0.8, label='digitized test data')
            if len(w['mk']): ax[i].plot(w['px_of_t'](w['mk'][:, 0]), w['px_of_T'](w['mk'][:, 1]), 'o', mfc='none', mec='lime', ms=5, mew=0.8, label='marker centroids')
            ax[i].plot(w['cx']['pos'], np.full(len(w['cx']['pos']), w['cy']['pos'].max() + 8), 'c|', ms=10)
            ax[i].plot(np.full(len(w['cy']['pos']), w['px_of_t'](0) - 8), w['cy']['pos'], 'c_', ms=10)
            for (x0, x1, y0, y1) in w['boxes']:
                ax[i].add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec='orange', lw=1))
            ttl = f"Sakowski {k} ({FIGS[k]['f']}) test {test} {FIGS[k]['sd']}"
            if test == '16b': ttl += '  [NOT USED: test data identical to Fig 33 = test 1b]'
            ax[i].set_title(ttl, fontsize=9); ax[i].legend(fontsize=7, loc='lower left'); ax[i].axis('off'); i += 1
        if test == '3b':
            for pnl in ('flow', 'pres'):
                ss = [s for (p, s) in F30 if p == pnl]; r0 = F30[(pnl, ss[0])]
                ax[i].imshow(r0['a'])
                for s, c in zip(ss, ['r', 'lime', 'orange']):
                    tr = F30[(pnl, s)]['tr']; ax[i].plot(tr[:, 0], tr[:, 1], '-', color=c, lw=0.8, label=s)
                ax[i].set_title(f'Fig 30 (slide 28 raster) panel {pnl}', fontsize=9); ax[i].legend(fontsize=7); ax[i].axis('off'); i += 1
        if test in ('15b', '16b'):
            for sd in ('SD17', 'SD18'):
                r = LEC[(test, sd)]; pg = r['page']
                import pymupdf as fitz
                zoom = 3; pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom))
                img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]
                ax[i].imshow(img)
                xp = (r['t'] - r['cfx'][1]) / r['cfx'][0]; yp = (r['T'] - r['cfy'][1]) / r['cfy'][0]
                ax[i].plot(xp * zoom, yp * zoom, 'c-', lw=0.8, label='extracted vector test data')
                if test == '15b':
                    w = W[[k for k, f in FIGS.items() if f['test'] == test and f['sd'] == sd][0]]
                    s = best_shift(r['t'], r['T'], w['t'], w['T'])
                    ax[i].plot(((w['t'] - s) - r['cfx'][1]) / r['cfx'][0] * zoom, (w['T'] - r['cfy'][1]) / r['cfy'][0] * zoom,
                               'k--', lw=0.8, label=f'Sakowski-digitized (shifted {s:+.2f} s)')
                else:
                    w = W['fig33a' if sd == 'SD17' else 'fig33b']
                    ax[i].plot((w['t'] - r['cfx'][1]) / r['cfx'][0] * zoom, (w['T'] - r['cfy'][1]) / r['cfy'][0] * zoom,
                               'k--', lw=0.8, label='Sakowski Fig 33/45 test data (=1b), unshifted')
                ax[i].set_xlim(r['frame'][0] * zoom - 40, r['frame'][1] * zoom + 40); ax[i].set_ylim(r['frame'][3] * zoom + 40, r['frame'][2] * zoom - 40)
                ax[i].set_title(f'LeClair 2025 test {test} {sd} (vector render)', fontsize=9); ax[i].legend(fontsize=7); ax[i].axis('off'); i += 1
        plt.tight_layout(); plt.savefig(f'{OUT}qc_overlay_{test}.png', dpi=75); plt.close()
    # summary plot of all digitized series
    fig, ax = plt.subplots(1, 2, figsize=(14, 5))
    for test in TESTS:
        df = pd.read_csv(f'{OUT}test{test}_LH2_upflow.csv', comment='#')
        for j, sd in enumerate(('SD17', 'SD18')):
            ax[j].plot(df.t_s, df[f'Tw_{sd}_K'], label=test)
    for j, sd in enumerate(('SD17', 'SD18')):
        ax[j].set_title(f'{sd} (digitized test data)'); ax[j].set_xlabel('t [s]'); ax[j].set_ylabel('T [K]'); ax[j].legend(fontsize=7)
    plt.tight_layout(); plt.savefig(f'{OUT}qc_all_tests.png', dpi=80); plt.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    W, F30, F30p, LEC = run_all()
    L = report(W, F30, F30p, LEC)
    L2, CC, TCD = crosschecks(W, LEC); L += L2
    # Fig 30 slide vs paper raster agreement
    L.append('Fig 30: slide-28 raster vs paper raster (independent digitization of the same plot):')
    for key in F30:
        a, b = F30[key], F30p[key]
        rms, mx, bias, n = compare(a['t'], a['v'], b['t'], b['v'])
        L.append(f"  {key[1]:5s} rms {rms:.4g}, max {mx:.4g}, mean {bias:+.3g}")
    print('\n'.join(L))
    if mode == 'write':
        write(W, F30, F30p, LEC, TCD, CC, L)
