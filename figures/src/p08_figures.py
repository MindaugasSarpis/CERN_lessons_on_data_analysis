"""Static figures of P8, "Describing Data and Probability" (course 2027).

Family p08: public/figures/viz_p08_*.svg, built with

    pnpm figures --only p08

Every number comes from lectures/content/data2027/: the week's numbers
(p8.json) and the measured columns of the 342 birds (p8_penguins.json: the
bill lengths, the body masses, the two scatters, the flipper histogram by
species). What a figure shows is computed again here (the bins, the means, the
standard deviations and their bands, the quartiles and whiskers, r) and
compared with p8.json; a difference stops the build (_same).

The colours keep one role through the week: Adelie in C1, Chinstrap in C2,
Gentoo in C3; all birds together, and a single value, in the text colour; the
mean and the band from mean − s to mean + s in C4; what a diagram measures or
picks out in C1; a flag that fails in --warn, the blocks that pass in --ok.

A figure built by a click is one SVG per state on the same axes:
flipper_hist and flipper_hist_species; one_bird_1, _2 and _3; depth_length_all,
depth_length_species and depth_length_means. In the last three, and there only,
a species has a shape as well as its colour (circle, triangle, square), and its
name stands at its points.

The slide of each figure: flipper_hist, flipper_hist_species "342 of 344
Birds Measured; Three Species"; measures "What Was Measured on Each Bird";
dq_chain "ATLAS Data Certified for Physics, 2015–2018"; four_bills "The i-th
Value: xᵢ"; four_bills_mean "The Mean: x̄"; mean_square "The Side of a Square
of 2.40 mm²: √"; bill_hist_sd "The Bills Within One s of the Mean"; box_masses
"Percentiles and Quartiles of the Body Masses"; species_bar "Three Species as
Shares of 344 Birds"; one_bird_1 to _3 "One Bird Drawn at Random, 1000
Times"; coin_outcomes "Five Heads for One Person: 1 in 32"; r_two "r Read on Two
Scatter Plots"; depth_length_all, depth_length_species,
depth_length_means "Bill Depth Against Bill Length, by Species";
flipper_species "Flipper Length: 200.9 mm, s = 14.1 mm, 342 of 344 Birds".
"""
import json
import math
from collections import Counter
from fractions import Fraction

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from matplotlib.patches import Circle, PathPatch, Rectangle
from matplotlib.path import Path as MPath

import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p8.json").read_text())
PENGUINS = json.loads((DATA / "p8_penguins.json").read_text())
TERMS = json.loads((style.ROOT / "lectures" / "content" / "terms.json").read_text())

FG, FG2, DIM, HAIR, BG = style.FG, style.FG2, style.DIM, style.HAIR, style.BG
SPECIES = ("Adelie", "Chinstrap", "Gentoo")
COLOUR = dict(zip(SPECIES, (style.C1, style.C2, style.C3)))
ALL = FG               # all birds together; one value
MEAN = style.C4        # the mean, and the band from mean − s to mean + s
PICK = style.C1        # what a diagram measures or picks out
PT = style.PX_PT       # one slide pixel in points
TEXT_PT = 12           # text inside a plot

FILL_IN = (8.8, 3.57)  # a plot on a `class: fill` slide over a caption of one line
FILL_2 = (8.8, 3.3)    # ... over a caption of two lines
SIDE_IN = (6.0, 3.75)  # ... in the wide column of a grid-side, a caption under the grid
FULL_W = 846           # a diagram under a slide's title, the whole width
SIDE_W = 554           # ... in the wide column of a grid-side


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None, pick=None):
    """Stop if a number drawn here is not the number of p8.json."""
    stored = num(key) if pick is None else pick(num(key))
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if c.shape != s.shape or not np.all(np.abs(c - s) <= (1e-9 if tol is None else tol)):
        raise AssertionError(f"p08_figures: {key} is {stored} in p8.json, computed {computed}")
    return computed


def n(x, decimals=0):
    return style.thousands(x, decimals)


def _sd(values):
    v = np.asarray(values, float)
    return math.sqrt(((v - v.mean()) ** 2).sum() / (len(v) - 1))


