# Delivery log

One entry per session, written after it from the lecturer's notes: what was
planned, what happened, where the flow broke, where the room got stuck, and
what was changed in response. Read the entries of a lecture before reworking
it. No student names in this file: the repository is public.

Each entry has the same four parts.

- **Planned:** the deck, the seminar page and the plan that was meant to run.
- **What happened:** the lecturer's notes, as given.
- **Changed in response:** what was edited, with the date.
- **Open:** what is known to be wrong and not yet fixed.

## 2026-09-29 · Lecture 2 and Seminar 1

**Planned**

- Lecture 02 Introduction to Data on its 90-minute plan.
- Seminar 1 as a follow-along page: install VS Code, build the project
  folder, write the README in Markdown, look at `D0_KPi.csv`, record its
  provenance.

**What happened** (lecturer's notes of 4 October)

- The seminar left the page. Markdown and the project structure were taught
  off-hand, and as taught they did not make much sense. The flow was not good.
- Multi-line editing was shown without prepared examples or exercises.
- The lecture was a bit dry and sloppy.
- The multiple-choice slides felt out of place.
- The folder built on the projector differs from the page: `Project/` with
  `Data`, `Results`, `figures` and `scripts`, a `README.md`, a `report.md`
  with headings, lists, a table, a link and a picture, a Marp deck exported
  to PDF, a `plot.py`, and a hand-typed `data.csv`.
- Not recorded: how far the data-file and provenance part of the seminar got.

**Changed in response** (4 October)

- Lecture 02 has a closing section, Markdown & Text Editing, 17 slides: the
  project folder and its names, Markdown as source and preview, and one small
  table repaired in the editor with Find and Replace, whole-line keys, a
  cursor on every line and selected matches. Every key was checked against
  the VS Code key sheets for Windows, macOS and Linux.
- Slide 8 of Lecture 02 gives the ISO/IEC 2382 definition of data.
- Seminar 1 has a new Part 3, Edit many lines at once, with the same table as
  the slides, and its example files in `lectures/workbook/docs/data/`.
- The quiz slides left the flow of Lecture 02. Their questions are also on
  the workbook page of the lecture under *Check yourself*.
- Eight other slides of Lecture 02, all from the skip list of its 90-minute
  plan, are parked in `lectures/content/parked/`. The deck went from 59
  slides and 122 min to 62 lecture slides and 120 min.
- Lecture 03 uses Lithuanian letters for its encoding examples, has a slide
  on the encoding and line ending in the Status Bar of VS Code, shows the
  hexdump of the table from Lecture 02, and no longer points to seminars or
  to other lectures.
- Seminar 3 is rewritten as a follow-along page: three terminal commands,
  then files measured and opened as bytes. The old brief needed `hexdump`,
  `tr`, `wc` and `git commit`.
- The workbook pages of Lectures 2 and 3 have a 90-minute plan with the
  current slide numbers.
- After a second note from the lecturer (the in-line quizzes are skipped
  through; they could stand at the end for self-reflection; fill the time
  with coherent, textbook-like content): Lectures 1 to 3 close with a
  self-check section that holds their quiz slides, and no quiz interrupts a
  lecture. Lecture 03 got eight derivation slides in the freed time: bits
  and counts, converting between bases, two's complement by weights, why 0.1
  is not exact, the steps between floats, how UTF-8 packs a code point, one
  number as text and as binary, a checksum by hand.

**Open**

- Lecture 02 is still mostly text cards. It shows no real data before its
  last third, and the CERN case study stands apart from the example file.
- Lecture 03 has titles in the older style.

## 2026-10-04 · The rest of the course reworked

Not a session: a rework asked for by the lecturer after the notes above.

**What the lecturer asked for**

- Start from the very basics, then build rigorously: data fitting from first
  principles, a perceptron built step by step.
- Some of the content came from a simple language model: expand, restructure,
  add.
- Too much material is better than too little.
- Get each lecture right now, so that later weeks need fewer iterations.

**Changed in response**

- The decks are renumbered into the order they are given: 04 command line,
  05 Git, 06 Python foundations, 07 Python for data and NumPy,
  08 visualisation, 09 probability and statistics, 10 fitting from first
  principles, 11 the perceptron (new), 12 Pandas and data cleaning,
  13 reproducible workflows. 14 to 16 are further topics. The former
  Lecture 05 on Markdown and VS Code is parked: week 2 teaches it.
- Lectures 04 to 16, their seminar pages and their lecture pages were
  reworked to one brief,
  `docs/superpowers/specs/2026-10-04-course-rework-first-principles-design.md`.
- Two examples run through the course: the pendulum table (cleaned by hand in
  week 2, read as bytes in week 3, plotted, fitted for g, cleaned by script)
  and the LHCb file.
- On Windows the terminal from Lecture 04 on is Git Bash inside VS Code.

**Open**

- Nothing was run on a Windows laptop. Before each lecture from 04 on, try
  its seminar page once in Git Bash: the terminal profile, `python` against
  `py`, line endings in scripts, checksums, `sort -n` under a Lithuanian
  locale.
- Runnable code slides of Lectures 09, 10, 13 and 16 ran in ordinary Python,
  not all of them in the browser runner.
- Lecture 15's timings with 8 and 12 workers were taken on a loaded machine.
- Every reworked deck sits at 126 to 144 min. Each needs the skip list on its
  lecture page for a 90-minute slot.
- Lecture 02's first two thirds are still mostly text cards.

## 2026-10-06 · Lecture 2 (closing section), Lecture 3 and Seminar 3

**Planned**

- Lecture 02, slides 45 to 61, shown live in VS Code, then Part 3 of
  Seminar 1 with the room.
- Lecture 03 on its 90-minute plan.
- Seminar 3, as far as time allows. Part 1 and Part 2 come first.
- The room's folders are renamed to the layout of the slides before Part 3:
  `Data` to `data` with `raw` and `processed` inside, `Results` to `results`.

**What happened** (lecturer's notes of 6 October)

- The order was Lecture 03 first, then the closing section of Lecture 02,
  then Seminar 3.
- Lecture 03 went fine. It filled the time and was not too easy. It stopped
  a couple of slides before the end.
- The closing section of Lecture 02, slides 45 to 61, was shown. Part 3 of
  Seminar 1, the editing exercise, was not done with the room.
- Seminar 3 was hectic again. The page had a lot of material, and on opening
  it it was not clear at once what to do. The session became four terminal
  commands, `pwd`, `ls`, `cd` and `clear`, for two hours. None of the byte
  part was done, and the README got no **File anatomy** section.
- It could have been more coherent: the terminal, the shell and the prompt
  had not been introduced properly before the room used them.
- Students do not do homework. Anything set for home does not happen.

**Changed in response** (6 and 7 October)

- **Seminar pages, all of them.** A page opens on a **run sheet**: the goal,
  then one row per section with what is shown on the projector and what the
  room ends with. How to use the page, what to prepare and the files sit in
  collapsed boxes below it. Every line the room types stands in its own
  block, macOS and Windows variants are in tabs (macOS first), and a rule
  separates the sections. The layout is written down in
  `docs/seminar-page-recipe.md`, with Seminar 3 as the example.
- **No homework anywhere.** Every "at home" step is gone. What did not fit is
  an optional section done in class if the room is fast, or a stretch goal.
  Installing Python, Git and PowerShell 7 moved into Part 1 of Seminar 4; the
  install page is now its in-class reference. Seminars 5 to 16 were checked
  for anything they assumed from homework.
- **No Git Bash.** The terminal is `zsh` on macOS and PowerShell 7 on
  Windows. Lecture 04 shows every command in both, side by side, each output
  taken from a real run in both shells (Windows PowerShell 7.6.6 on a Windows
  laptop). The Unix-only text chain of Lecture 04 (the `cut | tr | uniq`
  histogram, the cleaning in one line, the `bash` loops) is parked in
  `lectures/content/parked/04_Command_Line_and_Files.md`. The cleaning is now
  a handed-out program, `scripts/clean_pendulum.py`, which writes the same
  97 bytes on every system. Lectures 05 to 16 and their seminar pages follow
  the same convention.
- **Lecture 04** names what Seminar 3 typed without naming: a new slide
  *Read the Prompt* (PowerShell 5.1, PowerShell 7, zsh, Python's `>>>`). It
  opens on four copies of the cleaned table (96, 97, 105, 107 bytes) and
  closes by naming the right one in the README by size and SHA-256. It also
  rebuilds a checksum by hand, in case the end of Lecture 03 was not seen.
  141 min.
- **Seminar 3** works in VS Code and the Hex Editor alone: no terminal before
  Lecture 04 has named its parts. Its byte part, which did not happen this
  year, is Part 3 of Seminar 4, measured by command.
- **Seminar 4** is rewritten around Lecture 04: tools installed, the shell
  named, a file as bytes, the data file by command, the program, its
  checksum and the README.
- **Storytelling, after the note that Lecture 03 works and Lectures 01–02 do
  not as well.** An audit took a rubric from Lecture 03 (an object first,
  small steps, every rule worked out with real numbers, one surprise per
  section, the end answering the start) and checked Lectures 01 to 13
  against it. A second review corrected the audit. In response:
  - Lecture 01 opens on the pendulum table: two people, 9.80 and 9.84, and
    "I send you only 9.84; how do you check it?". The four aims answer it,
    and the closing slide answers it again. The reel and the clips are
    unchanged.
  - Lecture 02 opens on four lines of `D0_KPi.csv` with no note and five
    questions the file does not answer; the lecture answers them and closes
    on the file, annotated. The clips are unchanged, and the Markdown section
    stays as it was.
  - Lecture 03: small fixes only (the source of 1880.649, `1` = 0x31 against
    `2` = 0x32 on the ASCII table, the real hash of `pendulum.csv`, no
    terminal before Lecture 04).
  - Lectures 05 to 13 open on what the week before really delivered and
    close on an answered result; every section slide carries one line that
    links back. Lecture 05's Git outputs were regenerated from a folder in
    the state Seminar 4 leaves (`misc/l05_scratch_repo/build.sh`).
- `docs/superpowers/specs/2026-10-04-course-rework-first-principles-design.md`
  and `CLAUDE.md` record the terminal convention and the no-homework rule.

**Open**

- Which slides at the end of Lecture 03 were not reached.
- Part 3 of Seminar 1 (edit many lines at once) has not been done with the
  room. Seminar 4 starts by bringing every folder up to date, including the
  README line about the four edits.
- Nothing was run on a real Mac: the macOS outputs were made on Linux and
  adapted (for example the padding of `wc`). Try Lecture 04 and Seminar 4 on
  a Mac once before 13 October.
- `winget install Microsoft.PowerShell` and the python.org installers were
  not run on a student laptop. How VS Code names the PowerShell 7 profile was
  read from its code, not seen.
- The VS Code screenshots of Lecture 05 (`git_vscode_*.png`) show the folder
  before Seminar 4 and need to be taken again.
- The L01 figures for contact and self-study hours (64 h, 196 h) are for a
  10-credit course; the physics course has about 76 h of self-study. To be
  set from the course description.
- Lecture 01 has no entry in this log for 8 September.

## 2026-10-11 · Lecture 04, Seminar 4 and the editor slides of Lectures 02 and 03

Not a session: a rework asked for by the lecturer before 13 October.

**What the lecturer asked for**

- Lecture 04 and Seminar 4 self-contained: no reliance on what an earlier
  seminar did or did not do, and the seminar after the lecture, in its order.
- What the seminars do in Markdown, in the editor and in the terminal laid
  out in the lectures first (Lectures 01 to 04).
- Lecture 04 checked for coherence, and package managers and environments
  introduced thoroughly.

**Changed in response** (11 October)

- Lecture 04 names the terminal, the shell and the prompt from zero; the
  nine references to Seminar 3 as a terminal session are gone, and so are
  the room-state notes ("most Windows laptops have no Python yet").
- Lecture 04 has a seventh section, *Tools & Environments*, 11 slides between
  *Programs Someone Else Wrote* and *Checksums & Backups*: where a program
  comes from, the `PATH` list (which explains `Python was not found` by the
  stand-in in `WindowsApps`), a package manager and its five jobs, PowerShell
  7 installed by `winget`, pip, `pip install numpy` measured (16.7 MB wheel,
  43 MB unpacked), one shared Python breaking a project (`np.float_` removed
  in NumPy 2.0), a virtual environment measured (14 MB, 891 files), the
  empty environment filled, and `requirements.txt`. The README's *How to
  rebuild* names the Python and the three environment lines. Two quizzes
  were added. Lecture 13 keeps its deeper treatment and was not changed.
- Five slides left Lecture 04 for `parked/`: *A Path That Fails*, *One
  Pattern, Two Shells*, *Wildcards Are Not Regular Expressions*, *A Pattern
  on Another Laptop* and *A Checksum by Hand* (which Lecture 03 has). The
  deck estimates 156 min, over the 145 band; the lecture page's 90-minute
  plan skips most of the new section's detail and keeps `PATH`, the virtual
  environment and `requirements.txt`.
- Lecture 02 has three slides on VS Code before *Markdown*: the editor and
  opening the folder, the five regions of the window and the Command
  Palette, files and saving in the Side Bar. Lecture 03 has one slide on
  installing an extension, the Hex Editor, before *Reading a Hexdump*. Both
  were the gaps between Seminars 1 and 3 and the lectures before them.
- Seminar 4 follows the lecture's order: tools, the shell named, the data
  file by command, then a program, a checksum, a new section 13 that makes
  the project's environment (`python -m venv .venv`, `pip install numpy`,
  `pip freeze`), and the README with the environment lines. The bytes
  exercise of the old Part 3 is optional section 16. Links from Seminars 3,
  7 and 15 were renumbered.
- Lecture 01's hours are 52 h contact and 78 h self-study (13 sessions of
  4 h; 130 h for the 5-credit elective), from the lecturer's note.

**Open**

- Not run on a Mac or on a Windows laptop: the `which python3` and
  `Get-Command` paths, the `PATH` listings and the `winget` output of the new
  slides are the installers' defaults and winget's documented lines. Run
  them once before 13 October and correct the slides. The pip and venv
  outputs were measured on Linux with Python 3.14.8 (pip 26.2.1, numpy
  2.5.4); a python.org Python may bundle another pip.
- Seminar 4 leaves `.venv/` and `requirements.txt` in every project folder.
  Seminar 5's `.gitignore` and Seminar 7's `pip install numpy` (global) do
  not know about them yet.
- The spec's Lecture 04 paragraph still says Git Bash and does not mention
  the tools section; an amendment line was added below it.


## 2026-10-12 · Lectures 01 to 04 and Seminars 1, 3 and 4, for teaching

Not a session: a rework asked for by the lecturer the day before Lecture 04.

**What the lecturer asked for**

- Lecture 04 introduces the command line thoroughly, one step at a time,
  including getting zsh on a Mac and the newest PowerShell on Windows.
- The pendulum table and the LHCb file were never introduced in class, and
  the D⁰ file adds overhead and makes the course look particle-physics
  specific: generic examples instead, with clear storytelling and flow.
- "I like the content but if I present it as is it will be very confusing
  and complicated": there is a lot of text to orient in quickly.
- Seminar 4 starts again from scratch: the room has seen a little Markdown
  and four commands (`pwd`, `ls`, `cd`, `clear`). The seminar's ideas are
  introduced in the lecture, but not its files or data. Up to 2 h, runnable
  from the page without much preparation.
- The same for Lectures 01 to 03 and Seminars 1 and 3. The lecturer asked
  whether the flow VS Code → Markdown → simple command line with files →
  advanced command line → Git → Python is reasonable; it is the order of
  Lectures and Seminars 02, 03, 04, 05 and 06.

**Changed in response** (12 October)

- **One generic example for Lectures 01 to 04**: a made-up weather station,
  generated by `weather_files.py` and labelled as generated: an hourly log
  of 2016 to 2025 (87 672 rows, `time,temp_c,humidity_pct,wind_ms`, the
  thermometer down for 120 hours in July 2019 and written as `-999`) and a
  spreadsheet export of nine daily means (`;`, decimal comma, a column `nr`,
  a mean line). The coldest hour of ten years, −999 °C, is the turn of
  Lecture 04; counted as a number it moves the ten-year mean from 7.16 to
  5.78 °C.
- **Seminars use files of their own**, each generated by a seeded script:
  Seminar 1 a reading list and a library's loans log (`books_*`), Seminar 3
  a folder of seven short files (`inbox_*`), Seminar 4 two bicycle
  counters, 2024–2025 (`bikes_*`, the mark `9999` for one broken week).
- **Slides for teaching**: one step per slide, about 40 words of prose at
  most, the detail moved into the speaker notes, and every note in one form:
  **Do**, **Say**, **Ask**, **If asked**, minutes.
- **Lecture 04** was rewritten: a section *Set Up the Shell* (terminal,
  shell and program; `echo $SHELL` and `chsh -s /bin/zsh` on macOS; the two
  PowerShells, `winget install --id Microsoft.PowerShell`, 7.6.6 of
  8 September 2026; the terminal of VS Code and its default profile), then
  *First Commands* one per slide (`echo`, `pwd`, `ls`, `cd`, paths, the
  parts of a command, spaces, `Tab`, history, help, errors), then the
  sections it had. The notes on Windows PowerShell 5.1 went. 86 lecture
  slides and 10 quizzes, 151 min estimated; the lecture page's plan takes
  91 min and keeps every idea the core of Seminar 4 uses.
- **Seminar 4** was rewritten from scratch in the lecture's order:
  installs, the terminal of VS Code, a project folder built with `mkdir`,
  the files read and counted, `9999` found at an end of a sorted column,
  168 marked rows, a clean copy, `clean_export.py` and `column_stats.py`,
  one checksum in the room, the README, `git config`. Core 1 h 42 min;
  bytes, regular expressions, a virtual environment, a checksum list and a
  test of the README are optional.
- **Lecture 01** opens on the weather log (two people, two means of the
  same file, seven numbers) instead of the pendulum, and its course map
  follows the flow above. Three slides were parked.
- **Lecture 02** asks its five questions of the weather log, has the export
  repaired by hand in the editor (180 bytes to 148), keeps CERN as two
  short real examples (record 401, the trigger), and parks the experiment
  slides and their clips. **Seminar 1** repairs its own reading list and
  reads a library's loans log; core 1 h 41 min.
- **Lecture 03** keeps its topics and derivations on weather values (9.4 as
  a float32, −16.3 as text and as binary, a row as 29 bytes of text or 16
  of binary, the 148 bytes of the cleaned table counted in the hexdump) and
  gains a section on the terminal, slides 76–87: terminal and shell, the
  terminal of VS Code, the prompt, `pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`,
  `rm`, a file's size and its bytes, in forms that run in zsh and in both
  Windows PowerShells. 142 min estimated. **Seminar 3** is rewritten as
  "Files and Bytes from the Terminal": a folder of seven generated files
  (`inbox_*`), each hiding one thing (a space in a name, CRLF, Windows-1257,
  a picture under a `.txt` name, two files of equal size and different
  checksum); core about 105 min.
- The handed-out scripts are generic: `clean_export.py` cleans any such
  export, `column_stats.py` takes any file and column.
- After a further note ("S4 such that it rigorously introduces (revisits
  the concepts) from S1-S3 … so now maybe the files should be minimal"),
  Seminar 4 opens with a 42-minute warm-up from an empty folder while the
  installs run: VS Code region by region, terminal, shell and prompt, the
  project folder by `mkdir`, a README in Markdown, the switch to PowerShell
  7, and `counts.csv` typed from the page (three lines, 35 characters, 39
  bytes with LF, 42 with CRLF, `ž` as `c5 be`). The core needs two
  downloads, `bikes.csv` and `column_stats.py`; the cleaning of the export
  is optional. Core 1 h 43 min. Handing out files by `git clone` and
  `git pull` fits from Seminar 5 on, from a small repository of its own:
  this repository is 328 MB packed.
- After a further note ("I will follow the slides during lecture, not
  showcase a file, I will showcase something during seminar"; "the slides
  should be self contained and not mention a specific file, the seminars
  can mention specific files"): the "made up / generated for the course"
  labels left the slides, the lecture pages and the handed-out READMEs,
  and no slide or note of Lectures 01 to 04 asks to open, type or install
  anything beside the deck. Example names and paths stay where the slide
  shows everything; the provenance of the weather log is told in the
  story (the station's operator, by e-mail, CC0). Lecture 04 gains three
  slides on the shell's own settings (an alias and a prompt, `~/.zshrc`
  and `$PROFILE`, Oh My Zsh with Oh My Posh and Starship), 73 to 75, in the
  90-minute skip list. Seminar 4 gains, in section 7, a two-line script
  that runs on a Mac with LF and stops with `bad interpreter:
  /bin/zsh^M` once saved with CRLF (warm-up now 49 min, core 1 h 50 min),
  and an optional section 23 that writes the same settings into the
  start-up files and shows Oh My Zsh or Oh My Posh.
- After "we want to rigorously introduce what conda environments are and no
  venv" (and the choice "Miniforge only"): Python on the students' laptops
  comes from Miniforge 26.7.2 (conda plus Python, conda-forge only), not
  python.org. Lecture 04's Tools & Environments section is rebuilt: the
  shell-settings slides come first, then what `conda init` wrote, conda as
  package and environment manager, one shared Python against one
  environment per project, an environment as a folder (`conda create`,
  `conda env list`), activation as a change of `PATH`, `conda install
  numpy` measured, and `environment.yml` from `conda env export
  --from-history`. The pip, venv and `requirements.txt` slides left.
  Seminar 4 installs Miniforge in sections 1 and 13 (the macOS installer's
  "Proceed with initialization?" defaults to no; Windows needs `conda init
  powershell` in the Miniforge Prompt; winget's Miniforge3 package is from
  2022) and builds a conda environment `bikes` in optional section 20. A
  prompt line of one's own hides conda's environment name unless it keeps
  `$env:CONDA_PROMPT_MODIFIER` (PowerShell loads conda's `profile.ps1`
  before `$PROFILE`).
- After "carefully check for readability, clarity, flow … implement":
  Lectures 01 to 04, their pages and Seminars 1, 3 and 4 were read slide by
  slide and section by section, and fixed in place (notes, bridges,
  arithmetic, run-sheet sums, Watch-for rows).

- **Slide text, at the lecturer's request (12 October, evening).** "One
  Row, Four Values" and "Three Questions" were called empty slogans that add
  no meaning; "Terminal, Shell, Program" over the cards Terminal, Shell and
  Program was called repeated; "This course uses PowerShell 7. The next
  slide installs it…" was called something said in words; "don't need to
  say what's on the next slides". Section slides stay, as pauses for
  questions, and titles that state the step ("Read the Prompt", "Where Am I:
  `pwd`") stay. In Lecture 04 every slogan title was rewritten or removed
  (three slides now have no title), every forward reference and narration
  line went from slides and notes, and section subtitles no longer list the
  next slides. Seminar 4's headings say what each section does, with the
  same anchors. The rule is CLAUDE.md convention 15 and the project skill
  `.claude/skills/writing-lecture-slides`.
- **Lecture 04 content (12 October, evening).** Reviewed for coherence: a
  first shell script, which the course spec lists after Lecture 04, was
  missing, and the checksum section opened on 148 against 158 bytes from
  sixteen slides earlier. Now: the five install slides are two (macOS: check
  the shell, with what a variable is; Windows: install PowerShell 7);
  slide 8 defines terminal, shell and program precisely; *Checksums &
  Backups* comes before *Tools & Environments*; two slides on a first shell
  script close the README section (`#!/bin/zsh`, `chmod +x`, `./`, and
  stopping at the first error: `set -e`, and in PowerShell both
  `$ErrorActionPreference = 'Stop'` and
  `$PSNativeCommandUseErrorActionPreference = $true`, because `Stop` alone
  does not stop at a failing `python`); one quiz on `$?`. Slide 4 links
  `weather_project.zip`. Five slides have a `**Live:**` moment (Tab and
  history, the line count, line 5000, the pipe built filter by filter, the
  rebuild script; the checksum check optional), listed with setup on the
  lecture page. The deck is 101 slides, 158 min by the timing model, 177 by
  the notes; the 90-minute plan ends at 1:31.

**Open**

- The script outputs of Lecture 04 slides 85 and 86 ran in zsh 5.9.2 and
  PowerShell 7.6.6 on Linux; the Windows paths in them are shortened by
  hand. Every deck, 01 to 16, was then swept the same way with the
  skill (slogan titles rewritten, titles that repeated their boxes removed,
  "By the end of this lecture" lead-ins, narration and forward references
  gone; no slide added or removed). Seminar pages other than Seminar 4 are
  not swept yet.
- Not run on a Mac or a Windows laptop: in Lecture 04 the `chsh` dialogue,
  the `winget` output, PowerShell's `ls` table, the `which` and
  `Get-Command` paths and the `PATH` listings; macOS formats of `wc` and
  `uniq -c` and the Windows CRLF sizes were written from the rules. All
  other outputs were run in zsh 5.9 and PowerShell 7.6.6 on Linux. The
  same holds for Seminars 1, 3 and 4 (listed on their pages' worker notes:
  VS Code counters and keys not tried on real laptops).
- Not run on a Mac or Windows either: the Oh My Zsh install and
  `uninstall_oh_my_zsh`, Oh My Posh by `winget` and its profile line, and
  the `$PROFILE` path on Windows. The zsh and PowerShell lines of Seminar 4
  section 23 and the `bad interpreter` message ran in zsh 5.9.2 and
  PowerShell 7.6.6 on Linux.
- Not run on a Mac or Windows: the Miniforge installers' screens, every
  macOS and Windows path in the conda outputs (`/Users/ada/miniforge3/…`,
  `C:\Users\ada\miniforge3\…`), `conda init powershell` writing
  `profile.ps1` for both PowerShells (read from conda's source). The conda
  commands, versions, sizes and package counts ran with Miniforge 26.7.2 on
  Linux.
- Later seminars still install packages with pip into whichever Python is
  active, which is now conda's `base`: Seminar 7 (numpy), 10 (scipy), 11
  (matplotlib), 12 (pandas, pyarrow), 16 (scikit-learn); Seminars 7 and 12
  also point to python.org in a Watch-for row. Lecture and Seminar 13 and
  lines of 14 and 15 use venv and `requirements.txt`, and `overview.md`
  lists `requirements.txt` in the project layout. Each becomes a conda
  environment with `environment.yml` at its rework.
- Lectures 05 to 16 and Seminars 5 to 16 still use the pendulum table and
  the LHCb file, and some assume files that Seminar 4 no longer makes
  (Seminar 5: checksums of `D0_KPi.csv`; Seminar 6 and Lecture 6:
  `scripts/clean_pendulum.py`; Seminar 7: `D0_valid.csv`). Rework each the
  same way before its week, Seminar 5 first (20 October).

## 2026-10-13 · Seminar 4, before its session

**Lecturer's notes**

- "The S4 doesn't make much sense"; "have some steps, some tasks to
  actually do"; "if we need to have something installed for the seminar
  we will do it at the start of that seminar. They are a bit tricky to
  read."

**Changed in response** (13 October)

- Seminar 4 is one story with one file: how many bicycles pass in an hour?
  Part 1 installs PowerShell 7, Git and Miniforge first, in the system's
  terminal with VS Code closed, so VS Code finds them when it starts (no
  restart mid-session); then the prompt, the project folder, the README's
  start. Part 2 gets the file and checks it (checksum first, then lines,
  bytes, a hex view of the first 80 bytes). Part 3 finds the `9999` week
  and writes `bikes_valid.csv`. Part 4 gives the answer (86.3 against
  38.6). Part 5 writes `rebuild.sh` / `rebuild.ps1`, breaks a CRLF copy on
  a Mac, and finishes the README. Every part ends with a **Task** for the
  room alone, the answer folded under it (two paths; line ends and the
  file size; a line number and the empty hours; each counter's mean, 49.6
  and 27.4; the script extended to make those files).
- Out: `counts.csv` and its two "places", the backup drill, `hello.sh`,
  `git config` (Seminar 5, section 1 sets it). Optional section 22 is now
  *Stop the script at the first error* (`set -e`, the two PowerShell
  lines). `bikes_files.py` writes the new README and a zip with both
  scripts and `results/bikes_stats.txt`.

**Open**

- The other seminar pages still install or assume things mid-session;
  lay each out the same way (installs at its start, one question, tasks)
  when it is reworked.

## 2026-10-13 · End of Lecture 3, Lecture 4 and Seminar 4

**Planned**

- The rest of Lecture 03 (numbers in computers), Lecture 04 on its plan,
  then Seminar 4 as rewritten the same morning.

**What happened** (lecturer's notes of 13 October)

- "Started from L3 how numbers work in computers, it was not bad but then
  towards the end, the mathematical computations with binary, the hex I
  just skipped through."
- "Then L4 was more like a seminar, not a bad thing, but wasn't very
  coherent. Towards the end content got too complicated and we ended up
  finishing quicker."
- "Then tried following the seminar, but it wasn't great. Too much text, the
  steps are not clear, too many boxes 'what to skip'. Would like a really
  coherent step by step seminar. But filling the 2 hours. Now the content
  just wasn't there."
- The file download did not work from the long workbook link; a TinyURL was
  used.
- Later the same day: "the seminars should be very neatly laid out and the
  steps should be short and coherent, I don't have the time to read long
  descriptions between the steps and orient myself"; "The seminars I want
  to have up on iPad and show on my Mac live, even without too much
  preparation. One step at a time"; "I have a problem with Mac and Windows
  PS diverging in what they can do in CLI"; "we want to introduce how
  packages and package managers work in terminal".

**Decided** (13 October, by the lecturer)

- One project for lectures and seminars, the weather station.
- From Seminar 5 on, files come by Git: the room clones a small public
  repository, not the course repository.
- One family of shell for the course: zsh on macOS, Git Bash on Windows,
  with the same Unix commands (first chosen as PowerShell 7 on both by a
  misread question, converted the same evening).
- Lecture 05 runs one straight line; pull requests, review, SSH, stash and
  line endings are parked.
- Seminar steps are typed in the terminal while the Source Control view
  shows them (no click-then-type doubling).

**Changed in response** (13 October)

- `docs/seminar-page-recipe.md` rewritten: one question, installs first,
  short steps (instruction, typed line, output), one **Check:** line per
  section, one Task per part, almost no boxes; Seminar 5 is the model.
- The workbook has a **▶ Steps** button on seminar pages
  (`javascripts/steps.js`): one step at a time, full screen, arrows or
  swipe, the place remembered; it also draws the pages' Mermaid diagrams.
- `misc/weather_repo/build.sh` builds
  [MindaugasSarpis/weather-project](https://github.com/MindaugasSarpis/weather-project),
  published the same day: the weather project with seven commits by Smiltė
  and Tomas, about 0.5 MB to clone. Tomas's commit `2cca38a` makes the mean
  read the raw file and writes 5.78 into the README.
- Seminar 5 rewritten as "Who changed the mean?": clone, `git log`,
  `git blame`, `git show`, `git revert`, the rebuild, `.gitignore`, a commit
  of one's own, GitHub, push and pull; branch, conflict and tag optional.
  Every output from a run in zsh 5.9 and bash with Git 2.56 on Linux.

- **Lecture 03** (143 to 132 min): six drill slides of the numbers part
  parked (conversions, bitwise operations, 5.75 and 0.1 as float32); hex
  now arrives as the short way to write the first bytes of `weather.csv`,
  binary addition is an hour count 7 + 1, and −16.3 is worked out as a
  float32 (`C1 82 66 66`). Two's complement unchanged. The terminal section
  is in zsh and Git Bash.
- **Lecture 02** (112 to 109 min): `weather.csv` is on the screen from
  slide 1 and read from slide 13 (was 34); text cards became tables; the
  CERN example is now an ATLAS open-data file (record 328) set beside
  `weather.csv`, with its own `-999` marks counted from the real file.
- **Lecture 01**: wording only (slogans and narration out, notes in the
  one form).
- **Lecture 04** (158 to 128 min): one question, "is 7.16 right?", in
  eight steps, each section ending on a number or a file; zsh and Git
  Bash, one line for both; the commands Lecture 03 taught are one recap slide; a full section
  on programs, packages and package managers (Homebrew, `winget`, conda
  environments, `environment.yml`); the shell-settings slides (aliases,
  start-up files, Oh My Zsh, `conda init`) and 40 more parked; the quizzes
  at the end.
- **Lecture 05** (142 to 136 min): the weather project put under Git by
  Smiltė and cloned by Tomas; one straight line from two copies of the
  export to a tag; Mermaid diagrams of a commit's objects, the graph, the
  three areas and merges; new VS Code screenshots; pull requests, review,
  SSH, stash and line endings parked; the quizzes at the end.
- **Seminars 1, 3, 4 and 6 to 16** rewritten in the layout of Seminar 5,
  each one question about the weather project. Seminar 4 installs Git
  (with Git Bash) and Miniforge with Homebrew or `winget` and shows `grep`
  and `find` in depth. Seminars 1 to 4 hand out
  zips from the Releases page of `weather-project`
  (`weather_seminar_files.py`); later seminars pull course commits
  (`misc/weather_repo/files/`, `STAGE=N` in `build.sh`). The install page,
  the overview, the nav and the paired-seminar paragraphs of the lecture
  pages follow.

**Open**

- Not run on a Mac or Windows: VS Code's Publish Branch and sign-in
  dialogs, the Source Control Graph, Homebrew's and `winget`'s screens,
  conda paths under Homebrew, timings of Seminar 15 (measured on a
  128-core Linux node).
- Push the course commit of each later seminar after the one before it
  ran (`STAGE=6 bash misc/weather_repo/build.sh`, then a normal push),
  never before Seminar 5: its page prints the seven commits.
- Lecture 02 now uses an ATLAS file of simulated events (record 328) for
  its CERN example: to be confirmed by the lecturer.
- Lecture 01 says 64 h in class (16 sessions of 4 h); the schedule slide
  lists 13 Tuesdays.
- Lectures 06 to 16 still use the pendulum and the LHCb file, and some of
  their pages (13) still describe venv; their seminars already use the
  weather project. Rework each deck before its week.

## 2026-10-13 · Weeks 5 and 6 swapped: Python before Git

**Lecturer's notes**

- "Section 8 of L4 also got complicated, we didn't take python yet so I am
  trying to avoid examples with python. Do you think the flow would be
  better if we at least introduce the fundamentals of python sooner?";
  then "Can still do this, I didn't give L5".
- "It's difficult to give a lecture on python... it all looks like a 4h
  seminar doesn't it? The same goes for CLI."

**Changed in response** (13 October)

- Lecture and Seminar 5 are now **Python Foundations** (20 Oct), Lecture
  and Seminar 6 **Version Control with Git** (27 Oct): files, slugs
  (`05-python-foundations`, `06-version-control`), `decks.json` (both in
  block A), the lecture and seminar pages, nav, overview, home page and
  every cross-reference.
- The Python deck is reworked onto the weather project as a lecture, not a
  typing tutorial: short pieces, the room predicts each output before it is
  shown, and how the interpreter works underneath.
- Seminar 5 (Python) starts from the folder of Seminar 4, without Git; its
  buggy `coldest_hour.py` and a catch-up `weather-project-s4.zip` are on the
  Releases page (`misc/weather_repo/release_files.py`). Seminar 6 (Git) keeps
  that folder as `weather-project-s5`, copies its scripts into the clone and
  commits them, and adds the `course` remote for later seminars. The course
  commit of Seminar 6 in `build.sh` is gone; `STAGE` now defaults to 6.

**Open**

- The Git deck's story is dated 13 to 20 October; it is now given on 27
  October.
- For the next run: Lecture 04 can end shell-only (the mean by `awk`), with
  conda moved to Lecture 05.

## 2026-10-18 · Week 5 reshaped before delivery: a theory lecture, a live seminar

- **Asked for:** "can't we have python syntax highlighting in the blocks? magic move? and a much more gradual introduction"; the lecture to introduce objects and types (numbers, strings, containers, a matplotlib figure, an object returned by an API), then control flow combining them, plus "theory about environments and versions of packages, show how many packages we have and how often they are updated"; "a bit more theoretical lead up, but then really demonstrating everything live", "1h lec, 3h seminar"; magic move "in every case"; the seminar "really like python.org or hsf python tutorial", self-contained ("the previous seminars I really struggled with, I couldn't follow live"), "look like hsf a bit"; no run sheet ("it clutters the text") and no exact timings in the workbook.
- **Changed:** code colours course-wide (keywords violet, functions blue, strings green, numbers orange; the pale tints read as white on a projector). Lecture 5 rebuilt at ~60 min: objects and types, `for`/`if`/`def` built by magic move to 7.16, packages and versions with counts of 18 Oct 2026 (PyPI 916 606 projects, conda-forge 34 699; 23 packages for Python alone, 139 with JupyterLab). The tool slides went to the parked file. Seminar 5 rebuilt at ~180 min: interpreter, a conda environment `weather` with JupyterLab and a notebook, IDLE then VS Code, scripts, a module, the standard library, `environment.yml`. Seminar 7 now only adds NumPy to that environment; the `environment.yml` shown in Seminars 8–16 includes `jupyterlab=4.6`. `decks.json` gives week 5 a `split` of 60 + 180 minutes, which `timing:check` reads. Every seminar page lost its run sheet; section clocks and page lengths are HTML comments; lecture pages lost their clock and minutes columns.
- **Open:** IDLE and JupyterLab not tried under Git Bash on Windows; the package counts are from Linux.
- **Later the same day:** "Now I like the seminar format, can we back-propagate this", "better always have more (a few advanced tasks at the end if it goes really well) but the leadup should always be gradual", and seminar titles shortened ("look weird"). Every seminar page now has the Seminar 5 look (typed line and output in one block, explained where used, a gradual first section), ends with `## Optional, if the room goes fast` holding three or four advanced tasks with folded answers (all run on the real data), and is titled `# Seminar N · Topic` (nav `SN Topic`); the question moved to the goal line. Four steps (S12 50 and 71, S13 19, S14 12) still run 6–12 px past an iPad screen, empty margin only.
- **Then:** "Can we keep seminars to this format and self-contained (without carry over of files). Especially if someone skips a seminar, and it's also easier for me. […] Up until now I still had to just do seminars off hand, they were too difficult to read anyway." Every seminar now starts from its own `weather-sNN.zip` (release `seminar-files`, built by `misc/weather_repo/seminar_zips.py` from `misc/weather_repo/starts/sNN/`, uploaded 18 Oct) and, when it needs packages, a fresh conda environment `sNN` from the zip's `environment.yml` (the lecturer's choice over one topped-up environment). No `git pull course main`, no pushes outside Seminar 6; Seminars 13 and 14 start from a one-commit repository. Each page was run from its zip alone. Not checked: `unzip` in Git Bash (believed to ship with Git for Windows), Safari's auto-unzip (each page names `mv` instead).
- **19 Oct, before delivery:** "I want to gradually show functionality of python, then show why we should have functions / classes, and only then show how import work and what are modules / libraries, also show that in a programming project we want to have code separated into modules, then in scripts just import the universal functions and not redefine them every time." Lecture 5's single `def` slide became two parts: Part 4, functions and classes (the seven lines `mean_temp.py` and `coldest_hour.py` share, `def`, `temps(path)`, `mean(values)`, a class `Hour` with `is_missing()`, the coldest hour 2025-01-07T05:00, −16.3 °C) and Part 5, modules and `import` (`weather.py` built up, `import weather`, what `import` does, every script importing the module, `statistics` and `math` as a library). Packages and versions is Part 6. Two quiz questions on modules were added. The lecturer chose a 105/135 split (estimate 121 min, band 92–127) and one class with one method. Seminar 5's Part 4 follows the same order: functions, a class, then a module that `mean_temp.py` and `coldest_hour.py` import (~205 min of steps, more than the session; the page says what to leave out). The starting zips of Seminars 6 and 9–11 carry the new `weather.py`; Seminar 6's commit now shows 468 insertions.

## 2026-10-20 · Lecture 5 and Seminar 5

**Planned:** Lecture 5, Python Foundations (estimate ~121 min, a 105/135 split
with the seminar): objects and types, `for` and `if` to the mean 7.16,
functions and a class, a module `weather.py` and `import`, packages and
versions. Seminar 5 from an empty folder: Miniforge, the interpreter, a conda
environment with JupyterLab, scripts and a module, with `weather.csv` and
`coldest_hour.py` fetched by `curl` when needed.

**Lecturer's notes**

- "in seminars, it's best not to have prerequisite files needed (at least up
  until 5) it's better to define a small list or smth directly. Even a small
  csv file with a few lines. It's cleaner that way and people don't have to
  download anything."
- "L5 was quite dry, just a bunch of python function not much story telling.
  Need to see how to make it a little bit more educational. Maybe compare
  with proprietary tools or smth"

- Then: "Classes - way too steep"; the thread for the lecture: "Why we
  need python, not excel."; and "Make sure to rework all the seminars up
  until now to have no prerequisite". Later: "what's with the first 5
  slides? I don't need them" (the deck was not named).

**Changed in response** (20 October)

- Seminars 1, 3, 4 and 5 download nothing. The room makes the folder and
  types its data from the page: a Python list where values are enough,
  else the same short `weather.csv`, six real hours of the log, 21 July
  2019 20:00 to 22 July 01:00, the evening the temperature sensor failed
  (four readings, two `-999`; mean 25.275 without them, −316.15 with
  them), and the 11 lines of `daily_export.csv` where needed. Seminar 1
  quotes the operator's e-mail on the page; Seminar 3 types `daily.csv`
  (still 148 bytes) and zips the folder it made; Seminar 4 writes both
  files by heredoc, loses the two handed-out Python scripts and gets the
  mean by `awk` and `daily.csv` by `grep -v | tr | cut` in a shell-only
  `rebuild.sh`; Seminar 5 types `coldest_hour.py` (12 lines, both bugs,
  the `-999` hour comes out coldest). Recipe, overview, CLAUDE.md and the
  Lecture 3 and 4 pages say so; `misc/weather_repo/starts/s01`, `s03`,
  `s04` are gone (their zips stay on the release, unused).

- Then: "The step by step seminars are a good idea. Make sure they are
  significant and coherent." Seminars 1, 3, 4, 5 and 6 were read screen by
  screen as the ▶ Steps view shows them: one-key steps joined the step
  they finish, no screen points "above" or "below", loose paragraphs went
  into steps, and every section makes something the session uses. The
  thread of 1 to 5 is the six hours and their `-999`: S1 documents them,
  S3 finds them among the bytes (a new section), S4 filters them with
  `grep` (its pattern section now asks whether every other line is a
  reading; `find` went to Optional, `set -e` came into the main path), S5
  skips them in code. Bugs found on the way: S1's key table sent Mac users
  to `Cmd+H` (hides VS Code), S3 opened `note.txt` before saving it, S5's
  `scripts` folder was made only in the IDLE section and JupyterLab stayed
  in command mode, S6's outputs missed lines. S1's folder is `weather-s01`,
  like the others. `starts/s06` now holds Seminar 5's final files, so the
  S6 commit is 377 insertions; the zip is rebuilt locally only.

**Open**

- **Upload the new `weather-s06.zip`** (done 21 Oct) to the release `seminar-files`
  before 27 October (`gh release upload seminar-files
  misc/weather_repo/release/weather-s06.zip --clobber -R
  MindaugasSarpis/weather-project`); until then the room's unzip gives the
  old scripts and 468 insertions.
- Seminar 5's scripts print one decimal (25.3: with two, the loop gives
  25.27 and `sum()` 25.28); on the full log in Seminar 6 that prints 7.2
  next to the README's 7.16. (21 Oct: Seminar 6 says so where it runs
  them, "To one decimal they agree with `results/temp_c.txt`"; closed.)
- Lecture 5 needs a story: why Python, not Excel; writing a class is too
  steep for the first Python lecture.
- The reworked seminars were run on Linux only: VS Code's Find counts,
  BSD `awk`/`wc`/`uniq` padding on macOS, Git Bash, the Finder and
  Explorer zip menus (a Finder zip may add `__MACOSX`) are not checked.
- Seminars 6 to 16 still start from a zip.

## 2026-10-21 · Lecture 6 and Seminar 6, released before their session

**Planned:** Lecture 6, Version Control with Git (27 Oct, estimate ~135
min), and Seminar 6 (~120 min), released six days early at the lecturer's
word: "Release L6 and S6, see if they need any improvements".

**Changed before release**

- The notes on Lecture 5 (dry, little story, "compare with proprietary
  tools") applied to the opening of Lecture 6. The Learning Objectives
  slide is gone: the deck opens on the two copies of the export, as
  Lectures 4 and 5 open on their problem. The slide "What a version
  control system records" became two: "What Drive, Dropbox and Word
  Keep", a table of Google Drive and Dropbox, Track Changes in Word and
  Git (what has versions, for how long, who and when, why, two editors on
  one file, which files), and "Where Git Comes From": the Linux kernel
  kept its history in the proprietary BitKeeper from 2002, lost the free
  version in April 2005, and Linus Torvalds started Git on 3 April; the
  first commit of Git, `e83c516` of 7 April 2005, read with `git log
  --reverse` in a clone of Git. Sources: Google Drive help (a version is
  deleted after 30 days or 100 newer versions unless kept forever),
  Dropbox help (30 days on Basic, Plus and Family, 180 or 365 on the
  business plans), Wikipedia on Git and BitKeeper, the git/git
  repository (82 542 commits on 19 Oct 2026). The deck keeps 77 slides,
  the numbers from slide 8 on are unchanged, the estimate stays 135 min.
- Seminar 6 replayed from the page on Linux, a local bare repository
  standing in for GitHub: every output of the main path matches (the
  clone's 37 objects, the seven ids, 5.78 and 7.16, the 377 insertions,
  ten commits). Fixed on the way: the `git bisect` lines stand under
  `start`, which prints them; pull and push blocks mark their progress
  lines with `...`, and the page says what `...` means; the section 2
  Check names `.gitattributes`; "stop after section 12" (11 dropped the
  wrap-up).
- `pnpm release 6`: Lectures 1 to 6 live. `weather-s06.zip` (Seminar 5's
  final scripts, 3 456 bytes) uploaded to the release `seminar-files`; the
  public download has the local checksum `28df9347…`.

**Open**

- The model, slides 8 to 20, is thirteen slides of Git's objects before
  the first commit, down to the bytes of a blob header. After "Classes -
  way too steep" it may be steep for this room too; nothing was cut (the
  lecture page says each slide needs the one before).
- "what's with the first 5 slides? I don't need them" (20 Oct): which
  deck is meant is not known; only Lecture 6's objectives slide went.

## 2026-10-21 · Lectures 5 and 6 reworked: simple first, the inner workings for the curious

**Why:** the lecturer on Lecture 6 as released the same day: "Now it looks
very complicated from the start. I had this before:
https://hsf-training.github.io/git-novice/aio.html I even had some pictures
sourced and prepared. Could we first schematically show everything as here
(or as the previous version of git lecture, but improved and coherent) and
then towards the end the 'inner workings' but only for curious." On the
eight-line `git rm` block: "this and similar ones are very difficult to read
in a lecture. If ne need them, use shicki magic move to show one line at a
time"; then "reciprocate this to L5 as well" and "go ahead improve the
slidedeck and deploy". Lecture 5's notes of 20 Oct ("quite dry", "Classes -
way too steep", "Why we need python, not excel.", "what's with the first 5
slides?") are answered in the same pass. Design:
`docs/superpowers/specs/2026-10-21-lectures-5-6-simple-first-design.md`;
CLAUDE.md conventions 10 (For the Curious) and 16 (no walls of code).

**Changed**

- A new optional section, `# For the **Curious**`, after the Recap and
  before Check Yourself; `timing-report.mjs` counts it as 0 min, so the
  main path alone fills the band.
- Lecture 5 (76 slides, ~121 min, band 92–127): the quote, "What Happens
  When Python Runs", "The File of Today" and the table of parts are parked;
  the deck opens on `weather.csv` in a spreadsheet (`AVERAGE` 5.78,
  `AVERAGEIF(…;"<>-999")` 7.16), the `.xls` limit (65 536 rows: the log
  would stop at 2023-06-23T14:00, lose 22 137 hours and average 7.08) with
  Public Health England's 15 841 cases of October 2020, and spreadsheet
  errors in published research (gene names `SEPT2` → 2-Sep in 704 of 3 597
  papers, 27 genes renamed by 2020; Reinhart and Rogoff's rows 30 to 44,
  −0.1 % against 2.2 %). Part 3 adds "Every Hour in Fahrenheit" (a formula
  copied down 87 672 rows against a loop written once); Part 4 builds the
  coldest hour (2025-01-07T05:00, −16.3 °C) with functions instead of a
  class; a closing table sets what the sheet and the script leave behind
  for 7.16. `class Hour`, `is_missing()` and the coldest hour with `Hour`
  objects moved to For the Curious. Two new quizzes (`.xls` rows,
  `SEPT2`). Sources: PHE's statement of 4 Oct 2020 (The Guardian, The
  Register, 5 Oct); Ziemann, Eren and El-Osta, Genome Biology 17, 177
  (2016); Bruford et al., Nature Genetics (2020); Herndon, Ash and Pollin,
  Cambridge Journal of Economics 38, 257 (2014), working paper April 2013;
  every number about `weather.csv` computed from the file.
- Lecture 6 (83 slides, ~117 min): Software Carpentry's order and figures
  (CC BY 4.0, credited on each slide): the copies and the comic, two copies
  of the export side by side, a file as a sequence of changes, versions and
  a merge, Drive/Dropbox/Word, BitKeeper; then setting up, the three areas
  as a picture, the first commits, what goes into a repository, history,
  undo, remotes (three figures adapted with the weather project's names,
  `git-weather-remote-*.svg`), branches and conflicts, and the story's
  question answered from the history. New main-path slides state the one
  fact of the model the rest needs, in plain words: What a Commit Keeps
  (its id, `c08a1c73…`, checked against a rerun of
  `misc/l05_scratch_repo/build.sh`), Invite a Collaborator, Choose the Undo
  by How Far the Change Got. Git's objects (blob, tree, commit, a branch as
  41 bytes) moved unchanged to For the Curious, slides 63–74. Parked: the
  checksum opening, `git diff --no-index`, the mermaid versions of the
  three areas and the remote, Read a Commit. Pull requests are not taught.
