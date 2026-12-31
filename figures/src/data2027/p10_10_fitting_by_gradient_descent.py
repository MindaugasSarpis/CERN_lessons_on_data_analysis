"""P10 · Fitting by Gradient Descent: every number of the deck, its demos,
its machine check and its seminar, computed from the files at their public
addresses.

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p10_10_fitting_by_gradient_descent.py

Downloads go to ~/claude_sessions/data-cache/course2027/p10/ (outside the
repository). Each file is checked against the SHA-256 recorded on
17 December 2026; a file that changed stops the script, so a number never
moves without someone looking. Output, in lectures/content/data2027/:

    p10.json               name -> {value, unit, how[, source, quote]}
    p10_yearly_means.json  the yearly means of Vilnius, three decimals
    p10_planets.json       the eight planets, from the per-planet pages

Brief: docs/superpowers/specs/2027-briefs/P10-10-fitting-by-gradient-descent.md
Report: docs/research/2027/P10-numbers.md
"""

from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy
from scipy import optimize, stats

REPO = Path(__file__).resolve().parents[3]
CACHE = Path.home() / "claude_sessions" / "data-cache" / "course2027" / "p10"
OUT = REPO / "lectures" / "content" / "data2027"
ACCESSED = "2026-12-17"
UA = "Mozilla/5.0 (course-data-script)"

NASA = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/"
PLANETS = ["mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"]

# key: (address, file in the cache, sha256 on 17 Dec 2026, bytes)
SOURCES = {
    "vilnius": (
        "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv",
        "LH000026730.csv",
        "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071",
        6119696,
    ),
    "ghcnd_readme": (
        "https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt",
        "ghcnd_readme.txt",
        None,
        None,
    ),
    "noaa_record": (
        "https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml",
        "pages/noaa_C00861.xml",
        None,
        None,
    ),
    "co2": (
        "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv",
        "co2_mm_mlo.csv",
        "163cadae3baa6dec7d3ae066108b50d1018a78447b1b6fc2b6e3936465549d16",
        38821,
    ),
    "exoplanets": (
        "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_name,hostname,pl_orbper,"
        "pl_orbsmax,st_mass,discoverymethod+from+pscomppars&format=csv",
        "pscomppars.csv",
        "ba9baeec4c7f3093f6aec015e2eaf43d14e863fa593bb3e88cfa792d1af07df4",
        478297,
    ),
    "factsheet_index": (NASA, "pages/factsheet_index.html", None, None),
    "fact_notes": (NASA + "fact_notes.html", "pages/fact_notes.html", None, None),
    "nasa_media": ("https://www.nasa.gov/nasa-brand-center/images-and-media/", "pages/nasa_media_policy.html", None, None),
    "minuit2": ("https://root.cern/doc/master/Minuit2Page.html", "pages/minuit2page.html", None, None),
    "iminuit_home": ("https://scikit-hep.org/iminuit/", "pages/iminuit_home.html", None, None),
    "iminuit_reference": ("https://scikit-hep.org/iminuit/reference.html", "pages/iminuit_reference.html", None, None),
    "james_roos": ("https://api.crossref.org/works/10.1016/0010-4655(75)90039-9", "pages/james_roos_crossref.json", None, None),
    "box1979": ("https://api.crossref.org/works/10.1016/B978-0-12-438150-6.50018-2", "pages/box1979_crossref.json", None, None),
    "pypi_iminuit": ("https://pypi.org/pypi/iminuit/json", "pages/pypi_iminuit.json", None, None),
    "3b1b": ("https://www.3blue1brown.com/faq", "pages/3b1b_faq.html", None, None),
    "wiki_box": ("https://en.wikipedia.org/wiki/All_models_are_wrong", "pages/wiki_all_models.html", None, None),
    "exo_ack": ("https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html", "pages/exo_acknowledge.html", None, None),
    "exo_doi": ("https://exoplanetarchive.ipac.caltech.edu/docs/doi.html", "pages/exo_doi.html", None, None),
}
for _p in PLANETS:
    SOURCES[_p] = (NASA + _p + "fact.html", f"pages/{_p}fact.html", None, None)

# The SHA-256 of the files recorded on 17 Dec 2026 that are not in SOURCES
# above (web pages): filled in from SHA_PAGES so the table stays readable.
SHA_PAGES = json.loads((Path(__file__).with_name("p10_sources_sha256.json")).read_text())
for _k, _v in SHA_PAGES.items():
    _a, _f, _s, _b = SOURCES[_k]
    SOURCES[_k] = (_a, _f, _v["sha256"], _v["bytes"])


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch(key: str) -> Path:
    """The cached file, downloaded first if missing, checked against its SHA-256."""
    address, name, digest, size = SOURCES[key]
    path = CACHE / name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(address, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    got = sha256(path)
    if digest is not None and got != digest:
        sys.exit(f"{key}: {path} has sha256 {got}, recorded {digest} on {ACCESSED}. "
                 "The source changed: look at it, then record the new checksum.")
    return path


def page_text(key: str) -> str:
    raw = fetch(key).read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw)).split())


def norm(s: str) -> str:
    return " ".join(s.replace("’", "'").split())


# ---------------------------------------------------------------- registry
NUM: dict[str, dict] = {}


def put(name, value, unit, how, **extra):
    if name in NUM:
        raise KeyError(f"duplicate number {name}")
    if isinstance(value, (np.floating, np.integer)):
        value = value.item()
    if isinstance(value, list):
        value = [v.item() if isinstance(v, (np.floating, np.integer)) else v for v in value]
    NUM[name] = {"value": value, "unit": unit, "how": how, **extra}


def quote(name, key, text, note="", value=None, unit=""):
    """A published fact: the quoted line must stand on the cached page."""
    page = norm(page_text(key)) if not SOURCES[key][1].endswith(".txt") else norm(fetch(key).read_text())
    if norm(text) not in page:
        sys.exit(f"{name}: the quoted line is not on {SOURCES[key][0]}:\n{text}")
    put(name, value if value is not None else text, unit, note or "quoted from the source, opened on " + ACCESSED,
        source=SOURCES[key][0], quote=text)


def r(x, nd):
    return round(float(x), nd)


def dec(frac: Fraction, nd: int) -> float:
    """Round an exact fraction half up to nd decimals (the digits printed on a slide)."""
    q = Decimal(frac.numerator) / Decimal(frac.denominator)
    return float(q.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))


