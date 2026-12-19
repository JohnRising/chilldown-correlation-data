"""Digitize Campi, Chi, De Zubay, Holmgren & Vetere, 'Transient two-phase heat transfer and flow characteristics of
liquid hydrogen', Westinghouse Astronuclear Laboratory WANL-TNR-102 (April 1963), NASA-CR-71087, NTRS 19660010244
(data set WANL-H2 of notes/preregistration_blind2.md).

Source
  lit/raw/ntrs/19660010244.pdf  (NTRS download; git-ignored).  The PDF is an Acrobat-Capture scan: every page is a
  single 300 dpi bilevel CCITT G4 (K=-1) image with /Decode [1 0].  The page images are decoded without any
  resampling: the G4 stream is wrapped byte-for-byte in a TIFF container and decoded by Pillow/libtiff, then the
  PDF's /Decode [1 0] inversion is applied.  The decoded pages used here are written as 1-bit PNG (lossless) to
  lit/raw/wanl1963_figs/p<pdf page>.png.  PDF page = report page + 7 (report page -53- = PDF page 60).

Figures used (all raster, black-on-white, hand-drafted on graph paper; markers are stencil symbols)
  Fig 20 (PDF p76)  LH2 wall temperature histories: copper tube (W = 3.3e-3 lb/s, outer wall, one station) and
                    aluminium tube (W = 4.8e-3 lb/s, one plane, three depths 0.07/0.18/0.34 in from the outer wall)
  Fig 6  (PDF p62)  copper tube: LH2 time constant vs flow ('measured' and 'measured and corrected for delay')
  Fig 7  (PDF p63)  aluminium tube: time constant vs flow (WANL tests, LASL tests, computer solutions)
  Fig 12 (PDF p68)  'typical' inlet stream (fluid) temperature history (run not identified) - line trace
  Figs 8-11 (PDF p64-67)  cold-GH2 run 1-GH-1 (single phase, outside the LH2 protocol set): exit wall & fluid T
                    (Fig 8 and, independently re-plotted, Fig 10), pressures and pressure drops (Fig 9), test-section
                    pressure drop (Fig 11, re-plot of Fig 9 filled circles)

Method
  * axis calibration: every labelled grid line (and the frame lines that carry a labelled value) is refined in the
    image by fitting a straight line x = a + b*y (or y = a + b*x) to the centre of its dark run in every pixel row
    (column) - this measures the scan skew (b ~ 0.3-0.6 deg).  Pixel -> value is piecewise linear between the
    refined grid lines, evaluated at the point's own row/column (exact at every grid line, corrects skew and
    the non-uniform spacing of the printed graph paper).  A single global affine fit to all grid-line
    intersections is also made; its residuals are reported as the scan/paper distortion.
  * markers: templates are the figure's own legend glyphs (Figs 7-11, 20) or an isolated plotted marker (Fig 6).
    Score = fraction of template ink pixels that are black minus the fraction of black (not yet explained)
    pixels inside the template's holes (open symbols).  Greedy 'explain-away' detection: the best-scoring symbol
    is accepted, its ink pixels are marked explained, and scores are updated locally; grid lines are
    pre-explained.  Pass 1 (strict thresholds) then pass 2 (relaxed, for overlapping symbols).  Every detection
    was then inspected on the QC overlays (template outlines drawn at the detected positions); the curation
    lists CURATE[...] (rejections, relabels and manual seeds) are applied explicitly and printed by `check`.
    A marker's position is the centre of its template bounding box.
  * line trace (Fig 12): per image column, the black pixels of the trace (grid lines removed) give the min/max
    of the plotted line in that column (the trace is a dense polyline with near-vertical spikes).
  * units: degR * 5/9 -> K; lb/s * 0.45359237 -> kg/s; psi * 6.894757293 -> kPa; in * 0.0254 -> m.

Usage (from chilldown-lowg/):
  .venv050/bin/python analysis/digitize_wanl_lh2.py write   # extract pages, digitize, write data/wanl_lh2_smallbore/
  .venv050/bin/python analysis/digitize_wanl_lh2.py check   # calibration, detections, cross-checks; writes nothing
"""
import sys, io, re, struct, hashlib, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.signal import fftconvolve

PDF = 'lit/raw/ntrs/19660010244.pdf'
FIGD = 'lit/raw/wanl1963_figs/'
OUT = 'data/wanl_lh2_smallbore/'
PAGES = [20, 22, 31, 35, 60, 62, 63, 64, 65, 66, 67, 68, 76]   # PDF pages decoded (tables, Fig 4, Figs 6-12, Fig 20)

R2K = 5.0 / 9.0
LB2KG = 0.45359237
PSI2KPA = 6.894757293
IN2M = 0.0254


# ------------------------------------------------------------------------------------------- PDF page extraction
def _pdf_objects(b):
    objs = {}
    for m in re.finditer(rb'(?<![0-9])(\d+) 0 obj', b):
        objs[int(m.group(1))] = m.end()
    return objs


def extract_pages(pages=PAGES, save=True):
    """Decode the CCITT G4 page images of the PDF (no resampling); returns {pdf_page: bool array (True = black)}."""
    b = open(PDF, 'rb').read()
    objs = _pdf_objects(b)

    def body(n):
        s = objs[n]; return b[s:b.find(b'endobj', s)]

    def stream(n):
        d = body(n); i = d.find(b'stream'); dic = d[:i]
        L = re.search(rb'/Length (\d+)( 0 R)?', dic); ln = int(L.group(1))
        if L.group(2): ln = int(body(ln).strip())
        j = i + 6
        j += 2 if d[j:j + 2] == b'\r\n' else 1
        return dic, d[j:j + ln]

    root = int(re.search(rb'/Root (\d+) 0 R', b).group(1))
    top = int(re.search(rb'/Pages (\d+) 0 R', body(root)).group(1))

    def kids(n):
        d = body(n)
        if re.search(rb'/Type\s*/Pages', d):
            out = []
            for k in re.findall(rb'(\d+) 0 R', re.search(rb'/Kids\s*\[([^\]]*)\]', d).group(1)):
                out += kids(int(k))
            return out
        return [n]

    plist = kids(top)
    out = {}
    for pg in pages:
        d = body(plist[pg - 1])
        (name, on), = re.findall(rb'/(\w+) (\d+) 0 R', re.search(rb'/XObject\s*<<([^>]*)>>', d).group(1))
        dic, data = stream(int(on))
        assert b'/CCITTFaxDecode' in dic and re.search(rb'/K -1', dic) and b'/Decode [ 1 0 ]' in dic
        w = int(re.search(rb'/Columns (\d+)', dic).group(1)); h = int(re.search(rb'/Rows (\d+)', dic).group(1))
        ents = [(256, 4, w), (257, 4, h), (258, 3, 1), (259, 3, 4), (262, 3, 0), (273, 4, 8 + 2 + 12 * 9 + 4),
                (277, 3, 1), (278, 4, h), (279, 4, len(data))]
        hdr = b'II*\x00' + struct.pack('<I', 8) + struct.pack('<H', len(ents))
        for t, ty, v in ents:
            hdr += struct.pack('<HHII', t, ty, 1, v) if ty == 4 else struct.pack('<HHIHH', t, ty, 1, v, 0)
        im = Image.open(io.BytesIO(hdr + struct.pack('<I', 0) + data)); im.load()
        # Decoded as TIFF WhiteIsZero, sample 1 renders white; the PDF's /Decode [1 0] maps sample 1 to black.
        black = np.asarray(im.convert('L')) > 127
        out[pg] = black
        if save:
            os.makedirs(FIGD, exist_ok=True)
            Image.fromarray(~black).convert('1').save(FIGD + 'p%02d.png' % pg, optimize=True)
    return out


