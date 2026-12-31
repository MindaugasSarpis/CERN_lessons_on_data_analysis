"""P12 · Reproducible Workflows and Tests: every number of the week, from files.

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p12_12_reproducible_workflows_and_tests.py

Reads the downloads from the cache outside the repository
(~/claude_sessions/data-cache/course2027/p12/, or $P12_CACHE), downloads a
missing file from its public address, checks every file's SHA-256 against the
value recorded on 17 Dec 2026 and stops on a difference. Standard library
only. Writes, in lectures/content/data2027/:

    p12.json             every number: name -> value, unit, how (and the
                         published numbers with their source and quoted line)
    p12_two_teams.json   TwoTeams: yearly values 1880-2025, HadCRUT5's limits, and
                         the line through the yearly differences from four start years
    p12_tests.json       KnownAnswerTests: the four test series, the 56 GISTEMP
                         values, the table of the three planted mistakes
    p12_releases.json    VersionOnDate: conda-forge release dates
    p12_chain.json       StaleChain: the chain of the lecture as props
    p12_seeds.json       SeededDraws: 1000 draws of the years, with and without a seed
    p12_tolerance.json   ToleranceWindow: the misses of two means against 1.0475
    p12_stations.json    the seminar: seven GHCN-Daily stations, fits and table

Running it twice gives the same bytes: no clock, and every random draw has a
seed. The runs without a seed on the seed slide cannot be repeated; they are
recorded in figures/data/p12/unseeded_runs.json (record_unseeded.py).

The data:
  GISTEMP v4 GLB.Ts+dSST.csv (NASA GISS). data.giss.nasa.gov refused every
    connection on 17 Dec 2026; the copy used is the one downloaded from the
    address at 00:47 that day, byte-identical to the Wayback Machine's
    snapshot of 13 Dec 2026 (fetched as the fallback below).
  HadCRUT.5.2.0.0 global monthly and annual summary series (Met Office
    Hadley Centre and CRU, UEA; Open Government Licence v3); 5.0.2.0 and
    5.1.0.0 monthly only for the month each version ends.
  GHCN-Daily station files of seven stations (NOAA NCEI) for the seminar.
  conda-forge / bioconda file lists from api.anaconda.org, and dry-run solves
    made with micromamba 2.3.3 on 17 Dec 2026 (command in SOLVE_CMD).
"""

import csv
import hashlib
import importlib.util
import io
import json
import math
import os
import random
import sys
import urllib.request
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal, getcontext
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
CACHE = Path(os.environ.get("P12_CACHE",
                            Path.home() / "claude_sessions" / "data-cache" / "course2027" / "p12"))
UA = "course-data-script/1.0 (python urllib)"

HAD = "https://www.metoffice.gov.uk/hadobs/hadcrut5/data"
GHCND = "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access"
API = "https://api.anaconda.org/package"
SOLVE_CMD = ("CONDA_OVERRIDE_OSX=14.0 micromamba create --dry-run --json -y -n p12solvetest "
             "--override-channels -c conda-forge --platform {platform} "
             "\"python=3.14\" \"matplotlib-base=3.11\"")

# name: (path in the cache, addresses tried in order, sha256 of 17 Dec 2026)
FILES = {
    "gistemp": ("gistemp/GLB.Ts+dSST.csv",
                ["https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv",
                 "https://web.archive.org/web/20261213060403id_/"
                 "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"],
                "013cf13e48b738c7a15e702c780d85bcc35bb16903e3ad98e88c74850d739b6a"),
    "hadcrut_monthly": ("hadcrut/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv",
                        [f"{HAD}/HadCRUT.5.2.0.0/analysis/diagnostics/"
                         "HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv"],
                        "0374543a368f896c2d9da3ef03630aba1f3b7126fbe6d98f164128456e4ab922"),
    "hadcrut_annual": ("hadcrut/HadCRUT.5.2.0.0.analysis.summary_series.global.annual.csv",
                       [f"{HAD}/HadCRUT.5.2.0.0/analysis/diagnostics/"
                        "HadCRUT.5.2.0.0.analysis.summary_series.global.annual.csv"],
                       "ef11ff5df760d5b80a80704379c055e0870e3a4d65aa1b840417ad514ead597c"),
    "hadcrut_5020": ("hadcrut/HadCRUT.5.0.2.0.analysis.summary_series.global.monthly.csv",
                     [f"{HAD}/HadCRUT.5.0.2.0/analysis/diagnostics/"
                      "HadCRUT.5.0.2.0.analysis.summary_series.global.monthly.csv"],
                     "75673adde85c4a3a52c8bd987d4ff643c6fc4fc3174a6168ace10dc1b5a70a99"),
    "hadcrut_5100": ("hadcrut/HadCRUT.5.1.0.0.analysis.summary_series.global.monthly.csv",
                     [f"{HAD}/HadCRUT.5.1.0.0/analysis/diagnostics/"
                      "HadCRUT.5.1.0.0.analysis.summary_series.global.monthly.csv"],
                     "1cb8d36b1cf0a210a45476477e61c855555e0413f72f75dbc70b5d0c04ebacca"),
    "mpl_files": ("conda/conda-forge_matplotlib-base.files.json",
                  [f"{API}/conda-forge/matplotlib-base/files"],
                  "133d4a2e8c2fdaa81d9f7f82a11c2243b2a044e450d054d8679e1547604b6c6a"),
    "python_files": ("conda/conda-forge_python.files.json",
                     [f"{API}/conda-forge/python/files"],
                     "01226bc75d329d4d530e88b752d4420c6b78d38315eb6bdc1e804a814776dd43"),
    "snakemake_files": ("conda/bioconda_snakemake-minimal.files.json",
                        [f"{API}/bioconda/snakemake-minimal/files"],
                        "f13991f1e6dd9d9189ade6bf5c5923424af68a834e5392044becad2997baa735"),
    "graphviz_files": ("conda/conda-forge_graphviz.files.json",
                       [f"{API}/conda-forge/graphviz/files"],
                       "d6ca04345eb6d2d6bb951b88e5a90a1fd0b7c4dfbf9118346cd5e6fb72beb7df"),
    "solve_linux-64": ("conda/solve_linux-64.json", [],
                       "b4b87fe802530f0eeef93c063e22f4a7e554c72b4be810a43cb6058a4a6e02d4"),
    "solve_osx-arm64": ("conda/solve_osx-arm64.json", [],
                        "95b5a4daac3515936e40df70eafc71f4d47e03e12ee5ca76b7a19a08a553ed7a"),
    "solve_osx-64": ("conda/solve_osx-64.json", [],
                     "db8b522702312b8860c7d9e091cae02f4d8a1b5fa41387f5c7290e3dcb74a4d1"),
    "solve_win-64": ("conda/solve_win-64.json", [],
                     "137909c9a2582c38b19063443494e66da9a8850a5996fdb68980fcda6aaf794a"),
}
STATIONS = {  # the seminar's seven (Reykjavik is its optional section)
    "Reykjavik": ("IC000004030", "14eaf892502546d93c9c97461c709eec7244910d20507b57f3eabc03f91b7b92"),
    "Helsinki": ("FIE00142080", "ad4ece4b95fea2d66b4e2e86bd0fb6d7366db0393018662b49a458c9728b9274"),
    "Tallinn": ("EN000026038", "b85c6148c5612e0cd23562d85914f57bd2d03b363be40edf7c8fc9dd756b534f"),
    "Liepaja": ("LG000026406", "ba313ff643ad5fe160c2cd101155895abbb928c2c5c76195ca685ccfa776473d"),
    "Kaunas": ("LH000026629", "27b2f140c8385c2d7e8cb27aef1f76b8159402bacb6eb96caaab90bff92751b4"),
    "Vilnius": ("LH000026730", "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071"),
    "Warsaw": ("PLM00012375", "aaacc889dec4bd0de8b8e66e3532466919b94dd5408348799e1a95a56cc962e8"),
}
for _city, (_code, _sha) in STATIONS.items():
    FILES[f"ghcnd_{_city}"] = (f"ghcnd/{_code}.csv", [f"{GHCND}/{_code}.csv"], _sha)

NUM = {}       # name -> {value, unit, how}
DATASETS = {}  # name -> address, bytes, lines, sha256


def put(name, value, unit, how):
    assert name not in NUM, name
    NUM[name] = {"value": value, "unit": unit, "how": how}


def r(x, nd):
    """Round as numpy/pandas do (scale, round half to even, unscale)."""
    return round(x * 10 ** nd) / 10 ** nd


# ---------------------------------------------------------------- files

