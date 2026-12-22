"""Static figures of P12, "Reproducible Workflows and Tests" (course 2027).

Family p12: public/figures/viz_p12_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p12

Every number comes from lectures/content/data2027/: the week's numbers
(p12.json), the chain of files and scripts (p12_chain.json), the two yearly
series on their own baselines (p12_two_teams.json), the table the chain
writes, both series on 1961-1990 (p12_anomalies.csv), and the tolerance of
the tests (p12_tests.json). Each mean, line and miss is recomputed here from
the series and compared with p12.json; a difference stops the build (_same,
_need).

The colours keep one role through the week, the same as the TwoTeams demo:
GISTEMP in C1, HadCRUT5 in C2 (a series, its reference period, its files in
the chain); a script, the step of a chain, in C3; OK and WARN only for a
comparison that passes or fails; the two packages asked for in the accent.

The slide of each figure: chain "The Analysis as a Chain of Files";
baseline "The Baseline: the Mean of a Reference Period"; two_teams_trend
"The Trend: the Slope of a Line Through 1970-2025"; tolerance "The Size of
the Difference Between the Computed Mean and 1.0475"; packages "Two Packages
Asked For, and the Packages They Bring"; chain_parallel "The Difference of
the Trends from a Fresh Clone". chain and chain_parallel are one
layout (_chain) on two widths: the second marks the two yearly steps, which
no arrow joins.
"""
import csv
import json
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.textpath import TextPath

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p12.json").read_text())["numbers"]
CHAIN = json.loads((DATA / "p12_chain.json").read_text())
TEAMS = json.loads((DATA / "p12_two_teams.json").read_text())
TESTS = json.loads((DATA / "p12_tests.json").read_text())
with open(DATA / "p12_anomalies.csv", newline="") as _f:
    ANOM = [(int(r["year"]), float(r["gistemp"]), float(r["hadcrut5"])) for r in csv.DictReader(_f)]

FG, FG2, DIM, HAIR = style.FG, style.FG2, style.DIM, style.HAIR
GIS = style.C1         # GISTEMP (NASA): its series, its reference period, its files
HAD = style.C2         # HadCRUT5 (Met Office): the same
STEP = style.C3        # a script, the step of a chain
ASKED = style.ACCENT   # a package asked for
PT = style.PX_PT       # one slide pixel in points
T = 14                 # the smallest type of a diagram, the slide's code size

FULL_W = 830           # under a title, the whole width
SIDE_W = 544           # the wide column of a grid-side
CHAIN_H = 330
# the plots, in inches (90 px of the slide each): the box the slide leaves each,
# measured on the built deck, less the 10 px that save() adds around a plot
BASELINE_IN = (9.28, 3.85)      # slide 13, 847 x 359 px
TREND_IN = (6.05, 4.20)         # slide 16, 555 x 388 px, the figure column of a grid-side
TOLERANCE_IN = (9.28, 3.22)     # slide 27, 847 x 303 px
PACKAGES_H = 280                # slide 38, 847 x 280 px

ANOMALY = "temperature anomaly (°C)"


def num(key):
    return NUM[key]["value"]


def _need(ok, what):
    """Stop if what is drawn is not what the data files hold."""
    if not ok:
        raise AssertionError(f"p12_figures: {what} does not agree with data2027/p12*")


def _same(computed, key, tol=1e-9, pick=None):
    """Stop if a number computed here is not the number of p12.json."""
    stored = num(key) if pick is None else pick(num(key))
    if abs(float(computed) - float(stored)) > tol:
        raise AssertionError(f"p12_figures: {key} is {stored} in p12.json, computed {computed}")
    return computed


