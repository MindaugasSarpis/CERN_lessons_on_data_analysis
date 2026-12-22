"""Static figures of P10, "Fitting by Gradient Descent" (course 2027).

Family p10: public/figures/viz_p10_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p10

Every number comes from lectures/content/data2027/: the yearly means of
Vilnius, three decimals, as printed on the slides (p10_yearly_means.json),
and the brief's numbers recomputed by the week's data script (p10.json).
Each fit is redone here from the printed means and compared with p10.json;
a difference stops the build (_same).

The slide of each figure (brief P10, section 3.5, numbered as the brief):
opening 4, misses 8, nudge 11, ten_years 23, line_parts 25, trial_lines 26,
cut_along_a 27, map_of_s 29, map_of_s_step 30, best_line 33, error_bars 40,
error_bars_2024 41, pulls 45, slope_interval 47, answer 55, toys For the
Curious. No error bar is drawn before slide 40, no tangent on slide 11, the
slope is in °C per year up to slide 33 and in °C per decade after it.
"""
import json
import math

import matplotlib.pyplot as plt
import numpy as np

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p10.json").read_text())["numbers"]
MEANS = json.loads((DATA / "p10_yearly_means.json").read_text())

YEARS = np.array(MEANS["years"], float)          # 1961 ... 2024
Y = np.array(MEANS["means"], float)
TEN = YEARS >= 2015
X0 = 2015                                        # x = year - 2015
FOUR_YEARS = np.array(MEANS["four"]["years"], float)
FOUR = np.array(MEANS["four"]["means"], float)   # 7.05, 7.55, 8.46, 9.32

T_LABEL = "yearly mean temperature (°C)"
PER_YEAR = "°C per year"
PER_DECADE = "°C per decade"


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None, pick=None):
    """Stop if a number drawn here is not the number of p10.json."""
    stored = num(key) if pick is None else pick(num(key))
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:      # as many decimals as the stored value prints
        digits = max((len(str(v).partition(".")[2]) for v in np.ravel(s).tolist()), default=0)
        tol = 0.5001 * 10 ** -digits
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p10_figures: {key} is {stored} in p10.json, computed {computed}")
    return computed


def fit_line(x, y):
    """Least squares of y = a x + b with one sigma_i for all points, the
    scatter about the line: sigma_i = sqrt(S / (N - 2)) (brief, decision 1)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    xm, ym = x.mean(), y.mean()
    sxx = float(((x - xm) ** 2).sum())
    a = float(((x - xm) * (y - ym)).sum() / sxx)
    b = float(ym - a * xm)
    S = float(((y - a * x - b) ** 2).sum())
    sigma_i = math.sqrt(S / (n - 2))
    return dict(a=a, b=b, S=S, n=n, xm=xm, ym=ym, sxx=sxx, sigma_i=sigma_i,
                sigma_a=sigma_i / math.sqrt(sxx))


def window(start):
    sel = YEARS >= start
    return YEARS[sel], Y[sel], fit_line(YEARS[sel] - X0, Y[sel])


def S_four(mu):
    return ((FOUR[:, None] - np.atleast_1d(mu)[None, :]) ** 2).sum(axis=0)


def S_line(a, b):
    """S of the line a x + b on the ten years, for arrays a and b."""
    x, y = YEARS[TEN] - X0, Y[TEN]
    a, b = np.asarray(a, float), np.asarray(b, float)
    return sum((yi - a * xi - b) ** 2 for xi, yi in zip(x, y))


def _year_ticks(ax, years=None, every=1):
    years = YEARS[TEN] if years is None else years
    ax.set_xticks(years, [f"{int(v)}" if k % every == 0 else "" for k, v in enumerate(years)])
    ax.set_xlabel("year")


def _x_on_top(ax):
    """The slides' x, years since 2015, on the upper side of the frame."""
    ax.tick_params(axis="x", which="both", top=False)
    top = ax.secondary_xaxis("top", functions=(lambda t: t - X0, lambda x: x + X0))
    top.set_xticks(range(10))
    top.minorticks_off()
    top.set_xlabel("$x$ (years since 2015)")
    return top


# ---- slide 4 ----------------------------------------------------------------------

