# Curriculum 2027: summary for the owner

14 December 2026, third version (the order and the style, after your notes
on CS50). A proposal: nothing is built before you say so. Full plan:
`docs/superpowers/specs/2026-12-13-curriculum-2027-design.md`; the style
guide: `docs/style-guide.md`; branch `plan/curriculum-2027`.

## Your decisions, now in the plan

- The topic pool holds more than you can deliver: 30 core units, 10
  hardware units, 48 extended units. You adapt the Business School track.
- 100 % project. The questions after each talk and the `AI_USE.md` log are
  read as part of it; nothing else is graded.
- A real data set of its own in every lecture, introduced there. The
  generated `weather.csv` leaves the lectures.
- Hardware thoroughly, with a CERN link for every week.
- (14 Dec) The order below; CS50's manner of teaching, none of its course
  machinery; style, visuals and language in one place and even across all
  decks.

## Physics Faculty, 16 weeks (\* = shared with the Business School)

| Wk | Lecture | Data set |
|--|--|--|
| 1 | Information and Data: bits, numbers and text as bytes, a real file, its provenance, what a result needs\* | Vilnius station, GHCN-Daily; a Lithuanian statistics export |
| 2 | Inside a Computer: transistor, CPU, memory and storage, operating system\* | a ROOT file against its CSV; your laptop's own processes |
| 3 | The Command Line | NASA web server log, 1995 |
| 4 | Python and Environments | Mauna Loa CO₂ |
| 5 | Git and GitHub, alone and together, with keys and secrets | a real repository's history |
| 6 | **Algorithms and Data Structures** (new): searching, sorting, cost of steps, lists and dicts | Vilnius record: 51 041 rows, 16 halving steps |
| 7 | Data Visualisation\* | OWID, US Census, Vilnius |
| 8 | Describing Data and Probability\* | Palmer penguins |
| 9 | Uncertainty: Poisson, s/√N, propagation, systematics | Rutherford and Geiger's counts; Vilnius days |
| 10 | Fitting by Gradient Descent\* | Vilnius yearly means (+0.55 ± 0.11 °C per decade) |
| 11 | A Signal on a Background, and How a Collaboration Checks It | LHCb D⁰, record 401 |
| 12 | Reproducible Workflows and Tests (Snakemake) | six Baltic stations |
| 13 | From a Laptop to the Grid: networks, GPU/FPGA/ASIC, triggers, Amdahl, WLCG, quantum | D⁰ trigger cut; NYC taxi trips |
| 14 | Machine Learning, from a Threshold to a Language Model\* (one lecture, as in CS50) | ATLAS Higgs challenge, record 328; a public-domain text |
| 15–16 | Project presentations with questions | |

## One style for every deck

- **CS50's manner**: one idea built from nothing in small visible steps; a
  demo per idea (students as bits, volunteers sorted and searched, the room
  adding numbers in pairs, dice for counts); sparse slides with the words
  spoken; plain, warm language with no hype; the low level before the
  abstraction. Your own rules stay: no live coding in the lecture, no
  question-first slides, each deck stands alone.
- **One rule book**: `docs/style-guide.md` holds the language, the order of
  a deck, the slide, figures, numbers and notes. CLAUDE.md and
  `docs/authoring.md` point to it (`authoring.md` still lists six card
  colours and emoji, which the 14 Dec tidy-up removed).
- **One set of colours and fonts** for slides, figures, demos and 3D, later
  generated from one file in the toolkit.
- **One check** in `pnpm qa` (`check-style.mjs`): card style, emoji, layouts,
  minus signs, question titles, words per slide, the order of a deck. It
  fails a 2027 deck that breaks the guide and only warns on the 2026 ones,
  so the live site keeps deploying.

## Business School, 10 weeks (a draft for you to adapt)

