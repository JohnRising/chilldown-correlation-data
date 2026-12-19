"""Model-development harness: one registry of the tier-1/2 development cases, a closure-variant registry, common
scoring (ofchill.devscore), reports and plots.  notes/model_development_plan.md, phase A.

  OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged .venv050/bin/python -m ofchill.devset <cmd> ...
    list    [--tier 1 2] [--sets ...]                                   cases, BCs, resolution (no runs)
    run     --variant spec11 [--tier 1 2] [--sets ...] [--res dev|final|N<n>dt<dt>] [--workers 4] [--only ...]
    report  --variant spec11 [--res dev]       -> results_v050/<variant>/{summary.md,summary.csv,stations.csv,runs.csv}
                                                  results_v050/plots/<variant>_<dataset>.png
    compare --variants a b ... [--res dev]     -> results_v050/compare_<a>_vs_<b>.md

Runs: tag = variant (results_v050/<variant>/index.json), run id '<dataset>__<case>__<res>'.

Cases reuse the existing builders and boundary-condition rules unchanged:
  UF        final11.uf_job: build_uf_case, G(t + UF_G_DELAY_S = 2.75 s), N = 20, dt = 0.05, closure via final11.uf_closure (no
            gravity term, beta per case)                                                       tier 1
  F2        validate4.build_f2 (L = 0.676 m, 0.05 g, horizontal gravity term)                  tier 2
  Darr      validate4.build_darr tests 31, 40 (1 g vertical)                                   tier 2
  NBS-LH2   validate4.build_nbs as nbs6 'final_sat' fig 2 (K = 2, P_out 83.08 kPa, end 128 s)  tier 1
  NBS-LH2sub  nbs6 'final_sub' figs 4-7 (+ fig 3 as in chilldown.py) - subcooled LH2, run directly (no
            segmented solve) on 0.4.1                                                          tier 1
  NBS-LN2   nbs6 'final_sat' figs 10, 11, 12; scored on whole-line t_cd only                   tier 1
  KAIST     expansion.kaist_cases (D5/D10 inlet, D6 raster flags, D7 parasitic): Fig 2-8..2-10 full histories
            tier 1, Fig 4-4 cases tier 2
  GRC-H2    expansion.grch2_cases primary (D2/D8): 3b (measured mdot/PT3/PT4) tier 1, others tier 2
  GRC-CH4O2 expansion.ch4o2_cases test 10 LCH4 inside line, tier 1; outlet pressure = median over the record of
            P_from_Tsat_kPa in 20170310_LCH4_in_st*.csv (the plotted saturation line), not atmospheric: the
            CH4O2 diagnosis showed the 1-atm vent outlet was wrong (line at ~450 kPa).  Tests 1-9 excluded.
"""
from __future__ import annotations

import argparse
import dataclasses
import math
import os
import re
from dataclasses import dataclass, field
from typing import Callable

import numpy as np
import pandas as pd

from . import devscore as S
from .runner import RESULTS, load_index, load_run, make_job, run_jobs

TIERS = {1, 2}

# coarse design resolution (N, dt) per data set (closure redesign); 'coarse2' doubles N
COARSE = {"UF": (20, 0.1), "F2": (20, 0.1), "Darr": (20, 0.1), "KAIST": (14, 0.25), "GRC-H2": (12, 0.1),
          "GRC-H2shape": (12, 0.1), "GRC-H2sm": (12, 0.1), "GRC-CH4O2": (12, 0.1), "NBS-LH2": (15, 0.5), "NBS-LH2sub": (15, 0.5),
          "NBS-LN2": (15, 2.0)}
# quick design subset (--only quick)
QUICK = ["KAIST__LN2_case6", "KAIST__LAr_case12", "KAIST__LOX_case1", "KAIST__LOX_case12", "KAIST__LN2_case13",
         "GRC-H2__3b", "GRC-CH4O2", "UF__c1_", "UF__c3", "UF__c7", "UF__c10", "Darr__t31", "F2"]


# ============================================================================= closure-variant registry
@dataclass(frozen=True)
class ClosureCtx:
    dataset: str
    fluid: str
    wall: str                 # 'ss304' | 'copper' (beta effusivity)
    P_ref: float
    D: float
    g: float                  # gravity level for the buoyancy term [m/s2]; 0 = no gravity term
    orientation: str | None   # 'horizontal' | 'vertical' | None (no gravity term)
    uf_case: int | None = None


VARIANTS: dict[str, Callable] = {}


def variant(name):
    def deco(fn):
        VARIANTS[name] = fn
        return fn
    return deco


@variant("spec11")
def _spec11(ctx: ClosureCtx, **cp):
    """Frozen closure of the submitted paper, built exactly as each existing pipeline builds it."""
    if ctx.uf_case is not None:
        from .final11 import uf_closure
        return uf_closure("spec11", ctx.uf_case, **cp)
    from .validate4 import closure_for
    sfx = {"vertical": "_gv", "horizontal": "_gh", None: ""}[ctx.orientation]
    return closure_for("spec11" + sfx, fluid=ctx.fluid, wall=ctx.wall, P_ref=ctx.P_ref, D=ctx.D, g=ctx.g,
                       cparams=cp or None)


