# Course review: style, storytelling, flow, sloppiness, repository and URLs

Date: 13–14 December 2026. Asked by the owner: "See if the style is
uniform, if story telling can be improved, if the flow is good and if the
slides are not sloppy. If both the repo and the urls where the lectures and
seminars are are tidy and clear". **Read-only: nothing was changed.**

How: all 16 decks built and screenshotted afresh (`pnpm qa:shots`, 13 Dec:
every deck builds, zero overflow, fidelity and landing checks pass); five
independent reviews (decks 01–05, 06–09, 10–16; seminars and workbook;
repository and URLs: 25 pages and about 100 links fetched); spot checks on
the live site. Lecture 9 served as the reference, since it is the style the
owner asked for in December (laconic, schematic, at most 25 words of prose
per slide, one card style, no emoji, textbook wording).

Two artefacts of the test browser, not defects: it has no emoji font
(emoji headings show on a Mac and on the projector, not in the shots), and
it captures before interactive figures draw (L07 slide 57 looked blank in
the shot; on the live site it shows its heatmap) and before videos load.

## 1. The verdict in short

- **Style is not uniform.** Lecture 9 is in one style; Lectures 1–8 in
  another (six card colours, emoji on most card headings, long captions);
  Lectures 13–16 in a third, older one (Learning Objectives slides,
  `Speaker:` notes, pendulum data, PowerShell and venv).
- **Words**: 568 main-path slides are over 25 words; Lecture 9 has none.
  The worst slides are the Recaps and the last third of each deck, which is
  where the lecturer said presenting got hard.
- **Storytelling** is good where a deck opens on its data and question and
  answers it (L02's first half, L04's frame, L05's spreadsheet opening, L08,
  L09, L10). It breaks where a deck goes on after its answer (L02, L03, L08,
  L07), and where the same worked example appears in three decks (the
  `-999` mean, 7.16 against 5.78, in L02, L04 and L05).
- **Seminars** all have the agreed four-part shape and pass the strict
  build; the problems are stale overview text, one undoable task (S1), the
  same closing question in three seminars, and a showcase too long to read
  live (S9).
- **URLs and repository**: no broken internal links on the course pages,
  but a stale "This week", a scratch page in the workbook nav, a public
  report page with 13 broken links, a slug that no longer matches its
  title, old slugs that 404 without redirect, 55 unused data files, a
  162 MB banner folder and about 25 stale branches.

## 2. Style across the decks

| Deck | Card colours used | Emoji card headings | Main-path slides > 25 words | Other style breaks |
|--|--|--|--|--|
| L01 | all six | 60 of 62 | 28 | `gradient-text` titles (7, no other deck); no Recap |
| L02 | all six | 84 of 89 | 36 | – |
| L03 | all six | 52 of 59 | 41 | 13 `fact` and 16 `center` layouts with full-height digits and bulbs (breaks the one type scale); Key Takeaways and Recap both |
| L04 | all six | 70 of 76 | 35 | 12 quiz questions |
| L05 | four | 37 of 38 | 33 | 13 inline `grid-template-columns` styles; no quote slide |
| L06 | all six | 104 | 44 | 12–16-line terminal blocks; For the Curious of 20 slides |
| L07 | all six | 46 | 22 | 143 slides; figures shrunk in framed cards; in-plot titles with em dashes |
| L08 | all six | 64 | 33 | – |
| L09 | one (`card-primary`) | 0 | 0 | quote slide mid-deck (others at slide 2); eight titles "Quick Check" |
| L10–L12 | mixed | most | 37, 33, 21 | weather log, current notes form |
| L13–L16 | mixed | most | 47, 55, 54, 49 | Learning Objectives slides, `Speaker:` notes, covers saying "Block D/E" (the course has blocks A–C) |

Colours in L01–L08 carry meaning by habit (yellow for "wrong", green for
"right", teal for a conclusion) but not consistently. Lecture 9 marks good
and bad in words.

Figures: L07's gallery figures sit at about 40 % of the slide inside framed
cards, with titles drawn inside the plot (167 `set_title`/`suptitle` calls
in `figures/src`), where L09's plots carry no in-plot title and fill the
frame. L07 slide 55 has a framed legend.

