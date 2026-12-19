"""Common scoring for the model-development harness (ofchill.devset).

Per station (identical treatment of model and data):
  rms_K     RMS of model - data wall temperature over the data samples inside the model horizon (raster samples
            with flag == 2, i.e. hidden quench bottoms of the KAIST Fig. 4-4 cases, excluded; D6; data samples
            below case.rms_min_T excluded: LH2 sensor floor, 30 K, GRC-H2 and NBS LH2).
  tcd       first time T_wall < T_sat + 10 K (linear interpolation).  T_sat is the case's reference (measured
            local T_sat history where plotted, else T_sat at the boundary pressure); the SAME reference is used
            for model and data (a T_sat history is interpolated on each trace's own time grid).
  outcome   hit (both complete) | miss (data completes, model not within its horizon) | false (model completes
            within the data record, data not) | none.
  tq, knee  quench time and knee (rewet) temperature from `quench_v2` (the improved detector of
            archive/analysis/diag_ch4o2_analysis.py, copied verbatim): window w = max(1 s, 2 x native data sample
            interval); the model is point-sampled on the data's native time stamps first, so both traces are
            analysed at the same resolution; each trace's search ends at its own t_cd + w.

Per data set (and tier):
  rms_mean        mean station RMS over locally scored stations
  tcd_whole_MARE  whole-section t_cd: per case whose t_cd-scored stations all complete in the data, last-station
                  t_cd (max over stations) of model vs data; relative error, capped at 1.0; a model that does not
                  complete counts as 1.0.  Mean over cases.
  tcd_st_MARE     same per station (complete-in-data stations, capped, misses = 1.0)
  tq_MAE_s        quench-time MAE over stations where both quench are detected; tq_MAE_rel = / whole data t_cd
  knee_MAE_K      knee-temperature MAE over the same stations
  misses / false  P1-style counts

Scalar objective (for model selection; 1.0 = at the pre-registered acceptance thresholds A1/P2):
  J_ds   = mean of the available terms { rms_mean / 20 K ,  tcd_MARE / 0.15 }, where tcd_MARE is the
           whole-section value if any case has a whole-section t_cd, else the per-station value; data sets
           scored on t_cd only (NBS LN2) have only the second term.
  J_tier = mean of J_ds over the data sets of the tier (each data set weighs equally, not each case).
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

RMS_REF = 20.0     # K   (pre-registration A1)
TCD_REF = 0.15     # -   (pre-registration P2)
ERR_CAP = 1.0


# ----------------------------------------------------------------------------- primitives
def tsat_on(t, Tsat):
    t = np.asarray(t, float)
    if isinstance(Tsat, tuple):
        return np.interp(t, np.asarray(Tsat[0], float), np.asarray(Tsat[1], float))
    return np.full_like(t, float(Tsat))


def tcd(t, T, Tsat):
    """first time T < Tsat + 10 K (Tsat scalar or (t, Ts) history)."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    dd = T - (tsat_on(t, Tsat) + 10.0)
    i = np.where(dd < 0)[0]
    if len(i) == 0:
        return None
    i = i[0]
    if i == 0:
        return float(t[0])
    return float(t[i - 1] + dd[i - 1] / (dd[i - 1] - dd[i]) * (t[i] - t[i - 1]))


def cross(t, T, th):
    t, T = np.asarray(t, float), np.asarray(T, float)
    i = np.where(T < th)[0]
    if len(i) == 0:
        return None
    i = i[0]
    if i == 0:
        return float(t[0])
    return float(t[i - 1] + (T[i - 1] - th) / (T[i - 1] - T[i]) * (t[i] - t[i - 1]))


def secant_rate(t, T, w, step=None):
    """-dT/dt as centred secant over window w on a uniform grid (step w/4)."""
    step = step or w / 4
    tu = np.arange(t[0] + w / 2, t[-1] - w / 2, step)
    r = (np.interp(tu - w / 2, t, T) - np.interp(tu + w / 2, t, T)) / w
    return tu, np.interp(tu, t, T), r


