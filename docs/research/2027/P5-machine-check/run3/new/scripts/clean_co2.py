"""Clean data/raw/co2_2024.csv into data/clean/co2_2024.csv.

The raw file separates fields with ';' and writes decimals with ','.
The clean file is a plain CSV: ',' separator, '.' decimal point.
The raw file is left as it is.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "co2_2024.csv"
CLEAN = ROOT / "data" / "clean" / "co2_2024.csv"

rows = []
with RAW.open(encoding="ascii") as f:
    header = f.readline().strip().split(";")
    assert header == ["month", "co2_ppm"], header
    for line_no, line in enumerate(f, start=2):
        line = line.strip()
        if not line:
            continue
        month, value = line.split(";")
        value = float(value.replace(",", "."))
        assert 350 <= value <= 500, (line_no, value)  # plausible ppm range
        rows.append((month, value))

months = [m for m, _ in rows]
assert len(rows) == 12, len(rows)
assert months == [f"2024-{i:02d}" for i in range(1, 13)], months

CLEAN.parent.mkdir(parents=True, exist_ok=True)
with CLEAN.open("w", encoding="ascii", newline="\n") as f:
    f.write("month,co2_ppm\n")
    for month, value in rows:
        f.write(f"{month},{value:.2f}\n")

print(f"wrote {len(rows)} rows to {CLEAN.relative_to(ROOT)}")
