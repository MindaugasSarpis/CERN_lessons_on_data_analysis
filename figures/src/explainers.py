"""One picture per notion (course 2027, build design 6.5).

A notion that a figure shows for the first time (an error bar, a miss, a
pull, a derivative, a contour map, the areas of a Gaussian, ...) gets one
drawing, made here, and every deck that needs the notion shows the same
drawing with its own numbers: the week that introduces it on an explainer
slide, a later week on a recall slide. So each function takes the deck's
numbers and labels and returns a Matplotlib figure; the week's module
(pNN_figures.py) saves it under its own name:

    fig = explainers.error_bar(years, means, 0.753, level=8.033, ...)
    style.save(fig, "viz_p10_error_bars")

The roles of the colours are the same in every drawing: the data in the
text colour (DATA), the model or the curve under discussion in the accent
(MODEL), a miss, a nudge or a second line in coral (MISS), a third in mint
(THIRD), reference lines and bands in the dim grey (REF). No drawing has a
title: the slide has it. Numbers are written as the slides write them
(style.signed, style.pm, style.thousands: a true minus, ± with spaces).

Built: error_bar, gaussian_areas, derivative_as_slope, miss_and_pull,
surface_two_parameters (the five of P10), log_axis (P2), bin_and_density,
box_whiskers with box_numbers (P7), fit_components_and_tail with
count_points, pull_panel and tail_area (P11). The others are stubs with their
signature and what they are to draw; the week named in each builds it.
"""
import math

import matplotlib.patches as mpatches
import matplotlib.patheffects as patheffects
import matplotlib.pyplot as plt
import numpy as np

import style

SIDE = (6.2, 4.3)    # one plot beside its caption or table (grid-side), about 3:2
WIDE = (9.4, 3.5)    # the full width under a slide's title and caption
FULL = (10.9, 6.1)   # a slide of its own, 16:9

DATA = style.FG
MODEL = style.C1     # = the accent
MISS = style.C2
THIRD = style.C3
REF = style.DIM
TEXT_PT = 12         # text inside a plot


def halo(artist, width: float = 3.5):
    """Text that crosses lines (a label on a contour map) keeps a rim of the
    slide's background, so it reads without a box around it."""
    artist.set_path_effects([patheffects.withStroke(linewidth=width, foreground=style.BG)])
    return artist


def _line_span(ax, f, lo, hi, **kw):
    xs = np.linspace(lo, hi, 200)
    return ax.plot(xs, np.asarray(f(xs), float) * np.ones_like(xs), **kw)


def _as_model(model):
    """A model given as one number is the flat line at that number."""
    return model if callable(model) else (lambda x, m=float(model): np.full(np.shape(x), m))


# ---- error bar ---------------------------------------------------------------------

def error_bar(x, y, sigma, *, level=None, read=0, xlabel, ylabel, unit="",
              decimals=2, level_label=None, sigma_label=r"$\sigma_i$", xticks=None,
              xticklabels=None, xlim=None, ylim=None, size=SIDE):
    """An error bar is the point ± sigma.

    The points (x, y), each with a bar from y − sigma to y + sigma. One bar,
    of the point number `read`, is read out: its value ± sigma written above
    it, and half its length marked as sigma_label. With `level` (the value
    the bars are compared with: a mean, a model's flat line) the line is
    drawn in the model's colour, the bars that do not reach it are drawn in
    the second colour, and the legend counts both kinds ("about two bars in
    three reach the right value").

    sigma: one number for all points, or one per point. unit: written after
    the read-out value ("°C"). level_label: the text at the line (default:
    the level to `decimals`).
    """
    x, y = np.asarray(x, float), np.asarray(y, float)
    sig = np.broadcast_to(np.asarray(sigma, float), y.shape)
    fig, ax = plt.subplots(figsize=size)
    step = np.min(np.diff(np.sort(x))) if len(x) > 1 else 1.0
    lo, hi = xlim or (x.min() - 1.15 * step, x.max() + 0.75 * step)
    bar = dict(fmt="o", ms=6.5, capsize=4.5, elinewidth=1.6, capthick=1.6, zorder=5)
    if level is None:
        ax.errorbar(x, y, yerr=sig, color=DATA, **bar)
    else:
        ax.plot([lo, hi], [level, level], color=MODEL, lw=2, zorder=2)
        ax.text(hi - 0.12 * step, level, level_label or style.thousands(level, decimals),
                color=MODEL, fontsize=TEXT_PT, ha="right", va="bottom")
        reach = np.abs(y - level) <= sig
        n = int(reach.sum())
        level_text = style.thousands(level, decimals)
        for sel, colour, label in (
                (reach, DATA, f"bar reaches {level_text}: {n} of {len(y)}"),
                (~reach, MISS, f"bar does not: {len(y) - n} of {len(y)}")):
            if sel.any():
                ax.errorbar(x[sel], y[sel], yerr=sig[sel], color=colour, label=label, **bar)
        ax.legend(loc="lower right", fontsize=11, handletextpad=0.3)
    # The bar that is read out: value ± sigma above it, sigma marked on its upper half.
    k = read
    colour = DATA if level is None or abs(y[k] - level) <= sig[k] else MISS
    xr = x[k] - 0.42 * step
    ax.annotate("", xy=(xr, y[k] + sig[k]), xytext=(xr, y[k]),
                arrowprops=dict(arrowstyle="<->", color=colour, lw=1.1, shrinkA=0, shrinkB=0,
                                mutation_scale=9))
    ax.text(xr - 0.1 * step, y[k] + sig[k] / 2, sigma_label, color=colour, fontsize=TEXT_PT,
            ha="right", va="center")
    text = f"{style.thousands(y[k], decimals)} ± {style.thousands(sig[k], decimals)}"
    ax.annotate(f"{text} {unit}".rstrip(), xy=(x[k], y[k] + sig[k]), xytext=(-18, 7),
                textcoords="offset points", color=colour, fontsize=TEXT_PT, ha="left", va="bottom")
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=(lo, hi))
    if ylim:
        ax.set_ylim(*ylim)
    else:                  # room above the highest bar for the read-out
        bottom, top = ax.get_ylim()
        ax.set_ylim(bottom, top + 0.14 * (top - bottom))
    if xticks is not None:
        ax.set_xticks(xticks, xticklabels)
    return fig


def standard_error(values, *, xlabel, unit="", groups=(1, 4, 16), size=SIDE):
    """STUB (P9, "Uncertainty of a Measurement"): the mean of n values is known
    √n times better than one value.

    To draw: the n values as a strip of points with the bar of one value
    (± s), and beside it the mean with its bar (± s ÷ √n); under them the
    same for each n of `groups` drawn from the values, so the bar is seen to
    halve when n grows fourfold. Reads out s, n, s ÷ √n with style.pm.
    Shares its bar (cap, weight, read-out) with error_bar()."""
    raise NotImplementedError("explainers.standard_error: built with P9")


# ---- the Gaussian and its areas ---------------------------------------------------

