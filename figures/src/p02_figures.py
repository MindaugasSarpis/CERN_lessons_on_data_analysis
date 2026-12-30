"""Static figures of P2, "Inside a Computer" (course 2027).

Family p02: public/figures/viz_p02_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p02

Every number comes from lectures/content/data2027/: the week's numbers
(p2.json), the sizes of the table's files (p02_sizes.json) and the nine
transistor counts (p02_transistors.json). A number drawn here is computed
again and compared with p2.json; a difference stops the build (_same).

The colours keep one role through the week: an input in the text colour, an
output, a sum, a value and a switch that is on in C1, a carry in C2, the
patterns read as negative in C3, an address in C4, what is off or unused in
the dim grey; WARN marks the overflow only.

One gate drawing (_gate) serves the gate figures and the adder: the usual
symbol with its name inside, inputs entering on the left, the output leaving
on the right.

Lecture 2 is a stage deck (decks.json "stage": true; whole-slide figures,
larger type): each diagram is laid out on the box its slide gives it at the
stage scale, 651 units wide (_stage), and _save stops the build when two
texts stand on each other or one leaves the canvas.

The slide of each figure: table_sizes "The Sizes of the Table as CSV,
Compressed and ROOT"; bit_sums "Adding Two Bits: the Four Cases"; gates
"Logical Operations: AND, OR, NOT"; gate_xor "XOR Wired from OR, AND and NOT,
and Its Own Symbol"; half_adder "The Half Adder: an XOR and an AND"; dial
"The 256 Patterns of 8 Bits, Read Unsigned and Signed"; powers_0 … powers_7,
one a click, "Powers of Ten, Each a Tenth of the One Before"; places_0 …
places_7, one a click, "Binary Places, Each Half of the One Before";
doubling_0 … doubling_8, one a click, "0.1 Has No End in Binary";
transistor_switch "A Transistor Is a Switch"; series_parallel "Switches in a
Row Make AND, Side by Side OR"; cycle "The CPU Cycle"; cells (on no slide
since the demo SeekRow took "Memory Is a Row of Numbered Cells"); list_array
"A List Holds Addresses, an Array Holds the Values"; transistors_linear "The
Nine Counts on a Linear Axis"; log_axis "A Logarithmic Axis"; os "What the
Operating System Does".
"""
import json
import math
import os
from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, PathPatch, Rectangle, Wedge
from matplotlib.path import Path

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p2.json").read_text())
SIZES = json.loads((DATA / "p02_sizes.json").read_text())
CHIPS = json.loads((DATA / "p02_transistors.json").read_text())

FG, FG2, DIM = style.FG, style.FG2, style.DIM
OUT = style.C1         # an output, a sum, a value, a switch that is on
CARRY = style.C2
NEGATIVE = style.C3    # the patterns that read as negative numbers
ADDRESS = style.C4
PT = style.PX_PT       # one slide pixel in points

FILL_2 = (846, 320)    # the box of cells, on no slide: a `class: fill` slide with two captions, not staged


def num(key):
    return NUM[key]["value"]


def _same(computed, key, pick=None):
    """Stop if a number drawn here is not the number of p2.json."""
    stored = num(key) if pick is None else pick(num(key))
    if computed != stored:
        raise AssertionError(f"p02_figures: {key} is {stored} in p2.json, computed {computed}")
    return computed


def n(x, decimals=0):
    """A count as the slides write it: 2300, 91 583."""
    return style.thousands(x, decimals)


# ---- drawing helpers (slide pixels) ----------------------------------------------------

def _canvas(size, drawn_h):
    """A diagram canvas of `size` whose drawing was laid out drawn_h pixels
    high: the rows spread over the box, the type and the widths stay. Dots
    and switch contacts are markers, so they stay round."""
    fig, ax = style.diagram(*size)
    ax.set_ylim(drawn_h, 0)
    return fig, ax


# ---- the canvas of a stage deck ----------------------------------------------------------
# Lecture 2 is a stage deck ("stage": true in decks.json): its figure boxes are measured at
# 120 px per inch (scripts/measure-figures.mjs), so a whole-slide box of 868 x 401 px is
# 651 x 301 units here (one unit = 1/90 inch) and text set in units reads a third larger on
# the slide. Every diagram below is laid out on such a box: 651 units wide, and 301 high
# under a title alone, 281 with a caption of one line, 260 with one of two lines.

def _diagram_box(name, w, h):
    """The box the slide gives a diagram, in units: from sizes.json when the
    figure is measured, else w x h (as in p11_figures.py of the Lecture 10
    trial)."""
    if name in style.SIZES:
        return tuple(round(v / style.PX) for v in style.SIZES[name])
    return w, h


def _stage(name, w0, h0):
    """A canvas the size of the box of the figure `name`, for a drawing laid
    out on w0 x h0 units: the drawing is centred in the box and scaled by
    one factor to fit it; text, line widths and markers keep their size.
    (The states of one slide share the box of the first, the only one a
    measurement sees: name it for all of them.)"""
    W, H = _diagram_box(name, w0, h0)
    fig, ax = style.diagram(W, H)
    s = min(W / w0, H / h0)
    ax.set(xlim=(w0 / 2 - W / (2 * s), w0 / 2 + W / (2 * s)),
           ylim=(h0 / 2 + H / (2 * s), h0 / 2 - H / (2 * s)))
    return fig, ax


def _save(fig, name):
    """style.save, after a check that no text leaves the canvas and no two
    texts stand on each other (the type does not shrink with its box)."""
    r = fig.canvas.get_renderer()
    W, H = fig.bbox.width, fig.bbox.height
    boxes = [(t.get_text(), t.get_window_extent(r)) for ax in fig.axes for t in ax.texts
             if t.get_visible() and t.get_text().strip()]
    bad = [f"{s!r} leaves the canvas" for s, b in boxes
           if b.x0 < -0.5 or b.y0 < -0.5 or b.x1 > W + 0.5 or b.y1 > H + 0.5]
    for k, (s, a) in enumerate(boxes):
        for u, b in boxes[k + 1:]:
            dx = min(a.x1, b.x1) - max(a.x0, b.x0)
            dy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if dx > 1 and dy > 0.25 * min(a.height, b.height):
                bad.append(f"{s!r} on {u!r}")
    if bad:
        message = f"p02_figures: {name}: " + "; ".join(bad)
        if os.environ.get("P02_LOOSE"):
            print("  ! " + message)
        else:
            plt.close(fig)
            raise AssertionError(message)
    style.save(fig, name)


