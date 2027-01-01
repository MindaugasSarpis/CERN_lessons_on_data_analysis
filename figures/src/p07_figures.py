"""Static figures of P7, "Data Visualisation" (course 2027), part A: the
histogram and its counts, the parts of a figure, the before-and-after pairs,
the logarithmic axis, the LHCb figure and the machine's figure.

Family p07: public/figures/viz_p07_*.svg, built with

    pnpm figures --only p07

(The week's other figures, from "Channels and Charts" on, are family p07b.)

Every number comes from lectures/content/data2027/: the days at each tenth
of a degree (p07_hist.json), the 200 draws of 1500 days (p07_draws.json),
July 2025 (p07_july2025.json), every day with its value (p07_series.json),
the 280 flagged values (p07_flagged.json; these two are written by
data2027/p7_07_figures_data.py) and the week's numbers (p7.json). What is
drawn is recomputed here and compared with p7.json; a difference stops the
build (_same).

The roles of the colours, the same in every figure of the week: the days
counted, the whole record or a draw of 1500, in the text colour; what the
slide points at (one bar, the expected count and its root, the three bins
read on the logarithmic axis) in the accent C1; a mark on one value or on
the values read out (the mean, the bin 20-21 °C, the middle of the 200
counts, the bars that do not reach the expected count, the extremes) in
coral C2; the bins of 2 °C in mint C3; the names of the parts in violet C4;
the two years of the legend pair in blue C5 and ochre C6.

The slide of each figure (deck 06_Data_Visualisation.md): hist_1c and hist_1c_mean 4,
hist_1c_side 63, series 5, bin 7, one_bar 10, comb 13, bin2 15, density 17, sample
19, expected 20, spread_counts and spread 22, repeats 23, widths 25, pull
26, anatomy_stage1-7 27, labels_* 28, legend_* 29, size_* 30, log 31, lhcb
33, machine 34.

Two figures do not pass through style.save(), and say why where they are
made: viz_p07_lhcb is a published figure placed unchanged, viz_p07_machine
is a machine's figure drawn by its own code, title and colours
included.
"""
import datetime as dt
import io
import json
import math
import re

import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
ASSETS = style.ROOT / "figures" / "src" / "assets"


def _load(name):
    return json.loads((DATA / name).read_text())


NUM = _load("p7.json")["numbers"]
HIST = _load("p07_hist.json")
DRAWS = _load("p07_draws.json")
JULY = _load("p07_july2025.json")
SERIES = _load("p07_series.json")
FLAGGED = _load("p07_flagged.json")

FG, FG2, DIM = style.FG, style.FG2, style.DIM
PICK = style.C1          # what the slide points at; the expected count
MARK = style.MARK        # the one value a figure reads out: mint, --mark (style guide)
PAIRS = style.C2         # two or more readings marked side by side (extremes, a peak and a dip, the spread of each bin): not --mark, which is one item
TWO = style.C4           # the bins of 2 °C (not C3: mint is --mark, the one item read out)
PART = style.C4          # the names of the parts of a figure
Y1956, Y2008 = style.C5, style.C6

T_LABEL = "daily maximum (°C)"
PER_1 = "days per 1 °C"
N = HIST["days"]                                   # 42 439
K0 = HIST["k0"]                                    # −270: the first entry is −27.0 °C
TENTHS = np.array(HIST["counts"])                  # days at each tenth
EDGES = np.array(DRAWS["edges"], float)            # −27 ... 36
RECORD = np.array(DRAWS["record"])                 # the 63 counts of the record
DRAW1 = np.array(DRAWS["draws"][0])                # the first draw of 1500 days
SIZE = DRAWS["size"]
SEEN = DRAW1 > 0                                   # a point is drawn where the draw has a day
PAIR = (5.07, 3.57)      # one of two figures side by side (grid-2), under a heading or over a caption
PAIR_TALL = (5.07, 4.3)  # ... with neither


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None, pick=None):
    """Stop if a number drawn here is not the number of p7.json."""
    stored = num(key) if pick is None else pick(num(key))
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:
        tol = 1e-9
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p07_figures: {key} is {stored} in p7.json, computed {computed}")
    return computed


def n(x, decimals=0):
    return style.thousands(x, decimals)


def bin_of(left):
    """The index of the bin of 1 °C whose left edge is `left`."""
    return int(left - EDGES[0])


