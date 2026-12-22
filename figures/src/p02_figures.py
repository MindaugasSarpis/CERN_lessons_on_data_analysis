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

One gate drawing (_gate) serves the five gate figures and the adder: the
usual symbol with its name inside, inputs entering on the left, the output
leaving on the right.

The slide of each figure: table_sizes "The Sizes of the Table as CSV,
Compressed and ROOT"; bit_sums "Adding Two Bits: the Four Cases"; gate_and,
gate_or, gate_not "Logical Operations: AND, OR, NOT"; gate_xor "Exactly One
of Two Inputs: XOR"; half_adder "The Half Adder"; dial "Overflow: 127 + 1 in
8 Bits"; powers_0 … powers_7, one a click, "Powers of Ten, Each a Tenth of the
One Before"; places_0 … places_7, one a click, "Binary Places, Each Half of
the One Before"; doubling_0 … doubling_8, one a click, "0.1 Has No End in Binary";
transistor_switch "A Transistor Is a Switch"; series_parallel
"Switches in a Row Make AND, Side by Side OR"; cycle "The CPU Cycle"; cells
"Memory Is a Row of Numbered Cells"; list_array "A List Holds Addresses, an
Array Holds the Values"; transistors_linear "The Nine Counts on a Linear
Axis"; log_axis "A Logarithmic Axis"; os "What the Operating System Does".
"""
import json
import math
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

FILL = (846, 358)      # the box of a `class: fill` slide with a caption over the figure
FILL_2 = (846, 320)    # ... and a second caption under it
SIDE_PX = (554, 383)   # the figure column of a grid-side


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


def _gate(ax, kind, x, y, w=72, h=52):
    """The symbol of a gate with its body's top-left corner at (x, y) and its
    name inside. Returns (inputs, output): the points where wires meet it."""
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
        r = 5
        ax.add_patch(PathPatch(Path([(x, y), (x + w - 2 * r, mid), (x, y + h), (x, y)],
                                    [M, L, L, Z]), **body))
        ax.add_patch(Circle((x + w - r, mid), r, fc=style.BG, ec=FG, lw=1.6 * PT, zorder=4))
        ins = [(x, mid)]
        out, name_x = (x + w, mid), x + 0.31 * w
    else:
        raise ValueError(kind)
    style.dtext(ax, name_x, mid, kind, size=14, kind="bold", ha="center", va="center", zorder=6)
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


def _truth_table(ax, x, y, heads, rows, *, out_color=OUT, dx=32, dy=26):
    """A truth table as text: heads over rows of bits, the last column the
    output, in its colour."""
    xs = [x + k * dx for k in range(len(heads) - 1)] + [x + (len(heads) - 1) * dx + 12]
    for k, head in enumerate(heads):
        style.dtext(ax, xs[k], y, head, size=14, kind="bold", ha="center",
                    color=out_color if k == len(heads) - 1 else FG)
    ax.plot([xs[0] - 14, xs[-1] + 22], [y + 9, y + 9], color=style.HAIR, lw=1 * PT)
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
    fig, ax = _canvas(FILL, 315)
    style.dtext(ax, 60, 92, "A", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 60, 150, "B", size=20, kind="bold", ha="center", va="center")
    style.dtext(ax, 38, 150, "+", size=20, ha="center", va="center")
    style.dtext(ax, 60, 224, "carry", size=16, kind="bold", color=CARRY, ha="center", va="center")
    style.dtext(ax, 60, 246, "sum", size=16, kind="bold", color=OUT, ha="center", va="center")
    for k, (a, b) in enumerate(BITS):
        cx = 205 + k * 180
        carry, total = AND[k], XOR[k]
        assert a + b == 2 * carry + total
        style.dbox(ax, cx - 74, 44, 148, 232, tone=CARRY if carry else None)
        style.dcode(ax, cx + 24, 92, str(a), size=40, bold=True, ha="center", va="center")
        style.dcode(ax, cx + 24, 150, str(b), size=40, bold=True, ha="center", va="center")
        ax.plot([cx - 50, cx + 50], [184, 184], color=FG, lw=1.6 * PT)
        style.dcode(ax, cx - 24, 232, str(carry), size=40, bold=True, ha="center", va="center",
                    color=CARRY if carry else DIM)
        style.dcode(ax, cx + 24, 232, str(total), size=40, bold=True, ha="center", va="center",
                    color=OUT)
        style.dtext(ax, cx, 26, f"{a} + {b} = {a + b}", size=16, color=FG2, ha="center", va="center")
    style.save(fig, "viz_p02_bit_sums")


def _one_gate(kind, name):
    """One gate over its truth table in a card: inputs A (and B) on the left,
    the output on the right in the output's colour."""
    fig, ax = style.diagram(231, 100)
    x, y = 84, 24
    ins, out = _gate(ax, kind, x, y)
    for (px, py), label in zip(ins, "AB"):
        _wire(ax, [(38, py), (px, py)])
        style.dtext(ax, 24, py, label, size=16, kind="bold", ha="center", va="center")
    _wire(ax, [out, (out[0] + 46, out[1])], color=OUT)
    style.save(fig, name)


