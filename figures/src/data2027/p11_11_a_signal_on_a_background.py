#!/usr/bin/env python3
"""Every number of week P11, "A Signal on a Background, and How a Collaboration
Checks It" (brief docs/superpowers/specs/2027-briefs/P11-11-a-signal-on-a-background.md).

Run with the canonical environment, from anywhere:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p11_11_a_signal_on_a_background.py

Reads
  * lectures/workbook/docs/data/D0_KPi.csv: the four filled columns of the LHCb
    masterclass file of CERN Open Data record 401, written by
    lectures/workbook/docs/data/root_to_csv.py (uproot) from MasterclassData.root.
    Its SHA-256 is checked. On 17 Dec 2026 a fresh conversion of the ROOT file
    whose SHA-256 is ROOT_SHA (uproot 5.7.7) gave this CSV byte for byte.
  * ~/claude_sessions/data-cache/course2027/opendata-401/MasterclassData.root,
    if present (fetched from the record's public address; SHA-256 checked).
  * ~/claude_sessions/data-cache/course2027/opendata-545/Dimuon_DoubleMu.csv
    (CMS, record 545), fetched into the cache if missing; SHA-256 checked once
    recorded. Without it the J/psi numbers are written as UNVERIFIED.

Writes (lectures/content/data2027/)
  p11.json             name -> {value, unit, how[, brief, agrees, source, quote]}
  p11_candidates.json  CandidateCount: counts per 1 MeV/c^2 at each stop, the
                       915 blocks of 100 rows (their three counts, and their
                       counts in 14 bars of 8 MeV/c^2)
  p11_peak.json        PeakFit and PeakValley: the 45 counts, both best fits
                       with their +-; variants: the cross-check's five fits,
                       each with its own bins
  p11_bumps.json       BumpHunt: the line's 45 values, the seed, the first 100
                       draws (their 45 counts and their largest z)
  p11_closure.json     ClosureTest: 200 seeded samples per planted yield and
                       both procedures' fits (as fixed: with the fitted line's
                       a and b, so the demo draws the fit it reports);
                       two_widths: the same with a peak of two widths planted
  p11_selections.json  SelectionScan: the 120 selections of slide "The Fitted Mass
                       Under 120 Selections of Rows", each its 45 counts and fit
  p11_tail.json        GaussianAreas, tail mode: seen − expected with background
                       alone (centre 0, its width) and the excess marked, from
                       the first 100 rows

Deterministic: fixed seeds, no clock, no network unless a cache file is missing.
"""
import hashlib
import json
import math
import sys
import urllib.request
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import curve_fit

REPO = Path(__file__).resolve().parents[3]
CSV = REPO / "lectures/workbook/docs/data/D0_KPi.csv"
OUT = REPO / "lectures/content/data2027"
CACHE = Path.home() / "claude_sessions/data-cache/course2027"

CSV_SHA = "25c3c97299ea844f27308fde20a00ecaa87580868f3c767d7ade5621c1505136"
ROOT_URL = "https://opendata.cern.ch/record/401/files/MasterclassData.root"
ROOT_SHA = "8694a2ed518472b02994629154de3077fdff4aef1065691fa13ae9f6b23b039b"
ROOT_BYTES = 1289541
ROOT_CACHE = CACHE / "opendata-401/MasterclassData.root"
DIMUON_URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
DIMUON_CACHE = CACHE / "opendata-545/Dimuon_DoubleMu.csv"
DIMUON_SHA = None          # filled in once the file was fetched (see below)

# Published numbers, each opened on 17 Dec 2026 (address and quoted line).
PDG_D0_MASS, PDG_D0_MASS_ERR = 1864.84, 0.04      # MeV, PDG 2026, OUR FIT
PDG_D0_MASS_ERR_2024 = 0.05                       # the design's edition (2024)
PDG_D0_TAU_FS = 410.3                             # 1e-15 s, PDG 2026, OUR AVERAGE
PDG_K_MASS = 493.677                              # MeV, PDG 2026, OUR FIT
PDG_PI_MASS = 139.57039                           # MeV, PDG 2026, OUR FIT
HBAR_EV_S = 6.582119569e-16                       # eV s, CODATA 2022

WINDOW = (1841.0, 1889.0)
SB_LO = (1816.0, 1836.0)
SB_HI = (1894.0, 1914.0)
SCALE = (WINDOW[1] - WINDOW[0]) / ((SB_LO[1] - SB_LO[0]) + (SB_HI[1] - SB_HI[0]))  # 1.2
LO, HI, BW = 1820.0, 1910.0, 2.0
REF = 1865.0

NUM = {}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(dst.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "course-data-script"})
    with urllib.request.urlopen(req, timeout=300) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    tmp.rename(dst)


def r(v, nd):
    """Round to nd decimals; ints stay ints."""
    if isinstance(v, (int, np.integer)):
        return int(v)
    return round(float(v), nd)


def add(name, value, unit, how, brief=None, **extra):
    """One number. `brief` is the brief's value as written (a string); agrees
    is judged by rounding `value` to the brief's decimals."""
    e = {"value": value, "unit": unit, "how": how}
    if brief is not None:
        e["brief"] = brief
        e["agrees"] = agrees(value, brief)
    e.update(extra)
    NUM[name] = e


def agrees(value, brief):
    b = brief.replace("−", "-").replace(" ", "").replace(" ", "").replace("%", "")
    try:
        bv = float(b)
    except ValueError:
        return None
    if "e" in b.lower():
        mant = b.lower().split("e")[0]
        nd = len(mant.split(".")[1]) if "." in mant else 0
        exp = int(b.lower().split("e")[1])
        return round(value / 10 ** exp, nd) == round(bv / 10 ** exp, nd)
    nd = len(b.split(".")[1]) if "." in b else 0
    return abs(round(float(value), nd) - bv) < 10 ** (-nd) / 2 + 1e-9


# --- counting ------------------------------------------------------------------

def inside(m, lo, hi):
    return (m >= lo) & (m < hi)


def regions(m):
    nl = int(inside(m, *SB_LO).sum())
    nw = int(inside(m, *WINDOW).sum())
    nu = int(inside(m, *SB_HI).sum())
    return nl, nw, nu


def count(m, window=WINDOW, scale=SCALE):
    nl = int(inside(m, *SB_LO).sum())
    nu = int(inside(m, *SB_HI).sum())
    nw = int(inside(m, *window).sum())
    nb = (nl + nu) * scale
    ns = nw - nb
    nb_err = scale * math.sqrt(nl + nu)
    ns_err = math.sqrt(nw + nb_err ** 2)
    # z: the excess over what it scatters by with background alone: the window's
    # own sqrt(N_bkg) and the +- of N_bkg, in squares. z_exact: N_bkg without a +-.
    z = ns / math.sqrt(nb + nb_err ** 2) if nb > 0 else float("nan")
    z_exact = ns / math.sqrt(nb) if nb > 0 else float("nan")
    return dict(nl=nl, nu=nu, nw=nw, nb=nb, ns=ns, z=z, z_exact=z_exact, nb_err=nb_err,
                ns_err=ns_err)


# --- the fit ------------------------------------------------------------------

def gauss_line(x, n_sig, mu, sigma, a, b, bw=BW):
    return n_sig * bw / (sigma * math.sqrt(2 * math.pi)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2) \
        + a * (x - REF) + b


def hist(m, lo=LO, hi=HI, bw=BW):
    edges = np.arange(lo, hi + 1e-9, bw)
    n, _ = np.histogram(m, bins=edges)
    return 0.5 * (edges[:-1] + edges[1:]), n


def fit_peak(x, n, bw=BW, p0=None, model="gauss_line"):
    err = np.sqrt(np.maximum(n, 1))
    if model == "gauss_line":
        f = lambda x, N, mu, s, a, b: gauss_line(x, N, mu, s, a, b, bw)
        p0 = p0 or [0.23 * n.sum(), REF, 8.0, 0.0, float(n[:5].mean())]
    elif model == "gauss_only":
        f = lambda x, N, mu, s: gauss_line(x, N, mu, s, 0.0, 0.0, bw)
        p0 = p0 or [float(n.sum()), REF, 30.0]
    elif model == "gauss_parabola":
        f = lambda x, N, mu, s, a, b, c: gauss_line(x, N, mu, s, a, b, bw) + c * (x - REF) ** 2
        p0 = p0 or [0.23 * n.sum(), REF, 8.0, 0.0, float(n[:5].mean()), 0.0]
    elif model == "two_gauss":
        def f(x, N, mu, s1, s2, frac, a, b):
            g = lambda s: bw / (s * math.sqrt(2 * math.pi)) * np.exp(-0.5 * ((x - mu) / s) ** 2)
            return N * (frac * g(s1) + (1 - frac) * g(s2)) + a * (x - REF) + b
        p0 = p0 or [0.23 * n.sum(), REF, 5.0, 10.0, 0.3, 0.0, float(n[:5].mean())]
    p, c = curve_fit(f, x, n, p0=p0, sigma=err, absolute_sigma=True, maxfev=50000,
                     ftol=1e-12, xtol=1e-12, gtol=1e-12)
    pulls = (n - f(x, *p)) / err
    return dict(p=p, e=np.sqrt(np.diag(c)), pulls=pulls, chi2=float((pulls ** 2).sum()),
                ndf=len(x) - len(p), f=f)


def pull_counts(pulls):
    a = np.abs(pulls)
    return int((a <= 1).sum()), int((a <= 2).sum())