1 Information and Data (shared) · 2 Spreadsheets, Scripts and Reading
Code · 3 Computers, the Internet and the Cloud (shared with week 2, lighter,
with searching and sorting from week 6; or swap for SQL and dashboards) ·
4 Data Visualisation (shared) · 5 Describing Data and Probability (shared) ·
6 Uncertainty and Comparisons (A/B tests, Simpson, Berkeley 1973) · 7 Trends,
Forecasts and Several Predictors (shared) · 8 Classification and Decisions
(the first half of week 14) · 9 From a Neuron to a Language Model, and How an
Analysis Is Checked (the second half of week 14 and the review half of week
11) · 10 Reporting, Reproducibility and Personal Data.
Tools: an LLM, a spreadsheet, Python in a browser notebook (no install).

## LLMs everywhere

- **Every lecture: a recorded machine check** on its own file: the
  machine's number beside the number derived by hand, and the check that
  tells them apart. Examples: a file in tenths of a degree (21.5 or 215); the
  two penguins without measurements dropped without a word; s/√N over days
  that are not independent; a D⁰ fit with no background; a classifier that
  uses record 328's `Weight` column. Prompts are run and dated when each deck
  is built. The failures listed are expectations, not transcripts.
- **Every seminar: the same prompt live**, first as a student writes it,
  then as a specification. Prompting is taught as writing a specification.
- **Checks named in every hand-in**; three seminars with planted-error
  analyses (the hand-added errors labelled); in week 14 an LLM measured like
  an instrument (efficiency, fake rate, the spread over five runs).
- **CERN's way of checking a result** is the model: analysis note, review,
  blinding, cross-checks, closure tests. One practice is named each week,
  and week 10 puts them together.
- **Policy**: use LLMs; log per result in `AI_USE.md`; answer for every line
  in the questions after the talk; the script is the method, not the chat;
  no personal data, keys or passwords pasted or committed.

## Consistency and flow check (section 13)

- Too heavy in the first draft, rebalanced: the signal week (11), the grid
  week (13) and machine learning (14). Still to watch: weeks 1, 2, 5, 13
  and 14 (14 now holds what two 2026 decks held).
- The threads now run across the weeks: each file's missing-value mark,
  hardware (1 → 2 → 3 → 13), algorithms (6 → 13 → 14), the environment (one `analysis` from week 4), the
  maths (one explainer where each notion first appears) and CERN practice.
- Fixed against your earlier words: no live typing in the lecture (it goes
  to the seminar); no LLM code walls on slides; no question-first slides;
  seminars self-contained, the project step optional; prompting is a goal.
- Facts corrected: OPERA (not LHC; going public before the cross-checks),
  the pandas 3 warning, the PDG edition.
- Existing decks: 568 main-path slides over 25 words, only Lecture 9 meets
  the rule; L10–16 lean on other lectures and on old data. Every 2027 deck
  is a rebuild.

## What to add (section 14, top items)

Propagation of uncertainty, Poisson √n, the hardware units, an LLM measured
like an instrument, missing-data bias and calibration are already in.
Offered: orders of magnitude as a habit in every check; coding agents as a
lecturer's demo; systematic uncertainties on the D⁰ yield; autocorrelation;
Monte Carlo and toys; how LLMs fail (including an instruction hidden in a
data file); timestamps and time zones; joining tables; the D⁰ lifetime by
likelihood; continuous integration; reading a paper critically.

## Questions for you

1. Does the "Shared" description (weeks 6–14 by another lecturer) still
   apply in 2027?
2. Business School: weeks, hours a week, level, language, laptops?
3. (Answered: orientation, data and bytes in week 1.)
4. The data sets: any in or out? Should the generated weather log stay
   anywhere?
5. LLMs allowed everywhere, or no LLM for the critique?
6. Business School tools: browser notebook, Colab or Miniforge? GitHub?
   Hardware or SQL in week 3?
7. Planted-error answers on a public workbook: fold, print, or publish
   after the session?
8. (Answered: the all-decks page lists every lecture alike.)
9. Business School on the same site (`/bs/`) or another address?
