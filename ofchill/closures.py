"""Library of closures + registry used by the CLI."""

from __future__ import annotations

from . import expr as E
from .closure import Closure, CustomClosure, NamedClosure, closure, NAMED_MODELS


def dittus_boelter(G, D, mu, k, cp, C=0.023, m=0.8, n=0.4):
    """OpenFLUME dittusBoelterH (v0.3.1): Nu = 3.66 for Re < 2000, C Re^m Pr^n
    for Re >= 4000, linear blend in between; h = Nu k / D."""
    Re = G * D / mu
    nu_t = C * E.maximum(Re, 1e-6) ** m * (cp * mu / k) ** n
    # == 3.66 (Re<2000), nu_t (Re>=4000), linear blend between (single nu_t copy)
    nu = 3.66 + (nu_t - 3.66) * E.clip((Re - 2000.0) / 2000.0, 0.0, 1.0)
    return nu * k / D


@closure(params={"C": 0.023, "m": 0.8, "n": 0.4}, label="db_vapor")
def db_vapor(s):
    """Reproduces the prior agent's PATCHED dispatcher (UF_DB_TWOPHASE=vapor):
    inside the dome Dittus-Boelter at full G with saturated-VAPOUR properties
    at P; outside the dome the shipped DB with the node's own properties."""
    C, m, n = s.param("C"), s.param("m"), s.param("n")
    P = s.P
    h_dome = dittus_boelter(s.G, s.D, s.fp.mu_v(P), s.fp.k_v(P), s.fp.cp_v(P), C, m, n)
    h_single = dittus_boelter(s.G, s.D, s.mu, s.k, s.cp, C, m, n)  # cp only valid outside the dome
    return E.where(s.in_dome(), h_dome, h_single)


@closure(
    params={"C": 0.023, "m": 0.8, "n": 0.4, "yC": 0.1, "yD": 0.4, "yQ": 0.4},
    label="miropolskii_expr",
)
def miropolskii_expr(s):
    """Expression re-implementation of OpenFLUME's named 'miropolskii' (v0.3.1):
    dome -> Miropolskii with sat-vapour/liquid props and x clipped to
    [0.01, 0.99]; single-phase -> DB with node properties.  Used to validate
    the closure compiler end-to-end against the named model."""
    P = s.P
    fp = s.fp
    x = E.clip(s.x_eq(), 0.01, 0.99)
    rl, rv, mug, kg, cpg = fp.rho_l(P), fp.rho_v(P), fp.mu_v(P), fp.k_v(P), fp.cp_v(P)
    Re_g = s.G * s.D / mug
    Pr_g = cpg * mug / kg
    Y = 1 - s.param("yC") * (rl / rv - 1) ** s.param("yD") * (1 - x) ** s.param("yQ")
    nu = s.param("C") * (Re_g * (x + rv / rl * (1 - x))) ** s.param("m") * Pr_g ** s.param("n") * Y
    h_dome = nu * kg / s.D
    h_single = dittus_boelter(s.G, s.D, s.mu, s.k, s.cp, s.param("C"), s.param("m"), s.param("n"))
    return E.where(s.in_dome(), h_dome, h_single)


@closure(params={"h0": 50.0, "a": 2.0}, label="probe_all")
def probe_all(s):
    """Test closure touching Tw, Tf, P, G, D, rho, mu, k and the fits (never
    cp/quality, so it is valid in every phase)."""
    return s.param("h0") + s.param("a") * (s.Tw - s.Tf) + 1e-3 * s.G * s.D / s.mu * s.k / s.D + 0.01 * s.rho \
        + 1e-4 * (s.P - 1e5) / 1e3 + 10 * s.fp.vap("k", 0.5 * (s.Tw + s.fp.Tsat(s.P)), s.P) / s.k


@closure(params={"h_film": 150.0, "h_nb": 5000.0, "dT_rewet": 40.0, "width": 0.0}, label="boil_demo")
def boil_demo(s):
    """Toy boiling curve for solver probing (NOT a physical model):
    h = h_film for Tw - Tsat > dT_rewet + width/2, h_nb below dT_rewet - width/2,
    smoothstep in between (width = 0 -> a sharp step, 33x jump)."""
    dT = s.Tw - s.fp.Tsat(s.P)
    w = s.param("width")
    f = E.smoothstep(s.param("dT_rewet") - 0.5 * w, s.param("dT_rewet") + 0.5 * w, dT)
    return s.param("h_nb") + (s.param("h_film") - s.param("h_nb")) * f


REGISTRY: dict[str, Closure] = {
    "boil_demo": boil_demo,
    "miropolskii": NamedClosure("miropolskii"),
    "dittusBoelter": NamedClosure("dittusBoelter"),
    "db_vapor": db_vapor,
    "miropolskii_expr": miropolskii_expr,
}


def get_closure(name: str, **params) -> Closure:
    if name in NAMED_MODELS:
        return NamedClosure(name, extra=params)
    c = REGISTRY[name]
    if params and isinstance(c, CustomClosure):
        c = c.with_params(**params)
    return c


# =============================================================================
# Phase 2: parametric unified boiling-curve closure
# =============================================================================
import json as _json  # noqa: E402
import math as _math  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

from .closure import CustomClosure as _CC  # noqa: E402

_FB_CONST_FILE = _Path(__file__).resolve().parent / "fb_constants.json"
N2_TC = 126.192  # K   (CoolProp Nitrogen)
N2_PC = 3.3958e6  # Pa
N2_M = 28.0134  # g/mol
FB_OPTIONS = ("pe_l", "renewal_l", "renewal_v", "darr2016", "bromley", "pe_lz")
TMFB_OPTIONS = ("const", "contact_Tc", "contact_Tl", "Thn_plus", "R5")
NB_OPTIONS = ("power", "cooper", "cooper_add")
CHF_OPTIONS = ("const", "katto")


def fb_constants() -> dict:
    """A-priori film-boiling constants (ofchill/fit_fb.py -> fb_constants.json)."""
    if _FB_CONST_FILE.exists():
        return _json.loads(_FB_CONST_FILE.read_text())
    return {}


def _default_fb_params(fb: str, props: str) -> dict:
    c = fb_constants()
    if fb == "pe_l":
        e = c.get(f"pe_l_{props}", {"C": 7.78 if props == "film" else 12.93, "n": 0.345 if props == "film" else 0.293})
        return {"C_fb": e["C"], "n_fb": e["n"]}
    if fb in ("renewal_l", "renewal_v", "bromley"):
        dflt = {"renewal_l": 2.65, "renewal_v": 0.226, "bromley": 1.89}[fb]
        return {"C_fb": c.get(f"{fb}_{props}", {"C": dflt})["C"]}
    if fb == "darr2016":
        return {"C_fb": 1.0}  # published constants (x 1.19 fits the energy-consistent h)
    if fb == "pe_lz":  # CLOSURE_SPEC §10 (developing Leveque layer, saturating at Lambda)
        return {"C_fb": 15.8, "Lam": 0.101, "x_ul_max": 0.9}
    raise ValueError(fb)


def ss304_effusivity(T: float, rho: float = 8027.0) -> float:
    """sqrt(k rho cp) of 304SS from the NIST cryogenic fits (as in the solver presets)."""
    x = _math.log10(T)
    pk = [-1.4087, 1.3982, 0.2543, -0.626, 0.2334, 0.4256, -0.4658, 0.165, -0.0199]
    pc = [22.0061, -127.5528, 303.647, -381.0098, 274.0328, -112.9212, 24.7593, -2.239153, 0]
    k = 10 ** sum(c * x**i for i, c in enumerate(pk))
    cp = 10 ** sum(c * x**i for i, c in enumerate(pc))
    return _math.sqrt(k * rho * cp)


def contact_beta(P_mean: float, T_wall: float = 130.0, fluid: str = "Nitrogen") -> float:
    """beta = e_l / e_w with e = sqrt(k rho cp): sat. liquid at P_mean, 304SS at T_wall."""
    import CoolProp.CoolProp as CP

    e_l = _math.sqrt(CP.PropsSI("L", "P", P_mean, "Q", 0, fluid) * CP.PropsSI("D", "P", P_mean, "Q", 0, fluid)
                     * CP.PropsSI("C", "P", P_mean, "Q", 0, fluid))
    return e_l / ss304_effusivity(T_wall)


pi_ = _math.pi