def _checks():
    """The tables agree with each other and with p7.json."""
    assert len(TENTHS) == num("hist_json_entries") and TENTHS.sum() == N == num("tmax_unflagged")
    by_degree = np.array([TENTHS[(TENTHS_AT // 10) == e].sum() for e in EDGES[:-1].astype(int)])
    assert (by_degree == RECORD).all()
    _same(RECORD, "bins1_counts")
    assert len(RECORD) == num("bins1_count") == 63
    assert int((RECORD > 0).sum()) == num("bins1_with_days")
    empty = [[int(EDGES[k]), int(EDGES[k + 1])] for k in np.flatnonzero(RECORD == 0)]
    assert empty == num("bins1_empty") == [[-26, -25]]
    for left, key in ((1, "bin_1_2"), (10, "bin_10_11"), (20, "bin_20_21"), (21, "bin_21_22"),
                      (0, "bin_0_1"), (31, "bin_31_32"), (34, "bin_34_35"), (35, "bin_35_36")):
        _same(RECORD[bin_of(left)], key)
    _same((TENTHS_AT * TENTHS).sum() / 10 / N, "mean")
    assert DRAW1.sum() == SIZE == 1500 and len(DRAWS["draws"]) == 200
    assert [int(DRAW1[bin_of(b)]) for b in (1, 20, 10)] == [69, 67, 35]
    _same(DRAW1[bin_of(10)], "draw1_bin_10_11")


TENTHS_AT = np.arange(K0, K0 + len(TENTHS))        # −270 ... 354
_checks()
MEAN = num("mean")                                 # 10.4389...


def _hist(ax, edges, counts, *, colour=FG, fill=True, lw=1.1, zorder=3):
    """A histogram as a paper draws it: the outline of the bars over a faint
    fill, down to zero at both ends."""
    if fill:
        ax.stairs(counts, edges, fill=True, color=colour, alpha=0.16, lw=0, zorder=zorder - 1)
    ax.stairs(counts, edges, color=colour, lw=lw, zorder=zorder)


def _t_axis(ax, label=True):
    ax.set_xlim(-29, 38)
    ax.set_xticks(range(-20, 31, 10))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(2))
    if label:
        ax.set_xlabel(T_LABEL)


def _record(ax, *, mean=True, text_pt=ex.TEXT_PT):
    """The histogram of slide 4: 42 439 daily maxima in bins of 1 °C, the
    count axis from zero, a thin line at the mean."""
    _hist(ax, EDGES, RECORD)
    if mean:
        ax.plot([MEAN, MEAN], [0, 2330], color=MARK, lw=1.2, zorder=4)
        ax.text(MEAN + 0.5, 2330, f"mean {n(MEAN, 1)} °C", color=MARK, fontsize=text_pt,
                ha="left", va="top")
    _t_axis(ax)
    ax.set(ylabel=PER_1, ylim=(0, 2400))


# ---- slides 4 and 61 ----------------------------------------------------------------

def _hist_1c(side=False):
    """side: the same on the canvas of a figure beside a table (the answer,
    slide 63), so that its labels keep their size there."""
    fig, ax = plt.subplots(figsize=ex.SIDE if side else (9.4, 3.3))
    _record(ax)
    assert n(MEAN, 1) == "10.4"
    style.save(fig, "viz_p07_hist_1c_side" if side else "viz_p07_hist_1c")


def _hist_1c_mean():
    """The axes of viz_p07_hist_1c with the mean alone: slide 4 before its
    click, while the room sketches the bars it expects."""
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    ax.plot([MEAN, MEAN], [0, 2330], color=MARK, lw=1.2, zorder=4)
    ax.text(MEAN + 0.5, 2330, f"mean {n(MEAN, 1)} °C", color=MARK, fontsize=ex.TEXT_PT, ha="left", va="top")
    _t_axis(ax)
    ax.set(ylabel=PER_1, ylim=(0, 2400))
    for label in ax.get_yticklabels():   # kept in the layout, not seen: they would give the tallest bar away
        label.set_alpha(0)
    style.save(fig, "viz_p07_hist_1c_mean")


MONTHS = _load("p07_month_hist.json")


def _hist_seasons():
    """The histogram of slide 4 split by month: November to March, May to
    September, and April with October, each from zero, under the outline of
    all days. The colour carries the month (slide 37)."""
    left = np.arange(-30, -30 + len(MONTHS["counts"][0]))
    by = np.array(MONTHS["counts"])
    keep = (left >= EDGES[0]) & (left < EDGES[-1])
    assert by.sum() == by[:, keep].sum() == N and (by.sum(axis=0)[keep] == RECORD).all()
    groups = [("November to March", [11, 12, 1, 2, 3], style.C1, (-5.2, 1500), "right"),
              ("May to September", [5, 6, 7, 8, 9], style.C2, (26.2, 1300), "left"),
              ("April and October", [4, 10], style.C3, (10.5, 850), "center")]
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    share = {}
    for name, months, colour, (x, y), ha in groups:
        c = by[[m - 1 for m in months]].sum(axis=0)[keep]
        share[name] = c
        _hist(ax, EDGES, c, colour=colour, lw=1.3)
        ax.text(x, y, name, color=colour, fontsize=ex.TEXT_PT, ha=ha, va="bottom")
    ax.stairs(RECORD, EDGES, color=FG2, lw=0.9, zorder=5)
    cold, warm = share["November to March"][bin_of(1)], share["May to September"][bin_of(20)]
    assert (cold, warm, share["April and October"][bin_of(10)]) == (1889, 1369, 576)
    assert n(100 * cold / 2016) == "94" and n(100 * warm / 1490) == "92"
    _t_axis(ax)
    ax.set(ylabel=PER_1, ylim=(0, 2400))
    style.save(fig, "viz_p07_hist_seasons")


def _cycle(model_shown=True):
    """Why the dip lies at the mean (slide 63, after its click). Left: the
    cosine of one year through the values, with the days it spends in the
    degree at its middle and in the degree at its top. Right: the counts of
    slide 4 and, as a step line, what the cosine with the scatter of the days
    about it predicts (without it: the click before)."""
    start = dt.date.fromisoformat(SERIES["start"])
    days = [(start + dt.timedelta(k), t / 10) for k, t in enumerate(SERIES["tenths"]) if t is not None]
    v = np.array([t for _, t in days])
    w = np.array([2 * math.pi * (d.timetuple().tm_yday - 1) / 365.25 for d, _ in days])
    assert len(v) == N
    a, b = 2 * np.mean((v - MEAN) * np.cos(w)), 2 * np.mean((v - MEAN) * np.sin(w))
    swing = math.hypot(a, b)
    miss = float(np.std(v - MEAN - a * np.cos(w) - b * np.sin(w)))
    assert f"{swing:.2f}" == "13.35" and n(miss, 1) == "4.6"
    day = np.arange(365.25)
    curve = MEAN + a * np.cos(2 * math.pi * day / 365.25) + b * np.sin(2 * math.pi * day / 365.25)
    phi = np.vectorize(lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2))))
    model = N * np.array([np.mean(phi((r - curve) / miss) - phi((l - curve) / miss))
                          for l, r in zip(EDGES[:-1], EDGES[1:])])
    at = {left: model[bin_of(left)] for left in (1, 10, 19)}
    assert [round(at[k], -1) for k in (1, 10, 19)] == [1350, 1100, 1350], at
    middle = 365.25 / (math.pi * swing)
    top = 365.25 * math.acos(1 - 1 / swing) / math.pi
    assert n(middle, 0) == "9" and n(top, 0) == "45"
    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 3.3), width_ratios=(1, 1.55))
    left.plot(day, curve, color=PICK, lw=1.8, zorder=3)
    peak = MEAN + swing
    for lo, colour, text, x, y, va in ((MEAN - 0.5, MARK, f"{n(middle, 0)} days a year\nin this degree", 196, MEAN - 1.2, "top"),
                                       (peak - 1, PAIRS, f"{n(top, 0)} days a year in this degree", 196, peak + 0.9, "bottom")):
        left.axhspan(lo, lo + 1, color=colour, alpha=0.4, lw=0, zorder=2)
        left.text(x, y, text, color=colour, fontsize=ex.TEXT_PT, ha="center", va=va, linespacing=1.15)
    left.set(xlim=(0, 365), ylim=(-6, 29), xlabel="day of the year", ylabel=T_LABEL)
    left.set_xticks([0, 100, 200, 300])
    _hist(right, EDGES, RECORD)
    right.text(-27, 2230, f"{n(N)} days", color=FG, fontsize=ex.TEXT_PT, ha="left", va="top")
    assert (round(model[bin_of(-3)]), RECORD[bin_of(-3)]) == (1149, 866)   # too many days below zero
    if model_shown:
        right.stairs(model, EDGES, color=PICK, lw=1.8, baseline=None, zorder=5)
        right.text(-27, 2040, "cosine with the\ndays’ scatter", color=PICK, fontsize=ex.TEXT_PT, ha="left", va="top",
                   linespacing=1.15)
    _t_axis(right)
    right.set(ylabel=PER_1, ylim=(0, 2400))
    style.save(fig, "viz_p07_cycle" if model_shown else "viz_p07_cycle_open")


# ---- slide 5 -------------------------------------------------------------------------

