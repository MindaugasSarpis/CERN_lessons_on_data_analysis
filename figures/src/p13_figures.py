"""Static figures of P13, "From a Laptop to the Grid" (course 2027).

Family p13: public/figures/viz_p13_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p13

The histograms are counted here from the 91 583 rows of
lectures/workbook/docs/data/D0_KPi.csv (LHCb, CERN Open Data record 401) and
compared with what the week's data script wrote to
lectures/content/data2027/ (p13.json, p13_pt.json, p13_d0_trigger.json); the
trigger rates come from p13_trigger_rates.json, the four times from
p13_overhead.json, the law's predicted and measured times from
p13_amdahl.json. A difference stops the build (_same, _need).

Colours, the same in every figure of the week and in its demos: what a cut
or a trigger keeps, the signal window and the part of a run that splits in
C1; the random pairs and the bunches of the second beam in C2; graphics
cards in C3; CPUs in C5; the part that does not split, the sidebands and the
reference lines in the dim grey. The sum timed (three_ways and the demo
ProcessOverhead): the loop C1, four processes C2, one array operation C4
(not C3: mint is --mark, the one item a figure reads out).

The slide of each figure:
  cut_before_after  A Cut on PT Keeps 3649 of 91 583 Candidates
  bunch_crossings   Bunches Cross Every 25 ns
  collision_path    The Trigger Chains of ATLAS, CMS and LHCb
  pt, pt_hist       Transverse Momentum: the Column PT
  d0_window         The D0 Peak on a Background of Random Pairs
  error_bar         The +- of a Kept Share
  pt_low            69 of 91 583 Candidates Lie Below 2500 MeV/c
  three_ways        The Sum of PT Timed Four Ways on One Machine
  law_times_0|1|2   The Law's Times for Four and Eight Processes (one per click)
  amdahl_bar        A Run of 100 s, of Which 95 s Split
  amdahl_bar_12     The Same Run on 12 Cores
  move_1tb          Time to Move One Terabyte
  light             The Limit Set by Light
  batch             What a Batch System Does
  tiers             The Worldwide LHC Computing Grid
  job_to_data       The Job Goes to the Data
  collision_to_plot One LHCb Collision, from the Detector to a Plot
  first_website     The First Website: info.cern.ch (For the Curious)
"""
import csv
import functools
import json
import math

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
CSV = style.ROOT / "lectures" / "workbook" / "docs" / "data" / "D0_KPi.csv"
NUM = json.loads((DATA / "p13.json").read_text())["numbers"]
CUTS = json.loads((DATA / "p13_d0_trigger.json").read_text())
RATES = json.loads((DATA / "p13_trigger_rates.json").read_text())
OVERHEAD = json.loads((DATA / "p13_overhead.json").read_text())
LAW = json.loads((DATA / "p13_amdahl.json").read_text())
PT_HIST = json.loads((DATA / "p13_pt.json").read_text())

FG, FG2, DIM = style.FG, style.FG2, style.DIM
KEPT = style.C1        # kept by a cut or a level; the signal window; what splits
PAIRS = style.C2       # random pairs; the second beam
GPU = style.C3
ARRAY = style.C4       # one array operation, in the figure of the four times and in ProcessOverhead
CPU = style.C5
FPGA = style.C1
PX = style.PX_PT       # one slide pixel in points

FULL_W = 846           # a slide's content width
M_LABEL = r"$m(K^{-}\pi^{+})$ (MeV/$c^{2}$)"
PT_LABEL = r"$p_\mathrm{T}$ (MeV/$c$)"
PER_2 = "candidates per 2 MeV/$c^{2}$"
PER_250 = "candidates per 250 MeV/$c$"


def num(key):
    return NUM[key]["value"]


def _need(ok, what):
    """Stop if what is drawn is not what the data files hold."""
    if not ok:
        raise AssertionError(f"p13_figures: {what} does not agree with data2027/p13*")


def _same(computed, key, tol=1e-9):
    """Stop if a number computed here is not the number of p13.json."""
    if abs(float(computed) - float(num(key))) > tol:
        raise AssertionError(f"p13_figures: {key} is {num(key)} in p13.json, computed {computed}")
    return computed


@functools.cache
def table():
    """The columns M and PT of the file."""
    with open(CSV, newline="") as f:
        rows = list(csv.reader(f))[1:]
    m = np.array([float(r[0]) for r in rows])
    pt = np.array([float(r[1]) for r in rows])
    _same(len(m), "rows")
    return m, pt


def cut_row(cut):
    return next(c for c in CUTS["cuts"] if c["cut"] == cut)


# ---- the cut, before and after ---------------------------------------------------------

def _cut_before_after():
    """The masses of all candidates and of those with PT above 6000 MeV/c,
    1816-1914 in bins of 2: on the left on one count axis, on the right the
    kept ones on an axis of their own."""
    m, pt = table()
    kept = pt > 6000
    _same(int(kept.sum()), "cut6000_kept")
    edges = np.arange(1816, 1914.001, 2)
    h_all, _ = np.histogram(m, edges)
    h_cut, _ = np.histogram(m[kept], edges)
    _same(len(h_all), "mass_bins")
    _need(h_all.sum() == num("rows_in_mass_range"), "the rows of 1816-1914")
    fig, (left, right) = plt.subplots(1, 2, figsize=ex.WIDE)
    left.stairs(h_all, edges, fill=True, color=FG, alpha=0.13, lw=0)
    left.stairs(h_all, edges, color=FG, lw=1.4)
    for ax in (left, right):
        ax.stairs(h_cut, edges, fill=True, color=KEPT, alpha=0.40, lw=0, zorder=3)
        ax.stairs(h_cut, edges, color=KEPT, lw=1.4, zorder=4)
        ax.set(xlim=(1816, 1914), xlabel=M_LABEL, ylabel=PER_2)
        ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    left.set_ylim(0, 4300)
    right.set_ylim(0, 270)
    _need(h_all.max() < 4300 and h_cut.max() < 270, "the ranges of the two count axes")
    left.text(1818, 4060, "all candidates", color=FG, fontsize=ex.TEXT_PT, va="top")
    left.text(1912, 260, r"$p_\mathrm{T}$ > 6000 MeV/$c$", color=KEPT, fontsize=ex.TEXT_PT,
              ha="right", va="bottom")
    right.text(1818, 255, "kept: $p_\\mathrm{T}$ > 6000 MeV/$c$,\nthe same bars, enlarged",
               color=KEPT, fontsize=ex.TEXT_PT, va="top", linespacing=1.3)
    style.save(fig, "viz_p13_cut_before_after")


# ---- bunches ---------------------------------------------------------------------------

