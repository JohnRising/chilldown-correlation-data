"""GRC-H2 rig-specific error sources (discussion data set; closure c16f = 'c16n3:C_r=0.28,K0=10'; coarse runs).

H1  inlet restriction with flashing / vapour lock.  Network (build_rig): tank boundary (P_tank, or measured PT5 for
    3b; tank liquid at T = Tsat(Psat_initial), i.e. subcooled at the tank pressure) -> isolation valve (Cd*A = 3x the
    restriction) -> warm hardware upstream of the restriction (m_up) -> restriction -> warm hardware downstream
    (dummy valve, m_dn) -> 2.29 m test section -> outlet at PT4 (3b) or the line-pressure rule (others).  The
    restriction Cd*A is sized so that the END-of-test single-phase liquid flow equals the measured final flow (3b) or
    the Re-derived flow (others); nothing else is tuned.  Null: the restriction fed directly by tank liquid.
    OpenFLUME 0.4.1 (user manual 4.3.2/4.3.6, src/core/solver/kernel.ts): orifice mdot = Cd A Y sqrt(2 rho dP); for a
    two-phase upstream node kappa is undefined -> Y = 1 (no two-phase critical flow); the Bernoulli branch density
    is, with kineticEnergy on, the harmonic mean of the up/downstream HEM node densities.  The orifice law stalls
    (Y-factor switching) or fails (liquid-fed, CoolProp rho < 0); kineticEnergy off gives a spurious reverse-flow
    root -> production runs use the valve law (same Bernoulli, branch density), kineticEnergy on, maxOuter 60.
    Finding: warm hardware upstream of the restriction locks the HEM network permanently (unconverged).
H2a line-pressure rise: outlet pressure ramp with the measured relative 3b PT4 history (time-scaled), capped below the
    tank pressure; applied to the constant-Re, 3b-shaped and null BCs.
H2b sensor offset: data-only (plateau vs Tsat) + post-processing of model wall T with offset / heat-leak / lag models.

  OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged .venv050/bin/python analysis/dev_grch2_rig.py \
      run3b | runrefs [workers] | runall [workers]
  OFCHILL_RESULTS=results_v050 .venv050/bin/python analysis/dev_grch2_rig.py data | analyse | summary | sensor
      -> results_v050/grch2_rig/*.csv, *.md, *.png (copied to notes/grch2_rig/); write-up notes/grch2_rig_hypotheses.md
"""
from __future__ import annotations

import dataclasses
import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
assert os.environ.get("OFCHILL_RESULTS") in ("results_v050", "results_v052")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from ofchill import devscore as S  # noqa: E402
from ofchill import devset as DS  # noqa: E402
from ofchill.builder import build_pipe_chilldown  # noqa: E402
from ofchill.expansion import H_D, H_L, H_OD, HD, grch2_cases  # noqa: E402
from ofchill.runner import RESULTS, load_run, make_job, run_jobs  # noqa: E402
from ofchill.validate4 import UF_RHO  # noqa: E402

TAG = "grch2_rig"
OUT = RESULTS / TAG
VAR = "c16n3:C_r=0.28,K0=10"
NTS, DT = 23, 0.05                 # test section 23 segments (0.0996 m), dt 0.05 s
SEG = H_L / NTS
NUP, ORI = 2, 3                    # nodes j = 0..2 upstream of the restriction; orifice = branch pipe3 (node 2 -> 3)
OFF = 4 * SEG                      # node 3 = downstream hardware (dummy valve); test section starts at node 4
RHO_W = UF_RHO
A_W = math.pi / 4 * (H_OD**2 - H_D**2)
A_F = math.pi / 4 * H_D**2
ROUGH = 1.5e-6
TESTS = ["3b", "1b", "6b", "12b", "16b", "7b", "8b", "15b"]
FLUID = "Hydrogen"
# warm valve / orifice hardware: Hartwig & Vera 2015: warm section (2 valves, orifice, piping, SG, SG housing) 3.42 kg
# over 1.61 m.  Minus the SG + can (Sakowski Table 2: 1.932 kg total) and 1.61 m of tube (0.336 kg/m -> 0.54 kg)
# leaves ~0.95 kg for the two valve bodies + orifice -> ~0.5 kg upstream side (isolation valve + orifice holder),
# ~0.5 kg downstream (dummy valve 2, carrying SD16).
M_HW = 3.42 - 1.932 - 1.61 * RHO_W * A_W


def PS(*a):
    import CoolProp.CoolProp as CP
    return CP.PropsSI(*a)


def tsat(P):
    return PS("T", "P", P, "Q", 0, FLUID)


def rows_csv():
    return pd.read_csv(HD / "grc_lh2_cases.csv", comment="#").set_index("test")


def data3b():
    return pd.read_csv(HD / "test3b_LH2_upflow.csv", comment="#")


def exp_case(test, variant="primary"):
    return next(c for c in grch2_cases(sens=True) if c.case_id == test and c.variant == variant)


def dev_case(test):
    return next(d for d in DS.grch2_cases() if d.case_id == test)


def closure(test):
    return DS.get_closure(VAR, dev_case(test).ctx)          # same closure ctx (P_ref) as the scored runs


def sched(t, v):
    t, v = np.asarray(t, float), np.asarray(v, float)
    ok = np.isfinite(t) & np.isfinite(v)
    t, v = t[ok], v[ok]
    tt = np.arange(0.0, t[-1] + 1e-9, 0.1)
    return [[float(a), float(b)] for a, b in zip(tt, np.interp(tt, t, v))]


# ----------------------------------------------------------------------------- boundary conditions of the rig model
def rig_bc(test):
    """P_in schedule, T_in, P_out schedule, target end-of-test liquid flow, t_end."""
    r = rows_csv().loc[test]
    c = exp_case(test)
    T_in = tsat(float(r.Psat_initial_kPa) * 1e3)
    if test == "3b":
        d = data3b()
        p5 = d[["t_s", "P_PT5_kPa"]].dropna()
        p_in = sched(p5.t_s, p5.P_PT5_kPa * 1e3)
        m = d[["t_s", "mdot_kg_s"]].dropna()
        target = float(m[m.t_s >= 20.5].mdot_kg_s.mean())
    else:
        P = float(r.tank_pressure_kPa) * 1e3
        p_in = [[0.0, P], [c.t_end, P]]
        target = float(r.mdot_from_Re_kg_s)
    return p_in, T_in, c.p_out, target, c.t_end