def fit_line(x, y):
    """Least squares of y = a x + b: a, b and the scatter about the line."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    xm, ym = x.mean(), y.mean()
    a = float(((x - xm) * (y - ym)).sum() / ((x - xm) ** 2).sum())
    b = float(ym - a * xm)
    scatter = math.sqrt(float(((y - a * x - b) ** 2).sum()) / (len(x) - 2))
    return a, b, scatter


# ---- the chain of files (slides 8 and 53) ------------------------------------------------

def _tw(s, size=T, kind="mono"):
    """The width of s in slide pixels."""
    return TextPath((0, 0), s.replace(" ", "n"), size=size * PT,
                    prop=style.diagram_font(kind)).get_extents().width / PT


def _step(script):
    """The step of p12_chain.json that runs scripts/<script>."""
    found = [s for s in CHAIN["steps"] if s["script"] == f"scripts/{script}"]
    _need(len(found) == 1, f"the step {script}")
    return found[0]


FILE_W, FILE_H, PILL_H = 196, 30, 26


def _chain(name, w, *, dx, tx, marked=None, key=False):
    """The seven files as boxes and the five scripts as pills, top to bottom:
    the two raw files, their yearly steps and tables side by side, then
    baseline.py, anomalies.csv, trend.py and plot.py. Every arrow is an
    input or an output of p12_chain.json. marked: the scripts drawn in the
    step's colour (all five when None); the others stay plain."""
    steps = CHAIN["steps"]
    _need(len(steps) == 5 and len(CHAIN["files"]) == 7 and len(CHAIN["raw"]) == 2,
          "five scripts, seven files, two of them raw")
    yg, yh, base, trend, plot = (_step(s) for s in (
        "yearly_gistemp.py", "yearly_hadcrut.py", "baseline.py", "trend.py", "plot.py"))
    _need(yg["inputs"] == ["data/raw/gistemp.csv"] and yh["inputs"] == ["data/raw/hadcrut5.csv"]
          and base["inputs"] == [yg["output"], yh["output"]]
          and trend["inputs"] == [base["output"]]
          and plot["inputs"] == [base["output"], trend["output"]]
          and yg["output"] not in yh["inputs"] and yh["output"] not in yg["inputs"],
          "the inputs and outputs of the five steps")
    _need(sorted(CHAIN["files"]) == sorted(CHAIN["raw"] + [s["output"] for s in steps])
          and all(f.startswith("results/") for f in (s["output"] for s in steps)),
          "every file outside data/raw/ is written by a step into results/")

    fig, ax = style.diagram(w, CHAIN_H)
    cx = w / 2
    rows = dict(raw=2, yearly=52, table=96, base=152, anom=198, trend=252, tail=298)
    place = {}                       # name -> (centre x, top y, width, height)

    def file(path, x, row, tone=None):
        _need(_tw(path) <= FILE_W - 10, f"the name {path} in its box")
        style.dbox(ax, x - FILE_W / 2, rows[row], FILE_W, FILE_H, tone=tone, r=5)
        style.dcode(ax, x, rows[row] + 20, path, ha="center")
        place[path] = (x, rows[row], FILE_W, FILE_H)

    def pill(step, x, row):
        script = step["script"].split("/", 1)[1]
        on = marked is None or script in marked
        pw = _tw(script, kind="monobold") + 26
        style.dbox(ax, x - pw / 2, rows[row], pw, PILL_H, tone=STEP if on else None, r=PILL_H / 2)
        style.dcode(ax, x, rows[row] + 18, script, bold=True, ha="center", color=FG if on else FG2)
        place[step["script"]] = (x, rows[row], pw, PILL_H)

    def arrow(a, b, *, at=None, to=None):
        """From the foot of a to the head of b; at, to: the x where it leaves
        and arrives, or "left"/"right" for the middle of that side."""
        (ax_, ay, aw, ah), (bx, by, bw, bh) = place[a], place[b]
        if at == "left":
            p = (ax_ - aw / 2 - 3, ay + ah / 2)
        elif at == "right":
            p = (ax_ + aw / 2 + 3, ay + ah / 2)
        else:
            p = (ax_ if at is None else at, ay + ah + 3)
        if to == "left":
            q = (bx - bw / 2 - 4, by + bh / 2)
        else:
            q = (bx if to is None else to, by - 4)
        style.darrow(ax, p, q, tone=FG2, head=8)

    file(yg["inputs"][0], cx - dx, "raw", GIS)
    file(yh["inputs"][0], cx + dx, "raw", HAD)
    pill(yg, cx - dx, "yearly")
    pill(yh, cx + dx, "yearly")
    file(yg["output"], cx - dx, "table", GIS)
    file(yh["output"], cx + dx, "table", HAD)
    pill(base, cx, "base")
    file(base["output"], cx, "anom")
    pill(trend, cx - tx, "trend")
    file(trend["output"], cx - tx, "tail")
    pill(plot, cx, "tail")
    file(plot["output"], cx + tx, "tail")

    for s in (yg, yh):
        arrow(s["inputs"][0], s["script"])
        arrow(s["script"], s["output"])
    half = place[base["script"]][2] / 2 - 14
    arrow(yg["output"], base["script"], at=cx - dx + 40, to=cx - half)
    arrow(yh["output"], base["script"], at=cx + dx - 40, to=cx + half)
    arrow(base["script"], base["output"])
    arrow(base["output"], trend["script"], at="left", to=cx - tx + 14)
    arrow(trend["script"], trend["output"])
    arrow(base["output"], plot["script"])
    arrow(trend["output"], plot["script"], at="right", to="left")
    arrow(plot["script"], plot["output"], at="right", to="left")
    drawn = 2 + 2 + 2 + 1 + 1 + 1 + 1 + 2 - 1 + 1     # one per input and one per output
    _need(drawn == sum(len(s["inputs"]) + 1 for s in steps), "one arrow per input and per output")

    if key:
        style.dbox(ax, 2, 6, 34, 22, r=4)
        style.dtext(ax, 46, 22, "a file", size=T, color=FG2)
        style.dbox(ax, 2, 40, 34, 22, tone=STEP, r=11)
        style.dtext(ax, 46, 56, "a script", size=T, color=FG2)
    style.save(fig, name)


