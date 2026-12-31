#!/usr/bin/env python3
"""Every number of week P13, "From a Laptop to the Grid"
(brief docs/superpowers/specs/2027-briefs/P13-13-from-a-laptop-to-the-grid.md).

Run with the canonical environment, from anywhere:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py
    flock /tmp/slidev-stage-shots.lock ~/micromamba/envs/figures/bin/python -I \
        figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py --measure

A plain run reads every source, checks its SHA-256 and writes the numbers. It
reads p13_overhead.json (the times) and never writes it. `--measure` times the
sum of the column PT on this machine (each time the smallest of five runs) and
writes p13_overhead.json, then does the plain run. It waits for a quiet
machine and repeats a round during which other programs used more than one
core, so the file says how busy the machine was. `--ping` (with `--measure`)
also pings cern.ch; without it the recorded ping lines stay. `--measure-read`
times only the read and the sum of the CSV (JobToData) and writes p13_read.json. Run it once on the
lecturer's laptop before the lecture; the committed file holds the times of the
machine named inside it.

Reads
  * lectures/workbook/docs/data/D0_KPi.csv: the four filled columns of the LHCb
    masterclass file of CERN Open Data record 401 (MasterclassData.root),
    written by lectures/workbook/docs/data/root_to_csv.py. SHA-256 checked.
  * the cached pages and papers of the sources in SOURCES, under
    ~/claude_sessions/data-cache/course2027/p13/web/ (fetched on 17 Dec 2026;
    a PDF is quoted from its text, made with pdftotext; both checksums kept).
  * the thirteen NYC TLC Parquet files of the seminar (sizes, rows, checksums).

Writes (lectures/content/data2027/)
  p13.json               name -> {value, unit, how[, brief, agrees, source, quote]}
  p13_d0_trigger.json    TriggerCut: per cut the rows kept and the rows in the
                         window and in each sideband; the mass histogram of
                         the rows each cut keeps; the PT histogram up to
                         15 000 MeV/c
  p13_trigger_rates.json RateFunnel: the stages of ATLAS, CMS and LHCb, each
                         number with its source and quoted line
  p13_pt.json            the PT histograms of the figures (bins of 250 MeV/c)
  p13_overhead.json      only with --measure: ProcessOverhead, the times of the
                         slides on the sum of PT
  p13_amdahl.json        AmdahlLaw's "measured" and the two slides before it:
                         f from the times on one and two processes, the times
                         predicted and measured on four and eight; the two
                         chips marked on the plot
  p13_cards.json         PairSum: the 32 numbers of the room's cards
  p13_route.json         PacketRoute: the route Vilnius - CERN (the routers on
                         it are a drawing, not a count), the two files, the
                         stops of the two sliders
  p13_read.json          only with --measure-read: the time to read D0_KPi.csv
                         and sum PT on this machine (JobToData's rate)
  p13_jobs.json          JobToData: the round trip, the job script, the rate,
                         the sizes and the stops of its controls
  p13_memory.json        MemoryScale: the levels of p02_memory.json with this
                         week's measured round trip to CERN as the row apart
and docs/research/2027/P13-numbers.md (every number, the sources, what
differs from the brief).

Deterministic apart from --measure: no clock, no randomness, no network
unless a cache file is missing.
"""
import csv
import hashlib
import html
import json
import math
import os
import platform
import re
import statistics
import subprocess
import sys
import time
import urllib.request
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from multiprocessing import Pool, get_start_method
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
CSV = REPO / "lectures/workbook/docs/data/D0_KPi.csv"
OUT = REPO / "lectures/content/data2027"
DOC = REPO / "docs/research/2027/P13-numbers.md"
CACHE = Path.home() / "claude_sessions/data-cache/course2027/p13"
WEB = CACHE / "web"
UA = "course-data-script/1.0 (python urllib)"
OPENED = "17 December 2026"

CSV_SHA = "25c3c97299ea844f27308fde20a00ecaa87580868f3c767d7ade5621c1505136"
CSV_BYTES = 3926142

# P11's window and sidebands (decided in the P13 brief, section 7)
WINDOW = (1841.0, 1889.0)
SB_LO = (1816.0, 1836.0)
SB_HI = (1894.0, 1914.0)
SCALE = 48 / 40
MASS_LO, MASS_HI, MASS_BW = 1816.0, 1914.0, 2.0

# key: (address, cached file the quote is read from, its sha256, bytes,
#       [original file, its sha256] for a PDF read as text)
SOURCES = {
    "grid": ("https://home.cern/science/computing/grid/", "grid.html",
             "1954114a680af091bd0b82a32af00bd3e833899ce72db938ee9d9ec27b58ce7e", 302801, None),
    "datacentre": ("https://home.cern/science/computing/data-centre/", "dc.html",
                   "85ca053aea8955c6223b7e9fa7ca34b7fa879fccb256c9e3b4412ad9f13cda32", 304717, None),
    "tiers": ("https://wlcg-public.web.cern.ch/tiers/", "tiers.html",
              "1f7bdf7e58b6f9d91a1fd02c171783898472acc4224dc35224450c98884ffc93", 280392, None),
    "wlcg_public": ("https://wlcg-public.web.cern.ch/", "wlcgpub.html",
                    "6ee5484e7e8404c148ae6ecb122681d3737fed3990d8cbbe8e7312221ca6afd6", 297945, None),
    "birth_web": ("https://home.cern/science/computing/the-birth-of-the-web/", "birthweb.html",
                  "2403c7d3a54de17583b634e212818d4cae4e1183fef56ccc6e5e8cda17ee7605", 301249, None),
    "short_history": ("https://home.cern/science/computing/the-birth-of-the-web/short-history-web/",
                      "sh.html", "8eefeb6a063df54868c0bb3117a64a78dd6247d00a404791a181e9a6facf5490",
                      315024, None),
    "vague": ("https://www.w3.org/community/webhistory/2012/10/30/vague-but-exciting/", "w3vague.html",
              "14a0b24347abb3bc05601d2fbd8faf33e9853767708f8c91f0dfa0f4a76b5994", 40638, None),
    "atlas_trigger": ("https://arxiv.org/abs/2401.06630 (ATLAS, \"The ATLAS trigger system for LHC Run 3 "
                      "and trigger performance in 2022\", JINST 19 (2024) P06029)", "atlas2401.txt",
                      "2c1653860b9de3c2fa46d998a2011902cdb4b60b421ebab478fa5d1299e6ed9c", 577226,
                      ("atlas2401.pdf", "90dde3c300be692d9abde1216845a8fff8029d7e8848abfb6d07bc02a8bc3072")),
    "cms_run3": ("https://arxiv.org/abs/2309.05466 (CMS, \"Development of the CMS detector for the CERN "
                 "LHC Run 3\", CERN-EP-2023-136)", "cms2309.txt",
                 "dc866c07fc4df80b77635104a4698b0ab0adaff66828cbff560c8210fa609e58", 915279,
                 ("cms2309.pdf", "36ee769f271dab34bfe9cdce1cd35c28bbb20b831b7ab3e41f3fb668acecd308")),
    "cms_ep": ("https://ep-news.web.cern.ch/cms-trigger-system-run-3/", "cmsep.html",
               "4b032c475391c1be94796c58376f2c1c2c5e62b45f58fd896d14cf4c83bd5bb6", 306926, None),
    "allen": ("https://doi.org/10.1007/s41781-020-00039-7 (LHCb, \"Allen: A high level trigger on GPUs "
              "for LHCb\", Comput. Softw. Big Sci. 4 (2020) 7; arXiv:1912.09161)", "allen.txt",
              "b8824753aeadff464dd704055df4e983fb68c8c70fe43844522c77f2ebba0a7f", 70429,
              ("allen.pdf", "f78d11f71e2202a836ff935b8eb98d3c91a27c780d14ee6d3909111f065f5aee")),
    "lhcb_2025": ("https://arxiv.org/abs/2502.09557 (LHCb, \"An Automated Bandwidth Division for the "
                  "LHCb Upgrade Trigger\", 2025)", "lhcb2502.txt",
                  "2ae50df2fc8d87967664439ba527f417b60b4074bf9282868197e646848392e3", 41399,
                  ("lhcb2502.pdf", "12eaa9fec40c7fd287089d669a2bfdb01b3b1efc134af61f00c996470eff8378")),
    "lhcb_2011": ("https://arxiv.org/abs/1211.3055 (LHCb, \"The LHCb Trigger and its Performance in "
                  "2011\", JINST 8 (2013) P04022)", "lhcb1211.txt",
                  "fe4e2fe1d7f9745c0968820297dedcfb51880d15dfc487d57b2bd5c8a3fd37be", 80045,
                  ("lhcb1211.pdf", "028e06c6221148fb4e2bf6c609b6e478ff08fd27581429590858a91550f22c70")),
    "masterclass": ("http://web.archive.org/web/20251213162103/http://opendata.cern.ch/docs/lhcb-masterclass "
                    "(opendata.cern.ch answered 504 on 17 Dec 2026)", "mc_wb.html",
                    "ebbb28fd098adc05d8d8f8118b62fe87344d016c5c6e54ea0df4df24e21d469a", 30258, None),
    "record401": ("http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401",
                  "r401_wb.html", "3d365e01a312cc2f06b930d9469820fb4e7d3f63d26819e56a330ffaf1518ff5",
                  20102, None),
    "pos224": ("https://pos.sissa.it/224/228/pdf (B. Couturier for LHCb, \"LHCb in the International "
               "Particle Physics Masterclasses\", PoS(FFP14)228)", "pos224.txt",
               "afd44a975548ef2c12036627a0650e0618fea3e24208c525959843b046698442", 16697,
               ("pos224.pdf", "3150b628b1d29adf9cf358d0abbe9affb230fd0a8ff269367cb4b6c33dde73eb")),
    "pdg_d0": ("https://pdglive.lbl.gov/DataBlock.action?node=S032M (PDG 2026, D0 mass)", "pdgd0.html",
               "5312a7bb980015ab0d6b3fcc5fc849a888497f068144205691a18f4d8025722a", 59693, None),
    "rtx4090": ("https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/", "rtx4090.html",
                "ac36885a5d403c795ddb74df55ba269773dc11cca4b45180b7bb801787b5af08", 569603, None),
    "m2pro": ("https://support.apple.com/en-us/111340 (MacBook Pro 14-inch, 2023, technical specifications)",
              "apple_m2pro14.html",
              "fa21407f5e8504e496c582766c299ad52df9fe70a0471f067acdcccab9f135b7", 156540, None),
    "willow": ("https://blog.google/innovation-and-ai/technology/research/google-willow-quantum-chip/",
               "willow.html", "ade7af8d34569d04394d2fd8a81b3eacd5e0e092d25b9384c3a2bd518e823943",
               461267, None),
    "schedule": ("https://home.cern/updated-schedule-cerns-accelerators/", "sched.html",
                 "d0bed73d6cbbc5745f4bcaafa0ab0d48f4140caea48e5048d36817d5cba7435e", 318024, None),
    "cms_hllhc": ("https://pos.sissa.it/390/884/pdf (A. Zabi, \"The CMS Trigger system for the HL-LHC\", "
                  "PoS(ICHEP2020)884)", "pos390.txt",
                  "7d4f827121cce29b495593b8fdb00c0a4481de96d19162609da2d552db73917e", 22834,
                  ("pos390.pdf", "8d7e15bc3c82cc6e1f9d83dfe6cc9ab3826b31fd5291080099d0e62d0eba0b1b")),
    "fibre_index": ("https://www.rp-photonics.com/fibers.html", "rpfibers.html",
                    "a480baae3463deb88937eff5d135f8191e6496932ff0b4fee53ff71b73bae850", 146380, None),
    "fibre_wiki": ("https://en.wikipedia.org/wiki/Optical_fiber (wikitext through the API)", "wikifiber.json",
                   "377cd594c225e745f8d2b7cd3fa601f9197d8dea18af3d0d77b7b19c03cb086d", 104907, None),
    "codata_c": ("https://physics.nist.gov/cgi-bin/cuu/Value?c", "nistc.html",
                 "596186765a19203e6f7b6dd019b145dd3b9dd7d5d50c1459473198149d1894ec", 7917, None),
    "tlc": ("https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page", "tlc.html",
            "62719d58f66b0bdd0628896550367f9af9e37add75a38aefec1bd4aaf49a0472", 146158, None),
    "tlc_aws": ("https://registry.opendata.aws/nyc-tlc-trip-records-pds/", "awsreg.html",
                "7ad5fe372a36fd541cd0e1da1a20934372af69c4a9649d1366947b7ce7c00329", 7985, None),
}

