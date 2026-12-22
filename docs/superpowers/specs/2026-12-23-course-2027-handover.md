# Course 2027: hand-over

23 December 2026. Branch `ff2027`, built and checked at 9fa3dcb (after it
only this file and the decisions log), pushed. Not on `main`,
not deployed. Worktree: `.claude/worktrees/ff2027`.

## State

- 14 lectures, 14 seminars and the workbook pages are written. Decks:
  `lectures/content/slides/NN_*.md`; the 2027 ones have `"edition": 2027` in
  `lectures/content/decks.json` (all `draft` and `allOnly`).
- Gates on this commit: style, style tests, timing, mkdocs strict,
  `qa:shots` for all 31 decks with the ff2026 pages, `check-demos` for the 14
  (1040 states on 117 demo slides): all pass.
- To look at it on this machine: `node scripts/preview.mjs 2027`, then
  <http://localhost:4827/>, from the Windows browser too. Section "Commands".

## Open: for the owner

| What | Where | Next step |
|--|--|--|
| When and how the 2027 site goes live | `2026-12-22-course-2027-site-switch-plan.md`, section 7 | the owner answers its four questions; then its steps 1 to 4 are built |
| One main moment per lecture on real data, whole-slide figures, larger type, tried on one lecture first | not started | the owner chooses the lecture (10, A Signal on a Background, is recommended; 2, Inside a Computer, is the other candidate); build it alone and show it before the rest |
| Fitting 132 min, Inside a Computer 126, above the aim of 118, inside the band 105–145 | `09_…`, `02_…` | nothing is cut unless the owner says so |

## Open: work

| What | Where | Next step |
|--|--|--|
| The machine checks were run with Claude started from a coding tool, not with a chat product | `lectures/workbook/docs/checks.md`, "How the runs were made" | before teaching, a person asks each prompt in the chat tools the students use, writes down tool and date, and replaces the slide's numbers. In Lecture 14 slides 29, 30, 53, 54, 55, 74, `lecture_14.md` and `checks.md` follow from the five runs of slide 29 |
| No seminar was run with people | `seminars/seminar_NN.md` | one full trial; Seminar 11 step 3 timed with a pair first |
| Outputs on macOS and Windows; Lecture 13's timings on the lecture laptop | seminar pages; `13_…` | run on those machines, correct the printed output |
| Projector and the fonts of the CI machine | all decks | a push to a pull request shows the CI rendering; the projector needs the room |
| `scripts/week.mjs` still has the 2026 Tuesdays and picks the first deck that starts with `NN-` | `scripts/week.mjs` | do not run it on this branch; it is changed with step 4 of the switch plan |
| Stigler (1977) was not read (Project Euclid gave a robot page) | `08_…` notes, `lecture_8.md` | open the paper by hand: 734.5 and its derivation, Table 6; the text names R's packages and DASL until then |
| `lecture_14.md` shows the answer the room looks for on slide 38 | Lecture 14 | the lecturer keeps the page closed until slide 39 |
| `main` has moved on (ff2026 pins) | – | merge `main` into `ff2027` before step 4 |
| Install steps new since 22 December: Git by `git --version` on macOS (Seminar 3), Miniforge by its own installer (Seminar 4) | `seminar_03.md`, `seminar_04.md`, `setup.md`, `install_python_git.md` | run them on a Mac without Homebrew; note the size and time of Apple's developer tools, and whether they need an administrator (`setup.md` says macOS needs none) |
| Axis names in the 3D scenes stand along their edge since 22 December | six slides: Lecture 6 slides 44 and 79, 9 slides 32 and 65, 10 slide 62, 14 slide 63 | the owner looks at one of them in the preview; the 2026 decks 08, 10 and 11 change the same way |
| That change is a pnpm patch of the toolkit | `patches/slidev-addon-explain3d@0.1.1.patch` | bring it into the toolkit repo (`engine/axes.js`, `scene.js`, `svg.js`, `Explain3D.vue`), then drop the patch at the pin bump: pnpm stops on a patch that is not used |
| A marker's label can pass over an axis name while a scene is turned (at most 25 of 576 views tried) | the same scenes | only if it disturbs: the label's offset is set in each scene |

## Decisions and defaults

All are in `2026-12-21-course-2027-decisions.md`. The ones an owner may turn round:

- Week order: 6 Data Visualisation … 11 Workflows, 12 Algorithms, 13 Grid, 14 Machine Learning.
- No separate LLM lecture; Lecture 14 goes from a cut to the reply of a chat assistant (119 min).
- Every machine-check slide names one verification and one validation.
- No limit on demo slides; the minutes are the limit.
- Lecture 14: the cheapest cut is in For the Curious; the attention word is "potassium"; slide 53 shows one line of the machine's code.
- An entry of `AI_USE.md` has four lines: Tool, Predicted, Verified, Validated.
- `code point` and `licence` left Lecture 1's glossary.
- The runs behind the machine checks are named as Claude, with no model version.

## Commands

```bash
cd .claude/worktrees/ff2027
export PATH=~/micromamba/envs/outreach_talks/bin:$PATH
S=$(node -p "JSON.parse(require('fs').readFileSync('lectures/content/decks.json')).decks.filter(d=>d.edition==2027).map(d=>d.slug).join()")
node scripts/gen-entries.mjs                      # first, always
node scripts/check-style.mjs && node scripts/check-style.test.mjs
node scripts/timing-report.mjs --check
~/micromamba/envs/workbook/bin/mkdocs build --strict -f lectures/workbook/mkdocs.yml -d /tmp/wb-ff2027
render-slot pnpm qa:shots --only $S               # builds, overflow, fidelity, ff2026; screenshots in .qa-shots/
render-slot node scripts/check-demos.mjs --only $S --no-build    # every state of every demo
node scripts/preview.mjs 2027 --build             # the preview, built again and served
```

The last three take about half an hour together: run them in the background.
For a small text change, `--only <slug>` is enough.

## Traps

- **Do not merge `ff2027` into `main`** before step 4 of the switch plan: 2027 workbook pages have the names of 2026 pages and would replace them.
- `mkdocs -q --strict` passes broken links: never `-q`.
- A deck is built only through its generated `deck.<slug>.md`.
- Figure families and data files keep the numbers of the first plan: `p06` is Algorithms (week 12), `p07` is week 6, and so on; the table is in the deck agent's brief, "Week numbers and ids".
- `global-top.vue` sets the class `course-2027` when a deck has a `courseWeek`; styles for 2027 only start with it, so that 2026 decks do not change.
- In `v-click`, `:at="0"` becomes 1; `at="+0"` works.
- A row or cell that waits for its click hides its ruled line only if its first cell with content waits.
- KaTeX's font is loaded by `FormulaSteps.vue` itself; the gate fails when a formula is drawn in a fallback serif.
- Figures only with `~/micromamba/envs/figures/bin/python`; `git checkout` the SVGs of the family that were not meant to change.
- A check that fails while other jobs run: repeat it with `render-slot --alone` first.
- Agents inside a Workflow take no messages; a rule that may change goes into a file they read again.
- `pnpm-lock.yaml`: the checksum of `slidev-addon-explain3d` changed with the patch; keep `path: /packages/explain3d` in it.
- Lecture 14 slide 39: the table header fits on one line by less than 1 px; a longer cell wraps it.
- `figures/src/web_fonts.py` needs `brotli`, which the environment `figures` lacks: run it in a throwaway venv.
- Kept worktree `ff2027-ix-p6`: merged, but its ignored `.buildtest/` holds scripts and logs beside output.
