"""P1 · Information and Data: every number of the deck, its demos, its machine
check and its seminar, computed from the files at their public addresses.

Run with the canonical env, isolated (the downloads are untrusted data):

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p1_01_information_and_data.py

Downloads go to a cache outside the repository
(~/claude_sessions/data-cache/course2027/p1, or $COURSE2027_CACHE/p1). A file
missing from the cache is fetched from its address; every file is then checked
against the SHA-256 recorded below, and the script stops on a difference (NOAA
rewrites the Vilnius file: a new SHA-256 means the slides' numbers must be
checked again). Two API answers carry their own generation time, so for them
the SHA-256 is taken over the data part only ("content").

Writes, into lectures/content/data2027/:
  p1.json              every number: value, unit, how, from which file;
                       the published numbers with their source and the line quoted
  p01_july2025.json    the 31 days of July 2025 (TwoAnswers)
  p01_lines.json       two lines of the file, verbatim, with their bytes (TextBytes);
                       the 1915 line with the change the demo's button makes
  p01_cp1257.json      the upper half of Windows-1257 (TextBytes' second table)
                       and the words the demo offers, in both tables
  p01_ascii.json       the names of the ASCII control codes (BitBulbs, TextBytes)
  p01_bits.json        the patterns of 1 to 16 bits and the two counts they number:
                       31 days, 51 041 rows (Doublings)
  p01_flagged_months.json  July 1904 and August 1911, the months of the two maxima
                       that failed the bounds check (TwoAnswers, view "flags")
  p01_accelerators.json  the stages of CERN's proton chain: energy, speed as a share of c (AcceleratorChain)
  p01_detector.json    the layers of a detector and what each particle leaves in them (DetectorLayers)
  p01_mariner4.json    Mariner 4's first picture as 25 x 25 and 50 x 50 numbers, and the 1965 key (MarinerKey)
  p01_record328.json   line 2 of record 328 with its adler32 and SHA-256, and one byte changed (TextBytes)
  p01_julys_tavg.csv   the 30 Julys of the seminar: NOAA against the State Data Agency

Deterministic: no clock, no randomness; JSON with sorted keys. Standard library only, but Pillow in mariner4().
"""

from __future__ import annotations

import calendar
import csv
import curses.ascii
import datetime as dt
import gzip
import hashlib
import html
import io
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import urllib.request
import zlib
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
CACHE = Path(os.environ.get("COURSE2027_CACHE", Path.home() / "claude_sessions" / "data-cache" / "course2027")) / "p1"
UA = "course-data-script/1.0"
OPENED = "2026-12-17"  # the day every file and page below was fetched and read

# --------------------------------------------------------------------------
# Sources. sha256 = of the file as fetched; content = SHA-256 of the data part
# of an API answer that embeds its own timestamp (checked instead of the file).
# --------------------------------------------------------------------------
GHCN = "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily"
SOURCES = {
    "ghcn-vilnius": {
        "file": "LH000026730.csv",
        "url": f"{GHCN}/access/LH000026730.csv",
        "sha256": "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071",
        "what": "NOAA NCEI GHCN-Daily, by-station CSV, Vilnius LH000026730",
        "last_modified": "Tue, 15 Dec 2026 01:47:56 GMT",
    },
    "ghcn-vilnius-dly": {
        "file": "LH000026730.dly",
        "url": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/LH000026730.dly",
        "sha256": "138a272af020d9f60df56a88d260da141abef1b8861858a84db97e865fff697c",
        "what": "the same record in NOAA's fixed-width .dly form",
    },
    "ghcnd-stations": {
        "file": "ghcnd-stations.txt",
        "url": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt",
        "sha256": "c0269123866a93632092b211a78aa8263a48ebcf8636e361b80351d1b6822056",
        "what": "NOAA GHCN-Daily station list",
        "last_modified": "Fri, 11 Dec 2026 12:05:17 GMT",
    },
    "ghcn-readme": {
        "file": "readme.txt",
        "url": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt",
        "sha256": "0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6",
        "what": "GHCN-Daily readme, version 3.35 (units, flag letters)",
    },
    "ghcn-doc-pdf": {
        "file": "GHCND_documentation.pdf",
        "url": f"{GHCN}/doc/GHCND_documentation.pdf",
        "sha256": "d67e69ce657d175dd301c2b9cdb162ff5be95327c9247f82235b1228577d717b",
        "what": "GHCN-Daily documentation PDF (section B: the order of the flags)",
    },
    "ncei-C00861": {
        "file": "pages/ncei_C00861.xml",
        "url": "https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml",
        "sha256": None,  # a metadata page: checked by the quotes it must contain
        "what": "NCEI metadata record of GHCN-Daily (citation, terms)",
    },
    "atlas-higgs-328": {
        "file": "atlas-higgs-challenge-2014-v2.csv.gz",
        "url": "https://opendata.cern.ch/eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014-v2.csv.gz",
        "sha256": "f370a6c17b2c8f552fb4620385cf8667f9943a5b1afb3f7c6ead84510d04a8dc",
        "adler32": "e4717bbe",
        "what": "CERN Open Data record 328, its one file",
    },
    "record-328-metadata": {
        "file": "record328_source.json",
        "url": "https://raw.githubusercontent.com/cernopendata/opendata.cern.ch/master/data/records/atlas-higgs-challenge-2014.json",
        "sha256": "0762b0613c4a2a340174ef3b8a574007739b8b787f0654b8eea28e4f6204b10c",
        "what": "the portal's own source of records 328-331 (the record page's API answered 504 on 17 Dec 2026)",
    },
    "record-329-pdf": {
        "file": "atlas-higgs-challenge-2014.pdf",
        "url": "https://opendata.cern.ch/eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014.pdf",
        "sha256": "3ce35c364b3b2501eae1d5ae560fab1435b8f7d401c1dfcd790005bd8993c55f",
        "adler32": "da03684c",
        "what": "CERN Open Data record 329, the challenge's documentation",
    },
    "nasa-pia14032": {
        "file": "PIA14032.tif",
        "url": "https://assets.science.nasa.gov/content/dam/science/psd/photojournal/pia/pia14/pia14032/PIA14032.tif",
        "sha256": "7841275bfabfa938fd84e29c03ae6ac4ec2601e9d88292c56f508c94ceb48994",
        "what": "NASA Photojournal PIA14032, 'First TV Image of Mars': an enhanced-contrast scan of Mariner 4's first picture "
                "(credit NASA/JPL-Caltech/Dan Goods)",
    },
    "nasa-pia14033-key": {
        "file": "PIA14033_fig1.jpg",
        "url": "https://science.nasa.gov/wp-content/uploads/2023/09/PIA14033_fig1.jpg",
        "sha256": "35840d996d77c0bdd9ec6b96dc3e0df7011b50e82f164cd5768c6051e1059be8",
        "what": "NASA Photojournal PIA14033, figure 1: the colour key of the hand-coloured first picture, 15 July 1965 "
                "(credit NASA/JPL-Caltech/Dan Goods)",
    },
    "sda-s2r003": {
        "file": "S2R003_M1010201_1.json",
        "url": "https://osp-rs.stat.gov.lt/rest_json/data/S2R003_M1010201_1",
        "sha256": None,
        "content": "f223f83b842b48e735dae62c441b07e9b5e18d85fb715ec4dc07572ee17b78e1",
        "what": "State Data Agency, indicator S2R003 'Vidutinė temperatūra', REST JSON",
    },
    "open-meteo-2008": {
        "file": "openmeteo_2008.json",
        "url": ("https://archive-api.open-meteo.com/v1/archive?latitude=54.6331&longitude=25.1"
                "&start_date=2008-01-01&end_date=2008-12-31"
                "&daily=temperature_2m_mean,temperature_2m_max&timezone=Europe%2FVilnius"),
        "sha256": None,
        "content": "b8478a4c464832040210ea880af664a1f6febbb99a9be843ad7330a97643ca62",  # re-recorded 21 Dec 2026: July 2008 17.65 °C (17.66 on 17 Dec), January −1.54; 17.7 and −1.5 at one decimal unchanged
        "what": "Open-Meteo historical weather API (reanalysis), 2008 at the station's coordinates",
    },
}

# Pages read for published numbers (fetched once into CACHE/pages; each quote is
# searched for in the page's text and the script stops if it is not there).
PAGES = {
    "feynman": ("pages/feynman.htm", "https://calteches.library.caltech.edu/51/2/CargoCult.htm"),
    "arxiv-atlas": ("pages/arxiv_atlas.html", "https://arxiv.org/abs/1207.7214"),
    "arxiv-cms": ("pages/arxiv_cms.html", "https://arxiv.org/abs/1207.7235"),
    "arxiv-higgs-2015": ("pages/arxiv_higgs_2015.html", "https://arxiv.org/abs/1503.07589"),
    "inspire-atlas": ("pages/inspire_atlas.json",
                      "https://inspirehep.net/api/literature?q=arxiv:1207.7214&fields=author_count,titles,publication_info,dois"),
    "inspire-cms": ("pages/inspire_cms.json",
                    "https://inspirehep.net/api/literature?q=arxiv:1207.7235&fields=author_count,titles,publication_info,dois"),
    "nssdc-mariner4": ("pages/nssdc_mariner4.html",
                       "https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1964-077A"),
    "nssdc-mariner4-tv": ("pages/nssdc_m4_tv.html",
                          "https://nssdc.gsfc.nasa.gov/nmc/experiment/display.action?id=1964-077A-01"),
    "open-meteo-licence": ("pages/openmeteo_licence.html", "https://open-meteo.com/en/licence"),
    "wikipedia-ascii": ("pages/wiki_ascii.html", "https://en.wikipedia.org/wiki/ASCII"),
    "ncei-C00861": ("pages/ncei_C00861.xml", SOURCES["ncei-C00861"]["url"]),
    "ghcn-version": ("pages/ghcnd-version.txt", "https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-version.txt"),
    "record-328-page": ("pages/record328_api.json", "https://opendata.cern.ch/api/records/328"),
    # the record's HTML page carries the licence sentence (the API answer does not); read 21 Dec 2026
    "record-328-html": ("pages/record328.html", "https://opendata.cern.ch/record/328"),
}


# --------------------------------------------------------------------------
# Fetching and checking
# --------------------------------------------------------------------------
def fetch(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    last = None
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=600) as r, open(dest.with_suffix(dest.suffix + ".part"), "wb") as f:
                shutil.copyfileobj(r, f)
            dest.with_suffix(dest.suffix + ".part").rename(dest)
            return
        except Exception as e:  # noqa: BLE001 - retried, then reported
            last = e
    raise SystemExit(f"could not fetch {url}: {last}")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def adler32_file(p: Path) -> str:
    a = 1
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            a = zlib.adler32(b, a)
    return f"{a:08x}"