# opened later than OPENED (the four For the Curious slides, 31 Dec 2026)
SOURCES.update({
    "white_rabbit": ("https://white-rabbit.web.cern.ch/", "wr.html",
                     "50c6999f5518d71e31362a80347a38b35ecadbdbb8c9215e9fe1a2da8e6f8c7f", 7067, None),
    "cern_ohl": ("https://cern-ohl.web.cern.ch/", "cernohl.html",
                 "d4b967fddb3ffcf4e1c91a3cd36b53427dcf78f1350dd979b33b81f6005b0c81", 285713, None),
    "cvmfs": ("https://cernvm.cern.ch/fs/", "cvmfs.html",
              "0585cef3e63fa33fd2e785104463dee0b51ec3006f60f5347e4ad87eecab0a76", 30091, None),
    "geant4": ("https://geant4.web.cern.ch/", "geant4.html",
               "df38a59f155710fda408666294a2cfd878e3c7c6eabb1aeae16c9ad0d395a9e5", 34041, None),
    "geant4_about": ("https://geant4.web.cern.ch/about/", "geant4about.html",
                     "8a01da3853dd4adec4e7d490f1ed3bf513c5ff0f422c07b2d3f747374b0b8cfe", 14375, None),
})
OPENED_LATER = {k: "31 December 2026" for k in ("white_rabbit", "cern_ohl", "cvmfs", "geant4", "geant4_about")}

TAXI = "https://d37ci6vzurychx.cloudfront.net/trip-data"
TAXI_FILES = {
    "yellow_tripdata_2024-01.parquet": "c4d59da7bbc8abaeeeb1727947ee93d9891a71acb42854bd80db1571b2030510",
    "green_tripdata_2024-01.parquet": "1512a953bed564ac68dcb622827424dfb4f68ad93c2a4572e50ef6ab0b09c1ad",
    "green_tripdata_2024-02.parquet": "cb7eb405ee7e795c9fd6b8ad1b291f46f4e0a1cd60a57067b0aaca2420e8bc5d",
    "green_tripdata_2024-03.parquet": "43dedd66dd556acfc38da679a174b6adc32e01dd6dccad14bdfdf1521a14abed",
    "green_tripdata_2024-04.parquet": "af174977258a02f8f44c37534abc9a8b4eaa5ec6d2f9c2bc49782327628b608c",
    "green_tripdata_2024-05.parquet": "aa8b1965ed36f0bda1b342930d5e6f5a89f8fe56d0c6c6d77d9c156b408aa0ea",
    "green_tripdata_2024-06.parquet": "47e7c37dd39069c474364aee3d76c9ddc887a3f714e9bb550b5866fe0b89b9cd",
    "green_tripdata_2024-07.parquet": "ce0d7591316050bea21da49e383eb733411e98ae17e114afcc7fbe4b36b116f2",
    "green_tripdata_2024-08.parquet": "733210fb27cbe8cf8b0ad9f5d6fff03dfafcc8ff7c2beb1c1b707825d72f0376",
    "green_tripdata_2024-09.parquet": "8f6aa8f3e8a2040fc161c7fbcb60e5418238b27e7e95998363572a4c977b69ce",
    "green_tripdata_2024-10.parquet": "6e737b7c4edac91f865aa210f7110d0118a9992b3a96720936e090277c24edaa",
    "green_tripdata_2024-11.parquet": "fde255b43d4158124921b7c085d9abf15de5c5a9128c2ce0fb4e2372bc1e0d4a",
    "green_tripdata_2024-12.parquet": "1d708f58d29b0795a54ca11a36db6df61262986d122985f0fb52a56acc064bac",
}

NUM = {}
DATASETS = {}


# ---------------------------------------------------------------- helpers

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        dst.write_bytes(r.read())


def checked(path, sha, what):
    got = sha256(path)
    if got != sha:
        sys.exit(f"{what}: {path} has sha256 {got}, recorded {sha} on {OPENED}. "
                 "The source changed: look at it, then record the new checksum.")
    return got


def page_text(key):
    address, name, sha, size, pdf = SOURCES[key]
    path = WEB / name
    if not path.exists():
        sys.exit(f"{key}: {path} is missing; fetch {address} again and record its checksum")
    checked(path, sha, key)
    if pdf:
        checked(WEB / pdf[0], pdf[1], key + " (pdf)")
    raw = path.read_text(encoding="utf-8", errors="replace")
    if name.endswith(".html"):
        raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
        raw = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return norm(raw)


def norm(s):
    s = s.replace("’", "'").replace("\u00a0", " ").replace("𝜇", "µ").replace("𝑠", "s").replace("μ", "µ")
    return " ".join(s.split())


def add(name, value, unit, how, brief=None, **extra):
    assert name not in NUM, name
    if isinstance(value, (np.floating, np.integer)):
        value = value.item()
    e = {"value": value, "unit": unit, "how": how}
    if brief is not None:
        e["brief"] = brief
        e["agrees"] = agrees(value, brief)
    e.update(extra)
    NUM[name] = e
    return value


def quote(name, key, text, value=None, unit="", how=""):
    """A published fact: the quoted line must stand on the cached source."""
    page = page_text(key)
    if norm(text) not in page:
        sys.exit(f"{name}: the quoted line is not on {SOURCES[key][0]}:\n{text}")
    add(name, value if value is not None else text, unit, how or f"quoted from the source, opened {OPENED}",
        source=SOURCES[key][0], quote=text)


def agrees(value, brief):
    b = str(brief).replace("−", "-").replace(" ", "").replace(" ", "").replace("%", "")
    try:
        bv = float(b)
    except ValueError:
        return None
    if not isinstance(value, (int, float)):
        return None
    nd = len(b.split(".")[1]) if "." in b else 0
    return abs(round(float(value), nd) - bv) < 10 ** (-nd) / 2 + 1e-9


def r(x, nd):
    return round(float(x), nd)


# ---------------------------------------------------------------- the file

def read_csv():
    checked(CSV, CSV_SHA, "D0_KPi.csv")
    DATASETS["D0_KPi.csv"] = {"address": "https://opendata.cern.ch/record/401 (MasterclassData.root; the CSV "
                                         "is its four filled columns, root_to_csv.py)",
                              "path": "lectures/workbook/docs/data/D0_KPi.csv", "bytes": CSV.stat().st_size,
                              "sha256": CSV_SHA}
    with open(CSV, newline="") as f:
        rows = list(csv.DictReader(f))
    m = np.array([float(x["M"]) for x in rows])
    pt_list = [float(x["PT"]) for x in rows]
    tau = np.array([float(x["TAU"]) for x in rows])
    with open(CSV) as f:
        f.readline()
        first = f.readline().strip()
    return m, pt_list, tau, first


def inside(m, lo, hi):
    return (m >= lo) & (m < hi)


def counts(m, keep):
    mm = m[keep]
    w = int(inside(mm, *WINDOW).sum())
    lo = int(inside(mm, *SB_LO).sum())
    hi = int(inside(mm, *SB_HI).sum())
    nbkg = round((lo + hi) * SCALE)
    return {"kept": int(keep.sum()), "window": w, "sb_lo": lo, "sb_hi": hi, "sidebands": lo + hi,
            "n_bkg_exact": (lo + hi) * SCALE, "n_bkg": nbkg, "n_sig": w - nbkg}


