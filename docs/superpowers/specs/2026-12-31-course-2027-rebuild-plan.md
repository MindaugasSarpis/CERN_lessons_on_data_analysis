# Course 2027: the rebuild of 31 December 2026

Status: started on the owner's "go" (31 Dec 2026). Nothing merges to `main`, nothing is deployed. Base branch: `blocks-2027`. Inputs: `survey-2026-12-31/` (demo survey L02–L14, unslop audit L01–L14 + workbook). Decisions taken on defaults are in section 5; questions for the owner in section 6.

## 1. The owner's words (30–31 Dec 2026, verbatim, in order)

1. "Make sure everything is tidy, I will start working on it now"
2. (deleting the 58 merged remote branches) "yrd"
3. "So, I will have 16 lectures in february, they will be given over 6 days (business schools teaches in blocks) and after a few months we will only have project presentations. I want this to be the same as in the physics faculty, and I would just go lecture by lecture and see how much of the course we get through. Not a big problem if we don't reach the end. Just has to be self consistent."
4. "Yes, also, I saw the first lecture the motivation with CERN is gone? Why? Also looks a bit dry and not interactive."
5. "Still has to be exciting, I like the interactive visuals"
6. "Also see where we can add some good interactive visuals / demos with slides in other lectures."
7. "See if we can benefit from tools at all, prepare the full curriculum, the current style is not great, make sure there is no slop, but also it looks nice and modern."
8. "Do this for the entire course now"
9. "go"

Done before the rebuild: `f2144c5` on `blocks-2027`. The course says "Lecture N", not weeks or Tuesdays. The presentations come after the last lecture. A project step of a seminar that was not held is not expected. Glossary and Symbols give the lecture where something first appears.

## 2. What the rebuild has to reach

- **Self-consistent at any stopping point**: every lecture needs only earlier ones (checked by a machine, item G1); nothing on a slide or page assumes the course reaches the end.
- **The same course for both faculties**: Physics weekly, Business School in blocks (6 days in February).
- **Exciting and interactive**: the A-priority demos of the survey in every lecture; weak existing demos fixed.
- **No slop**: every finding of the audit fixed or rejected with a reason.
- **A modern look, nice to watch** (item S1). The current look is a dark field with small cards and tables in the top-left and the lower half of the slide empty. The Lecture 2 and 10 trials of 23 Dec only enlarge type and figures; their contact sheets are in `.qa-shots/` of `l2-trial` and `l10-trial`.
- **Tools where they pay**: section 4.

## 3. Lecture 1 run sheet (shown to the owner 31 Dec, accepted with "go")

New Part 0 "CERN and Its Data" (~15 min), after the Feynman quote, before "The Data: the Vilnius Station's Daily Record":
1. Section slide; one CERN film clip (~1.5 min; check which 2026 CERN clips are still hosted).
2. CERN in numbers: a photo and three numbers (~2 min).
3. NEW interactive AcceleratorChain: click from the hydrogen bottle through Linac4 → PSB → PS → SPS → LHC; each stage its energy and its speed as a share of c (~2 min).
4. NEW interactive DetectorLayers: pick electron, photon, muon, charged or neutral hadron, neutrino; the room guesses first, then the layers that record it light up (~3 min).
5. REUSE RateFunnel (Lecture 13): 40 MHz of collisions and what each experiment keeps, in bytes per second, leading into Part 1 "a file is bits" (~3 min; open on LHCb).
6. The four aims at CERN: one figure, a real CERN example for each aim (~2 min).
7. The CERN data centre drone clip (~1 min), then the same questions asked of one weather file.