def _series():
    """Every value at its date: one thin line that joins each measured day
    to the next and is open where a day has no value; a day with no measured
    neighbour is a dot. The lowest and the highest value carry their number."""
    start = dt.date.fromisoformat(SERIES["start"])
    v = np.array([np.nan if t is None else t / 10 for t in SERIES["tenths"]])
    has = ~np.isnan(v)
    assert int(has.sum()) == N == SERIES["days"]
    # runs of consecutive measured days
    padded = np.concatenate(([False], has, [False]))
    begins, ends = np.flatnonzero(padded[1:] & ~padded[:-1]), np.flatnonzero(~padded[1:] & padded[:-1])
    lengths = ends - begins
    _same([len(lengths), int((lengths == 1).sum()), int(lengths.max())], "runs")
    days = np.array([start + dt.timedelta(int(k)) for k in range(len(v))])
    year = np.array([d.year + (d.timetuple().tm_yday - 1) / (366 if d.year % 4 == 0 and
                     (d.year % 100 or d.year % 400 == 0) else 365) for d in days])
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    with mpl.rc_context({"path.simplify": True, "path.simplify_threshold": 0.25}):
        ax.plot(year, v, color=FG, lw=0.35, solid_joinstyle="round", zorder=2)
        single = begins[lengths == 1]
        ax.plot(year[single], v[single], ls="", marker="o", ms=1.0, mew=0, color=FG, zorder=2)
        for key, dy, va in (("lowest", -1.0, "top"), ("highest", 1.0, "bottom")):
            value, date = num(key)
            k = (dt.date.fromisoformat(date) - start).days
            assert v[k] == value == (np.nanmin(v) if key == "lowest" else np.nanmax(v))
            ax.plot(year[k], value, "o", ms=6.5, mfc="none", mec=PAIRS, mew=1.4, zorder=4)
            ex.halo(ax.text(year[k] + 1.2, value + dy, f"{n(value, 1)} °C", color=PAIRS,
                            fontsize=ex.TEXT_PT, ha="left", va=va, zorder=5))
        without = num("tmax_years_without")[-2:]
        assert without == [1916, 1917] and not has[(year >= 1916) & (year < 1918)].any()
        ax.set(xlabel="year", ylabel=T_LABEL, xlim=(1898.5, 2027), ylim=(-33, 42))
        ax.set_xticks(range(1900, 2021, 20))
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
        ax.set_yticks(range(-30, 41, 10))
        style.save(fig, "viz_p07_series")
    size = (style.OUT / "viz_p07_series.svg").stat().st_size
    assert size < 1_000_000, f"viz_p07_series.svg is {size} bytes: over the brief's 1 MB"


# ---- slide 7 -------------------------------------------------------------------------

def _bin():
    """explainers.bin_and_density: the first three maxima of July 2025 drop
    into their bins of 1 °C."""
    first = [r["tmax"] for r in JULY["rows"] if r["tmax"] is not None][:3]     # 3 July is empty
    _same(first, "july2025_first_three")
    assert first == [21.8, 27.3, 22.9]
    fig = ex.bin_and_density(first, np.arange(20, 30), xlabel=T_LABEL, ylabel=PER_1, unit="°C",
                             size=(9.4, 3.3))
    style.save(fig, "viz_p07_bin")


# ---- slide 10 ------------------------------------------------------------------------

def _one_bar():
    """The histogram of slide 4 with the bar 1-2 °C in the mark colour (one bin among like bins) and its
    height read on the count axis."""
    k = bin_of(1)
    count = int(RECORD[k])
    assert count == 2016 == RECORD.max()
    fig, ax = plt.subplots(figsize=ex.SIDE)
    _record(ax, mean=False)
    ax.stairs(RECORD[k:k + 1], EDGES[k:k + 2], fill=True, color=MARK, lw=0, zorder=4)
    ax.plot([-29, EDGES[k]], [count, count], color=MARK, lw=1.1, ls=(0, (4, 3)), zorder=4)
    ax.text(-27.5, count + 35, f"{count} days", color=MARK, fontsize=ex.TEXT_PT, ha="left",
            va="bottom")
    ax.text(EDGES[k + 1] + 1.0, count, "the bin 1–2 °C", color=MARK, fontsize=ex.TEXT_PT,
            ha="left", va="center")
    style.save(fig, "viz_p07_one_bar")


# ---- slide 13 ------------------------------------------------------------------------

def _comb():
    """0 to 2 °C in bins of 0.05 °C: the file writes tenths, so every other
    bin holds no value."""
    width = 0.05
    edges = np.round(np.arange(42) * width, 2)                 # 0.00 ... 2.05: 41 bins
    counts = np.zeros(41, int)
    for t in range(0, 21):                                     # the tenths 0.0 ... 2.0
        counts[2 * t] = TENTHS[t - K0]
    _same([len(counts), int((counts == 0).sum())], "bins005_0_205")
    _same(int((counts > 0).sum()), "tenths_0_to_2_present")
    assert counts[::2].sum() == RECORD[bin_of(0)] + RECORD[bin_of(1)] + TENTHS[20 - K0]
    fig, ax = plt.subplots(figsize=ex.SIDE)
    _hist(ax, edges, counts)
    ax.set(xlabel=T_LABEL, ylabel="days per 0.05 °C", xlim=(-0.06, 2.11),
           ylim=(0, 1.12 * counts.max()))
    ax.set_xticks([0, 0.5, 1, 1.5, 2], ["0", "0.5", "1", "1.5", "2"])
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(0.1))
    style.save(fig, "viz_p07_comb")


# ---- slides 15 and 17 ----------------------------------------------------------------

EDGES2 = np.arange(-28, 37, 2.0)                               # 0-2 °C is one of the bins
RECORD2 = np.array([TENTHS[(TENTHS_AT >= 10 * a) & (TENTHS_AT < 10 * a + 20)].sum()
                    for a in EDGES2[:-1]])


def _bin2():
    """The same days in bins of 1 °C and of 2 °C, on one count range: each
    bar of the right panel holds two bars of the left one."""
    k2 = int(np.argmax(RECORD2))
    _same([EDGES2[k2], RECORD2[k2]], "bins2_tallest")
    assert RECORD2.sum() == N and RECORD2[k2] == 3873 == RECORD[bin_of(0)] + RECORD[bin_of(1)]
    _same(RECORD2[int((20 - EDGES2[0]) / 2)], "bin2_20_22")
    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 3.3))
    _hist(left, EDGES, RECORD)
    _hist(right, EDGES2, RECORD2, colour=TWO)
    for ax, label, x, top, colour in ((left, PER_1, 1.5, 2016, FG),
                                      (right, "days per 2 °C", 1.0, 3873, TWO)):
        _t_axis(ax)
        ax.set(ylabel=label, ylim=(0, 4400))
        ax.text(x, top + 70, str(top), color=colour, fontsize=ex.TEXT_PT, ha="center", va="bottom")
    style.save(fig, "viz_p07_bin2")


