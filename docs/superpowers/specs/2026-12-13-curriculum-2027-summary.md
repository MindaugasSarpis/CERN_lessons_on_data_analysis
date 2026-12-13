# Curriculum 2027: summary for the owner

13 December 2026. A proposal: nothing is built before you choose the order.
Full plan: `docs/superpowers/specs/2026-12-13-curriculum-2027-design.md`
(branch `plan/curriculum-2027`).

## The idea

One pool of 32 topic units, two tracks drawn from it. Six lectures are
shared by both tracks (two of them with a short skip list for the Business
School). The Business School gets four lectures of its own, built from
existing slides.

## 2026 in one paragraph

Nine teaching days out of fourteen Tuesdays (no sessions on 15 and 22 Sep or
3, 17 and 24 Nov). What worked: Lecture 7 (your favourite), Lecture 3,
Lecture 9's demos ("the main star"), quick checks on a click, real cases
(COVID test, spreadsheet errors), the showcase-then-problem seminar. What
did not: too much per week (126–158 min decks), tool lectures given from
slides (L4, L5), steep steps (classes, Git internals, covariances, χ² too
fast), wordy slide endings, Lecture 9 holding three lectures, and no
reproducibility seminar held.

## Physics Faculty, 16 weeks

| Wk | Lecture | Seminar: what the student leaves with |
|--|--|--|
| 1 | A Result and How It Is Checked **(shared)** | project folder, README with question and data, `AI_USE.md` |
| 2 | Data, Files and Bytes (L2 + L3 merged) **(shared, skip list)** | data file with checksum, encoding, provenance note |
| 3 | The Command Line | rows counted and filtered, `rebuild.sh` |
| 4 | Python and Environments | conda environment, script and module, `environment.yml` |
| 5 | Git and GitHub, Alone and Together | project on GitHub; fork, pull request, review in pairs |
| 6 | Data Visualisation **(shared)** | the project's first figures (Matplotlib) |
| 7 | Describing Data and Probability **(shared)** | data checks and summary table (pandas) |
| 8 | Uncertainty of a Measurement | main numbers with uncertainties (NumPy simulation) |
| 9 | Fitting by Gradient Descent **(shared, skip list)** | a fit with parameter uncertainties (SciPy) |
| 10 | A Signal on a Background: significance, blinding (new, `D0_KPi.csv`) | D⁰ yield and mass from a blinded procedure (iminuit) |
| 11 | Reproducible Workflows and Tests | project rebuilt by one command (Snakemake), one test |
| 12 | Hardware and Parallel Computing | run time measured, one step vectorised |
| 13 | Machine Learning: from a Threshold to a Network | classifier with baseline and confusion matrix (scikit-learn) |
| 14 | Language Models, and How a Collaboration Checks an Analysis **(shared)** | critique of a planted-error analysis; referee report on a classmate's repository (clone, run, review) |
| 15–16 | Project presentations with oral defence | |

Lecture 9 becomes weeks 9, 11 and 12. Reproducibility comes before hardware
so projects rebuild four weeks before the presentations.

## Business School, 10 weeks

Assumed audience: no programming, will read, commission and judge analyses
and make simple ones with an LLM. Tools: an LLM, a spreadsheet, Python in a
browser notebook (JupyterLite, no install). No terminal, conda or Git.

| Wk | Lecture |
|--|--|
| 1 | A Result and How It Is Checked (shared with P1) |
| 2 | Data, Files and Provenance (shared with P2, without bytes) |
| 3 | Spreadsheets, Scripts and Reading Code (B only) |
| 4 | Data Visualisation (shared with P6) |
| 5 | Describing Data and Probability (shared with P7) |
| 6 | Uncertainty and Comparisons: margin of error, A/B tests, Simpson, cause (B only) |
| 7 | Trends and Forecasts (shared with P9, without χ² details) |
| 8 | Classification and Decisions: the cost of each error (B only) |
| 9 | Language Models, and How a Collaboration Checks an Analysis (shared with P14) |
| 10 | Reporting, Reproducibility and Personal Data (B only) |
| exam | Presentations with oral defence |

## LLMs everywhere

Not one extra lecture. Three things run through the course:

1. **A machine check in every lecture** (about 10 min): a real prompt on the
   week's file, typed live, checked against what the lecture just derived
   by hand. Examples: the mean of `weather.csv` (5.78 or 7.16, depending on
   the `-999` rows); ± 0.03 °C from 87 552 hours treated as independent,
   against ± 0.22 from ten yearly means; a frost classifier at about 98 %
   that uses the 06:00 temperature, the label's own hour; a D⁰ fit with no
   background. Each prompt is run and recorded when its deck is built; the
   plan lists failures to expect, not transcripts.
2. **Seminars**: the Predict, Solve, Check, Hand in steps stay; each hand-in
   names its checks; three seminars hand out an LLM-written analysis with
   planted errors; "Your project" closes every seminar.
3. **CERN practice as the model**: analysis note, internal review,
   blinding, cross-checks, closure tests, independent analyses (OPERA, the
   750 GeV excess). Each week names one; week 14 puts them together.

More important now: stating the question, knowing the data, predicting
before running, reading code and diffs, uncertainty, deciding checks in
advance, reproducibility. Less: remembering library calls, syntax drills,
shell customisation, binary arithmetic. The command line and Git stay:
coding agents work in a terminal and a repository.

**Policy**: use LLMs; log each use in `AI_USE.md`; you answer for every line
in the oral defence; the method is the script, not the chat; never paste
personal data; free tools are enough.

## Assessment (proposed)

Physics: project 50 %, presentation and oral defence 30 %, week-14 review
work 20 %. Business School: memo 50 %, critique 20 %, presentation and oral
defence 30 %. The draft description says 100 % project.

## Questions for you

1. Does the "Shared" description (weeks 6–14 by another lecturer) still
   apply in 2027?
2. Business School: weeks, hours a week, level, language, laptops?
3. May the assessment change from 100 % project?
4. Merge Lectures 2 and 3 to make room for the significance and blinding
   week, or keep them apart?
5. LLM policy: allowed everywhere, or no LLM for the critique?
6. Business School tools: JupyterLite, Colab, or Miniforge? GitHub or not?
7. Planted-error answers: the workbook is public; fold, print, or publish
   after the session?
8. Keep listing Lectures 10–16 on the all-decks page until 2027 replaces
   them?
9. Business School on the same site (`/bs/`) or another URL?
10. Hardware: a full Physics week, or the first to fold if Tuesdays are lost?