def lecture(m, pt_list, tau, first):
    pt = np.array(pt_list)
    N = len(pt)
    add("rows", N, "rows", "data rows of D0_KPi.csv", brief="91583")
    add("csv_bytes", CSV.stat().st_size, "bytes", "size of D0_KPi.csv", brief="3926142")
    add("csv_mb", r(CSV.stat().st_size / 1e6, 1), "MB", "bytes ÷ 10⁶", brief="3.9")
    add("row_verbatim", first, "", "the first data row as it stands in the file",
        brief="1880.649,3000.9534,0.00041271152,1299.1675")
    add("tau_mark_rows", int((tau == -100.0).sum()), "rows", "rows with TAU = -100.0", brief="49")
    add("bytes_per_row", r(CSV.stat().st_size / N, 1), "bytes", "file bytes ÷ rows (with the header)")
    # the column PT
    add("pt_min", r(pt.min(), 1), "MeV/c", "smallest PT", brief="755.3")
    add("pt_max", r(pt.max(), 0), "MeV/c", "largest PT", brief="64510")
    add("pt_mean", r(pt.mean(), 1), "MeV/c", "mean of PT", brief="3448.9")
    add("pt_median", r(np.median(pt), 1), "MeV/c", "median of PT", brief="3048.9")
    add("pt_above_12000", int((pt > 12000).sum()), "rows", "PT > 12 000", brief="233")
    loop = 0.0
    for v in pt_list:
        loop += v
    add("pt_sum_loop", loop, "MeV/c", "the loop of slide 32: total += v, row by row (repr)",
        brief="315863189.718998", repr=repr(loop))
    add("pt_sum_fsum", math.fsum(pt_list), "MeV/c", "math.fsum: the exact sum rounded once",
        repr=repr(math.fsum(pt_list)))
    parts = [0.0, 0.0, 0.0, 0.0]
    q = math.ceil(N / 4)
    for k in range(4):
        for v in pt_list[k * q:(k + 1) * q]:
            parts[k] += v
    four = parts[0] + parts[1] + parts[2] + parts[3]
    add("pt_sum_four_parts", four, "MeV/c", "four quarters each summed by the loop, then the four added",
        brief="315863189.719001", repr=repr(four))
    add("pt_first_row", r(pt[0], 2), "MeV/c", "PT of the first row", brief="3000.95")
    # parts: the first 10 000 rows and the rest
    a, b = pt_list[:10000], pt_list[10000:]
    add("pt_mean_first_10000", r(statistics.fmean(a), 1), "MeV/c", "mean PT of rows 1-10 000", brief="3474.8")
    add("pt_mean_rest", r(statistics.fmean(b), 1), "MeV/c", "mean PT of the other 81 583 rows", brief="3445.8")
    add("pt_mean_of_means", r((statistics.fmean(a) + statistics.fmean(b)) / 2, 1), "MeV/c",
        "the mean of the two means", brief="3460.3")
    add("pt_sum_first_10000", r(math.fsum(a), 3), "MeV/c", "sum of PT, rows 1-10 000")
    add("pt_sum_rest", r(math.fsum(b), 3), "MeV/c", "sum of PT, the other 81 583 rows")
    # low PT (slide 25)
    add("pt_below_2500", int((pt < 2500).sum()), "rows", "PT < 2500", brief="69")
    add("pt_2250_2500", int(((pt >= 2250) & (pt < 2500)).sum()), "rows", "2250 <= PT < 2500", brief="68")
    add("pt_2500_2750", int(((pt >= 2500) & (pt < 2750)).sum()), "rows", "2500 <= PT < 2750", brief="25184")

    # window and sidebands, all candidates
    in_range = inside(m, MASS_LO, MASS_HI)
    add("rows_in_mass_range", int(in_range.sum()), "rows", "1816 <= M < 1914", brief="90120")
    c0 = counts(m, np.ones(N, bool))
    add("window_seen", c0["window"], "rows", "1841 <= M < 1889", brief="55112")
    add("sb_lo", c0["sb_lo"], "rows", "1816 <= M < 1836", brief="14496")
    add("sb_hi", c0["sb_hi"], "rows", "1894 <= M < 1914", brief="13318")
    add("sidebands", c0["sidebands"], "rows", "both sidebands", brief="27814")
    add("n_bkg_exact", r(c0["n_bkg_exact"], 1), "rows", "sidebands × 48 ÷ 40", brief="33376.8")
    add("n_bkg", c0["n_bkg"], "rows", "rounded to whole candidates", brief="33377")
    add("n_sig", c0["n_sig"], "rows", "seen − N_bkg", brief="21735")
    add("s_over_b", r(c0["n_sig"] / c0["n_bkg"], 2), "", "N_sig ÷ N_bkg", brief="0.65")
    add("purity_none", r(100 * c0["n_sig"] / c0["window"], 1), "%", "N_sig ÷ seen", brief="39.4")
    w = inside(m, *WINDOW)
    sb = inside(m, *SB_LO) | inside(m, *SB_HI)
    add("pt_mean_sidebands", r(pt[sb].mean(), 0), "MeV/c", "mean PT in the sidebands", brief="3226")
    add("pt_mean_window", r(pt[w].mean(), 0), "MeV/c", "mean PT in the window", brief="3593")
    d0 = (pt[w].sum() - SCALE * pt[sb].sum()) / (w.sum() - SCALE * sb.sum())
    add("pt_mean_d0", r(d0, 0), "MeV/c", "(sum in window − 1.2 × sum in sidebands) ÷ (count likewise)",
        brief="4155")

    # the cut table (slide 23, TriggerCut)
    cuts = {}
    for cut in range(0, 10001, 250):
        c = counts(m, pt > cut)
        c["kept_share"] = c["kept"] / N
        c["efficiency"] = c["n_sig"] / c0["n_sig"]
        c["false_alarm"] = c["n_bkg"] / c0["n_bkg"]
        c["purity"] = c["n_sig"] / c["window"] if c["window"] else None
        c["s_over_b"] = c["n_sig"] / c["n_bkg"] if c["n_bkg"] else None
        # the ± of the expected background (the sidebands' √ × 48 ÷ 40), of the
        # window without a D⁰, and of the yield
        c["err_bkg"] = SCALE * math.sqrt(c["sidebands"])
        c["err_no_d0"] = math.hypot(math.sqrt(c["n_bkg"]), c["err_bkg"])
        c["z"] = c["n_sig"] / c["err_no_d0"]
        c["err_sig"] = math.hypot(math.sqrt(c["window"]), c["err_bkg"])
        c["err_sig_pct"] = 100 * c["err_sig"] / c["n_sig"]
        cuts[cut] = c
    briefs = {3000: ("48636", "53.1", "31657", "6646", "6223", "15443", "16214", "74.6", "46.3", "51.2", "1.05"),
              4000: ("16776", "18.3", "12568", "1645", "1540", "3822", "8746", "40.2", "11.5", "69.6", "2.29"),
              6000: ("3649", "3.98", "2997", "256", "222", "574", "2423", "11.1", "1.72", "80.8", "4.22"),
              7000: ("2068", "2.26", "1709", "141", "121", "314", "1395", "6.4", "0.94", "81.6", "4.44"),
              10000: ("506", "0.55", "383", "41", "45", "103", "280", "1.29", "0.31", "73.1", "2.72")}
    for cut, bb in briefs.items():
        c = cuts[cut]
        add(f"cut{cut}_kept", c["kept"], "rows", f"PT > {cut}", brief=bb[0])
        add(f"cut{cut}_kept_share", 100 * c["kept_share"], "%", "kept ÷ 91 583", brief=bb[1])
        add(f"cut{cut}_window", c["window"], "rows", "kept, in the window", brief=bb[2])
        add(f"cut{cut}_sb_lo", c["sb_lo"], "rows", "kept, lower sideband", brief=bb[3])
        add(f"cut{cut}_sb_hi", c["sb_hi"], "rows", "kept, upper sideband", brief=bb[4])
        add(f"cut{cut}_n_bkg", c["n_bkg"], "rows", "(sidebands) × 48 ÷ 40, rounded", brief=bb[5])
        add(f"cut{cut}_n_sig", c["n_sig"], "rows", "window − N_bkg", brief=bb[6])
        add(f"cut{cut}_efficiency", 100 * c["efficiency"], "%", "N_sig ÷ 21 735", brief=bb[7])
        add(f"cut{cut}_false_alarm", 100 * c["false_alarm"], "%", "N_bkg ÷ 33 377", brief=bb[8])
        add(f"cut{cut}_purity", 100 * c["purity"], "%", "N_sig ÷ window", brief=bb[9])
        add(f"cut{cut}_s_over_b", c["s_over_b"], "", "N_sig ÷ N_bkg", brief=bb[10])
    for cut in (0, *briefs):
        c = cuts[cut]
        add(f"cut{cut}_z", r(c["z"], 1), "", "N_sig ÷ √(N_bkg + (1.2 × √sidebands)²)")
        add(f"cut{cut}_z_known_bkg", r(c["n_sig"] / math.sqrt(c["n_bkg"]), 1), "",
            "N_sig ÷ √N_bkg: holds only for a background known without a ±")
        add(f"cut{cut}_err_sig", r(c["err_sig"], 1), "rows", "√(window + (1.2 × √sidebands)²)")
        add(f"cut{cut}_err_sig_pct", r(c["err_sig_pct"], 2), "%", "± of N_sig ÷ N_sig")
    add("cut6000_err_no_d0", r(cuts[6000]["err_no_d0"], 1), "rows", "√(24.0² + 26.2²)")
    add("cut6000_sqrt_n_bkg", r(math.sqrt(cuts[6000]["n_bkg"]), 1), "rows", "√574")
    add("cut0_err_no_d0", r(cuts[0]["err_no_d0"], 0), "rows", "√(33 377 + (1.2 × √27 814)²)")
    add("cut0_sqrt_n_bkg", r(math.sqrt(cuts[0]["n_bkg"]), 0), "rows", "√33 377")
    add("cut0_err_bkg", r(cuts[0]["err_bkg"], 0), "rows", "1.2 × √27 814")
    add("cut0_err_no_d0_rounded", r(math.hypot(r(math.sqrt(cuts[0]["n_bkg"]), 0), r(cuts[0]["err_bkg"], 0)), 0),
        "rows", "√(183² + 200²), from the two rounded parts")
    add("yield_err_ratio_6000", r(cuts[6000]["err_sig_pct"] / cuts[0]["err_sig_pct"], 1), "",
        "± of the yield in % at 6000 ÷ without a cut")
    add("file_ratio_6000", r(N / cuts[6000]["kept"], 0), "", "91 583 ÷ 3649")
    marks = {"purest": max(cuts, key=lambda k: cuts[k]["purity"] or 0),
             "largest_z": max(cuts, key=lambda k: cuts[k]["z"]),
             "smallest_err": min(cuts, key=lambda k: cuts[k]["err_sig_pct"])}
    for name, cut in marks.items():
        add(f"mark_{name}", cut, "MeV/c", "among the cuts in steps of 250")
        add(f"mark_{name}_values", [r(cuts[cut]["purity"] * 100, 1), r(cuts[cut]["z"], 1),
                                    r(cuts[cut]["err_sig_pct"], 2)], "%, z, %", "purity, z, ± of N_sig")
    for cut, bb in {6500: "4.28", 7250: "4.41", 7500: "4.19", 8000: "4.03"}.items():
        add(f"cut{cut}_s_over_b", cuts[cut]["s_over_b"], "", "N_sig ÷ N_bkg", brief=bb)
    best = max((c for c in cuts if cuts[c]["s_over_b"]), key=lambda c: cuts[c]["s_over_b"])
    add("s_over_b_largest_at", best, "MeV/c", "the cut (steps of 250) with the largest signal to background",
        brief="7000")
    c6 = cuts[6000]
    add("cut6000_sidebands", c6["sidebands"], "rows", "256 + 222", brief="478")
    add("cut6000_n_bkg_exact", r(c6["n_bkg_exact"], 1), "rows", "478 × 48 ÷ 40", brief="573.6")
    add("cut6000_d0_removed", c0["n_sig"] - c6["n_sig"], "rows", "21 735 − 2423", brief="19312")
    add("cut6000_d0_lost", 100 * (c0["n_sig"] - c6["n_sig"]) / c0["n_sig"], "%", "19 312 ÷ 21 735", brief="88.9")
    add("cut6000_bkg_removed", c0["n_bkg"] - c6["n_bkg"], "rows", "33 377 − 574", brief="32803")
    add("cut6000_window_removed", c0["window"] - c6["window"], "rows", "55 112 − 2997", brief="52115")
    add("cut6000_purity_rounded", r(100 * c6["n_sig"] / c6["window"], 0), "%", "2423 ÷ 2997", brief="81")
    add("cut6000_far_rounded", r(100 * c6["n_bkg"] / c0["n_bkg"], 1), "%", "574 ÷ 33 377", brief="1.7")
    # the ± of the kept share (slide 22)
    n6, share = c6["kept"], c6["kept"] / N
    add("share_6000", r(share, 5), "", "3649 ÷ 91 583", brief="0.03984")
    add("sqrt_3649", r(math.sqrt(n6), 1), "", "√3649", brief="60.4")
    add("share_err_small", r(math.sqrt(n6) / N, 5), "", "√3649 ÷ 91 583", brief="0.00066")
    add("share_err_factor", r(math.sqrt(1 - share), 2), "", "√(1 − share)", brief="0.98")
    add("share_err_full", r(math.sqrt(n6) / N * math.sqrt(1 - share), 5), "", "√n ÷ N × √(1 − share)",
        brief="0.00065")
    add("share_pct", r(100 * share, 3), "%", "kept share", brief="3.984")
    # the ± of the yield (For the Curious 4)
    s_seen, s_sb = math.sqrt(c6["window"]), math.sqrt(c6["sidebands"])
    s_bkg = SCALE * s_sb
    s_yield = math.hypot(s_seen, s_bkg)
    add("yield_err_seen", r(s_seen, 1), "rows", "√2997", brief="54.7")
    add("yield_err_sb", r(s_sb, 1), "rows", "√478", brief="21.9")
    add("yield_err_bkg", r(s_bkg, 1), "rows", "1.2 × √478", brief="26.2")
    add("yield_6000_exact", r(c6["window"] - c6["n_bkg_exact"], 1), "rows", "2997 − 573.6")
    add("yield_err", r(s_yield, 1), "rows", "√(54.7² + 26.2²)", brief="60.7")
    add("eff_6000_pct_2dp", r(100 * c6["n_sig"] / c0["n_sig"], 2), "%", "2423 ÷ 21 735", brief="11.15")
    add("eff_6000_err_pct", r(100 * s_yield / c0["n_sig"], 2), "%", "60.7 ÷ 21 735", brief="0.28")
    # rounds of pairs
    digits = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4, 3, 3, 8, 3, 2, 7, 9, 5]
    add("cards_32", digits, "", "the first 32 digits of π, one per card")
    add("cards_sum_32", sum(digits), "", "sum of the 32 cards", brief="155")
    add("cards_sum_16", sum(digits[:16]), "", "sum of the first 16 cards", brief="80")
    for n in (8, 16, 32, N, 10 ** 6, 10 ** 9, 1024):
        add(f"rounds_{n}", math.ceil(math.log2(n)), "rounds", f"log₂ {n}, rounded up")
    add("log2_rows", r(math.log2(N), 2), "", "log₂ 91 583", brief="16.48")
    # chips
    add("passes_gpu", r(N / 16384, 1), "", "91 583 rows ÷ 16 384 cores", brief="5.6")
    # Amdahl, the round run
    for cores, bb in ((12, "7.74"), (100, "16.8"), (16384, "19.98")):
        add(f"amdahl95_{cores}", 1 / (0.05 + 0.95 / cores), "", f"1 ÷ (0.05 + 0.95 ÷ {cores})", brief=bb)
        add(f"amdahl95_{cores}_run", 5 + 95 / cores, "s", f"5 + 95 ÷ {cores}")
    add("amdahl99_12", 1 / (0.01 + 0.99 / 12), "", "f = 0.99, 12 cores", brief="10.81")
    add("amdahl50_12", 1 / (0.5 + 0.5 / 12), "", "f = 0.5, 12 cores", brief="1.85")
    add("amdahl50_10", 1 / (0.5 + 0.5 / 10), "", "f = 0.5, 10 cores", brief="1.82")
    add("amdahl90_12", 1 / (0.1 + 0.9 / 12), "", "f = 0.9, 12 cores", brief="5.71")
    add("amdahl90_9", 1 / (0.1 + 0.9 / 9), "", "f = 0.9, 9 cores", brief="5")
    grid = 1_400_000
    add("grid95_speedup", r(1 / (0.05 + 0.95 / grid), 3), "", "1 ÷ (0.05 + 0.95 ÷ 1 400 000)")
    add("grid_half_rest", 1 / grid, "", "1 ÷ 1 400 000: the share that may not split for half the cores' speed-up")
    add("grid_half_speedup", r(1 / (1 / grid + (1 - 1 / grid) / grid), 0), "", "the law with that share")
    add("grid_jobs_per_s", r(2e6 / 86400, 0), "jobs/s", "2 million a day ÷ 86 400 s")
    # network
    add("link_100mbit_MBps", 100 / 8, "MB/s", "100 Mbit/s ÷ 8", brief="12.5")
    t_file = CSV.stat().st_size / 12.5e6
    add("file_time_100mbit", r(t_file, 2), "s", "3 926 142 bytes ÷ 12.5 MB/s", brief="0.31")
    add("tb_time_100mbit_s", 1e12 / 12.5e6, "s", "10¹² ÷ 12.5 × 10⁶", brief="80000")
    add("tb_time_100mbit_h", r(1e12 / 12.5e6 / 3600, 1), "h", "80 000 s ÷ 3600", brief="22")
    add("tb_time_1gbit_h", r(1e12 / 125e6 / 3600, 2), "h", "10¹² ÷ 125 MB/s", brief="2.2")
    add("tb_time_100gbit_s", 1e12 / 12.5e9, "s", "10¹² ÷ 12.5 GB/s", brief="80")
    add("packets_1500", math.ceil(CSV.stat().st_size / 1500), "packets", "3 926 142 ÷ 1500, rounded up",
        brief="2618")
    # Vilnius - CERN, great circle (Vilnius 54.69 N 25.28 E; CERN Meyrin 46.23 N 6.06 E)
    la1, lo1, la2, lo2 = map(math.radians, (54.69, 25.28, 46.23, 6.06))
    hav = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    dist = 2 * 6371.0 * math.asin(math.sqrt(hav))
    add("vilnius_cern_km", r(dist, 0), "km", "great circle, mean Earth radius 6371 km", brief="1645")
    add("light_glass_kms_index", r(299792.458 / 1.4475, 0), "km/s", "c ÷ 1.4475 (core index, rp-photonics)")
    add("light_one_way_ms", 1645 / 200000 * 1000, "ms", "1645 km ÷ 200 000 km/s", brief="8.2")
    add("light_round_trip_ms", 2 * 1645 / 200000 * 1000, "ms", "twice", brief="16.5")
    return cuts, c0


