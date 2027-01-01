"""Chapter 8: every number typed in the text, recomputed from the data files.

Run by `book.mjs check`: 08.py <chapter.md> <p9.json> <folder with morley.csv and newcomb.csv>

Numbers written as {n}`key` or %{key} come from p9.json and code output is compared by the
builder. What is left are numbers typed by hand in worked steps, exercises and
solutions. Each of them with a decimal point or with three or more digits must be in
COMPUTED (worked out here from the raw data) or in STATED (taken from a source, named).
A number in neither list stops the check, so none is added without a check of it.
"""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

page, numbers, folder = sys.argv[1:]
v = np.genfromtxt(Path(folder) / "morley.csv", delimiter=",", names=True)["Speed"]
t = np.genfromtxt(Path(folder) / "newcomb.csv", delimiter=",", names=True)["dat"]
rg = json.loads((Path(numbers).parent / "p9_rutherford.json").read_text())
n = np.array(rg["intervals"])
k = np.arange(len(n))
I, II, III, IV = (np.array(rg["parts"][p]) for p in ("I", "II", "III", "IV"))
root = math.sqrt
c = 299_792.458
COMPUTED, STATED = {}, {}


def is_(text, value, why=""):
    """The printed text is the value rounded to the digits it shows."""
    digits = len(text.partition(".")[2])
    if f"{abs(value):.{digits}f}" != text:
        raise SystemExit(f"{page}: {text} is typed, {value} computed {why}")
    COMPUTED[text] = value


# Michelson
mean, s = v.mean(), v.std(ddof=1)
is_("852.4", mean), is_("79.0", s), is_("7.9", s / 10), is_("299852", 299_000 + mean), is_("79", s)
for text, x in zip(("850", "740", "900", "1070", "930"), v):
    is_(text, x)
four, d = v[:4], v[:4] - v[:4].mean()
is_("890.0", four.mean()), is_("150", d[1]), is_("180", d[3])
for text, x in zip(("1600", "22500", "100", "32400"), d ** 2):
    is_(text, x)
is_("56600", (d ** 2).sum()), is_("137.4", four.std(ddof=1)), is_("68.7", four.std(ddof=1) / 2)
is_("620", v.min()), is_("217.6", 1070 - mean)
nxt = v[4:8]
is_("930", nxt[0]), is_("850", nxt[1]), is_("950", nxt[2]), is_("980", nxt[3])
is_("3710", nxt.sum()), is_("927.5", nxt.mean()), is_("9275", ((nxt - nxt.mean()) ** 2).sum())
for text, x in zip(("2.5", "77.5", "22.5", "52.5"), nxt - nxt.mean()):
    is_(text, x)
is_("55.6", nxt.std(ddof=1)), is_("27.8", nxt.std(ddof=1) / 2)
is_("37.5", nxt.mean() - four.mean())
both = math.hypot(nxt.std(ddof=1) / 2, four.std(ddof=1) / 2)
is_("74.1", both), is_("0.5", 37.5 / both)
is_("17.7", s / root(20)), is_("15.4", v.reshape(5, 20).mean(axis=1).std(ddof=1) / root(5))
is_("0.8", s / 100), is_("149", (mean - 734.5) / (s / 100))
is_("118", mean - 734.5), is_("299850", 299_000 + v[0])
is_("299711.9", 299_000 + json.loads(Path(numbers).read_text())["numbers"]["ref4.values"]["value"][1])
is_("299700.5", c - 80 - 12), is_("299944", 299_000 + round(mean) + 12 + 80), is_("151.5", 299_944 - c)
is_("400", 100 * 2 ** 2)
pairs = v.reshape(50, 2) - v.reshape(50, 2).mean(axis=0)     # from the mean of the 50 first, and of the 50 second runs
a2, ab = (pairs ** 2).sum() / 49, 2 * pairs.prod(axis=1).sum() / 49
is_("12550", round(a2, -1)), is_("6220", round(ab, -1)), is_("18770", round(a2 + ab, -1))
order = np.random.default_rng(2027).permutation(100)
mixed = v[order].reshape(50, 2) - v[order].reshape(50, 2).mean(axis=0)
a2, ab = (mixed ** 2).sum() / 49, 2 * mixed.prod(axis=1).sum() / 49
is_("12610", round(a2, -1)), is_("140", round(ab, -1)), is_("12470", round(a2 + ab, -1))
m20 = np.random.default_rng(2027).choice(v, size=(2000, 20)).mean(axis=1)
is_("96.2", 100 * np.mean(np.abs(m20 - mean) <= 2 * s / root(20)) + 1e-9)
is_("62.5", json.loads(Path(numbers).read_text())["numbers"]["days.within_s"]["value"])
is_("19.8", 62.4738 / root(10)), is_("940.0", v[16:26].mean()), is_("87.6", v[16:26].mean() - mean)

