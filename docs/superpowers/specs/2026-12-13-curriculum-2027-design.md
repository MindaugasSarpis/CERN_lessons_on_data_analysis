# Curriculum 2027: one pool of topics, two tracks, and the course in a time of LLMs

Date: 13 December 2026. Status: **a proposal for the owner**. Nothing in a
deck, seminar page or `decks.json` changes until he has chosen the order
(section 11). A later session builds the lectures.

## 0. Read this first

1. One pool of 32 topic units (section 3) feeds two tracks. Physics Faculty:
   16 weeks, 14 teaching weeks and 2 weeks of project presentations.
   Business School: 10 weeks, presentations in the exam session.
2. Six lectures are shared by both tracks: Orientation, Data, Visualisation,
   Describing Data and Probability, Fitting, and Language Models with the
   checking of analyses. Two of them have a short skip list for the Business
   School. The Business School gets four lectures of its own, built from
   material that already exists.
3. Lecture 9 of 2026 becomes three weeks: Fitting (P9), Reproducible
   Workflows (P11) and Hardware (P12). Lectures 2 and 3 become one week
   (P2). One new physics week, P10: a signal on a background, significance
   and blinding, on `D0_KPi.csv`.
4. LLMs are not one extra lecture. They run through the course in three
   ways. Every lecture has a 10-minute **machine check**: a real prompt on
   the week's file, typed live, whose answer the room checks against what
   the lecture has just derived by hand. Two lectures teach how an LLM works
   and how a collaboration checks an analysis. Every seminar problem keeps
   Predict, Solve, Check the machine's work, Hand in, and three seminars
   hand out an LLM-written analysis with planted errors.
5. The model for checking an LLM's work is how an LHC collaboration checks
   an analysis: the analysis note, internal review, blinding, cross-checks,
   closure tests and independent analyses. Each week names one of these
   practices next to the check the room does.
6. Assessment (proposed; the draft course description says 100 % project):
   project 50 %, presentation with oral defence 30 %, in-class review work
   20 % (a critique of a planted-error analysis and a referee report on a
   classmate's repository). Every repository carries an `AI_USE.md` log.
7. The 2026 semester lost five of its fourteen Tuesdays. Section 4.3 says
   which weeks merge, and in which order, if that happens again.
8. Open questions are in section 12. The ones that block the build: does the
   "Shared" course description (9 of 15 lectures by another lecturer) still
   apply; how many weeks, hours and which audience the Business School has;
   whether the assessment may change from 100 % project.

## 1. What was asked

The owner, 13 December 2026: "maybe I don't need a separate curriculum for
the business school, but I have fewer lectures there, so there should be a
superset of topics (all) and then business school I might have 10 lectures
or so. Physics faculty I might again have 16. Please review the order and
especially think how to adapt the course to modern days - llms everywhere."

Earlier decisions this plan keeps:

- 7–8 Dec: Physics keeps 16 weeks, the last two for project presentations;
  "we are quite flexible with curriculum".
- 8 Dec, after Lecture 9: "normally it would be 3 different ones"
  (hardware, fitting, reproducibility), and "we will want an overall review
  and rewamp of the course".
- 8 Dec: the Business School was "different content, other URL, same repo".
  The superset replaces this: one pool, two tracks, still one repository
  (one site with two course pages, or two URLs; section 12).
- The LLM remarks of the autumn: "They will all use claude and other LLMs
  so should be not just plain programming but more focus on ideas,
  intuition" (10 Nov); "we would like to go all the way to LLMs so people
  understand better how to prompt them" (9 Nov); "students can use llm on
  free account" (9 Nov).

Sources read for this plan: `CLAUDE.md`, `docs/authoring.md`, the whole
`docs/delivery-log.md`, `lectures/content/decks.json`, the specs of 4 Oct,
9 Nov, 10 Nov, 1 Dec and 7 Dec, the untracked plan for the style package and
2D engine (8 Dec), the untracked course descriptions
`misc/description/Sandas_EN_{Physics,Shared}_2027.docx`, the slide titles of
all 16 decks, and the two example files.

## 2. The 2026 run, reviewed

### 2.1 What was given

Tuesdays, 15:00–19:00, a lecture of about two hours and a seminar of about
two hours. Sessions took place on 8 Sep, 29 Sep, 6 Oct, 13 Oct, 20 Oct,
27 Oct, 10 Nov, 1 Dec and 8 Dec: **nine teaching days out of fourteen
Tuesdays** (none on 15 and 22 Sep, 3, 17 and 24 Nov). Lectures 1–9 were
given; Seminar 9 was not held. Lectures 10–16 were never given; they are
`allOnly` drafts on the all-decks page. 15 and 22 Dec are project
presentations.

| Week | Lecture | Seminar | The lecturer's verdict (date) |
|--|--|--|--|
| 1 | Orientation | none | no log entry |
| 2 | Introduction to Data | VS Code, Markdown, folder | "a bit dry and sloppy"; the seminar "left the page"; quizzes "out of place" (4 Oct) |
| 3 | How Computers Work | bytes | "went fine … filled the time and was not too easy" (6 Oct); the binary and hex arithmetic at the end "I just skipped through" (13 Oct); the seminar "hectic", four commands for two hours |
| 4 | Command Line & Files | the shell | "more like a seminar … wasn't very coherent. Towards the end content got too complicated" (13 Oct); the seminar "too much text, the steps are not clear" |
| 5 | Python Foundations | interpreter, conda, module | "quite dry, just a bunch of python function"; "Classes - way too steep"; "Why we need python, not excel." (20 Oct); "it all looks like a 4h seminar" (13 Oct) |
| 6 | Version Control | Git, GitHub | "L6 was too difficult. Carefully explain how add, commit, push works … same repos and pull requests from forks" (27 Oct) |
| 7 | Data Visualisation | Matplotlib | "my favorite lecture, really nice" (5 Nov); after delivery: "ok", wanted more textbook content, more bad-then-good pairs, an explainer for error bars; the seminar: "I ran out of steam … forgot how to manage axes in matplotlib" (10 Nov) |
| 8 | Data Quality and Uncertainty | pandas | "worked fine today", but "I lost track at the end with variances / covariances" (1 Dec) |
| 9 | Hardware, Fitting, Reproducibility | Snakemake (not held) | "liked the lecture, but normally it would be 3 different ones" (8 Dec); the descent surfaces "very good, I want them as the main star" (7 Dec) |

The overall note of 1 Dec: "quite difficult to present (especially towards
the end of each lecture, quite a lot of words on each slide …) Slides could
be a bit more schematic, and there could be lecture notes with more words";
"On a few occasions I ended up skipping slides because they are quite wordy".

