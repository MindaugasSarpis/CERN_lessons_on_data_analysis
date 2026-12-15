# %% [markdown]
# # When are road crashes in France most likely and most deadly?
#
# **Algirdas Karnilavičius**, semester project, autumn 2026. Code: [`Algirdas_Karnilavicius/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: the French national road accident database (BAAC), Ministère de l'Intérieur, published on [data.gouv.fr](https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025) under the Licence Ouverte 2.0. His project does not store the data; his `src/download.py` fetches it from data.gouv.fr, here as on his computer.
#
# The cells below run his own steps in order: download, clean, timing, deadliness, trend. One year runs by default. Add years in the next cell (any of 2019–2025), then **Run → Run All Cells**: **each year is about 28 MB to download**, so three years are about 84 MB, too much for a phone on mobile data. His trend fit (crashes per year) needs at least three years; with fewer it is skipped. One year alone gives some of his fits few points: 2019, 2022, 2024 and 2025 alone run to the end, 2023 alone does not (its October Tuesday–Thursday histogram fit does not converge).

# %%
# Settings
YEARS = [2024]          # e.g. [2019, 2020, 2021, 2022, 2023, 2024, 2025]: about 28 MB per year to download
EXAMPLE_YEAR = 2024     # the year drawn day by day in crashes_per_day.png (one of YEARS)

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
if len(YEARS) >= 3:
    import trend     # crashes per year -> results/trend.txt + figure
    show(figures / "crashes_per_year.png")
else:
    print(f"Trend skipped: a straight line through crashes per year needs at least 3 years, YEARS has {len(YEARS)}.")