def _gate_xor():
    """XOR built from OR, AND and NOT as the slide's table builds it, column
    by column, and the symbol it gets."""
    assert XOR == [o & (1 - a) for o, a in zip(OR, AND)]
    _same(XOR, "xor_table")
    fig, ax = style.diagram(541, 200)
    w, h = 62, 46
    (o1, o2), o_out = _gate(ax, "OR", 110, 22, w, h)
    (a1, a2), a_out = _gate(ax, "AND", 110, 122, w, h)
    (n_in,), n_out = _gate(ax, "NOT", 200, 122, 50, h)
    (f1, f2), f_out = _gate(ax, "AND", 290, 70, w, h)
    # A and B, each to the OR and to the AND
    style.dtext(ax, 18, o1[1], "A", size=16, kind="bold", ha="center", va="center")
    style.dtext(ax, 18, o2[1], "B", size=16, kind="bold", ha="center", va="center")
    _wire(ax, [(32, o1[1]), o1])
    _wire(ax, [(32, o2[1]), o2])
    _wire(ax, [(84, o1[1]), (84, a1[1]), a1])
    _wire(ax, [(58, o2[1]), (58, a2[1]), a2])
    _dot(ax, (84, o1[1]))
    _dot(ax, (58, o2[1]))
    _wire(ax, [a_out, n_in])
    _wire(ax, [o_out, (262, o_out[1]), (262, f1[1]), f1])
    _wire(ax, [n_out, (262, n_out[1]), (262, f2[1]), f2])
    _wire(ax, [f_out, (f_out[0] + 26, f_out[1])], color=OUT)
    style.dtext(ax, 398, f_out[1], "=", size=22, ha="center", va="center")
    (x1, x2), x_out = _gate(ax, "XOR", 446, 67, 70, 52)
    for (px, py), label in zip((x1, x2), "AB"):
        _wire(ax, [(428, py), (px, py)])
        style.dtext(ax, 418, py, label, size=14, kind="bold", ha="center", va="center")
    _wire(ax, [x_out, (x_out[0] + 20, x_out[1])], color=OUT)
    style.save(fig, "viz_p02_gate_xor")


def _half_adder():
    """A and B into an XOR, whose output is the sum, and into an AND, whose
    output is the carry."""
    for (a, b), carry, total in zip(BITS, AND, XOR):
        assert a + b == 2 * carry + total
    fig, ax = style.diagram(392, 230)
    (x1, x2), x_out = _gate(ax, "XOR", 176, 30)
    (a1, a2), a_out = _gate(ax, "AND", 176, 146)
    style.dtext(ax, 22, x1[1], "A", size=16, kind="bold", ha="center", va="center")
    style.dtext(ax, 22, x2[1], "B", size=16, kind="bold", ha="center", va="center")
    _wire(ax, [(38, x1[1]), x1])
    _wire(ax, [(38, x2[1]), x2])
    _wire(ax, [(124, x1[1]), (124, a1[1]), a1])
    _wire(ax, [(84, x2[1]), (84, a2[1]), a2])
    _dot(ax, (124, x1[1]))
    _dot(ax, (84, x2[1]))
    _wire(ax, [x_out, (x_out[0] + 52, x_out[1])], color=OUT)
    _wire(ax, [a_out, (a_out[0] + 52, a_out[1])], color=CARRY)
    style.dtext(ax, x_out[0] + 62, x_out[1], "sum", size=16, kind="bold", color=OUT, va="center")
    style.dtext(ax, a_out[0] + 62, a_out[1], "carry", size=16, kind="bold", color=CARRY,
                va="center")
    style.save(fig, "viz_p02_half_adder")