## 3. Storytelling and flow, deck by deck

| Deck | Opening | Where the line holds | Where it breaks |
|--|--|--|--|
| L01 | "Who am I talking to?" (question first) | the two means of one file | a course brochure more than a lecture; coaching tone (slide 22 "You will break things"); course map (slides 17, 18, 30) still lists parked Lectures 10–12; ends on CERN extras, no Recap |
| L02 | the weather log | slides 3–37, answered at 37 | a 27-slide editor and Markdown tutorial after the answer (39–65), not in the Recap |
| L03 | numbers in a computer | bytes of the table, answered at slide 69 (148 bytes) | big-type animation slides 9–30 in another style; 16 slides after the answer, of which the terminal and checksum slides repeat L04 |
| L04 | an 8-question table (slide 4), answered at the end | the clearest frame of 01–05 | the steep tail (regex, `PATH`, conda, CRLF arithmetic, `set -e`), as the lecturer said on 13 Oct |
| L05 | the spreadsheet (slides 2–4), the best opening of 01–05 | functions and modules | Matplotlib, `Figure`/`Axes` and a web API before `for`/`if`; forward references ("Part 5", "Part 6"); section slides as questions |
| L06 | two copies of the export | the history answers who changed it | the fork and pull-request block (52–58) delays the answer (59–61); 20 For the Curious slides |
| L07 | the hours of the weather log | the bad-then-good pairs | about ten outside data sets with a caption each, back to the weather only at slide 107; four closing slides (Wrap-up, Checklist, "Every Choice", Recap) |
| L08 | "How sure is 7.16 °C?" | answered at slides 71–72 | the variance and covariance algebra (49–51, 55–57) still on the main path, where the lecturer lost the room; the answer said four times at the end |
| L09 | hardware, then the weather log | the descent demos | three lectures in one (the lecturer, 8 Dec) |
| L10–L16 | – | L10 and L11 have good threads | L16 repeats L11 and L10; L13 repeats L12; L15 repeats L09's hardware; L14's AI part repeats L11's |

## 4. Sloppiness found

- **Titles failing the house test** (`writing-lecture-slides`): question
  first: L01 s3, s29; L02 s14 "How Many Rows?"; L04 s21; L05's six section
  lines "Part N: …?"; L10 s3, L11 s3, L12 s3, L13 s3. Slogans or pairs: L01
  "The Aims Reinforce Each Other", "What 'Done' Looks Like"; L04 s27 "The
  Coldest Hour, Filter by Filter" (its code does not show the coldest
  hour); L07 "A Band or Many Lines", "Ten Lines or One in Colour"; L08 "A
  Factor Comes Out Squared", "How Sure Is 7.16? Answered"; ", Live" in
  titles (L07, L08).
- **Marketing and coaching tone**, L01: s10 "If someone else, or future
  you, cannot rebuild your result, it is not yet a result"; s19 "Adapt to
  new tools and technologies quicker"; s22 "Two weeks in, they are faster
  than clicking"; s32 "Without them, it is a number in an e-mail".