PT_SHOWN = 15000        # TriggerCut draws PT up to here; the rows above are counted


def histograms(m, pt_list):
    pt = np.array(pt_list)
    edges = np.arange(MASS_LO, MASS_HI + 0.5 * MASS_BW, MASS_BW)
    h_all, _ = np.histogram(m, edges)
    h_cut, _ = np.histogram(m[pt > 6000], edges)
    add("mass_bins", len(edges) - 1, "bins", "bins of 2 MeV/c² from 1816 to 1914", brief="49")
    pedges = np.arange(0, 65001, 250)
    hp, _ = np.histogram(pt, pedges)
    # TriggerCut: the mass histogram of the rows each cut keeps (PT > cut), cuts in steps of 250
    by_cut = [np.histogram(m[pt > cut], edges)[0].tolist() for cut in range(0, 10001, 250)]
    assert by_cut[0] == h_all.tolist() and by_cut[24] == h_cut.tolist()
    shown = PT_SHOWN // 250
    return ({"edges": edges.tolist(), "all": h_all.tolist(), "pt_gt_6000": h_cut.tolist(), "by_cut": by_cut},
            {"edges": pedges.tolist(), "counts": hp.tolist()},
            {"edges": pedges[:shown + 1].tolist(), "counts": hp[:shown].tolist(),
             "above": int((pt >= PT_SHOWN).sum()), "bin": 250})


# ---------------------------------------------------------------- the sources

