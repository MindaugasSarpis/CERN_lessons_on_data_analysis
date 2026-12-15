# %% [markdown]
# # Does my training show up in my body?
#
# **Povilas Slizius**, semester project, autumn 2026. Code and data: [`Povilas_Slizius/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: his own Oura Ring data, 29 November 2025 to 5 December 2026, in the three reduced tables he committed in `data/oura/` (one row per night: sleep times and length, HRV, lowest and average heart rate, breathing rate, skin temperature; the start times of his swims; Rest Mode periods), his 13 swim meets (`data/raw/meets.csv`) and his training week (`config.json`). The raw Oura export is not in the repository.
#
# The cells below run his five steps in the order of `scripts/rebuild.sh`: clean, analyse (night after training, morning practices, illness), model (predicting tonight's HRV), plots, report. Change the two settings in the next cell, then **Run → Run All Cells**.

# %%
# Settings (his defaults: 0.5 and "week")
ILLNESS_TEMP_C = 0.5     # a night is "probably ill" at this many °C above his normal skin temperature, 2+ nights in a row
BOOTSTRAP_UNIT = "week"  # "week": resample whole weeks (his method); "night": single nights, for comparison

# %%
import json
import numpy, pandas, matplotlib.pyplot   # Pyodide loads these when the cell runs
from IPython.display import Markdown, display
from ff2026_helper import workdir, run, show

root = workdir("Povilas_Slizius")   # a fresh copy of his folder
config = json.loads((root / "config.json").read_text())   # his settings; every step reads them
config["illness"]["temp_threshold_c"] = ILLNESS_TEMP_C
config["analysis"]["bootstrap_unit"] = BOOTSTRAP_UNIT
(root / "config.json").write_text(json.dumps(config, indent=2))
figures = root / "results" / "figures"

# %%
run("scripts/clean.py")     # data/oura/ -> data/processed/nights.csv, days.csv

# %%
run("scripts/analyse.py")   # -> results/numbers.md, results/tables/

# %%
run("scripts/model.py")     # -> results/numbers_model.md

# %%
run("scripts/plots.py")     # -> results/figures/fig01 ... fig10
show(figures / "fig03_weekend_slopes.png", figures / "fig04_sleep_diary.png",
     figures / "fig08_illness_fingerprint.png", figures / "fig10_what_moves_hrv.png")

# %%
run("scripts/report.py")    # -> results/report.md, his one-page report
display(Markdown((root / "results" / "report.md").read_text()))