def _opening():
    """The 64 yearly means 1961-2024, no error bars, and the three fitted
    lines of the opening table, each over its own years."""
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.plot(YEARS, Y, "o", color=style.FG, ms=4.5, zorder=3)
    table = num("start_year_table")
    for start, colour in ((1961, style.C3), (1991, style.C2), (2015, style.C1)):
        t, _, f = window(start)
        a10, s10 = 10 * f["a"], 10 * f["sigma_a"]
        row = table[str(start)]
        assert abs(a10 - row["a_per_decade"]) < 6e-4 and abs(s10 - row["sigma_a_per_decade"]) < 6e-4
        ends = np.array([t[0] - 0.5, t[-1] + 0.5])
        ax.plot(ends, f["b"] + f["a"] * (ends - X0), color=colour, lw=2.2, zorder=4,
                label=f"{start}–2024:  {style.pm(a10, s10, sign=True)}")
    ax.legend(loc="upper left", title=f"slope ({PER_DECADE})", alignment="left",
              fontsize=11.5, handlelength=1.5)
    ax.set(xlabel="year", ylabel=T_LABEL, xlim=(1958.5, 2026.5), ylim=(3.9, 10.6))
    style.save(fig, "viz_p10_opening")


# ---- slides 8 and 11: one number ------------------------------------------------------

def _misses():
    """The four yearly means, the guess 8 as a line, each miss as a stick
    with its number."""
    guess = 8.0
    _same(FOUR - guess, "four_misses_mu_8")
    fig = ex.miss_and_pull(
        FOUR_YEARS, FOUR, guess, part="misses", xlabel="year", ylabel=T_LABEL,
        model_label=r"guess: $\mu$ = 8 °C", model_label_at=(2020.48, 8.05, "left", "bottom"),
        xticks=FOUR_YEARS, xticklabels=[f"{int(v)}" for v in FOUR_YEARS],
        xlim=(2020.4, 2024.75), ylim=(6.6, 9.8))
    style.save(fig, "viz_p10_misses")


def _nudge():
    """S against mu for the four values: the point at 8, the points at 8 + 1
    and 8 + 0.1, the straight line through each pair. No tangent (slide 12
    brings it)."""
    _same(float(S_four(8.0)[0]), "four_S_mu_8")
    for h in (1, 0.1):
        _same((float(S_four(8 + h)[0]) - float(S_four(8.0)[0])) / h, f"four_nudge_rate_h_{h:g}")
    fig = ex.derivative_as_slope(
        lambda mu: S_four(mu) if np.ndim(mu) else float(S_four(mu)[0]), 8.0, [1, 0.1],
        xlim=(7.0, 9.5), ylim=(1.5, 11.6),
        xlabel=r"guess $\mu$ (°C)", ylabel=r"sum of squared misses $S$ (°C²)",
        point_label=(rf"$\mu$ = 8:  $S$ = {num('four_S_mu_8'):.3f}", -4, 26, "center", "bottom"),
        labels={1: (9.45, 5.5, "right", "top"), 0.1: (9.45, 2.68, "right", "bottom")})
    style.save(fig, "viz_p10_nudge")


# ---- slides 23 to 33: a line --------------------------------------------------------------

def _ten_years():
    """The ten yearly means, 2015-2024, without error bars; their mean."""
    t, y = YEARS[TEN], Y[TEN]
    _same(y, "ten_values")
    mean = _same(float(y.mean()), "ten_mean")
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.plot([2014.4, 2024.6], [mean, mean], color=style.DIM, lw=1.2, ls="--", zorder=1)
    ax.text(2024.5, mean + 0.04, f"mean {mean:.2f}", color=style.FG2, fontsize=11.5,
            ha="right", va="bottom")
    ax.plot(t, y, "o", color=style.FG, ms=7, zorder=5)
    ax.set(ylabel=T_LABEL, xlim=(2014.4, 2024.6), ylim=(6.6, 9.8))
    _year_ticks(ax)
    _x_on_top(ax)
    style.save(fig, "viz_p10_ten_years")


