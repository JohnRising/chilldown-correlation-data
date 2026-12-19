"""Assemble the chilldown experiment database (measured wall temperatures and boundary conditions of the data sets
in data/, the scoring of the paper, the c16f baseline histories and the reference implementation of the correlation).

    cd chilldown-lowg && .venv052/bin/python analysis/build_database.py

Writes ``chilldown-db-package/`` (deleted and rebuilt on each run). Authored files (README, licenses, citation
metadata, data dictionary, scorer, reference implementation) are copied verbatim from ``database-meta/``; everything
else is generated here from data/, the stored runs in results_v052/ (OpenFLUME 0.5.2) and the ofchill case registry, so the package
uses exactly the series, saturation references and boundary-condition rules of the paper. No figure renders, QC
overlays or lit/ files are copied. Deterministic: same inputs, same bytes (gzip without timestamps).
"""
from __future__ import annotations

import gzip
import hashlib
import importlib.util
import io
import json
import math
import os
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True     # the package modules are imported from the package; keep it free of caches
os.environ.setdefault("OFCHILL_RESULTS", "results_v052")
os.environ.setdefault("OFCHILL_CLOSURE_STATE", "lagged")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "analysis"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import paper_c16 as P  # noqa: E402
from ofchill import devscore as S  # noqa: E402
from ofchill.constants import UF_G_DELAY_S  # noqa: E402
from ofchill import devset as DS  # noqa: E402

META = ROOT / "database-meta"
PKG = ROOT / "chilldown-db-package"
DATA = ROOT / "data"
TS = PKG / "timeseries"
NAT = TS / "native"

VARIANTS = [("c16f", P.C16, "this correlation (c16f)"), ("miropolskii", "miropolskii", "Miropolskii (GFSSP)"),
            ("db_vapor", "db_vapor", "vapor Dittus-Boelter, full G"), ("darrHartwig", "darrHartwig", "Darr-Hartwig"),
            ("jin2019", "jin2019", "Jin (2019)")]

# paper data set -> (scoring set id, role, label in the paper)
SETS = {"UF": ("uf2016_lowg", "fitting", "UF low g"), "F2": ("hartwig2022_F2", "fitting", "F2, 0.05 g"),
        "Darr": ("darr2016_1g_upflow", "fitting", "UF 1 g upflow"), "KAIST": ("kaist_7m", "fitting", "KAIST"),
        "GRC-H2sm": ("grc_lh2_upflow", "prediction", "GRC LH2"),
        "GRC-CH4O2": ("grc_ch4o2_T10", "prediction", "GRC LCH4 test 10"),
        "NBS-LH2": ("nbs9264_LH2_sat", "prediction", "NBS LH2 sat."),
        "NBS-LH2sub": ("nbs9264_LH2_sub", "prediction", "NBS LH2 subc."),
        "NBS-LN2": ("nbs9264_LN2_sat", "prediction", "NBS LN2")}

CASE_COLS = [
    "test_id", "source_set", "citation_keys", "source_figures_tables", "fluid", "gravity_g0", "gravity_note",
    "lowg_window_end_s", "lowg_window_basis",
    "orientation", "flow_direction", "line_length_m", "ID_m", "OD_m", "wall_thickness_m", "wall_material",
    "coating_layers", "insulation_environment", "flow_mode", "pulse_period_s", "duty_cycle",
    "supply_pressure_kPa", "P_in_kPa", "P_in_basis", "P_out_kPa", "P_out_basis",
    "T_in_K", "inlet_subcooling_K", "inlet_state", "G_kg_m2s", "G_basis", "mdot_kg_s", "mdot_basis", "Re", "Re_basis",
    "Tw0_published_K", "Tw0_first_sample_min_K", "Tw0_first_sample_max_K", "t_record_s", "t_cd_published_s",
    "t_cd_published_definition", "stations", "n_wall_series", "histories", "time_origin", "digitization_method",
    "wall_T_uncertainty", "role_in_paper", "scoring_set", "paper_bc", "paper_model_end_s", "derived_fields", "notes"]

ST_COLS = ["test_id", "station_id", "quantity", "column", "z_m", "z_reference", "position", "surface",
           "sensor_type", "sensor_uncertainty", "scored_in_paper", "z_model_m", "t_cd_published_s",
           "t_cd_published_definition", "t_cd_Tsat10_data_s"]


def read(path):
    return pd.read_csv(path, comment="#")


def fnum(x, nd=None):
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return ""
    if nd is not None:
        return float(f"{x:.{nd}g}")
    return x


def write_csv(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, lineterminator="\n")


TESTS: list[dict] = []        # cases.csv rows
STATIONS: list[dict] = []     # stations.csv rows
SERIES: dict[str, pd.DataFrame] = {}


def readc(path):
    """CSV with '#' header lines (only whole lines starting with '#' are comments)."""
    return pd.read_csv(io.StringIO("".join(ln for ln in Path(path).open() if not ln.startswith("#"))))


def _defaults(row: dict):
    row.setdefault("flow_mode", "continuous")
    row.setdefault("coating_layers", 0)


def add_scalar_test(row: dict):
    """a test with a published chilldown time only (no time series file)"""
    _defaults(row)
    row.setdefault("n_wall_series", 0)
    TESTS.append(row)


def merge_t(*dfs):
    out = None
    for d in dfs:
        out = d if out is None else out.merge(d, on="t_s", how="outer")
    return out


def add_test(row: dict, ts: pd.DataFrame, stations: list[dict]):
    _defaults(row)
    ts = ts.sort_values("t_s", kind="stable").reset_index(drop=True)
    tid = row["test_id"]
    wall = [c for c in ts.columns if c.startswith("Tw_")]
    first = []
    for c in wall:
        v = ts[c].dropna()
        if len(v):
            first.append(float(v.iloc[0]))
    row.setdefault("Tw0_first_sample_min_K", round(min(first), 3) if first else "")
    row.setdefault("Tw0_first_sample_max_K", round(max(first), 3) if first else "")
    row.setdefault("t_record_s", float(ts.t_s.max()))
    row.setdefault("n_wall_series", len(wall))
    row.setdefault("histories", ";".join(c for c in ts.columns if c != "t_s"))
    row.setdefault("stations", ";".join(dict.fromkeys(s["station_id"] for s in stations if s["quantity"] == "wall_T")))
    TESTS.append(row)
    SERIES[tid] = ts
    for s in stations:
        s = dict(test_id=tid, **s)
        assert s["column"] in ts.columns, (tid, s["column"])
        STATIONS.append(s)
    write_csv(ts, TS / f"{tid}.csv")


def wall(station, column, z, position, surface, sensor, unc, zref, quantity="wall_T", **kw):
    return dict(station_id=station, quantity=quantity, column=column, z_m=z, z_reference=zref, position=position,
                surface=surface, sensor_type=sensor, sensor_uncertainty=unc, **kw)


# ============================================================================= NBS Report 9264
def build_nbs():
    meta = read(DATA / "nbs9264" / "nbs9264_runs_metadata.csv")
    role = {2: "prediction", 3: "prediction", 4: "prediction", 5: "prediction", 6: "prediction", 7: "prediction",
            10: "prediction", 11: "prediction", 12: "prediction"}
    sset = {2: "nbs9264_LH2_sat", 10: "nbs9264_LN2_sat", 11: "nbs9264_LN2_sat", 12: "nbs9264_LN2_sat"}
    for r in meta.itertuples():
        f = next((DATA / "nbs9264").glob(f"nbs9264_fig{r.figure:02d}_*.csv"))
        hdr = [ln[2:].strip() for ln in f.read_text().splitlines() if ln.startswith("#")]
        flags = next((h.split("Figure flags:")[1].strip() for h in hdr if "Figure flags:" in h), "")
        d = read(f)
        zs = [float(x) for x in r.stations_m.split(";")]
        ts = None
        sts = []
        for i, z in enumerate(zs, 1):
            dd = d[np.isclose(d.station_m, z)][["time_s", "T_wall_K"]].rename(
                columns={"time_s": "t_s", "T_wall_K": f"Tw_s{i}_K"})
            if dd.empty:
                continue
            assert not dd.t_s.duplicated().any()
            ts = dd if ts is None else ts.merge(dd, on="t_s", how="outer")
            sts.append(wall(f"s{i}", f"Tw_s{i}_K", z, "unspecified", "outer wall", "copper-constantan thermocouple",
                            "low-temperature readings unreliable (report sec. 3.1)", "distance from the supply dewar"))
        tid = f"nbs9264_fig{r.figure:02d}"
        sub = r.liquid_state == "subcooled"
        fluid = "Hydrogen" if r.fluid == "LH2" else "Nitrogen"
        rl = role.get(r.figure, "not used")
        ss = sset.get(r.figure, "nbs9264_LH2_sub" if (rl != "not used" and fluid == "Hydrogen") else "")
        add_test(dict(
            test_id=tid, source_set="nbs9264", citation_keys="brennan1966nbs",
            source_figures_tables=f"Fig. {r.figure}", fluid=fluid, gravity_g0=1, orientation="horizontal",
            flow_direction="horizontal", line_length_m=61.0, ID_m=0.0159, OD_m=0.0190, wall_thickness_m=0.00155,
            wall_material="copper", insulation_environment="vacuum-jacketed",
            supply_pressure_kPa=round(r.P_drive_Pa / 1e3, 3),
            P_in_basis="not measured at the line inlet; supply dewar pressurized to the drive pressure "
                       f"{r.P_drive_atm} atm",
            P_out_kPa=83.08, P_out_basis="discharge to atmosphere, about 0.82 atm at Boulder (report); 83.08 kPa is "
                                         "the value used in the paper's runs",
            T_in_K=r.T_inlet_K,
            inlet_state=("subcooled: liquid saturated at about 0.82 atm, then pressurized" if sub else
                         "saturated: liquid equilibrated at the drive pressure"),
            G_basis="not measured (flow and pressure oscillograph traces of the report are not digitized)",
            mdot_basis="not digitized", Re_basis="not published",
            t_cd_published_definition="", time_origin="figure time axis",
            digitization_method="hand-clicked markers on the report figures, linearly resampled at 0.22 s per station",
            wall_T_uncertainty="marker localization +-0.5-1 K and +-0.5 s; +-2-5 K at steep knees; "
                               "low-temperature thermocouple readings unreliable (report sec. 3.1)",
            role_in_paper=rl, scoring_set=ss,
            paper_bc=("" if rl == "not used" else
                      "drive pressure through an inlet loss coefficient K = 2, outlet 83.08 kPa, Tsat at the drive "
                      "pressure; " + ("t_cd only (station RMS not scored)" if fluid == "Nitrogen" else
                                      "readings below 30 K not scored")),
            derived_fields="supply_pressure_kPa (atm x 101.325)"
                           + ("" if sub else "; T_in_K (Tsat at the drive pressure, CoolProp)"),
            notes=("Figure flags: " + flags) if flags else ""), ts, sts)


# ============================================================================= low-g window (notes/lowg_window.md)
_WIN: dict = {}


def lowg_window(dataset, case):
    """(t_w, basis tag) of a parabolic-flight test from ofchill.lowg_window (measured data and source statements)."""
    if not _WIN:
        from ofchill.lowg_window import window_table
        for r in window_table().itertuples():
            b = r.basis
            tag = ("trace" if b.startswith("source: Darr") else "stated" if b.startswith("source: Chung") else
                   "detector" if b.startswith("detector") else "lower bound" if "lower bound" in b else
                   "earliest-UF" if "earliest window end" in b else None)
            assert tag, b
            _WIN[(r.dataset, r.case)] = (float(r.t_w), tag)
    return _WIN[(dataset, case)]


LOWG_NOT_DETERMINED = ("not determined: the source gives no window end; the chilldown is inside the parabola by the "
                       "source; not windowed")


# ============================================================================= UF 2016 low g
UF_ST = {"up": (0.149, ["TC1", "TC2", "TC3"]), "dn": (0.401, ["TC4", "TC5", "TC6"])}


def build_uf():
    from ofchill.data import load_uf_case
    meta = json.loads((DATA / "uf2016" / "meta.json").read_text())["cases"]
    for n in range(1, 11):
        df = load_uf_case(n).df
        ren = {f"TC{i}_K": f"Tw_{'up' if i <= 3 else 'dn'}_TC{i}_K" for i in range(1, 7)}
        ren.update(Ti_up_K="Twi_up_K", Ti_dn_K="Twi_dn_K", G_kgm2s="G_kg_m2s", qi_up_kWm2="qi_up_kW_m2",
                   qi_dn_kWm2="qi_dn_kW_m2")
        ts = df.drop(columns=["h_up_Wm2K", "h_dn_Wm2K"]).rename(columns=ren)
        sts = []
        for st, (z, tcs) in UF_ST.items():
            for tc in tcs:
                sts.append(wall(st, f"Tw_{st}_{tc}_K", z, "unspecified (one of 3 TCs at the station)", "outer wall",
                                "thermocouple", "", "distance from the test-section inlet"))
            sts.append(wall(st, f"Twi_{st}_K", z, "", "inner wall (value from the source file)", "", "",
                            "distance from the test-section inlet", quantity="wall_T_inner"))
            sts.append(wall(st, f"Tsat_{st}_K", z, "", "", "", "", "distance from the test-section inlet",
                            quantity="Tsat"))
        for c in ("P1_kPa", "P2_kPa"):
            sts.append(wall("", c, "", "", "", "pressure transducer", "", "", quantity="pressure"))
        sts.append(wall("", "G_kg_m2s", "", "", "", f"flow meter (lags the test section; the paper shifts it by {UF_G_DELAY_S:g} s)", "", "",
                        quantity="mass_flux"))
        m = meta[str(n)]
        tw, twb = lowg_window("UF", f"c{n}")
        add_test(dict(
            test_id=f"uf2016_case{n:02d}", source_set="uf2016", citation_keys="darr2016npj",
            source_figures_tables=f"supplementary data file (MOESM26), case {n}", fluid="Nitrogen",
            gravity_note="parabolic flight; Darr et al. (2016): first 5-10 s within +-0.1 g, the remainder of the "
                         "20-23 s reduced-gravity window within +-0.02 g (no acceleration column in the data file)",
            lowg_window_end_s=tw, lowg_window_basis=twb, orientation="",
            flow_direction="", line_length_m=0.572, ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051,
            wall_material="304 stainless steel", insulation_environment="",
            P_in_kPa=round(m["P1_mean"], 2), P_in_basis="record mean of the P1 history (used as inlet pressure)",
            P_out_basis="P2 history (used as outlet pressure)", inlet_state="",
            G_kg_m2s=round(m["G_mean"], 2), G_basis="record mean of the metered mass-flux history",
            mdot_basis="history (G_kg_m2s x flow area)", Re_basis="", time_origin="time of the source file",
            digitization_method="numeric values from the source's supplementary data file (not digitized)",
            wall_T_uncertainty="", role_in_paper="fitting", scoring_set="uf2016_lowg",
            paper_bc=f"mass flux history shifted by the {UF_G_DELAY_S:g} s meter delay; inlet saturated liquid at P1(t), outlet "
                     "P2(t); station mean of the 3 TCs scored; Tsat = measured local Tsat history"
                     + ("; record truncated at 18.7 s (outlet pressure below the triple point)" if n == 4 else ""),
            derived_fields="P_in_kPa; G_kg_m2s (record means); wall_thickness_m ((OD - ID)/2)",
            notes="the heat transfer coefficient columns of the source file are not included (recomputable from "
                  "qi, Twi and Tsat)"), ts, sts)