def _dial():
    """The 256 patterns of 8 bits on a circle, read twice: outside as 0 to
    255, inside as 0 to 127 and then −128 to −1. The step from 127 to 128
    is the overflow of the slide."""
    _same("10000000", "add_127_1_in_8bits", pick=lambda v: v["bits"])
    _same(128 - 256, "signed_127_plus_1")
    fig, ax = style.diagram(*SIDE_PX)
    cx, cy, r = 277, 196, 112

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
    marks = [  # k, outside: dx, dy, ha; inside: radius
        (0, 12, -30, "left"), (64, 14, 0, "left"), (127, 22, 30, "left"),
        (128, -22, 30, "right"), (192, -14, 0, "right"), (255, -10, -30, "right")]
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
        ix, iy = at(k, r - ring - (26 if k in (0, 64, 192) else 30))
        if k == 127:
            ix, iy = ix + 14, iy - 8
        elif k == 128:
            ix, iy = ix - 20, iy - 8
        elif k == 255:
            ix, iy = ix - 14, iy + 4
        elif k == 0:
            ix, iy = ix + 14, iy + 4
        style.dtext(ax, ix, iy, style.thousands(signed), size=15, kind="bold", color=colour,
                    ha="center", va="center")
    # the overflow: one step on, from 127 to 128
    a, b = at(121, r + 20), at(134, r + 20)
    style.darrow(ax, a, b, tone=style.WARN, rad=-0.35, head=8)
    style.dtext(ax, cx, cy + r + 38, "+ 1", size=16, kind="bold", color=style.WARN,
                ha="center", va="center")
    style.dtext(ax, cx, cy - 12, "outside: unsigned", size=14, ha="center", va="center")
    style.dtext(ax, cx, cy + 10, "inside: signed", size=14, ha="center", va="center", color=FG2)
    style.save(fig, "viz_p02_dial")


# ---- transistors -----------------------------------------------------------------------

def _power(ax, x, y, base, k, size=38):
    """base with its exponent k as large text, the pair centred on x."""
    left = x + (6 if base == "10" else -4)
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
        style.dtext(ax, mid, y - 25 if bend > 0 else y + 26, text, size=17, color=tone, ha="center",
                    va="center")


def _powers(state):
    """10³ to 10⁻⁴, one a click: the value divided by ten, 1 off the power."""
    fig, ax = _canvas(FILL, 340)
    value, xs = Fraction(1000), [56 + 105 * k for k in range(8)]
    for k in range(state + 1):
        power = 3 - k
        assert value == Fraction(10) ** power
        _power(ax, xs[k], 146, "10", power)
        style.dtext(ax, xs[k], 206, f"{float(value):g}" if power else "1", size=23, color=OUT, ha="center",
                    va="center")
        if k:
            _steps(ax, xs[k - 1], xs[k], 92, 236, 10, k == state)
        value /= 10
    style.dtext(ax, xs[0], 292, "10 × 10 × 10", size=16, ha="center", va="center")
    style.save(fig, f"viz_p02_powers_{state}")


