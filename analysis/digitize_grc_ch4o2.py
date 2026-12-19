"""Exact vector extraction of the NASA GRC/ICPTA LCH4 and LOX horizontal line-chilldown wall-temperature histories,
data set GRC-CH4O2 (notes/preregistration_expansion.md, section 2).

Source: Hartwig, Meyerhofer, Stiegemeier, Morehead, "Liquid methane and liquid oxygen horizontal chilldown experiments
of a 2.54 and 11.43 cm transfer line", Applied Thermal Engineering (2022) 118042, doi:10.1016/j.applthermaleng.2022.118042,
accepted manuscript (Elsevier user licence), lit/raw/found/hartwig2022_ch4lox_ate_am.pdf.

Figures 6-9 (PDF pages 14-16) are VECTOR graphics (KaleidaGraph output, coordinates quantized at 0.12 pt = 1/600 in).
Every plotted data marker is a separate PDF drawing object, so the data are recovered exactly (no raster tracing):
  * markers: blue open rings (25-29-point polylines), red '+' (one horizontal + one vertical stroke, plus 0.12-pt caps),
    red 'x' (two diagonal strokes), green/blue filled triangles, blue open circles (4 Bezier arcs). Marker centre = the
    bbox centre of the glyph ('+': x of the vertical stroke, y of the horizontal stroke).
  * lines: the black saturation lines are chains of small filled polygons (a 0.84-pt square pen swept along the curve)
    or dashes -> bbox centres of the pieces lie on the curve; the green 'Inside saturation' line of Fig 8 is a stroked
    polyline plus open-square markers -> square centres plus line-segment midpoints (square-edge caps removed).
  * series identity is from glyph shape+colour+size, checked automatically against the legend (glyph found inside the
    legend box on the same row as each legend label).
  * axis calibration: linear least-squares fit of the major tick marks (4.08-pt black strokes on the left and bottom
    frame edges) to the numeric tick labels (real PDF text), per panel; residuals reported.
Original units: s and K on all axes (Fig 9 legends in psia). No unit conversion of the plotted data was necessary.

Usage (from chilldown-lowg/):  .venv/bin/python analysis/digitize_grc_ch4o2.py write
"""
import sys, warnings, re
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
try:
    import pymupdf as fitz
except ImportError:  # older PyMuPDF
    import fitz

PDF = 'lit/raw/found/hartwig2022_ch4lox_ate_am.pdf'
OUT = 'data/grc_ch4o2_horizontal/'
BLUE, RED, GREEN, BLACK = (0.0, 0.0, 0.83), (1.0, 0.03, 0.02), (0.03, 0.38, 0.1), (0.0, 0.0, 0.0)
Q = 0.12  # PDF coordinate quantum, pt


# ----------------------------------------------------------------------------------------------- page primitives
def rc(c):
    return tuple(round(v, 2) for v in c) if c else None


def load_page(pno):
    p = fitz.open(PDF)[pno - 1]
    prims = []
    for g in p.get_drawings():
        r = g['rect']
        prims.append(dict(seq=g['seqno'], type=g['type'], col=rc(g.get('color')), fill=rc(g.get('fill')),
                          items=g['items'], kinds=''.join(sorted(set(it[0] for it in g['items']))),
                          x0=r.x0, y0=r.y0, x1=r.x1, y1=r.y1, w=r.width, h=r.height,
                          cx=(r.x0 + r.x1) / 2, cy=(r.y0 + r.y1) / 2))
    spans = []
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                spans.append(dict(text=s['text'].strip(), bbox=s['bbox'], color=s['color']))
    return p, prims, spans


def single_segments(prims, col):
    """Stroked drawings consisting of exactly one straight segment, as (seq, ax, ay, bx, by)."""
    out = []
    for q in prims:
        if q['type'] == 's' and q['col'] == col and len(q['items']) == 1 and q['items'][0][0] == 'l':
            a, b = q['items'][0][1], q['items'][0][2]
            out.append((q['seq'], a.x, a.y, b.x, b.y))
    return out


def frames(prims):
    """Plot frames = pairs of long black horizontal strokes with identical x-extent, 100-140 pt apart."""
    L = []
    for (s, ax, ay, bx, by) in single_segments(prims, BLACK):
        if abs(ay - by) < 0.01 and abs(ax - bx) > 150:
            L.append((round(min(ax, bx), 2), round(max(ax, bx), 2), round(ay, 2)))
    L = sorted(set(L))
    F = []
    for i, (x0, x1, y) in enumerate(L):
        for (u0, u1, v) in L[i + 1:]:
            if abs(u0 - x0) < 0.01 and abs(u1 - x1) < 0.01 and 100 < abs(v - y) < 140:
                F.append((x0, min(y, v), x1, max(y, v)))
    F = sorted(set(F), key=lambda f: (round(f[1] / 100), f[0]))  # rows, then left->right
    assert len(F) == 4, F
    return F  # [top-left (a), top-right (b), bottom-left (c), bottom-right (d)]


def num(t):
    return float(t) if re.fullmatch(r'-?\d+(\.\d+)?', t) else None


def calibrate(prims, spans, F):
    """Linear fits value = a + b*coord from major ticks (4.08 pt) matched to tick-label text."""
    X0, Y0, X1, Y1 = F
    segs = single_segments(prims, BLACK)
    yt = sorted({round(ay, 2) for (s, ax, ay, bx, by) in segs
                 if abs(ay - by) < 0.01 and abs(min(ax, bx) - X0) < 0.2 and 3.8 < abs(bx - ax) < 4.3 and Y0 - 0.3 <= ay <= Y1 + 0.3})
    xt = sorted({round(ax, 2) for (s, ax, ay, bx, by) in segs
                 if abs(ax - bx) < 0.01 and abs(max(ay, by) - Y1) < 0.2 and 3.8 < abs(by - ay) < 4.3 and X0 - 0.3 <= ax <= X1 + 0.3})
    ylab = [(num(s['text']), (s['bbox'][1] + s['bbox'][3]) / 2) for s in spans
            if num(s['text']) is not None and X0 - 25 < s['bbox'][2] < X0 and Y0 - 6 < (s['bbox'][1] + s['bbox'][3]) / 2 < Y1 + 6]
    xlab = [(num(s['text']), (s['bbox'][0] + s['bbox'][2]) / 2) for s in spans
            if num(s['text']) is not None and Y1 < s['bbox'][1] < Y1 + 10 and X0 - 8 < (s['bbox'][0] + s['bbox'][2]) / 2 < X1 + 8]

    def fit(ticks, labs):
        pairs = []
        for v, c in labs:
            k = int(np.argmin([abs(t - c) for t in ticks]))
            if abs(ticks[k] - c) < 3.0:
                pairs.append((ticks[k], v))
        pairs = np.array(sorted(set(pairs)))
        b, a = np.polyfit(pairs[:, 0], pairs[:, 1], 1)
        res = pairs[:, 1] - (a + b * pairs[:, 0])
        return a, b, np.abs(res).max(), len(pairs)
    return dict(t=fit(xt, xlab), T=fit(yt, ylab))


