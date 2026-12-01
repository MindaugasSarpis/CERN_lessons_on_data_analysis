# Week 9, the last lecture: hardware, fitting, reproducibility; Seminar 9 on Snakemake

Date: 1 December 2026. Status: approach chosen by the lecturer (option 1 below);
design for the lecturer's approval.

## Intent and the why

Week 9 (Tuesday 8 December 2026, 15:00–19:00) is the last lecture and
seminar of the course. The two Tuesdays after it (15 and 22 December) are
for the students' project presentations (lecturer, 1 Dec 2026). Lectures 10,
11 and 12 are no longer taught.

Lectures 10–12 and block E (14–16) are parked, unpublished, for later use
(another course, or next year).

What the lecturer wants in that one session, in this order:

1. **Hardware: GPUs and FPGAs.** The students asked for it.
2. **Data fitting and parameter estimation**, which Lecture 9 already
   teaches, cut to fit.
3. **Analysis reproducibility**, introduced in the lecture.
4. **The seminar works on Snakemake.**

Everything fits into 15:00–19:00: a 2 h lecture and a 2 h seminar.

## Goals

- One deck, Lecture 9, teaching the three topics in the lecturer's order,
  estimated by `pnpm timing:check` inside its band and aimed at about
  115–120 min, so it fits the 2 h slot without a skip list.
- The three parts are one story about the weather log: the fit is a sum
  over many values (what GPUs are good at), the fit is one step of a chain
  of steps (what reproducibility is about), and the seminar writes that chain
  as a Snakemake workflow.
- Seminar 9 is a Snakemake seminar in the course's seminar form (showcase,
  then a problem; nothing handed out; open data at its public address).
- The rest of the site says what the course now is: nine lectures, then
  two Tuesdays of presentations; the untaught decks are kept, unpublished.

## Non-goals

- No rework of Lectures 10–12 or block E: they are parked as they are.
- No change to Lectures 1–8, except the Lecture 1 schedule slide, which is
  already done (1 Dec 2026).
- No GPU or FPGA code: no CUDA, no CuPy, no hardware description language,
  on a slide or in the seminar.
- No cluster, container or continuous-integration material.

## Anti-goals (failure even if it builds)

- A lecture that runs over the 2 h, or a hardware part the room cannot
  follow without a computing background.
- Hardware slides that are a catalogue of chips: every claim needs a number
  the room can hold on to, and a real source.
- A Snakemake seminar that stalls on Windows laptops in its first 15 minutes.
- A fitting part so cut that "± of the slope" or "residuals" appear without
  their explainer slide (house rule: anything a figure shows for the first
  time gets its explainer where it first appears).

## Constraints (house rules that bind this design)

- **Schematic slides, words in the lecture notes** (lecturer, 1 Dec 2026,
  overall feedback on the semester: "sometimes it was quite difficult to present (especially towards the end of each lecture, quite a lot of words on each slide, difficult to follow line). Slides could be a bit more schematic, and there could be lecture notes with more words" and "On a few occasions I ended up skipping slides because they are quite wordy and I don't want to read slide live"): each slide is a diagram, a
  figure, a table, a formula with its numbers, or a code block with its
  output; prose on a slide is at most two short lines (about 25 words,
  formulas, tables, code and figure labels not counted); no bullet lists of
  sentences. What the lecturer would otherwise read off the slide goes into
  the **lecture notes**: the workbook's `lecture_9.md` gains, after its
  plan, a section "Lecture notes" in full prose, part by part, that students
  can read and the lecturer can prepare from. This holds most of all for
  the end of the lecture (reproducibility), where the room was most lost.

- CLAUDE.md and `docs/authoring.md` hold: laconic slides, the type scale,
  zero overflow, vector figures, runner blocks for Python, notes in the
  `**Say:**`/`**Ask:**` form with `(~N min)`, a deck that is
  self-contained, quizzes and For the Curious after the Recap at 0 min.
- A lecture teaches the idea: each expression is followed by a real number
  from the weather log, plain Python only, no library calls on a slide. The
  hardware part follows the same rule where it can (see below).
- A seminar: Part 1 set up (≤ 15 min), Part 2 three to five complete real
  examples with output, **Notice:**, **Ask the room:** and a library card,
  Part 3 one problem in pairs (LLMs expected), Part 4 show and discuss.
  `docs/seminar-page-recipe.md` rule 7, model `seminar_07.md`, the most
  recent page `seminar_08.md`.
