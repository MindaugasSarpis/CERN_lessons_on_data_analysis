#!/usr/bin/env python3
"""P6 · Algorithms and Data Structures: every number of the brief, from the files.

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p6_06_algorithms_and_data_structures.py
    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p6_06_algorithms_and_data_structures.py --measure

It reads (or first downloads) four open files into a cache OUTSIDE the
repository (~/claude_sessions/data-cache/course2027/p6/, or
$COURSE2027_CACHE/p6) and fails if one of them is not the copy whose
SHA-256 was recorded on 17 Dec 2026:

  ghcnd-stations.txt   GHCN-Daily's station list (NOAA NCEI)
  ghcnd-countries.txt  the FIPS country codes of that list
  readme.txt           GHCN-Daily's readme (the format, the -999.9 mark)
  airports.csv         OurAirports (the seminar's problem)

Published facts (NOAA's terms, OurAirports' terms, Knuth's sentence, Allen's
abstract, Kazbek, Sovetsk, Python's string hash) are quoted from pages saved
in the cache (pages/); the script fails if a quoted line is not on its page.

Then it computes every number of the brief
(docs/superpowers/specs/2027-briefs/P6-06-algorithms-and-data-structures.md),
compares each with the value the brief wrote (field "brief"; "agrees") and
writes, all deterministic, sorted keys:

  lectures/content/data2027/p6.json            name -> {value, unit, how[, brief, agrees, source, quote]}
  lectures/content/data2027/p6_halving.json    HalvingSearch: five presets, their traces
  lectures/content/data2027/p6_halving_file.json  HalvingSearch on the file as it comes, and sorted first
  lectures/content/data2027/p6_cost.json       CostCurves: the range of N, the presets, the counted points
  lectures/content/data2027/p6_hash.json       HashBuckets: the 22 LH ids, 4/8/16/32 buckets
  lectures/content/data2027/p6_sort.json       SortSteps: the eight, the 32 LG stations, counts
  lectures/content/data2027/p6_tally.json      TallyByKey: 30 rows (seed 2027) and the full tally
  lectures/content/data2027/p6_lh22.json       the 22 LH stations (figures: halving, buckets, pairs)
  lectures/content/data2027/p6_sorted_elev.json  the sorted real elevations, thinned (figure), and
                                                 SortedShare: the value at each share from 1 to 99%
  lectures/content/data2027/p6_ids2000.json    the machine check's 2000 ids

With --measure it also times the runs the brief marks *measure* and writes
lectures/content/data2027/p6_measured.json (machine, Python, date): run
times differ from run to run, so they never enter p6.json.
"""
from __future__ import annotations

import argparse
import bisect
import csv
import datetime as dt
import hashlib
import html
import io
import json
import math
import os
import platform
import random
import re
import statistics
import sys
import time
import urllib.request
from collections import Counter
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
CACHE = Path(os.environ.get("COURSE2027_CACHE",
                            Path.home() / "claude_sessions" / "data-cache" / "course2027")) / "p6"
ACCESSED = "2026-12-17"
UA = "Mozilla/5.0 (course data script)"

# key: (address, file in the cache, sha256, bytes, licence)
GHCN_LICENCE = ('NOAA record gov.noaa.ncdc:C00861, "Use Constraints": "Cite as: Menne, Matthew J., '
                '[ten more authors] (2012): Global Historical Climatology Network - Daily (GHCN-Daily), '
                'Version 3. [...] doi:10.7289/V5D21VHZ [access date]."; "Fees": "In most cases, '
                'electronic downloads of the data are free."; no licence named, not CC0; no WMO '
                'Resolution 40 sentence (record read 17 Dec 2026)')
DATA = {
    "stations": ("https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt",
                 "ghcnd-stations.txt",
                 "c0269123866a93632092b211a78aa8263a48ebcf8636e361b80351d1b6822056", 11441526,
                 GHCN_LICENCE),
    "countries": ("https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-countries.txt",
                  "ghcnd-countries.txt",
                  "dfc325c0f89cc6f95e03ed5d4155a78b644ad28b044017c76fcb709df104df7f", 3659,
                  GHCN_LICENCE),
    "readme": ("https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt",
               "readme.txt",
               "0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6", 29587,
               GHCN_LICENCE),
    # airports.csv changes daily: the copy of 21 Dec 2026 (86 585 rows; 86 551 on 17 Dec).
    # Germany's and Lithuania's rows and nearest pairs are the same in both copies.
    "airports": ("https://davidmegginson.github.io/ourairports-data/airports.csv",
                 "airports.csv",
                 "5f4bdad6f2efd9f188621b24601785694409fca297d22d5e0b14cb5a34dbbe2a", 12791109,
                 'OurAirports, https://ourairports.com/data/: "All data is released to the Public '
                 'Domain, and comes with no guarantee of accuracy or fitness for use." (read 17 Dec 2026)'),
}
# Web pages, saved on 17 Dec 2026. A page that changed is reported, not fatal:
# the quote check below is what protects each published number.
PAGES = {
    "noaa_record": ("https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html",
                    "pages/noaa_C00861.html", "81e70482afd56c65c684edbc14d3532040b30d347f4293e836e7373c3bb60323"),
    "ourairports": ("https://ourairports.com/data/", "pages/ourairports_data.html",
                    "c6c8554e40fdecc79d5b02178d087f1fcd9128af00704da9b3b7dbb20f1eb3ae"),
    "allen_arxiv": ("https://arxiv.org/abs/1912.09161", "pages/arxiv_allen.html",
                    "0461cd7e342887d27c8881973453b7b1f063c4e483c1508022d211fcf9b1595c"),
    "allen_paper": ("https://doi.org/10.1007/s41781-020-00039-7", "pages/springer_allen.html",
                    "0aba65800521da76ff228ad438b9d8c43f7c28dc8e6131bf84c1679ae6266005"),
    "knuth": ("https://www.informit.com/articles/article.aspx?p=2221792", "pages/informit_taocp_1_1.html",
              "11855c910ab4bfe79fb5f5673980f6649ed64f84052d352a5ca362bd600bcf01"),
    "kazbek_wiki": ("https://en.wikipedia.org/w/api.php?action=query&prop=extracts|revisions&explaintext=1"
                    "&titles=Mount_Kazbek&format=json&rvprop=content&rvslots=main",
                    "pages/wiki_kazbek.json", "d4c6cad0f38e5ffa1920411e5df65d244e72d2df829e720f22b2b697565e114c"),
    "kazbek_cg": ("https://climbinggeorgia.com/?p=4372", "pages/climbinggeorgia_kazbek.html",
                  "b531522e41e16ac71482297e05400d2270fd4522d3ad1360c60355b450b1ff8b"),
    "kazbek_vle": ("https://www.vle.lt/straipsnis/kazbekas/", "pages/vle_kazbekas.html",
                   "ddd62c0dc3f53d169f3101c91ea4fd407afd47b44c4d12ba248f518c91501de4"),
    "gergeti_wiki": ("https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1"
                     "&titles=Gergeti_Glacier|Gergeti&format=json",
                     "pages/wiki_gergeti.json", "9fbfe5f583373a4f14f6f1012981621e4701bcc144f0db6f00d271c646937876"),
    "sovetsk_wiki": ("https://en.wikipedia.org/w/api.php?action=query&prop=extracts|coordinates&explaintext=1"
                     "&titles=Sovetsk,_Kaliningrad_Oblast&format=json",
                     "pages/wiki_sovetsk.json", "1762f702118bb862ac799173efdcfea6a1d965f831bffac2c52e35ab2f810e64"),
    "pep456": ("https://peps.python.org/pep-0456/", "pages/pep456.html",
               "2bc9d31ed30923d9358a062882bbf3e5a7388db362a6fa8e01d476c608371cf9"),
    "py311": ("https://docs.python.org/3/whatsnew/3.11.html", "pages/python_whatsnew_311.html",
              "41f0196bbc1142a1e4eb97acbeddb14cfe3c9abfcfb7d86e9b04d7f48357e2c7"),
}

R_EARTH_KM = 6371.0   # the mean radius the seminar's haversine uses
SEED = 2027