def _line_parts():
    """The trial line f(x) = 0.1 x + 7.5: b marked at x = 0, a as the rise
    over one year, f(9) = 8.4."""
    a, b = 0.1, 7.5
    f9 = _same(a * 9 + b, "trial_C_f9")
    t, y = YEARS[TEN], Y[TEN]
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ends = np.array([2014.4, 2024.6])
    ax.plot(t, y, "o", color=style.FG, ms=5.5, zorder=5)
    ax.plot(ends, b + a * (ends - X0), color=style.C1, lw=2.2, zorder=3)
    # b: the line's value at x = 0
    ax.plot([2014.4, X0], [b, b], color=style.DIM, lw=1.0, ls="--", zorder=1)
    ax.plot(X0, b, "o", ms=7, mfc=style.BG, mec=style.C1, mew=1.8, zorder=6)
    ax.annotate(f"$b$ = {b} °C", xy=(X0, b), xytext=(9, 15), textcoords="offset points",
                color=style.C1, fontsize=ex.TEXT_PT, ha="left", va="bottom")
    # a: the rise over one year, drawn as the step from x = 3 to x = 4
    x1, x2 = X0 + 3, X0 + 4
    y1, y2 = b + a * 3, b + a * 4
    ax.plot([x1, x2, x2], [y1, y1, y2], color=style.C2, lw=2.2, zorder=4, solid_joinstyle="miter")
    ax.annotate(f"$a$ = {a} {PER_YEAR}:\nthe rise over one year", xy=(x2, (y1 + y2) / 2),
                xytext=(X0 + 2.55, 7.4), textcoords="data", color=style.C2,
                fontsize=ex.TEXT_PT, ha="left", va="top", linespacing=1.35,
                arrowprops=dict(arrowstyle="-", color=style.C2, lw=0.9, shrinkA=1, shrinkB=3,
                                relpos=(0.5, 1.0)))
    # f(9)
    ax.plot(X0 + 9, f9, "o", ms=7, mfc=style.BG, mec=style.C1, mew=1.8, zorder=6)
    ax.annotate(f"$f$(9) = {f9:.1f} °C", xy=(X0 + 9, f9), xytext=(-2, -19),
                textcoords="offset points", color=style.C1, fontsize=ex.TEXT_PT,
                ha="right", va="top")
    ax.set(ylabel=T_LABEL, xlim=tuple(ends), ylim=(6.6, 9.8))
    _year_ticks(ax)
    _x_on_top(ax)
    style.save(fig, "viz_p10_line_parts")


def _trial_lines():
    """Two trial lines, A (a = 0, b = 8) and B (a = 0.2, b = 7.5), with the
    misses of the ten years as sticks; the largest miss of each is written."""
    t, y = YEARS[TEN], Y[TEN]
    fig, axes = plt.subplots(1, 2, figsize=ex.WIDE, sharey=True)
    for ax, name, (a, b), key in zip(axes, "AB", ((0.0, 8.0), (0.2, 7.5)), ("trial_A", "trial_B")):
        d = _same(y - (a * (t - X0) + b), f"{key}_misses")
        S = _same(float((d ** 2).sum()), f"{key}_S")
        ex.miss_and_pull(t, y, lambda v, a=a, b=b: a * (v - X0) + b, part="misses", ax=ax,
                         numbers=[int(np.argmax(np.abs(d)))], xlabel="year", ylabel=T_LABEL,
                         xlim=(2014.4, 2025.5), ylim=(6.6, 9.8))
        _year_ticks(ax)
        style.panel_label(ax, f"{name}:  $a$ = {a:g} {PER_YEAR},  $b$ = {b:g} °C;   "
                              f"$S$ = {S:.2f} °C²")
    axes[1].set_ylabel("")
    style.save(fig, "viz_p10_trial_lines")


def _cut_along_a():
    """S against a with b held at 8, drawn as the figure of slide 11: the
    point at a = 0, the points at 0.1 and 0.01, the line through each pair;
    the lowest point of the cut."""
    def cut(a):
        return S_line(a, 8.0)
    _same(float(cut(0.0)), "trial_A_S")
    for h in (0.1, 0.01):
        _same((float(cut(h)) - float(cut(0.0))) / h, f"nudge_a_rate_h_{h:g}", tol=6e-3)
    a_min = _same(-(float(cut(1e-6)) - float(cut(-1e-6))) / 2e-6 / (2 * num("ten_sum_x2")),
                  "cut_b8_a_min")
    s_min = _same(float(cut(a_min)), "cut_b8_S_min", tol=6e-5)
    fig = ex.derivative_as_slope(
        cut, 0.0, [0.1, 0.01], xlim=(-0.045, 0.145), ylim=(3.3, 8.7),
        xlabel=f"slope $a$ ({PER_YEAR})", ylabel=r"sum of squared misses $S$ (°C²)",
        point_label=(rf"$a$ = 0:  $S$ = {float(cut(0.0)):.3f}", 12, 22, "left", "bottom"),
        labels={0.1: (0.143, 5.82, "right", "top"), 0.01: (0.104, 3.5, "left", "bottom")},
        lowest=(a_min, f"lowest: $S$ = {s_min:.2f}\nat $a$ = {a_min:.3f}"),
        note="$b$ held at 8 °C")
    style.save(fig, "viz_p10_cut_along_a")


MAP_BOX = dict(alim=(-0.15, 0.40), blim=(6.3, 8.8))     # the box of DescentValley
MAP_LEVELS = [4.3, 4.6, 5.11, 6, 8, 12, 20, 35, 60]