def _wire(ax, pts, color=FG, lw=1.8, dashed=False):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw * PT, ls=(0, (4, 3)) if dashed else "-",
            solid_capstyle="round", solid_joinstyle="round", zorder=3)


def _dot(ax, p, color=FG, r=3.4):
    ax.plot(*p, "o", ms=2 * r * PT, mfc=color, mew=0, zorder=5)


def _rect(ax, x, y, w, h, *, fc="none", ec=style.HAIR, lw=1.0, dashed=False, zorder=2):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw * PT,
                           ls=(0, (4, 3)) if dashed else "-", zorder=zorder))


K = 0.5523             # a quarter circle as one Bezier curve
PINS = (0.27, 0.73)    # where the two inputs enter, as shares of the body's height


def _gate(ax, kind, x, y, w=72, h=52, *, size=14):
    """The symbol of a gate with its body's top-left corner at (x, y) and its
    name inside, size units high. Returns (inputs, output): the points where
    wires meet it."""
    mid = y + h / 2
    body = dict(fc=style._tint(FG, 0.07), ec=FG, lw=1.6 * PT, joinstyle="round", zorder=4)
    M, L, C3, C4, Z = Path.MOVETO, Path.LINETO, Path.CURVE3, Path.CURVE4, Path.CLOSEPOLY
    if kind == "AND":
        r = h / 2
        xr = x + w - r
        ax.add_patch(PathPatch(Path(
            [(x, y), (xr, y), (xr + K * r, y), (x + w, mid - K * r), (x + w, mid),
             (x + w, mid + K * r), (xr + K * r, y + h), (xr, y + h), (x, y + h), (x, y)],
            [M, L, C4, C4, C4, C4, C4, C4, L, Z]), **body))
        ins = [(x, y + t * h) for t in PINS]
        out, name_x = (x + w, mid), x + 0.44 * w
    elif kind in ("OR", "XOR"):
        c = 0.24 * w                      # how far the hollow back reaches in
        d = 9 if kind == "XOR" else 0     # XOR: the body stands off a second arc
        x0, wb = x + d, w - d
        ax.add_patch(PathPatch(Path(
            [(x0, y), (x0 + 0.45 * wb, y), (x0 + 0.80 * wb, y + 0.14 * h), (x + w, mid),
             (x0 + 0.80 * wb, y + 0.86 * h), (x0 + 0.45 * wb, y + h), (x0, y + h),
             (x0 + c, mid), (x0, y)],
            [M, C4, C4, C4, C4, C4, C4, C3, C3]), **body))
        if kind == "XOR":
            ax.add_patch(PathPatch(Path([(x, y), (x + c, mid), (x, y + h)], [M, C3, C3]),
                                   fc="none", ec=FG, lw=1.6 * PT, capstyle="round", zorder=4))
        ins = [(x + 2 * t * (1 - t) * c, y + t * h) for t in PINS]
        out, name_x = (x + w, mid), x0 + 0.50 * wb
    elif kind == "NOT":
        r = max(5, h / 9)                 # the bubble grows with a large gate
        ax.add_patch(PathPatch(Path([(x, y), (x + w - 2 * r, mid), (x, y + h), (x, y)],
                                    [M, L, L, Z]), **body))
        ax.add_patch(Circle((x + w - r, mid), r, fc=style.BG, ec=FG, lw=1.6 * PT, zorder=4))
        ins = [(x, mid)]
        out, name_x = (x + w, mid), x + 0.31 * w
    else:
        raise ValueError(kind)
    style.dtext(ax, name_x, mid, kind, size=size, kind="bold", ha="center", va="center", zorder=6)
    return ins, out


def _switch(ax, x, y, w=56, *, closed=False, color=FG, label=None):
    """A switch in a wire, between (x, y) and (x + w, y): open (its arm
    raised) or closed. label: the name of the input that works it."""
    end = (x + w, y) if closed else (x + 0.86 * w, y - 0.46 * w)
    ax.plot([x, end[0]], [y, end[1]], color=color, lw=2.4 * PT, solid_capstyle="round", zorder=4)
    for p in ((x, y), (x + w, y)):
        ax.plot(*p, "o", ms=8 * PT, mfc=style.BG, mec=color, mew=1.6 * PT, zorder=5)
    if label:
        style.dtext(ax, x + w / 2, y - 0.46 * w - 12, label, size=16, kind="bold", ha="center")


def _truth_table(ax, x, y, heads, rows, *, out_color=OUT, dx=26, dy=26):
    """A truth table as text: heads over rows of bits, the last column the
    output, in its colour."""
    xs = [x + k * dx for k in range(len(heads) - 1)] + [x + (len(heads) - 1) * dx + 12]
    for k, head in enumerate(heads):
        style.dtext(ax, xs[k], y, head, size=14, kind="bold", ha="center",
                    color=out_color if k == len(heads) - 1 else FG)
    ax.plot([xs[0] - 14, xs[-1] + 16], [y + 9, y + 9], color=style.HAIR, lw=1 * PT)
    for r, row in enumerate(rows):
        for k, bit in enumerate(row):
            style.dcode(ax, xs[k], y + (r + 1) * dy + 4, str(bit), size=15, ha="center",
                        color=out_color if k == len(row) - 1 else FG,
                        bold=k == len(row) - 1)


BITS = [(0, 0), (0, 1), (1, 0), (1, 1)]
AND = [a & b for a, b in BITS]
OR = [a | b for a, b in BITS]
XOR = [a ^ b for a, b in BITS]


# ---- the table's files -----------------------------------------------------------------