def fit_line(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    xm, ym = x.mean(), y.mean()
    sxx = ((x - xm) ** 2).sum()
    a = ((x - xm) * (y - ym)).sum() / sxx
    b = ym - a * xm
    d = y - (a * x + b)
    s = (d ** 2).sum()
    sig_i = math.sqrt(s / (n - 2))
    sig_a = sig_i / math.sqrt(sxx)
    sig_b = sig_i * math.sqrt((x ** 2).sum() / (n * sxx))
    return dict(a=a, b=b, S=s, sig_i=sig_i, sig_a=sig_a, sig_b=sig_b, sxx=sxx, n=n, d=d, z=a / sig_a)


# ================================================================ Vilnius
def vilnius():
    path = fetch("vilnius")
    with open(path, newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        rows = [dict(zip(header, row)) for row in reader]
    raw_lines = path.read_text().splitlines()
    put("vilnius_bytes", path.stat().st_size, "bytes", "size of the downloaded file")
    put("vilnius_rows", len(rows), "rows", "data rows of the CSV (header not counted)")
    put("vilnius_columns", len(header), "columns", "columns of the CSV header")
    put("vilnius_first_date", rows[0]["DATE"], "", "DATE of the first row")
    put("vilnius_last_date", rows[-1]["DATE"], "", "DATE of the last row")
    put("vilnius_row_verbatim_2024_07_01",
        next(l for l in raw_lines if '"2024-07-01"' in l), "", "the line of 1 July 2024 as it stands in the file")

    tavg = [rw for rw in rows if rw["TAVG"].strip()]
    put("tavg_rows", len(tavg), "rows", "rows with a TAVG value")
    attrs = [rw["TAVG_ATTRIBUTES"].split(",") for rw in tavg]
    put("tavg_quality_flags", sum(1 for a in attrs if a[1].strip()), "rows",
        "TAVG rows with a quality flag (second attribute) set")
    put("tavg_mflag_H_rows", sum(1 for a in attrs if a[0] == "H"), "rows",
        "TAVG rows whose first attribute is H (average of hourly values)")
    src = [(rw["DATE"], rw["TAVG_ATTRIBUTES"].split(",")[2]) for rw in tavg]
    last_r = max(d for d, s in src if s == "r")
    first_S_from_1994 = min(d for d, s in src if s == "S" and d >= "1994")
    s_1992 = sum(1 for d, s in src if s == "S" and d.startswith("1992"))
    s_before_1994 = sum(1 for d, s in src if s == "S" and d < "1994")
    put("tavg_source_last_r", last_r, "", "last DATE whose TAVG source (third attribute) is r")
    put("tavg_source_first_S_from_1994", first_S_from_1994, "", "first DATE in 1994 or later with source S")
    put("tavg_source_S_days_1992", s_1992, "days", "TAVG days of 1992 with source S")
    put("tavg_source_S_days_before_1994", s_before_1994, "days", "TAVG days before 1994 with source S")
    put("tavg_sources", sorted({s for _, s in src}), "", "TAVG source letters present")
    for col in ("TMAX", "TMIN"):
        cs = [(rw["DATE"], rw[col + "_ATTRIBUTES"].split(",")[2]) for rw in rows if rw[col].strip()]
        put(f"{col.lower()}_source_last_r", max(d for d, s in cs if s == "r"), "", f"last DATE whose {col} source is r")
        put(f"{col.lower()}_source_first_E_from_1994", min(d for d, s in cs if s == "E" and d >= "1994"), "",
            f"first DATE in 1994 or later whose {col} source is E")
        put(f"{col.lower()}_source_E_before_1994", [sum(1 for d, s in cs if s == "E" and d < "1994"),
            min(d for d, s in cs if s == "E"), max(d for d, s in cs if s == "E" and d < "1994")], "days, first, last",
            f"{col} days with source E before 1994: count, first and last date")
        put(f"{col.lower()}_sources_from_1994", {k: sum(1 for d, s in cs if s == k and d >= "1994") for k in sorted({s for _, s in cs})},
            "days", f"{col} days from 1994 on, by source letter")

    # ---- yearly means
    vals = defaultdict(list)
    for rw in tavg:
        vals[int(rw["DATE"][:4])].append(int(rw["TAVG"]))
    first, last = int(rows[0]["DATE"][:4]), int(rows[-1]["DATE"][:4])
    put("years_with_values", len(vals), "years", "calendar years with at least one TAVG value")
    put("years_without_values", [y for y in range(first, last + 1) if y not in vals], "",
        "years between the first and last year of the file with no TAVG value")
    counted = sorted(y for y, v in vals.items() if len(v) >= 350 and y <= 2024)
    put("years_counted", len(counted), "years", "years up to 2024 with at least 350 TAVG values")
    put("years_counted_first_last", [counted[0], counted[-1]], "", "first and last counted year")
    put("years_under_360_days", {str(y): len(v) for y, v in sorted(vals.items()) if len(v) < 360}, "days",
        "years with fewer than 360 TAVG values, and their counts")
    put("complete_1961_2024", all(y in counted for y in range(1961, 2025)), "",
        "every year 1961-2024 has at least 350 values")
    have_2024 = {rw["DATE"] for rw in tavg if rw["DATE"].startswith("2024")}
    missing_2024 = []
    d = date(2024, 1, 1)
    while d.year == 2024:
        if d.isoformat() not in have_2024:
            missing_2024.append(d.isoformat())
        d += timedelta(days=1)
    put("missing_days_2024", missing_2024, "", "dates of 2024 without TAVG")
    n24, s24 = len(vals[2024]), sum(vals[2024])
    put("days_2024", n24, "days", "TAVG values in 2024")
    put("sum_2024_tenths", s24, "tenths of °C", "sum of TAVG in 2024")
    put("mean_2024_tenths", dec(Fraction(s24, n24), 2), "tenths of °C", "sum ÷ days, two decimals")
    for y in (1941, 2025, 1883):
        put(f"days_{y}", len(vals[y]), "days", f"TAVG values in {y}")

    exact = {y: Fraction(sum(v), 10 * len(v)) for y, v in vals.items()}
    means3 = {y: dec(exact[y], 3) for y in counted}
    put("mean_1883_incomplete", dec(exact[1883], 2), "°C", "mean of the 59 values of 1883 ÷ 10")
    put("mean_2025_incomplete", dec(exact[2025], 2), "°C", "mean of the values of 2025 (to the last date) ÷ 10")

    # derived table for the demos (StartYear, opening figure)
    yrs = list(range(1961, 2025))
    OUT.mkdir(parents=True, exist_ok=True)
    table = {
        "about": "Yearly mean of TAVG ÷ 10, Vilnius LH000026730 (NOAA GHCN-Daily), years with >= 350 days; "
                 "three decimals, the digits printed on the slides; every P10 fit is computed from these.",
        "source": SOURCES["vilnius"][0], "sha256": SOURCES["vilnius"][2], "accessed": ACCESSED,
        "unit": "°C",
        "years": yrs, "days": [len(vals[y]) for y in yrs], "means": [means3[y] for y in yrs],
        "all_counted": {"years": counted, "days": [len(vals[y]) for y in counted], "means": [means3[y] for y in counted]},
        "four": {"years": [2021, 2022, 2023, 2024], "means": [dec(exact[y], 2) for y in (2021, 2022, 2023, 2024)]},
    }
    (OUT / "p10_yearly_means.json").write_text(json.dumps(table, ensure_ascii=False, indent=1) + "\n")
    return rows, vals, exact, means3, counted


# ================================================================ Part 1
def part1(exact):
    four = [dec(exact[y], 2) for y in (2021, 2022, 2023, 2024)]
    y = np.array(four)
    put("four_values", four, "°C", "yearly means 2021-2024 at two decimals")
    put("four_sum", r(y.sum(), 2), "°C", "sum of the four")
    mu_hat = y.sum() / 4
    put("four_mean", r(mu_hat, 4), "°C", "sum ÷ 4")

    def S(mu):
        return float(((y - mu) ** 2).sum())

    def dS(mu):
        return float(-2 * (y - mu).sum())

    for mu, tag in ((8, "8"), (8.5, "8_5"), (mu_hat, "mean"), (9, "9")):
        put(f"four_misses_mu_{tag}", [r(v, 3) for v in y - mu], "°C", f"d_i = y_i − μ at μ = {mu:g}")
        put(f"four_sum_misses_mu_{tag}", r((y - mu).sum(), 3) + 0.0, "°C", "Σ d_i")
        put(f"four_squares_mu_{tag}", [r(v, 6) for v in (y - mu) ** 2], "°C²", "d_i²")
        put(f"four_S_mu_{tag}", r(S(mu), 6), "°C²", "S = Σ d_i²")
        put(f"four_dSdmu_mu_{tag}", r(dS(mu), 4), "°C² per °C", "dS/dμ = −2 Σ d_i")
    put("four_S_min", r(S(mu_hat), 5), "°C²", "S at the mean; S(μ) = S_min + 4 (μ − mean)²")
    # the sum of the sizes against the sum of the squares; S measured from its lowest point
    sizes = {f"{m:g}": [r(abs(y - m).sum(), 3), r(S(m), 4)] for m in (7.55, 8, 8.095, 8.46, 8.5)}
    put("four_sizes_and_squares", sizes, "°C, °C²", "μ: Σ |d_i| and Σ d_i²")
    rise = {f"{m:g}": [r(S(m), 4), r(S(m) - S(mu_hat), 4), r(4 * (m - mu_hat) ** 2, 4)] for m in (7.55, 8, 8.5)}
    put("four_rise_from_lowest", rise, "°C²", "μ: S(μ), S(μ) − S_min, 4 (μ − 8.095)²")
    for h in (1, 0.1, 0.01, 0.001):
        put(f"four_nudge_S_h_{h:g}", r(S(8 + h), 6), "°C²", f"S(8 + {h:g})")
        put(f"four_nudge_rate_h_{h:g}", r((S(8 + h) - S(8)) / h, 4), "°C² per °C",
            f"(S(8 + h) − S(8)) ÷ h, h = {h:g}; differs from the tangent −0.76 by 4h")
    d4 = round(9.32 - 8, 2)
    put("one_term_nudge_2024", r(((d4 - 0.01) ** 2 - d4 ** 2) / 0.01, 4), "°C² per °C",
        "((1.32 − 0.01)² − 1.32²) ÷ 0.01 = −2 d + h")
    put("four_terms_minus2d_mu_8", [r(-2 * v, 2) for v in y - 8], "°C² per °C", "−2 d_i at μ = 8")

    # descent from 5
    put("descent_first_slope", r(dS(5), 4), "°C² per °C", "dS/dμ at μ = 5")
    for eta, n in ((0.1, 5), (0.125, 1), (0.2, 5), (0.25, 4), (0.3, 4), (0.01, 5)):
        mu, path, slopes = 5.0, [], []
        for _ in range(n):
            g = dS(mu)
            slopes.append(r(g, 4))
            mu = mu - eta * g
            path.append(r(mu, 4))
        put(f"descent_eta_{eta:g}_path", path, "°C", f"μ ← μ − η dS/dμ from 5, η = {eta:g}, {n} steps")
        put(f"descent_eta_{eta:g}_slopes", slopes, "°C² per °C", "dS/dμ before each step")
        put(f"descent_eta_{eta:g}_gap_factor", r(1 - 8 * eta, 4), "", "1 − 8η: each step multiplies the gap to the mean by it")
    put("descent_eta_limit", 2 / 8, "", "the steps settle for η below 2 ÷ 8 (|1 − 8η| < 1)")
    # quick check of slide 16 and Check Yourself 1
    for vals_, tag in (([1, 2, 6], "123"), ([2, 4, 9], "249")):
        v = np.array(vals_, float)
        put(f"quickcheck_{tag}_mean", r(v.mean(), 4), "", f"mean of {vals_}")
        put(f"quickcheck_{tag}_S_at_mean", r(((v - v.mean()) ** 2).sum(), 4), "", "S at the mean")
    put("quickcheck_123_S_at_2", 17.0, "", "S at 2 for 1, 2, 6: 1 + 0 + 16")
    return mu_hat


# ================================================================ Part 2
def part2(means3, exact):
    years = list(range(2015, 2025))
    y = np.array([means3[t] for t in years])
    x = np.arange(10.0)
    put("ten_values", [means3[t] for t in years], "°C", "yearly means 2015-2024, three decimals")
    put("ten_sum", r(y.sum(), 3), "°C", "Σ y")
    put("ten_mean", r(y.mean(), 4), "°C", "Σ y ÷ 10")
    put("ten_sum_x", r(x.sum(), 3), "", "Σ x, x = year − 2015")
    put("ten_sum_x2", r((x ** 2).sum(), 3), "", "Σ x²")
    put("ten_sxx", r(((x - 4.5) ** 2).sum(), 3), "", "Σ (x − 4.5)²")
    put("ten_sum_xy", r((x * y).sum(), 3), "", "Σ x y")
    L = fit_line(x, y)
    put("line_a", r(L["a"], 5), "°C per year", "least squares, closed form, on the three-decimal means")
    put("line_a_per_decade", r(10 * L["a"], 3), "°C per decade", "â × 10")
    put("line_b", r(L["b"], 4), "°C", "b̂, the line in 2015")
    put("line_S", r(L["S"], 4), "°C²", "S at the best line")
    put("line_at_mid", r(L["b"] + L["a"] * 4.5, 4), "°C", "b̂ + â × 4.5")
    put("line_sxy", r(((x - 4.5) * (y - y.mean())).sum(), 4), "°C", "Σ (x − 4.5)(y − mean): â = this ÷ 82.5")
    S_flat = float(((y - y.mean()) ** 2).sum())
    put("flat_S", r(S_flat, 4), "°C²", "S of the flat line at the mean")
    put("five_year_means", [r(y[:5].mean(), 4), r(y[5:].mean(), 4)], "°C", "means of 2015-2019 and 2020-2024")
    put("five_year_rate", r((y[5:].mean() - y[:5].mean()) / 5, 4), "°C per year", "difference ÷ 5 years")
    put("change_2020_2021", r(y[6] - y[5], 3), "°C", "2021 − 2020")
    put("rate_2021_2024", r((y[9] - y[6]) / 3, 4), "°C per year", "(2024 − 2021) ÷ 3")

    def S(a, b):
        return float(((y - (a * x + b)) ** 2).sum())

    def grad(a, b):
        d = y - (a * x + b)
        return float(-2 * (d * x).sum()), float(-2 * d.sum())

    for (a, b), tag in (((0, 8), "A"), ((0.2, 7.5), "B"), ((0.1, 7.5), "C")):
        d = y - (a * x + b)
        ga, gb = grad(a, b)
        put(f"trial_{tag}_S", r(S(a, b), 4), "°C²", f"S of the line a = {a}, b = {b}")
        put(f"trial_{tag}_misses", [r(v, 3) for v in d], "°C", "d_i = y_i − (a x_i + b)")
        put(f"trial_{tag}_sum_d", r(d.sum(), 4), "°C", "Σ d_i")
        put(f"trial_{tag}_sum_dx", r((d * x).sum(), 4), "°C", "Σ d_i x_i")
        put(f"trial_{tag}_dSda", r(ga, 4), "°C² per (°C per year)", "∂S/∂a = −2 Σ d_i x_i")
        put(f"trial_{tag}_dSdb", r(gb, 4), "°C² per °C", "∂S/∂b = −2 Σ d_i")
    dB = y - (0.2 * x + 7.5)
    put("trial_B_miss_2021", r(dB[6], 3), "°C", "line B's miss of 2021")
    put("trial_B_miss_2021_squared", r(dB[6] ** 2, 3), "°C²", "its square")
    put("trial_C_f9", r(0.1 * 9 + 7.5, 3), "°C", "f(9) of a = 0.1, b = 7.5")
    put("trial_C_miss_2024", r(y[9] - 8.4, 3), "°C", "2024 − 8.4")
    put("one_year_2024_dSda", r(-2 * (y[9] - 8) * 9, 4), "", "−2 × d × x for 2024 at (0, 8)")
    dd = y[9] - 8
    put("one_year_2024_nudge", r(((dd - 0.01 * 9) ** 2 - dd ** 2) / 0.01, 4), "",
        "((d − 9h)² − d²) ÷ h, h = 0.01: the nudge of a, 2024's term")
    put("one_year_2024_nudge_0.001", [r(((dd - 0.001 * 9) ** 2 - dd ** 2) / 0.001, 3), r(-18 * dd + 81 * 0.001, 3)], "",
        "((d − 9h)² − d²) ÷ h and −18 d + 81 h, h = 0.001")
    dA = y - 8
    put("trial_A_dx", [r(v, 3) for v in dA * x], "°C", "d_i x_i at (0, 8); their sum is trial_A_sum_dx")
    put("trial_A_dx_without_2024", r((dA * x)[:9].sum(), 3), "°C", "the sum of the first nine")
    for h in (0.1, 0.01, 0.001):
        put(f"nudge_a_S_h_{h:g}", r(S(h, 8), 4), "°C²", f"S(0 + {h:g}, 8)")
        put(f"nudge_a_rate_h_{h:g}", r((S(h, 8) - S(0, 8)) / h, 4), "",
            "(S(h, 8) − S(0, 8)) ÷ h; differs from ∂S/∂a by 285 h")
    put("nudge_b_rate_h_0.001", r((S(0, 8.001) - S(0, 8)) / 0.001, 4), "",
        "(S(0, 8.001) − S(0, 8)) ÷ 0.001; differs from ∂S/∂b by 10 h")
    ga0, _ = grad(0, 8)
    a_cut = -ga0 / (2 * 285)
    put("cut_b8_a_min", r(a_cut, 4), "°C per year", "lowest S along a with b = 8: −(∂S/∂a) ÷ (2 Σx²)")
    put("cut_b8_S_min", r(S(a_cut, 8), 4), "°C²", "S there")

    # gradient descent
    def descend(a, b, eta, n):
        out = [(a, b, S(a, b))]
        for _ in range(n):
            ga, gb = grad(a, b)
            a, b = a - eta * ga, b - eta * gb
            out.append((a, b, S(a, b)))
        return out

    P = descend(0.0, 8.0, 0.003, 600)
    for k in (1, 2, 3, 10, 100, 500):
        put(f"gd_step_{k}", [r(P[k][0], 4), r(P[k][1], 4), r(P[k][2], 4)], "°C per year, °C, °C²",
            f"(a, b, S) after {k} steps, η = 0.003, from (0, 8)")
    conv = next(k for k, (a, b, _) in enumerate(P) if abs(a - L["a"]) < 0.0005 and abs(b - L["b"]) < 0.005)
    put("gd_steps_to_converge", conv, "steps",
        "first step with a within 0.0005 °C per year and b within 0.005 °C of the best line, η = 0.003")
    put("gd_sums_to_converge", 2 * conv, "sums", "two sums (the two partial derivatives) per step")
    H = np.array([[2 * (x ** 2).sum(), 2 * x.sum()], [2 * x.sum(), 2 * 10]])
    ev = np.sort(np.linalg.eigvalsh(H))[::-1]
    put("hessian_eigenvalues", [r(ev[0], 3), r(ev[1], 4)], "", "eigenvalues of [[2Σx², 2Σx], [2Σx, 2N]]: across and along the valley")
    put("eta_limit_line", r(2 / ev[0], 6), "", "2 ÷ the larger eigenvalue")
    put("eta_limit_ratio", r(0.25 / (2 / ev[0]), 2), "", "0.25 ÷ (2 ÷ 584.35)")
    put("eta_limit_ratio_rounded", r(0.25 / 0.0034, 1), "", "0.25 ÷ 0.0034 as printed on slide 34")
    put("eigen_ratio", r(ev[0] / ev[1], 2), "", "584.35 ÷ 5.647 (a in °C per year)")
    xc = x - 4.5
    put("hessian_centred", [r(2 * (xc ** 2).sum(), 3), 20.0], "", "with x counted from the middle year: 2 Σ(x − 4.5)², 2N")
    P35 = descend(0.0, 8.0, 0.0035, 200)
    put("gd_eta_0.0035_S_over_1000_step", next(k for k, p in enumerate(P35) if p[2] > 1000), "step",
        "first step with S > 1000, η = 0.0035")
    P4 = descend(0.0, 8.0, 0.004, 50)
    put("gd_eta_0.004_excess_over_100_step", next(k for k, p in enumerate(P4) if p[2] - L["S"] > 100), "step",
        "first step with S − S_min > 100, η = 0.004")
    for (a0, b0), tag, n in (((0.3, 7.5), "0.3_7.5", 3), ((-0.1, 8.5), "-0.1_8.5", 1), ((-0.05, 8.55), "-0.05_8.55", 3)):
        ga, gb = grad(a0, b0)
        put(f"start_{tag}_S", r(S(a0, b0), 3), "°C²", f"S at ({a0}, {b0})")
        put(f"start_{tag}_grad", [r(ga, 3), r(gb, 3)], "", "(∂S/∂a, ∂S/∂b)")
        Q = descend(a0, b0, 0.003, n)
        put(f"start_{tag}_steps", [[r(q[0], 4), r(q[1], 4)] for q in Q[1:]], "", f"(a, b) after steps 1-{n}, η = 0.003")
    # one year per step
    a, b = 0.0, 8.0
    hist = []
    for k in range(1, 5001):
        i = (k - 1) % 10
        d = y[i] - (a * x[i] + b)
        a, b = a + 0.001 * 2 * d * x[i], b + 0.001 * 2 * d
        hist.append((a, b, S(a, b)))
    put("sgd_step_500", [r(v, 4) for v in hist[499]], "", "(a, b, S) after 500 one-year steps, η = 0.001, years in order")
    put("sgd_step_5000", [r(v, 4) for v in hist[4999]], "", "(a, b, S) after 5000 one-year steps")
    last_pass = [h[2] for h in hist[4990:5000]]
    put("sgd_last_pass_S_range", [r(min(last_pass), 4), r(max(last_pass), 4)], "°C²", "lowest and highest S within the last pass (steps 4991-5000)")
    # Minuit is computed in cern(); return what it needs
    return x, y, L, S_flat


def left_out(x, y, deg):
    """The miss of each point when the polynomial is fitted to the others."""
    out = []
    for i in range(len(x)):
        keep = np.arange(len(x)) != i
        p = np.polynomial.Polynomial.fit(x[keep], y[keep], deg, domain=[x.min(), x.max()])
        out.append(float(y[i] - p(x[i])))
    return np.array(out)


def longest_run(d):
    """The longest stretch of misses on one side: length, first and last index."""
    best = (0, 0, 0)
    start = 0
    for i in range(len(d)):
        if i and (d[i] > 0) != (d[i - 1] > 0):
            start = i
        if i - start + 1 > best[0]:
            best = (i - start + 1, start, i)
    return best


def run_at_least(k, n):
    """Share of n fair tosses with k or more in a row on one side."""
    state = [0.0] * k          # state[j]: the present run has j tosses, no run of k yet
    state[1 if k > 1 else 0] = 1.0
    done = 1.0 if k == 1 else 0.0
    for _ in range(n - 1):
        new = [0.0] * k
        for j in range(1, k):
            new[1] += state[j] / 2
            if j + 1 == k:
                done += state[j] / 2
            else:
                new[j + 1] += state[j] / 2
        state = new
    return done


def falls(x, y):
    """The fall of χ² when the slope, then a term c x², is added, each year
    independent; then with neighbouring years alike: divided by (1 + r) ÷ (1 − r),
    and from least squares with the correlation r^|t − t'| written in (r and σ_i
    from the line's misses)."""
    n = len(x)
    u = (x - x.mean()) / (x.max() - x.min())
    F = fit_line(x, y)
    rho = float((F["d"][:-1] * F["d"][1:]).sum() / (F["d"] ** 2).sum())
    out = []
    for corr in (np.eye(n), rho ** np.abs(x[:, None] - x[None, :])):
        W = np.linalg.inv(corr)
        S = []
        for deg in (0, 1, 2):
            X = np.vander(u, deg + 1, increasing=True)
            e = y - X @ np.linalg.solve(X.T @ W @ X, X.T @ W @ y)
            S.append(float(e @ W @ e))
        s2 = S[1] / (n - 2)
        out.append([(S[0] - S[1]) / s2, (S[1] - S[2]) / s2])
    k = (1 + rho) / (1 - rho)
    return dict(r=rho, plain=out[0], divided=[v / k for v in out[0]], fitted=out[1])


def line_checks(means3, counted, Fall, step):
    """Does a straight line describe each window? Pulls inside ± 1, the longest
    run on one side, the fall of χ² when a term c x² is added."""
    corr = {t: (v - step if t >= 1994 else v) for t, v in means3.items()}
    table, bend = {}, {}
    for st in (1881, 1961, 1991, 2015):
        ty = [t for t in counted if t >= st]
        x = np.array(ty, float) - 2015
        y = np.array([means3[t] for t in ty])
        F = fit_line(x, y)
        n, i0, i1 = longest_run(F["d"])
        q = np.polynomial.Polynomial.fit(x, y, 2)
        S2 = float(((y - q(x)) ** 2).sum())
        yc = np.array([corr[t] for t in ty])
        Fc = fit_line(x, yc)
        S2c = float(((yc - np.polynomial.Polynomial.fit(x, yc, 2)(x)) ** 2).sum())
        table[str(st)] = {
            "N": len(ty), "pulls_inside_1": int((abs(F["d"]) <= F["sig_i"]).sum()),
            "longest_run": [n, ty[i0], ty[i1]],
            "run_by_chance": [next(k for k in range(1, 60) if run_at_least(k, len(ty)) < 0.5) - 1, r(100 * run_at_least(n, len(ty)), 1)],
            "fall_slope": r(((y - y.mean()) ** 2).sum() / F["sig_i"] ** 2 - F["S"] / F["sig_i"] ** 2, 2),
            "chi2_line": r(F["S"] / F["sig_i"] ** 2, 2), "chi2_with_x2": r(S2 / F["sig_i"] ** 2, 2),
            "fall": r((F["S"] - S2) / F["sig_i"] ** 2, 2), "fall_step_removed": r((Fc["S"] - S2c) / Fc["sig_i"] ** 2, 2)}
        a, b = falls(x, y), falls(x, yc)
        assert abs(a["plain"][1] - table[str(st)]["fall"]) < 0.006 and abs(b["plain"][1] - table[str(st)]["fall_step_removed"]) < 0.006
        bend[str(st)] = {
            "limit_1_in_20": r(stats.t.ppf(0.975, len(ty) - 2) ** 2, 2),
            "neighbours_alike": {"slope": [r(a["divided"][0], 1), r(a["fitted"][0], 1)], "bend": [r(a["divided"][1], 1), r(a["fitted"][1], 1)]},
            "step_removed_neighbours_alike": {"slope": [r(b["divided"][0], 1), r(b["fitted"][0], 1)], "bend": [r(b["divided"][1], 1), r(b["fitted"][1], 1)]},
            "slope_of_the_bend_at_ends": [r(10 * float(q.deriv()(v)), 2) for v in (x[0], x[-1])]}
    put("bend_checks", bend, "", "from each start year to 2024: the fall of χ² exceeded in 1 case of 20 by an unneeded term when σ_i comes from the same "
        "years, t² (0.975, N − 2); the falls for the slope and for c x² with neighbouring years alike, r from the line's misses: divided by "
        "(1 + r) ÷ (1 − r), and from least squares with the correlation r^|t − t'|; the same with the 1994 step taken off; the slope of "
        "a x + b + c x² in the first and the last year, °C per decade")
    put("line_checks", table, "", "from each start year to 2024: years; pulls inside ± 1; the longest run of misses on one side "
        "(years, first, last); the run that half of all fair tosses of N reach, and the share (%) that reach the run seen; the fall of χ² when the slope is "
        "added to a flat line; χ² of the line (σ_i of the line), with a term c x² added, its fall; the fall with the 1994 step taken off")
    d = dict(zip(counted, Fall["d"]))
    blocks = {}
    for a, b in ((1881, 1920), (1921, 1960), (1961, 1990), (1991, 2014), (2015, 2024)):
        v = [d[t] for t in counted if a <= t <= b]
        blocks[f"{a}-{b}"] = [len(v), r(float(np.mean(v)), 2), sum(1 for q in v if q > 0)]
    put("all_years_misses_blocks", blocks, "years, °C, years", "misses of the 1881-2024 line: years counted, mean miss, years above the line")
    put("ten_on_one_side", r(100 * 2 * 0.5 ** 10, 1), "%", "ten fair tosses all on one side: 2 × 0.5¹⁰")
    # neighbouring years alike
    near = {}
    for st in (1961, 1991):
        ty = np.array([t for t in counted if t >= st], float)
        F = fit_line(ty - 2015, np.array([means3[int(t)] for t in ty]))
        e = F["d"]
        rho = float((e[:-1] * e[1:]).sum() / (e ** 2).sum())
        k = math.sqrt((1 + rho) / (1 - rho))
        near[str(st)] = {"r": r(rho, 2), "factor": r(k, 2), "sigma_a": r(10 * k * F["sig_a"], 3), "z": r(F["z"] / k, 1)}
        if st == 1961:
            for B in (4, 8):
                bm = e.reshape(-1, B).mean(axis=1)
                near[f"blocks_of_{B}"] = [r(float(bm.std(ddof=1)), 2), r(F["sig_i"] / math.sqrt(B), 2)]
    put("neighbouring_years", near, "", "misses of a year and the next: r; √((1 + r) ÷ (1 − r)); σ_a times it, °C per decade; z; "
        "from 1961: scatter of the means of blocks of B misses against σ_i ÷ √B")


# ================================================================ Part 3
def part3(x, y, L, S_flat, means3, exact, vals, counted):
    n = 10
    s = math.sqrt(S_flat / (n - 1))
    se = s / math.sqrt(n)
    m = y.mean()
    put("s_ten", r(s, 4), "°C", "s = √(Σ(y − mean)² ÷ 9)")
    put("se_ten", r(se, 4), "°C", "s ÷ √10")
    put("s_ten_squared", r(s ** 2, 4), "°C²", "s²")
    reach = [int(t) for t, v in zip(range(2015, 2025), y) if abs(v - m) <= s]
    put("bars_reaching_mean", len(reach), "of 10", "points whose bar ± s reaches the mean")
    put("bars_missing_mean", [int(t) for t in range(2015, 2025) if t not in reach], "", "years whose bar does not reach the mean")
    put("bar_2015", [r(y[0], 3), r(y[0] - s, 3), r(y[0] + s, 3)], "°C", "2015 ± s")
    z = (y - m) / s
    put("z_flat", [r(v, 3) for v in z], "", "pulls about the mean, σ_i = s")
    put("z2_flat", [r(v, 3) for v in z ** 2], "", "their squares")
    put("chi2_flat_own_sigma", r((z ** 2).sum(), 4), "", "Σ z² = S ÷ s²")
    put("z_2024_flat", r((y[9] - m) / s, 3), "", "(9.323 − 8.033) ÷ 0.753")
    for k in (1, 2):
        put(f"chi2_mean_pm{k}se", [r(m - k * se, 4), r(m + k * se, 4), r(((y - (m + k * se)) ** 2).sum() / s ** 2, 4)],
            "°C, °C, –", f"μ = mean ∓ {k} standard errors and χ² there")
    si = L["sig_i"]
    put("line_sigma_i", r(si, 5), "°C", "√(S ÷ 8)")
    put("line_sigma_i_squared", r(si ** 2, 4), "°C²", "σ_i²")
    put("line_sigma_a", r(L["sig_a"], 5), "°C per year", "σ_i ÷ √82.5")
    put("line_sigma_a_per_decade", r(10 * L["sig_a"], 3), "°C per decade", "× 10")
    put("line_sigma_a_from_0.72", r(0.72 / math.sqrt(82.5), 4), "°C per year", "0.72 ÷ √82.5: why 0.724 is printed")
    put("line_sigma_b", r(L["sig_b"], 4), "°C", "σ_i √(Σx² ÷ (N Σ(x − 4.5)²))")
    put("line_corr_ab", r(-x.sum() / math.sqrt(10 * (x ** 2).sum()), 3), "", "correlation of â and b̂: −Σx ÷ √(N Σx²)")
    pulls = L["d"] / si
    put("line_pulls", [r(v, 3) for v in pulls], "", "d_i ÷ σ_i about the line")
    put("line_pulls_inside_1", int((abs(pulls) <= 1).sum()), "of 10", "|pull| ≤ 1")
    put("line_chi2", r((pulls ** 2).sum(), 4), "", "S ÷ σ_i²")
    put("line_z", r(L["z"], 3), "", "â ÷ σ_a")
    for k in (-1, 1):
        a_k = L["a"] + k * L["sig_a"]
        b_k = y.mean() - a_k * 4.5
        put(f"line_a_{'m' if k < 0 else 'p'}1sig", [r(10 * a_k, 3), r(((y - a_k * x - b_k) ** 2).sum() / si ** 2, 4)],
            "°C per decade, –", "slope one σ_a away with b following (through the mean point) and χ² there")
    a1 = L["a"] + L["sig_a"]
    put("line_chi2_b_held", r(((y - a1 * x - L["b"]) ** 2).sum() / si ** 2, 3), "", "χ² at â + σ_a with b held at b̂")
    put("flat_chi2_line_sigma", r(S_flat / si ** 2, 3), "", "S_flat ÷ σ_i² (line's σ_i)")
    put("flat_minus_line_chi2", r(S_flat / si ** 2 - L["S"] / si ** 2, 3), "", "difference = z²")
    put("interval_68_per_decade", [r(10 * (L["a"] - L["sig_a"]), 2), r(10 * (L["a"] + L["sig_a"]), 2)], "°C per decade", "â ± σ_a")
    t8 = stats.t.ppf(0.975, 8)
    put("student_t_8_975", r(t8, 3), "", "Student's t, 8 degrees of freedom: 95% lie within this many of the estimated ±")
    put("student_t_8_within", [r(100 * (2 * stats.t.cdf(k, 8) - 1), 1) for k in (1, 2)], "%",
        "share within 1 and within 2 of the estimated ±, 8 degrees of freedom")
    put("interval_95_per_decade", [r(10 * (L["a"] - t8 * L["sig_a"]), 2), r(10 * (L["a"] + t8 * L["sig_a"]), 2)],
        "°C per decade", "â ± 2.306 σ_a (Student's t, 8 degrees of freedom)")
    drops = {"best": 0.0, "one standard error": 1.0, "no trend": S_flat / si ** 2 - 8, "two standard errors": 4.0}
    put("relative_likelihood", {k: r(math.exp(-v / 2), 3) for k, v in drops.items()}, "",
        "e^(−Δχ² ÷ 2): how probable the ten years are at that slope, against the best one")

    # toys
    rng = np.random.default_rng(2027)
    slopes, own = [], []
    for _ in range(1000):
        yt = 7.559 + 0.1052 * x + rng.normal(0.0, 0.724, 10)
        T = fit_line(x, yt)
        slopes.append(T["a"])
        own.append(T["sig_a"])
    slopes, own = np.array(slopes), np.array(own)
    put("toys_seed", 2027, "", "numpy.random.default_rng(2027); 1000 × normal(0, 0.724, 10) about 7.559 + 0.1052 x")
    put("toys_slope_mean_per_decade", r(10 * slopes.mean(), 3), "°C per decade", "mean of the 1000 fitted slopes")
    put("toys_slope_scatter_per_decade", r(10 * slopes.std(ddof=1), 3), "°C per decade", "standard deviation (N − 1) of the 1000 slopes")
    put("toys_within_own_sigma", int((abs(slopes - 0.1052) <= own).sum()), "of 1000",
        "toys whose |â − 0.1052| is within their own σ_a")
    put("toys_within_2.306_own_sigma", int((abs(slopes - 0.1052) <= t8 * own).sum()), "of 1000",
        "toys whose |â − 0.1052| is within 2.306 of their own σ_a")

    # neighbouring differences
    def nd(arr):
        dd = np.diff(arr)
        return math.sqrt((dd ** 2).mean()) / math.sqrt(2), dd.std(ddof=1) / math.sqrt(2)

    rms10, sd10 = nd(y)
    put("neighbour_diff_ten", [r(rms10, 3), r(sd10, 3)], "°C", "differences of neighbouring years ÷ √2: root mean square, standard deviation; 2015-2024")
    y91 = np.array([means3[t] for t in range(1991, 2025)])
    rms34, sd34 = nd(y91)
    put("neighbour_diff_1991", [r(rms34, 3), r(sd34, 3)], "°C", "the same on 1991-2024")

    def fit_from(start, end=2024, series=None, drop=()):
        series = series or means3
        ys = [t for t in range(start, end + 1) if t not in drop]
        return fit_line(np.array(ys, float) - 2015, np.array([series[t] for t in ys]))

    table = {}
    for st in (1961, 1971, 1981, 1991, 2001, 2010, 2013, 2015):
        F = fit_from(st)
        table[str(st)] = {"N": F["n"], "a_per_decade": r(10 * F["a"], 3), "sigma_a_per_decade": r(10 * F["sig_a"], 3),
                          "sigma_i": r(F["sig_i"], 3), "z": r(F["z"], 2)}
    put("start_year_table", table, "°C per decade; °C", "least squares on the three-decimal yearly means from the start year to 2024")
    allst = {st: fit_from(st) for st in range(1961, 2016)}
    put("start_years_all_positive", all(F["a"] > 0 for F in allst.values()), "", "every start 1961-2015 gives a positive slope")
    put("start_year_largest_slope", max(allst, key=lambda k: allst[k]["a"]), "", "start year with the largest slope")
    put("start_year_z_below_2_from", min(st for st in allst if all(allst[s]["z"] < 2 for s in range(st, 2016))), "",
        "first start year from which every later start has z below 2")
    put("start_year_all", {str(k): [r(10 * F["a"], 3), r(10 * F["sig_a"], 3)] for k, F in allst.items()},
        "°C per decade", "â, σ_a for every start year (StartYear demo)")
    win = {st: fit_from(st, st + 9) for st in range(1991, 2016)}
    lo = min(win, key=lambda k: win[k]["a"])
    hi = max(win, key=lambda k: win[k]["a"])
    put("window10_lowest", [f"{lo}-{lo + 9}", r(10 * win[lo]["a"], 2), r(10 * win[lo]["sig_a"], 2)], "°C per decade", "ten-year windows starting 1991-2015: lowest slope")
    put("window10_highest", [f"{hi}-{hi + 9}", r(10 * win[hi]["a"], 2), r(10 * win[hi]["sig_a"], 2)], "°C per decade", "highest slope")
    for dropy in (2024, 2015, 2021):
        F = fit_from(2015, drop=(dropy,))
        put(f"ten_without_{dropy}", [r(10 * F["a"], 3), r(10 * F["sig_a"], 3)], "°C per decade", f"2015-2024 without {dropy}")
    Fall = fit_line(np.array(counted, float) - 2015, np.array([means3[t] for t in counted]))
    put("all_years_fit", [Fall["n"], r(10 * Fall["a"], 5), r(10 * Fall["sig_a"], 5), r(Fall["sig_i"], 3)],
        "years, °C per decade, °C per decade, °C", "all counted years 1881-2024")
    put("ten_above_all_years_line", bool(all(means3[t] > Fall["a"] * (t - 2015) + Fall["b"] for t in range(2015, 2025))), "",
        "every year 2015-2024 lies above the all-years line")
    put("all_years_z", r(Fall["z"], 2), "", "â ÷ σ_a, all counted years 1881-2024")
    every = sorted(vals)
    Finc = fit_line(np.array(every, float) - 2015, np.array([float(exact[t]) for t in every]))
    put("all_years_with_incomplete_fit", [Finc["n"], r(10 * Finc["a"], 4), r(10 * Finc["sig_a"], 4)],
        "years, °C per decade, °C per decade", "every year with a value, however few days (unrounded means)")
    # polynomials
    si_line = L["sig_i"]
    poly, before = {}, None
    y14 = means3[2014]
    for deg in range(10):
        p = np.polynomial.Polynomial.fit(x, y, deg)
        Sd = float(((y - p(x)) ** 2).sum())
        poly[str(deg)] = {"S": r(Sd, 4), "chi2": r(Sd / si_line ** 2, 3), "value_2025": r(p(10.0), 2),
                          "fall": None if before is None else r((before - Sd) / si_line ** 2, 3),
                          "value_2014": r(p(-1.0), 2), "miss_2014": r(y14 - p(-1.0), 2)}
        if deg <= 8:
            m = left_out(x, y, deg)
            poly[str(deg)] |= {"left_out_rms": r(math.sqrt((m ** 2).mean()), 3), "left_out_2024": [r(y[9] - m[9], 2), r(m[9], 2)]}
        before = Sd
    put("mean_2014", y14, "°C", "the year before the window, not used by the fit")
    put("polynomials", poly, "°C², –, °C", "least-squares polynomial of each degree on x = 0…9; χ² with σ_i of the line; "
        "its fall when the degree is added; the value at x = 10 (2025) and at x = −1 (2014), 2014's miss; each of the ten "
        "years left out in turn: root mean square miss; 2024 left out: the value there, its miss")
    put("fall_3.74_by_chance", [r(stats.chi2.sf(3.74, 1), 3), r(1 - stats.chi2.cdf(3.74, 1) ** 9, 2), r(stats.chi2.ppf(0.95, 1), 2)], "",
        "an unneeded term lowers χ² by more than 3.74: share of cases; at least one of nine terms; the fall exceeded in 1 case of 20")
    lo = {}
    for st in (1991, 1961):
        ty = [t for t in range(st, 2025)]
        xx, yy = np.array(ty, float) - 2015, np.array([means3[t] for t in ty])
        lo[str(st)] = [r(math.sqrt((left_out(xx, yy, dg) ** 2).mean()), 3) for dg in (0, 1, 2)]
    put("left_out_longer_windows", lo, "°C", "each year left out in turn, from that year to 2024: root mean square miss at degree 0, 1, 2")
    F34 = fit_from(1991)
    y34 = np.array([means3[t] for t in range(1991, 2025)])
    Sflat34 = float(((y34 - y34.mean()) ** 2).sum())
    put("chi2_drop_34_years", r((Sflat34 - F34["S"]) / F34["sig_i"] ** 2, 2), "", "1991-2024: (S_flat − S_line) ÷ σ_i², σ_i of the line")
    wrong = dict(means3)
    wrong[2016] = 2.273
    Fw = fit_from(2015, series=wrong)
    put("typo_2016_fit", [r(10 * Fw["a"], 2), r(10 * Fw["sig_a"], 2)], "°C per decade", "2016 typed as 2.273")

    # ---- what the ± does not cover: the 1994 change of source
    diff = defaultdict(list)
    cover = defaultdict(lambda: [0, 0])
    for rw in _ROWS:
        yv = int(rw["DATE"][:4])
        cover[yv][0] += 1
        if rw["TMAX"].strip() and rw["TMIN"].strip():
            cover[yv][1] += 1
            if rw["TAVG"].strip():
                diff[yv].append((int(rw["TAVG"]) - (int(rw["TMAX"]) + int(rw["TMIN"])) / 2) / 10)
    ydiff = {t: float(np.mean(diff[t])) for t in range(1984, 2010) if diff[t]}
    put("tavg_minus_midrange_by_year", {str(t): r(v, 3) for t, v in ydiff.items()}, "°C",
        "mean per year of TAVG − (TMAX + TMIN) ÷ 2 over days with all three")
    before = [ydiff[t] for t in range(1984, 1994)]
    after = [ydiff[t] for t in range(1994, 1998)]
    put("midrange_1984_1993_mean", r(np.mean(before), 3), "°C", "mean of the ten yearly values 1984-1993")
    put("midrange_1984_1993_range", [r(min(before), 3), r(max(before), 3)], "°C", "lowest and highest of them")
    put("midrange_1994_1997_mean", r(np.mean(after), 3), "°C", "mean of the yearly values 1994-1997")
    step = float(np.mean(after) - np.mean(before))
    put("midrange_step_1994", r(step, 3), "°C", "1994-1997 mean − 1984-1993 mean")
    put("midrange_2000_2009_range", [r(min(ydiff[t] for t in range(2000, 2010)), 2), r(max(ydiff[t] for t in range(2000, 2010)), 2)], "°C", "range of the yearly values 2000-2009")
    put("tmax_tmin_coverage_2010_2024_max", r(max(cover[t][1] / cover[t][0] for t in range(2010, 2025)), 3), "",
        "largest share of the days of a year 2010-2024 that have both TMAX and TMIN")
    line_checks(means3, counted, Fall, step)
    corr = {t: (v - step if t >= 1994 else v) for t, v in means3.items()}
    for st in (1991, 1961):
        F0, F1 = fit_from(st), fit_from(st, series=corr)
        put(f"step_removed_from_{st}", [r(10 * F0["a"], 3), r(10 * F1["a"], 3), r(10 * (F1["a"] - F0["a"]), 3)],
            "°C per decade", f"slope from {st}: as measured, with the step taken off every year from 1994, the shift")

    # ---- 2024's missing days filled with the 1991-2020 daily means
    norms = defaultdict(list)
    by_date = {}
    for rw in _ROWS:
        if rw["TAVG"].strip():
            by_date[rw["DATE"]] = int(rw["TAVG"]) / 10
            yv = int(rw["DATE"][:4])
            if 1991 <= yv <= 2020:
                norms[rw["DATE"][5:]].append(int(rw["TAVG"]) / 10)
    normal = {k: float(np.mean(v)) for k, v in norms.items()}
    miss = [d[5:] for d in NUM["missing_days_2024"]["value"]]
    put("missing_days_normal_mean", r(np.mean([normal[k] for k in miss]), 2), "°C", "mean of the 1991-2020 daily means of the 11 missing days")
    all24 = []
    d0 = date(2024, 1, 1)
    while d0.year == 2024:
        all24.append(d0.isoformat()[5:])
        d0 += timedelta(days=1)
    put("year_normal_mean", r(np.mean([normal[k] for k in all24]), 2), "°C", "mean of the 1991-2020 daily means over the 366 days of 2024")
    filled = (sum(vals[2024]) / 10 + sum(normal[k] for k in miss)) / 366
    filled3 = r(filled, 3)
    put("mean_2024_filled", filled3, "°C", "2024 with the missing days filled by their 1991-2020 daily means, ÷ 366")
    fill = dict(means3)
    fill[2024] = filled3
    Ff = fit_from(2015, series=fill)
    put("ten_fit_2024_filled", [r(10 * Ff["a"], 3), r(10 * Ff["sig_a"], 3)], "°C per decade", "2015-2024 with 2024 filled")
    for st in (1991, 1961):
        put(f"fill_shift_from_{st}", r(10 * (fit_from(st, series=fill)["a"] - fit_from(st)["a"]), 4), "°C per decade",
            f"shift of the slope from {st} when 2024 is filled")
    put("fill_shift_ten", r(10 * (Ff["a"] - L["a"]), 3), "°C per decade", "shift of the ten-year slope")
    return table


# ================================================================ planets
def planets():
    rows = []
    for p in PLANETS:
        t = page_text(p)
        def num(label):
            # the label's words, an optional footnote star before "(", then the planet's value
            pat = r"\s+".join(re.escape(w) for w in label.split()).replace(r"\(", r"\*?\s*\(", 1)
            m = re.search(pat + r"\s+([\d,]+\.?\d*)", t)
            return float(m.group(1).replace(",", ""))
        upd = re.search(r"Last Updated:\s*([^,]+),", t).group(1).strip()
        rows.append({"name": p.capitalize(), "a": num("Semimajor axis (10 6 km)"),
                     "P": num("Sidereal orbit period (days)"), "Ptrop": num("Tropical orbit period (days)"),
                     "updated": upd, "source": SOURCES[p][0]})
        if "Dr. David R. Williams" not in t:
            sys.exit(f"{p}: author line not found")
    a = np.array([q["a"] for q in rows])
    P = np.array([q["P"] for q in rows])
    put("planets_table", [[q["name"], q["a"], q["P"], q["Ptrop"], q["updated"]] for q in rows],
        "10⁶ km, days, days", "per-planet fact sheets: semimajor axis, sidereal and tropical orbit period, 'Last Updated'")
    (OUT / "p10_planets.json").write_text(json.dumps({
        "about": "Semimajor axis (10^6 km) and sidereal orbit period (days) of the eight planets, as printed on the "
                 "NASA NSSDCA per-planet fact sheets (author/curator Dr. David R. Williams).",
        "accessed": ACCESSED,
        "names": [q["name"] for q in rows],
        "semimajor_axis_1e6km": [q["a"] for q in rows],
        "sidereal_period_days": [q["P"] for q in rows],
        "tropical_period_days": [q["Ptrop"] for q in rows],
        "source": [q["source"] for q in rows],
        "updated": [q["updated"] for q in rows],
    }, ensure_ascii=False, indent=1) + "\n")

    lx, ly = np.log10(a), np.log10(P)
    R = stats.linregress(lx, ly)
    put("planets_log_slope", [r(R.slope, 5), r(R.stderr, 5)], "", "linregress of log10 period on log10 distance: slope, stderr")
    put("planets_log_z_from_1.5", r((1.5 - R.slope) / R.stderr, 2), "", "(1.5 − slope) ÷ stderr")
    res = ly - (R.intercept + R.slope * lx)
    sig = math.sqrt((res ** 2).sum() / 6)
    put("planets_log_scatter", r(sig, 5), "log10 units", "√(Σ residual² ÷ 6)")
    put("planets_log_scatter_percent", r(100 * (10 ** sig - 1), 3), "%", "10^scatter − 1")
    put("planets_misses_percent", {q["name"]: r(100 * (10 ** v - 1), 3) for q, v in zip(rows, res)}, "%",
        "period ÷ fitted period − 1 for each planet")
    ratio_a = rows[4]["a"] / rows[2]["a"]
    put("jupiter_distance_ratio", r(ratio_a, 4), "", "778.479 ÷ 149.598")
    put("jupiter_log_ratio", r(math.log10(ratio_a), 4), "", "log10 of it")
    put("jupiter_log_ratio_x1.5", r(1.5 * round(math.log10(ratio_a), 4), 4), "", "0.7163 × 1.5")
    put("jupiter_period_pred", r(10 ** round(1.5 * round(math.log10(ratio_a), 4), 4), 3), "", "10^1.0745")
    put("jupiter_period_ratio", r(rows[4]["P"] / rows[2]["P"], 3), "", "4332.589 ÷ 365.256")
    put("ten_to_1.5", r(10 ** 1.5, 2), "", "10^1.5")
    Rl = stats.linregress(a, P)
    put("planets_linear_fit", [r(Rl.slope, 3), r(Rl.intercept, 1)], "days per 10⁶ km, days", "straight line on linear axes")
    lres = P - (Rl.intercept + Rl.slope * a)
    put("planets_linear_max_miss", r(abs(lres).max(), 1), "days", "largest |miss| of that line")
    put("planets_linear_mercury", r(Rl.intercept + Rl.slope * a[0], 1), "days", "the line's value at Mercury's distance")
    xm, ym = lx.mean(), ly.mean()
    sxx = float(((lx - xm) ** 2).sum())

    def Sk(k):
        return float(((ly - ym - k * (lx - xm)) ** 2).sum())

    put("planets_S_by_slope", {f"{k:g}": r(Sk(k), 6) for k in (1, 1.4, 1.5, 1.6, 2)}, "", "S of the logs, line through the mean point")
    put("planets_S_min", r(Sk(R.slope), 7), "", "S at the fitted slope")
    put("planets_log_sxx", r(sxx, 4), "", "Σ (log10 a − mean)²")

    def dSk(k):
        return float(-2 * ((lx - xm) * (ly - ym - k * (lx - xm))).sum())

    put("planets_dS_at_1", r(dSk(1), 4), "", "dS/d(slope) at slope 1")
    for eta, n in ((0.1, 6), (0.15, 2)):
        k, path = 1.0, []
        for _ in range(n):
            k -= eta * dSk(k)
            path.append(r(k, 4))
        put(f"planets_descent_eta_{eta:g}", path, "", f"slope ← slope − η dS/d(slope) from 1, η = {eta:g}")
    put("planets_eta_limit", r(1 / sxx, 3), "", "the steps settle for η below 2 ÷ (2 Σ(log a − mean)²)")
    # summary table
    t = page_text("factsheet_index")
    def row(label, n=10):
        i = t.index(label) + len(label)
        nums = re.findall(r"-?[\d,]+\.?\d*\*?", t[i:i + 400])
        return [s for s in nums][:n]
    per = row("Orbital Period (days)")
    dist = row("Distance from Sun (10 6 km)")
    upd = re.search(r"Last Updated:\s*([^,]+),", t).group(1).strip()
    keep = [0, 1, 2, 4, 5, 6, 7, 8]  # drop the Moon (index 3) and Pluto (9)
    Ps = np.array([float(per[i].replace(",", "")) for i in keep])
    ds = np.array([float(dist[i].replace(",", "")) for i in keep])
    put("summary_table_periods", [float(v) for v in Ps], "days", f"'Orbital Period' row of the summary table (Last Updated: {upd}), Moon and Pluto left out")
    put("summary_table_distances", [float(v) for v in ds], "10⁶ km", "'Distance from Sun' row of the summary table")
    put("summary_table_updated", upd, "", "the summary table's 'Last Updated' line")
    Rs1 = stats.linregress(lx, np.log10(Ps))
    Rs2 = stats.linregress(np.log10(ds), np.log10(Ps))
    put("summary_periods_page_axes_slope", [r(Rs1.slope, 5), r(Rs1.stderr, 5), r((1.5 - Rs1.slope) / Rs1.stderr, 2)], "",
        "summary periods against the per-planet semimajor axes, on the logs: slope, stderr, (1.5 − slope) ÷ stderr")
    put("summary_periods_summary_distances_slope", [r(Rs2.slope, 5), r(Rs2.stderr, 5), r((1.5 - Rs2.slope) / Rs2.stderr, 2)], "",
        "summary periods against the summary distances, on the logs")
    P2 = P.copy()
    P2[5] = 10759.22
    Rsat = stats.linregress(lx, np.log10(P2))
    put("planets_saturn_10759.22_slope", [r(Rsat.slope, 5), r(Rsat.stderr, 5)], "", "the same fit with Saturn's period 10 759.22 days")
    # seminar example 6: the power law fitted directly
    f = lambda d, c, k: c * d ** k  # noqa: E731
    starts = [(1e-6, 1.0), (1e-4, 0.82), (1e-2, 0.64), (1.0, 0.46), (100.0, 0.28), (1000.0, 0.1)]
    fits = []
    for p0 in starts:
        try:
            popt, pcov = optimize.curve_fit(f, a, P, p0=p0, maxfev=20000)
            fits.append([p0[0], p0[1], r(popt[0], 4), r(popt[1], 5), r(math.sqrt(pcov[1, 1]), 5)])
        except RuntimeError as e:
            fits.append([p0[0], p0[1], None, None, str(e)[:60]])
    put("planets_direct_fits", fits, "", "curve_fit(c d^k) from six p0 (c, k): c, k, ±k (relative sigma, SciPy default)")
    popt, pcov = optimize.curve_fit(f, a, P, p0=(1.0, 1.5))
    put("planets_direct_k", [r(popt[1], 4), r(math.sqrt(pcov[1, 1]), 4), r(popt[0], 3)], "", "k, ±k, c of the direct fit, p0 = (1, 1.5)")
    put("planets_direct_misses", {q["name"]: r(v, 1) for q, v in zip(rows, P - f(a, *popt))}, "days", "period − c d^k")


# ================================================================ seminar
def seminar(vals, exact, counted):
    put("scipy_version", scipy.__version__, "", "installed SciPy")
    put("numpy_version", np.__version__, "", "installed NumPy")
    years = list(range(2015, 2025))
    xs = np.array(years, float) - 2015
    ys = np.array([float(exact[t]) for t in years])
    R = stats.linregress(xs, ys)
    put("seminar_linregress_ten", [r(R.slope, 5), r(R.stderr, 5), r(R.intercept, 4)], "°C per year, °C per year, °C",
        "linregress on the unrounded yearly means 2015-2024")
    loop = {}
    for st in (1961, 1991, 2015):
        ty = list(range(st, 2025))
        Rr = stats.linregress(np.array(ty, float), [float(exact[t]) for t in ty])
        loop[str(st)] = [r(10 * Rr.slope, 3), r(10 * Rr.stderr, 3)]
    put("seminar_linregress_starts", loop, "°C per decade", "linregress from 1961, 1991, 2015 to 2024, unrounded means")
    si = math.sqrt(((ys - (R.intercept + R.slope * xs)) ** 2).sum() / 8)
    put("seminar_sigma_i", r(si, 5), "°C", "σ_i from the unrounded means")
    line = lambda x, a, b: a * x + b  # noqa: E731
    popt, pcov = optimize.curve_fit(line, xs, ys, sigma=np.full(10, si), absolute_sigma=True)
    err = np.sqrt(np.diag(pcov))
    put("seminar_curve_fit", [r(popt[0], 4), r(err[0], 4), r(popt[1], 3), r(err[1], 3)], "", "a, ±a, b, ±b with sigma = σ_i, absolute_sigma=True")
    put("seminar_curve_fit_corr", r(pcov[0, 1] / (err[0] * err[1]), 3), "", "correlation of a and b")
    pulls = (ys - line(xs, *popt)) / si
    k = int(np.argmax(abs(pulls)))
    put("seminar_largest_pull", [years[k], r(pulls[k], 2)], "", "year and pull")
    chi2 = lambda a, b: float((((ys - line(xs, a, b)) / si) ** 2).sum())  # noqa: E731
    a1 = popt[0] + err[0]
    b1 = optimize.minimize_scalar(lambda b: chi2(a1, b)).x
    put("seminar_chi2_steps", [r(chi2(*popt), 3), r(chi2(a1, b1), 3), r(chi2(a1, popt[1]), 3)], "",
        "χ² at the best fit; a + ±a with b refitted; a + ±a with b held")

    def S(p):
        return float(((ys - (p[0] * xs + p[1])) ** 2).sum())

    m = optimize.minimize(S, [0.0, 8.0])
    put("seminar_minimize", [m.nit, m.nfev, r(m.x[0], 4), r(m.x[1], 3)], "", f"scipy.optimize.minimize (default method, {type(m).__name__}) from (0, 8): iterations, calls of S, a, b")
    a, b = 0.0, 8.0
    for n in range(1, 10000):
        d = ys - (a * xs + b)
        a, b = a + 0.003 * 2 * (d * xs).sum(), b + 0.003 * 2 * d.sum()
        if abs(a - R.slope) < 0.0005 and abs(b - R.intercept) < 0.005:
            break
    put("seminar_gd_steps", n, "steps", "gradient descent η = 0.003 from (0, 8) on the unrounded means, same stopping rule")
    # the number of years and the 1883 note
    put("seminar_years_kept", len(counted), "years", "years with ≥ 350 days up to 2024")

    # exoplanets
    path = fetch("exoplanets")
    with open(path, newline="") as fh:
        ex = list(csv.DictReader(fh))
    put("exo_rows", len(ex), "planets", "rows of the pscomppars query")
    put("exo_blank_period", sum(1 for e in ex if not e["pl_orbper"].strip()), "rows", "pl_orbper blank")
    put("exo_blank_distance", sum(1 for e in ex if not e["pl_orbsmax"].strip()), "rows", "pl_orbsmax blank")
    both = [e for e in ex if e["pl_orbper"].strip() and e["pl_orbsmax"].strip()
            and float(e["pl_orbper"]) > 0 and float(e["pl_orbsmax"]) > 0]
    put("exo_rows_both", len(both), "planets", "period and distance both given and positive")
    X = np.log10([float(e["pl_orbsmax"]) for e in both])
    Y = np.log10([float(e["pl_orbper"]) for e in both])
    Re = stats.linregress(X, Y)
    put("exo_slope", [r(Re.slope, 4), r(Re.stderr, 4), r((1.5 - Re.slope) / Re.stderr, 1)], "", "linregress log10 P on log10 a: slope, stderr, (1.5 − slope) ÷ stderr")
    res = Y - (Re.intercept + Re.slope * X)
    sig = math.sqrt((res ** 2).sum() / (len(X) - 2))
    j = int(np.argmax(abs(res)))
    put("exo_largest_pull", [both[j]["pl_name"], r(float(both[j]["pl_orbper"]), 1), r(float(both[j]["pl_orbsmax"]), 4), r(res[j] / sig, 1)],
        "name, days, au, –", "planet with the largest |residual| ÷ scatter")
    sun = [e for e in both if e["st_mass"].strip() and 0.9 < float(e["st_mass"]) < 1.1]
    Rs = stats.linregress(np.log10([float(e["pl_orbsmax"]) for e in sun]), np.log10([float(e["pl_orbper"]) for e in sun]))
    put("exo_sunlike", [len(sun), r(Rs.slope, 4), r(Rs.stderr, 4)], "planets, –, –", "hosts with 0.9 < st_mass < 1.1")
    wm = [e for e in both if e["st_mass"].strip() and float(e["st_mass"]) > 0]
    Rm = stats.linregress(np.log10([float(e["pl_orbsmax"]) / float(e["st_mass"]) ** (1 / 3) for e in wm]),
                          np.log10([float(e["pl_orbper"]) for e in wm]))
    put("exo_mass_scaled", [len(wm), r(Rm.slope, 4), r(Rm.stderr, 4)], "planets, –, –", "distance ÷ cube root of host mass")

    # Mauna Loa
    pth = fetch("co2")
    lines = pth.read_text().splitlines()
    put("co2_comment_lines", sum(1 for ln in lines if ln.startswith("#")), "lines", "lines starting with #")
    data = [ln.split(",") for ln in lines if ln and not ln.startswith("#") and not ln.startswith("year")]
    byy = defaultdict(list)
    for d in data:
        v = float(d[3])
        if v > 0:
            byy[int(d[0])].append(v)
    full = sorted(t for t, v in byy.items() if len(v) == 12)
    put("co2_full_years", [len(full), full[0], full[-1]], "years", "years with 12 monthly means")
    yy = np.array([np.mean(byy[t]) for t in full])
    tt = np.array(full, float)
    Fl = fit_line(tt, yy)
    put("co2_line", [r(Fl["a"], 3), r(Fl["sig_i"], 3)], "ppm per year, ppm", "line through the yearly means: slope, √(S ÷ (N − 2))")
    sgn = np.sign(Fl["d"])
    runs = []
    for s_ in sgn:
        if runs and runs[-1][0] == s_:
            runs[-1][1] += 1
        else:
            runs.append([int(s_), 1])
    put("co2_line_sign_runs", runs, "", "runs of misses above (+1) and below (−1) the line, in year order")
    c = np.polynomial.Polynomial.fit(tt, yy, 2)
    Sq = float(((yy - c(tt)) ** 2).sum())
    put("co2_parabola_scatter", r(math.sqrt(Sq / (len(tt) - 3)), 3), "ppm", "parabola: √(S ÷ (N − 3))")


# ================================================================ CERN, Minuit
def cern(x, y, L):
    try:
        from iminuit import Minuit
    except ImportError:
        # iminuit is not in the canonical figures environment. These values are recorded from this same
        # function run with iminuit installed: 17 Dec 2026 (iminuit 2.33.0, scratch conda-forge env) and
        # 31 Dec 2026 (iminuit 2.34.0, a throwaway venv over the figures env); both runs gave them exactly.
        rec = "recorded: this function with iminuit 2.33.0 (17 Dec 2026) and 2.34.0 (31 Dec 2026); "
        put("minuit_version", "2.33.0, 2.34.0", "", "recorded: iminuit is not in the canonical figures environment")
        put("minuit_migrad_calls", 32, "calls", rec + "MIGRAD on S from (0, 8), no gradient supplied: calls of S")
        put("minuit_hesse_calls", 10, "calls", rec + "calls HESSE adds")
        put("minuit_chi2_fit", [0.1052, 0.0797, 7.559, 0.425], "",
            rec + "MIGRAD + HESSE on χ² with σ_i of the line: a, ±a, b, ±b")
        return
    import iminuit

    def S(a, b):
        return float(((y - (a * x + b)) ** 2).sum())

    S.errordef = Minuit.LEAST_SQUARES
    m = Minuit(S, a=0.0, b=8.0)
    m.migrad()
    n1 = m.nfcn
    m.hesse()
    put("minuit_version", iminuit.__version__, "", "installed iminuit")
    put("minuit_migrad_calls", n1, "calls", "MIGRAD on S from (0, 8), no gradient supplied: calls of S")
    put("minuit_hesse_calls", m.nfcn - n1, "calls", "calls HESSE adds")
    si = L["sig_i"]

    def chi2(a, b):
        return float((((y - (a * x + b)) / si) ** 2).sum())

    chi2.errordef = Minuit.LEAST_SQUARES
    mc = Minuit(chi2, a=0.0, b=8.0)
    mc.migrad()
    mc.hesse()
    put("minuit_chi2_fit", [r(mc.values["a"], 4), r(mc.errors["a"], 4), r(mc.values["b"], 3), r(mc.errors["b"], 3)], "",
        "MIGRAD + HESSE on χ² with σ_i of the line: a, ±a, b, ±b")


# ================================================================ quotes
def published():
    quote("readme_version", "ghcnd_readme", "Version 3.35")
    quote("readme_tavg_S", "ghcnd_readme",
          "[Note that TAVG from source 'S' corresponds to an average of hourly readings for the period ending at 2400 UTC "
          "rather than local midnight or other Local Standard Time according to a specific Met Service's protocol]")
    quote("readme_tavg_other", "ghcnd_readme",
          "[For sources other than 'S' TAVG is computed in a variety of ways including traditional fixed hours of the day "
          "whereas TAXN is solely computed as (TMAX+TMIN)/2.0]")
    quote("readme_source_r", "ghcnd_readme", "r = All-Russian Research Institute of Hydrometeorological Information-World Data Center")
    quote("readme_source_S", "ghcnd_readme", "S = Global Summary of the Day (NCDC DSI-9618)")
    quote("readme_mflag_H", "ghcnd_readme", "H = for TMAX/TMIN/TAVG represents highest or lowest hourly temperature (TMAX or TMIN) or the average of hourly values (TAVG)")
    quote("readme_citation", "ghcnd_readme", "NOAA National Climatic Data Center. http://doi.org/10.7289/V5D21VHZ [access date].")
    quote("noaa_record_fees", "noaa_record", "In most cases, electronic downloads of the data are free.")
    quote("noaa_record_cite", "noaa_record",
          "Cite as: Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, Xungang Yin, Steven Anthony, "
          "Ron Ray, Russell S. Vose, Byron E.Gleason, and Tamara G. Houston (2012): Global Historical Climatology Network - Daily "
          "(GHCN-Daily), Version 3. [indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date].")
    quote("noaa_record_homogenized", "noaa_record",
          "GHCNd data have not been homogenized to account for the potential artifacts associated with the various reporting practices at stations.")
    put("noaa_record_mentions_wmo", "WMO" in page_text("noaa_record"), "", "the record's text contains 'WMO'",
        source=SOURCES["noaa_record"][0])
    quote("nasa_media_policy", "nasa_media",
          "NASA content – images, audio, video, and media files used in the rendition of 3-dimensional models, such as texture maps "
          "and polygon data in any format – generally are not subject to copyright in the United States.")
    quote("nasa_sidereal_definition", "fact_notes",
          "Sidereal orbit period (days) The time it takes the body to make one revolution about the Sun relative to the fixed stars in days.")
    quote("nasa_tropical_definition", "fact_notes",
          "Tropical orbit period (days) The average time for the body to make one revolution about the Sun from one point in its "
          "seasonal orbit to the equivalent point (e.g. equinox to equinox) in days.")
    quote("nasa_semimajor_definition", "fact_notes",
          "Semimajor axis (10 6 km) Approximate mean distance from the Sun (or other central body in the case of satellites) from center to center in 10^6 kilometers.")
    quote("minuit_written_at_cern", "minuit2",
          "M was initially written in Fortran around 1975-1980 at CERN by Fred James.")
    quote("iminuit_maintained", "iminuit_home",
          "iminuit is a Jupyter-friendly Python interface for the Minuit2 C++ library maintained by CERN's ROOT team .")
    quote("iminuit_docs_version", "iminuit_home", "These docs are for iminuit version: 2.33.0")
    quote("iminuit_reference_bib", "iminuit_home", 'reportNumber = "CERN-DD-75-20"')
    quote("iminuit_errordef", "iminuit_reference",
          "Access FCN increment above minimum that corresponds to one standard deviation. Default value is 1.0. errordef should be 1.0 "
          "for a least-squares cost function and 0.5 for a negative log-likelihood function.")
    jr = json.loads(fetch("james_roos").read_text())["message"]
    put("james_roos_reference",
        f"{' and '.join(a['given'] + ' ' + a['family'] for a in jr['author'])}, \"{jr['title'][0]}\", "
        f"{jr['container-title'][0]} {jr['volume']} ({jr['issued']['date-parts'][0][0]}) {jr['page']}, doi:{jr['DOI']}",
        "", "Crossref record of the DOI", source=SOURCES["james_roos"][0])
    bx = json.loads(fetch("box1979").read_text())["message"]
    put("box_1979_reference",
        f"{bx['author'][0]['given']} {bx['author'][0]['family']}, \"{bx['title'][0]}\", in {bx['container-title'][0]}, "
        f"{bx['issued']['date-parts'][0][0]}, pp. {bx['page']}, doi:{bx['DOI']}",
        "", "Crossref record of the DOI (the chapter's text is not open; the 1979 wording of the sentence is UNVERIFIED)",
        source=SOURCES["box1979"][0])
    put("iminuit_latest_on_pypi", json.loads(fetch("pypi_iminuit").read_text())["info"]["version"], "",
        "latest iminuit release on PyPI", source=SOURCES["pypi_iminuit"][0])
    quote("3b1b_clip_terms", "3b1b",
          "You may use still images or clips from 3b1b videos as long as you follow all of these criteria : You are using less "
          "than 60 seconds of material, and clearly adding to it in the surrounding context (i.e. you are not reuploading a clip "
          "wh" "ole-sale). There is clear on-screen attribution to 3Blue1Brown. You provide links where applicable so someone can "
          "easily find the original content.",
          note="3Blue1Brown FAQ (the address redirects to https://www.3blue1brown.com/about/)")
    quote("box_1987_wording", "wiki_box",
          "The fact that the polynomial is an approximation does not necessarily detract from its usefulness because all models are "
          "approximations. Essentially, all models are wrong, but some are useful.",
          note="Box and Draper (1987), p. 424, as quoted by Wikipedia (secondary source); the deck cites 1979, whose text is not open")
    quote("exo_acknowledgement", "exo_ack",
          "This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, "
          "under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.")
    quote("exo_pscomppars_doi", "exo_doi", "Planetary Systems Composite Parameters Table", value="10.26133/NEA13",
          note="the DOI listed beside the table on the archive's DOI page")
    if "10.26133/NEA13" not in page_text("exo_doi"):
        sys.exit("exo DOI not found")
    co2_head = fetch("co2").read_text()
    t = "These data are made freely available to the public and the scientific"
    if t not in co2_head:
        sys.exit("co2 header changed")
    put("co2_terms", "These data are made freely available to the public and the scientific community in the belief that their "
        "wide dissemination will lead to greater understanding and new scientific insights.", "",
        "quoted from the file's header", source=SOURCES["co2"][0])


_ROWS: list = []


def main():
    global _ROWS
    rows, vals, exact, means3, counted = vilnius()
    _ROWS = rows
    part1(exact)
    x, y, L, S_flat = part2(means3, exact)
    part3(x, y, L, S_flat, means3, exact, vals, counted)
    cern(x, y, L)
    planets()
    seminar(vals, exact, counted)
    published()
    out = {
        "about": "P10 · Fitting by Gradient Descent: every number of the brief, recomputed by "
                 "figures/src/data2027/p10_10_fitting_by_gradient_descent.py",
        "accessed": ACCESSED,
        "sources": {k: {"address": v[0], "sha256": sha256(CACHE / v[1]), "bytes": (CACHE / v[1]).stat().st_size}
                    for k, v in SOURCES.items()},
        "numbers": NUM,
    }
    (OUT / "p10.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(NUM)} numbers -> {OUT / 'p10.json'}")


if __name__ == "__main__":
    main()
