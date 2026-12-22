"""Static figures of P14, "Machine Learning" (course 2027).

Family p14: public/figures/viz_p14_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p14

Every number comes from lectures/content/data2027/: the brief's numbers as
the week's data script wrote them (p14.json), the 2000 training rows of the
scatter (p14_points.csv, in MeV) and the attention example
(p14_attention.json). What a figure can recompute (a share from its counts,
a sigmoid, a loss, a sum of products) is recomputed here and compared with
p14.json; a difference stops the build (_same).

The slide of each figure (deck 14_Machine_Learning.md): opening 4,
collision 6, cut 8, points 13, share 16, exp 17, sigmoid 18, ln 20, loss 21,
step_loss 23, training 26, calibration 27, products 28, weight 30,
two_contexts 39, three_rows 44, pair_score 45, chat_line 51, answer 56; For
the Curious: window 62, bend 69.
One row is followed from the score to the loss, row 100000 at the weights of
the cut (w1 = -0.03, w2 = 0, b = 0.9): ringed in points, its u = -0.650 in exp
and sigmoid, its loss in loss.

Colours, the same in every figure of the week (as in P11): signal C1,
background C2; the neuron's function (e to a power, the sigmoid, the loss,
a trained curve) C4; a value read out (the arrows of ln, one bin, one
row) C3; rules compared as bars in the text colour, the baseline in the dim
grey, a rule that uses `Weight` in --warn (it leaks the label);
references and bands in the dim grey.
"""
import csv
import json
import math

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p14.json").read_text())
ATT = json.loads((DATA / "p14_attention.json").read_text())

SIG, BKG = style.C1, style.C2      # the two labels
FUNC = style.C4                    # the neuron's function, a trained curve
READ = style.C3                    # a value read out
TXT = ex.TEXT_PT

SIDE = ex.SIDE                     # grid-side, nothing under the grid
SIDE_CAP = (6.2, 3.8)              # grid-side with a caption line under the grid
X1 = "transverse mass x₁ (GeV)"
X2 = "tau momentum x₂ (GeV)"

# The file's 35 columns, in order (its header line); atlas_first_row is read with it.
HEADER = ("EventId,DER_mass_MMC,DER_mass_transverse_met_lep,DER_mass_vis,DER_pt_h,"
          "DER_deltaeta_jet_jet,DER_mass_jet_jet,DER_prodeta_jet_jet,DER_deltar_tau_lep,"
          "DER_pt_tot,DER_sum_pt,DER_pt_ratio_lep_tau,DER_met_phi_centrality,"
          "DER_lep_eta_centrality,PRI_tau_pt,PRI_tau_eta,PRI_tau_phi,PRI_lep_pt,PRI_lep_eta,"
          "PRI_lep_phi,PRI_met,PRI_met_phi,PRI_met_sumet,PRI_jet_num,PRI_jet_leading_pt,"
          "PRI_jet_leading_eta,PRI_jet_leading_phi,PRI_jet_subleading_pt,"
          "PRI_jet_subleading_eta,PRI_jet_subleading_phi,PRI_jet_all_pt,Weight,Label,"
          "KaggleSet,KaggleWeight").split(",")


def num(key):
    return NUM[key]["value"]


def _same(computed, key, tol=None, pick=None):
    """Stop if a number drawn here is not the number of p14.json."""
    stored = num(key) if pick is None else pick(num(key))
    c, s = np.asarray(computed, float), np.asarray(stored, float)
    if tol is None:      # p14.json keeps eight significant digits
        tol = 6e-8 * np.abs(s) + 1e-12
    if c.shape != s.shape or not np.all(np.abs(c - s) <= tol):
        raise AssertionError(f"p14_figures: {key} is {stored} in p14.json, computed {computed}")
    return computed


def sigmoid(u):
    return 1.0 / (1.0 + np.exp(-np.asarray(u, float)))


def pct(right, rows=100_000, decimals=1):
    return f"{100 * right / rows:.{decimals}f}%"


def _rows_bars(ax, labels, values, colours, *, rows, xlabel, value_fmt, baseline=None,
               height=0.62, label_pt=12):
    """Horizontal bars, the first on top: the share of `rows` each rule gets
    right, in %, from 0 to 100; each bar's number at its end."""
    y = np.arange(len(values))[::-1]
    share = 100 * np.asarray(values, float) / rows
    ax.barh(y, share, height=height, color=colours, lw=0, zorder=2)
    for yi, s, v in zip(y, share, values):
        ax.text(s + 1.2, yi, value_fmt(v), color=style.FG, fontsize=TXT, ha="left",
                va="center", zorder=4)
    if baseline is not None:
        b = 100 * baseline / rows
        ax.plot([b, b], [y[-1] - 0.6, y[0] + 0.6], color=style.DIM, lw=1.0, ls="--", zorder=3)
    ax.set_yticks(y, labels, fontsize=label_pt)
    ax.tick_params(axis="y", which="both", left=False, right=False)
    ax.set(xlim=(0, 128), ylim=(y[-1] - 0.6, y[0] + 0.6), xlabel=xlabel)
    ax.set_xticks([0, 20, 40, 60, 80, 100])


# ---- slide 4 -------------------------------------------------------------------------

def _opening():
    """Two bars on the 100 000 test rows: "always background" (65 975) and
    the best single cut over the 31 columns, found on the training rows
    (100 000). What the second rule cut on is the deck's last answer."""
    rows = num("test_rows")
    base = _same(num("atlas_kaggleset_table")["b"]["background"], "test_baseline_background_right")
    best = num("best_single_cut_31_test_right")
    assert best == rows == 100_000 and base == 65975
    fig, ax = plt.subplots(figsize=ex.WIDE)
    _rows_bars(ax, ["always background", "the best single cut,\nfound on the training rows"],
               [base, best], [style.DIM, style.FG], rows=rows,
               xlabel="test rows labelled right (%)",
               value_fmt=lambda v: f"{style.thousands(v)} of {style.thousands(rows)}:  {pct(v, rows)}",
               height=0.5, label_pt=12.5)
    ax.set_xlim(0, 140)
    style.save(fig, "viz_p14_opening")


# ---- slide 6: a diagram ------------------------------------------------------------------

def first_row():
    values = num("atlas_first_row").split(",")
    assert len(HEADER) == len(values) == num("atlas_columns")
    assert {h for h in HEADER if h.startswith(("DER_", "PRI_"))} == set(num("n30_weights"))
    return dict(zip(HEADER, values))