def _table_sizes():
    """Four bars on a linear axis in bytes: the CSV file, the CSV compressed,
    the prediction of four 4-byte numbers a row (hatched) and the ROOT file."""
    rows = _same(SIZES["rows"], "rows")
    csv = _same(SIZES["csv_measured"], "csv_bytes")
    gz = _same(SIZES["csv_gzip_measured"], "csv_gzip6_bytes")
    f32 = _same(SIZES["float32_predicted"], "predicted_float32_bytes")
    root = _same(SIZES["root_measured"], "root_bytes")
    assert f32 == rows * 16 and round(csv / root, 1) == 3.0
    names = ["CSV", "CSV, compressed", "four numbers of 4 bytes a row:\npredicted", "ROOT"]
    values = [csv, gz, f32, root]
    texts = [n(csv), n(gz), f"{n(rows)} × 16 = {n(f32)}", n(root)]
    fig, ax = plt.subplots(figsize=ex.WIDE)
    ys = np.arange(4)[::-1]
    for y, v, text, predicted in zip(ys, values, texts, (False, False, True, False)):
        ax.barh(y, v, height=0.56, color="none" if predicted else OUT, edgecolor=OUT,
                hatch="////" if predicted else None, lw=1.2, zorder=3)
        ax.text(v + 50_000, y, text, color=FG, fontsize=ex.TEXT_PT, ha="left", va="center")
    ax.set_yticks(ys, names, fontsize=ex.TEXT_PT)
    ax.xaxis.set_major_formatter(style.ThousandsFormatter())
    ax.set(xlabel="size (bytes)", xlim=(0, 4_700_000), ylim=(-0.6, 3.6))
    ax.tick_params(axis="y", which="both", left=False, right=False)
    style.save(fig, "viz_p02_table_sizes")


# ---- bits and gates --------------------------------------------------------------------

def _bit_sums():
    """The four cases of adding two bits, written as column additions: the
    sum bit and the carry bit of each."""
    _same(XOR, "xor_table")
    fig, ax = _stage("viz_p02_bit_sums", 651, 281)
    style.dtext(ax, 48, 84, "A", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 48, 140, "B", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 24, 140, "+", size=20, ha="center", va="center")
    style.dtext(ax, 48, 213, "carry", size=16, kind="bold", color=CARRY, ha="center", va="center")
    style.dtext(ax, 48, 235, "sum", size=16, kind="bold", color=OUT, ha="center", va="center")
    for k, (a, b) in enumerate(BITS):
        cx = 164 + k * 137
        carry, total = AND[k], XOR[k]
        assert a + b == 2 * carry + total
        style.dbox(ax, cx - 59, 34, 118, 236, tone=CARRY if carry else None)
        style.dcode(ax, cx + 22, 84, str(a), size=40, bold=True, ha="center", va="center")
        style.dcode(ax, cx + 22, 140, str(b), size=40, bold=True, ha="center", va="center")
        ax.plot([cx - 44, cx + 44], [176, 176], color=FG, lw=1.6 * PT)
        style.dcode(ax, cx - 22, 224, str(carry), size=40, bold=True, ha="center", va="center",
                    color=CARRY if carry else DIM)
        style.dcode(ax, cx + 22, 224, str(total), size=40, bold=True, ha="center", va="center",
                    color=OUT)
        style.dtext(ax, cx, 16, f"{a} + {b} = {a + b}", size=16, color=FG2, ha="center", va="center")
    _save(fig, "viz_p02_bit_sums")


def _gates():
    """The three gates side by side, each on a third of the slide: inputs A
    (and B) on the left, the output on the right in the output's colour."""
    fig, ax = _stage("viz_p02_gates", 651, 301)
    w, h = 118, 86
    y = 150 - h / 2
    for k, kind in enumerate(("AND", "OR", "NOT")):
        left = 5 + k * 217
        ins, out = _gate(ax, kind, left + 56, y, w, h, size=22)
        for (px, py), label in zip(ins, "AB"):
            _wire(ax, [(left + 26, py), (px, py)], lw=2.2)
            style.dtext(ax, left + 10, py, label, size=20, kind="bold", ha="center", va="center")
        _wire(ax, [out, (out[0] + 28, out[1])], color=OUT, lw=2.2)
    _save(fig, "viz_p02_gates")


def _gate_xor():
    """XOR built from OR, AND and NOT as the table of the slide before builds
    it, column by column, and the symbol it gets."""
    assert XOR == [o & (1 - a) for o, a in zip(OR, AND)]
    _same(XOR, "xor_table")
    fig, ax = _stage("viz_p02_gate_xor", 651, 249)
    w, h = 80, 58
    (o1, o2), o_out = _gate(ax, "OR", 128, 14, w, h, size=17)
    (a1, a2), a_out = _gate(ax, "AND", 128, 170, w, h, size=17)
    (n_in,), n_out = _gate(ax, "NOT", 232, 170, 62, h, size=17)
    (f1, f2), f_out = _gate(ax, "AND", 340, 92, w, h, size=17)
    # A and B, each to the OR and to the AND
    style.dtext(ax, 12, o1[1], "A", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 12, o2[1], "B", size=20, kind="bold", ha="center", va="center")
    _wire(ax, [(28, o1[1]), o1])
    _wire(ax, [(28, o2[1]), o2])
    _wire(ax, [(100, o1[1]), (100, a1[1]), a1])
    _wire(ax, [(64, o2[1]), (64, a2[1]), a2])
    _dot(ax, (100, o1[1]))
    _dot(ax, (64, o2[1]))
    _wire(ax, [a_out, n_in])
    _wire(ax, [o_out, (316, o_out[1]), (316, f1[1]), f1])
    _wire(ax, [n_out, (316, n_out[1]), (316, f2[1]), f2])
    _wire(ax, [f_out, (f_out[0] + 22, f_out[1])], color=OUT)
    style.dtext(ax, 466, f_out[1], "=", size=26, ha="center", va="center")
    (x1, x2), x_out = _gate(ax, "XOR", 524, 88, 88, 66, size=17)
    for (px, py), label in zip((x1, x2), "AB"):
        _wire(ax, [(506, py), (px, py)])
        style.dtext(ax, 494, py, label, size=16, kind="bold", ha="center", va="center")
    _wire(ax, [x_out, (x_out[0] + 20, x_out[1])], color=OUT)
    _save(fig, "viz_p02_gate_xor")


