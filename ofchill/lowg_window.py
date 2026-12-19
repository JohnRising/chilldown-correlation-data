"""End of the low-gravity window of the parabolic-flight tests, from measured data only (notes/lowg_window.md).

After the low-g part of a parabola the aircraft pulls up (about 1.8 g). The horizontal tube flow stratifies and the
bottom wall cools faster than the top. The detector finds the onset of that top/bottom divergence at a station while
the station is still in film boiling:

  S(t) = T_bottom - T_top, each thermocouple smoothed by a centred running mean over SMOOTH_S, S again over
  RATE_SMOOTH_S; r = -dS/dt.
  Film-boiling segment of a station: from SEARCH_FROM_S to QUENCH_GUARD_S before the first time any of its
  thermocouples cools faster than QUENCH_RATE_K_S below QUENCH_BELOW_K. Quench fronts are not uniform around the
  tube even in low g (UF 2016 test 9: bottom 0.8 s before top, inside the window), so divergence during a quench is
  not used.
  Onset (window end at that station): start of the first run in the segment with r >= RATE_ON_K_S that lasts
  MIN_RUN_S (or reaches the segment end), after which S falls by DELTA_K or more to the segment end without
  recovering by more than RECOVER_K (the divergence keeps growing).

The test's window end is the earliest station onset. A test without a detection has none from the detector; its
window end is then set from the source (stated time or acceleration trace; notes/lowg_window.md).

No model output is used anywhere here.
"""
from __future__ import annotations

import io
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

SMOOTH_S = 0.5             # running mean of each thermocouple
RATE_SMOOTH_S = 1.0        # running mean of S before differentiating
SEARCH_FROM_S = 10.0       # Darr 2016: first 5-10 s within +-0.1 g, then +-0.02 g; window 20-23 s long
QUENCH_RATE_K_S = 10.0     # a thermocouple cooling faster than this below QUENCH_BELOW_K is quenching
QUENCH_BELOW_K = 170.0
QUENCH_GUARD_S = 0.5
RATE_ON_K_S = 0.4          # divergence rate -dS/dt that starts a run
MIN_RUN_S = 1.0            # the run must last this long (or reach the end of the film-boiling segment)
DELTA_K = 2.0              # S must fall by this much from the run start to the segment end
RECOVER_K = 0.5            # ... without recovering by more than this

# thermocouple positions. UF 2016: Darr et al. 2016 Fig. 1 (TC1 (TC4) side, TC2 (TC5) bottom, TC3 (TC6) top).
# UF-2017: Chung et al. 2021 (TC1/TC4 top, TC2/TC5 side, TC3/TC6 bottom; data/uf2017_npj/README.md).
UF2016_TC = {"up": dict(top="TC3_K", side="TC1_K", bottom="TC2_K"),
             "dn": dict(top="TC6_K", side="TC4_K", bottom="TC5_K")}
UF2017_TC = {"up": dict(top="Tw_TC1_top_z0149_K", side="Tw_TC2_side_z0149_K", bottom="Tw_TC3_bottom_z0149_K"),
             "dn": dict(top="Tw_TC4_top_z0401_K", side="Tw_TC5_side_z0401_K", bottom="Tw_TC6_bottom_z0401_K")}

# Window ends fixed from the sources where they state or plot it (notes/lowg_window.md)
SOURCE_END = {
    ("UF-2017", "case1"): (17.5, "Chung et al. 2021 text: microgravity 'ended at 17.5 s' (Case 1)"),
    ("UF", "c1"): (19.2, "Darr et al. 2016 Fig. 1a: a_z leaves +-0.02 g at 19.2 s (digitized)"),
    ("UF", "c9"): (19.3, "Darr et al. 2016 Fig. 1b: a_z leaves +-0.02 g at 19.3 s (digitized)"),
}


def _csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(io.StringIO("".join(l for l in path.open() if not l.startswith("#"))))


def smooth(t, y, w=SMOOTH_S):
    """centred running mean over w seconds on the record's own (near-uniform) grid; NaN-aware."""
    t, y = np.asarray(t, float), np.asarray(y, float)
    dt = float(np.median(np.diff(t)))
    n = max(1, int(round(w / dt)))
    k = np.ones(n)
    ok = np.isfinite(y).astype(float)
    num = np.convolve(np.where(ok > 0, y, 0.0), k, mode="same")
    den = np.convolve(ok, k, mode="same")
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den >= 0.6 * n, num / den, np.nan)


@dataclass
class StationResult:
    station: str
    seg_start: float
    seg_end: float
    seg_end_reason: str
    trigger: float | None
    onset: float | None
    S_at_onset: float | None
    S_at_seg_end: float | None


