"""Pre-registered expansion data sets (notes/preregistration_expansion.md): GRC-H2, KAIST, GRC-CH4O2.

Builds every pre-registered case with the frozen closure spec11 (orientation-appropriate buoyancy term), runs them on
OpenFLUME 0.4.0 and scores them with the pre-registered metrics.

  OFCHILL_RESULTS=results_v040 .venv040/bin/python -m ofchill.expansion run [--sets kaist grch2 ch4o2] [--sens]
  OFCHILL_RESULTS=results_v040 .venv040/bin/python -m ofchill.expansion report    -> results_v040/expansion/*.csv, *.md
  OFCHILL_RESULTS=results_v040 .venv040/bin/python -m ofchill.expansion list      (cases and boundary conditions, no runs)

Boundary-condition rules are those of the pre-registration §2 and deviations D2-D9; nothing here is tuned to the wall
temperatures. Numerics (§1): N = min(60, max(20, ceil(L/0.03))), dt = 0.05 s (0.1 s for records > 300 s).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

from .builder import build_pipe_chilldown
from .data import DATA_DIR
from .runner import RESULTS, load_run, make_job, run_jobs
from .validate4 import UF_RHO, closure_for, tsat

TAG = "expansion"
SIGMA = 5.670374e-8
RHO_SS316 = 8000.0


def _cp():
    import CoolProp.CoolProp as CP

    return CP


def psat_of(T, fluid):
    return float(_cp().PropsSI("P", "T", float(T), "Q", 0, fluid))


def n_segments(L):
    return int(min(60, max(20, math.ceil(L / 0.03))))


def dt_for(t_end):
    return 0.1 if t_end > 300 else 0.05


# ----------------------------------------------------------------------------- parasitic heat (pre-registration D7)
def radiation_parasitic(D, OD, eps_tube, T_sur, eps_sur=None, D_sur=None, h_gas_outer=0.0):
    """Linear fit q0 + h (T_sur - Tw) [W/m2 inner area] of radiation (+ gas conduction) over Tw = 80..300 K."""
    if eps_sur is None or D_sur is None:
        eps_eff = eps_tube
    else:
        eps_eff = 1.0 / (1.0 / eps_tube + (OD / D_sur) * (1.0 / eps_sur - 1.0))
    Tw = np.linspace(80.0, min(300.0, T_sur), 50)
    q_outer = eps_eff * SIGMA * (T_sur**4 - Tw**4) + h_gas_outer * (T_sur - Tw)
    q_inner = q_outer * OD / D
    A = np.c_[np.ones_like(Tw), T_sur - Tw]
    (q0, h), *_ = np.linalg.lstsq(A, q_inner, rcond=None)
    return (float(q0), float(h), float(T_sur))


def insulation_parasitic(D, OD, t_ins, k_ins, h_out, T_amb):
    """Series conduction through insulation + outer convection, per unit inner area."""
    r1, r2 = OD / 2, OD / 2 + t_ins
    R = math.log(r2 / r1) / (2 * math.pi * k_ins) + 1.0 / (h_out * 2 * math.pi * r2)  # K m / W
    U_inner = 1.0 / (R * math.pi * D)
    return (0.0, U_inner, T_amb)


# ----------------------------------------------------------------------------- case container
@dataclass
class Case:
    dataset: str
    case_id: str
    fluid: str
    orientation: str          # 'horizontal' | 'vertical'
    L: float
    D: float
    OD: float
    wall_rho: float
    wall_material: str
    beta_wall: str
    stations: dict            # name -> z [m]
    wall_T0: list             # [(z, T)] for interpolation
    mdot: list                # [[t, kg/s]]
    p_in: list                # [[t, Pa]]
    p_out: list               # [[t, Pa]]
    T_in: float | None        # None -> saturated liquid
    t_end: float
    parasitic: tuple | None
    data: dict = field(default_factory=dict)        # station -> DataFrame(t_s, T_K)
    tsat_data: dict = field(default_factory=dict)   # station -> (t, Tsat) arrays or scalar
    score_quality: dict = field(default_factory=dict)  # station -> 'full' | 'raster'
    cls: str = "B"
    notes: str = ""
    variant: str = "primary"
    N_override: int | None = None
    closure_state: str = "current"   # OpenFLUME >= 0.4.1 settings.closureFluidState (D12: "lagged")
    dt_override: float | None = None

    @property
    def run_id(self):
        return f"{self.dataset}__{self.case_id}__{self.variant}"


def _closure(c: Case):
    suffix = "_gv" if c.orientation == "vertical" else "_gh"
    P_ref = float(np.mean([p for _, p in c.p_in]))
    return closure_for("spec11" + suffix, fluid=c.fluid, wall=c.beta_wall, P_ref=P_ref, D=c.D, g=9.81)


def build(c: Case):
    xs, Ts = zip(*sorted(c.wall_T0))
    N = c.N_override or n_segments(c.L)
    return build_pipe_chilldown(
        L=c.L, D=c.D, OD=c.OD, wall_rho=c.wall_rho, wall_material=c.wall_material, closure=_closure(c),
        fluid=c.fluid, wall_T0=lambda x: float(np.interp(x, xs, Ts)),
        p_in_schedule=c.p_in, p_out_schedule=c.p_out, mdot_schedule=c.mdot, N=N, dt=c.dt_override or dt_for(c.t_end),
        end_time=c.t_end, inlet_quality=None if c.T_in is not None else 0.0, inlet_temperature=c.T_in,
        stations=dict(c.stations), parasitic=c.parasitic, name=f"{c.dataset} {c.case_id} ({c.variant})",
        settings=({"closureFluidState": c.closure_state} if c.closure_state != "current" else None))


def _sched(t, v):
    t, v = np.asarray(t, float), np.asarray(v, float)
    ok = np.isfinite(t) & np.isfinite(v)
    t, v = t[ok], v[ok]
    if t[0] > 0:
        t, v = np.r_[0.0, t], np.r_[v[0], v]
    return [[float(a), float(b)] for a, b in zip(t, v)]


def _const(v, t_end):
    return [[0.0, float(v)], [float(t_end), float(v)]]


def _read(path):
    return pd.read_csv(path, comment="#")


# ----------------------------------------------------------------------------- KAIST
KD = DATA_DIR / "kaist_7m"
K_L, K_D, K_OD = 7.0, 0.0102, 0.0127
K_FLUID = {"LN2": "Nitrogen", "LAr": "Argon", "LOX": "Oxygen"}
K_TIN = {"LN2": 88.4, "LAr": 102.4, "LOX": None}            # D5
K_POUT_RATIO = {"LN2": 0.976, "LAr": 0.976, "LOX": 0.986}   # D5
K_TABLE = {  # thesis Tables 2-3..2-5 (avg P_in kPa, avg G kg/m2 s) for the simulated cases
    ("LN2", 6): (338, 47.5), ("LN2", 4): (373, 55.6), ("LN2", 13): (250, 32.3),
    ("LAr", 12): (383, 60.0), ("LAr", 4): (296, 44.4), ("LAr", 10): (362, 56.9),
    ("LOX", 1): (1102, 75.9), ("LOX", 5): (817, 41.6), ("LOX", 12): (557, 24.5),
}


def kaist_tin(fl, p_in):
    """D5 as corrected by D10: the D5 temperature only where it is below Tsat at the lowest inlet pressure of the
    record (minus 0.05 K, as D8); otherwise saturated liquid (None)."""
    T = K_TIN[fl]
    if T is None:
        return None
    pmin = min(p for _, p in p_in)
    return T if T < tsat(pmin, K_FLUID[fl]) - 0.05 else None


def _kaist_geom(fl):
    if fl == "LOX":
        par = insulation_parasitic(K_D, K_OD, 0.021, 0.036, 5.0, 293.0)
        return dict(wall_rho=RHO_SS316, wall_material="stainless-steel-316", beta_wall="ss304", parasitic=par)
    par = radiation_parasitic(K_D, K_OD, 0.453, 293.0, eps_sur=0.453, D_sur=0.0254 - 2 * 0.00165)
    return dict(wall_rho=UF_RHO, wall_material="stainless-steel-304", beta_wall="ss304", parasitic=par)


def kaist_cases(bc=None):
    """bc: 'mean' (default; constant table-average G and P_in, P_out = ratio x P_in, as in Jin's own 1-D simulations,
    thesis Fig. 4-4) or 'measured' (the noisy measured mdot(t), P_in(t), P_out(t) of the full-history cases and
    Fig. 2-11 P_in(t)). Env OFCHILL_KAIST_BC overrides."""
    import os
    bc = bc or os.environ.get("OFCHILL_KAIST_BC", "mean")
    out = []
    full = {"LN2": ("fig2-8_LN2_case6", 6), "LAr": ("fig2-9_LAr_case12", 12), "LOX": ("fig2-10_LOX_case1", 1)}
    for fl, (fn, case) in full.items():
        d = _read(KD / f"{fn}.csv")
        st = {"A": 1.0, "B": 6.5} if fl != "LOX" else {"A": 1.0, "C2": 5.0, "B": 6.5}
        cols = {"A": "Tw_A_K", "B": "Tw_B_K", "C2": "Tw_C2_side_K"}
        data, T0 = {}, []
        for s, z in st.items():
            dd = d[["t_s", cols[s]]].dropna().rename(columns={cols[s]: "T_K"})
            data[s] = dd
            T0.append((z, float(dd.T_K.iloc[0])))
        tsd = {s: (d.t_s.values, d.Tsat_K.values) for s in st}
        t_end = float(d.t_s.max())
        if bc == "measured":
            mdot = _sched(d.t_s, d.mdot_kg_s.clip(lower=0))
            p_in, p_out = _sched(d.t_s, d.P_in_kPa * 1e3), _sched(d.t_s, d.P_out_kPa * 1e3)
            note = "full measured histories (vector extraction)"
        else:
            Pin, G = K_TABLE[(fl, case)]
            mdot = _const(G * math.pi / 4 * K_D**2, t_end)
            p_in, p_out = _const(Pin * 1e3, t_end), _const(Pin * 1e3 * K_POUT_RATIO[fl], t_end)
            note = "wall/fluid T histories (vector extraction); constant table-average G and P_in as in Jin's simulations"
        out.append(Case("KAIST", f"{fl}_case{case}", K_FLUID[fl], "horizontal", K_L, K_D, K_OD, **_kaist_geom(fl),
                        stations=st, wall_T0=T0, mdot=mdot, p_in=p_in,
                        p_out=p_out, T_in=kaist_tin(fl, p_in),
                        t_end=t_end, data=data,
                        tsat_data=tsd, score_quality={s: "full" for s in st}, cls="B",
                        notes=note))
    f211 = _read(KD / "fig2-11_inlet_pressure.csv")
    for fl, case in (("LN2", 4), ("LN2", 13), ("LAr", 4), ("LAr", 10), ("LOX", 5), ("LOX", 12)):
        d = _read(KD / f"fig4-4_{fl}_case{case}.csv")
        st = {"A": 1.0, "B": 6.5} if fl != "LOX" else {"A": 1.0, "C2": 5.0, "B": 6.5}
        data, T0 = {}, []
        for s, z in st.items():
            col, flag = f"Tw_{s}_K", f"flag_{s}"
            dd = d[["t_s", col, flag]].dropna(subset=[col]).rename(columns={col: "T_K", flag: "flag"})
            data[s] = dd
            T0.append((z, float(dd.T_K.iloc[0])))
        Pin, G = K_TABLE[(fl, case)]
        t_end = float(d.t_s.max())
        h = f211[(f211.fluid == fl) & (f211.case == case)]
        if len(h) and bc == "measured":
            p_in = _sched(h.t_s, h.P_in_kPa * 1e3)
            if p_in[-1][0] < t_end:
                p_in.append([t_end, p_in[-1][1]])
            p_out = [[t, p * K_POUT_RATIO[fl]] for t, p in p_in]
            pnote = "P_in(t) from Fig. 2-11"
        else:
            p_in, p_out = _const(Pin * 1e3, t_end), _const(Pin * 1e3 * K_POUT_RATIO[fl], t_end)
            pnote = "table-average P_in"
        mdot = _const(G * math.pi / 4 * K_D**2, t_end)
        Pm = 0.5 * (1 + K_POUT_RATIO[fl]) * Pin * 1e3
        Ts = tsat(Pm, K_FLUID[fl])
        out.append(Case("KAIST", f"{fl}_case{case}", K_FLUID[fl], "horizontal", K_L, K_D, K_OD, **_kaist_geom(fl),
                        stations=st, wall_T0=T0, mdot=mdot, p_in=p_in, p_out=p_out, T_in=kaist_tin(fl, p_in), t_end=t_end,
                        data=data, tsat_data={s: Ts for s in st}, score_quality={s: "raster" for s in st}, cls="B",
                        notes=f"Fig. 4-4 raster; table-average G; {pnote}"))
    return out


# ----------------------------------------------------------------------------- GRC-H2
HD = DATA_DIR / "grc_lh2_upflow"
H_L, H_D, H_OD = 2.29, 0.01021, 0.0127
H_ST = {"SD17": 0.371, "SD18": 1.286}
H_TESTS = ["1b", "3b", "6b", "7b", "8b", "12b", "15b", "16b"]


GRCH2_SMOOTH_SIGMA = 0.5   # s, Gaussian low-pass applied after the monotone (isotonic) fit


def _isotonic(y):
    """least-squares monotone non-decreasing fit (pool-adjacent-violators), equal weights."""
    blocks = []
    for yi in np.asarray(y, float):
        blocks.append([yi, 1.0, 1])
        while len(blocks) > 1 and blocks[-2][0] > blocks[-1][0]:
            v2, w2, c2 = blocks.pop()
            v1, w1, c1 = blocks.pop()
            blocks.append([(v1 * w1 + v2 * w2) / (w1 + w2), w1 + w2, c1 + c2])
    return np.concatenate([np.full(c, v) for v, _, c in blocks])


def grch2_smooth_flow(sigma=GRCH2_SMOOTH_SIGMA):
    """Smoothed 3b flow history (t, mdot): the measured meter flow (Sakowski Fig. 30, clipped at 0) fitted by a
    monotone non-decreasing least-squares (isotonic) regression, which removes the 5-13 s oscillation (meter
    readings of vapour slugs, not a physical flow history) and preserves the delivered mass, then a Gaussian
    low-pass (sigma, edge values held) that rounds the steps of the isotonic fit; monotone by construction."""
    d3 = _read(HD / "test3b_LH2_upflow.csv")
    m3 = d3[["t_s", "mdot_kg_s"]].dropna()
    t = m3.t_s.to_numpy(float)
    y = m3.mdot_kg_s.clip(lower=0).to_numpy(float)
    iso = _isotonic(y)
    dt = float(np.median(np.diff(t)))
    n = int(round(4 * sigma / dt))
    k = np.arange(-n, n + 1) * dt
    ker = np.exp(-0.5 * (k / sigma) ** 2)
    ker /= ker.sum()
    sm = np.convolve(np.r_[np.full(n, iso[0]), iso, np.full(n, iso[-1])], ker, "valid")
    return t, sm


def grch2_cases(sens=False):
    cases = pd.read_csv(HD / "grc_lh2_cases.csv", comment="#").set_index("test")
    d3 = _read(HD / "test3b_LH2_upflow.csv")
    ratio = float(np.nanmean(d3.P_PT4_kPa / d3.P_PT3_kPa))
    m3 = d3[["t_s", "mdot_kg_s"]].dropna()
    par = radiation_parasitic(H_D, H_OD, 0.453, 250.0)
    out = []
    for t in H_TESTS:
        row = cases.loc[t]
        d = _read(HD / f"test{t}_LH2_upflow.csv")
        t_end = float(d.t_s.max())
        data, T0 = {}, []
        for s, z in H_ST.items():
            dd = d[["t_s", f"Tw_{s}_K"]].dropna().rename(columns={f"Tw_{s}_K": "T_K"})
            data[s] = dd
            T0.append((z, float(dd.T_K.iloc[0])))
        variants = ["primary"] + (["sens_3bshape"] if sens and t != "3b" else [])
        for v in variants:
            if t == "3b":
                mdot = _sched(m3.t_s, m3.mdot_kg_s.clip(lower=0))
                p3 = d3[["t_s", "P_PT3_kPa"]].dropna()
                p4 = d3[["t_s", "P_PT4_kPa"]].dropna()
                p_in, p_out = _sched(p3.t_s, p3.P_PT3_kPa * 1e3), _sched(p4.t_s, p4.P_PT4_kPa * 1e3)
                Pref = p3.P_PT3_kPa.values * 1e3
                tsd = {s: (p3.t_s.values, np.array([tsat(p, "Hydrogen") for p in Pref])) for s in H_ST}
                note = "measured mdot, PT3, PT4"
            else:
                mf = float(row.mdot_from_Re_kg_s)
                if v == "primary":
                    mdot = _const(mf, t_end)
                    note = "constant mdot from Re (D2)"
                else:
                    shape = m3.mdot_kg_s.clip(lower=0).values / float(m3.mdot_kg_s.iloc[-1])
                    tt = m3.t_s.values * (t_end / float(m3.t_s.iloc[-1]))
                    mdot = _sched(tt, shape * mf)
                    note = "3b flow shape scaled to Re-derived final flow (sensitivity, D2)"
                Pin = float(row.Psat_initial_kPa) * 1e3
                p_in, p_out = _const(Pin, t_end), _const(Pin * ratio, t_end)
                tsd = {s: tsat(Pin, "Hydrogen") for s in H_ST}
            c = Case("GRC-H2", t, "Hydrogen", "vertical", H_L, H_D, H_OD, UF_RHO, "stainless-steel-304", "ss304",
                     stations=dict(H_ST), wall_T0=T0, mdot=mdot, p_in=p_in, p_out=p_out, T_in=None, t_end=t_end,
                     parasitic=par, data=data, tsat_data=tsd, score_quality={s: "full" for s in H_ST}, cls="A",
                     notes=note, variant=v)
            out.append(c)
    return out


# ----------------------------------------------------------------------------- GRC-CH4O2
GD = DATA_DIR / "grc_ch4o2_horizontal"
G_FLUID = {"LOX": "Oxygen", "LCH4": "Methane"}
G_SHIFT = {("20170202", "LOX", "in"): 595.0, ("20170214", "LOX", "in"): 795.0}   # D9


def _grc_files():
    """(test, fluid, line) -> {station: file}; prefer TC-resolved files, fall back to the 3-sensor average."""
    tab = pd.read_csv(GD / "grc_ch4o2_cases.csv", comment="#")
    groups = {}
    for _, r in tab.iterrows():
        if not isinstance(r.files, str):
            continue
        for f in r.files.split(";"):
            date, fl, line, st = f.replace(".csv", "").split("_")[:4]
            avg = f.endswith("_avg.csv")
            key = (int(r.test), fl, line)
            groups.setdefault(key, {})
            sid = st
            if sid not in groups[key] or (groups[key][sid].endswith("_avg.csv") and not avg):
                groups[key][sid] = f
    return tab, groups


def ch4o2_cases(sens=False):
    tab, groups = _grc_files()
    stations = pd.read_csv(GD / "grc_ch4o2_stations.csv", comment="#")
    out = []
    for (test, fl, line), files in sorted(groups.items()):
        row = tab[(tab.test == test) & (tab.line == ("In" if line == "in" else "Out"))].iloc[0]
        fluid = G_FLUID[fl]
        lkey = f"{fl}_{line}"
        sg = stations[stations.line == lkey].set_index("station")
        L, OD, wall = float(row.line_length_m), float(row.line_OD_m), float(row.line_wall_m)
        D = OD - 2 * wall
        if line == "out":
            par = insulation_parasitic(D, OD, 0.0508, 0.0245, 5.0, 307.0)
        else:
            par = radiation_parasitic(D, OD, 0.5, 300.0, h_gas_outer=0.35)
        data, T0, tsd = {}, [], {}
        t_end = 0.0
        for st, f in files.items():
            d = _read(GD / f)
            date = f.split("_")[0]
            shift = G_SHIFT.get((date, fl, line), 0.0)
            d = d.assign(t_s=d.t_s - shift)
            col = "Tw_side_K" if "Tw_side_K" in d else ("Tw_avg_K" if "Tw_avg_K" in d else
                                                        [c for c in d.columns if c.startswith("Tw")][0])
            dd = d[["t_s", col]].dropna().rename(columns={col: "T_K"})
            dd = dd[dd.t_s >= 0]
            for extra in ("Tw_top_K", "Tw_bottom_K"):
                if extra in d:
                    data[f"{st}_{extra.split('_')[1]}"] = d[["t_s", extra]].dropna().rename(columns={extra: "T_K"})
            z = float(sg.loc[int(st.replace("st", "")), "z_from_inlet_m"])
            data[st] = dd
            T0.append((z, float(dd.T_K.iloc[0])))
            t_end = max(t_end, float(dd.t_s.max()))
            if "Tsat_K" in d and d.Tsat_K.notna().sum() > 2:
                ts = d[["t_s", "Tsat_K"]].dropna()
                tsd[st] = (ts.t_s.values, ts.Tsat_K.values)
        Pin = float(row.P_inlet_kPa) * 1e3
        for st in data:
            tsd.setdefault(st.split("_")[0], tsat(Pin, fluid))
        tsd = {k: tsd.get(k.split("_")[0], tsat(Pin, fluid)) for k in data}
        T_in = float(row.T_inlet_K) if float(row.T_inlet_K) < tsat(Pin, fluid) - 0.05 else None   # D8
        st_z = {st: float(sg.loc[int(st.split("_")[0].replace("st", "")), "z_from_inlet_m"]) for st in data}
        variants = [("primary", float(row.mdot_recommended_kg_s))]
        if sens and fl == "LOX" and line == "in":
            variants.append(("sens_statedID", float(row.mdot_G_x_A_statedID_kg_s)))
        for v, mf in variants:
            out.append(Case("GRC-CH4O2", f"T{test}_{fl}_{line}", fluid, "horizontal", L, D, OD, UF_RHO,
                            "stainless-steel-304", "ss304", stations=st_z,
                            wall_T0=sorted(set(T0)), mdot=_const(mf, t_end), p_in=_const(Pin, t_end),
                            p_out=_const(101325.0, t_end), T_in=T_in, t_end=t_end, parasitic=par, data=data,
                            tsat_data=tsd, score_quality={s: "full" for s in data}, cls="B",
                            notes=f"Table 6 G, P_inlet; files {';'.join(files.values())}", variant=v))
    return out


SETS = {"kaist": kaist_cases, "grch2": grch2_cases, "ch4o2": ch4o2_cases}


def all_cases(sets, sens=False):
    out = []
    for s in sets:
        out += SETS[s](sens=sens) if s != "kaist" else SETS[s]()
    return out


# ----------------------------------------------------------------------------- scoring (pre-registration §3, D9)
def tcd(t, T, Tsat):
    thr = (np.interp(t, *Tsat) if isinstance(Tsat, tuple) else np.full_like(np.asarray(t, float), Tsat)) + 10.0
    dd = np.asarray(T) - thr
    i = np.where(dd < 0)[0]
    if len(i) == 0:
        return None
    i = i[0]
    if i == 0:
        return float(t[0])
    return float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def quench(t, T, Tsat_end):
    """Generalized detect_quench (D9): w = max(1 s, 2 dt_sample). Returns (t_q, T_knee) or (None, None)."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    if len(t) < 20:
        return None, None
    dts = float(np.median(np.diff(t)))
    w = max(1.0, 2 * dts)
    tu = np.arange(t[0], t[-1], min(dts, 0.1 * w))
    Tu = np.interp(tu, t, T)
    k5 = max(3, int(round(0.25 * w / (tu[1] - tu[0]))) | 1)
    Ts = pd.Series(Tu).rolling(k5, center=True, min_periods=1).mean().to_numpy()
    r = -np.gradient(Ts, tu)
    ok = tu > tu[0] + 1.5 * w
    if ok.sum() < 10:
        return None, None
    k = np.where(ok)[0][np.argmax(r[ok])]
    base = (tu >= tu[k] - 3 * w) & (tu <= tu[k] - w)
    if base.sum() < 3:
        return None, None
    r_fb = max(float(np.median(r[base])), 0.05)
    win = (tu >= tu[k] - w) & (tu <= tu[k] + w)
    drop = Ts[win].max() - Ts[win].min()
    if not (r[k] > max(4 * r_fb, 10.0 / max(1.0, w)) and drop >= 15.0 and Ts[k] > Tsat_end + 2):
        return None, None
    j = k
    while j > 0 and r[j] > 2 * r_fb:
        j -= 1
    return float(tu[k]), float(Ts[j])


