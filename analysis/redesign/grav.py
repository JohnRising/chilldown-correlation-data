"""Closure redesign, step 5 (gravity term): data-implied renewal coefficient per data set / case and a-priori
evaluation of gravity-term candidates for the film-boiling law on the film branch of the data-implied database.

  PYTHONPATH=. .venv041/bin/python analysis/redesign/grav.py [--db dba_c15.pkl]

C_data = h_sat / sqrt(k_v cp_v G / D) (saturated-vapour properties, h_sat = q''/(T_w - T_sat)), film branch
(T_w > knee + 8 K), two-phase HEM nodes of the reference run.  Candidates (h_r = C_r sqrt(k_v cp_v G/D)):
  c15     vertical tubes: (h_r^3 + h_Bv^3)^(1/3), h_Bv = 0.943 [k^3 rho_v (rho_l - rho_v) g h_fg'/(z mu dT)]^(1/4)
          (film-temperature vapour props, h_fg' = h_fg + 0.4 cp dT); horizontal / low g: h_r
  G1      as c15 + horizontal tubes with g > 0: perimeter average of a buoyancy-thinned lower half and an unaffected
          upper half: 0.5 [(h_r^3 + h_Bh^3)^(1/3) + h_r], h_Bh = 0.62 [... /(D mu dT)]^(1/4)  (no new constant)
  G1f     as G1 but full perimeter: (h_r^3 + h_Bh^3)^(1/3) in horizontal tubes
  G3      as G1f with the gravity terms scaled by c_g (one new constant)
  Ri      h_r (1 + a Ri)^(1/4) with Ri = g D (rho_l - rho_v) rho_v / G^2, all orientations, low g -> 0 (one constant)
Fitting set: UF, F2, Darr, KAIST (all cases); constants by minimising the mean over data sets of the log-RMS.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize, minimize_scalar

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

OUT = HERE / "out"
FIT = ["UF", "F2", "Darr", "KAIST"]
DISC = ["GRC-H2", "GRC-CH4O2", "NBS-LH2", "NBS-LH2sub", "NBS-LN2"]


def film_frame(d: pd.DataFrame) -> pd.DataFrame:
    m = d.film & (d.h > 1) & ~d.vapnode & (d.dataset != "GRC-H2shape") & d.Gs.notna()
    f = d[m].copy()
    f["S"] = np.sqrt(f.k_v * f.cp_v * f.Gs / f.D)
    f["C_data"] = f.h / f.S
    dT = f.dTsat.clip(lower=0.5)
    hfgp = f.h_fg + 0.4 * f.cp_vf * dT
    core = f.k_vf**3 * f.rho_vf * (f.rho_l - f.rho_vf) * f.g * hfgp / (f.mu_vf * dT)
    f["hBh"] = np.where(f.orient == "horizontal", 0.62 * (core / f.D) ** 0.25, 0.0)
    f["hBv"] = np.where(f.orient == "vertical", 0.943 * (core / np.maximum(f.z, f.D)) ** 0.25, 0.0)
    f["Ri"] = np.where(f.orient != "none", f.g * f.D * (f.rho_l - f.rho_v) * f.rho_v / f.Gs**2, 0.0)
    gg = f.g.where(f.g > 0, np.nan)
    # liquid Froude number (closures.py c16g): Fr_l = G (1 - x)/(rho_l sqrt(g D)); gate 1/(1 + Fr_l^2), 0 at g = 0
    Frl = f.Gs * (1 - f.x.clip(0, 1)) / (f.rho_l * np.sqrt(gg * f.D))
    f["gate"] = np.where(f.g > 0, 1 / (1 + Frl**2), 0.0)
    # KAIST: separate the fluids for reporting
    f["set"] = np.where(f.dataset == "KAIST", "KAIST-" + f.fluid.str[:2], f.dataset)
    return f


def law(f, name, C, a=1.0):
    hr = C * f.S.values
    hv = a * f.hBv.values if name in ("G3",) else f.hBv.values
    hh = a * f.hBh.values if name == "G3" else f.hBh.values
    cube = lambda x, y: (x**3 + y**3) ** (1 / 3)  # noqa: E731
    if name == "c15":
        return np.where(f.orient == "vertical", cube(hr, hv), hr)
    if name == "G1":
        return np.where(f.orient == "vertical", cube(hr, hv),
                        np.where(f.orient == "horizontal", 0.5 * (cube(hr, hh) + hr), hr))
    if name in ("G1f", "G3"):
        return np.where(f.orient == "vertical", cube(hr, hv), np.where(f.orient == "horizontal", cube(hr, hh), hr))
    if name == "Ri":
        return hr * (1 + a * f.Ri.values) ** 0.25
    if name == "Fl":   # gravity level factor 1 + (F - 1)(g/9.81)^(1/4) on h_r, + vertical Bromley(z); a = F
        hr = hr * (1 + (a - 1) * (f.g.values / 9.81) ** 0.25)
        return np.where(f.orient == "vertical", cube(hr, hv), hr)
    if name == "Fg":   # Froude-gated factor 1 + (F_g - 1)/(1 + Fr_l^2) on h_r, + vertical Bromley(z); a = F_g
        hr = hr * (1 + (a - 1) * f.gate.values)
        return np.where(f.orient == "vertical", cube(hr, hv), hr)
    raise ValueError(name)


def score(f, name, C, a=1.0, sets=FIT):
    lr = np.log(f.h.values / law(f, name, C, a))
    out = {}
    for s, idx in f.groupby("dataset").indices.items():
        if s in sets:
            out[s] = np.sqrt(np.mean(lr[idx] ** 2))
    return float(np.mean(list(out.values())))


def per_set(f, name, C, a=1.0):
    lr = np.log(f.h.values / law(f, name, C, a))
    rows = {}
    for s, idx in f.groupby("set").indices.items():
        rows[s] = f"{np.exp(np.median(lr[idx])):.2f}/{np.sqrt(np.mean(lr[idx] ** 2)):.2f}"
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="dba_c15.pkl")
    a = ap.parse_args()
    d = pd.read_pickle(OUT / a.db)
    f = film_frame(d)
    pd.set_option("display.width", 250)
    # data-implied renewal coefficient
    g = f.groupby("set")
    tab = pd.DataFrame({"n": g.size(), "C_med": g.C_data.median(), "C_q25": g.C_data.quantile(0.25),
                        "C_q75": g.C_data.quantile(0.75), "G_med": g.Gs.median(), "Ri_med": g.Ri.median(),
                        "hBh/S": (g.hBh.median() / g.S.median()), "hBv/S": (g.hBv.median() / g.S.median())})
    print("data-implied C = h_sat / sqrt(k_v cp_v G/D), film branch, two-phase HEM nodes\n", tab.round(3))
    pc = f.groupby(["dataset", "case"]).C_data.median().round(3)
    print("\nper case\n", pc.to_string())
    res = {}
    for name in ("c15", "G1", "G1f"):
        r = minimize_scalar(lambda C: score(f, name, C), bounds=(0.1, 0.6), method="bounded")
        res[name] = (r.x, 1.0, r.fun)
    for name, a0 in (("G3", 0.5), ("Ri", 0.5), ("Fl", 1.2), ("Fg", 1.2)):
        r = minimize(lambda v: score(f, name, v[0], v[1]), x0=[0.25, a0], method="Nelder-Mead")
        res[name] = (r.x[0], r.x[1], r.fun)
    rows = []
    for name, (C, aa, J) in res.items():
        row = {"law": name, "C_r": round(C, 3), "a": round(aa, 3), "fit logRMS": round(J, 3),
               "disc logRMS": round(score(f, name, C, aa, DISC), 3)}
        row.update(per_set(f, name, C, aa))
        rows.append(row)
    # c15 as is (C_r 0.28)
    row = {"law": "c15 (0.28)", "C_r": 0.28, "a": 1.0, "fit logRMS": round(score(f, "c15", 0.28), 3),
           "disc logRMS": round(score(f, "c15", 0.28, 1.0, DISC), 3)}
    row.update(per_set(f, "c15", 0.28))
    rows.insert(0, row)
    print("\nlaws: data/law median ratio / log-RMS per set (constants fitted on UF, F2, Darr, KAIST)")
    print(pd.DataFrame(rows).set_index("law").T.to_string())


if __name__ == "__main__":
    main()


def plot_cases(f, out=HERE / "figs" / "grav_C_per_case.png"):
    """data-implied C per case, grouped low g / 1-g horizontal / 1-g vertical / discussion sets."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    order = ["UF", "F2", "KAIST", "Darr", "GRC-H2", "GRC-CH4O2", "NBS-LN2", "NBS-LH2sub"]
    g = f.groupby(["dataset", "case"]).agg(C=("C_data", "median"), q1=("C_data", lambda x: x.quantile(0.25)),
                                         q3=("C_data", lambda x: x.quantile(0.75)), fl=("fluid", "first"))
    fig, ax = plt.subplots(figsize=(12, 4.5))
    xt, xl, i = [], [], 0
    for ds in order:
        if ds not in g.index.get_level_values(0):
            continue
        gg = g.loc[ds]
        for case, r in gg.iterrows():
            col = "tab:blue" if ds in FIT else "0.5"
            ax.errorbar(i, r.C, yerr=[[r.C - r.q1], [r.q3 - r.C]], fmt="o", color=col, ms=4, lw=0.8)
            xt.append(i)
            xl.append(f"{ds} {case}"[:22])
            i += 1
        i += 1
    ax.axhline(0.26, color="tab:red", lw=1, ls="--", label="c15 / final C_r = 0.26 (simulation fit, fitting set)")
    ax.set_xticks(xt)
    ax.set_xticklabels(xl, rotation=90, fontsize=6)
    ax.set_ylabel("C = h_sat / sqrt(k_v cp_v G / D)")
    ax.set_title("data-implied renewal coefficient per case (film branch, median and IQR); blue = fitting set")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out, dpi=100)
    print(out)