def sources():
    quote("grid_cores_storage", "grid",
          "WLCG combines about 1.4 million computer cores and 1.5 exabytes of storage from over 170 sites "
          "in 42 countries.")
    quote("grid_physicists", "grid", "more than 12 000 physicists")
    quote("grid_tasks", "grid", "It runs over 2 million tasks per day")
    quote("grid_cern_share", "grid", "CERN provides about 20% of the resources of WLCG.")
    quote("dc_cores", "datacentre", "The 450 000 processor cores and 10 000 servers run 24/7.")
    quote("tier0", "tiers", "Tier 0 is responsible for the safe-keeping of the raw data (first copy), first "
                            "pass reconstruction")
    quote("tier1", "tiers", "These are fifteen large computer centres", value=15, unit="sites")
    quote("tier2", "tiers", "There are currently around 170 Tier 2 sites", value=170, unit="sites")
    quote("web_proposal", "short_history",
          "Tim Berners-Lee wrote the first proposal for the World Wide Web in March 1989.")
    quote("web_first_server", "short_history",
          "By the end of 1990, Tim Berners-Lee had the first Web server and browser up and running at CERN")
    quote("web_info_cern", "short_history",
          "info.cern.ch was the address of the world's first website and Web server")
    quote("web_1991", "short_history", "In 1991, Berners-Lee released his WWW software.")
    quote("web_restore", "birth_web", "In 2013, CERN launched a project to restore this first ever website")
    quote("web_public_domain", "birth_web",
          "On 30 April 1993, CERN put the World Wide Web software in the public domain.")
    quote("vague", "vague", "like \u201cVague but exciting\u2026\u201d")
    quote("vague_sendall", "vague", "Anita (who I warmly thank) tells me they're from Mike Sendall, Tim's boss "
                                    "at the time.")
    quote("atlas_l1", "atlas_trigger",
          "accepted at a rate up to the maximum detector read-out rate of 100 kHz (down from the bunch "
          "crossing rate of about 40 MHz) at a fixed latency (detector read-out time window) below 2.5 µs.")
    quote("atlas_hlt", "atlas_trigger", "The physics output rate of the HLT during an ATLAS data-taking run is "
                                        "expected to be 3 kHz on average")
    quote("cms_l1", "cms_run3", "select events at a rate of up to 110 kHz within a fixed latency of about 4 µs.")
    quote("cms_hlt", "cms_run3", "During Run 3, the L1 trigger and HLT operate at typical output rates of "
                                 "110 kHz and 5 kHz, respectively.")
    quote("atlas_event_size", "atlas_trigger", "LHC collision rate & event size 40 MHz 3.0 MB", value=3.0,
          unit="MB", how=f"Figure 1 of the source (the ATLAS TDAQ system in Run 3), opened {OPENED}")
    quote("atlas_compressed", "atlas_trigger", "Data are compressed prior to processing from the original event "
                                               "size of about 3 MB to below 2 MB.")
    quote("atlas_storage", "atlas_trigger", "High Level Trigger 3 kHz 6 GB/s", value=6, unit="GB/s",
          how=f"Figure 1 of the source: the HLT output to storage, opened {OPENED}")
    quote("cms_event_size", "cms_run3", "The event size in Run 3 at the planned peak luminosity of L = 2 × 1034 "
                                        "cm−2 s−1 (⟨PU⟩ = 56) is 1.6 MB.", value=1.6, unit="MB")
    quote("cms_compression", "cms_run3", "reduces the total event size to about 70% of the input event size for "
                                         "proton runs", value=0.7, unit="")
    quote("cms_ep_l1", "cms_ep", "In Run 3, the L1T outputs events at a peak rate of 100 – 110 kHz")
    quote("lhcb_readout", "allen", "the full bunch crossing rate of 30 MHz, or a maximum data rate of 40 Tbit/s.")
    quote("lhcb_gpus_allen", "allen", "500 GPUs are able to consume the")
    quote("lhcb_hlt1", "lhcb_2025", "reduces the event rate from 30 MHz to approximately 1 MHz")
    quote("lhcb_gpus", "lhcb_2025", "HLT1 runs on ∼ 500 GPUs")
    quote("lhcb_storage", "lhcb_2025", "approximately 10 GB/s is written to permanent offline storage.")
    quote("lhcb_output_4tb", "lhcb_2025", "the total output of the detector is around 4 TB/s.")
    quote("lhcb_hlt1_tunings", "lhcb_2025", "typically between 0.5 and 1.5 MHz")
    quote("lhcb2011_l0", "lhcb_2011", "L0 reduces the rate of crossings with at least one inelastic pp "
                                      "interaction to below 1.1 MHz")
    quote("lhcb2011_hlt", "lhcb_2011", "The HLT reduces the rate of accepted events to ∼ 3 kHz, and all such "
                                       "events are written to storage.")
    quote("lhcb2011_crossings", "lhcb_2011", "the roughly 11 MHz of bunch-bunch crossings that contain at least "
                                             "one inelastic pp interaction")
    quote("masterclass_2011", "masterclass", "randomly collected LHC interactions during 2011 data taking")
    quote("masterclass_loose", "masterclass", "pre-selected using loose criteria")
    quote("record401_cc0", "record401", "Creative Commons Zero v1.0 Universal")
    quote("record401_events", "record401", "53948 events. 1 file.")
    quote("pos224_2012", "pos224", "in the LHCb 2012 data set")
    quote("pdg_d0_mass", "pdg_d0", "1864.84 \\pm0.04}$ OUR FIT", value=1864.84, unit="MeV/c²")
    quote("rtx4090_cores", "rtx4090", "NVIDIA CUDA Cores 16384", value=16384, unit="cores")
    quote("rtx4090_memory", "rtx4090", "Memory Size 24 GB", value=24, unit="GB")
    quote("m2pro_cores", "m2pro", "12-core CPU with 8 performance cores and 4 efficiency cores", value=12,
          unit="cores")
    quote("willow_qubits", "willow", "With 105 qubits", value=105, unit="qubits")
    quote("hllhc_start", "schedule", "to June 2030")
    quote("cms_hllhc_rate", "cms_hllhc", "increasing the L1 maximum rate to 750 kHz")
    quote("cms_hllhc_latency", "cms_hllhc", "The total latency will be increased from 3.8 µs to 12.5 µs")
    quote("fibre_core_index", "fibre_index", "The core index is ≈ 1.4475", value=1.4475, unit="")
    quote("fibre_rule_of_thumb", "fibre_wiki", "will travel at around 200,000 kilometers per second",
          value=200000, unit="km/s")
    quote("codata_c", "codata_c", "299 792 458 m s -1", value=299792458, unit="m/s")
    later = f"quoted from the source, opened {OPENED_LATER['white_rabbit']}"
    quote("wr_accuracy", "white_rabbit", "sub-nanosecond accuracy and picoseconds precision of synchronization",
          how=later)
    quote("wr_nodes", "white_rabbit", "connecting thousands of nodes", how=later)
    quote("wr_distance", "white_rabbit", "typical distances of 10 km between network elements", value=10,
          unit="km", how=later)
    quote("wr_gigabit", "white_rabbit", "Gigabit rate of data transfer", how=later)
    quote("wr_ieee", "white_rabbit", "This extension has been incorporated into the new 2019 revision of IEEE 1588 "
                                     "standard", how=later)
    quote("ohl_freedoms", "cern_ohl", "support the freedom to use, study, modify, share and distribute hardware "
                                      "designs", how=later)
    quote("ohl_v2", "cern_ohl", "The current version is version 2", value=2, unit="", how=later)
    quote("ohl_s", "cern_ohl", "CERN-OHL-S (strongly reciprocal", how=later)
    quote("ohl_w", "cern_ohl", "CERN-OHL-W (weakly reciprocal", how=later)
    quote("ohl_p", "cern_ohl", "CERN-OHL-P (permissive", how=later)
    quote("cvmfs_mount", "cvmfs", "Files and directories are hosted on standard web servers and mounted in the "
                                  "universal namespace /cvmfs.", how=later)
    quote("cvmfs_readonly", "cvmfs", "CernVM-FS is implemented as a POSIX read-only file system in user space",
          how=later)
    quote("cvmfs_http", "cvmfs", "CernVM-FS uses outgoing HTTP connections only", how=later)
    quote("cvmfs_on_demand", "cvmfs", "It transfers data and meta-data on demand and verifies data integrity by "
                                      "cryptographic hashes.", how=later)
    quote("geant4_energy", "geant4_about", "over an energy range that starts from milli-eV (for thermal neutrons), "
                                           "eV (electrons) or typically keV (hadrons), up to hundreds of GeV (or "
                                           "even in part up to 100 TeV)", how=later)
    quote("geant4_release", "geant4", "04 Dec 2026 Release 11.5", how=later)
    quote("geant4_paper_2003", "geant4", "Geant4 - A Simulation Toolkit , S. Agostinelli et al., Nucl. Instrum. "
                                         "Meth. A 506 (2003) 250-303", how=later)
    quote("tlc_parquet", "tlc", "the parquet schema")
    quote("tlc_licence", "tlc_aws", "License http://www1.nyc.gov/home/terms-of-use.page")
    for key, (address, name, sha, size, pdf) in SOURCES.items():
        DATASETS[f"web:{key}"] = {"address": address, "cache": f"web/{name}", "bytes": size, "sha256": sha,
                                  "opened": OPENED_LATER.get(key, OPENED), **({"pdf": pdf[0], "pdf_sha256": pdf[1]} if pdf else {})}


def taxi():
    out = {}
    try:
        import pyarrow.parquet as pq
    except ImportError:
        pq = None
    for name, sha in TAXI_FILES.items():
        path = CACHE / name
        if not path.exists():
            fetch(f"{TAXI}/{name}", path)
        checked(path, sha, name)
        e = {"address": f"{TAXI}/{name}", "bytes": path.stat().st_size, "sha256": sha}
        if pq:
            md = pq.ParquetFile(path).metadata
            e["rows"], e["columns"] = md.num_rows, md.num_columns
        DATASETS[name] = e
        out[name] = e
    y = out["yellow_tripdata_2024-01.parquet"]
    add("yellow_2024_01_bytes", y["bytes"], "bytes", "file size", brief="49961641")
    if "rows" in y:
        add("yellow_2024_01_rows", y["rows"], "rows", "Parquet footer", brief="2964624")
        add("yellow_2024_01_columns", y["columns"], "columns", "Parquet footer", brief="19")
    g = out["green_tripdata_2024-01.parquet"]
    add("green_2024_01_bytes", g["bytes"], "bytes", "file size", brief="1362284")
    if "rows" in g:
        add("green_2024_01_rows", g["rows"], "rows", "Parquet footer", brief="56551")
        add("green_2024_rows", sum(v.get("rows", 0) for k, v in out.items() if k.startswith("green")), "rows",
            "the twelve green files")
    add("green_2024_bytes", sum(v["bytes"] for k, v in out.items() if k.startswith("green")), "bytes",
        "the twelve green files")


# ---------------------------------------------------------------- the trigger rates (RateFunnel)