@variant("miropolskii")
def _miropolskii(ctx: ClosureCtx, **cp):
    """Published approach as in GFSSP: OpenFLUME's named Miropolskii model (Miropolskii in two-phase nodes,
    Dittus-Boelter with node properties in single-phase nodes); no rewet, CHF or nucleate branch."""
    from .closure import NamedClosure
    return NamedClosure("miropolskii")


@variant("db_vapor")
def _db_vapor(ctx: ClosureCtx, **cp):
    """Vapour Dittus-Boelter at the full mass flux with saturated-vapour properties in two-phase nodes, node
    properties in single-phase nodes (closures.db_vapor, as in the earlier pipelines), with the saturation-property
    fits of the case fluid (closures.db_vapor itself is bound to nitrogen)."""
    from .closure import CustomClosure
    from .closures import db_vapor
    return CustomClosure(db_vapor.fn, dict(db_vapor.params), ctx.fluid, "db_vapor")


STRUCT12 = ("vprop", "floor", "grav", "gmix", "strat", "chf", "dry", "film", "nufloor", "vfloor")


def _c12(ctx: ClosureCtx, preset: str | None = None, **cp):
    """Development closure family (closures.make_closure12).  Structural options may be given as string overrides
    ('c12:vprop=taylor,strat=zivi'); 'none' -> None; floor 0/1."""
    from .closures import SPEC12, contact_beta_spec, make_closure12

    opts = dict(SPEC12[preset]) if preset else {}
    num = {k: opts.pop(k) for k in list(opts) if k not in STRUCT12}     # numeric preset values (e.g. e_hn)
    for k in STRUCT12:
        if k in cp:
            v = cp.pop(k)
            if k in ("floor", "nufloor") or (k == "vfloor" and v != "dry"):
                v = bool(float(v))
            elif isinstance(v, str) and v.lower() == "none":
                v = None if k in ("vprop", "strat") else "none"
            opts[k] = v
    if ctx.uf_case is not None:      # beta exactly as the spec11 UF pipeline (phase2.variant_for_case)
        from .phase2 import variant_for_case
        beta = variant_for_case("spec", ctx.uf_case).params["beta"]
    else:
        beta, _ = contact_beta_spec(ctx.P_ref, ctx.fluid, ctx.wall)
    kw = dict(beta=beta, z_min=2 * ctx.D)
    if ctx.orientation and ctx.g > 0:
        kw["g"] = ctx.g
    kw.update(num)
    kw.update(cp)
    lab = "v" + (preset or "c12") + "".join(f"_{k}{v}" for k, v in opts.items() if not preset)
    return make_closure12(fluid=ctx.fluid, orientation=ctx.orientation if ctx.g > 0 else None, label=lab,
                          **opts, **kw)


def _register_c12():
    from .closures import SPEC12

    VARIANTS["c12"] = lambda ctx, **cp: _c12(ctx, None, **cp)
    for nm in SPEC12:
        VARIANTS[nm] = (lambda nm_: (lambda ctx, **cp: _c12(ctx, nm_, **cp)))(nm)


_register_c12()

STRUCT14 = ("strat", "grav", "vapnode", "rewet", "mist", "film", "floor", "floorT", "ggate", "ne", "chf")


def _c14(ctx: ClosureCtx, preset: str | None = None, **cp):
    """Redesign family (closures.make_closure14); structural options as string overrides ('c14:mist=G,c_m=0.6')."""
    from .closures import SPEC14, contact_beta_spec, make_closure14

    opts = dict(SPEC14[preset]) if preset else {}
    num = {k: opts.pop(k) for k in list(opts) if k not in STRUCT14}
    for k in STRUCT14:
        if k in cp:
            v = cp.pop(k)
            if k in ("strat", "grav", "floor", "floorT", "ggate"):
                v = v if v in ("vertical", "horizontal") else bool(float(v))
            elif isinstance(v, str) and v.lower() == "none":
                v = None
            opts[k] = v
    if ctx.uf_case is not None:
        from .phase2 import variant_for_case
        beta = variant_for_case("spec", ctx.uf_case).params["beta"]
    else:
        beta, _ = contact_beta_spec(ctx.P_ref, ctx.fluid, ctx.wall)
    kw = dict(beta=beta)
    if ctx.orientation and ctx.g > 0:
        kw["g"] = ctx.g
    if opts.get("film") == "renew":
        kw["g0"] = ctx.g
    kw.update(num)
    kw.update(cp)
    return make_closure14(fluid=ctx.fluid, orientation=ctx.orientation if ctx.g > 0 else None,
                          label="v" + (preset or "c14"), **opts, **kw)


def _register_c14():
    from .closures import SPEC14

    VARIANTS["c14"] = lambda ctx, **cp: _c14(ctx, None, **cp)
    for nm in SPEC14:
        VARIANTS[nm] = (lambda nm_: (lambda ctx, **cp: _c14(ctx, nm_, **cp)))(nm)


_register_c14()