def legend_box(prims, F):
    X0, Y0, X1, Y1 = F
    for q in prims:
        if q['type'] == 'f' and q['fill'] == (1.0, 1.0, 1.0) and q['w'] > 20 and X0 < q['cx'] < X1 and Y0 < q['cy'] < Y1:
            return (q['x0'] - 1.5, q['y0'] - 1.5, q['x1'] + 1.5, q['y1'] + 1.5)
    return None


# ----------------------------------------------------------------------------------------------- marker extractors
def ex_ring(prims, col, wr):
    return [(q['seq'], q['cx'], q['cy']) for q in prims if q['type'] == 's' and q['col'] == col and q['kinds'] == 'l'
            and len(q['items']) >= 20 and wr[0] <= q['w'] <= wr[1] and wr[0] <= q['h'] <= wr[1]]


def ex_tri(prims, col, wr):
    return [(q['seq'], q['cx'], q['cy']) for q in prims if q['type'] == 'fs' and q['fill'] == col and q['kinds'] == 'l'
            and len(q['items']) == 3 and wr[0] <= q['w'] <= wr[1]]


def ex_circ(prims, col, wr):
    return [(q['seq'], q['cx'], q['cy']) for q in prims if q['type'] == 's' and q['col'] == col and q['kinds'] == 'c'
            and len(q['items']) == 4 and wr[0] <= q['w'] <= wr[1]]


def ex_plus(prims, col, lr, stats):
    S = sorted(single_segments(prims, col))
    H = [s for s in S if abs(s[2] - s[4]) < 1e-6 and lr[0] <= abs(s[3] - s[1]) <= lr[1]]
    V = {s[0]: s for s in S if abs(s[1] - s[3]) < 1e-6 and lr[0] <= abs(s[4] - s[2]) <= lr[1]}
    out, unpaired = [], 0
    for (sq, ax, ay, bx, by) in H:
        v = next((V[k] for k in range(sq + 1, sq + 5) if k in V), None)
        if v is not None and min(ax, bx) - 0.2 <= v[1] <= max(ax, bx) + 0.2 and min(v[2], v[4]) - 0.2 <= ay <= max(v[2], v[4]) + 0.2:
            out.append((sq, v[1], ay))
        else:
            unpaired += 1
            out.append((sq, (ax + bx) / 2, ay))
    stats['plus_unpaired'] = stats.get('plus_unpaired', 0) + unpaired
    return out


def ex_cross(prims, col, lr):
    # each 'x' = one '\' and one '/' stroke through the centre; take the '\' strokes (dx*dy>0) midpoints
    return [(s, (ax + bx) / 2, (ay + by) / 2) for (s, ax, ay, bx, by) in single_segments(prims, col)
            if lr[0] <= abs(bx - ax) <= lr[1] and lr[0] <= abs(by - ay) <= lr[1] and (bx - ax) * (by - ay) > 0]


def ex_fill_line(prims, col, maxw=6.0, maxh=3.0):
    return [(q['seq'], q['cx'], q['cy']) for q in prims if q['type'] == 'f' and q['fill'] == col
            and q['w'] < maxw and q['h'] < maxh]


def ex_stroke_line_with_squares(prims, col):
    S = sorted(single_segments(prims, col))
    edge = lambda s: (abs(s[2] - s[4]) < 1e-6 and 2.2 <= abs(s[3] - s[1]) <= 2.7) or (abs(s[1] - s[3]) < 1e-6 and 2.2 <= abs(s[4] - s[2]) <= 2.7)
    E = [s for s in S if edge(s)]
    eseq = {s[0] for s in E}
    # squares: group square edges consecutive in drawing order (caps interleaved)
    groups, cur = [], []
    for s in E:
        if cur and (s[0] - cur[-1][0] > 3 or len(cur) == 4):
            groups.append(cur); cur = []
        cur.append(s)
    if cur: groups.append(cur)
    sq = [(g[0][0], np.mean([(s[1] + s[3]) / 2 for s in g]), np.mean([(s[2] + s[4]) / 2 for s in g])) for g in groups if len(g) == 4]
    # polyline: remaining segments, excluding the 0.12-pt caps that belong to square edges
    line = [(s[0], (s[1] + s[3]) / 2, (s[2] + s[4]) / 2) for s in S
            if s[0] not in eseq and not ((s[0] - 1 in eseq or s[0] + 1 in eseq) and abs(s[3] - s[1]) + abs(s[4] - s[2]) <= 0.13)]
    return sorted(sq + line)


# ----------------------------------------------------------------------------------------------- figure/case definitions
# Table 6 of the manuscript (all 10 tests; LOX tests have an inside (In) and outside (Out) row)
TABLE6 = [  # test, date, fluid, line, Pin_kPa, Tin_K, G, Re
    (1, '2017-01-31', 'LOX', 'In', 220.6, 115, 2900, 6.40e5), (1, '2017-01-31', 'LOX', 'Out', 137.9, 92, 277, 1.80e5),
    (2, '2017-02-02', 'LOX', 'In', 255.1, 117, 5800, 1.32e6), (2, '2017-02-02', 'LOX', 'Out', 172.4, 93, 550, 3.70e5),
    (3, '2017-02-14', 'LOX', 'In', 344.7, 109, 1400, 3.50e5), (3, '2017-02-14', 'LOX', 'Out', 206.8, 92, 170, 1.10e5),
    (4, '2017-02-28', 'LOX', 'In', 241.3, 115, 2900, 6.50e5), (4, '2017-02-28', 'LOX', 'Out', 172.4, 92, 340, 2.10e5),
    (5, '2017-03-02', 'LOX', 'In', 310.3, 111, 1790, 4.30e5), (5, '2017-03-02', 'LOX', 'Out', 262.0, 94, 210, 1.40e5),
    (6, '2017-02-03', 'LCH4', 'In', 186.2, 122, 1360, 3.90e5), (7, '2017-02-14', 'LCH4', 'In', 234.4, 122, 1350, 3.50e5),
    (8, '2017-02-28', 'LCH4', 'In', 199.9, 125, 1900, 5.10e5), (9, '2017-03-02', 'LCH4', 'In', 275.8, 124, 1600, 4.10e5),
    (10, '2017-03-10', 'LCH4', 'In', 448.2, 131, 150, 3.90e4)]