def _collision():
    """Row 100000 seen along the beams: the lepton, the tau that decayed to
    hadrons and the missing momentum as arrows at their angles, each as long
    as its momentum across the beam. x1 is computed from the lepton and the
    missing momentum and must give the file's 51.655 GeV."""
    r = first_row()
    lep, tau, met = (float(r[k]) for k in ("PRI_lep_pt", "PRI_tau_pt", "PRI_met"))
    phi = {k: float(r[f"PRI_{k}_phi"]) for k in ("lep", "tau", "met")}
    x1, x2 = float(r["DER_mass_transverse_met_lep"]), float(r["PRI_tau_pt"])
    _same(x1, "cut_three_rows", pick=lambda v: v["rows"]["100000"]["x1"])
    _same(x2, "cut_three_rows", pick=lambda v: v["rows"]["100000"]["x2"])
    mt = math.sqrt(2 * lep * met * (1 - math.cos(phi["lep"] - phi["met"])))
    assert abs(mt - x1) < 0.05, f"transverse mass {mt} against {x1}"
    assert r["Label"] == "s" and r["EventId"] == "100000"

    fig, ax = style.diagram(554, 383)
    cx, cy, R, k = 166, 206, 156, 2.65          # k: slide pixels per GeV
    ax.add_patch(mpatches.Circle((cx, cy), R, fc="none", ec=style.HAIR, lw=1.0 * style.PX_PT))
    ax.add_patch(mpatches.Circle((cx, cy), 9, fc="none", ec=style.FG2, lw=1.2 * style.PX_PT))
    ax.add_patch(mpatches.Circle((cx, cy), 2.6, fc=style.FG2, ec="none"))
    style.dtext(ax, 14, 26, "Row 100000, seen along the beams", size=15, color=style.FG2)

    def tip(pt, angle):
        return cx + k * pt * math.cos(angle), cy - k * pt * math.sin(angle)

    t_lep, t_tau, t_met = tip(lep, phi["lep"]), tip(tau, phi["tau"]), tip(met, phi["met"])
    style.darrow(ax, (cx, cy), t_lep, tone=style.C5, lw=2.2, head=11)
    style.darrow(ax, (cx, cy), t_tau, tone=style.C6, lw=2.2, head=11)
    style.darrow(ax, (cx, cy), t_met, tone=style.FG2, dashed=True, lw=1.8, head=10)
    style.dtext(ax, t_lep[0] - 2, t_lep[1] + 24, "lepton", size=15, color=style.C5, ha="center")
    style.dtext(ax, t_lep[0] - 2, t_lep[1] + 43, f"{lep:.1f} GeV", size=14, color=style.C5,
                ha="center")
    style.dtext(ax, t_tau[0] - 4, t_tau[1] - 40, "tau → hadrons", size=15, color=style.C6,
                ha="center")
    style.dtext(ax, t_tau[0] - 4, t_tau[1] - 21, f"x₂ = {x2:.3f} GeV", size=14, color=style.C6,
                ha="center")
    style.dtext(ax, t_met[0] + 6, t_met[1] + 22, "missing", size=15, color=style.FG2)
    style.dtext(ax, t_met[0] + 6, t_met[1] + 40, f"{met:.1f} GeV", size=14, color=style.FG2)

    x0 = 362
    style.dtext(ax, x0, 62, "Higgs boson → tau tau", size=15, kind="bold")
    style.dtext(ax, x0, 88, "tau → lepton + 2 neutrinos", size=14, color=style.C5)
    style.dtext(ax, x0, 110, "tau → hadrons + 1 neutrino", size=14, color=style.C6)
    style.dtext(ax, x0, 160, f"x₁ = {x1:.3f} GeV:", size=14, kind="bold")
    style.dtext(ax, x0, 180, "mass across the beam", size=14, color=style.FG2)
    style.dtext(ax, x0, 200, "of lepton + missing", size=14, color=style.FG2)
    # the key
    ky = 262
    ax.add_patch(mpatches.Circle((x0 + 8, ky - 5), 7, fc="none", ec=style.FG2,
                                 lw=1.2 * style.PX_PT))
    ax.add_patch(mpatches.Circle((x0 + 8, ky - 5), 2.2, fc=style.FG2, ec="none"))
    style.dtext(ax, x0 + 24, ky, "beams, through", size=14, color=style.FG2)
    style.dtext(ax, x0 + 24, ky + 18, "the page", size=14, color=style.FG2)
    style.dtext(ax, x0, ky + 48, "arrow: momentum", size=14, color=style.FG2)
    style.dtext(ax, x0, ky + 66, "across the beam", size=14, color=style.FG2)
    style.dtext(ax, x0, ky + 96, "missing: neutrinos,", size=14, color=style.FG2)
    style.dtext(ax, x0, ky + 114, "not seen", size=14, color=style.FG2)
    style.save(fig, "viz_p14_collision")


# ---- slides 8, 13 and 16: one cut on x1 ------------------------------------------------------

def x1_hists():
    """Training rows per 10 GeV of x1, from 0; the last bin is 150 and above."""
    s, b = np.array(num("x1_hist_signal")), np.array(num("x1_hist_background"))
    _same(s + b, "x1_bin_rows")
    table = num("atlas_kaggleset_table")["t"]
    assert s.sum() == table["signal"] and b.sum() == table["background"] and len(s) == 16
    return s, b


def _cut():
    """The two histograms of x1 in 10 GeV bins, the cut at 30 GeV and the
    kept side tinted; the four counts of the table come from these bins."""
    s, b = x1_hists()
    c30 = num("cut_table_train")["30"]
    assert s[:3].sum() == c30["signal_kept"] and s[3:].sum() == c30["signal_lost"]
    assert b[:3].sum() == c30["false_alarms"] and b[3:].sum() == c30["background_rejected"]
    edges = np.arange(0, 151, 10)
    fig, ax = plt.subplots(figsize=SIDE_CAP)
    top = 1.18 * max(s.max(), b.max())
    ax.axvspan(0, 30, color=style.FG, alpha=0.07, lw=0, zorder=0)
    ax.stairs(b[:15], edges, color=BKG, lw=1.8, zorder=3, label="background")
    ax.stairs(s[:15], edges, color=SIG, lw=1.8, zorder=4, label="signal")
    ax.plot([30, 30], [0, top], color=style.FG, lw=1.4, zorder=5)
    ax.text(28.5, top * 0.97, "kept:\nsignal", color=style.FG, fontsize=TXT, ha="right",
            va="top", linespacing=1.25)
    ax.text(31.5, top * 0.97, "cut at 30 GeV", color=style.FG, fontsize=TXT, ha="left", va="top")
    ax.text(148, top * 0.40, f"above 150 GeV:\n{style.thousands(s[15])} signal,\n"
                             f"{style.thousands(b[15])} background",
            color=style.FG2, fontsize=11, ha="right", va="bottom", linespacing=1.25)
    ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.78), fontsize=11.5, handlelength=1.4)
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    ax.set(xlabel=X1, ylabel="training rows per 10 GeV", xlim=(0, 150), ylim=(0, top))
    style.save(fig, "viz_p14_cut")


def points():
    rows = list(csv.DictReader((DATA / "p14_points.csv").open()))
    ids = np.array([int(r["EventId"]) for r in rows])
    x1 = np.array([int(r["x1_MeV"]) for r in rows]) / 1000
    x2 = np.array([int(r["x2_MeV"]) for r in rows]) / 1000
    y = np.array([int(r["signal"]) for r in rows])
    assert len(rows) == 2000 and ids.min() >= 100000 and ids.max() <= 349999
    return ids, x1, x2, y


