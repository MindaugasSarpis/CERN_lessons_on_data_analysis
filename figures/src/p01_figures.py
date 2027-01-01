"""Static figures of P1, "Information and Data" (course 2027).

Family p01: public/figures/viz_p01_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p01

Every number comes from lectures/content/data2027/: the daily maxima of
July 2025 at the Vilnius station as the file holds them, in tenths of °C
(p01_july2025.json), and the week's numbers recomputed by its data script
(p1.json). Each number drawn is computed here and compared with p1.json; a
difference stops the build (_same).

The slide of each figure (numbered as the deck): course_path 5, switch 7,
patterns_1 to patterns_3 8 (one per click), new_place_decimal and
new_place_binary 11 (the second on a click), place_values 12, share_days 29,
mean_four 30, next_piece 39, blank_days_170 and blank_days_282 51 (two states
of one slide), two_masses 54. doublings_31 and doublings_51041 are on no
slide since the demo Doublings took their place.

Colours, the same role in every figure of the week: a bulb that is on, a
day with a value and a measured bar in the accent (C1); a mean as a line in
coral (C2); a day without a value as an outline. --warn and --ok mark "too
few" and "enough" on the strips of doublings, nothing else.
"""
import json

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p1.json").read_text())["numbers"]
JULY = json.loads((DATA / "p01_july2025.json").read_text())
DECKS = json.loads((style.ROOT / "lectures" / "content" / "decks.json").read_text())["decks"]

TMAX = [e["tmax"] for e in JULY["entries"]]           # 31 values, None = blank
DAYS = [e["day"] for e in JULY["entries"]]
BLANK = [d for d, v in zip(DAYS, TMAX) if v is None]
MEASURED = [v for v in TMAX if v is not None]

BESIDE = (6.2, 3.1)     # the wide column of a grid-side above a caption (slides 30, 51)
T_LABEL = "TMAX (tenths of °C)"
PANEL = style._over("rgba(255, 255, 255, 0.03)", style.BG)


def num(key):
    return NUM[key]["value"]


def _same(computed, key, pick=None):
    """Stop if a number drawn here is not the number of p1.json."""
    stored = num(key) if pick is None else pick(num(key))
    if computed != stored:
        raise AssertionError(f"p01_figures: {key} is {stored} in p1.json, computed {computed}")
    return computed


def _check_july():
    assert len(TMAX) == JULY["days"] == 31 and DAYS == list(range(1, 32))
    _same(TMAX, "vilnius.july2025.tmax_list")
    _same(BLANK, "vilnius.july2025.blank_days")
    _same(len(MEASURED), "vilnius.july2025.tmax_days")
    _same(sum(MEASURED), "vilnius.july2025.tmax_sum")


# ---- bulbs ----------------------------------------------------------------------------

def bulb(ax, cx, cy, r, on, *, rays=False):
    """A light bulb centred at (cx, cy), glass of radius r, its cap below:
    lit in the accent (1), or an empty outline (0)."""
    lw = max(1.2, r / 14) * style.PX_PT
    cap = style.C1 if on else style.DIM
    ax.add_patch(Rectangle((cx - 0.42 * r, cy + 0.80 * r), 0.84 * r, 0.62 * r,
                           fc=style._tint(cap, 0.55 if on else 0.35), ec=cap, lw=lw, zorder=2))
    ax.add_patch(Circle((cx, cy), r, fc=style.C1 if on else PANEL, ec=cap, lw=lw, zorder=3))
    if rays and on:
        for angle in np.deg2rad([200, 235, 270, 305, 340]):
            ax.plot([cx + 1.25 * r * np.cos(angle), cx + 1.6 * r * np.cos(angle)],
                    [cy + 1.25 * r * np.sin(angle), cy + 1.6 * r * np.sin(angle)],
                    color=style.C1, lw=2.2 * lw, solid_capstyle="round", zorder=2)