- Both decks: terminal and code blocks over about five lines are cut with
  `...` or built up with magic-move, one command and its answer per click
  (15 slides in L06). Every slide fits at its last click as well as its
  first (checked by rendering both).
- Corrected on the way: VS Code's Source Control Graph has no Revert
  action (its documentation lists Open Changes, Compare, Cherry Pick and
  Checkout); both tables of L06 now say revert is typed.

**Decided by the builder, for the lecturer to check**

- L06: "What goes into a repository" comes before history and undo, not
  after as in git-novice: the real outputs commit `.gitignore` before the
  README diff.
- L05: the formulas use `;` between arguments, with a note that some
  spreadsheets want `,`. "A `float` Is Rounded", "What `import weather`
  Does" and the version slides stay in the main path (moving them to For
  the Curious would bring L05 to about 115 min).
- L06 keeps its definition quote as slide 2.

**Closed:** the open items of the entry above. The model of L06 is now For
the Curious; "the first 5 slides" was taken to mean Lecture 5's opening
(played back and approved on 21 Oct).

**Open**

- Seminar 6 as the lecturer pictures it: a course repository for the
  projects, everyone registered, "make it so your files appear here", the
  room finding out what a pull request is. Not designed yet; the
  repository has to be made by the lecturer. The released Seminar 6 page
  stays as it is until then.