def _points():
    """2000 training rows as points, one colour per label; the cut at 30 GeV
    upright; row 100000 ringed (x1 = 51.655, x2 = 32.638 GeV, signal)."""
    ids, x1, x2, y = points()
    row = num("cut_three_rows")["rows"]["100000"]
    k = int(np.flatnonzero(ids == 100000)[0])
    assert (x1[k], x2[k], y[k]) == (row["x1"], row["x2"], row["label"])
    xlim, ylim = (0, 200), (20, 160)
    beyond = int(((x1 > xlim[1]) | (x2 > ylim[1])).sum())
    fig, ax = plt.subplots(figsize=SIDE)
    ax.scatter(x1, x2, s=7, c=[SIG if v else BKG for v in y], lw=0, alpha=0.7, zorder=2)
    ax.plot([30, 30], ylim, color=style.FG, lw=1.4, zorder=3)
    ax.text(31.5, ylim[1] - 3, "cut at 30 GeV", color=style.FG, fontsize=TXT, ha="left",
            va="top")
    ax.plot(x1[k], x2[k], "o", ms=13, mfc="none", mec=style.FG, mew=1.6, zorder=5)
    ground = dict(boxstyle="square,pad=0.2", fc=style.BG, ec="none")   # no point shines through a label
    ax.annotate(f"row 100000\n({row['x1']:.3f}, {row['x2']:.3f})", xy=(x1[k], x2[k]),
                xytext=(72, 118), textcoords="data", color=style.FG, fontsize=TXT,
                ha="left", va="center", linespacing=1.3, bbox=ground, zorder=6,
                arrowprops=dict(arrowstyle="-", color=style.FG, lw=0.9, shrinkA=2, shrinkB=8))
    handles = [Line2D([], [], ls="", marker="o", ms=6, color=c, label=f"{n} ({style.thousands(m)})")
               for c, n, m in ((SIG, "signal", int(y.sum())), (BKG, "background", int((1 - y).sum())))]
    ax.legend(handles=handles, loc="upper right", fontsize=11.5, handletextpad=0.3)
    ax.text(0.975, 0.80, f"{beyond} of 2000 rows lie\nbeyond the frame", transform=ax.transAxes,
            color=style.FG2, fontsize=11, ha="right", va="top", linespacing=1.2, bbox=ground, zorder=6)
    ax.set(xlabel=X1, ylabel=X2, xlim=xlim, ylim=ylim)
    style.save(fig, "viz_p14_points")


