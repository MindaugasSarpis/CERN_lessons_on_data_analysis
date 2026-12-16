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

| What | The one source | Applied by |
|--|--|--|
| Rules of language, structure, slides, figures, numbers (this file) | `docs/style-guide.md` | the skill `writing-lecture-slides` (the procedure and its title test) |
| Colours and fonts of slides and the landing | `lectures/content/theme/styles/tokens.css`, `fonts.css` | the theme; never a deck |
| Heading scale and layouts | `theme/styles/layouts.css` | the theme |
| Cards, grids, spacing, tables | `theme/styles/custom-slides.css` | the theme |
| Static figures (Matplotlib) | `figures/src/style.py` | `figures/src/build.py` |
| Interactive demos (2D) | `lectures/content/components/figure-look/figure-look.css` | the demo components |
| 3D scenes | the toolkit's `explain3d` palette | `slidev-addon-explain3d` |
| Seminar pages | this file (voice); `docs/seminar-page-recipe.md` (page shape) | – |
| Code runners | `docs/python-runner-recipe.md` | `setup/` |

The four visual sources (theme tokens, `style.py`, `figure-look.css`, the
explain3d palette) are kept in step by hand today. The plan of 8 December
2026 (`docs/superpowers/specs/2026-12-08-presentation-tools-style-and-2d-engine-plan.md`)
makes one `tokens.json` in the toolkit generate all four; until then a colour
or font changes in all four in one commit.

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

The order of every deck, top to bottom:

1. **Cover** (`layout: cover`, the `decks.json` title).
2. **Quote** (slide 2, one sentence with its author).
3. **The data set**, introduced on its own slide before its first number:
   what it is, who made it, its address and licence, its columns and size,
   how it marks what it does not know.
4. **The parts of the lecture**, each opened by a section slide
   (`layout: section`, `# Section **KeyWord**`, at most one line), each
   building one idea:
   - **from nothing to working, in small visible steps**: a picture, then
     the expression, then a real number from the data pushed through it,
     then the code or the demo (CS50's order; 9 Nov 2026: "always propagate
     a real number or a list through");
   - **low level before the abstraction** that makes it easy;
   - **one physical or interactive demo** that carries the idea, marked
     `class: live` (7 Dec: "let's focus on interactive demos with sliders,
     3d rotations"); the room may take part (volunteers, a show of hands);
   - **one machine check** where it fits: what an LLM answered beside the
     number derived by hand, and the check that tells them apart (the 2027
     plan, section 5.2);
   - **one CERN link**: where the idea is used at CERN, with its address.
5. **The answer** to the lecture's opening question, on one slide.
6. **Recap**: one table, `| Part | You can now |`.
7. **For the Curious** (optional, 0 min): derivations and second examples.
8. **Check Yourself** (quizzes, 0 min), then the generated **Glossary**.

A deck is 105–145 min by the timing model; the main path alone fills it.

## 3. A content slide

- A title (or none, when the boxes already say it), the boxes, at most one
  caption, the note. Nothing else.
- **At most 25 words of prose** on the slide (rule 17;
  `node scripts/slide-words.mjs <slug> --max 25`); the explanation goes into
  the "Lecture notes" section of the workbook's lecture page. Every important
  number stays on the slide.
- **One card style**: `card card-primary card-glass` (Lecture 9's panel),
  with `pad-compact` (Lecture 9's default), `pad-tight`, `pad-snug` or
  `pad-balanced`. No other card colour, no `gradient-text`.
- **No emoji** in titles or card headings. Two labels stay, because they
  say which system a command is for (house rule 12): `💻 zsh · Git Bash`,
  `🍎 macOS · zsh`, `🪟 Windows · Git Bash`. Good and bad are said in words
  ("Misleading:", "Honest:", "Before:", "After:").
- **Layouts**: `cover`, `section`, `quote` (slide 2) and the default. No
  `fact`, `center`, `statement` or `intro` for content (one type scale).
- **Grids**: `grid-2`, `grid-3`, `grid-side` with `gap-md mt-md`; no inline
  `style=` for sizes or columns.
- **One type scale**: sizes follow the markdown level; no one-off
  `font-size`.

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
- **Anything a figure shows for the first time** (an error bar, a fit, a
  residual, a log axis, a density, a box plot's whiskers) gets its explainer
  slide where it first appears (10 Nov 2026).
- **Interactive demos** use `figure-look.css` and the figures' typeface,
  carry one line of instruction on screen, and sync presenter and audience.
- **Videos** fill the frame (`object-fit: cover`), credited on the slide.

## 5. Numbers and typography

- The minus sign is U+2212 (−16.3), never a hyphen; a hyphen stays only
  where the bytes of the hyphen are the point.
- A space before every unit (7.16 °C, 3.9 MB, 1864.84 MeV), none before %.
- A thin space in thousands (87 672), a decimal point (7.16).
- ± with a space on each side (7.16 ± 0.22 °C).
- Ranges with an en dash (2016–2025); dates as "8 December 2026".
- Quantities in italics only in formulas (KaTeX); units upright.

## 6. Code on a slide

- Python runs in runner blocks (```` ```py {monaco-run} {autorun:false} ````),
  ≲10 lines, results `print`ed (`docs/python-runner-recipe.md`).
- No wall of code or output: over about five lines, cut to what matters
  (`...`) or built up with magic-move, one command per click.
- Shell commands in one `💻 zsh · Git Bash` card; `python`, never `python3`.
- No library call on a lecture slide (a lecture teaches the idea, a
  seminar the tool); the one exception is the single line of an LLM's code
  that a machine check is about.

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

| Check | Command | Since |
|--|--|--|
| Zero overflow, fidelity (vector figures), landing | `pnpm qa` | 2026 |
| Timing band | `pnpm timing:check` | 2026 |
| Words per slide | `node scripts/slide-words.mjs <slug> --max 25` | Dec 2026 |
| Titles, emoji, card classes, layouts, inline styles, minus signs, deck order | `node scripts/check-style.mjs` (planned, run by `pnpm qa`) | to build: warn on every deck, fail on a deck marked `"style": 2027` in `decks.json`, then on all |
| Titles by reading | the skill `writing-lecture-slides` | Oct 2026 |
