"""Compare stored runs of two results folders run by run id (same tag, same run id): are the solutions bit-identical?

  .venv052/bin/python analysis/compare_versions.py results_v050 results_v052 [--after "2026-12-17 11:40:23"] [--out f.csv]

Only runs of the first folder whose cache file is newer than --after are compared (the 0.5.0 runs made under CoolProp
7.2.0). Per run: identical (every array equal bit for bit), or the largest absolute difference of the wall temperature
and the arrays that differ.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd


def index(root: Path):
    out = {}
    for p in root.glob("*/index.json"):
        for rid, v in json.loads(p.read_text()).items():
            out[(p.parent.name, rid)] = v["hash"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--after", default="2026-12-17 11:40:23")
    ap.add_argument("--out")
    a = ap.parse_args()
    A, B = Path(a.a), Path(a.b)
    t0 = datetime.strptime(a.after, "%Y-%m-%d %H:%M:%S").timestamp()
    ia, ib = index(A), index(B)
    rows = []
    for key in sorted(set(ia) & set(ib)):
        pa, pb = A / "_cache" / f"{ia[key]}.npz", B / "_cache" / f"{ib[key]}.npz"
        if not (pa.exists() and pb.exists()):
            continue
        r = dict(tag=key[0], run_id=key[1], dataset=key[1].split("__")[0], a_after=pa.stat().st_mtime > t0)
        if r["a_after"]:
            za, zb = np.load(pa), np.load(pb)
            diff = [k for k in za.files if k not in zb.files or za[k].shape != zb[k].shape
                    or not np.array_equal(za[k], zb[k], equal_nan=True)]
            r["identical"] = not diff
            r["arrays_differ"] = " ".join(diff)
            if "wall_T" in diff and za["wall_T"].shape == zb["wall_T"].shape:
                r["max_dTw_K"] = float(np.nanmax(abs(za["wall_T"] - zb["wall_T"])))
        rows.append(r)
    d = pd.DataFrame(rows)
    if a.out:
        d.to_csv(a.out, index=False)
    c = d[d.a_after]
    print(f"{len(d)} common runs, {len(c)} with {A} newer than {a.after}")
    print(c.groupby(["dataset"]).identical.agg(["size", "sum"]).rename(columns={"size": "runs", "sum": "identical"}))
    if (~c.identical.astype(bool)).any():
        print(c[~c.identical.astype(bool)][["tag", "run_id", "max_dTw_K", "arrays_differ"]].to_string(index=False))


if __name__ == "__main__":
    main()