def content_sha(key: str, p: Path) -> str:
    d = json.loads(p.read_text(encoding="utf-8"))
    if key == "sda-s2r003":
        part = {"dataSets": d["dataSets"], "structure": d["structure"]}
    else:
        part = {k: d[k] for k in ("latitude", "longitude", "elevation", "timezone", "daily_units", "daily")}
    blob = json.dumps(part, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def get(key: str) -> Path:
    s = SOURCES[key]
    p = CACHE / s["file"]
    if not p.exists():
        fetch(s["url"], p)
    if s.get("sha256") and sha256_file(p) != s["sha256"]:
        raise SystemExit(f"{key}: SHA-256 {sha256_file(p)} differs from the recorded {s['sha256']}: "
                         "the file was rewritten; check every number of the brief again")
    if s.get("content") and content_sha(key, p) != s["content"]:
        raise SystemExit(f"{key}: the data part changed (content SHA-256 {content_sha(key, p)})")
    if s.get("adler32") and adler32_file(p) != s["adler32"]:
        raise SystemExit(f"{key}: adler32 {adler32_file(p)} differs from the record's {s['adler32']}")
    return p


def page_text(name: str) -> str | None:
    rel, url = PAGES[name]
    p = CACHE / rel
    if not p.exists():
        try:
            fetch(url, p)
        except SystemExit:
            return None
    s = p.read_text(encoding="utf-8", errors="replace")
    if s.lstrip().startswith("<"):
        s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
        s = re.sub(r"<[^>]+>", " ", s)
        s = html.unescape(s)
    return re.sub(r"\s+", " ", s)


def pdf_text(p: Path) -> str | None:
    if not shutil.which("mutool"):
        return None
    out = subprocess.run(["mutool", "draw", "-F", "txt", "-o", "-", str(p)], capture_output=True, check=True).stdout
    return re.sub(r"\s+", " ", out.decode("utf-8", errors="replace"))


# --------------------------------------------------------------------------
# Output helpers
# --------------------------------------------------------------------------
NUM: dict[str, dict] = {}
PUB: dict[str, dict] = {}
UNVERIFIED: dict[str, str] = {}


def rnd(x, nd: int) -> float:
    """Round half up (as by hand), from an exact Fraction or int."""
    f = Fraction(x)
    d = Decimal(f.numerator) / Decimal(f.denominator)
    q = Decimal(1).scaleb(-nd)
    return float(d.quantize(q, rounding=ROUND_HALF_UP))


def put(name: str, value, unit: str, how: str, src: str) -> None:
    if name in NUM:
        raise SystemExit(f"duplicate number {name}")
    NUM[name] = {"value": value, "unit": unit, "how": how, "from": src}


def quote(name: str, value, unit: str, page: str, q: str, *, text: str | None = None, url: str | None = None) -> None:
    t = text if text is not None else page_text(page)
    if t is None:
        UNVERIFIED[name] = f"page {page} not reachable on the run"
        return
    if q not in t:
        raise SystemExit(f"{name}: the quoted line is not in {page}: {q!r}")
    PUB[name] = {"value": value, "unit": unit, "source": url or PAGES[page][1], "quote": q, "opened": OPENED}


def hexs(b: bytes) -> str:
    return " ".join(f"{x:02X}" for x in b)


# --------------------------------------------------------------------------
# 1. The Vilnius file
# --------------------------------------------------------------------------
def vilnius() -> dict:
    src = "ghcn-vilnius"
    p = get(src)
    raw = p.read_bytes()
    put("vilnius.file.bytes", len(raw), "bytes", "length of the file", src)
    put("vilnius.file.sha256", SOURCES[src]["sha256"], "", "SHA-256 of the file", src)
    put("vilnius.file.bytes_above_7F", sum(1 for b in raw if b > 0x7F), "bytes", "bytes with a value above 7F", src)
    put("vilnius.file.line_ends_0A", raw.count(b"\n"), "bytes", "count of the byte 0A", src)
    put("vilnius.file.bytes_0D", raw.count(b"\r"), "bytes", "count of the byte 0D", src)
    put("vilnius.file.ends_with_0A", raw.endswith(b"\n"), "", "last byte is 0A", src)
    put("vilnius.editor_last_line", raw.count(b"\n") + 1, "line", "line ends + 1: the empty line an editor shows after the last line end (Ctrl+End)", src)

    text = raw.decode("ascii")
    lines = text.split("\n")[:-1]
    rows = list(csv.reader(io.StringIO(text)))
    header, data = rows[0], rows[1:]
    put("vilnius.columns", len(header), "columns", "fields of line 1", src)
    put("vilnius.column_names", header, "", "line 1", src)
    put("vilnius.rows", len(data), "rows", "lines after line 1", src)
    put("vilnius.rows_minus_header_check", raw.count(b"\n") + 1 - 1 - 1, "rows", "editor's last line − the empty line − the line of names (seminar)", src)
    col = {n: i for i, n in enumerate(header)}
    dates = [dt.date.fromisoformat(r[col["DATE"]]) for r in data]
    put("vilnius.first_date", dates[0].isoformat(), "", "DATE of the first row", src)
    put("vilnius.last_date", dates[-1].isoformat(), "", "DATE of the last row", src)
    st = data[0]
    put("vilnius.station", {"id": st[0], "lat": st[2], "lon": st[3], "elev_m": st[4], "name": st[5]}, "", "fields 1-6 of row 1", src)
    put("vilnius.fixed_fields_same_on_every_row", all(r[:6] == st[:6][:1] + r[1:2] + st[2:6] for r in data), "", "STATION, LATITUDE, LONGITUDE, ELEVATION, NAME equal on every row", src)

    # calendar days without a row
    span = (dates[-1] - dates[0]).days + 1
    have = set(dates)
    missing = [dates[0] + dt.timedelta(d) for d in range(span) if dates[0] + dt.timedelta(d) not in have]
    by_year = Counter(d.year for d in missing)
    put("vilnius.calendar_days", span, "days", "1 Jan 1881 to 24 Aug 2025, both counted", src)
    put("vilnius.days_without_row", len(missing), "days", "calendar days with no row", src)
    put("vilnius.days_without_row_by_year", {str(y): n for y, n in sorted(by_year.items())}, "days", "missing days counted per year", src)
    put("vilnius.days_without_row_1915_1917", sum(by_year[y] for y in (1915, 1916, 1917)), "days", "sum of 1915, 1916, 1917", src)
    put("vilnius.days_without_row_1883_1884", by_year[1883] + by_year[1884], "days", "sum of 1883, 1884", src)
    put("vilnius.days_without_row_1941_1944", by_year[1941] + by_year[1944], "days", "sum of 1941, 1944", src)
    put("vilnius.share_days_with_row", rnd(Fraction(len(data), span), 3), "", f"{len(data)} ÷ {span}, to 3 decimals", src)
    put("vilnius.share_days_with_row_slide", rnd(Fraction(len(data), span), 2), "", "the same, to 2 decimals", src)
    put("vilnius.share_days_with_row_percent", rnd(Fraction(100 * len(data), span), 0), "%", "the same in %", src)

    # attributes: three places, two commas
    attr_cols = [c for c in header if c.endswith("_ATTRIBUTES")]
    filled = [r[col[c]] for r in data for c in attr_cols if r[col[c]] != ""]
    put("vilnius.attributes_filled", len(filled), "fields", "non-empty …_ATTRIBUTES fields, 5 columns", src)
    put("vilnius.attributes_with_three_places", sum(1 for a in filled if a.count(",") == 2), "fields", "filled attributes with exactly two commas", src)

    def ival(r, c):
        v = r[col[c]]
        return None if v == "" else int(v)

    # TMAX over the record
    tmax = [(dates[i], ival(r, "TMAX"), r[col["TMAX_ATTRIBUTES"]].split(",")) for i, r in enumerate(data) if r[col["TMAX"]] != ""]
    put("vilnius.tmax.rows", len(tmax), "rows", "rows with a TMAX value", src)
    q = Counter(a[1] for _, _, a in tmax)
    put("vilnius.tmax.quality_flags", {("empty" if k == "" else k): n for k, n in sorted(q.items())}, "rows", "second place of TMAX_ATTRIBUTES", src)
    flagged = sum(n for k, n in q.items() if k != "")
    put("vilnius.tmax.flagged", flagged, "rows", "TMAX with a quality flag", src)
    put("vilnius.tmax.source_flags", dict(sorted(Counter(a[2] for _, _, a in tmax).items())), "rows", "third place of TMAX_ATTRIBUTES", src)
    put("vilnius.tmax.measurement_flag_empty", sum(1 for _, _, a in tmax if a[0] == ""), "rows", "first place empty", src)
    unfl = [(d, v) for d, v, a in tmax if a[1] == ""]
    lo = min(unfl, key=lambda t: (t[1], t[0]))
    hi = max(unfl, key=lambda t: (t[1], -t[0].toordinal()))
    put("vilnius.tmax.unflagged_min", {"tenths": lo[1], "degC": lo[1] / 10, "date": lo[0].isoformat()}, "tenths of °C", "smallest unflagged TMAX", src)
    put("vilnius.tmax.unflagged_max", {"tenths": hi[1], "degC": hi[1] / 10, "date": hi[0].isoformat()}, "tenths of °C", "largest unflagged TMAX", src)
    put("vilnius.tmax.unflagged_count", len(unfl), "rows", "TMAX without a quality flag", src)
    put("vilnius.tmax.share_flagged", rnd(Fraction(flagged, len(tmax)), 4), "", f"{flagged} ÷ {len(tmax)}, to 4 decimals", src)
    put("vilnius.tmax.share_flagged_percent", rnd(Fraction(100 * flagged, len(tmax)), 2), "%", "the same in %", src)
    put("vilnius.tmax.one_in", rnd(Fraction(len(tmax), flagged), 0), "", f"{len(tmax)} ÷ {flagged}, rounded: 1 value in this many", src)
    put("vilnius.tmax.one_in_exact", rnd(Fraction(len(tmax), flagged), 2), "", f"{len(tmax)} ÷ {flagged}", src)
    xrows = []
    for i, r in enumerate(data):
        if r[col["TMAX"]] and r[col["TMAX_ATTRIBUTES"]].split(",")[1] == "X":
            xrows.append({"date": r[1], "line": i + 2, "TMAX": r[col["TMAX"]], "TMAX_ATTRIBUTES": r[col["TMAX_ATTRIBUTES"]],
                          "TMIN": r[col["TMIN"]], "TAVG": r[col["TAVG"]],
                          "TMAX_degC": int(r[col["TMAX"]]) / 10, "TMIN_degC": int(r[col["TMIN"]]) / 10, "TAVG_degC": int(r[col["TAVG"]]) / 10})
    put("vilnius.tmax.x_rows", xrows, "", "rows whose TMAX quality flag is X, fields verbatim", src)
    # One question on this file in three runs of 21 December 2026 ("Plot the distribution of
    # the daily maximum temperature."): the maxima each kept, by the rule each reported.
    pairs = [(ival(r, "TMAX"), ival(r, "TMIN"), r[col["TMAX_ATTRIBUTES"]].split(",")[1]) for r in data if r[col["TMAX"]] != ""]
    put("llm.three_chats_maxima_kept", {
        "every flagged value left out": sum(1 for _, _, f in pairs if f == ""),
        "below the day's minimum, or outside -40 to 40 °C, left out": sum(
            1 for hi_, lo_, _ in pairs if -400 <= hi_ <= 400 and not (lo_ is not None and hi_ < lo_)),
        "the two values flagged X left out": sum(1 for _, _, f in pairs if f != "X")},
        "maxima", "the values kept under each run's rule, recounted here; the answers are on the workbook page of the histogram lecture", src)
    assert sorted(NUM["llm.three_chats_maxima_kept"]["value"].values()) == [42439, 42661, 42717]

    # TAVG over the record
    tavg_attr = Counter(r[col["TAVG_ATTRIBUTES"]] for r in data if r[col["TAVG"]] != "")
    put("vilnius.tavg.rows", sum(tavg_attr.values()), "rows", "rows with a TAVG value", src)
    put("vilnius.tavg.attributes", dict(sorted(tavg_attr.items())), "rows", "TAVG_ATTRIBUTES, whole field", src)
    put("vilnius.tavg.measurement_flag_H", sum(n for a, n in tavg_attr.items() if a.split(",")[0] == "H"), "rows", "TAVG with H in the first place", src)

    # Line 12 191 (31 July 1915) and line 50 989 (2 July 2025)
    def line_info(date: str) -> dict:
        n = next(i for i, ln in enumerate(lines) if ln.split(",")[1] == f'"{date}"')
        ln = lines[n]
        b = ln.encode("ascii")
        s_chars = sum(b)
        s = s_chars + 0x0A
        off_line = sum(len(x) + 1 for x in lines[:n])
        info = {"line_number": n + 1, "text": ln, "chars": len(ln), "bytes_with_line_end": len(b) + 1,
                "sum_chars": s_chars, "sum_with_line_end": s, "sum_hex_bytes": hexs(s.to_bytes(2, "big")),
                "checksum_last_byte_hex": f"{s % 256:02X}", "checksum_last_byte": s % 256,
                "offset_of_line_hex": f"{off_line:08X}", "line_end_hex": "0A"}
        f = csv.reader([ln]).__next__()
        tm = f'"{f[col["TMAX"]]}"'
        if f[col["TMAX"]]:
            start = ln.index("," + tm + ",") + 2  # 1-based column of the opening quote
            info["tmax_field"] = {"text": tm, "first_char": start, "last_char": start + len(tm) - 1,
                                  "bytes": hexs(tm.encode()), "offset_hex": f"{off_line + start - 1:08X}"}
        return info

    l1915 = line_info("1915-07-31")
    l2025 = line_info("2025-07-02")
    put("vilnius.line_1915_07_31", l1915, "", "the line verbatim, its length, its bytes, its byte sum with the line end 0A", src)
    put("vilnius.line_2025_07_02", l2025, "", "the same for 2 July 2025", src)
    b = l1915["text"].encode()
    s = l1915["sum_with_line_end"]
    put("vilnius.checksum.whole_256s", s // 256, "", f"{s} // 256 (22 × 256 = {22 * 256})", src)
    put("vilnius.checksum.left_after_256s", s - (s // 256) * 256, "", f"{s} − {(s // 256) * 256}", src)
    put("vilnius.checksum.D7_as_decimal", "13 × 16 + 7 = " + str(13 * 16 + 7), "", "hex D7 read by place", src)
    v205 = b.replace(b'"  204"', b'"  205"')
    v240 = b.replace(b'"  204"', b'"  240"')
    for tag, vb in (("204_to_205", v205), ("204_to_240", v240)):
        ss = sum(vb) + 10
        put(f"vilnius.checksum.{tag}", {"sum": ss, "sum_hex_bytes": hexs(ss.to_bytes(2, "big")), "last_byte_hex": f"{ss % 256:02X}", "last_byte": ss % 256},
            "", "the line with one field changed, its sum with the line end and its last byte", src)
    crlf = sum(b) + 0x0D + 0x0A
    put("vilnius.checksum.with_0D_0A", {"sum": crlf, "last_byte_hex": f"{crlf % 256:02X}", "last_byte": crlf % 256}, "", "the line ended with 0D 0A instead of 0A", src)

    # July 2025
    july = [(i, r) for i, r in enumerate(data) if r[1].startswith("2025-07-")]
    put("vilnius.july2025.rows", len(july), "rows", "rows dated 2025-07-*", src)
    put("vilnius.july2025.lines", [july[0][0] + 2, july[-1][0] + 2], "", "first and last line number", src)
    days = []
    for i, r in july:
        days.append({"day": int(r[1][8:]), "date": r[1], "line": i + 2,
                     "tmax": ival(r, "TMAX"), "tmax_attributes": r[col["TMAX_ATTRIBUTES"]] or None,
                     "tmin": ival(r, "TMIN"), "tavg": ival(r, "TAVG"), "tavg_attributes": r[col["TAVG_ATTRIBUTES"]] or None})
    vals = [d["tmax"] for d in days if d["tmax"] is not None]
    blanks = [d["day"] for d in days if d["tmax"] is None]
    S, n, N = sum(vals), len(vals), len(days)
    put("vilnius.july2025.tmax_list", [d["tmax"] for d in days], "tenths of °C", "TMAX of 1-31 July, null = empty", src)
    put("vilnius.july2025.tmax_attributes", sorted({d["tmax_attributes"] for d in days if d["tmax"] is not None}), "", "distinct TMAX_ATTRIBUTES on the days with TMAX", src)
    put("vilnius.july2025.tmax_days", n, "days", "days with TMAX", src)
    put("vilnius.july2025.blank_days", blanks, "day of July", "days without TMAX", src)
    put("vilnius.july2025.tmax_sum", S, "tenths of °C", "sum of the 26 values", src)
    lo = min(days, key=lambda d: (d["tmax"] is None, d["tmax"] if d["tmax"] is not None else 0))
    hi = max((d for d in days if d["tmax"] is not None), key=lambda d: d["tmax"])
    put("vilnius.july2025.tmax_min", {"tenths": lo["tmax"], "day": lo["day"]}, "tenths of °C", "smallest value", src)
    put("vilnius.july2025.tmax_max", {"tenths": hi["tmax"], "day": hi["day"]}, "tenths of °C", "largest value", src)
    put("vilnius.july2025.quality_flagged", sum(1 for d in days if d["tmax"] is not None and d["tmax_attributes"].split(",")[1] != ""), "days", "TMAX with a quality flag", src)
    put("vilnius.july2025.mean_tenths_26", rnd(Fraction(S, n), 2), "tenths of °C", f"{S} ÷ {n}", src)
    put("vilnius.july2025.mean_tenths_26_slide", rnd(Fraction(S, n), 1), "tenths of °C", f"{S} ÷ {n}, one decimal", src)
    put("vilnius.july2025.mean_degC", rnd(Fraction(S, 10 * n), 1), "°C", f"{S} ÷ {n} ÷ 10, one decimal (the deck's number)", src)
    put("vilnius.july2025.mean_degC_2dp", rnd(Fraction(S, 10 * n), 2), "°C", f"{S} ÷ {n} ÷ 10", src)
    put("vilnius.july2025.mean_tenths_31", rnd(Fraction(S, N), 2), "tenths of °C", f"{S} ÷ {N} (blanks as 0)", src)
    put("vilnius.july2025.mean_tenths_31_slide", rnd(Fraction(S, N), 1), "tenths of °C", f"{S} ÷ {N}, one decimal", src)
    put("vilnius.july2025.mean_degC_31", rnd(Fraction(S, 10 * N), 1), "°C", f"{S} ÷ {N} ÷ 10, one decimal", src)
    put("vilnius.july2025.share_days_measured", rnd(Fraction(n, N), 3), "", f"{n} ÷ {N}", src)
    put("vilnius.july2025.share_days_measured_slide", rnd(Fraction(n, N), 2), "", f"{n} ÷ {N}, two decimals", src)
    put("vilnius.july2025.share_days_measured_percent", rnd(Fraction(100 * n, N), 0), "%", f"{n} ÷ {N} in %", src)
    put("vilnius.july2025.share_days_measured_4dp", rnd(Fraction(n, N), 4), "", f"{n} ÷ {N}, four decimals (0.8387…)", src)
    put("vilnius.july2025.share_days_blank", rnd(Fraction(N - n, N), 3), "", f"{N - n} ÷ {N}", src)
    put("vilnius.july2025.share_days_blank_slide", rnd(Fraction(N - n, N), 2), "", f"{N - n} ÷ {N}, two decimals", src)

    first5 = [d["tmax"] for d in days[:5]]
    f4 = [v for v in first5 if v is not None]
    put("vilnius.july2025.first5_tmax", first5, "tenths of °C", "TMAX of 1-5 July, null = empty", src)
    put("vilnius.july2025.first5_sum", sum(f4), "tenths of °C", "sum of the four values", src)
    put("vilnius.july2025.first5_mean_tenths", rnd(Fraction(sum(f4), len(f4)), 2), "tenths of °C", f"{sum(f4)} ÷ {len(f4)}", src)
    put("vilnius.july2025.first5_mean_degC_exact", rnd(Fraction(sum(f4), 10 * len(f4)), 3), "°C", f"{sum(f4)} ÷ {len(f4)} ÷ 10", src)
    put("vilnius.july2025.first5_mean_degC", rnd(Fraction(sum(f4), 10 * len(f4)), 1), "°C", "the same, one decimal", src)
    put("vilnius.july2025.first5_div5_tenths", rnd(Fraction(sum(f4), 5), 2), "tenths of °C", f"{sum(f4)} ÷ 5", src)
    put("vilnius.july2025.first5_div5_degC_exact", rnd(Fraction(sum(f4), 50), 2), "°C", f"{sum(f4)} ÷ 5 ÷ 10", src)
    put("vilnius.july2025.first5_div5_degC", rnd(Fraction(sum(f4), 50), 1), "°C", "the same, one decimal", src)
    put("vilnius.july2025.days_1_2_4_5_6_degC", [d["tmax"] / 10 for d in days if d["day"] in (1, 2, 4, 5, 6)], "°C", "TMAX ÷ 10 on 1, 2, 4, 5, 6 July (seminar check)", src)

    k = len(blanks)
    for tag, v in (("at_min_170", lo["tmax"]), ("at_max_282", hi["tmax"]), ("at_247", 247), ("at_226", 226)):
        tot = S + k * v
        put(f"vilnius.july2025.blanks_{tag}", {"value_tenths": v, "sum": tot, "mean_tenths": rnd(Fraction(tot, N), 2),
                                               "mean_tenths_slide": rnd(Fraction(tot, N), 1), "mean_degC": rnd(Fraction(tot, 10 * N), 1),
                                               "mean_degC_2dp": rnd(Fraction(tot, 10 * N), 2)},
            "tenths of °C / °C", f"{S} + {k} × {v}, ÷ {N}, ÷ 10", src)
    m = rnd(Fraction(S, 10 * n), 1)
    put("vilnius.july2025.range_below", rnd(Fraction(m).limit_denominator(10) - Fraction(rnd(Fraction(S + k * lo['tmax'], 10 * N), 1)).limit_denominator(10), 1), "°C", "24.7 − 23.5 (rounded values)", src)
    put("vilnius.july2025.range_above", rnd(Fraction(rnd(Fraction(S + k * hi['tmax'], 10 * N), 1)).limit_denominator(10) - Fraction(m).limit_denominator(10), 1), "°C", "25.3 − 24.7 (rounded values)", src)

    tv = [d["tavg"] for d in days]
    tb = [d["tavg"] for d in days if d["tmax"] is None]
    to = [d["tavg"] for d in days if d["tmax"] is not None]
    put("vilnius.july2025.tavg_days", sum(1 for v in tv if v is not None), "days", "days with TAVG", src)
    put("vilnius.july2025.tavg_sum", sum(tv), "tenths of °C", "sum of the 31 TAVG", src)
    put("vilnius.july2025.tavg_mean_degC", rnd(Fraction(sum(tv), 10 * len(tv)), 1), "°C", "sum ÷ 31 ÷ 10", src)
    put("vilnius.july2025.tavg_on_blank_days_degC", [v / 10 for v in tb], "°C", "TAVG on the five days without TMAX", src)
    put("vilnius.july2025.tavg_mean_blank_days_degC", rnd(Fraction(sum(tb), 10 * len(tb)), 1), "°C", "their mean", src)
    put("vilnius.july2025.tavg_mean_other_days_degC", rnd(Fraction(sum(to), 10 * len(to)), 1), "°C", "TAVG mean on the 26 days with TMAX", src)
    put("vilnius.july2025.tavg_attributes", sorted({d["tavg_attributes"] for d in days}), "", "distinct TAVG_ATTRIBUTES in July 2025", src)
    put("vilnius.july2025.tmax_degC_min_max", [lo["tmax"] / 10, hi["tmax"] / 10], "°C", "170 and 282 read as tenths", src)
    l3 = lines[july[2][0] + 1]
    put("vilnius.line_2025_07_03_tail", l3[l3.index('"VILNIUS, LH"'):], "", "line of 3 July 2025 from the NAME field on", src)

    put("vilnius.bits_unused_16", 2 ** 16 - len(data), "patterns", f"65 536 − {len(data)}", src)

    # The months of the two maxima whose quality flag is X (TwoAnswers, view "flags"):
    # the month's mean with the flagged value left in, and with it left out.
    MONTHS = {7: "July", 8: "August"}

    def month_stats(vals: list[tuple[int, int]]) -> dict:
        tot, k = sum(v for _, v in vals), len(vals)
        top = max(v for _, v in vals)
        return {"n": k, "sum": tot, "mean_degC": rnd(Fraction(tot, 10 * k), 1), "mean_degC_2dp": rnd(Fraction(tot, 10 * k), 2),
                "max": top, "max_degC": top / 10, "max_days": [d for d, v in vals if v == top]}

    def flagged_month(ym: str) -> dict:
        y, m = int(ym[:4]), int(ym[5:])
        by_day = {int(r[1][8:]): r for r in data if r[1].startswith(ym + "-")}
        entries = []
        for day in range(1, calendar.monthrange(y, m)[1] + 1):
            r = by_day.get(day)
            tm = ival(r, "TMAX") if r else None
            entries.append({"day": day, "tmax": tm,
                            "tmax_attributes": r[col["TMAX_ATTRIBUTES"]] if tm is not None else None,
                            "tmin": ival(r, "TMIN") if r else None})
        have = [(e["day"], e["tmax"]) for e in entries if e["tmax"] is not None]
        flagged_days = [e["day"] for e in entries if e["tmax"] is not None and e["tmax_attributes"].split(",")[1] != ""]
        return {"id": ym, "label": f"{MONTHS[m]} {y}", "month": MONTHS[m], "year": y, "days": len(entries),
                "rows": len(by_day), "entries": entries,
                "attributes": sorted({e["tmax_attributes"] for e in entries if e["tmax"] is not None}),
                "flagged": [{"day": e["day"], "tmax": e["tmax"], "tmax_degC": e["tmax"] / 10, "tmax_attributes": e["tmax_attributes"],
                             "tmin": e["tmin"], "tmin_degC": e["tmin"] / 10} for e in entries if e["day"] in flagged_days],
                "blank_days": [e["day"] for e in entries if e["tmax"] is None],
                "with_flagged": month_stats(have),
                "without_flagged": month_stats([(d, v) for d, v in have if d not in flagged_days])}

    fm = [flagged_month(x["date"][:7]) for x in xrows]
    assert [m["id"] for m in fm] == ["1904-07", "1911-08"] and all(len(m["flagged"]) == 1 for m in fm)
    for m, tag in zip(fm, ("july1904", "august1911")):
        f = m["flagged"][0]
        assert f["tmax_attributes"].split(",")[1] == "X"
        put(f"vilnius.{tag}.days_with_tmax", m["with_flagged"]["n"], "days", f"days of {m['label']} with TMAX", src)
        put(f"vilnius.{tag}.blank_days", m["blank_days"], "day of the month", "days without TMAX", src)
        put(f"vilnius.{tag}.tmax_attributes", m["attributes"], "", "distinct TMAX_ATTRIBUTES of the month", src)
        put(f"vilnius.{tag}.flagged", f, "tenths of °C", "the one maximum of the month with a quality flag, and TMIN of that day", src)
        for key, what in (("with_flagged", "every value in"), ("without_flagged", "the flagged value left out")):
            st = m[key]
            put(f"vilnius.{tag}.{key}", st, "tenths of °C / °C", f"{what}: {st['sum']} ÷ {st['n']} ÷ 10, and the highest value with its days", src)
    # The numbers the deck prints (the slide of the two flagged maxima and its note)
    a, b = fm
    assert (a["with_flagged"]["sum"], a["with_flagged"]["n"], a["with_flagged"]["mean_degC"]) == (7420, 31, 23.9)
    assert (a["without_flagged"]["sum"], a["without_flagged"]["n"], a["without_flagged"]["mean_degC"]) == (5740, 30, 19.1)
    assert (a["without_flagged"]["max"], a["without_flagged"]["max_days"]) == (322, [17])
    assert (b["with_flagged"]["sum"], b["with_flagged"]["n"], b["with_flagged"]["mean_degC"]) == (8652, 30, 28.8)
    assert (b["without_flagged"]["sum"], b["without_flagged"]["n"], b["without_flagged"]["mean_degC"]) == (6672, 29, 23.0)
    assert (b["without_flagged"]["max"], b["without_flagged"]["max_days"], b["blank_days"]) == (290, [7, 13, 14], [6])

    # How ordinary 19.1 °C is: the mean July maximum of every year, flagged values left out
    july_means = {}
    for yy in range(dates[0].year, dates[-1].year + 1):
        vv = [v for d, v, a_ in tmax if d.year == yy and d.month == 7 and a_[1] == ""]
        if len(vv) >= 25:
            july_means[yy] = Fraction(sum(vv), 10 * len(vv))
    ranked = sorted(july_means, key=lambda yy: (july_means[yy], yy))
    near = {yy: rnd(july_means[yy], 1) for yy in range(1900, 1914) if yy in july_means}
    put("vilnius.julys_unflagged.count", len(july_means), "Julys", "Julys with at least 25 unflagged maxima", src)
    put("vilnius.julys_unflagged.median_degC", rnd(statistics.median(july_means.values()), 1), "°C", "median of their mean maxima", src)
    put("vilnius.julys_unflagged.1900_1913_degC", {str(k): v for k, v in near.items()}, "°C", "mean July maximum, flagged values left out, 1900 to 1913", src)
    put("vilnius.julys_unflagged.1900_1913_min", {"year": min(near, key=near.get), "degC": min(near.values())}, "°C", "the coldest of them", src)
    put("vilnius.julys_unflagged.1900_1913_max", {"year": max(near, key=near.get), "degC": max(near.values())}, "°C", "the warmest of them", src)
    put("vilnius.july1904.rank_coldest", ranked.index(1904) + 1, "", "place of July 1904 (flagged value left out) among those Julys, coldest first", src)

    # the 30 Julys of the seminar (TAVG)
    julys = {}
    for y in [1990] + list(range(1995, 2024)):
        rr = [(i, r) for i, r in enumerate(data) if r[1].startswith(f"{y}-07-")]
        tv = [ival(r, "TAVG") for _, r in rr]
        tv_ok = [v for v in tv if v is not None]
        fl = sum(1 for _, r in rr if r[col["TAVG"]] and r[col["TAVG_ATTRIBUTES"]].split(",")[1] != "")
        julys[y] = {"rows": len(rr), "tavg_days": len(tv_ok), "tavg_flagged": fl, "tavg_sum": sum(tv_ok),
                    "noaa_mean_exact": Fraction(sum(tv_ok), 10 * len(tv_ok)),
                    "first5": tv[:5], "line_1_july": rr[0][0] + 2,
                    "attributes": sorted({r[col["TAVG_ATTRIBUTES"]] for _, r in rr})}
    p_dly = get("ghcn-vilnius-dly")
    dl = p_dly.read_text(encoding="ascii").split("\n")
    dly_line = next(x for x in dl if x.startswith("LH000026730202507TMAX"))
    put("vilnius.dly.address", SOURCES["ghcn-vilnius-dly"]["url"], "", "the fixed-width form of the same record", "ghcn-vilnius-dly")
    put("vilnius.dly.line_2025_07_TMAX", dly_line, "", "the .dly line of July 2025, TMAX, verbatim", "ghcn-vilnius-dly")
    dvals = [int(dly_line[21 + 8 * i: 26 + 8 * i]) for i in range(31)]
    put("vilnius.dly.july2025_matches_csv", dvals == [(-9999 if d["tmax"] is None else d["tmax"]) for d in days], "",
        "the 31 values of the .dly line (VALUE at 22-26 + 8·(day−1)) equal the CSV's, −9999 for a blank", "ghcn-vilnius-dly")
    put("vilnius.dly.minus9999_in_july2025_tmax", dvals.count(-9999), "days", "−9999 in that line", "ghcn-vilnius-dly")
    return {"days": days, "S": S, "n": n, "N": N, "julys": julys, "l1915": l1915, "l2025": l2025, "rows": len(data), "flagged_months": fm}


# --------------------------------------------------------------------------
# 2. Bits, bytes, text (computed with Python's own tables)
# --------------------------------------------------------------------------
def bits_and_text() -> None:
    src = "computed"
    put("bits.powers_1_to_5", [2 ** k for k in range(1, 6)], "patterns", "2^k, k = 1…5", src)
    put("bits.powers_8_to_16", [2 ** k for k in range(8, 17)], "patterns", "2^k, k = 8…16", src)
    put("bits.power_10", 2 ** 10, "patterns", "2^10 (Check Yourself 1)", src)
    put("bits.power_32", 2 ** 32, "patterns", "2^32", src)
    put("bits.power_0", 2 ** 0, "patterns", "2^0", src)
    put("bits.byte_max", 2 ** 8 - 1, "", "largest number of 8 bits", src)

    def need(n):
        k = 0
        while 2 ** k < n:
            k += 1
        return {"count": n, "bits": k, "too_few": 2 ** (k - 1), "enough": 2 ** k}
    put("bits.needed_31", need(31), "bits", "fewest k with 2^k at least 31", src)
    put("bits.needed_366", need(366), "bits", "fewest k with 2^k at least 366", src)
    put("bits.needed_51041", need(51041), "bits", "fewest k with 2^k at least 51 041", src)
    put("bits.place_values", [2 ** k for k in range(7, -1, -1)], "", "places of one byte", src)
    put("bits.byte_5", format(5, "08b"), "", "5 in 8 bits", src)
    put("bits.byte_65", format(65, "08b"), "", "65 in 8 bits (64 + 1)", src)
    # A place is worth the number of patterns of the places to its right: counting up,
    # the patterns run out at 2, 4 and 8, and the next number needs one more place.
    assert all(len(format(2 ** k - 1, "b")) == k and len(format(2 ** k, "b")) == k + 1 for k in (1, 2, 3))
    put("bits.count_0_to_8", [format(k, "b") for k in range(9)], "", "0 to 8 in binary, without leading zeros", src)
    put("bits.new_place_at", {"binary": [2, 4, 8], "decimal": [10, 100]}, "", "the numbers that need one more place than the number before", src)
    for key in ("vilnius.july2025.rows", "vilnius.july2025.tmax_days"):
        v = NUM[key]["value"]
        parts = [2 ** k for k in range(7, -1, -1) if v >> k & 1]
        assert sum(parts) == v
        put(f"bits.byte_{v}", {"bin": format(v, "08b"), "parts": parts}, "", f"{v} as a sum of place values, largest first", src)
    assert (NUM["bits.byte_31"]["value"]["parts"], NUM["bits.byte_26"]["value"]["parts"]) == ([16, 8, 4, 2, 1], [16, 8, 2])
    put("bits.hex_table", [{"dec": i, "bin": format(i, "04b"), "hex": f"{i:X}"} for i in range(16)], "", "0-15", src)
    put("bits.hex_1100", {"hex": f"{0b1100:X}", "dec": 0b1100}, "", "1100 in hex and decimal", src)
    put("bits.hex_41", 4 * 16 + 1, "", "4 × 16 + 1", src)
    put("bits.hex_D7", 0xD7, "", "13 × 16 + 7", src)

    asc = {c: ord(c) for c in ' ",024AHLa'}
    put("text.ascii_codes", {("space" if c == " " else c): v for c, v in asc.items()}, "", "ord() of each character", src)
    put("text.A", {"dec": 65, "bin": format(ord("A"), "08b"), "hex": f"{ord('A'):X}"}, "", "A", src)
    put("text.a", {"dec": ord("a"), "bin": format(ord("a"), "08b"), "hex": f"{ord('a'):X}", "differs_by": ord("a") - ord("A")}, "", "a", src)
    put("text.LH_bytes", hexs("LH".encode()), "", "L, H", src)
    put("text.204_bytes", hexs("204".encode()), "", "the characters 2, 0, 4", src)
    put("text.24_7_bytes", hexs("24.7".encode()), "", "the characters of 24.7", src)
    put("text.Vilnius_bytes", hexs("Vilnius".encode("utf-8")), "", "UTF-8 bytes", src)
    sb = "Šiauliai".encode("utf-8")
    put("text.Siauliai_utf8", {"bytes": hexs(sb), "chars": len("Šiauliai"), "n_bytes": len(sb)}, "", "UTF-8 bytes", src)
    put("text.Siauliai_utf8_read_cp1257", {"text": sb.decode("cp1257"), "codepoints": [f"U+{ord(c):04X}" for c in sb.decode("cp1257")[:2]]},
        "", "UTF-8 bytes decoded with Python's cp1257", src)
    put("text.S_caron", {"codepoint": f"U+{ord('Š'):04X}", "utf8": hexs("Š".encode()), "cp1257": hexs("Š".encode("cp1257"))}, "", "Š", src)
    put("text.degree", {"codepoint": f"U+{ord('°'):04X}", "utf8": hexs("°".encode())}, "", "°", src)
    put("text.A_codepoint", f"U+{ord('A'):04X}", "", "A", src)
    dc = "°C".encode("utf-8")
    put("text.degC_utf8", {"bytes": hexs(dc), "read_cp1257": dc.decode("cp1257")}, "", "°C in UTF-8, read as cp1257", src)
    put("text.e_dot_u_macron", {"ė": {"cp1257": hexs("ė".encode("cp1257")), "utf8": hexs("ė".encode())},
                                "ū": {"cp1257": hexs("ū".encode("cp1257")), "utf8": hexs("ū".encode())}}, "", "ė and ū in both tables", src)
    put("text.separator_and_comma", {";": f"{ord(';'):02X}", ",": f"{ord(','):02X}"}, "", "bytes of ; and ,", src)
    cp = 0x160
    eleven = format(cp, "011b")
    put("text.utf8_packing_S", {"codepoint_bin": format(cp, "b"), "eleven_bits": f"{eleven[:5]} {eleven[5:]}",
                                "pattern": "110xxxxx 10xxxxxx", "bytes_bin": " ".join(format(b, "08b") for b in "Š".encode()),
                                "bytes_hex": hexs("Š".encode())}, "", "U+0160 packed into two bytes", src)
    line = "Šiaulių AMS: 6 °C\n"
    u, w = line.encode("utf-8"), line.encode("cp1257")
    put("text.seminar_line", {"text": line.rstrip("\n"), "chars_with_line_end": len(line), "utf8_bytes": len(u), "utf8_hex": hexs(u),
                              "cp1257_bytes": len(w), "cp1257_hex": hexs(w),
                              "cp1257_read_as_utf8": w.decode("utf-8", errors="replace").rstrip("\n")}, "",
        "the seminar's typed line with its line end 0A, in both tables; cp1257 bytes decoded as UTF-8 with U+FFFD for invalid bytes", src)


# --------------------------------------------------------------------------
# 3. Station list
# --------------------------------------------------------------------------
def stations() -> None:
    src = "ghcnd-stations"
    raw = get(src).read_bytes()
    lines = raw.decode("ascii").split("\n")
    if lines[-1] == "":
        lines = lines[:-1]
    put("stations.lines", len(lines), "lines", "lines of ghcnd-stations.txt", src)
    put("stations.bytes", len(raw), "bytes", "length", src)
    put("stations.bytes_above_7F", sum(1 for b in raw if b > 0x7F), "bytes", "bytes above 7F", src)
    lh = [(i + 1, ln[:11], ln[41:71].strip()) for i, ln in enumerate(lines) if ln.startswith("LH")]
    put("stations.LH_count", len(lh), "stations", "lines whose id starts LH", src)
    put("stations.LH", [{"line": i, "id": s, "name": nm} for i, s, nm in lh], "", "the LH stations", src)
    put("stations.LH_names_ascii_only", all(all(ord(c) < 128 for c in nm) for _, _, nm in lh), "", "no byte above 7F in an LH name", src)
    for nm in ("SIAULIAI", "PANEVEZYS", "VARENA", "SOVETSK", "VILNIUS"):
        i, s, _ = next(t for t in lh if t[2] == nm)
        put(f"stations.{nm}", {"line": i, "id": s}, "", f"the LH line named {nm}", src)
    v = next(ln for ln in lines if ln.startswith("LH000026730"))
    put("stations.vilnius_line", v.rstrip(), "", "the station's line", src)


# --------------------------------------------------------------------------
# 4. CERN Open Data record 328 (and 329)
# --------------------------------------------------------------------------
def record328() -> None:
    meta = json.loads(get("record-328-metadata").read_text(encoding="utf-8"))
    r328 = next(r for r in meta if r["recid"] == "328")
    r329 = next(r for r in meta if r["recid"] == "329")
    src = "record-328-metadata"
    put("cern328.title", r328["title"], "", "title", src)
    put("cern328.doi", r328["doi"], "", "doi", src)
    put("cern328.file", {"name": r328["files"][0]["uri"].rsplit("/", 1)[1], "size": r328["files"][0]["size"],
                         "checksum": r328["files"][0]["checksum"]}, "", "files[0]", src)
    put("cern328.number_files", len(r328["files"]), "files", "files listed", src)
    put("cern328.distribution", r328["distribution"], "", "distribution block (events, uncompressed size)", src)
    put("cern328.semantics_columns", len(r328["dataset_semantics"]), "columns", "variables described", src)
    und = [(x["variable"], x["description"]) for x in r328["dataset_semantics"] if "undefined" in x["description"]]
    le1 = [v for v, d in und if "leq$ 1" in d]
    eq0 = [v for v, d in und if "= 0" in d]
    put("cern328.undefined_columns", len(und), "columns", "descriptions that contain 'undefined'", src)
    put("cern328.undefined_if_jet_num_le_1", le1, "", "'undefined if PRI_jet_num ≤ 1'", src)
    put("cern328.undefined_if_jet_num_0", eq0, "", "'undefined if PRI_jet_num = 0'", src)
    put("cern328.page_writes_minus999", "999" in json.dumps(r328), "", "does the record's metadata contain 999", src)
    put("cern329.doi", r329["doi"], "", "record 329 doi", src)
    put("cern328.licence_field", r328.get("license"), "", "the 'license' field of the source JSON (null: the portal shows its default)", src)

    p = get("atlas-higgs-328")
    src = "atlas-higgs-328"
    put("cern328.file_bytes", p.stat().st_size, "bytes", "length of the .csv.gz", src)
    put("cern328.file_adler32", adler32_file(p), "", "adler32 of the .csv.gz (zlib)", src)
    put("cern328.file_sha256", SOURCES[src]["sha256"], "", "SHA-256 of the .csv.gz", src)
    with gzip.open(p, "rt", encoding="ascii", newline="") as f:
        rd = csv.reader(f)
        head = next(rd)
        c = {n: i for i, n in enumerate(head)}
        n = 0
        de = 0
        jets = Counter()
        mmc_m = 0
        three = []
        for row in rd:
            n += 1
            if row[c["DER_deltaeta_jet_jet"]] == "-999.0":
                de += 1
            if row[c["DER_mass_MMC"]] == "-999.0":
                mmc_m += 1
            jets[row[c["PRI_jet_num"]]] += 1
            if row[c["EventId"]] in ("100000", "100001", "100002"):
                three.append({k: row[c[k]] for k in ("EventId", "DER_mass_MMC", "DER_deltaeta_jet_jet", "PRI_jet_num")})
    put("cern328.rows", n, "rows", "data lines after the header", src)
    put("cern328.columns", len(head), "columns", "fields of the header", src)
    put("cern328.column_names", head, "", "header", src)
    put("cern328.deltaeta_minus999", de, "rows", "DER_deltaeta_jet_jet == -999.0", src)
    put("cern328.deltaeta_share", rnd(Fraction(de, n), 3), "", f"{de} ÷ {n}", src)
    put("cern328.deltaeta_share_slide", rnd(Fraction(de, n), 2), "", f"{de} ÷ {n}, two decimals", src)
    put("cern328.jet_num_counts", dict(sorted(jets.items())), "rows", "PRI_jet_num", src)
    put("cern328.mass_mmc_minus999", mmc_m, "rows", "DER_mass_MMC == -999.0", src)
    put("cern328.rows_100000_100002", three, "", "4 columns of EventId 100000-100002, verbatim", src)
    m = [Fraction(x["DER_mass_MMC"]) for x in three]
    put("cern328.mmc_sum_two", float(m[0] + m[1]), "GeV", "138.47 + 160.937", src)
    put("cern328.mmc_mean_mark_left_out", rnd((m[0] + m[1]) / 2, 1), "GeV", "(138.47 + 160.937) ÷ 2", src)
    put("cern328.mmc_mean_mark_left_out_exact", float((m[0] + m[1]) / 2), "GeV", "the same, exact", src)
    put("cern328.mmc_mean_mark_as_number", rnd(sum(m) / 3, 1), "GeV", "(138.47 + 160.937 − 999.0) ÷ 3", src)
    put("cern328.mmc_mean_mark_as_number_exact", float(sum(m) / 3), "GeV", "the same, exact (float)", src)

    p9 = get("record-329-pdf")
    t = pdf_text(p9)
    q = "in this case, their value is −999.0, which is outside the normal range of all variables."
    if t is None:
        UNVERIFIED["cern329.minus999_wording"] = "mutool missing: the PDF's text could not be read on this run"
    elif q not in t:
        raise SystemExit("record 329: the −999.0 line was not found")
    else:
        PUB["cern329.minus999_wording"] = {"value": -999.0, "unit": "", "source": SOURCES["record-329-pdf"]["url"], "quote": q,
                                           "opened": OPENED}
    t328 = page_text("record-328-html")
    q328 = "These open data are released under the Creative Commons Zero v1.0 Universal license."
    if t328 and q328 in t328:
        PUB["cern328.licence"] = {"value": "CC0 1.0", "unit": "", "source": "https://opendata.cern.ch/record/328",
                                  "quote": q328, "opened": "2026-12-21"}
    else:
        UNVERIFIED["cern328.licence"] = ("the record's page and API (opendata.cern.ch/record/328, /api/records/328) answered 504 "
                                         "on every try of 17 Dec 2026 (02:18-02:40 local time); the portal's source JSON has "
                                         "\"license\": null, so the CC0 wording could not be read today")



# --------------------------------------------------------------------------
# 0. CERN and its data (Part 0): the accelerator chain, the layers of a
#    detector, one line of record 328 with its checksums
# --------------------------------------------------------------------------
C_M_S = 299_792_458                    # the speed of light, m/s (exact by definition)
M_PROTON_EV = Decimal("938272088.16")  # proton mass, eV (CODATA 2018)
M_HMINUS_EV = M_PROTON_EV + 2 * Decimal("510998.95") - Decimal("14.36")  # H−: a proton, two electrons, bound

# Each stage: what the beam has when it leaves it, and the sizes, as CERN's pages give them
# (checked in published(): CERN_PAGES). The source's, Linac4's, the Booster's and the LHC's
# figures are kinetic energies; the PS's 26 GeV and the SPS's 450 GeV are momenta (26 GeV/c,
# 450 GeV/c: `momentum_eV`), as the toolkit's accel-chain reads them (1 Jan 2027). Only the PS's
# share of c differs in the digits written: 99.935%, not the 99.939% of 26 GeV kinetic.
STAGES = [
    {"id": "source", "name": "Hydrogen bottle", "short": "H₂", "kind": "source", "particle": "H⁻ ion",
     "kinetic_eV": Decimal("45e3"), "energy_text": "45 keV", "size_m": None, "size_text": "",
     "what": "hydrogen gas; the source adds an electron to each atom: H⁻ ions"},
    {"id": "linac4", "name": "Linac4", "short": "Linac4", "kind": "linear", "particle": "H⁻ ion",
     "kinetic_eV": Decimal("160e6"), "energy_text": "160 MeV", "size_m": 86, "size_text": "86 m long",
     "what": "a straight accelerator"},
    {"id": "psb", "name": "Proton Synchrotron Booster", "short": "PSB", "kind": "ring", "particle": "proton",
     "kinetic_eV": Decimal("2e9"), "energy_text": "2 GeV", "size_m": 157, "size_text": "157 m around",
     "what": "four stacked rings; a foil strips the two electrons: protons"},
    {"id": "ps", "name": "Proton Synchrotron", "short": "PS", "kind": "ring", "particle": "proton",
     "momentum_eV": Decimal("26e9"), "energy_text": "26 GeV/c", "size_m": 628, "size_text": "628 m around",
     "what": "CERN's oldest working ring, 1959"},
    {"id": "sps", "name": "Super Proton Synchrotron", "short": "SPS", "kind": "ring", "particle": "proton",
     "momentum_eV": Decimal("450e9"), "energy_text": "450 GeV/c", "size_m": 6900, "size_text": "nearly 7 km around",
     "what": "the last ring before the LHC"},
    {"id": "lhc", "name": "Large Hadron Collider", "short": "LHC", "kind": "ring", "particle": "proton",
     "kinetic_eV": Decimal("6.8e12"), "energy_text": "6.8 TeV", "size_m": 26659, "size_text": "26.7 km around",
     "what": "two beams in opposite directions, crossing at four experiments"},
]


def kinetic_of(momentum_eV: Decimal, mass_eV: Decimal) -> Decimal:
    """T = sqrt(p^2 c^2 + m^2 c^4) - m c^2, the kinetic energy of a momentum."""
    from decimal import getcontext
    getcontext().prec = 40
    return (momentum_eV * momentum_eV + mass_eV * mass_eV).sqrt() - mass_eV


def speed(kinetic_eV: Decimal, mass_eV: Decimal) -> dict:
    """beta = v / c from the kinetic energy: gamma = 1 + T / mc^2, beta = sqrt(1 - 1/gamma^2)."""
    from decimal import getcontext
    getcontext().prec = 40
    g = 1 + kinetic_eV / mass_eV
    one_minus_beta = 1 - (1 - 1 / (g * g)).sqrt()
    beta = 1 - one_minus_beta
    return {"gamma": float(g), "beta": float(beta), "one_minus_beta": float(one_minus_beta),
            "slower_by_m_s": float(one_minus_beta * C_M_S)}


def pct_text(beta: float) -> str:
    """The share of c as a percentage, with enough digits to show what differs from 100 %."""
    if beta < 0.99:
        return f"{beta * 100:.3g}%"
    nines = 0
    x = 1 - beta
    while x < 0.1:
        x *= 10
        nines += 1
    s = f"{beta * 100:.{nines}f}"
    return f"{s}%"



# The CERN numbers of Part 0, read on their pages on 31 Dec 2026 (by hand: home.cern and cds.cern.ch
# refuse scripted fetches with a bot check, so these are not fetched by this script).
CERN_PAGES = {
    "cern.lhc.circumference": (26659, "m", "https://home.cern/science/accelerators/large-hadron-collider",
                               "Circumference 26 659 m"),
    "cern.lhc.depth": (100, "m", "https://home.cern/science/accelerators/large-hadron-collider",
                       "The accelerator sits in a tunnel 100 metres underground"),
    "cern.lhc.energy": (6.8, "TeV", "https://home.cern/science/accelerators/accelerator-complex",
                        "accelerated up to the record energy of 6.8 TeV per beam"),
    "cern.linac4": (160, "MeV", "https://home.cern/science/accelerators/linear-accelerator-4",
                    "Linac4 is 86 metres long and located 12 metres below ground."),
    "cern.source": (45, "keV", "https://accelconf.web.cern.ch/linac2018/papers/tupo127.pdf",
                    "the low-energy part of Linac4 consists of a 45 keV H- ion source"),
    "cern.psb": (2, "GeV", "https://home.cern/science/accelerators/proton-synchrotron-booster",
                 "accelerated to 2 GeV for injection into the Proton Synchrotron (PS)"),
    "cern.psb.size": (157, "m", "https://be-dep-op-psb.web.cern.ch/?p=29",
                      "four superimposed rings with a circumference of ~157m each"),
    "cern.ps": (26, "GeV", "https://home.cern/science/accelerators/proton-synchrotron",
                "With a circumference of 628 metres ... The accelerator operates at up to 26 GeV."),
    "cern.sps": (450, "GeV", "https://home.cern/science/accelerators/super-proton-synchrotron",
                 "Measuring nearly 7 kilometres in circumference ... The SPS operates at up to 450 GeV."),
    "cern.users_2025": (12639, "users", "https://repository.cern/records/skf9w-7d525",
                        "CERN Personnel Statistics 2025, table 1c, total row: USER 8,808 3,831 12,639"),
    "cern.users_2025_lt": (34, "users", "https://repository.cern/records/skf9w-7d525",
                           "CERN Personnel Statistics 2025, table 30a, row LT: 34"),
    "cern.member_states": (25, "states", "https://home.cern/about/who-we-are/our-governance/member-states",
                           "CERN is governed and primarily funded by its 25 Member States."),
    "cern.lithuania_associate": ("2018-01-08", "", "https://home.cern/news/news/cern/lithuania-becomes-associate-member-state-cern",
                                 "Today, the Republic of Lithuania became an Associate Member State of CERN."),
    "cern.exabyte_stored": (1, "EB", "https://home.cern/cern-hits-one-exabyte-stored-experimental-data-lhc/",
                            "CERN has collected and stored one exabyte of experimental data"),
    "cern.exabyte_tapes": (60000, "tapes", "https://home.cern/cern-hits-one-exabyte-stored-experimental-data-lhc/",
                           "the exabyte of LHC data that currently takes up 60 thousand tapes"),
    "cern.opendata_pb": (5, "PB", "https://opendata.cern.ch/",
                         "Explore more than five petabytes of open data from particle physics!"),
    "cern.grid_tasks": (2_000_000, "tasks a day", "https://home.cern/science/computing/grid",
                        "It runs over 2 million tasks per day"),
    "cern.grid_size": (1_400_000, "cores", "https://home.cern/science/computing/grid",
                       "WLCG combines about 1.4 million computer cores and 1.5 exabytes of storage from over 170 sites in 42 countries."),
    "cern.eos_files": (7_000_000_000, "files", "https://home.cern/science/computing/storage",
                       "EOS instances at CERN exceed seven billion files (as of June 2022)"),
    "cern.uproot": (None, "", "https://github.com/scikit-hep/uproot5",
                    "Uproot does not depend on C++ ROOT."),
    "cern.lhc_last_beam": ("2026-06-27", "", "https://cerncourier.com/a/the-lhc-completes-its-third-run/",
                           "On 27 June 2026, proton beams circulated through the LHC for the final time"),
    "video.atlas_overview": ("ATLAS-VIDEO-2021-001-001", "", "https://cds.cern.ch/record/2759181",
                             "Looping video introduction to the ATLAS Experiment, featured on ATLAS public website."),
}

def cern_part0() -> None:
    for name, (value, unit, url, q) in CERN_PAGES.items():
        PUB[name] = {"value": value, "unit": unit, "source": url, "quote": q, "opened": "2026-12-31", "checked": "by hand"}
    src = "computed"
    stages = []
    for st in STAGES:
        m = M_HMINUS_EV if st["particle"] == "H⁻ ion" else M_PROTON_EV
        given = "momentum" if "momentum_eV" in st else "kinetic"
        t = kinetic_of(st["momentum_eV"], m) if given == "momentum" else st["kinetic_eV"]
        v = speed(t, m)
        e = {k: (float(x) if isinstance(x, Decimal) else x) for k, x in st.items()}
        e.update(v)
        e["given"] = given
        e["kinetic_eV"] = float(t)
        e["beta_pct_text"] = pct_text(v["beta"])
        stages.append(e)
        put(f"cern.chain.{st['id']}.beta", v["beta"], "", f"from {st['energy_text']} ({given}), m = {m} eV", src)
        put(f"cern.chain.{st['id']}.slower_by", v["slower_by_m_s"], "m/s", "(1 − β) × c", src)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "p01_accelerators.json").write_text(json.dumps(
        {"how": "beta = sqrt(1 - 1/gamma^2), gamma = 1 + T/(m c^2); T the kinetic energy at the stage's exit "
                "(`given`: kinetic), or that of the momentum p CERN gives (`given`: momentum, the PS and the SPS): "
                "T = sqrt(p^2 c^2 + m^2 c^4) - m c^2; "
                "m the proton mass (CODATA 2018), or the H⁻ ion's for the source and Linac4",
         "c_m_s": C_M_S, "stages": stages,
         "sources": {"energies": "https://home.cern/science/accelerators/accelerator-complex",
                     "linac4": "https://home.cern/science/accelerators/linear-accelerator-4",
                     "psb": "https://home.cern/science/accelerators/proton-synchrotron-booster",
                     "ps": "https://home.cern/science/accelerators/proton-synchrotron",
                     "sps": "https://home.cern/science/accelerators/super-proton-synchrotron",
                     "lhc": "https://home.cern/science/accelerators/large-hadron-collider"}},
        indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")

    # The layers of a general-purpose detector (CMS's order, inside out) and what each
    # particle leaves in each: "track" a line of hits, "stops" all its energy, "trace" a little.
    layers = [
        {"id": "tracker", "name": "Tracker", "measures": "the path of a charged particle; its bend gives the momentum"},
        {"id": "ecal", "name": "Electromagnetic calorimeter", "short": "ECAL", "measures": "the energy of electrons and photons"},
        {"id": "hcal", "name": "Hadron calorimeter", "short": "HCAL", "measures": "the energy of hadrons"},
        {"id": "magnet", "name": "Solenoid magnet", "measures": "nothing: it bends the paths of charged particles"},
        {"id": "muon", "name": "Muon chambers", "measures": "the path of a muon, the one charged particle that gets this far"},
    ]
    particles = [
        {"id": "electron", "name": "electron", "symbol": "e⁻", "charge": -1,
         "records": {"tracker": "track", "ecal": "stops"}},
        {"id": "photon", "name": "photon", "symbol": "γ", "charge": 0,
         "records": {"ecal": "stops"}},
        {"id": "muon", "name": "muon", "symbol": "μ⁻", "charge": -1,
         "records": {"tracker": "track", "ecal": "trace", "hcal": "trace", "muon": "track"}},
        {"id": "charged_hadron", "name": "charged hadron", "example": "a pion, π⁺", "symbol": "π⁺", "charge": 1,
         "records": {"tracker": "track", "ecal": "trace", "hcal": "stops"}},
        {"id": "neutral_hadron", "name": "neutral hadron", "example": "a neutron, n", "symbol": "n", "charge": 0,
         "records": {"ecal": "trace", "hcal": "stops"}},
        {"id": "neutrino", "name": "neutrino", "symbol": "ν", "charge": 0,
         "records": {}, "seen_as": "missing momentum: what the other particles do not balance"},
    ]
    (OUT / "p01_detector.json").write_text(json.dumps(
        {"source": "https://cms.cern/detector/identifying-tracks", "order": "inside out, as CMS",
         "kinds": {"track": "a line of hits", "stops": "all its energy, stopped", "trace": "a little energy, passes"},
         "layers": layers, "particles": particles},
        indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")

    # One line of record 328, verbatim, with the checksums the record's own rule gives.
    p = get("atlas-higgs-328")
    with gzip.open(p, "rb") as f:
        f.readline()
        b = f.readline()
    text = b.rstrip(b"\n").decode("ascii")
    assert b.endswith(b"\n") and not b.endswith(b"\r\n")
    def digests(bb: bytes) -> dict:
        return {"bytes": len(bb), "adler32": f"{zlib.adler32(bb):08x}", "sha256": hashlib.sha256(bb).hexdigest(),
                "sum": sum(bb), "sum_last_byte": sum(bb) % 256}
    d0 = digests(b)
    at = text.index(",138.47,") + 1
    flip = text[:at] + "138.48" + text[at + 6:]
    d1 = digests(flip.encode("ascii") + b"\n")
    diff = sum(1 for x, y in zip(d0["sha256"], d1["sha256"]) if x != y)
    put("cern328.line2", {"text": text, **d0}, "", "line 2 of the .csv (EventId 100000) and its line end", "atlas-higgs-328")
    put("cern328.line2_flip", {"label": "138.47 → 138.48", **d1, "sha256_hex_digits_changed": diff}, "",
        "the same line, one byte changed", "atlas-higgs-328")
    (OUT / "p01_record328.json").write_text(json.dumps(
        {"source": SOURCES["atlas-higgs-328"]["url"], "fetched": OPENED, "record": "https://opendata.cern.ch/record/328",
         "file_sha256": SOURCES["atlas-higgs-328"]["sha256"], "file_adler32": SOURCES["atlas-higgs-328"]["adler32"],
         "file_bytes": p.stat().st_size,
         "rule": "the line end 0A is a cell and is in every checksum",
         "line2": {"text": text, "line_end_hex": "0A", "line_number": 2, **d0,
                   "presets": [{"label": "138.47 → 138.48", "from": "138.47", "to": "138.48",
                                "first_char": at + 1, "last_char": at + 6, **d1,
                                "sha256_hex_digits_changed": diff}]}},
        indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")

def mariner4() -> None:
    """Mariner 4's first picture as numbers, and the 1965 key (MarinerKey).

    The camera's own numbers (6 bits, 200 x 200) are kept by NASA's NSSDCA for archive, not
    distribution; so the numbers here are read from NASA's scan PIA14032: the picture inside its
    frame, cut into n x n cells (8 x 8 and 4 x 4 of the camera's 200 x 200 for n = 25, 50), each
    cell's mean grey written on 0 to 63 (6 bits), dark high, as the key of 1965 counts (50-45 DARK,
    25-20 LIGHT). The key's six colours: the darkest tenth of the crayon in each swatch of the scan.
    Pillow is imported here only: the rest of the script needs the standard library alone.
    """
    from PIL import Image
    img = Image.open(get("nasa-pia14032")).convert("L")
    box = (92, 62, 1100, 1244)          # inside the frame: the white border and the caption strip cut off
    pic = img.crop(box)
    grids = {}
    for n in (25, 50):
        g = pic.resize((n, n), Image.Resampling.BOX)
        vals = [[int(Decimal(63 * (255 - g.getpixel((x, y))) / 255).quantize(Decimal(1), rounding=ROUND_HALF_UP))
                 for x in range(n)] for y in range(n)]
        grids[str(n)] = vals
    flat = [v for row in grids["25"] for v in row]
    key = Image.open(get("nasa-pia14033-key")).convert("RGB")
    swatches = [(95, 150), (190, 250), (275, 340), (370, 435), (470, 540), (560, 625)]   # rows of the six swatches
    labels = ["50–45", "45–40", "40–35", "35–30", "30–25", "25–20"]
    colours = []
    for (y0, y1), lab in zip(swatches, labels):
        px = sorted((key.getpixel((x, y)) for x in range(22, 92, 2) for y in range(y0, y1, 2)), key=sum)
        q = px[: len(px) // 10]
        colours.append({"dn_1965": lab, "hex": "#%02x%02x%02x" % tuple(sum(p[i] for p in q) // len(q) for i in range(3))})
    lo, hi = min(flat), max(flat)
    put("mariner4.grid25_range", [lo, hi], "", "least and greatest of the 625 numbers, 0-63 dark high", "nasa-pia14032")
    put("mariner4.key_colours", [c["hex"] for c in colours], "", "darkest tenth of each swatch, dark to light", "nasa-pia14033-key")
    (OUT / "p01_mariner4.json").write_text(json.dumps(
        {"source": SOURCES["nasa-pia14032"]["url"], "credit": "NASA/JPL-Caltech/Dan Goods",
         "photojournal": "https://science.nasa.gov/photojournal/first-tv-image-of-mars/",
         "key_source": SOURCES["nasa-pia14033-key"]["url"], "date": "1965-07-15",
         "how": "PIA14032 cropped to the picture inside its frame (box " + str(list(box)) + "), resized to n x n by the mean "
                "of each cell, each mean grey g written as round(63 (255 - g) / 255): 0 to 63, dark high as on the 1965 key",
         "camera": {"lines": 200, "samples": 200, "bits": 6, "levels": 64},
         "grids": grids, "range_25": [lo, hi],
         "key_1965": {"unit": "DN", "dark_first": True, "edge_of_frame": "#000000", "bands": colours}},
        indent=None, sort_keys=True, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# 5. The State Data Agency's table and Open-Meteo
# --------------------------------------------------------------------------
def sda_and_openmeteo(v: dict) -> None:
    src = "sda-s2r003"
    p = get(src)
    raw = p.read_bytes()
    d = json.loads(raw.decode("utf-8"))
    dims = d["structure"]["dimensions"]["observation"]
    towns = [x["name"] for x in dims[0]["values"]]
    per = [x["id"] for x in dims[1]["values"]]
    years = [x["id"] for x in dims[3]["values"]]
    obs = d["dataSets"][0]["observations"]
    table = {}
    for key, val in obs.items():
        a, b, _, y = (int(x) for x in key.split(":"))
        table[(towns[a], per[b], int(years[y]))] = val[0]
    put("sda.indicator_name", d["structure"]["name"], "", "structure.name", src)
    put("sda.towns", sorted(towns), "", "the 8 towns", src)
    put("sda.periods", per, "", "July, January, year", src)
    put("sda.years", sorted(int(y) for y in years), "", "the years", src)
    put("sda.values", len(obs), "values", "observations", src)
    put("sda.values_expected", len(towns) * len(per) * len(years), "values", "towns × periods × years", src)
    put("sda.last_update", d["structure"]["attributes"]["dataSet"][0]["values"][0]["id"], "", "DS_LAST_UPDATE", src)
    put("sda.decimals", d["structure"]["attributes"]["observation"][0]["values"][0]["id"], "", "OBS_DECIMALS", src)
    put("sda.unit", dims[2]["values"][0]["name"], "", "MATVNT", src)
    put("sda.json_bytes", len(raw), "bytes", "length of the REST answer cached on 17 Dec 2026 (its header carries a generation time)", src)
    put("sda.json_bytes_above_7F", sum(1 for x in raw if x > 0x7F), "bytes", "bytes above 7F in that answer", src)
    put("sda.vilnius_july_2018_2023", [table[("Vilnius", "liepa", y)] for y in range(2018, 2024)], "°C", "Vilnius, July, 2018-2023", src)
    put("sda.vilnius_2008", {"july": table[("Vilnius", "liepa", 2008)], "january": table[("Vilnius", "sausis", 2008)]}, "°C", "Vilnius 2008", src)

    # NOAA against the table, 30 Julys
    rows = []
    diffs = {}
    for y, j in sorted(v["julys"].items()):
        sda = table[("Vilnius", "liepa", y)]
        noaa = j["noaa_mean_exact"]
        diff = Fraction(str(sda)) - noaa
        diffs[y] = diff
        rows.append({"year": y, "rows": j["rows"], "tavg_days": j["tavg_days"], "tavg_flagged": j["tavg_flagged"],
                     "tavg_sum": j["tavg_sum"], "noaa_mean_2dp": rnd(noaa, 2), "noaa_mean_1dp": rnd(noaa, 1), "sda_july": sda,
                     "sda_minus_noaa_2dp": rnd(diff, 2), "first5_tavg": " + ".join(str(x) for x in j["first5"]),
                     "first5_sum": sum(j["first5"]), "line_1_july": j["line_1_july"], "attributes": " ".join(j["attributes"])})
    src2 = "ghcn-vilnius + sda-s2r003"
    put("seminar.julys_all_31_tavg", all(r["tavg_days"] == 31 for r in rows), "", "every July has 31 TAVG", src2)
    put("seminar.julys_flagged", sum(r["tavg_flagged"] for r in rows), "values", "TAVG with a quality flag in the 30 Julys", src2)
    put("seminar.julys", {str(r["year"]): r for r in rows if r["year"] in (2008, 2021, 2023)}, "", "the three Julys of the folded solution", src2)
    others = {y: dd for y, dd in diffs.items() if y != 2008}
    worst = max(others, key=lambda y: abs(others[y]))
    put("seminar.max_abs_diff_without_2008", {"degC": rnd(abs(others[worst]), 2), "year": worst}, "°C", "largest |SDA − NOAA| over 29 Julys", src2)
    put("seminar.diff_2008", rnd(diffs[2008], 2), "°C", "SDA − NOAA, July 2008", src2)
    put("seminar.diff_2008_slide", rnd(abs(diffs[2008]), 1), "°C", "|SDA − NOAA|, July 2008, one decimal", src2)
    put("seminar.diff_counts", {"le_0.31": sum(1 for dd in diffs.values() if abs(dd) <= Fraction(31, 100)),
                                "between_0.1_and_0.3": sum(1 for dd in others.values() if Fraction(1, 10) <= abs(dd) <= Fraction(3, 10))},
        "Julys", "how many Julys differ by at most 0.31 °C; how many of the 29 by 0.1 to 0.3 °C", src2)
    jan = [x for x in v["jan2008"]]
    put("seminar.noaa_january_2008", {"tavg_days": sum(1 for x in jan if x is not None),
                                      "mean_degC": rnd(Fraction(sum(x for x in jan if x is not None), 10 * sum(1 for x in jan if x is not None)), 2)},
        "°C", "NOAA TAVG, January 2008, mean ÷ 10", "ghcn-vilnius")
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "p01_julys_tavg.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    src = "open-meteo-2008"
    o = json.loads(get(src).read_text(encoding="utf-8"))
    t, tm = o["daily"]["time"], o["daily"]["temperature_2m_mean"]
    jul = [Fraction(str(x)) for d_, x in zip(t, tm) if d_.startswith("2008-07-")]
    jan = [Fraction(str(x)) for d_, x in zip(t, tm) if d_.startswith("2008-01-")]
    put("openmeteo.grid_point", {"latitude": o["latitude"], "longitude": o["longitude"], "elevation": o["elevation"], "timezone": o["timezone"]},
        "", "the grid point the API answered for 54.6331, 25.1", src)
    put("openmeteo.july2008_mean", rnd(sum(jul) / len(jul), 2), "°C", f"mean of {len(jul)} daily temperature_2m_mean", src)
    put("openmeteo.january2008_mean", rnd(sum(jan) / len(jan), 2), "°C", f"mean of {len(jan)} daily temperature_2m_mean", src)


# --------------------------------------------------------------------------
# 6. Published numbers and rules (each quote searched for in the page)
# --------------------------------------------------------------------------
def published() -> None:
    rd = (CACHE / SOURCES["ghcn-readme"]["file"])
    get("ghcn-readme")
    rt = re.sub(r"\s+", " ", rd.read_text(encoding="ascii"))
    u = SOURCES["ghcn-readme"]["url"]
    for name, q in (
        ("readme.version", "Version 3.35"),
        ("readme.tmax_unit", "TMAX = Maximum temperature (tenths of degrees C)"),
        ("readme.tavg_unit", "TAVG = Average daily temperature (tenths of degrees C)"),
        ("readme.missing_dly", "VALUE1 is the value on the first day of the month (missing = -9999)."),
        ("readme.qflag_blank", "Blank = did not fail any quality assurance check"),
        ("readme.qflag_D", "D = failed duplicate check"),
        ("readme.qflag_I", "I = failed internal consistency check"),
        ("readme.qflag_N", "N = failed naught check"),
        ("readme.qflag_X", "X = failed bounds check"),
        ("readme.mflag_H", "H = for TMAX/TMIN/TAVG represents highest or lowest hourly temperature (TMAX or TMIN) or the average of hourly values (TAVG)"),
        ("readme.sflag_E", "E = European Climate Assessment and Dataset (Klein Tank et al., 2002)"),
        ("readme.sflag_r", "r = All-Russian Research Institute of Hydrometeorological Information-World Data Center"),
        ("readme.sflag_S", "S = Global Summary of the Day (NCDC DSI-9618)"),
        ("readme.citation_doi", "NOAA National Climatic Data Center. http://doi.org/10.7289/V5D21VHZ [access date]."),
    ):
        quote(name, None, "", "", q, text=rt, url=u)
    t = pdf_text(get("ghcn-doc-pdf"))
    u = SOURCES["ghcn-doc-pdf"]["url"]
    if t is None:
        UNVERIFIED["pdf.flag_order"] = "mutool missing"
    else:
        quote("pdf.flag_order", None, "", "", "Observation(s) | Measurement Flag | Quality Flag | Source Flag | Time of Observation", text=t, url=u)
        quote("pdf.tmax_unit", None, "", "", "TMAX = Maximum temperature (Fahrenheit or Celsius as per user preference", text=t, url=u)
    quote("ncei.cite_as", "Menne et al. (2012), doi:10.7289/V5D21VHZ", "", "ncei-C00861",
          "NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date].")
    quote("ncei.downloads_free", None, "", "ncei-C00861", "In most cases, electronic downloads of the data are free.")
    quote("ncei.use_liability", None, "", "ncei-C00861", "Use liability: NOAA and NCEI cannot provide any warranty as to the accuracy, reliability, or completeness of furnished data.")
    quote("ncei.distribution_liability", None, "", "ncei-C00861", "Distribution liability: NOAA and NCEI make no warranty, expressed or implied, regarding these data")
    nt = page_text("ncei-C00861")
    put("ncei.mentions_creative_commons", bool(nt and re.search(r"Creative Commons|CC0|CC BY|CC-BY", nt)), "", "any Creative Commons wording in NCEI's record of the data set", "ncei-C00861")
    quote("ghcn.version_today", "3.35-upd-2026121518", "", "ghcn-version", "The current version of GHCN Daily is 3.35-upd-2026121518")

    quote("feynman.sentence", "Caltech commencement address, 1974", "", "feynman",
          "The first principle is that you must not fool yourself—and you are the easiest person to fool.")
    quote("feynman.year", 1974, "", "feynman", "Caltech’s 1974 commencement address.")
    quote("atlas.mass", "126.0 ± 0.4 (stat) ± 0.4 (sys)", "GeV", "arxiv-atlas", "126.0 +/- 0.4(stat) +/- 0.4(sys) GeV")
    quote("atlas.journal", "Phys. Lett. B 716 (2012) 1-29", "", "arxiv-atlas", "Phys.Lett. B716 (2012) 1-29")
    quote("cms.mass", "125.3 ± 0.4 (stat.) ± 0.5 (syst.)", "GeV", "arxiv-cms", "125.3 +/- 0.4 (stat.) +/- 0.5 (syst.) GeV")
    quote("cms.journal", "Phys. Lett. B 716 (2012) 30", "", "arxiv-cms", "Phys. Lett. B 716 (2012) 30")
    for exp in ("atlas", "cms"):
        pg = f"inspire-{exp}"
        p = CACHE / PAGES[pg][0]
        if not p.exists():
            page_text(pg)
        h = json.loads(p.read_text(encoding="utf-8"))["hits"]["hits"][0]["metadata"]
        PUB[f"{exp}.author_count"] = {"value": h["author_count"], "unit": "authors", "source": PAGES[pg][1],
                                      "quote": f"\"author_count\": {h['author_count']}", "opened": OPENED,
                                      "pages": f"{h['publication_info'][0]['page_start']}-{h['publication_info'][0]['page_end']}"}
    # The two parts of each uncertainty, as printed, and the range each spans (no combination)
    masses = {}
    for exp, stat, syst in (("atlas", "stat", "sys"), ("cms", "stat.", "syst.")):
        m = re.fullmatch(rf"([\d.]+) \+/- ([\d.]+) ?\({re.escape(stat)}\) \+/- ([\d.]+) ?\({re.escape(syst)}\) GeV", PUB[f"{exp}.mass"]["quote"])
        mass, *parts = (Decimal(x) for x in m.groups())
        masses[exp] = mass
        put(f"higgs.{exp}", {"mass": float(mass)} | {k: {"each_way": float(d), "low": float(mass - d), "high": float(mass + d)}
                                                    for k, d in zip(("stat", "syst"), parts)},
            "GeV", "the mass of the paper; each part of its uncertainty taken from it and added to it", f"arxiv-{exp}")
    put("higgs.marks_apart", float(masses["atlas"] - masses["cms"]), "GeV", "126.0 − 125.3", "arxiv-atlas, arxiv-cms")
    quote("higgs.combined_2015", "125.09 ± 0.21 (stat.) ± 0.11 (syst.)", "GeV", "arxiv-higgs-2015",
          r"125.09\pm0.21\,\mathrm{(stat.)}\pm0.11\,\mathrm{(syst.)}~\mathrm{GeV}")
    if "higgs.combined_2015" in PUB:
        PUB["higgs.combined_2015"]["opened"] = "2026-12-22"
    quote("atlas.arxiv_submitted", "July 2012", "", "arxiv-atlas", "Submitted on 31 Jul 2012")
    quote("cms.arxiv_submitted", "July 2012", "", "arxiv-cms", "Submitted on 31 Jul 2012")
    quote("mariner4.flyby", "14-15 July 1965", "", "nssdc-mariner4", "the spacecraft flew by Mars on July 14 and 15, 1965")
    quote("mariner4.pictures", "21 pictures and 21 lines of a 22nd", "", "nssdc-mariner4", "21 pictures plus 21 lines of a 22nd picture were taken")
    quote("mariner4.bit_rate", "8 1/3", "bits per second", "nssdc-mariner4", "at 8 1/3 or 33 1/3 bps")
    quote("mariner4.picture_format", "200 × 200, 6 bits, 240 000 bits", "", "nssdc-mariner4-tv",
          "data were stored at 240,000 bits per picture (each picture was 200 lines by 200 pixels, 6 bits per pixel)")
    quote("mariner4.shades", 64, "shades", "nssdc-mariner4-tv", "using 64 shades")
    put("mariner4.values_per_picture", 200 * 200, "values", "200 × 200", "nssdc-mariner4-tv")
    put("mariner4.bits_per_picture", 200 * 200 * 6, "bits", "40 000 × 6", "nssdc-mariner4-tv")
    put("mariner4.shades_from_bits", 2 ** 6, "shades", "2^6", "computed")
    put("mariner4.hours_per_picture", rnd(Fraction(240000) / Fraction(25, 3) / 3600, 2), "h", "240 000 ÷ 8⅓ ÷ 3600", "nssdc-mariner4")
    quote("ascii.year", 1963, "", "wikipedia-ascii", "The first edition of the standard was published in 1963")
    quote("ascii.lowercase_later", 1967, "", "wikipedia-ascii", "It later underwent a major revision in 1967")
    quote("openmeteo.licence", "CC BY 4.0", "", "open-meteo-licence", "API data are offered under Attribution 4.0 International (CC BY 4.0)")


# --------------------------------------------------------------------------
def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    v = vilnius()
    # January 2008 TAVG for the seminar's 2008 comparison
    data = list(csv.reader(io.StringIO((CACHE / SOURCES["ghcn-vilnius"]["file"]).read_text(encoding="ascii"))))
    hi = data[0].index("TAVG")
    v["jan2008"] = [int(r[hi]) if r[hi] else None for r in data[1:] if r[1].startswith("2008-01-")]
    bits_and_text()
    stations()
    record328()
    cern_part0()
    mariner4()
    sda_and_openmeteo(v)
    published()

    OUT.mkdir(parents=True, exist_ok=True)
    datasets = {k: {kk: vv for kk, vv in s.items() if kk != "file"} | {"cache_file": s["file"], "fetched": OPENED}
                for k, s in SOURCES.items()}
    for k, s in SOURCES.items():
        datasets[k]["bytes"] = (CACHE / s["file"]).stat().st_size if s.get("sha256") else None
    datasets["ghcn-vilnius"]["rows"] = v["rows"]
    datasets["atlas-higgs-328"]["rows"] = NUM["cern328.rows"]["value"]
    datasets["ghcnd-stations"]["rows"] = NUM["stations.lines"]["value"]
    datasets["sda-s2r003"]["rows"] = NUM["sda.values"]["value"]
    datasets["sda-s2r003"]["bytes"] = NUM["sda.json_bytes"]["value"]
    datasets["open-meteo-2008"]["rows"] = 366
    doc = {"week": "P1", "deck": "01-information-and-data",
           "script": "figures/src/data2027/p1_01_information_and_data.py",
           "opened": OPENED, "datasets": datasets, "numbers": NUM, "published": PUB, "unverified": UNVERIFIED}
    (OUT / "p1.json").write_text(json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")

    july = {"source": SOURCES["ghcn-vilnius"]["url"], "fetched": OPENED, "sha256": SOURCES["ghcn-vilnius"]["sha256"],
            "unit": "tenths of °C", "column": "TMAX", "sum": v["S"], "days_measured": v["n"], "days": v["N"],
            "label": "July 2025", "month": "July", "year": 2025,
            "entries": [{"day": d["day"], "tmax": d["tmax"], "tmax_attributes": d["tmax_attributes"],
                         "tavg": d["tavg"], "tavg_attributes": d["tavg_attributes"]} for d in v["days"]]}
    (OUT / "p01_july2025.json").write_text(json.dumps(july, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    # The 1915 line as the demo changes it: "204 -> 205" is its button; "204 -> 240" is a
    # check of the component only (the swap is derived in The Command Line, not here).
    def changed(to: str) -> dict:
        t = v["l1915"]["text"]
        at = t.index('"  204"') + 3                      # 0-based place of the 2 of 204
        c = NUM[f"vilnius.checksum.204_to_{to}"]["value"]
        return {"label": f"204 \u2192 {to}", "from": "204", "to": to, "first_char": at + 1, "last_char": at + 3,
                "sum_with_line_end": c["sum"], "sum_hex_bytes": c["sum_hex_bytes"],
                "checksum_last_byte": c["last_byte"], "checksum_last_byte_hex": c["last_byte_hex"]}
    lines = {"source": SOURCES["ghcn-vilnius"]["url"], "fetched": OPENED, "sha256": SOURCES["ghcn-vilnius"]["sha256"],
             "rule": "the line end 0A is a cell and is in the sum",
             "1915-07-31": {**v["l1915"], "presets": [changed("205")], "checks": [changed("240")]},
             "2025-07-02": v["l2025"]}
    (OUT / "p01_lines.json").write_text(json.dumps(lines, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    cp = {}
    for b in range(0x80, 0x100):
        try:
            ch = bytes([b]).decode("cp1257")
            cp[f"{b:02X}"] = {"char": ch, "codepoint": f"U+{ord(ch):04X}"}
        except UnicodeDecodeError:
            cp[f"{b:02X}"] = None
    # The words the demo offers: each as UTF-8 bytes, and those bytes read by the other table.
    def word(t: str) -> dict:
        b = t.encode("utf-8")
        r = b.decode("cp1257")
        return {"text": t, "chars": len(t), "bytes": len(b), "utf8_hex": hexs(b),
                "codepoints": [f"U+{ord(c):04X}" for c in t],
                "read_cp1257": r, "read_cp1257_codepoints": [f"U+{ord(c):04X}" for c in r]}
    (OUT / "p01_cp1257.json").write_text(json.dumps({"codec": "Python cp1257", "name": "Windows-1257", "upper_half": cp,
                                                     "words": [word(t) for t in ("Vilnius", "Šiauliai", "°C")]},
                                                    indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    # The months of the two flagged maxima (TwoAnswers, view "flags").
    keep = ("id", "label", "month", "year", "days", "entries", "flagged", "blank_days", "with_flagged", "without_flagged")
    (OUT / "p01_flagged_months.json").write_text(json.dumps(
        {"source": SOURCES["ghcn-vilnius"]["url"], "fetched": OPENED, "sha256": SOURCES["ghcn-vilnius"]["sha256"],
         "unit": "tenths of °C", "column": "TMAX", "quality_flag": "the second place of TMAX_ATTRIBUTES",
         "months": [{k: m[k] for k in keep} for m in v["flagged_months"]]},
        indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    # The patterns of 1 to 16 bits, and the counts they are asked to number (Doublings).
    max_bits = 16
    patterns = [2 ** k for k in range(1, max_bits + 1)]
    n = lambda key: NUM[key]["value"]
    assert patterns[:5] == n("bits.powers_1_to_5") and patterns[7:] == n("bits.powers_8_to_16")
    targets = []
    for tid, label, one, key in (("days", "days", "day", "bits.needed_31"), ("rows", "rows", "row", "bits.needed_51041")):
        need = n(key)
        assert patterns[need["bits"] - 1] == need["enough"] and patterns[need["bits"] - 2] == need["too_few"] < need["count"] <= need["enough"]
        targets.append({"id": tid, "label": label, "one": one, "count": need["count"], "bits": need["bits"],
                        "too_few": need["too_few"], "enough": need["enough"], "unused": need["enough"] - need["count"]})
    assert targets[0]["count"] == n("vilnius.july2025.rows") and targets[1]["count"] == n("vilnius.rows") <= patterns[-1]
    assert targets[1]["unused"] == n("vilnius.bits_unused_16")
    (OUT / "p01_bits.json").write_text(json.dumps({"how": "2^k for k = 1 to 16; the fewest bits whose patterns reach each count",
                                                   "max_bits": max_bits, "patterns": patterns, "targets": targets},
                                                  indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    # ASCII: the names of the codes that draw nothing (0-31, the space, 127).
    names = {str(i): n for i, n in enumerate(curses.ascii.controlnames)} | {"127": "DEL"}
    (OUT / "p01_ascii.json").write_text(json.dumps({"source": "Python curses.ascii.controlnames, and DEL for 127", "names": names},
                                                   indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"P1: {len(NUM)} computed, {len(PUB)} published, {len(UNVERIFIED)} unverified -> {OUT.relative_to(REPO)}")
    for k, r in UNVERIFIED.items():
        print(f"  UNVERIFIED {k}: {r}")


if __name__ == "__main__":
    sys.exit(main())
