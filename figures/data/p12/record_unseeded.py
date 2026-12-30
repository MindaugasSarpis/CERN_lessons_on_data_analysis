"""Record runs of trend_resampled.py without a seed, for the SeededDraws demo.

Runs without a seed cannot be repeated, so they are recorded once and the data
script (figures/src/data2027/p12_*.py) reads the record. Run from the repository
root with the canonical environment:

    ~/micromamba/envs/figures/bin/python -I figures/data/p12/record_unseeded.py

Reads the chain's own table, lectures/content/data2027/p12_anomalies.csv
(GISTEMP on 1961-1990, 1970-2025), and writes unseeded_runs.json beside this
file: for each run the 56 years of its first draw and its 1000 slopes (°C per
decade, 12 decimals). Running it again writes other runs: that is the point.
"""
import csv
import json
import platform
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import trend_resampled as step  # noqa: E402

RUNS = 6

with open(REPO / "lectures" / "content" / "data2027" / "p12_anomalies.csv", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if 1970 <= int(r["year"]) <= 2025]
years = [int(r["year"]) for r in rows]
values = [float(r["gistemp"]) for r in rows]

runs = []
for _ in range(RUNS):
    slopes, first = step.drawn(years, values)          # no seed
    runs.append({"first": first, "slopes": [round(b, 12) for b in slopes]})
record = {"recorded": date.today().isoformat(), "python": platform.python_version(),
          "how": "trend_resampled.drawn(years, values) with no seed, GISTEMP 1970-2025 on 1961-1990",
          "runs": runs}
(HERE / "unseeded_runs.json").write_text(json.dumps(record, indent=0) + "\n", encoding="utf-8", newline="\n")
for q in runs:
    print(q["first"][:5], f"{step.scatter(q['slopes']):.6f}")
