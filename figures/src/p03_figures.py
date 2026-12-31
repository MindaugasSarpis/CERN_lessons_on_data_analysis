"""Static figures of P3, "The Command Line" (course 2027).

Family p03: public/figures/viz_p03_*.svg, built with

    ~/micromamba/envs/figures/bin/python figures/src/build.py --only p03

Every number comes from lectures/content/data2027/: the week's numbers
(p3.json), the bytes of line 1 of the log (p3_line1.json) and the tally by
day and hour (p3_requests_per_hour.csv). A number drawn here is computed
again and compared with p3.json; a difference stops the build (_same).

The colours keep one role through the week: what a program prints (its
standard output) in C1; standard error in C2; the number a program ends
with in C3. What a slide picks out of a line or a tally (the remainder,
the characters a cut keeps, the last two fields, the busiest hour) is the
mark, style.MARK (C3, mint), on slides that draw no stream; everything
else in the text colours.

The slide of each figure: process "The Shell Is a Process That Starts
Processes"; streams "Output and Errors Are Two Streams"; pipe "Standard
Input: < and the Pipe"; remainder_387 "The Sum, Kept in One Byte: the
Remainder"; remainder_5330 "The Checksum of Line 1, by Hand";
time_ruler_hour "Requests per Hour of the Day, One Stage at a Time";
time_ruler_day_hour "Count by Day and Hour: cut -c2-15";
awk_fields "awk: the Fields of a Line, Counted from Both Ends";
requests_per_hour "Requests per Hour, 1-28 July 1995".
"""
import csv
import json
from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, MultipleLocator

import explainers as ex
import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p3.json").read_text())
LINE1 = json.loads((DATA / "p3_line1.json").read_text())
with (DATA / "p3_requests_per_hour.csv").open(newline="") as f:
    HOURS = list(csv.DictReader(f))

FG, FG2, DIM = style.FG, style.FG2, style.DIM
PICK = style.C1        # standard output
MARK = style.MARK      # what the slide picks out of a line, a row or a tally (C3, mint)
STDERR = style.C2
STATUS = style.C3      # the number a program ends with
PT = style.PX_PT       # one slide pixel in points

FILL = (846, 358)      # the box of a `class: fill` slide with a caption of one line over the figure
COLUMN = 554           # the wide column of a grid-side
FULL_W = 846           # the width under a slide's title


def num(key):
    return NUM[key]["value"]


def _same(computed, key, pick=None):
    """Stop if a number drawn here is not the number of p3.json."""
    stored = num(key) if pick is None else pick(num(key))
    if computed != stored:
        raise AssertionError(f"p03_figures: {key} is {stored} in p3.json, computed {computed}")
    return computed


def n(x, decimals=0):
    """A count as the slides write it: 5330, 14 926."""
    return style.thousands(x, decimals)


def _bracket(ax, x0, x1, y, *, down=True, color=FG2, tick=6, lw=1.2):
    """A square bracket from x0 to x1 at y, its ends turned towards what it
    spans (down=True: the bracket lies under it)."""
    t = -tick if down else tick
    ax.plot([x0, x0, x1, x1], [y + t, y, y, y + t], color=color, lw=lw * PT,
            solid_capstyle="round", solid_joinstyle="round")


# ---- the shell and its processes -------------------------------------------------------

LOG = "data/raw/jul95.log"


