#!/usr/bin/env python3
"""Data of TriggerCut.vue (Lecture 9, Part 1): a cut on pT, the D0 peak that stays.

Reads the LHCb masterclass file (CERN Open Data Portal, record 401; converted
by lectures/workbook/docs/data/root_to_csv.py) and writes, deterministically
(same input, byte-identical output),
lectures/content/public/data/l09_d0_trigger.json:

  pt       the pT histogram, 0 to 12 000 MeV/c in bins of 250, and how many
           candidates lie above 12 000 (drawn off the axis)
  cuts     the cut values, 0 to 10 000 MeV/c in steps of 250; a candidate is
           kept if pT > cut
  kept     for each cut, how many of the 91 583 candidates are kept
  mass     for each cut, the mass histogram of the kept candidates, 1820 to
           1910 MeV/c^2 in 45 bins of 2 MeV (the window and bins of the slide
           "The D0 Mass Peak of LHCb", figures/src/fitting.py d0_hist())

Prints, for every cut, the numbers the component shows: in the peak window
1846-1884 MeV/c^2 (19 bins, +-2.5 sigma of the fitted peak) the count N; the
background B under it from a straight line through the mean counts per bin
of the two side bands 1820-1840 and 1890-1910 (10 bins each, centred on 1830
and 1900; the window is centred on 1865, so B = 19/20 of the side bands'
count); S = N - B; S/B.
Also the mean pT of the side-band candidates and, side-band subtracted, of
the peak: is the signal harder than the random pairs?

Standard library only:

    python figures/src/interactive_l09_trigger_data.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "lectures" / "workbook" / "docs" / "data" / "D0_KPi.csv"
OUT = ROOT / "lectures" / "content" / "public" / "data" / "l09_d0_trigger.json"

M_LO, M_HI, M_W = 1820, 1910, 2           # MeV/c^2: 45 bins
PT_LO, PT_HI, PT_W = 0, 12000, 250        # MeV/c: 48 bins
CUTS = list(range(0, 10001, 250))         # MeV/c: 41 cuts
PEAK = (1846, 1884)                       # 19 bins, centred on 1865
SIDES = ((1820, 1840), (1890, 1910))      # 10 bins each


def load():
    with CSV.open(newline="") as f:
        rows = list(csv.DictReader(f))
    return [float(r["M"]) for r in rows], [float(r["PT"]) for r in rows]


def mass_hist(ms):
    n = [0] * ((M_HI - M_LO) // M_W)
    for m in ms:
        if M_LO <= m < M_HI:
            n[int((m - M_LO) // M_W)] += 1
    return n


def window(n, lo, hi):
    return sum(n[(lo - M_LO) // M_W:(hi - M_LO) // M_W])


def signal(n):
    """N in the peak window, B from the side-band line, S = N - B."""
    N = window(n, *PEAK)
    left, right = (window(n, *s) for s in SIDES)
    nb = (SIDES[0][1] - SIDES[0][0]) // M_W            # 10 bins a side
    per_bin = lambda m: left / nb + (right / nb - left / nb) * (m - 1830) / (1900 - 1830)
    B = sum(per_bin(M_LO + M_W * (i + 0.5)) for i in range((PEAK[0] - M_LO) // M_W, (PEAK[1] - M_LO) // M_W))
    return N, B, N - B, left, right


def main():
    mass, pt = load()
    total = len(mass)
    print(f"{CSV.relative_to(ROOT)}: {total} candidates; pT {min(pt):.1f} to {max(pt):.1f} MeV/c;"
          f" M {min(mass):.1f} to {max(mass):.1f} MeV/c^2")
    print(f"  in the mass window {M_LO}-{M_HI}: {sum(M_LO <= m < M_HI for m in mass)}")
    print(f"  pT below 2500: {sum(p < 2500 for p in pt)}; below 2000: {sum(p < 2000 for p in pt)}")

    pth = [0] * ((PT_HI - PT_LO) // PT_W)
    above = 0
    for p in pt:
        if p >= PT_HI:
            above += 1
        else:
            pth[int((p - PT_LO) // PT_W)] += 1

    kept, hists = [], []
    print("\n  cut   kept     %       N        B        S     S/B   S of no cut")
    s0 = None
    for c in CUTS:
        ms = [m for m, p in zip(mass, pt) if p > c]
        n = mass_hist(ms)
        kept.append(len(ms))
        hists.append(n)
        N, B, S, _, _ = signal(n)
        s0 = S if s0 is None else s0
        print(f"  {c:5d} {len(ms):6d} {100 * len(ms) / total:6.2f} {N:6d} {B:8.1f} {S:8.1f} {S / B:6.2f}"
              f"  {100 * S / s0:5.1f} %")

    # Is the signal harder? Mean pT in the side bands, and of the peak minus side bands.
    side = [p for m, p in zip(mass, pt) if any(lo <= m < hi for lo, hi in SIDES)]
    peak = [p for m, p in zip(mass, pt) if PEAK[0] <= m < PEAK[1]]
    # the side bands are centred on the window and 20/19 as wide: 19/20 of them stand in for B
    k = 19 / 20
    mean_side = sum(side) / len(side)
    mean_sig = (sum(peak) - k * sum(side)) / (len(peak) - k * len(side))
    print(f"\n  mean pT, side bands (random pairs): {mean_side:.0f} MeV/c ({len(side)} candidates)")
    print(f"  mean pT, peak window minus 19/20 of the side bands (D0): {mean_sig:.0f} MeV/c"
          f" ({len(peak) - k * len(side):.0f} candidates)")

    obj = {
        "about": "LHCb D0 -> K- pi+ candidates (CERN Open Data Portal, record 401, the masterclass file):"
                 " the pT histogram, and for each cut pT > cut the number kept and the mass histogram"
                 " of the kept candidates. figures/src/interactive_l09_trigger_data.py",
        "total": total,
        "pt": {"lo": PT_LO, "hi": PT_HI, "width": PT_W, "counts": pth, "above": above},
        "cuts": CUTS,
        "kept": kept,
        "mass": {"lo": M_LO, "hi": M_HI, "width": M_W, "counts": hists},
        "peak": list(PEAK),
        "sides": [list(s) for s in SIDES],
    }
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"\n  wrote {OUT.relative_to(ROOT)} ({len(text.encode())} bytes)")


if __name__ == "__main__":
    main()
