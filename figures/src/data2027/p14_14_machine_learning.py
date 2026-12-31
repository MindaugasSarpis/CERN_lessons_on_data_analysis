#!/usr/bin/env python
"""P14 · Machine Learning: every number of the brief, computed from the files.

Brief: docs/superpowers/specs/2027-briefs/P14-14-machine-learning.md; the plan of
22 December 2026: docs/superpowers/specs/2026-12-22-course-2027-week-14-plan.md
(row 100000 and one question of Faraday's Lecture IV followed through every rule).
Run with the canonical env, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p14_14_machine_learning.py

Inputs (fetched once into a cache OUTSIDE the repository, then checked
against the SHA-256 recorded below before any number is computed):

  A. ATLAS Higgs ML challenge 2014, CERN Open Data record 328
  B. Faraday, "The Chemical History of a Candle", Project Gutenberg 14474
  C. GHCN-Daily, station LH000026730 (Vilnius), NOAA NCEI

Outputs (lectures/content/data2027/):

  p14.json             name -> {value, unit, how[, source, quote]}
  p14_scores.json      cumulative counts for ThresholdCounts (sets mt, neuron30, neuron30_weight);
                       neuron30 also in recorded collisions (KaggleWeight); per set the axis, the
                       histogram's bin and the cuts of the slides
  p14_points.csv       2000 training rows for the static figure of the points (MeV integers)
  p14_points.json      PerceptronPlayground: the same 2000 rows to draw, all 250 000 training rows
                       packed for the exact count, the sliders' ranges, the presets and the states of
                       two trainings (train mode)
  p14_shares.json      SigmoidShares: the share of signal per 10 GeV of x1 (0-150 GeV), row 100000, the cut
                       at 30 GeV and the neuron trained on x1 alone
  p14_text.json        the NextWordCounts passage and its other sentences, the vocabulary and every counted pair; the
                       generated lines and the twenty-word draws of SoftmaxTemperature
  p14_attention.json   the contexts "a piece of ___" and "of the carbonic ___": rows, lists, weights,
                       weighted means, the mean loss against the score, and the loss of the text's
                       word with the weight fixed at one place
  p14_wordlists.json   WordLists: two trained numbers for every word and three for every next word
                       (the states of 3000 passes of the lecture's own step), the nearest words, the
                       drawn lines

The pieces of words (candle_pieces): the 28 different characters of the 2450 words are the first
pieces; inside the words, each word counted as often as it stands in the text, the pair of
neighbouring pieces that stands most often is joined into a new piece, and the count is made again
(byte pair encoding on letters; Sennrich et al., 2015). A tie goes to the pair first in the
alphabet (the left piece, then the right one).

Deterministic: fixed seeds, sorted keys, floats rounded to 8 significant digits. The training of
the word lists runs its matrix products on one thread (train_lists says why).
"""
from __future__ import annotations

import base64
import collections
import gzip
import hashlib
import io
import json
import math
import os
import random
import re
import sys
import time
import urllib.request
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

CACHE = Path(os.environ.get("COURSE2027_CACHE",
                            "~/claude_sessions/data-cache/course2027")).expanduser() / "p14"
REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
FAST = "--fast" in sys.argv          # skip the slow scikit-learn fits (seminar) and the repeated runs of the
                                     # word lists (other seeds, Lectures I-V): never commit what --fast writes

# ---------------------------------------------------------------- the files
FILES = {
    "atlas": {
        "name": "atlas-higgs-challenge-2014-v2.csv.gz",
        "urls": [
            "https://opendata.cern.ch/record/328/files/atlas-higgs-challenge-2014-v2.csv.gz",
            # the same file on CERN's EOS, served by opendata.cern.ch; it answered on
            # 17 Dec 2026 while the record page gave HTTP 504
            "https://opendata.cern.ch/eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014-v2.csv.gz",
        ],
        "bytes": 65630848,
        "sha256": "f370a6c17b2c8f552fb4620385cf8667f9943a5b1afb3f7c6ead84510d04a8dc",
        # the checksum CERN Open Data publishes in the record's metadata
        "adler32": "e4717bbe",
    },
    "candle": {
        "name": "pg14474.txt",
        "urls": ["https://www.gutenberg.org/cache/epub/14474/pg14474.txt"],
        "bytes": 246936,
        "sha256": "ee17c709443e87dd8d36e2f8d7065e54344bc5182e0dc856c08f058fbd9b013f",
    },
    "vilnius": {
        "name": "LH000026730.csv",
        "urls": ["https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv"],
        "bytes": 6119696,
        "sha256": "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071",
    },
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def adler32(path: Path) -> str:
    a = 1
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            a = zlib.adler32(chunk, a)
    return format(a, "08x")


def fetch(key: str) -> Path:
    spec = FILES[key]
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / spec["name"]
    if not path.exists():
        last = None
        for url in spec["urls"]:
            for attempt in range(3):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "course-data-script"})
                    with urllib.request.urlopen(req, timeout=600) as r, open(path.with_suffix(".part"), "wb") as f:
                        while chunk := r.read(1 << 20):
                            f.write(chunk)
                    path.with_suffix(".part").rename(path)
                    break
                except Exception as e:  # noqa: BLE001 - report and try the next address
                    last = e
                    print(f"  {url}: {e}; retry", file=sys.stderr)
                    time.sleep(5)
            if path.exists():
                break
        if not path.exists():
            raise SystemExit(f"could not fetch {key}: {last}")
    size = path.stat().st_size
    digest = sha256(path)
    if size != spec["bytes"] or digest != spec["sha256"]:
        raise SystemExit(f"{path}: {size} bytes, sha256 {digest}; expected "
                         f"{spec['bytes']} and {spec['sha256']}. The source changed: "
                         "check it and record the new checksum.")
    if "adler32" in spec and adler32(path) != spec["adler32"]:
        raise SystemExit(f"{path}: adler32 differs from the record's {spec['adler32']}")
    return path


# ---------------------------------------------------------------- recording
NUM: dict[str, dict] = {}
SHARES: dict = {}          # p14_shares.json (SigmoidShares), filled by part_atlas


def _clean(v):
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        v = float(v)
        if v == 0 or not math.isfinite(v):
            return v
        return float(f"{v:.8g}")
    if isinstance(v, (list, tuple)):
        return [_clean(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _clean(x) for k, x in v.items()}
    return v


def put(name: str, value, unit: str, how: str, **extra):
    if name in NUM:
        raise KeyError(f"{name} recorded twice")
    NUM[name] = {"value": _clean(value), "unit": unit, "how": how, **extra}


def sigmoid(u):
    return 1.0 / (1.0 + np.exp(-u))


def mulberry32(seed: int):
    """The generator of lectures/content/components/demo/rng.js, bit for bit: the demos draw with it,
    so a line or a tally written here is the one the slide shows."""
    M = 0xFFFFFFFF
    a = seed & M
    def imul(x, y_):
        return (x * y_) & M
    def nxt():
        nonlocal a
        a = (a + 0x6D2B79F5) & M
        t = imul(a ^ (a >> 15), 1 | a)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & M) ^ t
        return ((t ^ (t >> 14)) & M) / 4294967296
    return nxt


def draw_index(weights, r):
    """The first index whose running sum of the weights passes r x total (r in [0, 1)); as the demos draw."""
    x = r * sum(weights)
    run = 0
    for k, w_ in enumerate(weights):
        run += w_
        if x < run:
            return k
    return len(weights) - 1


def counts(pred, y):
    """Four counts with signal = 1: kept (TP), lost (FN), false alarms (FP), rejected (TN)."""
    pred = np.asarray(pred, bool)
    y = np.asarray(y, bool)
    tp = int(np.sum(pred & y)); fn = int(np.sum(~pred & y))
    fp = int(np.sum(pred & ~y)); tn = int(np.sum(~pred & ~y))
    return {"signal_kept": tp, "signal_lost": fn, "false_alarms": fp,
            "background_rejected": tn, "right": tp + tn, "rows": tp + fn + fp + tn}


def shares(c):
    tp, fn, fp, tn = c["signal_kept"], c["signal_lost"], c["false_alarms"], c["background_rejected"]
    return {"efficiency": tp / (tp + fn), "false_alarm_rate": fp / (fp + tn),
            "purity": tp / (tp + fp) if tp + fp else float("nan"),
            "accuracy": (tp + tn) / (tp + fn + fp + tn)}


def mean_loss(yhat, y):
    p = np.where(y == 1, yhat, 1.0 - yhat)
    return float(np.mean(-np.log(p)))


