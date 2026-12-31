"""Static figures of P11, "A Signal on a Background, and How a Collaboration
Checks It" (course 2027).

Family p11: public/figures/viz_p11_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p11

Every number is counted or fitted here from the 91 583 masses of
lectures/workbook/docs/data/D0_KPi.csv (LHCb, CERN Open Data record 401; its
SHA-256 is checked) with the counting and fitting functions of the week's
data script, figures/src/data2027/p11_11_a_signal_on_a_background.py
(count, hist, fit_peak: SciPy's curve_fit), and compared with what that
script wrote to lectures/content/data2027/p11.json; a difference stops the
build (_same). The published numbers of slide "Two Results Corrected After
Publication" are those of p11.json (pub.*) and of the slide.

Colours, the same in every figure of the week (and to be used by the week's
demos): the counts in the text colour; the signal (the peak, the signal
window) in C1; the background (the line under the peak, a count of
background alone and its Gaussian) in C2; the model, background + peak, in
C4; the one bin, miss or group a slide reads out in the accent (C1: the
style guide's colour for the thing discussed; no figure that marks one also
draws the signal; mint read as 'passed', review 2 of 31 Dec 2026); the
world average in C6; sidebands, bands of ± and reference lines in the dim grey.

The slide of each figure: opening 4, candidate 6, range 7, sqrtn 8, regions
10, bkg_only 16, empty_window 19, tail 21, components_1..3 26, miss_pull 29,
valley 31, selections 43, review_chain 45, halves_1..2 47, pt_quarters 48,
corrected 50; For the Curious: two_gauss, groups20, stopping.
"""
import functools
import importlib.util
import itertools
import json
import math

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = {k: v for k, v in json.loads((DATA / "p11.json").read_text()).items()
       if not k.startswith("_")}

SIG, BKG, SUM = ex.SIGNAL, ex.BACKGROUND, ex.SUM
MARK = style.ACCENT   # not ex.MARKED (C3, mint): see the docstring
WORLD = style.C6
M_LABEL = r"$m(K^{-}\pi^{+})$ (MeV/$c^{2}$)"
UNIT = "MeV/$c^{2}$"


def per(width):
    return f"candidates per {width:g} {UNIT}"


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None):
    """Stop if a number drawn here is not the number of p11.json."""
    stored = num(key)
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:      # as many decimals as the stored value prints
        digits = max((len(str(v).partition(".")[2]) for v in np.ravel(s).tolist()), default=0)
        tol = 0.5001 * 10 ** -digits
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p11_figures: {key} is {stored} in p11.json, computed {computed}")
    return computed


def _box_of_first(fig, first):
    """The states of a figure shown by clicks share one box on the slide:
    scripts/measure-figures.mjs measures the first state only (sizes.json),
    so the later states are drawn at that size too and nothing moves."""
    if first in style.SIZES:
        fig.set_size_inches(*style.SIZES[first])