# ------------------------------------------------------------------------------------------- calibration
def _runs(b):
    i = np.flatnonzero(np.diff(np.r_[0, b.astype(np.int8), 0]))
    return list(zip(i[::2], i[1::2]))


def _refine(a, c0, s0, s1, w=14):
    """straight line near column c0 (vertical) of bool image a.  Stage 1: per row, the 2-10 px dark run nearest
    to c0 within +-w px; robust line fit.  Stage 2: the same with a +-5 px window around the stage-1 line."""
    p = np.array([0.0, float(c0)])
    for win in (w, 5):
        ss, cs = [], []
        for s in range(s0, s1):
            c = np.polyval(p, s); lo = int(round(c)) - win
            best = None
            for r0, r1 in _runs(a[s, lo:lo + 2 * win + 1]):
                if 2 <= r1 - r0 <= 10:
                    m = lo + (r0 + r1 - 1) / 2.0
                    if best is None or abs(m - c) < abs(best - c): best = m
            if best is not None: ss.append(s); cs.append(best)
        ss = np.array(ss); cs = np.array(cs)
        for _ in range(5):
            p = np.polyfit(ss, cs, 1); r = cs - np.polyval(p, ss); k = np.abs(r) < max(1.0, 2.5 * np.std(r))
            ss, cs = ss[k], cs[k]
    return p, len(ss), float(np.std(cs - np.polyval(p, ss)))


class Grid:
    """piecewise-linear pixel->value map between refined grid lines."""

    def __init__(self, a, V, H, yr, xr, w=14):
        self.V = sorted(((v, _refine(a, int(round(x)), yr[0], yr[1], w)) for x, v in V.items()), key=lambda q: q[0])
        self.H = sorted(((v, _refine(a.T, int(round(y)), xr[0], xr[1], w)) for y, v in H.items()), key=lambda q: q[0])
        # global affine fit to intersections (distortion diagnostic)
        P, Q = [], []
        for tv, (pv, _, _) in self.V:
            for Tv, (ph, _, _) in self.H:
                y = (ph[0] * pv[1] + ph[1]) / (1 - ph[0] * pv[0]); x = pv[0] * y + pv[1]
                P.append((x, y)); Q.append((tv, Tv))
        P = np.array(P); Q = np.array(Q); A = np.c_[P, np.ones(len(P))]
        self.ax = np.linalg.lstsq(A, Q[:, 0], rcond=None)[0]; self.ay = np.linalg.lstsq(A, Q[:, 1], rcond=None)[0]
        self.aff_rx = Q[:, 0] - A @ self.ax; self.aff_ry = Q[:, 1] - A @ self.ay
        self.skew_deg = float(np.degrees(np.median([np.arctan(p[0]) for _, (p, _, _) in self.V])))
        self.line_rms = max(s for _, (_, _, s) in self.V + self.H)

    def xv(self, x, y):
        x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float)); out = np.empty_like(x)
        for i, (xi, yi) in enumerate(zip(x, y)):
            px = np.array([np.polyval(p, yi) for _, (p, _, _) in self.V]); vv = np.array([v for v, _ in self.V])
            out[i] = _interp_ext(xi, px, vv)
        return out

    def yv(self, x, y):
        x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float)); out = np.empty_like(x)
        for i, (xi, yi) in enumerate(zip(x, y)):
            py = np.array([np.polyval(p, xi) for _, (p, _, _) in self.H]); vv = np.array([v for v, _ in self.H])
            out[i] = _interp_ext(yi, py, vv)
        return out

    def mask(self, shape, half=3.5):
        H, W = shape; yy, xx = np.mgrid[0:H, 0:W]; m = np.zeros(shape, bool)
        for _, (p, _, _) in self.V: m |= np.abs(xx - np.polyval(p, yy)) <= half
        for _, (p, _, _) in self.H: m |= np.abs(yy - np.polyval(p, xx)) <= half
        return m

    def report(self, name, ux, uy):
        return ('%s: %d x-lines, %d y-lines; skew %.2f deg; grid-line straightness rms <= %.2f px; '
                'global-affine residual max %.3f %s (x), %.3f %s (y); resolution %.4f %s/px, %.3f %s/px'
                % (name, len(self.V), len(self.H), self.skew_deg, self.line_rms, np.abs(self.aff_rx).max(), ux,
                   np.abs(self.aff_ry).max(), uy, abs(self.ax[0]), ux, abs(self.ay[1]), uy))


def _interp_ext(z, pz, vv):
    o = np.argsort(pz); pz = pz[o]; vv = vv[o]
    if z <= pz[0]: return vv[0] + (z - pz[0]) * (vv[1] - vv[0]) / (pz[1] - pz[0])
    if z >= pz[-1]: return vv[-1] + (z - pz[-1]) * (vv[-1] - vv[-2]) / (pz[-1] - pz[-2])
    return float(np.interp(z, pz, vv))


# ------------------------------------------------------------------------------------------- marker detection
def template(a, box):
    y0, y1, x0, x1 = box; g = a[y0:y1, x0:x1]
    lab, n = nd.label(g); big = np.argmax(np.bincount(lab.ravel())[1:]) + 1; ink = lab == big
    holes = nd.binary_fill_holes(ink) & ~ink; holes = nd.binary_erosion(holes, iterations=2)
    return ink, holes


def _conv(m, k):
    return fftconvolve(m.astype(float), k[::-1, ::-1].astype(float), mode='same')