def make_boiling_closure(
    fb: str = "pe_l",
    props: str = "sat",
    tmfb: str = "const",
    nb: str = "power",
    gravity: bool | str = False,
    vapor_film: bool = False,
    chf: str = "const",
    label: str | None = None,
    fluid: str = "Nitrogen",
    strat: bool = False,
    no_dbx: bool = False,
    **params,
) -> _CC:
    """Unified, q-continuous boiling curve as ONE custom expression.

    Structural (Python) options -> expression shape:
      fb    film-boiling law  'pe_l' | 'renewal_l' | 'renewal_v' | 'darr2016' | 'bromley'
      props vapour props for fb: 'sat' (sat. vapour at P; small expression) | 'film' ((Tw+Tsat)/2 fits)
      tmfb  rewet temperature 'const' (T_MFB) | 'contact_Tc' (Tc + beta (Tc - Tf)) | 'Thn_plus' (Lienhard T_hn(Tsat) + dThn)
      nb    'power' q = q_CHF (dT/dT_CHF)^2.5 | 'cooper' (Cooper 1984 pool NB, h-form; dT_CHF where q = q_CHF)
      gravity  add a Bromley natural-convection film term, cube-sum (h_f^3 + h_b^3)^(1/3), param g [m/s^2]:
               True/'horizontal': horizontal tube, h_b = 0.62 [k^3 rho (rl-rv) g h_fg'/(D mu dT)]^1/4
               'vertical': vertical wall (vapour film rises along the wall), 0.943 [...]^1/4 with the
               length L = max(z, D) instead of D (z = distance from the tube inlet)
      fluid  'Nitrogen' | 'Hydrogen' | 'Oxygen' (property fits; Tc, Pc, M defaults from CoolProp)
      strat  (needs gravity='horizontal') 1-g stratification: only the wetted bottom fraction f_w of the
             perimeter is in film boiling.  eps_l = 1 - alpha_Zivi(x), f_w = delta/pi with Biberg's (1999)
             wetted half-angle delta(eps_l); blended to full wetting by the superficial-liquid Froude number
             Fr = G(1-x)/(rho_l sqrt(g D)): f = s + (1-s) f_w, s = Fr^2/(1+Fr^2).  No fitted constant.
      no_dbx drop the vapour-DB(G x) floor in two-phase nodes (HEM forces that heat into evaporation;
             physically it superheats the vapour) - the film law then applies up to x_dry
      vapor_film  superheated-vapour nodes use max(DB vapour, film law if Tw > T_MFB) (default: DB vapour only)
      chf   'const' (q_CHF param) | 'katto' (Katto-Ohno 1984, sat. inlet, L = max(z, z_min); q_CHF >= q_MFB)
      tmfb 'contact_Tl': CLOSURE_SPEC form Tc + beta (Tc - min(Tf, Tsat))
      nb   'cooper_add': CLOSURE_SPEC form q = h_DBl dT + (A dT)^3, dT_CHF from the cubic (Cardano)
      Nu_floor (param, default 0): h_film >= Nu_floor k_v/D (CLOSURE_SPEC: 4.36)
    Numeric params (correlation.params; override by keyword): C_fb, n_fb, T_MFB, beta, dThn, Tc,
      dT_CHF, q_CHF, m, x_dry, g, Pc, M, z (axial position, set per conductor by the builder).

    Regimes (dT = Tw - Tsat(P), all fluxes on the Tsat basis, h = q / (Tw - Tf)):
      vapour node (rho < rho_v(P)):  h = DB(G, node mu, k, cp)
      otherwise (two-phase / subcooled liquid; x = x_eq from rho):
        h_FB(Tw)  = max(h_film(Tw) * (1 - smoothstep(x_dry, 1, x)), DB(G x, sat-vapour props))
        Tw >= T_MFB*:          q = h_FB(Tw) dT
        T_CHF < Tw < T_MFB*:   q = q_MFB + (q_CHF - q_MFB) theta^m,  q_MFB = h_FB(T_MFB*) (T_MFB* - Tsat)
        Tw <= T_CHF:           q = max(q_NB(dT), DB(G (1-x), sat-liquid props) (Tw - Tf))
        dT <= 0.01 K:          h = DB liquid
      T_CHF = min(Tsat + dT_CHF, T_MFB - 2 K (1 K for katto)); dT_CHF = param (power), q_CHF^0.33/A (cooper),
      cubic root (cooper_add).  (T_MFB* below = T_MFB.)
    q is continuous at T_MFB* and at T_CHF by construction (h therefore too).
    """
    if (fb not in FB_OPTIONS or tmfb not in TMFB_OPTIONS or nb not in NB_OPTIONS or props not in ("sat", "film")
            or chf not in CHF_OPTIONS):
        raise ValueError((fb, props, tmfb, nb, chf))
    if gravity is True:
        gravity = "horizontal"
    if gravity not in (False, "horizontal", "vertical"):
        raise ValueError(gravity)
    Tc0, Pc0, M0 = fluid_crit(fluid)
    p = {"T_MFB": 134.0, "beta": 0.09, "dThn": 18.8, "Tc": Tc0, "dT_CHF": 24.0, "q_CHF": 1.0e5, "m": 0.5,
         "x_dry": 0.95, "Pc": Pc0, "M": M0}
    p.update(_default_fb_params(fb, props))
    if fb in ("darr2016", "pe_lz") or chf == "katto" or gravity == "vertical":
        p["z"] = 0.0
    if chf == "katto":
        p["z_min"] = 2 * 0.01168
    if gravity:
        p["g"] = 0.0
    if tmfb == "R5":
        p["e_hn"] = 0.122
    p.update(params)

    def fn(s):
        fp, P, Tw, Tf, G, D = s.fp, s.P, s.Tw, s.Tf, s.G, s.D
        par = s.param
        Tsat = fp.Tsat(P)
        rl, rv = fp.rho_l(P), fp.rho_v(P)
        hfg = fp.h_fg(P)
        x = s.x_eq()
        mug, kg, cpg = fp.mu_v(P), fp.k_v(P), fp.cp_v(P)

        def h_film(Twx):
            dT = E.maximum(Twx - Tsat, 0.5)
            if props == "film":
                Tfi = 0.5 * (Twx + Tsat)
                kv, rhov, cpv, muv = fp.vap("k", Tfi, P), fp.vap("rho", Tfi, P), fp.vap("cp", Tfi, P), mug
            else:
                kv, rhov, cpv, muv = kg, rv, cpg, mug
            ul = G / rl
            C = par("C_fb")
            if fb == "pe_lz":
                # h = C k^(2/3) (u_l rho cp)^(1/3) D^(-1/3) (1/z + 1/Lam)^(1/3), u_l = G (1 - x)/rho_l
                ulx = G * (1 - E.clip(x, 0.0, par("x_ul_max"))) / rl
                zz = E.maximum(par("z"), D)
                h = C * kv ** (2.0 / 3.0) * (ulx * rhov * cpv) ** (1.0 / 3.0) * D ** (-1.0 / 3.0) \
                    * (1.0 / zz + 1.0 / par("Lam")) ** (1.0 / 3.0)
            elif fb == "pe_l":
                n_ = par("n_fb")
                h = C * kv ** (1 - n_) * (ul * D * rhov * cpv) ** n_ / D  # == C kv/D Pe^n, kv once
            elif fb == "renewal_l":
                h = C * E.sqrt(kv * rhov * cpv * ul / D)
            elif fb == "renewal_v":
                h = C * E.sqrt(kv * cpv * G / D)
            elif fb == "bromley":
                h = C * E.sqrt(kv * rhov * (hfg + 0.5 * cpv * dT) * ul / (D * dT))
            else:  # darr2016 low-g (Darr et al. 2016 eqs 1-4; c7 = 0), sat. props, L = z
                L = par("z")
                xc = E.clip(x, 0.0, 0.99)
                Re_v = G * D / mug
                Pr_v = cpg * mug / kg
                htc = 0.150 * (1 + (D / (L + 0.1 * D)) ** 0.7) * (1 - xc) ** (-0.76) * Re_v**0.52 * Pr_v**0.4 * kg / D
                We = G * G * D / (rl * fp.sigma(P))
                Ja = fp.cp_l(P) * dT / hfg
                hdw = 5e-6 * fp.k_l(P) / D * E.exp(-0.10 * L / D) * We**2.0 / Ja
                h = C * (htc + hdw)
            if "Nu_floor" in p:
                h = E.maximum(h, par("Nu_floor") * kv / D)
            if gravity:
                cg, Lg = (0.62, D) if gravity == "horizontal" else (0.943, E.maximum(par("z"), D))
                hb = cg * (kv**3 * rhov * (rl - rhov) * par("g") * (hfg + 0.4 * cpv * dT) / (Lg * muv * dT)) ** 0.25
                h = (h**3 + hb**3) ** (1.0 / 3.0)
            return h

        h_dbv = dittus_boelter(G * x, D, mug, kg, cpg)
        if "dbx_scale" in p:   # opt-in (development diagnostics): scale the two-phase vapour-DB(G x) floor
            h_dbv = h_dbv * par("dbx_scale")
        taper = 1 - E.smoothstep(par("x_dry"), 1.0, x)
        if strat:
            if gravity != "horizontal":
                raise ValueError("strat needs gravity='horizontal'")
            xz = E.clip(x, 1e-6, 1.0)
            alpha = 1.0 / (1.0 + (1.0 - xz) / xz * (rv / rl) ** (2.0 / 3.0))
            el = E.clip(1.0 - alpha, 0.0, 1.0)
            delta = pi_ * el + (1.5 * pi_) ** (1.0 / 3.0) * (1.0 - 2.0 * el + el ** (1.0 / 3.0) - (1.0 - el) ** (1.0 / 3.0))
            fw = E.clip(delta / pi_, 0.0, 1.0)
            Fr = G * (1.0 - E.clip(x, 0.0, 1.0)) / (rl * E.sqrt(E.maximum(par("g"), 1e-9) * D))
            sF = Fr * Fr / (1.0 + Fr * Fr)
            fwet = sF + (1.0 - sF) * fw
        else:
            fwet = 1.0

        def h_FB(Twx):
            hf = h_film(Twx) * taper * fwet
            return hf if no_dbx else E.maximum(hf, h_dbv)

        # rewet / CHF temperatures
        if tmfb == "const":
            Tm = par("T_MFB")
        elif tmfb == "contact_Tc":
            Tm = par("Tc") + par("beta") * (par("Tc") - Tf)
        elif tmfb == "contact_Tl":
            Tm = par("Tc") + par("beta") * (par("Tc") - E.minimum(Tf, Tsat))
        elif tmfb == "R5":  # CLOSURE_SPEC §11: T* = T_hn(Lienhard) + e Tc ; T_MFB = T* + beta (T* - T_l)
            Trs = Tsat / par("Tc")
            Tstar = par("Tc") * (0.905 + 0.095 * Trs**8) + par("e_hn") * par("Tc")
            Tm = Tstar + par("beta") * (Tstar - E.minimum(Tf, Tsat))
        else:
            Tr = Tsat / par("Tc")
            Tm = par("Tc") * (0.905 + 0.095 * Tr**8) + par("dThn")
        dTw = Tw - Tsat
        rl_mu, kl, cpl = fp.mu_l(P), fp.k_l(P), fp.cp_l(P)
        h_dbl = dittus_boelter(G * (1 - x), D, rl_mu, kl, cpl)
        dTf = Tw - Tf
        if chf == "const":
            qchf = par("q_CHF")
        else:  # Katto-Ohno (1984), R < 0.15 branch, saturated inlet, heated length L
            L = E.maximum(par("z"), par("z_min"))
            Gc = E.maximum(G, 5.0)
            R = rv / rl
            l_ = L / D
            W = fp.sigma(P) * rl / (Gc * Gc * L)
            CK = E.clip(0.25 + 0.0009 * (l_ - 50.0), 0.25, 0.34)
            q1 = CK * W**0.043 / l_
            q2 = 0.10 * R**0.133 * W ** (1.0 / 3.0) / (1 + 0.0031 * l_)
            q3 = 0.098 * R**0.133 * W**0.433 * l_**0.27 / (1 + 0.0031 * l_)
            qchf = Gc * hfg * E.where(q1 < q2, q1, E.minimum(q2, q3))
        pr = P / par("Pc")
        A = 55.0 * pr**0.12 * (-E.log(pr) / _math.log(10.0)) ** (-0.55) * par("M") ** (-0.5)
        dTp = E.clip(dTw, 0.0, 1e3)
        if nb == "power":
            dTchf = par("dT_CHF")
            q_nb = qchf * (dTp / dTchf) ** 2.5
        elif nb == "cooper":
            dTchf = qchf**0.33 / A
            q_nb = A ** (1 / 0.33) * dTp ** (1 / 0.33)
        else:  # cooper_add: q = h_DBl dT + (A dT)^3 ; dT_CHF = real root of A^3 dT^3 + h dT - q_CHF (Cardano)
            A3 = A * A * A
            a_ = 0.5 * qchf / A3
            sq = E.sqrt(a_ * a_ + (h_dbl / (3.0 * A3)) ** 3)
            dTchf = (a_ + sq) ** (1.0 / 3.0) - E.maximum(sq - a_, 0.0) ** (1.0 / 3.0)
            q_nb = h_dbl * dTp + (A * dTp) ** 3
        # ordering guard T_CHF <= T_MFB - gap applied to T_CHF (keeps the large T_CHF expression out of
        # every T_MFB occurrence; T_MFB itself is never modified)
        Tchf = E.minimum(Tsat + dTchf, Tm - (1.0 if chf == "katto" else 2.0))
        q_mfb = h_FB(Tm) * (Tm - Tsat)
        theta = E.clip((Tm - Tw) / (Tm - Tchf), 0.0, 1.0)
        thm = theta ** par("m")
        q_tr = qchf * thm + q_mfb * (1 - thm)  # == q_MFB + (q_CHF - q_MFB) theta^m
        q = E.where(Tw >= Tm, h_FB(Tw) * dTw, E.where(Tw > Tchf, q_tr, q_nb))
        h_two = E.where(dTw > 0.01, q / E.maximum(dTf, 0.01), h_dbl)
        # superheated vapour node (no liquid): single-phase DB with the node's own props
        h_vap = dittus_boelter(G, D, s.mu, s.k, s.cp)
        if "vap_scale" in p:   # opt-in (development diagnostics): scale the superheated-vapour DB
            h_vap = h_vap * par("vap_scale")
        if vapor_film:
            h_vap = E.maximum(h_vap, E.where(Tw > Tm, h_film(Tw), 0.0))
        is_vap = s.rho < rv * (1 - 2e-4)
        return E.where(is_vap, h_vap, h_two)

    lab = label or f"{fb}-{props}_{tmfb}_{nb}" + ("_g" if gravity else "")
    return _CC(fn, p, fluid, lab)