# ================================================================ A. record 328
def part_atlas():
    path = fetch("atlas")
    raw = path.read_bytes()
    unpacked = gzip.decompress(raw)
    put("atlas_file_bytes_gz", len(raw), "bytes", "size of atlas-higgs-challenge-2014-v2.csv.gz")
    put("atlas_file_bytes_csv", len(unpacked), "bytes", "size of the CSV once unpacked")
    put("atlas_file_mib_csv", len(unpacked) / 2**20, "MiB", "unpacked bytes / 2^20")
    put("atlas_sha256", FILES["atlas"]["sha256"], "", "sha256 of the .csv.gz")
    put("atlas_adler32", FILES["atlas"]["adler32"], "", "adler32 of the .csv.gz; equals the record's metadata")
    first_line = unpacked.split(b"\n", 2)[1].decode()
    put("atlas_first_row", first_line, "", "the first data row of the file, verbatim")
    df = pd.read_csv(io.BytesIO(unpacked))
    del unpacked
    put("atlas_rows", len(df), "rows", "rows of the file")
    put("atlas_columns", df.shape[1], "columns", "columns of the file")
    feats = [c for c in df.columns if c.startswith(("DER_", "PRI_"))]
    put("atlas_n_der", sum(c.startswith("DER_") for c in feats), "columns", "columns named DER_*")
    put("atlas_n_pri", sum(c.startswith("PRI_") for c in feats), "columns", "columns named PRI_*")

    y_all = (df["Label"] == "s").to_numpy()
    # KaggleSet x Label
    tab = {}
    for ks in ["t", "b", "v", "u"]:
        m = (df["KaggleSet"] == ks).to_numpy()
        tab[ks] = {"rows": int(m.sum()), "background": int((m & ~y_all).sum()), "signal": int((m & y_all).sum())}
    tab["all"] = {"rows": len(df), "background": int((~y_all).sum()), "signal": int(y_all.sum())}
    put("atlas_kaggleset_table", tab, "rows", "rows by KaggleSet and Label")
    put("baseline_v_share", tab["v"]["background"] / tab["v"]["rows"], "share", "always background on the rows of KaggleSet v")
    ks = df["KaggleSet"].to_numpy()
    t_idx = np.flatnonzero(ks == "t"); b_idx = np.flatnonzero(ks == "b")
    put("atlas_train_rows_are_first_block", bool(t_idx[0] == 0 and t_idx[-1] == len(t_idx) - 1), "",
        "the training rows (KaggleSet t) are rows 1..250000 of the file")
    put("atlas_train_eventid_range", [int(df["EventId"].iloc[t_idx[0]]), int(df["EventId"].iloc[t_idx[-1]])],
        "", "EventId of the first and last training row")
    put("atlas_test_rows_first_last_row", [int(b_idx[0]) + 1, int(b_idx[-1]) + 1], "row number (1 = first data row)",
        "row numbers of the first and last test row (KaggleSet b)")
    put("atlas_test_rows_contiguous", bool(b_idx[-1] - b_idx[0] + 1 == len(b_idx)), "",
        "whether the test rows form one block")
    # longest run of consecutive test rows
    runs = np.diff(np.flatnonzero(np.diff(np.r_[0, (ks == "b").astype(np.int8), 0]) != 0))[::2]
    put("atlas_test_rows_longest_run", int(runs.max()), "rows", "longest run of consecutive test rows in file order")
    put("atlas_rows_after_250000", int(len(df) - 250000), "rows", "rows 250 001 to the end of the file")

    # -999 marks
    marked = {c: int((df[c] == -999.0).sum()) for c in feats if (df[c] == -999.0).any()}
    put("atlas_marked_columns", len(marked), "columns", "columns that hold -999.0 on some row")
    put("atlas_marked_rows_by_column", marked, "rows", "rows with -999.0, per column")
    put("atlas_mmc_marked_rows", marked["DER_mass_MMC"], "rows", "DER_mass_MMC == -999.0, all rows")
    put("atlas_mmc_marked_share", marked["DER_mass_MMC"] / len(df), "share", "of all rows")
    lead = ["PRI_jet_leading_pt", "PRI_jet_leading_eta", "PRI_jet_leading_phi"]
    two = [c for c in marked if c not in lead and c != "DER_mass_MMC"]
    put("atlas_leading_jet_marked_rows", marked[lead[0]], "rows", "rows with -999.0 in the three leading-jet columns",
        same_in_all_three=len({marked[c] for c in lead}) == 1)
    put("atlas_two_jet_columns", len(two), "columns", "columns needing two jets: " + ", ".join(two))
    put("atlas_two_jet_marked_rows", marked[two[0]], "rows", "rows with -999.0 in the two-jet columns",
        same_in_all=len({marked[c] for c in two}) == 1)
    put("atlas_leading_jet_marked_share", marked[lead[0]] / len(df), "share", "of all rows")
    put("atlas_two_jet_marked_share", marked[two[0]] / len(df), "share", "of all rows")
    anymark = (df[feats] == -999.0).any(axis=1).to_numpy()
    put("atlas_rows_without_mark", int((~anymark).sum()), "rows", "rows with no -999.0 in any column")

    mmc = df["DER_mass_MMC"].to_numpy()
    put("atlas_mmc_mean_with_marks", mmc.mean(), "GeV", "mean of DER_mass_MMC over all rows, -999.0 included")
    put("atlas_mmc_mean_without_marks", mmc[mmc != -999.0].mean(), "GeV", "mean over rows with a value")
    mk = mmc == -999.0
    put("atlas_mmc_marked_signal_rows", int((mk & y_all).sum()), "rows", "signal rows among those with the mark")
    put("atlas_mmc_marked_signal_share", (mk & y_all).sum() / mk.sum(), "share", "signal among rows with the mark")
    put("atlas_mmc_unmarked_signal_share", (~mk & y_all).sum() / (~mk).sum(), "share", "signal among rows with a value")

    # Weight
    w = df["Weight"].to_numpy()
    sig_w = np.unique(w[y_all])
    put("atlas_weight_signal_values", sig_w.tolist(), "", "distinct values of Weight on signal rows")
    put("atlas_weight_background_min", w[~y_all].min(), "", "smallest Weight on a background row")
    put("atlas_weight_background_max", w[~y_all].max(), "", "largest Weight on a background row")
    put("atlas_weight_signal_max", w[y_all].max(), "", "largest Weight on a signal row")
    put("atlas_weight_sum_signal", w[y_all].sum(), "collisions", "sum of Weight over signal rows")
    put("atlas_weight_sum_background", w[~y_all].sum(), "collisions", "sum of Weight over background rows")
    put("atlas_weight_signal_share_of_sum", w[y_all].sum() / w.sum(), "share", "signal's share of the summed Weight")
    put("atlas_signal_share_of_rows", y_all.mean(), "share", "signal's share of the rows")
    put("atlas_weight_below_0p01", {"signal": int((w[y_all] < 0.01).sum()), "background": int((w[~y_all] < 0.01).sum())},
        "rows", "rows with Weight < 0.01, by label (all 818 238 rows)")
    def tenth_decades(v):
        k, c = np.unique(np.floor(np.log10(v) * 10 + 1e-12).astype(int), return_counts=True)
        return {str(int(a)): int(b) for a, b in zip(k, c)}
    put("weight_bins", {"signal": tenth_decades(w[y_all]), "background": tenth_decades(w[~y_all])}, "rows",
        "rows per tenth of a decade of Weight, all rows: bin k holds 10^(k/10) <= Weight < 10^((k+1)/10); empty bins left out")

    # ---------------------------------------------------- training rows
    tr = df[ks == "t"].reset_index(drop=True)
    te = df[ks == "b"].reset_index(drop=True)
    y = (tr["Label"] == "s").to_numpy().astype(np.int8)
    yt = (te["Label"] == "s").to_numpy().astype(np.int8)
    put("train_rows", len(tr), "rows", "KaggleSet t")
    put("test_rows", len(te), "rows", "KaggleSet b")
    wtr = tr["Weight"].to_numpy()
    s_w = wtr.std(ddof=1)
    put("train_weight_s", s_w, "", "s (ddof 1) of Weight on the training rows")
    gap = w[~y_all].min() - w[y_all].max()
    put("weight_gap", [w[y_all].max(), w[~y_all].min()], "", "largest signal Weight, smallest background Weight (all rows)")
    put("weight_gap_over_s", gap / s_w, "", "(gap between the classes) / s of Weight on the training rows")

    nb, ns = int((y == 0).sum()), int((y == 1).sum())
    put("train_baseline_background_right", nb, "rows", "always background, training rows")
    put("train_baseline_background_share", nb / len(y), "share", "164 333 / 250 000")
    put("train_baseline_signal_right", ns, "rows", "always signal, training rows")
    put("train_baseline_signal_share", ns / len(y), "share", "85 667 / 250 000")
    put("test_baseline_background_right", int((yt == 0).sum()), "rows", "always background, test rows")
    put("test_baseline_background_share", (yt == 0).mean(), "share", "on the 100 000 test rows")

    # x1, x2 in MeV as integers (the file has at most three decimals)
    x1 = tr["DER_mass_transverse_met_lep"].to_numpy(); x2 = tr["PRI_tau_pt"].to_numpy()
    x1m = np.rint(x1 * 1000).astype(np.int64); x2m = np.rint(x2 * 1000).astype(np.int64)
    assert np.allclose(x1m / 1000, x1, atol=1e-9) and np.allclose(x2m / 1000, x2, atol=1e-9)
    x1t = te["DER_mass_transverse_met_lep"].to_numpy(); x2t = te["PRI_tau_pt"].to_numpy()
    x1tm = np.rint(x1t * 1000).astype(np.int64); x2tm = np.rint(x2t * 1000).astype(np.int64)
    a1 = df["DER_mass_transverse_met_lep"].to_numpy(); a2 = df["PRI_tau_pt"].to_numpy()
    put("x1_marked_rows", int((a1 == -999.0).sum()), "rows", "transverse mass == -999.0, all rows")
    put("x2_marked_rows", int((a2 == -999.0).sum()), "rows", "tau momentum == -999.0, all rows")
    put("x1_range_all", [a1.min(), a1.max()], "GeV", "min and max of DER_mass_transverse_met_lep, all rows")
    put("x2_range_all", [a2.min(), a2.max()], "GeV", "min and max of PRI_tau_pt, all rows")
    put("x1_train_mean", x1.mean(), "GeV", "mean on the training rows")
    put("x1_train_s", x1.std(ddof=1), "GeV", "s (ddof 1) on the training rows")
    put("x2_train_mean", x2.mean(), "GeV", "mean on the training rows")
    put("x2_train_s", x2.std(ddof=1), "GeV", "s (ddof 1) on the training rows")

    # histograms per 10 GeV, last bin 150 and above
    edges = list(range(0, 160, 10))
    def hist(sel):
        out = []
        for lo in edges:
            hi = lo + 10
            m = (x1m >= lo * 1000) & ((x1m < hi * 1000) if lo < 150 else True)
            out.append(int((m & sel).sum()))
        return out
    hs, hb = hist(y == 1), hist(y == 0)
    put("x1_hist_signal", hs, "rows", "training signal rows per 10 GeV of x1 from 0; last bin 150 and above")
    put("x1_hist_background", hb, "rows", "training background rows per 10 GeV of x1; last bin 150 and above")
    put("x1_share_signal_per_bin", [s / (s + b) for s, b in zip(hs, hb)], "share", "signal / (signal + background) per bin")
    put("x1_bin_rows", [s + b for s, b in zip(hs, hb)], "rows", "rows per bin")
    put("x1_share_signal_per_bin_pm", [math.sqrt(s) / (s + b) * math.sqrt(1 - s / (s + b)) for s, b in zip(hs, hb)],
        "share", "± of each bin's share: sqrt(n)/N x sqrt(1 - share)")

    # the cut "signal if x1 < cut", exact in MeV
    def cutc(cut_mev, a=x1m, yy=y):
        return counts(a < cut_mev, yy == 1)
    table = {}
    for cut in ["20", "28.4", "30", "40", "60", "66.7", "70", "80"]:
        c = cutc(int(round(float(cut) * 1000)))
        table[cut] = {**c, **shares(c)}
    put("cut_table_train", table, "rows / share", "signal if x1 < cut, training rows; exact in MeV")
    grid = np.arange(0, 9688) * 100  # 0.0 .. 968.7 GeV in 0.1 GeV steps (MeV)
    order = np.sort(x1m[y == 1]); orderb = np.sort(x1m[y == 0])
    kept_s = np.searchsorted(order, grid, side="left"); kept_b = np.searchsorted(orderb, grid, side="left")
    right = kept_s + (nb - kept_b)
    i = int(np.argmax(right))
    put("cut_best_0p1", grid[i] / 1000, "GeV", "cut with the most training rows right, 0.1 GeV steps (first maximum)")
    put("cut_best_0p1_right", int(right[i]), "rows", "rows right at that cut")
    put("cut_best_0p1_ties", int((right == right[i]).sum()), "cuts", "grid cuts sharing the maximum")
    for cm, cf in [(1, 1), (5, 1)]:
        cost = (ns - kept_s) * cm + kept_b * cf
        j = int(np.argmin(cost))
        put(f"cost_cheapest_0p1_miss{cm}", grid[j] / 1000, "GeV", f"cheapest cut, 0.1 GeV steps, miss costs {cm}, false alarm {cf}")
        put(f"cost_cheapest_0p1_miss{cm}_cost", int(cost[j]), "", "its cost")
        put(f"cost_cheapest_0p1_miss{cm}_counts", [int(ns - kept_s[j]), int(kept_b[j])], "rows", "signal lost, false alarms at the cheapest cut")
        g1 = grid[::10]; c1 = cost[::10]; j1 = int(np.argmin(c1))
        put(f"cost_cheapest_1gev_miss{cm}", g1[j1] / 1000, "GeV", "cheapest cut in 1 GeV steps")
        put(f"cost_table_miss{cm}", {k: table[k]["signal_lost"] * cm + table[k]["false_alarms"] * cf
                                     for k in ["20", "30", "40", "60", "70", "80"]}, "", "cost at the slide's cuts")
    # ThresholdCounts 'mt': cumulative counts 0..300 GeV in 0.1 steps
    mt_steps = 3001
    scores = {"mt": {"unit": "GeV", "direction": "signal below", "step": 0.1, "start": 0.0,
                     "rule": "kept = x1 < cut", "rows": len(y), "signal": ns, "background": nb,
                     "signal_kept": kept_s[:mt_steps].tolist(), "background_kept": kept_b[:mt_steps].tolist(),
                     # what ThresholdCounts draws with: the axis (the kit's symbol markup), the part of it shown,
                     # the histogram's bin and the pointer's step in steps of the cut, the cuts of the slides
                     "axis": "transverse mass *x*_1 (GeV)", "rows_name": "training rows", "shown": [0.0, 150.0],
                     "bin_steps": 50, "drag_steps": 10, "digits": 1, "stops": [20.0, 28.4, 30.0, 40.0, 60.0]}}

    # best single cut over every column (both directions), training rows
    def best_cut(col_tr, yy):
        v = np.asarray(col_tr, float)
        o = np.argsort(v, kind="stable"); vs = v[o]; ys = yy[o]
        cs = np.cumsum(ys); cb = np.cumsum(1 - ys)
        last = np.r_[np.flatnonzero(vs[1:] != vs[:-1]), len(vs) - 1]  # last index of each value
        S, B = cs[-1], cb[-1]
        below_sig = cs[last] + (B - cb[last])           # signal if x <= v
        above_sig = (S - cs[last]) + cb[last]           # signal if x > v
        best = None
        for arr, d in [(below_sig, "below"), (above_sig, "above")]:
            k = int(np.argmax(arr))
            thr = (vs[last[k]] + vs[last[k] + 1]) / 2 if last[k] + 1 < len(vs) else vs[last[k]]
            cand = (int(arr[k]), d, float(thr))
            if best is None or cand[0] > best[0]:
                best = cand
        # also the empty partition (always one class)
        return best
    cols31 = feats + ["Weight"]
    per_col = {}
    for c in cols31:
        r, d, thr = best_cut(tr[c].to_numpy(), y)
        yhat = (te[c].to_numpy() <= thr) if d == "below" else (te[c].to_numpy() > thr)
        per_col[c] = {"train_right": r, "direction": d, "threshold": thr,
                      "test_right": int((yhat == (yt == 1)).sum())}
    put("best_single_cut_per_column", per_col, "rows",
        "best cut per column on the training rows (every distinct split, both directions; threshold midway "
        "between the two training values), applied to the test rows")
    ranked = sorted(feats, key=lambda c: -per_col[c]["train_right"])
    put("best_single_cut_30_column", ranked[0], "", "column of the best single cut over the 30 columns")
    put("best_single_cut_30_train_share", per_col[ranked[0]]["train_right"] / len(y), "share", "its training accuracy")
    put("second_best_single_cut_30", [ranked[1], per_col[ranked[1]]["train_right"] / len(y)], "share",
        "the next column and its training accuracy")
    r31 = sorted(cols31, key=lambda c: -per_col[c]["train_right"])
    put("best_single_cut_31_column", r31[0], "", "column of the best single cut over the 31 columns")
    put("best_single_cut_31_threshold", per_col[r31[0]]["threshold"], "", "its threshold (midway in the gap)")
    put("best_single_cut_31_test_right", per_col[r31[0]]["test_right"], "rows", "test rows right")
    loo = {}
    for c in cols31:
        rest = [k for k in cols31 if k != c]
        bc = max(rest, key=lambda k: per_col[k]["train_right"])
        loo[c] = {"best_column": bc, "test_right": per_col[bc]["test_right"]}
    put("leave_one_out_best_single_cut", loo, "rows",
        "for each of the 31 columns left out: the best single cut over the other 30 (found on training rows), test rows right")

    # the ± of a share
    c30 = table["30"]
    eff = c30["signal_kept"] / ns
    put("eff30", eff, "share", "49 488 / 85 667")
    put("eff30_sqrt_n_over_N", math.sqrt(c30["signal_kept"]) / ns, "share", "sqrt(49 488) / 85 667")
    put("eff30_factor", math.sqrt(1 - eff), "", "sqrt(1 - share)")
    put("eff30_pm", math.sqrt(c30["signal_kept"]) / ns * math.sqrt(1 - eff), "share", "sqrt(n)/N x sqrt(1 - share)")
    rng = np.random.default_rng(0)
    perm = rng.permutation(len(y))
    def block_effs(idx):
        out = []
        for blk in np.array_split(idx, 50):
            s_ = y[blk] == 1
            out.append(((x1m[blk] < 30000) & s_).sum() / s_.sum())
        return np.array(out)
    be = block_effs(perm)
    put("eff30_blocks_shuffled_s", be.std(ddof=1), "share",
        "training rows shuffled with numpy.random.default_rng(0).permutation, 50 blocks of 5000, s (ddof 1) of the 50 efficiencies")
    nbk, Nbk = c30["signal_kept"] / 50, ns / 50
    put("eff30_block_sqrt_n_over_N", math.sqrt(nbk) / Nbk, "share", "sqrt(n)/N for one block (n, N = totals / 50)")
    put("eff30_block_pm", math.sqrt(nbk) / Nbk * math.sqrt(1 - eff), "share", "the same x sqrt(1 - share)")
    put("eff30_blocks_fileorder_s", block_effs(np.arange(len(y))).std(ddof=1), "share", "50 blocks in file order, s")
    put("pm_share_0p75_of_100000", math.sqrt(75000) / 100000 * math.sqrt(0.25), "share", "sqrt(75 000)/100 000 x sqrt(0.25)")
    put("pm_share_0p75_parts", [math.sqrt(75000) / 100000, math.sqrt(0.25)], "", "sqrt(n)/N and the factor")

    # first eight rows
    first8 = tr.iloc[:8][["EventId", "DER_mass_MMC", "DER_mass_transverse_met_lep", "PRI_tau_pt", "Label"]]
    put("first_eight_rows", first8.to_dict("records"), "GeV", "EventId, DER_mass_MMC, x1, x2, Label of the first eight rows")
    y8 = y[:8]; x8 = x1[:8]; x8m = x1m[:8]
    put("first8_jumps_b", sorted((0.03 * x8).tolist()), "", "b = 0.03 x1 for the eight rows: where the count of wrong rows jumps")
    def wrong8(bm):  # b in units of 1e-6 so that the comparison is exact: signal if -30 x1m + bm > 0
        pred = (-30 * x8m + bm) > 0
        return int((pred != (y8 == 1)).sum())
    put("first8_wrong_at_b0p9", wrong8(900000), "rows", "w1 = -0.03, w2 = 0, b = 0.9: rows wrong of the eight")
    put("first8_wrong_rows_at_b0p9", [int(e) for e, p, t in zip(tr["EventId"][:8], (-30 * x8m + 900000) > 0, y8 == 1) if p != t],
        "", "EventId of the wrong rows")
    seq = []
    for bm in range(0, 5000001, 1000):
        k = wrong8(bm)
        if not seq or seq[-1] != k:
            seq.append(k)
    put("first8_wrong_sequence_b0_to_5", seq, "rows", "count of wrong rows as b goes from 0 to 5 (each value once per run)")
    def loss8(b):
        return mean_loss(sigmoid(-0.03 * x8 + b), y8)
    put("first8_mean_loss_b0p9", loss8(0.9), "", "mean loss of the eight at b = 0.9")
    bs = np.arange(0, 5.0000001, 0.001)
    ls = np.array([loss8(b) for b in bs])
    put("first8_b_min_loss", bs[int(np.argmin(ls))], "", "b with the lowest mean loss, 0.001 steps")
    put("first8_min_loss", ls.min(), "", "that lowest mean loss")
    put("first8_strip", [[float(a), "s" if t else "b"] for a, t in sorted(zip(x8, y8))], "GeV", "x1 and label, sorted by x1")

    # the mean step over the eight rows, from the cut at 30 GeV
    miss8 = y8 - sigmoid(-0.03 * x8 + 0.9)
    x28 = x2[:8]
    put("mean_step_first8", {
        "rows": [{"EventId": int(e), "label": "s" if t else "b", "x1": a, "x2": c, "yhat": t - m, "miss": m,
                  "miss_x1": m * a, "miss_x2": m * c}
                 for e, t, a, c, m in zip(tr["EventId"][:8], y8, x8, x28, miss8)],
        "mean_miss_x1": (miss8 * x8).mean(), "mean_miss_x2": (miss8 * x28).mean(), "mean_miss": miss8.mean(),
        "sum_miss_x1": (miss8 * x8).sum(), "eta": 1e-4,
        "w1_new": -0.03 + 1e-4 * (miss8 * x8).mean(), "w2_new": 1e-4 * (miss8 * x28).mean(),
        "b_new": 0.9 + 1e-4 * miss8.mean()}, "",
        "miss y - yhat and miss x input on the first eight rows at w1 = -0.03, w2 = 0, b = 0.9; the mean step with eta = 0.0001")

    # the cut as a score
    put("cutscore_right_exact", int((((-30 * x1m + 900000) > 0) == (y == 1)).sum()), "rows", "u = -0.03 x1 + 0.9 > 0, exact")
    put("cutscore_right_float", int((((-0.03 * x1 + 0.9) > 0) == (y == 1)).sum()), "rows", "the same in float64")
    put("cutscore_mean_loss", mean_loss(sigmoid(-0.03 * x1 + 0.9), y), "", "mean loss, training rows")

    # hand-set neuron -0.03, 0.04, -0.9  (exact: numerator in 1e-6)
    hand = (-30 * x1m + 40 * x2m - 900000) > 0
    ch = counts(hand, y == 1)
    put("hand_counts_train", ch, "rows", "w1 = -0.03, w2 = 0.04, b = -0.9, signal if u > 0, exact")
    put("hand_share_train", ch["right"] / len(y), "share", "")
    put("hand_counts_test", counts((-30 * x1tm + 40 * x2tm - 900000) > 0, yt == 1), "rows", "the same on the test rows, exact")
    put("hand_mean_loss", mean_loss(sigmoid(-0.03 * x1 + 0.04 * x2 - 0.9), y), "", "mean loss, training rows")
    ids = tr["EventId"].to_numpy()
    # three rows at the weights of the cut (w1 = -0.03, w2 = 0, b = 0.9): row 100000 is then
    # followed with one set of weights from the score to the update
    cut3 = {}
    for e in [100000, 100001, 100007]:
        k = int(np.flatnonzero(ids == e)[0])
        u = -0.03 * x1[k] + 0.9
        yh = float(sigmoid(u)); p = yh if y[k] == 1 else 1 - yh
        cut3[str(e)] = {"x1": x1[k], "x2": x2[k], "u": u, "yhat": yh, "p": p, "loss": -math.log(p), "label": int(y[k])}
    prod3 = math.prod(r["p"] for r in cut3.values())
    shown3 = math.prod(round(r["p"], 3) for r in cut3.values())
    put("cut_three_rows", {"rows": cut3, "product": prod3, "minus_ln_product": -math.log(prod3),
                           "loss_sum": sum(r["loss"] for r in cut3.values()),
                           "product_of_shown": shown3, "minus_ln_of_shown_product": -math.log(round(shown3, 3)),
                           "sum_of_shown_losses": sum(round(r["loss"], 3) for r in cut3.values())}, "",
        "rows 100000, 100001, 100007 through u = -0.03 x1 + 0.9 (the cut at 30 GeV as a score): yhat, the "
        "probability p given to the true label, -ln p; the product of the three p and its -ln; the same from "
        "the numbers as shown (three decimals)")
    assert abs(cut3["100000"]["yhat"] - (1 / (1 + math.exp(0.03 * x1[0] - 0.9)))) < 1e-12 and ids[0] == 100000
    put("quickcheck_21_u", -0.03 * 20 + 0.04 * 50 - 0.9, "", "x1 = 20, x2 = 50")
    put("quickcheck_21_yhat", 1 / (1 + math.exp(-0.5)), "", "sigmoid(0.5)")
    put("check3_u", -0.03 * 60 + 0.04 * 30 - 0.9, "", "-0.03 x 60 + 0.04 x 30 - 0.9")
    put("check3_yhat", 1 / (1 + math.exp(1.5)), "", "sigmoid(-1.5)")

    # one update on row 100000 from -0.03, 0, 0.9
    k0 = 0
    xa, xb = x1[k0], x2[k0]
    def L(w1, w2, b):
        return -math.log(1 / (1 + math.exp(-(w1 * xa + w2 * xb + b))))
    u0 = -0.03 * xa + 0.9; yh0 = 1 / (1 + math.exp(-u0))
    up = {"u": u0, "yhat": yh0, "loss": L(-0.03, 0, 0.9), "miss": 1 - yh0,
          "loss_w1_nudged": L(-0.03 + 1e-4, 0, 0.9), "loss_w2_nudged": L(-0.03, 1e-4, 0.9)}
    up["dloss_w1"] = up["loss_w1_nudged"] - up["loss"]; up["slope_w1"] = up["dloss_w1"] / 1e-4
    up["dloss_w2"] = up["loss_w2_nudged"] - up["loss"]; up["slope_w2"] = up["dloss_w2"] / 1e-4
    up["miss_x1"] = (1 - yh0) * xa; up["miss_x2"] = (1 - yh0) * xb
    eta = 1e-4
    w1n, w2n, bn = -0.03 + eta * (1 - yh0) * xa, 0 + eta * (1 - yh0) * xb, 0.9 + eta * (1 - yh0)
    u1 = w1n * xa + w2n * xb + bn
    up.update({"w1_new": w1n, "w2_new": w2n, "b_new": bn, "u_new": u1, "yhat_new": 1 / (1 + math.exp(-u1)),
               "loss_new": L(w1n, w2n, bn)})
    # chain of three rates (For the Curious 1)
    up["chain_du_dw1"] = xa; up["chain_dyhat_du"] = yh0 * (1 - yh0); up["chain_dloss_dyhat"] = -1 / yh0
    up["chain_product"] = xa * yh0 * (1 - yh0) * (-1 / yh0)
    put("update_row100000", up, "", "one step on row 100000 from w1 = -0.03, w2 = 0, b = 0.9, eta = 0.0001; nudges of +0.0001")
    # straight line (For the Curious 14): yhat = a x1 + b, a = 0, b = 0.5, y = 1
    m0 = (1 - 0.5) ** 2; m1 = (1 - (1e-4 * xa + 0.5)) ** 2
    put("line_update_row100000", {"miss": 0.5, "miss_sq": m0, "miss_sq_a_nudged": m1, "slope_nudge": (m1 - m0) / 1e-4,
                                  "minus_2_miss_x1": -2 * 0.5 * xa}, "", "a line a x1 + b at a = 0, b = 0.5 on row 100000")

    # train one neuron on two columns, each rescaled to mean 0 and spread 1 (training mean and s, ddof 1),
    # eta = 0.5, the mean step over all rows: the same recipe as the 30 columns below
    X2g = np.column_stack([x1, x2])
    mu2, sd2 = X2g.mean(0), X2g.std(0, ddof=1)
    X2 = (X2g - mu2) / sd2
    def train(X, yy, eta, passes, record, w0=None, b0=0.0):
        w = np.zeros(X.shape[1]) if w0 is None else np.array(w0, float)
        b = float(b0)
        hist_, rising = {}, []
        prev = None
        yf = yy.astype(float)
        for p_ in range(passes + 1):
            yh = sigmoid(X @ w + b)
            l_ = mean_loss(yh, yy)
            if p_ in record:
                hist_[p_] = l_
            if prev is not None and l_ > prev + 1e-12:
                rising.append(p_)
            prev = l_
            if p_ == passes:
                break
            g = yf - yh
            w = w + eta * (X.T @ g) / len(yy)
            b = b + eta * g.mean()
        return w, b, hist_, rising
    w2c, b2c, h2c, r2c = train(X2, y, 0.5, 3000, {0, 1, 2, 5, 10, 20, 50, 100, 1000, 3000})
    put("train2_loss_by_pass", {str(k): v for k, v in h2c.items()}, "",
        "mean loss after k passes (columns rescaled to mean 0 and spread 1, eta 0.5, full batch)")
    put("train2_loss_rises_at", r2c[:5], "passes", "passes where the loss rose by more than 1e-12 (empty = never)")
    def per_gev(w_, b_):
        return [w_[0] / sd2[0], w_[1] / sd2[1], b_ - float((w_ * mu2 / sd2).sum())]
    w1k, b1k, _, _ = train(X2, y, 0.5, 1000, set())
    put("train2_weights_rescaled", [w2c[0], w2c[1], b2c], "per s, per s, 1", "after 3000 passes, on the rescaled columns")
    put("train2_weights_per_gev_1000", per_gev(w1k, b1k), "1/GeV, 1/GeV, 1", "after 1000 passes")
    w2g = per_gev(w2c, b2c)
    put("train2_weights_per_gev_3000", w2g, "1/GeV, 1/GeV, 1", "after 3000 passes: w / s, and b - sum of w x mean / s")
    put("train2_row100000_rescaled", X2[0].tolist(), "", "(51.655 - mean) / s and (32.638 - mean) / s")
    rw = [round(w2g[0], 4), round(w2g[1], 4), round(w2g[2], 3)]
    put("train2_weights_rounded", rw, "", "w1, w2 to 4 decimals, b to 3")
    num = (int(round(rw[0] * 1e7)), int(round(rw[1] * 1e7)), int(round(rw[2] * 1e7)))
    pred_tr2 = (num[0] * x1m + num[1] * x2m + num[2] * 1000) > 0  # numerator in units of 1e-10
    ct2 = counts(pred_tr2, y == 1)
    put("train2_counts_train", ct2, "rows", "rounded trained weights, signal if u > 0, exact")
    put("train2_share_train", ct2["right"] / len(y), "share", "")
    put("train2_mean_loss_rounded", mean_loss(sigmoid(rw[0] * x1 + rw[1] * x2 + rw[2]), y), "", "mean loss with the rounded weights")
    pred_te2 = (num[0] * x1tm + num[1] * x2tm + num[2] * 1000) > 0
    cte2 = counts(pred_te2, yt == 1)
    put("train2_counts_test", cte2, "rows", "rounded trained weights on the test rows")
    # in GeV, eta 1e-4, from the cut at 30 GeV
    Xg = np.column_stack([x1, x2])
    _, _, hg, _ = train(Xg, y, 1e-4, 20000, {0, 20000}, w0=[-0.03, 0.0], b0=0.9)
    put("train_gev_loss", {str(k): v for k, v in hg.items()}, "", "in GeV, eta 0.0001, from -0.03, 0, 0.9: mean loss at pass 0 and 20 000")

    # PerceptronPlayground, train mode: the same two trainings, their states at chosen passes (weights per GeV,
    # mean loss, training rows right with u > 0 in floating point; |u| < 1e-9 counts as 0, background, so that
    # rows on the line of the decimal weights, as x1 = 30 GeV at the cut, fall as in the exact count). The
    # arithmetic is train()'s, step for step; the losses are checked against the runs above.
    def trace(X, yy, eta, passes, record, w0, b0, to_gev):
        w = np.array(w0, float); b = float(b0); yf = yy.astype(float); out = []
        for p_ in range(passes + 1):
            u_ = X @ w + b
            yh = sigmoid(u_)
            if p_ in record:
                g1, g2, gb = to_gev(w, b)
                out.append({"pass": p_, "w1": g1, "w2": g2, "b": gb, "loss": mean_loss(yh, yy),
                            "right": int(((u_ > 1e-9) == (yy == 1)).sum())})
            if p_ == passes:
                break
            g = yf - yh
            w = w + eta * (X.T @ g) / len(yy)
            b = b + eta * g.mean()
        return out
    rec_r = sorted(set(range(21)) | {25, 30, 40, 50, 60, 70, 80, 90, 100, 150, 200, 300, 500, 700, 1000, 2000, 3000})
    tr_r = trace(X2, y, 0.5, 3000, set(rec_r), [0.0, 0.0], 0.0, lambda w_, b_: per_gev(w_, b_))
    rec_g = [0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 15000, 20000]
    tr_g = trace(Xg, y, 1e-4, 20000, set(rec_g), [-0.03, 0.0], 0.9, lambda w_, b_: [w_[0], w_[1], b_])
    assert tr_g[0]["right"] == NUM["cutscore_right_exact"]["value"], tr_g[0]
    for s_ in tr_r:
        if s_["pass"] in h2c:
            assert abs(s_["loss"] - h2c[s_["pass"]]) < 1e-12, s_
    assert abs(tr_g[0]["loss"] - hg[0]) < 1e-12 and abs(tr_g[-1]["loss"] - hg[20000]) < 1e-12
    TRAINING = {
        "note": "states of the mean step over all 250 000 training rows; weights per GeV; rows right: u > 0 in floating point, |u| < 1e-9 as 0",
        "runs": [
            {"id": "rescaled", "label": "rescaled", "eta": 0.5, "start": "w1 = w2 = b = 0", "passes": 3000,
             "how": "columns rescaled to mean 0 and spread 1 (training mean and s, ddof 1); weights shown per GeV",
             "states": tr_r},
            {"id": "gev", "label": "in GeV", "eta": 0.0001, "start": "the cut at 30 GeV: w1 = -0.03, w2 = 0, b = 0.9",
             "passes": 20000, "how": "the columns in GeV as recorded", "states": tr_g},
        ],
    }
    put("playground_training_ends", {r_["id"]: {k_: r_["states"][-1][k_] for k_ in ("pass", "w1", "w2", "b", "loss", "right")}
                                     for r_ in TRAINING["runs"]}, "",
        "PerceptronPlayground train mode: the last state of each run (weights per GeV, mean loss, training rows right)")
    put("playground_training_rescaled_pass1", {k_: tr_r[1][k_] for k_ in ("w1", "w2", "b", "loss", "right")}, "",
        "the rescaled run after one pass")
    put("playground_training_rescaled_pass100", {k_: tr_r[rec_r.index(100)][k_] for k_ in ("w1", "w2", "b", "loss", "right")}, "",
        "the rescaled run after 100 passes")
    put("playground_training_gev_pass100", {k_: tr_g[rec_g.index(100)][k_] for k_ in ("w1", "w2", "b", "loss", "right")}, "",
        "the run in GeV after 100 passes")

    # SigmoidShares: one neuron on x1 alone (w2 = 0), the sigmoid of w1 x1 + b over the share of signal per 10 GeV
    x1z = ((x1 - x1.mean()) / x1.std(ddof=1)).reshape(-1, 1)
    w1z, b1z, h1z, r1z = train(x1z, y, 0.5, 3000, {0, 3000})
    assert not r1z
    w1x = float(w1z[0] / x1.std(ddof=1)); b1x = float(b1z - w1z[0] * x1.mean() / x1.std(ddof=1))
    put("x1only_weights_per_gev", [w1x, b1x], "1/GeV, 1", "one neuron on x1 alone: rescaled, eta 0.5, 3000 passes, back per GeV")
    put("x1only_mean_loss", h1z[3000], "", "its mean loss, training rows")
    put("x1only_half_at", -b1x / w1x, "GeV", "x1 where its yhat = 0.5")
    put("x1only_row100000_yhat", float(sigmoid(w1x * 51.655 + b1x)), "", "its yhat for row 100000 (x1 = 51.655)")
    put("x1only_right", int((((w1x * x1 + b1x) > 0) == (y == 1)).sum()), "rows", "training rows right with u > 0")
    shares_bins = []
    for k_, lo in enumerate(edges[:-1]):          # the closed bins 0-10 ... 140-150 GeV
        n_ = hs[k_] + hb[k_]
        shares_bins.append({"from": lo, "to": lo + 10, "rows": n_, "signal": hs[k_], "share": hs[k_] / n_,
                            "pm": math.sqrt(hs[k_]) / n_ * math.sqrt(1 - hs[k_] / n_),
                            "yhat_cut_mid": float(sigmoid(-0.03 * (lo + 5) + 0.9))})
    SHARES.update({
        "rule": "yhat = sigmoid(w1 x1 + b), x1 in GeV (w2 = 0); the cut: signal (yhat = 1) if x1 < 30 GeV",
        "rows": len(y), "signal": ns, "beyond": {"from": 150, "rows": hs[-1] + hb[-1], "signal": hs[-1]},
        "x": {"axis": "transverse mass *x*_1 (GeV)", "unit": "GeV", "column": "DER_mass_transverse_met_lep", "shown": [0, 150]},
        "bins": shares_bins,
        "row": {"EventId": 100000, "x1": 51.655, "label": "signal", "bin": 5},
        "step": {"cut": 30, "label": "the cut at 30 GeV"},
        "range": {"w1": [-0.1, 0.02, 0.001], "b": [-3.0, 3.0, 0.05]},
        "presets": [{"id": "cut", "label": "cut at 30 GeV", "w1": -0.03, "b": 0.9},
                    {"id": "x1", "label": "trained on x₁", "w1": round(w1x, 4), "b": round(b1x, 3)}],
    })
    # calibration of the trained u (rounded weights): counted share of signal beside the rows' mean yhat
    ut = rw[0] * x1 + rw[1] * x2 + rw[2]
    uh = -0.03 * x1 + 0.04 * x2 - 0.9
    def bin_of(u_, m):
        n_ = int(m.sum()); sh = float(y[m].mean())
        return {"rows": n_, "share": sh, "pm": math.sqrt(y[m].sum()) / n_ * math.sqrt(1 - sh),
                "mean_yhat": float(sigmoid(u_[m]).mean())}
    def calibrate(u_):
        return [{"from": lo if math.isfinite(lo) else None, "to": hi if math.isfinite(hi) else None,
                 **bin_of(u_, (u_ >= lo) & (u_ < hi))}
                for lo, hi in [(-np.inf, -3), (-3, -2), (-2, -1), (-1, 0), (0, 1), (1, 2), (2, np.inf)]]
    cal = calibrate(ut)
    put("train2_calibration", cal, "", "share of signal per unit of the trained u (rounded weights), beside the mean yhat of the same rows")
    put("hand_calibration", calibrate(uh), "", "the same for w1 = -0.03, w2 = 0.04, b = -0.9")
    put("u_above_1", {"hand": bin_of(uh, uh > 1), "trained": bin_of(ut, ut > 1)}, "",
        "training rows with u > 1: how many, their share of signal, their mean yhat")
    hi = uh > 1
    lh, lt = (-np.log(np.where(y == 1, sigmoid(v), 1 - sigmoid(v))) for v in (uh, ut))
    put("hand_u_above_1_loss", {"hand": float(lh[hi].mean()), "trained": float(lt[hi].mean()),
                                "sum_change_there": float((lt - lh)[hi].sum()), "sum_change_all": float((lt - lh).sum())}, "",
        "mean loss of the rows with hand-set u > 1 under both sets of weights, and the change of the summed loss there and over all rows")
    inside = [c for c in cal if c["from"] is not None and c["to"] is not None and c["from"] >= -3 and c["to"] <= 1]
    put("train2_calibration_rows_m3_to_1", sum(c["rows"] for c in inside), "rows", "rows with -3 <= u < 1")
    put("train2_calibration_maxdiff_m3_to_1", max(abs(c["share"] - c["mean_yhat"]) for c in inside), "share",
        "largest |counted share - mean yhat| for -3 <= u < 1")
    def by_range(col, bounds):
        out_ = []
        for lo, hi in bounds:
            m = (col >= lo) & ((col < hi) if hi is not None else True)
            out_.append({"from": lo, "to": hi, **bin_of(ut, m)})
        return out_
    put("train2_share_by_x2", by_range(x2, [(20, 30), (30, 40), (40, 50), (50, 60), (60, 80), (80, 100), (100, 150), (150, None)]),
        "share", "tau momentum (GeV): counted share of signal and the trained neuron's mean yhat, training rows")
    put("train2_share_by_x1", by_range(x1, [(10 * k, 10 * k + 10) for k in range(15)] + [(150, 200), (200, None)]),
        "share", "transverse mass (GeV): the same")
    # 45 pairs of the ten unmarked columns
    unmarked = [c for c in feats if c not in marked]
    put("unmarked_columns", unmarked, "", "columns with a value on every row")
    best_pairs = []
    for ia in range(len(unmarked)):
        for ib in range(ia + 1, len(unmarked)):
            A = tr[[unmarked[ia], unmarked[ib]]].to_numpy()
            mu, sd = A.mean(0), A.std(0, ddof=1)
            wpp, bpp, _, _ = train((A - mu) / sd, y, 1.0, 300, set())
            r_ = int(((((A - mu) / sd) @ wpp + bpp) > 0).astype(np.int8).__eq__(y).sum())
            best_pairs.append((r_, unmarked[ia], unmarked[ib]))
    best_pairs.sort(key=lambda t: (-t[0], t[1], t[2]))
    put("pairs_tried", len(best_pairs), "pairs", "pairs of the unmarked columns")
    put("pairs_top3", [list(t) for t in best_pairs[:3]], "rows",
        "training rows right for the best pairs (each pair rescaled, eta 1, 300 passes; a screen, not the slide's fit)")

    # one neuron on 30 columns, rescaled with the training mean and s (ddof 1), eta 0.5, 3000 passes
    Xtr = tr[feats].to_numpy(float); Xte = te[feats].to_numpy(float)
    mu, sd = Xtr.mean(0), Xtr.std(0, ddof=1)
    Z, Zt = (Xtr - mu) / sd, (Xte - mu) / sd
    w30, b30, h30, r30 = train(Z, y, 0.5, 3000, {0, 1, 10, 100, 1000, 3000})
    put("n30_loss_by_pass", {str(k): v for k, v in h30.items()}, "", "mean loss after k passes")
    put("n30_loss_rises_at", r30[:5], "passes", "passes where the loss rose (empty = falls every pass)")
    _, _, _, r30e1 = train(Z, y, 1.0, 20, set())
    put("n30_eta1_loss_rises_at", r30e1[:5], "passes", "with eta = 1: passes where the loss rose")
    ct30 = counts((Z @ w30 + b30) > 0, y == 1)
    put("n30_counts_train", ct30, "rows", "training rows, signal if u > 0")
    put("n30_share_train", ct30["right"] / len(y), "share", "")
    z0 = Z[0]; prods = w30 * z0
    put("n30_row100000_x1_rescaled", z0[feats.index("DER_mass_transverse_met_lep")], "", "(51.655 - mean) / s")
    put("n30_row100000_products", dict(zip(feats, prods.tolist())), "", "w_j x_j for row 100000")
    big = sorted(range(30), key=lambda j: -abs(prods[j]))[:4]
    put("n30_row100000_largest4", [[feats[j], prods[j]] for j in big], "", "the four largest products in size")
    put("n30_row100000_sum", prods.sum(), "", "sum of the 30 products")
    put("n30_b", b30, "", "trained b")
    put("n30_row100000_u", prods.sum() + b30, "", "u of row 100000")
    put("n30_row100000_yhat", float(sigmoid(prods.sum() + b30)), "", "sigmoid(u)")
    put("n30_weights", dict(zip(feats, w30.tolist())), "per s", "trained weights on rescaled columns")
    yh30 = sigmoid(Zt @ w30 + b30)
    n30_test = {}
    for cutp in [0.3, 0.5, 0.7]:
        c = counts(yh30 > cutp, yt == 1)
        n30_test[str(cutp)] = {**c, **shares(c)}
    put("n30_test", n30_test, "rows / share", "test rows at three cuts on yhat (signal if yhat > cut)")
    keep = yh30 > 0.5; wte = te["Weight"].to_numpy(); kwte = te["KaggleWeight"].to_numpy()
    put("n30_kept_by_weight", {"signal": wte[keep & (yt == 1)].sum(), "background": wte[keep & (yt == 0)].sum(),
                               "purity": wte[keep & (yt == 1)].sum() / wte[keep].sum()},
        "collisions", "test rows kept at 0.5, summed by Weight")
    put("n30_kept_by_kaggleweight", {"signal": kwte[keep & (yt == 1)].sum(), "background": kwte[keep & (yt == 0)].sum(),
                                     "purity": kwte[keep & (yt == 1)].sum() / kwte[keep].sum()},
        "collisions", "the same summed by KaggleWeight")
    # the kept rows as recorded collisions (KaggleWeight: Weight scaled so that the 100 000 test rows alone
    # stand for all 692 and 411 000), and N_sig / sqrt(N_bkg)
    put("test_kaggleweight_over_weight", {"signal": float(np.median((kwte / wte)[yt == 1])),
                                          "background": float(np.median((kwte / wte)[yt == 0]))}, "",
        "KaggleWeight / Weight on the test rows, one constant per label")
    def collisions(keep_):
        s_, b_ = kwte[keep_ & (yt == 1)].sum(), kwte[keep_ & (yt == 0)].sum()
        return {"rows": int(keep_.sum()), "signal_share_of_rows": float(yt[keep_].mean()), "n_sig": s_, "n_bkg": b_,
                "signal_share": s_ / (s_ + b_), "sqrt_n_bkg": math.sqrt(b_), "ratio": s_ / math.sqrt(b_),
                "n_bkg_simulation_pm": math.sqrt((kwte[keep_ & (yt == 0)] ** 2).sum())}
    put("kept_as_collisions", {"all": collisions(np.ones(len(yt), bool)), "cut30": collisions(x1tm < 30000),
                               "neuron30": collisions(keep)}, "collisions",
        "test rows kept by three rules, summed by KaggleWeight; ratio = N_sig / sqrt(N_bkg); n_bkg_simulation_pm = "
        "sqrt(sum of the squared weights), the scatter of the simulated background sum itself")
    best_r = max(((collisions(yh30 > c)["ratio"], -c) for c in np.round(np.arange(0, 96) / 100, 2)))
    cb = float(-best_r[1])
    put("n30_best_ratio_cut", {"cut": cb, "ratio": best_r[0], "right": counts(yh30 > cb, yt == 1)["right"]}, "",
        "the cut on yhat (0.01 steps) with the largest N_sig / sqrt(N_bkg), and the test rows right there",
        shares=_clean(shares(counts(yh30 > cb, yt == 1))))

    # -999.0 taken as a number, replaced by the column mean, and with columns that say "marked"
    mk, mkt = Xtr == -999.0, Xte == -999.0
    means = np.array([Xtr[~mk[:, j], j].mean() for j in range(30)])
    kinds = [feats.index(c) for c in ("DER_mass_MMC", "PRI_jet_leading_pt", "DER_mass_jet_jet")]
    ok_num = (yh30 > 0.5) == (yt == 1)
    def marked_fit(A, At):
        m_, s_ = A.mean(0), A.std(0, ddof=1)
        w_, b_, _, _ = train((A - m_) / s_, y, 0.5, 3000, set())
        ok = (((At - m_) / s_ @ w_ + b_) > 0) == (yt == 1)
        return {"test_right": int(ok.sum()), "won": int((ok & ~ok_num).sum()), "lost": int((~ok & ok_num).sum())}
    fill, fillt = np.where(mk, means, Xtr), np.where(mkt, means, Xte)
    put("n30_marks", {"number": int(ok_num.sum()), "mean": marked_fit(fill, fillt),
                      "mean_and_marked": marked_fit(np.hstack([fill, mk[:, kinds]]), np.hstack([fillt, mkt[:, kinds]]))}, "rows",
        "test rows right (3000 passes, eta 0.5): -999.0 as a number; replaced by the column's training mean; the same with "
        "three added 0/1 columns (no DER_mass_MMC, no leading jet, no second jet); won, lost = rows that change side")
    put("n30_test_right_pm", math.sqrt(75058) * math.sqrt(1 - 0.75058), "rows", "sqrt(n) x sqrt(1 - share) for 75 058 of 100 000")

    # with Weight as a 31st column
    Xtr31 = tr[cols31].to_numpy(float); Xte31 = te[cols31].to_numpy(float)
    mu31, sd31 = Xtr31.mean(0), Xtr31.std(0, ddof=1)
    Z31, Zt31 = (Xtr31 - mu31) / sd31, (Xte31 - mu31) / sd31
    w1k31, b1k31, _, _ = train(Z31, y, 0.5, 1000, set())
    w31, b31, h31, r31_ = train(Z31, y, 0.5, 3000, {0, 1000, 3000})
    put("n31_loss_by_pass", {str(k): v for k, v in h31.items()}, "", "mean loss with Weight as a 31st column")
    put("n31_loss_rises_at", r31_[:5], "passes", "passes where the loss rose")
    put("n31_weight_on_Weight", w31[-1], "per s", "the weight on the column Weight after 3000 passes")
    others = sorted(np.abs(w31[:-1]))
    put("n31_next_largest_weight", others[-1], "per s", "the next largest weight in size")
    put("n31_test_right_1000", int(((Zt31 @ w1k31 + b1k31 > 0) == (yt == 1)).sum()), "rows", "test rows right after 1000 passes")
    yh31 = sigmoid(Zt31 @ w31 + b31)
    n31_test = {}
    for cutp in [0.3, 0.5, 0.7]:
        c = counts(yh31 > cutp, yt == 1)
        n31_test[str(cutp)] = {**c, **shares(c)}
    put("n31_test", n31_test, "rows / share", "test rows after 3000 passes at three cuts on yhat")
    # row 100000 (the row of the slide "The Columns of One Collision") under every rule of the lecture
    u_cut = -0.03 * x1[0] + 0.9
    u_hand = -0.03 * x1[0] + 0.04 * x2[0] - 0.9
    u_tr2 = rw[0] * x1[0] + rw[1] * x2[0] + rw[2]
    u_tr2_full = w2g[0] * x1[0] + w2g[1] * x2[0] + w2g[2]
    u30 = float(Z[0] @ w30 + b30)
    p31 = w31 * Z31[0]
    u31 = float(p31.sum() + b31)
    thr_w = per_col["Weight"]
    says = lambda u_: "signal" if u_ > 0 else "background"
    put("row100000_by_rule", {
        "row": {"EventId": int(ids[0]), "x1": x1[0], "x2": x2[0], "Weight": wtr[0], "label": "s" if y[0] else "b"},
        "cut": {"w1": -0.03, "w2": 0.0, "b": 0.9, "u": u_cut, "yhat": float(sigmoid(u_cut)), "says": says(u_cut)},
        "hand": {"w1": -0.03, "w2": 0.04, "b": -0.9, "u": u_hand, "yhat": float(sigmoid(u_hand)), "says": says(u_hand)},
        "trained2": {"w1": rw[0], "w2": rw[1], "b": rw[2], "u": u_tr2, "yhat": float(sigmoid(u_tr2)), "says": says(u_tr2),
                     "u_unrounded_weights": u_tr2_full, "yhat_unrounded_weights": float(sigmoid(u_tr2_full))},
        "n30": {"u": u30, "yhat": float(sigmoid(u30)), "says": says(u30)},
        "n31": {"u": u31, "yhat": float(sigmoid(u31)), "says": says(u31), "weight_on_Weight": w31[-1],
                "Weight_rescaled": Z31[0, -1], "product_Weight": p31[-1], "sum_other_30_products": p31[:-1].sum(), "b": b31,
                "test_right": n31_test["0.5"]["right"]},
        "cut_on_Weight": {"Weight": wtr[0], "threshold": thr_w["threshold"], "direction": thr_w["direction"],
                          "below_0p01": bool(wtr[0] < 0.01),
                          "says": "signal" if (wtr[0] <= thr_w["threshold"]) == (thr_w["direction"] == "below") else "background"},
    }, "", "u, yhat = sigmoid(u) and what the rule says for row 100000: the cut at 30 GeV as a score; the neuron by "
       "hand; the neuron trained on two columns (weights rounded as the slides print them, and unrounded); one neuron "
       "on 30 rescaled columns; the same with Weight as a 31st column (its rescaled value, its weight, their product); "
       "the best single cut on Weight")
    assert abs(u30 - NUM["n30_row100000_u"]["value"]) < 1e-6 and abs(u_cut - up["u"]) < 1e-12
    edges01 = np.round(np.arange(0, 101) / 100, 2)
    for nm, yh_ in [("neuron30", yh30), ("neuron30_weight", yh31)]:
        scores[nm] = {"unit": "", "direction": "signal above", "step": 0.01, "start": 0.0, "rule": "kept = yhat > cut",
                      "axis": "*y~* of the neuron", "rows_name": "test rows", "shown": [0.0, 1.0],
                      "bin_steps": 5, "drag_steps": 1, "digits": 2, "stops": [0.3, 0.41, 0.5, 0.7],
                      "rows": len(yt), "signal": int(yt.sum()), "background": int((yt == 0).sum()),
                      "signal_kept": [int(((yh_ > c) & (yt == 1)).sum()) for c in edges01],
                      "background_kept": [int(((yh_ > c) & (yt == 0)).sum()) for c in edges01]}
    # for neuron30 only: a recorded collision has no Weight, so the other set has no such count
    scores["neuron30"]["signal_collisions"] = [round(float(kwte[(yh30 > c) & (yt == 1)].sum()), 3) for c in edges01]
    scores["neuron30"]["background_collisions"] = [round(float(kwte[(yh30 > c) & (yt == 0)].sum()), 3) for c in edges01]
    scores["neuron30"]["collisions_rule"] = "sums of KaggleWeight over the kept test rows; N_sig / sqrt(N_bkg)"

    # DER_mass_MMC: shares per bin on training rows with a value; one cut; the window
    m_tr = tr["DER_mass_MMC"].to_numpy(); mm = np.rint(m_tr * 1000).astype(np.int64)
    has = m_tr != -999.0
    put("mmc_train_rows_with_value", int(has.sum()), "rows", "training rows with a value")
    bins = [(None, 60), (60, 80), (80, 90), (90, 100), (100, 110), (110, 120), (120, 130), (130, 140), (140, 150),
            (150, 170), (170, 200), (200, None)]
    out = []
    for lo, hi in bins:
        m = has.copy()
        if lo is not None: m &= mm >= lo * 1000
        if hi is not None: m &= mm < hi * 1000
        out.append({"from": lo, "to": hi, "rows": int(m.sum()), "share": float(y[m].mean())})
    put("mmc_share_by_bin", out, "share", "signal share per bin, training rows with a value")
    gridm = np.arange(0, 20001) * 100  # 0..2000 GeV, 0.1 GeV
    srt_s = np.sort(mm[y == 1]); srt_b = np.sort(mm[y == 0])
    above_s = ns - np.searchsorted(srt_s, gridm, side="right"); above_b = nb - np.searchsorted(srt_b, gridm, side="right")
    rr = above_s + (nb - above_b)
    j = int(np.argmax(rr))
    put("mmc_best_cut", gridm[j] / 1000, "GeV", "signal if DER_mass_MMC > cut, 0.1 GeV steps, all training rows (-999 below)")
    put("mmc_best_cut_right", int(rr[j]), "rows", "")
    win = (mm > 110000) & (mm < 155000)
    cw = counts(win, y == 1)
    put("mmc_window_train", {**cw, **shares(cw)}, "rows", "signal if 110 < DER_mass_MMC < 155 GeV, training rows")
    mt_ = np.rint(te["DER_mass_MMC"].to_numpy() * 1000).astype(np.int64)
    put("mmc_window_test_right", int((((mt_ > 110000) & (mt_ < 155000)) == (yt == 1)).sum()), "rows", "the window on the test rows")
    put("mmc_window_rows_100000_100001", [float(m_tr[0]), float(m_tr[1])], "GeV", "DER_mass_MMC of rows 100000 and 100001")

    # test rows: the cut
    put("test_cut30_counts", counts(x1tm < 30000, yt == 1), "rows", "x1 < 30 GeV on the test rows")
    put("test_cut28p4_right", counts(x1tm < 28400, yt == 1)["right"], "rows", "x1 < 28.4 GeV on the test rows")

    # 2000 points for the drawing (deterministic sample)
    # (row 100007, at index 7, is put in by hand, as before; row 100000, at index 0, takes the place of the
    # last row of the draw, so the other 1998 rows are the ones drawn before this row was needed)
    others_idx = np.delete(np.arange(len(y)), 7)
    chosen = np.random.default_rng(14).choice(others_idx, 1999, replace=False)
    if 0 not in chosen:
        chosen[-1] = 0
    pick = np.sort(np.r_[chosen, 7])
    assert len(set(pick.tolist())) == 2000 and ids[pick[0]] == 100000
    pts = pd.DataFrame({"EventId": ids[pick], "x1_MeV": x1m[pick], "x2_MeV": x2m[pick], "signal": y[pick]})

    # PerceptronPlayground: every training row, for a count that is exact. Rows sorted by x1, then x2; x1 as the
    # gap to the row before (LEB128: seven bits a byte, low bits first, the eighth bit says "more"), x2 as three
    # bytes (low first), the labels as bits (low first); each base64.
    order_ = np.lexsort((x2m, x1m))
    gaps = np.diff(np.r_[0, x1m[order_]])
    assert gaps.min() >= 0 and x2m.min() >= 0 and x2m.max() < 2 ** 24
    vb = bytearray()
    for g_ in gaps.tolist():
        while g_ >= 0x80:
            vb.append((g_ & 0x7F) | 0x80); g_ >>= 7
        vb.append(g_)
    x2b = x2m[order_].astype("<u4").tobytes()
    x2b = bytes(b_ for k_, b_ in enumerate(x2b) if k_ % 4 != 3)
    lab = np.packbits(y[order_].astype(np.uint8), bitorder="little").tobytes()
    b64 = lambda raw_: base64.b64encode(bytes(raw_)).decode("ascii")
    def rows_right(a_, b_, c_):
        """w1, w2 in units of 0.0001 per GeV, b in units of 0.001: signal if u > 0, exact in integers."""
        return int((((a_ * x1m + b_ * x2m + c_ * 10000) > 0) == (y == 1)).sum())
    def preset(id_, label, w1_, w2_, b_):
        return {"id": id_, "label": label, "w1": w1_ / 10000, "w2": w2_ / 10000, "b": b_ / 1000,
                "right": rows_right(w1_, w2_, b_)}
    presets = [preset("cut", "cut at 30 GeV", -300, 0, 900), preset("hand", "by hand", -300, 400, -900),
               preset("doubled", "doubled", -600, 800, -1800),
               preset("trained", "trained", int(round(rw[0] * 1e4)), int(round(rw[1] * 1e4)), int(round(rw[2] * 1e3))),
               preset("background", "always background", 0, 0, -1000)]
    assert presets[0]["right"] == NUM["cutscore_right_exact"]["value"] and presets[1]["right"] == ch["right"]
    assert presets[2]["right"] == ch["right"] and presets[3]["right"] == ct2["right"] and presets[4]["right"] == nb
    put("playground_presets", presets, "rows", "PerceptronPlayground: w1, w2 per GeV and b of each preset, and the "
        "training rows right (signal if u > 0, exact in integers of MeV)")
    put("playground_row100000_u", {p_["id"]: (round(p_["w1"] * 1e4) * int(x1m[0]) + round(p_["w2"] * 1e4) * int(x2m[0])
                                               + round(p_["b"] * 1e3) * 10000) / 1e7 for p_ in presets}, "",
        "u of row 100000 at each preset, exact")
    points_json = {
        "rule": "u = w1 x1 + w2 x2 + b with x in GeV; signal if u > 0. Counted over all training rows in whole numbers: "
                "w1, w2 in units of 0.0001, b in units of 0.001, x in MeV",
        "rows": len(y), "signal": ns, "background": nb, "classes": ["background", "signal"],
        "x1": {"axis": "transverse mass *x*_1 (GeV)", "unit": "GeV", "column": "DER_mass_transverse_met_lep", "shown": [0, 200]},
        "x2": {"axis": "tau momentum *x*_2 (GeV)", "unit": "GeV", "column": "PRI_tau_pt", "shown": [20, 160]},
        "range": {"w1": [-0.1, 0.1, 0.001], "w2": [-0.1, 0.1, 0.001], "b": [-3.0, 3.0, 0.1]},
        "range_note": "min, max and the sliders' step; a preset may hold w to 0.0001 and b to 0.001",
        "presets": presets,
        "training": TRAINING,
        "drawn": {"EventId": ids[pick].tolist(), "x1_MeV": x1m[pick].tolist(), "x2_MeV": x2m[pick].tolist(),
                  "signal": y[pick].astype(int).tolist()},
        "all": {"order": "by x1, then x2", "x1_gaps_leb128": b64(vb), "x2_u24le": b64(x2b), "signal_bits": b64(lab)},
    }

    # NudgeChain: row 100000 at the cut of 30 GeV, w1 raised by h
    def chain(h):
        ln = L(-0.03 + h, 0, 0.9)
        u_h = (-0.03 + h) * xa + 0.9; y_h = 1 / (1 + math.exp(-u_h))
        return {"h": h, "u": u_h, "yhat": y_h, "loss": ln, "u_per_w1": (u_h - u0) / h, "yhat_per_u": (y_h - yh0) / (u_h - u0),
                "loss_per_yhat": (ln - up["loss"]) / (y_h - yh0), "loss_per_w1": (ln - up["loss"]) / h}
    put("nudge_chain", {"row": 100000, "label": 1, "x1": xa, "x2": xb, "w1": -0.03, "w2": 0.0, "b": 0.9,
                        "u": u0, "yhat": yh0, "loss": up["loss"],
                        "rates": {"u_per_w1": xa, "yhat_per_u": yh0 * (1 - yh0), "loss_per_yhat": -1 / yh0},
                        "product": up["chain_product"], "minus_miss_x1": -(1 - yh0) * xa,
                        "nudges": [chain(h) for h in (0.01, 0.001, 0.0001)]}, "",
        "NudgeChain: w1 -> u -> yhat -> loss on row 100000 at w1 = -0.03, w2 = 0, b = 0.9; the three rates, their "
        "product, and the same four numbers with w1 raised by h (each change divided by the change before it)")

    sk = {} if FAST else seminar_sklearn(df, tr, te, feats, y, yt)
    return scores, pts, sk, points_json


