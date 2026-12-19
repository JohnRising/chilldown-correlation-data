"""KAIST full-history cases with the measured flow and pressure histories as boundary conditions instead of the
table averages: do the flat sections of the far station remain?  (Supplement, section on the KAIST flat sections.)

  OFCHILL_RESULTS=results_v050/kaist_bc_measured OFCHILL_CLOSURE_STATE=lagged OFCHILL_KAIST_BC=measured \
      .venv050/bin/python -m ofchill.devset run --res devH --variant "c16n3:C_r=0.28,K0=10" --sets kaist --tier 1 --no-plots
  PYTHONPATH=analysis:. .venv050/bin/python analysis/dev_kaist_bc.py   -> results_v050/paper16/kaist_bc_measured.csv
"""
import os

BASE = os.environ.get("OFCHILL_RESULTS_BASE", "results_v050")
os.environ["OFCHILL_RESULTS"] = f"{BASE}/kaist_bc_measured"
os.environ["OFCHILL_CLOSURE_STATE"] = "lagged"
os.environ["OFCHILL_KAIST_BC"] = "measured"

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import paper_c16 as P  # noqa: E402
from ofchill import devset as DS  # noqa: E402


def main():
    cs = [c for c in DS.kaist_cases() if c.tier == 1]
    st, runs, a = DS.collect(P.C16, "devH", cs)
    assert (runs.status == "ok").all()
    rows = []
    A = np.pi / 4 * P.WALL["KAIST"][0] ** 2
    for c in cs:
        r = a[c.key]
        t, x = r["t"], r["wall_x"]
        _, i0, i1 = P.starved(r)
        M = (r["fluid_rho"] * np.gradient(x)[:, None] * A).sum(0)
        iB = int(np.argmin(abs(x - max(c.stations.values()))))
        m_in = np.trapezoid(r["mdot_in"][i0:i1], t[i0:i1])
        rows.append(dict(case=c.case_id, t0=t[i0], t1=t[i1], out_in=np.trapezoid(r["mdot_out"][i0:i1], t[i0:i1]) / m_in,
                         stored=(M[i1] - M[i0]) / m_in, Tfar0=r["wall_T"][iB, i0], Tfar1=r["wall_T"][iB, i1]))
    d = pd.DataFrame(rows)
    out = os.path.join(P.ROOT, BASE, "paper16", "kaist_bc_measured.csv")
    d.to_csv(out, index=False, float_format="%.4g")
    print(d.round(3).to_string())
    print(st[["case", "station", "rms_K", "tcd_d", "tcd_m"]].round(1).to_string())


if __name__ == "__main__":
    main()
