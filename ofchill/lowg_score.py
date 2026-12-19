"""Scoring with the low-gravity window rule (notes/lowg_window.md). Opt-in wrapper; ofchill.devscore is unchanged.

For a reduced-gravity test with a window end t_w (ofchill.lowg_window.window_end):
  * the data series are cut at t <= t_w before scoring, so the wall-temperature RMS (and bias, quench, knee) cover
    the low-g part of the record only;
  * a data chilldown time after t_w does not exist in the cut record: the station has no measured t_cd, is not
    scored on t_cd, and a test with such a station has no whole-line t_cd;
  * the censored check falls out of devscore's outcome rule: the data say "no chilldown before t_w", so a model
    that completes the station at or before t_w (the last data sample) is a "false" completion; otherwise "none".
Tests without a window (1 g sets, F2) are scored exactly as before.

  OFCHILL_RESULTS=results_v050 .venv050/bin/python -m ofchill.lowg_score grid [--out DIR]
      C_r grid on the fitting set, old and window scoring (J, RMS, t_cd per data set), stations affected
  ... -m ofchill.lowg_score blind2 --out notes/blind_results2/window
      blind set 2 report (same runs) with the window rule on UF-2017, plus the censored check
"""
from __future__ import annotations

import argparse
import dataclasses
from pathlib import Path

import numpy as np
import pandas as pd

from . import devscore as S
from . import devset as DS
from .lowg_window import window_end

LOWG_SETS = {"UF": "UF", "UF-2017": "UF-2017"}   # devset dataset -> lowg_window dataset


def windowed(case):
    """copy of a DevCase with its data cut at the window end (the case itself if it has no window)."""
    tw = window_end(LOWG_SETS.get(case.dataset, ""), case.case_id) if case.dataset in LOWG_SETS else None
    if tw is None:
        return case
    data = {k: d[d.t_s <= tw + 1e-9].reset_index(drop=True) for k, d in case.data.items()}
    qdata = {k: (np.asarray(t)[np.asarray(t) <= tw + 1e-9], np.asarray(T)[np.asarray(t) <= tw + 1e-9])
             for k, (t, T) in case.qdata.items()}
    c = dataclasses.replace(case, data=data, qdata=qdata, notes=case.notes + f"; low-g window t <= {tw:.2f} s")
    for k, v in vars(case).items():           # attributes set after construction (blind2: closure_cp, ...)
        if not hasattr(c, k):
            setattr(c, k, v)
    c.t_w = tw
    return c


def collect(variant_spec, res, cases, window=True):
    """devset.collect with the window rule; adds columns t_w and tcd_d_full (data t_cd over the whole record)."""
    st, runs, arrs = DS.collect(variant_spec, res, [windowed(c) for c in cases] if window else cases)
    if st.empty:
        return st, runs, arrs
    full = {}
    for c in cases:
        for k, d in c.data.items():
            Ts = c.tsat.get(k, c.tsat.get(k.split("_")[0]))
            full[(c.dataset, c.case_id, k)] = S.tcd(d.t_s.to_numpy(float), d.T_K.to_numpy(float), Ts)
    tw = {(c.dataset, c.case_id): getattr(windowed(c), "t_w", np.nan) for c in cases}
    st["t_w"] = [tw[(r.dataset, r.case)] for r in st.itertuples()]
    st["tcd_d_full"] = [full.get((r.dataset, r.case, r.station)) for r in st.itertuples()]
    st["tcd_excluded"] = st.tcd_d_full.notna() & st.tcd_d.isna()
    return st, runs, arrs


def agg(st):
    if st.empty:
        return pd.DataFrame()
    st = st.copy()
    st["tier"] = 1
    a = S.aggregate(st)
    return a[~a.dataset.str.startswith("TIER")].set_index("dataset")


FIT_SETS = ("uf", "f2", "darr", "kaist")
FIT = ["UF", "F2", "Darr", "KAIST"]
GRID = ("0.26", "0.27", "0.28", "0.29", "0.30")