# ---------------------------------------------------------------- files
def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(address: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(address, headers={"User-Agent": UA})
    last = None
    for _ in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                path.write_bytes(r.read())
            return
        except OSError as e:          # a timeout or a refused connection: try again
            last = e
            time.sleep(5)
    sys.exit(f"could not download {address}: {last}")


def data_file(key: str) -> Path:
    address, name, digest, size, _ = DATA[key]
    path = CACHE / name
    if not path.exists():
        download(address, path)
    got = sha256(path)
    if got != digest:
        sys.exit(f"{key}: {path} has sha256 {got}, recorded {digest} on {ACCESSED}. "
                 "The file changed: recompute, compare every number with the slides, "
                 "then record the new checksum.")
    if path.stat().st_size != size:
        sys.exit(f"{key}: {path} has {path.stat().st_size} bytes, recorded {size}")
    return path


PAGE_CHANGED: list[str] = []


def page_text(key: str) -> str:
    address, name, digest = PAGES[key]
    path = CACHE / name
    if not path.exists():
        download(address, path)
    if sha256(path) != digest:
        PAGE_CHANGED.append(key)
    raw = path.read_text(encoding="utf-8", errors="replace")
    if name.endswith(".json"):
        parts: list[str] = []

        def walk(o):
            if isinstance(o, dict):
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
            elif isinstance(o, str):
                parts.append(o)
        walk(json.loads(raw))
        raw = "\n".join(parts)
    else:
        raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
        raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return norm(raw)


def norm(s: str) -> str:
    return " ".join(s.replace("’", "'").replace("“", "\"").replace("”", "\"").replace("–", "-").split())


# ---------------------------------------------------------------- registry
NUM: dict[str, dict] = {}


def put(name, value, unit, how, brief=None, **extra):
    """One number. brief: the value the brief writes, compared with value."""
    if name in NUM:
        raise KeyError(f"duplicate number {name}")
    entry = {"value": value, "unit": unit, "how": how, **extra}
    if brief is not None:
        entry["brief"] = brief
        entry["agrees"] = value == brief
    NUM[name] = entry


def quote(name, key, text, value=None, unit="", how=""):
    """A published fact: the quoted line must stand on the saved page."""
    if norm(text) not in page_text(key):
        sys.exit(f"{name}: the quoted line is not on {PAGES[key][0]}:\n{text}")
    put(name, value if value is not None else text, unit,
        how or f"quoted from the source, opened on {ACCESSED}",
        source=PAGES[key][0], quote=text)


def readme_quote(name, text, value=None, unit=""):
    page = norm(data_file("readme").read_text(encoding="ascii"))
    if norm(text) not in page:
        sys.exit(f"{name}: the quoted line is not in readme.txt:\n{text}")
    put(name, value if value is not None else text, unit, "quoted from GHCN-Daily's readme.txt",
        source=DATA["readme"][0], quote=text)


def r1(x):
    return round(float(x), 1)


def haversine_km(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R_EARTH_KM * math.asin(math.sqrt(a))


# ---------------------------------------------------------------- algorithms as on the slides
def halving(lst, wanted):
    """The loop of slide 15, with a trace: (found_index or None, trace).

    trace: one row per middle read: (ids left, middle index, verdict)."""
    low, high = 0, len(lst) - 1
    trace = []
    while low <= high:
        middle = (low + high) // 2
        left = high - low + 1
        if lst[middle] == wanted:
            trace.append((left, middle, "found"))
            return middle, trace
        if lst[middle] < wanted:
            trace.append((left, middle, "smaller"))
            low = middle + 1
        else:
            trace.append((left, middle, "larger"))
            high = middle - 1
    return None, trace


def selection_sort(values):
    a = list(values)
    comparisons = swaps = 0
    pairs = Counter()
    for start in range(len(a) - 1):
        smallest = start
        for later in range(start + 1, len(a)):
            comparisons += 1
            pairs[frozenset((a[later], a[smallest]))] += 1
            if a[later] < a[smallest]:
                smallest = later
        if smallest != start:
            swaps += 1
        a[start], a[smallest] = a[smallest], a[start]
    return a, comparisons, swaps, pairs


def insertion_sort(values):
    a = list(values)
    comparisons = moves = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                moves += 1
                j -= 1
            else:
                break
        a[j + 1] = key
    return a, comparisons, moves


def merge_sort(values, depth=0, levels=None):
    """Top-down merge sort, the left half the smaller: (sorted, comparisons, per-level counts)."""
    if levels is None:
        levels = Counter()
    if len(values) <= 1:
        return list(values), 0, levels
    mid = len(values) // 2
    left, cl, _ = merge_sort(values[:mid], depth + 1, levels)
    right, cr, _ = merge_sort(values[mid:], depth + 1, levels)
    out, i, j, c = [], 0, 0, 0
    while i < len(left) and j < len(right):
        c += 1
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    levels[depth] += c
    return out, cl + cr + c, levels


def merge_count(values):
    """Comparisons of the same merge sort, iterative bookkeeping-free (for the 133 041 ids)."""
    return merge_sort(values)[1]


def course_percentile(sorted_values, share: Fraction):
    """The course's one rule (brief 5.5): share × N places along the sorted values;
    a whole number: halfway between that value and the next; otherwise the next value up."""
    pos = share * len(sorted_values)
    if pos.denominator == 1:
        k = int(pos)
        return (sorted_values[k - 1] + sorted_values[k]) / 2, (k, k + 1)
    k = math.ceil(pos)
    return sorted_values[k - 1], (k,)


def code_sum(s):
    return sum(ord(c) for c in s)


def poly31(s):
    h = 0
    for c in s:
        h = h * 31 + ord(c)
    return h


def bucket_lookup_mean(keys, nbuckets, h):
    """Buckets filled in the order of keys; a lookup of a key compares the keys before it
    in its bucket and itself. Returns (sizes, mean comparisons, fullest, used)."""
    sizes = Counter(h(k) % nbuckets for k in keys)
    total = sum(s * (s + 1) // 2 for s in sizes.values())
    return sizes, Fraction(total, len(keys)), max(sizes.values()), len(sizes)


def next_char(c):
    """The 2000 ids' change: the last character replaced by the next one ("9" -> "0", "Z" -> "A")."""
    if c.isdigit():
        return str((int(c) + 1) % 10)
    if c == "Z":
        return "A"
    if c == "z":
        return "a"
    return chr(ord(c) + 1)


def make_2000(ids):
    """Brief 4.1: random.Random(2027); 1000 ids drawn from the list; 1000 more drawn and their
    last character replaced by the next one; shuffled."""
    rng = random.Random(SEED)
    kept = rng.sample(ids, 1000)
    changed = [s[:-1] + next_char(s[-1]) for s in rng.sample(ids, 1000)]
    wanted = kept + changed
    rng.shuffle(wanted)
    return wanted, kept, changed


# ---------------------------------------------------------------- the computation
def compute():
    raw = data_file("stations").read_bytes()
    text = raw.decode("ascii")
    lines = text.split("\n")
    assert lines[-1] == ""
    lines = lines[:-1]
    N = len(lines)
    ids = [ln[:11] for ln in lines]
    lat = [float(ln[12:20]) for ln in lines]
    lon = [float(ln[21:30]) for ln in lines]
    elev = [float(ln[31:37]) for ln in lines]
    name = [ln[41:71].strip() for ln in lines]
    line_of = {s: i + 1 for i, s in enumerate(ids)}
    assert len(line_of) == N, "ids are not unique"
    VIL, KAU, ABSENT = "LH000026730", "LH000026629", "LH000026731"

    # ---- 1.1 the file
    put("lines_N", N, "lines", "lines of ghcnd-stations.txt", brief=133041)
    put("bytes", len(raw), "bytes", "size of the file", brief=11441526)
    put("bytes_is_N_times_86", len(raw) == N * 86, "", "every line 85 characters + newline", brief=True)
    put("line_width", sorted({len(ln) for ln in lines}), "characters", "lengths of the lines", brief=[85])
    marks = sum(1 for e in elev if e == -999.9)
    put("elev_marks", marks, "lines", "lines whose elevation (columns 32-37) is -999.9", brief=4737)
    put("elev_marks_pct", round(100 * marks / N, 1), "%", "marks / N × 100", brief=3.6)
    put("line_vilnius", line_of[VIL], "line", "line of LH000026730 in the file", brief=41656)
    put("row_verbatim", lines[line_of[VIL] - 1].rstrip(), "", "line 41 656 verbatim (trailing spaces dropped)",
        brief="LH000026730  54.6331   25.1000  156.0    VILNIUS                        GSN     26730")
    countries = {}
    for ln in data_file("countries").read_text(encoding="ascii").splitlines():
        countries[ln[:2]] = ln[3:].strip()
    put("countries_lines", len(countries), "lines", "lines of ghcnd-countries.txt", brief=219)
    put("fips_LH_LT_AS", [countries["LH"], countries["LT"], countries["AS"]], "",
        "names of LH, LT, AS in ghcnd-countries.txt", brief=["Lithuania", "Lesotho", "Australia"])
    put("cells_first4_last", ids[:4] + [ids[-1]], "", "first four ids and the last",
        brief=["ACW00011604", "ACW00011647", "AE000041196", "AEM00041194", "ZI000067991"])
    lower = sum(1 for s in ids if s != s.upper())
    put("ids_with_lowercase", lower, "ids", "ids that contain a lower-case letter", brief=1679)

    # ---- the 22 LH stations
    lh = [i for i, s in enumerate(ids) if s.startswith("LH")]
    put("lh_count", len(lh), "stations", "ids beginning with LH", brief=22)
    put("lh_lines", [lh[0] + 1, lh[-1] + 1], "lines", "first and last line of the LH ids", brief=[41636, 41657])
    put("lh_contiguous", lh == list(range(lh[0], lh[-1] + 1)), "", "the LH lines are one block", brief=True)
    lh_ids = [ids[i] for i in lh]
    put("lh_in_order", lh_ids == sorted(lh_ids), "", "the 22 LH ids are in order in the file", brief=True)
    put("lh_vilnius_place", lh_ids.index(VIL) + 1, "place", "Vilnius among the 22", brief=21)
    sov = ids.index("LH000026614")
    put("sovetsk", {"id": ids[sov], "line": sov + 1, "place_in_22": lh_ids.index(ids[sov]) + 1,
                    "lat": lat[sov], "lon": lon[sov], "elev": elev[sov], "name": name[sov]},
        "", "the LH line named SOVETSK",
        brief={"id": "LH000026614", "line": 41647, "place_in_22": 12, "lat": 55.08, "lon": 21.93,
               "elev": 37.0, "name": "SOVETSK"})
    lh_names = [name[i] for i in lh]
    lh_elev = [elev[i] for i in lh]
    put("lh_names_file_order", lh_names, "", "names of the 22, file order")
    put("lh_elevations", [int(e) if e == int(e) else e for e in lh_elev], "m", "elevations of the 22, file order",
        brief=[15, 64, 6, 153, 166, 106, 58, 60, 168, 5, 3, 37, 35, 69, 111, 77, 106, 73, 59, 133, 156, 111])
    largest, comps = lh_elev[0], 0
    for v in lh_elev[1:]:
        comps += 1
        if v > largest:
            largest = v
    put("lh_largest_elev", [largest, name[lh[lh_elev.index(largest)]], comps], "[m, name, comparisons]",
        "the loop of slide 9", brief=[168.0, "DUKSTAS", 21])
    put("lh_first_four", lh_names[:4], "", "the first four of the 22 (slide 11)",
        brief=["PALANGA", "VEJAYCHAY", "KLAIPEDA", "TELCHAJ"])
    by_name = {name[i]: elev[i] for i in lh}
    put("trace_four", [by_name[n] for n in ("KAUNAS", "KLAIPEDA", "VILNIUS", "SIAULIAI")], "m",
        "elevations of Kaunas, Klaipeda, Vilnius, Siauliai (slide 7)", brief=[77.0, 6.0, 156.0, 106.0])
    tally6 = ["LH000026730", "EN000026027", "LG000026218", "LH000026629", "EN000026029", "LG000026227"]
    put("tally_six_in_file", all(s in line_of for s in tally6), "", "the six ids of slide 31 are in the file",
        brief=True)

    # ---- scanning
    put("scan_vilnius", line_of[VIL], "steps", "a scan reads ids from line 1 to Vilnius", brief=41656)
    put("scan_worst", N, "steps", "an id that is not there: every line", brief=133041)
    put("scan_mean_4", float(Fraction(1 + 2 + 3 + 4, 4)), "steps", "(1+2+3+4) / 4", brief=2.5)
    put("scan_mean_22", [sum(range(1, 23)), float(Fraction(sum(range(1, 23)), 22))], "[sum, steps]",
        "(1+...+22) / 22", brief=[253, 11.5])
    put("scan_mean_N", float(Fraction(1 + N, 2)), "steps", "(1 + N) / 2", brief=66521.0)
    put("lh_scan_vilnius", lh_ids.index(VIL) + 1, "steps", "scan of the 22 for Vilnius (slide 10)", brief=21)
    put("factor_scan_halving_vilnius", round(line_of[VIL] / 17), "", "41 656 / 17", brief=2450)

    # ---- halving on the sorted list
    srt = sorted(ids)
    sline = {s: i + 1 for i, s in enumerate(srt)}
    put("sorted_line_vilnius", sline[VIL], "place", "Vilnius in the sorted list", brief=41656)
    names_by_id = dict(zip(ids, name))
    f, tr = halving(srt, VIL)
    put("halving_vilnius_steps", len(tr), "steps", "the loop of slide 15 on the sorted ids", brief=17)
    put("halving_vilnius_left", [t[0] for t in tr], "ids", "ids left before each step",
        brief=[133041, 66520, 33260, 16629, 8314, 4156, 2077, 1038, 518, 258, 128, 64, 31, 15, 7, 3, 1])
    put("halving_vilnius_middles", [[srt[t[1]], t[1] + 1] for t in tr], "[id, place]",
        "the middle read at each step (place in the sorted list, 1-based)",
        brief=[["US1GAMT0005", 66521], ["CAN08205900", 33260], ["SF000298630", 49890],
               ["KZ000038444", 41575], ["MXN00024141", 45732], ["MXN00012201", 43653],
               ["MXN00007021", 42614], ["MXN00002020", 42094], ["ML000061270", 41834],
               ["LYM00062120", 41704], ["LH000026515", 41639], ["LT002970830", 41671],
               ["LH000026728", 41655], ["LOM00011826", 41663], ["LO000011934", 41659],
               ["LH000026737", 41657], ["LH000026730", 41656]])
    _, trl = halving(srt, srt[-1])
    put("halving_last_id", [srt[-1], len(trl)], "[id, steps]", "the last id of the sorted list",
        brief=["ZI000067991", 18])
    put("halving_last_left", [t[0] for t in trl], "ids", "ids left before each step, the last id",
        brief=[133041, 66520, 33260, 16630, 8315, 4157, 2078, 1039, 519, 259, 129, 64, 32, 16, 8, 4, 2, 1])
    steps_all = Counter(len(halving(srt, s)[1]) for s in srt)
    put("halving_steps_histogram", {str(k): v for k, v in sorted(steps_all.items())}, "ids",
        "ids found in k steps, every id of the sorted list")
    put("halving_found_17_18", [steps_all[17], steps_all[18]], "ids", "ids found in 17 and in 18 steps",
        brief=[65536, 1970])
    put("halving_mean_steps", round(sum(k * v for k, v in steps_all.items()) / N, 2), "steps",
        "mean over all ids", brief=16.03)
    put("halving_max_steps", max(steps_all), "steps", "the most any id needs", brief=18)
    _, trk = halving(srt, KAU)
    put("halving_kaunas", [len(trk), sline[KAU]], "[steps, place]", "Kaunas on the sorted list",
        brief=[15, 41651])
    _, trf = halving(srt, srt[0])
    put("halving_first_id", [srt[0], len(trf)], "[id, steps]", "the first id", brief=["ACW00011604", 17])
    fa, tra = halving(srt, ABSENT)
    put("halving_absent", [ABSENT, fa is None, len(tra)], "[id, not found, steps]", "an id not in the list",
        brief=["LH000026731", True, 17])
    put("log2_N", round(math.log2(N), 2), "", "log2 133 041", brief=17.02)
    put("pow2_17_18", [2 ** 17, 2 ** 18], "", "", brief=[131072, 262144])
    put("halving_bound_N_2N_1e6_2e6",
        [math.floor(math.log2(n)) + 1 for n in (22, 1000, N, 2 * N, 10 ** 6, 2 * 10 ** 6)], "steps",
        "most middles the loop reads for N = 22, 1000, N, 2N, 10^6, 2×10^6 (floor(log2 N) + 1)",
        brief=[5, 10, 18, 19, 20, 21])
    put("two_N", 2 * N, "ids", "", brief=266082)
    put("pow2_16", 2 ** 16, "", "", brief=65536)
    # one rule: a step leaves at most half of what was left, rounded down, so k steps are enough once 2^k > N
    def enough(n):
        k = 0
        while 2 ** k <= n:
            k += 1
        return k
    ns = (8, 22, 1000, 1024, 2 ** 17, N, 2 * N, 10 ** 6, 2 * 10 ** 6)
    put("halving_enough", {str(n): [enough(n), 2 ** enough(n)] for n in ns}, "[steps, 2^steps]",
        "the first k with 2^k > N (slide 19)",
        brief={"8": [4, 16], "22": [5, 32], "1000": [10, 1024], "1024": [11, 2048], "131072": [18, 262144],
               str(N): [18, 262144], str(2 * N): [19, 524288], "1000000": [20, 1048576], "2000000": [21, 2097152]})
    longest = {}
    for n in ns[:-3]:
        places = range(n)
        longest[str(n)] = max(len(halving(places, w)[1]) for w in places)
    put("halving_longest_counted", longest, "steps", "the loop of slide 15 run for every value of a sorted list of N",
        brief={str(n): enough(n) for n in ns[:-3]})
    put("log2_12", round(math.log2(12), 2), "", "between log2 8 = 3 and log2 16 = 4 (slide 18)", brief=3.58)
    put("N_over_2_17_pct", round(100 * (N / 2 ** 17 - 1), 1), "%", "133 041 above 131 072 (slide 18)", brief=1.5)
    L4 = NUM["halving_last_left"]["value"][2]
    put("halving_step3_sides", [L4, (L4 - 1) // 2 + 1, (L4 - 1) // 2, L4 - 1 - (L4 - 1) // 2],
        "[ids left, the middle one, ids before it, ids after it]", "slide 17", brief=[33260, 16630, 16629, 16630])

    # halving among the 22
    _, t22 = halving(lh_ids, VIL)
    put("lh_halving_vilnius", {"steps": len(t22), "places": [t[1] + 1 for t in t22],
                               "names": [names_by_id[lh_ids[t[1]]] for t in t22], "left": [t[0] for t in t22],
                               "ids": [lh_ids[t[1]] for t in t22]},
        "", "the loop of slide 15 on the 22",
        brief={"steps": 4, "places": [11, 17, 20, 21], "names": ["NIDA", "UTENA", "LAZDIJAI", "VILNIUS"],
               "left": [22, 11, 5, 2], "ids": ["LH000026603", "LH000026633", "LH000026728", "LH000026730"]})
    _, t22k = halving(lh_ids, KAU)
    put("lh_halving_kaunas", [len(t22k), [t[1] + 1 for t in t22k]], "[steps, places]", "Kaunas among the 22",
        brief=[5, [11, 17, 14, 15, 16]])

    # ---- the order of the file
    breaks = [(i + 1, ids[i - 1], ids[i]) for i in range(1, N) if ids[i] < ids[i - 1]]
    put("order_breaks", len(breaks), "places", "lines whose id is smaller than the one before", brief=8)
    put("order_break_lines", [list(b) for b in breaks], "[line, id before, id]", "each break")
    i = line_of["USS0010k05s"]
    put("uss_three_lines", [[i - 1, ids[i - 2]], [i, ids[i - 1]], [i + 1, ids[i]]], "[line, id]",
        "lines around USS0010k05s (slide 21)",
        brief=[[129751, "USS0010K02S"], [129752, "USS0010k05s"], [129753, "USS0010K06S"]])
    put("ord_K_k_2_3", [ord("K"), ord("k"), ord("2"), ord("3")], "", "character codes (slide 13)",
        brief=[75, 107, 50, 51])
    miss_loop = sum(1 for s in ids if halving(ids, s)[0] is None)
    put("missed_halving_file_order", miss_loop, "ids", "the loop of slide 15 on the file as it comes, every id",
        brief=1192)
    miss_bis = 0
    for s in ids:
        k = bisect.bisect_left(ids, s)
        if not (k < N and ids[k] == s):
            miss_bis += 1
    put("missed_bisect_file_order", miss_bis, "ids", "bisect.bisect_left on the file as it comes, every id",
        brief=1321)
    put("missed_halving_sorted", sum(1 for s in ids if halving(srt, s)[0] is None), "ids",
        "the loop on the sorted list", brief=0)

    # ---- the machine check: 2000 ids
    wanted, kept, changed = make_2000(ids)
    idset = set(ids)
    found = [s for s in wanted if s in idset]
    put("ids2000_in_list", len(found), "ids", "of the 2000, in the list", brief=1403)
    put("ids2000_changed_in_list", sum(1 for s in changed if s in idset), "ids",
        "changed ids that are other stations' ids", brief=403)
    put("ids2000_distinct", len(set(wanted)), "ids", "distinct ids among the 2000 (a draw can repeat an id)")
    scan_cmp = sum(line_of[s] if s in idset else N for s in wanted)
    put("ids2000_scan_comparisons", scan_cmp, "comparisons", "`in` on the list in file order: line or N per id",
        brief=169004756)
    in_order_checks = N - 1
    put("order_check", [in_order_checks, NUM["order_breaks"]["value"]], "[comparisons, breaks]",
        "each id against the one before, one pass (slide 22)", brief=[133040, 8])
    three = [x[1] for x in NUM["uss_three_lines"]["value"]]
    put("order_check_three", sum(1 for a_, b_ in zip(three, three[1:]) if b_ < a_), "breaks",
        "the same pass over lines 129 751 to 129 753 (slide 22)", brief=1)
    absent = len(wanted) - len(found)
    put("ids2000_scan_absent", [absent, absent * N, round((scan_cmp - absent * N) / len(found))],
        "[ids not in the list, their comparisons, mean of the others]", "an id not in the list is a full scan: why the "
        "count is above 2000 × 66 521 (slide 47)", brief=[597, 597 * 133041, 63848])
    put("ids2000_scan_bound", 2000 * N, "comparisons", "2000 × N", brief=266082000)
    hs = [halving(srt, s) for s in wanted]
    put("ids2000_halving_sorted", [sum(1 for f_, _ in hs if f_ is not None), sum(len(t) for _, t in hs)],
        "[found, steps]", "the loop of slide 15 with a counter, on the sorted list", brief=[1403, 32667])
    put("ids2000_halving_bound", 2000 * 18, "steps", "2000 × 18", brief=36000)
    hf = [halving(ids, s) for s in wanted]
    fnd = sum(1 for (f_, _), s in zip(hf, wanted) if f_ is not None)
    put("ids2000_halving_file", [fnd, len(found) - fnd, sum(len(t) for _, t in hf)],
        "[found, missed, steps]", "the same loop on the file as it comes", brief=[1392, 11, 32719])
    bf = 0
    for s in wanted:
        k = bisect.bisect_left(ids, s)
        if k < N and ids[k] == s:
            bf += 1
    put("ids2000_bisect_file", [bf, len(found) - bf], "[found, missed]", "bisect_left on the file as it comes",
        brief=[1390, 13])
    put("ids2000_scan_over_halving", round(scan_cmp / sum(len(t) for _, t in hs)), "",
        "scan comparisons / halving steps", brief=5174)

    # ---- the dict: a hash of codes
    put("hash_vilnius", [[ord(c) for c in VIL], code_sum(VIL), code_sum(VIL) // 16, code_sum(VIL) % 16],
        "[codes, sum, quotient, bucket]", "sum of the character codes, remainder after dividing by 16",
        brief=[[76, 72, 48, 48, 48, 48, 50, 54, 55, 51, 48], 598, 37, 6])
    put("hash_kaunas", [code_sum(KAU), code_sum(KAU) // 16, code_sum(KAU) % 16], "[sum, quotient, bucket]",
        "", brief=[605, 37, 13])
    put("hash_absent", [code_sum(ABSENT), code_sum(ABSENT) % 16], "[sum, bucket of 16]", "LH000026731",
        brief=[599, 7])
    sums22 = [code_sum(s) for s in lh_ids]
    put("hash_sums_22", [min(sums22), max(sums22), len(set(sums22))], "[min, max, distinct]", "",
        brief=[594, 605, 11])
    put("hash_same_sum", code_sum("LH000026730") == code_sum("LH000026703"), "",
        "LH000026730 and LH000026703 give the same sum", brief=True)
    put("hash_AB", [ord("A") + ord("B"), (ord("A") + ord("B")) % 16], "[sum, bucket]", "Check Yourself 5",
        brief=[131, 3])
    hash_tables = {}
    for m in (4, 8, 16, 32):
        buckets = {b: [] for b in range(m)}
        for s in lh_ids:
            buckets[code_sum(s) % m].append(s)

        def look(s, buckets=buckets, m=m):
            b = code_sum(s) % m
            if s in buckets[b]:
                return b, buckets[b].index(s) + 1, True
            return b, len(buckets[b]), False
        mean = Fraction(sum(look(s)[1] for s in lh_ids), 22)
        hash_tables[m] = {
            "buckets": {str(b): [names_by_id[s] for s in v] for b, v in buckets.items()},
            "sizes_in_use": [len(v) for b, v in buckets.items() if v],
            "empty": [b for b, v in buckets.items() if not v],
            "mean_comparisons": round(float(mean), 1),
            "mean_exact": [mean.numerator * (22 // mean.denominator), 22] if 22 % mean.denominator == 0 else None,
            "VILNIUS": list(look(VIL)[:2]),
            "VARENA": list(look(lh_ids[lh_names.index("VARENA")])[:2]),
            "absent": list(look(ABSENT)[:2]),
        }
    put("hash16_buckets", {k: v for k, v in hash_tables[16]["buckets"].items() if v}, "",
        "the 22 in 16 buckets, names in drop (file) order",
        brief={"2": ["SILUTE"], "3": ["PALANGA"], "4": ["DOTNUVA"], "5": ["BIRZAI", "NIDA", "RASEINIAI"],
               "6": ["VILNIUS"], "7": ["TELCHAJ", "SIAULIAI", "SOVETSK", "KYBARTAI"],
               "8": ["VEJAYCHAY", "TAURAGE", "UTENA"], "9": ["UKMERGE"], "10": ["KLAIPEDA", "LAUKUVA"],
               "12": ["PANEVEZYS", "DUKSTAS"], "13": ["KAUNAS", "LAZDIJAI", "VARENA"]})
    put("hash16_empty", hash_tables[16]["empty"], "buckets", "", brief=[0, 1, 11, 14, 15])
    for m, br in ((16, {"mean": 1.8, "VILNIUS": [6, 1], "VARENA": [13, 3], "absent": [7, 4]}),
                  (8, {"sizes": [3, 1, 3, 1, 3, 6, 1, 4], "mean": 2.4, "VILNIUS": [6, 1], "VARENA": [5, 6],
                       "absent": [7, 4]}),
                  (4, {"sizes": [6, 7, 4, 5], "mean": 3.4, "VILNIUS": [2, 4], "VARENA": [1, 7], "absent": [3, 5]}),
                  (32, {"mean": 1.8, "VILNIUS": [22, 1], "VARENA": [29, 3], "absent": [23, 4]})):
        t = hash_tables[m]
        val = {"mean": t["mean_comparisons"], "VILNIUS": t["VILNIUS"], "VARENA": t["VARENA"],
               "absent": t["absent"]}
        if "sizes" in br:
            val = {"sizes": t["sizes_in_use"], **val}
        put(f"hash{m}_lookups", val, "[bucket, comparisons]", f"the 22 in {m} buckets; mean over the 22",
            brief=br)
    put("hash16_mean_sum", sum(hash_tables[16]["buckets"] and [
        (hash_tables[16]["buckets"][str(code_sum(s) % 16)].index(names_by_id[s]) + 1) for s in lh_ids]),
        "comparisons", "sum over the 22 of the comparisons, 16 buckets", brief=39)
    b32 = [int(b) for b, v in hash_tables[32]["buckets"].items() if v]
    put("hash32_used_range_empty", [min(b32), max(b32), len(hash_tables[32]["empty"])], "[first, last, empty]",
        "", brief=[18, 29, 21])
    put("lh_scan_varena", lh_names.index("VARENA") + 1, "steps", "a scan of the 22 for VARENA", brief=22)
    sizes16, mean16, _, _ = bucket_lookup_mean(ids, 16, code_sum)
    put("hash16_whole_list", [min(sizes16.values()), max(sizes16.values()), round(float(mean16))],
        "[smallest bucket, largest, mean comparisons]", "all 133 041 ids in 16 buckets, sum of codes",
        brief=[7756, 8927, 4165])
    put("hash_distinct_sums", len({code_sum(s) for s in ids}), "sums", "different sums among the ids", brief=305)
    _, mS, fS, uS = bucket_lookup_mean(ids, 2 ** 18, code_sum)
    _, mP, fP, uP = bucket_lookup_mean(ids, 2 ** 18, poly31)
    put("hash_262144_sum", [uS, fS, round(float(mS))], "[used, fullest, mean comparisons]", "", brief=[305, 2200, 601])
    put("hash_262144_poly31", [uP, fP, round(float(mP), 2)], "[used, fullest, mean comparisons]",
        "h = h × 31 + code, remainder after dividing by 262 144", brief=[104750, 7, 1.25])
    # a lookup in a bucket is a short scan (slide 28): one comparison for the id itself, plus half of the others
    b7 = hash_tables[16]["buckets"]["7"]
    put("hash_bucket7", [list(range(1, len(b7) + 1)), (1 + len(b7)) / 2, 1 + (len(b7) - 1) / 2],
        "[comparisons, mean, 1 + others / 2]", "bucket 7 of 16: " + ", ".join(b7), brief=[[1, 2, 3, 4], 2.5, 2.5])
    rule = {}
    for m in (4, 8, 16):
        counted = bucket_lookup_mean(lh_ids, m, code_sum)[1]
        rule[f"22 in {m}"] = [round(1 + 21 / m / 2, 1), round(float(counted), 1)]
    rule["N in 262144"] = [round(1 + (N - 1) / 2 ** 18 / 2, 2), round(float(mP), 2)]
    put("hash_rule_counted", rule, "[rule, counted]",
        "1 + (N - 1) / buckets / 2 for ids spread evenly, against the count (the 22: sum of codes; all: x 31)",
        brief={"22 in 4": [3.6, 3.4], "22 in 8": [2.3, 2.4], "22 in 16": [1.7, 1.8], "N in 262144": [1.25, 1.25]})
    put("hash_others_16_262144", [round(21 / 16, 1), round((N - 1) / 2 ** 18, 1)], "ids",
        "other ids in an id's bucket, on average, if spread evenly", brief=[1.3, 0.5])
    put("set_cells", (sys.getsizeof(set(ids)) - sys.getsizeof(set())) // 16, "cells",
        "cells of 16 bytes in Python's set of the 133 041 ids", brief=2 ** 18)
    mem = {"list": sys.getsizeof([ln[:11] for ln in lines]),
           "dict": sys.getsizeof({ln[:11]: ln for ln in lines}),
           "set": sys.getsizeof(set(ids))}
    put("memory_containers", mem, "bytes",
        f"sys.getsizeof of the container alone, CPython {platform.python_version()} "
        "(the seminar's ids = [line[:11] for line in lines], {line[:11]: line ...}, set(ids)); "
        "the same on every run of this Python build",
        python=platform.python_version())
    put("memory_containers_MB", [round(mem[k] / 1e6, 1) for k in ("list", "dict", "set")], "MB",
        "the bytes above / 10^6, one decimal: list, dict, set", brief=[1.1, 3.8, 4.2],
        python=platform.python_version())

    # ---- tally per country code
    tally = Counter(s[:2] for s in ids)
    put("tally_codes", len(tally), "codes", "different first two characters", brief=218)
    put("tally_one_station", sum(1 for v in tally.values() if v == 1), "codes", "codes with one station", brief=40)
    top = tally.most_common()
    top.sort(key=lambda kv: (-kv[1], kv[0]))
    put("tally_top10", [[k, v] for k, v in top[:10]], "[code, stations]", "",
        brief=[["US", 78570], ["AS", 17088], ["CA", 9906], ["BR", 5989], ["MX", 5249], ["IN", 3807],
               ["SW", 1721], ["SF", 1166], ["RS", 1123], ["GM", 1120]])
    put("tally_US_pct", round(100 * tally["US"] / N), "%", "", brief=59)
    put("tally_LH", tally["LH"], "stations", "", brief=22)
    put("tally_scan_per_code", tally.__len__() * N, "steps", "218 × N", brief=29002938)
    put("codes_in_tally_not_in_countries", sorted(set(tally) - set(countries)), "", "")

    # ---- sorting: the eight and the LG stations
    eight_names = ["PALANGA", "KLAIPEDA", "SIAULIAI", "PANEVEZYS", "BIRZAI", "NIDA", "KAUNAS", "VILNIUS"]
    eight = [by_name[n] for n in eight_names]
    put("eight_elev", eight, "m", "file order", brief=[15.0, 6.0, 106.0, 58.0, 60.0, 3.0, 77.0, 156.0])
    s8, c8, w8, p8 = selection_sort(eight)
    put("eight_selection", [c8, w8], "[comparisons, swaps]", "the loop of selection sort in Python (For the Curious)", brief=[28, 3])
    put("eight_selection_pairs", [len(p8), sum(1 for v in p8.values() if v == 2)],
        "[pairs compared, pairs compared twice]", "unordered pairs of values compared", brief=[22, 6])
    _, cm8, lv8 = merge_sort(eight)
    put("eight_merge", [cm8, [lv8[d] for d in sorted(lv8, reverse=True)]], "[comparisons, per level bottom up]",
        "top-down merge sort", brief=[15, [4, 4, 7]])
    import itertools
    allc = [merge_sort(list(p))[1] for p in itertools.permutations(range(8))]
    put("merge8_min_max", [min(allc), max(allc)], "comparisons", "over all 40 320 orders of eight values",
        brief=[12, 17])
    _, ci8, mi8 = insertion_sort(eight)
    put("eight_insertion", [ci8, mi8], "[comparisons, moves]", "", brief=[14, 9])
    put("eight_merge_two", [[6, 15, 58, 106], [3, 60, 77, 156]], "", "the two sorted halves of slide 42")
    lg = [i for i, s in enumerate(ids) if s.startswith("LG")]
    lg_elev = [elev[i] for i in lg]
    put("lg_count", len(lg), "stations", "ids beginning with LG", brief=32)
    put("lg_marks", sum(1 for e in lg_elev if e == -999.9), "lines", "LG lines with the -999.9 mark")
    res = {}
    for n in (16, 32):
        v = lg_elev[:n]
        _, cs, ws, _ = selection_sort(v)
        _, ci, mi = insertion_sort(v)
        _, cm, _ = merge_sort(v)
        res[n] = [cs, ws, ci, mi, cm]
    put("lg32_counts", res[32], "[selection, swaps, insertion, moves, merge]", "", brief=[496, 27, 181, 151, 116])
    put("lg16_counts", res[16], "[selection, swaps, insertion, moves, merge]", "", brief=[120, 12, 38, 24, 42])
    put("selection_32_over_8", round(res[32][0] / c8, 1), "", "496 / 28", brief=17.7)
    s8s = sorted(eight)
    put("eight_sorted", s8s, "m", "", brief=[3.0, 6.0, 15.0, 58.0, 60.0, 77.0, 106.0, 156.0])
    put("eight_sum_mean_median", [sum(s8s), round(sum(s8s) / 8, 1), (s8s[3] + s8s[4]) / 2], "m", "",
        brief=[481.0, 60.1, 59.0])
    q, pl = course_percentile(s8s, Fraction(1, 4))
    put("eight_p25", {"places": pl, "between": [s8s[1], s8s[2]], "course_rule": q,
                      "quantiles_exclusive": statistics.quantiles(s8s, n=4)[0],
                      "quantiles_inclusive": statistics.quantiles(s8s, n=4, method="inclusive")[0]},
        "m", f"0.25 × 8 = 2 places; statistics.quantiles on Python {platform.python_version()}",
        brief={"places": (2, 3), "between": [6.0, 15.0], "course_rule": 10.5,
               "quantiles_exclusive": 8.25, "quantiles_inclusive": 12.75})
    NUM["eight_p25"]["agrees"] = (NUM["eight_p25"]["value"] == NUM["eight_p25"]["brief"])

    # ---- sorting all the elevations
    order = sorted(range(N), key=lambda i: (elev[i], ids[i]))
    real_idx = [i for i in order if elev[i] != -999.9]
    lo, hi = real_idx[0], order[-1]
    put("elev_lowest_real", [elev[lo], name[lo], ids[lo], countries[ids[lo][:2]]], "[m, name, id, country]",
        "", brief=[-350.0, "GHOR SAFI", "JOM00040296", "Jordan"])
    put("elev_highest", [elev[hi], name[hi], ids[hi], countries[ids[hi][:2]], hi + 1, lat[hi], lon[hi]],
        "[m, name, id, country, line, lat, lon]", "",
        brief=[5033.0, "KAZBEK MOUNTAIN", "GG000037334", "Georgia", 35376, 42.7, 44.517])
    allv = sorted(elev)
    real = sorted(e for e in elev if e != -999.9)
    put("elev_real_count", len(real), "values", "", brief=128304)
    put("elev_lowest_real_place", order.index(lo) + 1, "place", "GHOR SAFI's place when all 133 041 are sorted "
        "(slide 48)", brief=4738)
    put("elev_median_all", [allv[(N + 1) // 2 - 1], (N + 1) // 2], "[m, place]", "the middle of the 133 041",
        brief=[258.2, 66521])
    put("elev_median_real", [real[64151], real[64152], statistics.median(real)], "m",
        "the 64 152nd and 64 153rd real values; statistics.median", brief=[269.4, 269.4, 269.4])
    put("elev_mean_all_real", [r1(sum(elev) / N), r1(sum(real) / len(real))], "m", "", brief=[443.0, 496.2])
    put("elev_mean_median_shift", [round(sum(real) / len(real) - sum(elev) / N), round(real[64151] - allv[66520], 1)],
        "m", "mean and median without the marks minus with them", brief=[53, 11.2])
    p25, pl25 = course_percentile(real, Fraction(1, 4))
    p75, pl75 = course_percentile(real, Fraction(3, 4))
    p90, pl90 = course_percentile(real, Fraction(9, 10))
    put("elev_p25_p75", [p25, list(pl25), real[pl25[0] - 1], real[pl25[1] - 1], p75, list(pl75),
                         real[pl75[0] - 1], real[pl75[1] - 1]],
        "m", "the course's rule (share × N places)",
        brief=[106.4, [32076, 32077], 106.4, 106.4, 607.0, [96228, 96229], 607.0, 607.0])
    try:
        import numpy as np
        meths = ["inverted_cdf", "averaged_inverted_cdf", "closest_observation", "interpolated_inverted_cdf",
                 "hazen", "weibull", "linear", "median_unbiased", "normal_unbiased", "lower", "higher",
                 "midpoint", "nearest"]
        arr = np.asarray(real)
        agree = sorted({(round(float(np.percentile(arr, 25, method=m)), 6),
                         round(float(np.percentile(arr, 75, method=m)), 6)) for m in meths})
        put("elev_p25_p75_all_rules", [list(a) for a in agree], "m",
            f"numpy {np.__version__} percentile, all 13 methods: the distinct (25th, 75th) pairs",
            brief=[[106.4, 607.0]])
    except ImportError:
        pass
    qx = statistics.quantiles(real, n=10)[8]
    qi = statistics.quantiles(real, n=10, method="inclusive")[8]
    put("elev_p90", [p90, list(pl90), round(qx, 2), round(qi, 2)], "m",
        "course rule; statistics.quantiles exclusive; inclusive", brief=[1461.0, [115474], 1461.0, 1460.97])
    # SortedShare (slide 50): the value at every share from 1 to 99% by the course's rule
    # (the rule has no value at 0 and at 100%), without the marks and with them
    def by_share(values):
        out = []
        for pct in range(1, 100):
            v, pl = course_percentile(values, Fraction(pct, 100))
            out.append({"share": pct, "value": v, "places": list(pl)})
        return out
    percent_real, percent_all = by_share(real), by_share(allv)
    pr = {d_["share"]: d_ for d_ in percent_real}
    pa = {d_["share"]: d_ for d_ in percent_all}
    put("elev_share_real", {str(k): [pr[k]["value"], pr[k]["places"]] for k in (1, 10, 25, 50, 70, 71, 75, 90, 99)},
        "[m, places]", "the course's rule on the 128 304 real values, share in % (SortedShare, slide 50)",
        brief={"1": [0.6, [1284]], "10": [20.0, [12831]], "25": [106.4, [32076, 32077]],
               "50": [269.4, [64152, 64153]], "70": [485.9, [89813]], "71": [503.2, [91096]],
               "75": [607.0, [96228, 96229]], "90": [1461.0, [115474]], "99": [2560.3, [127021]]})
    put("elev_share_all", {str(k): [pa[k]["value"], pa[k]["places"]] for k in (1, 3, 4, 25, 50, 75, 90, 99)},
        "[m, places]", "the same rule on all 133 041 values, the 4737 marks included",
        brief={"1": [-999.9, [1331]], "3": [-999.9, [3992]], "4": [0.0, [5322]], "25": [87.2, [33261]],
               "50": [258.2, [66521]], "75": [580.0, [99781]], "90": [1432.0, [119737]],
               "99": [2548.1, [131711]]})
    mean_real, mean_all = sum(real) / len(real), sum(elev) / N
    below_real = sum(1 for e in real if e < mean_real)
    below_all = sum(1 for e in allv if e < mean_all)
    put("elev_below_mean_real", [below_real, round(100 * below_real / len(real), 1)], "[values, %]",
        "real values below their mean, 496.2 m", brief=[90483, 70.5])
    put("elev_below_mean_all", [below_all, round(100 * below_all / N, 1)], "[values, %]",
        "of all 133 041 values, the marks included, below their mean, 443.0 m")
    thin = max(1, math.ceil(len(real) / 2000))
    pts = [[k + 1, real[k]] for k in range(0, len(real), thin)]
    if pts[-1][0] != len(real):
        pts.append([len(real), real[-1]])

    # ---- cost
    nl = lambda n: round(n * math.log2(n))
    put("N_log2_N", nl(N), "", "N × log2 N, rounded", brief=2264559)
    put("pairs_N", N * (N - 1) // 2, "", "N (N - 1) / 2", brief=8849887320)
    put("N_squared", N * N, "", "", brief=17699907681)
    put("merge_levels_bound", [math.ceil(math.log2(N)), math.ceil(math.log2(N)) * N], "[levels, at most]",
        "levels × N", brief=[18, 2394738])
    sh = list(ids)
    random.Random(SEED).shuffle(sh)
    put("merge_all_ids_counted", merge_count(sh), "comparisons",
        "the merge sort above on the ids shuffled with random.Random(2027).shuffle", brief=2096728)
    counted_all, larger, chain = merge_count(sh), N, [N]
    while larger > 1:
        larger = (larger + 1) // 2
        chain.append(larger)
    put("merge_larger_halves", [chain, len(chain) - 1], "[values, halvings]",
        "the larger half each time: a sort keeps every value (slide 45)",
        brief=[[133041, 66521, 33261, 16631, 8316, 4158, 2079, 1040, 520, 260, 130, 65, 33, 17, 9, 5, 3, 2, 1], 18])
    put("merge_levels_counted", len(merge_sort(sh)[2]), "levels", "levels with a merge, counted in the run", brief=18)
    scan_mean, most = (1 + N) // 2, 18
    put("lookups_scan_sort", {str(q): [q * scan_mean, counted_all + q * most] for q in (1, 10, 31, 32, 2000)},
        "[q scans, one sort + q halvings]",
        "q lookups: q x 66 521 (a scan, on average) against 2 096 728 + q x 18 (slide 47)",
        brief={"1": [66521, 2096746], "10": [665210, 2096908], "31": [2062151, 2097286], "32": [2128672, 2097304],
               "2000": [133042000, 2132728]})
    put("lookups_crossing", round(counted_all / (scan_mean - most), 1), "lookups",
        "2 096 728 / (66 521 - 18): sorting first is cheaper from the next whole number on", brief=31.5)
    with_sort = counted_all + NUM["ids2000_halving_sorted"]["value"][1]
    put("ids2000_sort_and_halving", [with_sort, round(NUM["ids2000_scan_comparisons"]["value"] / with_sort)],
        "[comparisons, the scan's over it]", "the sort counted with the 2000 lookups", brief=[2129395, 79])
    mos = round((N * (N - 1) // 2) / merge_count(sh))
    put("merge_over_selection", [mos, round(mos, -3)], "[ratio, to the nearest thousand]",
        "N (N - 1) / 2 / 2 096 728; the brief writes 'about 4000 times fewer'", brief=[mos, 4000])
    NUM["merge_over_selection"]["agrees"] = round(mos, -3) == 4000
    put("merge8_bound", 3 * 8, "comparisons", "3 levels × 8 (slide 43)", brief=24)
    put("merge_all_counted_millions", round(merge_count(sh) / 1e6, 1), "million", "", brief=2.1)
    put("nlogn_N_millions", round(nl(N) / 1e6, 2), "million", "", brief=2.26)
    put("pairs_N_sci", f"{N * (N - 1) // 2:.2e}", "", "", brief="8.85e+09")
    put("N_squared_sci", f"{N * N:.2e}", "", "", brief="1.77e+10")
    presets = {}
    for n in (8, 1000, 2000, 10000, N):
        presets[str(n)] = [n, nl(n), n * (n - 1) // 2, n * n]
    put("cost_presets", presets, "[N, N log2 N, pairs, N^2]", "",
        brief={"8": [8, 24, 28, 64], "1000": [1000, 9966, 499500, 1000000],
               "2000": [2000, 21932, 1999000, 4000000], "10000": [10000, 132877, 49995000, 100000000],
               str(N): [N, 2264559, 8849887320, 17699907681]})
    put("cost_ratio_1000_2000", [2, round(nl(2000) / nl(1000), 1), round(1999000 / 499500, 1)], "",
        "", brief=[2, 2.2, 4.0])
    put("cost_ratio_1000_10000", [10, round(nl(10000) / nl(1000), 1), round(49995000 / 499500)], "", "",
        brief=[10, 13.3, 100])
    put("quick_check_16", [16 * 15 // 2, 16 * 4], "[selection, merge at most]", "", brief=[120, 64])
    put("quick_check_scan_1e6", [10 ** 6, (1 + 10 ** 6) / 2], "steps", "at most N; on average (1 + N) / 2 "
        "(slide 12)", brief=[1000000, 500000.5])
    put("quick_check_pairs_twice", 10 * 4, "s", "every pair of rows, twice the rows: 4 × 10 s (slide 55)", brief=40)
    put("dictionary_openings", [10, 2 ** 10], "[openings, pages]", "2^10 = 1024 (slide 6)", brief=[10, 1024])
    put("lh_pairs", 22 * 21 // 2, "pairs", "22 × 21 / 2 (slide 63)", brief=231)

    # ---- nearest pairs
    best = None
    npairs = 0
    for a in range(22):
        for b in range(a + 1, 22):
            npairs += 1
            d = haversine_km(lat[lh[a]], lon[lh[a]], lat[lh[b]], lon[lh[b]])
            if best is None or d < best[0]:
                best = (d, lh_names[a], lh_names[b])
    put("lh_nearest_pair", [npairs, best[1], best[2], round(best[0], 1)], "[pairs, name, name, km]",
        f"haversine, R = {R_EARTH_KM} km", brief=[231, "PALANGA", "KLAIPEDA", 26.1])
    places = Counter(zip(lat, lon))
    put("shared_places", [sum(1 for v in places.values() if v >= 2), sum(v for v in places.values() if v >= 2)],
        "[places, stations]", "same latitude and longitude, two or more ids", brief=[1321, 2749])

    def nearest(idx, band=None):
        pts_ = sorted(((lat[i], lon[i], i) for i in idx))
        count = 0
        bestp = None
        for a in range(len(pts_)):
            for b in range(a + 1, len(pts_)):
                if band is not None and pts_[b][0] - pts_[a][0] > band:
                    break
                count += 1
                d = haversine_km(pts_[a][0], pts_[a][1], pts_[b][0], pts_[b][1])
                if bestp is None or d < bestp[0]:
                    bestp = (d, pts_[a][2], pts_[b][2])
        return count, bestp
    fi = [i for i, s in enumerate(ids) if s.startswith("FI")]
    cA, bA = nearest(fi)
    cB, bB = nearest(fi, 0.1)
    put("finland_nearest", {"stations": len(fi), "pairs": cA, "band_pairs": cB, "m": round(bA[0] * 1000),
                            "same_pair": {bA[1], bA[2]} == {bB[1], bB[2]},
                            "ids": [ids[bA[1]], ids[bA[2]]], "names": [name[bA[1]], name[bA[2]]]},
        "", "all pairs; then sorted by latitude, only pairs within 0.1° of latitude",
        brief={"stations": 922, "pairs": 424581, "band_pairs": 11909, "m": 24, "same_pair": True})
    NUM["finland_nearest"]["agrees"] = all(NUM["finland_nearest"]["value"][k] == v
                                          for k, v in NUM["finland_nearest"]["brief"].items())
    nlx = [i for i, s in enumerate(ids) if s.startswith("NL")]
    cN, bN = nearest(nlx)
    put("netherlands_nearest", {"stations": len(nlx), "km": round(bN[0], 3), "ids": [ids[bN[1]], ids[bN[2]]],
                                "names": [name[bN[1]], name[bN[2]]]}, "", "all pairs", brief={"km": 0.0})
    NUM["netherlands_nearest"]["agrees"] = NUM["netherlands_nearest"]["value"]["km"] == 0.0

    # ---- OurAirports (the seminar's problem)
    araw = data_file("airports").read_text(encoding="utf-8")
    rows = list(csv.DictReader(io.StringIO(araw)))
    header = next(csv.reader(io.StringIO(araw)))
    put("airports_rows_cols", [len(rows), len(header)], "[rows, columns]", "csv.DictReader", brief=[86551, 19])
    put("airports_elev_empty", sum(1 for rw in rows if rw["elevation_ft"] == ""), "rows",
        "elevation_ft empty", brief=15066)
    ap = len(rows) * (len(rows) - 1) // 2
    put("airports_all_pairs", [ap, f"{ap:.2e}"], "distances", "86 551 × 86 550 / 2",
        brief=[ap, "3.75e+09"])
    NUM["airports_all_pairs"]["agrees"] = f"{ap:.2e}" == "3.75e+09"

    def air_nearest(sel):
        count, bestp = 0, None
        for a in range(len(sel)):
            la, lo_ = float(sel[a]["latitude_deg"]), float(sel[a]["longitude_deg"])
            for b in range(a + 1, len(sel)):
                count += 1
                d = haversine_km(la, lo_, float(sel[b]["latitude_deg"]), float(sel[b]["longitude_deg"]))
                if bestp is None or d < bestp[0]:
                    bestp = (d, a, b)
        d, a, b = bestp
        return count, d, sel[a], sel[b]
    de = [rw for rw in rows if rw["iso_country"] == "DE"]
    lt = [rw for rw in rows if rw["iso_country"] == "LT"]
    de_air = [rw for rw in de if rw["type"] in ("small_airport", "medium_airport", "large_airport")]
    put("airports_DE_rows_pairs", [len(de), len(de) * (len(de) - 1) // 2], "[rows, distances]", "",
        brief=[1435, 1028895])
    c, d, a, b = air_nearest(lt)
    put("airports_LT_nearest", [len(lt), c, a["name"], b["name"], round(d, 2)], "[rows, distances, name, name, km]",
        "", brief=[77, 2926, "Paluknys Heli Base", "Paluknys Airfield", 0.92])
    NUM["airports_LT_nearest"]["agrees"] = (NUM["airports_LT_nearest"]["value"][:2] == [77, 2926]
                                            and {a["name"], b["name"]} == {"Paluknys Heli Base", "Paluknys Airfield"}
                                            and round(d, 2) == 0.92)
    c, d, a, b = air_nearest(de)
    put("airports_DE_nearest_all", [c, a["name"], a["type"], a["municipality"], b["name"], b["type"],
                                    b["municipality"], round(d * 1000)],
        "[distances, name, type, town, name, type, town, m]", "all 1435 German rows")
    c, d, a, b = air_nearest(de_air)
    put("airports_DE_nearest_airports", [len(de_air), c, a["name"], b["name"], round(d, 2)],
        "[rows, distances, name, name, km]", "types small, medium, large airport",
        brief=[841, 353220, "Teck Glider Field", "Nabern-Teck Airfield", 0.5])
    v = NUM["airports_DE_nearest_airports"]["value"]
    NUM["airports_DE_nearest_airports"]["agrees"] = (v[:2] == [841, 353220] and v[4] == 0.5
                                                     and {v[2], v[3]} == {"Teck Glider Field", "Nabern-Teck Airfield"})
    put("km_per_degree_latitude", round(2 * math.pi * R_EARTH_KM / 360), "km", "2 π R / 360", brief=111)

    # ---- derived tables for the demos
    def trace_rows(lst, wanted_, where):
        """One search, for HalvingSearch. where: "place" on a sorted list, "line" on the file as it
        comes. tail: what is in play at the first step with at most 15 ids left."""
        f_, tr_ = halving(lst, wanted_)
        in_list = line_of.get(wanted_) if where == "line" else sline.get(wanted_)
        low, high, tail = 0, len(lst) - 1, []
        for left, middle, verdict in tr_:
            if left <= 15:
                tail = [{where: k + 1, "id": lst[k]} for k in range(low, high + 1)]
                break
            if verdict == "smaller":
                low = middle + 1
            else:
                high = middle - 1
        return {"wanted": wanted_, "wanted_name": names_by_id.get(wanted_), "found": f_ is not None,
                "steps": len(tr_), "line": (f_ + 1) if f_ is not None else None,
                f"in_list_{where}": in_list,
                "scan": in_list if in_list is not None else len(lst),
                "tail": tail,
                "trace": [{"left": t[0], f"middle_{where}": t[1] + 1, "middle_id": lst[t[1]],
                           "name": names_by_id[lst[t[1]]], "verdict": t[2]} for t in tr_]}
    halving_json = {"N": N, "log2_N": round(math.log2(N), 2), "sorted": True,
                    "preset_order": ["Vilnius", "Kaunas", "first id", "last id", "not in the list"],
                    "presets": {"Vilnius": trace_rows(srt, VIL, "place"), "Kaunas": trace_rows(srt, KAU, "place"),
                                "first id": trace_rows(srt, srt[0], "place"),
                                "last id": trace_rows(srt, srt[-1], "place"),
                                "not in the list": trace_rows(srt, ABSENT, "place")}}
    tv = halving_json["presets"]["Vilnius"]["tail"]
    put("halving_vilnius_tail", [tv[0]["place"], tv[-1]["place"], len(tv)], "[first place, last place, ids]",
        "what is in play at the first step with at most 15 ids left (HalvingSearch, slide 16)",
        brief=[41656, 41670, 15])
    # the same loop on the file as it comes (slide 21): one id it throws away, one it finds
    K06 = "USS0010K06S"
    file_k, file_v = trace_rows(ids, K06, "line"), trace_rows(ids, VIL, "line")
    sort_k, sort_v = trace_rows(srt, K06, "place"), trace_rows(srt, VIL, "place")
    halving_file_json = {"N": N, "log2_N": round(math.log2(N), 2), "sorted": False,
                         "breaks": len(breaks), "missed": miss_loop, "found": N - miss_loop,
                         "preset_order": [K06, "Vilnius"],
                         "presets": {K06: file_k, "Vilnius": file_v},
                         "sorted_first": {"missed": NUM["missed_halving_sorted"]["value"],
                                          "presets": {K06: sort_k, "Vilnius": sort_v}}}
    put("halving_file_k06", {"line": line_of[K06], "name": names_by_id[K06], "found": file_k["found"],
                             "steps": file_k["steps"],
                             "middle_lines": [t["middle_line"] for t in file_k["trace"]],
                             "left": [t["left"] for t in file_k["trace"]],
                             "step14_middle": file_k["trace"][13]["middle_id"],
                             "step14_verdict": file_k["trace"][13]["verdict"],
                             "tail_lines": [file_k["tail"][0]["line"], file_k["tail"][-1]["line"]],
                             "tail_last4": [c["id"][-4:] for c in file_k["tail"]]},
        "", "USS0010K06S by the loop of slide 15 on the file as it comes (HalvingSearch, slide 21)",
        brief={"line": 129753, "name": "Timberline", "found": False, "steps": 17,
               "middle_lines": [66521, 99781, 116411, 124726, 128884, 130963, 129923, 129403, 129663,
                                129793, 129728, 129760, 129744, 129752, 129748, 129750, 129751],
               "left": [133041, 66520, 33260, 16630, 8315, 4157, 2078, 1038, 519, 259, 129, 64, 31, 15, 7, 3, 1],
               "step14_middle": "USS0010k05s", "step14_verdict": "larger",
               "tail_lines": [129745, 129759],
               "tail_last4": ["J35S", "J43S", "J44S", "J52S", "J55S", "K01S", "K02S", "k05s", "K06S",
                              "M01S", "R04S", "S01S", "C01S", "C02S", "C04S"]})
    put("halving_file_k06_sorted", [sort_k["found"], sort_k["steps"], sort_k["line"], sline["USS0010k05s"]],
        "[found, steps, place, place of USS0010k05s]", "the same id after sorting", brief=[True, 14, 129752, 129756])
    put("halving_file_vilnius", [file_v["found"], file_v["steps"], file_v["line"]], "[found, steps, line]",
        "Vilnius by the same loop on the file as it comes", brief=[True, 17, 41656])
    put("halving_file_found", N - miss_loop, "ids", "ids the loop finds on the file as it comes: N - 1192",
        brief=131849)
    missed_lines = [i + 1 for i, s_ in enumerate(ids) if halving(ids, s_)[0] is None]
    put("halving_file_missed_block", [sum(1 for k in missed_lines if 23768 <= k <= 24944),
                                      min(missed_lines), max(missed_lines)],
        "[missed in lines 23 768-24 944, first missed line, last missed line]", "where the 1192 stand",
        brief=[1177, 23768, max(missed_lines)])
    NUM["halving_file_missed_block"]["agrees"] = NUM["halving_file_missed_block"]["value"][:2] == [1177, 23768]
    cost_json = {"n_min": 8, "n_max": N, "presets": [8, 1000, 2000, 10000, N],
                 "rows": presets,
                 "counted": {"merge": [[8, cm8], [16, res[16][4]], [32, res[32][4]], [N, merge_count(sh)]],
                             "selection": [[8, c8], [16, res[16][0]], [32, res[32][0]]]},
                 "note": "rows: N -> [N, N log2 N rounded, N (N - 1) / 2, N^2]; counted: [N, comparisons] of the "
                         "merge sort and the selection sort of the slides (8: the eight elevations; 16, 32: the "
                         "LG stations; N: the ids shuffled with seed 2027)"}
    lh22 = [{"place": k + 1, "line": i + 1, "id": ids[i], "name": name[i], "lat": lat[i], "lon": lon[i],
             "elev": elev[i], "codes": [ord(c) for c in ids[i]], "sum": code_sum(ids[i])}
            for k, i in enumerate(lh)]
    hash_json = {"ids": [{"id": d_["id"], "name": d_["name"], "sum": d_["sum"]} for d_ in lh22],
                 "lookups": {"VILNIUS": VIL, "VARENA": lh_ids[lh_names.index("VARENA")], "not a station": ABSENT},
                 "absent_sum": code_sum(ABSENT),
                 "scan": {"VILNIUS": lh_ids.index(VIL) + 1, "VARENA": lh_names.index("VARENA") + 1,
                          "not a station": 22, "mean": 11.5},
                 "tables": {str(m): {k: v for k, v in t.items() if k != "mean_exact"}
                            for m, t in hash_tables.items()}}
    sort_json = {"eight": [{"name": n, "elev": e} for n, e in zip(eight_names, eight)],
                 "lg32": [{"id": ids[i], "name": name[i], "elev": elev[i]} for i in lg],
                 "counts": {"8": {"selection": [c8, w8], "insertion": [ci8, mi8], "merge": cm8},
                            "16": {"selection": res[16][:2], "insertion": res[16][2:4], "merge": res[16][4]},
                            "32": {"selection": res[32][:2], "insertion": res[32][2:4], "merge": res[32][4]}},
                 # what the 16 and the 32 bars are, for the plot's heading (the eight carry their names)
                 "sets": {"16": f"the file's first 16 LG stations ({countries['LG']})",
                          "32": f"the file's {len(lg)} LG stations ({countries['LG']})"},
                 "note": "selection: [comparisons, swaps]; insertion: [comparisons, moves]; merge: comparisons; "
                         "16 = the first 16 of the 32 LG stations, file order; sets: the heading SortSteps "
                         "gives the bars of a size"}
    rng = random.Random(SEED)
    walk = rng.sample(range(N), 30)
    tally_json = {"rows": N, "keys": len(tally), "pin": "LH",
                  "walk": [{"line": i + 1, "id": ids[i], "name": name[i], "key": ids[i][:2]} for i in walk],
                  "tally": [{"key": k, "count": v, "country": countries.get(k, "")} for k, v in top]}
    elev_json = {"values": len(real), "marks": marks, "thinned_every": thin, "points": pts,
                 "median_places": [64152, 64153], "median": real[64151],
                 "p25_places": list(pl25), "p25": p25, "p75_places": list(pl75), "p75": p75,
                 "mark": -999.9, "percent_real": percent_real, "percent_all": percent_all,
                 "mean_real": r1(mean_real), "mean_all": r1(mean_all),
                 "below_mean_real": {"values": below_real, "percent": round(100 * below_real / len(real), 1)},
                 "below_mean_all": {"values": below_all, "percent": round(100 * below_all / N, 1)},
                 # the axis of SortedShare: 500 m clear of the lowest and the highest value
                 "y_range": [math.floor((allv[0] - 100) / 500) * 500, math.ceil((allv[-1] + 100) / 500) * 500]}
    ids2000_json = {"recipe": "random.Random(2027); rng.sample(ids, 1000) kept; rng.sample(ids, 1000) with the "
                              "last character replaced by the next one ('9' -> '0', 'Z' -> 'A'); kept + changed, "
                              "rng.shuffle", "in_list": len(found), "ids": wanted}
    derived = {"p6_halving.json": halving_json, "p6_halving_file.json": halving_file_json,
               "p6_cost.json": cost_json, "p6_hash.json": hash_json, "p6_sort.json": sort_json,
               "p6_tally.json": tally_json, "p6_lh22.json": {"stations": lh22},
               "p6_sorted_elev.json": elev_json, "p6_ids2000.json": ids2000_json}
    ctx = dict(ids=ids, srt=srt, idset=idset, wanted=wanted, lines=lines, elev=elev, de=de, N=N, VIL=VIL,
               sh=sh, line_of=line_of)
    return derived, ctx


# ---------------------------------------------------------------- published facts
def published():
    readme_quote("readme_missing_elev", "ELEVATION is the elevation of the station (in meters, missing = -999.9).",
                 value=-999.9, unit="m")
    readme_quote("readme_columns", "ID 1-11 Character LATITUDE 13-20 Real LONGITUDE 22-30 Real "
                 "ELEVATION 32-37 Real STATE 39-40 Character NAME 42-71 Character GSN FLAG 73-75 Character "
                 "HCN/CRN FLAG 77-79 Character WMO ID 81-85 Character")
    readme_quote("readme_id_format", "Note that the first two characters denote the FIPS country code, the third "
                 "character is a network code that identifies the station numbering system used, and the "
                 "remaining eight characters contain the actual station ID.")
    readme_quote("readme_version", "Version 3.35")
    quote("noaa_use_constraints", "noaa_record",
          "Use Constraints Cite as: Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, "
          "Kristy Thomas, Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E.Gleason, and Tamara G. "
          "Houston (2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. "
          "[indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date].")
    quote("noaa_fees", "noaa_record", "In most cases, electronic downloads of the data are free.")
    rec = page_text("noaa_record")
    put("noaa_record_has_licence_or_wmo", {w: (w in rec) for w in ("licen", "Licen", "WMO", "Resolution 40", "CC0")},
        "", "words searched in the record's text, 17 Dec 2026", source=PAGES["noaa_record"][0],
        brief={"licen": False, "Licen": False, "WMO": False, "Resolution 40": False, "CC0": False})
    quote("ourairports_terms", "ourairports",
          "All data is released to the Public Domain, and comes with no guarantee of accuracy or fitness for use.")
    quote("knuth_sentence", "knuth",
          "An algorithm must be seen to be believed, and the best way to learn what an algorithm is all "
          "about is to try it.")
    quote("knuth_section", "knuth", "1.1. Algorithms",
          how="the page is InformIT's excerpt of TAOCP vol. 1, section 1.1 (its title)")
    quote("allen_abstract_rate", "allen_arxiv",
          "We further demonstrate that Allen can be implemented in around 500 scientific or consumer GPU cards, "
          "that it is not I/O bound, and can be operated at the full LHC collision rate of 30 MHz.",
          value={"gpus": 500, "rate_MHz": 30})
    quote("allen_abstract_first_level", "allen_arxiv",
          "We describe a fully GPU-based implementation of the first level trigger for the upgrade of the LHCb "
          "detector, due to start data taking in 2021.")
    quote("allen_triplets", "allen_paper",
          "Straight-line tracks are reconstructed by first forming seeds of three hits from consecutive layers "
          "(\"triplets\"), and then extending these to the other layers in parallel.")
    quote("allen_sort_by_phi", "allen_paper",
          "sort hits on every layer by \\(\\phi\\) for fast look-up when combining hits to tracks.")
    quote("allen_velo_planes", "allen_paper",
          "The Velo detector consists of 26 planes of silicon pixel sensors placed around the interaction region.",
          value=26, unit="planes")
    quote("allen_citation", "allen_paper", "Volume 4 , article number 7 ( 2020 )")
    quote("kazbek_height_wiki", "kazbek_wiki", "Lying at 5,054 meters (16,581 ft) above at sea level",
          value=5054, unit="m")
    quote("kazbek_summit_coord_wiki", "kazbek_wiki", "coord|42|41|57|N|44|31|06|E",
          value=[round(42 + 41 / 60 + 57 / 3600, 4), round(44 + 31 / 60 + 6 / 3600, 4)], unit="° N, ° E")
    quote("kazbek_older_heights", "kazbek_cg",
          "Different sources claimed Mount Kazbek altitude to be 5047 m or 5033 m. In 2019 though the summit "
          "height was re-measured using latest technologies and a 5054 m altitude was defined",
          value=[5033, 5047, 5054], unit="m")
    quote("kazbek_vle_5033", "kazbek_vle", "2 viršūnės: rytinė – 5033 m, vakarinė – 4633 m aukščio.",
          value=5033, unit="m")
    quote("kazbek_station_gergeti", "gergeti_wiki",
          "There is a meteorological station located on the left edge of the Gergeti Glacier at an elevation of "
          "3,650 m (11,980 ft) above sea level.", value=3650, unit="m")
    quote("sovetsk_where", "sovetsk_wiki",
          "is a town in Kaliningrad Oblast, Russia, located on the south bank of the Neman River which forms the "
          "border with Lithuania.")
    sv = json.loads((CACHE / PAGES["sovetsk_wiki"][1]).read_text())
    co = list(sv["query"]["pages"].values())[0]["coordinates"][0]
    put("sovetsk_coord_wiki", [round(co["lat"], 4), round(co["lon"], 4)], "° N, ° E",
        "coordinates of the Wikipedia article (API, prop=coordinates)", source=PAGES["sovetsk_wiki"][0])
    put("sovetsk_file_to_town_km", round(haversine_km(55.08, 21.93, co["lat"], co["lon"]), 1), "km",
        "haversine from the file's 55.08 N 21.93 E to the article's coordinates")
    put("kazbek_file_to_summit_km",
        round(haversine_km(42.7, 44.517, 42 + 41 / 60 + 57 / 3600, 44 + 31 / 60 + 6 / 3600), 2), "km",
        "haversine from the file's 42.7000 N 44.5170 E to the summit of the Wikipedia article")
    quote("python_hash_siphash13", "py311",
          "siphash13 is added as a new internal hashing algorithm. It has similar security properties as "
          "siphash24 , but it is slightly faster for long inputs. str , bytes , and some other types now use it "
          "as the default algorithm for hash() .")
    quote("python_hash_pep456", "pep456", "SipHash [sip] is introduced as default hash algorithm.")
    put("python_hash_info", sys.hash_info.algorithm, "", f"sys.hash_info.algorithm on CPython "
        f"{platform.python_version()}", python=platform.python_version())


# ---------------------------------------------------------------- run times (--measure)
def measure(ctx):
    ids, srt, idset, wanted, lines, elev, N = (ctx[k] for k in ("ids", "srt", "idset", "wanted", "lines", "elev", "N"))
    T: dict[str, dict] = {}

    def best(fn, repeat=3):
        ts = []
        for _ in range(repeat):
            t0 = time.perf_counter()
            fn()
            ts.append(time.perf_counter() - t0)
        return min(ts)

    def scan_loop():
        steps = 0
        for s in ids:
            steps += 1
            if s == ctx["VIL"]:
                break
    T["scan_vilnius_loop_s"] = best(scan_loop, 5)
    T["scan_vilnius_index_s"] = best(lambda: ids.index(ctx["VIL"]), 5)
    T["bisect_one_s"] = best(lambda: bisect.bisect_left(srt, ctx["VIL"]), 5)
    T["ids2000_list_s"] = best(lambda: [s for s in wanted if s in ids], 3)

    def halv_all():
        for s in wanted:
            low, high = 0, len(srt) - 1
            while low <= high:
                middle = (low + high) // 2
                if srt[middle] == s:
                    break
                if srt[middle] < s:
                    low = middle + 1
                else:
                    high = middle - 1
    T["ids2000_halving_s"] = best(halv_all, 5)
    T["ids2000_set_lookups_s"] = best(lambda: [s for s in wanted if s in idset], 5)
    T["ids2000_set_build_and_lookups_s"] = best(lambda: (lambda st: [s for s in wanted if s in st])(set(ids)), 3)
    T["ratio_list_over_halving"] = T["ids2000_list_s"] / T["ids2000_halving_s"]
    T["ratio_list_over_set"] = T["ids2000_list_s"] / T["ids2000_set_lookups_s"]

    def selection(v):
        a = list(v)
        for start in range(len(a) - 1):
            smallest = start
            for later in range(start + 1, len(a)):
                if a[later] < a[smallest]:
                    smallest = later
            a[start], a[smallest] = a[smallest], a[start]
    sh = ctx["sh"]
    for n in (500, 1000, 2000, 4000, 8000):
        T[f"selection_ids_{n}_s"] = best(lambda n=n: selection(sh[:n]), 1 if n >= 4000 else 3)
        T[f"merge_ids_{n}_s"] = best(lambda n=n: merge_sort(sh[:n]), 3)
        T[f"scan_ids_{n}_s"] = best(lambda n=n: (sh[:n].index(sh[n - 1])), 5)
    T["merge_ids_all_s"] = best(lambda: merge_sort(sh), 2)
    T["selection_all_extrapolated_min"] = T["selection_ids_4000_s"] * (N / 4000) ** 2 / 60
    els = [e for e in elev]
    rng = random.Random(SEED)
    for n in (1000, 2000, 4000):
        sample = rng.sample(els, n)
        T[f"selection_elev_{n}_s"] = best(lambda s=sample: selection(s), 1 if n >= 4000 else 3)
        T[f"sorted_elev_{n}_s"] = best(lambda s=sample: sorted(s), 5)
    T["sorted_file_order_s"] = best(lambda: sorted(ids), 5)
    T["sorted_shuffled_s"] = best(lambda: sorted(sh), 5)
    de = ctx["de"]
    pts = [(float(r["latitude_deg"]), float(r["longitude_deg"])) for r in de]

    def all_pairs():
        c = 0
        for a in range(len(pts)):
            la, lo = pts[a]
            for b in range(a + 1, len(pts)):
                haversine_km(la, lo, pts[b][0], pts[b][1])
                c += 1
        return c
    t = best(all_pairs, 1)
    T["distances_DE_all_pairs_s"] = t
    T["distances_per_second"] = (len(pts) * (len(pts) - 1) // 2) / t
    T["all_station_pairs_extrapolated_min"] = (N * (N - 1) // 2) / T["distances_per_second"] / 60
    T["airports_all_pairs_extrapolated_min"] = (86551 * 86550 // 2) / T["distances_per_second"] / 60
    station = {ln[:11]: ln for ln in lines}
    keys = random.Random(SEED).sample(ids, 100)
    T["dict_100000_lookups_s"] = best(lambda: [station[keys[k % 100]] for k in range(100000)], 3)
    T["list_100_lookups_s"] = best(lambda: [ids.index(k) for k in keys], 3)
    out = {k: (round(v, 6) if isinstance(v, float) else v) for k, v in T.items()}
    return {"_about": {"date": dt.datetime.now().isoformat(timespec="seconds"),
                       "machine": platform.platform(), "processor": platform.processor() or platform.machine(),
                       "python": sys.version.split()[0], "cpu_count": os.cpu_count(),
                       "how": "time.perf_counter, the fastest of a few repeats; plain Python loops as on the slides; "
                              "selection sort of all ids extrapolated from 4000 by (N/4000)^2; all station pairs "
                              "from the rate of the 1 028 895 German airport distances"},
            "times": out}


# ---------------------------------------------------------------- from stored files
def stored():
    """Numbers read from other stored files: ROOT's history (Lecture 5's data), the run times (--measure)."""
    p5 = json.loads((OUT / "p5.json").read_text(encoding="utf-8"))
    n = p5["root.commits_master"]["value"]
    left = [n]
    while left[-1] > 1:
        left.append((left[-1] + 1) // 2)
    p17 = 2 ** 17                    # as many commits, as many ids: the tests against the steps
    tests, m = 0, p17
    while m > 1:                     # the tested commit stays in its half; the last one left needs no test
        m, tests = (m + 1) // 2, tests + 1
    steps, m = 0, p17
    while m > 0:                     # the id read is dropped; the last one left is read too
        m, steps = m // 2, steps + 1
    put("root_history_halving", {"commits": n, "tests": len(left) - 1, "left": left, "powers": [2 ** 16, p17],
                                 "at_2_17": {"commits_tests": tests, "ids_steps": steps}},
        "", "ROOT's master on 21 Dec 2026 (p5.json root.commits_master); the larger half each time; the same for "
        "2^17 commits, and the most steps for 2^17 ids (slide 65)", source=p5["root.commits_master"]["source"],
        brief={"commits": 99890, "tests": 17, "left": p5["root.halving_chain"]["value"], "powers": [65536, 131072],
               "at_2_17": {"commits_tests": 17, "ids_steps": NUM["halving_longest_counted"]["value"][str(p17)]}})
    times = json.loads((OUT / "p6_measured.json").read_text(encoding="utf-8"))["times"]
    n_all = NUM["lines_N"]["value"]
    s4 = round(times["selection_ids_4000_s"], 2)
    scale = round(n_all / 4000, 2)
    seconds = s4 * round(scale ** 2)
    put("predict_selection", {"pairs_4000": 4000 * 3999 // 2, "s_4000": s4, "s_8000_predicted": round(4 * s4, 2),
                              "s_8000_measured": round(times["selection_ids_8000_s"], 2), "scale": scale,
                              "scale_squared": round(scale ** 2), "s_all": round(seconds),
                              "min_all": round(seconds / 60, 1)},
        "", "selection sort of all ids from the run on 4000 (slide 54)",
        brief={"pairs_4000": 7998000, "s_4000": 0.14, "s_8000_predicted": 0.56, "s_8000_measured": 0.63,
               "scale": 33.26, "scale_squared": 1106, "s_all": 155, "min_all": 2.6})


# ---------------------------------------------------------------- main
def dump(path: Path, obj) -> None:
    path.write_text(json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--measure", action="store_true", help="also time the runs; write p6_measured.json")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    derived, ctx = compute()
    published()
    if args.measure:
        dump(OUT / "p6_measured.json", measure(ctx))
    stored()
    NUM["_about"] = {
        "script": "figures/src/data2027/p6_06_algorithms_and_data_structures.py",
        "brief": "docs/superpowers/specs/2027-briefs/P6-06-algorithms-and-data-structures.md",
        "accessed": ACCESSED,
        "python": platform.python_version(),
        "data": {k: {"url": a, "file": f, "sha256": s, "bytes": b, "licence": lic}
                 for k, (a, f, s, b, lic) in DATA.items()},
        "pages": {k: {"url": a, "file": f, "sha256": s} for k, (a, f, s) in PAGES.items()},
    }
    dump(OUT / "p6.json", NUM)
    for fname, obj in derived.items():
        dump(OUT / fname, obj)
    bad = [k for k, v in NUM.items() if isinstance(v, dict) and v.get("agrees") is False]
    print(f"{len(NUM) - 1} numbers; {len(bad)} differ from the brief: {', '.join(bad) or '-'}")
    for k in bad:
        print(f"  {k}: computed {NUM[k]['value']!r}; brief {NUM[k]['brief']!r}")
    if PAGE_CHANGED:
        print("pages changed since 17 Dec 2026 (quotes still found):", ", ".join(PAGE_CHANGED))
    for fname in ["p6.json", *derived]:
        size = (OUT / fname).stat().st_size
        if size > 200_000:
            print(f"warning: {fname} is {size} bytes (> 200 kB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