def fluid_crit(fluid: str) -> tuple[float, float, float]:
    """(Tc [K], Pc [Pa], M [kg/kmol]) from CoolProp."""
    if fluid == "Nitrogen":
        return N2_TC, N2_PC, N2_M
    import CoolProp.CoolProp as CP

    return CP.PropsSI("Tcrit", fluid), CP.PropsSI("pcrit", fluid), 1e3 * CP.PropsSI("molar_mass", fluid)


def copper_effusivity(T: float, rho: float = 8960.0, rrr: int = 100) -> float:
    """sqrt(k rho cp) of OFHC copper, NIST fits (k: RRR 100 rational form; cp: log-poly), as the
    OpenFLUME 'ofhc-copper' preset."""
    a = [2.2154, -0.47461, -0.88068, 0.13871, 0.29505, -0.02043, -0.04831, 0.001281, 0.003207]
    t = T
    num = a[0] + a[2] * t**0.5 + a[4] * t + a[6] * t**1.5 + a[8] * t**2
    den = 1 + a[1] * t**0.5 + a[3] * t + a[5] * t**1.5 + a[7] * t**2
    k = 10 ** (num / den)
    pc = [-1.91844, -0.15973, 8.61013, -18.996, 21.9661, -12.7328, 3.54322, -0.3797, 0]
    x = _math.log10(T)
    cp = 10 ** sum(c * x**i for i, c in enumerate(pc))
    return _math.sqrt(k * rho * cp)


def contact_beta_spec(P: float, fluid: str = "Nitrogen", wall: str = "ss304", T_l: float | None = None) -> tuple[float, float]:
    """CLOSURE_SPEC §2: beta = e_l / e_w(T_MFB), T_MFB = Tc + beta (Tc - T_l), fixed point.
    Returns (beta, T_MFB).  T_l defaults to Tsat(P)."""
    import CoolProp.CoolProp as CP

    Tc = fluid_crit(fluid)[0]
    if T_l is None:
        T_l = CP.PropsSI("T", "P", P, "Q", 0, fluid)
    g = lambda k: CP.PropsSI(k, "P", P, "Q", 0, fluid)  # noqa: E731
    e_l = _math.sqrt(g("L") * g("D") * g("C"))
    ew = ss304_effusivity if wall == "ss304" else copper_effusivity
    Tm = Tc + 0.1 * (Tc - T_l)
    for _ in range(6):
        b = e_l / ew(Tm)
        Tm = Tc + b * (Tc - T_l)
    return b, Tm


# =============================================================================
# Model development (notes/model_development_log.md): reformulated closure family 'spec12*'.
# Separate builder so that make_boiling_closure (spec11 and older variants) is untouched.
# =============================================================================
DIAG: dict | None = None   # set to {} to capture the closure's intermediate terms in NUMERIC evaluation (analysis)