- The starting zips of Seminars 6, 9, 10 and 11 still ship `weather.py`
  with `class Hour`, and their scripts use it; Seminar 5 (delivered) taught
  the class. To revisit when those seminars are reworked.
- `check-slides.mjs` measures a slide at its first click only and shoots
  before mermaid draws; the last-click check of this pass was a one-off
  script.

## 2026-10-27 · Lecture 6 reviewed for a cold delivery

**Why:** the lecturer, the night before: "carefully review L6 about version
control. Has to be really really good and clear. I will be giving the
lecture without looking at the slides again. Fully complete and deploy."
Done overnight without questions; decisions below are the builder's.

**How:** every command on the slides replayed with Git 2.56.0 (the version
the room installs; conda-forge) by `misc/l05_scratch_repo/build.sh`: every
id and output matched. Three independent reviews, two rounds each: a
first-year student who never used Git, Git correctness (outputs, VS Code
and Git for Windows behaviour checked in their sources), and a lecturer
giving it cold (flow, timing, live moments).

**Changed**

- The live folder was wrong: the lecture page sent the lecturer to
  `weather_project.zip`, Lecture 4's start (22-line README, no
  `rebuild.sh`), so the live counts (8 files, 49 insertions) could not
  appear. `build.sh` now also writes `weather_project_git.zip`, the
  slides' project before `git init`, with fixed dates (byte-identical on
  rerun); the five live moments were replayed from it.