def gaussian_areas(mu, sigma, *, xlabel, ylabel, ticks=None, decimals=2, sign=False,
                   reference=None, rug=None, rug_label=None, size=SIDE):
    """The Gaussian of centre mu and width sigma, with the area within one
    sigma (68%) and within two (95%) shaded and named.

    The x axis carries five marks, mu and mu ± 1, 2 sigma, written to
    `decimals` (with their sign if `sign`); `ticks` gives the five labels
    when the deck prints rounded values of its own. reference = (x, label):
    a dashed line at a value to compare with ("no trend" at 0). rug: values
    drawn as short strokes under the curve (the data the curve describes),
    named by rug_label.
    """
    t = np.linspace(mu - 3.6 * sigma, mu + 3.6 * sigma, 500)
    pdf = np.exp(-(t - mu) ** 2 / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi))
    top = pdf.max()
    fig, ax = plt.subplots(figsize=size)
    two, one = np.abs(t - mu) <= 2 * sigma, np.abs(t - mu) <= sigma
    ax.fill_between(t[two], pdf[two], color=MODEL, alpha=0.18, lw=0)
    ax.fill_between(t[one], pdf[one], color=MODEL, alpha=0.40, lw=0)
    ax.plot(t, pdf, color=MODEL, lw=2)
    for k, h, label in ((1, 0.33, "68%"), (2, 0.045, "95%")):
        ax.annotate("", xy=(mu - k * sigma, h * top), xytext=(mu + k * sigma, h * top),
                    arrowprops=dict(arrowstyle="<->", color=DATA, lw=1.1, shrinkA=0, shrinkB=0,
                                    mutation_scale=10))
        ax.text(mu, (h + 0.025) * top, label, ha="center", va="bottom", fontsize=13, color=DATA)
    if reference is not None:
        xr, label = reference
        ax.plot([xr, xr], [0, 1.06 * top], color=REF, lw=1.2, ls="--")
        ax.text(xr, 1.075 * top, label, color=style.FG2, fontsize=11.5, ha="center", va="bottom")
    bottom = 0.0
    if rug is not None:
        bottom = -0.09 * top
        ax.vlines(rug, -0.07 * top, -0.015 * top, color=DATA, lw=1.6)
        if rug_label:
            ax.text(t[-1], -0.045 * top, rug_label + " ", color=style.FG2, fontsize=11,
                    ha="right", va="center")
        ax.axhline(0, color=DATA, lw=0.8)
    marks = [mu + k * sigma for k in (-2, -1, 0, 1, 2)]
    fmt = style.signed if sign else style.thousands
    ax.set_xticks(marks, ticks or [fmt(v, decimals) for v in marks])
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=(t[0], t[-1]), ylim=(bottom, 1.2 * top))
    return fig


# ---- the derivative as a slope ----------------------------------------------------

def derivative_as_slope(f, x0, nudges, *, xlim, xlabel, ylabel, ylim=None, decimals=2,
                        point_label=None, labels=None, tangent=False, tangent_label=None,
                        lowest=None, note=None, size=SIDE):
    """The slope of a curve at a point, from nudges: the curve f, the point
    at x0, the point at x0 + h for each h of `nudges`, and the straight line
    through each pair (the secant), named by its h and its rate, the change
    of f divided by h. The smaller the nudge, the closer the line to the
    curve at x0.

    labels: {h: (x, y, ha, va)}, where each secant's text goes (default: at
    the right end of its line). tangent: also draw the line that touches the
    curve at x0 (off by default: a deck draws no tangent before it has
    named one); its rate is found from a nudge of 1e-6 and written as
    tangent_label. lowest = (x, text): the lowest point of the curve, an open
    mark with a dashed line down to the axis and its text at the foot of
    that line, on its left. note: a line of text in the upper left corner
    ("b held at 8 °C").
    """
    fig, ax = plt.subplots(figsize=size)
    xs = np.linspace(*xlim, 400)
    ax.plot(xs, f(xs), color=MODEL, lw=2, zorder=3)
    y0 = float(f(x0))
    span = xlim[1] - xlim[0]
    colours = (MISS, THIRD, style.C4, style.C5)
    for h, colour in zip(nudges, colours):
        y1 = float(f(x0 + h))
        rate = (y1 - y0) / h
        ax.plot(xs, y0 + rate * (xs - x0), color=colour, lw=1.4, zorder=4)
        ax.plot(x0 + h, y1, "o", ms=6.5, mfc=style.BG, mec=colour, mew=1.6, zorder=6)
        text = f"$h$ = {h:g}:  {style.signed(rate, decimals)}"
        x_t, y_t, ha, va = (labels or {}).get(h, (xlim[1] - 0.02 * span,
                                                 y0 + rate * (xlim[1] - x0), "right", "bottom"))
        ax.text(x_t, y_t, text, color=colour, fontsize=TEXT_PT, ha=ha, va=va)
    if tangent:
        rate = (float(f(x0 + 1e-6)) - y0) / 1e-6
        ax.plot(xs, y0 + rate * (xs - x0), color=DATA, lw=1.2, ls=(0, (5, 3)), zorder=4)
        if tangent_label:
            x_t, y_t, ha, va = tangent_label[1:] if isinstance(tangent_label, tuple) else (
                xlim[0] + 0.02 * span, y0 + rate * (xlim[0] - x0), "left", "bottom")
            ax.text(x_t, y_t, tangent_label[0] if isinstance(tangent_label, tuple)
                    else tangent_label, color=DATA, fontsize=TEXT_PT, ha=ha, va=va)
    ax.plot(x0, y0, "o", ms=7, color=DATA, zorder=7)
    if point_label:
        text, dx, dy, ha, va = point_label
        ax.annotate(text, xy=(x0, y0), xytext=(dx, dy), textcoords="offset points",
                    color=DATA, fontsize=TEXT_PT, ha=ha, va=va)
    if note:
        ax.text(0.03, 0.95, note, transform=ax.transAxes, color=DATA, fontsize=TEXT_PT,
                ha="left", va="top")
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=xlim)
    if ylim:
        ax.set_ylim(*ylim)
    if lowest is not None:
        xl, text = lowest
        yl, foot = float(f(xl)), ax.get_ylim()[0]
        ax.plot([xl, xl], [foot, yl], color=REF, lw=1.0, ls="--", zorder=1)
        ax.plot(xl, yl, "o", ms=5.5, mfc=style.BG, mec=style.FG2, mew=1.3, zorder=5)
        ax.annotate(text, xy=(xl, foot), xytext=(-6, 7), textcoords="offset points",
                    color=style.FG2, fontsize=11, ha="right", va="bottom", linespacing=1.3)
        ax.set_ylim(foot, ax.get_ylim()[1])
    return fig


# ---- miss and pull ----------------------------------------------------------------