# ================================================================ seminar: scikit-learn
def seminar_sklearn(df, tr, te, feats, y, yt):
    import sklearn
    from sklearn.dummy import DummyClassifier
    from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import confusion_matrix
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.tree import DecisionTreeClassifier
    put("sklearn_version", sklearn.__version__, "", "scikit-learn used for the seminar numbers")
    cols31 = feats + ["Weight"]

    def four(model, Xte):
        cm = confusion_matrix(yt, model.predict(Xte))
        return {"confusion_matrix": cm.tolist(), "right": int(cm[0, 0] + cm[1, 1]),
                "signal_kept": int(cm[1, 1]), "signal_lost": int(cm[1, 0]),
                "false_alarms": int(cm[0, 1]), "background_rejected": int(cm[0, 0])}
    d = DummyClassifier(strategy="most_frequent").fit(tr[feats], y)
    put("sk_dummy_test_score", d.score(te[feats], yt), "share", "DummyClassifier(most_frequent) on the test rows")
    lr = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)).fit(tr[feats], y)
    put("sk_lr30_test", {**four(lr, te[feats]), "score": lr.score(te[feats], yt)}, "rows",
        "StandardScaler + LogisticRegression(max_iter=500), 30 columns, test rows")
    pr = lr.predict_proba(te[feats])[:, 1]
    cuts = {}
    for c in [0.3, 0.5, 0.7]:
        cc = counts(pr > c, yt == 1)
        cuts[str(c)] = {**cc, **shares(cc)}
    put("sk_lr30_proba_cuts", cuts, "", "predict_proba > cut on the test rows")
    lr31 = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)).fit(tr[cols31], y)
    put("sk_lr31_test", {**four(lr31, te[cols31]), "score": lr31.score(te[cols31], yt)}, "rows", "the same with Weight")
    hgb = HistGradientBoostingClassifier(random_state=0).fit(tr[feats], y)
    put("sk_hgb30_test", {**four(hgb, te[feats]), "score": hgb.score(te[feats], yt)}, "rows",
        "HistGradientBoostingClassifier(random_state=0), 30 columns")
    keep = hgb.predict(te[feats]) == 1
    wte = te["Weight"].to_numpy()
    put("sk_hgb30_kept_by_weight", {"signal": wte[keep & (yt == 1)].sum(), "background": wte[keep & (yt == 0)].sum(),
                                    "purity_weighted": wte[keep & (yt == 1)].sum() / wte[keep].sum(),
                                    "purity_rows": int((keep & (yt == 1)).sum()) / int(keep.sum())},
        "collisions", "rows the boosted trees keep, summed by Weight")
    hgb31 = HistGradientBoostingClassifier(random_state=0).fit(tr[cols31], y)
    put("sk_hgb31_test", {**four(hgb31, te[cols31]), "score": hgb31.score(te[cols31], yt)}, "rows", "the same with Weight")
    dt = DecisionTreeClassifier(max_depth=1).fit(tr[["Weight"]], y)
    put("sk_tree1_weight_test_score", dt.score(te[["Weight"]], yt), "share", "DecisionTreeClassifier(max_depth=1) on Weight alone")
    put("sk_tree1_weight_threshold", float(dt.tree_.threshold[0]), "", "its cut (Weight <= threshold: left node)")
    rf = RandomForestClassifier(n_estimators=100, random_state=0, n_jobs=-1).fit(tr[feats], y)
    put("sk_rf_train_score", rf.score(tr[feats], y), "share", "RandomForestClassifier(100, random_state=0), training rows")
    put("sk_rf_test_score", rf.score(te[feats], yt), "share", "the same, test rows")
    deep = DecisionTreeClassifier(random_state=0).fit(tr[feats], y)
    put("sk_deeptree_train_score", deep.score(tr[feats], y), "share", "DecisionTreeClassifier(random_state=0), training rows")
    put("sk_deeptree_test_score", deep.score(te[feats], yt), "share", "the same, test rows")
    yall = (df["Label"] == "s").to_numpy().astype(np.int8)
    accs = []
    for seed in range(5):
        Xa, Xb, ya, yb = train_test_split(df[feats], yall, test_size=0.2, random_state=seed)
        accs.append(HistGradientBoostingClassifier(random_state=0).fit(Xa, ya).score(Xb, yb))
    put("sk_split_scores", accs, "share", "train_test_split seeds 0-4, test_size 0.2, all rows, boosted trees")
    put("sk_split_mean", float(np.mean(accs)), "share", "")
    put("sk_split_s", float(np.std(accs, ddof=1)), "share", "s (ddof 1) of the five")
    N = len(Xb); sh = float(np.mean(accs))
    put("sk_split_test_rows", N, "rows", "test rows of each split")
    put("sk_split_pm", [math.sqrt(sh * N) / N, math.sqrt(1 - sh), math.sqrt(sh * N) / N * math.sqrt(1 - sh)], "share",
        "sqrt(n)/N, sqrt(1 - share), their product, at the mean share")
    return {}


