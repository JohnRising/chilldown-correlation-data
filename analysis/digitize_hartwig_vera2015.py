"""Digitizer for Hartwig & Vera, 'Numerical Modeling of the Transient Chilldown Process of a Cryogenic Propellant Transfer
Line', AIAA 2015-0473 (AIAA SciTech 2015), NASA NTRS 20150011065 (lit/raw/ntrs/20150011065.pdf; text lit/raw/hartwig_vera2015.txt).
DATABASE ONLY (the HV2015 pulse case is outside the blind protocol, notes/preregistration_blind2.md).

What is digitized
  * Fig 7a 'Experimental Data', 10/5 pulse flow at 20.3 K liquid inlet (Table 1 case 6): skin diodes SD16 (valve body),
    SD17, SD18 (SS pipe), SD19 (Pyrex sight glass), 0-100 s.  Fig 7b is GFSSP model output: NOT digitized.
  * Tables 1 and 2 transcribed (text layer of the PDF, checked against the page).
  * For the case mapping only: initial value and bottoming-out time of SD17/SD18 in the continuous-flow 'Experimental
    Data' panels Figs 4a (case 1), 5a (case 2), 6a (case 5), compared with data/grc_lh2_upflow/ (no new series written:
    these are continuous cases on the same rig; see README for why they were not added).

Source rasters: embedded images extracted byte-for-byte with PyMuPDF to lit/raw/hartwig_vera2015_figs/ (p<page>_<i>.<ext>):
  Fig 7 = p10_0.png (752x716 PNG, lossless), Fig 4 = p7_0.jpeg (DCT stream as embedded), Fig 5 = p8_0.png, Fig 6 = p9_0.png.
  The plots are MATLAB renders; the text in them is sub-pixel anti-aliased.  No figure is vector.

Method: frame tick marks detected (inward ticks on all four sides) and matched to the labels; LSQ pixel->value; the four
line colours (legend line pixels, identical in all four figures) are separated by nearest 'blend family' in CIELAB
(reference mixed with white, alpha 0.3-1, to absorb anti-aliasing); one series per colour, so per image column the
envelope midpoint is the value; columns without pixels (occlusion where curves overlap) are interpolated and flagged.

Usage (from chilldown-lowg/):  .venv050/bin/python analysis/digitize_hartwig_vera2015.py check | write
"""
import sys
import numpy as np, pandas as pd
from PIL import Image

D = 'lit/raw/hartwig_vera2015_figs/'
OUT = 'data/hartwig_vera2015/'
GRC = 'data/grc_lh2_upflow/'
REF = {'SD16': (237, 32, 36), 'SD17': (57, 83, 164), 'SD18': (105, 189, 69), 'SD19': (185, 82, 159)}
ALPHAS = (1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2)
ALPHA_MIN, DE_MAX = 0.45, 15.0
# key: file, frame (X0,X1,Y0,Y1), y ticks {px: K}, x ticks {px: s}, frame limits (t0, t1, Ttop, Tbottom), legend box mask
PANELS = {
    'fig7a': dict(f='p10_0.png', fr=(86, 727, 33, 297), yt={77: 250, 121: 200, 165: 150, 209: 100, 253: 50},
                  xt={150: 10, 214: 20, 278: 30, 342: 40, 406: 50, 471: 60, 535: 70, 599: 80, 663: 90}, lim=(0, 100, 300, 0),
                  leg=(592, 720, 40, 142), case=6),
    'fig4a': dict(f='p7_0.jpeg', fr=(102, 710, 55, 305), yt={117: 300, 179: 200, 242: 100},
                  xt={223: 20, 345: 40, 466: 60, 588: 80}, lim=(0, 100, 400, 0), leg=(570, 702, 60, 168), case=1, de=22.0, amin=0.2, margin=3.0, track=True),
    'fig5a': dict(f='p8_0.png', fr=(81, 653, 39, 302), yt={83: 250, 127: 200, 171: 150, 215: 100, 259: 50},
                  xt={196: 20, 310: 40, 424: 60, 539: 80}, lim=(0, 100, 300, 0), leg=(525, 645, 45, 143), case=2),
    'fig6a': dict(f='p9_0.png', fr=(78, 707, 43, 307), yt={87: 250, 131: 200, 175: 150, 219: 100, 263: 50},
                  xt={141: 10, 204: 20, 266: 30, 329: 40, 392: 50, 455: 60, 518: 70, 581: 80, 644: 90}, lim=(0, 100, 300, 0),
                  leg=(568, 700, 50, 152), case=5),
}
# Table 1 'GFSSP Test Cases' (p. 6) and Table 2 'Initial Conditions at Various Skin Temperature Sensors' (p. 6), verbatim
TABLE1 = [(1, 'Medium Trickle', 103.42, 206.84, 0.69), (2, 'High Trickle', 103.42, 206.84, 1.59), (3, 'Medium Trickle', 137.90, 206.84, 0.66),
          (4, 'Medium Trickle', 206.84, 275.79, 0.86), (5, 'Medium Trickle', 275.79, 344.74, 1.01), (6, '10/5 Pulse', 103.42, 206.84, 0.50),
          (7, '10/10 Pulse', 103.42, 206.84, 0.38)]
