#!/usr/bin/env python
"""P14 · Machine Learning: every number of the brief, computed from the files.

Brief: docs/superpowers/specs/2027-briefs/P14-14-machine-learning.md.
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
                       packed for the exact count, the sliders' ranges and the presets
  p14_text.json        the NextWordCounts passage, the vocabulary and every counted pair; the
                       generated lines and the twenty-word draws of SoftmaxTemperature
  p14_attention.json   the contexts "a piece of ___" and "of the carbonic ___": rows, lists, weights,
                       weighted means, and the mean loss against the score

Deterministic: fixed seeds, sorted keys, floats rounded to 8 significant digits.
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

CACHE = Path(os.environ.get("COURSE2027_CACHE",
                            "~/claude_sessions/data-cache/course2027")).expanduser() / "p14"
REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
FAST = "--fast" in sys.argv          # skip the slow scikit-learn fits (seminar)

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
    rows3 = {}
    for e in [100007, 100001, 100000]:
        k = int(np.flatnonzero(ids == e)[0])
        a, b_ = -0.03 * x1[k], 0.04 * x2[k]
        u = a + b_ - 0.9
        yh = float(sigmoid(u)); p = yh if y[k] == 1 else 1 - yh
        rows3[str(e)] = {"x1": x1[k], "x2": x2[k], "w1x1": a, "w2x2": b_, "u": u, "yhat": yh, "p": p,
                         "loss": -math.log(p), "label": int(y[k])}
    put("hand_three_rows", rows3, "", "three rows through the hand-set neuron")
    prod = math.prod(r["p"] for r in rows3.values())
    put("hand_three_product", prod, "", "product of the three p, unrounded")
    put("hand_three_product_rounded", 0.874 * 0.783 * 0.242, "", "product of the three shown numbers")
    put("hand_three_minus_ln_product", -math.log(prod), "", "-ln of the product")
    put("hand_three_loss_sum", sum(r["loss"] for r in rows3.values()), "", "sum of the three losses")
    put("hand_row100007_doubled_u", 2 * rows3["100007"]["u"], "", "u with w1, w2, b doubled")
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
    others_idx = np.delete(np.arange(len(y)), 7)
    pick = np.sort(np.r_[np.random.default_rng(14).choice(others_idx, 1999, replace=False), 7])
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
    k7 = int(np.flatnonzero(ids == 100007)[0])
    put("playground_row100007_u", {p_["id"]: (round(p_["w1"] * 1e4) * int(x1m[k7]) + round(p_["w2"] * 1e4) * int(x2m[k7])
                                               + round(p_["b"] * 1e3) * 10000) / 1e7 for p_ in presets}, "",
        "u of row 100007 at each preset, exact")
    points_json = {
        "rule": "u = w1 x1 + w2 x2 + b with x in GeV; signal if u > 0. Counted over all training rows in whole numbers: "
                "w1, w2 in units of 0.0001, b in units of 0.001, x in MeV",
        "rows": len(y), "signal": ns, "background": nb, "classes": ["background", "signal"],
        "x1": {"axis": "transverse mass *x*_1 (GeV)", "unit": "GeV", "column": "DER_mass_transverse_met_lep", "shown": [0, 200]},
        "x2": {"axis": "tau momentum *x*_2 (GeV)", "unit": "GeV", "column": "PRI_tau_pt", "shown": [20, 160]},
        "range": {"w1": [-0.1, 0.1, 0.001], "w2": [-0.1, 0.1, 0.001], "b": [-3.0, 3.0, 0.1]},
        "range_note": "min, max and the sliders' step; a preset may hold w to 0.0001 and b to 0.001",
        "presets": presets,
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
    sent = "now that water was produced by the candle".split()
    put("candle_card_sentence_ids", [ids[w] for w in sent], "", "ids of the card's sentence")
    raw_l = [re.sub(r"\s+", " ", t) for t in (six[a:b] for a, b in zip(
        [m.start() for m in re.finditer(r"^LECTURE [IVX]+\.\s*$", six, re.M)],
        [m.start() for m in re.finditer(r"^LECTURE [IVX]+\.\s*$", six, re.M)][1:] + [len(six)]))]
    def where(s):
        return [k + 1 for k, t in enumerate(raw_l) if s in t.replace("’", "'")]
    put("candle_card_sentence_lecture", where("Now, that water was produced by the candle."), "lecture", "lectures holding the sentence")
    put("candle_room_sentence_lecture", where("You see how it burns in the air."), "lecture", "lectures holding the sentence")

    first = collections.Counter(W[:-1])   # how often a word has a next word
    fol = collections.defaultdict(collections.Counter)
    for a, b in zip(W, W[1:]):
        fol[a][b] += 1
    def top(w, n):
        return [[b, c] for b, c in sorted(fol[w].items(), key=lambda t: (-t[1], ids[t[0]]))[:n]]
    after = {}
    for w in ["carbonic", "lime", "the", "at", "of", "you", "see", "it"]:
        after[w] = {"count": cnt[w], "as_first_of_pair": first[w], "different": len(fol[w]), "top": top(w, 8)}
    put("candle_followers", after, "", "followers of chosen words (count, pairs it starts, distinct followers, top 8)")
    put("candle_share_acid_after_carbonic", fol["carbonic"]["acid"] / first["carbonic"], "share", "63 / 64")
    put("candle_share_the_after_of", fol["of"]["the"] / first["of"], "share", "")
    put("candle_minus_ln_the_after_of", [-math.log(fol["of"]["the"] / first["of"]), -math.log(0.285)], "",
        "-ln of the unrounded and of the rounded share")
    at_top3 = sum(c for _, c in top("at", 3))
    put("candle_at_rest", first["at"] - at_top3, "occurrences", "after 'at', beyond the three most frequent followers")
    pof = [(a, b, c) for (a, b, c) in zip(W, W[1:], W[2:]) if a == "piece" and b == "of"]
    pc = collections.Counter(c for _, _, c in pof)
    put("candle_after_piece_of", {"count": len(pof), "top": sorted(pc.items(), key=lambda t: (-t[1], ids[t[0]]))[:6],
                                  "the": pc.get("the", 0)}, "", "words after 'piece of'")
    room = "you see how it burns in the air".split()
    steps = []
    prod = 1.0
    hits = 0
    for a, b in zip(room, room[1:]):
        sh = fol[a][b] / first[a]
        prod *= sh
        best = top(a, 3)
        hits += best[0][0] == b
        steps.append({"given": a, "word": b, "count": fol[a][b], "of": first[a], "share": sh, "top3": best})
    put("candle_room_steps", steps, "", "the room's sentence, each word given the one before")
    put("candle_room_hits", hits, "places of 7", "places where the most frequent follower is the text's word")
    put("candle_room_product", prod, "", "product of the seven shares")
    put("candle_room_losses", {"minus_ln": [-math.log(t["share"]) for t in steps],
                               "mean": -math.log(prod) / len(steps)}, "", "-ln of each of the seven shares, and their mean")
    # generation
    g = ["the"]
    for _ in range(12):
        g.append(top(g[-1], 1)[0][0])
    g_greedy = list(g)
    put("candle_generate_greedy", " ".join(g), "", "most frequent follower, 12 words after 'the'")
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
    put("candle_generate_drawn", drawn_line("the", 1), "",
        "mulberry32(3) of components/demo/rng.js; followers ordered by count, then id; the first whose running "
        "count passes r x the word's count; 12 words after 'the'")
    put("candle_generate_drawn_more", {w_: [drawn_line(w_, n_) for n_ in (1, 2, 3)] for w_ in ["the", "you", "at"]}, "",
        "the first three drawn lines from each word (seeds 3, 4, 5)")
    def pairs_of_line_in_text(line):
        ws = line.split()
        return all(fol[a][b] > 0 for a, b in zip(ws, ws[1:]))
    put("candle_generate_drawn_in_text", {"every_pair_occurs": pairs_of_line_in_text(drawn_line("the", 1)),
                                          "line_occurs": (" " + drawn_line("the", 1) + " ") in (" " + " ".join(W) + " ")}, "",
        "the drawn line from 'the': every neighbouring pair occurs in the text; the line as a whole does not")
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
    # the losses of "wood" and "acid" with the weight 0.909 always at one place, and with attention
    truth = {"piece": "wood", "carbonic": "acid"}
    def loss_of(key, wt_):
        return -math.log(mix(ctxs[key]["shares"], wt_)[cands.index(truth[key])])
    fixed = {"two_back": {k: loss_of(k, soft_([0, 3, 0])) for k in ctxs}, "last": {k: loss_of(k, soft_([0, 0, 3])) for k in ctxs},
             "attention": {k: loss_of(k, ctxs[k]["weights"]) for k in ctxs}}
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
           "e3": math.exp(3), "total": 2 + math.exp(3), "vocabulary": len(cnt)}
    put("candle_attention", att, "", "counts at distance 3, 2, 1 before the gap, as shares of five words; scores = ask x hold, "
        "added; softmax; weighted mean of the three rows")
    p_of = ctxs["piece"]["shares"][2][1]
    put("candle_wood_of_alone", [p_of, -math.log(p_of)], "", "'wood' from the row of 'of' alone: 9 / 352, and its loss")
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
    chips = ["the", "you", "at", "of", "carbonic", "lime"]
    put("candle_passage_holds", {w: w in pw for w in chips}, "",
        "whether the passage holds the words the slides name; NextWordCounts offers all six as buttons")
    assert all(w in ids for w in chips) and "the" in pw and "you" in pw
    joined = " " + " ".join(pw) + " "
    put("candle_passage_holds_room_sentence", " you see how it burns in the air " in joined, "", "must be false")
    # the text JSON for the component: vocabulary, counts, pairs grouped by first word
    grouped = {}
    for (a, b), c in sorted(pairs.items(), key=lambda t: (ids[t[0][0]], -t[1], ids[t[0][1]])):
        grouped.setdefault(ids[a], []).extend([ids[b], c])
    # SoftmaxTemperature: twenty words after "at" at each temperature, the first two presses of "draw"
    SM_SEED, SM_N, SM_T = 14, 20, [0.1, 0.5, 1, 2, 3]
    sm_words = [b for b, _ in top("at", 3)]; sm_counts = [c for _, c in top("at", 3)]
    sm_scores = [round(math.log(c), 3) for c in sm_counts]      # as the slides print them
    def sm_tally(T, press):
        z = [math.log(c) / T for c in sm_counts]; zt = max(z)   # the arithmetic keeps every digit
        sh_ = [math.exp(v - zt) for v in z]
        r = mulberry32(SM_SEED + press - 1)
        out_ = [0, 0, 0]
        for _ in range(SM_N):
            out_[draw_index(sh_, r())] += 1
        return out_
    softmax_json = {"prompt": "at", "words": sm_words, "counts": sm_counts, "scores": sm_scores, "seed": SM_SEED,
                    "draws": SM_N, "temperatures": SM_T,
                    "tally": {str(T): [sm_tally(T, 1), sm_tally(T, 2)] for T in SM_T}}
    put("softmax_draws", softmax_json, "", "SoftmaxTemperature: scores = ln of the counts after 'at' (printed to three "
        "decimals, used with every digit); twenty draws at each temperature with mulberry32(14) (first press of 'draw') "
        "and mulberry32(15) (second)")
    text_json = {"source": "Project Gutenberg eBook 14474, Lectures I-VI; rule in figures/src/data2027/p14_14_machine_learning.py",
                 "passage": passage, "vocab": inv, "count": [cnt[w] for w in inv],
                 "words": len(W), "pairs_different": len(pairs),
                 "checked_words": chips,
                 "generate": {"seed": GEN_SEED, "words": GEN_WORDS, "start": "the", "top": " ".join(g_greedy),
                              "drawn": [drawn_line("the", n_) for n_ in (1, 2, 3)]},
                 "softmax": softmax_json,
                 "pairs": {str(k): v for k, v in grouped.items()},
                 "pairs_note": "pairs[id of a word] = [id of follower, count, id, count, ...], most frequent first"}
    return text_json, att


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
    put("fn_exp", {"-2": math.exp(-2), "0": 1.0, "2": math.exp(2), "1.939": math.exp(1.939), "-1.939": math.exp(-1.939),
                   "-0.5": math.exp(-0.5)}, "", "e to a power")
    put("fn_sigmoid_chain_1p939", [1 + math.exp(-1.939), 1 / (1 + math.exp(-1.939))], "", "1 + e^-1.939 and its inverse")
    put("fn_sigmoid", {"-2": 1 / (1 + e ** 2), "0": 0.5, "2": 1 / (1 + e ** -2), "-1.5": 1 / (1 + e ** 1.5),
                       "0.5": 1 / (1 + e ** -0.5)}, "", "sigmoid")
    put("fn_ln", {"1": 0.0, "0.5": math.log(0.5), "0.1": math.log(0.1), "0.01": math.log(0.01), "0.25": math.log(0.25),
                  "0.9": math.log(0.9)}, "", "natural log")
    sc = [math.log(45), math.log(18), math.log(6)]
    def soft(s, T):
        ex = [math.exp(v / T) for v in s]
        return ex, sum(ex), [v / sum(ex) for v in ex]
    put("fn_softmax_at_scores", sc, "", "ln 45, ln 18, ln 6")
    put("fn_softmax_at", {str(T): dict(zip(["e", "total", "shares"], soft(sc, T))) for T in [0.1, 0.5, 1, 2, 3]}, "",
        "softmax of the scores / T")
    put("fn_softmax_at_scores_div_0p1", [v / 0.1 for v in sc], "", "scores at T = 0.1")
    sc3 = [round(v, 3) for v in sc]
    put("fn_softmax_at_3dec", soft(sc3, 1)[2], "", "shares from the scores rounded to 3 decimals")
    sc2 = [round(v, 2) for v in sc]
    put("fn_softmax_at_2dec", soft(sc2, 1)[2], "", "shares from the scores rounded to 2 decimals")
    put("fn_softmax_textbook", {str(T): dict(zip(["e", "total", "shares"], soft([2.0, 1.0, 0.1], T))) for T in [1, 2]}, "",
        "scores 2.0, 1.0, 0.1")
    put("fn_softmax_two_classes", math.exp(2) / (math.exp(2) + 1), "", "scores (2, 0)")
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
        ("pub_gpt3_parameters", 1.75e11, "parameters", "https://arxiv.org/abs/2005.14165 (Brown et al., 'Language Models are Few-Shot Learners', 28 May 2020)",
         "175 billion parameters, 10x more than any previous non-sparse language model"),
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
        put(name, v, unit, "published; opened 17 Dec 2026", source=src, quote=quote)


# ================================================================ main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for k, spec in FILES.items():
        put(f"file_{k}", {"name": spec["name"], "address": spec["urls"][0], "bytes": spec["bytes"], "sha256": spec["sha256"]},
            "", "checked before use")
    scores, pts, _, points_json = part_atlas()
    text_json, att = part_candle()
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
    pts.to_csv(OUT / "p14_points.csv", index=False, lineterminator="\n")
    print(f"p14_points.csv: {(OUT / 'p14_points.csv').stat().st_size} bytes")
    s = json.dumps(_clean(points_json), separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n"
    (OUT / "p14_points.json").write_text(s, encoding="utf-8")
    print(f"p14_points.json: {len(s.encode())} bytes")


if __name__ == "__main__":
    main()
