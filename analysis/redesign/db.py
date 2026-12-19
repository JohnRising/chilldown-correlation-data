"""Closure redesign, step 1: data-implied boiling-curve database (no simulations).

For every good-data station: the wall heat flux removed by the fluid from the measured wall trace (lumped thin wall,
q'' = m''_w c_w(T) (-dT/dt) + q_par(T), m''_w = rho_w (OD^2 - D^2)/(4 D), NIST c_w; SS316 uses the SS304 fit),
the local fluid state (P, T_sat from the case's T_sat reference; G, x_e, T_f from a stored reference run of the 1-D
model at the station node; measured fluid T where available), and h = q''/(T_w - T_sat).

  PYTHONPATH=. OFCHILL_RESULTS=results_dev .venv041/bin/python analysis/redesign/db.py [--ref c13]
  -> analysis/redesign/out/db.pkl
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("OFCHILL_RESULTS", "results_dev")
os.environ.setdefault("OFCHILL_CLOSURE_STATE", "lagged")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402
from scipy.signal import savgol_filter  # noqa: E402

from ofchill import devscore as S  # noqa: E402
from ofchill import devset as DS  # noqa: E402
from ofchill.runner import CACHE, make_job, wall_cp  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(parents=True, exist_ok=True)

# smoothing window for dT/dt [s] per data set (data sampling: UF 15 Hz, F2/Darr ~0.05-0.1 s, GRC-H2 0.1 s,
# CH4O2 0.25 s, KAIST ~1 s, NBS hand-digitized 0.2-2 s)
WIN = {"UF": 0.5, "F2": 1.0, "Darr": 1.0, "GRC-H2": 1.0, "GRC-H2shape": 1.0, "GRC-CH4O2": 1.5, "KAIST": 5.0,
       "NBS-LH2": 2.0, "NBS-LH2sub": 2.0, "NBS-LN2": 8.0}


def geometry(case):
    """(material, rho_w, D, OD, parasitic, L) of a devset case."""
    ds = case.dataset
    if ds in ("UF", "F2", "Darr"):
        from ofchill.validate4 import UF_D, UF_OD, UF_RHO
        L = {"UF": 0.572, "F2": 0.676, "Darr": 0.572}[ds]
        return "stainless-steel-304", UF_RHO, UF_D, UF_OD, None, L
    if ds.startswith("NBS"):
        from ofchill.validate4 import NBS_D, NBS_L, NBS_OD, NBS_RHO
        return "ofhc-copper", NBS_RHO, NBS_D, NBS_OD, None, NBS_L
    from ofchill import expansion as EX
    if ds == "KAIST":
        cs = EX.kaist_cases()
    elif ds.startswith("GRC-H2"):
        cs = EX.grch2_cases(sens=False)
    else:
        cs = [c for c in EX.ch4o2_cases(sens=False) if c.variant == "primary"]
    c = next(c for c in cs if c.case_id == case.case_id)
    return "stainless-steel-304", c.wall_rho, c.D, c.OD, c.parasitic, c.L


def ref_run(case, variant="c13", res="dev"):
    """stored reference run of the case (cache lookup by config hash; None if not run)."""
    try:
        job = make_job("x", case.model(variant, res), {})
    except Exception as e:  # pragma: no cover
        print("ref build failed", case.key, e)
        return None
    p = CACHE / f"{job['hash']}.npz"
    return dict(np.load(p)) if p.exists() else None


def implied_q(t, T, win, mat, mpp, par, pchip=False):
    """uniform grid, smoothed T and q'' [W/m2 inner area]."""
    t, T = S._clean(t, T)
    dt = max(float(np.median(np.diff(t))), 0.05)
    tu = np.arange(t[0], t[-1] + 1e-9, dt)
    Tu = PchipInterpolator(t, T)(tu) if pchip else np.interp(tu, t, T)
    w = max(5, int(round(win / dt)) | 1)
    w = min(w, len(tu) - (1 - len(tu) % 2))
    Ts = savgol_filter(Tu, w, 2)
    dTdt = savgol_filter(Tu, w, 2, deriv=1, delta=dt)
    q = -mpp * wall_cp(mat, Ts) * dTdt
    if par:
        q0, hp, Ta = par
        q = q + q0 + hp * (Ta - Ts)
    return tu, Ts, q, dTdt


def build(variant="c13", res="dev", sets=None):
    cases = DS.all_cases(sets, (1, 2)) + ([c for c in DS.grch2_shape_cases()] if not sets or "grch2shape" in sets else [])
    if os.environ.get("OFCHILL_LOWG_WINDOW", "1") != "0":     # low-g data after the window are not used
        from ofchill.lowg_score import windowed
        cases = [windowed(c) for c in cases]
    rows = []
    for c in cases:
        mat, rho, D, OD, par, L = geometry(c)
        mpp = rho * (OD**2 - D**2) / (4 * D)
        a = ref_run(c, variant, res)
        tf_meas = {}
        if c.dataset == "KAIST" and c.tier == 1:
            from ofchill.expansion import KD
            fn = {"LN2_case6": "fig2-8_LN2_case6", "LAr_case12": "fig2-9_LAr_case12", "LOX_case1": "fig2-10_LOX_case1"}
            raw = pd.read_csv(KD / f"{fn[c.case_id]}.csv", comment="#")
            for s in ("A", "B"):
                if f"Tf_{s}_K" in raw:
                    tf_meas[s] = (raw.t_s.values, raw[f"Tf_{s}_K"].values)
        for st, z in c.stations.items():
            dd = c.data[st]
            td, Td = dd.t_s.to_numpy(float), dd.T_K.to_numpy(float)
            if "flag" in dd:
                ok = dd["flag"].to_numpy() != 2
                td, Td = td[ok], Td[ok]
            if len(td) < 8:
                continue
            tu, Tu, q, dTdt = implied_q(td, Td, WIN.get(c.dataset, 1.0), mat, mpp, par,
                                        pchip=c.dataset.startswith("NBS"))
            Ts = S.tsat_on(tu, c.tsat.get(st))
            r = pd.DataFrame(dict(t=tu, Tw=Tu, q=q, dTdt=dTdt, Tsat=Ts))
            r["dTsat"] = r.Tw - r.Tsat
            # quench / t_cd of the data trace
            tcd = S.tcd(td, Td, c.tsat.get(st))
            w = max(1.0, 2.0 * float(np.median(np.diff(td))))
            tq, Tk = S.quench_v2(td, Td, w, tcd)
            r["tcd_d"], r["tq_d"], r["Tknee_d"] = tcd, tq, Tk
            r["dataset"], r["case"], r["station"], r["tier"] = c.dataset, c.case_id, st, c.tier
            r["fluid"], r["orient"], r["g"], r["D"], r["z"], r["L"] = (c.fluid, c.ctx.orientation or "none", c.ctx.g,
                                                                     D, z, L)
            r["wall"], r["mpp"] = mat, mpp
            r["P_ref"] = c.ctx.P_ref
            if a is not None:
                ta = a["t"]
                i = int(np.argmin(abs(a["wall_x"] - z)))
                A = math.pi / 4 * D**2
                fz = z / L
                Gm = ((1 - fz) * a["mdot_in"] + fz * a["mdot_out"]) / A
                for k, arr in (("P", a["fluid_P"][i]), ("Tf_m", a["fluid_T"][i]), ("x_m", a["fluid_x"][i]),
                               ("rho_m", a["fluid_rho"][i]), ("h_m", a["h"][i]), ("q_m", a["q"][i]),
                               ("Tw_m", S.model_at(a, z)), ("G", Gm), ("G_in", a["mdot_in"] / A)):
                    r[k] = np.interp(tu, ta, arr, right=np.nan)
                r["ph_m"] = np.interp(tu, ta, a["phase_code"][i].astype(float), right=np.nan)
            if st in tf_meas:
                r["Tf_meas"] = np.interp(tu, *tf_meas[st])
            rows.append(r)
            print(f"{c.key:30s} {st:5s} n={len(r)} ref={'yes' if a is not None else 'NO'}")
    db = pd.concat(rows, ignore_index=True)
    db["h"] = db.q / db.dTsat.clip(lower=1.0)
    return db


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="c13")
    ap.add_argument("--sets", nargs="+")
    ap.add_argument("--res", default="dev")
    ap.add_argument("--out", default="db.pkl")
    a = ap.parse_args()
    db = build(a.ref, a.res, sets=a.sets)
    db.to_pickle(OUT / a.out)
    print(db.groupby("dataset").size())


if __name__ == "__main__":
    main()
