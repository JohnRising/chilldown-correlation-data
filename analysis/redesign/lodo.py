"""Leave-one-data-set-out over a grid of variants (one fitted constant): for each held-out data set, choose the grid
point minimising the mean J of the other data sets; report the held-out J.  Reads results_dev/<tag>/summary_<res>.csv.

  PYTHONPATH=. .venv041/bin/python analysis/redesign/lodo.py --grid "c15:C_r=0.22" c15 "c15:C_r=0.30" [--res coarse]
"""
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
os.environ.setdefault("OFCHILL_RESULTS", "results_dev")

import pandas as pd  # noqa: E402

from ofchill import devset as DS  # noqa: E402
from ofchill.runner import RESULTS  # noqa: E402

SETS = ["UF", "F2", "Darr", "KAIST", "GRC-H2", "GRC-CH4O2", "NBS-LH2", "NBS-LH2sub", "NBS-LN2"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", nargs="+", required=True)
    ap.add_argument("--res", default="coarse")
    ap.add_argument("--tier", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--sets", nargs="+", default=SETS, help="data sets entering the fit (default: all nine)")
    a = ap.parse_args()
    rows = {}
    for v in a.grid:
        d = pd.read_csv(RESULTS / DS.tag_of(v) / (f"summary_{a.res}.csv" if a.res != "dev" else "summary.csv"))
        d = d[d.tier.isin(a.tier) & d.dataset.isin(a.sets)]
        # GRC-H2: only test 3b (tier 1, measured flow) is good data; the tier-2 constant Re-derived flow is excluded
        d = d[~((d.dataset == "GRC-H2") & (d.tier == 2))]
        # one J per data set (mean over tiers where a set appears in both, e.g. KAIST / GRC-H2)
        rows[v] = d.groupby("dataset").J.mean()
    J = pd.DataFrame(rows)
    print(J.round(3).to_string())
    print("mean J:", J.mean().round(3).to_dict())
    out = []
    for ds in J.index:
        others = J.drop(index=ds).mean()
        best = others.idxmin()
        out.append(dict(held_out=ds, chosen=best, J_held=J.loc[ds, best], J_best_possible=J.loc[ds].min()))
    o = pd.DataFrame(out)
    print(o.round(3).to_string(index=False))
    print("LODO mean J:", round(o.J_held.mean(), 3), " in-sample best mean J:", round(J.mean().min(), 3))


if __name__ == "__main__":
    main()