def bulbs(ax, x, cy, pattern, *, r=11, pitch=30):
    """A row of bulbs for a pattern of 0 and 1, the first at x; returns the
    x of the row's middle."""
    for k, bit in enumerate(pattern):
        bulb(ax, x + k * pitch, cy, r, bit == "1")
    return x + (len(pattern) - 1) * pitch / 2


# ---- slide 5 --------------------------------------------------------------------------

WEEKS = [  # the fourteen titles of the design's section 1, their short forms
    "Information and Data", "Inside a Computer", "The Command Line",
    "Python and Environments", "Git and GitHub",
    "Data Visualisation", "Describing Data and Probability", "Uncertainty of a Measurement",
    "Fitting by Gradient Descent", "A Signal on a Background",
    "Reproducible Workflows and Tests", "Algorithms and Data Structures",
    "From a Laptop to the Grid", "Machine Learning"]
GROUPS = (("Tools", range(1, 6)), ("Data and statistics", range(6, 11)),
          ("Workflows, scale and models", range(11, 15)))
AIMS = ("tool-agnosticism", "reproducibility", "automation", "efficient work with data and files")


def _width(fig, ax, artist):
    """The width of a text in slide pixels."""
    box = artist.get_window_extent(fig.canvas.get_renderer())
    return box.width / fig.dpi / style.PX


def _course_path():
    """The fourteen weeks in three groups, the two weeks of presentations,
    and the project with the four aims it is judged on."""
    for deck in DECKS:           # the titles of the manifest begin with these short forms
        if deck.get("edition") == 2027:
            week = int(deck["slug"].split("-")[0])
            assert deck["title"].startswith(WEEKS[week - 1]), f"decks.json: week {week} is {deck['title']}"
    assert [w for _, weeks in GROUPS for w in weeks] == list(range(1, 15))
    W, H = 846, 338
    fig, ax = style.diagram(W, H)
    row, top, head, size = 27, 6, 36, 14.5
    # each column as wide as its longest title needs
    probe = [style.dtext(ax, 0, 0, t, size=size) for t in WEEKS]
    widths = [_width(fig, ax, p) for p in probe]
    for p in probe:
        p.remove()
    cols = [max(widths[w - 1] for w in weeks) + 44 for _, weeks in GROUPS]
    gap = (W - 2 - sum(cols)) / 2
    assert gap >= 12, f"course_path: the three columns leave a gap of {gap:.1f} px"
    bottom = top + head + 4 * row + 8 + 10 + 2 * row + 8   # the last group, the two weeks under it
    x = 1
    for (name, weeks), w in zip(GROUPS, cols):
        h = head + len(weeks) * row + 8
        style.dbox(ax, x, top, w, h)
        style.dtext(ax, x + 12, top + 24, name, size=15, kind="bold", color=style.C1)
        for k, week in enumerate(weeks):
            y = top + head + k * row + 17
            first = week == 1
            style.dcode(ax, x + 26, y, str(week), size=13.5, ha="right",
                        color=style.C1 if first else style.FG2, bold=first)
            style.dtext(ax, x + 34, y, WEEKS[week - 1], size=size,
                        kind="bold" if first else "sans")
        last_x, last_w, last_h = x, w, h
        x += w + gap
    # the two weeks of presentations, under the last group
    y0 = top + last_h + 10
    style.dbox(ax, last_x, y0, last_w, bottom - y0)
    for k, week in enumerate((15, 16)):
        y = y0 + (bottom - y0) / 2 + (k - 0.5) * row + 5
        style.dcode(ax, last_x + 26, y, str(week), size=13.5, ha="right", color=style.FG2)
        style.dtext(ax, last_x + 34, y, "Presentations", size=size)
    # the project
    py = bottom + 24
    style.darrow(ax, (last_x + last_w / 2, bottom + 3), (last_x + last_w / 2, py - 3))
    style.dbox(ax, 1, py, W - 2, 40, "The project: the whole grade", tone=style.ACCENT)
    labels = [style.dtext(ax, 0, py + 64, a, size=15, color=style.FG2) for a in AIMS]
    used = [_width(fig, ax, t) for t in labels]
    space = (W - sum(used)) / (len(AIMS) + 1)
    assert space >= 16
    x = space
    for t, w in zip(labels, used):
        t.set_x(x)
        x += w + space
    style.save(fig, "viz_p01_course_path")