# line geometry (section 2.1 text + Figs 3-5; see README for the resolution of inconsistencies)
LINES = {
    'LCH4_in': dict(name='inside LCH4 line (3rd leg, inside ISPF vacuum chamber)', OD=0.0254, wall=0.00165, ID=0.0221, L=4.11,
                    z=[2.13, 2.79, 3.45, 4.11], tc='MK1-12 (st1 MK1/2/3 ... st4 MK10/11/12 = top/side/bottom)',
                    pt='PT-MT1 (+redundant PT-MT2) and stream TC-MW1 at z=0; flow meter FM-ML1 upstream of isolation valve',
                    env='uninsulated, inside ISPF vacuum chamber at partial vacuum < 3.5 kPa (air); radiation to chamber (Table 4 emissivities: line 0.5) + gas conduction'),
    'LOX_in': dict(name='inside LOX line (3rd leg, inside ISPF vacuum chamber)', OD=0.0254, wall=0.00165, ID=0.0221, L=5.92,
                   z=[3.71, 4.45, 5.18, 5.92], tc='OK1-12 (st1 OK1/2/3 ... st4 OK10/11/12 = top/side/bottom)',
                   pt='PT-OT1 and stream TC-OW1 at z=0; flow meter FM-OL1 upstream of isolation valve',
                   env='uninsulated, inside ISPF vacuum chamber at partial vacuum < 3.5 kPa (air); radiation to chamber (Table 4 emissivities: line 0.5) + gas conduction'),
    'LOX_out': dict(name='outdoor LOX line (1st leg, roadable dewar to facility)', OD=0.1143, wall=0.00602, ID=0.1023, L=5.08,
                    z=[1.63, 2.79, 3.96, 5.08], tc='OK13-24 (st1 OK13/14/15 ... st4 OK22/23/24 = top/side/bottom)',
                    pt='PT120 and stream TIE123 at z=0; NO flow meter on this line',
                    env='OUTDOORS, INSULATED: one 5.08 cm layer of Foamglas (k=0.0245 W/m K) with aluminium jacket (emissivity 0.1); authors assume convection to 300 K air (Churchill-Chu), solar 350 W/m2'),
}
FLUIDNAME = {'LOX': 'Oxygen', 'LCH4': 'Methane'}


def D_used(test, fluid, line):
    """Flow diameter the authors evidently used to convert the (inside-line) flow-meter mass flow into Table 6 G and Re.
    Inferred, not stated: (i) Re = G*D/mu_l,sat(P_inlet) returns D = 3.46-3.50 cm for all five LOX-In rows, 11.4-11.7 cm
    for LOX-Out tests 1-2 and 10.1-10.5 cm for LOX-Out tests 3-5; (ii) with these areas the in-series outdoor and inside
    LOX legs carry the same mdot to 0-4 % in every test (with the stated 2.21 cm ID the ratio would be 2.0-2.6).
    The section-3 text's '3.5 cm and 10.2 cm transfer line' is the same pair. LCH4 rows: no consistent D (2.0-2.8 cm),
    so the stated ID 2.21 cm is used."""
    if fluid == 'LOX' and line == 'In': return 0.035
    if fluid == 'LOX' and line == 'Out': return 0.1143 if test in (1, 2) else 0.102
    return 0.0221


def D_implied(G, Re, P_kPa, fluid):
    from CoolProp.CoolProp import PropsSI
    return Re * PropsSI('V', 'P', P_kPa * 1e3, 'Q', 0, FLUIDNAME[fluid]) / G

STD = lambda: dict(top=('ring', BLUE, (0.5, 1.2)), side=('plus', RED, (0.6, 0.95)), bottom=('tri', GREEN, (0.5, 1.2)),
                   Tsat=('fill', BLACK))
INSIDE8 = dict(top=('tri', BLUE, (2.2, 2.8)), side=('cross', RED, (2.2, 2.7)), bottom=('circ', BLUE, (2.2, 2.8)),
               Tsat=('stroke_sq', GREEN))
CASES = [  # (file stem, fig, page, panel index, test, fluid, line, station, series spec, grid dt, note)
    ('20170310_LCH4_in_st2', '6a', 14, 0, 10, 'LCH4', 'In', 2, STD(), 0.25, ''),
    ('20170310_LCH4_in_st4', '6c', 14, 2, 10, 'LCH4', 'In', 4, STD(), 0.25, ''),
    ('20170302_LOX_out_st1', '7a', 15, 0, 5, 'LOX', 'Out', 1, STD(), 1.0, ''),
    ('20170302_LOX_out_st2', '7b', 15, 1, 5, 'LOX', 'Out', 2, STD(), 1.0, ''),
    ('20170302_LOX_out_st3', '7c', 15, 2, 5, 'LOX', 'Out', 3, STD(), 1.0, ''),
    ('20170302_LOX_out_st4', '7d', 15, 3, 5, 'LOX', 'Out', 4, STD(), 1.0, ''),
    ('20170202_LOX_out_st2', '8a', 16, 0, 2, 'LOX', 'Out', 2, STD(), 1.0, 'Fig 8 "Outside" series; Tsat = "Outside saturation" (black dashed)'),
    ('20170202_LOX_in_st2', '8a', 16, 0, 2, 'LOX', 'In', 2, INSIDE8, 1.0, 'Fig 8 "Inside" series, plotted on the OUTDOOR clock; Tsat = "Inside saturation" (green line+squares)'),
    ('20170214_LOX_out_st1', '8b', 16, 1, 3, 'LOX', 'Out', 1, STD(), 1.0, 'Fig 8 "Outside" series; Tsat = "Outside saturation" (black dashed)'),
    ('20170214_LOX_in_st1', '8b', 16, 1, 3, 'LOX', 'In', 1, INSIDE8, 1.0, 'Fig 8 "Inside" series, plotted on the OUTDOOR clock; Tsat = "Inside saturation" (green line+squares)'),
    ('20170131_LOX_in_st1_avg', '9a', 16, 2, 1, 'LOX', 'In', 1, dict(avg=('circ', BLUE, (2.9, 3.6))), 0.25, 'legend "32 psia"'),
    ('20170228_LOX_in_st1_avg', '9a', 16, 2, 4, 'LOX', 'In', 1, dict(avg=('plus', RED, (3.0, 3.5))), 0.25, 'legend "35 psia"'),
    ('20170214_LOX_in_st1_avg', '9a', 16, 2, 3, 'LOX', 'In', 1, dict(avg=('tri', GREEN, (2.9, 3.6))), 0.25, 'legend "50 psia"'),
    ('20170203_LCH4_in_st2_avg', '9b', 16, 3, 6, 'LCH4', 'In', 2, dict(avg=('circ', BLUE, (2.9, 3.6))), 0.25, 'legend "27 psia"; caption says LOX but dates/pressures are LCH4 tests 6/9/10 (see README)'),
    ('20170302_LCH4_in_st2_avg', '9b', 16, 3, 9, 'LCH4', 'In', 2, dict(avg=('plus', RED, (3.0, 3.5))), 0.25, 'legend "40 psia"; caption says LOX but dates/pressures are LCH4 tests 6/9/10'),
    ('20170310_LCH4_in_st2_avg', '9b', 16, 3, 10, 'LCH4', 'In', 2, dict(avg=('tri', GREEN, (2.9, 3.6))), 0.25, 'legend "65 psia"; same data as Fig 6a averaged (cross-check)'),
]


