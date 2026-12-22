# Course 2027: how one week is built

Date: 21 December 2026. The shared instructions for the agent that builds
one week of the 2027 edition (deck, glossary source, lecture page, seminar
page). The week's own brief (`2027-briefs/PNN-…md`) says what; this file
says how, and where the files go.

## Read first

1. `CLAUDE.md` of the repository, then `docs/style-guide.md` (all of it).
2. `docs/superpowers/specs/2026-12-17-course-2027-build-design.md`:
   sections 3 (connections), 4 (notation), 5 (mathematics), 6 (uniform
   deck elements), and the week's rows of sections 2, 7 and 9.
3. `docs/superpowers/specs/2026-12-21-course-2027-kit-contract.md`: the
   slide forms (`DataCard`, `QuickCheck`, `MachineCheck`), corner tags,
   the cover's `aims`, the manifest entry, where data and figures go.
4. The week's brief, all of it. It is the specification, slide by slide.
5. The reference deck `lectures/content/slides/09_Fitting_by_Gradient_Descent.md`
   and its page `lectures/workbook/docs/lectures/lecture_9.md`: the form
   every 2027 deck and lecture page follows.
6. The skill `.claude/skills/writing-lecture-slides/SKILL.md`; the recipes
   `docs/seminar-page-recipe.md`, `docs/python-runner-recipe.md`.

## Files of a week NN

