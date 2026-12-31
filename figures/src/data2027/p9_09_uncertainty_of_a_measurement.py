"""P9 · Uncertainty of a Measurement: every number of the 2027 brief, computed.

Run (canonical env, isolated mode, from the repository root):

    ~/micromamba/envs/figures/bin/python -I \
        figures/src/data2027/p9_09_uncertainty_of_a_measurement.py

Reads (or fetches once) four public files into a cache OUTSIDE the
repository, checks each file's SHA-256 against the value recorded on
17 Dec 2026, and writes

    lectures/content/data2027/p9.json            name -> value, unit, how
    lectures/content/data2027/p9_michelson.json  the 100 runs and their bins (demo data)
    lectures/content/data2027/p9_michelson_draws.json  the stored draws of the demos
        MeanSpread, IntervalCoverage and BlockMeans: means of N runs drawn
        with replacement, 2000 means of 20, three shuffled orders
    lectures/content/data2027/p9_normal_draws.json     2 × 2000 standard normal
        draws (the demo AddInSquares scales them)
    lectures/content/data2027/p9_rutherford.json the 1910 table, the expected bars,
        the rate and the simulated sets of the demo PoissonCounts (block `sim`)
    lectures/content/data2027/p9_higgs.json      the two Higgs boson masses of 2012
        (ATLAS, CMS) with their ±, for the demo CombineTwo
    docs/research/2027/P9-numbers.md             the numbers table for review

Every random number comes from numpy.random.default_rng with a fixed seed,
so two runs give byte-identical files. The demos draw nothing at random in
the browser: they replay the draws stored here, so a slide, its note and the
demo show the same numbers. Published numbers that are not
computed from a file carry their source address and the quoted line, as
read on 17 Dec 2026.
"""

import csv
import hashlib
import json
import math
import os
import re
import sys
import urllib.request
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
CACHE = Path(os.environ.get(
    "COURSE2027_CACHE",
    Path.home() / "claude_sessions" / "data-cache" / "course2027")) / "p9"
OUT = ROOT / "lectures" / "content" / "data2027"
DOC = ROOT / "docs" / "research" / "2027" / "P9-numbers.md"
CHECKED = "2026-12-17"
SEED = 2027

# ---------------------------------------------------------------- sources
FILES = {
    "morley": dict(
        url="https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv",
        file="datasets_morley.csv",
        sha256="a351aa18c2cc85e25c3f8f2496ac4af35e87c7c0b79304422337f3957df110de",
        licence="R package `datasets` (\"License: Part of R\"; R is released "
                "under the GNU GPL, version 2 or version 3, R FAQ 2.11); the "
                "measurements of 1879 are public domain. Rdatasets README: "
                "\"I made a good faith effort to determine the license ... but "
                "I was unable to find a definitive answer.\"",
        help="https://vincentarelbundock.github.io/Rdatasets/doc/datasets/morley.html"),
    "newcomb": dict(
        url="https://vincentarelbundock.github.io/Rdatasets/csv/MASS/newcomb.csv",
        file="MASS_newcomb.csv",
        sha256="fa1289ffe98f14d79cc26758999a4b68f63e6821fc1c0b700be193490bbefb9e",
        licence="R package MASS 7.3-66, \"License: GPL-2 | GPL-3\" (CRAN page); "
                "the measurements of 1882 are public domain.",
        help="https://vincentarelbundock.github.io/Rdatasets/doc/MASS/newcomb.html"),
    "michelson1880": dict(
        url="https://www.gutenberg.org/cache/epub/11753/pg11753.txt",
        file="michelson_pg11753.txt",
        sha256="5b58495b9c65c6b56c727981552ef12de165dc74d1ffb1e079ff5c4e7099cabc",
        licence="Project Gutenberg License (public-domain text, US); paper "
                "dated Washington, February 20, 1880.",
        help="https://www.gutenberg.org/ebooks/11753"),
    "rutherford1910": dict(
        url="https://zenodo.org/records/1430880/files/article.pdf",
        file="rg_article.pdf",
        sha256="01204acbf0898ef9b3cbe75b1a4281592413e2755096c0863999bbd914127021",
        licence="Zenodo record 1430880, licence cc-zero (CC0), access open; "
                "published 1910, public domain.",
        help="https://zenodo.org/records/1430880"),
}

