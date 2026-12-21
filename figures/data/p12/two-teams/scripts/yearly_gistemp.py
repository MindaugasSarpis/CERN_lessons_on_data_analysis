"""GISTEMP: one mean per year (the column J-D); a year marked *** is dropped."""
import csv

with open("data/raw/gistemp.csv", encoding="utf-8") as f:
    lines = f.read().splitlines()
rows = list(csv.DictReader(lines[1:]))  # line 1 is a title

kept, dropped = [], []
for row in rows:
    if row["J-D"] == "***":
        dropped.append(row["Year"])
    else:
        kept.append((row["Year"], row["J-D"]))

with open("results/gistemp.csv", "w", encoding="utf-8", newline="\n") as f:
    f.write("year,anomaly\n")
    for year, value in kept:
        f.write(f"{year},{float(value)}\n")

why = f" ({', '.join(dropped)}: ***)" if dropped else ""
print(f"{len(rows)} rows read, {len(kept)} years kept, {len(dropped)} dropped{why}")