- A **LIVE DEMO** corner tag (`class: live`, `custom-slides.css`) on the
  five live slides (10, 14, 16, 26, 30) and the two of For the Curious;
  notes 26 and 30 say exactly what to type or delete (CLAUDE.md
  convention 13).
- Hidden steps shown: the `git add` before Tomas's commit and the `ranges`
  commit (typed as on the slides, the commits print "no changes added");
  a new slide 47 with the commands of both branches before the conflict;
  the resolved paragraph on "Resolve It, Typed"; where `LICENSE` comes from.
- Wrong or loose facts fixed: "six files left under Changes" (five);
  `.git` "1.05 MB after 14 commits" and "twelve copies, 60.7 MB" (0.77 MB
  by `du -sb`, 14 copies of 5 032 295 bytes = 70.5 MB, folder 5.03 MB);
  `main*+` (staged alone is `main+`); Vim `:q!` stops a commit but keeps
  the message of a merge or pull; `git restore` restores from the staging
  area; "233 bytes, not 231 characters"; the `diverged` message in full;
  the status table's ` D` row (the lecture's `git rm` gives `D `);
  `set -e` was not what stopped the rebuild; `switch --detach` prints no
  warning, `git status` says `HEAD detached at v1.0`.
- Flow: the `git status --short` table moved from the first commits to
  after the merge part, where every state in it has been seen; the
  message rule ("two changes that do not belong together are two
  commits") no longer contradicts "Add the data and the scripts", which
  now says why it is one purpose; `.gitattributes` says why the global
  `core.autocrlf false` is not enough; "Where Each Command Moves a Change"
  redrawn (`git_flow.svg`) with the lecture's words and only its commands,
  with `pull = fetch + merge` as its caption; the table of steps got a
  title and lost commands not yet taught; the result section asks which
  of four commits changed line 2.
- Seminar 6, step 5: the three settings of the lecture
  (`init.defaultBranch`, `pull.rebase`, `core.autocrlf`), not one.
- `lecture_6.md`: slide numbers recounted (84 slides, main path 1–63),
  live table with minutes, skip list (the notes add up to ~131 min for
  1–63; with the skip list ~115).

**Decided by the builder, for the lecturer to check**

- Five live moments kept; slides 22–24 shown, not typed. Publishing from
  VS Code (slide 38) is no longer a live step: it needs a GitHub sign-in
  on the projector.
- The peer brief said "anchored on D0_KPi.csv"; the deck stays on the
  weather project, the course's one project since 13 Oct.
- Skip list: 13, 21, 37, 52, 53, 54, 56; slide 51 (the merge commit) is
  no longer skipped.

**Open**

- The restore figure (Software Carpentry) shows a restore from an older
  commit, more than the slide's case; kept.

## 2026-10-27 · Lecture 6 delivered: too difficult; reworked the same evening

**What happened:** the lecturer, after the lecture: "L6 was too difficult.
Carefully explain how add, commit, push works. What it does. Ways of
collaborating - same repos and pull requests from forks." Then, on the
figures: "Make visuals uniform, rewamp the old white images, also these
neon ones, they look too AI generated. Make them adhere to general style
of lectures, make them look good."

**Changed in response:**

- add, commit, push: one overview of the four places a change passes
  (working folder, staging area, repository, GitHub) and one slide and
  picture per command, showing where the change is afterwards; the first
  `add` and the first `commit` are now two live moments; "One Change,
  Three Steps" (what `git status --short` says after the edit, the add,
  the commit); "Send the Commits to GitHub: push" (a staged edit is not
  pushed: `Everything up-to-date`); "Where the Change Is After Each Step"
  (who sees it, what a lost laptop takes).