def _places(state):
    """The places of a binary number from 2⁰ to 2⁻⁴, one a click, each half of
    the one before; then three numbers, a click each, their ones added up."""
    fig, ax = _canvas(FILL, 340)
    stored = num("binary_places")
    xs = [128 + 92 * k for k in range(5)]
    shown = min(state, 4)
    for k in range(shown + 1):
        value = Fraction(1, 2 ** k)
        assert k == 0 or stored[f"2^-{k}"] == float(value)
        _power(ax, xs[k], 78, "2", -k, size=34)
        style.dtext(ax, xs[k], 116, f"{float(value):g}", size=20, color=OUT, ha="center", va="center")
        if k:
            _steps(ax, xs[k - 1], xs[k], 36, 134, 2, k == state)
    if state >= 5:
        ax.plot([20, 826], [186, 186], color=style.HAIR, lw=1 * PT)
        style.dtext(ax, 20, 214, "in binary", size=16, color=FG2, va="center")
    rows = (("0.101", num("binary_0p101")), ("0.11", num("binary_0p11")),
            (num("mass0_first5_digits"), num("mass0_first5_value")))
    for r, (text, total) in enumerate(rows[:max(0, state - 4)]):
        y = 214 + 46 * r
        whole, frac = text.split(".")
        parts = []
        for k, bit in enumerate(whole + frac):
            style.dcode(ax, xs[k], y, bit, size=24, bold=bit == "1", color=FG if bit == "1" else FG2,
                        ha="center", va="center")
            if bit == "1":
                parts.append(Fraction(1, 2 ** k))
        style.dcode(ax, (xs[0] + xs[1]) / 2, y, ".", size=24, bold=True, ha="center", va="center")
        assert float(sum(parts)) == total
        style.dtext(ax, 556, y, " + ".join(f"{float(p):g}" for p in parts), size=18, va="center")
        style.dtext(ax, 760, y, f"= {total:g}", size=18, kind="bold", color=OUT, va="center")
    style.save(fig, f"viz_p02_places_{state}")


def _doubling(state):
    """The digits after the binary point, found by doubling, one row a click:
    0.625 ends after three; 0.1 keeps 0.2 in its fifth row, which is where its
    second row began, so the digits 0011 repeat. A digit is in the colour of an
    output, the value kept for the next row in the colour of a carry."""
    left, right = num("doubling_0p625"), num("doubling_0p1")
    assert [t[2] for t in left] == [1, 0, 1] and left[-1][3] == 0
    assert [t[2] for t in right] == [0, 0, 0, 1, 1] and right[4][3] == right[1][0] == 0.2
    fig, ax = _canvas(FILL_2, 292)
    y0, dy = 66, 36

    def column(x, start, rows, shown, back=False):
        style.dtext(ax, x, 24, start, size=18, kind="bold", va="center")
        if shown:
            style.dtext(ax, x + 196, 24, "digit", size=14, color=FG2, ha="center", va="center")
            style.dtext(ax, x + 250, 24, "keep", size=14, color=FG2, va="center")
        for k, (kept, doubled, digit, rest) in enumerate(rows[:shown]):
            y = y0 + k * dy
            again = back and k == 1
            style.dcode(ax, x + 50, y, f"{kept}", size=17, ha="right", va="center",
                        color=CARRY if k or again else FG, bold=again)
            style.dcode(ax, x + 58, y, f"× 2 = {doubled}", size=17, va="center")
            style.dcode(ax, x + 196, y, str(digit), size=17, bold=True, color=OUT, ha="center",
                        va="center")
            style.dcode(ax, x + 250, y, f"{rest:g}", size=17, color=CARRY, va="center",
                        bold=back and k == 4)
        digits = "".join(str(t[2]) for t in rows[:shown])
        return digits

    d = column(20, "0.625", left, min(state + 1, 3))
    style.dcode(ax, 20, 268, f"0.625 in binary: 0.{d}" + ("" if len(d) == 3 else "…"), size=17, bold=True, va="center")
    ax.plot([392, 392], [16, 280], color=style.HAIR, lw=1 * PT)
    x = 430
    shown = max(0, state - 2)
    d = column(x, "0.1", right, min(shown, 5), back=state == 8)
    if shown:
        text = "0.0 0011 0011 0011 …" if state == 8 else f"0.{d[:1]} {d[1:]}…".replace(" …", "…")
        style.dcode(ax, x, 268, f"0.1 in binary: {text}", size=17, bold=True, va="center")
    if state == 8:
        # from the 0.2 kept in row 5 back to the 0.2 that starts row 2
        y2, y5 = y0 + dy, y0 + 4 * dy
        low, side = y5 + 24, x - 14
        _wire(ax, [(x + 266, y5 + 13), (x + 266, low), (side, low), (side, y2), (side + 8, y2)],
              color=CARRY)
        style.darrow(ax, (side + 6, y2), (x + 14, y2), tone=CARRY, lw=1.8)
        style.dtext(ax, x + 296, y5 - 10, "0.2 again:", size=15, color=CARRY, va="center")
        style.dtext(ax, x + 296, y5 + 10, "rows 2–5", size=15, color=CARRY, va="center")
    style.save(fig, f"viz_p02_doubling_{state}")