### 2.2 What worked

- **One object per lecture, worked out in small steps with real numbers.**
  Lecture 3 (the rubric of 6 Oct came from it) and Lecture 7 (one question,
  the histogram of 87 552 hours, answered at once).
- **Pictures first, then code** (Lecture 7, 5 Nov), and **interactive
  demos instead of code on the slide** (Lecture 9, 7 Dec: "I usually don't
  have time to go through python snippets, let's focus on interactive demos
  with sliders, 3d rotations"). The gradient-descent surfaces are the
  lecturer's choice for "the main star" of fitting.
- **Quick checks on a click** during the lecture, not multiple choice
  (7 Dec).
- **Real cases with real numbers**: the COVID rapid test (265 / 663 = 0.40)
  and severe COVID in Israel by age, added on the day of Lecture 8 at the
  lecturer's request; the spreadsheet errors (PHE's 15 841 cases, `SEPT2`,
  Reinhart–Rogoff) in Lecture 5.
- **The seminar shape of 10 Nov**: a showcase the lecturer runs from the
  page, a library card, then one problem in pairs with LLMs expected. It
  answers both "I ran out of steam" and "They will all use claude".
- **One running example**, the weather station (`weather.csv`, 87 672 rows,
  120 hours of `-999`, mean 7.16 °C, 5.78 °C if the `-999` are counted).
  Its one defect, `-999`, carries the course from Lecture 1 to Lecture 9.

### 2.3 What did not