# ================================================================ B. the candle text
def train_lists(C, d, passes, eta, seed, record):
    """A next-word model with one word of context, trained by the lecture's own step and nothing else.

    Every word a has d numbers X[a]; every possible next word j has a neuron, d weights Wt[j] and a
    constant b[j]. The score of j after a is u = Wt[j] . X[a] + b[j]; softmax over all words gives
    the shares. C[a, j] counts how often j follows a in the text. One pass is the mean step over the
    pairs of the text, for X, Wt and b at once: with miss = (count - count of a x share) / pairs,
    Wt[j] += eta x sum over a of miss x X[a] (the miss times the input), b[j] += eta x sum of miss,
    X[a] += eta x sum over j of miss x Wt[j]. The numbers start at random with spread 0.1
    (numpy.random.default_rng(seed): first X, then Wt), b at 0.

    Returns the states {pass: (X, Wt, b)} and the mean loss {pass: -mean ln share of the text's
    next word} at the passes of `record`.

    With eta = 20 the passes amplify the last bit of a sum: the matrix products of four threads and
    of one gave, after 3000 passes, numbers that differ in the second decimal (mean loss 4.857 and
    4.859; the same groups of nearest words). So the products run on one thread here, and the digits
    are those of this arithmetic; another processor or numpy build may move them the same way. What
    a note may claim of the trained numbers is what three starts show (wordlists_seeds)."""
    with threadpool_limits(limits=1):
        return _train_lists(C, d, passes, eta, seed, record)