def liquid_line_dp(m, P, T, L):
    rho, mu = PS("D", "P", P, "T", T, FLUID), PS("V", "P", P, "T", T, FLUID)
    G = m / A_F
    Re = G * H_D / mu
    f = 0.25 / math.log10(ROUGH / (3.7 * H_D) + 5.74 / Re**0.9) ** 2
    return f * L / H_D * G * G / (2 * rho)


def size_cda(test, orifice_first=False, scale=1.0):
    p_in, T_in, p_out, target, _ = rig_bc(test)
    Pu, Pd = p_in[-1][1], p_out[-1][1]
    L_pipes = (0.05 + NTS * SEG + 0.05) if orifice_first else (0.05 + (NTS + 4 - 1) * SEG + 0.05)
    dpl = liquid_line_dp(target, Pu, T_in, L_pipes)
    rho = PS("D", "P", Pu, "T", T_in, FLUID)
    return scale * target / math.sqrt(2 * rho * (Pu - Pd - dpl)), dict(target=target, dP_line=dpl, rho_l=rho,
                                                                       P_up_end=Pu, P_out_end=Pd)


def pout_ramp(test):
    """H2a: the relative 3b PT4 history (PT4/PT4(t0)), time-scaled to the record, applied to the line-pressure rule,
    capped at P_tank - 20 kPa."""
    d = data3b()
    p4 = d[["t_s", "P_PT4_kPa"]].dropna()
    rel = p4.P_PT4_kPa.values / p4.P_PT4_kPa.values[0]
    c = exp_case(test)
    r = rows_csv().loc[test]
    P0 = c.p_out[0][1]
    cap = float(r.tank_pressure_kPa) * 1e3 - 20e3
    tt = p4.t_s.values * c.t_end / p4.t_s.values[-1]
    return sched(tt, np.minimum(P0 * rel, cap))


def build_rig(test, m_up=0.5, m_dn=0.5, orifice_first=False, cda_scale=1.0, p_out=None, init_up="vent",
              inlet_len=0.05, ramp=0.0, dt=DT, law="orifice", iso_ratio=None, ke=False, max_outer=60):
    p_in, T_in, p_out0, target, t_end = rig_bc(test)
    p_out = p_out or p_out0
    c = exp_case(test)
    cl = closure(test)
    CdA, _ = size_cda(test, orifice_first, cda_scale)
    if iso_ratio:     # isolation valve upstream of the warm hardware: Cd*A_iso = iso_ratio * Cd*A_restriction;
        CdA *= math.sqrt(1 + 1 / iso_ratio**2)   # series sizing keeps the end-of-test liquid flow at the target
    xs, Ts = zip(*sorted(c.wall_T0))
    ori = {"type": "orifice", "area": CdA, "cd": 1.0}
    if ramp or law == "valve":
        # OpenFLUME valve: dP = mdot|mdot| / (2 rho_up (Cd A p)^2), rho_up = HEM density of the upstream node (the
        # same Bernoulli law as the orifice with Y = 1; no kappa switching between vapour / two-phase / liquid);
        # optional isolation-valve opening ramp 2 % -> 100 % over `ramp` s
        ori = {"type": "valve", "area": CdA, "cd": 1.0, "position": 0.02 if ramp else 1.0}
        if ramp:
            ori["positionSchedule"] = [[0.0, 0.02], [ramp, 1.0], [t_end, 1.0]]
    if orifice_first:
        m = build_pipe_chilldown(
            L=H_L, D=H_D, OD=H_OD, wall_rho=RHO_W, wall_material="stainless-steel-304", closure=cl, fluid=FLUID,
            wall_T0=lambda x: float(np.interp(x, xs, Ts)), p_in_schedule=p_in, p_out_schedule=p_out,
            inlet_component=ori, N=NTS, dt=dt, end_time=t_end, inlet_quality=None, inlet_temperature=T_in,
            stations=dict(c.stations), parasitic=c.parasitic, name=f"GRC-H2 {test} rig orifice-first")
        off = 0.0
    else:
        Nt = NTS + 4
        off = OFF

        def T0(x):
            return 250.0 if x < off - 1e-9 else float(np.interp(x - off, xs, Ts))

        m = build_pipe_chilldown(
            L=Nt * SEG, D=H_D, OD=H_OD, wall_rho=RHO_W, wall_material="stainless-steel-304", closure=cl, fluid=FLUID,
            wall_T0=T0, p_in_schedule=p_in, p_out_schedule=p_out,
            inlet_component=({"type": "valve", "area": iso_ratio * CdA, "cd": 1.0, "position": 1.0} if iso_ratio else
                             {"type": "pipe", "length": inlet_len, "diameter": H_D, "roughness": ROUGH}),
            N=Nt, dt=dt, end_time=t_end, inlet_quality=None, inlet_temperature=T_in,
            stations={k: v + off for k, v in c.stations.items()}, parasitic=c.parasitic,
            name=f"GRC-H2 {test} rig m_up {m_up} m_dn {m_dn}")
        cfg = m.config
        br = next(b for b in cfg["branches"] if b["id"] == f"pipe{ORI}")
        br["component"] = ori
        br["label"] = "Restriction (orifice / valve seat)"
        tube = RHO_W * A_W * SEG
        masses = {0: (m_up / 2.5 * 0.5 if m_up else tube * 0.5), 1: (m_up / 2.5 if m_up else tube),
                  2: (m_up / 2.5 if m_up else tube), 3: (m_dn if m_dn else tube)}
        for j, ms in masses.items():
            s = next(sn for sn in cfg["solidNodes"] if sn["id"] == f"s{j}")
            s["mass"] = ms
            m.wall_mass[j] = ms
        for cd in cfg["conductors"]:
            if cd["id"].startswith("conv"):
                j = int(cd["id"][4:])
                if j >= 4 and "z" in cd["type"]["correlation"].get("params", {}):
                    cd["type"]["correlation"]["params"]["z"] = j * SEG - off
    # line initially vented: every internal node at the initial outlet pressure, warm vapour at the wall temperature
    for n in m.config["nodes"]:
        if n["type"] == "internal":
            n["pressure"] = p_out[0][1]
            if init_up == "tank" and not orifice_first and int(n["id"][1:]) <= NUP + 1:
                n["pressure"] = p_in[0][1]      # warm vapour at tank pressure upstream of the closed restriction
    st = m.config["settings"]
    # kineticEnergy off: with it on, OpenFLUME 0.4.1 evaluates the density of every Bernoulli-type branch between HEM
    # nodes as the harmonic mean of the upstream and downstream node densities (kernel.ts, coupled [P, mdot, h]
    # path), which for a liquid-fed restriction discharging into a boiling line cuts the flow ~3x although
    # P_down > Psat(T_in) (no flashing in the restriction).  Off -> upstream (donor) density.
    st["kineticEnergy"] = bool(ke)
    st["maxOuterIterations"] = max_outer    # safety net; stalled steps are recorded by the runner
    m.info["rig"] = dict(test=test, m_up=m_up, m_dn=m_dn, orifice_first=orifice_first, CdA=CdA, off=off,
                         cda_scale=cda_scale)
    return m