def _share():
    """The share of signal per 10 GeV of x1 with its ± (√n ÷ N × √(1 −
    share)), the bin of row 100000 (50-60 GeV) read out, and what the cut at
    30 GeV says: 1 below, 0 above."""
    s, b = x1_hists()
    n = s + b
    share = _same(s / n, "x1_share_signal_per_bin")
    pm = _same(np.sqrt(s) / n * np.sqrt(1 - share), "x1_share_signal_per_bin_pm")
    mid = np.arange(5, 150, 10)
    fig, ax = plt.subplots(figsize=SIDE_CAP)
    ax.plot([0, 30, 30, 150], [1, 1, 0, 0], color=FUNC, lw=1.8, zorder=2)
    ax.text(31.5, 0.93, "the cut at 30 GeV:\n1 below, 0 above", color=FUNC, fontsize=TXT,
            ha="left", va="top", linespacing=1.3)
    ax.errorbar(mid, share[:15], yerr=pm[:15], xerr=5, fmt="o", ms=5, color=style.FG,
                elinewidth=1.0, capsize=0, zorder=4)
    k = int(num("cut_three_rows")["rows"]["100000"]["x1"] // 10)
    assert k == 5 and round(share[k], 2) == 0.28
    ax.plot(mid[k], share[k], "o", ms=8, color=READ, zorder=5)
    ax.annotate(f"50–60 GeV: {share[k]:.2f},\nthe bin of row 100000", xy=(mid[k], share[k]), xytext=(12, 6),
                textcoords="offset points", color=READ, fontsize=TXT, ha="left", va="bottom",
                linespacing=1.25)
    ax.text(148, 0.24, f"± of each share: {pm[:15].min():.3f} to {pm[:15].max():.3f}",
            color=style.FG2, fontsize=11, ha="right", va="bottom")
    ax.set(xlabel=X1, ylabel="share of signal", xlim=(0, 150), ylim=(-0.04, 1.08))
    style.save(fig, "viz_p14_share")


# ---- slides 17 to 21: e, the sigmoid, ln, the loss -----------------------------------------

def _exp():
    """e to the power u from -2 to 2, the three points of the table, and the
    two powers of the worked steps, 0.650 and -0.650, in the read-out colour."""
    e = num("fn_exp")
    u = np.linspace(-2, 2, 300)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot(u, np.exp(u), color=FUNC, lw=2.2, zorder=3)
    for v, (dx, dy, ha, va) in ((-2, (2, 14, "left", "bottom")), (0, (9, -5, "left", "top")),
                                (2, (-10, 0, "right", "bottom"))):
        val = _same(math.exp(v), "fn_exp", pick=lambda d, v=v: d[str(v)])
        ax.plot(v, val, "o", ms=7, color=style.FG, zorder=5)
        text = f"{val:.3f}" if v < 0 else (f"{val:.0f}" if v == 0 else f"{val:.2f}")
        power = f"{style.MINUS}2" if v < 0 else str(v)
        ax.annotate(f"$e^{{{power}}}$ = {text}", xy=(v, val), xytext=(dx, dy),
                    textcoords="offset points", color=style.FG, fontsize=13, ha=ha, va=va)
    # the score of row 100000 at the cut is -0.650: e to 0.650 and to -0.650
    for v, (dx, dy, ha, va) in ((-0.65, (-8, 24, "right", "bottom")), (0.65, (-9, 6, "right", "bottom"))):
        val = _same(math.exp(v), "fn_exp", pick=lambda d, v=v: d[str(v)])
        ax.plot(v, val, "o", ms=7, color=READ, zorder=6)
        power = f"{style.MINUS}0.650" if v < 0 else "0.650"
        ax.annotate(f"$e^{{{power}}}$ = {val:.3f}", xy=(v, val), xytext=(dx, dy),
                    textcoords="offset points", color=READ, fontsize=13, ha=ha, va=va,
                    arrowprops=dict(arrowstyle="-", color=READ, lw=0.8, shrinkA=1, shrinkB=5)
                    if abs(dy) > 12 else None)
    assert abs(e["2"] - 7.3890561) < 1e-7
    ax.axhline(0, color=style.DIM, lw=0.8, zorder=1)
    ax.set(xlabel="power $u$", ylabel="$e^u$", xlim=(-2.2, 2.2), ylim=(-0.4, 8.0))
    style.save(fig, "viz_p14_exp")


def _sigmoid():
    """The sigmoid of u with the step it replaces; u = -2, 0, 2 marked, and
    the score of row 100000 at the cut, u = -0.650, in the read-out colour."""
    u = np.linspace(-6, 6, 400)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot([-6, 0, 0, 6], [0, 0, 1, 1], color=style.DIM, lw=1.4, ls="--", zorder=2)
    ax.text(-5.8, 0.97, "step: 0 if $u$ < 0, 1 if $u$ > 0", color=style.FG2, fontsize=11.5,
            ha="left", va="top")
    ax.plot(u, sigmoid(u), color=FUNC, lw=2.2, zorder=3)
    ax.text(3.2, 0.70, "sigmoid", color=FUNC, fontsize=13, ha="left", va="top")
    # each label clear of the curve and of the dashed step: left and above the curve
    # below u = 0, right and below it above
    for v, (dx, dy, ha, va) in ((-2, (-9, 5, "right", "bottom")), (0, (-10, 4, "right", "bottom")),
                                (2, (9, -5, "left", "top"))):
        val = _same(float(sigmoid(v)), "fn_sigmoid", pick=lambda d, v=v: d[str(v)])
        ax.plot(v, val, "o", ms=7, color=style.FG, zorder=5)
        ax.annotate(f"$u$ = {style.thousands(v)}:  {val:.2f}", xy=(v, val), xytext=(dx, dy),
                    textcoords="offset points", color=style.FG, fontsize=TXT, ha=ha, va=va)
    v = -0.65
    val = _same(float(sigmoid(v)), "fn_sigmoid", pick=lambda d: d["-0.65"])
    _same(val, "cut_three_rows", pick=lambda d: d["rows"]["100000"]["yhat"], tol=2e-4)   # u = -0.64965
    ax.plot(v, val, "o", ms=8, color=READ, zorder=6)
    ax.annotate(f"$u$ = {style.MINUS}0.650:  {val:.3f}", xy=(v, val), xytext=(-9, 7),
                textcoords="offset points", color=READ, fontsize=TXT, ha="right", va="bottom")
    ax.set(xlabel="score $u$", ylabel=r"$\hat{y}$", xlim=(-6, 6), ylim=(-0.06, 1.08))
    style.save(fig, "viz_p14_sigmoid")


def _ln():
    """The curve of e to the power u read backwards: from the height p to
    the power, ln p. Arrows from p = 0.5 and p = 0.1; ln 1 = 0 and
    ln 0.01 marked."""
    fn = num("fn_ln")
    u = np.linspace(-5.2, 0.4, 400)
    lo = -5.2
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot(u, np.exp(u), color=FUNC, lw=2.2, zorder=3)
    for p in (0.5, 0.1):
        v = _same(math.log(p), "fn_ln", pick=lambda d, p=p: d[str(p)])
        ax.annotate("", xy=(v, p), xytext=(lo, p),
                    arrowprops=dict(arrowstyle="-|>", color=READ, lw=1.4, shrinkA=0, shrinkB=0,
                                    mutation_scale=12))
        ax.annotate("", xy=(v, -0.05), xytext=(v, p),
                    arrowprops=dict(arrowstyle="-|>", color=READ, lw=1.4, shrinkA=0, shrinkB=0,
                                    mutation_scale=12))
        ax.text(lo + 0.1, p + 0.02, f"$p$ = {p}", color=READ, fontsize=TXT, ha="left", va="bottom")
        if p > 0.2:
            ax.text(v + 0.08, 0.22, f"ln {p} =\n{style.thousands(v, 3)}", color=READ,
                    fontsize=TXT, ha="left", va="center", linespacing=1.25)
        else:
            ax.text(v - 0.08, 0.27, f"ln {p} =\n{style.thousands(v, 3)}", color=READ,
                    fontsize=TXT, ha="right", va="center", linespacing=1.25)
    ax.plot(0, 1, "o", ms=7, color=style.FG, zorder=5)
    ax.annotate("ln 1 = 0", xy=(0, 1), xytext=(-10, 4), textcoords="offset points",
                color=style.FG, fontsize=TXT, ha="right", va="bottom")
    v01 = _same(math.log(0.01), "fn_ln", pick=lambda d: d["0.01"])
    ax.plot(v01, 0.01, "o", ms=6, color=style.FG, zorder=5)
    ex.halo(ax.text(v01 - 0.4, 0.062, f"ln 0.01 = {style.thousands(v01, 3)}", color=style.FG,
                    fontsize=TXT, ha="left", va="center", zorder=6))
    assert fn["1"] == 0.0
    ax.set(xlabel="power $u$ = ln $p$", ylabel="$p$ = $e^u$", xlim=(lo, 0.4), ylim=(-0.05, 1.25))
    style.save(fig, "viz_p14_ln")


def three_rows():
    """The three rows of the loss table through the weights of the cut,
    w1 = -0.03, w2 = 0, b = 0.9."""
    out = {}
    stored = num("cut_three_rows")
    for rid, r in stored["rows"].items():
        u = -0.03 * r["x1"] + 0.9
        yhat = float(sigmoid(u))
        p = yhat if r["label"] == 1 else 1 - yhat
        assert abs(u - r["u"]) < 6e-6 and abs(p - r["p"]) < 1e-7 and abs(-math.log(p) - r["loss"]) < 1e-6
        out[rid] = dict(label=r["label"], yhat=yhat, p=p, loss=-math.log(p))
    _same(math.prod(v["p"] for v in out.values()), "cut_three_rows", pick=lambda d: d["product"])
    _same(sum(v["loss"] for v in out.values()), "cut_three_rows", pick=lambda d: d["loss_sum"])
    return out


def _loss():
    """The loss -ln p over p, the three rows of the table on it, each in the
    colour of its label."""
    rows = three_rows()
    p = np.linspace(0.01, 1, 400)
    fig, ax = plt.subplots(figsize=SIDE)
    ax.plot(p, -np.log(p), color=FUNC, lw=2.2, zorder=3)
    place = {"100001": (0.905, 0.72, "center"), "100007": (0.50, 1.02, "left"),
             "100000": (0.42, 1.95, "left")}
    for rid, r in rows.items():
        c = SIG if r["label"] else BKG
        ax.plot(r["p"], r["loss"], "o", ms=8, color=c, zorder=5)
        tx, ty, ha = place[rid]
        ax.annotate(f"{rid}\n{r['p']:.3f}: {r['loss']:.3f}", xy=(r["p"], r["loss"]),
                    xytext=(tx, ty), textcoords="data", color=c, fontsize=TXT, ha=ha,
                    va="bottom", linespacing=1.25,
                    arrowprops=dict(arrowstyle="-", color=c, lw=0.8, shrinkA=0, shrinkB=5))
    handles = [Line2D([], [], ls="", marker="o", ms=7, color=c, label=n)
               for c, n in ((SIG, r"signal row: $p$ = $\hat{y}$"), (BKG, r"background row: $p$ = 1 $-$ $\hat{y}$"))]
    ax.legend(handles=handles, loc="upper right", fontsize=11.5, handletextpad=0.3)
    ax.set(xlabel="$p$, the probability given to the true label", ylabel=r"loss $-$ln $p$",
           xlim=(0, 1.02), ylim=(-0.1, 4.8))
    style.save(fig, "viz_p14_loss")


# ---- slides 23, 26 and 27: the slope, the passes ---------------------------------------------------

def _step_loss():
    """The first eight rows, w1 = -0.03, w2 = 0: over b, the wrong rows
    counted (flat between jumps) and the mean loss (a valley, lowest at
    b = 0.805); under them the eight rows at b = 0.03 x1, where the line
    crosses each."""
    strip = num("first8_strip")
    x = np.array([v for v, _ in strip])
    y = np.array([1 if lab == "s" else 0 for _, lab in strip])
    jumps = _same(0.03 * x, "first8_jumps_b")
    bb = np.round(np.arange(0, 5.3005, 0.001), 3)
    u = bb[:, None] - 0.03 * x[None, :]
    wrong = (((u > 0) & (y == 0)) | ((u <= 0) & (y == 1))).sum(axis=1)
    yhat = sigmoid(u)
    loss = -(y * np.log(yhat) + (1 - y) * np.log(1 - yhat)).mean(axis=1)
    k09 = int(np.flatnonzero(bb == 0.9)[0])
    _same(int(wrong[k09]), "first8_wrong_at_b0p9")
    _same(float(loss[k09]), "first8_mean_loss_b0p9", tol=1e-7)
    kmin = int(np.argmin(loss))
    _same(float(bb[kmin]), "first8_b_min_loss")
    _same(float(loss[kmin]), "first8_min_loss", tol=1e-7)
    upto5 = wrong[bb <= 5]
    runs = [int(upto5[0])] + [int(v) for a, v in zip(upto5, upto5[1:]) if v != a]
    _same(runs, "first8_wrong_sequence_b0_to_5")

    fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(9.4, 3.9), sharex=True,
                                     gridspec_kw=dict(height_ratios=[1.0, 1.1, 0.75]))
    for ax in (a1, a2):
        for j in jumps:
            ax.axvline(j, color=style.DIM, lw=0.7, ls=":", zorder=1)
    a1.plot(bb, wrong, color=style.FG, lw=1.6, drawstyle="steps-post", zorder=3)
    a1.plot(0.9, wrong[k09], "o", ms=6, color=style.FG, zorder=5)
    a1.annotate(f"{wrong[k09]} wrong at $b$ = 0.9", xy=(0.9, wrong[k09]), xytext=(1.25, 4.6),
                textcoords="data", color=style.FG, fontsize=TXT, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=style.FG, lw=0.8, shrinkA=2, shrinkB=4))
    a1.set(ylabel="rows wrong", ylim=(0.6, 6.4))
    a1.set_yticks([2, 4, 6])
    a2.plot(bb, loss, color=FUNC, lw=2.0, zorder=3)
    a2.plot(bb[kmin], loss[kmin], "o", ms=6, color=FUNC, zorder=5)
    a2.annotate(f"lowest {loss[kmin]:.3f} at $b$ = {bb[kmin]:.3f}", xy=(bb[kmin], loss[kmin]),
                xytext=(1.0, 1.12), textcoords="data", color=FUNC, fontsize=TXT,
                ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=FUNC, lw=0.8, shrinkA=2, shrinkB=4))
    a2.set(ylabel="mean loss", ylim=(0.5, 1.4))
    a3.axhline(0, color=style.DIM, lw=0.8, zorder=1)
    spots = {0: (-0.02, 0.5, "right", "bottom"), 1: (0, -0.5, "center", "top"),
             2: (0.02, 0.5, "left", "bottom"), 3: (0, -0.5, "center", "top")}   # rows close in b
    for i, (j, v, lab) in enumerate(zip(jumps, x, y)):
        c = SIG if lab else BKG
        a3.plot(j, 0, "o", ms=7, color=c, zorder=4)
        dx, dy, ha, va = spots.get(i, (0, 0.5, "center", "bottom"))
        a3.text(j + dx, dy, f"{v:.1f} {'s' if lab else 'b'}", color=c, fontsize=11, ha=ha, va=va)
    a3.set_ylim(-1.6, 1.6)
    a3.set_yticks([])
    a3.tick_params(axis="y", which="both", left=False, right=False)
    a3.set_ylabel("x₁ (GeV)", rotation=0, ha="right", va="center", labelpad=8)
    a3.set_xlabel("$b$  (the line stands at x₁ = $b$ ÷ 0.03)")
    a3.set_xlim(0, 5.3)
    style.save(fig, "viz_p14_step_loss")