def main():
    np.seterr(all="ignore")
    OUT.mkdir(parents=True, exist_ok=True)

    # ---------------------------------------------------------------- data sets
    csv_sha = sha256(CSV)
    if csv_sha != CSV_SHA:
        sys.exit(f"{CSV}: sha256 {csv_sha} != {CSV_SHA}")
    datasets = {}
    raw = CSV.read_bytes()
    lines = raw.decode().splitlines()
    datasets["lhcb-d0-401-csv"] = dict(
        file="lectures/workbook/docs/data/D0_KPi.csv", bytes=len(raw), rows=len(lines) - 1,
        sha256=csv_sha, header=lines[0], first_row=lines[1],
        made_by="lectures/workbook/docs/data/root_to_csv.py from MasterclassData.root")
    root_status = "not in the cache"
    if not ROOT_CACHE.exists():
        try:
            fetch(ROOT_URL, ROOT_CACHE)
        except Exception as exc:                              # network: record, go on
            root_status = f"fetch failed: {type(exc).__name__}"
    if ROOT_CACHE.exists():
        s = sha256(ROOT_CACHE)
        if s != ROOT_SHA:
            sys.exit(f"{ROOT_CACHE}: sha256 {s} != {ROOT_SHA}")
        root_status = "fetched into the cache, sha256 checked"
    datasets["lhcb-d0-401-root"] = dict(address=ROOT_URL, bytes=ROOT_BYTES, sha256=ROOT_SHA,
                                        cache=str(ROOT_CACHE.relative_to(Path.home())),
                                        status=root_status)

    tab = np.loadtxt(CSV, delimiter=",", skiprows=1)
    m, pt, tau, ip = tab.T
    N = len(m)

    # ---------------------------------------------------------------- 1.1 the file
    add("file.rows", N, "rows", "data lines of D0_KPi.csv", "91583")
    add("file.bytes", len(raw), "bytes", "size of D0_KPi.csv", "3926142")
    add("file.tau_minus100", int((tau == -100).sum()), "rows", "rows with TAU == -100.0", "49")
    add("file.nan", int(np.isnan(tab).sum()), "values", "NaN anywhere in the four columns", "0")
    add("file.row_verbatim", lines[1], "", "the first data line of the CSV, as written",
        "1880.649,3000.9534,0.00041271152,1299.1675")
    add("m.min", r(m.min(), 4), "MeV/c^2", "minimum of M", "1766.2")
    add("m.max", r(m.max(), 4), "MeV/c^2", "maximum of M", "2453.7")
    out3 = np.sort(m[~inside(m, 1808, 1920)])
    add("m.outside_1808_1920", [r(v, 4) for v in out3], "MeV/c^2",
        "the rows outside 1808 <= M < 1920", "1766.2096, 1920.3453, 2453.6584")
    add("m.n_1815_1915", int(inside(m, 1815, 1915).sum()), "rows", "1815 <= M < 1915", "91244")
    add("m.n_outside_1815_1915", int(N - inside(m, 1815, 1915).sum()), "rows",
        "rows - n(1815..1915)", "339")
    add("m.n_1820_1910", int(inside(m, 1820, 1910).sum()), "rows", "the fit's range", "84680")
    add("m.n_1816_1914", int(inside(m, 1816, 1914).sum()), "rows", "1816 <= M < 1914", "90120")
    e25 = np.arange(1812, 1918.0001, 0.25)
    h25, _ = np.histogram(m, e25)
    at = lambda v: int(h25[int(round((v - 1812) / 0.25))])
    add("edge.per0p25_at_1814.0", at(1814.0), "rows per 0.25 MeV/c^2", "bin [1814.00, 1814.25)", "12")
    add("edge.per0p25_at_1816.25", at(1816.25), "rows per 0.25 MeV/c^2", "bin [1816.25, 1816.50)", "180")
    add("edge.per0p25_at_1914.25", at(1914.25), "rows per 0.25 MeV/c^2", "bin [1914.25, 1914.50)", "150")
    add("edge.per0p25_at_1915.5", at(1915.5), "rows per 0.25 MeV/c^2", "bin [1915.50, 1915.75)", "16")

    # ---------------------------------------------------------------- counting
    first = {k: count(m[:k]) for k in (50, 60, 70, 100, 150, 200, 300, 500, 1000, 1500, 3000, 10000, 30000)}
    allc = count(m)
    c100, c200 = first[100], first[200]
    add("first100.lower_sb", c100["nl"], "rows", "first 100 rows in 1816-1836", "17")
    add("first100.window", c100["nw"], "rows", "first 100 rows in 1841-1889", "57")
    add("first100.upper_sb", c100["nu"], "rows", "first 100 rows in 1894-1914", "17")
    add("first100.other", 100 - c100["nl"] - c100["nw"] - c100["nu"], "rows", "100 - the three", "9")
    add("first100.N_bkg", r(c100["nb"], 4), "candidates", "(17 + 17) x 48/40", "40.8")
    add("first100.N_sig", r(c100["ns"], 4), "candidates", "57 - 40.8", "16.2")
    add("first100.sqrt_N_bkg", r(math.sqrt(c100["nb"]), 4), "", "sqrt(40.8)", "6.39")
    add("first100.z", r(c100["z"], 4), "", "N_sig / sqrt(N_bkg + its +- squared) = 16.2 / sqrt(40.8 + 7.0^2)", "1.7")
    add("first100.z_exact", r(c100["z_exact"], 4), "", "N_sig / sqrt(N_bkg), the background without a +-", "2.5")
    add("bkg_density_first100", r((c100["nl"] + c100["nu"]) / 40, 4), "rows per MeV/c^2", "34 / 40", "0.85")
    add("first200.window", c200["nw"], "rows", "", "120")
    add("first200.lower_sb", c200["nl"], "rows", "", "33")
    add("first200.upper_sb", c200["nu"], "rows", "", "28")
    add("first200.N_bkg", r(c200["nb"], 4), "candidates", "61 x 1.2", "73.2")
    add("first200.N_sig", r(c200["ns"], 4), "candidates", "120 - 73.2", "46.8")
    add("first200.z", r(c200["z"], 4), "", "46.8 / sqrt(73.2 + 9.4^2)", "3.7")
    add("first200.z_exact", r(c200["z_exact"], 4), "", "46.8 / sqrt(73.2)", "5.5")
    for k, bz in ((50, "3.1"), (60, "3.5"), (70, "2.2"), (150, "3.4"), (300, "4.6")):
        add(f"first{k}.z", r(first[k]["z"], 4), "", f"z of the first {k} rows", bz)
    for k, bs in ((500, ("307", "181.2", "125.8", "6.3")), (1500, ("895", "548.4", "346.6", "10.0"))):
        c = first[k]
        add(f"first{k}.window", c["nw"], "rows", "", bs[0])
        add(f"first{k}.N_bkg", r(c["nb"], 4), "candidates", "", bs[1])
        add(f"first{k}.N_sig", r(c["ns"], 4), "candidates", "", bs[2])
        add(f"first{k}.z", r(c["z"], 4), "", "", bs[3])
    add("all.window", allc["nw"], "rows", "all rows in 1841-1889", "55112")
    add("all.sidebands", allc["nl"] + allc["nu"], "rows", "all rows in both sidebands", "27814")
    add("all.N_bkg", r(allc["nb"], 4), "candidates", "27 814 x 1.2", "33376.8")
    add("all.N_sig", r(allc["ns"], 4), "candidates", "55 112 - 33 376.8", "21735")
    add("all.N_sig_share", r(100 * allc["ns"] / N, 3), "% of the rows", "21 735 / 91 583", "23.7")
    add("all.z", r(allc["z"], 4), "", "21 735 / sqrt(33 377 + 200.1^2)", "80")
    add("all.z_exact", r(allc["z_exact"], 4), "", "21 735 / sqrt(33 376.8)", "119")
    add("all.upper_sb_share", r(100 * allc["nu"] / N, 3), "% of the rows", "upper sideband / rows", "15")

    # the +- of the expected background and of the yield
    add("first100.N_bkg_err", r(c100["nb_err"], 4), "candidates", "1.2 x sqrt(34)", "7.0")
    add("first100.sb_sqrt", r(math.sqrt(c100["nl"] + c100["nu"]), 4), "", "sqrt(34)", "5.8")
    add("first100.N_bkg_err_sq", r(c100["nb_err"] ** 2, 4), "", "1.2^2 x 34", "49.0")
    add("first100.sqrt_window", r(math.sqrt(c100["nw"]), 4), "", "sqrt(57)", "7.5")
    add("first100.N_sig_err", r(c100["ns_err"], 4), "candidates", "sqrt(57 + 1.2^2 x 34)", "10.3")
    add("first100.sb_low_scaled", r(1.2 * 28.2, 4), "candidates", "1.2 x (34 - 5.8), as on the slide", "33.8")
    add("first100.sb_high_scaled", r(1.2 * 39.8, 4), "candidates", "1.2 x (34 + 5.8), as on the slide", "47.8")
    add("first100.sqrt_bkg_plus_err", r(math.sqrt(c100["nb"] + c100["nb_err"] ** 2), 4), "",
        "sqrt(40.8 + 49.0)", "9.5")
    p_pois = float(stats.poisson.sf(c100["nw"] - 1, c100["nb"]))
    add("first100.poisson_tail", r(p_pois, 6), "", "P(n >= 57 | Poisson mean 40.8)", "0.0095")
    add("first100.poisson_z", r(float(stats.norm.isf(p_pois)), 4), "", "norm.isf of that tail", "2.35")
    # the same with the 34 sideband rows counted too: of the 91 rows in window and
    # sidebands, each lies in the window with chance 48 / 88 when all are background
    p_bin = float(stats.binom.sf(c100["nw"] - 1, c100["nw"] + c100["nl"] + c100["nu"], 48 / 88))
    add("first100.binomial_tail", r(p_bin, 6), "", "P(57 or more of 91 | chance 48 / 88)")
    add("first100.binomial_z", r(float(stats.norm.isf(p_bin)), 4), "", "norm.isf of that tail")
    add("first200.N_sig_err", r(c200["ns_err"], 4), "candidates", "sqrt(120 + 1.2^2 x 61)", "14.4")
    add("first200.N_bkg_err", r(c200["nb_err"], 4), "candidates", "1.2 x sqrt(61)", "9.4")
    add("first200.N_bkg_err_sq", r(c200["nb_err"] ** 2, 4), "", "1.2^2 x 61", "87.8")
    add("first1500.N_bkg_err", r(first[1500]["nb_err"], 4), "candidates", "", "25.7")
    add("first1500.N_sig_err", r(first[1500]["ns_err"], 4), "candidates", "", "39.4")
    add("all.N_bkg_err", r(allc["nb_err"], 4), "candidates", "1.2 x sqrt(27 814)", "200.1")
    add("all.N_sig_err", r(allc["ns_err"], 4), "candidates", "sqrt(55 112 + 200.1^2)", "309")

    # D6: a window 1840-1890 that ends on bin edges (sidebands unchanged, x 50/40)
    for k, bs in ((100, ("59", "42.5", "1.7")), (200, ("122", "76.2", "3.5")),
                  (1500, ("917", "571.2", "9.6")), (N, ("56577", "34767.5", "78"))):
        c = count(m[:k], window=(1840.0, 1890.0), scale=50 / 40)
        tag = "all" if k == N else f"first{k}"
        add(f"D6.{tag}.window", c["nw"], "rows", "window 1840-1890", bs[0])
        add(f"D6.{tag}.N_bkg", r(c["nb"], 4), "candidates", "sidebands x 50/40", bs[1])
        add(f"D6.{tag}.z", r(c["z"], 4), "", "", bs[2])

    # blocks of 100 rows (D1, slide 15, slide 18)
    nblk = N // 100
    blocks = [count(m[i * 100:(i + 1) * 100]) for i in range(nblk)]
    bz = np.array([b["z"] for b in blocks])
    bns = np.array([b["ns"] for b in blocks])
    bnb = np.array([b["nb"] for b in blocks])
    add("blocks100.n", nblk, "blocks", "rows // 100", "915")
    add("blocks100.z_median", r(np.median(bz), 4), "", "median z of the 915 blocks", "2.7")
    add("blocks100.z_p16", r(np.quantile(bz, 0.16), 4), "", "z: 16th percentile (the central 68%: two in three)", "1.4")
    add("blocks100.z_p84", r(np.quantile(bz, 0.84), 4), "", "z: 84th percentile", "4.1")
    add("blocks100.z_ge3_pct", r(100 * (bz >= 3).mean(), 3), "%", "share of blocks with z >= 3", "38.6")
    add("blocks100.z_ge3", int((bz >= 3).sum()), "of 915", "blocks with z >= 3", "353")
    add("blocks100.z_min", r(bz.min(), 4), "", "")
    add("blocks100.z_max", r(bz.max(), 4), "", "")
    add("blocks100.z_ge5_pct", r(100 * (bz >= 5).mean(), 3), "%", "share of blocks with z >= 5", "6.3")
    add("blocks100.N_bkg_min", r(bnb.min(), 4), "candidates", "", "18.0")
    add("blocks100.N_bkg_max", r(bnb.max(), 4), "candidates", "", "56.4")
    add("blocks100.N_bkg_mean", r(bnb.mean(), 4), "candidates", "", "36.4")
    add("blocks100.N_bkg_scatter", r(bnb.std(ddof=1), 4), "candidates", "standard deviation, ddof=1", "5.7")
    add("blocks100.N_sig_min", r(bns.min(), 4), "candidates", "", "-9.4")
    add("blocks100.N_sig_max", r(bns.max(), 4), "candidates", "", "58.8")
    add("blocks100.N_sig_mean", r(bns.mean(), 4), "candidates", "", "23.7")
    add("blocks100.N_sig_scatter", r(bns.std(ddof=1), 4), "candidates", "standard deviation, ddof=1", "10.4")
    add("blocks100.N_sig_p16", r(np.quantile(bns, 0.16), 4), "candidates", "16th percentile", "13.8")
    add("blocks100.N_sig_p84", r(np.quantile(bns, 0.84), 4), "candidates", "84th percentile", "33.8")
    add("blocks100.N_sig_below0", int((bns < 0).sum()), "blocks", "", "12")
    for i, bs in zip(range(1, 6), (("63", "32.4", "30.6", "3.6"), ("62", "37.2", "24.8", "2.7"),
                                   ("64", "33.6", "30.4", "3.5"), ("61", "37.2", "23.8", "2.6"),
                                   ("59", "36.0", "23.0", "2.6"))):
        b = blocks[i]
        add(f"block{i + 1}.window", b["nw"], "rows", f"rows {i * 100 + 1}-{i * 100 + 100}", bs[0])
        add(f"block{i + 1}.N_bkg", r(b["nb"], 4), "candidates", "", bs[1])
        add(f"block{i + 1}.N_sig", r(b["ns"], 4), "candidates", "", bs[2])
        add(f"block{i + 1}.z", r(b["z"], 4), "", "", bs[3])
    sb2 = np.array([b["nl"] + b["nu"] for b in blocks])
    add("blocks100.sidebands_mean", r(sb2.mean(), 4), "rows", "both sidebands per block of 100", "30.4")
    add("blocks100.sidebands_scatter", r(sb2.std(ddof=1), 4), "rows", "ddof=1", "4.8")
    add("blocks100.sidebands_sqrt_mean", r(math.sqrt(sb2.mean()), 4), "", "", "5.5")
    add("blocks100.sidebands_within_root_pct",
        r(100 * (np.abs(sb2 - sb2.mean()) <= math.sqrt(sb2.mean())).mean(), 3), "%",
        "share within mean +- sqrt(mean)", "76")

    # slide 18
    add("z_growth.sqrt_ratio", r(math.sqrt(N / 1500), 4), "", "sqrt(91 583 / 1500)", "7.8")
    add("z_growth.product_rounded", r(10.0 * 7.8, 4), "", "10.0 x 7.8 as on the slide", "78")
    add("z_growth.product_exact", r(first[1500]["z"] * math.sqrt(N / 1500), 4), "",
        "z(1500) x sqrt(N/1500), unrounded")

    # slide 4: the first 100 rows in 14 bins of 8 MeV/c^2 from 1808
    h8, _ = np.histogram(m[:100], np.arange(1808, 1920.001, 8))
    add("first100.hist8", [int(v) for v in h8], "rows per 8 MeV/c^2", "14 bins from 1808",
        "1, 4, 9, 6, 4, 9, 16, 10, 12, 5, 10, 5, 7, 2")
    add("first100.hist8_sum", int(h8.sum()), "rows", "rows of the 100 inside 1808-1920")

    # slide 8: bin 1860-1862 in 61 blocks of 1500 rows
    k8 = np.array([int(inside(m[i * 1500:(i + 1) * 1500], 1860, 1862).sum()) for i in range(N // 1500)])
    mu8 = k8.mean()
    add("sqrtn.blocks", N // 1500, "blocks", "rows // 1500", "61")
    add("sqrtn.first_block", int(k8[0]), "rows", "first 1500 rows, 1860-1862", "64")
    add("sqrtn.first_block_sqrt", r(math.sqrt(k8[0]), 4), "", "sqrt(64)", "8.0")
    add("sqrtn.mean", r(mu8, 4), "rows", "mean of the 61 counts", "56.1")
    add("sqrtn.sqrt_mean", r(math.sqrt(mu8), 4), "", "", "7.5")
    add("sqrtn.within", int((np.abs(k8 - mu8) <= math.sqrt(mu8)).sum()), "of 61",
        "counts within mean +- sqrt(mean)", "40")
    add("sqrtn.min", int(k8.min()), "rows", "", "40")
    add("sqrtn.max", int(k8.max()), "rows", "", "69")
    add("sqrtn.scatter", r(k8.std(ddof=1), 4), "rows", "ddof=1", "6.8")
    add("sqrtn.band_top", r(mu8 + math.sqrt(mu8), 4), "rows", "mean + sqrt(mean)", "63.6")

    # slide 16: upper sideband in 305 blocks of 300 rows
    k16 = np.array([int(inside(m[i * 300:(i + 1) * 300], *SB_HI).sum()) for i in range(N // 300)])
    mu16 = k16.mean()
    add("bkgonly.blocks", N // 300, "blocks", "rows // 300", "305")
    add("bkgonly.mean", r(mu16, 4), "rows", "upper sideband per block of 300", "43.6")
    add("bkgonly.scatter", r(k16.std(ddof=1), 4), "rows", "ddof=1", "6.4")
    add("bkgonly.sqrt_mean", r(math.sqrt(mu16), 4), "", "", "6.6")
    add("bkgonly.within", int((np.abs(k16 - mu16) <= math.sqrt(mu16)).sum()), "of 305",
        "within mean +- sqrt(mean)", "211")
    add("bkgonly.min", int(k16.min()), "rows", "", "24")
    add("bkgonly.max", int(k16.max()), "rows", "", "58")
    # a window with no D0: 1899-1909 inside the upper sideband, its own sidebands
    # 1894-1899 and 1909-1914 (10 wide together, as the window: factor 1)
    empty = []
    for i in range(N // 300):
        q = m[i * 300:(i + 1) * 300]
        nw_ = int(inside(q, 1899, 1909).sum())
        sb_ = int(inside(q, 1894, 1899).sum() + inside(q, 1909, 1914).sum())
        empty.append((nw_, sb_, (nw_ - sb_) / math.sqrt(sb_), (nw_ - sb_) / math.sqrt(2 * sb_)))
    empty = np.array(empty)
    add("empty.blocks", len(empty), "blocks", "rows // 300", "305")
    add("empty.window_mean", r(empty[:, 0].mean(), 3), "rows", "1899-1909 per block of 300")
    add("empty.sidebands_mean", r(empty[:, 1].mean(), 3), "rows", "1894-1899 and 1909-1914 per block")
    for col, tag, bs in ((2, "exact", ("1.41", "34", "10")), (3, "z", ("1.00", "12", "4"))):
        q = empty[:, col]
        how = "(n - N_bkg) / sqrt(N_bkg)" if tag == "exact" else "(n - N_bkg) / sqrt(N_bkg + N_bkg)"
        add(f"empty.{tag}_scatter", r(q.std(ddof=1), 4), "", f"{how}, ddof=1", bs[0])
        add(f"empty.{tag}_mean", r(q.mean(), 4), "", how)
        add(f"empty.{tag}_above2", int((q > 2).sum()), "of 305", how, bs[1])
        add(f"empty.{tag}_above3", int((q > 3).sum()), "of 305", how, bs[2])
    add("empty.z_ge3", int((empty[:, 3] >= 3).sum()), "of 305", "z >= 3", "4")
    add("empty.gauss_above2", r(len(empty) * float(stats.norm.sf(2)), 3), "of 305", "305 x norm.sf(2)", "6.9")
    add("empty.gauss_above3", r(len(empty) * float(stats.norm.sf(3)), 3), "of 305", "305 x norm.sf(3)", "0.4")

    def pass_rate(bkg, scale, cut):
        """The chance that a window with background alone gives z >= cut: the
        window's count and the sidebands' both Poisson, added over every pair."""
        k = np.arange(0, 400)
        seen_, side = np.meshgrid(k, k, indexing="ij")
        b_ = scale * side
        zz = np.where(b_ > 0, (seen_ - b_) / np.sqrt(np.maximum(b_ * (1 + scale), 1e-12)), np.inf)
        prob = np.outer(stats.poisson.pmf(k, bkg), stats.poisson.pmf(k, bkg / scale))
        return float(prob[zz >= cut].sum())

    pr_e, pr_100 = pass_rate(empty[:, 0].mean(), 1.0, 3), pass_rate(bnb.mean(), SCALE, 3)
    add("empty.pass3_from_counts", r(pr_e, 5), "", "chance of z >= 3 with 22 expected and factor 1, from the counts' own distribution")
    add("empty.pass3_from_counts_of305", r(305 * pr_e, 2), "of 305", "305 x that chance")
    add("blocks100.pass3_from_counts", r(pr_100, 5), "", "the same with 36.4 expected and factor 1.2 (blocks of 100 rows)")

    # For the Curious: background only, given z >= 3, of 100 000 windows
    share3 = float((bz >= 3).mean())
    meas = NUM["empty.z_ge3"]["value"] / len(empty)
    add("swap.pass_bkg_measured", r(meas, 6), "", "4 of 305 windows with no D0", "0.0131")
    add("swap.pass_bkg_measured_err", r(2 / len(empty), 5), "", "sqrt(4) / 305")
    for one_in, bs in ((100, ("386", "1298", "0.77", "134", "0.26")), (1000, ("39", "1310", "0.97", "135", "0.78"))):
        peaks = 100000 / one_in
        bkgs = 100000 - peaks
        a_ = peaks * share3
        for tag, rate, j in (("measured", meas, 1), ("gauss", float(stats.norm.sf(3)), 3)):
            add(f"swap.1in{one_in}.{tag}_bkg", r(bkgs * rate, 1), "windows", f"{bkgs:.0f} x pass rate", bs[j])
            add(f"swap.1in{one_in}.{tag}_share", r(bkgs * rate / (a_ + bkgs * rate), 4), "",
                "background only, of the windows with z >= 3", bs[j + 1])
        add(f"swap.1in{one_in}.peaks", r(a_, 1), "windows", f"{peaks:.0f} x 353 / 915", bs[0])
    add("gauss.area_within_1", r(1 - 2 * stats.norm.sf(1), 5), "", "", "0.683")
    add("gauss.area_within_2", r(1 - 2 * stats.norm.sf(2), 7), "", "", "0.954")
    add("gauss.area_within_3", r(1 - 2 * stats.norm.sf(3), 6), "", "", "0.9973")
    for k, bv in ((1, "0.61"), (2, "0.14"), (3, "0.011")):
        add(f"gauss.height_at_{k}", r(math.exp(-0.5 * k * k), 5), "of the top", f"exp(-{k}^2/2)", bv)

    # slides 19-23: tail areas
    for z, bp, bin_ in ((1, "0.16", "6.3"), (2, "0.023", "44"), (3, "0.0013", "741"), (5, "2.9e-7", None)):
        p = float(stats.norm.sf(z))
        add(f"tail.z{z}", float(f"{p:.6g}"), "", f"norm.sf({z})", bp)
        add(f"tail.z{z}_one_in", r(1 / p, 1), "", "1 / tail", bin_)
    add("tail.z5_one_in_million", r(1 / stats.norm.sf(5) / 1e6, 3), "million", "", "3.5")
    add("tail.z3_exact", r(float(stats.norm.sf(3)), 9), "", "", "0.00135")
    add("tail.z2_exact", r(float(stats.norm.sf(2)), 8), "", "", "0.0228")
    add("tail.z1_exact", r(float(stats.norm.sf(1)), 5), "", "", "0.159")
    add("tail.z5_exact", float(f"{stats.norm.sf(5):.6g}"), "", "", "2.87e-7")
    add("tail.z2.5", r(float(stats.norm.sf(2.5)), 6), "", "norm.sf(2.5)", "0.0062")
    add("tail.z2.5_one_in", r(1 / stats.norm.sf(2.5), 1), "", "", "161")
    add("tail.first100", r(float(stats.norm.sf(c100["z"])), 5), "",
        "norm.sf(1.710), the unrounded z of the first 100 rows", "0.044")
    add("tail.first100_one_in", r(1 / float(stats.norm.sf(c100["z"])), 1), "", "", "23")
    add("tail.first100_demo_z", r(16.2 / 9.5, 4), "", "(57 - 40.8) / 9.5: GaussianAreas' mark", "1.7")
    add("tail.first100_demo", r(float(stats.norm.sf(16.2 / 9.5)), 5), "", "its tail area", "0.044")
    add("tail.first100_bkg_exact", r(float(stats.norm.sf(c100["z_exact"])), 6), "",
        "norm.sf(2.536), the background without a +-", "0.0056")
    add("tail.ratio_3_to_5", r(stats.norm.sf(3) / stats.norm.sf(5), 1), "", "sf(3) / sf(5)", "4.7e3")
    add("tail.one_sided_p0.05_z", r(float(stats.norm.isf(0.05)), 4), "", "norm.isf(0.05)", "1.6")
    add("tail.z5.9", float(f"{stats.norm.sf(5.9):.3g}"), "", "norm.sf(5.9)", "1.8e-9")
    add("quick.tail.z", r(40 / math.sqrt(200 + 200), 4), "", "240 against 200 from sidebands of the same width: 40 / sqrt(200 + 200)", "2.0")
    for z, b in ((3.9, "2.08e4"), (2.1, "56")):
        add(f"tail.z{z}_one_in", r(1 / stats.norm.sf(z), 0), "", f"1 / norm.sf({z})", b)

    for loc, glo, tag in ((3.9, 2.1, "atlas"), (3.4, 1.6, "cms")):
        pl, pg = float(stats.norm.sf(loc)), float(stats.norm.sf(glo))
        add(f"looks.{tag}.local_one_in", r(1 / pl, 1), "", f"1 / norm.sf({loc})")
        add(f"looks.{tag}.global_one_in", r(1 / pg, 2), "", f"1 / norm.sf({glo})")
        add(f"looks.{tag}.ratio", r(pg / pl, 1), "looks", "global tail / local tail")
        add(f"looks.{tag}.exact", r(math.log(1 - pg) / math.log(1 - pl), 1), "looks",
            "N in 1 - (1 - local)^N = global")

    # ---------------------------------------------------------------- the fit
    x, n = hist(m)
    best = fit_peak(x, n)
    Ns, mu, sg, a, b = best["p"]
    eNs, emu, esg, ea, eb = best["e"]
    top = Ns * BW / (sg * math.sqrt(2 * math.pi))
    within1, within2 = pull_counts(best["pulls"])
    imax = int(np.argmax(np.abs(best["pulls"])))
    add("fit.bins", len(x), "bins", "1820-1910 in 2 MeV/c^2", "45")
    add("fit.N_sig", r(Ns, 3), "candidates", "curve_fit, sigma=sqrt(n), absolute_sigma", "20993")
    add("fit.N_sig_err", r(eNs, 3), "candidates", "sqrt(diag(pcov))", "276")
    add("fit.mu", r(mu, 5), "MeV/c^2", "", "1864.472")
    add("fit.mu_err", r(emu, 5), "MeV/c^2", "", "0.096")
    add("fit.sigma", r(sg, 5), "MeV/c^2", "", "7.645")
    add("fit.sigma_err", r(esg, 5), "MeV/c^2", "", "0.099")
    add("fit.a", r(a, 5), "candidates per bin per MeV/c^2", "slope", "-1.51")
    add("fit.a_err", r(ea, 5), "", "", "0.22")
    add("fit.b", r(b, 4), "candidates per bin", "level at 1865", "1414.1")
    add("fit.b_err", r(eb, 4), "", "", "7.7")
    add("fit.chi2", r(best["chi2"], 4), "", "sum of squared pulls", "53.4")
    add("fit.ndf", best["ndf"], "", "45 - 5", "40")
    add("fit.chi2_prob", r(float(stats.chi2.sf(best["chi2"], best["ndf"])), 4), "",
        "chi2.sf(53.36, 40)", "0.08")
    add("fit.pulls_within1", within1, "of 45", "|pull| <= 1", "25")
    add("fit.pulls_within2", within2, "of 45", "|pull| <= 2", "42")
    add("fit.pull_first", r(best["pulls"][0], 4), "", "bin 1820-1822", "-0.99")
    add("fit.pull_last", r(best["pulls"][-1], 4), "", "bin 1908-1910", "-1.04")
    add("fit.pull_max", r(best["pulls"][imax], 4), "", f"largest |pull|, bin centre {x[imax]:g}", "2.91")
    add("fit.pull_max_bin_centre", float(x[imax]), "MeV/c^2", "", "1863")
    add("fit.top", r(top, 3), "candidates per bin", "N_sig x 2 / (sigma sqrt(2 pi))", "2191")
    add("fit.sqrt_2pi", r(math.sqrt(2 * math.pi), 4), "", "", "2.507")
    add("fit.gauss_sum_45_bins", r(float((gauss_line(x, Ns, mu, sg, 0, 0)).sum()), 3), "candidates",
        "the Gaussian's values in the 45 bins, added", "20993")
    add("fit.sigma_rel_pct", r(100 * sg / mu, 4), "% of the mass", "sigma / mu", "0.41")
    for i, (lo, bs) in enumerate(((1820, ("1443", "38.0", "2.6")), (1862, ("3746", "61.2", "1.6")),
                                  (1908, ("1310", "36.2", "2.8")))):
        j = int((lo - LO) / BW)
        add(f"bin{lo}.n", int(n[j]), "candidates", f"bin {lo}-{lo + 2}", bs[0])
        add(f"bin{lo}.sqrt", r(math.sqrt(n[j]), 4), "", "", bs[1])
        add(f"bin{lo}.rel_pct", r(100 / math.sqrt(n[j]), 4), "%", "1 / sqrt(n)", bs[2])
    # slides 25-27: the bin at 1863
    bg1863 = a * (1863 - REF) + b
    d1863 = (1863 - mu) / sg
    g1863 = math.exp(-0.5 * d1863 ** 2)
    j = int((1862 - LO) / BW)
    model1863 = bg1863 + g1863 * top
    add("bin1863.a_times_dm", r(a * (1863 - REF), 4), "candidates", "a x (1863 - 1865)", "3.0")
    add("bin1863.background", r(bg1863, 4), "candidates", "", "1417.1")
    add("bin1863.dist_widths", r(d1863, 5), "", "(1863 - mu) / sigma", "-0.19")
    add("bin1863.exp", r(g1863, 5), "", "", "0.982")
    add("bin1863.peak", r(g1863 * top, 4), "candidates", "", "2150.7")
    add("bin1863.model", r(model1863, 4), "candidates", "", "3567.8")
    add("bin1863.miss", r(n[j] - model1863, 4), "candidates", "", "178.2")
    add("bin1863.pull", r((n[j] - model1863) / math.sqrt(n[j]), 4), "", "", "2.91")
    add("bin1863.pull_vs_line", r((n[j] - bg1863) / math.sqrt(bg1863), 4), "",
        "(3746 - line) / sqrt(line): BumpHunt's 'the file'", "61.9")
    add("bin1863.rounded_check", r(-1.51 * (1863 - 1865) + 1414.1, 4), "", "as on slide 25, rounded inputs", "1417.1")

    # slides 28-29 and For the Curious 4: PeakValley's chi2(mu, sigma), top, a, b held
    nn = n.astype(float)

    def chi2_ms(mu_, s_):
        s_ = max(abs(s_), 1e-6)
        mod = top * np.exp(-0.5 * ((x - mu_) / s_) ** 2) + a * (x - REF) + b
        return float(((nn - mod) ** 2 / nn).sum())

    def grad_ms(mu_, s_):
        s_ = max(abs(s_), 1e-6)
        d = x - mu_
        g = top * np.exp(-0.5 * (d / s_) ** 2)
        w = -2 * (nn - g - (a * (x - REF) + b)) / nn
        return float((w * g * d / s_ ** 2).sum()), float((w * g * d * d / s_ ** 3).sum())

    def walk(mu_, s_, steps, eta=0.001):
        out = [(mu_, s_, chi2_ms(mu_, s_))]
        for _ in range(steps):
            gm, gs = grad_ms(mu_, s_)
            mu_, s_ = mu_ - eta * gm, s_ - eta * gs
            out.append((mu_, s_, chi2_ms(mu_, s_)))
        return out

    w1 = walk(1855.0, 12.0, 100)
    gm0, gs0 = grad_ms(1855.0, 12.0)
    add("valley.chi2_start", r(w1[0][2], 2), "", "chi2 at mu=1855, sigma=12, top, a, b at best", "11589")
    add("valley.slope_mu", r(gm0, 2), "per MeV/c^2", "d chi2 / d mu at (1855, 12)", "-1591")
    add("valley.slope_sigma", r(gs0, 2), "per MeV/c^2", "d chi2 / d sigma at (1855, 12)", "996")
    add("valley.step1_mu", r(w1[1][0], 4), "MeV/c^2", "1855 - 0.001 x slope", "1856.6")
    add("valley.step1_sigma", r(w1[1][1], 4), "MeV/c^2", "12 - 0.001 x slope", "11.0")
    for k, bv in ((1, "8219"), (2, "5502"), (3, "3498"), (10, "144"), (100, "53.4")):
        add(f"valley.chi2_step{k}", r(w1[k][2], 2), "", f"after {k} steps, eta = 0.001", bv)
    add("valley.step10_mu", r(w1[10][0], 3), "MeV/c^2", "", "1863.58")
    add("valley.step10_sigma", r(w1[10][1], 3), "MeV/c^2", "", "7.70")
    add("valley.step100_mu", r(w1[100][0], 5), "MeV/c^2", "", "1864.47")
    add("valley.step100_sigma", r(w1[100][1], 5), "MeV/c^2", "", "7.65")
    w2 = walk(1830.0, 12.0, 500)
    add("valley.start1830_chi2_500", r(w2[-1][2], 2), "", "start (1830, 12), 500 steps", "10453")
    add("valley.line_only_chi2", r(float(((nn - (a * (x - REF) + b)) ** 2 / nn).sum()), 2), "",
        "chi2 of the line alone", "10453.39")
    add("valley.best_chi2", r(chi2_ms(mu, sg), 2), "", "", "53.36")
    # trial on slide 28 with N_sig held instead of the top (for the record)
    add("valley.chi2_start_Nsig_held",
        r(float(((nn - gauss_line(x, Ns, 1855, 12, a, b)) ** 2 / nn).sum()), 2), "",
        "same trial with N_sig (not the top) held at 20 993")

    # slide 30: mu dragged to 1869.5, the rest held
    pull_drag = (n - gauss_line(x, Ns, 1869.5, sg, a, b)) / np.sqrt(n)
    add("drag1869.5.chi2", r(float((pull_drag ** 2).sum()), 2), "", "mu = 1869.5, others at best", "2775")
    add("drag1869.5.pull_min", r(pull_drag.min(), 3), "", "", "-17.6")
    add("drag1869.5.pull_max", r(pull_drag.max(), 3), "", "", "14.3")
    go = fit_peak(x, n, model="gauss_only")
    gN, gmu, gsg = go["p"]
    add("gaussonly.sigma", r(gsg, 3), "MeV/c^2", "Gaussian without background on the 45 bins", "33.3")
    add("gaussonly.mu", r(gmu, 3), "MeV/c^2", "", "1863.6")
    add("gaussonly.chi2", r(go["chi2"], 2), "", "", "4368")
    add("gaussonly.ndf", go["ndf"], "", "", "42")
    add("gaussonly.N", r(gN, 1), "candidates", "the Gaussian's area", "97599")
    add("gaussonly.top", r(gN * BW / (gsg * math.sqrt(2 * math.pi)), 3), "candidates per bin", "", "2337")
    add("gaussonly.pull_min", r(go["pulls"].min(), 3), "", "", "-12.0")
    add("gaussonly.pull_max", r(go["pulls"].max(), 3), "", "", "23.0")
    add("gaussonly.pulls_beyond2", int((np.abs(go["pulls"]) > 2).sum()), "of 45", "", "40")

    # slide 31: delta chi2 = 1 with mu fixed one +- away, the other four refitted
    f4 = lambda xx, N_, s_, a_, b_: gauss_line(xx, N_, mu + emu, s_, a_, b_)
    p4, _ = curve_fit(f4, x, n, p0=[Ns, sg, a, b], sigma=np.sqrt(n), absolute_sigma=True)
    add("dchi2.mu_plus_err", r(float((((n - f4(x, *p4)) / np.sqrt(n)) ** 2).sum()), 3), "",
        "chi2 with mu = mu_hat + 0.096, other four refitted", "54.4")
    add("count_yield_rounded", int(round(allc["ns"], -1)), "candidates", "21 735 to tens", "21740")

    # slide 32: against the world average
    diff = PDG_D0_MASS - mu
    comb = math.hypot(emu, PDG_D0_MASS_ERR)
    add("wa.diff", r(diff, 4), "MeV/c^2", "1864.84 - mu", "0.368")
    add("wa.comb_err", r(comb, 4), "MeV/c^2", "sqrt(0.096^2 + 0.04^2)", "0.104")
    add("wa.z", r(diff / comb, 3), "", "0.368 / 0.104", "3.5")
    add("wa.z_2024_err", r(diff / math.hypot(emu, PDG_D0_MASS_ERR_2024), 3), "",
        "with the 2024 edition's +- 0.05", "3.4")
    # every momentum times (1 + e), the kaon and pion masses kept: dm/de
    M0, mk0, mp0 = PDG_D0_MASS, PDG_K_MASS, PDG_PI_MASS
    ps0 = math.sqrt((M0 ** 2 - (mk0 + mp0) ** 2) * (M0 ** 2 - (mk0 - mp0) ** 2)) / (2 * M0)
    ek0, ep0 = math.hypot(ps0, mk0), math.hypot(ps0, mp0)
    D = ps0 ** 2 * (1 / ek0 + 1 / ep0)
    add("scale.D", r(D, 3), "MeV", "p*^2 (1/E_K + 1/E_pi), a D0 at rest: dm/de with the masses kept", "1597")
    add("scale.pct", r(100 * diff / D, 4), "%", "0.368 / 1597: momentum scale that moves the peak by 0.368", "0.023")

    def slope_in_flight(p, cos):
        """dm/de for a D0 of momentum p (MeV/c), the kaon at angle cos to the
        flight in the D0's own frame."""
        g, bg = math.hypot(p, M0) / M0, p / M0
        kz, pz = g * ps0 * cos + bg * ek0, -g * ps0 * cos + bg * ep0
        t2 = ps0 ** 2 * (1 - cos ** 2)
        k2, q2 = kz ** 2 + t2, pz ** 2 + t2
        ek_, ep_ = math.sqrt(k2 + mk0 ** 2), math.sqrt(q2 + mp0 ** 2)
        return ((ek_ + ep_) * (k2 / ek_ + q2 / ep_) - p ** 2) / M0

    flight = np.mean([slope_in_flight(50000.0, c_) for c_ in np.linspace(-0.8, 0.8, 161)])
    add("scale.pct_in_flight", r(100 * diff / float(flight), 4), "%",
        "the same for D0 of 50 GeV/c, averaged over the kaon's angle to the flight, |cos| <= 0.8")

    # slide 36 and the machine check: ten bins over the file's range
    h10, e10 = np.histogram(m, bins=10)
    add("mc.bin_width_10", r(e10[1] - e10[0], 4), "MeV/c^2", "(max - min) / 10", "68.7")
    add("mc.counts_10", [int(v) for v in h10], "rows", "np.histogram(M, bins=10)",
        "14575, 69648, 7359, 0, 0, 0, 0, 0, 0, 1")
    c10 = 0.5 * (e10[1:] + e10[:-1])
    g10 = lambda xx, A, mu_, s_: A * np.exp(-0.5 * ((xx - mu_) / s_) ** 2)
    p10, _ = curve_fit(g10, c10, h10.astype(float), p0=[70000, 1865, 30])
    add("mc.gauss10_mu", r(p10[1], 3), "MeV/c^2", "unweighted Gaussian fit to the ten bins", "1863.2")
    add("mc.gauss10_sigma", r(abs(p10[2]), 3), "MeV/c^2", "", "35")
    add("mc.mean_M", r(m.mean(), 4), "MeV/c^2", "mean of M", "1864.10")
    add("mc.std_M", r(m.std(ddof=1), 4), "MeV/c^2", "standard deviation of M, ddof=1", "25.6")

    # ---------------------------------------------------------------- part 2
    # slide 38: BumpHunt, the fitted line, seed 45
    line = a * (x - REF) + b
    add("bump.line_first", r(line[0], 3), "candidates per bin", "a(1821-1865)+b", "1480")
    add("bump.line_last", r(line[-1], 3), "candidates per bin", "a(1909-1865)+b", "1348")
    add("bump.line_total", r(line.sum(), 2), "candidates", "sum over 45 bins", "63634")
    rng = np.random.default_rng(45)
    draws = rng.poisson(line, size=(10000, len(x)))
    zmax = ((draws - line) / np.sqrt(line)).max(axis=1)
    add("bump.seed45_first3", [r(v, 3) for v in zmax[:3]], "", "largest z of draws 1, 2, 3",
        "1.1, 1.7, 2.2")
    add("bump.seed45_100_above2", int((zmax[:100] > 2).sum()), "of 100", "draws 1-100", "60")
    add("bump.seed45_100_above3", int((zmax[:100] > 3).sum()), "of 100", "", "5")
    add("bump.seed45_10000_above2_pct", r(100 * (zmax > 2).mean(), 3), "%", "draws 1-10000", "65.8")
    add("bump.seed45_10000_above3_pct", r(100 * (zmax > 3).mean(), 3), "%", "", "6.8")
    p3, p2 = float(stats.norm.sf(3)), float(stats.norm.sf(2))
    add("lee.no3_one", r(1 - p3, 5), "", "1 - 0.00135", "0.99865")
    add("lee.no3_45", r((1 - p3) ** 45, 4), "", "0.99865^45", "0.941")
    add("lee.some3_45", r(1 - (1 - p3) ** 45, 4), "", "1 - 0.99865^45", "0.059")
    add("lee.some3_45_one_in", r(1 / (1 - (1 - p3) ** 45), 2), "", "", "17")
    add("lee.some2_45", r(1 - (1 - p2) ** 45, 6), "", "1 - 0.97725^45", "0.64")
    add("lee.twenty_looks_5pct", r(1 - 0.95 ** 20, 4), "", "1 - 0.95^20", "0.64")
    add("cy4.some3_100", r(1 - (1 - p3) ** 100, 4), "", "1 - 0.99865^100", "0.13")
    add("cy2.z", r(100 / math.sqrt(300), 3), "", "100 / sqrt(300)", "5.8")

    # slide 42: 120 selections (concepts.py's cuts), rows with TAU = -100 left out
    import itertools
    keep0 = tau != -100
    PT_CUTS = [0, 2800, 3000, 3200, 3500, 4000]
    IP_CUTS = [np.inf, 50, 20, 10, 5]
    TAU_CUTS = [-np.inf, 0.0002, 0.0003, 0.0005]
    x0, n0 = hist(m[keep0])
    f0 = fit_peak(x0, n0)
    mu0, e0 = f0["p"][1], f0["e"][1]
    add("sel.rows_nocut", int(keep0.sum()), "rows", "rows without TAU = -100", "91534")
    add("sel.mu_nocut", r(mu0, 6), "MeV/c^2", "", "1864.474")
    add("sel.mu_nocut_err", r(e0, 4), "MeV/c^2", "", "0.096")
    sel = []
    sel_rows = []        # SelectionScan: each selection in the order of the three cuts
    for (ipt, cpt), (iip, cip), (itau, ctau) in itertools.product(
            enumerate(PT_CUTS), enumerate(IP_CUTS), enumerate(TAU_CUTS)):
        k = keep0 & (pt > cpt) & (ip < cip) & (tau > ctau)
        xs, ns_ = hist(m[k])
        fs = fit_peak(xs, ns_)
        sel.append((fs["p"][1], fs["e"][1]))
        sel_rows.append({"cuts": [ipt, iip, itau], "rows": int(k.sum()), "counts": ns_.tolist(),
                         "fit": [r(v, 6) for v in fs["p"]], "err": [r(v, 6) for v in fs["e"]],
                         "chi2": r(fs["chi2"], 3)})
    sel = np.array(sorted(sel))
    add("sel.n", len(sel), "selections", "6 x 5 x 4", "120")
    add("sel.mu_min", r(sel[0, 0], 5), "MeV/c^2", "", "1864.22")
    add("sel.mu_max", r(sel[-1, 0], 5), "MeV/c^2", "", "1864.65")
    add("sel.err_min", r(sel[:, 1].min(), 4), "MeV/c^2", "", "0.081")
    add("sel.err_max", r(sel[:, 1].max(), 4), "MeV/c^2", "", "0.169")
    add("sel.lowest_err", r(sel[0, 1], 3), "MeV/c^2", "+- of the lowest mass", "0.11")
    add("sel.highest_err", r(sel[-1, 1], 3), "MeV/c^2", "+- of the highest mass", "0.15")
    add("sel.span", r(sel[-1, 0] - sel[0, 0], 3), "MeV/c^2", "highest - lowest", "0.44")
    dist = np.abs(sel[:, 0] - mu0) / sel[:, 1]
    add("sel.within1", int((dist <= 1).sum()), "of 120", "|mu_i - mu_nocut| <= own +-", "70")
    add("sel.within2", int((dist <= 2).sum()), "of 120", "<= 2 x own +-", "116")
    zwa = (PDG_D0_MASS - sel[:, 0]) / np.hypot(sel[:, 1], PDG_D0_MASS_ERR)
    add("sel.zwa_max", r(zwa.max(), 3), "", "(1864.84 - mu_i) / sqrt(e_i^2 + 0.04^2), largest", "5.5")
    add("sel.zwa_min", r(zwa.min(), 3), "", "smallest", "1.2")
    zwa5 = (PDG_D0_MASS - sel[:, 0]) / np.hypot(sel[:, 1], PDG_D0_MASS_ERR_2024)
    add("sel.zwa_max_2024", r(zwa5.max(), 3), "", "with +- 0.05", "5.3")
    add("sel.zwa_min_2024", r(zwa5.min(), 3), "", "with +- 0.05", "1.2")

    # slides 46-47: two halves
    half = N // 2
    halves = []
    for tag, mm in (("half1", m[:half]), ("half2", m[half:])):
        xh, nh = hist(mm)
        fh = fit_peak(xh, nh)
        halves.append(fh)
        add(f"{tag}.rows", len(mm), "rows", "", "45791" if tag == "half1" else "45792")
    for tag, fh, bs in (("half1", halves[0], ("10532", "194", "1864.51", "0.14", "7.60", "0.14", "29.8", "45")),
                        ("half2", halves[1], ("10469", "195", "1864.43", "0.14", "7.70", "0.14", "49.3", "43"))):
        add(f"{tag}.N_sig", r(fh["p"][0], 2), "candidates", "fit as fixed", bs[0])
        add(f"{tag}.N_sig_err", r(fh["e"][0], 2), "candidates", "", bs[1])
        add(f"{tag}.mu", r(fh["p"][1], 4), "MeV/c^2", "", bs[2])
        add(f"{tag}.mu_err", r(fh["e"][1], 4), "MeV/c^2", "", bs[3])
        add(f"{tag}.sigma", r(fh["p"][2], 4), "MeV/c^2", "", bs[4])
        add(f"{tag}.sigma_err", r(fh["e"][2], 4), "MeV/c^2", "", bs[5])
        add(f"{tag}.chi2", r(fh["chi2"], 3), "", "for 40 degrees of freedom", bs[6])
        add(f"{tag}.pulls_within2", pull_counts(fh["pulls"])[1], "of 45", "", bs[7])
    dN = halves[0]["p"][0] - halves[1]["p"][0]
    edN = math.hypot(halves[0]["e"][0], halves[1]["e"][0])
    dmu = halves[0]["p"][1] - halves[1]["p"][1]
    edmu = math.hypot(halves[0]["e"][1], halves[1]["e"][1])
    add("halves.dN", r(dN, 2), "candidates", "first - second", "62.4")
    add("halves.dN_err", r(edN, 2), "candidates", "sqrt(194^2 + 195^2)", "275.7")
    add("halves.dN_z", r(dN / edN, 3), "", "", "0.2")
    add("halves.dmu", r(dmu, 4), "MeV/c^2", "", "0.081")
    add("halves.dmu_err", r(edmu, 4), "MeV/c^2", "", "0.193")
    add("halves.dmu_z", r(dmu / edmu, 3), "", "", "0.4")
    add("halves.sum_N", r(halves[0]["p"][0] + halves[1]["p"][0], 1), "candidates", "", "21001")
    add("halves.dN_err_rounded", r(math.hypot(194, 195), 2), "", "sqrt(194^2 + 195^2) rounded inputs", "275")
    ch1 = count(m[:half])
    add("half1.count_N_sig", r(ch1["ns"], 2), "candidates", "count and subtract on rows 1-45 791")
    add("half1.count_N_sig_err", r(ch1["ns_err"], 2), "candidates", "")
    ch2 = count(m[half:])
    add("half2.count_N_sig", r(ch2["ns"], 2), "candidates", "count and subtract on rows 45 792-91 583", "10990")
    add("half2.count_N_sig_err", r(ch2["ns_err"], 2), "candidates", "", "218")

    # two halves split at the middle PT, and the four quarters of PT
    mid = float(np.median(pt))
    add("pt.median", r(mid, 4), "MeV/c", "the middle value of PT", "3048.9")
    low, high = fit_peak(*hist(m[pt < mid])), fit_peak(*hist(m[pt >= mid]))
    for tag, fh, mask, bs in (("ptlow", low, pt < mid, ("5699", "186", "1864.82", "0.23", "7.43", "0.24")),
                              ("pthigh", high, pt >= mid, ("15327", "200", "1864.32", "0.10", "7.75", "0.10"))):
        add(f"{tag}.rows", int(mask.sum()), "rows", "")
        for j, name in enumerate(("N_sig", "mu", "sigma")):
            add(f"{tag}.{name}", r(fh["p"][j], 4), "", "fit as fixed", bs[2 * j])
            add(f"{tag}.{name}_err", r(fh["e"][j], 4), "", "", bs[2 * j + 1])
        add(f"{tag}.chi2", r(fh["chi2"], 3), "", "for 40 degrees of freedom")
        add(f"{tag}.pulls_within2", pull_counts(fh["pulls"])[1], "of 45", "", "43")
    for j, name, bz_ in ((1, "mu", "2.0"), (2, "sigma", "-1.3")):
        d_, e_ = low["p"][j] - high["p"][j], math.hypot(low["e"][j], high["e"][j])
        add(f"pthalves.d{name}", r(d_, 4), "MeV/c^2", "low - high, unrounded fits")
        add(f"pthalves.d{name}_err", r(e_, 4), "MeV/c^2", "the two +- in squares")
        add(f"pthalves.d{name}_z", r(d_ / e_, 3), "", "", bz_)
    edges_pt = np.quantile(pt, [0.25, 0.5, 0.75])
    add("ptq.edges", [r(v, 1) for v in edges_pt], "MeV/c", "quarters of the 91 583 values of PT")
    quarter = np.digitize(pt, edges_pt)
    pq = []
    for k in range(4):
        fq = fit_peak(*hist(m[quarter == k]))
        pq.append((fq["p"][1], fq["e"][1]))
        add(f"ptq{k + 1}.N_sig", r(fq["p"][0], 1), "candidates", "fit as fixed")
        b_mu, b_e = (("1864.69", "0.36"), ("1864.91", "0.29"), ("1864.59", "0.19"), ("1864.21", "0.11"))[k]
        add(f"ptq{k + 1}.rows", int((quarter == k).sum()), "rows", "")
        add(f"ptq{k + 1}.mu", r(pq[-1][0], 4), "MeV/c^2", "fit as fixed", b_mu)
        add(f"ptq{k + 1}.mu_err", r(pq[-1][1], 4), "MeV/c^2", "", b_e)
    pq = np.array(pq)
    add("ptq4.below_wa", r(PDG_D0_MASS - pq[3, 0], 4), "MeV/c^2", "1864.84 - mu of the top quarter", "0.63")
    add("ptq4.z_wa", r((PDG_D0_MASS - pq[3, 0]) / math.hypot(pq[3, 1], PDG_D0_MASS_ERR), 3), "",
        "unrounded; 5.4 from 0.63, 0.11 and 0.04", "5.3")
    rest = fit_peak(*hist(m[quarter < 3]))
    add("ptq.top_vs_rest_z", r((rest["p"][1] - pq[3, 0]) / math.hypot(rest["e"][1], pq[3, 1]), 3), "",
        "the top quarter against the other three", "2.7")
    w_ = 1 / pq[:, 1] ** 2
    mean_q = float((w_ * pq[:, 0]).sum() / w_.sum())
    chi_q = float((((pq[:, 0] - mean_q) / pq[:, 1]) ** 2).sum())
    add("ptq.mean", r(mean_q, 4), "MeV/c^2", "weighted mean of the four masses")
    add("ptq.chi2", r(chi_q, 3), "", "the four masses against that mean, 3 degrees of freedom")
    add("ptq.chi2_prob", r(float(stats.chi2.sf(chi_q, 3)), 4), "", "chi2.sf(that, 3)")

    # slide 48: variants
    variants = {}
    xr, nr = hist(m, 1830.0, 1900.0)
    variants["range_1830_1900"] = fit_peak(xr, nr)
    x3, n3 = hist(m, 1820.0, 1910.0, 3.0)
    variants["bins_3"] = fit_peak(x3, n3, bw=3.0)
    variants["parabola"] = fit_peak(x, n, model="gauss_parabola")
    variants["two_gauss"] = fit_peak(x, n, model="two_gauss")
    for k, bs in (("range_1830_1900", ("20653", "304", "1864.48", "43.9", "30")),
                  ("bins_3", ("21017", "277", "1864.50", "31.1", "25")),
                  ("parabola", ("19898", "418", "1864.46", "43.3", "39")),
                  ("two_gauss", ("21583", "358", "1864.45", "37.4", "38"))):
        v = variants[k]
        add(f"var.{k}.N_sig", r(v["p"][0], 2), "candidates", "", bs[0])
        add(f"var.{k}.N_sig_err", r(v["e"][0], 2), "candidates", "", bs[1])
        add(f"var.{k}.mu", r(v["p"][1], 4), "MeV/c^2", "", bs[2])
        add(f"var.{k}.chi2", r(v["chi2"], 3), "", "", bs[3])
        add(f"var.{k}.ndf", v["ndf"], "", "", bs[4])
    tg = variants["two_gauss"]["p"]
    s1, s2, fr = tg[2], tg[3], tg[4]
    if abs(s1) > abs(s2):
        s1, s2, fr = s2, s1, 1 - fr
    add("var.two_gauss.width_narrow", r(abs(s1), 3), "MeV/c^2", "", "5.1")
    add("var.two_gauss.width_wide", r(abs(s2), 3), "MeV/c^2", "", "8.9")
    add("var.two_gauss.frac_narrow_pct", r(100 * fr, 2), "% of the yield", "", "24")
    add("var.two_gauss.frac_wide_pct", r(100 * (1 - fr), 2), "% of the yield", "", "76")
    ys = [Ns] + [variants[k]["p"][0] for k in variants]
    mus = [mu] + [variants[k]["p"][1] for k in variants]
    add("var.N_span", r(max(ys) - min(ys), 1), "candidates", "largest - smallest fitted yield of the five", "1685")
    add("var.N_span_over_err", r((max(ys) - min(ys)) / eNs, 3), "", "span / 276", "6")
    add("var.mu_span", r(max(mus) - min(mus), 4), "MeV/c^2", "largest - smallest mass of the five", "0.05")
    add("var.N_span_with_count_half", r((allc["ns"] - min(ys)) / 2, 1), "candidates",
        "(21 735 - 19 898) / 2", "9e2")
    add("var.N_span_seminar3", r(max(ys[:4]) - min(ys[:4]), 1), "candidates",
        "fixed, range, bins, parabola (the seminar's loop)", "1.1e3")
    add("indep.diff", r(allc["ns"] - Ns, 2), "candidates", "21 735 - 20 993", "742")

    # slide 49: ClosureTest, seed 11, 200 samples per planted yield, a fresh rng each
    closure = {}
    for planted in (20000, 5000):
        rng = np.random.default_rng(11)
        lam = line + gauss_line(x, planted, mu, sg, 0, 0)
        samples = rng.poisson(lam, size=(200, len(x)))
        rows_fix, rows_go = [], []
        for s in samples:
            ff = fit_peak(x, s, p0=[float(planted), REF, 8.0, 0.0, float(s[:5].mean())])
            rows_fix.append([float(ff["p"][0]), float(ff["e"][0]), float(ff["p"][1]), float(ff["p"][2]),
                             float(ff["chi2"]), float(ff["p"][3]), float(ff["p"][4])])
            fg = fit_peak(x, s, model="gauss_only")
            rows_go.append([float(fg["p"][0]), float(fg["e"][0]), float(fg["p"][1]), float(abs(fg["p"][2])),
                            float(fg["chi2"])])
        closure[planted] = (samples, np.array(rows_fix), np.array(rows_go))
    for planted, bs in ((20000, ("19809", "273", "19928", "274", "20021", "277", "20016", "20001", "259", "139", "192")),
                        (5000, ("4848", "238", "4949", "239", "5032", "250", None, "5016", "231", "136", None))):
        _, fx, fg = closure[planted]
        found, err = fx[:, 0], fx[:, 1]
        t = f"closure{planted}"
        for i in range(3):
            add(f"{t}.sample{i + 1}", r(found[i], 2), "candidates", f"sample {i + 1}, as fixed", bs[2 * i])
            add(f"{t}.sample{i + 1}_err", r(err[i], 2), "candidates", "", bs[2 * i + 1])
        add(f"{t}.mean10", r(found[:10].mean(), 2), "candidates", "mean of samples 1-10", bs[6])
        add(f"{t}.mean200", r(found.mean(), 2), "candidates", "mean of 200", bs[7])
        add(f"{t}.scatter200", r(found.std(ddof=1), 2), "candidates", "ddof=1", bs[8])
        add(f"{t}.within1", int((np.abs(found - planted) <= err).sum()), "of 200", "", bs[9])
        add(f"{t}.within2", int((np.abs(found - planted) <= 2 * err).sum()), "of 200", "", bs[10])
        go_found, go_err = fg[:, 0], fg[:, 1]
        gb = (("97773", "572", "98157", "98045", "98125") if planted == 20000
              else ("130552", None, None, None, "132015"))
        add(f"{t}.gaussonly.sample1", r(go_found[0], 1), "candidates", "Gaussian only, sample 1", gb[0])
        add(f"{t}.gaussonly.sample1_err", r(go_err[0], 1), "candidates", "", gb[1])
        add(f"{t}.gaussonly.sample2", r(go_found[1], 1), "candidates", "", gb[2])
        add(f"{t}.gaussonly.sample3", r(go_found[2], 1), "candidates", "", gb[3])
        add(f"{t}.gaussonly.mean200", r(go_found.mean(), 1), "candidates", "", gb[4])
        add(f"{t}.gaussonly.within1", int((np.abs(go_found - planted) <= go_err).sum()), "of 200", "", "0")
        if planted == 5000:
            add(f"{t}.gaussonly.sample1_width", r(fg[0, 3], 3), "MeV/c^2", "", "63.6")
    add("closure20000.qc_dist", r((closure[20000][1][0, 0] - 20000) / closure[20000][1][0, 1], 3), "",
        "(19 809 - 20 000) / 273", "-0.7")
    add("closure20000.within1_pct", r(100 * NUM["closure20000.within1"]["value"] / 200, 2), "%", "", "70")

    # the same test with a peak of two widths, those of the fit with two Gaussians
    rng = np.random.default_rng(11)
    lam2 = line + fr * gauss_line(x, 20000, mu, abs(s1), 0, 0) \
        + (1 - fr) * gauss_line(x, 20000, mu, abs(s2), 0, 0)
    samples2 = rng.poisson(lam2, size=(200, len(x)))
    two_fix, two_go = [], []
    for s in samples2:
        ff = fit_peak(x, s, p0=[20000.0, REF, 8.0, 0.0, float(s[:5].mean())])
        two_fix.append([float(ff["p"][0]), float(ff["e"][0]), float(ff["p"][1]), float(ff["p"][2]), float(ff["chi2"]),
                        float(ff["p"][3]), float(ff["p"][4])])
        fg = fit_peak(x, s, model="gauss_only")
        two_go.append([float(fg["p"][0]), float(fg["e"][0]), float(fg["p"][1]), float(abs(fg["p"][2])), float(fg["chi2"])])
    two_fix, two_go = np.array(two_fix), np.array(two_go)
    t = "closure2w20000"
    for i in range(3):
        add(f"{t}.sample{i + 1}", r(two_fix[i, 0], 2), "candidates", f"two widths planted, sample {i + 1}, as fixed")
        add(f"{t}.sample{i + 1}_err", r(two_fix[i, 1], 2), "candidates", "")
    mean2 = float(two_fix[:, 0].mean())
    add(f"{t}.mean200", r(mean2, 2), "candidates", "mean of 200")
    add(f"{t}.scatter200", r(two_fix[:, 0].std(ddof=1), 2), "candidates", "ddof=1")
    add(f"{t}.mean200_err", r(two_fix[:, 0].std(ddof=1) / math.sqrt(200), 2), "candidates", "scatter / sqrt(200)")
    dist2 = np.abs(two_fix[:, 0] - 20000)
    add(f"{t}.within1", int((dist2 <= two_fix[:, 1]).sum()), "of 200", "")
    add(f"{t}.within2", int((dist2 <= 2 * two_fix[:, 1]).sum()), "of 200", "")
    add(f"{t}.kept", r(mean2 / 20000, 4), "", "mean found / planted")
    add(f"{t}.low_pct", r(100 * (1 - mean2 / 20000), 2), "%", "too few", "2.8")
    flat = fit_peak(x, lam2)
    add(f"{t}.no_scatter", r(flat["p"][0], 2), "candidates", "the fit of the expected counts themselves", "19448")
    add(f"{t}.no_scatter_err", r(flat["e"][0], 2), "candidates", "", "273")
    add(f"{t}.gaussonly.mean200", r(two_go[:, 0].mean(), 1), "candidates", "Gaussian only")
    add(f"{t}.gaussonly.sample1", r(two_go[0, 0], 1), "candidates", "Gaussian only")
    corr = Ns * 20000 / mean2
    add("corrected.N_sig", r(corr, 1), "candidates", "20 993 / (mean found / 20 000)")
    add("corrected.shift", r(corr - Ns, 1), "candidates", "corrected - 20 993")
    add("corrected.left", r(allc["ns"] - corr, 1), "candidates", "21 735 - corrected")
    add("corrected.no_scatter", r(Ns * 20000 / flat["p"][0], 1), "candidates", "the same with 19 448", "21589")
    cdf = lambda v, w: float(stats.norm.cdf((v - mu) / w))
    part_ = lambda lo_, hi_: fr * (cdf(hi_, abs(s1)) - cdf(lo_, abs(s1))) + (1 - fr) * (cdf(hi_, abs(s2)) - cdf(lo_, abs(s2)))
    add("count.kept_pct", r(100 * (part_(*WINDOW) - SCALE * (part_(*SB_LO) + part_(*SB_HI))), 2), "%",
        "two widths: the share of the peak that count and subtract finds", "99.4")

    # For the Curious 6: a worked pair, a D0 at rest (typed example from PDG masses)
    M_, mk, mp = PDG_D0_MASS, PDG_K_MASS, PDG_PI_MASS
    pstar = math.sqrt((M_ ** 2 - (mk + mp) ** 2) * (M_ ** 2 - (mk - mp) ** 2)) / (2 * M_)
    ek, ep = math.hypot(pstar, mk), math.hypot(pstar, mp)
    add("pair.p_star", r(pstar, 3), "MeV/c", "momentum of K and pi from a D0 at rest (PDG 2026 masses)")
    add("pair.E_K", r(ek, 3), "MeV", "sqrt(p^2 + m_K^2)")
    add("pair.E_pi", r(ep, 3), "MeV", "sqrt(p^2 + m_pi^2)")
    add("pair.M", r(ek + ep, 3), "MeV/c^2",
        "sqrt((E_K + E_pi)^2 - |p_K + p_pi|^2) with p_K + p_pi = 0 (back to back): E_K + E_pi")

    # For the Curious 8: twenty groups drawn by lot, seed 14 (concepts.py)
    rng = np.random.default_rng(14)
    group = rng.integers(0, 20, N)
    g20 = []
    for k in range(20):
        xg, ng = hist(m[group == k])
        fgp = fit_peak(xg, ng)
        g20.append((fgp["p"][1], fgp["e"][1]))
    g20 = np.array(g20)
    gz = (g20[:, 0] - mu) / g20[:, 1]
    add("groups20.mu_min", r(g20[:, 0].min(), 3), "MeV/c^2", "seed 14", "1863.42")
    add("groups20.mu_max", r(g20[:, 0].max(), 3), "MeV/c^2", "", "1865.33")
    add("groups20.err_min", r(g20[:, 1].min(), 3), "MeV/c^2", "", "0.39")
    add("groups20.err_max", r(g20[:, 1].max(), 3), "MeV/c^2", "", "0.47")
    add("groups20.z_min", r(gz.min(), 3), "", "(mu_k - mu_all) / e_k, lowest", "-2.6")
    add("groups20.beyond_1.96", int((np.abs(gz) > 1.96).sum()), "groups", "", "2")

    # For the Curious 9: sideband-subtracted mean decay time
    tv = tau != -100
    for t0, bv in ((0.0002, "0.54"), (0.0005, "0.61"), (0.001, "0.84")):
        k = tv & (tau > t0)
        w_ = k & inside(m, *WINDOW)
        s_ = k & (inside(m, *SB_LO) | inside(m, *SB_HI))
        mean_tau = (tau[w_].sum() - SCALE * tau[s_].sum()) / (w_.sum() - SCALE * s_.sum())
        add(f"tau.mean_above_{t0 * 1000:g}ps", r(mean_tau * 1000, 4), "ps",
            "sideband-subtracted mean of TAU over rows with TAU above the threshold")
        add(f"tau.mean_minus_t0_above_{t0 * 1000:g}ps", r((mean_tau - t0) * 1000, 4), "ps",
            "the same mean minus the threshold (an exponential's mean life)", bv)

    # For the Curious 10: the D0's own width
    gamma = HBAR_EV_S / (PDG_D0_TAU_FS * 1e-15) / 1e6
    add("d0.width", float(f"{gamma:.4g}"), "MeV", "hbar / tau, CODATA 2022 and PDG 2026", "1.6e-9")

    # For the Curious 11: z every 10 rows from 20 to 300
    path = [(k, r(count(m[:k])["z"], 3)) for k in range(20, 301, 10)]
    add("stopping.path", path, "", "z of the first k rows, k = 20, 30, ..., 300")
    add("stopping.first_ge3", next(k for k, z in path if z >= 3), "rows", "first k with z >= 3", "50")

    # ---------------------------------------------------------------- seminar
    # bins of 2 MeV/c^2 from 1816: 1816-1836 and 1894-1914 (the fit's bins start at 1820)
    xs_full, ns_full = hist(m, 1816.0, 1914.0)
    sel_sb = inside(xs_full, *SB_LO) | inside(xs_full, *SB_HI)
    xs, ns_ = xs_full[sel_sb], ns_full[sel_sb]
    pl, cl = curve_fit(lambda xx, lev, sl: lev + sl * (xx - REF), xs, ns_, p0=[1400, -1.5],
                       sigma=np.sqrt(ns_), absolute_sigma=True)
    el = np.sqrt(np.diag(cl))
    chil = float((((ns_ - (pl[0] + pl[1] * (xs - REF))) / np.sqrt(ns_)) ** 2).sum())
    pred = (pl[0] * (WINDOW[1] - WINDOW[0]) + pl[1] * 0.5 * ((WINDOW[1] - REF) ** 2 - (WINDOW[0] - REF) ** 2)) / BW
    grad_ = np.array([(WINDOW[1] - WINDOW[0]) / BW, 0.5 * ((WINDOW[1] - REF) ** 2 - (WINDOW[0] - REF) ** 2) / BW])
    pred_err = float(math.sqrt(grad_ @ cl @ grad_))
    add("sem.sb_bins", int(sel_sb.sum()), "bins", "sideband bins of 2 MeV/c^2", "20")
    add("sem.sb_level", r(pl[0], 3), "candidates per bin", "line fit to the sideband bins, at 1865", "1390.0")
    add("sem.sb_level_err", r(el[0], 3), "", "", "8.3")
    add("sem.sb_slope", r(pl[1], 4), "candidates per bin per MeV/c^2", "", "-1.53")
    add("sem.sb_slope_err", r(el[1], 4), "", "", "0.21")
    add("sem.sb_chi2", r(chil, 3), "", "for 18 degrees of freedom", "14.7")
    add("sem.pred_window", r(pred, 2), "candidates", "the line integrated over 1841-1889, / 2 MeV/c^2", "33359")
    add("sem.pred_window_err", r(pred_err, 2), "candidates", "", "200")
    add("sem.yield_above_line", r(allc["nw"] - pred, 2), "candidates", "55 112 - prediction", "21753")
    add("sem.yield_above_line_err", r(math.sqrt(allc["nw"] + pred_err ** 2), 2), "candidates",
        "sqrt(55 112 + 200^2)", "308")

    machine_check(m)

    # Seminar problem: CMS dimuon events, record 545
    jpsi(datasets)

    # ---------------------------------------------------------------- published
    published()

    # ---------------------------------------------------------------- write
    meta = {"_about": "P11 numbers, written by figures/src/data2027/p11_11_a_signal_on_a_background.py",
            "_datasets": datasets}
    write("p11.json", {**meta, **NUM})
    # SelectionScan (slide "The Fitted Mass Under 120 Selections of Rows"): the 120 fits as fixed
    # (a Gaussian on a line, 45 bins of 2 MeV/c^2), each with its 45 counts; cuts as indices into
    # the three lists; TAU = -100 rows left out of all 120 (and of "no cut")
    write("p11_selections.json", {
        "bins": {"lo": LO, "hi": HI, "width": BW}, "ref": REF,
        "cuts": {"PT": {"op": ">", "values": [None if v == 0 else v for v in PT_CUTS], "unit": "MeV/c"},
                 "IPCHI2": {"op": "<", "values": [None if not np.isfinite(v) else v for v in IP_CUTS]},
                 "TAU": {"op": ">", "values": [None if not np.isfinite(v) else v for v in TAU_CUTS], "unit": "ns"}},
        "fit_columns": ["N_sig", "mu", "sigma", "a", "b"],
        "nocut": {"rows": int(keep0.sum()), "mu": r(mu0, 6), "err": r(e0, 6)},
        "reference": {"mass": PDG_D0_MASS, "err": PDG_D0_MASS_ERR, "edition": "PDG 2026, OUR FIT"},
        "selections": sel_rows})
    # PeakFit's variants (slide "Cross-Check: Another Range, Bin Width and Background Shape"):
    # each fit with its own bins; the model by kind:
    #   gauss_line     [N_sig, mu, sigma, a, b]
    #   gauss_parabola [N_sig, mu, sigma, a, b, c]   + c (m - ref)^2
    #   two_gauss      [N_sig, mu, s1, s2, frac, a, b]  N_sig (frac g(s1) + (1 - frac) g(s2))
    def var_entry(label, kind, xs, ns_, fv, bw):
        return {"label": label, "kind": kind,
                "bins": {"lo": float(xs[0] - bw / 2), "hi": float(xs[-1] + bw / 2), "width": bw,
                         "centres": xs.tolist(), "counts": ns_.tolist()},
                "p": [r(v, 6) for v in fv["p"]], "errors": [r(v, 6) for v in fv["e"]],
                "chi2": r(fv["chi2"], 3), "ndf": fv["ndf"], "pulls": [r(v, 4) for v in fv["pulls"]]}
    peak_variants = [
        var_entry("as fixed", "gauss_line", x, n, best, BW),
        var_entry("range 1830–1900", "gauss_line", xr, nr, variants["range_1830_1900"], BW),
        var_entry("bins of 3 MeV/c²", "gauss_line", x3, n3, variants["bins_3"], 3.0),
        var_entry("background a parabola", "gauss_parabola", x, n, variants["parabola"], BW),
        var_entry("peak of two Gaussians", "two_gauss", x, n, variants["two_gauss"], BW)]
    write("p11_peak.json", {
        "bins": {"lo": LO, "hi": HI, "width": BW, "centres": x.tolist(), "counts": n.tolist()},
        # the line is a (m - ref) + b; the Gaussian's top is N_sig x width / (sigma sqrt(2 pi))
        "ref": REF,
        "best": {"N_sig": Ns, "mu": mu, "sigma": sg, "a": a, "b": b, "errors": best["e"].tolist(),
                 "chi2": best["chi2"], "ndf": best["ndf"], "pulls": [r(v, 4) for v in best["pulls"]]},
        "gauss_only": {"N": gN, "mu": gmu, "sigma": abs(gsg), "errors": go["e"].tolist(),
                       "chi2": go["chi2"], "ndf": go["ndf"]},
        "reference": {"mass": PDG_D0_MASS, "err": PDG_D0_MASS_ERR, "edition": "PDG 2026, OUR FIT"},
        "variants": peak_variants})
    stops = [100, 200, 300, 500, 1000, 1500, 3000, 10000, 30000, N]
    e1 = np.arange(1808, 1920.001, 1.0)
    e8 = np.arange(1808, 1920.001, 8.0)
    write("p11_candidates.json", {
        "edges_1mev": {"lo": 1808, "hi": 1920, "width": 1},
        "window": WINDOW, "sidebands": [SB_LO, SB_HI],
        "stops": {str(k): np.histogram(m[:k], e1)[0].tolist() for k in stops},
        "blocks100": {"columns": ["lower_sb", "window", "upper_sb"],
                      "rows": [[b_["nl"], b_["nw"], b_["nu"]] for b_ in blocks],
                      # the same blocks in 14 bars of 8 MeV/c^2 from 1808, for the demo's histogram
                      "bars8": {"lo": 1808, "width": 8,
                                "rows": [np.histogram(m[i * 100:(i + 1) * 100], e8)[0].tolist()
                                         for i in range(len(blocks))]}}})
    write("p11_bumps.json", {"centres": x.tolist(), "line": [r(v, 3) for v in line], "seed": 45,
                             "first_draws_zmax": [r(v, 3) for v in zmax[:100]],
                             # draws 1 to 100 themselves: the demo draws nothing at random
                             "draws": draws[:100].tolist(),
                             "file_counts": n.tolist()})
    fix_row = lambda row: [r(v, 2) for v in row[:5]] + [r(row[5], 4), r(row[6], 2)]
    write("p11_closure.json", {
        "seed": 11, "centres": x.tolist(), "line": [r(v, 3) for v in line],
        "mu": mu, "sigma": sg, "bin_width": BW, "ref": REF,
        "columns": ["found", "err", "mu", "sigma", "chi2"],
        "columns_as_fixed": ["found", "err", "mu", "sigma", "chi2", "a", "b"],
        "planted": {str(p): {"counts": closure[p][0].tolist(),
                             "as_fixed": [fix_row(row) for row in closure[p][1]],
                             "gauss_only": [[r(v, 2) for v in row] for row in closure[p][2]]}
                    for p in closure},
        # the same yield planted as a peak of two widths (one centre)
        "two_widths": {"20000": {"sigmas": [r(abs(s1), 3), r(abs(s2), 3)], "shares": [r(fr, 4), r(1 - fr, 4)],
                                 "counts": samples2.tolist(),
                                 "as_fixed": [fix_row(row) for row in two_fix],
                                 "gauss_only": [[r(v, 2) for v in row] for row in two_go]}}})
    # GaussianAreas, tail mode (slide "Tail Areas for z from 1 to 5"): what seen − expected does for
    # a window with background alone, from the first 100 rows: centre 0; the width is the scatter of
    # the difference n − N_bkg, sqrt(N_bkg + (± of N_bkg)²); the mark is the excess, with the two
    # counts it comes from
    write("p11_tail.json", {
        "label": "seen − expected, background alone (candidates)",
        "mu": 0, "sigma": r(math.sqrt(c100["nb"] + c100["nb_err"] ** 2), 6),
        "mark": r(c100["ns"], 4), "seen": c100["nw"], "expected": r(c100["nb"], 4),
        "how": "first 100 rows: the difference n - N_bkg with background alone: centre 0; "
               "sigma = sqrt(N_bkg + (1.2 sqrt 34)^2); mark = n - N_bkg = seen - expected"})
    bad = [k for k, v in NUM.items() if isinstance(v, dict) and v.get("agrees") is False]
    print(f"{len(NUM)} numbers; {len(bad)} differ from the brief:")
    for k in bad:
        print(f"  {k}: {NUM[k]['value']} (brief {NUM[k]['brief']})")


def write(name, obj):
    path = OUT / name
    if name == "p11.json":
        text = json.dumps(obj, ensure_ascii=False, indent=1, default=_np) + "\n"
    else:
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"), default=_np) + "\n"
    path.write_text(text)
    print(f"{path.relative_to(REPO)}: {len(text.encode())} bytes")


def _np(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def machine_check(m):
    """The machine check done again from the file: the rows in each run's range,
    and run 3's own range and shapes (one Gaussian on an exponential, 1815-1914)
    fitted by least squares on 1 MeV/c^2 bins, as its answer says it did."""
    for run, lo, hi, said in ((1, 1816, 1912, 88854), (2, 1815, 1912, 89482), (3, 1815, 1914, 90748)):
        add(f"machine.run{run}_rows", int(inside(m, lo, hi).sum()), "candidates",
            f"M from {lo} to {hi} MeV/c^2, the range of run {run}", str(said))
    x, n = hist(m, 1815.0, 1914.0, 1.0)
    f = lambda x, N, mu, s, b, k: gauss_line(x, N, mu, s, 0.0, 0.0, 1.0) + b * np.exp(k * (x - REF))
    err = np.sqrt(n)
    p, c = curve_fit(f, x, n, p0=[21000.0, REF, 7.7, 700.0, 0.0], sigma=err, absolute_sigma=True)
    e = np.sqrt(np.diag(c))
    how = "run 3's range and shapes, least squares on 99 bins of 1 MeV/c^2; the brief value: the run's own"
    add("machine.run3_N_sig", r(p[0], 1), "candidates", how, "21282")
    add("machine.run3_N_sig_err", r(e[0], 1), "candidates", how, "269")
    add("machine.run3_mu", r(p[1], 3), "MeV/c^2", how, "1864.47")
    add("machine.run3_sigma", r(p[2], 3), "MeV/c^2", how, "7.71")
    add("machine.run3_chi2", r((((n - f(x, *p)) / err) ** 2).sum(), 2), "", f"{how}; {len(x) - 5} degrees of freedom", "136.6")


def jpsi(datasets):
    """The seminar's problem file: J/psi -> mu+ mu- in CMS dimuon events.
    One reference solution, the procedure fixed here: M in GeV, the J/psi
    window 3.0-3.2 GeV, sidebands 2.8-2.9 and 3.3-3.4 GeV; a Gaussian on a
    line over 2.8-3.4 GeV in bins of 10 MeV."""
    status = None
    if not DIMUON_CACHE.exists():
        try:
            fetch(DIMUON_URL, DIMUON_CACHE)
        except Exception as exc:
            status = f"UNVERIFIED: {DIMUON_URL} not fetched ({type(exc).__name__}: {exc})"
    if status:
        datasets["cms-dimuon-545"] = dict(address=DIMUON_URL, status=status)
        add("jpsi.status", status, "", "the CMS file could not be fetched; every J/psi number is open")
        return
    s = sha256(DIMUON_CACHE)
    if DIMUON_SHA and s != DIMUON_SHA:
        sys.exit(f"{DIMUON_CACHE}: sha256 {s} != {DIMUON_SHA}")
    raw = DIMUON_CACHE.read_bytes()
    lines = raw.decode().splitlines()
    header = lines[0].split(",")
    col = header.index("M")
    M = np.loadtxt(DIMUON_CACHE, delimiter=",", skiprows=1, usecols=col)
    datasets["cms-dimuon-545"] = dict(address=DIMUON_URL, bytes=len(raw), rows=len(lines) - 1,
                                      columns=len(header), header=lines[0], sha256=s,
                                      cache=str(DIMUON_CACHE.relative_to(Path.home())))
    add("jpsi.file_bytes", len(raw), "bytes", "", "13935840")
    add("jpsi.file_rows", len(lines) - 1, "rows", "", "100000")
    add("jpsi.file_columns", len(header), "columns", "", "21")
    add("jpsi.first_M", float(lines[1].split(",")[col]), "GeV", "M of the first row", "17.4922")
    win, lo_, hi_ = (3.0, 3.2), (2.8, 2.9), (3.3, 3.4)
    nw = int(inside(M, *win).sum())
    ns_ = int(inside(M, *lo_).sum() + inside(M, *hi_).sum())
    nb = ns_ * (win[1] - win[0]) / ((lo_[1] - lo_[0]) + (hi_[1] - hi_[0]))
    add("jpsi.window_count", nw, "rows", "3.0 <= M < 3.2 GeV")
    add("jpsi.sideband_count", ns_, "rows", "2.8-2.9 and 3.3-3.4 GeV")
    add("jpsi.N_bkg", r(nb, 2), "candidates", "sidebands x 0.2/0.2")
    add("jpsi.N_sig_count", r(nw - nb, 2), "candidates", "count and subtract")
    add("jpsi.N_sig_count_err", r(math.sqrt(nw + nb), 2), "candidates", "sqrt(n + N_bkg) (scale 1)")
    add("jpsi.z_count", r((nw - nb) / math.sqrt(nb), 2), "", "N_sig / sqrt(N_bkg)")
    bw = 0.01
    edges = np.arange(2.8, 3.4 + 1e-9, bw)
    n, _ = np.histogram(M, edges)
    xx = 0.5 * (edges[1:] + edges[:-1])
    err = np.sqrt(np.maximum(n, 1))
    f = lambda x, N, mu, s, a, b: N * bw / (s * math.sqrt(2 * math.pi)) * np.exp(-0.5 * ((x - mu) / s) ** 2) \
        + a * (x - 3.1) + b
    p, c = curve_fit(f, xx, n, p0=[nw - nb, 3.097, 0.03, 0.0, float(n[:5].mean())],
                     sigma=err, absolute_sigma=True, maxfev=20000)
    e = np.sqrt(np.diag(c))
    chi = float((((n - f(xx, *p)) / err) ** 2).sum())
    add("jpsi.fit_N_sig", r(p[0], 1), "candidates", "Gaussian on a line, 2.8-3.4 GeV, 60 bins of 10 MeV")
    add("jpsi.fit_N_sig_err", r(e[0], 1), "candidates", "")
    add("jpsi.fit_mu", r(p[1] * 1000, 2), "MeV", "")
    add("jpsi.fit_mu_err", r(e[1] * 1000, 2), "MeV", "")
    add("jpsi.fit_sigma", r(abs(p[2]) * 1000, 2), "MeV", "")
    add("jpsi.fit_sigma_err", r(e[2] * 1000, 2), "MeV", "")
    add("jpsi.fit_chi2", r(chi, 2), "", "")
    add("jpsi.fit_ndf", len(xx) - 5, "", "")
    add("jpsi.rows_2.8_3.4", int(inside(M, 2.8, 3.4).sum()), "rows", "rows in the fit range")
    add("jpsi.pdg_mass", 3096.900, "MeV", "published, opened 17 Dec 2026", "3096.9",
        source="https://pdglive.lbl.gov/DataBlock.action?node=M070M",
        quote="J/psi(1S) mass, OUR AVERAGE 3096.900 +- 0.006 MeV, 2026 Review of Particle Physics")


def published():
    P = [
        ("pub.pdg_d0_mass", PDG_D0_MASS, "MeV", "https://pdglive.lbl.gov/DataBlock.action?node=S032M",
         "OUR FIT 1864.84 ±0.04 MeV (2026 release); OUR AVERAGE 1864.85 ±0.04", "1864.84"),
        ("pub.pdg_d0_mass_err", PDG_D0_MASS_ERR, "MeV", "same", "±0.04", "0.04"),
        ("pub.pdg_d0_tau", PDG_D0_TAU_FS / 1000, "ps", "https://pdglive.lbl.gov/DataBlock.action?node=S032T",
         "OUR AVERAGE 410.3 ±1.0 (10^-15 s), 2026 release", "0.410"),
        ("pub.pdg_k_mass", PDG_K_MASS, "MeV", "https://pdglive.lbl.gov/DataBlock.action?node=S010M",
         "OUR FIT 493.677 ±0.015 MeV, 2026", "493.677"),
        ("pub.pdg_pi_mass", PDG_PI_MASS, "MeV", "https://pdglive.lbl.gov/DataBlock.action?node=S008M",
         "OUR FIT 139.57039 ±0.00018 MeV, 2026", "139.570"),
        ("pub.hbar", HBAR_EV_S, "eV s", "https://physics.nist.gov/cgi-bin/cuu/Value?hbarev",
         "6.582 119 569... x 10-16 eV s (2022 CODATA)", None),
        ("pub.atlas_higgs_z", 5.9, "standard deviations", "https://arxiv.org/abs/1207.7214",
         "a significance of 5.9 standard deviations, corresponding to a background fluctuation probability of 1.7x10^-9",
         "5.9"),
        ("pub.atlas_higgs_p", 1.7e-9, "", "https://arxiv.org/abs/1207.7214", "same line", "1.7e-9"),
        ("pub.atlas_higgs_mass", 126.0, "GeV", "https://arxiv.org/abs/1207.7214",
         "a measured mass of 126.0 +/- 0.4(stat) +/- 0.4(sys) GeV; Phys.Lett. B716 (2012) 1-29", "126.0"),
        ("pub.cms_higgs_z", 5.0, "standard deviations (local)", "https://arxiv.org/abs/1207.7235",
         "with a local significance of 5.0 standard deviations, at a mass near 125 GeV", "5.0"),
        ("pub.cms_higgs_mass", 125.3, "GeV", "https://arxiv.org/abs/1207.7235",
         "a mass of 125.3 +/- 0.4 (stat.) +/- 0.5 (syst.) GeV; Phys. Lett. B 716 (2012) 30", "125.3"),
        ("pub.higgs_date", "4 July 2012", "", "https://home.cern/science/physics/higgs-boson",
         "On 4 July 2012, the ATLAS and CMS collaborations announced the discovery of a new particle to a packed auditorium at CERN.",
         None),
        ("pub.atlas_750_local", [3.8, 3.9], "standard deviations", "https://arxiv.org/abs/1606.03833",
         "with local significances of 3.8 and 3.9 standard deviations ... 3.2 fb-1 at sqrt(s) = 13 TeV; JHEP 09 (2016) 001",
         None),
        ("pub.atlas_750_global", 2.1, "standard deviations", "https://arxiv.org/abs/1606.03833",
         "The global significances are estimated to be 2.1 standard deviations for both analyses.", "2.1"),
        ("pub.cms_750_local", 3.4, "standard deviations", "https://arxiv.org/abs/1606.04093",
         "The local significance of the excess is approximately 3.4 standard deviations. (19.7 and 3.3 fb-1 at 8 and 13 TeV); Phys. Rev. Lett. 117, 051802 (2016)",
         "3.4"),
        ("pub.cms_750_global", 1.6, "standard deviations", "https://arxiv.org/abs/1606.04093",
         "The significance is reduced to 1.6 standard deviations", "1.6"),
        ("pub.cms_2016_lumi", 12.9, "fb-1", "https://arxiv.org/abs/1609.02507",
         "integrated luminosity of 12.9 inverse femtobarns ... No significant excess is observed; Phys. Lett. B 767 (2017) 147",
         "12.9"),
        ("pub.atlas_2016_lumi", 15.4, "fb-1",
         "https://inspirehep.net/api/literature?q=reportnumber:ATLAS-CONF-2016-059",
         "ATLAS-CONF-2016-059: Search for scalar diphoton resonances with 15.4 fb-1 of data collected at sqrt(s)=13 TeV in 2015 and 2016; a deviation ... 3.4 standard deviations ... in the 2015 data for a resonance mass hypothesis of 730 GeV",
         "15.4"),
        ("pub.atlas_2017_lumi", 36.7, "fb-1", "https://arxiv.org/abs/1707.04147",
         "integrated luminosity of 36.7 fb-1 ... No significant deviation from the Standard Model is observed; Phys. Lett. B 775 (2017) 105",
         "36.7"),
        ("pub.dec2015_local", "ATLAS 3.6, CMS 2.6", "standard deviations",
         "https://physicstoday.aip.org/news/prospective-particle-disappears-in-new-lhc-data",
         "SECONDARY (Physics Today, 5 Aug 2016): The statistical significance of the bump at around 750 GeV was 2.6 σ for CMS and 3.6 σ for ATLAS. "
         "Primary notes ATLAS-CONF-2015-081 (15 Dec 2015, 3.2 fb-1, global about 2) and CMS-PAS-EXO-15-004 (2.6 fb-1) opened on INSPIRE: abstracts give no local value",
         "3.6, 2.6"),
        ("pub.feynman", "The first principle is that you must not fool yourself—and you are the easiest person to fool.",
         "", "https://calteches.library.caltech.edu/51/2/CargoCult.htm",
         "Caltech’s 1974 commencement address", None),
        ("pub.opera_early_ns", 60.7, "ns", "https://arxiv.org/abs/1109.4897v1",
         "An early arrival time of CNGS muon neutrinos ... (60.7 ± 6.9 (stat.) ± 7.4 (sys.)) ns; v4 (12 Jul 2012): (6.5 +/- 7.4(stat.)(+8.3 -8.0 sys.)) ns, JHEP10(2012)093",
         "6e1"),
        ("pub.opera_baseline_km", 730, "km", "https://arxiv.org/abs/1109.4897",
         "over a baseline of about 730 km", "730"),
        ("pub.opera_dates", "23 Sep 2011 seminar; 23 Feb 2012 two effects; 8 Jun 2012 fibre fault", "",
         "https://home.cern/opera-experiment-reports-anomaly-in-flight-time-of-neutrinos-from-cern-to-gran-sasso/",
         "The first possible effect concerns an oscillator used to provide the time stamps for GPS synchronizations ... the optical fibre connector that brings the external GPS signal to the OPERA master clock",
         None),
        ("pub.icarus_events", 7, "events", "https://arxiv.org/abs/1203.3433",
         "The ICARUS T600 detector has collected 7 beam-associated events ... compatible with the simultaneous arrival of all events with equal speed, the one of light; Phys. Lett. B 713 (2012) 17-22 (Crossref)",
         "7"),
    ]
    for name, val, unit, src, quote, brief in P:
        add(name, val, unit, "published, opened 17 Dec 2026", brief, source=src, quote=quote)

    # The LHCb R_K correction (owner's default, decisions log of 21 Dec 2026;
    # improvements K7). Both papers read in full on 22 Dec 2026.
    RK21 = "https://arxiv.org/abs/2103.11769"
    RK22 = "https://arxiv.org/abs/2212.09153"
    OPERA12 = "https://arxiv.org/abs/1109.4897v4"
    Q = [
        ("pub.rk2021", 0.846, "", RK21,
         "RK (1.1 < q2 < 6.0 GeV2/c4) = 0.846 +0.042 -0.039 (stat) +0.013 -0.012 (syst) ... Combining the uncertainties gives RK = 0.846 +0.044 -0.041; Nature Physics 18 (2022) 277"),
        ("pub.rk2021_err_up", 0.044, "", RK21, "combined uncertainty"),
        ("pub.rk2021_err_down", 0.041, "", RK21, "combined uncertainty"),
        ("pub.rk2021_z", 3.1, "standard deviations", RK21,
         "consistent with the SM expectation, 1.00 +- 0.01, at the level of 0.10% (3.1 standard deviations)"),
        ("pub.rk_lumi", 9, "fb-1", RK21, "integrated luminosity of 9 fb-1 (2011-2018); the 2022 paper uses the same data sample"),
        ("pub.rk_sm", 1.00, "", RK21, "the SM expectation, 1.00 +- 0.01"),
        ("pub.rk2022", 0.949, "", RK22,
         "central-q2 RK = 0.949 +0.042 -0.041 (stat) +0.022 -0.022 (syst); combined 0.949 +0.048 -0.047 (Fig. 28); Phys. Rev. D 108 (2023) 032002, with PRL 131 (2023) 051803"),
        ("pub.rk2022_err_up", 0.048, "", RK22, "Fig. 28: RK central-q2 = 0.949 +0.048 -0.047"),
        ("pub.rk2022_err_down", 0.047, "", RK22, "Fig. 28"),
        ("pub.rk2022_shift_pid", 0.064, "", RK22,
         "The biggest shift (0.064 with respect to Ref. [24]) is found to be due to the more stringent PID criteria applied here, which reduce the contribution from misidentified background processes that had previously not been accounted for appropriately."),
        ("pub.rk2022_shift_fit", 0.038, "", RK22,
         "the residual misidentified backgrounds are explicitly modeled in the fit, resulting in a further shift (0.038) compared to the previous analysis. These shifts add linearly."),
        ("pub.rk2022_stat_width", 0.033, "", RK22,
         "the statistical component of the difference ... a Gaussian distribution of width 0.033"),
        ("pub.opera_early_stat", 6.9, "ns", "https://arxiv.org/abs/1109.4897v1",
         "abstract of version 1 (22 Sep 2011): (60.7 \\pm 6.9 (stat.) \\pm 7.4 (sys.)) ns"),
        ("pub.opera_early_sys", 7.4, "ns", "https://arxiv.org/abs/1109.4897v1", "same line"),
        ("pub.opera_final_ns", 6.5, "ns", OPERA12,
         "abstract of version 4 (12 Jul 2012): (6.5 +/- 7.4(stat.)((+8.3)(-8.0)sys.))ns; the version published as JHEP 10 (2012) 093"),
        ("pub.opera_final_stat", 7.4, "ns", OPERA12, "same line"),
        ("pub.opera_final_sys_up", 8.3, "ns", OPERA12, "same line"),
        ("pub.opera_final_sys_down", 8.0, "ns", OPERA12, "same line"),
        ("pub.lhcb_scale_pct", 0.03, "%", "https://arxiv.org/abs/1304.6865",
         "The largest value of |alpha| found in these studies is 0.03% ... Conservatively, this is taken as the uncertainty on the calibrated momentum scale. JHEP 06 (2013) 065; the scale is calibrated with B+ -> J/psi K+ and J/psi -> mu+ mu-"),
        ("pub.lhcb_d0_mass_2013", 1864.75, "MeV", "https://arxiv.org/abs/1304.6865",
         "M(D0) = 1864.75 +- 0.15 (stat) +- 0.11 (syst) MeV/c^2, from D0 -> K+ K- K- pi+"),
    ]
    for name, val, unit, src, quote in Q:
        add(name, val, unit, "published, opened 22 Dec 2026", None, source=src, quote=quote)
    add("rk.diff", r(0.949 - 0.846, 3), "", "2022 minus 2021, same 9 fb-1 of data")
    add("rk.shifts_sum", r(0.064 + 0.038, 3), "", "the two systematic shifts, added linearly")
    add("rk2021.z_from_1", r((1.0 - 0.846) / 0.044, 2), "", "(1 - 0.846) / 0.044, the upper ±; the paper quotes 3.1 from its likelihood")
    add("rk2022.z_from_1", r((1.0 - 0.949) / 0.048, 2), "", "(1 - 0.949) / 0.048")


if __name__ == "__main__":
    main()
