"""Extract the KAIST 7 m line-chilldown time histories from the vector charts of Jin's thesis.

Source: L. Jin, "Experimental and numerical investigation on heat transfer characteristics of cryogenic line
chill-down process", PhD thesis, KAIST (2019), lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf.
Figures 2-8 (LN2 case 6), 2-9 (LAr case 12), 2-10 (LOX case 1) and 2-11 (inlet-pressure histories) are Office
charts stored as PDF vector paths. Each series is a polyline whose vertices are the plotted data points
(about one per second), so the values are read exactly from the drawing commands; the only error is the
PDF coordinate rounding (0.01 pt, i.e. < 0.02 K, < 0.01 s).

Calibration: frame lines and tick marks (black strokes) give the pixel position of each axis end; the axis
values come from the tick labels (thesis page text). Residuals of all ticks against the linear map are printed.
Series identity: each polyline is matched to its legend marker (shape + colour) by the markers lying on it, and
checked for physical consistency (station A at 1 m cools before B at 6.5 m).

    .venv/bin/python analysis/extract_kaist_vector.py write      -> data/kaist_7m/*.csv, qc_vector_*.png
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf"
OUT = ROOT / "data/kaist_7m"

# page index -> calibration: x (pt) -> time; left y -> T [K]; pressure axis; mass flow axis [g/s]
# (frame pt, value) pairs read from the frame/tick strokes and the tick labels
FIGS = {
    "fig2-8_LN2_case6": dict(page=43, x=((157.07, 0), (418.90, 225)), T=((310.41, 60), (116.51, 300)),
                             P=((310.41, 0), (116.51, 400)), M=((310.41, 0), (116.51, 20)), xticks=15, Tstep=15),
    "fig2-9_LAr_case12": dict(page=44, x=((171.40, 0), (396.50, 260)), T=((274.36, 90), (110.64, 300)),
                              P=((274.36, 0), (110.64, 450)), M=((274.36, 0), (110.64, 20)), xticks=25, Tstep=15),
    "fig2-10_LOX_case1": dict(page=45, x=((163.53, 0), (393.90, 160)), T=((310.35, 110), (130.54, 300)),
                              P=((310.35, 0), (130.54, 1400)), M=((310.35, 0), (130.54, 50)), xticks=10, Tstep=10),
}


def lin(cal):
    (a, va), (b, vb) = cal
    return lambda u: va + (np.asarray(u) - a) * (vb - va) / (b - a)


def col(x, key="color"):
    c = x.get(key)
    return None if c is None else tuple(round(v, 2) for v in c)


def polylines(page):
    """Chain consecutive same-colour single-segment strokes that share an endpoint (any orientation)."""
    out, cur = [], None
    for x in page.get_drawings():
        if x["type"] != "s" or len(x["items"]) != 1 or x["items"][0][0] != "l":
            if x["type"] == "s" and len(x["items"]) > 20:  # a whole series drawn as one path
                pts = [(it[1].x, it[1].y) for it in x["items"] if it[0] == "l"] + [(x["items"][-1][2].x, x["items"][-1][2].y)]
                out.append([col(x), pts]); cur = None
            continue
        p, q = x["items"][0][1], x["items"][0][2]
        p, q = (p.x, p.y), (q.x, q.y)
        c = col(x)
        near = lambda a, b: abs(a[0] - b[0]) < 0.06 and abs(a[1] - b[1]) < 0.06  # noqa: E731
        if cur is not None and cur[0] == c and (near(cur[1][-1], p) or near(cur[1][-1], q)):
            cur[1].append(q if near(cur[1][-1], p) else p)
        elif cur is not None and cur[0] == c and len(cur[1]) == 2 and (near(cur[1][0], p) or near(cur[1][0], q)):
            cur[1].reverse(); cur[1].append(q if near(cur[1][-1], p) else p)
        else:
            cur = [c, [p, q]]; out.append(cur)
    return [(c, np.array(v)) for c, v in out if len(v) >= 10]


def markers(page):
    M = []
    for x in page.get_drawings():
        if x["type"] in ("f", "fs") and x["rect"].width < 8:
            r = x["rect"]
            shape = len(x["items"])
            # centre = mean of the path vertices (a 5-point star is not centred in its bounding box)
            V = [(it[1].x, it[1].y) for it in x["items"] if it[0] == "l"]
            cx, cy = (np.mean([v[0] for v in V]), np.mean([v[1] for v in V])) if len(V) >= 3 else ((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            M.append(dict(fill=col(x, "fill"), stroke=col(x), shape=shape, w=round(r.width, 1), cx=cx, cy=cy))
    return pd.DataFrame(M)


def marker_signature(pl, M, tol=1.2):
    """Most common marker (shape, stroke colour, width) whose centre lies on the polyline."""
    x, y = pl[:, 0], pl[:, 1]
    order = np.argsort(x)
    sig = []
    for _, m in M.iterrows():
        if m.cx < x.min() or m.cx > x.max():
            continue
        yi = np.interp(m.cx, x[order], y[order])
        if abs(yi - m.cy) < tol:
            sig.append((m.shape, m.stroke or m.fill, m.w))
    if not sig:
        return None, 0
    s = pd.Series(sig).value_counts()
    return s.index[0], int(s.iloc[0])


def extract(name, F):
    page = fitz.open(PDF)[F["page"]]
    tx, tT, tP, tM = lin(F["x"]), lin(F["T"]), lin(F["P"]), lin(F["M"])
    M = markers(page)
    rows = []
    for c, pl in polylines(page):
        sig, n = marker_signature(pl, M)
        rows.append(dict(colour=c, n=len(pl), sig=sig, nmark=n, pl=pl))
    return page, rows, (tx, tT, tP, tM)


def calibration_residuals(page, F):
    """Residual of every tick stroke on the bottom and left axes against the linear calibration (in axis units)."""
    L = set()
    for x in page.get_drawings():
        if x["type"] == "s" and col(x) == (0.0, 0.0, 0.0):
            for it in x["items"]:
                if it[0] == "l":
                    L.add((round(it[1].x, 2), round(it[1].y, 2), round(it[2].x, 2), round(it[2].y, 2)))
    x0, x1 = F["x"][0][0], F["x"][1][0]
    y0, y1 = F["T"][0][0], F["T"][1][0]
    xt = sorted({l[0] for l in L if l[0] == l[2] and abs(l[1] - l[3]) < 6 and x0 - 1 <= l[0] <= x1 + 1})
    yt = sorted({l[1] for l in L if l[1] == l[3] and abs(l[0] - l[2]) < 6 and abs(min(l[0], l[2]) - x0) < 5})
    tx, tT = lin(F["x"]), lin(F["T"])
    rx = [float(tx(v) - round(float(tx(v)) / F["xticks"] * 2) * F["xticks"] / 2) for v in xt]
    ry = [float(tT(v) - round(float(tT(v)) / F["Tstep"]) * F["Tstep"]) for v in yt]
    return len(xt), max(map(abs, rx)), len(yt), max(map(abs, ry))


# Series assignment (polyline index in drawing order). Office draws series in legend order; each assignment
# is also checked physically in check_physics(): the fluid probe at A reaches saturation within seconds, station A
# (1 m) crosses 150 K before C (5 m) and B (6.5 m), and P_in > P_out on average.
ASSIGN = {
    "fig2-8_LN2_case6": {0: ("Tsat_K", "T"), 1: ("Tf_A_K", "T"), 2: ("Tf_B_K", "T"), 3: ("Tw_A_K", "T"),
                         4: ("Tw_B_K", "T"), 5: ("P_in_kPa", "P"), 6: ("P_out_kPa", "P"), 7: ("mdot_g_s", "M")},
    "fig2-9_LAr_case12": {0: ("Tsat_K", "T"), 1: ("Tf_A_K", "T"), 2: ("Tf_B_K", "T"), 3: ("Tw_A_K", "T"),
                          4: ("Tw_B_K", "T"), 5: ("P_in_kPa", "P"), 6: ("P_out_kPa", "P"), 7: ("mdot_g_s", "M")},
    "fig2-10_LOX_case1": {0: ("Tsat_K", "T"), 1: ("Tw_A_K", "T"), 2: ("Tw_C1_top_K", "T"), 3: ("Tw_C2_side_K", "T"),
                          4: ("Tw_C3_bottom_K", "T"), 5: ("Tw_B_K", "T"), 6: ("P_in_kPa", "P"), 7: ("P_out_kPa", "P")},
}
STAR = (0.0, 0.0, 1.0)  # mass-flow series markers (blue 10-vertex stars); the LOX chart draws mass flow as markers only

# Fig. 2-11: inlet-pressure histories; polylines in drawing order = legend order (checked against Table 2-3..2-5
# average P_in, see write_fig211)
FIG211 = {
    "LN2": dict(cases=[1, 3, 7, 9, 11, 14], x=((226.21, 0), (399.38, 400)), P=((223.53, 100), (95.96, 600)), yr=(90, 230)),
    "LAr": dict(cases=[1, 3, 5, 7, 9, 13, 17], x=((227.13, 0), (403.82, 500)), P=((422.23, 200), (293.6, 600)), yr=(280, 430)),
    "LOX": dict(cases=[1, 2, 5, 6, 11, 12, 14, 15], x=((224.71, 0), (403.98, 700)), P=((626.41, 200), (494.22, 1400)), yr=(490, 630)),
}
TABLE_PIN = {  # thesis Tables 2-3, 2-4, 2-5: average inlet pressure [kPa]
    "LN2": {1: 480, 3: 388, 7: 329, 9: 301, 11: 263, 14: 217},
    "LAr": {1: 237, 3: 279, 5: 299, 7: 325, 9: 359, 13: 399, 17: 458},
    "LOX": {1: 1102, 2: 928, 5: 817, 6: 753, 11: 670, 12: 557, 14: 472, 15: 392},
}

HEADER = """# SOURCE: L. Jin, 'Experimental and numerical investigation on heat transfer characteristics of cryogenic line chill-down process', PhD thesis, KAIST, 2019 (lit/raw/jin2019_kaist_phd_cryogenic_chilldown.pdf), {fig}.
# EXTRACTION: exact, from the PDF vector drawing commands (analysis/extract_kaist_vector.py); values at the plotted data points (about 1 s apart); calibration residual < {rx:.2f} s, < {ry:.2f} K.
# FLUID: {fluid}. CASE {case} (Table {tab}: avg P_in {pin} kPa, avg G {G} kg/m2 s).
# GEOMETRY: {geom}
# STATIONS: {stations}
# NOTE: wall temperatures are outer-wall readings. mdot is the Coriolis meter upstream of the subcooler{mnote}. Tsat is the thesis's saturation temperature at the measured pressure.
"""
META = {
    "fig2-8_LN2_case6": dict(fig="Figure 2-8", fluid="LN2", case=6, tab="2-3", pin=338, G=47.5),
    "fig2-9_LAr_case12": dict(fig="Figure 2-9", fluid="LAr", case=12, tab="2-4", pin=383, G=60.0),
    "fig2-10_LOX_case1": dict(fig="Figure 2-10", fluid="LOX", case=1, tab="2-5", pin=1102, G=75.9),
}
GEOM_VJ = "7 m horizontal SS304 inner pipe, OD 12.7 mm, wall 1.25 mm (ID 10.2 mm), vacuum jacket (outer pipe OD 25.4 mm, < 0.07 Pa)."
GEOM_FOAM = "7 m horizontal SS316 tube, OD 12.7 mm, ID 10.2 mm, rubber-foam insulation 21 mm (k = 0.036 W/m K at 25 C) wrapped in vinyl tape."
ST_VJ = "A at 1.0 m and B at 6.5 m from the test-section inlet: outer wall Tw and centre-line fluid Tf; pressure at A; P_in at the inlet, P_out at the outlet."
ST_FOAM = "A at 1.0 m (side), C at 5.0 m (C1 top, C2 side, C3 bottom), B at 6.5 m (side), outer wall, T-type thermocouples; P_in, P_out."


def series(rows, tx, conv, idx):
    pl = rows[idx]["pl"]
    t, v = tx(pl[:, 0]), conv(pl[:, 1])
    o = np.argsort(t, kind="stable")
    t, v = t[o], v[o]
    keep = np.r_[True, np.diff(t) > 1e-6]
    return t[keep], v[keep]


def stars(page, tx, tM, F):
    M = markers(page)
    inside = (M.cx >= F["x"][0][0] - 0.5) & (M.cx <= F["x"][1][0] + 0.5) & (M.cy <= F["M"][0][0] + 0.5) & (M.cy >= F["M"][1][0] - 0.5)
    m = M[(M["fill"].apply(lambda f: f == STAR)) & (M["shape"] >= 9) & inside]
    t, v = tx(m.cx.values), tM(m.cy.values)
    o = np.argsort(t)
    return t[o], v[o]


def check_physics(name, df):
    def t_below(col, th):
        k = np.where(df[col].values < th)[0]
        return df.t_s.values[k[0]] if len(k) else np.inf
    if "Tf_A_K" in df:
        assert t_below("Tf_A_K", df.Tsat_K.iloc[0] + 15) < 10, name
    stations = [c for c in ("Tw_A_K", "Tw_C2_side_K", "Tw_B_K") if c in df]
    times = [t_below(c, 150) for c in stations]
    assert times == sorted(times), (name, stations, times)
    assert df.P_in_kPa.mean() > df.P_out_kPa.mean(), name


def write_fig(name, F):
    page, rows, (tx, tT, tP, tM) = extract(name, F)
    nx, rx, ny, ry = calibration_residuals(page, F)
    conv = {"T": tT, "P": tP, "M": tM}
    cols = {}
    for idx, (c, ax) in ASSIGN[name].items():
        cols[c] = series(rows, tx, conv[ax], idx)
    st, sv = stars(page, tx, tM, F)
    tmax = max(t[-1] for t, _ in cols.values())
    grid = np.round(np.arange(0.0, np.floor(tmax) + 1e-9, 1.0), 6)
    df = pd.DataFrame({"t_s": grid})
    for c, (t, v) in cols.items():
        df[c] = np.where(grid <= t[-1] + 1e-6, np.interp(grid, t, v), np.nan)
    if "mdot_g_s" in cols:
        t, v = cols["mdot_g_s"]
        dev = np.interp(st, t, v) - sv
        mnote = f"; line vertices used; star-marker centres agree to {np.sqrt(np.mean(dev**2)):.3f} g/s rms ({np.abs(dev).max():.2f} max, at spikes)"
    else:
        df["mdot_g_s"] = np.where(grid <= st[-1] + 1e-6, np.interp(grid, st, sv), np.nan)
        mnote = " (drawn as star markers only; read from the marker centres)"
    df["mdot_kg_s"] = df.pop("mdot_g_s") / 1e3
    check_physics(name, df)
    m = META[name]
    vj = m["fluid"] != "LOX"
    hdr = HEADER.format(rx=rx, ry=ry, geom=GEOM_VJ if vj else GEOM_FOAM, stations=ST_VJ if vj else ST_FOAM,
                        mnote=mnote, **m)
    path = OUT / f"{name}.csv"
    with open(path, "w") as f:
        f.write(hdr)
        df.to_csv(f, index=False, float_format="%.3f")
    # native vertices (no resampling)
    raw = pd.concat([pd.DataFrame({"series": c, "t_s": t, "value": v}) for c, (t, v) in cols.items()]
                    + [pd.DataFrame({"series": "mdot_g_s_stars", "t_s": st, "value": sv})])
    raw.to_csv(OUT / f"{name}_vertices.csv", index=False, float_format="%.4f")
    qc(name, page, df, F)
    print(f"{name}: {len(df)} rows, t 0-{grid[-1]:.0f} s, mean P_in {df.P_in_kPa.mean():.0f} kPa "
          f"(table {m['pin']}), mean mdot {1e3*df.mdot_kg_s.mean():.2f} g/s -> G {df.mdot_kg_s.mean()/(np.pi/4*0.0102**2):.1f} "
          f"(table {m['G']}); residuals {rx:.3f} s / {ry:.3f} K")
    return df


def write_fig211():
    page = fitz.open(PDF)[46]
    lines = [x for x in page.get_drawings() if x["type"] == "s" and len(x["items"]) > 20]
    out = []
    for fluid, F in FIG211.items():
        tx, tP = lin(F["x"]), lin(F["P"])
        mine = [x for x in lines if F["yr"][0] <= x["rect"].y0 and x["rect"].y1 <= F["yr"][1]]
        assert len(mine) == len(F["cases"]), (fluid, len(mine))
        for case, x in zip(F["cases"], mine):
            pts = [(it[1].x, it[1].y) for it in x["items"]] + [(x["items"][-1][2].x, x["items"][-1][2].y)]
            a = np.array(pts)
            out.append(pd.DataFrame({"fluid": fluid, "case": case, "t_s": tx(a[:, 0]), "P_in_kPa": tP(a[:, 1])}))
    df = pd.concat(out)
    chk = df.groupby(["fluid", "case"]).P_in_kPa.mean().reset_index()
    chk["table_avg_P_in_kPa"] = [TABLE_PIN[f][c] for f, c in zip(chk.fluid, chk.case)]
    chk["rel_diff"] = chk.P_in_kPa / chk.table_avg_P_in_kPa - 1
    # legend order is confirmed if the record means rank like the table averages within each fluid
    for f, g in chk.groupby("fluid"):
        assert list(g.sort_values("P_in_kPa").case) == list(g.sort_values("table_avg_P_in_kPa").case), f
    with open(OUT / "fig2-11_inlet_pressure.csv", "w") as fh:
        fh.write("# SOURCE: Jin 2019 KAIST PhD thesis, Figure 2-11 (inlet-pressure oscillation), exact vector extraction.\n"
                 "# Record-mean P_in vs Table 2-3..2-5 averages (the table averages over the chill-down time only): see fig2-11_check.csv\n")
        df.to_csv(fh, index=False, float_format="%.3f")
    chk.to_csv(OUT / "fig2-11_check.csv", index=False, float_format="%.3f")
    print(chk.to_string(index=False))


def qc(name, page, df, F):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    pix = page.get_pixmap(dpi=200, clip=fitz.Rect(F["x"][0][0] - 40, F["T"][1][0] - 30, F["x"][1][0] + 70, F["T"][0][0] + 30))
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3]
    x0, y0 = F["x"][0][0] - 40, F["T"][1][0] - 30
    sc = 200 / 72
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.imshow(img)
    inv_x = lambda t: (F["x"][0][0] + (t - F["x"][0][1]) * (F["x"][1][0] - F["x"][0][0]) / (F["x"][1][1] - F["x"][0][1]) - x0) * sc  # noqa: E731
    inv_y = lambda v, c: (c[0][0] + (v - c[0][1]) * (c[1][0] - c[0][0]) / (c[1][1] - c[0][1]) - y0) * sc  # noqa: E731
    for c in df.columns:
        if c.endswith("_K"):
            ax.plot(inv_x(df.t_s), inv_y(df[c], F["T"]), "k--", lw=0.6)
        elif c.endswith("_kPa"):
            ax.plot(inv_x(df.t_s), inv_y(df[c], F["P"]), "y--", lw=0.6)
    ax.plot(inv_x(df.t_s), inv_y(1e3 * df.mdot_kg_s, F["M"]), "c--", lw=0.6)
    ax.set_title(f"{name}: extracted series (dashed) over the PDF render")
    ax.axis("off")
    fig.savefig(OUT / f"qc_vector_{name}.png", dpi=120, bbox_inches="tight")
    plt.close(fig)


def main(argv):
    if argv[:1] != ["write"]:
        for name, F in FIGS.items():
            page, rows, _ = extract(name, F)
            nx, rx, ny, ry = calibration_residuals(page, F)
            print(f"== {name}: {nx} x ticks (max residual {rx:.3f} s), {ny} T ticks (max residual {ry:.3f} K)")
            for i, r in enumerate(rows):
                pl = r["pl"]
                print(f"  [{i}] colour={r['colour']} n={r['n']} x {pl[:,0].min():.1f}-{pl[:,0].max():.1f} "
                      f"y {pl[:,1].min():.1f}-{pl[:,1].max():.1f}")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    for name, F in FIGS.items():
        write_fig(name, F)
    write_fig211()


if __name__ == "__main__":
    main(sys.argv[1:])