def _training():
    """The mean loss of the two-column neuron (columns rescaled, η = 0.5)
    after 0, 1, 2, 5, 10, 20, 50 and 100 passes, on a linear axis; the value
    after 1000 passes as a dashed line. Only the recorded passes are drawn."""
    by = num("train2_loss_by_pass")
    passes = [0, 1, 2, 5, 10, 20, 50, 100]
    loss = np.array([by[str(k)] for k in passes])
    _same(loss[0], "train2_loss_by_pass", pick=lambda d: math.log(2), tol=1e-8)
    end = by["1000"]
    fig, ax = plt.subplots(figsize=SIDE_CAP)
    ax.plot([-3, 106], [end, end], color=style.DIM, lw=1.2, ls="--", zorder=1)
    ax.text(70, end - 0.003, f"after 1000 passes: {end:.3f}", color=style.FG2, fontsize=TXT,
            ha="center", va="top")
    ax.plot(passes, loss, "o", ms=7, color=FUNC, zorder=4)
    named = {0: f"{loss[0]:.3f} = {style.MINUS}ln 0.5", 1: f"{loss[1]:.3f}", 2: f"{loss[2]:.3f}",
             10: f"{loss[4]:.3f}", 100: f"{loss[7]:.3f}"}
    for k, text in named.items():
        dx, dy, ha, va = (-2, 9, "right", "bottom") if k == 100 else (9, 0, "left", "center")
        ax.annotate(text, xy=(k, loss[passes.index(k)]), xytext=(dx, dy), textcoords="offset points",
                    color=FUNC, fontsize=TXT, ha=ha, va=va)
    ax.set(xlabel="passes over the 250 000 training rows", ylabel="mean loss",
           xlim=(-3, 106), ylim=(0.535, 0.71))
    style.save(fig, "viz_p14_training")


def _calibration():
    """What the neuron says against what the rows say: the rows in seven
    groups of u (below -3, one per unit, above 2); across the mean ŷ of a
    group, up its counted share of signal, by hand (open) and trained
    (filled); equal on the dashed line."""
    fig, ax = plt.subplots(figsize=SIDE_CAP)
    ax.plot([0, 1], [0, 1], color=style.DIM, lw=1.2, ls="--", zorder=1)
    ax.text(0.70, 0.76, "equal", color=style.FG2, fontsize=TXT, ha="right", va="bottom")
    for key, kw, name in (("hand_calibration", dict(mfc=style.BG, mec=READ, color=READ, mew=1.6), "by hand"),
                          ("train2_calibration", dict(color=FUNC), "trained")):
        bins = num(key)
        assert len(bins) == 7 and sum(r["rows"] for r in bins) == num("train_rows")
        ax.errorbar([r["mean_yhat"] for r in bins], [r["share"] for r in bins],
                    yerr=[r["pm"] for r in bins], fmt="o", ms=7.5, elinewidth=1.0, capsize=0,
                    zorder=4, label=name, **kw)
    cal = num("train2_calibration")
    inner = [r for r in cal if r["from"] is not None and r["to"] is not None and -3 <= r["from"] < 1]
    _same(sum(r["rows"] for r in inner), "train2_calibration_rows_m3_to_1")
    _same(max(abs(r["share"] - r["mean_yhat"]) for r in inner),
          "train2_calibration_maxdiff_m3_to_1", tol=1e-7)
    ax.annotate(f"$u$ > 2: says {cal[-1]['mean_yhat']:.2f},\n{cal[-1]['share']:.2f} are signal",
                xy=(cal[-1]["mean_yhat"], cal[-1]["share"]), xytext=(0.93, 0.33), textcoords="data",
                color=FUNC, fontsize=TXT, ha="right", va="center", linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color=FUNC, lw=0.8, shrinkA=2, shrinkB=6))
    ax.legend(loc="upper left", fontsize=11.5, handletextpad=0.3)
    ax.set(xlabel=r"mean $\hat{y}$ of the rows", ylabel="counted share of signal", xlim=(0, 1), ylim=(0, 1))
    style.save(fig, "viz_p14_calibration")


