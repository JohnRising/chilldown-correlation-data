"""Per-data-set comparison table (station rms / whole-section t_cd MARE / J) for a list of variants, split into the
fitting set (UF, F2, Darr, KAIST t1+t2) and the discussion set; one J per data set (mean over tiers); GRC-H2 tier 1
(3b) and tier 2 reported separately.

  PYTHONPATH=. .venv041/bin/python analysis/redesign/table16.py --variants "c15:C_r=0.28" c16g ... [--res coarse] [--md out.md]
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

FIT = ["UF", "F2", "Darr", "KAIST"]
DISC = ["GRC-H2 3b", "GRC-H2 t2", "GRC-CH4O2", "NBS-LH2", "NBS-LH2sub", "NBS-LN2"]


def load(v, res):
    f = RESULTS / DS.tag_of(v) / (f"summary_{res}.csv" if res != "dev" else "summary.csv")
    if not f.exists():
        return None
    d = pd.read_csv(f)
    d = d[~d.dataset.str.startswith("TIER")]
    d["set"] = d.dataset
    d.loc[(d.dataset == "GRC-H2") & (d.tier == 1), "set"] = "GRC-H2 3b"
    d.loc[(d.dataset == "GRC-H2") & (d.tier == 2), "set"] = "GRC-H2 t2"
    return d.groupby("set")[["rms_mean", "tcd_whole_MARE", "J"]].mean()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", nargs="+", required=True)
    ap.add_argument("--res", default="coarse")
    ap.add_argument("--md")
    a = ap.parse_args()
    tabs = {v: load(v, a.res) for v in a.variants}
    lines = []
    for title, sets in (("fitting set", FIT), ("discussion set", DISC)):
        rows = []
        for s in sets:
            r = {"set": s}
            for v, t in tabs.items():
                if t is not None and s in t.index:
                    x = t.loc[s]
                    rms = "-" if pd.isna(x.rms_mean) else f"{x.rms_mean:.1f}"
                    r[v] = f"{rms} / {x.tcd_whole_MARE:.3f} / {x.J:.2f}"
                else:
                    r[v] = ""
            rows.append(r)
        mean = {"set": "mean J"}
        for v, t in tabs.items():
            if t is not None:
                ok = [s for s in sets if s in t.index]
                mean[v] = f"{t.loc[ok].J.mean():.3f} ({len(ok)} sets)"
        rows.append(mean)
        df = pd.DataFrame(rows)
        lines += [f"### {title} (station rms K / whole-section t_cd MARE / J), res {a.res}", "",
                  df.to_markdown(index=False), ""]
    txt = "\n".join(lines)
    print(txt)
    if a.md:
        Path(a.md).write_text(txt)


if __name__ == "__main__":
    main()