| What | Path |
|--|--|
| Deck | `lectures/content/slides/NN_<Title_With_Underscores>.md` (the brief names it) |
| Manifest entry | `lectures/content/decks.json`, form of the contract section 6, `"draft": true, "allOnly": true, "style": 2027, "timing": "notes", "edition": 2027` (+ `"split"` where the brief says) |
| Glossary source | `lectures/content/glossary/2027/NN.md`, `\| Term \| Meaning \| First on \|`, Meaning left empty (filled from `terms.json`), First on = the exact `# ` title |
| Lecture page | `lectures/workbook/docs/lectures/lecture_N.md` (N without a leading zero), rewritten in place (the 2026 page stays on `main` and in the history); add or rename its nav line in `lectures/workbook/mkdocs.yml` |
| Seminar page | `lectures/workbook/docs/seminars/seminar_NN.md`, rewritten or new, `<!-- ~120 min -->` (or the split's minutes) |
| Data | `lectures/content/data2027/pNN*.json` from `figures/src/data2027/pNN_*.py` (already committed; fix the script if a source changed, rerun with `~/micromamba/envs/figures/bin/python -I`) |
| Static figures | not yours: list each `viz_pNN_<name>.svg` the deck uses, with what it shows and its numbers, in your report; reference them as `/figures/viz_pNN_<name>.svg` |
| Demo components | not yours: use the names and props of the brief's demo section; list every component and prop you used in your report |

## Week numbers and ids since Algorithms moved to week 12

Moved on 22 December 2026 (decisions log; `scripts/move-week-2027.py`). Weeks 1 to 5, 13 and 14
stay. Slide files, slugs, workbook pages, the glossary sources, `decks.json`, and the
weeks in `notation.json` and `terms.json` carry the week of now. The ids of the build,
which no reader sees, keep the number of the week before, and so do the comments of
components and scripts ("week 8" in `MissSquares2027.vue` is Describing Data), the
briefs, the research notes and the review. New images of a seminar page go into
the folder of the table's row. A row without one has none yet and takes a new name:
`img/s08/`, `img/s09/` and `img/s10/` belong to pages of 2026.

| Week now | Lecture | Week before; name of its brief | Ids that keep the old number |
|--|--|--|--|
| 6 | Data Visualisation | 7; P7 | `data2027/p7*.json`, `deck="p7"`, `viz_p07_*.svg`, `p07_figures.py`, `img/s07/` |
| 7 | Describing Data and Probability | 8; P8 | `data2027/p8*.json`, `deck="p8"`, `viz_p08_*.svg`, `p08_figures.py` |
| 8 | Uncertainty of a Measurement | 9; P9 | `data2027/p9*.json`, `deck="p9"`, `viz_p09_*.svg`, `p09_figures.py` |
| 9 | Fitting by Gradient Descent | 10; P10 | `data2027/p10*.json`, `deck="p10"`, `viz_p10_*.svg`, `p10_figures.py`, `img/s10_scipy/` |
| 10 | A Signal on a Background | 11; P11 | `data2027/p11*.json`, `deck="p11"`, `viz_p11_*.svg`, `p11_figures.py`, `img/s11/` |
| 11 | Reproducible Workflows and Tests | 12; P12 | `data2027/p12*.json`, `deck="p12"`, `viz_p12_*.svg`, `p12_figures.py`, `img/s12/` |
| 12 | Algorithms and Data Structures | 6; P6 | `data2027/p6*.json`, `deck="p6"`, `viz_p06_*.svg`, `p06_figures.py` |

## Slide form (as the reference deck)

- Every slide `hideInToc: true`; the cover `layout: cover` with `title`
  and `aims`; slide 2 `layout: quote`; the data set slide uses
  `<DataCard id="…" deck="pNN" />`.
- Sections `layout: section`, `# <Words> **KeyWord**`, one line.
- Cards `card card-primary` + one padding class; no `card-glass`, no other
  colour, no emoji in titles or headings (except the three system labels).
- Captions one `note-text` line; numbers as style guide section 5 (U+2212,
  a thin space U+2009 between digit groups from five digits, `14 926`
  never `14 926`; no space before %, ± with spaces). The gate fails a
  plain space between groups.
- Every formula through `<FormulaSteps steps="…">`, one new symbol per
  click; static KaTeX only restates.
- Demo slides `class: demo` (figure with `class="fig-fill mt-sm"`), the room
  `class: room`, live `class: live`, CERN `class: cern`; `<QuickCheck>` with
  `#task` and `#answer` slots; `<MachineCheck>` two slides.
- Every main-path slide has a note: `**Say:**`, `**Do:**`, `**Ask:**`,
  `**If asked:**`, `**Live:**` as they apply, then `(~N min)`.
- ≤ 25 words of prose a slide (tables and headings do not count);
  explanations go into the lecture page's "Lecture notes".
- No library call on a slide; Python only on the machine-check slides; no
  question-first slide; no slogan; no other lecture named in visible text;
  every deck introduces its own data set.

## Machine check

The brief gives the prompt as a student types it. Run it for real: spawn
three subagents (two of one model, the third of a smaller one), each given ONLY the student's
prompt and the data file at a path under `/tmp/mcNN/`, told to answer as a
helpful chat assistant that may run Python, with scripts under
`/tmp/mcNN/runK/`. Put what they really answered on the slide (tool:
"Claude, told to answer as a chat assistant that runs Python; file given; three new sessions",
date) and all three answers in full on the lecture page. Name no model.
Begin each machine-check prompt with: "Use only file reading and
Python/shell commands. Do not use session, remote, web, messaging or
agent tools." (Runs in weeks 1 and 3 tried to send messages.)
If the brief's expected failure does not happen, the slide shows what did
happen, and the check still applies.

## Gates (in your worktree)

- `pnpm install` once; `export PATH=~/micromamba/envs/outreach_talks/bin:$PATH`.
- `node scripts/check-style.mjs --only <slug>` passes (the 2027 rules of
  `ff2027-reg` arrive at merge; pass the current ones).
- `node scripts/timing-report.mjs`: the deck's row in its band (the brief's
  minutes; a deck 105–145, aim 110–118).
- `~/micromamba/envs/workbook/bin/mkdocs build --strict -d /tmp/wb-NN`
  from `lectures/workbook`, without `-q`; links to 2027 pages not yet
  written may warn: list them.
- A full build needs the kit and the week's components; until they exist
  the deck cannot be rendered. Do not build stubs of components.
- Seminar code: run every block (micromamba env `seminars`, or `figures`
  where a library is missing; say which), real output under each.

## Rules

- Work only in your worktree and branch. Commit as you go; push your
  branch. Never touch `main`; no deploy.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
  and name no AI model; no model name in any file. The repository is
  public: no private data.
- Heavy renders inside `render-slot <cmd>`.
- Do not stop to ask. Where the brief leaves a decision to Home or the
  owner, take the brief's (or its critics') recommendation, and list it.

## Final report

Branch and last commit; slide count and minutes; every component used
(name, props, slide); every static figure needed (name, content,
numbers); the machine-check runs in one line each; numbers that differ
from the brief; decisions taken; open questions; gate results.
