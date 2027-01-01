"""Static figures of P7, "Data Visualisation" (course 2027), part B: the
chart types, the misleading and honest pairs, For the Curious, and the 2027
drawings of the figures the deck took over from 2026.

Family p07b: public/figures/viz_p07_*.svg (part A, p07_figures.py, draws the
week's histograms, the parts of a figure, the logarithmic axis, LHCb and the
machine's figure), built with

    pnpm figures --only p07b

Every number comes from lectures/content/data2027/: the week's numbers
(p7.json), the days at each tenth of a degree (p07_hist.json), the 26 values
of July 2025 (p07_july2025.json), the Gapminder table (p07_gapminder.json),
the 1236 days of the turning scatter (p07_scatter4.json) and the series that
p7.json does not hold (p07b_series.json, written by
figures/src/data2027/p7b_figure_series.py: the yearly means, the 1500 drawn
days, the winter days with a snow depth, the summer of 2022, the even tenths
per year, the hexagons, CO2 at Mauna Loa, Anscombe's tables). Nightingale's
and Minard's tables are those of figures/data/gallery (README.md there). What
a figure shows is computed again here and compared with p7.json; a
difference stops the build (_same).

One role, one colour, through the week: the daily maxima and whatever a
figure is about in C1; a second quantity (precipitation, the line of a fit)
in C2; reference lines and what is set aside in the dim grey. A misleading
figure is drawn as cleanly as its honest partner and differs from it in the
one thing its slide discusses; it carries no warning colour (the slide names
it).

Sizes: the boxes of the deck measured on the 980 px slide
(scripts/measure-figures.mjs, 22 Dec 2026), at 90 px an inch: a figure under
its title and a caption of one line 9.41 x 3.83 in (W1), of two lines 3.57
(W2), without a caption 4.26 (W0); a column of a grid-2 is 402 px (PAIR), of
a grid-3 257 px (THIRD).

The slide of each figure is named in the comment above its function.
"""
import json
import math
from datetime import date, timedelta

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap, ListedColormap, LogNorm, to_rgba
from matplotlib.patches import Circle, ConnectionPatch, Polygon, Rectangle, Wedge

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"


def _load(name):
    return json.loads((DATA / f"{name}.json").read_text())


NUM = _load("p7")["numbers"]
HIST = _load("p07_hist")
JULY25 = _load("p07_july2025")
GAP = _load("p07_gapminder")
S4 = _load("p07_scatter4")
SER = _load("p07b_series")

FG, FG2, DIM, GRID = style.FG, style.FG2, style.DIM, style.GRID
MAIN = style.C1        # the daily maxima; what a figure is about
SECOND = style.C2      # a second quantity: precipitation, a fitted line
THIRD_C = style.C3
REF = style.DIM
TXT = 11.5             # text inside a plot

W1 = (9.41, 3.83)      # under a title, over a caption of one line
W2 = (9.41, 3.57)      # ... of two lines
W0 = (9.41, 4.26)      # ... no caption
PAIR = (4.47, 3.1)     # a column of a grid-2 (402 px), under its label, over the caption
THIRD = (2.86, 3.0)    # a column of a grid-3 (257 px), under its label

T_MAX = "daily maximum (°C)"
Y_MEAN = "yearly mean of the daily maxima (°C)"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def num(key, field="value"):
    return NUM[key][field]


def shown(key):
    return NUM[key]["shown"]


def _same(computed, key, field="value", pick=None):
    """Stop if a number drawn here is not the number of p7.json."""
    stored = num(key, field) if pick is None else pick(num(key, field))
    if computed != stored:
        raise AssertionError(f"p07b_figures: {key} is {stored} in p7.json, computed {computed}")
    return computed


def _near(computed, key, field="value", pick=None, tol=1e-9):
    stored = num(key, field) if pick is None else pick(num(key, field))
    if not np.allclose(computed, stored, rtol=0, atol=tol):
        raise AssertionError(f"p07b_figures: {key} is {stored} in p7.json, computed {computed}")
    return computed


def rnd(x, nd):
    """Round half away from zero, as the data script does."""
    q = abs(x) * 10 ** nd + 0.5
    v = math.floor(q + 1e-9) / 10 ** nd
    return -v if x < 0 else v


def n(x, decimals=0):
    return style.thousands(x, decimals)