# ---- slide 28: 30 columns ---------------------------------------------------------------------

def _products():
    """Row 100000's 30 products (weight × rescaled input), largest first,
    four named; their sum, b, u and ŷ written beside them."""
    prod = num("n30_row100000_products")
    names = sorted(prod, key=lambda n: -prod[n])
    v = np.array([prod[n] for n in names])
    total = _same(float(v.sum()), "n30_row100000_sum", tol=1e-7)
    b = num("n30_b")
    u = _same(total + b, "n30_row100000_u", tol=1e-7)
    yhat = _same(float(sigmoid(u)), "n30_row100000_yhat", tol=1e-7)
    largest = [n for n, _ in num("n30_row100000_largest4")]
    assert set(largest) == {names[0], names[1], names[-1], names[-2]} and len(v) == 30
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    xs = np.arange(30)
    ax.bar(xs, v, width=0.72, color=[SIG if x > 0 else BKG for x in v], lw=0, zorder=2)
    ax.axhline(0, color=style.FG, lw=0.8, zorder=3)
    mono = dict(family=style.MONO, fontsize=11)
    ax.text(0.9, v[0], f"{style.signed(v[0], 3)}  {names[0]}", color=SIG, va="center",
            ha="left", **mono)
    ax.text(1.9, v[1], f"{style.signed(v[1], 3)}  {names[1]}", color=SIG, va="center",
            ha="left", **mono)
    for k, (at, y) in ((-2, (27.0, -0.50)), (-1, (28.5, -0.70))):
        ax.annotate(f"{names[k]}  {style.signed(v[k], 3)}", xy=(30 + k, v[k]), xytext=(at, y),
                    textcoords="data", color=BKG, va="center", ha="right",
                    arrowprops=dict(arrowstyle="-", color=BKG, lw=0.8, shrinkA=3, shrinkB=1),
                    **mono)
    ax.text(29.0, 1.62, f"sum of the 30:  {style.signed(total, 3)}\n"
                        f"$b$ = {style.signed(b, 3)}\n"
                        f"$u$ = {style.signed(u, 3)},  " + r"$\hat{y}$" + f" = {yhat:.3f}",
            color=style.FG, fontsize=TXT, ha="right", va="top", linespacing=1.35)
    ax.set_xticks([])
    ax.tick_params(axis="x", which="both", bottom=False, top=False)
    ax.set(xlabel="the 30 columns of row 100000, largest product first",
           ylabel="weight × input", xlim=(-0.8, 29.8), ylim=(-0.85, 1.8))
    style.save(fig, "viz_p14_products")


# ---- slide 30: `Weight` --------------------------------------------------------------------------

def _weight():
    """`Weight` of all 818 238 rows on a logarithmic axis, the rows of each
    label per tenth of a decade; nothing between 0.0057 and 0.0195, the cut
    at 0.01 in the gap; the value of row 100000 marked."""
    table = num("atlas_kaggleset_table")["all"]
    s, b = ({int(k): n for k, n in num("weight_bins")[lab].items()} for lab in ("signal", "background"))
    assert sum(s.values()) == table["signal"] and sum(b.values()) == table["background"]
    sig_vals = num("atlas_weight_signal_values")
    assert sorted({math.floor(math.log10(w) * 10 + 1e-12) for w in sig_vals}) == sorted(s)
    lo, hi = num("weight_gap")
    assert math.floor(math.log10(hi) * 10 + 1e-12) == min(b) and math.floor(math.log10(lo) * 10) == max(s)
    assert max(sig_vals) == lo == num("atlas_weight_signal_max")
    assert hi == num("atlas_weight_background_min")
    assert math.floor(math.log10(num("atlas_weight_background_max")) * 10) == max(b)
    assert num("atlas_weight_below_0p01") == {"background": 0, "signal": table["signal"]}
    fig, ax = plt.subplots(figsize=(6.2, 2.75))
    for bins, c, name, at in ((s, SIG, "signal", (1.7e-3, 1.25e5)), (b, BKG, "background", (0.1, 0.8e5))):
        ks = np.arange(min(bins), max(bins) + 1)
        counts = np.array([bins.get(int(k), 0) for k in ks])
        edges = 10.0 ** (np.append(ks, ks[-1] + 1) / 10)
        ax.stairs(counts, edges, fill=True, color=c, alpha=0.30, lw=0, zorder=2)
        ax.stairs(counts, edges, color=c, lw=1.5, zorder=3)
        ax.text(*at, name, color=c, fontsize=12, ha="center", va="center")
    ax.axvspan(lo, hi, color=style.FG, alpha=0.06, lw=0, zorder=0)
    ax.plot([0.01, 0.01], [0, 1.6e5], color=style.FG, lw=1.3, ls="--", zorder=4)
    ax.text(0.0094, 1.5e5, "0.01", color=style.FG, fontsize=TXT, ha="right", va="top")
    ax.text(0.0265, 1.5e5, f"nothing between\n{lo:.4f} and {hi:.4f}",
            color=style.FG2, fontsize=11.5, ha="left", va="top", linespacing=1.2)
    w0 = float(first_row()["Weight"])
    assert f"{w0:.5f}" == "0.00081"
    ax.annotate(f"row 100000:\n{w0:.5f}", xy=(w0, s[math.floor(math.log10(w0) * 10)] + 2e3), xytext=(1.55e-3, 7.2e4),
                textcoords="data", color=READ, fontsize=11.5, ha="center", va="center", linespacing=1.2,
                arrowprops=dict(arrowstyle="-|>", color=READ, lw=1.1, shrinkA=1, shrinkB=0, mutation_scale=9))
    ax.set_xscale("log")
    ax.yaxis.set_major_formatter(style.ThousandsFormatter())
    ax.set_yticks([0, 50000, 100000, 150000])
    ax.set(xlabel="Weight (logarithmic axis)", ylabel="rows", xlim=(1e-4, 10), ylim=(0, 1.6e5))
    style.save(fig, "viz_p14_weight")


# ---- slide 45: attention -------------------------------------------------------------------------