@variant("jin2019")
def _jin2019(ctx: ClosureCtx, **cp):
    """Jin (2019) KAIST thesis correlation set (closures.make_jin2019; Eqs. 12-14 exponent signs corrected)."""
    from .closures import make_jin2019
    return make_jin2019(fluid=ctx.fluid, label="vjin2019", **cp)


@variant("darrHartwig")
def _darr_hartwig(ctx: ClosureCtx, **cp):
    """Darr & Hartwig (2020, Cryogenics 105:102999; NTRS 20190029114) LH2 correlation set, OpenFLUME's named model
    'darrHartwig' (non-equilibrium vapour temperature, L from the solver's quench front). Fit envelope: LH2, vertical
    upflow, 1 g; applied to the other fluids as an out-of-envelope comparison."""
    from .closure import NamedClosure
    return NamedClosure("darrHartwig", extra=dict(cp))


def parse_variant(spec: str):
    """'name' or 'name:k=v,k=v' (numeric closure-parameter overrides; non-numeric values are passed as strings,
    e.g. structural options of the c12 family)."""
    name, _, rest = spec.partition(":")
    cp = {}
    for item in filter(None, rest.split(",")):
        k, v = item.split("=")
        try:
            cp[k] = float(v)
        except ValueError:
            cp[k] = v
    if name not in VARIANTS:
        raise SystemExit(f"unknown variant {name!r}; registered: {sorted(VARIANTS)}")
    return name, cp


def get_closure(spec: str, ctx: ClosureCtx):
    name, cp = parse_variant(spec)
    return VARIANTS[name](ctx, **cp)


def tag_of(spec: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.=,-]", "_", spec).replace(":", "__")


# ============================================================================= case registry
@dataclass
class DevCase:
    dataset: str
    case_id: str
    tier: int
    fluid: str
    ctx: ClosureCtx
    builder: Callable            # (closure, N, dt) -> ChilldownModel
    res: dict                    # {'dev': (N, dt), 'final': (N, dt)}; None -> builder default
    stations: dict               # scored station -> z [m]
    data: dict                   # series key -> DataFrame(t_s, T_K[, flag]); keys 'st_top' etc. reported only
    tsat: dict                   # series/station -> Tsat scalar or (t, Tsat) history (same for model and data)
    score_local: bool = True     # RMS / quench / knee scored (False: t_cd only)
    tcd_stations: tuple = ()     # stations entering t_cd scoring (default: all scored stations)
    qdata: dict = field(default_factory=dict)   # native series for the quench detector (default: data)
    notes: str = ""
    timeout: float = 7200.0
    segment_s: float | None = None
    extra_metrics: dict = field(default_factory=dict)
    builder_h: Callable | None = None   # res 'coarseH' / 'devH': model horizon UF_HORIZON x record (UF only)
    rms_min_T: float | None = None      # data samples below this wall temperature are excluded from RMS / bias

    def __post_init__(self):
        if not self.tcd_stations:
            self.tcd_stations = tuple(self.stations)

    @property
    def key(self):
        return f"{self.dataset}__{self.case_id}"

    def resolution(self, res: str):
        if res.endswith("H") and res[:-1] in ("coarse", "dev"):   # long-horizon scoring variant (same N, dt)
            res = res[:-1]
        if res in self.res:
            return self.res[res]
        if res in ("coarse", "coarse2"):     # fast design runs (closure redesign, notes/closure_redesign_log.md)
            N, dt = COARSE[self.dataset]
            if res == "coarse2":             # resolution check: N doubled
                N = None if N is None else 2 * N
            return N, dt
        m = re.fullmatch(r"N(\d+)dt([0-9.]+)", res)
        if not m:
            raise SystemExit(f"bad --res {res!r}")
        return int(m.group(1)), float(m.group(2))

    def model(self, variant_spec: str, res: str):
        N, dt = self.resolution(res)
        if res.endswith("H") and self.builder_h is not None:
            return self.builder_h(get_closure(variant_spec, self.ctx), N, dt)
        return self.builder(get_closure(variant_spec, self.ctx), N, dt)


def _df(t, T, flag=None):
    d = pd.DataFrame({"t_s": np.asarray(t, float), "T_K": np.asarray(T, float)})
    if flag is not None:
        d["flag"] = np.asarray(flag)
    return d[np.isfinite(d.t_s) & np.isfinite(d.T_K)].sort_values("t_s").reset_index(drop=True)


# ----------------------------------------------------------------------------- UF (tier 1)
UF_HORIZON = 1.3   # res 'coarseH'/'devH' (closure redesign step 5): UF model horizon 1.3 x record (boundary schedules
#                    held at their last value), as KAIST_HORIZON: c10's record (14.3 s) ends 1.3 s after its data t_cd,
#                    so a model completing > 10 % late was a capped miss and UF J jumped 0.69 <-> 1.33 between
#                    C_r 0.28 and 0.26.  RMS still over the data record only.  c4 keeps its 18.7 s end override
#                    (its outlet-pressure record collapses to 11 kPa at the end; boundary update fails at 19.2 s).