def pearson(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x - x.mean(), y - y.mean()
    return float((x @ y) / math.sqrt((x @ x) * (y @ y)))


# The record: the 42 439 unflagged daily maxima as days at each tenth of a degree.
TENTHS = np.arange(HIST["k0"], HIST["k0"] + len(HIST["counts"]))
T_COUNTS = np.asarray(HIST["counts"])
N_DAYS = _same(int(T_COUNTS.sum()), "tmax_unflagged")
assert HIST["days"] == N_DAYS
EDGES1 = np.arange(-27, 37)
BINS1 = np.array([T_COUNTS[(TENTHS // 10) == e].sum() for e in EDGES1[:-1]])
_same(BINS1.tolist(), "bins1_counts")

YEARLY = SER["yearly"]["rows"]                       # year, unflagged days, mean
COMPLETE = [(y, m) for y, k, m in YEARLY if k >= 360]
_same([len(COMPLETE), COMPLETE[0][0], COMPLETE[-1][0]], "complete_years")
DRAW1 = SER["draw1"]["rows"]                         # date, tmax, day before, tmin, prcp (tenths)
assert len(DRAW1) == 1500


def _bars(ax, x, values, *, color=MAIN, width=0.66, hollow=None, labels=True, pad=None,
          decimals=0, size=11):
    """Bars from zero; hollow: a mask of the bars drawn as outlines."""
    values = np.asarray(values, float)
    hollow = np.zeros(len(values), bool) if hollow is None else np.asarray(hollow, bool)
    x = np.asarray(x)
    if (~hollow).any():
        ax.bar(x[~hollow], values[~hollow], width=width, color=color, lw=0, zorder=2)
    if hollow.any():
        ax.bar(x[hollow], values[hollow], width=width - 0.08, fc="none", ec=color, lw=1.2, zorder=2)
    if labels:
        pad = 0.015 * values.max() if pad is None else pad
        for xi, v in zip(x, values):
            ax.text(xi, v + pad, n(v, decimals), ha="center", va="bottom", color=FG, fontsize=size)


def _years_axis(ax, years, every=1):
    ax.set_xticks(years, [str(y) if k % every == 0 else "" for k, y in enumerate(years)])
    ax.set_xlabel("year")
    ax.xaxis.set_minor_locator(mticker.NullLocator())


# ---- "Circle Area and Radius: 1, 1.41, 2" -----------------------------------------------

AREA = (9.41, 2.8)    # over the steps of its formula, one line at a time


def _area():
    radii = [1, 1.41, 2]
    areas = [3.14 * r * r for r in radii]
    _same([rnd(areas[0], 2), rnd(areas[2], 2), rnd(areas[1], 2), rnd(1.41 * 1.41, 2)], "slide37_areas", "shown")
    times = ["", "2.0 times", "4 times"]
    assert rnd(areas[1] / areas[0], 1) == shown("slide37_ratio") == 2.0 and areas[2] / areas[0] == 4
    fig = plt.figure(figsize=AREA, layout="none")
    ax = fig.add_axes([0, 0, 1, 1])
    unit = 0.5                                    # inches a square
    w, h = AREA[0] / unit, AREA[1] / unit
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.set_aspect("equal")
    ax.axis("off")
    cols, rows = 18, 4                            # the squared paper: whole squares
    x0, y0 = (w - cols) / 2, h - rows - 0.12
    for i in range(cols + 1):
        ax.plot([x0 + i, x0 + i], [y0, y0 + rows], color=GRID, lw=0.7, zorder=1)
    for j in range(rows + 1):
        ax.plot([x0, x0 + cols], [y0 + j, y0 + j], color=GRID, lw=0.7, zorder=1)
    cy = y0 + 2
    centres = [x0 + 3, x0 + 8, x0 + 14]
    for cx, r, a, t in zip(centres, radii, areas, times):
        ax.add_patch(Circle((cx, cy), r, fc=to_rgba(MAIN, 0.22), ec=MAIN, lw=1.6, zorder=2))
        ax.plot([cx, cx + r], [cy, cy], color=FG, lw=1.3, zorder=3)
        ax.plot(cx, cy, "o", ms=3.5, color=FG, zorder=4)
        ax.text(cx + r / 2, cy + 0.1, f"{r:g}", color=FG, fontsize=13, ha="center", va="bottom", zorder=4)
        ax.text(cx, y0 - 0.25, f"radius {r:g}", color=FG, fontsize=13, ha="center", va="top")
        ax.text(cx, y0 - 0.85, f"{a:.2f} squares" + (f", {t}" if t else ""), color=MAIN, fontsize=13, ha="center",
                va="top")
    ax.plot([x0, x0 + 1, x0 + 1, x0, x0], [y0, y0, y0 + 1, y0 + 1, y0], color=FG, lw=1.2, zorder=3)
    ax.text(x0 + 0.5, y0 - 0.25, "1 square", color=FG, fontsize=11.5, ha="center", va="top")
    style.save(fig, "viz_p07_area", tight=False)


# ---- "July Means 2005-2009 as Bars from 0 °C and as Dots" --------------------------------

JULY_YEARS = list(range(2005, 2010))


def _july():
    means = [rnd(v, 1) for v in num("july_means_2005_2009")]
    _same(means, "july_means_2005_2009", "shown")
    assert num("july_days_2005_2009") == [31] * 5
    assert (means[1], means[2]) == (27.1, 21.6) and rnd(means[1] / means[2], 2) == shown("july_ratio_celsius")
    return means


def _july_bars():
    means = _july()
    fig, ax = plt.subplots(figsize=PAIR)
    _bars(ax, JULY_YEARS, means, decimals=1, pad=0.4)
    ax.set(ylim=(0, 31.5), ylabel="July mean of the daily maxima (°C)")
    _years_axis(ax, JULY_YEARS)
    style.save(fig, "viz_p07_july_bars")


def _july_dots():
    means = _july()
    fig, ax = plt.subplots(figsize=PAIR)
    ax.plot(JULY_YEARS, means, "o", ms=8, color=MAIN, zorder=3)
    for y, v in zip(JULY_YEARS, means):
        ax.text(y, v + 0.42, n(v, 1), ha="center", va="bottom", color=FG, fontsize=11)
    ax.set(ylim=(20, 28.6), xlim=(2004.4, 2009.6), ylabel="July mean of the daily maxima (°C)")
    ax.yaxis.set_major_locator(mticker.MultipleLocator(2))
    _years_axis(ax, JULY_YEARS)
    style.save(fig, "viz_p07_july_dots")


# ---- "Life Expectancy in the 25 Countries of the Americas as Sorted Dots" ----------------

def _americas():
    k = GAP["continents"].index("Americas")
    col = GAP["years"].index(2007)
    rows = sorted((name, life[col]) for name, c, life in zip(GAP["name"], GAP["continent"], GAP["life"])
                  if c == k)
    assert [[a, b] for a, b in rows] == num("americas_2007_all") and len(rows) == num("americas_2007_count")
    lo, hi = min(rows, key=lambda r: r[1]), max(rows, key=lambda r: r[1])
    assert [[lo[0], rnd(lo[1], 1)], [hi[0], rnd(hi[1], 1)]] == num("americas_2007_range", "shown")
    assert sum(1 for _, v in rows if v >= 78) == len(num("americas_2007_78_or_more")) == 6
    return rows


LIFE = (9.41, 3.3)   # the whole width, one figure a click, under a title and a label
ROW_PT = 11          # 25 names in two blocks of 13 and 12: 11 pt is 13.75 px on the slide
LIFE_X = "life expectancy in 2007 (years)"


def _two_blocks(rows, xlim, ticks):
    """The 25 rows as two blocks side by side on one scale, read down the
    left block, then down the right one."""
    fig, axes = plt.subplots(1, 2, figsize=LIFE, sharex=True)
    for ax, part in zip(axes, (rows[:13], rows[13:])):
        ys = np.arange(len(part))
        ax.set_yticks(ys, [a for a, _ in part], fontsize=ROW_PT)
        ax.set(ylim=(12.6, -0.6), xlim=xlim)
        ax.set_xticks(ticks)
        ax.tick_params(axis="y", which="both", length=0, pad=3)
        ax.set_xlabel(LIFE_X)
    return fig, axes


def _lifeexp_alpha():
    rows = _americas()
    fig, axes = _two_blocks(rows, (0, 86), [0, 40, 80])
    for ax, part in zip(axes, (rows[:13], rows[13:])):
        ax.barh(np.arange(len(part)), [v for _, v in part], height=0.66, color=MAIN, lw=0, zorder=2)
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(10))
    style.save(fig, "viz_p07_lifeexp_alpha")


def _lifeexp_dots():
    rows = sorted(_americas(), key=lambda r: -r[1])
    fig, axes = _two_blocks(rows, (59, 82), [60, 70, 80])
    for ax, part in zip(axes, (rows[:13], rows[13:])):
        ys = np.arange(len(part))
        for y in ys:
            ax.plot([59, 82], [y, y], color=GRID, lw=0.6, zorder=1)
        ax.plot([v for _, v in part], ys, "o", ms=6, color=MAIN, zorder=3)
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(1))
    style.save(fig, "viz_p07_lifeexp_dots")


# ---- "Median Income by Age Group, in the Order of Age" (2026: viz_amounts_income_*) -------

def _income(order, name):
    table = num("income_by_age_2016")
    thousand = [rnd(v / 1000, 0) for _, v in table]
    _same(thousand, "income_by_age_2016_thousands")
    groups = [g.replace(" to ", "–").replace(" and over", "+") for g, _ in table]
    assert (groups[0], thousand[0], groups[3], thousand[3], groups[6], thousand[6]) == \
        ("15–24", 42, "45–54", 77, "75+", 31)
    fig, ax = plt.subplots(figsize=PAIR)
    x = np.arange(len(order))
    _bars(ax, x, [thousand[i] for i in order], pad=1.2)
    ax.set_xticks(x, [groups[i] for i in order], fontsize=10.5)
    ax.set(ylim=(0, 90), xlabel="age of the householder (years)",
           ylabel="median income (thousand $)")
    style.save(fig, name)


def _income_by_value():
    table = num("income_by_age_2016")
    _income(sorted(range(len(table)), key=lambda i: -table[i][1]), "viz_p07_income_by_value")


def _income_by_age():
    _income(range(len(num("income_by_age_2016"))), "viz_p07_income_by_age")


# ---- "A Box Plot: Median, Quartiles, Whiskers" and "The Box Hides the Two Peaks" ---------

T_LIM = (-30, 38)


def _box_numbers(b):
    _same(b["q1"], "q1"), _same(b["median"], "median"), _same(b["q3"], "q3")
    _near(b["length"], "box_length"), _near(list(b["limits"]), "box_limits")
    _same(list(b["whiskers"]), "box_whiskers")
    _same(b["beyond"], "box_beyond_lower")
    assert num("box_beyond_upper") == []


JULY_BOX = (9.41, 3.3)   # over the step of the formula and a caption of one line


def _july_box(step):
    """The 26 maxima of July 2025, sorted: the list with its places, and
    under it the same values on the temperature axis with the parts of the
    box found so far. step 0: the median; 1: the lower quartile; 2: the
    upper one and the box; 3: the whiskers and the value beyond them."""
    v = sorted(t for t in num("july2025_values"))
    _same(v, "july2025_sorted")
    half, quarter, three = (len(v) * f for f in (0.5, 0.25, 0.75))
    _same([half, quarter, three], "july2025_places")
    med = (v[12] + v[13]) / 2                      # a whole number of places: halfway to the next value
    q1, q3 = v[math.ceil(quarter) - 1], v[math.ceil(three) - 1]
    _near(med, "july2025_median"), _same([q1, q3], "july2025_quartiles")
    _same([math.ceil(quarter), math.ceil(three)], "july2025_quartile_places")
    box = num("july2025_box")
    lo, hi = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    assert np.allclose([lo, hi], box["limits"])
    inside = [t for t in v if lo <= t <= hi]
    assert [inside[0], inside[-1]] == box["whiskers"] and [t for t in v if t < lo] == [box["beyond"][0][0]]

    fig = plt.figure(figsize=JULY_BOX, layout="none")
    fig._course_diagram = True
    top = fig.add_axes([0.0, 0.76, 1.0, 0.24])
    top.set(xlim=(0, 1), ylim=(0, 1))
    top.axis("off")
    used = [{13, 14}, {7}, {20}, {1, 2, 26}][step]
    x0, dx = 0.085, 0.0352
    top.text(0.006, 0.80, "place", color=FG2, fontsize=11, ha="left", va="center")
    top.text(0.006, 0.36, "°C", color=FG2, fontsize=11, ha="left", va="center")
    for k, t in enumerate(v, 1):
        on = k in used
        x = x0 + (k - 1) * dx
        top.text(x, 0.80, str(k), color=SECOND if on else DIM, fontsize=10, ha="center", va="center")
        top.text(x, 0.36, f"{t:.1f}", color=SECOND if on else FG, fontsize=11.5, ha="center", va="center")
        if on:
            top.plot([x - 0.4 * dx, x + 0.4 * dx], [0.08, 0.08], color=SECOND, lw=1.6)

    ax = fig.add_axes([0.03, 0.19, 0.94, 0.55])
    ax.set(xlim=(16, 33), ylim=(0, 1), xlabel="daily maximum, July 2025 (°C)")
    ax.set_yticks([])
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.tick_params(top=False, which="both")
    ax.xaxis.set_major_locator(mticker.MultipleLocator(2))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(0.5))
    seen = {}
    for t in v:                                    # equal values side by side, upwards
        seen[t] = seen.get(t, 0) + 1
        ax.plot(t, 0.80 + 0.09 * (seen[t] - 1), "o", ms=5, color=FG, mew=0, zorder=3)
    c, w = 0.42, 0.15
    foot, head = c - w - 0.04, c + w + 0.03
    ax.plot([med, med], [c - w, c + w], color=MAIN, lw=2.6, zorder=5)
    ax.text(med, foot, f"median {med:.2f}", color=MAIN, fontsize=12, ha="center", va="top")
    if step >= 1:
        ax.plot([q1, q1], [c - w, c + w], color=MAIN, lw=1.6, zorder=4)
        ax.text(q1, foot, f"quartile {q1:.1f}", color=MAIN, fontsize=12, ha="center", va="top")
    if step >= 2:
        ax.add_patch(Rectangle((q1, c - w), q3 - q1, 2 * w, fc=to_rgba(MAIN, 0.16), ec=MAIN, lw=1.6, zorder=3))
        ax.text(q3, foot, f"quartile {q3:.1f}", color=MAIN, fontsize=12, ha="left", va="top")
    if step >= 3:
        for a, e in ((q1, inside[0]), (q3, inside[-1])):
            ax.plot([a, e], [c, c], color=MAIN, lw=1.6, zorder=3)
            ax.plot([e, e], [c - w / 2, c + w / 2], color=MAIN, lw=1.6, zorder=3)
        ax.text(inside[0], foot, f"whisker to {inside[0]:.1f}", color=FG, fontsize=12, ha="center", va="top")
        ax.text(inside[-1] + 0.15, c, f"whisker to {inside[-1]:.1f}", color=FG, fontsize=12, ha="left", va="center")
        ax.plot(v[0], c, "o", ms=6, mfc="none", mec=MAIN, mew=1.4, zorder=4)
        ax.text(v[0], foot, f"31 July: {v[0]:.1f}", color=FG, fontsize=12, ha="center", va="top")
        for lim, side in ((lo, "left"), (hi, "right")):
            ax.plot([lim, lim], [0.02, 0.98], color=REF, lw=1.0, ls=(0, (4, 3)), zorder=1)
            ax.text(lim + (0.1 if side == "left" else -0.1), 0.98, f"limit {lim:.1f}", color=FG2, fontsize=11.5,
                    ha=side, va="top")
    style.save(fig, f"viz_p07_july_box_{step + 1}")


def _box():
    values = (TENTHS / 10).round(1).tolist()
    every = 28
    fig = ex.box_whiskers(values, counts=T_COUNTS.tolist(), xlabel=T_MAX, unit="°C", size=W2,
                          strip_every=every, lim=T_LIM, zoom=(-27.4, -24.2))
    _box_numbers(fig._course_box)
    assert len(range(0, N_DAYS, every)) == 1516
    fig.axes[0].xaxis.set_major_locator(mticker.MultipleLocator(10))
    ins = fig._course_box_inset
    ins.set_xticks([-27, -26, -25], [n(v) + " °C" for v in (-27, -26, -25)])
    ins.xaxis.set_minor_locator(mticker.MultipleLocator(0.1))
    style.save(fig, "viz_p07_box")


UP_RECT = [0.27, 0.17, 0.69, 0.81]      # the same upright axes in the three figures of the slide


def _upright(first=False):
    fig = plt.figure(figsize=THIRD, layout="none")
    ax = fig.add_axes(UP_RECT)
    ax.set_ylim(T_LIM)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(10))
    ax.set_xticks([])
    if first:
        ax.set_ylabel(T_MAX)
    return fig, ax


def _box_upright():
    fig, ax = _upright(first=True)
    values = (TENTHS / 10).round(1).tolist()
    ex.box_whiskers(values, counts=T_COUNTS.tolist(), xlabel=T_MAX, strip=False, names=False,
                    upright=True, lim=T_LIM, ax=ax)
    _box_numbers(fig._course_box)
    ax.set_xlim(-0.25, 1.25)
    style.save(fig, "viz_p07_box_upright", tight=False)


def _mirror():
    fig, ax = _upright()
    dens = BINS1 / N_DAYS
    _same(rnd(float(dens[EDGES1.tolist().index(1)]), 4), "density_1_2", "shown")
    assert abs(dens.sum() - 1) < 1e-12
    xs = np.repeat(dens, 2)
    ys = np.repeat(EDGES1, 2)[1:-1]
    ax.fill_betweenx(ys, -xs, xs, color=to_rgba(MAIN, 0.22), lw=0, zorder=2)
    for s in (-1, 1):
        ax.plot(np.concatenate([[0], s * xs, [0]]), np.concatenate([[ys[0]], ys, [ys[-1]]]),
                color=MAIN, lw=1.2, zorder=3)
    ax.set_xlim(-0.062, 0.062)
    ax.set_xticks([-0.04, 0, 0.04], ["0.04", "0", "0.04"])
    ax.set_xlabel("share of the days per °C", fontsize=11.5)
    style.save(fig, "viz_p07_mirror", tight=False)


def _strip():
    fig, ax = _upright()
    v = np.array([r[1] for r in DRAW1]) / 10
    _same([float(v.min()), float(v.max())], "draw1_range")
    _same(rnd(float(v.mean()), 1), "draw1_mean", "shown")
    k = np.arange(len(v))
    across = 0.5 + 0.36 * (2 * ((k * 0.6180339887) % 1.0) - 1)
    ax.plot(across, v, "o", ms=2.0, color=MAIN, alpha=0.6, mew=0, zorder=2)
    ax.set_xlim(-0.25, 1.25)
    style.save(fig, "viz_p07_strip", tight=False)


# ---- "r: How Near the Points Lie to a Straight Line" -------------------------------------

def _sides(x, y):
    """Masks: on the same side of both means, on opposite sides, on a mean
    line. (The data script counts the same with exact fractions.)"""
    p = (x - x.mean()) * (y - y.mean())
    on = np.isclose(p, 0, atol=1e-9)
    return (p > 0) & ~on, (p < 0) & ~on, on


def _r_panels(with_r=True):
    """Four pairs of columns, the mean of each drawn as a dashed line; the
    points on the same side of both means in the accent, the others in
    coral, counted over each panel. with_r: r over each count."""
    d = np.array([[np.nan if v is None else v for v in r[1:]] for r in DRAW1], float) / 10
    tmax, prev, tmin, prcp = d.T
    snow = np.asarray(SER["snow_djf"]["rows"], float)
    panels = []
    for other in (prev, tmin, prcp):
        ok = ~np.isnan(other)
        panels.append((other[ok], tmax[ok]))
    rs = [pearson(x, y) for x, y in panels]
    _near(rs, "draw1_r")
    _same([len(x) for x, _ in panels], "draw1_r_days")
    r4 = pearson(snow[:, 0], snow[:, 1])
    _near([r4, len(snow)], "r_snow_max_djf")
    panels.append((snow[:, 1] / 10, snow[:, 0] / 10))      # maximum across, snow depth (cm) up
    rs.append(r4)
    assert [rnd(r, 2) for r in rs] == shown("draw1_r") + [shown("r_snow_max_djf")[0]]

    sides = [_sides(x, y) for x, y in panels]
    assert [[int(m.sum()) for m in t] for t in sides] == num("same_opposite")
    fig = plt.figure(figsize=W1, layout="none")
    fig._course_diagram = True
    left, wide = (0.068, 0.291, 0.514, 0.787), 0.2
    axes = [fig.add_axes([a, 0.145, wide, 0.70]) for a in left]
    xlabels = ["maximum the day before (°C)", "minimum of the day (°C)", "precipitation (mm)", T_MAX]
    for k, (ax, (x, y), (same, opposite, _), r, xl) in enumerate(zip(axes, panels, sides, rs, xlabels)):
        ax.plot(x[same], y[same], "o", ms=2.2, color=MAIN, alpha=0.6, mew=0, zorder=2)
        ax.plot(x[opposite], y[opposite], "o", ms=2.2, color=SECOND, alpha=0.75, mew=0, zorder=2)
        ax.axvline(x.mean(), color=FG, lw=1.0, ls=(0, (4, 3)), zorder=3)
        ax.axhline(y.mean(), color=FG, lw=1.0, ls=(0, (4, 3)), zorder=3)
        ax.text(0, 1.03, f"same {n(int(same.sum()))}", transform=ax.transAxes, color=MAIN, fontsize=12, ha="left",
                va="bottom")
        ax.text(1, 1.03, f"opposite {n(int(opposite.sum()))}", transform=ax.transAxes, color=SECOND, fontsize=12,
                ha="right", va="bottom")
        if with_r:
            ax.text(0.5, 1.115, f"$r$ = {n(rnd(r, 2), 2)}", transform=ax.transAxes, color=FG, fontsize=15,
                    ha="center", va="bottom")
        ax.set_xlabel(xl, fontsize=11.5)
        if k < 3:
            ax.set_ylim(-24, 37)
            ax.yaxis.set_major_locator(mticker.MultipleLocator(10))
            if k:
                ax.tick_params(labelleft=False)
    axes[0].set_ylabel(T_MAX, labelpad=2)
    axes[0].set_xlim(-24, 37)
    axes[0].xaxis.set_major_locator(mticker.MultipleLocator(10))
    axes[1].xaxis.set_major_locator(mticker.MultipleLocator(10))
    axes[2].set_xlim(-1.5, 36)
    axes[3].set_ylabel("snow depth (cm)", labelpad=2)
    axes[3].set_xlim(-24, 14)
    axes[3].set_ylim(-4, 106)
    axes[3].xaxis.set_major_locator(mticker.MultipleLocator(10))
    style.save(fig, "viz_p07_r_panels" if with_r else "viz_p07_r_sides")


def _r_sides():
    _r_panels(with_r=False)


# ---- "Anscombe's Four Tables with the Same r" (2026: viz_distributions_i_anscombes_quartet)

def _anscombe():
    tables = [np.asarray(t, float) for t in SER["anscombe"]]
    stats = [[len(t), float(t[:, 0].mean()), float(t[:, 1].mean()), pearson(t[:, 0], t[:, 1])] for t in tables]
    _near(stats, "anscombe")
    assert [[s[0], rnd(s[1], 1), rnd(s[2], 1), rnd(s[3], 2)] for s in stats] == shown("anscombe")
    counts = []
    fig, axes = plt.subplots(1, 4, figsize=(9.41, 3.99), sharex=True, sharey=True)
    for ax, t, s, name in zip(axes, tables, stats, ("1", "2", "3", "4")):
        same, opposite, on = _sides(t[:, 0], t[:, 1])
        counts.append([int(m.sum()) for m in (same, opposite, on)])
        for m, colour in ((same, MAIN), (opposite, SECOND), (on, FG)):
            ax.plot(t[m, 0], t[m, 1], "o", ms=5.5, color=colour, zorder=3)
        ax.axvline(s[1], color=FG2, lw=0.9, ls=(0, (4, 3)), zorder=1)
        ax.axhline(s[2], color=FG2, lw=0.9, ls=(0, (4, 3)), zorder=1)
        ax.text(0.04, 0.965, f"same {counts[-1][0]}", transform=ax.transAxes, fontsize=TXT, color=MAIN, ha="left",
                va="top")
        ax.text(0.04, 0.885, f"opposite {counts[-1][1]}", transform=ax.transAxes, fontsize=TXT, color=SECOND,
                ha="left", va="top")
        style.panel_label(ax, f"table {name}")
        ax.text(0.95, 0.06, f"$r$ = {s[3]:.2f}", transform=ax.transAxes, fontsize=TXT, color=FG,
                ha="right", va="bottom")
        ax.set(xlim=(2, 20), ylim=(2, 14))
        ax.xaxis.set_major_locator(mticker.MultipleLocator(5))
        ax.yaxis.set_major_locator(mticker.MultipleLocator(2))
        ax.set_xlabel("$x$")
    axes[0].set_ylabel("$y$")
    _same(counts, "anscombe_same_opposite")
    style.save(fig, "viz_p07_anscombe")


# ---- "The Yearly Mean of the Daily Maxima on a Time Axis" --------------------------------

def _yearly_stats():
    years = np.array([y for y, _ in COMPLETE])
    means = np.array([m for _, m in COMPLETE])
    lo, hi = int(means.argmin()), int(means.argmax())
    assert [int(years[lo]), rnd(means[lo], 1)] == shown("complete_years_coldest")
    assert [int(years[hi]), rnd(means[hi], 1)] == shown("complete_years_warmest")
    mean = float(means.mean())
    _near(mean, "complete_years_mean", tol=1e-4)
    return years, means, lo, hi, mean


def _runs(years, means):
    """The complete years as runs of neighbours: a missing year ends a run."""
    runs, start = [], 0
    for k in range(1, len(years) + 1):
        if k == len(years) or years[k] != years[k - 1] + 1:
            runs.append((years[start:k], means[start:k]))
            start = k
    return runs


def _yearly():
    years, means, lo, hi, mean = _yearly_stats()
    fig, ax = plt.subplots(figsize=W1)
    ax.plot([1917.4, 2025.5], [mean, mean], color=REF, lw=1.0, ls=(0, (5, 3)), zorder=1)
    ax.text(2025.5, mean + 0.07, f"mean {n(rnd(mean, 1), 1)} °C", color=REF, fontsize=TXT, ha="right", va="bottom")
    for ys, ms in _runs(years, means):
        ax.plot(ys, ms, "-", color=MAIN, lw=1.3, zorder=2)
    ax.plot(years, means, "o", ms=4.2, color=MAIN, zorder=3)
    for k, dy, va in ((lo, -0.22, "top"), (hi, 0.2, "bottom")):
        ax.plot(years[k], means[k], "o", ms=7.5, mfc="none", mec=FG, mew=1.2, zorder=4)
        ax.text(years[k], means[k] + dy, f"{years[k]}: {n(rnd(means[k], 1), 1)} °C", color=FG, fontsize=TXT,
                ha="center", va=va)
    first, last = int(YEARLY[0][0]), int(YEARLY[-1][0])
    assert (first, last) == (1900, 2025) and all(k < 360 for y, k, m in YEARLY if y < 1918 or y > 2009)
    for x, text in ((1908.5, "1900–1917:\nno complete year"), (2018, "2010–2025:\nno complete year")):
        ax.text(x, 8.0, text, color=FG2, fontsize=11, ha="center", va="center", linespacing=1.15)
    ax.set(xlim=(1899, 2027), ylim=(7.2, 13.3), xlabel="year", ylabel=Y_MEAN)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    style.save(fig, "viz_p07_yearly")


# ---- "Ice Days as Circles Sized by Radius" -----------------------------------------------

Y0309 = list(range(2003, 2010))
ICE_LABEL = "ice days (maximum below 0 °C)"


def _ice_circles(counts=True):
    """counts=False: the circles alone, while the room compares two by eye."""
    ice = num("ice_days_2003_2009")
    i05, i07 = Y0309.index(2005), Y0309.index(2007)
    assert (ice[i07], ice[i05]) == (46, 65)
    ratio = ice[i05] / ice[i07]
    _near([ratio, ratio ** 2, (ratio ** 2 - 1) / (ratio - 1)], "slide56_circles")   # days, area, lie factor
    fig = plt.figure(figsize=PAIR, layout="none")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, PAIR[0]), ylim=(0, PAIR[1]))
    ax.set_aspect("equal")
    ax.axis("off")
    k = 0.00475                                   # inches of radius per ice day
    gap = (PAIR[0] - 0.2 - 2 * k * sum(ice)) / (len(ice) - 1)
    x, cy = 0.1, 1.82
    for year, v in zip(Y0309, ice):
        r = k * v
        cx = x + r
        ax.add_patch(Circle((cx, cy), r, fc=to_rgba(MAIN, 0.22), ec=MAIN, lw=1.5))
        if counts:
            ax.text(cx, cy, str(v), color=FG, fontsize=11, ha="center", va="center")
        ax.text(cx, cy - 0.47, str(year), color=FG, fontsize=11, ha="center", va="top")
        x += 2 * r + gap
    ax.text(PAIR[0] / 2, 0.86, "year", color=FG, fontsize=12.5, ha="center", va="top")
    ax.text(PAIR[0] / 2, 2.5, "radius: " + ICE_LABEL, color=FG, fontsize=12.5, ha="center", va="bottom")
    style.save(fig, "viz_p07_ice_circles" if counts else "viz_p07_ice_circles_open", tight=False)