def load(name):
    rel, urls, sha = FILES[name]
    path = CACHE / rel
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not urls:
            sys.exit(f"{path} is missing: make it with\n  " + SOLVE_CMD.format(
                platform=name.split("_", 1)[1]) + f" > {path}")
        err = None
        for url in urls:
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=120) as answer:
                    data = answer.read()
                path.write_bytes(data)
                print(f"downloaded {url}")
                break
            except OSError as e:  # try the next address
                err = e
        else:
            sys.exit(f"could not download {name}: {err}")
    data = path.read_bytes()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        sys.exit(f"{name}: sha256 {got} differs from the copy of 17 Dec 2026 ({sha});"
                 " the numbers of the brief belong to that copy")
    DATASETS[name] = {"address": urls[0] if urls else SOLVE_CMD.format(platform=name.split("_", 1)[1]),
                      "cache": rel, "bytes": len(data), "lines": data.count(b"\n"),
                      "sha256": got}
    return data


# ---------------------------------------------------------------- arithmetic

def sum311(values):
    """sum() as Python 3.11 and earlier did it for floats: left to right."""
    total = 0
    for v in values:
        total = total + v
    return total


def fit(xs, ys, add=sum):
    """Least-squares line: slope per unit of x, its standard error, the scatter
    about the line, and the mean point (xbar, ybar)."""
    n = len(xs)
    xbar, ybar = add(xs) / n, add(ys) / n
    sxx = add([(x - xbar) ** 2 for x in xs])
    sxy = add([(x - xbar) * (y - ybar) for x, y in zip(xs, ys)])
    b = sxy / sxx
    miss = [y - (ybar + b * (x - xbar)) for x, y in zip(xs, ys)]
    s = math.sqrt(add([m * m for m in miss]) / (n - 2))
    return {"slope": b, "se": s / math.sqrt(sxx), "scatter": s, "xbar": xbar, "ybar": ybar,
            "miss": miss}


def trend(years, values, add=sum):
    """°C per decade, as the chain's trend.py writes it."""
    return 10 * fit(years, values, add)["slope"]


# the three planted mistakes of KnownAnswerTests, and the method of For the Curious 3
def m_correct(years, values):
    return trend(years, values)


def m_per_year(years, values):
    return trend(years, values) / 10


def m_no_constant(years, values):
    x0 = years[0]  # a line through zero at the first year
    return 10 * sum((x - x0) * y for x, y in zip(years, values)) / sum((x - x0) ** 2 for x in years)


def m_position(years, values):
    return trend(list(range(len(values))), values)


def m_first_last(years, values):
    return 10 * (values[-1] - values[0]) / (years[-1] - years[0])


# ---------------------------------------------------------------- the lecture's data

def gistemp_part():
    raw = load("gistemp")
    text = raw.decode("ascii")
    lines = text.split("\n")
    assert lines[-1] == ""
    lines = lines[:-1]
    put("gistemp_lines", len(lines), "lines", "lines of GLB.Ts+dSST.csv (title, header, rows)")
    put("gistemp_title", lines[0], "", "line 1 of the file, verbatim")
    header = lines[1].split(",")
    put("gistemp_columns", len(header), "columns", "fields of line 2: " + " ".join(header))
    rows = [ln.split(",") for ln in lines[2:]]
    put("gistemp_rows", len(rows), "rows", f"data rows, years {rows[0][0]}-{rows[-1][0]}")
    put("gistemp_bytes", len(raw), "bytes", "size of the file")
    put("gistemp_ascii_lf_only", raw.isascii() and b"\r" not in raw, "", "every byte ASCII, no CR")
    stars = [(row[0], header[i]) for row in rows for i, c in enumerate(row) if c == "***"]
    put("gistemp_star_cells", len(stars), "cells", "cells written *** : " +
        "; ".join(f"{y} {c}" for y, c in stars))
    table = {int(row[0]): dict(zip(header, row)) for row in rows}
    jd = {y: float(t["J-D"]) for y, t in table.items() if t["J-D"] != "***"}
    dropped = [y for y, t in table.items() if t["J-D"] == "***"]
    put("gistemp_years_kept", len(jd), "years", f"years with a J-D value: {min(jd)}-{max(jd)}")
    put("gistemp_years_dropped", dropped, "", "years whose J-D is ***")
    months = header[1:13]
    last = max((y, i) for y, t in table.items() for i, m in enumerate(months) if t[m] != "***")
    put("gistemp_last_month", f"{last[0]}-{last[1] + 1:02d}", "", "last month with a value")
    put("gistemp_row_2024", lines[2 + list(table).index(2024)], "", "the row of 2024, verbatim")
    return table, jd, months


def hadcrut_part():
    raw = load("hadcrut_monthly")
    text = raw.decode("ascii")
    rows = list(csv.reader(io.StringIO(text)))
    header, rows = rows[0], rows[1:]
    put("hadcrut_header", ",".join(header), "", "line 1 of the monthly file, verbatim")
    put("hadcrut_lines", text.count("\n"), "lines", "lines of the monthly file (header + months)")
    put("hadcrut_months", len(rows), "months", f"data rows, {rows[0][0]} to {rows[-1][0]}")
    put("hadcrut_bytes", len(raw), "bytes", "size of the monthly file")
    put("hadcrut_ascii_lf_only", raw.isascii() and b"\r" not in raw, "", "every byte ASCII, no CR")
    put("hadcrut_row_2024_12", next(ln for ln in text.split("\n") if ln.startswith("2024-12,")),
        "", "the row of December 2024, verbatim")
    by_year = defaultdict(list)
    for t, a, lo, hi in rows:
        by_year[int(t[:4])].append((float(a), float(lo), float(hi)))
    kept = {y: v for y, v in by_year.items() if len(v) == 12}
    dropped = {y: len(v) for y, v in by_year.items() if len(v) != 12}
    put("hadcrut_years_read", len(by_year), "years", f"{min(by_year)}-{max(by_year)}")
    put("hadcrut_years_kept", len(kept), "years", f"years with 12 months: {min(kept)}-{max(kept)}")
    put("hadcrut_years_dropped", {str(y): n for y, n in dropped.items()}, "months",
        "years with fewer than 12 months, and their count of months")
    yearly = {y: sum(m[0] for m in v) / 12 for y, v in kept.items()}
    mlo = {y: sum(m[1] for m in v) / 12 for y, v in kept.items()}
    mhi = {y: sum(m[2] for m in v) / 12 for y, v in kept.items()}

    araw = load("hadcrut_annual")
    arows = list(csv.reader(io.StringIO(araw.decode("ascii"))))[1:]
    put("hadcrut_annual_lines", araw.count(b"\n"), "lines", "lines of the annual file")
    put("hadcrut_annual_bytes", len(araw), "bytes", "size of the annual file")
    put("hadcrut_annual_years", len(arows), "years", f"{arows[0][0]}-{arows[-1][0]}")
    annual = {int(t): (float(a), float(lo), float(hi)) for t, a, lo, hi in arows}
    put("hadcrut_annual_2026", annual[2026][0], "°C",
        "the annual file's value for 2026 (made from 9 months, no mark)")
    dev = max(abs(annual[y][0] - yearly[y]) for y in range(1880, 2026))
    assert dev < 1e-6, dev
    put("hadcrut_annual_vs_chain_max_diff", dev, "°C",
        "largest |annual file value - mean of the 12 monthly values|, 1880-2025")
    asym = max(abs((annual[y][2] - annual[y][0]) - (annual[y][0] - annual[y][1]))
               for y in range(1880, 2026))
    put("hadcrut_annual_limits_asymmetry_max", asym, "°C",
        "largest |(upper - value) - (value - lower)| of the annual file, 1880-2025")
    for name in ("hadcrut_5020", "hadcrut_5100"):
        t = load(name).decode("ascii").rstrip("\n").split("\n")
        put(f"{name}_last_month", t[-1].split(",")[0], "", f"last row of {FILES[name][0]}")
    return yearly, annual, mlo, mhi


def byte_sum(row_text):
    b = (row_text + "\n").encode("ascii")
    s = sum(b)
    return {"cells": len(b), "hex": " ".join(f"{x:02X}" for x in b), "sum": s, "last_byte": s % 256}