def _transistor_switch():
    """A transistor off and on: source, gate, drain; 0 V on the gate, no
    current, a 0; 1 V, current from source to drain, a 1. Under each the
    switch it stands for."""
    fig, ax = _canvas(FILL, 315)
    for cx, on in ((212, False), (634, True)):
        colour = OUT if on else DIM
        volts = "1 V" if on else "0 V"
        # the gate and its lead
        _wire(ax, [(cx, 34), (cx, 62)], color=colour)
        style.dtext(ax, cx + 12, 46, f"{volts} on the gate", size=16, kind="bold",
                    color=OUT if on else FG, va="center")
        style.dbox(ax, cx - 62, 62, 124, 40, "gate", tone=OUT if on else None, size=15, r=3)
        _rect(ax, cx - 62, 104, 124, 7, fc=style._tint(FG, 0.22), ec="none")
        # the silicon: source, the channel under the gate, drain
        _rect(ax, cx - 150, 111, 300, 74, fc=style._tint(FG, 0.04))
        for x0, name in ((cx - 150, "source"), (cx + 62, "drain")):
            _rect(ax, x0, 111, 88, 44, fc=style._tint(FG, 0.10))
            style.dtext(ax, x0 + 44, 133, name, size=15, kind="bold", ha="center", va="center")
        _rect(ax, cx - 62, 111, 124, 16, fc=style._tint(OUT, 0.5) if on else "none",
              ec=OUT if on else DIM, lw=1.2, dashed=not on, zorder=3)
        # the leads and the current
        if on:
            style.darrow(ax, (cx - 200, 133), (cx - 152, 133), tone=OUT, lw=2)
            style.darrow(ax, (cx + 150, 133), (cx + 200, 133), tone=OUT, lw=2)
            style.darrow(ax, (cx - 50, 119), (cx + 54, 119), tone=FG, lw=1.4, head=7)
        else:
            _wire(ax, [(cx - 200, 133), (cx - 150, 133)], color=DIM)
            _wire(ax, [(cx + 150, 133), (cx + 200, 133)], color=DIM)
        style.dtext(ax, cx, 208, "current flows from source to drain" if on else "no current",
                    size=16, ha="center", va="center", color=FG)
        # the switch it stands for
        _wire(ax, [(cx - 130, 268), (cx - 90, 268)], color=colour)
        _switch(ax, cx - 90, 268, 50, closed=on, color=colour)
        _wire(ax, [(cx - 40, 268), (cx, 268)], color=colour)
        style.dtext(ax, cx + 22, 268, "switch on: a 1" if on else "switch off: a 0", size=16,
                    kind="bold", color=OUT if on else FG, va="center")
    ax.plot([423, 423], [24, 292], color=style.HAIR, lw=1 * PT)
    style.save(fig, "viz_p02_transistor_switch")