# Rutherford and Geiger
N, total = n.sum(), (k * n).sum()
lam = total / N
is_("2608", N), is_("2607", N - 1), is_("10097", total), is_("3.8715", lam), is_("3.87", lam), is_("1.97", root(lam))
for text, x in zip(("57", "203", "383", "525", "532", "408", "273", "139", "45"), n):
    is_(text, x)
is_("19560", 7.5 * N), is_("0.5162", total / 19560), is_("0.0051", root(total) / 19560), is_("1.0", 100 / root(total))
is_("0.5213", 0.5162 + 0.0051), is_("0.5111", 0.5162 - 0.0051), is_("1.937", 1 / 0.5162)
is_("0.019", 0.0051 / 0.5162 ** 2), is_("3.75", 1 / 0.5162 ** 2)
expected = [N * math.exp(-lam) * lam ** i / math.factorial(i) for i in k]
is_("68.0", expected[8]), is_("8.2", root(expected[8])), is_("3.4", (45 - expected[8]) / root(45))
is_("508.4", expected[4]), is_("14.3", 408 - expected[5]), is_("20.2", root(408)), is_("0.7", (408 - expected[5]) / root(408))
is_("260", 57 + 203), is_("16.1", root(260))
is_("0.0000387", lam / 1e5), is_("0.99996", 1 - lam / 1e5)
A, B, C, D = (((k * p).sum(), p.sum()) for p in (I, II, III, IV))
is_("5513", A[0] + B[0]), is_("1388", A[1] + B[1]), is_("4584", C[0] + D[0]), is_("1220", C[1] + D[1])


def z_of(one, two):
    (a, x), (b, y) = ((sum(p[0] for p in q), sum(p[1] for p in q)) for q in (one, two))
    return (a / x - b / y) / math.hypot(root(a) / x, root(b) / y)


is_("0.0535", root(5513) / 1388), is_("0.0555", root(4584) / 1220), is_("2.8", z_of((A, B), (C, D)))
others = sorted(abs(z_of(*q)) for q in (((A, C), (B, D)), ((A, D), (B, C))))
COMPUTED.pop("0.8"), is_("0.8", others[0]), is_("0.9", others[1])

# the Gaussian
area = lambda z: 100 * math.erf(z / root(2))
is_("68.3", area(1)), is_("95.4", area(2)), is_("99.7", area(3)), is_("31.7", 100 - area(1)), is_("4.6", 100 - area(2))
is_("95.45", area(2)), is_("4.55", 100 - area(2)), is_("0.0455", 1 - area(2) / 100), is_("22.8", 5 * (100 - area(2)) + 1e-3)
is_("4.8", root(22.75)), is_("0.607", math.exp(-0.5))
top = 1 / (79.0 * root(2 * math.pi))
is_("0.00505", top), is_("0.252", 50 * top), is_("15.3", 5000 * top * math.exp(-0.5))
is_("3.3", 12 - 5000 * top * math.exp(-0.5)), is_("5.3", 10 - 5000 * top * math.exp(-0.5))

# the Higgs boson
sa, sc = math.hypot(0.4, 0.4), math.hypot(0.4, 0.5)
is_("0.57", sa), is_("0.64", sc), is_("0.566", sa), is_("0.640", sc), is_("0.7", 126.0 - 125.3)
wa, wc = sa ** -2, sc ** -2
is_("3.125", wa), is_("2.439", wc), is_("5.564", wa + wc), is_("0.42", (wa + wc) ** -0.5)
mass = (wa * 126.0 + wc * 125.3) / (wa + wc)
is_("125.69", mass), is_("0.60", mass - 125.09), is_("1.4", (mass - 125.09) * root(wa + wc))
is_("0.24", math.hypot(0.21, 0.11)), is_("0.105", 0.21 / 2), is_("0.15", math.hypot(0.105, 0.11))
is_("0.021", 0.21 / 10), is_("0.112", math.hypot(0.021, 0.11))

