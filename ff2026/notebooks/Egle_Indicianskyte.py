# %% [markdown]
# # Most Challenging Sightseeing Walks in Vilnius
#
# **Eglė Indičianskytė**, semester project, autumn 2026. Code and data: [`Egle_Indicianskyte/`]({{folder_url}}) at commit `{{commit}}`, the notebook `notebooks/analysis.ipynb`.
#
# Data: ten walking routes between sights in Vilnius that she drew with her own route tool (`src/freehand.py`, a Streamlit app on an OpenStreetMap map) and exported as GeoJSON files to `data/`: the route, its length and an elevation profile of up to about 60 points from the Open-Meteo Elevation API (fallback OpenTopoData SRTM 30 m). The routes are committed in her folder; no licence is stated.
#
# The cells below run the cells of her notebook in order: load, clean, climb and descent, challenge score (0–100, relative to the easiest and hardest route in the set), ranking, figures, route types, and the check of the ranking under other weightings. Change the settings in the next cell, then **Run → Run All Cells**. The score is relative, so leaving routes out changes the scores of the others.

# %%
# Settings
DESCENT_WEIGHT_WALK = 0.3    # how much one metre of descent counts against one metre of climb (her choice: 0.3)
LEAVE_OUT = []               # route files to leave out, e.g. ["vingis_park_loop", "old_town_spine"]
# the ten files: gediminas_hill, grand_old_town_loop, hill_to_hill, neris_embankment, old_town_spine,
# sakuros_tauras_gediminas, three_crosses, university_and_churches, vilnia_river_path, vingis_park_loop

# %%
import numpy, pandas, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, notebook_cells

root = workdir("Egle_Indicianskyte")       # a fresh copy of her folder
for name in LEAVE_OUT:
    (root / "data" / f"{name}.geojson").unlink()
cells = notebook_cells(root / "notebooks" / "analysis.ipynb")
print(len(cells), "code cells in her notebook")

# %%
# Her settings and chart style; the descent weight from the settings above
exec(cells[0])
DESCENT_WEIGHT["walk"] = DESCENT_WEIGHT_WALK
# Load the routes, clean, measure climb and descent, compute the challenge score
for src in cells[1:5]:
    exec(src)
print(f"{len(routes)} routes loaded from data/")

# %%
# Ranking, descriptive statistics, Spearman correlations with the score
exec(cells[5])

# %%
# Figures: score breakdown, elevation profiles of the top 3, length against climb
for src in cells[6:9]:
    exec(src)

# %%
# Route types, then the ranking under six weightings
exec(cells[9])
display(by_cat)
exec(cells[10])
