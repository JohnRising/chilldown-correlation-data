"""POST-HOC DIAGNOSTIC (not part of any blind protocol; changes no reported number): UF 2016 low-g LN2 fitting set
run with the UF-2017 boundary-condition rule (constant time-averaged mass flux from t = 0) instead of the measured
G(t + UF_G_DELAY_S).  notes/diag_uf_constG.md (run with the 2.5 s delay used before UF_G_DELAY_S = 2.75 s).

  cd chilldown-lowg && OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged \
      .venv050/bin/python analysis/diag_uf_constG.py [run] [report]

Frozen c16f ('c16n3:C_r=0.28,K0=10', as the paper's UF runs), N 20, dt 0.05 s, horizon as res 'devH' (1.3 x record,
case 4 18.7 s).  Variants (G_ave windows: A = mean of the recorded G over the whole record; B = mean of the recorded G
from t = 0 to the measured whole-section t_cd, record end where the data do not chill down):
  ref      measured G(t + UF_G_DELAY_S), measured P1(t), P2(t)  - rebuilt here; must reproduce the paper's config hash
  gA, gB   (a) G = constant G_ave from t = 0; P1(t), P2(t), beta, inlet as the paper
  bA, bB   (b) all UF-2017 rules (ofchill/blind2.py build_u17): constant G_ave; constant P_in = mean recorded P1 over
           the same window; P_out = P_in x UF 2016 mean P2/P1; beta = blind2.uf_beta(mean(P_in, P_out)).  The inlet
           stays saturated liquid at P_in (UF 2016 publishes no inlet fluid temperature).
Runs: results_v050/diag_uf_constG/ (index) + results_v050/_cache; predictions and scores (chilldown-db-package
scoring/score.py) in results_v050/diag_uf_constG/<variant>/; plot notes/diag_uf_constG.png.
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("OFCHILL_RESULTS", "results_v050")
os.environ.setdefault("OFCHILL_CLOSURE_STATE", "lagged")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ofchill import devscore as S  # noqa: E402
from ofchill import devset as DS  # noqa: E402
from ofchill.blind2 import SC, uf2016_p2p1, uf_beta  # noqa: E402
from ofchill.builder import UF_END_OVERRIDE, build_pipe_chilldown  # noqa: E402
from ofchill.data import UF_GEOM, boxcar_schedule, load_uf_case  # noqa: E402
from ofchill.constants import UF_G_DELAY_S as LAG  # noqa: E402
from ofchill.runner import RESULTS, config_hash, load_run, make_job, run_jobs  # noqa: E402

C16 = "c16n3:C_r=0.28,K0=10"
TAG = "diag_uf_constG"
OUT = RESULTS / TAG
NOTE = ROOT / "notes"
DB = ROOT / "chilldown-db-package"
PAPER_TAG = DS.tag_of(C16)
VARIANTS = ("ref", "gA", "gB", "bA", "bB")
LABEL = {"ref": f"measured G(t+{LAG:g} s), P(t) [paper]", "gA": "(a) const G, window A", "gB": "(a) const G, window B",
         "bA": "(b) all UF-2017 rules, window A", "bB": "(b) all UF-2017 rules, window B"}
U17_ERR = {"case1": -0.11963, "case2": -0.31349, "case3": -0.079807}   # notes/blind_results2/whole_section.csv (signed)
BOX = dict(knot=0.1, half=0.1, tol=1e-6)                             # build_uf_case defaults


def averages():
    """per case: data whole-section t_cd, window ends and G / P1 means over each window (recorded, unshifted)."""
    rows = []
    for c in DS.uf_cases():
        n = int(c.case_id[1:])
        d = load_uf_case(n)
        t, G, P1 = d.t, d.col("G_kgm2s"), d.col("P1_kPa")
        td = [S.tcd(c.data[s].t_s, c.data[s].T_K, c.tsat[s]) for s in c.stations]
        tcd_d = max(td) if all(x is not None for x in td) else None
        tB = tcd_d if tcd_d is not None else float(t[-1])
        mB = t <= tB + 1e-9
        rows.append(dict(case=n, t_rec=float(t[-1]), tcd_d=tcd_d, tB=tB,
                         G_A=float(np.mean(G)), G_B=float(np.mean(G[mB])),
                         P1_A=float(np.mean(P1)) * 1e3, P1_B=float(np.mean(P1[mB])) * 1e3,
                         P1_paper=float(np.mean(P1)) * 1e3))
    return pd.DataFrame(rows).set_index("case")


def build(n, v, cl, av, N=20, dt=0.05):
    """build_uf_case (devH horizon, g_shift UF_G_DELAY_S) with the boundary schedules replaced per variant."""
    d = load_uf_case(n)
    t = d.t
    tEnd = float(UF_END_OVERRIDE.get(n, DS.UF_HORIZON * float(t[-1])))
    g = UF_GEOM
    A = math.pi / 4 * g["D"] ** 2
    T0u, T0d = float(d.station_mean("up")[0]), float(d.station_mean("dn")[0])
    if v == "ref":
        mdot = boxcar_schedule(t, d.col("G_kgm2s"), tEnd, shift=LAG, scale=A, **BOX)
    else:
        Gc = av.loc[n, "G_" + v[1]]
        mdot = [[0.0, Gc * A], [tEnd, Gc * A]]
    if v[0] == "b":
        P_in = av.loc[n, "P1_" + v[1]]
        P2 = P_in * uf2016_p2p1()
        pin, pout = [[0.0, P_in], [tEnd, P_in]], [[0.0, P2], [tEnd, P2]]
    else:
        pin = boxcar_schedule(t, d.col("P1_kPa"), tEnd, scale=1e3, **BOX)
        pout = boxcar_schedule(t, d.col("P2_kPa"), tEnd, scale=1e3, **BOX)
    xu, xd = g["stations"]["up"], g["stations"]["dn"]
    return build_pipe_chilldown(
        L=g["L"], D=g["D"], OD=g["OD"], wall_rho=g["rho_wall"], wall_material="stainless-steel-304", closure=cl,
        fluid="Nitrogen", wall_T0=lambda x: T0u + (T0d - T0u) * (x - xu) / (xd - xu), p_in_schedule=pin,
        p_out_schedule=pout, mdot_schedule=mdot, N=N, dt=dt, end_time=tEnd, inlet_quality=0.0, inertia=True,
        roughness=g["roughness"], stations=g["stations"], settings=None, name=f"UF chilldown case {n}")


def closure_for(c, v, av):
    if v[0] == "b":
        P_in = av.loc[int(c.case_id[1:]), "P1_" + v[1]]
        return DS.get_closure(C16 + f",beta={uf_beta(0.5 * P_in * (1 + uf2016_p2p1())):.10g}", c.ctx)
    return DS.get_closure(C16, c.ctx)


def cmd_run(workers=8):
    av = averages()
    J = []
    for c in DS.uf_cases():
        n = int(c.case_id[1:])
        for v in VARIANTS:
            m = build(n, v, closure_for(c, v, av), av)
            if v == "ref":   # same config as the paper pipeline today (devset.uf_cases, res devH)
                assert config_hash(m.config) == config_hash(c.model(C16, "devH").config), c.case_id
            spec = {"dataset": "UF", "case": c.case_id, "variant": C16, "diag": v, "N": 20, "dt": 0.05}
            J.append(make_job(f"UF__{c.case_id}__{v}", m, spec, timeout=1500.0))
    run_jobs(J, TAG, max_workers=workers)


def ref_check():
    """rerun 'ref' against the stored paper runs (results_v050/<c16f tag>, res devH): max |dT| at the stations."""
    out = {}
    for c in DS.uf_cases():
        _, a = load_run(TAG, f"UF__{c.case_id}__ref")
        _, p = load_run(PAPER_TAG, f"UF__{c.case_id}__devH")
        out[c.case_id] = max(float(np.max(np.abs(np.interp(p["t"], a["t"], S.model_at(a, z)) - S.model_at(p, z))))
                             for z in c.stations.values())
    return out


def write_pred(v):
    """score.py prediction files (t_s, Tw_up_K, Tw_dn_K) from the stored runs."""
    p = OUT / v / "pred"
    p.mkdir(parents=True, exist_ok=True)
    for c in DS.uf_cases():
        meta, a = load_run(TAG, f"UF__{c.case_id}__{v}")
        assert meta.get("status") == "ok", (c.case_id, v, meta.get("status"))
        pd.DataFrame({"t_s": a["t"], **{f"Tw_{s}_K": S.model_at(a, z) for s, z in c.stations.items()}}).to_csv(
            p / f"uf2016_case{int(c.case_id[1:]):02d}.csv", index=False)
    return p


def score(pred):
    st, missing = SC.score_all(pred, DB, ["uf2016_lowg"])
    assert not missing, missing
    st = st.drop_duplicates(["test_id", "station_id"]).reset_index(drop=True)  # score_spec lists case01/up twice
    ag = SC.aggregate(SC.score_all(pred, DB, ["uf2016_lowg"])[0])            # paper aggregate (as published)
    w = {c: (td, tm, e) for c, td, tm, e in SC._whole(st)}
    return st, ag.iloc[0], w


def cmd_report():
    av = averages()
    res, rows = {}, []
    for v in VARIANTS:
        st, ag, w = score(write_pred(v))
        st.to_csv(OUT / v / "stations.csv", index=False, float_format="%.5g")
        res[v] = (st, ag, w)
    stb, agb, _ = score(DB / "baselines" / "c16f")
    ref_st = res["ref"][0]
    assert np.allclose(stb.rms_K, ref_st.rms_K, atol=0.05), "ref != published baseline (rms)"
    for c in range(1, 11):
        tid = f"uf2016_case{c:02d}"
        r = dict(case=c, G_A=av.loc[c, "G_A"], G_B=av.loc[c, "G_B"], tcd_d=av.loc[c, "tcd_d"])
        for v in VARIANTS:
            st, _, w = res[v]
            g = st[st.test_id == tid]
            r[f"tcdm_{v}"] = g.tcd_m.max() if g.tcd_m.notna().all() else np.nan
            r[f"err_{v}"] = (w[tid][1] / w[tid][0] - 1) if tid in w and np.isfinite(w[tid][1]) else np.nan
            r[f"rms_{v}"] = g.rms_K.mean()
            r[f"out_{v}"] = "/".join(g.outcome)
        rows.append(r)
    tab = pd.DataFrame(rows)
    tab.to_csv(OUT / "per_case.csv", index=False, float_format="%.5g")
    summ = []
    for v in VARIANTS:
        st, ag, w = res[v]
        e = np.array([w[k][1] / w[k][0] - 1 for k in w])
        hit = st[st.tcd_scored & st.tcd_d.notna()]
        shift = tab[f"tcdm_{v}"] / tab["tcdm_ref"] - 1
        summ.append(dict(variant=v, label=LABEL[v], n_whole=len(e), whole_signed=float(np.mean(e)),
                         whole_abs=float(np.mean(np.abs(e))), st_signed=float(hit.tcd_err_rel.mean()),
                         st_abs=float(hit.tcd_err_rel.abs().mean()), rms_mean=float(ag.rms_mean),
                         false=int(ag["false"]), misses=int(ag.misses), J=float(ag.J),
                         model_shift_mean=float(np.nanmean(shift)), n_shift=int(shift.notna().sum())))
    summ = pd.DataFrame(summ)
    summ.to_csv(OUT / "summary.csv", index=False, float_format="%.5g")
    rc = ref_check()
    (OUT / "ref_check.json").write_text(json.dumps(rc, indent=1))
    print("ref vs stored paper runs, max |dT| [K]:", {k: round(x, 4) for k, x in rc.items()})
    print(av.round(3).to_string())
    print(tab.round(3).to_string())
    print(summ.round(4).to_string())
    plot(tab)


def plot(tab):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    vs, col = VARIANTS, ["k", "#0072B2", "#56B4E9", "#D55E00", "#E69F00"]
    w = 0.16
    k = tab[tab.tcd_d.notna()].reset_index(drop=True)
    x = np.arange(len(k))
    for i, v in enumerate(vs):
        ax[0].bar(x + (i - 2) * w, 100 * k[f"err_{v}"], w, color=col[i], label=LABEL[v])
    for j, (nm, e) in enumerate(U17_ERR.items()):
        ax[0].bar(len(k) + 0.5 + j * 0.3, 100 * e, 0.25, color="0.6",
                  label="UF-2017 blind set 2 (const G)" if j == 0 else None)
    ax[0].set_xticks(list(x) + [len(k) + 0.8], [f"UF16 c{c}" for c in k.case] + ["UF-2017 c1-3"])
    ax[0].axhline(0, color="k", lw=0.6)
    ax[0].set_ylabel("whole-section t_cd error [%]")
    ax[0].set_title("signed t_cd error vs data (cases that chill down in the data)", fontsize=9)
    ax[0].set_ylim(-35, 30)
    ax[0].legend(fontsize=6.5, loc="upper left", ncol=2)
    x = np.arange(len(tab))
    for i, v in enumerate(vs[1:], 1):
        ax[1].bar(x + (i - 2.5) * w, 100 * (tab[f"tcdm_{v}"] / tab["tcdm_ref"] - 1), w, color=col[i])
    ax[1].set_xticks(x, [f"c{c}" for c in tab.case])
    ax[1].axhline(0, color="k", lw=0.6)
    ax[1].set_ylabel("model t_cd shift vs measured-G run [%]")
    ax[1].set_title("model-vs-model shift (cases where both runs chill down)", fontsize=9)
    fig.suptitle("POST-HOC diagnostic: UF 2016 with constant time-averaged G (UF-2017 BC rule), c16f", fontsize=10)
    fig.tight_layout()
    fig.savefig(NOTE / "diag_uf_constG.png", dpi=150)


if __name__ == "__main__":
    args = sys.argv[1:] or ["run", "report"]
    if "run" in args:
        cmd_run(int(os.environ.get("OFCHILL_WORKERS", 8)))
    if "report" in args:
        cmd_report()
