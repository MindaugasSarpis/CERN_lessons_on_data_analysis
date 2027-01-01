"""Static figures of P4, "Python and Environments" (course 2027).

Family p04: public/figures/viz_p04_*.svg, built with

    pnpm figures --only p04

Every number comes from lectures/content/data2027/: the 825 monthly means of
CO2 at Mauna Loa (p4_co2.json, NOAA GML co2_mm_mlo.csv) and the week's
numbers recomputed by its data script (p4.json). Each number drawn is
computed here from the monthly means and compared with p4.json; a
difference stops the build (_same).

The slide of each figure (brief P4, section 3.7, numbered as the brief):
co2_record_first and co2_record 4 (two states of one slide), command_starts 11, months_grid and months_grid_years 29 (two
states of one slide), import_places 42, environments 44; decades, added on 22 December 2026, on the
slide after the checks of the machine's script. co2_rate was slide
31 until 22 December 2026, when the demo RiseStep took its place; its SVG
stays as the static stand-in and is in no deck. import_places and
environments are in no deck since 31 December 2026 either: the demo
SearchOrder took their places, and the two SVGs stay as its stand-ins.

Colours, the same role in every figure of the week: the record and what is
counted in the accent (C1), a yearly mean as a point in the text colour, a
ten-year step and what does not fill a whole twelve in coral (C2).
"""
import json

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p4.json").read_text())
CO2 = json.loads((DATA / "p4_co2.json").read_text())

AVERAGE = np.array(CO2["average"], float)            # ppm, one per month
Y0, M0 = (int(v) for v in CO2["first"].split("-"))   # 1958, 3
INDEX = np.arange(len(AVERAGE)) + (M0 - 1)           # months since January 1958
YEAR = Y0 + INDEX // 12                              # calendar year of each month
WHEN = Y0 + (INDEX + 0.5) / 12                       # the middle of the month, in years
FOUR = (1959, 1969, 2015, 2025)
STEPS = ((1959, 1969), (2015, 2025))

RECORD = (9.4, 3.8)   # under a title and a caption of one line (slide 4)
UNDER_TITLE = (9.4, 4.3)   # under a title alone (slide 31)
PPM = "CO$_2$ (ppm)"


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None):
    """Stop if a number drawn here is not the number of p4.json."""
    stored = num(key)
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:      # as many decimals as the stored value prints
        digits = max((len(str(v).partition(".")[2]) for v in np.ravel(s).tolist()), default=0)
        tol = 0.5001 * 10 ** -digits
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p04_figures: {key} is {stored} in p4.json, computed {computed}")
    return computed


def yearly_means():
    """{year: mean of its twelve months, two decimals} for the full years,
    as the deck's loop gives them."""
    means = {}
    for year in sorted(set(YEAR.tolist())):
        months = AVERAGE[YEAR == year].tolist()
        if len(months) == 12:
            total = 0.0
            for value in months:      # added one by one, as the deck's loop adds them
                total += value
            means[year] = round(total / 12, 2)
    first, last, n = num("co2.full_years")
    assert (min(means), max(means), len(means)) == (first, last, n)
    assert means == {int(k): v for k, v in CO2["yearly"].items()}, "p4_co2.json: yearly"
    for year in (y for y in FOUR if y <= last):
        _same(means[year], f"co2.yearly_mean.{year}")
    return means


def rises(means):
    """The two ten-year rises, from the yearly means of two decimals."""
    out = []
    for a, b in STEPS:
        rise = _same(round(means[b] - means[a], 2), f"co2.rise_{a}_{b}")
        _same(round(rise, 1), f"co2.rise_{a}_{b}_1dp")
        out.append(rise)
    return out


def _counts():
    """825 months: 68 rows of twelve and 9; by calendar year 10 + 67 x 12 + 11."""
    n = _same(len(AVERAGE), "co2.rows")
    rows, left = divmod(n, 12)
    _same([rows, left], "co2.divmod_12")
    per_year = [int((YEAR == y).sum()) for y in sorted(set(YEAR.tolist()))]
    first, full, last = per_year[0], per_year[1:-1], per_year[-1]
    assert set(full) == {12}
    text = f"{first} + {len(full)} × 12 + {last} = {n}"
    assert text == num("co2.calendar"), f"p4.json co2.calendar: {num('co2.calendar')} != {text}"
    return n, rows, left, first, len(full), last


# ---- slide 4 --------------------------------------------------------------------------