def fetch(key):
    meta = FILES[key]
    path = CACHE / meta["file"]
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(meta["url"], headers={"User-Agent": "course-data-script"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != meta["sha256"]:
        sys.exit(f"SHA-256 of {path} is {digest}, recorded {meta['sha256']}: "
                 "the file changed; check it before using it.")
    meta["bytes"] = len(data)
    return data


# ---------------------------------------------------------------- output
NUM = {}


def sig(v, n=9):
    if isinstance(v, (bool, str)) or v is None:
        return v
    if isinstance(v, (int, np.integer)):
        return int(v)
    v = float(v)
    if v == 0:
        return 0.0
    return float(f"{v:.{n}g}")


def put(name, value, unit, how, brief=None, about=False, **extra):
    """Record one number. `brief` is the brief's printed value (a string);
    agreement = the computed value rounds to it at the brief's digits
    (about=True: the brief says "about", one unit of its last digit)."""
    if isinstance(value, (list, tuple)):
        value = [sig(x) for x in value]
    else:
        value = sig(value)
    entry = dict(value=value, unit=unit, how=how)
    if brief is not None:
        entry["brief"] = brief
        entry["agrees"] = agrees(value, brief, 1.0 if about else 0.5)
        if about:
            entry["brief_about"] = True
    entry.update(extra)
    assert name not in NUM, name
    NUM[name] = entry
    return value


def agrees(value, brief, tol=0.5):
    vals = value if isinstance(value, list) else [value]
    briefs = [b.strip() for b in brief.split(",")]
    if len(briefs) != len(vals):
        return False
    for v, b in zip(vals, briefs):
        if isinstance(v, str):
            if v != b:
                return False
            continue
        b = b.replace("−", "-").replace(" ", "").replace("+", "")
        d = len(b.split(".")[1]) if "." in b else 0
        if abs(float(v) - float(b)) > tol * 10 ** -d + 1e-9:
            return False
    return True


# ================================================================ data
morley_raw = fetch("morley").decode()
rows = list(csv.DictReader(morley_raw.splitlines()))
speed = np.array([int(r["Speed"]) for r in rows], dtype=float)
expt = np.array([int(r["Expt"]) for r in rows])
run = np.array([int(r["Run"]) for r in rows])
FILES["morley"]["rows"] = len(rows)
FILES["morley"]["first_row"] = morley_raw.splitlines()[1]

newcomb_raw = fetch("newcomb").decode()
nrows = list(csv.DictReader(newcomb_raw.splitlines()))
newcomb = np.array([int(r["dat"]) for r in nrows], dtype=float)
FILES["newcomb"]["rows"] = len(nrows)
FILES["newcomb"]["first_row"] = newcomb_raw.splitlines()[1]

paper = fetch("michelson1880").decode("utf-8")
table = [l for l in paper.splitlines() if re.match(r"\s+(June|July)\s+\d+\|", l)]
FILES["michelson1880"]["rows"] = len(table)
p_date = [l.split("|")[0].strip().replace("  ", " ") for l in table]
p_temp_f = np.array([int(l.split("|")[2]) for l in table], dtype=float)
p_v = np.array([int(l.split("|")[12]) for l in table], dtype=float)

fetch("rutherford1910")  # the scan itself: checked, not parsed
FILES["rutherford1910"]["rows"] = 15

# Rutherford and Geiger 1910, Phil. Mag. 20, p. 701, Table: typed from the
# scan (Zenodo 1430880, page 6 of the PDF), the four parts I-IV, the Sum
# row and Bateman's "Theoretical values" row, as printed.
RG_PARTS = {
    "I":   [15, 56, 106, 152, 170, 122, 88, 50, 17, 12, 3, 0, 0, 1, 0],
    "II":  [17, 39, 88, 116, 120, 98, 63, 37, 4, 9, 4, 1, 0, 0, 0],
    "III": [15, 56, 97, 139, 118, 96, 60, 26, 18, 3, 3, 1, 0, 0, 0],
    "IV":  [10, 52, 92, 118, 124, 92, 62, 26, 6, 3, 0, 2, 0, 0, 1],
}
RG_PART_TOTALS = {"I": (3179, 792, 4.01), "II": (2334, 596, 3.92),
                  "III": (2373, 632, 3.75), "IV": (2211, 588, 3.76)}
RG_SUM = [57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1]
RG_THEORETICAL_PRINTED = [54, 210, 407, 525, 508, 394, 254, 140, 68, 29, 11, 4, 1, 4, 1]
RG_TOTALS = (10097, 2608, 3.87)

# ---- checks of the typed table and the paper's table
assert np.array_equal(speed, p_v - 299000), "morley differs from Michelson's table"
assert np.array_equal(np.sum([RG_PARTS[k] for k in RG_PARTS], axis=0), RG_SUM)
k_part = np.arange(15)
for k, (part, ints, avg) in RG_PART_TOTALS.items():
    assert int(np.dot(k_part, RG_PARTS[k])) == part and sum(RG_PARTS[k]) == ints
    assert round(part / ints, 2) == avg, k

# ================================================================ Michelson
N = speed.size
xbar = speed.mean()
s = speed.std(ddof=1)
se = s / math.sqrt(N)
C_KMS = 299792.458
REF = 734.5  # on the file's scale (MASS and HistData help pages)

put("michelson.rows", N, "rows", "rows of morley.csv", brief="100")
put("michelson.first_row", FILES["morley"]["first_row"], "text", "first data line of morley.csv", brief=None)
put("michelson.paper_table_equals_file", True, "bool",
    "Speed + 299000 equals the column 'Velocity of light in air, in kilometers' "
    "of Michelson's table (Gutenberg #11753), row by row, all 100 in the same order")
put("michelson.mean", xbar, "km/s − 299 000", "mean of Speed", brief="852.4")
put("michelson.mean_full", 299000 + xbar, "km/s", "299 000 + mean", brief="299852.4")
put("michelson.s", s, "km/s", "standard deviation, N − 1", brief="79.01")
put("michelson.s_ddof0", speed.std(ddof=0), "km/s", "standard deviation dividing by N (numpy std() default)", brief="78.61")
put("michelson.se", se, "km/s", "s ÷ √100", brief="7.90")
put("michelson.min_max_median", [speed.min(), speed.max(), float(np.median(speed))], "km/s − 299 000",
    "smallest, largest, median", brief="620, 1070, 850")
put("michelson.mean_abs_dev", np.mean(np.abs(speed - xbar)), "km/s",
    "mean of |value − mean| (Michelson printed 60, rounded to tens)",
    source="https://www.gutenberg.org/cache/epub/11753/pg11753.txt",
    quote="Mean value 299852 / Average difference from mean 60 / Probable error ± 5")
put("michelson.set_definition", 10, "observations per set",
    "each of the 100 values is one 'set' of ten micrometer readings",
    source="https://www.gutenberg.org/cache/epub/11753/pg11753.txt",
    quote="This was repeated till ten observations were taken, when the mirror was stopped, temperature noted, "
          "and beats counted. This was called a set of observations. Usually five such sets were taken morning and evening.")
put("michelson.probable_error", 0.6745 * se, "km/s",
    "0.6745 × s ÷ √100 (the probable error of the 19th century): Michelson printed 'Probable error ± 5'", brief="5")

first4 = speed[:4]
put("slide5.first4", list(first4), "km/s − 299 000", "the first four runs", brief="850, 740, 900, 1070")
put("slide5.first4_sum", first4.sum(), "km/s", "sum of the first four", brief="3560")
put("slide5.first4_mean", first4.mean(), "km/s − 299 000", "mean of the first four", brief="890.0")
put("slide5.first4_deviations", list(first4 - first4.mean()), "km/s", "run − 890", brief="−40, −150, 10, 180")
put("slide5.first4_ss", float(((first4 - first4.mean()) ** 2).sum()), "(km/s)²", "sum of squared deviations", brief="56600")
put("slide5.first4_var", float(((first4 - first4.mean()) ** 2).sum() / 3), "(km/s)²", "÷ (4 − 1)", brief="18866.7")
put("slide5.first4_s", first4.std(ddof=1), "km/s", "square root", brief="137.4")

edges = np.arange(600, 1101, 50)
hist = np.histogram(speed, bins=edges)[0]
assert hist.sum() == 100 and speed.max() < 1100
put("slide6.bins_50", list(hist), "measurements per 50 km/s",
    "bins of 50 km/s from 600, left edge included", brief="1, 1, 6, 12, 27, 28, 10, 11, 3, 1")
marks = [xbar + k * s for k in (-3, -2, -1, 0, 1, 2, 3)]
put("slide23.marks", marks, "km/s − 299 000", "x̄ + k s for k = −3 … +3",
    brief="615.4, 694.4, 773.4, 852.4, 931.4, 1010.4, 1089.4")
bin_at = [int(hist[int((m - 600) // 50)]) for m in marks]
put("slide23.bin_counts_at_marks", bin_at, "measurements", "count of the 50 km/s bin that holds each mark",
    brief="1, 1, 12, 28, 10, 3, 1")
put("slide23.bin_beside_centre", int(hist[int((xbar - 600) // 50) - 1]), "measurements",
    "the bin left of the centre's bin (800–850)", brief="27")
inside = [int(np.sum(np.abs(speed - xbar) < k * s)) for k in (1, 2, 3)]
put("slide28.inside_1_2_3_s", inside, "of 100", "values with |x − x̄| < k s", brief="67, 97, 100")
put("slide29.outside_2s", [int(v) for v in sorted(speed[np.abs(speed - xbar) >= 2 * s])], "km/s − 299 000",
    "the values beyond 2 s", brief="620, 650, 1070")

z = lambda x: (x - xbar) / s
put("slide22.z_1070_740_850_620", [(1070 - 852.4) / 79.0, (740 - 852.4) / 79.0, (850 - 852.4) / 79.0, (620 - 852.4) / 79.0],
    "", "(x − 852.4) ÷ 79.0 with the slide's rounded inputs", brief="2.75, −1.42, −0.03, −2.94")
put("slide22.z_1070_unrounded", z(1070), "", "(1070 − x̄) ÷ s, unrounded inputs", brief="2.75")

# Gaussian heights and areas
erf = math.erf
area = lambda zz: erf(zz / math.sqrt(2))
put("slide24.heights", [math.exp(-0.5), math.exp(-2), math.exp(-4.5)], "of the top",
    "e^(−z²/2) for z = 1, 2, 3", brief="0.61, 0.14, 0.011")
put("slide24.e_powers", [math.exp(0.5), math.exp(2), math.exp(4.5)], "", "e^0.5, e^2, e^4.5", brief="1.649, 7.39, 90.0")
top_density = 1 / (79.0 * math.sqrt(2 * math.pi))
put("slide26.sqrt_2pi", math.sqrt(2 * math.pi), "", "√(2π)", brief="2.507")
put("slide26.top_density", top_density, "per km/s", "1 ÷ (79.0 × √(2π))", brief="0.005049")
top_bin = top_density * 100 * 50
put("slide26.curve_per_bin", [top_bin * math.exp(-k * k / 2) for k in (0, 1, 2, 3)], "values per 50 km/s bin",
    "top × 100 × 50 × e^(−z²/2), z = 0, 1, 2, 3", brief="25.2, 15.3, 3.4, 0.28")
put("slide26.top_slide_arith", [79.0 * 2.507, 1 / (79.0 * 2.507), 5000 / (79.0 * 2.507)], "", "79.0 × 2.507; its inverse; × 100 × 50",
    brief="198.053, 0.005049, 25.2")
put("slide26.one_width_slide_arith", 25.2 * 0.61, "values per bin", "25.2 × 0.61 as on the slide", brief="15.3")
put("slide26.one_width_fixes", [25.2 * 0.607, 25.25 * 0.6065], "values per bin", "25.2 × 0.607; 25.25 × 0.6065")
# the demo GaussianAreas mode="height": the bins at the centre and one, two, three widths out, with ± √n;
# the curve's top at the ends of the σ slider
mark_counts = [int(hist[int((xbar + k * s - 600) // 50)]) for k in (0, -1, 1, -2, 2, -3, 3)]
put("height.mark_counts", mark_counts, "measurements", "the bins holding x̄ + k s, k = 0, −1, +1, −2, +2, −3, +3",
    brief="28, 12, 10, 1, 3, 1, 1")
put("height.mark_roots", [math.sqrt(c) for c in mark_counts], "measurements", "√n of each",
    brief="5.3, 3.5, 3.2, 1.0, 1.7, 1.0, 1.0")
put("height.top_per_bin", [5000 / (sg * math.sqrt(2 * math.pi)) for sg in (50, 79.0, 150)], "values per 50 km/s bin",
    "100 × 50 ÷ (σ √(2π)), σ = 50, 79.0, 150", brief="39.9, 25.2, 13.3")
put("slide27.areas_1_2_3", [100 * area(1), 100 * area(2), 100 * area(3)], "%", "erf(z ÷ √2)", brief="68.3, 95.4, 99.7")
put("slide27.area_1_96", 100 * area(1.96), "%", "erf(1.96 ÷ √2)", brief="95.0")
put("slide27.area_2_9", 100 * area(2.9), "%", "erf(2.9 ÷ √2)", brief="99.6")
put("slide27.ends_z1", [xbar - s, xbar + s], "km/s − 299 000", "x̄ ∓ s", brief="773.4, 931.4")
put("slide29.expected_beyond_2", 100 * (1 - area(2)), "of 100 values", "100 × (1 − 0.9545)", brief="4.6")
put("slide46.beyond", [100 * (1 - area(k)) for k in (1, 2, 3, 2.9)], "%", "100 × (1 − erf(|z| ÷ √2)), |z| = 1, 2, 3, 2.9",
    brief="31.7, 4.6, 0.27, 0.4")

# sums, standard error
put("slide31.mean_square", (49 + 1 + 1 + 49) / 4, "", "(49 + 1 + 1 + 49) ÷ 4", brief="25")
put("slide33.sqrt_3_4", math.hypot(3, 4), "", "√(3² + 4²)", brief="5")
put("slide32.presets", [math.hypot(1, 1), math.hypot(79, 79), math.hypot(10, 1)], "",
    "√(σ₁² + σ₂²) for (1, 1), (79, 79), (10, 1)", brief="1.41, 111.7, 10.05")
put("slide34.sum_two", math.hypot(79.0, 79.0), "km/s", "√(79.0² + 79.0²)", brief="111.7")
put("slide34.sum_two_sq", 79.0 ** 2 * 2, "(km/s)²", "79.0² + 79.0²", brief="12482")
put("slide35.s_sqrtN", [79.0 * math.sqrt(n) for n in (2, 4, 100)], "km/s", "79.0 × √N for N = 2, 4, 100", brief="111.7, 158.0, 790")
put("slide36.790_over_100", 790 / 100, "km/s", "790 ÷ 100", brief="7.9")
put("slide38.s_over_sqrtN", [s / math.sqrt(n) for n in (1, 2, 4, 16, 20, 100, 400, 10000)], "km/s",
    "s ÷ √N, N = 1, 2, 4, 16, 20, 100, 400, 10 000", brief="79.0, 55.9, 39.5, 19.8, 17.7, 7.9, 3.95, 0.79")
put("slide40.runs_needed", [100 * 2 ** 2, 100 * 10 ** 2], "runs", "100 × 2², 100 × 10²", brief="400, 10000")
put("slide51.printed_se", repr(float(se)), "text", "repr of s ÷ √100 as Python prints it", brief=None)

# opening and reference
put("ref.c", C_KMS, "km/s", "speed of light in vacuum (exact)", brief="299792.458",
    source="https://physics.nist.gov/cgi-bin/cuu/Value?c",
    quote="speed of light in vacuum ... 299 792 458 m s-1 ... (exact) ... Source: 2022 CODATA")
put("ref.file_scale", 299000 + REF, "km/s", "the 'true' value on the file's scale, 734.5 + 299 000", brief="299734.5",
    source="https://vincentarelbundock.github.io/Rdatasets/doc/MASS/michelson.html ; "
           "https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Michelson.html",
    quote="MASS: \"The currently accepted value, on this scale of measurement, is 734.5.\" "
          "HistData: \"The \\\"true\\\" value is taken to be 734.5, arrived at by taking the "
          "\\\"true\\\" speed of light in a vacuum to be 299,792.5 km/sec, and adjusting for the velocity in air.\"")
put("ref.c_minus_ref", C_KMS - (299000 + REF), "km/s", "c − 299 734.5", brief="58")
d_ref = xbar - REF
d_c = 299000 + xbar - C_KMS
blocks = speed.reshape(5, 20)
bmeans = blocks.mean(axis=1)
bs = bmeans.std(ddof=1)
bse = bs / math.sqrt(5)
put("open.mean_minus_ref", d_ref, "km/s", "x̄ − 734.5", brief="117.9")
put("open.z_ref_se", d_ref / se, "", "(x̄ − 734.5) ÷ (s ÷ √100)", brief="14.9")
put("open.z_ref_slide_arith", 117.9 / 7.9, "", "117.9 ÷ 7.9 as on slide 41", brief="14.9")
put("open.z_ref_blocks", d_ref / bse, "", "(x̄ − 734.5) ÷ 15.37", brief="7.7")
put("open.z_ref_blocks_slide_arith", 117.9 / 15.4, "", "117.9 ÷ 15.4 as on slide 43", brief="7.7")
put("open.z_ref_N", [d_ref / (s / math.sqrt(n)) for n in (20, 100, 400, 10000)], "",
    "117.9 ÷ (s ÷ √N), N = 20, 100, 400, 10 000 (the band demo)", brief="6.7, 14.9, 29.8, 149")
put("open.band_pm", [s / math.sqrt(n) for n in (20, 100, 400, 10000)], "km/s", "s ÷ √N for the band demo's chips",
    brief="18, 7.9, 4.0, 0.79")
put("open.mean_minus_c", d_c, "km/s", "299 000 + x̄ − c (design's left column)", brief="59.9")
put("open.z_c", [d_c / se, d_c / bse] + [d_c / (s / math.sqrt(n)) for n in (20, 400, 10000)], "",
    "(x̄ − c) ÷ 7.90, ÷ 15.37, ÷ s/√N for N = 20, 400, 10 000 (D1 left column)", brief="7.6, 3.9, 3.4, 15.2, 76")
put("exit.rounded", [round(299000 + xbar), round(d_ref)], "km/s", "the exit object's rounded value and distance", brief="299852, 118")

# five blocks
put("blocks.means", list(bmeans), "km/s − 299 000", "means of Expt 1–5 (20 consecutive runs each)",
    brief="909.0, 856.0, 845.0, 820.5, 831.5")
put("blocks.s_of_means", bs, "km/s", "s of the five block means", brief="34.37")
put("blocks.se_from_blocks", bse, "km/s", "34.37 ÷ √5", brief="15.37")
put("blocks.expected_scatter", s / math.sqrt(20), "km/s", "s ÷ √20", brief="17.67")
bsd = blocks.std(axis=1, ddof=1)
put("blocks.s_each", list(bsd), "km/s", "s within each block", brief="104.9, 61.2, 79.1, 60.0, 54.2")
put("blocks.se_each", list(bsd / math.sqrt(20)), "km/s", "s ÷ √20 within each block", brief="23.5, 13.7, 17.7, 13.4, 12.1")
put("blocks.expt_is_consecutive", bool(np.array_equal(expt, np.repeat(np.arange(1, 6), 20)) and
                                       np.array_equal(run, np.tile(np.arange(1, 21), 5))), "bool",
    "Expt = 1…5 in blocks of 20 rows, Run = 1…20 within each")
block_dates = []
for b in range(5):
    d0, d1 = p_date[20 * b], p_date[20 * b + 19]
    block_dates.append(f"{d0} – {d1}")
put("blocks.date_spans", block_dates, "dates 1879",
    "first and last date of each block of 20 rows in Michelson's table")
same_day_split = [b for b in range(1, 5) if p_date[20 * b - 1] == p_date[20 * b]]
put("blocks.boundaries_inside_a_day", [f"between Expt {b} and {b + 1} ({p_date[20 * b]})" for b in same_day_split],
    "", "block boundaries that fall between two sets of the same day in Michelson's table")

first, rest = speed[:20], speed[20:]
se1, se2 = first.std(ddof=1) / math.sqrt(20), rest.std(ddof=1) / math.sqrt(80)
put("compare.first20", [first.mean(), se1], "km/s", "mean and s ÷ √20 of runs 1–20", brief="909.0, 23.5")
put("compare.other80", [rest.mean(), rest.std(ddof=1), se2], "km/s", "mean, s, s ÷ √80 of runs 21–100",
    brief="838.25, 64.5, 7.21")
diff = first.mean() - rest.mean()
comb = math.hypot(se1, se2)
put("compare.diff", diff, "km/s", "909.0 − 838.25", brief="70.75")
put("compare.combined", comb, "km/s", "√(se₁² + se₂²), unrounded", brief="24.5")
put("compare.z", diff / comb, "", "difference ÷ combined, unrounded", brief="2.88")
put("compare.slide45", [909.0 - 838.3, math.hypot(23.5, 7.2), (909.0 - 838.3) / math.hypot(23.5, 7.2)], "",
    "slide 45 arithmetic from the rounded 909.0, 838.3, 23.5, 7.2", brief="70.7, 24.6, 2.9")
put("compare.beyond_z", 100 * (1 - area(diff / comb)), "%", "two-sided Gaussian share beyond |z| = 2.88", brief="0.39")
z14 = (bmeans[0] - bmeans[3]) / math.hypot(bsd[0] / math.sqrt(20), bsd[3] / math.sqrt(20))
put("compare.block1_vs_4", [z14, 1 - area(z14), 10 * (1 - area(z14))], "",
    "z of block 1 against block 4; two-sided share beyond it; × 10 pairs", brief="3.3, 0.0011, 0.011")

def rolling_scatter(n):
    w = np.convolve(speed, np.ones(n) / n, mode="valid")
    return w.size, w.std(ddof=1)
put("rolling.windows_scatter", [v for n in (4, 16, 20) for v in rolling_scatter(n)], "windows, km/s",
    "every window of N neighbouring runs: count and s of the window means, N = 4, 16, 20",
    brief="97, 55.7, 85, 34.5, 81, 32.4")

# Michelson's own numbers (paper, Gutenberg #11753)
MICH_URL = "https://www.gutenberg.org/cache/epub/11753/pg11753.txt"
def paper_has(text):
    flat = re.sub(r"\s+", " ", paper)
    assert re.sub(r"\s+", " ", text) in flat, text
    return text
put("michelson.paper_final", [299852, 12, 299864, 80, 299944, 51], "km/s",
    "Michelson's 'Final Result': mean, + temperature, in air, + vacuum, in vacuo ± limit",
    brief="299852, 12, 299864, 80, 299944, 51", source=MICH_URL,
    quote=paper_has("The mean value of V from the tables is 299852") + " … " +
          paper_has("Correction for temperature                +12") + " … " +
          paper_has("Correction for vacuo                       80") + " … " +
          paper_has("Velocity of light in vacuo             299944±51"))
put("michelson.paper_final_rounded", 299940, "km/s", "Michelson's quoted final value", source=MICH_URL,
    quote=paper_has("The final value of the velocity of light from these experiments is\nthen--299940 kilometers per second"))
put("michelson.paper_dates", [p_date[0], p_date[-1]], "1879", "first and last date of the table", brief="June 5, July 2",
    source=MICH_URL, quote=paper_has("The first of the final series of observations was made on June 5."))
put("michelson.paper_letter_date", "Washington, February 20, 1880", "text", "date of the transmittal letter",
    source=MICH_URL, quote=paper_has("_Washington, February 20, 1880._"))
put("michelson.distance_mirrors", [1986.23, 1986.23 * 0.3048], "feet, m", "1986.23 ft × 0.3048 m/ft",
    brief="1986.23, 605", source=MICH_URL, quote=paper_has("1986.23. True distance between mirrors."))
put("michelson.light_path_round_trip", 2 * 1986.23 * 0.3048, "m", "twice the distance between the mirrors")
put("michelson.temp_F", [p_temp_f.min(), p_temp_f.mean(), p_temp_f.max()], "°F",
    "lowest, mean, highest of the table's column 'Temperature, Fahr.'")
temp_c = (p_temp_f.mean() - 32) * 5 / 9
put("michelson.temp_C_mean", temp_c, "°C", "(mean °F − 32) × 5 ÷ 9")
n1_paper = 80 / 299864
put("air.n_minus_1_from_paper", n1_paper, "", "Michelson's vacuum correction ÷ speed in air, 80 ÷ 299 864")
put("air.c_over_n_paper", C_KMS / (1 + n1_paper), "km/s", "c ÷ (1 + 80 ÷ 299 864)")
put("air.c_minus_michelson_corrections", C_KMS - 92, "km/s",
    "c − (12 + 80): c on the scale of the file by the inverse of Michelson's own corrections")
# Ciddor 1996 standard air (15 °C, 101 325 Pa, dry, 450 ppm CO2), lambda in um
CIDDOR = "https://refractiveindex.info/?shelf=other&book=air&page=Ciddor"
def ciddor(lam):
    x = lam ** -2
    return 0.05792105 / (238.0185 - x) + 0.00167917 / (57.362 - x)
lams = (0.45, 0.55, 0.65)
n_std = [ciddor(l) for l in lams]
put("air.n_minus_1_std_15C", n_std, "", "Ciddor (1996) standard air at λ = 0.45, 0.55, 0.65 µm",
    source=CIDDOR, quote="n−1 = 0.05792105/(238.0185−λ^−2) + 0.00167917/(57.362−λ^−2); "
                         "Standard air: dry air at 15 °C, 101.325 kPa and with 450 ppm CO2 content.")
n_t = [n * 288.15 / (273.15 + temp_c) for n in n_std]
put("air.n_minus_1_at_mean_temp", n_t, "",
    "the same scaled by density to the table's mean temperature at 101 325 Pa (ideal gas; humidity ignored); "
    "the brief's range is 2.7 to 2.9 × 10⁻⁴")
put("air.c_over_n_range", [C_KMS / (1 + max(n_t)), C_KMS / (1 + min(n_t))], "km/s",
    "c ÷ n for the largest and smallest n − 1 above", brief="299705, 299712")
put("air.c_over_n_brief_range", [C_KMS / 1.00029, C_KMS / 1.00027], "km/s", "c ÷ 1.00029, c ÷ 1.00027 (the brief's range of n − 1)",
    brief="299705, 299712")

# ================================================================ Rutherford
k = np.arange(15)
f = np.array(RG_SUM, dtype=float)
NP, NI = int(np.dot(k, f)), int(f.sum())
mean_rg = NP / NI
put("rg.table", RG_SUM, "intervals", "Sum row of the table, p. 701, for 0 … 14 particles",
    brief="57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1",
    source="https://zenodo.org/records/1430880/files/article.pdf (Phil. Mag. 20, 1910, p. 701)",
    quote="Sum .... 57 203 383 525 532 408 273 139 45 27 10 4 0 1 1 | 10097 | 2608 | 3·87")
put("rg.parts_check", True, "bool", "the four parts I–IV add up to the Sum row; their printed particle and interval "
    "totals (3179/792, 2334/596, 2373/632, 2211/588) and averages (4·01, 3·92, 3·75, 3·76) follow from them")
put("rg.particles", NP, "particles", "Σ particles × intervals", brief="10097")
put("rg.intervals", NI, "intervals", "Σ intervals", brief="2608")
put("rg.mean", mean_rg, "particles per interval", "10 097 ÷ 2608", brief="3.8715")
sq_rounded = f * (k - 3.8715) ** 2
put("rg.sq_dev_rows", list(sq_rounded), "particles²", "intervals × (n − 3.8715)², row by row",
    brief="854.4, 1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6")
put("rg.sq_dev_rows_exact_mean", list(f * (k - mean_rg) ** 2), "particles²",
    "intervals × (n − 10 097 ÷ 2608)², unrounded mean",
    brief="854.4, 1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6")
put("rg.sq_dev_sum", sq_rounded.sum(), "particles²", "sum of the rows (mean 3.8715)", brief="9636.0")
put("rg.sq_dev_sum_exact", float(np.dot(f, (k - mean_rg) ** 2)), "particles²", "the same with the unrounded mean", brief="9636.0")
put("rg.var", sq_rounded.sum() / (NI - 1), "particles²", "9636.0 ÷ 2607", brief="3.696")
counts = np.repeat(k, f.astype(int))
put("rg.s", counts.std(ddof=1), "particles", "s of the 2608 counts (np.repeat(...).std(ddof=1))", brief="1.9225")
put("rg.sqrt_mean", math.sqrt(mean_rg), "particles", "√3.8715", brief="1.9676")
put("rg.time", [NI * 7.5, NI * 7.5 / 60], "s, min", "2608 × 7.5 s", brief="19560, 326")
rate = NP / (NI * 7.5)
sig_rate = math.sqrt(NP) / (NI * 7.5)
put("rg.sqrt_particles", math.sqrt(NP), "particles", "√10 097", brief="100.5")
put("rg.rate", [rate, sig_rate, 100 * sig_rate / rate], "per s, per s, %", "10 097 ÷ 19 560; √10 097 ÷ 19 560; ratio",
    brief="0.5162, 0.0051, 1.0")
put("rg.interval", [1 / rate, sig_rate / rate ** 2], "s", "1 ÷ rate; σ_rate ÷ rate²", brief="1.937, 0.019")
put("rg.interval_slide_arith", 1 / 0.5162, "s", "1 ÷ 0.5162", brief="1.9372")
put("rg.paper_7_5_s", True, "bool", "the interval is 7.5 s = 1/8 minute",
    source="https://zenodo.org/records/1430880/files/article.pdf",
    quote="The numbers, given in the horizontal lines, correspond to the number of scintillations "
          "for successive intervals of 7·5 seconds.")
put("rg.paper_setup", True, "bool", "source, screen, microscope, tape, hand key",
    source="https://zenodo.org/records/1430880/files/article.pdf",
    quote="The source of radiation was a small disk coated with polonium, which was placed inside an exhausted "
          "tube, closed at one end by a zinc sulphide screen. The scintillations were counted in the usual way by "
          "means of a microscope on an area of about one sq. mm. of screen. During the time of counting (5 days) … "
          "The scintillations were recorded on a chronograph tape by closing an electric circuit by hand at the "
          "instant of each scintillation.")
put("rg.paper_4_is_5pc_high", 100 * (532 / 508 - 1), "%", "532 ÷ 508 − 1; the paper: 'nearly 5 per cent. larger'",
    brief="5", source="https://zenodo.org/records/1430880/files/article.pdf",
    quote="The difference is most marked for four α particles, where the observed number is nearly 5 per cent. "
          "larger than the theoretical.")

def poisson_pmf(n, m):
    return math.exp(-m + n * math.log(m) - math.lgamma(n + 1))
exp_pois = [NI * poisson_pmf(n, mean_rg) for n in k]
put("rg.expected_poisson", exp_pois, "intervals", "2608 × e^(−x̄) x̄ⁿ ÷ n!, x̄ = 3.8715",
    brief="54.3, 210.3, 407.1, 525.3, 508.4, 393.7, 254.0, 140.5, 68.0, 29.2, 11.3, 4.0, 1.3, 0.4, 0.1")
put("rg.theoretical_printed", RG_THEORETICAL_PRINTED, "intervals",
    "Bateman's 'Theoretical values' row as printed; 12, 13, 14 print 1, 4, 1 against 1.3, 0.4, 0.1 computed")
put("ftc1.share_0", poisson_pmf(0, mean_rg), "", "e^(−3.8715)", brief="0.0208")
put("rg.bar4", [532 - exp_pois[4], math.sqrt(532)], "intervals", "532 − 508.4; √532", brief="23.6, 23.1")
within_pois = int(sum(abs(f[n] - exp_pois[n]) <= math.sqrt(f[n]) for n in range(12)))
put("rg.bars_within_root_poisson", within_pois, "of 12", "bars 0…11 with |n − expected| ≤ √n, Poisson expression",
    brief="8")
put("rg.bar4_scatter", [math.sqrt(exp_pois[4] * (1 - exp_pois[4] / NI)), math.sqrt(exp_pois[4])], "intervals",
    "√(508.4 × (1 − 508.4 ÷ 2608)); √508.4", brief="20.2, 22.5")

# simulation as on slide 14: 100 000 moments per interval, chance mean ÷ 100 000
MOM = 100_000
def binom_pmf(n, m):
    p = m / MOM
    return math.exp(math.lgamma(MOM + 1) - math.lgamma(n + 1) - math.lgamma(MOM - n + 1)
                    + n * math.log(p) + (MOM - n) * math.log1p(-p))
pb = np.array([binom_pmf(n, mean_rg) for n in k])
pvals = np.append(pb, max(0.0, 1 - pb.sum()))
rng = np.random.default_rng(SEED)
sets100k = rng.multinomial(NI, pvals, size=100_000)
avg100k = sets100k.mean(axis=0)[:15]
spread100k = sets100k.std(axis=0, ddof=1)[:15]
del sets100k
put("rg.expected_sim_100k", list(avg100k), "intervals",
    "average bars of 100 000 simulated sets of 2608 intervals (each interval Binomial(100 000, 3.8715e-5); "
    "drawn as multinomial sets, the same distribution), seed 2027")
put("rg.expected_binomial_exact", list(NI * pb), "intervals", "2608 × Binomial(100 000, 3.8715e-5) pmf (the limit of the average)")
within_sim = int(sum(abs(f[n] - avg100k[n]) <= math.sqrt(f[n]) for n in range(12)))
put("rg.bars_within_root_sim", within_sim, "of 12", "bars 0…11 with |n − simulated average| ≤ √n", brief="8")
rng = np.random.default_rng(SEED)
set1 = rng.binomial(MOM, mean_rg / MOM, NI)
set2 = rng.binomial(MOM, mean_rg / MOM, NI)
put("slide14.two_sets_bar4", [int(np.sum(set1 == 4)), int(np.sum(set2 == 4))], "intervals",
    "bar at 4 in two simulated sets of 2608 (seed 2027; the demo replays these sets)")
put("slide14.two_sets_s", [set1.std(ddof=1), set2.std(ddof=1)], "particles", "s of each simulated set")
sets = rng.binomial(MOM, mean_rg / MOM, (1000, NI))
bar4 = (sets == 4).sum(axis=1)
put("slide14.avg1000_bar4", [bar4.mean(), bar4.std(ddof=1)], "intervals",
    "bar at 4 over 1000 simulated sets: average and spread (seed 2027)", brief="508, 20", about=True)
put("slide14.avg1000_noise", bar4.std(ddof=1) / math.sqrt(1000), "intervals", "spread ÷ √1000: the ± left on the average",
    brief="0.6")
m100 = rng.binomial(MOM, 100 / MOM, NI)
put("slide14.mean100_s", m100.std(ddof=1), "particles", "s of 2608 simulated counts at mean 100 (seed 2027)", brief="10", about=True)
m16 = rng.binomial(MOM, 16 / MOM, NI)
put("slide14.mean16_s", m16.std(ddof=1), "particles", "s of 2608 simulated counts at mean 16", brief="4", about=True)

# ---- the stored sets of the demo PoissonCounts (slides 14 and 57). The demo draws
# nothing itself: it replays these. Sets: the binomial stream above, in its order
# (set1, set2, the 1000 sets, m100, m16), then, appended here and in this order only,
# a second set at 100, a second set at 16, a first and a second set at mean 1.
m100b = rng.binomial(MOM, 100 / MOM, NI)
m16b = rng.binomial(MOM, 16 / MOM, NI)
m1a = rng.binomial(MOM, 1 / MOM, NI)
m1b = rng.binomial(MOM, 1 / MOM, NI)
SIM_AVERAGED = 100_000


def sim_average(m, top):
    """Average and spread per bar of 100 000 multinomial sets of 2608 intervals at
    mean m, a fresh default_rng(2027): the route of rg.expected_sim_100k. The pmf
    is cut at `top` counts, the rest is one more cell; the cells are divided by
    their sum, because rounding can leave it a hair above 1, which numpy refuses."""
    pm_ = np.array([binom_pmf(n, m) for n in range(top + 1)])
    pv = np.append(pm_, max(0.0, 1 - pm_.sum()))
    pv = pv / pv.sum()
    draws_ = np.random.default_rng(SEED).multinomial(NI, pv, size=SIM_AVERAGED)
    return draws_.mean(axis=0)[:top + 1], draws_.std(axis=0, ddof=1)[:top + 1]


SIM = {"seed": SEED, "moments": MOM, "intervals": NI, "averaged": SIM_AVERAGED,
       "compare_from": 3, "means": [1, sig(mean_rg, 5), 16, 100], "at": []}
for m, lo, hi, top, sim_sets in (
        (1, 0, 8, 14, [m1a, m1b]),
        (mean_rg, 0, 14, 14, [set1, set2, sets[0], sets[1], sets[2]]),
        (16, 0, 34, 59, [m16, m16b]),
        (100, 60, 140, 199, [m100, m100b])):
    if m == mean_rg:
        avg_m, spread_m = avg100k, spread100k          # the line of slide 16's figure
    else:
        avg_m, spread_m = sim_average(m, top)
    bars_m = []
    for st in sim_sets:
        assert st.min() >= lo and st.max() <= hi, (m, st.min(), st.max())
        bars_m.append([int(np.sum(st == n)) for n in range(lo, hi + 1)])
        assert sum(bars_m[-1]) == NI
    # the bars compared with the average under "± √n": those the average gives at least 3 intervals
    big = [n for n in range(lo, hi + 1) if avg_m[n] >= SIM["compare_from"]]
    assert big == list(range(big[0], big[-1] + 1))
    SIM["at"].append({
        "mean": sig(m, 5), "first": lo, "sets": bars_m,
        "set_mean": [sig(st.mean(), 6) for st in sim_sets],
        "set_s": [sig(st.std(ddof=1), 6) for st in sim_sets],
        "avg": [sig(v, 6) for v in avg_m[lo:hi + 1]],
        "spread": [sig(v, 5) for v in spread_m[lo:hi + 1]],
        "compare": [big[0], big[-1]]})
S387, S1, S16, S100 = SIM["at"][1], SIM["at"][0], SIM["at"][2], SIM["at"][3]
assert S387["compare"] == [0, 11] and S387["sets"][0][4] == 537 and S387["sets"][1][4] == 512


def reach(bars_, at):
    lo_, (c0, c1) = at["first"], at["compare"]
    return int(sum(abs(bars_[n - lo_] - at["avg"][n - lo_]) <= math.sqrt(bars_[n - lo_]) for n in range(c0, c1 + 1)))


put("slide14.sets_bar4", [b[4] for b in S387["sets"]], "intervals",
    "bar at 4 in the five stored sets at mean 3.8715: set1, set2 and rows 0 to 2 of the 1000 sets (seed 2027)")
put("slide14.sets_s", S387["set_s"], "particles", "s of each of the five stored sets at mean 3.8715")
put("slide14.avg100k_bar4", [avg100k[4], spread100k[4]], "intervals",
    "bar at 4 over the 100 000 sets of rg.expected_sim_100k: average and spread between sets")
put("slide14.root_reach", [reach(RG_SUM, S387)] + [reach(b, S387) for b in S387["sets"]], "of 12",
    "bars 0…11 with |n − average of 100 000 sets| ≤ √n: the 1910 table, then the five stored sets")
put("slide14.mean100", S100["set_s"] + S100["set_mean"] + [int(m100.min()), int(m100.max())] +
    [S100["avg"][100 - 60], S100["spread"][100 - 60]], "particles; intervals",
    "mean 100: s of the two stored sets (m100, then a second set drawn after m16); their means; smallest and "
    "largest count of the first; average and spread of the bar at 100 over 100 000 multinomial sets (pmf 0…199)")
put("slide14.mean16", S16["set_s"] + [S16["avg"][16], S16["spread"][16]], "particles; intervals",
    "mean 16: s of the two stored sets (m16, then a second set); average and spread of the bar at 16 "
    "over 100 000 multinomial sets (pmf 0…59, divided by its sum)")
put("slide14.mean1", S1["set_s"] + [S1["avg"][1], S1["spread"][1]], "particles; intervals",
    "mean 1: s of the two stored sets (drawn last in the binomial stream); average and spread of the bar at 1 "
    "over 100 000 multinomial sets (pmf 0…14)")
put("slide14.mean1_bars", [v for b in S1["sets"] for v in b], "intervals",
    "mean 1: the bars 0…8 of the first stored set, then of the second")
in_1sigma = int(np.sum((m100 >= 90) & (m100 <= 110)))
put("ftc2.mean100_set", [in_1sigma, 100 * in_1sigma / NI], "of 2608, %",
    "counts from 90 to 110 in the first stored set at mean 100 (the opening state of slide 57's demo)")
in_set2 = int(sum(S100["sets"][1][n - S100["first"]] for n in range(90, 111)))
in_avg = sum(S100["avg"][n - S100["first"]] for n in range(90, 111))
put("ftc2.mean100_set2_avg", [in_set2, 100 * in_set2 / NI, 100 * in_avg / NI], "of 2608, %, %",
    "counts from 90 to 110 in the second stored set at mean 100; the share of the same counts in the "
    "average of the 100 000 sets (slide 57's demo after \"simulate\" and after \"average\")")

# share, rate, propagation
put("slide15.counts", [math.sqrt(NP), math.sqrt(532), math.sqrt(57)], "", "√10 097, √532, √57", brief="100, 23, 7.5")
put("slide17.share", [57 / NI, math.sqrt(57) / NI, 100 * 57 / NI, 100 * math.sqrt(57) / NI], "",
    "57 ÷ 2608; √57 ÷ 2608; the same in %", brief="0.0219, 0.0029, 2.19, 0.29")
put("slide17.share_full_rule", [math.sqrt(1 - 57 / NI), math.sqrt(57) / NI * math.sqrt(1 - 57 / NI)], "",
    "√(1 − share); √n ÷ N × √(1 − share)", brief="0.99, 0.0029")
put("slide18.quick", [36 / 1200 * 100, math.sqrt(36), math.sqrt(36) / 1200 * 100], "%, parts, %",
    "36 ÷ 1200; √36; √36 ÷ 1200", brief="3.00, 6, 0.50")
put("slide19.rate_slide_arith", [10097 / 19560, 100.5 / 19560], "per s", "10 097 ÷ 19 560; 100.5 ÷ 19 560",
    brief="0.5162, 0.0051")
r4, s4 = 0.5162, 0.0051
put("slide20.nudge_4digit", [1 / r4, 1 / (r4 + s4), 1 / (r4 + s4) - 1 / r4, 1 / (r4 - s4), 1 / (r4 - s4) - 1 / r4], "s",
    "from the four-digit rate 0.5162 and σ 0.0051: interval, at +σ, change, at −σ, change",
    brief="1.9372, 1.9183, −0.0189, 1.9566, 0.0194")
put("slide20.nudge_rounded_rows", [round(1 / (r4 + s4), 4) - round(1 / r4, 4), round(1 / (r4 - s4), 4) - round(1 / r4, 4)], "s",
    "the changes as differences of the four-decimal rows (1.9183 − 1.9372, 1.9566 − 1.9372)", brief="−0.0189, 0.0194")
put("slide20.nudge_sigma_005", [1 / (r4 + 0.05), 1 / (r4 - 0.05), 1 / (r4 + 0.05) - 1 / r4, 1 / (r4 - 0.05) - 1 / r4], "s",
    "σ = 0.05 at 0.5162", brief="1.766, 2.145, −0.171, 0.208")
put("slide20.nudge_rate_02", [1 / (0.2 + s4) - 1 / 0.2, 1 / (0.2 - s4) - 1 / 0.2], "s", "rate 0.2, σ 0.0051",
    brief="−0.124, 0.131")
put("ftc5.slopes", [(1 / (r4 + h) - 1 / r4) / h for h in (0.1, 0.01, 0.001)] + [-1 / r4 ** 2], "s²",
    "(interval at rate + h − interval at rate) ÷ h, h = 0.1, 0.01, 0.001; then −1 ÷ rate²", brief="−3.14, −3.68, −3.75, −3.75")
put("ftc5.sigma_interval", 3.75 * 0.0051, "s", "3.75 × 0.0051", brief="0.019")
put("ftc6.product_rule", [math.hypot(1.0, 0.5), 100 * sig_rate / rate, 100 * 0.019 / 1.937], "%",
    "√(1.0² + 0.5²); rate's relative ±; 0.019 ÷ 1.937", brief="1.1, 1.0, 1.0")
put("ftc3.root_vs_n", [100 * math.sqrt(n) / n for n in (4, 25, 100, 400, 10000)], "%", "√n ÷ n", brief="50, 20, 10, 5, 1")
put("ftc4.share_half", [math.sqrt(67) / 100, math.sqrt(0.33), math.sqrt(67) / 100 * math.sqrt(0.33)], "",
    "√67 ÷ 100; √0.33; product", brief="0.0819, 0.574, 0.047")
put("ftc7.middle_terms", [2 * a * b for a, b in ((3, 4), (3, -4), (-3, 4), (-3, -4))], "", "2 × first × second",
    brief="24, −24, −24, 24")
put("ftc10.two_counts", [57 + 203, math.sqrt(260), math.sqrt(203)], "", "57 + 203; √260; √203", brief="260, 16.1, 14")
cdf_p = sum(poisson_pmf(n, 100) for n in range(90, 111))
gauss = lambda a, b: 0.5 * (erf((b - 100) / (10 * math.sqrt(2))) - erf((a - 100) / (10 * math.sqrt(2))))
put("ftc2.mean100", [100 * cdf_p, 100 * gauss(89.5, 110.5), 100 * gauss(90, 110)], "%",
    "Poisson(100) from 90 to 110; Gaussian(100, 10) from 89.5 to 110.5; from 90 to 110", brief="70.65, 70.63, 68.3")

# dice
p6 = 1 / 6
dice = [math.comb(10, j) * p6 ** j * (1 - p6) ** (10 - j) for j in range(4)]
dice.append(1 - sum(dice))
put("slide11.shares", [100 * d for d in dice], "%", "Binomial(10, 1/6) for 0, 1, 2, 3, 4 or more doubles",
    brief="16.2, 32.3, 29.1, 15.5, 7.0")
put("slide11.tallies30", [30 * d for d in dice], "students", "30 × share", brief="4.8, 9.7, 8.7, 4.7, 2.1")
put("slide11.mean_and_scatter", [10 / 6, math.sqrt(10 * p6 * (1 - p6)), math.sqrt(10 / 6), math.sqrt(5 / 6)], "doubles",
    "10 ÷ 6; √(10 × 1/6 × 5/6); √1.67; √(5/6)", brief="1.67, 1.18, 1.29, 0.91")
put("slide11.room_totals", [v for st in (20, 30, 40, 60) for v in (st * 10 / 6, math.sqrt(st * 10 / 6))], "doubles",
    "room total and √total for 20, 30, 40, 60 students", brief="33, 6, 50, 7, 67, 8, 100, 10")
put("slide11.room_totals_binomial_sd", [math.sqrt(st * 10 * p6 * (1 - p6)) for st in (20, 30, 40, 60)], "doubles",
    "binomial scatter of the room total: √(rolls × 1/6 × 5/6)")
put("slide13.sqrt50", math.sqrt(50), "", "√50", brief="7.1")

# simulations for demos and figures (Python reference, seed 2027)
rng = np.random.default_rng(SEED)
sums = rng.normal(0, 3, 2000) + rng.normal(0, 4, 2000)
put("slide32.sim_sum_spread", sums.std(ddof=1), "", "s of 2000 sums of N(0, 3) + N(0, 4), seed 2027", brief="4.93")
# the same stream as standard normal draws, stored to four decimals for the demo
# AddInSquares, which scales them: first = σ₁ z1, second = σ₂ z2
rng = np.random.default_rng(SEED)
z1 = rng.standard_normal(2000)
z2 = rng.standard_normal(2000)
assert np.allclose(3 * z1 + 4 * z2, sums)
z1r, z2r = np.round(z1, 4), np.round(z2, 4)
put("slide32.max_abs_z", float(max(np.abs(z1r).max(), np.abs(z2r).max())), "", "largest |z| of the 2 × 2000 stored draws")
put("slide32.stored_spreads", [v for a, b in ((3, 4), (1, 1), (79, 79), (10, 1))
                               for v in ((a * z1r).std(ddof=1), (b * z2r).std(ddof=1), (a * z1r + b * z2r).std(ddof=1))],
    "", "from the stored four-decimal draws: s of the first, the second and their sum for (3, 4), (1, 1), (79, 79), (10, 1)")
assert abs((3 * z1r + 4 * z2r).std(ddof=1) - sums.std(ddof=1)) < 5e-5
rng = np.random.default_rng(SEED)
spreads = [rng.choice(speed, size=(1000, n)).mean(axis=1).std(ddof=1) for n in (1, 4, 16, 20, 100)]
put("slide38.spread_of_1000_means", spreads, "km/s",
    "1000 means of N draws with replacement, N = 1, 4, 16, 20, 100, seed 2027", brief="79.5, 39.5, 19.6, 18.0, 7.9")
# the same draws, stored for the demo MeanSpread: rng.choice(speed, …) draws places
# in the list, so the places are drawn here and the sums (÷ 10: every speed is a
# multiple of 10) and the places of the first draw of each N are kept
assert np.all(speed % 10 == 0)
rng = np.random.default_rng(SEED)
MEANS = {}
for n_, sp_ in zip((1, 4, 16, 20, 100), spreads):
    idx = rng.choice(N, size=(1000, n_))
    sums10 = (speed[idx].sum(axis=1) / 10).astype(int)
    assert abs((sums10 * 10 / n_).std(ddof=1) - sp_) < 1e-9
    MEANS[str(n_)] = {"first": [int(i) for i in idx[0]], "sums10": [int(v) for v in sums10]}
put("slide38.first_draw_n4", [speed[i] for i in MEANS["4"]["first"]], "km/s − 299 000",
    "the four values of the first draw at N = 4 (marked in the demo's upper panel)")
put("slide38.means_range_n100", [min(MEANS["100"]["sums10"]) / 10, max(MEANS["100"]["sums10"]) / 10], "km/s − 299 000",
    "smallest and largest of the 1000 means of 100 draws (the demo's zoomed axis is x̄ ± 5 × 7.9)")
rng = np.random.default_rng(SEED)
draws20 = rng.choice(speed, size=(2000, 20))
m20 = draws20.mean(axis=1)
hold = np.abs(m20 - xbar) <= s / math.sqrt(20)
put("slide39.hold", [int(hold[:50].sum()), 100 * hold.mean()], "of 50, %",
    "means of 20 draws ± s ÷ √20 that hold x̄: first 50 of 2000, and share of 2000 (seed 2027)", brief="31, 68.6")
# the demo IntervalCoverage replays these 2000 means, 50 at a time
INTERVALS20 = [int(v) for v in draws20.sum(axis=1) / 10]
assert np.allclose(np.array(INTERVALS20) * 10 / 20, m20)
hold2 = np.abs(m20 - xbar) <= 2 * s / math.sqrt(20)
per1, per2 = hold.reshape(40, 50).sum(axis=1), hold2.reshape(40, 50).sum(axis=1)
put("slide39.per_set_1", [int(v) for v in per1], "of 50",
    "intervals mean ± s ÷ √20 that hold x̄, in each of the 40 sets of 50 (the 2000 means in order)")
put("slide39.per_set_2", [int(v) for v in per2], "of 50", "the same with ± 2 s ÷ √20")
put("slide39.running_1", [int(hold[:k_].sum()) for k_ in (100, 500, 1000, 2000)], "intervals",
    "± 1: intervals that hold x̄ among the first 100, 500, 1000, 2000")
put("slide39.running_2", [int(hold2[:k_].sum()) for k_ in (50, 100, 2000)] + [100 * hold2.mean()], "intervals, %",
    "± 2: intervals that hold x̄ among the first 50, 100, 2000; the share of 2000")
put("slide39.set_ranges", [int(per1.min()), int(per1.max()), int(per2.min()), int(per2.max())], "of 50",
    "fewest and most intervals that hold x̄ in a set of 50: ± 1, then ± 2")
put("slide39.spread_of_2000_means", [m20.std(ddof=1), float(m20.min()), float(m20.max())], "km/s",
    "s of the 2000 means of 20 draws; the smallest and the largest mean")
put("slide39.gauss_expected", [50 * area(1), 50 * area(2)], "of 50", "50 × the Gaussian share within ± 1 and ± 2")
# the demo BlockMeans: the 100 runs in a shuffled order, five blocks of 20
rng = np.random.default_rng(SEED)
orders = [rng.permutation(N) for _ in range(1000)]
shuffled = np.array([speed[o].reshape(5, 20).mean(axis=1).std(ddof=1) for o in orders])
put("slide42.shuffled_means", [v for o in orders[:3] for v in speed[o].reshape(5, 20).mean(axis=1)], "km/s − 299 000",
    "the five block means of the first, second and third shuffled order (default_rng(2027).permutation(100))")
put("slide42.shuffled_scatter", list(shuffled[:3]), "km/s", "s of the five block means in the first three shuffled orders")
put("slide42.shuffled_1000", [float(np.sqrt(np.mean(shuffled ** 2))), int(np.sum(shuffled >= bs))], "km/s, of 1000",
    "1000 shuffled orders: the root mean square of the scatter of the five block means; "
    "how many reach the scatter in the order measured, 34.37")

# ---- added after the review of 22 Dec 2026 (docs/superpowers/specs/2026-12-22-course-2027-review.md)
# the reference: three values for light in air on the file's scale, and c itself
N_AIR = 1 + n_t[1]                       # green light, 0.55 µm, the table's mean temperature
AIR_REFS = [REF, C_KMS / N_AIR - 299000, C_KMS - 92 - 299000]
put("ref4.refractive_index", N_AIR, "", "Ciddor's standard air at 0.55 µm scaled to the table's mean temperature: how many "
    "times slower light is in that air than in vacuum")
put("ref4.values", AIR_REFS + [C_KMS - 299000], "km/s − 299 000",
    "734.5 (the R packages); c ÷ 1.00026882; c − 80 (Michelson's step between air and vacuum) − 12 (his correction for the "
    "expansion of screw, scale and tape, which the file's values lack); c in vacuum")
put("ref4.michelson_air", [C_KMS - 80 - 299000, C_KMS - 80 - C_KMS / N_AIR], "km/s − 299 000, km/s",
    "c − 80, Michelson's own step between air and vacuum; minus c ÷ 1.00026882",
    source="https://www.gutenberg.org/cache/epub/11753/pg11753.txt",
    quote="Hence φ should be divided by 1.00004, or the final result should be multiplied by 1.00004. This would correspond to a "
          "correction of +12 kilometers. … This correction, in kilometers, is +80. … Velocity of light in air 299864")
air_r = round(C_KMS / round(N_AIR, 5))
put("ref4.slide_air", [round(N_AIR, 5), air_r, xbar + 299000 - air_r, (xbar + 299000 - air_r) / 7.9, (xbar + 299000 - air_r) / 15.4],
    ", km/s, km/s, , ", "the slide's rounding: c ÷ 1.00027 to whole km/s; x̄ minus it; ÷ 7.9; ÷ 15.4")
put("ref4.offsets", [xbar - v for v in AIR_REFS] + [d_c], "km/s", "x̄ minus each of the four")
put("ref4.z_se", [(xbar - v) / se for v in AIR_REFS] + [d_c / se], "", "÷ (s ÷ √100) = 7.90")
put("ref4.z_blocks", [(xbar - v) / bse for v in AIR_REFS] + [d_c / bse], "", "÷ 15.37, the ± from the block means")

# a count as a sum of yes-or-no tries: the root rule from the squares rule
put("root.one_roll", [5 / 6, -1 / 6, (5 / 6) ** 2 / 6, 5 * (1 / 6) ** 2 / 6, (5 / 6) ** 2 / 6 + 5 * (1 / 6) ** 2 / 6, p6 * (1 - p6)],
    "doubles, doubles²", "one roll counted as 1 or 0: distance of a double and of no double from the mean 1/6; "
    "1/6 × (5/6)²; 5/6 × (1/6)²; their sum, the mean of the squares; 1/6 × 5/6")
put("root.ten_rolls", [10 * p6 * (1 - p6), math.sqrt(10 * p6 * (1 - p6)), math.sqrt(10 * p6)], "doubles², doubles, doubles",
    "10 × 0.1389; its root; √(10 ÷ 6)")
ch = 3.8715 / MOM
put("root.moment", [ch, 1 - ch, ch * (1 - ch), MOM * ch * (1 - ch), math.sqrt(MOM * ch * (1 - ch))], "",
    "one moment of 100 000: chance 3.8715 ÷ 100 000; 1 − chance; chance × (1 − chance); × 100 000; its root")
put("root.room_s", [math.sqrt(10 * p6 * (1 - p6)), math.sqrt(10 * p6 * (1 - p6)) / math.sqrt(2 * 29)], "doubles",
    "expected s of the counts of doubles of 30 students, and about how far it varies from room to room (÷ √(2 × 29))")

# sums of two runs: neighbours, and pairs in the first stored shuffled order (slide 42's first)
def pair_numbers(v):
    a, b = v[0::2] - v[0::2].mean(), v[1::2] - v[1::2].mean()
    return [float((a @ a + b @ b) / 49), float(2 * (a @ b) / 49), float(((a + b) ** 2).sum() / 49),
            float((a + b).std(ddof=1)), float((a @ b) / math.sqrt((a @ a) * (b @ b)))]
put("pairs.neighbours", pair_numbers(speed), "(km/s)², (km/s)², (km/s)², km/s, ",
    "the 50 pairs of runs 1+2, 3+4, …: first² + second², 2 × first × second and (first + second)² of their deviations, "
    "added over the pairs ÷ 49; the scatter of the 50 sums; r of first and second")
put("pairs.shuffled", pair_numbers(speed[orders[0]]), "(km/s)², (km/s)², (km/s)², km/s, ",
    "the same with the runs in the first stored shuffled order")
pair_sh = np.array([pair_numbers(speed[o])[3] for o in orders])
put("pairs.shuffled_1000", [float(np.sqrt(np.mean(pair_sh ** 2))), int(np.sum(pair_sh >= speed.reshape(50, 2).sum(axis=1).std(ddof=1)))],
    "km/s, of 1000", "the 1000 shuffled orders: root mean square of the scatter of the 50 sums; how many reach the neighbours' 137.0")
put("pairs.shuffled_spread", [float(pair_sh.std(ddof=1)), float(pair_sh.min()), float(pair_sh.max())] + [float(v) for v in pair_sh[1:3]],
    "km/s", "the same 1000 numbers: their s, the smallest, the largest; the second and the third order")

# the runs by day (Michelson's table)
day_names = list(dict.fromkeys(p_date))
day_of = np.array([day_names.index(d) for d in p_date])
assert np.all(np.diff(day_of) >= 0)       # the runs of a day are neighbours
by_day = [speed[day_of == j] for j in range(len(day_names))]
s_day = math.sqrt(sum(((v - v.mean()) ** 2).sum() for v in by_day) / (N - len(by_day)))
z_day = [(v.mean() - xbar) / (s_day / math.sqrt(v.size)) for v in by_day]
put("days.count", [len(by_day), min(v.size for v in by_day), max(v.size for v in by_day)], "days, runs, runs",
    "days of measuring; fewest and most runs in a day")
put("days.within_s", s_day, "km/s", "√(Σ (run − mean of its day)² ÷ (100 − 18)): the scatter within a day")
put("days.names", day_names, "1879", "the days, in order")
put("days.means", [float(v.mean()) for v in by_day], "km/s − 299 000", "mean of each day")
put("days.z", z_day, "", "(mean of the day − 852.4) ÷ (62.47 ÷ √runs)")
put("days.beyond_3", [int(sum(abs(v) > 3 for v in z_day)), int(sum(abs(v) > 1 for v in z_day))], "of 18", "days with |z| > 3; with |z| > 1")

# two measured numbers compared: the four parts of the 1910 tape
PA = [RG_PART_TOTALS[q][0] + RG_PART_TOTALS[r][0] for q, r in (("I", "II"), ("III", "IV"))]
PI_ = [RG_PART_TOTALS[q][1] + RG_PART_TOTALS[r][1] for q, r in (("I", "II"), ("III", "IV"))]
pm_ = [a / b for a, b in zip(PA, PI_)]
ps_ = [math.sqrt(a) / b for a, b in zip(PA, PI_)]
put("parts.totals", [PA[0], PI_[0], PA[1], PI_[1]], "particles, intervals", "parts I and II; parts III and IV",
    source="https://zenodo.org/records/1430880/files/article.pdf (p. 702; p. 699 for the daily move)",
    quote="For convenience the tape was measured up in four parts, the results of which are given separately in horizontal "
          "columns I. to IV. … During the time of counting (5 days), in order to correct for the decay, the polonium was moved "
          "daily closer to the screen in order that the average number of α particles impinging on the screen should be nearly constant.")
put("parts.per_interval", [pm_[0], ps_[0], pm_[1], ps_[1]], "particles per interval", "particles ÷ intervals; √particles ÷ intervals")
put("parts.diff", [pm_[0] - pm_[1], math.hypot(*ps_), (pm_[0] - pm_[1]) / math.hypot(*ps_)], "", "difference; combined ±; z, unrounded")
put("parts.slide_arith", [3.972 - 3.757, math.hypot(0.0535, 0.0555), 0.215 / 0.0771], "", "the slide's rounded steps")
put("parts.beyond", [100 * (1 - area((pm_[0] - pm_[1]) / math.hypot(*ps_))), 100 * (1 - area(2.8))], "%",
    "Gaussian share beyond |z| = 2.78 (unrounded) and beyond 2.8")
def pairing(q, r):
    a, b = RG_PART_TOTALS[q][0] + RG_PART_TOTALS[r][0], RG_PART_TOTALS[q][1] + RG_PART_TOTALS[r][1]
    return (a / b - (NP - a) / (NI - b)) / math.hypot(math.sqrt(a) / b, math.sqrt(NP - a) / (NI - b))
put("parts.other_pairings", [pairing("I", "III"), pairing("I", "IV")], "", "z of the two other ways to pair the four parts")
put("parts.each", [v for k_ in RG_PART_TOTALS for v in (RG_PART_TOTALS[k_][0] / RG_PART_TOTALS[k_][1],
                                                     math.sqrt(RG_PART_TOTALS[k_][0]) / RG_PART_TOTALS[k_][1])],
    "particles per interval", "each part I to IV: its mean and √particles ÷ intervals")
put("parts.weighted_back", (pm_[0] * PI_[0] + pm_[1] * PI_[1]) / NI, "particles per interval",
    "the two means, each times its intervals, ÷ 2608: the mean of the whole table")

# the bars of the 1910 table in their own ±, and against the expected root
dev = f - avg100k
put("rg.dev_in_own_root", list(dev[:12] / np.sqrt(f[:12])), "", "(count − average of 100 000 sets) ÷ √count, 0 to 11 particles: "
    "how many of its own bars a count lies from the line")
put("rg.dev_in_expected_root", list(dev / np.sqrt(avg100k)), "", "the same ÷ √(expected), 0 to 14 particles")
put("rg.last_three", [int(f[12:].sum()), float(np.sum(exp_pois[12:])), math.exp(-exp_pois[12])], "intervals, intervals, ",
    "12 to 14 particles together: counted; expected (Poisson's expression); the chance of no interval with 12")
put("slide26.file_against_curve", [math.sqrt(15.3), (12 - 15.3) / math.sqrt(15.3), (10 - 15.3) / math.sqrt(15.3)], "",
    "√15.3; the bins one width out, 12 and 10, in roots of the 15.3 expected")

# the blocks' factor, and the first 20 runs against the other 80 with it
factor = bs / (s / math.sqrt(20))
put("blocks.factor", [factor, 4 * factor ** 2, 7.9 * 1.95, 32.4 / 17.7], "", "34.37 ÷ 17.67; χ² of the five block means about their mean "
    "(4 degrees of freedom), whose √(χ² ÷ 4) is the same number; 7.9 × 1.95; 32.4 ÷ 17.7",
    source="https://pdg.lbl.gov/2024/reviews/rpp2024-rev-rpp-intro.pdf (section 5.2.2)",
    quote="if χ²/(N − 1) is greater than 1, but not greatly so, we still average the data, but then also … We increase our "
          "quoted error … by a scale factor S defined as S = [χ²/(N − 1)]^1/2")
put("compare.enlarged", [diff / (comb * factor), 70.7 / (24.6 * 1.95)], "", "z of the first 20 runs against the other 80 with both ± × 1.95: "
    "unrounded; from the slide's rounded numbers")
w1, w2 = 1 / se1 ** 2, 1 / se2 ** 2
put("compare.weighted", [(first.mean() * w1 + rest.mean() * w2) / (w1 + w2), 1 / math.sqrt(w1 + w2)], "km/s − 299 000, km/s",
    "the weighted mean of the two, weights 1 ÷ σ², if their ± are taken as they stand")

# the Higgs boson mass, measured twice in 2012
hm, hst, hsy = (126.0, 125.3), (0.4, 0.4), (0.4, 0.5)
ht = [math.hypot(a, b) for a, b in zip(hst, hsy)]
hw = [1 / v ** 2 for v in ht]
put("higgs2012.values", [126.0, 0.4, 0.4, 125.3, 0.4, 0.5], "GeV", "ATLAS: mass, statistical, systematic; CMS: the same",
    source="https://arxiv.org/abs/1207.7214 (Phys. Lett. B 716 (2012) 1-29) ; https://arxiv.org/abs/1207.7235 (Phys. Lett. B 716 (2012) 30)",
    quote="ATLAS: 'a measured mass of 126.0 +/- 0.4(stat) +/- 0.4(sys) GeV'; CMS: 'a fit to these signals gives a mass of "
          "125.3 +/- 0.4 (stat.) +/- 0.5 (syst.) GeV'")
put("higgs2012.totals", ht, "GeV", "√(0.4² + 0.4²); √(0.4² + 0.5²)")
put("higgs2012.z", [0.7 / math.hypot(*ht), math.hypot(0.57, 0.64), 0.7 / 0.86], "", "0.7 ÷ √(σ₁² + σ₂²), unrounded; √(0.57² + 0.64²); 0.7 ÷ 0.86")
put("higgs2012.weights", hw + [100 * w / sum(hw) for w in hw], "GeV⁻², %", "1 ÷ σ²; each ÷ their sum")
put("higgs2012.combined", [sum(w * m for w, m in zip(hw, hm)), sum(hw), sum(w * m for w, m in zip(hw, hm)) / sum(hw), 1 / math.sqrt(sum(hw))],
    ", , GeV, GeV", "Σ weight × mass; Σ weight; the weighted mean; 1 ÷ √(Σ weight)")


def combine2(m1, s1, m2, s2):
    """The weighted mean of two measurements and its σ, weights 1 ÷ σ²."""
    w1, w2 = 1 / s1 ** 2, 1 / s2 ** 2
    return [(w1 * m1 + w2 * m2) / (w1 + w2), 1 / math.sqrt(w1 + w2)]


# the demo CombineTwo: CMS's σ moved on its slider (data file p9_higgs.json)
put("combine.equal_sigma", combine2(hm[0], ht[0], hm[1], ht[0]) + [ht[0] / math.sqrt(2)], "GeV",
    "CMS's σ set to ATLAS's 0.566: the weighted mean (the midpoint), its σ; 0.566 ÷ √2", brief="125.65, 0.40, 0.40")
put("combine.cms_sigma_2", combine2(hm[0], ht[0], hm[1], 2.0) + [100 * (1 / ht[0] ** 2) / (1 / ht[0] ** 2 + 0.25)],
    "GeV, GeV, %", "CMS's σ set to 2.0: the weighted mean, its σ, ATLAS's share of the weight", brief="125.95, 0.54, 93")
put("combine.cms_sigma_02", combine2(hm[0], ht[0], hm[1], 0.2), "GeV",
    "CMS's σ set to 0.2 (the slider's lower end): the weighted mean, its σ", brief="125.38, 0.19")

# ================================================================ seminar (NumPy, seed 2027)
put("sem.ex1", [xbar, s, se, speed.std()], "km/s", "mean, std(ddof=1), ÷ √size, std()", brief="852.4, 79.01, 7.90, 78.61")
put("sem.ex2", list(bmeans) + [bs, bse, s / math.sqrt(20)], "km/s", "reshape(5, 20).mean(axis=1); std(ddof=1); ÷ √5; s ÷ √20",
    brief="909.0, 856.0, 845.0, 820.5, 831.5, 34.37, 15.37, 17.67")
rng = np.random.default_rng(SEED)
draws = rng.choice(speed, size=(10_000, 100))
put("sem.ex3_means", draws.mean(axis=1).std(ddof=1), "km/s",
    "rng = default_rng(2027); draws = rng.choice(speed, size=(10_000, 100)); draws.mean(axis=1).std(ddof=1)",
    brief="7.9", about=True)
put("sem.ex3_medians", np.median(draws, axis=1).std(ddof=1), "km/s",
    "np.median(draws, axis=1).std(ddof=1), the same draws")
rng = np.random.default_rng(SEED)
pc = rng.poisson(3.87, 2608)
put("sem.ex4_table", [counts.mean(), counts.std(ddof=1), math.sqrt(counts.mean())], "particles",
    "np.repeat(particles, intervals): mean, std(ddof=1), np.sqrt(mean)", brief="3.8715, 1.9225, 1.9676")
put("sem.ex4_poisson", [pc.mean(), pc.std(ddof=1), int(np.sum(pc == 4))], "particles, particles, intervals",
    "default_rng(2027).poisson(3.87, 2608): mean, std(ddof=1), intervals with 4")
rng = np.random.default_rng(SEED)
sim_int = 1 / rng.normal(rate, sig_rate, 100_000)
put("sem.ex5_nudge", [1 / (rate + sig_rate) - 1 / rate, 1 / (rate - sig_rate) - 1 / rate, sim_int.std()], "s",
    "unrounded rate: nudge +σ, nudge −σ; rng = default_rng(2027); (1 / rng.normal(rate, sigma_rate, 100_000)).std()",
    brief="−0.0191, 0.0195, 0.0193")
put("sem.ex5_sigma01_nudge", [1 / (rate + 0.1) - 1 / rate, 1 / (rate - 0.1) - 1 / rate], "s", "σ_rate = 0.1: nudges",
    brief="−0.314, 0.465")
x01 = rng.normal(rate, 0.1, 100_000)  # the same rng, after the line above (one script)
pcts = np.percentile(1 / x01, [16, 84])
put("sem.ex5_sigma01_percentiles", [pcts[0], pcts[1], pcts[0] - 1 / rate, pcts[1] - 1 / rate], "s",
    "np.percentile(1 / rng.normal(rate, 0.1, 100_000), [16, 84]) with the same rng, drawn after the σ = 0.0051 line; minus 1 ÷ rate", brief="1.625, 2.403, −0.312, 0.466")
pc_seeds = np.array([np.percentile(1 / np.random.default_rng(sd).normal(rate, 0.1, 100_000), [16, 84]) for sd in range(20)])
rng = np.random.default_rng(SEED)
pf = np.percentile(1 / rng.normal(rate, 0.1, 100_000), [16, 84])
put("sem.ex5_sigma01_percentiles_fresh_rng", list(pf), "s", "the same with a fresh default_rng(2027) (not drawn after the first line)")
put("sem.ex5_sigma01_seed_range", [pc_seeds[:, 0].min(), pc_seeds[:, 0].max(), pc_seeds[:, 1].min(), pc_seeds[:, 1].max()],
    "s", "range of the two percentiles over seeds 0–19")
put("sem.ex5_sigma01_std_range", [min(np.std(1 / np.random.default_rng(sd).normal(rate, 0.1, 100_000)) for sd in range(20)),
                                  max(np.std(1 / np.random.default_rng(sd).normal(rate, 0.1, 100_000)) for sd in range(20))],
    "s", "range of std() of the simulated intervals over seeds 0–19 (why the page prints percentiles)", brief="0.45, 0.46")
put("sem.ex5_sigma02_nonpositive", 100 * (1 - 0.5 * (1 + erf(rate / (0.2 * math.sqrt(2))))), "%",
    "share of N(rate, 0.2) at or below zero", brief="0.5")

# Newcomb
NEWCOMB_REF = 33.02
put("newcomb.rows", newcomb.size, "rows", "rows of newcomb.csv", brief="66")
put("newcomb.extremes", [newcomb.min(), newcomb.max()], "coded", "smallest, largest", brief="−44, 40")
nm, ns = newcomb.mean(), newcomb.std(ddof=1)
put("newcomb.all", [nm, ns, ns / math.sqrt(66), (nm - NEWCOMB_REF) / (ns / math.sqrt(66))], "coded (ns − 24 800)",
    "mean, s, s ÷ √66, z against 33.02", brief="26.21, 10.75, 1.32, −5.1")
pos = newcomb[newcomb > 0]
pm, ps = pos.mean(), pos.std(ddof=1)
put("newcomb.positive", [pos.size, pm, ps, ps / math.sqrt(pos.size), (pm - NEWCOMB_REF) / (ps / math.sqrt(pos.size))],
    "coded", "data[data > 0]: count, mean, s, s ÷ √64, z", brief="64, 27.75, 5.08, 0.64, −8.3")
rng = np.random.default_rng(SEED)
put("newcomb.boot_se", rng.choice(newcomb, size=(10_000, 66)).mean(axis=1).std(ddof=1), "coded",
    "std of 10 000 means of 66 draws with replacement, seed 2027", brief="1.32")
put("newcomb.first3", list(newcomb[:3]) + [newcomb[:3].mean()], "coded", "first three values of newcomb.csv and their mean")
put("newcomb.ref", NEWCOMB_REF, "coded", "the 'true' value on the file's scale", brief="33.02",
    source="https://vincentarelbundock.github.io/Rdatasets/doc/MASS/newcomb.html",
    quote="The given values divided by 1000 plus 24.8 give the time in millionths of a second for light to "
          "traverse a known distance. The 'true' value is now considered to be 33.02.")
t_ref = 24.8 + NEWCOMB_REF / 1000
put("newcomb.ref_time_and_vacuum_distance", [t_ref, C_KMS * 1000 * t_ref * 1e-6], "µs, m", "24.8 + 33.02 ÷ 1000; c × that time")
for d in (7442.0, 7443.73):
    t_vac = d / (C_KMS * 1000) * 1e6
    put(f"newcomb.distance_{d:g}", [t_vac, (t_vac - 24.8) * 1000, t_vac * (1 + n1_paper), (t_vac * (1 + n1_paper) - 24.8) * 1000,
                                    d / ((24.8 + nm / 1000) * 1e-6) / 1000],
        "µs, coded, µs, coded, km/s", "d ÷ c; on the file's scale; × n (Michelson's 1 + 80 ÷ 299 864); on the scale; "
        "d ÷ Newcomb's mean time (speed, the optional exercise); the distance itself is UNVERIFIED")

# ================================================================ CERN, quote, quick checks
PDG = "https://pdglive.lbl.gov/DataBlock.action?node=S126M"
put("cern.higgs", [125.09, 0.21, 0.11], "GeV", "ATLAS + CMS 2015 combined, stat, syst", brief="125.09, 0.21, 0.11",
    source=PDG + " ; https://arxiv.org/abs/1503.07589",
    quote="pdgLive (2026 release), H MASS: '125.09 ±0.21 ±0.11 … AAD 2015B LHC pp, 7, 8 TeV' (used in OUR AVERAGE "
          "125.13 ± 0.11); arXiv abstract: 'm_H = 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV'")
put("cern.pdg_average", [125.13, 0.11], "GeV", "PDG 'OUR AVERAGE', 2026 release, error includes scale factor 1.5",
    source=PDG, quote="125.13 ±0.11 OUR AVERAGE Error includes scale factor of 1.5.")
put("cern.higgs_total", [0.21 ** 2 + 0.11 ** 2, math.hypot(0.21, 0.11)], "GeV², GeV", "0.21² + 0.11²; its root",
    brief="0.0562, 0.24")
put("slide50.four_times", [0.21 / 2, 0.11, math.hypot(0.105, 0.11)], "GeV", "0.21 ÷ 2; 0.11; √(0.105² + 0.11²)",
    brief="0.105, 0.11, 0.15")
put("quote.read", "It is better to be vaguely right than exactly wrong.", "text",
    "Carveth Read, Logic: Deductive and Inductive, ch. XXII § 2; first edition June 1898 (Grant Richards)",
    source="https://www.gutenberg.org/cache/epub/18440/pg18440.txt",
    quote="Even in reasoning upon some subjects, it is a mistake to aim at an unattainable precision. "
          "It is better to be vaguely right than exactly wrong.")
put("check.answers", [math.sqrt(900), 10 / math.sqrt(25), math.hypot(6, 8), (10.0 - 11.2) / 0.3, 100 * area(2),
                      400 / 100, math.sqrt(400) / 100], "",
    "Check Yourself 1, 2, 3, 4, 6, 7 (rate, ±)", brief="30, 2, 10, −4, 95.4, 4.00, 0.20")
put("check.q5", [0.8 / 4, math.hypot(0.8 / 4, 0.6), math.hypot(0.8, 0.6), (0.8 + 0.6) / 4], "mm",
    "Check Yourself 5: 50.0 ± 0.8 (stat) ± 0.6 (syst) mm, 16 times the data: 0.8 ÷ √16; √(0.2² + 0.6²) (the answer); "
    "the total now; (0.8 + 0.6) ÷ 4 (a wrong option)", brief="0.20, 0.63, 1.0, 0.35")

# ================================================================ write
OUT.mkdir(parents=True, exist_ok=True)
DOC.parent.mkdir(parents=True, exist_ok=True)


def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


datasets = {key: {k: v for k, v in meta.items()} for key, meta in FILES.items()}
for v in datasets.values():
    v["checked"] = CHECKED
dump(OUT / "p9.json", {"week": "P9", "slug": "09-uncertainty-of-a-measurement", "checked": CHECKED,
                       "seed": SEED, "datasets": datasets, "numbers": NUM})
dump(OUT / "p9_michelson.json", {
    "source": FILES["morley"]["url"], "unit": "km/s − 299 000", "reference": REF,
    "references_air": [sig(v, 6) for v in AIR_REFS],
    "speed": [int(v) for v in speed], "expt": [int(v) for v in expt],
    "date_1879": p_date, "temperature_F": [int(v) for v in p_temp_f],
    "bins": {"start": int(edges[0]), "width": 50, "counts": [int(v) for v in hist]}})
dump(OUT / "p9_higgs.json", {
    "source": NUM["higgs2012.values"]["source"], "quote": NUM["higgs2012.values"]["quote"],
    "quantity": "mass", "unit": "GeV",
    "how": "σ = the statistical and the systematic ± added in squares; the demo CombineTwo weights each by 1 ÷ σ²",
    "measurements": [
        {"name": name, "value": m, "stat": a, "syst": b, "sigma": sig(t, 6)}
        for name, m, a, b, t in zip(("ATLAS", "CMS"), hm, hst, hsy, ht)]})


def dump_flat(path, obj):
    """Long lists on one line each: the stored draws of the demos."""
    path.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace('],"', '],\n"')
                    .replace('},"', '},\n"') + "\n", encoding="utf-8")


dump_flat(OUT / "p9_michelson_draws.json", {
    "how": "figures/src/data2027/p9_09_uncertainty_of_a_measurement.py, numpy default_rng(2027); speeds as in "
           "p9_michelson.json. means: for N = 1, 4, 16, 20, 100 the 1000 draws of N runs with replacement, one "
           "stream, N in that order: sums10 = the sum of each draw ÷ 10, first = the places (0…99) of the first "
           "draw. intervals20: a fresh stream, 2000 draws of 20 runs, the sum of each ÷ 10. blocks: a fresh stream, "
           "1000 calls of permutation(100); orders = the first three, rms = the root mean square of the scatter "
           "of the five block means of 20 over the 1000, reach = how many reach the scatter in the order measured.",
    "seed": SEED, "draws": 1000,
    "means": MEANS,
    "intervals20": {"n": 20, "sums10": INTERVALS20},
    "blocks": {"block": 20, "shuffles": 1000, "orders": [[int(i) for i in o] for o in orders[:3]],
               "rms": sig(float(np.sqrt(np.mean(shuffled ** 2))), 6), "reach": int(np.sum(shuffled >= bs))}})
dump_flat(OUT / "p9_normal_draws.json", {
    "how": "figures/src/data2027/p9_09_uncertainty_of_a_measurement.py: rng = numpy default_rng(2027); "
           "z1 = rng.standard_normal(2000); z2 = rng.standard_normal(2000), to four decimals. "
           "rng.normal(0, 3, 2000) + rng.normal(0, 4, 2000) of the same seed equals 3 z1 + 4 z2.",
    "seed": SEED, "draws": 2000,
    "z1": [float(f"{v:.4f}") for v in z1r], "z2": [float(f"{v:.4f}") for v in z2r]})
dump(OUT / "p9_rutherford.json", {
    "source": "Rutherford, Geiger, Bateman, Phil. Mag. 20 (1910) 698-707, p. 701; doi:10.1080/14786441008636955",
    "particles": list(range(15)), "intervals": RG_SUM, "parts": RG_PARTS,
    "theoretical_printed": RG_THEORETICAL_PRINTED, "interval_s": 7.5,
    "expected_poisson": [sig(v, 5) for v in exp_pois],
    "expected_sim_100k": [sig(v, 6) for v in avg100k],
    "rate": {"value": round(rate, 4), "sigma": round(sig_rate, 4), "unit": "per s",
             "how": "10 097 ÷ 19 560 and √10 097 ÷ 19 560, to the four decimals of the slide"},
    "sim": SIM})


def fmt(v):
    if isinstance(v, list):
        return ", ".join(fmt(x) for x in v)
    if isinstance(v, float):
        return f"{v:.6g}"
    return str(v)


MORLEY = ("michelson.", "slide5.", "slide6.", "slide22.z_1070_unrounded", "slide23.", "slide27.ends", "slide28.",
          "slide29.outside", "slide38.s_over", "slide38.spread", "slide39.", "slide51.", "open.", "exit.", "blocks.",
          "compare.", "rolling.", "ref4.", "pairs.", "days.", "sem.ex1", "sem.ex2", "sem.ex3")
RG = ("parts.", "rg.", "slide14.", "slide15.", "slide17.", "slide19.", "ftc1.", "ftc5.", "ftc6.", "sem.ex4", "sem.ex5")
PAPER = ("michelson.paper", "michelson.distance", "michelson.light_path", "michelson.temp", "air.n_minus_1_from_paper",
         "air.c_over_n_paper", "air.c_minus_michelson", "blocks.date_spans", "blocks.boundaries")


def provenance(name):
    if name.startswith(PAPER):
        return "Michelson's table and text (Gutenberg #11753)"
    if name.startswith("newcomb."):
        return "newcomb.csv"
    if name.startswith(MORLEY):
        return "morley.csv"
    if name.startswith(RG) or name == "slide20.nudge_4digit":
        return "1910 table (rate 10 097 ÷ 19 560)"
    return "arithmetic on the brief's stated inputs"


lines = []
for name, e in NUM.items():
    src = e.get("source", "computed (script)")
    if "source" not in e:
        src = "computed: " + provenance(name)
    ag = "" if "agrees" not in e else ("yes" if e["agrees"] else "**no**")
    lines.append(f"| `{name}` | {fmt(e['value'])} | {e['unit']} | {e['how']} | {src} | {e.get('brief', '')} | {ag} |")
disagree = [(n, e) for n, e in NUM.items() if e.get("agrees") is False]

ds_rows = [f"| {k} | {m['url']} | {m['licence']} | {m['bytes']} | {m['rows']} | `{m['sha256']}` |" for k, m in FILES.items()]
doc = DOC_HEAD = (DOC.read_text(encoding="utf-8").split("<!-- generated -->")[0]
                  if DOC.exists() else "# P9 numbers\n\n")
doc += "<!-- generated -->\n\n## Data sets (generated)\n\n| Key | Address | Licence | Bytes | Rows | SHA-256 |\n|--|--|--|--|--|--|\n"
doc += "\n".join(ds_rows)
doc += ("\n\n## Every number (generated)\n\n| Name | Value | Unit | How | From | Brief | Agrees |\n"
        "|--|--|--|--|--|--|--|\n" + "\n".join(lines))
doc += "\n\n## Disagrees with the brief, as flagged by the script (generated)\n\n"
doc += "\n".join(f"- `{n}`: computed {fmt(e['value'])}, brief {e['brief']} ({e['how']})" for n, e in disagree) + "\n"
DOC.write_text(doc, encoding="utf-8")

for name, e in NUM.items():
    flag = "" if e.get("agrees", True) else "   <-- differs from brief " + e["brief"]
    print(f"{name:40s} {fmt(e['value'])} {e['unit']}{flag}")
print(f"\n{len(NUM)} numbers, {len(disagree)} differ from the brief")