def _map(size, levels, label_levels=None):
    """The map of S over a and b: the start (0, 8), the lowest point, and the
    first step of eta = 0.003 as the arrow that points downhill."""
    labelled = levels if label_levels is None else label_levels
    inner, outer = [v for v in levels if v <= 8], [v for v in levels if v > 8]
    f = fit_line(YEARS[TEN] - X0, Y[TEN])
    _same(f["a"], "line_a", tol=6e-6), _same(f["b"], "line_b"), _same(f["S"], "line_S")
    start = (0.0, 8.0)
    s0 = _same(float(S_line(*start)), "trial_A_S")
    x, y = YEARS[TEN] - X0, Y[TEN]
    d = y - start[1]
    grad = (-2 * float((d * x).sum()), -2 * float(d.sum()))
    _same(grad[0], "trial_A_dSda"), _same(grad[1], "trial_A_dSdb")
    eta = 0.003
    step = (start[0] - eta * grad[0], start[1] - eta * grad[1])
    s1 = float(S_line(*step))
    _same([step[0], step[1], s1], "gd_step_1")
    return f, start, s0, step, s1, dict(
        S=S_line, levels=levels, size=size,
        xlabel=f"slope $a$ ({PER_YEAR})", ylabel="$b$, the line's value in 2015 (°C)",
        # the numbers of the contours in two rows from the lowest point: along
        # the valley, and towards the lower left corner of the map
        label_along=[((1.0, -f["xm"]), [v for v in inner if v in labelled]),
                     ((MAP_BOX["alim"][0] - f["a"], MAP_BOX["blim"][0] - f["b"]),
                      [v for v in outer if v in labelled])], **MAP_BOX)


def _map_of_s():
    """Slide 29: contours of S, the start with the arrow that points
    downhill (the first step of slide 30, 20.30 along a and 0.65 along b
    times eta), the lowest point."""
    f, start, s0, step, _, kw = _map(ex.WIDE, MAP_LEVELS)
    fig = ex.surface_two_parameters(
        start=(*start, f"start (0, 8):  $S$ = {s0:.2f}"),
        downhill=(step[0] - start[0], step[1] - start[1]),
        lowest=(f["a"], f["b"], f"lowest ({f['a']:.3f}, {f['b']:.2f}):  $S$ = {f['S']:.2f}"), **kw)
    style.save(fig, "viz_p10_map_of_s")


def _map_of_s_step():
    """Slide 30: the same map, small, with the first step of eta = 0.003
    drawn from (0, 8) to (0.0609, 8.0020)."""
    f, start, _, step, _, kw = _map((4.6, 3.8), MAP_LEVELS, label_levels=[6, 12, 20, 35])   # half a slide wide
    fig = ex.surface_two_parameters(
        start=start, steps=[step], lowest=(f["a"], f["b"]), **kw)
    ax = fig.axes[0]
    # the two labels in a cleared patch, as the contours' own numbers stand
    clear = dict(boxstyle="square,pad=0.05", fc=style.BG, ec="none")
    for (a, b), text, at, ha, colour in ((start, "(0, 8)", (-9, 0), "right", ex.DATA),
                                         (step, f"({step[0]:.4f}, {step[1]:.4f})", (2, 9), "left", style.C1)):
        ax.annotate(text, xy=(a, b), xytext=at, textcoords="offset points", color=colour, fontsize=ex.TEXT_PT,
                    ha=ha, va="bottom" if ha == "left" else "center", linespacing=1.3, zorder=5, bbox=clear)
    style.save(fig, "viz_p10_map_of_s_step")