def _density():
    """Both histograms as densities on one axis: share of the days per °C."""
    d1, d2 = RECORD / N / 1.0, RECORD2 / N / 2.0
    _same(d1[bin_of(1)], "density_1_2")
    _same(d2[int(np.argmax(RECORD2))], "density_0_2")
    _same([float((d1 * 1.0).sum()), float((d2 * 2.0).sum())], "density_area_check")
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    _hist(ax, EDGES, d1)
    ax.stairs(d2, EDGES2, color=TWO, lw=2.0, zorder=4)
    kw = dict(fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.plot([24.5, 27], [0.047] * 2, color=FG, lw=1.1)
    ax.text(27.8, 0.047, "bins of 1 °C", color=FG, **kw)
    ax.plot([24.5, 27], [0.0415] * 2, color=TWO, lw=2.0)
    ax.text(27.8, 0.0415, "bins of 2 °C", color=TWO, **kw)
    _t_axis(ax)
    ax.set(ylabel="density (per °C)", ylim=(0, 0.054))
    ax.set_yticks([0, 0.01, 0.02, 0.03, 0.04, 0.05])
    style.save(fig, "viz_p07_density")


# ---- slide 19 ------------------------------------------------------------------------

def _sample():
    """The first draw of 1500 days in bins of 1 °C."""
    _same(int(SEEN.sum()), "draw1_bins_with_days")
    assert [[int(EDGES[k]), int(DRAW1[k])] for k in np.argsort(-DRAW1, kind="stable")[:4]] \
        == num("draw1_tallest")
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    _hist(ax, EDGES, DRAW1)
    _t_axis(ax)
    ax.set(ylabel=PER_1, ylim=(0, 80))
    style.save(fig, "viz_p07_sample")


# ---- the 200 draws against the expected count ---------------------------------------------

STEPS = (9.4, 3.15)      # the full width over one line of steps and a caption
PULL_SIZE = (9.4, 2.8)
SPREAD_ORDER = (31, 10, 20, 1)     # by the days expected in 1500


def _counts_of(left):
    return np.array([d[bin_of(left)] for d in DRAWS["draws"]])


def _spread(with_root=True, with_half=True):
    """Four bins, the 200 counts of each as dots on one count axis (a dot a
    draw, spread upwards by a fixed pattern), the expected count as a stroke
    in the accent, the middle 136 of the 200 as a bracket under the dots;
    beside each row its numbers. with_root: the last column, the square root
    of the expected count (it comes when the slide has named the root);
    with_half=False: without the scatter as well, before the room has guessed it."""
    fig = plt.figure(figsize=STEPS, layout="none")
    fig._course_diagram = True
    ax = fig.add_axes([0.095, 0.17, 0.475, 0.70])
    rng = np.random.default_rng(3)
    ax.set(xlim=(-2, 96), ylim=(3.55, -0.5), xlabel="days in the bin, in a draw of 1500 days")
    ax.set_yticks([])
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    cols = [(0.625, "expected"), (0.745, "middle 136"), (0.865, "half of it"), (0.96, "root of\nexpected")]
    trans = ax.get_yaxis_transform()

    def at(x):                                     # figure fraction -> fraction of the axes' width
        return (x - 0.095) / 0.475

    if not with_root:
        cols = cols[:-1]
    if not with_half:
        cols = cols[:2]
    for x, name in cols:
        fig.text(x, 0.935, name, color=FG2, fontsize=ex.TEXT_PT, ha="center", va="center", linespacing=1.05)
    for row, left in enumerate(SPREAD_ORDER):
        c, e, stored = np.sort(_counts_of(left)), EXPECTED[bin_of(left)], num("spread4")[str(left)]
        lo, hi = int(c[32]), int(c[167])
        assert [lo, hi] == stored["middle136"] and abs(e - stored["expected"]) < 1e-9
        assert (hi - lo) / 2 == stored["half_width"] and abs(math.sqrt(e) - stored["root"]) < 1e-9
        mid = (c >= lo) & (c <= hi)
        y = row - 0.02 - 0.27 * rng.random(len(c)) * 1.25
        x = c + 0.5 * (rng.random(len(c)) - 0.5)
        ax.plot(x[mid], y[mid], "o", ms=3.0, color=FG, mew=0, alpha=0.85, zorder=3)
        ax.plot(x[~mid], y[~mid], "o", ms=3.0, color=DIM, mew=0, alpha=0.85, zorder=3)
        ax.plot([e, e], [row - 0.42, row + 0.12], color=PICK, lw=2.0, zorder=4)
        ax.plot([lo, lo, hi, hi], [row + 0.13, row + 0.22, row + 0.22, row + 0.13], color=PAIRS, lw=1.6,
                solid_joinstyle="miter", zorder=4)
        ax.text(at(0.082), row, f"{left}–{left + 1} °C", transform=trans, color=FG, fontsize=12.5,
                ha="right", va="center", clip_on=False)
        for (xc, _), text, colour in zip(cols, (n(e, 1), f"{lo} to {hi}", n(stored["half_width"], 1),
                                                n(math.sqrt(e), 1)), (PICK, PAIRS, PAIRS, PICK)):
            ax.text(at(xc), row, text, transform=trans, color=colour, fontsize=13.5, ha="center", va="center",
                    clip_on=False)
    grow = num("spread4_growth")
    assert n(grow[0], 0) == "18" and n(grow[1], 2) == "4.25" and abs(grow[1] ** 2 - grow[0]) < 0.1
    style.save(fig, "viz_p07_spread" if with_root else "viz_p07_spread_counts" if with_half
               else "viz_p07_spread_open")


def _spread_counts():
    _spread(with_root=False)


def _spread_open():
    _spread(with_root=False, with_half=False)


def _repeats():
    """The bin 1-2 °C in the first ten draws: each count with its error bar,
    count ± its root, against the expected count as a line; the bars that do
    not reach the line in coral (the drawing of explainers.error_bar)."""
    counts = _counts_of(1)
    _same(counts[:10], "draws_bin_1_2_first10")
    _same([counts.min(), counts.max()], "draws_bin_1_2_range")
    _same(counts.mean(), "draws_bin_1_2_mean")
    level = EXPECTED[bin_of(1)]
    _same(level, "expected_bin_1_2")
    c1 = int(counts[0])
    _same([c1, math.sqrt(c1), c1 - math.sqrt(c1), c1 + math.sqrt(c1)], "draw1_bar_1_2")
    reach = np.abs(counts - level) <= np.sqrt(counts)
    assert int(reach.sum()) == num("spread4")["1"]["bar_reaches_expected"] == 133
    ten, yes = counts[:10], reach[:10]
    assert yes.tolist() == num("draws_bar_reaches_first10") and int(yes.sum()) == 6
    draws = np.arange(1, 11)
    fig, ax = plt.subplots(figsize=STEPS)
    ax.plot([0.35, 10.65], [level, level], color=PICK, lw=2.0, zorder=2)
    ax.text(10.75, level, f"expected\n{n(level, 1)}", color=PICK, fontsize=ex.TEXT_PT, ha="left", va="center",
            linespacing=1.15, clip_on=False)
    bar = dict(fmt="o", ms=6.0, capsize=4.5, elinewidth=1.6, capthick=1.6, zorder=5)
    for sel, colour in ((yes, FG), (~yes, MARK)):
        ax.errorbar(draws[sel], ten[sel], yerr=np.sqrt(ten[sel]), color=colour, **bar)
    for d, c, ok in zip(draws, ten, yes):
        ax.text(d + 0.12, c - (1.2 if c < level else 0), f"{c}" if d > 1 else f"{c} ± {n(math.sqrt(c), 1)}",
                color=FG if ok else MARK, fontsize=ex.TEXT_PT, ha="left", va="top" if c < level else "bottom")
    ax.text(0.45, 102.5, f"the bar reaches {n(level, 1)}: {int(yes.sum())} of 10", color=FG, fontsize=ex.TEXT_PT,
            ha="left", va="center")
    ax.text(4.0, 102.5, f"it does not: {10 - int(yes.sum())} of 10", color=MARK, fontsize=ex.TEXT_PT, ha="left",
            va="center")
    ax.set(xlabel="draw of 1500 days", ylabel="days at 1–2 °C", xlim=(0.3, 11.75), ylim=(42, 107))
    ax.set_xticks(draws)
    ax.xaxis.set_minor_locator(mticker.NullLocator())
    ax.yaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(5))
    style.save(fig, "viz_p07_repeats")


