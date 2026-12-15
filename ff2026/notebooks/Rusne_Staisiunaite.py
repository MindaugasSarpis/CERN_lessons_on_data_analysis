# %% [markdown]
# # Exploring the Fermi Paradox with Python
#
# **Rusne Staisiunaite**, semester project, autumn 2026. Code and data: [`Rusne_Staisiunaite/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: the NASA Exoplanet Archive's Planetary Systems table ([doi:10.26133/NEA12](https://doi.org/10.26133/NEA12)), one row per planet (`default_flag = 1`), 10 columns, retrieved on 22 November 2026 and committed as `data/planetary_systems.csv` (6 473 planets). The archive's data are free to use with the archive acknowledged.
#
# The cells below run her two programs, `src/script.py` (the habitability filter: habitable zone, rocky size and mass, orbit eccentricity below 0.2; host-star types; radio travel time) and `src/plots.py` (her four figures). In the next cell you can keep only planets up to a distance from Earth, then **Run → Run All Cells**.

# %%
# Settings
MAX_DISTANCE_LY = None   # keep only planets up to this many light years away (None: all 6 473, her analysis)
# With a limit set, planets without a distance in the table are left out too (TRAPPIST-1 among them).
# Below about 140 ly no candidate is left, and her report stops after the filter counts.

# %%
import sys
import numpy, pandas as pd, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, fresh_import, show

root = workdir("Rusne_Staisiunaite")   # a fresh copy of her folder
sys.path.insert(0, str(root))           # she runs `python -m src.script` from her folder
fresh_import("src", "src.analysis", "src.script", "src.plots")
data = root / "data" / "planetary_systems.csv"
df = pd.read_csv(data)
if MAX_DISTANCE_LY is not None:
    df = df[df["sy_dist"] * 3.26156 <= MAX_DISTANCE_LY]   # sy_dist is in parsecs
    df.to_csv(data, index=False)
print(f"{len(df)} planets in the table")

# %%
import src.script
try:
    src.script.main()
except ZeroDivisionError:
    print("No candidate is left at this distance; the rest of her report divides by their number.")

# %%
import src.plots
src.plots.main()   # saves her four figures in results/
results = root / "results"
show(results / "planet_habitability_filter.png", results / "exoplanet_distribution.png",
     results / "orbit_shapes.png", results / "radio_travel_time.png")