def _train_lists(C, d, passes, eta, seed, record):
    rng = np.random.default_rng(seed)
    V = C.shape[0]
    X = rng.normal(0, 0.1, (V, d)); Wt = rng.normal(0, 0.1, (V, d)); b = np.zeros(V)
    N = C.sum(); rows = C.sum(1, keepdims=True)
    snaps, hist = {}, {}
    for t in range(passes + 1):
        U = X @ Wt.T + b
        U -= U.max(1, keepdims=True)
        Pm = np.exp(U); Pm /= Pm.sum(1, keepdims=True)
        if t in record:
            hist[t] = float(-(C * np.log(Pm + 1e-300)).sum() / N)
            snaps[t] = (X.copy(), Wt.copy(), b.copy())
        if t == passes:
            break
        G = (C - rows * Pm) / N
        gW = G.T @ X; gX = G @ Wt; gb = G.sum(0)
        Wt += eta * gW; X += eta * gX; b += eta * gb
    return snaps, hist


def lists_loss(C, snap):
    """Mean -ln share of the pairs counted in C under a state of train_lists."""
    X, Wt, b = snap
    U = X @ Wt.T + b
    U -= U.max(1, keepdims=True)
    Pm = np.exp(U); Pm /= Pm.sum(1, keepdims=True)
    return float(-(C * np.log(Pm + 1e-300)).sum() / C.sum())


