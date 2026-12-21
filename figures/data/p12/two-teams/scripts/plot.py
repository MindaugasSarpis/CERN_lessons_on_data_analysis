"""The two series and their lines 1970-2025, drawn from anomalies.csv and trends.txt."""
import csv

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt

with open("results/anomalies.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
with open("results/trends.txt", encoding="utf-8") as f:
    lines = [l.split() for l in f if l.startswith("  line")]

fig, ax = plt.subplots(figsize=(8, 4.5))
for column, label, line in (("gistemp", "GISTEMP", lines[0]), ("hadcrut5", "HadCRUT5", lines[1])):
    dots = ax.plot([int(r["year"]) for r in rows], [float(r[column]) for r in rows],
                   ".", label=label)
    ax.plot([1970, 2025], [float(line[1]), float(line[5])], color=dots[0].get_color())
ax.set_xlabel("year")
ax.set_ylabel("temperature anomaly (°C), 1961–1990 = 0")
ax.legend(frameon=False)
fig.savefig("results/two_teams.svg")
print("plot: results/two_teams.svg")
