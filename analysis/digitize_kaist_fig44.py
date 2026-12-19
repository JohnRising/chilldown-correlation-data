"""Digitize Jin (2019) KAIST PhD thesis Fig. 4-4 (PDF p.90, printed p.76): measured ("exp.") outer-wall temperature
histories of the 7 m horizontal chill-down line, six panels (a)-(f); and Fig. 4-7 (PDF p.93) exp./cal. chill-down times.

Thesis: Lingxue Jin, 'Experimental and numerical investigation on heat transfer characteristics of cryogenic line
chill-down process', KAIST PhD thesis 2019. PDF lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf.

Source images: Fig. 4-4 is three embedded DCT (JPEG) RGB rasters, each holding two panels side by side
(xref 273 = (a)|(b) 1079x434 px, 275 = (c)|(d) 1103x433, 277 = (e)|(f) 1128x429), each with a JPX soft mask (xref
272/274/276). The RGB stream is black where the mask is transparent, so images are composited onto white:
rgb*alpha + 255*(1-alpha). Extraction is lossless w.r.t. the PDF (no re-rendering); the JPEG itself is lossy and
chroma-subsampled, which limits colour separation of the thin "exp." marker outlines. Fig. 4-7 = xref 293 (974x740)
with smask 292, same treatment.  (Page 90 holds 8 image objects: 3 JPEG + 3 smask + the KAIST watermark png + its
smask.)

Method (Fig. 4-4):
 1. Calibration: plot frame lines (black, max channel < 110) located per panel as darkness-weighted centroids;
    inward tick marks on the bottom and left axes detected and matched to their nominal values (major and minor);
    linear least squares pixel -> value over ticks + frame lines (frame = axis limits in these Origin plots).
    Residuals are reported.
 2. Model ("cal.") lines are thick (4-5 px), fully saturated: located as pixels whose 5x5 mean of colour saturation
    exceeds a threshold, dilated by 3 px -> occlusion mask. Legend sample segments (auto-detected horizontal colour
    runs >= 28 px in the upper-right quarter) are added to the occlusion mask.
 3. "exp." series = pixels of the series colour family (blue: B-max(R,G) > 28; red family: R-max(G,B) > 28) that are
    not in the occlusion mask, marker interiors filled (binary closing + hole filling).
    LOX: the red family holds Tw,B (red, open circles) and Tw,C2 (dark red, open diamonds); JPEG chroma subsampling
    makes per-pixel red/dark-red separation unreliable, so the two are separated by geometry: per column the
    red-family clusters are assigned by continuity, with B always the warmer (upper) one (true in both LOX panels
    until both reach the saturation plateau, where they merge and are flagged).
 4. Per image column: clusters (gap <= 3 px) of exp pixels; the one nearest the previously tracked value is taken.
    Its centre is (top+bottom)/2 if it does not touch the occlusion mask (flag 0). If it touches the model line on one
    side only, the centre is the visible outer edge shifted by the local typical half-width of the clean band
    (flag 1); if exp pixels appear on both sides of a model line they are merged across it (flag 1). Columns with no
    exp pixel near the track are filled by linear interpolation (flag 2).
    Quench drops: if the selected cluster (or the thin connecting line below it) spans much more than a marker, the
    column contributes two points (entry, exit) so the near-vertical drop is preserved.
 5. Polyline -> uniform time grid by linear interpolation; flag of a grid point = max flag of the bracketing columns.

Usage:  .venv/bin/python analysis/digitize_kaist_fig44.py write    (regenerates all outputs in data/kaist_7m/)
        .venv/bin/python analysis/digitize_kaist_fig44.py          (dry run: prints diagnostics only)
"""
import io, sys, json
import numpy as np, pandas as pd
from PIL import Image
from scipy import ndimage as ndi

PDF = 'lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf'
OUT = 'data/kaist_7m/'
SMASK = {273: 272, 275: 274, 277: 276, 293: 292}
DIL = (3, 5)   # occlusion mask = model-line centre region dilated by +-1 px vertically, +-2 px horizontally
              # (JPEG/anti-alias fringe of the model strokes is ~1 px; wider across steep segments)
CLO = 3     # binary closing of the exp masks (bridges hollow-marker outlines)

GEOM = {'LN2': 'vacuum-jacketed SS304 inner line, OD 12.7 mm, wall 1.25 mm (ID 10.2 mm), 7 m horizontal (thesis Sec. 2)',
        'LAr': 'vacuum-jacketed SS304 inner line, OD 12.7 mm, wall 1.25 mm (ID 10.2 mm), 7 m horizontal (thesis Sec. 2)',
        'LOX': 'foam-insulated SS316 line, OD 12.7 mm, ID 10.2 mm, 7 m horizontal (thesis Sec. 2)'}
STATIONS = {'LN2': 'Tw_A at Location A = 1.0 m, Tw_B at Location B = 6.5 m from test-section inlet; outer wall of inner pipe',
            'LAr': 'Tw_A at Location A = 1.0 m, Tw_B at Location B = 6.5 m from test-section inlet; outer wall of inner pipe',
            'LOX': 'Tw_A at Location A = 1.0 m, Tw_C2 at Location C = 5.0 m (C2 = side TC), Tw_B at Location B = 6.5 m from inlet; outer wall'}

# panel definitions. title_* = values printed in the panel title (read from the rendered image);
# table = matching row of thesis Table 2-3 (LN2) / 2-4 (LAr) / 2-5 (LOX): avg Pin kPa, avg G kg/m2s, Re_v
PANELS = {
 'a': dict(xref=273, side=0, fluid='LN2', case=13, table='Table 2-3', Pin=250, G=32.3, Rev=53843, title='Re_l = 2794, P_in = 250 kPa, G = 32.3 kg/m2s',
           x=(0, 400, 25), y=(60, 300, 15), dt=1.0, series=['A', 'B']),
 'b': dict(xref=273, side=1, fluid='LN2', case=4, table='Table 2-3', Pin=373, G=55.6, Rev=87189, title='Re_l = 5559, P_in = 373 kPa, G = 55.6 kg/m2s',
           x=(0, 210, 15), y=(60, 300, 15), dt=0.5, series=['A', 'B']),
 'c': dict(xref=275, side=0, fluid='LAr', case=4, table='Table 2-4', Pin=296, G=44.4, Rev=55086, title='Re_l = 2415, P_in = 296 kPa, G = 44.4 kg/m2s',
           x=(0, 400, 25), y=(90, 300, 15), dt=1.0, series=['A', 'B']),
 'd': dict(xref=275, side=1, fluid='LAr', case=10, table='Table 2-4', Pin=362, G=56.9, Rev=68527, title='Re = 3309, P_in = 362 kPa, G = 56.9 kg/m2s',
           x=(0, 300, 25), y=(90, 300, 15), dt=1.0, series=['A', 'B']),
 'e': dict(xref=277, side=0, fluid='LOX', case=12, table='Table 2-5', Pin=557, G=24.5, Rev=29105, title='Re = 2071, P_in = 557 kPa, G = 24.5 kg/m2s',
           x=(0, 500, 50), y=(90, 300, 15), dt=1.0, series=['A', 'C2', 'B']),
 'f': dict(xref=277, side=1, fluid='LOX', case=5, table='Table 2-5', Pin=817, G=41.6, Rev=46704, title='Re = 4010, P_in = 817 kPa, G = 41.6 kg/m2s',
           x=(0, 300, 25), y=(90, 300, 15), dt=1.0, series=['A', 'C2', 'B']),
}