def lecture(table, jd, months, had, annual, mlo, mhi):
    years = list(range(1880, 2026))
    common = sorted(set(jd) & set(had))
    assert common == years
    put("years_in_both", len(common), "years", f"{common[0]}-{common[-1]}")

    # baselines
    ref = range(1961, 1991)
    g_sum = sum(jd[y] for y in ref)
    put("gistemp_sum_1961_1990", r(g_sum, 2), "°C", "sum of GISTEMP J-D, 1961-1990 (30 values)")
    g_off = g_sum / 30
    h_off = sum(had[y] for y in ref) / 30
    put("gistemp_mean_1961_1990", g_off, "°C", "the sum / 30")
    put("hadcrut_mean_1961_1990", h_off, "°C", "mean of the yearly means 1961-1990")
    put("gistemp_mean_1951_1980", sum(jd[y] for y in range(1951, 1981)) / 30, "°C",
        "mean of GISTEMP J-D over its own reference period")
    G = {y: jd[y] - g_off for y in years}
    H = {y: had[y] - h_off for y in years}

    for y in (2024, 2025):
        put(f"gistemp_{y}_own", jd[y], "°C", f"J-D of {y}")
        put(f"hadcrut_{y}_own", had[y], "°C", f"mean of the 12 months of {y}")
        put(f"gistemp_{y}_1961_1990", G[y], "°C", f"J-D of {y} minus gistemp_mean_1961_1990")
        put(f"hadcrut_{y}_1961_1990", H[y], "°C", f"{y} minus hadcrut_mean_1961_1990")
        put(f"diff_{y}_own", jd[y] - had[y], "°C", "GISTEMP minus HadCRUT5, own baselines")
        put(f"diff_{y}_1961_1990", G[y] - H[y], "°C", "GISTEMP minus HadCRUT5, both on 1961-1990")

    # the two teams, before and after the move
    for tag, a, b in (("own", jd, had), ("1961_1990", G, H)):
        d = {y: a[y] - b[y] for y in years}
        put(f"mean_diff_{tag}", sum(d.values()) / len(d), "°C",
            "mean of GISTEMP - HadCRUT5 over 1880-2025 (146 years)")
        put(f"mean_abs_diff_{tag}", sum(abs(v) for v in d.values()) / len(d), "°C",
            "mean of |GISTEMP - HadCRUT5| over 146 years")
        put(f"years_within_005_{tag}", sum(abs(v) <= 0.05 for v in d.values()), "years of 146",
            "years with |GISTEMP - HadCRUT5| <= 0.05 °C")
        put(f"years_gistemp_above_{tag}", sum(v > 0 for v in d.values()), "years of 146",
            "years with GISTEMP above HadCRUT5; below in "
            + ", ".join(str(y) for y in years if d[y] <= 0) if tag == "own" else
            "years with GISTEMP above HadCRUT5")
        ymax = max(years, key=lambda y: abs(d[y]))
        put(f"largest_diff_{tag}", {"year": ymax, "value": d[ymax]}, "°C",
            "the year of the largest |GISTEMP - HadCRUT5|, and the difference")
        hw = {y: (annual[y][2] - annual[y][1]) / 2 for y in years}
        put(f"years_inside_band_{tag}", sum(abs(d[y]) <= hw[y] for y in years), "years of 146",
            "years with |GISTEMP - HadCRUT5| <= half of (upper - lower) of the annual file")
    for y in (1880, 1950, 2024):
        put(f"band_halfwidth_{y}", (annual[y][2] - annual[y][1]) / 2, "°C",
            f"(upper - lower) / 2 of HadCRUT5's annual file, {y}")
        put(f"band_halfwidth_from_monthly_{y}", (mhi[y] - mlo[y]) / 2, "°C",
            f"(mean of 12 monthly upper - mean of 12 monthly lower) / 2, {y} (not used)")

    # trends 1970-2025
    ty = list(range(1970, 2026))
    put("trend_years", len(ty), "years", "1970-2025")
    fits = {}
    for name, series in (("gistemp", G), ("hadcrut", H)):
        f = fit(ty, [series[y] for y in ty])
        fits[name] = f
        put(f"trend_{name}", 10 * f["slope"], "°C per decade", "least-squares slope x 10, 1970-2025, on 1961-1990")
        put(f"trend_{name}_se", 10 * f["se"], "°C per decade",
            "standard error of the slope: scatter / sqrt(sum (x - xbar)^2), x 10")
        put(f"trend_{name}_scatter", f["scatter"], "°C", "sqrt(sum of squared misses / (n - 2))")
        for yy in (1970, 2025):
            put(f"line_{name}_{yy}", f["ybar"] + f["slope"] * (yy - f["xbar"]), "°C",
                f"the fitted line at {yy}")
        put(f"rise_{name}_1970_2025", f["slope"] * 55, "°C", "slope per year x 55 years (5.5 decades)")
        own = fit(ty, [(jd if name == "gistemp" else had)[y] for y in ty])
        put(f"trend_{name}_own_baseline", 10 * own["slope"], "°C per decade",
            "the same fit before the move to 1961-1990")
        put(f"trend_{name}_311", trend(ty, [series[y] for y in ty], add=sum311), "°C per decade",
            "the same fit with sum() done left to right, as Python 3.11 does")
    gm = dict(zip(ty, fits["gistemp"]["miss"]))
    ymax, ymin = max(gm, key=gm.get), min(gm, key=gm.get)
    put("gistemp_largest_miss_above", {"year": ymax, "value": gm[ymax]}, "°C", "largest point - line")
    put("gistemp_largest_miss_below", {"year": ymin, "value": gm[ymin]}, "°C", "most negative point - line")
    dtr = NUM["trend_hadcrut"]["value"] - NUM["trend_gistemp"]["value"]
    put("trend_difference", dtr, "°C per decade", "trend_hadcrut - trend_gistemp")
    put("trend_difference_percent", 100 * dtr / NUM["trend_gistemp"]["value"], "%",
        "trend_difference / trend_gistemp x 100")
    fd = fit(ty, [H[y] - G[y] for y in ty])
    put("trend_of_yearly_difference", 10 * fd["slope"], "°C per decade",
        "line fitted to HadCRUT5 - GISTEMP per year, 1970-2025")
    put("trend_of_yearly_difference_se", 10 * fd["se"], "°C per decade", "its standard error")
    put("trend_of_yearly_difference_scatter", fd["scatter"], "°C", "scatter of the difference about its line")
    lines = difference_part(years, G, H, fits, fd)
    seed_part(ty, [G[y] for y in ty])

    # first and last year only (For the Curious 3)
    for name, series in (("gistemp", G), ("hadcrut", H)):
        put(f"first_last_{name}", m_first_last(ty, [series[y] for y in ty]), "°C per decade",
            "(2025 value - 1970 value) / 5.5 decades")
    put("first_last_gistemp_values", {"1970": G[1970], "2025": G[2025]}, "°C", "GISTEMP on 1961-1990")
    put("first_last_se", fits["gistemp"]["scatter"] * math.sqrt(2) / 5.5, "°C per decade",
        "scatter x sqrt(2) / 5.5")

    # *** of 2026 read as 0.0 in yearly_gistemp.py
    bad = dict(jd)
    bad[2026] = 0.0
    put("planted_star_gistemp_rows", len(bad), "rows", "results/gistemp.csv with 2026 kept as 0.0")
    put("planted_star_anomalies_rows", len(set(bad) & set(had)), "rows", "years in both tables")
    put("planted_star_trend", trend(ty, [bad[y] - g_off for y in ty]), "°C per decade",
        "GISTEMP 1970-2025 with the bad table (2026 is not in the window)")
    put("planted_star_gistemp_1970_2026", trend(ty + [2026], [bad[y] - g_off for y in ty + [2026]]),
        "°C per decade", "GISTEMP alone over 1970-2026 with 2026 as 0.0 (on no slide)")

    # four values by hand, floats, tolerance
    four = [jd[y] for y in (2021, 2022, 2023, 2024)]
    put("four_values", four, "°C", "GISTEMP J-D 2021-2024")
    s314, s311 = sum(four), sum311(four)
    put("four_sum_312plus", repr(s314), "°C", "repr(sum(four)) on Python >= 3.12 (Neumaier)")
    put("four_mean_312plus", repr(s314 / 4), "°C", "repr(sum(four) / len(four))")
    put("four_sum_311", repr(s311), "°C", "repr of the left-to-right sum, as Python 3.11")
    put("four_mean_311", repr(s311 / 4), "°C", "repr(that sum / 4)")
    put("four_mean_minus_10475", abs(s314 / 4 - 1.0475), "°C", "abs(mean(four) - 1.0475) on 3.12+")
    put("four_mean_equals_10475_312plus", s314 / 4 == 1.0475, "", "mean(four) == 1.0475")
    put("four_mean_nminus1", s314 / 3, "°C", "sum / (N - 1)")
    put("four_mean_nminus1_error", abs(s314 / 3 - 1.0475), "°C", "abs(sum / 3 - 1.0475)")
    put("tolerance_over_rounding", 1e-9 / abs(s314 / 4 - 1.0475), "", "1e-9 / 2.2e-16")
    # ToleranceWindow: two codes of mean, the one test, a tolerance chosen by the room
    expected_text = repr(s311 / 4)                   # "1.0475", as the test writes it
    assert expected_text == "1.0475"
    TOLERANCE.update({
        "expected": expected_text, "values": four, "python": "3.12 or later",
        "codes": [
            {"id": "right", "label": "sum / N", "result": repr(s314 / 4),
             "miss": abs(s314 / 4 - 1.0475)},
            {"id": "n_minus_1", "label": "sum / (N − 1)", "result": repr(s314 / 3),
             "miss": abs(s314 / 3 - 1.0475)}],
        "last_digit": 10.0 ** -len(expected_text.partition(".")[2]),
        "presets": [0, 1e-9],
        "axis": [-18, 0],
        "note": "miss = abs(result - 1.0475); a test passes when miss <= tolerance; tolerance 0 "
                "is the == of the first test; last_digit: the last digit written of 1.0475"})
    getcontext().prec = 60
    put("stored_085", f"{Decimal(0.85):.20f}", "", "Decimal(0.85), 20 decimals")
    exact = sum(Decimal(v) for v in four)
    put("four_exact_sum_of_stored", f"{exact:.22f}", "", "sum of the four stored values, exactly")
    put("four_dist_419", float(abs(Decimal(4.19) - exact)), "", "|4.19 (stored) - exact sum|")
    put("four_dist_419m", float(abs(Decimal(s314) - exact)), "",
        "|4.1899999999999995 - exact sum|")

    # the room's table and the whole of 2026 (exact decimal arithmetic)
    row = table[2026]
    jul_dec = [row[m] for m in months[6:]]
    put("room_row", jul_dec, "°C", "GISTEMP Jul-Dec 2026 as printed")
    nums = [Decimal(v) for v in jul_dec if v != "***"]
    put("room_sum", float(sum(nums)), "°C", "sum of the five numbers")
    put("room_div5", float(sum(nums) / 5), "°C", "sum / 5 (procedure B)")
    put("room_div6", float(sum(nums) / 6), "°C", "sum / 6 (procedure A)")
    year = [Decimal(row[m]) for m in months if row[m] != "***"]
    put("y2026_months", len(year), "months", "months of 2026 with a value")
    put("y2026_sum", float(sum(year)), "°C", "their sum")
    put("y2026_div11", float(sum(year) / 11), "°C", "sum / 11")
    put("y2026_div12", float(sum(year) / 12), "°C", "sum / 12")
    put("y2026_DN", row["D-N"], "°C", "NASA's D-N of 2026 (Dec 2025-Nov 2026)")
    put("y2026_JD", row["J-D"], "", "NASA's J-D of 2026")

    # a line of 0.02 °C per year through trend
    line = [0.02 * (y - 1970) for y in ty]
    put("trend_of_line", repr(trend(ty, line)), "°C per decade", "repr(trend(years, 0.02*(y-1970)))")

    # one row's bytes
    bs = byte_sum(NUM["hadcrut_row_2024_12"]["value"])
    put("rowsum_cells", bs["cells"], "bytes", "characters of the row + the line end")
    put("rowsum_hex", bs["hex"], "", "the bytes in hexadecimal")
    put("rowsum_sum", bs["sum"], "", "sum of the bytes")
    put("rowsum_checksum", bs["last_byte"], "", "sum mod 256")
    changed = NUM["hadcrut_row_2024_12"]["value"][:-1] + "8"
    bs2 = byte_sum(changed)
    put("rowsum_changed_sum", bs2["sum"], "", f"the same with the last digit 8: {changed}")
    put("rowsum_changed_checksum", bs2["last_byte"], "", "its sum mod 256")

    # known-answer tests and the three planted mistakes
    tests = {
        "T1 line 0.02 per year": (ty, [0.02 * (y - 1970) for y in ty], 0.20),
        "T2 constant 0.5": (ty, [0.5] * len(ty), 0.0),
        "T3 line + 0.10": (ty, [0.02 * (y - 1970) + 0.10 for y in ty], 0.20),
        "T4 line, 2000 missing": ([y for y in ty if y != 2000],
                                  [0.02 * (y - 1970) for y in ty if y != 2000], 0.20),
    }
    methods = {"no mistake": m_correct, "per year, not per decade": m_per_year,
               "no constant term": m_no_constant, "position used as the year": m_position,
               "first and last year only (For the Curious)": m_first_last}
    gvals = [G[y] for y in ty]
    rows = []
    for mname, m in methods.items():
        res = {t: m(xs, ys) for t, (xs, ys, _) in tests.items()}
        passes = sum(abs(res[t] - tests[t][2]) <= 1e-9 for t in tests)
        rows.append({"method": mname, "returns": res, "passes": passes,
                     "on_gistemp": m(ty, gvals), "on_gistemp_own": m(ty, [jd[y] for y in ty])})
        key = mname.split(" (")[0].replace(",", "").replace(" ", "_")
        put(f"kat_{key}", {"returns": {t[:2]: v for t, v in res.items()}, "passes": passes,
                           "on_gistemp": m(ty, gvals)}, "°C per decade",
            "the four tests (tolerance 1e-9) and the value on GISTEMP 1970-2025, 1961-1990")
    put("kat_no_constant_on_nasa_baseline", m_no_constant(ty, [jd[y] for y in ty]), "°C per decade",
        "no constant term, GISTEMP on its own 1951-1980 baseline")

    # derived tables for the demos
    two = {"source": "GISTEMP v4 GLB.Ts+dSST.csv (J-D) and HadCRUT.5.2.0.0 global monthly "
                     "(yearly mean of 12 months); limits from the HadCRUT.5.2.0.0 annual file",
           "series": {"gistemp": {"name": "GISTEMP", "own_period": [1951, 1980]},
                      "hadcrut5": {"name": "HadCRUT5", "own_period": [1961, 1990]}},
           "reference_period": [ref[0], ref[-1]],
           "reference_means": {"gistemp": g_off, "hadcrut5": h_off},
           "trend_period": [ty[0], ty[-1]],
           "near": 0.05,
           "difference": "HadCRUT5 minus GISTEMP; the line is fitted to it, and its slope and ± "
                         "(°C per decade) are the same on either baseline",
           "difference_lines": lines,
           "columns": ["year", "gistemp_own", "hadcrut5_own", "hadcrut5_lower", "hadcrut5_upper"],
           "rows": [[y, jd[y], round(had[y], 7), annual[y][1], annual[y][2]] for y in years]}
    words = {"T1 line 0.02 per year": "a line: 0.02 °C more each year",
             "T2 constant 0.5": "0.5 °C in every year",
             "T3 line + 0.10": "the line, 0.10 °C higher",
             "T4 line, 2000 missing": "the line without the year 2000"}
    assert list(words) == list(tests)
    # the same four lines of words, checked against the series they describe
    assert tests["T1 line 0.02 per year"][1][1] - tests["T1 line 0.02 per year"][1][0] == 0.02
    assert set(tests["T2 constant 0.5"][1]) == {0.5}
    assert abs(tests["T3 line + 0.10"][1][0] - tests["T1 line 0.02 per year"][1][0] - 0.10) < 1e-12
    assert set(ty) - set(tests["T4 line, 2000 missing"][0]) == {2000}
    ids = {"no mistake": "none", "per year, not per decade": "per_year",
           "no constant term": "no_constant", "position used as the year": "position",
           "first and last year only (For the Curious)": "first_last"}
    for row in rows:
        row["id"] = ids[row["method"]]
    tst = {"years": ty, "tolerance": 1e-9,
           "tests": {t: {"years": xs, "values": ys, "expected": e, "words": words[t]}
                     for t, (xs, ys, e) in tests.items()},
           "gistemp_1961_1990": gvals, "gistemp_period": [ty[0], ty[-1]], "table": rows}
    return two, tst, G, H