def trigger_rates():
    def src(name):
        return {"source": NUM[name]["source"], "quote": NUM[name]["quote"]}
    return {
        "bunch_crossings_hz": 40_000_000,
        "bunch_spacing_ns": 25,
        "note": "every number with its source and quoted line; LHCb's stored rate in crossings a second is "
                "not sourced and is null. LHCb first: RateFunnel opens on the first experiment. ATLAS and "
                "CMS bytes: crossings a second × the published event size; stored: ATLAS's published "
                "6 GB/s, CMS's 5 kHz × 1.6 MB × 0.70 (its compression)",
        "experiments": [
            {"id": "lhcb", "name": "LHCb", "in_hz": 30_000_000, "first_level_hz": 1_000_000,
             "first_level_time_us": None, "first_level_time_text": "graphics cards, every crossing",
             "stored_hz": None, "keep_first": 30, "keep_first_range": [20, 60],
             "bytes_in_per_s": 5e12, "bytes_in_text": "40 Tbit/s = 5 TB a second",
             "bytes_in_label": "read out a second",
             "bytes_stored_per_s": 10e9, "bytes_stored_source": "LHCb, arXiv:2502.09557",
             "disk_bytes": 1e12, "gpus": 500,
             "sources": [src("lhcb_readout"), src("lhcb_hlt1"), src("lhcb_hlt1_tunings"), src("lhcb_gpus"),
                         src("lhcb_storage")]},
            {"id": "atlas", "name": "ATLAS", "in_hz": 40_000_000, "first_level_hz": 100_000,
             "first_level_time_us": 2.5, "first_level_time_text": "below 2.5 µs", "stored_hz": 3000,
             "keep_first": 400, "keep_second": 100_000 / 3000, "keep_all": 40_000_000 / 3000,
             "event_bytes": 3.0e6, "bytes_in_per_s": 40_000_000 * 3.0e6,
             "bytes_in_text": "40 MHz × 3.0 MB = 120 TB a second", "bytes_in_label": "all crossings, a second",
             "bytes_stored_per_s": 6e9, "bytes_stored_source": "ATLAS, arXiv:2401.06630, Figure 1",
             "disk_bytes": 1e12,
             "sources": [src("atlas_l1"), src("atlas_hlt"), src("atlas_event_size"), src("atlas_compressed"),
                         src("atlas_storage")]},
            {"id": "cms", "name": "CMS", "in_hz": 40_000_000, "first_level_hz": 110_000,
             "first_level_time_us": 4, "first_level_time_text": "about 4 µs", "stored_hz": 5000,
             "keep_first": 40_000_000 / 110_000, "keep_second": 110_000 / 5000, "keep_all": 40_000_000 / 5000,
             "event_bytes": 1.6e6, "bytes_in_per_s": 40_000_000 * 1.6e6,
             "bytes_in_text": "40 MHz × 1.6 MB = 64 TB a second", "bytes_in_label": "all crossings, a second",
             "bytes_stored_per_s": 5000 * 1.6e6 * 0.7,
             "bytes_stored_source": "CMS, arXiv:2309.05466: 5 kHz × 1.6 MB × 0.70",
             "disk_bytes": 1e12,
             "sources": [src("cms_l1"), src("cms_hlt"), src("cms_event_size"), src("cms_compression")]},
        ],
        "slider_marks": [{"value": 30, "label": "LHCb"}, {"value": 364, "label": "CMS"},
                         {"value": 400, "label": "ATLAS"}],
        # RateFunnel's slider "the first level keeps 1 in ...": 1, 2, 5 times a power of ten, the three
        # real values, and 40 and 60 (the looser ATLAS and LHCb of the slide's note)
        "slider_stops": [10, 20, 30, 40, 50, 60, 100, 200, 364, 400, 500, 1000, 2000, 5000, 10000],
        "axis_hz": [1, 100_000_000],
    }


def rates_numbers():
    add("crossing_rate", 1 / 25e-9, "Hz", "1 s ÷ 25 ns", brief="40000000")
    add("atlas_keep_first", 40e6 / 100e3, "", "40 MHz ÷ 100 kHz", brief="400")
    add("atlas_keep_second", r(100e3 / 3e3, 1), "", "100 kHz ÷ 3 kHz", brief="33")
    add("atlas_keep_all", round(40e6 / 3e3), "", "40 MHz ÷ 3 kHz", brief="13333")
    add("cms_keep_first", r(40e6 / 110e3, 1), "", "40 MHz ÷ 110 kHz", brief="364")
    add("cms_keep_all", 40e6 / 5e3, "", "40 MHz ÷ 5 kHz")
    add("atlas_loose_rate", 40e6 / 40, "Hz", "ATLAS at 1 in 40", brief="1000000")
    add("atlas_loose_next", r(1e6 / 3e3, 0), "", "1 MHz ÷ 3 kHz", brief="330")
    add("lhcb_bytes_in", 40e12 / 8, "bytes/s", "40 Tbit/s ÷ 8", brief="5e12")
    add("lhcb_bytes_per_crossing", r(5e12 / 30e6 / 1e3, 0), "kB", "5 TB ÷ 30 million", brief="170")
    add("lhcb_after_hlt1_gb", r(5e12 / 30 / 1e9, 0), "GB/s", "5 TB ÷ 30", brief="170")
    add("lhcb_disk_full_s", r(1e12 / (5e12 / 30), 1), "s", "1 TB ÷ 167 GB/s", brief="6")
    add("lhcb_after_hlt1_60_gb", r(5e12 / 60 / 1e9, 0), "GB/s", "5 TB ÷ 60", brief="83")
    add("lhcb_disk_full_60_s", r(1e12 / (5e12 / 60), 0), "s", "1 TB ÷ 83 GB/s", brief="12")
    add("laptop_disk_full_s", r(1e12 / 5e12, 1), "s", "1 TB ÷ 5 TB a second", brief="0.2")
    add("lhcb_bytes_kept", 5e12 / 10e9, "", "5 TB ÷ 10 GB", brief="500")
    add("atlas_bytes_all_tb", 40e6 * 3.0e6 / 1e12, "TB/s", "40 MHz × 3.0 MB (every crossing, if read out)")
    add("atlas_bytes_after_l1_gb", 100e3 * 3.0e6 / 1e9, "GB/s", "100 kHz × 3.0 MB")
    add("atlas_disk_full_s", r(1e12 / (100e3 * 3.0e6), 1), "s", "1 TB ÷ 300 GB/s")
    add("cms_bytes_all_tb", 40e6 * 1.6e6 / 1e12, "TB/s", "40 MHz × 1.6 MB (every crossing, if read out)")
    add("cms_bytes_after_l1_gb", r(110e3 * 1.6e6 / 1e9, 0), "GB/s", "110 kHz × 1.6 MB")
    add("cms_bytes_stored_gb", r(5e3 * 1.6e6 * 0.7 / 1e9, 1), "GB/s", "5 kHz × 1.6 MB × 0.70 (compressed)")


# ---------------------------------------------------------------- the times (--measure)

def loop_part(args):
    values, passes = args
    total = 0.0
    for _ in range(passes):
        total = 0.0
        for v in values:
            total += v
    return total


def loop_part_cpu(args):
    """loop_part in a worker process, with the CPU seconds the worker used."""
    return loop_part(args), time.process_time()


WORKERS = []        # the CPU seconds of every worker process so far


def best(fn, k=5):
    ts = []
    for _ in range(k):
        t0 = time.perf_counter()
        fn()
        ts.append(time.perf_counter() - t0)
    return min(ts) * 1000


def cpu_ticks():
    """(busy, all) clock ticks of the machine since it started; None where the
    system has no /proc/stat (macOS, Windows)."""
    try:
        v = [int(x) for x in Path("/proc/stat").read_text().split("\n", 1)[0].split()[1:9]]
    except OSError:
        return None
    return sum(v) - v[3] - v[4], sum(v)


QUIET = 1.0         # cores that other programs may use while a time is taken


def others(fn):
    """fn() run once, and the cores that other programs used meanwhile."""
    before, own = cpu_ticks(), time.process_time() + sum(WORKERS)
    fn()
    after, own2 = cpu_ticks(), time.process_time() + sum(WORKERS)
    if before is None or after[1] - before[1] < 5 * os.cpu_count():
        return None                       # shorter than the clock can tell
    ticks = after[0] - before[0] - (own2 - own) * os.sysconf("SC_CLK_TCK")
    return max(0.0, ticks / (after[1] - before[1]) * os.cpu_count())


def wait_quiet(log, limit=600):
    """Wait until other programs use less than QUIET cores for a second."""
    t0 = time.time()
    while cpu_ticks() is not None:
        busy = others(lambda: time.sleep(1.0))
        if busy < QUIET:
            log.append(busy)
            return
        if time.time() - t0 > limit:
            sys.exit(f"the machine stayed busy for {limit} s; nothing written")
        time.sleep(4)


def round_of(cases, log):
    """The time of every case once, in turn, on a quiet machine; the round is
    repeated when other programs used more than QUIET cores during a case."""
    while True:
        wait_quiet(log)
        ts, busy = {}, []
        for name, fn in cases.items():
            t0 = time.perf_counter()
            busy.append(others(fn) or 0.0)
            ts[name] = (time.perf_counter() - t0) * 1000
        if max(busy) < QUIET:
            log.extend(b for b in busy if b)
            return ts


def rounds(cases, log, k=5):
    """The smallest of k times of every case; the cases take turns, so a slow
    minute of the machine meets all of them."""
    got = [round_of(cases, log) for _ in range(k)]
    return {name: min(g[name] for g in got) for name in cases}


def chunks(values, n):
    q = math.ceil(len(values) / n)
    return [values[i * q:(i + 1) * q] for i in range(n)]


def measure(pt_list, old):
    arr = np.array(pt_list)
    four = chunks(pt_list, 4)
    log = []
    out = {"machine": {"cpu": cpu_name(), "logical_cores": os.cpu_count(), "system": platform_text(),
                       "python": platform.python_version(), "start_method": get_start_method(),
                       "numpy": np.__version__, "date": date.today().isoformat(),
                       "rule": "each time the smallest of five runs, in ms; run under flock "
                               "/tmp/slidev-stage-shots.lock, on a quiet machine: a round is repeated when "
                               f"other programs used more than {QUIET:g} core during it"}}

    def started(n, passes):
        with Pool(n) as p:
            parts = p.map(loop_part_cpu, [(c, passes) for c in chunks(pt_list, n)])
        WORKERS.extend(cpu for _, cpu in parts)
        return sum(total for total, _ in parts)
    wait_quiet(log)
    out["loop_ms"] = best(lambda: loop_part((pt_list, 1)))
    out["array_ms"] = best(lambda: arr.sum())
    out["four_started_ms"] = best(lambda: started(4, 1))
    with Pool(4) as p:
        p.map(loop_part, [(c, 1) for c in four])
        out["four_running_ms"] = best(lambda: p.map(loop_part, [(c, 1) for c in four]))
    # once over the rows is the measurement above, not timed a second time
    out["passes"] = [{"passes": 1, "additions": len(pt_list), "loop_ms": out["loop_ms"],
                      "four_ms": out["four_started_ms"], "array_ms": out["array_ms"]}]
    for passes in (3, 10, 30, 100, 300, 1000):
        cases = {"loop": lambda: loop_part((pt_list, passes)), 4: lambda: started(4, passes),
                 "array": lambda: [arr.sum() for _ in range(passes)]}
        if passes == 1000:                # the same program on 1, 2, 4 and 8 processes
            cases |= {n: (lambda n=n: started(n, passes)) for n in (1, 2, 8)}
        t = rounds(cases, log)
        out["passes"].append({"passes": passes, "additions": passes * len(pt_list), "loop_ms": t["loop"],
                              "four_ms": t[4], "array_ms": t["array"]})
        print(f"  {passes:5d} passes: loop {t['loop']:9.2f} ms, four processes {t[4]:9.2f} ms", flush=True)
    out["processes_1000"] = [{"processes": n, "ms": t[n]} for n in (1, 2, 4, 8)]
    out["machine"]["other_programs_cores_max"] = r(max(log, default=0), 2)
    out["ping"], out["ping_date"] = old.get("ping", []), old.get("ping_date", old["machine"]["date"] if old else "")
    if "--ping" in sys.argv or not out["ping"]:
        try:
            ping = subprocess.run(["ping", "-c", "4", "cern.ch"], capture_output=True, text=True,
                                  timeout=30).stdout
        except (OSError, subprocess.TimeoutExpired) as e:
            ping = f"ping failed: {e}"
        out["ping"], out["ping_date"] = ping.strip().splitlines(), date.today().isoformat()
    write_json(OUT / "p13_overhead.json", out)
    return out


