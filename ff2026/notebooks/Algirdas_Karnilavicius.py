# %% [markdown]
# # When are road crashes in France most likely and most deadly?
#
# **Algirdas Karnilavičius**, semester project, autumn 2026. Code: [`Algirdas_Karnilavicius/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: the French national road accident database (BAAC), Ministère de l'Intérieur, published on [data.gouv.fr](https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025) under the Licence Ouverte 2.0. His project does not store the data; his `src/download.py` fetches it from data.gouv.fr, here as on his computer.
#
# The cells below run his own steps in order: download, clean, timing, deadliness, trend. Pick the years in the next cell (any of 2019–2025; each year is about 28 MB to download), then **Run → Run All Cells**. The trend fit needs at least three years.

# %%
# Settings
YEARS = [2023, 2024, 2025]
EXAMPLE_YEAR = 2023     # the year drawn day by day in crashes_per_day.png (one of YEARS)

# %%
import sys
import numpy, pandas, scipy, matplotlib.pyplot, requests, pyodide_http   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, enable_requests, show

enable_requests()                          # his download.py uses `requests`
root = workdir("Algirdas_Karnilavicius")   # a fresh copy of his folder
sys.path.insert(0, str(root / "src"))
import config                              # his settings; every step reads them from here
config.YEARS, config.EXAMPLE_YEAR = YEARS, EXAMPLE_YEAR
figures = config.FIGURES_DIR

# %%
import download      # data files -> data/raw

# %%
import clean_data    # one tidy table -> data/processed/crashes.csv

# %%
import timing        # when crashes happen -> results/numbers.txt + figures
show(figures / "crashes_per_hour.png", figures / "crashes_per_weekday.png", figures / "crashes_per_day.png")

# %%
import deadliness    # when crashes are deadly -> results/deadliness.txt + figures
show(figures / "fatal_share_lighting.png", figures / "fatal_share_surface.png")

# %%
import trend         # crashes per year -> results/trend.txt + figure
show(figures / "crashes_per_year.png")