def build_ref(test, variant):
    """existing BCs: 3b measured mdot/PT3/PT4 ('primary'); others constant Re flow ('primary') or 'sens_3bshape'."""
    if variant == "primary":
        dc = dev_case(test)
    else:
        dc = next(d for d in DS.grch2_shape_cases() if d.case_id == test)
    return dc.builder(closure(test), NTS, DT)


def build_ref_ramp(test, variant="primary"):
    """constant Re flow ('primary') or 3b-shaped flow ('sens_3bshape') with the H2a pressure ramp on both ends
    (inlet = outlet / (PT4:PT3 ratio) as in the line-pressure rule)."""
    c = exp_case(test, variant)
    po = pout_ramp(test)
    ratio = c.p_out[0][1] / c.p_in[0][1]
    pi = [[t, p / ratio] for t, p in po]
    c2 = dataclasses.replace(c, p_in=pi, p_out=po, closure_state="current")
    return DS._exp_builder(c2)(closure(test), NTS, DT)


# ----------------------------------------------------------------------------- run sets
_V = dict(law="valve", iso_ratio=3.0, ke=True)
RIG3B = {"rig_u0.5_d0.5": dict(m_up=0.5, m_dn=0.5, **_V), "rig_u0.25_d0.25": dict(m_up=0.25, m_dn=0.25, **_V),
         "rig_u0_d0": dict(m_up=0.0, m_dn=0.0, **_V),
         "rig_orifice_first": dict(orifice_first=True, law="valve", ke=True)}


def jobs_3b():
    J = [make_job("3b__ref", build_ref("3b", "primary"), {"test": "3b", "bc": "ref"}, timeout=5400)]
    for k, kw in RIG3B.items():
        J.append(make_job(f"3b__{k}", build_rig("3b", **kw), {"test": "3b", "bc": k, **kw}, timeout=5400))
    return J


def jobs_all(rig=("rig_orifice_first",), scales=None):
    scales = scales or {}
    J = []
    for t in TESTS[1:]:
        J.append(make_job(f"{t}__ref", build_ref(t, "primary"), {"test": t, "bc": "ref"}, timeout=5400))
        J.append(make_job(f"{t}__shape", build_ref(t, "sens_3bshape"), {"test": t, "bc": "shape"}, timeout=5400))
        for k in rig:
            kw = dict(RIG3B[k])
            s = scales.get((t, k), 1.0)
            J.append(make_job(f"{t}__{k}" + ("" if s == 1.0 else f"__s{s:.3f}"), build_rig(t, cda_scale=s, **kw),
                              {"test": t, "bc": k, "cda_scale": s, **kw}, timeout=5400))
    return J


def jobs_h2a(rig="rig_orifice_first"):
    J = []
    for t in TESTS[1:]:
        kw = dict(RIG3B[rig])
        J.append(make_job(f"{t}__{rig}__ramp", build_rig(t, p_out=pout_ramp(t), **kw),
                          {"test": t, "bc": rig + "_ramp", **kw}, timeout=5400))
        J.append(make_job(f"{t}__ref__ramp", build_ref_ramp(t), {"test": t, "bc": "ref_ramp"}, timeout=5400))
        J.append(make_job(f"{t}__shape__ramp", build_ref_ramp(t, "sens_3bshape"), {"test": t, "bc": "shape_ramp"},
                          timeout=5400))
    return J


# ----------------------------------------------------------------------------- analysis helpers
def load(rid):
    try:
        m, a = load_run(TAG, rid)
    except (FileNotFoundError, KeyError):
        return None, None
    return (m, a) if m.get("status") == "ok" and a is not None else (m, None)


def off_of(rid):
    return OFF if "__rig_u" in rid else 0.0   # orifice-first and ref: no upstream section


def plateau(t, T, span=2.0):
    t, T = np.asarray(t), np.asarray(T)
    return float(np.nanmean(T[t >= t[-1] - span]))


def knee_width(t, T, span=2.0):
    """rounding of the knee: time from (own plateau + 20 K) to (own plateau + 2 K)."""
    Tp = plateau(t, T, span)
    a, b = S.cross(t, T, Tp + 20.0), S.cross(t, T, Tp + 2.0)
    return (b - a) if (a is not None and b is not None) else np.nan