def make_closure12(
    fluid: str = "Nitrogen",
    orientation: str | None = None,
    vprop: str | None = None,
    floor: bool = True,
    grav: str = "bromley",
    gmix: str = "cube",
    strat: str | None = None,
    chf: str = "katto",
    dry: str = "taper",
    film: str = "pe_lz",
    nufloor: bool = True,
    vfloor: bool | str = True,
    label: str | None = None,
    **params,
) -> _CC:
    """spec11 structure (film law pe_lz with film props, Nu floor 4.36, R5 rewet, Cooper-additive NB,
    transition theta^m) with the development options (defaults reproduce spec11's physics):

      vprop   wall-to-vapour convection property-ratio correction of BOTH vapour Dittus-Boelter terms
              (superheated-vapour node at full G with node props, T_b = T_f; two-phase vapour floor DB(G x) with
              sat.-vapour props, T_b = T_sat):  h = h_DB,b (T_w/T_b)^(-n)  (heating, T_w > T_b only)
                None      no correction (spec11)
                'taylor'  n = n_vp0 - n_vp1 / max(z/D, 2), n_vp0 = 0.57, n_vp1 = 1.59 (Taylor 1970 NASA TM X-2145
                          Eq. 5; H2/He/N2, 1 < T_s/T_b < 23, 2 < x/D < 252)
                'const'   n = n_vp0 (set n_vp0 = 0.47 for Petukhov 1970 / Lienhard AHTT Eq. 7.45)
      floor   keep the two-phase vapour floor max(h_film, h_V), h_V = DB(G x, sat. vapour) [x corr.]
      grav    gravity film term (only if orientation and g > 0): 'bromley' (spec11: horizontal cylinder 0.62 / D;
              vertical wall 0.943 / max(z, D)) | 'none' |
              'tall'  as 'bromley' for horizontal tubes; vertical: the interface of a vertical vapour film becomes
                      Helmholtz-unstable a short distance from the leading edge, and Bromley's Eq. (0.62) with
                      lambda_d1/sqrt(3) = 2 pi sqrt(sigma/(g (rho_l - rho_v))) in place of D predicts h on tall
                      vertical plates (Leonard, Sun & Dix 1976, as given by Lienhard AHTT v6 Sec. 9.4) - height-
                      independent, no fitted constant
      gmix    combination of forced film law and gravity term: 'cube' (spec11) | 'max' | 'sum'
      strat   horizontal 1-g stratification (needs orientation 'horizontal', g > 0): film boiling (forced+gravity)
              only on the wetted bottom fraction f of the perimeter, vapour convection h_V on the rest,
              h_FB = f max(h_film, h_V) + (1 - f) h_V   (area-weighted, q additive)
              f = s + (1 - s) f_w,  s = Fr^2/(1 + Fr^2), Fr = G (1 - x)/(rho_l sqrt(g D)) (as spec11s),
              f_w = delta/pi (Biberg 1999 wetted half-angle of a stratified layer of holdup eps_l = 1 - alpha):
                'zivi'     alpha = Zivi (1964)
                'steiner'  alpha = Rouhani-Axelsson drift flux in Steiner's (1993) horizontal-tube form
              None: no stratification (f = 1)
      chf     'katto' (spec11: Katto-Ohno 1984, heated length max(z, z_min))
              'jin'   Jin (2019, KAIST thesis Eq. 12, exponent sign corrected): q = 0.00608 h_fg G (sigma rho_l /
                      (G^2 D))^0.268 - no heated length
              'katto_D' Katto-Ohno with heated length z_min for every node (front-referenced length, sensitivity)
      dry     'taper' (spec11: u_l with x clipped at x_ul_max, h_film x (1 - smoothstep(x_dry, 1, x)))
              'ul'    no clip, no taper: u_l = G (1 - x)/rho_l -> 0 as x -> 1 (the film law vanishes with the
                      liquid flux; the vapour floor takes over)
      film    forced film law (all with film-temperature vapour props and u_l):
              'pe_lz' (spec11) C k^(2/3) (u_l rho cp)^(1/3) D^(-1/3) (1/max(z,D) + 1/Lam)^(1/3), C 15.8, Lam 0.101 m
              'pe_l'  z-independent C k/D Pe_l^(1/3), C = C_pe (8.55, paper Section 3.1 one-constant fit)
              'blr'   Bromley, LeRoy & Robbers (1953) forced flow over a cylinder, constant 2.70 (Lienhard AHTT
                      Eq. 9.42), u = u_l: h = C_blr [k rho (h_fg + 0.4 cp dT) u_l/(D dT)]^(1/2) - no fitted constant
      nufloor laminar floor h_film >= Nu_floor k_vf/D (spec11, 4.36); False drops it (never active, archive/analysis/dev_termdiff.py)
      vfloor  (with vprop) apply the property-ratio correction also to the two-phase vapour floor (default True);
              False: superheated-vapour nodes only
              'dry': only on the dry (non-wetted) part of a stratified horizontal tube (droplet-free vapour
              convection); the wetted / dispersed-flow part keeps the uncorrected floor (droplet-laden vapour, as in
              dispersed-flow film-boiling practice); superheated-vapour nodes corrected
    """
    if orientation not in (None, "horizontal", "vertical") or grav not in ("bromley", "none", "tall") \
            or gmix not in ("cube", "max", "sum") or strat not in (None, "zivi", "steiner") \
            or chf not in ("katto", "jin", "katto_D") or dry not in ("taper", "ul") \
            or vprop not in (None, "taylor", "const") or film not in ("pe_lz", "pe_l", "blr", "darr"):
        raise ValueError((orientation, grav, gmix, strat, chf, dry, vprop, film))
    if strat and orientation != "horizontal":
        strat = None   # stratification only for horizontal tubes (vertical / low-g: full wetting)
    Tc0, Pc0, M0 = fluid_crit(fluid)
    p = {"Tc": Tc0, "Pc": Pc0, "M": M0, "m": 0.5, "beta": 0.09, "e_hn": 0.122,
         "z": 0.0, "z_min": 2 * 0.01168}
    if nufloor:
        p["Nu_floor"] = 4.36
    if film == "pe_lz":
        p.update(C_fb=15.8, Lam=0.101)
    elif film == "pe_l":
        p.update(C_pe=8.55)
    elif film == "darr":
        p.update(C_darr=1.0)
    else:
        p.update(C_blr=2.70)
    if dry == "taper":
        p.update(x_ul_max=0.9, x_dry=0.95)
    if vprop:
        p.update(n_vp0=0.57, n_vp1=(1.59 if vprop == "taylor" else 0.0))
    use_g = orientation is not None and grav != "none"
    if use_g or strat:
        p["g"] = 0.0
    p.update(params)
    if (use_g or strat) and not p["g"] > 0:
        use_g, strat = False, None

    def fn(s):
        fp, P, Tw, Tf, G, D = s.fp, s.P, s.Tw, s.Tf, s.G, s.D
        par = s.param
        Tsat = fp.Tsat(P)
        rl, rv = fp.rho_l(P), fp.rho_v(P)
        hfg = fp.h_fg(P)
        x = s.x_eq()
        mug, kg, cpg = fp.mu_v(P), fp.k_v(P), fp.cp_v(P)
        numeric = not E.is_sym(Tw, P, G)
        dg = DIAG if (numeric and DIAG is not None) else None

        def fT(Tb):
            if not vprop:
                return 1.0
            n = par("n_vp0") - par("n_vp1") / E.maximum(par("z") / D, 2.0) if vprop == "taylor" else par("n_vp0")
            return E.maximum(Tw / Tb, 1.0) ** (-n)

        def h_forced(Twx):
            Tfi = 0.5 * (Twx + Tsat)
            kv, rhov, cpv = fp.vap("k", Tfi, P), fp.vap("rho", Tfi, P), fp.vap("cp", Tfi, P)
            xl = E.clip(x, 0.0, par("x_ul_max")) if dry == "taper" else x
            ulx = G * (1 - xl) / rl
            if film == "pe_lz":
                zz = E.maximum(par("z"), D)
                h = par("C_fb") * kv ** (2.0 / 3.0) * (ulx * rhov * cpv) ** (1.0 / 3.0) * D ** (-1.0 / 3.0) \
                    * (1.0 / zz + 1.0 / par("Lam")) ** (1.0 / 3.0)
            elif film == "pe_l":
                h = par("C_pe") * kv ** (2.0 / 3.0) * (ulx * rhov * cpv) ** (1.0 / 3.0) * D ** (-2.0 / 3.0)
            elif film == "darr":
                # published low-g film-boiling correlation of Darr et al. (2016), Eqs. 1-4 (c7 = 0), saturated
                # properties, L = z; identical to make_boiling_closure fb='darr2016' (ds11 / d119s11), times C_darr
                dTd = E.maximum(Twx - Tsat, 0.5)
                L = par("z")
                xc = E.clip(x, 0.0, 0.99)
                Re_v = G * D / mug
                Pr_v = cpg * mug / kg
                htc = 0.150 * (1 + (D / (L + 0.1 * D)) ** 0.7) * (1 - xc) ** (-0.76) * Re_v**0.52 * Pr_v**0.4 * kg / D
                We = G * G * D / (rl * fp.sigma(P))
                Ja = fp.cp_l(P) * dTd / hfg
                hdw = 5e-6 * fp.k_l(P) / D * E.exp(-0.10 * L / D) * We**2.0 / Ja
                h = par("C_darr") * (htc + hdw)
            else:
                dTf = E.maximum(Twx - Tsat, 0.5)
                h = par("C_blr") * E.sqrt(kv * rhov * (hfg + 0.4 * cpv * dTf) * ulx / (D * dTf))
            return (E.maximum(h, par("Nu_floor") * kv / D) if nufloor else h), kv, rhov, cpv

        def h_film(Twx, parts=False):
            hf, kv, rhov, cpv = h_forced(Twx)
            hb = 0.0
            if use_g:
                dT = E.maximum(Twx - Tsat, 0.5)
                if orientation == "horizontal":
                    cg, Lg = 0.62, D
                elif grav == "tall":
                    cg, Lg = 0.62, 2 * pi_ * E.sqrt(fp.sigma(P) / (par("g") * (rl - rhov)))
                else:
                    cg, Lg = 0.943, E.maximum(par("z"), D)
                hb = cg * (kv**3 * rhov * (rl - rhov) * par("g") * (hfg + 0.4 * cpv * dT) / (Lg * mug * dT)) ** 0.25
                if gmix == "cube":
                    h = (hf**3 + hb**3) ** (1.0 / 3.0)
                elif gmix == "max":
                    h = E.maximum(hf, hb)
                else:
                    h = hf + hb
            else:
                h = hf
            if dry == "taper":
                h = h * (1 - E.smoothstep(par("x_dry"), 1.0, x))
            return (h, hf, hb) if parts else h

        h_V0 = dittus_boelter(G * x, D, mug, kg, cpg) if floor else 0.0
        h_V = h_V0 * (fT(Tsat) if vfloor is True else 1.0) if floor else 0.0
        h_Vd = h_V0 * fT(Tsat) if (floor and vfloor == "dry") else h_V     # dry-part vapour convection
        if strat:
            xz = E.clip(x, 1e-6, 1.0)
            if strat == "zivi":
                alpha = 1.0 / (1.0 + (1.0 - xz) / xz * (rv / rl) ** (2.0 / 3.0))
            else:   # Steiner (1993) / Rouhani-Axelsson horizontal drift flux
                Gs = E.maximum(G, 1.0)
                alpha = xz / rv / ((1 + 0.12 * (1 - xz)) * (xz / rv + (1 - xz) / rl)
                                   + 1.18 * (1 - xz) * (par("g") * fp.sigma(P) * (rl - rv)) ** 0.25 / (Gs * rl ** 0.5))
            el = E.clip(1.0 - alpha, 0.0, 1.0)
            delta = pi_ * el + (1.5 * pi_) ** (1.0 / 3.0) * (1.0 - 2.0 * el + el ** (1.0 / 3.0) - (1.0 - el) ** (1.0 / 3.0))
            fw = E.clip(delta / pi_, 0.0, 1.0)
            Fr = G * (1.0 - E.clip(x, 0.0, 1.0)) / (rl * E.sqrt(par("g") * D))
            sF = Fr * Fr / (1.0 + Fr * Fr)
            fwet = sF + (1.0 - sF) * fw
        else:
            fwet = 1.0

        def h_FB(Twx):
            hf = h_film(Twx)
            if not floor:
                return hf * fwet
            if strat:
                return fwet * E.maximum(hf, h_V) + (1.0 - fwet) * h_Vd
            return E.maximum(hf, h_V)

        # rewet R5 (spec11)
        Trs = Tsat / par("Tc")
        Tstar = par("Tc") * (0.905 + 0.095 * Trs**8) + par("e_hn") * par("Tc")
        Tm = Tstar + par("beta") * (Tstar - E.minimum(Tf, Tsat))
        dTw = Tw - Tsat
        h_dbl = dittus_boelter(G * (1 - x), D, fp.mu_l(P), fp.k_l(P), fp.cp_l(P))
        dTf = Tw - Tf
        Gc = E.maximum(G, 5.0)
        if chf == "jin":
            qchf = 0.00608 * hfg * Gc * (fp.sigma(P) * rl / (Gc * Gc * D)) ** 0.268
        else:
            L = E.maximum(par("z"), par("z_min")) if chf == "katto" else par("z_min")
            R = rv / rl
            l_ = L / D
            W = fp.sigma(P) * rl / (Gc * Gc * L)
            CK = E.clip(0.25 + 0.0009 * (l_ - 50.0), 0.25, 0.34)
            q1 = CK * W**0.043 / l_
            q2 = 0.10 * R**0.133 * W ** (1.0 / 3.0) / (1 + 0.0031 * l_)
            q3 = 0.098 * R**0.133 * W**0.433 * l_**0.27 / (1 + 0.0031 * l_)
            qchf = Gc * hfg * E.where(q1 < q2, q1, E.minimum(q2, q3))
        pr = P / par("Pc")
        A = 55.0 * pr**0.12 * (-E.log(pr) / _math.log(10.0)) ** (-0.55) * par("M") ** (-0.5)
        dTp = E.clip(dTw, 0.0, 1e3)
        A3 = A * A * A
        a_ = 0.5 * qchf / A3
        sq = E.sqrt(a_ * a_ + (h_dbl / (3.0 * A3)) ** 3)
        dTchf = (a_ + sq) ** (1.0 / 3.0) - E.maximum(sq - a_, 0.0) ** (1.0 / 3.0)
        q_nb = h_dbl * dTp + (A * dTp) ** 3
        Tchf = E.minimum(Tsat + dTchf, Tm - 1.0)
        q_mfb = h_FB(Tm) * (Tm - Tsat)
        theta = E.clip((Tm - Tw) / (Tm - Tchf), 0.0, 1.0)
        thm = theta ** par("m")
        q_tr = qchf * thm + q_mfb * (1 - thm)
        hFBw = h_FB(Tw)
        q = E.where(Tw >= Tm, hFBw * dTw, E.where(Tw > Tchf, q_tr, q_nb))
        h_two = E.where(dTw > 0.01, q / E.maximum(dTf, 0.01), h_dbl)
        is_vap = s.rho < rv * (1 - 2e-4)
        if vprop:
            h_vap = dittus_boelter(G, D, s.mu, s.k, s.cp) * fT(E.maximum(Tf, 1.0))
            out = E.where(is_vap, h_vap, h_two)
        else:
            h_vap = dittus_boelter(G, D, s.mu, s.k, s.cp)
            out = E.where(is_vap, h_vap, h_two)
        if dg is not None:
            hf_, hfo, hb_ = h_film(Tw, parts=True)
            dg.update(x=x, Tsat=Tsat, Tm=Tm, Tchf=Tchf, qchf=qchf, q_mfb=q_mfb, h_film=hf_, h_forced=hfo, h_grav=hb_,
                      h_V=h_V, fwet=fwet, h_FB=hFBw, q_nb=q_nb, h_dbl=h_dbl, is_vap=is_vap, dTw=dTw, h=out)
        return out

    return _CC(fn, p, fluid, label or "c12")


