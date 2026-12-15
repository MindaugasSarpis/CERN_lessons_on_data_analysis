# %% [markdown]
# # Numerical and Experimental Investigation of Airbus A321 Fuel Efficiency
#
# **Ignas Tumas Derzanauskas**, semester project, autumn 2026. Code and data: [`Ignas_Derzanauskas/`]({{folder_url}}) at commit `{{commit}}`, the notebook `Scripts/A321_Analysis.ipynb`.
#
# Data: his own test flight in the X-Plane 11 simulator (ToLiss A321, 3 h 02 min, 2 December 2026): indicated and true airspeed, Mach number, ground speed, aircraft mass and the two engines' fuel flow at 200–330 kt IAS in 10 kt steps, at 10 000, 20 000 and 30 000 ft; 42 readings, 2 of them overspeed and left out. The readings are typed into his notebook.
#
# The cell below runs his notebook unchanged except for the two drag-polar coefficients in the next cell: the zero-lift drag coefficient C<sub>D0</sub> and the induced drag factor k (his values are from OpenAP's A321 model). They set the analytical and Brent optimal speeds; the measured optima do not depend on them. Change them, then **Run → Run All Cells**.

# %%
# Settings: his drag polar, C_D = CD0 + k · C_L²
CD0 = 0.020     # zero-lift drag coefficient
K = 0.041       # induced drag factor

# %%
import re
import numpy, pandas, scipy, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, notebook_cells

root = workdir("Ignas_Derzanauskas")   # a fresh copy of his folder
cells = notebook_cells(root / "Scripts" / "A321_Analysis.ipynb")
src = cells[0]                         # his whole analysis is one cell
src, n1 = re.subn(r"^CD0 = 0\.020 ", f"CD0 = {CD0!r} ", src, count=1, flags=re.M)
src, n2 = re.subn(r"^k = 0\.041 ", f"k = {K!r} ", src, count=1, flags=re.M)
assert n1 == n2 == 1, "the drag-polar lines were not found"
print(len(src.splitlines()), "lines in his analysis cell")

# %%
# His analysis: tables, then 36 figures, then the comparison of measured, analytical and Brent optima
exec(src)
