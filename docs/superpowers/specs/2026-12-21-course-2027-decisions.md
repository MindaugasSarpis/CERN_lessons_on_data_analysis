# Course 2027: decisions taken during the build

The build restarted on 21 December 2026 (owner: "Can we start lecture 2027
again?"). Decisions that the design, the briefs and the owner left open,
taken on the stated default so the build does not wait; each one is easy to
change. Newest at the bottom.

## Owner's pending decisions, taken on Home's defaults (21 Dec 2026)

1. **One role-colour system** across figures, demos and 3D scenes: yes.
   `--c1` … `--c6`, `--warn`, `--ok`, `--dim` in `tokens.css`, mirrored in
   `figures/src/style.py`.
2. **Purchases** (about 100 dice, a Geiger counter or CosmicWatch, a call
   from the LHCb cavern): none assumed. Every activity works without them;
   where a purchase would add something, the lecture page has an optional
   box.
3. **The LHCb R_K correction** is shown where a brief has it.

## Facts left open on 17 December, settled

- **CERN Open Data records 401 and 328** answer again (HTTP 200 on 21 Dec
  2026). Record 401: DOI 10.7483/OPENDATA.LHCb.E7EJ.JUWR, one file,
  `MasterclassData.root`, 1 289 541 bytes, adler32 `2ebf133a`; its
  `license` field is empty and the record page states CC0 1.0 (web archive
  of 11 Feb 2026, quoted by the P2 script). Record 328: DOI
  10.7483/OPENDATA.ATLAS.ZBP2.M5T8, `atlas-higgs-challenge-2014-v2.csv.gz`,
  65 630 848 bytes. CMS record 545 (`Dimuon_DoubleMu.csv`) now fetches: the
  P11 J/ψ numbers are computed, no longer UNVERIFIED.
- **Michelson's values are speeds in air** (`morley.csv` equals the column
  "Velocity of light in air" of his table, row by row; P9 research note).
  So the comparison against *c* in vacuum (7.6 standard errors) mixes air
  and vacuum. P9 compares like with like: the file's mean against the
  accepted value on the file's own scale, 299 734.5 km/s (MASS and
  HistData help pages: *c* adjusted for air), 117.9 km/s or 14.9 standard
  errors with ± 7.9, and 7.7 with the blocks' ± 15.4; and Michelson's own
  published vacuum value, 299 944 ± 51 km/s, against *c*: 151.5 km/s, 3.0
  of his own ±. The 734.5 itself is not exactly *c* ÷ n for the
  temperature of the runs (Ciddor gives 299 711–299 713 km/s); the P9 note
  says so. The design's "7.6 standard errors above *c*" leaves the deck.

## Build mechanics

- **Data** stay in `lectures/content/data2027/` (Vite bundles them with a
  content hash), not `public/data/` as the briefs say; components take
  `src="pNN_name"` (kit contract, section 1).
- **2027 decks are `"draft": true, "allOnly": true`** on `ff2027` until the
  2027 edition replaces the 2026 one, so the course page of this branch
  keeps showing the 2026 decks.
- **Glossary sources of 2027 decks** live in `lectures/content/glossary/2027/NN.md`
  (deck numbers collide between editions).
- **Workbook pages** `lecture_N.md` and `seminar_NN.md` are rewritten in
  place for 2027; the 2026 pages stay on `main` and in the history (no
  copies: their image links are relative).
- **Machine checks** are real runs: the student's prompt, the file, three
  new sessions of Claude, told to answer as a chat assistant that runs
  Python (three subagents, two of one model and one of a smaller, given
  only the prompt and the file; `checks.md`, "How the runs were made").
  The slide says how the tool was run, never a model version; the lecturer reruns the prompt on the room's own tools
  before the lecture (lecture page, "For the lecturer").
- **P2's decisions D1–D9** (brief section 0) taken as the critics
  recommend.
- **P10's machine check** (21 Dec 2026): all three runs fitted every year
  from 1881 unasked (+0.054 °C per decade, 134 or 136 years); two printed a
  95% interval (± 0.040) as the ±; one gave the slope per century.
