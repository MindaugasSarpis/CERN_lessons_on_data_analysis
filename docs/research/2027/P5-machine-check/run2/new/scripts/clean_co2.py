"""Read data/raw/co2_2024.csv (semicolon, decimal comma) and write
data/clean/co2_2024.csv (comma, decimal point). The raw file is not changed.
Stops with an error on a bad month, a duplicate month, or a non-number."""
import csv

rows = []
with open("data/raw/co2_2024.csv", newline="") as f:
    for month, value in list(csv.reader(f, delimiter=";"))[1:]:
        rows.append((month.strip(), float(value.strip().replace(",", "."))))

months = [m for m, _ in rows]
assert len(set(months)) == len(months), "duplicate month"
assert months == [f"2024-{i:02d}" for i in range(1, 13)], "months are not 2024-01..2024-12"

with open("data/clean/co2_2024.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["month", "co2_ppm"])
    w.writerows(rows)
print(len(rows), "rows written")