- Python from Miniforge, conda-forge only (Snakemake from bioconda, below),
  one environment `analysis` made in Part 1; no venv, no pip.
- zsh on macOS and Git Bash on Windows, the same lines in both.
- Facts are checked against a public source; search
  `~/outreach_talks/research/facts.jsonl` first when it exists.
- Delivery is in one week; the deck is a draft until `pnpm week 9` on the
  day.
- **Work goes to `main` as it is built** (lecturer, 1 Dec 2026): each push
  deploys, so every push passes the gates; Lecture 9 stays a draft until
  release, while the seminar page, the labels and Lectures 10–12 are public
  on their first push.

## Approaches considered

1. **Rework Lecture 9 in place** (chosen by the lecturer, 1 Dec 2026). A
   hardware section opens the deck (~25 min), the fitting core is cut to
   ~65 min, a reproducibility section closes it (~25 min) and leads into
   the seminar. What is cut from fitting moves to For the Curious, so
   nothing is lost.
2. Three short separate decks for the week. Rejected: the landing page,
   the ☰ menu and `pnpm week` assume one deck per week; more machinery for
   no gain in the room.
3. Keep Lecture 9 whole and teach hardware and reproducibility in the
   seminar. Rejected: the 124-min deck already fills the lecture, and the
   seminar needs its 2 h for Snakemake.

## The lecture (Lecture 9), part by part

Times are targets for the builder; `timing:check` decides.

### Opening (~5 min)

Cover (title from `decks.json`), quote, motivation, then **the weather log
introduced in this deck** (lecturer, 1 Dec 2026: every example data set is
introduced in each lecture, for whoever missed the one before): the
station, hourly readings 2016–2025, the columns used, 87 552 measured hours
and the 120 marked `-999`, the ten yearly means; one or two slides before
the first number from it. The question of the
day stays "Is it getting warmer?" for the fit, framed as: how a computer
does the sums, how a fit answers the question, and how to make the answer
rebuildable.

### Part 1 · Hardware (~25 min)

Idea: a CPU runs a few long, different chains of steps fast; a GPU runs
the same step on very many numbers at once; an FPGA is circuitry wired for
one computation, with a fixed, very short delay; an ASIC is the same, fixed
for good. Which one pays depends on the work.

- From the weather log: a sum over 87 552 hours (the χ² of the fit later)
  is the same step on many independent numbers, the GPU's kind of work;
  the steps of gradient descent depend on each other, the CPU's kind. One
  runner block in plain Python can time a sum, as Lecture 15 did.
- Reuse Lecture 15's section "The GPU" (slides "Thousands of Small Cores",
  the CPU-against-GPU video, "When a GPU Pays Off") and its photo
  `gpu1.webp`, rewritten so no slide leans on Lecture 15 or 11.
- New: the FPGA, with a picture or diagram of what "wired for one
  computation" means (logic blocks and their connections), and where the
  time goes: nanoseconds per step, a fixed latency.
- The CERN case, with real numbers checked against public sources (the
  builder finds and cites them): the LHC's 40 MHz bunch crossings; the
  first trigger level of ATLAS and CMS in FPGAs, deciding within
  microseconds; LHCb's first software trigger on GPUs since 2022 (Allen,
  Run 3). One slide that puts the three chips on the path of one collision.
- A table that ends the part: the work, the chip that suits it, why.

### Part 2 · Fitting and parameter estimation (~65 min)

Keep the main path of today's deck, shortened. Today's sections and note
minutes: A Model Has Parameters 22.5, From Likelihood to χ² 21.5, The Best
Line in Closed Form 19, How Sure Is the Slope? 15.5, Walking Downhill 21.5,
A Curve: the Yearly Cycle 9.5, Residuals 23.5, Wrap-up 8 (note sums; the
timing model gives 124 min for the deck).

