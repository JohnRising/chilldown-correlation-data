"""Check of the correlation as stated in the paper (Section 3 and Table 2): a scalar implementation written from that
statement alone (originally from the step-by-step form of the same equations), compared
with the correlation used in the simulations (ofchill closure 'c16n3:C_r=0.28,K0=10') on random node states.

  PYTHONPATH=. .venv050/bin/python analysis/check_algorithm_table.py   -> results_v050/paper16/algorithm_check.md

Both use the same property fits (ofchill.props), so the two heat fluxes must agree to rounding.
"""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("OFCHILL_RESULTS", "results_v050")

from ofchill import devset as DS  # noqa: E402
from ofchill.props import fluid_props  # noqa: E402

V = "c16n3:C_r=0.28,K0=10"
C_R, K0 = 0.28, 10.0


def clip(a, lo, hi):
    return min(max(a, lo), hi)


def table3(fp, P, Tf, rho, G, Tw, node, D, z, g, vertical, Tc, Pc, M, beta):
    """Heat flux from the wall to the fluid as stated in the paper. node = (mu, k, cp) of the fluid node."""
    def h_DB(Gp, mu, k, cp):                                                         # F1
        Re = Gp * D / mu
        Nut = 0.023 * max(Re, 1e-6) ** 0.8 * (cp * mu / k) ** 0.4
        Nu = 3.66 + (Nut - 3.66) * clip((Re - 2000.0) / 2000.0, 0.0, 1.0)
        return Nu * k / D

    def NE(T, x, cK, cT):                                                            # F2
        K = min(K0 * hfg / (cK * max(T - Tsat, 1.0)), 200.0)
        x = max(x, 1e-3)
        xa = (1.0 + x ** (-K)) ** (-1.0 / K) if x >= 1.0 else x * (1.0 + x ** K) ** (-1.0 / K)
        return xa, Tsat + (x / xa - 1.0) * hfg / cT

    def h_FB(T):                                                                     # F3
        d = max(T - Tsat, 0.5)
        Tfilm = 0.5 * (T + Tsat)
        kvf, rvf, cvf = fp.vap("k", Tfilm, P), fp.vap("rho", Tfilm, P), fp.vap("cp", Tfilm, P)
        hf = C_R * math.sqrt(kv * cpv * G / D)
        if vertical and g > 0:
            hB = 0.943 * (kvf**3 * rvf * (rl - rvf) * g * (hfg + 0.4 * cvf * d) / (max(z, D) * muv * d)) ** 0.25
            hf = (hf**3 + hB**3) ** (1.0 / 3.0)
        xa, Tv = NE(T, xe, cvf, cvf)
        hd = h_DB(G * xa, muv, kv, cpv) * (T - min(Tv, T)) / d
        return max(hf, hd)

    # step 1
    Tsat, hfg, sig = float(fp.Tsat(P)), float(fp.h_fg(P)), float(fp.sigma(P))
    rl, rv = float(fp.rho_l(P)), float(fp.rho_v(P))
    mul, kl, cpl = float(fp.mu_l(P)), float(fp.k_l(P)), float(fp.cp_l(P))
    muv, kv, cpv = float(fp.mu_v(P)), float(fp.k_v(P)), float(fp.cp_v(P))
    xe = clip((1.0 / rho - 1.0 / rl) / (1.0 / rv - 1.0 / rl), 0.0, 1.0)
    dT = Tw - Tsat
    # step 2: superheated-vapor node
    if rho < rv * (1 - 2e-4):
        Tfc = max(Tf, Tsat)
        cpe = float(fp.vap("cp", 0.5 * (Tfc + Tsat), P))
        xep = 1.0 + cpe * (Tfc - Tsat) / hfg
        xa, Tv = NE(Tw, xep, float(fp.vap("cp", 0.5 * (Tw + Tsat), P)), cpe)
        n = 0.57 - 1.59 / max(z / D, 2.0)
        h = h_DB(G, *node) * max(Tw / Tf, 1.0) ** (-n) * xa**0.8
        return h * (Tw - min(Tv, Tw)) if Tw > Tf + 0.01 else h * (Tw - Tf)
    # step 3
    Tmfb = Tc + beta * (Tc - min(Tf, Tsat))
    # step 4
    if Tw >= Tmfb:
        return h_FB(Tw) * dT
    # step 5
    Gc = max(G, 5.0)
    qchf = 0.00608 * hfg * Gc * (sig * rl / (Gc * Gc * D)) ** 0.268
    hl = h_DB(G * (1.0 - xe), mul, kl, cpl)
    pr = P / Pc
    A = 55.0 * pr**0.12 * (-math.log10(pr)) ** (-0.55) * M ** (-0.5)
    lo, hi = 0.0, 1e4                                  # root of hl t + (A t)^3 = qchf by bisection
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if hl * mid + (A * mid) ** 3 < qchf else (lo, mid)
    Tchf = min(Tsat + 0.5 * (lo + hi), Tmfb - 1.0)
    # step 6
    if Tw > Tchf:
        qmfb = h_FB(Tmfb) * (Tmfb - Tsat)
        th = (Tmfb - Tw) / (Tmfb - Tchf)
        return qmfb + (qchf - qmfb) * math.sqrt(th)
    # step 7
    if dT > 0.01:
        return hl * dT + (A * dT) ** 3
    return hl * (Tw - Tf)