def _bunch_crossings():
    """Three moments 25 ns apart: the next pair of bunches is at the crossing
    point each time. Only bunches on their way in are drawn."""
    step = RATES["bunch_spacing_ns"]
    _need(step == 25 and RATES["bunch_crossings_hz"] == 40_000_000 == round(1e9 / step),
          "25 ns and 40 MHz")
    w, h = 554, 383
    fig, ax = style.diagram(w, h)
    cx, gap = 318, 78
    ax.plot([cx, cx], [48, 300], color=DIM, lw=1.2 * PX, ls=(0, (4, 4)), zorder=1)
    style.dtext(ax, cx, 34, "crossing point", size=14, color=FG2, ha="center")
    for i, y in enumerate((88, 172, 256)):
        ax.plot([92, w - 10], [y, y], color=style.HAIR, lw=1.0 * PX, zorder=1)
        style.dtext(ax, 8, y + 6, f"{i * step} ns", size=17, kind="bold")
        for k in range(1, 3):
            for side, colour in ((-1, KEPT), (1, PAIRS)):
                x = cx + side * k * gap
                ax.add_patch(Ellipse((x, y), 38, 24, fc=style._tint(colour, 0.25), ec=colour,
                                     lw=1.6 * PX, zorder=4))
                style.dtext(ax, x, y + 5, str(i + 1 + k), size=14, ha="center", zorder=5)
                style.darrow(ax, (x - side * 22, y), (x - side * 36, y), tone=colour, head=7)
        for side, colour in ((-1, KEPT), (1, PAIRS)):
            ax.add_patch(Ellipse((cx + side * 7, y), 38, 24, fc=style._tint(colour, 0.45), ec=colour,
                                 lw=1.6 * PX, zorder=6, alpha=0.9))
        ex.halo(style.dtext(ax, cx, y + 5, str(i + 1), size=14, kind="bold", ha="center", zorder=8), 2)
    style.dtext(ax, 92, 326, "bunches of beam 1", size=14, color=KEPT)
    style.dtext(ax, w - 10, 326, "bunches of beam 2", size=14, color=PAIRS, ha="right")
    style.dtext(ax, cx, 362, "a new pair every 25 ns", size=16, ha="center")
    style.save(fig, "viz_p13_bunch_crossings")


# ---- the trigger chains ----------------------------------------------------------------

def _hz(v):
    for unit, k in (("MHz", 1e6), ("kHz", 1e3)):
        if v >= k:
            return f"{v / k:g} {unit}"
    raise ValueError(v)


def _collision_path():
    """ATLAS, CMS and LHCb: the rate in, the first level with its chip, the
    rate that goes on, the second level, what is stored."""
    e = {x["id"]: x for x in RATES["experiments"]}
    _need([_hz(e[k][f]) for k in ("atlas", "cms") for f in ("in_hz", "first_level_hz", "stored_hz")]
          == ["40 MHz", "100 kHz", "3 kHz", "40 MHz", "110 kHz", "5 kHz"]
          and (_hz(e["lhcb"]["in_hz"]), _hz(e["lhcb"]["first_level_hz"])) == ("30 MHz", "1 MHz")
          and e["lhcb"]["gpus"] == 500 and e["lhcb"]["bytes_stored_per_s"] == 10e9
          and (e["atlas"]["keep_first"], round(e["cms"]["keep_first"], -1), e["lhcb"]["keep_first"])
          == (400, 360, 30) and round(e["atlas"]["keep_second"]) == 33
          and e["cms"]["keep_second"] == 22, "the rates of the three chains")
    w, h = FULL_W, 340
    fig, ax = style.diagram(w, h)
    x_in, x1, w1, x2, w2 = 92, 206, 216, 540, 160
    for x, text, ha in ((x_in, "crossings", "left"), (x1 + w1 / 2, "first level", "center"),
                        ((x1 + w1 + x2) / 2, "go on", "center"),
                        (x2 + w2 / 2, "second level", "center"), (w - 4, "stored", "right")):
        style.dtext(ax, x, 18, text, size=14, color=FG2, ha=ha)
    rows = (("ATLAS", "40 MHz", "FPGAs", "within 2.5 µs, 1 in 400", FPGA, "100 kHz", "1 in 33", "3 kHz"),
            ("CMS", "40 MHz", "FPGAs", "within about 4 µs, 1 in 360", FPGA, "110 kHz", "1 in 22",
             "5 kHz"),
            ("LHCb", "30 MHz", "500 graphics cards", "every crossing, 1 in 30", GPU, "1 MHz",
             "stores by bytes", "10 GB/s"))
    for i, (name, rate, chip, sub, tone, on, keep2, out) in enumerate(rows):
        top = 34 + i * 104
        y = top + 42
        style.dtext(ax, 2, y + 6, name, size=18, kind="bold")
        style.dtext(ax, x_in, y - 9, rate, size=16)
        style.darrow(ax, (x_in, y + 4), (x1 - 5, y + 4), tone=FG2)
        style.dbox(ax, x1, top, w1, 84, chip, tone=tone, sub=sub, size=17)
        mid = (x1 + w1 + x2) / 2
        style.dtext(ax, mid, y - 9, on, size=16, ha="center")
        style.darrow(ax, (x1 + w1 + 5, y + 4), (x2 - 5, y + 4), tone=FG2)
        style.dbox(ax, x2, top, w2, 84, "CPUs", tone=CPU, sub=None if i == 2 else keep2, size=17)
        style.darrow(ax, (x2 + w2 + 5, y + 4), (w - 74, y + 4), tone=FG2)
        style.dtext(ax, w - 2, y + 10, out, size=17, kind="bold", ha="right")
    style.save(fig, "viz_p13_collision_path")


# ---- PT --------------------------------------------------------------------------------

def _pt():
    """The beam line, a pair's momentum from the collision, and its part
    across the beam."""
    w, h = 554, 116
    fig, ax = style.diagram(w, h)
    y = 100
    x0, x1, y1 = 150, 372, 22
    ax.plot([8, w - 8], [y, y], color=DIM, lw=1.4 * PX, zorder=1)
    style.dtext(ax, 8, y - 9, "beam", size=14, color=FG2)
    style.dtext(ax, x0 - 8, y - 9, "collision", size=14, color=FG2, ha="right")
    ax.plot(x0, y, "o", ms=8 * PX, color=FG, zorder=6)
    style.darrow(ax, (x0, y), (x1, y1), tone=FG, lw=2, head=11)
    style.dtext(ax, 236, 46, "momentum", size=15, ha="right")
    style.darrow(ax, (x1 + 8, y), (x1 + 8, y1), tone=KEPT, lw=2.4, head=11)
    style.dtext(ax, x1 + 22, 58, "PT", size=18, color=KEPT, kind="bold")
    style.dtext(ax, x1 + 22, 78, "across the beam", size=14, color=KEPT)
    style.save(fig, "viz_p13_pt")


def _hist_250(top=None):
    """The histogram of PT in bins of 250 MeV/c, checked against the script's."""
    _, pt = table()
    edges = np.asarray(PT_HIST["edges"], float)
    counts, _ = np.histogram(pt, edges)
    _need(counts.tolist() == PT_HIST["counts"], "the histogram of PT")
    if top is not None:
        k = int(np.searchsorted(edges, top))
        edges, counts = edges[:k + 1], counts[:k]
    return edges, counts