- **Stale facts on slides**: L01's course map; L13–L16's references to old
  lecture numbers ("Where Lecture 11 Stopped", "the stopwatch of Lecture
  08", "propagation rule of Lecture 09"); L13's venv, `pip`,
  `requirements.txt`, PowerShell and `python3` against the course's conda
  and Git Bash; the pendulum in L13, L14, L16.
- **Layout**: content in the top 40 % with an empty lower half (L01 s9, s10,
  s12, s20; L02 s17, s18, s40, s57; L05 s18–23 and s38–40 at the first
  magic-move step; L08 s49, s63, s68); L05 s39's caption explains code
  that appears only at a later click; L16 s40 code at the bottom edge; L15
  s57 card touching the frame; L10 s35 an oversized formula.
- **Small**: ASCII hyphen as minus in L04 s28 ("-50 to 50 °C") and L03
  s70; keycap emoji in L04 s59; fantasy game art in L03 s71 (off topic,
  licence unclear); bitmap `<img>` hits in L10, L13, L16 to check against
  the vector-only rule.

## 5. Seminars and workbook

- All eight seminar pages follow the four-part shape (set up, showcase,
  problem with Predict / Solve / Check / Hand in, show and discuss),
  `mkdocs build --strict` passes, no zips, no `python3`, no marketing copy.
  Slide numbers on the lecture pages match the decks (L7, L8, L9 checked).
- **Who the pages are for**: the home is titled "Teachers Workbook"; the
  lecture pages are run sheets for the lecturer ("plan on skipping…",
  `node scripts/serve-local.mjs 8123`) with changelog sections under three
  names ("What left the deck", "Parked slides", "Slides that left the
  deck"). Students read them as notes.
- **Stale**: "This week: 8 December" on the home page (Seminar 9 was not
  held; 15 and 22 Dec are presentations); `overview.md` describes a
  `weather-sNN/` tree and `rebuild.sh` no seminar uses, under "The golden
  rule" (a slogan); "weeks 8 to 12" for the `analysis` environment
  (seminar_08 line 59; overview says 8 and 9); "142 years" (143 have rows)
  at seminar_08 line 372; S9 line 396 leans on the lecture.
- **S1 Part 3** asks for the missing days per year without terminal or
  code, by VS Code's Find counter: up to 145 searches in 42 minutes.
- **The same closing question** in S4, S7 and S9 ("has Vilnius warmed").
- **S9** is 907 lines; its showcase shows a whole Snakefile and scripts
  (about 150 lines) in a 10-minute slot. Never run in a room.
- **Small differences**: the closing card has several names ("Key card",
  "Tool card", "Library card: …"); Part 1 named differently in S1 and S3;
  S4 and S5 Part 1 at 27 and 30 minutes against 15; "Tool-agnosticism"
  against "Tool-agnostic"; folder and environment names (`weather-s04`,
  `~/s06`, `s05`, `s07`, `analysis`); full licence citations repeated in
  info boxes.
- Lecture notes (rule 17) exist for L9 only, as the rule requires from
  week 9; L7 and L8 would gain most from them in 2027.

## 6. URLs and the public site

| Where | What is wrong | Fix |
|--|--|--|
| …/workbook/ | "Teachers Workbook"; "This week: 8 December" | "Workbook"; a block on the 15 and 22 Dec presentations |
| workbook nav "Miscellaneous" (`docs/lectures/misc.md`) | a personal scratch page (`npm i -g pnpm`, package-lock notes) shown to students, against the repo's pnpm rules | out of the nav, into `docs/` |
| …/ataskaita/ (unlisted report page) | 6 release-PDF links 404 (the release carries the old slugs) and 7 links to parked lecture pages 404; a third copy of decks 10–16 | regenerate with matching names, or retire it and point to …/all/ |
| …/09-parameter-estimation-and-fitting/ | slug and file name say "Parameter Estimation and Fitting", the title says "Hardware, Fitting, Reproducibility"; listed under block C "Models & Learning" | a new slug with a redirect from the old one; the block name |
| old slugs (`07-python-for-data-and-numpy`, `09-probability-and-statistics`, `10-data-fitting`, `11-the-perceptron`, `12-pandas-and-data-cleaning`, …) and root-level `/10-…`–`/16-…` | 404 without redirect (they are in October PDFs and possibly in Moodle) | an old-to-new map in the 404 script; root allOnly slugs to `all/<slug>/` |
| workbook nav | seminars numbered S1, S3, S4…, lectures 01–09, no S2; S1 belongs to Lecture 02 | label seminars by their lecture, or one mapping line on the overview |
| …/all/ | same tab title as the landing; drafts listed like taught lectures with no notice | "All lectures · …"; a "draft, not taught" badge |
| weather-project Releases | `weather-s01.zip` … `weather-s16.zip` and four more zips from October, linked from nowhere | mark as archive or delete |
| lecture pages 2, 4, 7 | `localhost:8123` visible to students | into the lecturer's notes |

Fine: no broken internal link on the landing, all/ or the workbook; the
external data links of the seminars answer 200; tab titles are consistent.

## 7. The repository

- **README.md** is out of date: slides "01–09" (01–16 are in `slides/`),
  the draft example uses the old slug `09-probability-and-statistics`,
  `conda env create -f env.yaml` (an env on the `defaults` channel; the
  canonical figures env is micromamba `figures`), and it leaves out `pnpm
  review`, `pnpm week`, the all/ page and allOnly.
- **Unused files, deployed**: 55 of 64 files in
  `lectures/workbook/docs/data/` are referenced by no live page (bikes,
  books, pendulum, inbox zips, `project_after_s*.zip`, workflows, hpc,
  perceptron, `MasterclassData.root`); each is downloadable from the site.
- **Size**: `landing/banner/` holds 162 MB of animated GIF and WebP
  variants no page uses (the pack is 359 MB); `misc/python/cwilke/` (518
  files, 47 MB) is still tracked although commit dc863f9 says it was
  dropped.
- **Confusing names**: `lectures/content/parked/` holds files named like
  decks (`01_Orientation.md`, …) that are cut slides, two of which (10, 13)
  differ from the decks of the same name.
- `docs/superpowers/` holds 21 specs and 13 plans with no index.
- **Branches**: 30 on the remote, about 25 stale (thirteen `worktree-*`,
  `wip/*`, `landing-*`, `l01-*`, `unslop/*`, `Development`, `ff2025`, …);
  keep `ff2026` and `bs2026`. Open PRs #4 (L01 reel) and #8 (a bs edition
  under `/bs/`, which returns 404).
- CLAUDE.md and `docs/authoring.md` agree.

## 8. Privacy (locations only)

- Student grade CSVs remain in git history (`misc/exams/2026.csv`, commit
  71bf906; `2025_grades_q1/q2.csv`, commits a61265e, 01f17e8 and others):
  gone from HEAD, the history purge still waits for the owner.
- `misc/description/Sandas_EN_CERN_methods_of_data_analysis.docx` is a
  tracked course-description draft; the four 2027 drafts are untracked.
- …/ataskaita/ and the release `ataskaita-2026-10-30` publish grant-report
  material (title, dates, the lecturer's name, a speaker-notes PDF).
- No student names found in the delivery log.

## 9. What to fix, in order

**Quick wins (an hour or two; each a push to `main`, so a deploy):**

1. Workbook home: "Workbook", and the presentations instead of "This week".
2. "Miscellaneous" out of the workbook nav.
3. The 404 script: redirects for old slugs and root allOnly slugs.
4. …/ataskaita/: fix its 13 links or retire it.
5. A "draft, not taught" badge on …/all/ for Lectures 10–16, and "All
   lectures" as its tab title.
6. README: slide range, slug example, environment line, missing commands.
7. seminar_08 "weeks 8 to 12" and "142 years"; seminar_09 line 396;
   overview's folder tree and "golden rule"; one name for the library card.
8. Close PRs #4 and #8; delete the stale remote branches (the owner's call:
   he asked never to delete his branches without asking).

**Medium (days), worth doing before 2027 only if a deck is reused as is:**

9. One card style in L01–L08 (`card-primary`, no emoji on the main path),
   mechanical.
10. Endings: one answer slide, then L09's Recap table, For the Curious,
    Check Yourself, Glossary; L02's editor block to Seminar 1; L03 ending
    at its 148-byte answer; L01 a Recap.
11. L08's variance algebra to For the Curious.
12. Data files not used by any page moved to `parked/`; `landing/banner/`
    and `misc/python/cwilke/` out of the tree (history keeps them).
13. Seminar labels by lecture in the workbook nav; S1 Part 3 reduced to the
    total; S9's showcase folded to the Snakefile change.

**The 2027 rebuild** (the curriculum plan, sections 4 and 13): every deck to
the Lecture 9 standard on its own real data set, the words in the lecture
notes, the overlaps between L10–L16 removed by the merges the plan already
makes (13 into P11, 16 into P13 and P14, 15 into P12).

## 10. Not checked

- Every click of every magic-move and interactive slide (the shots show the
  first click only).
- Videos on the live site (they do not load in the test browser).
- The emoji as rendered on the projector.