def grid(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    cs = [c for s in FIT_SETS for c in DS.SETS[s]()]
    rows, stations = [], []
    for cr in GRID:
        v = f"c16n3:C_r={cr},K0=10"
        for rule, win in (("old", False), ("window", True)):
            st, runs, _ = collect(v, "devH", cs, window=win)
            bad = runs[runs.status != "ok"]
            a = agg(st)
            for ds in FIT:
                r = a.loc[ds]
                rows.append(dict(C_r=float(cr), rule=rule, dataset=ds, J=r.J, rms=r.rms_mean, tcd=r.tcd_whole_MARE,
                                 n_whole=r.n_whole, misses=r.misses, false=r.false, runs_not_ok=len(bad)))
            if win:
                s = st[st.dataset == "UF"].copy()
                s["C_r"] = float(cr)
                stations.append(s)
    g = pd.DataFrame(rows)
    g.to_csv(out / "crgrid_window.csv", index=False, float_format="%.5g")
    pd.concat(stations).to_csv(out / "uf_stations_window_grid.csv", index=False, float_format="%.5g")
    return g


def blind2_window(out: Path):
    """blind set 2 report (ofchill.blind2 cmd_report, same runs) with the window rule on UF-2017, into out/; adds the
    censored check for the UF-2017 stations whose data t_cd falls after the window end."""
    from . import blind2 as B

    out.mkdir(parents=True, exist_ok=True)
    orig_cases, orig_out = B.all_cases, B.OUT
    full = {}
    for c in orig_cases():
        for k, d in c.data.items():
            full[(c.dataset, c.case_id, k)] = S.tcd(d.t_s.to_numpy(float), d.T_K.to_numpy(float), c.tsat[k])
    B.all_cases = lambda: [windowed(c) for c in orig_cases()]
    B.OUT = out
    try:
        B.cmd_report()
    finally:
        B.all_cases, B.OUT = orig_cases, orig_out
    st = pd.read_csv(out / "stations.csv")
    st["t_w"] = [window_end("UF-2017", r.test) if r.set == "UF-2017" else np.nan for r in st.itertuples()]
    st["tcd_d_full"] = [full.get((r.set, r.test, r.station)) for r in st.itertuples()]
    exc = st.tcd_d_full.notna() & st.tcd_d.isna()
    st["censored_check"] = ""
    st.loc[exc, "censored_check"] = np.where(st[exc].tcd_m.notna() & (st[exc].tcd_m <= st[exc].t_w),
                                             "FAIL: model completes before t_w", "pass: model does not complete before t_w")
    st.to_csv(out / "stations.csv", index=False, float_format="%.5g")
    L = ["", "## Low-g window rule (notes/lowg_window.md; post-hoc, author's decision 2026-12-18)", "",
         "UF-2017 data cut at t <= t_w = 17.5 s before scoring. A data t_cd after t_w is not scored; censored check: the "
         "data say 'no chilldown before t_w', so the model should not complete before t_w.", "",
         "| test | station | t_w | data t_cd (whole record) | model t_cd | censored check |", "|---|---|---|---|---|---|"]
    for r in st[exc].itertuples():
        L.append(f"| {r.test} | {r.station} | {r.t_w:.2f} | {r.tcd_d_full:.2f} | "
                 f"{'--' if pd.isna(r.tcd_m) else f'{r.tcd_m:.2f}'} | {r.censored_check} |")
    txt = (out / "expectations.md").read_text()
    txt = txt.replace("| UF-2017 | 3 | 3 | 0 | PASS | -- | FAIL |",
                      "| UF-2017 | 3 | 3 | 0 | PASS | -- | n/a: no data t_cd inside the window |")
    (out / "expectations.md").write_text(txt + "\n".join(L) + "\n")
    return st


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["grid", "windows", "blind2"])
    ap.add_argument("--out", default="results_v050/lowg_window")
    a = ap.parse_args(argv)
    if a.cmd == "windows":
        from .lowg_window import window_table
        print(window_table()[["dataset", "case", "record_end", "t_w", "basis"]].to_string(index=False))
        return
    if a.cmd == "blind2":
        st = blind2_window(Path(a.out))
        print(st.to_string(index=False))
        return
    g = grid(Path(a.out))
    J = g.pivot_table(index=["rule", "dataset"], columns="C_r", values="J")
    print(J.round(3).to_string())
    print(g.groupby(["rule", "C_r"]).J.mean().unstack().round(3).to_string())


if __name__ == "__main__":
    main()
