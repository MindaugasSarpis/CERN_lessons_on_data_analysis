# Curriculum 2027: one pool of topics, two tracks, and the course in a time of LLMs

Date: 13 December 2026. Status: **a proposal for the owner**. Nothing in a
deck, seminar page or `decks.json` changes until he has chosen the order
(section 11). A later session builds the lectures.

## 0. Read this first

1. **One pool larger than both tracks** (the owner, 13 Dec: "captures even
   more than I can deliver"): 30 core units, 10 hardware units and 48
   extended units (section 3). Two tracks are drawn from it. Physics
   Faculty: 16 weeks, 14 teaching and 2 of project presentations. Business
   School: 10 weeks, presentations in the exam session; a draft for the
   owner to adapt.
2. **A real data set of its own in every lecture**, introduced there (the
   owner, 13 Dec): the Vilnius station record, a Lithuanian statistics
   export, a web server's log, Mauna Loa CO₂, the Palmer penguins,
   Rutherford and Geiger's counts, LHCb record 401, ATLAS record 328 and
   others (4.0). The generated `weather.csv` leaves the lectures.
3. **Hardware thoroughly, with CERN links** (the owner, 13 Dec): P2 "How a
   Computer Works" (bytes, transistor, CPU, memory and storage, operating
   system) and P12 "From a Laptop to the Grid" (networks, GPU/FPGA/ASIC,
   triggers, parallel computing, the WLCG, future hardware). Every week has
   a CERN link with its address (4.4).
4. **Lecture 9 of 2026 is split**: fitting (P9), reproducibility (P11),
   hardware (P2, P12). Orientation and data share week 1. One new week, P10:
   a signal on a background, significance, blinding and how a collaboration
   checks a result, on `D0_KPi.csv`.
5. **Six lectures are shared** by both tracks (P1, P2, P6, P7, P9, P14);
   three with a skip list for the Business School. Four lectures are its
   own.
6. **LLMs run through every week**, not one extra lecture: a recorded
   machine check on each lecture's own file (the machine's number beside
   the one derived by hand, and the check that tells them apart); the same
   prompt live in the seminar; checks named in every hand-in; planted-error
   problems; an LLM measured like an instrument (efficiency, fake rate,
   spread over five runs); what an LLM is in P1, how it works in P14;
   prompting taught as writing a specification.
7. **CERN's way of checking a result** (analysis note, review, blinding,
   cross-checks, closure tests, independent analyses) is the model for
   checking an LLM's work; one practice named each week, the synthesis in
   P10.