def _ice_bars():
    ice = num("ice_days_2003_2009")
    fig, ax = plt.subplots(figsize=PAIR)
    _bars(ax, Y0309, ice, pad=1.0)
    ax.set(ylim=(0, 75), ylabel=ICE_LABEL)
    _years_axis(ax, Y0309)
    style.save(fig, "viz_p07_ice_bars")


# ---- "A Running Total Hides a Fall" ------------------------------------------------------

def _summer():
    own = num("days_25_2003_2009")
    total = np.cumsum(own).tolist()
    _same(total, "slide57_running_total")
    i7, i8 = Y0309.index(2007), Y0309.index(2008)
    changes = [100 * (own[i8] - own[i7]) / own[i7], 100 * (total[i8] - total[i7]) / total[i7]]
    _near(changes + [changes[1] / changes[0]], "slide57_changes")
    return own, total


def _running_total():
    own, total = _summer()
    fig, ax = plt.subplots(figsize=PAIR)
    _bars(ax, Y0309, total, pad=3)
    ax.set(ylim=(0, 228), ylabel="days of 25 °C or more since 2003")
    _years_axis(ax, Y0309)
    style.save(fig, "viz_p07_running_total")


def _summer_days():
    own, total = _summer()
    fig, ax = plt.subplots(figsize=PAIR)
    _bars(ax, Y0309, own, pad=0.6)
    ax.set(ylim=(0, 45.6), ylabel="days of 25 °C or more in the year")
    _years_axis(ax, Y0309)
    style.save(fig, "viz_p07_summer_days")


