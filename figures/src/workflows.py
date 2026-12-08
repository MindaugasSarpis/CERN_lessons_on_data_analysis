"""Lecture 13, Reproducible Workflows: the plot stage of the pendulum
pipeline, once as it is and once with `decimal=","` left out of clean.py.

The data are the raw file handed to the pipeline,
lectures/workbook/docs/data/pendulum_raw.csv (`;` between values, a decimal
comma, a last line with the mean). The figures draw what plot.py
(workflows_plot.py) draws from the table clean.py writes:

  * viz_workflows_pendulum_plot: the times read as numbers, nine points on a
    curve that flattens (T grows as the square root of L);
  * viz_workflows_pendulum_plot_decimal_comma: the times read as text
    ("9,02"), which Matplotlib places as categories at equal steps in the
    order they come: nine points on a straight line.

Build them with

    python figures/src/build.py --only workflows
"""
import csv

import matplotlib.pyplot as plt

import style

DATA = style.ROOT / "lectures" / "workbook" / "docs" / "data"
RAW = DATA / "pendulum_raw.csv"
XLABEL = "length (cm)"
YLABEL = "time of 10 swings (s)"


def raw_rows():
    """(length_cm, t10 as written) for the measured rows; the mean line,
    which has no number in `nr`, is dropped as clean.py drops it."""
    with open(RAW, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f, delimiter=";") if r["nr"].strip()]
    return [(int(r["length_cm"]), r["t10_s"]) for r in rows]


def _axes():
    fig, ax = plt.subplots(figsize=(4.8, 3.4))
    ax.set(xlabel=XLABEL, ylabel=YLABEL)
    return fig, ax


def pendulum_plot():
    rows = raw_rows()
    x = [L for L, _ in rows]
    y = [float(t.replace(",", ".")) for _, t in rows]
    fig, ax = _axes()
    ax.plot(x, y, "o")
    ax.set(xlim=(0, 110), ylim=(0, 22))
    style.save(fig, "viz_workflows_pendulum_plot")


def pendulum_plot_decimal_comma():
    rows = raw_rows()
    x = [L for L, _ in rows]
    y = [t for _, t in rows]          # text: "9,02", not 9.02
    fig, ax = _axes()
    ax.plot(x, y, "o")
    ax.set(xlim=(0, 110))
    style.save(fig, "viz_workflows_pendulum_plot_decimal_comma")


FIGURES = {
    "viz_workflows_pendulum_plot": pendulum_plot,
    "viz_workflows_pendulum_plot_decimal_comma": pendulum_plot_decimal_comma,
}