def score(test, rid):
    meta, a = load(rid)
    if a is None:
        return dict(test=test, run=rid, status=(meta or {}).get("status", "missing"))
    off = off_of(rid)
    dc = dev_case(test)
    dc = dataclasses.replace(dc, stations={k: v + off for k, v in dc.stations.items()})
    sc = {r["station"]: r for r in S.score_case(dc, a)}
    out = dict(test=test, run=rid.split("__", 1)[1], status="ok")
    for st in ("SD17", "SD18"):
        r = sc[st]
        Tm = S.model_at(a, dc.stations[st])
        d = dc.data[st]
        out.update({f"rms_{st}": r["rms_K"], f"tcd_d_{st}": r["tcd_d"], f"tcd_m_{st}": r["tcd_m"],
                    f"plat_d_{st}": plateau(d.t_s.values, d.T_K.values), f"plat_m_{st}": plateau(a["t"], Tm),
                    f"kw_d_{st}": knee_width(d.t_s.values, d.T_K.values), f"kw_m_{st}": knee_width(a["t"], Tm)})
    out["gap_d"] = (out["tcd_d_SD18"] - out["tcd_d_SD17"]) if out["tcd_d_SD18"] and out["tcd_d_SD17"] else np.nan
    out["gap_m"] = ((out["tcd_m_SD18"] - out["tcd_m_SD17"]) if (out["tcd_m_SD18"] is not None and
                                                                 out["tcd_m_SD17"] is not None) else np.nan)
    out["rms_mean"] = np.nanmean([out["rms_SD17"], out["rms_SD18"]])
    t = a["t"]
    out["mdot_mean"] = float(np.trapezoid(smooth(t, a["mdot_in"]), t) / (t[-1] - t[0]))
    out["mdot_end"] = float(np.nanmean(a["mdot_in"][t >= t[-1] - 1.0]))
    out["n_stalled"] = meta.get("n_stalled")
    out["solve_s"] = meta.get("solve_s")
    return out


def smooth(t, y, w=0.25):
    """centred moving average over w s (removes the 2-step inlet-flow chatter of the stiff upstream node)."""
    n = max(1, int(round(w / float(np.median(np.diff(t))))))
    y = np.nan_to_num(np.array(y, float))
    y[0] = y[1]                      # t = 0 entry is the solver's initial guess, not a solution
    yp = np.r_[np.full(n, y[0]), y, np.full(n, y[-1])]
    return np.convolve(yp, np.ones(n) / n, mode="same")[n:-n]


def flow3b(rid):
    """flow-history agreement for 3b: model inlet-branch flow (= upstream liquid meter position) vs measured."""
    meta, a = load(rid)
    if a is None:
        return None
    d = data3b()
    m = d[["t_s", "mdot_kg_s"]].dropna()
    t = a["t"]
    ms = smooth(t, a["mdot_in"])
    mm = np.interp(m.t_s, t, ms)
    off = off_of(rid)
    j3 = int(np.argmin(abs(a["wall_x"] - (0.308 + off))))
    p3 = d[["t_s", "P_PT3_kPa"]].dropna()
    pm = np.interp(p3.t_s, t, a["fluid_P"][j3]) / 1e3

    def t_frac(tt, mf, f):
        i = np.where(mf >= f * mf[-1])[0]
        return float(tt[i[0]]) if len(i) else np.nan

    tm_ = m.t_s.values
    out = dict(run=rid.split("__", 1)[1], mdot_rms=float(np.sqrt(np.mean((mm - m.mdot_kg_s) ** 2))),
               mdot_mean_m=float(mm.mean()), mdot_mean_d=float(m.mdot_kg_s.mean()),
               mdot_end_m=float(np.mean(mm[tm_ >= 20.5])), mdot_end_d=float(m.mdot_kg_s[tm_ >= 20.5].mean()),
               t50_m=t_frac(tm_, mm, 0.5), t50_d=t_frac(tm_, m.mdot_kg_s.values, 0.5),
               r_corr=float(np.corrcoef(mm, m.mdot_kg_s)[0, 1]),
               PT3_rms_kPa=float(np.sqrt(np.mean((pm - p3.P_PT3_kPa) ** 2))),
               PT3_bias_kPa=float(np.mean(pm - p3.P_PT3_kPa)))
    for tq in (2, 5, 10, 15, 21):
        out[f"m@{tq}s"] = float(np.interp(tq, t, ms))
    return out