def _half_adder():
    """A and B into an XOR, whose output is the sum, and into an AND, whose
    output is the carry."""
    for (a, b), carry, total in zip(BITS, AND, XOR):
        assert a + b == 2 * carry + total
    fig, ax = _stage("viz_p02_half_adder", 651, 301)
    w, h = 118, 86
    (x1, x2), x_out = _gate(ax, "XOR", 296, 40, w, h, size=22)
    (a1, a2), a_out = _gate(ax, "AND", 296, 176, w, h, size=22)
    style.dtext(ax, 100, x1[1], "A", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 100, x2[1], "B", size=20, kind="bold", ha="center", va="center")
    _wire(ax, [(118, x1[1]), x1], lw=2.2)
    _wire(ax, [(118, x2[1]), x2], lw=2.2)
    _wire(ax, [(240, x1[1]), (240, a1[1]), a1], lw=2.2)
    _wire(ax, [(186, x2[1]), (186, a2[1]), a2], lw=2.2)
    _dot(ax, (240, x1[1]), r=4.2)
    _dot(ax, (186, x2[1]), r=4.2)
    _wire(ax, [x_out, (x_out[0] + 62, x_out[1])], color=OUT, lw=2.2)
    _wire(ax, [a_out, (a_out[0] + 62, a_out[1])], color=CARRY, lw=2.2)
    style.dtext(ax, x_out[0] + 74, x_out[1], "sum", size=20, kind="bold", color=OUT, va="center")
    style.dtext(ax, a_out[0] + 74, a_out[1], "carry", size=20, kind="bold", color=CARRY,
                va="center")
    _save(fig, "viz_p02_half_adder")


def _dial():
    """The 256 patterns of 8 bits on a circle, read twice: outside as 0 to
    255, inside as 0 to 127 and then −128 to −1. The step from 127 to 128
    is the overflow of the slide after it."""
    _same("10000000", "add_127_1_in_8bits", pick=lambda v: v["bits"])
    _same(128 - 256, "signed_127_plus_1")
    fig, ax = _stage("viz_p02_dial", 651, 301)
    cx, cy, r = 325, 150, 94

    def at(k, radius):
        t = 2 * math.pi * k / 256
        return cx + radius * math.sin(t), cy - radius * math.cos(t)

    ring = 9
    # matplotlib's angles run anticlockwise from the x axis, on a y-down canvas clockwise
    ax.add_patch(Wedge((cx, cy), r, -90, 90, width=ring, fc=OUT, ec="none"))
    ax.add_patch(Wedge((cx, cy), r, 90, 270, width=ring, fc=NEGATIVE, ec="none"))
    for k in range(256):
        long = k % 16 == 0
        ax.plot(*zip(at(k, r - ring - (7 if long else 3)), at(k, r - ring)),
                color=FG if long else DIM, lw=(1.2 if long else 0.6) * PT)
    marks = [  # k, outside: dx, dy, ha
        (0, 12, -30, "left"), (64, 14, 0, "left"), (127, 24, 30, "left"),
        (128, -24, 30, "right"), (192, -14, 0, "right"), (255, -10, -30, "right")]
    for k, dx, dy, ha in marks:
        x, y = at(k, r)
        signed = k if k < 128 else k - 256
        colour = NEGATIVE if k >= 128 else OUT
        tx, ty = at(k, r + 6)
        if k in (127, 128):               # a leader: the label stands off its tick
            ax.plot([tx, x + dx * 0.8], [ty, y + dy * 0.62], color=DIM, lw=0.8 * PT)
        tx, ty = x + dx, y + dy
        style.dtext(ax, tx, ty - 9, str(k), size=16, kind="bold", ha=ha, va="center")
        style.dcode(ax, tx, ty + 9, f"{k:08b}", size=14, ha=ha, va="center", color=FG2)
        ix, iy = at(k, r - ring - (24 if k in (0, 64, 192) else 28))
        if k == 127:
            ix, iy = ix + 16, iy - 6
        elif k == 128:
            ix, iy = ix - 22, iy - 6
        elif k == 255:
            ix, iy = ix - 16, iy + 4
        elif k == 0:
            ix, iy = ix + 14, iy + 4
        elif k == 192:
            ix = ix + 6
        style.dtext(ax, ix, iy, style.thousands(signed), size=15, kind="bold", color=colour,
                    ha="center", va="center")
    # the overflow: one step on, from 127 to 128
    a, b = at(121, r + 20), at(134, r + 20)
    style.darrow(ax, a, b, tone=style.WARN, rad=-0.35, head=8)
    style.dtext(ax, cx, cy + r + 38, "+ 1", size=16, kind="bold", color=style.WARN,
                ha="center", va="center")
    # what the two rings are, beside the dial
    style.dtext(ax, 12, 20, "outside: unsigned", size=16, va="center")
    style.dtext(ax, 12, 44, "inside: signed", size=16, va="center", color=FG2)
    _save(fig, "viz_p02_dial")


# ---- powers, binary places, doubling ---------------------------------------------------

def _power(ax, x, y, base, k, size=38):
    """base with its exponent k as large text, the pair centred on x."""
    left = x + (0.16 * size if base == "10" else -0.1 * size)
    style.dtext(ax, left, y, base, size=size, kind="bold", ha="right")
    style.dtext(ax, left + 2, y - 0.42 * size, f"{style.MINUS if k < 0 else ''}{abs(k)}",
                size=0.68 * size, kind="bold")


def _steps(ax, x0, x1, y_top, y_bottom, by, last):
    """Between two powers: 1 comes off the power (above), the value is divided
    (below). The step just taken is in the colour of an output."""
    tone = OUT if last else FG2
    mid, dx = (x0 + x1) / 2, 0.3 * (x1 - x0)
    for y, bend, text in ((y_top, 0.45, f"{style.MINUS} 1"), (y_bottom, -0.45, f"÷ {by}")):
        style.darrow(ax, (mid - dx, y), (mid + dx, y), tone=tone, lw=1.8, rad=-bend)
        style.dtext(ax, mid, y - 24 if bend > 0 else y + 25, text, size=17, color=tone, ha="center",
                    va="center")


def _powers(state):
    """10³ to 10⁻⁴, one a click: the value divided by ten, 1 off the power."""
    name = f"viz_p02_powers_{state}"
    fig, ax = _stage("viz_p02_powers_0", 651, 270)
    value, xs = Fraction(1000), [54 + 78 * k for k in range(8)]
    for k in range(state + 1):
        power = 3 - k
        assert value == Fraction(10) ** power
        _power(ax, xs[k], 126, "10", power, size=32)
        style.dtext(ax, xs[k], 164, f"{float(value):g}" if power else "1", size=20, color=OUT, ha="center",
                    va="center")
        if k:
            _steps(ax, xs[k - 1], xs[k], 66, 190, 10, k == state)
        value /= 10
    style.dtext(ax, xs[0], 250, "10 × 10 × 10", size=16, ha="center", va="center")
    _save(fig, name)


