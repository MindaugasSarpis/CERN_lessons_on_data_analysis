"""Week P7 (07-data-visualisation), 2027 edition: every number of the brief.

Brief: docs/superpowers/specs/2027-briefs/P7-07-data-visualisation.md.
Writes lectures/content/data2027/p7.json (name -> value, unit, how, and,
where the brief quotes the number, what the brief says and whether the two
agree) and the small tables the demos read (p07_*.json, same folder).

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p7_07_data_visualisation.py

The files are read from the cache ~/claude_sessions/data-cache/course2027/p7/
(fetched from their public addresses when missing) and checked against the
SHA-256 recorded below; a different file stops the script. NOAA's file grows:
a new download will not match, and every number of the record then has to be
re-derived on purpose, not silently.

Deterministic: no clock, no unseeded random numbers, keys sorted.
The script stops with exit code 1 when one of the numbers that the brief's
section 7.2 asks it to check differs from the brief (after writing its files).
"""

import csv
import datetime as dt
import hashlib
import io
import json
import math
import random
import statistics
import sys
import urllib.request
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "lectures" / "content" / "data2027"
CACHE = Path.home() / "claude_sessions" / "data-cache" / "course2027" / "p7"

SOURCES = {
    "ghcn": ("LH000026730.csv",
             "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv",
             "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071"),
    "faithful": ("faithful.csv",
                 "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv",
                 "5043db1e2c51c8e8fd67e0868c768ae589770cc76ad0ac0c5b7afd1fca31fc57"),
    "gapminder": ("gapminder.csv",
                  "https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv",
                  "787a909f89c853d2b6ea02106c4e0d8f3f7f0f992ba36149af41c6b31817e425"),
    "volcano": ("volcano.csv",
                "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/volcano.csv",
                "4f4ccd84f23d21a959b52161e9a57924862bb9ba6277ad52811f9383988dddb5"),
    "anscombe": ("anscombe.csv",
                 "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/anscombe.csv",
                 "02a87e7348a05d2fc235e79e6bd89a9e279110d9398e98e32975d82323eb535c"),
    "co2": ("co2_annmean_mlo.csv",
            "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv",
            "5df206a964928180284f38d0111f35899f016ee00b0a7d945a71659f663b5bdb"),
    "income": ("income_by_age.csv",
               "https://raw.githubusercontent.com/clauswilke/dviz.supp/master/data-raw/income_by_age/income_by_age.csv",
               "b37d50a167fe51dcde8da1043a564076e4f45c336d37eb479ca1edaa6c5507b5"),
}

NUMBERS = {}
FAILED = []          # the brief's 7.2 checks that disagree


def fetch(key):
    name, url, sha = SOURCES[key]
    path = CACHE / name
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "course-data-script/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    data = path.read_bytes()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        sys.exit(f"{name}: sha256 {got} differs from the recorded {sha}")
    return data


def rnd(x, nd):
    """Round half away from zero on the decimal value (as a person would);
    lists are rounded element by element, text and booleans pass through."""
    if isinstance(x, (list, tuple)):
        return [rnd(v, nd) for v in x]
    if isinstance(x, dict):
        return {k: rnd(v, nd) for k, v in x.items()}
    if x is None or isinstance(x, (str, bool)):
        return x
    if isinstance(x, int) and nd >= 0:
        return x
    q = Fraction(str(x)) if isinstance(x, float) else Fraction(x)
    s = 1 if q >= 0 else -1
    v = (abs(q) * 10 ** nd + Fraction(1, 2)).__floor__() / Fraction(10 ** nd)
    v = s * v
    return int(v) if nd <= 0 else float(v)


def put(name, value, unit, how, brief=None, nd=None, check=False, **extra):
    """Record a number. value: exact or full precision; shown: rounded to nd
    decimals (the brief's precision); brief: what the brief says."""
    entry = {"value": value, "unit": unit, "how": how}
    if nd is not None:
        if isinstance(value, list):
            entry["shown"] = rnd(value, nd)
        else:
            entry["shown"] = rnd(value, nd)
    if brief is not None:
        entry["brief"] = brief
        shown = entry.get("shown", value)
        entry["agrees"] = shown == brief
        if check:
            CHECKED.add(name)
            if not entry["agrees"]:
                FAILED.append(name)
    entry.update(extra)
    NUMBERS[name] = entry


def decimals(b):
    t = repr(b)
    return len(t.split(".")[1]) if "." in t and "e" not in t else 0


def match_brief(name):
    """Round each computed number to the decimals the brief writes it with."""
    e = NUMBERS[name]
    def walk(v, b):
        if isinstance(v, (list, tuple)):
            return [walk(x, y) for x, y in zip(v, b)]
        if isinstance(b, float):
            return rnd(v, decimals(b))
        return v
    e["shown"] = walk(e["value"], e["brief"])
    e["agrees"] = e["shown"] == e["brief"]
    if not e["agrees"] and name in CHECKED:
        FAILED.append(name)
    elif e["agrees"] and name in FAILED:
        FAILED.remove(name)


CHECKED = set()


def dump(name, obj):
    text = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    (OUT / name).write_text(text + "\n", encoding="utf-8")
    return len(text) + 1


# PaletteHeatmap: the four palettes, sampled from Matplotlib.
PALETTES = {"viridis": "viridis", "jet": "jet", "diverging": "RdBu_r", "greys": "gray"}


def palette_hex(name):
    import matplotlib as mpl
    cmap = mpl.colormaps[name].resampled(256)
    return "".join(mpl.colors.to_hex(cmap(i))[1:] for i in range(256))


def volcano_contours(z, spacing):
    """The lines of equal height every 10 m, each as two lists of metres:
    x along the rows of z, y along its columns. Longest line of a level first."""
    import contourpy
    zz = np.array(z, dtype=float)
    gen = contourpy.contour_generator(np.arange(zz.shape[0]) * spacing, np.arange(zz.shape[1]) * spacing, zz.T,
                                      name="serial", line_type="Separate")
    out = []
    for level in range(int(math.ceil(zz.min() / 10)) * 10, int(zz.max()) + 1, 10):
        lines = []
        for seg in gen.lines(level):
            pts = [[rnd(float(a), 1), rnd(float(b), 1)] for a, b in seg]
            pts = [q for k, q in enumerate(pts) if k == 0 or q != pts[k - 1]]
            if len(pts) > 1:
                lines.append({"x": [q[0] for q in pts], "y": [q[1] for q in pts]})
        lines.sort(key=lambda l: (-len(l["x"]), l["x"][0], l["y"][0]))
        out.append({"level": level, "lines": lines})
    return out


def pct_rule(sorted_vals, share):
    """The course's one percentile rule (P6, 5.5): share x N places along the
    sorted values; a whole number: halfway between that value and the next;
    otherwise the next value up. Returns (value, position as text)."""
    n = len(sorted_vals)
    pos = Fraction(share) * n
    if pos.denominator == 1:
        p = int(pos)
        return Fraction(sorted_vals[p - 1] + sorted_vals[p], 2), p
    p = math.ceil(pos)
    return Fraction(sorted_vals[p - 1]), p


def pearson(xs, ys):
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    x = x - x.mean()
    y = y - y.mean()
    return float((x @ y) / math.sqrt((x @ x) * (y @ y)))


def same_side(xs, ys):
    """Points on the same side of both means, on opposite sides, on a mean
    line; exact (fractions), so a value equal to its mean is seen as such."""
    x, y = [Fraction(str(v)) for v in xs], [Fraction(str(v)) for v in ys]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    p = [(a - mx) * (b - my) for a, b in zip(x, y)]
    return [sum(v > 0 for v in p), sum(v < 0 for v in p), sum(v == 0 for v in p)]


def C(k):
    """Tenths of a degree -> degrees, exact for printing."""
    return k / 10


# ---------------------------------------------------------------------------
# The Vilnius record
# ---------------------------------------------------------------------------

def read_record():
    raw = fetch("ghcn")
    text = raw.decode("utf-8")
    lines = text.splitlines()
    rows = list(csv.DictReader(io.StringIO(text)))
    return raw, lines, rows


