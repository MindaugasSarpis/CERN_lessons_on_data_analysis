"""Static figures of P6, "Algorithms and Data Structures" (course 2027).

Family p06: public/figures/viz_p06_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p06

Every number comes from lectures/content/data2027/: the week's numbers
(p6.json), the 22 stations with the code LH (p6_lh22.json), the halving
traces (p6_halving.json), the bucket tables (p6_hash.json), the eight
elevations and the counts of the sorts (p6_sort.json), the sorted elevations
thinned to every 65th (p6_sorted_elev.json), the tally per country code
(p6_tally.json) and the measured run times (p6_measured.json). What a figure
shows is computed again here (the halving, the buckets, the merges, the
distances) and compared with p6.json; a difference stops the build (_same).

The colours keep one role through the week: what a step reads or places, the
wanted id and halving in C1; a scan in C2; merge sort in C4; selection sort in
C6; the number of a cell or a bucket also in C4 (an address, as in P2; never in
a figure with merge sort); what is dropped or already taken in the dim grey.
C3 (mint) is --mark, the one item read out, and marks no series.

A figure built by clicks is one SVG per state on one canvas, so nothing moves
between the states: halving_22_1 ... 4, triangle_1, 2, merge_two_0 ... 7,
eight_sorted_0 ... 2, log_axis_linear and log_axis.

The slide of each figure: opening "Vilnius Among 133 041 Stations"; cells "A
List in Memory: Numbered Cells"; halving_22 "Halving a Sorted List"; buckets
"Sixteen Buckets for the 22 LH Stations"; triangle "The Comparisons of
Selection Sort as a Triangle"; merge_two "Merging Two Sorted Lists";
merge_levels "Merge Sort: Halve, Sort the Halves, Merge"; eight_sorted "The
Median and a Percentile from the Sorted List"; sorted_elev "The Median and the
Mean of All Elevations"; log_axis "The Logarithmic Axis"; pairs_lh "The
Nearest Pair of Stations"; track_hits "Track Finding at LHCb: Hits Joined in
Pairs and Triplets"; tally_top "The Steps to Find Vilnius"; measured "Seconds
Measured Against N" (For the Curious).
"""
import json
import math

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from matplotlib.patches import Rectangle

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"


def _load(name):
    return json.loads((DATA / f"{name}.json").read_text())


NUM = _load("p6")
LH = _load("p6_lh22")["stations"]
HALVING = _load("p6_halving")
HASH = _load("p6_hash")
SORT = _load("p6_sort")
ELEV = _load("p6_sorted_elev")
TALLY = _load("p6_tally")
TIMES = _load("p6_measured")["times"]

FG, FG2, DIM, HAIR = style.FG, style.FG2, style.DIM, style.HAIR
LIT = style.C1         # what a step reads or places; the wanted id
HALVE = style.C1
SCAN = style.C2
MERGE = style.C4       # violet: C3 (mint) is --mark, the one item read out, never a series
SELECT = style.C6
ADDRESS = style.C4     # the number of a cell, of a bucket
PT = style.PX_PT       # one slide pixel in points

FILL = (846, 343)      # the box of a `class: fill` slide with a caption of one line under it
FILL_IN = (8.8, 3.57)   # a plot in that box, in inches (90 px each)
CLICK = (846, 340)     # a click-built figure over a caption of one line (no `fill`)
CLICK_2 = (846, 330)   # ... over a caption of two lines
TRACK = (846, 292)     # ... under a title of two lines, over a caption of two


def num(key):
    return NUM[key]["value"]


def _same(computed, key, pick=None):
    """Stop if a number drawn here is not the number of p6.json."""
    stored = num(key) if pick is None else pick(num(key))
    if computed != stored:
        raise AssertionError(f"p06_figures: {key} is {stored} in p6.json, computed {computed}")
    return computed


def n(x, decimals=0):
    """A count as the slides write it: 9906, 41 656."""
    return style.thousands(x, decimals)


def nth(k):
    """11th, 21st, 22nd, 3rd."""
    if k % 100 in (11, 12, 13):
        return f"{k}th"
    return f"{k}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th') }"


N = _same(HALVING["N"], "lines_N")
VILNIUS = next(s for s in LH if s["name"] == "VILNIUS")
assert len(LH) == num("lh_count") == 22 and [s["name"] for s in LH] == num("lh_names_file_order")
assert VILNIUS["id"] == "LH000026730" and VILNIUS["line"] == num("line_vilnius")
assert [s["id"] for s in LH] == sorted(s["id"] for s in LH)      # halving needs a sorted list


# ---- drawing helpers (slide pixels) ----------------------------------------------------

def _cell(ax, x, y, w, h, text=None, *, tone=None, dim=False, dashed=False, strong=False,
          size=15, mono=True, bold=False, color=None):
    """One cell of an array, square-cornered so that cells stand side by
    side. tone: lit in that colour; dim: dropped or taken; dashed: still
    empty; strong: a heavier edge in the text colour."""
    if tone:
        fc, ec, lw = style._tint(tone, 0.16), tone, 1.6
    elif dim or dashed:
        fc, ec, lw = "none", HAIR, 1.0
    else:
        fc, ec, lw = style._tint(FG, 0.05), (FG if strong else FG2), (1.6 if strong else 1.0)
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw * PT,
                           ls=(0, (4, 3)) if dashed else "-", zorder=3 if tone or strong else 2))
    if text is not None:
        kind = ("monobold" if bold else "mono") if mono else ("bold" if bold else "sans")
        style.dtext(ax, x + w / 2, y + h / 2 - (1 if mono else 0), text, size=size, kind=kind,
                    color=color or (DIM if dim else FG), ha="center", va="center", zorder=5)


def _line(ax, pts, color=FG2, lw=1.0, dashed=False, zorder=1):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw * PT, ls=(0, (4, 3)) if dashed else "-",
            solid_capstyle="round", solid_joinstyle="round", zorder=zorder)