SPEC12 = {   # development variants (notes/model_development_log.md); options of make_closure12
    "c12base": dict(),                                                    # = spec11 physics re-implemented
    "c12v": dict(vprop="taylor"),                                         # H1
    "c12s": dict(strat="zivi"),                                           # H2 (area-weighted strat)
    "c12j": dict(chf="jin"),                                              # H3
    "c12u": dict(dry="ul"),                                               # H4
    "c12sv": dict(strat="zivi", vprop="taylor"),                          # H1 + H2
    "c12svj": dict(strat="zivi", vprop="taylor", chf="jin"),              # H1 + H2 + H3
    "c12svju": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul"),   # H1 + H2 + H3 + H4
    "c12gju": dict(grav="none", chf="jin", dry="ul"),                     # H2' (no gravity term) + H3 + H4
    "c12gvju": dict(grav="none", vprop="taylor", chf="jin", dry="ul"),    # H1 + H2' + H3 + H4
    # development candidate: H1 + H2 + H3 + H4, no Nu floor (parsimony; never active)
    "c12f": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False),
    "c12fa": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, vfloor=False),   # H1a
    "c12fw": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, vfloor="dry"),
    # FINAL development closure (parsimony M2): c12fw with the z-independent film law (no Lambda); 2 fitted constants
    "c13": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, vfloor="dry", film="pe_l"),
    # comparison rows (paper): c13 with the published low-g film law of Darr et al. (2016) in place of Eq. 2,
    # as published and x1.19 (rescaled to the energy-consistent calibration flux); everything else as c13
    "c13_darr": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, vfloor="dry", film="darr"),
    "c13_darr119": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, vfloor="dry", film="darr",
                        C_darr=1.1864),
    "c12ft": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, grav="tall"),
    # parsimony family on the c12f structure (fitted constants: C_fb, Lam [film law], e_hn [rewet])
    "c12f_pe": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, film="pe_l"),   # no Lam
    "c12f_0": dict(strat="zivi", vprop="taylor", chf="jin", dry="ul", nufloor=False, film="blr", e_hn=0.0),  # none
}


def closure12_variant(name: str, **kw) -> _CC:
    o = dict(SPEC12[name])
    o.update(kw)
    return make_closure12(label=f"v{name}", **o)


def boiling_variant(name: str, **params) -> _CC:
    """Named phase-2 variants (see README)."""
    V = {
        "a": dict(fb="pe_l", props="film", tmfb="const", nb="power"),
        "a_sat": dict(fb="pe_l", props="sat", tmfb="const", nb="power"),
        "b": dict(fb="pe_l", props="film", tmfb="contact_Tc", nb="power"),
        "c_rl": dict(fb="renewal_l", props="sat", tmfb="const", nb="power"),
        "c_rv": dict(fb="renewal_v", props="sat", tmfb="const", nb="power"),
        "d": dict(fb="darr2016", props="sat", tmfb="const", nb="power"),
        "d119": dict(fb="darr2016", props="sat", tmfb="const", nb="power", C_fb=1.1864),
        "e_brom": dict(fb="bromley", props="film", tmfb="const", nb="power"),
        "a_cooper": dict(fb="pe_l", props="film", tmfb="const", nb="cooper"),
        "a_thn": dict(fb="pe_l", props="film", tmfb="Thn_plus", nb="power"),
        # analysis/apriori/CLOSURE_SPEC.md (recommended): Pe^(1/3), C = 8.55, film props, laminar floor,
        # contact-T_c rewet with T_l = min(Tf, Tsat), Katto-Ohno CHF, Cooper(additive) NB, n = 0.5
        "spec": dict(fb="pe_l", props="film", tmfb="contact_Tl", nb="cooper_add", chf="katto",
                     C_fb=8.55, n_fb=1.0 / 3.0, Nu_floor=4.36),
        # CLOSURE_SPEC §10: position-dependent film law (C 15.8, Lambda 0.101 m) + spec §2-6
        "spec10": dict(fb="pe_lz", props="film", tmfb="contact_Tl", nb="cooper_add", chf="katto", Nu_floor=4.36),
        # §10 film law + §11 rewet rule R5 (final default from Phase 6)
        "spec11": dict(fb="pe_lz", props="film", tmfb="R5", nb="cooper_add", chf="katto", Nu_floor=4.36),
        "spec11s": dict(fb="pe_lz", props="film", tmfb="R5", nb="cooper_add", chf="katto", Nu_floor=4.36, strat=True),
        "spec11sn": dict(fb="pe_lz", props="film", tmfb="R5", nb="cooper_add", chf="katto", Nu_floor=4.36, strat=True,
                         no_dbx=True),
        "spec11n": dict(fb="pe_lz", props="film", tmfb="R5", nb="cooper_add", chf="katto", Nu_floor=4.36, no_dbx=True),
        # Phase 8 rows with the final R5 rewet (film law is the only difference to spec11)
        "specz11": dict(fb="pe_l", props="film", tmfb="R5", nb="cooper_add", chf="katto",
                        C_fb=8.55, n_fb=1.0 / 3.0, Nu_floor=4.36),
        "ds11": dict(fb="darr2016", props="sat", tmfb="R5", nb="cooper_add", chf="katto", C_fb=1.0),
        "d119s11": dict(fb="darr2016", props="sat", tmfb="R5", nb="cooper_add", chf="katto", C_fb=1.1864),
        # Darr 2016 x 1.19 film boiling with the spec's rewet / transition / NB / CHF (fluid/wall general)
        "d119s": dict(fb="darr2016", props="sat", tmfb="contact_Tl", nb="cooper_add", chf="katto", C_fb=1.1864),
    }
    kw = dict(V[name])
    kw.update(params)
    lab = f"v{name}"
    return make_boiling_closure(label=lab, **kw)