def miss_and_pull(x, y, model, *, part="misses", sigma=None, mark=None, numbers="all",
                  xlabel, ylabel, unit="", decimals=2, sigma_decimals=None, model_label=None,
                  model_label_at=None,
                  sigma_name=r"$\sigma_i$", pull_label="pull", xticks=None, xticklabels=None,
                  xlim=None, ylim=None, pull_ylim=None, size=SIDE, ax=None):
    """A miss is data minus model; a pull is the miss counted in error bars.
    One drawing in three parts, each the one before with one thing added:

    part="misses"  the points, the model's line, and each miss as a stick
                   from the line to its point with its signed number. No
                   error bars. `numbers`: "all", or the indices of the
                   points whose miss is written, or None. `ax`: draw into an
                   existing axes (two trial lines side by side) and return
                   its figure.
    part="one"     the points with their error bars of ± sigma, the line,
                   and the miss of the point `mark` measured against a ruler
                   whose marks are one bar apart: "+1.29 °C = 1.71 bars".
    part="pulls"   upper panel: the points with their bars and the line;
                   lower panel: the pull of every point, with the band of
                   ± 1 and the largest pull (or the point `mark`) written.

    model: a function of x, or one number for a flat line. sigma: one number
    or one per point (parts "one" and "pulls"). unit: of y, written after a
    miss ("°C"). decimals: of a miss; sigma_decimals: of the bar's length in
    part "one" (default: one more). model_label: text at the line, at
    model_label_at = (x, y, ha, va) or by the line's right end.
    """
    x, y = np.asarray(x, float), np.asarray(y, float)
    f = _as_model(model)
    fx = np.asarray(f(x), float)
    d = y - fx
    step = np.min(np.diff(np.sort(x))) if len(x) > 1 else 1.0
    lo, hi = xlim or (x.min() - 0.6 * step, x.max() + 0.6 * step)

    def line(a):
        _line_span(a, f, lo, hi, color=MODEL, lw=2, zorder=2)
        if model_label:
            xt, yt, ha, va = model_label_at or (hi - 0.1 * step, float(f(np.array([hi]))[0]),
                                                "right", "bottom")
            a.text(xt, yt, model_label, color=MODEL, fontsize=TEXT_PT, ha=ha, va=va)

    def axes_labels(a, bottom=True):
        a.set_xlim(lo, hi)
        if xticks is not None:
            a.set_xticks(xticks, xticklabels if bottom else None)
        if bottom:
            a.set_xlabel(xlabel)

    if part == "misses":
        fig = ax.figure if ax is not None else plt.figure(figsize=size)
        ax = ax or fig.add_subplot()
        line(ax)
        ax.vlines(x, fx, y, color=MISS, lw=1.8, zorder=3)
        ax.plot(x, y, "o", color=DATA, ms=7, zorder=5)
        ax.set_ylabel(ylabel)
        axes_labels(ax)
        if ylim:
            ax.set_ylim(*ylim)
        # Each number beside the middle of its stick: on the right, unless the
        # next stick passes there and the one before does not.
        pad = 0.04 * abs(np.subtract(*ax.get_ylim()))
        order = [int(k) for k in np.argsort(x)]

        def crossed(rank, level):
            if not 0 <= rank < len(order):
                return False
            j = order[rank]
            return min(y[j], fx[j]) - pad <= level <= max(y[j], fx[j]) + pad

        for k in (range(len(x)) if numbers == "all" else (numbers or ())):
            mid, rank = (y[k] + fx[k]) / 2, order.index(k)
            left = crossed(rank + 1, mid) and not crossed(rank - 1, mid)
            ax.annotate(style.signed(d[k], decimals), xy=(x[k], mid),
                        xytext=(-6 if left else 6, 0), textcoords="offset points", color=MISS,
                        fontsize=TEXT_PT, ha="right" if left else "left", va="center")
        return fig

    if sigma is None:
        raise ValueError(f'miss_and_pull(part="{part}") needs sigma')
    sig = np.broadcast_to(np.asarray(sigma, float), y.shape)
    z = d / sig
    bar = dict(fmt="o", color=DATA, ms=6.5, capsize=4, elinewidth=1.4, capthick=1.4, zorder=5)

    if part == "one":
        k = len(x) - 1 if mark is None else mark
        fig, ax = plt.subplots(figsize=size)
        hi_one = hi + 0.55 * step if xlim is None else hi
        hi = hi_one
        line(ax)
        ax.errorbar(x, y, yerr=sig, **bar)
        # The ruler: beside the marked point, from the line, one mark per bar.
        xr = x[k] + 0.42 * step
        up = 1 if d[k] >= 0 else -1
        whole = int(math.floor(abs(z[k]))) + 1
        ax.plot([xr, xr], [fx[k], y[k]], color=MISS, lw=2.2, zorder=6, solid_capstyle="butt")
        ax.plot([xr, xr], [y[k], fx[k] + up * whole * sig[k]], color=MISS, lw=1.2,
                ls=(0, (2, 2)), zorder=6)
        for n in range(whole + 1):
            yn = fx[k] + up * n * sig[k]
            ax.plot([xr - 0.11 * step, xr + 0.11 * step], [yn, yn], color=MISS, lw=1.4, zorder=6)
            ax.text(xr + 0.2 * step, yn, str(n), color=MISS, fontsize=11, ha="left", va="center")
        ax.plot([x[k], xr], [y[k], y[k]], color=MISS, lw=1.0, ls=(0, (1, 2)), zorder=4)
        bar_length = style.thousands(
            sig[k], decimals + 1 if sigma_decimals is None else sigma_decimals)
        ax.text(0.035, 0.95,
                f"miss: {style.signed(d[k], decimals)} {unit}\n"
                f"= {style.thousands(abs(z[k]), 2)} bars of {sigma_name} = {bar_length} {unit}",
                transform=ax.transAxes, color=MISS, fontsize=TEXT_PT, ha="left", va="top",
                linespacing=1.45)
        ax.set_ylabel(ylabel)
        axes_labels(ax)
        if ylim:
            ax.set_ylim(*ylim)
        else:              # room above the points for the two lines of text
            bottom, top = ax.get_ylim()
            ax.set_ylim(bottom, top + 0.25 * (top - bottom))
        return fig

    if part == "pulls":
        fig, (top, low) = plt.subplots(2, 1, figsize=size, sharex=True, height_ratios=(2.15, 1))
        line(top)
        top.errorbar(x, y, yerr=sig, **bar)
        top.set_ylabel(ylabel)
        axes_labels(top, bottom=False)
        if ylim:
            top.set_ylim(*ylim)
        low.axhspan(-1, 1, color=REF, alpha=0.22, lw=0)
        low.axhline(0, color=MODEL, lw=1.4, zorder=2)
        low.vlines(x, 0, z, color=MISS, lw=1.8, zorder=3)
        low.plot(x, z, "o", color=DATA, ms=6, zorder=5)
        k = int(np.argmax(np.abs(z))) if mark is None else mark
        last = x[k] == x.max()
        low.annotate(style.signed(z[k], 2), xy=(x[k], z[k]), xytext=(-7 if last else 7, 0),
                     textcoords="offset points", color=DATA, fontsize=11.5,
                     ha="right" if last else "left", va="center")
        low.text(hi - 0.08 * step, 1.0, "± 1 ", color=style.FG2, fontsize=11, ha="right",
                 va="bottom" if z[np.argmax(x)] < 0.6 else "top")
        low.set_ylabel(pull_label)
        reach = max(2.2, 1.25 * float(np.abs(z).max()))
        low.set_ylim(*(pull_ylim or (-reach, reach)))
        low.set_yticks([-2, -1, 0, 1, 2] if reach < 3.2 else [-4, -2, 0, 2, 4])
        axes_labels(low)
        fig.align_ylabels((top, low))
        return fig

    raise ValueError(f"miss_and_pull: unknown part {part!r}")


# ---- a surface over two parameters --------------------------------------------------

