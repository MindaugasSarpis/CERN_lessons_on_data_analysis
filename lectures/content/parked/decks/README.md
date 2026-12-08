# Parked decks

Whole decks kept out of the course: not in `decks.json`, so not built, gated,
deployed or listed. Kept for another course (a business school) or next year.

To bring one back: move its file to `lectures/content/slides/`, its glossary
file (if any, in `glossary/`) to `lectures/content/glossary/`, paste its entry
into `decks.json` at its place, move its workbook pages back from
`lectures/workbook/parked/` and restore their `mkdocs.yml` nav lines; then
`pnpm qa --only <slug>` and `pnpm timing:check`.

Earlier parked decks (before 1 December 2026): `08_Python_for_Data_and_NumPy.md`,
`09_Probability_and_Statistics.md`, `12_Pandas_and_Data_Cleaning.md`
(no entries kept). `13_Reproducible_Workflows.md` is back in `slides/` (below).

## Back on 8 December 2026, on the all-decks page only

Lectures 10, 11, 12, 13, 14, 15 and 16 are in `decks.json` again
with `"draft": true, "allOnly": true, "seminar": null`, their files back in
`lectures/content/slides/`: built under `<site>/all/<slug>/` and listed on the
page `<site>/all/` only, not on the course page, the ☰ menu or the workbook
(lecturer, 8 Dec 2026: "Want a separate url (page) with all of the slides
released"; "I mean all 16 weeks"). Their glossaries and workbook pages stay
parked. 13, Reproducible Workflows, came back the same day, once its
overflowing slides were cut and its two bitmap plots redrawn as SVG
(`figures/src/workflows.py`). The sections below are the entries as they were on 1 December.

## Parked on 1 December 2026

Not taught in the autumn 2026 semester, which ended with Lecture 9 on 8
December (the last two Tuesdays were project presentations). Their
`decks.json` entries as they were:

### 10 Classification and the Perceptron

the perceptron: frost at 06:00 from the evening before (weather log).

```json
{"slug": "10-classification-and-the-perceptron", "title": "Classification and the Perceptron", "block": "C", "srcs": ["10_Classification_and_the_Perceptron.md"], "optional": false, "draft": true}
```

### 11 From Neurons to Language Models

from neurons to language models (weather log, the XOR network, a tiny language model).

```json
{"slug": "11-neurons-to-language-models", "title": "From Neurons to Language Models", "block": "C", "srcs": ["11_From_Neurons_to_Language_Models.md"], "optional": false, "draft": true}
```

### 12 Code That Lasts

code that lasts: modules, objects, tests, environments, one command, FAIR (weather log).

```json
{"slug": "12-code-that-lasts", "title": "Code That Lasts", "block": "D", "srcs": ["12_Code_That_Lasts.md"], "optional": false, "draft": true}
```

### 14 Concepts of Data Analysis

concepts of data analysis (pendulum, LHCb D0).

```json
{"slug": "14-concepts-of-data-analysis", "title": "Concepts of Data Analysis", "block": "E", "srcs": ["14_Concepts_of_Data_Analysis.md"], "optional": true, "draft": true}
```

### 15 Computing Infrastructure & HPC

computing infrastructure: time, cores, GPU, memory, batch systems, the grid.

```json
{"slug": "15-computing-infrastructure", "title": "Computing Infrastructure & HPC", "block": "E", "srcs": ["15_Computing_Infrastructure.md"], "optional": true, "draft": true}
```

### 16 Machine Learning & AI

machine learning and AI (pendulum, LHCb).

```json
{"slug": "16-machine-learning", "title": "Machine Learning & AI", "block": "E", "srcs": ["16_Machine_Learning_and_AI.md"], "optional": true, "draft": true}
```
