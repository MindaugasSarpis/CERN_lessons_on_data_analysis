"""Static figures of P9, "Uncertainty of a Measurement" (course 2027).

Family p09: public/figures/viz_p09_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p09

Every number comes from lectures/content/data2027/: Michelson's 100 runs of
1879 in km/s − 299 000 (p9_michelson.json), the table of Rutherford and
Geiger of 1910 with its expected bars (p9_rutherford.json), and the brief's
numbers recomputed by the week's data script (p9.json). Each number drawn is
computed here from the two data files and compared with p9.json; a
difference stops the build (_same). The random draws of `intervals` are the
data script's own: numpy.random.default_rng(2027), the same call.

The slide of each figure: opening 4, four_runs 5, michelson_hist 6,
rutherford_bars 10, rutherford_errorbars 16, propagate 20 (the figure that
stands in for the PropagateBand demo), gauss_1 22, gauss_4 24; intervals and
five_blocks, on no slide, stand in for the demos of slides 39 and 41; gauss_2,
gauss_3 and gauss_3_curve, on no slide since 31 Dec 2026 (the demo
GaussianAreas mode="height" of slide 23 took their place), stand in for it.

The colours by role, the same in all thirteen: the data in the text colour;
the mean of the data and its ± in C4 (as in P8); s, the spread of one value,
and an input's ± in C2; a curve or an expected line in C1; the reference
values in the dim grey; an interval that misses in --warn.

gauss_1 ... gauss_4 are one drawing in five states: one canvas (not cropped),
one axes, one scale; a state adds or dims marks and moves nothing. Slides 24
and 26 carry a line of formula steps under the figure, so gauss_3 and gauss_4
(and four_runs on slide 5) are drawn on the lower canvas SIDE_STEPS_IN: the
same width, the same margins in inches and the same speed scale, a lower
count axis.
"""
import json
import math

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
P9 = json.loads((DATA / "p9.json").read_text())
NUM = P9["numbers"]
MICHELSON = json.loads((DATA / "p9_michelson.json").read_text())
RG = json.loads((DATA / "p9_rutherford.json").read_text())

FG, FG2, DIM, BG = style.FG, style.FG2, style.DIM, style.BG
MEAN = style.C4        # the mean of the data and its ±
SPREAD = style.C2      # s, the spread of one value; the ± of an input
CURVE = style.C1       # the Gaussian curve, an expected line
OUTPUT = style.C3      # the ± an input's ± gives the result
TEXT_PT = 12           # text inside a plot

FILL_IN = (8.8, 3.57)  # a plot on a `class: fill` slide over a caption of one line
FILL_0 = (8.8, 3.95)   # ... with no caption under it
SIDE_IN = (6.0, 3.75)  # ... in the wide column of a grid-side
SIDE_STEPS_IN = (6.0, 3.2)  # ... the same over one line of formula steps (554 × 292 to 299 px)

SPEED_LABEL = "speed − 299 000 (km/s)"


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None, pick=None):
    """Stop if a number drawn here is not the number of p9.json."""
    stored = num(key) if pick is None else pick(num(key))
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:      # as many decimals as the stored value prints
        digits = max((len(str(v).partition(".")[2]) for v in np.ravel(s).tolist()), default=0)
        tol = 0.5001 * 10 ** -min(digits, 6)
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p09_figures: {key} is {stored} in p9.json, computed {computed}")
    return computed


def n(x, decimals=1):
    return style.thousands(x, decimals)


# ---- the numbers, computed from the data files and checked ------------------------------

SPEED = np.array(MICHELSON["speed"], float)
assert len(SPEED) == _same(len(SPEED), "michelson.rows") == 100
XBAR = _same(float(SPEED.mean()), "michelson.mean")
S = _same(float(SPEED.std(ddof=1)), "michelson.s")
SE = _same(S / math.sqrt(len(SPEED)), "michelson.se")
REF = MICHELSON["reference"]
_same(299_000 + REF, "ref.file_scale")
_same(XBAR - REF, "open.mean_minus_ref")
assert (n(XBAR), n(S), n(SE), n(REF)) == ("852.4", "79.0", "7.9", "734.5")
AIR = _same(MICHELSON["references_air"], "ref4.values", tol=6e-4, pick=lambda v: v[:3])   # three values for light in air
_same([XBAR - v for v in AIR], "ref4.offsets", tol=6e-4, pick=lambda v: v[:3])

BIN_START, BIN_WIDTH = 600, 50
BINS = np.histogram(SPEED, bins=BIN_START + BIN_WIDTH * np.arange(11))[0]
# the last bin of numpy.histogram is closed on the right: no run lies on 1100
assert SPEED.max() < BIN_START + 10 * BIN_WIDTH
_same(BINS, "slide6.bins_50")
assert BINS.tolist() == [1, 1, 6, 12, 27, 28, 10, 11, 3, 1]