def surface_two_parameters(S, alim, blim, levels, *, xlabel, ylabel, start=None,
                           downhill=None, steps=None, lowest=None, fmt="{:g}",
                           label_levels=None, label_along=None, start_at=(-8, 7, "right", "bottom"),
                           lowest_at=(10, 8, "left", "bottom"), size=WIDE):
    """A quantity S over two parameters as a map: one contour for each value
    of `levels`, labelled with its value; each contour joins the pairs (a, b)
    that give the same S, and where contours lie close S changes fast.

    S: a function of two arrays (a, b). start = (a, b, text): the starting
    point. downhill = (da, db): an arrow from the start to (a + da, b + db),
    the way S falls fastest, minus the gradient scaled to the map. steps: a
    list of points (a, b) joined by arrows from the start, a descent path;
    with one point, the first step. lowest = (a, b, text): the lowest point,
    drawn as a cross. label_levels: the levels that carry their number
    (default: all), placed by Matplotlib. label_along (needs `lowest`), in
    its place: [((da, db), [levels]), ...], the numbers of these levels in a
    row along the ray from the lowest point in the direction (da, db), so
    they keep clear of the start and its arrow. start_at, lowest_at: where
    the two texts go, (dx, dy, ha, va) in points from their point.
    """
    fig, ax = plt.subplots(figsize=size)
    a = np.linspace(*alim, 301)
    b = np.linspace(*blim, 301)
    A, B = np.meshgrid(a, b)
    cs = ax.contour(A, B, S(A, B), levels=sorted(levels), colors=[style.FG2], linewidths=0.9)
    label = dict(fmt=lambda v: fmt.format(v), fontsize=10.5, inline=True, inline_spacing=4,
                 colors=[style.FG])
    if label_along:
        for (da, db), on_ray in label_along:
            # how far the ray runs inside the map, then the point of each level on it
            reach = min((lim[int(step > 0)] - at) / step
                        for lim, at, step in ((alim, lowest[0], da), (blim, lowest[1], db)) if step)
            spots = []
            for level in on_ray:
                lo_t, hi_t = 0.0, 0.98 * reach
                if float(S(lowest[0] + hi_t * da, lowest[1] + hi_t * db)) < level:
                    continue      # this level leaves the map before the ray meets it
                for _ in range(60):
                    mid = (lo_t + hi_t) / 2
                    if float(S(lowest[0] + mid * da, lowest[1] + mid * db)) < level:
                        lo_t = mid
                    else:
                        hi_t = mid
                spots.append((level, (lowest[0] + hi_t * da, lowest[1] + hi_t * db)))
            for level, spot in spots:
                ax.clabel(cs, levels=[level], manual=[spot], **label)
    else:
        shown = [lv for lv in cs.levels if label_levels is None or lv in label_levels]
        ax.clabel(cs, levels=shown, **label)
    head = dict(arrowstyle="-|>", color=MODEL, lw=2, shrinkA=0, shrinkB=0, mutation_scale=13)
    if start is not None and downhill is not None:
        ax.annotate("", xy=(start[0] + downhill[0], start[1] + downhill[1]),
                    xytext=start[:2], arrowprops=head, zorder=6)
    if start is not None and steps:
        path = [start[:2], *steps]
        for p, q in zip(path, path[1:]):
            ax.annotate("", xy=q, xytext=p, arrowprops=head, zorder=6)
        for q in steps:
            ax.plot(*q, "o", ms=5.5, mfc=style.BG, mec=MODEL, mew=1.5, zorder=7)
    if start is not None:
        ax.plot(*start[:2], "o", ms=7, color=DATA, zorder=8)
        if len(start) > 2 and start[2]:
            halo(ax.annotate(start[2], xy=start[:2], xytext=start_at[:2],
                             textcoords="offset points", color=DATA, fontsize=TEXT_PT,
                             ha=start_at[2], va=start_at[3], linespacing=1.3, zorder=9))
    if lowest is not None:
        ax.plot(*lowest[:2], "+", ms=12, mew=1.8, color=MODEL, zorder=8)
        if len(lowest) > 2 and lowest[2]:
            halo(ax.annotate(lowest[2], xy=lowest[:2], xytext=lowest_at[:2],
                             textcoords="offset points", color=MODEL, fontsize=TEXT_PT,
                             ha=lowest_at[2], va=lowest_at[3], linespacing=1.3, zorder=9))
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=alim, ylim=blim)
    return fig


# ---- stubs: the notions other weeks introduce ------------------------------------------

def bin_and_density(values, edges, *, xlabel, ylabel, unit="", highlight=None, density_label=None,
                    decimals=1, drop=None, size=SIDE):
    """A bin is an interval of values; a histogram's bar is as tall as the
    number of values in its bin.

    The bins of `edges` (equal widths) stand as columns on the value axis.
    With few values (drop, by default up to 12) each value is a point on a
    row above the columns, with its number, and an arrow drops it into its
    bin, where it adds one block to the bar; the bar carries its count.
    With many values they are strokes under the axis and the bars are plain.
    A value on an edge goes to the bin on its right. highlight: the index of
    the bin whose bar is drawn in the accent. density_label: with it, a
    second scale on the right, count ÷ bin width ("days per °C"), so the
    same bars read as a density whose area is the count; without it there is
    one scale, the count (a deck that has not yet named a density).

    (The stub drew the second scale always; P7 shows this drawing nine
    slides before it names a density, so the scale is asked for.)
    """
    v = np.asarray(values, float)
    edges = np.asarray(edges, float)
    width = float(edges[1] - edges[0])
    if not np.allclose(np.diff(edges), width):
        raise ValueError("bin_and_density: the bins must have one width")
    where = np.searchsorted(edges, v, side="right") - 1      # an edge value goes right
    if where.min() < 0 or where.max() >= len(edges) - 1:
        raise ValueError("bin_and_density: a value lies outside the bins")
    counts = np.bincount(where, minlength=len(edges) - 1)
    drop = len(v) <= 12 if drop is None else drop
    top = int(counts.max())
    fig, ax = plt.subplots(figsize=size)
    inset = 0.035 * width
    if drop:
        row = top + 1.15                     # the row of the values, above the tallest bar
        for e in edges:
            ax.plot([e, e], [0, row + 0.25], color=REF, lw=0.7, ls=(0, (2, 3)), zorder=1)
        level = np.zeros(len(counts), int)
        for x, k in zip(v, where):
            colour = MODEL if k == highlight else DATA
            ax.add_patch(plt.Rectangle((edges[k] + inset, level[k] + 0.03), width - 2 * inset, 0.94,
                                       fc=colour, ec="none", alpha=0.9 if k == highlight else 0.3,
                                       zorder=2))
            ax.add_patch(plt.Rectangle((edges[k] + inset, level[k] + 0.03), width - 2 * inset, 0.94,
                                       fc="none", ec=colour, lw=1.2, zorder=3))
            level[k] += 1
            ax.annotate("", xy=(x, level[k] + 0.06), xytext=(x, row - 0.1),
                        arrowprops=dict(arrowstyle="-|>", color=MISS, lw=1.3, shrinkA=0, shrinkB=0,
                                        mutation_scale=11), zorder=5)
            ax.plot(x, row, "o", ms=7, color=DATA, zorder=6)
            ax.text(x, row + 0.16, f"{style.thousands(x, decimals)} {unit}".rstrip(), color=DATA,
                    fontsize=TEXT_PT, ha="center", va="bottom")
        for k, c in enumerate(counts):
            if c:
                ax.text(edges[k] + width / 2, c / 2, str(c), fontsize=13, ha="center", va="center",
                        color=style.BG if k == highlight else DATA, zorder=4)
        ax.set_ylim(0, row + 0.75)
        ax.set_yticks(range(top + 1))
    else:
        base = [c for c in counts]
        ax.stairs(base, edges, fill=True, color=DATA, alpha=0.16, lw=0, zorder=2)
        ax.stairs(base, edges, color=DATA, lw=1.1, zorder=3)
        if highlight is not None:
            ax.stairs(counts[highlight:highlight + 1], edges[highlight:highlight + 2], fill=True,
                      color=MODEL, lw=0, zorder=4)
            ax.text(edges[highlight] + width / 2, counts[highlight], f" {counts[highlight]}",
                    color=MODEL, fontsize=TEXT_PT, ha="center", va="bottom")
        ax.vlines(v, -0.07 * top, -0.015 * top, color=DATA, lw=0.8)
        ax.axhline(0, color=DATA, lw=0.8)
        ax.set_ylim(-0.09 * top, 1.15 * top)
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=(edges[0], edges[-1]))
    if len(edges) <= 16:
        ax.set_xticks(edges, [f"{e:g}".replace("-", style.MINUS) for e in edges])
    ax.yaxis.set_minor_locator(plt.NullLocator())
    if density_label:
        ax.tick_params(axis="y", which="both", right=False)
        right = ax.secondary_yaxis("right", functions=(lambda c: c / width, lambda d: d * width))
        right.set_ylabel(density_label)
        right.minorticks_off()
    return fig