# =============================================================================
# Closure redesign (notes/closure_redesign_log.md): family 'c14*' and the dedicated comparison closures.
# Separate builder; make_closure12 / make_boiling_closure untouched.
# =============================================================================
def _db_expr(G, D, mu, k, cp):
    return dittus_boelter(G, D, mu, k, cp)


def make_jin2019(fluid: str = "Nitrogen", label: str | None = None, **params) -> _CC:
    """Jin (2019, KAIST PhD thesis, Ch. 3-4) correlation set as used in his 1-D homogeneous model:
      superheated vapour:  Nu = 0.036 Re^0.7 Pr^0.33 (mu_w/mu_g)^0.5, properties at T_m = (T_w + T_f)/2   (Eq. 27)
      film boiling:        Nu = 0.0189 Re_m^0.7 Pr^0.33, Re_m = (G D/mu_g)(x + (1 - x) rho_g/rho_l)          (Eq. 28-29)
                           (vapour properties at the film temperature (T_w + T_sat)/2; rho_g, rho_l saturated)
      q_CHF = 0.00608 h_fg G (sigma rho_l/(G^2 D))^0.268                                            (Eq. 12, sign corr.)
      T_CHF - T_sat = 7.24e-5 (h_fg G D/k_l)(sigma rho_l/(G^2 D))^0.4                               (Eq. 13)
      T_MHF - T_sat = 1.14e-4 (h_fg G D/k_l)(sigma rho_l/(G^2 D))^0.4                               (Eq. 14, sign corr.)
      transition: q linear in T_w between (T_CHF, q_CHF) and (T_MHF, q_MHF = q_FB(T_MHF))           (Eq. 32)
      nucleate:   q linear in T_w from (T_sat, 0) to (T_CHF, q_CHF)                                  (Eq. 33)
      liquid (T_w <= T_sat): Dittus-Boelter liquid (implementer choice; not specified)
    The exponent signs of Eqs. 12-14 as printed (-0.268, -0.4) give 5-10x the plotted values; the corrected signs
    reproduce his T_MHF 120-148 K (LN2) and q_CHF ~ 35 kW/m2."""
    p = {"C_v": 0.036, "C_fb": 0.0189, "c_chf": 0.00608, "c_tchf": 7.24e-5, "c_tmhf": 1.14e-4}
    p.update(params)

    def fn(s):
        fp, P, Tw, Tf, G, D = s.fp, s.P, s.Tw, s.Tf, s.G, s.D
        par = s.param
        Tsat = fp.Tsat(P)
        rl, rv, hfg, sig, kl = fp.rho_l(P), fp.rho_v(P), fp.h_fg(P), fp.sigma(P), fp.k_l(P)
        x = s.x_eq()
        Gc = E.maximum(G, 5.0)
        # superheated vapour
        Tm = 0.5 * (Tw + Tf)
        Re_v = Gc * D / fp.vap("mu", Tm, P)
        Pr_v = fp.vap("cp", Tm, P) * fp.vap("mu", Tm, P) / fp.vap("k", Tm, P)
        visc = (fp.vap("mu", Tw, P) / fp.vap("mu", E.maximum(Tf, 1.0), P)) ** 0.5
        h_vap = par("C_v") * Re_v**0.7 * Pr_v**0.33 * visc * fp.vap("k", Tm, P) / D

        def h_fb(Twx):
            Tfi = 0.5 * (Twx + Tsat)
            mu, k, cp = fp.vap("mu", Tfi, P), fp.vap("k", Tfi, P), fp.vap("cp", Tfi, P)
            Rem = Gc * D / mu * (x + (1 - x) * rv / rl)
            return par("C_fb") * Rem**0.7 * (cp * mu / k) ** 0.33 * k / D

        W = sig * rl / (Gc * Gc * D)
        grp = hfg * Gc * D / kl * W**0.4
        Tchf = Tsat + par("c_tchf") * grp
        Tmhf = Tsat + par("c_tmhf") * grp
        qchf = par("c_chf") * hfg * Gc * W**0.268
        qmhf = h_fb(Tmhf) * (Tmhf - Tsat)
        dTw = Tw - Tsat
        q_tb = qchf + (qmhf - qchf) * (Tw - Tchf) / (Tmhf - Tchf)
        q_nb = qchf * E.clip(dTw, 0.0, 1e3) / (Tchf - Tsat)
        q = E.where(Tw >= Tmhf, h_fb(Tw) * dTw, E.where(Tw > Tchf, q_tb, q_nb))
        h_dbl = dittus_boelter(Gc * (1 - x), D, fp.mu_l(P), fp.k_l(P), fp.cp_l(P))
        h_two = E.where(dTw > 0.01, q / E.maximum(Tw - Tf, 0.01), h_dbl)
        is_vap = s.rho < rv * (1 - 2e-4)
        return E.where(is_vap, h_vap, h_two)

    return _CC(fn, p, fluid, label or "jin2019")