def uf_cases():
    from .builder import UF_END_OVERRIDE, build_uf_case
    from .data import UF_GEOM, load_uf_case
    from .constants import UF_G_DELAY_S as LAG

    out = []
    for c in range(1, 11):
        d = load_uf_case(c)
        P_ref = float(np.mean(d.col("P1_kPa"))) * 1e3
        ctx = ClosureCtx("UF", "Nitrogen", "ss304", P_ref, UF_GEOM["D"], 0.0, None, uf_case=c)

        def b(cl, N, dt, c=c):
            return build_uf_case(c, N=N, dt=dt, closure=cl, g_shift_s=LAG)

        def bh(cl, N, dt, c=c, te=UF_END_OVERRIDE.get(c, UF_HORIZON * float(d.t[-1]))):
            return build_uf_case(c, N=N, dt=dt, closure=cl, g_shift_s=LAG, end_time=te)

        data = {st: _df(d.t, d.station_mean(st)) for st in ("up", "dn")}
        tsat = {st: (d.t, d.col(f"Tsat_{st}_K")) for st in ("up", "dn")}
        t130 = {"t130_err": lambda st, tm, Tm, td, Td: _diff(S.cross(tm, Tm, 130.0), S.cross(td[td <= tm[-1] + 1e-9],
                                                                                              Td[td <= tm[-1] + 1e-9], 130.0))}
        out.append(DevCase("UF", f"c{c}", 1, "Nitrogen", ctx, b, {"dev": (20, 0.05), "final": (20, 0.05)},
                           dict(UF_GEOM["stations"]), data, tsat, notes=f"final11 uf: G(t+{LAG:g} s), N20 dt0.05",
                           timeout=1500.0, extra_metrics=t130, builder_h=bh))
    return out


def _diff(a, b):
    return (a - b) if (a is not None and b is not None) else np.nan


# ----------------------------------------------------------------------------- F2, Darr (tier 2)
def f2_cases():
    from .validate4 import UF_D, build_f2, f2_data, tsat

    d = f2_data()
    P = d.P_exit_kPa.to_numpy() * 1e3
    P[0] = P[1]          # as build_f2
    ctx = ClosureCtx("F2", "Nitrogen", "ss304", float(np.median(P)), UF_D, 0.05 * 9.81, "horizontal")
    Ts = np.array([tsat(p * 1e3) for p in d.P_exit_kPa])           # as chilldown.py
    return [DevCase("F2", "F2", 2, "Nitrogen", ctx, lambda cl, N, dt: build_f2("spec11_gh", dt=dt, N=N, closure=cl),
                    {"dev": (None, 0.05), "final": (None, 0.05)}, {"exit": 0.610},
                    {"exit": _df(d.t, d.Twall_exit_avg_K)}, {"exit": (d.t.to_numpy(), Ts)},
                    notes="final11 val: L 0.676 m, 0.05 g", timeout=1800.0)]


def darr_cases():
    from .validate4 import DARR_BC, DARR_TSAT_IN, UF_D, build_darr, darr_data, psat, tsat

    out = []
    for test in (31, 40):
        d = darr_data(test)
        bc = DARR_BC[test]
        P_in = max(psat(DARR_TSAT_IN), bc["P_out"] + 5e3)      # as build_darr
        ctx = ClosureCtx("Darr", "Nitrogen", "ss304", P_in, UF_D, 9.81, "vertical")
        Ts = tsat(bc["P_out"])
        out.append(DevCase("Darr", f"t{test}", 2, "Nitrogen", ctx,
                           lambda cl, N, dt, test=test: build_darr(test, "spec11_gv", dt=dt, N=N, closure=cl),
                           {"dev": (20, 0.05), "final": (20, 0.05)}, {"up": 0.149, "dn": 0.401},
                           {"up": _df(d.t, d["Twall_TC1-3_avg_K"]), "dn": _df(d.t, d["Twall_TC4-6_avg_K"])},
                           {"up": Ts, "dn": Ts}, notes="final11 val, 1 g upflow", timeout=1800.0))
    return out


# ----------------------------------------------------------------------------- NBS 9264 (tier 1)
NBS_RUNS = {   # fig -> end time, from nbs6 BATCHES final_sat / final_sub (fig 3: chilldown.py run, record length)
    2: 128.0, 10: 400.0, 11: 384.0, 12: 208.0, 3: None, 4: 120.0, 5: 104.0, 6: 70.0, 7: 45.0}