# ----------------------------------------------------------------------------- data-only checks (H1 / H2)
def data_checks():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    OUT.mkdir(parents=True, exist_ok=True)
    d = data3b()
    rl = PS("D", "P", 214e3, "T", 21.46, FLUID)
    e = d[d.t_s >= 20.5]
    m_end = e.mdot_kg_s.mean()
    dp_end = ((e.P_PT5_kPa - e.P_PT3_kPa) * 1e3).mean()
    CdA = m_end / math.sqrt(2 * rl * dp_end)
    g = d.dropna(subset=["mdot_kg_s", "P_PT5_kPa", "P_PT3_kPa"]).copy()
    g = g[g.t_s >= 1.5]
    g["dP_kPa"] = g.P_PT5_kPa - g.P_PT3_kPa
    g["rho_app"] = g.mdot_kg_s**2 / (2 * CdA**2 * g.dP_kPa * 1e3)
    rv = np.array([PS("D", "P", p * 1e3, "Q", 1, FLUID) for p in g.P_PT5_kPa])
    g["x_app"] = ((1 / g.rho_app - 1 / rl) / (1 / rv - 1 / rl)).clip(-0.05, 1.2)
    g[["t_s", "mdot_kg_s", "P_PT5_kPa", "P_PT3_kPa", "dP_kPa", "rho_app", "x_app"]].to_csv(
        OUT / "data_3b_apparent_density.csv", index=False, float_format="%.5g")
    # energy check: heat picked up upstream of the restriction = ∫ mdot (x_app h_fg + dh_subcool) dt (x_app capped
    # to [0, 1]; meter flow; t >= 1.5 s, earlier the meter reads ~0 while warm vapour is pushed out) vs the enthalpy of
    # SS304 hardware cooled 250 K -> 23 K  ->  implied warm-hardware mass upstream of the restriction
    from ofchill.runner import wall_cp
    TT = np.linspace(23.0, 250.0, 500)
    e_ss = float(np.trapezoid(wall_cp("stainless-steel-304", TT), TT))
    hfg = PS("H", "P", 214e3, "Q", 1, FLUID) - PS("H", "P", 214e3, "Q", 0, FLUID)
    dhs = PS("H", "P", 214e3, "Q", 0, FLUID) - PS("H", "P", 214e3, "T", 21.46, FLUID)
    gg = g.sort_values("t_s")
    q_up = gg.mdot_kg_s.clip(lower=0) * (gg.x_app.clip(0, 1) * hfg + dhs)
    E_up = float(np.trapezoid(q_up, gg.t_s))
    m_vap = float(np.trapezoid(gg.mdot_kg_s.clip(lower=0) * gg.x_app.clip(0, 1), gg.t_s))
    energy = dict(E_upstream_kJ=E_up / 1e3, vapour_mass_kg=m_vap, delivered_mass_kg=float(np.trapezoid(
        gg.mdot_kg_s.clip(lower=0), gg.t_s)), e_SS_23_250_kJ_kg=e_ss / 1e3, implied_hardware_kg=E_up / e_ss,
        documented_valve_orifice_hardware_kg=M_HW, hfg_kJ_kg=hfg / 1e3)
    print("energy check (3b):", {k: round(v, 4) for k, v in energy.items()})
    # liquid-fed restriction (null, no vapour at the restriction): mdot = CdA sqrt(2 rho_l (PT5 - PT3(t)))
    g["mdot_null_liquid"] = CdA * np.sqrt(2 * rl * g.dP_kPa.clip(lower=0) * 1e3)
    g[["t_s", "mdot_kg_s", "mdot_null_liquid"]].to_csv(OUT / "data_3b_null_liquid_flow.csv", index=False,
                                                      float_format="%.5g")
    # plateau vs saturation temperatures
    R = rows_csv()
    rows = []
    for t in TESTS:
        r = R.loc[t]
        dd = pd.read_csv(HD / f"test{t}_LH2_upflow.csv", comment="#")
        row = dict(test=t, flow=r.flow_level, P_tank_kPa=r.tank_pressure_kPa, Psat0_kPa=r.Psat_initial_kPa,
                   Tsat_Psat0=tsat(r.Psat_initial_kPa * 1e3), Tsat_tank=tsat(r.tank_pressure_kPa * 1e3))
        for st in ("SD17", "SD18"):
            s = dd[["t_s", f"Tw_{st}_K"]].dropna()
            row[f"plat_{st}"] = plateau(s.t_s.values, s[f"Tw_{st}_K"].values)
        row["plat_mean"] = (row["plat_SD17"] + row["plat_SD18"]) / 2
        row["off_vs_Tsat_Psat0"] = row["plat_mean"] - row["Tsat_Psat0"]
        row["off_vs_Tsat_tank"] = row["plat_mean"] - row["Tsat_tank"]
        row["P_needed_kPa"] = PS("P", "T", row["plat_mean"], "Q", 0, FLUID) / 1e3
        if t == "3b":
            ee = dd[dd.t_s >= dd.t_s.max() - 2].dropna(subset=["P_PT3_kPa", "P_PT4_kPa"])
            row["Tsat_PT3_end"] = tsat(ee.P_PT3_kPa.mean() * 1e3)
            row["Tsat_PT4_end"] = tsat(ee.P_PT4_kPa.mean() * 1e3)
            row["off_vs_Tsat_PT3"] = row["plat_mean"] - row["Tsat_PT3_end"]
            # plateau history vs Tsat(PT3(t)) after quench
            for st in ("SD17", "SD18"):
                q = dd[(dd.t_s >= (12.5 if st == "SD17" else 14.5))].dropna(subset=["P_PT3_kPa", f"Tw_{st}_K"])
                row[f"off_t_{st}_mean"] = float((q[f"Tw_{st}_K"] - [tsat(p * 1e3) for p in q.P_PT3_kPa]).mean())
                row[f"off_t_{st}_std"] = float((q[f"Tw_{st}_K"] - [tsat(p * 1e3) for p in q.P_PT3_kPa]).std())
        rows.append(row)
    P = pd.DataFrame(rows)
    sl = np.polyfit(P.Tsat_Psat0, P.plat_mean, 1)
    P.to_csv(OUT / "data_plateau_vs_tsat.csv", index=False, float_format="%.4g")
    print(P.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    print(f"3b CdA from end state {CdA:.3e} m2 (d_eq {math.sqrt(4 * CdA / math.pi) * 1e3:.2f} mm, Cd = 1); "
          f"plateau vs Tsat(Psat0) slope {sl[0]:.2f} (1 = tracks Tsat), r = {np.corrcoef(P.Tsat_Psat0, P.plat_mean)[0, 1]:.2f}")
    json.dump(dict(energy=energy, CdA_3b_end=CdA, m_end=m_end, dP_end=dp_end, slope_plateau_vs_Tsat=sl[0],
                   r=float(np.corrcoef(P.Tsat_Psat0, P.plat_mean)[0, 1]), M_HW=M_HW),
              open(OUT / "data_checks.json", "w"), indent=1)

    fig, ax = plt.subplots(1, 3, figsize=(16, 4.4))
    ax[0].plot(d.t_s, d.mdot_kg_s * 1e3, "k-", label="meter flow [g/s]")
    ax0 = ax[0].twinx()
    for col, c in (("P_PT5_kPa", "tab:red"), ("P_PT3_kPa", "tab:blue"), ("P_PT4_kPa", "tab:green")):
        ax0.plot(d.t_s, d[col], color=c, lw=1, label=col[2:5])
    ax0.set_ylabel("P [kPa]")
    ax0.legend(loc="center right", fontsize=7)
    ax[0].plot(g.t_s, g.mdot_null_liquid * 1e3, "k--", lw=1, label="liquid-fed restriction (no vapour), same CdA")
    ax[0].set(xlabel="t [s]", ylabel="mdot [g/s]", title="3b measured flow and pressures")
    ax[0].legend(loc="upper left", fontsize=7)
    ax[1].plot(g.t_s, g.x_app, "k.-", ms=3)
    ax[1].set(xlabel="t [s]", ylabel="apparent HEM quality at the restriction", ylim=(-0.05, 1.0),
              title="3b: x_app from mdot^2 = 2 rho (CdA)^2 (PT5-PT3)\n(CdA from the all-liquid end state)")
    for i, r in P.iterrows():
        ax[2].plot([r.Tsat_Psat0] * 2, [r.plat_SD17, r.plat_SD18], "o-", color="k", ms=4)
        ax[2].annotate(r.test, (r.Tsat_Psat0, r.plat_mean), fontsize=7, xytext=(3, 0), textcoords="offset points")
        ax[2].plot(r.Tsat_Psat0, r.Tsat_tank, "rv", ms=5)
    tt = np.linspace(20, 25.5, 2)
    ax[2].plot(tt, tt, "b--", lw=1, label="plateau = Tsat(Psat_initial)")
    ax[2].plot([], [], "rv", label="Tsat(tank pressure) = upper bound of line Tsat")
    r3 = P.set_index("test").loc["3b"]
    ax[2].plot(r3.Tsat_Psat0, r3.Tsat_PT3_end, "bs", ms=5, label="3b Tsat(PT3) at end")
    ax[2].set(xlabel="Tsat(Psat_initial) [K]", ylabel="wall plateau SD17-SD18 [K]",
              title="post-quench wall plateau vs saturation temperatures", ylim=(19, 30))
    ax[2].legend(fontsize=7)
    for a_ in ax:
        a_.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "fig_data_checks.png", dpi=120)
    print(OUT / "fig_data_checks.png")


