# CLAUDE.md

Guidance for Claude Code in this repository. The rules are short here; their full wording, reasons, dates and the lecturer's words are in `docs/authoring.md` (same headings), which still holds.

## Project Overview

University course "Best Research and Data Analysis Practices from CERN": Slidev lecture decks plus an MkDocs student workbook (a seminar page per week), on four aims: 🔧 tool-agnosticism, ♻️ reproducibility, ⚙️ automation, 📁 efficient work with data & files. The site is a landing page (`dist/index.html`) and one independently built deck per lecture at `dist/<slug>/`; the manifest `lectures/content/decks.json` defines the decks, their order and blocks. This tree builds the 2027 edition (14 decks, blocks A–D); the 2026 edition is a frozen archive (Deployment).

The repository holds the course's content. The tools are packages of [presentation_tools](https://github.com/MindaugasSarpis/presentation_tools), pinned in `package.json`; how they work is in their READMEs, not here:

- `node_modules/presentation-course/README.md` ("A course of decks"): builds, gates, site, and the settings in `course.yml`; `pnpm exec course help` lists the commands.
- `node_modules/presentation-style/README.md`: theme, layouts, fonts, looks, figure style.
- `node_modules/slidev-addon-course/README.md`: slide components, the demo kit, runner and Mermaid set-up.

A change of a tool is made in presentation_tools and comes here with a new pin. `scripts/` keeps only what is this course's own (videos, the Python that `pnpm figures` takes, the LHCb figures, `/ff2026/`).

## Commands

From the repository root:

```bash
pnpm install                  # pnpm pinned in package.json (`packageManager`); settings in pnpm-workspace.yaml
pnpm dev 05-git               # dev-serve ONE deck (slug, a part of it, or the number); `pnpm dev` lists the decks
pnpm check --changed          # the gates on the slides your edit touches (seconds); --changed <ref>; --plan only lists them
pnpm check --slides 07:20-25  # the same gates on these slides
pnpm review 07-describing     # one deck: build, overflow gate, screenshots, contact sheets, timing line
pnpm review 07-describing --since prev   # + what changed since the run before (or a folder, or a git ref); --from N --to M
pnpm qa                       # every deck and every gate, before a merge; --only <slug>, --changed-since origin/main (CI: the last green main)
pnpm qa:shots                 # same + .qa-shots/<slug>/slide-NNN.png
pnpm qa:demos --only <slug>   # press every control of every demo
pnpm qa:runners --only <slug> # press ▶ on every runner block (needs the Pyodide CDN; not in CI)
pnpm timing | timing:check    # estimated minutes per deck + seminar vs the 2h slot | exit 1 outside the band
pnpm style                    # the slide-convention gate alone (docs/style-guide.md)
pnpm look preview --look a,b  # a few slides in two looks, side by side, in .qa-look/; `pnpm look check`: no colour typed by hand
pnpm preview 2027             # the 2027 edition on this machine, no deploy: http://localhost:4827/ (--build = build again)
pnpm site:build               # the site as deployed (both editions, /ff2026/) and its checks; pnpm site:check <dir|url>
pnpm figures --only <family>  # regenerate scripted figures, in the micromamba env `figures`; figures:lhcb = the LHCb D0 PNGs
pnpm videos:fetch <url> --name <Name> --used-in LNN    # then videos:encode, videos:publish; videos:encode-hq
pnpm exec course slides workbook-check        # the workbook with mkdocs --strict; writes its course.css and steps.js
cd lectures/workbook && mkdocs serve          # the workbook (mkdocs-material, e.g. the micromamba env `workbook`)
```

A bare number (`pnpm dev 5`) finds the 2027 deck of that number; a 2026 deck is named by its slug.

The gates are the test: **`pnpm qa`** (overflow, fidelity, style, look, fonts, list page) and **`pnpm timing:check`**: a deck estimates 105–145 min, a seminar page declares `<!-- ~120 min -->` under its header; slightly over beats under, and a 2027 deck over its band fails too. A hands-on week moves time to its seminar with `"split": {"lecture": 105, "seminar": 135}` on its deck (the band scales, 92–127 for 105; the seminar declares at least its minutes). Model: `docs/superpowers/specs/2026-07-06-course-timing-rebalance-design.md`. A schematic deck (rule 17) is timed by its notes: `"timing": "notes"` on its `decks.json` entry makes each slide cost its note's `(~N min)` (since 1 Dec 2026, Lecture 9; the word count misses talk the slides no longer carry). Full comments: `docs/authoring.md#commands`.

