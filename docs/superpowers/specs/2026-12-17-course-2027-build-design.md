# Course 2027: the build design

Date: 17 December 2026. Branch `ff2027`. Planning only: no deck, page,
component or script is changed by this file.

This file merges four reviews of the curriculum plan
(`2026-12-13-curriculum-2027-design.md`, version 4, called "the plan" below):
flow and connections, mathematics, style and demos, content per week. It
decides what the plan left open and is the one input for the per-week build
briefs. Where it and the plan disagree, this file holds; the plan's sections
on assessment, the LLM policy and the pool stay as they are.

The owner, 17 December 2026: "Carefully review the entire curriculum, make
sure style is amazing and even across the slide decks, the content is well
laid out and one lecture connects to another (but is still self contained).
No sloppy wording. Derivations or mathematical expressions gradually and
explicitly introduced. Ample interactive visuals and demos." And: "lean
heavily on current course, but it's ok if you rebuild it, change ordering of
lectures etc. I wish to keep the same slides for physics faculty and
business school focusing on physics faculty."

Marks on numbers: **(checked)** = recomputed on the file on 17 Dec 2026
(section 10); *verify* = from memory or from a published value, to be
recomputed by the week's data script; *to compute* = not yet worked out.

## 1. Order and why

The order of the plan holds: P1–P14, then two presentation weeks.

| Week | Title | 2027 slug |
|--|--|--|
| P1 | Information and Data | `01-information-and-data` |
| P2 | Inside a Computer | `02-inside-a-computer` |
| P3 | The Command Line | `03-the-command-line` |
| P4 | Python and Environments | `04-python-and-environments` |
| P5 | Git and GitHub, Alone and Together | `05-git-and-github` |
| P6 | Algorithms and Data Structures | `06-algorithms-and-data-structures` |
| P7 | Data Visualisation | `07-data-visualisation` |
| P8 | Describing Data and Probability | `08-describing-data-and-probability` |
| P9 | Uncertainty of a Measurement | `09-uncertainty-of-a-measurement` |
| P10 | Fitting by Gradient Descent | `10-fitting-by-gradient-descent` |
| P11 | A Signal on a Background, and How a Collaboration Checks It | `11-a-signal-on-a-background` |
| P12 | Reproducible Workflows and Tests | `12-reproducible-workflows-and-tests` |
| P13 | From a Laptop to the Grid | `13-from-a-laptop-to-the-grid` |
| P14 | Machine Learning: from a Threshold to a Language Model | `14-machine-learning` |

Two reorderings were weighed and rejected.

- **P5 and P6 swapped** (shell, Python, algorithms, Git). For: algorithms
  continues Python, and volunteers break up three tool weeks. Against, and
  deciding: Git in week 5 gives the project its repository a week earlier
  (the project is the whole grade); "a dict of counts" in P6 becomes "bins"
  in P7 one week later; the owner approved this order on 14 Dec. The dry
  run of weeks 3–5 is answered by demos and room activities in P3, P4 and
  P5 (section 7), not by the order. P6 re-introduces list, loop and dict on
  its own slides.
- **P12 earlier.** Its example needs a fit (P10) and its known-answer test
  is P11's closure test. Instead the one-command thread starts in week 3
  (`rebuild.sh` in the P3 seminar, `environment.yml` in P4, both committed
  in P5, one script per hand-in from P7). P12 is three weeks before the
  presentations, not four as the plan says.

What changes inside the weeks (the order of the weeks does not):

1. **P1/P2 boundary cut once.** P1 follows one line of the Vilnius file
   down to bytes and bits and up to meaning. It keeps bits, bytes, 2^k and
   text. Binary addition, fixed-width integers, overflow, floats and
   text-against-binary formats move to P2, where the adder and the ROOT
   file need them. The checksum is named in P1 (one readout, one row of the
   record card) and derived in P3. The data plan and personal data move to
   P12. The Lithuanian statistics export is the P1 seminar's file, not a
   second lecture data set. ATLAS record 328 is P1's CERN link, not a data
   set.
2. **P2's file is the table of record 401** (CSV against ROOT). Its machine
   check asks about its own 91 583 masses, not about another lecture's file.
3. **P7's anchor is the Vilnius daily maxima.** Checked today: 42 439
   unflagged daily maxima have two peaks (1–2 °C and 20–21 °C) and a mean of
   10.4 °C in the dip between them, so the 2026 opening the lecturer liked
   survives on real data, and the 35 weather slides and five demos of L07
   port from hours to days. To keep the Vilnius record to three lectures at
   three depths (P1 one month of raw lines, P7 all daily maxima, P10 yearly
   means), **P14 no longer uses it in the lecture**; measuring an LLM
   against NOAA's flags stays in the P14 seminar.
4. **P8 runs on the penguins throughout.** Berkeley 1973 is the one outside
   case for Simpson's paradox; the severe-COVID table goes to For the
   Curious (the same demo takes it by props, and the skip list lets the
   lecturer swap it in). No number of the generated weather log remains.
5. **P9 runs on its two files only.** Independence and the systematic are
   taught on Michelson's five experiments; propagation on Rutherford and
   Geiger's rate. The Vilnius July check and the D⁰ lifetime leave the deck.
6. **P10 keeps Lecture 9's arc on real yearly means.** It opens on the ten
   years 2015–2024, whose slope is not significant (+1.05 ± 0.80 °C per
   decade, checked), and ends on 34 and 64 years. The planets are the short
   last part (a known answer, 1.5); the D⁰ peak moves to P11.
7. **P11's sample is cut down to make significance a lesson.** The full file
   gives a peak of about 119 standard errors (checked); the first 100 rows
   give 2.5 and the first 200 give 5.5. The second half uses the first
   half's fit as the object of every practice, and still stands alone.