def _r(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    dx, dy = x - x.mean(), y - y.mean()
    return float((dx * dy).sum() / math.sqrt((dx ** 2).sum() * (dy ** 2).sum()))


def _bins(values, start, width, count):
    """Counts in `count` bins [a, a + width) from `start`; every value must
    fall in one."""
    k = np.floor((np.asarray(values, float) - start) / width + 1e-9).astype(int)
    assert k.min() >= 0 and k.max() < count
    return np.bincount(k, minlength=count).tolist()


# ---- the columns, and what the slides say of them ------------------------------------

FLIPPER = np.array([p[0] for p in PENGUINS["scatter"]["flipper_mass"]], float)
MASS_OF = np.array([p[1] for p in PENGUINS["scatter"]["flipper_mass"]], float)
BILL = np.array(PENGUINS["bill_length_mm"], float)
MASS = np.array(PENGUINS["body_mass_g"], float)
LENGTH = np.array([p[0] for p in PENGUINS["scatter"]["length_depth_species"]], float)
DEPTH = np.array([p[1] for p in PENGUINS["scatter"]["length_depth_species"]], float)
OF = np.array([p[2] for p in PENGUINS["scatter"]["length_depth_species"]])
FOUR = np.array(PENGUINS["four_bills"], float)

N_BIRDS = _same(len(FLIPPER), "measured_birds")
assert len(BILL) == len(MASS) == len(LENGTH) == N_BIRDS == 342 == num("bills_N") == num("mass_N")
assert sorted(MASS_OF) == sorted(MASS) and sorted(LENGTH) == sorted(BILL)
assert FOUR.tolist() == num("four_bills") == [39.1, 39.5, 40.3, 36.7]
ROWS = _same(num("penguins_rows"), "penguins_rows")
assert ROWS == 344 and sum(num("species_counts")) == ROWS

# flipper length: 13 bins of 5 mm from 170 mm
FH = PENGUINS["flipper_hist"]
F_START, F_WIDTH = FH["start"], FH["width"]
F_COUNTS = _same(_bins(FLIPPER, F_START, F_WIDTH, 13), "flipper_bins_counts")
F_BY = np.array(FH["by_species"]["counts"])            # 13 bins x 3 species
assert (F_START, F_WIDTH) == (170, 5) and FH["counts"] == F_COUNTS
assert F_COUNTS == [2, 6, 24, 45, 62, 51, 19, 19, 35, 36, 24, 11, 8]
assert tuple(FH["by_species"]["order"]) == SPECIES and F_BY.sum(axis=1).tolist() == F_COUNTS
assert F_BY.sum(axis=0).tolist() == num("flipper_by_species_n") == [151, 68, 123]
assert F_BY[4].tolist() == num("flipper_peak_190_195_by_species") == [47, 15, 0]
assert F_BY[9].tolist() == num("flipper_peak_215_220_by_species") == [0, 0, 36]
F_MEAN = _same(FLIPPER.mean(), "flipper_mean")
F_SD = _same(_sd(FLIPPER), "flipper_sd")
F_BAND = _same([F_MEAN - F_SD, F_MEAN + F_SD], "flipper_band")
F_IN = _same(int(((FLIPPER >= F_BAND[0]) & (FLIPPER <= F_BAND[1])).sum()), "flipper_within_one_s")
assert (n(F_MEAN, 1), n(F_BAND[0], 1), n(F_BAND[1], 1), F_IN) == ("200.9", "186.9", "215.0", 215)
assert round(100 * F_IN / N_BIRDS) == 63

# bill length: 14 bins of 2 mm from 32 mm
BH = PENGUINS["bill_hist"]
B_COUNTS = _same(_bins(BILL, BH["start"], BH["width"], 14), "bill_bins_counts")
assert (BH["start"], BH["width"]) == (32, 2) and BH["counts"] == B_COUNTS
assert B_COUNTS == [3, 19, 40, 38, 36, 31, 37, 44, 37, 39, 11, 5, 0, 2]
B_MEAN = _same(BILL.mean(), "bills_mean")
B_SD = _same(_sd(BILL), "bills_sd")
B_BAND = _same([B_MEAN - B_SD, B_MEAN + B_SD], "bill_band_one_s")
assert (n(B_MEAN, 2), n(B_BAND[0], 2), n(B_BAND[1], 2)) == ("43.92", "38.46", "49.38")
assert int(((BILL >= B_BAND[0]) & (BILL <= B_BAND[1])).sum()) == num("bills_within_one_s")[0] == 204

# the four bills
FOUR_MEAN = _same(FOUR.mean(), "four_mean")
FOUR_VAR = _same(((FOUR - FOUR.mean()) ** 2).sum() / 3, "four_var")
FOUR_SD = _same(math.sqrt(FOUR_VAR), "four_sd")
assert (n(FOUR_MEAN, 1), n(FOUR_VAR, 2), n(FOUR_SD, 2)) == ("38.9", "2.40", "1.55")

# r
R_MASS = _same(_r(FLIPPER, MASS_OF), "r_mass_flipper")
R_DEPTH = _same(_r(LENGTH, DEPTH), "r_depth_length")
R_BY = _same([_r(LENGTH[OF == s], DEPTH[OF == s]) for s in SPECIES], "r_depth_length_by_species")
N_BY = [int((OF == s).sum()) for s in SPECIES]
assert N_BY == [151, 68, 123]
assert [style.signed(v) for v in (R_MASS, R_DEPTH, *R_BY)] == ["+0.87", "−0.24", "+0.39", "+0.65",
                                                               "+0.64"]

# the sides of the two means a bird lies on: 1 the same (both columns above, or both
# below), -1 opposite; no bird lies on a mean
def _sides(x, y):
    return np.sign((x - x.mean()) * (y - y.mean())).astype(int)


def _count(sides):
    return [int((sides == 1).sum()), int((sides == -1).sum()), int((sides == 0).sum())]


SIDE_MASS, SIDE_DEPTH = _sides(FLIPPER, MASS_OF), _sides(LENGTH, DEPTH)
SIDE_BY = [_sides(LENGTH[OF == s], DEPTH[OF == s]) for s in SPECIES]
assert _same(_count(SIDE_MASS), "sides_mass_flipper") == [297, 45, 0]
assert _same(_count(SIDE_DEPTH), "sides_depth_length") == [107, 235, 0]
assert _same([_count(v) for v in SIDE_BY], "sides_depth_length_by_species") == [
    [93, 58, 0], [55, 13, 0], [96, 27, 0]]
assert _same(np.sum([_count(v) for v in SIDE_BY], axis=0), "sides_within_species").tolist() == [
    244, 98, 0]
MEANS_BY = _same([[LENGTH[OF == s].mean(), DEPTH[OF == s].mean()] for s in SPECIES],
                 "depth_length_means_by_species")
SHIFT = _same([MEANS_BY[2][k] - MEANS_BY[0][k] for k in (0, 1)], "gentoo_minus_adelie")
assert (n(SHIFT[0], 1), n(-SHIFT[1], 1)) == ("8.7", "3.4")


# ---- helpers -------------------------------------------------------------------------

def _tint(color, alpha):
    return style._tint(color, alpha)


def _hist_axes(ax, start, width, count, ylim, xlabel, unit_bin, every):
    ax.set(xlim=(start, start + width * count), ylim=ylim, xlabel=xlabel,
           ylabel=f"birds in a bin of {unit_bin}")
    ax.xaxis.set_major_locator(mticker.MultipleLocator(every))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(width))


def _bars(ax, start, width, counts, *, color=None, bottom=None):
    """The bars of a histogram: they touch, each edge drawn."""
    left = start + width * np.arange(len(counts))
    if color is None:
        return ax.bar(left, counts, width, align="edge", bottom=bottom, fc=_tint(ALL, 0.30),
                      ec=ALL, lw=0.8, zorder=3)
    return ax.bar(left, counts, width, align="edge", bottom=bottom, fc=color, ec=BG, lw=0.8,
                  zorder=3)


def _stacked(ax, legend=True, numbers=True, **legend_kw):
    """The flipper lengths, each bar stacked by species."""
    bottom = np.zeros(len(F_COUNTS))
    for k, s in enumerate(SPECIES):
        _bars(ax, F_START, F_WIDTH, F_BY[:, k], color=COLOUR[s], bottom=bottom,
              ).set_label(f"{s}, {N_BY[k]} birds")
        if numbers:      # the two peaks, each part with its count
            for b in (4, 9):
                if F_BY[b, k]:
                    ax.text(F_START + F_WIDTH * (b + 0.5), bottom[b] + F_BY[b, k] / 2,
                            str(F_BY[b, k]), color=BG, fontsize=TEXT_PT, ha="center",
                            va="center", zorder=5)
        bottom += F_BY[:, k]
    if legend:
        ax.legend(**{"loc": "upper right", "fontsize": 11.5, "handlelength": 1.1,
                     "handleheight": 0.9, "labelspacing": 0.35, **legend_kw})


def _peak_counts(ax):
    for b in (4, 9):
        ax.text(F_START + F_WIDTH * (b + 0.5), F_COUNTS[b] + 1.2, str(F_COUNTS[b]), color=FG,
                fontsize=TEXT_PT, ha="center", va="bottom", zorder=5)


def _mean_line(ax, x, top, label=None, **kw):
    ax.plot([x, x], [0, top], color=MEAN, lw=2, zorder=6)
    if label:
        ax.text(x, top, label, color=MEAN, fontsize=TEXT_PT, zorder=6,
                **{"ha": "center", "va": "bottom", **kw})