def _pair_score():
    """The score of a pair as multiply-and-add: "of" asks with (3, 0);
    "piece" holds (1, 0), score 3; "a" and "of" hold (0, 0), score 0.
    Under it the shares of the next word: "of" alone against the weighted
    mean of the three rows (the 0.94 -> 0.13)."""
    ctx = ATT["contexts"]["piece"]
    text = ctx["text"]
    asks, hold = tuple(ctx["ask"]), {w: tuple(h) for w, h in zip(text, ctx["hold"])}
    assert asks == (3, 0) and hold == {"a": (0, 0), "piece": (1, 0), "of": (0, 0)}
    scores = {w: asks[0] * h[0] + asks[1] * h[1] for w, h in hold.items()}
    assert [scores[w] for w in text] == ctx["scores"]
    e = {w: math.exp(v) for w, v in scores.items()}
    total = sum(e.values())
    assert abs(total - ATT["total"]) < 1e-6
    weights = {w: v / total for w, v in e.items()}
    assert np.allclose([weights[w] for w in text], ctx["weights"], atol=1e-8)
    words = ATT["words"]
    shares = {w: np.array(c, float) / sum(c) for w, c in zip(text, ctx["counts"])}
    mean = sum(weights[w] * shares[w] for w in text)
    assert np.allclose(mean, ctx["weighted_mean"], atol=1e-7)

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(4.9, 4.0), gridspec_kw=dict(height_ratios=[0.62, 1.4]))
    arrow = dict(arrowstyle="-|>", shrinkA=0, shrinkB=0, mutation_scale=14)
    a1.annotate("", xy=asks, xytext=(0, 0), arrowprops=dict(color=FUNC, lw=5.0, alpha=0.55, **arrow))
    a1.annotate("", xy=hold["piece"], xytext=(0, 0), arrowprops=dict(color=READ, lw=2.0, **arrow))
    a1.plot(*hold["a"], "o", ms=8, color=style.FG2, zorder=5)
    a1.text(3.0, 0.24, "“of” asks: (3, 0)", color=FUNC, fontsize=TXT, ha="center", va="bottom")
    a1.text(1.0, 0.24, "“piece”: (1, 0)", color=READ, fontsize=TXT, ha="center", va="bottom")
    a1.text(-0.06, 0.92, "“a”, “of”: (0, 0)", color=style.FG2, fontsize=TXT, ha="left", va="center")
    a1.plot([0, 0], [0.14, 0.72], color=style.FG2, lw=0.8, zorder=2)
    a1.set(xlim=(-0.2, 3.9), ylim=(-0.2, 1.25), xlabel="first number", ylabel="second")
    a1.set_xticks([0, 1, 2, 3])
    a1.set_yticks([0, 1])
    x = np.arange(len(words))
    w = 0.40
    a2.bar(x - w / 2, shares["of"], width=w, color=style.DIM, lw=0, zorder=2, label="“of” alone")
    a2.bar(x + w / 2, mean, width=w, color=FUNC, lw=0, zorder=2, label="weighted mean of the rows")
    for at, values, c in ((-w / 2, shares["of"], style.FG2), (w / 2, mean, FUNC)):
        for xi, v in zip(x, values):
            a2.text(xi + at, v + 0.02, f"{v:.2f}", color=c, fontsize=11.5, ha="center", va="bottom")
    a2.set_xticks(x, words, fontsize=TXT)
    a2.tick_params(axis="x", which="both", bottom=False, top=False)
    a2.legend(loc="upper right", fontsize=TXT, handlelength=1.2)
    a2.set(ylabel="share after “a piece of”", ylim=(0, 1.12), xlim=(-0.6, 4.6))
    a2.set_yticks([0, 0.5, 1])
    style.save(fig, "viz_p14_pair_score")


# ---- slides 39, 44 and 51: one word of context, three words, a chat ------------------------------

def _two_contexts():
    """The share of four next words after "of" (1156 places) and after "piece
    of" (51 places), each bar with its count: with one word of context "the"
    leads, with two it never follows."""
    of = num("softmax_of")
    after = num("candle_after_piece_of")
    top = dict(map(tuple, after["top"]))
    words = of["words"]
    assert words == ["the", "wood", "potassium", "paper"] and after["the"] == 0
    panels = (("after “of”", of["counts"], num("candle_followers_question")["of"]["count"]),
              ("after “piece of”", [after["the"]] + [top[w] for w in words[1:]], after["count"]))
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 3.7), sharey=True)
    x = np.arange(len(words))
    for ax, (name, counts, total) in zip(axes, panels):
        share = np.array(counts, float) / total
        ax.bar(x, share, width=0.6, color=FUNC, lw=0, zorder=2)
        for xi, v, n in zip(x, share, counts):
            ax.text(xi, v + 0.006, style.thousands(n), color=style.FG, fontsize=TXT, ha="center", va="bottom")
        ax.set_xticks(x, words, fontsize=11.5)
        ax.tick_params(axis="x", which="both", bottom=False, top=False)
        ax.set(xlim=(-0.6, 3.6), ylim=(0, 0.33))
        style.panel_label(ax, f"{name}: {style.thousands(total)} places")
    axes[0].set_ylabel("share of the next word")
    style.save(fig, "viz_p14_two_contexts")


def _three_rows():
    """What each earlier word of "a piece of ___" says about the next word:
    the shares of five words, counted at the word's distance."""
    ctx = ATT["contexts"]["piece"]
    words = ATT["words"]
    where = ("three back", "two back", "one back")
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.6), sharey=True)
    x = np.arange(len(words))
    for ax, word, counts, stored, back in zip(axes, ctx["text"], ctx["counts"], ctx["shares"], where):
        share = np.array(counts, float) / sum(counts)
        assert np.allclose(share, stored, atol=1e-7)
        ax.bar(x, share, width=0.62, color=FUNC, lw=0, zorder=2)
        for xi, v in zip(x, share):
            ax.text(xi, v + 0.015, f"{v:.3f}" if v else "0", color=style.FG, fontsize=TXT, ha="center",
                    va="bottom")
        ax.set_xticks(x, words, fontsize=11.5)
        ax.tick_params(axis="x", which="both", bottom=False, top=False)
        ax.set(xlim=(-0.6, 4.6), ylim=(0, 1.08))
        style.panel_label(ax, f"“{word}”, {back}")
    axes[0].set_ylabel("share among the five words")
    axes[0].set_yticks([0, 0.5, 1])
    style.save(fig, "viz_p14_three_rows")


def _chat_line():
    """One chat as one line of tokens: the question, then the reply, each of
    its tokens with the share the counted pairs give it; last the token that
    ends a text."""
    answer = num("candle_answer")
    steps = answer["steps"]
    question = "why does a piece of potassium decompose water".split()
    assert [st["word"] for st in steps] == "because it finds oxygen in the water".split()
    assert steps[0]["given"] == question[-1]
    assert math.isclose(math.prod(st["share"] for st in steps), answer["product"], rel_tol=1e-6)
    fig, ax = style.diagram(846, 210)

    def row(y, items, tone, x=12, gap=8, h=36, foot=None):
        for i, word in enumerate(items):
            w = 24 + 9.4 * len(word)
            style.dbox(ax, x, y, w, h, word, tone=tone if word != "end of text" else None, size=16,
                       dashed=word == "end of text")
            if foot and i < len(foot):
                style.dtext(ax, x + w / 2, y + h + 21, foot[i], size=14, color=style.FG2, ha="center")
            x += w + gap
        return x
    style.dtext(ax, 12, 20, "the question, written into the text", size=14, color=style.FG2)
    end = row(30, question, None)
    style.dtext(ax, 12, 104, "the reply, one token drawn at a time", size=14, color=style.ACCENT)
    last = row(114, [st["word"] for st in steps] + ["end of text"], style.ACCENT,
               foot=[f"{st['share']:.3f}" for st in steps])
    style.dtext(ax, last + 6, 171, "share under", size=14, color=style.FG2)
    style.dtext(ax, last + 6, 189, "the counted pairs", size=14, color=style.FG2)
    assert max(end, last) < 846
    style.save(fig, "viz_p14_chat_line")


