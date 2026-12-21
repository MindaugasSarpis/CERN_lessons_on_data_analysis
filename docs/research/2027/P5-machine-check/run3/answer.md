Cleaned the CO2 data and updated the README. Nothing is committed yet.

What I found: the raw file data/raw/co2_2024.csv is already complete and well-formed (12 months, 2024-01 to 2024-12, no gaps, no duplicates, LF endings, no BOM). The only problem is format: it uses ';' as the separator and ',' as the decimal mark, which most tools do not read as numbers. The raw file is unchanged.

Changes:
- New scripts/clean_co2.py: reads the raw file and writes data/clean/co2_2024.csv as a plain CSV (month,co2_ppm, decimal point, two decimals). It asserts 12 rows, months 2024-01 to 2024-12 in order, and values in 350 to 500 ppm.
- New data/clean/co2_2024.csv: the generated output.
- scripts/mean_co2.py: now reads the clean file and prints the count and the mean with two decimals (it printed 424.6 before, now 424.60). The mean is unchanged.
- README.md: lists the raw and clean files and both scripts, shows how to run them, and keeps the result line. I checked that the result matches the data: 424.60 ppm over 12 months.

Verified: python scripts/clean_co2.py ran cleanly, and python scripts/mean_co2.py printed "12 424.60".

Open decision: I did not commit, since you did not ask for a commit. The new files are data/clean/ and scripts/clean_co2.py; scripts/mean_co2.py and README.md are modified. Let me know if you want a commit, and with what message.