def _spline(points):
    """Cubic Bézier segments through the points (Catmull-Rom), open:
    [(c1, c2, p), ...] after the first point."""
    p = [np.asarray(q, float) for q in points]
    ext = [p[0], *p, p[-1]]
    out = []
    for k in range(1, len(ext) - 2):
        a, b, c, d = ext[k - 1], ext[k], ext[k + 1], ext[k + 2]
        out.append((b + (c - a) / 6, c - (d - b) / 6, c))
    return out


def _shape(ax, start, parts, *, close=True, **kw):
    """A path from `start`: each part is ("L", point) or ("S", [points]), a
    smooth curve from where the path stands through the points."""
    verts, codes, here = [start], [MPath.MOVETO], start
    for kind, arg in parts:
        if kind == "L":
            verts.append(arg)
            codes.append(MPath.LINETO)
            here = arg
        else:
            for c1, c2, p in _spline([here, *arg]):
                verts += [tuple(c1), tuple(c2), tuple(p)]
                codes += [MPath.CURVE4] * 3
            here = arg[-1]
    if close:
        verts.append(start)
        codes.append(MPath.CLOSEPOLY)
    patch = PathPatch(MPath(verts, codes), joinstyle="round", capstyle="round", **kw)
    ax.add_patch(patch)
    return patch


def _line(ax, pts, color=FG, lw=1.2, dashed=False, zorder=6):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw * PT, ls=(0, (4, 3)) if dashed else "-",
            solid_capstyle="round", solid_joinstyle="round", zorder=zorder)


def _width(ax, s, size, kind="sans"):
    """The width of a text in slide pixels."""
    fig = ax.figure
    t = style.dtext(ax, 0, 0, s, size=size, kind=kind)
    w = t.get_window_extent(fig._get_renderer()).width / fig.dpi / style.PX
    t.remove()
    return w


def _measure(ax, a, b, *, tick=7, color=FG, lw=1.6):
    """A length marked from a to b: the line and a short stroke across each end."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    u = (b - a) / np.hypot(*(b - a))
    across = np.array([-u[1], u[0]]) * tick
    _line(ax, [a, b], color, lw)
    for p in (a, b):
        _line(ax, [p - across, p + across], color, lw)


def _named(ax, x, y, name, value, *, ha="left", size=16):
    """A measure's name and, under it, its value in bold."""
    style.dtext(ax, x, y, name, size=size, color=FG2, ha=ha, va="center")
    style.dtext(ax, x, y + size * 1.4, value, size=size + 2, kind="bold", ha=ha, va="center")


# ---- slide 4: the flipper lengths ------------------------------------------------------