def log_axis(values, labels=None, *, label, lin_ticks=None, lin_tick_labels=None,
             lin_max=None, decades=None, names=None, step=None, size=SIDE):
    """A logarithmic axis: "each mark is ten times the one below".

    The same values on two upright rulers side by side, linear on the left
    and logarithmic on the right, each value joined to itself by a thin
    line. On the logarithmic ruler the major marks are the powers of ten,
    the minor marks 2 to 9 times each, and one tenfold step carries a
    bracket "× 10". The rulers stand upright because the course's sentence
    says "the one below", and so that a value keeps the height it has on the
    deck's linear plot of the same numbers.

    values: positive numbers. labels: {index: text}, the values that are read
    out, drawn in the accent with their text beside the logarithmic ruler
    ("2300", "208 billion"). label: the quantity, written up the left side.
    lin_ticks, lin_tick_labels: the marks of the linear ruler (the deck's
    linear plot gives them; default: five steps to lin_max); lin_max: its
    top (default: the largest value). decades = (lo, hi): the powers of ten
    at the ends of the logarithmic ruler (default: those that hold the
    values). names: {power: word} written after a power ("million" at 6).
    step: the power p whose step from 10^p to 10^(p+1) carries the bracket
    (default: the middle one that no read-out value lies in).

    (The stub had xlabel, unit and size=WIDE for two level axes one above
    the other; the upright rulers take `label`, and the unit goes into the
    tick labels the deck passes.)
    """
    v = np.asarray(values, float)
    if not np.all(v > 0):
        raise ValueError("log_axis: every value must be positive (zero is not on the axis)")
    labels = dict(labels or {})
    lin_max = float(lin_max or v.max())
    lo, hi = decades or (math.floor(math.log10(v.min())), math.ceil(math.log10(v.max())))
    if lin_ticks is None:
        lin_ticks = [lin_max * k / 5 for k in range(6)]
    if lin_tick_labels is None:
        lin_tick_labels = [style.thousands(t) for t in lin_ticks]
    if step is None:
        taken = {math.floor(math.log10(v[k])) for k in labels}
        free = [p for p in range(lo, hi) if p not in taken]
        step = min(free or range(lo, hi), key=lambda p: abs(p + 0.5 - (lo + hi) / 2))

    fig, ax = plt.subplots(figsize=size)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    y0, y1, xl, xr = 0.045, 0.875, 0.30, 0.60
    major, minor = 0.016, 0.008

    def y_lin(t):
        return y0 + (y1 - y0) * np.asarray(t, float) / lin_max

    def y_log(t):
        return y0 + (y1 - y0) * (np.log10(np.asarray(t, float)) - lo) / (hi - lo)

    for x in (xl, xr):
        ax.plot([x, x], [y0, y1], color=DATA, lw=1.0, solid_capstyle="butt")
    ax.text(xl, 0.965, "linear", color=DATA, fontsize=12.5, ha="center", va="center")
    ax.text(xr, 0.965, "logarithmic", color=DATA, fontsize=12.5, ha="center", va="center")
    ax.text(0.012, (y0 + y1) / 2, label, color=DATA, fontsize=12.5, rotation=90,
            ha="center", va="center")
    # the linear ruler: its marks on the left
    for t, text in zip(lin_ticks, lin_tick_labels):
        ax.plot([xl - major, xl], [y_lin(t)] * 2, color=DATA, lw=0.8)
        ax.text(xl - major - 0.012, y_lin(t), text, color=DATA, fontsize=style.TICK_PT,
                ha="right", va="center")
    # the logarithmic ruler: powers of ten, and 2 ... 9 times each between them
    for p in range(lo, hi + 1):
        ax.plot([xr, xr + major], [y_log(10.0 ** p)] * 2, color=DATA, lw=0.8)
        ax.text(xr + major + 0.012, y_log(10.0 ** p), f"$10^{{{p}}}$", color=DATA,
                fontsize=style.TICK_PT, ha="left", va="center")
        if names and p in names:
            ax.text(xr + major + 0.235, y_log(10.0 ** p), names[p], color=style.FG2,
                    fontsize=style.TICK_PT, ha="left", va="center")
        if p < hi:
            for m in range(2, 10):
                ax.plot([xr, xr + minor], [y_log(m * 10.0 ** p)] * 2, color=DATA, lw=0.6)
    # the read-outs and the bracket stand right of the marks' numbers, the words beyond
    col = xr + major + 0.09
    # each value joined to itself
    for k, t in enumerate(v):
        on = k in labels
        ax.plot([xl, xr], [y_lin(t), y_log(t)], color=MODEL if on else REF,
                lw=1.2 if on else 0.8, zorder=2 if on else 1)
        for x, y in ((xl, y_lin(t)), (xr, y_log(t))):
            ax.plot(x, y, "o", ms=6, color=MODEL if on else DATA, zorder=4, clip_on=False)
        if on:
            ax.text(col, y_log(t), labels[k], color=MODEL, fontsize=TEXT_PT,
                    ha="left", va="center")
    # one tenfold step
    xb = col + 0.012
    a, b = y_log(10.0 ** step), y_log(10.0 ** (step + 1))
    ax.plot([xb - 0.012, xb, xb, xb - 0.012], [a, a, b, b], color=MISS, lw=1.3,
            solid_joinstyle="miter")
    ax.text(xb + 0.015, (a + b) / 2, "× 10", color=MISS, fontsize=TEXT_PT, ha="left", va="center")
    return fig


def sigma_sum(terms, *, symbol=r"x_i", total_label=None, unit="", size=WIDE):
    """STUB (P8 "Describing Data and Probability"; recalled in P9, P10): the
    sign Σ adds the terms.

    To draw: the terms as bars laid end to end on one axis, each with its
    index i and its number, the whole length bracketed and labelled with
    Σ symbol = total; negative terms step back."""
    raise NotImplementedError("explainers.sigma_sum: built with P8")


def box_numbers(values, counts=None, whisker=1.5):
    """The numbers of a box plot by the course's one percentile rule (P6):
    share x N places along the sorted values; a whole number of places is
    halfway between that value and the next, otherwise the next value up.
    values with counts: each distinct value and how often it occurs.
    Exact (fractions of the decimal text of each value), returned as floats:
    q1, median, q3, length, limits (q1 - whisker x length, q3 + whisker x
    length), whiskers (the last values inside the limits), beyond (the
    values outside, each once per occurrence, nearest the box first)."""
    from fractions import Fraction
    counts = [1] * len(values) if counts is None else list(counts)
    pairs = sorted((Fraction(str(v)), int(c)) for v, c in zip(values, counts) if c)
    n = sum(c for _, c in pairs)

    def at(place):                      # the value at a place, counted from 1
        seen = 0
        for v, c in pairs:
            seen += c
            if place <= seen:
                return v
        raise IndexError(place)

    def percentile(share):
        pos = Fraction(share) * n
        if pos.denominator == 1:
            return (at(int(pos)) + at(int(pos) + 1)) / 2
        return at(math.ceil(pos))

    q1, med, q3 = (percentile(Fraction(k, 4)) for k in (1, 2, 3))
    length = q3 - q1
    lo, hi = q1 - Fraction(str(whisker)) * length, q3 + Fraction(str(whisker)) * length
    inside = [v for v, _ in pairs if lo <= v <= hi]
    below = [float(v) for v, c in reversed(pairs) if v < lo for _ in range(c)]
    above = [float(v) for v, c in pairs if v > hi for _ in range(c)]
    return dict(n=n, q1=float(q1), median=float(med), q3=float(q3), length=float(length),
                limits=(float(lo), float(hi)), whiskers=(float(inside[0]), float(inside[-1])),
                beyond=below + above)