def extract(prims, spec, stats):
    kind = spec[0]
    if kind == 'ring': return ex_ring(prims, spec[1], spec[2])
    if kind == 'tri': return ex_tri(prims, spec[1], spec[2])
    if kind == 'circ': return ex_circ(prims, spec[1], spec[2])
    if kind == 'plus': return ex_plus(prims, spec[1], spec[2], stats)
    if kind == 'cross': return ex_cross(prims, spec[1], spec[2])
    if kind == 'fill': return ex_fill_line(prims, spec[1])
    if kind == 'stroke_sq': return ex_stroke_line_with_squares(prims, spec[1])
    raise ValueError(kind)


def inside(pt, box, m=0.0):
    return box is not None and box[0] - m <= pt[1] <= box[2] + m and box[1] - m <= pt[2] <= box[3] + m


PAGES = {}


def page(pno):
    if pno not in PAGES:
        p, prims, spans = load_page(pno)
        F = frames(prims)
        PAGES[pno] = dict(p=p, prims=prims, spans=spans, F=F, cal=[calibrate(prims, spans, f) for f in F],
                          leg=[legend_box(prims, f) for f in F])
    return PAGES[pno]


def legend_check(P, k, spec):
    """Return the legend label whose row contains a glyph of this series' style (series identification check)."""
    leg = P['leg'][k]
    if leg is None: return None
    glyphs = [g for g in extract(P['prims'], spec, {}) if inside(g, leg)]
    labs = [s for s in P['spans'] if s['text'] and leg[0] < s['bbox'][0] < leg[2] and leg[1] < (s['bbox'][1] + s['bbox'][3]) / 2 < leg[3]]
    hits = set()
    for g in glyphs:
        if not labs: break
        s = min(labs, key=lambda s: abs((s['bbox'][1] + s['bbox'][3]) / 2 - g[2]))
        if abs((s['bbox'][1] + s['bbox'][3]) / 2 - g[2]) < 2.0 and s['bbox'][0] > g[1]:
            hits.add(s['text'])
    return sorted(hits)


def run():
    res = {}
    for (stem, fig, pno, k, test, fluid, line, st, series, dtg, note) in CASES:
        P = page(pno); F = P['F'][k]; cal = P['cal'][k]; leg = P['leg'][k]
        (at, bt, rt, nt), (aT, bT, rT, nT) = cal['t'], cal['T']
        out = {}
        stats = {}
        for name, spec in series.items():
            pts = extract(P['prims'], spec, stats)
            allin = [q for q in pts if F[0] - 0.6 <= q[1] <= F[2] + 0.6 and F[1] - 0.6 <= q[2] <= F[3] + 0.6]
            pts = [q for q in allin if not inside(q, leg, 0.3)]
            nleg = len(allin) - len(pts)
            a = np.array(sorted(pts))
            t = at + bt * a[:, 1]; T = aT + bT * a[:, 2]
            out[name] = dict(seq=a[:, 0].astype(int), x=a[:, 1], y=a[:, 2], t=t, T=T, n_legend=nleg, spec=spec,
                             legend=None if name == 'Tsat' and spec[0] != 'stroke_sq' else legend_check(P, k, spec))
        res[stem] = dict(fig=fig, page=pno, panel=k, F=F, cal=cal, leg=leg, test=test, fluid=fluid, line=line, st=st,
                         series=out, dtg=dtg, note=note, stats=stats)
    return res


# ----------------------------------------------------------------------------------------------- resampling / outputs
def collapse(t, T):
    """Sort by time (stable w.r.t. drawing order) and average values sharing the same time quantum."""
    o = np.argsort(t, kind='stable'); t, T = t[o], T[o]
    key = np.round(t, 6)
    u, inv = np.unique(key, return_inverse=True)
    return u, np.bincount(inv, weights=T) / np.bincount(inv)


def resample(t, T, grid, gapmax):
    tu, Tu = collapse(t, T)
    v = np.interp(grid, tu, Tu, left=np.nan, right=np.nan)
    j = np.searchsorted(tu, grid)  # bracket
    j0 = np.clip(j - 1, 0, len(tu) - 1); j1 = np.clip(j, 0, len(tu) - 1)
    gap = tu[j1] - tu[j0]
    v[(gap > gapmax) & (j > 0) & (j < len(tu))] = np.nan
    return v


def median_dt(t):
    tu = np.unique(np.round(np.sort(t), 6)); d = np.diff(tu)
    return float(np.median(d)) if len(d) else np.nan


def psat_kPa(T, fluid):
    from CoolProp.CoolProp import PropsSI
    out = np.full(len(T), np.nan)
    for i, x in enumerate(T):
        if np.isfinite(x):
            try: out[i] = PropsSI('P', 'T', float(x), 'Q', 0, FLUIDNAME[fluid]) / 1e3
            except Exception: pass
    return out


def tsat_K(P_kPa, fluid):
    from CoolProp.CoolProp import PropsSI
    return PropsSI('T', 'P', P_kPa * 1e3, 'Q', 0, FLUIDNAME[fluid])


def t_cd(t, T, tsat, dT=10.0):
    """first time T < Tsat + dT (preregistration definition); tsat may be scalar or array aligned to t"""
    ok = np.where(T < tsat + dT)[0]
    return float(t[ok[0]]) if len(ok) else np.nan


SRC = ("# SOURCE: Hartwig, J., Meyerhofer, P., Stiegemeier, B., Morehead, R., 'Liquid methane and liquid oxygen horizontal chilldown experiments of a\n"
       "#   2.54 and 11.43 cm transfer line', Applied Thermal Engineering (2022) 118042, doi:10.1016/j.applthermaleng.2022.118042; accepted manuscript\n"
       "#   (c) 2022 Elsevier, Elsevier user licence https://www.elsevier.com/open-access/userlicense/1.0/ ; PDF lit/raw/found/hartwig2022_ch4lox_ate_am.pdf\n"
       "# DATA AVAILABILITY: no numeric data published; values recovered EXACTLY from the vector figure (PDF drawing objects), not traced from a raster.\n")