@functools.cache
def script():
    """The week's data script as a module: its count(), hist() and fit_peak()
    are the procedure of the slides, used here unchanged."""
    path = style.ROOT / "figures" / "src" / "data2027" / "p11_11_a_signal_on_a_background.py"
    spec = importlib.util.spec_from_file_location("p11_data_script", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@functools.cache
def table():
    """The four columns of the file: M, PT, TAU, IPCHI2."""
    d = script()
    if d.sha256(d.CSV) != d.CSV_SHA:
        raise AssertionError(f"p11_figures: {d.CSV} is not the file of record 401")
    tab = np.loadtxt(d.CSV, delimiter=",", skiprows=1)
    _same(len(tab), "file.rows")
    return tab.T


def masses():
    return table()[0]


@functools.cache
def best():
    """The fit as fixed: 45 bins of 2 MeV/c² from 1820 to 1910, a Gaussian
    on a line."""
    d = script()
    x, n = d.hist(masses())
    f = d.fit_peak(x, n)
    for value, key in zip(f["p"], ("fit.N_sig", "fit.mu", "fit.sigma", "fit.a", "fit.b")):
        _same(value, key)
    _same(f["chi2"], "fit.chi2"), _same(len(x), "fit.bins")
    return x, n, f


def edges_of(x):
    step = x[1] - x[0]
    return np.append(x - step / 2, x[-1] + step / 2)


def parts(p, width=2.0):
    """The two parts of the fitted model as functions of the mass."""
    d = script()
    n_sig, mu, sigma, a, b = p[:5]
    return [("background, a line", lambda v: a * (np.asarray(v, float) - d.REF) + b, "background"),
            ("peak, a Gaussian", lambda v: d.gauss_line(np.asarray(v, float), n_sig, mu, sigma,
                                                         0.0, 0.0, width), "signal")]


def _bands(ax, top, *, names=True, widths=False):
    """The signal window and the two sidebands as bands; their names at
    the height `top`."""
    d = script()
    ax.axvspan(*d.WINDOW, color=SIG, alpha=0.16, lw=0, zorder=0)
    for sb in (d.SB_LO, d.SB_HI):
        ax.axvspan(*sb, color=style.DIM, alpha=0.30, lw=0, zorder=0)
    if not names:
        return

    def name(span, text, colour, y):
        extra = f"\n{span[0]:.0f}–{span[1]:.0f}" if widths else ""
        ax.text(sum(span) / 2, y, text + extra, color=colour, fontsize=ex.TEXT_PT, ha="center",
                va="top", linespacing=1.25)

    name(d.WINDOW, "signal window", SIG, top[0])
    name(d.SB_LO, "sideband", style.FG2, top[1])
    name(d.SB_HI, "sideband", style.FG2, top[1])


def _short_box(fig, axes):
    """A figure for a box under 200 px high (a table and a caption share its
    slide): the pads of the layout, the ticks and the labels are cut, the
    ticks are 3 pt long (a number stands in the lowest row) and none point in
    from the top, where a line of text stands. The type keeps its sizes."""
    fig.get_layout_engine().set(h_pad=1 / 72, w_pad=3 / 72, hspace=0, wspace=0.04)
    for ax in axes:
        ax.tick_params(axis="x", which="both", top=False, pad=3, length=3)
        ax.tick_params(axis="y", which="both", left=False, right=False, pad=4)
        ax.xaxis.set_minor_locator(plt.NullLocator())
        ax.yaxis.set_minor_locator(plt.NullLocator())
        ax.xaxis.labelpad = 1


# ---- slide 4 ----------------------------------------------------------------------

def _opening():
    """The first 100 rows in 14 bins of 8 MeV/c² and all rows in bins of
    2 MeV/c², each count ± √n, with the window and the sidebands."""
    d = script()
    m = masses()
    c100, call = d.count(m[:100]), d.count(m)
    _same(c100["nw"], "first100.window"), _same(c100["nb"], "first100.N_bkg")
    _same(call["nw"], "all.window"), _same(call["nb"], "all.N_bkg")
    fig, (left, right) = plt.subplots(1, 2, figsize=ex.WIDE)
    e8 = np.arange(1808, 1920.001, 8)
    h8, _ = np.histogram(m[:100], e8)
    _same(h8, "first100.hist8")
    assert h8.tolist() == [1, 4, 9, 6, 4, 9, 16, 10, 12, 5, 10, 5, 7, 2]
    ex.count_points(left, 0.5 * (e8[:-1] + e8[1:]), h8, ms=5)
    e2 = np.arange(1808, 1920.001, 2)
    h2, _ = np.histogram(m, e2)
    ex.count_points(right, 0.5 * (e2[:-1] + e2[1:]), h2, ms=3.2)
    for ax, top, width in ((left, 25.5, 8), (right, 4900, 2)):
        ax.set(xlim=(1808, 1920), ylim=(0, top), xlabel=M_LABEL, ylabel=per(width))
        _bands(ax, (0.975 * top, 0.975 * top))
        ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    style.panel_label(left, "first 100 candidates")
    style.panel_label(right, f"all {style.thousands(len(m))}")
    style.save(fig, "viz_p11_opening")


# ---- slide 6 ----------------------------------------------------------------------

def _particle(ax, x, y, base, sup, *, colour, size=17):
    """A particle's name with its charge raised (Space Grotesk has no
    superscript signs): the charge starts where the letter ends."""
    t = style.dtext(ax, x, y, base, size=size, color=colour, kind="bold")
    box = t.get_window_extent(ax.figure.canvas.get_renderer())
    right = ax.transData.inverted().transform((box.x1, box.y0))[0]
    style.dtext(ax, right + 0.06 * size, y - 0.40 * size, sup, size=0.72 * size, color=colour,
                kind="bold")


def _diagram_box(name, w, h):
    """The canvas of a diagram in diagram units (style.PX, 90 to the inch):
    the box the slide gives it (sizes.json) when measured, else w x h. A
    stage deck measures its boxes at 120 px per inch (scripts/measure-
    figures.mjs), so a box has fewer units than slide pixels and the text,
    set in units, reads a third larger on the slide."""
    if name in style.SIZES:
        return tuple(round(v / style.PX) for v in style.SIZES[name])
    return w, h


def _candidate():
    """Two candidates: a K⁻π⁺ pair from the decay of a D⁰ that flew a few
    millimetres from the collision, and a pair of tracks from the collision
    itself; one above the other, each named on the left. The mass of the
    pair is computed the same way for both (the slide's caption)."""
    W, H = _diagram_box("viz_p11_candidate", 693, 300)
    fig, ax = style.diagram(W, H)
    others = (76, 104, 128, 152, 171, 189, 207, 229, 256, 284)     # degrees, the other tracks
    row = H / 2
    x_name = 18                              # the names start under the slide's title
    x0 = max(340, 0.5 * W)                   # the collision; the names on its left
    reach = W - 40 - x0                      # room for the tracks on its right

    def collision(x, y, lengths):
        ax.plot([x - 70, W - 4], [y, y], color=style.HAIR, lw=1.0 * style.PX_PT, zorder=1)
        for ang, r in zip(others, lengths):
            t = math.radians(ang)
            r *= 0.62
            ax.plot([x, x + r * math.cos(t)], [y, y - r * math.sin(t)], color=style.DIM,
                    lw=1.0 * style.PX_PT, alpha=0.7, zorder=1)
        ax.plot(x, y, "o", ms=7 * style.PX_PT, color=style.FG, zorder=6)
        style.dtext(ax, x + 10, y + 20, "collision", size=13, color=style.FG2)

    def track(a, ang, length, colour):
        t = math.radians(ang)
        b = (a[0] + length * math.cos(t), a[1] - length * math.sin(t))
        ax.plot([a[0], b[0]], [a[1], b[1]], color=colour, lw=2.4 * style.PX_PT, zorder=5,
                solid_capstyle="round")
        return b

    # signal: the D⁰ flies from the collision to where it decays
    y0 = 0.60 * row
    collision(x0, y0, (46, 52, 58, 70, 96, 84, 66, 60, 44, 40))
    style.dtext(ax, x_name, y0 - 8, "signal", size=17, color=SIG, kind="bold")
    style.dtext(ax, x_name, y0 + 15, "the pair comes from a D⁰", size=14, color=style.FG2)
    decay = (x0 + 0.25 * reach, y0 - 15)
    ax.plot([x0, decay[0]], [y0, decay[1]], color=SIG, lw=2.0 * style.PX_PT, ls=(0, (3, 3)),
            zorder=5)
    ax.plot(*decay, "o", ms=6 * style.PX_PT, mfc=style.BG, mec=SIG, mew=1.6 * style.PX_PT,
            zorder=7)
    style.dtext(ax, x0 + 16, y0 - 36, "D⁰, a few mm", size=13, color=SIG)
    length = 0.75 * reach
    ang_k = min(15.0, math.degrees(math.atan((y0 - 15 - 16) / length)))  # stays on the canvas
    k = track(decay, ang_k, length / math.cos(math.radians(ang_k)), SIG)
    p = track(decay, -8, length / math.cos(math.radians(8)), SIG)
    low = p[1]
    _particle(ax, k[0] + 9, k[1] + 6, "K", "−", colour=SIG)
    _particle(ax, p[0] + 9, p[1] + 6, "π", "+", colour=SIG)
    # background: two tracks of the collision itself
    y1 = row + 0.55 * row
    collision(x0, y1, (40, 44, 60, 84, 74, 96, 70, 58, 46, 40))
    style.dtext(ax, x_name, y1 - 8, "background", size=17, color=BKG, kind="bold")
    t = style.dtext(ax, x_name, y1 + 15, "two tracks of the collision itself", size=14,
                    color=style.FG2)
    end = t.get_window_extent(fig.canvas.get_renderer()).x1 / fig.dpi / style.PX
    assert end <= x0 - 66, "candidate: the name runs into the collision's tracks"
    k = track((x0, y1), 9, reach / math.cos(math.radians(9)), BKG)
    p = track((x0, y1), -8, reach / math.cos(math.radians(8)), BKG)
    assert k[1] - low >= 36, "candidate: the two pairs run into each other"
    _particle(ax, k[0] + 9, k[1] + 6, "K", "−", colour=BKG)
    _particle(ax, p[0] + 9, p[1] + 6, "π", "+", colour=BKG)
    assert ang_k >= 10, "candidate: the K⁻ and π⁺ of the D⁰ too close together"
    assert y1 + reach * math.tan(math.radians(8)) <= H - 4, "candidate: the π⁺ leaves the canvas"
    style.save(fig, "viz_p11_candidate")


# ---- slide 7 ----------------------------------------------------------------------

def _range():
    """All masses in bins of 1 MeV/c² from 1800 to 1930; under it the file's
    whole range, 1760 to 2460, with the two far rows."""
    m = masses()
    lo, hi = _same(float(m.min()), "m.min"), _same(float(m.max()), "m.max")
    inside = int(((m >= 1815) & (m < 1915)).sum())
    _same(inside, "m.n_1815_1915"), _same(len(m) - inside, "m.n_outside_1815_1915")
    edges = np.arange(1800, 1930.001, 1)
    h, _ = np.histogram(m, edges)
    assert h.sum() == len(m) - 2            # all rows but the two far ones
    fig, (ax, strip) = plt.subplots(2, 1, figsize=ex.WIDE, height_ratios=(3.9, 1))
    ex.count_points(ax, 0.5 * (edges[:-1] + edges[1:]), h, ms=2.6)
    top = 2750
    for v in (1815, 1915):
        ax.plot([v, v], [0, 0.86 * top], color=style.DIM, lw=1.1, ls="--", zorder=1)
        ax.text(v, 0.88 * top, f"{v}", color=style.FG2, fontsize=ex.TEXT_PT, ha="center",
                va="bottom")
    ax.annotate("", xy=(1915, 0.80 * top), xytext=(1815, 0.80 * top),
                arrowprops=dict(arrowstyle="<->", color=style.FG2, lw=1.0, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    ax.text(1865, 0.815 * top, f"{style.thousands(inside)} rows", color=style.FG2,
            fontsize=ex.TEXT_PT, ha="center", va="bottom")
    ax.set(xlim=(1800, 1930), ylim=(0, top), ylabel=per(1))
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    # the strip: the whole range of the file
    strip.set(xlim=(1760, 2460), ylim=(0, 1), xlabel=M_LABEL)
    strip.set_yticks([])
    for side in ("left", "right", "top"):
        strip.spines[side].set_visible(False)
    strip.add_patch(plt.Rectangle((1800, 0.06), 130, 0.42, fc=style._tint(style.FG, 0.35),
                                  ec=style.FG, lw=0.8, zorder=3))
    strip.text(1942, 0.27, f"1800–1930, drawn above: {style.thousands(len(m) - 2)} rows",
               color=style.FG2, fontsize=11.5, ha="left", va="center")
    strip.plot(lo, 0.27, "o", ms=6, mfc=style.BG, mec=MARK, mew=1.6, zorder=4, clip_on=False)
    strip.text(1760, 0.62, f"one row at {lo:.1f}", color=MARK, fontsize=11.5, ha="left",
               va="bottom")
    strip.plot(hi, 0.27, "o", ms=6, mfc=style.BG, mec=MARK, mew=1.6, zorder=4, clip_on=False)
    strip.annotate(f"one row at {hi:.1f}", xy=(hi, 0.27), xytext=(-9, 0),
                   textcoords="offset points", color=MARK, fontsize=11.5, ha="right", va="center")
    style.save(fig, "viz_p11_range")


# ---- slide 8 ----------------------------------------------------------------------

def _sqrtn():
    """The count of bin 1860-1862 in each of the file's 61 blocks of 1500
    rows, the band mean ± √mean, and the first block's 64 ± 8."""
    m = masses()
    k = np.array([int(((b >= 1860) & (b < 1862)).sum())
                  for b in (m[i * 1500:(i + 1) * 1500] for i in range(len(m) // 1500))])
    _same(len(k), "sqrtn.blocks"), _same(k[0], "sqrtn.first_block")
    _same(k.min(), "sqrtn.min"), _same(k.max(), "sqrtn.max")
    mean = _same(float(k.mean()), "sqrtn.mean")
    root = _same(math.sqrt(mean), "sqrtn.sqrt_mean")
    within = np.abs(k - mean) <= root
    _same(int(within.sum()), "sqrtn.within")
    block = np.arange(1, len(k) + 1)
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.axhspan(mean - root, mean + root, color=style.DIM, alpha=0.28, lw=0, zorder=0)
    ax.axhline(mean, color=style.FG2, lw=1.1, zorder=1)
    rest = np.arange(len(k)) > 0
    ax.plot(block[rest & within], k[rest & within], "o", color=style.FG, ms=5.5, zorder=4,
            label=f"inside the band: {int(within.sum())} of {len(k)}")
    ax.plot(block[rest & ~within], k[rest & ~within], "o", mfc=style.BG, mec=style.FG, mew=1.3,
            ms=5.5, zorder=4, label=f"outside: {int((~within).sum())} of {len(k)}")
    ax.errorbar(block[0], k[0], yerr=math.sqrt(k[0]), fmt="o", mfc=style.BG, mec=SIG, ecolor=SIG,
                ms=6.5, mew=1.6, elinewidth=1.6, capsize=4, capthick=1.6, zorder=5)
    ax.annotate(f"first block: {k[0]} ± {math.sqrt(k[0]):.1f}",
                xy=(block[0], k[0] + math.sqrt(k[0])), xytext=(8, 0), textcoords="offset points",
                color=SIG, fontsize=ex.TEXT_PT, ha="left", va="center")
    ex.halo(ax.text(61.6, mean + root + 0.9, f"{mean:.1f} ± {root:.1f}", color=style.FG2,
                    fontsize=ex.TEXT_PT, ha="right", va="bottom", zorder=7), 3)
    ax.legend(loc="lower left", fontsize=11, handletextpad=0.2, ncols=2, columnspacing=1.2)
    ax.set(xlabel="block of 1500 rows", ylabel=f"candidates in 1860–1862 {UNIT}",
           xlim=(-0.5, 62.5), ylim=(28, 80))
    ax.set_xticks([1, 10, 20, 30, 40, 50, 61])
    style.save(fig, "viz_p11_sqrtn")


# ---- slide 10 ---------------------------------------------------------------------

def _regions():
    """All rows in bins of 2 MeV/c², with the signal window 1841-1889 and
    the sidebands 1816-1836 and 1894-1914; the gaps are left unshaded."""
    d = script()
    m = masses()
    assert (d.WINDOW, d.SB_LO, d.SB_HI) == ((1841.0, 1889.0), (1816.0, 1836.0), (1894.0, 1914.0))
    call = d.count(m)
    _same(call["nw"], "all.window"), _same(call["nl"] + call["nu"], "all.sidebands")
    e2 = np.arange(1808, 1920.001, 2)
    h2, _ = np.histogram(m, e2)
    fig, ax = plt.subplots(figsize=ex.WIDE)
    top = 6400                               # three lines of names clear the peak's top
    ex.count_points(ax, 0.5 * (e2[:-1] + e2[1:]), h2, ms=3.6)
    _bands(ax, (0, 0), names=False)
    for span, text, colour, y in ((d.WINDOW, "signal window", SIG, 0.965 * top),
                                  (d.SB_LO, "lower sideband", style.FG2, 0.965 * top),
                                  (d.SB_HI, "upper sideband", style.FG2, 0.965 * top)):
        ax.text(sum(span) / 2, y, f"{text}\n{span[0]:.0f}–{span[1]:.0f}\n"
                f"{span[1] - span[0]:.0f} wide", color=colour, fontsize=ex.TEXT_PT, ha="center",
                va="top", linespacing=1.3)
    ax.set(xlim=(1808, 1920), ylim=(0, top), xlabel=M_LABEL, ylabel=per(2))
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    style.save(fig, "viz_p11_regions")


# ---- slide 16 ---------------------------------------------------------------------

def _bkg_only():
    """The count in the upper sideband in each of the file's 305 blocks of
    300 rows, as a histogram, and the Gaussian of centre 43.6 and width
    √43.6 = 6.6."""
    d = script()
    m = masses()
    k = np.array([int(d.inside(m[i * 300:(i + 1) * 300], *d.SB_HI).sum())
                  for i in range(len(m) // 300)])
    _same(len(k), "bkgonly.blocks"), _same(k.min(), "bkgonly.min"), _same(k.max(), "bkgonly.max")
    mu = _same(float(k.mean()), "bkgonly.mean")
    sigma = _same(math.sqrt(mu), "bkgonly.sqrt_mean")
    within = _same(int((np.abs(k - mu) <= sigma).sum()), "bkgonly.within")
    width = 2
    edges = np.arange(21.5, 61.6, width)
    counts, _ = np.histogram(k, edges)
    assert counts.sum() == len(k)
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.stairs(counts, edges, fill=True, color=style.FG, alpha=0.14, lw=0, zorder=2)
    ax.stairs(counts, edges, color=style.FG, lw=1.3, zorder=3,
              label=f"{len(k)} blocks of 300 rows")
    t = np.linspace(edges[0], edges[-1], 400)

    def gauss(v):
        return len(k) * width * np.exp(-(v - mu) ** 2 / (2 * sigma ** 2)) / (
            sigma * math.sqrt(2 * math.pi))

    one = np.abs(t - mu) <= sigma
    ax.fill_between(t[one], gauss(t[one]), color=BKG, alpha=0.22, lw=0, zorder=1)
    ax.plot(t, gauss(t), color=BKG, lw=2, zorder=4,
            label=f"Gaussian: $\\mu$ = {mu:.1f}, $\\sigma$ = {sigma:.1f}")
    top = 1.42 * max(counts.max(), gauss(mu))
    y = 0.24 * gauss(mu)
    ax.annotate("", xy=(mu + sigma, y), xytext=(mu - sigma, y),
                arrowprops=dict(arrowstyle="<->", color=style.FG, lw=1.1, shrinkA=0, shrinkB=0,
                                mutation_scale=10), zorder=6)
    ex.halo(ax.text(mu, y + 0.035 * gauss(mu), f"{mu:.1f} ± {sigma:.1f}:\n{within} of {len(k)}",
                    color=style.FG, fontsize=ex.TEXT_PT, ha="center", va="bottom",
                    linespacing=1.25, zorder=7), 2.5)
    ax.legend(loc="upper left", fontsize=11, handlelength=1.5)
    ax.set(xlabel=f"candidates in 1894–1914 {UNIT}, per block",
           ylabel=f"blocks per {width} candidates", xlim=(edges[0], edges[-1]), ylim=(0, top))
    style.save(fig, "viz_p11_bkg_only")


# ---- slide 19 ---------------------------------------------------------------------

def _empty_window():
    """z of a window with no D⁰, 1899-1909 MeV/c² with the sidebands
    1894-1899 and 1909-1914, in the file's 305 blocks of 300 rows: divided
    by √N_bkg alone, and with the ± of N_bkg in the squares. The Gaussian of
    centre 0 and width 1 in both; the blocks above 3 in the marked colour."""
    d = script()
    m = masses()
    rows = []
    for i in range(len(m) // 300):
        q = m[i * 300:(i + 1) * 300]
        seen = int(d.inside(q, 1899, 1909).sum())
        side = int(d.inside(q, 1894, 1899).sum() + d.inside(q, 1909, 1914).sum())
        rows.append(((seen - side) / math.sqrt(side), (seen - side) / math.sqrt(2 * side)))
    rows = np.array(rows)
    _same(len(rows), "empty.blocks")
    width = 0.5
    edges = np.arange(-4, 5.51, width)
    fig, axes = plt.subplots(1, 2, figsize=ex.WIDE, sharey=True)
    t = np.linspace(-4, 5.5, 500)
    curve = len(rows) * width * np.exp(-0.5 * t ** 2) / math.sqrt(2 * math.pi)
    for ax, z, tag, name in ((axes[0], rows[:, 0], "exact", "divided by $\\sqrt{N_{\\mathrm{bkg}}}$"),
                             (axes[1], rows[:, 1], "z",
                              "divided by $\\sqrt{N_{\\mathrm{bkg}} + \\sigma_{\\mathrm{bkg}}^2}$")):
        scatter = _same(float(z.std(ddof=1)), f"empty.{tag}_scatter")
        above = _same(int((z > 3).sum()), f"empty.{tag}_above3")
        # a z of exactly 3 belongs to the bin that ends at 3
        counts = np.histogram(-z, -edges[::-1])[0][::-1]
        assert counts.sum() == len(z)
        ax.stairs(counts, edges, fill=True, color=style.FG, alpha=0.14, lw=0, zorder=2)
        ax.stairs(counts, edges, color=style.FG, lw=1.3, zorder=3,
                  label=f"{len(z)} blocks of 300 rows")
        far = np.where(edges[:-1] >= 3, counts, 0)
        assert far.sum() == above
        ax.stairs(far, edges, fill=True, color=MARK, alpha=0.75, lw=0, zorder=4)
        ax.plot(t, curve, color=BKG, lw=2, zorder=5, label="Gaussian of width 1")
        ax.plot([3, 3], [0, 62], color=style.DIM, lw=1.1, ls="--", zorder=1)
        ax.text(3.12, 36, f"above 3:\n{above} of {len(z)}", color=MARK, fontsize=ex.TEXT_PT,
                ha="left", va="top", linespacing=1.3)
        ax.text(0.035, 0.94, f"scatter {scatter:.2f}", color=style.FG, fontsize=ex.TEXT_PT + 1,
                transform=ax.transAxes, ha="left", va="top")
        style.panel_label(ax, name)
        ax.set(xlabel="$z$ of a window with background alone", xlim=(-4, 5.5), ylim=(0, 98))
        ax.set_xticks(range(-4, 6), [style.thousands(k) for k in range(-4, 6)])
    axes[0].set_ylabel(f"blocks per {width:g} in $z$")
    axes[1].legend(loc="upper right", fontsize=11, handlelength=1.5)
    style.save(fig, "viz_p11_empty_window")


# ---- slide 21 ---------------------------------------------------------------------

def _tail():
    """What seen − expected does for a window that holds background alone:
    a Gaussian of centre 0 and width √(40.8 + 7.0²) = 9.5 (the window's own
    scatter and the ± of the 40.8 in squares: the scatter of the difference
    n − N_bkg), with the area from the first 100 rows' excess, 57 − 40.8 =
    16.2, upward filled."""
    d = script()
    c100 = d.count(masses()[:100])
    nb = _same(c100["nb"], "first100.N_bkg")
    excess = _same(c100["ns"], "first100.N_sig")
    sigma = _same(math.hypot(math.sqrt(nb), c100["nb_err"]), "first100.sqrt_bkg_plus_err")
    z = _same(c100["z"], "first100.z")
    assert c100["nw"] == 57 and f"{nb:.1f} {excess:.1f} {sigma:.1f} {z:.1f}" == "40.8 16.2 9.5 1.7"
    fig = ex.tail_area(0.0, sigma, excess,
                       xlabel="seen − expected, background alone (candidates)",
                       ylabel="density (per candidate)",
                       zlabel=rf"$z$ = ($n$ − $N_{{\mathrm{{bkg}}}}$) ÷ {sigma:.1f}",
                       observed_label=(f"{c100['nw']} − {nb:.1f} = {excess:.1f},"
                                       f" $z$ = {z:.1f}"),
                       centre_label=rf"centre 0, $\sigma$ = {sigma:.1f}",
                       inset=[0.735, 0.34, 0.245, 0.56], size=ex.WIDE)
    style.save(fig, "viz_p11_tail")


# ---- slide 45 ---------------------------------------------------------------------

REVIEW = (
    ("analysis note", "written by the analysts",
     "every selection, fit, check and number; the code"),
    ("working group", "colleagues on the same topic",
     "the method, in talks, step by step"),
    ("reviewers", "members outside the analysis",
     "the note, line by line; more checks asked for"),
    ("whole collaboration", "every member may comment",
     "the result and the text of the paper"),
    ("journal referees", "physicists chosen by the journal",
     "the paper, before it is published"),
)
OPENED_AFTER = 3     # the window is opened once the reviewers accept the method


def _review_chain():
    """The review of a result as a chain read from the top: five stages on
    one rail, each a mark with its name and who reads at that stage, and what
    is read or checked beside it; a line across the chain where the signal
    window is opened. Laid out in the box the slide gives it (_diagram_box),
    text 16 units; no boxes, so five two-line rows keep air between them in
    a box some 290 units high."""
    W, H = _diagram_box("viz_p11_review_chain", 693, 300)
    fig, ax = style.diagram(W, H)
    top, head, extra, foot = 6, 24, 28, 6      # air above, the column heads, the opening, air below
    row = min(58, (H - top - head - extra - foot) / len(REVIEW))
    assert row >= 43, f"review_chain: rows of {row:.0f} units are too close"
    r = fig.canvas.get_renderer()
    rail, x_name = 8, 28

    def right(t):
        return t.get_window_extent(r).x1 / fig.dpi / style.PX

    def width(text, size, kind=None):
        t = style.dtext(ax, 0, 0, text, size=size, **({"kind": kind} if kind else {}))
        w = right(t)
        t.remove()
        return w

    # the names as narrow as the widest name or reader, the rest for what is read
    x_what = x_name + 22 + max(max(width(st, 16, "bold"), width(wh, 14)) for st, wh, _ in REVIEW)
    style.dtext(ax, x_name, top + 10, "stage, who reads", size=14, color=style.DIM)
    style.dtext(ax, x_what, top + 10, "what is read or checked", size=14, color=style.DIM)
    y = top + head
    centres = []
    for k, (stage, who, what) in enumerate(REVIEW, start=1):
        mid = y + row / 2
        centres.append(mid)
        style.dtext(ax, x_name, mid - 9, stage, size=16, kind="bold", va="center")
        style.dtext(ax, x_name, mid + 10, who, size=14, color=style.FG2, va="center")
        b = style.dtext(ax, x_what, mid, what, size=16, va="center")
        assert right(b) <= W - 2, f"review_chain: row {k} is too long"
        y += row
        if k == OPENED_AFTER:
            opened = y + extra / 2
            t = style.dtext(ax, x_name, opened, "the window is opened once the method is accepted",
                            size=16, color=style.ACCENT, va="center")
            assert right(t) + 12 <= W - 40, "review_chain: the line of the opening is too long"
            ax.plot([right(t) + 12, W - 2], [opened, opened], color=style.ACCENT,
                    lw=1.2 * style.PX_PT, ls=(0, (4, 3)))
            y += extra
    assert y <= H - foot + 1, f"review_chain: {y:.0f} of {H}"
    for a, b in zip(centres, centres[1:]):
        style.darrow(ax, (rail, a + 9), (rail, b - 8), head=7)
    for mid in centres:
        ax.plot(rail, mid, "o", ms=9 * style.PX_PT, mfc=style.BG, mec=style.FG,
                mew=1.6 * style.PX_PT, zorder=5)
    style.save(fig, "viz_p11_review_chain")


# ---- slide 26 ---------------------------------------------------------------------

FIT_YLIM = (0, 4300)


def _components(layers):
    """The 45 counts with ± √n; then the background line; then the Gaussian
    on it and the sum. One canvas: nothing moves between the states."""
    x, n, f = best()
    assert [f"{v:.3f}" for v in f["p"]] == ["20992.801", "1864.472", "7.645", "-1.508", "1414.085"]
    fig = ex.fit_components_and_tail(edges_of(x), n, parts(f["p"]), layers=layers, pulls=False,
                                     xlabel=M_LABEL, ylabel=per(2), ylim=FIT_YLIM)
    _box_of_first(fig, "viz_p11_components_1")
    style.save(fig, f"viz_p11_components_{layers + 1}")


# ---- slide 29 ---------------------------------------------------------------------

def _miss_pull():
    """The fit with its parts, the bin 1862-1864 read out (the background's
    and the peak's share, the count against the model enlarged), and the
    pulls of the 45 bins under it."""
    x, n, f = best()
    k = int(np.argmax(np.abs(f["pulls"])))
    assert x[k] == 1863.0 and n[k] == 3746
    fig = ex.fit_components_and_tail(
        edges_of(x), n, parts(f["p"]), xlabel=M_LABEL, ylabel=per(2), ylim=FIT_YLIM,
        sum_label="model", size=ex.SIDE,
        mark=dict(bin=k, zoom=(1860, 1866, 3330, 3900), inset=[0.665, 0.42, 0.315, 0.545]))
    drawn = fig._course_fit
    bkg = float(parts(f["p"])[0][1](x[k]))
    _same(bkg, "bin1863.background"), _same(drawn["model"][k] - bkg, "bin1863.peak")
    _same(drawn["model"][k], "bin1863.model"), _same(n[k] - drawn["model"][k], "bin1863.miss")
    _same(drawn["pulls"][k], "bin1863.pull"), _same(drawn["pulls"][k], "fit.pull_max")
    assert f"{drawn['pulls'][k]:+.2f}" == "+2.91"
    _same(int((np.abs(drawn["pulls"]) <= 1).sum()), "fit.pulls_within1")
    _same(int((np.abs(drawn["pulls"]) <= 2).sum()), "fit.pulls_within2")
    style.save(fig, "viz_p11_miss_pull")


# ---- slide 31 ---------------------------------------------------------------------

def _valley():
    """χ² over μ and σ (the top of the peak and the line held at their
    fitted values) as contours at 100, 1000 and 10 000: the start at
    (1855, 12), three steps of η = 0.001, the bottom."""
    d = script()
    x, n, f = best()
    n_sig, mu, sigma, a, b = f["p"]
    top = _same(n_sig * 2 / (sigma * math.sqrt(2 * math.pi)), "fit.top")
    line = a * (x - d.REF) + b
    nn = n.astype(float)

    def chi2(m_, s_):
        m_, s_ = np.asarray(m_, float), np.asarray(s_, float)
        return sum((ni - top * np.exp(-0.5 * ((xi - m_) / s_) ** 2) - li) ** 2 / ni
                   for xi, ni, li in zip(x, nn, line))

    def slopes(m_, s_):
        g = top * np.exp(-0.5 * ((x - m_) / s_) ** 2)
        w = -2 * (nn - g - line) / nn
        return float((w * g * (x - m_) / s_ ** 2).sum()), float((w * g * (x - m_) ** 2 / s_ ** 3).sum())

    path = [(1855.0, 12.0)]
    for _ in range(3):
        gm, gs = slopes(*path[-1])
        if len(path) == 1:
            _same(gm, "valley.slope_mu"), _same(gs, "valley.slope_sigma")
        path.append((path[-1][0] - 0.001 * gm, path[-1][1] - 0.001 * gs))
    _same(float(chi2(*path[0])), "valley.chi2_start")
    _same(path[1][0], "valley.step1_mu"), _same(path[1][1], "valley.step1_sigma")
    for i in (1, 2, 3):
        _same(float(chi2(*path[i])), f"valley.chi2_step{i}")
    _same(float(chi2(mu, sigma)), "valley.best_chi2")
    spaced = type("Spaced", (), {"format": staticmethod(lambda v: style.thousands(v))})
    fig = ex.surface_two_parameters(
        chi2, (1850, 1877), (4.2, 13.6), [100, 1000, 10000], fmt=spaced, label_levels=[1000, 10000],
        xlabel=rf"centre $\mu$ ({UNIT})", ylabel=rf"width $\sigma$ ({UNIT})",
        start=(*path[0], "start (1855, 12)"), start_at=(-14, 8, "left", "bottom"),
        steps=path[1:], lowest=(mu, sigma), size=(4.6, 3.9))
    ax = fig.axes[0]
    ex.halo(ax.annotate(f"({path[1][0]:.1f}, {path[1][1]:.1f})", xy=path[1], xytext=(7, 6),
                        textcoords="offset points", color=style.C1, fontsize=ex.TEXT_PT,
                        ha="left", va="bottom", zorder=9))
    lo_t, hi_t = 0.0, 3.0          # the contour of 100 is too small to carry its number
    for _ in range(50):
        mid = (lo_t + hi_t) / 2
        lo_t, hi_t = (mid, hi_t) if float(chi2(mu - mid, sigma + mid / 3)) < 100 else (lo_t, mid)
    ex.halo(ax.annotate("100", xy=(mu - hi_t, sigma + hi_t / 3), xytext=(-15, 15),
                        textcoords="offset points", color=style.FG, fontsize=11, ha="right",
                        va="bottom", zorder=9,
                        arrowprops=dict(arrowstyle="-", color=style.FG2, lw=0.8, shrinkA=1,
                                        shrinkB=0)))
    ex.halo(ax.annotate(f"({mu:.2f}, {sigma:.2f})", xy=(mu, sigma), xytext=(1866.0, 5.0),
                        color=style.C1, fontsize=ex.TEXT_PT, ha="left", va="center", zorder=9,
                        arrowprops=dict(arrowstyle="-", color=style.C1, lw=0.9, shrinkA=2,
                                        shrinkB=7)))
    ax.set_xticks([1850, 1855, 1860, 1865, 1870, 1875])
    style.save(fig, "viz_p11_valley")


# ---- slide 43 ---------------------------------------------------------------------

PT_CUTS = [0, 2800, 3000, 3200, 3500, 4000]
IP_CUTS = [np.inf, 50, 20, 10, 5]
TAU_CUTS = [-np.inf, 0.0002, 0.0003, 0.0005]


def _world(ax, lo, hi, *, label_x, below=False):
    """The world average of the D⁰ mass with its ± as a band; its text at
    label_x above the band (under it with below), or in the legend when
    label_x is None."""
    wa, err = _same(script().PDG_D0_MASS, "pub.pdg_d0_mass"), _same(script().PDG_D0_MASS_ERR,
                                                                  "pub.pdg_d0_mass_err")
    text = f"world average: {wa:.2f} ± {err:.2f}"
    ax.fill_between([lo, hi], wa - err, wa + err, color=WORLD, alpha=0.30, lw=0, zorder=1)
    ax.plot([lo, hi], [wa, wa], color=WORLD, lw=1.6, zorder=2,
            label=text if label_x is None else None)
    if label_x is not None:
        ax.text(label_x, wa - 1.5 * err if below else wa + 1.5 * err, text, color=WORLD,
                fontsize=ex.TEXT_PT, ha="left", va="top" if below else "bottom")
    return wa, err


def _selections():
    """The mass fitted under each of 6 x 5 x 4 = 120 selections of rows,
    sorted, each with its own ±; the mass with no cut; the world average."""
    d = script()
    m, pt, tau, ip = table()
    keep = tau != -100
    _same(int(keep.sum()), "sel.rows_nocut")
    f0 = d.fit_peak(*d.hist(m[keep]))
    mu0 = _same(f0["p"][1], "sel.mu_nocut")
    _same(f0["e"][1], "sel.mu_nocut_err")
    sel = []
    for cpt, cip, ctau in itertools.product(PT_CUTS, IP_CUTS, TAU_CUTS):
        fs = d.fit_peak(*d.hist(m[keep & (pt > cpt) & (ip < cip) & (tau > ctau)]))
        sel.append((fs["p"][1], fs["e"][1]))
    sel = np.array(sorted(sel))
    _same(len(sel), "sel.n"), _same(sel[0, 0], "sel.mu_min"), _same(sel[-1, 0], "sel.mu_max")
    _same(sel[:, 1].min(), "sel.err_min"), _same(sel[:, 1].max(), "sel.err_max")
    dist = np.abs(sel[:, 0] - mu0) / sel[:, 1]
    _same(int((dist <= 1).sum()), "sel.within1"), _same(int((dist <= 2).sum()), "sel.within2")
    fig, ax = plt.subplots(figsize=ex.WIDE)
    rank = np.arange(1, len(sel) + 1)
    lo, hi = -1.5, 122.5
    _world(ax, lo, hi, label_x=1.0, below=True)
    ax.plot([lo, hi], [mu0, mu0], color=style.FG2, lw=1.2, ls="--", zorder=2)
    ax.text(1.0, mu0 + 0.012, f"no cut: {mu0:.3f}", color=style.FG2, fontsize=ex.TEXT_PT,
            ha="left", va="bottom")
    ax.errorbar(rank, sel[:, 0], yerr=sel[:, 1], fmt="o", color=style.FG, ms=3.2, elinewidth=1.0,
                capsize=0, zorder=4)
    ax.set(xlabel="selection, sorted by its fitted mass", ylabel=rf"fitted mass $\mu$ ({UNIT})",
           xlim=(lo, hi), ylim=(1864.02, 1864.98))
    ax.set_xticks([1, 20, 40, 60, 80, 100, 120])
    ax.yaxis.set_major_formatter(plt.FormatStrFormatter("%.1f"))
    style.save(fig, "viz_p11_selections")


# ---- slide 47 ---------------------------------------------------------------------

def _halves(state):
    """The two halves of the file, 45 bins each with ± √n. State 1: no
    curve, the results empty. State 2: both fits with their parts, their
    pulls and their numbers."""
    d = script()
    m = masses()
    half = len(m) // 2
    fig, axes = plt.subplots(2, 2, figsize=ex.WIDE, height_ratios=(3.0, 1), sharex="col",
                             sharey="row")
    for col, (tag, rows, name) in enumerate((("half1", m[:half], "rows 1–45 791"),
                                             ("half2", m[half:], "rows 45 792–91 583"))):
        x, n = d.hist(rows)
        _same(len(rows), f"{tag}.rows")
        f = d.fit_peak(x, n)
        within2 = d.pull_counts(f["pulls"])[1]
        _same(f["p"][0], f"{tag}.N_sig"), _same(f["e"][0], f"{tag}.N_sig_err")
        _same(f["p"][1], f"{tag}.mu"), _same(f["e"][1], f"{tag}.mu_err")
        _same(within2, f"{tag}.pulls_within2")
        top, low = axes[0, col], axes[1, col]
        ex.fit_components_and_tail(edges_of(x), n, parts(f["p"]), layers=2 if state == 2 else 0,
                                   xlabel=M_LABEL, ylabel=per(2), ylim=(0, 2400), legend=False,
                                   axes=(top, low), ms=3.2)
        style.panel_label(top, name)
        show = state == 2
        left = [("$N_{\\mathrm{sig}}$ = ", style.pm(f["p"][0], f["e"][0], sig=3)),
                ("$\\mu$ = ", style.pm(f["p"][1], f["e"][1]))]
        right = [("pulls within ± 2:", ""), ("", f"{within2} of 45")]
        for at, ha, lines in ((0.035, "left", left), (0.965, "right", right)):
            for i, (what, value) in enumerate(lines):
                top.text(at, 0.94 - 0.125 * i, what + (value if show else ""), color=style.FG,
                         fontsize=11.5, transform=top.transAxes, ha=ha, va="top")
        if col:
            top.set_ylabel(""), low.set_ylabel("")
    fig.align_ylabels(axes[:, 0])
    _box_of_first(fig, "viz_p11_halves_1")
    style.save(fig, f"viz_p11_halves_{state}")


# ---- slide 48 ---------------------------------------------------------------------

def _pt_quarters():
    """The mass fitted in each quarter of PT, a row per quarter with the mass
    along the long side (the slide leaves a box some 180 px high, so the ±
    is drawn along its width): the bar is the ±, its number at the right. The
    fit of all rows and the world average as lines."""
    d = script()
    m, pt = table()[:2]
    cuts = np.quantile(pt, [0.25, 0.5, 0.75])
    _same(cuts, "ptq.edges"), _same(float(np.median(pt)), "pt.median")
    quarter = np.digitize(pt, cuts)
    mu_all = best()[2]["p"][1]
    fig, ax = plt.subplots(figsize=(9.4, 2.9))
    lo, hi = -0.55, 3.55
    wa, err = _same(d.PDG_D0_MASS, "pub.pdg_d0_mass"), d.PDG_D0_MASS_ERR
    ax.fill_betweenx([lo, hi], wa - err, wa + err, color=WORLD, alpha=0.30, lw=0, zorder=1)
    ax.plot([wa, wa], [lo, hi], color=WORLD, lw=1.6, zorder=2)
    ax.plot([mu_all, mu_all], [lo, hi], color=style.FG2, lw=1.2, ls="--", zorder=2)
    edge = [f"{v:.0f}" for v in cuts]
    names = [f"below {edge[0]}", f"{edge[0]}–{edge[1]}", f"{edge[1]}–{edge[2]}", f"above {edge[2]}"]
    x_text = 1865.33
    for k in range(4):
        f = d.fit_peak(*d.hist(m[quarter == k]))
        mu, e = _same(f["p"][1], f"ptq{k + 1}.mu"), _same(f["e"][1], f"ptq{k + 1}.mu_err")
        colour = MARK if k == 3 else style.FG
        assert mu + e < x_text - 0.05
        ax.errorbar(mu, 3 - k, xerr=e, fmt="o", color=colour, ms=6, capsize=4, elinewidth=1.6,
                    capthick=1.6, zorder=5)
        ax.text(x_text, 3 - k, f"{mu:.2f} ± {e:.2f}", color=colour, fontsize=ex.TEXT_PT,
                ha="left", va="center")
    # the two lines are named above the frame, each on its own side
    name = dict(xycoords=("data", "axes fraction"), textcoords="offset points",
                fontsize=ex.TEXT_PT, va="bottom")
    ax.annotate(f"all rows: {mu_all:.2f}", xy=(mu_all, 1), xytext=(0, 5), color=style.FG2,
                ha="right", **name)
    ax.annotate(f"world average: {wa:.2f} ± {err:.2f}", xy=(wa, 1), xytext=(0, 5), color=WORLD,
                ha="left", **name)
    ax.set_yticks(range(3, -1, -1), names)
    ax.set_xticks([1864.0, 1864.4, 1864.8, 1865.2])
    ax.xaxis.set_major_formatter(plt.FormatStrFormatter("%.1f"))
    ax.set(xlabel=rf"fitted mass $\mu$ ({UNIT})", ylabel="PT (MeV/$c$)",
           xlim=(1863.98, 1865.92), ylim=(lo, hi))
    _short_box(fig, [ax])
    ax.xaxis.set_minor_locator(plt.MultipleLocator(0.1))
    ax.tick_params(axis="x", which="minor", length=1.5)
    # on the line of the axis label, under the four numbers
    ax.annotate("a quarter of the rows each", xy=(1, 0), xycoords="axes fraction",
                xytext=(0, -26.5), textcoords="offset points", color=style.FG2,
                fontsize=ex.TEXT_PT, ha="right", va="baseline", annotation_clip=False)
    style.save(fig, "viz_p11_pt_quarters")


# ---- slide 50 ---------------------------------------------------------------------

def _corrected():
    """Two results as first published and as corrected: LHCb's R_K against
    1, OPERA's early arrival of neutrinos against 0. Asymmetric uncertainties
    are drawn asymmetric; OPERA's statistical and systematic parts are added
    in squares."""
    rk = [("2021", _same(0.846, "pub.rk2021"), _same(0.044, "pub.rk2021_err_up"),
           _same(0.041, "pub.rk2021_err_down")),
          ("2022", _same(0.949, "pub.rk2022"), _same(0.048, "pub.rk2022_err_up"),
           _same(0.047, "pub.rk2022_err_down"))]
    # OPERA: 60.7 ± 6.9 (stat) ± 7.4 (sys) ns; 6.5 ± 7.4 (stat) +8.3 −8.0 (sys) ns
    first, final = num("pub.opera_early_ns"), num("pub.opera_final_ns")
    e1 = math.hypot(num("pub.opera_early_stat"), num("pub.opera_early_sys"))
    stat = num("pub.opera_final_stat")
    up = math.hypot(stat, num("pub.opera_final_sys_up"))
    down = math.hypot(stat, num("pub.opera_final_sys_down"))
    assert f"{e1:.1f} {up:.1f} {down:.1f}" == "10.1 11.1 10.9"
    opera = [("2011", first, e1, e1), ("2012", final, up, down)]
    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 2.25))
    bar = dict(fmt="o", ms=6.5, capsize=4, elinewidth=1.6, capthick=1.6, zorder=5)
    # Each number stands inside the frame on the free side of its bar: the
    # slide leaves a box some 135 px high, two rows and one line above them.
    for ax, rows, ref, ref_text, decimals, unit, sides, ref_side in (
            (left, rk, 1.0, "Standard Model: 1", 3, "", ("left", "left"), "right"),
            (right, opera, 0.0, "arrival at the speed of light: 0", 1, " ns", ("left", "right"),
             "left")):
        ax.axvline(ref, color=style.FG2, lw=1.2, ls="--", zorder=1)
        for row, side, (year, value, plus, minus) in zip((1, 0), sides, rows):
            earlier = row == 1
            ax.errorbar(value, row, xerr=[[minus], [plus]], color=style.FG,
                        mfc=style.BG if earlier else style.FG, mew=1.4, **bar)
            pm = (f"± {plus:.{decimals}f}" if f"{plus:.{decimals}f}" == f"{minus:.{decimals}f}"
                  else f"(+{plus:.{decimals}f}, −{minus:.{decimals}f})")
            ax.annotate(f"{style.thousands(value, decimals)} {pm}{unit}",
                        xy=(value - minus if side == "left" else value + plus, row),
                        xytext=(-9 if side == "left" else 9, 0), textcoords="offset points",
                        color=style.FG, fontsize=ex.TEXT_PT, ha="right" if side == "left" else "left",
                        va="center")
        ax.set_ylim(-0.62, 1.5)
        ax.set_yticks([1, 0], [r[0] for r in rows])
        ax.annotate(ref_text, xy=(ref, 1), xycoords=("data", "axes fraction"), xytext=(0, 5),
                    textcoords="offset points", color=style.FG2, fontsize=ex.TEXT_PT,
                    ha=ref_side, va="bottom")
    left.set(xlim=(0.44, 1.06), xlabel="LHCb, $R_K$")
    left.set_xticks([0.8, 0.9, 1.0])
    right.set(xlim=(-18, 88), xlabel="OPERA, early arrival of the neutrinos (ns)")
    right.set_xticks([0, 20, 40, 60, 80])
    _short_box(fig, [left, right])
    style.save(fig, "viz_p11_corrected")


# ---- For the Curious --------------------------------------------------------------

def _two_gauss():
    """The pulls of the 45 bins under the fit with one Gaussian and under
    the fit with two (one centre, two widths)."""
    d = script()
    x, n, one = best()
    two = d.fit_peak(x, n, model="two_gauss")
    _same(two["chi2"], "var.two_gauss.chi2"), _same(two["ndf"], "var.two_gauss.ndf")
    _same(two["p"][0], "var.two_gauss.N_sig")
    s1, s2, frac = abs(two["p"][2]), abs(two["p"][3]), two["p"][4]
    if s1 > s2:
        s1, s2, frac = s2, s1, 1 - frac
    _same(s1, "var.two_gauss.width_narrow"), _same(s2, "var.two_gauss.width_wide")
    _same(100 * frac, "var.two_gauss.frac_narrow_pct")
    n_sig, mu, _, _, _, a, b = two["p"]

    def gauss(width, share):
        return lambda v: share * d.gauss_line(np.asarray(v, float), n_sig, mu, width, 0.0, 0.0)

    line = lambda v: a * (np.asarray(v, float) - d.REF) + b
    fig, axes = plt.subplots(3, 1, figsize=ex.SIDE, sharex=True, height_ratios=(2.5, 1, 1))
    top = axes[0]
    ex.fit_components_and_tail(
        edges_of(x), n, [("background, a line", line, "background"),
                         ("peak, two Gaussians", lambda v: gauss(s1, frac)(v) + gauss(s2, 1 - frac)(v),
                          "signal")],
        xlabel=M_LABEL, ylabel=per(2), ylim=FIT_YLIM, legend=False, axes=(top, None), ms=3.2)
    xs = np.linspace(1820, 1910, 400)
    for width, share, dashes, side, at in ((s1, frac, (0, (1, 1.5)), -1, (1849, 2550)),
                                           (s2, 1 - frac, (0, (4, 1.5)), 1, (1879, 3100))):
        part = lambda v, w=width, sh=share: line(v) + gauss(w, sh)(v)
        top.plot(xs, part(xs), color=SIG, lw=1.5, ls=dashes, zorder=4)
        foot = mu + side * 0.8 * width
        top.annotate(f"width {width:.1f} ({100 * share:.0f}%)", xy=(foot, float(part(foot))),
                     xytext=at, color=SIG, fontsize=11.5, ha="right" if side < 0 else "left",
                     va="center", arrowprops=dict(arrowstyle="-", color=SIG, lw=0.9, shrinkA=2,
                                                  shrinkB=1))
    top.tick_params(axis="x", labelbottom=False)
    top.set_xlabel("")
    for ax, f, name in ((axes[1], one, "one Gaussian"), (axes[2], two, "two Gaussians")):
        ex.pull_panel(ax, x, f["pulls"], reach=3.6)
        style.panel_label(ax, f"pulls, {name}:  $\\chi^2$ = {f['chi2']:.1f} for {f['ndf']} "
                              "degrees of freedom", size=11.5)
    axes[2].set_xlabel(M_LABEL)
    axes[0].set_xlim(1820, 1910)
    fig.align_ylabels(axes)
    style.save(fig, "viz_p11_two_gauss")


def _groups20():
    """The file split by lot into 20 groups that share no rows, the peak
    fitted in each: 20 masses with their ±, against the fit of all rows."""
    d = script()
    m = masses()
    x, n, f = best()
    mu = f["p"][1]
    group = np.random.default_rng(14).integers(0, 20, len(m))
    g = np.array([(lambda r: (r["p"][1], r["e"][1]))(d.fit_peak(*d.hist(m[group == k])))
                  for k in range(20)])
    _same(g[:, 0].min(), "groups20.mu_min"), _same(g[:, 0].max(), "groups20.mu_max")
    _same(g[:, 1].min(), "groups20.err_min"), _same(g[:, 1].max(), "groups20.err_max")
    z = (g[:, 0] - mu) / g[:, 1]
    _same(z.min(), "groups20.z_min")
    far = np.abs(z) > 1.96
    _same(int(far.sum()), "groups20.beyond_1.96")
    fig, ax = plt.subplots(figsize=ex.WIDE)
    lo, hi = 0.3, 20.7
    wa, err = _world(ax, lo, hi, label_x=None)
    ax.plot([lo, hi], [mu, mu], color=style.FG2, lw=1.2, ls="--", zorder=2,
            label=f"fit of all rows: {mu:.3f}")
    number = np.arange(1, 21)
    bar = dict(fmt="o", ms=5.5, capsize=3, elinewidth=1.4, capthick=1.4, zorder=4)
    ax.errorbar(number[~far], g[~far, 0], yerr=g[~far, 1], color=style.FG, **bar)
    ax.errorbar(number[far], g[far, 0], yerr=g[far, 1], color=MARK,
                label=f"more than 1.96 of its ± from {mu:.3f}: {int(far.sum())} of 20", **bar)
    k = int(np.argmin(z))
    ax.annotate(f"{style.thousands(z[k], 1)} of its ±", xy=(number[k], g[k, 0]), xytext=(8, 0),
                textcoords="offset points", color=MARK, fontsize=ex.TEXT_PT, ha="left",
                va="center")
    ax.legend(loc="lower right", fontsize=11, handletextpad=0.5, labelspacing=0.3, ncols=2,
              columnspacing=1.6, borderaxespad=0.4)
    ax.set(xlabel="group", ylabel=rf"fitted mass $\mu$ ({UNIT})", xlim=(lo, hi),
           ylim=(1862.0, 1866.15))
    ax.set_xticks(number)
    style.save(fig, "viz_p11_groups20")


def _stopping():
    """The significance of the first k rows, k = 20, 30, ..., 300, with the
    lines at 3 and 5 and three stopping points read out."""
    d = script()
    m = masses()
    ks = np.arange(20, 301, 10)
    z = np.array([d.count(m[:k])["z"] for k in ks])
    _same(np.column_stack([ks, z]), "stopping.path")
    _same(int(ks[np.argmax(z >= 3)]), "stopping.first_ge3")
    fig, ax = plt.subplots(figsize=ex.WIDE)
    for level, name in ((3, "3: evidence"), (5, "5: observation")):
        ax.axhline(level, color=style.DIM, lw=1.1, ls="--", zorder=1)
        ax.text(302, level + 0.12, name, color=style.FG2, fontsize=ex.TEXT_PT, ha="right",
                va="bottom")
    ax.plot(ks, z, "-", color=style.FG, lw=1.3, zorder=3)
    ax.plot(ks, z, "o", color=style.FG, ms=4.5, zorder=4)
    for k, key, at in ((50, "first50.z", (-2, 10, "center")), (100, "first100.z", (4, -11, "left")),
                       (200, "first200.z", (-4, 10, "right"))):
        zk = _same(d.count(m[:k])["z"], key)
        ax.plot(k, zk, "o", ms=8, mfc=style.BG, mec=MARK, mew=1.8, zorder=5)
        ax.annotate(f"{k} rows: {zk:.1f}", xy=(k, zk), xytext=at[:2], textcoords="offset points",
                    color=MARK, fontsize=ex.TEXT_PT, ha=at[2], va="bottom" if at[1] > 0 else "top")
    ax.set(xlabel="rows read from the start of the file",
           ylabel="significance $z$", xlim=(10, 306), ylim=(0, 6.2))
    ax.set_xticks(range(20, 301, 40))
    style.save(fig, "viz_p11_stopping")


FIGURES = {
    "viz_p11_opening": _opening,
    "viz_p11_candidate": _candidate,
    "viz_p11_range": _range,
    "viz_p11_sqrtn": _sqrtn,
    "viz_p11_regions": _regions,
    "viz_p11_bkg_only": _bkg_only,
    "viz_p11_empty_window": _empty_window,
    "viz_p11_tail": _tail,
    "viz_p11_components_1": lambda: _components(0),
    "viz_p11_components_2": lambda: _components(1),
    "viz_p11_components_3": lambda: _components(2),
    "viz_p11_miss_pull": _miss_pull,
    "viz_p11_valley": _valley,
    "viz_p11_selections": _selections,
    "viz_p11_review_chain": _review_chain,
    "viz_p11_halves_1": lambda: _halves(1),
    "viz_p11_halves_2": lambda: _halves(2),
    "viz_p11_pt_quarters": _pt_quarters,
    "viz_p11_corrected": _corrected,
    "viz_p11_two_gauss": _two_gauss,
    "viz_p11_groups20": _groups20,
    "viz_p11_stopping": _stopping,
}