- A section *Working Together*: two ways as one picture. A shared
  repository: Tomas's commit is pulled; then both change lines 3–4 of the
  README, Smiltė's push is refused, `git pull --no-edit` stops on a
  conflict, she resolves it, commits the merge and pushes. A fork and a
  pull request: Rūta forks the (now public) repository, clones her fork,
  commits the column ranges on a branch `ranges`, pushes it, opens pull
  request #1; Smiltė reviews and merges it on GitHub and pulls. The two
  side by side. Four new quizzes on add/commit/push, a refused push, a
  fork.
- Lighter main path (slides 1–62, ~119 min with the skip list): the
  branches on one laptop and *Ahead and Behind* left the deck;
  rebuilding a clone, the revert of Tomas's edit, the tag, the map of the
  commands, the data sizes, `.gitattributes`, the status table and the
  error messages moved to a part *More Commands* after For the Curious.
- `misc/l05_scratch_repo/build.sh` tells the new story after Tomas's
  first push; every id up to `94dccdc` is unchanged. The merge message
  of `git pull` named the remote by its local path, so the later ids
  depended on the folder the script ran in; it now writes GitHub's
  address, and two runs in different folders give the same output.
- Every diagram redrawn by `figures/src/git.py` in the course style
  (hairline panels, the deck's cyan for what a step moves, Space Grotesk
  and Space Mono as outlines): the Software Carpentry figures and the
  hand-built SVGs with live text, which fell back to a system font, are
  gone from the deck, and so are the Mermaid commit graphs. The
  screenshots share one frame and are cropped to what they show. The
  PhD Comics cartoon on slide 3 stays.
- Three independent reviews (a first-year student, Git and GitHub
  correctness, visual design); their findings applied: one meaning of
  the staging area on every slide (it holds the next commit, and after a
  commit equals it), `git add` shown before every commit, the push
  figure with the staged edit that stays behind, pull as a picture,
  `--no-edit`, *Checks* and *Submit review* in the GitHub steps, fewer
  unexplained words (branch, origin, Sync).

**Decided by the builder, for the lecturer to check:**

- The fork example needs a public repository: the slide says Smiltė's
  became public when her report came out.
- The conflict picture of VS Code was edited (incoming label set to
  Tomas's commit id, as a pull shows it; the Source Control panel cut off).
- Seminar 6 does not practise a fork and a pull request yet.

**Open:**

- Seminar 6: let pairs try the shared repository (one invites the other)
  and a fork + pull request? Forks of `MindaugasSarpis/weather-project`
  would open pull requests on the lecturer's public repository.

## 2026-11-05 · Data Visualisation becomes Lecture 7, released

**Planned:** the lecturer, remote: "Deploy data visualisation as next
lecture"; asked how, chose "swap + rework": Data Visualisation becomes
Lecture and Seminar 7, Python for Data & NumPy Lecture and Seminar 8, and
the visualisation week uses no NumPy. Then: "Unify style, unslop, carefully
check flow, consistency, structure a nice seminar. Go to completion".
Spec: `docs/superpowers/specs/2026-11-05-visualisation-before-numpy-design.md`.

**Changed**

- Weeks 7 and 8 swapped: decks, slugs (`07-data-visualisation`,
  `08-python-for-data-and-numpy`), workbook pages, nav, home page, seminar
  start folders, the combined authoring entry (its stale 05/06 paths
  fixed too), the review page's topic map, and every cross-reference in
  Lectures 08–16 and their pages. Block B is renamed "Programming for
  Data" and holds both weeks, so the landing page lists the decks in
  delivery order.
- Lecture 7 rebuilt on the weather project with plain lists: it opens on
  the mean of 87 552 hours, 7.16 °C, and asks whether more or fewer hours
  lie between 7 and 8 °C than in any other degree; *A First Plot* draws
  every hour (`weather.temps`, then `weather.hours` with `datetime` for a
  time axis) and the temperatures as a histogram: default bins of
  4.87 °C, then 1 °C from −17 to 33, which shows two peaks (3848 hours at
  −1 to 0 °C, 3032 at 11 to 12 °C) with the mean in the dip (2706 hours at
  7 to 8 °C); 10 °C bins draw one hump, 0.05 °C bins leave 19 of 40 empty
  between 0 and 2 °C because the station records tenths. The hands-on
  section uses `weather.group(path, start, stop)`: hours below 0 °C per
  year as bars, yearly means against the mean of all hours, monthly means
  with an annotation and the finding as title (July 22.4 °C warmer than
  January). The two live runner blocks use `random` and a loop instead of
  NumPy. Notes in the form of convention 13. Two new quizzes (the mean in
  the dip; bins narrower than the sensor's step). 100 slides, ~142 min
  for slides 1–89; figures from `figures/src/handson.py`, whose
  pendulum and mass figures are gone except the one Lecture 9 still shows.
- Seminar 7 rewritten without NumPy: the zip brings `weather.py` with
  Lecture 5's four functions; the room adds Matplotlib, then `group`, and
  draws ten years day by day, the year's and the day's cycle, the yearly
  means against the mean of all hours, and a histogram with bins of 1 °C;
  every output replayed in a fresh unzip. Unified with the lecture: `"o-"`
  for the cycles, the y-label of a histogram states its bin width, the same
  titles and numbers. `weather-s07.zip` and `weather-s08.zip` rebuilt and
  uploaded to `seminar-files`.
- `pnpm release 7`: Lectures 1 to 7 live.

**Decided by the builder, for the lecturer to check:**

- The home page says "This week: 10 November", the next Tuesday. Correct it
  if the date differs.
- The seminar's `weather.py` gets `group` only; `hours` (the hourly time
  axis) is shown in the lecture, the seminar plots daily means against
  dates.
- On Windows, Matplotlib from conda-forge pulls NumPy with MKL: about
  160 MB per laptop, 55 MB on a Mac. A room on a slow network may want the
  packages fetched before the session.

**Open:**

- Lectures 8 to 16 still use the pendulum table and `D0_KPi.csv`. Lecture
  9 opens on the D⁰ histogram with error bars, which is no longer in
  Lecture 7; its references now say "the opening figure". Lecture 8 can
  now plot with Matplotlib.

## 2026-11-05 · Lecture 7 after the lecturer's first look: figures fill the slide, pictures first, plots of more variables

**What happened:** the lecturer, on the released Lecture 7: "Lec7, slide 3
(and similar) what are these? Some preambles?"; on slide 6 (Anscombe):
"figures need to fill the rest of the slide, now there is a lot of
whitespace and figures small. Apply to all such slides (so more 16:9
format)"; on the bin-width runner: "a super cool interactive slide, but we
want to see large figure, can scroll a bit"; then: "Overall this is my
favorite lecture, really nice. Do a full scan again on the flow, clarity,
maybe we don't want to start immediately with code blocks? A bit more
visual approach first, then of course interactive code blocks, then we
need a few examples of very advanced plotting (4D, something like that)".

**Changed in response:**

- Every figure fills the slide under its caption: slide class `fill`, block
  class `fig-fill` (theme `custom-slides.css`); the scripted SVGs are drawn
  at the size of their box, measured by `scripts/measure-figures.mjs` into
  `figures/src/sizes.json` and applied in `style.save`. Figures laid out
  for a tall box were redrawn wide: Anscombe in one row of four, the Keeling
  decomposition side by side, population growth as vertical bars with state
  codes, the treemap in its box's shape; titles that repeated the card
  labels left the three proportion figures.
- The two live runners draw their figure beside the code, at the full height
  of the slide (slide class `runner-side`, theme `monaco.css`).
- Pictures first: after the question, Anscombe and two full-width figures
  (every hour; the hours in bins of 1 °C with the mean drawn in, which
  answers the question), then the design sections, then the code, which
  now makes the two figures of the start; both runners moved into the code
  part.
- A section *Beyond Two Axes* (`figures/src/beyond.py`): the ten-year mean of
  every hour of every day as a heatmap (warmest 28 July 15:00, 25.3 °C;
  coldest 15 January 03:00, −7.9 °C) and as a surface; temperature,
  humidity, wind and month in one 3D scatter (below 0 °C: 86.5 %, 4.0 m/s;
  above 20 °C: 67.6 %, 2.8 m/s); the histogram of each month as an
  animated GIF, whose twelve bumps add up to the two peaks of the year; the
  D⁰ of LHCb as a 2D histogram of mass and momentum with its projections
  (90 753 candidates). One quiz more.
- Parked: Learning Objectives and What a Figure Is For (the preambles), and,
  to stay in the time band, five slides of the skip list (legends for
  colour, size and shape; life expectancy alphabetical and as bars; the
  treemap; trend and seasonal cycle). 102 slides, ~144 min for 1–90.

**Decided by the builder, for the lecturer to check:**

- Block B holds both weeks 7 and 8 and is called "Programming for Data".
- The 3D surface and scatter keep their own canvas inside their box (hand-
  placed 3D axes crop their labels when resized).
- The gallery figures were regenerated with seaborn 0.13.2 from a scratch
  environment; none of the course environments has seaborn.

## 2026-11-07 · Lecture 7: single plots beside their caption, four good-and-bad pairs

**What happened:** the lecturer, on the reworked Lecture 7: "Nice slides,
maybe to a once over, give a few more good and bad examples of plotting and
the 16x9 kind of diminished some of the visuality in plots borrowed from
wilke"; then "run to completion i'm away".

**Changed in response:**

- A single plot of the gallery now stands beside its caption (`grid-side`,
  a box of about 3:2, near the shape the Wilke figures were designed in);
  figures of several panels stay full width under their caption. 17 slides
  changed layout; the figures were measured and redrawn for their boxes.
- Four good-and-bad pairs from the weather log (`figures/src/goodbad.py`):
  a line drawn through the 120 missing hours of July 2019 against a gap;
  ten yearly lines in ten colours against nine in grey and 2025 in colour
  (January and February 2025, −5.8 °C, the coldest of the ten years); two
  y-axes against two panels for the monthly temperature and humidity (87 %
  in January, 72 % in July); 2017 to 2023 picked with the axis cut (+1.8 °C)
  against all ten years and their mean. One quiz more.
- Once-over fixes: the 3D bars lost the warning text that lay on the bars,
  the pie of the shares got its legend beside it, the caption of the
  correlation heatmap reworded.
- Parked, to stay at 145 min: Life Expectancy as Sorted Dots, The Ridgeline
  Plot and Temperatures as a Heatmap, synthetic examples that a figure of
  the weather log now covers.

## 2026-11-08 · Lecture 7: advanced figures of four and five variables, for the curious

**What happened:** the lecturer, on Lecture 7: "Need some more advanced
examples towards the end (some complicated plotting (4D or smth))".

**Changed in response:**

- The deck already sits at 145 min, the top of the band, so the new figures
  form the section For the Curious after the Recap (slides 92–98, 0 min in
  `timing:check`), shown when time is left or read afterwards. Six figures
  from `figures/src/advanced.py`, each with the call that makes it:
  temperature as colour and humidity as contour lines (70 % around summer
  afternoons, r = −0.81 over the 8784 cells); all 87 552 hours as ten planes
  stacked in 3D, where the gap of July 2019 cannot be found, against the same
  hours as ten flat panels, where it shows; five variables of 3648 days as
  parallel coordinates (daily range and temperature r = +0.82, temperature
  and humidity r = −0.73); the four columns of `D0_KPi.csv` as a corner plot
  (τ and log χ²_IP the only related pair, r = 0.35); the four-variable
  scatter turning once every 3 s (GIF).
- The quizzes move to slides 99–111; the workbook page says so.

**Decided by the builder, for the lecturer to check:**

- Placed after the Recap rather than in Beyond Two Axes, so no slide of the
  main path had to be parked. Moving one in means parking another.
- The humidity contours use a running mean over 15 days (a cell holds about
  10 hours, too noisy for lines); the slide note says so.

## 2026-11-08 · Lecture 7: long labels in three steps, income by age redrawn, the busier dot plot, labels off the curves

**What happened:** the lecturer, on the live deck: after the rotated film
titles "show that labels can be horizontal on a spread out bar chart and only
then that the entire chart can be horizontal"; slide 22 (income by age, a
borrowed PNG) "needs to be recreated in a good style, and also show correct
way"; "dot plot was much more busy and had a few variants going from bad to
good"; on 31 "direct labels overlap the curves and are not visible".