def make_closure14(
    fluid: str = "Nitrogen",
    orientation: str | None = None,
    strat: bool = True,
    grav: bool = True,
    vapnode: str = "taylor",
    rewet: str = "R5",
    mist: str | None = None,
    film: str = "pe",
    floor: bool = True,
    floorT: bool = False,
    ggate: bool = False,
    ne: str | None = None,
    chf: str = "jin",
    label: str | None = None,
    **params,
) -> _CC:
    """Redesign family.  Defaults reproduce c13 exactly (make_closure12 preset 'c13'); the redesign options:

      ggate   (film='renew' only) gravity factor of the renewal film law, gated by the liquid Froude number
              (closure redesign step 5):  h_r <- h_r [1 + (F_g - 1)/(1 + Fr_l^2)],
              Fr_l = G (1 - x)/(rho_l sqrt(g0 D)), g0 = case gravity (0: no factor).  Fr_l < 1: gravity
              reorganises the liquid core (sagging / stratifying in horizontal, buoyant slip in vertical upflow
              tubes) and agitates the vapour film; Fr_l >> 1 (low g or high liquid velocity): inertia-dominated, no
              effect.  Gate 1/(1 + Fr^2) as c13's stratification weight; one constant F_g (param, default 1.21)
      ne      thermal non-equilibrium of the vapour (step 6): None | 'ja'.  Actual quality from the Darr & Hartwig
              (2019, NTRS 20190029114, Eq. 7) form x_a = x_e (1 + x_e^K)^(-1/K)  (x_e > 1: (1 + x_e^-K)^(-1/K)),
              vapour temperature from the energy balance T_v = T_sat + (x_e/x_a - 1) h_fg/cp_v (Eq. 9), but with
              K = K0 / Ja_w,  Ja_w = cp_v (T_w - T_sat)/h_fg  (in place of their LH2 fit K = 5.26e-5 Re_l + 0.11):
              the vapour can superheat appreciably only when its sensible capacity at the wall superheat is
              comparable to the latent heat (LH2: Ja_w 3-6 -> K ~ 2, as fitted by Darr & Hartwig; N2/Ar/O2:
              Ja_w <= 1 -> K >= 10, near-equilibrium, as measured at KAIST A).  Applied to (i) the two-phase
              dispersed-flow vapour term: q_V = DB(G x_a) (T_w - T_v) (the film/renewal term keeps T_sat), and
              (ii) superheated-vapour nodes (x_e from T_f): h_vap x_a^0.8 (T_w - T_v)/(T_w - T_f) (droplets
              surviving beyond the equilibrium dry-out point; -> h_vap as x_a -> 1).  Param K0 (default 10)
              'ja2': (i) only (two-phase nodes); superheated-vapour nodes as c15.  ('ja' (ii) starves near-critical
              LH2 (NBS 0.77/1.11 MPa): Ja_w >> 1 -> K << 1 and x_a stays << 1 even for x_e >> 1, T_v -> T_w, q -> 0)
              'ja3': (i) + (ii) with the mean vapour cp (film temperature (T_w + T_sat)/2 in Ja_w and the two-phase
              superheat conversion; (T_f + T_sat)/2 for x_e and T_v of vapour nodes) instead of the saturated-vapour
              cp, whose near-critical spike (LH2 at 1.1 MPa: cp_sat 80 vs mean 13 kJ/kgK) caused the starvation

      params  C_pe (8.55)   film-law constant (c13), h_f = C_pe k_vf^(2/3) (u_l rho_vf cp_vf)^(1/3) D^(-2/3),
                            u_l = G (1 - x)/rho_l
              a_x  (0)      additional quality decay of the film law h_f (1 - x)^a_x
              c_V  (1)      multiplier of the two-phase vapour term DB(G x, sat. vapour)
              n_ne (0)      thermal non-equilibrium of the two-phase vapour term: driving temperature T_w - T_v with
                            T_v = T_sat + x^n_ne... (0 = equilibrium, as c13)
              e_hn (0.122)  R5 rewet constant
              m    (0.5)    transition exponent
      vapnode 'taylor' (c13: DB node props x (T_w/T_f)^-n) | 'jin' (Jin Eq. 27)
      rewet   'R5' (c13) | 'jin' (Jin Eq. 14, sign corrected)
      mist    None | 'G'  two-phase film-boiling floor c_m DB(G, sat. vapour) (T_w/T_sat)^-n (dispersed mist at the
                          full mass flux), c_m param
      strat / grav: c13's stratified wetted fraction (horizontal, g > 0) and gravity film terms (grav True | False |
              'vertical': vertical-wall Bromley term in vertical tubes only)
      film    'pe' (c13 film law, above) | 'renew': vapour surface renewal at the full mass flux,
              h_f = C_r sqrt(k_v cp_v G/D) (saturated-vapour properties; i.e. Nu = C_r Pe_v^1/2 with Pe_v = G D cp_v/k_v;
              Higbie penetration with renewal time D/u_v, u_v = G/rho_v), C_r param; no quality dependence
              (gravity term, if any, scaled by c_g)
      chf     'jin' (Jin 2019 Eq. 12, sign corrected; no heated length) | 'katto' (Katto-Ohno 1984, saturated
              inlet, heated length max(z, 2D); model-selection alternative)
      floor   keep the two-phase vapour term DB(G x) (c13)
      floorT  Taylor property-ratio factor (T_w/T_sat)^-n also on the (wetted / non-stratified) DB(G x) term;
              'horizontal': only in horizontal tubes with g > 0 (gravity-separated, droplet-free vapour), not in vertical
              or low-g tubes (droplet-laden dispersed vapour)
    """
    if orientation not in (None, "horizontal", "vertical") or vapnode not in ("taylor", "jin") \
            or rewet not in ("R5", "jin", "contact") or mist not in (None, "G") or film not in ("pe", "renew"):
        raise ValueError((orientation, vapnode, rewet, mist, film))
    Tc0, Pc0, M0 = fluid_crit(fluid)
    p = {"Tc": Tc0, "Pc": Pc0, "M": M0, "m": 0.5, "beta": 0.09, "e_hn": 0.122, "z": 0.0, "C_pe": 8.55,
         "a_x": 0.0, "c_V": 1.0, "n_vp0": 0.57, "n_vp1": 1.59}
    if mist:
        p["c_m"] = 0.5
    if film == "renew":
        p.update(C_r=0.30, c_g=1.0, F_g1=1.0, g0=0.0)
    if ggate:
        if film != "renew":
            raise ValueError("ggate needs film='renew'")
        p["F_g"] = 1.21
    if ne not in (None, "ja", "ja2", "ja3"):
        raise ValueError(ne)
    if chf not in ("jin", "katto"):
        raise ValueError(chf)
    if ne:
        p["K0"] = 10.0
    use_g = orientation is not None and bool(grav) and (grav is True or grav == orientation)
    if use_g or (strat and orientation == "horizontal"):
        p["g"] = 0.0
    p.update(params)
    if not p.get("g", 0.0) > 0:
        use_g = False
    use_s = bool(strat) and orientation == "horizontal" and p.get("g", 0.0) > 0

    def fn(s):
        fp, P, Tw, Tf, G, D = s.fp, s.P, s.Tw, s.Tf, s.G, s.D
        par = s.param
        Tsat = fp.Tsat(P)
        rl, rv = fp.rho_l(P), fp.rho_v(P)
        hfg = fp.h_fg(P)
        x = s.x_eq()
        mug, kg, cpg = fp.mu_v(P), fp.k_v(P), fp.cp_v(P)
        numeric = not E.is_sym(Tw, P, G)
        dg = DIAG if (numeric and DIAG is not None) else None
        nT = par("n_vp0") - par("n_vp1") / E.maximum(par("z") / D, 2.0)

        def fT(Tb):
            return E.maximum(Tw / Tb, 1.0) ** (-nT)

        def h_film(Twx):
            Tfi = 0.5 * (Twx + Tsat)
            kv, rhov, cpv = fp.vap("k", Tfi, P), fp.vap("rho", Tfi, P), fp.vap("cp", Tfi, P)
            if film == "pe":
                ulx = G * (1 - x) / rl
                h = par("C_pe") * kv ** (2.0 / 3.0) * (ulx * rhov * cpv) ** (1.0 / 3.0) * D ** (-2.0 / 3.0)
            else:
                h = par("C_r") * E.sqrt(kg * cpg * G / D)
                if p["F_g1"] != 1.0:     # gravity level factor 1 + (F_g1 - 1)(g/9.81)^(1/4) (g0 = case gravity)
                    h = h * (1.0 + (par("F_g1") - 1.0) * (par("g0") / 9.81) ** 0.25)
                if ggate and p["g0"] > 0:   # Froude-gated gravity factor (step 5)
                    Frl = G * (1.0 - x) / (rl * E.sqrt(par("g0") * D))
                    h = h * (1.0 + (par("F_g") - 1.0) / (1.0 + Frl * Frl))
            if p["a_x"] != 0.0:
                h = h * (1 - x) ** par("a_x")
            if use_g:
                dT = E.maximum(Twx - Tsat, 0.5)
                cg, Lg = (0.62, D) if orientation == "horizontal" else (0.943, E.maximum(par("z"), D))
                hb = cg * (kv**3 * rhov * (rl - rhov) * par("g") * (hfg + 0.4 * cpv * dT) / (Lg * mug * dT)) ** 0.25
                if film == "renew":
                    hb = hb * par("c_g")
                h = (h**3 + hb**3) ** (1.0 / 3.0)
            return h

        h_V0 = dittus_boelter(G * x, D, mug, kg, cpg) if floor else 0.0
        if floor and p["c_V"] != 1.0:
            h_V0 = h_V0 * par("c_V")
        tfl = floorT is True or (floorT == "horizontal" and orientation == "horizontal" and p.get("g", 0.0) > 0)
        h_V = h_V0 * fT(Tsat) if (floor and tfl) else h_V0
        h_Vd = h_V0 * fT(Tsat)
        if mist:
            h_M = par("c_m") * dittus_boelter(G, D, mug, kg, cpg) * fT(Tsat)
            h_V = E.maximum(h_V, h_M)
            h_Vd = E.maximum(h_Vd, h_M)
        if use_s:
            xz = E.clip(x, 1e-6, 1.0)
            alpha = 1.0 / (1.0 + (1.0 - xz) / xz * (rv / rl) ** (2.0 / 3.0))
            el = E.clip(1.0 - alpha, 0.0, 1.0)
            delta = pi_ * el + (1.5 * pi_) ** (1.0 / 3.0) * (1.0 - 2.0 * el + el ** (1.0 / 3.0) - (1.0 - el) ** (1.0 / 3.0))
            fw = E.clip(delta / pi_, 0.0, 1.0)
            Fr = G * (1.0 - E.clip(x, 0.0, 1.0)) / (rl * E.sqrt(par("g") * D))
            sF = Fr * Fr / (1.0 + Fr * Fr)
            fwet = sF + (1.0 - sF) * fw
        else:
            fwet = 1.0

        def ne_state(Twx, xe, cpk=None, cpt=None):
            """(x_a, T_v) of the non-equilibrium option (Darr-Hartwig Eq. 7/9 form, K = K0/Ja_w); cpk: vapour cp
            in Ja_w, cpt: in the superheat conversion (default saturated vapour, as Darr & Hartwig)."""
            cpk = cpg if cpk is None else cpk
            cpt = cpg if cpt is None else cpt
            dTs = E.maximum(Twx - Tsat, 1.0)
            K = E.minimum(par("K0") * hfg / (cpk * dTs), 200.0)
            xc = E.maximum(xe, 1e-3)
            mm = E.minimum(xc, 1.0 / xc)
            fK = (1.0 + mm**K) ** (-1.0 / K)
            xa = E.where(xc <= 1.0, xc * fK, fK)
            return xa, Tsat + (xc / xa - 1.0) * hfg / cpt

        def h_FB(Twx):
            hf = h_film(Twx)
            if ne:
                if mist or not floor or p["c_V"] != 1.0:
                    raise ValueError("ne implemented for the c15 structure (+ strat / floorT) only")
                if ne == "ja3":   # mean (film-temperature) vapour cp: no near-critical saturated-cp spike
                    cpf = fp.vap("cp", 0.5 * (Twx + Tsat), P)
                    xa, Tv = ne_state(Twx, x, cpf, cpf)
                else:
                    xa, Tv = ne_state(Twx, x)
                hVa = dittus_boelter(G * xa, D, mug, kg, cpg) * (Twx - E.minimum(Tv, Twx)) / E.maximum(Twx - Tsat, 0.5)
                fTs = E.maximum(Twx / Tsat, 1.0) ** (-nT)
                hVw = hVa * fTs if tfl else hVa          # property-ratio factor on the dispersed-flow term (option)
                if use_s:                                # stratified: film on the wetted part, dry top = vapour
                    return fwet * E.maximum(hf, hVw) + (1.0 - fwet) * hVa * fTs
                return E.maximum(hf, hVw)
            if use_s:
                return fwet * E.maximum(hf, h_V) + (1.0 - fwet) * h_Vd
            return E.maximum(hf, h_V) if (floor or mist) else hf

        Gc = E.maximum(G, 5.0)
        W = fp.sigma(P) * rl / (Gc * Gc * D)
        if rewet == "R5":
            Trs = Tsat / par("Tc")
            Tstar = par("Tc") * (0.905 + 0.095 * Trs**8) + par("e_hn") * par("Tc")
            Tm = Tstar + par("beta") * (Tstar - E.minimum(Tf, Tsat))
        elif rewet == "contact":   # contact temperature at the critical point: T_c + beta (T_c - T_l), no constant
            Tm = par("Tc") + par("beta") * (par("Tc") - E.minimum(Tf, Tsat))
        else:
            Tm = Tsat + 1.14e-4 * hfg * Gc * D / fp.k_l(P) * W**0.4
        dTw = Tw - Tsat
        h_dbl = dittus_boelter(G * (1 - x), D, fp.mu_l(P), fp.k_l(P), fp.cp_l(P))
        dTf = Tw - Tf
        if chf == "jin":
            qchf = 0.00608 * hfg * Gc * W**0.268
        else:   # Katto-Ohno (1984), R < 0.15 branch, saturated inlet, heated length L = max(z, 2D)
            Lk = E.maximum(par("z"), 2.0 * D)
            Rk = rv / rl
            lk = Lk / D
            Wk = fp.sigma(P) * rl / (Gc * Gc * Lk)
            CK = E.clip(0.25 + 0.0009 * (lk - 50.0), 0.25, 0.34)
            q1 = CK * Wk**0.043 / lk
            q2 = 0.10 * Rk**0.133 * Wk ** (1.0 / 3.0) / (1 + 0.0031 * lk)
            q3 = 0.098 * Rk**0.133 * Wk**0.433 * lk**0.27 / (1 + 0.0031 * lk)
            qchf = Gc * hfg * E.where(q1 < q2, q1, E.minimum(q2, q3))
        pr = P / par("Pc")
        A = 55.0 * pr**0.12 * (-E.log(pr) / _math.log(10.0)) ** (-0.55) * par("M") ** (-0.5)
        dTp = E.clip(dTw, 0.0, 1e3)
        A3 = A * A * A
        a_ = 0.5 * qchf / A3
        sq = E.sqrt(a_ * a_ + (h_dbl / (3.0 * A3)) ** 3)
        dTchf = (a_ + sq) ** (1.0 / 3.0) - E.maximum(sq - a_, 0.0) ** (1.0 / 3.0)
        q_nb = h_dbl * dTp + (A * dTp) ** 3
        Tchf = E.minimum(Tsat + dTchf, Tm - 1.0)
        q_mfb = h_FB(Tm) * (Tm - Tsat)
        theta = E.clip((Tm - Tw) / (Tm - Tchf), 0.0, 1.0)
        thm = theta ** par("m")
        q_tr = qchf * thm + q_mfb * (1 - thm)
        hFBw = h_FB(Tw)
        q = E.where(Tw >= Tm, hFBw * dTw, E.where(Tw > Tchf, q_tr, q_nb))
        h_two = E.where(dTw > 0.01, q / E.maximum(dTf, 0.01), h_dbl)
        is_vap = s.rho < rv * (1 - 2e-4)
        if vapnode == "taylor":
            h_vap = dittus_boelter(G, D, s.mu, s.k, s.cp) * fT(E.maximum(Tf, 1.0))
            if "c_vap" in p:
                h_vap = h_vap * par("c_vap")
        else:
            Tmv = 0.5 * (Tw + Tf)
            Re_v = Gc * D / fp.vap("mu", Tmv, P)
            Pr_v = fp.vap("cp", Tmv, P) * fp.vap("mu", Tmv, P) / fp.vap("k", Tmv, P)
            visc = (fp.vap("mu", Tw, P) / fp.vap("mu", E.maximum(Tf, 1.0), P)) ** 0.5
            h_vap = 0.036 * Re_v**0.7 * Pr_v**0.33 * visc * fp.vap("k", Tmv, P) / D
        if ne in ("ja", "ja3"):   # droplets surviving beyond the equilibrium dry-out point (x_e > 1 from T_f)
            if ne == "ja":
                xev = 1.0 + cpg * (E.maximum(Tf, Tsat) - Tsat) / hfg
                xav, Tvv = ne_state(Tw, xev)
            else:
                cpe = fp.vap("cp", 0.5 * (E.maximum(Tf, Tsat) + Tsat), P)
                xev = 1.0 + cpe * (E.maximum(Tf, Tsat) - Tsat) / hfg
                xav, Tvv = ne_state(Tw, xev, fp.vap("cp", 0.5 * (Tw + Tsat), P), cpe)
            rT = E.where(Tw > Tf + 0.01, (Tw - E.minimum(Tvv, Tw)) / E.maximum(Tw - Tf, 0.01), 1.0)
            h_vap = h_vap * xav**0.8 * rT
        out = E.where(is_vap, h_vap, h_two)
        if dg is not None:
            # term diagnostics (numeric evaluation only; not part of the solver expression): forced (renewal or
            # Pe_l) part, gravity (Bromley) part, and the dispersed-flow vapour term actually used (with ne: at T_v)
            hfw = h_film(Tw)
            if use_g:
                dTg = E.maximum(Tw - Tsat, 0.5)
                Tfg = 0.5 * (Tw + Tsat)
                kv, rhov, cpv = fp.vap("k", Tfg, P), fp.vap("rho", Tfg, P), fp.vap("cp", Tfg, P)
                cg, Lg = (0.62, D) if orientation == "horizontal" else (0.943, E.maximum(par("z"), D))
                hgr = cg * (kv**3 * rhov * (rl - rhov) * par("g") * (hfg + 0.4 * cpv * dTg) / (Lg * mug * dTg)) ** 0.25
                hfo = E.maximum(hfw**3 - hgr**3, 0.0) ** (1.0 / 3.0)
            else:
                hgr, hfo = 0.0 * hfw, hfw
            if ne:
                if ne == "ja3":
                    cpf = fp.vap("cp", 0.5 * (Tw + Tsat), P)
                    xa_, Tv_ = ne_state(Tw, x, cpf, cpf)
                else:
                    xa_, Tv_ = ne_state(Tw, x)
                hVd = dittus_boelter(G * xa_, D, mug, kg, cpg) * (Tw - E.minimum(Tv_, Tw)) / E.maximum(Tw - Tsat, 0.5)
            else:
                hVd = h_V
            dg.update(x=x, Tsat=Tsat, Tm=Tm, Tchf=Tchf, qchf=qchf, q_mfb=q_mfb, h_film=hfw, h_V=hVd,
                      h_forced=hfo, h_grav=hgr, fwet=fwet, h_FB=hFBw, is_vap=is_vap, dTw=dTw, h=out)
        return out

    return _CC(fn, p, fluid, label or "c14")


