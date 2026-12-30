# The 2027 curriculum: order, dependencies, stopping points, blocks

Item G1 of the rebuild of 31 Dec 2026 (`docs/superpowers/specs/2026-12-31-course-2027-rebuild-plan.md`). The owner (31 Dec 2026): "I would just go lecture by lecture and see how much of the course we get through. Not a big problem if we don't reach the end. Just has to be self consistent." The same 14 lectures and 14 seminars serve the Faculty of Physics (one lecture and its seminar a week) and the Business School (in blocks).

## Files

| File | What | Made by |
|--|--|--|
| `map.yaml` | the 14 lectures as topics; `needs` = the earlier lectures whose terms a lecture uses without explaining them again; a route `stop-after-k` for each k | `node scripts/curriculum-map.mjs` (generated) |
| `sources.yaml` | each lecture's deck and lecture notes | the same (generated) |
| `needs.md` | the needs with the terms behind them, and every term seen before the lecture that explains it, with the line it is seen in | the same (generated) |
| `plain-words.txt` | reviewed exceptions: a later lecture's word seen earlier in its everyday sense or in another sense (78 entries, each with its reason) | by hand |

Commands:

```bash
node scripts/curriculum-map.mjs            # write map.yaml, sources.yaml, needs.md
node scripts/curriculum-map.mjs --check    # write nothing; exit 1 on a forward use
course map check docs/curriculum-2027/map.yaml --sources docs/curriculum-2027/sources.yaml
course map route docs/curriculum-2027/map.yaml stop-after-9
```

`course` is the CLI of the toolkit package `presentation-course` (presentation_tools, tag `course-v0.2.1`). On 31 Dec 2026: `map check` passes (14 topics, 76 needs, no cycle, no unknown id; the warnings only say that a direct need is also covered transitively), and every `stop-after-k` route lists everything it needs.

Symbols are checked elsewhere: `check-style.mjs` fails a deck that writes a symbol on its main path before the lecture that introduces it (`notation-early`), and fails wording that leans on another lecture ("last week", "Lecture N", "as we saw").

## What each lecture needs

Count of terms, by the lecture that explains them (31 Dec 2026, before the rebuild items merge; `needs.md` has the terms):

| Lecture | Needs |
|--|--|
| 1 Information and Data | – |
| 2 Inside a Computer | L1 (9) |
| 3 The Command Line | L1 (3), L2 (3) |
| 4 Python and Environments | L1 (9), L2 (1), L3 (5) |
| 5 Git and GitHub | L1 (14), L2 (3), L3 (3), L4 (4) |
| 6 Data Visualisation | L1 (4), L3 (1), L4 (4), L5 (1) |
| 7 Describing Data and Probability | L1 (5), L4 (6) |
| 8 Uncertainty of a Measurement | L1 (5), L2 (1), L3 (1), L4 (3), L5 (1), L6 (3), L7 (2) |
| 9 Fitting by Gradient Descent | L1 (3), L2 (1), L3 (2), L4 (2), L5 (1), L6 (3), L7 (1), L8 (3) |
| 10 A Signal on a Background | L1 (6), L2 (3), L4 (2), L5 (2), L6 (4), L8 (5), L9 (5) |
| 11 Reproducible Workflows and Tests | L1 (10), L2 (2), L3 (3), L4 (9), L5 (3), L7 (1), L8 (4), L9 (1), L10 (2) |
| 12 Algorithms and Data Structures | L1 (3), L2 (1), L4 (3), L5 (2), L6 (1), L7 (1), L8 (1), L11 (1) |
| 13 From a Laptop to the Grid | L1 (7), L2 (6), L4 (2), L6 (3), L7 (1), L8 (2), L9 (1), L10 (2), L12 (4) |
| 14 Machine Learning | L1 (9), L2 (2), L3 (2), L4 (4), L5 (2), L6 (3), L7 (7), L8 (2), L9 (3), L10 (3), L11 (4), L12 (2) |

Read across: the course is a chain, so it can stop after any lecture. Lectures 7 and 12 lean least on what is just before them (7 needs only L1 and L4; 12 does not need 9 or 10). That matters if a block has to skip a lecture.

## Terms seen before the lecture that explains them (12, passed to the lecture items)