def main():
    rng = np.random.default_rng(7)
    want = ("UF__c8", "Darr__t31", "KAIST__LN2_case6", "KAIST__LAr_case12", "KAIST__LOX_case1", "GRC-H2__3b",
            "GRC-CH4O2__T10_LCH4_in", "NBS-LH2__fig02")
    cs = {c.key: c for c in DS.all_cases(None, (1, 2)) if c.key in want}
    out = ["# Correlation as stated in the paper (Section 3, Table 2) against the simulation correlation "
           "(analysis/check_algorithm_table.py)", "",
           "| case | orientation, g | states | regimes vapor / film / transition / nucleate / liquid | max rel. diff. of q'' |",
           "|---|---|---|---|---|"]
    worst = 0.0
    for key in want:
        c = cs[key]
        cl = DS.get_closure(V, c.ctx)
        fp = fluid_props(c.fluid)
        p = cl.params
        vertical = c.ctx.orientation == "vertical"
        g = c.ctx.g
        n, cnt, mx = 4000, [0] * 5, 0.0
        for _ in range(n):
            P = float(np.exp(rng.uniform(np.log(max(fp.Pmin, 0.6e5)), np.log(min(fp.Pmax, 0.75 * p["Pc"])))))
            Tsat, rl, rv = float(fp.Tsat(P)), float(fp.rho_l(P)), float(fp.rho_v(P))
            G = float(np.exp(rng.uniform(np.log(3.0), np.log(600.0))))
            z = float(rng.uniform(0.0, 60.0 if key.startswith("NBS") else 7.0))
            Tw = float(rng.uniform(Tsat - 3.0, 300.0))
            kind = rng.integers(0, 4)
            if kind == 0:                                   # superheated vapor
                Tf = float(rng.uniform(Tsat + 0.5, 295.0))
                rho = float(fp.vap("rho", Tf, P))
                node = tuple(float(fp.vap(k_, Tf, P)) for k_ in ("mu", "k", "cp"))
            elif kind == 3:                                 # subcooled liquid
                Tf = Tsat - float(rng.uniform(0.1, 5.0))
                rho = rl * 1.001
                node = (float(fp.mu_l(P)), float(fp.k_l(P)), float(fp.cp_l(P)))
            else:                                           # two-phase
                x = float(rng.uniform(0.0, 1.0)) ** 2
                Tf = Tsat
                rho = 1.0 / (x / rv + (1 - x) / rl)
                node = (float(fp.mu_v(P)), float(fp.k_v(P)), float(fp.cp_v(P)))
            q_t = table3(fp, P, Tf, rho, G, Tw, node, c.ctx.D, z, g, vertical, p["Tc"], p["Pc"], p["M"], p["beta"])
            h = float(cl.evaluate({"z": z}, P=P, Tw=Tw, Tf=Tf, G=G, D=c.ctx.D, rho=rho, mu=node[0], k=node[1],
                                  cp=node[2]))
            q_c = h * (Tw - Tf)
            mx = max(mx, abs(q_t - q_c) / max(abs(q_c), 1e-3))
            Tm = p["Tc"] + p["beta"] * (p["Tc"] - min(Tf, Tsat))
            cnt[0 if rho < rv * (1 - 2e-4) else 1 if Tw >= Tm else 4 if Tw - Tsat <= 0.01 else 2 if q_c > 0 and
                Tw > Tm - 0.5 * (Tm - Tsat) else 3] += 1
        worst = max(worst, mx)
        out.append(f"| {key} | {c.ctx.orientation}, {g:.3g} | {n} | {' / '.join(map(str, cnt))} | {mx:.2e} |")
        print(out[-1], flush=True)
    out += ["", f"Largest relative difference: {worst:.2e}. (The regime counts are approximate: transition and "
                "nucleate are split at the middle of the interval between T_sat and T_MFB.)"]
    d = ROOT / os.environ["OFCHILL_RESULTS"] / "paper16"
    d.mkdir(parents=True, exist_ok=True)
    (d / "algorithm_check.md").write_text("\n".join(out) + "\n")
    print(out[-1])


if __name__ == "__main__":
    main()