# ----------------------------------------------------------------------------- sensor model (H2b, post-processing)
def sensor(t, Tw, dT20, tau20=0.0, n=0.5):
    """diode on the outer wall with a constant heat leak Q (leads + radiation from the 250 K shroud) through a
    mount resistance R(T) ~ 1/k_epoxy(T), k ~ T^n: offset dT(T) = dT20 (20/T)^n; first-order lag tau(T) = tau20 (20/T)^n
    (mount capacity taken constant).  dT20 = offset at 20 K (from the data plateau), tau20 optional."""
    Ts = np.empty_like(Tw)
    Ts[0] = Tw[0]
    for i in range(1, len(t)):
        Teq = Tw[i] + dT20 * (20.0 / max(Tw[i], 15.0)) ** n
        tau = tau20 * (20.0 / max(Ts[i - 1], 15.0)) ** n
        h = t[i] - t[i - 1]
        Ts[i] = Teq if tau <= 0 else Ts[i - 1] + (Teq - Ts[i - 1]) * (1 - math.exp(-h / tau))
    return Ts


def run_ids():
    idx = json.loads((OUT / "index.json").read_text()) if (OUT / "index.json").exists() else {}
    return list(idx)


LABEL = {"ref": "existing BC (3b: measured mdot/PT3/PT4; others: constant Re flow)", "shape": "3b-shaped flow",
         "rig_u0.5_d0.5": "H1 rig: restriction + 0.5/0.5 kg warm hardware",
         "rig_u0.5_d0": "H1 rig: restriction + 0.5 kg upstream only",
         "rig_u0.25_d0.25": "H1 rig: restriction + 0.25/0.25 kg",
         "rig_orifice_first": "H1 null: orifice fed by liquid, no warm hardware"}