# ---------------------------------------------------------------- the ± of a difference, the seed

STARTS = (1970, 1980, 1990, 2000)   # the first year of the line through the differences


def neighbours(miss):
    """r between a year's miss and the next year's."""
    return pearson(miss[:-1], miss[1:])


def widen(r1):
    """The factor on a ± when neighbours are alike: sqrt((1 + r) / (1 - r))."""
    return math.sqrt((1 + r1) / (1 - r1))


def difference_part(years, G, H, fits, fd):
    """The ± of HadCRUT5's trend minus GISTEMP's, three ways, and the line
    through the yearly differences from four start years."""
    dtr = NUM["trend_difference"]["value"]
    sg, sh = 10 * fits["gistemp"]["se"], 10 * fits["hadcrut"]["se"]
    ind = math.sqrt(sg ** 2 + sh ** 2)
    put("trend_difference_se_independent", ind, "°C per decade",
        "sqrt(trend_gistemp_se^2 + trend_hadcrut_se^2): the rule for two independent numbers")
    put("trend_difference_ratio_independent", dtr / ind, "", "trend_difference / that")
    se = 10 * fd["se"]
    put("trend_difference_ratio_paired", dtr / se, "",
        "trend_difference / trend_of_yearly_difference_se")
    paired = sg * fd["scatter"] / fits["gistemp"]["scatter"]
    assert abs(paired - se) < 1e-12, "the same years: the ± goes as the scatter"
    put("trend_difference_se_from_scatter", paired, "°C per decade",
        "trend_gistemp_se x (scatter of the differences / scatter of GISTEMP): the same 56 years")
    r_two = pearson(fits["gistemp"]["miss"], fits["hadcrut"]["miss"])
    put("misses_correlation", r_two, "", "r of the two series' misses, year by year, 1970-2025")
    assert abs(math.sqrt(sg ** 2 + sh ** 2 - 2 * r_two * sg * sh) - se) < 1e-12
    ty = list(range(1970, 2026))
    put("misses_2024", {n: fits[n]["miss"][ty.index(2024)] for n in ("gistemp", "hadcrut")}, "°C",
        "2024 minus each series' line")
    root = math.sqrt(sum((y - sum(ty) / len(ty)) ** 2 for y in ty))
    assert abs(10 * fits["gistemp"]["scatter"] / root - sg) < 1e-12
    put("trend_years_root", root, "years",
        "sqrt(sum (x - xbar)^2) over the years 1970-2025: the same for every line through them")

    # neighbouring years alike
    r1 = neighbours(fd["miss"])
    r2 = pearson(fd["miss"][:-2], fd["miss"][2:])
    put("difference_neighbours_r", r1, "", "r of a year's miss of the difference and the next year's")
    put("difference_two_apart_r", r2, "", "the same two years apart")
    put("difference_neighbours_factor", (1 + r1) / (1 - r1), "", "(1 + r) / (1 - r)")
    put("difference_neighbours_series", 1 + 2 * sum(round(r1, 2) ** k for k in range(1, 200)), "",
        "1 + 2 (r + r^2 + r^3 + ...) with r = 0.51")
    put("difference_neighbours_years", len(ty) * (1 - r1) / (1 + r1), "years",
        "56 / that factor: independent years with the same ±")
    put("trend_difference_se_neighbours", se * widen(r1), "°C per decade", "± x sqrt(factor)")
    put("trend_difference_ratio_neighbours", dtr / (se * widen(r1)), "", "trend_difference / that")
    # the check: 4000 simulated sets of 56 misses, each year r x the year before + a new draw
    rng = random.Random(2027)
    slopes, ses = [], []
    for _ in range(4000):
        m, row = rng.gauss(0, 1), []
        for _ in ty:
            row.append(m)
            m = r1 * m + math.sqrt(1 - r1 ** 2) * rng.gauss(0, 1)
        f = fit(ty, row)
        slopes.append(f["slope"])
        ses.append(f["se"] ** 2)
    spread = math.sqrt(sum(b * b for b in slopes) / len(slopes))   # the true slope is 0
    put("neighbours_simulated_factor", spread / math.sqrt(sum(ses) / len(ses)), "",
        "4000 simulated series of 56 years with r between neighbours and no trend (seed 2027): "
        "scatter of the fitted slopes / the ± that takes the years as independent; compare sqrt(factor)")

    out = []
    for start in STARTS:
        ys = [y for y in years if y >= start]
        d, g = fit(ys, [H[y] - G[y] for y in ys]), fit(ys, [G[y] for y in ys])
        h = fit(ys, [H[y] for y in ys])
        r1 = neighbours(d["miss"])
        out.append({"from": start, "to": ys[-1], "years": len(ys), "slope": 10 * d["slope"],
                    "se": 10 * d["se"], "ratio": d["slope"] / d["se"], "scatter": d["scatter"],
                    "neighbours_r": r1, "se_neighbours": 10 * d["se"] * widen(r1),
                    "line_1961_1990": {"at_from": d["ybar"] + d["slope"] * (start - d["xbar"]),
                                       "at_to": d["ybar"] + d["slope"] * (ys[-1] - d["xbar"])},
                    "gistemp": [10 * g["slope"], 10 * g["se"]],
                    "hadcrut5": [10 * h["slope"], 10 * h["se"]],
                    "percent_of_gistemp": 100 * d["slope"] / g["slope"]})
    put("trend_difference_by_start", {str(o["from"]): {k: o[k] for k in (
        "years", "slope", "se", "ratio", "neighbours_r", "se_neighbours", "gistemp",
        "percent_of_gistemp")} for o in out}, "°C per decade",
        "line fitted to HadCRUT5 - GISTEMP from each start year to 2025; ± from the scatter about it")
    return out