TABLE2 = [(1, 234.4, 248.7, 355.5, 277.1), (2, 219.9, 225.9, 241.2, 261.4), (3, 220.1, 235.0, 244.9, 261.7), (4, 245.6, 244.4, 246.3, 264.1),
          (5, 245.4, 244.2, 246.9, 265.1), (6, 230.2, 251.1, 338.3, 270.4), (7, 245.5, 243.9, 245.4, 263.7)]
# Ellis et al. 2027 Table 1 (lit/raw/ellis2027_review.txt): GRC 'b' tests with the same tank P / Psat / method / flow level
GRC_TESTS = ['1b', '3b', '6b', '7b', '8b', '12b', '15b', '16b']
ELLIS = {1: ['1b', '33b'], 2: ['7b'], 3: ['16b', '29b'], 4: ['12b', '34b'], 5: ['6b', '17b'], 6: ['9b', '20b'], 7: ['10b', '19b']}


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def group(v):
    g = []
    for p in v:
        if g and p - g[-1][-1] <= 2:
            g[-1].append(p)
        else:
            g.append([p])
    return [float(np.mean(q)) for q in g]


def fit(d):
    px, v = np.array(list(d.keys()), float), np.array(list(d.values()), float)
    p = np.polyfit(px, v, 1)
    return p, np.abs(v - np.polyval(p, px)).max()