def _best_line():
    """The least-squares line through the ten years, no error bars: its
    misses as sticks, the mean point it passes through, the two trial lines
    dashed."""
    t, y = YEARS[TEN], Y[TEN]
    f = fit_line(t - X0, y)
    _same(f["a"], "line_a", tol=6e-6), _same(f["b"], "line_b")
    _same(f["b"] + f["a"] * 4.5, "line_at_mid")
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ends = np.array([2014.4, 2024.9])
    for name, (a, b) in (("A", (0.0, 8.0)), ("B", (0.2, 7.5))):
        ax.plot(ends, b + a * (ends - X0), color=style.DIM, lw=1.1, ls="--", zorder=1)
        ax.text(ends[1] - 0.08, b + a * (ends[1] - X0) + (0.04 if name == "B" else -0.05), name,
                color=style.FG2, fontsize=11.5, ha="right", va="bottom" if name == "B" else "top")
    line = f["b"] + f["a"] * (t - X0)
    ax.plot(ends, f["b"] + f["a"] * (ends - X0), color=style.C1, lw=2.2, zorder=3)
    ax.vlines(t, line, y, color=style.C2, lw=1.5, zorder=2)
    ax.plot(t, y, "o", color=style.FG, ms=7, zorder=5)
    ax.plot(X0 + f["xm"], f["ym"], "+", color=style.C1, ms=13, mew=1.8, zorder=6)
    ax.annotate(f"({f['xm']:.1f}, {f['ym']:.2f})", xy=(X0 + f["xm"], f["ym"]), xytext=(-8, -15),
                textcoords="offset points", color=style.C1, fontsize=11.5, ha="right", va="top")
    ax.text(0.03, 0.95, f"{f['b']:.2f} + {f['a']:.3f} $x$\n$S$ = {f['S']:.2f} °C²",
            transform=ax.transAxes, color=style.C1, fontsize=ex.TEXT_PT, ha="left", va="top",
            linespacing=1.4)
    ax.set(ylabel=T_LABEL, xlim=tuple(ends), ylim=(6.6, 9.8))
    _year_ticks(ax)
    style.save(fig, "viz_p10_best_line")


# ---- slides 40 to 55: the uncertainty of the slope ---------------------------------------------

def _flat():
    y = Y[TEN]
    mean = _same(float(y.mean()), "ten_mean")
    s = _same(float(y.std(ddof=1)), "s_ten")
    return YEARS[TEN], y, mean, s


def _error_bars():
    """The ten points with bars of ± sigma_i = s = 0.753 °C and the flat line
    at 8.03; the bar of 2015 read out; the bars that do not reach the line."""
    t, y, mean, s = _flat()
    _same(int((np.abs(y - mean) <= s).sum()), "bars_reaching_mean")
    fig = ex.error_bar(t, y, s, level=mean, read=0, unit="°C", xlabel="year", ylabel=T_LABEL,
                       xticks=t, xticklabels=[f"{int(v)}" for v in t],
                       xlim=(2013.75, 2024.75), ylim=(5.1, 10.5))
    style.save(fig, "viz_p10_error_bars")


def _error_bars_2024():
    """The figure of slide 40 with the miss of 2024 measured in bars:
    (9.323 - 8.033) / 0.753 = 1.71."""
    t, y, mean, s = _flat()
    _same((y[-1] - mean) / s, "z_2024_flat")
    fig = ex.miss_and_pull(t, y, mean, part="one", sigma=s, mark=len(t) - 1, unit="°C",
                           xlabel="year", ylabel=T_LABEL, model_label=f"{mean:.2f}",
                           model_label_at=(2013.85, mean + 0.04, "left", "bottom"),
                           xticks=t, xticklabels=[f"{int(v)}" for v in t],
                           xlim=(2013.75, 2025.35), ylim=(5.7, 10.9))
    style.save(fig, "viz_p10_error_bars_2024")


def _pulls():
    """The ten points with bars of ± sigma_i = 0.724 °C and the best line;
    under them the ten pulls with the band of ± 1."""
    t, y = YEARS[TEN], Y[TEN]
    f = fit_line(t - X0, y)
    _same(f["sigma_i"], "line_sigma_i", tol=6e-6)
    _same((y - f["b"] - f["a"] * (t - X0)) / f["sigma_i"], "line_pulls")
    fig = ex.miss_and_pull(t, y, lambda v: f["b"] + f["a"] * (v - X0), part="pulls",
                           sigma=f["sigma_i"], xlabel="year", ylabel=T_LABEL,
                           xticks=t, xticklabels=[f"{int(v)}" for v in t],
                           xlim=(2014.4, 2024.9), ylim=(5.9, 10.4))
    style.save(fig, "viz_p10_pulls")