def _process():
    """Three boxes: the shell, wc, the file. The shell starts wc and passes
    it two words; back come the output and a number when wc ends."""
    requests = _same(sum(int(r["requests"]) for r in HOURS), "jul_requests")
    size = num("jul_bytes")
    fig, ax = style.diagram(*FILL)
    y, h = 132, 164
    mid = y + h / 2
    shell, wc, log = (20, 144), (414, 144), (656, 170)       # x, width

    style.dbox(ax, shell[0], y, shell[1], h)
    style.dtext(ax, shell[0] + shell[1] / 2, mid - 14, "the shell", size=18, kind="bold",
                ha="center", va="center")
    style.dtext(ax, shell[0] + shell[1] / 2, mid + 14, "a process: it waits", size=15,
                color=FG2, ha="center", va="center")

    style.dbox(ax, wc[0], y, wc[1], h)
    style.dcode(ax, wc[0] + wc[1] / 2, mid - 14, "wc", size=18, bold=True, ha="center", va="center")
    style.dtext(ax, wc[0] + wc[1] / 2, mid + 14, "a process: it runs", size=15,
                color=FG2, ha="center", va="center")

    style.dbox(ax, log[0], y, log[1], h)
    style.dcode(ax, log[0] + log[1] / 2, mid - 26, LOG, size=14, bold=True, ha="center", va="center")
    style.dtext(ax, log[0] + log[1] / 2, mid + 2, "a file", size=15, color=FG2,
                ha="center", va="center")
    style.dtext(ax, log[0] + log[1] / 2, mid + 26, f"{n(size)} bytes", size=15, color=FG2,
                ha="center", va="center")

    a, b = shell[0] + shell[1], wc[0]          # the gap between the shell and wc
    cx = (a + b) / 2
    gap = 8
    # the shell starts wc and passes the words
    style.dtext(ax, cx, 60, "starts it and passes two words", size=16, ha="center", va="center")
    style.dcode(ax, cx, 88, f"-l   {LOG}", size=15, bold=True, ha="center", va="center")
    ax.plot([cx, cx], [102, y + 30 - 7], color=style.HAIR, lw=1 * PT)
    style.darrow(ax, (a + gap, y + 30), (b - gap, y + 30), tone=FG, lw=2, head=11)
    # back: the output, and a number when it ends
    for dy, colour, label, value in ((86, PICK, "output:", str(requests)),
                                     (140, STATUS, "a number when it ends:", "0")):
        style.darrow(ax, (b - gap, y + dy), (a + gap, y + dy), tone=colour, lw=2, head=11)
        style.dtext(ax, a + 22, y + dy - 16, label, size=15, color=colour, va="center")
        style.dcode(ax, b - 14, y + dy - 16, value, size=15, bold=True, color=colour,
                    ha="right", va="center")

    # wc reads the file
    c, d = wc[0] + wc[1], log[0]
    style.darrow(ax, (d - gap, mid), (c + gap, mid), tone=FG, lw=2, head=11)
    style.dtext(ax, (c + d) / 2, mid - 16, "its bytes", size=15, ha="center", va="center")
    style.save(fig, "viz_p03_process")


def _streams():
    """One program and its three streams: standard input in, standard output
    led into a file by >, standard error to the screen."""
    fig, ax = style.diagram(COLUMN, 250)
    px, pw, py, ph = 150, 104, 40, 170
    mid = py + ph / 2
    style.dbox(ax, px, py, pw, ph)
    style.dcode(ax, px + pw / 2, mid - 12, "head", size=18, bold=True, ha="center", va="center")
    style.dtext(ax, px + pw / 2, mid + 14, "a program", size=15, color=FG2,
                ha="center", va="center")
    # in
    style.darrow(ax, (14, mid), (px - 8, mid), tone=FG, lw=2, head=11)
    style.dtext(ax, 14, mid - 16, "standard input", size=15, va="center")
    style.dtext(ax, 14, mid + 18, "the keyboard", size=14, color=FG2, va="center")
    # out
    bx, bw, bh = 392, 150, 62
    for cy, colour, name, target, mono in (
            (py + 40, PICK, "standard output", "results/first.txt", True),
            (py + ph - 40, STDERR, "standard error", "the screen", False)):
        style.darrow(ax, (px + pw + 8, cy), (bx - 8, cy), tone=colour, lw=2, head=11)
        style.dtext(ax, (px + pw + bx) / 2, cy - 16, name, size=15, color=colour,
                    ha="center", va="center")
        style.dbox(ax, bx, cy - bh / 2, bw, bh)
        if mono:
            style.dcode(ax, bx + bw / 2, cy - 10, target, size=13, bold=True, ha="center", va="center")
            style.dtext(ax, bx + bw / 2, cy + 13, "a file", size=14, color=FG2,
                        ha="center", va="center")
            style.dcode(ax, (px + pw + bx) / 2, cy + 18, ">", size=18, bold=True, color=colour,
                        ha="center", va="center")
        else:
            style.dtext(ax, bx + bw / 2, cy, target, size=16, kind="bold", ha="center", va="center")
    style.save(fig, "viz_p03_streams")