def box_whiskers(values, *, xlabel, unit="", whisker=1.5, size=WIDE, counts=None,
                 strip_every=None, strip=True, names=True, decimals=1, lim=None, zoom=None,
                 upright=False, ax=None):
    """What the parts of a box plot are (P7; recalled in P8).

    The values as a strip of points and, under it, their box: the median as
    a line, the quartiles as the ends of the box (it holds the middle half),
    the whiskers to the last value within `whisker` box lengths of the box,
    the values beyond drawn singly. With `names` each part is named once
    with its number. The numbers are those of box_numbers (the course's
    percentile rule); the figure keeps them as fig._course_box.

    counts: how often each of `values` occurs (a long record is passed as its
    distinct values). strip_every=k: the strip shows every k-th of the sorted
    values (a record too long to draw point by point) and says so; the
    values beyond the whiskers are always all drawn. strip=False: the box
    alone. zoom=(lo, hi): the lower end of the box plot between lo and hi
    drawn again, enlarged, under the lower whisker: the whisker's last
    value, the limit and the values beyond it, each with its number (for a
    record whose values beyond lie too close to the whisker to tell apart).
    upright=True: the value axis runs upwards (the box beside other upright
    drawings; no names); ax: draw into this Axes instead of a new figure.
    lim: the ends of the value axis.
    """
    b = box_numbers(values, counts, whisker)
    counts = [1] * len(values) if counts is None else list(counts)
    if ax is None:
        fig, ax = plt.subplots(figsize=size)
    else:
        fig = ax.figure
    fig._course_box = b
    u = f" {unit}" if unit else ""

    def num(v, d=decimals):
        return style.thousands(v, d)

    def put(v, c):                      # (value, across) -> the plot's (x, y)
        return (c, v) if upright else (v, c)

    def line(a, v0, c0, v1, c1, **kw):
        (xa, ya), (xb, yb) = put(v0, c0), put(v1, c1)
        a.plot([xa, xb], [ya, yb], **kw)

    c_box, half = (0.555, 0.10) if strip else (0.5, 0.2)
    c_strip, spread = 0.905, 0.05
    q1, med, q3 = b["q1"], b["median"], b["q3"]
    w0, w1 = b["whiskers"]
    # the box, its median, the whiskers with their caps
    ax.add_patch(plt.Rectangle(put(q1, c_box - half), *(put(q3 - q1, 2 * half)),
                               fc=style._tint(MODEL, 0.16), ec=MODEL, lw=1.5, zorder=3))
    line(ax, med, c_box - half, med, c_box + half, color=MODEL, lw=2.4, zorder=4)
    for a, e in ((q1, w0), (q3, w1)):
        line(ax, a, c_box, e, c_box, color=MODEL, lw=1.5, zorder=3)
        line(ax, e, c_box - half * 0.5, e, c_box + half * 0.5, color=MODEL, lw=1.5, zorder=3)
    for v in b["beyond"]:
        ax.plot(*put(v, c_box), "o", ms=5, mfc="none", mec=MODEL, mew=1.2, zorder=4)
    # the strip: each value a point, spread across by a fixed pattern
    if strip:
        allv = np.repeat(np.asarray(values, float), counts)
        allv.sort()
        shown = allv[::strip_every] if strip_every else allv
        across = c_strip + spread * (2 * np.random.default_rng(1).random(len(shown)) - 1)
        xs, ys = put(shown, across)
        ax.plot(xs, ys, "o", ms=1.9, color=DATA, alpha=0.6, mew=0, zorder=2)
        for v in b["beyond"]:
            ax.plot(*put(v, c_strip), "o", ms=1.9, color=DATA, mew=0, zorder=2)
    if names and not upright:
        below, above = c_box - half - 0.03, c_box + half + 0.025
        ax.text(med, below, f"median {num(med)}{u}", color=MODEL, fontsize=TEXT_PT,
                ha="center", va="top")
        ax.text(q1, above, f"quartile {num(q1)}{u} ", color=DATA, fontsize=TEXT_PT,
                ha="right", va="bottom")
        ax.text(q3, above, f" quartile {num(q3)}{u}", color=DATA, fontsize=TEXT_PT,
                ha="left", va="bottom")
        ax.text((q1 + q3) / 2, above, f"the middle half,\n{num(q3 - q1)}{u} long", color=DATA,
                fontsize=TEXT_PT, ha="center", va="bottom", linespacing=1.1)
        ax.text(w1, below, f"whisker to {num(w1)}{u}", color=DATA, fontsize=TEXT_PT,
                ha="right", va="top")
        ax.text(w0, above if zoom else below, f"whisker to {num(w0)}{u}", color=DATA,
                fontsize=TEXT_PT, ha="left", va="bottom" if zoom else "top")
        if strip:
            what = (f"every {strip_every}th of the {style.thousands(b['n'])} sorted values"
                    if strip_every else f"the {style.thousands(b['n'])} values")
            ax.text(w1, c_strip + spread + 0.02, what, color=REF, fontsize=style.TICK_PT,
                    ha="right", va="bottom")
    lo, hi = lim or (min(values) - 0.04 * (max(values) - min(values)),
                     max(values) + 0.04 * (max(values) - min(values)))
    if upright:
        ax.set(ylim=(lo, hi), xlim=(0, 1), ylabel=xlabel)
        ax.set_xticks([])
    else:
        ax.set(xlim=(lo, hi), ylim=(0, 1), xlabel=xlabel)
        ax.set_yticks([])
        for side in ("left", "right", "top"):
            ax.spines[side].set_visible(False)
    if zoom and not upright:
        z0, z1 = zoom
        ins = ax.inset_axes([0.025, 0.115, 0.36, 0.25])
        ins.set(xlim=(z0, z1), ylim=(0, 1))
        ins.set_yticks([])
        ins.tick_params(labelsize=style.TICK_MIN_PT, top=False, which="both")
        for side in ("left", "right", "top"):
            ins.spines[side].set_visible(False)
        y = 0.30
        ins.plot([w0, z1], [y, y], color=MODEL, lw=1.5)
        ins.plot([w0, w0], [y - 0.16, y + 0.16], color=MODEL, lw=1.5)
        limit = b["limits"][0]
        ins.plot([limit, limit], [0.02, 0.98], color=REF, lw=1.0, ls=(0, (4, 3)))
        ins.text(limit, 1.0, f"{whisker:g} box lengths below the box: {num(limit, decimals + 1)}{u} ",
                 color=REF, fontsize=style.TICK_MIN_PT + 0.5, ha="right", va="top")
        out = sorted(v for v in b["beyond"] if v < limit)
        for v in out:
            ins.plot(v, y, "o", ms=5, mfc="none", mec=MODEL, mew=1.2)
        # values closer than a label's width share one label
        groups = [[out[0]]] if out else []
        for v in out[1:]:
            (groups[-1].append(v) if v - groups[-1][-1] < 0.16 * (z1 - z0) else groups.append([v]))
        for g in groups:
            ins.text(g[-1] + 0.01 * (z1 - z0) if len(g) > 1 else g[0], y + 0.2,
                     ", ".join(num(v) for v in g), color=DATA, fontsize=style.TICK_PT,
                     ha="right" if len(g) > 1 else "center", va="bottom")
        ins.text(w0 + 0.012 * (z1 - z0), y + 0.2, num(w0), color=MODEL, fontsize=style.TICK_PT,
                 ha="left", va="bottom")
        # where the enlarged part lies on the box plot
        ax.add_patch(plt.Rectangle((z0, c_box - half * 0.8), z1 - z0, half * 1.6, fc="none", ec=REF,
                                   lw=0.8, zorder=1))
        for xz, xa in ((z0, 0.0), (z1, 1.0)):
            ax.add_artist(mpatches.ConnectionPatch(xyA=(xz, c_box - half * 0.8), coordsA=ax.transData,
                                                   xyB=(xa, 1.0), coordsB=ins.transAxes, color=REF,
                                                   lw=0.8))
        fig._course_box_inset = ins
    return fig


