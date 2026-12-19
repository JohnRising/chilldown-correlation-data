"""Vectorised fluid properties for the a-priori closure evaluation (CoolProp, cached on a (P, T) grid per fluid)."""
from __future__ import annotations

import functools

import numpy as np
import CoolProp.CoolProp as CP


def pmin(fluid):
    return max(5e4, 1.05 * CP.PropsSI("ptriple", fluid))


@functools.lru_cache(maxsize=None)
def _sat_table(fluid, P0, P1, n=200):
    P = np.geomspace(P0, P1, n)
    out = {"P": P}
    for k, (q, key) in dict(Tsat=(0, "T"), rho_l=(0, "D"), rho_v=(1, "D"), h_l=(0, "H"), h_v=(1, "H"), mu_l=(0, "V"),
                            mu_v=(1, "V"), k_l=(0, "L"), k_v=(1, "L"), cp_l=(0, "C"), cp_v=(1, "C"),
                            sigma=(0, "I")).items():
        out[k] = np.array([CP.PropsSI(key, "P", p, "Q", q, fluid) for p in P])
    out["h_fg"] = out["h_v"] - out["h_l"]
    return out


def sat(fluid, P):
    """dict of saturation properties at P (array)."""
    P = np.asarray(P, float)
    tab = _sat_table(fluid, pmin(fluid), 2.5e6 if fluid != "Hydrogen" else 1.2e6)
    lp = np.log(np.clip(P, tab["P"][0], tab["P"][-1]))
    return {k: np.interp(lp, np.log(tab["P"]), v) for k, v in tab.items() if k != "P"} | {"P": P}


@functools.lru_cache(maxsize=None)
def _vap_table(fluid, nP=60, nT=160):
    Tc = CP.PropsSI("Tcrit", fluid)
    Pmax = 2.5e6 if fluid != "Hydrogen" else 1.2e6
    P = np.geomspace(pmin(fluid), Pmax, nP)
    tab = {k: np.full((nP, nT), np.nan) for k in ("rho", "k", "mu", "cp", "h")}
    Tgrid = np.zeros((nP, nT))
    for i, p in enumerate(P):
        Ts = CP.PropsSI("T", "P", p, "Q", 1, fluid)
        T = np.geomspace(Ts + 0.05, 320.0, nT)
        Tgrid[i] = T
        for k, key in (("rho", "D"), ("k", "L"), ("mu", "V"), ("cp", "C"), ("h", "H")):
            tab[k][i] = [CP.PropsSI(key, "P", p, "T", t, fluid) for t in T]
    return P, Tgrid, tab, Tc


def vap(fluid, P, T):
    """superheated-vapour properties at (P, T) (T clipped to >= T_sat + 0.05 K): rho, k, mu, cp."""
    Pg, Tg, tab, _ = _vap_table(fluid)
    P = np.atleast_1d(np.asarray(P, float))
    T = np.atleast_1d(np.asarray(T, float))
    P, T = np.broadcast_arrays(P, T)
    lp = np.log(np.clip(P, Pg[0], Pg[-1]))
    fi = np.interp(lp, np.log(Pg), np.arange(len(Pg)))
    i0 = np.clip(np.floor(fi).astype(int), 0, len(Pg) - 2)
    w = fi - i0
    out = {}
    for k in tab:
        r = []
        for ii in (i0, i0 + 1):
            # interpolate in log T along each row
            vals = np.empty_like(T)
            for j in np.unique(ii):
                m = ii == j
                vals[m] = np.interp(np.log(np.clip(T[m], Tg[j][0], Tg[j][-1])), np.log(Tg[j]), tab[k][j])
            r.append(vals)
        out[k] = (1 - w) * r[0] + w * r[1]
    return out


def crit(fluid):
    return CP.PropsSI("Tcrit", fluid), CP.PropsSI("pcrit", fluid), 1e3 * CP.PropsSI("molar_mass", fluid)


def db(G, D, mu, k, cp):
    """OpenFLUME / closures.dittus_boelter (Nu 3.66 laminar, blend 2000-4000)."""
    Re = np.maximum(G * D / mu, 1e-6)
    nu_t = 0.023 * Re**0.8 * (cp * mu / k) ** 0.4
    nu = 3.66 + (nu_t - 3.66) * np.clip((Re - 2000.0) / 2000.0, 0, 1)
    return nu * k / D