More interaction in the rest of the lecture: NEW MarinerKey (Part 1: the real Mariner 4 numbers, the room changes the colour key and the picture appears; with the wrong key, it's the wrong picture); checksum flip on record 328 (Part 3: change one byte, the checksum changes; built as a sha256/adler readout of TextBytes, owned by this item). Existing demos stay. About 133 min (band 105–145). Unslop findings for L01 applied. Every CERN number checked against its source before it goes on a slide.

## 4. Tools (presentation_tools)

| Tool | Use in the rebuild | Default |
|--|--|--|
| `presentation-style` v0.1.3 (one tokens file → slide CSS, figure-look, mpl styles, 3D palette) | S1 decides whether the 2027 look is built on it; the course now defines its look in five places | S1 evaluates; adopt if the migration stays within the theme files |
| 2D demo engine (plan of 8 Dec, not built) | one set of controls and one look for ~100 demos | not built now (days of toolkit work); S1 unifies the controls in CSS instead |
| `slidev-addon-explain3d` (course v0.12.1, toolkit v1.0.0-rc.11) | 3D scenes as SVG (rule 5 allows them) | stay on v0.12.1; AcceleratorChain and DetectorLayers as SVG components |
| `slidev-addon-visuals` / `stage` (GPU 3D: lhcb-shaded, lhc-fcc-rings, globe) | L1's CERN opening | not used: rule 5 (vector) and the projector risk; question for the owner |
| `presentation-course` `course map check` | the dependency map of the lectures | used by G1 |

## 5. Work items

Base for every item: `blocks-2027` at the commit that adds this file. Each item works in its own worktree `.claude/worktrees/<item>` on branch `r27-<item>`, from `blocks-2027`. An item owns the files listed for it; when it changes a component that another lecture also uses, it changes it additively (a new prop or mode, the old default unchanged) and runs `check-demos` on every deck that uses it.

The checks for "done" in every lecture item: `pnpm qa --only <slug>` (zero overflow, fidelity, style); `node scripts/check-demos.mjs --only <slug>`; `pnpm timing:check`; `node scripts/slide-words.mjs <slug> --max 25`; `mkdocs build --strict`; the lecture page's slide numbers recounted; contact sheets of the changed slides read by an independent reviewer (Opus medium) who did not build them; every new number traced to its data script.

| Item | What | Model | Owns (files) | Who |
|--|--|--|--|--|
| **S1 Style 2027** | the modern look for all 14 decks: layout grid that fills the slide, type scale, cards and tables, section and cover slides, the controls of demos (buttons, sliders, readouts) in one stylesheet; evaluate presentation-style; take what works from the trials' stage kit (`l10-trial`: `global-top.vue`, `demo/demo.css`, `custom-slides.css`); class names stay so decks need no edits; phase 2 (after the lecture items merge) any per-deck layout fixes | Fable high | `lectures/content/theme/**`, `components/demo/demo.css`, `components/figure-look/**`, `global-top.vue`, `figures/src/style.py` (tokens only), `landing/` styles | new session |
| **L01** | section 3 | Opus high (deck, notes, page) + Fable high (AcceleratorChain, DetectorLayers, MarinerKey, TextBytes checksum readout) | `slides/01_*`, `data2027/p01_*`, `figures/src/p01*`, `glossary/2027/01.md`, `workbook/docs/lectures/lecture_1.md`, `seminar_01.md`, new components, `TextBytes.vue` | new session |
| **L02** | start from `l2-trial` (MassIntoBits main moment, the owner chose "binary" on 23 Dec): rebase its deck, data and components onto `r27-l02`, leave its stage-kit CSS to S1; then survey A items (ListArrayMemory, SwitchGates); B items if time allows; fill the *to record* process counts or move them to the note; unslop | Opus high + Fable high | `slides/02_*`, `data2027/p02*`, `figures/src/p02*`, `components/p02/**`, new components, `glossary/2027/02.md`, `lecture_2.md`, `seminar_02.md` | new session |
| **L03** | ScriptRun, ShellLine, SHA-256 on TextBytes (after L01's readout: coordinate, or a separate mode); PipeStages second use; unslop | Opus high + Fable high | `slides/03_*`, its data, figures, page, new components | new session |
| **L04** | SearchOrder, PlusTypes; AverageWithMark/TracebackSteps fixes; unslop | Opus high + Fable high | `slides/04_*`, …, `AverageWithMark.vue`, `TracebackSteps.vue` | new session |
| **L05** | CommitGraph and GitPlaces into the main part, MergeOrConflict; title "Git and GitHub" (default, section 6); unslop | Opus high + Fable high | `slides/05_*`, …, `CommitGraph.vue`, `GitPlaces.vue` | new session |
| **L06** | PullPanel, DragOneR; PaletteHeatmap and TurningSurface questions; unslop | Opus high + Fable high | `slides/06_*`, …, `PaletteHeatmap.vue`, `TurningSurface.vue`, `LogAxes.vue` (line mode, additive; also L02, L09) | new session |
| **L07** | SplitScatter, SpreadBand; MeanMedianDrag press onto the percentile slide; the card-heading triad; unslop | Opus high + Fable high | `slides/07_*`, …, `CountsTable.vue`, `MeanMedianDrag.vue` | new session |
| **L08** | GaussianAreas mode="height", CombineTwo; PropagateBand on real axes; duplicate Higgs question; unslop | Opus high + Fable high | `slides/08_*`, …, `GaussianAreas.vue` (additive; L10 uses mode tail), `PropagateBand.vue`, `PoissonCounts.vue` | new session |
| **L09** | FitLine S label, DescentValley at steps 0; the cuts the survey lists (132 → ~122 min); unslop | Opus high + Fable high | `slides/09_*`, …, `FitLine.vue`, `DescentValley.vue`, `LineDescent.vue` | new session |
| **L10** | start from `l10-trial` (SignalGrows, EmptyStretches) as L02 does; SelectionScan, PeakFit variants + stages; unslop | Opus high + Fable high | `slides/10_*`, …, `PeakFit.vue`, `CandidateCount.vue`, trial components | new session |
| **L11** | SeededDraws, ToleranceWindow; TwoTeams second use; unslop | Opus high + Fable high | `slides/11_*`, …, `TwoTeams.vue` | new session |
| **L12** | TraceLoop mode max/find (additive; L04 uses it); merge slides vs SortSteps; unslop | Opus high + Fable high | `slides/12_*`, …, `TraceLoop.vue` (after L04 or additive), `SortSteps.vue` | new session |
| **L13** | TriggerCut view z into the main part, JobToData; RateFunnel opens on LHCb (L01 reuses it); unslop | Opus high + Fable high | `slides/13_*`, …, `RateFunnel.vue`, `ProcessOverhead.vue` (L02 may reuse it unchanged) | new session |
| **L14** | SigmoidShares, PerceptronPlayground train mode; ThresholdCounts split; unslop | Opus high + Fable high | `slides/14_*`, …, `PerceptronPlayground.vue`, `ThresholdCounts.vue` | new session |
| **G1 Curriculum** | a dependency map of the 14 lectures (what each needs, what it brings) checked by `course map check`; the 16-session plan for the Business School blocks and the Physics weeks; the stopping points (what a course that ends after Lecture k has covered, which project aims it reaches) | Opus high | `docs/curriculum-2027/**`, new `scripts/check-curriculum.mjs` (if needed), `package.json` (one script line) | this session |
| **W1 Workbook wording** | the unslop findings of `index.md` and `seminars/overview.md`; the decisions file | Opus medium | `lectures/workbook/docs/index.md`, `seminars/overview.md`, `docs/superpowers/specs/2026-12-21-course-2027-decisions.md` | this session |
| **Q1 Integration** | merge the items into `blocks-2027` in order (S1 phase 1 first, then lectures), full `pnpm qa`, `check-demos` on all decks, `timing:check`, `mkdocs --strict`, `pnpm preview 2027` for the owner, before/after contact sheets | Sonnet low (builds), Opus medium (visual review) | none (merges only) | Home or this session |

Order and conflicts: S1 and the 14 lecture items run in parallel; they share no files except as listed. `TextBytes.vue`: L01 owns it, L03 and L11 wait for L01's merge (or add a separate mode). `TraceLoop.vue`: L12 changes it additively; L04 does not change it. `LogAxes.vue`: L06 owns it. `GaussianAreas.vue`: L08 owns it. `decks.json` is changed only by L05 (title) and Q1. `glossary.md` and `symbols.md` are generated: each item commits its regenerated copies, Q1 regenerates after each merge.

## 6. Defaults taken (record) and questions for the owner

Defaults:
- D1 "16 lectures" = the Business School's 16 sessions; the course stays 14 lectures with their seminars, no new decks. G1's block plan shows how 14 lecture + seminar pairs fill 6 days.
- D2 The L1 run sheet as written (section 3), about 133 min, no cut.
- D3 The new style (S1) is built on Fable, all decks; the trials' stage kit is input, not the answer.
- D4 No GPU 3D (rule 5 and projector risk); CERN visuals as SVG components.
- D5 explain3d stays at v0.12.1; no 2D engine now.
- D6 Lecture 9 cut from 132 to about 122 min by the survey's cuts.
- D7 "Git and GitHub, Alone and Together" → "Git and GitHub" (slug unchanged).
- D8 The L2 and L10 trial content is kept (main moments MassIntoBits, SignalGrows).

Questions for the morning:
- Q1 Does "16 lectures" mean 16 sessions (D1), or two more decks?
- Q2 GPU 3D for the CERN opening (the LHCb detector and the LHC rings from the talks) with a still fallback: allowed as an exception to rule 5?
- Q3 Build the 2D demo engine in presentation_tools after this rebuild?
- Q4 The B-priority demos of the survey: all, or only where a deck has time?
