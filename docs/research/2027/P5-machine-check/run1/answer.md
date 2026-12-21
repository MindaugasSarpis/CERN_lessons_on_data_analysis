I made no changes to /tmp/mc05/run1/co2-2024. The data has nothing to clean, and the README is already correct.

- **Data:** `data/raw/co2_2024.csv` has 12 rows, one per month from 2024-01 to 2024-12, consecutive, with no duplicates, missing values or stray whitespace. Line endings are clean (LF). The values run from 422.03 to 426.91 ppm, a plausible seasonal cycle. The decimal comma is a documented format choice that the script handles, not an error.
- **Mean:** `scripts/mean_co2.py` prints `12 424.6`. I checked it by hand: 424.604, which rounds to 424.60. That matches the README's "424.60 ppm (12 months)".
- **Raw file:** it sits in `data/raw/`, so I treated it as the original and left it alone. The git history shows the raw table was removed and then reverted, which is another reason not to touch it. If the user wants a cleaned copy (dot decimal, ISO-style table), I would write it to `data/clean/` with a script, then update the README and script. I did not want to guess at that.

I asked the user what they meant by "clean" in case it is something specific.