def field(row, col):
    """(value as int, quality flag) or None when the field is empty."""
    s = row[col].strip()
    if not s:
        return None
    attrs = row[col + "_ATTRIBUTES"].split(",")
    return int(s), attrs[1] if len(attrs) > 1 else ""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    raw, lines, rows = read_record()
    header = next(csv.reader([lines[0]]))
    by_date = {dt.date.fromisoformat(r["DATE"]): r for r in rows}
    dates = sorted(by_date)

    put("record_bytes", len(raw), "bytes", "size of LH000026730.csv as downloaded", brief=6119696)
    put("record_rows", len(rows), "rows", "data rows of the CSV (header not counted)", brief=51041)
    put("record_columns", len(header), "columns", "fields of the header line", brief=16)
    put("record_first_date", dates[0].isoformat(), "date", "first DATE", brief="1881-01-01")
    put("record_last_date", dates[-1].isoformat(), "date", "last DATE", brief="2025-08-24")
    put("record_station", [rows[0]["LATITUDE"], rows[0]["LONGITUDE"], rows[0]["ELEVATION"], rows[0]["NAME"]],
        "deg, deg, m, name", "LATITUDE, LONGITUDE, ELEVATION, NAME of the first row",
        brief=["54.6331", "25.1", "156.0", "VILNIUS, LH"])

    tmax_any = {}      # date -> (tenths, flag)
    source_letters = Counter()
    for d in dates:
        f = field(by_date[d], "TMAX")
        if f:
            tmax_any[d] = f
            source_letters[by_date[d]["TMAX_ATTRIBUTES"].split(",")[2]] += 1
    tmax = {d: v for d, (v, q) in tmax_any.items() if not q}          # unflagged
    flagged = {d: (v, q) for d, (v, q) in tmax_any.items() if q}
    put("tmax_rows", len(tmax_any), "values", "rows whose TMAX field is not empty", brief=42719, check=True)
    put("tmax_first_date", min(tmax_any).isoformat(), "date", "first date with a TMAX", brief="1900-01-01")
    put("tmax_source_r", source_letters["r"], "values", "third field of TMAX_ATTRIBUTES = r", brief=26989)
    put("tmax_source_E", source_letters["E"], "values", "third field of TMAX_ATTRIBUTES = E", brief=11675)
    put("tmax_source_S", source_letters["S"], "values", "third field of TMAX_ATTRIBUTES = S", brief=4055)
    put("tmax_source_other", sum(v for k, v in source_letters.items() if k not in "rES"), "values",
        "any other source letter", brief=0)
    put("tmax_empty_rows", len(rows) - len(tmax_any), "rows", "rows whose TMAX field is empty", brief=8322)
    years_without = [y for y in range(1881, 2026) if not any(d.year == y for d in tmax_any)]
    put("tmax_years_without", years_without, "years", "years 1881-2025 with no TMAX at all",
        brief=list(range(1881, 1900)) + [1916, 1917])
    qf = Counter(q for v, q in flagged.values())
    put("tmax_flagged", len(flagged), "values", "TMAX with a letter in the 2nd field of TMAX_ATTRIBUTES",
        brief=280, check=True)
    for letter, b in [("I", 210), ("D", 62), ("N", 6), ("X", 2)]:
        put(f"tmax_flag_{letter}", qf[letter], "values", f"quality flag {letter}", brief=b, check=(letter == "D"))
    put("tmax_flag_other", sum(v for k, v in qf.items() if k not in "IDNX"), "values", "other flags", brief=0)
    d_years = sorted({d.year for d, (v, q) in flagged.items() if q == "D"})
    put("tmax_flag_D_years", d_years, "years", "years of the D-flagged values", brief=[1914], check=True)
    put("tmax_unflagged", len(tmax), "values", "TMAX present and unflagged", brief=42439, check=True)
    xs = sorted((d, v) for d, (v, q) in flagged.items() if q == "X")
    put("tmax_X_values", [[d.isoformat(), C(v)] for d, v in xs], "date, degC", "the two X-flagged values",
        brief=[["1904-07-10", 168.0], ["1911-08-27", 198.0]])
    put("tmax_flagged_range", [C(min(v for v, q in flagged.values())), C(max(v for v, q in flagged.values()))],
        "degC", "lowest and highest flagged value", brief=[-22.6, 198.0])
    v1959 = [l for l in lines if '"1959-07-13"' in l][0]
    put("row_verbatim_1959_07_13", v1959, "text", "the line of 13 July 1959, verbatim",
        brief='"LH000026730","1959-07-13","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,"  354",",,r","  223",",,r","  292",",,r"')

    # --- the 42 439 unflagged values --------------------------------------
    vals = [tmax[d] for d in sorted(tmax)]            # file order
    srt = sorted(vals)
    n = len(vals)
    mean = Fraction(sum(vals), 10 * n)
    put("mean", float(mean), "degC", "sum of the 42 439 values / 42 439", brief=10.44, nd=2)
    put("mean_slide", float(mean), "degC", "the same, one decimal", brief=10.4, nd=1)
    for share, label, b, bpos in [(Fraction(1, 2), "median", 10.5, 21220),
                                  (Fraction(1, 4), "q1", 1.7, 10610),
                                  (Fraction(3, 4), "q3", 19.4, 31830)]:
        v, p = pct_rule(srt, share)
        put(f"{label}", float(v) / 10, "degC", f"course rule: {share} x 42 439 = {float(share * n)} places",
            brief=b, nd=1)
        put(f"{label}_position", p, "place", "the place taken by the course rule", brief=bpos)
    q1, _ = pct_rule(srt, Fraction(1, 4))
    q3, _ = pct_rule(srt, Fraction(3, 4))
    sq = [statistics.quantiles([x / 10 for x in vals], n=4, method=m) for m in ("exclusive", "inclusive")]
    put("quartiles_statistics_module", [[round(x, 4) for x in s] for s in sq], "degC",
        "statistics.quantiles(n=4), methods exclusive and inclusive", brief=[[1.7, 10.5, 19.4], [1.7, 10.5, 19.4]])
    iqr = (q3 - q1) / 10
    put("box_length", float(iqr), "degC", "Q3 - Q1", brief=17.7, nd=1)
    lo_lim, hi_lim = q1 / 10 - Fraction(3, 2) * iqr, q3 / 10 + Fraction(3, 2) * iqr
    put("box_limits", [float(lo_lim), float(hi_lim)], "degC", "Q1 - 1.5 box lengths, Q3 + 1.5 box lengths",
        brief=[-24.85, 45.95], nd=2, check=True)
    inside = [x for x in srt if lo_lim <= Fraction(x, 10) <= hi_lim]
    put("box_whiskers", [C(inside[0]), C(inside[-1])], "degC", "last values inside the limits",
        brief=[-24.8, 35.4], check=True)
    beyond = sorted((C(x) for x in srt if Fraction(x, 10) < lo_lim), reverse=True)
    put("box_beyond_lower", beyond, "degC", "values below the lower limit", brief=[-24.9, -25.0, -27.0], check=True)
    put("box_beyond_upper", [C(x) for x in srt if Fraction(x, 10) > hi_lim], "degC", "values above the upper limit",
        brief=[])
    dmin = min(tmax, key=lambda d: (tmax[d], d))
    dmax = max(tmax, key=lambda d: (tmax[d], d))
    put("lowest", [C(tmax[dmin]), dmin.isoformat()], "degC, date", "lowest unflagged value and its date",
        brief=[-27.0, "1956-01-31"])
    put("highest", [C(tmax[dmax]), dmax.isoformat()], "degC, date", "highest unflagged value and its date",
        brief=[35.4, "1959-07-13"])
    put("distinct_values", len(set(vals)), "values", "different values among the 42 439", brief=566)

    # bins of 1 degC, an edge value to the bin on its right: bin = floor(k/10)
    b1 = Counter(k // 10 for k in vals)
    edges1 = list(range(-27, 36))
    counts1 = [b1[e] for e in edges1]
    put("bins1_count", len(edges1), "bins", "bins of 1 degC from -27 to 36", brief=63)
    put("bins1_with_days", sum(1 for c in counts1 if c), "bins", "bins that hold a day", brief=62)
    put("bins1_empty", [[e, e + 1] for e, c in zip(edges1, counts1) if not c], "degC", "the empty bin",
        brief=[[-26, -25]])
    put("bins1_counts", counts1, "days", "days per bin of 1 degC from -27 (left edge) to 35",
        brief=[1, 0, 5, 3, 7, 2, 11, 18, 21, 30, 39, 54, 80, 95, 122, 138, 177, 233, 316, 340, 435, 519, 637,
               710, 866, 971, 1242, 1857, 2016, 1711, 1501, 1244, 1133, 1021, 1048, 1035, 1008, 997, 961, 997,
               1046, 1137, 1207, 1346, 1377, 1446, 1413, 1490, 1462, 1334, 1140, 1080, 924, 720, 596, 418, 306,
               176, 112, 56, 37, 14, 1], check=True)
    put("bin_1_2", b1[1], "days", "bin 1-2 degC", brief=2016, check=True)
    put("bin_10_11", b1[10], "days", "bin 10-11 degC (the mean's bin)", brief=997, check=True)
    put("bin_11_12", b1[11], "days", "bin 11-12 degC, the lowest of the dip", brief=961)
    put("bin_20_21", b1[20], "days", "bin 20-21 degC", brief=1490, check=True)
    put("bin_21_22", b1[21], "days", "bin 21-22 degC", brief=1462)
    put("bins_20_22_sum", b1[20] + b1[21], "days", "1490 + 1462 (Quick check, slide 11)", brief=2952)
    put("bin_minus1_0", b1[-1], "days", "bin -1 to 0 degC", brief=1242)
    put("bin_0_1", b1[0], "days", "bin 0-1 degC", brief=1857)
    put("bin_35_36", b1[35], "days", "bin 35-36 degC (slide 30)", brief=1)
    put("bin_34_35", b1[34], "days", "bin 34-35 degC (slide 30)", brief=14)
    put("bin_31_32", b1[31], "days", "bin 31-32 degC (slide 30)", brief=112)
    dip = min(range(2, 20), key=lambda e: b1[e])
    put("dip_lowest_bin", [dip, dip + 1, b1[dip]], "degC, degC, days", "lowest bin between the two peaks",
        brief=[11, 12, 961])

    cold = [d for d in tmax if tmax[d] // 10 == 1]
    warm = [d for d in tmax if tmax[d] // 10 == 20]
    cold_w = sum(1 for d in cold if d.month in (11, 12, 1, 2, 3))
    warm_s = sum(1 for d in warm if d.month in (5, 6, 7, 8, 9))
    put("cold_peak_nov_mar", cold_w, "days", "of the days at 1-2 degC, those of November to March", brief=1889)
    put("cold_peak_nov_mar_pct", 100 * cold_w / len(cold), "%", "1889 / 2016", brief=94, nd=0)
    put("warm_peak_may_sep", warm_s, "days", "of the days at 20-21 degC, those of May to September", brief=1369)
    put("warm_peak_may_sep_pct", 100 * warm_s / len(warm), "%", "1369 / 1490", brief=92, nd=0)

    def bins(width_tenths, start_tenths):
        c = Counter((k - start_tenths) // width_tenths for k in vals)
        return c
    c10 = bins(100, -300)
    put("bins10_counts", [c10[i] for i in range(7)], "days", "bins of 10 degC from -30 to 40",
        brief=[29, 774, 6269, 13574, 11927, 9470, 396])
    c5 = bins(50, 0)
    put("bins5_0_25", [c5[i] for i in range(5)], "days", "bins of 5 degC: 0-5, 5-10, 10-15, 15-20, 20-25",
        brief=[8329, 5245, 5138, 6789, 6506])
    c2 = bins(20, 0)
    put("bin2_0_2", c2[0], "days", "bin 0-2 degC", brief=3873)
    put("bin2_20_22", c2[10], "days", "bin 20-22 degC", brief=2952)
    put("bins2_tallest", [2 * max(c2, key=lambda i: (c2[i], -i)), max(c2.values())], "degC, days",
        "tallest bin of 2 degC (left edge, days)", brief=[0, 3873])

    tenths_0_2 = sorted({k for k in vals if 0 <= k <= 20})
    put("tenths_0_to_2_present", len(tenths_0_2), "values", "different tenths between 0.0 and 2.0 that occur",
        brief=21)
    h = Counter((10 * k) // 5 for k in vals if 0 <= k < 205)   # hundredths, bins of 0.05 degC
    put("bins005_0_205", [41, sum(1 for i in range(41) if not h[i])], "bins, empty bins",
        "41 bins of 0.05 degC from 0.00 to 2.05, how many hold no value", brief=[41, 20])
    # the bins the bin-width demo counts at 0.05 degC: centred on the tenths, from the lowest value to the highest
    n005 = 2 * (max(vals) - min(vals)) + 1
    put("bins005_all", [n005, len(set(vals)), n005 - len(set(vals))], "bins, bins with days, empty bins",
        "bins of 0.05 degC centred on the tenths from -27.0 to 35.4 degC: all, those that hold a value, those that hold none")
    even = lambda ks: sum(1 for k in ks if k % 2 == 0) / len(ks)
    put("even_tenth_share_all", 100 * even(vals), "%", "values ending in an even tenth", brief=58, nd=0)
    v1900_20 = [tmax[d] for d in tmax if 1900 <= d.year <= 1920]
    put("even_tenth_share_1900_1920", 100 * even(v1900_20), "%", "the same, 1900-1920", brief=90, nd=0)
    v1905_10 = [tmax[d] for d in tmax if 1905 <= d.year <= 1910]
    put("even_tenth_share_1905_1910", 100 * even(v1905_10), "%", "the same, 1905-1910", brief=100, nd=0)
    per_year_even = {y: even([tmax[d] for d in tmax if d.year == y])
                     for y in sorted({d.year for d in tmax})}
    put("even_tenth_share_1900", per_year_even[1900], "share", "share of even tenths in 1900", brief=0.66, nd=2)
    put("even_tenth_share_1905_1910_by_year", [per_year_even[y] for y in range(1905, 1911)], "share",
        "each year 1905-1910", brief=[1.0] * 6, nd=2)
    after = [per_year_even[y] for y in per_year_even if y >= 1918]
    put("even_tenth_share_from_1918", [min(after), sum(after) / len(after), max(after)], "share",
        "min, mean, max of the yearly shares from 1918", brief=None, nd=2,
        note="the brief says 'about 0.5 from 1918'")

    bands = [sum(1 for k in vals if k < 0), sum(1 for k in vals if 0 <= k < 100),
             sum(1 for k in vals if 100 <= k < 200), sum(1 for k in vals if k >= 200)]
    put("bands4", bands, "days", "below 0, 0-10, 10-20, 20 and above (degC)",
        brief=[7072, 13574, 11927, 9866])
    put("bands4_pct", [100 * b / n for b in bands], "%", "the same / 42 439", brief=[16.7, 32.0, 28.1, 23.2],
        nd=1)
    put("days_30_or_more", sum(1 for k in vals if k >= 300), "days", "maxima of 30 degC or more", brief=396)
    put("days_below_minus20", sum(1 for k in vals if k < -200), "days", "maxima below -20 degC", brief=29)

    # --- the machine's histogram: NumPy's default ten bins ------------------
    all_c = np.array([v for d, (v, q) in sorted(tmax_any.items())], dtype=float) / 10
    cnt, edg = np.histogram(all_c, bins=10)
    put("default10_all_counts", cnt.tolist(), "values", "numpy.histogram(all 42 719 values, bins=10)",
        brief=[3078, 26856, 12783, 0, 0, 0, 0, 0, 1, 1])
    put("default10_all_range", [float(edg[0]), float(edg[-1]), float(edg[1] - edg[0])], "degC",
        "lowest edge, highest edge, width", brief=[-27.0, 198.0, 22.5], nd=2)
    put("default10_all_first_three", int(cnt[:3].sum()), "values", "the three full bars together", brief=42717)
    # the design's numbers count an edge value into the bin on its left
    right_closed = [int(((all_c > a) & (all_c <= b)).sum()) for a, b in zip(edg[:-1], edg[1:])]
    right_closed[0] += int((all_c == edg[0]).sum())
    put("default10_all_counts_edge_left", right_closed, "values",
        "the same bins, an edge value counted into the bin on its LEFT (the design's 3142, 26 963, 12 612)",
        brief=[3142, 26963, 12612, 0, 0, 0, 0, 0, 1, 1])
    put("edge_values", [int((all_c == edg[1]).sum()), int((all_c == edg[2]).sum())], "values",
        f"values exactly at {edg[1]} and {edg[2]} degC", brief=[64, 171])
    un_c = np.array(vals, dtype=float) / 10
    cnt2, edg2 = np.histogram(un_c, bins=10)
    put("default10_unflagged_counts", cnt2.tolist(), "values", "numpy.histogram(42 439 unflagged, bins=10)",
        brief=[23, 205, 1067, 3564, 9701, 6591, 6838, 8870, 4945, 635])
    put("default10_unflagged_width", float(edg2[1] - edg2[0]), "degC", "(35.4 - (-27.0)) / 10", brief=6.24, nd=2)

    # --- July 2025 ----------------------------------------------------------
    july = [dt.date(2025, 7, i) for i in range(1, 32)]
    jv = [tmax.get(d) for d in july]
    put("july2025_measured", sum(1 for v in jv if v is not None), "days", "July 2025 with an unflagged TMAX",
        brief=26)
    put("july2025_blank_days", [d.day for d, v in zip(july, jv) if v is None], "day of July", "days with no value",
        brief=[3, 9, 10, 14, 30])
    jvals = [C(v) for v in jv if v is not None]
    put("july2025_values", jvals, "degC", "the 26 values in date order",
        brief=[21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3, 23.3, 26.4, 25.8, 24.9,
               25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5, 23.0, 17.0])
    put("july2025_sum", sum(v for v in jv if v is not None) / 10, "degC", "sum of the 26 values", brief=642.8, nd=1)
    t1 = Counter(v // 10 for v in jv if v is not None)
    put("july2025_tally_1c", [[k, t1[k]] for k in sorted(t1)], "left edge degC, days", "bins of 1 degC",
        brief=[[17, 1], [20, 1], [21, 2], [22, 2], [23, 2], [24, 4], [25, 6], [26, 3], [27, 3], [28, 2]])
    t2 = Counter((v // 20) * 2 for v in jv if v is not None)
    put("july2025_tally_2c", [[k, t2[k]] for k in sorted(t2)], "left edge degC, days", "bins of 2 degC (slide 9 Do)",
        brief=[[16, 1], [20, 3], [22, 4], [24, 10], [26, 6], [28, 2]])
    js = sorted(v for v in jv if v is not None)
    jq = {k: pct_rule(js, Fraction(*f)) for k, f in (("median", (1, 2)), ("q1", (1, 4)), ("q3", (3, 4)))}
    put("july2025_sorted", [C(v) for v in js], "degC", "the 26 values sorted")
    put("july2025_mean", sum(js) / 260, "degC", "642.8 / 26", nd=1)
    put("july2025_places", [26 / 2, 26 / 4, 26 * 3 / 4], "places", "0.5, 0.25 and 0.75 x 26")
    put("july2025_median", float(jq["median"][0]) / 10, "degC", "13 places, a whole number: halfway between the "
        "13th and the 14th value, (25.3 + 25.4) / 2", nd=2)
    put("july2025_quartiles", [float(jq["q1"][0]) / 10, float(jq["q3"][0]) / 10], "degC",
        "6.5 places: the 7th value; 19.5 places: the 20th", nd=1)
    put("july2025_quartile_places", [jq["q1"][1], jq["q3"][1]], "place", "the places taken by the course rule")
    jl = (jq["q3"][0] - jq["q1"][0]) / 10
    jlim = [jq["q1"][0] / 10 - Fraction(3, 2) * jl, jq["q3"][0] / 10 + Fraction(3, 2) * jl]
    jin = [v for v in js if jlim[0] <= Fraction(v, 10) <= jlim[1]]
    put("july2025_box", {"length": float(jl), "reach": float(Fraction(3, 2) * jl), "limits": [float(v) for v in jlim],
                         "whiskers": [C(jin[0]), C(jin[-1])],
                         "beyond": [[C(v), d.isoformat()] for d, v in zip(july, jv)
                                    if v is not None and v not in jin]}, "degC",
        "box length Q3 - Q1; 1.5 box lengths; the limits; the last values inside them; the values beyond")
    put("july2025_empty_bins_17_29", [k for k in range(17, 29) if not t1[k]], "left edge degC",
        "empty bins between 17 and 29 degC", brief=[18, 19])
    put("july2025_first_three", jvals[:3], "degC", "first three values (slide 7)", brief=[21.8, 27.3, 22.9])
    put("july2025_rows", [31, 26, 5], "rows", "rows read, values placed, rows without a value", brief=[31, 26, 5])
    dump("p07_july2025.json", {"about": "Daily maximum temperature, Vilnius, July 2025, degC; null = empty field. "
                               "NOAA NCEI GHCN-Daily LH000026730.",
                               "rows": [{"date": d.isoformat(), "tmax": None if v is None else C(v)}
                                        for d, v in zip(july, jv)]})

    # --- years, measured days ------------------------------------------------
    per_year = defaultdict(list)
    for d in sorted(tmax):
        per_year[d.year].append(tmax[d])
    complete = [y for y in sorted(per_year) if len(per_year[y]) >= 360]
    ymean = {y: sum(per_year[y]) / len(per_year[y]) / 10 for y in per_year}
    put("complete_years", [len(complete), complete[0], complete[-1]], "years, first, last",
        "years with 360 or more unflagged values", brief=[86, 1918, 2009])
    cm = {y: ymean[y] for y in complete}
    ylo, yhi = min(cm, key=cm.get), max(cm, key=cm.get)
    put("complete_years_coldest", [ylo, cm[ylo]], "year, degC", "lowest yearly mean", brief=[1980, 8.0], nd=1)
    put("complete_years_warmest", [yhi, cm[yhi]], "year, degC", "highest yearly mean", brief=[1934, 12.5], nd=1)
    put("complete_years_mean", sum(cm.values()) / len(cm), "degC", "mean of the 86 yearly means", brief=10.3, nd=1)
    y0309 = list(range(2003, 2010))
    put("yearly_mean_2003_2009", [ymean[y] for y in y0309], "degC", "yearly means",
        brief=[10.7, 10.6, 11.0, 11.3, 11.8, 11.7, 10.8], nd=1)

    def count_year(y, pred):
        return sum(1 for k in per_year[y] if pred(k))
    put("ice_days_2003_2009", [count_year(y, lambda k: k < 0) for y in y0309], "days", "maximum below 0 degC",
        brief=[58, 56, 65, 64, 46, 28, 53])
    put("days_20_2003_2009", [count_year(y, lambda k: k >= 200) for y in y0309], "days", "maximum 20 degC or more",
        brief=[85, 77, 96, 97, 96, 90, 93])
    dump("p07_warm_days.json", {"about": "Days of a year with a daily maximum of 20 degC or more, Vilnius, 2005-2009. "
                                         "NOAA NCEI GHCN-Daily LH000026730.",
                                "labels": [str(y) for y in range(2005, 2010)],
                                "values": [count_year(y, lambda k: k >= 200) for y in range(2005, 2010)]})
    put("days_25_2003_2009", [count_year(y, lambda k: k >= 250) for y in y0309], "days", "maximum 25 degC or more",
        brief=[32, 20, 32, 36, 40, 24, 19])
    put("unflagged_2007", [len(per_year[2007]), sum(1 for d in flagged if d.year == 2007)], "days, flagged",
        "2007: unflagged days, flagged values", brief=[363, 2])
    yrs = list(range(2010, 2026))
    put("measured_days_2010_2025", [len(per_year[y]) for y in yrs], "days", "unflagged values per year",
        brief=[241, 266, 242, 238, 247, 239, 260, 273, 285, 300, 304, 291, 191, 215, 277, 186])
    put("measured_days_2010_2024_range", [min(len(per_year[y]) for y in yrs[:-1]),
                                          max(len(per_year[y]) for y in yrs[:-1])], "days",
        "fewest and most, 2010-2024", brief=[191, 304])
    missing = [(dt.date(y, 12, 31) - dt.date(y, 1, 1)).days + 1 - len(per_year[y]) for y in yrs[:-1]]
    put("days_without_tmax_2010_2024", [min(missing), max(missing)], "days",
        "days of the year without an unflagged value, fewest and most, 2010-2024", brief=[62, 174])
    put("days_2025_to_aug24", (dt.date(2025, 8, 24) - dt.date(2025, 1, 1)).days + 1, "days",
        "1 January to 24 August 2025", brief=236)
    put("ice_2015", [count_year(2015, lambda k: k < 0), len(per_year[2015]),
                     sum(1 for d in tmax if d.year == 2015 and d.month in (1, 2, 12))], "days",
        "2015: ice days, measured days, measured in Jan+Feb+Dec (of 90)", brief=[8, 239, 41])
    gap = [d for d in (dt.date(2022, 8, 29) + dt.timedelta(i) for i in range(40))]
    run_missing = [d for d in gap if d not in tmax]
    put("gap_2022", [run_missing[0].isoformat(), run_missing[-1].isoformat(), len(run_missing)], "dates, days",
        "the run of days without a value after 29 August 2022",
        brief=["2022-08-30", "2022-10-04", 36])
    put("gap_2022_edges", [C(tmax[dt.date(2022, 8, 29)]), C(tmax[dt.date(2022, 10, 5)])], "degC",
        "29 August and 5 October 2022", brief=[28.1, 14.2])
    a, b = dt.date(2022, 8, 29), dt.date(2022, 10, 5)
    t15 = tmax[a] / 10 + (tmax[b] - tmax[a]) / 10 * (dt.date(2022, 9, 15) - a).days / (b - a).days
    put("gap_2022_line_at_sep15", t15, "degC", "the straight line from 29 Aug (28.1) to 5 Oct (14.2) read at "
        "15 September 2022", brief=22, nd=0, note="the note of slide 59 says 'about 22 degC'")
    put("tmax_highest_raw", max(v for v, q in tmax_any.values()), "tenths of degC",
        "the largest raw TMAX (the machine's axis 'left in tenths' runs to it)", brief=1980)
    put("measured_days_2022_jun_oct", [sum(1 for d in tmax if d.year == 2022 and d.month == m) for m in range(6, 11)],
        "days", "unflagged values per month, June to October 2022 (seminar gaps.py)",
        brief=None, note="the seminar quotes July 9, August 7, September 0")
    put("measured_days_2022_jul_sep", [sum(1 for d in tmax if d.year == 2022 and d.month == m) for m in (7, 8, 9)],
        "days", "July, August, September 2022", brief=[9, 7, 0])

    def month_mean(y, m):
        v = [tmax[d] for d in tmax if d.year == y and d.month == m]
        return sum(v) / len(v) / 10, len(v)
    jm = [month_mean(y, 7) for y in range(2005, 2010)]
    put("july_means_2005_2009", [m for m, k in jm], "degC", "July mean of the daily maximum",
        brief=[24.9, 27.1, 21.6, 22.7, 23.2], nd=1)
    put("july_days_2005_2009", [k for m, k in jm], "days", "July days measured", brief=[31] * 5)
    j06, j07 = jm[1][0], jm[2][0]
    put("july_2006_2007_kelvin", [j06 + 273.15, j07 + 273.15], "K", "degC + 273.15", brief=[300.2, 294.8], nd=1)
    put("july_ratio_celsius", rnd(j06, 1) / rnd(j07, 1), "ratio", "27.1 / 21.6", brief=1.25, nd=2)
    put("july_ratio_kelvin", (j06 + 273.15) / (j07 + 273.15), "ratio", "300.2 / 294.8", brief=1.02, nd=2)
    put("july_2006_2007_two_decimals", [j06, j07], "degC", "the two July means", brief=[27.08, 21.61], nd=2)

    mon = defaultdict(list)
    for d in tmax:
        mon[d.month].append(tmax[d])
    put("monthly_means", [sum(mon[m]) / len(mon[m]) / 10 for m in range(1, 13)], "degC",
        "mean of all unflagged values of each month", brief=[-2.8, -1.6, 3.2, 11.0, 17.9, 21.2, 22.9, 22.0,
                                                              17.1, 10.2, 3.4, -0.7], nd=1)
    put("monthly_days", [len(mon[m]) for m in range(1, 13)], "days", "values per month",
        brief=[3560, 3346, 3701, 3601, 3720, 3580, 3643, 3594, 3352, 3558, 3358, 3426])
    for y, b in [(1956, [-1.8, -9.1, 1.7, 7.1, 17.85, 24.9, 21.5, 19.8, 16.5, 10.0, -0.3, 0.0]),
                 (2008, [0.2, 3.2, 5.1, 13.9, 16.6, 21.5, 22.75, 22.9, 16.0, 11.8, 4.6, 1.3])]:
        mm = [month_mean(y, m) for m in range(1, 13)]
        full = [(dt.date(y + (m == 12), m % 12 + 1, 1) - dt.date(y, m, 1)).days for m in range(1, 13)]
        put(f"monthly_means_{y}", [a for a, k in mm], "degC",
            f"monthly means of {y}, each to the decimals the brief uses", brief=b, nd=2, check=True)
        match_brief(f"monthly_means_{y}")
        put(f"monthly_means_{y}_exact", [f"{sum(tmax[d] for d in tmax if d.year == y and d.month == m)}/"
                                         f"{10 * k}" for m, (a, k) in zip(range(1, 13), mm)], "degC (fraction)",
            f"the monthly means of {y} as exact fractions (sum of tenths / (10 x days))")
        put(f"monthly_complete_{y}", all(k == f for (a, k), f in zip(mm, full)), "bool",
            f"every month of {y} has a value on every day", brief=True)

    def pairs(fn):
        out = []
        for d in sorted(tmax):
            o = fn(d)
            if o is not None:
                out.append((tmax[d], o))
        return out

    def other(d, col):
        r = by_date.get(d)
        if r is None:
            return None
        f = field(r, col)
        if not f or f[1]:
            return None
        return f[0]
    pr = pairs(lambda d: tmax.get(d - dt.timedelta(1)))
    put("r_max_prevday", [pearson(*zip(*pr)), len(pr)], "r, days",
        "maximum against the unflagged maximum of the day before", brief=[0.96, 41246], nd=2)
    pr2 = pairs(lambda d: other(d, "TMIN"))
    put("r_max_min", [pearson(*zip(*pr2)), len(pr2)], "r, days", "maximum against the unflagged minimum",
        brief=[0.92, 38901], nd=2)
    pr3 = pairs(lambda d: other(d, "PRCP"))
    put("r_max_prcp", [pearson(*zip(*pr3)), len(pr3)], "r, days", "maximum against the unflagged precipitation",
        brief=[0.10, 36578], nd=2)
    sn = [(other(d, "SNWD"), tmax[d]) for d in sorted(tmax) if d.month in (12, 1, 2) and other(d, "SNWD") is not None]
    put("r_snow_max_djf", [pearson(*zip(*sn)), len(sn)], "r, days",
        "snow depth against the maximum, December to February, unflagged both", brief=[-0.26, 2399], nd=2)

    put("density_1_2", b1[1] / n, "per degC", "2016 / 42 439 / 1 degC", brief=0.0475, nd=4, check=True)
    put("share_0_2", c2[0] / n, "share", "3873 / 42 439", brief=0.0913, nd=4)
    put("density_0_2", c2[0] / n / 2, "per degC", "3873 / 42 439 / 2 degC", brief=0.0456, nd=4, check=True)
    put("share_0_5", c5[0] / n, "share", "8329 / 42 439", brief=0.196, nd=3)
    put("density_0_5", c5[0] / n / 5, "per degC", "8329 / 42 439 / 5 degC", brief=0.039, nd=3, check=True)
    put("density_area_check", [sum(c / n for c in counts1), sum(c2[i] / n for i in c2)], "1",
        "width x height of all bars added up, bins of 1 and 2 degC", brief=[1.0, 1.0], nd=6)

    ice = [count_year(y, lambda k: k < 0) for y in range(2003, 2026)]
    put("ice_days_2003_2025", ice, "days", "unflagged maxima below 0 degC per year",
        brief=[58, 56, 65, 64, 46, 28, 53, 44, 27, 36, 39, 30, 8, 12, 17, 50, 21, 9, 38, 21, 9, 13, 17], check=True)
    put("measured_days_2003_2025", [len(per_year[y]) for y in range(2003, 2026)], "days",
        "unflagged values per year (for the hollow bars)")

    # runs of consecutive measured days
    runs = []
    cur = 1
    ds = sorted(tmax)
    for a, b in zip(ds, ds[1:]):
        if (b - a).days == 1:
            cur += 1
        else:
            runs.append(cur)
            cur = 1
    runs.append(cur)
    put("runs", [len(runs), sum(1 for r in runs if r == 1), max(runs)], "runs, single-day runs, longest (days)",
        "runs of consecutive days with an unflagged value", brief=[1193, 348, 11399])

    # --- the sample of 1500 days ---------------------------------------------
    rng = np.random.default_rng(7)
    picks = [rng.choice(n, 1500, replace=False) for _ in range(200)]
    vdates = sorted(tmax)
    varr = np.array(vals)
    draws = []
    for p in picks:
        c = Counter(int(k) // 10 for k in varr[p])
        draws.append([c[e] for e in edges1])
    d1 = draws[0]
    p1 = picks[0]
    s1 = [vals[i] for i in p1]
    put("draw1_bins_with_days", sum(1 for c in d1 if c), "bins", "bins of 1 degC holding a day in draw 1", brief=52)
    put("draw1_range", [C(min(s1)), C(max(s1))], "degC", "lowest and highest of draw 1", brief=[-19.8, 33.1])
    put("draw1_mean", sum(s1) / 1500 / 10, "degC", "mean of draw 1", brief=10.8, nd=1)
    top = sorted(range(63), key=lambda i: (-d1[i], i))[:4]
    put("draw1_tallest", [[edges1[i], d1[i]] for i in top], "left edge degC, days", "four tallest bins of draw 1",
        brief=[[1, 69], [20, 67], [0, 63], [18, 59]])
    put("draw1_bin_10_11", d1[edges1.index(10)], "days", "draw 1, bin 10-11 degC", brief=35, check=True)
    i1 = edges1.index(1)
    b12 = [dr[i1] for dr in draws]
    put("draws_bin_1_2_first10", b12[:10], "days", "bin 1-2 degC in draws 1-10",
        brief=[69, 69, 74, 69, 90, 77, 63, 55, 82, 76], check=True)
    put("draws_bin_1_2_range", [min(b12), max(b12)], "days", "bin 1-2 degC over all 200 draws", brief=[51, 92])
    put("draws_bin_1_2_mean", sum(b12) / 200, "days", "mean over 200 draws", brief=70.6, nd=1)
    put("draws_bin_1_2_sd", [statistics.pstdev(b12), statistics.stdev(b12)], "days",
        "standard deviation over 200 draws, divided by N and by N-1", brief=[8.1, 8.1], nd=1)
    put("expected_bin_1_2", b1[1] / n * 1500, "days", "2016 / 42 439 x 1500", brief=71.3, nd=1)
    c0 = b12[0]
    bar = math.sqrt(c0)
    put("draw1_bar_1_2", [c0, bar, c0 - bar, c0 + bar], "days", "69, square root of 69, its two ends",
        brief=[69, 8.3, 60.7, 77.3], nd=1)
    put("sqrt69_squared", rnd(bar, 1) ** 2, "days", "8.3 x 8.3", brief=68.89, nd=2)
    ins = [abs(c - c0) <= bar for c in b12[1:]]
    put("draws_inside_bar1", [sum(ins), 199, 100 * sum(ins) / 199], "draws, of, %",
        "other draws whose count lies within 69 +- 8.31", brief=[140, 199, 70], nd=0, check=True)
    running = []
    k = 0
    for j, c in enumerate(b12[1:11], start=2):
        k += abs(c - c0) <= bar
        running.append([j, c, k, j - 1])
    put("draws_inside_running_2_11", running, "draw, count, inside, of",
        "after each of draws 2 to 11", brief=[[2, 69, 1, 1], [3, 74, 2, 2], [4, 69, 3, 3], [5, 90, 3, 4],
                                               [6, 77, 4, 5], [7, 63, 5, 6], [8, 55, 5, 7], [9, 82, 5, 8],
                                               [10, 76, 6, 9], [11, 73, 7, 10]], check=True)
    i20 = edges1.index(20)
    exp20 = b1[20] / n * 1500
    put("share_20_21", b1[20] / n, "share", "1490 / 42 439", brief=0.0351, nd=4)
    put("expected_20_21", exp20, "days", "1490 / 42 439 x 1500", brief=52.7, nd=1)
    c20 = d1[i20]
    put("draw1_20_21", [c20, math.sqrt(c20)], "days", "count and its bar", brief=[67, 8.2], nd=1)
    put("pull_20_21_slide", (c20 - rnd(exp20, 1)) / rnd(math.sqrt(c20), 1), "bars", "(67 - 52.7) / 8.2",
        brief=1.7, nd=1)
    put("pull_20_21_slide_2dp", (c20 - rnd(exp20, 1)) / rnd(math.sqrt(c20), 1), "bars", "the same, two decimals",
        brief=1.74, nd=2)
    put("pull_20_21", (c20 - exp20) / math.sqrt(c20), "bars", "unrounded", brief=1.75, nd=2)
    put("distance_20_21", c20 - rnd(exp20, 1), "days", "67 - 52.7", brief=14.3, nd=1)
    big = [i for i in range(63) if d1[i] >= 10]
    pulls = {edges1[i]: (d1[i] - b1[edges1[i]] / n * 1500) / math.sqrt(d1[i]) for i in big}
    put("bins_10_or_more", len(big), "bins", "bins with 10 days or more in draw 1", brief=37, check=True)
    put("within_one_bar", sum(1 for v in pulls.values() if abs(v) <= 1), "bins", "|pull| <= 1", brief=26,
        check=True)
    put("within_two_bars", sum(1 for v in pulls.values() if abs(v) <= 2), "bins", "|pull| <= 2", brief=37,
        check=True)
    order = sorted(pulls, key=lambda e: -abs(pulls[e]))
    put("farthest_two", [[e, pulls[e]] for e in order[:2]], "left edge, pull", "the two largest |pull|",
        brief=[[20, 1.75], [13, 1.7]], nd=2)
    match_brief("farthest_two")
    put("bin_13_14", [d1[edges1.index(13)], b1[13] / n * 1500], "days", "draw 1 and expected, 13-14 degC",
        brief=[49, 37.0], nd=1)
    just = sorted((e for e in pulls if 1 < abs(pulls[e]) < 1.05), key=lambda e: abs(pulls[e]))
    put("just_outside_one_bar", [[e, abs(pulls[e])] for e in just], "left edge, |pull|",
        "bins just beyond one bar", brief=[[16, 1.001], [24, 1.018], [18, 1.027]], nd=3)
    b20 = [dr[i20] for dr in draws]
    put("draws_inside_bar1_20_21", sum(1 for c in b20[1:] if abs(c - c20) <= math.sqrt(c20)), "draws",
        "other draws inside 67 +- 8.19", brief=39)

    # --- what the bar says: the expected count, the spread of the 200 counts -----
    dr = np.array(draws)
    ex_ = np.array(counts1) / n * 1500                  # the expected count of each bin
    keep = slice(32, 168)                               # the middle 136 of 200: 32 left out at each end
    spread = {}
    for left in (31, 10, 20, 1):
        i = edges1.index(left)
        c, e_, root = np.sort(dr[:, i]), float(ex_[i]), math.sqrt(ex_[i])
        lo_, hi_ = int(c[keep][0]), int(c[keep][-1])
        spread[str(left)] = {
            "record": counts1[i], "expected": e_, "middle136": [lo_, hi_], "half_width": (hi_ - lo_) / 2,
            "root": root, "range": [int(c[0]), int(c[-1])], "mean": float(c.mean()),
            "bar_reaches_expected": int((np.abs(c - e_) <= np.sqrt(c)).sum()),
            "within_10_percent": int((np.abs(c - e_) <= 0.1 * e_).sum()),
            "within_8.4_days": int((np.abs(c - e_) <= 8.4).sum()),
            "within_root": int((np.abs(c - e_) <= root).sum()),
            "inside_bar_of_draw1": int((np.abs(c - dr[0, i]) <= math.sqrt(dr[0, i])).sum()) - 1}
    put("spread4", spread, "days, draws", "the bins 31-32, 10-11, 20-21 and 1-2 degC over the 200 draws: days of the "
        "record; expected count of 1500 days; the 33rd and the 168th of the sorted counts (the middle 136); half "
        "their distance; root of the expected count; lowest and highest count; mean; draws whose bar (count +- its "
        "root) reaches the expected count; draws within 10%, within 8.4 days and within the root of the expected "
        "count; of the other 199 draws, those inside the bar of draw 1")
    e1, e31, h1, h31 = (spread[a][k] for a, k in (("1", "expected"), ("31", "expected"), ("1", "half_width"),
                                                  ("31", "half_width")))
    put("spread4_growth", [e1 / e31, h1 / h31, math.sqrt(e1 / e31)], "times", "bin 1-2 against bin 31-32: expected "
        "count, half-width, root of the first", nd=2)
    put("draws_bar_reaches_first10", [bool(abs(c - e1) <= math.sqrt(c)) for c in b12[:10]], "bool",
        "bin 1-2 degC, draws 1-10: does the bar reach the expected 71.3")
    run_, k = [], 0
    for j, c in enumerate(b12[:11], start=1):
        k += abs(c - e1) <= math.sqrt(c)
        run_.append([j, c, k])
    put("draws_bar_reaches_running", run_, "draw, count, bars that reach", "bin 1-2 degC, after each of draws 1-11")
    wide = [i for i in range(63) if ex_[i] >= 10]
    reach = [float((np.abs(dr[:, i] - ex_[i]) <= np.sqrt(dr[:, i])).mean()) for i in wide]
    in1 = [float((np.abs(dr[1:, i] - dr[0, i]) <= math.sqrt(dr[0, i])).mean()) for i in wide]
    put("bar_reaches_all_bins", [len(wide), 100 * min(reach), 100 * max(reach), 100 * sum(reach) / len(reach)],
        "bins, %, %, %", "bins with an expected count of 10 or more: share of the 200 draws whose bar reaches the "
        "expected count, lowest, highest, mean", nd=0)
    put("inside_bar1_all_bins", [100 * min(in1), 100 * max(in1), 100 * sum(in1) / len(in1)], "%, %, %",
        "the same bins: share of the other 199 draws inside the bar of draw 1 (the reading the lecture does not use)",
        nd=0)
    tall = dr >= 10
    allp = np.where(tall, (dr - ex_) / np.sqrt(np.where(dr > 0, dr, 1)), 0.0)
    far = (np.abs(allp) > 2)
    put("pulls_all_draws", [int(tall.sum()), int(far.sum()), int(far.any(axis=1).sum())], "bins, bins, draws",
        "all 200 draws: bins of 10 days or more; those farther than two bars from the expected count; draws with "
        "at least one such bin")
    put("draw2_7_8", [int(dr[1, edges1.index(7)]), float(ex_[edges1.index(7)]),
                      float(allp[1, edges1.index(7)])], "days, days, bars", "draw 2, bin 7-8 degC: count, expected, pull",
        nd=1)
    # PullPanel (2027 rebuild): the same 200 draws against three predictions of the counts: the whole
    # record (right), the days of 1900-1915 only, and the whole record 1 degC warmer (each day's bin
    # moves one up). Bins of 10 days or more in the draw, as above.
    early_c = Counter(tmax[d] // 10 for d in tmax if 1900 <= d.year <= 1915)
    early1 = [early_c[e] for e in edges1]
    n_early = sum(early1)
    put("days_1900_1915", n_early, "days", "unflagged daily maxima of 1900-1915")
    put("mean_1900_1915", sum(tmax[d] for d in tmax if 1900 <= d.year <= 1915) / n_early / 10, "degC",
        "their mean", nd=1)
    predictions = {"record": ex_,
                   "early": np.array(early1) / n_early * 1500,
                   "warmer": np.array([0] + counts1[:-1]) / n * 1500}
    scen = {}
    for key, ex_k in predictions.items():
        pk = np.where(tall, (dr - ex_k) / np.sqrt(np.where(dr > 0, dr, 1)), 0.0)
        a = np.abs(pk)
        far_k = (a > 2) & tall
        scen[key] = [int(tall[0].sum()), int(((a[0] <= 1) & tall[0]).sum()), int(((a[0] <= 2) & tall[0]).sum()),
                     float(a[0].max()), int(far_k.sum()), int(tall.sum()), int(far_k.any(axis=1).sum()),
                     float(np.median(far_k.sum(axis=1)))]
    put("pull_predictions", scen, "bins, bins, bins, bars, bins, bins, draws, bins",
        "PullPanel, each prediction (record; 1900-1915 only; 1 degC warmer): draw 1: bins of 10 days or more, "
        "within one bar, within two bars, the largest |pull|; all 200 draws: bins farther than two bars, "
        "bins of 10 days or more, draws with at least one such bin, median number of such bins per draw", nd=2)
    # the other numbers the demo's readout shows (PullPanel.vue, "Numbers checked")
    i20 = edges1.index(20)
    d12, win, running, bin20, beyond5 = {}, {}, {}, {}, {}
    for key, ex_k in predictions.items():
        pk = np.where(tall, (dr - ex_k) / np.sqrt(np.where(dr > 0, dr, 1)), 0.0)
        a = np.abs(pk)
        far_k = (a > 2) & tall
        d12[key] = [[int(tall[j].sum()), int(((a[j] <= 1) & tall[j]).sum()), int(((a[j] <= 2) & tall[j]).sum()),
                     int(far_k[j].sum())] for j in (0, 1)]
        win[key] = [int(((a <= 1) & tall).sum()), int(((a <= 2) & tall).sum())]
        running[key] = [int(v) for v in np.cumsum(far_k.any(axis=1))[:6]]
        bin20[key] = [int(dr[0, i20]), float(ex_k[i20]), math.sqrt(dr[0, i20]), float(pk[0, i20]),
                      int(dr[:, i20].min()), int(dr[:, i20].max()), int(tall[:, i20].sum()), int(far_k[:, i20].sum())]
        beyond5[key] = [int(((a > 5) & tall).sum()), float(a.max())]
    put("pull_draws_1_2", d12, "bins", "PullPanel, each prediction, draw 1 and draw 2: bins of 10 days or more, "
        "within one bar, within two bars, farther than two bars")
    put("pull_within_all_draws", win, "bins", "PullPanel, each prediction, all 200 draws: bins of 10 days or more "
        "within one bar, within two bars")
    put("pull_running_draws", running, "draws", "PullPanel, each prediction: draws with a bin farther than two "
        "bars, after each of draws 1-6")
    put("pull_bin_20_21", bin20, "days, days, days, bars, days, days, draws, draws", "PullPanel, each prediction, "
        "bin 20-21 degC: draw 1 count, expected count, bar (root of the count), pull; all 200 draws: lowest and "
        "highest count, draws with 10 days or more, draws farther than two bars", nd=2)
    put("pull_beyond_five", beyond5, "bins, bars", "PullPanel, each prediction, all 200 draws: bins farther than "
        "five bars (the demo's pull axis ends there), the largest |pull|", nd=2)
    # draw 1 in bins of six widths: the fullest bin of the cold peak and the bin that holds 11.0 degC (the dip)
    widths = {}
    for w in (2, 5, 10, 20, 50, 100):
        c = Counter(v // w for v in s1)
        pk = max((q for q in c if 0 <= q * w < 100), key=lambda q: (c[q], -q))
        dp = 110 // w
        widths[f"{w / 10:g}"] = {"bins": len(c), "peak": [pk * w / 10, c[pk], math.sqrt(c[pk])],
                                 "dip": [dp * w / 10, c[dp], math.sqrt(c[dp])],
                                 "typical": float(statistics.median(c.values()))}
    put("draw1_widths", widths, "bins, degC, days", "draw 1: bins with days; left edge, count and root of the fullest "
        "bin from 0 to 10 degC, and of the bin that holds 11.0 degC; middle of the sorted counts")
    c = Counter(v // 100 for v in s1)
    put("draw1_bins10", [c[q] for q in range(-2, 4)], "days", "draw 1 in bins of 10 degC from -20 to 40")

    s1_dates = [vdates[i] for i in p1]
    pr_s = [(tmax[d], tmax.get(d - dt.timedelta(1))) for d in s1_dates]
    pr_s = [(a, b) for a, b in pr_s if b is not None]
    mn_s = [(tmax[d], other(d, "TMIN")) for d in s1_dates]
    mn_s = [(a, b) for a, b in mn_s if b is not None]
    pp_s = [(tmax[d], other(d, "PRCP")) for d in s1_dates]
    pp_s = [(a, b) for a, b in pp_s if b is not None]
    put("draw1_r", [pearson(*zip(*pr_s)), pearson(*zip(*mn_s)), pearson(*zip(*pp_s))], "r",
        "draw 1: max against max of the day before, the minimum, precipitation", brief=[0.96, 0.92, 0.09], nd=2)
    put("same_opposite", [same_side(*zip(*p)) for p in (pr_s, mn_s, pp_s, sn)], "days, days, days",
        "points on the same side of both means, on opposite sides, on a mean line: draw 1 against the day before, "
        "the minimum, the precipitation; the 2399 winter days, snow depth against the maximum")
    put("draw1_r_days", [len(pr_s), len(mn_s), len(pp_s)], "days", "days with both values", brief=[1449, 1367, 1297])
    s4 = [(d, tmax[d], other(d, "TMIN"), other(d, "PRCP")) for d in sorted(s1_dates)]
    s4 = [t for t in s4 if t[2] is not None and t[3] is not None]
    put("scatter4_days", len(s4), "days", "draw-1 days with max, min and precipitation", brief=1236, check=True)
    put("scatter4_min_range", [C(min(t[2] for t in s4)), C(max(t[2] for t in s4))], "degC",
        "minimum of those days", brief=[-31.7, 19.6])
    put("scatter4_prcp", [sum(1 for t in s4 if t[3] == 0), C(max(t[3] for t in s4))], "days, mm",
        "days with 0 precipitation, largest precipitation", brief=[655, 33.2])
    put("draw1_with_snow", sum(1 for d in s4 if other(d[0], "SNWD") is not None), "days",
        "of the 1236, those with an unflagged snow depth", brief=72,
        note="read as: of the 1236 days of the scatter; see also draw1_with_snow_all")
    put("draw1_with_snow_all", sum(1 for d in s1_dates if other(d, "SNWD") is not None), "days",
        "of all 1500 days of draw 1, those with an unflagged snow depth (the brief's 72 counts the 1236)")
    snwd_rows = [d for d in dates if other(d, "SNWD") is not None]
    put("snwd_rows", [len(snwd_rows), snwd_rows[0].isoformat()], "rows, date",
        "rows with an unflagged snow depth, the first", brief=[3889, "1973-01-04"])
    put("snwd_rows_any", sum(1 for d in dates if by_date[d]["SNWD"].strip()), "rows",
        "rows with any snow depth, flagged ones included (12 carry G, O or W)")
    diff = [t[1] - t[2] for t in s4]
    put("parallel_r_neighbours", [pearson([t[1] for t in s4], [t[2] for t in s4]),
                                  pearson([t[2] for t in s4], diff),
                                  pearson(diff, [t[3] for t in s4])], "r",
        "the 1236 days: max-min, min-(max-min), (max-min)-precipitation (axis order of For the Curious 13)",
        nd=2)
    put("parallel_r_all_pairs", {"max_diff": pearson([t[1] for t in s4], diff),
                                 "max_prcp": pearson([t[1] for t in s4], [t[3] for t in s4]),
                                 "min_prcp": pearson([t[2] for t in s4], [t[3] for t in s4])}, "r",
        "the other pairs, for a different axis order")
    dump("p07_scatter4.json", {"about": "1236 days of draw 1 (numpy default_rng(7), first of 200 draws of 1500 "
                                        "unflagged days) with maximum, minimum and precipitation. "
                                        "NOAA NCEI GHCN-Daily LH000026730.",
                               "columns": ["date", "tmax_degC", "tmin_degC", "prcp_mm", "month"],
                               "labels": {"tmax_degC": "maximum (°C)", "tmin_degC": "minimum (°C)",
                                          "prcp_mm": "precipitation (mm)", "month": "month"},
                               "rows": [[t[0].isoformat(), C(t[1]), C(t[2]), C(t[3]), t[0].month] for t in s4]})
    dump("p07_draws.json", {"about": "Bins of 1 degC from -27 to 36 (left edges), the whole record (42 439 "
                                     "unflagged daily maxima) and 200 draws of 1500 days: numpy "
                                     "default_rng(7), rng.choice(42439, 1500, replace=False) 200 times.",
                            "edges": edges1 + [36], "record": counts1, "days": n, "size": 1500, "draws": draws,
                            "middle": 136, "record_1900_1915": early1, "days_1900_1915": n_early})
    # LogAxes, line mode: the whole record's bins of 1 degC; a bin without a day is left out (no log of 0)
    dump("p07_log.json", {"about": "Days in each bin of 1 degC of the whole record (42 439 unflagged daily "
                                   "maxima, Vilnius 1900-2025; NOAA NCEI GHCN-Daily LH000026730), at the bin's "
                                   "middle; the bin -26 to -25 degC holds no day and is left out.",
                          "middle": [e + 0.5 for e, c in zip(edges1, counts1) if c],
                          "days": [c for c in counts1 if c],
                          "names": [f"{e}–{e + 1} °C".replace("-", "−") for e, c in zip(edges1, counts1) if c]})

    # Python's own generator, as the seminar's sample.py does it
    random.seed(7)
    pys = random.sample(vals, 1500)
    pyc = sum(1 for k in pys if k // 10 == 1)
    put("seminar_sample_bin_1_2", [pyc, math.sqrt(pyc)], "days", "random.seed(7); random.sample(values, 1500): "
        "bin 1-2 degC and its bar", nd=1)

    # --- the week grid ---------------------------------------------------------
    grid = []
    filled = 0
    cells = []
    for y in range(1921, 2010):
        row = []
        for w in range(52):
            v = [tmax[d] for d in (dt.date(y, 1, 1) + dt.timedelta(7 * w + i) for i in range(7)) if d in tmax]
            if len(v) >= 4:
                m = sum(v) / len(v) / 10
                row.append(rnd(m, 1))
                cells.append((m, y, w))
                filled += 1
            else:
                row.append(None)
        grid.append(row)
    put("weekgrid_filled", [filled, 89 * 52], "cells", "weeks with 4 or more measured days, 1921-2009",
        brief=[4582, 4628])
    cells.sort()
    def wk(c):
        m, y, w = c
        a = dt.date(y, 1, 1) + dt.timedelta(7 * w)
        return [a.isoformat(), (a + dt.timedelta(6)).isoformat(), m]
    put("weekgrid_coldest", [wk(cells[0]), wk(cells[1])], "dates, degC", "two coldest weeks",
        brief=[["1987-01-08", "1987-01-14", -16.8], ["1929-02-05", "1929-02-11", -16.4]], nd=1)
    put("weekgrid_warmest", [wk(cells[-1]), wk(cells[-2])], "dates, degC", "two warmest weeks",
        brief=[["1963-07-30", "1963-08-05", 32.0], ["1994-07-30", "1994-08-05", 31.8]], nd=1)
    # nd rounding inside nested lists of strings: round the numbers by hand
    for key in ("weekgrid_coldest", "weekgrid_warmest"):
        e = NUMBERS[key]
        e["shown"] = [[a, b, rnd(m, 1)] for a, b, m in e["value"]]
        e["agrees"] = e["shown"] == e["brief"]
    dump("p07_weekgrid.json", {"about": "Mean daily maximum (degC) of each week of 7 days from 1 January, "
                                        "1921-2009; null when fewer than 4 days are measured. Vilnius, "
                                        "NOAA NCEI GHCN-Daily LH000026730.",
                               "years": [1921, 2009], "weeks": 52, "min": rnd(cells[0][0], 1),
                               "max": rnd(cells[-1][0], 1), "cells": grid,
                               # PaletteHeatmap: 256 colours of each palette (Matplotlib's viridis, jet, RdBu_r,
                               # gray) as one hex string; the sequential range holds every cell on whole
                               # steps of 5 degC, the diverging one is the same distance either side of 0
                               "seq": [-20, 35], "div": [-35, 35],
                               "palettes": {k: palette_hex(v) for k, v in PALETTES.items()}})
    assert -20 <= cells[0][0] and cells[-1][0] <= 35

    # --- monthly histograms, two years of days, precipitation ------------------
    mh = {}
    for m in range(1, 13):
        c = Counter(k // 10 for k in mon[m])
        mh[m] = [c[e] for e in range(-30, 40)]
    dump("p07_month_hist.json", {"about": "Daily maxima of each month, bins of 1 degC from -30 to 40 (left "
                                          "edges -30..39), all unflagged days 1900-2025. NOAA NCEI GHCN-Daily.",
                                 "edges": [-30, 40], "counts": [mh[m] for m in range(1, 13)],
                                 "means": [rnd(sum(mon[m]) / len(mon[m]) / 10, 1) for m in range(1, 13)],
                                 "days": [len(mon[m]) for m in range(1, 13)]})
    days0809 = [dt.date(2008, 1, 1) + dt.timedelta(i) for i in range(731)]
    dv = [tmax.get(d) for d in days0809]
    put("daily_0809_days", [len(dv), sum(1 for v in dv if v is not None)], "days", "days of 2008-2009, with a value",
        brief=[731, 731])
    imin = min(range(731), key=lambda i: (dv[i], i))
    imax = max(range(731), key=lambda i: (dv[i], -i))
    put("daily_0809_min", [C(dv[imin]), days0809[imin].isoformat()], "degC, date", "lowest", brief=[-12.9, "2009-12-21"])
    put("daily_0809_max", [C(dv[imax]), days0809[imax].isoformat()], "degC, date", "highest", brief=[31.0, "2009-07-19"])
    for w, b in [(21, [-4.3, 24.6]), (61, [-1.9, 23.2])]:
        h_ = w // 2
        means = [sum(dv[max(0, i - h_):i + h_ + 1]) / len(dv[max(0, i - h_):i + h_ + 1]) / 10 for i in range(731)]
        put(f"running_mean_{w}", [min(means), max(means)], "degC",
            f"centred mean over {w} days, the window cut at 1 Jan 2008 and 31 Dec 2009, lowest and highest",
            brief=b, nd=1)
        full = [sum(dv[i - h_:i + h_ + 1]) / w / 10 for i in range(h_, 731 - h_)]
        put(f"running_mean_{w}_full_windows", [min(full), max(full)], "degC",
            f"the same with full windows only", nd=1)
    dump("p07_daily.json", {"about": "Daily maximum (degC), Vilnius, 1 Jan 2008 - 31 Dec 2009. NOAA NCEI GHCN-Daily.",
                            "start": "2008-01-01", "tmax": [None if v is None else C(v) for v in dv]})

    # For the Curious 5: monthly means and precipitation, 1991-2009
    pm = defaultdict(list)
    pmc = defaultdict(list)
    tm = defaultdict(list)
    for y in range(1991, 2010):
        for m in range(1, 13):
            first = dt.date(y, m, 1)
            nd_ = (dt.date(y + (m == 12), m % 12 + 1, 1) - first).days
            pv = [other(first + dt.timedelta(i), "PRCP") for i in range(nd_)]
            pm[m].append(sum(v for v in pv if v is not None) / 10)
            if all(v is not None for v in pv):
                pmc[m].append(sum(pv) / 10)
            tm[m].extend(tmax[first + dt.timedelta(i)] for i in range(nd_) if first + dt.timedelta(i) in tmax)
    put("ftc5_july", [sum(tm[7]) / len(tm[7]) / 10, sum(pm[7]) / len(pm[7]), len(pm[7])], "degC, mm, Julys",
        "1991-2009: mean July daily maximum; mean of the 19 July totals of the days that have a "
        "precipitation (empty days count as nothing)", brief=[23.8, 57.0, 19], nd=1)
    put("ftc5_july_complete", [len(pmc[7]), sum(pmc[7]) / len(pmc[7]) if pmc[7] else None,
                               sum(1 for y in range(1991, 2010) for i in range(31)
                                   if other(dt.date(y, 7, 1) + dt.timedelta(i), "PRCP") is not None)],
        "Julys, mm, days", "Julys 1991-2009 with every day's precipitation; their mean total; July days with a "
        "precipitation (of 589)", nd=1)
    put("ftc5_monthly", {"tmax": [sum(tm[m]) / len(tm[m]) / 10 for m in range(1, 13)],
                         "prcp": [sum(pm[m]) / len(pm[m]) if pm[m] else None for m in range(1, 13)],
                         "months_complete": [len(pmc[m]) for m in range(1, 13)]}, "degC, mm",
        "1991-2009 monthly means of the daily maximum and of the monthly precipitation total (days without a "
        "value count as nothing); months_complete: months with every day measured")
    NUMBERS["ftc5_monthly"]["shown"] = rnd(NUMBERS["ftc5_monthly"]["value"], 1)

    # For the Curious 11: a window picked for its slope
    put("ftc11_window", [ymean[2004], ymean[2007], ymean[2007] - ymean[2004], ymean[2009] - ymean[2007]],
        "degC", "yearly means 2004, 2007; change 2004->2007, 2007->2009",
        brief=[10.6, 11.8, 1.2, -1.0], nd=1)

    # For the Curious 10: the four bands as a pie in perspective (2026 geometry of reading.py)
    put("ftc10_pie", pie_ink([b / n for b in bands]), "share, ratio",
        "front wedge (below 0 degC) share of the days, share of the ink; lie factor front against the back "
        "wedge; geometry of figures/src/reading.py pie3d (tilt 28 deg, distance 3.2, depth 0.32)", nd=3)

    # slide 8 row tally and hist json for BinWidthExplorer
    hc, sc = Counter(vals), Counter(s1)
    dump("p07_hist.json", {"about": "Unflagged daily maxima, Vilnius 1900-2025, days at each tenth of a degC "
                                    "from -27.0 to 35.4. NOAA NCEI GHCN-Daily LH000026730.",
                           "days": n, "mean": rnd(float(mean), 2), "k0": srt[0],
                           "counts": [hc[k] for k in range(srt[0], srt[-1] + 1)],
                           "sample": {"about": "draw 1: 1500 of these days (p07_draws.json), days at each tenth",
                                      "days": 1500, "counts": [sc[k] for k in range(srt[0], srt[-1] + 1)]}})
    put("hist_json_entries", srt[-1] - srt[0] + 1, "entries", "tenths from -27.0 to 35.4", brief=625)

    arithmetic()
    gallery()
    faithful()

    meta = {"script": "figures/src/data2027/p7_07_data_visualisation.py",
            "brief": "docs/superpowers/specs/2027-briefs/P7-07-data-visualisation.md",
            "files": {k: {"file": v[0], "address": v[1], "sha256": v[2]} for k, v in SOURCES.items()},
            "published": PUBLISHED}
    dump("p7.json", {"meta": meta, "numbers": NUMBERS})
    dis = sorted(k for k, v in NUMBERS.items() if v.get("agrees") is False)
    print(f"{len(NUMBERS)} numbers; {sum(1 for v in NUMBERS.values() if 'brief' in v)} quoted by the brief; "
          f"{len(dis)} disagree")
    for k in dis:
        e = NUMBERS[k]
        print(f"  DISAGREES {k}: computed {e.get('shown', e['value'])}, brief {e['brief']}")
    if FAILED:
        print("7.2 checks that fail:", ", ".join(FAILED))
        sys.exit(1)


def pie_ink(shares):
    tilt, dist, depth = math.radians(28), 3.2, 0.32
    eye = np.array([0.0, -dist * math.cos(tilt), dist * math.sin(tilt)])
    fwd = -eye / np.linalg.norm(eye)
    right = np.array([1.0, 0.0, 0.0])
    up = np.cross(right, fwd)

    def proj(p):
        v = np.asarray(p) - eye
        z = v @ fwd
        return dist * np.array([v @ right / z, v @ up / z])

    def shoelace(pts):
        pts = np.asarray(pts)
        x, y = pts[:, 0], pts[:, 1]
        return 0.5 * abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))
    a0 = -math.pi / 2 - math.pi * shares[0]
    out = []
    for s in shares:
        a1 = a0 + 2 * math.pi * s
        top = [proj((0, 0, 0))] + [proj((math.cos(a), math.sin(a), 0)) for a in np.linspace(a0, a1, 60)]
        rim = [a for a in np.linspace(a0, a1, 240)
               if np.array([math.cos(a), math.sin(a), 0.0]) @ (eye - np.array([math.cos(a), math.sin(a), 0.0])) > 0
               and math.sin(a) < 0]
        area = shoelace(top)
        if rim:
            poly = [proj((math.cos(a), math.sin(a), 0)) for a in rim] + \
                   [proj((math.cos(a), math.sin(a), -depth)) for a in rim[::-1]]
            area += shoelace(poly)
        out.append({"share": s, "area": area, "mid": (a0 + a1) / 2})
        a0 = a1
    ink = sum(o["area"] for o in out)
    for o in out:
        o["ink"] = o["area"] / ink
    front = out[0]
    back = max(out, key=lambda o: math.sin(o["mid"]))
    lf = ((back["ink"] - front["ink"]) / front["ink"]) / ((back["share"] - front["share"]) / front["share"])
    return {"front_share": front["share"], "front_ink": front["ink"],
            "inks": [o["ink"] for o in out], "back_band": out.index(back), "lie_factor_front_back": lf}


# ---------------------------------------------------------------------------
# Arithmetic of the slides, quick checks and Check Yourself
# ---------------------------------------------------------------------------

def arithmetic():
    put("slide41_room_of_40", 20 * 0.08 + 20 * 0.004, "people",
        "20 men x 8% + 20 women x 0.4% (Birch 2012)", brief=None, nd=2, note="the note says 'one or two people'")
    put("qc14_width", (35.4 - (-27.0)) / 10, "degC", "(35.4 - (-27.0)) / 10", brief=6.24, nd=2)
    put("qc22", [36 - 6, 36 + 6, math.sqrt(144)], "days", "36 +- 6; four times the days: bar of 144", brief=[30, 42, 12],
        nd=0)
    put("slide37_areas", [3.14 * 1 * 1, 3.14 * 2 * 2, 3.14 * 1.41 * 1.41, 1.41 * 1.41],
        "squares", "3.14 x r x r for r = 1, 2, 1.41; 1.41 x 1.41",
        brief=[3.14, 12.56, 6.24, 1.99], nd=2)
    put("slide37_ratio", 3.14 * 1.41 * 1.41 / 3.14, "ratio", "6.24 / 3.14", brief=2.0, nd=1)
    put("slide54_bars_at_88", [97 - 88, 90 - 88, (97 - 88) / (90 - 88), 97 / 90], "units, ratio",
        "bars of 2006 and 2008 on an axis from 88; their ratio; ratio of the values", brief=[9, 2, 4.5, 1.08], nd=2)
    eff_data = (97 - 90) / 90
    eff_shown = (9 - 2) / 2
    put("slide55_lie_factor", [eff_data, eff_shown, eff_shown / eff_data, eff_data / eff_data], "1",
        "effect in data, effect shown, lie factor, from 0", brief=[0.078, 3.5, 45, 1.0], nd=3)
    put("slide55_lie_factor_slide", rnd(eff_shown, 1) / rnd(eff_data, 3), "1", "3.5 / 0.078", brief=45, nd=0)
    put("slide56_circles", [65 / 46, (65 / 46) ** 2, ((65 / 46) ** 2 - 1) / (65 / 46 - 1)], "ratio",
        "2005 / 2007 ice days; circle area ratio; lie factor", brief=[1.41, 2.0, 2.4], nd=2)
    match_brief("slide56_circles")
    put("slide56_circles_lf_slide", 1.0 / 0.41, "1", "1.0 / 0.41", brief=2.4, nd=1)
    tot = list(np.cumsum([32, 20, 32, 36, 40, 24, 19]).tolist())
    put("slide57_running_total", tot, "days", "days of 25 degC or more added up from 2003",
        brief=[32, 52, 84, 120, 160, 184, 203])
    put("slide57_changes", [float(Fraction(24 - 40, 40) * 100), float(Fraction(184 - 160, 160) * 100),
                            float(Fraction(184 - 160, 160) / Fraction(24 - 40, 40))],
        "%, %, 1", "2007->2008 yearly, total; lie factor", brief=[-40, 15, -0.38], nd=2)
    e = NUMBERS["slide57_changes"]
    e["shown"] = [rnd(e["value"][0], 0), rnd(e["value"][1], 0), rnd(e["value"][2], 2)]
    e["agrees"] = e["shown"] == e["brief"]
    put("slide60", [(52 - 48) / (50 - 48), ((4 - 2) / 2) / ((52 - 50) / 50)], "ratio, 1",
        "bars 50 and 52 from 48: length ratio; lie factor", brief=[2, 25], nd=0)
    put("cy3", [math.sqrt(225), 225 - 15, 225 + 15], "days", "225 +- 15", brief=[15, 210, 240], nd=0)
    put("cy4", [math.sqrt(30), (30 - 42) / math.sqrt(30), (30 - 42) / 5.5], "days, bars",
        "bar of 30; pull unrounded; pull with the bar rounded to 5.5", brief=[5.5, -2.2, -2.2], nd=1)
    put("cy5", [80 - 76, 84 - 76, ((8 - 4) / 4) / ((84 - 80) / 80)], "units, 1", "bars of 80, 84 from 76; lie factor",
        brief=[4, 8, 20], nd=0)
    put("cy1_empty_share", Fraction(4, 5), "share", "steps of 0.5 mm in bins of 0.1 mm: 4 of every 5 bins empty")
    NUMBERS["cy1_empty_share"]["value"] = 0.8
    put("slide31", 1000 / 10, "times", "two tenfold steps", brief=100, nd=0)


# ---------------------------------------------------------------------------
# Gallery: Gapminder, volcano, Anscombe, income by age, CO2
# ---------------------------------------------------------------------------

def gallery():
    g = list(csv.DictReader(io.StringIO(fetch("gapminder").decode("utf-8"))))
    put("gapminder_rows", len(g), "rows", "rows of gapminder.csv", brief=1704)
    put("gapminder_columns", list(g[0].keys()), "names", "header",
        brief=["rownames", "country", "continent", "year", "lifeExp", "pop", "gdpPercap"])
    countries = sorted({r["country"] for r in g})
    years = sorted({int(r["year"]) for r in g})
    put("gapminder_countries", [len(countries), years[0], years[-1]], "countries, first, last year", "distinct",
        brief=[142, 1952, 2007])
    rw = [float(r["lifeExp"]) for r in g if r["country"] == "Rwanda" and r["year"] == "1992"][0]
    put("rwanda_1992", rw, "years", "Rwanda, 1992, lifeExp", brief=23.6, nd=1, file_value=rw)
    am = sorted(((float(r["lifeExp"]), r["country"]) for r in g if r["year"] == "2007" and r["continent"] == "Americas"))
    put("americas_2007_count", len(am), "countries", "continent Americas, 2007", brief=25)
    put("americas_2007_range", [[am[0][1], am[0][0]], [am[-1][1], am[-1][0]]], "country, years", "lowest, highest",
        brief=[["Haiti", 60.9], ["Canada", 80.7]])
    e = NUMBERS["americas_2007_range"]
    e["shown"] = [[c, rnd(v, 1)] for c, v in e["value"]]
    e["agrees"] = e["shown"] == e["brief"]
    hi = [[c, rnd(v, 1)] for v, c in am if v >= 78]
    lo = [[c, rnd(v, 1)] for v, c in am if v < 70]
    put("americas_2007_78_or_more", hi, "country, years", "life expectancy 78 or more",
        brief=[["United States", 78.2], ["Cuba", 78.3], ["Chile", 78.6], ["Puerto Rico", 78.7],
               ["Costa Rica", 78.8], ["Canada", 80.7]])
    put("americas_2007_below_70", lo, "country, years", "below 70",
        brief=[["Haiti", 60.9], ["Bolivia", 65.6], ["Trinidad and Tobago", 69.8]])
    put("americas_2007_all", [[c, v] for v, c in sorted(am, key=lambda t: t[1])], "country, years",
        "the 25 rows in alphabetical order (for viz_p07_lifeexp_*)")
    g07 = [r for r in g if r["year"] == "2007"]
    put("gapminder_2007_rows", len(g07), "rows", "rows of 2007", brief=142)
    gd = sorted(float(r["gdpPercap"]) for r in g07)
    put("gapminder_2007_gdp_range", [gd[0], gd[-1]], "US$", "lowest and highest income per person, 2007", nd=0)
    put("gapminder_2007_first_tenth", [sum(1 for x in gd if x < 5000), sum(1 for x in gd if x < gd[-1] / 10)],
        "countries", "of 142: income below 5000 US$ (a tenth of a 0-50 000 axis); below a tenth of the highest")
    # p07_gapminder.json in the structure of l07_gapminder.json
    conts = sorted({r["continent"] for r in g})
    by = defaultdict(dict)
    cont = {}
    for r in g:
        by[r["country"]][int(r["year"])] = r
        cont[r["country"]] = conts.index(r["continent"])
    dump("p07_gapminder.json", {
        "about": "Gapminder excerpt: 142 countries, 1952 to 2007 every 5 years; life expectancy at birth (years), "
                 "population, GDP per person (US$, inflation-adjusted). Data: Gapminder Foundation, gapminder.org, "
                 "CC BY 4.0. Excerpt: the gapminder R package by Jennifer Bryan (CC0), CSV from Rdatasets "
                 "(https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv). Written by "
                 "figures/src/data2027/p7_07_data_visualisation.py.",
        "years": years, "continents": conts, "name": countries,
        # names too long for a label on the chart
        "short": {"Korea, Rep.": "South Korea", "Korea, Dem. Rep.": "North Korea", "Congo, Dem. Rep.": "DR Congo",
                  "Congo, Rep.": "Congo", "Yemen, Rep.": "Yemen", "Hong Kong, China": "Hong Kong",
                  "Slovak Republic": "Slovakia"},
        "continent": [cont[c] for c in countries],
        "life": [[float(by[c][y]["lifeExp"]) for y in years] for c in countries],
        "pop": [[int(by[c][y]["pop"]) for y in years] for c in countries],
        "gdp": [[rnd(float(by[c][y]["gdpPercap"]), 2) for y in years] for c in countries]})

    vz = list(csv.reader(io.StringIO(fetch("volcano").decode("utf-8"))))
    z = [[int(x) for x in row[1:]] for row in vz[1:]]
    flat = [x for row in z for x in row]
    put("volcano", [len(z), len(z[0]), min(flat), max(flat)], "rows, columns, m, m",
        "R volcano: grid size, lowest and highest height", brief=[87, 61, 94, 195])
    dump("p07_volcano.json", {"about": "Maunga Whau (Mt Eden), heights in m on a 10 m grid, 87 rows (east to west "
                                       "grid lines) x 61 columns (south to north). R datasets::volcano, digitized "
                                       "from a topographic map by Ross Ihaka; CSV from Rdatasets. z[i][j]: "
                                       "row i runs south to north, column j east to west (R's demo(persp)); "
                                       "contours: the lines of equal height every 10 m (contourpy, the contouring "
                                       "code of Matplotlib), x along the rows and y along the columns, in m.",
                              "rows": len(z), "cols": len(z[0]), "z": z, "spacing": 10,
                              "contours": volcano_contours(z, 10)})

    an = list(csv.DictReader(io.StringIO(fetch("anscombe").decode("utf-8"))))
    stats = []
    for i in range(1, 5):
        x = [float(r[f"x{i}"]) for r in an]
        y = [float(r[f"y{i}"]) for r in an]
        stats.append([len(x), sum(x) / len(x), sum(y) / len(y), pearson(x, y)])
    put("anscombe", stats, "points, mean x, mean y, r", "each of the four tables",
        brief=[[11, 9.0, 7.5, 0.82]] * 4, nd=2)
    put("anscombe_same_opposite", [same_side([r[f"x{i}"] for r in an], [r[f"y{i}"] for r in an]) for i in range(1, 5)],
        "points", "each table: same side of both means, opposite sides, on a mean line")
    dump("p07_anscombe.json", {"about": "F. J. Anscombe, The American Statistician 27 (1973) 17: four tables of "
                                        "11 points (R datasets::anscombe, via Rdatasets).",
                               "tables": [{"x": [float(r[f"x{i}"]) for r in an], "y": [float(r[f"y{i}"]) for r in an]}
                                          for i in range(1, 5)]})
    # DragOneR: one point of a table dragged, as the lecturer's note of the demo slide gives it.
    def one_moved(table, start, end):
        x = [float(r[f"x{table}"]) for r in an]
        y = [float(r[f"y{table}"]) for r in an]
        k = [(a, b) for a, b in zip(x, y)].index(start)
        rest = ([a for j, a in enumerate(x) if j != k], [b for j, b in enumerate(y) if j != k])
        x[k], y[k] = end
        return rest, [pearson(x, y), sum(x) / len(x), sum(y) / len(y)] + same_side(x, y)
    moved_unit = "r, mean x, mean y, points on the same side, on opposite sides, on a mean line"
    rest, after = one_moved(3, (13.0, 12.74), (13.0, 8.5))
    slope = pearson(*rest) * float(np.std(rest[1]) / np.std(rest[0]))
    put("anscombe_iii_line_at_13", sum(rest[1]) / 10 + slope * (13 - sum(rest[0]) / 10), "y",
        "table III without (13, 12.74): the least-squares line of the other ten points, read at x = 13", nd=2)
    put("anscombe_iii_r_of_ten", pearson(*rest), "r", "table III without (13, 12.74): r of the other ten points", nd=2)
    put("anscombe_moved_iii", after, moved_unit,
        "table III with (13, 12.74) moved to (13, 8.5), onto the line of the other ten", nd=2)
    put("anscombe_moved_iv", one_moved(4, (19.0, 12.5), (19.0, 7.0))[1], moved_unit,
        "table IV with (19, 12.5) moved down to (19, 7.0)", nd=2)
    put("anscombe_moved_i", one_moved(1, (14.0, 9.96), (14.0, 2.5))[1], moved_unit,
        "table I with (14, 9.96) moved straight down to (14, 2.5), as far as the demo lets a point go", nd=2)
    e = NUMBERS["anscombe"]
    e["shown"] = [[a, rnd(b, 1), rnd(c, 1), rnd(d, 2)] for a, b, c, d in stats]
    e["agrees"] = e["shown"] == e["brief"]

    inc = [r for r in csv.DictReader(io.StringIO(fetch("income").decode("utf-8")))
           if r["year"] == "2016" and r["race"] == "all"]
    put("income_by_age_2016", [[r["age"], int(r["median_income"])] for r in inc], "age group, US$",
        "US Census Bureau table H-10 as tabulated by C. O. Wilke (dviz.supp), year 2016, all races")
    put("income_by_age_2016_thousands", [rnd(int(r["median_income"]) / 1000, 0) for r in inc], "thousand US$",
        "the same in thousands (slide 46 quotes 15-24, 45-54, 75+)", brief=[42, 61, 74, 77, 65, 49, 31], nd=0)

    co2 = {int(r[0]): float(r[1]) for r in csv.reader(l for l in fetch("co2").decode("utf-8").splitlines()
                                                         if l and not l.startswith("#") and not l.startswith("year"))}
    s0, s1 = co2[2000] - co2[1990], co2[2005] - co2[2000]
    r0, r1 = s0 / 10, s1 / 5
    lf = ((s1 - s0) / s0) / ((r1 - r0) / r0)
    put("ftc6_co2", {"1960": co2[1960], "1990": co2[1990], "2000": co2[2000], "2005": co2[2005],
                     "2025": co2[2025]}, "ppm", "NOAA GML annual means at Mauna Loa")
    put("ftc6_co2_steps", [s0, r0, s1, r1, lf], "ppm, ppm a year, ppm, ppm a year, 1",
        "1990->2000 rise and rate; 2000->2005 rise and rate; lie factor of the equal steps",
        brief=[15.3, 1.53, 10.3, 2.05, -0.95], nd=2)
    e = NUMBERS["ftc6_co2_steps"]
    e["shown"] = [rnd(s0, 1), rnd(r0, 2), rnd(s1, 1), rnd(r1, 2), rnd(lf, 2)]
    e["agrees"] = e["shown"] == e["brief"]
    put("ftc6_co2_rates", [(co2[2000] - co2[1960]) / 40, (co2[2025] - co2[2000]) / 25], "ppm a year",
        "1960->2000 and 2000->2025", brief=[1.3, 2.3], nd=1)


def faithful():
    f = list(csv.DictReader(io.StringIO(fetch("faithful").decode("utf-8"))))
    w = [int(float(r["waiting"])) for r in f]
    e = [float(r["eruptions"]) for r in f]
    assert all(float(r["waiting"]) == int(float(r["waiting"])) for r in f)
    put("faithful_rows", len(f), "rows", "eruptions", brief=272)
    put("faithful_waiting_mean", sum(w) / len(w), "min", "mean wait", brief=70.9, nd=1)
    med, _ = pct_rule(sorted(w), Fraction(1, 2))
    put("faithful_waiting_median", float(med), "min", "course rule: 136 places, halfway between 136th and 137th",
        brief=76, nd=0)
    put("faithful_waiting_sd", [statistics.pstdev(w), statistics.stdev(w)], "min", "SD, N and N-1",
        brief=[13.6, 13.6], nd=1)
    put("faithful_waiting_range", [min(w), max(w)], "min", "lowest, highest", brief=[43, 96])
    put("faithful_waiting_distinct", len(set(w)), "values", "different waits", brief=51)
    for width, start, b in [(5, 40, [1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11, 1]),
                            (10, 40, [21, 56, 26, 77, 80, 12]), (20, 40, [77, 103, 92])]:
        c = Counter((x - start) // width for x in w)
        put(f"faithful_bins_{width}", [c[i] for i in range(max(c) + 1)], "eruptions",
            f"bins of {width} min from {start}", brief=b)
    c1 = Counter(w)
    put("faithful_bins_1_range", [min(c1.get(x, 0) for x in range(43, 97)), max(c1.values())], "eruptions",
        "bins of 1 min from 43 to 96: fewest and most", brief=[0, 15])
    lo = [x for x in w if x < 68]
    hi = [x for x in w if x >= 68]
    put("faithful_split_68", [len(lo), sum(lo) / len(lo), len(hi), sum(hi) / len(hi)], "waits, min, waits, min",
        "below 68 min and from 68 min", brief=[100, 54.8, 172, 80.3], nd=1)
    cnt, edg = np.histogram(np.array(w, dtype=float), bins=10)
    put("faithful_default10", [float(edg[1] - edg[0])] + cnt.tolist(), "min, eruptions",
        "numpy.histogram(waiting, bins=10): width and counts",
        brief=[5.3, 16, 28, 26, 24, 9, 23, 62, 55, 23, 6])
    e_ = NUMBERS["faithful_default10"]
    e_["shown"] = [rnd(e_["value"][0], 1)] + e_["value"][1:]
    e_["agrees"] = e_["shown"] == e_["brief"]
    put("faithful_r", pearson(e, w), "r", "eruptions against waiting", brief=0.90, nd=2)
    sh = [x for x, y in zip(w, e) if y < 3]
    lg = [x for x, y in zip(w, e) if y >= 3]
    put("faithful_after_eruption", [len(sh), sum(sh) / len(sh), len(lg), sum(lg) / len(lg)],
        "waits, min, waits, min", "waits in the same row as an eruption shorter than 3 min, and 3 min or longer",
        brief=[97, 54.5, 175, 80.0], nd=1)


PUBLISHED = {
    "noaa_use_constraints": {
        "address": "https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html",
        "read": "2026-12-17",
        "quote": "Cite as: Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, "
                 "Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E.Gleason, and Tamara G. Houston "
                 "(2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. [indicate subset "
                 "used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date].",
        "fees": "In most cases, electronic downloads of the data are free. However, fees may apply for custom "
                "orders, data certifications, copies of analog materials, and data distribution on physical media.",
        "wmo_resolution_40": "not mentioned on the page"},
    "noaa_readme_flags": {
        "address": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt",
        "read": "2026-12-17", "sha256": "0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6",
        "quote": "D = failed duplicate check; I = failed internal consistency check; N = failed naught check; "
                 "X = failed bounds check; E = European Climate Assessment and Dataset (Klein Tank et al., 2002); "
                 "r = All-Russian Research Institute of Hydrometeorological Information-World Data Center; "
                 "S = Global Summary of the Day (NCDC DSI-9618)"},
    "tukey_1977": {
        "address": "https://rewberl.github.io/nr592/resources/tukey1977preface.pdf",
        "read": "2026-12-17",
        "quote": "The greatest value of a picture is when it forces us to notice what we never expected to see.",
        "where": "J. W. Tukey, Exploratory Data Analysis (Addison-Wesley, 1977), Preface, page vi "
                 "(scan of the preface, pages v-vi)"},
    "tufte_1983_lie_factor": {
        "address": "https://ia800408.us.archive.org/15/items/tufte_visual_display_of_quantitative_information_low-res/"
                   "tufte_visual_display_of_quantitative_information_low-res_text.pdf",
        "read": "2026-12-17",
        "quote": "Lie Factors greater than 1.05 or less than .95 indicate substantial distortion, far beyond "
                 "minor inaccuracies in plotting.",
        "where": "E. R. Tufte, The Visual Display of Quantitative Information, p. 57 (scan of the 2nd edition "
                 "on archive.org; the first edition was 1983)"},
    "birch_2012": {
        "address": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22472762&rettype=abstract",
        "read": "2026-12-17",
        "quote": "Large random population surveys show that the prevalence of deficiency in European Caucasians "
                 "is about 8% in men and about 0.4% in women",
        "reference": "J. Birch, J. Opt. Soc. Am. A 29(3), 313-320 (2012), doi:10.1364/JOSAA.29.000313"},
    "cleveland_mcgill_1984": {
        "address": "https://api.crossref.org/works/10.1080/01621459.1984.10478080",
        "read": "2026-12-17",
        "reference": "W. S. Cleveland, R. McGill, Graphical Perception: Theory, Experimentation, and Application "
                     "to the Development of Graphical Methods, J. Am. Stat. Assoc. 79(387), 531-554 (1984)",
        "ordering": "the paper's own list of six groups read on 22 Dec 2026, p. 536 (copy at "
                    "math.pku.edu.cn)"},
    "anscombe_1973": {
        "address": "https://api.crossref.org/works/10.1080/00031305.1973.10478966", "read": "2026-12-17",
        "reference": "F. J. Anscombe, Graphs in Statistical Analysis, The American Statistician 27(1), 17-21 (1973)"},
    "lhcb_2014": {
        "address": "https://lhcbproject.web.cern.ch/Publications/LHCbProjectPublic/LHCb-PAPER-2013-070.html",
        "read": "2026-12-17",
        "reference": "LHCb, Eur. Phys. J. C 74 (2014) 2888, arXiv:1402.4430, doi:10.1140/epjc/s10052-014-2888-1; "
                     "licence per Crossref: https://creativecommons.org/licenses/by/4.0",
        "figure_3a": "Fig. 3a: P(n) against n (charged particle multiplicity), data points with a grey band, five "
                     "generator lines (PYTHIA 6.426 LHCb, default, Perugia 0, Perugia NOCR; PHOJET 1.12), label "
                     "'LHCb sqrt(s) = 7 TeV'; NO lower panel; offered as PDF, PNG and .C"},
    "kelvin": {"address": "https://www.nist.gov/pml/owm/si-units-temperature", "read": "2026-12-17",
               "quote": "One Celsius degree is an interval of 1 K, and zero degrees Celsius is 273.15 K."},
    "gapminder_licence": {
        "address": "https://www.gapminder.org/free-material/", "read": "2026-12-17",
        "quote": "All Gapminder material linking here are freely available under the Creative Commons "
                 "Attribution 4.0 International license."},
    "gapminder_r_package": {
        "address": "https://cran.r-project.org/package=gapminder", "read": "2026-12-17",
        "quote": "License: CC0; Version 1.0.1; An excerpt of the data available at Gapminder.org."},
    "r_volcano": {
        "address": "https://raw.githubusercontent.com/wch/r-source/trunk/src/library/datasets/man/volcano.Rd",
        "read": "2026-12-17",
        "quote": "Digitized from a topographic map by Ross Ihaka. These data should not be regarded as accurate. "
                 "[file header:] Part of the R package, https://www.R-project.org; Copyright 1995-2007 R Core Team; "
                 "Distributed under GPL 2 or later",
        "package_licence": "datasets DESCRIPTION: 'License: Part of R @VERSION@'"},
    "r_faithful": {
        "address": "https://vincentarelbundock.github.io/Rdatasets/doc/datasets/faithful.html", "read": "2026-12-17",
        "quote": "Source: W. Härdle. References: Härdle, W. (1991). Smoothing Techniques with Implementation in S. "
                 "New York: Springer.", "licence": "no licence line on the page; R's datasets package: Part of R"},
    "income_by_age": {
        "address": "https://raw.githubusercontent.com/clauswilke/dviz.supp/master/data-raw/income_by_age/README.md",
        "read": "2026-12-17",
        "quote": "Table H10 downloaded from: https://www.census.gov/data/tables/time-series/demo/income-poverty/"
                 "historical-income-households.html (United States Census Bureau) Accessed: Feb. 11, 2018",
        "licence": "dviz.supp: MIT + file LICENSE; the Census table: US government work"},
    "co2_noaa": {
        "address": "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv", "read": "2026-12-17",
        "quote": "These data are made freely available to the public and the scientific community ... "
                 "File Creation: Thu Nov 19 14:14:39 2026"},
}


if __name__ == "__main__":
    main()