# exercises with numbers of their own, and small steps
is_("10.05", root(101)), is_("5.33", 1600 / 300), is_("0.13", 40 / 300), is_("2.5", 100 * 40 / 1600), is_("0.01", 1 / root(10_000))
is_("1875", 10_000 / (1600 / 300)), is_("6.25", 1875 / 300), is_("300", 400 - 100), is_("22.4", root(500))
V = lambda r: 4 / 3 * math.pi * r ** 3
is_("4188.8", V(10)), is_("4315.7", V(10.1)), is_("4064.4", V(9.9)), is_("126.9", V(10.1) - V(10)), is_("124.4", V(10) - V(9.9))
is_("1256.6", 4 * math.pi * 100), is_("125.7", 4 * math.pi * 100 * 0.1), is_("4190", round(V(10), -1)), is_("130", round(4 * math.pi * 10, -1))
is_("1000", 10 ** 3), is_("20.10", 20 + 2 * 0.05), is_("19.90", 20 - 2 * 0.05), is_("0.10", 2 * 0.05)
is_("1.01", 1 + 1 / 100), is_("0.995", 1.01 ** -0.5), is_("852.4", mean)
assert sorted(t)[:2] == [-44, -2] and len(t) == 66

is_("101", 10**2 + 1**2), is_("10.05", root(101))
STATED |= {
    "299792.458": "c, by the definition of the metre", "299000": "the scale of the file", "2000": "a limit of wording",
    "299734.5": "help pages of MASS and HistData", "1.00027": "Ciddor's formula at 24.7 °C, see p9.json air.*",
    "24.7": "mean of Michelson's temperature column, p9.json michelson.temp_C_mean", "7.5": "length of an interval, the paper of 1910",
    "126.0": "ATLAS 2012", "125.3": "CMS 2012", "0.4": "ATLAS and CMS 2012", "125.09": "ATLAS and CMS 2015", "0.21": "the same",
    "0.11": "the same", "0.94": "mass of the proton in GeV, PDG", "33.02": "help page of MASS", "10000": "a chosen number of runs or events",
    "100000": "moments of an interval, a chosen number", "0.05": "a chosen ±", "90": "", "110": "", "89.5": "half steps of a count", "110.5": "the same",
    "500": "exercise", "20.00": "exercise", "10.0": "exercise", "0.1": "exercise", "10.1": "exercise", "9.9": "exercise",
    "1879": "year", "1910": "year", "1882": "year", "1977": "year", "2012": "year", "2011": "year", "2015": "year", "2026": "year",
    "24800": "scale of newcomb.csv", "7.901054781905178": "s / sqrt(N) as Python prints it",
}
assert repr(float(s / np.sqrt(v.size))) == "7.901054781905178" and abs(float(s / np.sqrt(v.size)) - s / 10) < 1e-12

text = Path(page).read_text()
text = text.split("---", 2)[2]
text = re.sub(r"```(python|text)\n.*?```", " ", text, flags=re.S)
text = re.sub(r"\{n\}`[^`]+`|%\{[^}]+\}|\]\([^)]*\)|\[@[^\]]*\]|figures/\S+|^:(label|width):.*$", " ", text, flags=re.M)
text = re.sub(r"(?<=\d)(\\,|[ \u2009\u202f])(?=\d{3}(?!\d))", "", text)   # groups of three digits
typed = re.findall(r"(?<![\w.])\d+(?:\.\d+)?", text)
typed = [x for x in typed if "." in x or len(x) >= 3]
missing = sorted({x for x in typed if x not in COMPUTED and x not in STATED})
if missing:
    raise SystemExit(f"{page}: typed and not checked: {', '.join(missing)}")
inside = sum(x in COMPUTED for x in typed)
print(f"{len(typed)} typed numbers: {inside} recomputed from the data, {len(typed) - inside} stated with a source")
