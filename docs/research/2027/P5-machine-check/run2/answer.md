I added a cleaned copy of the data and updated the README. The raw table was already clean, so the only change is the file format. Nothing is committed.

**What I found:** `data/raw/co2_2024.csv` has 12 rows, one per month from 2024-01 to 2024-12. There are no gaps, duplicates or non-numeric values. It uses `;` separators and a decimal comma (`422,80`), and that is all there was to clean.

**What I did:**
- **New `scripts/clean_co2.py`:** it reads the raw file and writes `data/clean/co2_2024.csv`, with comma separators and a decimal point (`2024-01,422.8`). It stops with an error if a month is duplicated or missing, or if a value isn't a number.
- **Raw file kept:** I left `data/raw/co2_2024.csv` untouched. The history shows it was removed once and then reverted, and `mean_co2.py` reads it.
- **README:** it now lists the clean file and the cleaning script. A new "Cleaning" section says the raw data was already complete and that only the format changed. The mean of 424.60 ppm is unchanged, and `mean_co2.py` still prints it.

The one visible side effect is that the clean file shows `422.8` where the raw file has `422,80`, because the trailing zero is dropped.

Changes are in `README.md`, `scripts/clean_co2.py` and `data/clean/co2_2024.csv`.