| Lecture | Term (first explained in) | Seen in | Fix (default) |
|--|--|--|--|
| 1 | script (L3) | "the method the script, never chat" | say "the code" or explain "script" in a line; or add it to glossary 01 |
| 1 | language model (L14) | "A Language Model Continues a Text" | L1 explains it: add "language model" to glossary 01 |
| 2 | path (L3) | "A File Is Bytes Under a Path" | explained on the slide: add "path" to glossary 02 |
| 2 | list (L4) | "The Memory of 91 583 Masses in a Python List" | add "list" to glossary 02 (one line: a Python list) |
| 2 | array (L12) | "A List Holds Addresses, an Array Holds the Values" | L2 explains it: add "array" to glossary 02 |
| 2 | GPU (L13) | the table of chips, "GPU: many small sums at once" | add "GPU" to glossary 02 |
| 3 | batch system, job (L13) | "A Batch Job at CERN Is a Shell Script" | one line on the slide (a batch system runs scripts as jobs on many computers) and both in glossary 03 |
| 6 | spread (L7) | "The Spread of 200 Counts in Four Bins" | say what is meant on the slide (how far the counts lie from each other), add "spread" to glossary 06 |
| 6 | contour (L9) | "Maunga Whau as a Surface and as a Contour Map" | add "contour" to glossary 06 |
| 8 | nudge (L9) | "The ± of the Mean Interval by a Nudge of the Rate" | explain the nudge on the slide, add "nudge" to glossary 08 |
| 12 | trigger (L13) | "A trigger keeps or drops each collision" | explained on the slide: add "trigger" to glossary 12 |

Adding a term to a lecture's glossary (`lectures/content/glossary/2027/NN.md`, its First-on slide title) makes it explained there; no edit of `terms.json` is needed. A term's first lecture is the earlier of its `week` in `terms.json` and the first lecture whose glossary lists it (`terms.json`'s `week` is read by this script only; `gen-glossary.mjs` takes only the meanings). Where the two differ, `needs.md` lists the term under "terms.json against the glossaries": on 31 Dec, `mark` (terms.json 1, first glossary 3: Lecture 1 explains it on a slide, its glossary does not list it) and `name` (terms.json 4, first glossary 1).

## Where the course can stop, and what the project then has

The whole grade is one project on the four aims (Lecture 1). What a course that ends after Lecture k has given for each aim, and the project steps done in class:

| Stop after | Tool-agnosticism | Reproducibility | Automation | Data and files | Project steps (seminar) |
|--|--|--|--|--|--|
| 1 | plain-text file, the method written out | provenance, licence, checksum | – | raw file kept as it came | question, source, `AI_USE.md` (1) |
| 3 | + the shell | + checksums in the README | a shell script that rebuilds a number | folders `data/raw`, `results` | + bytes, lines, SHA-256 (3) |
| 4 | + Python from any editor | + `environment.yml` | + a Python script | | + environment, log, first script (4) |
| 5 | | + Git history, a public repository | | | + the repository on GitHub (5) |
| 6–8 | | | | | + one figure (6), five checks (7), a mean with its ± (8) |
| 9–10 | | + decisions written before looking (10) | | | + one fit (9), procedure and three checks (10) |
| 11 | | + an environment from the file alone, tests | one command runs every step | + data for others (FAIR) | + one command, environment `project` (11) |
| 12–14 | | | | | + a test with a known answer (12), a timed fresh clone (13), the check log (14) |

Lecture 5 is the first natural stop where all four aims have something; Lecture 11 is the first where automation and reproducibility are complete. The overview page says a step of a seminar not held is not expected.

## The Business School in February: 6 days

"16 lectures over 6 days" is read as 16 sessions (default D1 of the plan). Lecture 1 to 14 each take about 2 h; each seminar about 2 h (Seminar 4: 2 h 15).

**A. A session is a lecture or a seminar, 2 h each (recommended).** 16 sessions = 8 lectures and their seminars. Four days of three sessions and two days of two:

| Day | Sessions |
|--|--|
| 1 | L1, S1, L2 |
| 2 | S2, L3, S3 |
| 3 | L4, S4 (2 h 15) |
| 4 | L5, S5, L6 |
| 5 | S6, L7, S7 |
| 6 | L8, S8 |

Ends after Lecture 8, Uncertainty of a Measurement: all four aims have their first steps (stop after 5), plus figures, checks and a mean with its ±. If the room is fast, Lecture 9 replaces Seminar 8 on day 6.

**B. A session is a lecture, the seminars are not held.** 14 lectures in 14 sessions, two spare: days of 3, 3, 3, 3, 2 lectures and one day for questions and project start. Gives the whole course, but no hands-on part: the project steps are all in seminars, so the students start their projects alone.

**C. A session is a lecture with half its seminar (3 h).** About 11 lectures in 6 days of 5–6 h; the seminars keep Part 1 (set-up) and Part 3 (the problem) and drop Part 2 (the showcase).

The lecturer goes lecture by lecture, so the plan only fixes the order; each day starts where the last one stopped. No slide or page names a week, a day or a date (31 Dec, `f2144c5`).

## Faculty of Physics, autumn 2027

One lecture and its seminar a week, 14 weeks, then the project presentations, as on the course page.