def score_case(c: Case, arrs):
    rows = []
    if arrs is None:
        return rows
    tm = arrs["t"]
    wx = arrs["wall_x"]
    for st, dd in c.data.items():
        z = c.stations[st] if st in c.stations else c.stations[st.split("_")[0]]
        Tm = np.array([np.interp(z, wx, arrs["wall_T"][:, i]) for i in range(len(tm))])
        td, Td = dd.t_s.values, dd.T_K.values
        Tsat = c.tsat_data.get(st, c.tsat_data.get(st.split("_")[0]))
        Tsat_end = float(Tsat[1][-1]) if isinstance(Tsat, tuple) else float(Tsat)
        good = np.ones_like(Td, bool)
        if "flag" in dd:
            good = (dd["flag"].values != 2)
        m = (td >= tm[0]) & (td <= tm[-1]) & good
        rms = float(np.sqrt(np.mean((np.interp(td[m], tm, Tm) - Td[m]) ** 2))) if m.sum() > 5 else np.nan
        a_d, a_m = tcd(td, Td, Tsat), tcd(tm, Tm, Tsat)
        if a_m is not None and a_m > td[-1] * 1.0 + 1e-9 and a_d is None:
            a_m_in = None
        else:
            a_m_in = a_m
        if a_d is not None and a_m is not None:
            outcome = "hit"
        elif a_d is not None:
            outcome = "miss"
        elif a_m_in is not None:
            outcome = "false"
        else:
            outcome = "none"
        qd, kd = quench(td, Td, Tsat_end)
        qm, km = quench(tm, Tm, Tsat_end)
        rows.append(dict(dataset=c.dataset, case=c.case_id, variant=c.variant, cls=c.cls, station=st, z=z,
                         quality=c.score_quality.get(st, "full"), scored=("_" not in st), rms_K=rms,
                         tcd_d=a_d, tcd_m=a_m, tcd_err_rel=(a_m - a_d) / a_d if (a_d and a_m) else np.nan,
                         outcome=outcome, tq_d=qd, tq_m=qm, Tknee_d=kd, Tknee_m=km, t_end_data=float(td[-1])))
    return rows