# ---- "A Count from Years with Days Missing" ----------------------------------------------

Y0325 = list(range(2003, 2026))


def _ice_all(honest, name):
    ice = _same(num("ice_days_2003_2025"), "ice_days_2003_2025")
    measured = num("measured_days_2003_2025")
    assert measured[7:] == num("measured_days_2010_2025") and ice[:7] == num("ice_days_2003_2009")
    assert [m for y, k, m in YEARLY] and [k for y, k, m in YEARLY if 2003 <= y <= 2025] == measured
    i15 = Y0325.index(2015)
    assert [ice[i15], measured[i15]] == num("ice_2015")[:2] and num("days_2025_to_aug24") == 236
    incomplete = np.array(measured) < 360
    assert incomplete.tolist() == [y >= 2010 for y in Y0325]
    fig, ax = plt.subplots(figsize=PAIR)
    _bars(ax, Y0325, ice, hollow=incomplete if honest else None, labels=False, width=0.72)
    for y in (2009, 2015):
        ax.text(y, ice[Y0325.index(y)] + 1.2, str(ice[Y0325.index(y)]), color=FG, fontsize=11,
                ha="center", va="bottom")
    ax.set(ylim=(0, 75), xlim=(2002.2, 2025.8), ylabel=ICE_LABEL)
    ax.set_xticks([2005, 2010, 2015, 2020])
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(1))
    ax.annotate("2025, to\n24 August", xy=(2025, ice[-1] + 1.5), xytext=(2024.9, 43), color=FG, fontsize=11,
                ha="right", va="bottom", linespacing=1.1,
                arrowprops=dict(arrowstyle="-", color=FG2, lw=0.8, shrinkA=1, shrinkB=1,
                                relpos=(0.97, 0)))
    if honest:
        ax.set_xlabel("year · under a hollow bar: its measured days")
        for y, m, inc in zip(Y0325, measured, incomplete):
            if inc:
                ax.text(y, -0.036, str(m), transform=ax.get_xaxis_transform(), rotation=90, color=FG2,
                        fontsize=9.5, ha="center", va="top")
        ax.tick_params(axis="x", which="major", pad=31)
        ax.text(2006, 71, "filled: 360 days or more measured", color=FG, fontsize=11, ha="left", va="top")
    else:
        ax.set_xlabel("year")
    style.save(fig, name)


def _ice_all_bad():
    _ice_all(False, "viz_p07_ice_all_bad")


def _ice_all_good():
    _ice_all(True, "viz_p07_ice_all_good")


# ---- "A Line Drawn Through 36 Days Without a Value" --------------------------------------

def _gap(honest, name):
    first = date.fromisoformat(SER["gap2022"]["start"])
    vals = SER["gap2022"]["tmax"]
    days = [first + timedelta(i) for i in range(len(vals))]
    assert days[0] == date(2022, 6, 1) and days[-1] == date(2022, 10, 31)
    by = dict(zip(days, vals))
    a, b = date(2022, 8, 29), date(2022, 10, 5)
    _same([by[a] / 10, by[b] / 10], "gap_2022_edges")
    missing = [d for d in days if a < d < b and by[d] is None]
    _same([missing[0].isoformat(), missing[-1].isoformat(), len(missing)], "gap_2022")
    assert len(missing) == (b - a).days - 1
    per_month = [sum(1 for d in days if d.month == m and by[d] is not None) for m in range(6, 11)]
    _same(per_month, "measured_days_2022_jun_oct")
    x = np.array([(d - first).days for d in days], float)
    y = np.array([np.nan if v is None else v / 10 for v in vals])
    fig, ax = plt.subplots(figsize=PAIR)
    if honest:
        ax.plot(x, y, "-", color=MAIN, lw=1.3, zorder=2)            # NaN leaves the line open
        ax.plot(x, y, "o", ms=2.8, color=MAIN, zorder=3)
        xa, xb = (a - first).days, (b - first).days
        ax.annotate("", xy=(xa + 0.8, 8.2), xytext=(xb - 0.8, 8.2),
                    arrowprops=dict(arrowstyle="<->", color=FG2, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=9))
        ax.text((xa + xb) / 2, 7.6, f"{len(missing)} days\nwithout a value", color=FG, fontsize=11,
                ha="center", va="top", linespacing=1.1)
    else:
        ok = ~np.isnan(y)
        ax.plot(x[ok], y[ok], "-", color=MAIN, lw=1.3, zorder=2)
    starts = [(date(2022, m, 1) - first).days for m in range(6, 12)]
    ax.set_xticks(starts, [""] * len(starts))
    ax.set_xticks([(s + e) / 2 for s, e in zip(starts, starts[1:])], MONTHS[5:10], minor=True)
    ax.tick_params(axis="x", which="minor", length=0)
    ax.set(xlim=(starts[0] - 2, starts[-1] + 1), ylim=(0, 35), xlabel="2022", ylabel=T_MAX)
    ax.yaxis.set_major_locator(mticker.MultipleLocator(10))
    style.save(fig, name)


def _gap_bad():
    _gap(False, "viz_p07_gap_bad")


def _gap_good():
    _gap(True, "viz_p07_gap_good")


# ==== For the Curious =====================================================================

# ---- "What the Bins of 0.1 °C Show About 1900-1915" --------------------------------------

