# %% [markdown]
# # Analysis of qPCR data
#
# **Morta Beniulyte**, semester project, autumn 2026. Code and data: [`Morta_Beniulyte/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: her own qPCR runs (StepOnePlus, SYBR Green), committed in `data/raw/`: three biological replicates (four CSV files) of cells treated with nirogacestat ("Nirogacestatas") and of control cells ("K"), 10 genes and the reference gene TBP. `paths_file.json` lists the files, `names.json` the samples and genes.
#
# The cells below run her `scripts/main.py` as `rebuild.sh` does, answering "y" to its three questions: quality checks (negative controls, technical and biological replicates), ΔΔCt, fold change per gene, the dot plot. Change the two thresholds in the next cell, then **Run → Run All Cells**. A gene whose biological replicates differ by more than the threshold is left out of the fold-change table and the plot.

# %%
# Settings (her defaults: 0.5 and 0.6)
TECHNICAL_SD_MAX = 0.5    # Ct standard deviation allowed between technical replicates (above it: flagged in the log)
BIOLOGICAL_SD_MAX = 0.6   # ΔΔCt standard deviation allowed between biological replicates (above it: the gene is left out)

# %%
import sys, builtins
import matplotlib.pyplot as plt   # Pyodide loads matplotlib when the cell runs
from IPython.display import Markdown, display
from ff2026_helper import workdir, run, fresh_import, show

root = workdir("Morta_Beniulyte")          # a fresh copy of her folder
sys.path.insert(0, str(root / "scripts"))
fresh_import("constant", "analysis_module")
from constant import CONFIG                # her settings; both scripts read them from here
CONFIG["TECHNICAL_THRESHOLD"] = str(TECHNICAL_SD_MAX)
CONFIG["BIOLOGICAL_THRESHOLD"] = str(BIOLOGICAL_SD_MAX)


def answer_yes(prompt=""):
    """Her script asks three questions with input(); the README says to answer y to all."""
    print(prompt.strip(), "y")
    return "y"

# %%
builtins.input = answer_yes   # set in this cell: the kernel resets input() for every cell it runs
sys.argv = ["scripts/main.py", "paths_file.json", "names.json"]   # as rebuild.sh calls it
run("scripts/main.py")
plt.close("all")             # her plot is saved as results/Experiment1_graph.png, shown below

# %%
display(Markdown((root / "data/processed/Experiment1_fc_values.md").read_text()))
show(root / "results/Experiment1_graph.png", width=560)