Z = np.arange(-3, 4)
MARKS = _same(XBAR + Z * S, "slide23.marks", tol=6e-4)
MARK_COUNTS = _same([int(BINS[int((m - BIN_START) // BIN_WIDTH)]) for m in MARKS],
                    "slide23.bin_counts_at_marks")
assert list(MARK_COUNTS) == [1, 1, 12, 28, 10, 3, 1]
HEIGHTS = np.exp(-Z.astype(float) ** 2 / 2)
_same(HEIGHTS[4:], "slide24.heights")
SIGMA = round(S, 1)                               # the slides lay the curve with σ = 79.0
TOP_DENSITY = _same(1 / (SIGMA * math.sqrt(2 * math.pi)), "slide26.top_density")
TOP = TOP_DENSITY * len(SPEED) * BIN_WIDTH        # values per bin at the centre
PER_BIN = _same(TOP * HEIGHTS[3:], "slide26.curve_per_bin")
assert [n(PER_BIN[0]), n(PER_BIN[1]), n(PER_BIN[2]), n(PER_BIN[3], 2)] == ["25.2", "15.3", "3.4",
                                                                         "0.28"]
_same([XBAR - S, XBAR + S], "slide27.ends_z1", tol=6e-4)

PARTICLES = np.array(RG["particles"])
INTERVALS = _same(np.array(RG["intervals"]), "rg.table")
RG_MEAN = _same(float((PARTICLES * INTERVALS).sum() / INTERVALS.sum()), "rg.mean")
assert int(INTERVALS.sum()) == num("rg.intervals") == 2608 and n(RG_MEAN, 2) == "3.87"
EXPECTED = _same(np.array(RG["expected_sim_100k"]), "rg.expected_sim_100k", tol=6e-4)


# ---- helpers ---------------------------------------------------------------------------

def _hist(ax, *, dim=False, pick=None):
    """The 100 runs in ten bins of 50 km/s: the bars touch, each edge drawn."""
    left = BIN_START + BIN_WIDTH * np.arange(len(BINS))
    bars = ax.bar(left, BINS, BIN_WIDTH, align="edge", zorder=3, lw=0.8,
                  fc=style._tint(FG, 0.10 if dim else 0.30), ec=DIM if dim else FG)
    for k in pick or ():
        bars[k].set_facecolor(style._tint(CURVE, 0.55))
    return bars


def _speed_axis(ax, lo=BIN_START, hi=BIN_START + 10 * BIN_WIDTH, label=SPEED_LABEL):
    ax.set(xlim=(lo, hi), xlabel=label)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(100))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(50))


def _length(ax, x0, x1, y, color, lw=2.0, tick=0.9):
    """A length marked from x0 to x1 at height y, a short stroke across each end."""
    ax.plot([x0, x1], [y, y], color=color, lw=lw, zorder=7, solid_capstyle="butt")
    for x in (x0, x1):
        ax.plot([x, x], [y - tick, y + tick], color=color, lw=lw, zorder=7)


def _text(ax, x, y, s, color=FG, halo=True, **kw):
    t = ax.text(x, y, s, color=color, zorder=9, **{"fontsize": TEXT_PT, **kw})
    return ex.halo(t) if halo else t


# ---- slide 4 ---------------------------------------------------------------------------

def _opening():
    """The 100 speeds as a strip of dots (runs of one value stacked), the
    band 852.4 ± 7.9 of their mean, and three values for the speed of light in
    air on the file's scale (700.5, 711.9, 734.5, three routes) as dim lines, with the
    distances of the nearest and the farthest, 118 and 152 km/s."""
    fig, ax = plt.subplots(figsize=FILL_IN)
    values, counts = np.unique(SPEED, return_counts=True)
    top = int(counts.max())
    for v, c in zip(values, counts):
        ax.plot(np.full(c, v), np.arange(1, c + 1), "o", color=FG, ms=6.8, mew=0, zorder=4)
    height = top + 4.0
    ax.axvspan(XBAR - SE, XBAR + SE, color=MEAN, alpha=0.45, lw=0, zorder=2)
    ax.plot([XBAR, XBAR], [0, height], color=MEAN, lw=1.4, zorder=3)
    _text(ax, XBAR + SE + 6, top + 2.4, f"mean of the 100:  {style.pm(XBAR, SE)}", MEAN,
          ha="left", va="center")
    for v in AIR:
        ax.plot([v, v], [0, height], color=DIM, lw=1.6, ls="--", zorder=3)
    near, far = max(AIR), min(AIR)
    _text(ax, far - 7, top + 2.1, "light in air,\nthree values", FG2, ha="right", va="center",
          linespacing=1.3)
    for v, y, whole in ((far, top + 2.55, "152"), (near, top + 0.75, "118")):
        assert n(XBAR - v, 0) == whole
        ax.annotate("", xy=(v, y), xytext=(XBAR - SE, y), zorder=6,
                    arrowprops=dict(arrowstyle="<->", color=FG2, lw=1.0, shrinkA=0, shrinkB=0,
                                    mutation_scale=9))
        _text(ax, (near + XBAR) / 2, y + 0.22, f"{whole} km/s", FG2, ha="center", va="bottom")
    _speed_axis(ax, 590, 1100)
    ax.set(ylim=(0, height), ylabel="runs with that value")
    ax.yaxis.set_major_locator(mticker.MultipleLocator(2))
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(1))
    style.save(fig, "viz_p09_opening")


# ---- slide 5 ---------------------------------------------------------------------------

def _four_runs():
    """The first four runs on one line of speed, a row each; their mean 890.0;
    the distance of each from the mean with its sign."""
    four = _same(SPEED[:4], "slide5.first4")
    mean = _same(float(four.mean()), "slide5.first4_mean")
    dev = _same(four - mean, "slide5.first4_deviations")
    assert four.tolist() == [850, 740, 900, 1070] and n(mean) == "890.0"
    fig, ax = plt.subplots(figsize=SIDE_STEPS_IN)
    ax.plot([mean, mean], [0.3, 4.62], color=MEAN, lw=2, zorder=3)
    _text(ax, mean + 8, 0.42, rf"$\bar{{x}}$ = {n(mean)}", MEAN, ha="left", va="center")
    for k, (v, d) in enumerate(zip(four, dev), start=1):
        ax.plot([mean, v], [k, k], color=SPREAD, lw=2.2, zorder=4, solid_capstyle="butt")
        ax.plot(v, k, "o", color=FG, ms=9, mew=0, zorder=6)
        out = 1 if d > 0 else -1
        _text(ax, v + out * 11, k, f"{v:.0f}", FG, ha="left" if d > 0 else "right", va="center")
        _text(ax, (mean + v) / 2 if abs(d) > 30 else mean - 8, k - 0.14, style.signed(d, 0),
              SPREAD, ha="center" if abs(d) > 30 else "right", va="bottom")
    ax.set(xlim=(690, 1130), ylim=(4.62, 0.0), xlabel=SPEED_LABEL, ylabel="run")
    ax.set_yticks([1, 2, 3, 4])
    ax.xaxis.set_major_locator(mticker.MultipleLocator(100))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(50))
    style.save(fig, "viz_p09_four_runs")


