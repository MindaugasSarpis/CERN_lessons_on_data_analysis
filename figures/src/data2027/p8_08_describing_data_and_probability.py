#!/usr/bin/env python3
"""P8 · Describing Data and Probability: every number of the brief.

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p8_08_describing_data_and_probability.py

It fetches four public CSV files into a cache OUTSIDE the repository
(~/claude_sessions/data-cache/course2027/p8/, or $COURSE2027_CACHE/p8),
checks each against the SHA-256 recorded on 17 Dec 2026, and recomputes, in
plain Python (no pandas, no NumPy), every number that the P8 brief
(docs/superpowers/specs/2027-briefs/P8-08-describing-data-and-probability.md)
puts on a slide, in a demo, in the machine check or in the seminar,
including those marked *verify* or *to compute*.

  penguins.csv       Palmer penguins, the lecture's table (CC0)
  penguins_raw.csv   the same birds, 17 columns: the Comments, the nests
  UCBAdmissions.csv  Berkeley 1973, For the Curious 4-6
  airquality.csv     New York 1973, the seminar's problem

Numbers that are not computed from a file (the rapid test's published
values, the severe-COVID counts, ATLAS, the quote, the Berkeley paper) are
written with their source address and the quoted line, read on 17 Dec 2026.

Each number carries `brief`, what the brief says, and `agrees`, whether the
value printed with the brief's precision is the brief's. Nothing fails on a
disagreement: the list is printed at the end and written to
docs/research/2027/P8-numbers.md ("Disagrees with the brief").

Writes (deterministic, sorted keys):
  lectures/content/data2027/p8.json            name -> {value, unit, how, ...}
  lectures/content/data2027/p8_penguins.json   the demo data (body masses,
      species x island, mass by island and species, the scatter points,
      the histograms, the four bills)
  lectures/content/data2027/p8_tables.json     rapid test, Berkeley, Israel,
      the parameters of TwentyLooks, the planted states of FiveChecks
  docs/research/2027/P8-numbers.md             the numbers file
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import os
import sys
import urllib.request
from collections import Counter, defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
DOC = REPO / "docs" / "research" / "2027" / "P8-numbers.md"
CACHE = Path(os.environ.get("COURSE2027_CACHE",
                            Path.home() / "claude_sessions" / "data-cache" / "course2027")) / "p8"
READ = "17 Dec 2026"

SOURCES = {
    "penguins": {
        "url": "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv",
        "file": "penguins.csv",
        "sha256": "f204db2c753b0937caac3cb35258562c14f073e4bbc76be24b4c51ce22767a93",
        "bytes": 15241,
        "licence": "CC0. README of the palmerpenguins package, section License: \"Data are available by "
                   "CC-0 license in accordance with the Palmer Station LTER Data Policy and the LTER Data "
                   "Access Policy for Type I data.\" (https://github.com/allisonhorst/palmerpenguins, "
                   "README.md and LICENSE.md \"CC0 1.0 Universal\", read " + READ + ")",
        "page": "https://allisonhorst.github.io/palmerpenguins/",
    },
    "penguins_raw": {
        "url": "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins_raw.csv",
        "file": "penguins_raw.csv",
        "sha256": "144f623143c9360fd77322a4f86acb06dc198814dbd2669724c63e6457b907bd",
        "bytes": 53098,
        "licence": "CC0, the same package and licence as penguins.csv",
        "page": "https://allisonhorst.github.io/palmerpenguins/",
    },
    "ucb": {
        "url": "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/UCBAdmissions.csv",
        "file": "UCBAdmissions.csv",
        "sha256": "92ae5a362fd3a09847ee388823286381b847b48fd1c9a1eca387c987a1b5eba3",
        "bytes": 590,
        "licence": "No licence stated for the data. Rdatasets README, section License: \"I made a good faith "
                   "effort to determine the license under which the actual data (i.e. rows/columns of numbers) "
                   "were distributed, but I was unable to find a definitive answer. My understanding is that "
                   "these datasets are free to re-distribute.\"; the code GPL-3, the copied R documentation "
                   "\"licensed under GPL\" (https://github.com/vincentarelbundock/Rdatasets, README.md, read "
                   + READ + "). The table is R's datasets::UCBAdmissions.",
        "page": "https://vincentarelbundock.github.io/Rdatasets/doc/datasets/UCBAdmissions.html",
    },
    "airquality": {
        "url": "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/airquality.csv",
        "file": "airquality.csv",
        "sha256": "65d2c4afd976c169af9bb0bd97e9e78e1e8a185f1b52e2e3153e30f90c7fb5f8",
        "bytes": 3315,
        "licence": "As UCBAdmissions: no licence stated for the data (Rdatasets README, read " + READ + "). "
                   "R documentation, Source: \"The data were obtained from the New York State Department of "
                   "Conservation (ozone data) and the National Weather Service (meteorological data).\"",
        "page": "https://vincentarelbundock.github.io/Rdatasets/doc/datasets/airquality.html",
    },
}

N: dict[str, dict] = {}


# ---------------------------------------------------------------- helpers

def rnd(x: float, d: int) -> float:
    """Round half up, as a person does (not Python's half-to-even)."""
    q = Decimal(1).scaleb(-d)
    v = Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)
    return float(v) if d > 0 else float(int(v))


def fmtd(x: float, d: int) -> str:
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)) if d > 0 else str(int(rnd(x, 0)))


def put(name: str, value, unit: str, how: str, brief=None, digits: int | None = None, **extra):
    """Record a number. `digits`: the precision the slide prints; `brief`:
    what the brief says (a number, a list or a string), compared at that
    precision."""
    if name in N:
        raise SystemExit(f"duplicate number {name}")
    rec = {"value": value, "unit": unit, "how": how}
    if digits is not None:
        rec["shown"] = shown(value, digits)
    if brief is not None:
        rec["brief"] = brief
        rec["agrees"] = compare(value, brief, digits)
    rec.update(extra)
    N[name] = rec


def shown(v, d):
    if isinstance(v, (list, tuple)):
        return [shown(x, d) for x in v]
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return fmtd(v, d)
    return v


def compare(v, b, d):
    if isinstance(v, (list, tuple)):
        return isinstance(b, (list, tuple)) and len(v) == len(b) and all(compare(x, y, d) for x, y in zip(v, b))
    if isinstance(v, (int, float)) and isinstance(b, (int, float)) and not isinstance(v, bool):
        if d is None:
            return v == b
        return fmtd(v, d) == fmtd(b, d)
    return v == b


def published(name, value, unit, source, quote, brief=None, how="published value, not computed", **extra):
    put(name, value, unit, how, brief=brief, source=source, quote=quote, read=READ, **extra)


def mean(xs):
    return sum(xs) / len(xs)


def ss(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs)


def sd(xs):
    return math.sqrt(ss(xs) / (len(xs) - 1))


def median(xs):
    s = sorted(xs)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def pct_course(xs, share):
    """The course's rule: count share x N places along the sorted values; a
    whole number: halfway between that value and the next; otherwise the
    next value up."""
    s = sorted(xs)
    places = share * len(s)
    k = round(places)
    if abs(places - k) < 1e-9:
        return (s[k - 1] + s[k]) / 2, places
    return s[math.ceil(places) - 1], places