# ---- slide 56: the answer ------------------------------------------------------------------------

def _answer():
    """Every rule of the deck on the same 100 000 test rows: 66.0, 69.7,
    72.3, 71.7, 75.1, 95.1, 100.0%. The two that use `Weight` in --warn."""
    rows = num("test_rows")
    cut30 = num("test_cut30_counts")
    assert cut30["signal_kept"] + cut30["background_rejected"] == cut30["right"]
    rules = [("always background", num("test_baseline_background_right"), style.DIM),
             ("one cut, x₁ < 30 GeV", cut30["right"], style.FG),
             ("two columns, by hand", num("hand_counts_test")["right"], style.FG),
             ("two columns, trained", num("train2_counts_test")["right"], style.FG),
             ("30 columns, trained", num("n30_test")["0.5"]["right"], style.FG),
             ("the same + Weight", num("n31_test")["0.5"]["right"], style.WARN),
             ("one cut on Weight", num("best_single_cut_31_test_right"), style.WARN)]
    assert [r[1] for r in rules] == [65975, 69732, 72302, 71727, 75058, 95091, 100000]
    assert num("leave_one_out_best_single_cut")["Weight"]["test_right"] == 69733
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    _rows_bars(ax, [r[0] for r in rules], [r[1] for r in rules], [r[2] for r in rules],
               rows=rows, xlabel="test rows labelled right (%)",
               value_fmt=lambda v: pct(v, rows), baseline=rules[0][1], height=0.66)
    ax.set_xlim(0, 120)
    ax.set_xticks([0, 25, 50, 75, 100])
    style.save(fig, "viz_p14_answer")


# ---- For the Curious: the window, the bend -------------------------------------------------

def _binned(ax, bins, *, key_share="share", lo_at, hi_at, pm=None, color=style.FG):
    """Shares per bin: a point with a horizontal bar over each closed bin,
    an open marker and an arrow for a bin open at one end."""
    for i, r in enumerate(bins):
        s = r[key_share]
        e = None if pm is None else pm[i]
        if r["from"] is not None and r["to"] is not None:
            mid, half = (r["from"] + r["to"]) / 2, (r["to"] - r["from"]) / 2
            ax.errorbar(mid, s, xerr=half, yerr=e, fmt="o", ms=5.5, color=color, elinewidth=1.0,
                        capsize=0, zorder=4)
        else:
            edge = r["to"] if r["from"] is None else r["from"]
            at = lo_at if r["from"] is None else hi_at
            ax.annotate("", xy=(at, s), xytext=(edge, s),
                        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0, shrinkA=0,
                                        shrinkB=0, mutation_scale=9))
            ax.plot((edge + at) / 2, s, "o", ms=5.5, mfc=style.BG, mec=color, mew=1.2, zorder=4)


def _window():
    """The share of signal per bin of DER_mass_MMC (training rows with a
    value), a peak between 110 and 155 GeV; the window tinted, the one cut
    at 107.8 GeV dashed."""
    bins = num("mmc_share_by_bin")
    assert sum(r["rows"] for r in bins) == num("mmc_train_rows_with_value")
    pm = [math.sqrt(r["share"] * r["rows"]) / r["rows"] * math.sqrt(1 - r["share"]) for r in bins]
    win = num("mmc_window_train")
    assert win["signal_kept"] + win["background_rejected"] == win["right"] == 187984
    cut = num("mmc_best_cut")
    fig, ax = plt.subplots(figsize=SIDE_CAP)
    ax.axvspan(110, 155, color=SIG, alpha=0.12, lw=0, zorder=0)
    ax.text(132.5, 0.86, "window\n110 to 155 GeV", color=SIG, fontsize=TXT, ha="center", va="bottom",
            linespacing=1.25)
    ax.plot([cut, cut], [0, 0.8], color=style.FG2, lw=1.3, ls="--", zorder=2)
    ax.text(cut - 1.5, 0.80, f"one cut:\nabove {cut} GeV", color=style.FG2, fontsize=TXT,
            ha="right", va="top", linespacing=1.25)
    _binned(ax, bins, lo_at=38, hi_at=232, pm=pm)
    ax.set(xlabel="DER_mass_MMC (GeV)", ylabel="share of signal", xlim=(35, 235), ylim=(0, 1.0))
    style.save(fig, "viz_p14_window")


def _bend():
    """Why one line fails at the ends: the counted share of signal with its
    ± and the trained neuron's mean ŷ, per range of the tau momentum (left)
    and of the transverse mass (right); training rows. The range open at the
    top is drawn at a place of its own, labelled."""
    panels = (("train2_share_by_x2", X2, 170, "above 150", (20, 185), [20, 60, 100, 140]),
              ("train2_share_by_x1", X1, 215, "above 200", (0, 232), [0, 50, 100, 150]))
    fig, axes = plt.subplots(1, 2, figsize=ex.WIDE, sharey=True)
    for ax, (key, label, open_at, open_text, xlim, ticks) in zip(axes, panels):
        rows = num(key)
        assert sum(r["rows"] for r in rows) == num("train_rows")
        mid = [open_at if r["to"] is None else (r["from"] + r["to"]) / 2 for r in rows]
        ax.plot(mid, [r["mean_yhat"] for r in rows], "o-", ms=4.5, lw=1.6, color=FUNC, zorder=3,
                label=r"the neuron's mean $\hat{y}$")
        ax.errorbar(mid, [r["share"] for r in rows], yerr=[r["pm"] for r in rows], fmt="o", ms=5.5,
                    color=style.FG, elinewidth=1.0, capsize=0, zorder=4, label="counted share")
        ax.set(xlabel=label, xlim=xlim, ylim=(0, 1.0))
        ax.set_xticks(ticks + [open_at], [str(t) for t in ticks] + [open_text])
        ax.minorticks_off()
    axes[0].set_ylabel("share of signal")
    axes[0].legend(loc="upper left", fontsize=11.5, handlelength=1.4)
    style.save(fig, "viz_p14_bend")


FIGURES = {
    "viz_p14_opening": _opening,
    "viz_p14_collision": _collision,
    "viz_p14_cut": _cut,
    "viz_p14_points": _points,
    "viz_p14_share": _share,
    "viz_p14_exp": _exp,
    "viz_p14_sigmoid": _sigmoid,
    "viz_p14_ln": _ln,
    "viz_p14_loss": _loss,
    "viz_p14_step_loss": _step_loss,
    "viz_p14_training": _training,
    "viz_p14_calibration": _calibration,
    "viz_p14_products": _products,
    "viz_p14_weight": _weight,
    "viz_p14_two_contexts": _two_contexts,
    "viz_p14_three_rows": _three_rows,
    "viz_p14_pair_score": _pair_score,
    "viz_p14_chat_line": _chat_line,
    "viz_p14_answer": _answer,
    "viz_p14_window": _window,
    "viz_p14_bend": _bend,
}