def _flipper_hist(state):
    """The mean of the 342 flipper lengths alone on the axes ("mean"); after a
    click the birds in 13 bins of 5 mm, with the counts of the two peaks and of
    the bin that holds the mean ("bars"); after the next the same bars stacked
    by species ("species")."""
    fig, ax = plt.subplots(figsize=FILL_IN)
    if state == "species":
        _stacked(ax)
    elif state == "bars":
        _bars(ax, F_START, F_WIDTH, F_COUNTS)
    if state != "mean":
        _peak_counts(ax)
        b = int((F_MEAN - F_START) // F_WIDTH)      # the bin of the mean, 200 to 205 mm
        assert (b, F_COUNTS[b]) == (6, 19)
        ax.text(F_START + F_WIDTH * (b + 0.5) + 0.35, F_COUNTS[b] + 1.2, str(F_COUNTS[b]),
                color=MEAN, fontsize=TEXT_PT, ha="center", va="bottom", zorder=7)
    _mean_line(ax, F_MEAN, 57, f" mean {n(F_MEAN, 1)} mm", ha="left", va="top")
    _hist_axes(ax, F_START, F_WIDTH, 13, (0, 72), "flipper length (mm)", "5 mm", 10)
    style.save(fig, {"mean": "viz_p08_flipper_mean", "bars": "viz_p08_flipper_hist",
                     "species": "viz_p08_flipper_hist_species"}[state])


# ---- slide 5: what was measured --------------------------------------------------------

def _measures():
    """A penguin's head and the whole bird, with the four measures of row 1:
    bill length along the upper ridge, bill depth at the base of the bill,
    flipper length, body mass."""
    length, depth, flipper, mass = _same(num("row1_measures"), "row1_measures")
    assert (length, depth, flipper, mass) == (39.1, 18.7, 181.0, 3750.0)
    assert num("penguins_row1_verbatim") == "Adelie,Torgersen,39.1,18.7,181,3750,male,2007"

    fig, ax = style.diagram(FULL_W, 340)
    dark, light = _tint(FG, 0.20), _tint(FG, 0.80)
    edge = dict(ec=FG, lw=1.4 * PT)

    # the head, from the side
    b1, b2, tip = (218, 132), (213, 187), (329, 169)        # the bill: base above, base below, tip
    head = _shape(ax, b1, [
        ("S", [(203, 96), (160, 60), (104, 72), (72, 120), (64, 184), (46, 262), (24, 350)]),
        ("L", (270, 350)),
        ("S", [(252, 292), (226, 236), b2])], fc=dark, zorder=2, **edge)
    chest = _shape(ax, (120, 350), [
        ("S", [(104, 300), (128, 248), (214, 212), (290, 262), (290, 350)])],
        fc=light, ec="none", zorder=3)
    chest.set_clip_path(head)
    _shape(ax, b1, [("S", [(203, 96), (160, 60), (104, 72), (72, 120), (64, 184), (46, 262),
                           (24, 350)])], close=False, fc="none", zorder=4, **edge)
    _shape(ax, (270, 350), [("S", [(252, 292), (226, 236), b2])], close=False, fc="none",
           zorder=4, **edge)
    _shape(ax, b1, [("S", [(276, 141), tip]), ("S", [(272, 184), b2])], fc=_tint(PICK, 0.30),
           ec=PICK, lw=1.6 * PT, zorder=5)
    _line(ax, [(232, 163), (318, 169)], PICK, 1.0, zorder=5)            # where the bill opens
    ax.add_patch(Circle((180, 122), 12, fc=dark, ec=FG, lw=2.4 * PT, zorder=5))   # the eye and its ring
    ax.add_patch(Circle((180, 122), 5, fc=FG, ec="none", zorder=6))

    # bill length: along the upper ridge, base to tip
    u = np.subtract(tip, b1) / np.hypot(*np.subtract(tip, b1))
    up = np.array([u[1], -u[0]]) * 20
    _line(ax, [b1, b1 + up * 1.25], FG2, 1.0)
    _line(ax, [tip, tip + up * 1.25], FG2, 1.0)
    _measure(ax, b1 + up, tip + up)
    _named(ax, 302, 84, "bill length", f"{n(length, 1)} mm")
    # bill depth: at the base of the bill
    d1, d2 = np.add(b1, u * 9) + (0, -1), np.add(b2, u * 9) + (0, 4)
    _measure(ax, d1, d2)
    _line(ax, [d2 + (4, 9), (268, 232)], FG2, 1.0)
    _named(ax, 276, 236, "bill depth", f"{n(depth, 1)} mm")

    # the whole bird
    ox = 16
    c1, c2, ctip = (ox + 668, 62), (ox + 667, 79), (ox + 702, 73)
    back = [(ox + 660, 44), (ox + 640, 30), (ox + 616, 36), (ox + 604, 58), (ox + 600, 92),
            (ox + 586, 140), (ox + 574, 200), (ox + 574, 250), (ox + 586, 282)]
    front = [(ox + 640, 302), (ox + 676, 292), (ox + 696, 258), (ox + 704, 208), (ox + 696, 150),
             (ox + 680, 106), c2]
    tail = [(ox + 552, 306), (ox + 600, 297)]
    body = _shape(ax, c1, [("S", back), ("L", tail[0]), ("L", tail[1]), ("S", front)], fc=dark,
                  zorder=2, **edge)
    belly = _shape(ax, (ox + 684, 98), [
        ("S", [(ox + 656, 132), (ox + 646, 200), (ox + 650, 262), (ox + 640, 320)]),
        ("L", (ox + 740, 320)), ("L", (ox + 740, 98))], fc=light, ec="none", zorder=3)
    belly.set_clip_path(body)
    _shape(ax, c1, [("S", back), ("L", tail[0]), ("L", tail[1]), ("S", front)], fc="none",
           zorder=4, **edge)
    _shape(ax, c1, [("L", ctip), ("L", c2)], fc=_tint(PICK, 0.30), ec=PICK, lw=1.4 * PT, zorder=5)
    ax.add_patch(Circle((ox + 648, 53), 5, fc=dark, ec=FG, lw=1.4 * PT, zorder=5))
    ax.add_patch(Circle((ox + 648, 53), 2, fc=FG, ec="none", zorder=6))
    _shape(ax, (ox + 634, 296), [("S", [(ox + 664, 294), (ox + 688, 304), (ox + 690, 310)]),
                                 ("L", (ox + 630, 310))], fc=_tint(FG, 0.45), zorder=1, **edge)
    top, low = (ox + 628, 112), (ox + 622, 224)             # the flipper: shoulder and tip
    _shape(ax, top, [("S", [(ox + 642, 124), (ox + 640, 172), (ox + 630, 212), low,
                            (ox + 613, 208), (ox + 612, 162), (ox + 618, 124), top])],
           fc=_tint(PICK, 0.30), ec=PICK, lw=1.6 * PT, zorder=6)
    # flipper length: shoulder to tip
    xm = ox + 540
    _line(ax, [(top[0] - 8, top[1]), (xm - 8, top[1])], FG2, 1.0)
    _line(ax, [(low[0] - 8, low[1]), (xm - 8, low[1])], FG2, 1.0)
    _measure(ax, (xm, top[1]), (xm, low[1]))
    _named(ax, xm - 16, (top[1] + low[1]) / 2 - 12, "flipper length", f"{n(flipper)} mm",
           ha="right")
    # body mass: of the whole bird
    _named(ax, ox + 724, 184, "body mass", f"{n(mass)} g")
    style.save(fig, "viz_p08_measures")


# ---- slide 12: data quality at ATLAS ---------------------------------------------------

def _dq_chain():
    """Recorded collisions, a flag per detector part for each luminosity block
    of about 60 s, the Good Runs List, the analysis; 95.6% certified."""
    share = _same(num("atlas_dq_certified"), "atlas_dq_certified")
    seconds = _same(num("atlas_lumiblock_length"), "atlas_lumiblock_length")
    grl = num("atlas_grl")
    assert (share, seconds, grl) == (95.6, 60, "Good Runs List")

    fig, ax = style.diagram(FULL_W, 214)
    names = ["recorded collisions", "a flag per detector part", grl, "the analysis"]
    widths = [_width(ax, s, 16, "bold") + 34 for s in names]
    gap = (FULL_W - 8 - sum(widths)) / 3
    assert gap >= 36
    y, h, x, xs = 24, 60, 4, []
    for k, (name, w) in enumerate(zip(names, widths)):
        style.dbox(ax, x, y, w, h, name, tone=style.OK if k == 2 else None)
        xs.append(x)
        if k < 3:
            style.darrow(ax, (x + w + 7, y + h / 2), (x + w + gap - 7, y + h / 2))
        x += w + gap
    mid = [a + w / 2 for a, w in zip(xs, widths)]
    style.dtext(ax, mid[0], y + h + 30, "proton–proton, 13 TeV", size=15, color=FG2, ha="center",
                va="center")
    style.dtext(ax, mid[0], y + h + 52, "2015–2018", size=15, color=FG2, ha="center", va="center")

    # the luminosity blocks of a stretch of data-taking: each passes or fails
    cells, cw, ch, bad = 16, 13, 22, 10
    x0, yc = mid[1] - cells * cw / 2, y + h + 20
    for k in range(cells):
        tone = style.WARN if k == bad else style.OK
        ax.add_patch(Rectangle((x0 + k * cw, yc), cw - 3, ch, fc=_tint(tone, 0.30), ec=tone,
                               lw=1.2 * PT, zorder=3))
    style.dtext(ax, mid[1], yc + ch + 22, "for each luminosity block,", size=15, color=FG2,
                ha="center", va="center")
    style.dtext(ax, mid[1], yc + ch + 44, f"about {seconds} s of data-taking", size=15, color=FG2,
                ha="center", va="center")
    # the list keeps the blocks that passed
    style.dtext(ax, mid[2], y + h + 46, f"{n(share, 1)}%", size=34, kind="bold", color=style.OK,
                ha="center", va="center")
    style.dtext(ax, mid[2], y + h + 84, "of the recorded data", size=15, color=FG2, ha="center",
                va="center")
    style.dtext(ax, mid[2], y + h + 106, "certified for physics", size=15, color=FG2, ha="center",
                va="center")
    style.dtext(ax, mid[3], y + h + 30, "reads the list", size=15, color=FG2, ha="center",
                va="center")
    style.save(fig, "viz_p08_dq_chain")


# ---- slides 15 and 18: the four bills --------------------------------------------------

def _four_bills(mean):
    """The four bill lengths as dots on an axis in mm, each named x₁ ... x₄;
    with `mean`, the same strip, short, and a mark at the mean."""
    fig, ax = plt.subplots(figsize=(8.8, 1.45) if mean else (8.8, 2.5))
    top = 2.3 if mean else 3.6
    ax.set(xlim=(36.2, 40.8), ylim=(0, top), xlabel="bill length (mm)")
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.set_yticks([])
    ax.xaxis.set_major_locator(mticker.MultipleLocator(0.5))
    ax.xaxis.set_minor_locator(mticker.MultipleLocator(0.1))
    ax.tick_params(axis="x", which="both", top=False)
    ax.plot(FOUR, np.ones(4), "o", ms=11, color=ALL, zorder=5, clip_on=False)
    for k, x in enumerate(FOUR, start=1):
        if mean:
            ax.text(x, 1.52, f"$x_{k}$", fontsize=14, ha="center", va="bottom")
            continue
        level = 2.75 if k == 2 else 1.6          # x₂ stands 0.4 mm from x₁: one level up
        if k == 2:
            ax.plot([x, x], [1.3, 2.65], color=DIM, lw=0.9, zorder=2)
        ax.text(x, level, f"$x_{k}$ = {n(x, 1)} mm", fontsize=14, ha="center", va="bottom")
    if mean:
        ax.plot([FOUR_MEAN] * 2, [0, 1.95], color=MEAN, lw=2.2, zorder=4)
        ax.text(FOUR_MEAN - 0.035, 1.52, rf"$\bar{{x}}$ = {n(FOUR_MEAN, 1)} mm", color=MEAN,
                fontsize=14, ha="right", va="bottom")
    style.save(fig, "viz_p08_four_bills_mean" if mean else "viz_p08_four_bills")


# ---- slide 22: the side of a square ----------------------------------------------------

def _mean_square():
    """One square of 2.40 mm² with its side, 1.55 mm, on a grid of square
    millimetres."""
    assert _same(FOUR_SD ** 2, "four_var", tol=1e-9) and n(FOUR_SD ** 2, 2) == "2.40"
    assert _same(round(FOUR_SD, 2) ** 2, "four_sd_check_square", tol=1e-12)
    fig, ax = style.diagram(SIDE_W, 310)
    mm = 96                                    # slide pixels per millimetre
    x0, y0 = 172, 258                          # the square's lower left corner
    side = FOUR_SD * mm
    for k in range(-1, 4):                     # the grid: lines 1 mm apart
        _line(ax, [(x0 + k * mm, y0 + 26), (x0 + k * mm, y0 - 2.55 * mm)], HAIR, 1.0, zorder=1)
    for k in range(0, 3):
        _line(ax, [(x0 - 1.25 * mm, y0 - k * mm), (x0 + 3.2 * mm, y0 - k * mm)], HAIR, 1.0,
              zorder=1)
    _measure(ax, (x0 - mm, y0 + 16), (x0, y0 + 16), color=FG2, lw=1.2, tick=5)
    style.dtext(ax, x0 - mm / 2, y0 + 30, "1 mm", size=14, color=FG2, ha="center", va="center")
    ax.add_patch(Rectangle((x0, y0 - side), side, side, fc=_tint(MEAN, 0.28), ec=MEAN,
                           lw=1.8 * PT, zorder=3))
    style.dtext(ax, x0 + side / 2, y0 - side / 2, f"{n(FOUR_VAR, 2)} mm²", size=20, kind="bold",
                ha="center", va="center", zorder=5)
    _measure(ax, (x0 + side + 18, y0 - side), (x0 + side + 18, y0))
    style.dtext(ax, x0 + side + 32, y0 - side / 2, f"{n(FOUR_SD, 2)} mm", size=18, kind="bold",
                va="center")
    _measure(ax, (x0, y0 - side - 18), (x0 + side, y0 - side - 18))
    style.dtext(ax, x0 + side / 2, y0 - side - 36, f"{n(FOUR_SD, 2)} mm", size=18, kind="bold",
                ha="center", va="center")
    style.save(fig, "viz_p08_mean_square")


# ---- slide 27: the bills within one s ---------------------------------------------------

def _band(ax, lo, hi, y, text, below=None):
    """The band from mean − s to mean + s: shaded, its two ends drawn, a span
    with its name across it at height y."""
    ax.axvspan(lo, hi, color=MEAN, alpha=0.16, lw=0, zorder=1)
    for x in (lo, hi):
        ax.axvline(x, color=MEAN, lw=1.1, ls=(0, (4, 3)), zorder=6)
    ax.annotate("", xy=(lo, y), xytext=(hi, y), zorder=6,
                arrowprops=dict(arrowstyle="<->", color=MEAN, lw=1.2, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    ax.annotate(text, xy=((lo + hi) / 2, y), xytext=(0, 4), textcoords="offset points",
                color=MEAN, fontsize=TEXT_PT, ha="center", va="bottom", zorder=6)
    if below:
        ax.annotate(below, xy=((lo + hi) / 2, y), xytext=(0, -5), textcoords="offset points",
                    color=MEAN, fontsize=TEXT_PT, ha="center", va="top", zorder=6)


def _bill_hist_sd():
    """The 342 bill lengths in 14 bins of 2 mm; the mean, 43.92 mm, and the
    band from mean − s to mean + s, 38.46 to 49.38 mm."""
    fig, ax = plt.subplots(figsize=FILL_IN)
    _bars(ax, BH["start"], BH["width"], B_COUNTS)
    lo, hi = B_BAND
    _band(ax, lo, hi, 56.5, "mean − $s$ to mean + $s$")
    _mean_line(ax, B_MEAN, 52.5)
    row = dict(color=MEAN, fontsize=TEXT_PT, va="center", zorder=6)
    ax.text(B_MEAN, 50.3, f" mean {n(B_MEAN, 2)} mm", ha="left", **row)
    ax.text(lo, 50.3, f"{n(lo, 2)} mm ", ha="right", **row)
    ax.text(hi, 50.3, f" {n(hi, 2)} mm", ha="left", **row)
    _hist_axes(ax, BH["start"], BH["width"], 14, (0, 64), "bill length (mm)", "2 mm", 4)
    style.save(fig, "viz_p08_bill_hist_sd")


# ---- slide 30: the box plot of the body masses -----------------------------------------

def _percentile(ordered, share):
    """The slide's rule: share × N places along the sorted values; a whole
    number, halfway between that value and the next; otherwise the next
    value up."""
    place = Fraction(share).limit_denominator(100) * len(ordered)
    if place.denominator == 1:
        return (ordered[int(place) - 1] + ordered[int(place)]) / 2
    return ordered[math.ceil(place) - 1]


def box_whiskers(values, *, xlabel, unit="", whisker=1.5, sentence=None, xlim=None,
                 size=(8.8, 2.3)):
    """What the parts of a box plot are (the notion of explainers.box_whiskers,
    still a stub there): the values as dots stacked on the axis, and over them
    their box: the quartiles, the median, the whiskers to the last value
    within `whisker` box lengths, a value beyond drawn singly; each part
    named once with its number. sentence: one line of text over the drawing.
    Returns the figure and (low whisker, q1, median, q3, high whisker)."""
    v = np.sort(np.asarray(values, float))
    q1, med, q3 = (_percentile(v, s) for s in (0.25, 0.5, 0.75))
    reach = whisker * (q3 - q1)
    inside = v[(v >= q1 - reach) & (v <= q3 + reach)]
    w_lo, w_hi = float(inside.min()), float(inside.max())
    beyond = v[(v < w_lo) | (v > w_hi)]

    fig, ax = plt.subplots(figsize=size)
    ax.set(xlim=xlim or (v.min() - 0.06 * np.ptp(v), v.max() + 0.06 * np.ptp(v)), ylim=(0, 1),
           xlabel=xlabel)
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.set_yticks([])
    ax.tick_params(axis="x", which="both", top=False)
    # the values: one dot each, equal values stacked
    stacks = Counter(v.tolist())
    step = 0.36 / max(stacks.values())
    xs, ys = zip(*[(x, 0.03 + step * j) for x, k in stacks.items() for j in range(k)])
    ax.plot(xs, ys, "o", ms=2.6, color=ALL, mew=0, alpha=0.9, zorder=3, clip_on=False)
    # the box and its whiskers
    yb, hb = 0.56, 0.085
    line = dict(color=PICK, lw=1.6, zorder=4, solid_capstyle="butt")
    ax.add_patch(Rectangle((q1, yb - hb), q3 - q1, 2 * hb, fc=_tint(PICK, 0.22), ec=PICK, lw=1.6,
                           zorder=4))
    ax.plot([med, med], [yb - hb, yb + hb], **{**line, "lw": 2.4})
    for a, b in ((w_lo, q1), (q3, w_hi)):
        ax.plot([a, b], [yb, yb], **line)
    for x in (w_lo, w_hi):
        ax.plot([x, x], [yb - 0.5 * hb, yb + 0.5 * hb], **line)
    if len(beyond):
        ax.plot(beyond, np.full(len(beyond), yb), "o", ms=4.5, mfc="none", mec=PICK, mew=1.2,
                zorder=4)
    for x, name in ((w_lo, "whisker"), (q1, "quartile"), (med, "median"), (q3, "quartile"),
                    (w_hi, "whisker")):
        ax.text(x, yb + hb + 0.035, f"{name}\n{n(x)} {unit}".rstrip(), color=FG, fontsize=11.5,
                ha="center", va="bottom", linespacing=1.2, zorder=5)
    if sentence:
        ax.text(0.0, 1.03, sentence, transform=ax.transAxes, color=FG2, fontsize=TEXT_PT,
                ha="left", va="bottom")
    return fig, (w_lo, q1, med, q3, w_hi)


def _box_masses():
    """The body masses: box 3550-4750 g, median 4050 g, whiskers 2700 and
    6300 g; over it the course's sentence for a box plot, word for word."""
    sentence = next(t["meaning"] for t in TERMS["terms"] if t["term"] == "box plot") \
        if isinstance(TERMS, dict) else next(t["meaning"] for t in TERMS if t["term"] == "box plot")
    fig, parts = box_whiskers(MASS, xlabel="body mass (g)", unit="g", sentence=sentence,
                              xlim=(2500, 6500))
    w_lo, q1, med, q3, w_hi = parts
    _same([q1, med, q3], "mass_box")
    _same([w_lo, w_hi], "mass_whiskers")
    _same(q3 - q1, "mass_box_width")
    _same([q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)], "mass_fences")
    assert parts == (2700, 3550, 4050, 4750, 6300) and num("mass_beyond_fences") == 0
    ordered = np.sort(MASS)
    _same([_percentile(ordered, s) for s in (0.05, 0.25, 0.5, 0.75, 0.95)], "mass_percentiles")
    style.save(fig, "viz_p08_box_masses")


# ---- slide 35: three species as shares -------------------------------------------------

def _species_bar():
    """One bar of 344 birds cut in three: Adelie 152 (0.44), Chinstrap 68
    (0.20), Gentoo 124 (0.36)."""
    counts = _same(num("species_counts"), "species_counts")
    shares = _same([c / ROWS for c in counts], "species_shares")
    assert counts == [152, 68, 124] == [sum(r) for r in PENGUINS["species_by_island"]["counts"]]
    assert tuple(PENGUINS["species_by_island"]["rows"]) == SPECIES
    assert [n(s, 2) for s in shares] == ["0.44", "0.20", "0.36"]

    fig, ax = style.diagram(FULL_W, 226)
    x0, x1, y, h = 12, FULL_W - 12, 78, 76
    per = (x1 - x0) / ROWS
    _line(ax, [(x0, y - 14), (x0, y - 24), (x1, y - 24), (x1, y - 14)], FG2, 1.2)
    style.dtext(ax, (x0 + x1) / 2, y - 44, f"{ROWS} birds", size=18, kind="bold", ha="center",
                va="center")
    x = x0
    for s, c, share in zip(SPECIES, counts, shares):
        w = c * per
        ax.add_patch(Rectangle((x, y), w, h, fc=COLOUR[s], ec=BG, lw=2 * PT, zorder=3))
        style.dtext(ax, x + w / 2, y + h / 2 - 13, s, size=18, kind="bold", color=BG, ha="center",
                    va="center", zorder=5)
        style.dtext(ax, x + w / 2, y + h / 2 + 13, str(c), size=18, color=BG, ha="center",
                    va="center", zorder=5)
        style.dtext(ax, x + w / 2, y + h + 28, f"{c} ÷ {ROWS}", size=16, color=FG2, ha="center",
                    va="center")
        style.dtext(ax, x + w / 2, y + h + 54, f"= {n(share, 2)}", size=18, kind="bold",
                    ha="center", va="center")
        x += w
    style.save(fig, "viz_p08_species_bar")


# ---- slide 37: one bird at random ------------------------------------------------------

def _one_bird(shown):
    """Birds drawn one at a time from the 344 rows: the share of Adelie among
    the first k, for k up to 10, 100 and 1000, one panel a click; the dashed
    line, drawn with the last panel, is the share of Adelie in the table,
    152 / 344 = 0.442, so the room can guess it first. The first ten
    birds are written under their dots by the first letter of the species."""
    ob = PENGUINS["one_bird"]
    adelie = np.array([c == "A" for c in ob["draws"]])
    k = np.arange(1, len(adelie) + 1)
    share = np.cumsum(adelie) / k
    table = num("species_counts")[0] / ROWS
    assert ob["at"] == [10, 100, 1000] and len(adelie) == 1000 and n(table, 3) == "0.442"
    hits = _same([int(adelie[:m].sum()) for m in ob["at"]], "one_bird_adelie")
    _same([h / m for h, m in zip(hits, ob["at"])], "one_bird_share")

    fig, axes = plt.subplots(1, 3, figsize=FILL_IN, sharey=True, gridspec_kw=dict(wspace=0.09))
    for j, (ax, m, h) in enumerate(zip(axes, ob["at"], hits)):
        ax.set(xlim=(0, m * 1.08), ylim=(0, 1.05), xlabel="birds drawn")
        ax.xaxis.set_major_locator(mticker.MultipleLocator(m / 5))
        ax.xaxis.set_minor_locator(mticker.MultipleLocator(m / 10))
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: n(v)))
        ax.yaxis.set_major_locator(mticker.MultipleLocator(0.2))
        if shown == 3:
            ax.axhline(table, color=DIM, lw=1.4, ls=(0, (5, 4)), zorder=2)
        if j == 0:
            ax.set_ylabel("share of Adelie so far")
        if j >= shown:
            continue
        ax.plot(k[:m], share[:m], color=COLOUR["Adelie"], lw=1.8, zorder=4,
                **(dict(marker="o", ms=6, mew=0) if j == 0 else {}))
        ax.plot([m], [share[m - 1]], "o", ms=7, mew=0, color=COLOUR["Adelie"], zorder=5,
                clip_on=False)
        ax.text(0.5, 1.03, f"{h} Adelie of {n(m)}: {n(h / m, 2 if j < 2 else 3)}",
                transform=ax.transAxes, fontsize=13, ha="center", va="bottom")
        if j == 0:
            name = dict(zip(ob["letters"], ob["order"]))
            for x, c in enumerate(ob["draws"][:m], start=1):
                ax.text(x, 0.06, c, color=COLOUR[name[c]], fontsize=13, ha="center", va="center")
    if shown == 3:
        axes[0].text(10.2, table + 0.02, f"table: {n(table, 3)}", color=FG2, fontsize=TEXT_PT,
                     ha="right", va="bottom")
    style.save(fig, f"viz_p08_one_bird_{shown}")


