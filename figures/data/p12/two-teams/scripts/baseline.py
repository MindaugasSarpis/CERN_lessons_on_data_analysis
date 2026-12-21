"""Both series on the baseline 1961-1990: each minus its own mean over those 30 years."""
import csv


def read(path):
    with open(path, encoding="utf-8") as f:
        return {int(r["year"]): float(r["anomaly"]) for r in csv.DictReader(f)}


gistemp = read("results/gistemp.csv")
hadcrut5 = read("results/hadcrut5.csv")
years = sorted(set(gistemp) & set(hadcrut5))
period = range(1961, 1991)
g0 = sum(gistemp[y] for y in period) / 30
h0 = sum(hadcrut5[y] for y in period) / 30

with open("results/anomalies.csv", "w", encoding="utf-8", newline="\n") as f:
    f.write("year,gistemp,hadcrut5\n")
    for y in years:
        f.write(f"{y},{gistemp[y] - g0},{hadcrut5[y] - h0}\n")

print(f"baseline: {len(years)} years on 1961-1990, {g0:.4f} and {h0:.4f} subtracted")
