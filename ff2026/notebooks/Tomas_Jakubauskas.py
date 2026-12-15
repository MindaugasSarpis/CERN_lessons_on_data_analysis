# %% [markdown]
# # Solar System Impact Atlas
#
# **Tomas Jakubauskas**, semester project, autumn 2026. Code: [`Tomas_Jakubauskas/`]({{folder_url}}) at commit `{{commit}}`, the notebook `notebooks/Solar_System_Impact_Atlas.ipynb`.
#
# Data, fetched by his code from their public addresses: crater catalogues on Hugging Face by juliensimon (Robbins Moon and Mars, Herrick Mercury, Dawn Ceres; CC BY 4.0), the Earth impact crater inventory ([cjwinchester/earth-impact-data](https://github.com/cjwinchester/earth-impact-data), from the PASSC Earth Impact Database), Venus craters from LPI or USGS, NASA meteorite landings. About 16 MB in all.
#
# The cells below run the cells of Tomas's own notebook: his definitions, then his dashboard. Set the body and the diameter range in the next cell, then **Run → Run All Cells**; the dashboard's own controls work too. A source the browser may not read (a server without CORS) is reported in his "Data" tab and left out.

# %%
# Settings: the dashboard's starting values
BODY = "Mars"           # Mercury, Venus, Earth, Moon, Mars or Ceres
MIN_D_KM = 1.0          # smallest crater diameter (km)
MAX_D_KM = 3500.0       # largest crater diameter (km)
GLOBE_POINTS = 10000    # craters drawn on the globe (0 = all; slow in a browser)

# %%
%pip install -q plotly ipywidgets nbformat
import numpy, pandas, scipy, pyarrow, PIL, requests, pyodide_http   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, notebook_cells, hf_shim, enable_requests

enable_requests()                    # his code uses `requests` and pandas' URL reading
import plotly.io as pio
# his charts ask for the renderer "notebook_connected" (HTML + a script, which JupyterLite
# does not run); here that name draws through JupyterLab's own Plotly renderer
pio.renderers["notebook_connected"] = pio.renderers["jupyterlab"]
hf_shim()                            # his `hf_hub_download` and `list_repo_files`
root = workdir("Tomas_Jakubauskas")  # a fresh copy of his folder; his cache goes in it
cells = notebook_cells(root / "notebooks" / "Solar_System_Impact_Atlas.ipynb")
print(len(cells), "code cells in his notebook")

# %%
# His imports, then his planetary data, loaders, statistics and chart style
for src in cells[1:4]:
    exec(src)

# %%
# His dashboard: the controls, then the analysis (it loads every catalogue first)
exec(cells[4])
body_widget.value, minimum.value, maximum.value, points.value = BODY, MIN_D_KM, MAX_D_KM, GLOBE_POINTS
exec(cells[5])