# Runs without a seed cannot be repeated: figures/data/p12/record_unseeded.py ran
# trend_resampled.drawn six times without one and kept the years of each first
# draw and its 1000 slopes (31 Dec 2026; the two runs of 22 Dec kept five years only).
UNSEEDED = REPO / "figures" / "data" / "p12" / "unseeded_runs.json"
SEEDS = {}       # SeededDraws (p12_seeds.json)
TOLERANCE = {}   # ToleranceWindow (p12_tolerance.json)
HIST_WIDTH = 0.0025   # °C per decade, one bar of the slopes' histogram


def seed_part(ty, values):
    """The ± of GISTEMP's trend from 1000 draws of its years, with and without
    a seed, and a small rule that makes "random" numbers by hand."""
    path = REPO / "figures" / "data" / "p12" / "trend_resampled.py"
    spec = importlib.util.spec_from_file_location("trend_resampled", path)
    step = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(step)
    recorded = json.loads(UNSEEDED.read_text(encoding="utf-8"))
    drawn = [(None, q["slopes"], q["first"]) for q in recorded["runs"]]
    for seed in (2027, 2027, 1):
        slopes, first = step.drawn(ty, values, seed)
        error, five = step.resampled(ty, values, seed)
        assert error == step.scatter(slopes) and five == first[:5]
        drawn.append((seed, slopes, first))
    runs, full = [], []
    for seed, slopes, first in drawn:
        error = step.scatter(slopes)
        line = f"± {error:.6f} °C per decade from {step.DRAWS} draws\n"
        q = {"seed": seed, "first": first[:5], "error": f"{error:.6f}",
             "sha256_16": hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]}
        runs.append(q)
        full.append(dict(q, first=first, slopes=slopes, line=line))
    n_un = len(recorded["runs"])
    assert runs[n_un] == runs[n_un + 1] and len({q["sha256_16"] for q in runs}) == len(runs) - 1
    assert all(len(f["first"]) == len(ty) and len(f["slopes"]) == step.DRAWS for f in full)
    put("seed_runs", runs, "°C per decade",
        "figures/data/p12/trend_resampled.py: 1000 draws of the 56 years, each put back; ± = the "
        f"scatter of the 1000 slopes; seed null = no seed (recorded {recorded['recorded']} with "
        f"Python {recorded['python']}, figures/data/p12/unseeded_runs.json, not repeatable)")
    un_err = [float(q["error"]) for q in runs[:n_un]]
    put("seed_unseeded_error_range", [min(un_err), max(un_err)], "°C per decade",
        f"smallest and largest ± of the {n_un} recorded runs without a seed")
    # the histogram of the slopes: one bin grid for every run
    lo = math.floor(min(min(f["slopes"]) for f in full) / HIST_WIDTH) * HIST_WIDTH
    hi = math.ceil(max(max(f["slopes"]) for f in full) / HIST_WIDTH) * HIST_WIDTH
    nbins = round((hi - lo) / HIST_WIDTH)

    def counts(slopes):
        c = [0] * nbins
        for b in slopes:
            c[min(nbins - 1, int((b - lo) / HIST_WIDTH))] += 1
        return c

    def mean_of(slopes):
        return sum(slopes) / len(slopes)

    def entry(f):
        return {"first": f["first"], "error": f["error"], "sha256_16": f["sha256_16"],
                "line": f["line"], "mean": r(mean_of(f["slopes"]), 6),
                "counts": counts(f["slopes"])}

    by_seed = {}
    for f in full[n_un:]:
        by_seed.setdefault(str(f["seed"]), entry(f))
    SEEDS.update({
        "years": ty, "draws": step.DRAWS, "file": "results/trend_error.txt",
        "trend": r(NUM["trend_gistemp"]["value"], 6), "trend_se": r(NUM["trend_gistemp_se"]["value"], 6),
        "hist": {"lo": r(lo, 6), "width": HIST_WIDTH, "bins": nbins},
        "unseeded": [entry(f) for f in full[:n_un]], "seeded": by_seed,
        "recorded": {"date": recorded["recorded"], "python": recorded["python"]},
        "note": "slopes and ± in °C per decade; sha256_16: the first 16 hex digits of the sha256 "
                "of the file's one line (line); unseeded: recorded runs, shown in turn"})

    # next = (5 x + 3) mod 16, from the seed 7
    x, chain = 7, []
    for _ in range(16):
        nxt = (5 * x + 3) % 16
        chain.append({"from": x, "times5plus3": 5 * x + 3, "next": nxt,
                      "scaled": nxt / 16 * 56, "year": 1970 + int(nxt / 16 * 56)})
        x = nxt
    assert x == 7 and len({c["next"] for c in chain}) == 16
    put("seed_rule", chain, "", "next = remainder of (5 x previous + 3) / 16, seed 7; scaled = "
        "next / 16 x 56; the year = 1970 + the whole part of scaled; all 16 numbers come before "
        "7 returns")