# ---- slide 6 ---------------------------------------------------------------------------

def _michelson_hist():
    """The 100 runs in bins of 50 km/s with their counts; at the mean a bar
    of length s = 79.0 and a short bar of 7.9, the ± of the mean."""
    fig, ax = plt.subplots(figsize=FILL_IN)
    _hist(ax)
    for k, c in enumerate(BINS):
        ax.text(BIN_START + BIN_WIDTH * (k + 0.5), c + 0.7, str(c), color=FG, fontsize=TEXT_PT,
                ha="center", va="bottom", zorder=5)
    ax.plot([XBAR, XBAR], [0, 41.5], color=MEAN, lw=2, zorder=6)
    _text(ax, XBAR - 7, 39.2, rf"$\bar{{x}}$ = {n(XBAR)}", MEAN, ha="right", va="center")
    _length(ax, XBAR, XBAR + S, 39.2, SPREAD)
    _text(ax, XBAR + S + 8, 39.2, f"$s$ = {n(S)} km/s:  one run", SPREAD, ha="left", va="center")
    _length(ax, XBAR, XBAR + SE, 34.6, MEAN)
    _text(ax, XBAR + SE + 8, 34.6, f"{n(SE)} km/s:  the mean of the 100", MEAN, ha="left",
          va="center")
    _speed_axis(ax)
    ax.set(ylim=(0, 43), ylabel="runs in a bin of 50 km/s")
    style.save(fig, "viz_p09_michelson_hist")


# ---- slides 10 and 16: counts ----------------------------------------------------------------

RG_X = "α particles in an interval of 7.5 s"


def _rutherford_bars():
    """The table of 2608 intervals as bars, 0 to 14 particles, each with its
    count; the mean 3.87 as a dim line."""
    fig, ax = plt.subplots(figsize=FILL_0)
    ax.bar(PARTICLES, INTERVALS, 0.82, fc=style._tint(FG, 0.30), ec=FG, lw=0.8, zorder=3)
    for k, c in zip(PARTICLES, INTERVALS):
        _text(ax, k, c + 9, str(c), FG, ha="center", va="bottom")
    for lo, hi in ((0, 537), (583, 612)):            # broken where it meets the count 532
        ax.plot([RG_MEAN, RG_MEAN], [lo, hi], color=DIM, lw=1.6, ls="--", zorder=6)
    _text(ax, RG_MEAN + 0.12, 612, f"mean {n(RG_MEAN, 2)}", FG2, ha="left", va="top")
    ax.set(xlim=(-0.7, 14.7), ylim=(0, 640), xlabel=RG_X, ylabel="intervals")
    ax.set_xticks(PARTICLES)
    style.save(fig, "viz_p09_rutherford_bars")


