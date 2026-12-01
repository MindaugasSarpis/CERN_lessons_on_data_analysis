# Week 9: Hardware, Fitting, Reproducibility · Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Lecture 9 teaches hardware, fitting and reproducibility in one 2 h lecture, Seminar 9 teaches Snakemake, and every deck not taught this semester (10–12, 14–16) is parked, unpublished, for 8 December 2026.

**Architecture:** Lecture 9 is reworked in place (`lectures/content/slides/09_Parameter_Estimation_and_Fitting.md`, slug unchanged): a new opening and hardware part before the fitting core, a reproducibility part after it, and the cut fitting slides moved to For the Curious. Seminar 9 is a new page in the showcase-then-problem form. Parking moves whole files and removes manifest entries and nav lines; no generator learns a new "parked" flag.

**Tech Stack:** Slidev decks (markdown, Vue components, UnoCSS), MkDocs Material workbook, Node build scripts in `scripts/`, Python figure modules in `figures/src/` (canonical env `~/micromamba/envs/figures`), Snakemake 9 from bioconda.

**Spec:** `docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md` (read it whole first), plus CLAUDE.md and `docs/authoring.md`.

## Global Constraints

- Every shell command: `export PATH=~/micromamba/envs/outreach_talks/bin:$PATH` first (node, pnpm, ffmpeg). Heavy renders (`pnpm review`, `pnpm qa`, `pnpm qa:shots`, Playwright) inside `flock /tmp/slidev-stage-shots.lock <cmd>`.
- Work is committed and **pushed to `main` after each task** (lecturer, 1 Dec 2026); a push deploys, so every push passes `pnpm qa --changed-since origin/main` and `pnpm timing:check` first. Lecture 9 stays `draft: true` until `pnpm week 9` on 8 December.
- Deck rules (CLAUDE.md): cover = `layout: cover` + `title`; laconic slides; one type scale; zero overflow; figures vector (`grep -c '<image' viz_*.svg` = 0); Python only as runner blocks ```` ```py {monaco-run} {autorun:false} ````, ≲10 lines, plain Python, no library calls; notes `**Say:**`/`**Ask:**`/`**If asked:**` then `(~N min)`; titles pass the `writing-lecture-slides` test; the deck leans on no other lecture.
- **Schematic slides** (lecturer, 1 Dec 2026): prose on a slide ≤ 25 words (formulas, tables, code, figure labels not counted), no bullet lists of sentences; the explanation goes into the "Lecture notes" section of `lecture_9.md`. Checked by `node scripts/slide-words.mjs 09-parameter-estimation-and-fitting --max 25` (Task 2).
- **The weather log is introduced in Lecture 9 itself** before its first number; **no variance or covariance algebra on the main path** (lecturer, 1 Dec 2026).
- Lecture 9 estimate in `pnpm timing:check` between **112 and 122 min** (2 h slot, no skip list); Seminar 9 declares `<!-- ~120 min -->`.
- Seminar: Part 1 ≤ 15 min; nothing handed out; data fetched from its public address with source and licence named; one environment `analysis`; Snakemake from **bioconda `snakemake-minimal`** (`conda install -c conda-forge -c bioconda snakemake-minimal`), the only non-conda-forge package, its reason on the page; rules use `script:` (Python files), never `shell:`; zsh and Git Bash lines identical; `python`, never `python3`.
- Every number on a hardware slide has its public source in the slide's note or caption; never invent one, never write "made up".
- Never commit grade CSVs; no student names; nothing private in committed files.

## Review Focus

1. **A Windows laptop in Git Bash running the seminar.** Expected: install and every rule run with the page's lines. Not testable here; Task 6 pins what can be: solver dry runs for `win-64` and `osx-arm64`, no `shell:` rule, forward-slash relative paths, and an "Open" line in the delivery log asking the lecturer to try Part 1 on Windows before 8 Dec.
2. **NOAA's address not answering in the room.** Expected: the page says what to do (show the printed outputs; the download rule's output can be copied from a neighbour). Task 6 adds that line under "Before the session" and a test step that runs the workflow with the download rule's output already present (`-n` shows only later rules).
3. **A student who missed Seminar 8 or Lecture 8.** Expected: Seminar 9 starts from nothing, `analysis` made fresh in Part 1 works. Task 6 runs the page in a brand-new environment in a brand-new folder.
4. **Stepped slides at later clicks.** `pnpm qa` measures click 0 only. Tasks 3–5 screenshot every new slide with clicks at its last click (`--clicks` in the review tool or `?clicks=N` in the URL) and read them.
5. **Links into parked pages.** Expected: no page of the published workbook links a parked page, no deck says "Lecture 10". Task 1 greps for them and runs `mkdocs build --strict`.

---

### Task 1: Park Lectures 10–16 and their workbook pages; week 10–11 are presentations

**Files:**
- Move (git mv): `lectures/content/slides/{10_Classification_and_the_Perceptron,11_From_Neurons_to_Language_Models,12_Code_That_Lasts,14_Concepts_of_Data_Analysis,15_Computing_Infrastructure,16_Machine_Learning_and_AI}.md` (exact names from `ls`) → `lectures/content/parked/decks/`
- Move: `lectures/content/glossary/{10,11,12}.md` → `lectures/content/parked/decks/glossary/`
- Move: `lectures/workbook/docs/lectures/lecture_{10,11,12,14,15,16}.md`, `lectures/workbook/docs/seminars/seminar_{09,10,11,12,14,15,16}.md` → `lectures/workbook/parked/lectures/`, `lectures/workbook/parked/seminars/` (seminar_09 is the NumPy page; rename it there to `seminar_09_numpy.md`)
- Create: `lectures/content/parked/decks/README.md`, `lectures/workbook/parked/README.md`
- Modify: `lectures/content/decks.json`, `lectures/workbook/mkdocs.yml` (nav), `lectures/workbook/docs/index.md`, `lectures/workbook/docs/seminars/overview.md`, `scripts/week.mjs`, `scripts/gen-landing.mjs:73` (the description), `README.md`, `CLAUDE.md`, `docs/authoring.md` (lecture list, block E, the 9 Nov line)
- Regenerate: `lectures/workbook/docs/glossary.md` (`pnpm glossary`)

**Interfaces:**
- Produces: a manifest whose decks are 01–09 only; `decks.json` entry of 09 with `"title": "Hardware, Fitting, Reproducibility"`, slug `09-parameter-estimation-and-fitting`, still `draft: true`. `pnpm week 10` and `pnpm week 11` succeed and write "This week: 15 December" / "22 December" with one row `| Project presentations | … |`, releasing nothing.

- [ ] **Step 1:** Make a working MkDocs: `micromamba create -y -n workbook -f lectures/workbook/env.yaml` (or the env file the workbook names; if none, `-c conda-forge mkdocs-material pymdown-extensions` plus what `mkdocs.yml` plugins list). Run `cd lectures/workbook && ~/micromamba/envs/workbook/bin/mkdocs build --strict -d <scratchpad>/site`. Expected: exit 0 on today's `main` (baseline).
- [ ] **Step 2:** Write the move list and parked READMEs. `parked/decks/README.md` holds, for each parked deck, its `decks.json` entry verbatim (as JSON in a fence) and one line on what it is; `workbook/parked/README.md` says these pages are kept for another course or next year and how to bring one back (move back, nav line, `decks.json` entry).
- [ ] **Step 3:** `git mv` every file above; remove the six entries from `decks.json`; set 09's title; drop the nav lines (lectures 10–16, seminars 9–16 except the new S9 added in Task 6); in `index.md` the lecture list ends at 9 with "Hardware, Fitting, Reproducibility"; `overview.md` stops naming Seminars 10–16 and Lecture 10 (line 121 and the Seminar 12 lines); `gen-landing.mjs` description reads `'Lecture slides: nine lectures in three blocks.'`.
- [ ] **Step 4:** `scripts/week.mjs`: `const PRESENTATIONS = new Set([10, 11]);` before the deck lookup; for N in it, skip release, write "This week: <date>" with the single row `| Presentations | Project presentations, in the order agreed in class |`, and `--verify` checks only the workbook home. Run `pnpm week 10 --dry-run`. Expected: prints `Week 10, 15 December: project presentations`, exit 0.
- [ ] **Step 5:** `pnpm glossary` (regenerates `glossary.md` without L10–12 terms). Then grep: `grep -rn -E 'lecture_1[0-6]|seminar_1[0-6]|seminar_09' lectures/workbook/docs lectures/workbook/mkdocs.yml` → no output; `grep -n -E 'Lecture 1[0-6]|Lectures 1[0-6]|Seminar 1[0-6]' lectures/content/slides/0*.md lectures/workbook/docs/**/*.md` → only lines that are not about the parked decks (read each).
- [ ] **Step 6:** Gates: `pnpm build` (the landing lists 01–09, block D/E sections absent), `node scripts/check-landing.mjs` per CLAUDE.md, `pnpm qa --changed-since origin/main`, `pnpm timing:check`, the strict MkDocs build of Step 1. Expected: all exit 0. Note: Seminar 9 is missing from nav until Task 6; `decks.json`'s 09 entry must have `"seminar": null` until then (gen-entries fails on a missing page), restored in Task 6.
- [ ] **Step 7:** Commit ("Lectures 10-16 parked, unpublished, for another course or next year: …") and push; delivery-log line under a new entry "2026-12-0X · Week 9 rework" (create it here, later tasks append).

### Task 2: Lecture 9 opening and the fitting core cut to ~65 min

**Files:**
- Modify: `lectures/content/slides/09_Parameter_Estimation_and_Fitting.md`
- Possibly modify: `figures/src/fitting.py` (or the family that draws L09's figures; find with `grep -l viz_fit figures/src/*.py`) only if a kept figure needs a change

**Interfaces:**
- Produces: the deck order `cover → quote → motivation → [data-set slides] → [hardware placeholder section slide "# The **Hardware**"] → fitting sections → [reproducibility placeholder section "# Reproducible **Analysis**"] → Wrap-up → Recap → For the Curious → Check Yourself`. Tasks 3 and 4 fill the placeholders.

- [ ] **Step 1:** Baseline: `pnpm timing` and record L09's estimate (124) and the note minutes per section (spec lists them).
- [ ] **Step 2:** Data-set slides (one or two) after the motivation: the station (name and place as `weather.csv`'s provenance records it; check `lectures/content/slides/08_*.md`'s opening slides and the README of the project for the wording already used), hourly 2016–2025, the columns the deck uses, 87 552 measured hours, 120 rows of `-999`, the ten yearly means (7.60, 6.51, 7.97, 7.27, 6.83, 7.25, 6.60, 8.31, 7.27, 5.98). No sentence leans on Lecture 8.
- [ ] **Step 3:** Move to For the Curious, in this order and before the existing curious slides: section "Walking Downhill" whole (3D valley included), section "A Curve: the Yearly Cycle" whole, "σₐ in Closed Form", "The Slope as r Times the Spreads", "Why x Counts from 2016", "What χ² Should Be", "When χ² Is Not a Test", "Neighbouring Days Are Alike", "The Same Trend from 3648 Days", and any slide whose main path needs variance/covariance algebra. Shorten "The Best Line in Closed Form" to the normal equations' result plus one push-through of the ten years (the derivative steps go curious). Keep the explainer slide of every notion at its first figure.
- [ ] **Step 4a: the word check.** Create `scripts/slide-words.mjs <slug|file> [--max N]`: reads the deck's sources from `decks.json` (or a file), splits slides as `gen-entries.mjs` does, strips frontmatter, notes (`<!-- … -->`), fences, `$…$`/`$$…$$`, tables, HTML tags and `<MCQ>`/component blocks, counts the remaining words per slide, prints `slide N  words  title` for slides over `--max`, exit 1 if any on the main path (before `# For the **Curious**`). Check it on Lecture 8: it must list the wordy end slides the lecturer named (e.g. "Writing a Result with Its ±", "A Checklist for a Mean") and not the formula slides.
- [ ] **Step 4b:** Thin every kept fitting slide to ≤ 25 words; move what goes into a draft of the Lecture notes (`lecture_9.md`, section "Lecture notes", part "Fitting"), in full sentences. `node scripts/slide-words.mjs 09-parameter-estimation-and-fitting --max 25` → no main-path slide listed for the fitting part.
- [ ] **Step 4:** Fix every slide whose text or note referred to a moved slide ("as gradient descent showed") so the main path reads alone; Recap bullets updated.
- [ ] **Step 5:** `flock … pnpm review 9`. Expected: zero overflow; read the contact sheets of every slide touched. `pnpm timing` → fitting part (sum of its notes) 60–70 min.
- [ ] **Step 6:** Commit and push (deck is a draft).

### Task 3: The hardware part (~25 min)

**Files:**
- Modify: `lectures/content/slides/09_Parameter_Estimation_and_Fitting.md` (the hardware section)
- Create: `figures/src/hardware.py` (family `hardware`, registered as the other families are in `figures/src/build.py`), output `lectures/content/public/figures/viz_hardware_*.svg`
- Create: `docs/research/2026-12-week9-hardware-facts.md` (each fact, its value, its source URL, the date read)

**Interfaces:**
- Consumes: the placeholder section of Task 2.
- Produces: figures `viz_hardware_fpga.svg` (logic blocks and wiring, "wired for one computation") and `viz_hardware_collision_path.svg` (one collision: 40 MHz → FPGA trigger, µs → GPU/CPU software trigger → disk), house look per `docs/svg-figure-recipe.md` and the memory "Figure look: scientific".

- [ ] **Step 1:** Research and record in the facts file, each from a public primary or institutional source (CERN, the experiments' pages or papers, Cochrane-level care): LHC bunch-crossing rate 40 MHz; ATLAS and CMS Level-1 trigger latency (µs) and output rate, implemented in FPGAs/ASICs; LHCb Run 3 first-level software trigger (HLT1, "Allen") on GPUs since 2022: input rate and number of GPUs; one consumer GPU's core count and one CPU's (reuse L15's M2 Pro / RTX 4090 table only after checking its numbers). Expected: every value has a URL.
- [ ] **Step 2:** Slides, in order (titles pass the `writing-lecture-slides` test): section slide; a CPU and a GPU (from L15 "Thousands of Small Cores", reworded, `gpu1.webp`); the CPU-vs-GPU video slide (`<VideoPlayer src="CPU_vs_GPU_Demo.mp4" autoplay />`, already in `videos/manifest.toml`); a runner block that sums the squared deviations of a list of hourly temperatures from the log (the χ² kind of sum: the same step on every value, independent) and one that runs three steps each needing the last (the descent kind), both plain Python, ≤10 lines, timing optional; "When a GPU Pays Off" (from L15, no reference to Lectures 11 or 15); the FPGA with `viz_hardware_fpga.svg`; the path of one collision with `viz_hardware_collision_path.svg` and the facts; a closing table "work · chip · why" (CPU, GPU, FPGA, ASIC).
- [ ] **Step 3:** `~/micromamba/envs/figures/bin/python figures/src/build.py --only hardware`; `grep -c '<image' lectures/content/public/figures/viz_hardware_*.svg` → 0 each; `class: fill` + `fig-fill` on figure slides; after the layout, a `--flat-base` build then `node scripts/measure-figures.mjs --only 09-parameter-estimation-and-fitting` in the same command, regenerate.
- [ ] **Step 4:** `flock … pnpm review 9 --from <first hardware slide> --to <last>`; read the sheets, and each clicked slide at its last click. `pnpm qa:runners --only 09-parameter-estimation-and-fitting` → every runner prints its commented value. Hardware notes sum 22–28 min. `node scripts/slide-words.mjs … --max 25` lists no hardware slide; the explanations are in the Lecture notes' "Hardware" part.
- [ ] **Step 5:** Commit and push.

### Task 4: The reproducibility part (~25 min)

**Files:**
- Modify: `lectures/content/slides/09_Parameter_Estimation_and_Fitting.md` (the reproducibility section)
- Sources to read, not edit: `lectures/content/parked/decks/12_Code_That_Lasts.md` (sections "One Command", "Delete and Rebuild", "Environments", For the Curious "Rebuild Only What Changed"), `lectures/content/parked/decks/13_Reproducible_Workflows.md`

**Interfaces:**
- Consumes: the placeholder section of Task 2; the fit's numbers of Task 2 (slope −0.56 ± 0.80 °C per decade).
- Produces: the chain's file names, used again by Seminar 9's showcase wording: `data/raw/weather.csv` → `results/hours_checked.csv` → `results/yearly_means.csv` → `results/fit.txt` → `results/fit.svg`.

- [ ] **Step 1:** Slides: section slide; the chain as a Mermaid diagram (house settings, no `%%{init}%%`) with the five files and four steps; one command rebuilds it (`bash rebuild.sh` as a static fence with its real output lines from running it on the weather project here); delete the results, rebuild, the same numbers (static fence, real output); "out of date" defined: an output older than one of its inputs, as a runner block that takes a dict of file → modification time and a list of steps (inputs, output) and prints the steps to run (≤10 lines, numbers in a comment); the environment in one slide (`environment.yml` with the packages the chain uses, pinned as `conda env export --from-history` writes them); the last slide: one step written as a rule (static fence: `rule fit:` with `input`, `output`, `script`), the bridge to the seminar.
- [ ] **Step 2:** Make the fences true: build the chain here in a scratch folder (scripts in plain Python + `rebuild.sh`), run it, paste the real outputs; keep the scratch scripts out of the repo.
- [ ] **Step 3:** `flock … pnpm review 9 --from … --to …`, read sheets and last clicks; `pnpm qa:runners --only …`. Notes sum 22–28 min. `node scripts/slide-words.mjs … --max 25` lists no reproducibility slide; the explanations are in the Lecture notes' "Reproducibility" part.
- [ ] **Step 4:** Commit and push.

### Task 5: Close, quizzes, glossary, lecture page, timing

**Files:**
- Modify: `lectures/content/slides/09_Parameter_Estimation_and_Fitting.md` (cover quote/motivation if needed, Wrap-up, Recap, Check Yourself)
- Modify: `lectures/content/glossary/09.md` (8–25 rows; add GPU, FPGA, trigger, latency, rule, workflow, dependency graph; cut terms now only in For the Curious; First on = the exact `# ` title)
- Modify: `lectures/workbook/docs/lectures/lecture_9.md` (plan by slide numbers, click slides, runner slides, Check yourself answers, seminar link text)

- [ ] **Step 1:** Recap: three groups of "You can now…" (hardware, fitting, reproducibility). Quizzes: 6–9 `<MCQ>`, at least two per part, each question ≤ 3 lines, `code` spans only; their answers on `lecture_9.md`.
- [ ] **Step 2:** `pnpm glossary`; no "First on matches no slide" warning.
- [ ] **Step 3:** `pnpm timing` → L09 between 112 and 122 min; `pnpm timing:check` exit 0.
- [ ] **Step 4:** Full deck: `flock … pnpm qa --only 09-parameter-estimation-and-fitting` (overflow, fidelity), `pnpm qa:runners --only 09-parameter-estimation-and-fitting`; read every contact sheet in batches (subagents allowed); list `grep '^# '` titles and run the title test on each.
- [ ] **Step 4c:** `node scripts/slide-words.mjs 09-parameter-estimation-and-fitting --max 25` → exit 0 for the whole main path.
- [ ] **Step 5:** Rewrite `lecture_9.md` from the built deck's slide numbers (recount; check against the screenshots' numbers), then its section "Lecture notes": full prose for the three parts (hardware, fitting, reproducibility), about 1500–2500 words, each paragraph naming the slides it goes with, every number as on the slides; written for a student who missed the lecture and for the lecturer preparing it. Strict MkDocs build.
- [ ] **Step 6:** Commit and push.

### Task 6: Seminar 9 · Snakemake

**Files:**
- Create: `lectures/workbook/docs/seminars/seminar_09.md`
- Modify: `lectures/workbook/mkdocs.yml` (nav line `S9 Snakemake: seminars/seminar_09.md`), `lectures/content/decks.json` (09: remove `"seminar": null`), `lectures/workbook/docs/seminars/overview.md` (the week 9 line)
- Read first: `docs/seminar-page-recipe.md` (rule 7), `lectures/workbook/docs/seminars/seminar_08.md` (current form, the GHCN-Daily Vilnius file, its terms and citation)

**Interfaces:**
- Consumes: Task 4's file names (adapted to the daily Vilnius file: `data/raw/LH000026730.csv` → `results/yearly_means.csv` → `results/fit.txt` → `results/fit.svg`).

- [ ] **Step 1: Install test.** `micromamba create -y -n s09test -c conda-forge -c bioconda python pandas matplotlib snakemake-minimal`; `micromamba run -n s09test snakemake --version` → prints 9.x. Solver dry runs: `CONDA_SUBDIR=win-64 micromamba create -n s09win --dry-run -c conda-forge -c bioconda python pandas matplotlib snakemake-minimal` and the same with `osx-arm64` → both solve. Record versions and sizes for the page. If either fails: stop and report to the lecturer (spec: WSL2 fallback is theirs to choose).
- [ ] **Step 2: Build the workflow in an empty scratch folder**, exactly as the page will type it: `Snakefile` with rules `download` (Python script fetching the NOAA file to `data/raw/`), `yearly` (yearly mean of `TAVG`, years with complete data only; state the rule used), `fit` (least squares slope and ± per decade from the yearly means over a `params` first/last year, plain NumPy or the five sums), `figure` (points, line); `scripts/*.py` with `snakemake.input`/`output`/`params`. Run `snakemake -c 1`, `snakemake -n` after touching nothing (nothing to do), after changing the first year (`fit` and `figure` only), `--forceall`, `--dag` if Graphviz is in the env (else the page's Mermaid). Save every output for the page.
- [ ] **Step 3: The problem (Part 3)** with a wildcard: the same rules for a second GHCN-Daily station (pick one with complete `TAVG` 1991–2025 in a nearby country, its file at the same address pattern, licence the same) or a second season; the question compares two slopes with their ±. Solve it here; the folded solution holds the real numbers.
- [ ] **Step 4: Write the page** per the recipe: header with `<!-- ~120 min -->`, today's question, "Before the session" (room needs, data terms and citation, the bioconda reason, "if NOAA does not answer: show the outputs on this page"), Part 1 (≤ 15 min: folder, `conda activate analysis` or `conda create -n analysis -c conda-forge python pandas matplotlib` then the bioconda line; `snakemake --version`), Part 2 (four examples, each: what to type, real output, **Notice:**, **Ask the room:**, then one library card), Part 3 (Predict, Solve, Check the machine's work, Hand in, folded hints and solution), Part 4, "Aims practised".
- [ ] **Step 5: Run the page as a student** in a new empty folder with a fresh env made by Part 1's lines; every output matches the page (versions may differ in the last digit; the page's Check allows it). Also: with `data/raw/LH000026730.csv` already present, `snakemake -n` lists only `yearly`, `fit`, `figure`.
- [ ] **Step 6:** `pnpm timing:check` (seminar declares 120), strict MkDocs build, `pnpm qa --changed-since origin/main`. Commit and push. Delivery log: what was tested on Linux, what was not (Windows, macOS), "Open: lecturer to try Part 1 on a Windows laptop before 8 Dec".
- [ ] **Step 7:** Remove the test envs (`micromamba env remove -n s09test -n s09win -y`).

### Task 7: Wrap up the week's docs and verify the deploy

**Files:**
- Modify: `docs/superpowers/specs/2026-11-09-weeks-8-12-ideas-and-tools-design.md` (one line under "Week 9" pointing to the new spec), `docs/delivery-log.md` (the week 9 entry complete), CLAUDE.md lecture list if Task 1 left anything

- [ ] **Step 1:** `pnpm week 9 --dry-run` → "Week 9, 8 December: Lecture 09 Hardware, Fitting, Reproducibility, Seminar 9", would flip only 09 to live. Do **not** run it for real (that is release day).
- [ ] **Step 2:** Push; wait for the run on `main`: `gh api 'repos/mindaugassarpis/cern_lessons_on_data_analysis/actions/runs?branch=main&per_page=1'` → `completed success`; `curl -s -o /dev/null -w '%{http_code}' https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis/workbook/seminars/seminar_09/` → 200, and `…/10-classification-and-the-perceptron/` → 404.
- [ ] **Step 3:** Report to the lecturer: what changed, the open points (Windows trial; anything Task 3's research could not source).
