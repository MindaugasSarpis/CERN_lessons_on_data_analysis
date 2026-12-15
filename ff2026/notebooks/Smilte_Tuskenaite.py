# %% [markdown]
# # Do smaller animals see "faster"?
#
# **Smiltė Tuskėnaitė**, semester project, autumn 2026. Code and data: [`Smilte_Tuskenaite/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: flicker fusion frequency (CFF) and body mass of 34 vertebrates, from Table 1 of Healy, McNally, Ruxton, Cooper & Jackson (2013), *Animal Behaviour* 86(4), 685–696, with each value's original source in the table.
#
# The cells below run Smiltė's own scripts, `scripts/analyse_cff.py` (a straight line of CFF against log₁₀ of body mass, per light level) and `scripts/plot_cff_vs_mass.py`, on her committed table. Change the settings in the next cell, then **Run → Run All Cells**.

# %%
# Settings
MIN_MASS_G = 0      # leave out species lighter than this many grams (0 keeps all 34)
METHOD = "all"      # "all", "electroretinogram" or "behavioural": how CFF was measured
# Homo sapiens always stays: the plot labels it.

# %%
import numpy, pandas as pd, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, run

root = workdir("Smilte_Tuskenaite")        # a fresh copy of her folder
raw = root / "data" / "raw" / "flicker_fusion_raw.csv"
df = pd.read_csv(raw)
keep = df["body_mass_g"] >= MIN_MASS_G
if METHOD != "all":
    keep &= df["measurement_type"] == METHOD
keep |= df["latin_name"] == "Homo sapiens"
df[keep].to_csv(raw, index=False)
print(f"{keep.sum()} of {len(df)} species kept")

# %%
run("scripts/analyse_cff.py")

# %%
run("scripts/plot_cff_vs_mass.py")