def panel(key):
    P = PANELS[key]
    a = np.asarray(Image.open(D + P['f']).convert('RGB')).astype(int)
    X0, X1, Y0, Y1 = P['fr']
    dark = a.sum(2) < 300
    Lt = group([y for y in range(Y0 + 2, Y1 - 1) if dark[y, X0 + 2:X0 + 5].all()])
    Bt = group([x for x in range(X0 + 2, X1 - 1) if dark[Y1 - 4:Y1 - 1, x].all()])
    py, ey = fit(P['yt']); px, ex = fit(P['xt'])
    dev = (max(min(abs(np.array(Lt) - k)) for k in P['yt']), max(min(abs(np.array(Bt) - k)) for k in P['xt']))
    frame = (np.polyval(px, X0), np.polyval(px, X1), np.polyval(py, Y0), np.polyval(py, Y1))
    names = list(REF) + ['black']
    refs = [np.array(REF[k], float) for k in REF] + [np.array((0, 0, 0), float)]
    fam = np.array([[lab(al * r + (1 - al) * 255.0) for al in ALPHAS] for r in refs])
    sub = a[Y0 + 1:Y1, X0 + 1:X1]
    dd = np.linalg.norm(lab(sub)[:, :, None, None, :] - fam[None, None], axis=-1)
    d = dd.min(-1); ia = dd.argmin(-1); k = d.argmin(-1)
    alpha = np.take_along_axis(np.array(ALPHAS)[ia], k[..., None], -1)[..., 0]
    ds = np.sort(d, -1)
    keep = (sub.min(-1) < 240) & (ds[..., 0] < P.get('de', DE_MAX)) & (alpha >= P.get('amin', ALPHA_MIN)) & (ds[..., 1] - ds[..., 0] >= P.get('margin', 0.0))
    lx0, lx1, ly0, ly1 = P['leg']
    keep[ly0 - (Y0 + 1):ly1 - (Y0 + 1), lx0 - (X0 + 1):lx1 - (X0 + 1)] = False
    res = dict(key=key, py=py, px=px, ey=ey, ex=ex, dev=dev, frame=frame, dT=abs(py[0]), dt=abs(px[0]), s={}, a=a)
    for j, nm in enumerate(names[:4]):
        m = keep & (k == j)
        rows = []
        prev = None
        for x in range(m.shape[1]):
            ys = np.where(m[:, x])[0]
            if P.get('track') and len(ys):
                # JPEG panel (mapping metrics only): keep the pixel group nearest the previous value (continuity), drop scattered pixels
                grp = np.split(ys, np.where(np.diff(ys) > 2)[0] + 1)
                if prev is None:
                    grp = [max(grp, key=len)]
                else:
                    grp = [min(grp, key=lambda g_: abs(g_.mean() - prev))]
                    if abs(grp[0].mean() - prev) > 6 + 2 * (x - prev_x):
                        grp = []
                ys = grp[0] if grp else np.array([], int)
                if len(ys):
                    prev, prev_x = ys.mean(), x
            if len(ys) == 0:
                continue
            rows.append((x + X0 + 1, (ys.min() + ys.max()) / 2 + Y0 + 1, ys.min() + Y0 + 1, ys.max() + Y0 + 1, len(ys),
                         1 + int((np.diff(ys) > 2).sum()), int(ys.min() <= 1)))
        c = np.array(rows, float)
        res['s'][nm] = pd.DataFrame({'x_px': c[:, 0].astype(int), 't_s': np.polyval(px, c[:, 0]), 'T_K': np.polyval(py, c[:, 1]),
                                     'T_min_in_column_K': np.polyval(py, c[:, 3]), 'T_max_in_column_K': np.polyval(py, c[:, 2]),
                                     'n_px': c[:, 4].astype(int), 'n_runs': c[:, 5].astype(int), 'at_top_axis_limit': c[:, 6].astype(int)})
    return res