# ---- a fit with its components, its pulls, and a tail area -----------------------------

SIGNAL = style.C1       # the peak: the part of a model that is the signal
BACKGROUND = style.C2   # what is under the peak, and a count of background alone
SUM = style.C4          # the model: background + signal
MARKED = style.C3       # the one bin, miss or pull a slide reads out


def count_points(ax, x, n, *, colour=DATA, ms=3.6, label=None, zorder=6):
    """Counts as a paper draws them: a point per bin with its bar of ± √n.
    A bin with no count gets no point."""
    x, n = np.asarray(x, float), np.asarray(n, float)
    on = n > 0
    return ax.errorbar(x[on], n[on], yerr=np.sqrt(n[on]), fmt="o", color=colour, ms=ms,
                       elinewidth=1.1, capsize=0, zorder=zorder, label=label)


def pull_panel(ax, x, z=None, *, mark=None, label="pull", reach=3.6, mark_side="right"):
    """The panel under a fit: the pull of every bin, (count − model) ÷ √count,
    as a stick with a dot, over the band of ± 1 and dashed lines at ± 2.
    z=None draws the empty panel (a state of a slide before the fit is
    shown). mark: the index of the bin whose pull is drawn in the marked
    colour and written out."""
    ax.axhspan(-1, 1, color=REF, alpha=0.22, lw=0)
    for v in (-2, 2):
        ax.axhline(v, color=REF, lw=0.8, ls=(0, (4, 3)))
    ax.axhline(0, color=DATA, lw=0.8, zorder=2)
    if z is not None:
        x, z = np.asarray(x, float), np.asarray(z, float)
        ax.vlines(x, 0, z, color=DATA, lw=1.2, zorder=3)
        ax.plot(x, z, "o", color=DATA, ms=3.0, zorder=4)
        if mark is not None:
            ax.vlines(x[mark], 0, z[mark], color=MARKED, lw=2.0, zorder=5)
            ax.plot(x[mark], z[mark], "o", color=MARKED, ms=4.5, zorder=6)
            right = mark_side == "right"
            ax.annotate(style.signed(z[mark], 2), xy=(x[mark], z[mark]),
                        xytext=(6 if right else -6, -1), textcoords="offset points",
                        color=MARKED, fontsize=11.5, ha="left" if right else "right", va="center")
    ax.set_ylim(-reach, reach)
    ax.set_yticks([-2, 0, 2])
    ax.yaxis.set_minor_locator(plt.MultipleLocator(1))
    ax.set_ylabel(label)


def tail_area(mu, sigma, observed, *, xlabel, ylabel, zlabel="$z$", area_label="tail area $p$",
              observed_label=None, centre_label=None, reach=4.2, inset=None, ax=None, size=WIDE):
    """The tail area beyond an observed value: the Gaussian of centre mu and
    width sigma (what the quantity does when nothing is there), the area
    from `observed` upward filled and named, and a second scale on the upper
    side of the frame, z = (value − mu) ÷ sigma. observed_label: the text at
    the observed value; centre_label: the text at the centre. inset =
    [left, bottom, width, height] (axes fractions): the tail drawn again,
    enlarged, with the area named there (a tail beyond two widths is a
    sliver at the scale of the whole curve)."""
    if ax is None:
        fig, ax = plt.subplots(figsize=size)
    else:
        fig = ax.figure
    lo, hi = mu - reach * sigma, mu + reach * sigma
    t = np.linspace(lo, hi, 600)
    pdf = np.exp(-(t - mu) ** 2 / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi))
    top = pdf.max()
    ax.fill_between(t, pdf, color=BACKGROUND, alpha=0.12, lw=0)
    beyond = t >= observed
    ax.fill_between(t[beyond], pdf[beyond], color=BACKGROUND, alpha=0.85, lw=0, zorder=3)
    ax.plot(t, pdf, color=BACKGROUND, lw=2, zorder=4)
    at = float(np.exp(-(observed - mu) ** 2 / (2 * sigma ** 2)) / (sigma * math.sqrt(2 * math.pi)))
    ax.plot([observed, observed], [0, 0.30 * top], color=DATA, lw=1.2, zorder=5)
    if observed_label:
        ax.text(observed + 0.14 * sigma, 0.30 * top, observed_label, color=DATA,
                fontsize=TEXT_PT, ha="left", va="top", linespacing=1.3)
    if inset is None:
        ax.annotate(area_label, xy=(observed + 0.28 * sigma, 0.45 * at),
                    xytext=(observed + 0.75 * sigma, 0.24 * top), color=BACKGROUND,
                    fontsize=TEXT_PT, ha="left", va="bottom",
                    arrowprops=dict(arrowstyle="-", color=BACKGROUND, lw=1.0, shrinkA=2,
                                    shrinkB=1))
    else:
        x0, x1, y1 = observed - 0.35 * sigma, hi, 1.45 * at
        ins = ax.inset_axes(inset)
        ins.set(xlim=(x0, x1), ylim=(0, y1))
        near = t >= x0
        ins.fill_between(t[near], pdf[near], color=BACKGROUND, alpha=0.12, lw=0)
        ins.fill_between(t[beyond], pdf[beyond], color=BACKGROUND, alpha=0.85, lw=0, zorder=3)
        ins.plot(t[near], pdf[near], color=BACKGROUND, lw=2, zorder=4)
        ins.plot([observed, observed], [0, y1], color=DATA, lw=1.2, zorder=5)
        ins.text(observed + 0.42 * (x1 - observed), 0.62 * y1, area_label, color=BACKGROUND,
                 fontsize=TEXT_PT + 1, ha="center", va="center")
        ins.set_xticks([])
        ins.set_yticks([])
        ax.add_patch(plt.Rectangle((x0, 0), x1 - x0, y1, fc="none", ec=REF, lw=0.8, zorder=6,
                                   clip_on=False))
        for corner_in, corner_out in (((0, 0), (x0, y1)), ((1, 0), (x1, y1))):
            ax.add_artist(mpatches.ConnectionPatch(xyA=corner_out, coordsA=ax.transData,
                                                   xyB=corner_in, coordsB=ins.transAxes,
                                                   color=REF, lw=0.8, zorder=1))
    ax.plot([mu, mu], [0, top], color=REF, lw=1.0, ls="--", zorder=1)
    if centre_label:
        ax.text(mu, 1.03 * top, centre_label, color=style.FG2, fontsize=11.5, ha="center",
                va="bottom")
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=(lo, hi), ylim=(0, 1.18 * top))
    ax.tick_params(axis="x", which="both", top=False)
    upper = ax.secondary_xaxis("top", functions=(lambda v: (v - mu) / sigma,
                                                 lambda z: mu + z * sigma))
    upper.set_xticks(range(-int(reach), int(reach) + 1),
                     [style.thousands(k) for k in range(-int(reach), int(reach) + 1)])
    upper.minorticks_off()
    upper.set_xlabel(zlabel)
    return fig


