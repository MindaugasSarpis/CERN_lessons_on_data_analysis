"""A step that draws at random: the ± of GISTEMP's trend from 1000 draws.

Run in the lecture's folder (made by prepare.sh, after bash rebuild.sh):

    python trend_resampled.py          # no seed: other draws on every run
    python trend_resampled.py 2027     # the seed 2027: the same draws

One draw: 56 of the 56 years 1970-2025 at random, each put back, so that a
year may come twice; the line fitted to the drawn years. The ± is the scatter
(standard deviation) of the 1000 slopes. Not a step of rebuild.sh: it is here
to show what a seed does to a checksum. Standard library only.
"""
import csv
import math
import random
import sys

DRAWS = 1000


def slope(years, values):
    """The slope of the least-squares line, in °C per decade."""
    n = len(years)
    x_mean, y_mean = sum(years) / n, sum(values) / n
    sxy = sum((x - x_mean) * (y - y_mean) for x, y in zip(years, values))
    return 10 * sxy / sum((x - x_mean) ** 2 for x in years)


def drawn(years, values, seed=None):
    """The 1000 slopes, and the years of the first draw (all n of them)."""
    generator = random.Random(seed)
    n = len(years)
    slopes, first = [], None
    for _ in range(DRAWS):
        # random() gives a number from 0 up to 1; times n, cut: a position
        rows = [int(generator.random() * n) for _ in range(n)]
        first = first or [years[k] for k in rows]
        slopes.append(slope([years[k] for k in rows], [values[k] for k in rows]))
    return slopes, first


def scatter(slopes):
    """The standard deviation of the slopes."""
    mean = sum(slopes) / len(slopes)
    return math.sqrt(sum((b - mean) ** 2 for b in slopes) / (len(slopes) - 1))


def resampled(years, values, seed=None):
    """The scatter of the slopes, and the first five years drawn."""
    slopes, first = drawn(years, values, seed)
    return scatter(slopes), first[:5]


if __name__ == "__main__":
    with open("results/anomalies.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if 1970 <= int(r["year"]) <= 2025]
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else None
    error, first = resampled([int(r["year"]) for r in rows], [float(r["gistemp"]) for r in rows], seed)
    with open("results/trend_error.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(f"± {error:.6f} °C per decade from {DRAWS} draws\n")
    print("first years drawn:", *first)
    print(f"± {error:.6f} °C per decade")
