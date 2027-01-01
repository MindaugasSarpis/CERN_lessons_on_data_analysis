# Style guide: language, structure and visuals of every deck

The one place for how a lecture of this course reads and looks. Every deck,
every seminar page and every figure follows it; CLAUDE.md, `docs/authoring.md`
and the skill `writing-lecture-slides` point here instead of repeating it.
Where this file and an older note disagree, this file wins.

The lecturer's words behind each rule are quoted with their date. The model
deck is Lecture 9 (`09_Parameter_Estimation_and_Fitting.md`, delivered
8 December 2026). The model for the manner of teaching is Harvard's CS50
(the lecturer, 14 December 2026: "I liked cs50 a lot"; "Don't need any of the
ergonomics from cs50 just the style was good"; "The style, visuals, language
should be centralized and even across the entire slide deck").

## Where each part of the style lives

The theme, the figure style, the demo kit and the gates are packages
(`node_modules/<package>/`, pinned in `package.json`); this file says what the
course decides, their READMEs how the parts work.

| What | The one source | Applied by |
|--|--|--|
| Rules of language, structure, slides, figures, numbers (this file) | `docs/style-guide.md` | the skill `writing-lecture-slides` (the procedure and its title test) |
| Colours of decks, figures, demos, 3D scenes, code, diagrams, list page and workbook | the look: `course.yml` `slides.look`, a file `looks/<name>.json` of presentation-style or `lectures/content/looks/<name>.json` | the build; never a deck. Checked by `pnpm look check` |
| Heading scale, layouts, cards, grids, spacing, tables, corner tags, quiz, typefaces | presentation-style: README, "Slides", and `docs/theme.md` | the theme |
| Text size of each 2027 slide; numbers, short cells and inline code kept on one line | presentation-style: `docs/theme.md`, "Sizes and the fit" | the theme; never a deck |
| Sliders, buttons and readouts of demos | slidev-addon-course: README, "The demo kit" | the demo components |
| Static figures (Matplotlib) | presentation-style: `mpl/style.py` | `pnpm figures` |
| The plots of interactive demos (2D) | presentation-style: `slidev/figure-look/figure-look.css` | the demo components |
| 3D scenes | `slidev-addon-explain3d` (the engine) | `Explain3D`, and `DemoScene3D` of the demo kit |
| Seminar pages | this file (voice); `docs/seminar-page-recipe.md` (page shape) | – |
| Code runners | `docs/python-runner-recipe.md` | slidev-addon-course |

A colour is changed in one place, the look: slides and demos take it, and the
build recolours the committed figures (presentation-style README, "Looks").
To see a change first: `pnpm look preview --look course-2027,<name>`.

## 1. Voice and language

The manner is CS50's: a teacher talking to a room, plain and warm, building
one idea at a time. The wording is a textbook's: laconic, exact, with every
number that matters.

- **Plain, spoken English.** Short sentences, common words, the everyday
  picture first and the term after it. Every term is defined the first time
  it appears, on that slide.
- **Say what is true, not how to feel about it.** No slogans, taglines,
  hooks, coaching or promises (the lecturer, 3 Dec 2026: "this looks very
  marketing like... I don't like this at all"; 7 Dec: "I like laconic /
  textbook like lectures"; CLAUDE.md house rule of 10 Nov).
- **No question-first slides** (7 Dec: "no question first, I don't like that
  style"). A question for the room goes into the note as `**Ask:**`; a
  "Quick Check" slide states its question and shows the answer on a click.
- **No narration** ("the next slide…", "this course uses…", "remember
  this"), no forward references, no reference to another lecture: every
  deck stands alone (1 Dec: every data set introduced in each lecture).
- **Titles name what the slide shows or does**, and pass the test of the
  skill `writing-lecture-slides` (no pairs, no number play, no repeat of a
  card heading).

## 2. How a lecture is built

The skeleton of every 2027 deck (design `2026-12-17-course-2027-build-design.md`,
section 6.1; the components are those of the kit contract,
`2026-12-21-course-2027-kit-contract.md`, section 2):

| # | Element | Form |
|--|--|--|
| 1 | Cover | `layout: cover`, `title` (= `decks.json`) and `aims: [tool-agnosticism, reproducibility]`; nothing else. The cover writes the aims as words, the term and the week from `decks.json`; no emoji badge, no "Inspired by" line |
| 2 | Quote | `layout: quote`, one sentence with its author |
| 3 | The data set | title "The Data: \<name\>", then `<DataCard id="…" deck="pNN" />`: what, who made it, address and licence, columns and size, how the file marks what it does not know, and one row of the file verbatim. Facts from `lectures/content/datasets.json`, so a file shared by decks reads the same in each. Among the first four slides; a deck that opens with a part of its own before its data (a section slide third: Lecture 1's "CERN and Its Data", 31 Dec 2026) puts it on the first slide after that part, before the next section; 2–3 min |
| 4 | Opening statement | by slide 4: one real number of the file, as a statement; its question in the note as `**Ask:**` |
| 5 | Parts | two to four, each opened by `layout: section`, `# Section **KeyWord**`, at most one statement line; no "Part N ·", no question; each part stands alone; the keyword is the part's name on the lecture's axis: one or two words |
| 6 | Quick check | `<QuickCheck>`: the task, the answer on a click, under a title naming its topic; 4–6 a deck, 1 min each |
| 7 | Demo | `class: demo`; a title naming what is shown; at most one `note-text` caption; the component with `fig-fill`; the note gives `**Do:**` (the presses and the numbers they give), `**Say:**`, `(~N min)`. At least 3 a deck; no upper limit as long as the lecture fits its time (owner, 22 Dec 2026): `pnpm timing:check` fails a 2027 deck over its band |
| 8 | With the room | `class: room`: a three-step diagram with the expected number; the props in the lecture page's "For the lecturer" block; at least 1 a deck, 5 min |
| 9 | Live | `class: live`: the lecturer types in a terminal; at most 3 a deck |
| 10 | Machine check | `<MachineCheck>`: "By hand" and "The machine" (what was asked, the tool, the date, whether code ran), then `<MachineCheck part="check">` with two lines, `verify` (the result against its specification) and `validate` (the specification against the question); right after the part whose number it checks, between minutes 50 and 80 (Lecture 1: about minute 96, after its opening part), never in the last part |
| 11 | CERN link | one slide, `class: cern`, the address in `note-text`; where possible the lecture's second example or its data set |
| 12 | Answer | one slide: the opening number with what the lecture added; ends on the object the next deck opens with, without saying so |
| 13 | Recap | one table `\| Part \| You can now \|`; its rows are the section keywords, in order |
| 14 | For the Curious | `layout: section`, `# For the **Curious**`, 0 min: derivations, second examples, extra demos |
| 15 | Check Yourself | `layout: section`, `# Check **Yourself**`, `<MCQ>`, 0 min |
| 16 | Glossary, Symbols | generated: meanings from `lectures/content/terms.json`, symbols from `notation.json` |

Inside a part, one idea at a time: **from nothing to working, in small
visible steps** (a picture, then the expression, then a real number from the
data pushed through it, then the demo; 9 Nov 2026: "always propagate a real
number or a list through"), and **low level before the abstraction** that
makes it easy. The last part is the lightest: a demo, the answer, the recap,
at most 10 min after the last new idea.

A deck is 105–145 min by the timing model; the main path alone fills it.
The 2026 decks keep the order of their own edition (cover, quote, data set,
parts, answer, recap, For the Curious, Check Yourself, Glossary).

### 2.1 Corner tags

A slide carries at most one tag, bottom right, in the style of the `live`
tag. Set by the slide's frontmatter class, or by the component:

| Class or component | Tag |
|--|--|
| `class: demo` | Demo |
| `class: room` | With the room |
| `class: live` | Live |
| `class: cern` | CERN |
| `<QuickCheck>` | Quick check |
| `<MachineCheck>` | Machine check |

### 2.2 The handover form

A deck never names another lecture on a slide: no "last week", "next week",
"Lecture N", "as we saw", "previous lecture" in visible text. It connects
through four things (design, section 3.1):

1. **Recall slide.** An idea built in an earlier week is derived again on
   this deck's data, with one number, using the same picture (one drawing
   per notion). About 2 min, at most three a deck (four in P10 and P14). It
   applies the idea to new data; it does not summarise a past lecture.
2. **Recall line.** A symbol laddered in an earlier week gets one
   `note-text` line at its point of use, with one number of this deck
   ("Σ adds over the 30 bins: 2318 candidates").
3. **Exit object.** The Answer slide ends on an object of the kind the next
   deck opens with (a process list, a count per key, a mean with its
   spread, a valley), without saying so.
4. **Links in words, off the slide only:** one `**Say:**` line in the note
   of the data-set slide and one in the note of the Answer slide; on the
   workbook lecture page the lines "Uses" and "Used later in", with links.

## 3. A content slide

- A title (or none, when the boxes already say it), the boxes, at most one
  caption, the note. Nothing else.
- **At most 25 words of prose** on the slide (rule 17;
  `pnpm exec course slides words <slug> --max 25`); the explanation goes into
  the "Lecture notes" section of the workbook's lecture page. Every important
  number stays on the slide.
- **One card style**: `card card-primary` with a padding class:
  `pad-compact` (the default), `pad-tight`, `pad-snug` or `pad-balanced`.
  No other card colour, no `gradient-text`. `card-glass` leaves the
  vocabulary of a 2027 deck: its fly-in on a click is the `.card`'s own.
- **Captions:** one form, a `note-text` line under the title. A card holds
  content, never a caption.
- **Credits and sources:** `<VideoPlayer credit="…">` draws the credit in
  `--dim` at the lower left; a figure's source line sits in the same place
  and type. At most 3 clips a deck.
- **No emoji** in titles or card headings. Two labels stay, because they
  say which system a command is for (house rule 12): `💻 zsh · Git Bash`,
  `🍎 macOS · zsh`, `🪟 Windows · Git Bash`. Good and bad are said in words
  ("Misleading:", "Honest:", "Before:", "After:").
- **Layouts**: `cover`, `section`, `quote` (slide 2) and the default. No
  `fact`, `center`, `statement` or `intro` for content (one type scale).
- **Grids**: `grid-2`, `grid-3`, `grid-side`, `grid-main` with `gap-md mt-md`;
  no inline `style=` for sizes or columns. Code or a formula goes in the
  wide column (`grid-main`). A figure beside text: frontmatter `class: fill`
  and `fig-fill` on the grid; `fig-fill` only on the block that holds the
  figure.
- **One type scale**: sizes follow the markdown level; no one-off
  `font-size`. In a 2027 deck the theme fits the text of each slide to its
  room (the limits: presentation-style `docs/theme.md`). A slide that reads
  small is changed in its layout or content (fewer rows, a shorter cell),
  never by a size.

### 3.1 Vocabulary

One word for one thing in every deck (design, section 6.2):

| Word | Means | Not |
|--|--|--|
| efficiency | the share of true cases kept; "also called sensitivity, recall" once, at its first use in a deck | – |
| false-alarm rate | the share of non-cases kept | "fake rate" outside the detector context of P13 and P14, where it is defined |
| purity | the share of kept cases that are true | – |
| cut | a selection threshold | a letter (c is the speed of light) |
| miss | data minus model; "residual" named once, in P9 | – |
| mark | how a file writes "unknown" (an empty field, `NA`, `-9.99`, `-999.0`) | – |
| baseline (reference period) | the years an anomaly is measured from (P11) | bare "baseline" |
| baseline (classifier) | the simplest rule a classifier is compared with (P14) | bare "baseline" |
| weight | a neuron's number that multiplies an input (P14) | the file's column, written `Weight` in code type |

A term reads the same in every deck: its one-line meaning is in
`lectures/content/terms.json`, and the generated Glossary takes it from
there. A later deck that uses a term defines it again on its slide, in
the same words.

## 4. Figures and visuals

- **The look of a physics paper**: axes labelled "quantity (unit)", error
  bars that show, a fit drawn with its components, no frame around a legend
  or a text box, **no title inside the plot** (the slide title is the
  title), 16:9.
- **A figure fills the rest of the slide** (`class: fill`, `fig-fill`); one
  plot beside its caption (`grid-side`, about 3:2), several panels full
  width under it.
- **Vector and crisp**: SVG for every plot, animation and 3D (no
  `rasterized=True`, no `imshow`, no GIF or PNG plots, `grep -c '<image'`
  = 0); only photos are bitmaps, at least twice their displayed size.
- **Colour carries one meaning each**: the accent for the thing being
  discussed, `--warn` for a failure, `--ok` for a check that passed, `--dim`
  for reference lines, labels and captions only. Body text is `--fg`.
  The one item a slide reads out (a marked bin, pull, group, outlier, row or
  word) is drawn in `--mark` (mint, the value of `--c3`; `style.MARK` in
  figures). `--accent` is for the deck's own furniture and for the thing
  discussed in the text: title emphasis, links, the part bar, the key number
  of a card. On a slide that marks an item no series is mint. Series colours
  c2–c6 tell series apart inside one figure or demo and carry no meaning
  across the course; a quantity keeps its colour within a lecture; `--c6` is
  used last and never beside `--warn` (S1, 31 Dec 2026).
- **Anything a figure shows for the first time** (an error bar, a fit, a
  residual, a log axis, a density, a box plot's whiskers) gets its explainer
  slide where it first appears (10 Nov 2026).
- **Interactive demos** use the demo kit and the figures' typeface,
  carry one line of instruction on screen, and sync presenter and audience.
- **Videos** fill the frame (`object-fit: cover`), credited on the slide.

## 5. Numbers and typography

- The minus sign is U+2212 (−16.3), never a hyphen; a hyphen stays only
  where the bytes of the hyphen are the point.
- A space before every unit (7.16 °C, 3.9 MB, 1864.84 MeV), none before %
  (84%). The theme keeps a number with its unit, ±, operators and ranges on
  one line at display time; a unit it does not list (min, h, ppm, bits,
  fb⁻¹, MB/s, km/s, m², …) gets a no-break space (U+00A0) in the source.
- Division in prose and captions is ÷ (6428 ÷ 26); a quantity a step
  defines is a stacked fraction; "/" stays in code, paths, addresses and
  unit symbols (km/s, MeV/c²).
- A narrow no-break space (U+202F) in thousands from five digits up
  (87 672), so a number never breaks across lines; four-digit
  numbers closed (5847), except in a column that mixes four and five
  digits; a decimal point (7.16); never "−0".
- ± with a space on each side (7.16 ± 0.22 °C).
- Ranges with an en dash (2016–2025); dates as "8 December 2026".
- Quantities in italics only in formulas (KaTeX); units upright.
- **Short pieces are not broken over two lines** in a 2027 deck: the theme
  keeps a heading or cell with a number, a short sum and inline code whole
  (up to which length: presentation-style `docs/theme.md`). The class `nobr`
  is for anything else that must stay on one line.

## 6. Code on a slide

- Python runs in runner blocks (```` ```py {monaco-run} {autorun:false} ````),
  ≲10 lines, results `print`ed (`docs/python-runner-recipe.md`).
- No wall of code or output: over about five lines, cut to what matters
  (`...`) or built up with magic-move, one command per click.
- Shell commands in one `💻 zsh · Git Bash` card; `python`, never `python3`.
- No library call on a lecture slide (a lecture teaches the idea, a
  seminar the tool); the one exception is the single line of an LLM's code
  that a machine check is about.
- In a 2027 deck, Python stands only on the machine-check slides (section
  10); the runner blocks above are for the 2026 decks and the seminars.

## 7. Speaker notes and lecture notes

- Every main-path slide has a note: `**Live:**`, `**Do:**`, `**Say:**`,
  `**Ask:**`, `**If asked:**`, a line or two each when they apply, then
  `(~N min)`.
- The workbook's lecture page holds the "Lecture notes": the words the
  slides leave out, keyed to slide ranges (Lecture 9's page is the model),
  and the lecturer's run notes in a folded `??? info "For the lecturer"`
  block.

## 8. Seminar pages

The same voice (section 1) and numbers (section 5). The page shape (set up,
showcase, a problem in pairs, show and discuss) is in
`docs/seminar-page-recipe.md`.

## 9. What checks it

What each gate looks at is in the README of presentation-course and in
`pnpm exec course help`; the rules they hold a deck to are those of this file.

| Check | Command | Since |
|--|--|--|
| The gates below on the slides an edit touches | `pnpm check --changed`, `pnpm check --slides 07:20-25` | Jan 2027 |
| Zero overflow (also content in the slide's padding, a column out of its grid, a line of code longer than its block), fidelity (vector figures), style, look, fonts, list page | `pnpm qa` | 2026 |
| Timing band | `pnpm timing:check` | 2026 |
| Words per slide | `pnpm exec course slides words <slug> --max 25` | Dec 2026 |
| Titles, emoji, card classes, layouts, inline styles, minus signs, %, thousands, deck order | `pnpm style --only <slug>` | Dec 2026; fails a deck marked `"style": 2027` in `decks.json` |
| The 2027 rules: `card-glass`; words naming another lecture; retired, early or unknown symbols (`notation.json`); a `$$` without `FormulaSteps`; demos (≥ 3), with the room (≥ 1), live (≤ 3), clips (≤ 3, each with `credit`); Recap rows = section keywords; a `DataCard` in the first four slides, or right after an opening part; 4–6 Quick checks; no machine check in the last part, both lines on its check slide | `pnpm style --only <slug>` | Dec 2026, decks with `"style": 2027` |
| No colour typed by hand; every shown figure follows the look | `pnpm look check` | Jan 2027 |
| Every control of every demo | `pnpm qa:demos --only <slug>` | Dec 2026 |
| Titles by reading | the skill `writing-lecture-slides` | Oct 2026 |

## 10. Mathematics

**The ladder.** Every notion, in the week it first appears, climbs five
rungs, each visible on a slide (design, section 5):

1. a picture or demo on the deck's data;
2. one sentence in everyday words;
3. the symbols, **one new symbol per click**, each with its name and how
   it is read aloud;
4. the deck's own number pushed through, with its unit (`FormulaSteps`);
5. a check: a nudge, a count, a simulation, or the demo showing the same
   number.

Small case before the whole file: four values by hand, then N. **One new
symbol per slide.** Nothing asserted: a derivation longer than three lines
goes to For the Curious, and its numerical check stays on the main path.
Static KaTeX only restates: a `$$` block on the main path is followed by a
`FormulaSteps` (on its slide or the next).

**The registry.** Every symbol a slide writes is a row of
`lectures/content/notation.json` (symbol, read as, meaning, first week,
rule); the workbook page "Symbols" and each deck's generated "Symbols"
slide are made from it, and demos take their labels from it. A symbol
stands on a main path only from its first week on; the deck's new symbols
stay within its budget (P1 2, P7 9, P8 8, P9 11, P10 5, P12 1, P13 1, P14 8;
P2–P6 and P11 none). Retired: θ, r_i, S(N), p and s as shares of work,
L, σ( ) as a function, ∝, λ and k! on a main path, letters for a float's
parts, capital Z, ∩, ∪, ∇, bold vectors, a log without its base. Written as
words: sigmoid, softmax, loss, speed-up, efficiency.

**The ledger.** Each notion is laddered once, in the week of the design's
ledger (section 5 there; it counts in the order before Algorithms moved to
week 12, so its P6 is now week 12 and its P7 to P12 are weeks 6 to 11; table
in the deck agent's brief); a later deck recalls it with a recall slide or a
recall line, never by naming the week.

**Python on a lecture slide** stands only on the machine-check slides: the
line of the machine's code that the check is about. Everything else is
mathematics with numbers, a demo, or a figure; the code is the seminar's.