# ---- slide 13: the baseline ----------------------------------------------------------------

def _baseline():
    """GISTEMP's yearly values 1880-2025 as NASA publishes them; the years
    1951-1980 shaded with their mean, 0.00, and the years 1961-1990 shaded
    with theirs, +0.10."""
    _need(TEAMS["columns"][:2] == ["year", "gistemp_own"], "the columns of p12_two_teams.json")
    years = np.array([r[0] for r in TEAMS["rows"]])
    y = np.array([r[1] for r in TEAMS["rows"]], float)
    _need(len(years) == num("gistemp_years_kept") == 146 and years[0] == 1880 and years[-1] == 2025,
          "the 146 years 1880-2025")

    def mean(a, b):
        sel = (years >= a) & (years <= b)
        _need(sel.sum() == 30, f"the 30 years {a}-{b}")
        return float(y[sel].mean())
    m51 = _same(mean(1951, 1980), "gistemp_mean_1951_1980")
    m61 = _same(mean(1961, 1990), "gistemp_mean_1961_1990")
    _need(style.signed(m51) == "0.00" and style.signed(m61) == "+0.10", "the means 0.00 and +0.10")

    fig, ax = plt.subplots(figsize=BASELINE_IN)
    lo, hi = -0.62, 1.42
    # each reference period: a band over half the height, so that the twenty
    # shared years show both tones
    ax.add_patch(Rectangle((1950.5, lo), 30, 0 - lo, fc=GIS, alpha=0.20, lw=0, zorder=0))
    ax.add_patch(Rectangle((1960.5, 0), 30, hi, fc=HAD, alpha=0.20, lw=0, zorder=0))
    ax.plot(years, y, "-", color=FG2, lw=0.8, zorder=2)
    ax.plot(years, y, "o", color=FG, ms=3.6, zorder=3)
    ax.plot([1950.5, 1980.5], [m51, m51], color=GIS, lw=2.6, zorder=4)
    ax.plot([1960.5, 1990.5], [m61, m61], color=HAD, lw=2.6, zorder=4)
    ax.text(1951.5, lo + 0.08, f"1951–1980\nmean {style.signed(m51)} °C", color=GIS,
            fontsize=ex.TEXT_PT, ha="left", va="bottom", linespacing=1.3)
    ax.text(1961.5, hi - 0.08, f"1961–1990\nmean {style.signed(m61)} °C", color=HAD,
            fontsize=ex.TEXT_PT, ha="left", va="top", linespacing=1.3)
    ax.set(xlabel="year", ylabel=f"{ANOMALY}, GISTEMP", xlim=(1876, 2029), ylim=(lo, hi))
    style.save(fig, "viz_p12_baseline")


# ---- slide 16: the trend -------------------------------------------------------------------

