"""Schematic of line-chilldown flow and boiling regimes (introduction figure). Drawn with matplotlib; no data.

  .venv050/bin/python analysis/fig_regimes.py      -> paper/figures/G0_regimes.{pdf,png}
"""
from pathlib import Path

import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

import paper_c16 as P

ROOT = Path(__file__).resolve().parents[1]

LIQ, VAP, DROP, WALL = "#6aa6d8", "#f1f1f1", "#3f78b5", "0.35"
# regime boundaries along the line (arbitrary units, flow left to right); same in every panel
ZONES = [(0.0, 1.3, "1"), (1.3, 2.9, "2"), (2.9, 3.9, "3"), (3.9, 6.3, "4"), (6.3, 8.4, "5"), (8.4, 10.0, "6")]
FS = 7


def circled(ax, x, y, lab, fs=7.5):
    """Digit centred on its ink box inside a drawn circle (text bbox circles are not ink-centred)."""
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextPath
    fp = FontProperties(family="serif", weight="bold", size=fs)
    ext = TextPath((0, 0), lab, size=fs, prop=fp).get_extents()
    ax.plot([x], [y], "o", ms=fs * 1.55, mfc="white", mec="0.5", mew=0.5, zorder=8, clip_on=False)
    ax.annotate(lab, (x, y), xytext=(-(ext.x0 + ext.x1) / 2, -(ext.y0 + ext.y1) / 2), textcoords="offset points",
                ha="left", va="baseline", fontproperties=fp, zorder=9, annotation_clip=False)


def tube(ax, y0=0.0, H=1.0, L=10.0):
    ax.add_patch(Rectangle((0, y0 - 0.13), L, 0.13, color=WALL, lw=0, zorder=5))
    ax.add_patch(Rectangle((0, y0 + H), L, 0.13, color=WALL, lw=0, zorder=5))


def zone_lines(ax):
    for a_, b_, _ in ZONES[:-1]:
        ax.axvline(b_, color="0.72", lw=0.5, ls=(0, (3, 2)), zorder=6)


EDGE = "#3f78b5"      # liquid-vapor interface line
YLIM = (-0.16, 1.16)
Z1, Z2, Z3, Z4, Z5 = (z[1] for z in ZONES[:-1])


class Pt:
    """Sizes in points on an axis whose x and y scales differ, so that shapes keep their proportions on paper."""

    def __init__(self, fig, ax):
        box = ax.get_position()
        w, h = fig.get_size_inches()
        self.sx = 10.0 / (72.0 * box.width * w)                    # data units per point, x
        self.sy = (YLIM[1] - YLIM[0]) / (72.0 * box.height * h)    # data units per point, y
        self.ax = ax

    def blob(self, x, y, rx, ry, fc, rng=None, amp=0.0, ec=EDGE, lw=0.35, z=3):
        """Closed shape with half-axes rx, ry in points; amp > 0 makes the outline irregular."""
        th = np.linspace(0.0, 2 * np.pi, 60, endpoint=False)
        r = np.ones_like(th)
        if amp > 0:
            for k in (2, 3, 4):
                r += amp / (k - 1) * rng.uniform(0.4, 1.0) * np.cos(k * th + rng.uniform(0, 2 * np.pi))
        xy = np.column_stack([x + rx * self.sx * r * np.cos(th), y + ry * self.sy * r * np.sin(th)])
        self.ax.add_patch(Polygon(xy, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, joinstyle="round"))