8. **Assessment stays 100 % project** (the owner, 13 Dec: "100% project is
   good, less work for me"). The questions after each talk and `AI_USE.md`
   are read as part of it; nothing else is graded.
9. **Section 13** checks the whole course for consistency and flow (load per
   week, threads across weeks, the house rules, the facts, the old decks);
   **section 14** ranks what to add.
10. Open questions in section 12. Blocking: does the "Shared" description
    (weeks 6–14 by another lecturer) still apply; the Business School's
    weeks, hours and audience; the data sets.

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
- 13 Dec, during this plan: "make sure the curriculum is good and captures
  even more than I can deliver, I will then adapt to level of business
  school"; "100% project is good, less work for me"; "do a check for
  consistency and flow for the entire course, and give me suggestions of
  what to add"; "reintroduce the file every lecture and use separate
  datasets, not only the weather one"; "I would like to be thorough, with
  computer components, hardware, with everything else. Can also have links
  to CERN".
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
| A1 | What a result needs | two answers from one file; a number, its ±, how it was made; the four aims; what an LLM is (three slides); the course's LLM policy | – | the Vilnius station record (GHCN-Daily) | none | L01 | P1, B1 |
| A2 | Data and metadata | variables and units, missing marks, CSV and spreadsheet exports, provenance, licences, open-data portals, a one-page data plan | A1 | the Vilnius record; a Lithuanian statistics export; CERN Open Data | none | L02 | P1, B1 |
| A3 | Numbers and text as bytes | integers, floats (0.1), UTF-8 and Windows-1257 (`bytes_*.txt`), file formats, compression, checksums | A2 | the bytes of a CSV line; a ROOT file against a CSV (`MasterclassData.root` is in the repository) | none | L03 (drills cut) | P2, B3 (short) |
| A4 | Hardware (summary) | see H1–H10 | – | – | – | – | – |
| A5 | Computing at scale (summary) | see H7–H9 | – | – | – | – | – |

### H · Computers and hardware, thoroughly (the owner, 13 Dec: "I would like to be thorough, with computer components, hardware")

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| H1 | Transistors and chips | the transistor as a switch, logic gates, an adder built from gates, how chips are made (lithography, EUV), transistor counts over fifty years, power per operation | A3 | `viz_hardware_transistors.svg`; Branch Education and ASML clips (L09); Timepix and Medipix, pixel chips designed at CERN | none | L09 part 1 | P2, B3 (short) |
| H2 | Inside the CPU | instructions, the clock, fetch–decode–execute, a pipeline, branch prediction, cores; a line of Python down to machine instructions | H1, A3 | a sum of eight numbers traced instruction by instruction | reading | L03, L09 | P2 |
| H3 | Memory and storage | registers, caches, RAM, SSD, hard disk, tape; latency from nanoseconds to minutes; why reading a file row by row is slow | H2 | `MemoryScale` (L09); the CERN Tape Archive and EOS disk storage at the CERN Data Centre (numbers *to research*) | none | L09 | P2, B3 |
| H4 | The operating system | processes, memory per process, files and the file system, permissions, the scheduler; what a shell is for (leads into P3) | H2, H3 | a laptop's process list; one file's path from the editor to the disk | reading | L03 terminal part, L04 | P2 (end), P3 (start) |
| H5 | Networks | packets, bandwidth and latency, the internet and the web; the web proposed at CERN in 1989 (info.cern.ch); data leaving a detector over optical links; White Rabbit timing, developed at CERN | H3 | a download timed; the LHC's 40 MHz bunch crossings against the bandwidth to disk | none | new | P12, B3 (short) |
| H6 | Accelerators: GPU, FPGA, ASIC | many simple cores against few complex ones; programmable logic; custom chips; which chip for which work; the LHC triggers: hardware first levels at ATLAS and CMS (FPGAs, ASICs), LHCb's first level on GPUs since 2022 (Allen) | H2 | `PairSum`, `TriggerCut` on `D0_KPi.csv` (pT > 6000 MeV/c keeps 4 %, loses 89 % of the D⁰) | none | L09 part 1 | P12 |
| H7 | Parallel computing | work that splits and work that does not; Amdahl's law (p = 95 %: 7.74 on 12 cores, at most 20); processes and threads; vectorising; timing and its noise | H6, T3 | `AmdahlLaw`; a sum timed as a loop, vectorised, on four processes | writing | L09, L15 | P12 |
| H8 | From a laptop to the grid | batch systems (HTCondor at CERN), a data centre's power and cooling, the Worldwide LHC Computing Grid and its tiers, cloud computing, what a job costs | H7 | the CERN Data Centre and WLCG (videos in `videos/manifest.toml`; numbers *to research*) | none | L09, L15 | P12 |
| H9 | Software at CERN scale | shared software areas (CVMFS), containers, ROOT and Geant4, open data and open hardware (CERN Open Hardware Licence) | H8, T4 | `MasterclassData.root` read with `uproot` | reading | L15 | P12, P11 (part) |
| H10 | Future hardware | quantum computing (the Google Willow clip of L09), neuromorphic and analogue chips, energy limits; CERN's Quantum Technology Initiative | H1 | – | none | L09 | P12 (end), B3 (end, optional) |

### T · Tools

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| T1 | Editor, Markdown, project folder | VS Code, a README, `data/raw` kept unchanged | – | the weather project | none | L02 end, S1 | P1, B1 seminars |
| T2 | The command line | shell, paths, pipes, `grep`, `sort`, `wc`, `awk`, a script, exit status, `rebuild.sh` | A2 | the busiest hour of a web server's log by `cut \| sort \| uniq -c` | writing | L04 | P3 |
| T3 | Python | values, types, loops, functions, modules, reading a traceback, the working directory | A2 | Mauna Loa CO₂: the rise per decade in plain Python | writing (P), reading (B) | L05 | P4, B3 |
| T4 | Environments and packages | conda, `environment.yml`, versions, pins | T2, T3 | the `analysis` environment | writing | L04, L05, L12 | P4, P11 |
| T5 | Git alone | add, commit, push, history, `diff`, revert | T2 | `weather-project` ("who changed the mean?") | writing | L06 | P5 |
| T6 | Git together and code review | a shared repository, fork and pull request, review, issues | T5 | a pull request on a partner's repository | writing | L06 *Working Together* | P5, P14 seminar |
| T7 | Spreadsheets and scripts | `AVERAGE` against `AVERAGEIF` over a column with a missing mark, the 65 536-row limit, PHE 2020, `SEPT2`, Reinhart–Rogoff | A2 | the P2 statistics export in a spreadsheet | none | L05 opening | B3, P4 opening |
| T8 | A notebook in the browser | JupyterLite (Pyodide): no install, runs on the laptop | – | the week's open data | reading | new | B seminars |

### S · Statistics

| Id | Unit | Content | Needs | Anchor | Code | Reuses | Tracks |
|--|--|--|--|--|--|--|--|
| S1 | Visualisation | the parts of a figure, channels, bins, chart choice, misleading figures, the error-bar explainer | A2 | the histogram of 87 552 hours (two peaks, the mean in the dip) | none | L07 | P6, B4 |
| S2 | Data quality and descriptive statistics | checks, missing values (why missing; dropped against filled), mean, median, standard deviation, percentiles | A2, S1 | Palmer penguins (344 rows, `NA`) | reading | L08 first part | P7, B5 |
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
| C1 | How a collaboration checks a result | the analysis note, working group, review committee, collaboration review, journal; blinding; cross-checks; closure tests; independent analyses; OPERA 2011–12 | S6 (P), S4 (B) | `D0_KPi.csv`; the 750 GeV excess; OPERA | none | L14 | P10, B9; one practice a week in all others |
| C2 | Checking an LLM's analysis | specify the question, predict, a known answer, five rows by hand, an independent second method, read the diff, log the use | A1 | every course file | reading | L11, L14 AI sections | a thread in every week; P14, B9 |
| C3 | Communicating a result | one figure, one number with its ±, a claim no larger than the numbers, the report, the talk, answering a review | S1, S4 | "A Report, Reviewed" (L14) | none | L14 | P14–16, B10 |

The core units are each used by at least one track. Only in Physics: H2,
H6, H7, H9, T2, T4, T5, T6, S7, M2, R1, R2. Only in the Business School: T8. T7 is a
Business School lecture and a few slides at the start of P4.

### X · Extended pool: more than either track can deliver

None of these is in a run sheet. Each can replace or extend a week ("Swap
into"), become a For the Curious part, a seminar's optional problem, or a
student's project topic. Numbers in the anchors are from the course files
unless a source is named; those marked *to compute* are not yet worked out.

**Data and computing**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X1 | Columnar and binary formats | Parquet, HDF5, ROOT; size and read time against CSV; reading ROOT with `uproot` | A3, T3 | `D0_KPi.csv` (3.9 MB as text) as Parquet, *to compute*; `MasterclassData.root` in the repository | writing | P2, P12 |
| X2 | Databases and SQL | tables, keys, joins, `GROUP BY`; DuckDB querying a CSV in place | A2 | monthly means of the Vilnius record by one SQL query | reading/writing | P7, B5 |
| X3 | Data from the web | HTTP, an API, JSON, rate limits, terms of use | T3 | Open-Meteo archive (CC BY 4.0), NOAA GHCN-Daily | writing | P4, B2 |
| X4 | Regular expressions | patterns, `grep -E`, Python `re` | T2 | the timestamps of the P3 web log; parked L04 slides | writing | P3 |
| X5 | Notebooks and hidden state | Jupyter, execution order, from a notebook to a script | T3 | a notebook whose cells run out of order give another mean | writing | P4, B3 |
| X6 | Containers | Docker and Apptainer; CVMFS, the software area every CERN job reads | T4, R1 | the weather project in a container | writing | P11, P12 |
| X7 | Continuous integration | GitHub Actions rebuilding and testing on every push (the course site is deployed this way) | R2, T5 | the project's `rebuild.sh` as a workflow | writing | P11 |
| X8 | Coding agents in a repository | what an agent does (reads files, runs commands, edits), branches, permissions, secrets, its diff reviewed, tests as the guard | T5, R2 | an agent asked to add a figure to the weather project; its diff read line by line | writing | P5, P11, P14 |
| X9 | Research software practice | code review, style and linters, refactoring, packaging, versioned releases, a DOI from Zenodo | R2 | `weather.py` as a package with a release | writing | P11 |

**Statistics**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X10 | Probability distributions | binomial, Poisson (√n in a histogram bin), exponential, Gaussian; the central limit theorem by simulation | S3 | counts per mass bin of the D⁰ peak; decay times in `TAU` | reading | P8 |
| X11 | Likelihood | maximum likelihood, an unbinned fit, −2 ln L and χ² | S6, X10 | the D⁰ lifetime from `TAU` (PDG 0.410 ps; the file's median is 0.272 ps, so the selection shapes the distribution); parked `09_for_the_curious.md` | reading/writing | P10 |
| X12 | Monte Carlo and the bootstrap | simulation, toy experiments, resampling for an uncertainty | S4 | the bootstrap of the ten yearly means against s/√10 = 0.22 °C | writing | P8 |
| X13 | Intervals and limits | confidence intervals, an upper limit when nothing is seen, the idea of CLs | S7 | a narrow bump searched for in the D⁰ sidebands | reading | P10 |
| X14 | Systematic uncertainties | sources, varying a choice, nuisance parameters | S4, S6 | the D⁰ yield with another fit range and background shape; a station moved | reading | P8, P10 |
| X15 | Efficiency and acceptance | what a selection keeps, correcting a measured distribution | S7 | the trigger cut of P12: pT > 6000 MeV/c keeps 4 %, loses 89 % of the D⁰ | reading | P10, P12 |
| X16 | Bayesian inference | prior, likelihood, posterior, credible intervals | S3 | the rapid test (0.5 % prior, 0.40 after a positive) as Bayes' theorem | none/reading | P7, P8, B5 |
| X17 | Time series | trend, season, autocorrelation, smoothing, a forecast and its error | S4 | the Vilnius daily record: the year's cycle; why neighbouring days are not independent | reading | P8, P9, B7 |
| X18 | Experimental design and sampling | populations and samples, selection bias, randomisation, sample size and power, preregistration | S4 | an A/B test sized for a given effect | none | B6, P10 |
| X19 | Multivariate data | correlation matrix, principal components | S2 | the four columns of `D0_KPi.csv` (τ and log χ²_IP: r = 0.35, the L07 corner plot) | reading | P13 |

**Models**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X20 | Decision trees and boosted trees | splits, depth, boosted decision trees as used in HEP selections | M1, M3 | D⁰ peak against sideband background using `PT`, `TAU`, `IPCHI2` | reading | P13 |
| X21 | Unsupervised learning | k-means, anomaly detection | M1 | values NOAA flagged in the Vilnius record, found without the flags | reading | P13 |
| X22 | Regression and regularisation | many features, ridge, cross-validation | S6, M3 | humidity from temperature, hour and month | reading | P9, P13, B7 |
| X23 | Fairness, bias, interpretability | whose errors, feature importance, explanations | M3 | UCI Adult income data | none | B8, P13 |
| X24 | Simulation in particle physics | event generators, detector simulation, reweighting simulation to data | S7 | CERN Open Data simulated records (ATLAS record 328, used in L02) | none | P10 |

**LLMs**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X25 | An LLM measured like an instrument | a labelled set, efficiency and fake rate, repeated runs and their spread, calibration, as for a detector | S4, M3 | the Vilnius record's values with NOAA's quality flags as the truth; the LLM flags suspect values; its efficiency and fake rate counted over five runs | writing | P14, B9 |
| X26 | LLMs through an API | a script that calls a model, structured output, temperature, tokens and cost, every call logged | T3, M4 | the X25 measurement as a script | writing | P14 |
| X27 | How LLMs fail | invented references and functions, agreeing when pushed, different answers to one prompt, outdated library calls, context limits, instructions hidden in a file | M4 | course files; a CSV with an instruction in a comment line | none | P14, B9 |
| X28 | LLMs, privacy, licences and cost | what is sent where, institutional rules, licences of generated code, energy per query (*to research*) | M4, R3 | – | none | P14, B10 |

**Communicating and working together**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X29 | Scientific writing | the structure of a paper or report, captions, an abstract, writing with an LLM and checking each sentence | C3 | the project report | none | P14, B10 |
| X30 | Reading a paper critically | the claim, its uncertainty, its check; the replication crisis (Open Science Collaboration 2015: 36 % of 100 replications significant, against 97 % of the original studies) | S4, S8 | an LHCb paper using record 401's decay; a business report | none | P10, B6 |
| X31 | Presenting a result | a talk, a figure for a talk against one for a paper, answering questions | S1, C3 | the presentations of P15–16 | none | P14, B10 |
| X32 | Collaboration at scale | how a collaboration of thousands organises: authorship lists, conventions, internal software, open data policy | C1 | the LHCb and ATLAS author lists of record 401's paper (*to look up*) | none | P1, P14 |

**Business-oriented**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X33 | Metrics and dashboards | defining a KPI, Goodhart's law, a dashboard that misleads | S1, S2 | a weather dashboard with a cut axis and a cherry-picked range (L07 pairs) | none | B4, B5 |
| X34 | Decisions under uncertainty | expected value, the cost of errors, risk, a decision from a forecast with its ± | S4, M3 | frost protection: cover the plants or not, given the classifier's errors | none | B7, B8 |
| X35 | Spreadsheet modelling done right | inputs on one sheet, formulas checked, versions; when a spreadsheet is enough | T7 | the weather export in a spreadsheet | none | B3 |

**Added after the independent review**

| Id | Unit | Content | Needs | Anchor | Code | Swap into |
|--|--|--|--|--|--|--|
| X36 | Several predictors | regression with several inputs; reading a coefficient; a coefficient that changes when another input is added | S6 | Vilnius temperature from humidity, wind and day of year (Open-Meteo); a business data set | reading | B7, P9 |
| X37 | Propagating an uncertainty | through a sum, a product, a function; by hand before simulation | S4 | cτ = 0.41 ps × c ≈ 123 µm from `TAU`; a wind-chill formula | reading | P8 (in) |
| X38 | Orders of magnitude, units, significant figures | estimates before computing; how many digits an uncertainty allows | A1 | rows × bytes per row against a file's size; 40 MHz of bunch crossings | none | every machine check |
| X39 | Missing data | why values are missing (at random or not), dropping against filling, the bias each brings | S2 | the 2026 log: 7.160 °C dropped, 7.174 °C filled; penguins without sex | reading | P7 (in) |
| X40 | Calibration and resolution | a scale set against a known value; a width that is the detector's, not nature's | S7 | the D⁰ peak's position against PDG, its width about 8 MeV; a weather sensor changed | reading | P10 (in) |
| X41 | Timestamps | time zones, daylight saving, leap days, a parser that guesses | A2 | the P3 log's `-0400` offsets; days counted in a year | reading | P3 |
| X42 | Joining and reshaping tables | tidy data, merge, wide and long | S2 | Vilnius station joined to Open-Meteo by date | writing | P7, B5 |
| X43 | Causal designs and survey sampling | difference-in-differences; sampling weights and non-response | S5 | Eurostat HICP around Lithuania's euro switch in 2015 against Latvia (*verify*); the European Social Survey | none | B6 |
| X44 | Spotting fabricated data | Benford's law; values too evenly spread; the 2021 Data Colada analysis of an insurance field study | S2 | the published analysis (*verify* details) | none | P10, B6 |
| X45 | Keys and passwords out of repositories | an API key pushed to GitHub; secret scanning; `.gitignore` and environment variables | T5 | – | writing | P5, P14 |
| X46 | A method for debugging | read the error, reduce to the smallest case, one change at a time | T3 | an LLM's broken script | writing | P4 |
| X47 | Floating-point numerics | summation order, float32 against float64, a one-pass variance that goes wrong | A3 | a column of temperatures summed in two orders | writing | P2 (For the Curious) |
| X48 | Maps | coordinates, projections, a map that misleads by area | S1 | GHCN station coordinates of the Baltic stations | reading | P6 |

In all: 30 core units (A1–A3, T, S, M, R, C), 10 hardware units (H1–H10)
and 48 extended units (X1–X48).

## 4. The two tracks

Legend in the run sheets: **shared** = one deck serves both tracks;
**shared, skip list** = one deck, the Business School skips a marked part;
**P only**, **B only**. The seminar artefact is what a student has at the
end of the session, in their own project folder or repository.

### 4.0 Data sets: one real file per lecture, introduced in that lecture

**Decided (the owner, 13 Dec 2026):** "reintroduce the file every lecture
and use separate datasets, not only the weather one". This replaces "one
project, the weather station" for the lectures. Each deck introduces its
file on its own slide before the first number (the rule of 1 Dec): what it
is, who made it, its address and licence, its columns and size, and how it
marks what it does not know.

Two consequences:

- **The generated `weather.csv` leaves the lectures.** `weather_files.py`
  generates it ("generated, not measured"), and CLAUDE.md forbids saying so
  on a slide, so the course cannot teach provenance on it honestly. The
  real Vilnius station record (GHCN-Daily, already used by Seminars 8 and 9)
  takes its place where weather is the best example. The 2026 decks keep
  their numbers; nothing is deleted.
- **A thread across the files replaces the `-999` thread**: how each file
  marks what it does not know (quality flags, tenths of a degree, a decimal
  comma, a `-9.99`, an `NA`, a `-999`). Each lecture's machine check is
  built on its own file's mark.

All candidates below are open and at a public address. Rows marked
*verify* need the address, licence, size and numbers checked on the day the
deck is built; numbers without the mark come from the repository.

| Week | Data set | Source, licence | Size | What it marks or hides (the machine check's handle) |
|--|--|--|--|--|
| P1 | Vilnius station, daily, since 1881 | NOAA NCEI GHCN-Daily `LH000026730`, US government data | about 145 years of days | the by-station file stores temperatures in tenths of a degree (215 = 21.5 °C) and carries quality flags; days without a value are absent rows, not marks (*verify* format) |
| P2 | a Lithuanian official statistics export (e.g. population by municipality); a ROOT file (`MasterclassData.root`, in the repository) against a CSV; ATLAS record 328's `-999.0` as the physics example | State Data Agency (osp.stat.gov.lt, data.gov.lt), *verify licence*; CERN Open Data record 328, CC0 | small; 818 238 rows × 35 columns | `;` separators, decimal commas, Lithuanian letters and their encoding; `-999.0` for undefined quantities in record 328 |
| P3 | a web server's access log: NASA Kennedy Space Center, July 1995 | Internet Traffic Archive, *verify* address and terms | about 1.9 million lines (*verify*) | timestamps with a time-zone offset, malformed lines, `-` for missing bytes |
| P4 | Mauna Loa monthly CO₂ | NOAA GML `co2_mm_mlo.csv` (used in the seminars) | about 800 months | comment lines starting `#`; `-1` and `-9.99` where days or spreads are unknown (*verify*) |
| P5 | the history of a real repository | the course's own `weather-project` story, or a public project's log (git/git, used in L06) | – | who changed what, when; an agent's edit as a diff |
| P6 | several, as L07 already does: Our World in Data life expectancy, US Census (Wilke), the Vilnius record | OWID CC BY 4.0; Census public domain | – | a cut axis, a picked range, too few bins |
| P7 | Palmer penguins | Gorman, Williams and Fraser (2014), `palmerpenguins`, CC0 | 344 rows | 2 penguins without measurements, 11 without sex (`NA`); the mean silently skips them |
| P8 | Rutherford and Geiger's α-particle counts (1910): counts in 2608 intervals of 7.5 s (*verify*); the Vilnius daily record for correlated days | the published table, public domain; GHCN-Daily | small | counts follow Poisson (√n); neighbouring days are not independent, so s/√N on days is too small |
| P9 | Vilnius yearly mean temperatures | GHCN-Daily `LH000026730` | 1991–2024: +0.55 ± 0.11 °C per decade; from 1961: +0.39 ± 0.06 (Seminar 9's numbers) | the slope depends on the start year; years without a full record |
| P10 | LHCb D⁰ → K⁻π⁺ candidates, `D0_KPi.csv` | CERN Open Data record 401 | 91 583 rows; `M`, `PT`, `TAU`, `IPCHI2` | a background under the peak; a mass window that cuts the distribution |
| P11 | six Baltic stations | GHCN-Daily (Seminar 9) | – | stations with different years missing |
| P12 | the D⁰ trigger cut (record 401); NYC taxi trip records for timing and file formats | NYC TLC trip record data, Parquet (*verify* terms) | millions of rows a month (*verify*) | what a cut keeps (4 %) and loses (89 % of the D⁰); CSV against Parquet read times |
| P13 | ATLAS Higgs boson machine-learning challenge 2014 | CERN Open Data record 328, CC0 | 818 238 simulated collisions, signal and background labelled | `-999.0` for undefined columns; the `Weight` column differs between signal and background, so using it as a feature leaks the label (*verify* on the file) |
| P14 | a public-domain text for next-word counts; the Vilnius record's quality flags as the truth for measuring an LLM (X25) | Project Gutenberg (public domain); GHCN-Daily | – | the LLM's efficiency and fake rate at flagging values NOAA flagged |

Business School additions: B3, a real spreadsheet export (the P2 one) and
the spreadsheet errors of L05; B6, the University of California, Berkeley
admissions of 1973 (Simpson's paradox; R's `UCBAdmissions`) and the severe
COVID table of L08; B7, Mauna Loa CO₂ or OWID GDP; B8, "default of credit
card clients" (UCI, 30 000 clients, CC BY 4.0, *verify*); B10, no data
set: a report and its numbers.

The weather station stays in the seminars where it works (Open-Meteo,
GHCN-Daily), and as one data set among several.

### 4.1 Physics Faculty, 16 weeks

| Week | Title | Content | On the slides: demo, and the week's machine check (recorded) | Seminar artefact (self-contained; + the same step on the student's project, optional) | Units | Share |
|--|--|--|--|--|--|--|
| P1 | A Result, Its Data and How It Is Checked | the Vilnius station record introduced; two people, two answers from one file (tenths of a degree, flagged values); variables, units, missing marks, provenance, licences, a one-page data plan, personal data; the four aims; ATLAS and CMS, two independent experiments so a discovery can be confirmed; what an LLM is in three slides (it predicts the next word; a chat that only reads text against a tool that runs code; the same prompt, different answers); a prompt as a specification; the course's LLM policy | the July 2025 mean daily maximum of Vilnius as two LLM tools gave it, beside the value worked out on the slide (*to compute*); CERN Open Data as the model of a documented record | VS Code, a project folder, a README in Markdown; an open data file described in it (source, licence, columns, missing marks); the seminar's LLM asked for one number live and checked; *project:* the question, the data source, `AI_USE.md` | A1, A2, T1, C2 | shared |
| P2 | How a Computer Works: Bytes and Components | a Lithuanian statistics export and a ROOT file introduced; integers, floats (0.1), UTF-8 and Windows-1257, file formats and compression; the transistor, gates and an adder; the CPU (instructions, clock, cores); memory and storage from registers to tape (the CERN Tape Archive); the operating system (processes, files); orders of magnitude (rows × bytes per row against a file's size) | Branch Education clips (a laptop opened, one bit of RAM); `MemoryScale`; the export as an LLM read it (decimal commas, Lithuanian letters garbled) | files opened in VS Code and its Hex Editor (encoding, line ends, size); a laptop's own process list and memory read in Activity Monitor or Task Manager; *project:* the data file's format, encoding and size | A3, H1, H2, H3, H4 | shared, skip list (bit-level detail) |
| P3 | The Command Line | a web server's log introduced; the shell as a program that starts other programs (processes, files, the operating system of P2); paths, pipes, `grep`/`sort`/`wc`/`awk`, a script, exit status, checksums | an LLM's one-liner for the busiest hour of the log, against the count by `cut \| sort \| uniq -c` (time-zone offset, malformed lines) | Git Bash or zsh; a typed file counted, filtered and checksummed; `rebuild.sh`; *project:* the same on the student's file | T2 | P only |
| P4 | Python and Environments | Mauna Loa CO₂ introduced; why a script and not a spreadsheet; values, loops, functions, modules; reading a traceback; conda and `environment.yml` | an LLM's script for the yearly CO₂ rise: an import the environment lacks (the traceback), and the `#` lines or `-9.99` marks it reads as data | Miniforge, the `analysis` environment (used to P14), a script and a module, `environment.yml` (split 105/135) | T3, T4, T7 | P only |
| P5 | Git and GitHub, Alone and Together | add, commit, push; history; revert; a shared repository; fork and pull request; review; an agent's edit read as a diff | the diff of an agent asked to "clean the data and update the README": it changed `data/raw` (a lecturer's demo: agents mostly need paid plans) | a repository published; in pairs, a fork, a pull request and a review on a practice repository made in class | T5, T6, X8 (demo) | P only |
| P6 | Data Visualisation | the parts of a figure, bins, channels, chart choice, misleading figures, error bars explained | an LLM's default histogram (one hump) beside bins of 1 °C (two peaks); an LLM's bar chart with its axis cut | figures of an open data set (Matplotlib showcase, then the problem) | S1 | shared |
| P7 | Describing Data and Probability | the Palmer penguins introduced; checks, missing values (why they are missing; dropped against filled: on the 2026 weather log 7.160 °C against 7.174 °C), mean, median, spread, percentiles; conditional probability, base rates; twenty looks (1 − 0.95²⁰ = 0.64) | an LLM's mean bill length: the 2 penguins without measurements skipped without a word; the count, 342 of 344 | checks and a summary table of an open data set (pandas) | S2, S3, S8 | shared |
| P8 | Uncertainty of a Measurement | Rutherford and Geiger's counts and the Vilnius days introduced; counts and the Poisson √n, the Gaussian, s/√N, independence, propagating an uncertainty through a formula, statistical and systematic, simulation as a repeated measurement, comparing two numbers | an LLM's mean July maximum with s/√N over the days, beside the spread of the yearly July means (*to compute*; on the 2026 weather log: ± 0.03 against ± 0.22) | an uncertainty checked by simulation and by propagation (NumPy) | S4, X10 (part), X12 (idea) | P only (B6 takes its first half) |
| P9 | Fitting by Gradient Descent | the Vilnius yearly means introduced; least squares, gradient descent, χ², Δχ² = 1, residuals, overfitting, leave one out | `DescentValley`, `LineDescent`, `LeaveOneOut`; an LLM's "is Vilnius getting warmer?" beside the slope with its ± and its start year: +0.55 ± 0.11 °C per decade from 1991, +0.39 ± 0.06 from 1961 | a fit with parameter uncertainties and residuals on open data (SciPy) | S6 | shared, skip list (χ² details) |
| P10 | A Signal on a Background, and How a Collaboration Checks It | `D0_KPi.csv` introduced (record 401); the D⁰ peak in 91 583 candidates; a binned χ² fit of signal plus background; yield, significance, σ; resolution and calibration (the peak's width and position); blinding; the review chain, cross-checks, closure tests, independent analyses; the 750 GeV excess; OPERA (not LHC: going public before the cross-checks) | `PeakValley`; an LLM's Gaussian-only fit beside signal plus background, compared by the pulls and with the PDG mass | the D⁰ yield and mass from a procedure fixed on the sidebands first (SciPy; iminuit optional); *project:* the selection and checks written in the README before the result is looked at | S7, C1 | P only (B9 takes the review half) |
| P11 | Reproducible Workflows and Tests | the chain of files, one command, delete and rebuild, Snakemake, tests with known answers, pinned environments, FAIR | an LLM's "make it reproducible" output (absolute paths, unpinned installs) run on a fresh clone | a Snakemake workflow on open data (Seminar 9 of 2026) rebuilt from nothing, one test, a pinned `environment.yml` | R1, R2 | P only |
| P12 | From a Laptop to the Grid | networks and the web (born at CERN, 1989); GPU, FPGA, ASIC; the LHC triggers (40 MHz of bunch crossings to what is kept), efficiency of a selection; parallel computing and Amdahl's law; batch systems, the CERN Data Centre, the WLCG and its tiers; software at CERN scale (CVMFS, ROOT, Geant4, open hardware); future hardware (quantum) | `PairSum`, `AmdahlLaw`, `TriggerCut`; the CERN Data Centre and WLCG clips; an LLM's four processes for a cheap sum, timed: slower | a run time measured; one step vectorised, one split over processes, both timed; a CSV against a Parquet read; *project:* the analysis's run time | H5, H6, H7, H8, H9, H10, X15 (idea) | P only |
| P13 | Classification | the ATLAS Higgs challenge file introduced (record 328); baseline, threshold, perceptron, confusion matrix, train/validation/test, leakage | `PerceptronPlayground`; an LLM's signal-or-background classifier that uses the `Weight` column and scores near 100 % (*verify*) | a classifier with a baseline, a time-ordered split and a confusion matrix (scikit-learn); *project:* the main number against a trivial baseline | M1, M3 | P only (B8 takes most of it) |
| P14 | From a Neuron to a Language Model | a public-domain text introduced; a hidden layer trained by gradient descent; next-word counts, softmax with a temperature, attention, pretraining, tuning; what an LLM is not; how to check one | `SoftmaxTemperature`; one prompt, five runs, five answers; a reference an LLM gave, looked up | an LLM measured like an instrument (X25: its efficiency and fake rate at flagging the Vilnius values NOAA flagged, and the spread over five runs); the critique of an analysis with planted errors; *optional:* a classmate's repository cloned, its one command run, a referee issue | M2, M4, C2, C3, X25 | shared, skip list (training) |
| P15 | Project presentations | talk and questions | – | presentation | C3 | – |
| P16 | Project presentations | talk and questions | – | presentation | C3 | – |

Why this order:

- **P1 joins orientation and data**, as the owner's own "Shared" draft does:
  the week's question is answered from a real file, so the file and its
  provenance belong in the same lecture. This frees a week for hardware.
- **P2 is the computer, inside the box** (the owner, 13 Dec: "thorough,
  with computer components, hardware"): bytes and formats, then the
  transistor, the CPU, memory and storage, the operating system. It ends on
  processes and files, which P3's shell works with. Lecture 3 "went fine";
  its base conversions and two's complement stay parked.
- **P3 ends shell-only** (the next-run note of 9 Nov); conda moves to P4.
- **P5 teaches collaboration as the lecturer asked on 27 Oct** (same
  repository, fork and pull request) and practises it in pairs, so that the
  P14 peer review uses tools the room already has.
- **P7 and P8 split Lecture 8**, so that uncertainty has its own week and
  the covariance algebra that lost the lecturer stays out of the main path.
- **Lecture 9 becomes P9, P11 and parts of P2 and P12.** Fitting comes
  right after uncertainty, as it needs σ. Reproducibility comes before P12
  so that projects rebuild by one command four weeks before the
  presentations. P12, the computer out of the box (networks, accelerators,
  triggers, the grid), leads into machine learning (GPUs) and language
  models.
- **P10 is new**: the method a CERN analysis is built on (a peak, its
  background, its significance, a blind procedure) and how a collaboration
  checks it before publication, on the course's own LHCb file. It is also
  where "decide the check before you see the result" is taught, which the
  LLM approach depends on, four weeks before the presentations.
- **P13 joins Lectures 10 and 16** (classification and its evaluation);
  **P14 joins Lecture 11** (a network, then a language model) with the AI
  sections of Lectures 14 and 16. The review chain of Lecture 14 goes to
  P10 (section 13.1). Lectures 12, 13 and 15 feed P11 and P12. The NumPy and Pandas decks stay
  parked: the seminars bring the libraries.

### 4.2 Business School, 10 weeks (a draft for the owner to adapt)

The owner will set the level himself (13 Dec: "I will then adapt to level
of business school"). The run sheet below is a starting point; any week
can be swapped for an extended unit marked B in section 3, part X.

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

| Week | Title | Content | On the slides (machine check recorded) | Seminar artefact (self-contained; + project, optional) | Units | Share |
|--|--|--|--|--|--|--|
| B1 | A Result, Its Data and How It Is Checked | as P1 | as P1 | a notebook in the browser; a README in Markdown describing an open data file; the LLM asked live and checked; *project:* question, data source, a one-page data plan, `AI_USE.md` | A1, A2, T1, T8, C2, R3 | shared (P1) |
| B2 | Spreadsheets, Scripts and Reading Code | `AVERAGE` against `AVERAGEIF` over a column with a missing mark; the 65 536 rows, PHE 2020, `SEPT2`, Reinhart–Rogoff; what a script is; tracing an LLM's code value by value; a notebook against a script | an LLM's script for the export's mean, six rows traced through it by hand | a traced, commented notebook that rebuilds one number from a raw file | T7, T3 (reading) | B only |
| B3 | How a Computer Works | P2 without the bit-level detail: bytes and file formats, the CPU, memory and storage, the operating system; then networks, data centres and the cloud, and what computing costs (from P12) | as P2 | files opened in a hex view in the browser; a laptop's process list and memory | A3, H1, H3, H4, H5, H8 (light) | shared, skip list (P2) + B part |
| B4 | Data Visualisation | as P6 | as P6 | two honest figures of open data, and one misleading version beside one | S1 | shared (P6) |
| B5 | Describing Data and Probability | as P7 | as P7, plus the rapid test as an LLM solved it as a word problem | a summary table and one conditional probability | S2, S3, S8 | shared (P7) |
| B6 | Uncertainty and Comparisons | s/√N and the margin of error; a difference of two means; an A/B test and its sample size; Simpson's paradox; when "cause" is allowed | an LLM's "did the campaign work?" on two groups of unequal size, beside the difference with its ± | a comparison of two groups with its uncertainty and one sentence on cause | S4 (light), S5, X18 | B only (from P8, L14) |
| B7 | Trends, Forecasts and Several Predictors | P9 without the χ² details; then a regression with several predictors and how to read a coefficient | as P9; an LLM's coefficient read as a cause | a trend with its uncertainty, one point left out; one coefficient with and without a second predictor | S6, X36 | shared, skip list (P9) + B part |
| B8 | Classification and Decisions | baseline, threshold, confusion matrix, the cost of each error, ROC, leakage; the perceptron in one slide | the leaked frost classifier of P13 | a threshold chosen by the cost of its errors | M1, M3, X34 | B only (from P13) |
| B9 | From a Neuron to a Language Model, and How an Analysis Is Checked | P14 without the training part, plus the review half of P10 | as P14 | an LLM measured like an instrument; the critique of an analysis with planted errors | M4, C1, C2, X25 | shared, skip list (P14) |
| B10 | Reporting, Reproducibility and Personal Data | a report's claims against its numbers; a notebook that runs top to bottom; FAIR; personal data and GDPR; answering a review | the same notebook run in a fresh browser tab; a report reviewed with the L14 checklist | a short report on open data reviewed by a neighbour in class; *project:* the memo drafted | R3, C3, X29 | B only |
| exam | Presentations | talk and questions | – | – | C3 | – |

**Shared lectures: six** (P1 = B1, P2 = B3, P6 = B4, P7 = B5, P9 = B7,
P14 = B9). B3, B7 and B9 skip a marked part of their physics deck, as
Lecture 9 was built in two parts in 2026; B3 adds networks, data centres
and cost, B7 several predictors, B9 the review half of P10. **Business
School only: four** (B2, B6, B8, B10), each assembled from existing slides
(Lecture 5's opening, Lecture 8, Lecture 14, Lecture 16). If the owner
prefers databases to hardware for this audience, B3 can be swapped for X2
and X33 (SQL and dashboards). The seminars of the shared weeks differ: the
same examples and problem, in a browser notebook instead of a conda
environment.

If the Business School has 10 teaching weeks and the presentations must
fall inside them, B10 merges into B9's seminar and the presentations take
week 10.

### 4.3 If Tuesdays are lost again

2026 lost five of fourteen. The order in which Physics weeks fold:

1. P7 and P8 merge back into one week (2026's Lecture 8, without its
   covariance end).
2. P10 merges into P9 as its last third (the D⁰ peak as the second fit);
   its review-chain half moves to P14.
3. P13 merges into P14 (a threshold and a confusion matrix as the first
   third, the network after).
4. P12 is cut to its first half (accelerators, triggers, Amdahl); the
   grid becomes two slides at the end of P2.

P2 and P12 are the last of the content weeks to fold (the owner wants
hardware treated thoroughly); P11 does not fold (the project's one command
depends on it), nor P14 (it closes the LLM thread). The Business School
folds B6 into B5, then B10 into B9.

### 4.4 A CERN link for every week

One CERN connection per Physics week, with its public address, shown on a
slide where the week's idea meets it. Every address to be opened and
checked when the deck is built; numbers about CERN's computing (cores,
storage, bandwidth) to be taken from CERN's own pages on that day.

| Week | CERN link | Address |
|--|--|--|
| P1 | CERN Open Data portal: a documented record (DOI, files, checksums, licence); ATLAS and CMS as two independent experiments | opendata.cern.ch; atlas.cern; cms.cern |
| P2 | Pixel chips designed at CERN (Medipix, Timepix) and their use in medical imaging; the CERN Data Centre's disk (EOS) and tape (CERN Tape Archive) | medipix.web.cern.ch; home.cern (Data Centre pages) |
| P3 | The shell on CERN's shared login service (lxplus) and batch nodes: the same commands as on a laptop | the CERN IT documentation pages |
| P4 | ROOT and its Python interface, uproot (read without ROOT installed); conda-forge packages of HEP software | root.cern; scikit-hep.org |
| P5 | CERN's GitLab and the merge requests through which experiment software is reviewed | gitlab.cern.ch (public projects) |
| P6 | Approved public plots of the experiments and the "Preliminary" label | the public results pages of ATLAS, CMS and LHCb |
| P7 | Data-quality monitoring: runs marked good or bad before analysis | the experiments' public detector-performance notes |
| P8 | Statistics at the LHC: the PDG's statistics review; how a result's uncertainty is split into statistical and systematic | pdg.lbl.gov (Review of Particle Physics) |
| P9 | Minuit, the minimiser written at CERN in the 1970s and still used (iminuit) | root.cern; scikit-hep.org/iminuit |
| P10 | The review chain, blinding, the 750 GeV excess (2015–16); the Higgs discovery by ATLAS and CMS in 2012, each at about 5σ; CERN Document Server and INSPIRE for the papers | cds.cern.ch; inspirehep.net; home.cern (Higgs pages) |
| P11 | Analysis preservation (CERN Analysis Preservation, REANA); Zenodo, run by CERN, for DOIs of code and data; CVMFS | analysispreservation.cern.ch; reana.io; zenodo.org; cernvm.cern.ch |
| P12 | The web, proposed at CERN in 1989 (the first website at info.cern.ch); the triggers of ATLAS, CMS and LHCb; the WLCG; White Rabbit timing and the CERN Open Hardware Licence; CERN openlab; the CERN Quantum Technology Initiative | info.cern.ch; wlcg.web.cern.ch; ohwr.org; openlab.cern; quantum.cern |
| P13 | Machine learning in event selection: boosted decision trees and neural networks in LHC analyses; the Higgs machine-learning challenge of 2014 (record 328) | opendata.cern.ch/record/328 |
| P14 | Machine learning at CERN (fast inference on FPGAs, e.g. hls4ml); the experiments' guidelines on AI tools, if public (*to look up*) | fastmachinelearning.org/hls4ml |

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
| Stating the question precisely | the machine answers what was asked: "the mean maximum in July" from a file in tenths of a degree gives 21.5 or 215 depending on what the prompt said about units | P1, every seminar's Predict step |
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

Each lecture, right after the idea is derived by hand, has one or two
slides, about 5–10 minutes. They follow the lecture rules: the lecturer
follows the slides and does not type live in the lecture (12 Oct: "I will
follow the slides during lecture … showcase something during seminar";
CLAUDE.md: live showing is the seminar's job), no question-first slide
(7 Dec), at most about 25 words of prose (rule 17), no wall of code.

1. **The machine's number beside the number derived by hand**, as a figure
   or a two-row table: what was asked (one line), what came back, from
   which tool, on which date, and whether the tool ran code or only read
   the text.
2. **The check that separates them**: a count, a known answer, five rows
   by hand, a unit, a plot; and the CERN practice that does the same check,
   in one line.
3. The prompt in full, the LLM's code and its full answer go into the
   "Lecture notes" section of the workbook's lecture page, not on the
   slide. If one line of the code caused the error, that line alone may
   stand on the slide (proposed exception to "no library calls on a
   slide": shown as the thing being checked, not taught).

The same prompt is then run **live in that week's seminar showcase**
(5.3), where the room sees the tool work.

How the prompts are written, so that the block does not depend on a model
failing:

- **Deliberately under-specified, as students write them** ("the mean
  maximum in July", not "the mean of TMAX in tenths of a degree, flagged
  values left out"). Then the same prompt
  written as a specification (columns, units, missing marks, ask for the
  code and the checks). The difference between the two answers is the
  lesson on prompting.
- **Five runs, not one**: the spread of five answers to one prompt is
  shown where it is not zero.
- **Record how the answer was made**: chat that read the file, chat that
  ran code, or agent; free or paid tier; upload limits (a station record of
  145 years is far beyond what a chat reads as text). Test each free
  tool the room is likely to use when the deck is built.

The point of the block is the check, not the failure. If the current model
gets it right, the slide shows that and the check that confirms it. If a
failure no longer appears, an earlier recorded run may be shown, labelled
with its date and tool.

**Rule for the builder:** every prompt below is run on a real LLM when its
lecture is built, and the slide shows that run's real output with its date.
The column "Failure to expect" lists what the file makes likely; it is not
a transcript and must not be shown as one.

| Week | Prompt (under-specified, as a student writes it; run when built) | Failure to expect (to confirm when built) | The check | CERN practice named |
|--|--|--|--|--|
| P1 | the Vilnius by-station file: "What was the mean maximum temperature in July 2025?" | tenths of a degree read as degrees (about 10 times too large); flagged values kept; a chat that cannot read the whole file answers from memory | the order of magnitude; the number of July days used (31?); the flags counted | ATLAS and CMS: two independent experiments, so a discovery can be confirmed |
| P2 | the statistics export: "What is the total and the mean?"; record 328: "What is the mean of DER_mass_MMC?" | decimal commas read as text or as separators; Lithuanian letters garbled; the `-999.0` rows averaged as numbers | the row count by eye on a short export; the number of `-999.0` rows; the mean with and without them | a CERN Open Data record: DOI, size and checksum of each file |
| P3 | the log: "Which hour had the most requests?" | the time-zone offset ignored, malformed lines dropped without a count, a `sort` without `-n` | the count by `cut \| sort \| uniq -c`; the number of lines read against `wc -l` | every selection written in the analysis note, nothing done by hand |
| P4 | `co2_mm_mlo.csv`: "Python for the rise of CO₂ per decade" | `import pandas` in an environment without it; `#` lines or `-9.99` read as data | run it in the environment; read the traceback; the first and last year by hand | each analysis records the software release it ran on |
| P5 | to an agent: "clean the data and update the README" | it rewrites the raw file in place | `git diff --stat`; the raw file must not change; `git restore` | code review before a change enters the collaboration's software |
| P6 | "Plot the distribution of the July maxima. Is it bimodal?"; "a bar chart of the yearly means" | about ten default bins; a bar axis that does not start at zero | the bin width against the data's step; where the axis starts | public plots approved by the working group; "Preliminary" until then |
| P7 | penguins: "What is the mean bill length?" | the 2 `NA` rows skipped without a word; or a `-999`-style replacement step that changes nothing (pandas 3 only warns about chained assignment) | the count: 342 of 344; the missing values counted before the mean | data-quality flags: runs marked good or bad before analysis |
| P8 | "The mean July maximum of Vilnius with its uncertainty" | s/√N over the days, as if days were independent | the spread of the yearly July means; a simulation of correlated days | statistical and systematic uncertainties quoted separately; systematic variations |
| P9 | "Is Vilnius getting warmer? Fit the yearly means." | a slope without its ±, or with one start year chosen without saying | Δχ² = 1 for the ±; the slope from 1961 and from 1991 (+0.39 ± 0.06 and +0.55 ± 0.11 °C per decade); a year left out | pulls and toy studies: the fit run on many simulated samples |
| P10 | "Fit the D0 mass peak in D0_KPi.csv" | one Gaussian over 1766–2454 MeV with no background: too wide, no yield | the sidebands; the pulls; the mass against the PDG value 1864.84 ± 0.05 MeV (Review of Particle Physics 2024; recheck the edition); the width, about 8 MeV, is resolution | blinding: the signal region opened only after the method is reviewed; 5σ; the look-elsewhere effect |
| P11 | "Make this analysis reproducible" | absolute paths, unpinned `pip install`, a call removed from a newer library | clone fresh, create the environment from the file, delete `results/`, run the one command | analysis preservation (CERN Analysis Preservation, REANA) |
| P12 | "Make this sum faster with multiprocessing"; "read the taxi trips faster" | four processes slower than one for a cheap sum | time both; CSV against Parquet read time | trigger time budgets; LHCb's first trigger level on GPUs since 2022 |
| P13 | record 328: "Train a classifier for signal against background and report the accuracy" | the `Weight` column used as a feature (near-perfect accuracy); the `-999.0` values treated as measurements | the baseline; the features listed; the accuracy without `Weight` | overtraining checks: training and test samples kept apart |
| P14 | the P1 question five times, in new chats; "what is the source of the D0 mass?" | different answers; a reference that does not exist | compare the five; look the source up (PDG) | calibration: a detector's efficiency and fake rate measured on a known sample (X25) |

B-only weeks: B3 traces the P1 answer; B6 asks "did the campaign work?" on
two groups of unequal size (the check: the difference with its ±, then the
groups split by a confounder); B8 reuses P13; B10 asks for a summary of a
result and checks each sentence against the numbers.


### 5.3 Seminars

The 10 Nov shape stays (set up, showcase, problem in pairs, show and
discuss). Four additions:

1. **The LLM in the showcase, live.** The week's machine-check prompt is
   run live here (under-specified, then as a specification), and one
   showcase example is asked of the LLM and compared with the page's
   version: **Ask the room:** which of the two do you trust, and what would
   you check first?
2. **A check log in every hand-in.** The Hand-in step names the checks done,
   three lines: the prediction, the check, its number. Not graded (the
   project is the whole grade); it rehearses the questions after the
   presentation.
3. **Planted-error problems** in three seminars (P7, P10, P14; B5, B9): the
   page carries an analysis that an LLM wrote for the course's data. The
   page says which errors the LLM made and which were added by hand, so no
   added error is passed off as typical (the `-999` in a mean, the chained assignment, a
   Gaussian without background, a standard error on correlated hours, a
   leaked feature, a cut axis, a claim larger than its numbers). Pairs find
   them with any tools; for each error they write the check that exposes it
   and its number. The planted errors and their answers stay off the public
   page until after the session (a folded block written in the session's
   own build, or a printout: section 12, Q7).
4. **"Your project" at the end of every seminar, optional** (the 9 Nov plan
   that never ran): the week's step on the student's own data, 15–20 min.
   The seminar's own artefact never depends on it, nor on an earlier
   session ("self-contained (without carry over of files)", Oct 2026), and
   no course example is framed as the student's project.

Unchanged: everything in class, no homework; nothing handed out but the
page; conda-forge only for Physics; one library a week.

### 5.4 The course's policy on LLMs (to be stated on slide 1 of P1 and in the workbook)

1. Use them: in seminars and in the project, LLMs and coding agents are
   allowed and expected.
2. Say where: every repository has `AI_USE.md`, one entry per result, not
   per use (an agent makes hundreds of edits): which numbers, figures and
   scripts had help from which tool, and the independent check behind
   each. It is read as part of the
   project for its checks, not for how little the tool was used.
3. You answer for every line: any number, figure or function in the
   project may be asked about in the questions after the presentation. A
   result its author cannot explain does not count.
4. The method is the script, not the chat: results come from code in the
   repository that one command reruns.
5. Never paste personal data, another student's work, or grades into an
   LLM.
6. Free tools are enough: no task needs a paid account (9 Nov); a student
   without one pairs with a neighbour. Coding agents, which mostly need
   paid plans, are shown by the lecturer, not required.
7. Never commit a key or password: an API key pushed to GitHub is public
   at once (GitHub's secret scanning finds some, not all).

### 5.5 CERN practice as the model, week by week

The second half of P10 puts the pieces together; each earlier week has
named one, and P14 applies them to an LLM.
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
- **Two cases**: the 750 GeV diphoton excess of ATLAS and CMS, reported in
  December 2015, gone in the 2016 data shown in August 2016 (the review
  chain and more data working). OPERA, 2011–12, not an LHC experiment (the
  CNGS beam from CERN to Gran Sasso): neutrinos 60 ns early, put out as a
  preprint with a request for checks; OPERA itself then found a loose
  fibre-optic connector and a fault in its master clock, and ICARUS measured
  a speed equal to that of light (going public before the cross-checks).

The mapping to an LLM's work, kept loose where it is loose: `AI_USE.md` and
the code are the analysis note; the prediction and the planned checks
written before running are closest to pre-registration (blinding hides the
answer; a prediction commits to it); the second method is the cross-check;
the known-answer test is the closure test; the efficiency measurement of
X25 is a calibration; a classmate reading the repository is the closest
thing to a review committee, since the author cannot review their own
work.

## 6. Assessment

**Decided (the owner, 13 Dec 2026): 100 % project**, as in the draft course
description: "100% project is good, less work for me". Nothing else is
graded: no seminar hand-in, no separate critique or review mark, no extra
marking load.

What the project grade looks at, unchanged from the draft description
(the four aims, results with uncertainties), with three points that make
it measure understanding without adding marking:

| What | When | How it is used |
|--|--|--|
| The repository and the report | due on the presentation day | one command rebuilds every number and figure; `data/raw` untouched; README; `environment.yml`; one test; a one-page report; the short video |
| `AI_USE.md` | in the repository | read with the repository: the checks named for each use |
| The questions after the talk | weeks 15–16 (Physics), exam session (Business School) | part of the presentation, about 5 minutes: one number and how it was checked; one function to explain; one change to predict before it is rerun (a bin width, a cut, a year left out). For the Business School: one claim of the memo defended against its numbers |
| A referee issue from week 14 (optional) | – | if a classmate opened one, the author may answer it in the repository; not required, not graded |

The critique of the planted-error analysis (P14, B9) and the peer review
(P14) are seminar work: they rehearse the questions the presentation will
ask.

## 7. What changes against 2026

| 2026 | 2027 Physics | 2027 Business School | Change |
|--|--|--|--|
| L01 Orientation (no seminar) | P1, with a seminar | B1 | merged with the data part of L02; what an LLM is, the policy, a machine check added |
| L02 Introduction to Data + S1 | P1 | B1 | its data part in P1; the editing drill shrinks to the seminar |
| L03 How Computers Work + S3 | P2 | B3 | extended into the computer's components (transistor, CPU, memory, storage, operating system); base conversions and two's complement parked |
| L04 Command Line + S4 | P3 | – | kept; on a web server's log; ends shell-only; conda to P4 |
| L05 Python + S5 | P4 | B2 (opening and reading code) | kept; on Mauna Loa CO₂; tracebacks and reading code in, classes out |
| L06 Git + S6 | P5 | – | kept; fork, pull request and review practised in pairs; an agent's diff |
| L07 Visualisation + S7 | P6 | B4 | kept |
| L08 Data Quality and Uncertainty + S8 | P7 + P8 | B5 + B6 | split; penguins, then counts and the Vilnius days; propagation added; covariance algebra off the main path |
| L09 Hardware, Fitting, Reproducibility + S9 | P2 + P12 (hardware), P9, P11 | B3, B7 | split; hardware in two weeks; S9 (Snakemake) goes to P11 |
| – | P10 | B9 (review half) | new: signal on background, significance, blinding, the review chain |
| L10 Perceptron, L16 ML | P13 | B8 | merged; on ATLAS record 328 |
| L11 Neurons to LLMs | P14 | B9 | kept as one week, with the AI sections of L14 and L16 |
| L12 Code That Lasts, L13 Workflows | P11 | B10 (part) | merged; venv, pip and the pendulum replaced by conda and real stations |
| L14 Concepts of Data Analysis | P7, P10, P1 (data plan) | B6, B9, B10 | spread over the weeks that use it |
| L15 Computing Infrastructure | P12 | B3 (light) | merged into "From a Laptop to the Grid" |
| parked NumPy, Pandas decks | – | – | stay parked; the seminars bring the libraries |
| the generated weather log in every lecture | a real data set per lecture (4.0) | the same | the owner, 13 Dec |
| assessment 100 % project | 100 % project | 100 % project | kept (owner, 13 Dec); the questions after the talk and `AI_USE.md` read as part of it |

Decks to build or rework for 2027: 14 Physics decks (six of them shared)
and 4 Business School decks: 18 in all, each on its own real data set and
to the rule-17 standard of Lecture 9.

## 8. Building order (for the later session)

1. The owner's choices on section 12.
2. The data sets of 4.0 checked (address, licence, size, the numbers each
   lecture needs) and their facts added to `research/facts.jsonl`-style
   notes in the repository.
3. The policy text, the `AI_USE.md` template and the seminar recipe
   changes (5.3), since every week uses them.
4. The shared decks first (P1, P2, P6, P7, P9, P14), then the rest in
   teaching order; each machine check run and recorded when its deck is
   built, its prompt also run live in the seminar.
5. CLAUDE.md updated for 2027: one real data set per lecture (instead of
   "one project, the weather station"), 100 % project, the machine-check
   slide form, the JupyterLite exception if agreed.
6. JupyterLite on the course site for the Business School seminars, tested
   on the open data hosts the pages use (fetching from a browser needs the
   host to allow it).
7. The 2D interactive engine of the presentation_tools plan (8 Dec) before
   new demos are written, if the owner schedules it.

## 9. Goals, non-goals

- **Goals:** one pool larger than both tracks; two tracks drawn from it;
  one week per idea, inside the timing band; hardware treated thoroughly;
  a real data set per lecture; a student who can check an LLM's analysis
  and say how they checked it; the CERN way of checking a result taught as
  a method, not as history; prompting taught as writing a specification
  (data dictionary, units, missing marks, the code and the checks asked
  for), as the lecturer asked on 9 Nov ("so people understand better how
  to prompt them").
- **Non-goals:** a lecture of prompt tricks; teaching a particular LLM
  product; banning or detecting LLM use; extra marking.
- **Anti-goals:** an invented transcript shown as a real run; a failure
  staged as if it were typical when the current model gets it right; a
  check the student cannot do without another LLM; a seminar that depends
  on an earlier one or on the student's project.

## 10. Decisions taken in this plan

By the owner, 13 Dec 2026:

1. **One pool larger than both tracks**; the Business School track is a
   draft he adapts.
2. **100 % project.**
3. **A data set of its own in every lecture**, introduced there, not only
   the weather station.
4. **Hardware treated thoroughly, with links to CERN.**

By this plan, for the owner to confirm:

5. **Lecture 9 split**: fitting (P9), reproducibility (P11), and hardware
   spread over P2 and P12; reproducibility before P12 so projects rebuild
   four weeks before the presentations.
6. **Orientation and data in one week (P1)**, as in the owner's "Shared"
   draft, to give hardware a second week.
7. **P10 added**: a signal on a background, significance, blinding and how
   a collaboration checks a result, on `D0_KPi.csv`.
8. **LLMs as a thread**: a recorded machine check in each lecture, the
   same prompt live in each seminar, checks in every hand-in, planted-error
   problems (the hand-added errors labelled), an LLM measured like an
   instrument, two lectures on the mechanism (P1 short, P14 full).
9. **Prompts run and recorded with their date when each deck is built**;
   the failures listed here are expectations only.
10. **The generated `weather.csv` leaves the lectures**; the real Vilnius
    record replaces it where weather is the example.
11. **Business School seminars in a browser notebook (JupyterLite)**, no
    installs, Python at reading level: an exception to "Miniforge,
    conda-forge only".
12. **One line of an LLM's code may stand on a slide** as the thing being
    checked; everything else of the machine check goes into the lecture
    notes.

## 11. What the owner chooses first

The order of each run sheet (4.1, 4.2), the data sets (4.0) and the
decisions 5–12 above. No lecture work starts before that.

## 12. Open questions for the owner

1. **The "Shared" description**: the untracked draft has a course in two
   parts, weeks 1–5 yours and 6–14 by another lecturer. Does it still
   apply in 2027, and to which faculty?
2. **Business School**: how many weeks (10 teaching, or 9 plus
   presentations), how many contact hours a week, bachelor or master, which
   programme, English or Lithuanian, and whether students bring laptops.
3. **Orientation and data in one week**, to give hardware two weeks: agreed,
   or keep them apart and fold hardware into one week?
4. **The data sets of 4.0**: any you want in or out (for example Hubble's
   1929 galaxies for fitting, which you set aside on 3 Dec, or the NASA log
   for the shell)? Should the generated weather log stay anywhere?
5. **LLM policy**: allowed and expected everywhere, logged per result in
   `AI_USE.md`, explained in the questions after the talk; or some work
   (the critique) without LLMs?
6. **Business School tools**: JupyterLite in the browser, Google Colab, or
   the same Miniforge installs as Physics? GitHub through its web page, or
   not at all? Hardware (B3) or databases and dashboards (X2, X33)?
7. **Planted-error pages**: the workbook is public. Hide the answers in a
   folded block (students can open it), print the planted analysis, or keep
   the critique page unpublished until the session?
8. **Lectures 10–16 as drafts**: should the all-decks page keep listing
   them in their 2026 form until the 2027 decks replace them?
9. **One site or two**: the Business School course as a second landing page
   on the same site (`<site>/bs/`), or another URL from the same
   repository?

### Open since the tidy-up of 14 December (deployed as 469ab6a)

The owner said "Go ahead and finish" (relayed by Home, 14 Dec 2026). Each of
these deletes or rewrites something, so each waits for his explicit answer;
nothing was done:

10. **The student grade CSVs in git history** (`misc/exams/2026.csv`,
    `2025_grades_q1/q2.csv`; gone from HEAD): rewrite the history, or leave
    it?
11. **About 25 stale remote branches** (thirteen `worktree-*`, `wip/*`,
    `landing-*`, `l01-*`, `unslop/*`, `Development`, `ff2025`, …; `ff2026` and
    `bs2026` are frozen and stay) and **open PRs #4 and #8**: delete and
    close, or keep?
12. **The October seminar zips** on the weather-project Releases page
    (`weather-s01.zip` … `weather-s16.zip` and four more, linked from
    nowhere): mark as an archive, delete, or keep?
13. Left for the 2027 rebuild, not questions: slides over 25 words in
    Lectures 1–8; L07's in-plot titles and framed legend (a figure pass);
    the four terminal slides Lecture 3 keeps to stay above 105 min.

No lecture building starts until questions 1–9 above are answered.

## 13. Consistency and flow, the whole course

Asked by the owner, 13 Dec: "do a check for consistency and flow for the
entire course". Checked: the Physics run sheet week by week along each
thread that crosses weeks; the Business School run sheet against its
prerequisites; the plan against CLAUDE.md and the lecturer's words in the
delivery log; and the existing decks the plan reuses. An independent
review of the plan (on Opus; the Fable quota was used up) ran alongside;
its findings are folded in.

### 13.1 Load per week (fixed in 4.1)

The 2026 evidence: every deck that held more than one topic overran, and
its end suffered. Now each lecture also spends 5–10 minutes on its machine
check. Changes made:

| Week | First draft | Now |
|--|--|--|
| P1 | Orientation | Orientation **and** data (as the owner's own "Shared" draft has it), to free a week for hardware |
| P2 | Data + bytes (L02 + L03) | **How a Computer Works**: bytes and components (A3, H1–H4); data moved to P1 |
| P7 | describing data, probability | + **twenty looks** (1 − 0.95²⁰ = 0.64): a probability calculation, early enough for the LLM thread's "decide the check first" |
| P8 | uncertainty, comparison, Simpson, cause | Poisson and Gaussian, s/√N, independence, **propagation of uncertainty**, statistical and systematic, simulation as a repeated measurement, comparing two numbers; Simpson and cause go to the Business School (B6) |
| P10 | fit, p-value, look-elsewhere, blinding, iminuit | a **binned χ² fit** with SciPy (the P9 tool; iminuit optional), significance, resolution and calibration, blinding + **how a collaboration checks a result** |
| P12 | hardware | **From a Laptop to the Grid**: networks, accelerators, triggers, parallel computing, batch, the WLCG, software at CERN scale, future hardware (H5–H10) |
| P13 | perceptron + networks + evaluation | **Classification** (M1, M3) |
| P14 | language models + the review chain | **From a Neuron to a Language Model** (M2, M4, C2); the review chain is in P10 |

Still the heaviest, to watch when built: P1 (motivation and data), P2 (bytes
and components), P5 (Git was "too difficult" in 2026; forks added) and P12.
Each is a candidate for the two-part deck of Lecture 9 with a marked skip
list.

### 13.2 Threads across the weeks

| Thread | Weeks | Gap found | Fix |
|--|--|--|--|
| How each file marks what it does not know | P1 tenths and flags; P2 decimal commas and encodings; P3 malformed log lines; P4 `#` lines and `-9.99`; P7 `NA`; P13 `-999.0` | the 2026 `-999` thread was built on a generated file | one real mark per file (4.0) |
| Each deck introduces its own data (owner, 1 Dec and 13 Dec) | every week, 4.0 | P10, P12 and P13 reuse records 401 and 328 | each introduces them again on its own slide (2–3 min; the L09 trigger-cut slide is the model) |
| The project, optional in every seminar | S1 question and data; S2 format and size; S3 the shell on it; S4 environment; S5 GitHub; S6 figures; S7 checks; S8 uncertainties; S9 fit; S10 checks written before the result; S11 one command; S12 run time; S13 a baseline; S14 a classmate's review | seminars must not depend on it (Oct: "self-contained (without carry over of files)") | every seminar's artefact is on open data; the project step is an optional add-on |
| The environment | P4 creates `analysis`; P6 Matplotlib; P7 pandas; P8 NumPy (pulled in by pandas already: no install, its random generator is the new part); P9 SciPy; P10 nothing new (iminuit optional); P11 Snakemake (bioconda) and the pins; P12 pyarrow for Parquet; P13 scikit-learn | a student who missed P4 has no environment | each seminar's Part 1 creates or completes `analysis` with one line, as in 2026 |
| The LLM | P1 what it is and the policy; a recorded check in every lecture and the same prompt live in every seminar; P14 how it works | none left | – |
| CERN practice | one named per week (5.2); P10 the synthesis; a CERN link per week (4.4) | – | – |
| Hardware | P2 inside the box (transistor, CPU, memory, storage, operating system); P3 the shell on top of the operating system; P12 out of the box (networks, accelerators, parallel, the grid) | 2026 had hardware only as a third of Lecture 9 | two weeks, joined by P3 |
| Maths | P7 Σ with numbers; P8 √n, the Gaussian, propagation; P9 the derivative as a nudge (`SecantTangent`); P10 the logarithm (p-values and σ); P13 a weighted sum; P14 the chain rule as nudges | 2026's "mathematical cliff" (9 Nov) | one explainer slide where each notion first appears (rule of 10 Nov) |
| Openings | – | the rule of 6 Oct ("open on what the week before delivered") contradicts the rule of 1 Dec (self-contained decks) | follow 1 Dec |

### 13.3 Business School against its prerequisites

- B2 (reading code) before B4: B4's seminar draws with code an LLM writes.
- B3 (How a Computer Works) is shared with P2 at a lighter level and adds
  networks, data centres and cost; the owner may swap it for SQL and
  dashboards (X2, X33).
- B7 shares P9 (σ, χ²): B6 gives σ and s/√N; χ² is on the skip list,
  replaced by the slope's ± from leaving points out (`LeaveOneOut`).
- B9 shares P14 without the training part; B8 gives the weighted sum it
  needs; the review half of P10 is added.

### 13.4 The plan against the house rules and the lecturer's words

Conflicts the review found in the first draft, and how they were fixed:

| Conflict | Source | Fix |
|--|--|--|
| The lecturer typing into an LLM live in every lecture | 12 Oct: "I will follow the slides during lecture … showcase something during seminar"; CLAUDE.md: live showing is the seminar's job | recorded on the slide (one or two slides, ≤ 25 words); live in the seminar showcase |
| LLM code and transcripts on slides | rule 17; "no library calls on a slide"; 7 Dec: "I usually don't have time to go through python snippets" | the prompt, code and answer go into the lecture notes; at most the one guilty line on the slide |
| A prompt shown first, then the answer | 7 Dec: "no question first, I don't like that style" | the slide opens on the two numbers side by side |
| Prompting listed as a non-goal | 9 Nov: "so people understand better how to prompt them" | prompting as writing a specification is a goal (section 9) |
| Seminars built on the student's project; P14 cloning a classmate's repository; answering a referee before P15 | Oct: self-contained seminars; no homework | project steps optional; the peer review optional; nothing due outside class |
| A graded critique and review | the owner, 13 Dec: 100 % project | seminar work, ungraded |
| Teaching provenance on a generated file | CLAUDE.md forbids "made up" labels; `weather_files.py` says "generated, not measured" | real files per lecture (4.0) |
| JupyterLite for the Business School | CLAUDE.md: Miniforge, conda-forge only | an explicit exception for the Business School, if the owner agrees (question 5) |
| `D0_KPi.csv` makes the course "look particle-physics specific" | 12 Oct | used in Physics weeks only (P10, P12); the Business School never needs it |

### 13.5 Facts corrected after the review

- pandas 3: chained assignment does nothing but warns
  (`ChainedAssignmentError`); not silent.
- OPERA was not an LHC experiment; it went public with a request for
  checks; it found two faults itself (a fibre connector and its master
  clock); ICARUS measured the speed of light. A case of going public before
  the cross-checks, not of the review chain at work.
- "ATLAS and CMS built to check each other" is now "two independent
  experiments, so a discovery can be confirmed".
- The PDG mass carries its edition.
- Confirmed by the review: the CMS review bodies (Analysis Review Committee,
  Collaboration-Wide Review), LHCb's GPU first-level trigger (Allen, from
  2022), the 750 GeV excess (December 2015, gone in August 2016). ATLAS and
  LHCb review bodies stay hedged.

### 13.6 The existing decks the plan reuses

Measured on 13 Dec 2026 with `scripts/slide-words.mjs --max 25` and `grep`:

| Deck | Main-path slides over 25 words | Visible references to another lecture | Old data or tools |
|--|--|--|--|
| 01–08 | 28, 36, 41, 35, 33, 44, 22, 33 | 0–3 each | the generated weather log |
| 09 | 0 | 0 | the generated weather log (the model for rule 17) |
| 10 | 37 | 17 | – |
| 11 | 33 | 11 | – |
| 12 | 21 | 14 | – |
| 13 | 47 | 23 | pendulum (72 lines), venv/pip/`requirements.txt` (46) |
| 14 | 55 | 19 | pendulum (17) |
| 15 | 54 | 20 | – |
| 16 | 49 | 26 | pendulum (5) |

568 wordy main-path slides in all; only Lecture 9 meets rule 17, and every
deck but 14–16 is built on the generated log. Every 2027 deck is a rebuild
to the Lecture 9 standard on its own real file, not a renumbering.
Glossaries exist for 01–09 only.

## 14. What to add, ranked

From the extended pool (section 3, part X) and the independent review.
Each line: what, where it goes, why. Items 1–6 are already written into
the run sheets; the rest are offered.

1. **Propagation of uncertainty** → P8 (in). Core for physics, missing from
   the first draft; on `TAU`: cτ = 0.41 ps × c ≈ 123 µm with its ±.
2. **Distributions, Poisson √n** → P8 (in). P6 explains error bars with √n;
   P10 needs it for the peak.
3. **Hardware, thoroughly** → P2 and P12 (in), H1–H10.
4. **An LLM measured like an instrument (X25)** → P14 seminar, B9 (in).
   Efficiency and fake rate on a sample with known truth (NOAA's flags), and
   the spread over five runs: the physics way of trusting a tool, and it
   does not date.
5. **Missing data: why it is missing, dropped against filled** → P7 (in);
   on the 2026 log, dropping gives 7.160 °C and filling from the same hour
   in other years 7.174 °C, half the naive ± 0.03.
6. **Calibration and resolution** → P10 (in): the peak's position and its
   width of about 8 MeV.
7. **Orders of magnitude, units, significant figures** as a habit in every
   machine check (rows × bytes against a file's size; 40 MHz of bunch
   crossings; how many digits "± 0.22" allows). Cheapest check of any
   machine's number.
8. **Coding agents in a repository (X8)** → P5 and P11, as the lecturer's
   demo (paid plans).
9. **Systematic uncertainties (X14)** → P10's seminar: the D⁰ yield with
   another fit range and background shape.
10. **Time series and autocorrelation (X17)** → P8: explains why s/√N over
    days is too small.
11. **Monte Carlo, bootstrap, toys (X12)** → P8 seminar and P9.
12. **How LLMs fail (X27)**, including an instruction hidden in a data file
    → P14, B9.
13. **Several predictors and reading a coefficient (X36)** → B7 (in); P9
    optional.
14. **Timestamps, time zones, leap days (X41)** → P3 (the log's offsets).
15. **Joining and reshaping tables (X42)** → P7 seminar optional; B5.
16. **Likelihood: the D⁰ lifetime from `TAU` (X11)** → P10 optional
    problem (the file's median 0.272 ps against the PDG 0.410 ps).
17. **Continuous integration (X7)** → P11 optional.
18. **Reading a paper critically (X30)** and **spotting fabricated data
    (X44)** → P10 seminar optional; B6.
19. **SQL with DuckDB (X2)** → B3 swap or B5; P7 optional.
20. **Experimental design, causal designs, survey sampling (X18, X43)** →
    B6.
21. **Writing and presenting (X29, X31)** → a workbook page "Your
    presentation"; B10.
22. **Keys and passwords out of repositories (X45)** → P5 (in the policy,
    item 7).
23. **Metrics and decisions under uncertainty (X33, X34)** → B5, B8.

Kept in the pool only: containers beyond CVMFS (X6), research software
practice (X9), simulation in HEP (X24), fairness (X23, except for the
Business School), debugging method and floating-point numerics (X46, X47,
as For the Curious), maps (X48).