# where the numbers of _widths stand: the middle of the text (°C), its foot (days); peak, dip
WIDTH_LABELS = {2: ((1.5, 30), (16, 22.5)), 10: ((1.5, 78.5), (12.5, 12.5)), 100: ((-6, 505), (5, 375))}


def _widths():
    """Draw 1 in bins of 0.2, 1 and 10 °C, each count with its error bar.
    The two bins read out: the fullest of the cold peak and the one that
    holds 11.0 °C, the dip of the record."""
    sample = np.array(HIST["sample"]["counts"])
    assert sample.sum() == SIZE == HIST["sample"]["days"]
    stored = num("draw1_widths")
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.55))
    for ax, w, ymax in zip(axes, (2, 10, 100), (36, 90, 560)):
        first = int(math.floor(K0 / w)) * w
        left = np.arange(first, 360, w)
        c = np.array([sample[(TENTHS_AT >= a) & (TENTHS_AT < a + w)].sum() for a in left])
        assert c.sum() == SIZE
        s = stored[f"{w / 10:g}"]
        on = c > 0
        assert int(on.sum()) == s["bins"]
        mid = (left + w / 2) / 10
        thin = w == 2
        ax.errorbar(mid[on], c[on], yerr=np.sqrt(c[on]), color=FG, fmt="o", ms=1.9 if thin else 4.0,
                    capsize=0 if thin else 2.2, elinewidth=0.7 if thin else 1.1, zorder=3, alpha=0.75 if thin else 1)
        for key, (tx, ty) in zip(("peak", "dip"), WIDTH_LABELS[w]):
            a, count, root = s[key]
            k = int(np.flatnonzero(left == round(a * 10))[0])
            assert c[k] == count and abs(math.sqrt(count) - root) < 1e-9
            ax.errorbar(mid[k:k + 1], c[k:k + 1], yerr=[root], color=PAIRS, fmt="o", ms=4.6, capsize=2.6,
                        elinewidth=1.4, zorder=6)
            if thin and key == "dip":              # its number stands above the crowd, joined by a thin line
                ax.plot([mid[k], mid[k]], [count + root, ty - 0.3], color=PAIRS, lw=0.7, ls=(0, (2, 2)), zorder=6)
            ax.text(tx, ty, f"{count} ± {n(root, 1)}", color=PAIRS, fontsize=ex.TEXT_PT, ha="center", va="bottom",
                    zorder=7)
        _t_axis(ax)
        ax.set(ylabel=f"days per {w / 10:g} °C", ylim=(0, ymax))
        style.panel_label(ax, f"bins of {w / 10:g} °C")
    style.save(fig, "viz_p07_widths")


# ---- points, bars, the expected count, the pull ------------------------------------------

EXPECTED = RECORD / N * SIZE                       # what the whole record predicts for 1500 days
MID = (EDGES[:-1] + EDGES[1:]) / 2
BAR = np.sqrt(DRAW1)
WITH_PULL = DRAW1 >= 10                            # the 37 bins of the pull
PULL = np.where(WITH_PULL, (DRAW1 - EXPECTED) / np.where(BAR > 0, BAR, 1), np.nan)
B20 = bin_of(20)


def _check_pulls():
    _same(EXPECTED[B20], "expected_20_21")
    _same(EXPECTED[bin_of(1)], "expected_bin_1_2")
    _same([DRAW1[B20], BAR[B20]], "draw1_20_21")
    _same(int(WITH_PULL.sum()), "bins_10_or_more")
    z = PULL[WITH_PULL]
    _same(int((np.abs(z) <= 1).sum()), "within_one_bar")
    _same(int((np.abs(z) <= 2).sum()), "within_two_bars")
    order = np.argsort(-np.abs(np.nan_to_num(PULL)), kind="stable")[:2]
    _same([[EDGES[k], abs(PULL[k])] for k in order], "farthest_two")
    _same(PULL[B20], "pull_20_21")
    assert order[0] == B20 and n(num("pull_20_21_slide"), 1) == "1.7"


_check_pulls()
POINT = dict(fmt="o", ms=4.2, capsize=2.2, elinewidth=1.1, capthick=1.1)


def _points(ax, *, bars=True, marked=None, zorder=5):
    """The counts of draw 1 as points, with their bars; the bin `marked` in coral."""
    for sel, colour in ((SEEN & (np.arange(len(MID)) != marked), FG),
                        (np.arange(len(MID)) == marked, MARK)):
        if not sel.any():
            continue
        if bars:
            ax.errorbar(MID[sel], DRAW1[sel], yerr=BAR[sel], color=colour, zorder=zorder, **POINT)
        else:
            ax.plot(MID[sel], DRAW1[sel], "o", ms=POINT["ms"], color=colour, zorder=zorder)


def _step(ax, **kw):
    return ax.stairs(EXPECTED, EDGES, color=PICK, lw=1.7, baseline=None, zorder=3, **kw)