- **Too much per week.** Every reworked deck sat at 126–158 min against a
  two-hour slot; Lecture 9 held three lectures (about 158 min). Lecture
  endings were the hardest part ("especially towards the end of each
  lecture").
- **Tool lectures.** Lectures 4 and 5 were seminars given from slides
  ("it all looks like a 4h seminar … The same goes for CLI").
- **Steep steps.** Classes in the first Python lecture; Git's object model
  before the first commit; the variance of a sum and covariance at the end
  of Lecture 8; least squares, likelihood and χ² "very complicated very
  fast" (3 Dec).
- **Seminars that depended on files or earlier sessions**, and seminars
  built line by line, which tired the person at the front.
- **No seminar moved the project forward** in class until "Your project"
  was proposed on 9 Nov, and that part never ran because the semester
  ended at week 9.
- **The calendar.** With five Tuesdays lost, weeks 10–14 of the plan had no
  days. The reproducibility week, which the grade depends on most, was
  squeezed into the last third of Lecture 9, and its seminar was not held.

### 2.4 What depends on what

```
Orientation → Data & files → Command line → Python → Git
                         ↘ Visualisation → Describing data → Uncertainty → Fitting → Signal & significance
                                                               ↘ Classification → Networks → Language models
Command line + Python + Git → Reproducible workflows
Python + Uncertainty → Hardware & timing (Amdahl, vectorising)
Everything → How a collaboration checks an analysis
```

Hard prerequisites (a week cannot be given before them): Python before any
seminar that writes code; the standard error before χ²; fitting before
the signal-on-background fit; a threshold and a loss before a neural
network; a network (or at least the next-word count) before a language
model. Soft ones: Git before reproducibility (the thread uses commits); the
command line before Git (Git is typed in a shell).

## 3. The pool of topics (superset)

Code fluency: **none** = the lecture and the seminar need no code;
**reading** = the student reads and traces code (written by the lecturer or
an LLM) and runs it; **writing** = the student writes and edits code.
Tracks: P = Physics week, B = Business School week (section 4).

### A · Data and computers

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| A1 | What a result needs | two means of one file (7.16 and 5.78); a number, its ±, how it was made; the four aims; the course's LLM policy | – | `weather.csv` | none | L01 | P1, B1 |
| A2 | Data and metadata | variables and units, missing marks, CSV and spreadsheet exports, provenance, licences, open-data portals | A1 | `weather.csv`, `weather_daily_export.csv` (`;`, decimal comma, a mean line), CERN Open Data record 401 | none | L02 | P2, B2 |
| A3 | Numbers and text as bytes | integers, floats (0.1, −16.3 as float32), UTF-8 and Windows-1257 (`bytes_*.txt`), file formats, checksums | A2 | `weather.csv` bytes | none | L03 (drills cut) | P2 (B2 short) |
| A4 | Hardware | transistors, CPU, memory hierarchy, GPU, FPGA, Amdahl's law, the LHC triggers | A3 | `D0_KPi.csv` trigger cut (91 583 candidates) | none | L09 part 1 | P12 |
| A5 | Computing at scale | timing code, a vectorised sum, processes, a cluster, the WLCG | A4, T3 | sums over `weather.csv` | writing | L15 | P12 |

### T · Tools

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| T1 | Editor, Markdown, project folder | VS Code, a README, `data/raw` kept unchanged | – | the weather project | none | L02 end, S1 | P1, B1 seminars |
| T2 | The command line | shell, paths, pipes, `grep`, `sort`, `wc`, `awk`, a script, exit status, `rebuild.sh` | A2 | the 120 `-999` hours by `grep` | writing | L04 | P3 |
| T3 | Python | values, types, loops, functions, modules, reading a traceback, the working directory | A2 | the mean 7.16 in plain Python | writing (P), reading (B) | L05 | P4, B3 |
| T4 | Environments and packages | conda, `environment.yml`, versions, pins | T2, T3 | the `analysis` environment | writing | L04, L05, L12 | P4, P11 |
| T5 | Git alone | add, commit, push, history, `diff`, revert | T2 | `weather-project` ("who changed the mean?") | writing | L06 | P5 |
| T6 | Git together and code review | a shared repository, fork and pull request, review, issues | T5 | a pull request on a partner's repository | writing | L06 *Working Together* | P5, P14 seminar |
| T7 | Spreadsheets and scripts | `AVERAGE` 5.78 against `AVERAGEIF` 7.16, the 65 536-row limit, PHE 2020, `SEPT2`, Reinhart–Rogoff | A2 | `weather.csv` in a spreadsheet | none | L05 opening | B3, P4 opening |
| T8 | A notebook in the browser | JupyterLite (Pyodide): no install, runs on the laptop | – | the week's open data | reading | new | B seminars |

### S · Statistics

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| S1 | Visualisation | the parts of a figure, channels, bins, chart choice, misleading figures, the error-bar explainer | A2 | the histogram of 87 552 hours (two peaks, the mean in the dip) | none | L07 | P6, B4 |
| S2 | Data quality and descriptive statistics | checks, missing values, mean, median, standard deviation, percentiles | A2, S1 | `weather.csv` | reading | L08 first part | P7, B5 |
| S3 | Probability and base rates | counting, conditional probability, the rapid test (265 / 663 = 0.40) | S2 | frost by hour; Cochrane CD013705 | none | L08 slides 34–37 | P7, B5 |
| S4 | Uncertainty of a measurement | the Gaussian, s/√N, hours that are not independent, statistical and systematic, combining | S2, S3 | yearly means: s = 0.70 °C, s/√10 = 0.22 °C against 0.03 °C from 87 552 hours | reading | L08 end, reworked without the covariance algebra | P8, B6 (light) |
| S5 | Comparison and cause | a difference of two means with its ±, an A/B test, Simpson's paradox, confounders, when "cause" is allowed | S4 | severe COVID in Israel, 15 Aug 2021 (301 / 515 vaccinated, reversed by age); Warsaw against Vilnius (0.26 ± 0.16 °C per decade) | none | L14, L08 | B6, P8 (part) |
| S6 | Fitting | least squares, gradient descent, χ², Δχ² = 1, residuals, overfitting, leaving one out | S4 | ten yearly means, −0.056 °C a year; without 2025 +0.22 ± 0.90 per decade | reading | L09 part 2 and its demos | P9, B7 |
| S7 | A signal on a background | Gaussian plus background, the yield, a p-value, σ, 5σ, the look-elsewhere effect, the 750 GeV excess of 2015–16 | S6 | `D0_KPi.csv` mass peak (`PeakValley`) | reading → writing | L09, L14 | P10 |
| S8 | Not fooling yourself | twenty looks, the garden of forking paths, stopping when it looks good, deciding before looking (blinding) | S4 | 120 ways to select rows (L14) | none | L14 | P10, B6 |

### M · Models and learning

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| M1 | Classification and the perceptron | the never-frost baseline, a threshold, the confusion matrix, the learning rule | S2 | "will it freeze tonight?" on 3646 evenings | reading | L10 | P13, B8 |
| M2 | Neural networks and training | a hidden layer, a loss, the chain rule, train/validation/test, overfitting | M1, S6 | XOR, then the evenings | reading | L11, L16 | P13 |
| M3 | Evaluating a classifier | threshold as a cost choice, ROC, cross-validation, leakage | M1 | the 06:00 temperature as a leaked feature; "A Leak in the LHCb File" | reading | L16 | P13, B8 |
| M4 | Language models | text as ids, next-word counts, softmax with a temperature, vectors, attention, pretraining, instruction tuning, what an LLM is not | M2 (P), M1 (B) | weather words (L11) | none | L11 second half | P14, B9 |

### R · Reproducible work

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| R1 | A chain of files and one command | `rebuild.sh`, delete and rebuild, Snakemake rules, the DAG | T2, T3 | six Baltic stations (NOAA GHCN-Daily), Seminar 9 as written | writing | L09 part 3, L13, S9 page | P11 |
| R2 | Code that lasts | functions with tests (`assert`, a known answer), pinned environments, a fresh clone | T3, T4, T5 | `weather.py` | writing | L12 | P11 |
| R3 | Data management and ethics | FAIR, a data management plan, personal data and GDPR, integrity, authorship | A2 | – | none | L14 | P11 (short), B10 |

### C · Checking and communicating

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| C1 | How a collaboration checks a result | the analysis note, working group, review committee, collaboration review, journal; blinding; cross-checks; closure tests; independent analyses; OPERA 2011–12 | S6 (P), S4 (B) | `D0_KPi.csv`, `weather.csv` | none | L14 | P14, B9; one practice a week in all others |
| C2 | Checking an LLM's analysis | specify the question, predict, a known answer, five rows by hand, an independent second method, read the diff, log the use | A1 | every course file | reading | L11, L14 AI sections | a thread in every week; P14, B9 |
| C3 | Communicating a result | one figure, one number with its ±, a claim no larger than the numbers, the report, the talk, answering a review | S1, S4 | "A Report, Reviewed" (L14) | none | L14 | P14–16, B10 |

32 units. Units not in either track: none. Units only in Physics: A4, A5,
T2, T4, T5, T6, S7, M2, R1, R2. Only in the Business School: T8. T7 is a
Business School lecture and a few slides at the start of P4.

## 4. The two tracks

Legend in the run sheets: **shared** = one deck serves both tracks;
**shared, skip list** = one deck, the Business School skips a marked part;
**P only**, **B only**. The seminar artefact is what a student has at the
end of the session, in their own project folder or repository.

### 4.1 Physics Faculty, 16 weeks

| Week | Title | Content | Live demo (and the week's machine check) | Seminar artefact | Units | Share |
|--|--|--|--|--|--|--|
| P1 | A Result and How It Is Checked | two means of one file, 7.16 and 5.78; the four aims; how ATLAS and CMS check each other; the course's LLM policy | the room's LLM is given `weather.csv` and asked for the mean; the room counts the rows it used | VS Code, a project folder, a README with the project's question and data source, `AI_USE.md` started | A1, T1 | shared |
| P2 | Data, Files and Bytes | variables, missing marks, exports, provenance, licences; integers, floats, UTF-8, checksums | the 11-line export pasted into an LLM: decimal comma and the mean line; a Windows-1257 file read as UTF-8 | the project's data file in `data/raw` with its checksum, encoding and provenance note (VS Code and its Hex Editor, no terminal yet) | A2, A3 | shared, skip list (bytes) |
| P3 | The Command Line | shell, paths, pipes, `grep`/`sort`/`wc`/`awk`, a script, exit status | an LLM's one-liner for the coldest hour, run on the file: does it return −999 or −16.3? | Git Bash or zsh set up; the project's rows counted and filtered; `rebuild.sh` | T2 | P only |
| P4 | Python and Environments | why a script and not a spreadsheet; values, loops, functions, modules; reading a traceback; conda and `environment.yml` | an LLM's script that imports a package the environment lacks: read the traceback, fix the environment, not the code | Miniforge, the `analysis` environment, a script and a module for the project, `environment.yml` (split 105/135) | T3, T4, T7 | P only |
| P5 | Git and GitHub, Alone and Together | add, commit, push; history; revert; a shared repository; fork and pull request; review | an LLM asked to "clean the data and update the README" edits several files; `git diff --stat` shows it changed `data/raw`; `git restore` | the project on GitHub; in pairs: a fork, a pull request and a review on the partner's repository | T5, T6 | P only |
| P6 | Data Visualisation | the parts of a figure, bins, channels, chart choice, misleading figures, error bars explained | an LLM's default histogram (one hump) against bins of 1 °C (two peaks); an LLM's bar chart with its axis cut | the project's first two figures (Matplotlib showcase, then the problem) | S1 | shared |
| P7 | Describing Data and Probability | checks, missing values, mean, median, spread, percentiles; conditional probability and base rates | LLM pandas code that sets the `-999` to NaN by chained assignment: under pandas 3 it changes nothing; the check counts the NaN (should be 120) | the project's data checks and summary table (pandas) | S2, S3 | shared |
| P8 | Uncertainty of a Measurement | the Gaussian, s/√N, independence, statistical and systematic uncertainty, comparing two numbers | an LLM gives the ten-year mean as 7.16 ± 0.03 °C; the spread of the ten yearly means gives ± 0.22 | the project's main numbers with an uncertainty, checked by simulation (NumPy) | S4, S5 | P only (B6 takes its first half) |
| P9 | Fitting by Gradient Descent | least squares, gradient descent, χ², Δχ² = 1, residuals, overfitting, leave one out | `DescentValley`, `LineDescent`, `LeaveOneOut`; an LLM asked "is it getting warmer?" on the yearly means, against the slope with its ± | a fit to the project's data with parameter uncertainties and residuals (SciPy) | S6 | shared, skip list (χ² details) |
| P10 | A Signal on a Background | the D⁰ peak in 91 583 candidates; signal plus background; yield, p-value, σ; look-elsewhere; blinding | `PeakValley`; an LLM's Gaussian-only fit over the whole mass range against signal plus background, compared by the pulls and with the PDG mass, 1864.84 ± 0.05 MeV | the D⁰ yield and mass with uncertainties from a blinded procedure: the selection fixed on the sidebands first (iminuit, conda-forge) | S7, S8 | P only |
| P11 | Reproducible Workflows and Tests | the chain of files, one command, delete and rebuild, Snakemake, tests with known answers, pinned environments, FAIR | an LLM's "make it reproducible" output (absolute paths, unpinned installs) run on a fresh clone | the project rebuilt by one command (`Snakefile`), one test, a pinned `environment.yml` | R1, R2, R3 (short) | P only |
| P12 | Hardware and Parallel Computing | transistors, CPU, memory, GPU, FPGA, Amdahl's law, the LHC triggers, the grid | `AmdahlLaw`, `TriggerCut`; an LLM's advice to use four processes for a cheap sum, timed: slower | the project's run time measured; one step vectorised and timed | A4, A5 | P only |
| P13 | Machine Learning: from a Threshold to a Network | baseline, threshold, perceptron, confusion matrix, hidden layer, training, train/validation/test, leakage | `PerceptronPlayground`; an LLM's frost classifier with 98 % accuracy that uses the 06:00 temperature (the label's own hour) | a classifier with a baseline, a time-ordered split and a confusion matrix (scikit-learn) | M1, M2, M3 | P only (B8 takes its first half) |
| P14 | Language Models, and How a Collaboration Checks an Analysis | next-word counts, softmax with a temperature, attention, pretraining, tuning; the review chain, blinding, cross-checks, closure tests, independent analyses, OPERA | `SoftmaxTemperature`; the same question to an LLM three times in fresh chats; an LLM asked for the source of a number, checked against the PDG | the review session: the critique of a planted-error analysis (graded); a referee report on a classmate's repository as a GitHub issue, after cloning it and running its one command (graded) | M4, C1, C2, C3 | shared |
| P15 | Project presentations | talk and oral defence | – | presentation; the referee's issue answered | C3 | – |
| P16 | Project presentations | talk and oral defence | – | presentation | C3 | – |

Why this order:

- **P2 merges Lectures 2 and 3.** Lecture 2 was "dry"; Lecture 3 worked
  but its arithmetic was skipped. The merged deck keeps what a student
  needs to read a file and to spot a broken one (missing marks, decimal
  commas, encodings, floats, checksums) and parks the base conversions and
  two's complement. With LLMs writing the parsing code, knowing why a file
  reads wrongly is worth more than converting bases by hand.
- **P3 ends shell-only** (the next-run note of 9 Nov); conda moves to P4.
- **P5 teaches collaboration as the lecturer asked on 27 Oct** (same
  repository, fork and pull request) and practises it in pairs, so that the
  P14 peer review uses tools the room already has.
- **P7 and P8 split Lecture 8**, so that uncertainty has its own week and
  the covariance algebra that lost the lecturer stays out of the main path.
- **Lecture 9 becomes P9, P11 and P12.** Fitting comes right after
  uncertainty, as it needs σ. Reproducibility moves before hardware so that
  projects rebuild by one command four weeks before the presentations and
  can be cloned and run by a referee in P14. Hardware leads into machine
  learning (GPUs) and language models.
- **P10 is new**: the method a CERN analysis is built on (a peak, its
  background, its significance, a blind procedure), on the course's own
  LHCb file. It is also where "decide the check before you see the
  result" is taught, which the LLM approach depends on.
- **P13 joins Lectures 10, 11 (first half) and 16**; **P14 joins the
  language-model half of Lecture 11 with the checking part of Lecture 14**.
  Lectures 12, 13 and 15 feed P11 and P12. The NumPy and Pandas decks stay
  parked: the seminars bring the libraries.

### 4.2 Business School, 10 weeks

**Who they are (assumed; section 12, Q2):** bachelor or master students of
business or management, no programming, school mathematics, some spreadsheet
use. After the course they will read analyses, commission them, decide on
them, and make simple ones themselves, mostly with an LLM writing the code.

**What they need, in that light:** to read a data file and its provenance;
to know why a spreadsheet result cannot be rebuilt and a script can; to read
code an LLM wrote well enough to trace one value through it; honest figures;
base rates and conditional probability; a number with its margin of error;
comparisons and when "cause" is allowed; a trend and its forecast with
uncertainty; classification as a decision with costs; what an LLM does and
how it fails; how an analysis is checked; how to write and present a result
whose claims match its numbers; personal data. They need less: the shell,
Git commands, environments, hardware, neural-network training.

**Their tools:** an LLM on a free account, a spreadsheet, and Python in a
notebook that runs in the browser (JupyterLite on the course's own Pages
site: no install, no account, nothing leaves the laptop). No terminal, no
conda, no Git commands; the notebook runs top to bottom from the raw data,
and GitHub is used through its web page if at all (section 12, Q6).

| Week | Title | Content | Live demo (and the week's machine check) | Seminar artefact | Units | Share |
|--|--|--|--|--|--|--|
| B1 | A Result and How It Is Checked | as P1 | as P1 | a notebook in the browser; a README with the question and data source; `AI_USE.md` started | A1, T1, T8 | shared (P1) |
| B2 | Data, Files and Provenance | as P2 without the bytes part | as P2 (the export) | an open data file read in the notebook, missing marks found, a provenance note | A2 | shared, skip list (P2) |
| B3 | Spreadsheets, Scripts and Reading Code | `AVERAGE` 5.78 against `AVERAGEIF` 7.16; the 65 536 rows, PHE 2020, `SEPT2`, Reinhart–Rogoff; what a script is; tracing an LLM's code value by value; a notebook against a script | an LLM writes the mean of the weather log; the room traces six hours through it by hand and finds where the `-999` goes | a traced, commented notebook that rebuilds one number from the raw file | T7, T3 (reading) | B only |
| B4 | Data Visualisation | as P6 | as P6 | two honest figures of the project data, one misleading version beside one | S1 | shared (P6) |
| B5 | Describing Data and Probability | as P7 | as P7, plus the rapid test given to an LLM as a word problem | a summary table and one conditional probability from the project data | S2, S3 | shared (P7) |
| B6 | Uncertainty and Comparisons | s/√N and the margin of error; a difference of two means; an A/B test; Simpson's paradox; when "cause" is allowed; twenty looks | an LLM asked "did the campaign work?" on two groups of unequal size, against the difference with its ± | a comparison of two groups with its uncertainty and one sentence on cause | S4 (light), S5, S8 | B only (from P8, L14) |
| B7 | Trends and Forecasts | as P9, without the χ² details | as P9 | a trend fitted to the project data with its uncertainty, one point left out | S6 | shared, skip list (P9) |
| B8 | Classification and Decisions | baseline, threshold, confusion matrix, the cost of each error, ROC, leakage; the perceptron in one slide | the leaked frost classifier of P13 | a threshold chosen by the cost of its errors | M1, M3 | B only (from P13) |
| B9 | Language Models, and How a Collaboration Checks an Analysis | as P14 | as P14 | the critique of a planted-error analysis (graded) | M4, C1, C2 | shared (P14) |
| B10 | Reporting, Reproducibility and Personal Data | a report's claims against its numbers; a notebook that runs top to bottom; FAIR; personal data and GDPR; answering a review | the same notebook run in a fresh browser tab; a report reviewed with the L14 checklist | a two-page memo, its notebook and `AI_USE.md`, reviewed by a classmate in class | R3, C3 | B only |
| exam | Presentations | talk and oral defence | – | – | C3 | – |

**Shared lectures: six** (P1 = B1, P2 = B2, P6 = B4, P7 = B5, P9 = B7,
P14 = B9). B2 and B7 skip a marked part of their physics deck, as Lecture 9
was built in two parts in 2026. **Business School only: four** (B3, B6,
B8, B10), each assembled from existing slides (Lecture 5's opening, Lecture
8, Lecture 14, Lecture 16). The seminars of the shared weeks differ: the
same examples and problem, in a browser notebook instead of a conda
environment.

If the Business School has 10 teaching weeks and the presentations must
fall inside them, B10 merges into B9's seminar and the presentations take
week 10.

### 4.3 If Tuesdays are lost again

2026 lost five of fourteen. The order in which Physics weeks fold, so that
the project and the review week stay:

1. P12 Hardware is cut to a 40-minute first part of P13 (the GPU leads into
   training).
2. P7 and P8 merge back into one week (2026's Lecture 8, without its
   covariance end).
3. P10 merges into P9 as its last third (the D⁰ peak as the second fit).
4. P2 and P3 merge (files by command).

P11 and P14 do not fold: the grade depends on them. The Business School
folds B6 into B5, then B10 into B9.

## 5. LLMs everywhere: what changes

### 5.1 What a student with an LLM can and cannot get from it

In 2027 every student can ask for pandas, a fit, a plot or a Snakefile and
get working code in seconds. Many will use coding agents (Claude Code,
Codex, Cursor) that edit the files of a repository and run them. What that
gives them: syntax, library calls, boilerplate, a first draft of an
analysis. What it does not give them: whether the question was the right
one, whether the rows were the right ones, whether the number is
plausible, whether its uncertainty is honest, and whether anyone can
rebuild it.

**Matters more now** (each with the week that teaches it):

| Skill | Why an LLM makes it matter more | Where |
|--|--|--|
| Stating the question precisely | the machine answers what was asked: "mean temperature" gives 5.78 or 7.16 depending on what the prompt said about `-999` | P1, every seminar's Predict step |
| Knowing the data | missing marks, units, decimal commas and encodings are where generated code goes wrong without an error | P2, P7 |
| Predicting the answer before running | a prediction is the cheapest check of a plausible wrong number | every seminar |
| Reading code | the student reviews code more often than they write it; tracing one value through it is the core reading skill | P4, B3 |
| Reading a diff | an agent edits many files at once; `git diff` and `git restore` are how its work is reviewed and undone | P5 |
| Uncertainty and statistics | an LLM gives a number with a ± that looks right; s/√N on correlated hours is the typical wrong one | P8–P10, B6 |
| Checks decided in advance | blinding: choose how to check before seeing the answer, or every answer will look fine | P10, P14 |
| Reproducibility and provenance | a chat answer is not a method; the analysis is the script in the repository that one command reruns, plus the log of what the tool did | P3, P11, B10 |
| Explaining a result aloud | the oral defence is where understanding shows | P15–16 |

**Matters less**, and shrinks in 2027:

- Remembering library calls: replaced by the library card at the end of
  each showcase (10 Nov), and by the LLM.
- Syntax drills and typing code line by line in seminars.
- Shell customisation (aliases, Oh My Zsh, prompt themes): already parked.
- Base conversions and binary arithmetic (Lecture 3): parked.
- Git internals (blobs, trees): already in For the Curious.
- Writing argument parsers, plotting style and other boilerplate by hand.

**Does not shrink**: the command line and Git. Coding agents run in a
terminal and change files in a repository; a student who cannot read a
diff or restore a file cannot supervise one.

### 5.2 The machine check: one per lecture

Each lecture, right after the idea is derived by hand, has a block of two
to four slides, about 10 minutes:

1. **The prompt**, verbatim, as a student would write it, on the week's
   file.
2. **The answer**, typed live in the lecturer's LLM (class `live`), with a
   recorded run on the slide as a fallback: the date and the tool are on
   the slide.
3. **The check**: the number the lecture computed by hand beside the
   machine's number, and the check that separates them (a count, a known
   answer, five rows by hand, a unit, a plot).
4. **The CERN practice** that does the same check in a collaboration, in
   one line.

The point of the block is the check, not the failure. LLMs change between
now and the autumn; if the live answer is right, the check confirms it and
the block still teaches the check. If a failure no longer appears, the
recorded run of an earlier model shows it, and the lecturer says so.

**Rule for the builder:** every prompt below is run on a real LLM when its
lecture is built, and the slide shows that run's real output with its date.
The column "Failure to expect" lists what the file makes likely; it is not
a transcript and must not be shown as one.

| Week | Prompt (to be run live) | Failure to expect (to confirm when built) | The check | CERN practice named |
|--|--|--|--|--|
| P1 | "Here is weather.csv. What is the mean temperature?" | 5.78 with the 120 `-999` counted, or 7.16 with them dropped and not said | rows used: 87 672 or 87 552? ask which rows it left out | two experiments, ATLAS and CMS, built to check each other |
| P2 | the 11 lines of `weather_daily_export.csv`: "What is the mean temperature and how many days are there?" | the decimal comma read as text or as a separator; the line `;mean;7,97` counted as a day (the mean stays 7.97, the count becomes 10) | count the days by eye: 9 | a CERN Open Data record: DOI, size and checksum of each file |
| P3 | "A shell command for the coldest hour in weather.csv" | `sort` without `-n`, or the `-999` row returned as the coldest | the known answer: 2025-01-07T05:00, −16.3 °C | every selection written in the analysis note, nothing done by hand |
| P4 | "Python for the coldest hour in weather.csv" | `import pandas` in an environment without pandas; `-999` returned | run it in the project's environment; read the traceback; trace six hours by hand | each analysis records the software release it ran on |
| P5 | to an agent: "clean the data and update the README" | it rewrites `data/raw/weather.csv` in place | `git diff --stat`; `data/raw` must not change; `git restore` | code review before a change enters the collaboration's software |
| P6 | "Plot the distribution of the temperatures. Is it bimodal?" | a default histogram of about ten bins, one hump, "no" | bins of 1 °C: peaks at −1 to 0 °C and 11 to 12 °C | public plots are approved by the working group; "Preliminary" until then |
| P7 | "Replace -999 with NaN in the temperature column and give the mean" | chained assignment, which under pandas 3 (copy-on-write) changes nothing; the mean stays 5.78 | count the NaN after the step: 120 | data-quality flags: runs marked good or bad before analysis |
| P8 | "The mean temperature of the ten years with its uncertainty" | 7.16 ± 0.03 °C: s = 8.85 °C over √87 552, as if every hour were independent | the ten yearly means: s = 0.70 °C, s/√10 = 0.22 °C | statistical and systematic uncertainties quoted separately; systematic variations |
| P9 | "Fit a linear trend to the yearly means. Is it getting warmer or colder?" | a slope with no uncertainty, or a trend claimed from −0.056 °C a year | Δχ² = 1 for the ±; leave 2025 out: +0.22 ± 0.90 per decade | pulls and toy studies: the fit run on many simulated samples |
| P10 | "Fit the D0 mass peak in D0_KPi.csv" | one Gaussian over 1766–2454 MeV with no background: the width too large, no yield | the sidebands show the background; the pulls; the mass against the PDG value 1864.84 ± 0.05 MeV | blinding: the signal region opened only after the method is reviewed; 5σ and the look-elsewhere effect |
| P11 | "Make this analysis reproducible" | absolute paths, unpinned `pip install`, a call removed from a newer library | clone fresh, create the environment from the file, delete `results/`, run the one command | analysis preservation (CERN Analysis Preservation, REANA) |
| P12 | "Make this sum faster with multiprocessing" | four processes, slower than one for a cheap sum | time both | trigger time budgets; LHCb's first trigger level on GPUs since 2022 |
| P13 | "Predict frost tonight from weather.csv and report the accuracy" | a feature from 06:00, the hour of the label: about 98 % | the never-frost baseline; features from 18:00 only; a split by date | overtraining checks: training and test samples kept apart |
| P14 | the P1 question three times, in three new chats; "what is the source of the D0 mass?" | three different answers; a reference that does not exist | compare the three; look the source up (PDG) | the review chain, and OPERA (2011–12): published, checked by others, a loose fibre connector found |

B-only weeks: B3 traces the P1 answer; B6 asks "did the campaign work?" on
two groups of unequal size (the check: the difference with its ±, then the
groups split by a confounder); B8 reuses P13; B10 asks for a summary of a
result and checks each sentence against the numbers.

Slide rule (an exception to "no library calls on a slide", proposed):
the LLM's code may appear on a machine-check slide as the artefact being
checked. The check itself is plain arithmetic or a count, so the lecture
still teaches no API.

### 5.3 Seminars

The 10 Nov shape stays (set up, showcase, problem in pairs, show and
discuss). Four additions:

1. **The LLM in the showcase.** One showcase example a week is asked of
   the lecturer's LLM live, and the room compares it with the page's
   version: **Ask the room:** which of the two do you trust, and what would
   you check first?
2. **A check log in every hand-in.** The Hand-in step names the checks done,
   three lines: the prediction, the check, its number. The same three lines
   go into the project's `AI_USE.md` when the tool was used on the project.
3. **Planted-error problems** in three seminars (P7, P10, P14; B5, B9): the
   page carries an analysis that an LLM wrote for the course's data, with
   errors left in or added (the `-999` in a mean, the chained assignment, a
   Gaussian without background, a standard error on correlated hours, a
   leaked feature, a cut axis, a claim larger than its numbers). Pairs find
   them with any tools; for each error they write the check that exposes it
   and its number. The planted errors and their answers stay off the public
   page until after the session (a folded block written in the session's
   own build, or a printout: section 12, Q7).
4. **"Your project" at the end of every seminar** (the 9 Nov plan that
   never ran): the week's step on the student's own data, 15–20 min.

Unchanged: everything in class, no homework; nothing handed out but the
page; conda-forge only for Physics; one library a week.

### 5.4 The course's policy on LLMs (to be stated on slide 1 of P1 and in the workbook)

1. Use them: in seminars and in the project, LLMs and coding agents are
   allowed and expected.
2. Say where: every repository has `AI_USE.md`, one line per use (date,
   tool, what for, what was checked and how). It is graded for its checks,
   not for how little the tool was used.
3. You answer for every line: any number, figure or function in the
   project may be asked about in the oral defence. A result its author
   cannot explain does not count.
4. The method is the script, not the chat: results come from code in the
   repository that one command reruns.
5. Never paste personal data, another student's work, or grades into an
   LLM.
6. Free tools are enough: no task needs a paid account (9 Nov); a student
   without one pairs with a neighbour.

### 5.5 CERN practice as the model, week by week

The P14 lecture puts the pieces together; each earlier week has named one.
What the lecture says, kept to what is documented:

- **The analysis note**: every selection, fit and check written down with
  the code, before review.
- **Internal review**: the physics working group, then a small review
  committee of members who did not do the analysis, then the whole
  collaboration. The names differ: CMS calls them the Analysis Review
  Committee and the Collaboration-Wide Review; ATLAS an editorial board;
  LHCb a review committee and two circulations to the collaboration. To be
  checked against each collaboration's public documents before a slide
  names them.
- **Blinding**: the signal region or the result is hidden until the
  method is fixed and reviewed.
- **Cross-checks and independent analyses**: a second person or team
  repeats a result with other code; ATLAS and CMS exist as a pair.
- **Closure tests**: the method run on simulation with a known answer must
  return it.
- **Approved plots and the "Preliminary" label.**
- **Two cases**: OPERA, 2011–12 (neutrinos 60 ns early; a loose fibre-optic
  connector), and the 750 GeV diphoton excess of ATLAS and CMS, reported in
  December 2015, gone in the 2016 data.

The mapping to an LLM's work: the prompt and the output are the analysis
note (`AI_USE.md`); the student is the review committee; the prediction and
the planned checks are the blinding; the second method is the cross-check;
the known-answer test is the closure test; the peer review in P14 is the
collaboration review.

## 6. Assessment

### 6.1 Physics (proposed; the draft description says 100 % project)

| Part | Weight | When | What is graded |
|--|--|--|--|
| Project | 50 % | weeks 15–16 | the repository (one command rebuilds every number and figure; `data/raw` untouched; README; `environment.yml`; one test), a one-page report with figures and numbers with uncertainties, `AI_USE.md` with its checks, the short video of the draft description |
| Presentation and oral defence | 30 % | weeks 15–16 | a 6-minute talk; 6 minutes of questions: the lecturer picks one number and asks how it was checked, one function to explain, and one change to predict before it is run live (a bin width, a cut, a year left out) |
| Review work | 20 % | week 14 | the critique of the planted-error analysis (10 %); the referee report on a classmate's repository after cloning it and running its one command, as a GitHub issue with the 12-question checklist of L14 (10 %) |

The referee issue is answered by the author before the presentation; how
it was answered counts in the project part.

### 6.2 Business School (proposed)

| Part | Weight | What |
|--|--|--|
| Memo | 50 % | a two-page memo on a question about open data: one figure, one number with its uncertainty, the checks done; the notebook runs top to bottom from the raw data; `AI_USE.md` |
| Critique | 20 % | the planted-error analysis in week 9 |
| Presentation and oral defence | 30 % | as Physics, without the live code change; instead one claim of the memo defended against its numbers |

## 7. What changes against 2026

| 2026 | 2027 Physics | 2027 Business School | Change |
|--|--|--|--|
| L01 Orientation (no seminar) | P1, with a seminar | B1 | kept; machine check and LLM policy added; Seminar 1 moves to week 1 |
| L02 Introduction to Data + S1 | P2 | B2 | merged with L03; the editing drill shrinks to the seminar |
| L03 How Computers Work + S3 | P2 | (skipped) | merged; base conversions and two's complement parked |
| L04 Command Line + S4 | P3 | – | kept; ends shell-only; conda to P4 |
| L05 Python + S5 | P4 | B3 (opening and reading) | kept; tracebacks and reading code in, classes out |
| L06 Git + S6 | P5 | – | kept; fork, pull request and review practised in pairs |
| L07 Visualisation + S7 | P6 | B4 | kept |
| L08 Data Quality and Uncertainty + S8 | P7 + P8 | B5 + B6 | split; covariance algebra off the main path |
| L09 Hardware, Fitting, Reproducibility + S9 | P9, P11, P12 | B7 | split in three, each with its seminar; S9 (Snakemake) goes to P11 |
| – | P10 | – | new: signal on background, significance, blinding |
| L10 Perceptron, L16 ML | P13 | B8 | merged |
| L11 Neurons to LLMs | P13 (networks), P14 (LLMs) | B9 | split between two weeks |
| L12 Code That Lasts, L13 Workflows | P11 | B10 (part) | merged; venv and pip replaced by conda |
| L14 Concepts of Data Analysis | P10, P14, P11 | B6, B9, B10 | spread over the weeks that use it |
| L15 Computing Infrastructure | P12 | – | merged with hardware |
| parked NumPy, Pandas decks | – | – | stay parked; the seminars bring the libraries |
| assessment 100 % project | 50 / 30 / 20 | 50 / 20 / 30 | proposed |

Decks to build or rework for 2027: 14 Physics decks (six of them shared)
and 4 Business School decks: 18 in all. Every deck follows rule 17
(schematic slides, words in the lecture notes), which Lectures 1–8 do not
yet follow.

## 8. Building order (for the later session)

1. The owner's choices on section 12.
2. The policy text, `AI_USE.md` template and the seminar recipe changes
   (5.3), since every week uses them.
3. The shared decks first (P1, P2, P6, P7, P9, P14), then the rest in
   teaching order; each machine check run and recorded when its deck is
   built.
4. JupyterLite on the course site for the Business School seminars, tested
   on the open data hosts the pages use (fetching from a browser needs the
   host to allow it).
5. The 2D interactive engine of the presentation_tools plan (8 Dec) before
   new demos are written, if the owner schedules it.

## 9. Goals, non-goals

- **Goals:** one pool, two tracks; one week per idea, inside the timing
  band; the project moving forward in every seminar; a student who can
  check an LLM's analysis and say how they checked it; the CERN way of
  checking a result taught as a method, not as history.
- **Non-goals:** a lecture on prompt techniques; teaching a particular LLM
  product; banning or detecting LLM use.
- **Anti-goals:** an invented transcript shown as a real run; a failure
  staged as if it were typical when the current model gets it right; a
  check the student cannot do without another LLM.

## 10. Decisions taken in this plan

1. **One pool, two tracks, one repository** (replaces "different content,
   other URL").
2. **Lecture 9 split in three** (the owner, 8 Dec), and reproducibility
   placed before hardware so projects rebuild four weeks before the
   presentations.
3. **Lectures 2 and 3 merged**, to make room for P10 and keep 14 teaching
   weeks. The alternative (keep them apart, drop P10) is question Q4.
4. **P10 added**: the signal on a background, significance and blinding on
   `D0_KPi.csv`. The data set is introduced on its own slides in that deck.
5. **LLMs as a thread** (a machine check per lecture, checks in every
   hand-in, planted-error problems, two lectures that teach the mechanism
   and the review practice), not one lecture.
6. **Prompts are run live and recorded with their date when each deck is
   built**; the failures listed here are expectations only.
7. **A review week (P14) with a peer review that clones and reruns a
   classmate's repository**, in class.
8. **Business School seminars in a browser notebook (JupyterLite)**, no
   installs, Python at reading level.
9. **The weather station stays the running example**, `D0_KPi.csv` the
   physics one (P10, P12, P13), each introduced in the deck that uses it.
10. **One exception to "no library calls on a slide"**: an LLM's code shown
    as the thing being checked.

## 11. What the owner chooses first

The order of each run sheet (4.1, 4.2) and the decisions above. No lecture
work starts before that.

## 12. Open questions for the owner

1. **The "Shared" description**: the untracked draft has a course in two
   parts, weeks 1–5 yours and 6–14 by another lecturer. Does it still
   apply in 2027, and to which faculty? If it does, Physics weeks 1–5 would
   have to hold P1–P14's essentials, which this plan does not cover.
2. **Business School**: how many weeks (10 teaching, or 9 plus
   presentations), how many contact hours a week, bachelor or master, which
   programme, English or Lithuanian, and whether students bring laptops.
3. **Assessment**: may the Physics course move from 100 % project to
   project 50, defence 30, review work 20? The draft description (not yet
   read by you) would change with it.
4. **P2 merge against P10**: merge Lectures 2 and 3 and add the signal on
   a background week (this plan), or keep Data and Bytes as two weeks and
   leave significance and blinding to a part of P9 and P14?
5. **LLM policy strictness**: is "allowed and expected, logged in
   `AI_USE.md`, defended orally" what you want, or should some work (the
   critique) be done without LLMs?
6. **Business School tools**: JupyterLite in the browser, Google Colab, or
   the same Miniforge installs as Physics? And GitHub: web page only, or
   not at all?
7. **Planted-error pages**: the workbook is public. Hide the answers in a
   folded block (students can open it), print the planted analysis, or keep
   the critique page unpublished until the session?
8. **Lectures 10–16 as drafts**: the plan reuses their slides in P11–P14
   and B6–B10. Should the all-decks page keep listing them in their 2026
   form until the 2027 decks replace them?
9. **One site or two**: the Business School course as a second landing page
   on the same site (`<site>/bs/`), or another URL from the same
   repository?
10. **Hardware week**: students asked for hardware in 2026. Keep it as a
    full Physics week (P12), or fold it first when a Tuesday is lost
    (4.3)?
