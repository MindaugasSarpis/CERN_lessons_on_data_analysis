# %% [markdown]
# # Desk air monitor (ESP32) and what its data shows
#
# **Denis Goldobin**, semester project, autumn 2026. Code and data: [`Denis_Goldobin/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: his own logs from the desk monitor he built (an ESP32-S3 board with an SCD30 CO₂, temperature and humidity sensor and a BH1750 light sensor), one weekend in November 2026: 7 603 readings in `data/weekend.csv`, the 8 airings the board detected in `data/airings_weekend.csv`, and the brightness settings his PC program saved in `tools/brightness_points.json`. The data is committed in his folder; no licence is stated.
#
# The cells below run his three analysis parts, `analysis/part1_data_quality.py`, `part2_room_air.py` and `part3_device_features.py` (the steps of his `run_all.py`, without the PDF report). Change the settings in the next cell, then **Run → Run All Cells**.

# %%
# Settings
OPEN_FIT_MIN = 10     # minutes after an airing starts used for the exponential fit of the air exchange rate (his choice: 10)
SCAN_DROP_PPM = 60    # the CO2 drop within about 3 min that his independent scan counts as an airing (his choice: 60)

# %%
import sys
import numpy, pandas, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, show

root = workdir("Denis_Goldobin")          # a fresh copy of his folder
sys.path.insert(0, str(root / "analysis"))
import common                             # his loading, cleaning and plot style
import part1_data_quality, part2_room_air, part3_device_features
part2_room_air.OPEN_FIT_MIN = OPEN_FIT_MIN
part3_device_features.SCAN_DROP_PPM = SCAN_DROP_PPM
figures = root / "results"

# %%
part1_data_quality.main()     # sampling, gaps, noise, light -> results/part1_*.csv

# %%
part2_room_air.main()         # stale air and airing -> results/part2_*.csv + figures
show(figures / "fig1_weekend.png", figures / "fig2_airings.png")

# %%
part3_device_features.main()  # airing detection, brightness curve -> results/part3_*.csv + figure
show(figures / "fig3_brightness.png")