def part_candle():
    path = fetch("candle")
    txt = path.read_text(encoding="utf-8")
    lines = txt.splitlines()
    put("candle_updated_line", next(l.strip() for l in lines if "updated" in l), "", "the file header")
    put("candle_imprint", [l.strip() for l in lines[30:60] if l.strip() in ("CHATTO & WINDUS", "1908")], "", "title page")
    body = txt.split("*** START", 1)[1].split("*** END", 1)[0]
    i1 = [m.start() for m in re.finditer(r"^LECTURE I\.\s*$", body, re.M)]
    ip = [m.start() for m in re.finditer(r"^LECTURE ON PLATINUM\.?\s*$", body, re.M)]
    six = body[i1[1]:ip[1]]
    nbr = len(re.findall(r"\[[^\]]*\]", six))
    put("candle_bracket_items", nbr, "items", "text in square brackets removed")
    clean = re.sub(r"\[[^\]]*\]", " ", six)
    clean = clean.replace("’", "'").replace("_", " ").lower()
    # a word is a run of letters, with one apostrophe inside ("don't"). The class is spelled out:
    # [^\W\d_] would also take the numeric characters of the book's fractions and indices
    # ("1⅙ ounce", "10⁴⁄₁₀ grains"), which \w matches and \d does not
    letter = "a-zà-öø-ÿœ"
    word_re = re.compile(rf"[{letter}]+(?:'[{letter}]+)?")
    assert all(ch.isalpha() or ch == "'" for ch in set("".join(word_re.findall(clean))))
    assert not [ch for ch in set(clean) if ch.isalpha() and not re.match(f"[{letter}]", ch)], "a letter outside the class"
    heads = [m.start() for m in re.finditer(r"^lecture [ivx]+\.\s*$", clean, re.M)]
    lects = [clean[a:b] for a, b in zip(heads, heads[1:] + [len(clean)])]
    words_by = [word_re.findall(t) for t in lects]
    W = [w for ws in words_by for w in ws]
    put("candle_lectures", len(lects), "", "lectures between the markers")
    put("candle_words_by_lecture", [len(ws) for ws in words_by], "words", "words per lecture, heading included")
    put("candle_words", len(W), "words", "words of the six lectures")
    cnt = collections.Counter(W)
    put("candle_distinct", len(cnt), "words", "different words")
    put("candle_once", sum(1 for v in cnt.values() if v == 1), "words", "words that occur once")
    pairs = collections.Counter(zip(W, W[1:]))
    triples = collections.Counter(zip(W, W[1:], W[2:]))
    put("candle_distinct_pairs", len(pairs), "pairs", "different neighbouring pairs (one stream)")
    put("candle_distinct_triples", len(triples), "triples", "different triples")
    V = len(cnt)
    put("candle_contexts", [V, V ** 2, V ** 3], "rows", "possible contexts of 1, 2, 3 words")
    put("candle_top6", [[w, c] for w, c in sorted(cnt.items(), key=lambda t: (-t[1], t[0]))[:6]], "", "most frequent words")
    ids = {}
    for w in W:
        ids.setdefault(w, len(ids))
    inv = list(ids)
    put("candle_ids_first6", [[w, ids[w]] for w in inv[:6]], "", "ids in order of first appearance")
    put("candle_id_last", [inv[-1], len(inv) - 1], "", "the last id")
    raw_l = [re.sub(r"\s+", " ", t) for t in (six[a:b] for a, b in zip(
        [m.start() for m in re.finditer(r"^LECTURE [IVX]+\.\s*$", six, re.M)],
        [m.start() for m in re.finditer(r"^LECTURE [IVX]+\.\s*$", six, re.M)][1:] + [len(six)]))]
    def where(s):
        return [k + 1 for k, t in enumerate(raw_l) if s in t.replace("’", "'")]
    first = collections.Counter(W[:-1])   # how often a word has a next word
    fol = collections.defaultdict(collections.Counter)
    for a, b in zip(W, W[1:]):
        fol[a][b] += 1
    def top(w, n):
        return [[b, c] for b, c in sorted(fol[w].items(), key=lambda t: (-t[1], ids[t[0]]))[:n]]
    put("candle_share_the_after_of", fol["of"]["the"] / first["of"], "share", "")
    pof = [(a, b, c) for (a, b, c) in zip(W, W[1:], W[2:]) if a == "piece" and b == "of"]
    pc = collections.Counter(c for _, _, c in pof)
    put("candle_after_piece_of", {"count": len(pof), "top": sorted(pc.items(), key=lambda t: (-t[1], ids[t[0]]))[:6],
                                  "the": pc.get("the", 0)}, "", "words after 'piece of'")
    # ---- the question of Lecture IV and its answer: the thread of the lecture's second half
    QUESTION, ANSWER = "Why does a piece of potassium decompose water?", "Because it finds oxygen in the water."
    q_words, a_words = word_re.findall(QUESTION.lower()), word_re.findall(ANSWER.lower())
    def chain(ws):
        """Each word given the one before, from the counted pairs."""
        steps_, prod_, hits_ = [], 1.0, 0
        for g_, w_ in zip(ws, ws[1:]):
            sh = fol[g_][w_] / first[g_]
            best = top(g_, 3)
            prod_ *= sh
            hits_ += best[0][0] == w_
            steps_.append({"given": g_, "word": w_, "count": fol[g_][w_], "of": first[g_], "share": sh,
                           "minus_ln": 0.0 - math.log(sh), "first_choice": best[0][0], "top3": best})
        return {"steps": steps_, "first_choice_is_the_text": hits_, "places": len(steps_), "product": prod_,
                "one_in": 1 / prod_, "mean_loss": -math.log(prod_) / len(steps_)}
    put("candle_question", {"text": QUESTION, "words": q_words, "ids": [ids[w] for w in q_words],
                            "counts": [cnt[w] for w in q_words], "lecture": where(QUESTION),
                            "lecture_with_answer": where(QUESTION + " " + ANSWER), **chain(q_words)}, "",
        "the question as the text holds it: ids, counts, and each word given the one before (counted pairs)")
    put("candle_answer", {"text": ANSWER, "words": a_words, "ids": [ids[w] for w in a_words],
                          "counts": [cnt[w] for w in a_words], "lecture": where(ANSWER),
                          **chain([q_words[-1]] + a_words)}, "",
        "the sentence that follows the question in the text, each word given the one before (the first after "
        "'water'): count of the pair / pairs the given word starts, -ln of the share, the counted model's first "
        "choice; places where that is the text's word; the product of the seven shares")
    put("candle_question_marks", {"six_lectures": six.count("?"), "per_lecture": [t.count("?") for t in raw_l]}, "characters",
        "question marks between the heading of Lecture I and the Lecture on Platinum")
    put("candle_followers_question", {w: {"count": cnt[w], "as_first_of_pair": first[w], "different": len(fol[w]),
                                          "top": top(w, 8)} for w in ["of", "piece", "decompose", "because", "finds", "water", "the", "carbonic"]}, "",
        "followers of words of the question, of its answer and of the demo's buttons (count, pairs it starts, distinct followers, top 8)")

    # ---- pieces of words: the most frequent pair of neighbouring pieces is joined, again and again
    def learn_pieces(n_merges, tie):
        pieces = {w: list(w) for w in inv}
        merges = []
        for _ in range(n_merges):
            pc = collections.Counter()
            for w, s_ in pieces.items():
                c = cnt[w]
                for pa_, pb_ in zip(s_, s_[1:]):
                    pc[(pa_, pb_)] += c
            if not pc:
                break
            mx = max(pc.values())
            cands_ = sorted(p_ for p_, v in pc.items() if v == mx)
            best = cands_[0] if tie == "first" else cands_[-1]
            merges.append({"pair": list(best), "count": mx, "tied": len(cands_)})
            for w, s_ in pieces.items():
                out_, i = [], 0
                while i < len(s_):
                    if i + 1 < len(s_) and (s_[i], s_[i + 1]) == best:
                        out_.append(s_[i] + s_[i + 1]); i += 2
                    else:
                        out_.append(s_[i]); i += 1
                pieces[w] = out_
        return pieces, merges
    letters = collections.Counter()
    for w, c in cnt.items():
        for ch in w:
            letters[ch] += c
    def cut_question(pieces):
        return {"pieces": " ".join("·".join(pieces[w]) for w in q_words), "tokens": sum(len(pieces[w]) for w in q_words)}
    pieces_out = {"letters": len(letters), "letters_listed": "".join(sorted(letters)), "letters_in_the_text": sum(letters.values()),
                  "rule": "pairs inside a word, each word counted as often as it stands; a tie goes to the pair first in the alphabet"}
    by_tie = {}
    for tie in ("first", "last"):
        after = {}
        for n_ in (0, 2, 300):
            pieces, merges = learn_pieces(n_, tie)
            after[str(n_)] = {**cut_question(pieces), "tokens_of_the_text": sum(len(pieces[w]) * cnt[w] for w in inv),
                              "pieces_in_use": len({p_ for w in inv for p_ in pieces[w]}),
                              "words_that_are_one_piece": sum(len(pieces[w]) == 1 for w in inv)}
        by_tie[tie] = {"after": after, "first_tie_at_merge": next((k + 1 for k, m_ in enumerate(merges) if m_["tied"] > 1), None),
                       "merges_with_a_tie": sum(m_["tied"] > 1 for m_ in merges),
                       "merges_1_to_12": [[m_["pair"][0], m_["pair"][1], m_["count"]] for m_ in merges[:12]]}
    pieces_out["tie_first_in_alphabet"] = by_tie["first"]
    pieces_out["tie_last_in_alphabet"] = by_tie["last"]
    put("candle_pieces", pieces_out, "", "the different characters of the 2450 words; the merges (left piece, right piece, how often "
        "the pair stands); the question cut into pieces after 0, 2 and 300 merges, with the tokens of the whole text, under "
        "both ways of breaking a tie")
    A_set = set(w for ws in words_by[:5] for w in ws)
    new_VI = [w for w in words_by[5] if w not in A_set]
    put("candle_VI_new_words", {"words": len(new_VI), "different": len(set(new_VI)), "of": len(words_by[5]),
                                "most_frequent": collections.Counter(new_VI).most_common(3)}, "words",
        "words of Lecture VI that Lectures I-V never hold")

    # ---- the row of "of": four of its followers through softmax, a temperature, and one downhill step
    of_words = ["the", "wood", "potassium", "paper"]
    of_counts = [fol["of"][w] for w in of_words]
    of_total = sum(of_counts)
    def soft_T(T):
        ex = [math.exp(math.log(c) / T) for c in of_counts]
        return {"e": ex, "total": sum(ex), "shares": [v / sum(ex) for v in ex], "two_draws_agree": sum((v / sum(ex)) ** 2 for v in ex)}
    put("softmax_of", {"prompt": "of", "pairs_of_starts": first["of"], "different_followers": len(fol["of"]), "words": of_words,
                       "counts": of_counts, "total": of_total, "scores": [math.log(c) for c in of_counts],
                       "scores_3dec": [round(math.log(c), 3) for c in of_counts],
                       "by_temperature": {str(T): soft_T(T) for T in [0.1, 0.5, 1, 2, 3]},
                       "loss_of_potassium": -math.log(of_counts[2] / of_total), "loss_of_the": -math.log(of_counts[0] / of_total),
                       "loss_of_potassium_from_shown_share": -math.log(round(of_counts[2] / of_total, 3)),
                       "all_followers_two_draws_agree": sum((v / first["of"]) ** 2 for v in fol["of"].values())}, "",
        "four words after 'of' (counts in the text); scores = ln of the counts; e^(score / T), their total, the shares and the "
        "probability that two draws give the same word (the sum of the squared shares) at five temperatures")
    y_of = [c / of_total for c in of_counts]
    def soft4(sc):
        ex = [math.exp(v) for v in sc]
        return [v / sum(ex) for v in ex]
    def loss4(sc):
        return -sum(a_ * math.log(b_) for a_, b_ in zip(y_of, soft4(sc)))
    sc4, steps4 = [0.0] * 4, {}
    for t in range(1001):
        if t in (0, 1, 2, 10, 100, 1000):
            p4 = soft4(sc4)
            steps4[str(t)] = {"scores": list(sc4), "shares": p4, "miss": [a_ - b_ for a_, b_ in zip(y_of, p4)], "mean_loss": loss4(sc4)}
        sc4 = [v + 1.0 * (a_ - b_) for v, a_, b_ in zip(sc4, y_of, soft4(sc4))]
    nudged = loss4([0.01, 0, 0, 0])
    e1000 = steps4["1000"]["scores"]
    put("scores_descent_of", {"words": of_words, "counts": of_counts, "places": of_total, "share_in_text": y_of, "eta": 1.0,
                              "steps": steps4, "lowest_possible": -sum(v * math.log(v) for v in y_of), "ln_4": math.log(4),
                              "nudge": {"h": 0.01, "loss": loss4([0.0] * 4), "loss_nudged": nudged,
                                        "slope": (nudged - loss4([0.0] * 4)) / 0.01,
                                        "slope_from_shown": (round(nudged, 4) - round(loss4([0.0] * 4), 4)) / 0.01,
                                        "minus_miss": -(y_of[0] - 0.25)},
                              "after_1000": {"score_the_minus_score_paper": e1000[0] - e1000[3],
                                             "ln_330_minus_ln_6": math.log(of_counts[0]) - math.log(of_counts[3])}}, "",
        "the four scores after 'of' from 0, each step: score + eta x (share in the text - share of the model), eta = 1; the mean "
        "loss over the 352 places is -sum of share in the text x ln share of the model; the nudge: the score of 'the' raised by 0.01")

    # ---- the place of a word: "piece" one, two and three places back; and a sentence built from pairs
    def at_place(key, d):
        return collections.Counter(W[k + d] for k in range(len(W) - d) if W[k] == key)
    apo = collections.Counter(W[k + 3] for k in range(len(W) - 3) if W[k:k + 3] == ["a", "piece", "of"])
    put("candle_position", {"piece_plus_1": at_place("piece", 1).most_common(5), "piece_plus_2": at_place("piece", 2).most_common(5),
                            "piece_plus_3": at_place("piece", 3).most_common(5), "of_the": fol["of"]["the"], "the_of": fol["the"]["of"],
                            "piece_of": fol["piece"]["of"], "of_piece": fol["of"]["piece"],
                            "a_piece_of": {"count": sum(apo.values()), "next": sorted(apo.items(), key=lambda t: (-t[1], ids[t[0]]))[:6]}}, "",
        "the words one, two and three places after 'piece'; 'of the' against 'the of'; what follows 'a piece of'")
    stream = " " + " ".join(W) + " "
    def built(sentence):
        ws = sentence.split()
        f = [[fol[a_][b_], first[a_]] for a_, b_ in zip(ws, ws[1:])]
        return {"factors": f, "product": math.prod(n_ / d_ for n_, d_ in f), "every_pair_occurs": all(n_ > 0 for n_, _ in f),
                "sentence_occurs": (" " + sentence + " ") in stream}
    put("candle_false_sentence", {"oxygen does not support combustion": built("oxygen does not support combustion"),
                                  "nitrogen does not support combustion": built("nitrogen does not support combustion"),
                                  "the_text_holds": {s_: (" " + s_ + " ") in stream for s_ in
                                                     ["the nitrogen does not support combustion", "this oxygen supports the combustion"]}}, "",
        "count of each pair / pairs its first word starts, the product, and whether the words stand in the text in this order")

    # generation
    GEN_SEED, GEN_WORDS = 3, 12
    def drawn_line(start, n_):
        """Draw number n_ (1, 2, ...) from `start`: mulberry32(seed + n_ - 1), as NextWordCounts draws."""
        r = mulberry32(GEN_SEED + n_ - 1)
        g_ = [start]
        for _ in range(GEN_WORDS):
            items = sorted(fol[g_[-1]].items(), key=lambda t: (-t[1], ids[t[0]]))
            if not items:
                break
            g_.append(items[draw_index([c for _, c in items], r())][0])
        return " ".join(g_)
    def pairs_of_line_in_text(line):
        ws = line.split()
        return all(fol[a][b] > 0 for a, b in zip(ws, ws[1:]))
    GEN_START = "because"
    g_top = [GEN_START]
    for _ in range(GEN_WORDS):
        g_top.append(top(g_top[-1], 1)[0][0])
    gen_drawn = [drawn_line(GEN_START, n_) for n_ in (1, 2, 3)]
    put("candle_generate_because", {"top": " ".join(g_top), "drawn": gen_drawn,
                                    "every_pair_occurs": [pairs_of_line_in_text(l_) for l_ in gen_drawn],
                                    "line_occurs": [(" " + l_ + " ") in stream for l_ in gen_drawn]}, "",
        "NextWordCounts from 'because': 12 words by the most frequent follower; the first three drawn lines "
        "(mulberry32 with seeds 3, 4, 5); whether every pair of a drawn line, and the line itself, stands in the text")
    assert all(pairs_of_line_in_text(l_) for l_ in gen_drawn)
    # counts on I-V, tried on VI
    A = [w for ws in words_by[:5] for w in ws]; B = words_by[5]
    fa = collections.Counter(A[:-1]); pa = collections.Counter(zip(A, A[1:]))
    put("candle_I_V", {"words": len(A), "distinct": len(set(A)), "distinct_pairs": len(pa)}, "", "Lectures I-V as one stream")
    pb = list(zip(B, B[1:]))
    seen = [pa[(a, b)] / fa[a] for a, b in pb if pa[(a, b)] > 0]
    put("candle_VI", {"words": len(B), "pairs": len(pb), "seen": len(seen), "unseen": len(pb) - len(seen),
                      "unseen_share": (len(pb) - len(seen)) / len(pb), "mean_loss_seen": float(np.mean(-np.log(seen)))},
        "", "Lecture VI scored by the counts of I-V")
    put("candle_I_V_self_loss", float(np.mean([-math.log(pa[(a, b)] / fa[a]) for a, b in zip(A, A[1:])])), "",
        "mean -ln p of I-V's pairs under I-V's counts")
    put("candle_ln_distinct_I_V", math.log(len(set(A))), "", "ln of I-V's different words: equal shares")
    put("candle_whole_self_loss", float(np.mean([-math.log(fol[a][b] / first[a]) for a, b in zip(W, W[1:])])), "",
        "whole text on its own counts")
    # attention on two contexts, "a piece of ___" and "of the carbonic ___", one vocabulary of five words
    cands = ["the", "wood", "potassium", "paper", "acid"]
    def at_dist(key, d):
        return [sum(1 for k in range(len(W) - d) if W[k] == key and W[k + d] == c) for c in cands]
    def soft_(sc):
        ex = [math.exp(v) for v in sc]
        return [v / sum(ex) for v in ex]
    def context(text, ask, hold):
        """text: the three words; ask: the last word's two numbers; hold: two numbers per word."""
        cts = [at_dist(w_, 3 - k) for k, w_ in enumerate(text)]
        sh_ = [[c / sum(v) for c in v] for v in cts]
        sc = [ask[0] * h[0] + ask[1] * h[1] for h in hold]
        nxt = collections.Counter(W[k + 3] for k in range(len(W) - 3) if W[k:k + 3] == text)
        return {"text": text, "back": [3, 2, 1], "counts": cts, "shares": sh_, "ask": ask, "hold": hold, "scores": sc,
                "weights": soft_(sc), "weighted_mean": mix(sh_, soft_(sc)), "occurs": sum(nxt.values()),
                "next": [[w_, c] for w_, c in sorted(nxt.items(), key=lambda t: (-t[1], ids[t[0]]))[:6]],
                "next_in_words": {c: nxt.get(c, 0) for c in cands}}
    def mix(sh_, wt_):
        return [sum(wt_[i] * sh_[i][j] for i in range(3)) for j in range(len(cands))]
    ctxs = {"piece": context(["a", "piece", "of"], [3, 0], [[0, 0], [1, 0], [0, 0]]),
            "carbonic": context(["of", "the", "carbonic"], [0, 3], [[0, 0], [0, 0], [0, 1]])}
    # the loss of the text's word ("potassium", "acid") with the weight 0.909 always at one place, and with
    # attention
    def loss_table(truth_):
        def loss_of(key, wt_):
            return -math.log(mix(ctxs[key]["shares"], wt_)[cands.index(truth_[key])])
        return {"two_back": {k: loss_of(k, soft_([0, 3, 0])) for k in ctxs}, "last": {k: loss_of(k, soft_([0, 0, 3])) for k in ctxs},
                "attention": {k: loss_of(k, ctxs[k]["weights"]) for k in ctxs}}
    truth = {"piece": "potassium", "carbonic": "acid"}
    fixed = loss_table(truth)
    p_last = mix(ctxs["piece"]["shares"], soft_([0, 0, 3]))[cands.index("potassium")]
    # mean loss over the places of the text where one of the five words follows the context, against the score
    grid_s = [round(0.5 * k, 1) for k in range(0, 13)]
    for k, c_ in ctxs.items():
        at_ = c_["scores"].index(3)
        def mean_loss_at(wt_, c_=c_):
            m_ = mix(c_["shares"], wt_); n_ = c_["next_in_words"]
            return sum(n_[w_] * -math.log(m_[j]) for j, w_ in enumerate(cands) if n_[w_]) / sum(n_.values())
        c_["places"] = sum(c_["next_in_words"].values())
        c_["mean_loss_by_score"] = [mean_loss_at(soft_([v if i == at_ else 0 for i in range(3)])) for v in grid_s]
        c_["mean_loss_limit"] = mean_loss_at([1.0 if i == at_ else 0.0 for i in range(3)])
    att = {"words": cands, "contexts": ctxs, "score_grid": grid_s, "loss_table": fixed, "loss_table_words": truth,
           "loss_table_score": 3,
           "potassium_share_weight_on_last": p_last,
           "e3": math.exp(3), "total": 2 + math.exp(3), "vocabulary": len(cnt)}
    put("candle_attention", att, "", "counts at distance 3, 2, 1 before the gap, as shares of five words; scores = ask x hold, "
        "added; softmax; weighted mean of the three rows")
    # ---- WordLists: two numbers for every word and three for every next word, trained by the lecture's step
    def count_matrix(ws):
        Cm = np.zeros((V, V))
        for a_, b_ in zip(ws, ws[1:]):
            Cm[ids[a_], ids[b_]] += 1
        return Cm
    WL_SEED, WL_ETA, WL_PASSES, WL_SHOWN, WL_POOL, WL_NEAR = 2027, 20.0, 3000, [0, 10, 100, 1000, 3000], 300, 6
    WL_CHIPS = ["will", "the", "piece", "of", "because", "carbonic", "decompose"]
    WL_DRAW = {"start": "because", "seed": 14, "words": 12}
    C_all = count_matrix(W)
    assert C_all.sum() == len(W) - 1 == sum(first.values())
    snaps, hist = train_lists(C_all, 2, WL_PASSES, WL_ETA, WL_SEED, set(WL_SHOWN) | {1, 300})
    # what the demo holds: every number in thousandths, as a whole number; every share, score and drawn word
    # below is computed from these, as the browser computes them
    q3 = lambda a_: np.rint(np.asarray(a_) * 1000).astype(np.int64)
    by_freq = sorted(range(V), key=lambda i: (-cnt[inv[i]], i))
    pool = by_freq[:WL_POOL]                      # the nearest words are looked for among these
    labelled = list(dict.fromkeys(
        [inv[i] for i in by_freq[:30]] + q_words
        + ["may", "would", "must", "should", "can", "cannot", "quantity", "part", "form", "nature",
           "our", "its", "your", "their", "carbonic"]))
    listed = pool + [ids[w] for w in dict.fromkeys(q_words + WL_CHIPS + labelled) if ids[w] not in set(pool)]
    def nearest(word_id, Xi):
        """The WL_NEAR words of the pool nearest to a word (squared distance in whole thousandths; a tie goes
        to the more frequent word)."""
        d2 = ((Xi[pool] - Xi[word_id]) ** 2).sum(1)
        order_ = sorted((int(d2[k]), k) for k in range(len(pool)) if pool[k] != word_id)
        return [inv[pool[k]] for _, k in order_[:WL_NEAR]]
    Xq = {t: q3(snaps[t][0]) for t in WL_SHOWN}
    Xl, Wl, bl = (q3(v) for v in snaps[WL_PASSES])
    def scores_after(a_id, M=None):
        Xm, Wm, bm = M or (Xl, Wl, bl)
        xa, xb = int(Xm[a_id, 0]), int(Xm[a_id, 1])
        return [(int(Wm[j, 0]) * xa + int(Wm[j, 1]) * xb) / 1e6 + int(bm[j]) / 1e3 for j in range(V)]
    def shares_after(a_id, M=None):
        """The next words in the order of the draw (the largest score first, then the id), e^(u - largest u)
        of each, and their total."""
        u_ = scores_after(a_id, M)
        order_ = sorted(range(V), key=lambda j: (-u_[j], j))
        e_ = [math.exp(u_[j] - u_[order_[0]]) for j in order_]
        tot = 0.0
        for v in e_:
            tot += v
        return u_, order_, e_, tot
    def counted_share(a_id, j):
        return fol[inv[a_id]][inv[j]] / first[inv[a_id]] if first[inv[a_id]] else 0.0
    def rows_after(a_id, n_=6):
        """The rows the demo shows: the n_ next words with the largest share; the most frequent follower in the
        text takes the last row when it is not among them."""
        u_, order_, e_, tot = shares_after(a_id)
        rows_ = [(order_[k], e_[k] / tot) for k in range(n_)]
        if fol[inv[a_id]]:
            best = ids[top(inv[a_id], 1)[0][0]]
            if best not in [j for j, _ in rows_]:
                rows_[-1] = (best, e_[order_.index(best)] / tot)
        return [[inv[j], sh, counted_share(a_id, j)] for j, sh in rows_]
    def wl_line(start, n_):
        """Line n_ (1, 2, ...) from `start`: mulberry32(seed + n_ - 1); a word is the first, in the order of the
        draw, whose running e^u passes r x the total."""
        r = mulberry32(WL_DRAW["seed"] + n_ - 1)
        line, draws = [ids[start]], []
        for _ in range(WL_DRAW["words"]):
            _, order_, e_, tot = shares_after(line[-1])
            rr = r(); x = rr * tot; run = 0.0; pick = len(order_) - 1
            for k_, v in enumerate(e_):
                run += v
                if x < run:
                    pick = k_
                    break
            draws.append({"after": inv[line[-1]], "r": rr, "word": inv[order_[pick]], "place": pick + 1, "share": e_[pick] / tot})
            line.append(order_[pick])
        return " ".join(inv[j] for j in line), draws
    Ul = (Xl @ Wl.T) / 1e6 + bl / 1e3
    Ul -= Ul.max(1, keepdims=True)
    Pl = np.exp(Ul); Pl /= Pl.sum(1, keepdims=True)
    loss_stored = float(-(C_all * np.log(Pl + 1e-300)).sum() / C_all.sum())
    assert abs(loss_stored - hist[WL_PASSES]) < 0.005, (loss_stored, hist[WL_PASSES])
    # the frame of the map: half units, at least 0.4 beyond the outermost listed word, so that no point lies on it
    pad = lambda lo, hi: [math.floor((lo - 0.4) * 2) / 2, math.ceil((hi + 0.4) * 2) / 2]
    Xlist = Xl[listed] / 1000
    wl_range = {"all": {"x1": pad(Xlist[:, 0].min(), Xlist[:, 0].max()), "x2": pad(Xlist[:, 1].min(), Xlist[:, 1].max())},
                "centre": {"x1": [-3.0, 3.0], "x2": [-3.0, 3.0]}}
    i_of, i_the = ids["of"], ids["the"]
    u_of, order_of, e_of, tot_of = shares_after(i_of)
    wl_lines = [wl_line(WL_DRAW["start"], n_) for n_ in (1, 2, 3)]
    _, order_d, e_d, tot_d = shares_after(ids["decompose"])
    wl_rule = ("one word of context: every word holds two numbers x1, x2; every next word a neuron w1, w2, b; "
               "u = w1 x1 + w2 x2 + b, softmax over the 2450 words. Start: random numbers of spread 0.1 "
               f"(numpy default_rng({WL_SEED})), b = 0. One pass: the mean step over the {len(W) - 1} pairs of the text "
               f"for x, w and b at once, eta = {WL_ETA:g}; {WL_PASSES} passes. Stored in thousandths, as whole numbers.")
    wl_json = {
        "text": "p14_text", "rule": wl_rule, "seed": WL_SEED, "eta": WL_ETA, "numbers": 5 * V, "unit": 0.001,
        "passes": WL_SHOWN, "mean_loss": [hist[t] for t in WL_SHOWN],
        "reference": {"equal_shares": math.log(V), "counted_pairs": NUM["candle_whole_self_loss"]["value"]},
        "axis": {"x1": "first number of the word *x*_1", "x2": "second number *x*_2"},
        "range": wl_range, "pool": WL_POOL, "near_shown": WL_NEAR, "listed": listed, "labelled": labelled, "chips": WL_CHIPS,
        "x": {str(t): Xq[t][listed].reshape(-1).tolist() for t in WL_SHOWN},
        "near": {w: {str(t): nearest(ids[w], Xq[t]) for t in WL_SHOWN} for w in WL_CHIPS},
        "last": {"x": Xl.reshape(-1).tolist(), "w": Wl.reshape(-1).tolist(), "b": bl.tolist()},
        "after": {w: rows_after(ids[w]) for w in WL_CHIPS},
        "counted": {w: [[b_, c_ / first[w]] for b_, c_ in top(w, 4)] for w in WL_CHIPS},
        "draw": {**WL_DRAW, "lines": [l_ for l_, _ in wl_lines]},
    }
    assert np.array_equal(Xq[WL_PASSES], Xl)
    put("wordlists", {
        "seed": WL_SEED, "eta": WL_ETA, "passes": WL_PASSES, "pairs": len(W) - 1, "numbers": 5 * V, "cells_of_a_table": V * V,
        "pairs_in_the_text": len(pairs), "mean_loss_by_pass": {str(t): hist[t] for t in sorted(hist)},
        "mean_loss_last_as_stored": loss_stored,
        "reference": wl_json["reference"], "range": wl_range, "listed_words": len(listed), "pool": WL_POOL,
        "chips": {w: {"id": ids[w], "count": cnt[w], "x": (Xl[ids[w]] / 1000).tolist(),
                      "near": wl_json["near"][w], "after": wl_json["after"][w], "counted": wl_json["counted"][w]}
                  for w in WL_CHIPS},
        "score_the_after_of": {"x_of": (Xl[i_of] / 1000).tolist(), "w_the": (Wl[i_the] / 1000).tolist(), "b_the": int(bl[i_the]) / 1000,
                               "products": [int(Wl[i_the, 0]) * int(Xl[i_of, 0]) / 1e6, int(Wl[i_the, 1]) * int(Xl[i_of, 1]) / 1e6],
                               "u": u_of[i_the], "e_u": math.exp(u_of[i_the]),
                               "total_e_u": tot_of * math.exp(u_of[order_of[0]]),
                               "share": e_of[order_of.index(i_the)] / tot_of, "counted": fol["of"]["the"] / first["of"]},
        "decompose_water": {"two_numbers": e_d[order_d.index(ids["water"])] / tot_d, "place": order_d.index(ids["water"]) + 1,
                            "counted": fol["decompose"]["water"] / first["decompose"]},
        "draw": {**WL_DRAW, "lines": [l_ for l_, _ in wl_lines], "steps": [d_ for _, d_ in wl_lines]},
    }, "", wl_rule + " near: the six nearest among the 300 most frequent words; after: the rows of the demo, "
       "[word, share by the two numbers, counted share]; draw: mulberry32(seed + line - 1), a word is the first, by "
       "falling score, whose running e^u passes r x the total")
    if not FAST:
        # more numbers, and a text the step has not seen: trained on Lectures I-V, scored on Lecture VI
        C_A, C_B = count_matrix(A), count_matrix(B)
        iv = {}
        for d_ in (2, 8):
            sn, hi = train_lists(C_A, d_, WL_PASSES, WL_ETA, WL_SEED, {0, 300, 1000, 3000})
            iv[str(d_)] = {"numbers": V * (2 * d_ + 1), "on_I_V": {str(t): hi[t] for t in sorted(hi)},
                           "on_VI": {str(t): lists_loss(C_B, sn[t]) for t in sorted(sn)}}
        put("wordlists_I_V", {"per_word": iv, "equal_shares": math.log(V), "counted_pairs": {
            "numbers": len(pa), "on_I_V": NUM["candle_I_V_self_loss"]["value"], "VI_pairs": len(pb), "VI_never_seen": len(pb) - len(seen)}}, "",
            "the same model with 2 and 8 numbers per word (all 2450 words keep their neurons), trained on the pairs of "
            "Lectures I-V; mean loss on those pairs and on the pairs of Lecture VI after 0, 300, 1000 and 3000 passes")
        # the same run from two other starts: what a note may claim is what all three show
        runs = {str(WL_SEED): {"mean_loss": hist[WL_PASSES], "near": {w: wl_json["near"][w][str(WL_PASSES)] for w in WL_CHIPS},
                               "the_after_of": e_of[order_of.index(i_the)] / tot_of}}
        for seed_ in (1, 2):
            sn, hi = train_lists(C_all, 2, WL_PASSES, WL_ETA, seed_, {WL_PASSES})
            M = tuple(q3(v) for v in sn[WL_PASSES])
            _, o_, es_, t_ = shares_after(i_of, M)
            runs[str(seed_)] = {"mean_loss": hi[WL_PASSES], "near": {w: nearest(ids[w], M[0]) for w in WL_CHIPS},
                                "the_after_of": es_[o_.index(i_the)] / t_}
        put("wordlists_seeds", {"runs": runs, "in_all_three": {w: [n_ for n_ in runs[str(WL_SEED)]["near"][w]
                                                                  if all(n_ in r_["near"][w] for r_ in runs.values())]
                                                              for w in WL_CHIPS},
                                "the_after_of_counted": fol["of"]["the"] / first["of"]}, "",
            "the run of the word lists from three starts (default_rng(2027), (1), (2)): mean loss after 3000 passes, the six "
            "nearest words of each chip, the share of 'the' after 'of'; in_all_three: the nearest words every run gives")

    # ---- sizes: this lecture's model and the published ones, counted
    six_bytes = len(six.encode("utf-8"))
    put("sizes_counted", {
        "this_lecture": {"words": V, "numbers_per_word": 2, "trained_numbers": 5 * V, "cells_of_a_table": V * V,
                         "pairs_in_the_text": len(pairs)},
        "gpt2": {"tables_per_layer": 12, "layers_x_tables_x_list_squared": 48 * 12 * 1600 ** 2, "pieces_x_list": 50257 * 1600,
                 "sum": 48 * 12 * 1600 ** 2 + 50257 * 1600, "context_squared": 1024 ** 2,
                 "words_of_the_text_beyond_the_context": len(W) - 1024},
        "gpt3": {"layers_x_tables_x_list_squared": 96 * 12 * 12288 ** 2},
        "six_lectures": {"characters": len(six), "bytes": six_bytes, "forty_GB_over_bytes": 40e9 / six_bytes},
    }, "", "2450 x (2 + 2 + 1); 2450 x 2450; 48 x 12 x 1600^2 and + 50 257 x 1600; 1024^2; 33 236 - 1024; "
       "96 x 12 x 12 288^2; the six lectures as UTF-8 bytes (from the heading of Lecture I to the Lecture on Platinum), "
       "and 40 x 10^9 bytes divided by them")

    # passage for NextWordCounts: the opening paragraph of Lecture I
    paras = re.split(r"\n\s*\n", six)
    para = next(p for p in paras if p.strip().startswith("I purpose"))
    paragraph = re.sub(r"\s+", " ", para).strip()
    put("candle_paragraph_words", len(word_re.findall(paragraph.replace("’", "'").replace("_", " ").lower())), "words",
        "the opening paragraph of Lecture I")
    # the demo shows its first two sentences: the whole paragraph does not fit beside the bars
    passage = " ".join(re.split(r"(?<=[.])\s+", paragraph)[:2])
    pw = word_re.findall(passage.replace("’", "'").replace("_", " ").lower())
    put("candle_passage_words", len(pw), "words", "the first two sentences of the opening paragraph of Lecture I")
    chips = ["of", "piece", "the", "because", "water", "carbonic"]
    put("candle_passage_holds", {w: w in pw for w in chips}, "",
        "whether the passage holds the words the slides name; NextWordCounts offers all six as buttons")
    assert all(w in ids for w in chips) and "the" in pw and "of" in pw
    joined = " " + " ".join(pw) + " "
    put("candle_passage_holds_answer", (" " + " ".join(a_words) + " ") in joined or (" " + " ".join(q_words) + " ") in joined, "",
        "whether the passage holds the question or its answer: must be false")
    assert not NUM["candle_passage_holds_answer"]["value"]
    # the sentences the demo shows for a word the opening does not hold, each unbroken in the text
    six_line = re.sub(r"\s+", " ", six)
    ice = ("III", "Why does the ice float?—think of that, and philosophise. Because the ice is larger than the quantity of "
                  "water which can produce it; and therefore the ice weighs the lighter, and the water is the heavier.")
    excerpts = {"piece": ("VI", "Here is the jar of oxygen, and here is the piece of charcoal, to which I have fastened a little "
                                "piece of wood, which I can set fire to, and so commence the combustion, which I could not "
                                "conveniently do without."),
                "because": ice, "water": ice,
                "carbonic": ("V", "There, you see, we have this bladder floating on the carbonic acid; and if I evolve some more "
                                  "of the carbonic acid, the bladder will be lifted up higher.")}
    for w, (_, t_) in excerpts.items():
        ew = " " + " ".join(word_re.findall(t_.replace("’", "'").lower())) + " "
        assert t_ in six_line and f" {w} " in ew, w
        assert (" " + " ".join(a_words) + " ") not in ew and (" " + " ".join(q_words) + " ") not in ew, w
    assert set(excerpts) == {w for w in chips if w not in pw}
    excerpts = {w: {"lecture": n_, "text": t_} for w, (n_, t_) in excerpts.items()}
    put("candle_excerpts", excerpts, "", "NextWordCounts: the sentences shown for the words the opening passage does not hold; "
        "each stands in the text as written and holds its word, none holds the question or its answer")
    # the text JSON for the component: vocabulary, counts, pairs grouped by first word
    grouped = {}
    for (a, b), c in sorted(pairs.items(), key=lambda t: (ids[t[0][0]], -t[1], ids[t[0][1]])):
        grouped.setdefault(ids[a], []).extend([ids[b], c])
    # SoftmaxTemperature: twenty words at each temperature, the first two presses of "draw". The block the demo
    # reads is the row of "of" (the, wood, potassium, paper)
    SM_SEED, SM_N, SM_T = 14, 20, [0.1, 0.5, 1, 2, 3]
    def softmax_block(prompt, sm_words, sm_counts):
        sm_scores = [round(math.log(c), 3) for c in sm_counts]      # as the slides print them
        def sm_tally(T, press):
            z = [math.log(c) / T for c in sm_counts]; zt = max(z)   # the arithmetic keeps every digit
            sh_ = [math.exp(v - zt) for v in z]
            r = mulberry32(SM_SEED + press - 1)
            out_ = [0] * len(sm_counts)
            for _ in range(SM_N):
                out_[draw_index(sh_, r())] += 1
            return out_
        return {"prompt": prompt, "words": sm_words, "counts": sm_counts, "scores": sm_scores, "seed": SM_SEED,
                "draws": SM_N, "temperatures": SM_T,
                "tally": {str(T): [sm_tally(T, 1), sm_tally(T, 2)] for T in SM_T}}
    softmax_json = softmax_block("of", of_words, of_counts)
    put("softmax_draws_of", softmax_json, "", "SoftmaxTemperature: scores = ln of the counts of four words after 'of'; twenty "
        "draws at each temperature with mulberry32(14) (first press of 'draw') and mulberry32(15) (second); the tally in "
        "the order of the words")
    text_json = {"source": "Project Gutenberg eBook 14474, Lectures I-VI; rule in figures/src/data2027/p14_14_machine_learning.py",
                 "passage": passage, "excerpts": excerpts, "vocab": inv, "count": [cnt[w] for w in inv],
                 "words": len(W), "pairs_different": len(pairs),
                 "checked_words": chips,
                 "generate": {"seed": GEN_SEED, "words": GEN_WORDS, "start": GEN_START, "top": " ".join(g_top),
                              "drawn": gen_drawn},
                 "softmax": softmax_json,
                 "pairs": {str(k): v for k, v in grouped.items()},
                 "pairs_note": "pairs[id of a word] = [id of follower, count, id, count, ...], most frequent first"}
    return text_json, att, wl_json