def cpu_name():
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def platform_text():
    rel = platform.release()
    return f"{platform.system()} {rel}" + (" (WSL2)" if "microsoft" in rel.lower() else "")


LAW = {}


def law_1000(times, loop_ms):
    """Amdahl's law on the same program run with 1, 2, 4 and 8 processes: f from
    the times on one and two, the times on four and eight predicted, then
    compared. Rounded ms first, as the slide shows them, then every step from
    the rounded numbers. `loop_ms`: the same 1000 passes as a loop with no
    process started (ProcessOverhead's last stop), a second timing of the work
    of one process; the law_alt_* numbers say what f would be with it."""
    t = {n: round(ms) for n, ms in times.items()}
    add("law_t1_ms", t[1], "ms", "1000 passes, the program with one process")
    add("law_t2_ms", t[2], "ms", "1000 passes, two processes")
    diff = add("law_diff_ms", t[1] - t[2], "ms", "one − two: half of the part that splits")
    split = add("law_split_ms", 2 * diff, "ms", "2 × the difference")
    rest = add("law_rest_ms", t[1] - split, "ms", "one − split")
    f = add("law_f", round(split / t[1], 3), "", "split ÷ one")
    add("law_12", 1 / ((1 - f) + f / 12), "", "law on 12 cores, from the rounded f")
    add("law_ceiling", 1 / (1 - f), "", "1 ÷ (1 − f), from the rounded f")
    rows = []
    for n in (4, 8):
        pred = add(f"law_pred_{n}_ms", rest + split / n, "ms", f"rest + split ÷ {n}")
        add(f"law_t{n}_ms", t[n], "ms", f"1000 passes, {n} processes, measured")
        longer = add(f"law_{n}_longer_pct", 100 * (t[n] / pred - 1), "%", "measured ÷ predicted − 1")
        add(f"law_speedup_{n}", t[1] / t[n], "", f"one ÷ {n} processes, measured")
        add(f"law_speedup_pred_{n}", t[1] / pred, "", f"one ÷ {n} processes, predicted")
        rows.append({"processes": n, "predicted_ms": r(pred, 1), "measured_ms": t[n],
                     "longer_pct": r(longer, 1), "speedup_predicted": r(t[1] / pred, 2),
                     "speedup_measured": r(t[1] / t[n], 2)})
    add("law_speedup_2", t[1] / t[2], "", "one ÷ two processes, measured")
    # the scatter of f: the loop of ProcessOverhead timed the same work without starting a process
    alt = round(loop_ms)
    add("law_alt_t1_ms", alt, "ms", "1000 passes as a loop, no process started (t1000_loop_ms)")
    add("law_alt_minus_t1_ms", alt - t[1], "ms", "the loop − the program with one process")
    a_split = add("law_alt_split_ms", 2 * (alt - t[2]), "ms", "2 × (loop − two processes)")
    a_rest = add("law_alt_rest_ms", alt - a_split, "ms", "loop − split")
    a_f = add("law_alt_f", round(a_split / alt, 3), "", "split ÷ loop")
    add("law_alt_ceiling", 1 / (1 - a_f), "", "1 ÷ (1 − f), from the rounded f")
    a_pred = add("law_alt_pred_8_ms", a_rest + a_split / 8, "ms", "rest + split ÷ 8")
    add("law_alt_8_longer_pct", 100 * (t[8] / a_pred - 1), "%", "measured ÷ predicted − 1")
    # AmdahlLaw draws the curve of the rounded f (the f of the slide); its value at the timed points
    points = []
    for n in (2, 4, 8):
        curve = add(f"law_curve_{n}", r(1 / ((1 - f) + f / n), 2), "", f"1 ÷ ((1 − f) + f ÷ {n}), from the rounded f")
        points.append({"processes": n, "speedup_measured": r(t[1] / t[n], 2), "speedup_curve": curve,
                       "used_for_f": n == 2})
    LAW.update({"passes": 1000, "times_ms": [{"processes": n, "ms": t[n]} for n in sorted(t)],
                "used_for_f": [1, 2], "split_ms": split, "rest_ms": rest, "f": f,
                "ceiling": r(1 / (1 - f), 1), "speedup_12": r(1 / ((1 - f) + f / 12), 2),
                "speedup_2": r(t[1] / t[2], 2), "tests": rows, "points": points,
                "marks": [{"cores": 12, "label": "a laptop"}, {"cores": 16384, "label": "a graphics card"}]})


def overhead_numbers(ov):
    if ov is None:
        add("overhead_missing", True, "", "p13_overhead.json not written yet: run --measure")
        return
    m = ov["machine"]
    add("measured_machine", f"{m['cpu']}, {m['logical_cores']} logical cores, {m['system']}, Python "
                            f"{m['python']}, start method {m['start_method']}, {m['date']}", "",
        "p13_overhead.json")
    add("t_loop_ms", r(ov["loop_ms"], 2), "ms", "the loop, one pass, smallest of five", brief="0.62")
    add("t_array_ms", r(ov["array_ms"], 4), "ms", "numpy sum, smallest of five", brief="0.014")
    add("t_four_started_ms", r(ov["four_started_ms"], 1), "ms", "Pool(4) started each time, one pass",
        brief="16.6")
    add("t_four_running_ms", r(ov["four_running_ms"], 2), "ms", "Pool(4) already running, one pass", brief="3.2")
    add("t_loop_per_row_ns", r(ov["loop_ms"] * 1e6 / 91583, 1), "ns", "loop ÷ 91 583")
    add("ratio_four_over_loop", r(ov["four_started_ms"] / ov["loop_ms"], 0), "", "four started ÷ loop",
        brief="27")
    add("ratio_loop_over_array", r(ov["loop_ms"] / ov["array_ms"], 0), "", "loop ÷ array", brief="44")
    p = {e["passes"]: e for e in ov["passes"]}
    t1, t4 = p[1000]["loop_ms"], p[1000]["four_ms"]
    add("t1000_loop_ms", r(t1, 0), "ms", "1000 passes, the loop, no process started", brief="623")
    add("t1000_four_ms", r(t4, 0), "ms", "1000 passes, four processes", brief="200")
    add("ratio_1000", round(t1) / round(t4), "", "loop ÷ four processes, measured", brief="3.1")
    law_1000({e["processes"]: e["ms"] for e in ov["processes_1000"]}, t1)
    cross = next((e for e in ov["passes"] if e["four_ms"] < e["loop_ms"]), None)
    add("four_faster_from_passes", cross["passes"] if cross else None, "passes",
        "the first measured point where four processes beat the loop")
    add("four_faster_from_additions", cross["additions"] if cross else None, "additions", "passes × 91 583")
    pings = [float(x) for x in re.findall(r"time=([\d.]+) ms", "\n".join(ov.get("ping", [])))]
    if pings:
        add("ping_cern_ms", r(statistics.fmean(pings), 1), "ms", "mean of four ping times to cern.ch",
            brief="46")
        add("ping_over_memory", round(statistics.fmean(pings) * 1e6 / 100), "", "ping ÷ 100 ns")
        add("one_request_all_rows_s", r(statistics.fmean(pings) / 1000 + CSV_BYTES / 12.5e6, 3), "s",
            "ping + 3 926 142 bytes ÷ 12.5 MB/s", brief="0.36")
        add("one_request_1gbit_s", r(statistics.fmean(pings) / 1000 + CSV_BYTES / 125e6, 3), "s",
            "ping + 3 926 142 bytes ÷ 125 MB/s", brief="0.08")
        add("one_request_per_row_min", r(91583 * statistics.fmean(pings) / 1000 / 60, 0), "min",
            "91 583 × ping")
    add("brief_46ms_per_row_s", round(91583 * 0.046), "s", "91 583 × 46 ms", brief="4213")
    add("brief_46ms_per_row_min", r(91583 * 0.046 / 60, 0), "min", "4213 s ÷ 60", brief="70")


# ---------------------------------------------------------------- a job on the data (JobToData)

def read_and_sum():
    """The job of JobToData's model: read D0_KPi.csv with the csv module and sum PT."""
    with open(CSV, newline="") as f:
        rows = csv.reader(f)
        col = next(rows).index("PT")
        total = 0.0
        for row in rows:
            total += float(row[col])
    return total


def measure_read():
    """--measure-read: the time of read_and_sum on this machine, the smallest of
    five on a quiet machine; writes p13_read.json (only this file)."""
    log = []
    t = rounds({"read_sum": read_and_sum}, log)["read_sum"]
    out = {"machine": {"cpu": cpu_name(), "logical_cores": os.cpu_count(), "system": platform_text(),
                       "python": platform.python_version(), "date": date.today().isoformat(),
                       "rule": "the smallest of five runs, in ms, on a quiet machine: a run is repeated when "
                               f"other programs used more than {QUIET:g} core during it",
                       "other_programs_cores_max": r(max(log, default=0), 2)},
           "job": "read lectures/workbook/docs/data/D0_KPi.csv with the csv module and sum the column PT "
                  "(read_and_sum in this script)",
           "file_bytes": CSV_BYTES, "read_sum_ms": t, "sum": read_and_sum()}
    write_json(OUT / "p13_read.json", out)
    return out


