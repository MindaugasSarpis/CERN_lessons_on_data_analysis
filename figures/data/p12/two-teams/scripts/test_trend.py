"""Seven tests: four known answers of trend(), three facts of the result files."""
import csv

from trend import trend

years = list(range(1970, 2026))
line = [0.02 * (y - 1970) for y in years]  # 0.20 °C per decade
assert abs(trend(years, line) - 0.20) <= 1e-9
assert abs(trend(years, [0.5] * len(years)) - 0.00) <= 1e-9
assert abs(trend(years, [v + 0.10 for v in line]) - 0.20) <= 1e-9
gap = [y for y in years if y != 2000]
assert abs(trend(gap, [0.02 * (y - 1970) for y in gap]) - 0.20) <= 1e-9


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


assert len(rows("results/gistemp.csv")) == 146, len(rows("results/gistemp.csv"))
anomalies = rows("results/anomalies.csv")
assert len(anomalies) == 146, len(anomalies)
window = [r for r in anomalies if 1970 <= int(r["year"]) <= 2025]
gistemp_trend = trend([int(r["year"]) for r in window], [float(r["gistemp"]) for r in window])
assert abs(gistemp_trend - 0.2021) <= 0.00005, gistemp_trend
print("7 tests passed")