# ================================================================ C. Vilnius
def part_vilnius():
    path = fetch("vilnius")
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    put("vilnius_rows", len(df), "rows", "rows of LH000026730.csv")
    put("vilnius_columns", df.shape[1], "columns", "")
    tmax = df[df["TMAX"].str.strip() != ""].copy()
    tmax["q"] = tmax["TMAX_ATTRIBUTES"].str.split(",").str[1].fillna("")
    put("vilnius_tmax_days", len(tmax), "days", "rows with a TMAX")
    fl = tmax[tmax["q"] != ""]
    put("vilnius_tmax_flagged", len(fl), "days", "TMAX with a quality flag (second field of TMAX_ATTRIBUTES)")
    put("vilnius_tmax_flags", dict(sorted(collections.Counter(fl["q"]).items())), "days", "by letter")
    def num(s):
        s = s.str.strip()
        return pd.to_numeric(s.where(s != ""), errors="coerce") / 10
    tmax["tx"] = num(tmax["TMAX"]); tmax["tn"] = num(tmax["TMIN"]); tmax["ta"] = num(tmax["TAVG"])
    tmax["year"] = tmax["DATE"].str[:4].astype(int)
    rule = (tmax["tx"] < tmax["tn"]) | (tmax["tx"] < tmax["ta"])
    tmax["rule"] = rule.fillna(False)
    out = {}
    tot = {"days": 0, "flagged": 0, "found": 0, "false_alarms": 0}
    for yr in [2002, 1999, 1914]:
        d = tmax[tmax["year"] == yr]
        f = d["q"] != ""
        rec = {"days": len(d), "flagged": int(f.sum()), "by_letter": dict(sorted(collections.Counter(d.loc[f, "q"]).items())),
               "rule_found": int((d["rule"] & f).sum()), "rule_false_alarms": int((d["rule"] & ~f).sum()),
               "flagged_months": dict(sorted(collections.Counter(d.loc[f, "DATE"].str[5:7]).items()))}
        if yr == 1999:
            n = d[d["q"] == "N"]
            rec["N_tmax_values"] = sorted(set(n["tx"].tolist())); rec["N_tavg_max"] = float(n["ta"].max())
        if yr == 2002:
            rec["flagged_tmax_below_tmin"] = int(((d["tx"] < d["tn"]) & f).sum())
        out[str(yr)] = rec
        tot["days"] += rec["days"]; tot["flagged"] += rec["flagged"]
        tot["found"] += rec["rule_found"]; tot["false_alarms"] += rec["rule_false_alarms"]
    put("vilnius_sample", out, "days", "three years; rule TMAX < TMIN or TMAX < TAVG")
    put("vilnius_sample_totals", tot, "days", "the three years together")
    put("vilnius_flag_nothing_right", [tot["days"] - tot["flagged"], (tot["days"] - tot["flagged"]) / tot["days"]], "days, share",
        "'flag nothing' on the sample")