# ---- slides 7 and 8 -------------------------------------------------------------------

def _switch():
    """One switch, two states: off is written 0, on is written 1."""
    fig, ax = style.diagram(846, 340)
    for cx, on, word, digit in ((250, False, "off", "0"), (596, True, "on", "1")):
        bulb(ax, cx, 96, 52, on, rays=True)
        # the switch under the bulb: two contacts and a lever, open or closed
        y = 222
        colour = style.C1 if on else style.DIM
        ax.plot([cx - 96, cx - 34], [y, y], color=colour, lw=2.4 * style.PX_PT)
        ax.plot([cx + 34, cx + 96], [y, y], color=colour, lw=2.4 * style.PX_PT)
        end = (cx + 34, y) if on else (cx + 24, y - 34)
        ax.plot([cx - 34, end[0]], [y, end[1]], color=colour, lw=3.4 * style.PX_PT,
                solid_capstyle="round")
        for px in (cx - 34, cx + 34):
            ax.add_patch(Circle((px, y), 5, fc=style.BG, ec=colour, lw=2 * style.PX_PT, zorder=4))
        style.dtext(ax, cx - 14, 296, word, size=22, ha="right", va="center", color=style.FG2)
        style.dcode(ax, cx + 14, 296, digit, size=40, bold=True, ha="left", va="center",
                    color=style.C1 if on else style.FG)
    style.save(fig, "viz_p01_switch")


def _patterns(n):
    """Every pattern of n bulbs with its digits under it; with three bulbs,
    the four patterns of two bulbs twice: the third bulb off, then on."""
    patterns = [format(k, f"0{n}b") for k in range(2 ** n)]
    assert len(patterns) == 2 ** n == len(set(patterns))
    fig, ax = style.diagram(270, 338)
    style.dtext(ax, 14, 26, f"{n} bulb{'s' if n > 1 else ''}:", size=16, color=style.FG2)
    style.dtext(ax, 14 + (64 if n == 1 else 72), 26, f"{len(patterns)} patterns", size=16,
                kind="bold")
    pitch, r, rows = 30, 11, 4
    columns = [patterns[k:k + rows] for k in range(0, len(patterns), rows)]
    centres = [135] if len(columns) == 1 else [72, 198]
    for column, cx in zip(columns, centres):
        for k, pattern in enumerate(column):
            cy = 66 + 72 * k
            bulbs(ax, cx - (n - 1) * pitch / 2, cy, pattern, r=r, pitch=pitch)
            for j, bit in enumerate(pattern):
                style.dcode(ax, cx - (n - 1) * pitch / 2 + j * pitch, cy + 38, bit, size=16,
                            ha="center", color=style.C1 if bit == "1" else style.FG2)
    style.save(fig, f"viz_p01_patterns_{n}")


# ---- slide 11 -------------------------------------------------------------------------

