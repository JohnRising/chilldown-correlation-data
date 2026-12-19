"""Regime / term activity of a closure variant over finished dev runs: the closure (closures.make_closure12 family, or
spec11 via its c12base twin) is re-evaluated numerically on the saved node states (wall T, fluid T, P, rho; G
interpolated linearly between inlet and outlet mass flow) with closures.DIAG capture, and every conductor-time
sample is classified:

  vap        superheated-vapour node (vapour DB)
  FB_forced  film boiling, film law > vapour floor and forced part > gravity part
  FB_grav    film boiling, film law > vapour floor and gravity part >= forced part
  FB_floor   film boiling, vapour floor DB(G x) >= film law
  TB         transition boiling (T_CHF < T_w < T_MFB)
  NB         nucleate boiling / liquid convection (T_w <= T_CHF)
  liq        T_w - T_sat <= 0.01 K

Weights: share of conductor-time and share of the heat removed (|saved q| x node length x time step) within each
case's data horizon.  The reconstruction is checked against the saved h (median |h_re/h_saved - 1|).

  PYTHONPATH=. OFCHILL_RESULTS=results_v050 .venv050/bin/python analysis/dev_regimes.py --variant spec11 [--as c12base]
      [--sets ...] [--only ...]  -> results_v050/<variant>/regimes.md, regimes.csv
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("OFCHILL_RESULTS", "results_v050")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ofchill import closures as C  # noqa: E402
from ofchill import devset as D  # noqa: E402
from ofchill.runner import RESULTS, load_run  # noqa: E402

REG = ["vap", "FB_forced", "FB_grav", "FB_floor", "TB", "NB", "liq"]


def classify(case, a, closure_spec):
    cl = D.get_closure(closure_spec, case.ctx)
    fp = cl.fp
    t = a["t"]
    xw = a["wall_x"]
    tmax = max(float(d.t_s.max()) for d in case.data.values())
    it = t <= tmax + 1e-9
    Tw, Tf, P, rho, q = (a[k][:, it] for k in ("wall_T", "fluid_T", "fluid_P", "fluid_rho", "q"))
    hs = a["h"][:, it]
    A = math.pi / 4 * case.ctx.D ** 2
    L = xw[-1] - xw[0]
    mdot = a["mdot_in"][it][None, :] + (a["mdot_out"][it] - a["mdot_in"][it])[None, :] * ((xw - xw[0]) / L)[:, None]
    G = np.abs(mdot) / A
    out = np.zeros(Tw.shape, dtype=object)
    hre = np.full(Tw.shape, np.nan)
    for i, z in enumerate(xw):
        C.DIAG = {}
        Tfi = np.maximum(Tf[i], 1.0)
        h = cl.evaluate({"z": float(z)}, Tw=Tw[i], Tf=Tf[i], P=P[i], G=G[i], D=case.ctx.D, rho=rho[i],
                        mu=fp.vap("mu", Tfi, P[i]), k=fp.vap("k", Tfi, P[i]), cp=fp.vap("cp", Tfi, P[i]))
        d = {k: np.broadcast_to(np.asarray(v, float), Tw[i].shape) for k, v in C.DIAG.items()}
        C.DIAG = None
        hre[i] = h
        reg = np.where(d["is_vap"] > 0.5, "vap",
              np.where(d["dTw"] <= 0.01, "liq",
              np.where(Tw[i] >= d["Tm"],
                       np.where(d["h_V"] >= d["h_film"], "FB_floor",
                                np.where(d["h_grav"] >= d["h_forced"], "FB_grav", "FB_forced")),
                       np.where(Tw[i] > d["Tchf"], "TB", "NB"))))
        out[i] = reg
    dx = np.gradient(xw)
    dt = np.gradient(t[it])
    w_t = np.ones_like(Tw) * dx[:, None] * dt[None, :]
    w_q = np.abs(q) * w_t
    ok = np.isfinite(hs) & (hs > 0)
    chk = float(np.nanmedian(np.abs(hre[ok] / hs[ok] - 1)))
    row = {"dataset": case.dataset, "case": case.case_id, "h_check": chk}
    for r in REG:
        m = out == r
        row[f"t_{r}"] = float(w_t[m].sum() / w_t.sum())
        row[f"q_{r}"] = float(w_q[m].sum() / max(w_q.sum(), 1e-30))
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", required=True)
    ap.add_argument("--as", dest="as_", help="closure spec used for the re-evaluation (default: --variant)")
    ap.add_argument("--res", default="dev")
    ap.add_argument("--sets", nargs="+")
    ap.add_argument("--tier", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--only", nargs="+")
    a = ap.parse_args()
    spec = a.as_ or a.variant
    rows = []
    for c in D.all_cases(a.sets, tuple(a.tier)):
        if a.only and not any(o in c.key for o in a.only):
            continue
        try:
            meta, arr = load_run(D.tag_of(a.variant), D.run_id(c, a.res))
        except (FileNotFoundError, KeyError):
            continue
        if meta.get("status") != "ok" or arr is None:
            continue
        rows.append(classify(c, arr, spec))
        print(rows[-1]["dataset"], rows[-1]["case"], f"h_check {rows[-1]['h_check']:.3g}", flush=True)
    d = pd.DataFrame(rows)
    out = RESULTS / D.tag_of(a.variant)
    out.mkdir(parents=True, exist_ok=True)
    sfx = "" if a.res == "dev" else f"_{a.res}"
    d.to_csv(out / f"regimes{sfx}.csv", index=False, float_format="%.4g")
    ds = d.drop(columns=["case"]).groupby("dataset", sort=False).mean().reset_index()
    tcols = ["dataset"] + [f"t_{r}" for r in REG]
    qcols = ["dataset"] + [f"q_{r}" for r in REG] + ["h_check"]
    txt = [f"# Regime activity: variant `{a.variant}` (re-evaluated as `{spec}`), res {a.res}", "",
           "Shares within the data horizon, mean over the cases of each data set (analysis/dev_regimes.py).", "",
           "## Share of conductor-time", "", ds[tcols].to_markdown(index=False, floatfmt=".3f"), "",
           "## Share of heat removed", "", ds[qcols].to_markdown(index=False, floatfmt=".3f"), "",
           "## Per case (heat shares)", "",
           d[["dataset", "case"] + [f"q_{r}" for r in REG] + ["h_check"]].to_markdown(index=False, floatfmt=".3f")]
    (out / f"regimes{sfx}.md").write_text("\n".join(txt) + "\n")
    print("\n".join(txt[:12]))


if __name__ == "__main__":
    main()