def _rutherford_errorbars():
    """Each count with its bar ± √n and the expected bars as a stepped line
    (the average of 100 000 simulated sets). Of the 12 bars from 0 to 11,
    those that do not reach the line are in the second colour. The bar at 4
    is read out: 532 ± 23. Below, on the same axis: how many of its own bars
    each count from 0 to 11 lies from the line, (count − expected) ÷ √count;
    the band is ± 1. The counts at 12 to 14 (0, 1, 1) have no such number: the
    bar of a count of 0 has no length."""
    root = np.sqrt(INTERVALS)
    first = PARTICLES <= 11
    reach = np.abs(INTERVALS - EXPECTED) <= root
    hit = int((reach & first).sum())
    assert hit == _same(hit, "rg.bars_within_root_sim") == 8
    _same(root[4], "rg.bar4", pick=lambda v: v[1])
    assert style.pm(INTERVALS[4], root[4]) == "532 ± 23"

    dist = _same((INTERVALS - EXPECTED)[first] / root[first], "rg.dev_in_own_root", tol=6e-4)
    assert [style.signed(v, 1) for v in dist[[4, 8]]] == ["+1.0", "−3.4"]

    fig, (ax, low) = plt.subplots(2, 1, figsize=FILL_IN, height_ratios=(2.0, 1), sharex=True)
    ax.stairs(EXPECTED, np.arange(-0.5, 15), color=CURVE, lw=2, zorder=3, baseline=None,
              label="expected: the average of 100 000 simulated sets")
    bar = dict(fmt="o", ms=6, capsize=4, elinewidth=1.6, capthick=1.6, zorder=5)
    for sel, colour, label in (
            (reach & first, FG, f"bar reaches the line: {hit} of 12"),
            (~reach & first, SPREAD, f"bar does not: {12 - hit} of 12"),
            (~first, FG2, None)):
        ax.errorbar(PARTICLES[sel], INTERVALS[sel], yerr=root[sel], color=colour, label=label, **bar)
    ax.annotate(style.pm(INTERVALS[4], root[4]), xy=(4, INTERVALS[4] + root[4]), xytext=(0, 5),
                textcoords="offset points", color=SPREAD, fontsize=TEXT_PT, ha="center",
                va="bottom", zorder=9)
    ax.legend(loc="upper right", fontsize=11.5, handletextpad=0.5)
    ax.set(xlim=(-0.7, 14.7), ylim=(0, 660), ylabel="intervals")
    # the same distances in units of each count's own bar
    low.axhspan(-1, 1, color=CURVE, alpha=0.22, lw=0, zorder=1)
    low.plot([-0.7, 14.7], [0, 0], color=CURVE, lw=2, zorder=2)
    for k, v in enumerate(dist):
        colour = FG if abs(v) <= 1 else SPREAD
        low.plot(k, v, "o", color=colour, ms=6, mew=0, zorder=5)
        text = style.signed(v, 2 if 1 <= abs(v) < 1.05 else 1) if abs(v) >= 0.05 else "0.0"
        if v < -2:                                   # room beside the dot, none below it
            _text(low, k + 0.2, v, text, colour, ha="left", va="center")
            continue
        up = v > -0.05                               # away from the zero line
        low.annotate(text, xy=(k, v), xytext=(0, 5 if up else -5), textcoords="offset points",
                     color=colour, fontsize=TEXT_PT, ha="center", va="bottom" if up else "top", zorder=6)
    low.set(ylim=(-4.3, 3.4), xlabel=RG_X, ylabel="in its own ±")
    low.yaxis.set_major_locator(mticker.MultipleLocator(2))
    low.set_xticks(PARTICLES)
    low.xaxis.set_minor_locator(mticker.NullLocator())
    fig.align_ylabels()
    style.save(fig, "viz_p09_rutherford_errorbars")


# ---- slide 20: the stand-in for PropagateBand ----------------------------------------------