def _places(state):
    """The places of a binary number from 2⁰ to 2⁻⁴, one a click, each half of
    the one before; then three numbers, a click each, their ones added up."""
    name = f"viz_p02_places_{state}"
    fig, ax = _stage("viz_p02_places_0", 651, 262)
    stored = num("binary_places")
    xs = [96 + 58 * k for k in range(5)]
    shown = min(state, 4)
    for k in range(shown + 1):
        value = Fraction(1, 2 ** k)
        assert k == 0 or stored[f"2^-{k}"] == float(value)
        _power(ax, xs[k], 74, "2", -k, size=30)
        style.dtext(ax, xs[k], 103, f"{float(value):g}", size=17, color=OUT, ha="center", va="center")
        if k:
            _steps(ax, xs[k - 1], xs[k], 36, 124, 2, k == state)
    if state >= 5:
        ax.plot([8, 643], [164, 164], color=style.HAIR, lw=1 * PT)
        style.dtext(ax, 8, 184, "in binary", size=16, color=FG2, va="center")
    rows = (("0.101", num("binary_0p101")), ("0.11", num("binary_0p11")),
            (num("mass0_first5_digits"), num("mass0_first5_value")))
    for r, (text, total) in enumerate(rows[:max(0, state - 4)]):
        y = 184 + 28 * r
        whole, frac = text.split(".")
        parts = []
        for k, bit in enumerate(whole + frac):
            style.dcode(ax, xs[k], y, bit, size=24, bold=bit == "1", color=FG if bit == "1" else FG2,
                        ha="center", va="center")
            if bit == "1":
                parts.append(Fraction(1, 2 ** k))
        style.dcode(ax, (xs[0] + xs[1]) / 2, y, ".", size=24, bold=True, ha="center", va="center")
        assert float(sum(parts)) == total
        style.dtext(ax, 360, y, " + ".join(f"{float(p):g}" for p in parts), size=17, va="center")
        style.dtext(ax, 568, y, f"= {total:g}", size=17, kind="bold", color=OUT, va="center")
    _save(fig, name)


def _doubling(state):
    """The digits after the binary point, found by doubling, one row a click:
    0.625 ends after three; 0.1 keeps 0.2 in its fifth row, which is where its
    second row began, so the digits 0011 repeat. A digit is in the colour of an
    output, the value kept for the next row in the colour of a carry."""
    left, right = num("doubling_0p625"), num("doubling_0p1")
    assert [t[2] for t in left] == [1, 0, 1] and left[-1][3] == 0
    assert [t[2] for t in right] == [0, 0, 0, 1, 1] and right[4][3] == right[1][0] == 0.2
    name = f"viz_p02_doubling_{state}"
    fig, ax = _stage("viz_p02_doubling_0", 651, 222)
    y0, dy = 44, 28

    def column(x, start, rows, shown, back=False):
        style.dtext(ax, x, 14, start, size=18, kind="bold", va="center")
        if shown:
            style.dtext(ax, x + 172, 14, "digit", size=14, color=FG2, ha="center", va="center")
            style.dtext(ax, x + 202, 14, "keep", size=14, color=FG2, va="center")
        for k, (kept, doubled, digit, rest) in enumerate(rows[:shown]):
            y = y0 + k * dy
            again = back and k == 1
            style.dcode(ax, x + 46, y, f"{kept}", size=16, ha="right", va="center",
                        color=CARRY if k or again else FG, bold=again)
            style.dcode(ax, x + 52, y, f"× 2 = {doubled}", size=16, va="center")
            style.dcode(ax, x + 172, y, str(digit), size=16, bold=True, color=OUT, ha="center",
                        va="center")
            style.dcode(ax, x + 202, y, f"{rest:g}", size=16, color=CARRY, va="center",
                        bold=back and k == 4)
        digits = "".join(str(t[2]) for t in rows[:shown])
        return digits

    d = column(8, "0.625", left, min(state + 1, 3))
    style.dcode(ax, 8, 204, f"0.625 in binary: 0.{d}" + ("" if len(d) == 3 else "…"), size=16, bold=True, va="center")
    ax.plot([262, 262], [6, 214], color=style.HAIR, lw=1 * PT)
    x = 296
    shown = max(0, state - 2)
    d = column(x, "0.1", right, min(shown, 5), back=state == 8)
    if shown:
        text = "0.0 0011 0011 0011 …" if state == 8 else f"0.{d[:1]} {d[1:]}…".replace(" …", "…")
        style.dcode(ax, x, 204, f"0.1 in binary: {text}", size=16, bold=True, va="center")
    if state == 8:
        # from the 0.2 kept in row 5 back to the 0.2 that starts row 2
        y2, y5 = y0 + dy, y0 + 4 * dy
        low, side = y5 + 19, x - 16
        _wire(ax, [(x + 216, y5 + 11), (x + 216, low), (side, low), (side, y2), (side + 8, y2)],
              color=CARRY)
        style.darrow(ax, (side + 6, y2), (x + 12, y2), tone=CARRY, lw=1.8)
        style.dtext(ax, x + 252, y5 - 10, "0.2 again:", size=15, color=CARRY, va="center")
        style.dtext(ax, x + 252, y5 + 10, "rows 2–5", size=15, color=CARRY, va="center")
    _save(fig, name)


# ---- transistors -----------------------------------------------------------------------