def _names(ax):
    """A name at each: the points and the step line."""
    ax.text(0.035, 0.94, "1500 days", transform=ax.transAxes, color=FG, fontsize=ex.TEXT_PT,
            ha="left", va="top")
    ax.annotate(f"expected from\nall {n(N)} days", xy=(0.035, 0.94), xycoords="axes fraction", xytext=(0, -17),
                textcoords="offset points", color=PICK, fontsize=ex.TEXT_PT, ha="left", va="top", linespacing=1.25)


def _expected(read=True):
    """Draw 1 as points without their bars (the bar comes after it), the
    expected counts as a step line; the bin 1-2 °C read out. read=False: its
    expected count is not yet written, the slide works it out first."""
    fig, ax = plt.subplots(figsize=(9.4, 3.05))
    _step(ax)
    k = bin_of(1)
    _points(ax, bars=False, marked=k)
    _names(ax)
    ax.annotate(f"1–2 °C: {DRAW1[k]} counted" + (f", {n(EXPECTED[k], 1)} expected" if read else ""), xy=(MID[k], EXPECTED[k]),
                xytext=(0, 6), textcoords="offset points", color=MARK, fontsize=ex.TEXT_PT, ha="center", va="bottom")
    _t_axis(ax)
    ax.set(ylabel=PER_1, ylim=(0, 88))
    style.save(fig, "viz_p07_expected" if read else "viz_p07_expected_open")


def _pull_panel(low, *, marked=None, label=True):
    low.axhspan(-1, 1, color=ex.REF, alpha=0.22, lw=0)
    low.axhline(0, color=PICK, lw=1.4, zorder=2)
    sel = WITH_PULL & (np.arange(len(MID)) != marked)
    low.plot(MID[sel], PULL[sel], "o", ms=POINT["ms"], color=FG, zorder=5)
    if marked is not None:
        low.plot(MID[marked], PULL[marked], "o", ms=POINT["ms"] + 1, color=MARK, zorder=6)
        if label:
            low.annotate(f"{style.signed(num('pull_20_21_slide'), 1)} bars",
                         xy=(MID[marked], PULL[marked]), xytext=(7, 0), textcoords="offset points",
                         color=MARK, fontsize=11.5, ha="left", va="center")
    low.set(ylim=(-2.7, 2.7), ylabel="pull (bars)")
    low.set_yticks([-2, -1, 0, 1, 2])
    low.yaxis.set_minor_locator(mticker.NullLocator())


def _pull():
    """The counts of draw 1 with their bars and the expected counts, over the
    pull of each bin of 10 days or more; the bin 20-21 °C, the farthest, in
    coral in both panels."""
    fig, (top, low) = plt.subplots(2, 1, figsize=PULL_SIZE, sharex=True, height_ratios=(1.75, 1))
    _step(top)
    _points(top, marked=B20)
    _names(top)
    top.set(ylabel=PER_1, ylim=(0, 88))
    _pull_panel(low, marked=B20)
    _t_axis(low)
    fig.align_ylabels((top, low))
    style.save(fig, "viz_p07_pull")


# ---- slide 27: the parts of a figure, seven states of one canvas ---------------------

def _anatomy(stage):
    """1 the counts as points; 2 their error bars; 3 the expected count as a
    step line; 4 ticks and axis labels with units; 5 the legend; 6 the lower
    panel of pulls; 7 the names of the parts. Every state is drawn on the
    same canvas with the same two frames, so nothing moves between them."""
    fig = plt.figure(figsize=ex.FULL, layout="none")
    fig._course_diagram = True                     # save() keeps the whole canvas
    top = fig.add_axes([0.075, 0.44, 0.70, 0.535])
    low = fig.add_axes([0.075, 0.105, 0.70, 0.20])
    _points(top, bars=stage >= 2)
    if stage >= 3:
        _step(top, label="expected from all days")
    for ax in (top, low):
        _t_axis(ax)
    top.set(ylabel=PER_1, ylim=(0, 100))
    if stage < 4:
        top.tick_params(which="both", bottom=False, top=False, left=False, right=False,
                        labelbottom=False, labelleft=False)
        top.xaxis.label.set_visible(False)
        top.yaxis.label.set_visible(False)
    if stage >= 5:
        handle = top.errorbar([np.nan], [np.nan], yerr=[1.0], color=FG, **POINT)
        handles, labels = top.get_legend_handles_labels()
        top.legend([handle, *handles], ["1500 days", *labels], loc="upper left",
                   fontsize=ex.TEXT_PT, handlelength=1.6, borderaxespad=0.8)
    if stage >= 6:
        _pull_panel(low)
    else:
        low.set_visible(False)
    if stage >= 7:
        name = dict(color=PART, fontsize=13, va="center", transform=fig.transFigure)

        def lead(text, at, to, ax=None, ha="left"):
            """The name at `at` (figure fractions) and a line to `to` (data
            of ax, or figure fractions)."""
            fig.text(*at, text, ha=ha, **name)
            end = fig.transFigure.inverted().transform(ax.transData.transform(to)) if ax else to
            gap = 0.008 if ha == "left" else -0.008
            start = (at[0] - gap, at[1])
            fig.add_artist(plt.Line2D([start[0], end[0]], [start[1], end[1]], color=PART, lw=1.0,
                                      transform=fig.transFigure, zorder=10))
            fig.add_artist(plt.Line2D([end[0]], [end[1]], marker="o", ms=3.4, color=PART,
                                      transform=fig.transFigure, zorder=10))

        k_point, k_bar = bin_of(24), B20
        lead("error bar", (0.81, 0.91), (MID[k_bar], DRAW1[k_bar] + BAR[k_bar]), top)
        lead("point", (0.81, 0.80), (MID[k_point], DRAW1[k_point]), top)
        lead("expected count", (0.81, 0.69), (EDGES[bin_of(28)], EXPECTED[bin_of(27)] * 0.5
                                              + EXPECTED[bin_of(28)] * 0.5), top)
        lead("axis", (0.81, 0.405), (0.755, 0.44))
        lead("label", (0.81, 0.345), (0.505, 0.345))
        lead("lower panel", (0.81, 0.205), (0.775, 0.205))
        lead("tick", (0.17, 0.655), (-29, 40), top)
        lead("legend", (0.385, 0.905), (0.315, 0.905))
    style.save(fig, f"viz_p07_anatomy_stage{stage}")


# ---- slide 28: axis labels -----------------------------------------------------------

def _labels(after):
    """The same histogram with the names of the file on its axes, the values
    in tenths as the file has them (before), and with quantity and unit."""
    fig, ax = plt.subplots(figsize=PAIR)
    if after:
        _record(ax, mean=False)
    else:
        _hist(ax, 10 * EDGES, RECORD)
        assert 10 * EDGES[0] == K0 == -270 and TENTHS_AT[-1] == 354
        ax.set(xlabel="TMAX", ylabel="count", xlim=(-290, 380), ylim=(0, 2400))
        ax.set_xticks(range(-200, 301, 100))
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(20))
    style.save(fig, "viz_p07_labels_after" if after else "viz_p07_labels_before")


