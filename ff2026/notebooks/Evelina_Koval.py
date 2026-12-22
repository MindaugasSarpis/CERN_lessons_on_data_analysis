# %% [markdown]
# # Primate COX1 DNA sequence analysis
#
# **Evelina Koval**, semester project, autumn 2026. Code and data: [`Evelina_Koval/`]({{folder_url}}) at commit `{{commit}}`.
#
# Data: one sequence of the mitochondrial gene COX1 for each of eight primate species, from NCBI GenBank, committed as FASTA files in `data/raw/` (accessions in `data/species_metadata.csv`). Her alignment of the eight sequences, made on the MAFFT online server (a step a script cannot repeat), is committed as `results/alignments/aligned_sequences.fasta`.
#
# The cells below run her four scripts in the order of her README: `combine_sequences.py` (one FASTA file), `inspect_data.py` (length, nucleotide composition, GC content), `calculate_distances.py` (p-distance and Kimura 2-parameter distance for every pair, from the alignment) and `upgma_tree.py` (the UPGMA tree from the p-distances). To see how the tree changes without some species, list them in the next cell, then **Run → Run All Cells**. They are taken out of her FASTA files and her alignment before the scripts run; the distance between two remaining species does not change (each pair is compared on its own sites), the tree's joins can.

# %%
# Settings (her analysis: no species left out)
# Pan paniscus, Pan troglodytes, Homo sapiens, Gorilla gorilla, Pongo abelii,
# Papio hamadryas, Macaca mulatta, Lemur catta
LEAVE_OUT = []          # e.g. ["Homo sapiens"] or ["Lemur catta", "Papio hamadryas"]

# %%
import matplotlib.pyplot as plt   # Pyodide loads the packages imported here when the cell runs
import pandas as pd
import scipy.cluster.hierarchy    # for her upgma_tree.py (Pyodide does not see imports inside her scripts)
from IPython.display import display
from ff2026_helper import workdir, run, show

root = workdir("Evelina_Koval")          # a fresh copy of her folder
species = pd.read_csv(root / "data/species_metadata.csv", skipinitialspace=True)["organism"].str.strip().tolist()
unknown = [s for s in LEAVE_OUT if s not in species]
if unknown:
    raise ValueError(f"Not one of her species: {unknown}; choose from {species}")
if len(species) - len(LEAVE_OUT) < 3:
    raise ValueError("A tree needs at least three species")


def drop_records(path, names):
    """Remove the FASTA records whose header names one of the species (her headers carry the species name)."""
    records = path.read_text(encoding="utf-8-sig").split(">")[1:]
    kept = [r for r in records if not any(n in r.splitlines()[0] for n in names)]
    if kept:
        path.write_text("".join(">" + r for r in kept), encoding="utf-8")
    else:
        path.unlink()       # a species' own file: gone, so combine_sequences.py does not read it


if LEAVE_OUT:
    for f in [*root.glob("data/raw/*.fasta"), root / "results/alignments/aligned_sequences.fasta"]:
        drop_records(f, LEAVE_OUT)
print("Species in the analysis:", ", ".join(s for s in species if s not in LEAVE_OUT))

# %%
run("src/combine_sequences.py")
run("src/inspect_data.py")

# %%
show(root / "results/figures/gc_content.png", width=640)

# %%
run("src/calculate_distances.py")
plt.close("all")

# %%
pairs = pd.read_csv(root / "results/tables/pairwise_genetic_distances.csv")
display(pairs[["Species_1", "Species_2", "Compared_sites", "P_distance", "K2P_distance"]]
        .sort_values("P_distance").round(4).reset_index(drop=True))
show(root / "results/figures/p_distance_heatmap.png", width=640)

# %%
run("src/upgma_tree.py")
show(root / "results/figures/upgma_tree.png", width=760)