def quench_v2(t, T, w, t_end_search=None, ratio=2.0):
    """Improved quench detector (verbatim from archive/analysis/diag_ch4o2_analysis.py; see that docstring).
    Returns (t_q, T_knee) or (None, None)."""
    t, T = np.asarray(t, float), np.asarray(T, float)
    if len(t) < 8:
        return None, None
    T0 = float(np.median(T[:3]))
    i_on = np.where(T < T0 - 3.0)[0]
    if not len(i_on):
        return None, None
    t_on = t[max(i_on[0] - 1, 0)]
    tu, Tu, r = secant_rate(t, T, w)
    hi = t_end_search if t_end_search is not None else t[-1]
    T_fin = float(np.median(T[t >= t[-1] - max(10.0, 0.05 * (t[-1] - t[0]))]))
    ok = (tu >= t_on + w) & (tu <= hi + w) & (Tu >= T_fin + 5.0) & (Tu <= T_fin + 0.5 * (T0 - T_fin))
    if ok.sum() < 3:
        return None, None
    k = np.where(ok)[0][np.argmax(r[ok])]
    t_b = tu[k] - w
    if t_b <= t_on:
        return None, None
    r_fb = max((T0 - np.interp(t_b, t, T)) / (t_b - t_on), 0.05)
    drop = float(np.interp(tu[k] - w, t, T) - np.interp(tu[k] + w, t, T))
    if not (r[k] >= ratio * r_fb and drop >= 15.0):
        return None, None
    j = k
    while j > 0 and r[j] > 2 * r_fb:
        j -= 1
    return float(tu[k]), float(Tu[j])


def on_data_grid(tm, Tm, td):
    """model point-sampled at the data's native time stamps (same resolution for both)."""
    m = (td >= tm[0]) & (td <= tm[-1])
    return td[m], np.interp(td[m], tm, Tm)


def model_at(arrs, z):
    wx = arrs["wall_x"]
    W = arrs["wall_T"]
    j = int(np.clip(np.searchsorted(wx, z) - 1, 0, len(wx) - 2))
    f = (z - wx[j]) / (wx[j + 1] - wx[j])
    return (1 - f) * W[j] + f * W[j + 1]


def _clean(t, T):
    t, T = np.asarray(t, float), np.asarray(T, float)
    ok = np.isfinite(t) & np.isfinite(T)
    t, T = t[ok], T[ok]
    o = np.argsort(t, kind="stable")
    t, T = t[o], T[o]
    keep = np.r_[True, np.diff(t) > 1e-9]
    return t[keep], T[keep]


# ----------------------------------------------------------------------------- per case
def score_case(case, arrs) -> list[dict]:
    """case: ofchill.devset.DevCase; arrs: runner arrays (None -> no rows)."""
    rows = []
    if arrs is None:
        return rows
    tm = np.asarray(arrs["t"], float)
    for st, dd in case.data.items():
        base = st.split("_")[0]
        z = case.stations[st] if st in case.stations else case.stations[base]
        scored = st in case.stations           # top/bottom extras (GRC-CH4O2) are reported, not scored
        Tm = model_at(arrs, z)
        td, Td = dd.t_s.to_numpy(float), dd.T_K.to_numpy(float)
        Tsat = case.tsat.get(st, case.tsat.get(base))
        good = np.ones_like(Td, bool) if "flag" not in dd else (dd["flag"].to_numpy() != 2)
        m = (td >= tm[0] - 1e-9) & (td <= tm[-1] + 1e-9) & good & np.isfinite(Td)
        Tmin = getattr(case, "rms_min_T", None)
        if Tmin is not None:          # sensor floor (LH2): readings below Tmin are not scored
            m &= Td >= Tmin
        rms = float(np.sqrt(np.mean((np.interp(td[m], tm, Tm) - Td[m]) ** 2))) if m.sum() > 5 else np.nan
        bias = float(np.mean(np.interp(td[m], tm, Tm) - Td[m])) if m.sum() > 5 else np.nan
        a_d, a_m = tcd(td, Td, Tsat), tcd(tm, Tm, Tsat)
        t_end_d = float(td[-1])
        if a_d is not None and a_m is not None:
            outcome = "hit"
        elif a_d is not None:
            outcome = "miss"
        elif a_m is not None and a_m <= t_end_d:
            outcome = "false"
        else:
            outcome = "none"
        # quench / knee: native data series, model on the same stamps, common window
        tq_, Tq_ = case.qdata.get(st, (td, Td))
        tq_, Tq_ = _clean(tq_, Tq_)
        w = max(1.0, 2.0 * float(np.median(np.diff(tq_))))
        qd, kd = quench_v2(tq_, Tq_, w, a_d)
        tg, Tg = on_data_grid(tm, Tm, tq_)
        qm, km = quench_v2(tg, Tg, w, a_m)
        r = dict(dataset=case.dataset, tier=case.tier, case=case.case_id, station=st, z=z, scored=scored,
                 local=bool(case.score_local and scored), tcd_scored=bool(scored and st in case.tcd_stations),
                 rms_K=rms, bias_K=bias, tcd_d=a_d, tcd_m=a_m,
                 tcd_err_s=(a_m - a_d) if (a_d is not None and a_m is not None) else np.nan,
                 tcd_err_rel=(a_m - a_d) / a_d if (a_d and a_m is not None) else np.nan,
                 outcome=outcome, w_q=w, tq_d=qd, tq_m=qm,
                 tq_err_s=(qm - qd) if (qd is not None and qm is not None) else np.nan,
                 Tknee_d=kd, Tknee_m=km,
                 knee_err_K=(km - kd) if (kd is not None and km is not None) else np.nan,
                 t_end_data=t_end_d, t_end_model=float(tm[-1]))
        for k, fn in (case.extra_metrics or {}).items():
            r[k] = fn(st, tm, Tm, td, Td)
        rows.append(r)
    return rows