def _even_tenths():
    rows = SER["even_tenths"]["rows"]
    years = np.array([r[0] for r in rows])
    share = np.array([r[2] / r[1] for r in rows])
    assert sum(r[1] for r in rows) == N_DAYS
    _near(float(share[0]), "even_tenth_share_1900")
    _near(share[(years >= 1905) & (years <= 1910)].tolist(), "even_tenth_share_1905_1910_by_year")
    late = share[years >= 1918]
    _near([float(late.min()), float(late.mean()), float(late.max())], "even_tenth_share_from_1918")
    _near(100 * sum(r[2] for r in rows) / N_DAYS, "even_tenth_share_all")
    fig, ax = plt.subplots(figsize=W2)
    ax.axhline(0.5, color=REF, lw=1.0, ls=(0, (5, 3)), zorder=1)
    ax.text(2026.5, 0.425, "line at 0.5: even and odd tenths alike", color=REF, fontsize=TXT, ha="right", va="top")
    ax.plot(years, share, "o", ms=4.2, color=MAIN, zorder=3)
    ax.text(1901.6, share[0], f"1900: {share[0]:.2f}", color=FG, fontsize=TXT, ha="left", va="center")
    ax.text(1912.5, 0.965, "1905–1910: 1.00", color=FG, fontsize=TXT, ha="left", va="top")
    ax.text(1960, float(late.max()) + 0.045, f"from 1918: {late.min():.2f} to {late.max():.2f}, mean {late.mean():.2f}",
            color=FG, fontsize=TXT, ha="center", va="bottom")
    ax.set(xlim=(1897, 2028), ylim=(0.33, 1.04), xlabel="year",
           ylabel="share of the year's values\nthat end in an even tenth")
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    style.save(fig, "viz_p07_even_tenths")


# ---- "A Smooth Density: a Small Bump for Each Value" -------------------------------------

BUMP = 0.7      # degC: the width (sigma) of the bump put on each value


def _bump(x, at):
    return np.exp(-0.5 * ((x - at) / BUMP) ** 2) / (BUMP * math.sqrt(2 * math.pi))


def _density_smooth():
    july = [r["tmax"] for r in JULY25["rows"] if r["tmax"] is not None]
    _same(july, "july2025_values")
    fig, (left, right) = plt.subplots(1, 2, figsize=W1, gridspec_kw=dict(width_ratios=[1, 1.3]))
    x = np.linspace(14, 32, 600)
    bumps = np.array([_bump(x, v) for v in july]) / len(july)
    for b in bumps:
        left.plot(x, b, color=MAIN, lw=0.8, alpha=0.75, zorder=2)
    left.plot(x, bumps.sum(axis=0), color=FG, lw=1.8, zorder=3)
    left.plot(july, np.full(len(july), -0.006), "|", ms=7, color=MAIN, mew=1.0, zorder=3)
    style.panel_label(left, f"{len(july)} maxima of July 2025: a bump each, and their sum")
    left.set(xlim=(15, 31), ylim=(-0.012, 0.21), xlabel=T_MAX, ylabel="share of the days per °C")
    left.text(15.5, 0.196, f"a bump: 1/{len(july)} of the days,\nspread {BUMP:g} °C to each side", color=MAIN,
              fontsize=11, ha="left", va="top", linespacing=1.15)

    xs = np.linspace(-30, 38, 1361)
    curve = np.zeros_like(xs)
    for t, c in zip(TENTHS / 10, T_COUNTS):
        if c:
            curve += c * _bump(xs, t)
    curve /= N_DAYS
    assert abs(float(((curve[1:] + curve[:-1]) / 2 * np.diff(xs)).sum()) - 1) < 1e-3     # the area is 1
    dens = BINS1 / N_DAYS
    right.stairs(dens, EDGES1, fill=True, color=to_rgba(FG, 0.16), lw=0, zorder=1)
    right.stairs(dens, EDGES1, color=FG2, lw=0.9, zorder=2)
    right.plot(xs, curve, color=MAIN, lw=2.0, zorder=3)
    style.panel_label(right, f"all {n(N_DAYS)} days: the sum of the bumps over the density histogram")
    right.set(xlim=T_LIM, ylim=(0, 0.052), xlabel=T_MAX)
    right.xaxis.set_major_locator(mticker.MultipleLocator(10))
    style.save(fig, "viz_p07_density_smooth")


# ---- "Two Y-Axes or Two Panels" ----------------------------------------------------------

def _monthly():
    m = num("ftc5_monthly")
    tmax, prcp = np.array(m["tmax"]), np.array(m["prcp"])
    assert [rnd(tmax[6], 1), rnd(prcp[6], 1)] == shown("ftc5_july")[:2] == [23.8, 57.0]
    return tmax, prcp


MONTH_LETTERS = list("JFMAMJJASOND")
T_MONTH, P_MONTH = "mean daily maximum (°C)", "precipitation in the month (mm)"


def _two_axes():
    tmax, prcp = _monthly()
    x = np.arange(12)
    fig, ax = plt.subplots(figsize=PAIR)
    ax.plot(x, tmax, "o-", color=MAIN, ms=4.5, zorder=3)
    ax.set_ylabel(T_MONTH, color=MAIN)
    ax.tick_params(axis="y", which="both", colors=MAIN, right=False)
    ax.set(ylim=(-4, 27), xlabel="month, 1991–2009")
    ax.set_xticks(x, MONTH_LETTERS)
    twin = ax.twinx()
    twin.plot(x, prcp, "o-", color=SECOND, ms=4.5, zorder=3)
    twin.set_ylabel(P_MONTH, color=SECOND)
    twin.tick_params(axis="y", which="both", colors=SECOND, left=False)
    twin.set_ylim(30, 61)
    style.save(fig, "viz_p07_two_axes")


def _two_panels():
    tmax, prcp = _monthly()
    x = np.arange(12)
    fig, (top, bottom) = plt.subplots(2, 1, figsize=PAIR, sharex=True)
    top.plot(x, tmax, "o-", color=MAIN, ms=4.5)
    top.set(ylim=(-4, 27), ylabel="maximum (°C)")
    top.text(6, tmax[6] - 4.5, f"July: {n(rnd(tmax[6], 1), 1)} °C", color=FG, fontsize=11, ha="center", va="top")
    bottom.plot(x, prcp, "o-", color=SECOND, ms=4.5)
    bottom.set(ylim=(0, 78), ylabel="precipitation (mm)", xlabel="month, 1991–2009")
    bottom.text(6, prcp[6] + 4, f"July: {n(rnd(prcp[6], 1), 1)} mm", color=FG, fontsize=11, ha="center", va="bottom")
    bottom.set_xticks(x, MONTH_LETTERS)
    fig.align_ylabels([top, bottom])
    style.save(fig, "viz_p07_two_panels")


# ---- "Years Drawn as Equal Steps" (2026: viz_reading_co2_steps_bad, viz_reading_co2_years)

CO2_TABLE = [1960, 1970, 1980, 1990, 2000, 2005, 2010, 2015, 2020, 2025]
CO2_LABEL = "CO$_2$ at Mauna Loa (ppm)"


def _co2():
    co2 = {y: v for y, v in SER["co2"]["rows"]}
    for y, v in num("ftc6_co2").items():
        assert co2[int(y)] == v
    a, b = co2[2000] - co2[1990], co2[2005] - co2[2000]
    _near([a, a / 10, b, b / 5], "ftc6_co2_steps", pick=lambda v: v[:4])
    assert [rnd(a, 1), rnd(b, 1)] == [15.3, 10.3]
    return co2, a, b


def _co2_steps():
    co2, a, b = _co2()
    fig, ax = plt.subplots(figsize=PAIR)
    x = np.arange(len(CO2_TABLE))
    y = [co2[t] for t in CO2_TABLE]
    ax.plot(x, y, "o-", color=MAIN, ms=4.5, zorder=3)
    i = CO2_TABLE.index(1990)
    ax.text(i + 0.62, (y[i] + y[i + 1]) / 2 - 3, f"+{a:.1f}", color=FG, fontsize=11, ha="left", va="top")
    ax.text(i + 1.62, (y[i + 1] + y[i + 2]) / 2 - 3, f"+{b:.1f}", color=FG, fontsize=11, ha="left", va="top")
    ax.set_xticks(x, [str(t) for t in CO2_TABLE], fontsize=10, rotation=0)
    ax.set(ylim=(305, 440), xlim=(-0.5, len(x) - 0.5), xlabel="year", ylabel=CO2_LABEL)
    style.save(fig, "viz_p07_co2_steps")


def _co2_years():
    co2, a, b = _co2()
    fig, ax = plt.subplots(figsize=PAIR)
    years = sorted(co2)
    ax.plot(years, [co2[t] for t in years], color=REF, lw=1.0, zorder=2)
    ax.plot(CO2_TABLE, [co2[t] for t in CO2_TABLE], "o", color=MAIN, ms=4.5, zorder=3)
    ax.text(1996, co2[1995] - 4, f"+{a:.1f}", color=FG, fontsize=11, ha="left", va="top")
    ax.text(2003.8, co2[2002] - 3, f"+{b:.1f}", color=FG, fontsize=11, ha="left", va="top")
    ax.text(1958, 428, "line: every year · points: the ten years", color=FG2, fontsize=10.5, ha="left", va="center")
    ax.set(ylim=(305, 440), xlim=(1955, 2030), xlabel="year", ylabel=CO2_LABEL)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    style.save(fig, "viz_p07_co2_years")


# ---- "Small Multiples with a Shared Axis" (2026: viz_multi_panel_small_multiples_gapminder)

def _small_multiples():
    years = GAP["years"]
    assert len(GAP["name"]) == num("gapminder_2007_rows") == 142
    assert [len(GAP["name"]), years[0], years[-1]] == num("gapminder_countries")
    k = GAP["name"].index("Rwanda")
    assert rnd(GAP["life"][k][years.index(1992)], 1) == shown("rwanda_1992")
    fig, axes = plt.subplots(1, 5, figsize=W0, sharex=True, sharey=True)
    for c, (ax, cont) in enumerate(zip(axes, GAP["continents"])):
        lines = [life for cc, life in zip(GAP["continent"], GAP["life"]) if cc == c]
        for life in lines:
            ax.plot(years, life, color=MAIN, lw=0.8, alpha=0.6, zorder=2)
        style.panel_label(ax, cont)
        ax.set_title(f"{len(lines)}", loc="right", fontsize=11, color=FG2, pad=6)
        ax._right_title._course_panel_label = True
        ax.set(xlim=(1950, 2009), ylim=(20, 85))
        ax.set_xticks([1960, 1980, 2000])
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    assert sum(len([1 for cc in GAP["continent"] if cc == c]) for c in range(5)) == 142
    axes[0].set_ylabel("life expectancy at birth (years)")
    axes[2].set_xlabel("year · a line for each country, their number at the right of each panel")
    style.save(fig, "viz_p07_small_multiples")