def _slope_interval():
    """Where the ten years' slope lies, +1.05 ± 0.80 °C per decade, with
    sigma_i taken from the same ten points: Student's t with 8 degrees of
    freedom. 65% within one ± (+0.26 to +1.85), 95% within 2.31 of them
    (-0.78 to +2.89), zero inside."""
    a, s = num("line_a_per_decade"), num("line_sigma_a_per_decade")
    f = fit_line(YEARS[TEN] - X0, Y[TEN])
    _same(10 * f["a"], "line_a_per_decade"), _same(10 * f["sigma_a"], "line_sigma_a_per_decade")
    a, s = 10 * f["a"], 10 * f["sigma_a"]          # unrounded: the ends then print as on the slide
    k95, dof = num("student_t_8_975"), 8
    _same([a - s, a + s], "interval_68_per_decade")
    _same([10 * (f["a"] + k * f["sigma_a"]) for k in (-k95, k95)], "interval_95_per_decade")
    norm = math.gamma((dof + 1) / 2) / (math.sqrt(dof * math.pi) * math.gamma(dof / 2))

    def pdf(v):
        return norm * (1 + ((v - a) / s) ** 2 / dof) ** (-(dof + 1) / 2) / s

    for k, share in ((1, num("student_t_8_within")[0]), (k95, 95.0)):     # the areas drawn
        v = np.linspace(a - k * s, a + k * s, 4001)
        area = 100 * float(np.sum((pdf(v)[1:] + pdf(v)[:-1]) / 2 * np.diff(v)))
        assert abs(area - share) < 0.06, (k, area, share)
    t = np.linspace(a - 4 * s, a + 4 * s, 600)
    top = pdf(a)
    fig, ax = plt.subplots(figsize=ex.SIDE)
    for k, alpha in ((k95, 0.18), (1, 0.40)):
        v = np.linspace(a - k * s, a + k * s, 400)
        ax.fill_between(v, pdf(v), color=ex.MODEL, alpha=alpha, lw=0)
    ax.plot(t, pdf(t), color=ex.MODEL, lw=2)
    for k, h, label in ((1, 0.33, "65%"), (k95, 0.045, "95%")):
        ax.annotate("", xy=(a - k * s, h * top), xytext=(a + k * s, h * top),
                    arrowprops=dict(arrowstyle="<->", color=ex.DATA, lw=1.1, shrinkA=0, shrinkB=0,
                                    mutation_scale=10))
        ax.text(a, (h + 0.025) * top, label, ha="center", va="bottom", fontsize=13, color=ex.DATA)
    ax.plot([0, 0], [0, 1.06 * top], color=ex.REF, lw=1.2, ls="--")
    ax.text(0, 1.075 * top, "no trend", color=style.FG2, fontsize=11.5, ha="center", va="bottom")
    marks = [a - k95 * s, a - s, a, a + s, a + k95 * s]
    ax.set_xticks(marks, [style.signed(v, 2) for v in marks])
    ax.minorticks_off()
    ax.set(xlabel=f"slope $a$ ({PER_DECADE})", ylabel=f"density (per {PER_DECADE})",
           xlim=(t[0], t[-1]), ylim=(0, 1.2 * top))
    style.save(fig, "viz_p10_slope_interval")


BLOCKS = ((1881, 1920), (1921, 1960), (1961, 1990), (1991, 2014), (2015, 2024))


def _misses_134():
    """The misses of the line fitted to all 134 counted years, in order, with
    the mean miss of five stretches of years: the last twelve
    lie all above."""
    t = np.array(MEANS["all_counted"]["years"], float)
    y = np.array(MEANS["all_counted"]["means"], float)
    f = fit_line(t - X0, y)
    d = y - f["b"] - f["a"] * (t - X0)
    stored = num("all_years_misses_blocks")
    fig, ax = plt.subplots(figsize=ex.WIDE)
    last = t >= 2013                                # the run of twelve; the bar below it is the mean of 2015-2024
    ax.axhline(0, color=style.C1, lw=1.8, zorder=2)
    ax.plot(t[~last], d[~last], "o", color=style.FG, ms=4, zorder=3)
    ax.plot(t[last], d[last], "o", color=style.C3, ms=5, zorder=4)
    for lo, hi in BLOCKS:
        sel = (t >= lo) & (t <= hi)
        n, m, above = stored[f"{lo}-{hi}"]
        assert sel.sum() == n and abs(d[sel].mean() - m) < 0.0051 and (d[sel] > 0).sum() == above
        colour = style.C3 if lo == BLOCKS[-1][0] else style.C2
        ax.plot([lo - 0.5, hi + 0.5], [d[sel].mean()] * 2, color=colour, lw=3, zorder=5,
                solid_capstyle="butt")
        ax.text((lo + hi) / 2, -3.05, f"{lo}–{hi}\n{style.signed(m, 2)}", color=colour, fontsize=12,
                ha="center", va="center", linespacing=1.3)
    ax.text(1879.5, 2.45, "bars: the mean miss of a stretch of years (°C)", color=style.FG2,
            fontsize=11.5, ha="left", va="center")
    ax.set(xlabel="year", ylabel="miss from the line (°C)", xlim=(1878, 2027.5), ylim=(-3.6, 2.8))
    style.save(fig, "viz_p10_misses_134")