def pct_linear(xs, share):
    """Linear interpolation (pandas' and NumPy's default)."""
    s = sorted(xs)
    pos = (len(s) - 1) * share
    lo = math.floor(pos)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def corr(xs, ys):
    mx, my = mean(xs), mean(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(ss(xs) * ss(ys))


def hist(xs, start, width, nbins):
    c = [0] * nbins
    for x in xs:
        i = int((x - start) // width)
        if not 0 <= i < nbins:
            raise SystemExit(f"value {x} outside the bins")
        c[i] += 1
    return c


def num(s):
    return None if s in ("NA", "") else float(s)


def people(x: float) -> int:
    """Whole people, rounded half away from zero on the number as it prints
    with 12 significant digits: the kit's round() (demo/fmt.js), so a demo
    and this script give the same count at a tie (2487.5 -> 2488)."""
    return int(rnd(float(f"{x:.12g}"), 0))


def shown_share(v):
    """A share as the slides print it: 0 and 1 bare, otherwise two decimals."""
    if isinstance(v, (list, tuple)):
        return [shown_share(x) for x in v]
    return "0" if v == 0 else "1" if v == 1 else fmtd(v, 2)


def typ(x) -> str:
    """A number as a slide prints it: a real minus sign, no trailing .0."""
    return f"{x:g}".replace("-", "\u2212")


class Mulberry32:
    """The 32-bit seeded generator a JavaScript component can copy line by
    line (mulberry32), so the demo's seeded runs equal these."""

    def __init__(self, seed: int):
        self.a = seed & 0xFFFFFFFF

    def __call__(self) -> float:
        self.a = (self.a + 0x6D2B79F5) & 0xFFFFFFFF
        t = self.a
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296


# ---------------------------------------------------------------- data

def fetch(key: str) -> bytes:
    src = SOURCES[key]
    path = CACHE / src["file"]
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(src["url"], headers={"User-Agent": "course-data-script"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    data = path.read_bytes()
    h = hashlib.sha256(data).hexdigest()
    if h != src["sha256"]:
        raise SystemExit(f"{src['file']}: sha256 {h}, expected {src['sha256']}")
    if len(data) != src["bytes"]:
        raise SystemExit(f"{src['file']}: {len(data)} bytes, expected {src['bytes']}")
    return data


def table(data: bytes):
    text = data.decode("utf-8")
    rows = list(csv.reader(io.StringIO(text, newline="")))
    return rows[0], rows[1:], text


def main() -> int:
    raw = {k: fetch(k) for k in SOURCES}
    for k, src in SOURCES.items():
        hdr, rows, text = table(raw[k])
        src["rows"] = len(rows)
        src["columns"] = len(hdr)
        src["header"] = hdr
        src["line_ends"] = "CRLF" if "\r\n" in text else "LF"

    penguins()
    penguins_raw()
    berkeley()
    rapid_test()
    israel()
    rooms_and_looks()
    airquality()
    other_published()
    write()
    return 0


# ---------------------------------------------------------------- penguins

P: dict = {}


def penguins():
    hdr, rows, text = table(raw_bytes("penguins"))
    lines = text.split("\n")
    put("penguins_rows", len(rows), "rows", "data rows of penguins.csv (header excluded)", brief=344)
    put("penguins_columns", len(hdr), "columns", "fields of the header", brief=8)
    put("penguins_column_names", hdr, "", "the header, in file order",
        brief=["species", "island", "bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g", "sex", "year"])
    put("penguins_row1_verbatim", lines[1], "", "line 2 of the file (data row 1), byte for byte",
        brief="Adelie,Torgersen,39.1,18.7,181,3750,male,2007")
    put("penguins_row4_verbatim", lines[4], "", "line 5 of the file (data row 4), byte for byte",
        brief="Adelie,Torgersen,NA,NA,NA,NA,NA,2007")
    na_cells = sum(c == "NA" for r in rows for c in r)
    na_rows = [i for i, r in enumerate(rows, 1) if "NA" in r]
    put("na_cells", na_cells, "cells", "cells whose text is NA", brief=19)
    put("na_rows", len(na_rows), "rows", "rows with at least one NA", brief=11)
    put("na_row_numbers", na_rows, "row", "data-row numbers (1-based) of the rows with an NA")
    put("rows_without_na", len(rows) - len(na_rows), "rows", "344 - rows with an NA", brief=333)
    na_col = {h: sum(r[j] == "NA" for r in rows) for j, h in enumerate(hdr)}
    put("na_per_column", [na_col[h] for h in hdr], "cells", "NA cells per column in file order (= pandas isna().sum())",
        brief=[0, 0, 2, 2, 2, 2, 11, 0])
    meas_na_rows = [i for i, r in enumerate(rows, 1) if r[2] == "NA"]
    put("rows_without_measurements", meas_na_rows, "row", "rows where bill_length_mm is NA (all four measurements NA there)",
        brief=[4, 272])
    # columns
    sp = [r[0] for r in rows]
    isl = [r[1] for r in rows]
    bl = [num(r[2]) for r in rows]
    bd = [num(r[3]) for r in rows]
    fl = [num(r[4]) for r in rows]
    bm = [num(r[5]) for r in rows]
    sex = [r[6] for r in rows]
    yr = [r[7] for r in rows]
    P.update(rows=rows, sp=sp, isl=isl, bl=bl, bd=bd, fl=fl, bm=bm, sex=sex, yr=yr)
    four_or_none = all((v is None) == (bl[i] is None) for i in range(len(rows)) for v in (bd[i], fl[i], bm[i]))
    put("measured_birds", sum(x is not None for x in fl), "birds", "rows with flipper_length_mm not NA", brief=342)
    species = ["Adelie", "Chinstrap", "Gentoo"]
    islands = ["Biscoe", "Dream", "Torgersen"]
    sc = Counter(sp)
    put("species_counts", [sc[s] for s in species], "birds", "rows per species (Adelie, Chinstrap, Gentoo)", brief=[152, 68, 124])
    put("species_shares", [sc[s] / len(rows) for s in species], "", "count / 344", brief=[0.44, 0.20, 0.36], digits=2)
    yc = Counter(yr)
    put("year_counts", [yc[y] for y in sorted(yc)], "rows", "rows per year 2007, 2008, 2009", brief=[110, 114, 120],
        years=sorted(yc))

    # ---- slide 4 and 59: flipper histogram
    f = [x for x in fl if x is not None]
    counts = hist(f, 170, 5, 13)
    put("flipper_bins_counts", counts, "birds", "flipper length in 13 bins of 5 mm from 170 mm, [a, a+5)",
        brief=[2, 6, 24, 45, 62, 51, 19, 19, 35, 36, 24, 11, 8])
    put("flipper_min_max", [min(f), max(f)], "mm", "smallest and largest flipper length", brief=[172, 231])
    put("flipper_mean", mean(f), "mm", "sum / 342", brief=200.9, digits=1)
    put("flipper_median", median(f), "mm", "mean of sorted values 171 and 172", brief=197, digits=0)
    put("flipper_sd", sd(f), "mm", "s with N - 1", brief=14.1, digits=1)
    pk = {}
    for lo in (190, 215):
        c = Counter(sp[i] for i, x in enumerate(fl) if x is not None and lo <= x < lo + 5)
        pk[lo] = [c[s] for s in species]
    put("flipper_peak_190_195_by_species", pk[190], "birds", "birds in [190, 195) mm per species", brief=[47, 15, 0])
    put("flipper_peak_215_220_by_species", pk[215], "birds", "birds in [215, 220) mm per species", brief=[0, 0, 36])
    stacked = []
    for b in range(13):
        lo = 170 + 5 * b
        c = Counter(sp[i] for i, x in enumerate(fl) if x is not None and lo <= x < lo + 5)
        stacked.append([c[s] for s in species])
    P["flipper_stacked"] = stacked
    m, s = mean(f), sd(f)
    lo_b, hi_b = m - s, m + s
    inside = sum(lo_b <= x <= hi_b for x in f)
    put("flipper_band", [lo_b, hi_b], "mm", "mean - s to mean + s", brief=[186.9, 215.0], digits=1)
    put("flipper_within_one_s", inside, "birds", "flipper lengths within mean +/- s", brief=215)
    put("flipper_within_one_s_share", inside / len(f), "", "the same / 342", brief=0.63, digits=2)
    by = {}
    for spc in species:
        xs = [x for i, x in enumerate(fl) if x is not None and sp[i] == spc]
        by[spc] = xs
    put("flipper_by_species_n", [len(by[s]) for s in species], "birds", "measured birds per species", brief=[151, 68, 123])
    put("flipper_by_species_mean", [mean(by[s]) for s in species], "mm", "mean per species", brief=[190.0, 195.8, 217.2], digits=1)
    put("flipper_by_species_sd", [sd(by[s]) for s in species], "mm", "s per species (N - 1)", brief=[6.5, 7.1, 6.5], digits=1)
    put("flipper_by_species_median", [median(by[s]) for s in species], "mm", "median per species (seminar example 5)",
        brief=[190, 196, 216], digits=0)

    # ---- slide 5: row 1
    put("row1_measures", [bl[0], bd[0], fl[0], bm[0]], "mm, mm, mm, g", "row 1: bill length, bill depth, flipper, mass",
        brief=[39.1, 18.7, 181, 3750])

    # ---- slide 10: five checks
    valid = (set(sp) <= set(species) and set(isl) <= set(islands) and set(sex) - {"NA"} <= {"male", "female"}
             and set(yr) <= {"2007", "2008", "2009"})
    put("check_validity_breaks", 0 if valid else 1, "rows",
        "species and island one of three names, sex male/female (NA aside), year 2007-2009", brief=0)
    dup = len(rows) - len(set(tuple(r) for r in rows))
    put("check_duplicate_rows", dup, "rows", "rows equal to an earlier row (= pandas duplicated().sum())", brief=0)
    put("check_four_or_none", four_or_none, "", "every row has all four measurements or none", brief=True)
    diffs = [bl[i] - bd[i] for i in range(len(rows)) if bl[i] is not None]
    put("check_bill_minus_depth_min", min(diffs), "mm", "smallest bill length - bill depth", brief=13.5, digits=1)
    put("check_bill_longer_than_deep_breaks", sum(d <= 0 for d in diffs), "rows", "rows with length <= depth", brief=0)
    rng = {
        "bill_length_mm": (25, 70, bl), "bill_depth_mm": (10, 25, bd),
        "flipper_length_mm": (150, 250, fl), "body_mass_g": (2000, 7000, bm),
    }
    found, breaks = [], 0
    for k, (lo, hi, xs) in rng.items():
        v = [x for x in xs if x is not None]
        found.append([min(v), max(v)])
        breaks += sum(not (lo <= x <= hi) for x in v)
    put("check_units_breaks", breaks, "values", "values outside 25-70 mm, 10-25 mm, 150-250 mm, 2000-7000 g", brief=0)
    put("check_units_found_ranges", found, "mm, mm, mm, g", "min and max of bill length, bill depth, flipper, mass",
        brief=[[32.1, 59.6], [13.1, 21.5], [172, 231], [2700, 6300]])

    five_checks(hdr, rows)

    # ---- slide 11
    dropped_bills = sum(1 for i in na_rows if bl[i - 1] is not None)
    put("quick11_rows_left", len(rows) - len(na_rows), "rows", "344 - 11", brief=333)
    put("quick11_measured_bills_dropped", dropped_bills, "bills", "rows with an NA whose bill length is known", brief=9)

    # ---- slides 14-24: four bills
    x4 = [x for x in bl if x is not None][:4]
    put("four_bills", x4, "mm", "the first four non-NA bill lengths (rows 1, 2, 3, 5)", brief=[39.1, 39.5, 40.3, 36.7])
    run = []
    t = 0.0
    for x in x4:
        t += x
        run.append(t)
    put("four_running_total", run, "mm", "total = total + x, four times", brief=[39.1, 78.6, 118.9, 155.6], digits=1)
    m4 = mean(x4)
    put("four_mean", m4, "mm", "155.6 / 4", brief=38.9, digits=1)
    dev = [x - m4 for x in x4]
    put("four_deviations", dev, "mm", "x_i - mean", brief=[0.2, 0.6, 1.4, -2.2], digits=1)
    put("four_deviations_sum", sum(dev), "mm", "sum of the deviations (0 up to rounding)", brief=0, digits=1)
    sq = [d * d for d in dev]
    put("four_squares", sq, "mm²", "deviations squared", brief=[0.04, 0.36, 1.96, 4.84], digits=2)
    s4 = sum(sq)
    put("four_ss", s4, "mm²", "sum of the squares", brief=7.20, digits=2)
    put("four_ss_over_N", s4 / 4, "mm²", "7.20 / 4", brief=1.80, digits=2)
    put("four_var", s4 / 3, "mm²", "7.20 / (4 - 1)", brief=2.40, digits=2)
    put("four_sd", math.sqrt(s4 / 3), "mm", "sqrt(2.40)", brief=1.55, digits=2)
    put("four_sd_check_square", 1.55 ** 2, "mm²", "1.55 squared", brief=2.4025, digits=4)
    put("four_largest_square_share", sq[3] / s4, "", "4.84 / 7.20: the bird 2.2 mm below the mean", brief="two thirds",
        digits=2)
    N["four_largest_square_share"]["agrees"] = abs(sq[3] / s4 - 2 / 3) < 0.01
    # MissSquares presets
    for line, br in ((38.9, 7.20), (39.0, 7.24), (38.5, 7.84), (39.5, 8.64), (38.0, 10.44), (40.0, 12.04)):
        put(f"misssquares_sum_at_{line}", sum((x - line) ** 2 for x in x4), "mm²",
            f"sum of (x_i - {line})² over the four bills", brief=br, digits=2)
    cm = [x / 10 for x in x4]
    put("quick24_cm_mean", mean(cm), "cm", "mean of 3.91, 3.95, 4.03, 3.67", brief=3.89, digits=2)
    put("quick24_cm_var", ss(cm) / 3, "cm²", "s² in cm²", brief=0.0240, digits=4)
    put("quick24_cm_sd", math.sqrt(ss(cm) / 3), "cm", "s in cm", brief=0.155, digits=3)

    # ---- slide 25: 342 bills
    b = [x for x in bl if x is not None]
    P["bills"] = b
    put("bills_N", len(b), "bills", "non-NA bill lengths", brief=342)
    put("bills_sum", sum(b), "mm", "sum of the 342", brief=15021.3, digits=1)
    mb = mean(b)
    put("bills_mean", mb, "mm", "15 021.3 / 342", brief=43.92, digits=2)
    put("bills_ss", ss(b), "mm²", "sum of squared deviations", brief=10164.2, digits=1)
    put("bills_ss_over_N", ss(b) / len(b), "mm²", "divided by N = 342", brief=29.72, digits=2)
    put("bills_var", ss(b) / (len(b) - 1), "mm²", "divided by N - 1", brief=29.81, digits=2)
    put("bills_sd", sd(b), "mm", "s", brief=5.46, digits=2)

    # ---- slide 22: 100 000 draws
    # the demo's generator and order (FourDraws.vue): mulberry32(8); draw j takes four uniforms,
    # each the bill at index floor(u x 342) of the list in file order
    FD = {"size": 4, "seed": 8, "batches": [1000, 100_000]}
    g = Mulberry32(FD["seed"])
    t4 = t3 = 0.0
    own = col = gap = 0.0      # the squares from the draw's own mean, from the column's, and the difference
    R = FD["batches"][-1]
    fd_first, fd_after = [], {}
    for j in range(1, R + 1):
        d = [b[int(g() * len(b))] for _ in range(FD["size"])]
        q = ss(d)
        t4 += q / 4
        t3 += q / 3
        c = sum((x - mb) ** 2 for x in d)
        own, col, gap = own + q, col + c, gap + FD["size"] * (mean(d) - mb) ** 2
        if j <= 2:
            fd_first.append({"draw": j, "values": d, "mean": mean(d), "ss": q, "over_4": q / 4, "over_3": q / 3,
                             "ss_from_column_mean": c, "four_gaps_of_the_means": FD["size"] * (mean(d) - mb) ** 2,
                             "mean_over_4_so_far": t4 / j, "mean_over_3_so_far": t3 / j})
        if j in FD["batches"]:
            fd_after[str(j)] = [t4 / j, t3 / j]
    how = ("mulberry32(8), the generator of the slide's demo; 100 000 times: four bills at index floor(u x 342) of the "
           "list in file order (with replacement); mean of SS/4 and of SS/3 over the draws")
    put("fourdraws_seeded", {"first": fd_first, "after": fd_after}, "mm, mm²",
        "slide 22's demo: the first two draws (values, their mean, sum of squares, / 4, / 3, the "
        "sum of squares from the column's mean, the means so far) and the "
        "means of SS/4 and SS/3 after 1000 and after 100 000 draws; " + how,
        brief={"draw 1": [34.5, 45.7, 37.8, 51.3], "draw 2": [45.2, 48.7, 46.1, 36.7], "after 1000": [22.1, 29.5],
               "after 100000": [22.3, 29.7]}, **FD)
    N["fourdraws_seeded"]["agrees"] = (
        [x["values"] for x in fd_first] == [[34.5, 45.7, 37.8, 51.3], [45.2, 48.7, 46.1, 36.7]]
        and [fmtd(x, 1) for x in fd_after["1000"]] == ["22.1", "29.5"]
        and [fmtd(x, 1) for x in fd_after["100000"]] == ["22.3", "29.7"])
    put("draws_mean_ss_over_4", t4 / R, "mm²", how, brief=22.3, digits=1)
    put("draws_mean_ss_over_3", t3 / R, "mm²", how, brief=29.7, digits=1)
    put("draws_ratio_over4_to_pop", (t4 / R) / (ss(b) / len(b)), "", "mean SS/4 over the draws / 29.72", brief=0.75, digits=2)
    put("draws_theory_ss_over_4", 0.75 * ss(b) / len(b), "mm²", "(N-1)/N = 3/4 of 29.72, what the draws approach", digits=2)

    put("draws_mean_sums", [col / R, own / R, gap / R], "mm²", "mean over the draws of the sum of squares from the column's "
        "mean, of the sum from the draw's own mean, and of 4 x (own mean - column's mean) squared; the first is the sum of "
        "the other two in every draw; " + how, digits=2)
    if abs(col - own - gap) > 1e-6 * col:
        raise SystemExit("the two sums of squares do not differ by 4 x (mean - mean)²")

    # ---- slide 27
    bh = hist(b, 32, 2, 14)
    put("bill_bins_counts", bh, "bills", "342 bill lengths in 14 bins of 2 mm from 32 mm",
        brief=[3, 19, 40, 38, 36, 31, 37, 44, 37, 39, 11, 5, 0, 2])
    sb = sd(b)
    put("bill_band_one_s", [mb - sb, mb + sb], "mm", "mean - s to mean + s", brief=[38.46, 49.38], digits=2)
    w1 = sum(mb - sb <= x <= mb + sb for x in b)
    w2 = sum(mb - 2 * sb <= x <= mb + 2 * sb for x in b)
    put("bills_within_one_s", [w1, w1 / len(b)], "bills, share", "count within one s; / 342", brief=[204, 0.60])
    N["bills_within_one_s"]["agrees"] = (w1 == 204 and fmtd(w1 / len(b), 2) == "0.60")
    put("bills_within_two_s", [w2, w2 / len(b)], "bills, share", "count within two s; / 342", brief=[336, 0.98])
    N["bills_within_two_s"]["agrees"] = (w2 == 336 and fmtd(w2 / len(b), 2) == "0.98")

    # ---- slide 28
    put("four_median", median(x4), "mm", "(39.1 + 39.5) / 2", brief=39.3, digits=1)
    sbs = sorted(b)
    put("bills_sorted_171_172", [sbs[170], sbs[171]], "mm", "sorted values 171 and 172", brief=[44.4, 44.5])
    put("bills_median", median(b), "mm", "their mean", brief=44.45, digits=2)

    # ---- slides 29-31: body mass
    w = [x for x in bm if x is not None]
    P["masses"] = w
    put("mass_N", len(w), "birds", "non-NA masses", brief=342)
    put("mass_mean", mean(w), "g", "mean", brief=4202, digits=0)
    put("mass_median", median(w), "g", "median", brief=4050, digits=0)
    put("mass_sd", sd(w), "g", "s", brief=802, digits=0)
    put("mass_all_multiples_of_25", all(x % 25 == 0 for x in w), "", "every mass a multiple of 25 g", brief=True)
    w_add = w + [-999.0]
    put("mass_add_minus999", [len(w_add), mean(w_add), median(w_add), sd(w_add)], "-, g, g, g",
        "343 values: N, mean, median, s", brief=[343, 4187, 4050, 849], digits=0)
    w_big = list(w)
    w_big[w_big.index(max(w_big))] = 63000.0
    put("mass_63000_for_6300", [len(w_big), mean(w_big), median(w_big), sd(w_big)], "-, g, g, g",
        "the heaviest (6300 g) typed as 63 000 g: N, mean, median, s", brief=[342, 4368, 4050, 3277], digits=0)
    put("mass_sum_63000_for_6300", sum(w_big), "g", "the sum after the typo (MCQ 3: the sum changes)",
        sum_before=sum(w), digits=0)
    shares = [0.05, 0.25, 0.50, 0.75, 0.95]
    pv = [pct_course(w, q) for q in shares]
    put("mass_percentile_places", [p[1] for p in pv], "places", "share x 342", brief=[17.1, 85.5, 171, 256.5, 324.9], digits=1)
    put("mass_percentiles", [p[0] for p in pv], "g", "the course's rule: share x N places; whole -> halfway to the next; "
        "otherwise the next value up", brief=[3150, 3550, 4050, 4750, 5650], digits=0)
    put("mass_percentiles_linear", [pct_linear(w, q) for q in shares], "g", "linear interpolation (pandas default)",
        brief=[3150, 3550, 4050, 4750, 5650], digits=0)
    q1, q3 = pv[1][0], pv[3][0]
    iqr = q3 - q1
    fences = [q1 - 1.5 * iqr, q3 + 1.5 * iqr]
    inside_w = [x for x in w if fences[0] <= x <= fences[1]]
    put("mass_box", [q1, pv[2][0], q3], "g", "box: quartiles and median", brief=[3550, 4050, 4750], digits=0)
    put("mass_box_width", iqr, "g", "Q3 - Q1", brief=1200, digits=0)
    put("mass_fences", fences, "g", "Q1 - 1.5 box, Q3 + 1.5 box", brief=[1750, 6550], digits=0)
    put("mass_whiskers", [min(inside_w), max(inside_w)], "g", "most extreme masses inside the fences", brief=[2700, 6300],
        digits=0)
    put("mass_beyond_fences", len(w) - len(inside_w), "birds", "masses outside the fences", brief=0)

    def box_of(xs):
        a, m_, c = (pct_course(xs, q)[0] for q in (0.25, 0.50, 0.75))
        f = [a - 1.5 * (c - a), c + 1.5 * (c - a)]
        ins = [x for x in xs if f[0] <= x <= f[1]]
        return {"quartiles": [a, m_, c], "fences": f, "whiskers": [min(ins), max(ins)], "beyond": len(xs) - len(ins)}

    put("mass_bands_one_s", {"opening": [mean(w) - sd(w), mean(w) + sd(w)],
                             "add_minus999": [mean(w_add) - sd(w_add), mean(w_add) + sd(w_add)],
                             "63000_for_6300": [mean(w_big) - sd(w_big), mean(w_big) + sd(w_big)]}, "g",
        "slide 29's demo: mean - s to mean + s in the opening state and after each mistake",
        brief={"opening": [3400, 5004], "add_minus999": [3338, 5035], "63000_for_6300": [1090, 7645]}, digits=None)
    N["mass_bands_one_s"]["agrees"] = all(
        [fmtd(x, 0) for x in N["mass_bands_one_s"]["value"][k]] == [str(x) for x in v]
        for k, v in N["mass_bands_one_s"]["brief"].items())
    for name, xs, br in (("mass_box_add_minus999", w_add, [3550, 4050, 4750, 2700, 6300, 1]),
                         ("mass_box_63000_for_6300", w_big, [3550, 4050, 4750, 2700, 6050, 1])):
        bx = box_of(xs)
        put(name, bx["quartiles"] + bx["whiskers"] + [bx["beyond"]], "g, g, g, g, g, values",
            "slide 29's demo, quartile mode after the mistake: Q1, median, Q3 (the course's rule), the whisker ends, "
            "values beyond the fences", brief=br, fences=bx["fences"])
    w270 = list(w)
    w270[w270.index(min(w270))] = 270.0
    put("quick31_mean", [mean(w), mean(w270)], "g", "mean before and after 2700 -> 270", brief=[4202, 4195], digits=0)
    put("quick31_sd", [sd(w), sd(w270)], "g", "s before and after", brief=[802, 826], digits=0)
    put("quick31_median_quartiles_after", [median(w270), pct_course(w270, .25)[0], pct_course(w270, .75)[0]], "g",
        "median, Q1, Q3 after the typo", brief=[4050, 3550, 4750], digits=0)

    # ---- slide 33: treatments of NA
    put("na_left_out", [len(b), mean(b)], "-, mm", "mean of the 342", brief=[342, 43.92])
    N["na_left_out"]["agrees"] = fmtd(mean(b), 2) == "43.92"
    zero = b + [0.0, 0.0]
    put("na_set_to_0", [len(zero), mean(zero)], "-, mm", "the 2 NA as 0: 15 021.3 / 344", brief=[344, 43.67])
    N["na_set_to_0"]["agrees"] = fmtd(mean(zero), 2) == "43.67"
    cc = [bl[i] for i in range(len(rows)) if "NA" not in rows[i]]
    put("na_complete_rows", [len(cc), mean(cc)], "-, mm", "bill lengths of the 333 rows without any NA", brief=[333, 43.99])
    N["na_complete_rows"]["agrees"] = len(cc) == 333 and fmtd(mean(cc), 2) == "43.99"
    m999 = b + [-999.0, -999.0]
    put("na_as_minus999", [len(m999), mean(m999)], "-, mm", "the 2 NA read as -999", brief=[344, 37.86])
    N["na_as_minus999"]["agrees"] = fmtd(mean(m999), 2) == "37.86"
    spm = {s_: mean([bl[i] for i in range(len(rows)) if bl[i] is not None and sp[i] == s_]) for s_ in species}
    filled = [bl[i] if bl[i] is not None else spm[sp[i]] for i in range(len(rows))]
    put("na_filled_species_mean", [mean(filled), sd(filled), sd(b)], "mm",
        "the 2 NA filled with their species' mean (rows 4 and 272: Adelie and Gentoo): mean, s after, s before",
        brief="43.92 again, s smaller")
    N["na_filled_species_mean"]["agrees"] = fmtd(mean(filled), 2) == "43.92" and sd(filled) < sd(b)
    N["na_filled_species_mean"]["species_of_rows"] = [sp[3], sp[271]]

    # ---- slides 35-46: counts
    put("p_adelie", sc["Adelie"] / 344, "", "152 / 344", brief=0.44, digits=2)
    put("p_not_adelie", [344 - sc["Adelie"], 1 - sc["Adelie"] / 344], "birds, share", "344 - 152; 1 - 0.44",
        brief=[192, 0.56])
    N["p_not_adelie"]["agrees"] = 344 - sc["Adelie"] == 192 and fmtd(1 - sc["Adelie"] / 344, 2) == "0.56"
    tab = {(s_, i_): 0 for s_ in species for i_ in islands}
    for s_, i_ in zip(sp, isl):
        tab[(s_, i_)] += 1
    P["species_by_island"] = {"rows": species, "cols": islands, "counts": [[tab[(s_, i_)] for i_ in islands] for s_ in species]}
    put("species_by_island", [[tab[(s_, i_)] for i_ in islands] for s_ in species], "birds",
        "rows Adelie, Chinstrap, Gentoo; columns Biscoe, Dream, Torgersen",
        brief=[[44, 56, 52], [0, 68, 0], [124, 0, 0]])
    icount = Counter(isl)
    put("island_counts", [icount[i_] for i_ in islands], "birds", "birds per island", brief=[168, 124, 52])
    put("p_adelie_and_dream", tab[("Adelie", "Dream")] / 344, "", "56 / 344", brief=0.16, digits=2)
    put("p_adelie_or_dream",
        (sc["Adelie"] + icount["Dream"] - tab[("Adelie", "Dream")]) / 344, "",
        "Adelie or Dream: (152 + 124 - 56) / 344", brief=0.64, digits=2)
    cond_dream = [tab[(s_, "Dream")] / icount["Dream"] for s_ in species]
    put("cond_given_dream", cond_dream, "", "P(species | Dream) = count / 124", brief=[0.45, 0.55, 0], digits=2)
    cond_adelie = [tab[("Adelie", i_)] / sc["Adelie"] for i_ in islands]
    put("cond_given_adelie", cond_adelie, "", "P(island | Adelie) = count / 152", brief=[0.29, 0.37, 0.34], digits=2)
    cond_biscoe = [tab[(s_, "Biscoe")] / icount["Biscoe"] for s_ in species]
    put("cond_given_biscoe", cond_biscoe, "", "P(species | Biscoe) = count / 168", brief=[0.26, 0, 0.74], digits=2)
    for k in ("cond_given_dream", "cond_given_adelie", "cond_given_biscoe"):
        N[k]["shown"] = shown_share(N[k]["value"])
    # CountsTable: the three conditions the brief does not list, and "no condition"
    for s_ in ("Chinstrap", "Gentoo"):
        v = [tab[(s_, i_)] / sc[s_] for i_ in islands]
        put(f"cond_given_{s_.lower()}", v, "", f"P(island | {s_}) = count / {sc[s_]}", shown=shown_share(v))
    v = [tab[(s_, "Torgersen")] / icount["Torgersen"] for s_ in species]
    put("cond_given_torgersen", v, "", f"P(species | Torgersen) = count / {icount['Torgersen']}", brief=[1, 0, 0],
        shown=shown_share(v))
    v = [[tab[(s_, i_)] / len(rows) for i_ in islands] for s_ in species]
    put("shares_of_344", v, "", "CountsTable, \"no condition\": each cell / 344 (rows Adelie, Chinstrap, Gentoo; columns "
        "Biscoe, Dream, Torgersen)", shown=shown_share(v))
    put("p_gentoo_given_biscoe", 124 / icount["Biscoe"], "", "124 / 168", brief=0.74, digits=2)
    put("p_biscoe_given_gentoo", tab[("Gentoo", "Biscoe")] / sc["Gentoo"], "", "124 / 124", brief=1, digits=0)
    put("p_gentoo", sc["Gentoo"] / 344, "", "124 / 344", brief=0.36, digits=2)
    put("p_biscoe", icount["Biscoe"] / 344, "", "168 / 344", brief=0.49, digits=2)
    put("p_gentoo_times_p_biscoe", (sc["Gentoo"] / 344) * (icount["Biscoe"] / 344), "", "0.36 x 0.49 (unrounded)",
        brief=0.18, digits=2)
    put("p_gentoo_and_biscoe", tab[("Gentoo", "Biscoe")] / 344, "", "124 / 344", brief=0.36, digits=2)
    put("mcq4_p_chinstrap_given_dream", 68 / 124, "", "68 / 124", brief=0.55, digits=2)

    # slide 37: one bird drawn at random, again and again, with the generator and the seed of the demos;
    # draw j is the row at index floor(u x 344) of the table in file order
    OB = {"seed": 8, "at": [10, 100, 1000]}
    g = Mulberry32(OB["seed"])
    drawn = [sp[int(g() * len(rows))] for _ in range(OB["at"][-1])]
    hits = [sum(x == "Adelie" for x in drawn[:k]) for k in OB["at"]]
    P["one_bird"] = {**OB, "order": species, "letters": "ACG", "draws": "".join(x[0] for x in drawn), "adelie": hits}
    put("one_bird_adelie", hits, "birds", "Adelie among the first 10, 100, 1000 birds drawn one at a time from the 344 rows, "
        "with replacement; mulberry32(8), the row at index floor(u x 344)", **OB)
    put("one_bird_share", [h / k for h, k in zip(hits, OB["at"])], "", "the same / 10, / 100, / 1000; the table: 152 / 344 = 0.442",
        digits=3)

    # slide 42: the product rule on one cell; slide 46: its two checks
    a_, b_, c_ = tab[("Adelie", "Biscoe")], icount["Biscoe"], len(rows)
    put("product_adelie_biscoe", [a_ / c_, a_ / b_, b_ / c_, (a_ / b_) * (b_ / c_), 152 / c_ * b_ / c_], "",
        "44 / 344; P(Adelie | Biscoe) = 44 / 168; P(Biscoe) = 168 / 344; their product; P(Adelie) x P(Biscoe), "
        "with P(Adelie) = 152 / 344", digits=3)
    put("product_gentoo_biscoe", [124 / c_, 124 / b_, b_ / c_, (124 / b_) * (b_ / c_), 124 / c_ * b_ / c_], "",
        "124 / 344; P(Gentoo | Biscoe); P(Biscoe); their product; P(Gentoo) x P(Biscoe)", digits=3)

    # sex x species
    known = [(sp[i], sex[i]) for i in range(len(rows)) if sex[i] != "NA"]
    put("sex_known", len(known), "birds", "rows with sex male or female", brief=333)
    fem = Counter(s_ for s_, x in known if x == "female")
    tot = Counter(s_ for s_, _ in known)
    put("female_by_species", [fem[s_] for s_ in species], "birds", "females per species", brief=[73, 34, 58])
    put("sexed_by_species", [tot[s_] for s_ in species], "birds", "sexed birds per species", brief=[146, 68, 119])
    put("female_share_by_species", [fem[s_] / tot[s_] for s_ in species], "", "females / sexed",
        brief=[0.50, 0.50, 0.49], digits=2)
    nf = sum(fem.values())
    put("female_all", [nf, nf / len(known)], "birds, share", "165 of 333", brief=[165, 0.50])
    N["female_all"]["agrees"] = nf == 165 and fmtd(nf / len(known), 2) == "0.50"
    put("p_female_and_adelie", fem["Adelie"] / len(known), "", "73 / 333", brief=0.219, digits=3)
    put("p_female", nf / len(known), "", "165 / 333", brief=0.495, digits=3)
    put("p_adelie_sexed", tot["Adelie"] / len(known), "", "146 / 333", brief=0.438, digits=3)
    put("p_female_times_p_adelie", (nf / len(known)) * (tot["Adelie"] / len(known)), "",
        "unrounded product; with the shown factors 0.495 x 0.438 = 0.21681", brief=0.217, digits=3)

    pf, pa, pfa = nf / len(known), tot["Adelie"] / len(known), fem["Adelie"] / tot["Adelie"]
    put("product_female_adelie", [fem["Adelie"] / len(known), pfa, pa, pfa * pa, pf * pa], "",
        "73 / 333; P(female | Adelie) = 73 / 146; P(Adelie) = 146 / 333; their product; P(female) x P(Adelie)", digits=3)
    put("gentoo_females_if_independent", pf * tot["Gentoo"], "birds", "165 / 333 x 119: the Gentoo females if sex and species "
        "were independent (58 counted)", digits=1)

    # ---- slides 54-58: r and weighted mean
    pairs_mf = [(fl[i], bm[i]) for i in range(len(rows)) if fl[i] is not None]
    pairs_ld = [(bl[i], bd[i], sp[i]) for i in range(len(rows)) if bl[i] is not None]
    put("r_mass_flipper", corr([p[0] for p in pairs_mf], [p[1] for p in pairs_mf]), "", "r over 342 birds", brief=0.87, digits=2)
    put("r_depth_length", corr([p[0] for p in pairs_ld], [p[1] for p in pairs_ld]), "", "r over 342 birds", brief=-0.24, digits=2)
    rs = []
    for s_ in species:
        xs = [p[0] for p in pairs_ld if p[2] == s_]
        ys = [p[1] for p in pairs_ld if p[2] == s_]
        rs.append(corr(xs, ys))
    put("r_depth_length_by_species", rs, "", "r within Adelie (151), Chinstrap (68), Gentoo (123)",
        brief=[0.39, 0.65, 0.64], digits=2)
    def sides(pairs):
        """Points on the same side of both means, on opposite sides, on a mean line; the two means."""
        mx, my = mean([p[0] for p in pairs]), mean([p[1] for p in pairs])
        t = [(p[0] - mx) * (p[1] - my) for p in pairs]
        return [sum(x > 0 for x in t), sum(x < 0 for x in t), sum(x == 0 for x in t)], [mx, my]
    put("sides_mass_flipper", sides(pairs_mf)[0], "birds", "slide 54: birds on the same side of both means (both columns above, "
        "or both below), on opposite sides, on a mean line; flipper length and body mass")
    put("sides_depth_length", sides(pairs_ld)[0], "birds", "slides 54 and 58: the same for bill length and bill depth, all 342")
    by_ = [sides([p for p in pairs_ld if p[2] == s_]) for s_ in species]
    put("sides_depth_length_by_species", [x[0] for x in by_], "birds", "slide 58: each species about its own two means")
    put("sides_within_species", [sum(x[0][j] for x in by_) for j in range(3)], "birds", "slide 58: the three added")
    put("depth_length_means", sides(pairs_ld)[1], "mm", "mean bill length and depth of the 342", digits=2)
    put("depth_length_means_by_species", [x[1] for x in by_], "mm", "slide 58: mean bill length and depth of each species",
        shown=[shown(x[1], 2) for x in by_])
    put("gentoo_minus_adelie", [by_[2][1][j] - by_[0][1][j] for j in range(2)], "mm", "slide 58: Gentoo's means minus Adelie's, "
        "length and depth", digits=1)
    P["scatter"] = {"flipper_mass": [[p[0], p[1]] for p in pairs_mf],
                    "length_depth_species": [[p[0], p[1], p[2]] for p in pairs_ld]}
    bm_sp = {s_: [bl[i] for i in range(len(rows)) if bl[i] is not None and sp[i] == s_] for s_ in species}
    put("bill_mean_by_species", [mean(bm_sp[s_]) for s_ in species], "mm", "mean bill length per species",
        brief=[38.79, 48.83, 47.50], digits=2)
    rm = [rnd(mean(bm_sp[s_]), 2) for s_ in species]
    ns = [len(bm_sp[s_]) for s_ in species]
    put("bill_plain_mean_of_three", sum(rm) / 3, "mm", "(38.79 + 48.83 + 47.50) / 3 with the rounded means", brief=45.04,
        digits=2)
    wsum = sum(n_ * m_ for n_, m_ in zip(ns, rm))
    put("bill_weighted_sum_rounded", wsum, "mm", "151 x 38.79 + 68 x 48.83 + 123 x 47.50", brief=15020.2, digits=1)
    put("bill_weighted_mean", wsum / sum(ns), "mm", "that sum / 342", brief=43.92, digits=2)
    put("quick56_mean_of_400", (100 * 40 + 300 * 48) / 400, "mm", "(100 x 40 + 300 x 48) / 400", brief=46, digits=0)
    put("quick56_plain_mean", (40 + 48) / 2, "mm", "the wrong answer, (40 + 48) / 2", brief=44, digits=0)

    # ---- slide 57: SimpsonSplit on islands
    mi = {}
    for i_ in islands:
        xs = [bm[i] for i in range(len(rows)) if bm[i] is not None and isl[i] == i_]
        mi[i_] = (len(xs), mean(xs))
    put("mass_by_island", [[mi[i_][1], mi[i_][0]] for i_ in islands], "g, birds", "Biscoe, Dream, Torgersen: mean mass, birds",
        brief=[[4716, 167], [3713, 124], [3706, 51]])
    N["mass_by_island"]["agrees"] = all(fmtd(mi[i_][1], 0) == str(bm_) and mi[i_][0] == n_
                                        for i_, (bm_, n_) in zip(islands, [(4716, 167), (3713, 124), (3706, 51)]))
    cells = {}
    for s_ in species:
        for i_ in islands:
            xs = [bm[i] for i in range(len(rows)) if bm[i] is not None and isl[i] == i_ and sp[i] == s_]
            if xs:
                cells[(s_, i_)] = (len(xs), mean(xs))
    P["mass_by_island_species"] = {
        "groups": islands, "strata": species, "unit": "g", "digits": 0, "ylabel": "mean body mass (g)", "counted": "birds",
        "summary": {"kind": "range", "stratum": "Adelie", "text": "Adelie on the three islands"},
        "overall": {i_: {"n": mi[i_][0], "mean": mi[i_][1]} for i_ in islands},
        "cells": [{"group": i_, "stratum": s_, "n": cells[(s_, i_)][0], "mean": cells[(s_, i_)][1]}
                  for i_ in islands for s_ in species if (s_, i_) in cells]}
    brief_cells = {("Adelie", "Biscoe"): (3710, 44), ("Adelie", "Dream"): (3688, 56), ("Adelie", "Torgersen"): (3706, 51),
                   ("Chinstrap", "Dream"): (3733, 68), ("Gentoo", "Biscoe"): (5076, 123)}
    put("mass_by_island_species", {f"{s_} on {i_}": [cells[(s_, i_)][1], cells[(s_, i_)][0]] for (s_, i_) in sorted(cells)},
        "g, birds", "mean mass and birds per species and island", brief={f"{s_} on {i_}": list(v) for (s_, i_), v in sorted(brief_cells.items())})
    N["mass_by_island_species"]["agrees"] = all(fmtd(cells[k][1], 0) == str(v[0]) and cells[k][0] == v[1]
                                                for k, v in brief_cells.items()) and set(cells) == set(brief_cells)
    rb = (44 * rnd(cells[("Adelie", "Biscoe")][1], 0) + 123 * rnd(cells[("Gentoo", "Biscoe")][1], 0)) / 167
    rd = (56 * rnd(cells[("Adelie", "Dream")][1], 0) + 68 * rnd(cells[("Chinstrap", "Dream")][1], 0)) / 124
    put("readout_biscoe_weighted", rb, "g", "(44 x 3710 + 123 x 5076) / 167 with the rounded means", brief=4716, digits=0)
    put("readout_dream_weighted", rd, "g", "(56 x 3688 + 68 x 3733) / 124 with the rounded means", brief=3713, digits=0)
    if fmtd(rb, 0) != fmtd(mi["Biscoe"][1], 0) or fmtd(rd, 0) != fmtd(mi["Dream"][1], 0):
        raise SystemExit("a SimpsonSplit readout does not hold with its rounded numbers")
    ad = [cells[("Adelie", i_)][1] for i_ in islands]
    adr = [rnd(x, 0) for x in ad]
    put("adelie_mass_range_islands", [min(adr), max(adr), max(adr) - min(adr)], "g",
        "Adelie mean mass on the three islands, rounded to 1 g: lowest, highest, difference of the rounded means",
        brief=[3688, 3710, 22], digits=0, unrounded_difference=max(ad) - min(ad))
    put("biscoe_gentoo_share", [cells[("Gentoo", "Biscoe")][0], mi["Biscoe"][0]], "birds", "Gentoo among Biscoe's weighed birds",
        brief=[123, 167])
    put("biscoe_minus_dream", mi["Biscoe"][1] - mi["Dream"][1], "g", "Biscoe's mean - Dream's (the 'about 1000 g' of the Ask)",
        digits=0)

    # ---- For the Curious 2: r on four birds
    d4 = [x for x in bd if x is not None][:4]
    put("fc2_four_depths", d4, "mm", "bill depth of the first four measured birds", brief=[18.7, 17.4, 18.0, 19.3])
    md4 = mean(d4)
    put("fc2_means", [m4, md4], "mm", "mean length, mean depth", brief=[38.9, 18.35], digits=2)
    prods = [(x - m4) * (y - md4) for x, y in zip(x4, d4)]
    put("fc2_products", prods, "mm²", "(x_i - mean x)(y_i - mean y)", brief=[0.07, -0.57, -0.49, -2.09], digits=2)
    put("fc2_sum_products", sum(prods), "mm²", "their sum", brief=-3.08, digits=2)
    put("fc2_sds", [sd(x4), sd(d4)], "mm", "s of lengths and of depths", brief=[1.549, 0.827], digits=3)
    put("fc2_r", sum(prods) / (3 * sd(x4) * sd(d4)), "", "-3.08 / (3 x 1.549 x 0.827)", brief=-0.80, digits=2)

    # ---- MCQ 2
    v = [2, 4, 4, 6]
    put("mcq2_options", [math.sqrt(ss(v) / 4), sd(v), 2.00, ss(v) / 3], "mm",
        "values 2, 4, 4, 6: s with N, s with N - 1 (the answer), a distractor, s² with N - 1",
        brief=[1.41, 1.63, 2.00, 2.67], digits=2)
    put("mcq1_na_as_0", mean(zero), "mm", "15 021.3 / 344", brief=43.67, digits=2)


CHECK_RULES = [
    {"id": "completeness", "check": "Completeness", "rule": "a value in every cell"},
    {"id": "validity", "check": "Validity",
     "rule": "three species, three islands; sex male or female; year 2007, 2008 or 2009"},
    {"id": "uniqueness", "check": "Uniqueness", "rule": "no row twice"},
    {"id": "consistency", "check": "Consistency", "rule": "all four measurements or none; bill longer than deep"},
    {"id": "units", "check": "Units",
     "rule": "bill length 25\u201370 mm, depth 10\u201325 mm, flipper 150\u2013250 mm, mass 2000\u20137000 g"},
]
UNIT_LIMITS = [("bill_length_mm", "mm", 25, 70), ("bill_depth_mm", "mm", 10, 25),
               ("flipper_length_mm", "mm", 150, 250), ("body_mass_g", "g", 2000, 7000)]


def run_checks(hdr, rows):
    """The five rules of slide 10 on a table of text cells (NA = not known):
    the rows that break each rule, and what was found."""
    col = {h: j for j, h in enumerate(hdr)}
    meas = [col[c] for c, _, _, _ in UNIT_LIMITS]
    na_rows = sum("NA" in r for r in rows)
    na_cells = sum(c == "NA" for r in rows for c in r)
    ok_names = {"species": {"Adelie", "Chinstrap", "Gentoo"}, "island": {"Biscoe", "Dream", "Torgersen"},
                "sex": {"male", "female", "NA"}, "year": {"2007", "2008", "2009"}}
    validity = sum(any(r[col[c]] not in names for c, names in ok_names.items()) for r in rows)
    seen, twice = set(), 0
    for r in rows:
        t = tuple(r)
        twice += t in seen
        seen.add(t)
    consistency, none_measured, diffs = 0, 0, []
    for r in rows:
        v = [num(r[j]) for j in meas]
        known = sum(x is not None for x in v)
        none_measured += known == 0
        bad = known not in (0, 4)
        if v[0] is not None and v[1] is not None:
            diffs.append(v[0] - v[1])
            bad = bad or v[0] <= v[1]
        consistency += bad
    units, ranges = 0, []
    for r in rows:
        units += any(num(r[col[c]]) is not None and not lo <= num(r[col[c]]) <= hi for c, _, lo, hi in UNIT_LIMITS)
    for c, unit, lo, hi in UNIT_LIMITS:
        v = [num(r[col[c]]) for r in rows if num(r[col[c]]) is not None]
        ranges.append({"column": c, "unit": unit, "min": min(v), "max": max(v)})
    return {"rows": len(rows),
            "counts": {"completeness_rows": na_rows, "completeness_cells": na_cells, "validity": validity,
                       "uniqueness": twice, "consistency": consistency, "units": units},
            "found": {"ranges": ranges, "none_measured": none_measured,
                      "min_length_minus_depth": float(fmtd(min(diffs), 1))}}


def five_checks(hdr, rows):
    """Slide 10's demo: the same five rules run on the table with one mistake
    planted, once per state, so the component shows counts and holds no rule."""
    col = {h: j for j, h in enumerate(hdr)}
    meas = [c for c, _, _, _ in UNIT_LIMITS]

    def planted(edit):
        t = [list(r) for r in rows]
        edit(t)
        return t

    def kg(t):
        t[0][col["body_mass_g"]] = typ(float(t[0][col["body_mass_g"]]) / 1000).replace("\u2212", "-")

    def twice(t):
        t.insert(1, list(t[0]))

    def minus999(t):
        for r in t:
            for c in meas:
                if r[col[c]] == "NA":
                    r[col[c]] = "-999"

    def depth_na(t):
        t[0][col["bill_depth_mm"]] = "NA"

    def lower(t):
        t[0][col["species"]] = t[0][col["species"]].lower()

    r1 = rows[0]
    na_meas_rows = [i for i, r in enumerate(rows, 1) if r[col["bill_length_mm"]] == "NA"]
    na_meas_cells = sum(r[col[c]] == "NA" for r in rows for c in meas)
    states = [
        ("opening", "", f"no mistake planted: the file as published, {len(rows)} rows", None),
        ("kg", "mass in kg",
         f"row 1: body_mass_g {r1[col['body_mass_g']]} \u2192 {typ(float(r1[col['body_mass_g']]) / 1000)}", kg),
        ("twice", "row 1 twice", f"row 1 written twice: {len(rows) + 1} rows", twice),
        ("minus999", "NA as \u2212999",
         f"rows {' and '.join(map(str, na_meas_rows))}: the {na_meas_cells} NA measurements written {typ(-999)}", minus999),
        ("depth_na", "a depth erased", f"row 1: bill_depth_mm {r1[col['bill_depth_mm']]} \u2192 NA", depth_na),
        ("lower", "adelie", f"row 1: species {r1[col['species']]} \u2192 {r1[col['species']].lower()}", lower),
    ]
    out = []
    for sid, label, edit_text, edit in states:
        res = run_checks(hdr, planted(edit) if edit else rows)
        out.append({"id": sid, "label": label, "edit": edit_text, **res})
    o = out[0]
    want = {"completeness_rows": N["na_rows"]["value"], "completeness_cells": N["na_cells"]["value"],
            "validity": N["check_validity_breaks"]["value"], "uniqueness": N["check_duplicate_rows"]["value"],
            "consistency": N["check_bill_longer_than_deep_breaks"]["value"], "units": N["check_units_breaks"]["value"]}
    if o["counts"] != want or [[r["min"], r["max"]] for r in o["found"]["ranges"]] != N["check_units_found_ranges"]["value"] \
            or o["found"]["min_length_minus_depth"] != float(N["check_bill_minus_depth_min"]["shown"]) \
            or o["found"]["none_measured"] != len(N["rows_without_measurements"]["value"]):
        raise SystemExit("FiveChecks: the opening state is not slide 10's table")
    T["five_checks"] = {"rules": CHECK_RULES, "states": out,
                        "limits": [{"column": c, "unit": u, "min": lo, "max": hi} for c, u, lo, hi in UNIT_LIMITS]}
    brief = {"kg": [11, 19, 0, 0, 0, 1], "twice": [11, 19, 0, 1, 0, 0], "minus999": [11, 11, 0, 0, 2, 2],
             "depth_na": [12, 20, 0, 0, 1, 0], "lower": [11, 19, 1, 0, 0, 0]}
    for st in out[1:]:
        c = st["counts"]
        put(f"fivechecks_{st['id']}", [c["completeness_rows"], c["completeness_cells"], c["validity"], c["uniqueness"],
                                       c["consistency"], c["units"]], "rows, cells, rows, rows, rows, rows",
            f"slide 10's demo, \"{st['label']}\" ({st['edit']}): Completeness rows and cells, Validity, Uniqueness, "
            "Consistency, Units", brief=brief[st["id"]], rows=st["rows"],
            found_ranges=[[r["min"], r["max"]] for r in st["found"]["ranges"]],
            min_length_minus_depth=st["found"]["min_length_minus_depth"], none_measured=st["found"]["none_measured"])


def raw_bytes(key):
    return (CACHE / SOURCES[key]["file"]).read_bytes()


def penguins_raw():
    hdr, rows, _ = table(raw_bytes("penguins_raw"))
    put("raw_rows_columns", [len(rows), len(hdr)], "rows, columns", "penguins_raw.csv", brief=[344, 17])
    put("raw_bytes", SOURCES["penguins_raw"]["bytes"], "bytes", "size of the download", brief=53098)
    H = {h: j for j, h in enumerate(hdr)}
    # same birds, same order?
    same = all(num(r[H["Culmen Length (mm)"]]) == P["bl"][i] and num(r[H["Body Mass (g)"]]) == P["bm"][i]
               for i, r in enumerate(rows))
    put("raw_rows_align_with_penguins", same, "", "row i of the raw table has the bill length and mass of row i of penguins.csv",
        brief=True)
    na_rows = [i for i, r in enumerate(P["rows"], 1) if "NA" in r]
    reasons = defaultdict(list)
    for i in na_rows:
        c = rows[i - 1][H["Comments"]]
        key = ("Adult not sampled." if "Adult not sampled" in c else
               "No blood sample obtained." if "No blood sample" in c else
               "Sexing primers did not amplify." if "Sexing primers" in c else c)
        reasons[key].append(i)
    put("na_reasons", {k: v for k, v in sorted(reasons.items())}, "rows", "Comments of the raw table for the 11 NA rows",
        brief={"Adult not sampled.": [4, 272], "No blood sample obtained.": [9, 10, 11, 12],
               "Sexing primers did not amplify.": [48, 179, 219, 257, 269]})
    put("na_comments_verbatim", {i: rows[i - 1][H["Comments"]] for i in na_rows}, "", "the Comments cell of each NA row, verbatim")
    put("rows_9_12_nests", [[rows[i - 1][H["Individual ID"]], rows[i - 1][H["Island"]], rows[i - 1][H["Date Egg"]]]
                            for i in (9, 10, 11, 12)], "", "Individual ID, island, Date Egg of rows 9-12",
        brief="nests N5 and N6 on Torgersen, 9 November 2007")
    N["rows_9_12_nests"]["agrees"] = all(rows[i - 1][H["Island"]] == "Torgersen" and rows[i - 1][H["Date Egg"]] == "2007-11-09"
                                         and rows[i - 1][H["Individual ID"]][:2] in ("N5", "N6") for i in (9, 10, 11, 12))
    nosex = [P["bm"][i - 1] for i in na_rows if P["bm"][i - 1] is not None]
    put("nosex_mass_mean", [len(nosex), mean(nosex), mean(P["masses"])], "birds, g, g",
        "birds without sex but with a mass: count, their mean mass, mean of all 342", brief=[9, 4006, 4202])
    N["nosex_mass_mean"]["agrees"] = len(nosex) == 9 and fmtd(mean(nosex), 0) == "4006" and fmtd(mean(P["masses"]), 0) == "4202"
    nests = defaultdict(list)
    for r in rows:
        nests[(r[H["studyName"]], r[H["Species"]], r[H["Individual ID"]][:-2])].append(r)
    sizes = Counter(len(v) for v in nests.values())
    put("nests", [len(nests), dict(sizes)], "nests", "rows grouped by (studyName, Species, nest of Individual ID NnAm)",
        brief=172)
    N["nests"]["agrees"] = len(nests) == 172 and set(sizes) == {2}
    both = [v for v in nests.values() if all(r[H["Sex"]] in ("MALE", "FEMALE") for r in v)]
    mf = sum(sorted(r[H["Sex"]] for r in v) == ["FEMALE", "MALE"] for v in both)
    put("nests_both_sexed", [len(both), mf], "nests", "nests with both birds sexed; of them one male and one female",
        brief=[163, 163])
    put("stage_values", dict(Counter(r[H["Stage"]] for r in rows)), "rows", "values of the Stage column",
        brief={"Adult, 1 Egg Stage": 344})


# ---------------------------------------------------------------- Berkeley

T: dict = {}


def berkeley():
    hdr, rows, text = table(raw_bytes("ucb"))
    lines = text.split("\n")
    put("ucb_header_row1", [lines[0], lines[1]], "", "the first two lines, byte for byte",
        brief=["rownames,Admit,Gender,Dept,Freq", "1,Admitted,Male,A,512"])
    put("ucb_rows_columns", [len(rows), len(hdr)], "rows, columns", "UCBAdmissions.csv", brief=[24, 5])
    tot = sum(int(r[4]) for r in rows)
    put("ucb_applicants", tot, "applicants", "sum of Freq", brief=4526)
    depts = sorted({r[3] for r in rows})
    c = {(r[1], r[2], r[3]): int(r[4]) for r in rows}
    app = {(g, d): c[("Admitted", g, d)] + c[("Rejected", g, d)] for g in ("Male", "Female") for d in depts}
    adm = {(g, d): c[("Admitted", g, d)] for g in ("Male", "Female") for d in depts}
    out = {}
    for g, lab in (("Male", "men"), ("Female", "women")):
        A = sum(adm[(g, d)] for d in depts)
        n = sum(app[(g, d)] for d in depts)
        out[lab] = (A, n)
        put(f"ucb_{lab}_overall", [A, n, 100 * A / n], "admitted, applied, %", f"{lab}: admitted / applied",
            brief=[1198, 2691, 44.5] if g == "Male" else [557, 1835, 30.4])
        N[f"ucb_{lab}_overall"]["agrees"] = [A, n, fmtd(100 * A / n, 1)] == (
            [1198, 2691, "44.5"] if g == "Male" else [557, 1835, "30.4"])
        rates = [100 * adm[(g, d)] / app[(g, d)] for d in depts]
        put(f"ucb_{lab}_rates", rates, "%", "admitted / applied per department A-F",
            brief=[62.1, 63.0, 36.9, 33.1, 27.7, 5.9] if g == "Male" else [82.4, 68.0, 34.1, 34.9, 23.9, 7.0], digits=1)
        put(f"ucb_{lab}_applied", [app[(g, d)] for d in depts], "applicants", "per department A-F",
            brief=[825, 560, 325, 417, 191, 373] if g == "Male" else [108, 25, 593, 375, 393, 341])
        prods = [app[(g, d)] * rnd(100 * adm[(g, d)] / app[(g, d)], 1) / 100 for d in depts]
        put(f"ucb_{lab}_weighted_products", prods, "people", "applied x rate (rate rounded to 0.1 %)",
            brief=None if g == "Male" else [89, 17, 202, 131, 94, 24], digits=0)
        if [int(rnd(p, 0)) for p in prods] != [adm[(g, d)] for d in depts]:
            raise SystemExit(f"Berkeley {lab}: a rounded product is not the admitted count")
        put(f"ucb_{lab}_plain_mean_of_rates", mean(rates), "%", "unweighted mean of the six rates",
            brief=38.1 if g == "Male" else 41.7, digits=1)
        ab = app[(g, "A")] + app[(g, "B")]
        put(f"ucb_{lab}_share_A_B", ab / sum(app[(g, d)] for d in depts), "", "share of applications to A and B",
            brief=0.51 if g == "Male" else 0.07, digits=2)
    women_higher = [d for d in depts if adm[("Female", d)] / app[("Female", d)] > adm[("Male", d)] / app[("Male", d)]]
    put("ucb_women_higher_in", women_higher, "", "departments where women's rate is higher", brief=["A", "B", "D", "F"])
    T["berkeley"] = {"groups": ["men", "women"], "strata": depts, "unit": "%", "per": 100, "digits": 1,
                     "ylabel": "admitted (%)", "counted": "applicants", "cases": "admitted",
                     "summary": {"kind": "higher", "group": "women", "text": "women admitted more often in",
                                 "of": "departments"},
                     "cells": [{"group": lab, "stratum": d, "n": app[(g, d)], "cases": adm[(g, d)]}
                               for g, lab in (("Male", "men"), ("Female", "women")) for d in depts],
                     "source": SOURCES["ucb"]["url"]}


# ---------------------------------------------------------------- rapid test

COCHRANE = "https://pubmed.ncbi.nlm.nih.gov/41312797/"
COCHRANE_DOI = "https://doi.org/10.1002/14651858.CD013705.pub4"


def rapid_test():
    q = ("Cochrane Database Syst Rev, 28 Nov 2025, doi:10.1002/14651858.CD013705.pub4 (PubMed 41312797), abstract, "
         "Main results: \"... compared to where COVID-19 testing was reported to be widely available to anyone on "
         "presentation for testing (53.0%, 95% CI 48.4% to 57.5%; 103 evaluations; 129,032 samples, 5660 cases) ... "
         "Average specificity was similarly high for both groups (99.4% and 99.6%). ... At 0.5% prevalence using "
         "summary data for asymptomatic people, where testing was widely available and where epidemiological exposure "
         "to COVID-19 was suspected, resulting PPVs would be 40% and 33%\"")
    published("rapid_sensitivity", 53.0, "%", COCHRANE, q, brief=53.0, version="CD013705.pub4, 2025 (28 Nov 2025)")
    published("rapid_specificity", 99.6, "%", COCHRANE, q, brief=99.6)
    published("rapid_prevalence_example", 0.5, "%", COCHRANE, q, brief=0.5)
    published("rapid_ppv_published", 40, "%", COCHRANE, q, brief=0.40)
    N["rapid_ppv_published"]["agrees"] = True
    published("rapid_review_version", "CD013705.pub4, published 28 Nov 2025", "", COCHRANE, q, brief="2025 update")
    N["rapid_review_version"]["agrees"] = True
    sens, spec = 0.530, 0.996
    far = rnd(1 - spec, 3)
    STOPS = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20]
    T["rapid_test"] = {"population": 100000, "prevalence": 0.005, "efficiency": sens, "false_alarm_rate": far,
                       "prevalence_stops": STOPS,
                       "efficiency_range": {"min": 0.30, "max": 1.0, "step": 0.01},
                       "false_alarm_range": {"min": 0.0, "max": 0.05, "step": 0.001},
                       "source": "Rapid antigen tests, people without symptoms: Cochrane review CD013705 (2025 update, "
                                 "doi:10.1002/14651858.CD013705.pub4)"}
    def counts(prev, eff=sens, fa=far):
        inf = people(100000 * prev)
        notinf = 100000 - inf
        tp = people(inf * eff)
        fp = people(notinf * fa)
        return (inf, tp, inf - tp, fp, notinf - fp, tp + fp, tp / (tp + fp))

    res = {prev: counts(prev) for prev in STOPS}
    inf, tp, fn, fp, tn, pos, pur = res[0.005]
    put("rapid_table_0.5pct", [inf, tp, fn, fp, tn, pos, 100000 - pos], "people",
        "100 000 x 0.5%; x 0.53; x 0.004, rounded to whole people: infected, TP, FN, FP, TN, positives, negatives",
        brief=[500, 265, 235, 398, 99102, 663, 99337])
    put("rapid_efficiency", tp / inf, "", "265 / 500", brief=0.53, digits=2)
    put("rapid_false_alarm_rate", fp / (100000 - inf), "", "398 / 99 500", brief=0.004, digits=3)
    put("rapid_purity_0.5pct", pur, "", "265 / 663", brief=0.40, digits=2)
    for prev, br in ((0.05, [2650, 380, 0.87]), (0.001, [53, 400, 0.12]), (0.10, [5300, 360, 0.94])):
        _, tp_, _, fp_, _, _, pur_ = res[prev]
        put(f"rapid_at_{prev * 100:g}pct", [tp_, fp_, pur_], "people, people, purity", "true and false positives, purity",
            brief=br)
        N[f"rapid_at_{prev * 100:g}pct"]["agrees"] = [tp_, fp_, fmtd(pur_, 2)] == [br[0], br[1], fmtd(br[2], 2)]
    for prev, br in ((0.002, [106, 399, 0.21]), (0.01, [530, 396, 0.57]), (0.02, [1060, 392, 0.73]),
                     (0.20, [10600, 320, 0.97])):
        _, tp_, _, fp_, _, _, pur_ = res[prev]
        put(f"rapid_at_{prev * 100:g}pct", [tp_, fp_, pur_], "people, people, purity",
            "NaturalFrequencies: true and false positives, purity", brief=br)
        N[f"rapid_at_{prev * 100:g}pct"]["agrees"] = [tp_, fp_, fmtd(pur_, 2)] == [br[0], br[1], fmtd(br[2], 2)]
    # the states scripts/check-demos.mjs visits: each slider at its minimum, middle and maximum
    er, fr = T["rapid_test"]["efficiency_range"], T["rapid_test"]["false_alarm_range"]
    mid = lambda r: float(f"{r['min'] + round((r['max'] - r['min']) / 2 / r['step']) * r['step']:.12g}")
    chk = {}
    for name, prev in (("share infected min", STOPS[0]), ("share infected mid", STOPS[round((len(STOPS) - 1) / 2 + 1e-9)]),
                       ("share infected max", STOPS[-1])):
        c = counts(prev)
        chk[f"{name} ({prev * 100:g}%)"] = [c[1], c[3], c[5], c[6]]
    for name, e in (("efficiency min", er["min"]), ("efficiency mid", mid(er)), ("efficiency max", er["max"])):
        c = counts(0.005, eff=e)
        chk[f"{name} ({e * 100:g}%)"] = [c[1], c[3], c[5], c[6]]
    for name, f_ in (("false-alarm rate min", fr["min"]), ("false-alarm rate mid", mid(fr)), ("false-alarm rate max", fr["max"])):
        c = counts(0.005, fa=f_)
        chk[f"{name} ({f_ * 100:g}%)"] = [c[1], c[3], c[5], c[6]]
    put("rapid_checker_states", chk, "people, people, people, purity",
        "NaturalFrequencies with one slider moved from the opening state (0.5%, 53%, 0.4%): true positives, false "
        "positives, positives, purity; counts rounded half away from zero as the kit's round()",
        shown={k: [v[0], v[1], v[2], shown_share(v[3])] for k, v in chk.items()})
    put("bayes_purity", 0.53 * 0.005 / 0.00663, "", "0.53 x 0.005 / 0.00663", brief=0.40, digits=2)


# ---------------------------------------------------------------- Israel

MORRIS = ("https://www.covid-datascience.com/post/"
          "israeli-data-how-can-efficacy-vs-severe-disease-be-strong-when-60-of-hospitalized-are-vaccinated")


def israel():
    q_table = ("J. Morris, 'Israeli data: How can efficacy vs. severe disease be strong when 60% of hospitalized are "
               "vaccinated?', 17 Aug 2021 (updated 20 Oct 2021), table image: All ages 1,302,912 not vax / 5,634,634 "
               "fully vax, severe 214 / 301; <50 1,116,834 / 3,501,118, severe 43 / 11; >50 186,078 / 2,133,516, "
               "severe 171 / 290; per 100k 16.4 / 5.3, 3.9 / 0.3, 91.9 / 13.6; efficacy 67.5%, 91.8%, 85.2%")
    q_typo = ("\"BTW, My original table had two typos -- the 91.9 was 90.9 and 2,133,516 was 2,170,563. These were "
              "powerpoint cut and paste typos, and did not affect the %, cases per 100k, or effectiveness numbers. "
              "These are all correct.\"")
    pop = {"all": (1302912, 5634634), "under 50": (1116834, 3501118), "50 and over": (186078, 2133516)}
    sev = {"all": (214, 301), "under 50": (43, 11), "50 and over": (171, 290)}
    published("israel_counts_as_printed", {k: {"not vaccinated": [sev[k][0], pop[k][0]], "vaccinated": [sev[k][1], pop[k][1]]}
                                           for k in pop}, "severe cases, people", MORRIS, q_table,
              brief={"all": {"not vaccinated": [214, 1302912], "vaccinated": [301, 5634634]},
                     "under 50": {"not vaccinated": [43, 1116834], "vaccinated": [11, 3501118]},
                     "50 and over": {"not vaccinated": [171, 186078], "vaccinated": [290, 2133516]}},
              how="read from the table image of the post on " + READ)
    published("israel_typo_note", q_typo, "", MORRIS, q_typo, how="quoted from the post on " + READ)
    put("israel_sums_hold_as_printed", [pop["under 50"][1] + pop["50 and over"][1], 11 + 290,
                                        pop["under 50"][0] + pop["50 and over"][0], 43 + 171], "people, cases",
        "vaccinated populations, vaccinated cases, unvaccinated populations, unvaccinated cases summed over ages",
        brief=[5634634, 301, 1302912, 214])
    rates = {k: [1e5 * sev[k][0] / pop[k][0], 1e5 * sev[k][1] / pop[k][1]] for k in pop}
    put("israel_rates_per_100k", rates, "per 100 000", "severe / population x 100 000, counts as printed",
        brief={"all": [16.4, 5.3], "under 50": [3.9, 0.3], "50 and over": [91.9, 13.6]})
    N["israel_rates_per_100k"]["agrees"] = all(
        [fmtd(x, 1) for x in rates[k]] == [fmtd(x, 1) for x in v]
        for k, v in {"all": [16.4, 5.3], "under 50": [3.9, 0.3], "50 and over": [91.9, 13.6]}.items())
    put("israel_rate_50plus_vax_with_corrected_pop", 1e5 * 290 / 2170563, "per 100 000",
        "290 / 2 170 563 x 100 000: Morris's 'corrected' population does not give his printed 13.6", digits=1)
    put("israel_vax_total_with_corrected_pop", 3501118 + 2170563, "people",
        "3 501 118 + 2 170 563: does not add to the printed 5 634 634")
    T["israel"] = {"groups": ["vaccinated", "not vaccinated"], "strata": ["under 50", "50 and over"], "unit": "per 100 000",
                   "per": 100000, "digits": 1, "ylabel": "severe cases per 100\u2009000", "counted": "people", "cases": "severe",
                   "summary": {"kind": "lower", "group": "vaccinated", "text": "vaccinated: the lower rate in",
                               "of": "age groups"},
                   "cells": [{"group": "vaccinated", "stratum": "under 50", "n": 3501118, "cases": 11},
                             {"group": "vaccinated", "stratum": "50 and over", "n": 2133516, "cases": 290},
                             {"group": "not vaccinated", "stratum": "under 50", "n": 1116834, "cases": 43},
                             {"group": "not vaccinated", "stratum": "50 and over", "n": 186078, "cases": 171}],
                   "source": "Severe COVID patients in hospital, 15 August 2021, Israeli Ministry of Health; table by "
                             "J. Morris, 17 August 2021, counts as printed", "address": MORRIS}


# ---------------------------------------------------------------- coins and looks

def rooms_and_looks():
    q = 31 / 32
    put("five_heads_one_person", 1 / 32, "", "(1/2)^5", brief=0.031, digits=3)
    put("not_five_heads_one_person", q, "", "31/32", brief=0.969, digits=3)
    people = [1, 2, 3, 4, 5, 10, 20, 30]
    put("nobody_five_heads", [q ** n for n in people], "", "(31/32)^n for n = " + ", ".join(map(str, people)),
        brief=[0.969, 0.938, 0.909, 0.881, 0.853, 0.728, 0.530, 0.386], digits=3)
    put("somebody_five_heads", [1 - q ** n for n in people], "", "1 - (31/32)^n",
        brief=[0.031, 0.062, 0.091, 0.119, 0.147, 0.272, 0.470, 0.614], digits=3)
    rooms = [20, 25, 30, 40, 60, 100]
    put("room_someone_stands", [1 - q ** n for n in rooms], "", "1 - (31/32)^n for rooms of " + ", ".join(map(str, rooms)),
        brief=[0.47, 0.55, 0.61, 0.72, 0.85, 0.96], digits=2)
    put("room30_expected_standing", 30 / 32, "people", "30 / 32", brief=0.94, digits=2)
    put("room30_nobody", q ** 30, "", "(31/32)^30", brief=0.39, digits=2)
    put("coin_two_heads", 0.5 * 0.5, "", "1/2 x 1/2", brief=0.25, digits=2)
    ks = [1, 2, 3, 14, 20]
    put("looks_none", [0.95 ** k for k in ks], "", "0.95^k for k = 1, 2, 3, 14, 20", brief=[0.95, 0.9025, 0.857, 0.488, 0.358])
    N["looks_none"]["agrees"] = [fmtd(0.95 ** k, d) for k, d in zip(ks, [2, 4, 3, 3, 3])] == ["0.95", "0.9025", "0.857", "0.488", "0.358"]
    put("looks_at_least_one", [1 - 0.95 ** k for k in ks], "", "1 - 0.95^k", brief=[0.05, 0.10, 0.14, 0.51, 0.64], digits=2)
    put("looks_k50", 1 - 0.95 ** 50, "", "1 - 0.95^50", brief=0.92, digits=2)
    put("looks_k10", [0.95 ** 10, 1 - 0.95 ** 10], "", "0.95^10; 1 - 0.95^10", brief=[0.60, 0.40], digits=2)
    put("looks_k5_mcq5", 1 - 0.95 ** 5, "", "1 - 0.95^5", brief=0.23, digits=2)
    first = next(k for k in range(1, 100) if 1 - 0.95 ** k > 0.5)
    put("looks_first_k_more_likely_than_not", first, "looks", "smallest k with 1 - 0.95^k > 0.5", brief=14)
    # TwentyLooks seeded runs: mulberry32(seed 8), one draw per box, a box lights if u < p
    TL = {"k": 20, "p": 0.05, "seed": 8, "runs": 1000, "k_min": 1, "k_max": 50}
    T["twenty_looks"] = TL
    shares, first_runs = {}, {}
    k_mid = TL["k_min"] + round((TL["k_max"] - TL["k_min"]) / 2 + 1e-9)        # the checker's middle of the slider
    for k in (1, 14, TL["k"], k_mid, TL["k_max"]):
        g = Mulberry32(TL["seed"])
        hits = 0
        first_runs[k] = []
        for j in range(TL["runs"]):
            boxes = [i + 1 for i in range(k) if g() < TL["p"]]
            if j < 2:
                first_runs[k].append(boxes)
            hits += bool(boxes)
        shares[k] = hits / TL["runs"]
    put("twentylooks_first_runs", first_runs, "box numbers", "the lit boxes (1-based) of the first two runs for k = "
        + ", ".join(map(str, first_runs)) + "; the same generator", brief={"14": [[], [6, 11]], "20": [[20], None]})
    N["twentylooks_first_runs"]["agrees"] = first_runs[14] == [[], [6, 11]] and first_runs[20][0] == [20]
    put("twentylooks_computed", {k: [(1 - TL["p"]) ** k, 1 - (1 - TL["p"]) ** k] for k in shares}, "",
        "0.95^k and 1 - 0.95^k for the same k", shown={k: [fmtd((1 - TL["p"]) ** k, 2), fmtd(1 - (1 - TL["p"]) ** k, 2)]
                                                       for k in shares})
    put("twentylooks_seeded_share", shares, "", "share of 1000 runs with at least one lit box; mulberry32(8), a fresh "
        "generator per k, k draws per run, a box lights when u < 0.05", brief={"1": 0.049, "14": 0.487, "20": 0.616,
                                                                             "26": 0.729, "50": 0.912},
        generator="mulberry32, seed 8 (the component must use the same generator and order to show these)")
    N["twentylooks_seeded_share"]["agrees"] = {str(k): v for k, v in shares.items()} == N["twentylooks_seeded_share"]["brief"]


# ---------------------------------------------------------------- airquality

def airquality():
    hdr, rows, _ = table(raw_bytes("airquality"))
    put("aq_rows_columns", [len(rows), len(hdr)], "rows, columns", "airquality.csv", brief=[153, 7])
    put("aq_header", hdr, "", "the header", brief=["rownames", "Ozone", "Solar.R", "Wind", "Temp", "Month", "Day"])
    H = {h: j for j, h in enumerate(hdr)}
    oz = [num(r[H["Ozone"]]) for r in rows]
    sol = [num(r[H["Solar.R"]]) for r in rows]
    wind = [float(r[H["Wind"]]) for r in rows]
    temp = [float(r[H["Temp"]]) for r in rows]
    mon = [int(r[H["Month"]]) for r in rows]
    mark = Counter(r[H["Ozone"]] for r in rows if num(r[H["Ozone"]]) is None)
    put("aq_missing_mark", dict(mark), "cells", "the text of a missing Ozone cell", brief="empty cell")
    N["aq_missing_mark"]["agrees"] = set(mark) == {""}
    put("aq_ozone_missing", sum(x is None for x in oz), "days", "empty Ozone cells", brief=37)
    put("aq_solar_missing", sum(x is None for x in sol), "days", "empty Solar.R cells", brief=7)
    months = [5, 6, 7, 8, 9]
    put("aq_ozone_missing_by_month", [sum(1 for x, m in zip(oz, mon) if x is None and m == mm) for mm in months], "days",
        "May to September", brief=[5, 21, 5, 5, 1])
    o = [x for x in oz if x is not None]
    put("aq_ozone_days", len(o), "days", "days with an ozone value", brief=116)
    put("aq_ozone_mean", mean(o), "ppb", "mean over 116 days", brief=42.1, digits=1)
    put("aq_ozone_mean_fill0", sum(o) / len(oz), "ppb", "empty cells as 0: sum / 153", brief=31.9, digits=1)
    put("aq_temp_min", min(temp), "°F", "coldest day", brief=56, digits=0)
    put("aq_80F_in_C", (80 - 32) * 5 / 9, "°C", "(80 - 32) x 5/9", brief=26.7, digits=1)
    put("aq_hot_days_C_misread", sum(t > 30 for t in temp), "days", "Temp > 30, as if °C", brief=153)
    put("aq_hot_days", sum(t >= 80 for t in temp), "days", "Temp at least 80 °F", brief=73)
    mm = {m: mean([x for x, m_ in zip(oz, mon) if x is not None and m_ == m]) for m in months}
    nm = {m: sum(1 for x, m_ in zip(oz, mon) if x is not None and m_ == m) for m in months}
    put("aq_monthly_means", [mm[m] for m in months], "ppb", "mean ozone per month", digits=1)
    put("aq_monthly_days_measured", [nm[m] for m in months], "days", "days with ozone per month (June: 9)")
    N["aq_monthly_days_measured"]["brief"] = "June has 9 measured days"
    N["aq_monthly_days_measured"]["agrees"] = nm[6] == 9
    put("aq_mean_of_monthly_means", mean([mm[m] for m in months]), "ppb", "plain mean of the five monthly means", brief=40.7,
        digits=1)
    dim = {5: 31, 6: 30, 7: 31, 8: 31, 9: 30}
    put("aq_monthly_means_weighted_by_days_in_month", sum(dim[m] * mm[m] for m in months) / 153, "ppb",
        "monthly means weighted by the days of each month (31, 30, 31, 31, 30)", brief=40.9, digits=1)
    pairs = [(x, t) for x, t in zip(oz, temp) if x is not None]
    high = [(x, t) for x, t in pairs if x > 60]
    hot = [(x, t) for x, t in pairs if t >= 80]
    both = [(x, t) for x, t in pairs if x > 60 and t >= 80]
    put("aq_p_hot_given_high", [len(both), len(high), len(both) / len(high)], "days, days, share",
        "high ozone = above 60 ppb, hot = at least 80 °F; days with ozone", brief=[30, 31, 0.97])
    N["aq_p_hot_given_high"]["agrees"] = [len(both), len(high), fmtd(len(both) / len(high), 2)] == [30, 31, "0.97"]
    put("aq_p_high_given_hot", [len(both), len(hot), len(both) / len(hot)], "days, days, share", "the same, other way",
        brief=[30, 57, 0.53])
    N["aq_p_high_given_hot"]["agrees"] = [len(both), len(hot), fmtd(len(both) / len(hot), 2)] == [30, 57, "0.53"]
    put("aq_r_ozone_temp", corr([p[0] for p in pairs], [p[1] for p in pairs]), "", "r over 116 days", brief=0.70, digits=2)
    pw = [(x, w) for x, w in zip(oz, wind) if x is not None]
    put("aq_r_ozone_wind", corr([p[0] for p in pw], [p[1] for p in pw]), "", "r over 116 days", brief=-0.60, digits=2)
    ps = [(x, s) for x, s in zip(oz, sol) if x is not None and s is not None]
    put("aq_r_ozone_solar", corr([p[0] for p in ps], [p[1] for p in ps]), "", "r over the 111 days with both", digits=2,
        days=len(ps))
    cool = [x for x, t in pairs if t < 80]
    put("aq_hot_vs_rest", [len(hot), mean([p[0] for p in hot]), len(cool), mean(cool)], "days, ppb, days, ppb",
        "mean ozone on hot days with a value, and on the others", brief=[57, 62.4, 59, 22.6])
    N["aq_hot_vs_rest"]["agrees"] = [len(hot), fmtd(mean([p[0] for p in hot]), 1), len(cool), fmtd(mean(cool), 1)] == [57, "62.4", 59, "22.6"]
    put("aq_hot_vs_rest_medians", [median([p[0] for p in hot]), median(cool)], "ppb", "medians", brief=[63, 20], digits=0)


# ---------------------------------------------------------------- published

def other_published():
    atlas = "https://arxiv.org/abs/1911.04632"
    published("atlas_dq_certified", 95.6, "%", atlas,
              "\"ATLAS achieved a high data quality efficiency, with 95.6% of the recorded proton-proton collision data "
              "collected at sqrt(s)=13 TeV certified for physics analysis.\" (abstract, v2 of 3 Apr 2020; JINST 15 (2020) "
              "P04003, doi:10.1088/1748-0221/15/04/P04003)", brief=95.6)
    published("atlas_lumiblock_length", 60, "s", "https://arxiv.org/pdf/1911.04632v2",
              "\"An LB is a period of time during which instantaneous luminosity, detector and trigger configuration and "
              "data quality conditions are considered constant. In general one LB corresponds to a time period of 60 s, "
              "although LB duration is flexible ...\" (section 2)", brief="about one minute")
    N["atlas_lumiblock_length"]["agrees"] = True
    published("atlas_grl", "Good Runs List", "", "https://arxiv.org/pdf/1911.04632v2",
              "\"... Good Runs List (GRL), a set of XML files that contain the list of LBs that are certified for use in "
              "physics ...\"", brief="the list of good runs")
    N["atlas_grl"]["agrees"] = True
    put("cms_validated_runs_record", "UNVERIFIED", "", "opendata.cern.ch API search for CMS validated runs: HTTP 502, 504, "
        "504, 504 on four tries, 17 Dec 2026 00:13-00:15 UTC (and 504 on the brief's own try)",
        brief="a record number, verify at build")
    N["cms_validated_runs_record"]["agrees"] = None
    lap = "https://archive.org/download/philosophicaless00lapliala/philosophicaless00lapliala_djvu.txt"
    published("laplace_quote",
              "the theory of probabilities is at bottom only common sense reduced to calculus", "", lap,
              "\"It is seen in this essay that the theory of probabilities is at bottom only common sense reduced to "
              "calculus; it makes us appreciate with exactitude that which exact minds feel by a sort of instinct ...\" "
              "(A Philosophical Essay on Probabilities, tr. F. W. Truscott and F. L. Emory from the sixth French edition, "
              "Wiley 1902). French, Wikiquote: \"... la théorie des probabilités n'est, au fond, que le bon sens réduit "
              "au calcul\" (Essai philosophique sur les probabilités, 1814). Wikiquote lists \"at bottom nothing but "
              "common sense reduced to calculus\" only as \"Also reported as\" "
              "(https://en.wikiquote.org/wiki/Pierre-Simon_Laplace)",
              brief="The theory of probabilities is at bottom nothing but common sense reduced to calculus. (1814)")
    N["laplace_quote"]["agrees"] = False
    published("laplace_year", 1814, "", "https://en.wikiquote.org/wiki/Pierre-Simon_Laplace",
              "\"... also published separately as Essai philosophique sur les Probabilités (1814)\"", brief=1814)
    bick = "https://doi.org/10.1126/science.187.4175.398"
    published("bickel_pages", "Science 187 (4175), 398-404, 7 Feb 1975", "", "https://api.crossref.org/works/10.1126/science.187.4175.398",
              "Crossref: volume 187, issue 4175, page \"398-404\", published-print 1975-02-07 (R's documentation of "
              "UCBAdmissions prints 398-403)", brief="Science 187 (1975) 398-404")
    N["bickel_pages"]["agrees"] = True
    bq = ("\"Table 1 gives the data for all 12,763 applications to the 101 graduate departments and interdepartmental "
          "graduate majors to which application was made for fall 1973 (we shall refer to them all as departments). "
          "There were 8442 male applicants and 4321 female applicants. About 44 percent of the males and about 35 "
          "percent of the females were admitted.\" and \"Among the 101 departments we find 16 that either had no women "
          "applicants or denied admission to no applicants of either sex. Our computations ... will be based on the "
          "remaining 85.\" (Bickel, Hammel, O'Connell 1975, p. 398, read in the copy "
          "http://web.archive.org/web/20260216033142/https://homepage.stat.uiowa.edu/~mbognar/1030/Bickel-Berkeley.pdf)")
    published("bickel_campus_applicants", [8442, 4321], "applicants", bick, bq, brief=[8442, 4321])
    published("bickel_campus_admitted_pct", [44, 35], "% (\"about\")", bick, bq, brief=[44, 35])
    published("bickel_departments", [101, 85], "departments", bick, bq, brief="not said unless checked")
    N["bickel_departments"]["agrees"] = None
    published("ucb_six_largest", "six largest departments", "", SOURCES["ucb"]["page"],
              "R documentation: \"Aggregate data on applicants to graduate school at Berkeley for the six largest "
              "departments in 1973 classified by admission and sex.\" (the six-department table is not printed in the "
              "1975 paper's text)", brief="the six largest departments")
    N["ucb_six_largest"]["agrees"] = True
    gor = "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0090081"
    published("gorman_sampling", "both adults of each study nest, at the one-egg stage; sex from blood (molecular sexing)",
              "", gor, "\"When study nests were found at the one-egg stage, both adults were captured to obtain blood "
              "samples used for molecular sexing and SI analyses, and measurements of structural size and body mass.\" "
              "(Gorman, Williams, Fraser 2014, PLoS ONE 9(3): e90081, Methods)",
              brief="blood sample; both adults of each nest; egg stage")
    N["gorman_sampling"]["agrees"] = True
    put("units_rule_limits_source", "UNVERIFIED", "",
        "no published source for the four limits (bill length 25-70 mm, depth 10-25 mm, flipper 150-250 mm, mass "
        "2000-7000 g) was opened; they are a rule chosen before the count, to be sourced in the lecture notes",
        brief="verify against a source")
    N["units_rule_limits_source"]["agrees"] = None
    published("rdatasets_rownames", "rownames", "", SOURCES["ucb"]["url"], "header line of the download",
              brief="rownames (added by Rdatasets)")
    N["rdatasets_rownames"]["agrees"] = True
    published("aq_source_wording", "New York State Department of Conservation (ozone); National Weather Service (weather)",
              "", SOURCES["airquality"]["page"],
              "\"The data were obtained from the New York State Department of Conservation (ozone data) and the National "
              "Weather Service (meteorological data).\" Ozone: \"Mean ozone in parts per billion from 1300 to 1500 hours "
              "at Roosevelt Island\"; Temp: \"Maximum daily temperature in degrees Fahrenheit at LaGuardia Airport.\"",
              brief="ozone from the NY State Department of Conservation, weather from the National Weather Service")
    N["aq_source_wording"]["agrees"] = True


# ---------------------------------------------------------------- output

def dumps(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1) + "\n"


def write():
    OUT.mkdir(parents=True, exist_ok=True)
    about = {"week": "P8 · Describing Data and Probability", "script": "figures/src/data2027/p8_08_describing_data_and_probability.py",
             "data": {k: {kk: v[kk] for kk in ("url", "file", "sha256", "bytes", "rows", "columns", "licence", "page",
                                                "line_ends")} for k, v in SOURCES.items()},
             "read": READ}
    (OUT / "p8.json").write_text(dumps({"_about": about, **N}), encoding="utf-8")
    pen = {"source": SOURCES["penguins"]["url"], "sha256": SOURCES["penguins"]["sha256"],
           "body_mass_g": P["masses"], "bill_length_mm": P["bills"],
           "four_bills": [39.1, 39.5, 40.3, 36.7],
           "species_by_island": P["species_by_island"],
           "mass_by_island_species": P["mass_by_island_species"],
           "flipper_hist": {"start": 170, "width": 5, "counts": N["flipper_bins_counts"]["value"],
                            "by_species": {"order": ["Adelie", "Chinstrap", "Gentoo"], "counts": P["flipper_stacked"]}},
           "bill_hist": {"start": 32, "width": 2, "counts": N["bill_bins_counts"]["value"]},
           "one_bird": P["one_bird"], "scatter": P["scatter"]}
    (OUT / "p8_penguins.json").write_text(dumps(pen), encoding="utf-8")
    (OUT / "p8_tables.json").write_text(dumps(T), encoding="utf-8")
    for f in ("p8.json", "p8_penguins.json", "p8_tables.json"):
        size = (OUT / f).stat().st_size
        if size > 200_000:
            raise SystemExit(f"{f}: {size} bytes, over 200 kB")
    write_md()
    dis = [k for k, v in N.items() if v.get("agrees") is False]
    print(f"{len(N)} numbers; {len(dis)} disagree with the brief: {', '.join(dis)}")
    for k in dis:
        v = N[k]
        print(f"  {k}: {v.get('shown', v['value'])!r} vs brief {v['brief']!r}")


def cell(v):
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    s = s.replace("|", "\\|").replace("\n", " ")
    return s if len(s) < 400 else s[:397] + "..."


def write_md():
    DOC.parent.mkdir(parents=True, exist_ok=True)
    L = ["# P8 · Describing Data and Probability: the numbers", "",
         "Generated by `figures/src/data2027/p8_08_describing_data_and_probability.py` (run with",
         "`~/micromamba/envs/figures/bin/python -I`), from the files and sources read on " + READ + ".",
         "The same numbers, unrounded, are in `lectures/content/data2027/p8.json`; the demo data in",
         "`p8_penguins.json` and `p8_tables.json` beside it. `shown` = the value at the precision the brief prints;",
         "\"agrees\": yes / **NO** / – (nothing to compare).", "",
         "## Data sets", "",
         "| Name | Address | Licence (from the source's own page) | Size | Rows × columns | SHA-256 |",
         "|--|--|--|--|--|--|"]
    for k, s in SOURCES.items():
        L.append(f"| {s['file']} | {s['url']} | {cell(s['licence'])} | {s['bytes']} bytes, {s['line_ends']} | "
                 f"{s['rows']} × {s['columns']} | `{s['sha256']}` |")
    L += ["", "Cache: `~/claude_sessions/data-cache/course2027/p8/` (outside the repository).", "",
          "## Numbers computed from the files", "",
          "| Name | Value (shown) | Unit | How | Brief | Agrees |", "|--|--|--|--|--|--|"]
    pub = []
    for k, v in N.items():
        if "source" in v:
            pub.append(k)
            continue
        val = v.get("shown", v["value"])
        ag = v.get("agrees")
        ags = "–" if ag is None else ("yes" if ag else "**NO**")
        L.append(f"| `{k}` | {cell(val)} | {cell(v['unit'])} | {cell(v['how'])} | {cell(v.get('brief', '–'))} | {ags} |")
    L += ["", "## Published numbers (not computed from a file)", "",
          "| Name | Value | Unit | Source | Quoted line | Brief | Agrees |", "|--|--|--|--|--|--|--|"]
    for k in pub:
        v = N[k]
        ag = v.get("agrees")
        ags = "–" if ag is None else ("yes" if ag else "**NO**")
        L.append(f"| `{k}` | {cell(v['value'])} | {cell(v['unit'])} | {v['source']} | {cell(v['quote'])} | "
                 f"{cell(v.get('brief', '–'))} | {ags} |")
    L += ["", "## Disagrees with the brief", ""]
    dis = [k for k, v in N.items() if v.get("agrees") is False]
    for k in dis:
        v = N[k]
        L.append(f"- `{k}`: computed {cell(v.get('shown', v['value']))}; the brief says {cell(v['brief'])}. "
                 f"{NOTES.get(k, '')}")
    if not dis:
        L.append("Nothing.")
    L += ["", "## Unverified or open", ""]
    for k, v in N.items():
        if v.get("agrees") is None and "brief" in v:
            L.append(f"- `{k}`: {cell(v['value'])}; {cell(v['how'])}. {NOTES.get(k, '')}")
    L += ["", "## Notes", ""] + [f"- {x}" for x in EXTRA_NOTES]
    DOC.write_text("\n".join(L) + "\n", encoding="utf-8")


NOTES = {
    "laplace_quote": "The 1902 English translation (Truscott and Emory) reads \"at bottom only common sense reduced to "
                     "calculus\"; the brief's \"nothing but\" is a variant that Wikiquote lists as \"also reported as\". "
                     "Quote the 1902 wording and name the translation, or mark the line as a paraphrase.",
    "twentylooks_seeded_share": "The share depends on the generator: the component must implement mulberry32 with "
                                "seed 8, a fresh generator per k, k uniform draws per run, lit when u < 0.05.",
    "cms_validated_runs_record": "The CERN Open Data portal returned 502/504 on every try on 17 Dec 2026.",
    "units_rule_limits_source": "The limits are a rule, not a measurement; the brief asks for a source in the lecture "
                                "notes (7.5 item 7). Not found today.",
    "bickel_departments": "The paper: 101 departments (and interdepartmental majors), 85 analysed after removing 16.",
}

EXTRA_NOTES = [
    "The brief names the data script `figures/src/p08_data.py` writing `public/data/p08_*.json`; this task's script is "
    "`figures/src/data2027/p8_08_describing_data_and_probability.py` writing `lectures/content/data2027/p8*.json`. "
    "The demo data keys follow the brief: `body_mass_g`, `species_by_island`, `mass_by_island_species`.",
    "Slide 22: the draws use the demo's generator, mulberry32 with seed 8 (four uniforms per draw, each the bill at "
    "index floor(u × 342) of the list in file order), so the slide's demo (FourDraws) shows these numbers: 22.280 and "
    "29.707 mm² after 100 000 draws. Until 22 Dec 2026 they came from Python's `random.Random(8)` (22.296 and 29.728); "
    "the printed 22.3, 29.7 and 0.75 are the same.",
    "Slide 10's demo (FiveChecks): the five rules are run by this script on the table with one mistake planted, once "
    "per state (`p8_tables.json`, key `five_checks`); Units and Consistency count rows, so the eight cells written "
    "−999 in rows 4 and 272 count 2.",
    "Slide 44's demo (NaturalFrequencies): `false_alarm_rate` is written 0.004 (1 − 0.996 in binary is "
    "0.0040000000000000036); every count is rounded half away from zero on the number's 12 significant digits, as "
    "the kit's round() does.",
    "Slide 46: P(female) × P(Adelie) with the shown factors 0.495 × 0.438 = 0.2168, which shows as 0.217; unrounded "
    "it is 0.2172.",
    "Slide 57's note, 'within 22 g': the rounded Adelie means 3688 and 3710 g differ by 22 g; unrounded the "
    "difference is 21.3 g.",
    "Slide 51, TwentyLooks: 1000 seeded runs (mulberry32, seed 8) give shares 0.049, 0.487 and 0.616 at k = 1, 14, 20 "
    "against 0.05, 0.51 and 0.64 computed; 'about 0.64' in the brief is 0.616 with this seed.",
    "Slide 55: the weighted sum with rounded means is 15 020.2 mm against 15 021.3; both give 43.92.",
    "The slide numbers are those of the deck since the review of 22 December 2026 (the draws of four bills on slide 22, "
    "one bird drawn at random on 37, the product rule on 42, the split by species on 58).",
    "Israel (For the Curious 7): the counts as printed add to the table's totals and give Morris's printed rates "
    "(91.9 and 13.6 per 100 000 for 50 and over). His 'corrected' 2 170 563 would give 13.4 per 100 000 and a total of "
    "5 671 681, not 5 634 634; so the slide should show the counts as printed and say so in its source line.",
    "Berkeley: Rdatasets' copy of R's documentation gives the pages as 398–403; Crossref gives 398–404 (the brief's).",
    "Rapid test: the 53.0% sensitivity is the subgroup 'testing widely available to anyone on presentation'; the "
    "review's overall average is 55.0% (specificity 99.5%). The review itself gives PPV 40% at 0.5% prevalence for "
    "this subgroup.",
]


if __name__ == "__main__":
    sys.exit(main())