def _co2_record(name="viz_p04_co2_record", last=2026):
    """The 825 monthly means as a line; the yearly means of 1959, 1969, 2015
    and 2025 as points with their numbers; the two ten-year rises as steps,
    to one decimal. `last`: the last year drawn, on the same axes (1969 for
    the slide's first state, before the room has guessed the rest)."""
    means = yearly_means()
    r1, r2 = rises(means)
    _same(len(AVERAGE), "co2.rows")
    fig, ax = plt.subplots(figsize=RECORD)
    drawn = YEAR <= last
    ax.plot(WHEN[drawn], AVERAGE[drawn], color=style.C1, lw=1.1, zorder=2)
    for (a, b), rise, dx in zip(STEPS, (r1, r2), (0.9, 0.9)):
        if b > last:
            continue
        xa, xb = a + 0.5, b + 0.5
        ax.plot([xa, xb, xb], [means[a], means[a], means[b]], color=style.C2, lw=2.0,
                zorder=4, solid_joinstyle="miter")
        ax.text(xb + dx, (means[a] + means[b]) / 2 - (5.5 if a == 1959 else 0),
                f"{rise:.1f} ppm", color=style.C2, fontsize=13, ha="left", va="center")
    at = {1959: (-16, 0, "right", "center"), 1969: (-7, 9, "right", "bottom"),
          2015: (-7, 9, "right", "bottom"), 2025: (-7, 9, "right", "bottom")}
    for year in FOUR:
        ax.plot(year + 0.5, means[year], "o", ms=6.5, mfc=style.FG, mec=style.BG, mew=1.0, zorder=6)
        dx, dy, ha, va = at[year]
        ax.annotate(f"{year}: {means[year]:.2f}", xy=(year + 0.5, means[year]), xytext=(dx, dy),
                    textcoords="offset points", color=style.FG, fontsize=12, ha=ha, va=va)
    ax.set(xlabel="year", ylabel=f"monthly mean {PPM}", xlim=(1946.5, 2033.5), ylim=(304, 441))
    style.save(fig, name)


def _co2_record_first():
    _co2_record("viz_p04_co2_record_first", last=1969)


# ---- the static stand-in of slide 31's demo (RiseStep) ---------------------------------

def _co2_rate():
    """The 67 yearly means as points; two right-angled steps, ten years
    across and the rise up: +8.64 ppm from 1959, +26.34 ppm to 2025."""
    means = yearly_means()
    years = np.array(sorted(means), float)
    values = np.array([means[int(y)] for y in years])
    assert len(years) == 67
    fig, ax = plt.subplots(figsize=UNDER_TITLE)
    for (a, b), rise in zip(STEPS, rises(means)):
        ax.plot([a, b, b], [means[a], means[a], means[b]], color=style.C2, lw=2.2, zorder=3,
                solid_joinstyle="miter")
        ax.text((a + b) / 2, means[a] - 2.5, "10 years", color=style.C2, fontsize=12.5,
                ha="center", va="top")
        ax.text(b + 0.9, (means[a] + means[b]) / 2, f"{style.signed(rise, 2)} ppm",
                color=style.C2, fontsize=13.5, ha="left", va="center")
    ax.plot(years, values, "o", color=style.FG, ms=4.6, zorder=5)
    at = {1959: (-10, 0, "right", "center"), 1969: (-8, 6, "right", "bottom"),
          2015: (-8, 6, "right", "bottom"), 2025: (-8, 6, "right", "bottom")}
    for year in FOUR:
        ax.plot(year, means[year], "o", ms=8.5, mfc="none", mec=style.C2, mew=1.6, zorder=6)
        dx, dy, ha, va = at[year]
        ax.annotate(f"{year}: {means[year]:.2f}", xy=(year, means[year]), xytext=(dx, dy),
                    textcoords="offset points", color=style.FG, fontsize=12, ha=ha, va=va)
    ax.set(xlabel="year", ylabel=f"yearly mean {PPM}", xlim=(1947, 2036), ylim=(304, 438))
    style.save(fig, "viz_p04_co2_rate")


# ---- slide 29 -------------------------------------------------------------------------

GRID_W, GRID_H = 554, 352
PITCH, SIDE_PX = 12.5, 9.5         # one square and its gap, slide pixels
BLOCK_ROWS = 23                    # 69 rows in three blocks of 23
BLOCK_X = (14, 202, 390)
GRID_Y = 34
LABEL_Y = GRID_Y + BLOCK_ROWS * PITCH + 17    # the line under the last row