def header(r, stem, extra_cols):
    L = LINES[f"{r['fluid']}_{r['line'].lower()}"]
    row = [x for x in TABLE6 if x[0] == r['test'] and x[3] == r['line']][0]
    A = np.pi / 4 * L['ID'] ** 2
    ts = tsat_K(row[4], r['fluid'])
    cal = r['cal']
    h = SRC + (
        f"# FIGURE: Fig {r['fig']} (PDF page {r['page']}). {r['note']}\n"
        f"# TEST: Table 6 test {r['test']}, {row[1]}, line '{row[3]}': P_inlet={row[4]} kPa, T_inlet={row[5]} K, G={row[6]} kg/m2/s (time-averaged; table header unit 'kg/m^2' is a typo),\n"
        f"#   avg Re={row[7]:.3g}. Derived mdot: G*pi/4*Du^2 = {row[6] * np.pi / 4 * D_used(r['test'], r['fluid'], r['line']) ** 2:.3f} kg/s with Du={D_used(r['test'], r['fluid'], r['line']) * 100:.2f} cm = flow diameter the authors\n"
        f"#   evidently used for G/Re (inferred, see README 'Mass flow'); with the stated ID it would be {row[6] * A:.3f} kg/s. Re-implied D (mu_l,sat): {D_implied(row[6], row[7], row[4], r['fluid']) * 100:.2f} cm.\n"
        + ("#   OUTDOOR LINE: no flow meter; per the test procedure this leg was chilled with flow routed to a VENT through a three-way valve, and Table 6 G_out\n"
           "#   equals the inside-leg flow-meter mdot / A_out, i.e. it describes the later inside-leg flow, not necessarily the vented outdoor-chilldown flow.\n" if r['line'] == 'Out' else '') +
        f"#   Tsat(P_inlet)={ts:.2f} K (CoolProp) -> inlet subcooling {ts - row[5]:+.1f} K\n"
        f"#   ({'subcooled' if ts - row[5] > 0.5 else 'NOT subcooled: T_inlet >= Tsat(P_inlet); authors state the inside-line inlet state was not subcooled except LCH4 test 10'}).\n"
        f"# FLUID: {r['fluid']} ({FLUIDNAME[r['fluid']]}). GRAVITY: 1 g, HORIZONTAL flow.\n"
        f"# GEOMETRY: {L['name']}: 304 SS, OD {L['OD'] * 100:.2f} cm, wall {L['wall'] * 100:.3f} cm, ID {L['ID'] * 100:.2f} cm, length {L['L']:.2f} m (inlet station to line exit at station 4).\n"
        + ("#   CAVEAT (LOX inside line): section 2.1 gives OD 2.54/ID 2.21 cm (word-for-word the LCH4 line description), but Table 6 G and Re for all five\n"
           "#   LOX-In rows imply a 3.5 cm flow diameter and section 3 speaks of a '3.5 cm' line (e.g. 1.5 in x 0.065 in tube: OD 3.81, ID 3.48 cm). Unresolved.\n" if r['fluid'] == 'LOX' and r['line'] == 'In' else '') +
        f"#   TC stations at z = {', '.join(f'{z:.2f}' for z in L['z'])} m from the inlet PT/stream-TC station; THIS FILE: station {r['st']} at z = {L['z'][r['st'] - 1]:.2f} m.\n"
        f"# SENSORS: {L['tc']}; Type E TCs on the OUTER wall (plotted values are raw outer-wall readings). Inlet: {L['pt']}.\n"
        f"# ENVIRONMENT / BC: {L['env']}.\n"
        f"#   Mass flow: Table 6 average only (no flow history published). Pressure: only via the plotted saturation-temperature line (authors: Tsat 'calculated from\n"
        f"#   the measured pressure in the line'); inlet/exit P histories not published; authors state inlet and exit pressure did not differ significantly.\n"
        + ("#   Outlet: line exit (station 4) = inlet of the ICPTA vehicle; exit PT inside the vehicle (values not published); back pressure not reported.\n" if r['line'] == 'In' else
           "#   Outlet: during the outdoor-leg chilldown the flow was routed to a vent through a three-way valve (section 2.2); vent pressure not reported\n"
           "#   (line pressure from the plotted Tsat: ~180-250 kPa, i.e. well above atmospheric).\n") +
        f"# TIME: t_s is the figure's time axis (origin not defined in the paper; not necessarily valve opening).\n"
        f"# DIGITIZATION: exact extraction of vector markers (script analysis/digitize_grc_ch4o2.py). Axis fits: t residual max {cal['t'][2]:.3g} s ({cal['t'][3]} ticks),\n"
        f"#   T residual max {cal['T'][2]:.3g} K ({cal['T'][3]} ticks); coordinate quantum 0.12 pt = {abs(cal['t'][1]) * Q:.3f} s, {abs(cal['T'][1]) * Q:.3f} K.\n"
        f"#   Marker-centre uncertainty <= +/-0.5 quantum (+/-0.5 quantum more for triangles: bbox centre vs centroid). Raw markers: grc_ch4o2_raw_markers.csv.\n")
    return h + extra_cols