### Build pipeline

- `decks.json`: `decks[]` of `{slug, title, block, srcs[], …}`, array order = delivery order; the keys are listed in the presentation-course README. `course.yml` `slides.editions` builds, gates and times only the decks with `"edition": 2027`; the 2026 decks stay listed (`dev` and the glossary see them). `seminar`: the workbook page the ☰ menu links (`null` none; naming a missing page fails the build).
- `lectures/content/deck.<slug>.md` is generated before each build: gitignored, **never hand-edited, the only place for deck-level config**. A key for every deck goes into `course.yml`, a deck's own into the file its `head` names.
- Glossary: `lectures/content/glossary/2027/NN.md`, one hand-edited table `| Term | Meaning | First on |` (8–25 rows; First on = the `# ` title of the slide that explains the term; meanings come from `terms.json`). Every build appends the deck's Glossary and Symbols slides after the quizzes (0 min) and writes the workbook's `glossary.md` and `symbols.md`; alone: `pnpm glossary`. A First-on matching no slide is a warning, so re-run it after renaming a title.
- **Colours**: one look file. `course.yml` `slides.look` names it (`blue-a`, which extends `course-2027` of presentation-style); the course's own go into `lectures/content/looks/<name>.json`. Slides, demos, figures, list page and workbook follow it: never type a colour. Exceptions, with the reason: `config/look-allow.json` (README of presentation-course, "Looks").
- `config/`: what the gates read, `fidelity-allow.json`, `look-allow.json`, and the lists and checksums of the frozen parts of the site.
- `figures/src/`: one module per family (the list: `families.json`), deterministic, SVGs committed to `lectures/content/public/figures/viz_*.svg`, no Python at build time. **Regenerate only with the canonical env**: `pnpm figures --only <family>` takes `~/micromamba/envs/figures/bin/python` (made 9 Nov 2026) and stops when it is missing; `--python <path>` or `$PYTHON` names another. A family's first regeneration rewrites all its pre-9-Nov SVGs: commit them, or `git checkout` the ones you did not mean to change.
- `lectures/workbook/docs/stylesheets/course.css` and `docs/javascripts/steps.js` are written by the build and ignored by git.
- The student projects of autumn 2026, `/ff2026/`, are a frozen release asset since the tools moved out; the source and how it was built: `ff2026/README.md`.
- Landing, families, measurements: `docs/authoring.md#build-pipeline`.

### Visual QA

- Check the **rendered** deck: `slidev build` misses overflow (clipped silently).
- **Figures fill the rest of the slide**: frontmatter `class: fill`, the figure block `fig-fill`, no inline `max-height`. After a layout change: `pnpm build --flat-base --out .qa-dist --only <slug> && pnpm exec course figures measure --only <slug>` in one command (any QA build empties `.qa-dist`), then regenerate. One plot beside its caption (`grid-side`, ~3:2); several panels under it, full width.
- Read screenshots in batches (contact sheets; `--since` for the changed ones; subagents), never all at once.
- **Hard requirements:** (1) zero slide overflow; (2) videos full-screen (`object-fit: cover`, no letterbox line); (3) one type scale: sizes follow the markdown level, no one-off `font-size`; (4) build through the generated `deck.<slug>.md`, never a bare `slides/NN_*.md`. (5) **Fidelity: every figure vector and crisp** (lecturer, 9 Nov 2026, for all slides): no `rasterized=True`, no `imshow`, no GIF/PNG/canvas plots; animation and 3D as SVG components; `grep -c '<image' viz_*.svg` = 0; only photos are bitmaps, at ≥ 2× their displayed size.

Checkers, video chain: `docs/authoring.md#visual-qa`.

## Architecture

### Lectures