# ---- "Many Points as Hexagonal Bins" -----------------------------------------------------

def _viridis_bright():
    """Viridis without its darkest fifth, which the dark slide would swallow."""
    base = plt.get_cmap("viridis")
    return ListedColormap([base(0.2 + 0.8 * i / 255) for i in range(256)], name="viridis_bright")


def _hexbin():
    h = SER["hexbin"]
    w = h["flats"] / 10                                   # degC between opposite flat sides
    cells = np.asarray(h["rows"])
    assert int(cells[:, 2].sum()) == num("r_max_prevday")[1] == 41246
    cx, cy = cells[:, 0] * w / 2, cells[:, 1] * w * math.sqrt(3) / 2
    rad = w / math.sqrt(3)
    ang = np.radians(30 + 60 * np.arange(6))
    verts = [np.column_stack([x + rad * np.cos(ang), y + rad * np.sin(ang)]) for x, y in zip(cx, cy)]
    d = [(r[2] / 10, r[1] / 10) for r in DRAW1 if r[2] is not None]
    assert len(d) == num("draw1_r_days")[0]
    r1 = pearson(*zip(*d))
    _near(r1, "draw1_r", pick=lambda v: v[0])
    r_all = num("r_max_prevday")[0]
    assert rnd(r1, 2) == rnd(r_all, 2) == 0.96

    fig = plt.figure(figsize=W1, layout="none")
    side = 2.95
    y0 = 0.62 / W1[1]
    ax1 = fig.add_axes([1.35 / W1[0], y0, side / W1[0], side / W1[1]])
    ax2 = fig.add_axes([5.15 / W1[0], y0, side / W1[0], side / W1[1]])
    cax = fig.add_axes([(5.15 + side + 0.14) / W1[0], y0, 0.13 / W1[0], side / W1[1]])
    ax1.plot(*zip(*d), "o", ms=2.1, color=MAIN, alpha=0.5, mew=0)
    pc = PolyCollection(verts, array=cells[:, 2], cmap=_viridis_bright(), norm=LogNorm(1, 2000),
                        edgecolors="face", linewidths=0.2)
    ax2.add_collection(pc)
    for ax, label in ((ax1, f"{n(len(d))} drawn days, a point each"),
                      (ax2, f"all {n(int(cells[:, 2].sum()))} days in hexagons {w:g} °C across")):
        ax.set(xlim=(-29, 37), ylim=(-29, 37), xlabel="maximum the day before (°C)")
        ax.set_aspect("equal")
        ax.xaxis.set_major_locator(mticker.MultipleLocator(10))
        ax.yaxis.set_major_locator(mticker.MultipleLocator(10))
        style.panel_label(ax, label)
    ax1.set_ylabel(T_MAX)
    ax2.tick_params(labelleft=False)
    cb = fig.colorbar(pc, cax=cax)
    cb.solids.set_rasterized(False)
    cb.solids.set_edgecolor("face")
    cb.set_label("days in a hexagon")
    assert cells[:, 2].max() < 2000
    style.save(fig, "viz_p07_hexbin", tight=False)


# ---- "A Pie in Perspective and the Same Shares as Bars" ----------------------------------

BANDS = ["below 0 °C", "0 to 10 °C", "10 to 20 °C", "20 °C or more"]
BAND_COLOURS = [style.C5, style.C1, style.C6, style.C2]       # cold to warm
TILT, DIST, DEPTH = math.radians(28), 3.2, 0.32               # the geometry p7.json measured the ink on


def _pie_wedges():
    counts = num("bands4")
    assert sum(counts) == N_DAYS
    shares = [c / N_DAYS for c in counts]
    assert [rnd(100 * s, 1) for s in shares] == shown("bands4_pct")
    eye = np.array([0.0, -DIST * math.cos(TILT), DIST * math.sin(TILT)])
    fwd = -eye / np.linalg.norm(eye)
    right = np.array([1.0, 0.0, 0.0])
    up = np.cross(right, fwd)

    def proj(p):
        v = np.asarray(p, float) - eye
        return DIST * np.array([v @ right, v @ up]) / (v @ fwd)

    def area(pts):
        pts = np.asarray(pts)
        x, y = pts[:, 0], pts[:, 1]
        return 0.5 * abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))

    a0 = -math.pi / 2 - math.pi * shares[0]              # the first band centred on the front
    out = []
    for s in shares:
        a1 = a0 + 2 * math.pi * s
        top = [proj((0, 0, 0))] + [proj((math.cos(a), math.sin(a), 0)) for a in np.linspace(a0, a1, 60)]
        rim = [a for a in np.linspace(a0, a1, 240)
               if np.array([math.cos(a), math.sin(a), 0.0]) @ (eye - np.array([math.cos(a), math.sin(a), 0.0])) > 0
               and math.sin(a) < 0]
        rim_poly = ([proj((math.cos(a), math.sin(a), 0)) for a in rim] +
                    [proj((math.cos(a), math.sin(a), -DEPTH)) for a in rim[::-1]]) if rim else []
        out.append(dict(top=top, rim=rim_poly, mid=(a0 + a1) / 2,
                        area=area(top) + (area(rim_poly) if rim_poly else 0.0)))
        a0 = a1
    ink = sum(o["area"] for o in out)
    _near([o["area"] / ink for o in out], "ftc10_pie", pick=lambda v: v["inks"])
    assert rnd(out[0]["area"] / ink, 2) == 0.38
    return out, proj


def _pie3d():
    wedges, proj = _pie_wedges()
    fig = plt.figure(figsize=PAIR, layout="none")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_aspect("equal")
    ax.axis("off")
    for wdg, colour in zip(wedges, BAND_COLOURS):
        if wdg["rim"]:
            ax.add_patch(Polygon(wdg["rim"], closed=True, fc=style._tint(colour, 0.45), ec=style.BG, lw=1.0))
    for wdg, colour in zip(wedges, BAND_COLOURS):
        ax.add_patch(Polygon(wdg["top"], closed=True, fc=colour, ec=style.BG, lw=1.0))
    places = [(0.0, -0.36, "center", "center", style.BG), (-0.50, 0.12, "center", "center", style.BG),
              (0.02, 0.50, "center", "center", style.BG), (0.50, 0.12, "center", "center", style.BG)]
    for wdg, band, (dx, dy, ha, va, col) in zip(wedges, BANDS, places):
        x, y = proj((0.62 * math.cos(wdg["mid"]), 0.62 * math.sin(wdg["mid"]), 0))
        ax.text(x, y, band.replace(" or more", "\nor more") if "more" in band else band, ha="center", va="center",
                fontsize=11, color=style.BG, linespacing=1.05)
    pts = np.vstack([np.asarray(w["top"]) for w in wedges] + [np.asarray(w["rim"]) for w in wedges if w["rim"]])
    cx, cy = (pts[:, 0].min() + pts[:, 0].max()) / 2, (pts[:, 1].min() + pts[:, 1].max()) / 2
    half = (pts[:, 0].max() - pts[:, 0].min()) / 2 * 1.1
    ax.set_xlim(cx - half, cx + half)
    ax.set_ylim(cy - half * PAIR[1] / PAIR[0], cy + half * PAIR[1] / PAIR[0])
    style.save(fig, "viz_p07_pie3d", tight=False)


def _bands_bars():
    pct = [100 * c / N_DAYS for c in num("bands4")]
    _near(pct, "bands4_pct")
    fig, ax = plt.subplots(figsize=PAIR)
    x = np.arange(4)
    ax.bar(x, pct, width=0.64, color=BAND_COLOURS, lw=0, zorder=2)
    for xi, v in zip(x, pct):
        ax.text(xi, v + 0.6, f"{rnd(v, 1):.1f}%", ha="center", va="bottom", color=FG, fontsize=11)
    ax.set_xticks(x, [b.replace(" °C", "").replace("or more", "or more") for b in BANDS], fontsize=10.5)
    ax.set(ylim=(0, 37), xlabel=T_MAX, ylabel="share of the days (%)")
    style.save(fig, "viz_p07_bands_bars")


# ---- "A Window Picked for Its Slope" -----------------------------------------------------

def _window():
    by = dict(COMPLETE)
    w = [by[y] for y in range(2004, 2008)]
    _near([by[2004], by[2007], by[2007] - by[2004], by[2009] - by[2007]], "ftc11_window", tol=1e-4)
    assert [rnd(v, 1) for v in (by[y] for y in range(2003, 2010))] == shown("yearly_mean_2003_2009")
    return by, w


def _window_bad():
    by, w = _window()
    years = list(range(2004, 2008))
    fig, ax = plt.subplots(figsize=PAIR)
    ax.plot(years, w, "o-", color=MAIN, ms=5.5, zorder=3)
    for y, v, ha, dx in ((2004, w[0], "left", 0.1), (2007, w[-1], "right", -0.1)):
        ax.text(y + dx, v - (0.05 if y == 2004 else 0.0), f"{rnd(v, 1):.1f}", color=FG, fontsize=11,
                ha=ha, va="top" if y == 2004 else "center")
    ax.set(ylim=(10.4, 12.0), xlim=(2003.6, 2007.4), ylabel=Y_MEAN)
    _years_axis(ax, years)
    style.save(fig, "viz_p07_window_bad")


def _window_good():
    by, w = _window()
    years, means, lo, hi, mean = _yearly_stats()
    fig, ax = plt.subplots(figsize=PAIR)
    ax.axvspan(2003.5, 2007.5, color=to_rgba(FG, 0.24), lw=0, zorder=0)
    ax.axhline(mean, color=SECOND, lw=1.3, zorder=1)
    ax.text(1917, 13.72, f"line: the mean of the {len(years)} years, {rnd(mean, 1):.1f} °C", color=SECOND, fontsize=11,
            ha="left", va="top")
    for ys, ms in _runs(years, means):
        ax.plot(ys, ms, "-", color=MAIN, lw=0.9, zorder=2)
    ax.plot(years, means, "o", ms=3.2, color=MAIN, zorder=3)
    ax.text(2005.5, 7.75, "2004–2007", color=FG, fontsize=11, ha="right", va="bottom")
    ax.set(xlim=(1915, 2012), ylim=(7.2, 13.9), xlabel="year", ylabel=Y_MEAN)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(5))
    style.save(fig, "viz_p07_window_good")


# ---- "Maximum, Minimum, Their Difference and Precipitation as Parallel Coordinates" ------