def _pipe():
    """Two programs: the standard output of cat is the standard input of wc."""
    requests = _same(sum(int(r["requests"]) for r in HOURS), "jul_requests")
    fig, ax = style.diagram(FULL_W, 96)
    y, h = 22, 52
    mid = y + h / 2
    a, aw = 24, 226
    b, bw = 610, 96
    style.dbox(ax, a, y, aw, h)
    style.dcode(ax, a + aw / 2, mid, f"cat {LOG}", size=14, bold=True, ha="center", va="center")
    style.dbox(ax, b, y, bw, h)
    style.dcode(ax, b + bw / 2, mid, "wc -l", size=14, bold=True, ha="center", va="center")
    x0, x1 = a + aw + 8, b - 8
    cx = (x0 + x1) / 2
    ax.plot([x0, cx - 16], [mid, mid], color=PICK, lw=2 * PT, solid_capstyle="round")
    style.darrow(ax, (cx + 16, mid), (x1, mid), tone=PICK, lw=2, head=11)
    style.dcode(ax, cx, mid - 1, "|", size=22, bold=True, color=PICK, ha="center", va="center")
    style.dtext(ax, x0 + 4, mid - 15, "standard output", size=15, va="center")
    style.dtext(ax, x1 - 4, mid - 15, "standard input", size=15, ha="right", va="center")
    style.dtext(ax, x0 + 4, mid + 17, "of cat", size=14, color=FG2, va="center")
    style.dtext(ax, x1 - 4, mid + 17, "of wc", size=14, color=FG2, ha="right", va="center")
    style.darrow(ax, (b + bw + 8, mid), (b + bw + 56, mid), tone=PICK, lw=2, head=11)
    style.dcode(ax, b + bw + 66, mid, str(requests), size=14, bold=True, color=PICK, va="center")
    style.save(fig, "viz_p03_pipe")


# ---- the remainder ---------------------------------------------------------------------

ROW = 256              # squares in a row: the values of one byte
PITCH = 2.0            # one square and its gap, in slide pixels
SQUARE = 1.5
ROW_PITCH = 11         # from one row to the next
ROW_X = (COLUMN - ROW * PITCH) / 2


def _squares(ax, y, count, colour):
    for k in range(count):
        ax.add_patch(Rectangle((ROW_X + k * PITCH, y), SQUARE, SQUARE, fc=colour, ec="none"))


def _remainder(total, name):
    """`total` small squares in rows of 256: the whole rows in the text
    colour, what is left over in the mark (C3)."""
    rows, left = divmod(total, ROW)
    top = 36
    y_left = top + rows * ROW_PITCH
    fig, ax = style.diagram(COLUMN, y_left + 56)
    style.dtext(ax, ROW_X, 16, f"{n(total)} squares:", size=15, va="center")
    style.dtext(ax, ROW_X + ROW * PITCH, 16,
                f"{rows} row{'s' if rows != 1 else ''} of {ROW}", size=15, kind="bold",
                ha="right", va="center")
    for r in range(rows):
        _squares(ax, top + r * ROW_PITCH, ROW, FG)
    _squares(ax, y_left, left, MARK)
    _bracket(ax, ROW_X, ROW_X + left * PITCH - (PITCH - SQUARE), y_left + SQUARE + 8, color=MARK)
    style.dtext(ax, ROW_X, y_left + 30, f"{left} left over", size=15, kind="bold", color=MARK,
                va="center")
    assert rows * ROW + left == total and 0 <= left < ROW
    style.save(fig, name)


def _remainder_387():
    total, rows, left = num("fields_200_6245_sum")
    assert total == sum(num("fields_200_6245_bytes")) == 387 and (rows, left) == divmod(total, ROW)
    _remainder(total, "viz_p03_remainder_387")


def _remainder_5330():
    total = _same(sum(LINE1["bytes"]), "line1_sum")
    assert len(LINE1["bytes"]) == num("line1_bytes") and LINE1["bytes"][-1] == 0x0A
    _same(list(divmod(total, ROW)), "line1_divmod256")
    _remainder(total, "viz_p03_remainder_5330")


# ---- the time field, character by character --------------------------------------------