- `lectures/content/slides/NN_Title.md`, the prefix = delivery order. 2027: 01 Information and Data, 02 Inside a Computer, 03 The Command Line, 04 Python and Environments, 05 Git and GitHub, 06 Data Visualisation, 07 Describing Data and Probability, 08 Uncertainty of a Measurement, 09 Fitting by Gradient Descent, 10 A Signal on a Background, 11 Reproducible Workflows and Tests, 12 Algorithms and Data Structures, 13 From a Laptop to the Grid, 14 Machine Learning.
- The sources of the 2026 decks are in the same folder and are not built: 01 Orientation, 02 Introduction to Data, 03 How Computers Work, 04 Command Line & Files, 05 Python Foundations, 06 Git, 07 Data Visualisation, 08 Data Quality and Uncertainty, 09 Hardware, Fitting, Reproducibility (the last lecture of autumn 2026, 8 Dec; 15 and 22 Dec are project presentations). **Since 1 Dec 2026 its Lectures 10–12 and 14–16 are parked** (since 8 Dec back in `slides/` as `allOnly` drafts, shown on that edition's all-decks page `<site>/all/` only), their old home `lectures/content/parked/decks/` (their `decks.json` entries in its README, their workbook pages in `lectures/workbook/parked/`; lecturer: "we might use it for Business school or smth. Or next year"), beside the NumPy, Pandas and reproducible-workflows decks; single slides in `lectures/content/parked/NN_cut_slides.md`. Spec: `docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md`.
- **Since 9 Nov 2026 a lecture teaches the idea, a seminar the tools** (spec `docs/superpowers/specs/2026-11-09-weeks-8-12-ideas-and-tools-design.md`): a lecture is a textbook chapter, **each mathematical expression followed by a real number or list from the weather log pushed through it**, plain Python, **no library calls on a slide** (2027 decks: Python only on the machine-check slides, `docs/style-guide.md` section 10); a seminar brings the real library, **one per week**, in complete examples, then a problem (below). **Anything a figure shows for the first time** (an error bar, a fit, a residual, a log axis, a density, a box plot's whiskers, …) **gets its explainer slide where it first appears** (lecturer, 10 Nov 2026: "where we introduce error bars and things some people see it for the first time. Need an explainer slide of what they are"). Weeks 1–7: `2026-10-04-course-rework-first-principles-design.md` + `2026-11-05-visualisation-before-numpy-design.md`. Read the specs and the deck's `docs/delivery-log.md` entries before reworking it.
- **A deck is self-contained**: every step on its slide with its output; no visible text leans on another lecture ("the temperatures of Lecture 5": lecturer, 9 Nov 2026; say what it is, or point to a slide of the same deck); nothing sends the room to the workbook or a file (exceptions: planned `**Live:**` moments, L04's zip link). Live showing is the seminar's job. **Every deck introduces its example data set itself** (lecturer, 1 Dec 2026: "we want every example dataset to be self contained and be introduced in each lecture separately (just in case someone didn't attend a lecture)"): what it is, where it comes from, its columns and size, on a slide before its first number.

Details: `docs/authoring.md#lectures`.

### Seminars

- `lectures/workbook/docs/seminars/seminar_NN.md` (+ `overview.md`), numbered as its lecture (Seminar 1 = Lecture 02; no Seminar 2), taught live from the page alone: `docs/seminar-page-recipe.md`, model: the visualisation seminar, `seminar_06.md` (`seminar_07.md` in autumn 2026).
- **All in class**: no homework, installs included (Seminar 4). **Python from Miniforge**, conda-forge only (one exception: Snakemake from bioconda in Seminar 9, the channel recorded with `conda config --env --append channels bioconda` so `environment.yml` names it); an environment is conda's `environment.yml` (`conda env export --from-history`): no python.org, venv or `requirements.txt`.
- **One project, the weather station** (`weather-project`, `data/raw/weather.csv`, mean 7.16 °C), for lectures and seminars. A student's semester project is their own: never frame a course example as it.
- **A seminar is a showcase, then a problem** (lecturer, 10 Nov 2026, evening, after Seminar 7: "I ran out of steam a bit and also forgot how to manage axes in matplotlib … a bit of a showcase with real examples, libraries and so on and then hand over to the students a problem they try to solve … They will all use claude and other LLMs so should be not just plain programming but more focus on ideas, intuition"; spec `docs/superpowers/specs/2026-11-10-seminars-showcase-then-problem-design.md`): Part 1 set up (≤ 15 min); Part 2 three to five complete, real examples on open data that the lecturer runs from the page, each with its real output, **Notice:**, **Ask the room:**, then a library card of the calls used; Part 3 one real question in pairs, LLMs expected: Predict, Solve, Check the machine's work, Hand in, folded hints and solution; Part 4 show and discuss. Recipe rule 7.
- **Self-contained, nothing handed out** (lecturer, 10 Nov 2026: "without downloading files … Already having data makes it look very complicated"): a new, empty folder made in class; data typed from the page or fetched by the code from an openly available data set at its public address (source and licence named); **no handed-out zip, project, module or script**, nothing added to the course's resources. Installs and the session's conda environment stay (weeks 8–12: one environment, `analysis`, made in Part 1 of each page). Seminars still built around `weather-sNN.zip` are reworked before they are taught; the zips are not uploaded. Nothing from an earlier session, no `git pull`, no pushes outside the Git seminars; never rewrite `weather-project`'s history once a room has cloned it.
- No "made up" or "generated for the course" labels on slides, pages or handed-out READMEs.

Details: `docs/authoring.md#seminars`.

### Theme, workbook, misc

- The theme (presentation-style) and the landing share one design system: colours only in the look file; `--dim` for labels and captions only, body text `--fg`; the heading scale only in the theme. A component shared by decks comes from slidev-addon-course (a demo imports the kit as `slidev-addon-course/demo/fmt.js`); `lectures/content/components/` holds the lectures' own. Details: `docs/authoring.md#theme-and-assets`.
- Lecture pages `lectures/workbook/docs/lectures/lecture_N.md` give the plan by slide numbers (no clock): **recount them whenever the deck gains or loses a slide**. CI runs `mkdocs build --strict`.
- Grade CSVs in `misc/exams/` are student data: **never commit them**. `docs/delivery-log.md`: append the lecturer's notes after each lecture; no student names (the repository is public).
- Recipes: `docs/seminar-page-recipe.md`, `docs/python-runner-recipe.md`, `docs/svg-figure-recipe.md`. A handed-out data file is committed with the script that makes it. Details: `docs/authoring.md#miscellaneous`.

## Slide Authoring Conventions

Dates, quotes and which decks are done: `docs/authoring.md#slide-authoring-conventions`.

1. **Cover**: only `layout: cover` + `title` (= `decks.json`), plus a runner deck's `python:` block. No `theme`, `colorSchema`, `background`, `addons`, `drawings`, `mermaid`, `transition` in lecture files.
2. **Cover** → **Quote** (motivational) → **Motivation** (bullet list).
3. **Sections**: `layout: section` + `hideInToc: true` + `# Section **KeyWord**`.
4. **Cards**: `<div class="card card-primary pad-tight">`, then `## 📊 **Title**` and the content on their own lines.
5. **Card colours**: `card-primary`, `card-secondary`, `card-accent`, `card-info`, `card-success`, `card-warning`.
6. **Padding**: `pad-tight` (default), `pad-compact` (dense), `pad-snug`, `pad-balanced`.
7. **Grids**: `grid-2`, `grid-3` with `gap-md mt-md`.
8. **Emoji outside the bold**: `## 📊 **Title**`.
9. **Separators**: `---`, optional YAML frontmatter between.
10. **Quizzes close the deck**: `<MCQ>` after the Recap, under a `layout: section` slide titled exactly `# Check **Yourself**`; answers on the workbook page. **Internals last**: `# For the **Curious**` (same form) between the Recap and the quizzes. Both count 0 min: the main path fills the band. The generated Glossary follows the quizzes.
11. **Derive, do not assert**: a worked example with real, computed numbers, connected to the slide before.
12. **zsh on macOS, Git Bash on Windows**: one `## 💻 **zsh · Git Bash**` card, 🍎/🪟 cards only for a real difference; tools both have (no `grep -P`, `find -printf`, `hexdump`, `tree`, `jq`, `make`, `rsync`, `man`, `sed -i`, `stat`); `python`, never `python3`.
13. **Speaker notes**: `**Live:**` (+ `class: live`), `**Do:**` (never a file beside the deck), `**Say:**`, `**Ask:**`, `**If asked:**`, a line or two each when they apply, then `(~N min)`. One step per slide, ≲40 words of prose.
14. **Python snippets are runner blocks** ```` ```py {monaco-run} {autorun:false} ````: results `print`ed, value in a comment; lines fit the editor (~44 chars in a `grid-2` card, ~100 full); ≲10 lines; never restyled. Static fences for terminal sessions and code a browser cannot run. Recipe `docs/python-runner-recipe.md`; check `pnpm qa:runners`.
15. **Every line carries information**: a title says what the slide does or answers; no slogans, number play, repeated card headings or narration; section slides stay, as pauses. Use the skill `writing-lecture-slides`.
16. **No walls of code or output**: over ~5 lines, cut to what matters (`...`) or build it up with magic-move, one command per click.
17. **Laconic slides** (9 Nov 2026): no paragraphs; a caption is one or two short lines, or two or three fragments with their numbers; reasons go into the note; every important number stays on the slide. **Schematic, with the words in lecture notes** (1 Dec 2026, after the semester: wordy slides, the end of each lecture hardest, slides skipped rather than read out): a slide is a diagram, figure, table, formula with numbers or code with output, prose ≤ ~25 words; the explanation goes into a "Lecture notes" section of the workbook's lecture page; `pnpm exec course slides words <slug> --max 25` checks it (from week 9).

## Slidev Gotchas

- **Runner blocks**: the fence language must be one that slidev-addon-course registers (`setup/shiki.ts` there, `py` and `python` included); `plt.show()` draws into the 11rem output box, so a plotting fence stays ≲10 lines.
- No class starting `sm-`, `md-`, `lg-`, `xl-` (UnoCSS reads a breakpoint and collapses it).
- CI fonts set slides 15–20 px taller than macOS: leave ~25 px at the bottom; a quiz question ≤ 3 lines.
- Tables in cards overflow: add `table-compact` (its last column wraps).
- A magic-move block is stepped through by the overflow gate; a press still deserves a look, since the code may change its size once.
- One-line HTML is not parsed as markdown: `<em>`/`<strong>`/`<code>`, or blank lines around the text; `<MCQ question=…>` takes `code` spans only.
- `$$` inside HTML: a blank line after the tag, no empty line inside the math.
- Mermaid: the look of every diagram is global (slidev-addon-course); no `%%{init}%%` colour blocks.
- Git conflict markers in a fence crash the build: use a raw `<pre class="slidev-code"><code>&lt;…` block (L06 "A Merge Conflict").

Details: `docs/authoring.md#slidev-gotchas`. Slidev's own docs: the skill `.agents/skills/slidev/`.

## Deployment

- **Two editions since 23 Dec 2026** (`docs/site-editions.md`): 2026 (`/2026/` its front page, its decks at the root, `/all/`, `/workbook/`, `/ataskaita/`) is the release asset `edition-2026.tar.gz`, never rebuilt from the tree; `/ff2026/` is the asset `ff2026.tar.gz`; 2027 is built under `/2027/` (all 14 decks live, `/2027/workbook/`). **`/` is the 2027 list since 23 Dec 2026** (`front` and `showPrevious` in `decks.json`). What is frozen, and its checksums: `course.yml` `site.frozen`. The deploy build is `course site build` (`pnpm site:build`), its checks `course site check`: every 2026 address with its title and anchors, the frozen files' bytes, nothing new outside `/2027/` and `/ff2026/`, ≤ 0.9 GB unpacked. After a deploy: `pnpm site:check <site-url>`.
- `.github/workflows/qa.yml` calls the reusable workflow `course-site.yml` of presentation_tools at a pinned commit: change that pin together with the packages' in `package.json`. Every push to `main` (and PRs) runs both gates; on `main`, a green run builds and deploys to GitHub Pages (~8 min); a red one deploys nothing. `git push origin main` is the deploy; `gh workflow run qa.yml --ref main` redeploys. Unfinished edits to a deck go on a PR branch. `ff2026`, `bs2026` are frozen.
- **Every 2027 deck is gated and deployed, whatever its `draft` says**: while one on `main` fails a gate, ship a finished deck from a worktree: `git worktree add <dir> -b deploy-x origin/main`, copy its files, commit, `git push origin deploy-x:main`, then rebase `main` on it.

## Releasing lectures during the semester

2027: every lecture is live under `/2027/` from the start, so there is no release step: an edit is live after its push and a green run. In 2026 the lectures were released week by week (`docs/authoring.md`, same heading).

## Adding / removing a lecture

Add: `lectures/content/slides/NN_Title.md`, its `decks.json` entry (with `"edition": 2027, "style": 2027`), its glossary table, `seminar_NN.md` with `<!-- ~120 min -->`, the workbook page + `mkdocs.yml` nav line; author with `pnpm dev <slug>` / `pnpm check --changed`, gate with `pnpm qa --only <slug>` + `pnpm timing:check`. Remove: the entry, the file (or park it), its seminar page and nav line. Walkthrough: README.md.