**Changed in response:**

- New slide 19, Long Labels Level Under Wider Bars: the five films on a
  chart as wide as the slide, titles level on two lines; the horizontal bars
  follow, their caption saying what they add (one line per title, a row per
  film).
- Slide 23, Median Income by Age Group: redrawn in the course style
  (`figures/src/amounts.py`, US Census 2016 as in Wilke, in thousand
  dollars), sorted by income on the left, in the order of age on the right
  after a click.
- The dot plot in three steps, slides 27–29, on the life expectancy of 26
  countries (WHO, about 2019, whole years): alphabetical, sorted bars from
  zero, sorted dots. The five-film dot plot is parked.
- Slide 34: the names of the iris species stand in open space with a
  hairline to their peak, no longer on the curves.

**Decided by the builder, for the lecturer to check:**

- The deck now estimates 151 min (HEAVY; the gate fails only under 105).
  Nothing was parked to make room; the skip list absorbs it. Ordered
  categories (slide 23) stays on the skip list.

## 2026-11-09 · Lecture 7: a self-contained opening and a review of every slide, the day before delivery

**What happened:** the lecturer: "I don't like slide 1 of data
visualization, should be self-contained now it's confusing. Review and
improve the content, clarity, of this lecture. I am delivering it tomorrow."

**Changed in response:**

- The opening slide, now The Mean Temperature of Ten Years, shows the file
  (87 672 rows, 120 of them −999), the six lines of Python that compute the
  mean and their output, and asks plainly whether 7 to 8 °C is the degree
  with the most hours. Anscombe's quartet moved after the histogram that
  answers it (slide 6), so the question is answered at once.
- Four reviews of the deck (slides checked against the data and the figure
  scripts). Errors fixed: the 0.05 °C histograms (figure and live block) put
  the tenths on bin edges and drew an uneven comb, now half a bin shifted;
  the gap of July 2019 lost its temperature only, not every measurement; the
  many-lines panel is drawn at once, from the same 60 points as the band; the
  highlighted states are the three highest; the pair plot's count ticks no
  longer stand beside "Bill length (mm)"; a quiz explanation (Q5) claimed
  several values per 0.05 °C bin; the aspect-ratio panels praised the wide
  plot against the caption's 45°.
- Clarity: the life expectancy steps change one thing each (alphabetical
  bars, sorted bars, sorted dots); the Trends slide draws 2024–2025 from the
  weather log; the parts-of-a-figure caption says what K⁻π⁺ and the D⁰ are;
  axis labels with units in round brackets; legends outside the data; titles
  inside figures that repeated the slide title replaced; the "synthetic"
  labels removed; captions of For the Curious shortened.

**Decided by the builder, for the lecturer to check:**

- Not done tonight: a repaired figure for A Legend Without Samples (the
  repair is said aloud), a weather-log boxplot and violin for slide 33,
  real Census values for Colour to Highlight. The deck estimates 153 min.

## 2026-11-09 (evening) · Lecture 7: a gentler main path, and how it sits with Lectures 5, 6 and 8

**What happened:** the lecturer: "go ahead and implement all of the changes
tonight, also do a once-over, see how this works together with other
lectures (in terms of style, visuals, clarity). They should still all be
self contained and quite gradual, people are saying this might be a bit too
complicated."

**Changed in response:**

- The main path is slides 1–81 and estimates 131 min (was 153). Twelve
  slides with new datasets, statistics or particle physics moved to For the
  Curious, which now holds more chart types (83–92) and figures of three to
  five variables (93–101): bin widths of ages, the empirical CDF, bubble,
  overlapping points, hexagonal bins, correlation heatmap, pair plot,
  slopegraph, square-root scale, the gene reference line, the surface, the
  3D scatter and the LHCb 2D histogram.
- The Parts of a Figure is built on the histogram of the hours (frame, axes
  with units, bars, the mean as a reference line, an annotation, a title
  that states the finding), no more D⁰.
- Done from the earlier list: A Legend Without Samples redrawn as a pair
  (China and India, a name at each line); the boxplot, violin and strip
  drawn from the weather log (cold months, warm months, all hours: the
  violin of all hours shows the two peaks); Colour to Highlight on the 2010
  and 2020 census populations (Utah, Texas, Colorado the fastest).
- Plainer wording: Anscombe without *r* on the slide (note); the boxplot as
  "the middle half" and the median (quartiles, IQR in the note); the band of
  uncertainty without resampling (note); the logarithmic axis as steps of
  ten; the ranking of channels as an experiment; density as a smoothed
  histogram.
- With Lecture 5 and Seminar 7: the opening code uses Lecture 5's lines and
  names; the code slides use the seminar's names (`by_year`, `year_means`,
  `month_means`, `all_mean`, `plt.rcParams`) and no `range` on the core
  slide; the first code slide says where the script lives and how it runs
  (`scripts/figures.py`); Seminar 7 says why it draws daily means where the
  lecture drew every hour. Every main-path slide has a speaker note now; the
  recap is titled as in Lectures 4–6.

**Decided by the builder, for the lecturer to check:**

- Not changed: the order "pictures first, code after" (the 5 Nov decision),
  although a reviewer suggested the code right after the opening.
- Lecture 8 (draft) does not yet fit the new order: notes that cite
  Lecture 4 for `D0_KPi.csv`, a Learning Objectives slide, `def`/`return`
  taught again (slides 5–11), the pendulum and LHCb data where Lecture 7 and
  Seminar 8 use the weather log, `np.histogram` not linked to `ax.hist`, and
  the old `Speaker:` note form. To rework before it is released.

## 2026-11-09 (night) · Seminar 7 walked through as a student, lightened

**What happened:** the lecturer: "And how is the seminar looking?" A
reviewer did every step of Sections 1–12 and the optional 13–15 from the
real `weather-s07.zip`: every command, printed number, file and figure came
out as written. It judged the page gradual but long for a beginner room.

**Changed in response:**

- Section 8's Task "January and July" (a 22-line nested loop) is now an
  advanced task in Section 15; in its place a short Task, the mean of each
  day of the month (`group(PATH, 8, 10)`): a flat line near 7 °C, the 29th
  and 30th higher because February has no 30th.
- Sections 8 and 9 split their long first block: the numbers, run, then
  the figure. Section 3's humidity Task lost a question its figure could
  not answer; Section 10's Task gives `bins=1000` and `bins=5`.
- Section 5 says once what to type (no "replace" and "the lines from"
  together) and no longer refers to the lecture; `f"{x:.1f}"` explained
  where it first appears; the version Check allows a later last digit; the
  docstring of `group` is one line; the figure files are named as in the
  lecture, `month_means.png` and `year_means.png`.

## 2026-11-10 · The day of Lecture 7: Seminar 7 rebuilt from an empty folder, with no handed-out files

**What happened:** less than an hour before the lecture the lecturer asked
for another Seminar 7: "For the seminar, I would like a very gradual build
up of a "mini project" with first one sript, a list, and plotting it on the
screen, then saving it, then adding gradually axes, annotations, then
handing out the list to a csv file and importing it, then making a python
function to draw from different csv files, eventually passing parameters
from the cli". And for every seminar: "very gradual and without downloading
files (prioritize this approach in all of the seminars for future
reference) if we do need a file, let's eventually use some openly available
data set so we don't have to add it to resources. This in my opinion will
be much cleaner. Already having data makes it look very complicated." The
page of the night before began by unzipping `weather-s07.zip`, a project
with 87 672 rows and a module. The same day, about the lecture's first code
slide, which imported that module: "why is this still here?"

**Changed in response:**

- Seminar 7 is one script, `plot.py`, in a new, empty folder: twelve
  monthly means typed as a list, drawn on the screen, saved, labelled and
  annotated; the list typed into `month_means.csv` and read back; the
  reading and the drawing as functions that also draw a second typed file,
  `year_means.csv`; the file and the labels from the command line; last,
  one public file (R's `nottem`, 240 monthly means at Nottingham, fetched
  with `curl`).
- The rule for every seminar is in CLAUDE.md, `docs/authoring.md` and
  `docs/seminar-page-recipe.md` (rules 2 and 7). Seminars 8–12 still start
  from a zip; each is reworked before it is taught.
- Lecture 7's slide "Plot Every Hour" reads `weather.csv` in its own code,
  and Minard's map shows English place names.

## 2026-11-10 · Lecture 7 and Seminar 7 delivered: the lecturer's notes

**The lecturer, after both:** "Lecture was ok, maybe could have been a bit
more textbook content, a few more examples of misleading or bad plots and
then good ones. Also where we introduce error bars and things some people
see it for the first time. Need an explainer slide of what they are. The
seminar we just went to write our own plotting script bit by bit, I ran out
of steam a bit and also forgot how to manage axes in matplotlib. It would be
a good idea for this and all seminars to have a bit of a showcase with real
examples, libraries and so on and then hand over to the students a problem
they try to solve). They will all use claude and other LLMs so should be
not just plain programming but more focus on ideas, intuition."

**What to change:**

- Lecture 7: an explainer where error bars, the fit and the pulls first
  appear (slide 10, the D⁰ mass peak); more misleading-then-honest pairs;
  a little more textbook content between them.
- Every seminar: a showcase of complete examples the lecturer runs from the
  page, with a library card of the calls used, then one problem the
  students solve in pairs with any tools, LLMs included (predict, solve,
  check, hand in), then show and discuss. Spec
  `docs/superpowers/specs/2026-11-10-seminars-showcase-then-problem-design.md`.

**Changed in response (10 November, evening):**

- Every seminar page (1, 3–12, 14–16) is a showcase of complete examples
  on open data, a library card, one problem in pairs with LLMs expected,
  then show and discuss. Long records come from NOAA NCEI's GHCN-Daily file
  of the Vilnius station; Open-Meteo only in short requests.
- Lecture 7: explainers of the error bar (√n), the fitted curve (the
  smallest χ²) and the pull right after "The Parts of a Figure"; Tufte's
  lie factor; a section "Misleading Figures" with four bad-then-honest
  pairs.
- Lectures 8–12: an explainer where a figure or formula first shows a
  notion; formulas stepped click by click with the numbers.