def _two_teams_trend():
    """Both series on the baseline 1961-1990, 1880-2025, with the line fitted
    to each over 1970-2025, and the two largest misses of GISTEMP's line:
    2024 above, 1993 below."""
    years = np.array([r[0] for r in ANOM])
    _need(len(years) == num("years_in_both") == 146, "the 146 years of anomalies.csv")
    series = {"GISTEMP": (np.array([r[1] for r in ANOM]), GIS, "o", "gistemp"),
              "HadCRUT5": (np.array([r[2] for r in ANOM]), HAD, "D", "hadcrut")}
    fitted = years >= 1970
    _need(fitted.sum() == num("trend_years") == 56, "the 56 years 1970-2025")

    fig, ax = plt.subplots(figsize=TREND_IN)
    lines = {}
    for name, (y, colour, marker, key) in series.items():
        a, b, scatter = fit_line(years[fitted], y[fitted])
        _same(10 * a, f"trend_{key}")
        _same(scatter, f"trend_{key}_scatter")
        y1970 = _same(a * 1970 + b, f"line_{key}_1970")
        y2025 = _same(a * 2025 + b, f"line_{key}_2025")
        lines[name] = (a, b)
        _need(f"{name} 1970-2025" in num("trends_txt")
              and f"line {y1970:+.3f} °C in 1970, {y2025:+.3f} °C in 2025" in num("trends_txt"),
              f"the line of {name} in trends.txt")
        ms = 3.6 if marker == "o" else 3.0
        ax.plot(years[~fitted], y[~fitted], marker, color=colour, ms=ms, alpha=0.45, mew=0, zorder=3)
        ax.plot(years[fitted], y[fitted], marker, color=colour, ms=ms, mew=0, zorder=4)
        ax.plot([1970, 2025], [y1970, y2025], color=colour, lw=2.0, zorder=5, marker=marker, ms=5,
                markevery=[], label=f"{name}: {style.signed(y1970, 3)} °C in 1970, "
                                    f"{style.signed(y2025, 3)} °C in 2025")
    # the largest misses of GISTEMP's line
    y, (a, b) = series["GISTEMP"][0], lines["GISTEMP"]
    miss = y - (a * years + b)
    up, down = int(np.argmax(np.where(fitted, miss, -9))), int(np.argmin(np.where(fitted, miss, 9)))
    for k, key, dx, dy, ha, va in ((up, "gistemp_largest_miss_above", -2.5, 0.05, "right", "bottom"),
                                   (down, "gistemp_largest_miss_below", 3, -0.05, "left", "top")):
        _need(int(years[k]) == num(key)["year"], f"the year of {key}")
        _same(miss[k], key, pick=lambda v: v["value"])
        ax.plot([years[k]] * 2, [a * years[k] + b, y[k]], color=FG, lw=1.6, zorder=6)
        ax.plot(years[k], y[k], "o", ms=6.5, mfc="none", mec=FG, mew=1.2, zorder=7)
        ex.halo(ax.text(years[k] + dx, y[k] + dy, f"{int(years[k])}: {style.signed(miss[k])} °C",
                        color=FG, fontsize=ex.TEXT_PT, ha=ha, va=va, zorder=8))
    _need(int(years[up]) == 2024 and style.signed(miss[up]) == "+0.26"
          and int(years[down]) == 1993 and style.signed(miss[down]) == f"{style.MINUS}0.16",
          "the misses of 2024 and 1993")
    ax.legend(loc="upper left", fontsize=11, handlelength=1.5, title="line fitted to 1970–2025",
              alignment="left")
    ax.set(xlabel="year", ylabel=f"{ANOMALY}, baseline 1961–1990", xlim=(1876, 2029),
           ylim=(-0.72, 1.72))
    style.save(fig, "viz_p12_two_teams_trend")


# ---- slide 27: the tolerance ---------------------------------------------------------------

def _sci(x):
    """2.2 × 10⁻¹⁶, 10⁻⁹, 0.35."""
    if x >= 0.01:
        return f"{x:.2f}"
    p = math.floor(math.log10(x))
    m = x / 10 ** p
    power = f"$10^{{{style.MINUS}{-p}}}$"
    return power if abs(m - 1) < 1e-12 else f"{m:.1f} × {power}"