def _propagate():
    """The curve mean interval = 1 ÷ rate over rates 0.1 to 1.0, and the same
    curve close to the measured rate: the band 0.5162 ± 0.0051 per s carried
    through the curve to 1.937 ± 0.019 s, with the two nudges."""
    rate, sigma = 0.5162, 0.0051                      # the four-digit inputs of the slide
    _same([rate, sigma], "rg.rate", tol=6e-5, pick=lambda v: v[:2])
    y0, y_hi_rate, d_plus, y_lo_rate, d_minus = _same(
        [1 / rate, 1 / (rate + sigma), 1 / (rate + sigma) - 1 / rate,
         1 / (rate - sigma), 1 / (rate - sigma) - 1 / rate], "slide20.nudge_4digit")
    half = (y_lo_rate - y_hi_rate) / 2
    _same([y0, half], "rg.interval", tol=6e-4)
    assert style.pm(y0, half) == "1.937 ± 0.019"
    assert (style.signed(d_plus, 4), style.signed(d_minus, 4)) == ("−0.0190", "+0.0193")

    fig, (whole, near) = plt.subplots(1, 2, figsize=FILL_IN, width_ratios=(1, 1.12))
    # the whole curve
    x = np.linspace(0.1, 1.0, 400)
    whole.plot(x, 1 / x, color=CURVE, lw=2.2, zorder=4)
    whole.plot([rate, rate, 0.1], [0, y0, y0], color=FG2, lw=1.0, ls="--", zorder=3)
    whole.plot(rate, y0, "o", color=FG, ms=6.5, mew=0, zorder=6)
    whole.annotate(f"rate {n(rate, 4)} per s\ninterval {n(y0, 4)} s", xy=(rate, y0),
                   xytext=(16, 22), textcoords="offset points", color=FG, fontsize=TEXT_PT,
                   ha="left", va="bottom", linespacing=1.35)
    whole.set(xlim=(0.1, 1.0), ylim=(0, 10.5), xlabel="rate (per s)",
              ylabel="mean interval (s)")
    whole.xaxis.set_major_locator(mticker.MultipleLocator(0.2))
    whole.yaxis.set_major_locator(mticker.MultipleLocator(2))
    style.panel_label(whole, "mean interval = 1 ÷ rate")
    # close to the measured rate
    x_lo, x_hi, y_lo, y_hi = 0.4985, 0.5326, 1.9000, 1.9760
    x = np.linspace(x_lo, x_hi, 200)
    near.fill_between([rate - sigma, rate + sigma], [y_lo, y_lo],
                      [1 / (rate - sigma), 1 / (rate + sigma)], color=SPREAD, alpha=0.38, lw=0,
                      zorder=2)
    near.fill_betweenx([y_hi_rate, y_lo_rate], [x_lo, x_lo], [rate + sigma, rate - sigma],
                       color=OUTPUT, alpha=0.38, lw=0, zorder=2)
    near.plot(x, 1 / x, color=CURVE, lw=2.2, zorder=4)
    for xr, yr in ((rate - sigma, y_lo_rate), (rate + sigma, y_hi_rate)):
        near.plot([xr, xr, x_lo], [y_lo, yr, yr], color=FG2, lw=0.9, zorder=3)
        near.plot(xr, yr, "o", ms=6.5, mfc=BG, mec=FG, mew=1.5, zorder=6)
    near.plot([rate, rate, x_lo], [y_lo, y0, y0], color=FG2, lw=1.0, ls="--", zorder=3)
    near.plot(rate, y0, "o", color=FG, ms=6.5, mew=0, zorder=7)
    _text(near, rate + sigma + 0.0007, y_hi_rate + 0.0012,
          f"rate + {n(sigma, 4)}:\ninterval {style.signed(d_plus, 4)} s", FG, ha="left",
          va="bottom", linespacing=1.35)
    _text(near, rate - sigma + 0.0009, y_lo_rate + 0.0014,
          f"rate − {n(sigma, 4)}:\ninterval {style.signed(d_minus, 4)} s", FG, ha="left",
          va="bottom", linespacing=1.35)
    _text(near, rate, y_lo + 0.0035, style.pm(rate, sigma), FG, halo=False, ha="center",
          va="bottom")
    _text(near, x_lo + 0.0006, y0 + 0.0015, f"{style.pm(y0, half)} s", FG, halo=False, ha="left",
          va="bottom")
    near.set(xlim=(x_lo, x_hi), ylim=(y_lo, y_hi), xlabel="rate (per s)",
             ylabel="mean interval (s)")
    near.set_xticks([rate - sigma, rate, rate + sigma],
                    [n(rate - sigma, 4), n(rate, 4), n(rate + sigma, 4)])
    near.set_yticks([y_hi_rate, y0, y_lo_rate], [n(y_hi_rate, 4), n(y0, 4), n(y_lo_rate, 4)])
    near.minorticks_off()
    style.panel_label(near, "close to the measured rate")
    style.save(fig, "viz_p09_propagate")


# ---- slides 22 to 26: one drawing in five states ---------------------------------------------

G_XLIM = (575, 1125)
G_YLIM = (0, 34.5)