def _new_place(name, heads, rows, digits_x, notes):
    """Counting up in one number system, a number a row: heads are the worths
    of the places (left to right), rows the digits (None: a gap of the list).
    notes: {row: (first line, second line)} at the rows where the patterns have
    run out and a new place opens; a rule is drawn above each such row."""
    fig, ax = style.diagram(415, 338)
    top, step = 44, 32
    n, right = len(heads), digits_x + (len(heads) - 1) * 30
    for j, value in enumerate(heads):
        style.dtext(ax, digits_x + 30 * j, 17, str(value), size=14.5, ha="center", color=style.FG2)
    ax.plot([digits_x - 18, right + 16], [25, 25], color=style.DIM, lw=1.0 * style.PX_PT)
    for i, row in enumerate(rows):
        y = top + i * step
        if row is None:
            for d in (-6, 0, 6):
                ax.add_patch(Circle((right, y + d), 1.6, fc=style.FG2, ec="none"))
            continue
        new = i in notes
        if new:
            ax.plot([digits_x - 18, 400], [y - step / 2] * 2, color=style.DIM, lw=1.0 * style.PX_PT,
                    ls=(0, (4, 3)))
        for j, digit in enumerate(row):
            x = right - 30 * (len(row) - 1 - j)
            if name.endswith("binary"):
                bulb(ax, x, y - 2, 11, digit == "1")
            style.dcode(ax, x, y - 3 if name.endswith("binary") else y, digit, size=15,
                        bold=new and j == 0, ha="center", va="center_baseline",
                        color=(style.BG if digit == "1" else style.FG) if name.endswith("binary")
                        else style.C1 if new and j == 0 else style.FG)
        if new:
            first, second = notes[i]
            style.dtext(ax, right + 34, y + 5, first, size=15, color=style.FG2)
            style.dtext(ax, right + 34, y + 25, second, size=15.5, kind="bold", color=style.C1)
    return fig, ax, top, step


def _new_place_decimal():
    """0 to 9, then 10; 99, then 100: the new place is worth as many numbers
    as the places to its right have written."""
    assert num("bits.new_place_at")["decimal"] == [10, 100]
    rows = [list("0"), list("1"), None, list("9"), list("10"), list("11"), None, list("99"), list("100")]
    fig, *_ = _new_place("decimal", (100, 10, 1), rows, 66,
                         {4: ("10 numbers written:", "a place worth 10"),
                          8: ("100 numbers written:", "a place worth 100")})
    style.save(fig, "viz_p01_new_place_decimal")


def _new_place_binary():
    """0 to 8 as bulbs: after 2, 4 and 8 patterns a new bulb, worth 2, 4, 8."""
    patterns = _same([format(k, "b") for k in range(9)], "bits.count_0_to_8")
    at = num("bits.new_place_at")["binary"]
    assert at == [k for k in range(2, 9) if len(patterns[k]) > len(patterns[k - 1])]
    fig, ax, top, step = _new_place(
        "binary", (8, 4, 2, 1), [list(p) for p in patterns], 76,
        {k: (f"{k} patterns used:", f"a bulb worth {k}") for k in at})
    for k in range(9):
        style.dcode(ax, 30, top + k * step - 2, str(k), size=15, ha="center", va="center_baseline",
                    color=style.FG)
    style.save(fig, "viz_p01_new_place_binary")


# ---- slide 12 -------------------------------------------------------------------------

def _place_values():
    """The eight places of a byte, 128 to 1, and two patterns read by them:
    00000101 = 4 + 1 = 5 and 01000001 = 64 + 1 = 65."""
    places = _same([2 ** k for k in range(7, -1, -1)], "bits.place_values")
    rows = (_same(format(5, "08b"), "bits.byte_5"), _same(format(65, "08b"), "bits.byte_65"))
    fig, ax = style.diagram(554, 282)
    x0, pitch = 34, 56
    for k, value in enumerate(places):
        style.dbox(ax, x0 + k * pitch - 24, 12, 48, 42, str(value), mono=True, size=16)
    for pattern, cy in zip(rows, (112, 208)):
        on = []
        for k, bit in enumerate(pattern):
            cx = x0 + k * pitch
            bulb(ax, cx, cy, 14, bit == "1")
            style.dcode(ax, cx, cy + 46, bit, size=16, ha="center",
                        color=style.C1 if bit == "1" else style.FG2)
            if bit == "1":
                on.append(places[k])
        assert sum(on) == int(pattern, 2)
        style.dtext(ax, x0 + 7 * pitch + 34, cy - 6, " + ".join(str(v) for v in on), size=16,
                    color=style.C1)
        style.dtext(ax, x0 + 7 * pitch + 34, cy + 22, f"= {sum(on)}", size=20, kind="bold")
    style.save(fig, "viz_p01_place_values")


# ---- on no slide ----------------------------------------------------------------------