# ============================================================================= Hartwig 2022 F2
def build_f2():
    d = read(DATA / "hartwig2022_F2" / "F2_bare_continuous_0p05g.csv")
    ts = d.rename(columns={"Twall_exit_avg_K": "Tw_exit_K", "Twall_exit_avg_fig1a_K": "Tw_exit_fig1a_K",
                           "G_kgm2s": "G_kg_m2s"})
    zr = "distance from flange A (source Fig. 5d)"
    sts = [wall("exit", "Tw_exit_K", 0.610, "average of bottom, side and top TCs 5, 10, 15", "outer wall",
                "T-type thermocouples (soldered)", "+-2-3 K (error bars of the source)", zr),
           wall("exit", "Tw_exit_fig1a_K", 0.610, "same quantity, digitized independently from Fig. 1a",
                "outer wall", "T-type thermocouples", "", zr),
           wall("exit", "P_exit_kPa", "", "", "", "test-section exit pressure", "", "", quantity="pressure"),
           wall("", "G_kg_m2s", "", "", "", "gas flow meters downstream of the vaporizers (lagged, smoothed)",
                "2.8 % (source)", "", quantity="mass_flux")]
    # Fig. 1c, all thermocouples (README_fig1c.md): 12 TCs individually, TC5/10/15 only as their station mean
    c = readc(DATA / "hartwig2022_F2" / "F2_fig1c_15TC.csv")
    zst = {1: 0.1016, 2: 0.1524, 3: 0.2032, 4: 0.4064, 5: 0.6096}
    pos = {0: "bottom", 1: "side", 2: "top"}
    keep, ren = ["t_s"], {}
    for n in range(1, 16):
        stn, p = (n - 1) % 5 + 1, pos[(n - 1) // 5]
        if f"TC{n}_K" not in c:
            continue
        keep += [f"TC{n}_K", f"TC{n}_flag"]
        ren[f"TC{n}_K"], ren[f"TC{n}_flag"] = f"Tw_st{stn}_TC{n}_K", f"flag_st{stn}_TC{n}"
        conf = " (colour-confusable with TC12)" if n == 2 else " (colour-confusable with TC2)" if n == 12 else ""
        sts.append(wall(f"st{stn}", f"Tw_st{stn}_TC{n}_K", zst[stn], p + conf, "outer wall",
                        "T-type thermocouple (soldered), Fig. 1c", "flag 0 +-1.5 K; flag 1/2 +-3 K (may belong to an "
                        "overlapping TC); +1 K bias vs Figs. 1a/2a", zr))
        sts.append(wall(f"st{stn}", f"flag_st{stn}_TC{n}", "", "", "", f"digitization flag of TC{n} (Fig. 1c)", "", "",
                        quantity="digitization_flag"))
    keep += ["station5_mean_K", "station5_mean_flag"]
    ren.update(station5_mean_K="Tw_exit_fig1c_K", station5_mean_flag="flag_exit_fig1c")
    sts.append(wall("exit", "Tw_exit_fig1c_K", 0.610, "mean of TC5, TC10, TC15 (Fig. 1c; the three are not separable "
                    "by colour and are not published individually)", "outer wall", "T-type thermocouples, Fig. 1c",
                    "1.23 K rms vs Tw_exit_K outside the 13-14 s knee, 2.6 K rms at the knee", zr))
    sts.append(wall("exit", "flag_exit_fig1c", "", "", "", "digitization flag of Tw_exit_fig1c_K (max of the three "
                    "TC flags)", "", "", quantity="digitization_flag"))
    ts = merge_t(ts, c[keep].rename(columns=ren))
    add_test(dict(
        test_id="hartwig2022_F2", source_set="hartwig2022_F2", citation_keys="hartwig2022npj",
        source_figures_tables="Figs. 1a, 1c, 2a-c; Table 1 (test F2)", fluid="Nitrogen", gravity_g0=0.05,
        gravity_note="parabolic flight; 0.05 g by the rig accelerometers (no trace published)",
        lowg_window_basis=LOWG_NOT_DETERMINED + " (every station has quenched by 14.0 s, Fig. 1c; the test is not "
                                                "flagged multi-parabola or 1 g before end of chilldown in Table 1)",
        orientation="horizontal", flow_direction="horizontal",
        line_length_m=0.676, ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051,
        wall_material="304 stainless steel", insulation_environment="vacuum chamber at about 1 Pa",
        P_in_kPa=550, P_in_basis="time average at the test-section inlet (source Table 1)",
        P_out_basis="exit pressure history", inlet_state="subcooled by a precooler; inlet temperature not reported",
        G_kg_m2s=533.22, G_basis="steady state (source Table 1); history in G_kg_m2s", Re=67324,
        Re_basis="steady state (source Table 1)", Tw0_published_K=288,
        t_cd_published_s=14.6, t_cd_published_definition="chilldown time of source Table 1",
        time_origin="valve opening (figure time axis)",
        digitization_method="raster digitization of Figs. 1a and 2a-c, resampled at 0.1 s",
        wall_T_uncertainty="+-1.5 K outside the quench knee (instrument +-2-3 K); knee timing +-0.15 s; "
                           "P +-5 kPa; G +-5 kg/m2s",
        role_in_paper="fitting", scoring_set="hartwig2022_F2",
        paper_bc="L = 0.676 m, saturated inlet at 550 kPa, exit pressure and mass flux histories, 0.05 g; data "
                 "time shifted by -0.1 s (model t = 0 at the first digitized sample)",
        derived_fields="",
        notes="test-section length ambiguous: 0.914 m in the text, 0.676 m inside the vacuum in Fig. 5d, '0.61 m "
              "test section' in Fig. 5a; 0.676 m listed. The paper scores the exit-station average (Tw_exit_K). "
              "Fig. 1c station-wise thermocouples (database only, outside the blind protocol): 12 TCs individually, "
              "TC5/TC10/TC15 only as their mean (Tw_exit_fig1c_K); the curves overlap below about 1 s and on the "
              "95-105 K plateau (flag 1/2 there), tracked spans start at 0.1-1.0 s; TC6 never falls below Tsat + 10 K "
              "(plateau 105-108 K). Station means of Fig. 1c by the T_sat(P_exit) + 10 K rule (digitizer): st1 8.12, "
              "st2 8.59, st3 10.13, st4 12.12, exit 13.98 s. LN2 consumed 0.872 kg (source Table 1). The initial G of "
              "about 900-1000 kg/m2s is likely a start-up artefact of the gas meters."), ts, sts)


# ============================================================================= Darr 2016 IJHMT tests 31, 40
DARR = {31: dict(T0=289.9, T_in=86.96, P_out=314.6, mdot=0.0334, G=312, Re=33940),
        40: dict(T0=288.54, T_in=88.61, P_out=325.9, mdot=0.0346, G=323, Re=35626)}


def build_darr():
    for test, b in DARR.items():
        d = read(DATA / "darr2016ijhmt_1g_vertical" / f"test{test}_LN2_1g_upflow.csv")
        ts = d.rename(columns={"Twall_TC1-3_avg_K": "Tw_up_K", "Twall_TC4-6_avg_K": "Tw_dn_K"})
        zr = "distance from the test-section inlet"
        sts = [wall("up", "Tw_up_K", 0.149, "average of TC1-3", "outer wall", "thermocouples", "", zr),
               wall("dn", "Tw_dn_K", 0.401, "average of TC4-6", "outer wall", "thermocouples", "", zr)]
        add_test(dict(
            test_id=f"darr2016_test{test}", source_set="darr2016ijhmt_1g_vertical",
            citation_keys="darr2016a;kassemi2025", source_figures_tables="Kassemi et al. (NTRS 20240013323) Figs. "
            "3a/b and 9a/b, Tables 2-3, Sec. 5", fluid="Nitrogen", gravity_g0=1, orientation="vertical",
            flow_direction="upflow", line_length_m=0.572, ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051,
            wall_material="304 stainless steel",
            insulation_environment="vacuum chamber 293 K, 1.33 Pa, emissivity 0.453; about 2.54 cm of tube outside "
                                   "the chamber at each end",
            P_in_basis="not given separately (Tsat(P_in) = 88.44 K quoted for both tests)",
            P_out_kPa=b["P_out"], P_out_basis="time average (Kassemi et al.)", T_in_K=b["T_in"],
            inlet_state="Tsat(P_in) = 88.44 K quoted", G_kg_m2s=b["G"], G_basis="time average (Kassemi et al.)",
            mdot_kg_s=b["mdot"], mdot_basis="time average (Kassemi et al.)", Re=b["Re"],
            Re_basis="inlet Re (Kassemi et al.)", Tw0_published_K=b["T0"],
            time_origin="figure time axis", digitization_method="raster digitization of Kassemi et al.'s replot of "
            "the measured data, 0.05 s grid",
            wall_T_uncertainty="film boiling about +-1 K (0.46 K and 0.055 s per pixel); first 0.3 s up to 3 K low; "
                               "event times against Kassemi Tables 2-3: rms 0.11 s, max 0.18 s",
            role_in_paper="fitting", scoring_set="darr2016_1g_upflow",
            paper_bc="constant mean mdot, outlet pressure, inlet temperature; inlet pressure max(Psat(88.44 K), "
                     "P_out + 5 kPa); Tsat reference Tsat(P_out)",
            derived_fields="wall_thickness_m ((OD - ID)/2)",
            notes="second-hand data: digitized from a replot in a NASA preprint, not from the original authors' "
                  "files; no licence granted for the original data (see LICENSE-DATA.md). Pressure taps PT1 at "
                  "0.180 m and PT2 at 0.371 m (no histories)."), ts, sts)


# ============================================================================= KAIST 7 m line
K_TAB = {("LN2", 6): (338, 47.5, ""), ("LN2", 4): (373, 55.6, 87189), ("LN2", 13): (250, 32.3, 53843),
         ("LAr", 12): (383, 60.0, ""), ("LAr", 4): (296, 44.4, 55086), ("LAr", 10): (362, 56.9, 68527),
         ("LOX", 1): (1102, 75.9, ""), ("LOX", 5): (817, 41.6, 46704), ("LOX", 12): (557, 24.5, 29105)}
K_TABLE = {"LN2": "2-3", "LAr": "2-4", "LOX": "2-5"}
K_RE_L = {("LN2", 13): 2794, ("LN2", 4): 5559, ("LAr", 4): 2415, ("LAr", 10): 3309, ("LOX", 12): 2071, ("LOX", 5): 4010}
K_FLUID = {"LN2": "Nitrogen", "LAr": "Argon", "LOX": "Oxygen"}
K_REN = {"Tw_C1_top_K": "Tw_C1_K", "Tw_C2_side_K": "Tw_C2_K", "Tw_C3_bottom_K": "Tw_C3_K"}


def kaist_stations(fl, cols):
    zr = "distance from the test-section inlet"
    if fl == "LOX":
        sens, unc = "T-type thermocouple", "+-1 K"
    else:
        sens, unc = "silicon diode", "+-0.5 K"
    pos = {"A": (1.0, "side" if fl == "LOX" else "unspecified"), "C1": (5.0, "top"), "C2": (5.0, "side"),
           "C3": (5.0, "bottom"), "B": (6.5, "side" if fl == "LOX" else "unspecified")}
    out = []
    for s, (z, p) in pos.items():
        if f"Tw_{s}_K" in cols:
            out.append(wall(s, f"Tw_{s}_K", z, p, "outer wall of the inner pipe" if fl != "LOX" else "outer wall",
                            sens, unc, zr))
    for s, z in (("A", 1.0), ("B", 6.5)):
        if f"Tf_{s}_K" in cols:
            out.append(wall(s, f"Tf_{s}_K", z, "centre line", "fluid", "", "", zr, quantity="fluid_T"))
    for c, q, pos in (("P_in_kPa", "pressure", "test-section inlet"), ("P_out_kPa", "pressure", "test-section outlet"),
                      ("mdot_kg_s", "mass_flow", ""), ("Tsat_K", "Tsat", "")):
        if c in cols:
            out.append(wall("", c, "", pos, "", "Coriolis meter ahead of the subcooler / bath" if q == "mass_flow"
                            else ("thesis saturation temperature at the measured pressure" if q == "Tsat" else ""),
                            "", "", quantity=q))
    return out


def kaist_row(fl, case, full):
    Pin, G, Re = K_TAB[(fl, case)]
    lox = fl == "LOX"
    fig = {"LN2": "2-8", "LAr": "2-9", "LOX": "2-10"}[fl] if full else "4-4"
    return dict(
        test_id=f"kaist_{fl}_case{case:02d}", source_set="kaist_7m", citation_keys="jin2019thesis",
        source_figures_tables=f"thesis Fig. {fig}; Table {K_TABLE[fl]} case {case}", fluid=K_FLUID[fl],
        gravity_g0=1, orientation="horizontal", flow_direction="horizontal", line_length_m=7.0, ID_m=0.0102,
        OD_m=0.0127, wall_thickness_m=0.00125, wall_material="316 stainless steel" if lox else "304 stainless steel",
        insulation_environment=("rubber foam 21 mm, k = 0.036 W/m K (measured at 25 C), vinyl-tape wrap" if lox else
                                "vacuum jacket, outer pipe OD 25.4 mm, < 0.07 Pa"),
        P_in_kPa=Pin, P_in_basis=f"average over the chill-down time (thesis Table {K_TABLE[fl]})"
        + ("; history in P_in_kPa" if full else ""),
        P_out_basis="history in P_out_kPa" if full else "not published",
        inlet_state="LOX bath" if lox else f"subcooled by a copper-coil subcooler in an atmospheric {fl} bath; "
                                           "inlet temperature not published",
        G_kg_m2s=G, G_basis=f"average over the chill-down time (thesis Table {K_TABLE[fl]})"
        + ("; mass flow history in mdot_kg_s" if full else ""),
        mdot_basis="history (Coriolis meter ahead of the subcooler/bath)" if full else "",
        Re=Re, Re_basis="vapor Re (thesis Table)" if Re != "" else "",
        time_origin="t = 0 when valves 2 and 3 open and bypass valve 1 closes" if full else
                    "figure time axis (curves begin at about 1-5 s)",
        digitization_method=("exact extraction of the PDF vector polylines (values at the plotted points, about 1 s "
                             "apart), resampled at 1 s" if full else
                             "raster digitization (JPEG, about 410 x 300 px plot area) under the thesis model curves, "
                             "guided continuity tracking, 1 s grid (0.5 s for LN2 case 4); flag columns give the "
                             "confidence per sample"),
        wall_T_uncertainty=("coordinate rounding < 0.02 K and < 0.01 s; calibration residuals <= 0.05 s, "
                            "<= 0.07 K" + ("; LOX mass flow +-0.1 g/s" if lox else "") if full else
                            "flag 0 +-0.7-0.8 K; flag 1 +-1.5 K; flag 3 +-2 K; flag 2 unbounded inside quench drops "
                            "(timing only); quench timing +-1.5-4 s"),
        role_in_paper="fitting", scoring_set="kaist_7m",
        paper_bc="constant table-average G and P_in from t = 0 (as in Jin's simulations); outlet pressure = mean "
                 "outlet/inlet ratio of the same fluid's full-history case (0.976 LN2 and LAr, 0.986 LOX); inlet "
                 "88.4 K (LN2) / 102.4 K (LAr) where below Tsat at the lowest P_in minus 0.05 K, else saturated; LOX "
                 "saturated" + ("; flag-2 samples not scored" if not full else ""),
        derived_fields="wall_thickness_m ((OD - ID)/2)" if lox else "",
        notes=("" if full else f"panel title Re_l = {K_RE_L[(fl, case)]}, matched to the table row by P_in and G")
        + ("; LOX Tw_A record ends at 119 s" if (full and lox) else ""))


def build_kaist():
    full = {"LN2": ("fig2-8_LN2_case6", 6), "LAr": ("fig2-9_LAr_case12", 12), "LOX": ("fig2-10_LOX_case1", 1)}
    for fl, (fn, case) in full.items():
        ts = read(DATA / "kaist_7m" / f"{fn}.csv").rename(columns=K_REN)
        tid = f"kaist_{fl}_case{case:02d}"
        add_test(kaist_row(fl, case, True), ts, kaist_stations(fl, ts.columns))
        v = read(DATA / "kaist_7m" / f"{fn}_vertices.csv")
        v["series"] = v.series.replace(K_REN)
        write_csv(v, NAT / f"{tid}_vertices.csv")
    for fl, case in (("LN2", 4), ("LN2", 13), ("LAr", 4), ("LAr", 10), ("LOX", 5), ("LOX", 12)):
        ts = read(DATA / "kaist_7m" / f"fig4-4_{fl}_case{case}.csv")
        sts = kaist_stations(fl, ts.columns)
        for s in ("A", "B", "C2"):
            if f"flag_{s}" in ts:
                sts.append(wall(s, f"flag_{s}", "", "", "", "digitization flag of Tw_" + s, "", "",
                                quantity="digitization_flag"))
        row = kaist_row(fl, case, False)
        if fl == "LOX":
            row["notes"] += "; inlet pressure history of thesis Fig. 2-11 in native/kaist_fig2-11_inlet_pressure.csv"
        add_test(row, ts, sts)
    write_csv(read(DATA / "kaist_7m" / "fig2-11_inlet_pressure.csv"), NAT / "kaist_fig2-11_inlet_pressure.csv")


# ============================================================================= GRC LH2 upflow
H_TESTS = ["1b", "3b", "6b", "7b", "8b", "12b", "15b", "16b"]


def build_grch2():
    tab = read(DATA / "grc_lh2_upflow" / "grc_lh2_cases.csv").set_index("test")
    A = math.pi / 4 * 0.01021**2
    zr = "distance from the inlet of Sakowski et al. Table 2"
    tdef = "LeClair et al. (2025): time until dT/dt < 1 K/s for at least 10 % of the elapsed run time"
    for t in H_TESTS:
        r = tab.loc[t]
        ts = read(DATA / "grc_lh2_upflow" / f"test{t}_LH2_upflow.csv")
        ts = ts[[c for c in ts.columns if c == "t_s" or ts[c].notna().any()]]
        sts = []
        for sd, z in (("SD17", 0.371), ("SD18", 1.286), ("SD19", 2.064)):
            if f"Tw_{sd}_K" in ts:
                sts.append(wall(sd, f"Tw_{sd}_K", z, "unspecified",
                                "outer wall, Pyrex sight glass" if sd == "SD19" else "outer wall, stainless pipe",
                                "silicon skin diode", "readings level off at 26.6 +- 0.7 K (calibration floor)", zr,
                                t_cd_published_s=fnum(r[f"tcd_{sd}_LeClair_s"]) if sd != "SD19" else "",
                                t_cd_published_definition=tdef if sd != "SD19" else ""))
        for c, z, s in (("P_PT3_kPa", 0.308, "PT3 (line pressure)"), ("P_PT4_kPa", 2.29, "PT4 (downstream of the "
                        "sight glass)"), ("P_PT5_kPa", "", "PT5 (upstream of the valve manifold)")):
            if c in ts:
                sts.append(wall("", c, z, "", "", s, "", zr if z != "" else "", quantity="pressure"))
        if "mdot_kg_s" in ts:
            sts.append(wall("", "mdot_kg_s", "", "", "", "liquid flow meter in the horizontal line upstream of the "
                            "manifold", "", "", quantity="mass_flow"))
        src = "LeClair et al. (2025) slides 11-12 (vector traces)" if t == "16b" else \
            f"Sakowski et al. Figs. {r.sakowski_figs}"
        add_test(dict(
            test_id=f"grc_lh2_{t}", source_set="grc_lh2_upflow",
            citation_keys="sakowski2018;leclair2025scw;ellis2027", source_figures_tables=src
            + "; Ellis et al. (2027) Table 1; LeClair et al. (2025) slide 15", fluid="Hydrogen", gravity_g0=1,
            orientation="vertical", flow_direction="upflow", line_length_m=2.29, ID_m=0.01021, OD_m=0.0127,
            wall_thickness_m=0.001245, wall_material="304 stainless steel",
            insulation_environment="vacuum chamber at 1.33e-7 kPa, cryoshroud at 250 K",
            supply_pressure_kPa=r.tank_pressure_kPa,
            P_in_basis="PT3 history" if t == "3b" else "not published",
            P_out_basis="PT4 history" if t == "3b" else "not published",
            inlet_state=f"tank liquid conditioned to Tsat = {r.Tsat_initial_K} K (Psat {r.Psat_initial_kPa} kPa), "
                        f"pressurized with He to {r.tank_pressure_kPa} kPa; line-inlet temperature not measured; "
                        f"flow level {r.flow_level}, continuous flow",
            inlet_subcooling_K=r.subcooling_in_tank_K,
            G_kg_m2s=round(r.mdot_from_Re_kg_s / A, 1),
            G_basis="derived from the published Re with the saturated-liquid viscosity at Psat_initial "
                    "(interpretation; Re definition not stated)",
            mdot_kg_s=r.mdot_from_Re_kg_s, mdot_basis="as G_kg_m2s" + ("; meter history in mdot_kg_s" if t == "3b"
                                                                         else ""),
            Re=r.Re_LeClair2025, Re_basis="LeClair et al. (2025) slide 15 (definition not stated)",
            time_origin="figure time axis", digitization_method=(
                "exact vector polyline vertices (LeClair slides), linearly resampled at 0.1 s" if t == "16b" else
                "raster digitization (grid-lattice calibration, continuity tracking), resampled at 0.1 s"),
            wall_T_uncertainty="+-0.5 K on dense bands and plateaus; +-1 K in film boiling; +-2-4 K at the knee "
                               "(+-0.1 s); time +-0.03 s" + ("; mdot +-6e-5 kg/s; P +-0.6 kPa" if t == "3b" else ""),
            role_in_paper="prediction", scoring_set="grc_lh2_upflow",
            paper_bc=("smoothed meter flow (isotonic + Gaussian 0.5 s), measured PT3 inlet and PT4 outlet" if t == "3b"
                      else "smoothed 3b flow shape, time-scaled to the record and scaled to the Re-derived flow at its "
                           "end; inlet Psat_initial, outlet x mean PT4/PT3 of 3b") +
            "; saturated inlet; model horizon 1.3 x record; readings below 30 K not scored",
            derived_fields="G_kg_m2s; mdot_kg_s; inlet_subcooling_K (w.r.t. tank pressure, CoolProp parahydrogen)",
            notes=("Sakowski Fig. 45 labelled 16b carries test 1b's data; the 16b histories are LeClair's. "
                   if t == "16b" else "") + ("SD18 record ends at 31.6 s. " if t == "1b" else "")
            + "Logged-sample gaps of 0.75-2.1 s during the transient are straight-line joins (see source README)."),
            ts, sts)
    for t in ("15b", "16b"):
        for sd in ("SD17", "SD18"):
            write_csv(read(DATA / "grc_lh2_upflow" / f"leclair2025_{t}_{sd}_vector_vertices.csv"),
                      NAT / f"grc_lh2_{t}_{sd}_leclair_vertices.csv")
    c = read(DATA / "grc_lh2_upflow" / "sakowski_marker_centroids.csv")
    write_csv(c[~c.fig.str.startswith("fig45")], NAT / "grc_lh2_sakowski_marker_centroids.csv")


# ============================================================================= GRC LCH4 / LOX horizontal
def build_ch4o2():
    tab = read(DATA / "grc_ch4o2_horizontal" / "grc_ch4o2_cases.csv")
    stt = read(DATA / "grc_ch4o2_horizontal" / "grc_ch4o2_stations.csv")
    raw = read(DATA / "grc_ch4o2_horizontal" / "grc_ch4o2_raw_markers.csv")
    write_csv(raw.drop(columns=["x_pt", "y_pt"]), NAT / "grc_ch4o2_raw_markers.csv")
    for r in tab.itertuples():
        if not isinstance(r.files, str):
            continue
        line = "in" if r.line == "In" else "out"
        lkey = f"{r.fluid}_{line}"
        tid = f"grc_ch4o2_T{r.test}_{r.fluid}_{line}"
        sg = stt[stt.line == lkey].set_index("station")
        ts, sts, natives = None, [], []
        for f in r.files.split(";"):
            date, fl, ln, stn = f.replace(".csv", "").split("_")[:4]
            n = int(stn.replace("st", ""))
            d = read(DATA / "grc_ch4o2_horizontal" / f)
            z = float(sg.loc[n, "z_from_inlet_m"])
            if f.endswith("_avg.csv") and "Fig9a" in r.figures and "Fig8b" in r.figures:
                natives.append(f)        # Fig. 9a average on its own clock; the TCs of Fig. 8b are the main file
                continue
            if f.endswith("_avg.csv"):
                d = d.rename(columns={"Tw_avg_K": f"Tw_st{n}_avg_K"})
                sts.append(wall(f"st{n}", f"Tw_st{n}_avg_K", z, "authors' average of top, side and bottom",
                                "outer wall", "Type E thermocouples", "+-1 K (source Table 5)", "distance from the "
                                "inlet station (PT and stream TC)"))
            else:
                d = d.rename(columns={"Tw_top_K": f"Tw_st{n}_top_K", "Tw_side_K": f"Tw_st{n}_side_K",
                                      "Tw_bottom_K": f"Tw_st{n}_bottom_K", "Tsat_K": f"Tsat_st{n}_K",
                                      "P_from_Tsat_kPa": f"P_from_Tsat_st{n}_kPa"})
                for pos in ("top", "side", "bottom"):
                    sts.append(wall(f"st{n}", f"Tw_st{n}_{pos}_K", z, pos, "outer wall", "Type E thermocouple "
                                    + sg.loc[n, f"TC_{pos}"], "+-1 K (source Table 5)",
                                    "distance from the inlet station (PT and stream TC)"))
                sts.append(wall(f"st{n}", f"Tsat_st{n}_K", z, "", "", "plotted saturation temperature (authors: "
                                "from the measured line pressure)", "", "", quantity="Tsat"))
                sts.append(wall(f"st{n}", f"P_from_Tsat_st{n}_kPa", z, "", "", "Psat of the plotted Tsat "
                                "(CoolProp; derived)", "+-3-4 kPa", "", quantity="pressure_derived"))
            ts = d if ts is None else ts.merge(d, on="t_s", how="outer")
        fluid = {"LOX": "Oxygen", "LCH4": "Methane"}[r.fluid]
        outdoor = line == "out"
        t10 = r.test == 10
        clock = "figure time axis (origin not defined in the source)"
        if r.figures.startswith("Fig8"):
            clock += "; Fig. 8 plots the inside-line series on the outdoor-leg clock: the inside chilldown starts " \
                     "at about " + ("595 s" if r.test == 2 else "794 s")
        if natives:
            clock += "; the Fig. 9a average of this test (native/" + tid + "_fig9a_avg.csv) is on its own clock, " \
                     "t(Fig. 8) = t(Fig. 9) + 794.5 s"
            for f in natives:
                write_csv(read(DATA / "grc_ch4o2_horizontal" / f).rename(columns={"Tw_avg_K": "Tw_st1_avg_K"}),
                          NAT / f"{tid}_fig9a_avg.csv")
        add_test(dict(
            test_id=tid, source_set="grc_ch4o2_horizontal", citation_keys="hartwig2022ch4lox",
            source_figures_tables=f"{r.figures.replace(';', ', ')}; Table 6 test {r.test}", fluid=fluid,
            gravity_g0=1, orientation="horizontal", flow_direction="horizontal", line_length_m=r.line_length_m,
            ID_m=r.line_ID_m, OD_m=r.line_OD_m, wall_thickness_m=r.line_wall_m, wall_material="304 stainless steel",
            insulation_environment=("outdoors, 5.08 cm Foamglas (k = 0.0245 W/m K) with aluminium jacket "
                                    "(emissivity 0.1)" if outdoor else
                                    "uninsulated, in a vacuum chamber at partial vacuum < 3.5 kPa (air)"),
            P_in_kPa=r.P_inlet_kPa, P_in_basis="time average (source Table 6)",
            P_out_basis=("vented through a three-way valve during the outdoor-leg chilldown; vent pressure not "
                         "reported" if outdoor else "discharge into the vehicle; back pressure not reported"),
            T_in_K=r.T_inlet_K, inlet_subcooling_K=r.inlet_subcooling_K,
            inlet_state="subcooled" if r.inlet_subcooling_K > 0 else "tabulated inlet temperature above Tsat(P_in)",
            G_kg_m2s=r.G_kg_m2s, G_basis="time average (source Table 6)",
            mdot_kg_s=r.mdot_recommended_kg_s,
            mdot_basis="derived: G x pi/4 x D_used^2 with the flow diameter the authors evidently used "
                       f"({r.D_flow_used_by_authors_inferred_m} m; inferred, see the source README); stated-ID "
                       f"product {r.mdot_G_x_A_statedID_kg_s} kg/s" + ("; outdoor line has no flow meter"
                                                                        if outdoor else ""),
            Re=r.Re_avg, Re_basis="average Re (source Table 6)", time_origin=clock,
            digitization_method="exact extraction of the vector markers from the PDF drawing list; resampled at "
                                + ("0.25 s" if r.figures.startswith(("Fig6", "Fig9")) else "1 s")
                                + "; native markers in native/grc_ch4o2_raw_markers.csv",
            wall_T_uncertainty="<= +-0.2 K and <= +-0.4 s (Fig. 7) / +-0.65 s (Fig. 8); instrument T +-1 K, "
                               "P +-1.33 kPa (source Table 5); LOX logged every 3-5 s",
            role_in_paper="prediction" if t10 and line == "in" else "not used",
            scoring_set="grc_ch4o2_T10" if t10 else "",
            paper_bc=("constant Table 6 mass flux and inlet pressure from t = 0; outlet = median pressure of the "
                      "plotted Tsat line; side TC scored at stations 2 and 4; partial vacuum with radiation (line "
                      "emissivity 0.5, 300 K) and gas conduction h = 0.35 W/m2K" if t10 else
                      "excluded: inlet temperature above Tsat or flow/diameter inconsistent; authors call the inside "
                      "tests other than test 10 not salvageable" if line == "in" else
                      "excluded: no flow meter on the outdoor line; strong top-bottom stratification"),
            derived_fields="mdot_kg_s; inlet_subcooling_K (Tsat(P_in) via CoolProp); P_from_Tsat columns",
            notes=("LOX inside line: Re implies a 3.5 cm flow diameter against the stated 2.21 cm ID; whether the line "
                   "is 1 in or 1.5 in is unresolved. " if (r.fluid == "LOX" and not outdoor) else "")
            + ("Strong persistent top-bottom stratification (up to 100-126 K). " if outdoor else "")
            + ("Wall did not start at ambient (261-262 K at t = 0.1 s, falling). " if t10 else "")), ts, sts)


# ============================================================================= blind set 2 (ofchill/blind2.py)
def blind2():
    from ofchill import blind2 as B       # imports scoring/score.py of the package: call after META is copied
    return B


BLIND2_ROLE = "prediction (blind set 2)"


# ----------------------------------------------------------------------------- UF-2017 (Chung et al. 2021)
U17 = DATA / "uf2017_npj"
U17_POS = {1: ("up", "top"), 2: ("up", "side"), 3: ("up", "bottom"), 4: ("dn", "top"), 5: ("dn", "side"),
           6: ("dn", "bottom")}
U17_Z = {"up": 0.149, "dn": 0.401}
U17_UNC = "visible columns +-1 K outside knees, filled columns +-2 K, knee timing +-0.1 s; instrument not stated"


def u17_tc_cols(n, suffix=""):
    st, p = U17_POS[n]
    return f"Tw_TC{n}_{p}_z{'0149' if st == 'up' else '0401'}{suffix}_K", f"Tw_{st}_TC{n}{suffix}_K"


def u17_row(case, m, **kw):
    P = float(m["Pin_kPa_abs_if_101.325"])
    Re = m.Re_in if np.isfinite(m.Re_in) else ""
    row = dict(
        test_id=f"uf2017_case{case:02d}", source_set="uf2017_npj", citation_keys="chung2021npj",
        fluid="Nitrogen", gravity_note="parabolic flight (Zero-G Boeing 727, March 2017); z-acceleration within "
        "+-0.01 g in the low-g window (text); window about 18 s between two 1.8 g periods",
        orientation="horizontal (parallel to the cabin floor)", flow_direction="horizontal", line_length_m=0.572,
        ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051, wall_material="304 stainless steel",
        insulation_environment="316SS vacuum chamber at about 1 Pa; 2.54 cm of tube protrudes from each side (not "
                               "vacuum-insulated)",
        supply_pressure_kPa=P, P_in_kPa=P,
        P_in_basis=f"supply tank setting {m.Pin_psig:g} psig (Table 2; 'conditions are based on the upstream TC "
                   "station'); absolute with a 101.325 kPa reference, which reproduces the authors' quoted Tsat",
        P_out_basis="not published (PT histories near each TC station not published)",
        T_in_K=m.T_in_K if np.isfinite(m.T_in_K) else "",
        inlet_subcooling_K=m.subcooling_vs_quoted_Tsat_K if np.isfinite(m.subcooling_vs_quoted_Tsat_K) else "",
        inlet_state="subcooled by an upstream subcooler (vapour-free liquid at the inlet)",
        G_kg_m2s=m.G_ave_kgm2s if np.isfinite(m.G_ave_kgm2s) else "",
        G_basis="time average over the reduced-gravity period (Table 2); no history published",
        mdot_basis="not published (measured time-dependent flow, Eq. 4; only G_ave published)", Re=Re,
        Re_basis="G_ave D / mu_l(sat, P_in) (Table 2); recomputed values differ by up to 12 %" if Re != "" else "",
        time_origin="figure time axis (probably valve opening; not defined in the text)",
        digitization_method="raster digitization of the embedded figure images (tick-mark calibration, colour-blend "
                            "pixel classification, continuity tracking), 0.05 s grid; '_filled' columns fill stretches "
                            "hidden under a later-drawn curve from the covering curve",
        wall_T_uncertainty=U17_UNC,
        derived_fields="P_in_kPa, supply_pressure_kPa (psig x 6.894757 + 101.325); inlet_subcooling_K (quoted Tsat - "
                       "T_in); wall_thickness_m",
        notes=f"Table 2 t_end {m.t_end_s:g} s; Table 1 eta_CD {m.eta_CD_pct_table1} %, M_coolant "
              f"{m.M_coolant_kg_table1} kg.")
    row.update(kw)
    return row


def build_uf17():
    B = blind2()
    m = readc(U17 / "uf2017_test_matrix.csv").set_index("case")
    zr = "distance from the test-section inlet"
    p21 = B.uf2016_p2p1()
    bc = ("blind set 2 (notes/preregistration_blind2.md): UF 2016 tube network without a gravity term, constant "
          "G_ave and T_in from t = 0, P_in at the inlet, outlet P_in x {:.4f} (UF 2016 P2/P1, per-test time mean, "
          "mean over the ten tests); initial wall T linear through the station values at the first record time "
          "(filled columns where hidden); station value = mean of the visible TC columns; horizon 1.3 x record; "
          "N 20, dt 0.05 s").format(p21)
    inner = readc(U17 / "cases01-03_bare_lowg_fig2_inner_TC3_derived.csv")
    inner_sts = lambda f: wall("up", f"Twi_up_TC3_{f}_K", 0.149, "bottom (TC3)", "inner wall, computed by the "  # noqa: E731
                               "authors from the outer TC (Burggraf inverse method); derived, not measured",
                               "", "", zr, quantity="wall_T_inner")
    # Case 1: Fig. 3a (primary, 6 TCs + acceleration), Fig. 3b and Fig. 5a/5d copies, Fig. 2a inner TC3
    a = readc(U17 / "case01_bare_100psig_lowg_fig3a.csv")
    ren = dict(u17_tc_cols(n) for n in range(1, 7))
    ren.update(Tw_TC1_filled_K="Tw_up_TC1_filled_K", Tw_TC2_filled_K="Tw_up_TC2_filled_K", g_z_fig3a="g_z_g0")
    a = a.rename(columns=ren)
    b = readc(U17 / "case01_bare_100psig_lowg_fig3b.csv")
    b = b.rename(columns={**{u17_tc_cols(n)[0]: f"Tw_up_TC{n}_fig3b_K" for n in (1, 2, 3)},
                          "Tw_TC1_filled_K": "Tw_up_TC1_fig3b_filled_K", "Tw_TC2_filled_K": "Tw_up_TC2_fig3b_filled_K"})
    f5 = readc(U17 / "case01_bare_100psig_lowg_fig5_TC1.csv").rename(columns={
        "Tw_TC1_top_z0149_fig5a_K": "Tw_up_TC1_fig5a_K", "Tw_TC1_top_z0149_fig5d_K": "Tw_up_TC1_fig5d_K",
        "Tw_TC1_fig5a_filled_K": "Tw_up_TC1_fig5a_filled_K"})
    i1 = inner[["t_s", "Tw_inner_TC3_case1_fig2a_K"]].rename(columns={"Tw_inner_TC3_case1_fig2a_K": "Twi_up_TC3_fig2a_K"})
    ts = merge_t(a, b, f5, i1)
    sts = []
    for n in range(1, 7):
        st, p = U17_POS[n]
        sts.append(wall(st, f"Tw_{st}_TC{n}_K", U17_Z[st], f"{p} (TC{n}), visible pixels only", "outer wall",
                        "T-type thermocouple (soldered)", "", zr))
    for n in (1, 2):
        sts.append(wall("up", f"Tw_up_TC{n}_filled_K", 0.149, f"{U17_POS[n][1]} (TC{n}), hidden stretches filled "
                        "from the covering curve", "outer wall", "T-type thermocouple", "", zr))
    for n in (1, 2, 3):
        sts.append(wall("up", f"Tw_up_TC{n}_fig3b_K", 0.149, f"{U17_POS[n][1]} (TC{n}), Fig. 3b replot (t + 0.40 s "
                        "relative to Fig. 3a)", "outer wall", "T-type thermocouple", "", zr))
    for n in (1, 2):
        sts.append(wall("up", f"Tw_up_TC{n}_fig3b_filled_K", 0.149, f"{U17_POS[n][1]} (TC{n}), Fig. 3b, filled",
                        "outer wall", "T-type thermocouple", "", zr))
    for c in ("Tw_up_TC1_fig5a_K", "Tw_up_TC1_fig5d_K", "Tw_up_TC1_fig5a_filled_K"):
        sts.append(wall("up", c, 0.149, "top (TC1), Fig. 5a/5d curve labelled '0L, 100 psig': CONFLICTS with Fig. 3a "
                        "TC1 (starts at about 262 K, knee 1.5 s earlier); source run not identifiable", "outer wall",
                        "T-type thermocouple", "", zr))
    sts.append(inner_sts("fig2a"))
    sts.append(wall("", "g_z_g0", "", "aircraft z-acceleration (Fig. 3a dashed line); gaps are dash gaps; hidden "
                    "16.9-19.97 s", "", "accelerometer", "", "", quantity="acceleration"))
    tw, twb = lowg_window("UF-2017", "case1")
    add_test(u17_row(1, m.loc[1], source_figures_tables="Figs. 2a, 3a, 3b, 5a, 5d; Tables 1-2 (case 1)",
                     lowg_window_end_s=tw, lowg_window_basis=twb, role_in_paper=BLIND2_ROLE,
                     scoring_set="uf2017_lowg", paper_bc=bc,
                     notes=u17_row(1, m.loc[1])["notes"] + " Fig. 3a is the primary history (agrees with Fig. 2a to "
                     "0.33 K and with Fig. 3b to 0.6 K at a 0.40 s shift). The text: microgravity 'ended at 17.5 s' "
                     "in this test, then the 1.8 g pull-up stratifies the flow and rewets the bottom (TC3) first; the "
                     "bare-tube knees (17.3-18.8 s) fall at or after the end of low g."), ts, sts)
    # Cases 2, 3: TC1 only (Fig. 5b / 5d) and the Fig. 2c / 2e inner TC3
    for case, f, fig, ic in ((2, "case02_bare_80psig_lowg_fig5b_TC1.csv", "5b", "Tw_inner_TC3_case2_fig2c_K"),
                             (3, "case03_bare_60psig_lowg_fig5d_TC1.csv", "5d", "Tw_inner_TC3_case3_fig2e_K")):
        d = readc(U17 / f).rename(columns={"Tw_TC1_top_z0149_K": "Tw_up_TC1_K", "Tw_TC1_filled_K": "Tw_up_TC1_filled_K"})
        ff = ic.split("_")[-2]
        ts = merge_t(d, inner[["t_s", ic]].rename(columns={ic: f"Twi_up_TC3_{ff}_K"}))
        sts = [wall("up", "Tw_up_TC1_K", 0.149, "top (TC1), visible pixels only", "outer wall",
                    "T-type thermocouple (soldered)", "", zr),
               wall("up", "Tw_up_TC1_filled_K", 0.149, "top (TC1), hidden stretches filled", "outer wall",
                    "T-type thermocouple", "", zr), inner_sts(ff)]
        tw, twb = lowg_window("UF-2017", f"case{case}")
        add_test(u17_row(case, m.loc[case], source_figures_tables=f"Figs. 2{ff[-1]}, {fig}; Tables 1-2 (case {case})",
                         lowg_window_end_s=tw, lowg_window_basis=twb, role_in_paper=BLIND2_ROLE,
                         scoring_set="uf2017_lowg", paper_bc=bc,
                         notes=u17_row(case, m.loc[case])["notes"] + " Only the upstream top TC (TC1) is published as "
                         "outer-wall data; the curve is hidden under the coated-tube curves for the first 1-3 s."
                         + (" The curve runs past the 25 s axis limit." if case == 3 else "")), ts, sts)
    # coated tubes (database only)
    co = readc(U17 / "coated_TC1_fig5_database_only.csv")
    thick = {"1L": "15.33 +- 0.6 um", "3L": "45.28 +- 0.7 um", "4L": "64.8 +- 0.7 um"}
    for case in range(4, 19):
        cols = [c for c in co.columns if c.startswith(f"case{case:02d}_")]
        if not cols:
            continue
        layers = cols[0].split("_")[1]
        ren = {c: f"Tw_up_TC1_{c.split('_')[-2]}_K" for c in cols}
        ts = co[["t_s"] + cols].rename(columns=ren)
        ts = ts[ts[list(ren.values())].notna().any(axis=1)]
        sts = [wall("up", c, 0.149, f"top (TC1), Fig. {c.split('_')[-2][3:]}", "outer wall",
                    "T-type thermocouple (soldered)", "", zr) for c in ren.values()]
        add_test(u17_row(case, m.loc[case], source_figures_tables="Fig. " + ", ".join(sorted({c.split('_')[-2][3:] for c in cols}))
                         + f"; Tables 1-2 (case {case})", lowg_window_basis="not determined (database only; same "
                         "campaign as cases 1-3)", coating_layers=int(layers[0]),
                         wall_material=f"304 stainless steel, inner FEP Teflon coating ({layers}, {thick[layers]}; "
                                       "k = 0.195 W/m K)", role_in_paper="not used", scoring_set="",
                         paper_bc="database only: coated tube, outside the blind protocol",
                         notes=u17_row(case, m.loc[case])["notes"]
                         + (" Fig. 5d and Fig. 5e show different curves under the same label (17-22 K mean "
                            "difference); both kept." if len(cols) > 1 and case in (6, 16) else "")
                         + (" Table 2 gives no Re, G or T_in for this case." if case == 4 else "")), ts, sts)
    # 1 g ground counterpart of case 1 (ref. 28)
    g1 = readc(U17 / "ref28_bare_100psig_1g_horizontal_fig3b.csv").rename(columns={
        u17_tc_cols(n)[0]: f"Tw_up_TC{n}_K" for n in (1, 2, 3)})
    sts = [wall("up", f"Tw_up_TC{n}_K", 0.149, f"{U17_POS[n][1]} (TC{n})", "outer wall", "T-type thermocouple", "", zr)
           for n in (1, 2, 3)]
    add_test(dict(
        test_id="uf2017_ref28_1g", source_set="uf2017_npj", citation_keys="chung2021npj;chung2020",
        source_figures_tables="Chung et al. (2021) Fig. 3b (1-g curves); BCs in Chung et al. (2020) Table 2 case 1",
        fluid="Nitrogen", gravity_g0=1, orientation="horizontal", flow_direction="horizontal", line_length_m=0.572,
        ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051, wall_material="304 stainless steel",
        insulation_environment="UF ground rig, same test section (vacuum chamber)", supply_pressure_kPa=790.8,
        P_in_kPa=790.8, P_in_basis="tank 100 psig (absolute with 101.325 kPa)", P_out_basis="not published",
        inlet_state="'subcooled'; no value published (npj or ref. 28)", G_kg_m2s="",
        G_basis="ref. 28 Table 2 prints G_ave 2,362 kg/m2s, inconsistent with its Re by about 5x (Re implies about "
                "455); not listed", Re=63178, Re_basis="Re_ave (ref. 28 Table 2)", time_origin="figure time axis",
        digitization_method=u17_row(1, m.loc[1])["digitization_method"], wall_T_uncertainty=U17_UNC,
        role_in_paper="not used", paper_bc="excluded from blind set 2: no inlet temperature or subcooling (criterion "
        "(c))", derived_fields="P_in_kPa, supply_pressure_kPa", notes="After their knees, the TC1/TC2 final plateaus "
        "are hidden under the low-g curves."), g1, sts)


# ----------------------------------------------------------------------------- NBS-LEN (NASA-CR-91256)
def build_nbs_len():
    d = readc(DATA / "nbs_cr91256_length" / "nbs_cr91256_cooldown_times.csv")
    tdef = ("source (CR-91256 p. 10): time from the first admittance of liquid until the discharge measuring station "
            "registered liquid saturation temperature; in practice the stabilization of the inlet flow rate")
    B = blind2()
    for r in d.itertuples():
        inp = str(r.in_protocol).startswith("yes")
        fl = "Hydrogen" if r.fluid == "LH2" else "Nitrogen"
        sub = r.liquid_state == "subcooled"
        add_scalar_test(dict(
            test_id=f"nbs_cr91256_{r.fig}_{r.test}", source_set="nbs_cr91256_length", citation_keys="steward1967cr",
            source_figures_tables=f"Fig. {r.fig[3:]} (PDF page 20)", fluid=fl, gravity_g0=1, orientation="horizontal",
            flow_direction="horizontal", line_length_m=r.line_length_m, ID_m=0.0159, OD_m=0.0190,
            wall_thickness_m=0.00155, wall_material="copper", insulation_environment="vacuum-insulated",
            supply_pressure_kPa=round(r.P_drive_abs_Pa_assuming_0p82atm / 1e3, 3),
            P_in_basis=f"not measured at the line inlet; inlet tank pressure held constant, {r.P_drive_psig:g} psig as "
                       "plotted, absolute with the 0.82 atm Boulder ambient",
            P_out_kPa=83.08, P_out_basis="discharge to the atmosphere, about 0.82 atm", T_in_K=r.T_inlet_K,
            inlet_state=("subcooled: supply liquid close to its atmospheric boiling temperature" if sub else
                         "saturated: supply liquid warmed to Tsat(P_drive)"),
            G_basis="not published", mdot_basis="not published", Re_basis="",
            t_cd_published_s=r.tcd_s, t_cd_published_definition=tdef, stations="", histories="",
            time_origin="first admittance of liquid", digitization_method="template-matched markers on the 300-dpi "
            "scan, piecewise-linear grid calibration with skew correction",
            wall_T_uncertainty="t_cd +-1 s (Fig. 6) / +-2 s (Figs. 7-8); P +-0.5 psi; side-by-side symbols +-2 psi",
            role_in_paper=BLIND2_ROLE if inp else "not used", scoring_set="nbs_cr91256_len" if inp else "",
            paper_bc=("blind set 2: NBS 9264 line network (K = 2 inlet loss, P_out 83.08 kPa) shortened to L; inlet "
                      f"{B.LEN_T_IN} K at P_drive; uniform initial wall T {B.nbs_ln2_T0():.2f} K (mean first recorded "
                      "wall T of the NBS 9264 LN2 runs); discharge station 0.6 m from the line end; N 30, dt 2 s; run "
                      "1.6 x the measured t_cd; model t_cd = T_sat(local model pressure) + 10 K at the discharge "
                      "station" if inp else "not used: the 200 ft line is the NBS 9264 line (data/nbs9264)"),
            derived_fields="supply_pressure_kPa (psig + 0.82 atm); T_in_K (Tsat(0.82 atm) or Tsat(P_drive), CoolProp)",
            notes="; ".join(x for x in (
                "chilldown time only; no wall history; initial wall temperature not given (ambient, 270-300 K in "
                "NBS 9264); discharge-station position not stated",
                ("200 ft stacks are under-counted (overlapping symbols)" if r.line_length_ft == 200 else ""),
                (str(r.duplicate_of) if isinstance(r.duplicate_of, str) else ""),
                (str(r.note) if isinstance(r.note, str) else "")) if x)))


# ----------------------------------------------------------------------------- NBS 9264 Fig. 9
def build_nbs_fig09():
    F = DATA / "nbs9264_fig09"
    m = readc(F / "nbs9264_fig09_metadata.csv").iloc[0]
    d = readc(F / "nbs9264_fig09_lh2_7p6atm_nonuniform.csv")
    zs = [float(x) for x in m.stations_m.split(";")]
    ts, sts = None, []
    for i, z in enumerate(zs, 1):
        dd = d[np.isclose(d.station_m, z)][["time_s", "T_wall_K"]].rename(columns={"time_s": "t_s",
                                                                                "T_wall_K": f"Tw_s{i}_K"})
        ts = dd if ts is None else ts.merge(dd, on="t_s", how="outer")
        sts.append(wall(f"s{i}", f"Tw_s{i}_K", z, "unspecified", "inner-tube wall", "copper-constantan thermocouple "
                        "(LN2 reference)", "temperature accuracy 'sacrificed' to cover the range (report p. 6)",
                        "distance from the supply dewar"))
    mk = readc(F / "nbs9264_fig09_markers_raw.csv")
    mk = mk[mk.kind == "marker"][["station", "station_m", "t_s", "T_K", "detection", "note"]]
    write_csv(mk.reset_index(drop=True), NAT / "nbs9264_fig09_markers.csv")
    B = blind2()
    add_test(dict(
        test_id="nbs9264_fig09", source_set="nbs9264", citation_keys="brennan1966nbs",
        source_figures_tables="Fig. 9 (and its point in Fig. 8)", fluid="Hydrogen", gravity_g0=1,
        orientation="horizontal", flow_direction="horizontal", line_length_m=61.0, ID_m=0.0159, OD_m=0.0190,
        wall_thickness_m=0.00155, wall_material="copper", insulation_environment="vacuum-jacketed",
        supply_pressure_kPa=round(m.P_drive_Pa / 1e3, 3), P_in_basis="not measured at the line inlet; dewar rapidly "
        "pressurized to 7.6 atm, constant", P_out_kPa=83.08, P_out_basis="discharge to the atmosphere 0.6 m after "
        "station 4, about 0.82 atm (not measured)", T_in_K=m.T_inlet_K,
        inlet_state="saturated at the drive pressure (normal H2 29.7 K; para 29.6 K)", G_basis="not published",
        mdot_basis="not published", Re_basis="", t_cd_published_s=42.1,
        t_cd_published_definition="Fig. 8 point 'initial line temperature not uniform' (partly hidden, +-1.5 s): the "
        "low-temperature knee at 60.4 m (report p. 5); CR-91256 Fig. 6 has 43.6 s at 7.60 atm",
        time_origin="figure time axis (station 1 already cooling at t = 0)",
        digitization_method="ring-template markers plus a least-cost trace of the drawn curve between them on the "
                            "300-dpi scan, resampled at 0.1 s; markers in native/nbs9264_fig09_markers.csv",
        wall_T_uncertainty="markers +-0.05 s, +-0.5 K; traced curve +-0.1 s, +-1 K; up to +-3 K at curve crossings "
                           "and on the vertical station-4 drop",
        role_in_paper=BLIND2_ROLE, scoring_set="nbs9264_fig09",
        paper_bc="blind set 2: NBS 9264 line network (K = 2, P_out 83.08 kPa), saturated LH2 at 7.6 atm; initial wall "
                 "T linear through the t = 0 values of stations 1, 3, 4; N 30, dt 0.5 s; horizon 1.6 x record; NBS "
                 "LH2 scoring (30 K floor, T_sat(P_drive)); station 2 not t_cd scored; whole-line t_cd = station 4",
        derived_fields="supply_pressure_kPa; T_in_K (Tsat(P_drive), CoolProp)",
        notes="non-uniform initial wall temperature (upstream warmer: 287 / - / 248 / 215 K at stations 1-4); station "
              "2 not plotted before 12.1 s; stations 1 and 2 merge at about 27.5 s (shared markers at 28 and 29 s); "
              "station 3 never reaches Tsat + 10 K in the record; station 1 reads a 35-43 K floor; run number, valve "
              "and flow not given; NBS 9264 Figs. 18-19 (saturated LH2 7.6 atm pressures) possibly the same test, "
              "not digitized"), ts, sts)


# ----------------------------------------------------------------------------- VDS-LOWRE (Van Dresar & Siegwarth)
def build_vds():
    F = DATA / "vds2004_lowre"
    tab = readc(F / "vds2004_chilldown_tests.csv")
    rho = {"LH2": 71.61, "LN2": 813.8}
    tdef = ("source: downstream test-section temperature reaches Tsat + 1 % of (T_initial - Tsat), timed from the "
            "onset of liquid outflow from the bellows")
    common = dict(
        source_set="vds2004_lowre", citation_keys="vandresar2004;vandresar2001tp", gravity_g0=1,
        orientation="1.3 m vertical rise, then a near-horizontal section inclined 1.5 deg upward",
        flow_direction="upflow, then inclined", line_length_m=4.4, ID_m="", OD_m="",
        wall_material="flow path 1.17 kg: 48 % stainless steel, 19 % copper, 21 % brass, 11 % MgO (preheater), "
                      "minor others; tube wall thicknesses not stated",
        insulation_environment="vacuum jacket 1e-4 - 1e-3 Pa; uncooled copper radiation shield; total heat leak up to "
                               "about 6 W (radiation model)",
        P_in_basis="dewar and bellows filled with saturated liquid at atmospheric pressure",
        P_out_kPa=82.5, P_out_basis="discharge to the atmosphere, 80-85 kPa (Boulder); measured downstream pressure "
        "not reported", inlet_state="saturated liquid at atmospheric pressure", G_basis="",
        mdot_basis="derived: rho_l(82.5 kPa) x the constant inlet volumetric flowrate Q of the stepper-driven bellows",
        t_cd_published_definition=tdef, time_origin="onset of liquid outflow from the bellows (t_cd); Fig. 2: not "
        "stated (probably motor start, about 1.2-2 min earlier)",
        digitization_method="template-matched markers on the 600-dpi scan (log-log axes); t_cd from Fig. 3 or V/(60 Q)",
        role_in_paper="not used", paper_bc="excluded from blind set 2 (deviation 2026-12-17, criterion (e)): tube wall "
        "thicknesses, sensor positions and the composite flow-path geometry are incomplete",
        derived_fields="mdot_kg_s (rho_l Q; rho_l 71.61 kg/m3 normal H2, 813.8 kg/m3 N2 at 82.5 kPa, CoolProp); "
                       "t_cd_published_s (min x 60)")
    for r in tab.itertuples():
        fl = "Hydrogen" if r.fluid == "LH2" else "Nitrogen"
        row = dict(common, test_id=f"vds2004_{r.test}", fluid=fl, source_figures_tables="Figs. 3-6"
                   + ("; Fig. 2 (wall history)" if r.test == "LH2_02" else ""),
                   mdot_kg_s=float(f"{rho[r.fluid] * r.Q_cm3_s * 1e-6:.4g}"),
                   t_cd_published_s=round(r.tcd_s, 2) if np.isfinite(r.tcd_s) else "",
                   wall_T_uncertainty=("Q +-1 %; t_cd +-2 % (visible Fig. 3 marker), +-3 % (from V), +-10 % "
                                       "(LN2_11, inferred)")
                   + ("; Fig. 2 +-1 K, +-3 s (steep segments +-5 s)" if r.test == "LH2_02" else ""),
                   notes="; ".join(x for x in (f"Q = {r.Q_cm3_s:g} cm3/s", f"t_cd source: {r.tcd_source}",
                                              f"consumed volume {r.V_cm3:g} cm3" if np.isfinite(r.V_cm3) else "",
                                              (f"V: {r.V_source}" if isinstance(r.V_source, str) and
                                               r.V_source.startswith("INFERRED") else "")) if x))
        if r.test != "LH2_02":
            add_scalar_test(row)
            continue
        ts = readc(F / "vds2004_fig2_LH2_0p74cm3s_wallT.csv").rename(columns={
            "T_ts_K": "Tw_ts_K", "T_tsi_K": "Tw_tsi_K", "T_pre_K": "Tw_pre_K"})
        zr = "along the flow path (positions approximate; preheater inlet to test-section midpoint 2.7 m)"
        sts = [wall("ts", "Tw_ts_K", "", "brass test section (26 cm, OD 12.5 mm, ID 8.74 mm); which of its 6 "
                    "clamp-mounted diodes is not stated", "outer wall (clamp)", "silicon diode (+-50 mK calibration)",
                    "", zr),
               wall("tsi", "Tw_tsi_K", "", "test-section inlet, 15 cm copper tube 9.5 mm OD (isothermal: wall = "
                    "fluid)", "wall", "silicon diode", "", zr),
               wall("pre", "Tw_pre_K", "", "preheater inlet, near the elbow at the top of the 1.3 m vertical rise",
                    "outer wall", "silicon diode", "", zr)]
        row["notes"] += ("; Fig. 2 test section reaches Tsat + 10 K at 20.25 min, the authors' criterion at 21.1 min, "
                         "against Fig. 3 19.08 min (time origins differ); after about 20.3 min the test-section line "
                         "lies on the preheater plateau and is set to it; plateaus read about 2 K above Tsat")
        row["digitization_method"] = "Fig. 2: column-wise assignment of the three curves on the 600-dpi scan, 5 s grid " \
                                     "(= DAQ interval), dash gaps interpolated; " + row["digitization_method"]
        add_test(row, ts, sts)


# ----------------------------------------------------------------------------- WANL-TNR-102 (Campi et al. 1963)
def build_wanl():
    F = DATA / "wanl_lh2_smallbore"
    common = dict(
        source_set="wanl_lh2_smallbore", citation_keys="campi1963", gravity_g0=1, orientation="horizontal",
        flow_direction="horizontal", insulation_environment="vacuum chamber with two Plexiglas sides, pumped "
        "continuously (vacuum level not stated); supports by spiders and rods", supply_pressure_kPa="",
        P_in_basis="not given per test (Table III range per tube; Summary 15-45 psia, Section 3.1 'psig')",
        P_out_basis="not given; discharge to atmosphere through a throttle valve, a heater and an orifice meter",
        G_basis="", time_origin="figure time axis (start of flow through the test section)",
        digitization_method="legend-glyph template matching on the 300-dpi scan, piecewise-linear calibration between "
                            "refined grid lines; markers in native/",
        role_in_paper="not used")
    lh2 = dict(common, fluid="Hydrogen", inlet_state="LH2 from a 175 L dewar via vacuum-jacketed piping; the inlet was "
               "vapour or two-phase for several seconds (Fig. 12, Section 4.4.6); no inlet temperature or quality "
               "published", paper_bc="not used: inlet temperature or subcooling and outlet or line pressure not given "
               "(criteria (c), (d))", mdot_basis="time average W from the downstream orifice meter (lagged)")
    zr = "axial station not stated (Fig. 4 is an undimensioned schematic)"
    cu = readc(F / "wanl_cu_W3p3e-3_fig20_wall.csv")
    al = readc(F / "wanl_al_W4p8e-3_fig20_wall_long.csv")
    write_csv(pd.concat([cu.assign(tube="copper", depth_from_outer_wall_m=0.0, radius_m=0.003175, t_nominal_s=""),
                         al.assign(tube="aluminium")], ignore_index=True)[
        ["tube", "depth_from_outer_wall_m", "radius_m", "t_s", "t_nominal_s", "T_wall_K", "quality"]],
        NAT / "wanl_fig20_markers.csv")
    add_test(dict(lh2, test_id="wanl_cu_W3p3e-3", source_figures_tables="Fig. 20 (copper); Table III",
                  line_length_m=0.6604, ID_m=0.0047625, OD_m=0.00635, wall_thickness_m=0.00079375,
                  wall_material="copper (grade not stated)", mdot_kg_s=1.497e-3,
                  wall_T_uncertainty="isolated markers +-0.6 K, +-0.1 s; thermocouple accuracy +-8 R (4.4 K)",
                  notes="record plotted to 24.9 s only (38.6 K, Tsat + 10 K not reached); Fig. 20 copper 1/e time "
                        "3.9 s against Fig. 6 tau 10.85 s at 3.2e-3 lb/s (mid-length TC): the station is probably not "
                        "the mid-length one"),
             cu[["t_s", "T_wall_K"]].rename(columns={"T_wall_K": "Tw_x_K"}),
             [wall("x", "Tw_x_K", "", "outer surface ('distance from outside wall .00 in')", "outer wall",
                   "copper-constantan thermocouple, 36 AWG, cemented", "+-8 R (report p. 22)", zr)])
    ts, sts = None, []
    for dep, g in al.groupby("depth_from_outer_wall_m", sort=True):
        tag = f"d{dep * 1e3:.3f}mm".replace(".", "p")
        c = f"Tw_x_{tag}_K"
        ts = merge_t(*([ts] if ts is not None else []), g[["t_s", "T_wall_K"]].rename(columns={"T_wall_K": c}))
        sts.append(wall("x", c, "", f"{dep * 1e3:.3f} mm from the outer surface (radius {g.radius_m.iloc[0] * 1e3:.2f} "
                        "mm), three TCs in one plane", "inside the wall", "copper-constantan thermocouple, 36 AWG "
                        "(installation not described)", "+-8 R (report p. 22)", zr))
    add_test(dict(lh2, test_id="wanl_al_W4p8e-3", source_figures_tables="Fig. 20 (aluminium); Fig. 7; Table III",
                  line_length_m=0.6096, ID_m=0.0047625, OD_m=0.0254, wall_thickness_m=0.0103,
                  wall_material="aluminium (alloy not stated), sized to the thermal capacity per area of a beryllium "
                                "reflector", mdot_kg_s=2.177e-3,
                  wall_T_uncertainty="isolated markers +-0.6 K, +-0.1 s; overlapping clusters +-1.1 K (depth "
                                     "assignment below about 55 K uncertain); thermocouple accuracy +-8 R (4.4 K)",
                  notes="markers at 5 s sampling, 0-180 s; t_s is the digitized time (symbols offset sideways in "
                        "clusters), t_nominal_s in native/wanl_fig20_markers.csv; last points 19.8-20.3 K; 1/e time "
                        "44-46 s against the Fig. 7 WANL point 42.8 s at 4.81e-3 lb/s (same test)"), ts, sts)
    g = readc(F / "wanl_gh2_run1GH1_copper.csv")
    # one 'source' field holds an unquoted comma: rejoin the middle fields
    lines = [ln.rstrip("\n").split(",") for ln in (F / "markers_raw.csv").open() if not ln.startswith("#")]
    hdr = lines[0]
    rows = [f[:4] + [",".join(f[4:len(f) - 7])] + f[len(f) - 7:] for f in lines[1:]]
    mk = pd.DataFrame(rows, columns=hdr)
    for c in ("pdf_page", "score", "x_px", "y_px", "x_value", "y_value"):
        mk[c] = pd.to_numeric(mk[c])
    write_csv(mk[mk.figure.isin(["Fig8", "Fig9", "Fig10", "Fig11"])].drop(columns=["x_px", "y_px"])
              .reset_index(drop=True), NAT / "wanl_gh2_run1GH1_markers.csv")
    ts = g.rename(columns={"Tf_exit_K": "Tf_exit_K", "P_inlet_kPa": "P_in_kPa"})
    zx = "distance from the test-section inlet plane"
    sts = [wall("exit", "Tw_exit_K", 0.6096, "exit station (Fig. 8)", "outer wall", "copper-constantan thermocouple",
                "+-8 R", zx),
           wall("exit", "Tw_exit_fig10_K", 0.6096, "same quantity, Fig. 10 replot", "outer wall", "", "", zx),
           wall("exit", "Tf_exit_K", 0.6096, "centre line (Fig. 8)", "fluid", "bare-junction stream thermocouple", "",
                zx, quantity="fluid_T"),
           wall("exit", "Tf_exit_fig10_K", 0.6096, "same quantity, Fig. 10 replot", "fluid", "", "", zx,
                quantity="fluid_T"),
           wall("", "P_in_kPa", 0.0, "inlet static pressure (Fig. 9)", "", "", "", zx, quantity="pressure"),
           wall("", "dP_test_section_kPa", "", "test-section pressure drop (Fig. 9)", "", "", "", "",
                quantity="pressure_difference"),
           wall("", "dP_test_section_fig11_kPa", "", "same quantity, Fig. 11 replot", "", "", "", "",
                quantity="pressure_difference"),
           wall("", "P_orifice_upstream_kPa", "", "upstream of the downstream orifice meter (Fig. 9)", "", "", "", "",
                quantity="pressure"),
           wall("", "dP_orifice_kPa", "", "orifice meter pressure drop (Fig. 9)", "", "", "", "",
                quantity="pressure_difference")]
    add_test(dict(common, test_id="wanl_gh2_1GH1", fluid="Hydrogen", source_figures_tables="Figs. 8-11; Tables I-II",
                  line_length_m=0.6604, ID_m=0.0047625, OD_m=0.00635, wall_thickness_m=0.00079375,
                  wall_material="copper (grade not stated)", mdot_kg_s=9.435e-4,
                  mdot_basis="time average W from the downstream orifice meter",
                  P_in_basis="inlet static pressure history in P_in_kPa",
                  inlet_state="cold gaseous hydrogen (cooled to near LN2 temperature), single phase",
                  wall_T_uncertainty="+-0.3 K, +-0.03 psi (Figs. 8-11); Fig. 8 vs Fig. 10 0.45 K rms; thermocouple "
                                     "accuracy +-8 R",
                  paper_bc="database only: single-phase cold-gas run, not a liquid chilldown",
                  notes="t_s rounded to the nearest 1 s (markers at 1-5 s sampling; native/wanl_gh2_run1GH1_markers.csv "
                        "in report units); at 25 s the wall and fluid symbols are swapped between Figs. 8 and 10; "
                        "inlet fluid temperature not plotted"), ts, sts)


# ----------------------------------------------------------------------------- Hartwig et al. 2022 pulse tests
def build_pulse():
    F = DATA / "hartwig2022_pulse"
    tm = readc(DATA / "hartwig2022_F2" / "hartwig2022_flight_test_matrix_ln2_microgravity.csv").set_index("test_id")
    cd = readc(F / "chilldown_times.csv").set_index("test")
    zr = "distance from flange A (source Fig. 5d)"
    files = {"F3": "F3_bare_pulse_2s_10pct_0p05g.csv", "F4": "F4_bare_pulse_3s_10pct_0p05g.csv",
             "F28": "F28_4Lcoated_pulse_3s_10pct_0p05g.csv"}
    for t, f in files.items():
        d = readc(F / f)
        d = d.loc[:, ~d.columns.duplicated()]
        ren = {"Twall_exit_avg_K": "Tw_exit_K", "Twall_exit_avg_K_at_axis_limit": "flag_exit_axis_limit",
               "Twall_exit_avg_K_interp": "flag_exit_interp", "G_kgm2s": "G_kg_m2s",
               "G_kgm2s_bin_min": "G_bin_min_kg_m2s", "G_kgm2s_bin_max": "G_bin_max_kg_m2s",
               "G_kgm2s_at_axis_limit": "flag_G_axis_limit", "G_kgm2s_interp": "flag_G_interp",
               "P_exit_kPa_bin_min": "P_exit_bin_min_kPa", "P_exit_kPa_bin_max": "P_exit_bin_max_kPa",
               "P_exit_kPa_at_axis_limit": "flag_P_exit_axis_limit", "P_exit_kPa_interp": "flag_P_exit_interp",
               "m_consumed_kg_at_axis_limit": "flag_m_consumed_axis_limit", "m_consumed_kg_interp": "flag_m_consumed_interp",
               "Tsat_ref_K": "Tsat_ref_K"}
        ts = d.rename(columns=ren)
        sts = [wall("exit", "Tw_exit_K", 0.610, "average of bottom, side and top TCs 5, 10, 15", "outer wall",
                    "T-type thermocouples (soldered)", "+-2-3 K", zr)]
        for c in [c for c in ts.columns if c.startswith("flag_")]:
            sts.append(wall("", c, "", "", "", "flag: 1 = " + ("touches the plot frame (censored)" if "axis" in c else
                            "interpolated across a gap > 0.1 s"), "", "", quantity="digitization_flag"))
        for c, s in (("P_exit_kPa", "test-section exit pressure"), ("P_exit_bin_min_kPa", "exit pressure, envelope "
                     "minimum within +-0.05 s"), ("P_exit_bin_max_kPa", "exit pressure, envelope maximum within "
                     "+-0.05 s (pulse spikes)")):
            if c in ts:
                sts.append(wall("exit", c, "", "", "", s, "+-4 kPa", "", quantity="pressure"))
        for c, s in (("G_kg_m2s", "gas flow meters downstream of the vaporizers (lagged, damped)"),
                     ("G_bin_min_kg_m2s", "mass flux, envelope minimum within +-0.05 s"),
                     ("G_bin_max_kg_m2s", "mass flux, envelope maximum within +-0.05 s")):
            if c in ts:
                sts.append(wall("", c, "", "", "", s, "+-5 kg/m2s", "", quantity="mass_flux"))
        sts.append(wall("", "m_consumed_kg", "", "", "", "authors' integral of the meter flow", "+-0.005 kg", "",
                        quantity="mass_consumed"))
        sts.append(wall("exit", "Tsat_ref_K", 0.610, "", "", "T_sat (CoolProp) of " + cd.loc[t, "Tsat_pressure_basis"],
                        "", zr, quantity="Tsat_derived"))
        r = tm.loc[t]
        lay = 0 if r.coating == "Bare" else int(r.coating[0])
        period = float(r.pulse_period_s)
        add_test(dict(
            test_id=f"hartwig2022_{t}", source_set="hartwig2022_pulse", citation_keys="hartwig2022npj",
            source_figures_tables=("Figs. 3a, 3c-e" if t != "F28" else "Figs. 4a-b") + f"; Table 1 (test {t})",
            fluid="Nitrogen", gravity_g0=0.05, gravity_note="parabolic flight (ZeroG)",
            lowg_window_basis=LOWG_NOT_DETERMINED + " (database only)", orientation="horizontal",
            flow_direction="horizontal", line_length_m=0.676, ID_m=0.01168, OD_m=0.0127, wall_thickness_m=0.00051,
            wall_material="304 stainless steel" + ("" if not lay else f", inner FEP Teflon coating {lay}L (about "
                                                   f"{15.12 * lay:.0f} um)"), coating_layers=lay,
            insulation_environment="vacuum chamber at about 1 Pa", flow_mode="pulse", pulse_period_s=period,
            duty_cycle=float(r.duty_cycle_pct) / 100,
            P_in_kPa=550, P_in_basis="time average at the test-section inlet (Table 1)",
            P_out_basis="exit pressure history" if t != "F28" else "not published",
            inlet_state="subcooled by a precooler; inlet temperature not reported", G_kg_m2s=r.steady_state_mass_flux_kg_m2_s,
            G_basis="steady state (Table 1)" + ("; history in G_kg_m2s" if t != "F28" else "; no history plotted"),
            Re=r.steady_state_re, Re_basis="steady state (Table 1)", Tw0_published_K=288,
            t_cd_published_s=r.chilldown_time_s, t_cd_published_definition="Table 1: dT/dt of the averaged exit "
            "outer-wall temperature reaching and remaining near 0 K/s",
            time_origin="figure time axis (presumably valve-open command; valve phase not stated)",
            digitization_method="raster digitization (RGB colour mask, per-column envelope midpoint), 0.1 s grid; "
                                "flag columns mark interpolated and axis-censored points",
            wall_T_uncertainty="+-1.5 K outside the knees (instrument +-2-3 K); knee and step timing +-0.1 s",
            role_in_paper="not used", paper_bc="database only: pulse flow" + (" and coated tube" if lay else "")
            + ", outside the blind protocol",
            derived_fields="duty_cycle (Table 1 %); Tsat_ref_K (CoolProp, by the digitizer)",
            notes=f"valve on {period * r.duty_cycle_pct / 100:g} s, off {period * (1 - r.duty_cycle_pct / 100):g} s "
                  f"per period; database t_cd (Tsat_ref + 10 K) {cd.loc[t, 't_cd_Tsat_plus10K_s']:g} s, 125 K crossing "
                  f"{cd.loc[t, 'secondary_t_cross_125K_s']:g} s; Table 1 chilldown mass {r.total_chilldown_mass_kg:g} "
                  f"kg; figure end-of-chilldown dot {cd.loc[t, 'figure_end_dot_t_s']:g} s / "
                  f"{cd.loc[t, 'figure_end_dot_m_kg']:g} kg"
                  + ("; Table 1 and the Fig. 4b end dot disagree (neither preferred); Table 1 note d: 'Missing "
                     "time-series mass flow rate data'" if t == "F28" else "")
                  + "; only the exit-station average is plotted; pulse spikes narrower than 0.1 s are in the bin_max "
                    "columns; Fig. 6 caption swaps the F3/F4 labels (Table 1, Fig. 3 caption and end dots followed)"),
            ts, sts)


# ----------------------------------------------------------------------------- Hartwig & Vera 2015, case 6
def build_hv2015():
    F = DATA / "hartwig_vera2015"
    d = readc(F / "HV2015_case6_pulse10on5off_LH2_upflow.csv")
    t2 = readc(F / "hv2015_table2_initial_T.csv").set_index("hv_case").loc[6]
    ren = {f"Tw_SD{n}_flag": f"flag_SD{n}" for n in (16, 17, 18, 19)}
    ts = d.rename(columns=ren)
    zr = "distance from the inlet of Sakowski et al. Table 2 (positions from data/grc_lh2_upflow; not in HV2015)"
    pos = {16: ("", "valve body"), 17: (0.371, "SS pipe"), 18: (1.286, "SS pipe"), 19: (2.064, "Pyrex sight glass")}
    sts = []
    for n, (z, w) in pos.items():
        sts.append(wall(f"SD{n}", f"Tw_SD{n}_K", z, "unspecified", f"outer surface, {w}", "silicon skin diode",
                        "+-1.5 K, +-0.2 s (digitization, 1.14 K/px)", zr if z != "" else ""))
        sts.append(wall(f"SD{n}", f"flag_SD{n}", "", "", "", "flag: 0 curve pixels within 3 columns; 2 interpolated; 3 "
                        "off-scale above 300 K; -1 outside the plotted span", "", "", quantity="digitization_flag"))
    add_test(dict(
        test_id="hv2015_case6", source_set="hartwig_vera2015", citation_keys="hartwig2015vera",
        source_figures_tables="Fig. 7a; Tables 1-2 (case 6)", fluid="Hydrogen", gravity_g0=1, orientation="vertical",
        flow_direction="upflow", line_length_m=2.29, ID_m=0.01021, OD_m=0.0127, wall_thickness_m=0.001245,
        wall_material="304 stainless steel", insulation_environment="vacuum chamber at 1.33e-7 kPa, cryoshroud at 250 K",
        flow_mode="pulse", pulse_period_s=15.0, duty_cycle=0.667, supply_pressure_kPa=206.84,
        P_in_basis="not published (tank 206.84 kPa, He-pressurized; liquid saturation pressure 103.42 kPa)",
        P_out_basis="not published (exit valve open)", inlet_state="tank liquid conditioned to Psat 103.42 kPa "
        "(20.3 K), pressurized with He to 206.84 kPa; line-inlet temperature not measured", mdot_kg_s=0.00833,
        mdot_basis="nominal GFSSP input (Table 1, 0.50 kg/min); not a measured flow", G_basis="",
        time_origin="HV2015 figure axis (probably t_GRC = t_HV + 1.40 s, as fitted for cases 2 and 5; unverified for "
                    "case 6)",
        digitization_method="raster digitization of the embedded lossless PNG (CIELAB colour separation, per-column "
                            "envelope midpoint), 0.2 s grid",
        wall_T_uncertainty="+-1.5 K, +-0.2 s; SD17/SD18 overlap on the 25-30 K plateau (flag 2)",
        role_in_paper="not used", paper_bc="database only: pulse flow, outside the blind protocol",
        derived_fields="wall_thickness_m, ID_m (GRC rig, Sakowski Table 2)",
        notes=f"GRC test 9b or 20b (unresolved); inlet valve cycled 10 s on / 5 s off from t = 0 (inferred from the "
              f"SD17 plateaus, not stated); Table 2 initial skin T SD16 {t2.T0_SD16_K:g}, SD17 {t2.T0_SD17_K:g}, SD18 "
              f"{t2.T0_SD18_K:g}, SD19 {t2.T0_SD19_K:g} K (SD18 off-scale above 300 K for 0-5.2 s); database t_cd "
              "(Tsat(103.42 kPa) + 10 K = 30.44 K) SD17 23.24 s (first dip; re-warms in valve-off periods), SD18 "
              "40.18 s; SD16 and SD19 not reached in 100 s; no mdot, P or stream T published"), ts, sts)


# ----------------------------------------------------------------------------- Rame et al. 2014 (GRC 12b, 35b)
def build_rame():
    F = DATA / "grc_lh2_upflow"
    zr = "distance from the inlet of Sakowski et al. Table 2"
    v = readc(F / "rame2014_raw_vertices.csv").drop(columns=["x_pt", "y_pt"])
    write_csv(v, NAT / "grc_lh2_rame2014_vertices.csv")
    common = dict(
        source_set="grc_lh2_rame2014", citation_keys="rame2014", fluid="Hydrogen", gravity_g0=1,
        orientation="vertical", flow_direction="upflow", line_length_m=2.26, ID_m=0.01021, OD_m=0.0127,
        wall_thickness_m=0.001245, wall_material="304 stainless steel",
        insulation_environment="vacuum chamber at 1.33e-7 kPa, cryoshroud at 250 K (GRC rig)",
        P_in_basis="not published", P_out_basis="not published", G_basis="",
        mdot_basis="history in mdot_kg_s: liquid flow meter in the horizontal feed line upstream of the valve "
                   "manifold (not the test-section inlet flow during the transient)",
        time_origin="valve opening (Fig. 3: 'Time valve open 8:28:52.7 am'; Figs. 3 and 5 share the origin)",
        digitization_method="exact PDF vector vertices (Bezier runs sampled), 0.1 s grid; vertices in "
                            "native/grc_lh2_rame2014_vertices.csv",
        wall_T_uncertainty="vertices < 0.05 s, 0.05 K, 0.001 lb/min; deviation inside Bezier runs unknown",
        role_in_paper="not used", derived_fields="wall_thickness_m, ID_m (GRC rig, Sakowski Table 2)")
    d = readc(F / "rame2014_test12b_mdot.csv").rename(columns={"mass_cum_kg": "m_consumed_kg",
                                                              "T_SD23_K": "Tf_SD23_K"})
    sts = [wall("", "mdot_kg_s", "", "Fig. 5b", "", "liquid flow meter, horizontal feed line", "", "",
                quantity="mass_flow"),
           wall("", "mdot_fig3_kg_s", "", "Fig. 3 (same record)", "", "liquid flow meter", "", "", quantity="mass_flow"),
           wall("", "m_consumed_kg", "", "Fig. 5a", "", "cumulative mass", "", "", quantity="mass_consumed"),
           wall("SD17", "Tw_SD17_K", 0.371, "unspecified", "outer wall, stainless pipe", "silicon skin diode",
                "Fig. 3 curve heavily simplified (4 Bezier segments carry the knees): not for scoring", zr),
           wall("SD18", "Tw_SD18_K", 1.286, "unspecified", "outer wall, stainless pipe", "silicon skin diode",
                "Fig. 3 curve heavily simplified: not for scoring", zr),
           wall("SD23", "Tf_SD23_K", "", "stream probe in a T-fitting just downstream of the sight glass", "fluid",
                "silicon diode", "", "", quantity="fluid_T")]
    add_test(dict(common, test_id="grc_lh2_rame2014_12b", source_figures_tables="Figs. 3, 5a, 5b",
                  supply_pressure_kPa=276, inlet_state="tank 276 kPa, initial Psat 207 kPa, Tsat 22.9 K (Ellis et al. "
                  "2027 Table 1 for 12b; not in Rame et al.); medium flow, continuous ('trickle')",
                  citation_keys="rame2014;ellis2027",
                  paper_bc="not used as a test; the measured mass flow history is the boundary-condition sensitivity "
                           "for GRC-H2 test 12b named in the blind-set-2 protocol",
                  notes="TEST IDENTITY UNRESOLVED: Rame's 'test 12b' (Fig. 5) and the Fig. 3 trickle are one record, "
                        "but its SD17/SD18 do not reproduce Sakowski's 12b (grc_lh2_12b; 13-14 K rms at the best "
                        "shift, knees 4-6 s later) and lie closest to LeClair's 16b (4-6 K rms at +1.1 s); pairing "
                        "this mdot with grc_lh2_12b pairs a measured flow with wall data from a possibly different "
                        "test. Flow plateau 0.0139-0.0144 kg/s (mean 0.01308 kg/s over 0-384.7 s; shut off at 384.7 "
                        "s), consistent with the MED flow at 22.9 K; 2.0 x the value derived from LeClair's Re. "
                        "Early oscillations (0-12 s, up to 0.8 lb/min) as plotted."), d, sts)
    d = readc(F / "rame2014_test35b_pulse.csv").rename(columns={"mass_cum_kg": "m_consumed_kg", "T_SD23_K": "Tf_SD23_K",
                                                               "T_SD15_K": "Tf_SD15_K", "T_SD16_K": "Tw_SD16_K",
                                                               "T_SD19_K": "Tw_SD19_K"})
    sts = [wall("", "mdot_kg_s", "", "Fig. 5b", "", "liquid flow meter, horizontal feed line (signed signal; "
                "negative in off-phases)", "", "", quantity="mass_flow"),
           wall("", "m_consumed_kg", "", "Fig. 5a", "", "cumulative mass", "", "", quantity="mass_consumed"),
           wall("SD15", "Tf_SD15_K", "", "feed line near the LAD, upstream of the valves (reads about 23 K: liquid)",
                "wall of the feed line", "silicon skin diode", "", "", quantity="feed_line_T"),
           wall("SD16", "Tw_SD16_K", "", "valve-2 body", "outer surface, valve body", "silicon skin diode", "", ""),
           wall("SD19", "Tw_SD19_K", 2.064, "unspecified", "outer surface, Pyrex sight glass", "silicon skin diode", "",
                zr),
           wall("SD23", "Tf_SD23_K", "", "stream probe downstream of the sight glass", "fluid", "silicon diode", "",
                "", quantity="fluid_T")]
    add_test(dict(common, test_id="grc_lh2_rame2014_35b", source_figures_tables="Figs. 4, 5a, 5b", flow_mode="pulse",
                  pulse_period_s=6.0, duty_cycle=0.5, inlet_state="medium flow '3-3' pulse (3 s on, 3 s off); tank "
                  "conditions not given in any source", paper_bc="database only: pulse flow, outside the blind "
                  "protocol",
                  notes="no stainless-wall sensor plotted (SD19 on Pyrex, SD16 on a valve body, SD15 on the feed line, "
                        "SD23 the stream); on-phase flow about 1.58 lb/min (0.84 of the trickle plateau); Fig. 4 tag "
                        "'11:53:50' marks the SD23 bottom-out at about 341 s; mass integral of the signed signal "
                        "reproduces Fig. 5a to +0.4 %"), d, sts)


# ============================================================================= scoring specification
SETS2 = {"UF-2017": ("uf2017_lowg", "blind2", "UF-2017 bare, low g"),
         "NBS-LEN": ("nbs_cr91256_len", "blind2", "NBS line shortened, LN2"),
         "NBS9": ("nbs9264_fig09", "blind2", "NBS LH2 7.6 atm, non-uniform T0")}


def tid_of(c):
    ds, cid = c.dataset, c.case_id
    if ds == "UF-2017":
        return f"uf2017_case{int(cid[4:]):02d}"
    if ds == "NBS-LEN":
        return f"nbs_cr91256_fig8_{cid}"
    if ds == "NBS9":
        return "nbs9264_fig09"
    if ds == "UF":
        return f"uf2016_case{int(cid[1:]):02d}"
    if ds == "F2":
        return "hartwig2022_F2"
    if ds == "Darr":
        return f"darr2016_test{cid[1:]}"
    if ds == "KAIST":
        fl, n = cid.split("_case")
        return f"kaist_{fl}_case{int(n):02d}"
    if ds.startswith("NBS"):
        return f"nbs9264_{cid}"
    if ds == "GRC-CH4O2":
        return "grc_ch4o2_T10_LCH4_in"
    if ds.startswith("GRC-H2"):
        return f"grc_lh2_{cid}"
    raise KeyError(c.key)


def data_columns(c, st):
    base, _, pos = st.partition("_")
    ds = c.dataset
    if ds == "UF":
        return ";".join(f"Tw_{st}_{tc}_K" for tc in UF_ST[st][1]), "", ""
    if ds == "UF-2017":
        return ";".join(f"Tw_{st}_TC{n}_K" for n in U17_POS if U17_POS[n][0] == st
                        and f"Tw_{st}_TC{n}_K" in SERIES[tid_of(c)]), "", ""
    if ds == "F2":
        return "Tw_exit_K", "-0.1", ""
    if ds == "GRC-CH4O2":
        return f"Tw_{base}_{pos or 'side'}_K", "", f"timeseries/native/grc_ch4o2_raw_markers.csv|case=20170310_LCH4_in_" \
                                                     f"{base}|series={pos or 'side'}|t=t_s|T=value_K"
    return f"Tw_{st}_K", "", ""


def build_spec(cs):
    rows, tsat_rows = [], []
    from_mod = load_module(META / "scoring" / "score.py", "score")
    win = {t["test_id"]: t.get("lowg_window_end_s", "") for t in TESTS}
    for c in cs:
        tid = tid_of(c)
        ss, role, _ = {**SETS, **SETS2}[c.dataset]
        whole = getattr(c, "whole_station", None)
        if c.dataset == "NBS-LEN":       # scalar chilldown time; model T_sat from the model's local pressure
            rows.append(dict(test_id=tid, scoring_set=ss, paper_dataset=c.dataset, role=role, series="dis",
                             station_id="dis", z_model_m=c.stations["dis"], data_columns="", data_t_offset_s="",
                             flag_column="", tsat_ref_K="", tsat_ref_series="", tsat_ref_model=1, rms_min_T_K="",
                             scored=1, local=0, tcd_scored=1, whole_line=1, tcd_data_s=c.tcd_data, quench_source="",
                             lowg_window_end_s=""))
            continue
        for st, dd in c.data.items():
            base = st.split("_")[0]
            cols, off, qsrc = data_columns(c, st)
            Ts = c.tsat.get(st, c.tsat.get(base))
            if isinstance(Ts, tuple):
                tsat_K, tsat_ser = "", st
                tsat_rows.append(pd.DataFrame({"test_id": tid, "series": st, "t_s": np.asarray(Ts[0], float),
                                               "Tsat_ref_K": np.asarray(Ts[1], float)}))
            else:
                tsat_K, tsat_ser = float(Ts), ""
            scored = st in c.stations
            tcs = bool(scored and st in c.tcd_stations)
            flag = f"flag_{st}" if "flag" in dd else ""
            rows.append(dict(test_id=tid, scoring_set=ss, paper_dataset=c.dataset, role=role, series=st,
                             station_id=base, z_model_m=c.stations[st] if st in c.stations else c.stations[base],
                             data_columns=cols, data_t_offset_s=off, flag_column=flag, tsat_ref_K=tsat_K,
                             tsat_ref_series=tsat_ser, tsat_ref_model=0,
                             rms_min_T_K=c.rms_min_T if c.rms_min_T is not None else "",
                             scored=int(scored), local=int(bool(c.score_local and scored)), tcd_scored=int(tcs),
                             whole_line=int(st == whole if whole else tcs), tcd_data_s="", quench_source=qsrc,
                             lowg_window_end_s=win[tid]))
            # the series the scorer reads must be the series the paper scored
            r = pd.Series(rows[-1]).fillna("")
            r = type("R", (), {k: ("" if v is None else v) for k, v in r.items()})
            got = from_mod.data_series(PKG, r)
            assert np.array_equal(got.t_s.to_numpy(float), dd.t_s.to_numpy(float)), (tid, st)
            assert np.array_equal(got.T_K.to_numpy(float), dd.T_K.to_numpy(float)), (tid, st)
            if flag:
                assert np.array_equal(got["flag"].to_numpy(float), dd["flag"].to_numpy(float)), (tid, st)
            if st in c.qdata:
                tq, Tq = from_mod.quench_series(PKG, r, None, None)
                t0, T0 = S._clean(*c.qdata[st])
                assert np.array_equal(tq, t0) and np.array_equal(Tq, T0), (tid, st)
    spec = pd.DataFrame(rows)
    write_csv(spec, PKG / "scoring" / "score_spec.csv")
    tsr = pd.concat(tsat_rows, ignore_index=True)
    for tid, g in tsr.groupby("test_id", sort=False):
        write_csv(g.drop(columns="test_id"), PKG / "scoring" / "tsat_ref" / f"{tid}.csv")
    return spec


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ============================================================================= baselines
# Where the simulated histories come from (set on the command line, see main()). Default: the OpenFLUME 0.5.2 runs of
# the paper in results_v052/ (the tag indexes the paper's analysis reads), and blind set 2 from its tag. --pins takes
# a CSV (model, test_id, run_hash) to export other stored runs.
BASE = dict(results=os.environ["OFCHILL_RESULTS"], res="devH", pins="", blind2_tag="blind2",
            blind2_res="dev")


def _index(tag):
    p = ROOT / BASE["results"] / tag / "index.json"
    return json.loads(p.read_text()) if p.exists() else {}


def load_stored(h):
    cache = ROOT / BASE["results"] / "_cache"
    meta = json.loads((cache / f"{h}.json").read_text())
    npz = cache / f"{h}.npz"
    return meta, (dict(np.load(npz)) if npz.exists() else None)


def export_runs(tag, cases, hash_of, out, extra=None, runs_file="runs.csv"):
    """write baselines/<tag>/<test_id>.csv and runs.csv; hash_of(case) -> run hash or None; returns {test_id: t_end}"""
    rr, ends = [], {}
    for c in cases:
        tid = tid_of(c)
        h = hash_of(c)
        meta, a = load_stored(h) if h else ({"status": "not run"}, None)
        spec = meta.get("spec", {})
        rr.append(dict(test_id=tid, status=meta.get("status"), N_segments=fnum(spec.get("N")), dt_s=spec.get("dt", ""),
                       model_end_s=fnum(meta.get("t_end")), openflume=meta.get("openflume", ""),
                       results=BASE["results"], run_hash=h or ""))
        if meta.get("status") != "ok" or a is None:
            continue
        d = {"t_s": np.asarray(a["t"], float)}
        for st, z in c.stations.items():
            d[f"Tw_{st}_K"] = S.model_at(a, z)
        if extra:
            d.update(extra(c, a))
        d["mdot_in_kg_s"] = np.asarray(a["mdot_in"], float)
        d["mdot_out_kg_s"] = np.asarray(a["mdot_out"], float)
        write_csv(pd.DataFrame(d), out / f"{tid}.csv")
        ends[tid] = float(a["t"][-1])
    write_csv(pd.DataFrame(rr), out / runs_file)
    return rr, ends


def build_baselines(cs, cs2):
    pins = None
    if BASE["pins"]:
        pins = readc(ROOT / BASE["pins"])
        pins = {(r.model, r.test_id): r.run_hash for r in pins.itertuples()}
    ends, allruns = {}, {}
    for tag, spec, label in VARIANTS:
        idx = _index(DS.tag_of(spec))
        if pins is not None:
            hash_of = lambda c, tag=tag: pins.get((tag, tid_of(c)))  # noqa: E731
        else:
            hash_of = lambda c, idx=idx: idx.get(DS.run_id(c, BASE["res"]), {}).get("hash")  # noqa: E731
        rr, e = export_runs(tag, cs, hash_of, PKG / "baselines" / tag)
        allruns[tag] = rr
        if tag == "c16f":
            ends.update(e)
    if BASE["blind2_tag"]:            # blind set 2 (c16f only)
        B = blind2()
        idx = _index(BASE["blind2_tag"])

        def tsat_col(c, a):
            if c.dataset != "NBS-LEN":
                return {}
            return {"Tsat_dis_K": B.local_tsat(a, c.stations["dis"], c.fluid)}
        rr, e = export_runs("c16f", cs2, lambda c: idx.get(B.run_id(c, BASE["blind2_res"]), {}).get("hash"),
                            PKG / "baselines" / "c16f", extra=tsat_col, runs_file="runs_blind2.csv")
        allruns["c16f_blind2"] = rr
        ends.update(e)
    return ends, allruns


# ============================================================================= correlation artifacts
CTX = [  # (context id, fluid, orientation, g, wall, P_ref, D, z_max)
    ("N2_lowg", "Nitrogen", None, 0.0, "ss304", 3.0e5, 0.01168, 0.6),
    ("N2_horizontal", "Nitrogen", "horizontal", 9.81, "ss304", 3.4e5, 0.0102, 7.0),
    ("N2_vertical", "Nitrogen", "vertical", 9.81, "ss304", 3.2e5, 0.01168, 0.6),
    ("N2_horizontal_copper", "Nitrogen", "horizontal", 9.81, "copper", 3.4e5, 0.015875, 61.0),
    ("Ar_horizontal", "Argon", "horizontal", 9.81, "ss304", 3.8e5, 0.0102, 7.0),
    ("Ar_vertical", "Argon", "vertical", 9.81, "ss304", 3.8e5, 0.0102, 7.0),
    ("O2_horizontal", "Oxygen", "horizontal", 9.81, "ss304", 8.0e5, 0.0102, 7.0),
    ("O2_vertical", "Oxygen", "vertical", 9.81, "ss304", 8.0e5, 0.0102, 7.0),
    ("CH4_horizontal", "Methane", "horizontal", 9.81, "ss304", 4.5e5, 0.0221, 4.2),
    ("CH4_vertical", "Methane", "vertical", 9.81, "ss304", 4.5e5, 0.0221, 4.2),
    ("H2_horizontal_copper", "Hydrogen", "horizontal", 9.81, "copper", 5.2e5, 0.015875, 61.0),
    ("H2_vertical", "Hydrogen", "vertical", 9.81, "ss304", 2.0e5, 0.01021, 2.3),
]
N_STATES = 1000


def build_correlation(cs):
    from ofchill import closures as CL
    from ofchill.props import fluid_props
    out = PKG / "correlation"
    (out / "fits").mkdir(parents=True, exist_ok=True)
    fluids = ["Nitrogen", "Argon", "Oxygen", "Methane", "Hydrogen"]
    rows = []
    for f in fluids:
        shutil.copy2(ROOT / "ofchill" / "_fits" / f"{f}.json", out / "fits" / f"{f}.json")
        Tc, Pc, M = CL.fluid_crit(f)
        rows.append(dict(fluid=f, Tc_K=Tc, Pc_Pa=Pc, M_g_mol=M))
    write_csv(pd.DataFrame(rows), out / "fluids.csv")
    # beta of every run of the paper (check of contact_beta)
    br = []
    for c in cs:
        cl = DS.get_closure(P.C16, c.ctx)
        br.append(dict(test_id=tid_of(c), fluid=c.fluid, wall=c.ctx.wall, P_ref_Pa=c.ctx.P_ref,
                       iterations=4 if c.ctx.uf_case is not None else 6, beta=cl.params["beta"]))
    write_csv(pd.DataFrame(br), out / "beta_vectors.csv")
    # test vectors from the simulation closure, and the OpenFLUME expressions
    rng = np.random.default_rng(16)
    ref = load_module(out / "c16f.py", "c16f")
    vec, exprs = [], []
    for cid, fluid, ori, g, wall_, Pref, D, zmax in CTX:
        ctx = DS.ClosureCtx("db", fluid, wall_, Pref, D, g, ori)
        cl = DS.get_closure(P.C16, ctx)
        p = cl.params
        fp = fluid_props(fluid)
        fr = ref.Fluid(fluid)
        n = 0
        while n < N_STATES:
            Pp = float(np.exp(rng.uniform(np.log(max(fp.Pmin, 0.6e5)), np.log(min(fp.Pmax, 0.75 * p["Pc"])))))
            Tsat, rl, rv = float(fp.Tsat(Pp)), float(fp.rho_l(Pp)), float(fp.rho_v(Pp))
            G = float(np.exp(rng.uniform(np.log(3.0), np.log(600.0))))
            z = float(rng.uniform(0.0, zmax))
            Tw = float(rng.uniform(Tsat - 3.0, 300.0))
            kind = int(rng.integers(0, 4))
            if kind == 0:
                Tf = float(rng.uniform(Tsat + 0.5, 295.0))
                rho = float(fp.vap("rho", Tf, Pp))
                node = tuple(float(fp.vap(k_, Tf, Pp)) for k_ in ("mu", "k", "cp"))
            elif kind == 3:
                Tf = Tsat - float(rng.uniform(0.1, 5.0))
                rho = rl * 1.001
                node = (float(fp.mu_l(Pp)), float(fp.k_l(Pp)), float(fp.cp_l(Pp)))
            else:
                x = float(rng.uniform(0.0, 1.0)) ** 2
                Tf = Tsat
                rho = 1.0 / (x / rv + (1 - x) / rl)
                node = (float(fp.mu_v(Pp)), float(fp.k_v(Pp)), float(fp.cp_v(Pp)))
            if abs(Tw - Tf) < 0.05:
                continue
            h = float(cl.evaluate({"z": z}, P=Pp, Tw=Tw, Tf=Tf, G=G, D=D, rho=rho, mu=node[0], k=node[1], cp=node[2]))
            q = h * (Tw - Tf)
            _, reg = ref.heat_flux(fr, Pp, Tf, rho, G, Tw, node, D, z, g, ori == "vertical", p["beta"])
            vec.append(dict(context=cid, fluid=fluid, orientation=ori or "none", g_m_s2=g, wall=wall_, D_m=D,
                            beta=p["beta"], z_m=z, P_Pa=Pp, Tf_K=Tf, rho_kg_m3=rho, G_kg_m2s=G, Tw_K=Tw,
                            mu_Pa_s=node[0], k_W_mK=node[1], cp_J_kgK=node[2], h_W_m2K=h, q_W_m2=q, regime=reg))
            n += 1
        e = cl.expression
        exprs.append(dict(context=cid, fluid=fluid, orientation=ori or "none", sha1=hashlib.sha1(e.encode()).hexdigest(),
                          chars=len(e), expression=e, params=cl.correlation(D, math.pi / 4 * D**2, x=0.0)["params"]))
    v = pd.DataFrame(vec)
    write_csv(v, out / "test_vectors.csv")
    # one expression per distinct (fluid, gravity term); the horizontal and low-g expressions are identical
    od = out / "openflume"
    od.mkdir(exist_ok=True)
    seen = {}
    idx = []
    for e in exprs:
        tag = f"c16f_{e['fluid']}_{'vertical' if e['orientation'] == 'vertical' else 'horizontal_or_lowg'}"
        if e["sha1"] in seen:
            assert seen[e["sha1"]] == tag, (seen[e["sha1"]], tag)
            continue
        seen[e["sha1"]] = tag
        params = {k: v_ for k, v_ in e["params"].items()}
        doc = {"model": "custom", "expression": e["expression"], "params": params}
        raw = json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()
        with open(od / f"{tag}.json.gz", "wb") as fh:
            with gzip.GzipFile(filename="", mode="wb", fileobj=fh, mtime=0, compresslevel=9) as gz:
                gz.write(raw)
        idx.append(dict(file=f"{tag}.json.gz", fluid=e["fluid"], gravity_term=e["orientation"] == "vertical",
                        expression_sha1=e["sha1"], expression_chars=e["chars"], example_context=e["context"]))
    write_csv(pd.DataFrame(idx), od / "index.csv")
    return v


# ============================================================================= main
def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="build chilldown-db-package/")
    ap.add_argument("--results", default=BASE["results"], help="results root holding <tag>/index.json and _cache/")
    ap.add_argument("--res", default=BASE["res"], help="run resolution of the paper's runs (run id suffix)")
    ap.add_argument("--pins", default=BASE["pins"],
                    help="CSV (model, test_id, run_hash) of the paper-test runs to export; '' = use the tag indexes")
    ap.add_argument("--blind2-tag", default=BASE["blind2_tag"],
                    help="results tag of the blind-set-2 c16f runs ('' = no blind-set-2 baselines)")
    ap.add_argument("--blind2-res", default=BASE["blind2_res"])
    a = ap.parse_args(argv)
    BASE.update(results=a.results, res=a.res, pins=a.pins, blind2_tag=a.blind2_tag, blind2_res=a.blind2_res)
    if PKG.exists():
        shutil.rmtree(PKG)
    PKG.mkdir()
    shutil.copytree(META, PKG, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    build_nbs()
    build_uf()
    build_f2()
    build_darr()
    build_kaist()
    build_grch2()
    build_ch4o2()
    build_uf17()
    build_nbs_len()
    build_nbs_fig09()
    build_vds()
    build_wanl()
    build_pulse()
    build_hv2015()
    build_rame()
    cs = P.cases()
    cs2 = blind2().all_cases()
    spec = build_spec(cs + cs2)
    ends, _ = build_baselines(cs, cs2)
    # derived station chilldown times of the data (paper rule, whole record) and model end times
    sc = load_module(PKG / "scoring" / "score.py", "score")
    tcd_d = {(r.test_id, r.series): sc.data_tcd(PKG, r) for r in sc.load_spec(PKG).itertuples()}
    cases = pd.DataFrame(TESTS)
    for c in CASE_COLS:
        if c not in cases:
            cases[c] = ""
    cases["paper_model_end_s"] = cases.test_id.map({k: round(v, 6) for k, v in ends.items()}).astype(object).where(cases.test_id.isin(ends), "")
    cases = cases[CASE_COLS].astype(object).where(cases[CASE_COLS].notna(), "")
    write_csv(cases, PKG / "cases.csv")
    stations = pd.DataFrame(STATIONS)
    zmod = {(r.test_id, r.series): r.z_model_m for r in spec.itertuples()}
    scored = {(r.test_id, r.series): ("blind set 2: " if r.role == "blind2" else "")
              + ("t_cd only" if (r.scored and not r.local) else ("yes" if r.scored else "reported"))
              for r in spec.itertuples()}

    def key(r):
        if r.quantity != "wall_T":
            return None
        tid, col = r.test_id, r["column"]
        sp = spec[spec.test_id == tid]
        for s in sp.itertuples():
            if col in s.data_columns.split(";"):
                return s.series
        return None
    ser = stations.apply(key, axis=1)
    stations["scored_in_paper"] = [scored.get((t, s), "no") if s else "no" for t, s in zip(stations.test_id, ser)]
    stations["z_model_m"] = [zmod.get((t, s), "") if s else "" for t, s in zip(stations.test_id, ser)]
    stations["t_cd_Tsat10_data_s"] = [fnum(tcd_d.get((t, s)), 6) if s else "" for t, s in zip(stations.test_id, ser)]
    for c in ST_COLS:
        if c not in stations:
            stations[c] = ""
    write_csv(stations[ST_COLS].astype(object).where(stations[ST_COLS].notna(), ""), PKG / "stations.csv")
    build_correlation(cs)
    # scoring/reference/ is the snapshot in database-meta of the paper's numbers (notes/paper16,
    # results_v052/paper16/stations_c16f.csv, notes/blind_results2_v052/window); regenerate it with the baselines.
    # data dictionary covers every column
    fields = pd.read_csv(PKG / "cases_fields.csv")
    for tab, cols in (("cases.csv", CASE_COLS), ("stations.csv", ST_COLS)):
        miss = set(cols) - set(fields[fields.table == tab].field)
        assert not miss, (tab, miss)
    for d in list(PKG.rglob("__pycache__")):
        shutil.rmtree(d)
    # no images or PDFs
    bad = [f for f in PKG.rglob("*") if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".pdf", ".svg", ".tif")]
    assert not bad, bad
    lines = []
    for f in sorted(PKG.rglob("*")):
        if f.is_file() and f.name != "MANIFEST.sha256":
            lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(PKG).as_posix()}")
    (PKG / "MANIFEST.sha256").write_text("\n".join(lines) + "\n")
    size = sum(f.stat().st_size for f in PKG.rglob("*") if f.is_file())
    print(f"{len(TESTS)} tests, {len(STATIONS)} sensor columns, {len(lines)} files, {size / 1e6:.1f} MB -> {PKG}")


if __name__ == "__main__":
    main()