def nbs_cases():
    from .validate4 import NBS_D, NBS_STATIONS, build_nbs, nbs_data, nbs_meta, tsat

    meta = nbs_meta().set_index("figure")
    out = []
    for fig, end in NBS_RUNS.items():
        m = meta.loc[fig]
        fluid = "Nitrogen" if m.fluid == "LN2" else "Hydrogen"
        ctx = ClosureCtx("NBS", fluid, "copper", float(m.P_drive_Pa), NBS_D, 9.81, "horizontal")
        d = nbs_data(fig)
        data = {}
        for st, x in NBS_STATIONS.items():
            dd = d[np.isclose(d.station_m, x, atol=0.3)]
            if dd.empty and st == "s4":
                dd = d[np.isclose(d.station_m, 60.4, atol=0.3)]
            if not dd.empty:
                data[st] = _df(dd.time_s, dd.T_wall_K)
        Ts = tsat(m.P_drive_Pa, fluid)                       # Tsat(P_drive), as chilldown.py
        sub = m.liquid_state == "subcooled"
        ds = "NBS-LN2" if fluid == "Nitrogen" else ("NBS-LH2sub" if sub else "NBS-LH2")
        dt0 = 2.0 if fluid == "Nitrogen" else 0.5

        def b(cl, N, dt, fig=fig, end=end):
            return build_nbs(fig, "spec11_gh", N=N, dt=dt, K=2.0, P_out=83082.0, end_time=end, closure=cl)

        out.append(DevCase(ds, f"fig{fig:02d}", 1, fluid, ctx, b, {"dev": (30, dt0), "final": (30, dt0)},
                           {st: NBS_STATIONS[st] for st in data}, data, {st: Ts for st in data},
                           score_local=(fluid == "Hydrogen"), rms_min_T=LH2_RMS_MIN_T if fluid == "Hydrogen" else None,
                           notes=f"nbs6: K=2, P_out 83.08 kPa, end {end}; {m.liquid_state} {m.fluid}",
                           timeout=5400.0))
    return out


# ----------------------------------------------------------------------------- KAIST, GRC-H2, GRC-CH4O2
def _exp_builder(c):
    """expansion.build with an injected closure and N/dt (identical config otherwise)."""
    from .builder import build_pipe_chilldown

    xs, Ts = zip(*sorted(c.wall_T0))

    def b(cl, N, dt):
        return build_pipe_chilldown(
            L=c.L, D=c.D, OD=c.OD, wall_rho=c.wall_rho, wall_material=c.wall_material, closure=cl, fluid=c.fluid,
            wall_T0=lambda x: float(np.interp(x, xs, Ts)), p_in_schedule=c.p_in, p_out_schedule=c.p_out,
            mdot_schedule=c.mdot, N=N, dt=dt, end_time=c.t_end, inlet_quality=None if c.T_in is not None else 0.0,
            inlet_temperature=c.T_in, stations=dict(c.stations), parasitic=c.parasitic,
            name=f"{c.dataset} {c.case_id} ({c.variant})",
            settings=({"closureFluidState": c.closure_state} if c.closure_state != "current" else None))
    return b


def _exp_ctx(c, ds):
    P_ref = float(np.mean([p for _, p in c.p_in]))          # as expansion._closure
    return ClosureCtx(ds, c.fluid, c.beta_wall, P_ref, c.D, 9.81, c.orientation)


KAIST_HORIZON = 1.3   # model horizon = 1.3 x data record (2026-11-12; was 1.0): the far station B completes within
#                       5-10 s of the record end in LN2 6 (record 224 s, data t_cd 219 s), so a model completing a few
#                       per cent late was scored as a miss (capped error 1.0).  Boundary schedules are held at their
#                       last value beyond the record; RMS is still computed over the data record only.


def _extend(sched, t_end):
    s = [list(map(float, p)) for p in sched]
    if s[-1][0] < t_end:
        s.append([float(t_end), s[-1][1]])
    return s


def kaist_cases():
    from .expansion import kaist_cases as kc

    out = []
    for c in kc():
        tier = 1 if c.score_quality.get("A") == "full" else 2
        ctx = _exp_ctx(c, "KAIST")          # from the record's schedules (P_ref unchanged by the extension)
        if KAIST_HORIZON != 1.0:
            te = c.t_end * KAIST_HORIZON
            c = dataclasses.replace(c, t_end=te, p_in=_extend(c.p_in, te), p_out=_extend(c.p_out, te),
                                    mdot=_extend(c.mdot, te),
                                    notes=c.notes + f"; model horizon {KAIST_HORIZON:g} x record")
        out.append(DevCase("KAIST", c.case_id, tier, c.fluid, ctx, _exp_builder(c),
                           {"dev": (28, 0.25), "final": (56, 0.05)}, dict(c.stations), dict(c.data),
                           dict(c.tsat_data), notes=c.notes, timeout=21600.0))
    return out


def grch2_cases():
    from .expansion import grch2_cases as gc

    out = []
    for c in gc(sens=False):
        out.append(DevCase("GRC-H2", c.case_id, 1 if c.case_id == "3b" else 2, c.fluid, _exp_ctx(c, "GRC-H2"),
                           _exp_builder(c), {"dev": (30, 0.05), "final": (60, 0.05)}, dict(c.stations),
                           dict(c.data), dict(c.tsat_data), notes=c.notes, timeout=10800.0,
                           rms_min_T=LH2_RMS_MIN_T))
    return out


def grch2_shape_cases():
    """GRC-H2 tests 1b-16b with the D2 sensitivity BC 'sens_3bshape' (the measured 3b flow history, time-scaled to
    the record and scaled to the Re-derived flow at its end) instead of a constant Re-derived flow from t = 0.
    Diagnostic tier 3 (not part of J): the Re-derived flow is 1.23x the end-of-record and 2.1x the mean measured
    flow in 3b, so the constant-flow tier-2 BC likely over-states the early flow."""
    from .expansion import grch2_cases as gc

    out = []
    for c in gc(sens=True):
        if c.variant != "sens_3bshape":
            continue
        out.append(DevCase("GRC-H2shape", c.case_id, 3, c.fluid, _exp_ctx(c, "GRC-H2"),
                           _exp_builder(c), {"dev": (30, 0.05), "final": (60, 0.05)}, dict(c.stations),
                           dict(c.data), dict(c.tsat_data), notes=c.notes, timeout=10800.0))
    return out