def _doublings(name, powers_key, needed_key, things, tail):
    """A strip of doublings with the count marked between the power that is
    too few and the power that is enough."""
    need = num(needed_key)
    count, bits = need["count"], need["bits"]
    powers = num(powers_key)
    ks = [p.bit_length() - 1 for p in powers]
    assert powers == [2 ** k for k in ks] and ks == list(range(ks[0], ks[-1] + 1))
    assert 2 ** (bits - 1) < count <= 2 ** bits
    assert (need["too_few"], need["enough"]) == (2 ** (bits - 1), 2 ** bits) == tuple(powers[-2:])
    group4 = max(powers) >= 10_000          # one row of labels, one style
    fig, ax = style.diagram(846, 168)
    pitch, w, x0 = 93, 80, 6
    for j, (k, p) in enumerate(zip(ks, powers)):
        x = x0 + j * pitch
        tone = style.WARN if p == need["too_few"] else style.OK if p == need["enough"] else None
        style.dbox(ax, x, 34, w, 40, style.thousands(p, group4=group4), tone=tone, mono=True,
                   size=16)
        style.dtext(ax, x + w / 2 - 3 - (4 if k > 9 else 0), 24, "2", size=15,
                           color=style.FG2, ha="center")
        style.dtext(ax, x + w / 2 + 3 - (4 if k > 9 else 0), 17, str(k), size=11.5,
                    color=style.FG2, ha="left")
        if j:
            style.darrow(ax, (x - pitch + w + 2, 54), (x - 2, 54), tone=style.DIM, lw=1.2, head=6)
    # the count, between the last two boxes
    gx = x0 + (len(powers) - 1) * pitch - (pitch - w) / 2
    ax.plot([gx, gx], [28, 100], color=style.C1, lw=1.8 * style.PX_PT)
    counted = f"{style.thousands(count, group4=True)} {things}"
    style.dtext(ax, gx, 118, counted, size=16, kind="bold", color=style.C1, ha="center")
    for p, word, tone in ((need["too_few"], "too few", style.WARN),
                          (need["enough"], "enough", style.OK)):
        style.dtext(ax, x0 + powers.index(p) * pitch + w / 2, 93, word, size=15, color=tone,
                    ha="center")
    style.dtext(ax, x0, 154,
                f"{counted}: {style.thousands(need['too_few'], group4=group4)} is too few, "
                f"{style.thousands(need['enough'], group4=group4)} is enough. {bits} bits{tail}.",
                size=16)
    style.save(fig, name)


def _doublings_31():
    _same(31, "vilnius.july2025.rows")
    _doublings("viz_p01_doublings_31", "bits.powers_1_to_5", "bits.needed_31", "days", "")


def _doublings_51041():
    _same(num("bits.needed_51041")["count"], "vilnius.rows")
    _doublings("viz_p01_doublings_51041", "bits.powers_8_to_16", "bits.needed_51041", "rows",
               ", two bytes")


# ---- slide 29 -------------------------------------------------------------------------