# ---- slide 48: two tosses --------------------------------------------------------------

def _coin_outcomes():
    """The four outcomes of two tosses, HH, HT, TH, TT, as a square of four
    cells; HH picked out: 1 of 4."""
    assert _same(1 / 4, "coin_two_heads") == 0.25
    fig, ax = style.diagram(SIDE_W, 300)
    x0, y0, w, h = 170, 86, 150, 96
    faces = ("heads", "tails")
    style.dtext(ax, x0 + w, 24, "second toss", size=16, color=FG2, ha="center", va="center")
    style.dtext(ax, x0 - 22, 58, "first toss", size=16, color=FG2, ha="right", va="center")
    for k, face in enumerate(faces):
        style.dtext(ax, x0 + (k + 0.5) * w, 58, face, size=18, kind="bold", ha="center",
                    va="center")
        style.dtext(ax, x0 - 22, y0 + (k + 0.5) * h, face, size=18, kind="bold", ha="right",
                    va="center")
    for r in range(2):
        for c in range(2):
            both = r == 0 and c == 0
            x, y = x0 + c * w, y0 + r * h
            # one cell of four: the mark (style.MARK), not a series colour
            ax.add_patch(Rectangle((x, y), w, h, fc=_tint(style.MARK, 0.30) if both else
                                   _tint(FG, 0.04), ec=style.MARK if both else FG2,
                                   lw=(2.0 if both else 1.0) * PT, zorder=4 if both else 2))
            style.dcode(ax, x + w / 2, y + h / 2 - (12 if both else 0), "HT"[r] + "HT"[c],
                        size=26, bold=True, color=FG, ha="center", va="center", zorder=5)
            if both:
                style.dtext(ax, x + w / 2, y + h / 2 + 22, "1 of 4", size=16, color=FG,
                            ha="center", va="center", zorder=5)
    style.save(fig, "viz_p08_coin_outcomes")