def _tolerance():
    """One logarithmic axis from 10^-16 to 1 with four sizes of a difference:
    the computed mean against 1.0475, the tolerance, the last digit written
    of 1.0475, a mean divided by N - 1. Left of the tolerance the comparison
    passes, right of it it fails."""
    rounding = num("four_mean_minus_10475")
    tol = TESTS["tolerance"]
    expected = num("four_mean_311")          # the text "1.0475"
    last_digit = 10.0 ** -len(expected.partition(".")[2])
    mistake = num("four_mean_nminus1_error")
    _need(expected == "1.0475" and last_digit == 1e-4 and tol == 1e-9
          and f"{rounding:.1e}" == "2.2e-16" and f"{mistake:.2f}" == "0.35"
          and abs(float(num("four_mean_312plus")) - float(expected)) == rounding
          and abs(abs(num("four_mean_nminus1") - 1.0475) - mistake) < 1e-12
          and abs(tol / rounding / num("tolerance_over_rounding") - 1) < 1e-9
          and rounding <= tol < last_digit < mistake,
          "the four sizes 2.2e-16, 1e-9, 1e-4, 0.35")
    marks = [(rounding, "the computed mean\nagainst 1.0475", style.OK),
             (tol, "the tolerance", FG),
             (last_digit, "the last digit\nwritten of 1.0475", style.WARN),
             (mistake, "a mean divided\nby $N$ − 1", style.WARN)]

    fig, ax = plt.subplots(figsize=TOLERANCE_IN)
    lo, hi = 10 ** -16.6, 10 ** 0.6
    ax.set_xscale("log")
    ax.set(xlim=(lo, hi), ylim=(0, 1))
    ax.axvspan(lo, tol, color=style.OK, alpha=0.14, lw=0, zorder=0)
    ax.axvspan(tol, hi, color=style.WARN, alpha=0.14, lw=0, zorder=0)
    ax.text(math.sqrt(1e-16 * tol), 0.10, "passes", color=style.OK, fontsize=14, ha="center",
            va="center")
    ax.text(math.sqrt(tol * 1.0), 0.10, "fails", color=style.WARN, fontsize=14, ha="center",
            va="center")
    for x, text, colour in marks:
        top = 0.56
        ax.plot([x, x], [0, top], color=colour, lw=2.0 if x == tol else 1.6, zorder=3,
                ls="-", solid_capstyle="butt")
        if x != tol:
            ax.plot(x, top, "o", ms=7, color=colour, zorder=4)
        ax.text(x, top + 0.07, _sci(x), color=colour, fontsize=14, ha="center", va="bottom")
        ax.text(x, top + 0.205, text, color=FG, fontsize=ex.TEXT_PT, ha="center", va="bottom",
                linespacing=1.25)
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.yaxis.set_visible(False)
    powers = range(-16, 1)
    ax.set_xticks([10.0 ** p for p in powers],
                  [f"$10^{{{style.MINUS}{-p}}}$" if p % 2 == 0 and p else ("1" if p == 0 else "")
                   for p in powers])
    ax.xaxis.set_minor_locator(plt.NullLocator())
    ax.tick_params(axis="x", direction="out", top=False)
    ax.set_xlabel("size of the difference (°C), each mark ten times the one before")
    style.save(fig, "viz_p12_tolerance")


# ---- slide 38: the packages ----------------------------------------------------------------

def _packages():
    """One square per package of an environment made from python=3.14 and
    matplotlib-base=3.11: 80 on macOS and on Windows, 86 on Linux; the two
    asked for in the accent."""
    counts = num("packages_python314_mpl311")
    versions = num("packages_python314_mpl311_versions")
    _need(counts == {"osx-arm64": 80, "osx-64": 80, "win-64": 80, "linux-64": 86}
          and all({"python", "matplotlib-base"} <= set(v) for v in versions.values()),
          "80 packages on macOS and Windows, 86 on Linux, the two asked for among them")
    asked = ["python", "matplotlib-base"]
    systems = [("macOS", counts["osx-arm64"]), ("Windows", counts["win-64"]),
               ("Linux", counts["linux-64"])]
    side, pitch, per_row = 15, 19, 43
    _need(max(c for _, c in systems) <= 2 * per_row, "two rows of squares per system")
    w = FULL_W
    x0 = (w - (per_row * pitch - (pitch - side))) / 2
    fig, ax = style.diagram(w, PACKAGES_H)
    grey = style._tint(FG, 0.30)

    def square(x, y, on):
        ax.add_patch(Rectangle((x, y), side, side, fc=ASKED if on else grey, lw=0))

    square(x0, 3, True)
    style.dtext(ax, x0 + side + 8, 16, "asked for:", size=T, color=FG2)
    xk = x0 + side + 8 + _tw("asked for: ", kind="sans")
    style.dcode(ax, xk, 16, f"{asked[0]}=3.14  {asked[1]}=3.11", color=ASKED, bold=True)
    xg = xk + _tw(f"{asked[0]}=3.14  {asked[1]}=3.11", kind="monobold") + 40
    square(xg, 3, False)
    style.dtext(ax, xg + side + 8, 16, "brought by them", size=T, color=FG2)
    for k, (name, count) in enumerate(systems):
        top = 50 + 81 * k
        style.dtext(ax, x0, top + 14, name, size=16, kind="bold")
        style.dtext(ax, x0 + 92, top + 14, f"{count} packages: {len(asked)} asked for, "
                                          f"{count - len(asked)} brought", size=T, color=FG2)
        for j in range(count):
            square(x0 + pitch * (j % per_row), top + 26 + pitch * (j // per_row), j < len(asked))
    style.save(fig, "viz_p12_packages")


FIGURES = {
    "viz_p12_chain": lambda: _chain("viz_p12_chain", FULL_W, dx=190, tx=190, key=True),
    "viz_p12_baseline": _baseline,
    "viz_p12_two_teams_trend": _two_teams_trend,
    "viz_p12_tolerance": _tolerance,
    "viz_p12_packages": _packages,
    "viz_p12_chain_parallel": lambda: _chain(
        "viz_p12_chain_parallel", SIDE_W, dx=136, tx=173,
        marked={"yearly_gistemp.py", "yearly_hadcrut.py"}),
}