def analyse():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ids = run_ids()
    rows = [score(rid.split("__")[0], rid) for rid in ids]
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "scores.csv", index=False, float_format="%.4g")
    cols = ["test", "run", "status", "rms_SD17", "rms_SD18", "tcd_d_SD17", "tcd_m_SD17", "tcd_d_SD18", "tcd_m_SD18",
            "gap_d", "gap_m", "plat_d_SD18", "plat_m_SD18", "kw_d_SD18", "kw_m_SD18", "mdot_mean", "mdot_end"]
    Tc = T[[c for c in cols if c in T]]
    (OUT / "scores.md").write_text(Tc.to_markdown(index=False, floatfmt=".3g") + "\n")
    print(Tc.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
    F = pd.DataFrame([f for f in (flow3b(r) for r in ids if r.startswith("3b__")) if f])
    F.to_csv(OUT / "flow3b.csv", index=False, float_format="%.4g")
    (OUT / "flow3b.md").write_text(F.to_markdown(index=False, floatfmt=".3g") + "\n")
    print(F.to_string(index=False, float_format=lambda x: f"{x:.3g}"))

    # ---- 3b: flow, PT3, walls
    d = data3b()
    r3 = [r for r in ids if r.startswith("3b__")]
    fig, ax = plt.subplots(1, 4, figsize=(21, 4.6))
    ax[0].plot(d.t_s, d.mdot_kg_s * 1e3, "k-", lw=2, label="measured (meter, upstream)")
    ax[1].plot(d.t_s, d.P_PT3_kPa, "k-", lw=2, label="PT3 measured")
    ax[1].plot(d.t_s, d.P_PT5_kPa, "k:", lw=1, label="PT5 measured (rig inlet BC)")
    for k, st in enumerate(("SD17", "SD18")):
        ax[2 + k].plot(d.t_s, d[f"Tw_{st}_K"], "k-", lw=2, label="data")
    for i, rid in enumerate(r3):
        m, a = load(rid)
        if a is None:
            continue
        key = rid.split("__", 1)[1]
        col = f"C{i}"
        off = off_of(rid)
        ax[0].plot(a["t"], smooth(a["t"], a["mdot_in"]) * 1e3, "-", color=col, lw=1.2, label=LABEL.get(key, key))
        j3 = int(np.argmin(abs(a["wall_x"] - (0.308 + off))))
        ax[1].plot(a["t"], a["fluid_P"][j3] / 1e3, "-", color=col, lw=1.2, label=key)
        if off:
            ax[1].plot(a["t"], a["fluid_P"][2] / 1e3, ":", color=col, lw=1, label=f"{key}: upstream of restriction")
        for k, (st, z) in enumerate(exp_case("3b").stations.items()):
            ax[2 + k].plot(a["t"], S.model_at(a, z + off), "--", color=col, lw=1.3, label=key)
    ax[0].set(xlabel="t [s]", ylabel="mdot [g/s]", title="3b flow: measured vs predicted (rig) / imposed (ref)")
    ax[1].set(xlabel="t [s]", ylabel="P [kPa]", title="3b line pressure at PT3 (z = 0.308 m)")
    ax[2].set(xlabel="t [s]", ylabel="wall T [K]", title="3b SD17 (0.371 m)")
    ax[3].set(xlabel="t [s]", ylabel="wall T [K]", title="3b SD18 (1.286 m)")
    for a_ in ax:
        a_.grid(alpha=0.3)
        a_.legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(OUT / "fig_h1_3b.png", dpi=120)
    plt.close(fig)

    # ---- other tests: SD17/SD18 + flow, one row per test
    others = [t for t in TESTS[1:] if any(r.startswith(t + "__") for r in ids)]
    if others:
        fig, axs = plt.subplots(len(others), 3, figsize=(17, 3.2 * len(others)), squeeze=False)
        for row, t in zip(axs, others):
            c = exp_case(t)
            for k, st in enumerate(("SD17", "SD18")):
                row[k].plot(c.data[st].t_s, c.data[st].T_K, "k-", lw=2, label="data")
            for i, key in enumerate(("ref", "shape", "rig_orifice_first", "ref__ramp", "shape__ramp",
                                     "rig_orifice_first__ramp")):
                rid = next((r for r in ids if r.split("__", 1)[0] == t and r.split("__", 1)[1].split("__s")[0] == key),
                           None)
                if rid is None:
                    continue
                m, a = load(rid)
                if a is None:
                    continue
                off = off_of(rid)
                ls = "--" if "ramp" not in key else ":"
                for k, (st, z) in enumerate(c.stations.items()):
                    row[k].plot(a["t"], S.model_at(a, z + off), ls, color=f"C{i}", lw=1.2, label=key)
                row[2].plot(a["t"], smooth(a["t"], a["mdot_in"]) * 1e3, ls, color=f"C{i}", lw=1.2, label=key)
            row[0].set(title=f"{t} SD17", ylabel="wall T [K]")
            row[1].set(title=f"{t} SD18")
            row[2].set(title=f"{t} inlet flow [g/s] (Re-derived {rows_csv().loc[t].mdot_from_Re_kg_s * 1e3:.1f})")
            for a_ in row:
                a_.grid(alpha=0.3)
                a_.legend(fontsize=6)
        fig.tight_layout()
        fig.savefig(OUT / "fig_h1_all.png", dpi=100)
        plt.close(fig)
    print(OUT)


def sensor_study():
    """H2b: apply the mount heat-leak sensor model to model wall histories (rig and ref runs), offset at 20 K from the
    3b plateau minus Tsat(PT3(t)); report RMS and knee width with/without; plus a lag sweep."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    P = pd.read_csv(OUT / "data_plateau_vs_tsat.csv").set_index("test")
    ids = run_ids()
    rows = []
    variants = {"raw": None, "const_off": "const", "leak_n0.5": (0.5, 0.0), "leak_n1": (1.0, 0.0),
                "leak_n0.5_tau1": (0.5, 1.0), "leak_n0.5_tau3": (0.5, 3.0)}
    for rid in ids:
        t = rid.split("__")[0]
        key = rid.split("__", 1)[1]
        if key not in ("ref", "shape", "rig_orifice_first"):
            continue
        m, a = load(rid)
        if a is None:
            continue
        c = exp_case(t)
        off = off_of(rid)
        for st, z in c.stations.items():
            Tw = S.model_at(a, z + off)
            tm = a["t"]
            Tsat_end = float(np.min(Tw))
            dT20 = float(P.loc[t, f"plat_{st}"]) - Tsat_end   # per-test, per-sensor offset (model plateau -> data)
            dd = c.data[st]
            for vk, vv in variants.items():
                if vv is None:
                    Ts = Tw
                elif vv == "const":
                    Ts = Tw + dT20
                else:
                    Ts = sensor(tm, Tw, dT20 * (Tsat_end / 20.0) ** vv[0], vv[1], vv[0])
                Ti = np.interp(dd.t_s, tm, Ts)
                ok = (dd.t_s <= tm[-1]) & np.isfinite(dd.T_K)
                rows.append(dict(test=t, run=key, station=st, sensor=vk, dT_applied=dT20,
                                 rms=float(np.sqrt(np.mean((Ti[ok] - dd.T_K[ok]) ** 2))),
                                 rms_late=float(np.sqrt(np.mean(((Ti - dd.T_K)[ok & (dd.T_K < 60)]) ** 2))),
                                 kw_m=knee_width(tm, Ts), kw_d=knee_width(dd.t_s.values, dd.T_K.values),
                                 plat_m=plateau(tm, Ts), plat_d=float(P.loc[t, f"plat_{st}"])))
    R = pd.DataFrame(rows)
    R.to_csv(OUT / "sensor_study.csv", index=False, float_format="%.4g")
    G = R.groupby(["run", "sensor"])[["rms", "rms_late", "kw_m", "kw_d"]].mean().reset_index()
    (OUT / "sensor_study.md").write_text(G.to_markdown(index=False, floatfmt=".3g") + "\n")
    print(G.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
    # figure: 3b and 1b, rig run, raw vs sensor models
    fig, axs = plt.subplots(2, 2, figsize=(13, 8))
    for row, t in zip(axs, ("3b", "1b")):
        key = "ref" if t == "3b" else "shape"
        m, a = load(f"{t}__{key}")
        if a is None:
            continue
        c = exp_case(t)
        off = off_of(f"{t}__{key}")
        for ax, (st, z) in zip(row, c.stations.items()):
            dd = c.data[st]
            ax.plot(dd.t_s, dd.T_K, "k-", lw=2, label="data")
            Tw = S.model_at(a, z + off)
            Tsat_end = float(np.min(Tw))
            dT20 = float(P.loc[t, f"plat_{st}"]) - Tsat_end
            ax.plot(a["t"], Tw, "--", label=f"model wall ({key})")
            ax.plot(a["t"], Tw + dT20, ":", label=f"+ constant offset {dT20:.1f} K")
            for n_, tau in ((0.5, 0.0), (0.5, 3.0)):
                ax.plot(a["t"], sensor(a["t"], Tw, dT20 * (Tsat_end / 20) ** n_, tau, n_), "-", lw=1,
                        label=f"mount heat-leak sensor, n={n_}, tau20={tau} s")
            if t == "3b":
                d3 = data3b().dropna(subset=["P_PT3_kPa"])
                ax.plot(d3.t_s, [tsat(p * 1e3) for p in d3.P_PT3_kPa], "b-", lw=0.8, label="Tsat(PT3) measured")
            ax.set(xlabel="t [s]", ylabel="T [K]", title=f"{t} {st}", ylim=(15, 80))
            ax.grid(alpha=0.3)
            ax.legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(OUT / "fig_h2b_sensor.png", dpi=110)
    print(OUT / "fig_h2b_sensor.png")


def summary():
    """compact tables for the write-up (results_v050/grch2_rig/summary.md)."""
    T = pd.read_csv(OUT / "scores.csv")
    T = T[T.status == "ok"].copy()
    for st in ("SD17", "SD18"):
        T[f"err_{st}"] = T[f"tcd_m_{st}"] - T[f"tcd_d_{st}"]
    T["plat_m"] = T[["plat_m_SD17", "plat_m_SD18"]].mean(axis=1)
    T["plat_d"] = T[["plat_d_SD17", "plat_d_SD18"]].mean(axis=1)
    T["kw_m"] = T[["kw_m_SD17", "kw_m_SD18"]].mean(axis=1)
    T["kw_d"] = T[["kw_d_SD17", "kw_d_SD18"]].mean(axis=1)
    o = T[T.test != "3b"]
    valid = o[~((o.run.str.startswith("rig")) & (o.n_stalled > 0.5 * 400))]      # drop locked / unconverged runs
    agg = valid.groupby("run").agg(n=("test", "size"), rms_K=("rms_mean", "mean"),
                                   tcd_err_SD17_s=("err_SD17", "mean"), tcd_err_SD18_s=("err_SD18", "mean"),
                                   abs_err_SD17_s=("err_SD17", lambda x: np.nanmean(np.abs(x))),
                                   abs_err_SD18_s=("err_SD18", lambda x: np.nanmean(np.abs(x))),
                                   gap_model_s=("gap_m", "mean"), gap_data_s=("gap_d", "mean"),
                                   plateau_model_K=("plat_m", "mean"), plateau_data_K=("plat_d", "mean"),
                                   knee_width_model_s=("kw_m", "mean"), knee_width_data_s=("kw_d", "mean"))
    per = o.pivot(index="test", columns="run", values="rms_mean")
    gap = o.pivot(index="test", columns="run", values="gap_m")
    gap["data"] = o.groupby("test").gap_d.first()
    endf = o.pivot(index="test", columns="run", values="mdot_end")
    endf["Re-derived"] = rows_csv().mdot_from_Re_kg_s
    t3 = T[T.test == "3b"].set_index("run")[["rms_SD17", "rms_SD18", "err_SD17", "err_SD18", "gap_m", "gap_d",
                                              "plat_m", "plat_d", "kw_m", "kw_d", "mdot_mean", "mdot_end", "n_stalled"]]
    F = pd.read_csv(OUT / "flow3b.csv")
    txt = ["## Aggregate over tests 1b, 6b, 7b, 8b, 12b, 15b, 16b (locked/unconverged rig runs excluded; n = tests)",
           agg.to_markdown(floatfmt=".2f"), "", "## Station-mean RMS [K] per test", per.to_markdown(floatfmt=".1f"),
           "", "## SD18 - SD17 chilldown-time gap [s]", gap.to_markdown(floatfmt=".2f"), "",
           "## End-of-record inlet flow [kg/s]", endf.to_markdown(floatfmt=".4f"), "", "## 3b",
           t3.to_markdown(floatfmt=".3g"), "", "## 3b flow history (model inlet branch = meter position, 0.25 s mean)",
           F.to_markdown(index=False, floatfmt=".3g")]
    (OUT / "summary.md").write_text("\n".join(txt) + "\n")
    print("\n".join(txt))


if __name__ == "__main__":
    if sys.argv[1] == "summary":
        summary()
        sys.exit()
    if sys.argv[1] == "analyse":
        analyse()
        sys.exit()
    if sys.argv[1] == "sensor":
        sensor_study()
        sys.exit()
    cmd = sys.argv[1]
    if cmd == "runrefs":                # existing BCs only, single worker (fast)
        assert os.environ.get("OFCHILL_CLOSURE_STATE") == "lagged"
        run_jobs([j for j in jobs_all(rig=()) ], TAG, max_workers=int(sys.argv[2]) if len(sys.argv) > 2 else 1)
        sys.exit()
    if cmd in ("run3b", "runall", "runh2a", "runscaled"):
        assert os.environ.get("OFCHILL_CLOSURE_STATE") == "lagged"
        if cmd == "run3b":
            J = jobs_3b()
        elif cmd == "runall":           # rig (pressure-driven) runs of the 7 tests + the H2a ramp runs
            J = [j for j in jobs_all() if "__rig" in j["run_id"]] + jobs_h2a()
        elif cmd == "runh2a":
            J = jobs_h2a()
        else:
            sc = json.loads((OUT / "cda_scales.json").read_text())
            J = jobs_all(rig=("rig_u0.5_d0.5",), scales={tuple(k.split("|")): v for k, v in sc.items()})
            J = [j for j in J if "__s" in j["run_id"]]
        run_jobs(J, TAG, max_workers=int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif cmd == "data":
        data_checks()
    elif cmd == "sizes":
        for t in TESTS:
            for of_ in (False, True):
                print(t, "orifice_first" if of_ else "rig", size_cda(t, of_))