GRCH2_HORIZON = 1.3   # smoothed-BC runs: model horizon 1.3 x record (schedules held), as UF / KAIST
LH2_RMS_MIN_T = 30.0  # K: LH2 wall readings below 30 K are not scored (RMS): GRC-H2 silicon diodes level off at
#                       26.6 +- 0.7 K independent of T_sat (calibration floor; notes/grch2_rig_hypotheses.md H2b);
#                       NBS copper-constantan thermocouples read 10-37 K at the end of the LH2 runs, partly below the
#                       hydrogen triple point (13.8 K), and the report calls the low-T readings measurement error


def grch2_smooth_cases():
    """GRC-H2, all eight tests, with the smoothed flow history (expansion.grch2_smooth_flow): 3b with its own
    smoothed meter flow and the measured PT3/PT4; the others with the smoothed 3b shape, time-scaled to the record
    and scaled to the Re-derived (end-of-test liquid) flow at its end, pressures as the primary BC.  Model horizon
    GRCH2_HORIZON x record; wall readings below LH2_RMS_MIN_T are excluded from the RMS."""
    from .expansion import _sched, grch2_smooth_flow
    from .expansion import grch2_cases as gc

    ts, ms = grch2_smooth_flow()
    out = []
    for c in gc(sens=False):
        if c.case_id == "3b":
            mdot = _sched(ts, ms)
            note = "smoothed measured 3b flow (isotonic + Gaussian 0.5 s), measured PT3, PT4"
        else:
            mf = float(c.mdot[-1][1])
            mdot = _sched(ts * (c.t_end / ts[-1]), ms / ms[-1] * mf)
            note = "smoothed 3b flow shape, time-scaled to the record, scaled to the Re-derived flow at its end"
        te = c.t_end * GRCH2_HORIZON
        ctx = _exp_ctx(c, "GRC-H2")          # closure context of the record BC (same as the GRC-H2 runs)
        c = dataclasses.replace(c, mdot=_extend(mdot, te), p_in=_extend(c.p_in, te), p_out=_extend(c.p_out, te),
                                t_end=te, notes=note + f"; model horizon {GRCH2_HORIZON:g} x record")
        out.append(DevCase("GRC-H2sm", c.case_id, 2, c.fluid, ctx, _exp_builder(c),
                           {"dev": (30, 0.05), "final": (60, 0.05)}, dict(c.stations), dict(c.data),
                           dict(c.tsat_data), notes=c.notes, timeout=10800.0, rms_min_T=LH2_RMS_MIN_T))
    return out


CH4O2_T10_FILES = ("20170310_LCH4_in_st2.csv", "20170310_LCH4_in_st4.csv")


def ch4o2_t10_pout():
    from .expansion import GD

    p = pd.concat([pd.read_csv(GD / f, comment="#").P_from_Tsat_kPa for f in CH4O2_T10_FILES]).dropna()
    return float(np.median(p)) * 1e3


def ch4o2_native(case_key, series):
    """native plotted markers (t, T) of one series (archive/analysis/diag_ch4o2_analysis.native, T10 has no clock shift)."""
    from .expansion import GD

    raw = pd.read_csv(GD / "grc_ch4o2_raw_markers.csv", comment="#")
    g = raw[(raw.case == case_key) & (raw.series == series)]
    t, T = S._clean(g.t_s.values, g.value_K.values)
    m = t >= -1e-9
    return t[m], T[m]


def ch4o2_cases():
    from .expansion import ch4o2_cases as cc
    from .expansion import _const

    out = []
    for c in cc(sens=False):
        if c.case_id != "T10_LCH4_in" or c.variant != "primary":
            continue
        Pout = ch4o2_t10_pout()
        c = dataclasses.replace(c, p_out=_const(Pout, c.t_end),
                                notes=c.notes + f"; outlet {Pout / 1e3:.1f} kPa = median plotted-Tsat line pressure")
        qd = {}
        for st in c.data:
            base, _, pos = st.partition("_")
            qd[st] = ch4o2_native(f"20170310_LCH4_in_{base}", pos or "side")
        stations = {k: v for k, v in c.stations.items() if "_" not in k}
        out.append(DevCase("GRC-CH4O2", c.case_id, 1, c.fluid, _exp_ctx(c, "GRC-CH4O2"), _exp_builder(c),
                           {"dev": (30, 0.05), "final": (30, 0.05)}, stations, dict(c.data), dict(c.tsat_data),
                           qdata=qd, notes=c.notes, timeout=10800.0))
    return out


SETS = {"uf": uf_cases, "f2": f2_cases, "darr": darr_cases, "nbs": nbs_cases, "kaist": kaist_cases,
        "grch2": grch2_cases, "ch4o2": ch4o2_cases, "grch2shape": grch2_shape_cases, "grch2sm": grch2_smooth_cases}


