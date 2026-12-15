# %% [markdown]
# # Chlamydia notification rates and healthcare expenditure across EU/EEA countries
#
# **Pauli Ahmetzeki**, semester project, autumn 2026. Code and data: [`Pauli_Ahmetzeki/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data, committed in `data/raw/` as snapshots of 4 December 2026: chlamydia notification rates per 100 000 population from Table 1 of the ECDC *Chlamydia, Annual Epidemiological Report for 2024* (transcribed by hand), and from Eurostat healthcare expenditure as % of GDP and per inhabitant (tps00207) and GDP per inhabitant (nama_10_pc). Reuse: ECDC and Eurostat allow it with the source acknowledged.
#
# The cells below run his eight analysis scripts in the order of `rebuild.sh`: coverage check, ECDC validation, cleaning and merging, descriptive statistics, figures, Spearman and Pearson correlations with bootstrap intervals and sensitivity analyses, statistical figures, permutation tests. Pick the year and the countries left out in the sensitivity analysis in the next cell, then **Run → Run All Cells**. His checksum step and his separate 2024 comparison script (it starts new Python processes, which a browser cannot) are not run.

# %%
# Settings
YEAR = 2023                         # 2023 (his main year, 23 countries) or 2024 (22 countries)
OUTCOME_OUTLIERS = ["DK", "IS"]     # countries left out in the sensitivity analysis on the outcome (his choice: DK, IS)

# %%
import json
import numpy, pandas, scipy, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, run, show

root = workdir("Pauli_Ahmetzeki")   # a fresh copy of his folder
config = json.loads((root / "config.json").read_text())   # his settings; every script reads them
config["analysis_year"] = YEAR
config["sensitivity_analysis"]["outcome_outlier_countries"] = OUTCOME_OUTLIERS
(root / "config.json").write_text(json.dumps(config, indent=4))
figures = root / "results" / "figures"

# %%
run("scripts/check_coverage.py")
run("scripts/validate_ecdc.py")
run("scripts/clean_data.py")

# %%
run("scripts/descriptive_statistics.py")
run("scripts/create_visualisations.py")
show(figures / "03_chlamydia_country_ranking.png")

# %%
run("scripts/correlation_analysis.py")

# %%
run("scripts/create_statistical_visualisations.py")
show(figures / "06_primary_scatterplot.png", figures / "08_correlation_forest_plot.png")

# %%
run("scripts/permutation_analysis.py")