- Four 3D explainers from the toolkit (Lectures 8–11), built in a separate
  session.
- The planned improvements: card text 16 px, code 14 px, a 0.25 s fade,
  the interactive figures in the figures' typeface, figure URLs with a
  content hash.

## 2026-12-01 · Lecture 8 checked on the day, before delivery

**What happened:** three hours before the session the lecturer asked for
the deck to be looked at, improved where needed and run to the end. Checked:
the build and the overflow gate (93 slides, 119 min); every number on the
slides recomputed from `weather.csv` by a script of its own, and the drawn
numbers against `python figures/src/probability.py` (all agree); the six
runner blocks pressed in order; every click of the stepped slides against
the notes' click counts; slide 55 at N = 1, 4, 16, 100 and 1000 (8.86,
4.32, 2.25, 0.883, 0.279, as its note says) and the three views of
slide 43; the lecture page's slide numbers. Seminar 8's six scripts were
run as written against NOAA's files of the day: every output as on the
page.

**Changed in response:**

- Slide 57: the label "the mean of all hours" stood on the ticks of the
  frame and the lowest interval on the axis; both are clear of it
  (`_intervals`).
- Slide 40: the third line broke as "s/" and "√100"; it is two lines now,
  s/√100 = 0.885 °C and 67 % within it.
- Slides 59 and 64: the subscript of σ was an upright x̄ in the text face;
  it is set as on slide 53. `FormulaSteps` drew a bar inside a subscript
  under its letter (a line of no height); fixed for subscripts and
  superscripts.
- Slide 64: the right card no longer ends on the single word "would".
- The lecture page named slide 61 for the second logarithmic axis; it is
  slide 62.

**Decided by the builder, for the lecturer to check:**

- No slide was added, cut or moved on the day of delivery.
- Seminar 8 was not changed. Seen in the run: conda-forge now gives pandas
  3.1.2 where the page prints 3.1.1 (the page's Check allows a later last
  digit); in a terminal narrower than 76 columns `print(df.describe())`
  hides `TMAX` and `TMIN`, which section 3 asks the room to read; the page
  says "142 years" where 143 have rows (142 have a `TAVG`); `analysis` is
  for weeks 8 to 12 on the page and 8 to 16 in the overview; Hint 1 of the
  problem starts from a table read with `parse_dates`.

**Added on the day, at the lecturer's request** ("on conditional probability
you can give example of covid positive test and vaccines … very thorough
and clear"): four slides after the frost of one day (now slides 34–37,
about 10 min; the deck estimates 127 min):

- A rapid COVID test on 100 000 people without symptoms, 0.5 % infected,
  sensitivity 53.0 % and specificity 99.6 %: the Cochrane review of rapid
  antigen tests (CD013705, 2025 update, its own example for testing open
  to anyone). The table, then P(positive | infected) = 265 / 500 = 0.53
  and P(negative | not infected) = 0.996.
- How likely infection is after a positive test: 265 / 663 = 0.40, against
  0.53 the other way round; after a negative, 0.998.