def all_cases(sets=None, tiers=(1, 2)):
    out = []
    for s in sets or [k for k in SETS if k not in ("grch2shape", "grch2sm")]:
        out += [c for c in SETS[s]() if c.tier in tiers]
    return out


# ============================================================================= run / report
def run_id(c: DevCase, res: str):
    return f"{c.key}__{res}"


def jobs(cases, variant_spec, res):
    J = []
    for c in cases:
        N, dt = c.resolution(res)
        spec = {"dataset": c.dataset, "case": c.case_id, "tier": c.tier, "variant": variant_spec, "res": res,
                "N": N, "dt": dt, "notes": c.notes}
        J.append(make_job(run_id(c, res), c.model(variant_spec, res), spec, timeout=c.timeout, segment_s=c.segment_s))
    return J


def _order(J):
    w = {"GRC-H2": 0, "KAIST": 1, "NBS-LN2": 2, "NBS-LH2sub": 3, "NBS-LH2": 3, "GRC-CH4O2": 4}
    return sorted(J, key=lambda j: w.get(j["spec"]["dataset"], 9))


def collect(variant_spec, res, cases):
    tag = tag_of(variant_spec)
    rows, runs, arrs = [], [], {}
    for c in cases:
        rid = run_id(c, res)
        try:
            meta, a = load_run(tag, rid)
        except (FileNotFoundError, KeyError):
            meta, a = {"status": "not run"}, None
        runs.append(dict(dataset=c.dataset, tier=c.tier, case=c.case_id, run=rid, status=meta.get("status"),
                         hash=meta.get("hash"), N=c.resolution(res)[0], dt=c.resolution(res)[1],
                         solve_s=meta.get("solve_s"), t_end=meta.get("t_end"), n_stalled=meta.get("n_stalled"),
                         outer_cap_steps=meta.get("outer_cap_steps"), error=(meta.get("error") or "")[:160]))
        if meta.get("status") == "ok" and a is not None:
            rows += S.score_case(c, a)
            arrs[c.key] = a
    return pd.DataFrame(rows), pd.DataFrame(runs), arrs