def write():
    res = run()
    import os
    os.makedirs(OUT, exist_ok=True)
    raw_rows, summ = [], []
    for stem, r in res.items():
        S = r['series']
        for name, s in S.items():
            for i in range(len(s['t'])):
                raw_rows.append((stem, 'Fig' + r['fig'], name, int(s['seq'][i]), round(s['x'][i], 3), round(s['y'][i], 3), round(s['t'][i], 4), round(s['T'][i], 4)))
        tmin = min(s['t'].min() for s in S.values()); tmax = max(s['t'].max() for s in S.values())
        grid = np.round(np.arange(np.ceil(max(tmin, 0) / r['dtg']) * r['dtg'], tmax + 1e-9, r['dtg']), 4)
        df = pd.DataFrame({'t_s': grid})
        colmap = dict(top='Tw_top_K', side='Tw_side_K', bottom='Tw_bottom_K', Tsat='Tsat_K', avg='Tw_avg_K')
        gaps = {}
        for name, s in S.items():
            md = median_dt(s['t'])
            gm = max(3 * md, 3 * r['dtg']) if name != 'Tsat' else max(10 * md, 20 * r['dtg'])
            gaps[name] = (md, gm)
            df[colmap[name]] = resample(s['t'], s['T'], grid, gm)
        if 'Tsat' in S:
            df['P_from_Tsat_kPa'] = psat_kPa(df['Tsat_K'].values, r['fluid'])
        cols = ("# COLUMNS: t_s [s]; " + ('Tw_top_K, Tw_side_K, Tw_bottom_K [K] outer-wall TC readings (top/side/bottom); ' if 'top' in S else
                                        'Tw_avg_K [K] average of top/side/bottom outer-wall TCs as plotted by the authors (Fig 9); ') +
                ('Tsat_K [K] plotted saturation temperature; P_from_Tsat_kPa = Psat(Tsat_K) via CoolProp (derived, +/-~4 kPa per 0.3 K).\n' if 'Tsat' in S else 'no saturation line plotted in this figure.\n') +
                f"# RESAMPLING: native markers linearly interpolated onto a {r['dtg']} s grid; values with a bracketing native gap larger than the threshold are left empty (NaN).\n"
                + ''.join(f"#   {n}: {len(s['t'])} markers, t {s['t'].min():.2f}-{s['t'].max():.2f} s, median sample spacing {gaps[n][0]:.3f} s, gap threshold {gaps[n][1]:.2f} s"
                          + (f", legend glyph check -> {s['legend']}" if s['legend'] is not None else '') + "\n" for n, s in S.items()))
        with open(OUT + stem + '.csv', 'w') as fh:
            fh.write(header(r, stem, cols))
            df.round(3).to_csv(fh, index=False)
        # summary numbers (data only)
        row = [x for x in TABLE6 if x[0] == r['test'] and x[3] == r['line']][0]
        d = dict(file=stem + '.csv', fig=r['fig'], test=r['test'], fluid=r['fluid'], line=r['line'], station=r['st'])
        for n, s in S.items():
            tu, Tu = collapse(s['t'], s['T'])
            d[f'{n}_n'] = len(s['t']); d[f'{n}_T_first'] = round(Tu[0], 2); d[f'{n}_T_last'] = round(Tu[-1], 2)
            d[f'{n}_t_first'] = round(tu[0], 2); d[f'{n}_t_last'] = round(tu[-1], 2)
        if 'Tsat' in S:
            tsu, Tsu = collapse(S['Tsat']['t'], S['Tsat']['T'])
            d['Tsat_mean'] = round(Tsu.mean(), 2); d['Tsat_min'] = round(Tsu.min(), 2); d['Tsat_max'] = round(Tsu.max(), 2)
            d['P_from_Tsat_mean_kPa'] = round(float(np.mean(psat_kPa([Tsu.mean()], r['fluid']))), 1)
            for n in ('top', 'side', 'bottom'):
                if n in S:
                    tu, Tu = collapse(S[n]['t'], S[n]['T'])
                    d[f'{n}_tcd_s'] = round(t_cd(tu, Tu, np.interp(tu, tsu, Tsu)), 1)
            if 'top' in S:
                g = df.dropna(subset=['Tw_top_K', 'Tw_bottom_K'])
                dTb = g['Tw_top_K'] - g['Tw_bottom_K']
                d['dT_top_minus_bottom_max'] = round(dTb.max(), 1); d['dT_top_minus_bottom_mean'] = round(dTb.mean(), 1)
                d['dT_top_minus_bottom_end'] = round(dTb.iloc[-1], 1)
        else:
            tu, Tu = collapse(S['avg']['t'], S['avg']['T'])
            d['avg_tcd_vs_Tsat(Pinlet)_s'] = round(t_cd(tu, Tu, tsat_K(row[4], r['fluid'])), 1)
        summ.append(d)
    raw = pd.DataFrame(raw_rows, columns=['case', 'figure', 'series', 'pdf_seqno', 'x_pt', 'y_pt', 't_s', 'value_K'])
    with open(OUT + 'grc_ch4o2_raw_markers.csv', 'w') as fh:
        fh.write(SRC + "# Every plotted marker / line sample as extracted from the PDF drawing list (no resampling). x_pt,y_pt = PDF page coordinates (pt, y down);\n"
                 "# t_s, value_K via the per-panel tick calibration. series: top/side/bottom = outer-wall TCs, avg = Fig 9 TC average, Tsat = saturation line samples.\n"
                 "# pdf_seqno = drawing order (data are drawn in time order within a series). Script: analysis/digitize_grc_ch4o2.py\n")
        raw.to_csv(fh, index=False)
    pd.DataFrame(summ).to_csv(OUT + 'digitization_summary.csv', index=False)
    write_cases(res)
    write_stations()
    qc = crosschecks(res)
    with open(OUT + 'digitization_qc.txt', 'w') as fh:
        fh.write(qc)
    overlays(res)
    print(qc)


def write_cases(res):
    rows = []
    for (test, date, fluid, line, P, T, G, Re) in TABLE6:
        L = LINES[f'{fluid}_{line.lower()}']; A = np.pi / 4 * L['ID'] ** 2
        mine = [(s, r) for s, r in res.items() if r['test'] == test and r['line'] == line]
        ts = tsat_K(P, fluid)
        rows.append(dict(test=test, date=date, fluid=fluid, line=line, P_inlet_kPa=P, P_inlet_psia=round(P / 6.894757, 1), T_inlet_K=T,
                         G_kg_m2s=G, Re_avg=Re, line_OD_m=L['OD'], line_ID_m=L['ID'], line_wall_m=L['wall'], line_length_m=L['L'],
                         D_implied_by_Re_G_m=round(D_implied(G, Re, P, fluid), 4), D_flow_used_by_authors_inferred_m=D_used(test, fluid, line),
                         mdot_recommended_kg_s=round(G * np.pi / 4 * D_used(test, fluid, line) ** 2, 3), mdot_G_x_A_statedID_kg_s=round(G * A, 3),
                         Tsat_at_Pinlet_K=round(ts, 2), inlet_subcooling_K=round(ts - T, 1),
                         has_wall_history='yes' if mine else 'no',
                         figures=';'.join(sorted({'Fig' + r['fig'] for s, r in mine})),
                         stations_TC_resolved=';'.join(sorted({str(r['st']) for s, r in mine if 'top' in r['series']})),
                         stations_avg_only=';'.join(sorted({str(r['st']) for s, r in mine if 'avg' in r['series']})),
                         tsat_history_plotted='yes' if any('Tsat' in r['series'] for s, r in mine) else 'no',
                         files=';'.join(s + '.csv' for s, r in mine)))
    with open(OUT + 'grc_ch4o2_cases.csv', 'w') as fh:
        fh.write(SRC + "# Table 6 (Test Matrix) transcribed in full (10 tests; LOX tests have an inside 'In' and outdoor 'Out' row). Columns up to Re_avg are the table;\n"
                 "#   the rest are derived/added here: line geometry as STATED in section 2.1 / Figs 3-5; D_implied_by_Re_G_m = Re*mu_l,sat(P_inlet)/G (CoolProp);\n"
                 "#   D_flow_used_by_authors_inferred_m = flow diameter the authors evidently used to turn the flow-meter mdot into G (LOX-In 3.5 cm, LOX-Out 11.43 cm\n"
                 "#   for tests 1-2 and 10.2 cm for tests 3-5; LCH4 not inferable -> stated ID); mdot_recommended_kg_s = G*pi/4*D_used^2 (closes the in-series LOX\n"
                 "#   leg mass balance to 0-4 %); mdot_G_x_A_statedID_kg_s for comparison; Tsat(P_inlet) and subcooling via CoolProp; digitized-history flags.\n"
                 "# Table header gives G in 'kg/m^2' (typo for kg/m^2/s). No flow-rate or pressure histories are published for any test.\n")
        pd.DataFrame(rows).to_csv(fh, index=False)


def write_stations():
    rows = []
    for key, L in LINES.items():
        fl, ln = key.split('_')
        for i, z in enumerate(L['z']):
            n0 = {'LCH4_in': 1, 'LOX_in': 1, 'LOX_out': 13}[key] + 3 * i
            pre = 'MK' if fl == 'LCH4' else 'OK'
            rows.append(dict(line=key, station=i + 1, z_from_inlet_m=z, z_over_ID=round(z / L['ID'], 1), TC_top=f'{pre}{n0}', TC_side=f'{pre}{n0 + 1}', TC_bottom=f'{pre}{n0 + 2}',
                             OD_m=L['OD'], wall_m=L['wall'], ID_m=L['ID'], length_m=L['L'], inlet_sensors=L['pt'], environment=L['env']))
    with open(OUT + 'grc_ch4o2_stations.csv', 'w') as fh:
        fh.write(SRC + "# Station positions read from the dimension labels of Figs 3 (LCH4 inside), 4 (LOX outdoor), 5 (LOX inside), in cm from the inlet PT/stream-TC station;\n"
                 "# station 4 coincides with the stated line length (411, 508, 592 cm). Sensor names from Tables 1-3.\n")
        pd.DataFrame(rows).to_csv(fh, index=False)