# ================================================================ functions
def part_functions():
    e = math.e
    put("fn_exp", {"-2": math.exp(-2), "0": 1.0, "2": math.exp(2),
                   "-0.5": math.exp(-0.5), "0.65": math.exp(0.65), "-0.65": math.exp(-0.65)}, "", "e to a power")
    # the score of row 100000 at the cut, u = -0.650, through e, the sigmoid and the softmax of two scores:
    # each step from the three decimals of the step before, as the slides show them
    e65 = round(math.exp(0.65), 3)
    put("fn_exp_chain_0p65", [math.exp(0.65), 1 / e65, math.exp(-0.65)], "",
        "e^0.650; 1 / (e^0.650 at three decimals); e^-0.650")
    put("fn_sigmoid_chain_m0p65", [math.exp(0.65), 1 + e65, 1 / (1 + e65), 1 / (1 + math.exp(0.65))], "",
        "u = -0.650: e^0.650; 1 + its three decimals; the inverse of that; the sigmoid unrounded")
    em65 = round(math.exp(-0.65), 3)
    put("fn_softmax_two_scores_m0p65", [math.exp(-0.65), em65 + 1, em65 / (em65 + 1), math.exp(-0.65) / (math.exp(-0.65) + 1)], "",
        "scores (-0.650, 0): e^-0.650; the total of the shown numbers; 0.522 / 1.522; the share unrounded (the sigmoid of -0.650)")
    put("fn_sigmoid", {"-2": 1 / (1 + e ** 2), "0": 0.5, "2": 1 / (1 + e ** -2), "-1.5": 1 / (1 + e ** 1.5),
                       "0.5": 1 / (1 + e ** -0.5), "-0.65": 1 / (1 + e ** 0.65)}, "", "sigmoid")
    put("fn_ln", {"1": 0.0, "0.5": math.log(0.5), "0.1": math.log(0.1), "0.01": math.log(0.01), "0.25": math.log(0.25),
                  "0.9": math.log(0.9)}, "", "natural log")
    def soft(s, T):
        ex = [math.exp(v / T) for v in s]
        return ex, sum(ex), [v / sum(ex) for v in ex]
    put("fn_softmax_textbook", {str(T): dict(zip(["e", "total", "shares"], soft([2.0, 1.0, 0.1], T))) for T in [1, 2]}, "",
        "scores 2.0, 1.0, 0.1")
    put("fn_pairs", {"8": 64, "1000": 10 ** 6, "33236": 33236 ** 2}, "scores", "N x N")


# ================================================================ published facts
def part_published():
    P = [
        ("pub_record328_events", 818238, "events", "https://github.com/cernopendata/opendata.cern.ch/blob/master/data/records/atlas-higgs-challenge-2014.json",
         '"number_events": 818238 (the record\'s metadata; opendata.cern.ch/record/328 answered 504 on 17 Dec 2026)'),
        ("pub_record328_size_unpacked", 195543089, "bytes", "same", '"size": 195543089 (distribution), i.e. 186.5 MiB'),
        ("pub_record328_file", "atlas-higgs-challenge-2014-v2.csv.gz", "", "same",
         '"checksum": "adler32:e4717bbe", "size": 65630848, "uri": "root://eospublic.cern.ch//eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014-v2.csv.gz"'),
        ("pub_record328_doi", "10.7483/OPENDATA.ATLAS.ZBP2.M5T8", "", "same", '"doi": "10.7483/OPENDATA.ATLAS.ZBP2.M5T8"'),
        ("pub_doc_undefined_value", -999.0, "", "https://opendata.cern.ch/eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014.pdf (record 329, version 2.3, 21 Jan 2015), Appendix B",
         "Variables are indicated as “may be undefined” when it can happen that they are meaningless or cannot be computed; in this case, their value is −999.0, which is outside the normal range of all variables."),
        ("pub_doc_weight", "sum of weights = expected number of events", "", "same, section 3.3",
         "the sum of the weights of events falling in the region is an unbiased estimate of the expected number of events falling in the same region during a given fixed time interval. In our case, the weights correspond to the quantity of real data taken during the year 2012."),
        ("pub_doc_weight_leak", "weights give away the label", "", "same, section 3.3",
         "Weights were not provided in the test set since the weight distribution of the signal and background sets are very different and so they would have given away the label immediately."),
        ("pub_doc_backgrounds", "Z to tau tau, top pairs, W", "", "same, section 3.3",
         "only three background processes were retained for the Challenge. The first comes from the decay of the Z boson (with mass 91.2 GeV) in two taus. [...] The second set contains events with a pair of top quarks [...] third set involves the decay of the W boson"),
        ("pub_doc_topology", "one tau to e or mu, one to hadrons", "", "same, section 3.2",
         "events where one tau decays into an electron or a muon and two neutrinos, and the other tau decays in hadrons and a neutrino."),
        ("pub_doc_citation", "Adam-Bourdarios, Cowan, Germain, Guyon, Kégl, Rousseau", "", "same, title page",
         "Learning to discover: the Higgs boson machine learning challenge. Claire Adam-Bourdarios, Glen Cowan, Cécile Germain, Isabelle Guyon, Balázs Kégl, David Rousseau. 21st January 2015, version 2.3; DOI 10.7483/OPENDATA.ATLAS.MQ5J.GHXA (record 329)"),
        ("pub_teams_bulletin", 1785, "teams", "https://repository.cern/records/6edxa-d5h55 (CERN Bulletin, 'Machine Learning wins the Higgs Challenge', 26 Nov 2014)",
         "The Challenge, hosted by Kaggle, had an all-time record of 1,785 teams participating."),
        ("pub_teams_opendata_docs", 1785, "teams", "https://github.com/cernopendata/opendata.cern.ch/blob/master/data/docs/atlas-higgs-machine-learning-challenge-2015/atlas-higgs-machine-learning-challenge-2015.md (source of opendata.cern.ch/docs/atlas-higgs-machine-learning-challenge, 504 on 17 Dec 2026)",
         "which ran from May to September 2014 [...] With almost 1,785 teams competing, the event was a huge success."),
        ("pub_hls4ml", "1.3.1", "version", "https://fastmachinelearning.org/hls4ml/",
         "hls4ml is a Python package for machine learning inference in FPGAs. We create firmware implementations of machine learning algorithms using high-level synthesis (HLS)."),
        ("pub_gpt2_parameters", 1.5e9, "parameters", "https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf",
         "Our largest model, GPT-2, is a 1.5B parameter Transformer (abstract; table 2 lists 1542M)"),
        ("pub_gpt2_sizes", {"pieces": 50257, "context_tokens": 1024, "layers": 48, "list_length": 1600,
                            "parameters_millions": 1542, "text_GB": 40}, "",
         "https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf (Radford et al., 2019)",
         "The vocabulary is expanded to 50,257. We also increase the context size from 512 to 1024 tokens | table 2: "
         "1542M 48 1600 (parameters, layers, d_model) | for a total of 40 GB of text | Byte Pair Encoding (BPE) (Sennrich et al., 2015)"),
        ("pub_gpt2_smallest", {"layers": 12, "list_length": 768, "parameters_millions": 117, "models": 4}, "",
         "https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf (Radford et al., 2019)",
         "Table 2. Architecture hyperparameters for the 4 model sizes: 117M 12 768; 345M 24 1024; 762M 36 1280; 1542M 48 1600"),
        ("pub_gpt3_sizes", {"layers": 96, "list_length": 12288, "context_tokens": 2048, "parameters_billions": 175.0}, "",
         "https://arxiv.org/abs/2005.14165 (Brown et al., 2020; read at https://ar5iv.labs.arxiv.org/html/2005.14165)",
         "table 2.1: GPT-3 175B or “GPT-3”: n_params 175.0B, n_layers 96, d_model 12288 | All models use a context window of "
         "n_ctx = 2048 tokens"),
        ("pub_transformer", 2017, "year", "https://arxiv.org/abs/1706.03762",
         "Vaswani, A. et al., 'Attention Is All You Need', submitted 12 Jun 2017"),
        ("pub_nyt_1958", "8 July 1958, p. 25", "", "https://aitopics.org/doc/news:C85C11EF (index of The New York Times, New York edition, p. 25; nytimes.com refused the fetch)",
         "WASHINGTON, July 7 (UPI) -- The Navy revealed the embryo of an electronic computer today that it expects will be able to walk, talk, see, write, reproduce itself and be conscious of its existence."),
        ("pub_firth_1957", 1957, "year", "https://quoteinvestigator.com/2022/09/18/word-company/",
         "“You shall know a word by the company it keeps!” (Firth, 'A Synopsis of Linguistic Theory', Studies in Linguistic Analysis, Philological Society, Oxford 1957; QI cites the 1968 reprint, p. 179)"),
        ("pub_faraday_dates", "December 1860 and January 1861", "", "https://edu.rsc.org/feature/the-chemistry-of-candles/3007566.article",
         "The six Christmas lectures delivered by Michael Faraday at the Royal Institution in December 1860 and January 1861 [...] the book [...] has not been out of print since its first publication in March 1861"),
        ("pub_ghcn_flags", {"D": "failed duplicate check", "I": "failed internal consistency check", "N": "failed naught check", "X": "failed bounds check"},
         "", "https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt (version 3.35), QFLAG", "D = failed duplicate check; I = failed internal consistency check; N = failed naught check; X = failed bounds check"),
        ("pub_ghcn_citation", "Menne et al. 2012, doi:10.7289/V5D21VHZ", "", "same, 'How to cite'",
         "NOAA National Climatic Data Center. http://doi.org/10.7289/V5D21VHZ [access date]. (no licence is named in the readme)"),
    ]
    for name, v, unit, src, quote in P:
        opened = "22 Dec 2026" if name in ("pub_gpt2_sizes", "pub_gpt2_smallest", "pub_gpt3_sizes") else "17 Dec 2026"
        put(name, v, unit, f"published; opened {opened}", source=src, quote=quote)


# ================================================================ main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for k, spec in FILES.items():
        put(f"file_{k}", {"name": spec["name"], "address": spec["urls"][0], "bytes": spec["bytes"], "sha256": spec["sha256"]},
            "", "checked before use")
    scores, pts, _, points_json = part_atlas()
    text_json, att, wl_json = part_candle()
    part_vilnius()
    part_functions()
    part_published()

    def dump(name, obj):
        s = json.dumps(_clean(obj), indent=1, sort_keys=True, ensure_ascii=False) + "\n"
        (OUT / name).write_text(s, encoding="utf-8")
        print(f"{name}: {len(s.encode())} bytes")
    dump("p14.json", NUM)
    dump("p14_scores.json", scores)
    dump("p14_attention.json", att)
    s = json.dumps(text_json, separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n"
    (OUT / "p14_text.json").write_text(s, encoding="utf-8")
    print(f"p14_text.json: {len(s.encode())} bytes")
    s = json.dumps(_clean(wl_json), separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n"
    (OUT / "p14_wordlists.json").write_text(s, encoding="utf-8")
    print(f"p14_wordlists.json: {len(s.encode())} bytes")
    pts.to_csv(OUT / "p14_points.csv", index=False, lineterminator="\n")
    print(f"p14_points.csv: {(OUT / 'p14_points.csv').stat().st_size} bytes")
    s = json.dumps(_clean(points_json), separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n"
    (OUT / "p14_points.json").write_text(s, encoding="utf-8")
    print(f"p14_points.json: {len(s.encode())} bytes")
    dump("p14_shares.json", SHARES)


if __name__ == "__main__":
    main()
