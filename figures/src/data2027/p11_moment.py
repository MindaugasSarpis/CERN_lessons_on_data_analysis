#!/usr/bin/env python3
"""The numbers of Lecture 10's main moment: the D0 -> K- pi+ peak growing out of
the background as the rows of the LHCb file arrive, and the same for a window
with no D0 in it.

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p11_moment.py

Reads lectures/workbook/docs/data/D0_KPi.csv (SHA-256 checked; the file of
p11_11_a_signal_on_a_background.py) and writes lectures/content/data2027/p11_moment.json:

  checkpoints  the numbers of rows at which the state is known: every row from
               1 to 300, then 300 steps of equal ratio to all 91 583; the stops
               of the slide are among them
  hist         for each checkpoint, the counts of the first k rows in bins of
               4 MeV/c^2 from 1808 to 1920 (28 bins)
  d0           for each checkpoint: lower sideband, window, upper sideband
               (1816-1836, 1841-1889, 1894-1914 MeV/c^2; factor 48 / 40 = 1.2)
  empty        for each checkpoint: lower sideband, window, upper sideband of
               the window with no D0 (1894-1899, 1899-1909, 1909-1914; factor 1)
  stretches    the file cut into 305 stretches of 300 rows, z of both windows
               read every 10 rows from row 30 to row 300 (28 looks)
  check        the numbers quoted in the notes, computed here

z = (n - N_bkg) / sqrt(N_bkg + (its +-)^2), N_bkg = k S, its +- = k sqrt(S): the
deck's definition (the sideband's own +- included). Deterministic.
"""
import hashlib
import json
import math
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
CSV = REPO / "lectures/workbook/docs/data/D0_KPi.csv"
OUT = REPO / "lectures/content/data2027/p11_moment.json"
CSV_SHA = "25c3c97299ea844f27308fde20a00ecaa87580868f3c767d7ade5621c1505136"

D0 = dict(lower=(1816.0, 1836.0), window=(1841.0, 1889.0), upper=(1894.0, 1914.0))
EMPTY = dict(lower=(1894.0, 1899.0), window=(1899.0, 1909.0), upper=(1909.0, 1914.0))
LO, HI, BW = 1808.0, 1920.0, 4.0
STOPS = [20, 50, 70, 100, 200, 500, 1500, 5000, 20000]   # and all rows
STRETCH, FIRST_LOOK, EVERY = 300, 30, 10


def factor(reg):
    side = (reg["lower"][1] - reg["lower"][0]) + (reg["upper"][1] - reg["upper"][0])
    return (reg["window"][1] - reg["window"][0]) / side


def z_of(lower, window, upper, k):
    s = lower + upper
    if s == 0:
        return None
    nb = k * s
    return (window - nb) / math.sqrt(nb + k * k * s)


def main():
    h = hashlib.sha256(CSV.read_bytes()).hexdigest()
    assert h == CSV_SHA, f"D0_KPi.csv changed: {h}"
    m = np.loadtxt(CSV, delimiter=",", skiprows=1, usecols=0)
    n = len(m)

    geo = np.unique(np.round(np.geomspace(300, n, 301)).astype(int))
    checkpoints = sorted(set(range(1, 301)) | set(geo.tolist()) | set(STOPS) | {n})

    edges = np.arange(LO, HI + BW / 2, BW)
    idx = np.floor((m - LO) / BW).astype(int)
    inside = (m >= LO) & (m < HI)
    onehot = np.zeros((n, len(edges) - 1), dtype=np.int32)
    onehot[np.nonzero(inside)[0], idx[inside]] = 1
    cum_hist = np.cumsum(onehot, axis=0)

    def cum_regions(reg):
        cols = [((m >= a) & (m < b)).astype(np.int32) for a, b in (reg["lower"], reg["window"], reg["upper"])]
        return np.cumsum(np.stack(cols, axis=1), axis=0)

    d0c, emc = cum_regions(D0), cum_regions(EMPTY)
    kd, ke = factor(D0), factor(EMPTY)
    rows = [k - 1 for k in checkpoints]

    # 305 stretches of 300 rows, z of both windows read every 10 rows
    looks = list(range(FIRST_LOOK, STRETCH + 1, EVERY))
    z_d0, z_em = [], []
    for b in range(n // STRETCH):
        a = b * STRETCH
        def zs(c, k):
            base = c[a - 1] if a else np.zeros(3, dtype=np.int64)
            out = []
            for L in looks:
                lo, w, up = (c[a + L - 1] - base).tolist()
                z = z_of(lo, w, up, k)
                out.append(None if z is None else round(z, 3))
            return out
        z_d0.append(zs(d0c, kd))
        z_em.append(zs(emc, ke))

    def reached(series, cut):
        return sum(1 for s in series if max(v for v in s if v is not None) >= cut)

    def ended(series, cut):
        return sum(1 for s in series if s[-1] is not None and s[-1] >= cut)

    def state(k, c, kk):
        lo, w, up = c[k - 1].tolist()
        s = lo + up
        nb = kk * s
        return dict(rows=k, lower=lo, window=w, upper=up, n_bkg=round(nb, 2),
                    n_bkg_err=round(kk * math.sqrt(s), 2), n_sig=round(w - nb, 2),
                    z=round(z_of(lo, w, up, kk), 3))

    trace_e = [z_of(*emc[k - 1].tolist(), ke) for k in checkpoints if k >= 10]
    trace_d = [(k, z_of(*d0c[k - 1].tolist(), kd)) for k in checkpoints if k >= 10]
    first3 = next(k for k, z in trace_d if z is not None and z >= 3)

    check = dict(
        stops_d0=[state(k, d0c, kd) for k in STOPS + [n]],
        all_empty=state(n, emc, ke),
        empty_trace_from10=dict(min=round(min(z for z in trace_e if z is not None), 3),
                                max=round(max(z for z in trace_e if z is not None), 3)),
        d0_first_row_z_ge3=first3,
        stretches=dict(count=len(z_d0), rows=STRETCH, looks=len(looks),
                       empty_reached_2=reached(z_em, 2), empty_reached_3=reached(z_em, 3),
                       empty_ended_3=ended(z_em, 3), empty_ended_2=ended(z_em, 2),
                       d0_reached_3=reached(z_d0, 3), d0_ended_3=ended(z_d0, 3),
                       d0_ended_5=ended(z_d0, 5)),
        sqrt_n_from_1500=round(state(1500, d0c, kd)["z"] * math.sqrt(n / 1500), 2),
    )

    out = dict(
        source="D0_KPi.csv (CERN Open Data record 401), sha256 " + CSV_SHA[:12],
        rows=n,
        edges=dict(lo=LO, hi=HI, width=BW),
        d0=dict(regions=D0, factor=kd, counts=d0c[rows].tolist()),
        empty=dict(regions=EMPTY, factor=ke, counts=emc[rows].tolist()),
        stops=STOPS + [n],
        checkpoints=checkpoints,
        hist=cum_hist[rows].tolist(),
        stretches=dict(rows=STRETCH, looks=looks, d0=z_d0, empty=z_em),
        check=check,
    )
    OUT.write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(json.dumps(check, indent=1))
    print(f"wrote {OUT.relative_to(REPO)} ({OUT.stat().st_size // 1024} kB)")


if __name__ == "__main__":
    main()