def detect_station(t, top, bottom, others=(), station=""):
    t = np.asarray(t, float)
    Ts = [smooth(t, top), smooth(t, bottom)] + [smooth(t, o) for o in others]
    quench = np.zeros_like(t, bool)
    for T in Ts:
        quench |= (-np.gradient(T, t) > QUENCH_RATE_K_S) & (T < QUENCH_BELOW_K)
    q = np.where(quench)[0]
    if len(q):
        seg_end, why = float(t[q[0]]) - QUENCH_GUARD_S, "quench"
    else:
        seg_end, why = float(t[np.isfinite(Ts[0]) & np.isfinite(Ts[1])][-1]), "record end"
    S = smooth(t, Ts[1] - Ts[0], RATE_SMOOTH_S)
    r = -np.gradient(S, t)
    m = (t >= SEARCH_FROM_S) & (t <= seg_end) & np.isfinite(S)
    idx = np.where(m)[0]
    res = StationResult(station, SEARCH_FROM_S, seg_end, why, None, None, None, None)
    if len(idx) < 5:
        return res
    ts, Ss, rs = t[idx], S[idx], r[idx]
    res.S_at_seg_end = float(Ss[-1])
    on = rs >= RATE_ON_K_S
    i = 0
    while i < len(on):
        if not on[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(on) and on[j + 1]:
            j += 1
        dur = ts[j] - ts[i]
        after = Ss[i:]
        grew = Ss[i] - Ss[-1]
        recov = float(np.max(after - np.minimum.accumulate(after)))
        if (dur >= MIN_RUN_S or j == len(on) - 1) and grew >= DELTA_K and recov <= RECOVER_K:
            res.trigger, res.onset, res.S_at_onset = float(ts[j]), float(ts[i]), float(Ss[i])
            break
        i = j + 1
    return res


def uf2016_stations(case: int):
    d = pd.read_csv(DATA / "uf2016" / f"case{case}.csv")
    out = []
    for st, m in UF2016_TC.items():
        out.append(detect_station(d.t_s, d[m["top"]], d[m["bottom"]], [d[m["side"]]], st))
    return out, float(d.t_s.iloc[-1])


def uf2017_stations(case: int = 1):
    d = _csv(DATA / "uf2017_npj" / "case01_bare_100psig_lowg_fig3a.csv")
    out = []
    for st, m in UF2017_TC.items():
        top = d[m["top"]] if st == "dn" else d["Tw_TC1_filled_K"]        # TC1 is hidden under TC2/TC3 (filled values)
        side = d[m["side"]] if st == "dn" else d["Tw_TC2_filled_K"]
        out.append(detect_station(d.t_s, top, d[m["bottom"]], [side], st))
    return out, float(d.t_s.iloc[-1])


# Lower bounds stated by the source: Darr et al. 2016, "For cases 8 and 10, the test section reached the rewetting
# temperature before the reduced-gravity period ended" -> the window ends after the rewet (quench onset) of the
# last station.
REWET_BEFORE_END = {("UF", "c8"), ("UF", "c10")}


def _rewet_time(res):
    """quench onset of the last station to quench (segment end + guard), None if a station does not quench."""
    if any(s.seg_end_reason != "quench" for s in res):
        return None
    return max(s.seg_end for s in res) + QUENCH_GUARD_S


def window_table() -> pd.DataFrame:
    """one row per low-g test: detector onsets per station, source value, adopted window end and its basis.

    Adopted window end:
      1. the source's own value (stated time or acceleration trace) where there is one;
      2. else the detector onset (earliest station);
      3. else the earliest adopted window end of the same campaign (UF 2016 / UF-2017), raised to a lower bound the
         source states (rewet before the end of low g: the quench onset of the last station).
    """
    rows = []
    for c in range(1, 11):
        r, tend = uf2016_stations(c)
        rows.append(_row("UF", f"c{c}", r, tend))
    r, tend = uf2017_stations(1)
    rows.append(_row("UF-2017", "case1", r, tend))
    for c in (2, 3):
        rows.append(dict(dataset="UF-2017", case=f"case{c}", record_end=float(_csv(
            DATA / "uf2017_npj" / {2: "case02_bare_80psig_lowg_fig5b_TC1.csv",
                                   3: "case03_bare_60psig_lowg_fig5d_TC1.csv"}[c]).t_s.max()),
                         detector=None, source=None, source_basis="", _res=[]))
    d = pd.DataFrame(rows)
    d["t_w"] = np.nan
    d["basis"] = ""
    for i, r in d.iterrows():
        if r.source is not None and np.isfinite(r.source):
            d.loc[i, ["t_w", "basis"]] = [r.source, "source: " + r.source_basis]
        elif r.detector is not None and np.isfinite(r.detector):
            d.loc[i, ["t_w", "basis"]] = [r.detector, "detector (top/bottom divergence onset)"]
    for ds in d.dataset.unique():
        tmin = d[(d.dataset == ds)].t_w.min()
        for i, r in d[(d.dataset == ds) & d.t_w.isna()].iterrows():
            tw, b = tmin, f"no detection, no source value: earliest window end of the {ds} campaign"
            if (ds, r.case) in REWET_BEFORE_END:
                tr = _rewet_time(r._res)
                if tr is not None and tr > tw:
                    tw, b = tr, ("Darr et al. 2016: rewet before the end of low g -> lower bound = quench onset of "
                                 "the last station")
            d.loc[i, ["t_w", "basis"]] = [tw, b]
    return d.drop(columns=["_res"])


def _row(ds, case, res, tend):
    on = [s.onset for s in res if s.onset is not None]
    det = min(on) if on else None
    src = SOURCE_END.get((ds, case))
    row = dict(dataset=ds, case=case, record_end=tend, detector=det)
    for s in res:
        row[f"{s.station}_seg_end"] = s.seg_end
        row[f"{s.station}_seg_end_reason"] = s.seg_end_reason
        row[f"{s.station}_onset"] = s.onset
    row["source"] = src[0] if src else None
    row["source_basis"] = src[1] if src else ""
    row["_res"] = res
    return row


_TW = None


def window_end(dataset: str, case: str) -> float | None:
    """adopted end of the low-g window [s, record clock] of a low-g test; None for tests without one."""
    global _TW
    if _TW is None:
        t = window_table()
        _TW = {(r.dataset, r.case): float(r.t_w) for r in t.itertuples()}
    return _TW.get((dataset, case))


if __name__ == "__main__":
    pd.set_option("display.width", 250)
    t = window_table()
    print(t.drop(columns=["source_basis", "basis"]).to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    print(t[["dataset", "case", "t_w", "basis"]].to_string(index=False))