def crosschecks(res):
    L = []
    L.append('== Axis calibration (per panel) ==')
    seen = set()
    for stem, r in res.items():
        k = (r['page'], r['panel'])
        if k in seen: continue
        seen.add(k); c = r['cal']
        L.append(f"Fig {r['fig']}: t = {c['t'][0]:+.4f} + {c['t'][1]:.6f}*x  (max resid {c['t'][2]:.2e} s, {c['t'][3]} ticks; {abs(c['t'][1]) * Q:.4f} s/quantum);"
                 f"  T = {c['T'][0]:+.4f} + {c['T'][1]:.6f}*y  (max resid {c['T'][2]:.2e} K, {c['T'][3]} ticks; {abs(c['T'][1]) * Q:.4f} K/quantum)")
    L.append('\n== Series identification (legend glyph -> label) and marker counts ==')
    for stem, r in res.items():
        for n, s in r['series'].items():
            L.append(f"{stem:28s} Fig{r['fig']:3s} {n:6s} n={len(s['t']):5d} legend={s['legend']} excluded_in_legend_box={s['n_legend']}")
        if r['stats']: L.append(f"   {stem}: {r['stats']}")
    # cross-check 1: Fig 9b 65 psia vs Fig 6a mean of 3 TCs (same test 10 station 2)
    def avg3(stem):
        S = res[stem]['series']; t0 = max(S[n]['t'].min() for n in ('top', 'side', 'bottom')); t1 = min(S[n]['t'].max() for n in ('top', 'side', 'bottom'))
        g = np.arange(t0, t1, 0.1)
        return g, np.mean([np.interp(g, *collapse(S[n]['t'], S[n]['T'])) for n in ('top', 'side', 'bottom')], axis=0)
    L.append('\n== Cross-check A: Fig 9b "65 psia" (avg) vs mean(top,side,bottom) of Fig 6a, LCH4 test 10 station 2 ==')
    g, a6 = avg3('20170310_LCH4_in_st2')
    s9 = res['20170310_LCH4_in_st2_avg']['series']['avg']; t9, T9 = collapse(s9['t'], s9['T'])
    m = (t9 >= g[0]) & (t9 <= g[-1]); d = T9[m] - np.interp(t9[m], g, a6)
    L.append(f"  n={m.sum()} points: mean diff {d.mean():+.2f} K, rms {np.sqrt((d ** 2).mean()):.2f} K, median |diff| {np.median(np.abs(d)):.2f} K, max |diff| {np.abs(d).max():.2f} K")
    film = (t9[m] < 20); L.append(f"  film boiling part (t<20 s): mean {d[film].mean():+.2f} K, rms {np.sqrt((d[film] ** 2).mean()):.2f} K;  after quench (t>40 s): mean {d[t9[m] > 40].mean():+.2f} K, rms {np.sqrt((d[t9[m] > 40] ** 2).mean()):.2f} K")
    best = min(((np.sqrt(np.mean((T9[m] - np.interp(t9[m] - sh, g, a6)) ** 2)), sh) for sh in np.arange(-2, 2.001, 0.05)))
    L.append(f"  best time shift {best[1]:+.2f} s gives rms {best[0]:.2f} K  -> identifies Fig 9b as LCH4 (test 10) data and bounds digitization+plotting error")
    # cross-check 2: Fig 9a 50 psia vs Fig 8b inside mean, time offset
    L.append('\n== Cross-check B: Fig 9a "50 psia" (avg, LOX test 3 inside st1) vs mean(inside top,side,bottom) of Fig 8b (outdoor clock) ==')
    g8, a8 = avg3('20170214_LOX_in_st1')
    s9 = res['20170214_LOX_in_st1_avg']['series']['avg']; t9, T9 = collapse(s9['t'], s9['T'])
    cands = []
    for off in np.arange(700, 900, 0.25):
        tt = t9 + off; mm = (tt >= g8[0]) & (tt <= g8[-1])
        if mm.sum() > 0.8 * len(t9): cands.append((np.sqrt(np.mean((T9[mm] - np.interp(tt[mm], g8, a8)) ** 2)), off, mm.sum()))
    if cands:
        b = min(cands)
        L.append(f"  best clock offset t(Fig8) = t(Fig9) + {b[1]:.2f} s: rms {b[0]:.2f} K over {b[2]} Fig-9 points (Fig 8b inside markers are sparse: n={len(res['20170214_LOX_in_st1']['series']['top']['t'])} per TC)")
    # text claims
    L.append('\n== Cross-check C: statements in the text ==')
    r7 = res['20170302_LOX_out_st4']['series']; tt, Tt = collapse(r7['top']['t'], r7['top']['T']); ts, Ts = collapse(r7['Tsat']['t'], r7['Tsat']['T'])
    L.append(f"  Fig 7d 'top sensor still 100 K above local saturation at end': top {Tt[-1]:.1f} K at t={tt[-1]:.0f} s, Tsat {np.interp(tt[-1], ts, Ts):.1f} K -> {Tt[-1] - np.interp(tt[-1], ts, Ts):.0f} K")
    for stem in ['20170302_LOX_out_st1', '20170302_LOX_out_st2', '20170302_LOX_out_st3', '20170302_LOX_out_st4']:
        S = res[stem]['series']; ts, Ts = collapse(S['Tsat']['t'], S['Tsat']['T'])
        endv = {n: collapse(S[n]['t'], S[n]['T'])[1][-1] - np.interp(collapse(S[n]['t'], S[n]['T'])[0][-1], ts, Ts) for n in ('top', 'side', 'bottom')}
        L.append(f"  Fig 7 {stem[-3:]}: final T - Tsat: top {endv['top']:+.1f}, side {endv['side']:+.1f}, bottom {endv['bottom']:+.1f} K (text: only st1 fully quenched)")
    # 70 % film boiling claim, Fig 6a: film/transition boundary is the upper blue dashed line
    P = page(14); F = P['F'][0]
    dash = [q for q in P['prims'] if q['type'] == 'f' and q['fill'] == BLUE and F[0] < q['cx'] < F[2] and F[1] < q['cy'] < F[3]]
    lev = sorted({float(round(P['cal'][0]['T'][0] + P['cal'][0]['T'][1] * q['cy'], 0)) for q in dash})
    L.append(f"  Fig 6a regime-divider dashed-line levels (K): {lev}")
    S = res['20170310_LCH4_in_st2']['series']; ts, Ts = collapse(S['Tsat']['t'], S['Tsat']['T'])
    for n in ('top', 'side', 'bottom'):
        tu, Tu = collapse(S[n]['t'], S[n]['T'])
        hi = max(lev); tfb = tu[np.where(Tu < hi)[0][0]]; tcd = t_cd(tu, Tu, np.interp(tu, ts, Ts))
        tq = tu[np.where(Tu < np.interp(tu, ts, Ts) + 2)[0][0]]
        L.append(f"  Fig 6a {n}: t(T<{hi:.0f} K, end of film boiling)={tfb:.1f} s; t_cd(Tsat+10 K)={tcd:.1f} s -> film fraction {tfb / tcd * 100:.0f}%; t(Tsat+2 K)={tq:.1f} s -> {tfb / tq * 100:.0f}% (text: ~70%)")
    # Tsat line vs Table 6 inlet pressure
    L.append('\n== Cross-check D: plotted saturation line vs Table 6 P_inlet ==')
    for stem, r in res.items():
        if 'Tsat' not in r['series']: continue
        row = [x for x in TABLE6 if x[0] == r['test'] and x[3] == r['line']][0]
        ts, Ts = collapse(r['series']['Tsat']['t'], r['series']['Tsat']['T'])
        L.append(f"  {stem:24s}: plotted Tsat mean {Ts.mean():6.2f} K (range {Ts.min():.1f}-{Ts.max():.1f}) -> Psat {psat_kPa([Ts.mean()], r['fluid'])[0]:6.1f} kPa;"
                 f" Table 6 P_inlet {row[4]:.1f} kPa -> Tsat {tsat_K(row[4], r['fluid']):.2f} K")
    # mass balance outdoor vs inside LOX
    L.append('\n== Cross-check E: Table 6 mass flow, outdoor vs inside LOX legs (same flow path in series) ==')
    A = lambda D: np.pi / 4 * D ** 2
    for t in range(1, 6):
        ri = [x for x in TABLE6 if x[0] == t and x[3] == 'In'][0]; ro = [x for x in TABLE6 if x[0] == t and x[3] == 'Out'][0]
        L.append(f"  test {t}: G_in {ri[6]}, G_out {ro[6]}; mdot_out/mdot_in with stated IDs (10.23/2.21 cm): {ro[6] * A(0.1023) / (ri[6] * A(0.0221)):.2f};"
                 f" with D_in=3.5 cm and D_out=10.23 / 11.43 cm: {ro[6] * A(0.1023) / (ri[6] * A(0.035)):.3f} / {ro[6] * A(0.1143) / (ri[6] * A(0.035)):.3f}")
    L.append('  Re-implied flow diameter D = Re*mu_l,sat(P_inlet)/G (CoolProp):')
    for (t, date, fl, line, P, T, G, Re) in TABLE6:
        L.append(f"    test {t:2d} {fl:4s} {line:3s}: {D_implied(G, Re, P, fl) * 100:5.2f} cm  (stated ID {LINES[f'{fl}_{line.lower()}']['ID'] * 100:.2f} cm; inferred D used {D_used(t, fl, line) * 100:.2f} cm)")
    # stratification summary
    L.append('\n== Stratification (top - bottom outer-wall T on the resampled grid, K) and per-TC t_cd (first T < Tsat_plotted + 10 K) ==')
    for stem, r in res.items():
        S = r['series']
        if 'top' not in S: continue
        g = np.arange(max(S[n]['t'].min() for n in ('top', 'bottom')), min(S[n]['t'].max() for n in ('top', 'bottom')), 0.5)
        d = np.interp(g, *collapse(S['top']['t'], S['top']['T'])) - np.interp(g, *collapse(S['bottom']['t'], S['bottom']['T']))
        ts, Ts = collapse(S['Tsat']['t'], S['Tsat']['T'])
        tc = {n: t_cd(*collapse(S[n]['t'], S[n]['T']), np.interp(collapse(S[n]['t'], S[n]['T'])[0], ts, Ts)) for n in ('top', 'side', 'bottom')}
        L.append(f"  {stem:24s}: max {d.max():6.1f}, mean {d.mean():6.1f}, final {d[-1]:6.1f}; t_cd top/side/bottom = {tc['top']:.1f} / {tc['side']:.1f} / {tc['bottom']:.1f} s")
    return '\n'.join(L) + '\n'