def _transistor_switch():
    """A transistor off and on: source, gate, drain; 0 V on the gate, no
    current, a 0; 1 V, current from source to drain, a 1. Under each the
    switch it stands for."""
    fig, ax = _stage("viz_p02_transistor_switch", 651, 262)
    for cx, on in ((163, False), (488, True)):
        colour = OUT if on else DIM
        volts = "1 V" if on else "0 V"
        # the gate and its lead
        _wire(ax, [(cx, 10), (cx, 38)], color=colour)
        style.dtext(ax, cx + 12, 20, f"{volts} on the gate", size=16, kind="bold",
                    color=OUT if on else FG, va="center")
        style.dbox(ax, cx - 50, 38, 100, 36, "gate", tone=OUT if on else None, size=16, r=3)
        _rect(ax, cx - 50, 76, 100, 6, fc=style._tint(FG, 0.22), ec="none")
        # the silicon: source, the channel under the gate, drain
        _rect(ax, cx - 126, 82, 252, 66, fc=style._tint(FG, 0.04))
        for x0, name in ((cx - 126, "source"), (cx + 50, "drain")):
            _rect(ax, x0, 82, 76, 40, fc=style._tint(FG, 0.10))
            style.dtext(ax, x0 + 38, 102, name, size=16, kind="bold", ha="center", va="center")
        _rect(ax, cx - 50, 82, 100, 15, fc=style._tint(OUT, 0.5) if on else "none",
              ec=OUT if on else DIM, lw=1.2, dashed=not on, zorder=3)
        # the leads and the current
        if on:
            style.darrow(ax, (cx - 154, 102), (cx - 128, 102), tone=OUT, lw=2)
            style.darrow(ax, (cx + 126, 102), (cx + 154, 102), tone=OUT, lw=2)
            style.darrow(ax, (cx - 40, 89.5), (cx + 44, 89.5), tone=FG, lw=1.4, head=7)
        else:
            _wire(ax, [(cx - 154, 102), (cx - 126, 102)], color=DIM)
            _wire(ax, [(cx + 126, 102), (cx + 154, 102)], color=DIM)
        style.dtext(ax, cx, 172, "current flows from source to drain" if on else "no current",
                    size=16, ha="center", va="center", color=FG)
        # the switch it stands for
        _wire(ax, [(cx - 140, 232), (cx - 104, 232)], color=colour)
        _switch(ax, cx - 104, 232, 50, closed=on, color=colour)
        _wire(ax, [(cx - 54, 232), (cx - 18, 232)], color=colour)
        style.dtext(ax, cx, 232, "switch on: a 1" if on else "switch off: a 0", size=16,
                    kind="bold", color=OUT if on else FG, va="center")
    ax.plot([325.5, 325.5], [6, 256], color=style.HAIR, lw=1 * PT)
    _save(fig, "viz_p02_transistor_switch")


def _series_parallel():
    """Two switches in a row pass current only when both are on (AND); two
    side by side when either is on (OR). Beside each its truth table."""
    assert AND == [0, 0, 0, 1] and OR == [0, 1, 1, 1]
    fig, ax = _stage("viz_p02_series_parallel", 651, 240)
    w = 44                                # a switch
    # in a row
    style.dtext(ax, 6, 16, "in a row: AND", size=18, kind="bold", va="center")
    y = 128
    style.dtext(ax, 6, y, "1 V", size=15, color=FG2, va="center")
    _wire(ax, [(34, y), (46, y)])
    _switch(ax, 46, y, w, label="A")
    _wire(ax, [(90, y), (104, y)])
    _switch(ax, 104, y, w, label="B")
    _wire(ax, [(148, y), (158, y)])
    style.darrow(ax, (158, y), (182, y), tone=OUT)
    style.dtext(ax, 188, y, "out", size=16, kind="bold", color=OUT, va="center")
    style.dtext(ax, 6, 224, "current only when both are on", size=15, color=FG2, va="center")
    _truth_table(ax, 240, 74, ("A", "B", "out"), [(a, b, o) for (a, b), o in zip(BITS, AND)])
    # side by side
    ox = 325.5
    ax.plot([ox, ox], [6, 234], color=style.HAIR, lw=1 * PT)
    style.dtext(ax, ox + 10, 16, "side by side: OR", size=18, kind="bold", va="center")
    ya, yb = 98, 162
    mid = (ya + yb) / 2
    style.dtext(ax, ox + 10, mid, "1 V", size=15, color=FG2, va="center")
    _wire(ax, [(ox + 38, mid), (ox + 52, mid)])
    for yy, label in ((ya, "A"), (yb, "B")):
        _wire(ax, [(ox + 52, mid), (ox + 52, yy), (ox + 72, yy)])
        _switch(ax, ox + 72, yy, w, label=label)
        _wire(ax, [(ox + 116, yy), (ox + 136, yy), (ox + 136, mid)])
    _dot(ax, (ox + 52, mid))
    _dot(ax, (ox + 136, mid))
    _wire(ax, [(ox + 136, mid), (ox + 158, mid)])
    style.darrow(ax, (ox + 158, mid), (ox + 182, mid), tone=OUT)
    style.dtext(ax, ox + 188, mid, "out", size=16, kind="bold", color=OUT, va="center")
    style.dtext(ax, ox + 10, 224, "current when either is on", size=15, color=FG2, va="center")
    _truth_table(ax, ox + 240, 74, ("A", "B", "out"), [(a, b, o) for (a, b), o in zip(BITS, OR)])
    _save(fig, "viz_p02_series_parallel")


# ---- the processor and memory ----------------------------------------------------------

def _cycle():
    """Fetch, decode, execute: three boxes in a row, and the way back from
    the last to the first."""
    fig, ax = _stage("viz_p02_cycle", 651, 270)
    w, h, top = 194, 104, 34
    boxes = (("Fetch", ("read the next", "instruction from memory")),
             ("Decode", ("which operation,", "on which cell")),
             ("Execute", ("run it", "through the gates")))
    xs = [4 + k * (w + 30) for k in range(3)]
    for x, (name, lines) in zip(xs, boxes):
        style.dbox(ax, x, top, w, h, tone=OUT)
        style.dtext(ax, x + w / 2, top + 26, name, size=20, kind="bold", ha="center", va="center")
        for k, line in enumerate(lines):
            style.dtext(ax, x + w / 2, top + 58 + 21 * k, line, size=15, color=FG2, ha="center",
                        va="center")
    mid = top + h / 2
    for x in xs[:2]:
        style.darrow(ax, (x + w + 3, mid), (x + w + 27, mid), lw=2, head=10)
    # back to the start: the cycle runs again
    low = top + h + 58
    a, b = xs[2] + w / 2, xs[0] + w / 2
    _wire(ax, [(a, top + h + 3), (a, low), (b, low), (b, top + h + 14)], color=style.ACCENT, lw=2)
    style.darrow(ax, (b, top + h + 16), (b, top + h + 3), lw=2, head=10)
    style.dtext(ax, (a + b) / 2, low + 22, "one instruction each time round", size=16, color=FG2,
                ha="center", va="center")
    _save(fig, "viz_p02_cycle")