def _share_days():
    """The 31 days of July 2025 in order, seven to a row: 26 with a maximum
    filled, the five blank days (3, 9, 10, 14, 30) empty."""
    _check_july()
    share = _same(round(len(MEASURED) / len(TMAX), 2), "vilnius.july2025.share_days_measured_slide")
    assert share == 0.84
    fig, ax = style.diagram(554, 262)
    pitch, side, x0, y0 = 50, 42, 8, 8
    for day, value in zip(DAYS, TMAX):
        r, c = divmod(day - 1, 7)
        x, y = x0 + c * pitch, y0 + r * pitch
        full = value is not None
        ax.add_patch(Rectangle((x, y), side, side, fc=style.C1 if full else "none",
                               ec=style.C1 if full else style.FG2, lw=1.3 * style.PX_PT,
                               ls="-" if full else (0, (3, 2.5))))
        style.dcode(ax, x + side / 2, y + side / 2, str(day), size=15, bold=full, ha="center",
                    va="center_baseline", color=style.BG if full else style.FG)
    lx = x0 + 7 * pitch + 14
    ax.add_patch(Rectangle((lx, 26), 22, 22, fc=style.C1, ec=style.C1, lw=1.3 * style.PX_PT))
    style.dtext(ax, lx + 32, 37, f"{len(MEASURED)} days", size=17, kind="bold", va="center")
    style.dtext(ax, lx, 72, "with a maximum", size=15, color=style.FG2)
    ax.add_patch(Rectangle((lx, 112), 22, 22, fc="none", ec=style.FG2, lw=1.3 * style.PX_PT,
                           ls=(0, (3, 2.5))))
    style.dtext(ax, lx + 32, 123, f"{len(BLANK)} days", size=17, kind="bold", va="center")
    style.dtext(ax, lx, 158, "blank", size=15, color=style.FG2)
    style.dtext(ax, lx, 232, f"{len(TMAX)} days", size=17, kind="bold")
    style.dtext(ax, lx, 253, "July 2025", size=15, color=style.FG2)
    style.save(fig, "viz_p01_share_days")


# ---- slides 30 and 51 -----------------------------------------------------------------

def _mean_four():
    """1 to 5 July 2025 as bars with the file's values, day 3 without a bar;
    the level 234.75, the mean of the four."""
    _check_july()
    five = _same(TMAX[:5], "vilnius.july2025.first5_tmax")
    values = [v for v in five if v is not None]
    total = _same(sum(values), "vilnius.july2025.first5_sum")
    mean = _same(total / len(values), "vilnius.july2025.first5_mean_tenths")
    fig, ax = plt.subplots(figsize=BESIDE)
    for day, value in zip(DAYS[:5], five):
        if value is None:
            ax.text(day, 9, "blank", color=style.FG2, fontsize=12, ha="center", va="bottom")
            continue
        ax.bar(day, value, width=0.62, color=style.C1, zorder=2)
        ax.text(day, value - 9, f"{value}", color=style.BG, fontsize=13, ha="center", va="top",
                zorder=3)
    ax.plot([0.45, 5.55], [mean, mean], color=style.C2, lw=2.0, zorder=4)
    ax.text(5.42, mean + 7, f"mean of the four: {mean:.2f}", color=style.C2, fontsize=12.5,
            ha="right", va="bottom")
    ax.set(xlabel="day of July 2025", ylabel=T_LABEL, xlim=(0.45, 5.55), ylim=(0, 310))
    ax.set_xticks(DAYS[:5])
    style.save(fig, "viz_p01_mean_four")


def _blank_days(key, name):
    """The 26 measured maxima of July 2025 and the five blank days as
    outlined bars at one value; the mean of the 31 days that follows."""
    _check_july()
    case = num(key)
    fill = case["value_tenths"]
    assert fill in (min(MEASURED), max(MEASURED))
    total = sum(MEASURED) + len(BLANK) * fill
    assert total == case["sum"]
    mean = total / len(TMAX)
    assert round(mean, 2) == case["mean_tenths"] and round(mean, 1) == case["mean_tenths_slide"]
    measured = _same(round(sum(MEASURED) / len(MEASURED), 1), "vilnius.july2025.mean_tenths_26_slide")
    fig, ax = plt.subplots(figsize=BESIDE)
    days = np.array(DAYS)
    has = np.array([v is not None for v in TMAX])
    ax.bar(days[has], MEASURED, width=0.72, color=style.C1, zorder=2)
    ax.bar(days[~has], [fill] * len(BLANK), width=0.72, fc="none", ec=style.FG, lw=1.3, zorder=2)
    ax.text(BLANK[0], fill + 5, f"{fill}", color=style.FG, fontsize=12, ha="center", va="bottom")
    ax.plot([0.2, 31.8], [measured, measured], color=style.FG, lw=1.1, ls=(0, (4, 3)), zorder=4,
            label=f"26 measured days: {measured:.1f}")
    ax.plot([0.2, 31.8], [mean, mean], color=style.C2, lw=2.0, zorder=5,
            label=f"31 days, five at {fill}: {mean:.1f}")
    ax.legend(loc="upper center", ncols=2, fontsize=11.5, handlelength=1.6, columnspacing=1.6,
              borderaxespad=0.3)
    ax.set(xlabel="day of July 2025", ylabel=T_LABEL, xlim=(0.2, 31.8), ylim=(0, 372))
    ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    style.save(fig, name)