def overlays(res):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    figs = {}
    for stem, r in res.items(): figs.setdefault(r['fig'][0], []).append((stem, r))
    colors = dict(top='#00e5ff', side='#ff00ff', bottom='#ffb000', Tsat='#7fff00', avg='#ff00ff')
    for fno, lst in figs.items():
        panels = sorted({(r['page'], r['panel']) for s, r in lst})
        if fno == '9': panels = [p for p in panels]
        n = len(panels); fig, axs = plt.subplots(2 if n > 2 else 1, 2 if n > 1 else 1, figsize=(16, 11 if n > 2 else 6))
        axs = np.atleast_1d(axs).ravel()
        for ax, (pno, k) in zip(axs, panels):
            P = page(pno); F = P['F'][k]; m = 14
            clip = fitz.Rect(F[0] - 30, F[1] - 8, F[2] + 8, F[3] + 25); dpi = 300; sc = dpi / 72
            pix = P['p'].get_pixmap(clip=clip, dpi=dpi)
            img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3]
            ax.imshow(img, alpha=0.55)
            for stem, r in lst:
                if (r['page'], r['panel']) != (pno, k): continue
                for nme, s in r['series'].items():
                    mk = 'x' if r['line'] == 'In' and r['fig'][0] == '8' else '.'
                    ax.plot((s['x'] - clip.x0) * sc, (s['y'] - clip.y0) * sc, mk, ms=1.6 if mk == '.' else 2.5, color=colors[nme], lw=0,
                            label=f"{stem.split('_')[0]} {r['line']} {nme}")
                # resampled wide curves (from written csv) back-projected as thin lines
                df = pd.read_csv(OUT + stem + '.csv', comment='#')
                cal = r['cal']
                for c in [c for c in df.columns if c.startswith('T')]:
                    x = (df['t_s'] - cal['t'][0]) / cal['t'][1]; y = (df[c] - cal['T'][0]) / cal['T'][1]
                    ax.plot((x - clip.x0) * sc, (y - clip.y0) * sc, '-', lw=0.5, color='k', alpha=0.6)
            ax.set_title(f"Fig {[r['fig'] for s, r in lst if (r['page'], r['panel']) == (pno, k)][0]}: digitized markers (colour) + resampled CSV (black line) over source")
            ax.legend(fontsize=6, loc='lower left', markerscale=4); ax.set_xticks([]); ax.set_yticks([])
        for ax in axs[len(panels):]: ax.axis('off')
        plt.tight_layout(); plt.savefig(OUT + f'qc_overlay_fig{fno}.png', dpi=110); plt.close()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'write':
        write()
    else:
        res = run()
        print(crosschecks(res))
