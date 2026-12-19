"""Expression check of the paper correlation (c16f): the coefficient OpenFLUME reports for the solver expression
equals the numpy evaluation of the same correlation on the reported state.

  .venv050/bin/python analysis/check_expr_c16.py   -> results_v050/paper16/expr_check.md

Tiny networks (one fluid node, one wall node) with vapor, two-phase and liquid inflow in the UF (low g), KAIST
(horizontal 1 g, nitrogen), GRC (vertical 1 g, hydrogen) contexts; a short UF network run (case 8, N = 10).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("OFCHILL_RESULTS", "results_v050")

from ofchill import devset as DS  # noqa: E402
from ofchill.verify import closure_vs_numpy, closure_vs_numpy_uf  # noqa: E402

V = "c16n3:C_r=0.28,K0=10"


def main():
    out = ["# Expression check, c16f (analysis/check_expr_c16.py)", ""]
    ctxs = {c.key: c for c in DS.all_cases(["uf", "kaist", "grch2"]) if c.key in ("UF__c8", "KAIST__LN2_case6",
                                                                                 "GRC-H2__3b")}
    for key, c in ctxs.items():
        cl = DS.get_closure(V, c.ctx)
        kw = dict(fluid=c.fluid, D=c.ctx.D)
        if c.fluid == "Hydrogen":
            kw.update(P_in=1.6e5, P_out=1.55e5, mdot=0.003, Tf0=60.0, Tw0=200.0)
        inlets = ({"temperature": 150.0 if c.fluid != "Hydrogen" else 60.0}, {"quality": 0.3}, {"quality": 0.0})
        for inlet in inlets:
            r = closure_vs_numpy(cl, inlet, **kw)
            out.append(f"| {key} | {inlet} | converged {r['converged']} | phases {sorted(set(r['phase'] or []))} | "
                       f"max rel err {r['max_rel_err']:.3g} | expr {r['expr_len']} chars |")
            print(out[-1], flush=True)
    cl = DS.get_closure(V, ctxs["UF__c8"].ctx)
    r = closure_vs_numpy_uf(cl, case_no=8, end_time=20.0, N=10, dt=0.1)
    out += ["", f"UF case 8 network run (N=10, dt=0.1 s, 20 s): max rel err {r['max_rel_err']:.3g}, p99 "
                f"{r['p99_rel_err']:.3g}, n {r['n']} conductor-steps, phases {r['phases']}, h {r['h_range']}"]
    print(out[-1])
    p = ROOT / os.environ["OFCHILL_RESULTS"] / "paper16"
    p.mkdir(parents=True, exist_ok=True)
    (p / "expr_check.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