def _dot(ax, p, color=FG, r=4.0, hollow=False, zorder=5):
    ax.plot(*p, "o", ms=2 * r * PT, mfc="none" if hollow else color, mec=color,
            mew=1.4 * PT if hollow else 0, zorder=zorder)


def _width(ax, s, size, kind="sans"):
    """The width of a text in slide pixels."""
    fig = ax.figure
    t = style.dtext(ax, 0, 0, s, size=size, kind=kind)
    w = t.get_window_extent(fig._get_renderer()).width / fig.dpi / style.PX
    t.remove()
    return w


# ---- searching -------------------------------------------------------------------------

def _halve(ids, wanted):
    """Halving as the slides do it, places counted from 1: [(left, place of
    the middle, verdict)]."""
    lo, hi, out = 1, len(ids), []
    while lo <= hi:
        mid = (lo + hi) // 2
        here = ids[mid - 1]
        verdict = "found" if here == wanted else "smaller" if here < wanted else "larger"
        out.append((hi - lo + 1, mid, verdict))
        if verdict == "found":
            break
        lo, hi = (mid + 1, hi) if verdict == "smaller" else (lo, mid - 1)
    return out


def _opening():
    """The list as two tall bars of 133 041 lines. A scan reads every line
    down to line 41 656; halving reads 17 lines, drawn where they are."""
    line = _same(VILNIUS["line"], "scan_vilnius")
    trace = HALVING["presets"]["Vilnius"]["trace"]
    middles = [t["middle_place"] for t in trace]
    lo, hi, mine = 1, N, []
    while not mine or mine[-1] != line:           # the same halving, on line numbers
        mid = (lo + hi) // 2
        mine.append(mid)
        lo, hi = (mid + 1, hi) if mid < line else (lo, mid - 1)
    assert mine == middles == [m[1] for m in num("halving_vilnius_middles")]
    steps = _same(len(middles), "halving_vilnius_steps")
    assert steps == 17

    fig, ax = style.diagram(*FILL)
    y0, H, w = 26, 290, 48

    def y(k):
        return y0 + H * k / N

    xa, xb = 250, 566
    for x in (xa, xb):
        ax.add_patch(Rectangle((x, y0), w, H, fc=style._tint(FG, 0.04), ec=FG2, lw=1 * PT,
                               zorder=2))
    # the lines of the file
    style.dtext(ax, xa - 16, y0 + 6, "line 1", size=15, color=FG2, ha="right", va="center")
    style.dtext(ax, xa - 16, y0 + H - 6, f"line {n(N)}", size=15, color=FG2, ha="right",
                va="center")
    _line(ax, [(xa - 10, y(line)), (xa, y(line))], FG, 1.4)
    style.dtext(ax, xa - 16, y(line) - 1, f"line {n(line)}: VILNIUS", size=16, kind="bold",
                ha="right", va="center")
    style.dcode(ax, xa - 16, y(line) + 21, VILNIUS["id"], size=14, color=FG2, ha="right",
                va="center")
    # a scan: every line from the top to the wanted one
    ax.add_patch(Rectangle((xa, y0), w, y(line) - y0, fc=style._tint(SCAN, 0.45), ec=SCAN,
                           lw=1.6 * PT, zorder=3))
    style.dtext(ax, xa + w + 18, y0 + 30, "a scan", size=18, kind="bold", color=SCAN,
                va="center")
    style.dtext(ax, xa + w + 18, y0 + 56, f"{n(line)} ids read", size=16, va="center")
    # halving: the 17 middles
    for m in middles:
        _line(ax, [(xb, y(m)), (xb + w, y(m))], HALVE, 1.6, zorder=4)
    for k in range(3):
        style.dtext(ax, xb - 10, y(middles[k]), nth(k + 1), size=15, color=FG2, ha="right",
                    va="center")
    style.dtext(ax, xb - 10, y(line) + 3, f"4th to {nth(steps)}", size=15, color=FG2,
                ha="right", va="center")
    style.dtext(ax, xb + w + 18, y0 + 30, "halving", size=18, kind="bold", color=HALVE,
                va="center")
    style.dtext(ax, xb + w + 18, y0 + 56, f"{steps} ids read", size=16, va="center")
    style.save(fig, "viz_p06_opening")


def _cells():
    """The list in memory: cells 0, 1, 2, 3 ... 41 655 ... 66 520 ... 133 040
    with their ids; an arrow to cell 66 520, one step as for cell 0."""
    first4_last = num("cells_first4_last")
    middle = HALVING["presets"]["Vilnius"]["trace"][0]     # the middle line of the file
    assert middle["middle_place"] == (1 + N) // 2 == 66521
    assert first4_last[-1] == num("halving_last_id")[0]
    assert first4_last[0] == num("halving_first_id")[0]
    cells = [(k, first4_last[k], None) for k in range(4)]
    cells += [(VILNIUS["line"] - 1, VILNIUS["id"], "VILNIUS"),
              (middle["middle_place"] - 1, middle["middle_id"], None),
              (N - 1, first4_last[-1], None)]
    assert [c[0] for c in cells] == [0, 1, 2, 3, 41655, 66520, 133040]

    fig, ax = style.diagram(*FILL)
    w, h, y, gap = 103, 58, 146, 34
    xs, x = [], 12
    for k in range(7):
        xs.append(x)
        x += w + (gap if k >= 3 else 0)
    assert xs[-1] + w <= 846 - 10
    for (number, text, name), x in zip(cells, xs):
        far = number == 66520
        _cell(ax, x, y, w, h, text, size=14, tone=LIT if far else None)
        _line(ax, [(x, y - 12), (x, y)], ADDRESS, 1.2)
        style.dcode(ax, x + (0 if number < 4 else w / 2), y - 22, n(number), size=15, bold=True,
                    color=ADDRESS, ha="left" if number < 4 else "center")
        if name:
            style.dtext(ax, x + w / 2, y + h + 22, f"{name}, line {n(number + 1)}", size=15,
                        color=FG2, ha="center", va="center")
    for k in (3, 4, 5):
        style.dtext(ax, xs[k] + w + gap / 2, y + h / 2, "…", size=24, color=FG2, ha="center",
                    va="center")
    style.dtext(ax, xs[0], y - 62, "cell number", size=15, kind="bold", color=ADDRESS,
                va="center")
    # one step to any cell
    cx = xs[5] + w / 2
    style.dtext(ax, cx, y - 104, "one step, as for cell 0", size=16, kind="bold", ha="center",
                va="center")
    style.darrow(ax, (cx, y - 90), (cx, y - 44), lw=1.8)
    # the whole array
    bx, by = xs[0], y + h + 62
    _line(ax, [(bx, by - 6), (bx, by), (xs[-1] + w, by), (xs[-1] + w, by - 6)], FG2, 1.2)
    style.dtext(ax, (bx + xs[-1] + w) / 2, by + 22, f"{n(N)} ids, one in each cell", size=16,
                ha="center", va="center")
    style.save(fig, "viz_p06_cells")


