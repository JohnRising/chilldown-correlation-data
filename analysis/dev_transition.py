"""Sensitivity of the fitting-set results to the exponent of the transition-boiling interpolation
(q = q_MFB + (q_CHF - q_MFB) theta^m): the correlation (m = 1/2) against a linear interpolation (m = 1).

  OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged .venv050/bin/python -m ofchill.devset run --res devH \
      --variant "c16n3:C_r=0.28,K0=10,m=1" --sets uf f2 darr kaist --no-plots
  PYTHONPATH=analysis:. .venv050/bin/python analysis/dev_transition.py   -> results_v050/paper16/transition_m.csv
"""
import numpy as np
import pandas as pd

import paper_c16 as P

FITSETS = ("uf", "f2", "darr", "kaist")


def main():
    rows, st = [], {}
    for lab, v in (("m=0.5", P.C16), ("m=1", P.C16 + ",m=1")):
        s, runs, _ = P.load(v, sets=FITSETS)
        assert (runs.status == "ok").all(), runs[runs.status != "ok"]
        st[lab] = s
        a = P.agg(s)
        for ds in P.FIT:
            rows.append(dict(m=lab, dataset=ds, rms=a.loc[ds].rms_mean, tcd=a.loc[ds].tcd_whole_MARE, J=a.loc[ds].J))
    d = pd.DataFrame(rows)
    d.to_csv(P.OUT / "transition_m.csv", index=False, float_format="%.4g")
    print(d.pivot(index="dataset", columns="m", values=["rms", "tcd", "J"]).loc[P.FIT].round(3).to_string())
    print("mean", d.groupby("m")[["rms", "tcd", "J"]].mean().round(4).to_string())
    k = ["dataset", "case", "station"]
    j = st["m=0.5"].merge(st["m=1"], on=k, suffixes=("_a", "_b"))
    j["drms"] = j.rms_K_b - j.rms_K_a
    j["dtcd"] = (j.tcd_m_b - j.tcd_m_a) / j.tcd_d_a
    print("station RMS change (K): max |.|", np.nanmax(abs(j.drms)), "; station t_cd change / data t_cd: max |.|",
          np.nanmax(abs(j.dtcd)))
    print(j.loc[abs(j.drms) > 1.0, k + ["rms_K_a", "rms_K_b", "tcd_m_a", "tcd_m_b", "tcd_d_a"]].round(2).to_string())


if __name__ == "__main__":
    main()