# ---- slide 39 -------------------------------------------------------------------------

def _next_piece():
    """A language model continues a text: the prompt goes in, a likely next
    piece comes out, it is added to the text, and the model is asked again."""
    prompt, first, second = "The capital of Lithuania is", "Vilnius", "."
    fig, ax = style.diagram(846, 332)
    char = 15 * 0.612                       # the advance of Space Mono at 15 px
    tx, tw, mx, mw, nx, nw = 8, 396, 464, 176, 700, 138
    rows = ((52, prompt, None, first), (204, prompt, first, second))
    style.dtext(ax, tx, 36, "the prompt: the text it is given", size=15, color=style.FG2)
    style.dtext(ax, nx, 36, "a likely next piece", size=15, color=style.FG2)
    for y, text, added, piece in rows:
        style.dbox(ax, tx, y, tw, 56)
        style.dcode(ax, tx + 18, y + 28, text, size=15, va="center")
        if added:
            style.dcode(ax, tx + 18 + char * (len(text) + 1), y + 28, added, size=15, bold=True,
                        va="center", color=style.C1)
        style.dbox(ax, mx, y, mw, 56, "language model", tone=style.ACCENT)
        style.dbox(ax, nx, y, nw, 56)
        style.dcode(ax, nx + nw / 2, y + 28, piece, size=15, bold=True, ha="center", va="center",
                    color=style.C1)
        style.darrow(ax, (tx + tw + 6, y + 28), (mx - 6, y + 28))
        style.darrow(ax, (mx + mw + 6, y + 28), (nx - 6, y + 28))
    # the piece joins the text: down from the first piece, across, into the second text
    (y1, *_), (y2, *_) = rows
    px, mid, ty = nx + nw / 2, 156, tx + tw / 2
    ax.plot([px, px, ty], [y1 + 62, mid, mid], color=style.C1, lw=1.6 * style.PX_PT,
            solid_joinstyle="round", solid_capstyle="round")
    style.darrow(ax, (ty, mid), (ty, y2 - 6))
    style.dtext(ax, (px + ty) / 2, mid - 10, "added to the text", size=15, ha="center")
    # and again
    ax.plot([px, px], [y2 + 62, 304], color=style.C1, lw=1.6 * style.PX_PT, ls=(0, (4, 3)))
    style.darrow(ax, (px, 304), (ty + 88, 304), dashed=True)
    style.dtext(ax, ty + 76, 304, "and again, one piece at a time", size=15, ha="right",
                va="center")
    style.save(fig, "viz_p01_next_piece")


# ---- slide 54 -------------------------------------------------------------------------