def _series_parallel():
    """Two switches in a row pass current only when both are on (AND); two
    side by side when either is on (OR). Beside each its truth table."""
    assert AND == [0, 0, 0, 1] and OR == [0, 1, 1, 1]
    fig, ax = _canvas(FILL, 300)
    # in a row
    style.dtext(ax, 24, 34, "in a row: AND", size=18, kind="bold", va="center")
    y = 150
    style.dtext(ax, 24, y, "1 V", size=15, color=FG2, va="center")
    _wire(ax, [(58, y), (84, y)])
    _switch(ax, 84, y, label="A")
    _wire(ax, [(140, y), (166, y)])
    _switch(ax, 166, y, label="B")
    _wire(ax, [(222, y), (238, y)])
    style.darrow(ax, (238, y), (268, y), tone=OUT)
    style.dtext(ax, 276, y, "out", size=16, kind="bold", color=OUT, va="center")
    style.dtext(ax, 24, 256, "current only when both are on", size=15, color=FG2, va="center")
    _truth_table(ax, 326, 96, ("A", "B", "out"), [(a, b, o) for (a, b), o in zip(BITS, AND)])
    # side by side
    ox = 423
    ax.plot([ox, ox], [24, 292], color=style.HAIR, lw=1 * PT)
    style.dtext(ax, ox + 24, 34, "side by side: OR", size=18, kind="bold", va="center")
    ya, yb = 118, 196
    mid = (ya + yb) / 2
    style.dtext(ax, ox + 24, mid, "1 V", size=15, color=FG2, va="center")
    _wire(ax, [(ox + 58, mid), (ox + 84, mid)])
    for yy, label in ((ya, "A"), (yb, "B")):
        _wire(ax, [(ox + 84, mid), (ox + 84, yy), (ox + 118, yy)])
        _switch(ax, ox + 118, yy, label=label)
        _wire(ax, [(ox + 174, yy), (ox + 208, yy), (ox + 208, mid)])
    _dot(ax, (ox + 84, mid))
    _dot(ax, (ox + 208, mid))
    _wire(ax, [(ox + 208, mid), (ox + 238, mid)])
    style.darrow(ax, (ox + 238, mid), (ox + 268, mid), tone=OUT)
    style.dtext(ax, ox + 276, mid, "out", size=16, kind="bold", color=OUT, va="center")
    style.dtext(ax, ox + 24, 256, "current when either is on", size=15, color=FG2, va="center")
    _truth_table(ax, ox + 326, 96, ("A", "B", "out"), [(a, b, o) for (a, b), o in zip(BITS, OR)])
    style.save(fig, "viz_p02_series_parallel")


# ---- the processor and memory ----------------------------------------------------------