def report(variant_spec, res="dev", sets=None, tiers=(1, 2), plots=True):
    cases = all_cases(sets, tiers)
    st, runs, arrs = collect(variant_spec, res, cases)
    out = RESULTS / tag_of(variant_spec)
    out.mkdir(parents=True, exist_ok=True)
    sfx = "" if res == "dev" else f"_{res}"
    runs.to_csv(out / f"runs{sfx}.csv", index=False)
    if st.empty:
        print("no results")
        return None, None
    st.to_csv(out / f"stations{sfx}.csv", index=False, float_format="%.5g")
    ag = S.aggregate(st)
    ag.to_csv(out / f"summary{sfx}.csv", index=False, float_format="%.5g")
    cols = ["tier", "dataset", "n_cases", "n_local", "rms_mean", "n_whole", "tcd_whole_MARE", "tcd_st_MARE", "n_q",
            "tq_MAE_s", "tq_MAE_rel", "knee_MAE_K", "misses", "false", "J_rms", "J_tcd", "J"]
    tab = ag[[k for k in cols if k in ag]]
    txt = [f"# Development baseline: variant `{variant_spec}`, resolution `{res}`", "",
           "Definitions: `ofchill/devscore.py` docstring. rms in K, MARE as fraction, tq MAE in s (rel = / whole "
           "data t_cd), knee MAE in K; J = 1 at the pre-registered thresholds (20 K, 15 %). Tier rows: means over "
           "data sets.", "", tab.to_markdown(index=False, floatfmt=".3g"), "",
           "## Runs", "", runs.drop(columns=["hash"]).to_markdown(index=False, floatfmt=".4g"), "",
           "## Stations", "",
           st[["tier", "dataset", "case", "station", "z", "local", "rms_K", "bias_K", "tcd_d", "tcd_m", "tcd_err_rel",
               "outcome", "tq_d", "tq_m", "Tknee_d", "Tknee_m"]].to_markdown(index=False, floatfmt=".4g")]
    (out / f"summary{sfx}.md").write_text("\n".join(txt) + "\n")
    print(tab.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
    bad = runs[runs.status != "ok"]
    if len(bad):
        print("\nnot ok:\n" + bad[["run", "status", "error"]].to_string(index=False))
    if plots:
        plot_all(variant_spec, res, cases, arrs)
    return st, ag


COLORS = ["tab:blue", "tab:red", "tab:green", "tab:purple", "tab:orange", "tab:brown"]


def plot_all(variant_spec, res, cases, arrs):
    """per data set: data (solid) vs model (dashed) per station, one panel per case (archive/analysis/plot_expansion.py style)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    pdir = RESULTS / "plots"
    pdir.mkdir(parents=True, exist_ok=True)
    by = {}
    for c in cases:
        if c.key in arrs:
            by.setdefault(c.dataset, []).append(c)
    for ds, cs in by.items():
        n = len(cs)
        ncol = min(4 if n > 6 else 3, n)
        nrow = math.ceil(n / ncol)
        fig, axs = plt.subplots(nrow, ncol, figsize=(max(5.0 * ncol, 8.0), 3.7 * nrow), squeeze=False)
        for ax, c in zip(axs.flat, cs):
            a = arrs[c.key]
            for k, (st, z) in enumerate(c.stations.items()):
                col = COLORS[k % len(COLORS)]
                dd = c.data[st]
                ax.plot(dd.t_s, dd.T_K, "-", color=col, lw=1.2, label=f"{st} ({z:.2f} m) data")
                for extra, ls in (("top", (0, (1, 1))), ("bottom", (0, (3, 1, 1, 1)))):
                    if f"{st}_{extra}" in c.data:
                        e = c.data[f"{st}_{extra}"]
                        ax.plot(e.t_s, e.T_K, ls=ls, color=col, lw=0.8, alpha=0.7, label=f"{st} {extra}")
                ax.plot(a["t"], S.model_at(a, z), "--", color=col, lw=1.3, label=f"{st} model")
            Ts = c.tsat.get(next(iter(c.stations)))
            if isinstance(Ts, tuple):
                ax.plot(Ts[0], Ts[1], ":", color="0.4", lw=0.8, label="Tsat")
            elif Ts is not None:
                ax.axhline(Ts, color="0.4", ls=":", lw=0.8, label="Tsat")
            tmax = max(float(dd.t_s.max()) for dd in c.data.values())
            ax.set_xlim(0, max(tmax, 1.0) * (1.25 if c.dataset.startswith("NBS") else 1.02))
            ax.set_title(f"{c.case_id} (tier {c.tier}, {c.fluid}, N={len(a['wall_x']) - 1})", fontsize=9)
            ax.set_xlabel("t [s]")
            ax.set_ylabel("wall T [K]")
            ax.grid(alpha=0.3)
            ax.legend(fontsize=6, loc="upper right")
        for ax in list(axs.flat)[n:]:
            ax.axis("off")
        fig.suptitle(f"{ds}: data (solid) vs model (dashed) - variant {variant_spec}, res {res}", fontsize=11)
        fig.tight_layout()
        sfx = "" if res == "dev" else f"_{res}"
        p = pdir / f"{tag_of(variant_spec)}_{ds}{sfx}.png"
        fig.savefig(p, dpi=100)
        plt.close(fig)
        print(p)


def compare(variants, res="dev"):
    tabs = []
    for v in variants:
        f = RESULTS / tag_of(v) / ("summary.csv" if res == "dev" else f"summary_{res}.csv")
        if not f.exists():
            print("missing", f)
            continue
        d = pd.read_csv(f)
        d["variant"] = v
        tabs.append(d)
    if not tabs:
        return
    d = pd.concat(tabs)
    out = []
    for k in ("J", "rms_mean", "tcd_whole_MARE", "tq_MAE_s", "knee_MAE_K", "misses"):
        p = d.pivot_table(index=["tier", "dataset"], columns="variant", values=k, aggfunc="first")[
            [v for v in variants if v in d.variant.unique()]]
        out += [f"## {k}", "", p.reset_index().to_markdown(index=False, floatfmt=".3g"), ""]
    name = "compare_" + "_vs_".join(tag_of(v) for v in variants) + ("" if res == "dev" else f"_{res}") + ".md"
    (RESULTS / name).write_text("\n".join(out))
    print("\n".join(out))
    print(RESULTS / name)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "run", "report", "compare"])
    ap.add_argument("--variant", default="spec11")
    ap.add_argument("--variants", nargs="+")
    ap.add_argument("--tier", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--sets", nargs="+", choices=list(SETS))
    ap.add_argument("--res", default="dev")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="+", help="substrings of '<dataset>__<case>'")
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--no-plots", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "compare":
        compare(a.variants or [a.variant], a.res)
        return
    cases = all_cases(a.sets, tuple(a.tier))
    if a.only == ["quick"]:
        a.only = QUICK
    if a.only:
        cases = [c for c in cases if any(o in c.key + "_" for o in a.only)]
    if a.cmd == "list":
        for c in cases:
            N, dt = c.resolution(a.res)
            print(f"tier {c.tier} {c.key:28s} {c.fluid:9s} N={N} dt={dt} st={list(c.stations)} "
                  f"local={c.score_local} ctx(P_ref={c.ctx.P_ref / 1e3:.1f} kPa, g={c.ctx.g:.3g}, {c.ctx.orientation}, "
                  f"wall={c.ctx.wall}) | {c.notes}")
        return
    if a.cmd == "run":
        cap = int(os.environ.get("OFCHILL_MAX_WORKERS", "4"))
        if a.workers > cap:
            raise SystemExit(f"at most {cap} workers (shared machine; OFCHILL_MAX_WORKERS raises the cap)")
        run_jobs(_order(jobs(cases, a.variant, a.res)), tag=tag_of(a.variant), max_workers=a.workers,
                 retry_failed=a.retry_failed)
    if a.cmd == "run":   # report everything run so far for this variant/res
        report(a.variant, a.res, plots=not a.no_plots)
    else:
        report(a.variant, a.res, a.sets, tuple(a.tier), plots=not a.no_plots)


if __name__ == "__main__":
    main()