def job_to_data(ov):
    """JobToData: the data copied to one site and computed there, against the
    job sent to the sites that hold the data. The parts: round trips, bytes at
    the link's rate, and the computing at the measured rate of read_and_sum,
    split over the jobs. No queue: a site's queue is not modelled."""
    path = OUT / "p13_read.json"
    rd = json.loads(path.read_text()) if path.exists() else None
    script = REPO / "lectures/workbook/docs/data/root_to_csv.py"
    if rd is None:
        return None
    rate = rd["file_bytes"] / (rd["read_sum_ms"] / 1000)
    rtt = ping_ms(ov)
    add("job_read_sum_ms", r(rd["read_sum_ms"], 1), "ms", "read D0_KPi.csv and sum PT, the smallest of five "
        f"({rd['machine']['cpu']}, {rd['machine']['date']}; p13_read.json)")
    add("job_rate_mb_s", r(rate / 1e6, 0), "MB/s", "3 926 142 bytes ÷ the time to read and sum")
    add("job_script_bytes", script.stat().st_size, "bytes", "root_to_csv.py, the script that wrote the CSV")
    pb = 1e15
    add("job_pb_one_s", r(pb / rate, 0), "s", "1 PB ÷ the rate, one job")
    add("job_pb_one_days", r(pb / rate / 86400, 0), "days", "the same in days")
    add("job_pb_10000_min", r(pb / 10000 / rate / 60, 0), "min", "1 PB ÷ 10 000 jobs ÷ the rate")
    add("job_pb_copy_100g_h", r(pb * 8 / 100e9 / 3600, 1), "h", "1 PB × 8 ÷ 100 Gbit/s")
    add("job_script_100m_ms", r(script.stat().st_size * 8 / 100e6 * 1000, 2), "ms", "the script × 8 ÷ 100 Mbit/s")
    return {
        "model": "data to the job: round trip + size × 8 ÷ bandwidth + (size ÷ jobs) ÷ rate; job to the data: "
                 "round trip + script × 8 ÷ bandwidth + (size ÷ jobs) ÷ rate + round trip for the answer. "
                 "The jobs run side by side; no queue, no lost packets, no slow start",
        "round_trip_ms": rtt,
        "round_trip_source": f"`ping cern.ch` from Vilnius, the mean of four answers, {ov['ping_date']} "
                             "(p13_overhead.json)",
        "script": {"name": "root_to_csv.py", "bytes": script.stat().st_size,
                   "what": "the script that wrote D0_KPi.csv from the ROOT file"},
        "rate_bytes_per_s": rate,
        "rate_source": f"{rd['job']}: {rd['file_bytes']} bytes in {r(rd['read_sum_ms'], 1)} ms, "
                       f"{rd['machine']['cpu']}, {rd['machine']['date']} (p13_read.json)",
        "sizes": [{"id": "file", "label": "3.9 MB", "bytes": CSV_BYTES},
                  {"id": "tb", "label": "1 TB", "bytes": 10 ** 12},
                  {"id": "pb", "label": "1 PB", "bytes": 10 ** 15}],
        "mbit_stops": [100, 1000, 10_000, 100_000],
        "job_stops": [1, 10, 100, 1000, 10_000, 100_000],
        "grid_cores": 1_400_000,
        "grid_cores_source": NUM["grid_cores_storage"]["source"],
    }


# ---------------------------------------------------------------- the route and the memory levels

def ping_ms(ov):
    pings = [float(x) for x in re.findall(r"time=([\d.]+) ms", "\n".join((ov or {}).get("ping", [])))]
    return round(statistics.fmean(pings)) if pings else None


def route(ov):
    """PacketRoute: what the drawing and the two sliders need. The model: one
    wait of a round trip, then the bytes at the link's full rate."""
    stops = [k * 10 ** e for e in range(1, 6) for k in (1, 2, 5) if k * 10 ** e <= 100_000]
    return {
        "model": "time = round trip + size × 8 ÷ bandwidth: one wait, then the bytes at the full rate; "
                 "no slow start, no lost packets",
        "near": "Vilnius", "far": "CERN", "km": NUM["vilnius_cern_km"]["value"],
        "routers_drawn": 3,
        "routers_note": "drawing only: how many diamonds stand on the line. No router was counted; the recorded "
                        "ping (p13_overhead.json, ttl=48) does not give their number",
        "far_label": "info.cern.ch · the address of the first website",
        "far_label_sources": [NUM["web_info_cern"]["source"]],
        # 16.45 ms, written 16.5 on the slides (half away from zero, on the decimal number)
        "light_round_trip_ms": float(Decimal(str(NUM["light_round_trip_ms"]["value"])).quantize(
            Decimal("0.1"), rounding=ROUND_HALF_UP)),
        "round_trip_measured_ms": ping_ms(ov),
        "round_trip_max_ms": 300, "round_trip_step_ms": 0.5,
        "packet_bytes": 1500,
        "files": [{"id": "file", "label": "3.9 MB", "bytes": CSV_BYTES, "rows": NUM["rows"]["value"]},
                  {"id": "tb", "label": "1 TB", "bytes": 10 ** 12}],
        "mbit_stops": stops,
    }


def memory_levels(ov):
    """MemoryScale on this week's slide: the levels of week 2's file, and as the
    row apart the round trip to CERN measured for this week (p13_overhead.json)."""
    src = OUT / "p02_memory.json"
    ms = ping_ms(ov)
    if not src.exists() or ms is None:
        return None
    week2 = json.loads(src.read_text())
    return {
        "levels": [{k: v for k, v in level.items() if k != "note"} for level in week2["levels"]],
        "apart": {"name": "Another computer", "sub": "Vilnius–CERN and back", "seconds": ms / 1000,
                  "size_text": "holds nothing: a link",
                  "source": f"`ping cern.ch`, the mean of four answers, {ov['ping_date']} (p13_overhead.json)"},
        "note": "levels: lectures/content/data2027/p02_memory.json (figures/src/data2027/"
                "p2_02_inside_a_computer.py)",
    }


# ---------------------------------------------------------------- output

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=False)
        f.write("\n")


def fmtv(v):
    if isinstance(v, float):
        return f"{v:.6g}" if abs(v) < 1e6 else f"{v:.6f}".rstrip("0").rstrip(".")
    if isinstance(v, list):
        return "[" + ", ".join(fmtv(x) for x in v[:8]) + (", …]" if len(v) > 8 else "]")
    return str(v).replace("|", "\\|")


def write_doc(ov):
    lines = ["# P13 · From a Laptop to the Grid: the numbers", "",
             "Written by `figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py` (do not edit by hand).",
             "Brief: `docs/superpowers/specs/2027-briefs/P13-13-from-a-laptop-to-the-grid.md`.", "",
             "```bash",
             "~/micromamba/envs/figures/bin/python -I figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py",
             "```", "",
             "Window and sidebands are P11's (1841–1889; 1816–1836 and 1894–1914 MeV/c²), a candidate in a",
             "region when lo ≤ M < hi. N_bkg is rounded to whole candidates first; every ratio is computed",
             "from the rounded counts.", ""]
    if ov:
        m = ov["machine"]
        lines += ["## The machine of the times", "",
                  f"{m['cpu']}, {m['logical_cores']} logical cores, {m['system']}, Python {m['python']}, "
                  f"start method `{m['start_method']}`, NumPy {m['numpy']}, measured {m['date']}; other programs "
                  f"used at most {m['other_programs_cores_max']} of the cores while a time was taken. Each time "
                  "is the smallest of five. These stand in for the lecturer's laptop until `--measure` is run "
                  "there.", ""]
    lines += ["## Numbers that differ from the brief", "", "| Name | Brief | Computed | How |", "|--|--|--|--|"]
    for k, e in NUM.items():
        if e.get("agrees") is False:
            lines.append(f"| `{k}` | {e['brief']} | {fmtv(e['value'])} | {e['how']} |")
    lines += ["", "## Every number", "", "| Name | Value | Unit | How | Brief |", "|--|--|--|--|--|"]
    for k, e in NUM.items():
        if "quote" in e:
            continue
        lines.append(f"| `{k}` | {fmtv(e['value'])} | {e['unit']} | {e['how']} | {e.get('brief', '')} |")
    lines += ["", "## Published facts (quoted line on the cached source)", "",
              "| Name | Quoted | Source |", "|--|--|--|"]
    for k, e in NUM.items():
        if "quote" in e:
            lines.append(f"| `{k}` | \"{e['quote']}\" | {e['source']} |")
    lines += ["", "## Sources and files", "", "| Key | Address | Bytes | SHA-256 |", "|--|--|--|--|"]
    for k, e in DATASETS.items():
        lines.append(f"| {k} | {e['address']} | {e['bytes']} | `{e['sha256']}` |")
    lines.append("")
    DOC.parent.mkdir(parents=True, exist_ok=True)
    DOC.write_text("\n".join(lines), encoding="utf-8")


def main():
    m, pt_list, tau, first = read_csv()
    ov_path = OUT / "p13_overhead.json"
    if "--measure" in sys.argv:
        print("measuring (each time the smallest of five) ...", flush=True)
        measure(pt_list, json.loads(ov_path.read_text()) if ov_path.exists() else {})
    if "--measure-read" in sys.argv:
        print("timing the read and the sum (the smallest of five) ...", flush=True)
        measure_read()
    ov = json.loads(ov_path.read_text()) if ov_path.exists() else None
    cuts, c0 = lecture(m, pt_list, tau, first)
    mass_hist, pt_hist, pt_shown = histograms(m, pt_list)
    sources()
    rates_numbers()
    overhead_numbers(ov)
    taxi()
    trigger = {
        "window": list(WINDOW), "sidebands": [list(SB_LO), list(SB_HI)], "scale": SCALE,
        "rule": "N_bkg = sidebands × 48 ÷ 40 rounded to whole candidates; every ratio from the rounded counts",
        "z_rule": "z = N_sig ÷ √(N_bkg + (1.2 × √sidebands)²); err_sig = √(window + (1.2 × √sidebands)²)",
        "marks": [{"cut": NUM[f"mark_{k}"]["value"], "label": label} for k, label in
                  (("smallest_err", "smallest ±"), ("largest_z", "largest z"),
                   ("purest", "purest"))],
        "rows": 91583, "n_sig_all": c0["n_sig"], "n_bkg_all": c0["n_bkg"],
        "cuts": [{"cut": c, **{k: (round(v, 6) if isinstance(v, float) else v) for k, v in cuts[c].items()}}
                 for c in sorted(cuts)],
        "mass_hist": mass_hist,
        "pt_hist": pt_shown,
    }
    write_json(OUT / "p13_d0_trigger.json", trigger)
    write_json(OUT / "p13_trigger_rates.json", trigger_rates())
    write_json(OUT / "p13_pt.json", pt_hist)
    if LAW:
        write_json(OUT / "p13_amdahl.json", {"machine": ov["machine"], **LAW})
    write_json(OUT / "p13_cards.json", {
        "what": "the first 32 digits of π, one per card of the room",
        "cards": NUM["cards_32"]["value"], "sum": NUM["cards_sum_32"]["value"]})
    write_json(OUT / "p13_route.json", route(ov))
    jobs = job_to_data(ov)
    if jobs:
        write_json(OUT / "p13_jobs.json", jobs)
    memory = memory_levels(ov)
    if memory:
        write_json(OUT / "p13_memory.json", memory)
    meta = {"week": "P13 · From a Laptop to the Grid",
            "script": "figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py", "opened": OPENED}
    write_json(OUT / "p13.json", {"meta": meta, "datasets": DATASETS, "numbers": NUM})
    write_doc(ov)
    bad = [k for k, e in NUM.items() if e.get("agrees") is False]
    for k in NUM:
        e = NUM[k]
        if "quote" not in e and not isinstance(e["value"], list):
            flag = "  ≠ brief " + str(e["brief"]) if k in bad else ""
            print(f"{k:32s} {fmtv(e['value']):>24} {e['unit']}{flag}")
    print(f"{len(NUM)} numbers, {len(bad)} differ from the brief")


if __name__ == "__main__":
    main()