def _halving_22(state):
    """The 22 LH ids as a row of cells, one row per step up to `state`: the
    middle cell lit, the dropped half dim. Vilnius, the 21st, in 4 steps."""
    ids = [s["id"] for s in LH]
    steps = _halve(ids, VILNIUS["id"])
    stored = num("lh_halving_vilnius")
    assert [s[0] for s in steps] == stored["left"] == [22, 11, 5, 2]
    assert [s[1] for s in steps] == stored["places"] == [11, 17, 20, 21]
    assert [LH[s[1] - 1]["name"] for s in steps] == stored["names"]
    assert [LH[s[1] - 1]["id"] for s in steps] == stored["ids"]
    assert len(steps) == stored["steps"] == 4 and num("lh_scan_vilnius") == 21
    assert len({i[:8] for i in ids}) == 1          # one prefix: the last three digits tell them apart

    fig, ax = style.diagram(*CLICK_2)
    x0, w, h = 112, 33, 28
    style.dtext(ax, 14, 22, f"{len(ids)} ids, sorted, each", size=15, color=FG2, va="center")
    style.dcode(ax, 22 + _width(ax, f"{len(ids)} ids, sorted, each", 15), 21, ids[0][:8] + "…",
                size=14, color=FG2, va="center")
    style.dtext(ax, 846 - 14, 22, f"wanted: …{VILNIUS['id'][-3:]}, VILNIUS", size=15,
                kind="bold", color=LIT, ha="right", va="center")
    lo, hi = 1, len(ids)
    for r, (left, mid, verdict) in enumerate(steps[:state]):
        y = 46 + r * 72
        style.dtext(ax, 14, y + h / 2, f"{left} ids" if r == 0 else f"{left} left", size=15,
                    va="center")
        for k in range(1, len(ids) + 1):
            x = x0 + (k - 1) * w
            out = not lo <= k <= hi
            _cell(ax, x, y, w, h, ids[k - 1][-3:], size=14, dim=out,
                  tone=LIT if k == mid else None, bold=k == mid)
        name, tail = LH[mid - 1]["name"], ids[mid - 1][-3:]
        what = {"smaller": "smaller: keep the right half", "larger": "larger: keep the left half",
                "found": "equal: found"}[verdict]
        xm = x0 + (mid - 1) * w
        left_side = xm < 500
        style.dtext(ax, xm if left_side else xm + w, y + h + 19,
                    f"the {nth(mid)}, {name} …{tail}, is {what}", size=15,
                    ha="left" if left_side else "right", va="center")
        lo, hi = (mid + 1, hi) if verdict == "smaller" else (lo, mid - 1)
    style.save(fig, f"viz_p06_halving_22_{state}")


def _buckets():
    """The hash table of 16 buckets as an array of cells 0 ... 15 (two
    columns of eight), each bucket's names chained beside its cell."""
    table = {}
    for s in LH:
        assert sum(s["codes"]) == s["sum"] == sum(ord(c) for c in s["id"])
        table.setdefault(s["sum"] % 16, []).append(s["name"])
    _same({str(k): v for k, v in table.items()}, "hash16_buckets")
    empty = _same([k for k in range(16) if k not in table], "hash16_empty")
    stored = HASH["tables"]["16"]["buckets"]
    assert all(stored[str(k)] == table.get(k, []) for k in range(16))
    assert len(table) == 11 and len(empty) == 5 and sum(map(len, table.values())) == 22
    assert table[7] == ["TELCHAJ", "SIAULIAI", "SOVETSK", "KYBARTAI"] and table[6] == ["VILNIUS"]
    assert num("hash_vilnius")[1:] == [598, 37, 6]

    fig, ax = style.diagram(*FILL)
    rh, cw, bh, y0 = 40, 46, 29, 11
    for col, x0 in enumerate((24, 478)):
        for r in range(8):
            k = col * 8 + r
            y = y0 + r * rh
            _cell(ax, x0, y, cw, rh, str(k), size=16, bold=True, color=ADDRESS)
            names = table.get(k, [])
            if not names:
                style.dtext(ax, x0 + cw + 16, y + rh / 2, "empty", size=15, color=DIM, va="center")
            x = x0 + cw + 16
            if names:
                _line(ax, [(x0 + cw, y + rh / 2), (x, y + rh / 2)])
            for name in names:
                bw = _width(ax, name, 15) + 16
                lit = name == "VILNIUS"
                style.dbox(ax, x, y + (rh - bh) / 2, bw, bh, tone=LIT if lit else None, r=4)
                style.dtext(ax, x + bw / 2, y + rh / 2, name, size=15,
                            kind="bold" if lit else "sans", ha="center", va="center")
                if name != names[-1]:
                    _line(ax, [(x + bw, y + rh / 2), (x + bw + 9, y + rh / 2)])
                x += bw + 9
            assert x - 9 <= (466 if col == 0 else 846 - 8), f"bucket {k} runs off its column"
    style.save(fig, "viz_p06_buckets")