# ---------------------------------------------------------------- conda

def vkey(v):
    return tuple(int(p) for p in v.split("."))


def releases(name, label="main"):
    """First upload (UTC date) of each final version that carries the label."""
    first = {}
    for f in json.loads(load(name)):
        v = f["version"]
        if label not in f.get("labels", []) or not all(p.isdigit() for p in v.split(".")):
            continue
        day = f["upload_time"][:10]
        if v not in first or day < first[v]:
            first[v] = day
    return dict(sorted(first.items(), key=lambda kv: vkey(kv[0])))


def newest(rel, prefix, on):
    ok = [v for v, d in rel.items() if d <= on and (prefix is None or v == prefix
                                                    or v.startswith(prefix + "."))]
    return max(ok, key=vkey) if ok else None


def conda_part():
    mpl = releases("mpl_files")
    since = {v: d for v, d in mpl.items() if vkey(v) >= (3, 10, 0)}
    put("mpl_releases_since_3_10", since, "date (UTC, first upload with label main)",
        "api.anaconda.org/package/conda-forge/matplotlib-base/files, read 17 Dec 2026")
    lines = {"- matplotlib-base": None, "- matplotlib-base=3.10": "3.10",
             "- matplotlib-base=3.10.8": "3.10.8"}
    on = {}
    for day in ("2025-12-01", "2026-04-30", "2026-12-17"):
        on[day] = {ln: newest(mpl, p, day) for ln, p in lines.items()}
    put("version_on_date", on, "", "newest release the line allows that was uploaded by that day")
    py = releases("python_files")
    put("python_newest_3_14", newest(py, "3.14", "2026-12-17"), "", "newest python 3.14.x on conda-forge")
    put("python_newest_3_15", newest(py, "3.15", "2026-12-17"), "", "newest python 3.15.x on conda-forge")
    put("python_3_14_newest_date", py[NUM["python_newest_3_14"]["value"]], "", "its first upload")
    put("python_3_15_newest_date", py[NUM["python_newest_3_15"]["value"]], "", "its first upload")
    sm = releases("snakemake_files")
    put("snakemake_minimal_newest", newest(sm, None, "2026-12-17"), "",
        "newest snakemake-minimal on bioconda")
    gv = releases("graphviz_files")
    put("graphviz_newest", newest(gv, None, "2026-12-17"), "", "newest graphviz on conda-forge")
    counts, versions = {}, {}
    for plat in ("osx-arm64", "osx-64", "win-64", "linux-64"):
        links = json.loads(load(f"solve_{plat}"))["actions"]["LINK"]
        counts[plat] = len({p["name"] for p in links})
        versions[plat] = {p["name"]: p["version"] for p in links
                          if p["name"] in ("python", "matplotlib-base", "numpy")}
    put("packages_python314_mpl311", counts, "packages",
        "packages a dry-run solve of python=3.14 matplotlib-base=3.11 installs (conda-forge)")
    put("packages_python314_mpl311_versions", versions, "", "python, matplotlib-base, numpy in that solve")
    rel = {"read": "2026-12-17", "source": f"{API}/conda-forge/matplotlib-base/files",
           "rule": "first upload with the label main; final versions only",
           "releases": [[v, d] for v, d in since.items()],
           "lines": list(lines), "states": on}
    return rel


# ---------------------------------------------------------------- the seminar

def station_yearly(city):
    text = load(f"ghcnd_{city}").decode("utf-8")
    acc = defaultdict(list)
    for row in csv.DictReader(io.StringIO(text)):
        t = (row.get("TAVG") or "").strip()
        if t:
            acc[int(row["DATE"][:4])].append(int(t) / 10)  # tenths of °C
    # scripts/yearly.py: mean of each year with >= 350 days, rounded to 3 decimals
    return {y: r(sum(v) / len(v), 3) for y, v in acc.items() if len(v) >= 350}


def station_fit(yearly, first, last):
    ys = [y for y in sorted(yearly) if first <= y <= last]
    f = fit([y - first for y in ys], [yearly[y] for y in ys])
    return {"years": len(ys), "slope": r(10 * f["slope"], 2), "error": r(10 * f["se"], 2)}


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return sab / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


def seminar_part():
    yearly = {c: station_yearly(c) for c in STATIONS}
    out = {"source": f"{GHCND}/<code>.csv, TAVG, read 17 Dec 2026",
           "stations": {c: code for c, (code, _) in STATIONS.items()}, "fits": {}, "compare": {}}
    for c, t in yearly.items():
        full = all(y in t for y in range(1991, 2025))
        out["fits"][c] = {p: station_fit(t, *map(int, p.split("-"))) for p in ("1991-2024", "1961-1990")}
        out["fits"][c]["all_years_1991_2024"] = full
        b, a = out["fits"][c]["1961-1990"], out["fits"][c]["1991-2024"]
        d = a["slope"] - b["slope"]
        e = math.sqrt(b["error"] ** 2 + a["error"] ** 2)
        out["compare"][c] = {"before": b["slope"], "after": a["slope"], "difference": r(d, 2),
                             "error": r(e, 2), "ratio": r(d / e, 2)}
    put("seminar_fits", {c: {p: v for p, v in f.items() if p != "all_years_1991_2024"}
                         for c, f in out["fits"].items()}, "°C per decade",
        "scripts/fit.py of the seminar: least squares on the yearly TAVG means (>= 350 days, "
        "rounded to 3 decimals); slope and ± x 10, rounded to 2 decimals")
    put("seminar_complete_1991_2024", {c: f["all_years_1991_2024"] for c, f in out["fits"].items()},
        "", "every year 1991-2024 has >= 350 days of TAVG")
    put("seminar_compare", out["compare"], "°C per decade",
        "scripts/compare.py: after - before of the rounded slopes; ± = sqrt(e1^2 + e2^2)")
    v = out["compare"]["Vilnius"]
    put("seminar_vilnius_by_hand", {"difference": v["difference"], "error": v["error"]},
        "°C per decade", "0.55 - 0.14 and sqrt(0.21^2 + 0.11^2) from the two fit files")
    corr = {}
    for a, b in (("Vilnius", "Kaunas"), ("Helsinki", "Warsaw"), ("Vilnius", "Reykjavik")):
        ys = [y for y in range(1961, 2025) if y in yearly[a] and y in yearly[b]]
        corr[f"{a}-{b}"] = r(pearson([yearly[a][y] for y in ys], [yearly[b][y] for y in ys]), 2)
    put("seminar_correlations_1961_2024", corr, "", "Pearson r of the yearly means, years in both")
    # section 4's question, Warsaw against Vilnius over the same 34 years: the two slopes as
    # if independent, and the line through the difference of each year (the lecture's rule)
    a, b = "Warsaw", "Vilnius"
    ys = list(range(1991, 2025))
    assert all(y in yearly[a] and y in yearly[b] for y in ys)
    fa, fb = (fit(ys, [yearly[c][y] for y in ys]) for c in (a, b))
    fd = fit(ys, [yearly[a][y] - yearly[b][y] for y in ys])
    ra, rb = out["fits"][a]["1991-2024"], out["fits"][b]["1991-2024"]
    ind = math.sqrt(ra["error"] ** 2 + rb["error"] ** 2)
    r_two, r1 = pearson(fa["miss"], fb["miss"]), neighbours(fd["miss"])
    sa, sb = 10 * fa["se"], 10 * fb["se"]
    assert abs(math.sqrt(sa ** 2 + sb ** 2 - 2 * r_two * sa * sb) - 10 * fd["se"]) < 1e-12
    out["same_years"] = {f"{a}-{b}": {
        "years": len(ys),
        "independent": {"difference": r(ra["slope"] - rb["slope"], 2), "error": r(ind, 2),
                        "ratio": r(r(ra["slope"] - rb["slope"], 2) / r(ind, 2), 1)},
        "misses_r": r(r_two, 2),
        "difference_each_year": {"slope": r(10 * fd["slope"], 2), "error": r(10 * fd["se"], 2),
                                 "ratio": r(fd["slope"] / fd["se"], 1),
                                 "scatter": r(fd["scatter"], 2)},
        "neighbours": {"r": r(r1, 2), "error": r(10 * fd["se"] * widen(r1), 2),
                       "ratio": r(fd["slope"] / (fd["se"] * widen(r1)), 1)}}}
    put("seminar_warsaw_minus_vilnius", out["same_years"][f"{a}-{b}"], "°C per decade",
        "1991-2024, the same 34 years. independent: the two rounded slopes and sqrt(e1^2 + e2^2); "
        "misses_r: r of the two stations' misses from their lines; difference_each_year: the line "
        "through Warsaw - Vilnius per year; neighbours: its ± x sqrt((1 + r) / (1 - r))")
    put("seminar_test_known_answer", repr(trend(list(range(1991, 2025)),
                                                [0.02 * (y - 1991) for y in range(1991, 2025)])),
        "°C per decade", "the fit on a series rising 0.20 °C per decade, 1991-2024")
    out["yearly"] = {c: {str(y): t[y] for y in sorted(t) if 1961 <= y <= 2024} for c, t in yearly.items()}
    return out