- **Keep:** the mean as the least-squares value (with the derivative taught
  once, with its nudge check); χ² from the Gaussian likelihood, short; two
  guessed lines and their χ²; the best line from the five sums (−0.56 °C
  per decade), its derivation shortened to the result and one worked push
  through; how sure is the slope (Δχ² = 1, ± 0.80, "ten years cannot show
  this trend"); residuals and pulls of the line; too few and too many
  parameters; "Reporting a Fit" and the answer to "Is it getting warmer?".
- **Move to For the Curious:** Walking Downhill (gradient descent, its 3D
  valley explainer included), the yearly cycle, the normal equations in
  full, what χ² should be / when χ² is not a test, the 3648-day trend.
- **Fitting slides made schematic too**: the kept slides are thinned to the
  word limit above; their explanations move into the lecture notes.
- **No variance or covariance algebra on the main path** (lecturer, after
  Lecture 8 on 1 Dec 2026: "I lost track at the end with variances /
  covariances and so on"): the ± of the slope comes from the χ² valley and
  Δχ² = 1, shown as a picture with its numbers; σₐ in closed form, the
  slope as r times the spreads, and the correlation of slope and intercept
  go to For the Curious. The same holds in the hardware and reproducibility
  parts.
- The explainer slides for every notion a figure shows first (error bar,
  residual, pull, the χ² valley) stay with their first figure.

### Part 3 · Reproducible analysis (~25 min)

Idea: an analysis is a chain of steps, each with its inputs, its outputs and
the command that makes them; written down, the chain rebuilds the result,
and a tool can rebuild only what changed.

- The fit of Part 2 as that chain, on the weather log: raw file → checked
  hours → yearly means → fitted line → figure and the number in the README.
  A diagram (Mermaid, house settings) of the steps and their files.
- One command rebuilds all of it; deleting the results and rebuilding gives
  the same numbers (from Lecture 12's sections "One Command" and "Delete and
  Rebuild", rewritten so they do not lean on Lecture 12).
- Rebuild only what changed: a step is out of date when an input is newer
  than its output. One plain-Python runner block that decides, for the
  chain's files, which steps must run (Lecture 12's For the Curious slide
  "Rebuild Only What Changed" and the parked `13_Reproducible_Workflows.md`
  are sources).
- The environment that goes with it: `environment.yml`, in one slide.
- The bridge to the seminar: the same chain written as rules (input,
  output, command). A static block showing the rule form is allowed on one
  slide as the last step; the tool itself is the seminar's.

### Close

Wrap-up, Recap (the three parts), For the Curious (the moved fitting
slides first, then the existing ones), Check Yourself (quizzes covering the
three parts; answers on the lecture page), the generated Glossary.

## The seminar (Seminar 9 · Snakemake)

**Today's question:** "Is Vilnius getting warmer, rebuilt from scratch with
one command?" (the builder may refine the wording).

- **Part 1, set up (≤ 15 min):** a new empty folder; the `analysis`
  environment with Snakemake added (or made fresh with pandas, Matplotlib
  and Snakemake; the builder settles which after testing the install).
- **Part 2, showcase:** three to five complete examples the lecturer runs
  from the page, on the open Vilnius daily record of GHCN-Daily (NOAA NCEI,
  as in Seminar 8: address, licence and citation named):
  1. one rule that downloads the station file;
  2. a second rule that makes the yearly means from it; the graph of the
     two (`--dag` drawn, or the page's Mermaid diagram if Graphviz is not
     available);
  3. the fit as a third rule, its result a small text file with the slope
     and its ±; the figure as a fourth;
  4. change one input or parameter (for example the first year of the fit)
     and see that only the steps after it run again; `-n` (dry run) first.
  Each with its real output, **Notice:**, **Ask the room:**, then a library
  card of the Snakemake parts used (`rule`, `input`, `output`, `params`,
  `script` or `run`, wildcards if used, `-n`, `-c 1`, `--forceall`).
- **Part 3, the problem (pairs, LLMs expected):** one real question that is
  answered by extending the workflow, for example a second station or a
  second season run through the same rules with a wildcard, and the slopes
  compared with their ±. Predict, Solve, Check the machine's work, Hand in;
  folded hints and solution.
- **Part 4, show and discuss.**
- `<!-- ~120 min -->` under the header.

### The install and the Windows risk

Snakemake is not on conda-forge; bioconda carries `snakemake-minimal`
(9.27.2 on 1 Dec 2026, a `noarch` package, so it installs on Windows too).
**The seminar installs it from bioconda** (lecturer, 1 Dec 2026):
`conda install -c conda-forge -c bioconda snakemake-minimal` into
`analysis`, the one exception to conda-forge only, named on the page with
its reason. Snakemake's documentation has long called a full installation
on Windows unsupported and the shell commands of its rules Unix-specific.
The builder must, before the page is written:

- check the install of `snakemake-minimal` from bioconda in a fresh
  environment here, and that its dependencies resolve from conda-forge for
  `win-64` and `osx-arm64` (a dry run of the solver for those platforms);
- prefer rules with `script:` (a Python file) or `run:` over `shell:`, so no
  rule depends on the shell;
- run the whole page on Linux here, and record what could not be tested on
  Windows and macOS in the delivery log as an open point for the lecturer
  (who can try it on a Windows laptop before 8 December).

If Snakemake turns out not to run on Windows, the fallback the builder
proposes back to the lecturer, rather than choosing alone, is the same
seminar with the students on WSL2.

## The rest of the site

- `decks.json`: Lecture 9's title becomes "Hardware, Fitting,
  Reproducibility" (as on the Lecture 1 schedule; the slug may stay
  `09-parameter-estimation-and-fitting` to avoid broken references, the
  builder's call).
- **Everything not taught this semester goes to an unpublished space**
  (lecturer, 1 Dec 2026: "have the rest of the material in some
  'unpublished' space, we might use it for Business school or smth. Or next
  year"; this replaces the answer of the same afternoon that put Lectures
  10–12 live): Lectures 10, 11, 12, 14, 15 and 16 move whole to
  `lectures/content/parked/decks/` (where the NumPy, pandas and
  reproducible-workflows decks already are), their `decks.json` entries
  are removed (kept, with their `seminar`/`split` fields, in a short
  `parked/decks/README.md` so a deck can come back by pasting its entry),
  and their seminar pages (10, 11, 12, 14, 15, 16), lecture pages and
  glossary files move to `lectures/workbook/parked/` (outside `docs/`, so
  MkDocs neither builds nor links them), with their `mkdocs.yml` nav lines
  removed. Not built, gated, deployed or listed anywhere on the site; the
  landing page and ☰ menu list Lectures 1–9 only. Figures and videos they
  use stay where they are (shared). The pieces Lecture 9 reuses from
  Lectures 12 and 15 are copied, not moved. Block E disappears from the
  landing page with its decks.
- The Lecture 1 schedule note names no extra material (done 1 Dec 2026).
- `scripts/week.mjs` and `scripts/release.mjs`: weeks 10 and 11 (15 and 22
  December) are project presentations: with Lectures 10–16 parked there is
  nothing to release; "This week" names the presentations. Both scripts
  must cope with a manifest that ends at Lecture 9.
- Any page that lists the lectures or seminars (workbook home, overview,
  setup, the landing's block list, README.md, CLAUDE.md, `docs/authoring.md`)
  stops naming the parked ones.
- Workbook: `lectures/lecture_9.md` rewritten (plan by slide numbers,
  check-yourself answers), `seminars/seminar_09.md` replaced,
  `seminars/overview.md` and any page that lists the weeks updated,
  `mkdocs.yml` nav titles, `lectures/content/glossary/09.md` (new terms:
  GPU, FPGA, trigger, latency, rule, workflow, dependency graph; 8–25 rows).
- The weeks 8–12 spec (`2026-11-09-…`) gets a line pointing to this one for
  week 9; `docs/authoring.md` and CLAUDE.md's lecture list say Lectures
  10–16 are parked since 1 December 2026.
- The NumPy seminar page (today's `seminar_09.md`) moves to
  `lectures/workbook/parked/` too, not deleted.
- Delivery log: an entry for this rework.

## Gates

- `pnpm qa --only 09-parameter-estimation-and-fitting` (or the new slug):
  zero overflow, fidelity.
- `pnpm timing:check`: Lecture 9 in band, Seminar 9 declares ~120 min.
- `pnpm qa:runners --only <slug>`: every runner block runs.
- `mkdocs build --strict` (CI).
- Every number on a hardware slide carries its source in the note or a
  caption; every number on a fitting slide is recomputed from
  `weather.csv` (the deck's existing figure scripts print them).
- Seminar 9 run end to end on Linux from an empty folder, with the outputs
  on the page matching what was printed.

## Left to the builder

- Exact slide count and titles (with the `writing-lecture-slides` test),
  which Lecture 15 and Lecture 12 slides are reused as they are.
- The hardware figures (SVG, house look) and which photo, if any, of an
  FPGA board or a trigger crate (licence named, ≥ 2× its displayed size).
- Which station or season the seminar's problem uses, and the exact rules.
- Whether the slug changes.
