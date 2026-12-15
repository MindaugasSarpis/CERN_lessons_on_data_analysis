# %% [markdown]
# # Leader fates in Archigos
#
# **Adomas Ramanauskas**, semester project, autumn 2026. Code and data: [`Adomas_Ramanauskas/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: Archigos 4.1, a database of political leaders 1875–2015, one row per leader term (Goemans, Gleditsch & Chiozza 2009, *Journal of Peace Research* 46(2), 269–283), from [ksgleditsch.com/archigos.html](http://ksgleditsch.com/archigos.html), downloaded on 11 November 2026 and committed in his folder as `data/raw/Archigos_4.1.txt`. He found no licence statement for it.
#
# The cells below run his four scripts in order: the raw text to CSV, cleaning (a continent from the country code, irregular entry and exit flags, decades), the shares of irregular entries and exits by continent and decade in 1900–1999 with their standard errors, and the same with the Middle East apart from Asia and Russia in Asia. His project writes tables only; the last cell draws one of them. Change the setting in the next cell, then **Run → Run All Cells**.

# %%
# Settings
# his definitions count entry by "Foreign Imposition" and exit "Foreign" (removal by another state)
# as irregular; False counts only those coded "Irregular"
FOREIGN_COUNTS = True

# %%
import numpy, pandas as pd, matplotlib.pyplot as plt   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, run

root = workdir("Adomas_Ramanauskas")       # a fresh copy of his folder
results = root / "results"

# %%
run("scripts/1_txt_to_csv.py")   # data/raw/Archigos_4.1.txt -> data/processed/Archigos_4.1.csv
run("scripts/2_clean_data.py")   # -> data/processed/Archigos_4.1_clean.csv

if not FOREIGN_COUNTS:           # the setting: change the two flags in his cleaned table
    clean = root / "data" / "processed" / "Archigos_4.1_clean.csv"
    df = pd.read_csv(clean)
    df["irregular_entry"] = (df["entry"] == "Irregular").astype(float).mask(df["entry"] == "Unknown")
    df["irregular_exit"] = (df["exit"] == "Irregular").astype(float).mask(df["exit"].isin(["Unknown", "Still in Office"]))
    df.to_csv(clean, index=False, encoding="utf-8")
    print("Foreign imposition and foreign removal no longer count as irregular")

# %%
run("scripts/3_analyze.py")      # -> results/by_continent.csv, results/by_decade.csv

# %%
run("scripts/4_sensitivity_analysis.py")   # -> results/by_continent_sensitivity.csv, by_decade_sensitivity.csv

# %%
# His table by continent, 1900–1999: shares of irregular entries and exits with their standard errors
cont = pd.read_csv(results / "by_continent.csv")
cont[["continent", "n_entry", "share_entry", "se_entry", "n_exit", "share_exit", "se_exit"]].round(3)

# %%
# His table by continent and decade (results/by_decade.csv), drawn here: share ± standard error
dec = pd.read_csv(results / "by_decade.csv")
conts = list(dec["continent"].dropna().unique())
fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=True, sharey=True)
for ax, c in zip(axes.flat, conts):
    d = dec[dec["continent"] == c]
    ax.errorbar(d["decade"] - 1, d["share_entry"], d["se_entry"], fmt="o", ms=4, color="#257de0", label="entry")
    ax.errorbar(d["decade"] + 1, d["share_exit"], d["se_exit"], fmt="s", ms=4, color="#f47230", label="exit")
    ax.set_title(c, loc="left")
    ax.set_ylim(-0.05, 1.05)
    ax.grid(axis="y", color="#e6e6e6")
    ax.spines[["top", "right"]].set_visible(False)
axes[0, 0].legend(frameon=False)
for ax in axes[1]:
    ax.set_xlabel("decade")
for ax in axes[:, 0]:
    ax.set_ylabel("share irregular")
fig.suptitle("Irregular entries and exits of leaders by continent and decade, 1900–1999 (Archigos 4.1)")
fig.tight_layout()
plt.show()