# ----------------------------------------------------------------------------- run / report
def jobs(cases, timeout=7200.0):
    J = []
    for c in cases:
        spec = {"dataset": c.dataset, "case": c.case_id, "variant": c.variant, "notes": c.notes}
        J.append(make_job(c.run_id, build(c), spec, timeout=timeout))
    return J


def report(sets, sens=True):
    out = RESULTS / TAG
    out.mkdir(parents=True, exist_ok=True)
    rows, runs = [], []
    for c in all_cases(sets, sens=sens):
        try:
            meta, arrs = load_run(TAG, c.run_id)
        except (FileNotFoundError, KeyError):
            meta, arrs = {"status": "not run"}, None
        runs.append(dict(run=c.run_id, status=meta.get("status"), converged=meta.get("converged"),
                         stalled=meta.get("stalled_steps"), solve_s=meta.get("solve_s"), notes=c.notes))
        if meta.get("status") == "ok":
            rows += score_case(c, arrs)
    st = pd.DataFrame(rows)
    pd.DataFrame(runs).to_csv(out / "runs.csv", index=False)
    if st.empty:
        print("no results"); return
    st.to_csv(out / "stations.csv", index=False, float_format="%.4g")
    crit = criteria(st)
    crit.to_csv(out / "criteria.csv", index=False)
    (out / "criteria.md").write_text(crit.to_markdown(index=False) + "\n")
    print(crit.to_string(index=False))


