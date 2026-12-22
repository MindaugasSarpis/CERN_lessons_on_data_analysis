"""Week P7, 2027 edition: the series that the static figures of family p07b
draw and that p7.json (one number per name) does not hold.

Writes lectures/content/data2027/p07b_series.json from the same cached,
SHA-256-checked files as p7_07_data_visualisation.py (its fetch, field,
pearson are used here, so a value is read by one rule in both scripts):

- yearly: for each year with a daily maximum, the unflagged days and their mean;
- draw1: the 1500 days of draw 1 (numpy default_rng(7), the first
  rng.choice(42439, 1500, replace=False)) in the order drawn: the maximum,
  the maximum of the day before, the minimum, the precipitation (null where
  the field is empty or flagged);
- snow_djf: snow depth (mm) and maximum of every day of December to February
  that has both, unflagged;
- gap2022: the daily maximum of 1 June to 31 October 2022, null without a value;
- even_tenths: per year, the values and those that end in an even tenth;
- hexbin: the pairs (maximum of the day before, maximum) counted in hexagons
  across flats 2 degC apart;
- co2: NOAA GML's annual means at Mauna Loa; anscombe: the four tables.

Run with the canonical environment, isolated, from the repository root:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p7b_figure_series.py

Deterministic: no clock, one seeded draw, keys sorted. Every count that
p7.json also holds is compared with it; a difference stops the script.
"""
import csv
import datetime as dt
import importlib.util
import io
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("p7data", HERE / "p7_07_data_visualisation.py")
p7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p7)

OUT = p7.OUT
HEX_FLATS = 20          # tenths of a degree between two opposite flat sides of a hexagon


def same(name, got, want):
    if got != want:
        sys.exit(f"p07b_series: {name}: computed {got!r}, p7.json has {want!r}")


def hex_cell(x, y, w):
    """The pointy-top hexagon of flat-to-flat width w that holds (x, y):
    (column, row) on the two lattices matplotlib's hexbin uses, the nearer
    centre wins. Centres: (i * w, j * h) and ((i + 1/2) * w, (j + 1/2) * h),
    h = w * sqrt(3)."""
    h = w * math.sqrt(3)
    i1, j1 = round(x / w), round(y / h)
    i2, j2 = math.floor(x / w), math.floor(y / h)
    d1 = (x - i1 * w) ** 2 + (y - j1 * h) ** 2
    d2 = (x - (i2 + 0.5) * w) ** 2 + (y - (j2 + 0.5) * h) ** 2
    return (2 * i1, 2 * j1) if d1 <= d2 else (2 * i2 + 1, 2 * j2 + 1)


