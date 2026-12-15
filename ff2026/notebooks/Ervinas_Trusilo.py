# %% [markdown]
# # Zero, Protein, Light: do food labels keep their promise?
#
# **Ervinas Trusilo**, semester project, autumn 2026. Code and data: [`Ervinas_Trusilo/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: [Open Food Facts](https://world.openfoodfacts.org), a database of food products filled in by volunteers, under the Open Database License (ODbL 1.0). His `scripts/download.py` saved the answers of the Open Food Facts search on 7 December 2026 (sodas, yogurts, breakfast cereals, cereal bars and protein bars, at most 1000 products per query) in `data/raw/`; that committed snapshot is what runs here, so the download step is not repeated.
#
# The cells below run his two other steps unchanged: `scripts/clean.py` (duplicates and impossible values out, the claim read from the product name with the rules in `config.json`) and `scripts/analyze.py` (medians, 95 % bootstrap intervals, Mann-Whitney U tests, the figures). Change the settings in the next cell, then **Run → Run All Cells**.

# %%
# Settings
# the rule that marks a product name as a "zero" claim (a regular expression, as in his config.json)
ZERO_RULE = r"\bz[eé]ro\b|sugar[ -]?free|no added sugar|sans sucre|ohne zucker|zuckerfrei|\bdiet\b|\b0 ?% ?(?:sugar|sucre|zucker)"
FREE_LIMIT = 0.5      # g per 100 g: the EU limit for a "sugar-free" or "fat-free" claim (Regulation (EC) No 1924/2006)

# %%
import json, sys
import numpy, pandas, scipy, matplotlib.pyplot   # Pyodide loads these when the cell runs
from ff2026_helper import workdir, run, show

root = workdir("Ervinas_Trusilo")          # a fresh copy of his folder
config = json.loads((root / "config.json").read_text(encoding="utf-8"))
config["claims"]["zero"] = ZERO_RULE
(root / "config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")
figures = root / "results"

# %%
run("scripts/clean.py")       # data/raw/ -> data/processed/products.csv, cleaning_log.json

# %%
sys.path.insert(0, str(root / "scripts"))
import analyze                # data/processed/ -> results/ (tables and figures)
analyze.FREE_LIMIT = FREE_LIMIT
analyze.main()

# %%
show(figures / "fig1_zero_sodas.png", figures / "fig2_sweeteners.png",
     figures / "fig3_protein.png", figures / "fig4_light_zero_yogurts.png")