# ---------------------------------------------------------------- published numbers

PUBLISHED = {
    "hadcrut_version_date": {
        "value": "HadCRUT.5.2.0.0, 18 Sep 2026", "source": "https://www.metoffice.gov.uk/hadobs/hadcrut5/",
        "quote": "Data set version updated to HadCRUT.5.2.0.0 on 18/09/2026"},
    "hadcrut_reference_period": {
        "value": "1961-1990", "source": "https://www.metoffice.gov.uk/hadobs/hadcrut5/",
        "quote": "HadCRUT5 is a gridded dataset of global historical surface temperature anomalies "
                 "relative to a 1961-1990 reference period."},
    "hadcrut_licence": {
        "value": "Open Government Licence v3", "source": "https://www.metoffice.gov.uk/hadobs/hadcrut5/",
        "quote": "Data are available from the download page without charge under the Open Government "
                 "License v3."},
    "hadcrut_citation": {
        "value": "Morice et al. (2021), JGR Atmospheres 126, e2019JD032361, doi:10.1029/2019JD032361",
        "source": "https://www.metoffice.gov.uk/hadobs/hadcrut5/",
        "quote": "Morice, C. P., Kennedy, J. J., Rayner, N. A., Winn, J. P., Hogan, E., Killick, R. E., "
                 "et al. (2021). An updated assessment of near-surface temperature change from 1850: "
                 "the HadCRUT5 data set. Journal of Geophysical Research: Atmospheres, 126, "
                 "e2019JD032361. https://doi.org/10.1029/2019JD032361"},
    "hadcrut_inputs": {
        "value": "CRUTEM5 and HadSST4", "source": "https://www.metoffice.gov.uk/hadobs/hadcrut5/",
        "quote": "The gridded data are a blend of the CRUTEM5 land-surface air temperature dataset and "
                 "the HadSST4 sea-surface temperature (SST) dataset."},
    "gistemp_reference_period": {
        "value": "1951-1980",
        "source": "https://web.archive.org/web/20261213133446/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt",
        "quote": "GLOBAL Land-Ocean Temperature Index in 0.01 degrees Celsius   base period: 1951-1980"},
    "gistemp_missing_mark": {
        "value": "*** = missing (the .txt version writes *****)",
        "source": "https://web.archive.org/web/20261213133446/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt",
        "quote": "Notes: 1950 DJF = Dec 1949 - Feb 1950 ;  ***** = missing"},
    "gistemp_inputs_and_update": {
        "value": "GHCN v4 and ERSST v5; updated about the 10th of every month",
        "source": "https://web.archive.org/web/20261215103538/https://data.giss.nasa.gov/gistemp/",
        "quote": "Graphs and tables are updated about the 10th of every month using current data files "
                 "from NOAA GHCN v4 (meteorological stations) and ERSST v5 (ocean areas)"},
    "gistemp_citation": {
        "value": "GISTEMP Team, 2026; Lenssen et al. 2024, JGR Atmos. 129, e2023JD040179",
        "source": "https://web.archive.org/web/20261215103538/https://data.giss.nasa.gov/gistemp/",
        "quote": "GISTEMP Team, 2026: GISS Surface Temperature Analysis (GISTEMP), version 4. NASA "
                 "Goddard Institute for Space Studies. Dataset accessed 20YY-MM-DD at "
                 "https://data.giss.nasa.gov/gistemp/. Lenssen, N., G.A. Schmidt, M. Hendrickson, "
                 "P. Jacobs, M. Menne, and R. Ruedy, 2024: A GISTEMPv4 observational uncertainty "
                 "ensemble. J. Geophys. Res. Atmos., 129, no. 17, e2023JD040179, doi:10.1029/2023JD040179."},
    "gistemp_trend_and_base_period": {
        "value": "trends do not depend on the base period",
        "source": "https://web.archive.org/web/20261204071548/https://data.giss.nasa.gov/gistemp/faq/",
        "quote": "For the GISS analysis, normal always means the average over the 30-year period "
                 "1951-1980 for that place and time of year. This base period is specific to GISS, not "
                 "universal. But note that trends do not depend on the choice of the base period"},
    "python_312_sum": {
        "value": "sum() uses Neumaier summation since 3.12",
        "source": "https://docs.python.org/3/whatsnew/3.12.html",
        "quote": "sum() now uses Neumaier summation to improve accuracy and commutativity when summing "
                 "floats or mixed ints and floats."},
    "python_random": {
        "value": "Mersenne Twister, period 2^19937 - 1; the same seed, the same sequence",
        "source": "https://docs.python.org/3/library/random.html",
        "quote": "Python uses the Mersenne Twister as the core generator. It produces 53-bit "
                 "precision floats and has a period of 2**19937-1. ... By reusing a seed value, the "
                 "same sequence should be reproducible from run to run as long as multiple threads "
                 "are not running."},
    "pyodide_python": {
        "value": "Pyodide 0.26.x runs Python 3.12.1", "source": "https://pyodide.org/en/stable/project/changelog.html",
        "quote": "Version 0.26.0 # May 27, 2024 ... Upgraded Python to v3.12.1"},
    "buckheit_donoho_quote": {
        "value": "Buckheit and Donoho (1995), distilling Claerbout",
        "source": "https://web.stanford.edu/dept/statistics/cgi-bin/donoho/wp-content/uploads/2018/08/wavelab.pdf",
        "quote": "we can distill Claerbout's insight into a slogan: An article about computational "
                 "science in a scientific publication is not the scholarship itself, it is merely "
                 "advertising of the scholarship."},
    "pinatubo": {
        "value": "eruption 15 June 1991; global temperatures down about 0.5 °C, 1991 through 1993",
        "source": "https://pubs.usgs.gov/fs/1997/fs113-97/",
        "quote": "occurred at Mount Pinatubo in the Philippines on June 15, 1991 ... caused global "
                 "temperatures to drop temporarily (1991 through 1993) by about 1°F (0.5°C)."},
    "atlas_recast": {
        "value": "ATL-PHYS-PUB-2019-032 (2019): RECAST reinterpretation of the ATLAS mono-h(bb) search "
                 "(79.8 fb^-1; ATLAS-CONF-2018-039, 25 Jul 2018) for a dark Higgs model",
        "source": "https://inspirehep.net/api/literature?q=r%20ATL-PHYS-PUB-2019-032",
        "quote": "The reinterpretation of a search for dark matter produced in association with a Higgs "
                 "boson decaying to b-quarks performed with RECAST ... The reinterpretation targets a "
                 "model predicting dark matter production in association with a hypothetical dark Higgs "
                 "boson decaying into b-quarks ... The dataset has an integrated luminosity of 79.8 fb-1 "
                 "... exclude model configurations with a mediator mass up to 3.2 TeV."},
    "reana_engines": {
        "value": "CWL, Serial, Snakemake, Yadage", "source": "https://docs.reana.io/",
        "quote": "Supported workflow engines CWL Serial Snakemake Yadage"},
    "zenodo_cern": {
        "value": "launched May 2013, capability provided by CERN", "source": "https://about.zenodo.org/",
        "quote": "CERN, an OpenAIRE partner and pioneer in open source, open access and open data, "
                 "provided this capability and Zenodo was launched in May 2013."},
    "zenodo_versions": {
        "value": "each version its own persistent identifier",
        "source": "https://help.zenodo.org/docs/deposit/manage-versions/",
        "quote": "a completely new record with separate metadata, files and persistent identifier"},
    "fair": {
        "value": "Wilkinson et al., Scientific Data 3, 160018 (2016)",
        "source": "https://www.nature.com/articles/sdata201618",
        "quote": "Scientific Data volume 3, Article number: 160018 (2016)"},
    "turing_way": {
        "value": "reproducible / replicable / robust / generalisable",
        "source": "https://book.the-turing-way.org/reproducible-research/overview/overview-definitions",
        "quote": "Reproducible: A result is reproducible when the same analysis steps performed on the "
                 "same dataset consistently produces the same answer. Replicable: A result is replicable "
                 "when the same analysis performed on different datasets produces qualitatively similar "
                 "answers. Robust: A result is robust when the same dataset is subjected to different "
                 "analysis workflows to answer the same research question ... Generalisable: Combining "
                 "replicable and robust findings allow us to form generalisable results."},
    "gdpr_art4": {
        "value": "personal data", "source": "https://gdpr-info.eu/art-4-gdpr/",
        "quote": "'personal data' means any information relating to an identified or identifiable "
                 "natural person ('data subject')"},
    "sweeney_golle": {
        "value": "87% (1990 census, Sweeney 2000); 63% (2000 census, Golle 2006)",
        "source": "https://crypto.stanford.edu/~pgolle/papers/census.html",
        "quote": "According to a famous study [Swe00] of the 1990 census data, 87% of the US population "
                 "can be uniquely identified by gender, ZIP code and full date of birth. ... (63% of the "
                 "US population)"},
    "netflix": {
        "value": "100 480 507 ratings by 480 189 subscribers, Dec 1999-Dec 2005",
        "source": "https://arxiv.org/abs/cs/0610105",
        "quote": "Netflix publicly released a dataset containing 100,480,507 movie ratings, created by "
                 "480,189 Netflix subscribers between December 1999 and December 2005."},
    "science_europe_dmp": {
        "value": "six core requirements",
        "source": "https://scienceeurope.org/media/4brkxxe5/se_rdm_practical_guide_extended_final.pdf",
        "quote": "1. Data description and collection or re-use of existing data 2. Documentation and "
                 "data quality 3. Storage and backup during the research process 4. Legal and ethical "
                 "requirements, codes of conduct 5. Data sharing and long-term preservation 6. Data "
                 "management responsibilities and resources"},
    "nasem_2019": {
        "value": "Reproducibility and Replicability in Science (2019), doi:10.17226/25303",
        "source": "https://www.ncbi.nlm.nih.gov/books/NBK547546/",
        "quote": "UNVERIFIED wording: nap.nationalacademies.org answered 403 on 17 Dec 2026; a search "
                 "summary gives 'obtaining consistent computational results using the same input data, "
                 "computational steps, methods, code, and conditions of analysis'"},
}