def _log_counts(ax, edges, counts, colour=FG):
    """A histogram on a logarithmic count axis: the empty bins stay empty."""
    floor = 0.5
    shown = np.where(counts > 0, counts, floor)
    ax.stairs(shown, edges, baseline=floor, fill=True, color=colour, alpha=0.22, lw=0, zorder=2)
    ax.stairs(shown, edges, baseline=floor, color=colour, lw=1.3, zorder=3)
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(mticker.LogLocator(numticks=9))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: style.thousands(v, group4=True)))
    return floor


def _pt_hist():
    """PT of every candidate, bins of 250 MeV/c, logarithmic count axis, up to
    20 000 MeV/c; the few rows above are named."""
    _, pt = table()
    edges, counts = _hist_250(20000)
    over = int((pt >= 20000).sum())
    _need(counts.sum() + over == len(pt) and round(pt.max(), -1) == num("pt_max") == 64510,
          "the rows above 20 000 MeV/c")
    fig, ax = plt.subplots(figsize=(6.15, 2.45))
    floor = _log_counts(ax, edges, counts)
    ax.text(19700, 30000, f"{over} more up to {style.thousands(num('pt_max'))} MeV/$c$", color=FG2,
            fontsize=ex.TEXT_PT, ha="right", va="top")
    ax.set(xlim=(0, 20000), ylim=(floor, 60000), xlabel=PT_LABEL, ylabel="candidates per\n250 MeV/$c$")
    ax.xaxis.set_major_locator(mticker.MultipleLocator(5000))
    ax.xaxis.set_major_formatter(style.ThousandsFormatter())
    style.save(fig, "viz_p13_pt_hist")


def _pt_low():
    """PT from 0 to 6000 MeV/c: one row at 755, 68 between 2250 and 2500,
    25 184 in the next bin."""
    _, pt = table()
    edges, counts = _hist_250(6000)
    at = dict(zip(edges[:-1].astype(int), counts))
    _same(at[2250], "pt_2250_2500"), _same(at[2500], "pt_2500_2750")
    _same(int((pt < 2500).sum()), "pt_below_2500"), _same(round(float(pt.min()), 1), "pt_min")
    _need(at[750] == 1 and counts[:9].sum() == 1, "one row below 2250 MeV/c")
    fig, ax = plt.subplots(figsize=ex.WIDE)
    floor = _log_counts(ax, edges, counts)
    low = edges[:-1] < 2500
    ax.stairs(np.where(low & (counts > 0), counts, floor)[:10], edges[:11], baseline=floor, fill=True,
              color=KEPT, alpha=0.5, lw=0, zorder=4)
    for x, y, text, colour, ha in (
            (2210, at[2250], style.thousands(at[2250]), KEPT, "right"),
            (2470, at[2500], style.thousands(at[2500]), FG, "right"),
            (875, 1.35, f"one, at {pt.min():.0f} MeV/$c$", KEPT, "center")):
        ax.text(x, y, text, color=colour, fontsize=13, ha=ha, va="center" if ha == "right" else "bottom")
    ax.set(xlim=(0, 6000), ylim=(floor, 90000), xlabel=PT_LABEL, ylabel=PER_250)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(500))
    style.save(fig, "viz_p13_pt_low")


# ---- the peak --------------------------------------------------------------------------

def _d0_window():
    """All masses in bins of 2 MeV/c² with √n bars; the window, the two
    sidebands, and the background they give: 27 814 ÷ 40 per MeV/c²."""
    m, _ = table()
    (lo, hi), (sb1, sb2) = CUTS["window"], CUTS["sidebands"]
    _need([lo, hi, *sb1, *sb2] == [1841, 1889, 1816, 1836, 1894, 1914], "the window and sidebands")

    def inside(a, b):
        return int(((m >= a) & (m < b)).sum())
    _same(inside(lo, hi), "window_seen"), _same(inside(*sb1), "sb_lo"), _same(inside(*sb2), "sb_hi")
    width = (sb1[1] - sb1[0]) + (sb2[1] - sb2[0])
    level = 2 * num("sidebands") / width
    _same(level * (hi - lo) / 2, "n_bkg_exact", 1e-6)
    edges = np.arange(1816, 1914.001, 2)
    h, _ = np.histogram(m, edges)
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    top = 4900
    ax.axvspan(lo, hi, color=KEPT, alpha=0.16, lw=0, zorder=0)
    for sb in (sb1, sb2):
        ax.axvspan(*sb, color=DIM, alpha=0.30, lw=0, zorder=0)
    ax.plot([sb1[0], sb2[1]], [level, level], color=PAIRS, lw=2, zorder=3)
    ex.count_points(ax, 0.5 * (edges[:-1] + edges[1:]), h, ms=3.6)
    ax.text((lo + hi) / 2, 0.975 * top, "signal window", color=KEPT, fontsize=ex.TEXT_PT,
            ha="center", va="top")
    for sb in (sb1, sb2):
        ax.text(sum(sb) / 2, 0.52 * top, "sideband", color=FG2, fontsize=ex.TEXT_PT, ha="center",
                va="top")
    ax.text((lo + hi) / 2, level - 130, "random pairs", color=PAIRS, fontsize=ex.TEXT_PT,
            ha="center", va="top")
    ax.set(xlim=(1814, 1916), ylim=(0, top), xlabel=M_LABEL, ylabel=PER_2)
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    style.save(fig, "viz_p13_d0_window")


# ---- the ± of a share ------------------------------------------------------------------