# Coarse guide polylines (t [s], T [K]) per exp. series, read by eye from calibrated, gridded zooms of each panel.
# Used ONLY to associate pixel clusters with a series (gate +-9 px around the guide); never used as data.
GUIDES = {
 'a': {'A': [(0, 288), (10, 276), (30, 248), (50, 222), (80, 190), (100, 172), (120, 158), (140, 146), (150, 140), (156, 136),
             (158, 128), (160, 118), (163, 105), (166, 95), (169, 89), (172, 87.5), (200, 87.5), (250, 87.5), (300, 87.5), (330, 87.5)],
       'B': [(0, 293), (30, 292), (60, 289), (90, 282), (110, 276), (130, 266), (150, 253), (170, 243), (190, 230), (210, 212),
             (230, 190), (250, 168), (270, 150), (290, 138), (294, 134), (296, 125), (298, 112), (300, 100), (303, 92), (308, 88),
             (320, 87.5), (328, 87.5)]},
 'b': {'A': [(0.5, 288), (3, 283), (5, 275), (10, 262), (15, 243), (20, 236), (25, 224), (30, 214), (35, 204), (40, 197), (50, 184),
             (60, 168), (70, 157), (80, 150), (85, 147), (90, 138), (95, 137), (100, 134), (101, 131), (102, 112), (105, 102), (110, 95),
             (115, 94), (150, 93.5), (186, 93.5)],
       'B': [(0.5, 292), (20, 291), (40, 286), (60, 276), (80, 256), (90, 242), (100, 232), (110, 220), (120, 210), (130, 198),
             (140, 183), (150, 173), (160, 163), (170, 155), (180, 142), (185, 134), (188, 122), (190, 104), (192, 95), (195, 94), (200, 93)]},
 'c': {'A': [(1, 281), (10, 268), (30, 243), (50, 222), (70, 203), (90, 187), (110, 172), (130, 160), (140, 152), (145, 148),
             (148, 140), (150, 130), (152, 115), (153, 108), (158, 108), (165, 104), (170, 103), (200, 103), (250, 103), (300, 103), (332, 103)],
       'B': [(0, 289), (30, 287), (50, 283), (70, 277), (100, 268), (130, 257), (160, 240), (190, 226), (200, 220), (230, 203),
             (260, 186), (290, 166), (305, 157), (310, 150), (315, 138), (318, 125), (322, 112), (330, 107), (340, 103), (347, 101)]},
 'd': {'A': [(1, 286), (5, 278), (10, 268), (15, 257), (20, 250), (30, 233), (40, 224), (50, 214), (70, 195), (90, 180), (110, 165),
             (120, 155), (122, 145), (124, 130), (126, 118), (130, 114), (135, 110), (140, 107), (150, 106), (200, 105), (250, 104), (264, 102)],
       'B': [(0, 290), (20, 290), (40, 285), (60, 277), (80, 267), (100, 256), (130, 236), (150, 225), (160, 216), (180, 200),
             (200, 188), (220, 176), (240, 163), (245, 157), (248, 150), (250, 142), (252, 132), (254, 125), (256, 117), (260, 113), (263, 109)]},
 'e': {'A': [(1, 283), (10, 272), (30, 253), (50, 240), (60, 233), (80, 219), (100, 205), (120, 190), (140, 175), (150, 167), (158, 161),
             (160, 148), (162, 140), (164, 130), (166, 123), (170, 119), (180, 117), (200, 115), (250, 115), (300, 114), (350, 113),
             (400, 113), (455, 110)],
       'C2': [(3, 282), (10, 276), (20, 272), (30, 269), (40, 267), (60, 264), (80, 261), (100, 257), (120, 251), (140, 244),
              (160, 236), (200, 223), (230, 208),
              (260, 193), (280, 185), (300, 175), (320, 162), (328, 155), (330, 140), (333, 133), (340, 127), (350, 120), (360, 116),
              (380, 114), (420, 114), (455, 112)],
       'B': [(3, 283), (10, 280), (20, 278), (40, 275), (60, 273), (80, 271), (100, 267), (120, 263), (140, 257), (160, 251),
             (180, 246), (210, 238), (240, 227), (270, 217),
             (300, 207), (330, 193), (360, 182), (380, 172), (395, 160), (398, 152), (400, 137), (402, 130), (405, 125), (410, 118),
             (420, 115), (455, 112)]},
 'f': {'A': [(1, 287), (5, 282), (10, 272), (20, 258), (30, 246), (40, 236), (50, 226), (60, 216), (70, 206), (80, 196), (90, 186),
             (100, 175), (105, 168), (108, 155), (109, 145), (111, 133), (115, 127), (120, 125), (130, 123), (150, 121), (180, 120),
             (200, 120), (220, 116), (240, 113), (260, 115), (280, 115), (300, 110)],
       'C2': [(1, 286), (10, 280), (20, 276), (30, 273), (40, 270), (50, 268), (60, 265), (70, 262), (80, 258), (90, 254),
              (100, 250), (110, 244), (120, 238), (140, 226), (150, 218), (170, 205), (190, 191), (200, 182), (210, 168), (214, 155), (217, 148), (219, 133), (221, 127), (224, 122), (230, 121), (260, 120), (300, 120)],
       'B': [(1, 288), (10, 285), (20, 283), (30, 281), (40, 279), (50, 277), (60, 275), (70, 272), (80, 269), (90, 266),
             (100, 262), (110, 258), (120, 253), (140, 247), (160, 237), (180, 221), (200, 203), (220, 192), (240, 178), (250, 168), (253, 160), (255, 147), (257, 133), (260, 125), (265, 121), (280, 118), (300, 117)]},
}

# Time windows (s) in which tracked points are discarded after visual QC (series not separable there); the window
# is then bridged by linear interpolation (flag 2).
#  (f) B, 12-44 s: Tw,B (exp.) runs beneath / merges with the Tw,C (cal.) line and the Tw,C2 (exp.) band; the
#      tracker alternates between them.
#  (e) B, 15-54 s: same situation (Tw,B exp. beneath the Tw,C cal. line; picks jump to the C2 band / line fringe).
EXCLUDE = {'e': {'B': [(15.0, 54.0)]}, 'f': {'B': [(12.0, 44.0)]}}


# ------------------------------------------------------------------ image extraction
def composite(xref):
    import fitz
    d = fitz.open(PDF)
    e = d.extract_image(xref); m = d.extract_image(SMASK[xref])
    rgb = np.asarray(Image.open(io.BytesIO(e['image'])).convert('RGB')).astype(float)
    al = np.asarray(Image.open(io.BytesIO(m['image'])).convert('L')).astype(float)[..., None] / 255.
    return np.clip(rgb * al + 255. * (1 - al), 0, 255).round().astype(int), (e['ext'], e['width'], e['height'])


def panel_image(p):
    a, _ = composite(p['xref']); W = a.shape[1]; h = W // 2
    return (a[:, :h], 0) if p['side'] == 0 else (a[:, h:], h)


# ------------------------------------------------------------------ calibration
def _centroid(prof, lo, hi):
    i = lo + int(np.argmax(prof[lo:hi]))
    sel = [j for j in range(i - 3, i + 4) if prof[j] > 0.5 * prof[i]]
    w = prof[sel]; return float((np.array(sel) * w).sum() / w.sum())