# ---------------------------------------------------------------- main

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    table, jd, months = gistemp_part()
    had, annual, mlo, mhi = hadcrut_part()
    two, tst, G, H = lecture(table, jd, months, had, annual, mlo, mhi)
    rel = conda_part()
    stations = seminar_part()
    chain = {
        "files": ["data/raw/gistemp.csv", "data/raw/hadcrut5.csv", "results/gistemp.csv",
                  "results/hadcrut5.csv", "results/anomalies.csv", "results/trends.txt",
                  "results/two_teams.svg"],
        "raw": ["data/raw/gistemp.csv", "data/raw/hadcrut5.csv"],
        "steps": [
            {"script": "scripts/yearly_gistemp.py", "inputs": ["data/raw/gistemp.csv"], "output": "results/gistemp.csv"},
            {"script": "scripts/yearly_hadcrut.py", "inputs": ["data/raw/hadcrut5.csv"], "output": "results/hadcrut5.csv"},
            {"script": "scripts/baseline.py", "inputs": ["results/gistemp.csv", "results/hadcrut5.csv"], "output": "results/anomalies.csv"},
            {"script": "scripts/trend.py", "inputs": ["results/anomalies.csv"], "output": "results/trends.txt"},
            {"script": "scripts/plot.py", "inputs": ["results/anomalies.csv", "results/trends.txt"], "output": "results/two_teams.svg"}],
        "start": {"scripts": 1, "data/raw/gistemp.csv": 5, "data/raw/hadcrut5.csv": 5,
                  "results/gistemp.csv": 6, "results/hadcrut5.csv": 6, "results/anomalies.csv": 7,
                  "results/trends.txt": 8, "results/two_teams.svg": 9},
        # StaleChain: two columns (0 left, 1 right, 0.5 between them), rows from the top
        "layout": {"data/raw/gistemp.csv": [0, 0], "data/raw/hadcrut5.csv": [1, 0],
                   "scripts/yearly_gistemp.py": [0, 1], "scripts/yearly_hadcrut.py": [1, 1],
                   "results/gistemp.csv": [0, 2], "results/hadcrut5.csv": [1, 2],
                   "scripts/baseline.py": [0.5, 3], "results/anomalies.csv": [0.5, 4],
                   "scripts/trend.py": [0, 5], "scripts/plot.py": [1, 5],
                   "results/trends.txt": [0, 6], "results/two_teams.svg": [1, 6]},
        "note": "the chain of the brief, section 2; opening save times of section 4"}
    assert sorted(chain["layout"]) == sorted(chain["files"] + [s["script"] for s in chain["steps"]])
    assert len({tuple(v) for v in chain["layout"].values()}) == len(chain["layout"])
    # trends.txt as the chain would write it
    n = NUM
    trends_txt = (
        "GISTEMP 1970-2025\n"
        f"  trend {n['trend_gistemp']['value']:+.4f} ± {n['trend_gistemp_se']['value']:.4f} °C per decade\n"
        f"  line {n['line_gistemp_1970']['value']:+.3f} °C in 1970, {n['line_gistemp_2025']['value']:+.3f} °C in 2025\n"
        "HadCRUT5 1970-2025\n"
        f"  trend {n['trend_hadcrut']['value']:+.4f} ± {n['trend_hadcrut_se']['value']:.4f} °C per decade\n"
        f"  line {n['line_hadcrut_1970']['value']:+.3f} °C in 1970, {n['line_hadcrut_2025']['value']:+.3f} °C in 2025\n"
        f"difference {n['trend_difference']['value']:.4f} °C per decade\n")
    put("trends_txt", trends_txt, "", "results/trends.txt as trend.py would write it (format of the brief)")
    meta = {"week": "P12 · Reproducible Workflows and Tests",
            "script": "figures/src/data2027/p12_12_reproducible_workflows_and_tests.py",
            "downloaded": "2026-12-17", "python": "3.12 or later (sum with Neumaier summation)",
            "note": "values are full floats; the slides round them (see docs/research/2027/P12-numbers.md)"}
    write_json(OUT / "p12.json", {"meta": meta, "datasets": DATASETS, "numbers": NUM,
                                  "published": {k: dict(v, opened="2026-12-22" if k == "python_random" else "2026-12-17")
                                                for k, v in PUBLISHED.items()}})
    write_json(OUT / "p12_two_teams.json", two)
    write_json(OUT / "p12_tests.json", tst)
    write_json(OUT / "p12_releases.json", rel)
    write_json(OUT / "p12_chain.json", chain)
    write_json(OUT / "p12_seeds.json", SEEDS)
    write_json(OUT / "p12_tolerance.json", TOLERANCE)
    # TextBytes (slide 10): HadCRUT5's row of December 2024 with its line end, in
    # the form of p3_line1.json, and the row with its last digit changed
    text = NUM["hadcrut_row_2024_12"]["value"]
    b = list((text + "\n").encode("ascii"))
    s2 = NUM["rowsum_changed_sum"]["value"]
    write_json(OUT / "p12_row.json", {
        "text": text, "line_end": "0a", "bytes": b, "hex": [f"{x:02x}" for x in b],
        "sum": sum(b), "mod256": sum(b) % 256, "whole_256s": sum(b) // 256,
        "readout_label": "checksum (the last byte of the sum)",
        "presets": [{"from": "1884487", "to": "1884488", "label": "1884487 \u2192 1884488",
                     "sum": s2, "mod256": s2 % 256, "whole_256s": s2 // 256}]})
    write_json(OUT / "p12_stations.json", stations)
    # the chain's own table, to run the trend under another Python
    with open(OUT / "p12_anomalies.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("year,gistemp,hadcrut5\n")
        for y in range(1880, 2026):
            f.write(f"{y},{G[y]!r},{H[y]!r}\n")
    for name in sorted(NUM):
        v = NUM[name]["value"]
        if isinstance(v, (int, float, str, bool)) and not (isinstance(v, str) and "\n" in v):
            print(f"{name:42s} {v!s:>24} {NUM[name]['unit']}")
    print(trends_txt, end="")


if __name__ == "__main__":
    main()