- **Interactive visuals in every lecture** (owner, 21 Dec 2026: "Introduce
  relevant interactive visuals with fable at least a few per lecture"):
  each week gets a pass on a larger model after its deck is written:
  build the demos the deck calls, then add interactive visuals where
  a static figure, table or worked number teaches better when the room can
  move it (at least three distinct interactive components a lecture). Each
  pass is planned, criticised, built on the demo kit, rendered and checked
  by an independent reviewer before it merges.
- **P9's sections and machine check** (22 Dec 2026): four sections, not
  the brief's three: a section "An **Offset**" opens after the machine
  check (slide 45), because the style gate allows no machine check in the
  last part; the Recap gains the row Offset. The machine check was run in
  three new sessions with the student's prompt: all three gave 299 852 ± 8
  and ± 15 from the five blocks, called the blocks "5 experiments" and
  compared the mean with *c* in vacuum (60 km/s, 7.6 and about 4 standard
  errors); the check slide shows that, against the reference on the file's
  scale. Seeded numbers in the notes are the data script's (seed 2027);
  the demos print their own and the notes follow them when built.
- **The binary lecture as the model** (owner, 22 Dec 2026: "I like the
  lecture about binary system"): Lecture 2, Inside a Computer, builds the
  machine from its smallest part (a bit, the four cases of adding two
  bits, the half adder, the full adder, eight in a chain, overflow, floats)
  on one real number from the LHCb data, with the room acting out the
  carry. Proposal, not yet decided: an LLM lecture built the same way
  (word-pair counts, probabilities, softmax and temperature, attention,
  the stack), and verification and validation as the course frame.
- **P1 after the interactive pass's review** (22 Dec 2026): the deck has 7
  demo slides on the main path (9, 13, 20, 22, 33, 36, 54). The style
  guide and `scripts/check-style.mjs` allow 6 for this week (`DEMO_MAX`,
  default 6; P7: 7, P10: 9), so the gate passes with one warning on every
  run; the brief of the interactive pass allowed up to 9. The warning is
  accepted and `DEMO_MAX` left as it is: which limit holds is the owner's
  call, through Home. Slide 9's demo writes the number of bits over each
  box, not 2<sup>k</sup>: the power is introduced on slide 10. Its caption
  asks the question; the demo gives the answers. In `BitBulbs` (shared
  with Lecture 2, which shows one byte only, and the kit gallery) the 16-
  and 32-bit rows have one bracket a byte, each from its byte to the right
  end of the row, so "16 bits 65 536" stands under the 16 bulbs it counts.
- **P9's demos replay stored draws** (22 Dec 2026, replaces the last
  sentence above): nothing is drawn at random in the browser. The week's
  data script (`figures/src/data2027/p9_09_uncertainty_of_a_measurement.py`,
  numpy `default_rng(2027)`) writes every simulated set into
  `lectures/content/data2027/` (`p9_rutherford.json` `sim`,
  `p9_michelson_draws.json`, `p9_normal_draws.json`), and the demos read
  them, so the notes, the lecture page and the screen show the same
  numbers at every showing and on both windows. The cost: the counts demo
  offers four stored means (1, 3.87, 16, 100) as buttons, not a slider;
  "simulate" shows two stored sets a mean, "shuffle" three stored orders,
  and no demo has a "draw again". Slide 20's two changes are the
  differences of the intervals as printed (−0.0189, +0.0194 s); the
  static figure `viz_p09_propagate.svg`, not on a slide, keeps the
  unrounded −0.0190 and +0.0193. The deck has 8 demo slides on the main
  path; `scripts/check-style.mjs` warns above 6 for this week (its
  `DEMO_MAX` was left as it is: the owner's call, through Home).
- **P9: steps too wide for the narrow column go under the figure as one
  line** (22 Dec 2026, after the review of the demos): slides 5, 24 and 26
  keep the figure in the wide column of `grid-side` on a `class: fill`
  slide, its caption or card beside it, and the steps are one
  `FormulaSteps mode="morph"` line under both; a figure in half a `grid-2`
  had tick labels of 5 to 7 px. `four_runs`, `gauss_3` and `gauss_4` are
  drawn for that box (`SIDE_STEPS_IN`, 6.0 × 3.2 in; the other Gaussian
  states stay 6.0 × 3.75 with the same speed scale). On the For the Curious
  counts slide the Gaussian is in the third series colour, since the
  average of the sets holds the first; a readout row that counts over one
  series names it ("set 2: …", "table: …").
- **What of the review is applied** (owner, 22 Dec 2026, "Go ahead and
  implement", after the evaluation): (1) the errors corrected and the
  missing derivations added in all 14 lectures; (2) Lecture 7 finished and
  the demos of Lectures 11 to 14 built on the corrected content, with
  Lecture 13's figures. The source is `2026-12-22-course-2027-review.md`;
  where its two parts differ, the critic's holds. Taken without asking
  again, the cautious reading of the review's owner list:
  - Lecture 9 shows the four references (59.9 to 151.9 km/s) in place of
    734.5 alone, since 734.5 is unverified and slide 64 contradicts it;
  - Lecture 11's z carries the sideband's own ±; its slide of growing z
    stays, with the corrected numbers; the swapped condition goes to For the
    Curious, with the pass rate measured on empty windows; the ± of the
    method stays, and the two-width closure test explains part of it;
  - the word likelihood stays in For the Curious (Lecture 10);
  - Lecture 5 stays within 120 minutes;
  - no lecture gains a demo slide on its main path.
  **Not applied, the owner's to decide:** Algorithms to week 12, the LLM
  lecture, verification and validation as the frame, `assert` in week 4
  (4.2), the report slides (12.3), new theme tokens, the demo-slide limit.
  Also left out: 7.7, 9.5, 10.5 as a new demo, and sections T1, T2, 4.1
  and 4.3 of the review.
- **The owner's four answers** (22 Dec 2026, through Home, "All four"):
  1. **Algorithms and Data Structures moves from week 6 to week 12**, and
     the five weeks between move up by one (review, section 2.1). This
     reverses the order of 14 December. New order: 6 Data Visualisation,
     7 Describing Data and Probability, 8 Uncertainty of a Measurement,
     9 Fitting by Gradient Descent, 10 A Signal on a Background,
     11 Reproducible Workflows and Tests, 12 Algorithms and Data
     Structures; 1 to 5, 13 and 14 stay. Done as one separate commit once
     the 14 correction branches (`ff2027-rv-pN`), which use the old
     numbers, are merged; an independent check looks for stale references.
  2. **No separate LLM lecture.** Week 14 (Machine Learning) is
     strengthened instead, from the threshold to how an LLM works, within
     its time. This closes the proposal of the entry on the binary lecture.
  3. **Verification and validation is the thread through the course**,
     built on the machine check each lecture already has.
  4. **More than 6 interactive slides a lecture are allowed** as long as
     the lecture fits its time. Done the same day: the style gate has no
     upper limit, and `timing-report.mjs --check` fails a 2027 deck over
     its band (145 minutes, less with a `split`).
  The review's other owner items were not part of the answer; the defaults
  of the entry before this one stand (likelihood in For the Curious,
  Lecture 9's four references, Lecture 11's ± of the method kept, Lecture 5
  within 120 minutes, theme tokens c3 and c5 unchanged).
- **"I want the course to be really impressive"** (owner, 22 Dec 2026).
  Read as a quality goal for the content and its staging, not as wording:
  no slogans follow from it. Proposal, after the corrections, the move of
  Algorithms, week 14 and the verification thread: (1) one main moment per
  lecture, in which the room does or sees the lecture's result happen on
  the real data; (2) a visual pass that uses the whole slide and larger
  type; (3) Lecture 11 as the trial, shown to the owner before the other
  thirteen follow.
- **Corrections merged, 22 Dec 2026** (Lectures 1, 3, 4, 5, 6, 8, 9; each
  fixed after an independent check). Lecture 8 stands at 123 minutes, 5 over
  the aim of 110 to 118 and inside the band; accepted, nothing cut. If it
  runs over in the room: slides 9 and 27 (2 min each), then the slider
  presses of slide 44 (1 min).
- **Lectures 2, 7, 10, 11 and 13 merged, 22 Dec 2026.** Minutes: Lecture 2
  126, Lecture 10 132, Lecture 11 121, Lecture 13 124: inside the band,
  above the aim of 110 to 118; nothing cut, each lecture page names what to
  skip. Lecture 13's demo of the route draws routers without a number (no
  traceroute was recorded) and its times are from the Ryzen workstation, to
  be measured again on the lecture laptop.
  Left for the kit: an axis name of the 3D scenes can touch a tick label at
  some angles; FormulaSteps sets a hat rather high; `10²` and `10³` on a log
  axis are drawn smaller than `10⁴`; the 2026 figure `viz_hardware_fpga` on
  Lecture 13's slide 12 has small labels.
- **Algorithms and Data Structures is week 12** (done on 22 December 2026; the owner's answer 1
  above). `scripts/move-week-2027.py` renamed the files and changed the numbers of the
  2027 edition; the texts that needed a reader were edited by hand from its list. New
  order: 6 Data Visualisation, 7 Describing Data and Probability, 8 Uncertainty of a
  Measurement, 9 Fitting by Gradient Descent, 10 A Signal on a Background,
  11 Reproducible Workflows and Tests, 12 Algorithms and Data Structures. The briefs
  (`2027-briefs/`), the review and the entries above keep the old numbers; which id
  belongs to which week stands in the deck agent's brief, under "Week numbers and ids".
  Decided with it, open to the owner: (1) curriculum 4.3, fold 3 ("P6 is cut to its
  first half and joins P4") cannot be done any more, since week 4 has passed by then;
  if Tuesdays are lost, the first half of Algorithms (searching, a dict) joins week 13
  as the cost of an analysis, and sorting is dropped; (2) decided on 22 December 2026:
  weeks 11 to 14 of 2027 all stand in block D, which is now named "Workflows, Scale and
  Models" in `decks.json`, as on the course path of week 1, so the covers read A, B, C, D
  in the order of the weeks (the 2026 decks of block D keep their place under the new
  name); (3) week 7 brings 9 new symbols, one
  more than before, because N is its own now; (4) Seminar 8 has a timed project step,
  one mean with its ±, 7 minutes taken from its discussion (15 to 8).
- **After the independent check of the move** (22 December 2026):
  (1) A student's project gets an environment of its own, `project`, in Seminar 11,
  made from the `environment.yml` in its repository; the 3 minutes come from the library
  card, read during Part 3. Seminars 12 and 13 activate it. The project steps of Seminars
  6 to 9 save their script in the project's folder and add their library to that file, so
  that the one command of week 11 finds both.
  (2) The rest of week 11's list has its places: the test and the exact versions in
  Seminar 12 (8 minutes), the fresh clone and its time in Seminar 13 (7), the check log
  in Seminar 14 (8). The minutes come from the discussions: Seminar 11 10 to 8, Seminar 12
  15 to 10, Seminar 13 10 to 8, Seminar 14 15 to 10. The slowest step of Seminar 12 stays,
  optional.
  (3) The workbook's glossary links 2027 weeks only; a 2026 lecture is named "(2026)"
  without a link, because the lecture pages are those of 2027.
- **Week 14 and the thread of verification and validation: the plans** (22 December 2026; the
  owner's answers 2 and 3 above). `2026-12-22-course-2027-week-14-plan.md` (one row and one
  sentence followed from a threshold to a chat assistant's reply, 119.0 min) and
  `2026-12-22-course-2027-verification-validation-plan.md` (two labelled lines on the check
  slide of every lecture, one table at the end of Lecture 14, one workbook page, one form in
  the seminars). Every default in their lists of open points is taken. The ones the owner may
  want to turn round: the cheapest cut for two costs goes to For the Curious; the word of the
  attention slides is "potassium"; one line of the machine's own code stands on slide 53; an
  entry of `AI_USE.md` has four lines (Tool, Predicted, Verified, Validated); the two words are
  in Lecture 1's Recap; `code point` and `licence` leave Lecture 1's glossary for them.
- **Week 14 and the thread are in** (22 December 2026): both plans above are built and
  checked by a second reader, whose corrections are applied. Lecture 14 is 119 minutes.
  Decided on the way: a table row that waits for its click hides its ruled line too, in
  the decks of 2027 only (`.course-2027`, set by `global-top.vue` when the deck has a
  `courseWeek`); visible text has curly quotes, code keeps straight ones.
- **How the machine-check runs are named** (22 December 2026): "a chat assistant, new
  chats" was wrong. The runs were sessions of Claude started by a coding tool and told to
  answer as a chat assistant, on two models of different size. Slides, notes, pages and
  seminars say so; `checks.md`, "How the runs were made", has the details. The entries
  above that speak of chats mean these runs. They are not repeated the same way; before
  teaching, a person repeats them in the chat tools of the room.
- **Installs on macOS** (22 December 2026): Git comes with Apple's developer tools, by
  `git --version` in Seminar 3; Miniforge by its own installer in Seminar 4; Homebrew is
  optional. No install is left for home.
- **The owner's three answers on the site** (23 December 2026, "Yes, yes, binary", to the
  three open points of the publishing report):
  1. **The front page switches to 2027 now** (plan `2026-12-22-course-2027-site-switch-plan.md`,
     step 5). `front: 2027` in `decks.json`: `/` is the 2027 list, the 2026 front page
     stands at `/2026/`; every other 2026 address keeps its content. Undone by setting
     `front` back to 2026 and deploying again.
  2. **The 2026 pages name the present course**: one line under the first line of the 2026
     front page (`/2026/`) and of `/all/`, and an info box on top of each 2026 workbook
     page: "The autumn 2026 edition. The present course: autumn 2027", linked to the
     site's front page (the workbook's box also writes the address). The 2026 decks are left as built: their ☰ "Course home" leads to `/`, which
     now is the 2027 list, and that list links `/2026/`.
  3. **The trial for "really impressive" is Lecture 2, Inside a Computer** (the binary
     lecture), in place of the proposed Lecture 11; Home runs it as its own work.

## The rebuild of 31 December 2026 (plan: `2026-12-31-course-2027-rebuild-plan.md`)

Taken on defaults after the owner's "go"; each is easy to change.

- **D1** "16 lectures in February over 6 days" read as the Business School's 16 sessions; the course stays 14 lectures with their seminars. The block plan is in `docs/curriculum-2027/`.
- **D2** Lecture 1 gets the run sheet of plan section 3 (a CERN opening, four new interactive parts), about 133 min, no cut.
- **D3** A new look for all decks, designed on Fable (item S1); the stage kit of the Lecture 2 and 10 trials is an input to it, not the answer.
- **D4** No GPU 3D: rule 5 (every figure vector) and the projector risk; the CERN visuals are SVG components.
- **D5** explain3d stays at v0.12.1; the 2D demo engine is not built in this pass.
- **D6** Lecture 9 goes from about 132 to about 122 min by the cuts of the survey.
- **D7** "Git and GitHub, Alone and Together" is renamed "Git and GitHub" (unslop: a slogan pair); slug unchanged.
- **D8** The content of the Lecture 2 and 10 trials is kept (MassIntoBits, SignalGrows) and rebased in their lecture items.
- **Workbook front page**: the "Today" table removed (it repeated "Seminar N goes with Lecture N"); "autumn 2027" → "2027"; the overview is titled "How the Seminars Work".
- **Lecture 1's opening part** (31 Dec 2026, from the run sheet the owner accepted): the part "CERN and Its Data" comes before the Vilnius record, so the DataCard is on slide 12, not among the first four, and the machine check is at about minute 96, not between 50 and 80. Recorded as a Lecture 1 exception in `docs/style-guide.md`; `check-style.mjs` accepts a DataCard right after an opening part (a section slide third, the card before the next section; commit 9aef419 on `r27-l01`). The owner may overrule.
- **terms.json "week"** = the first lecture that explains the term: "language model" 14 → 1 (Lecture 1 explains it and lists it in its glossary, `r27-l01`). "name" stays in Lecture 4 (Python); "variable" was one of its other names, so Lecture 1's glossary row "variable" (what one column records) showed the Python meaning: "variable" is now its own term, Lecture 1, with the meaning of Lecture 1.
- **Deploy, 31 Dec 2026** (the owner's yes, through Home): `main` fast-forwarded from a7dba823 to 8958ff01 (`blocks-2027`), run 52957578834 green (qa, build, deploy); `check-site.mjs` on the live site passes: the 570 addresses of 2026 stand, `/2027/` has 14 decks and 35 workbook pages. **The flags `draft` and `allOnly` do not hide the 2027 edition**: `build-site.mjs` builds every 2027 deck at `/2027/<slug>/` (none a draft) and lists them at `/2027/` and, with `front: 2027`, at `/`; the flags act only in the 2026 build (its `/all/` and course page), which comes from the archive. `blocks-2027` stays the working branch; `main` changes only through Home.
- **The 2026 edition hidden** (owner, 31 Dec 2026, through Home: "hide reference to 2026, don't need but keep it accessible just in case"): `decks.json` `"showPrevious": false`. No 2027 page links a 2026 address or names the 2026 edition (the line on `/` and `/2027/` gone; the A–Z glossary lists the 2027 terms only); every 2026 page stays at its address with a `noindex` robots line, `/ff2026/` too; the 2026 workbook's sitemap lists no page; `check-site.mjs` 3c tests it. Kept on purpose: dates and years inside slides and workbook pages (data rows, LHC Run 3 2022–2026, "read on 21 December 2026", commit dates), source file names, and the 2026 pages' own line naming the present course. Details: `docs/site-editions.md`.
- **Open for the owner** (not decided): the figures' Matplotlib style (serif face, palette) and `figures/src/sizes.json` for 74 figures (the redraw at measured sizes, the label size); one size per kind of table, glossary and quiz answer; MachineCheck's accent text (10/42); the session count of the Business School (plan section 6), with the GPU 3D exception, the 2D engine and the B-priority demos.
