"""Blind prediction set 2 (notes/preregistration_blind2.md, with its Deviations): builders, runs and scoring.

Frozen correlation c16f (closures.SPEC14['c16f']); nothing here touches closure terms. Builders encode geometry,
materials, insulation and boundary conditions only, as the protocol and the data READMEs state.

  UF-2017    Chung et al. 2021 bare Cases 1-3 (data/uf2017_npj): the UF 2016 tube and pipeline (builder.build_uf_case
             network, no gravity term), constant G_ave and T_in from t = 0, P_in at the inlet, outlet P_in x the
             UF 2016 P2/P1 (per-test time mean, mean over the ten tests), beta as phase2.variant_for_case with
             P_mean = mean(P_in, P2); initial wall T linear through the station values at the first record time
             (filled columns where hidden; deviation 2026-12-18), uniform where only the upstream station is recorded; N 20, dt 0.05 s, horizon 1.3 x record (devH).
  NBS-LEN    NASA-CR-91256 Fig. 8, LN2 on the NBS line shortened to 150/82/25 ft: validate4.build_nbs geometry and
             drive (K = 2, P_out 83.08 kPa) with L shortened; inlet 75.7 K at P_drive; uniform initial wall T = mean
             first recorded wall T of the NBS 9264 LN2 runs; discharge station 0.6 m from the line end; N 30, dt 2 s;
             run length 1.6 x measured t_cd; model t_cd = T_sat(local model pressure) + 10 K at the discharge station.
  NBS9       NBS 9264 Fig. 9, saturated LH2 7.6 atm, 200 ft line: build_nbs network (K = 2, P_out 83.08 kPa),
             initial wall T linear through the t = 0 values of stations 1, 3, 4; N 30, dt 0.5 s, horizon 1.6 x record;
             NBS LH2 scoring (30 K floor, T_sat(P_drive)); station 2 not t_cd scored; whole-section t_cd = station 4.
  VDS-LOWRE  excluded (deviation 2026-12-17, criterion (e)).

  OFCHILL_RESULTS=results_v050 OFCHILL_CLOSURE_STATE=lagged .venv050/bin/python -m ofchill.blind2 run [--workers 8]
  ... -m ofchill.blind2 grid        grid check (N/2, 2N) on the first test of each set
  ... -m ofchill.blind2 report      -> notes/blind_results2/
"""
from __future__ import annotations

import argparse
import importlib.util
import io
import math
import os
from pathlib import Path

import numpy as np
import pandas as pd

from .builder import build_pipe_chilldown
from .data import DATA_DIR, UF_GEOM, load_uf_case
from .devset import LH2_RMS_MIN_T, UF_HORIZON, ClosureCtx, DevCase, _c14, _df
from .devscore import model_at
from .runner import RESULTS, load_run, make_job, run_jobs
from .validate4 import NBS_D, NBS_L, NBS_OD, NBS_RHO, NBS_STATIONS, nbs_data, nbs_meta, tsat

VARIANT = "c16f"
TAG = "blind2"
NBS_HORIZON = 1.6          # NBS end time = 1.6 x record (devset.NBS_RUNS: 128/79.96, 400/249.8, ...)
NBS_K, NBS_POUT = 2.0, 83082.0
ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("OFCHILL_BLIND2_OUT", ROOT / "notes" / "blind_results2"))   # report folder


