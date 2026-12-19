"""Check the low-g window rule of the package scorer (chilldown-db-package/scoring/score.py) against the window
scoring of the paper's analysis code (ofchill/lowg_score.py), on the package baselines (OpenFLUME 0.5.2 runs).

    cd chilldown-lowg && .venv052/bin/python analysis/check_db_window.py

1. UF 2016 (paper fitting set), window on: package scorer vs results_v052/paper16/stations_c16f.csv and
   notes/paper16/summary_c16f.csv (paper pipeline, window rule on).
2. Blind set 2: package scorer with and without the window vs notes/blind_results2_v052/window/ and
   notes/blind_results2_v052/ (the archive's two modes), including the censored check.
Exit status 1 on any mismatch.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

os.environ.setdefault("OFCHILL_CLOSURE_STATE", "lagged")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "analysis"))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

PKG = ROOT / "chilldown-db-package"


def main():
    import build_database as BD
    sys.path.insert(0, str(PKG / "scoring"))
    import score as SC

    bad = 0
    pred = PKG / "baselines" / "c16f"
    # 1. UF 2016
    st, _ = SC.score_all(pred, PKG, sets=["uf2016_lowg"], window=True)
    ref = pd.read_csv(ROOT / "results_v052" / "paper16" / "stations_c16f.csv")
    ref = ref[ref.dataset == "UF"].copy()
    ref["test_id"] = ["uf2016_case%02d" % int(c[1:]) for c in ref.case]
    m = st.merge(ref, left_on=["test_id", "series"], right_on=["test_id", "station"], suffixes=("", "_ref"))
    n = 0
    for col in ("rms_K", "bias_K", "tcd_d", "tcd_m", "tq_d", "tq_m", "Tknee_d", "Tknee_m", "tcd_d_full"):
        x, y = m[col].astype(float).to_numpy(), m[col + "_ref"].astype(float).to_numpy()
        ok = (np.isnan(x) & np.isnan(y)) | np.isclose(x, y, rtol=5e-5, atol=1e-9)
        n += len(ok)
        bad += int((~ok).sum())
    bad += int((m.outcome != m.outcome_ref).sum())
    ag = SC.aggregate(st).set_index("paper_dataset").loc["UF"]
    rs = pd.read_csv(ROOT / "notes" / "paper16" / "summary_c16f.csv").set_index("dataset").loc["UF"]
    agree = {k: bool(np.isclose(float(ag[k]), float(rs[k]), rtol=5e-5) or (np.isnan(ag[k]) and np.isnan(rs[k])))
             for k in ("rms_mean", "tcd_whole_MARE", "n_whole", "misses", "false", "J")}
    bad += sum(not v for v in agree.values())
    print(f"UF 2016 window: {len(m)} of {len(ref)} stations matched, {n} values, outcomes "
          f"{int((m.outcome == m.outcome_ref).sum())}/{len(m)}; set values agree: {all(agree.values())}; "
          f"rms {ag.rms_mean:.4f} J {ag.J:.4f} (ref {rs.J:.4f}); censored checks {int((st.censored_check != '').sum())},"
          f" FAIL {int((st.censored_check == 'FAIL').sum())}")
    # 2. blind set 2
    B2 = ROOT / "notes" / "blind_results2_v052"
    for win, refd in ((False, B2), (True, B2 / "window")):
        st, _ = SC.score_all(pred, PKG, roles=["blind2"], window=win)
        ref = pd.read_csv(refd / "stations.csv")
        ref["test_id"] = [BD.tid_of(type("C", (), {"dataset": s_, "case_id": t})) for s_, t in zip(ref.set, ref.test)]
        m = st.merge(ref, left_on=["test_id", "series"], right_on=["test_id", "station"], suffixes=("", "_ref"))
        k = int(len(m) != len(ref))
        for col in ("rms_K", "bias_K", "tcd_d", "tcd_m"):
            x, y = m[col].astype(float).to_numpy(), m[col + "_ref"].astype(float).to_numpy()
            ok = (np.isnan(x) & np.isnan(y)) | np.isclose(x, y, rtol=5e-5, atol=1e-9)
            k += int((~ok).sum())
        k += int((m.outcome != m.outcome_ref).sum())
        if win:
            cr = m.censored_check_ref.fillna("").astype(str).str.split(":").str[0]
            k += int((cr != m.censored_check).sum())
            cens = st[st.censored_check != ""][["test_id", "series", "t_w", "tcd_d_full", "tcd_m", "censored_check"]]
        bad += k
        ag = SC.aggregate(st)
        print(f"blind set 2, window={win}: {len(m)} of {len(ref)} stations matched, {k} mismatches")
        print(ag[["scoring_set", "n_cases", "rms_mean", "tcd_whole_MARE", "n_whole", "misses", "false", "censored_n",
                  "censored_fail", "J"]].to_string(index=False))
        if win:
            print(cens.to_string(index=False))
    print("PASS" if bad == 0 else f"FAIL ({bad})")
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()
