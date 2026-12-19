"""Closure redesign, step 2: augment the data-implied database with properties and dimensionless groups; branch
masks; scatter plots of the film-branch heat transfer against candidate groups.

  PYTHONPATH=. .venv041/bin/python analysis/redesign/apriori.py augment     -> out/dba.pkl
  PYTHONPATH=. .venv041/bin/python analysis/redesign/apriori.py plots       -> figs/film_*.png
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import props as PR  # noqa: E402

OUT = HERE / "out"
FIG = HERE / "figs"
DSCOL = {"UF": "tab:blue", "F2": "tab:cyan", "Darr": "tab:green", "KAIST": "tab:red", "GRC-H2": "tab:purple",
         "GRC-H2shape": "violet", "GRC-CH4O2": "tab:orange", "NBS-LH2": "tab:brown", "NBS-LH2sub": "peru",
         "NBS-LN2": "tab:olive"}


def augment(db: pd.DataFrame) -> pd.DataFrame:
    out = []
    for fl, g in db.groupby("fluid"):
        g = g.copy()
        P = g.P.fillna(g.P_ref).to_numpy()
        s = PR.sat(fl, P)
        for k, v in s.items():
            if k != "P":
                g[k] = v
        g["Tsat_P"] = s["Tsat"]
        Tfi = 0.5 * (g.Tw.to_numpy() + g.Tsat.to_numpy())
        v = PR.vap(fl, P, Tfi)
        for k in ("rho", "k", "mu", "cp"):
            g[f"{k}_vf"] = v[k]
        Tc, Pc, M = PR.crit(fl)
        g["Tc"], g["Pc"], g["M"] = Tc, Pc, M
        out.append(g)
    d = pd.concat(out).sort_index()
    G = d.G.fillna(d.G_in).clip(lower=1.0)
    d["Gs"] = G
    d["x"] = d.x_m.where(d.x_m.notna(), np.where(d.Tf_m > d.Tsat + 0.5, 1.0, 0.0))
    d["vapnode"] = d.x_m.isna() & (d.Tf_m > d.Tsat + 0.5)
    d["Re_v"] = G * d.D / d.mu_v
    d["Re_l"] = G * d.D / d.mu_l
    d["Pr_v"] = d.cp_v * d.mu_v / d.k_v
    d["Nu_v"] = d.h * d.D / d.k_v
    d["Nu_vf"] = d.h * d.D / d.k_vf
    d["Ja"] = d.cp_vf * d.dTsat / d.h_fg
    d["We"] = G**2 * d.D / (d.rho_l * d.sigma)
    # onset: wall has dropped 3 K from its initial value
    d["T0"] = d.groupby(["dataset", "case", "station"]).Tw.transform("first")
    on = d.Tw < d.T0 - 3.0
    d["started"] = on.groupby([d.dataset, d.case, d.station]).cummax()
    knee = d.Tknee_d.where(d.Tknee_d.notna(), d.Tsat + 30.0)
    d["film"] = d.started & (d.Tw > knee + 8.0) & (d.q > 0)
    d["post"] = d.Tw < d.Tknee_d.fillna(-1) - 3
    return d


def thin(f, n=60):
    rk = f.groupby(["dataset", "case", "station"]).cumcount()
    sz = f.groupby(["dataset", "case", "station"]).Tw.transform("size")
    return f[(rk % np.maximum(1, sz // n)) == 0]


def plots(d: pd.DataFrame):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f = d[d.film & (d.dataset != "GRC-H2shape") & (d.h > 1)]
    # thin out
    f = thin(f)
    fig, axs = plt.subplots(2, 3, figsize=(17, 10))
    pairs = [("Re_v", "Nu_v", "Re_v = G D/mu_v,sat", "Nu = h D / k_v,sat"),
             ("Re_v", "Nu_vf", "Re_v", "Nu_f = h D / k_v,film"),
             ("x", "Nu_v", "x_e (c13 HEM)", "Nu_v,sat"),
             ("dTsat", "h", "T_w - T_sat", "h_sat"),
             ("Gs", "h", "G", "h_sat"),
             ("z", "h", "z [m]", "h_sat")]
    for ax, (xa, ya, xl, yl) in zip(axs.flat, pairs):
        for ds, g in f.groupby("dataset"):
            ax.scatter(g[xa], g[ya], s=4, color=DSCOL.get(ds, "k"), label=ds, alpha=0.6)
        if xa not in ("x",):
            ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel(xl)
        ax.set_ylabel(yl)
        ax.grid(alpha=0.3, which="both")
    axs[0, 0].legend(fontsize=7, markerscale=3)
    fig.suptitle("film-branch data-implied heat transfer (T_w > knee + 8 K)")
    fig.tight_layout()
    fig.savefig(FIG / "film_groups.png", dpi=90)
    print(FIG / "film_groups.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "augment":
        d = augment(pd.read_pickle(OUT / "db.pkl"))
        d.to_pickle(OUT / "dba.pkl")
        print(d.groupby("dataset")[["film", "vapnode"]].mean())
    elif cmd == "plots":
        plots(pd.read_pickle(OUT / "dba.pkl"))
