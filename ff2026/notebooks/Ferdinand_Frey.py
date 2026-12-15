# %% [markdown]
# # Same train, different price
#
# **Ferdinand Frey**, semester project, autumn 2026. Code and data: [`Ferdinand_Frey/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: the snapshot in his folder, `daten/preise.csv`: 42 463 prices from 10 737 searches of 99 routes on 17 booking websites, 13 October – 1 November 2026, collected by his Selenium scripts from the sellers' public search pages (2nd class, one adult, no rail card), with ECB euro reference rates in `daten/kurse.csv`. The full, updated dataset is on Zenodo ([10.5281/zenodo.23669337](https://doi.org/10.5281/zenodo.23669337)) under CC BY 4.0. The scrapers themselves need Chrome and are not run here.
#
# The cells below run the four steps of his `rebuild.py`, in order: `skripte/auswertung.py` matches the same train across sellers, `kennzahlen.py` computes the key figures, `grafik_reddit.py` and `grafik_interrail.py` draw the two figures. The next cell sets two of his matching rules; change them, then **Run → Run All Cells**.

# %%
# Settings: his matching rules in skripte/auswertung.py
MAX_DEP_DIFF, MAX_ARR_DIFF = 15, 20   # minutes departure / arrival may differ when two offers share a train number
SUSPICIOUS = 3.0                      # most expensive ÷ cheapest from which a train is flagged and left out of the figures

# %%
import re
import matplotlib.pyplot, certifi   # Pyodide loads these when the cell runs
import logging
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)   # his figures ask for Segoe UI, a Windows font
from IPython.display import Markdown, display
from ff2026_helper import workdir, run, fresh_import, show

root = workdir("Ferdinand_Frey")   # a fresh copy of his folder
fresh_import("pfade", "kurse")      # his shared modules, read again from this copy
script = root / "skripte" / "auswertung.py"
text = script.read_text(encoding="utf-8")
text, n1 = re.subn(r"^MAX_DEP_DIFF, MAX_ARR_DIFF = .*$", f"MAX_DEP_DIFF, MAX_ARR_DIFF = {MAX_DEP_DIFF}, {MAX_ARR_DIFF}", text, count=1, flags=re.M)
text, n2 = re.subn(r"^SUSPICIOUS = .*$", f"SUSPICIOUS = {SUSPICIOUS}", text, count=1, flags=re.M)
assert n1 == n2 == 1, "the settings lines were not found"
script.write_text(text, encoding="utf-8")

# %%
# Step 1: daten/preise.csv -> daten/vergleich.csv, daten/billigste_fahrt.csv (it prints every matched train; the summary is at the end)
import contextlib, io
log = io.StringIO()
with contextlib.redirect_stdout(log):
    run("skripte/auswertung.py")
out = log.getvalue()
i = out.find(" Verbindungen mit Preis bei mindestens zwei")
print(out[out.rfind("\n", 0, i) + 1:] if i > -1 else out[-3000:])

# %%
# Step 2: the key figures -> grafiken/kennzahlen.md
run("skripte/kennzahlen.py")
display(Markdown((root / "grafiken" / "kennzahlen.md").read_text(encoding="utf-8")))

# %%
# Steps 3 and 4: the two figures
matplotlib.pyplot.close("all")
run("skripte/grafik_reddit.py")
run("skripte/grafik_interrail.py")
matplotlib.pyplot.close("all")
show(root / "grafiken" / "gleicher_zug_anderer_preis.png", root / "grafiken" / "interrail_wo_buchen.png")
