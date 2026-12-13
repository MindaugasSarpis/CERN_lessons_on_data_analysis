# Curriculum 2027: summary for the owner

13 December 2026, second version (after your notes of the same evening). A
proposal: nothing is built before you choose. Full plan:
`docs/superpowers/specs/2026-12-13-curriculum-2027-design.md`, branch
`plan/curriculum-2027`.

## Your decisions of 13 Dec, now in the plan

- The topic pool holds more than you can deliver: 30 core units, 10
  hardware units, 48 extended units. You adapt the Business School track.
- 100 % project. The questions after each talk and the `AI_USE.md` log are
  read as part of it; nothing else is graded.
- A real data set of its own in every lecture, introduced there. The
  generated `weather.csv` leaves the lectures: its provenance cannot be
  taught honestly.
- Hardware thoroughly, in two weeks, with a CERN link for every week.

## Physics Faculty, 16 weeks (\* = shared with the Business School)

| Wk | Lecture | Data set |
|--|--|--|
| 1 | A Result, Its Data and How It Is Checked\* | Vilnius station, GHCN-Daily |
| 2 | How a Computer Works: bytes, transistor, CPU, memory and storage, operating system\* | Lithuanian statistics export; a ROOT file |
| 3 | The Command Line | NASA web server log, 1995 |
| 4 | Python and Environments | Mauna Loa CO₂ |
| 5 | Git and GitHub, alone and together | a real repository's history |
| 6 | Data Visualisation\* | OWID, US Census, Vilnius |
| 7 | Describing Data and Probability\* | Palmer penguins |
| 8 | Uncertainty: Poisson, s/√N, propagation, systematics | Rutherford and Geiger's counts; Vilnius days |
| 9 | Fitting by Gradient Descent\* | Vilnius yearly means (+0.55 ± 0.11 °C per decade) |
| 10 | A Signal on a Background, and How a Collaboration Checks It | LHCb D⁰, record 401 |
| 11 | Reproducible Workflows and Tests (Snakemake) | six Baltic stations |
| 12 | From a Laptop to the Grid: networks, GPU/FPGA/ASIC, triggers, Amdahl, WLCG, quantum | D⁰ trigger cut; NYC taxi trips |
| 13 | Classification | ATLAS Higgs challenge, record 328 |
| 14 | From a Neuron to a Language Model\* | a public-domain text; NOAA quality flags |
| 15–16 | Project presentations with questions | |

## Business School, 10 weeks (a draft for you to adapt)

1 A Result, Its Data and How It Is Checked (shared) · 2 Spreadsheets,
Scripts and Reading Code · 3 How a Computer Works, lighter, plus data
centres and cost (shared; or swap for SQL and dashboards) · 4 Data
Visualisation (shared) · 5 Describing Data and Probability (shared) ·
6 Uncertainty and Comparisons (A/B tests, Simpson, Berkeley 1973) · 7 Trends,
Forecasts and Several Predictors (shared) · 8 Classification and Decisions
(credit default) · 9 From a Neuron to a Language Model, and How an Analysis
Is Checked (shared) · 10 Reporting, Reproducibility and Personal Data.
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

- Too heavy in the first draft, rebalanced: weeks 10, 13 and 14.
  Still to watch: weeks 1, 2, 5 and 12.
- The threads now run across the weeks: each file's missing-value mark,
  hardware (2 → 3 → 12), the environment (one `analysis` from week 4), the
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
3. Orientation and data in one week, so hardware gets two: agreed?
4. The data sets: any in or out? Should the generated weather log stay
   anywhere?
5. LLMs allowed everywhere, or no LLM for the critique?
6. Business School tools: browser notebook, Colab or Miniforge? GitHub?
   Hardware or SQL in week 3?
7. Planted-error answers on a public workbook: fold, print, or publish
   after the session?
8. Keep L10–16 on the all-decks page until 2027 replaces them?
9. Business School on the same site (`/bs/`) or another address?