def criteria(st):
    """Pre-registered pass/fail per data set (§3), primary variant only, scored stations."""
    R = []
    p = st[(st.variant == "primary") & st.scored]
    for ds, g in p.groupby("dataset"):
        miss = int((g.outcome == "miss").sum())
        whole = []
        for case, gc in g.groupby("case"):
            if gc.tcd_d.notna().all():
                td, tmv = gc.tcd_d.max(), gc.tcd_m.max() if gc.tcd_m.notna().all() else np.nan
                whole.append(abs(tmv / td - 1) if np.isfinite(tmv) else np.inf)
        p2 = float(np.mean(whole)) if whole else np.nan
        rms = float(g.rms_K.mean())
        tqe = []
        for case, gc in g.groupby("case"):
            tdw = gc.tcd_d.max()
            for _, r in gc.iterrows():
                if r.tq_d is not None and r.tq_m is not None and np.isfinite(r.tq_d) and np.isfinite(r.tq_m) and np.isfinite(tdw):
                    tqe.append(abs(r.tq_m - r.tq_d) / tdw)
        a2 = float(np.mean(tqe)) if tqe else np.nan
        kn = g.dropna(subset=["Tknee_d", "Tknee_m"])
        r1 = float((kn.Tknee_m - kn.Tknee_d).abs().mean()) if len(kn) else np.nan
        cls = g.cls.iloc[0]
        row = dict(dataset=ds, cls=cls, n_cases=g.case.nunique(), n_stations=len(g),
                   P1_misses=miss, P1=("pass" if miss == 0 else "FAIL"),
                   P2_whole_tcd_MARE=p2, P2=("pass" if p2 <= 0.15 else "FAIL") if np.isfinite(p2) else "n/a",
                   mean_station_RMS_K=rms, tq_MAE_over_tcd=a2, R1_knee_MAE_K=r1,
                   R1=("pass" if r1 <= 10 else "FAIL") if np.isfinite(r1) else "n/a")
        if cls == "A":
            row["A1"] = "pass" if rms <= 20 else "FAIL"
            row["A2"] = ("pass" if a2 <= 0.15 else "FAIL") if np.isfinite(a2) else "n/a"
        else:
            last = g.loc[g.groupby("case").z.idxmax()]
            rms_last = float(last.rms_K.mean())
            local_fail = rms_last > 20 or (np.isfinite(a2) and a2 > 0.15)
            row["B1_last_station_RMS_K"] = rms_last
            row["B1"] = ("pass (local fails, total ok)" if (row["P2"] == "pass" and local_fail) else
                         "local also ok: guideline too strict" if row["P2"] == "pass" else "P2 fails")
        R.append(row)
    return pd.DataFrame(R)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "report", "list"])
    ap.add_argument("--sets", nargs="+", default=list(SETS))
    ap.add_argument("--sens", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--coarse", type=int, help="diagnostic only: N segments (variant coarse_N<N>), not scored")
    ap.add_argument("--coarse-dt", type=float, default=0.2)
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--lagged", action="store_true", help="closureFluidState='lagged' (OpenFLUME >= 0.4.1)")
    ap.add_argument("--grid", type=int, help="grid study (D11): N segments with the registered dt (tag expansion_grid)")
    ap.add_argument("--dt-half", action="store_true", help="grid study: half the registered dt (D12 lag check)")
    ap.add_argument("--scoreN", type=int, help="scored runs at this N (D11 outcome); tag expansion")
    a = ap.parse_args(argv)
    cases = all_cases(a.sets, sens=a.sens)
    if a.only:
        cases = [c for c in cases if any(o in c.run_id for o in a.only)]
    if a.lagged:
        import dataclasses
        cases = [dataclasses.replace(c, closure_state="lagged") for c in cases]
    if a.scoreN:
        import dataclasses
        cases = [dataclasses.replace(c, N_override=a.scoreN) for c in cases]
    if a.grid:
        import dataclasses
        cases = [dataclasses.replace(c, N_override=a.grid,
                                     dt_override=(dt_for(c.t_end) / 2 if a.dt_half else None),
                                     variant=f"{c.variant}_grid_N{a.grid}" + ("_dthalf" if a.dt_half else ""))
                 for c in cases if c.variant == "primary"]
        if a.cmd == "run":
            run_jobs(jobs(cases), tag=TAG + "_grid", max_workers=a.workers, retry_failed=a.retry_failed)
        return
    if a.coarse:
        import dataclasses
        cases = [dataclasses.replace(c, N_override=a.coarse, dt_override=a.coarse_dt,
                                     variant=f"{c.variant}_coarse_N{a.coarse}") for c in cases if c.variant == "primary"]
    if a.only:
        cases = [c for c in cases if any(o in c.run_id for o in a.only)]
    if a.cmd == "list":
        for c in cases:
            print(f"{c.run_id:40s} {c.fluid:8s} L={c.L} D={c.D:.4f} N={n_segments(c.L)} dt={dt_for(c.t_end)} "
                  f"t_end={c.t_end:.0f} mdot0={c.mdot[0][1]:.4g} Pin0={c.p_in[0][1]/1e3:.0f}kPa "
                  f"Pout0={c.p_out[0][1]/1e3:.0f} T_in={c.T_in} par={tuple(round(x,2) for x in c.parasitic)} "
                  f"st={list(c.data)} | {c.notes}")
        return
    if a.cmd == "run":
        run_jobs(jobs(cases), tag=TAG + ("_coarse" if a.coarse else ""), max_workers=a.workers,
                 retry_failed=a.retry_failed)
    if a.coarse:
        coarse_report(cases)
    else:
        report(a.sets, sens=True)


def coarse_report(cases):
    """Diagnostic table for coarse runs (not pre-registered scoring)."""
    rows = []
    for c in cases:
        try:
            meta, arrs = load_run(TAG + "_coarse", c.run_id)
        except (FileNotFoundError, KeyError):
            continue
        if meta.get("status") == "ok":
            rows += score_case(c, arrs)
        else:
            rows.append(dict(dataset=c.dataset, case=c.case_id, station="-", outcome=meta.get("status")))
    df = pd.DataFrame(rows)
    out = RESULTS / (TAG + "_coarse")
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "stations.csv", index=False, float_format="%.4g")
    cols = [k for k in ["dataset", "case", "station", "rms_K", "tcd_d", "tcd_m", "outcome", "tq_d", "tq_m"] if k in df]
    print(df[cols].to_string(index=False))