# ---- slide 29: a legend, a name at each line -----------------------------------------

def _legend(after):
    """The monthly means of the daily maximum in 1956 and in 2008. Before: a
    legend, each year beside a sample of its line (no frame, as every legend
    of the course). After: a name at each line, at February, where the two
    lines lie farthest apart. Nothing else differs."""
    m56, m08 = np.array(num("monthly_means_1956")), np.array(num("monthly_means_2008"))
    assert len(m56) == len(m08) == 12 and num("monthly_complete_1956") and num("monthly_complete_2008")
    assert n(m56[1], 1) == "−9.1" and n(m08[1], 1) == "3.2"
    assert int(np.argmax(np.abs(m08 - m56))) == 1
    months = np.arange(1, 13)
    fig, ax = plt.subplots(figsize=PAIR)
    for y, colour, year in ((m56, Y1956, "1956"), (m08, Y2008, "2008")):
        ax.plot(months, y, "-o", color=colour, lw=1.8, ms=4.5, label=year)
    if after:
        ax.annotate("1956", xy=(2, m56[1]), xytext=(9, -3), textcoords="offset points",
                    color=Y1956, fontsize=13, ha="left", va="top")
        ax.annotate("2008", xy=(2, m08[1]), xytext=(-4, 8), textcoords="offset points",
                    color=Y2008, fontsize=13, ha="center", va="bottom")
    else:
        ax.legend(loc="upper left", fontsize=13, labelcolor=FG, borderaxespad=0.9)
    ax.set(xlabel="month", ylabel="mean daily maximum (°C)", xlim=(0.4, 12.6), ylim=(-13, 29))
    ax.set_xticks(months, list("JFMAMJJASOND"))
    ax.set_yticks(range(-10, 21, 10))
    ax.yaxis.set_minor_locator(mticker.MultipleLocator(2))
    style.save(fig, "viz_p07_legend_after" if after else "viz_p07_legend_before")


# ---- slide 30: the size of the type --------------------------------------------------

def _size(room):
    """The histogram of slide 4 with its type sized for a printed page (half
    the size) and for the room; nothing else differs."""
    fig, ax = plt.subplots(figsize=PAIR_TALL)
    if room:
        _record(ax)
    else:
        small = 5.5
        _record(ax, text_pt=small)
        ax.tick_params(which="both", labelsize=small * style.TICK_PT / 12.5)
        ax.xaxis.label.set_size(small)
        ax.yaxis.label.set_size(small)
    style.save(fig, "viz_p07_size_room" if room else "viz_p07_size_small")


# ---- slide 31: the logarithmic axis --------------------------------------------------

def _log():
    """The counts of slide 4 as points, the count axis linear and
    logarithmic. Not explainers.log_axis: the slide's sentence is about the
    bins beyond 32 °C, which lie on the floor of the linear axis and can be
    read on the logarithmic one, so both panels keep the temperature axis;
    the two rulers of the explainer have none. Its bracket "x 10" is kept."""
    read = [(35, "bin_35_36"), (34, "bin_34_35"), (31, "bin_31_32")]
    assert [int(RECORD[bin_of(a)]) for a, _ in read] == [1, 14, 112]
    assert RECORD.min() == 0 and RECORD[RECORD > 0].min() == 1 and RECORD.max() == 2016
    picked = np.isin(np.arange(len(RECORD)), [bin_of(a) for a, _ in read])
    fig, (lin, log) = plt.subplots(1, 2, figsize=(9.4, 3.3))
    for ax, sel in ((lin, np.ones(len(RECORD), bool)), (log, RECORD > 0)):
        ax.plot(MID[sel & ~picked], RECORD[sel & ~picked], "o", ms=3.6, color=FG, zorder=3)
        ax.plot(MID[picked], RECORD[picked], "o", ms=4.6, color=PICK, zorder=4)
        _t_axis(ax)
        ax.set_ylabel(PER_1)
    lin.set_ylim(0, 2400)
    log.set(yscale="log", ylim=(0.55, 6000))
    log.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    log.yaxis.set_minor_locator(mticker.LogLocator(base=10, subs=range(2, 10), numticks=12))
    log.yaxis.set_minor_formatter(mticker.NullFormatter())
    style.panel_label(lin, "linear")
    style.panel_label(log, "logarithmic")
    for (a, key), (dx, dy, ha) in zip(read, ((-7, 0, "right"), (-7, 0, "right"), (-7, -2, "right"))):
        log.annotate(str(num(key)), xy=(MID[bin_of(a)], num(key)), xytext=(dx, dy),
                     textcoords="offset points", color=PICK, fontsize=ex.TEXT_PT, ha=ha, va="center")
    xb = -21.0
    log.plot([xb + 1.2, xb, xb, xb + 1.2], [100, 100, 1000, 1000], color=MARK, lw=1.3,
             solid_joinstyle="miter")
    log.text(xb - 1.0, 10 ** 2.5, "× 10", color=MARK, fontsize=ex.TEXT_PT, ha="right", va="center")
    style.save(fig, "viz_p07_log")


# ---- slide 33: a figure of LHCb, unchanged -------------------------------------------

LHCB_W, LHCB_H = 360.0, 316.8      # the published figure's page, in points