def _cycle():
    """Fetch, decode, execute: three boxes in a ring."""
    fig, ax = style.diagram(*SIDE_PX)
    w, h = 226, 96
    boxes = {"Fetch": (277, 68, ("read the next instruction", "from memory")),
             "Decode": (432, 300, ("which operation,", "on which cell")),
             "Execute": (122, 300, ("run it", "through the gates"))}
    for name, (cx, cy, lines) in boxes.items():
        style.dbox(ax, cx - w / 2, cy - h / 2, w, h, tone=OUT)
        style.dtext(ax, cx, cy - 24, name, size=18, kind="bold", ha="center", va="center")
        for k, line in enumerate(lines):
            style.dtext(ax, cx, cy + 4 + 20 * k, line, size=15, color=FG2, ha="center", va="center")
    style.darrow(ax, (360, 122), (432, 246), rad=-0.18, lw=2, head=11)
    style.darrow(ax, (313, 300), (241, 300), lw=2, head=11)
    style.darrow(ax, (122, 246), (194, 122), rad=-0.18, lw=2, head=11)
    style.dtext(ax, 277, 214, "one instruction", size=15, color=FG2, ha="center", va="center")
    style.dtext(ax, 277, 234, "each time round", size=15, color=FG2, ha="center", va="center")
    style.save(fig, "viz_p02_cycle")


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
    fig, ax = _canvas(FILL, 315)
    # the list
    style.dtext(ax, 20, 40, "list", size=18, kind="bold", va="center")
    style.dtext(ax, 20, 64, f"{n(total)} bytes", size=15, color=FG2, va="center")
    cw, ch, cy = 64, 36, 22
    ow, oy, oh = 158, 112, 40
    where = [2, 0, 3, 1]                  # the objects lie in no order
    for k in range(4):
        x = 176 + k * cw
        _rect(ax, x, cy, cw, ch, fc=style._tint(ADDRESS, 0.12), ec=ADDRESS, lw=1.6)
        _dot(ax, (x + cw / 2, cy + ch / 2), ADDRESS, r=4)
        xo = 176 + where[k] * (ow + 10)
        style.darrow(ax, (x + cw / 2, cy + ch / 2), (xo + 0.3 * ow, oy - 2), tone=ADDRESS,
                     lw=1.4, head=8)
        _rect(ax, xo, oy, ow, oh, fc=style._tint(FG, 0.04))
        _rect(ax, xo, oy, 100, oh, fc=style._tint(OUT, 0.10), ec=OUT, lw=1.6, zorder=3)
        style.dcode(ax, xo + 50, oy + oh / 2 - 2, masses[k], size=15, ha="center", va="center")
        style.dtext(ax, xo + 100 + (ow - 100) / 2, oy + oh / 2, "label", size=14, color=FG2,
                    ha="center", va="center")
    style.dtext(ax, 176 + 4 * cw + 14, cy + ch / 2, "…", size=22, color=FG2, va="center")
    by_hand = _same(rows * 8, "by_hand_8")
    style.dtext(ax, 500, cy + ch / 2 - 11, f"{n(rows)} addresses × 8 bytes = {n(by_hand)} bytes",
                size=15, color=ADDRESS, va="center")
    style.dtext(ax, 500, cy + ch / 2 + 11, f"with its spare room: {n(in_list)} bytes", size=15,
                color=ADDRESS, va="center")
    style.dtext(ax, 176, oy + oh + 24,
                f"{n(rows)} objects × {one} bytes (8 of value, 16 of label) = {n(items)} bytes",
                size=15, va="center")
    ax.plot([20, 826], [212, 212], color=style.HAIR, lw=1 * PT)
    # the array
    style.dtext(ax, 20, 252, "array", size=18, kind="bold", va="center")
    style.dtext(ax, 20, 276, f"{n(array)} bytes", size=15, color=FG2, va="center")
    aw = 100
    for k in range(4):
        x = 176 + k * aw
        _rect(ax, x, 244, aw, ch + 4, fc=style._tint(OUT, 0.10), ec=OUT, lw=1.6)
        style.dcode(ax, x + aw / 2, 244 + (ch + 4) / 2 - 2, masses[k], size=15, ha="center",
                    va="center")
    style.dtext(ax, 176 + 4 * aw + 14, 264, "…", size=22, color=FG2, va="center")
    style.dtext(ax, 624, 264, f"{n(rows)} values, 8 bytes each", size=15, color=OUT, va="center")
    style.save(fig, "viz_p02_list_array")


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
        size=(6.2, 3.6))                  # under a title of two lines
    style.save(fig, "viz_p02_log_axis")


# ---- the operating system --------------------------------------------------------------

def _os():
    """Three layers: programs, the operating system with its four jobs, the
    hardware. A program asks the operating system; only it touches the
    hardware."""
    fig, ax = _canvas(FILL, 315)
    style.dtext(ax, 20, 44, "programs", size=16, kind="bold", va="center")
    for k, name in enumerate(("an editor", "a browser", "Python")):
        x = 196 + k * 206
        style.dbox(ax, x, 18, 180, 52, name)
        style.darrow(ax, (x + 90, 72), (x + 90, 112), lw=1.8)
    style.dbox(ax, 20, 114, 806, 92, tone=OUT)
    style.dtext(ax, 423, 142, "operating system: macOS, Windows, Linux", size=18, kind="bold",
                ha="center", va="center")
    style.dtext(ax, 423, 178,
                "shares the cores   ·   hands out memory   ·   keeps the files   ·   "
                "guards who may do what", size=15, ha="center", va="center")
    style.dtext(ax, 20, 271, "hardware", size=16, kind="bold", va="center")
    for k, name in enumerate(("CPU", "memory", "storage", "network")):
        x = 166 + k * 168
        style.dbox(ax, x, 245, 156, 52, name)
        style.darrow(ax, (x + 78, 208), (x + 78, 243), lw=1.8)
    style.save(fig, "viz_p02_os")


FIGURES = {
    "viz_p02_table_sizes": _table_sizes,
    "viz_p02_bit_sums": _bit_sums,
    "viz_p02_gate_and": lambda: _one_gate("AND", "viz_p02_gate_and"),
    "viz_p02_gate_or": lambda: _one_gate("OR", "viz_p02_gate_or"),
    "viz_p02_gate_not": lambda: _one_gate("NOT", "viz_p02_gate_not"),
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