if __name__ == "__main__":
    main()


def grid_compare(run_ids, Ns, tag=TAG + "_grid", pairs=None):
    """D11: model-only convergence between consecutive N (RMS of wall-history difference over the data record at each
    scored station, and relative change of model t_cd)."""
    import dataclasses
    base = {c.run_id: c for c in all_cases(list(SETS))}
    rows = []
    for rid in run_ids:
        c = base[rid]
        hist = {}
        for N in Ns:
            try:
                meta, a = load_run(tag, f"{c.dataset}__{c.case_id}__primary_grid_N{N}")  # N may be '30_dthalf'

            except (FileNotFoundError, KeyError):
                continue
            if meta.get("status") != "ok":
                continue
            hist[N] = a
        for N1, N2 in (pairs or list(zip(Ns, Ns[1:]))):
            if N1 not in hist or N2 not in hist:
                continue
            for st, dd in c.data.items():
                if "_" in st:
                    continue
                z = c.stations[st]
                tt = dd.t_s.values
                f = lambda a: np.interp(tt, a["t"], [np.interp(z, a["wall_x"], a["wall_T"][:, i]) for i in range(len(a["t"]))])  # noqa: E731
                T1, T2 = f(hist[N1]), f(hist[N2])
                Ts = c.tsat_data.get(st)
                t1, t2 = tcd(tt, T1, Ts), tcd(tt, T2, Ts)
                rows.append(dict(case=rid, station=st, N1=N1, N2=N2, rms_diff_K=float(np.sqrt(np.mean((T1 - T2) ** 2))),
                                 tcd_N1=t1, tcd_N2=t2,
                                 tcd_change=(abs(t2 / t1 - 1) if (t1 and t2) else (0.0 if t1 == t2 else np.inf))))
    df = pd.DataFrame(rows)
    if not df.empty:
        df["converged"] = (df.rms_diff_K <= 2.0) & (df.tcd_change <= 0.02)
    return df