def _two_masses():
    """The Higgs boson's mass from ATLAS and from CMS, July 2012: each paper's
    number as a mark, and the two parts of its uncertainty as two bars, side
    by side; nothing is combined."""
    rows = []
    for exp, y in (("atlas", 3.0), ("cms", 1.0)):
        m = num(f"higgs.{exp}")
        for part, dy in (("stat", 0.30), ("syst", -0.30)):
            d = m[part]
            assert round(m["mass"] - d["each_way"], 1) == d["low"]
            assert round(m["mass"] + d["each_way"], 1) == d["high"]
        rows.append((exp.upper(), y, m))
    apart = num("higgs.marks_apart")
    assert round(rows[0][2]["mass"] - rows[1][2]["mass"], 1) == apart
    fig, (ax, side) = plt.subplots(1, 2, figsize=(9.4, 3.75), sharey=True, width_ratios=(1.4, 1))
    side.axis("off")
    for name, y, m in rows:
        for part, dy, colour, why in (("stat", 0.30, style.C1, "from the number of collisions"),
                                      ("syst", -0.30, style.C4, "from the method")):
            d = m[part]
            ax.errorbar([m["mass"]], [y + dy], xerr=[[d["each_way"]]] * 2, fmt="o", color=colour,
                        ms=7, lw=2.4, capsize=6, capthick=2.0, zorder=3)
            side.text(0.0, y + dy, f"{d['each_way']} GeV each way, {why}", color=colour, fontsize=13,
                      va="center", ha="left")
        ax.text(m["mass"], y + 0.60, f"{m['mass']}", color=style.FG, fontsize=14, ha="center", va="bottom")
    a, c = (m["mass"] for _, _, m in rows)
    ax.plot([a, a], [1.92, 2.62], color=style.FG2, lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.annotate("", (a, 2.02), (c, 2.02), arrowprops=dict(arrowstyle="<->", color=style.FG2, lw=1.2))
    ax.text((a + c) / 2, 2.08, f"{apart} GeV", color=style.FG, fontsize=13, ha="center", va="bottom")
    ax.set(xlim=(124.5, 126.8), ylim=(0.35, 4.05), xlabel="mass of the Higgs boson (GeV)")
    ax.set_yticks([y for _, y, _ in rows], [name for name, _, _ in rows], fontsize=14)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([124.5, 125, 125.5, 126, 126.5])
    side.set_xlim(0, 1)
    style.save(fig, "viz_p01_two_masses")


def _two_peaks():
    """Slide 24: the counts LHCb published in 2019, the two peaks at 4440 and
    4457 MeV named. The slide's canvas, its lower part free for the number."""
    d = json.loads((DATA / "p01_pentaquark_counts.json").read_text())
    counts = np.array(d["counts"])
    edges = np.arange(d["low"], d["high"] + d["bin"], d["bin"])
    assert len(edges) == len(counts) + 1 and counts.sum() == 27292      # the candidates named in the note
    fig = plt.figure(figsize=(980 / 90, 551 / 90))
    ax = fig.add_axes((0.10, 0.42, 0.85, 0.52))
    ax.stairs(counts, edges, fill=True, color=style.C1, alpha=0.45, lw=0)
    ax.stairs(counts, edges, color=style.C1, lw=1.4)
    for mass, ha, dx in ((4440, "right", -3), (4457, "left", 3)):
        ax.plot([mass, mass], [302, 335], color=style.FG, lw=1.4)
        ax.text(mass + dx, 322, f"{mass} MeV", color=style.FG, fontsize=17, ha=ha, va="center")
    ax.set(xlim=(4340, 4560), ylim=(0, 350), xlabel="mass of the J/ψ and the proton (MeV)", ylabel="candidates per 2 MeV")
    style.save(fig, "viz_p01_two_peaks", tight=False, opaque=True)


FIGURES = {
    "viz_p01_course_path": _course_path,
    "viz_p01_two_peaks": _two_peaks,
    "viz_p01_switch": _switch,
    "viz_p01_patterns_1": lambda: _patterns(1),
    "viz_p01_patterns_2": lambda: _patterns(2),
    "viz_p01_patterns_3": lambda: _patterns(3),
    "viz_p01_new_place_decimal": _new_place_decimal,
    "viz_p01_new_place_binary": _new_place_binary,
    "viz_p01_place_values": _place_values,
    "viz_p01_doublings_31": _doublings_31,
    "viz_p01_doublings_51041": _doublings_51041,
    "viz_p01_share_days": _share_days,
    "viz_p01_mean_four": _mean_four,
    "viz_p01_next_piece": _next_piece,
    "viz_p01_blank_days_170": lambda: _blank_days("vilnius.july2025.blanks_at_min_170",
                                                  "viz_p01_blank_days_170"),
    "viz_p01_blank_days_282": lambda: _blank_days("vilnius.july2025.blanks_at_max_282",
                                                  "viz_p01_blank_days_282"),
    "viz_p01_two_masses": _two_masses,
}