# ---- sorting ---------------------------------------------------------------------------

EIGHT = [int(e["elev"]) for e in SORT["eight"]]            # 15, 6, 106, 58, 60, 3, 77, 156
assert EIGHT == [int(v) for v in num("eight_elev")]
SORTED8 = sorted(EIGHT)
assert SORTED8 == [int(v) for v in num("eight_sorted")] == [3, 6, 15, 58, 60, 77, 106, 156]


def _merge(a, b):
    """Merge two sorted lists: (merged, steps, moved). steps: one entry per
    comparison, (front of a, front of b, value taken, "a" or "b", its place
    there); moved: [(value, side, place)] taken at the end with no comparison."""
    out, steps, i, j = [], [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            steps.append((a[i], b[j], a[i], "a", i))
            out.append(a[i])
            i += 1
        else:
            steps.append((a[i], b[j], b[j], "b", j))
            out.append(b[j])
            j += 1
    moved = [(v, "a", k) for k, v in enumerate(a) if k >= i] + \
            [(v, "b", k) for k, v in enumerate(b) if k >= j]
    return out + [m[0] for m in moved], steps, moved


def _triangle(state):
    """The 28 comparisons of selection sort on eight values: 7 + 6 + ... + 1
    dots as a staircase (state 1); a second staircase, turned, completes a
    rectangle of 8 x 7 = 56 dots (state 2)."""
    count = len(EIGHT)
    rows = [count - 1 - r for r in range(count - 1)]        # 7, 6, ..., 1
    total = _same(sum(rows), "eight_selection", pick=lambda v: v[0])
    assert total == 28 == count * (count - 1) // 2 and SORT["counts"]["8"]["selection"][0] == 28
    assert num("cost_presets")["8"][2] == 28

    fig, ax = style.diagram(*CLICK)
    p, x0, y0, r = 38, 200, 52, 9.5
    for row, dots in enumerate(rows):
        y = y0 + row * p
        for c in range(count):
            first = c > row                                  # the first staircase: 7 - row dots
            if first:
                _dot(ax, (x0 + c * p, y), SELECT, r)
            elif state == 2:
                _dot(ax, (x0 + c * p, y), FG2, r - 0.7, hollow=True)
        style.dtext(ax, x0 + count * p + 2, y, str(dots), size=17, kind="bold", color=SELECT,
                    ha="center", va="center")
        style.dtext(ax, x0 - p + 6, y, nth(row + 1), size=15, color=FG2, ha="right", va="center")
    style.dtext(ax, x0 - p + 6, y0 - p + 4, "start", size=15, color=FG2, ha="right", va="center")
    style.dtext(ax, x0 + count * p + 2, y0 - p + 4, "comparisons", size=15, color=SELECT,
                ha="center", va="center")
    tx = x0 + count * p + 76
    style.dtext(ax, tx, y0 + 2 * p, " + ".join(str(d) for d in rows) + f" = {total}", size=18,
                kind="bold", va="center")
    style.dtext(ax, tx, y0 + 2 * p + 28, "one dot for each pair of places", size=15, color=FG2,
                va="center")
    if state == 2:
        style.dtext(ax, tx, y0 + 4 * p + 6, f"{count} × {count - 1} = {count * (count - 1)} dots",
                    size=18, kind="bold", va="center")
        style.dtext(ax, tx, y0 + 4 * p + 34, f"{count} in each row, {count - 1} rows",
                    size=15, color=FG2, va="center")
        style.dtext(ax, tx, y0 + 4 * p + 58, f"half of them: {total}", size=15, color=FG2,
                    va="center")
    style.save(fig, f"viz_p06_triangle_{state}")


def _merge_two(state):
    """[6, 15, 58, 106] and [3, 60, 77, 156] above, the merged row below.
    State k: k comparisons made, k values placed; state 7 also moves 156,
    the last one, without a comparison."""
    a, b = (list(map(int, v)) for v in num("eight_merge_two"))
    assert a == sorted(EIGHT[:4]) and b == sorted(EIGHT[4:])
    merged, steps, moved = _merge(a, b)
    assert merged == SORTED8 and [s[2] for s in steps] == [3, 6, 15, 58, 60, 77, 106]
    _same(len(steps), "eight_merge", pick=lambda v: v[1][2])          # 7 comparisons
    assert moved == [(156, "b", 3)]
    last = state == len(steps)

    fig, ax = style.diagram(*CLICK)
    w, h, ya, ym = 72, 46, 34, 222
    xa, xb, xm = 62, 496, (846 - 8 * w) / 2
    taken = {(s[3], s[4]) for s in steps[:state]} | ({(m[1], m[2]) for m in moved} if last else set())
    fronts = set()
    for side, values in (("a", a), ("b", b)):
        rest = [k for k in range(4) if (side, k) not in taken]
        if rest and not last:
            fronts.add((side, rest[0]))
    for side, values, x0 in (("a", a, xa), ("b", b, xb)):
        for k, v in enumerate(values):
            gone = (side, k) in taken
            _cell(ax, x0 + k * w, ya, w, h, str(v), size=17, dim=gone, dashed=gone,
                  strong=(side, k) in fronts, bold=(side, k) in fronts)
    style.dtext(ax, xa, ya - 14, "sorted", size=15, color=FG2, va="center")
    style.dtext(ax, xb, ya - 14, "sorted", size=15, color=FG2, va="center")
    # the comparison of this state, between the two lists
    cx = (xa + 4 * w + xb) / 2
    if state == 0:
        style.dcode(ax, cx, ya + h / 2 - 1, f"{a[0]} ? {b[0]}", size=17, bold=True, ha="center",
                    va="center")
    else:
        fa, fb = steps[state - 1][:2]
        style.dcode(ax, cx, ya + h / 2 - 1, f"{fa} {'<' if fa < fb else '>'} {fb}", size=17,
                    bold=True, color=LIT, ha="center", va="center")
    style.dtext(ax, cx, ya - 14, "the two fronts" if state == 0 else "compared", size=15,
                color=FG2, ha="center", va="center")
    # the merged row
    placed = state + (1 if last else 0)
    for k in range(8):
        newest = k == state - 1
        if k < placed:
            _cell(ax, xm + k * w, ym, w, h, str(merged[k]), size=17, tone=LIT if newest else None,
                  bold=newest)
        else:
            _cell(ax, xm + k * w, ym, w, h, dashed=True)
    style.dtext(ax, xm, ym - 14, "merged", size=15, color=FG2, va="center")
    if state:
        _, _, v, side, k = steps[state - 1]
        sx = (xa if side == "a" else xb) + k * w + w / 2
        style.darrow(ax, (sx, ya + h + 4), (xm + (state - 1) * w + w / 2, ym - 5), lw=1.8)
    if last:
        v, side, k = moved[0]
        sx = (xa if side == "a" else xb) + k * w + w / 2
        style.darrow(ax, (sx, ya + h + 4), (xm + 7 * w + w / 2, ym - 5), tone=FG2, dashed=True,
                     lw=1.6)
        style.dtext(ax, xm + 8 * w, ym + h + 24, f"{v}: moved without a comparison", size=15,
                    ha="right", va="center")
    style.dtext(ax, xm, ym + h + 24, f"comparisons: {state}", size=17, kind="bold", color=MERGE,
                va="center")
    style.save(fig, f"viz_p06_merge_two_{state}")


def _merge_levels():
    """Merge sort of the eight: the values alone, in pairs, in fours, the
    sorted eight; at the right of each row the comparisons of its merges."""
    rows, counts = [[[v] for v in EIGHT]], []
    while len(rows[-1]) > 1:
        groups, here = [], []
        for k in range(0, len(rows[-1]), 2):
            merged, steps, _ = _merge(rows[-1][k], rows[-1][k + 1])
            groups.append(merged)
            here.append(len(steps))
        rows.append(groups)
        counts.append(here)
    assert rows[1] == [[6, 15], [58, 106], [3, 60], [77, 156]]
    assert rows[2] == [list(map(int, v)) for v in num("eight_merge_two")] and rows[3] == [SORTED8]
    assert counts == [[1, 1, 1, 1], [2, 2], [7]]
    total, per_level = num("eight_merge")
    assert [sum(c) for c in counts] == per_level == [4, 4, 7] and sum(per_level) == total == 15
    assert SORT["counts"]["8"]["merge"] == 15 and num("merge8_bound") == 24 == 8 * len(counts)

    fig, ax = style.diagram(*FILL)
    pitch, w, h, x0 = 72, 58, 40, 104
    ys = [12, 98, 184, 270]
    names = ["the eight", "level 1", "level 2", "level 3"]
    texts = ["", f"{sum(counts[0])} comparisons", " + ".join(map(str, counts[1])) + f" = {sum(counts[1])}",
             str(counts[2][0])]
    centres = []
    for r, groups in enumerate(rows):
        size = len(groups[0])
        here = []
        for g, values in enumerate(groups):
            cx = x0 + (g * size + size / 2) * pitch
            gx = cx - size * w / 2
            here.append(cx)
            for k, v in enumerate(values):
                _cell(ax, gx + k * w, ys[r], w, h, str(v), size=16, strong=r == 3)
        if r:
            for g, cx in enumerate(here):
                for child in centres[-1][2 * g:2 * g + 2]:
                    _line(ax, [(child, ys[r - 1] + h + 3), (cx if size > 2 else child, ys[r] - 4)],
                          MERGE, 1.2)
        centres.append(here)
        style.dtext(ax, 14, ys[r] + h / 2, names[r], size=15, color=FG2, va="center")
        style.dtext(ax, x0 + 8 * pitch + 14, ys[r] + h / 2, texts[r], size=17, kind="bold",
                    color=MERGE, va="center")
    style.save(fig, "viz_p06_merge_levels")


def _eight_sorted(state):
    """The eight sorted elevations in a row of cells with their places; state
    1 lights the 4th and 5th (the median), state 2 the 2nd and 3rd (the
    25th percentile)."""
    total, mean, median = num("eight_sum_mean_median")
    assert sum(SORTED8) == total and (SORTED8[3] + SORTED8[4]) / 2 == median == 59
    assert round(total / 8, 1) == mean
    p25 = num("eight_p25")
    assert p25["places"] == [2, 3] == [int(0.25 * 8), int(0.25 * 8) + 1]
    assert [SORTED8[1], SORTED8[2]] == p25["between"]
    lit = {0: (), 1: (4, 5), 2: tuple(p25["places"])}[state]

    fig, ax = style.diagram(846, 78)
    w, h, y = 74, 40, 30
    x0 = (846 - 8 * w) / 2 + 30
    style.dtext(ax, x0 - 14, 14, "place", size=15, color=FG2, ha="right", va="center")
    style.dtext(ax, x0 - 14, y + h / 2, "elevation (m)", size=15, color=FG2, ha="right",
                va="center")
    for k, v in enumerate(SORTED8, start=1):
        on = k in lit
        _cell(ax, x0 + (k - 1) * w, y, w, h, str(v), size=17, tone=LIT if on else None, bold=on)
        style.dtext(ax, x0 + (k - 0.5) * w, 14, nth(k), size=15, kind="bold" if on else "sans",
                    color=LIT if on else FG2, ha="center", va="center")
    style.save(fig, f"viz_p06_eight_sorted_{state}")


def _sorted_elev():
    """Elevation against place in the sorted list for the 128 304 real
    values; the median and the two quarter places marked."""
    count = _same(ELEV["values"], "elev_real_count")
    _same(ELEV["marks"], "elev_marks")
    assert count + ELEV["marks"] == N
    pts = np.array(ELEV["points"], float)
    assert pts[0, 0] == 1 and pts[-1, 0] == count and np.all(np.diff(pts[:, 1]) >= 0)
    assert 1900 <= len(pts) <= 2100
    assert pts[0, 1] == num("elev_lowest_real")[0] and pts[-1, 1] == num("elev_highest")[0]
    median = _same(ELEV["median"], "elev_median_real", pick=lambda v: v[0])
    p25, places25, _, _, p75, places75, _, _ = num("elev_p25_p75")
    assert (ELEV["p25"], ELEV["p25_places"], ELEV["p75"], ELEV["p75_places"]) == \
        (p25, places25, p75, places75)
    assert ELEV["median_places"] == [count // 2, count // 2 + 1]
    assert places25 == [count // 4, count // 4 + 1] and places75 == [3 * count // 4, 3 * count // 4 + 1]
    marks = [(count / 4, p25, "a quarter", 1300), (count / 2, median, "the median", 2200),
             (3 * count / 4, p75, "three quarters", 3100)]
    for place, value, _, _ in marks:               # the thinned line passes through each mark
        k = int(np.searchsorted(pts[:, 0], place))
        assert pts[k - 1, 1] <= value <= pts[k, 1]

    fig, ax = plt.subplots(figsize=(6.16, 3.5))    # its slide's row is as tall as the figure
    ax.step(pts[:, 0], pts[:, 1], where="post", color=FG, lw=1.5, zorder=3)
    for place, value, name, ytext in marks:
        ax.plot([place, place], [-600, ytext - 210], color=LIT, lw=1.0, zorder=2)
        ax.plot(place, value, "o", ms=6, color=LIT, zorder=5)
        ax.text(place, ytext, f"{name}: {n(value, 1)} m", color=LIT, fontsize=ex.TEXT_PT,
                ha="center", va="center")
    ax.set_xticks([1] + [k * count // 4 for k in (1, 2, 3, 4)])
    ax.xaxis.set_major_formatter(style.ThousandsFormatter())
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    ax.set(xlabel="place in the sorted list", ylabel="elevation (m)", xlim=(-2500, count + 2500),
           ylim=(-600, 5400))
    style.save(fig, "viz_p06_sorted_elev")


# ---- cost ------------------------------------------------------------------------------

COSTS = [("halving", "halving_max_steps", 18), ("a scan", "lines_N", 133041),
         ("merge sort", "merge_all_ids_counted", 2096728),
         ("selection sort", "pairs_N", 8849887320)]


def _log_axis(linear_only):
    """Four counts of steps for the 133 041 ids through explainers.log_axis.
    log_axis: the two rulers, linear and logarithmic (marks 1, 10 ... 10^10).
    log_axis_linear: the same canvas with the linear ruler alone, where three
    of the four counts sit at zero."""
    values = [num(key) for _, key, _ in COSTS]
    assert values == [v for _, _, v in COSTS] and values[3] == N * (N - 1) // 2
    assert values[0] == math.ceil(math.log2(N + 1))
    texts = [f"{name}: {n(v)}" for (name, _, _), v in zip(COSTS, values)]
    lin_ticks = [k * 2e9 for k in range(6)]
    fig = ex.log_axis(values, dict(enumerate(texts)), label=f"steps for {n(N)} ids",
                      lin_max=10e9, lin_ticks=lin_ticks,
                      lin_tick_labels=[n(t) for t in lin_ticks], decades=(0, 10), step=7,
                      size=(9.4, 3.6))
    fig._course_diagram = True                # both states keep the whole canvas
    ax = fig.axes[0]
    for t in ax.texts:                        # the quantity, nearer its ruler on a wide canvas
        if t.get_rotation() == 90:
            t.set_x(0.105)
    ax.set_xlim(0.05, 0.97)
    if linear_only:
        xl, xr = 0.30, 0.60                   # where explainers.log_axis stands its rulers
        dots = [ln for ln in ax.lines if ln.get_marker() == "o"]
        ys = [float(ln.get_ydata()[0]) for ln in dots if abs(ln.get_xdata()[0] - xl) < 1e-9]
        assert len(dots) == 8 and len(ys) == 4
        for ln in list(ax.lines):
            if max(ln.get_xdata()) > xl + 1e-9:
                ln.remove()
        for t in list(ax.texts):
            if t.get_position()[0] > xl + 1e-9:
                t.remove()
        assert ys[1] - ys[0] < 0.001 and ys[2] - ys[0] < 0.001     # three of them at zero
        ax.text(xl + 0.03, ys[3], texts[3], color=ex.MODEL, fontsize=ex.TEXT_PT, ha="left",
                va="center")
        ax.text(xl + 0.03, ys[0] + 0.012, ",   ".join(texts[:3]), color=ex.MODEL,
                fontsize=ex.TEXT_PT, ha="left", va="center")
    style.save(fig, "viz_p06_log_axis_linear" if linear_only else "viz_p06_log_axis")


def _km(a, b):
    """The distance between two stations on a sphere of radius 6371 km."""
    p1, p2 = math.radians(a["lat"]), math.radians(b["lat"])
    dl = math.radians(b["lon"] - a["lon"])
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


# where each name stands by its dot: (dx, dy) in points, ha
NAME_AT = {
    "PALANGA": (-7, 3, "right"), "KLAIPEDA": (-7, 0, "right"), "VEJAYCHAY": (2, -10, "center"),
    "SILUTE": (7, 2, "left"), "NIDA": (-7, -2, "right"), "SOVETSK": (-7, -4, "right"),
    "TAURAGE": (7, 3, "left"), "TELCHAJ": (0, 9, "center"), "LAUKUVA": (7, 3, "left"),
    "SIAULIAI": (0, 9, "center"), "RASEINIAI": (0, 9, "center"), "DOTNUVA": (7, 4, "left"),
    "PANEVEZYS": (0, 9, "center"), "BIRZAI": (0, 9, "center"), "DUKSTAS": (0, 9, "center"),
    "UTENA": (0, -11, "center"), "UKMERGE": (7, -3, "left"), "KAUNAS": (-7, -4, "right"),
    "KYBARTAI": (-7, -3, "right"), "LAZDIJAI": (-7, -3, "right"), "VARENA": (7, -3, "left"),
    "VILNIUS": (7, 0, "left"),
}


def _pairs_lh():
    """The 22 LH stations by longitude and latitude, every pair joined by a
    thin line (231), the shortest in the accent: PALANGA and KLAIPEDA."""
    pairs = sorted(((_km(a, b), a, b) for i, a in enumerate(LH) for b in LH[i + 1:]),
                   key=lambda p: p[0])
    count, first, second, km = num("lh_nearest_pair")
    assert len(pairs) == count == num("lh_pairs") == 22 * 21 // 2 == 231
    d, a, b = pairs[0]
    assert (a["name"], b["name"], round(d, 1)) == (first, second, km) == ("PALANGA", "KLAIPEDA", 26.1)
    assert set(NAME_AT) == {s["name"] for s in LH}

    fig, ax = plt.subplots(figsize=FILL_IN)
    for _, p, q in pairs[1:]:
        ax.plot([p["lon"], q["lon"]], [p["lat"], q["lat"]], color=DIM, lw=0.45, alpha=0.55,
                zorder=1)
    ax.plot([a["lon"], b["lon"]], [a["lat"], b["lat"]], color=LIT, lw=2.6, zorder=4,
            solid_capstyle="round")
    for s in LH:
        near = s["name"] in (first, second)
        ax.plot(s["lon"], s["lat"], "o", ms=5.5, color=LIT if near else FG, zorder=5)
        dx, dy, ha = NAME_AT[s["name"]]
        ex.halo(ax.annotate(s["name"], xy=(s["lon"], s["lat"]), xytext=(dx, dy),
                            textcoords="offset points", color=LIT if near else FG,
                            fontsize=style.TICK_PT, ha=ha, va="center", zorder=6))
    ax.set_aspect(1 / math.cos(math.radians(55.2)))
    ax.set(xlabel="longitude (°E)", ylabel="latitude (°N)", xlim=(19.75, 27.1), ylim=(54.05, 56.4))
    ax.xaxis.set_major_locator(mticker.MultipleLocator(1))
    ax.yaxis.set_major_locator(mticker.MultipleLocator(0.5))
    ax.text(1.04, 0.80, f"{len(LH)} stations", transform=ax.transAxes, color=FG,
            fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.plot([1.04, 1.10], [0.62, 0.62], transform=ax.transAxes, color=DIM, lw=0.8, clip_on=False)
    ax.text(1.12, 0.62, f"{count} pairs", transform=ax.transAxes, color=FG,
            fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.plot([1.04, 1.10], [0.44, 0.44], transform=ax.transAxes, color=LIT, lw=2.6, clip_on=False,
            solid_capstyle="round")
    ax.text(1.12, 0.44, "the shortest:", transform=ax.transAxes, color=LIT,
            fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.text(1.12, 0.33, f"{first} to {second},", transform=ax.transAxes, color=LIT,
            fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.text(1.12, 0.22, f"{n(km, 1)} km", transform=ax.transAxes, color=LIT,
            fontsize=ex.TEXT_PT, ha="left", va="center")
    style.save(fig, "viz_p06_pairs_lh")


def _track_hits():
    """Three planes of a detector with the hits of five particles; every
    pair of hits on neighbouring planes joined by a thin line, one triplet
    lit as a track."""
    allen = num("allen_abstract_rate")
    assert allen == {"gpus": 500, "rate_MHz": 30}
    assert "seeds of three hits from consecutive layers" in num("allen_triplets")

    fig, ax = style.diagram(*TRACK)
    ox, oy = 96, 148
    planes = [330, 462, 594]
    slopes = [-0.20, -0.11, -0.03, 0.08, 0.19]
    track = 3                                     # the lit one
    top, bottom = 34, 264
    hits = [[(x, oy + s * (x - ox)) for s in slopes] for x in planes]
    for x in planes:
        _line(ax, [(x, top), (x, bottom)], FG2, 3.0, zorder=2)
    for left, right in zip(hits, hits[1:]):
        for p in left:
            for q in right:
                _line(ax, [p, q], DIM, 0.8, zorder=1)
    lit = [h[track] for h in hits]
    _line(ax, [(ox, oy), lit[0]], LIT, 1.4, dashed=True, zorder=3)
    _line(ax, lit, LIT, 3.0, zorder=4)
    end = (planes[-1] + 56, oy + slopes[track] * (planes[-1] + 56 - ox))
    style.darrow(ax, lit[-1], end, lw=3.0, head=11)
    for plane in hits:
        for k, p in enumerate(plane):
            _dot(ax, p, LIT if k == track else FG, 5.5, zorder=6)
    # the collision
    _dot(ax, (ox, oy), FG, 4)
    for k in range(8):
        t = math.pi * k / 4 + 0.2
        _line(ax, [(ox + 8 * math.cos(t), oy + 8 * math.sin(t)),
                   (ox + 15 * math.cos(t), oy + 15 * math.sin(t))], FG, 1.4)
    style.dtext(ax, ox + 4, oy + 44, f"{allen['rate_MHz']} million collisions", size=16,
                kind="bold", ha="center", va="center")
    style.dtext(ax, ox + 4, oy + 66, "a second", size=16, kind="bold", ha="center", va="center")
    # labels
    style.dtext(ax, planes[1], 16, "a plane of the detector", size=15, ha="center", va="center")
    hx, hy = hits[0][0]
    style.dtext(ax, hx - 16, hy - 30, "a hit: where a particle", size=15, ha="right", va="center")
    style.dtext(ax, hx - 16, hy - 10, "crossed a plane", size=15, ha="right", va="center")
    _line(ax, [(hx - 12, hy - 8), (hx - 5, hy - 3)], FG2, 1.0)
    style.dbox(ax, 688, 44, 146, 68)
    style.dtext(ax, 761, 67, f"about {allen['gpus']}", size=16, kind="bold", ha="center",
                va="center")
    style.dtext(ax, 761, 89, "graphics cards", size=16, kind="bold", ha="center", va="center")
    style.save(fig, "viz_p06_track_hits")


def _tally_top():
    """The ten largest counts of stations per country code."""
    top = TALLY["tally"][:10]
    _same([[t["key"], t["count"]] for t in top], "tally_top10")
    assert [t["count"] for t in top] == sorted((t["count"] for t in TALLY["tally"]), reverse=True)[:10]
    assert sum(t["count"] for t in TALLY["tally"]) == TALLY["rows"] == N
    assert top[0]["key"] == "US" and round(100 * top[0]["count"] / N) == num("tally_US_pct")

    fig, ax = plt.subplots(figsize=(6.16, 3.75))
    ys = np.arange(len(top))[::-1]
    ax.barh(ys, [t["count"] for t in top], height=0.62, color=LIT, zorder=3)
    for y, t in zip(ys, top):
        ax.text(t["count"] + 1200, y, n(t["count"]), color=FG, fontsize=style.TICK_PT, ha="left",
                va="center")
    ax.set_yticks(ys, [f"{t['country']}  {t['key']}" for t in top], fontsize=style.TICK_PT)
    ax.xaxis.set_major_formatter(style.ThousandsFormatter())
    ax.xaxis.set_major_locator(mticker.MultipleLocator(20000))
    ax.set(xlabel="stations with the country code", xlim=(0, 92000), ylim=(-0.65, 9.65))
    ax.tick_params(axis="y", which="both", left=False, right=False)
    style.save(fig, "viz_p06_tally_top")


def _measured():
    """Seconds against N on logarithmic axes: a scan, merge sort and
    selection sort of 500 to 8000 ids; merge sort of all 133 041; selection
    sort carried on to 133 041 by (N / 4000) squared, dashed."""
    sizes = [500, 1000, 2000, 4000, 8000]
    series = [("a scan", "scan_ids", SCAN), ("merge sort", "merge_ids", MERGE),
              ("selection sort", "selection_ids", SELECT)]
    merge_all = TIMES["merge_ids_all_s"]
    select_all = TIMES["selection_ids_4000_s"] * (N / 4000) ** 2
    assert abs(select_all / 60 - TIMES["selection_all_extrapolated_min"]) < 1e-3
    assert round(merge_all, 2) == 0.16 and round(select_all) == 155

    fig, ax = plt.subplots(figsize=FILL_IN)
    for name, key, color in series:
        t = [TIMES[f"{key}_{k}_s"] for k in sizes]
        assert all(v > 0 for v in t)
        ax.plot(sizes, t, "o-", color=color, ms=5.5, lw=1.5, zorder=4)
    ax.plot([8000, N], [TIMES["merge_ids_8000_s"], merge_all], "o-", color=MERGE, ms=5.5, lw=1.5,
            zorder=4)
    ax.plot([4000, N], [TIMES["selection_ids_4000_s"], select_all], "--", color=SELECT, lw=1.5,
            zorder=3)
    ax.plot(N, select_all, "o", ms=6, mfc=style.BG, mec=SELECT, mew=1.4, zorder=5)
    ax.set(xscale="log", yscale="log", xlim=(350, 1.6e6), ylim=(1e-6, 2e3),
           xlabel="N (ids)", ylabel="time (s)")
    ax.yaxis.set_major_locator(mticker.LogLocator(base=10, numticks=12))
    ax.yaxis.set_minor_locator(mticker.NullLocator())
    kw = dict(fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.text(N * 1.18, select_all, f"selection sort: about {round(select_all)} s", color=SELECT, **kw)
    ax.text(N * 1.18, merge_all, f"merge sort: {merge_all:.2f} s", color=MERGE, **kw)
    ax.text(8000 * 1.18, TIMES["scan_ids_8000_s"], "a scan", color=SCAN, **kw)
    ax.axvline(N, color=DIM, lw=0.8, ls=(0, (2, 3)), zorder=1)
    ax.text(N / 1.12, 3e-6, f"N = {n(N)}", color=FG2, fontsize=ex.TEXT_PT, ha="right", va="center")
    style.save(fig, "viz_p06_measured")


FIGURES = {
    "viz_p06_opening": _opening,
    "viz_p06_cells": _cells,
    **{f"viz_p06_halving_22_{k}": (lambda k=k: _halving_22(k)) for k in (1, 2, 3, 4)},
    "viz_p06_buckets": _buckets,
    **{f"viz_p06_triangle_{k}": (lambda k=k: _triangle(k)) for k in (1, 2)},
    **{f"viz_p06_merge_two_{k}": (lambda k=k: _merge_two(k)) for k in range(8)},
    "viz_p06_merge_levels": _merge_levels,
    **{f"viz_p06_eight_sorted_{k}": (lambda k=k: _eight_sorted(k)) for k in (0, 1, 2)},
    "viz_p06_sorted_elev": _sorted_elev,
    "viz_p06_log_axis_linear": lambda: _log_axis(True),
    "viz_p06_log_axis": lambda: _log_axis(False),
    "viz_p06_pairs_lh": _pairs_lh,
    "viz_p06_track_hits": _track_hits,
    "viz_p06_tally_top": _tally_top,
    "viz_p06_measured": _measured,
}