- Severe COVID in Israel on 15 August 2021 (Israeli Ministry of Health
  dashboard, table by J. Morris, covid-datascience.com, 17 August 2021,
  read from the post's own table image): P(vaccinated | severe) =
  301 / 515 = 0.58, P(severe | vaccinated) = 5.3 and P(severe | not
  vaccinated) = 16.4 in 100 000.
- The same cases split by age: in each group the not vaccinated are more
  often severe (12 and 6.8 times); 92 % of the over-50s are vaccinated
  and their risk is 24 times that of the under-50s.

Not done: the glossary already has 25 rows (its upper limit), so
sensitivity and specificity are not in it; no quiz on the new slides.
Morris's post notes two copy typos in his table ("the 91.9 was 90.9 and
2,133,516 was 2,170,563") and says the rates are right; the slides use the
table as printed, whose counts add up to its totals.

Deployed the same evening, after the lecture: the gates on the deck with
the four slides (97 slides, no overflow, 127 min), the six runner blocks
at their new numbers (20, 23, 33, 40, 50, 62), the clicks of slides 34 to
37 (2, 1, 2, 2; the lecture page lists slide 35 too), the arithmetic of
the four tables, and the review's figures read again on its Cochrane page
(53.0 % over 103 evaluations, 99.6 %, a positive result true 40 % of the
time at 0.5 % infected; brands 36.3 % to 78.8 %).

## 2026-12-01 · Lecture 8 delivered: the lecturer's notes

**What happened:** "this example with weather.csv worked fine today, but we
want every example dataset to be self contained and be introduced in each
lecture separately (just in case someone didn't attend a lecture) also, I
lost track at the end with variances / covariances and so on".

**Changed in response:**

- CLAUDE.md: every deck introduces its example data set itself, before its
  first number.
- Week 9 design (`docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md`):
  Lecture 9 opens with the weather log introduced on its own slides, and
  keeps variance and covariance algebra off its main path.

**Open:** the end of Lecture 8 (the variance of a sum and of a mean,
covariance and r, the standard error for hours that are not independent)
lost the lecturer; not reworked, since the lecture is delivered and Lecture
8 is not taught again this semester.

## 2026-12-01 · The lecturer's overall feedback on the semester's slides

**What happened:** "So overall feedback, sometimes it was quite difficult
to present (especially towards the end of each lecture, quite a lot of
words on each slide, difficult to follow line). Slides could be a bit more
schematic, and there could be lecture notes with more words... maybe that
would clear a few things up" and "On a few occasions I ended up skipping
slides because they are quite wordy and I don't want to read slide live.."

**Changed in response:** CLAUDE.md rule 17 extended (schematic slides,
prose ≤ about 25 words, the explanation in a "Lecture notes" section of the
workbook's lecture page); the week 9 design and plan apply it to Lecture 9
and add a word check, `scripts/slide-words.mjs`.

**Open:** Lectures 1–8 are not thinned; they are delivered.

## 2026-12-01 · Week 9 rework: hardware, fitting, reproducibility; the untaught decks parked

**Planned:** spec `docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md`,
plan `docs/superpowers/plans/2026-12-01-week-9-hardware-fitting-reproducibility.md`.

**Changed:**

- Lectures 10, 11, 12, 14, 15 and 16 parked, unpublished, in
  `lectures/content/parked/decks/` (their `decks.json` entries in its
  README), with their glossary files; their lecture pages, Seminars 10–16
  and the NumPy Seminar 9 page in `lectures/workbook/parked/`. The landing
  page lists Lectures 1–9 in blocks A–C; the workbook nav, home page,
  overview and glossary no longer name the parked ones. Lecture 9 is
  titled "Hardware, Fitting, Reproducibility" (still a draft, no seminar
  link until the Snakemake page exists). `pnpm week 10` and `pnpm week 11`
  write "Project presentations" as "This week" and release nothing.
- Lecture 9 reworked (Tasks 2–5 of the plan): the weather log introduced on
  slide 3; hardware, slides 5–13 (a laptop CPU and a graphics card, the
  CPU-against-GPU video, a sum shared out in pairs, the FPGA, one
  collision's way to the disk at ATLAS, CMS and LHCb, which chip for which
  work; sources in `docs/research/2026-12-week9-hardware-facts.md`);
  fitting cut to its main path, slides 14–53 (gradient descent, the yearly
  cycle and the derivations to For the Curious); reproducibility, slides
  54–62 (the chain of files, `rebuild.sh` with its real output, delete and
  rebuild, Git, the README, out of date, the environment, rules). Every
  main-path slide holds at most 25 words of prose
  (`scripts/slide-words.mjs`); the lecture page has a "Lecture notes"
  section. The deck is timed by its notes (`"timing": "notes"`): 114 min.
- Seminar 9 is Snakemake (the NumPy page parked): a workflow built rule by
  rule on the Vilnius station's daily file from NOAA (+0.55 ± 0.11 °C per
  decade, 1991–2024; +0.39 ± 0.06 from 1961), then Warsaw against Vilnius
  with a wildcard (+0.81 ± 0.12; the difference 0.26 ± 0.16).

**Tested:** the seminar page from its own code blocks, in a new empty
folder and a new environment made with Part 1's lines, on Linux (WSL2):
every printed number as on the page; with the data file already present and
the results deleted, only the yearly means, the fit and the figure run. The
install (`snakemake-minimal` 9.27.2 from bioconda, Python 3.14.10, pandas
3.1.2, Matplotlib 3.11.2) resolves to the same versions for Windows
(`win-64`, 248 MB) and macOS (`osx-arm64`, 105 MB) in a dry run; neither
was run on a real Windows or Mac.

**Open:** try Part 1 and section 2 of Seminar 9 on a Windows laptop in Git
Bash before 8 December (Snakemake has long called Windows not fully
supported; the rules use only `script:`, no shell commands). If it fails
there, the fallback is the same page in WSL2, the lecturer's call.

## 2026-12-03 · Lecture 9 before delivery: no taglines, a more gradual start of the fit

**What happened:** the lecturer, looking at the released deck: "this looks
very marketing like... I don't like this at all" (the section slide "The
Answer · A number, its ±, and the model behind it."), and "Also will need a
more gradual introduction, it gets very complicated very fast", marking the
derivative and least squares, the likelihood and χ², and the best line with
its ±. A switch from the weather log to Hubble's 1929 galaxies was
considered and dropped by the lecturer ("let's just keep the weather
then").

**Changed in response:**

- The section slides say what each section holds; four lines of the deck
  and the seminar page that read as taglines are plain statements.
- Least squares in four steps: one number for four hours guessed by eye
  (slide 18), the miss of each hour (19), why the misses are squared, with
  S(25) = 7.77 (20), then the symbols (21). "Which μ Fits Four Hours?" left
  the deck (its three clicks are slides 19–20).
- χ² in words before its table: a miss counted in error bars, 2016's pull
  0.636 and its square 0.40 (slide 30). The likelihood slides (a flat line
  with its Gaussians, the likelihood of ten years, maximum likelihood is
  minimum χ²) moved to For the Curious.
- Before the normal equations: at the best line every nudge raises χ²
  (slide 34: 8.56, 8.80 for a ± 0.02, 9.38 for b ± 0.2).
- The lecture is slides 1–64, about 114 min by its notes; the lecture page
  is renumbered.

## 2026-12-07 · Lecture 9, a review the day before

**What happened:** the lecturer asked for another review before reading the
deck slide by slide, then: "Go ahead and fix everything". Every number of the
main path was recomputed from `weather.csv` (all matched); 15 points were
found and fixed.

**Changed in response:**

- One unit per stretch: the slope is °C a year up to the closed form (the
  live line's corner label now says °C a year, like its slider); slide 41
  says −0.056 °C a year = −0.56 °C per decade before the deck switches.
- Slide 8 adds plain squared distances from 7.16 (4.45) instead of χ²,
  which the hardware part comes before.
- Slide 43's axis says density, not likelihood (the likelihood slides are in
  For the Curious); `viz_fitting_slope_gauss.svg` regenerated.
- Nothing on the main path leans on For the Curious: what the ± leaves out
  is "a new sensor or a moved station: a step in every later year"; the
  checklist says "sensor changes named", not "systematic errors"; the note
  says "ten points and two parameters", not "for 8".
- Slide 61 uses the script and file names of slides 56–63.
- Slide 21's example column fits every row (ŷ: 25 for every hour, with the
  guess μ = 25); slide 31's pull reads (y − 7.16) / σ, as f comes on slide 32.
- Slides 45 and 46 no longer repeat each other: the sum of zero and the
  seven of ten are on the pulls slide only. They stay two slides, so the
  lecture page keeps its numbers.
- Smaller: "Parameters" for k (slide 47), the unit of +0.35 (slide 50), the
  N^1.5 behind ± 0.27 and ± 0.10 (slide 54's note), the rounded nudges of
  slide 34 (note), no forward reference in slide 35's note, "three things"
  (slide 60's note), °C in KaTeX (slides 28, 81).
- The lecture page follows (slide 8's sum, the sensor, N^1.5).

## 2026-12-07 · Lecture 9, hardware first and simpler

**What happened:** the lecturer: "Review and simplify, first hardware, no
'need for slides 2-4', then fitting then reproducibility".

**Changed in response:**

- The hardware part is slides 2–10, straight after the cover, and uses no
  number from the weather log: eight numbers squared and added (173), the
  longest run of heads in ten tosses (4), the eight numbers added in pairs
  (31; a million numbers take 20 rounds). The quote, the weather log and the
  question are slides 11–13, before the fitting part; the quote has a note.
  The quiz on GPUs asks about a million squares and a million tosses.
- Fitting, simpler: "The Slope of S by Formula and by Nudge" and the table
  "Too Many Parameters" move to the start of For the Curious (slide 24
  checks the derivative already; slide 46 now carries χ² = 0 and 8.56 and the
  forecasts); "A Checklist for a Fit" is removed (it repeated slide 50);
  slide 41 no longer repeats the one-σ range of slide 42.
- Reproducibility: the environment comes before Git and the README, which
  both name `environment.yml`.
- The lecture is slides 1–61, about 109 min; For the Curious 62–115, the
  quizzes 116–124. The lecture page is reordered and renumbered, its
  hardware notes follow the new examples.
- Decision taken without asking: slides 2–4 are moved, not deleted. The
  weather log has to be introduced before the fit's first number, and the
  question is answered on slide 51.

## 2026-12-07 (evening) · Lecture 9 without Python on the main path, with quick checks

**What happened:** the lecturer: "I usually don't have time to go through
python snippets, let's focus on interactive demos with sliders, 3d
rotations. Also some 'quick check' questions during the lecture to
reiterate and then the answer shows on click (not multiple choice)", then
"deploy" before all demos were built.

**Changed in response (this deploy):**

- No Python runner on the main path: the squares and the coin tosses
  (slide 5), the rounds of pairs (6), the five sums with â and b̂ pushed
  through (41, now before "The Best Line") and the save times of the chain
  (65) are tables.
- Slide 37: χ² over slope and intercept as a 3D surface that turns, with
  views along the valley, across it and from above, the best line (8.56)
  and two nudges (8.80, 9.38): `components/Chi2Valley.vue`, a deck scene
  for the explain3d addon, computed from the ten yearly means.
- Six "Quick Check" slides (11, 27, 33, 47, 53, 66): one question, the
  answer on a click.
- The main path is slides 1–68, about 117 min; the lecture page is
  renumbered.

**Open:** four slider demos are being built and are not on the slides yet:
the pairs as a tree (slide 6), μ with the misses drawn as squares and S
with its tangent (23), the polynomial degree 0–9 (51), the chain with
click-to-edit (65).

## 2026-12-07 (night) · Lecture 9 in two parts, walking downhill at the centre; Seminar 9 with six stations

**What happened:** the lecturer, looking at the deployed deck: "I didn't
understand the first 15 slides at all"; "'A model has parameters' is not a
statement for a lecture"; "no question first, I don't like that style";
"There is too little about hardware, I want to introduce a bit the main
components, show something about GPU, show something about future hardware,
some videos on transistors or smth... then very gradual introduction to
fitting"; "These surfaces with a path downhill are very good, I want them as
the main star of the fitting lecture but with self contained introduction
to the maths behind it"; "Carefully review and rework this lecture. Can even
split hardware and fitting / automation into two parts"; "Now there flow is
broken, some slides are mathematical, heavy on numbers some are figurative
again. I want a smooth introduction so I can present live"; "then prepare a
very nice illustrative example for the seminar (using snakemake)"; "Make
sure I can already present the lecture tomorrow, push to completion".
Design: `docs/superpowers/specs/2026-12-07-lecture-9-two-parts-descent-design.md`.

**Changed in response:**

- One deck in two parts (two decks next year: a 40-minute deck would fail
  the timing gate, and `pnpm week`, the glossary and the lecture page assume
  one deck per week).
- Part 1 · Hardware, slides 2–20: the main parts of a computer, the memory
  hierarchy, transistors (videos: a FinFET switching, a zoom into a CPU),
  fifty years of transistor counts (`viz_hardware_transistors.svg`, a
  logarithmic axis), EUV lithography (IBM video), the CPU and the GPU
  (videos: CPU vs GPU, inside a GPU chip), work that splits, sums in pairs
  (demo `PairSum`), the FPGA, the LHC triggers, which chip for which work,
  what comes next (Google Willow video), a quick check. Sources in
  `docs/research/2026-12-week9-hardware-facts.md`; videos in
  `videos/manifest.toml`.
- Part 2 · Fitting: four hours, misses, squares, S, the derivative; walking
  downhill (the update rule, three steps by hand, demo `DescentSteps` for
  the step size, where the steps stop: the mean); a line (two guessed lines
  with S, the update rule for a line, the map, demo `DescentValley`: the
  path down the turning valley with η live); then σ, χ², Δχ² = 1, the
  residuals, the write-up. The closed form and the number-heavy tables are
  in For the Curious. Section titles name what the part shows.
- Automation unchanged in content; the quick checks stay (eight on the
  main path).
- The main path is slides 1–77, about 139 min, 14 of them six videos that
  can be skipped (the lecture page lists them).
- Seminar 9: six Baltic stations through one set of rules with a wildcard,
  `-c 4` running stations in parallel, `--dag` drawn with Graphviz, warming
  stripes beside the slopes; Part 3 asks whether the warming sped up after
  1990. Tested on Linux with Snakemake 9.27.2; not yet on Windows.

**Open:** three demos stopped by an interruption were not rebuilt (μ with
the misses drawn as squares, the polynomial degree, the chain with
click-to-edit); those slides keep a figure or a table. Seminar 9 is not
tried on Windows. `~/.local/bin/yt-dlp` (2026.07) gets HTTP 403 from
YouTube; a newer one worked from `/tmp`.

## 2026-12-07 (late) · Lecture 9: demos, textbook wording, no For the Curious

**What happened:** the lecturer: "the style to be less cartoonish, more and
various examples of gradient descent (and other demos)"; "More interactive
examples"; "More videos"; "Let's go with branch education then"; "The
wording still a bit sloppy / marketing like, I like laconic / textbook like
lectures. Review and make sure everything is coherent. No need for 'for the
curious' just make sure everything flows nicely".

**Changed in response:**

- No emoji and one card style on the main path (the cover's aims badge
  stays as on every deck).
- Titles name what the slide shows ("Parallel and Sequential Work", "The
  Trigger Chains of ATLAS, CMS and LHCb", "Gradient Descent", "The
  Least-Squares Line", "Overfitting", …); captions without questions.
- Demos (all SVG, presenter ↔ audience sync): MemoryScale, MissSquares (three
  stages over slides 29–31), SecantTangent, LineDescent (with one year per
  step: stochastic gradient descent), PeakValley (gradient descent on the
  LHCb D⁰ peak over μ and σ, where far starts stall), SlopeChi2, PolyDegree,
  MoreYears, StaleChain; with PairSum, DescentSteps and DescentValley before.
- Videos added: a laptop opened (Branch Education), one bit of RAM (Branch
  Education), a GPU against a CPU (Branch Education), the CERN Data Centre
  and the WLCG (CERN, © CERN, educational use with credit), gradient descent
  (3Blue1Brown, 56 s with his credit, as his FAQ allows); two clips cut as
  repeats. Branch Education clips are re-hosted with the lecturer's
  agreement.
- For the Curious is parked in `lectures/content/parked/09_for_the_curious.md`;
  the D⁰ peak is now a second example on the main path; "Notation", "Three
  Steps, by Hand", "The Slope Within One σ" and the static map of S(a, b)
  left the deck (the demos show their numbers).
- The lecture is slides 1–80, about 148 min (HEAVY, above 145): the lecture
  page lists the videos and demos to leave out for two hours.

## 2026-12-08 (night) · Lecture 9: three more demos, a 3D EUV video

**What happened:** the lecturer: "Don't need slide 18" (the CERN Data Centre
video); "Slide 8 EUV would like a better video showing in 3D the EUV
machine"; of the proposed examples, "4 5 6 but make them self contained and
understandable even without me have some slides leading up to it if needed",
"then deploy".

**Changed in response:**

- Slide 8: ASML's EUV machine in 3D, a 2:03 excerpt of Branch Education's
  "The EUV Photolithography System" (made with input from ASML); the tin
  source is in another chapter (15:32–18:29) if wanted.
- Amdahl's law: a slide with the formula worked on p = 95 % (7.74 on 12
  cores, 19.98 on 16 384, at most 20), then `AmdahlLaw.vue`.
- A trigger cut on LHCb data: a slide introducing the file (91 583 K⁻π⁺
  candidates, mass and pT, CERN Open Data record 401), then
  `TriggerCut.vue` (data `public/data/l09_d0_trigger.json` from
  `figures/src/interactive_l09_trigger_data.py`): at pT > 6000 MeV/c, 4 % kept,
  S/B 0.78 → 4.95, 89 % of the D⁰ lost.
- Leaving one year out (`LeaveOneOut.vue`): without 2025 the slope is
  +0.22 ± 0.90 per decade.
- Each demo carries one line of instruction on screen. The lecture is slides
  1–84, about 158 min (HEAVY); the lecture page lists what to leave out.

## 2026-12-08 · Lecture 9 delivered, Seminar 9 not held: the lecturer's notes

**What happened:** "Didn't do seminar, liked the lecture, but normally it
would be 3 different ones". Lecture 9 (hardware, fitting, reproducibility;
slides 1–84, about 158 min) was given; Seminar 9 (six Baltic stations,
Snakemake) was not run, so its page is still untested in a room and on
Windows or macOS.

**Changed in response:** nothing yet. For a future run of the course:
Lecture 9 is material for three lectures (hardware; fitting; reproducibility),
each with its own seminar.

## 2026-12-14 · The review of 13–14 December applied: one card style, endings, the site and the repository

Not a session: a tidy-up asked for by the lecturer after a read-only review
(`docs/superpowers/specs/2026-12-14-course-review-style-flow-urls.md`, on the
branch `plan/curriculum-2027`): "See if the style is uniform, if story
telling can be improved, if the flow is good and if the slides are not
sloppy. If both the repo and the urls where the lectures and seminars are
are tidy and clear", then "Yes and not only the quick wins, ataskaita can be
fixed".

**Changed**

- Lectures 1–8: one card style (`card-primary`), no emoji in card headings
  or titles (the `zsh · Git Bash` and 🍎/🪟 labels of rule 12 stay), meaning
  that colour or emoji carried now in words ("Misleading:", "Honest:",
  "Before:", "After:"), every Recap one table in Lecture 9's form, titles
  that failed the skill's test rewritten (question-first, slogans, ", Live").
- Lecture 1: no `gradient-text`; plain statements instead of coaching lines;
  the course map lists the nine lectures given and the presentations; a
  Recap; the CERN slides a section before it.
- Lecture 2: the editor and Markdown part is a section of the main path and
  a row of the Recap. Lecture 3: its 28 big-type slides are 8 slides in the
  standard layout; the bit-depth slide, the file-size, `xxd` and SHA-256
  slides and the old Key Takeaways parked (106 min). Lecture 5: section lines
  as statements, the figure, JSON and web-service slides after functions.
  Lecture 6: the answer before the fork and pull request, now a section of
  its own. Lecture 7: one answer slide and the Recap (Wrap-up and Checklist
  parked). Lecture 8: the variance algebra in For the Curious, one answer
  slide (116 min).
- Lecture pages 1–8 renumbered; the lecturer's run notes in folded
  "For the lecturer" blocks; history sections named "Slides that left the
  deck".
- Workbook: titled "Workbook"; "This week" the presentations of 15 and 22
  December; the scratch page out of the nav (`docs/lecturer-misc.md`); the
  nav names each seminar's lecture; overview, Seminars 1, 8 and 9 corrected
  (S1 Part 3 asks for the total; S9's showcase shows each Snakefile change,
  the full files folded); one "Library card" and one "Tool-agnosticism".
- Site: Lecture 9's address is `09-hardware-fitting-reproducibility`; every
  old slug redirects (404 page); allOnly decks at the root redirect to
  `all/`; `all/` tags drafts "draft, not taught" and has its own tab title;
  `ataskaita/` links only release assets and pages that exist; block C is
  "Fitting & Models".
- Repository: 41 unused data files to `lectures/workbook/parked/data/`;
  `landing/banner/` (162 MB) and `misc/python/cwilke/` (42 MB) removed;
  parked slide files named `NN_cut_slides.md`; an index of the specs and
  plans; the README brought up to date.

**Gates:** all 16 decks and the landing pass `pnpm qa` (zero overflow,
fidelity), `pnpm timing:check` passes, `mkdocs build --strict` passes, the
runner blocks of Lectures 3, 5 and 8 run.

**Open:** about 25 stale remote branches and PRs #4 and #8 (the lecturer's
call); the October seminar zips on the weather-project Releases page; slides
over 25 words (Lectures 1–8 keep most of theirs: the 2027 rebuild); L07's
in-plot titles and framed legend wait for a figure pass; Lecture 3 keeps
four terminal slides to stay above 105 min.

## 2026-12-14 (evening) · Grade files purged from history, stale branches and the October zips deleted

The lecturer, to the three questions left open above: "Yes, yes, delete".

- **History rewritten** with `git filter-repo --sensitive-data-removal`:
  `misc/exams/2026.csv`, `misc/exams/2025_grades_q1.csv` and
  `misc/exams/2025_grades_q2.csv` (names, e-mails and grades) are gone from
  every commit of `main`, `ff2026`, `bs2026`, `plan/curriculum-2027` and the
  tags `ataskaita-2026-10-30` and `videos`, which were force-pushed; no other
  file in the history held student e-mails. The content of `main` is
  unchanged (same tree). Every commit id from April 2026 on is new: old
  clones must be deleted and cloned again.
- **GitHub still serves the old commits** by their ids and through the refs
  of the eight pull requests until GitHub Support purges them; that request
  is the repository owner's to make, with the list of first changed commits
  (kept with the local backup).
- **25 stale branches deleted** on GitHub; PRs #4 and #8 closed. Kept:
  `main`, `ff2026`, `bs2026`, `plan/curriculum-2027`.
- **The release `seminar-files` of `weather-project` deleted** with its tag
  (the October zips, `weather.csv`, `coldest_hour.py`; nothing linked them).
- A local backup of every ref before the change (a git bundle), the commit
  map, the old branch tips and the release's files are kept outside the
  repository on the lecturer's machine; they still hold the grade files.