# ---- slides 54 and 58: r ---------------------------------------------------------------

DOT = dict(marker="o", ls="none", ms=4.2, mew=0, alpha=0.8, zorder=3)
LD_LIM = dict(xlim=(30, 62), ylim=(12.4, 22.2))
LD_WIDE = (11.6, 23.6)   # the same with room for the names over and under the points


def _depth_length(ax):
    ax.set(xlabel="bill length (mm)", ylabel="bill depth (mm)", **LD_LIM)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(5))
    ax.yaxis.set_major_locator(mticker.MultipleLocator(2))


def _by_side(ax, x, y, sides, color=ALL, **kw):
    """The points: filled on the same side of both means, open on opposite sides."""
    dot = {**DOT, **kw}
    ax.plot(x[sides == 1], y[sides == 1], color=color, **dot)
    ax.plot(x[sides == -1], y[sides == -1], color=color,
            **{**dot, "mfc": "none", "mew": 0.9, "alpha": 0.75, "ms": dot["ms"] - 0.6})


def _dashes(lo, hi, shift):
    """[lo, hi] cut into dashes of 0.5 with gaps of 0.5, on one grid for every
    line; `shift` 0.5 puts the dashes in the gaps of a line with `shift` 0."""
    out = []
    for a in np.arange(np.floor(lo) - 1, hi + 1) + shift:
        if min(a + 0.5, hi) > max(a, lo):
            out += [max(a, lo), min(a + 0.5, hi), np.nan]
    return np.array(out[:-1])