def fit_components_and_tail(edges, counts, components=None, *, xlabel, ylabel, layers=2,
                            pulls=True, show_pulls=True, mark=None, tail=None, xlim=None,
                            ylim=None, pull_reach=3.6, data_label=r"data, ± $\sqrt{n}$",
                            sum_label="background + peak", legend="upper left", ms=3.6,
                            axes=None, size=WIDE):
    """A fit drawn with its components (P11 "A Signal on a Background"), and
    a tail area.

    The counts in the bins of `edges` as points with their bars of ± √n.
    components: [(name, function of x, role), ...], role "background" or
    "signal"; the model is their sum, evaluated at the bin centres as the
    fit does. The background is a dashed line, the signal the filled area
    that stands on it, the sum a line through the points. `layers` builds
    the drawing up on one canvas: 0 the counts alone, 1 with the background,
    2 with the signal and the sum; limits, labels and frame are the same in
    every state, so nothing moves between them.

    pulls: the panel of pulls under the fit (pull_panel); show_pulls=False
    keeps the panel empty (a state before the fit is shown). mark =
    dict(bin=k, zoom=(x0, x1, y0, y1), inset=[left, bottom, width, height]):
    bin k is read out: at the bin the background's and the signal's share
    as two thick strokes, in an inset the counts of zoom enlarged with the
    model and the miss of bin k written, and its pull written in the panel.
    tail = dict(mu=, sigma=, observed=, xlabel=, ylabel=, ...): a second
    axes on the right with tail_area(**tail). axes = (top, low): draw into
    these axes (two fits side by side). The figure keeps what it drew as
    fig._course_fit = dict(top, low, model, pulls).

    (The stub had components as {name: function} and `unit`; the role of a
    component decides how it is drawn, and the unit is in the axis labels
    the deck passes.)
    """
    edges, n = np.asarray(edges, float), np.asarray(counts, float)
    x = 0.5 * (edges[:-1] + edges[1:])
    low = right = None
    if axes is not None:
        top, low = axes
        fig = top.figure
    else:
        fig = plt.figure(figsize=size)
        outer = fig.add_gridspec(1, 2, width_ratios=(1.7, 1)) if tail else fig.add_gridspec(1, 1)
        if pulls:
            inner = outer[0].subgridspec(2, 1, height_ratios=(3.0, 1), hspace=0.06)
            top = fig.add_subplot(inner[0])
            low = fig.add_subplot(inner[1], sharex=top)
        else:
            top = fig.add_subplot(outer[0])
        if tail:
            right = fig.add_subplot(outer[1])
    lo, hi = xlim or (edges[0], edges[-1])
    count_points(top, x, n, label=data_label, ms=ms)
    model = z = None
    handles = {}
    if components:
        xs = np.linspace(lo, hi, 500)

        def total(role, v):
            parts = [np.asarray(f(v), float) * np.ones_like(v) for _, f, r in components if r == role]
            return sum(parts) if parts else np.zeros_like(v)

        model = total("background", x) + total("signal", x)
        z = (n - model) / np.sqrt(np.maximum(n, 1))
        names = {r: nm for nm, _, r in components}
        if layers >= 1:
            b = total("background", xs)
            top.fill_between(xs, b, color=BACKGROUND, alpha=0.10, lw=0, zorder=1)
            handles["background"], = top.plot(xs, b, color=BACKGROUND, lw=1.8, ls=(0, (5, 2.5)),
                                              zorder=5, label=names["background"])
        if layers >= 2:
            b, s = total("background", xs), total("signal", xs)
            handles["signal"] = top.fill_between(xs, b, b + s, color=SIGNAL, alpha=0.32, lw=0,
                                                 zorder=2, label=names["signal"])
            handles["sum"], = top.plot(xs, b + s, color=SUM, lw=2.0, zorder=4, label=sum_label)
    if mark is not None and model is not None:
        k = mark["bin"]
        bk = float(total("background", x[k:k + 1])[0])
        top.plot([x[k], x[k]], [0, bk], color=BACKGROUND, lw=3.2, zorder=5, solid_capstyle="butt")
        top.plot([x[k], x[k]], [bk, model[k]], color=SIGNAL, lw=3.2, zorder=5,
                 solid_capstyle="butt")
        x0, x1, y0, y1 = mark["zoom"]
        ins = top.inset_axes(mark["inset"])
        ins.set(xlim=(x0, x1), ylim=(y0, y1))
        inside = (x > x0) & (x < x1)
        xi = np.linspace(x0, x1, 100)
        ins.plot(xi, total("background", xi) + total("signal", xi), color=SUM, lw=2.0, zorder=3)
        count_points(ins, x[inside], n[inside], ms=4.5)
        ins.plot([x[k], x[k]], [model[k], n[k]], color=MARKED, lw=2.6, zorder=5,
                 solid_capstyle="butt")
        ins.plot(x[k], model[k], "o", ms=5.5, mfc=style.BG, mec=SUM, mew=1.6, zorder=7)
        dec = mark.get("decimals", 1)
        step = edges[1] - edges[0]
        ins.text(x[k] + 0.13 * step, n[k], style.thousands(n[k]), color=DATA, fontsize=11,
                 ha="left", va="center")
        ins.text(x[k] - 0.1 * step, model[k] - 0.05 * (y1 - y0),
                 f"{sum_label} {style.thousands(model[k], dec)}", color=SUM, fontsize=11,
                 ha="left", va="top")
        ins.text(x[k] - 0.13 * step, (model[k] + n[k]) / 2,
                 "miss\n" + style.signed(n[k] - model[k], dec), color=MARKED, fontsize=11,
                 ha="right", va="center", linespacing=1.2)
        ins.tick_params(labelsize=style.TICK_PT, which="both", top=False, right=False)
        ins.set_xticks([edges[k], edges[k + 1]])
        ins.xaxis.set_minor_locator(plt.NullLocator())
        ins.yaxis.set_major_locator(plt.MaxNLocator(3))
        ins.yaxis.set_major_formatter(style.ThousandsFormatter())
        top.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fc="none", ec=REF, lw=0.8,
                                    zorder=7))
        for corner_in, corner_out in (((0, 0), (x1, y0)), ((0, 1), (x1, y1))):
            top.add_artist(mpatches.ConnectionPatch(xyA=corner_out, coordsA=top.transData,
                                                    xyB=corner_in, coordsB=ins.transAxes,
                                                    color=REF, lw=0.8, zorder=1))
        fig._course_inset = ins
    top.set_xlim(lo, hi)
    top.set_ylabel(ylabel)
    if ylim:
        top.set_ylim(*ylim)
    top.yaxis.set_major_formatter(style.ThousandsFormatter())
    if legend:
        # in the order the layers come, so an entry keeps its place from state to state
        order = [h for h in (handles.get("background"), handles.get("signal"),
                             handles.get("sum")) if h is not None]
        data_handle = top.get_legend_handles_labels()[0][-1]
        hs = [data_handle, *order]
        top.legend(hs, [h.get_label() for h in hs], loc=legend, fontsize=11,
                   handlelength=1.7, labelspacing=0.35)
    if low is not None:
        top.tick_params(axis="x", labelbottom=False)
        pull_panel(low, x, z if (show_pulls and layers >= 2) else None,
                   mark=None if mark is None else mark["bin"], reach=pull_reach)
        low.set_xlabel(xlabel)
        fig.align_ylabels((top, low))
    else:
        top.set_xlabel(xlabel)
    if right is not None:
        tail_area(ax=right, **tail)
    fig._course_fit = dict(top=top, low=low, model=model, pulls=z)
    return fig


def two_by_two(counts, *, rows, columns, highlight=None, size=SIDE):
    """STUB (P8; recalled in P11, P14): the 2 × 2 table of two yes-or-no
    questions (ill or not, test positive or not).

    To draw: counts = [[a, b], [c, d]] as four rectangles whose areas are
    the counts, rows and columns named, the margins summed; `highlight`
    names the cells of one conditional share (a row or a column), drawn in
    the accent with the fraction written out."""
    raise NotImplementedError("explainers.two_by_two: built with P8")
