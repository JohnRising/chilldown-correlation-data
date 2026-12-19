"""Numbers, tables and figures of the paper (closure c16f) from the stored runs. No simulation.

  cd chilldown-lowg && .venv050/bin/python analysis/paper_c16.py [numbers] [tables] [figs]

Inputs (git-ignored; produced by `python -m ofchill.devset run`, scripts analysis/redesign/run_paper16*.sh):
  results_v050/<tag>/index.json + results_v050/_cache/<hash>.{json,npz} at res 'devH' (UF: model horizon 1.3 x record;
  KAIST: 1.3 x record; GRC-H2 smoothed flow: 1.3 x record; other sets as res 'dev'):
    c16f            'c16n3:C_r=0.28,K0=10'
    C_r grid        'c16n3:C_r=0.26..0.30,K0=10' (fitting set)
    ablations       c16f + floorT=1 | chf=katto | grav=1 | grav=1,strat=1 | n_vp0=0,n_vp1=0; c15f = 'c15:C_r=0.28'
                    (no non-equilibrium)
    published       miropolskii, db_vapor, darrHartwig, jin2019
Scoring: ofchill.devscore (LH2 wall readings below 30 K are not scored).  One score per data set over all its cases.
Outputs:
  results_v050/paper16/*.md|csv   every number quoted in the paper
  paper/figures/*.pdf|png        figures; paper/tables/*.tex table rows
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ.setdefault("OFCHILL_RESULTS", "results_v050")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import CoolProp.CoolProp as CP  # noqa: E402

from ofchill import devset as DS  # noqa: E402
from ofchill import devscore as S  # noqa: E402
from ofchill.runner import wall_cp  # noqa: E402

OUT = ROOT / os.environ["OFCHILL_RESULTS"] / "paper16"
FIG = ROOT / "paper" / "figures"
TAB = ROOT / "paper" / "tables"
# Opt-in, for review runs: OFCHILL_PAPER_OUT=<dir> writes numbers, tables and figures to <dir>/{numbers,tables,figures}
# instead of $OFCHILL_RESULTS/paper16 and paper/. The low-g tests are scored with the window rule (ofchill.lowg_score,
# notes/lowg_window.md); OFCHILL_LOWG_WINDOW=0 scores the whole records.
if os.environ.get("OFCHILL_PAPER_OUT"):
    _o = Path(os.environ["OFCHILL_PAPER_OUT"])
    OUT, FIG, TAB = _o / "numbers", _o / "figures", _o / "tables"
LOWG_WINDOW = os.environ.get("OFCHILL_LOWG_WINDOW", "1") != "0"
RES = "devH"
C16 = "c16n3:C_r=0.28,K0=10"
FIT = ["UF", "F2", "Darr", "KAIST"]
PRED = ["GRC-H2sm", "GRC-CH4O2", "NBS-LH2", "NBS-LH2sub", "NBS-LN2"]
SETS = ["uf", "f2", "darr", "kaist", "nbs", "ch4o2", "grch2sm"]
NAMES = {"UF": "UF low $g$", "F2": "F2, 0.05\\,g", "Darr": "UF 1\\,g upflow", "KAIST": "KAIST",
         "GRC-H2sm": "GRC LH$_2$", "GRC-H2": "GRC LH$_2$", "GRC-CH4O2": "GRC LCH$_4$ test 10",
         "NBS-LH2": "NBS LH$_2$ sat.", "NBS-LH2sub": "NBS LH$_2$ subc.", "NBS-LN2": "NBS LN$_2$"}
PNAMES = {k: v.replace("\\,", " ") for k, v in NAMES.items()}
CMP = [("miropolskii", "Miropolskii (GFSSP)"), ("db_vapor", "vapor DB, full $G$"),
       ("darrHartwig", "Darr--Hartwig"), ("jin2019", "Jin (2019)")]
GRID = [f"c16n3:C_r={c},K0=10" for c in ("0.26", "0.27", "0.28", "0.29", "0.30")]
ABL = [(C16, "this correlation", 1),
       ("c15:C_r=0.28", "without non-equilibrium", 1),
       (C16 + ",n_vp0=0,n_vp1=0", "without property ratio factor (vapor nodes)", 1),
       (C16 + ",floorT=1", "property ratio factor also on dispersed flow", 1),
       (C16 + ",chf=katto", "Katto--Ohno CHF with heated length", 1),
       (C16 + ",grav=1", "horizontal Bromley term, full perimeter", 1),
       (C16 + ",grav=1,strat=1", "stratified wetted fraction + Bromley", 1)]
W2 = 7.0
STC = ["#0072B2", "#D55E00", "#009E73", "#CC79A7"]

# wall geometry for the wall enthalpy (inner D, outer D, material, density); sources: data READMEs
WALL = {"UF": (0.01168, 0.0127, "stainless-steel-304", 8027.0), "F2": (0.01168, 0.0127, "stainless-steel-304", 8027.0),
        "Darr": (0.01168, 0.0127, "stainless-steel-304", 8027.0),
        "NBS-LH2": (0.015875, 0.01905, "ofhc-copper", 8960.0), "NBS-LH2sub": (0.015875, 0.01905, "ofhc-copper", 8960.0),
        "NBS-LN2": (0.015875, 0.01905, "ofhc-copper", 8960.0), "KAIST": (0.0102, 0.0127, "stainless-steel-304", 8000.0),
        "GRC-H2sm": (0.01021, 0.0127, "stainless-steel-304", 8030.0),
        "GRC-CH4O2": (0.0221, 0.0254, "stainless-steel-304", 8000.0)}

_CASES = {}


def cases(sets=tuple(SETS)):
    key = tuple(sets)
    if key not in _CASES:
        _CASES[key] = [c for s in sets for c in DS.SETS[s]()]
    return _CASES[key]


def load(variant, sets=tuple(SETS), res=RES):
    if LOWG_WINDOW:
        from ofchill.lowg_score import collect as wcollect
        st, runs, arrs = wcollect(variant, res, cases(sets))
    else:
        st, runs, arrs = DS.collect(variant, res, cases(sets))
    if not st.empty:
        st["tier"] = 1          # one score per data set over all its cases (no tiers in the paper)
    return st, runs, arrs


def agg(st):
    if st.empty:
        return pd.DataFrame()
    a = S.aggregate(st)
    return a[~a.dataset.str.startswith("TIER")].set_index("dataset")


def fmt(x, nd=1, pct=False):
    if x is None or not np.isfinite(x):
        return "--"
    return f"{100 * x:.{nd}f}" if pct else f"{x:.{nd}f}"


# ============================================================================ numbers
def tcd_stats(st):
    s = st[st.tcd_scored & st.tcd_d.notna()]
    rows = []
    for name, ds in (("fitting set", FIT), ("prediction set", PRED), ("all", FIT + PRED)):
        g = s[s.dataset.isin(ds)]
        hit = g[g.outcome == "hit"]
        e = hit.tcd_err_rel.abs()
        rows.append(dict(subset=name, complete_in_data=len(g), hit=len(hit), miss=int((g.outcome == "miss").sum()),
                         within10=int((e <= 0.10).sum()), within25=int((e <= 0.25).sum()),
                         median_abs=float(e.median())))
    fl = st[st.tcd_scored & (st.outcome == "false")]
    return pd.DataFrame(rows), fl[["dataset", "case", "station"]]


def grch2_table(st):
    """per test: station RMS (>= 30 K), t_cd data/model per station, SD18 - SD17 gap."""
    rows = []
    g = st[st.dataset == "GRC-H2sm"]
    for case, gc in g.groupby("case", sort=False):
        r = {s_.station: s_ for s_ in gc.itertuples()}
        a, b = r.get("SD17"), r.get("SD18")
        rows.append(dict(test=case, rms_SD17=a.rms_K, rms_SD18=b.rms_K, rms_mean=float(np.mean([a.rms_K, b.rms_K])),
                         tcd17_d=a.tcd_d, tcd17_m=a.tcd_m, tcd18_d=b.tcd_d, tcd18_m=b.tcd_m,
                         err17=a.tcd_err_s, err18=b.tcd_err_s,
                         gap_d=(b.tcd_d - a.tcd_d) if (a.tcd_d and b.tcd_d) else np.nan,
                         gap_m=(b.tcd_m - a.tcd_m) if (a.tcd_m is not None and b.tcd_m is not None) else np.nan,
                         whole_err=(max(b.tcd_m, a.tcd_m) / max(b.tcd_d, a.tcd_d) - 1)))
    d = pd.DataFrame(rows)
    order = {t: i for i, t in enumerate(["1b", "3b", "6b", "7b", "8b", "12b", "15b", "16b"])}
    return d.sort_values("test", key=lambda s: s.map(order)).reset_index(drop=True)


def front_speeds(cs, arrs):
    """UF tests 6-10: model and data 130 K crossing at the two stations and the delay between them."""
    from ofchill.data import load_uf_case
    rows = []
    for c in cs:
        if c.dataset != "UF" or int(c.case_id[1:]) < 6 or c.key not in arrs:
            continue
        a = arrs[c.key]
        d = load_uf_case(int(c.case_id[1:]))
        tm = [S.cross(a["t"], S.model_at(a, z), 130.0) for z in (0.149, 0.401)]
        td = [S.cross(d.t, d.station_mean(s_), 130.0) for s_ in ("up", "dn")]
        if LOWG_WINDOW:     # data crossings after the end of low g are not low-g data
            from ofchill.lowg_window import window_end
            tw = window_end("UF", c.case_id)
            td = [x if (x is not None and x <= tw) else None for x in td]
        rows.append(dict(test=c.case_id, t130_up_d=td[0], t130_dn_d=td[1], t130_up_m=tm[0], t130_dn_m=tm[1],
                         delay_d=(td[1] - td[0]) if None not in td else np.nan,
                         delay_m=(tm[1] - tm[0]) if None not in tm else np.nan))
    return pd.DataFrame(rows)


def S_ratio(fluid, P, Tw0):
    hl = CP.PropsSI("H", "P", P, "Q", 0, fluid)
    hv = CP.PropsSI("H", "P", P, "Q", 1, fluid)
    return (CP.PropsSI("H", "P", P, "T", Tw0, fluid) - hv) / (hv - hl), hv - hl


def phi_rows(cs, arrs, st):
    rows = []
    for c in cs:
        if c.key not in arrs or c.dataset not in WALL:
            continue
        a = arrs[c.key]
        D, OD, mat, rho = WALL[c.dataset]
        x = np.asarray(a["wall_x"])
        L = float(x[-1] - x[0])
        P = float(c.ctx.P_ref)
        Ts = CP.PropsSI("T", "P", P, "Q", 0, c.fluid)
        T0 = np.asarray(a["wall_T"])[:, 0]
        N = len(x) - 1
        w = np.where((np.arange(N + 1) == 0) | (np.arange(N + 1) == N), 0.5, 1.0)
        m_node = rho * np.pi / 4 * (OD**2 - D**2) * L / N * w
        E = 0.0
        for m, T in zip(m_node, T0):
            Tg = np.linspace(Ts, max(T, Ts + 1e-3), 400)
            E += m * np.trapezoid(wall_cp(mat, Tg), Tg)
        s = st[(st.dataset == c.dataset) & (st.case == c.case_id) & st.tcd_scored]
        complete = bool(len(s)) and s.tcd_d.notna().all()
        t_end = float(s.tcd_d.max()) if complete else float(min(s.t_end_data.max(), a["t"][-1]))
        t = np.asarray(a["t"])
        k = t <= t_end
        m = float(np.trapezoid(np.asarray(a["mdot_in"])[k], t[k]))
        Sv, hfg = S_ratio(c.fluid, P, float(np.mean(T0)))
        loc = st[(st.dataset == c.dataset) & (st.case == c.case_id) & st.scored]
        rows.append(dict(dataset=c.dataset, case=c.case_id, fluid=c.fluid, L_m=L, LD=L / D, P_kPa=P / 1e3,
                         Tw0=float(np.mean(T0)), t_end=t_end, completed=complete, Phi=m * hfg / E, S=Sv,
                         mean_rms_K=float(loc.rms_K.mean()) if len(loc) else np.nan))
    return pd.DataFrame(rows)


def lodo(grid_ag):
    """grid_ag: {variant: aggregate over the fitting set}; held-out J at the C_r chosen by the other sets."""
    J = pd.DataFrame({v: a.J for v, a in grid_ag.items()}).loc[FIT]
    out = []
    for ds in FIT:
        best = J.drop(index=ds).mean().idxmin()
        out.append(dict(held_out=ds, chosen=best.split("C_r=")[1].split(",")[0], J_held=J.loc[ds, best]))
    return J, pd.DataFrame(out)


def numbers():
    OUT.mkdir(parents=True, exist_ok=True)
    st, runs, arrs = load(C16)
    bad = runs[runs.status != "ok"]
    ag = agg(st)
    txt = ["# Numbers for the paper (analysis/paper_c16.py); c16f = `c16n3:C_r=0.28,K0=10`, res devH", ""]
    if len(bad):
        txt += ["## RUNS NOT OK", "", bad[["run", "status", "error"]].to_markdown(index=False), ""]
    cols = ["n_cases", "n_local", "rms_mean", "bias_mean", "n_whole", "tcd_whole_MARE", "tcd_whole_bias",
            "tcd_st_MARE", "tq_MAE_s", "knee_MAE_K", "misses", "false", "J"]
    txt += ["## c16f per data set", "", ag.loc[[d for d in FIT + PRED if d in ag.index], cols].to_markdown(floatfmt=".4g"), ""]
    txt += [f"fitting-set mean J {ag.loc[FIT].J.mean():.3f}; prediction-set mean J {ag.loc[[d for d in PRED if d in ag.index]].J.mean():.3f}", ""]
    st.to_csv(OUT / "stations_c16f.csv", index=False, float_format="%.10g")
    ag.to_csv(OUT / "summary_c16f.csv", float_format="%.10g")
    t, fl = tcd_stats(st)
    txt += ["## station t_cd (stations that complete in the data)", "", t.to_markdown(index=False, floatfmt=".3g"), "",
            "false completions:", "", fl.to_markdown(index=False), ""]
    per = []
    for ds, g in st[st.tcd_scored].groupby("dataset"):
        e = g[g.outcome == "hit"].tcd_err_rel
        per.append(dict(dataset=ds, n=int(g.tcd_d.notna().sum()), hits=int((g.outcome == "hit").sum()),
                        within10=int((e.abs() <= 0.1).sum()), mean_signed=float(e.mean()), min=float(e.min()),
                        max=float(e.max())))
    txt += ["## station t_cd error per data set", "", pd.DataFrame(per).to_markdown(index=False, floatfmt=".3g"), ""]
    # per station for KAIST and the prediction sets
    sel = st[st.dataset.isin(["KAIST", "GRC-CH4O2", "NBS-LH2", "NBS-LH2sub", "NBS-LN2", "F2", "Darr"])]
    txt += ["## stations (KAIST, F2, Darr, prediction sets except GRC-H2)", "",
            sel[["dataset", "case", "station", "z", "rms_K", "bias_K", "tcd_d", "tcd_m", "tcd_err_rel", "outcome",
                 "tq_d", "tq_m", "Tknee_d", "Tknee_m"]].to_markdown(index=False, floatfmt=".4g"), ""]
    # UF per station
    uf = st[st.dataset == "UF"]
    txt += ["## UF stations", "", uf[["case", "station", "rms_K", "bias_K", "tcd_d", "tcd_m", "outcome", "Tknee_d",
                                      "Tknee_m"]].to_markdown(index=False, floatfmt=".4g"), ""]
    # UF quench front (130 K crossings), NBS LN2 station RMS (not scored)
    fr = front_speeds(cases(("uf",)), arrs)
    nb = st[st.dataset == "NBS-LN2"]
    txt += ["## UF quench front (130 K crossings; stations 0.252 m apart)", "", fr.to_markdown(index=False, floatfmt=".3g"),
            "", f"NBS LN2 mean station RMS, all 12 stations (not scored): {nb.rms_K.mean():.1f} K", ""]
    reg = ROOT / os.environ["OFCHILL_RESULTS"] / DS.tag_of(C16) / "regimes_devH.csv"
    if reg.exists():
        r = pd.read_csv(reg)
        q = r.drop(columns=["case"]).groupby("dataset", sort=False).mean()
        txt += ["## share of heat removed by regime (analysis/dev_regimes.py, c16f devH)", "",
                q[[c for c in q.columns if c.startswith("q_")] + ["h_check"]].to_markdown(floatfmt=".3f"), ""]
    # GRC-H2 smoothed BC
    gt = grch2_table(st)
    gt.to_csv(OUT / "grch2_smoothed.csv", index=False, float_format="%.4g")
    txt += ["## GRC-H2, smoothed flow BC (RMS over wall readings >= 30 K)", "", gt.to_markdown(index=False, floatfmt=".3g"),
            "", f"mean station RMS {gt.rms_mean.mean():.2f} K; mean |t_cd err| SD17 {gt.err17.abs().mean():.2f} s, "
            f"SD18 {gt.err18.abs().mean():.2f} s; signed SD17 {gt.err17.mean():.2f} s, SD18 {gt.err18.mean():.2f} s; "
            f"gap model {gt.gap_m.min():.2f}..{gt.gap_m.max():.2f} s (mean {gt.gap_m.mean():.2f}), data "
            f"{gt.gap_d.min():.2f}..{gt.gap_d.max():.2f} s (mean {gt.gap_d.mean():.2f}); whole-line t_cd MARE "
            f"{gt.whole_err.abs().mean():.3f} (signed {gt.whole_err.mean():.3f})", ""]
    # GRC-H2 BC alternatives (same closure): constant Re-derived flow, measured (unsmoothed) 3b flow
    sp, _, _ = load(C16, ("grch2",), "dev")
    if not sp.empty:
        sp.to_csv(OUT / "stations_c16f_grch2_primary.csv", index=False, float_format="%.5g")
        a2 = agg(sp)
        b = sp[sp.case != "3b"]
        b3 = sp[sp.case == "3b"]
        gap = lambda g: float(g[g.station == "SD18"].tcd_m.iloc[0] - g[g.station == "SD17"].tcd_m.iloc[0])  # noqa: E731
        txt += ["## GRC-H2 with the constant Re-derived flow (7 tests) and the measured 3b flow (res dev, same scoring)", "",
                f"constant Re flow, 7 tests: mean station RMS {b.rms_K.mean():.2f} K, whole-line t_cd MARE "
                f"{np.mean([abs(max(g.tcd_m) / max(g.tcd_d) - 1) for _, g in b.groupby('case')]):.3f}; "
                f"gaps {[round(gap(g), 2) for _, g in b.groupby('case')]}",
                f"measured 3b flow: RMS SD17 {b3[b3.station == 'SD17'].rms_K.iloc[0]:.2f}, SD18 "
                f"{b3[b3.station == 'SD18'].rms_K.iloc[0]:.2f} K; t_cd model {list(b3.tcd_m.round(2))} data "
                f"{list(b3.tcd_d.round(2))}; gap {gap(b3):.2f} s", ""]
        del a2
    # S and Phi
    ph = phi_rows(cases(), arrs, st)
    ph.to_csv(OUT / "phi.csv", index=False, float_format="%.4g")
    txt += ["## S and Phi (delivered mass up to the measured whole-line t_cd, or the end of the record)", "",
            ph.groupby("dataset")[["S", "Phi", "LD", "mean_rms_K"]].agg(["min", "max"]).to_markdown(floatfmt=".3g"), ""]
    # LODO on C_r
    gag = {}
    for v in GRID:
        s_, _, _ = load(v, ("uf", "f2", "darr", "kaist"))
        gag[v] = agg(s_)
    J, lo = lodo(gag)
    J.columns = [c.split("C_r=")[1].split(",")[0] for c in J.columns]
    rms = pd.DataFrame({v.split("C_r=")[1].split(",")[0]: a.rms_mean for v, a in gag.items()}).loc[FIT]
    tcd = pd.DataFrame({v.split("C_r=")[1].split(",")[0]: a.tcd_whole_MARE for v, a in gag.items()}).loc[FIT]
    txt += ["## C_r grid on the fitting set (J; rms; t_cd MARE)", "", J.to_markdown(floatfmt=".3f"), "",
            "mean J: " + ", ".join(f"{k} {v:.3f}" for k, v in J.mean().items()), "", rms.to_markdown(floatfmt=".1f"), "",
            tcd.to_markdown(floatfmt=".3f"), "", "LODO:", "", lo.to_markdown(index=False, floatfmt=".3f"),
            f"LODO mean J {lo.J_held.mean():.3f}", ""]
    J.to_csv(OUT / "grid_J.csv", float_format="%.4f")
    rms.to_csv(OUT / "grid_rms.csv", float_format="%.4f")
    tcd.to_csv(OUT / "grid_tcd.csv", float_format="%.4f")
    # ablations and published closures
    rows = []
    for v, lab, k in ABL + [(v, l_, 0) for v, l_ in CMP]:
        s_, r_, _ = load(v)
        a_ = agg(s_)
        nok = int((r_.status == "ok").sum())
        for ds in FIT + PRED:
            if ds in a_.index:
                r = a_.loc[ds]
                rows.append(dict(variant=v, label=lab, dataset=ds, n_ok=nok, rms=r.rms_mean, tcd=r.tcd_whole_MARE,
                                 tcd_bias=r.tcd_whole_bias, J=r.J, misses=r.misses, false=r.false, n_cases=r.n_cases))
    cm = pd.DataFrame(rows)
    cm.to_csv(OUT / "compare.csv", index=False, float_format="%.5g")
    for key in ("J", "rms", "tcd", "misses", "n_cases"):
        pv = cm.pivot_table(index="dataset", columns="label", values=key, aggfunc="first")
        pv = pv.reindex([d for d in FIT + PRED if d in pv.index])
        txt += [f"## {key} (ablations and published closures)", "", pv.T.to_markdown(floatfmt=".3g"), ""]
    # GRC-H2 station order with every closure run on the smoothed BC
    go = []
    for v, lab, *_ in ABL + [(v, l_) for v, l_ in CMP]:
        s_, _, _ = load(v, ("grch2sm",))
        if s_.empty:
            continue
        g_ = grch2_table(s_)
        go.append(dict(label=lab, n=len(g_), gap_min=g_.gap_m.min(), gap_max=g_.gap_m.max(), gap_mean=g_.gap_m.mean(),
                       n_positive=int((g_.gap_m > 0).sum()), rms=g_.rms_mean.mean()))
    txt += ["## GRC-H2 SD18 - SD17 gap with every closure (smoothed BC; data 1.57..3.95 s)", "",
            pd.DataFrame(go).to_markdown(index=False, floatfmt=".2f"), ""]
    m = cm.groupby("label").apply(lambda g: pd.Series(dict(
        n_fit=g.dataset.isin(FIT).sum(), J_fit=g[g.dataset.isin(FIT)].J.mean(),
        n_pred=g.dataset.isin(PRED).sum(), J_pred=g[g.dataset.isin(PRED)].J.mean())), include_groups=False)
    txt += ["## mean J (n: data sets available)", "", m.to_markdown(floatfmt=".3f"), ""]
    (OUT / "numbers.md").write_text("\n".join(txt) + "\n")
    print("\n".join(txt))


# ============================================================================ LaTeX tables
B2 = ROOT / os.environ.get("OFCHILL_BLIND2_OUT", "notes/blind_results2_v052") / "window"
B2NAMES = {"UF-2017": "UF tube 2017", "NBS-LEN": "NBS line, shortened", "NBS9": "NBS LH$_2$ 7.6\\,atm"}


def blind2_rows():
    """Table 3 rows of the second prediction set (blind set 2 under the low-g window rule; ofchill.blind2,
    ofchill.lowg_score): mean station RMS, whole-line t_cd MARE (UF-2017: no measured t_cd inside the window)."""
    st = pd.read_csv(B2 / "stations.csv")
    wh = pd.read_csv(B2 / "whole_section.csv")
    L = []
    for i, ds in enumerate(B2NAMES):
        s_, w_ = st[st.set == ds], wh[wh.set == ds]
        rms = s_.rms_K.mean() if s_.rms_K.notna().any() else np.nan
        e = w_.err.abs().mean() if w_.err.notna().any() else np.nan
        L.append(" & ".join(["Prediction 2" if i == 0 else "", B2NAMES[ds], str(w_.test.nunique()), str(len(s_)),
                             fmt(rms), fmt(e, 1, True)] + [""] * len(CMP)) + r" \\")
    return L


def tables():
    TAB.mkdir(parents=True, exist_ok=True)
    ag = pd.read_csv(OUT / "summary_c16f.csv").set_index("dataset")
    cm = pd.read_csv(OUT / "compare.csv")
    ncase = {"UF": (10, 20), "F2": (1, 1), "Darr": (2, 4), "KAIST": (9, 21), "GRC-H2sm": (8, 16),
             "GRC-CH4O2": (1, 2), "NBS-LH2": (1, 4), "NBS-LH2sub": (5, 20), "NBS-LN2": (3, 12)}

    def cell(v, ds):
        r = cm[(cm.variant == v) & (cm.dataset == ds)]
        if r.empty or not np.isfinite(r.tcd.iloc[0]):
            return ""
        r = r.iloc[0]
        if r.misses > 0 and r.tcd >= 0.9995:
            return f"m$^{{{int(r.misses)}}}$"
        return f"{100 * r.tcd:.0f}" + (f"\\,m$^{{{int(r.misses)}}}$" if r.misses > 0 else "")

    L = []
    for role, dss in (("Fitting", FIT), ("Prediction", PRED)):
        for i, ds in enumerate(dss):
            r = ag.loc[ds]
            nt, ns = ncase[ds]
            L.append(" & ".join([role if i == 0 else "", NAMES[ds], str(nt), str(ns), fmt(r.rms_mean),
                                 fmt(r.tcd_whole_MARE, 1, True)] + [cell(v, ds) for v, _ in CMP]) + r" \\")
        L.append(" & ".join(["", r"\emph{mean}", "", "", fmt(ag.loc[dss].rms_mean.mean()),
                             fmt(ag.loc[dss].tcd_whole_MARE.mean(), 1, True)]
                            + [""] * len(CMP)) + r" \\")
        if role == "Fitting":
            L.append(r"\addlinespace")
    L.append(r"\addlinespace")
    L += blind2_rows()
    L.append(r"\bottomrule")
    (TAB / "T_results.tex").write_text("\n".join(L) + "\n")
    # model selection: J per data set for the ablations
    A = []
    base = cm[cm.variant == C16].set_index("dataset").J
    for v, lab, _k in ABL:
        g = cm[cm.variant == v].set_index("dataset")
        J_ = g.J.copy()
        cells = []
        for ds in FIT + PRED:
            if ds in g.index:
                cells.append(fmt(g.J[ds], 2))
            elif "grav=1" in v and ds in ("UF", "Darr", "GRC-H2sm"):   # term inactive (low g / vertical)
                cells.append("(" + fmt(base[ds], 2) + ")")
                J_[ds] = base[ds]
            else:
                cells.append("")
        jf = J_.reindex(FIT)
        jp = J_.reindex(PRED)
        A.append(" & ".join([lab if v != C16 else r"\textbf{this correlation}"] + cells
                            + [fmt(jf.mean(), 2) if jf.notna().all() else "", fmt(jp.mean(), 2) if jp.notna().all() else ""])
                 + r" \\")
    A.append(r"\bottomrule")
    (TAB / "T_pars.tex").write_text("\n".join(A) + "\n")
    # GRC-H2 per test
    gt = pd.read_csv(OUT / "grch2_smoothed.csv")
    G = []
    for r in gt.itertuples():
        G.append(" & ".join([r.test, fmt(r.rms_SD17), fmt(r.rms_SD18), fmt(r.tcd17_d), fmt(r.tcd17_m), fmt(r.tcd18_d),
                             fmt(r.tcd18_m), fmt(r.gap_d), fmt(r.gap_m)]) + r" \\")
    G.append(r"\midrule")
    G.append(" & ".join(["mean", fmt(gt.rms_SD17.mean()), fmt(gt.rms_SD18.mean()), "", "", "", "", fmt(gt.gap_d.mean()),
                         fmt(gt.gap_m.mean())]) + r" \\")
    G.append(r"\bottomrule")
    (TAB / "T_grch2.tex").write_text("\n".join(G) + "\n")
    # supplement: per-station table (c16f)
    st = pd.read_csv(OUT / "stations_c16f.csv")
    order = FIT + PRED
    m = st[st.scored | st.tcd_scored].copy()
    m["o"] = m.dataset.map({d: i for i, d in enumerate(order)})
    m["n"] = m["case"].str.extract(r"(\d+)")[0].astype(float)
    m = m.sort_values(["o", "n", "case", "z"], kind="stable")
    sn = {"UF": "UF", "F2": "F2", "Darr": "UF 1\\,g", "KAIST": "KAIST", "GRC-H2sm": "GRC H$_2$",
          "GRC-CH4O2": "GRC CH$_4$", "NBS-LH2": "NBS H$_2$", "NBS-LH2sub": "NBS H$_2$ sub.", "NBS-LN2": "NBS N$_2$"}
    lines, prev = [], None
    for _, r in m.iterrows():
        lab = f"{sn[r.dataset]} {str(r['case']).replace('_case', ' ').replace('_LCH4_in', '').replace('_', ' ')}" \
            if (r.dataset, r['case']) != prev else ""
        prev = (r.dataset, r['case'])
        tcd = lambda x: "--" if not np.isfinite(x) else f"{x:.1f}"  # noqa: E731
        lines.append(" & ".join([lab, str(r.station).replace("_", " "), f"{r.z:.2f}",
                                 "--" if not (r.local and np.isfinite(r.rms_K)) else f"{r.rms_K:.1f}",
                                 tcd(r.tcd_d), tcd(r.tcd_m), r.outcome]) + r" \\")
    (TAB / "S_cases.tex").write_text("\n".join(lines) + "\n")
    # supplement: comparison closures per data set (RMS / t_cd error)
    C = []
    for v, lab in [(C16, "this correlation")] + CMP:
        g = cm[cm.variant == v].set_index("dataset")
        cells = []
        for ds in FIT + PRED:
            if ds not in g.index:
                cells.append("")
                continue
            r = g.loc[ds]
            rms = "--" if not np.isfinite(r.rms) else f"{r.rms:.0f}"
            tc = f"{100 * r.tcd:.0f}" if np.isfinite(r.tcd) else "--"
            mi = f"$^{{{int(r.misses)}}}$" if r.misses > 0 else ""
            cells.append(f"{rms}/{tc}{mi}")
        C.append(" & ".join([lab] + cells) + r" \\")
    C.append(r"\bottomrule")
    (TAB / "S_compare.tex").write_text("\n".join(C) + "\n")
    # supplement: C per data set, C_r grid, regime shares
    cp_ = OUT / "C_per_set.csv"
    if cp_.exists():
        c = pd.read_csv(cp_).set_index("set")
        nm = {"UF": "UF low $g$", "F2": "F2", "Darr": "UF 1\\,g upflow", "KAIST-Ni": "KAIST nitrogen",
              "KAIST-Ar": "KAIST argon", "KAIST-Ox": "KAIST oxygen", "GRC-H2": "GRC LH$_2$",
              "GRC-CH4O2": "GRC LCH$_4$", "NBS-LN2": "NBS LN$_2$"}
        rows = []
        for k_ in ["UF", "F2", "Darr", "KAIST-Ni", "KAIST-Ar", "KAIST-Ox", None, "GRC-H2", "GRC-CH4O2", "NBS-LN2"]:
            if k_ is None:
                rows.append(r"\midrule")
                continue
            r = c.loc[k_]
            rows.append(f"{nm[k_]} & {int(r.n)} & {r.C_med:.2f} & {r.C_q25:.2f}--{r.C_q75:.2f} & {r.G_med:.0f}" + r" \\")
        rows.append(r"\bottomrule")
        (TAB / "S_C.tex").write_text("\n".join(rows) + "\n")
    gj = pd.read_csv(OUT / "grid_J.csv", index_col=0)
    gr = pd.read_csv(OUT / "grid_rms.csv", index_col=0)
    gt_ = pd.read_csv(OUT / "grid_tcd.csv", index_col=0)
    nmf = {"UF": "UF low $g$", "F2": "F2", "Darr": "UF 1\\,g upflow", "KAIST": "KAIST"}
    rows = []
    for ds in FIT:
        rows.append(nmf[ds] + " & " + " & ".join(f"{gj.loc[ds, c]:.2f} / {gr.loc[ds, c]:.1f} / {100 * gt_.loc[ds, c]:.1f}"
                                                  for c in gj.columns) + r" \\")
    rows.append(r"\midrule")
    rows.append("Mean $J$ & " + " & ".join(f"{gj[c].mean():.3f}" for c in gj.columns) + r" \\")
    rows.append(r"\bottomrule")
    (TAB / "S_crgrid.tex").write_text("\n".join(rows) + "\n")
    reg = ROOT / os.environ["OFCHILL_RESULTS"] / DS.tag_of(C16) / "regimes_devH.csv"
    if reg.exists():
        r = pd.read_csv(reg).drop(columns=["case"]).groupby("dataset", sort=False).mean()
        rows = []
        for ds in FIT + PRED:
            if ds in r.index:
                q = r.loc[ds]
                rows.append(NAMES[ds] + " & " + " & ".join(
                    f"{q[k_]:.2f}" for k_ in ("q_vap", "q_FB_forced", "q_FB_grav", "q_FB_floor", "q_TB", "q_NB")) + r" \\")
        rows.append(r"\bottomrule")
        (TAB / "S_regimes.tex").write_text("\n".join(rows) + "\n")
    print("tables written")



# ============================================================================ figures
def style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "font.family": "serif", "font.serif": ["DejaVu Serif"], "mathtext.fontset": "dejavuserif",
        "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 7.5, "legend.fontsize": 6.5, "xtick.labelsize": 7,
        "ytick.labelsize": 7, "lines.linewidth": 1.0, "axes.linewidth": 0.6, "xtick.direction": "in",
        "ytick.direction": "in", "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.02})
    return plt


def save(plt, fig, name):
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.pdf")
    fig.savefig(FIG / f"{name}.png", dpi=300)
    plt.close(fig)
    print("wrote", name)


def _tsat(ax, c, st):
    Ts = c.tsat.get(st)
    if isinstance(Ts, tuple):
        ax.plot(Ts[0], Ts[1], ":", color="0.5", lw=0.7)
    elif Ts is not None:
        ax.axhline(Ts, color="0.5", ls=":", lw=0.7)


def panel(ax, c, a, stations=None, band=False, tmax=None, alt=None):
    stations = stations or list(c.stations)
    for k, s_ in enumerate(stations):
        z = c.stations[s_]
        col = STC[k % len(STC)]
        if band and f"{s_}_top" in c.data:
            top, bot = c.data[f"{s_}_top"], c.data[f"{s_}_bottom"]
            tt = np.linspace(max(top.t_s.min(), bot.t_s.min()), min(top.t_s.max(), bot.t_s.max()), 600)
            lo = np.minimum(np.interp(tt, top.t_s, top.T_K), np.interp(tt, bot.t_s, bot.T_K))
            hi = np.maximum(np.interp(tt, top.t_s, top.T_K), np.interp(tt, bot.t_s, bot.T_K))
            ax.fill_between(tt, lo, hi, color=col, alpha=0.2, lw=0)
        d = c.data[s_]
        ax.plot(d.t_s, d.T_K, "-", color=col, lw=1.6, alpha=0.45)
        if alt is not None:
            ax.plot(alt["t"], S.model_at(alt, z), ":", color=col, lw=0.9)
        if a is not None:
            ax.plot(a["t"], S.model_at(a, z), "--", color=col, lw=1.0)
    _tsat(ax, c, stations[0])
    tm = tmax or max(float(c.data[s_].t_s.max()) for s_ in stations)
    ax.set_xlim(0, tm)


def legend_lines(fig, extra=(), ncol=5, y=-0.01, alt=None):
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color="0.3", lw=1.4, alpha=0.55, label="data"),
         Line2D([], [], color="0.3", ls="--", label="this correlation")]
    if alt:
        h.append(Line2D([], [], color="0.3", ls=":", label=alt))
    h += list(extra)
    fig.legend(handles=h, loc="lower center", ncol=ncol, bbox_to_anchor=(0.5, y), fontsize=6.5)


def starved(a, thr=0.3, win=5.0):
    """Model outlet/inlet flow ratio (running mean over win seconds) and the longest interval after 20 s in which it
    stays below thr (the line is filling with liquid and passes little flow)."""
    t = a["t"]
    rat = a["mdot_out"] / a["mdot_in"]
    n = max(1, int(round(win / (t[1] - t[0]))))
    rs = np.convolve(rat, np.ones(n) / n, mode="same")
    low = (rs < thr) & (t > 20)
    runs, s0 = [], None
    for i, f in enumerate(low):
        if f and s0 is None:
            s0 = i
        if (not f or i == len(low) - 1) and s0 is not None:
            runs.append((s0, i))
            s0 = None
    i0, i1 = max(runs, key=lambda u: u[1] - u[0])
    return rs, i0, i1


def fig_kaist(a=None):
    """G2: KAIST line, the three full-history cases with the model outlet/inlet flow ratio; S_kaist_cases: the six
    cases of thesis Fig. 4-4; results_v050/paper16/kaist_starved.csv: the starved interval of every case."""
    plt = style()
    from matplotlib.lines import Line2D
    cs = cases(("kaist",))
    by = {c.key: c for c in cs}
    if a is None:
        _, _, a = load(C16, sets=("kaist",))
    lab = {"LN2": "LN$_2$", "LAr": "LAr", "LOX": "LOX"}
    rows = []
    for c in cs:
        r = a[c.key]
        t, x = r["t"], r["wall_x"]
        rs, i0, i1 = starved(r)
        A = np.pi / 4 * WALL["KAIST"][0] ** 2
        M = (r["fluid_rho"] * np.gradient(x)[:, None] * A).sum(0)
        iB = int(np.argmin(abs(x - max(c.stations.values()))))
        rat = r["mdot_out"] / r["mdot_in"]
        # wall nodes rewetted before the starved interval (time of steepest cooling); peak of the 5-s mean outflow
        # ratio before it and the largest 12-s wall drop at the far station in the 45 s before it
        tq = np.array([t[np.argmin(np.gradient(r["wall_T"][j], t))] for j in range(len(x))])
        n12, n45 = int(round(12.0 / (t[1] - t[0]))), int(round(45.0 / (t[1] - t[0])))
        Tf_ = r["wall_T"][iB]
        drop12 = max(Tf_[j] - Tf_[j + n12] for j in range(i0 - n45, i0 - n12 + 1))   # largest 12-s drop in the 45 s before
        G = r["mdot_in"].mean() / A
        rows.append(dict(case=c.case_id, t0=t[i0], t1=t[i1], dur=t[i1] - t[i0], out_in=rat[i0:i1].mean(),
                         stored=(M[i1] - M[i0]) / np.trapezoid(r["mdot_in"][i0:i1], t[i0:i1]),
                         Tfar0=r["wall_T"][iB, i0], Tfar1=r["wall_T"][iB, i1], peak5=rs[(t > 20) & (t < t[i0])].max(),
                         drop12=drop12, plug_speed=G / r["fluid_rho"].max(),
                         z_rewetted=x[tq < t[i0]].max(), M0_g=1e3 * M[i0], M1_g=1e3 * M[i1]))
    pd.DataFrame(rows).to_csv(OUT / "kaist_starved.csv", index=False, float_format="%.4g")
    L = []
    for q in rows:
        f, n = q["case"].split("_case")
        L.append(" & ".join([f"{lab[f]} {n}", f"{q['z_rewetted']:.2f}", f"{q['peak5']:.1f}", f"{q['drop12']:.0f}",
                             f"{q['t0']:.0f}--{q['t1']:.0f}", f"{q['out_in']:.2f}", f"{100 * q['stored']:.0f}",
                             f"{q['Tfar0']:.0f}--{q['Tfar1']:.0f}"]) + r" \\")
    L.append(r"\bottomrule")
    (TAB / "S_kaist.tex").write_text("\n".join(L) + "\n")
    sel = ["KAIST__LN2_case6", "KAIST__LAr_case12", "KAIST__LOX_case1"]
    fig, axs = plt.subplots(2, 3, figsize=(W2, 3.2), sharex="col", gridspec_kw={"height_ratios": [2.3, 1]})
    for j, k in enumerate(sel):
        c, r = by[k], a[k]
        panel(axs[0, j], c, r)
        f, n = c.case_id.split("_case")
        axs[0, j].set_title(f"{lab[f]} case {n}")
        rs, i0, i1 = starved(r)
        axs[1, j].plot(r["t"], rs, "-", color="k", lw=0.8)
        axs[1, j].axhline(1.0, color="0.5", ls=":", lw=0.7)
        axs[1, j].set_ylim(0, 2.6)
        axs[1, j].set_xlabel("t [s]")
        for ax in axs[:, j]:
            ax.axvspan(r["t"][i0], r["t"][i1], color="0.88", lw=0, zorder=0)
    axs[0, 0].set_ylabel("wall T [K]")
    axs[1, 0].set_ylabel("model flow out / in")
    legend_lines(fig, [Line2D([], [], color=STC[0], label="1.0 m"),
                       Line2D([], [], color=STC[1], label="5.0 m (LOX) / 6.5 m"),
                       Line2D([], [], color=STC[2], label="6.5 m (LOX)")], ncol=6)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(plt, fig, "G2_kaist")
    sel = ["KAIST__LN2_case4", "KAIST__LN2_case13", "KAIST__LAr_case4", "KAIST__LAr_case10", "KAIST__LOX_case5",
           "KAIST__LOX_case12"]
    fig, axs = plt.subplots(2, 3, figsize=(W2, 4.2))
    for ax, k in zip(axs.flat, sel):
        c, r = by[k], a[k]
        panel(ax, c, r)
        rs, i0, i1 = starved(r)
        ax.axvspan(r["t"][i0], r["t"][i1], color="0.88", lw=0, zorder=0)
        f, n = c.case_id.split("_case")
        ax.set_title(f"{lab[f]} case {n}")
    for ax in axs[:, 0]:
        ax.set_ylabel("wall T [K]")
    for ax in axs[1]:
        ax.set_xlabel("t [s]")
    legend_lines(fig, [Line2D([], [], color=STC[0], label="1.0 m"),
                       Line2D([], [], color=STC[1], label="5.0 m (LOX) / 6.5 m"),
                       Line2D([], [], color=STC[2], label="6.5 m (LOX)")], ncol=6)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(plt, fig, "S_kaist_cases")


def figs():
    plt = style()
    from matplotlib.lines import Line2D
    cs = cases()
    by = {c.key: c for c in cs}
    _, _, a = load(C16)

    # G1: fitting set, tube data (UF low g, F2, UF 1 g upflow)
    sel = ["UF__c1", "UF__c4", "UF__c6", "UF__c7", "UF__c8", "UF__c10", "F2__F2", "Darr__t31"]
    ttl = ["UF test 1", "UF test 4", "UF test 6", "UF test 7", "UF test 8", "UF test 10", "F2, 0.05 g",
           "UF 1 g upflow, test 31"]
    fig, axs = plt.subplots(2, 4, figsize=(W2, 3.3), sharey=True)
    for ax, k, t in zip(axs.flat, sel, ttl):
        panel(ax, by[k], a.get(k))
        ax.set_title(t)
    for ax in axs[:, 0]:
        ax.set_ylabel("wall T [K]")
    for ax in axs[1]:
        ax.set_xlabel("t [s]")
    legend_lines(fig, [Line2D([], [], color=STC[0], label="z = 0.149 m (F2: 0.61 m)"),
                       Line2D([], [], color=STC[1], label="z = 0.401 m")])
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(plt, fig, "G1_tube")

    fig_kaist(a)

    # G3: prediction set: GRC-H2 smoothed flow (flow panel, 3b, 7b, 16b); CH4 test 10, NBS LH2 sat./subc., NBS LN2
    from ofchill.expansion import HD, grch2_smooth_flow
    d3 = pd.read_csv(HD / "test3b_LH2_upflow.csv", comment="#")
    m3 = d3[["t_s", "mdot_kg_s"]].dropna()
    ts, ms = grch2_smooth_flow()
    fig, axs = plt.subplots(2, 4, figsize=(W2, 3.4))
    ax = axs[0, 0]
    ax.plot(m3.t_s, 1e3 * m3.mdot_kg_s.clip(lower=0), "-", color="0.5", lw=0.8, label="meter, 3b")
    ax.plot(ts, 1e3 * ms, "-", color="k", lw=1.2, label="smoothed")
    ax.set_title("GRC LH$_2$ 3b: flow")
    ax.set_ylabel("flow [g/s]")
    ax.legend(loc="upper left", fontsize=6)
    for ax, k, t in zip(axs[0, 1:], ["GRC-H2sm__3b", "GRC-H2sm__7b", "GRC-H2sm__16b"],
                        ["GRC LH$_2$ 3b", "GRC LH$_2$ 7b", "GRC LH$_2$ 16b"]):
        panel(ax, by[k], a.get(k))
        ax.axhspan(0, 30, color="0.88", lw=0, zorder=0)
        ax.set_ylim(0, 300)
        ax.set_title(t)
    for ax in axs[0]:
        ax.set_xlabel("t [s]")
    axs[0, 1].set_ylabel("wall T [K]")
    for ax, k, t in zip(axs[1], ["GRC-CH4O2__T10_LCH4_in", "NBS-LH2__fig02", "NBS-LH2sub__fig05", "NBS-LN2__fig10"],
                        ["GRC LCH$_4$ test 10", "NBS LH$_2$ sat., 5.1 atm", "NBS LH$_2$ subc., 5.9 atm",
                         "NBS LN$_2$ sat., 2.5 atm"]):
        panel(ax, by[k], a.get(k), band=True)
        ax.set_title(t)
        ax.set_xlabel("t [s]")
    for ax in axs[1, 1:3]:
        ax.axhspan(0, 30, color="0.88", lw=0, zorder=0)
    axs[1, 0].set_xlim(0, 60)
    axs[1, 0].set_ylabel("wall T [K]")
    legend_lines(fig, [Line2D([], [], color=STC[i], label=l_) for i, l_ in
                       enumerate(["SD17 / first station", "SD18 / second", "third", "fourth"])], ncol=6)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(plt, fig, "G3_predictions")

    # G5: chilldown time parity + whole-line error per data set with the published closures
    st = pd.read_csv(OUT / "stations_c16f.csv")
    ag = pd.read_csv(OUT / "summary_c16f.csv").set_index("dataset")
    cm = pd.read_csv(OUT / "compare.csv")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W2, 2.9), gridspec_kw={"width_ratios": [1, 1.35]})
    s = st[st.tcd_scored & st.tcd_d.notna()]
    mk = {"UF": "o", "F2": "D", "Darr": "d", "NBS-LH2": "^", "NBS-LH2sub": "v", "NBS-LN2": "s", "KAIST": "P",
          "GRC-H2sm": "X", "GRC-CH4O2": "*"}
    for ds, g in s.groupby("dataset"):
        fit = ds in FIT
        a1.scatter(g.tcd_d, g.tcd_m.fillna(1e9).clip(upper=900), marker=mk[ds], s=16, lw=0.6,
                   facecolor=STC[0] if fit else "w", edgecolor=STC[0], label=PNAMES[ds])
    lim = [3, 900]
    a1.plot(lim, lim, "k-", lw=0.6)
    for f in (0.75, 0.9, 1.1, 1.25):
        a1.plot(lim, [f * lim[0], f * lim[1]], "k:" if f in (0.9, 1.1) else "k--", lw=0.4)
    a1.set_xscale("log")
    a1.set_yscale("log")
    a1.set_xlim(lim)
    a1.set_ylim(lim)
    a1.set_xlabel(r"measured $t_\mathrm{cd}$ [s]")
    a1.set_ylabel(r"predicted $t_\mathrm{cd}$ [s]")
    a1.text(0.03, 0.97, "filled: fitting set; open: prediction set\ndotted ±10 %, dashed ±25 %",
            transform=a1.transAxes, va="top", fontsize=6)
    a1.legend(loc="lower right", fontsize=5.5, ncol=1, handletextpad=0.2)
    rows = []
    for ds in FIT + PRED:
        oth = {}
        for v, _ in CMP:
            r = cm[(cm.variant == v) & (cm.dataset == ds)]
            oth[v] = float(r.tcd.iloc[0]) if len(r) else np.nan
        rows.append((PNAMES[ds], float(ag.loc[ds].tcd_whole_MARE), oth))
    y = np.arange(len(rows))
    a2.barh(y, [100 * r[1] for r in rows], height=0.6, color=STC[0], label="this correlation")
    sty = {"miropolskii": ("x", "#D55E00"), "db_vapor": ("+", "#009E73"), "darrHartwig": ("o", "#E69F00"),
           "jin2019": ("D", "#CC79A7")}
    for v, lab_ in CMP:
        m_, col = sty[v]
        xv = np.array([100 * r[2][v] for r in rows])
        a2.scatter(np.clip(xv, 0, 100), y, marker=m_, s=14, color=col if m_ in "x+" else "none",
                   edgecolor=col if m_ not in "x+" else None, lw=0.8, label=lab_.replace("--", "–").replace("$G$", "G"),
                   zorder=3)
    a2.set_yticks(y)
    a2.set_yticklabels([f"{r[0]}: {100 * r[1]:.1f}" for r in rows], fontsize=6.5)
    a2.invert_yaxis()
    a2.axhline(len(FIT) - 0.5, color="0.6", lw=0.5)
    a2.set_xlim(0, 104)
    a2.axvline(15, color="0.5", ls=":", lw=0.6)
    a2.set_xlabel("whole-line $t_\\mathrm{cd}$, mean abs. error [%]")
    a2.legend(loc="upper center", bbox_to_anchor=(0.42, -0.2), ncol=3, fontsize=5.5, columnspacing=0.8,
              handletextpad=0.2)
    fig.tight_layout()
    save(plt, fig, "G5_chilldown_time")

    # G6: S and Phi
    ph = pd.read_csv(OUT / "phi.csv")
    fluids = {"Hydrogen": "H$_2$", "Helium": "He", "Neon": "Ne", "Methane": "CH$_4$", "Nitrogen": "N$_2$",
              "Oxygen": "O$_2$", "Argon": "Ar"}
    Sdf = []
    for f in fluids:
        for Tw0 in (300.0, 200.0):
            for p in (1, 2, 3, 5):
                P = p * 101325.0
                if P >= 0.95 * CP.PropsSI("Pcrit", f):
                    continue
                Sdf.append(dict(fluid=f, P_atm=p, Tw0=Tw0, S=S_ratio(f, P, Tw0)[0]))
    Sdf = pd.DataFrame(Sdf)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(W2, 2.8), gridspec_kw={"width_ratios": [1, 1.3]})
    for Tw0, m_, col in ((300.0, "o", "#0072B2"), (200.0, "s", "#D55E00")):
        for i, f in enumerate(fluids):
            s_ = Sdf[(Sdf.fluid == f) & (Sdf.Tw0 == Tw0)]
            if s_.empty:
                continue
            a1.plot([s_.S.min(), s_.S.max()], [i, i], "-", color=col, lw=2, alpha=0.6)
            a1.plot(s_[s_.P_atm == 1].S, [i], m_, color=col, ms=4, label=(f"$T_{{w0}}$ = {Tw0:.0f} K" if i == 0 else None))
    a1.set_yticks(range(len(fluids)))
    a1.set_yticklabels(list(fluids.values()))
    a1.set_xscale("log")
    a1.axvline(1, color="0.5", lw=0.6, ls=":")
    a1.set_xlabel(r"$S=\int_{T_\mathrm{sat}}^{T_{w0}} c_{p,v}\,\mathrm{d}T\,/\,h_{fg}$")
    a1.set_title("bars: 1–5 atm (He: 1–2 atm); symbols: 1 atm", fontsize=7)
    a1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=2)
    norm = plt.Normalize(0, 45)
    sc = None
    for ds, g in ph.groupby("dataset"):
        sc = a2.scatter(g.S, g.Phi, marker=mk[ds], s=26, c=g.mean_rms_K, cmap="viridis_r", norm=norm,
                        edgecolor="k", lw=0.4, label=PNAMES[ds])
    cb = fig.colorbar(sc, ax=a2, pad=0.02)
    cb.set_label("mean station RMS of the run [K]", fontsize=7)
    a2.axhline(1, color="0.5", lw=0.6, ls=":")
    a2.axvline(1, color="0.5", lw=0.6, ls=":")
    a2.set_xscale("log")
    a2.set_yscale("log")
    a2.set_xlabel(r"$S$ at the run conditions")
    a2.set_ylabel(r"$\Phi$ = latent capacity delivered / wall enthalpy")
    leg = a2.legend(loc="lower left", fontsize=5.4, ncol=2, handletextpad=0.2, columnspacing=0.6)
    for h in leg.legend_handles:
        h.set_facecolor("w")
    fig.tight_layout()
    save(plt, fig, "G6_fluid_regimes")


# ============================================================================ supplement figures (a-priori, UF tube)
APR = ROOT / "analysis" / "apriori" / "out"


def supp_figs():
    """S_film_parity: film-boiling laws against the energy-consistent coefficient of the UF low-g tests;
    S_rewet: rewet temperature rules against the UF stations and the NBS nitrogen knees."""
    plt = style()
    import CoolProp.CoolProp as CP
    df = pd.read_csv(APR / "film_boiling_dataset.csv")
    Dt = 0.01168
    G, rl = df.G, df.rho_l
    u = G / rl
    L = {}
    L[r"renewal law, $C_r$ = 0.28 (this correlation)"] = 0.28 * np.sqrt(df.k_v * df.cp_v * G / Dt)
    L[r"liquid Péclet law $C\,(k_v/D)\,Pe_l^{1/3}$, $C$ = 8.37"] = \
        8.37 * df.k_vf / Dt * (u * Dt * df.rho_vf * df.cp_vf / df.k_vf) ** (1 / 3)
    x = df.x.clip(0, 0.99)
    Re = G * Dt / df.mu_v
    Pr = df.cp_v * df.mu_v / df.k_v
    htc = 0.150 * (1 + (Dt / (df.z + 0.1 * Dt)) ** 0.7) * (1 - x) ** -0.76 * Re**0.52 * Pr**0.4 * df.k_v / Dt
    We = G**2 * Dt / (rl * df.sigma)
    Ja = df.cp_l * df.dT / df.h_fg
    L["Darr et al. (2016), published"] = htc + 5e-6 * df.k_l / Dt * np.exp(-0.10 * df.z / Dt) * We**2 / Ja
    L["Bromley et al. (1953), C = 2.7"] = 2.7 * np.sqrt(df.k_vf * df.rho_vf * (df.h_fg + 0.5 * df.cp_vf * df.dT) * u / (Dt * df.dT))
    L["vapor Dittus–Boelter, full G"] = 0.023 * Re**0.8 * Pr**0.4 * df.k_v / Dt
    xm = df.x.clip(0, 1)
    Rem = Re * (xm + df.rho_v / rl * (1 - xm))
    Y = 1 - 0.1 * (rl / df.rho_v - 1) ** 0.4 * (1 - xm) ** 0.4
    L["Miropolskii"] = (0.023 * Rem**0.8 * df.Pr_vw**0.8 * Y * df.k_v / Dt).clip(lower=1e-3)
    w = 1.0 / df.groupby(["case", "st"]).t.transform("size")
    fig, axs = plt.subplots(2, 3, figsize=(W2, 4.5), sharex=True, sharey=True)
    cs_ = sorted(df.case.unique())
    cm = plt.get_cmap("viridis", len(cs_))
    stats = []
    for ax, (name, hp) in zip(axs.flat, L.items()):
        for i, c in enumerate(cs_):
            m = df.case == c
            ax.scatter(df.h_ec[m], hp[m], s=1.5, color=cm(i), alpha=0.35, lw=0, rasterized=True,
                       label=f"test {c}" if ax is axs.flat[0] else None)
        r = np.log(hp / df.h_ec)
        rms = np.sqrt(np.sum(w * r**2) / np.sum(w))
        bias = np.exp(np.sum(w * r) / np.sum(w)) - 1
        stats.append(dict(law=name, rms_ln=rms, bias=bias))
        lim = [10, 3000]
        ax.plot(lim, lim, "k-", lw=0.6)
        for f in (0.7, 1.3):
            ax.plot(lim, [f * lim[0], f * lim[1]], "k:", lw=0.5)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lim)
        ax.set_ylim(lim)
        ax.set_title(name, fontsize=7)
        ax.text(0.04, 0.96, f"RMS(ln) = {rms:.2f}\nbias = {bias:+.0%}", transform=ax.transAxes, va="top", fontsize=6.5)
    for ax in axs[1]:
        ax.set_xlabel(r"measured $h$ [W m$^{-2}$ K$^{-1}$]")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"predicted $h$ [W m$^{-2}$ K$^{-1}$]")
    h, l_ = axs.flat[0].get_legend_handles_labels()
    fig.legend(h, l_, markerscale=5, ncol=len(l_), fontsize=6.5, loc="lower center", bbox_to_anchor=(0.5, -0.005),
               handletextpad=0.1, columnspacing=1.0)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(plt, fig, "S_film_parity")
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(stats).to_csv(OUT / "film_parity_stats.csv", index=False, float_format="%.4f")
    print(pd.DataFrame(stats).to_string())
    # rewet
    r = pd.read_csv(APR / "rewet_table.csv")
    k = pd.read_csv(APR / "nbs_knees.csv")
    k = k[(k.fluid == "LN2") & (k.ratio >= 1.9) & (k.dT_seg_at_knee <= 20) & (k.z_m < 60)]
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    P = np.geomspace(80e3, 900e3, 40)
    Ts = np.array([CP.PropsSI("T", "P", p_, "Q", 0, "Nitrogen") for p_ in P])
    Tc = 126.192
    for beta, ls, lab in ((0.085, "-", r"$T_c$ contact rule (this correlation), 304SS"), (0.012, "-.", r"$T_c$ contact rule, copper")):
        ax.plot(P / 1e3, Tc + beta * (Tc - Ts), ls, color=STC[0], label=lab)
    Thn = Tc * (0.905 + 0.095 * (Ts / Tc) ** 8)
    Tst = Thn + 0.127 * Tc
    ax.plot(P / 1e3, Tst + 0.085 * (Tst - Ts), ":", color=STC[0], lw=0.9, label=r"$T_\mathrm{hn}+0.127\,T_c$ (fitted), 304SS")
    ax.plot(P / 1e3, Thn, "--", color="0.4", label=r"$T_\mathrm{hn}$ (Lienhard 1976)")
    ax.plot(P / 1e3, Ts, "-", color="0.75", lw=0.8, label=r"$T_\mathrm{sat}$")
    for st_, mk in (("up", "o"), ("dn", "s")):
        m = r.st == st_
        ax.errorbar(r.P_kPa[m], r.T_mfb[m], yerr=[r.T_mfb[m] - r.T_mfb_TCmin[m], r.T_mfb_TCmax[m] - r.T_mfb[m]],
                    fmt=mk, ms=3.5, mfc="w", mec="k", ecolor="k", elinewidth=0.6, capsize=1.5,
                    label=f"UF low g, 304SS, z = {'0.149' if st_ == 'up' else '0.401'} m")
    ax.errorbar(k.P_local_kPa, k.T_knee, yerr=[np.zeros(len(k)), k.T_prev - k.T_knee], fmt="^", ms=3.5,
                color="#D55E00", elinewidth=0.6, capsize=1.5, label="NBS 9264, 1 g, copper")
    ax.set_xscale("log")
    ax.set_xlabel("pressure [kPa]")
    ax.set_ylabel(r"rewet temperature $T_\mathrm{MFB}$ [K]")
    ax.set_ylim(70, 152)
    ax.legend(fontsize=5.4, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.2))
    save(plt, fig, "S_rewet")



def supp_C():
    """data-implied renewal coefficient C = h_sat / sqrt(k_v cp_v G/D) per case and per data set (film branch,
    two-phase nodes of the reference runs; analysis/redesign/grav.py film_frame, database out/dba_c15.pkl)."""
    plt = style()
    sys.path.insert(0, str(ROOT / "analysis" / "redesign"))
    from grav import film_frame
    f = film_frame(pd.read_pickle(ROOT / "analysis" / "redesign" / "out" / "dba_c15.pkl"))
    g = f.groupby("set")
    tab = pd.DataFrame({"n": g.size(), "C_med": g.C_data.median(), "C_q25": g.C_data.quantile(0.25),
                        "C_q75": g.C_data.quantile(0.75), "G_med": g.Gs.median()})
    OUT.mkdir(parents=True, exist_ok=True)
    tab.to_csv(OUT / "C_per_set.csv", float_format="%.4g")
    print(tab.round(3).to_string())
    order = ["UF", "F2", "Darr", "KAIST", "GRC-H2", "GRC-CH4O2", "NBS-LN2", "NBS-LH2sub"]
    fitset = {"UF", "F2", "Darr", "KAIST"}
    gc = f.groupby(["dataset", "case"]).agg(C=("C_data", "median"), q1=("C_data", lambda x: x.quantile(0.25)),
                                          q3=("C_data", lambda x: x.quantile(0.75)))
    fig, ax = plt.subplots(figsize=(W2, 2.8))
    xt, xl, i = [], [], 0
    for ds in order:
        if ds not in gc.index.get_level_values(0):
            continue
        for case, r in gc.loc[ds].iterrows():
            col = STC[0] if ds in fitset else "0.5"
            ax.errorbar(i, r.C, yerr=[[r.C - r.q1], [r.q3 - r.C]], fmt="o", color=col, ms=3, lw=0.7)
            xt.append(i)
            nm = {"Darr": "UF 1 g", "GRC-CH4O2": "GRC CH4", "GRC-H2": "GRC H2", "NBS-LN2": "NBS N2",
                  "NBS-LH2sub": "NBS H2 sub."}.get(ds, ds)
            xl.append(f"{nm} {str(case).replace('_case', ' ').replace('_LCH4_in', '')}")
            i += 1
        i += 1
    ax.axhline(0.28, color="k", lw=0.7, ls="--", label=r"$C_r$ = 0.28 (fitted in the coupled simulations)")
    ax.set_xticks(xt)
    ax.set_xticklabels(xl, rotation=90, fontsize=5.5)
    ax.set_ylabel(r"$C=h_\mathrm{sat}/\sqrt{k_vc_{p,v}G/D}$")
    ax.legend(fontsize=6, loc="upper left")
    fig.tight_layout()
    save(plt, fig, "S_C_per_case")


GRIDCHK = [  # (set, case key, check resolutions): compared with res devH
    ("uf", "UF__c7", ("N40dt0.05", "N20dt0.025")), ("darr", "Darr__t31", ("N40dt0.05", "N20dt0.025")),
    ("kaist", "KAIST__LN2_case6", ("N56dt0.25", "N28dt0.125")),
    ("grch2sm", "GRC-H2sm__3b", ("N60dt0.05", "N30dt0.025")), ("ch4o2", "GRC-CH4O2__T10_LCH4_in", ("N60dt0.05", "N30dt0.025")),
    ("nbs", "NBS-LH2__fig02", ("N60dt0.5", "N30dt0.25"))]
# OpenFLUME 0.4.1 could not run the N = 60 hydrogen networks (Node string limit of its bridge); 0.4.1 checked them with
# N halved (N15). 0.5.0 runs them, so every line is checked with N doubled.


def grid_check():
    """model-vs-model differences between res devH and doubled N / halved dt (station RMS over the data record,
    station t_cd change) -> results_v050/paper16/grid.csv, paper/tables/S_grid.tex"""
    from ofchill.runner import load_run
    rows = []
    for set_, key, chk in GRIDCHK:
        c = next(c_ for c_ in cases((set_,)) if c_.key == key)
        try:
            _, a0 = load_run(DS.tag_of(C16), DS.run_id(c, RES))
        except (FileNotFoundError, KeyError):
            continue
        for r_ in chk:
            try:
                m, a1 = load_run(DS.tag_of(C16), DS.run_id(c, r_))
            except (FileNotFoundError, KeyError):
                continue
            if a1 is None or m.get("status") != "ok":
                continue
            for st_, z in c.stations.items():
                td = c.data[st_].t_s.to_numpy(float)
                t1 = min(a0["t"][-1], a1["t"][-1])
                tt = td[td <= t1]
                T0 = np.interp(tt, a0["t"], S.model_at(a0, z))
                T1 = np.interp(tt, a1["t"], S.model_at(a1, z))
                Ts = c.tsat.get(st_)
                c0, c1 = S.tcd(a0["t"], S.model_at(a0, z), Ts), S.tcd(a1["t"], S.model_at(a1, z), Ts)
                rows.append(dict(case=key, station=st_, check=r_, N0=c.resolution(RES)[0], dt0=c.resolution(RES)[1],
                                 rms_diff=float(np.sqrt(np.mean((T1 - T0) ** 2))),
                                 dtcd_rel=(abs(c1 / c0 - 1) if (c0 and c1) else np.nan)))
    d = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "grid.csv", index=False, float_format="%.4g")
    print(d.round(3).to_string())
    if d.empty:
        return
    nm = {"UF__c7": "UF test 7", "Darr__t31": "UF 1\\,g test 31", "KAIST__LN2_case6": "KAIST LN$_2$ 6",
          "GRC-H2sm__3b": "GRC LH$_2$ 3b", "GRC-CH4O2__T10_LCH4_in": "GRC LCH$_4$ 10", "NBS-LH2__fig02": "NBS LH$_2$ sat."}
    L = []
    for (key, chk), g in d.groupby(["case", "check"], sort=False):
        N0, dt0 = int(g.N0.iloc[0]) if np.isfinite(g.N0.iloc[0]) else None, g.dt0.iloc[0]
        L.append(" & ".join([nm[key], " / ".join(g.station.astype(str)), f"$N={N0}$, $\\Delta t={dt0:g}$",
                             chk.replace("N", "$N=").replace("dt", "$, $\\Delta t=") + "$",
                             " / ".join(f"{x:.2f}" for x in g.rms_diff),
                             " / ".join("--" if not np.isfinite(x) else f"{100 * x:.1f}" for x in g.dtcd_rel)]) + r" \\")
    L.append(r"\bottomrule")
    (TAB / "S_grid.tex").write_text("\n".join(L) + "\n")
    dn = d[d.apply(lambda r: int(r.check[1:].split("dt")[0]) != r.N0, axis=1)]
    dtt = d[~d.index.isin(dn.index)]
    print("N doubled: max rms", dn.rms_diff.max(), "max dtcd", dn.dtcd_rel.max())
    print("dt halved: max rms", dtt.rms_diff.max(), "max dtcd", dtt.dtcd_rel.max())


if __name__ == "__main__":
    what = sys.argv[1:] or ["numbers", "tables", "figs"]
    if "numbers" in what:
        numbers()
    if "tables" in what:
        tables()
    if "figs" in what:
        figs()
    if "kaist" in what:
        fig_kaist()
    if "grid" in what:
        grid_check()
    if "suppfigs" in what:
        supp_figs()
        supp_C()