def _two_means(ax, x, y, color=MEAN, own=False, lw=1.6, shift=0.0):
    """The two mean lines, across the whole plot or, `own`, as far as the points
    reach, dashed: Adelie's and Chinstrap's mean depths, 18.35 and 18.42 mm, all
    but coincide, and with Chinstrap's dashes in Adelie's gaps both lines show."""
    mx, my = x.mean(), y.mean()
    if not own:
        ax.axvline(mx, color=color, lw=lw, zorder=4)
        ax.axhline(my, color=color, lw=lw, zorder=4)
    else:
        v, h = _dashes(y.min() - 0.4, y.max() + 0.4, shift), _dashes(x.min() - 0.8, x.max() + 0.8, shift)
        cut = dict(color=color, lw=lw + 0.3, zorder=4, solid_capstyle="butt")
        ax.plot(np.full(len(v), mx), v, **cut)
        ax.plot(h, np.full(len(h), my), **cut)


def _side_key(ax, sides, r):
    """Over the plot: what a filled and an open point are, their counts, r."""
    same, opposite, _ = _count(sides)
    y = 1.05
    for x, mfc, text in ((0.015, ALL, f"same side: {same}"),
                         (0.36, "none", f"opposite: {opposite}")):
        ax.plot([x], [y], transform=ax.transAxes, marker="o", ls="none", ms=6, mfc=mfc, mec=ALL,
                mew=1, clip_on=False)
        ax.text(x + 0.025, y, text, transform=ax.transAxes, fontsize=TEXT_PT, ha="left",
                va="center_baseline")
    ax.text(1.0, y, f"$r$ = {style.signed(r)}", transform=ax.transAxes, fontsize=13.5, ha="right",
            va="center_baseline")