def tcd(t, T, Ts):
    """database/paper chilldown time (chilldown-db-package/scoring/score.py): first time T < Ts + 10 K, linear interpolation."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    ok = np.isfinite(T); t, T = t[ok], T[ok]
    dd = T - (Ts + 10.0)
    i = np.where(dd < 0)[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return float(t[0]) if i == 0 else float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def cross_time(t, T, lev):
    T = np.asarray(T); t = np.asarray(t)
    i = np.where((T[:-1] > lev) & (T[1:] <= lev))[0]
    return float(t[i[0]] + (lev - T[i[0]]) * (t[i[0] + 1] - t[i[0]]) / (T[i[0] + 1] - T[i[0]])) if len(i) else np.nan


def run():
    R = {k: panel(k) for k in PANELS}
    L = ['CALIBRATION (tick-fit max residual; listed-vs-detected tick px; frame edges vs round axis limits)']
    for k, r in R.items():
        L.append(f"  {k}: resid y {r['ey']:.3g} K, x {r['ex']:.3g} s; tick dev y {r['dev'][0]:.1f} x {r['dev'][1]:.1f} px; frame t "
                 f"{r['frame'][0]:+.2f}..{r['frame'][1]:.2f} s, T {r['frame'][3]:+.2f}..{r['frame'][2]:.2f} K; res {r['dT']:.3f} K/px, {r['dt']:.4f} s/px")
        for nm, s in r['s'].items():
            L.append(f"     {nm}: {len(s)} cols, t {s.t_s.min():.2f}-{s.t_s.max():.2f} s, T0 {s.T_K.iloc[0]:.1f} K, multi-run cols {(s.n_runs > 1).sum()}, "
                     f"at top limit {s.at_top_axis_limit.sum()}")
    # Fig 7a: valve-cycle signature (plateaus while the valve is off)
    s17 = R['fig7a']['s']['SD17']
    L.append('FIG 7a PULSE SIGNATURE: SD17 cooling rate per 5 s window (10 s on / 5 s off implies flat windows at 10-15, 25-30, 40-45 s ...)')
    rates = []
    for w0 in range(0, 45, 5):
        w = (s17.t_s >= w0 + 0.5) & (s17.t_s <= w0 + 4.5)
        if w.sum() > 3:
            rates.append(f"{w0}-{w0 + 5}s {np.polyfit(s17.t_s[w], s17.T_K[w], 1)[0]:+.1f}")
    L.append('  dT/dt [K/s]: ' + ', '.join(rates))
    import CoolProp.CoolProp as CP
    TS6 = CP.PropsSI('T', 'P', TABLE1[5][2] * 1e3, 'Q', 0, 'Hydrogen')
    TCD = []
    for nm, s_ in R['fig7a']['s'].items():
        TCD.append(dict(hv_case=6, grc_test='9b or 20b (unresolved)', sensor=nm, t_cd_Tsat_plus10K_s=round(tcd(s_.t_s.values, s_.T_K.values, TS6), 2),
                        Tsat_ref_K=round(TS6, 3), Tsat_pressure_basis=f"liquid saturation pressure {TABLE1[5][2]} kPa (HV2015 Table 1; no line pressure published), CoolProp 'Hydrogen'",
                        T_end_K=round(float(s_.T_K.values[-1]), 1), time_axis='HV2015 Fig 7a axis'))
    TCD = pd.DataFrame(TCD)
    L.append(f'CHILLDOWN TIME case 6 (first T < T_sat + 10 K, T_sat = {TS6:.2f} K at {TABLE1[5][2]} kPa): ' +
             ', '.join(f"{r.sensor} {r.t_cd_Tsat_plus10K_s} s" for r in TCD.itertuples()) + ' (NaN = never below T_sat + 10 K in the 100 s record)')
    R['_tcd'] = TCD
    L.append('TABLE 2 vs FIG 7a first digitized value (case 6): ' + ', '.join(
        f"{nm} {R['fig7a']['s'][nm].T_K.iloc[0]:.1f} (T2 {TABLE2[5][i + 1]})" for i, nm in enumerate(REF)) +
        '  [SD18 > 300 K is off-scale in Fig 7a]')
    # case mapping evidence
    M = []
    for k in ('fig4a', 'fig5a', 'fig6a', 'fig7a'):
        r = R[k]; case = PANELS[k]['case']
        row = dict(hv_case=case, hv_figure=k, hv_description=TABLE1[case - 1][1], hv_Psat_kPa=TABLE1[case - 1][2], hv_tank_kPa=TABLE1[case - 1][3],
                   hv_flow_kg_min=TABLE1[case - 1][4], ellis_candidates=';'.join(ELLIS[case]))
        for i, sd in enumerate(('SD17', 'SD18')):
            s = r['s'][sd]
            row[f'hv_T0_{sd}_table2_K'] = TABLE2[case - 1][2 + i]
            row[f'hv_T0_{sd}_fig_K'] = round(s.T_K.iloc[0], 1)
            row[f'hv_t100K_{sd}_s'] = round(cross_time(s.t_s.values, s.T_K.values, 100), 2)
            row[f'hv_t50K_{sd}_s'] = round(cross_time(s.t_s.values, s.T_K.values, 50), 2)
        row['hv_t50K_SD18_minus_SD17_s'] = round(row['hv_t50K_SD18_s'] - row['hv_t50K_SD17_s'], 2)
        for g in ELLIS[case]:
            try:
                df = pd.read_csv(f'{GRC}test{g}_LH2_upflow.csv', comment='#')
            except FileNotFoundError:
                row[f'grc_{g}'] = 'not digitized in grc_lh2_upflow'
                continue
            vals = []
            for sd in ('SD17', 'SD18'):
                c = df[['t_s', f'Tw_{sd}_K']].dropna()
                vals.append((c[f'Tw_{sd}_K'].iloc[0], cross_time(c.t_s.values, c[f'Tw_{sd}_K'].values, 100),
                             cross_time(c.t_s.values, c[f'Tw_{sd}_K'].values, 50)))
            row[f'grc_{g}'] = (f"T0 SD17 {vals[0][0]:.1f} SD18 {vals[1][0]:.1f} K; t100K SD17 {vals[0][1]:.2f} SD18 {vals[1][1]:.2f} s; "
                               f"t50K SD17 {vals[0][2]:.2f} SD18 {vals[1][2]:.2f} s (SD18-SD17 {vals[1][2] - vals[0][2]:.2f} s)")
        M.append(row)
    M = pd.DataFrame(M)
    # time-shift fit of each HV continuous panel (SD17+SD18, T < 300 K) against every digitized GRC test
    S = []
    for k in ('fig4a', 'fig5a', 'fig6a'):
        for g in GRC_TESTS:
            df = pd.read_csv(f'{GRC}test{g}_LH2_upflow.csv', comment='#')
            best = None
            for sh in np.round(np.arange(-5, 5.0001, 0.05), 2):
                e = []
                for sd in ('SD17', 'SD18'):
                    hs = R[k]['s'][sd]; c = df[['t_s', f'Tw_{sd}_K']].dropna()
                    tt = hs.t_s.values + sh
                    w = (tt >= c.t_s.min()) & (tt <= c.t_s.max()) & (hs.T_K.values < 300)
                    e.append(hs.T_K.values[w] - np.interp(tt[w], c.t_s, c[f'Tw_{sd}_K']))
                e = np.concatenate(e); rms = float(np.sqrt(np.mean(e ** 2)))
                if best is None or rms < best[0]:
                    best = (rms, sh, len(e), float(np.abs(e).max()))
            S.append(dict(hv_figure=k, hv_case=PANELS[k]['case'], grc_test=g, best_shift_s=best[1], rms_K=round(best[0], 2),
                          max_abs_K=round(best[3], 1), n_points=best[2], shift_at_search_bound=int(abs(best[1]) >= 5)))
    S = pd.DataFrame(S)
    L.append('TIME-SHIFT FIT (t_GRC = t_HV + shift; SD17+SD18 rms over the overlap, T < 300 K); best three per HV panel:')
    for k, g in S.groupby('hv_figure'):
        g = g.sort_values('rms_K')
        L.append(f"  {k} (case {g.hv_case.iloc[0]}): " + '; '.join(f"{r.grc_test} shift {r.best_shift_s:+.2f} s rms {r.rms_K:.2f} K" for r in g.head(3).itertuples()))
    L.append('CASE MAPPING EVIDENCE (HV2015 figure traces vs digitized GRC b tests with matching Ellis Table 1 conditions):')
    for _, row in M.iterrows():
        L.append(f"  case {row.hv_case} ({row.hv_description}, {row.hv_figure}): T0 SD17 {row.hv_T0_SD17_fig_K} (T2 {row.hv_T0_SD17_table2_K}), "
                 f"SD18 {row.hv_T0_SD18_fig_K} (T2 {row.hv_T0_SD18_table2_K}); t100K SD17 {row.hv_t100K_SD17_s} SD18 {row.hv_t100K_SD18_s} s; "
                 f"t50K SD17 {row.hv_t50K_SD17_s} SD18 {row.hv_t50K_SD18_s} s (SD18-SD17 {row.hv_t50K_SD18_minus_SD17_s} s)")
        for g in row.ellis_candidates.split(';'):
            L.append(f"      {g}: {row.get('grc_' + g, '')}")
    TCD = R.pop('_tcd')
    return R, M, S, TCD, L


HDR = """# SOURCE: Hartwig, J.W. and Vera, J., 'Numerical Modeling of the Transient Chilldown Process of a Cryogenic Propellant Transfer Line',
#   AIAA 2015-0473, AIAA SciTech 2015; NASA NTRS 20150011065 (U.S. Government work; PDF lit/raw/ntrs/20150011065.pdf).
# DATABASE ONLY: pulse case, outside the blind protocol (notes/preregistration_blind2.md).
# RIG: NASA GRC SMiRF LH2 transfer-line chilldown, VERTICAL UPFLOW, 1 g; same rig as data/grc_lh2_upflow/ (tube OD 1.27 cm, 304 SS; vacuum chamber
#   1.33e-7 kPa, cryoshroud 250 K; heaters reset line to ~250 K but initial skin T non-uniform; warm section incl. valves, orifice, piping, SG and SG housing
#   ~3.42 kg and 1.61 m (HV2015 p.3)). Silicon-diode SKIN sensors: SD16 on the valve body, SD17 and SD18 on the SS pipe, SD19 on the Pyrex sight glass (SG).
#   Positions: see data/grc_lh2_upflow/README.md (SD17 0.371 m, SD18 1.286 m, SD19 2.064 m from the Sakowski Table 2 'inlet'); not given in HV2015.
"""


def write(R, M, S, TCD, L):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    r = R['fig7a']
    raw = pd.concat([s.assign(sensor=nm) for nm, s in r['s'].items()])
    raw = raw[['sensor', 'x_px', 't_s', 'T_K', 'T_min_in_column_K', 'T_max_in_column_K', 'n_px', 'n_runs', 'at_top_axis_limit']]
    meth = (f"# DIGITIZATION: analysis/digitize_hartwig_vera2015.py; Fig 7a raster lit/raw/hartwig_vera2015_figs/p10_0.png (lossless PNG as embedded);\n"
            f"#   tick calibration (max resid {r['ey']:.2g} K, {r['ex']:.2g} s); resolution {r['dT']:.3f} K/px, {r['dt']:.3f} s/px; CIELAB blend-family colour separation;\n"
            f"#   per-column envelope midpoint. See data/hartwig_vera2015/README.md.\n")
    case = ("# TEST: HV2015 Table 1 case 6, '10/5 Pulse': inlet valve cycled 10 s on / 5 s off (DC = 0.667, Eq. 1), repeated until steady state; exit valve open;\n"
            "#   liquid saturation pressure 103.42 kPa (20.3 K), total tank pressure 206.84 kPa (He-pressurized), flow rate 0.50 kg/min (Table 1; nominal, GFSSP input).\n"
            "#   Table 2 initial skin T: SD16 230.2, SD17 251.1, SD18 338.3, SD19 270.4 K. GRC test: 9b or 20b (unresolved); see README.\n"
            "#   Valve phase: not stated; the SD17/SD18 plateaus at ~10-15, 25-30, 40-45 s suggest valve opening at t = 0 (on 0-10 s, off 10-15 s, ...).\n")
    with open(OUT + 'fig7a_raw_columns.csv', 'w') as fh:
        fh.write(HDR + case + meth + "# RAW: one row per image column per sensor; T_K = envelope midpoint; at_top_axis_limit = curve at the 300 K frame (off-scale, censored).\n")
        raw.round(3).to_csv(fh, index=False)
    tg = np.round(np.arange(0.0, 100.0001, 0.2), 2)
    out = pd.DataFrame({'t_s': tg})
    for nm, s in r['s'].items():
        t = s.t_s.values
        v = np.where((tg >= t.min()) & (tg <= t.max()), np.interp(tg, t, s.T_K.values), np.nan)
        near = np.array([np.abs(t - x).min() for x in tg]); idx = np.array([np.abs(t - x).argmin() for x in tg])
        clip = s.at_top_axis_limit.values[idx] == 1
        flag = np.where(clip, 3, np.where(near > 3 * r['dt'], 2, 0))
        v = np.where(clip, np.nan, v)
        out[f'Tw_{nm}_K'] = v; out[f'Tw_{nm}_flag'] = np.where(np.isfinite(v) | clip, flag, -1)
    with open(OUT + 'HV2015_case6_pulse10on5off_LH2_upflow.csv', 'w') as fh:
        fh.write(HDR + case + meth + "# COLUMNS: t_s [s, figure time axis]; Tw_SDxx_K [K] skin T (SD16 valve body; SD17, SD18 SS pipe; SD19 Pyrex SG);\n"
                 "#   Tw_SDxx_flag: 0 = curve pixels within 3 columns; 2 = interpolated across a gap (curve hidden under another, e.g. SD17/SD18 overlap on the ~25 K plateau);\n"
                 "#   3 = off-scale above 300 K in Fig 7a (value NaN; Table 2 gives SD18 = 338.3 K at t = 0); -1 = outside plotted span.\n"
                 "#   No mass-flow or pressure history is plotted for this case.\n")
        out.round(3).to_csv(fh, index=False)
    t1 = pd.DataFrame(TABLE1, columns=['hv_case', 'flow_description', 'liquid_saturation_pressure_kPa', 'total_tank_pressure_kPa', 'flow_rate_kg_min'])
    t1['flow_rate_kg_s'] = (t1.flow_rate_kg_min / 60).round(5)
    t1['valve_on_s'] = [np.nan] * 5 + [10, 10]; t1['valve_off_s'] = [np.nan] * 5 + [5, 10]
    t1['duty_cycle'] = (t1.valve_on_s / (t1.valve_on_s + t1.valve_off_s)).round(3)
    t1['Tsat_K_text'] = [20.3, 20.3, 21.5, 22.9, 24.2, 20.3, 20.3]
    t1['plotted_experimental_figure'] = ['Fig 4a', 'Fig 5a', '', '', 'Fig 6a', 'Fig 7a', '']
    t1['ellis2027_candidate_tests'] = [';'.join(ELLIS[c]) for c in t1.hv_case]
    with open(OUT + 'hv2015_table1_cases.csv', 'w') as fh:
        fh.write(HDR + "# Table 1 'GFSSP Test Cases' (p.6), verbatim: Case, Flow Description, Liquid Saturation Pressure [kPa], Total Tank Pressure [kPa], Flow Rate [kg/min].\n"
                 "#   Added: flow_rate_kg_s = kg/min / 60; valve on/off from the 'a/b Pulse' notation (text p.6: '10/5 pulse ... on for 10 seconds and off for 5');\n"
                 "#   Tsat_K_text = saturation temperatures listed in the text (20.3, 21.5, 22.9, 24.2 K; note Ellis 2027 gives 21.4 K for 137.9 kPa);\n"
                 "#   ellis2027_candidate_tests = GRC tests in Ellis 2027 Table 1 with the same tank P / Psat / method / (MED/HIGH) flow and valve timing.\n"
                 "#   The flow rates are described as 'the corresponding flow rate for medium and high flow legs' (nominal model inputs, not measured histories).\n")
        t1.to_csv(fh, index=False)
    t2 = pd.DataFrame(TABLE2, columns=['hv_case', 'T0_SD16_K', 'T0_SD17_K', 'T0_SD18_K', 'T0_SD19_K'])
    with open(OUT + 'hv2015_table2_initial_T.csv', 'w') as fh:
        fh.write(HDR + "# Table 2 'Initial Conditions at Various Skin Temperature Sensors' (p.6), verbatim [K]. SD18 = 355.5 K (case 1) and 338.3 K (case 6) are as printed;\n"
                 "#   Fig 4a starts SD18 at ~350 K and Fig 7a has SD18 off-scale (> 300 K) at t = 0, so these are not typos.\n")
        t2.to_csv(fh, index=False)
    with open(OUT + 'case_mapping_evidence.csv', 'w') as fh:
        fh.write(HDR + "# HV2015 'Experimental Data' panels vs digitized GRC tests (data/grc_lh2_upflow) with matching Ellis 2027 Table 1 conditions.\n"
                 "#   hv_T0_*_fig_K = first digitized value; hv_t100K_*, hv_t50K_* = first crossing of 100 K / 50 K (same rule applied to the GRC CSVs).\n"
                 "#   Time origins of the two sources may differ; differences SD18-SD17 are origin-free. See README.\n")
        M.to_csv(fh, index=False)
    with open(OUT + 'chilldown_times.csv', 'w') as fh:
        fh.write(HDR + case + meth + "# t_cd_Tsat_plus10K_s = database/paper definition (chilldown-db-package/scoring/score.py): first time the skin T falls below\n"
                 "#   T_sat + 10 K (linear interpolation on the image columns). T_sat from the pressure in Tsat_pressure_basis. NaN = never reached in 0-100 s.\n"
                 "#   SD17 re-warms after its first dip (valve-off periods), so t_cd marks the FIRST dip, not the final settling.\n")
        TCD.to_csv(fh, index=False)
    with open(OUT + 'case_mapping_shift_fit.csv', 'w') as fh:
        fh.write(HDR + "# Each HV2015 continuous 'Experimental Data' panel (SD17 + SD18, T < 300 K) shifted in time against every digitized GRC test in\n"
                 "#   data/grc_lh2_upflow (t_GRC = t_HV + best_shift_s, searched -5..+5 s in 0.05 s); rms/max of the temperature difference over the overlap.\n"
                 "#   shift_at_search_bound = 1 means no interior minimum (no match). Used only to identify tests; no HV continuous series is written.\n")
        S.to_csv(fh, index=False)
    with open(OUT + 'digitization_report.txt', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    col = {'SD16': 'k', 'SD17': 'c', 'SD18': 'm', 'SD19': 'y'}
    fig, axs = plt.subplots(2, 2, figsize=(16, 14), dpi=70)
    for x, k in zip(axs.flat, ('fig7a', 'fig4a', 'fig5a', 'fig6a')):
        rr = R[k]; X0, X1, Y0, Y1 = PANELS[k]['fr']
        x.imshow(rr['a'][Y0 - 10:Y1 + 10, X0 - 10:X1 + 10], extent=(X0 - 10, X1 + 10, Y1 + 10, Y0 - 10))
        for nm, s in rr['s'].items():
            x.plot(s.x_px, (s.T_K - rr['py'][1]) / rr['py'][0], '.', ms=1.5, color=col[nm], label=f'{nm} digitized')
        for kk in PANELS[k]['yt']:
            x.plot([X0, X0 + 8], [kk, kk], 'b-', lw=1)
        for kk in PANELS[k]['xt']:
            x.plot([kk, kk], [Y1 - 8, Y1], 'b-', lw=1)
        lx0, lx1, ly0, ly1 = PANELS[k]['leg']
        x.add_patch(plt.Rectangle((lx0, ly0), lx1 - lx0, ly1 - ly0, fill=False, ec='orange'))
        x.set_title(f"{k} (HV2015 case {PANELS[k]['case']}){' - mapping metrics only' if k != 'fig7a' else ''}", fontsize=10); x.legend(fontsize=7, loc='center right')
    plt.tight_layout(); plt.savefig(OUT + 'qc_overlay.png'); plt.close()


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    R, M, S, TCD, L = run()
    print('\n'.join(L))
    if mode == 'write':
        write(R, M, S, TCD, L)