def greedy(B, E0, temps, allowed, thr, newmin=0.3, maxn=400, pad=80):
    E = E0.copy(); H, W = B.shape

    def maps(y0, y1, x0, x1):
        Y0 = max(0, y0 - pad); Y1 = min(H, y1 + pad); X0 = max(0, x0 - pad); X1 = min(W, x1 + pad)
        b = B[Y0:Y1, X0:X1]; u = b & ~E[Y0:Y1, X0:X1]; out = {}
        for k, (ink, hol) in temps.items():
            cov = _conv(b, ink) / ink.sum(); new = _conv(u, ink) / ink.sum()
            bad = _conv(u, hol) / hol.sum() if hol.sum() else 0 * cov
            s = cov - bad; s[new < newmin] = -1
            out[k] = s[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]
        return out

    S = {}
    m = maps(0, H, 0, W)
    for k in temps:
        S[k] = m[k]; S[k][~allowed] = -1
    res = []
    for _ in range(maxn):
        d, k = max((S[kk].max() - thr[kk], kk) for kk in temps)
        if d < 0: break
        v = S[k].max(); y, x = np.unravel_index(np.argmax(S[k]), S[k].shape)
        ink, hol = temps[k]; h, w = ink.shape; y0 = y - h // 2; x0 = x - w // 2
        reg = np.zeros_like(E); ys = slice(max(0, y0), min(H, y0 + h)); xs = slice(max(0, x0), min(W, x0 + w))
        reg[ys, xs] = nd.binary_dilation(ink, iterations=1)[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
        E |= reg & B
        res.append((k, int(y), int(x), float(v)))
        a0, a1, b0, b1 = max(0, y - pad), min(H, y + pad), max(0, x - pad), min(W, x + pad)
        m = maps(a0, a1, b0, b1)
        for kk in temps:
            sub = m[kk]; sub[~allowed[a0:a1, b0:b1]] = -1; S[kk][a0:a1, b0:b1] = sub
    return res, E


def refine_seed(B, temps, k, x, y, r=6):
    ink, _ = temps[k]; sub = B[y - 60:y + 60, x - 60:x + 60]; s = _conv(sub, ink) / ink.sum()
    w = s[60 - r:60 + r + 1, 60 - r:60 + r + 1]; i = np.unravel_index(w.argmax(), w.shape)
    return int(y - r + i[0]), int(x - r + i[1]), float(w.max())


def centre(temps, k, y, x):
    h, w = temps[k][0].shape
    return x - w // 2 + (w - 1) / 2.0, y - h // 2 + (h - 1) / 2.0


def detect(B, grid, temps, allowed, thr1, thr2, cur, newmin2=0.12):
    """two greedy passes + explicit curation. cur: dict(reject=[(k,x,y)], relabel=[(k,x,y,newk)], seed=[(k,x,y,q)])."""
    E0 = grid.mask(B.shape) & B
    r1, E1 = greedy(B, E0, temps, allowed, thr1)
    r2, _ = greedy(B, E1, temps, allowed, thr2, newmin=newmin2) if thr2 else ([], None)
    det = [dict(k=k, y=y, x=x, score=v, src='pass1') for k, y, x, v in r1] + \
          [dict(k=k, y=y, x=x, score=v, src='pass2') for k, y, x, v in r2]
    log = []

    def near(d, k, x, y, tol=4):
        return d['k'] == k and abs(d['x'] - x) <= tol and abs(d['y'] - y) <= tol

    if 'keep2' in cur:
        det = [d for d in det if d['src'] == 'pass1' or any(near(d, k, x, y) for k, x, y in cur['keep2'])]
    for k, x, y in cur.get('reject', []):
        hit = sorted((abs(d['x'] - x) + abs(d['y'] - y), i) for i, d in enumerate(det) if near(d, k, x, y))
        assert hit and hit[0][0] <= 2, ('curation target not found', k, x, y)
        h = det.pop(hit[0][1])
        log.append('reject %s %s at x=%d y=%d (score %.2f)' % (h['src'], k, x, y, h['score']))
    for k, x, y, q in cur.get('seed', []):
        yy, xx, v = refine_seed(B, temps, k, x, y)
        det.append(dict(k=k, y=yy, x=xx, score=v, src='manual_seed:' + q))
        log.append('manual seed %s near x=%d y=%d -> x=%d y=%d (ink coverage %.2f; %s)' % (k, x, y, xx, yy, v, q))
    for d in det:
        d['xc'], d['yc'] = centre(temps, d['k'], d['y'], d['x'])
        d['xv'] = float(grid.xv(d['xc'], d['yc'])[0]); d['yv'] = float(grid.yv(d['xc'], d['yc'])[0])
    return det, log


COL = {'dn': (230, 0, 0), 'up': (0, 160, 0), 'oc': (0, 0, 255), 'fc': (220, 0, 220), 'fu': (255, 120, 0),
       'x': (255, 120, 0), 'line': (230, 0, 0)}


def qc_image(a, grid, det, temps, crop=None, scale=1.0, label=True):
    """grey page, cyan refined grid lines, template outlines at every detection (colour = symbol type)."""
    rgb = np.where(a[..., None], np.uint8(150), np.uint8(255)).repeat(3, 2)
    H, W = a.shape; yy, xx = np.mgrid[0:H, 0:W]
    for _, (p, _, _) in grid.V: rgb[np.abs(xx - np.polyval(p, yy)) <= 0.6] = (0, 200, 230)
    for _, (p, _, _) in grid.H: rgb[np.abs(yy - np.polyval(p, xx)) <= 0.6] = (0, 200, 230)
    for d in det:
        ink, _ = temps[d['k']]; e = ink & ~nd.binary_erosion(ink, iterations=2); h, w = ink.shape
        ys, xs = np.where(e); y0 = d['y'] - h // 2; x0 = d['x'] - w // 2
        ok = (ys + y0 >= 0) & (ys + y0 < H) & (xs + x0 >= 0) & (xs + x0 < W)
        rgb[ys[ok] + y0, xs[ok] + x0] = COL[d['k']] if d['src'] == 'pass1' else tuple(int(c * 0.6) for c in COL[d['k']])
    im = Image.fromarray(rgb)
    if crop: im = im.crop(crop)
    if scale != 1: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    return im


# ------------------------------------------------------------------------------------------- figure definitions
# Approximate pixel positions of labelled grid/frame lines (value from the printed tick labels); refined in-image.
FIG20 = dict(page=76,
             V={315 + t * 10.57: t for t in range(0, 181, 20)},            # time [s], gridlines every 20 s
             H={2108 - T * 2.095: T for T in range(0, 601, 100)},          # wall T [degR], every 100 R
             yr=(870, 2100), xr=(320, 2210),
             T={'dn': (1326, 1359, 1412, 1447), 'up': (1371, 1403, 1412, 1447),     # legend glyphs (y0,y1,x0,x1)
                'oc': (1420, 1449, 1413, 1444), 'fc': (1466, 1495, 1413, 1443)},
             allowed=(860, 2100, 300, 2235),
             masks=[(1240, 1520, 1290, 1660), (1700, 1850, 1150, 1700), (1980, 2070, 640, 1110)],
             thr1={'dn': 0.8, 'up': 0.8, 'oc': 0.8, 'fc': 0.9}, thr2={'dn': 0.7, 'up': 0.7, 'oc': 0.7, 'fc': 0.75})
CURATE20 = dict(
    reject=[('dn', 626, 2029),     # copper legend key triangle next to 'W = 3.3 x 10-3 LB/SEC'
            ('oc', 788, 1654),     # duplicate of the 45 s triangle (circle is the pass-2 hit at y=1645)
            ('oc', 944, 1772), ('oc', 944, 1780),   # 60 s: spurious extra rings inside the cluster
            ('oc', 996, 1791),     # 65 s: duplicate ring on the triangle
            ('oc', 1048, 1828), ('oc', 1048, 1825),  # 70 s: the upper symbol is a filled circle behind the triangle
            ('oc', 1204, 1896),    # 85 s: ring fitted on the triangle
            ('oc', 1360, 1942),    # 100 s: ring fitted on the triangle (ring is the pass-2 hit at y=1927)
            ('oc', 1411, 1956),    # 105 s: ring fitted on the triangle
            ('oc', 1679, 1989),    # 130 s: ring fitted on the triangle
            ('oc', 1995, 2010),    # 160 s: duplicate of the pass-1 ring at (1998, 2011)
            ('up', 1991, 2006),    # 160 s: duplicate triangle fit (kept: (1994, 2007))
            ('oc', 2194, 2041)],   # 180 s: ring fitted on the triangle
    seed=[('fc', 1048, 1826, 'filled circle partly hidden behind the 70 s triangle'),
          ('fc', 1205, 1882, 'filled circle partly hidden behind the 85 s triangle'),
          ('fc', 1680, 1980, 'filled circle partly hidden behind the 130 s triangle')])
SERIES20 = {'dn': ('Cu', 0.00), 'up': ('Al', 0.07), 'oc': ('Al', 0.18), 'fc': ('Al', 0.34)}

FIG6 = dict(page=62,
            V={314 + v * 65.8: v for v in range(0, 29, 2)},
            H={1826: 0, 1697: 2, 1566: 4, 1436.5: 6, 1307.5: 8, 1177.5: 10, 1046.5: 12, 916: 14, 783: 16, 651: 18},
            yr=(660, 1800), xr=(330, 2140),
            T={'fc': (1096, 1132, 514, 551), 'up': (1310, 1351, 500, 544)},   # isolated plotted markers (no legend)
            allowed=(650, 1830, 300, 2170), masks=[(1050, 1180, 1000, 1900), (1210, 1330, 1100, 1900),
                                                     (1500, 1640, 380, 960), (1660, 1760, 1100, 2170)],
            thr1={'fc': 0.9, 'up': 0.8}, thr2=None)
FIG7 = dict(page=63,
            V={442: 0, 699.5: 2, 963.5: 4, 1224.5: 6, 1488: 8, 1752: 10, 2016.5: 12, 2279: 14},
            H={644: 100, 908.5: 80, 1168.5: 60, 1430: 40, 1690.5: 20, 1952.5: 0},
            yr=(660, 1940), xr=(460, 2260),
            T={'fc': (892, 926, 1185, 1220), 'oc': (945, 980, 1185, 1220), 'x': (997, 1035, 1181, 1220)},
            allowed=(650, 1950, 450, 2275), masks=[(870, 1160, 1120, 1830)],
            thr1={'fc': 0.9, 'oc': 0.8, 'x': 0.8}, thr2=None)
FIG8 = dict(page=64, V={428.5: 0, 975.5: 10, 1519.5: 20, 2061.5: 30}, H={881: 500, 1426: 400, 1968: 300},
            yr=(680, 2060), xr=(440, 2270),
            T={'fc': (1105, 1137, 1632, 1663), 'oc': (1164, 1197, 1632, 1664)},
            allowed=(670, 2070, 410, 2280), masks=[(950, 1230, 1100, 1900)],
            thr1={'fc': 0.9, 'oc': 0.8}, thr2=None)
CURATE8 = dict(reject=[('fc', 1775, 1887)])   # 25 s: second filled-circle fit on the overlapping open circle
FIG10 = dict(page=66, V={406.5: 0, 974.5: 10, 1533.5: 20, 2098: 30}, H={329: 600, 896: 500, 1461: 400, 2020: 300, 2580: 200},
             yr=(340, 2570), xr=(420, 2200),
             T={'fc': (1227, 1267, 1591, 1631), 'oc': (1298, 1338, 1592, 1632)},
             allowed=(330, 2580, 390, 2215), masks=[(960, 1350, 1060, 1960)],
             thr1={'fc': 0.9, 'oc': 0.8}, thr2={'fc': 0.8, 'oc': 0.7})
CURATE10 = dict(keep2=[('fc', 1305, 1798), ('fc', 1420, 1843)],   # 16 s and 18 s wall points (on the drawn curve)
                reject=[('oc', 1810, 1959)])                     # 25 s: ring fitted on the filled circle
FIG9 = dict(page=65, V={372.5: 0, 918: 10, 1463: 20, 2013.5: 30}, H={2102: 0, 1564: 10, 1026: 20},
            yr=(600, 2090), xr=(385, 2220),
            T={'oc': (1287, 1321, 782, 816), 'fc': (1347, 1382, 782, 817), 'up': (1404, 1442, 780, 820),
               'fu': (1465, 1504, 779, 820)},
            allowed=(590, 2105, 355, 2235), masks=[(860, 940, 800, 1640), (1270, 1520, 760, 2090)],
            thr1={'oc': 0.8, 'fc': 0.9, 'up': 0.8, 'fu': 0.9}, thr2=None)
FIG11 = dict(page=67, V={482.5: 0, 1054: 10, 1631: 20, 2208.5: 30},
             H={2183: 0, 1956: 2, 1724.5: 4, 1496: 6, 1262.5: 8, 1033: 10, 797: 12, 563: 14},
             yr=(580, 2170), xr=(500, 2190),
             T={'x': (1243, 1285, 1108, 1149)},
             allowed=(560, 2190, 470, 2190), masks=[(860, 1400, 1000, 1800), (1570, 1630, 1380, 1800)],
             thr1={'x': 0.8}, thr2=None)
CURATE11 = dict(seed=[('x', 592, 1525, 'thinner cross at 2 s, below the pass-1 threshold')])
FIG12 = dict(page=68, V={370.5: 0, 898: 10, 1420.5: 20, 1949.5: 30},
             H={2067: 0, 1857: 100, 1648.5: 200, 1438.5: 300, 1227: 400, 1015.5: 500, 804.5: 600},
             yr=(820, 2050), xr=(385, 2150))


# ------------------------------------------------------------------------------------------- transcribed tables
# Transcribed by eye from the page images (PDF p20, p22, p31, p35); the NTRS OCR text is garbled for these pages.
TABLE1 = dict(  # Table I (report p.13): local heat transfer coefficients, cold GH2 runs; h x 1e3 BTU/in2-s-R
    cols=['run', 'W_lb_s', 't_s', 'Tf_degR', 'h_inlet_exp_eq1', 'h_inlet_pred_eq2', 'h_exit_exp_eq1', 'h_exit_pred_eq2'],
    rows=[('1-GH-1', .00208, 5, 358, .66, .80, .89, .84), ('1-GH-1', .00208, 6, 352, .61, .80, .78, .83),
          ('1-GH-1', .00208, 7, 343, .62, .79, .71, .83), ('1-GH-1', .00208, 8, 342, .57, .79, .81, .82),
          ('1-GH-1', .00208, 9, 340, .57, .79, .72, .82), ('1-GH-1', .00208, 10, 339, .51, .78, .82, .81),
          ('1-GH-2', .00298, 6, 322, .54, 1.01, 1.26, 1.06), ('1-GH-2', .00298, 8, 310, .42, 1.00, 1.38, 1.02),
          ('1-GH-2', .00298, 10, 305, .37, .98, 1.58, 1.01), ('1-GH-2', .00298, 12, 296, .37, .96, 1.37, .99),
          ('1-GH-2', .00298, 14, 287, .32, .96, 1.53, .99)],
    summary=[('1-GH-1', .69, .80, 16), ('1-GH-2', .92, 1.00, 8.7)])   # run, avg observed, predicted, % deviation
TABLE2 = [('1-GH-1', 4.6, 3.7, -19.5), ('1-GH-2', 6.4, 5.8, -9.4)]  # Table II (p.15): dP psi observed, predicted, %
TABLE3 = [  # Table III (p.24): source, material, ID in, OD in, position, W lb/s range, pressure psia range
    ('WADC TR-59-423', 'Copper', '1/4', '3/4', 'Horizontal', '.290 to .826', '24 to 32.8'),
    ('NASA TN-D-765', 'Inconel', '.344', '3/8', 'Vertical', '.063 to .181', '27.0 to 70.2'),
    ('WANL', 'Copper', '3/16', '1/4', 'Horizontal', '.0012 to .0033', '14.7 to 36.7'),
    ('WANL', 'Aluminum', '3/16', '1', 'Horizontal', '.0011 to .0048', '14.7 to 45.7')]
TABLE4 = [  # Table IV (p.28): W x1e3 lb/s, t s, void fraction, mass fraction vapor, hv calc, hTP obs (x1e3 BTU/in2-s-R), % dev
    (3.3, 1, .992, .208, .783, .615, -11.0), (3.3, 2, .982, .129, .877, .765, -14.6), (3.3, 3, .967, .093, .825, .896, 7.9),
    (3.3, 4, .950, .065, .828, .970, 4.3), (1.1, 1, .995, .30, .522, .482, -8.3), (1.1, 2, .993, .247, .500, .610, 18.0),
    (1.1, 4, .988, .175, .476, .530, 10.2), (1.1, 6, .979, .120, .457, .450, -1.6), (1.1, 8, .967, .082, .443, .405, -9.4),
    (1.1, 10, .950, .060, .430, .392, -9.7)]
BTU_IN2_S_R = 1055.05585 / (IN2M ** 2) / R2K   # 1 BTU/(in2 s degR) in W/(m2 K)


# ------------------------------------------------------------------------------------------- processing
def _allowed(shape, F):
    al = np.zeros(shape, bool); y0, y1, x0, x1 = F['allowed']; al[y0:y1, x0:x1] = True
    for m in F['masks']: al[m[0]:m[1], m[2]:m[3]] = False
    return al


def run_markers(P, F, cur):
    a = P[F['page']]
    g = Grid(a, F['V'], F['H'], F['yr'], F['xr'])
    temps = {k: template(a, b) for k, b in F['T'].items()}
    det, log = detect(a, g, temps, _allowed(a.shape, F), F['thr1'], F['thr2'], cur)
    det.sort(key=lambda d: (d['k'], d['xv']))
    return dict(a=a, g=g, temps=temps, det=det, log=log)


def run_trace12(P):
    a = P[FIG12['page']]; g = Grid(a, FIG12['V'], FIG12['H'], FIG12['yr'], FIG12['xr'])
    B = a & ~g.mask(a.shape, half=4.0)
    B[:, :375] = False; B[:, 2150:] = False; B[:812] = False; B[2062:] = False
    lab, n = nd.label(B, structure=np.ones((3, 3)))
    size = np.bincount(lab.ravel()); keep = size >= 40; keep[0] = False
    B = keep[lab]   # drop scan specks; specks are <= 23 px, trace pieces cut off by the removed grid lines >= 45 px
    rows = []
    for x in range(375, 2150):
        ys = np.flatnonzero(B[812:2062, x]) + 812
        if len(ys) == 0: continue
        t = float(g.xv(x, ys.mean())[0])
        Tlo = float(g.yv(x, ys.max())[0]); Thi = float(g.yv(x, ys.min())[0])
        rows.append((x, t, Tlo, Thi, len(ys)))
    return dict(a=a, g=g, rows=np.array(rows))


def process(P):
    R = {}
    R['f20'] = run_markers(P, FIG20, CURATE20)
    R['f6'] = run_markers(P, FIG6, {})
    R['f7'] = run_markers(P, FIG7, {})
    R['f8'] = run_markers(P, FIG8, CURATE8)
    R['f10'] = run_markers(P, FIG10, CURATE10)
    R['f9'] = run_markers(P, FIG9, {})
    R['f11'] = run_markers(P, FIG11, CURATE11)
    R['f12'] = run_trace12(P)
    return R


def fig20_series(R):
    out = []; det = R['f20']['det']
    for d in det:
        tube, depth = SERIES20[d['k']]
        # isolated = no other symbol centre within 36 px (symbols are 30-35 px) and a pass-1 detection
        alone = all(e is d or np.hypot(e['xc'] - d['xc'], e['yc'] - d['yc']) > 36 for e in det)
        q = 'manual_seed_occluded' if d['src'].startswith('manual') else (
            'isolated' if alone and d['src'] == 'pass1' else 'overlap_cluster')
        out.append(dict(tube=tube, depth_in=depth, sym=d['k'], src=d['src'], score=d['score'], x=d['xc'], y=d['yc'],
                        t=d['xv'], T_R=d['yv'], q=q))
    return out


def tau_from_history(t, T, TL):
    """time at which T - TL first falls to 1/e of the initial difference (linear interpolation between markers)."""
    t = np.asarray(t); T = np.asarray(T); o = np.argsort(t); t = t[o]; T = T[o]
    lev = TL + (T[0] - TL) / np.e
    i = np.flatnonzero(T <= lev)[0]
    return float(t[i - 1] + (lev - T[i - 1]) * (t[i] - t[i - 1]) / (T[i] - T[i - 1])), float(lev)


def crosschecks(R):
    L = []
    S = fig20_series(R)
    al = [s for s in S if s['tube'] == 'Al']
    for lab_, sel in (('isolated', [s for s in al if s['q'] == 'isolated']),
                      ('pass-1 score>=0.95', [s for s in al if s['src'] == 'pass1' and s['score'] >= 0.95]),
                      ('all', al)):
        r5 = np.abs([s['t'] - 5 * round(s['t'] / 5) for s in sel])
        L.append('Fig 20 Al time stamps vs nearest 5-s multiple, %s markers (n=%d): median %.2f s, rms %.2f s, '
                 'max %.2f s; %d of %d within 0.3 s' % (lab_, len(sel), np.median(r5), np.sqrt((r5 ** 2).mean()),
                                                        r5.max(), (r5 <= 0.3).sum(), len(sel)))
    # GH2: Fig 8 vs Fig 10 (same measured exit points re-plotted)
    for k, nm in (('fc', 'wall'), ('oc', 'fluid')):
        a8 = {round(d['xv']): d for d in R['f8']['det'] if d['k'] == k}
        a10 = {round(d['xv']): d for d in R['f10']['det'] if d['k'] == k}
        com = sorted(set(a8) & set(a10)); dT = np.array([a8[t]['yv'] - a10[t]['yv'] for t in com])
        dt = np.array([a8[t]['xv'] - a10[t]['xv'] for t in com])
        ok = np.array([t != 25 for t in com])
        L.append('GH2 1-GH-1 %s: Fig 8 vs Fig 10 markers at %d common times: dT rms %.2f R (%.2f K), max %.2f R '
                 'excluding 25 s; dt rms %.3f s; at 25 s dT = %.1f R' % (nm, len(com), np.sqrt((dT[ok] ** 2).mean()),
                 np.sqrt((dT[ok] ** 2).mean()) * R2K, np.abs(dT[ok]).max(), np.sqrt((dt ** 2).mean()),
                 dT[~ok][0] if (~ok).any() else np.nan))
    a9 = {round(d['xv']): d for d in R['f9']['det'] if d['k'] == 'fc'}
    a11 = {round(d['xv']): d for d in R['f11']['det'] if d['k'] == 'x'}
    com = sorted(set(a9) & set(a11)); dP = np.array([a9[t]['yv'] - a11[t]['yv'] for t in com])
    L.append('GH2 1-GH-1 test-section dP: Fig 9 filled circles vs Fig 11 crosses at %d common times: rms %.3f psi '
             '(%.2f kPa), max %.3f psi' % (len(com), np.sqrt((dP ** 2).mean()), np.sqrt((dP ** 2).mean()) * PSI2KPA,
                                          np.abs(dP).max()))
    late = [a9[t]['yv'] for t in a9 if t >= 20]
    L.append('GH2 1-GH-1 Table II observed dP 4.6 psi vs Fig 9 mean over t>=20 s %.2f psi' % np.mean(late))
    # time constants: Fig 20 histories vs Fig 6/7 points
    for TL in (36.5, 40.0):
        cu = sorted((s['t'], s['T_R']) for s in S if s['tube'] == 'Cu')
        tc, lev = tau_from_history(*zip(*cu), TL)
        L.append('Fig 20 Cu 1/e time (T_L = %.1f R, level %.0f R): %.2f s  vs Fig 6 measured tau at W = 3.23e-3 lb/s: '
                 '%.2f s (delay-corrected %.2f s at 3.11e-3)' % (TL, lev, tc,
                 [d['yv'] for d in R['f6']['det'] if d['k'] == 'fc' and abs(d['xv'] - 3.23) < 0.2][0],
                 [d['yv'] for d in R['f6']['det'] if d['k'] == 'up' and abs(d['xv'] - 3.11) < 0.2][0]))
        for dep in (0.07, 0.18, 0.34):
            al_ = sorted((s['t'], s['T_R']) for s in S if s['tube'] == 'Al' and s['depth_in'] == dep)
            ta, lev = tau_from_history(*zip(*al_), TL)
            L.append('Fig 20 Al depth %.2f in 1/e time (T_L = %.1f R): %.1f s  vs Fig 7 WANL tau at W = 4.81e-3 lb/s: '
                     '%.1f s' % (dep, TL, ta, [d['yv'] for d in R['f7']['det'] if d['k'] == 'fc' and d['xv'] > 4][0]))
    return L


# ------------------------------------------------------------------------------------------- writing
HDR = """# SOURCE: Campi, F.A., Chi, J.W.H., De Zubay, E.A., Holmgren, J.D., Vetere, A.M., 'Transient two-phase heat transfer
#   and flow characteristics of liquid hydrogen', Westinghouse Astronuclear Laboratory report WANL-TNR-102 (April 1963),
#   NASA-CR-71087, NTRS 19660010244 (public, GOV_PUBLIC_USE_PERMITTED). PDF lit/raw/ntrs/19660010244.pdf (scanned, 300 dpi).
# DIGITIZED by analysis/digitize_wanl_lh2.py (raster: refined grid lines, piecewise-linear calibration, legend-glyph template
#   matching). See data/wanl_lh2_smallbore/README.md and digitization_report.txt. Units converted: degR*5/9 -> K,
#   lb/s*0.45359237 -> kg/s, psi*6.894757293 -> kPa, in*0.0254 -> m.
"""


def _csv(path, header, cols, rows, fmt=None):
    with open(path, 'w') as f:
        f.write(HDR + header)
        f.write(','.join(cols) + '\n')
        for r in rows:
            f.write(','.join('' if (v is None or (isinstance(v, float) and np.isnan(v))) else
                             (fmt.get(c, '%.6g') % v if isinstance(v, (float, np.floating)) else str(v))
                             for c, v in zip(cols, r)) + '\n')


def write_all(R, report):
    os.makedirs(OUT, exist_ok=True)
    S = fig20_series(R)
    F = dict(t_s='%.3f', T_wall_K='%.2f', T_degR='%.2f', x_px='%.1f', y_px='%.1f', score='%.3f')
    # --- copper
    cu = sorted((s for s in S if s['tube'] == 'Cu'), key=lambda s: s['t'])
    _csv(OUT + 'wanl_cu_W3p3e-3_fig20_wall.csv',
         """# TEST: LH2 cool-down of the COPPER test section, Fig 20 (report p.69) 'COPPER TEST SECTION W = 3.3 x 10-3 LB/SEC'
#   (= 1.497e-3 kg/s, time-averaged, from the downstream orifice meter). One wall thermocouple, OUTER wall (legend
#   'distance from outside wall .00 in'); its axial station is NOT stated in the report. Horizontal, 1 g.
# TUBE: copper (grade/purity not stated), ID 3/16 in = 4.7625 mm, OD 1/4 in = 6.35 mm (wall 0.79375 mm), length 26 in = 0.6604 m.
# INITIAL WALL T: first marker. Record plotted to 25 s only (Twall not yet near Tsat at the last marker).
# COLUMNS: t_s [s, from start of LH2 flow per figure axis]; T_wall_K [K]; quality: isolated = unoccluded marker (score>=0.95),
#   overlap_cluster = touching neighbour symbol; t=0 symbol sits under the aluminium t=0 cluster.
# UNCERTAINTY: digitization +/-1 R (0.6 K) and +/-0.1 s for isolated markers (see README); thermocouple accuracy
#   stated in the report +/-8 R (4.4 K).
""", ['t_s', 'T_wall_K', 'quality'], [(s['t'], s['T_R'] * R2K, s['q']) for s in cu], F)
    # --- aluminium (long)
    al = sorted((s for s in S if s['tube'] == 'Al'), key=lambda s: (s['depth_in'], s['t']))
    ahdr = """# TEST: LH2 cool-down of the ALUMINIUM test section, Fig 20 (report p.69) 'ALUMINUM TEST SECTION W = 4.8 x 10-3 LB/SEC'
#   (= 2.177e-3 kg/s, time-averaged, downstream orifice meter). Three wall thermocouples in ONE axial plane (plane NOT
#   stated) at depths 0.07, 0.18, 0.34 in (1.778, 4.572, 8.636 mm) from the outer wall (legend 'distance from outside wall').
#   The legend's '.00 in' (down-triangle) series is the copper tube; no aluminium outer-surface points are plotted.
# TUBE: aluminium (alloy not stated), ID 3/16 in = 4.7625 mm (drilled 'hole'), OD 1 in = 25.4 mm (wall 10.32 mm),
#   24 in = 0.6096 m between pressure taps P1-P5 (Fig 4a). Depth 0.34 in is 0.066 in (1.68 mm) from the bore.
# COLUMNS: t_s [s]; t_nominal_s = nearest multiple of 5 s (markers are plotted at 5-s sampling; symbols in overlapping
#   clusters were offset sideways by the draftsman, so t_s scatters up to ~1.3 s about t_nominal_s); T_wall_K [K];
#   quality: isolated / overlap_cluster / manual_seed_occluded (symbol partly hidden behind another; see README).
"""
    _csv(OUT + 'wanl_al_W4p8e-3_fig20_wall_long.csv', ahdr + '#   depth_from_outer_wall_m, radius_m [m] (radius = 0.5 in - depth).\n',
         ['depth_from_outer_wall_m', 'radius_m', 't_s', 't_nominal_s', 'T_wall_K', 'quality'],
         [(s['depth_in'] * IN2M, (0.5 - s['depth_in']) * IN2M, s['t'], 5.0 * round(s['t'] / 5), s['T_R'] * R2K, s['q'])
          for s in al], dict(F, depth_from_outer_wall_m='%.5f', radius_m='%.5f', t_nominal_s='%.0f'))
    tn = sorted({5 * round(s['t'] / 5) for s in al}); rows = []
    for t in tn:
        r = [float(t)]
        for dep in (0.07, 0.18, 0.34):
            m = [s for s in al if s['depth_in'] == dep and 5 * round(s['t'] / 5) == t]
            assert len(m) <= 1, (t, dep, m)
            r += [m[0]['t'], m[0]['T_R'] * R2K] if m else [None, None]
        rows.append(r)
    _csv(OUT + 'wanl_al_W4p8e-3_fig20_wall.csv', ahdr + '#   Wide form: one row per nominal time; empty = no marker visible for that depth.\n',
         ['t_nominal_s', 't_s_d1p778mm', 'T_wall_d1p778mm_K', 't_s_d4p572mm', 'T_wall_d4p572mm_K', 't_s_d8p636mm',
          'T_wall_d8p636mm_K'], rows, {c: ('%.3f' if c.startswith('t_s') else '%.2f') for c in
                                     ['t_s_d1p778mm', 'T_wall_d1p778mm_K', 't_s_d4p572mm', 'T_wall_d4p572mm_K',
                                      't_s_d8p636mm', 'T_wall_d8p636mm_K', 't_nominal_s']})
    # --- raw markers, all marker figures
    raw = []
    lab = {'f20': ('Fig20', 76), 'f6': ('Fig6', 62), 'f7': ('Fig7', 63), 'f8': ('Fig8', 64), 'f9': ('Fig9', 65),
           'f10': ('Fig10', 66), 'f11': ('Fig11', 67)}
    SER = {'f20': {k: ('%s_depth%.2fin' % v) for k, v in SERIES20.items()},
           'f6': {'fc': 'Cu_tau_measured', 'up': 'Cu_tau_measured_corrected_for_delay'},
           'f7': {'fc': 'Al_tau_WANL_tests', 'oc': 'Al_tau_LASL_tests', 'x': 'Al_tau_computer_solutions'},
           'f8': {'fc': 'GH2_wall_T', 'oc': 'GH2_fluid_T'}, 'f10': {'fc': 'GH2_exit_wall_T', 'oc': 'GH2_exit_fluid_T'},
           'f9': {'oc': 'GH2_inlet_static_P_psia', 'fc': 'GH2_dP_test_section_psi', 'up': 'GH2_orifice_upstream_P_psia',
                  'fu': 'GH2_dP_orifice_psi'}, 'f11': {'x': 'GH2_dP_test_section_psi'}}
    UNX = {'f20': 's', 'f6': '1e-3 lb/s', 'f7': '1e-3 lb/s', 'f8': 's', 'f9': 's', 'f10': 's', 'f11': 's'}
    UNY = {'f20': 'degR', 'f6': 's', 'f7': 's', 'f8': 'degR', 'f9': 'psi(a)', 'f10': 'degR', 'f11': 'psi'}
    for key in lab:
        for d in R[key]['det']:
            raw.append((lab[key][0], lab[key][1], SER[key][d['k']], d['k'], d['src'], d['score'], d['xc'], d['yc'],
                        d['xv'], UNX[key], d['yv'], UNY[key]))
    _csv(OUT + 'markers_raw.csv', """# Every accepted marker of every marker figure, in the report's units (before conversion).
# symbol: dn = down-triangle, up = up-triangle, oc = open circle, fc = filled circle, fu = filled up-triangle, x = cross.
# source: pass1 / pass2 (greedy template matching) or manual_seed:<reason>; score = template ink coverage minus hole penalty.
# x_px, y_px: symbol centre in the decoded page image lit/raw/wanl1963_figs/p<pdf_page>.png (300 dpi).
""", ['figure', 'pdf_page', 'series', 'symbol', 'source', 'score', 'x_px', 'y_px', 'x_value', 'x_unit', 'y_value',
      'y_unit'], raw, dict(score='%.3f', x_px='%.1f', y_px='%.1f', x_value='%.4f', y_value='%.4f'))
    # --- time constants
    tcrows = []
    for key, tube in (('f6', 'copper'), ('f7', 'aluminium')):
        for d in sorted(R[key]['det'], key=lambda d: (d['k'], d['xv'])):
            tcrows.append((tube, SER[key][d['k']].split('_', 2)[2], d['xv'] * 1e-3 * LB2KG, d['xv'] * 1e-3, d['yv']))
    _csv(OUT + 'wanl_time_constants_fig6_fig7.csv', """# Fig 6 (report p.55) 'EFFECT OF FLOW RATE ON TIME CONSTANT FOR 0.1875 IN I.D. COPPER TUBE' and Fig 7 (p.56)
#   'EFFECT OF FLOWRATE ON TIME CONSTANTS FOR 0.1875 IN. I.D. ALUMINUM TUBE'. Time constant = time for the wall-fluid
#   temperature difference to fall to 1/e of its initial value (report Appendix II 1.2), NOT the chilldown time t_cd.
#   Report p.8: the experimental time constant uses the axial MIDPOINT wall temperature ('measured' curve), corrected for
#   the delay of the LH2 reaching the test section ('measured and corrected for delay'; Appendix II 1.3).
#   Fig 7 'LASL tests' are Los Alamos data (not WANL); 'computer solutions' are model output (kept for completeness only).
#   Drawn curves and the lumped-parameter lines are not digitized. Fig 6 x axis reaches 17e-3 lb/s although Table III
#   gives the copper range as 0.0012-0.0033 lb/s (see README).
""", ['tube', 'series', 'W_kg_s', 'W_lb_s', 'tau_s'], tcrows, dict(W_kg_s='%.4e', W_lb_s='%.4e', tau_s='%.2f'))
    # --- Fig 12 trace
    tr = R['f12']['rows']
    _csv(OUT + 'wanl_fig12_inlet_stream_T_raw_columns.csv', """# Fig 12 (report p.61) 'TYPICAL INLET STREAM TEMPERATURE HISTORY' (LH2 cool-down; RUN, TUBE AND FLOW NOT IDENTIFIED).
#   Stream thermocouple at the test-section inlet (bare junction at the tube centre). Plotted from the Visicorder record
#   (4 in/s chart); the trace alternates between superheated vapour and ~40 R (saturated liquid).
# One row per image column: t_s; T_min_K / T_max_K = lowest / highest point of the drawn line in that column (the line is
#   ~8 px = ~4 R thick, so both include half a line width); n_px = black pixels in the column. Grid-line pixels removed.
""", ['x_px', 't_s', 'T_min_K', 'T_max_K', 'n_px'],
         [(int(r[0]), r[1], r[2] * R2K, r[3] * R2K, int(r[4])) for r in tr], dict(t_s='%.4f', T_min_K='%.2f', T_max_K='%.2f'))
    # --- GH2 run 1-GH-1 wide
    def bykey(key, k):
        return {int(round(d['xv'])): d for d in R[key]['det'] if d['k'] == k}
    cols = [('Tw_exit_K', 'f8', 'fc', R2K, 0), ('Tf_exit_K', 'f8', 'oc', R2K, 0), ('Tw_exit_fig10_K', 'f10', 'fc', R2K, 0),
            ('Tf_exit_fig10_K', 'f10', 'oc', R2K, 0), ('P_inlet_kPa', 'f9', 'oc', PSI2KPA, 0),
            ('dP_test_section_kPa', 'f9', 'fc', PSI2KPA, 0), ('P_orifice_upstream_kPa', 'f9', 'up', PSI2KPA, 0),
            ('dP_orifice_kPa', 'f9', 'fu', PSI2KPA, 0), ('dP_test_section_fig11_kPa', 'f11', 'x', PSI2KPA, 0)]
    D = {c: bykey(key, k) for c, key, k, _, _ in cols}
    ts = sorted(set().union(*[set(v) for v in D.values()])); rows = []
    for t in ts:
        r = [float(t)]
        for c, key, k, f, _ in cols:
            r.append(D[c][t]['yv'] * f if t in D[c] else None)
        rows.append(r)
    _csv(OUT + 'wanl_gh2_run1GH1_copper.csv', """# RUN 1-GH-1: COLD GASEOUS HYDROGEN (single phase; GH2 'cooled to near liquid nitrogen temperature' before the
#   test section, report p.9), COPPER test section, W = 0.00208 lb/s = 9.435e-4 kg/s (time-averaged). OUTSIDE the LH2
#   pre-registered set (single-phase gas, not a cryogenic-liquid chilldown); digitized for the database and as a check
#   of the digitization method. Figs 8, 9, 10, 11 (report p.57-60). Fig 10 is titled 'EXIT CONDITIONS' and its measured
#   markers coincide with Fig 8's -> Fig 8 is the EXIT station (24 in from the inlet plane, report p.11), although the
#   text (p.9) says Fig 8 shows 'inlet and outlet' histories. Inlet wall/fluid histories are not plotted.
# COLUMNS: t_s = marker time rounded to the nearest 1 s (markers are at 1-s / 2-s / 5-s sampling; digitized times are
#   within 0.15 s of integers, see markers_raw.csv). Tw/Tf [K]; P_inlet_kPa = 'inlet static pressure of the test
#   section' (absolute; axis 'PSIA OR PSI'); dP_* [kPa]; P_orifice_upstream_kPa absolute. *_fig10/_fig11 = the same
#   measured quantity independently digitized from the re-plot (cross-check). Model curves of Figs 10/11 not digitized.
""", ['t_s'] + [c for c, *_ in cols], rows, {c: '%.2f' for c, *_ in cols} | {'t_s': '%.0f'})
    # --- tables
    _csv(OUT + 'table1_gh2_local_htc.csv', """# Table I (report p.13) transcribed. h in 1e-3 BTU/(in2 s degR) as printed; *_W_m2K = converted (x 2.9437e6/1e3).
#   'Based on Tube Inlet Data' and 'Based on Tube Exit Data' column groups; Eq.(1) experimental, Eq.(2) predicted.
#   Tf_degR as printed in the column 'T_f deg R' (station not stated). Summary: 1-GH-1 avg observed .69 / predicted .80 /
#   16 %%; 1-GH-2 .92 / 1.00 / 8.7 %%.
""".replace('%%', '%'), TABLE1['cols'] + ['Tf_K', 'h_inlet_exp_W_m2K', 'h_inlet_pred_W_m2K', 'h_exit_exp_W_m2K',
                                       'h_exit_pred_W_m2K', 'W_kg_s'],
         [r + (r[3] * R2K,) + tuple(v * 1e-3 * BTU_IN2_S_R for v in r[4:8]) + (r[1] * LB2KG,) for r in TABLE1['rows']],
         dict(Tf_K='%.2f', h_inlet_exp_W_m2K='%.0f', h_inlet_pred_W_m2K='%.0f', h_exit_exp_W_m2K='%.0f',
              h_exit_pred_W_m2K='%.0f', W_kg_s='%.4e'))
    _csv(OUT + 'table2_gh2_pressure_drop.csv', '# Table II (report p.15) transcribed (the NTRS OCR text misreads 5.8 as 5.0).\n',
         ['run', 'dP_observed_psi', 'dP_predicted_psi', 'deviation_pct', 'dP_observed_kPa', 'dP_predicted_kPa'],
         [r + (r[1] * PSI2KPA, r[2] * PSI2KPA) for r in TABLE2], dict(dP_observed_kPa='%.2f', dP_predicted_kPa='%.2f'))
    _csv(OUT + 'table3_test_conditions.csv', """# Table III (report p.24, rotated page) transcribed: 'COMPARISON OF EXPERIMENTAL CONDITIONS FOR FORCED CONVECTION
#   BOILING HEAT TRANSFER TO HYDROGEN IN A SINGLE TUBE'. Values as printed (fractions in inches, lb/s, psia).
""", ['data_source', 'material', 'ID_in', 'OD_in', 'position', 'W_lb_s_range', 'pressure_psia_range'], TABLE3)
    _csv(OUT + 'table4_lh2_two_phase_htc.csv', """# Table IV (report p.28) transcribed: 'COMPARISON OF OBSERVED AND PREDICTED HEAT TRANSFER COEFFICIENTS' (LH2,
#   film-boiling regime, void fraction >= .95; tube not named in the table - the method of Appendix II 1.4.1 is for the
#   copper tube). W x 1e3 lb/s as printed (3.3 and 1.1; Figs 18/19 label the second run 1.2e-3 lb/s).
#   h in 1e-3 BTU/(in2 s degR) as printed; *_W_m2K converted.
""", ['W_1e3_lb_s', 't_s', 'void_fraction', 'mass_fraction_vapor', 'hv_calc', 'hTP_obs', 'deviation_pct', 'W_kg_s',
      'hv_calc_W_m2K', 'hTP_obs_W_m2K'],
         [r + (r[0] * 1e-3 * LB2KG, r[4] * 1e-3 * BTU_IN2_S_R, r[5] * 1e-3 * BTU_IN2_S_R) for r in TABLE4],
         dict(W_kg_s='%.4e', hv_calc_W_m2K='%.0f', hTP_obs_W_m2K='%.0f'))
    with open(OUT + 'digitization_report.txt', 'w') as f:
        f.write('\n'.join(report) + '\n')
    qc_overlays(R)


def qc_overlays(R):
    def save(im, name, maxw=2000):
        if im.width > maxw: im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
        im.save(OUT + name, optimize=True)
    f = R['f20']; save(qc_image(f['a'], f['g'], f['det'], f['temps'], crop=(270, 820, 2250, 2140)), 'qc_overlay_fig20.png')
    ims = [qc_image(R[k]['a'], R[k]['g'], R[k]['det'], R[k]['temps'], crop=c) for k, c in
           (('f6', (280, 620, 2180, 1850)), ('f7', (420, 620, 2300, 1980)))]
    save(_hstack(ims), 'qc_overlay_fig06_fig07.png', 2400)
    ims = [qc_image(R[k]['a'], R[k]['g'], R[k]['det'], R[k]['temps'], crop=c) for k, c in
           (('f8', (400, 640, 2300, 2100)), ('f10', (380, 300, 2230, 2610)))]
    save(_hstack(ims), 'qc_overlay_fig08_fig10.png', 2400)
    ims = [qc_image(R[k]['a'], R[k]['g'], R[k]['det'], R[k]['temps'], crop=c) for k, c in
           (('f9', (340, 560, 2250, 2130)), ('f11', (450, 530, 2240, 2210)))]
    save(_hstack(ims), 'qc_overlay_fig09_fig11.png', 2400)
    f = R['f12']; a = f['a']; g = f['g']
    im = qc_image(a, g, [], {}, crop=None); d = ImageDraw.Draw(im)
    ys = np.arange(800, 2080, 20)
    for j in (2, 3):
        pts = []
        for r in f['rows']:
            vals = g.yv(np.full(len(ys), r[0]), ys)   # value along this column -> invert for display
            pts.append((r[0], float(np.interp(r[j], vals[::-1], ys[::-1]))))
        d.line(pts, fill=(230, 0, 0) if j == 2 else (0, 0, 230), width=2)
    save(im.crop((340, 780, 2180, 2090)), 'qc_overlay_fig12.png')


def _hstack(ims):
    H = max(i.height for i in ims); W = sum(i.width for i in ims) + 20 * (len(ims) - 1)
    M = Image.new('RGB', (W, H), (255, 255, 255)); x = 0
    for i in ims: M.paste(i, (x, 0)); x += i.width + 20
    return M


def build_report(R):
    L = ['WANL-TNR-102 digitization report (analysis/digitize_wanl_lh2.py)', 'PDF sha256 %s' %
         hashlib.sha256(open(PDF, 'rb').read()).hexdigest(), '', 'CALIBRATION']
    units = {'f20': ('s', 'R'), 'f6': ('1e-3lb/s', 's'), 'f7': ('1e-3lb/s', 's'), 'f8': ('s', 'R'), 'f9': ('s', 'psi'),
             'f10': ('s', 'R'), 'f11': ('s', 'psi'), 'f12': ('s', 'R')}
    for k, (ux, uy) in units.items():
        L.append('  ' + R[k]['g'].report(k.replace('f', 'Fig '), ux, uy))
    L += ['', 'MARKER DETECTION AND CURATION']
    for k in ('f20', 'f6', 'f7', 'f8', 'f9', 'f10', 'f11'):
        det = R[k]['det']; from collections import Counter
        c = Counter((d['k'], d['src'].split(':')[0]) for d in det)
        L.append('  %s: %d markers %s' % (k.replace('f', 'Fig '), len(det), dict(sorted(c.items()))))
        L += ['    ' + l for l in R[k]['log']]
    L += ['', 'CROSS-CHECKS'] + ['  ' + l for l in crosschecks(R)]
    S = fig20_series(R)
    L += ['', 'FIG 20 SERIES (t s, T R, quality)']
    for tube, dep in (('Cu', 0.0), ('Al', 0.07), ('Al', 0.18), ('Al', 0.34)):
        ss = sorted((s for s in S if s['tube'] == tube and s['depth_in'] == dep), key=lambda s: s['t'])
        L.append('  %s depth %.2f in: n=%d, t %.2f..%.2f s, T %.1f..%.1f R' % (tube, dep, len(ss), ss[0]['t'], ss[-1]['t'],
                                                                           ss[0]['T_R'], ss[-1]['T_R']))
        L.append('    ' + '; '.join('%.2f %.1f %s' % (s['t'], s['T_R'], s['q'][:3]) for s in ss))
    return L


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    assert mode in ('write', 'check'), 'usage: digitize_wanl_lh2.py write|check'
    P = extract_pages(save=(mode == 'write'))
    R = process(P)
    rep = build_report(R)
    print('\n'.join(rep))
    if mode == 'write':
        write_all(R, rep)
        print('wrote', OUT)


if __name__ == '__main__':
    main()
