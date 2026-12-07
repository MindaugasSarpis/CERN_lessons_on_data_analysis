"""Lecture 09 (Hardware, Fitting, Reproducibility): the diagrams of the hardware part.

Drawn with the helpers of the Git family (hairline panels, Space Grotesk and
Space Mono as outlines, the deck's cyan for the path that is used, amber for
the decision). Every rate and time is the one on the slides; the sources are
in docs/research/2026-12-week9-hardware-facts.md.
"""
import git as g
import style

ACC, WARN, FG, FG2, DIM = g.ACC, g.WARN, g.FG, g.FG2, g.DIM


def fpga():
    """An FPGA: a grid of logic blocks; loading a file wires a few of them into
    one computation (four energies added, the sum compared with a threshold)."""
    W, H = 1600, 820
    fig, ax = g.canvas(W, H)
    x0, y0, dx, dy, s = 280, 50, 175, 165, 112
    cols, rows = 6, 4
    used = {(0, 0): "+", (0, 2): "+", (1, 1): "+", (2, 1): ">", (3, 1): "keep?"}
    for c in range(cols):
        for r in range(rows):
            x, y = x0 + c * dx, y0 + r * dy
            on = (c, r) in used
            g.box(ax, x, y, s, s, edge=g.ACC if on else g.HAIR, fill=g.ACC_FILL if on else g.PANEL,
                  r=10, lw=2.2 if on else 1.3)
            if on:
                mark = used[(c, r)]
                g.text(ax, x + s / 2, y + s / 2 + 15, mark, size=46 if len(mark) == 1 else 30,
                       color=WARN if mark != "+" else ACC, font=g.BOLD, ha="center")
    mid = lambda c, r: (x0 + c * dx + s / 2, y0 + r * dy + s / 2)
    # the four inputs, two per adder
    for k, r in enumerate([0, 0, 2, 2]):
        y = y0 + r * dy + (30 if k % 2 == 0 else s - 30)
        g.text(ax, 60, y + 11, f"E{k + 1}", size=32, font=g.MONOB, color=FG2)
        g.arrow(ax, (130, y), (x0 - 4, y), lw=2.4, head=13)
    g.arrow(ax, (mid(0, 0)[0] + s / 2, mid(0, 0)[1]), (x0 + dx - 4, mid(1, 1)[1] - 20), lw=2.4, head=13)
    g.arrow(ax, (mid(0, 2)[0] + s / 2, mid(0, 2)[1]), (x0 + dx - 4, mid(1, 1)[1] + 20), lw=2.4, head=13)
    g.arrow(ax, (mid(1, 1)[0] + s / 2, mid(1, 1)[1]), (x0 + 2 * dx - 4, mid(2, 1)[1]), lw=2.4, head=13)
    g.text(ax, mid(2, 1)[0], y0 + 1 * dy - 14, "threshold", size=26, color=DIM, ha="center")
    g.arrow(ax, (mid(2, 1)[0] + s / 2, mid(2, 1)[1]), (x0 + 3 * dx - 4, mid(3, 1)[1]), color=WARN, lw=2.4, head=13)
    g.arrow(ax, (mid(3, 1)[0] + s / 2, mid(3, 1)[1]), (x0 + cols * dx + 40, mid(3, 1)[1]), color=WARN, lw=2.6, head=15)
    g.text(ax, x0 + cols * dx + 52, mid(3, 1)[1] + 11, "keep or drop", size=32, color=WARN, font=g.BOLD)
    # the legend under the grid
    yl = y0 + rows * dy + 30
    g.box(ax, x0, yl - 26, 30, 30, edge=g.ACC, fill=g.ACC_FILL, r=6, lw=2)
    g.text(ax, x0 + 46, yl, "logic blocks wired by the loaded file: one computation", size=30, color=FG2)
    g.box(ax, x0, yl + 28, 30, 30, edge=g.HAIR, fill=g.PANEL, r=6)
    g.text(ax, x0 + 46, yl + 54, "unused here; a new file wires them for another computation", size=30, color=DIM)
    style.save(fig, "viz_hardware_fpga", tight=False)