def _time_ruler(first, last, name, field=None):
    """The 21 characters of the time field in numbered cells, the fields
    between its colons bracketed under them; characters first..last (counted
    from 1, as cut -c does) in the mark (C3), and with them the bracket of `field`."""
    example = num("timefield_example")
    text = example["text"]
    fields = text.split(":")
    assert len(text) == example["chars"] == 21 and fields == example["colon_fields"]
    cw, ch, y = 34, 36, 30
    x0 = (FULL_W - len(text) * cw) / 2
    fig, ax = style.diagram(FULL_W, 112)
    for k, char in enumerate(text, start=1):
        x = x0 + (k - 1) * cw
        on = first <= k <= last
        ax.add_patch(Rectangle((x, y), cw, ch, fc=style._tint(MARK, 0.14) if on else "none",
                               ec=MARK if on else style.HAIR, lw=(1.4 if on else 1.0) * PT,
                               zorder=3 if on else 2))
        style.dcode(ax, x + cw / 2, y + ch / 2 - 1, char, size=18, bold=on,
                    color=MARK if on else (FG2 if char == ":" else FG), ha="center", va="center",
                    zorder=4)
        style.dcode(ax, x + cw / 2, y - 12, str(k), size=13, bold=on,
                    color=MARK if on else FG2, ha="center", va="center")
    start = 1
    for number, part in enumerate(fields, start=1):
        end = start + len(part) - 1
        colour = MARK if number == field else FG2
        _bracket(ax, x0 + (start - 1) * cw + 4, x0 + end * cw - 4, y + ch + 12, color=colour)
        style.dtext(ax, x0 + (start - 1 + end) * cw / 2, y + ch + 30, f"field {number}", size=15,
                    color=colour, kind="bold" if number == field else "sans",
                    ha="center", va="center")
        start = end + 2
    return fig, text


def _time_ruler_hour():
    fig, text = _time_ruler(14, 15, "viz_p03_time_ruler_hour", field=2)
    assert text[13:15] == num("timefield_example")["c14_15"] == text.split(":")[1] == "09"
    style.save(fig, "viz_p03_time_ruler_hour")


def _time_ruler_day_hour():
    fig, text = _time_ruler(2, 15, "viz_p03_time_ruler_day_hour")
    assert text[1:15] == num("timefield_example")["c2_15"] == num("day_hour_sortn_tail3")[-1][1]
    style.save(fig, "viz_p03_time_ruler_day_hour")


# ---- the fields of two lines, as awk counts them ---------------------------------------

def _awk_fields():
    """Two requests of the log, a bracket under each field with its number;
    the last two fields, counted from the end, in the mark (C3). The second request has
    no method and no version, so its status is field 7 and not field 9."""
    fig, ax = style.diagram(FULL_W, 186)
    size, cw = 15.2, 9.12            # Space Mono is 0.6 em wide
    x0 = 8
    for key, y in (("awk_line1", 34), ("awk_line1421675", 128)):
        line = num(key)
        text, fields = line["text"], line["fields"]
        assert text.split() == fields and len(fields) == line["NF"]
        assert fields[-1] == line["$NF"] and fields[-2] == line["$(NF-1)"]
        assert x0 + len(text) * cw < FULL_W - 4, "the line leaves the figure"
        style.dtext(ax, x0, y - 22, f"line {n(line['n'])}", size=13, color=FG2, va="center")
        at = 0
        for number, part in enumerate(fields, start=1):
            at = text.index(part, at)
            last = number > len(fields) - 2
            colour = MARK if last else FG
            xa, xb = x0 + at * cw, x0 + (at + len(part)) * cw
            for k, char in enumerate(part):
                style.dcode(ax, xa + (k + 0.5) * cw, y, char, size=size, bold=last, color=colour, ha="center", va="center")
            _bracket(ax, xa + 1, xb - 1, y + 17, color=MARK if last else FG2, tick=4)
            style.dcode(ax, (xa + xb) / 2, y + 30, str(number), size=14, bold=last, color=MARK if last else FG2, ha="center", va="center")
            if last:
                name = "$NF" if number == len(fields) else "$(NF-1)"
                dx = 16 if number == len(fields) else -14
                style.dcode(ax, (xa + xb) / 2 + dx, y - 22, name, size=14, bold=True, color=MARK, ha="center", va="center")
            at += len(part)
    style.save(fig, "viz_p03_awk_fields")


# ---- the tally by day and hour, drawn --------------------------------------------------