def _score_mod():
    p = ROOT / "chilldown-db-package" / "scoring" / "score.py"
    spec = importlib.util.spec_from_file_location("cd_score", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SC = _score_mod()


def _csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(io.StringIO("".join(l for l in path.open() if not l.startswith("#"))))


def closure(ctx: ClosureCtx, **cp):
    """frozen c16f for a case context (devset._c14 with the 'c16f' preset; cp only carries beta for UF-2017)."""
    return _c14(ctx, VARIANT, **cp)


# ----------------------------------------------------------------------------- UF-2017
U17 = DATA_DIR / "uf2017_npj"
U17_FILES = {1: ("case01_bare_100psig_lowg_fig3a.csv",
                 {"up": ["Tw_TC1_top_z0149_K", "Tw_TC2_side_z0149_K", "Tw_TC3_bottom_z0149_K"],
                  "dn": ["Tw_TC4_top_z0401_K", "Tw_TC5_side_z0401_K", "Tw_TC6_bottom_z0401_K"]}),
             2: ("case02_bare_80psig_lowg_fig5b_TC1.csv", {"up": ["Tw_TC1_top_z0149_K"]}),
             3: ("case03_bare_60psig_lowg_fig5d_TC1.csv", {"up": ["Tw_TC1_top_z0149_K"]})}
LOWG_END_S = 17.5          # low gravity ended at 17.5 s (Case 1 text); t_cd >= this: "at the end of the low-g period"


def uf2016_p2p1() -> float:
    """per UF 2016 test the time mean of P2/P1 over its record, then the mean over the ten tests."""
    r = []
    for c in range(1, 11):
        d = load_uf_case(c)
        p1, p2 = d.col("P1_kPa"), d.col("P2_kPa")
        m = np.isfinite(p1) & np.isfinite(p2)
        r.append(float(np.mean(p2[m] / p1[m])))
    return float(np.mean(r))


def uf_beta(P: float) -> float:
    """beta exactly as phase2.variant_for_case('spec', case) (contact_beta, N2 on ss304, 4 iterations)."""
    import CoolProp.CoolProp as CP

    from .closures import contact_beta

    Tc, Ts = 126.192, CP.PropsSI("T", "P", P, "Q", 0, "Nitrogen")
    Tm = Tc + 0.1 * (Tc - Ts)
    for _ in range(4):
        b = contact_beta(P, T_wall=Tm)
        Tm = Tc + b * (Tc - Ts)
    return b


def u17_matrix() -> pd.DataFrame:
    return _csv(U17 / "uf2017_test_matrix.csv").set_index("case")


def u17_station_series(case: int) -> dict[str, pd.DataFrame]:
    """station value = mean of the visible digitized TC columns (filled columns not used)."""
    f, st = U17_FILES[case]
    d = _csv(U17 / f)
    return {s: _df(d.t_s, d[cols].mean(axis=1, skipna=True)) for s, cols in st.items()}


def u17_initial_T(case: int) -> dict[str, float]:
    """station value at the first record time, with the digitizer's filled column where a TC has one (deviation
    2026-12-18); mean over the TCs with a value in that row."""
    f, st = U17_FILES[case]
    d = _csv(U17 / f)
    row = d.iloc[0]
    out = {}
    for s, cols in st.items():
        v = [row.get(f"Tw_{c.split('_')[1]}_filled_K", np.nan) if f"Tw_{c.split('_')[1]}_filled_K" in d else row[c]
             for c in cols]
        out[s] = float(np.nanmean(v))
    return out


def u17_record_end(case: int) -> float:
    return float(_csv(U17 / U17_FILES[case][0]).t_s.max())


def u17_bc(case: int) -> dict:
    m = u17_matrix().loc[case]
    P_in = float(m.Pin_kPa_abs_if_101_325 if "Pin_kPa_abs_if_101_325" in m else m["Pin_kPa_abs_if_101.325"]) * 1e3
    P2 = P_in * uf2016_p2p1()
    return dict(P_in=P_in, P2=P2, G=float(m.G_ave_kgm2s), T_in=float(m.T_in_K), beta=uf_beta(0.5 * (P_in + P2)))


def build_u17(case: int, cl, N=20, dt=0.05, end_time=None):
    bc = u17_bc(case)
    g = UF_GEOM
    tend = float(end_time or UF_HORIZON * u17_record_end(case))
    A = math.pi / 4 * g["D"] ** 2
    T0 = u17_initial_T(case)       # station value at the record start (filled values where hidden)
    if "dn" in T0:
        xu, xd = g["stations"]["up"], g["stations"]["dn"]
        wall_T0 = lambda x: T0["up"] + (T0["dn"] - T0["up"]) * (x - xu) / (xd - xu)  # noqa: E731  (as build_uf_case)
    else:
        wall_T0 = T0["up"]
    return build_pipe_chilldown(
        L=g["L"], D=g["D"], OD=g["OD"], wall_rho=g["rho_wall"], wall_material="stainless-steel-304", closure=cl,
        fluid="Nitrogen", wall_T0=wall_T0, p_in_schedule=[[0.0, bc["P_in"]], [tend, bc["P_in"]]],
        p_out_schedule=[[0.0, bc["P2"]], [tend, bc["P2"]]], mdot_schedule=[[0.0, bc["G"] * A], [tend, bc["G"] * A]],
        N=N, dt=dt, end_time=tend, inlet_quality=None, inlet_temperature=bc["T_in"], roughness=g["roughness"],
        stations=g["stations"], name=f"UF-2017 case {case}")


def u17_cases():
    out = []
    for c in (1, 2, 3):
        bc = u17_bc(c)
        ctx = ClosureCtx("UF-2017", "Nitrogen", "ss304", 0.5 * (bc["P_in"] + bc["P2"]), UF_GEOM["D"], 0.0, None)
        data = u17_station_series(c)
        ts = {"up": tsat(bc["P_in"]), "dn": tsat(bc["P2"])}
        out.append(DevCase("UF-2017", f"case{c}", 1, "Nitrogen", ctx,
                           lambda cl, N, dt, c=c: build_u17(c, cl, N, dt), {"dev": (20, 0.05)},
                           {s: UF_GEOM["stations"][s] for s in data}, data, {s: ts[s] for s in data}, timeout=1500.0,
                           notes=f"G {bc['G']:g} kg/m2s, T_in {bc['T_in']:g} K, P_in {bc['P_in'] / 1e3:.2f} kPa, "
                                 f"P2 {bc['P2'] / 1e3:.2f} kPa, beta {bc['beta']:.4f}, horizon 1.3 x record"))
        out[-1].closure_cp = {"beta": bc["beta"]}
    return out


# ----------------------------------------------------------------------------- NBS 9264 Fig. 9
F9 = DATA_DIR / "nbs9264_fig09"


def fig9_data() -> pd.DataFrame:
    return _csv(F9 / "nbs9264_fig09_lh2_7p6atm_nonuniform.csv")


def fig9_meta() -> pd.Series:
    return _csv(F9 / "nbs9264_fig09_metadata.csv").iloc[0]


def _station_rows(d, x):
    dd = d[np.isclose(d.station_m, x, atol=0.3)]
    if dd.empty and abs(x - 60.35) < 0.1:
        dd = d[np.isclose(d.station_m, 60.4, atol=0.3)]
    return dd.sort_values("time_s")


def build_fig9(cl, N=30, dt=0.5, end_time=None):
    m, d = fig9_meta(), fig9_data()
    tend = float(end_time or NBS_HORIZON * float(d.time_s.max()))
    P_in = float(m.P_drive_Pa)
    xs, T0 = [], []
    for st in ("s1", "s3", "s4"):            # stations recorded at t = 0 (deviation 2026-12-17)
        dd = _station_rows(d, NBS_STATIONS[st])
        assert abs(float(dd.time_s.iloc[0])) < 1e-6, st
        xs.append(NBS_STATIONS[st])
        T0.append(float(dd.T_wall_K.iloc[0]))
    A = math.pi / 4 * NBS_D**2
    return build_pipe_chilldown(
        L=NBS_L, D=NBS_D, OD=NBS_OD, wall_rho=NBS_RHO, wall_material="ofhc-copper", closure=cl,
        fluid="Hydrogen", wall_T0=lambda x: float(np.interp(x, xs, T0)),
        p_in_schedule=[[0.0, P_in], [tend, P_in]], p_out_schedule=[[0.0, NBS_POUT], [tend, NBS_POUT]],
        inlet_component={"type": "resistance", "k": NBS_K, "area": A}, N=N, dt=dt, end_time=tend,
        roughness=1.5e-6, inlet_quality=0.0, stations=dict(NBS_STATIONS), name="NBS 9264 fig 9")


def fig9_cases():
    m, d = fig9_meta(), fig9_data()
    ctx = ClosureCtx("NBS9", "Hydrogen", "copper", float(m.P_drive_Pa), NBS_D, 9.81, "horizontal")
    data = {st: _df(_station_rows(d, x).time_s, _station_rows(d, x).T_wall_K) for st, x in NBS_STATIONS.items()}
    Ts = tsat(m.P_drive_Pa, "Hydrogen")
    c = DevCase("NBS9", "fig09", 1, "Hydrogen", ctx, lambda cl, N, dt: build_fig9(cl, N, dt),
                {"dev": (30, 0.5)}, dict(NBS_STATIONS), data, {st: Ts for st in data},
                tcd_stations=("s1", "s3", "s4"), rms_min_T=LH2_RMS_MIN_T, timeout=5400.0,
                notes="build_nbs network, K 2, P_out 83.08 kPa, sat. LH2 7.6 atm, T0 linear s1/s3/s4, horizon 1.6 x record")
    c.whole_station = "s4"
    return [c]


# ----------------------------------------------------------------------------- NBS-LEN (CR-91256 Fig. 8)
LEN_DIR = DATA_DIR / "nbs_cr91256_length"
LEN_DISCHARGE_FROM_END = 0.6
LEN_T_IN = 75.7            # K, source: liquid at its atmospheric boiling temperature (deviation 2026-12-17)


def len_tests() -> pd.DataFrame:
    d = _csv(LEN_DIR / "nbs_cr91256_cooldown_times.csv")
    return d[d.in_protocol.astype(str).str.startswith("yes")].reset_index(drop=True)


def nbs_ln2_T0() -> float:
    """mean first recorded wall temperature over the stations of the NBS 9264 LN2 runs (data/nbs9264)."""
    meta = nbs_meta()
    vals = []
    for fig in meta[meta.fluid == "LN2"].figure:
        d = nbs_data(int(fig))
        for x in NBS_STATIONS.values():
            dd = _station_rows(d, x)
            if not dd.empty:
                vals.append(float(dd.T_wall_K.iloc[0]))
    return float(np.mean(vals))


def build_len(row, cl, N=30, dt=2.0, end_time=None):
    L = float(row.line_length_m)
    P_in = float(row.P_drive_abs_Pa_assuming_0p82atm)
    tend = float(end_time or NBS_HORIZON * float(row.tcd_s))
    A = math.pi / 4 * NBS_D**2
    return build_pipe_chilldown(
        L=L, D=NBS_D, OD=NBS_OD, wall_rho=NBS_RHO, wall_material="ofhc-copper", closure=cl, fluid="Nitrogen",
        wall_T0=nbs_ln2_T0(), p_in_schedule=[[0.0, P_in], [tend, P_in]],
        p_out_schedule=[[0.0, NBS_POUT], [tend, NBS_POUT]],
        inlet_component={"type": "resistance", "k": NBS_K, "area": A}, N=N, dt=dt, end_time=tend,
        roughness=1.5e-6, inlet_quality=None, inlet_temperature=LEN_T_IN,
        stations={"dis": L - LEN_DISCHARGE_FROM_END}, name=f"NBS-LEN {row.test}")


def len_cases():
    out = []
    for r in len_tests().itertuples():
        ctx = ClosureCtx("NBS-LEN", "Nitrogen", "copper", float(r.P_drive_abs_Pa_assuming_0p82atm), NBS_D, 9.81,
                         "horizontal")
        c = DevCase("NBS-LEN", r.test, 1, "Nitrogen", ctx, lambda cl, N, dt, r=r: build_len(r, cl, N, dt),
                    {"dev": (30, 2.0)}, {"dis": float(r.line_length_m) - LEN_DISCHARGE_FROM_END}, {}, {},
                    score_local=False, timeout=5400.0,
                    notes=f"L {r.line_length_m:g} m, P {r.P_drive_abs_atm_assuming_0p82atm:g} atm, T_in {LEN_T_IN} K, "
                          f"run 1.6 x t_cd")
        c.tcd_data = float(r.tcd_s)
        out.append(c)
    return out


SETS = {"UF-2017": u17_cases, "NBS-LEN": len_cases, "NBS9": fig9_cases}


def all_cases():
    return [c for f in SETS.values() for c in f()]


# ----------------------------------------------------------------------------- chilldown-time helpers
def tcd_cross(t, T, level):
    """first time T < level (scalar or array on t), linear interpolation; None if never."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    dd = T - np.broadcast_to(np.asarray(level, float), T.shape)
    i = np.where(dd < 0)[0]
    if not len(i):
        return None
    i = i[0]
    if i == 0:
        return float(t[0])
    return float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def local_tsat(arrs, z, fluid):
    """T_sat at the model's local pressure at z (fluid pressure interpolated between the nodes), per time step."""
    import CoolProp.CoolProp as CP

    wx = arrs["wall_x"]
    j = int(np.clip(np.searchsorted(wx, z) - 1, 0, len(wx) - 2))
    f = (z - wx[j]) / (wx[j + 1] - wx[j])
    P = (1 - f) * arrs["fluid_P"][j] + f * arrs["fluid_P"][j + 1]
    return np.array([CP.PropsSI("T", "P", float(p), "Q", 0, fluid) for p in P])


# ----------------------------------------------------------------------------- runs
def run_id(c, res):
    return f"{c.dataset}__{c.case_id}__{res}"


def resolution(c, res):
    if res == "dev":
        return c.res["dev"]
    N0, dt0 = c.res["dev"]
    return {"halfN": (N0 // 2, dt0), "twoN": (2 * N0, dt0)}[res]


def job_for(c, res):
    N, dt = resolution(c, res)
    cl = closure(c.ctx, **getattr(c, "closure_cp", {}))
    spec = {"dataset": c.dataset, "case": c.case_id, "variant": VARIANT, "res": res, "N": N, "dt": dt,
            "notes": c.notes}
    return make_job(run_id(c, res), c.builder(cl, N, dt), spec, timeout=c.timeout)


GRID_CASES = ("UF-2017__case1", "NBS-LEN__LN2_150ft_sub_01", "NBS9__fig09")   # first test of each set


def cmd_run(workers, grid=False):
    cases = all_cases()
    if grid:
        J = [job_for(c, r) for c in cases if c.key in GRID_CASES for r in ("halfN", "twoN")]
    else:
        J = [job_for(c, "dev") for c in cases]
    J.sort(key=lambda j: {"NBS9": 0, "NBS-LEN": 1}.get(j["spec"]["dataset"], 2))
    run_jobs(J, TAG, max_workers=workers)


# ----------------------------------------------------------------------------- scoring
def score_case(c, a):
    """station rows with score.py primitives (score.score_series logic) and the protocol's t_cd definitions."""
    rows = []
    tm = np.asarray(a["t"], float)
    for st, z in c.stations.items():
        Tm = model_at(a, z)
        r = dict(set=c.dataset, test=c.case_id, station=st, z=z, t_end_model=float(tm[-1]))
        if c.dataset == "NBS-LEN":
            Ts = local_tsat(a, z, c.fluid)
            r.update(local=False, tcd_scored=True, rms_K=np.nan, bias_K=np.nan, tcd_d=c.tcd_data,
                     tcd_m=tcd_cross(tm, Tm, Ts + 10.0), tsat_ref="model local P + 10 K",
                     tsat_K_at_tcd=np.nan, t_end_data=c.tcd_data)
            if r["tcd_m"] is not None:
                r["tsat_K_at_tcd"] = float(np.interp(r["tcd_m"], tm, Ts))
        else:
            dd = c.data[st]
            td, Td = dd.t_s.to_numpy(float), dd.T_K.to_numpy(float)
            Tsat = c.tsat[st]
            msk = (td >= tm[0] - 1e-9) & (td <= tm[-1] + 1e-9) & np.isfinite(Td)
            if c.rms_min_T is not None:
                msk &= Td >= c.rms_min_T
            Tmi = np.interp(td[msk], tm, Tm)
            ok = msk.sum() > 5
            r.update(local=True, tcd_scored=st in c.tcd_stations,
                     rms_K=float(np.sqrt(np.mean((Tmi - Td[msk]) ** 2))) if ok else np.nan,
                     bias_K=float(np.mean(Tmi - Td[msk])) if ok else np.nan,
                     tcd_d=SC.tcd(td, Td, Tsat), tcd_m=SC.tcd(tm, Tm, Tsat), tsat_ref=f"{float(Tsat):.3f} K + 10 K",
                     tsat_K_at_tcd=float(Tsat), t_end_data=float(td[-1]))
        a_d, a_m = r["tcd_d"], r["tcd_m"]
        r["outcome"] = ("hit" if a_d is not None and a_m is not None else "miss" if a_d is not None else
                        "false" if (a_m is not None and a_m <= r["t_end_data"]) else "none")
        r["tcd_err_s"] = (a_m - a_d) if (a_d is not None and a_m is not None) else np.nan
        r["tcd_err_rel"] = r["tcd_err_s"] / a_d if (a_d and a_m is not None) else np.nan
        if c.dataset == "UF-2017":
            r["note"] = "data t_cd at/after end of low-g (17.5 s)" if (a_d is not None and a_d >= LOWG_END_S) else ""
        else:
            r["note"] = "" if r["tcd_scored"] else "t_cd not scored (deviation 2026-12-17)"
        rows.append(r)
    return rows


def whole_section(c, rows):
    """(t_d, t_m, err): UF-2017 latest t_cd station when all its t_cd stations complete in the data (score.py
    rule); NBS-LEN the discharge station; NBS9 station 4 (deviation 2026-12-17). err capped at 1.0, 1.0 if the
    model does not complete."""
    g = [r for r in rows if r["tcd_scored"]]
    if getattr(c, "whole_station", None):
        g = [r for r in rows if r["station"] == c.whole_station]
    if not g or any(r["tcd_d"] is None for r in g):
        return None
    td = max(r["tcd_d"] for r in g)
    tm = max(r["tcd_m"] for r in g) if all(r["tcd_m"] is not None for r in g) else None
    e = min(abs(tm / td - 1), SC.ERR_CAP) if tm is not None else SC.ERR_CAP
    return td, tm, e


def grid_rows(cases):
    out = []
    for c in cases:
        if c.key not in GRID_CASES:
            continue
        try:
            _, a0 = load_run(TAG, run_id(c, "dev"))
        except (FileNotFoundError, KeyError):
            continue
        for res in ("halfN", "twoN"):
            try:
                meta, a = load_run(TAG, run_id(c, res))
            except (FileNotFoundError, KeyError):
                continue
            if a is None or a0 is None:
                out.append(dict(test=c.key, res=res, N=resolution(c, res)[0], status=meta.get("status")))
                continue
            r0, r1 = score_case(c, a0), score_case(c, a)
            for s0, s1 in zip(r0, r1):
                st, z = s0["station"], s0["z"]
                if c.dataset == "NBS-LEN":
                    tt = a0["t"]
                else:
                    tt = c.data[st].t_s.to_numpy(float)
                tt = tt[(tt <= min(a0["t"][-1], a["t"][-1])) & (tt >= 0)]
                d = np.interp(tt, a["t"], model_at(a, z)) - np.interp(tt, a0["t"], model_at(a0, z))
                dt_rel = ((s1["tcd_m"] - s0["tcd_m"]) / s0["tcd_m"]
                          if (s0["tcd_m"] and s1["tcd_m"] is not None) else np.nan)
                out.append(dict(test=c.key, res=res, N=resolution(c, res)[0], dt=resolution(c, res)[1],
                                status=meta.get("status"), station=st, rms_diff_K=float(np.sqrt(np.mean(d**2))),
                                tcd_m_std=s0["tcd_m"], tcd_m_grid=s1["tcd_m"], tcd_change_rel=dt_rel))
    return pd.DataFrame(out)


def _f(x, fmt="{:.3g}"):
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "--"
    return fmt.format(x)


def cmd_report():
    OUT.mkdir(parents=True, exist_ok=True)
    cases = all_cases()
    runs, st, whole, arrs = [], [], [], {}
    for c in cases:
        rid = run_id(c, "dev")
        N, dt = resolution(c, "dev")
        try:
            meta, a = load_run(TAG, rid)
        except (FileNotFoundError, KeyError):
            meta, a = {"status": "not run"}, None
        runs.append(dict(test=c.case_id, set=c.dataset, run=rid, N=N, dt=dt, settings=c.notes, status=meta.get("status"),
                         t_end_model=meta.get("t_end"), solve_s=meta.get("solve_s"), wall_s=meta.get("wall_s"),
                         converged=meta.get("converged"), n_stalled=meta.get("n_stalled"), outer_cap_steps=meta.get("outer_cap_steps"),
                         error=(meta.get("error") or "")[:200]))
        if meta.get("status") == "ok" and a is not None:
            rows = score_case(c, a)
            st += rows
            arrs[c.key] = a
            w = whole_section(c, rows)
            whole.append(dict(set=c.dataset, test=c.case_id, tcd_d=w[0] if w else None, tcd_m=w[1] if w else None,
                              err=w[2] if w else None))
        else:
            whole.append(dict(set=c.dataset, test=c.case_id, tcd_d=getattr(c, "tcd_data", None), tcd_m=None,
                              err=SC.ERR_CAP, note="run not ok"))
    runs = pd.DataFrame(runs)
    st = pd.DataFrame(st)
    whole = pd.DataFrame(whole)
    runs.to_csv(OUT / "runs.csv", index=False)
    st.to_csv(OUT / "stations.csv", index=False, float_format="%.5g")
    whole.to_csv(OUT / "whole_section.csv", index=False, float_format="%.5g")
    gr = grid_rows(cases)
    gr.to_csv(OUT / "grid_check.csv", index=False, float_format="%.5g")
    _expectations(runs, st, whole, gr)
    _plots(cases, arrs)


def _expectations(runs, st, whole, gr):
    L = ["# Blind set 2: expectations (frozen c16f, single production run)", "",
         "Written mechanically by `ofchill/blind2.py report` from `results_v050/blind2/`. Protocol: "
         "`notes/preregistration_blind2.md` §3 with its Deviations. E1: no station that completes in the data fails "
         "to complete in the model. E2: whole-section t_cd mean absolute relative error <= 15 % (capped at 1.0; a "
         "model that does not complete counts 1.0). E3 (UF-2017): mean station RMS <= 20 K. E4: no numeric criterion; "
         "for NBS-LEN and NBS Fig. 9, E2 is the pass criterion and local RMS is reported without pass or fail.", "",
         f"UF 2016 P2/P1 (per-test time mean, mean over ten tests): **{uf2016_p2p1():.4f}**. "
         f"NBS-LEN uniform initial wall T (mean first recorded wall T, NBS 9264 LN2 runs): **{nbs_ln2_T0():.2f} K**.",
         "", "| set | tests | runs ok | E1 misses | E1 | E2 MARE | E2 | E3 mean RMS [K] | E3 | E4 |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for ds in SETS:
        r = runs[runs.set == ds]
        s = st[st.set == ds] if len(st) else st
        w = whole[whole.set == ds]
        nmiss = int(((s.outcome == "miss") & s.tcd_scored).sum()) if len(s) else 0
        nmiss += int((r.status != "ok").sum())   # a failed run cannot complete
        we = w.err.dropna()
        mare = float(we.mean()) if len(we) else np.nan
        loc = s[s.local] if len(s) else s
        rms = float(loc.rms_K.mean()) if len(loc) else np.nan
        e1 = "PASS" if nmiss == 0 else "FAIL"
        e2 = "PASS" if (math.isfinite(mare) and mare <= 0.15) else "FAIL"
        if ds == "UF-2017":
            e3, e3v, e4 = ("PASS" if rms <= 20 else "FAIL"), _f(rms, "{:.2f}"), "n/a"
        elif ds == "NBS9":
            e3, e3v, e4 = "n/a", _f(rms, "{:.2f}") + " (reported)", "no numeric criterion (E2 applies)"
        else:
            e3, e3v, e4 = "n/a", "--", "no numeric criterion (E2 applies)"
        L.append(f"| {ds} | {len(r)} | {int((r.status == 'ok').sum())} | {nmiss} | {e1} | {_f(mare, '{:.3f}')} | {e2} | "
                 f"{e3v} | {e3} | {e4} |")
    L += ["", "VDS-LOWRE: excluded (deviation 2026-12-17, criterion (e)); the 0.124 cm³/s LH2 check was not run.", "",
          "## Whole-section chilldown time per test", "", "| set | test | t_cd data [s] | t_cd model [s] | |rel. error| |",
          "|---|---|---|---|---|"]
    for w in whole.itertuples():
        L.append(f"| {w.set} | {w.test} | {_f(w.tcd_d, '{:.2f}')} | {_f(w.tcd_m, '{:.2f}')} | {_f(w.err, '{:.3f}')} |")
    L += ["", "## Stations", "", "| set | test | station | RMS [K] | bias [K] | t_cd data | t_cd model | rel. error | "
          "outcome | note |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in st.itertuples():
        L.append(f"| {r.set} | {r.test} | {r.station} | {_f(r.rms_K, '{:.2f}')} | {_f(r.bias_K, '{:.2f}')} | "
                 f"{_f(r.tcd_d, '{:.2f}')} | {_f(r.tcd_m, '{:.2f}')} | {_f(r.tcd_err_rel, '{:+.3f}')} | {r.outcome} | "
                 f"{r.note} |")
    L += ["", "NBS-LEN: the data t_cd is the source's definition (inlet-flow stabilization, about the discharge station "
          "reaching T_sat); the model t_cd is T_sat(local model pressure) + 10 K at the discharge station. On the 200 ft "
          "line the source definition lies 0-7 s from the station knee (data cross-check): a known bias of the "
          "comparison (deviation 2026-12-17).", "",
          "## Grid check (N/2, 2N at the same dt; first test of each set)", "",
          "| test | res | N | dt | status | station | RMS diff vs standard [K] | t_cd std [s] | t_cd grid [s] | t_cd change |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in gr.itertuples():
        L.append(f"| {r.test} | {r.res} | {r.N} | {_f(getattr(r, 'dt', None))} | {r.status} | {getattr(r, 'station', '--')} | "
                 f"{_f(getattr(r, 'rms_diff_K', None), '{:.2f}')} | {_f(getattr(r, 'tcd_m_std', None), '{:.2f}')} | "
                 f"{_f(getattr(r, 'tcd_m_grid', None), '{:.2f}')} | {_f(getattr(r, 'tcd_change_rel', None), '{:+.3f}')} |")
    L += ["", "## Runs", "", runs.drop(columns=["settings"]).to_markdown(index=False, floatfmt=".4g")]
    (OUT / "expectations.md").write_text("\n".join(L) + "\n")


def _plots(cases, arrs):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cols = ["tab:blue", "tab:red", "tab:green", "tab:purple"]
    uf = [c for c in cases if c.dataset != "NBS-LEN" and c.key in arrs]
    fig, axs = plt.subplots(1, len(uf), figsize=(4.8 * len(uf), 3.8), squeeze=False)
    for ax, c in zip(axs[0], uf):
        a = arrs[c.key]
        for k, (st, z) in enumerate(c.stations.items()):
            dd = c.data[st]
            ax.plot(dd.t_s, dd.T_K, "-", color=cols[k], lw=1.2, label=f"{st} data")
            ax.plot(a["t"], model_at(a, z), "--", color=cols[k], lw=1.2, label=f"{st} model")
        Ts = next(iter(c.tsat.values()))
        ax.axhline(float(Ts), color="0.4", ls=":", lw=0.8)
        ax.set_title(f"{c.dataset} {c.case_id}", fontsize=9)
        ax.set_xlabel("t [s]")
        ax.set_ylabel("wall T [K]")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=6)
    fig.suptitle("Blind set 2, frozen c16f: data (solid) vs model (dashed)", fontsize=10)
    fig.tight_layout()
    fig.savefig(OUT / "wall_histories.png", dpi=110)
    plt.close(fig)
    ln = [c for c in cases if c.dataset == "NBS-LEN" and c.key in arrs]
    if ln:
        fig, axs = plt.subplots(1, 2, figsize=(10, 4))
        for c in ln:
            a = arrs[c.key]
            z = c.stations["dis"]
            Ts = local_tsat(a, z, c.fluid)
            tm = tcd_cross(a["t"], model_at(a, z), Ts + 10.0)
            L = round(z + LEN_DISCHARGE_FROM_END, 1)
            mk = {45.7: "^", 25.0: "s", 7.6: "v"}.get(L, "o")
            axs[0].plot(c.tcd_data, tm if tm is not None else np.nan, mk, color="k", mfc="none")
            axs[1].plot(a["t"], model_at(a, z), lw=0.8)
            axs[1].plot([c.tcd_data], [float(np.interp(c.tcd_data, a["t"], Ts)) + 10.0], "k|", ms=10)
        m = max(c.tcd_data for c in ln) * 1.7
        axs[0].plot([0, m], [0, m], "k:", lw=0.8)
        axs[0].plot([0, m], [0, 1.15 * m], ":", color="0.6", lw=0.6)
        axs[0].plot([0, m], [0, 0.85 * m], ":", color="0.6", lw=0.6)
        axs[0].set_xlabel("t_cd data [s]")
        axs[0].set_ylabel("t_cd model [s]")
        axs[0].set_title("NBS-LEN (△ 150 ft, □ 82 ft, ▽ 25 ft)", fontsize=9)
        axs[1].set_xlabel("t [s]")
        axs[1].set_ylabel("model wall T at discharge station [K]")
        axs[1].set_title("model discharge-station histories (| = data t_cd)", fontsize=9)
        for ax in axs:
            ax.grid(alpha=0.3)
        fig.tight_layout()
        fig.savefig(OUT / "nbs_len_tcd.png", dpi=110)
        plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "run", "grid", "report"])
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args(argv)
    if a.cmd == "list":
        for c in all_cases():
            print(c.key, resolution(c, "dev"), list(c.stations), c.notes)
    elif a.cmd == "run":
        cmd_run(a.workers)
    elif a.cmd == "grid":
        cmd_run(a.workers, grid=True)
    else:
        cmd_report()


if __name__ == "__main__":
    main()