def smooth(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def ripple(xs, rng, lams, amps):
    """Irregular waviness: a few sine waves of different length with random phase."""
    out = np.zeros_like(xs)
    for lam, a in zip(lams, amps):
        out += a * np.sin(2 * np.pi * xs / lam + rng.uniform(0, 2 * np.pi))
    return out


def nucleate(pt, rng, y_wall, sign, H, n_wall=8, n_free=11, wall_gain=1.0, x1=None):
    """Regime 2: bubbles growing on the wall (caps), more and larger towards the quench front; some carried off."""
    x1 = Z2 if x1 is None else x1
    for f in np.linspace(0.04, 1.0, n_wall) ** 0.8:
        x = Z1 + (x1 - Z1) * f + rng.uniform(-0.03, 0.03)
        r = (0.45 + 1.5 * f * rng.uniform(0.75, 1.0)) * wall_gain
        pt.blob(x, y_wall + sign * 0.35 * r * pt.sy, r * rng.uniform(1.0, 1.25), r, VAP)
    for _ in range(n_free):
        f = rng.uniform(0.25, 1.0) ** 0.7
        x = Z1 + (x1 - Z1) * f
        d = rng.uniform(0.07, 0.07 + 0.3 * f) * H                  # distance from the wall grows downstream
        r = 0.4 + 0.75 * f * rng.random()
        pt.blob(x, y_wall + sign * d, r, r, VAP)


def pockets(pt, rng, y_wall, sign, x0, x1, n, r0, r1):
    """Regime 3: vapor patches on the wall between wetted stretches; the patches grow and the stretches shrink."""
    edges = x0 + (x1 - x0) * np.linspace(0.0, 1.0, n + 1) ** 1.25
    for k in range(n):
        f = (k + 0.5) / n
        wet = 0.34 - 0.26 * f                                       # wetted fraction of this stretch
        c = 0.5 * (edges[k] + edges[k + 1]) + 0.5 * wet * (edges[k + 1] - edges[k])
        half = 0.5 * (1.0 - wet) * (edges[k + 1] - edges[k])
        ry = r0 + (r1 - r0) * f
        pt.blob(c, y_wall, half / pt.sx, ry, VAP, rng, amp=0.06)


def halton(n, base):
    out = []
    for i in range(1, n + 1):
        f, r = 1.0, 0.0
        while i > 0:
            f /= base
            r += f * (i % base)
            i //= base
        out.append(r)
    return np.array(out)


def drops(pt, rng, x0, x1, ylo, yhi, n, rmax, rmin, thin=0.6):
    """Regime 5: drops spread over the section, smaller and fewer downstream; the larger ones stretched by the flow."""
    for u, v in zip(halton(n, 2), halton(n, 3)):
        if rng.random() < thin * u:
            continue
        x = x0 + (x1 - x0) * u
        r = (rmax + (rmin - rmax) * u ** 0.7) * rng.uniform(0.65, 1.0)
        lo, hi = ylo(x) + 1.6 * r * pt.sy, yhi(x) - 1.6 * r * pt.sy
        if hi > lo:
            pt.blob(x, lo + (hi - lo) * v, r * rng.uniform(1.0, 1.3), r, DROP, rng, amp=0.06, ec="none", lw=0)


def label(ax, x, y, t, color):
    ax.text(x, y, t, fontsize=FS - 1.2, color=color, ha="center", va="center", style="italic", zorder=7)


def axisymmetric(fig, ax, y0=0.0, H=1.0):
    """Low gravity or vertical flow: bubbles, wall patches, a liquid core in a vapor film, drops, vapor."""
    pt = Pt(fig, ax)
    rng = np.random.default_rng(11)
    ax.add_patch(Rectangle((0, y0), 10, H, color=VAP, lw=0))
    tip = Z4 + 0.05
    xf = {1: Z3 - 0.20, -1: Z3 - 0.12}                              # where the film starts on the top / bottom wall
    xs = np.linspace(Z2, tip, 900)
    film = H * (0.085 + 0.06 * smooth((xs - Z3) / (Z4 - Z3)))
    xn = Z4 - 1.25                                                  # the core starts to neck
    taper = np.where(xs < xn, 1.0, (1.0 - np.clip((xs - xn) / (tip - xn), 0, 1) ** 1.7) ** 0.85)
    grow = smooth((xs - Z3 + 0.2) / 1.2)
    edge = {}
    for sg in (1, -1):
        rough = ripple(xs, rng, (0.83, 0.47, 0.29), (0.012 * H, 0.016 * H, 0.009 * H)) * grow
        open_ = smooth((xs - xf[sg]) / 0.22)                        # film thickness rises from zero at xf
        half = (0.5 * H - film * open_) * taper + rough * taper ** 0.5
        edge[sg] = np.clip(half, 0.0, 0.5 * H)
    ax.add_patch(Rectangle((0, y0), Z2 + 0.01, H, color=LIQ, lw=0, zorder=2))
    ax.fill_between(xs, y0 + 0.5 * H - edge[-1], y0 + 0.5 * H + edge[1], color=LIQ, lw=0, zorder=2)
    for sg in (1, -1):
        m = xs >= xf[sg] - 0.01
        ax.plot(xs[m], y0 + 0.5 * H + sg * edge[sg][m], color=EDGE, lw=0.4, zorder=3, solid_capstyle="round")
    for yw, sg in ((y0, 1), (y0 + H, -1)):
        nucleate(pt, rng, yw, sg, H)
        pockets(pt, rng, yw, sg, Z2 + 0.04, xf[-sg] - 0.02, 3, 1.9, 2.5)
    for x, y, rx, ry in ((3.12, 0.60, 3.0, 1.5), (3.43, 0.36, 3.6, 1.7), (3.72, 0.63, 3.2, 1.5),     # bubbles in the bulk
                         (4.15, 0.30, 2.6, 1.2), (4.3, 0.74, 2.2, 1.1), (5.25, 0.36, 1.8, 0.9)):
        pt.blob(x, y0 + y * H, rx, ry, VAP, rng, amp=0.10)
    for x, y, rx, ry in ((tip + 0.2, 0.52, 3.6, 2.2), (tip + 0.52, 0.44, 2.6, 1.9)):                # ligaments shed by the core
        pt.blob(x, y0 + y * H, rx, ry, LIQ, rng, amp=0.12)
    drops(pt, rng, Z4 - 0.75, Z4 + 0.3, lambda x: y0 + 0.5 * H + np.interp(x, xs, edge[1], right=0.0) + 0.04 * H,
          lambda x: y0 + H, 7, 1.0, 0.8, thin=0.0)
    drops(pt, rng, Z4 - 0.75, Z4 + 0.3, lambda x: y0, lambda x: y0 + 0.5 * H - np.interp(x, xs, edge[-1], right=0.0)
          - 0.04 * H, 7, 1.0, 0.8, thin=0.0)
    drops(pt, rng, Z4 + 0.75, Z5, lambda x: y0, lambda x: y0 + H, 46, 1.7, 0.6)
    tube(ax, y0, H)
    label(ax, 0.86, y0 + 0.5 * H, "liquid", "white")
    label(ax, 4.85, y0 + 0.52 * H, "liquid core", "white")
    label(ax, 0.5 * (Z5 + 10), y0 + 0.5 * H, "vapor", "0.35")


def horizontal(fig, ax, y0=0.0, H=1.0):
    """1 g horizontal flow: bubbles collect under the top wall, which dries first; a liquid layer runs ahead along the
    bottom on a vapor film and thins out."""
    pt = Pt(fig, ax)
    rng = np.random.default_rng(23)
    ax.add_patch(Rectangle((0, y0), 10, H, color=VAP, lw=0))
    x_end = 9.3
    xt, xb = Z2 + 0.05, Z3 - 0.12                                   # free surface leaves the top wall; film starts below
    xs = np.linspace(Z2 - 0.2, x_end, 1200)
    layer = H * (0.14 + 0.36 * np.exp(-(xs - Z3) / 1.5))
    surf = H - (H - layer) * smooth((xs - xt) / 1.5) ** 0.8
    surf = surf + ripple(xs, rng, (0.9, 0.5, 0.31), (0.012 * H, 0.016 * H, 0.008 * H)) * smooth((xs - xt - 0.3) / 1.0)
    under = H * (0.075 + 0.0 * xs) * smooth((xs - xb) / 0.22) + ripple(xs, rng, (0.7, 0.37), (0.008 * H, 0.006 * H)) \
        * smooth((xs - xb - 0.1) / 0.5)
    under = np.clip(under, 0.0, None)
    end = np.sqrt(np.clip((x_end - xs) / 0.8, 0.0, 1.0))            # rounded end of the layer
    mid = 0.5 * (surf + under)
    top, bot = mid + 0.5 * (surf - under) * end, mid - 0.5 * (surf - under) * end
    top = np.minimum(top, H)
    ax.add_patch(Rectangle((0, y0), Z2 - 0.19, H, color=LIQ, lw=0, zorder=2))
    ax.fill_between(xs, y0 + bot, y0 + top, color=LIQ, lw=0, zorder=2)
    m = xs >= xt - 0.01
    ax.plot(xs[m], y0 + top[m], color=EDGE, lw=0.4, zorder=3)
    m = xs >= xb - 0.01
    ax.plot(xs[m], y0 + bot[m], color=EDGE, lw=0.4, zorder=3)
    nucleate(pt, rng, y0, 1, H, n_wall=8, n_free=8)                                  # bottom wall
    nucleate(pt, rng, y0 + H, -1, H, n_wall=8, n_free=4, wall_gain=1.8, x1=xt - 0.03)  # bubbles collect at the top
    pockets(pt, rng, y0, 1, Z2 + 0.04, xb - 0.02, 3, 1.8, 2.3)
    for x, y, rx, ry in ((2.2, 0.80, 2.4, 1.3), (2.62, 0.74, 3.0, 1.6), (3.1, 0.47, 2.6, 1.3), (3.5, 0.33, 2.2, 1.1)):
        pt.blob(x, y0 + y * H, rx, ry, VAP, rng, amp=0.10)
    surf_at = lambda x: y0 + float(np.interp(x, xs, top)) + 0.05 * H      # noqa: E731
    drops(pt, rng, Z3 + 0.2, Z5 - 0.2, surf_at, lambda x: y0 + H, 30, 1.4, 0.6, thin=0.75)
    tube(ax, y0, H)
    label(ax, 0.86, y0 + 0.5 * H, "liquid", "white")
    label(ax, 0.5 * (Z5 + 10), y0 + 0.62 * H, "vapor", "0.35")


def boiling_curve(ax):
    dT = np.logspace(np.log10(0.4), np.log10(220), 800)
    dTonb, dTchf, dTmfb = 1.5, 8.0, 45.0
    qchf, qmfb = 1.0, 0.12
    q_sp = 0.03 * (dT / dTonb)
    q_nb = q_sp + qchf * (dT / dTchf) ** 3
    s_ = np.clip(np.log(dT / dTchf) / np.log(dTmfb / dTchf), 0, 1)
    q_tr = np.exp(np.log(qchf) + (np.log(qmfb) - np.log(qchf)) * (3 * s_**2 - 2 * s_**3))
    q_fb = qmfb * (dT / dTmfb) ** 1.05
    q = np.where(dT <= dTchf, np.minimum(q_nb, qchf), np.where(dT < dTmfb, q_tr, q_fb))
    ax.loglog(dT, q, "k-", lw=1.3)
    for x, y in ((dTchf, qchf), (dTmfb, qmfb)):
        ax.plot([x], [y], "ko", ms=3)
    ax.annotate("critical heat flux", (dTchf, qchf), (1.0, 2.4), fontsize=FS, va="center",
                arrowprops=dict(arrowstyle="-", lw=0.5))
    ax.annotate("minimum film\nboiling (rewet)", (dTmfb, qmfb), (12.0, 0.03), fontsize=FS, ha="left",
                va="center", arrowprops=dict(arrowstyle="-", lw=0.5))
    # regime numbers along the curve, matching panel (a)
    marks = {"1": 0.7, "2": 4.0, "3": 18.0, "4": 62.0, "5": 105.0, "6": 175.0}
    for lab, x in marks.items():
        y = float(np.interp(np.log(x), np.log(dT), q))
        dy = {"1": 2.2, "3": 1.9}.get(lab, 0.55)
        circled(ax, x, y * dy, lab)
    ax.add_patch(FancyArrowPatch((200, 2.2), (45, 2.2), arrowstyle="-|>", mutation_scale=8, color="0.3", lw=0.7))
    ax.text(95, 2.6, "chilldown", fontsize=FS, color="0.3", ha="center", va="bottom")
    ax.set_xlim(0.4, 250)
    ax.set_ylim(0.01, 4.0)
    ax.set_xticks([1, 10, 100])
    ax.set_xticklabels(["1", "10", "100"])
    ax.set_yticks([])
    ax.minorticks_off()
    ax.set_xlabel(r"wall superheat $T_w-T_{\mathrm{sat}}$ [K]")
    ax.set_ylabel(r"wall heat flux $q''$ (log scale)")
    ax.set_title("(d) boiling curve at one station", loc="left")


def main():
    plt = P.style()
    fig = plt.figure(figsize=(P.W2, 3.05))
    gs = fig.add_gridspec(3, 2, width_ratios=[1.8, 1], height_ratios=[0.7, 0.72, 0.72], hspace=0.42, wspace=0.22)
    aT = fig.add_subplot(gs[0, 0])
    aV = fig.add_subplot(gs[1, 0], sharex=aT)
    aH = fig.add_subplot(gs[2, 0], sharex=aT)
    aB = fig.add_subplot(gs[:, 1])

    z = np.linspace(0, 10, 500)
    Tsat, Tmfb, Tw0 = 90.0, 135.0, 290.0
    with np.errstate(invalid="ignore"):
        Tw = np.where(z < Z1, Tsat + 1.0,
                      np.where(z < Z2, Tsat + 1.0 + 6.0 * ((z - Z1) / (Z2 - Z1)) ** 2,
                               np.where(z < Z3, Tsat + 7 + (Tmfb - Tsat - 7) * ((z - Z2) / (Z3 - Z2)) ** 1.5,
                                        Tw0 - (Tw0 - Tmfb) * np.exp(-(z - Z3) / 2.6))))
    aT.plot(z, Tw, "k-", lw=1.2)
    aT.axhline(Tsat, color="0.5", ls=":", lw=0.7)
    aT.axhline(Tmfb, color="0.5", ls="--", lw=0.7)
    aT.text(9.95, Tsat - 8, r"$T_{\mathrm{sat}}$", ha="right", va="top", fontsize=FS, color="0.3")
    aT.text(9.95, Tmfb + 5, r"$T_{\mathrm{MFB}}$", ha="right", va="bottom", fontsize=FS, color="0.3")
    for a_, b_, lab in ZONES:
        circled(aT, 0.5 * (a_ + b_), 318, lab)
    aT.set_ylim(20, 365)
    aT.set_yticks([100, 200, 300])
    aT.set_ylabel(r"$T_w$ [K]")
    aT.tick_params(labelbottom=False, bottom=False)
    aT.set_title("(a) wall temperature along the line at one instant", loc="left")

    aH.set_xlim(0, 10)
    for ax in (aV, aH):
        ax.set_ylim(*YLIM)
    axisymmetric(fig, aV)
    horizontal(fig, aH)
    for ax, t in ((aV, "(b) low gravity or vertical flow"),
                  (aH, "(c) horizontal flow in 1 g: liquid runs ahead along the bottom")):
        ax.set_ylim(*YLIM)
        ax.set_yticks([])
        ax.tick_params(bottom=False, labelbottom=False)
        ax.set_title(t, loc="left", pad=2)
        for s in ax.spines.values():
            s.set_visible(False)
    for ax in (aV, aH):
        ax.add_patch(FancyArrowPatch((0.1, 0.5), (0.5, 0.5), arrowstyle="-|>", mutation_scale=7, color="white",
                                     lw=0.9, zorder=7))
    for ax in (aT, aV, aH):
        zone_lines(ax)
    aH.set_xlim(0, 10)
    aH.set_xlabel(r"distance along the line (flow direction $\rightarrow$)", labelpad=2)

    boiling_curve(aB)
    P.save(plt, fig, "G0_regimes")


if __name__ == "__main__":
    main()