def _requests_per_hour():
    """The 662 hourly counts of 1-28 July 1995 as a step line; Saturdays and
    Sundays shaded; the hour of 13 July, 09:00, in the mark (C3); the line stops where
    the file does, on 28 July at 13:32."""
    start = [datetime.fromisoformat(r["start_local"]) for r in HOURS]
    counts = np.array([int(r["requests"]) for r in HOURS])
    t0 = datetime(1995, 7, 1)
    assert start[0] == t0 and all(b - a == timedelta(hours=1) for a, b in zip(start, start[1:]))
    _same(len(counts), "hours_with_requests")
    _same(len(counts), "hours_27x24p14")
    _same(int(counts.sum()), "jul_requests")
    top = int(counts.argmax())
    _same([int(counts[top]), HOURS[top]["key"]], "day_hour_sortn_tail3", pick=lambda v: v[-1])
    assert start[top] == datetime(1995, 7, 13, 9)
    _same(round(float(counts[top] / counts.mean()), 1), "busiest_hour_over_mean")
    end = datetime.strptime(num("jul_last_time"), "[%d/%b/%Y:%H:%M:%S")
    assert start[-1] <= end < start[-1] + timedelta(hours=1)
    assert num("weekday_1jul_13jul")[0] == "Saturday" and t0.weekday() == 5
    # the days the note names: the six lowest whole days are the Saturdays and Sundays of
    # 8-9, 15-16 and 22-23 July
    per_day = [int(counts[k * 24:(k + 1) * 24].sum()) for k in range(27)]
    assert per_day == num("requests_per_day_1_28")[:27]
    lowest = sorted(sorted(range(27), key=lambda k: per_day[k])[:6])
    assert [k + 1 for k in lowest] == [8, 9, 15, 16, 22, 23]
    assert [[k + 1, per_day[k]] for k in lowest] == [[d, c] for d, _, c in num("six_lowest_whole_days")]

    def day(t):                       # days since 1 July 00:00; the tick "13" is the 13th at noon
        return (t - t0).total_seconds() / 86400

    x = np.array([day(t) for t in start] + [day(end)])
    fig, ax = plt.subplots(figsize=(9.28, 3.66))     # the box of its slide under a caption of two lines, 846 x 335 px
    y_top = 16000
    for d in range(28):
        if (t0 + timedelta(days=d)).weekday() >= 5:
            ax.axvspan(d, d + 1, color=FG, alpha=0.09, lw=0, zorder=0)
            ax.text(d + 0.5, y_top * 0.955, (t0 + timedelta(days=d)).strftime("%a"), color=FG2,
                    fontsize=10, ha="center", va="center")
    ax.stairs(counts, x, color=FG, lw=1.1, baseline=None, zorder=3)
    ax.stairs(counts[top:top + 1], x[top:top + 2], color=MARK, lw=1.8, baseline=0, fill=True,
              zorder=4)
    ax.annotate(f"13 July, 09:00–10:00\n{n(counts[top])} requests", xy=(x[top + 1], counts[top]),
                xytext=(9, 0), textcoords="offset points", color=MARK, fontsize=ex.TEXT_PT,
                ha="left", va="top", linespacing=1.25)
    ax.annotate("the file ends:\n28 July, 13:32", xy=(x[-1], counts[-1]), xytext=(x[-1], 8600),
                color=FG, fontsize=11, ha="right", va="bottom", linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color=FG2, lw=0.8, shrinkA=2, shrinkB=3))
    ax.set(xlim=(0, 28), ylim=(0, y_top), xlabel="date (July 1995)", ylabel="requests per hour")
    ax.xaxis.set_major_locator(FixedLocator([d + 0.5 for d in range(28)]))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{int(v) + 1}"))
    ax.xaxis.set_minor_locator(MultipleLocator(1))       # a tick at each midnight
    ax.tick_params(axis="x", which="major", length=0)
    ax.tick_params(axis="x", which="minor", length=4)
    ax.yaxis.set_major_locator(MultipleLocator(5000))
    ax.yaxis.set_minor_locator(MultipleLocator(1000))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: n(v)))
    style.save(fig, "viz_p03_requests_per_hour")


FIGURES = {
    "viz_p03_process": _process,
    "viz_p03_streams": _streams,
    "viz_p03_pipe": _pipe,
    "viz_p03_remainder_387": _remainder_387,
    "viz_p03_remainder_5330": _remainder_5330,
    "viz_p03_time_ruler_hour": _time_ruler_hour,
    "viz_p03_time_ruler_day_hour": _time_ruler_day_hour,
    "viz_p03_awk_fields": _awk_fields,
    "viz_p03_requests_per_hour": _requests_per_hour,
}
