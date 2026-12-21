"""The trend 1970-2025 of both series: the slope of the least-squares line, with its ±."""
import csv
import math


def trend(years, values):
    """The slope of the least-squares line, in °C per decade."""
    n = len(years)
    x_mean = sum(years) / n
    y_mean = sum(values) / n
    sxy = sum((x - x_mean) * (y - y_mean) for x, y in zip(years, values))
    sxx = sum((x - x_mean) ** 2 for x in years)
    return 10 * sxy / sxx


def fit(years, values):
    """Slope and its standard error (°C per decade), the line at the first and last year."""
    n = len(years)
    x_mean, y_mean = sum(years) / n, sum(values) / n
    slope = trend(years, values) / 10
    misses = [y - (y_mean + slope * (x - x_mean)) for x, y in zip(years, values)]
    scatter = math.sqrt(sum(m * m for m in misses) / (n - 2))
    sxx = sum((x - x_mean) ** 2 for x in years)
    line = [y_mean + slope * (x - x_mean) for x in (years[0], years[-1])]
    return 10 * slope, 10 * scatter / math.sqrt(sxx), line


if __name__ == "__main__":
    with open("results/anomalies.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if 1970 <= int(r["year"]) <= 2025]
    years = [int(r["year"]) for r in rows]
    out, slopes = [], []
    for name, column in (("GISTEMP", "gistemp"), ("HadCRUT5", "hadcrut5")):
        slope, se, (first, last) = fit(years, [float(r[column]) for r in rows])
        slopes.append(slope)
        out += [f"{name} 1970-2025",
                f"  trend {slope:+.4f} ± {se:.4f} °C per decade",
                f"  line {first:+.3f} °C in 1970, {last:+.3f} °C in 2025"]
    out.append(f"difference {abs(slopes[1] - slopes[0]):.4f} °C per decade")
    with open("results/trends.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print(f"trend: {slopes[0]:+.4f} and {slopes[1]:+.4f} °C per decade,"
          f" difference {abs(slopes[1] - slopes[0]):.4f}")