def _line_and_bend():
    """The four windows of the table, each with its least-squares line and
    with a term c x² added: the fall of chi-squared from one to the other."""
    checks = num("line_checks")
    t = np.array(MEANS["all_counted"]["years"], float)
    y = np.array(MEANS["all_counted"]["means"], float)
    fig, axes = plt.subplots(1, 4, figsize=(9.4, 2.0), sharey=True)
    for ax, start, ticks in zip(axes, (2015, 1991, 1961, 1881),
                                ((2015, 2019, 2023), (1995, 2005, 2015), (1970, 1990, 2010), (1900, 1940, 1980, 2020))):
        sel = t >= start
        x, v = t[sel] - X0, y[sel]
        f = fit_line(x, v)
        bend = np.polynomial.Polynomial.fit(x, v, 2)
        fall = (f["S"] - float(((v - bend(x)) ** 2).sum())) / f["sigma_i"] ** 2
        assert abs(fall - checks[str(start)]["fall"]) < 0.0051, (start, fall)
        pad = 0.04 * (x[-1] - x[0])
        xx = np.linspace(x[0] - pad, x[-1] + pad, 200)
        ax.plot(t[sel], v, "o", color=style.FG, ms=2.6 if start < 1991 else 4, zorder=2)
        ax.plot(xx + X0, f["b"] + f["a"] * xx, color=style.C1, lw=2, zorder=3)
        ax.plot(xx + X0, bend(xx), color=style.C2, lw=2, ls=(0, (4, 2)), zorder=4)
        ax.set_xticks(ticks, [str(k) for k in ticks])
        ax.minorticks_off()
        ax.set(xlim=(xx[0] + X0, xx[-1] + X0), ylim=(4, 10.4), xlabel="year")
    axes[0].set_ylabel("yearly mean (°C)")
    axes[1].text(0.05, 0.93, "line", color=style.C1, fontsize=ex.TEXT_PT, ha="left", va="top", transform=axes[1].transAxes)
    axes[1].text(0.25, 0.93, "with the bend", color=style.C2, fontsize=ex.TEXT_PT, ha="left", va="top", transform=axes[1].transAxes)
    style.save(fig, "viz_p10_line_and_bend")