def _error_bar():
    """The count 3649 with its bar √3649 on the left axis; the right axis is
    the same scale divided by the 91 583 rows."""
    n, total = num("cut6000_kept"), num("rows")
    root = math.sqrt(n)
    _need(f"{root:.1f}" == "60.4" and f"{100 * n / total:.3f}" == "3.984"
          and f"{100 * root / total:.3f}" == "0.066", "3649 ± 60 and 3.984 ± 0.066%")
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.errorbar(0, n, yerr=root, fmt="o", color=KEPT, ms=10, capsize=9, elinewidth=2.4, capthick=2.4)
    for y in (n - root, n, n + root):
        ax.plot([-1, 1], [y, y], color=DIM, lw=0.9, ls=(0, (4, 4)), zorder=1)
    ax.text(-0.10, n + 5, f"{n}", color=KEPT, fontsize=14, ha="right", va="bottom")
    ax.annotate("", xy=(-0.55, n + root), xytext=(-0.55, n),
                arrowprops=dict(arrowstyle="<->", color=FG, lw=1.1, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    ax.text(-0.51, n + root / 2, r"$\sqrt{3649}$ = 60", color=FG, fontsize=13, ha="left", va="center")
    ax.text(0.10, n + 5, f"{100 * n / total:.3f}%", color=KEPT, fontsize=14, ha="left", va="bottom")
    ax.annotate("", xy=(0.45, n + root), xytext=(0.45, n),
                arrowprops=dict(arrowstyle="<->", color=FG, lw=1.1, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    ax.text(0.49, n + root / 2, f"{100 * root / total:.3f}%", color=FG, fontsize=13, ha="left",
            va="center")
    lo, hi = 3550, 3750
    ax.set(xlim=(-1, 1), ylim=(lo, hi), ylabel="candidates kept, $n$")
    ax.set_xticks([])
    ax.yaxis.set_major_locator(mticker.MultipleLocator(50))
    ax.tick_params(axis="y", which="both", right=False)
    share = ax.twinx()
    share.set_ylim(100 * lo / total, 100 * hi / total)
    share.set_ylabel(r"kept share, $n$ ÷ 91 583 (%)".replace("91 583", style.thousands(total)))
    share.yaxis.set_major_locator(mticker.MultipleLocator(0.05))
    share.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
    share.tick_params(axis="y", which="both", left=False)
    style.save(fig, "viz_p13_error_bar")


# ---- the sum, timed --------------------------------------------------------------------

def _ms(v):
    return f"{v:.3f}" if v < 0.1 else f"{v:.2f}" if v < 10 else f"{v:.1f}"


def _three_ways():
    """The four times of p13_overhead.json on a logarithmic axis, in ms."""
    rows = (("one array operation", OVERHEAD["array_ms"], ARRAY),
            ("the loop, one process", OVERHEAD["loop_ms"], KEPT),
            ("four processes, already running", OVERHEAD["four_running_ms"], PAIRS),
            ("four processes, started each time", OVERHEAD["four_started_ms"], PAIRS))
    times = [t for _, t, _ in rows]
    _need(times == sorted(times) and times[0] < times[1] < times[2], "the order of the four times")
    fig, ax = plt.subplots(figsize=(9.4, 2.35))
    for y, (name, t, colour) in enumerate(rows):
        ax.plot([0.004, t], [y, y], color=style.GRID, lw=0.8, zorder=1)
        ax.plot(t, y, "o", ms=10, color=colour, zorder=4)
        ax.text(t * 1.28, y, f"{_ms(t)} ms", color=colour, fontsize=13, ha="left", va="center",
                zorder=5)
        ax.text(0.0036, y, name, color=FG, fontsize=13, ha="right", va="center")
    ax.set_xscale("log")
    ax.set(xlim=(0.004, 100), ylim=(3.55, -0.55), xlabel="time for the sum of 91 583 values (ms)"
           .replace("91 583", style.thousands(num("rows"))))
    ax.set_yticks([])
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.xaxis.set_major_locator(mticker.LogLocator(numticks=9))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:g}"))
    style.save(fig, "viz_p13_three_ways")


# ---- the law's times against the measured ones ------------------------------------------

def _law_times(shown):
    """Left: the run time the law gives, rest + split ÷ processes, with the
    times of one and two processes that gave it (hollow) and the first
    `shown` of the times measured afterwards (filled). Right: measured minus
    predicted for the same points, in ms. Every number is p13_amdahl.json's,
    as the slide's table prints it."""
    rest, split = LAW["rest_ms"], LAW["split_ms"]
    times = {e["processes"]: e["ms"] for e in LAW["times_ms"]}
    tests = LAW["tests"]
    _need((rest, split, LAW["used_for_f"]) == (27, 606, [1, 2]) and [t["processes"] for t in tests] == [4, 8],
          "27 ms, 606 ms from one and two processes, tested on four and eight")
    for n in LAW["used_for_f"]:
        _need(rest + split / n == times[n], f"the law through the time of {n}")
    for t in tests:
        _need(abs(rest + split / t["processes"] - t["predicted_ms"]) < 0.051 and
              t["measured_ms"] == times[t["processes"]], f"the times of {t['processes']} processes")
    fig, (left, right) = plt.subplots(1, 2, figsize=(9.4, 2.75), gridspec_kw={"width_ratios": (1.25, 1),
                                                                               "wspace": 0.34})
    n = np.linspace(1, 8.6, 300)
    left.plot(n, rest + split / n, color=KEPT, lw=2.0, zorder=3)
    left.text(8.5, 400, f"the law: {rest} + {split} ÷ processes", color=KEPT, fontsize=ex.TEXT_PT, ha="right",
              va="center")
    right.axhline(0, color=KEPT, lw=2.0, zorder=3)
    right.text(8.75, -0.6, "the law", color=KEPT, fontsize=ex.TEXT_PT, ha="right", va="top")
    hollow = dict(marker="o", ms=8.5, mfc=style.BG, mec=FG, mew=1.8, ls="none", zorder=5)
    filled = dict(marker="o", ms=8.5, mfc=FG, mec=FG, mew=1.8, ls="none", zorder=5)
    for k in LAW["used_for_f"]:
        left.plot(k, times[k], **hollow)
        left.text(k + 0.28, times[k] + 14, f"{times[k]} ms", fontsize=ex.TEXT_PT, va="bottom")
        right.plot(k, 0, **hollow)
    left.text(1.45, 545, "gave the 27 and the 606", color=FG2, fontsize=ex.TEXT_PT, va="center")
    right.text(0.75, 0.95, "0: these two gave the law", color=FG2, fontsize=ex.TEXT_PT, va="bottom")
    for t in tests[:shown]:
        k, diff = t["processes"], round(t["measured_ms"] - t["predicted_ms"], 1)
        left.plot(k, t["measured_ms"], **filled)
        left.text(k, t["measured_ms"] + 42, f"{t['measured_ms']} ms", fontsize=ex.TEXT_PT, ha="center",
                  va="bottom")
        right.plot(k, diff, **filled)
        if diff < 0:
            right.text(k, diff - 0.9, f"{style.signed(diff, 1)} ms", fontsize=ex.TEXT_PT, ha="center", va="top")
        else:
            right.text(k - 0.3, diff, f"{style.signed(diff, 1)} ms", fontsize=ex.TEXT_PT, ha="right", va="center")
    _need(shown < 2 or [round(t["measured_ms"] - t["predicted_ms"], 1) for t in tests] == [-0.5, 4.2],
          "−0.5 ms and +4.2 ms")
    for ax in (left, right):
        ax.set(xlim=(0.4, 8.9), xlabel="processes")
        ax.xaxis.set_major_locator(mticker.FixedLocator([1, 2, 4, 8]))
        ax.xaxis.set_minor_locator(mticker.FixedLocator([3, 5, 6, 7]))
    left.set(ylim=(0, 720), ylabel="run time (ms)")
    left.yaxis.set_major_locator(mticker.MultipleLocator(200))
    right.set(ylim=(-6, 6), ylabel="measured − predicted (ms)")
    right.yaxis.set_major_locator(mticker.MultipleLocator(2))
    right.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: style.signed(v, 0) if v else "0"))
    style.save(fig, f"viz_p13_law_times_{shown}")


# ---- the run of 100 s ------------------------------------------------------------------

SCALE = 7.9            # px per second of the two bars of the 100 s run
BAR_X = 28


def _amdahl_bar():
    """One bar of 100 s: 5 s that do not split, 95 s that do."""
    w, h = FULL_W, 250
    fig, ax = style.diagram(w, h)
    y, bh = 78, 76
    x5 = BAR_X + 5 * SCALE
    ax.add_patch(Rectangle((BAR_X, y), 5 * SCALE, bh, fc=style._tint(DIM, 0.75), ec=DIM, lw=1.2 * PX))
    ax.add_patch(Rectangle((x5, y), 95 * SCALE, bh, fc=style._tint(KEPT, 0.28), ec=KEPT, lw=1.6 * PX))
    style.dtext(ax, x5 + 95 * SCALE / 2, y + bh / 2 + 7, "95 s: the work on the rows, which splits",
                size=20, kind="bold", ha="center")
    ax.plot([BAR_X + 2.5 * SCALE] * 2, [y - 4, y - 20], color=DIM, lw=1.2 * PX)
    style.dtext(ax, BAR_X, y - 28, "5 s: reading the file, collecting the results", size=17, color=FG2)
    ya = y + bh + 22
    ax.plot([BAR_X, BAR_X + 100 * SCALE], [ya, ya], color=FG2, lw=1.2 * PX)
    for s in range(0, 101, 10):
        x = BAR_X + s * SCALE
        ax.plot([x, x], [ya, ya + 7], color=FG2, lw=1.2 * PX)
        style.dtext(ax, x, ya + 26, str(s), size=15, color=FG2, ha="center")
    style.dtext(ax, BAR_X + 50 * SCALE, ya + 54, "time on one core (s)", size=16, color=FG2, ha="center")
    style.save(fig, "viz_p13_amdahl_bar")


def _amdahl_bar_12():
    """The same run on 12 cores: the 5 s, then twelve pieces of 95 ÷ 12 s
    side by side; the one-core run as an outline on the same scale."""
    piece = 95 / 12
    _same(5 + piece, "amdahl95_12_run", 1e-9)
    _need(f"{piece:.2f} {5 + piece:.2f} {100 / (5 + piece):.2f}" == "7.92 12.92 7.74",
          "7.92 s, 12.92 s, 7.74")
    w, h = FULL_W, 164
    fig, ax = style.diagram(w, h)
    lane, y0 = 8.6, 38
    x5, xe = BAR_X + 5 * SCALE, BAR_X + (5 + piece) * SCALE
    style.dbox(ax, BAR_X, 6, 100 * SCALE, 22, dashed=True, r=0)
    style.dtext(ax, BAR_X + 50 * SCALE, 22, "one core: 100 s", size=14, color=FG2, ha="center")
    mid = y0 + 6 * lane
    ax.add_patch(Rectangle((BAR_X, mid - lane), 5 * SCALE, 2 * lane, fc=style._tint(DIM, 0.75), ec=DIM,
                           lw=1.2 * PX))
    for k in range(12):
        ax.add_patch(Rectangle((x5, y0 + k * lane), piece * SCALE, lane - 2.2, fc=style._tint(KEPT, 0.35),
                               ec=KEPT, lw=1.0 * PX))
    style.dtext(ax, xe + 16, mid - 14, "12 cores: 95 s ÷ 12 = 7.92 s each, side by side", size=16)
    style.dtext(ax, xe + 16, mid + 12, "the 5 s stay on one core", size=16, color=FG2)
    ye = y0 + 12 * lane
    ax.plot([xe, xe], [ye - 2, ye + 10], color=FG, lw=1.4 * PX)
    style.dtext(ax, xe + 16, mid + 38, f"the run ends after {5 + piece:.2f} s", size=16, kind="bold")
    ax.plot([BAR_X, xe], [ye + 6, ye + 6], color=FG, lw=1.4 * PX)
    ax.plot([BAR_X, BAR_X], [ye - 2, ye + 10], color=FG, lw=1.4 * PX)
    style.save(fig, "viz_p13_amdahl_bar_12")


# ---- moving bytes ----------------------------------------------------------------------

def _move_1tb():
    """10^12 bytes over three links, on a logarithmic axis of time."""
    rows = []
    for name, mbit, text in (("100 Mbit/s", 100, "80 000 s = 22 h"), ("1 Gbit/s", 1000, "8000 s = 2.2 h"),
                             ("100 Gbit/s", 100_000, "80 s")):
        rows.append((name, 1e12 / (mbit * 1e6 / 8), text.replace("80 000", style.thousands(80000))))
    _same(rows[0][1], "tb_time_100mbit_s"), _same(rows[2][1], "tb_time_100gbit_s")
    _need(f"{rows[0][1] / 3600:.0f} {rows[1][1] / 3600:.1f}" == "22 2.2", "22 h and 2.2 h")
    fig, ax = plt.subplots(figsize=(9.4, 3.3))
    for y, (name, t, text) in enumerate(rows):
        ax.plot([10, t], [y, y], color=style.GRID, lw=0.8, zorder=1)
        ax.plot(t, y, "o", ms=12, color=KEPT, zorder=4)
        ax.text(t * 1.25, y, text, color=KEPT, fontsize=15, ha="left", va="center", zorder=5)
        ax.text(9, y, name, fontsize=15, ha="right", va="center")
    ax.set_xscale("log")
    ax.set(xlim=(10, 1e6), ylim=(2.6, -0.6), xlabel="time to move $10^{12}$ bytes")
    ax.set_yticks([])
    for side in ("left", "right"):
        ax.spines[side].set_visible(False)
    marks = [(10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h"), (36000, "10 h"),
             (86400, "1 day"), (604800, "1 week")]
    ax.xaxis.set_major_locator(mticker.FixedLocator([m for m, _ in marks]))
    ax.xaxis.set_major_formatter(mticker.FixedFormatter([t for _, t in marks]))
    ax.xaxis.set_minor_locator(mticker.NullLocator())
    ax.tick_params(axis="x", labelsize=12.5)
    style.save(fig, "viz_p13_move_1tb")


def _light():
    """Vilnius and CERN to scale (km east and north of CERN on a plane that
    touches the Earth halfway), the line between them, and the light's time
    there and back."""
    places = {"Vilnius": (54.6872, 25.2797), "CERN": (46.2338, 6.0557)}
    r_earth = 6371.0
    (la1, lo1), (la2, lo2) = (tuple(map(math.radians, places[k])) for k in ("Vilnius", "CERN"))
    a = math.sin((la1 - la2) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo1 - lo2) / 2) ** 2
    d = 2 * r_earth * math.asin(math.sqrt(a))
    _same(d, "vilnius_cern_km", 3)
    ms = num("vilnius_cern_km") / 200_000 * 1000
    _need(f"{ms:.2f} {2 * ms:.1f}" in ("8.22 16.4", "8.23 16.4", "8.22 16.5", "8.23 16.5"), "8.23 ms, 16.5 ms")
    w, h = 554, 383
    fig, ax = style.diagram(w, h)
    mid = (la1 + la2) / 2
    east = r_earth * math.cos(mid) * (lo1 - lo2)
    north = r_earth * (la1 - la2)
    k = 0.236                                       # px per km
    cern = (72, 262)
    vil = (cern[0] + east * k, cern[1] - north * k)
    _need(abs(math.hypot(east, north) / d - 1) < 0.01, "the plane map's distance")
    ax.plot([cern[0], vil[0]], [cern[1], vil[1]], color=KEPT, lw=2.2 * PX, zorder=3)
    for p, name, sub, dx, dy in ((cern, "CERN", "46.2° N, 6.1° E", -12, 30),
                                 (vil, "Vilnius", "54.7° N, 25.3° E", 14, 6)):
        ax.plot(*p, "o", ms=11 * PX, color=FG, zorder=5)
        style.dtext(ax, p[0] + dx, p[1] + dy, name, size=18, kind="bold")
        style.dtext(ax, p[0] + dx, p[1] + dy + 19, sub, size=13, color=FG2)
    mx, my = (cern[0] + vil[0]) / 2, (cern[1] + vil[1]) / 2
    style.dtext(ax, mx - 12, my - 12, f"{num('vilnius_cern_km'):.0f} km", size=20, color=KEPT, kind="bold",
                ha="right")
    # scale bar and north
    sx, sy = w - 30 - 500 * k, 262
    ax.plot([sx, sx + 500 * k], [sy, sy], color=FG2, lw=1.6 * PX)
    for x in (sx, sx + 500 * k):
        ax.plot([x, x], [sy - 5, sy + 5], color=FG2, lw=1.6 * PX)
    style.dtext(ax, sx + 250 * k, sy + 22, "500 km", size=14, color=FG2, ha="center")
    style.darrow(ax, (26, 78), (26, 34), tone=FG2, head=9)
    style.dtext(ax, 26, 26, "N", size=14, color=FG2, ha="center")
    # the light's time, there and back
    y, x0, x1 = 346, 72, 482
    xm = (x0 + x1) / 2
    ax.plot([x0, x1], [y, y], color=FG2, lw=1.2 * PX)
    for x, t in ((x0, "0 ms"), (xm, f"{ms + 1e-9:.2f} ms"), (x1, f"{2 * ms + 1e-9:.1f} ms")):
        ax.plot([x, x], [y - 6, y + 6], color=FG2, lw=1.2 * PX)
        style.dtext(ax, x, y + 25, t, size=15, ha="center")
    style.dtext(ax, (x0 + xm) / 2, y - 10, "to CERN", size=14, color=FG2, ha="center")
    style.dtext(ax, (xm + x1) / 2, y - 10, "and back", size=14, color=FG2, ha="center")
    style.save(fig, "viz_p13_light")


# ---- machines shared -------------------------------------------------------------------

def _cores(ax, x, y, cols, rows, *, size=11, gap=4, on=0, tone=KEPT):
    """A node's cores as small squares; the first `on` of them at work."""
    for i in range(cols * rows):
        cx, cy = x + (i % cols) * (size + gap), y + (i // cols) * (size + gap)
        busy = i < on
        ax.add_patch(Rectangle((cx, cy), size, size, fc=style._tint(tone, 0.55) if busy else "none",
                               ec=tone if busy else DIM, lw=1.0 * PX, zorder=4))


def _batch():
    """Laptop, login node, queue, three compute nodes, and the log file the
    job leaves."""
    w, h = FULL_W, 330
    fig, ax = style.diagram(w, h)
    style.dbox(ax, 2, 104, 104, 70, "laptop", size=17)
    style.dbox(ax, 176, 104, 124, 70, "login node", size=17)
    style.darrow(ax, (109, 139), (172, 139), tone=FG2)
    # the queue: jobs in a row, the first one leaves
    qx, qw = 372, 214
    style.dbox(ax, qx, 92, qw, 94, r=8)
    style.dtext(ax, qx + qw / 2, 82, "queue", size=17, kind="bold", ha="center")
    for i in range(4):
        x = qx + 14 + i * 49
        mine = i == 1
        style.dbox(ax, x, 114, 40, 50, tone=KEPT if mine else None, r=4)
        for k in range(3):
            ax.plot([x + 8, x + 32 - 8 * (k == 2)], [128 + 11 * k] * 2,
                    color=KEPT if mine else DIM, lw=2 * PX, zorder=5)
    style.darrow(ax, (303, 139), (qx - 5, 139), tone=KEPT)
    # nodes
    nx, nw = 690, 154
    for i, free in enumerate((False, True, False)):
        y = 22 + i * 82
        style.dbox(ax, nx, y, nw, 68, tone=KEPT if free else None, r=6)
        _cores(ax, nx + 14, y + 20, 8, 2, on=8 if free else 16, tone=KEPT if free else CPU, size=12, gap=4)
    style.dtext(ax, nx + nw / 2, 15, "compute nodes", size=15, color=FG2, ha="center")
    style.darrow(ax, (qx + qw + 5, 139), (nx - 5, 139), tone=KEPT)
    # captions under each step
    for x, lines, ha in ((238, ("a job script: commands,", "cores, memory, time"), "center"),
                         (qx + qw / 2, ("waits in the queue",), "center"),
                         (638, ("starts on", "a free node"), "center")):
        y = 210 if x != 638 else 104
        for k, line in enumerate(lines):
            style.dtext(ax, x, y + 20 * k, line, size=15, color=KEPT, ha=ha)
    # from the free node, under the queue, back to the login node
    ybus = 292
    style.dbox(ax, 176, ybus - 17, 124, 34, tone=KEPT, r=4)
    style.dcode(ax, 238, ybus + 5, "job.log", ha="center")
    ax.plot([nx - 14, nx - 14], [151, ybus], color=KEPT, lw=1.6 * PX, zorder=2)
    ax.plot([nx - 14, nx], [151, 151], color=KEPT, lw=1.6 * PX, zorder=2)
    style.darrow(ax, (nx - 14, ybus), (305, ybus), tone=KEPT)
    style.dtext(ax, 480, ybus - 9, "output in a log file", size=15, color=KEPT, ha="center")
    style.save(fig, "viz_p13_batch")


def _tiers():
    """The three tiers: CERN, fifteen centres, about 170 sites; what each does."""
    _need(num("tier1") == 15 and num("tier2") == 170, "15 Tier 1 centres, about 170 Tier 2 sites")
    w, h = FULL_W, 340
    fig, ax = style.diagram(w, h)
    x0 = 6
    rows = ((8, "Tier 0", "CERN, Geneva", "all raw data on tape, first reconstruction"),
            (110, "Tier 1", "15 large centres", "second copies, reprocessing"),
            (212, "Tier 2", "about 170 sites, mostly universities", "simulation and analysis"))
    for y, tier, who, what in rows:
        style.dtext(ax, x0, y + 32, tier, size=20, kind="bold", color=KEPT)
        style.dtext(ax, x0, y + 54, who, size=14, color=FG)
        style.dtext(ax, x0, y + 74, what, size=14, color=FG2)
    c = 604                       # the centre of the drawing
    style.dbox(ax, c - 62, 12, 124, 62, tone=KEPT, r=8)
    style.dtext(ax, c, 48, "Tier 0", size=17, kind="bold", ha="center")
    for k, line in enumerate(("LHCb's data arrive here;", "the file of 3.9 MB is", "a selection of them")):
        style.dtext(ax, c + 78, 28 + 18 * k, line, size=13, color=FG2)
    xs1 = [c - 224 + 32 * k for k in range(15)]
    for x in xs1:
        ax.plot([c, x], [74, 128], color=style.HAIR, lw=1.0 * PX, zorder=1)
        style.dbox(ax, x - 12, 128, 24, 30, tone=KEPT, r=4)
    n2, cols = 170, 34
    for i in range(n2):
        x = c - 231 + 14 * (i % cols)
        y = 236 + 15 * (i // cols)
        ax.add_patch(Rectangle((x - 4.5, y - 4.5), 9, 9, fc=style._tint(KEPT, 0.45), ec=KEPT, lw=0.8 * PX))
    for k, x in enumerate(xs1):
        ax.plot([x, x], [158, 226], color=style.HAIR, lw=1.0 * PX, zorder=1)
    style.dtext(ax, c + 239, 328, "each square a site, joined by fast links; each with a batch system",
                size=14, color=FG2, ha="right")
    style.save(fig, "viz_p13_tiers")


def _job_to_data():
    """A job script of a few kilobytes against a petabyte on a link of
    100 Gbit/s."""
    hours = 1e15 / (100e9 / 8) / 3600
    _need(f"{hours:.0f}" == "22" and abs(hours - num("tb_time_100mbit_h")) < 0.05, "a petabyte in 22 hours")
    w, h = FULL_W, 330
    fig, ax = style.diagram(w, h)
    lx, lw_, rx, rw = 4, 176, 612, 230
    style.dbox(ax, lx, 42, lw_, 246, r=8)
    style.dtext(ax, lx + lw_ / 2, 30, "your site", size=17, kind="bold", ha="center")
    style.dbox(ax, rx, 42, rw, 246, tone=KEPT, r=8)
    style.dtext(ax, rx + rw / 2, 30, "a site that has the file", size=17, kind="bold", ha="center")
    # left: the script; right: cores and files
    style.dbox(ax, lx + 38, 76, 100, 56, tone=KEPT, r=4)
    style.dcode(ax, lx + 88, 109, "job.sh", ha="center", size=15)
    _cores(ax, rx + 24, 78, 12, 3, on=36, size=12, gap=4)
    style.dtext(ax, rx + rw / 2, 146, "the job runs here", size=15, color=KEPT, ha="center")
    for k in range(3):
        y = 178 + 30 * k
        ax.add_patch(Rectangle((rx + 24, y), rw - 48, 24, fc=style._tint(FG, 0.16), ec=DIM, lw=1.0 * PX))
    style.dtext(ax, rx + rw / 2, 195 + 30, "1 PB of data", size=16, kind="bold", ha="center")
    # the thin arrow
    style.darrow(ax, (lx + lw_ + 8, 104), (rx - 8, 104), tone=KEPT, lw=2, head=11)
    mid = (lx + lw_ + rx) / 2
    style.dtext(ax, mid, 88, "a job script, a few kB: under a second", size=16, color=KEPT, ha="center")
    # the wide arrow, not taken
    y, half, tip = 221, 30, 40
    xa, xb = rx - 8, lx + lw_ + 8
    ax.add_patch(Polygon([(xa, y - half), (xb + tip, y - half), (xb + tip, y - half - 16), (xb, y),
                          (xb + tip, y + half + 16), (xb + tip, y + half), (xa, y + half)], closed=True,
                         fc=style._tint(DIM, 0.22), ec=DIM, lw=1.4 * PX, ls=(0, (5, 4))))
    style.dtext(ax, mid + 16, y - 3, "1 PB at 100 Gbit/s:", size=16, ha="center")
    style.dtext(ax, mid + 16, y + 19, "22 hours", size=18, kind="bold", ha="center")
    style.save(fig, "viz_p13_job_to_data")


# ---- the answer ------------------------------------------------------------------------

def _collision_to_plot():
    """The chain of the lecture: crossings, graphics cards, CPUs, storage,
    the grid, the file, a laptop; under it the four counts of the cut, the
    kept share and the efficiency, and at the right what the cut changes:
    the candidates, the purity, z and the ± of the yield without the cut and
    with it."""
    e = next(x for x in RATES["experiments"] if x["id"] == "lhcb")
    c, a = cut_row(6000), cut_row(0)
    _need(_hz(e["in_hz"]) == "30 MHz" and e["keep_first"] == 30 and e["gpus"] == 500
          and e["bytes_stored_per_s"] == 10e9 and num("csv_mb") == 3.9, "the chain of LHCb")
    _need((c["n_sig"], c["n_bkg"], a["n_sig"] - c["n_sig"], a["n_bkg"] - c["n_bkg"], c["kept"])
          == (2423, 574, 19312, 32803, 3649), "the four counts at 6000 MeV/c")
    w, h = FULL_W, 372
    fig, ax = style.diagram(w, h)
    boxes = (("LHCb", "30 MHz", "of crossings", None),
             ("500 graphics cards", "first level", "keep 1 in 30", GPU),
             ("CPUs", "second level", "10 GB/s stored", CPU),
             ("Tier 0", "tape at CERN", "all raw data", KEPT),
             ("the grid", "170 sites", "jobs at the data", KEPT),
             ("a laptop", "3.9 MB", f"{style.thousands(num('rows'))} rows", None))
    widths = (100, 176, 128, 116, 124, 100)
    gap = (w - 4 - sum(widths)) / (len(widths) - 1)
    x = 2
    for i, ((name, one, two, tone), bw) in enumerate(zip(boxes, widths)):
        style.dbox(ax, x, 14, bw, 104, tone=tone, r=6)
        style.dtext(ax, x + bw / 2, 44, name, size=16, kind="bold", ha="center")
        style.dtext(ax, x + bw / 2, 73, one, size=14, color=FG2, ha="center")
        style.dtext(ax, x + bw / 2, 95, two, size=14, color=FG2, ha="center")
        if i + 1 < len(boxes):
            style.darrow(ax, (x + bw + 2, 66), (x + bw + gap - 2, 66), tone=FG2, head=8)
        x += bw + gap
    last = w - 2 - 50
    style.darrow(ax, (last, 121), (last, 166), tone=FG2)
    style.dtext(ax, last - 12, 148, "the cut PT > 6000 MeV/c", size=15, ha="right")
    # what the cut changes: without it and with it, under the arrow
    change = (("candidates", style.thousands(a["kept"]), style.thousands(c["kept"])),
              ("purity", f"{100 * a['purity']:.0f}%", f"{100 * c['purity']:.0f}%"),
              ("z", f"{a['z']:.0f}", f"{c['z']:.0f}"),
              ("± of the yield", f"{a['err_sig_pct']:.1f}%", f"{c['err_sig_pct']:.1f}%"))
    _need([row[1:] for row in change] == [(style.thousands(91583), "3649"), ("39%", "81%"), ("80", "68"),
                                          ("1.4%", "2.5%")], "what the cut changes")
    lx, c1 = 592, last - 68
    style.dtext(ax, c1, 198, "no cut", size=14, color=FG2, ha="center")
    style.dtext(ax, last, 198, "cut", size=14, color=FG2, ha="center")
    ax.plot([lx, w - 2], [208, 208], color=style.HAIR, lw=1.0 * PX)
    for k, (name, before, after) in enumerate(change):
        y = 234 + 28 * k
        style.dtext(ax, lx, y, name, size=15, color=FG2)
        style.dtext(ax, c1, y, before, size=16, ha="center")
        style.dtext(ax, last, y, after, size=16, kind="bold", ha="center")
    # the four counts
    tx, ty, cw, ch = 300, 208, 90, 44
    for k, head in enumerate(("kept", "removed", "all")):
        style.dtext(ax, tx + cw * (k + 0.5), ty - 10, head, size=14, color=FG2, ha="center")
    data = (("D⁰", (c["n_sig"], a["n_sig"] - c["n_sig"], a["n_sig"]), KEPT),
            ("random pairs", (c["n_bkg"], a["n_bkg"] - c["n_bkg"], a["n_bkg"]), PAIRS))
    for r, (name, vals, colour) in enumerate(data):
        y = ty + r * ch
        style.dtext(ax, tx - 14, y + 28, name, size=16, color=colour, ha="right")
        for k, v in enumerate(vals):
            style.dbox(ax, tx + cw * k + 2, y + 2, cw - 4, ch - 4, tone=colour if k == 0 else None, r=3)
            style.dtext(ax, tx + cw * (k + 0.5), y + 28, style.thousands(v), size=17,
                        kind="bold" if k == 0 else "sans", ha="center")
    n, total = num("cut6000_kept"), num("rows")
    share = f"kept share {100 * n / total:.3f} ± {100 * math.sqrt(n) / total:.3f}%"
    eff = f"efficiency {100 * c['n_sig'] / a['n_sig']:.1f}%"
    _need((share, eff) == ("kept share 3.984 ± 0.066%", "efficiency 11.1%"), "the share and efficiency")
    style.dtext(ax, tx + 2, 330, eff, size=17, color=KEPT, kind="bold")
    style.dtext(ax, tx + 2, 356, share, size=17, kind="bold")
    # the peak of the kept candidates
    m, pt = table()
    edges = np.arange(1816, 1914.001, 2)
    hc, _ = np.histogram(m[pt > 6000], edges)
    px, py, pw, ph = 6, 340, 172, 140
    sx, sy = pw / (edges[-1] - edges[0]), ph / 270
    pts = [(px, py)]
    for k, v in enumerate(hc):
        pts += [(px + (edges[k] - 1816) * sx, py - v * sy), (px + (edges[k + 1] - 1816) * sx, py - v * sy)]
    pts.append((px + pw, py))
    ax.add_patch(Polygon(pts, closed=True, fc=style._tint(KEPT, 0.30), ec=KEPT, lw=1.4 * PX, zorder=4))
    ax.plot([px, px + pw], [py, py], color=FG, lw=1.2 * PX, zorder=5)
    style.dtext(ax, px + pw / 2, 361, "mass of the 3649 kept", size=14, color=FG2, ha="center")
    style.save(fig, "viz_p13_collision_to_plot")


# ---- For the Curious -------------------------------------------------------------------

def _first_website():
    """The first web page as CERN restored it at info.cern.ch (the copy of
    1992, info.cern.ch/hypertext/WWW/TheProject.html): its heading, its
    first lines and its list, links underlined."""
    w, h = 554, 383
    fig, ax = style.diagram(w, h)
    style.dbox(ax, 2, 2, w - 4, h - 4, r=8)
    ax.plot([2, w - 2], [38, 38], color=style.HAIR, lw=1.0 * PX)
    for k in range(3):
        ax.add_patch(Circle((20 + 16 * k, 20), 4.5, fc=style._tint(DIM, 0.6), ec="none"))
    style.dcode(ax, 74, 25, "info.cern.ch/hypertext/WWW/TheProject.html", size=14, color=FG2)
    style.dtext(ax, 22, 76, "World Wide Web", size=24, kind="bold")
    renderer = fig._get_renderer()

    def line(x, y, parts, size=15):
        """Words in a row; a link in the accent, underlined."""
        for text, link in parts:
            t = style.dtext(ax, x, y, text, size=size, color=KEPT if link else FG)
            end = ax.transData.inverted().transform(
                (t.get_window_extent(renderer).x1, 0))[0]
            if link:
                ax.plot([x, end], [y + 4, y + 4], color=KEPT, lw=1.0 * PX)
            x = end + 0.28 * size
    line(22, 106, [("The WorldWideWeb (W3) is a wide-area", False), ("hypermedia", True)])
    line(22, 127, [("information retrieval initiative aiming to give universal", False)])
    line(22, 148, [("access to a large universe of documents.", False)])
    for k, (name, what) in enumerate((
            ("What's out there?", "Pointers to the world's online information"),
            ("Help", "on the browser you are using"),
            ("Software Products", "A list of W3 project components"),
            ("People", "A list of some people involved in the project"),
            ("Getting code", "Getting the code by anonymous FTP"))):
        y = 184 + 39 * k
        line(22, y, [(name, True)])
        style.dtext(ax, 44, y + 18, what, size=14, color=FG2)
    style.save(fig, "viz_p13_first_website")


FIGURES = {
    "viz_p13_cut_before_after": _cut_before_after,
    "viz_p13_bunch_crossings": _bunch_crossings,
    "viz_p13_collision_path": _collision_path,
    "viz_p13_pt": _pt,
    "viz_p13_pt_hist": _pt_hist,
    "viz_p13_d0_window": _d0_window,
    "viz_p13_error_bar": _error_bar,
    "viz_p13_pt_low": _pt_low,
    "viz_p13_three_ways": _three_ways,
    "viz_p13_law_times_0": functools.partial(_law_times, 0),
    "viz_p13_law_times_1": functools.partial(_law_times, 1),
    "viz_p13_law_times_2": functools.partial(_law_times, 2),
    "viz_p13_amdahl_bar": _amdahl_bar,
    "viz_p13_amdahl_bar_12": _amdahl_bar_12,
    "viz_p13_move_1tb": _move_1tb,
    "viz_p13_light": _light,
    "viz_p13_batch": _batch,
    "viz_p13_tiers": _tiers,
    "viz_p13_job_to_data": _job_to_data,
    "viz_p13_collision_to_plot": _collision_to_plot,
    "viz_p13_first_website": _first_website,
}