def _month_cmap():
    """Twelve colours round the year, bright on the dark slide: winter in
    the cyan of the daily maxima, spring mint, summer ochre, autumn coral."""
    smooth = LinearSegmentedColormap.from_list("seasons", [style.C1, style.C3, style.C6, style.C2, style.C1])
    return ListedColormap([smooth(i / 12) for i in range(12)], name="months")


def _parallel():
    rows = S4["rows"]
    assert len(rows) == num("scatter4_days") == 1236
    tmax, tmin, prcp = (np.array([r[k] for r in rows]) for k in (1, 2, 3))
    month = np.array([r[4] for r in rows])
    diff = tmax - tmin
    _same([float(tmin.min()), float(tmin.max())], "scatter4_min_range")
    _same([int((prcp == 0).sum()), float(prcp.max())], "scatter4_prcp")
    rs = [pearson(tmax, tmin), pearson(tmin, diff), pearson(diff, prcp)]
    _near(rs, "parallel_r_neighbours", tol=1e-6)
    axes_ = [("maximum (°C)", tmax, [-20, -10, 0, 10, 20, 30]), ("minimum (°C)", tmin, [-30, -20, -10, 0, 10, 20]),
             ("maximum − minimum (°C)", diff, [0, 5, 10, 15, 20]), ("precipitation (mm)", prcp, [0, 10, 20, 30])]
    lims = [(min(t[0], c.min()), max(t[-1], c.max())) for _, c, t in axes_]
    scaled = np.column_stack([(c - lo) / (hi - lo) for (_, c, _), (lo, hi) in zip(axes_, lims)])
    xs = np.arange(4)
    order = np.random.default_rng(7).permutation(len(rows))         # no month on top of the others
    cmap = _month_cmap()
    fig = plt.figure(figsize=(9.41, 3.37), layout="none")
    ax = fig.add_axes([0.035, 0.10, 0.865, 0.80])
    lc = LineCollection([np.column_stack([xs, scaled[k]]) for k in order], cmap=cmap,
                        norm=BoundaryNorm(np.arange(0.5, 13), cmap.N), linewidths=0.45, alpha=0.4)
    lc.set_array(month[order])
    ax.add_collection(lc)
    for x, ((label, _, ticks), (lo, hi)) in enumerate(zip(axes_, lims)):
        ax.plot([x, x], [0, 1], color=FG, lw=1.2, zorder=3)
        for t in ticks:
            yv = (t - lo) / (hi - lo)
            ax.plot([x - 0.022, x], [yv, yv], color=FG, lw=1.0, zorder=3)
            ex.halo(ax.text(x - 0.035, yv, n(t), ha="right", va="center", fontsize=11, color=FG, zorder=4), 2.5)
        ax.text(x, 1.06, label, ha="center", va="bottom", fontsize=12.5, color=FG)
    for x, r in enumerate(rs):
        ax.text(x + 0.5, -0.07, f"$r$ = {n(rnd(r, 2), 2)}", ha="center", va="top", fontsize=TXT, color=FG)
    ax.set(xlim=(-0.22, 3.08), ylim=(-0.03, 1.03))
    ax.axis("off")
    key = fig.add_axes([0.915, 0.10, 0.08, 0.80])
    key.set(xlim=(0, 1), ylim=(0, 12))
    key.axis("off")
    for m in range(12):
        key.add_patch(Rectangle((0.02, m + 0.08), 0.2, 0.84, fc=cmap(m), lw=0))
        key.text(0.32, m + 0.5, MONTHS[m], color=FG, fontsize=10.5, ha="left", va="center")
    style.save(fig, "viz_p07_parallel", tight=False)


# ==== The figures taken over from 2026, drawn for 2027 ====================================

# ---- "The Visual Channels" (2026: viz_aesthetic_mapping_common_aesthetics) ---------------

def _channels():
    """Seven cells, the seven channels the note names, each showing three
    values (1, 2, 3 or three names) in that channel alone."""
    W, H = 846, 345
    fig, ax = style.diagram(W, H)
    names = ["position", "length", "angle", "area", "colour", "shape", "line width"]
    cw, gap, top, ch = 108, 15, 28, 232
    pt = style.PX_PT
    for k, name in enumerate(names):
        x = k * (cw + gap)
        style.dbox(ax, x, top, cw, ch)
        style.dtext(ax, x + cw / 2, top + ch + 34, name, size=17, kind="bold", ha="center")
        cx = x + cw / 2
        ys = [top + ch * f for f in (0.22, 0.5, 0.78)]
        if name == "position":
            ax.plot([x + 22, x + 22, x + cw - 14], [top + 26, top + ch - 26, top + ch - 26], color=FG2, lw=1.1 * pt)
            for dx, f in ((40, 0.72), (60, 0.48), (82, 0.24)):
                ax.plot(x + dx, top + ch * f, "o", ms=9 * pt, color=MAIN)
        elif name == "length":
            base = top + ch - 26
            ax.plot([x + 16, x + cw - 16], [base, base], color=FG2, lw=1.1 * pt)
            for dx, hgt in ((30, 50), (54, 100), (78, 150)):
                ax.add_patch(Rectangle((x + dx - 8, base - hgt), 16, hgt, fc=MAIN, lw=0))
        elif name == "angle":
            for y, deg in zip(ys, (20, 50, 90)):
                ox, oy, L = cx - 24, y + 20, 50
                a = math.radians(deg)
                ax.plot([ox + L, ox, ox + L * math.cos(a)], [oy, oy, oy - L * math.sin(a)], color=MAIN,
                        lw=2.2 * pt, solid_joinstyle="round", solid_capstyle="round")
        elif name == "area":
            for y, r in zip(ys, (11, 11 * math.sqrt(2), 11 * math.sqrt(3))):
                ax.add_patch(Circle((cx, y), r, fc=MAIN, lw=0))
        elif name == "colour":
            for y, c in zip(ys, (style.C1, style.C2, style.C3)):
                ax.add_patch(Rectangle((cx - 17, y - 17), 34, 34, fc=c, lw=0))
        elif name == "shape":
            for y, m in zip(ys, ("o", "s", "^")):
                ax.plot(cx, y, m, ms=24 * pt, color=MAIN, mew=0)
        else:
            for y, lw in zip(ys, (1.2, 3.5, 7)):
                ax.plot([x + 22, x + cw - 22], [y, y], color=MAIN, lw=lw * pt, solid_capstyle="butt")
    style.save(fig, "viz_p07_channels")


# ---- "The Palette Follows the Kind of Variable" (2026: viz_color_palette_*) --------------

PALETTE = (2.86, 2.55)


def _palette(colours, ticks, name):
    """A palette as an upright strip of cells, its values named beside it."""
    fig = plt.figure(figsize=PALETTE, layout="none")
    ax = fig.add_axes([0.08, 0.05, 0.26, 0.90])
    m = len(colours)
    ax.pcolormesh([0, 1], np.arange(m + 1), np.arange(m)[:, None], cmap=ListedColormap(colours),
                  edgecolors="face", linewidth=0.5 if m > 12 else 0)
    if m <= 12:
        for j in range(1, m):
            ax.plot([0, 1], [j, j], color=style.BG, lw=1.5)
    ax.set(xlim=(0, 1), ylim=(0, m))
    ax.axis("off")
    for pos, text in ticks:
        ax.text(1.18, pos * m, text, color=FG, fontsize=12.5, ha="left", va="center")
    style.save(fig, name, tight=False)


def _palette_qualitative():
    names = ["A", "B", "C", "D", "E"]
    _palette(style.SERIES[:5][::-1], [((4.5 - k) / 5, name) for k, name in enumerate(names)],
             "viz_p07_palette_qualitative")


def _palette_sequential():
    cmap = plt.get_cmap("viridis")
    _palette([cmap(i / 127) for i in range(128)], [(0.03, "low"), (0.97, "high")], "viz_p07_palette_sequential")


def _palette_diverging():
    cmap = plt.get_cmap("RdBu_r")
    _palette([cmap(i / 128) for i in range(129)], [(0.03, "below"), (0.5, "the midpoint"), (0.97, "above")],
             "viz_p07_palette_diverging")


# ---- "Red and Green as Seen with Deuteranopia" (2026: ..._red_green_cvd_sim) -------------

RED, GREEN = "#e0393e", "#2f9e44"
# Machado, Oliveira, Fernandes (2009), deuteranopia at full severity, on linear RGB.
DEUTAN = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413],
                   [-0.011820, 0.042940, 0.968881]])