def _gauss(state, name):
    """State 1: the histogram of slide 6 with x̄ and s marked, z on the upper
    side. 2: the seven bins that hold z = −3 ... +3, each with its count.
    3: seven points at e^(−z²/2) of the top, read on the right-hand scale.
    3_curve: the curve through them, μ and μ ± σ marked. 4: the curve over
    the histogram, in values per bin."""
    # the same box in every state; on the lower canvas of states 3 and 4 the same
    # margins in inches (0.5925 below, 0.57 above), so only the count axis is lower
    size = SIDE_STEPS_IN if state in (3, 4) else SIDE_IN
    below, above = 0.158 * SIDE_IN[1], (1 - 0.158 - 0.690) * SIDE_IN[1]
    fig = plt.figure(figsize=size, layout="none")
    ax = fig.add_axes((0.112, below / size[1], 0.773, 1 - (below + above) / size[1]))
    data_marks = state in (1, 2)
    points = state in (3, "3_curve", 4)
    curve = state in ("3_curve", 4)

    picked = [int((m - BIN_START) // BIN_WIDTH) for m in MARKS] if state == 2 else None
    _hist(ax, dim=state in (3, "3_curve"), pick=picked)
    if data_marks:
        ax.plot([XBAR, XBAR], [0, 32.6], color=MEAN, lw=2, zorder=6)
        _text(ax, XBAR - 9, 31.6, rf"$\bar{{x}}$ = {n(XBAR)}", MEAN, ha="right", va="center")
        _length(ax, XBAR, XBAR + S, 31.6, SPREAD, tick=0.8)
        _text(ax, XBAR + S + 9, 31.6, f"$s$ = {n(S)}", SPREAD, ha="left", va="center")
    if state == 2:
        ax.plot(MARKS, MARK_COUNTS, "o", ms=7, mfc=CURVE, mec=BG, mew=1.2, zorder=8)
        for z, m, c in zip(Z, MARKS, MARK_COUNTS):      # beside the mean's line; clear of bar 700
            dx, ha = {0: (8, "left"), -2: (-3, "right")}.get(int(z), (0, "center"))
            _text(ax, m + dx, c + 0.9, str(c), CURVE, ha=ha, va="bottom")
    if curve:
        x = np.linspace(*G_XLIM, 400)
        ax.plot(x, TOP * np.exp(-((x - XBAR) / SIGMA) ** 2 / 2), color=CURVE, lw=2.2, zorder=6)
    lead = 30.4                                       # where the top's number is written
    if state == "3_curve":
        assert (n(XBAR - SIGMA), n(XBAR + SIGMA)) == ("773.4", "931.4")
        for k in (-1, 0, 1):
            xm = XBAR + k * SIGMA
            ax.plot([xm, xm], [0, TOP * math.exp(-k * k / 2) if k else lead - 0.4], color=CURVE,
                    lw=1.3, ls="--", zorder=5)
        _text(ax, XBAR, lead, rf"$\mu$ = {n(XBAR)}", CURVE, ha="center", va="bottom")
        _text(ax, XBAR - SIGMA - 11, TOP * HEIGHTS[2] + 0.2, rf"$\mu − \sigma$ = {n(XBAR - SIGMA)}",
              CURVE, ha="right", va="center")
        _text(ax, XBAR + SIGMA + 11, TOP * HEIGHTS[4] + 0.2, rf"$\mu + \sigma$ = {n(XBAR + SIGMA)}",
              CURVE, ha="left", va="center")
    if points:
        px = XBAR + Z * SIGMA
        ax.plot(px, TOP * HEIGHTS, "o", ms=7.5, mfc=CURVE, mec=BG, mew=1.2, zorder=8)
        labels = {}
        if state == 4:
            labels = {3: n(PER_BIN[0]), 4: n(PER_BIN[1]), 5: n(PER_BIN[2]), 6: n(PER_BIN[3], 2)}
        elif state == 3:
            labels = {k: ("1" if z == 0 else f"{h:.3f}") for k, (z, h) in enumerate(zip(Z, HEIGHTS))}
            assert [labels[k] for k in (3, 4, 5, 6)] == ["1", "0.607", "0.135", "0.011"]
        for k, label in labels.items():
            z, y = int(Z[k]), TOP * HEIGHTS[k]
            if z == 0:            # the top lies inside the bars: its number above them
                ax.plot([px[k], px[k]], [y, lead - 0.4], color=CURVE, lw=1.0, zorder=7)
                _text(ax, px[k], lead, label, CURVE, ha="center", va="bottom")
            elif abs(z) == 3:
                _text(ax, px[k], y + 1.3, label, CURVE, ha="center", va="bottom")
            else:
                side = 1 if z > 0 else -1
                _text(ax, px[k] + side * 11, y + (0.2 if abs(z) == 1 else 0.7), label, CURVE,
                      ha="left" if z > 0 else "right", va="center" if abs(z) == 1 else "bottom")

    _speed_axis(ax, *G_XLIM)
    ax.set(ylim=G_YLIM, ylabel="runs in a bin of 50 km/s")
    ax.yaxis.set_major_locator(mticker.MultipleLocator(5))
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(1))
    # z on the upper side of the frame, in every state
    ax.tick_params(axis="x", which="both", top=False)
    top = ax.secondary_xaxis("top", functions=(lambda v: (v - XBAR) / S, lambda z: XBAR + z * S))
    top.set_xticks(Z, [style.signed(z, 0) for z in Z])
    top.minorticks_off()
    top.set_xlabel(r"$z$, the distance from $\bar{x}$ in widths $s$", labelpad=6)
    # the height in units of the top, on the right, where the points are read on it
    if state in (3, "3_curve"):
        ax.tick_params(axis="y", which="both", right=False)
        right = ax.secondary_yaxis("right", functions=(lambda v: v / TOP, lambda h: h * TOP))
        right.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
        right.minorticks_off()
        right.set_ylabel("height ÷ top", color=CURVE, labelpad=6)
        right.tick_params(axis="y", colors=CURVE)
    style.save(fig, name, tight=False)


# ---- slide 41 ---------------------------------------------------------------------------

def _intervals():
    """50 means of 20 random draws from the 100 runs, each ± s ÷ √20 = 17.7,
    and the line at 852.4: the intervals that do not hold it in --warn."""
    half = _same(S / math.sqrt(20), "blocks.expected_scatter")
    rng = np.random.default_rng(P9["seed"])              # the data script's draws
    m20 = rng.choice(SPEED, size=(2000, 20)).mean(axis=1)
    hold = np.abs(m20 - XBAR) <= half
    first, share = _same([int(hold[:50].sum()), 100 * hold.mean()], "slide39.hold")
    assert (first, n(share), n(half)) == (40, "68.4", "17.7")

    fig, ax = plt.subplots(figsize=FILL_IN)
    k = np.arange(1, 51)
    m, h = m20[:50], hold[:50]
    ax.plot([0, 51], [XBAR, XBAR], color=MEAN, lw=2, zorder=2)
    bar = dict(fmt="o", ms=5, capsize=3, elinewidth=1.5, capthick=1.5, zorder=5)
    ax.errorbar(k[h], m[h], yerr=half, color=FG,
                label=f"mean ± {n(half)} holds {n(XBAR)}:  {first} of 50", **bar)
    ax.errorbar(k[~h], m[~h], yerr=half, color=style.WARN,
                label=f"does not:  {50 - first} of 50", **bar)
    ax.plot([], [], color=MEAN, lw=2, label=f"{n(XBAR)}, the mean of the 100 runs")
    ax.legend(loc="upper center", ncols=3, fontsize=11.5, handletextpad=0.5, columnspacing=1.8)
    _text(ax, 50.4, 778, f"of 2000 such means:  {n(share)}% hold {n(XBAR)}", FG2, ha="right",
          va="bottom", fontsize=11.5)
    ax.set(xlim=(0, 51), ylim=(774, 948), xlabel="repetition",
           ylabel="mean of 20 draws − 299 000 (km/s)")
    ax.set_xticks([1, 10, 20, 30, 40, 50])
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(1))
    style.save(fig, "viz_p09_intervals")