def _answer():
    """Chi-squared over the slope for 1991-2024, the intercept following the
    slope: the fitted number, its ± where chi-squared has risen by 1, and
    how far above the minimum a slope of zero lies."""
    t, y, f = window(1991)
    a, sa = 10 * f["a"], 10 * f["sigma_a"]                 # per decade
    row = num("start_year_table")["1991"]
    assert abs(a - row["a_per_decade"]) < 6e-4 and abs(sa - row["sigma_a_per_decade"]) < 6e-4
    chi_min = f["S"] / f["sigma_i"] ** 2                   # = N - 2

    def chi2(slope):          # b re-fitted at each slope: one sigma_a away adds 1
        return chi_min + ((np.asarray(slope, float) - a) / sa) ** 2

    drop = _same(float(chi2(0.0)) - chi_min, "chi2_drop_34_years")
    lo, hi = -0.12, 1.18
    aa = np.linspace(lo, hi, 400)
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.plot(aa, chi2(aa), color=style.C1, lw=2.2, zorder=3)
    ax.plot([lo, hi], [chi_min, chi_min], color=style.DIM, lw=1.0, zorder=1)
    ax.plot([lo, hi], [chi_min + 1, chi_min + 1], color=style.C2, lw=1.3, zorder=2)
    base = 26.5
    for v in (a - sa, a + sa):
        ax.plot([v, v], [base, chi_min + 1], color=style.C2, lw=1.2, ls=":", zorder=2)
    ax.annotate("", xy=(a + sa, 29.2), xytext=(a - sa, 29.2),
                arrowprops=dict(arrowstyle="<->", color=style.C2, lw=1.2, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    ax.text(a + sa + 0.03, 29.2, style.pm(a, sa, sign=True), color=style.C2, fontsize=13,
            ha="left", va="center")
    ax.text(hi - 0.02, chi_min + 1.25, r"$\chi^2_{\min}$ + 1", color=style.C2, fontsize=ex.TEXT_PT,
            ha="right", va="bottom")
    ax.text(lo + 0.31, chi_min - 0.35, rf"$\chi^2_{{\min}}$ = {chi_min:.2f}", color=style.FG2,
            fontsize=11.5, ha="left", va="top")
    ax.plot([0, 0], [base, float(chi2(0.0))], color=style.DIM, lw=1.2, ls="--", zorder=1)
    ax.plot(0, float(chi2(0.0)), "o", ms=6, mfc=style.BG, mec=style.FG, mew=1.4, zorder=5)
    ax.annotate(f"no trend: $\\chi^2$ higher by {drop:.1f},\n"
                f"{math.sqrt(drop):.1f} standard errors away",
                xy=(0, float(chi2(0.0))), xytext=(9, 2), textcoords="offset points",
                color=style.FG, fontsize=ex.TEXT_PT, ha="left", va="center", linespacing=1.35)
    ax.set(xlabel=f"slope $a$, 1991–2024 ({PER_DECADE})", ylabel=r"$\chi^2$",
           xlim=(lo, hi), ylim=(base, 62))
    style.save(fig, "viz_p10_answer")


def toys():
    """The 1000 simulated decades of the data script: ten values about
    7.559 + 0.1052 x with a Gaussian scatter of 0.724 °C, fitted each time
    (NumPy default_rng(2027)); slopes and their own ± in °C per decade."""
    x = np.arange(10.0)
    rng = np.random.default_rng(num("toys_seed"))
    slopes, own = [], []
    for _ in range(1000):
        f = fit_line(x, 7.559 + 0.1052 * x + rng.normal(0.0, 0.724, 10))
        slopes.append(10 * f["a"])
        own.append(10 * f["sigma_a"])
    slopes, own = np.array(slopes), np.array(own)
    _same(float(slopes.mean()), "toys_slope_mean_per_decade")
    _same(float(slopes.std(ddof=1)), "toys_slope_scatter_per_decade")
    _same(int((np.abs(slopes - 1.052) <= own).sum()), "toys_within_own_sigma")
    return slopes, own


def _toys():
    """For the Curious: the histogram of the 1000 simulated slopes, with the
    Gaussian of the fit (+1.05 ± 0.80) over it and the fitted slope marked."""
    slopes, _ = toys()
    a, s = num("line_a_per_decade"), num("line_sigma_a_per_decade")
    width = 0.25
    edges = np.arange(-2.0, 4.0 + width / 2, width)
    assert edges[0] <= slopes.min() and slopes.max() <= edges[-1]
    counts, _ = np.histogram(slopes, edges)
    fig, ax = plt.subplots(figsize=ex.SIDE)
    ax.stairs(counts, edges, fill=True, color=style.FG, alpha=0.16, lw=0, zorder=2)
    ax.stairs(counts, edges, color=style.FG, lw=1.3, zorder=3,
              label=f"1000 simulated decades:\nmean {style.signed(slopes.mean(), 2)}, "
                    f"scatter {slopes.std(ddof=1):.2f}")
    v = np.linspace(edges[0], edges[-1], 400)
    gauss = 1000 * width * np.exp(-(v - a) ** 2 / (2 * s ** 2)) / (s * math.sqrt(2 * math.pi))
    ax.plot(v, gauss, color=style.C1, lw=2, zorder=4,
            label=f"Gaussian of the fit:\n{style.pm(a, s, sign=True)}")
    top = 1.32 * max(counts.max(), gauss.max())
    ax.plot([a, a], [0, 1.1 * gauss.max()], color=style.C1, lw=1.3, ls="--", zorder=4)
    ax.text(a, 1.12 * gauss.max(), f"fitted {style.signed(a, 2)}", color=style.C1,
            fontsize=ex.TEXT_PT, ha="center", va="bottom")
    ax.legend(loc="upper left", fontsize=11, handlelength=1.4, labelspacing=0.7)
    ax.set(xlabel=f"slope of one simulated decade ({PER_DECADE})",
           ylabel=f"simulated decades in a bin of {width:g}", xlim=(edges[0], edges[-1]),
           ylim=(0, top))
    style.save(fig, "viz_p10_toys")


FIGURES = {
    "viz_p10_opening": _opening,
    "viz_p10_misses": _misses,
    "viz_p10_nudge": _nudge,
    "viz_p10_ten_years": _ten_years,
    "viz_p10_line_parts": _line_parts,
    "viz_p10_trial_lines": _trial_lines,
    "viz_p10_cut_along_a": _cut_along_a,
    "viz_p10_map_of_s": _map_of_s,
    "viz_p10_map_of_s_step": _map_of_s_step,
    "viz_p10_best_line": _best_line,
    "viz_p10_error_bars": _error_bars,
    "viz_p10_error_bars_2024": _error_bars_2024,
    "viz_p10_pulls": _pulls,
    "viz_p10_slope_interval": _slope_interval,
    "viz_p10_misses_134": _misses_134,
    "viz_p10_line_and_bend": _line_and_bend,
    "viz_p10_answer": _answer,
    "viz_p10_toys": _toys,
}