def _cells():
    """Memory as a strip of 4-byte cells: the byte number of each above it,
    the first four masses inside, the last cell of the 91 583."""
    rows = _same(SIZES["rows"], "rows")
    masses = num("cells_first_masses")
    last = (rows - 1) * 4
    total = _same(rows * 4, "by_hand_4")
    assert (1000 - 1) * 4 == num("cell_of_mass_1000")
    fig, ax = _canvas(FILL_2, 285)
    w, h, y = 150, 62, 96
    cells = [(28 + k * w, k * 4, masses[k], f"mass {k + 1}") for k in range(4)]
    cells.append((846 - 28 - w, last, None, f"mass {n(rows)}"))
    for x, byte, value, name in cells:
        _rect(ax, x, y, w, h, fc=style._tint(OUT, 0.10), ec=OUT, lw=1.6)
        for k in (1, 2, 3):
            ax.plot([x + k * w / 4] * 2, [y + h - 9, y + h], color=OUT, lw=1 * PT)
        ax.plot([x, x], [y - 14, y], color=ADDRESS, lw=1.2 * PT)
        style.dcode(ax, x, y - 22, n(byte), size=15, bold=True, color=ADDRESS,
                    ha="left" if byte == 0 else "center")
        if value:
            style.dcode(ax, x + w / 2, y + h / 2 - 3, value, size=16, ha="center", va="center")
        style.dtext(ax, x + w / 2, y + h + 22, name, size=15, color=FG2, ha="center", va="center")
    style.dtext(ax, 28 + 4 * w + (846 - 56 - 5 * w) / 2, y + h / 2, "…", size=26, color=FG2,
                ha="center", va="center")
    style.dtext(ax, 28, y - 54, "byte number", size=15, kind="bold", color=ADDRESS, va="center")
    # one cell is four bytes
    bx, by = 28, y + h + 46
    ax.plot([bx, bx, bx + w, bx + w], [by - 6, by, by, by - 6], color=FG2, lw=1.2 * PT)
    style.dtext(ax, bx + w / 2, by + 16, "4 bytes", size=15, ha="center", va="center")
    style.dtext(ax, 846 - 28, by + 16, f"{n(rows)} cells × 4 bytes = {n(total)} bytes", size=16,
                ha="right", va="center")
    style.save(fig, "viz_p02_cells")


def _list_array():
    """A Python list: a strip of addresses, each leading to an object of 24
    bytes somewhere in memory. An array: one strip of the values."""
    rows = _same(SIZES["rows"], "rows")
    masses = num("cells_first_masses")
    in_list, one = num("py_list_bytes"), num("py_float_bytes")
    items = _same(rows * one, "py_items_bytes")
    total = _same(in_list + items, "py_list_total")
    array = num("py_array_d_bytes")
    assert round(total / rows, 2) == num("py_bytes_per_mass") and array // rows == 8
    fig, ax = _stage("viz_p02_list_array", 651, 262)
    x0 = 128                              # where the strips start, right of the names
    # the list
    style.dtext(ax, 6, 22, "list", size=18, kind="bold", va="center")
    style.dtext(ax, 6, 46, f"{n(total)} bytes", size=15, color=FG2, va="center")
    cw, ch, cy = 40, 32, 12
    ow, oy, oh, vw = 122, 92, 36, 84
    where = [2, 0, 3, 1]                  # the objects lie in no order
    for k in range(4):
        x = x0 + k * cw
        _rect(ax, x, cy, cw, ch, fc=style._tint(ADDRESS, 0.12), ec=ADDRESS, lw=1.6)
        _dot(ax, (x + cw / 2, cy + ch / 2), ADDRESS, r=4)
        xo = x0 + where[k] * (ow + 7)
        style.darrow(ax, (x + cw / 2, cy + ch / 2), (xo + 0.3 * ow, oy - 2), tone=ADDRESS,
                     lw=1.4, head=8)
        _rect(ax, xo, oy, ow, oh, fc=style._tint(FG, 0.04))
        _rect(ax, xo, oy, vw, oh, fc=style._tint(OUT, 0.10), ec=OUT, lw=1.6, zorder=3)
        style.dcode(ax, xo + vw / 2, oy + oh / 2 - 2, masses[k], size=14, ha="center", va="center")
        style.dtext(ax, xo + vw + (ow - vw) / 2, oy + oh / 2, "label", size=13, color=FG2,
                    ha="center", va="center")
    style.dtext(ax, x0 + 4 * cw + 6, cy + ch / 2, "…", size=22, color=FG2, va="center")
    by_hand = _same(rows * 8, "by_hand_8")
    style.dtext(ax, x0 + 4 * cw + 26, cy + ch / 2 - 11,
                f"{n(rows)} addresses × 8 bytes = {n(by_hand)} bytes", size=15, color=ADDRESS,
                va="center")
    style.dtext(ax, x0 + 4 * cw + 26, cy + ch / 2 + 11, f"with its spare room: {n(in_list)} bytes",
                size=15, color=ADDRESS, va="center")
    style.dtext(ax, x0, oy + oh + 22,
                f"{n(rows)} objects × {one} bytes (8 of value, 16 of label) = {n(items)} bytes",
                size=15, va="center")
    ax.plot([6, 645], [178, 178], color=style.HAIR, lw=1 * PT)
    # the array
    style.dtext(ax, 6, 208, "array", size=18, kind="bold", va="center")
    style.dtext(ax, 6, 232, f"{n(array)} bytes", size=15, color=FG2, va="center")
    aw, ay = 84, 200
    for k in range(4):
        x = x0 + k * aw
        _rect(ax, x, ay, aw, oh, fc=style._tint(OUT, 0.10), ec=OUT, lw=1.6)
        style.dcode(ax, x + aw / 2, ay + oh / 2 - 2, masses[k], size=14, ha="center", va="center")
    style.dtext(ax, x0 + 4 * aw + 8, ay + oh / 2, "…", size=22, color=FG2, va="center")
    style.dtext(ax, x0 + 4 * aw + 36, ay + oh / 2 - 11, f"{n(rows)} values,", size=15, color=OUT,
                va="center")
    style.dtext(ax, x0 + 4 * aw + 36, ay + oh / 2 + 11, "8 bytes each", size=15, color=OUT,
                va="center")
    _save(fig, "viz_p02_list_array")