# ---- slide 43 ---------------------------------------------------------------------------

def _five_blocks():
    """The 100 runs in the order they were made, the mean of each block of 20
    as a line with its number, the reference 734.5 as a dim line."""
    means = _same(SPEED.reshape(5, 20).mean(axis=1), "blocks.means")
    assert [n(v) for v in means] == ["909.0", "856.0", "845.0", "820.5", "831.5"]
    assert MICHELSON["expt"] == [b for b in range(1, 6) for _ in range(20)]
    fig, ax = plt.subplots(figsize=FILL_IN)
    run = np.arange(1, 101)
    ax.plot(run, SPEED, "o", color=FG, ms=4.6, mew=0, zorder=4)
    for b, mean in enumerate(means):
        lo, hi = 20 * b + 0.5, 20 * b + 20.5
        if b:
            ax.plot([lo, lo], [590, 1160], color=DIM, lw=0.8, zorder=1)
        ax.plot([lo + 0.6, hi - 0.6], [mean, mean], color=MEAN, lw=2.6, zorder=5,
                solid_capstyle="butt")
        ax.text((lo + hi) / 2, 1122, f"block {b + 1}:  {n(mean)}", color=MEAN, fontsize=TEXT_PT,
                ha="center", va="center", zorder=9)
    ax.plot([0, 101], [REF, REF], color=DIM, lw=1.6, ls="--", zorder=2)
    _text(ax, 99.6, REF - 8, f"reference {n(REF)}", FG2, ha="right", va="top")
    ax.set(xlim=(0, 101), ylim=(590, 1160), xlabel="run, in the order of measuring",
           ylabel=SPEED_LABEL)
    ax.set_xticks([1, 20, 40, 60, 80, 100])
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    ax.yaxis.set_major_locator(mticker.MultipleLocator(100))
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(50))
    style.save(fig, "viz_p09_five_blocks")


FIGURES = {
    "viz_p09_opening": _opening,
    "viz_p09_four_runs": _four_runs,
    "viz_p09_michelson_hist": _michelson_hist,
    "viz_p09_rutherford_bars": _rutherford_bars,
    "viz_p09_rutherford_errorbars": _rutherford_errorbars,
    "viz_p09_propagate": _propagate,
    "viz_p09_gauss_1": lambda: _gauss(1, "viz_p09_gauss_1"),
    "viz_p09_gauss_2": lambda: _gauss(2, "viz_p09_gauss_2"),
    "viz_p09_gauss_3": lambda: _gauss(3, "viz_p09_gauss_3"),
    "viz_p09_gauss_3_curve": lambda: _gauss("3_curve", "viz_p09_gauss_3_curve"),
    "viz_p09_gauss_4": lambda: _gauss(4, "viz_p09_gauss_4"),
    "viz_p09_intervals": _intervals,
    "viz_p09_five_blocks": _five_blocks,
}


# ---- the lecture notes: what the deck shows as demos ------------------------------------
# Drawn by `build.py --medium print` only (PDFs in lectures/book/figures/).

DRAWS = json.loads((DATA / "p9_michelson_draws.json").read_text())


def _means():
    """The demo MeanSpread: 1000 means of N random draws from the 100 runs, for
    N = 1, 4, 16 and 100, on one speed axis; the spread of each beside s ÷ √N."""
    fig, axes = plt.subplots(4, 1, figsize=(7.2, 5.2), sharex=True)
    spreads = num("slide38.spread_of_1000_means")
    for ax, big, k in zip(axes, (1, 4, 16, 100), (0, 1, 2, 4)):
        means = np.array(DRAWS["means"][str(big)]["sums10"], float) * 10 / big
        assert len(means) == 1000
        spread = _same(float(means.std(ddof=1)), "slide38.spread_of_1000_means", tol=1e-3,
                       pick=lambda v, k=k: v[k])
        assert spread == spreads[k] or abs(spread - spreads[k]) < 1e-3
        ax.hist(means, bins=np.arange(595, 1110, 10), fc=style._tint(FG, 0.30), ec=FG, lw=0.5,
                zorder=3)
        ax.axvline(XBAR, color=MEAN, lw=1.6, zorder=5)
        digits = 2 if big == 100 else 1
        ax.text(0.015, 0.86, f"$N$ = {big}", transform=ax.transAxes, fontsize=TEXT_PT, va="top")
        ax.text(0.985, 0.86, f"spread {n(spread, digits)} km/s\n$s/\\sqrt{{N}}$ = {n(S / math.sqrt(big), digits)} km/s",
                transform=ax.transAxes, fontsize=TEXT_PT, va="top", ha="right", linespacing=1.4)
        ax.yaxis.set_major_locator(mticker.MaxNLocator(3, integer=True))
        ax.minorticks_off()
    _speed_axis(axes[-1], 600, 1100, "mean of $N$ draws − 299 000 (km/s)")
    fig.supylabel("means in a bin of 10 km/s", fontsize=12.5)
    style.save(fig, "viz_p09_means")