def _r_two():
    """All 342 birds in one colour, the two mean lines drawn, a point filled on
    the same side of both and open on opposite sides: body mass against flipper
    length, 297 and 45, r = +0.87; bill depth against bill length, 107 and 235,
    r = −0.24."""
    fig, (left, right) = plt.subplots(1, 2, figsize=FILL_IN)
    _by_side(left, FLIPPER, MASS_OF, SIDE_MASS)
    _two_means(left, FLIPPER, MASS_OF)
    left.set(xlabel="flipper length (mm)", ylabel="body mass (g)", xlim=(168, 235),
             ylim=(2400, 6600))
    left.xaxis.set_major_locator(mticker.MultipleLocator(10))
    _side_key(left, SIDE_MASS, R_MASS)
    _by_side(right, LENGTH, DEPTH, SIDE_DEPTH)
    _two_means(right, LENGTH, DEPTH)
    _depth_length(right)
    _side_key(right, SIDE_DEPTH, R_DEPTH)
    style.save(fig, "viz_p08_r_two")


SHAPE = dict(zip(SPECIES, ("o", "^", "s")))
NAME_AT = {"Adelie": (30.6, 23.3, "left"), "Chinstrap": (61.4, 23.3, "right"),
           "Gentoo": (61.4, 13.9, "right")}


def _depth_length_fig(state):
    """Bill depth against bill length in three states on the same axes. "all":
    the 342 birds in one colour with their two mean lines, 107 on the same side
    of both and 235 on opposite sides, r = −0.24. "species": each species in its
    colour and shape about its own two means. "means": the three pairs of means,
    and the step from Adelie to Gentoo, 8.7 mm longer and 3.4 mm shallower."""
    fig, ax = plt.subplots(figsize=FILL_2)
    _depth_length(ax)
    ax.set_ylim(LD_WIDE)
    if state == "all":
        _by_side(ax, LENGTH, DEPTH, SIDE_DEPTH)
        _two_means(ax, LENGTH, DEPTH)
        same, opposite, _ = _count(SIDE_DEPTH)
        for y, text in ((23.3, f"all {N_BIRDS} birds: $r$ = {style.signed(R_DEPTH)}"),
                        (22.2, f"{same} same side, {opposite} opposite")):
            ax.text(61.4, y, text, fontsize=13, ha="right", va="top")
        ax.text(B_MEAN + 0.25, 11.75, f"mean {n(B_MEAN, 2)} mm", color=MEAN, fontsize=TEXT_PT,
                ha="left", va="bottom")
        ax.text(52.7, DEPTH.mean() + 0.1, f"mean {n(DEPTH.mean(), 2)} mm", color=MEAN,
                fontsize=TEXT_PT, ha="left", va="bottom")
        style.save(fig, "viz_p08_depth_length_all")
        return
    for s, r, side, mean in zip(SPECIES, R_BY, SIDE_BY, MEANS_BY):
        sel = OF == s
        x, y = LENGTH[sel], DEPTH[sel]
        tx, ty, ha = NAME_AT[s]
        if state == "species":
            _by_side(ax, x, y, side, COLOUR[s], marker=SHAPE[s])
            _two_means(ax, x, y, color=COLOUR[s], own=True, shift=0.5 * (s == "Chinstrap"))
            same, opposite, _ = _count(side)
            lines = (f"{s}: $r$ = {style.signed(r)}", f"{same} same side, {opposite} opposite")
        else:
            ax.plot(x, y, color=COLOUR[s], **{**DOT, "marker": SHAPE[s], "alpha": 0.28})
            ax.plot(*mean, color=COLOUR[s], marker=SHAPE[s], ms=13, mec=FG, mew=1.6, zorder=7)
            lines = (f"{s}: means", f"{n(mean[0], 2)} and {n(mean[1], 2)} mm")
        ax.text(tx, ty, lines[0], color=COLOUR[s], fontsize=13.5, ha=ha, va="top")
        ax.text(tx, ty - 1.1, lines[1], color=FG, fontsize=TEXT_PT, ha=ha, va="top")
    if state == "means":
        (xa, ya), (xg, yg) = MEANS_BY[0], MEANS_BY[2]
        ax.plot([xa, xa, xg], [ya, yg, yg], color=FG, lw=1.4, ls=(0, (4, 3)), zorder=6)
        halo = dict(fontsize=TEXT_PT, color=FG, zorder=8,
                    path_effects=[pe.withStroke(linewidth=3, foreground=BG)])
        ax.text(xa - 0.4, (ya + yg) / 2, f"{n(-SHIFT[1], 1)} mm\nshallower", ha="right",
                va="center", linespacing=1.2, **halo)
        ax.text((xa + xg) / 2 - 0.6, yg - 0.15, f"{n(SHIFT[0], 1)} mm longer", ha="center",
                va="top", **halo)
    style.save(fig, f"viz_p08_depth_length_{state}")


# ---- slide 60: the answer --------------------------------------------------------------

def _flipper_species():
    """The stacked histogram of slide 4 with the band from mean − s to
    mean + s, 186.9 to 215.0 mm: 215 of 342 birds."""
    fig, ax = plt.subplots(figsize=SIDE_IN)
    _stacked(ax, numbers=False, fontsize=11, borderaxespad=0.4)
    for text in ax.get_legend().get_texts():      # the table beside the figure has the counts
        text.set_text(text.get_text().split(",")[0])
    _band(ax, *F_BAND, 71, "mean − $s$ to mean + $s$", f"{F_IN} of {N_BIRDS} birds")
    _mean_line(ax, F_MEAN, 63)
    _hist_axes(ax, F_START, F_WIDTH, 13, (0, 82), "flipper length (mm)", "5 mm", 10)
    style.save(fig, "viz_p08_flipper_species")


FIGURES = {
    "viz_p08_flipper_mean": lambda: _flipper_hist("mean"),
    "viz_p08_flipper_hist": lambda: _flipper_hist("bars"),
    "viz_p08_flipper_hist_species": lambda: _flipper_hist("species"),
    "viz_p08_measures": _measures,
    "viz_p08_dq_chain": _dq_chain,
    "viz_p08_four_bills": lambda: _four_bills(False),
    "viz_p08_four_bills_mean": lambda: _four_bills(True),
    "viz_p08_mean_square": _mean_square,
    "viz_p08_bill_hist_sd": _bill_hist_sd,
    "viz_p08_box_masses": _box_masses,
    "viz_p08_species_bar": _species_bar,
    "viz_p08_one_bird_1": lambda: _one_bird(1),
    "viz_p08_one_bird_2": lambda: _one_bird(2),
    "viz_p08_one_bird_3": lambda: _one_bird(3),
    "viz_p08_coin_outcomes": _coin_outcomes,
    "viz_p08_r_two": _r_two,
    "viz_p08_depth_length_all": lambda: _depth_length_fig("all"),
    "viz_p08_depth_length_species": lambda: _depth_length_fig("species"),
    "viz_p08_depth_length_means": lambda: _depth_length_fig("means"),
    "viz_p08_flipper_species": _flipper_species,
}