def collision_path():
    """One collision's way to the disk: the trigger chain of ATLAS and CMS, and of LHCb."""
    W, H = 1600, 640
    fig, ax = g.canvas(W, H)

    def lane(y, title, boxes, rates):
        g.label(ax, 40, y - 26, title)
        xs = [40]
        widths = [b[2] for b in boxes]
        gap = (W - 80 - sum(widths)) / (len(boxes) - 1)
        for w in widths[:-1]:
            xs.append(xs[-1] + w + gap)
        for (name, sub, w, col), x in zip(boxes, xs):
            g.box(ax, x, y, w, 130, edge=col, fill=g.ACC_FILL if col == g.ACC else (g.WARN_FILL if col == WARN else g.PANEL),
                  r=10, lw=2 if col != g.HAIR else 1.3)
            g.text(ax, x + w / 2, y + 56, name, size=31, font=g.BOLD, ha="center",
                   color=FG if col == g.HAIR else col)
            g.text(ax, x + w / 2, y + 102, sub, size=25, color=FG2, ha="center")
        for k, rate in enumerate(rates):
            a = xs[k] + widths[k]
            b = xs[k + 1]
            g.arrow(ax, (a + 8, y + 65), (b - 8, y + 65), color=DIM, lw=2.4, head=13)
            top, _, under = rate.partition(" (")
            g.text(ax, (a + b) / 2, y + 48, top, size=24, font=g.MONOB, color=FG, ha="center")
            if under:
                g.text(ax, (a + b) / 2, y + 98, under.rstrip(")"), size=20, color=DIM, ha="center")

    lane(70, "ATLAS and CMS", [
        ("collisions", "every 25 ns", 230, g.HAIR),
        ("Level-1: FPGAs", "decides in < 2.5 µs (ATLAS), ~4 µs (CMS)", 520, WARN),
        ("software trigger", "a farm of CPUs", 300, g.ACC),
        ("disk", "", 150, g.HAIR)],
        ["40 MHz", "100 kHz", "~3 kHz (ATLAS)"])
    lane(390, "LHCb, since 2022", [
        ("collisions", "colliding bunches", 230, g.HAIR),
        ("HLT1: ~500 GPUs", "every event, about 5 TB/s", 520, g.ACC),
        ("HLT2: CPUs", "full reconstruction", 300, g.ACC),
        ("disk", "", 150, g.HAIR)],
        ["30 MHz", "~1 MHz", ""])
    style.save(fig, "viz_hardware_collision_path", tight=False)


# Transistors on one chip, by the year it came out (sources: the facts file, section
# "Transistor counts"). The line: a doubling every two years from the 4004.
CHIPS = [
    ("Intel 4004", 1971, 2.3e3),
    ("Intel 8086", 1978, 2.9e4),
    ("Intel 386", 1985, 2.75e5),
    ("Pentium", 1993, 3.1e6),
    ("Pentium 4", 2000, 4.2e7),
    ("Core 2 Duo", 2006, 2.91e8),
    ("Nvidia H100", 2022, 8.0e10),
    ("Apple M2 Pro", 2023, 4.0e10),
    ("Nvidia B200", 2024, 2.08e11),
]


def transistors():
    """Fifty years of transistor counts on a logarithmic axis, and a doubling every two years."""
    import matplotlib.pyplot as plt
    import numpy as np
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    years = np.array([c[1] for c in CHIPS]); n = np.array([c[2] for c in CHIPS])
    yy = np.linspace(1970, 2025, 50)
    ax.plot(yy, 2.3e3 * 2 ** ((yy - 1971) / 2), color=style.DIM, lw=1.2, ls="--")
    ax.text(1990, 2.3e3 * 2 ** ((1990 - 1971) / 2) / 40, "×2 every 2 years", color=style.DIM, fontsize=12, rotation=30)
    ax.plot(years, n, "o", color=style.CYCLE[0], ms=7, zorder=5)
    for name, y, v in CHIPS:
        dx, ha = (-0.9, "right") if name == "Nvidia B200" else (0.9, "left")
        dy = 0.35 if name == "Apple M2 Pro" else 1.0
        ax.text(y + dx, v * dy, name, fontsize=11.5, color=style.FG, ha=ha, va="center")
    ax.set_yscale("log")
    ax.set(xlabel="year", ylabel="transistors on one chip", xlim=(1968, 2028), ylim=(1e3, 1e12))
    ax.xaxis.grid(False)
    style.save(fig, "viz_hardware_transistors")


FIGURES = {"viz_hardware_fpga": fpga, "viz_hardware_collision_path": collision_path,
           "viz_hardware_transistors": transistors}

if __name__ == "__main__":
    style.use()
    for fn in FIGURES.values():
        fn()
