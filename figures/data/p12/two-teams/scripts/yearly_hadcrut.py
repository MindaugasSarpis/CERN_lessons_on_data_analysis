"""HadCRUT5: the mean of the 12 months of each year; a year with fewer is dropped."""
import csv

months = {}
with open("data/raw/hadcrut5.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        year = row["Time"][:4]
        months.setdefault(year, []).append(float(row["Anomaly (deg C)"]))

kept = {y: v for y, v in months.items() if len(v) == 12}
dropped = {y: len(v) for y, v in months.items() if len(v) != 12}

with open("results/hadcrut5.csv", "w", encoding="utf-8", newline="\n") as f:
    f.write("year,anomaly\n")
    for year, values in kept.items():
        f.write(f"{year},{sum(values) / 12}\n")

print(f"{len(months)} years read, {len(kept)} kept, {len(dropped)} dropped ("
      + ", ".join(f"{y}: {n} months" for y, n in dropped.items()) + ")")