def _square_at(k):
    row, col = divmod(k, 12)
    block, r = divmod(row, BLOCK_ROWS)
    return BLOCK_X[block] + col * PITCH, GRID_Y + r * PITCH


def _grid(colour_of):
    fig, ax = style.diagram(GRID_W, GRID_H)
    for k in range(len(AVERAGE)):
        x, y = _square_at(k)
        ax.add_patch(Rectangle((x, y), SIDE_PX, SIDE_PX, fc=colour_of(k), ec="none", lw=0))
    return fig, ax


def _months_grid():
    """825 squares in rows of twelve, read down three blocks: 68 full rows
    and a row of 9."""
    n, rows, left, *_ = _counts()
    assert rows + 1 == 3 * BLOCK_ROWS
    fig, ax = _grid(lambda k: style.C1 if k < rows * 12 else style.C2)
    for block in range(3):
        style.dtext(ax, BLOCK_X[block], 22, f"rows {block * BLOCK_ROWS + 1}–"
                    f"{min((block + 1) * BLOCK_ROWS, rows)}", size=15, color=style.FG2)
    style.dtext(ax, BLOCK_X[2], LABEL_Y, f"and {left}", size=16, kind="bold", color=style.C2)
    style.save(fig, "viz_p04_months_grid")


def _months_grid_years():
    """The same squares coloured by calendar year: the 10 months of 1958,
    67 years of twelve in two alternating tones, the 11 months of 2026."""
    n, rows, left, first, full, last = _counts()
    dark = style._tint(style.C1, 0.42)

    def colour(k):
        year = int(YEAR[k])
        if year in (int(YEAR[0]), int(YEAR[-1])):
            return style.C2
        return style.C1 if (year - int(YEAR[0])) % 2 else dark

    fig, ax = _grid(colour)
    style.dtext(ax, BLOCK_X[0], 22, f"{int(YEAR[0])}: {first}", size=16, kind="bold",
                color=style.C2)
    style.dtext(ax, BLOCK_X[1], 22, f"{full} years of 12", size=16, kind="bold")
    style.dtext(ax, BLOCK_X[2], LABEL_Y, f"{int(YEAR[-1])}: {last}", size=16, kind="bold",
                color=style.C2)
    style.save(fig, "viz_p04_months_grid_years")


# ---- the slide after the checks of the machine's script --------------------------------