8. **P13 follows one LHCb collision from the detector to a laptop.** NYC
   taxi leaves the lecture (CSV against Parquet is the seminar's). Quantum,
   White Rabbit, open hardware, CVMFS and Geant4 go to For the Curious.
9. **P14 is assembled from parts built earlier** (a dict of counts in P6,
   the 2×2 table in P8, the valley and the step in P10, signal against
   background in P11, a cut's kept share in P13), each returning as one
   recall slide. The chain rule and backpropagation go to For the Curious.
10. **Every deck is two or three parts that stand alone**, so a Business
    School block can take a part without the physics-specific one, and the
    folds of the plan's 4.3 need no rewriting.
11. **Build order:** the demo kit and the data scripts first, then P10 as
    the reference deck (it is Lecture 9's model part and has the most
    existing demos), then P1 to P14 in teaching order. The plan's "P1
    first" would fix every form on the week with the most new components.

## 2. Week table

Every deck: `"style": 2027` and `"timing": "notes"` in the manifest; aim
115 min on the main path (P4: 105, split 105/135), 60–70 main-path slides.
Minutes below are budgets for the notes' `(~N min)`.

### P1 · Information and Data

- **Data.** Vilnius station, daily, NOAA GHCN-Daily `LH000026730`
  (by-station CSV, US government data). 51 041 rows, 1 Jan 1881 to 24 Aug
  2025, 16 columns (checked). Values in tenths of a degree; three attribute
  characters per value (measurement, quality, source); a blank for a day
  not measured. The lecture uses July 2025: 31 rows, `TMAX` on 26 of them
  (checked).
- **Opening.** One line of the file (31 July 1915: `TMAX` is `  204`,
  attributes `,,E`) and one number: the mean daily maximum of July 2025 is
  24.7 °C from 26 days; the same file gives 247.2, 207.4 or 20.7 when the
  tenths or the missing days are missed (checked). Kept in the notes: what
  must be known so that two people get the same number from one file.
- **Parts.** (1) Information, 38 min: bit, byte, 2^k patterns, text as
  bytes (ASCII, UTF-8, Lithuanian letters, bytes read by the wrong table),
  one line of the file byte by byte, Mariner 4 (symbols plus a rule).
  (2) One file, two answers, 48 min: the data card; the mean two ways;
  units, blanks, flags (two values flagged `X`: 168.0 °C on 10 July 1904,
  198.0 °C on 27 August 1911, checked); kinds of variables; decimal point
  and comma (one slide); then what an LLM is in three slides, a prompt as a
  specification and the machine check (minutes 68–86). (3) What a result
  needs, 25 min: provenance and licences on record 328, a result as a
  number, its ± and how it was made, the four aims, the LLM policy, the
  project and the grade. Answer, recap.
- **Mathematics.** 2^k; bits needed for N things, in words; a mean in
  words; a share (section 5).
- **Reuse.** L03: "Binary: Base 2", "Counting from 0 to 4 in Binary", "Byte
  = 8 Bits", "n Bits Hold 2ⁿ Values", "The ASCII Table", "Unicode and
  UTF-8", "Mojibake". L01: "Mariner 4", "The Mean Temperature, Computed Two
  Ways" (rebuilt), "The Four Aims" (one slide), at most 3 clips. L02: "The
  Unit of Each Column", "How Missing Values Are Marked", "Kinds of
  Variables", "Decimal Point and Decimal Comma", "The Parts of a Data
  Record", "Open-Data Licences", "−999 in a CERN File". L11: "From a Prompt
  to the Next Token", "What an LLM Is Not". Cut: "Before and After",
  "A Show of Hands", "Habits", "Learning Outcomes", "The Definition of
  Data", 16 of 19 instrument clips; the editor and Markdown go to the
  seminar.
- **Machine check.** "What was the mean maximum temperature in July 2025?"
  on the by-station file. Check: the order of magnitude; the days used (26
  of 31); the flags counted (none in that month).
- **CERN.** CERN Open Data record 328: DOI, files, checksums, licence, its
  `-999.0`; ATLAS and CMS as two independent experiments.
- **Seminar.** VS Code, a project folder, a README in Markdown; a State
  Data Agency export (decimal commas, `;`, Windows-1257; *verify licence*)
  opened in VS Code and the Hex Editor and described in the README; one
  number asked of an LLM live and checked. Project: the question, the data
  source, `AI_USE.md`. From Seminars 1 and 3.

### P2 · Inside a Computer

- **Data.** The table of CERN Open Data record 401 (LHCb D⁰ → K⁻π⁺
  candidates) in two forms: `D0_KPi.csv`, 91 583 rows × 4 columns,
  3 926 142 bytes; `MasterclassData.root`, 1 289 541 bytes (*verify* that
  it holds the same rows, and its licence). It marks nothing as unknown;
  what it hides is that one table has several sizes.
- **Opening.** The first row's mass, 1880.649: 8 bytes as text, 4 as a
  float32. The whole table: 3.9 MB as CSV, 1.7 MB gzipped, 1.3 MB as ROOT;
  predicted as four float32 columns, 91 583 × 4 × 4 = 1 465 328 bytes. In
  the notes: where the bytes go.
- **Parts.** (1) Numbers in bits, 32 min: 8 switches and 256 patterns
  (recall), binary addition 7 + 1, AND, OR, NOT, the adder, integers of
  fixed width, 127 + 1 in 8 bits, floats (0.1), a row as text and as
  binary. (2) The machine, 45 min: the main parts of a computer;
  transistors and gates; transistors per chip 1971–2024 with the course's
  first log axis and its explainer; the CPU running a sum of eight numbers
  (fetch, decode, execute); clock and cores; memory from registers to tape;
  at most 3 clips. (3) Sizes and the operating system, 30 min: rows × bytes
  per row against the measured size; the machine check; processes, files
  and permissions; the deck ends on the process list. Answer, recap.
- **Mathematics.** Binary addition and the carry; truth tables; a float as
  sign × digits × 10^power; powers of ten and prefixes; the log axis.
- **Reuse.** L03: "Binary Addition: 7 + 1", "Logical Operations", "Integers
  of Fixed Width", "Overflow: 127 + 1 in 8 Bits", "Floating Point:
  Scientific Notation", "How the CPU Runs an Algorithm". L09: "The Main
  Parts of a Computer", "Transistors and Logic Gates", "Transistors per
  Chip, 1971–2024", "The Memory Hierarchy", the Branch Education clips.
  L02: "A Row as Text and as Binary". For the Curious: "float32: Sign,
  Exponent, Mantissa", "The Steps Between Floats", "Byte Order".
- **Machine check.** "How much memory do 91 583 masses take in Python?"
  Expected: 0.73 MB (8 bytes each, as an array). Measured on the `M`
  column: 2 998 976 bytes as a list, 732 744 as an array of doubles
  (content review; recompute). Check: `sys.getsizeof` on the list and on
  one item.
- **CERN.** The CERN Tape Archive as the slowest rung of `MemoryScale`
  (number to research); Timepix after the chips.
- **Seminar (new page).** A half adder and a 4-bit adder in a browser logic
  simulator (*verify* open source, no account); the laptop's process list
  and memory; the size of one typed table predicted, then measured as CSV,
  as a spreadsheet file and zipped. Project: the data file's format,
  encoding and size.

### P3 · The Command Line

- **Data.** The access log of NASA Kennedy Space Center's web server, July
  1995 (Internet Traffic Archive; *verify* address, terms, 1 891 715 lines,
  about 205 MB). One line: host, timestamp with the offset `-0400`,
  request, status, bytes. It writes `-` for unknown bytes and has malformed
  lines.
- **Opening.** One request line with its five fields, and the busiest hour
  of the month (*to compute*). In the notes: which hour, and how many lines
  were read to find it.
- **Parts.** (1) The shell starts programs, 30 min: what the shell does
  with a line, the parts of a command, paths, an error message read.
  (2) One filter at a time, 47 min: the two ends of a file, `wc`, two
  output streams, the pipe, `cut | sort | uniq -c` grown one stage per
  click, `sort -n`, `grep`, `awk`; then the machine check. (3) Repeatable,
  28 min: a checksum by hand (sum of bytes mod 256), then the command; the
  check against the source; `rebuild.sh` line by line; exit status and
  `set -e`. Answer, recap.
- **Mathematics.** A tally by key; a checksum as arithmetic on bytes; the
  share of lines a filter drops.
- **Reuse.** L04's frame ("The Number to Check", "The Check, Step by
  Step", "The Eight Steps, Answered") and "What the Shell Does with a
  Line", "The Parts of a Command", "Read an Error Message", "Read the Two
  Ends of a File", "Count the Lines and Bytes: wc", "Output and Errors Are
  Two Streams", "Standard Input: < and the Pipe", the one-filter-at-a-time
  slide, the checksum slides, "rebuild.sh, Line by Line", "Exit Status and
  set -e". Cut: installs (seminar), regular expressions (pool), programs
  and packages (P4), backups.
- **Machine check.** "Which hour had the most requests?" as an LLM's
  one-liner (the file is too large for a chat upload). Check: the count by
  `cut | sort | uniq -c`; lines read against `wc -l`; the hour as written
  and in UTC.
- **CERN.** The same commands on lxplus, at `rebuild.sh`.
- **Seminar.** Git Bash or zsh; a typed file counted, filtered and
  checksummed; the log fetched with `curl` for the showcase; `rebuild.sh`.
  Problem on another file: the August 1995 log has no lines from 1 August
  14:52 to 3 August 04:36 (*verify*), an absence `uniq -c` never shows.
  From Seminar 4.

### P4 · Python and Environments (split 105/135)

- **Data.** Mauna Loa monthly CO₂, NOAA GML `co2_mm_mlo.csv`: 40 comment
  lines starting `#`, a header, 824 months from March 1958 (checked; it
  grows by a row a month). Columns: year, month, decimal date, average,
  deseasonalized, ndays, sdev, unc. The marks sit in `ndays` (`-1`), `sdev`
  (`-9.99`, 196 months) and `unc` (`-0.99`), not in `average` (checked).
- **Opening.** A spreadsheet whose AVERAGE of `sdev` counts the 196 marks,
  beside the script's value; and the rise: 315.98 ppm in 1959, 427.35 ppm
  in 2025; 8.6 ppm in the decade from 1959, 26.3 ppm in the decade to 2025
  (checked). In the notes: why a script and not a spreadsheet.
- **Parts.** (1) A spreadsheet and a script, 12 min: the 65 536 rows of
  `.xls`, the 15 841 cases, the mark in an average. (2) One program grown
  in steps, 55 min: a name, a list of twelve monthly values, `float()`,
  a loop with a running total, the `if` that skips a mark, the file read
  line by line, the `#` lines skipped, a function for a yearly mean, the
  rise per decade as difference ÷ time. (3) Modules, packages,
  environments, 30 min: a module, `import`, a package, an environment,
  activation and PATH, `environment.yml`, a traceback read from the last
  line up; the machine check. Recap.
- **Mathematics.** The accumulating loop (named Σ in P8); `sum / len`; a
  rate as difference ÷ time (named *a* in P10); the remainder `%`.
- **Reuse.** L05: "The Old .xls Format Holds 65 536 Rows", "Spreadsheet
  Errors in Published Research", "A Name for a Value: =", "A list: Values
  in Order", "Text Is Not a Number: float()", "for: Once for Each Item",
  "The Loop, Turn by Turn", "Skip the −999 Rows: continue" (on the marks),
  "Read a File: open", "Write a Step Once: def", "A Module", "Use the
  Module: import". Parked: "Anatomy of a Traceback", "Three Kinds of
  Error". L04 and L05: the five package and environment slides. Cut: the
  type catalogue, the figure and JSON slides, classes.
- **Machine check.** "Python for the rise of CO₂ per decade" on the file.
  Expected: an import the environment lacks; the `#` lines or the marks
  read as data. Check: run it in the environment; read the traceback; the
  first and the last full year by hand.
- **CERN.** `uproot`: a package that reads a ROOT file without ROOT.
- **Seminar.** Miniforge, the `analysis` environment, a script and a
  module, `environment.yml`. Problem on another open file (chosen and
  verified at build). From Seminar 5.

### P5 · Git and GitHub, Alone and Together

- **Data.** The history of ROOT (github.com/root-project/root, LGPL; the
  number of commits *to count*), for reading; and a practice repository
  built on the slides: a six-line script, a README and a 12-row table (the
  twelve monthly CO₂ means of 2024 from NOAA's file, source on the slide).
  A history marks what it does not know by what was never committed.
- **Opening.** One commit of ROOT read line by line: who, when, which
  lines. In the notes: who changed one line of a file, and when.
- **Parts.** (1) Alone, 62 min: versions kept as copies; a file as a
  sequence of changes; a change as a diff (−1, +1); the four places (add,
  commit, push, each one step); `git status`; what a commit keeps; the log
  on ROOT; restore and revert; a remote as a second copy; the machine
  check at the diff. (2) Together, 50 min: two ways to work together; the
  second push refused; a merge conflict (one slide); fork, pull request,
  review and merge, read on one real pull request of ROOT; who changed the
  raw table (the answer); a key pushed by mistake and `.gitignore`. Recap.
- **Mathematics.** None new. A commit id as a checksum of its content
  (recall); halving a history in words (about 16 tests for 60 000 commits).
- **Reuse.** L06: "Versions Kept as Copies", "A File as a Sequence of
  Changes", "Where a Change Goes: add, commit, push", "What Git Sees: git
  status", "What a Commit Keeps", "A Change, Seen as a Diff", "Reading the
  History: log", "Undo an Edit: restore", "Take Back a Commit: revert",
  "A Remote Is a Second Copy", "Both Commit, the Second Push Is Refused",
  "A Merge Conflict", "Fork", "Open a Pull Request", "Review and Merge".
  Live terminal slides: 3, not 8. To the seminar: settings, SSH keys,
  two-factor set-up, conflicts in the editor. For the Curious: amend, tags,
  the object model.
- **Machine check.** To an agent: "clean the data and update the README".
  Check: `git diff --stat` beside the one file it was asked to change; the
  raw table must not change; `git restore`.
- **CERN.** Merge requests and review of experiment software; the real pull
  request of ROOT is the example.
- **Seminar.** A repository published; in pairs a fork, a pull request and
  a review on a practice repository made in class. From Seminar 6.

### P6 · Algorithms and Data Structures

- **Data.** GHCN's station list `ghcnd-stations.txt` (NOAA NCEI, US
  government data): 133 041 lines on 14 Dec 2026, ordered by station id;
  id, latitude, longitude, elevation, name. An unknown elevation is written
  `-999.9` (*verify* in NOAA's readme), so "the lowest station" found by
  sorting is a mark.
- **Opening.** One station, `LH000026730`, among 133 041: found by
  scanning in up to 133 041 steps (its line number *to compute*), by
  halving in at most 18. In the notes: how many steps, and why so few.
- **Parts.** (1) Searching, 30 min: a list in memory as numbered cells
  (recall); a scan with a step counter; halving on the sorted list; log₂ N
  as the number of halvings. (2) Sorting, 28 min: volunteers; selection
  sort and merge sort with comparisons counted; the median as the middle of
  the sorted list. (3) Cost, 22 min: steps counted for N, N log₂ N and N²;
  the nearest pair of stations (8.85 × 10⁹ distances); a measured log–log
  plot (log axis recalled). (4) A dict, 28 min: a hash written as
  arithmetic, buckets, a lookup; the machine check; a tally per country
  code as the last object. Answer, recap.
- **Mathematics.** log₂ N; N, N log₂ N, N²; the median; the remainder as a
  bucket number.
- **Reuse.** L03: "What an Algorithm Is", "The Largest Number, Step by
  Step". L05: "A dict: Values Found by a Name", "Four Containers".
  Otherwise new.
- **Machine check.** "Find which of these 2000 station ids are in GHCN's
  station list." Expected: membership tested in a list inside a loop, up to
  2.7 × 10⁸ comparisons. Check: time it against a set; count the steps.
- **CERN.** Track finding joins hits in pairs and triplets; LHCb's first
  trigger level runs on GPUs at 30 MHz (*verify*). After the N² slide.
- **Seminar (new page).** Searches and sorts on the station list timed with
  the standard library (`bisect`, `time`); a dict keyed by id. Problem: the
  2000 ids, or the nearest pair within one country. Project: the slowest
  step of the analysis and its cost.

### P7 · Data Visualisation

- **Data.** The daily maximum temperatures of the Vilnius record
  (`LH000026730`, `TMAX`): 42 719 values in 51 041 rows, 280 with a quality
  flag (checked). Gallery sources, each with a source line on its slide:
  Gapminder / Our World in Data (CC BY 4.0), the US Census (Wilke), Maunga
  Whau's elevation grid.
- **Opening.** 42 439 unflagged daily maxima in bins of 1 °C: two peaks,
  at 1–2 °C (2016 days) and 20–21 °C (1490 days); the mean, 10.4 °C, lies
  in the dip (about 1000 days per bin) (checked). In the notes: what one
  number hides that a figure shows.
- **Parts.** (1) A histogram, 30 min: values walk into bins; the bin
  width from 10 °C to 0.05 °C (the comb at the file's step of 0.1 °C); a
  density; the machine check. (2) The parts of a figure, 25 min: axes,
  units, legend; an error bar read by repetition; a curve through points
  and a point far from it, in words; the log axis restated. (3) Channels
  and chart choice, 30 min: position, length, colour, area; palettes;
  amounts, distributions, associations, time. (4) Misleading and honest,
  25 min: bars that do not start at zero, picked ranges, pairs of bad and
  honest figures (two or three more than in 2026). Answer, recap.
- **Mathematics.** A bin and a density; an error bar and a pull read, not
  derived; √ in words; *r* read from panels; no Σ, χ² or s/√N on a slide.
- **Reuse.** L07 throughout: about 75 slides of its 106. The histogram
  slides move to the front; `ax.plot` and "Saving a Figure" go to the
  seminar; the titles lose their formulas ("An Error Bar on a Count", "The
  Fitted Curve", "A Pull"); in-plot titles removed; gallery figures placed
  with `fig-fill`.
- **Machine check.** "Plot the distribution of the daily maximum
  temperature." With the two flagged values in, ten default bins span
  −27.0 to 198.0 °C and three of them hold all but two days (checked);
  without them the default width is 6.2 °C, off the file's step. Check:
  the range, the flag column, the bin width against the step.
- **CERN.** An approved LHCb plot with its "Preliminary" label, in the
  parts of a figure.
- **Seminar.** Matplotlib. Showcase on the daily maxima, the machine-check
  prompt run live. Problem on another file: Old Faithful's 272 waiting
  times (mean 70.9 min, median 76 min, two peaks; checked; *verify*
  licence). From Seminar 7.

### P8 · Describing Data and Probability

- **Data.** Palmer penguins (`palmerpenguins`, CC0): 344 rows, 8 columns;
  `NA` for 2 birds without measurements (rows 4 and 272) and 11 without sex
  (checked). One outside case: UC Berkeley graduate admissions 1973 (R's
  `UCBAdmissions`, 4526 applicants in 24 counts), introduced on its own
  short card.
- **Opening.** 342 flipper lengths in bins of 5 mm: peaks at 190–195 mm
  (62 birds) and 215–220 mm (36); the mean, 200.9 mm, between them; the
  median 197 mm (checked). In the notes: which one number describes this
  table, and what it leaves out.
- **Parts.** (1) Describing, 55 min: five checks, each with a count; 342
  of 344 and why values are missing; Σ, the mean, deviations, s² and s on
  four bill lengths (39.1, 39.5, 40.3, 36.7 mm), then on all 342 (43.92 mm,
  s = 5.46 mm, checked); N − 1 with both numbers; median and percentiles;
  the machine check. (2) Probability and groups, 55 min: probability by
  counting on species and island (P(Adelie | Dream) = 56/124 = 0.45,
  P(Dream | Adelie) = 56/152 = 0.37, checked); the rapid test, 265 / 663 =
  0.40; twenty looks as a ladder of powers, 1 − 0.95²⁰ = 0.64; bill depth
  against bill length, *r* = −0.24 over all birds and +0.39, +0.65, +0.64
  inside the species (checked); Berkeley 1973, 44.5 % against 30.4 %, as a
  weighted mean; what allows the word cause. Answer, recap.
- **Mathematics.** Σ, x̄, deviation, s², s, N − 1; P(A), P(A | B),
  independence, a power of a probability; the weighted mean as a table;
  *r* read (its formula in For the Curious). No covariance, no variance of
  a sum.
- **Reuse.** L08: "How Files Mark a Missing Value", "Five Checks, Each
  with a Count", slides 16–24 (Σ to percentiles), slides 27–36
  (probability by counting, the rapid test). L14: "What Allows the Word
  Cause", "The Chance of a False Alarm in Twenty Looks". For the Curious:
  the severe-COVID table by age, Bayes' rule, the derivation of N − 1, the
  formula of *r*.
- **Machine check.** "What is the mean bill length?" Check: the count, 342
  of 344; dropped against filled with 0: 43.92 against 43.67 mm (checked).
- **CERN.** Data-quality flags: runs marked good or bad before analysis.
- **Seminar.** pandas: checks and a summary table. Showcase on the
  penguins; the problem, with planted errors, on another open table. From
  Seminar 8.

### P9 · Uncertainty of a Measurement

- **Data.** Rutherford and Geiger's α-particle counts, 1910: 2608
  intervals of 7.5 s, 10 097 particles, mean 3.87 per interval (*verify*).
  Michelson's 100 measurements of the speed of light, 1879 (R's `morley`):
  5 experiments of 20 runs, values minus 299 000 km/s. Neither has a mark
  for "unknown"; the second hides a systematic error.
- **Opening.** 299 852.4 ± 7.9 km/s from 100 measurements, 59.9 km/s or
  7.6 standard errors above *c* = 299 792.458 km/s (checked). In the notes:
  what a ± says, and what it cannot say.
- **Parts.** (1) Counts, 50 min: the table; dice in the room; a count
  scatters by its root (s = 1.92 against √3.87 = 1.97, *verify*); a share
  and its ±; the Gaussian in four clicks on Michelson's values; the areas
  68.3, 95.4, 99.7 %, counted on the data (67 and 97 of 100 inside ± s and
  ± 2s, checked). (2) A mean and its ±, 58 min: independent spreads add in
  squares; s/√N from that, 79.0, 39.5, 7.9 km/s for N = 1, 4, 100; the
  machine check; the five experiments (means 909.0, 856.0, 845.0, 820.5,
  831.5 scatter by 34.4, giving ± 15.4, not ± 7.9; *c* is still 3.9
  standard errors away; checked); statistical and systematic; propagation
  by a nudge, then a factor and a sum; comparing two numbers; writing a
  result. Answer, recap.
- **Mathematics.** n ± √n; μ, σ, *e*, z; σ_a² + σ_b²; s/√N; propagation by
  a nudge *h*; |a − b|; the ± of a share. Poisson's expression, the product
  rule for relative uncertainties and the derivation of N − 1 in For the
  Curious.
- **Reuse.** L08: "The Gaussian Curve", "The Areas Under the Gaussian",
  "The Standard Error of a Mean", "What ± One Standard Error Means",
  "Writing a Result with Its ±". L14: "Comparing Two Numbers". Parked 09
  deck: "From Binomial to Poisson", "√N, Checked on the Mass Column" as
  patterns. L10: "An Error Bar on a Share".
- **Machine check.** "The speed of light from Michelson's 100
  measurements, with its uncertainty." Check: the distance to *c* in
  standard errors; the scatter of the five experiment means against ± 7.9.
- **CERN.** One PDG entry quoted with its statistical and systematic
  parts, after the five experiments.
- **Seminar.** NumPy: an uncertainty checked by simulation and by
  propagation. From the parked NumPy seminar.

### P10 · Fitting by Gradient Descent

- **Data.** Yearly mean temperatures of Vilnius from `TAVG` of
  `LH000026730`: a year counts with at least 350 days; 9 years of the
  record have fewer than 360 (1941 has 212; checked). The eight planets'
  periods and distances (NASA planetary fact sheet).
- **Opening.** Ten years, 2015–2024: +1.05 ± 0.80 °C per decade. From
  1991, 34 years: +0.55 ± 0.11. From 1961, 64 years: +0.39 ± 0.06
  (checked). In the notes: whether Vilnius is warming, by how much, and how
  sure the number is.
- **Parts.** (1) One number, 30 min: four yearly means (2021–2024: 7.05,
  7.55, 8.46, 9.32 °C); the miss of each value, its square, S; the mean is
  the minimum of S; the derivative from nudges (h = 1, 0.1, 0.01), then
  the algebra; the step μ ← μ − η dS/dμ. (2) A line, 30 min: f(x) = a x + b
  on the ten years; nudging a; ∂S/∂a; the map of S, then the valley and the
  walk downhill. (3) The ± of the slope, 35 min: the uncertainty of one
  yearly mean (the scatter about the line, 0.64 °C; the year-to-year
  differences ÷ √2 give 0.55 °C, checked); z_i, χ²; Δχ² = 1 shown first for
  the mean, where the answer is known; the slope's ±; the start year; the
  machine check; a higher degree. (4) A known answer, 10 min: the planets
  on linear and on log axes, slope 1.4997 (*verify*). Answer, recap.
- **Mathematics.** f(x) = a x + b, d_i, S, the derivative as a nudge, ∂,
  η and ←, σ_i, z_i, χ², Δ, σ_a; a power law as a line on log axes. The
  closed-form slope, the normal equations and the likelihood in For the
  Curious.
- **Reuse.** L09 slides 27–73, renumbered on the real means: "The Miss of
  Each Value", "The Minimum of S Is the Mean", the secant-to-tangent
  slides, "Gradient Descent", the surface slides, "Error Bars", "The
  Scatter of the Yearly Means: σ", χ² and Δχ², "Overfitting". The D⁰ second
  example leaves (P11). Every formula enters through `FormulaSteps`.
- **Machine check.** "Is Vilnius getting warmer? Fit the yearly means."
  Check: the slope's ± by Δχ² = 1; the slope from 1961, 1991 and 2015
  side by side.
- **CERN.** Minuit, written at CERN in the 1970s (iminuit today), after
  "Gradient Descent".
- **Seminar (new page).** SciPy: a fit with parameter uncertainties and
  residuals. Problem on other files: the exoplanets' periods and distances
  on log axes; Mauna Loa as a line against a curve.

### P11 · A Signal on a Background, and How a Collaboration Checks It

- **Data.** `D0_KPi.csv`, CERN Open Data record 401: 91 583 candidates;
  `M`, `PT`, `TAU`, `IPCHI2`. All rows but 3 lie in 1808–1920 MeV/c²; two
  stray rows (1766.2 and 2453.7) set the file's range (checked). The
  selection already cut the mass window: what lies outside is not in the
  file.
- **Opening.** The same peak in the first 100 candidates (57 seen where
  40.8 are expected: 2.5) and in all 91 583 (55 112 against 33 377: 119),
  counted in the window 1841–1889 MeV/c² against two sidebands (checked).
  In the notes: when a bump is a signal.
- **Parts.** (1) A signal on a background, 62 min: the card; a count per
  bin and its √n (recall); count and subtract with sidebands, N_sig and
  N_bkg; the candidates slider; z = N_sig / √N_bkg; the tail area for 3 and
  5; the fit of a Gaussian on a line as P10's χ² with a two-part model;
  pulls; the mass against the PDG value and the width as resolution; the
  machine check. (2) How a collaboration checks it, 45 min: twenty looks
  on background-only spectra; the procedure fixed on the sidebands before
  the window is opened (blinding); a second range and background shape
  (cross-check); the same fit on a generated peak of known yield (closure
  test); a second person's code on the same file (independent analysis);
  the review chain; the 750 GeV excess, December 2015 to August 2016 (local
  and global significances, *verify*); the Higgs in 2012. Answer, recap.
- **Mathematics.** σ_i = √n_i per bin; N_sig, N_bkg; z of a yield; the
  one-sided tail area (p-value) as a table: 0.16, 0.023, 0.0013,
  2.9 × 10⁻⁷; look-elsewhere as 1 − (1 − p)^(windows).
- **Reuse.** L09: "The Data: K⁻π⁺ Pairs from LHCb", slides 52–54. L07: "A
  Pull". L08: "The Areas Under the Gaussian". L14: "120 Ways to Select
  Rows", "Decide Before You Look", "A Result at an LHC Experiment",
  "Review and Repetition". For the Curious: OPERA, the likelihood fit of
  the lifetime.
- **Machine check.** "Fit the D0 mass peak in D0_KPi.csv." A default
  histogram over the file's range has bins 68.7 MeV/c² wide: three of the
  ten hold all rows but one (checked); a single Gaussian has no background. Check: the
  range; the sidebands; the pulls; the mass against 1864.84 ± 0.05 MeV/c²
  (edition named).
- **CERN.** The lecture's second half; the Higgs discovery by ATLAS and
  CMS, each at about 5.
- **Seminar (new page).** SciPy (iminuit optional): the D⁰ yield and mass
  from a procedure fixed on the sidebands first; planted errors. Project:
  the selection and checks written in the README before the result is
  looked at.

### P12 · Reproducible Workflows and Tests

- **Data.** Two independent analyses of the global temperature: NASA
  GISTEMP v4 (US government) and HadCRUT5 (Met Office and CRU, Open
  Government Licence, *verify*), about 145 years each, published against
  different reference periods (1951–1980 and 1961–1990, *verify*). GISTEMP
  writes `***` for months not yet available (*verify*).
- **Opening.** The results folder deleted and rebuilt by one command, the
  two checksums equal; and one number, the difference of the two trends
  (*to compute*). In the notes: what makes a result rebuildable by another
  person.
- **Parts.** (1) A chain of files, 28 min: the card; two downloads, two
  tables on one baseline, one figure, one number; `rebuild.sh`; delete and
  rebuild; out-of-date steps; the chain as rules. (2) Tests, 24 min: a mean
  by hand; `assert`; a tolerance; a test must be able to fail; the trend
  function given a line of 0.20 °C per decade returns 0.20; the machine
  check. (3) Environments and a fresh clone, 22 min: a version changed a
  last digit (rebuilt on this file); ranges and pins; a fresh environment;
  a fresh clone. (4) Data others can use, 22 min: the two teams' agreement;
  REANA and Zenodo; FAIR; a data plan on one page; personal data. Recap.
- **Mathematics.** A tolerance |a − b| ≤ tol (recall); a baseline as a
  subtracted mean.
- **Reuse.** L09 slides 74–83 ("The Analysis as a Chain of Files", "A
  Script for the Chain", "Rebuild and Compare", "Out-of-Date Steps", "The
  Chain as Rules"). L12 tests (slides 19–32) and environments (33–45).
  L13: its diagram, "A Test with a Known Answer". L14: FAIR, data plan,
  personal data (slides 47–56). Not reused: L12 modules and objects.
- **Machine check.** "By how much do GISTEMP and HadCRUT5 differ in 2024?"
  A plain subtraction carries the offset of the two reference periods.
  Check: both moved to one period first; the known-answer test. The fresh
  clone of an LLM's "reproducible" version is the seminar's live piece.
- **CERN.** REANA, CERN Analysis Preservation and Zenodo, after "one
  command".
- **Seminar.** Snakemake on six Baltic stations (Seminar 9 of 2026,
  written; to be tested in a room and on Windows): rebuilt from nothing,
  one test, a pinned `environment.yml`.

### P13 · From a Laptop to the Grid

- **Data.** `D0_KPi.csv` (record 401) again, introduced on its own card:
  the column `PT`. What a cut hides is what it removed.
- **Opening.** 40 MHz of bunch crossings, and a cut `PT` > 6000 MeV/c that
  keeps 4 % of the candidates and loses 89 % of the D⁰ (signal to
  background from 0.78 to 4.95). In the notes: how the data of one
  collision gets from the detector to a plot on a laptop.
- **Parts.** (1) Choosing in time, 55 min: 40 MHz and the bandwidth to
  disk; the trigger chains of ATLAS, CMS and LHCb; the FPGA; a CPU and a
  graphics card; four kinds of chips; the card; a cut on `PT` as a 2×2
  table with its efficiency and its ±. (2) Many machines, 55 min: work that
  splits and work that does not; the room adds in pairs; Amdahl's law from
  two times (100 s, 95 s of it split over 12 cores: 12.9 s, 7.74 times;
  never under 5 s: at most 20); the machine check; moving a terabyte and
  the limit set by light; the batch system (one slide); the WLCG and the
  Data Centre clips; the web at CERN in 1989. Answer, recap.
- **Mathematics.** Speed-up = 1 / ((1 − f) + f ÷ cores); the efficiency of
  a cut, n / N ± √n / N (recall); rounds of pairwise addition as log₂ N
  (recall).
- **Reuse.** L09 slides 11–25 (the trigger chains, "A Trigger Cut on pT",
  "Parallel and Sequential Work", "Amdahl's Law", four clips). L15: slides
  14–16 (Amdahl from two times), "The Sum on Four Processes Is Slower",
  "Time to Move One Terabyte", "The Limit Set by Light", "What the Batch
  System Does", "The LHC Computing Grid", "The Job Goes to the Data". For
  the Curious: quantum computing, White Rabbit, the open hardware licence,
  CVMFS and Geant4.
- **Machine check.** "Make this sum faster with multiprocessing", on the
  sum of the `PT` column. Check: one process and four, both timed.
- **CERN.** The lecture's line: the triggers, the WLCG, the first website.
- **Seminar.** A run time measured; one step vectorised, one split over
  processes; a CSV against a Parquet read on NYC taxi trips (*verify*
  terms). From the parked Seminar 15.

### P14 · Machine Learning: from a Threshold to a Language Model

- **Data.** ATLAS Higgs machine-learning challenge 2014, CERN Open Data
  record 328, CC0: 818 238 simulated collisions × 35 columns, labelled
  signal or background; `-999.0` for undefined columns; the `Weight` column
  differs between the classes (*verify*). A public-domain text for
  next-word counts: Faraday, "The Chemical History of a Candle" (Project
  Gutenberg; *verify* the edition and word count).
- **Opening.** A classifier with an accuracy near 100 % that used the
  `Weight` column, beside the baseline "always background" (164 333 of
  250 000 training rows, *verify*). In the notes: what a model learned, and
  how to tell.
- **Parts.** (1) Classification, 55 min: the card; the baseline; one cut
  on one column and its four counts (recall); the threshold as a choice of
  costs; one neuron as a weighted sum, the boundary u = 0 as a line; from a
  step to the sigmoid; training as the downhill step (recall, two slides);
  the machine check; a hidden layer (one slide and one scene). (2) Language
  models, 55 min: from two classes to many; words become ids; which word
  follows which; the room as a next-word model; generating; one word of
  context is not enough; softmax in three clicks and the temperature;
  attention as a weighted mean over N² pairs; pretraining, parameters,
  instruction tuning; what an LLM is not; one prompt, five runs; what to
  check, and how. Answer, recap.
- **Mathematics.** u = w₁x₁ + w₂x₂ + b; the sigmoid at −2, 0, 2 (0.12,
  0.50, 0.88); the loss −ln p as a table (0, 0.69, 2.30, 4.61); the update
  w ← w + η (y − ŷ) x; softmax (2.0, 1.0, 0.1 give 0.659, 0.242, 0.099) and
  T. The chain rule as nudges, the likelihood and backpropagation in For
  the Curious.
- **Reuse.** L10: "The Baseline", "A Threshold", "Missed Frosts and False
  Alarms", "Weighted Sum, Bias, Step", "The Decision Boundary Is a Line",
  slide 32 (shares per bin), slide 45 (the two update rules as a table).
  L16: "The Threshold Is a Choice", "Data Leakage", "From Two Classes to
  Many". L11: "Words Become Ids", "Count Which Word Follows Which",
  "Generating Text", "One Word of Context Is Not Enough", "Softmax with a
  Temperature", "Attention: a Weighted Average", "Pretraining", "The Number
  of Parameters", "Instruction Tuning", "What an LLM Is Not", "What to
  Check, and How". About 15 of the 61 static figures.
- **Machine check.** "Train a classifier for signal against background and
  report the accuracy", asked five times in new chats. Check: the baseline;
  the accuracy with and without `Weight`; the spread of the five answers.
- **CERN.** The challenge itself (record 328); fast inference on FPGAs
  (hls4ml).
- **Seminar.** scikit-learn: a classifier with a baseline and a confusion
  matrix; an LLM measured like an instrument against NOAA's quality flags
  of the Vilnius record; optional: a classmate's repository cloned and its
  one command run. From the parked Seminars 10, 11, 16.

## 3. Connection map

### 3.1 The handover form

A deck never names another lecture on a slide. It connects through four
things:

1. **Recall slide.** An idea first built in an earlier week is derived
   again on this deck's own data, with one number, using the same picture
   (one drawing per notion, section 6.5). About 2 min. At most three per
   deck (four in P11 and P14), counted inside the 115 min. It applies the
   idea to new data; it does not summarise a past lecture.
2. **Recall line.** A symbol first laddered in an earlier week gets one
   `note-text` line at its point of use, with one number of this deck ("Σ
   adds over the 30 bins: 2 318 candidates"). Under 1 min.
3. **Exit object.** The Answer slide ends on an object of the kind the next
   deck opens with (a process list, a count per key, a mean with its
   spread, a valley), without saying so.
4. **Links in words** only off the slide: one `**Say:**` line in the note
   of the data-set slide and one in the note of the Answer slide; on the
   workbook lecture page two lines, "Uses" and "Used later in", with links;
   one workbook page "Course map" with the threads of 3.2.

`check-style.mjs` flags "last week", "next week", "Lecture N", "as we saw"
in visible slide text.

### 3.2 Threads

| Thread | Weeks, each on its own data | Carried by |
|--|--|--|
| How each file marks what it does not know | every week (the data card's last row) | the data card; the machine check |
| Doubling and halving | P1 2^k patterns → P6 18 halvings → P13 rounds of pairwise addition | `BitBulbs`, `HalvingSearch`, `PairSum` |
| Counting by key | P3 `cut \| sort \| uniq -c` → P6 a dict of counts → P7 bins → P8 shares → P9 counts ± √n → P11 a binned fit → P14 next-word counts | `PipeStages`, `TallyByKey`, `BinWidthExplorer`, `NextWordCounts` |
| Draw again | P7 an error bar by repetition → P8 twenty looks → P9 means of N → P11 background-only spectra → P14 five runs of one prompt | `CountAgain`, `TwentyLooks`, `MeanSpread`, `BumpHunt` (seeded) |
| Distance in units of uncertainty (z) | P9 Michelson, 7.6 → P10 pull and χ² → P11 significance | one definition, one letter |
| The 2×2 table of counts | P8 rapid test → P11 window and sidebands → P13 a trigger cut → P14 the confusion matrix | one table layout; `NaturalFrequencies`, `TriggerCut`, `ThresholdCounts` |
| Downhill on a valley | P10 S(a, b) → P11 χ²(μ, σ) → P14 the loss | `DescentValley`, `PeakValley`, the same engine |
| Rate of change | P4 rise per decade → P9 a nudge → P10 slope and derivative → P14 the update | `SecantTangent`, `PropagateBand` |
| Cost | P2 latencies → P6 steps counted → P13 timing and Amdahl → P14 N² pairs | `MemoryScale`, `CostCurves`, `AmdahlLaw`, `AttentionLines` |
| Checksum and hash | P1 named → P3 derived → P5 commit ids → P6 a hash table → P12 rebuild and compare | `TextBytes`, `HashBuckets` |
| One command | P3 `rebuild.sh` → P4 `environment.yml` → P5 both committed → P7–P11 one script per hand-in → P12 the chain | the seminar hand-ins |
| The machine check | every week, one form; P1 what an LLM is; P14 how it works | `MachineCheck` |
| CERN practice | one per week; P11 part 2 puts them in order | the CERN slide |

### 3.3 Per week: what it receives, what it hands on, its bridge slide

"Receives" is always re-derived in the deck (a recall slide or line).

| Week | Receives | Hands on | Bridge slide |
|--|--|--|--|
| P1 | nothing | a file is bytes plus a rule kept elsewhere; every file has a mark for "unknown"; a result is a number, its ± and how it was made; the form of the machine check; 2^k | "One Line of the File, Byte by **Byte**": the characters `204` are the bytes 32 30 34; 20.4 °C only by NOAA's rule |
| P2 | a value is a pattern of bits | a process and a file under a path (P3); memory as numbered cells and its latencies (P6); cores (P13); the log axis; predicting a size before measuring it | "One Mass, as Text and as **Bits**": 1880.649 in 8 bytes and in 4 |
| P3 | a file is bytes under a path; a program runs as a process | counting by key; a script with an exit status; a checksum; the shell's limit (arithmetic over columns) | "The Shell Is a Process That Starts **Processes**": `wc -l` counts the 0A bytes |
| P4 | a typed command starts a program; a line of a file is text | a script and `environment.yml` (P5); a loop with a counter (P6); the running total (P8); a rate (P10) | "A Number Read from a File Is **Text**": `315.71` is text until `float()` |
| P5 | a project is a folder of text files that change | a history with ids (P12); the pull request and review (P14 seminar); reading a diff; halving a history (P6) | "A Change Is Lines Removed and Lines **Added**" |
| P6 | a list and a loop; memory as numbered cells | sorted order and the median (P8); a dict of counts (P7); cost as steps (P13); N² pairs (P14); log₂ | "One Station Found by **Scanning**", then halved to 18 |
| P7 | a table with units; counting by key | the shape of a distribution (P8); an error bar to read (P9); points with a line (P10); the log axis again | "A Histogram Counts Values in **Bins**" |
| P8 | a histogram; the mark `NA`; the median by sorting | the mean and s (P9); the 2×2 table (P11, P13, P14); the product rule (P9, P11); the weighted mean (P14) | "342 Flipper Lengths in Bins of 5 **mm**" |
| P9 | the mean and s, on Michelson's values | the uncertainty of one point from the scatter of repeats (P10); √n (P11); z (P10, P11); statistical against systematic (P11); the ± of a share (P13, P14) | "The Spread of 100 Measurements and of Their **Mean**" |
| P10 | a mean and the uncertainty of one point; a rate | the valley and the step (P11, P14); pull and χ² (P11); a fit tried where the answer is known (P11, P12) | "The Minimum of S Is the **Mean**" |
| P11 | √n on a count; χ² made small by walking downhill; the Gaussian; twenty looks | a procedure fixed before the result is seen (P12, P14); signal and background in a window (P13, P14); the independent analysis (P12) | "A Count per Bin and Its **√n**" |
| P12 | a script, an environment file and a commit; a known answer | a graph of steps with independent branches (P13); a fresh clone rebuilt by one command (the presentations) | "The Analysis as a Chain of **Files**" |
| P13 | cores and memory tiers; cost as steps; a cut's four counts | a cut's kept share as a choice (P14); a GPU as many small multiply-adds (P14) | "Work That Splits and Work That Does **Not**" |
| P14 | a cut and its four counts; a loss and a downhill step; counts by key turned into shares; N² | to the presentations: the check log of `AI_USE.md` and the questions after the talk | "One Cut on One Column: Four **Counts**"; at the joint, "From Two Classes to **Many**" |

## 4. Notation registry

One registry for the course. It is kept as data
(`lectures/content/notation.json`), rendered to a workbook page, and
generated as a "Symbols" slide after each deck's Glossary. Demo components
take their symbol labels from it. `check-style.mjs` warns on a KaTeX token
that is not in it or is used before its week, and fails a 2027 deck on a
retired token.

| Symbol | Read as | Meaning | First week | Rule |
|--|--|--|--|--|
| 2^k, 10^k | two to the k | k doublings, k tenfold steps; k also counts bits, halvings, rounds | P1 | k is never cores or a class |
| N | – | how many values (rows, items) | P1 words, P6 symbol | never cores, never a count of events |
| log₂ N | log two of N | halvings until one is left | P6 | the base is always written |
| log₁₀ | log ten | tenfold steps; the log axis | P2 picture, P7 restated, P10 used | – |
| n, n_i | – | a counted number of events (in a bin, an interval, rows that pass) | P7 picture, P9 symbol | always n ± √n |
| i | – | which row, 1 … N | P8 | Python counts from 0: said once in P8 |
| j | – | which column, feature or parameter | P14 | – |
| x_i, (x_i, y_i) | x i | the i-th value; a pair, y the measured one | P8, P10 | – |
| Σ | sum | add over all rows | P4 the loop, P8 the sign | – |
| x̄ | x bar | mean of the data | P1 words, P4 code, P8 symbol | – |
| s², s | – | variance and standard deviation from data, with N − 1 | P8 | units through every step |
| √ | root | – | P7 words, P8 symbol | – |
| r | – | correlation coefficient | P7 read, P8 read with its number; formula in P8 For the Curious | never a residual |
| P(A), P(A \| B) | P of A given B | probability; "and", "or", "not" as words | P8 | no ∩, ∪ |
| p | – | one probability as a number (one look, a tail area) | P8, P11 | never a share of work |
| μ, σ | mu, sigma | centre and width of a Gaussian; Greek for the curve, Latin for the data | P9 | bare σ only as a Gaussian width |
| σ with a subscript | – | the uncertainty of that thing: σ_x̄ = s/√N, σ_i, σ_a, σ_stat, σ_syst | P9, P10 | – |
| ± | plus or minus | one standard error unless the slide says otherwise | P7 read, P9 defined | two significant digits |
| e | – | 2.718… | P9 | – |
| \|a − b\| | – | the size of a difference | P9 | – |
| z, z_i | – | a distance counted in uncertainties, (value − reference) / uncertainty; "pull" for a point against a fit, "significance" for a yield, spoken "five sigma" | P9, P10, P11 | never the neuron's sum; one letter in all three weeks |
| h | – | a small nudge of an input | P9, P10 | – |
| f(x) = a x + b | – | a the slope (unit of y per unit of x), b the constant term; the same b is the bias in P14 | P4 a rate in words, P10 | axes named in words where a letter would clash (P10's planets) |
| hat (μ̂, â, ŷ) | mu hat | computed from the fit or the model, not measured | P10, P14 | – |
| d_i | – | the miss, y_i − f(x_i): data minus model | P10 | one sign everywhere |
| S | – | Σ d_i² | P10 | never a speed-up or a signal |
| dS/dμ, ∂S/∂a | – | the slope of S in μ; in a with the others held | P10 | no ∇, no bold vectors |
| η, ← | eta; becomes | step size; the update | P10, P14 | – |
| χ², Δ | chi squared; change in | Σ z_i²; Δχ² = 1 | P10 (words only in P7) | – |
| m | – | invariant mass | P11 | – |
| N_sig, N_bkg | – | yields of signal and background | P11 | not S and B |
| c | – | speed of light | P9 | never a threshold: a threshold is "the cut" |
| f | – | the share of the work that splits | P13 | cores written as a word in the formula |
| x₁, x₂; w₁, w₂ | – | two columns of one row; their weights | P14 | one line says x_i was the i-th row in P8 |
| u | – | the score, w₁x₁ + w₂x₂ + b | P14 | not z |
| ln | natural log | the power of e that gives p | P14 | – |
| T | – | softmax temperature | P14 | nothing else |

Written as words: sigmoid, softmax, loss, speed-up, efficiency. Retired: θ,
r_i, S(N), p and s as shares of work, L, σ( ) as a function, ∝, λ and k! on
a main path, letters for a float's parts, capital Z.

New symbols per deck on the main path, at most: P1 2, P6 2, P7 0, P8 8,
P9 8, P10 10, P11 4, P13 1, P14 8; P2–P5 and P12 none.

## 5. Mathematics: the ladder and the ledger

**The ladder**, for every notion in the week of its first appearance, each
rung visible on a slide: (1) a picture or demo on the deck's data; (2) one
sentence in everyday words; (3) the symbols, one new symbol per click,
each with its name and how it is read aloud; (4) the deck's own number
pushed through with its unit (`FormulaSteps`); (5) a check (a nudge, a
count, a simulation, or the demo showing the same number). Small case
before the whole file: four values by hand, then N. One new symbol per
slide. Nothing asserted: a derivation longer than three lines goes to For
the Curious and its numerical check stays on the main path. Static KaTeX
only restates.

**The ledger** (notion: week of the ladder; later weeks recall it):

| Notion | Ladder | Recalled in |
|--|--|--|
| Power of two; bits needed for N things | P1 (bulbs: 2, 4, 8, 256; 51 041 rows need 16 bits) | P2, P6 |
| Mean, in words; a share | P1 (6428 ÷ 26 ÷ 10 = 24.7) | P4 code, P8 symbol |
| Binary addition, carry, truth table | P2 | – |
| A float as sign × digits × 10^power | P2 (0.1 is stored as 0.100000001490116) | – |
| Orders of magnitude; rows × bytes per row | P2 | P13 |
| Logarithmic axis | P2 (the same counts on a linear axis, then "each mark ten times the one below") | P6, P7, P10, P11 |
| Tally by key | P3 | P6, P7, P14 |
| Checksum | P3 (sum of bytes mod 256, then the command) | P5, P12 |
| Accumulating loop; `sum / len` | P4 | P8 as Σ |
| Rate: difference ÷ time | P4 | P10 as a |
| Remainder | P4 | P6 (a bucket) |
| log₂ N as halvings | P6 (a table of 18 rows; log₂ 133 041 = 17.02; 2¹⁷ = 131 072 < 133 041 ≤ 2¹⁸) | P13 |
| Cost: N, N log₂ N, N² | P6 (8 volunteers: 28 comparisons; then 133 041; 2.26 million; 8.85 × 10⁹ pairs) | P13, P14 |
| Median, percentile | P6 defined by sorting | P7 read, P8 used |
| Bin, bin width, density | P7 | P8, P9, P11 |
| Error bar; a curve through points; a pull | P7 read (picture, words, one number) | P9, P10 derived |
| Σ, x̄, deviation, s², s, N − 1 | P8 | P9, P10 |
| P(A), P(A \| B), independence, a power of a probability | P8 | P9, P11 |
| Weighted mean | P8 as a table | P14 three times |
| r | P7 read; P8 read on the scatter | – |
| n ± √n | P9 | P11, P13, P14 |
| The ± of a share, n / N ± √n / N | P9 | P13, P14 |
| Gaussian, z, areas | P9 (heights at z = 0, 1, 2, 3: 1, 0.61, 0.14, 0.011; then the areas) | P10, P11 |
| Spreads add in squares; s/√N | P9 (3 and 4 give 5; 79.0, 39.5, 7.9) | P10, P11 |
| Propagation by a nudge; a factor; a sum | P9 | P10 For the Curious with the derivative |
| Model, miss, S, derivative, partial slope, step | P10 | P11, P14 |
| Pull, χ², Δχ² = 1 | P10 | P11 |
| Power law on log axes | P10 | – |
| Yield, significance, tail area, look-elsewhere | P11 | P14 (words) |
| Tolerance | P12 | – |
| Speed-up, Amdahl's law | P13 (two times first, then the expression) | – |
| Score, sigmoid, loss, ln, softmax, T | P14 | – |

Three derivations that 2026 asserted are built from numbers on the slides:
s/√N from "independent spreads add in squares" (P9); Δχ² = 1 from the
standard error of the mean (P10); the neuron's update from the line's
update (P14).

## 6. Uniform deck elements

### 6.1 The skeleton

| # | Element | Form |
|--|--|--|
| 1 | Cover | `layout: cover` + `title`; aims rendered in words from frontmatter (`aims: [reproducibility, automation]`); term and week from the manifest; no emoji badge, no "Inspired by" line |
| 2 | Quote | slide 2, one sentence with its author |
| 3 | The data set | title "The Data: \<name\>"; a five-row table (what, who made it, address and licence, columns and size, how it marks what it does not know) and one row of the file verbatim; filled from `lectures/content/datasets.json`, so a file shared by decks shows the same facts; 2–3 min |
| 4 | Opening statement | by slide 4: one real number of the file, as a statement; the question it answers is in the note as `**Ask:**` |
| 5 | Parts | two to four, each opened by `layout: section`, `# Section **KeyWord**`, at most one statement line; no "Part N ·", no question; each part stands alone |
| 6 | Quick check | `<QuickCheck>`: a statement of the task, the answer on a click, under a title naming its topic; corner tag "Quick check"; one per sub-part, 4–6 a deck, 1 min each |
| 7 | Demo | `class: demo`, corner tag "Demo"; a title naming what is shown; at most one `note-text` caption with the numbers; the component with `fig-fill`; note with `**Do:**` (the presses and the numbers they give), `**Say:**`, `(~N min)`; at least 3 a deck, no upper limit as long as the lecture fits its time (owner, 22 Dec 2026) |
| 8 | With the room | `class: room`, corner tag "With the room"; a three-step diagram with the expected number; props listed in the lecture page's "For the lecturer" block; at least 1 a deck, 5 min |
| 9 | Live | `class: live`, corner tag "Live"; the lecturer types in a terminal; at most 3 a deck |
| 10 | Machine check | `<MachineCheck>`: a two-row table "By hand \| The machine" with what was asked, the tool, the date, whether code ran; then the check in one line; corner tag "Machine check"; right after the part whose number it checks, between minutes 50 and 80, never in the last 15 |
| 11 | CERN link | one slide, corner tag "CERN", the address in `note-text`; where possible the lecture's second example or its data set, not a list of addresses |
| 12 | Answer | one slide: the opening number, now with what the lecture added; ends on the exit object |
| 13 | Recap | one table `\| Part \| You can now \|`; its row labels equal the section keywords |
| 14 | For the Curious | `layout: section`, 0 min: derivations, second examples, extra demos |
| 15 | Check Yourself | `layout: section`, `<MCQ>`, 0 min |
| 16 | Glossary, then Symbols | generated; terms from `lectures/content/terms.json` (section 8), symbols from `notation.json` |

The last part is the lightest: a demo, the answer, the recap, at most
10 min after the last new idea. The lecture page's skip list names which
demo and which clip to leave out first.

### 6.2 A content slide

As the style guide, with these decisions:

- **Cards:** `card card-primary` with a padding class. `card-glass` leaves
  the vocabulary (its fly-in on a click moves into `.card`); the checker
  flags it in a 2027 deck.
- **Captions:** one form, a `note-text` line under the title. A card holds
  content, never a caption.
- **Credits and sources:** `<VideoPlayer credit="…">` draws the credit in
  `--dim` at the lower left; a figure's source line sits in the same place
  and type. At most 3 clips a deck.
- **Vocabulary across decks:** "efficiency" for the share of true cases
  kept ("also called sensitivity, recall" once, at first use in a deck);
  "false-alarm rate" for the share of non-cases kept ("fake rate" only in
  the detector context of P13 and P14, defined there); "purity" for the
  share of kept cases that are true; "cut" for a selection threshold;
  "miss" for data minus model ("residual" named once in P10); "mark" for
  how a file writes "unknown".

### 6.3 Time budget of a deck (by the notes)

Data-set slide 2–3; machine check 5–10; CERN 2; 4–6 demos × 3 = 12–18; one
with the room 5; at most 3 clips × 2.5 = 7.5; 4–6 quick checks × 1; recall
slides 4–8: 40–58 min. The other 57–75 min are about 40–50 schematic
slides.

### 6.4 Demo chrome

A kit in `components/demo/`, built before any new demo:

- `DemoFrame` (slots: plot, controls, readout; prop `instruction`: one
  imperative line of at most 60 characters, in `--dim` at the foot),
  `DemoSlider`, `DemoButtons` (`reset` always last), `DemoReadout` (tabular
  figures).
- `useDemoSync(name, state)`: presenter and audience show the same state;
  state restored on re-entry; print and overview show the opening state.
- `fmt.js`: U+2212, thin-space thousands, never "−0".
- `useAxis`: frame, ticks in, the sizes of `figure-look.css`.
- Seeded draws, so a note can quote the numbers.
- Rules: every number shown is the number used; plots in Figure Serif,
  controls in the slides' sans, diagram demos (trees, chains, tables) in
  the sans; a component holds no data constants and takes its data by a
  `src` prop; symbol labels come from `notation.json`; each header lists
  the numbers checked against the slides.
- Data: one script per week in `figures/src` reads the real file, writes
  `public/data/pNN_*.json` and prints every number the demos and slides
  show. The 2026 JSON files stay, so the 2026 decks remain deployable.
- A gate, `scripts/check-demos.mjs` (Playwright, under the flock lock):
  every slider at its minimum, middle and maximum, every button once; zero
  overflow, no "NaN", no hyphen before a digit, no "−0", the audience
  window equal to the presenter's; one screenshot per state.

Port order: the eleven P10 demos, then the four unsynced L07 ones, then
the rest as their decks are built.

### 6.5 Figure look

- `figures/src/style.py` stays the one source. `panel_label(ax, text)` is
  the only text above an axes; `save()` refuses `suptitle` and centred
  titles, as it refuses bitmaps.
- One "diagram" variant for box-and-arrow figures (Git, chains, hardware
  blocks), with its face stated. `git_*.svg` become `viz_git_*`, placed
  with `fig-fill`. Bulbs, gates and chips are SVG.
- Colours: the series colours enter `tokens.css` as `--c1` … `--c6`; one
  colour for a failure, `--warn`, in figures, slides and demos alike
  (`style.BAD` takes its value); demos read only tokens.
- **One picture per notion** (`figures/src/explainers.py`): error bar and
  √n; bin and density; log axis; Σ; box-plot whiskers; the Gaussian and its
  areas; the derivative as a slope; miss and pull; fit components and a
  tail area; the 2×2 table; a surface over two parameters. A later deck
  that needs the notion shows the same drawing on a recall slide with its
  own numbers.
- New static families: `bytes` (P1), `algorithms` (P6), `counts` (P9),
  `signal` (P11), `network` (P13).

### 6.6 What the checker adds

To `check-style.mjs`, failing a deck marked `"style": 2027`: `card-glass`;
a cross-lecture word in visible text; a retired or early notation token; a
`$$` block on the main path without a `FormulaSteps` block after it; fewer
than 3 `class: demo` or no `class: room`; more than 3 `class: live` or 3
clips; a `VideoPlayer` without `credit`; recap rows unequal to the section
keywords; a missing data-set slide, Quick check count outside 4–6, or a
machine check after the last section. The style guide gains a section
"Mathematics" (section 5 above), the handover form (3.1), the slide forms
(6.1) and the vocabulary (6.2) in the same commit as the checker.

## 7. Demo plan per week

"Room" is the demo with the room. NEW components are specified in section
9. Every week with a formula also uses `FormulaSteps`.

| Week | Room | Main-path demos | For the Curious or seminar |
|--|--|--|--|
| P1 | eight volunteers are one byte: count 0 to 5, then 01000001 = 65 = "A" | NEW `BitBulbs`, NEW `TextBytes`, NEW `TwoAnswers` | – |
| P2 | four volunteers are full adders passing a carry card for 7 + 1 | NEW `FloatBits`, NEW `GateAdder`, NEW `LogAxes` (transistors), NEW `FetchExecute`, `MemoryScale` (+ a tape row), NEW `RowsTimesBytes` | – |
| P3 | three rows are `cut \| sort \| uniq -c` on 24 paper slips of log lines | NEW `PathWalk`, NEW `PipeStages`, NEW `GrepLines`; magic-move for the pipeline | – |
| P4 | three students are the interpreter (one holds `total`, one `i`, one reads the values) | NEW `AverageWithMark`, NEW `TraceLoop`, `SmoothingWindow` on the monthly values (12 months: the cycle goes, the rise stays), NEW `TracebackSteps` | – |
| P5 | two volunteers edit one printed sentence, a third merges: a conflict on paper | NEW `GitPlaces`, NEW `CommitGraph`, NEW `DiffHunks` | – |
| P6 | eight volunteers sorted by height, comparisons counted aloud; one found by halving | NEW `HalvingSearch`, NEW `SortSteps`, NEW `CostCurves`, NEW `HashBuckets`, NEW `TallyByKey` (stations per country code) | – |
| P7 | a show of hands: "how many times larger is the first bar?" with the axis cut, then from 0 | `TallyByKey` (values into bins), `BinWidthExplorer`, NEW `CountAgain`, `AxisStartBars` (five July means of Vilnius), `PaletteHeatmap`, `BubbleChart` (+ a linear/log button), `TurningSurface` | `MonthHistograms`, `SmoothingWindow`, `TurningScatter` |
| P8 | everyone tosses a coin five times: with 30 people someone has five heads with probability 1 − (31/32)³⁰ = 0.61 | NEW `MeanMedianDrag`, `MissSquares` (the variance), NEW `CountsTable`, NEW `NaturalFrequencies`, NEW `TwentyLooks`, NEW `SimpsonSplit` | `SimpsonSplit` on the severe-COVID table; the 3D scene `hours-columns` is retired |
| P9 | each student rolls two dice ten times and reports the doubles; the counts scatter by about √n | NEW `PoissonCounts`, NEW `GaussianAreas`, NEW `AddInSquares`, `MeanSpread` (Michelson's values), NEW `SystematicShift`, NEW `PropagateBand` | – |
| P10 | a blindfolded volunteer finds the lowest point of a rope laid as a valley, one step per call | `MissSquares`, `SecantTangent`, `DescentSteps`, `DescentValley` (after the map of S), `LineDescent`, `SlopeChi2`, NEW `StartYear`, `PolyDegree`, `LogAxes` (planets) | `Chi2Valley`; `FitLine` in the seminar; `LeaveOneOut` and `MoreYears` are replaced by `StartYear` |
| P11 | the selection and checks written on the board, the result in a sealed envelope opened after the room has fixed them | NEW `CandidateCount`, NEW `PeakFit`, `PeakValley`, `GaussianAreas` (tail mode), NEW `BumpHunt`, NEW `BlindWindow` | – |
| P12 | two halves of the room compute one mean from one printed table by two written procedures and compare | `StaleChain` (the chain as props), NEW `TwoTeams`, NEW `KnownAnswerTests`; live: results deleted and rebuilt | – |
| P13 | the room adds 32 numbers in pairs, five rounds, against one student adding all 32, both timed | NEW `RateFunnel`, `TriggerCut`, `PairSum`, `AmdahlLaw` (relabelled f and cores), NEW `ProcessOverhead`, NEW `PacketRoute` | `MemoryScale`'s network row |
| P14 | the room is a next-word model: each row says the next word of a sentence from the text | `PerceptronPlayground` (two columns of record 328, labels u), NEW `ThresholdCounts`, 3D `xor-ridge`, NEW `NextWordCounts`, `SoftmaxTemperature` (words and scores from the counts), NEW `AttentionLines` | NEW `NudgeChain`, 3D `neuron-plane`, the learning rule |

Existing components and what each needs: `AmdahlLaw` relabel; `PairSum`,
`TriggerCut`, `PeakValley`, `TurningSurface`, `FormulaSteps`, `MCQ` as they
are; `VideoPlayer` a `credit` prop; `BubbleChart` palette to tokens and a
log button; `MemoryScale` a tape row; `StaleChain` the chain as props and a
rule panel; `SoftmaxTemperature` figure-look; `AxisStartBars` real values
with a source; `MeanSpread` a "random / in a row" switch; all descent demos
and the L07 demos a `src` prop, the kit's chrome and recomputed numbers.
`DescentValley` needs its box, three starts, two steepnesses and largest
stable η recomputed.

## 8. Term list

One list, `lectures/content/terms.json`: term, one-line meaning, the week
that first defines it, other names. A deck's glossary table takes its
meanings from it, so a term reads the same in every deck; a later deck that
uses a term defines it again on its slide in the same words.

| Week | Terms first defined |
|--|--|
| P1 | bit, byte, binary, hexadecimal, character encoding, ASCII, UTF-8, code point, file, format, CSV, column (variable), unit, mark (missing-value mark), quality flag, provenance, licence, DOI, checksum (named), mean, share, result, LLM, prompt, specification, machine check |
| P2 | transistor, logic gate, truth table, adder, carry, integer of fixed width, overflow, floating-point number, text format, binary format, CPU, instruction, clock, core, register, memory, storage, latency, order of magnitude, logarithmic axis, operating system, process, permission |
| P3 | shell, command, argument, option, path (absolute, relative), working directory, standard input, standard output, standard error, pipe, filter, tally, script, exit status, checksum (derived) |
| P4 | value, name, type, list, loop, running total, condition, function, module, traceback, package, environment, `environment.yml`, rate |
| P5 | repository, working folder, staging area, commit, commit id, diff, history, remote, push, pull, clone, branch, merge, conflict, fork, pull request, review, `.gitignore`, secret, SSH key |
| P6 | algorithm, scan (linear search), halving (binary search), log₂, sort, comparison, cost, dict, hash, hash table, array, median, percentile |
| P7 | axis, tick, legend, histogram, bin, bin width, density, error bar, channel, palette, scatter plot, box plot, quartile, time series, lie factor, correlation |
| P8 | sample, deviation, variance, standard deviation, outlier, probability, conditional probability, independent events, base rate, 2×2 table, efficiency (sensitivity), false-alarm rate, purity, weighted mean, Simpson's paradox, confounder, cause |
| P9 | count, Poisson scatter, Gaussian, standard error, independent measurements, statistical uncertainty, systematic uncertainty, propagation, adding in squares (quadrature), relative uncertainty, z, simulation |
| P10 | model, parameter, miss (residual), least squares, derivative, partial derivative, gradient, gradient descent, step size, minimum, pull, χ², degrees of freedom, overfitting, power law |
| P11 | candidate, invariant mass, signal, background, signal window, sideband, yield, significance, tail area (p-value), look-elsewhere effect, resolution, calibration, cut, blinding, cross-check, closure test, independent analysis, analysis note |
| P12 | workflow (chain of files), dependency, target, rule, out of date, test, known answer, tolerance, pin, fresh clone, baseline (reference period), FAIR, data plan, personal data, analysis preservation |
| P13 | bunch crossing, rate, trigger, kept share, GPU, FPGA, ASIC, parallel, sequential, speed-up, Amdahl's law, overhead, batch system, job, grid, tier, bandwidth, packet |
| P14 | label, feature, classifier, baseline (classifier), threshold, confusion matrix, accuracy, leakage, training set, test set, weight, bias, score, neuron, sigmoid, loss, hidden layer, token, next-word counts, softmax, temperature, attention, pretraining, instruction tuning |

Two words carry two meanings and are always written with their qualifier:
"baseline" (reference period in P12, classifier in P14) and "weight" (a
neuron's weight; the file's `Weight` column in code type).

## 9. New components

All on the kit of 6.4. Priority 1: the deck cannot reach three demos or
carry its main idea without it. Priority 2: a static figure can stand in
for it at first. Numbers are the opening state unless said otherwise.

| Name | Week | Shows | Controls | Printed numbers | Pr. |
|--|--|--|--|--|--|
| `QuickCheck`, `MachineCheck`, `DataCard` | all | the three slide forms of 6.1 | a click reveals the answer | from frontmatter, `datasets.json` | 1 |
| `BitBulbs` | P1 | eight bulbs (SVG) as one byte | click a bulb; buttons 8 / 16 / 32 bits | binary, decimal, hex, the character; 256; 65 536; 4 294 967 296 | 1 |
| `TextBytes` | P1 | a word or one line of the Vilnius file as characters above their bytes | type or pick the line; switch "read as UTF-8 / Windows-1257" | Š = U+0160 = C5 A0, D0 in Windows-1257; C5 A0 read as Windows-1257 gives "Å" and a no-break space; sum of bytes mod 256, changing with one character | 1 |
| `TwoAnswers` | P1 | the 31 days of July 2025 as bars, 5 of them empty | switches "divide by 10", "divide by the days measured" | 247.2, 207.4, 24.7, 20.7 (sum 6428 tenths, 26 days) | 1 |
| `FloatBits` | P2 | the 32 bits of a float32 in three groups | pick 0.1 or −16.3, or type | the value stored (0.100000001490116; −16.299999237060547), the step to the next float | 2 |
| `GateAdder` | P2 | gates with wires that light; a half adder, a full adder, a chain of 8 | switches A, B, carry-in; "chain 8" | sum and carry; 7 + 1 = 8; 127 + 1 = −128 in 8 bits | 1 |
| `LogAxes` | P2, P10 | one data set on linear and on log axes | switches per axis; in P10 a draggable line | P2: 2 300 (1971), 208 billion (2024), 26 doublings; P10: the line's slope, 1.50 at the fit | 1 |
| `FetchExecute` | P2 | a toy CPU: program counter, one register, eight cells holding 3 1 4 1 5 9 2 6 | "step"; a clock slider | the instruction, the register, instructions until the sum 31, the time at that clock rate | 2 |
| `RowsTimesBytes` | P2 | a predicted size beside the measured one | sliders: rows, bytes per row; format buttons | 91 583 × 43 = 3.9 MB (CSV, measured 3 926 142); × 16 = 1 465 328 (float32); 1.3 MB (ROOT) | 1 |
| `PathWalk` | P3 | a folder tree with a marker | buttons `cd ..`, `cd data/raw`, `cd ~`; a typed relative path | `pwd`; the absolute path; the shell's message for a path that does not exist, in `--warn` | 1 |
| `PipeStages` | P3 | a pipeline as boxes over the log | click a stage; switch "as written (−0400) / UTC" | the first 8 lines in and out, the line count after each stage (about 1.89 million in, 24 after `uniq -c`, 1 after `head -1`; *to compute*) | 1 |
| `GrepLines` | P3 | 12 real log lines, one malformed, one with `-` for the bytes | four preset patterns | the matching lines lit; the count `grep -c` gives | 1 |
| `AverageWithMark` | P4 | a spreadsheet column of 12 `sdev` cells, some `-9.99` | buttons AVERAGE, AVERAGEIF(> 0), script | the cells each one used; the three results (*to take from the file*) | 1 |
| `TraceLoop` | P4 | six lines of Python with a pointer and a table of variables | "step"; switch "with the `if`" | `i`, `value`, `total`, `n` per turn; the mean with and without the marks | 1 |
| `TracebackSteps` | P4 | a recorded traceback beside its code | click a frame; two cases | the lit line; `ModuleNotFoundError`; `ValueError` on a `#` line | 2 |
| `GitPlaces` | P5 | four columns (working folder, staging area, repository, GitHub) and a file card | buttons edit, add, commit, push, restore | where the card is; one line of what `git status` says in that state | 1 |
| `CommitGraph` | P5 | commits as dots on lanes; one repository, then a fork | buttons commit, branch, merge, revert, pull request | the `git log --oneline` text with the slides' ids | 1 |
| `DiffHunks` | P5 | the recorded diff of an agent's edit | click a file to open its hunks | "N files changed, a insertions, b deletions"; the hunk inside `data/raw` in `--warn` | 1 |
| `HalvingSearch` | P6 | the sorted station list as one bar, a scan beside it | choose a station (default `LH000026730`); "step" | what is left: 133 041, 66 520, … 1 in at most 18 steps; the scan's count (the line number, *to compute*) | 1 |
| `SortSteps` | P6 | 8 bars (elevations of eight stations) | selection, insertion, merge; one comparison per click; "run" up to 32 bars | comparisons and moves (selection sort: 28 for 8) | 1 |
| `CostCurves` | P6 | N, N log₂ N, N² on log axes | a slider for N up to 133 041 | the three counts; at the end 133 041; 2.26 million; 1.77 × 10¹⁰ | 2 |
| `HashBuckets` | P6 | 16 buckets filled by a hash written as arithmetic (sum of character codes mod 16) | drop an id; look one up | comparisons in the bucket beside a list scan's | 2 |
| `TallyByKey` | P6, P7 | rows walking into a tally table; in P7 values into bins | "next row", "all rows"; the key as a prop | the tally per key; P6: stations per country code; P7: days per 1 °C bin | 1 |
| `CountAgain` | P7 | one bin's count in a sample of 1500 days drawn at random from the 42 439 | "draw again" (seeded) | the count, its ± √n, the share of draws inside the bar (about 68 %) | 1 |
| `MeanMedianDrag` | P8 | the body masses as a dot strip (mean 4202 g, median 4050 g, checked) | drag one dot; button "add a −999"; mode "quartiles and whiskers" | mean, median, s | 1 |
| `CountsTable` | P8 | the species × island table of counts | click a row or column as the condition | P(Adelie \| Dream) = 56/124 = 0.45; P(Dream \| Adelie) = 56/152 = 0.37 | 1 |
| `NaturalFrequencies` | P8 | 100 000 people as an area split in four | sliders: prevalence, efficiency, false-alarm rate | 500 infected, 265 true positives, 398 false positives, 265 / 663 = 0.40 | 1 |
| `TwentyLooks` | P8 | k boxes, each with a 5 % chance of a false find; 1000 seeded runs | k; "run" | 1 − 0.95^k: 0.05 (1), 0.51 (14), 0.64 (20) beside the share of runs | 2 |
| `SimpsonSplit` | P8 | two bars, then six pairs whose widths are the applicants | "split by department"; data as props | 44.5 % and 30.4 %; women admitted as often or more often in 4 of 6 | 1 |
| `PoissonCounts` | P9 | the 2608 intervals as bars over the number of particles, with the curve | a slider for the mean; "simulate 2608 intervals" | mean 3.87, √mean 1.97, s of the counts | 1 |
| `GaussianAreas` | P9, P11 | a Gaussian with shaded area; P9 central, P11 one-sided tail | sliders μ, σ, z; in P11 a log-axis button | P9: 68.3, 95.4, 99.7 %; P11: 0.159, 0.0228, 0.00135, 2.87 × 10⁻⁷ and "1 in 3.5 million" | 1 |
| `AddInSquares` | P9 | two spreads as the sides of a right angle; the histogram of the sum | two sliders | √(σ_a² + σ_b²) beside the simulated spread; 3 and 4 give 5 | 1 |
| `SystematicShift` | P9 | Michelson's 100 values in five groups, a line at *c* | a slider for N (20 to 10 000, simulated beyond 100) | 299 852.4 ± 7.9; 59.9 km/s, 7.6 standard errors; the ± narrows, the offset stays | 1 |
| `PropagateBand` | P9 | x ± σ as a band on the x axis and the band it gives on f(x); the case: rate → mean interval, 1 / rate | sliders x, σ | 0.516 ± 0.005 per s → 1.94 ± 0.02 s (*verify*), beside 1000 simulated draws | 2 |
| `StartYear` | P10 | the yearly means with a draggable first year and a refitted line | drag the first year (1961–2015); click a point to leave it out | slope ± per decade: +0.39 ± 0.06 (1961), +0.55 ± 0.11 (1991), +1.05 ± 0.80 (2015) | 1 |
| `CandidateCount` | P11 | the mass histogram of the first N rows, window and sidebands shaded | a slider for N (100 to 91 583) | seen, expected, z: 57, 40.8, 2.5 (100); 120, 73.2, 5.5 (200); 895, 548.4, 14.8 (1500); 55 112, 33 377, 119 (all) | 1 |
| `PeakFit` | P11 | the D⁰ mass in 45 bins of 2 MeV/c² with a Gaussian on a line, pulls below | sliders: yield, μ, σ, level, slope; switch "Gaussian only / with background" | χ² per degree of freedom, N_sig ±, μ beside 1864.84 MeV/c² | 1 |
| `BumpHunt` | P11 | a background-only histogram of 45 bins, the largest excess marked | "new data" (seeded); a counter over 100 draws | the largest local z; how often some bin is above 3 (expected 0.059) or 2 (0.64) | 1 |
| `BlindWindow` | P11 | the signal window covered, the background fitted on the sidebands | three tick boxes (selection fixed, model fixed, checks named), then "open" | the background predicted in the window, then the count seen | 2 |
| `TwoTeams` | P12 | the yearly anomalies of GISTEMP and HadCRUT5 as two lines | switch "own baseline / common baseline" | the mean difference before and after (*to compute*) | 1 |
| `KnownAnswerTests` | P12 | a function with three selectable planted errors and four tests worked by hand | pick an error | "k of 4 pass" and which test caught it | 1 |
| `RateFunnel` | P13 | the trigger chain as bars on a log axis from 40 MHz | switch ATLAS / CMS / LHCb | the rate after each level and the share kept (*verify* on the experiments' pages) | 1 |
| `ProcessOverhead` | P13 | bars for a loop, a vectorised sum and four processes | a slider for the work per item | the three times (*to measure*); where four processes become faster | 2 |
| `PacketRoute` | P13 | a file cut into packets from Vilnius to CERN | sliders: bandwidth, round-trip time (46 ms) | the transfer time of 3.9 MB and of 1 TB; which term dominates | 2 |
| `ThresholdCounts` | P14 | the scores of signal and background as two histograms | drag the threshold; two cost sliders; tick box "add `Weight`"; toggle "ROC" (For the Curious) | the four counts, efficiency, false-alarm rate, purity, accuracy beside the baseline; the jump with `Weight` in `--warn` | 1 |
| `NextWordCounts` | P14 | a passage of the text; the words that follow a clicked word | click a word; "generate" (seeded) | the counts and shares per next word | 1 |
| `AttentionLines` | P14 | a sentence with weighted lines from one word to the others | click a word | the weights, their weighted mean, N² pairs (1000 tokens: 1 000 000) | 2 |
| `NudgeChain` | P14 (For the Curious) | one hidden unit: w → u → ŷ → loss | nudge w by 0.001 | the three rates, their product, the direct nudge beside it | 2 |

47 demo components and 3 slide-form components; 35 of the demos are
priority 1. Retired: `LeaveOneOut`, `MoreYears` (into `StartYear`), the 3D
scene `hours-columns`.

## 10. Numbers checked on 17 December 2026

Recomputed in this session from the files at their public addresses (NOAA
NCEI, NOAA GML, Rdatasets) and from `D0_KPi.csv` in the repository. The
week's data script must print each of them again.

| File | Numbers |
|--|--|
| GHCN-Daily `LH000026730.csv` | 51 041 rows, 1 Jan 1881 – 24 Aug 2025; the calendar has 52 831 days. `TMAX` on 42 719 rows, `TAVG` on 50 814. `TMAX` quality flags: I 210, D 62, N 6, X 2 (168.0 °C on 10 July 1904, 198.0 °C on 27 Aug 1911). 31 July 1915: `TMAX` `  204`, `,,E`. July 2025: `TMAX` on 26 of 31 days (blank on 3, 9, 10, 14, 30), sum 6428, no flags. |
| the same, daily maxima | unflagged 42 439: mean 10.44 °C, median 10.5, range −27.0 to 35.4; bins of 1 °C: 2016 at 1–2 °C, about 960–1050 at 7–13 °C, 1490 at 20–21 °C. Ten default bins with the flagged values: 3142, 26 963, 12 612, 0, 0, 0, 0, 0, 1, 1. |
| the same, yearly means of `TAVG` (years with ≥ 350 days) | 2015–2024: 8.21, 7.27, 7.23, 7.92, 8.61, 8.70, 7.05, 7.55, 8.46, 9.32 °C; slope +1.05 ± 0.80 °C per decade. 1991–2024 (34 years): +0.55 ± 0.11, scatter about the line 0.64 °C, year-to-year differences ÷ √2 = 0.55 °C. 1961–2024 (64 years): +0.39 ± 0.06. Years with fewer than 360 days: 1883, 1884, 1890, 1892, 1915, 1920, 1941 (212 days), 2024 (355), 2025. |
| `co2_mm_mlo.csv` | 40 `#` lines; first row `1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99`; 824 months to October 2026; `-9.99` in 196 rows of `sdev`; yearly means 315.98 (1959) and 427.35 (2025); 1959–1969 +8.64 ppm, 2015–2025 +26.34 ppm. |
| `penguins.csv` | 344 rows; 2 without measurements (rows 4, 272), 11 without sex; bill length 43.92 mm, s 5.46, first four measured 39.1, 39.5, 40.3, 36.7; flipper length mean 200.9, median 197, bins of 5 mm from 170: 2, 6, 24, 45, 62, 51, 19, 19, 35, 36, 24, 11, 8; body mass mean 4202 g, median 4050 g; r(bill length, bill depth) −0.235 overall, +0.39 Adelie, +0.65 Chinstrap, +0.64 Gentoo; Adelie 152 (Dream 56, Torgersen 52, Biscoe 44), Chinstrap 68 (Dream), Gentoo 124 (Biscoe); mean with `NA` as 0: 43.67. |
| `morley.csv` | mean 852.4, s 79.01, s/√100 = 7.90; experiment means 909.0, 856.0, 845.0, 820.5, 831.5, their s 34.4, ÷ √5 = 15.4; z against c: 7.6 and 3.9; 67 values within ± s, 97 within ± 2s. |
| `faithful.csv` | 272 rows; waiting mean 70.9 min, median 76, s 13.6; bins of 5 min from 40: 1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11, 1. |
| `D0_KPi.csv` | 91 583 rows; `M` from 1766.2 to 2453.7, all but 3 rows in 1808–1920; window 1841–1889 against sidebands 1816–1836 and 1894–1914 (× 48/40): 100 rows 57 / 40.8 / 2.5; 200 rows 120 / 73.2 / 5.5; 500 rows 307 / 181.2 / 9.3; 1500 rows 895 / 548.4 / 14.8; all rows 55 112 / 33 376.8 / 119. |

Still to verify or compute before the deck that needs them: the ROOT file's
rows and licence (P2); the NASA log's address, terms, line count and
busiest hour (P3); ROOT's commit count (P5); the station list's `-999.9`
and the line number of Vilnius (P6); five July means for `AxisStartBars`
(P7); Rutherford and Geiger's table (P9); the planets' slope (P10); the
750 GeV significances and the PDG edition (P11); the two reference periods,
GISTEMP's `***` and the difference of trends (P12); the trigger rates and
LHCb's 30 MHz (P6, P13); record 328's class counts and `Weight` (P14); the
text's edition (P14); every licence marked *verify*.

## 11. What the briefs must contain

One brief per week, written from this file. Each brief holds:

1. **Identity:** week id, title, 2027 slug, source file path, the manifest
   keys (`"style": 2027`, `"timing": "notes"`, `split` for P4). The 2027
   slug `07-data-visualisation` equals the 2026 one: the 2026 decks move to
   an archive prefix before P7 is built.
2. **Data:** the entry of `datasets.json` (maker, address, licence, columns,
   size, mark, date checked), the week's data script, and the list of every
   number the slides and demos show, each with its status (checked, verify,
   to compute). No number of the generated weather log.
3. **Opening and answer:** the opening number, the question kept in the
   notes, the Answer slide's content and its exit object.
4. **Parts with minutes** (section 2), the slide count aim (60–70), the
   skip list (which demo and which clip go first), and which parts a
   Business School block can take alone.
5. **Reuse:** the 2026 slides by title, what is cut and where it goes.
6. **Mathematics:** the notions laddered here with their five rungs and
   numbers; the notions recalled here (recall slide or recall line); the
   symbol budget; the registry rows that apply; what goes to For the
   Curious.
7. **Handover:** receives, hands on, the bridge slide, the two `**Say:**`
   lines for the notes, the "Uses" and "Used later in" lines for the
   lecture page.
8. **Demos:** the room activity with its props and expected number; each
   demo slide's component, data, opening state and the numbers of its
   `**Do:**` line; which components are new (their row of section 9) and
   which are reused with which changes.
9. **Machine check:** the prompt as a student writes it and as a
   specification; the tools to run it on, with the date; the expected
   failure, marked as an expectation; the check; where the full prompt and
   answer go on the lecture page. The slide shows the real run.
10. **CERN link:** the address, opened and checked on the day.
11. **Terms:** the terms first defined in this week (section 8) and the
    ones defined again here in the list's words.
12. **Seminar:** the page to start from, the library, the showcase's first
    example (the lecture's file and the machine-check prompt, live), the
    problem's file (not the lecture's), the project step.
13. **Gates:** `pnpm qa --only <slug>` with the style checker failing,
    `pnpm timing:check`, `check-demos.mjs`, `slide-words.mjs --max 25`,
    `pnpm qa:runners`, `mkdocs build --strict`, screenshots read as contact
    sheets; heavy renders under the flock lock.
14. **House rules restated:** no library call on a slide; no question-first
    slide; no slogan; no reference to another lecture in visible text;
    U+2212; every figure vector; zsh and Git Bash; a deck never sends the
    room to a file.

Before the first deck brief, four shared briefs: the demo kit and
`check-demos.mjs`; the style-guide amendments with `check-style.mjs`
(6.6); `datasets.json`, `notation.json`, `terms.json` and their
generators; `explainers.py` with the `style.py` changes. Then P10 as the
reference deck, then P1 to P14.