def _areas():
    """The demo GaussianAreas: the areas between −z and +z for z = 1, 2, 3."""
    areas = num("slide27.areas_1_2_3")
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    z = np.linspace(-3.9, 3.9, 500)
    f = np.exp(-z ** 2 / 2)
    for k, alpha in ((3, 0.12), (2, 0.22), (1, 0.40)):
        inside = np.abs(z) <= k
        ax.fill_between(z[inside], f[inside], color=CURVE, alpha=alpha, lw=0, zorder=2)
    ax.plot(z, f, color=CURVE, lw=2, zorder=4)
    for k, y, a in zip((1, 2, 3), (1.10, 1.24, 1.38), areas):
        ax.annotate("", xy=(-k, y), xytext=(k, y), arrowprops=dict(arrowstyle="<->", color=FG2, lw=1,
                    shrinkA=0, shrinkB=0, mutation_scale=9), zorder=5)
        _text(ax, 0, y, f"{n(a)}%", FG, halo=False, ha="center", va="center",
              bbox=dict(fc=BG, ec="none", pad=2.5))
        for side in (-k, k):
            ax.plot([side, side], [0, y], color=DIM, lw=0.7, ls=":", zorder=3)
    ax.set(xlim=(-3.9, 3.9), ylim=(0, 1.5), xlabel="$z$", ylabel="height ÷ top")
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.yaxis.set_minor_locator(mticker.NullLocator())
    ax.xaxis.set_major_locator(mticker.MultipleLocator(1))
    ax.xaxis.set_minor_locator(mticker.NullLocator())
    style.save(fig, "viz_p09_areas")


def _more_runs():
    """The demo MeanSpread mode="band": s ÷ √N falls as runs are added, the
    distance of the mean from the reference (117.9 km/s) stays."""
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    big = np.logspace(1, 4.3, 200)
    ax.plot(big, S / np.sqrt(big), color=MEAN, lw=2, zorder=4)
    for k, v in zip((20, 100, 400, 10_000), _same([S / math.sqrt(k) for k in (20, 100, 400, 10_000)],
                                                  "open.band_pm")):
        ax.plot(k, v, "o", color=MEAN, ms=6, mew=0, zorder=5)
        _text(ax, k * 1.12, v * 1.1, n(v, 2 if v < 1 else 1), MEAN, ha="left", va="bottom")
    offset = _same(XBAR - REF, "open.mean_minus_ref")
    ax.axhline(offset, color=SPREAD, lw=2, zorder=3)
    _text(ax, 11.5, offset * 1.13, f"distance from the reference: {n(offset)} km/s", SPREAD, ha="left",
          va="bottom")
    _text(ax, 1900, 2.6, r"$s/\sqrt{N}$", MEAN, ha="left", va="bottom")
    ax.set(xscale="log", yscale="log", xlim=(10, 20_000), ylim=(0.5, 300), xlabel="number of runs $N$",
           ylabel="km/s")
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_formatter(mticker.FuncFormatter(lambda v, _: n(v, 0 if v >= 1 else 1)))
    style.save(fig, "viz_p09_more_runs")


def _combine():
    """The demo CombineTwo: the two Higgs boson masses of 2012 and their
    weighted mean, each with its statistical and systematic ± added in squares."""
    higgs = json.loads((DATA / "p9_higgs.json").read_text())["measurements"]
    total, both = _same([sum(1 / m["sigma"] ** 2 for m in higgs),
                         1 / math.sqrt(sum(1 / m["sigma"] ** 2 for m in higgs))],
                        "higgs2012.combined", tol=1e-4, pick=lambda v: [v[1], v[3]])
    mass = _same(sum(m["value"] / m["sigma"] ** 2 for m in higgs) / total, "higgs2012.combined", tol=1e-4,
                 pick=lambda v: v[2])
    fig, ax = plt.subplots(figsize=(7.2, 2.3))
    rows = [(m["name"], m["value"], m["sigma"], FG) for m in higgs] + [("combined", mass, both, MEAN)]
    ax.axvspan(mass - both, mass + both, color=MEAN, alpha=0.16, lw=0, zorder=1)
    for y, (name, v, e, colour) in enumerate(rows):
        ax.errorbar(v, y, xerr=e, fmt="o", color=colour, ms=6, capsize=4, elinewidth=1.6, capthick=1.6, zorder=5)
        _text(ax, 127.9, y, f"{n(v, 2 if name == 'combined' else 1)} ± {n(e, 2)}", colour, ha="right", va="center")
    ax.set(xlim=(124.3, 128), ylim=(2.6, -0.6), xlabel="mass of the Higgs boson (GeV)")
    ax.set_yticks(range(3), [r[0] for r in rows])
    ax.tick_params(axis="y", which="both", left=False, right=False)
    style.save(fig, "viz_p09_combine")


PRINT_FIGURES = {"viz_p09_means": _means, "viz_p09_areas": _areas, "viz_p09_more_runs": _more_runs,
                 "viz_p09_combine": _combine}