def _decades():
    """The 825 months cut at 1960, 1970, …: a strip of eight groups, its two
    short ones in coral; under it the first two groups drawn larger, each mean
    standing in the middle of its months: half of 22 and half of 120, 71 months apart."""
    n, *_ = _counts()
    groups = {}
    for year, value in zip(YEAR.tolist(), AVERAGE.tolist()):
        groups.setdefault(year // 10 * 10, []).append(value)
    count = {d: len(v) for d, v in groups.items()}
    assert {f"{d}s": k for d, k in count.items()} == num("co2.decade_months")
    m50, m60 = _same([round(sum(groups[d]) / count[d], 3) for d in (1950, 1960)],
                     "co2.decade_means_1950s_1960s")
    change = _same(round(m60 - m50, 2), "co2.decade_rise_1950s_1960s")
    gap = _same(count[1950] / 2 + count[1960] / 2, "co2.decade_middles_1950s_1960s")

    fig, ax = style.diagram(846, 236)

    def block(x, y, w, h, d, size, label=None):
        tone = style.C1 if count[d] == 120 else style.C2
        ax.add_patch(Rectangle((x, y), w, h, fc=style._tint(tone, 0.24), ec=tone, lw=1.4 * style.PX_PT))
        style.dtext(ax, x + w / 2, y + h / 2, label or str(count[d]), size=size, kind="bold", ha="center",
                    va="center", color=style.FG)

    # the whole record, one pixel a month
    x0, y0, h0 = 10, 28, 38
    edge = {}
    x = x0
    for d in sorted(count):
        w = count[d] * 826 / n
        block(x, y0, w, h0, d, 16)
        style.dtext(ax, x if d == 1950 else x + w / 2, y0 - 9, f"{d}s", size=15, color=style.FG2,
                    ha="left" if d == 1950 else "center")
        edge[d] = (x, x + w)
        x += w
    # its first 142 months, drawn larger
    k = 826 / (count[1950] + count[1960])
    y1, h1 = 112, 42
    for a, b in ((edge[1950][0], x0), (edge[1960][1], x0 + 826)):
        ax.plot([a, b], [y0 + h0 + 3, y1 - 3], color=style.DIM, lw=1.0 * style.PX_PT, ls=(0, (4, 4)))
    xm = {}
    x = x0
    for d in (1950, 1960):
        w = count[d] * k
        block(x, y1, w, h1, d, 16, f"{count[d]} months" if d == 1950 else f"1960s: {count[d]} months")
        xm[d] = x + w / 2
        x += w
    y2 = y1 + h1 + 14
    for d, mean in ((1950, m50), (1960, m60)):
        ax.plot([xm[d], xm[d]], [y1 + h1, y2 + 14], color=style.FG, lw=1.6 * style.PX_PT)
        ax.plot(xm[d], y1 + h1, "o", ms=7 * style.PX_PT, color=style.FG, zorder=5)
        style.dtext(ax, xm[d], y2 + 60, f"mean {mean:.3f} ppm", size=16, kind="bold", ha="center")
    # the gap in its two halves, met where the 1950s end: half of 22 months and half of 120
    half = {d: count[d] / 2 for d in (1950, 1960)}
    edge60 = xm[1950] + half[1950] * k
    for a, b, d in ((xm[1950], edge60, 1950), (edge60, xm[1960], 1960)):
        style.darrow(ax, (a + 3, y2 + 14), (b - 3, y2 + 14), tone=style.C2, both=True)
        style.dtext(ax, (a + b) / 2, y2 + 8, f"{half[d]:.0f}", size=15, kind="bold", color=style.C2, ha="center")
    ax.plot([edge60, edge60], [y1 + h1, y2 + 20], color=style.C2, lw=1.4 * style.PX_PT)
    style.dtext(ax, (xm[1950] + xm[1960]) / 2, y2 + 38, f"{change:.2f} ppm over {half[1950]:.0f} + {half[1960]:.0f} = {gap:.0f} months",
                size=16, kind="bold", color=style.C2, ha="center")
    style.save(fig, "viz_p04_decades")


# ---- slide 11 -------------------------------------------------------------------------

def _command_starts():
    """The shell starts python, python reads rise.py from the top, the
    output returns to the terminal."""
    out = num("run.rise_py")
    means = yearly_means()
    r1, r2 = rises(means)
    assert out == f"{len(AVERAGE)} {r1:.2f} {r2:.2f}", f"p4.json run.rise_py: {out}"
    fig, ax = style.diagram(846, 176)
    # the terminal
    style.dbox(ax, 12, 34, 262, 118)
    style.dtext(ax, 12, 22, "the terminal: the shell", size=15, color=style.FG2)
    style.dcode(ax, 30, 76, "$ python rise.py", size=15)
    style.dcode(ax, 30, 122, out, size=15, color=style.C1)
    # python
    style.dbox(ax, 384, 54, 150, 78, "python", tone=style.ACCENT, sub="a program", mono=True)
    # the script
    style.dbox(ax, 644, 34, 190, 118)
    style.dtext(ax, 644, 22, "a text file of steps", size=15, color=style.FG2)
    style.dcode(ax, 662, 64, "rise.py", size=15, bold=True)
    for k, width in enumerate((112, 138, 84)):
        y = 86 + 20 * k
        ax.plot([676, 676 + width], [y, y], color=style.DIM, lw=3.2 * style.PX_PT,
                solid_capstyle="round")
    style.darrow(ax, (660, 80), (660, 138), tone=style.FG2, lw=1.3, head=7)
    # arrows
    style.darrow(ax, (282, 71), (376, 71))
    style.dtext(ax, 329, 62, "starts", size=15, ha="center")
    style.darrow(ax, (376, 117), (282, 117))
    style.dtext(ax, 329, 139, "output", size=15, ha="center")
    style.darrow(ax, (542, 93), (636, 93))
    style.dtext(ax, 589, 84, "reads", size=15, ha="center")
    style.dtext(ax, 589, 115, "from the top", size=14, color=style.FG2, ha="center")
    style.save(fig, "viz_p04_command_starts")


# ---- slide 42 -------------------------------------------------------------------------

def _chip(ax, x, y, text, *, tone=None):
    """A name in code type on a small plate; returns the x after it."""
    w = 8.5 * len(text) + 18
    style.dbox(ax, x, y, w, 28, tone=tone, r=5)
    style.dcode(ax, x + w / 2, y + 14, text, size=14, ha="center", va="center")
    return x + w + 8


def _import_places():
    """The three places import searches, in order, each with what the deck
    finds there; a name in none of them ends the program."""
    error = num("py.module_not_found_numpy").split(":")[0]
    assert error == "ModuleNotFoundError"
    fig, ax = style.diagram(846, 236)
    places = (("the script's folder", "", ("co2.py",)),
              ("the standard library", "comes with Python", ("math", "csv")),
              ("the installed packages", "of this environment", ("pip",)))
    w, gap, top, h = 252, 44, 8, 132
    for k, (name, sub, found) in enumerate(places):
        x = 1 + k * (w + gap)
        style.dbox(ax, x, top, w, h)
        style.dtext(ax, x + 16, top + 40, str(k + 1), size=30, kind="bold", color=style.C1)
        style.dtext(ax, x + 46, top + 30, name, size=16, kind="bold")
        if sub:
            style.dtext(ax, x + 46, top + 51, sub, size=14, color=style.FG2)
        cx = x + 16
        for item in found:
            cx = _chip(ax, cx, top + h - 46, item)
        if k:
            style.darrow(ax, (x - gap + 5, top + h / 2), (x - 5, top + h / 2))
    x3 = 1 + 2 * (w + gap)
    style.darrow(ax, (x3 + w / 2, top + h + 6), (x3 + w / 2, top + h + 38), tone=style.WARN)
    style.dbox(ax, x3, top + h + 44, w, 40, tone=style.WARN)
    style.dcode(ax, x3 + w / 2, top + h + 64, error, size=14, ha="center", va="center")
    style.dtext(ax, x3 - 14, top + h + 64, "a name found in none of the three:", size=15,
                color=style.FG2, ha="right", va="center")
    style.save(fig, "viz_p04_import_places")


# ---- slide 44 -------------------------------------------------------------------------

def _folder(ax, x, y, w, h, name, python, packages, *, tone=None):
    """A folder: a tab with its name, a python and its packages inside."""
    edge = tone or style.HAIR
    lw = (1.6 if tone else 1.0) * style.PX_PT
    tab = 8.6 * len(name) + 30
    fill = style._tint(tone, 0.10) if tone else style._over("rgba(255, 255, 255, 0.03)", style.BG)
    ax.add_patch(Rectangle((x, y), tab, 30, fc=fill, ec=edge, lw=lw))
    ax.add_patch(Rectangle((x, y + 26), w, h - 26, fc=fill, ec=edge, lw=lw))
    ax.add_patch(Rectangle((x + lw / 2, y + 24), tab - lw, 6, fc=fill, ec="none", lw=0))
    style.dcode(ax, x + tab / 2, y + 15, name, size=15, bold=True, ha="center", va="center")
    style.dtext(ax, x + 16, y + 60, "python", size=14, color=style.FG2, va="center")
    _chip(ax, x + 92, y + 46, python, tone=style.C1)
    style.dtext(ax, x + 16, y + 106, "packages", size=14, color=style.FG2, va="center")
    cx = x + 92
    for item in packages:
        cx = _chip(ax, cx, y + 92, item)
    style.dtext(ax, cx + 2, y + 106, "…", size=16, color=style.FG2, va="center")


def _environments():
    """Two folders, base and analysis, each with its own python and its own
    packages."""
    version = ".".join(num("python.version").split(".")[:2])
    assert f"python {version}." in num("conda.python_only_env") and "pip" in num("conda.python_only_env")
    fig, ax = style.diagram(846, 152)
    _folder(ax, 8, 8, 396, 136, "base", "python", ("conda", "pip"))
    _folder(ax, 442, 8, 396, 136, "analysis", f"python {version}", ("pip",), tone=style.ACCENT)
    style.save(fig, "viz_p04_environments")


FIGURES = {
    "viz_p04_co2_record": _co2_record,
    "viz_p04_co2_record_first": _co2_record_first,
    "viz_p04_command_starts": _command_starts,
    "viz_p04_months_grid": _months_grid,
    "viz_p04_months_grid_years": _months_grid_years,
    "viz_p04_decades": _decades,
    "viz_p04_co2_rate": _co2_rate,
    "viz_p04_import_places": _import_places,
    "viz_p04_environments": _environments,
}