# ----------------------------------------------------------------------------- aggregates
def _whole(g):
    """per-case whole-section t_cd errors (capped), list of (case, td, tm, err)."""
    out = []
    for case, gc in g[g.tcd_scored].groupby("case"):
        if len(gc) == 0 or not gc.tcd_d.notna().all():
            continue
        td = float(gc.tcd_d.max())
        tm = float(gc.tcd_m.max()) if gc.tcd_m.notna().all() else np.nan
        e = min(abs(tm / td - 1), ERR_CAP) if np.isfinite(tm) else ERR_CAP
        out.append((case, td, tm, e))
    return out


def aggregate(st: pd.DataFrame) -> pd.DataFrame:
    """Per (tier, dataset) summary + objective."""
    rows = []
    for (tier, ds), g in st.groupby(["tier", "dataset"], sort=True):
        g = g[g.scored]
        loc = g[g.local]
        wh = _whole(g)
        tsc = g[g.tcd_scored & g.tcd_d.notna()]
        st_err = [min(abs(r.tcd_err_rel), ERR_CAP) if np.isfinite(r.tcd_err_rel) else ERR_CAP for r in tsc.itertuples()]
        tdw = {c: td for c, td, _, _ in wh}
        q = loc.dropna(subset=["tq_err_s"])
        qrel = [abs(r.tq_err_s) / tdw[r.case] for r in q.itertuples() if r.case in tdw]
        kn = loc.dropna(subset=["knee_err_K"])
        rec = dict(tier=tier, dataset=ds, n_cases=g.case.nunique(), n_local=len(loc), n_tcd=int(g.tcd_scored.sum()),
                   rms_mean=float(loc.rms_K.mean()) if len(loc) else np.nan,
                   bias_mean=float(loc.bias_K.mean()) if len(loc) else np.nan,
                   n_whole=len(wh), tcd_whole_MARE=float(np.mean([e for *_, e in wh])) if wh else np.nan,
                   tcd_whole_bias=float(np.nanmean([tm / td - 1 for _, td, tm, _ in wh])) if wh else np.nan,
                   tcd_st_MARE=float(np.mean(st_err)) if st_err else np.nan,
                   n_q=len(q), tq_MAE_s=float(q.tq_err_s.abs().mean()) if len(q) else np.nan,
                   tq_MAE_rel=float(np.mean(qrel)) if qrel else np.nan,
                   n_q_data=int(loc.tq_d.notna().sum()), n_q_model=int(loc.tq_m.notna().sum()),
                   knee_MAE_K=float(kn.knee_err_K.abs().mean()) if len(kn) else np.nan,
                   misses=int((g[g.tcd_scored].outcome == "miss").sum()),
                   false=int((g[g.tcd_scored].outcome == "false").sum()))
        terms = []
        if np.isfinite(rec["rms_mean"]):
            rec["J_rms"] = rec["rms_mean"] / RMS_REF
            terms.append(rec["J_rms"])
        tc = rec["tcd_whole_MARE"] if np.isfinite(rec["tcd_whole_MARE"]) else rec["tcd_st_MARE"]
        if np.isfinite(tc):
            rec["J_tcd"] = tc / TCD_REF
            terms.append(rec["J_tcd"])
        rec["J"] = float(np.mean(terms)) if terms else np.nan
        rows.append(rec)
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    tiers = []
    for tier, g in df.groupby("tier"):
        tiers.append(dict(tier=tier, dataset=f"TIER {tier}", n_cases=int(g.n_cases.sum()), n_local=int(g.n_local.sum()),
                          n_tcd=int(g.n_tcd.sum()), rms_mean=g.rms_mean.mean(), tcd_whole_MARE=g.tcd_whole_MARE.mean(),
                          tcd_st_MARE=g.tcd_st_MARE.mean(), tq_MAE_s=g.tq_MAE_s.mean(), tq_MAE_rel=g.tq_MAE_rel.mean(),
                          knee_MAE_K=g.knee_MAE_K.mean(), misses=int(g.misses.sum()), false=int(g.false.sum()),
                          J_rms=g.J_rms.mean() if "J_rms" in g else np.nan, J_tcd=g.J_tcd.mean(), J=g.J.mean()))
    return pd.concat([df, pd.DataFrame(tiers)], ignore_index=True)


def fmt(x, nd=2):
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else f"{x:.{nd}f}"