def calibrate(a, p):
    dark = a.max(2) < 110; H, W = dark.shape
    rp = dark.sum(1).astype(float); cp = dark.sum(0).astype(float)
    Yb = _centroid(rp, H // 2, H - 15); Yt = _centroid(rp, 5, H // 3)
    Xl = _centroid(cp, 10, W // 3); Xr = _centroid(cp, 2 * W // 3, W - 2)
    yb, xl = int(round(Yb)), int(round(Xl))

    def runs(idx):
        g = []
        for q in idx:
            if g and q - g[-1][-1] <= 1: g[-1].append(q)
            else: g.append([q])
        return [float(np.mean(q)) for q in g]
    # inward ticks: dark pixels 3 px inside the axis line centre (axis line ~2 px)
    bt = runs([x for x in range(xl + 4, int(Xr) - 3) if dark[yb - 3, x]])
    lt = runs([y for y in range(int(Yt) + 4, yb - 3) if dark[y, xl + 3]])
    out = {}
    for ax, ticks, (v0, v1, st), f0, f1 in [('x', bt, p['x'], Xl, Xr), ('y', lt, p['y'], Yb, Yt)]:
        vals = np.arange(v0 + st, v1 - st / 2, st)
        pred = f0 + (vals - v0) / (v1 - v0) * (f1 - f0)
        pix, vv = [], []
        for v, pr in zip(vals, pred):
            c = [t for t in ticks if abs(t - pr) < 3.0]
            if c: pix.append(min(c, key=lambda t: abs(t - pr))); vv.append(v)
        pix_all = np.array(pix + [f0, f1]); v_all = np.array(vv + [v0, v1])
        cf = np.polyfit(pix_all, v_all, 1)
        res_t = np.array(vv) - np.polyval(cf, pix)
        res_f = np.array([v0, v1]) - np.polyval(cf, [f0, f1])
        out[ax] = dict(coef=cf, n_ticks=len(pix), n_expected=len(vals), tick_res_max_px=float(np.abs(res_t).max() / abs(cf[0])),
                       tick_res_rms_px=float(np.sqrt((res_t ** 2).mean()) / abs(cf[0])), frame_res_max_px=float(np.abs(res_f).max() / abs(cf[0])),
                       per_px=float(abs(cf[0])))
    out['frame'] = (Xl, Xr, Yt, Yb)
    return out


# ------------------------------------------------------------------ colour masks
def masks(a, p, frame):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    sb = B - np.maximum(R, G); sr = R - np.maximum(G, B)
    blue = sb > 28; red = sr > 28
    U5 = lambda m: ndi.uniform_filter(m.astype(float), 5)
    # model lines: thick (4-5 px) strokes of fully opaque saturated colour. Core pixel = near full alpha (small
    # off-channels) and saturated; a pixel is model-line centre if >= 45% of its 5x5 window are core pixels.
    core_b = (sb >= 170) & (np.maximum(R, G) < 70)
    core_r = (sr >= 170) & (np.maximum(G, B) < 70)
    core_d = np.zeros_like(core_r)
    if p['fluid'] == 'LOX':   # dark-red model line Tw,C (cal.), RGB ~ (110-135, 0, 0)
        core_d = (sr >= 70) & (np.maximum(G, B) < 55) & (R < 175)
        core_r &= R >= 175
    cal_b = U5(core_b) >= 0.45
    cal_r = U5(core_r) >= 0.45
    cal_d = U5(core_d) >= 0.45
    cal = ndi.binary_dilation(cal_b | cal_r | cal_d, np.ones(DIL))
    Xl, Xr, Yt, Yb = frame
    inside = np.zeros_like(blue)
    inside[int(Yt) + 2:int(Yb) - 1, int(Xl) + 2:int(Xr) - 1] = True
    # legend samples: long horizontal colour runs in the upper-right part of the plot
    leg = np.zeros_like(blue); boxes = []
    anyc = (blue | red) & inside
    for y in range(int(Yt) + 2, int(Yt + 0.5 * (Yb - Yt))):
        xs = np.where(anyc[y, int(Xl + 0.5 * (Xr - Xl)):int(Xr)])[0] + int(Xl + 0.5 * (Xr - Xl))
        if len(xs) < 28: continue
        for r in np.split(xs, np.where(np.diff(xs) > 8)[0] + 1):
            if len(r) >= 28: boxes.append((r[0] - 3, r[-1] + 3, y - 7, y + 7))
    if boxes:   # whole legend block: from the sample segments to the right frame (text is black anyway)
        bx0 = min(b[0] for b in boxes); by0 = min(b[2] for b in boxes); by1 = max(b[3] for b in boxes)
        leg[by0:by1 + 1, bx0:int(Xr)] = True
    occ = (cal | leg) & inside
    # exp candidates: any visibly non-white pixel that is not neutral grey/black, not model line, not legend.
    # family by the sign of the locally smoothed (B-R) of non-white pixels (JPEG chroma is subsampled 2x2).
    nonwhite = (255 - a.min(2)) > 38
    neutral = (a.max(2) - a.min(2)) < 12
    cand = nonwhite & ~neutral & inside & ~occ
    w = cand.astype(float)
    sgn = ndi.gaussian_filter(w * (B - R), 1.5) / np.maximum(ndi.gaussian_filter(w, 1.5), 1e-6)
    blue = cand & (sgn > 0); red = cand & (sgn <= 0)

    def clean(m):
        m = ndi.binary_closing(m, np.ones((CLO, CLO))) & ~occ & inside
        m = ndi.binary_fill_holes(m)
        lab, n = ndi.label(m)
        if n:
            sz = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, 1 + np.where(sz >= 4)[0])
        return m
    return dict(blue=clean(blue), red=clean(red), occ=occ, cal=cal & inside, leg=leg, legboxes=boxes, inside=inside,
                line={'A': cal_b & inside & ~leg, 'B': cal_r & inside & ~leg, 'C2': cal_d & inside & ~leg})


# ------------------------------------------------------------------ tracking
def clusters(col, occ, gap=4):
    """Runs of exp pixels in one image column (gaps <= gap px bridged). touch_* = occlusion within 2 px."""
    ys = np.where(col)[0]
    if len(ys) == 0: return []
    out = []
    for r in np.split(ys, np.where(np.diff(ys) > gap + 1)[0] + 1):
        lo, hi = int(r[0]), int(r[-1])
        if hi - lo < 1: continue
        out.append(dict(lo=lo, hi=hi, c=(lo + hi) / 2, touch_top=bool(occ[max(lo - 2, 0):lo].any()),
                        touch_bot=bool(occ[hi + 1:hi + 3].any())))
    return out


def guide_rows(guide, cal, xs):
    """Guide polyline (t,T) -> expected pixel row for each image column x."""
    g = np.array(guide, dtype=float)
    t = np.polyval(cal['x']['coef'], xs)
    T = np.interp(t, g[:, 0], g[:, 1], left=np.nan, right=np.nan)
    return (T - cal['y']['coef'][1]) / cal['y']['coef'][0]


def track_guided(mask, occ, cal, guides, gate=9):
    """Guided continuity tracking. guides: dict series -> coarse (t,T) polyline read by eye from the panel (GUIDES);
    the guide is ONLY used to decide which pixel cluster belongs to which series - every output value comes from the
    pixels. Per column, a cluster is accepted for a series if it overlaps [guide-gate, guide+gate] (gate widened by
    the local guide slope so near-vertical drops are captured); among accepted clusters the one nearest to the
    previous tracked row (or the guide when the track is new) is taken. A cluster is shared between two series only
    where their guides are < 8 px apart (curves merged on the plot) -> such points get flag 1.
    Clusters split by an occluding model line within the gate are merged (straddle -> flag 1)."""
    Xl, Xr, Yt, Yb = cal['frame']
    xs = np.arange(int(Xl) + 3, int(Xr) - 1)
    G = {n: guide_rows(g, cal, xs) for n, g in guides.items()}
    raw = {n: [] for n in guides}; prev = {n: None for n in guides}
    for i, x in enumerate(xs):
        cl = clusters(mask[:, x], occ[:, x])
        used = {}
        for n in guides:
            gy = G[n][i]
            if np.isnan(gy): continue
            sl = np.nanmax(np.abs(G[n][max(i - 2, 0):i + 3] - gy)) if i > 0 else 0
            lo_g, hi_g = gy - gate - sl, gy + gate + sl
            acc = [j for j, c in enumerate(cl) if c['hi'] >= lo_g and c['lo'] <= hi_g]
            if not acc: continue
            ref = prev[n] if prev[n] is not None and abs(prev[n] - gy) < gate + sl + 4 else gy
            def d(j):
                c = cl[j]; return 0 if c['lo'] <= ref <= c['hi'] else min(abs(c['lo'] - ref), abs(c['hi'] - ref))
            acc.sort(key=d)
            j = acc[0]; c = dict(cl[j]); strad = False
            # straddle: another accepted cluster on the other side of an occluded gap (model line through the band)
            for k in acc[1:]:
                o = cl[k]; a0, a1 = (c, o) if c['lo'] < o['lo'] else (o, c)
                gap = occ[a0['hi'] + 1:a1['lo'], x]
                if len(gap) and gap.mean() > 0.6 and len(gap) <= 12 and a1['hi'] - a0['lo'] <= 30:
                    c = dict(lo=a0['lo'], hi=a1['hi'], c=(a0['lo'] + a1['hi']) / 2, touch_top=a0['touch_top'], touch_bot=a1['touch_bot'])
                    strad = True; break
            shared = False
            for m, (jj, gm) in used.items():
                if jj == j:
                    if abs(gm - gy) < 8: shared = True
                    else: c = None
            if c is None: continue
            used[n] = (j, gy)
            raw[n].append([x, c['lo'], c['hi'], c['touch_top'], c['touch_bot'], strad or shared])
            prev[n] = c['c']
    return {n: centres(np.array(raw[n], dtype=float)) for n in guides}


def centres(P, win=25):
    """Column clusters -> curve points (x, y, flag, lo, hi). See module docstring (step 4)."""
    if len(P) == 0: return []
    span = P[:, 2] - P[:, 1]
    clean_ = (P[:, 3] == 0) & (P[:, 4] == 0) & (P[:, 5] == 0)
    flat = clean_ & (span < 16)
    w_glob = np.median(span[flat]) if flat.sum() >= 10 else 7.0
    out = []
    for x, lo, hi, tt, tb, sp in P:
        w = (np.abs(P[:, 0] - x) <= win) & clean_ & (span < 18)
        wd = np.median(span[w]) if w.sum() >= 5 else w_glob      # local full width of the exp band
        if hi - lo > wd + 14:      # near-vertical drop: entry and exit points of this column
            out.append((x - 0.25, lo + wd / 2, 1, lo, hi)); out.append((x + 0.25, hi - wd / 2, 1, lo, hi)); continue
        trunc = (hi - lo) < wd - 1.5
        if sp or (tt and tb):
            y, f = (lo + hi) / 2, 1
        elif tt and trunc:       # upper edge hidden under a model line / legend: lower edge is the reliable one
            y, f = hi - wd / 2, 1
        elif tb and trunc:
            y, f = lo + wd / 2, 1
        else:
            y, f = (lo + hi) / 2, 0
        out.append((x, y, f, lo, hi))
    return despike(out)


def despike(out, win=7, thr=5.0):
    """Drop isolated points that deviate > thr px from the median of their left neighbours, from the median of their
    right neighbours (within win columns) and from the straight line joining those two medians: picks of model-line
    fringe or of the other series. Points agreeing with one side (genuine steps / quench fronts) or with the local
    slope are kept. Dropped columns count as gaps (filled / interpolated later)."""
    if len(out) < 5: return out
    Q = np.array([r[:3] + (r[4] - r[3],) for r in out])
    keep = np.ones(len(Q), bool)
    for i in range(len(Q)):
        if Q[i, 3] > 20: continue                  # column in a steep drop: not tested
        L = (Q[:, 0] < Q[i, 0]) & (Q[:, 0] >= Q[i, 0] - win)
        R_ = (Q[:, 0] > Q[i, 0]) & (Q[:, 0] <= Q[i, 0] + win)
        if L.sum() < 2 or R_.sum() < 2: continue
        xl, yl = np.median(Q[L, 0]), np.median(Q[L, 1]); xr, yr = np.median(Q[R_, 0]), np.median(Q[R_, 1])
        yi = yl + (yr - yl) * (Q[i, 0] - xl) / (xr - xl)
        if min(abs(Q[i, 1] - yl), abs(Q[i, 1] - yr), abs(Q[i, 1] - yi)) > thr:
            keep[i] = False
    return [r for r, k in zip(out, keep) if k]


def fill_gaps(pts, line, gate=10, maxoff=8, x_start=None):
    """Fill gaps (> 2 image columns without a visible exp cluster) where the exp curve runs beneath the model line
    of the same station. The occluding model line's centreline (core mask, undilated) is followed through the gap by
    continuity, starting at the cluster nearest the last visible exp point; the fill is accepted only if the line is
    found in every gap column and both gap ends lie within maxoff px of it. Filled value = model centreline + the exp
    offset from the line, linearly blended between the two gap ends (flag 3). The exp markers (~8-10 px) are fully
    hidden only if their centre is within ~2 px of the line centre (line 4-5 px + 2 px occlusion margin each side),
    so flag-3 values carry about +-2 px (+-1.5 K) extra uncertainty. Otherwise the gap stays linear-interpolated
    downstream (flag 2). If x_start (column where the guide - i.e. the visible start of the exp curve - begins) lies
    left of the first tracked point, the same line-following is done backwards to x_start with the offset of the
    first tracked point (leading segment hidden under the model line near t = 0).
    Returns (points, list of (x_start, x_end, how))."""
    if not pts: return pts, []
    P = sorted(pts, key=lambda r: r[0]); out = [P[0]]; gaps = []
    def runs_at(x):
        ys = np.where(line[:, x])[0]
        if not len(ys): return []
        return [(r[0], r[-1]) for r in np.split(ys, np.where(np.diff(ys) > 1)[0] + 1)]
    def nearest(rr, y):
        return min(rr, key=lambda r: 0 if r[0] <= y <= r[1] else min(abs(r[0] - y), abs(r[1] - y))) if rr else None
    def d(r, y): return 0 if r[0] <= y <= r[1] else min(abs(r[0] - y), abs(r[1] - y))
    for q in P[1:]:
        p0 = out[-1]
        xa, xb = int(np.ceil(p0[0])), int(np.floor(q[0]))
        if q[0] - p0[0] <= 2.5:
            out.append(q); continue
        ok = True; seq = []; prev = p0[1]
        for x in range(xa, xb + 1):
            r = nearest(runs_at(x), prev)
            if r is None or d(r, prev) > gate: ok = False; break
            seq.append((x, r)); prev = (r[0] + r[1]) / 2 if r[1] - r[0] < 12 else (r[1] if r[1] - r[0] < 80 else prev)
        if ok:
            ca = (seq[0][1][0] + seq[0][1][1]) / 2 if seq[0][1][1] - seq[0][1][0] < 12 else p0[1]
            cb = (seq[-1][1][0] + seq[-1][1][1]) / 2 if seq[-1][1][1] - seq[-1][1][0] < 12 else q[1]
            oa, ob = p0[1] - ca, q[1] - cb
            if abs(oa) > maxoff or abs(ob) > maxoff or d(seq[-1][1], q[1]) > gate: ok = False
        if ok:
            for x, (lo, hi) in seq:
                if x <= p0[0] or x >= q[0]: continue
                fr = (x - p0[0]) / (q[0] - p0[0]); off = oa + (ob - oa) * fr
                if hi - lo >= 12:    # steep model line in this column: entry / exit of the stroke (half width ~2.5 px)
                    out.append((x - 0.25, lo + 2.5 + off, 3, lo, hi)); out.append((x + 0.25, hi - 2.5 + off, 3, lo, hi))
                else:
                    out.append((x, (lo + hi) / 2 + off, 3, lo, hi))
            gaps.append((p0[0], q[0], 'model-line'))
        else:
            gaps.append((p0[0], q[0], 'linear'))
        out.append(q)
    if x_start is not None and out[0][0] - x_start > 2.5:
        p0 = out[0]; prev = p0[1]; seq = []
        for x in range(int(np.floor(p0[0])), int(np.ceil(x_start)) - 1, -1):
            r = nearest(runs_at(x), prev)
            if r is None or d(r, prev) > gate: break
            seq.append((x, r)); prev = (r[0] + r[1]) / 2 if r[1] - r[0] < 12 else prev
        if seq and seq[0][1][1] - seq[0][1][0] < 12:
            oa = p0[1] - (seq[0][1][0] + seq[0][1][1]) / 2
            if abs(oa) <= maxoff:
                lead = [(x, (lo + hi) / 2 + oa, 3, lo, hi) for x, (lo, hi) in seq[::-1] if x < p0[0] and hi - lo < 12]
                if lead:
                    gaps.insert(0, (lead[0][0], p0[0], 'model-line (leading)'))
                    out = lead + out
    return out, gaps


def to_grid(pts, cal, dt):
    P = np.array(pts, dtype=float)
    t = np.polyval(cal['x']['coef'], P[:, 0]); T = np.polyval(cal['y']['coef'], P[:, 1]); f = P[:, 2]
    o = np.argsort(t, kind='stable'); t, T, f = t[o], T[o], f[o]
    tg = np.round(np.arange(np.ceil(t[0] / dt) * dt, t[-1] + 1e-9, dt), 3)
    Tg = np.interp(tg, t, T)
    j = np.clip(np.searchsorted(t, tg), 1, len(t) - 1)
    fg = np.maximum(f[j - 1], f[j])
    fg[((t[j] - t[j - 1]) > 2.5 * cal['x']['per_px']) & (fg < 3)] = 2      # inside an unfilled gap: interpolated
    return tg, Tg, fg.astype(int), (t, T, f)


def digitize_panel(key):
    p = PANELS[key]
    a, xoff = panel_image(p)
    cal = calibrate(a, p)
    M = masks(a, p, cal['frame'])
    g = GUIDES[key]
    res = {}
    # blue family holds one exp series (A) -> wide gate; the LOX red family holds two (B, C2) -> narrow gate
    res.update(track_guided(M['blue'], M['occ'], cal, {'A': g['A']}, gate=22))
    red = {s: g[s] for s in p['series'] if s != 'A'}
    res.update(track_guided(M['red'], M['occ'], cal, red, gate=7 if len(red) > 1 else 22))
    for s_, wins in EXCLUDE.get(key, {}).items():
        tt = lambda r: np.polyval(cal['x']['coef'], r[0])
        res[s_] = [r for r in res[s_] if not any(w0 <= tt(r) <= w1 for w0, w1 in wins)]
    gaps = {}
    for s_ in list(res):
        xs0 = (GUIDES[key][s_][0][0] - cal['x']['coef'][1]) / cal['x']['coef'][0]
        res[s_], gaps[s_] = fill_gaps(res[s_], M['line'][s_], x_start=xs0)
    M['gaps'] = gaps
    return p, a, xoff, cal, M, res


SCOL = {'A': 'cyan', 'B': 'lime', 'C2': 'magenta'}


def qc_png(key, p, a, cal, M, res, grids, fn):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(18, 6.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax[0].imshow(a.astype(np.uint8), interpolation='nearest')
    for s, pts in res.items():
        if not pts: continue
        P = np.array(pts)
        ax[0].plot(P[:, 0], P[:, 1], '-', color='k', lw=2.2)
        ax[0].plot(P[:, 0], P[:, 1], '-', color=SCOL[s], lw=1.0, label=f'Tw_{s} exp (digitized)')
        for fl, c in [(1, 'orange'), (3, 'yellow')]:
            m = P[:, 2] == fl
            ax[0].plot(P[m, 0], P[m, 1], '.', color=c, ms=2)
    Xl, Xr, Yt, Yb = cal['frame']
    ax[0].plot([Xl, Xr, Xr, Xl, Xl], [Yb, Yb, Yt, Yt, Yb], 'g:', lw=0.8)
    for x0, x1, y0, y1 in M['legboxes'][:1]: pass
    ax[0].set_xlim(Xl - 15, Xr + 10); ax[0].set_ylim(Yb + 15, Yt - 10)
    ax[0].legend(loc='lower left', fontsize=8); ax[0].set_title(f'Fig 4-4({key}) raster + digitized exp. tracks (dots: orange flag 1, yellow flag 3)')
    for s, (tg, Tg, fg) in grids.items():
        ax[1].plot(tg, Tg, '-', color={'A': 'b', 'B': 'r', 'C2': 'darkred'}[s], lw=1, label=f'Tw_{s}')
        ax[1].plot(tg[fg == 1], Tg[fg == 1], '.', color='orange', ms=2)
        ax[1].plot(tg[fg == 2], Tg[fg == 2], 'x', color='k', ms=3)
        ax[1].plot(tg[fg == 3], Tg[fg == 3], '+', color='m', ms=3)
    ax[1].set_xlim(p['x'][0], p['x'][1]); ax[1].set_ylim(p['y'][0], p['y'][1]); ax[1].grid(alpha=.3)
    ax[1].set_xlabel('t [s]'); ax[1].set_ylabel('T_w [K]')
    ax[1].set_title(f"{p['fluid']} case {p['case']} (orange: flag 1, x: flag 2 linear, +: flag 3 under model line)"); ax[1].legend(fontsize=8)
    plt.tight_layout(); plt.savefig(fn, dpi=110); plt.close(fig)


def run_all(write=False):
    out = {}
    for k, p in PANELS.items():
        p, a, xoff, cal, M, res = digitize_panel(k)
        grids = {s: to_grid(res[s], cal, p['dt'])[:3] for s in p['series'] if res.get(s)}
        out[k] = (p, a, xoff, cal, M, res, grids)
        qc_png(k, p, a, cal, M, res, grids, (OUT if write else '/tmp/kaist/') + f'qc_fig4-4_{k}.png')
    return out


# ================================================================== Fig. 4-7 (chill-down times)
# Raster xref 293 (974x740) + smask 292. Origin scatter: Exp. (x) vs Cal. (y) line chill-down time, both 0-800 s.
# Markers (legend, px): LAr_Vacuum black filled square 11x12; LN2_Vacuum red filled triangle 15x13;
# LN2_Foam red triangle, lower ~5 rows filled, upper part white with thin outline; LOX_Foam circle d~13, lower half
# blue, upper half white with blue outline; LN2_S.Darr [27] magenta left-pointing triangle.
# Detection: per class a binary colour mask (black: opened 5x5 to remove the 1-2 px y=x / +-10 % lines) and greedy
# template matching (score = fraction of template pixels present; best peak accepted, its pixels removed, repeat).
# Point = centre of the marker bounding box (Origin centres markers on the datum).
# legend marker boxes (x0, x1, y0, y1 inclusive, image px): full marker bounding boxes of the legend symbols; the
# template of each class is the class colour mask inside this box, the datum is the box centre.
F47_LEGBOX = {'LAr_Vacuum': ('black', (244, 254, 117, 128)), 'LN2_Vacuum': ('red', (241, 257, 149, 162)),
              'LN2_Foam': ('red', (241, 257, 184, 197)), 'LOX_Foam': ('blue', (243, 255, 222, 234)),
              'LN2_S.Darr': ('mag', (240, 254, 256, 270))}
F47_THR = {'LAr_Vacuum': 0.5, 'LN2_Vacuum': 0.55, 'LN2_Foam': 0.6, 'LOX_Foam': 0.5, 'LN2_S.Darr': 0.45}
F47_LEGEND = dict(x0=225, x1=480, y0=100, y1=280)   # legend block (excluded from detection)


def fig47_masks(a):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    blk = (a.max(2) < 100) & ((a.max(2) - a.min(2)) < 40)
    return {'black': ndi.binary_opening(blk, np.ones((5, 5))),
            'red': (R > 150) & (G < 120) & (B < 120),
            'blue': (B > 140) & (R < 120) & (G < 120),
            'mag': (R > 170) & (B > 170) & (G < 110)}


def fig47_frame(a):
    dark = a.max(2) < 110; H, W = dark.shape
    rp = dark.sum(1).astype(float); cp = dark.sum(0).astype(float)
    return _centroid(cp, 10, W // 3), _centroid(cp, 2 * W // 3, W - 2), _centroid(rp, 5, H // 3), _centroid(rp, H // 2, H - 60)


def greedy_match(mask, tpl, thr, roi):
    T = np.array([[c == '#' for c in row] for row in tpl], float); n = T.sum()
    m = mask.copy().astype(float); found = []
    x0, x1, y0, y1 = roi
    while True:
        sc = ndi.correlate(m, T, mode='constant', origin=(-(T.shape[0] // 2), -(T.shape[1] // 2))) / n
        sc[:y0, :] = 0; sc[y1:, :] = 0; sc[:, :x0] = 0; sc[:, x1:] = 0
        iy, ix = np.unravel_index(np.argmax(sc), sc.shape)
        if sc[iy, ix] < thr: break
        found.append((iy, ix, float(sc[iy, ix])))
        m[iy:iy + T.shape[0], ix:ix + T.shape[1]][T > 0] = 0
    mask[:] = m > 0                      # propagate removals to the caller's working mask
    return found, T.shape


def digitize_fig47():
    a, info = composite(293)
    M = fig47_masks(a)
    blk = (a.max(2) < 100) & ((a.max(2) - a.min(2)) < 40)
    white = a.min(2) > 200
    X0, X1, Y0, Y1 = fig47_frame(a)       # frame = axis limits 0..800 s on both axes
    roi = (int(X0) + 2, int(X1) - 2, int(Y0) + 2, int(Y1) - 1)
    work = {k: v.copy() for k, v in M.items()}
    lg = F47_LEGEND
    for v in work.values(): v[lg['y0']:lg['y1'], lg['x0']:lg['x1']] = False
    def tpl_of(n):
        kind, (x0, x1, y0, y1) = F47_LEGBOX[n]
        T = (blk if kind == 'black' else M[kind])[y0:y1 + 1, x0:x1 + 1]
        return kind, T, [''.join('#' if v else ' ' for v in r) for r in T]
    pts = []
    for n in ['LAr_Vacuum', 'LOX_Foam', 'LN2_S.Darr']:
        kind, T, tpl = tpl_of(n)
        found, shp = greedy_match(work[kind], tpl, F47_THR[n], roi)
        for iy, ix, sc in found:
            pts.append(dict(series=n, x_px=ix + (shp[1] - 1) / 2, y_px=iy + (shp[0] - 1) / 2, score=sc, how='auto'))
    # red triangles: detect with the lower band common to both symbols, then classify by the apex region
    _, Tfull, _ = tpl_of('LN2_Vacuum'); _, Tfoam, tpl_band = tpl_of('LN2_Foam')
    band = [r if i >= 9 else ' ' * len(r) for i, r in enumerate(tpl_band)]
    found, shp = greedy_match(work['red'], band, F47_THR['LN2_Foam'], roi)
    apex = Tfull.copy(); apex[9:] = False                      # apex region of the filled triangle (rows 0-8)
    inner = apex & ~ndi.binary_dilation(Tfoam, np.ones((3, 3)))   # inside of the open (foam) triangle
    for iy, ix, sc in found:
        r = M['red'][iy:iy + shp[0], ix:ix + shp[1]]; w = white[iy:iy + shp[0], ix:ix + shp[1]]
        fr_red = (r & apex).sum() / apex.sum(); fr_white = (w & inner).sum() / max(inner.sum(), 1)
        n = 'LN2_Vacuum' if fr_red > 0.5 else ('LN2_Foam' if fr_white > 0.3 else 'LN2_Vacuum?')
        pts.append(dict(series=n, x_px=ix + (shp[1] - 1) / 2, y_px=iy + (shp[0] - 1) / 2, score=sc, how=f'auto (apex red {fr_red:.2f}, white {fr_white:.2f})'))
    for n, xp, yp, note in F47_MANUAL:
        pts.append(dict(series=n, x_px=xp, y_px=yp, score=np.nan, how='manual: ' + note))
    df = pd.DataFrame(pts)
    for n, xp, yp in F47_DELETE:
        df = df[~((df.series == n) & (abs(df.x_px - xp) < 3) & (abs(df.y_px - yp) < 3))]
    for (xp, yp), n in F47_RECLASS.items():
        m = (abs(df.x_px - xp) < 1) & (abs(df.y_px - yp) < 1) & df.series.str.startswith('LN2')
        assert m.sum() == 1, (xp, yp)
        df.loc[m, 'how'] = df.loc[m, 'how'] + f'; reclassified {df.loc[m, "series"].iloc[0]} -> {n} by visual QC'
        df.loc[m, 'series'] = n
    df['exp_time_s'] = (df.x_px - X0) / (X1 - X0) * 800
    df['cal_time_s'] = (Y1 - df.y_px) / (Y1 - Y0) * 800
    return a, (X0, X1, Y0, Y1), df.reset_index(drop=True)


# markers added / removed after visual QC of the overlay (x_px, y_px = marker centre in the 974x740 image)
F47_MANUAL = [('LOX_Foam', 372.0, 482.0, 'circle between auto #17/#18, missed (overlap)'),
              ('LAr_Vacuum', 437.0, 446.5, 'square partly behind LOX circle, missed'),
              ('LN2_Foam', 475.0, 403.5, 'open triangle partly behind LOX circle, missed'),
              ('LN2_Foam', 390.0, 465.0, 'open triangle between two squares, missed'),
              ('LN2_S.Darr', 195.5, 611.0, 'third (lowest) Darr point, broken into pieces by the axes/JPEG')]
F47_DELETE = [('LN2_Vacuum?', 403.0, 462.5)]      # duplicate pick of the triangle at (397, 467.5)
# triangles whose apex is hidden by another marker (auto class 'LN2_Vacuum?' or wrong): class set from the visible
# red fill of the triangle body in a 5x zoom
F47_RECLASS = {(362.0, 492.5): 'LN2_Vacuum', (369.0, 485.5): 'LN2_Vacuum', (397.0, 467.5): 'LN2_Vacuum',
               (453.0, 429.5): 'LN2_Vacuum', (479.0, 429.5): 'LN2_Vacuum', (472.0, 417.5): 'LN2_Vacuum',
               (417.0, 463.5): 'LN2_Vacuum'}


def fig47_qc(a, fr, df, fn):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(22, 10), gridspec_kw=dict(width_ratios=[1, 1.3]))
    c = {'LAr_Vacuum': 'lime', 'LN2_Vacuum': 'cyan', 'LN2_Foam': 'magenta', 'LOX_Foam': 'yellow', 'LN2_S.Darr': 'k'}
    for k in range(2):
        ax[k].imshow(a.astype(np.uint8), interpolation='nearest')
        for s, g in df.groupby('series'):
            ax[k].plot(g.x_px, g.y_px, 'x', color=c.get(s, 'orange'), ms=8, mew=2, label=f'{s} ({len(g)})')
            if k == 1:
                for i, r in g.iterrows(): ax[k].annotate(str(i), (r.x_px + 2, r.y_px - 2), fontsize=7, color='k')
    ax[0].legend(loc='lower right'); ax[0].set_title('Fig 4-7 detected markers (x = datum)')
    ax[1].set_xlim(300, 560); ax[1].set_ylim(530, 360); ax[1].set_title('zoom: dense region (labels = row index)')
    plt.tight_layout(); plt.savefig(fn, dpi=100); plt.close(fig)


# ================================================================== outputs
SRC = ("Jin, Lingxue, 'Experimental and numerical investigation on heat transfer characteristics of cryogenic line "
       "chill-down process', PhD thesis, KAIST, 2019; PDF lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf")
FLAGDOC = ("flag_X: 0 = exp marker band fully visible, value = band centre; 1 = band partly hidden (by a model line, the "
           "legend or the other exp series, or a column inside a steep quench drop), value from the visible edge + local "
           "band half-width / drop entry-exit; 2 = no exp pixels, linear interpolation between neighbouring digitized "
           "points; 3 = exp band entirely beneath the model (cal.) line of the same station, value = model-line "
           "centreline + exp offset blended between the gap ends (see README)")


def intervals(tg, fg, which, min_len=1.5):
    out = []; m = np.isin(fg, which); i = 0
    while i < len(m):
        if m[i]:
            j = i
            while j + 1 < len(m) and m[j + 1]: j += 1
            if tg[j] - tg[i] >= min_len or which == [2] and j > i: out.append((tg[i], tg[j]))
            i = j + 1
        else: i += 1
    return out


def quench_times(tg, Tg, plateau):
    """t_steep: time of steepest descent (3-point centred slope); t_end: first time T <= plateau + 5 K."""
    d = np.gradient(Tg, tg); dd = np.convolve(d, np.ones(3) / 3, mode='same')
    i = int(np.argmin(dd)); j = np.where(Tg <= plateau + 5.0)[0]
    return tg[i], (tg[j[0]] if len(j) else np.nan), dd[i]


def sensitivity(base):
    """Re-digitize with a wider occlusion margin (5x5) and report rms / max differences on grid points where both runs
    have flag <= 1 (method sensitivity of the partly-hidden reconstruction)."""
    global DIL
    old = DIL; DIL = (5, 5); out = {}
    try:
        for k, p in PANELS.items():
            _, _, _, cal, _, res = digitize_panel(k)
            for s_ in p['series']:
                tg0, T0, f0 = base[k][6][s_]
                tg1, T1, f1 = to_grid(res[s_], cal, p['dt'])[:3]
                c, i0, i1 = np.intersect1d(np.round(tg0, 3), np.round(tg1, 3), return_indices=True)
                m = (f0[i0] <= 1) & (f1[i1] <= 1)
                dT = T0[i0][m] - T1[i1][m]
                out[(k, s_)] = (np.sqrt(np.mean(dT ** 2)) if m.any() else np.nan, np.abs(dT).max() if m.any() else np.nan, int(m.sum()))
    finally:
        DIL = old
    return out


def write():
    import os
    os.makedirs(OUT, exist_ok=True)
    R = run_all(write=True)
    sens = sensitivity(R)
    summary = {}
    for k, (p, a, xoff, cal, M, res, grids) in R.items():
        ser = p['series']
        t_all = np.round(np.arange(min(g[0][0] for g in grids.values()), max(g[0][-1] for g in grids.values()) + 1e-9, p['dt']), 3)
        df = pd.DataFrame({'t_s': t_all})
        for s_ in ['A', 'B', 'C2']:
            if s_ not in ser: continue
            tg, Tg, fg = grids[s_]
            idx = np.searchsorted(t_all, tg - 1e-6)
            col = np.full(len(t_all), np.nan); fl = np.full(len(t_all), -1)
            col[idx] = Tg; fl[idx] = fg
            df[f'Tw_{s_}_K'] = col; df[f'flag_{s_}'] = pd.array(np.where(fl >= 0, fl, pd.NA), dtype='Int64')
        cols = ['t_s'] + [f'Tw_{s_}_K' for s_ in ['A', 'B', 'C2'] if s_ in ser] + [f'flag_{s_}' for s_ in ['A', 'B', 'C2'] if s_ in ser]
        df = df[cols]
        cx, cy = cal['x'], cal['y']
        plateau = float(np.median(grids['A'][1][grids['A'][0] >= grids['A'][0][-1] - 30]))
        st = {}
        lines = []
        for s_ in ser:
            tg, Tg, fg = grids[s_]
            q = quench_times(tg, Tg, plateau)
            n = len(fg)
            st[s_] = dict(t0=tg[0], t1=tg[-1], T0=Tg[0], T1=Tg[-1], n=n, f=[int((fg == i).sum()) for i in range(4)],
                          gaps2=intervals(tg, fg, [2], 0), gaps3=intervals(tg, fg, [3], 1.5), q=q, sens=sens[(k, s_)])
            lines.append(f"#   Tw_{s_}: t = {tg[0]:.1f}-{tg[-1]:.1f} s, first value {Tg[0]:.1f} K, last {Tg[-1]:.1f} K; flags 0/1/2/3 = "
                         + '/'.join(str(v) for v in st[s_]['f']) + f" of {n} rows")
            g2 = '; '.join(f'{a_:.0f}-{b_:.0f}' for a_, b_ in st[s_]['gaps2'] if b_ - a_ >= 2) or 'none >= 2 s'
            g3 = '; '.join(f'{a_:.0f}-{b_:.0f}' for a_, b_ in st[s_]['gaps3']) or 'none'
            lines.append(f"#      flag-2 (linear) intervals >= 2 s: {g2}")
            lines.append(f"#      flag-3 (under model line) intervals: {g3}")
            lines.append(f"#      steepest quench descent at t = {q[0]:.1f} s ({q[2]:.1f} K/s); T <= plateau+5 K ({plateau + 5:.1f} K) first at t = {q[1]:.1f} s")
        summary[k] = dict(p=p, cal=cal, st=st, plateau=plateau)
        hdr = [f"# SOURCE: {SRC}; Figure 4-4({k}) (PDF page 90, printed page 76): 'Comparison of experimental data and simulation results of wall temperature histories'",
               f"# PANEL TITLE (read from the raster): {p['title']}",
               f"# FLUID: {p['fluid']}",
               f"# CASE: {p['fluid']} case {p['case']} of thesis {p['table']} (avg Pin = {p['Pin']} kPa, avg G = {p['G']} kg/m2s, Re_v = {p['Rev']}); identified by Pin and G of the panel title",
               f"# GEOMETRY: {GEOM[p['fluid']]}",
               f"# STATIONS: {STATIONS[p['fluid']]}",
               "# NOTE: EXPERIMENTAL series only ('exp.' thin lines with open markers). Jin's 1-D model curves ('cal.') are NOT included.",
               "# NOTE: t = time axis of the figure (s, origin as plotted). Panel-average conditions only: no Pin(t), G(t) or Tin(t) histories are published for this case.",
               f"# DIGITIZATION: analysis/digitize_kaist_fig44.py (embedded JPEG xref {p['xref']}, {'left' if p['side'] == 0 else 'right'} half, smask composited); see data/kaist_7m/README_fig4-4.md",
               f"# CALIBRATION: frame = axis limits t {p['x'][0]}-{p['x'][1]} s, T {p['y'][0]}-{p['y'][1]} K; {cx['n_ticks']} x-ticks + {cy['n_ticks']} y-ticks + frame, LSQ linear; max tick residual x {cx['tick_res_max_px']:.2f} px, y {cy['tick_res_max_px']:.2f} px",
               f"# RESOLUTION: {cx['per_px']:.3f} s/px, {cy['per_px']:.3f} K/px; grid dt = {p['dt']} s (linear interpolation of the per-column polyline)",
               f"# FLAGS: {FLAGDOC}",
               f"# UNCERTAINTY (digitization, 1 sigma-ish): flag 0 +-1 px (+-{cy['per_px']:.1f} K), flag 1 +-2 px (+-{2 * cy['per_px']:.1f} K), flag 3 +-3 px (+-{3 * cy['per_px']:.1f} K); flag 2 unbounded inside quench drops (use timing only); quench timing +-2-3 px (+-{2.5 * cx['per_px']:.1f} s)",
               f"# POST-QUENCH PLATEAU (median of Tw_A over its last 30 s): {plateau:.1f} K",
               "# PER-STATION SUMMARY:"] + lines
        fn = OUT + f"fig4-4_{p['fluid']}_case{p['case']}.csv"
        with open(fn, 'w') as fh:
            fh.write('\n'.join(hdr) + '\n'); df.to_csv(fh, index=False, float_format='%.2f')
        print('wrote', fn, len(df))
    # ---- Fig 4-7
    a, fr, d47 = digitize_fig47()
    fig47_qc(a, fr, d47, OUT + 'qc_fig4-7.png')
    d47 = d47.sort_values(['series', 'exp_time_s']).reset_index(drop=True)
    X0, X1, Y0, Y1 = fr
    h47 = [f"# SOURCE: {SRC}; Figure 4-7 (PDF page 93, printed page 79): 'Comparison of experimental data and simulation results of line chill-down time'",
           "# DEFINITION (thesis Sec. 4.3, PDF p.87): line chill-down time = duration from the start until the wall temperature reaches the CHF temperature (thesis Eq. 13 correlation for T_CHF).",
           "#   The figure does not state the station; the panels of Fig. 4-4 suggest the downstream station (B) governs the line chill-down time.",
           "# COLUMNS: series (legend label: LAr_Vacuum, LN2_Vacuum, LN2_Foam, LOX_Foam, LN2_S.Darr = Darr et al. [27] tests of Fig. 4-6); exp_time_s = x (Exp.), cal_time_s = y (Cal., Jin model);",
           "#   x_px, y_px = marker centre in the 974x740 embedded raster (xref 293); score = template-match score; how = auto / manual / reclassification note.",
           f"# CALIBRATION: frame x {X0:.1f}-{X1:.1f} px = 0-800 s, y {Y1:.1f}-{Y0:.1f} px = 0-800 s (frame = axis limits; major ticks every 100 s within 0.5 px); resolution {800 / (X1 - X0):.3f} s/px (x), {800 / (Y1 - Y0):.3f} s/px (y).",
           "# UNCERTAINTY: marker centre +-1-2 px (+-1-2 s) for isolated markers; +-3 px where markers overlap.",
           "# COMPLETENESS: markers overlap heavily for exp 130-420 s. Found per series: " + ', '.join(f'{n} {c}' for n, c in d47.series.value_counts().items())
           + ". Tables 2-3/2-4/2-5 list 14 LN2, 18 LAr and 15 LOX cases; LOX is complete, ~6 LAr squares are presumably hidden beneath other markers;",
           "#   LN2 vacuum/foam split of the triangles is by fill of the visible triangle body (several apexes hidden). The table cases cannot be matched one-to-one to these points.",
           "# USE: cross-check only (not a data set for validation)."]
    with open(OUT + 'fig4-7_chilldown_times.csv', 'w') as fh:
        fh.write('\n'.join(h47) + '\n')
        d47[['series', 'exp_time_s', 'cal_time_s', 'x_px', 'y_px', 'score', 'how']].to_csv(fh, index=False, float_format='%.2f')
    print('wrote fig4-7', len(d47))
    make_readme(summary, d47)
    return summary, d47


# ================================================================== README
README_HEAD = """# KAIST 7 m line, thesis Fig. 4-4 (average-condition cases) and Fig. 4-7: digitization notes

Source: Lingxue Jin, *Experimental and numerical investigation on heat transfer characteristics of cryogenic line
chill-down process*, PhD thesis, KAIST, 2019 (`lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf`).
This file covers only the `fig4-4_*` and `fig4-7_*` files in this folder. The vector figures 2-8 to 2-11 are
extracted separately and are not described here.
Regenerate everything here with `.venv/bin/python analysis/digitize_kaist_fig44.py write`. A run takes about 15 s and
needs no manual steps. The coarse guide polylines, the two exclusion windows and the Fig. 4-7 manual edits are
stored in the script. This README is also written by the script.

## Files

| file | content |
|---|---|
| `fig4-4_LN2_case13.csv` | panel (a), Tw_A and Tw_B (exp.) |
| `fig4-4_LN2_case4.csv` | panel (b), Tw_A and Tw_B (exp.) |
| `fig4-4_LAr_case4.csv` | panel (c), Tw_A and Tw_B (exp.) |
| `fig4-4_LAr_case10.csv` | panel (d), Tw_A and Tw_B (exp.) |
| `fig4-4_LOX_case12.csv` | panel (e), Tw_A, Tw_B and Tw_C2 (exp.) |
| `fig4-4_LOX_case5.csv` | panel (f), Tw_A, Tw_B and Tw_C2 (exp.) |
| `qc_fig4-4_<a..f>.png` | left: the raster with the digitized tracks drawn over it (orange dots = flag 1, yellow = flag 3); right: the gridded result (x = flag 2, + = flag 3) |
| `fig4-7_chilldown_times.csv`, `qc_fig4-7.png` | Fig. 4-7 exp./cal. chill-down times, for cross-checking only |

The CSV columns are `t_s` and `Tw_<station>_K`, with `flag_<station>` columns after them. Each station is empty
outside the time span it covers. The header of each file gives the source, case, table values, geometry, stations,
calibration, resolution, the low-confidence intervals and a quench-time summary.

## Panel to case mapping

The panel titles were read from the rendered rasters. Each panel was matched to the row of Table 2-3 (LN2), 2-4 (LAr)
or 2-5 (LOX) with the same average P_in **and** the same G. All six matches are exact and unique; no other row of
these tables has the same (P_in, G) pair. The Reynolds number in each title is a liquid Re (Re_l), not the vapour
Re_v listed in the tables, so Re was not used for matching. Table 2-5 has two rows with G = 24.5 (cases 12 and 13);
P_in = 557 kPa selects case 12 (case 13 has 522 kPa).
"""

README_METHOD = """## Method

1. **Source images.** Page 90 holds 8 image objects: three DCT/JPEG RGB rasters (xref 273, 275, 277), each with
   a JPX soft mask (272, 274, 276), plus the KAIST watermark PNG and its mask. Each JPEG holds two panels side by
   side: 273 = (a)|(b), 1079x434 px; 275 = (c)|(d), 1103x433 px; 277 = (e)|(f), 1128x429 px. They were extracted
   losslessly with PyMuPDF `extract_image`. Where the soft mask is transparent the RGB stream is black, so the RGB
   was composited onto white as rgb*alpha + 255*(1-alpha). The rasters are **low resolution**: each panel is about
   540x430 px with a plot area of about 410x300 px. They are also JPEG-compressed with 2x2 chroma subsampling, which
   blurs colour at the edges of the thin marker outlines.
2. **Calibration.** The frame lines were located as darkness-weighted centroids of the black axis lines. The inward
   ticks (major and minor) on the bottom and left axes were detected and matched to their nominal values. A linear
   least-squares fit maps pixel to value; the frame lines are assumed to be the axis limits (Origin default).
   Residuals are given in the table below.
3. **Model lines (cal.) used only as occlusion masks.** A "core" pixel is one that is fully opaque and saturated
   (blue/red: off-channels < 70 and saturation >= 170; LOX dark-red Tw,C (cal.): R < 175, G,B < 55). A pixel belongs
   to a model line if at least 45 % of its 5x5 neighbourhood are core pixels. These line masks are dilated by +-1 px
   vertically and +-2 px horizontally to form the occlusion mask. The legend block was also masked. Model-line values
   are **not** written out anywhere.
4. **Exp. pixels.** These are visibly non-white, non-neutral pixels outside the occlusion mask. Each is assigned to
   the blue or red family by the sign of the locally smoothed B-R. The masks are then closed (3x3) and holes are
   filled, so hollow markers become solid bands. In the LOX panels the red family holds both Tw,B (red circles) and
   Tw,C2 (dark-red diamonds). JPEG chroma does not separate these two reliably (tested: the estimated stroke colour
   overlaps), so they were separated by geometry (see step 5).
5. **Guided continuity tracking.** Each column is split into clusters of exp pixels. For each series a coarse
   guide polyline, read by eye from gridded and calibrated zooms (`GUIDES` in the script), decides which clusters can
   belong to that series. The gate is +-22 px for a family holding a single series and +-7 px for the LOX red
   family, widened by the local guide slope. Among the accepted clusters, the one nearest the previous tracked row is
   taken. The guide is only used to assign clusters to series: every value written out comes from the pixels.
   - Value = centre of the cluster (flag 0).
   - If the cluster touches the occlusion mask and is narrower than the local band width, value = visible edge +-
     half the local band width (flag 1).
   - If the B and C2 guides are less than 8 px apart, the two series share a cluster (flag 1).
   - A column whose cluster is taller than the band width + 14 px is part of a steep quench drop. It contributes
     two points, the entry and the exit (flag 1).
   - Isolated points that disagree with the left median, the right median and the straight line between those two
     medians by more than 5 px are discarded. These are picks of model-line fringe or of the other series.
6. **Gaps.** A gap is more than 2 columns without exp pixels.
   - **Flag 3:** if the model line of the same station can be followed through the whole gap, and both gap ends lie
     within 8 px of it, the gap is filled with the model-line centreline plus the exp-model offset, blended linearly
     between the two gap ends. The same is done backwards from the first visible point to the start of the guide
     (series start under the model line near t = 0). This is justified because the exp markers are 8-10 px tall.
     They can only disappear completely if their centre lies within about +-2 px of the 4-5 px model stroke plus the
     +-1-2 px occlusion margin.
   - **Flag 2:** all other gaps are filled by linear interpolation.
7. **Manual exclusion (two windows).** Panel (e), Tw_B, 15-54 s, and panel (f), Tw_B, 12-44 s: the Tw,B exp band
   runs beneath, or merges with, the Tw,C (cal.) line and the Tw,C2 band, and the tracker alternated between them.
   The points in these windows were dropped, and the windows are bridged linearly (flag 2).
8. **Output.** The per-column polyline (time-sorted) was linearly interpolated onto a uniform grid: dt = 1 s, or
   0.5 s for (b). That is about one image column. The flag of a grid point is the larger of the flags of the two
   bracketing polyline points, or 2 inside an unfilled gap.
"""

README_OVERLAP = """
"Sensitivity" compares this run with a re-digitization that uses a wider occlusion margin (5x5 instead of 3x5),
on grid points where both runs have flag <= 1. It measures how much the partly-hidden-band reconstruction depends on
the masking choice. The maximum values come from columns in the quench drops, where the pick shifts by one marker.

**Where the exp curve overlaps the model line.** Flag 1 means the exp band touches a model line. It applies to most
of the film-boiling part of panel (a) and much of panels (c) to (f), so flag 1 is the normal state rather than a
warning. The intervals where the exp curve is completely hidden under the model line of the same station are the
flag-3 intervals in the table above.

**Other low-confidence intervals.**
- The flag-2 intervals listed in the table. The most important are the bottoms of quench drops that are hidden
  where the exp and model drops coincide: (a) Tw_B about 302-312 s and (f) Tw_C2 about 206-213 s. In these intervals
  the temperature value is unreliable (up to about 15-20 K off in the middle of a drop) but the timing is good to
  about +-3 s. (e) Tw_B 15-54 s and (f) Tw_B 12-44 s are the manual exclusion windows (straight lines; within about
  +-2 K of a visual reading).
- The post-quench plateaus of the LOX panels after about 230 s in (f) and about 340 s in (e). There A, C2 and B
  all lie within 110-121 K, cross each other and the model lines, and the series assignment is uncertain to about
  +-3 K.
- The first 5-20 s of every series, where all curves start at the same point under the model lines. Check
  "first value" in the table before using it as the initial wall temperature.
- (b) Tw_B for t < 12 s (flag 3) is about 2-3 K higher than a visual reading (about 292-293 K).
"""

README_ERR = """## Error estimate

- Calibration: tick residuals < 1 px, which is below 0.7 K and below 1 s.
- Flag 0: +-1 px (about +-0.7-0.8 K; +-0.5-1.2 s in time). This is the band centre of a 8-10 px marker band. JPEG
  chroma bleeding moves the band edges by up to 1 px.
- Flag 1: +-2 px (about +-1.5 K).
- Flag 3: +-3 px (about +-2 K).
- Flag 2: on smooth stretches about +-1-2 K, judged by comparing with the model-line and visual readings. Inside
  hidden quench drops the value is not bounded; only use the timing there.
- Quench (rewetting) timing: +-2-3 px, which is about +-1.5 s in (b) and +-2-4 s in the other panels.
- Systematic: per-column picks inside steep drops are biased by the marker size (+-4 px), because a marker lying on
  a vertical segment appears in several columns. Treat the shape of each drop at the 5 K / 3 s level.
- Tw,C2 vs Tw,B (LOX) cannot be told apart by colour in these JPEGs. Their assignment rests on the guides and on
  Tw,B being the warmer curve until the plateau.
"""

README_TAIL = """
In five of the six panels a Fig. 4-7 point of the matching series lies within 0-6 s of the Tw_B steepest-descent
time: (a) 292 vs 295 s, (b) 191 vs 189 s, (c) 308 vs 314 s, (e) 399 vs 401 s, (f) 256 vs 256 s. This fits the
reading that the "line chill-down time" in Fig. 4-7 is the time at Location B. For (d) (LAr case 10, 251 s) the
nearest LAr points are 14 s and 23 s away. That is consistent with the ~6 LAr markers hidden in the dense band, but
it is not a confirmation.
Panel (f) Tw_A: the digitized steepest descent (106 s) is about 3 s earlier than a visual reading of the exp drop
(109-110 s). At that point the exp drop runs alongside the model drop and is partly masked. The thesis defines it as the wall
reaching T_CHF (Eq. 13, a few kelvin above T_sat), so it falls between t_steep and t_end. Re-deriving T_CHF needs
fluid properties and was not done here. Fig. 4-7 does not label cases, so this is a plausibility check, not a
one-to-one match.

## Fig. 4-7 extraction

- Fig. 4-7 is a raster (xref 293, 974x740 px JPEG plus soft mask), composited onto white the same way. The frame
  (x 189.5-912.5 px, y 85.5-617.5 px) is taken as the axis limits 0-800 s on both axes, giving 1.107 s/px (x) and
  1.504 s/px (y). The major ticks fall on 100 s multiples within 0.5 px.
- Markers were found by greedy template matching on per-class colour masks, with the templates cut from the legend
  symbols. The black mask was opened 5x5 first to remove the y = x and +-10 % lines. Red triangles were found from
  the lower band that both triangle symbols share. They were then classed as filled (LN2_Vacuum) or open (LN2_Foam)
  by the red and white fractions in the apex region.
- After visual QC with 5x zooms: 5 markers were added by hand (one LOX circle, one LAr square, two open triangles,
  and the lowest Darr point); 7 triangles whose apex is hidden were reclassified from the fill of the visible body;
  one duplicate pick was deleted. All of these are listed in the `how` column.
- Counts:
  - LOX: 15, which is all 15 cases of Table 2-5.
  - LAr: 12 of the 18 cases in Table 2-4. The other 6 are probably hidden under other markers in the dense band at
    exp 200-350 s.
  - LN2: 10 vacuum + 7 foam. Table 2-3 lists 14 LN2 cases; the foam-line LN2 tests are not tabulated. The vacuum/foam
    split is uncertain for overlapping triangles.
  - Darr: 3, which matches the three tests of Fig. 4-6.
- Position uncertainty: +-1-2 s for isolated markers, +-3 s in the dense band.

## Caveats

- These are **average-condition** cases. The thesis gives only the average P_in, G and Re (Tables 2-3 to 2-5). It
  does not give the inlet temperature, the outlet pressure, or the G(t) and P(t) histories for these cases.
  Pre-registration §2 already defines how the boundary conditions are reconstructed for them.
- t = 0 is the plotted origin. The exp curves begin at t of about 1-5 s.
- Tw,C2 is the side thermocouple at 5 m. The thesis uses it as representative of Location C.
- The JPEG rasters limit the resolution to about 0.7-0.8 K/px and 0.5-1.2 s/px. If the same cases appear as vector
  graphics anywhere, for example in Jin et al. 2019 (IOP MSE 502 012065), that version should be preferred.
"""


def make_readme(summary, d47):
    L = [README_HEAD]
    L.append('| panel | title (as printed) | fluid | case | table row: avg P_in [kPa], avg G [kg/m2s], Re_v | file |')
    L.append('|---|---|---|---|---|---|')
    for k, v in summary.items():
        p = v['p']
        L.append(f"| ({k}) | {p['title']} | {p['fluid']} | {p['case']} | {p['table']}: {p['Pin']}, {p['G']}, {p['Rev']} | `fig4-4_{p['fluid']}_case{p['case']}.csv` |")
    L.append('\nThe legends were checked in each panel: blue open triangles = Tw,A (exp.), red open circles = Tw,B (exp.), '
             'and (LOX only) dark-red open diamonds = Tw,C2 (exp.). The thick solid lines are (cal.). In panel (b) the '
             'legend draws the two (cal.) entries with markers, but the plot shows them as thick lines like the other '
             'panels. This is a legend error in the thesis, and the plotted curves were not affected.\n')
    L.append(README_METHOD)
    L.append('## Calibration residuals and resolution\n')
    L.append('| panel | frame px (x0, x1, y_top, y_bottom) | ticks used x, y (found/expected) | max tick residual x, y [px] | s/px | K/px |')
    L.append('|---|---|---|---|---|---|')
    for k, v in summary.items():
        c = v['cal']; fr = c['frame']
        L.append(f"| ({k}) | {fr[0]:.1f}, {fr[1]:.1f}, {fr[2]:.1f}, {fr[3]:.1f} | {c['x']['n_ticks']}/{c['x']['n_expected']}, {c['y']['n_ticks']}/{c['y']['n_expected']} | "
                 f"{c['x']['tick_res_max_px']:.2f}, {c['y']['tick_res_max_px']:.2f} | {c['x']['per_px']:.3f} | {c['y']['per_px']:.3f} |")
    L.append('\nSome ticks were not detected because curves or markers hide them, or because they sit under the legend; '
             'the fit used the detected ticks plus the two frame lines. All tick residuals are below 1 px.\n')
    L.append('## Coverage, confidence and overlap with the model lines\n')
    L.append('Flags: 0 = band fully visible; 1 = partly hidden (by a model line, the legend or the other series, or inside a steep drop); '
             '2 = linear interpolation; 3 = beneath the model line of the same station (model centreline + offset).\n')
    L.append('| panel | station | t span [s] | first / last T [K] | rows flag 0/1/2/3 | flag-2 intervals >= 2 s | flag-3 intervals [s] | sensitivity rms / max [K] (n) |')
    L.append('|---|---|---|---|---|---|---|---|')
    for k, v in summary.items():
        for s_, d in v['st'].items():
            g2 = '; '.join(f'{a_:.0f}-{b_:.0f}' for a_, b_ in d['gaps2'] if b_ - a_ >= 2) or '-'
            g3 = '; '.join(f'{a_:.0f}-{b_:.0f}' for a_, b_ in d['gaps3']) or '-'
            se = d['sens']
            L.append(f"| ({k}) | {s_} | {d['t0']:.1f}-{d['t1']:.1f} | {d['T0']:.1f} / {d['T1']:.1f} | {'/'.join(map(str, d['f']))} | {g2} | {g3} | {se[0]:.2f} / {se[1]:.1f} ({se[2]}) |")
    L.append(README_OVERLAP)
    L.append(README_ERR)
    L.append('## Quench timing and cross-check with Fig. 4-7\n')
    L.append('t_steep is the time of steepest descent, from 3-point smoothed dT/dt on the grid. t_end is the first time '
             'T <= plateau + 5 K, where plateau is the median of Tw_A over its last 30 s. The Fig. 4-7 entries are the two '
             'exp. chill-down times of the same fluid/line series nearest to Tw_B t_steep.\n')
    L.append('| panel | case | plateau [K] | Tw_A t_steep / t_end [s] | Tw_C2 t_steep / t_end [s] | Tw_B t_steep / t_end [s] | nearest Fig. 4-7 points, exp / cal [s] |')
    L.append('|---|---|---|---|---|---|---|')
    sermap = {'LN2': 'LN2_Vacuum', 'LAr': 'LAr_Vacuum', 'LOX': 'LOX_Foam'}
    for k, v in summary.items():
        p = v['p']; st = v['st']
        f = lambda s_: (f"{st[s_]['q'][0]:.0f} / {st[s_]['q'][1]:.0f}" if s_ in st else '-')
        tb = st['B']['q'][0]
        g = d47[d47.series == sermap[p['fluid']]].copy(); g['d'] = (g.exp_time_s - tb).abs(); g = g.nsmallest(2, 'd')
        near = '; '.join(f"{r.exp_time_s:.0f} / {r.cal_time_s:.0f}" for r in g.itertuples())
        L.append(f"| ({k}) | {p['fluid']} {p['case']} | {v['plateau']:.1f} | {f('A')} | {f('C2')} | {f('B')} | {sermap[p['fluid']]}: {near} |")
    L.append(README_TAIL)
    with open(OUT + 'README_fig4-4.md', 'w') as fh:
        fh.write('\n'.join(L))
    print('wrote README_fig4-4.md')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        for k in PANELS:
            p, a, xoff, cal, M, res = digitize_panel(k)
            print(k, 'frame', ['%.1f' % v for v in cal['frame']],
                  {ax: (cal[ax]['n_ticks'], cal[ax]['n_expected'], round(cal[ax]['tick_res_max_px'], 2), round(cal[ax]['per_px'], 3)) for ax in 'xy'},
                  {s_: len(v) for s_, v in res.items()}, {s_: g for s_, g in M['gaps'].items()})