def _write(name, svg):
    (style.OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print(f"  + {name}.svg")


def _lhcb():
    """LHCb, "Measurement of prompt charged-particle production in pp
    collisions at sqrt(s) = 13 TeV", JHEP 01 (2022) 166, LHCb-PAPER-2021-010,
    CC BY 4.0: the paper's figure file final_0.pdf (eta from 2.0 to 2.5),
    unchanged, on a white page as in the paper, with three labels outside it
    and a line from each to its part.

    The vector source is assets/p07_lhcb_final_0.svg, the PDF of the LHCb
    public page (assets/p07_lhcb_final_0.pdf, from
    https://lhcbproject.web.cern.ch/Publications/LHCbProjectPublic/Directory_LHCb-PAPER-2021-010/final_0.pdf,
    the same bytes on 22 December 2026) converted with
    `mutool draw -F svg` (MuPDF 1.25.4): its paths and glyph outlines, no
    bitmap. It is placed as a nested <svg> inside the drawing of the labels,
    which is why this figure is written here and not by style.save(); the
    labels are a diagram (Space Grotesk, slide pixels)."""
    inner = (ASSETS / "p07_lhcb_final_0.svg").read_text(encoding="utf-8")
    head = re.match(r"<svg[^>]*>", inner)
    assert head and 'viewBox="0 0 360 316.8"' in head.group(0) and "<image" not in inner
    body = inner[head.end():inner.rindex("</svg>")]
    W, H = 846, 386
    s = H / LHCB_H                                 # slide pixels per point of the figure
    x0 = (W - LHCB_W * s) / 2

    def at(x, y):                                  # a point of the figure, in slide pixels
        return (x0 + x * s, y * s)

    fig, ax = style.diagram(W, H)
    page = plt.Rectangle((x0, 0), LHCB_W * s, H, fc="#ffffff", ec="none")
    page.set_gid("p07_lhcb_page")
    ax.add_patch(page)

    def lead(points):
        """A line from a label to its part; it stops just short of the part."""
        xs, ys = zip(*points)
        for colour, lw in ((style.BG, 4.6), (PICK, 1.8)):      # a rim, so it reads on white too
            ax.plot(xs, ys, color=colour, lw=lw * style.PX_PT, solid_capstyle="round",
                    solid_joinstyle="round", zorder=5 if colour == style.BG else 6)

    # the error bar of the first point of the lower panel (its lower end)
    y_bar = at(0, 261.0)[1]
    style.dtext(ax, x0 - 22, y_bar, "error bar", ha="right", va="center")
    lead([(x0 - 14, y_bar), at(205.0, 261.0), at(211.75, 252.2)])
    # one prediction: the dotted line of Sibyll 2.3d, where it leaves the points
    y_pred = at(0, 121.0)[1]
    right = x0 + LHCB_W * s
    style.dtext(ax, right + 22, y_pred, "prediction", ha="left", va="center")
    lead([(right + 14, y_pred), at(327.4, 132.6)])
    # the lower panel, at its frame
    y_low = at(0, 223.0)[1]
    style.dtext(ax, right + 22, y_low - 10, "lower panel:", ha="left", va="center")
    style.dtext(ax, right + 22, y_low + 11, "prediction ÷ data", ha="left", va="center")
    lead([(right + 14, y_low), at(343.6, 223.0)])

    buf = io.StringIO()
    fig.savefig(buf, format="svg", metadata={"Date": None})
    plt.close(fig)
    svg = buf.getvalue()
    k = svg.index('<g id="p07_lhcb_page">')
    k = svg.index("</g>", k) + len("</g>")
    pt = 72 * style.PX                             # the outer drawing is in points
    nested = (f'\n<svg x="{x0 * pt:.3f}" y="0" width="{LHCB_W * s * pt:.3f}" height="{H * pt:.3f}" '
              f'viewBox="0 0 {LHCB_W:g} {LHCB_H:g}">{body}</svg>')
    svg = svg[:k] + nested + svg[k:]
    assert "<image" not in svg
    _write("viz_p07_lhcb", svg)


# ---- slide 34: the machine's figure --------------------------------------------------

def _machine():
    """The figure of the first run of the machine check (21 December 2026),
    drawn by its own code: the plotting lines of its plot_tmax.py are below
    as it wrote them, title, colours, mean and median lines and bins of 2 °C
    included, on Matplotlib's own defaults, as it ran. Three things differ:
    the values come from the course's tables (the 42 439 unflagged values
    and the flagged ones the run kept: it dropped only the two flagged X),
    and the file is an SVG, its empty margin cut off. The slide shows the machine's choices, so this
    figure does not pass through style.save(), which refuses a title."""
    kept = [v / 10 for _, v, flag in FLAGGED["rows"] if flag != "X"]
    dropped = [[d, v / 10] for d, v, flag in FLAGGED["rows"] if flag == "X"]
    assert dropped == num("tmax_X_values") and len(kept) == num("tmax_flagged") - 2 == 278
    t = np.sort(np.concatenate([np.repeat(TENTHS_AT / 10, TENTHS), kept]))
    assert len(t) == 42717 == num("tmax_rows") - 2
    first, last = SERIES["start"], num("record_last_date")
    assert first == num("tmax_first_date")
    year_min, year_max = int(first[:4]), int(last[:4])
    rc = dict(mpl.rcParamsDefault)
    rc.update({"svg.fonttype": "path", "svg.hashsalt": "cern-course-p07-machine",
               "backend": mpl.get_backend()})
    with mpl.rc_context(rc):
        # ---- the machine's lines (t, and the two years, are its `t` and `d.DATE`) ----
        fig, ax = plt.subplots(figsize=(9, 5.2))
        bins = np.arange(np.floor(t.min()), np.ceil(t.max()) + 2, 2)
        ax.hist(t, bins=bins, color="#4C78A8", edgecolor="white", linewidth=0.6)
        ax.axvline(t.mean(), color="#E45756", lw=2, label=f"mean {t.mean():.1f} °C")
        ax.axvline(np.median(t), color="#222222", lw=2, ls="--",
                   label=f"median {np.median(t):.1f} °C")
        ax.set_xlabel("Daily maximum temperature (°C)")
        ax.set_ylabel("Number of days")
        ax.set_title(f"Vilnius: daily maximum temperature, {year_min}–{year_max} "
                     f"(n = {len(t):,} days)")
        ax.legend(frameon=False)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        fig.tight_layout()
        # ---- end of the machine's lines ----
        assert bins[1] - bins[0] == 2 and bins[0] == -27
        buf = io.StringIO()
        fig.savefig(buf, format="svg", metadata={"Date": None}, facecolor="white", bbox_inches="tight",
                    pad_inches=0.05)
        plt.close(fig)
    svg = buf.getvalue()
    assert "<image" not in svg
    _write("viz_p07_machine", svg)


FIGURES = {
    "viz_p07_hist_1c": _hist_1c,
    "viz_p07_hist_1c_mean": _hist_1c_mean,
    "viz_p07_hist_seasons": _hist_seasons,
    "viz_p07_cycle": _cycle,
    "viz_p07_cycle_open": lambda: _cycle(model_shown=False),
    "viz_p07_hist_1c_side": lambda: _hist_1c(side=True),
    "viz_p07_series": _series,
    "viz_p07_bin": _bin,
    "viz_p07_one_bar": _one_bar,
    "viz_p07_comb": _comb,
    "viz_p07_bin2": _bin2,
    "viz_p07_density": _density,
    "viz_p07_sample": _sample,
    "viz_p07_expected": _expected,
    "viz_p07_expected_open": lambda: _expected(read=False),
    "viz_p07_spread_counts": _spread_counts,
    "viz_p07_spread_open": _spread_open,
    "viz_p07_spread": _spread,
    "viz_p07_repeats": _repeats,
    "viz_p07_widths": _widths,
    "viz_p07_pull": _pull,
    **{f"viz_p07_anatomy_stage{k}": (lambda k=k: _anatomy(k)) for k in range(1, 8)},
    "viz_p07_labels_before": lambda: _labels(False),
    "viz_p07_labels_after": lambda: _labels(True),
    "viz_p07_legend_before": lambda: _legend(False),
    "viz_p07_legend_after": lambda: _legend(True),
    "viz_p07_size_small": lambda: _size(False),
    "viz_p07_size_room": lambda: _size(True),
    "viz_p07_log": _log,
    "viz_p07_lhcb": _lhcb,
    "viz_p07_machine": _machine,
}