def _as_deutan(colour):
    c = np.array([int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    out = np.clip(DEUTAN @ lin, 0, 1)
    srgb = np.where(out <= 0.0031308, out * 12.92, 1.055 * out ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * v):02x}" for v in srgb)


def _cvd():
    rows = S4["rows"]
    winter = np.array([(r[2], r[1]) for r in rows if r[4] in (12, 1, 2)])
    summer = np.array([(r[2], r[1]) for r in rows if r[4] in (6, 7, 8)])
    assert len(rows) == num("scatter4_days")
    fig, axes = plt.subplots(1, 2, figsize=W2, sharex=True, sharey=True)
    for ax, (cr, cg), label in ((axes[0], (RED, GREEN), "full colour vision"),
                                (axes[1], (_as_deutan(RED), _as_deutan(GREEN)), "deuteranopia, simulated")):
        ax.plot(winter[:, 0], winter[:, 1], "o", ms=3.6, color=cr, mew=0, alpha=0.9,
                label=f"December to February, {len(winter)} days")
        ax.plot(summer[:, 0], summer[:, 1], "o", ms=3.6, color=cg, mew=0, alpha=0.9,
                label=f"June to August, {len(summer)} days")
        style.panel_label(ax, label)
        ax.set(xlim=(-34, 22), ylim=(-24, 37), xlabel="daily minimum (°C)")
        ax.xaxis.set_major_locator(mticker.MultipleLocator(10))
        ax.yaxis.set_major_locator(mticker.MultipleLocator(10))
        ax.legend(loc="upper left", markerscale=1.6, handletextpad=0.2, borderaxespad=0.4)
    axes[0].set_ylabel(T_MAX)
    style.save(fig, "viz_p07_cvd")


# ---- "Deaths by Cause, 1854-56: Nightingale's Roses" (2026: viz_gallery_nightingale) -----
# Redrawn from the table of figures/data/gallery (HistData's Nightingale, from her 1858
# report), as the 2026 figure is, with the type of the 2027 figures.

CAUSES = [("Disease", "preventable disease", "#7fb8e6"), ("Wounds", "wounds", "#ef6a5f"),
          ("Other", "other causes", "#8a94a3")]      # her blue, red and black (grey on a dark slide)


def _rose(ax, centre, months, k, size):
    import gallery
    cx, cy = centre
    for m, row in enumerate(months):
        a0, a1 = gallery._wedge_angles(m)
        layers = sorted(((int(row[c]), col) for c, _, col in CAUSES), reverse=True)
        for v, col in layers:
            if v:
                ax.add_patch(Wedge(centre, k * math.sqrt(v), a0, a1, facecolor=col, edgecolor=style.BG,
                                   linewidth=0.7, zorder=2))
        mid = math.radians((a0 + a1) / 2)
        r = max(k * math.sqrt(layers[0][0]), 0.5) + 0.1
        c, s = math.cos(mid), math.sin(mid)
        ha = "left" if c > 0.2 else "right" if c < -0.2 else "center"
        va = "bottom" if s > 0.3 else "top" if s < -0.3 else "center"
        ax.text(cx + r * c, cy + r * s, row["Month"], ha=ha, va=va, fontsize=size, color=FG2, zorder=4)


def _nightingale():
    import gallery
    rows = gallery.nightingale()
    assert len(rows) == 24 and rows[0]["Month"] == "Apr" and rows[0]["Year"] == "1854"
    fig = plt.figure(figsize=W0, layout="none")
    fw, fh = W0
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, fw), ylim=(0, fh))
    ax.axis("off")
    r_max = 2.0
    top = max(rows, key=lambda r: int(r["Disease"]))
    k = r_max / math.sqrt(int(top["Disease"]))
    rose1, rose2 = (6.95, 2.55), (2.3, 2.55)
    _rose(ax, rose1, rows[:12], k, 10)
    _rose(ax, rose2, rows[12:], k, 10)
    ax.text(rose1[0] - 0.3, fh - 0.1, "April 1854 to March 1855", ha="center", va="top", fontsize=12.5, color=FG)
    ax.text(rose2[0], fh - 0.1, "April 1855 to March 1856", ha="center", va="top", fontsize=12.5, color=FG)
    m_top = rows.index(top)
    a0, a1 = gallery._wedge_angles(m_top)
    mid = math.radians((a0 + a1) / 2)
    r = 0.78 * k * math.sqrt(int(top["Disease"]))
    ax.text(rose1[0] + r * math.cos(mid), rose1[1] + r * math.sin(mid), n(int(top["Disease"])),
            ha="center", va="center", fontsize=11.5, color=style.BG, zorder=6)
    # the key: three swatches, named in the text colour
    kx, ky = 0.12, 1.12
    for j, (_, label, colour) in enumerate(CAUSES):
        y = ky - 0.26 * j
        ax.add_patch(Rectangle((kx, y - 0.075), 0.22, 0.15, fc=colour, lw=0))
        ax.text(kx + 0.32, y, label, ha="left", va="center", fontsize=11.5, color=FG)
    ax.text(0.1, 0.12, "area of a wedge, measured from the centre: deaths in the month",
            ha="left", va="bottom", fontsize=11, color=FG2)
    style.save(fig, "viz_p07_nightingale", tight=False)


# ---- "Napoleon's Army in Russia, 1812: Minard's Map" (2026: viz_gallery_minard) ----------
# Redrawn from the tables of figures/data/gallery (HistData's Minard.*), as the 2026 figure.

def _minard():
    import gallery as g
    fig = plt.figure(figsize=W0, layout="none")
    fw, fh = W0
    map_rect, temp_rect = [0.055, 0.41, 0.935, 0.585], [0.055, 0.125, 0.935, 0.225]
    ax = fig.add_axes(map_rect)
    at = fig.add_axes(temp_rect, sharex=ax)
    kx = map_rect[2] * fw / (g.LON[1] - g.LON[0])
    ky = map_rect[3] * fh / (g.LAT[1] - g.LAT[0])
    paths = g.minard_paths()
    for direction, colour in (("A", g.TAN), ("R", g.RETREAT)):
        for (_, dn), pts in paths:
            if dn == direction:
                ax.add_patch(Polygon(g._band(pts, kx, ky), closed=True, facecolor=colour, edgecolor=colour,
                                     linewidth=0.3, joinstyle="miter", zorder=3))
    scale = 1.12
    for lon, lat, city in g.minard_cities():
        dx, dy, ha, va = g.CITY_LABEL.get(city, (0, 6, "center", "bottom"))
        ax.plot(lon, lat, "o", ms=2.8, color=FG, mec=style.BG, mew=0.5, zorder=5)
        ax.annotate(g.CITY_EN.get(city, city), (lon, lat), xytext=(dx * scale, dy * scale),
                    textcoords="offset points", ha=ha, va=va, fontsize=9.5, color=FG, zorder=6,
                    path_effects=g.HALO)
    start = sum(pts[0][2] for (_, dn), pts in paths if dn == "A")
    moscow = max(pts[-1][2] for (_, dn), pts in paths if dn == "A")
    end = sum(pts[-1][2] for (_, dn), pts in paths if dn == "R" and pts[-1][0] < 24.5)
    assert (start, moscow, end) == (422000, 100000, 10000)
    ax.text(22.62, 55.3, f"{n(start)}\nsoldiers", color=g.TAN, fontsize=11.5, ha="left", va="bottom",
            linespacing=1.0)
    ax.text(36.45, 55.87, f"{n(moscow)} reach Moscow", color=g.TAN, fontsize=11.5, ha="right", va="center",
            path_effects=g.HALO)
    ax.text(22.62, 54.25, f"{n(end)}\nreturn", color=g.RETREAT, fontsize=11.5, ha="left", va="top",
            linespacing=1.0)
    ax.text(31.55, 55.27, "to Moscow", color=g.TAN, fontsize=11, ha="left", va="bottom")
    ax.text(31.3, 54.38, "back", color=g.RETREAT, fontsize=11, ha="center", va="top")
    ax.set_xlim(g.LON)
    ax.set_ylim(g.LAT)
    ax.set_yticks([54, 55, 56], ["54°N", "55°N", "56°N"])
    ax.tick_params(labelbottom=False, length=0, labelsize=10, which="both")
    ax.minorticks_off()
    for s in ax.spines.values():
        s.set_visible(False)
    temps = g.minard_temps()
    xs, ys = [t[0] for t in temps], [t[1] for t in temps]
    at.plot(xs, ys, color=FG, linewidth=1.4, zorder=3)
    at.plot(xs, ys, "o", ms=3.4, color=FG, mec=style.BG, mew=0.6, zorder=4)
    for lon, t, day in temps:
        dx, dy, ha, va = g.TEMP_LABEL.get(lon, (0, -5, "center", "top"))
        at.annotate(f"{n(t)}°\n{day.day} {day:%b}", (lon, t), xytext=(dx * scale, dy * scale),
                    textcoords="offset points", ha=ha, va=va, fontsize=9, color=FG, linespacing=1.05, zorder=5)
        fig.add_artist(ConnectionPatch(xyA=(lon, t), coordsA=at.transData, xyB=(lon, g._retreat_lat(lon)),
                                       coordsB=ax.transData, color=DIM, linewidth=0.6, alpha=0.8, zorder=1))
    at.set_ylim(-50, 7)
    at.set_yticks([0, -15, -30], ["0°", "−15°", "−30°"])
    at.set_xticks(range(24, 39, 2), [f"{x}°E" for x in range(24, 39, 2)])
    at.tick_params(length=0, labelsize=10, which="both")
    at.minorticks_off()
    at.text(22.62, 3.0, "temperature on the retreat, degrees Réaumur (× 1.25 = °C)", color=FG2, fontsize=10.5,
            ha="left", va="center", path_effects=g.HALO, zorder=6)
    for s in at.spines.values():
        s.set_visible(False)
    style.save(fig, "viz_p07_minard", tight=False)


FIGURES = {
    "viz_p07_area": _area,
    "viz_p07_july_bars": _july_bars,
    "viz_p07_july_dots": _july_dots,
    "viz_p07_lifeexp_alpha": _lifeexp_alpha,
    "viz_p07_lifeexp_dots": _lifeexp_dots,
    "viz_p07_income_by_value": _income_by_value,
    "viz_p07_income_by_age": _income_by_age,
    "viz_p07_july_box_1": lambda: _july_box(0),
    "viz_p07_july_box_2": lambda: _july_box(1),
    "viz_p07_july_box_3": lambda: _july_box(2),
    "viz_p07_july_box_4": lambda: _july_box(3),
    "viz_p07_box": _box,
    "viz_p07_box_upright": _box_upright,
    "viz_p07_mirror": _mirror,
    "viz_p07_strip": _strip,
    "viz_p07_r_sides": _r_sides,
    "viz_p07_r_panels": _r_panels,
    "viz_p07_anscombe": _anscombe,
    "viz_p07_yearly": _yearly,
    "viz_p07_ice_circles": _ice_circles,
    "viz_p07_ice_circles_open": lambda: _ice_circles(counts=False),
    "viz_p07_ice_bars": _ice_bars,
    "viz_p07_running_total": _running_total,
    "viz_p07_summer_days": _summer_days,
    "viz_p07_ice_all_bad": _ice_all_bad,
    "viz_p07_ice_all_good": _ice_all_good,
    "viz_p07_gap_bad": _gap_bad,
    "viz_p07_gap_good": _gap_good,
    "viz_p07_even_tenths": _even_tenths,
    "viz_p07_density_smooth": _density_smooth,
    "viz_p07_two_axes": _two_axes,
    "viz_p07_two_panels": _two_panels,
    "viz_p07_co2_steps": _co2_steps,
    "viz_p07_co2_years": _co2_years,
    "viz_p07_small_multiples": _small_multiples,
    "viz_p07_hexbin": _hexbin,
    "viz_p07_pie3d": _pie3d,
    "viz_p07_bands_bars": _bands_bars,
    "viz_p07_window_bad": _window_bad,
    "viz_p07_window_good": _window_good,
    "viz_p07_parallel": _parallel,
    "viz_p07_channels": _channels,
    "viz_p07_palette_qualitative": _palette_qualitative,
    "viz_p07_palette_sequential": _palette_sequential,
    "viz_p07_palette_diverging": _palette_diverging,
    "viz_p07_cvd": _cvd,
    "viz_p07_nightingale": _nightingale,
    "viz_p07_minard": _minard,
}