def main():
    num = json.loads((OUT / "p7.json").read_text())["numbers"]
    raw, lines, rows = p7.read_record()
    by_date = {dt.date.fromisoformat(r["DATE"]): r for r in rows}

    def col(d, name):
        r = by_date.get(d)
        f = p7.field(r, name) if r is not None else None
        return None if not f or f[1] else f[0]

    tmax = {d: col(d, "TMAX") for d in by_date}
    tmax = {d: v for d, v in tmax.items() if v is not None}
    days = sorted(tmax)
    vals = [tmax[d] for d in days]
    same("tmax_unflagged", len(vals), num["tmax_unflagged"]["value"])

    per_year = defaultdict(list)
    for d in days:
        per_year[d.year].append(tmax[d])
    yearly = [[y, len(v), round(sum(v) / len(v) / 10, 4)] for y, v in sorted(per_year.items())]
    complete = [r for r in yearly if r[1] >= 360]
    same("complete_years", [len(complete), complete[0][0], complete[-1][0]], num["complete_years"]["value"])

    rng = np.random.default_rng(7)
    p1 = rng.choice(len(vals), 1500, replace=False)
    draw1 = []
    for i in p1:
        d = days[int(i)]
        draw1.append([d.isoformat(), tmax[d], tmax.get(d - dt.timedelta(1)), col(d, "TMIN"), col(d, "PRCP")])
    same("draw1_r_days", [sum(r[k] is not None for r in draw1) for k in (2, 3, 4)], num["draw1_r_days"]["value"])
    same("draw1_range", [min(r[1] for r in draw1) / 10, max(r[1] for r in draw1) / 10], num["draw1_range"]["value"])

    snow = [[col(d, "SNWD"), tmax[d]] for d in days if d.month in (12, 1, 2) and col(d, "SNWD") is not None]
    same("r_snow_max_djf", [p7.pearson(*zip(*snow)), len(snow)], num["r_snow_max_djf"]["value"])

    first = dt.date(2022, 6, 1)
    gap = [tmax.get(first + dt.timedelta(i)) for i in range((dt.date(2022, 10, 31) - first).days + 1)]
    same("gap_2022_edges", [tmax[dt.date(2022, 8, 29)] / 10, tmax[dt.date(2022, 10, 5)] / 10],
         num["gap_2022_edges"]["value"])

    even = [[y, len(v), sum(1 for k in v if k % 2 == 0)] for y, v in sorted(per_year.items())]
    same("even_tenth_share_1900", even[0][2] / even[0][1], num["even_tenth_share_1900"]["value"])

    pairs = [(tmax[d - dt.timedelta(1)], tmax[d]) for d in days if d - dt.timedelta(1) in tmax]
    same("r_max_prevday", [p7.pearson(*zip(*[(b, a) for a, b in pairs])), len(pairs)],
         num["r_max_prevday"]["value"])
    cells = Counter(hex_cell(x, y, HEX_FLATS) for x, y in pairs)
    hexes = [[i, j, n] for (i, j), n in sorted(cells.items())]

    text = p7.fetch("co2").decode("utf-8")
    co2 = [[int(r[0]), float(r[1])] for r in csv.reader(io.StringIO(text))
           if r and r[0].strip().isdigit()]
    for y, v in num["ftc6_co2"]["value"].items():
        same(f"co2 {y}", dict(co2)[int(y)], v)

    ans = list(csv.DictReader(io.StringIO(p7.fetch("anscombe").decode("utf-8"))))
    anscombe = [[[float(r[f"x{k}"]), float(r[f"y{k}"])] for r in ans] for k in (1, 2, 3, 4)]

    out = {
        "about": "Series for the static figures of family p07b (figures/src/p07b_figures.py), made by "
                 "figures/src/data2027/p7b_figure_series.py from the files of p7.json. Temperatures in "
                 "tenths of a degC, precipitation in tenths of a mm, snow depth in mm, as in the file "
                 "of NOAA NCEI GHCN-Daily LH000026730.",
        "yearly": {"columns": ["year", "unflagged days", "mean degC"], "rows": yearly},
        "draw1": {"columns": ["date", "tmax", "tmax of the day before", "tmin", "prcp"], "rows": draw1},
        "snow_djf": {"columns": ["snow depth mm", "tmax"], "rows": snow},
        "gap2022": {"start": first.isoformat(), "tmax": gap},
        "even_tenths": {"columns": ["year", "values", "ending in an even tenth"], "rows": even},
        "hexbin": {"flats": HEX_FLATS, "columns": ["column", "row", "days"],
                   "about": "centre of a cell: (column x flats / 2, row x flats x sqrt(3) / 2) in tenths "
                            "of a degC; x: maximum of the day before, y: maximum",
                   "rows": hexes},
        "co2": {"columns": ["year", "ppm"], "rows": co2},
        "anscombe": anscombe,
    }
    n = p7.dump("p07b_series.json", out)
    print(f"p07b_series.json: {n} bytes; {len(yearly)} years, {len(complete)} complete; {len(snow)} winter "
          f"days; {len(pairs)} pairs in {len(hexes)} hexagons; co2 {co2[0][0]}-{co2[-1][0]}")


if __name__ == "__main__":
    main()