# ---- transistor counts -----------------------------------------------------------------

YEARS = np.array(CHIPS["year"], float)
COUNTS = np.array(CHIPS["transistors"], float)
AXIS_TOP = 220e9                         # the linear axis of the slide: 0 to 220 billion
LIN_TICKS = [0, 50e9, 100e9, 150e9, 200e9]
T_LABEL = "transistors per package"


def _check_counts():
    for name, count in zip(CHIPS["names"], CHIPS["transistors"]):
        key = "chip_" + name.split(" (")[0].lower().replace(" ", "_")
        _same(count, key)
    _same(int((COUNTS < 0.01 * AXIS_TOP).sum()), "tr_points_below_1pct_of_axis")
    _same(round(100 * 291e6 / AXIS_TOP, 3), "tr_core2_share_of_axis_pct")
    _same(round(math.log10(COUNTS.max() / COUNTS.min()), 2), "tr_tenfold_steps")


def _transistors_linear():
    """The nine counts against the year on a linear axis from 0 to 220
    billion: six of them cannot be told from zero."""
    _check_counts()
    fig, ax = plt.subplots(figsize=(9.28, 3.85))     # the box of its slide, 846 x 358 px
    ax.plot(YEARS, COUNTS / 1e9, "o", color=FG, ms=7, zorder=5, clip_on=False)
    notes = {"Nvidia H100": ("H100", -9, 0, "right", "center"),
             "Apple M2 Pro": ("M2 Pro", -9, -2, "right", "center"),
             "Nvidia B200 (two dies)": ("B200 (two dies)", -9, 0, "right", "center")}
    for name, year, count in zip(CHIPS["names"], YEARS, COUNTS):
        if name in notes:
            text, dx, dy, ha, va = notes[name]
            ax.annotate(text, xy=(year, count / 1e9), xytext=(dx, dy), textcoords="offset points",
                        color=FG, fontsize=ex.TEXT_PT, ha=ha, va=va)
    ax.set_yticks([t / 1e9 for t in LIN_TICKS])
    ax.set(xlabel="year", ylabel=f"{T_LABEL} (billions)", xlim=(1967, 2028),
           ylim=(0, AXIS_TOP / 1e9))
    style.save(fig, "viz_p02_transistors_linear")


def _log_axis():
    """The nine counts on the linear axis of the slide before and on a
    logarithmic one: 2300 between 10³ and 10⁴, 208 billion between 10¹¹ and
    10¹², about 8 tenfold steps apart."""
    _check_counts()
    first, last = int(np.argmin(COUNTS)), int(np.argmax(COUNTS))
    assert COUNTS[first] == 2300 and COUNTS[last] == 208e9
    assert 1e3 < COUNTS[first] < 1e4 and 1e11 < COUNTS[last] < 1e12
    pentium = CHIPS["names"].index("Intel Pentium")       # halfway from 10⁶ to 10⁷
    assert num("tr_pentium_between_marks_pct")["log"] == 49 and COUNTS[pentium] == 3.1e6
    fig = ex.log_axis(
        COUNTS, {first: n(COUNTS[first]), pentium: "3.1 million", last: f"{COUNTS[last] / 1e9:.0f} billion"},
        label=T_LABEL, lin_max=AXIS_TOP, lin_ticks=LIN_TICKS,
        lin_tick_labels=["0"] + [f"{t / 1e9:.0f} billion" for t in LIN_TICKS[1:]],
        decades=(3, 12), names={3: "thousand", 6: "million", 9: "billion"}, step=7,
        size=ex.WIDE)                     # the whole slide under its title (sizes.json)
    style.save(fig, "viz_p02_log_axis")


# ---- the operating system --------------------------------------------------------------

def _os():
    """Three layers: programs, the operating system with its four jobs, the
    hardware. A program asks the operating system; only it touches the
    hardware."""
    fig, ax = _stage("viz_p02_os", 651, 262)
    style.dtext(ax, 4, 30, "programs", size=16, kind="bold", va="center")
    for k, name in enumerate(("an editor", "a browser", "Python")):
        x = 120 + k * 178
        style.dbox(ax, x, 6, 160, 48, name)
        style.darrow(ax, (x + 80, 56), (x + 80, 88), lw=1.8)
    style.dbox(ax, 4, 90, 643, 84, tone=OUT)
    style.dtext(ax, 325.5, 116, "operating system: macOS, Windows, Linux", size=18, kind="bold",
                ha="center", va="center")
    style.dtext(ax, 325.5, 148,
                "shares the cores  ·  hands out memory  ·  keeps the files  ·  "
                "guards who may do what", size=15, ha="center", va="center")
    style.dtext(ax, 4, 232, "hardware", size=16, kind="bold", va="center")
    for k, name in enumerate(("CPU", "memory", "storage", "network")):
        x = 110 + k * 136
        style.dbox(ax, x, 208, 124, 48, name)
        style.darrow(ax, (x + 62, 176), (x + 62, 206), lw=1.8)
    _save(fig, "viz_p02_os")


FIGURES = {
    "viz_p02_table_sizes": _table_sizes,
    "viz_p02_bit_sums": _bit_sums,
    "viz_p02_gates": _gates,
    "viz_p02_gate_xor": _gate_xor,
    "viz_p02_half_adder": _half_adder,
    "viz_p02_dial": _dial,
    **{f"viz_p02_powers_{k}": (lambda k=k: _powers(k)) for k in range(8)},
    **{f"viz_p02_places_{k}": (lambda k=k: _places(k)) for k in range(8)},
    **{f"viz_p02_doubling_{k}": (lambda k=k: _doubling(k)) for k in range(9)},
    "viz_p02_transistor_switch": _transistor_switch,
    "viz_p02_series_parallel": _series_parallel,
    "viz_p02_cycle": _cycle,
    "viz_p02_cells": _cells,
    "viz_p02_list_array": _list_array,
    "viz_p02_transistors_linear": _transistors_linear,
    "viz_p02_log_axis": _log_axis,
    "viz_p02_os": _os,
}