SPEC14 = {   # redesign variants (notes/closure_redesign_log.md); options of make_closure14
    "c14base": dict(),     # == c13 (verified numerically)
    # R1: universal renewal law at the full mass flux, no quality dependence, no stratification / gravity / DB(Gx) floor
    "c14r": dict(film="renew", strat=False, grav=False, floor=False),
    # c15 candidate: renewal film law + two-phase vapour convection DB(G x) (uncorrected, droplet-laden vapour) +
    # vertical-wall Bromley term (vertical tubes only) + contact-temperature rewet at T_c (no constant); one fitted C_r
    "c15": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", C_r=0.26),
    "c15h": dict(film="renew", strat=False, grav="vertical", floor=True, floorT="horizontal", rewet="contact", C_r=0.26),
    # FINAL redesign closure = c15 with the all-data / LODO constant C_r = 0.28 (runs stored under the spec
    # 'c15:C_r=0.28', results_dev/c15_C_r=0.28/)
    "c15f": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", C_r=0.28),
    # step 5-6 (fitting set UF, F2, Darr, KAIST only): c15 + Froude-gated gravity factor F_g (all orientations,
    # g > 0) | + vapour thermal non-equilibrium (K = K0/Ja_w) | both.  C_r / F_g / K0 values set in the run specs.
    "c16g": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ggate=True, C_r=0.26),
    "c16n": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ne="ja", C_r=0.28),
    "c16": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ggate=True, ne="ja",
                C_r=0.26),
    "c16n2": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ne="ja2", C_r=0.28),
    "c16n3": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ne="ja3", C_r=0.26),
    # FINAL (session 2026-11-13) = c16n3 with C_r = 0.28 (fitting set UF/F2/Darr/KAIST, dev resolution, LODO-stable)
    # and K0 = 10 (Darr & Hartwig LH2 fit; inactive for N2/Ar/O2); runs stored as 'c16n3:C_r=0.28,K0=10'
    "c16f": dict(film="renew", strat=False, grav="vertical", floor=True, rewet="contact", ne="ja3", C_r=0.28, K0=10.0),
}
