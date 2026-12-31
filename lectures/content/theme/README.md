# Theme Directory

This directory contains the custom theme, styles, and configuration for the lecture slides.

The decks of 2026 and of 2027 share this theme and its class names. The 2027
look is described first; everything from "Directory Structure" down describes
the 2026 decks and the parts both editions share.

## The 2027 decks

A deck of the 2027 edition has `courseWeek` in its generated headmatter, and
`global-top.vue` then puts the class `course-2027` on `<html>`. Every rule of
the 2027 look starts with that class, so a 2026 deck is drawn as before. The
classes a slide uses (`card`, `grid-2`, `note-text`, `table-compact`, `fig`,
`fig-fill`, …) are the same in both: a deck needs no edit to take the look.

| File | What it holds |
|---|---|
| `styles/course-2027.css` | colours, slide padding, type, tables, cards, grids, figures, corner tags, quick check, machine check, data card, quiz |
| `fit.ts` | the text size of each slide |
| `axis.ts`, `../global-top.vue` | the lecture's axis at the foot of a slide |
| `layouts/cover.vue`, `section.vue`, `quote.vue` | the 2027 branch of each layout |
| `../components/demo/demo.css`, last section | the sliders, buttons and readouts of the demos: colours and lines only, the sizes are those of 2026 |
| `styles/fonts-2027-faces.css`, `fonts-2027-signs.css`, `styles/fonts/` | the two typefaces |

### Sizes and the fit

The slide is 980 × 552 px. The title is 34 px on every slide. The text under
it is 18 px times a factor, `--fit`, that `fit.ts` sets for each slide: the
largest value from 0.9 to 1.6, in steps of 0.05, at which nothing passes the
slide's padding, no card or grid cell is smaller than what it holds, no step
of a stepped formula leaves its column, no picture or demo is smaller than
at factor 1 (in a grid a picture gives way to the table beside it), and a
column of text is at least 9.5 em wide. Cards, tables, captions, code and formulas are sized in em of
that text, so a slide keeps its proportions at every factor. The height that
is still free is shared out by `--fit-lead`: 42 % between the title and the
content, the rest below.

| Slide | What the fit does |
|---|---|
| title with cards, a table, a formula or text | enlarges or reduces the text, 0.9 to 1.6 |
| a slide with a terminal or a file (a code block that is not a runner) | the same, up to 1.25: code from 13 to 18 px |
| Glossary and Symbols | the same, up to 1: the pages of a deck at one size |
| one question with its answer (`class: quick-check`) | the same, up to 1.8 |
| the result of a machine check (`class: machine-check`) | the same, up to 1.5, so these slides differ less from deck to deck |
| `class: fill`, `class: demo`, a runner, a Mermaid diagram | only reduces the text; the figure keeps its height. The text column beside the figure (a cell of a `fig-fill` grid) is fitted to its own cell, up to 1.4 |
| quiz (`<MCQ>`) | 0.9 to 1.25, the size most quiz slides reach; a long question is set at 0.86 or 0.74 of its size before the answers are set smaller; the question stays at the top, the room left goes into the rows of the answers |
| cover, section, quote, video | not fitted |

The least factor is 0.9: a caption is then 14.6 px, a cell of a compact
table 15.2 px and its heading 13.1 px. A slide that would need less gets a
change of layout in the deck. Where formula steps hold a slide under factor
1 they are set at 1.3 em (see below).

Three kinds are held near one size in a deck, since the same kind at 15 px
on one slide and 27 px on the next reads as two designs: the glossary and
symbols pages (factor 1 at most), the answers of the quizzes (1.25 at most)
and terminal code (13 to 18 px, by the cap of 1.25 on slides that hold it).

Code is 0.8 of the slide's text (14.4 px at factor 1, 18 px at 1.25), so a
short listing grows with the sentence under it; the heading of a card that
holds code is a label at the size of the card's text. A code block whose longest line is wider than the block
gets its own factor `--code-fit`: it gives up to a quarter of its size while
the slide's text grows, and never goes under 13 px (the Python editor's
size); in a grid, where the block widens its column, down until no column
hangs out. A line that is still a few characters too long takes the block's
side padding (`code-tight`) and up to 5 % under the least size (12.4 px),
so a command does not wrap with "-n 1" alone under it. A block with a line
that is too long even then (a line of a log, a long pipeline) wraps its
lines as a terminal does; the slide's text is not enlarged when that would
make code wrap. `scripts/check-slides.mjs` fails a wrapped line whose last
line holds under 16 characters. A box that is too wide even at 0.9 (a row
of a file shown as it is) is left cut at the slide's edge and does not hold
the slide at 0.9.

A block that changes on a click (magic-move) is fitted at its first step as
any code is. A step is fitted again when its transition has ended (the
tokens leave, move and enter over 1.4 s): the text keeps its factor, and
the code takes the smallest size a step has needed and keeps it for the
steps that follow, so a press changes the size of the code at most once.
The check steps through these slides with the transitions on.

Short pieces stay whole. Set large, a narrow column breaks a table cell of a
word or two ("156.0 / m") or a code chip in the middle of its string. After
the fit the slide gives up to a fifth of its factor, never going under 1, to
keep whole the pieces that are whole at factor 1: a column heading or a cell
with a number of up to 16 characters, a cell that is one sum of up to 24
("0.500 × 0.438 = 0.219"), a chip of up to 32. A body cell of two or three
plain words ("no excess") and a sum longer than 16 characters stay on one
line too, unless the slide's text gains two steps when they break. No body
cell runs over more than three lines, or more than it has at factor 1,
which keeps a column from becoming one word wide. In the glossary and the
symbols a term and the way a symbol is read stay on one line.

Numbers stay whole in running text too. The decks write thousands with a
thin space and a unit after a space, and a browser breaks a line at both. In
the text as it is shown (not in the source, not in code, formulas, figures
or demos) `fit.ts` puts a no-break space of the same width between the
digits, between a number and its unit, around ± × ÷ / → before a number,
after "=", between a short symbol and its "=" ("b = −0.9"), and keeps a range
("1860–1862") and the dot between two fragments from starting a line. A sum
of up to 24 characters ("√(1.0² + 0.5²)") stays whole, and so do a short
list of numbers ("16, 8, 4, 2, 1"), a date ("19 January 2038") and a count
with the thing counted ("26 days", "34 rows"). A piece of inline code
of up to 32 characters is one line; a longer one breaks between its words
only, never inside `--global`. A word of more than 32 characters goes whole
to the next line, and breaks after its commas only when it is longer than a
line of its column. A range in a table cell ("0 to 4 294 967 295") is one line at
any length. For anything else a deck needs on one line
there is the class `nobr`.

Formula steps on a slide that also holds a table are set at 1.3 em, not
1.6 em, when the slide's text gains at least two steps (0.1) by it: the
table is then readable beside them. Where the text gains nothing, they keep
their size. They are set at 1.3 em too on any slide whose text would else
be under factor 1. A unit in a formula step ("9.32 °C") is set in the
formula's face at its size.

Word spaces: the slides are set with `text-rendering: geometricPrecision`.
Without it Chromium on Linux paints each letter at a whole pixel; at the
fitted sizes the letters then spread and a word space closes ("Whatit
does" in the screenshots of 31 Dec 2026). The check measures the word
spaces in the picture of each slide and fails one painted at under 0.3 of
its width, and any slide not set this way.

A caption under the content does not end on a word or two: when its last
line is under a quarter of its width and one step smaller sets the caption
in a line less, the slide takes that step (never under factor 1). The
answer of a quick check and a card's line of text that runs onto a second
line by a word or two are treated the same way, up to two steps. A table
in a card stays inside the card's padding; a table wider than that room
does not fit. The pages of a glossary start under the title, without the
share of free height the other slides put above their content.

A table whose heading row is empty (`| | |`) is drawn without that row and
its rule. On a machine-check slide the tool has a line of its own under the
question, and the date and "code ran" share the next.

Columns: a card or a cell that hangs out of its grid at the right (a formula
wider than its column of `grid-2`) does not fit, so the text is reduced
until the grid holds it. Every column of a `table-compact` table may
wrap (in the 2026 look only the first and the last do). A figure beside text
fills the height when its grid carries `fig-fill` on a `class: fill` slide;
the text cell is then fitted on its own. The figure's box takes the height
of the row, which is the size `scripts/measure-figures.mjs` records for
`figures/src/sizes.json`; a figure drawn for another box starts at the top
of its box. A card beside a figure or a formula is as tall as its content;
cards beside cards keep one height. When no column of such a row reaches the
row's bottom, the columns are set lower by the same 42 % of the free height.

A label heading that starts with a pictogram ("💻 zsh · Git Bash") loses the
pictogram and its space on a computer without a colour emoji face, where it
would be an empty gap.

The fit runs when a slide is put into the page, when a picture or a font
arrives and when the content changes its size. `scripts/check-slides.mjs`
measures the fitted slide, and for these decks also fails content that lies
in the slide's padding, a column that ends under or beside its grid (a card
on the caption below it) and a line of code longer than its block. In the browser console,
`__courseFit.why(12)` lists what stops slide 12 from being one step larger.
There is no per-slide override. When a slide reads badly at its factor,
change the slide: fewer rows, a shorter cell.

### Typefaces

Lecture Sans and Lecture Mono are IBM Plex Sans and IBM Plex Mono (SIL Open
Font License 1.1, `styles/fonts/OFL-IBMPlex.txt`), cut to the characters the
course uses and renamed, as the licence asks of a changed font.
`styles/fonts/make-lecture-fonts.py` builds them from the packages
`@ibm/plex-sans` 2.0.0 and `@ibm/plex-mono` 2.5.0 and writes
`styles/fonts-2027-faces.css`. Plex has no superscript plus, minus or n; the
script draws them from the plus, minus and n of the next heavier weight, at
the size and height of Plex's own superscript zero. Greek and mathematical signs Plex lacks come from the two
`signs-*.woff2` files (a cut of Noto Sans, `OFL-NotoSigns.txt`), declared
under the same family name in `styles/fonts-2027-signs.css`, one rule per
weight and style, each with the same single weight as a rule of the letters.
(With a weight range there, `font-weight: 400 700`, Chromium matched only the
two sign files and drew every letter in the computer's own font; found on
31 Dec 2026.) `scripts/check-fonts.mjs`, a step of `pnpm qa`, asks the browser
which file drew the text and fails when it is a font of the computer. Figures
and the plots of demos keep Figure Serif.

### Colours

| Token | Value | Used for | Contrast on the ground |
|---|---|---|---|
| `--bg` | `#0a0c10` | the slide | |
| `--fg` | `#f6f8fa` | text | 18 : 1 |
| `--fg-2` | `#d5dbe3` | captions, labels of demos | 14 : 1 |
| `--dim` | `#9ca7b6` | table headings, axis labels | 8 : 1 |
| `--accent` | `#7dd3fc` | the answer of a quick check, the chosen button, the axis, the text of a section slide | 11.7 : 1 |
| `--hair`, `--hair-strong` | `#2b323e`, `#4c5666` | lines | |
| `--surface`, `--surface-2` | `#141922`, `#1f2633` | cards and code; buttons and code chips | |

On a card (`--surface`) the same texts have 16.5, 12.6, 7.2 and 10.6 : 1.
Lines and surfaces are
solid colours, since a projector in a lit room does not show white at 2 %
opacity. The series colours `--c1` to `--c6`, `--warn` and
`--ok` are those of `styles/tokens.css` and `figures/src/style.py`: the
committed figures carry them.

The one item a slide reads out (a marked bin, pull, group, outlier, row or
word) is drawn in `--mark`: mint, the value of `--c3` (`--demo-mark` in a
demo, `style.MARK` in a figure). `--accent` has the value of `--c1`, the
first series colour, so a mark in the accent would not show on a blue
series; it stays for the deck's own furniture and the thing discussed in
the text. The mark is for one item among like items that are drawn plain
or in a series colour: one bin of a histogram, one hour of a month, two
fields of ten, one cell of a table, the squares left over. A whole series
(the expected curve beside the counts, one stream beside another) keeps its
series colour, and so does the one object a diagram is about (the box of a
box plot, the bill being measured). On a slide that marks an item no series
is mint. The other series
colours tell series apart inside one figure or demo and carry no meaning
across the course; `--c6` is used last and never beside `--warn`.

### The lecture's axis

A thin axis at the foot of a content slide has one tick per slide and a
longer one where a part begins (`layout: section`); the part being taught is
drawn in the accent, up to the present slide. A section slide is dark with
its text in the accent: the part's title, one line under it, and the same
axis with the names of the parts. Its two colours are the tokens
`--section-ground` and `--section-ink` in `styles/course-2027.css`; with
`var(--accent)` and `var(--ink)` the slide is a light field with dark text,
which glares in a dimmed room after a run of dark slides. The cover shows
the 14 lectures on that axis.

### presentation-style v0.1.3

`presentation-style` (presentation_tools, tag `style-v0.1.3`) makes slide
CSS, the figure look, matplotlib styles and a 3D palette from one tokens
file. It was evaluated for these decks on 31 December 2026 and not adopted,
for three reasons:

1. Its `tokens.json` holds the values the course had before this look. A
   changed colour there is a new major version of the package: a release and
   a tag in another repository.
2. Adopting it adds a dependency to `package.json` and `pnpm-lock.yaml`, and
   its theme takes the cover from each deck's headmatter, where the course
   takes it from `decks.json`.
3. The figures' colours stay in `figures/src/style.py` either way.

Taken from it: the two `signs-*.woff2` files and `color-scheme: dark`. The
token names here are the package's, so a later move is a change of values.

## Directory Structure

```
theme/
├── README.md                 # This file
├── mermaid-config.md        # Mermaid diagram configuration reference
├── layoutHelper.ts          # Layout helper utilities
├── package.json             # Theme package configuration
├── layouts/                 # Custom slide layouts
├── setup/monaco.ts          # Runner editor type size (merged with the deck's setup)
└── styles/
    ├── index.ts             # Style imports (entry point)
    ├── layouts.css          # Layout-specific styles
    ├── custom-slides.css    # Main custom slide styles (cards, grids, etc.)
    └── mermaid-styles.css   # Mermaid diagram styles
```

## Deck defaults (`package.json`)

`slidev.defaults` holds the settings every deck shares: the fonts (bundled,
provider `none`), the tab title `%s · Best Research and Data Analysis Practices
from CERN` (`%s` is the deck's title from `decks.json`), the tab icon
`../public/favicon.svg`, a countdown timer in presenter mode (`timer:
countdown`; each deck's `duration` is written into its entry by
`scripts/gen-entries.mjs`), and the slide change `transition: fade` (0.25 s on
the landing's ease; the rule is in `styles/animations.css`). They sit here rather than in the generated entries
because every key of an entry's headmatter also lands in the frontmatter of
every slide of the deck's first lecture.

## Type sizes

On the 980 × 552 slide (10 Nov 2026, for the projector and phones): card text
16 px (`--card-text` in `styles/custom-slides.css`; card titles 1.12 ×, compact
tables 0.94 ×), code 14 px on 21 px lines (`styles/code.css`), the Monaco
runner 13 px on 20 px lines (`setup/monaco.ts`, merged by Slidev with the
deck's own `setup/monaco.ts`) and its output the same (`styles/monaco.css`).
The slide-level scale (h1 36 px, body 17.6 px) is in `styles/layouts.css`.

## Usage

### Cards

Cards are styled containers for content. See `styles/custom-slides.css` for full documentation.

```html
<div class="card card-primary pad-tight">
  <h2>Title</h2>
  <div class="card-content">Content here</div>
</div>
```

**Available card types:**
- `card-primary` - Blue theme
- `card-secondary` - Secondary blue
- `card-accent` - Teal/cyan accent
- `card-success` - Green theme
- `card-warning` - Orange/yellow theme
- `card-info` - Light blue theme

**Padding modifiers:**
- `pad-tight` - Minimal padding (0.8rem 1rem)
- `pad-snug` - Snug padding (0.8rem 1.2rem)
- `pad-compact` - Very compact (0.7rem 0.9rem)
- `pad-balanced` - Balanced padding (0.9rem 1.1rem)

### Grids

```html
<div class="grid-2 gap-md">
  <div class="card card-primary">Column 1</div>
  <div class="card card-secondary">Column 2</div>
</div>
```

**Grid types:**
- `grid-2` (2 columns)
- `grid-3` (3 columns)
- `grid-auto` (single column)
- `grid-2-large` (2 columns with large 3rem gap)
- `stack-tight` (vertical stack with tight gap - useful for lists of cards)

### Mermaid Diagrams

For Mermaid diagrams, refer to `mermaid-config.md` for:
- Standard theme configuration
- Common classDef styles
- Color palette reference
- Usage guidelines

The init block can be simplified to a single line for cleaner code.

### Spacing Utilities

- **Margin top:** `mt-xs`, `mt-sm`, `mt-md`, `mt-lg`, `mt-xl`, `mt-xxl`
- **Margin bottom:** `mb-sm`, `mb-md`, `mb-lg`
- **Gap:** `gap-tight`, `gap-md` (used with grids)

### Dice/Number Boxes

For displaying colored numbered boxes (like dice or sample spaces):

```html
<div class="dice-grid">
  <div class="dice-box dice-box-primary">1</div>
  <div class="dice-box dice-box-success">2</div>
  <div class="dice-box dice-box-info">3</div>
</div>
<div class="caption-text">Explanatory text below</div>
```

**Available colors:** `dice-box-primary`, `dice-box-success`, `dice-box-info`, `dice-box-warning`, `dice-box-accent`

### Typography

- **Size:** `text-sm`, `text-base`, `text-md`, `text-lg`
- **Special:** `text-tight`, `text-xl-strong`, `mono-strong`, `meta-caption`, `note-text`, `caption-text`

## Customization

### Changing Colors

Edit CSS variables in `styles/custom-slides.css`:

```css
:root {
  --color-primary: #031633;
  --color-accent: #042f4e;
  /* ... */
}
```

### Changing Mermaid Theme

Edit the init block in your mermaid diagrams, or reference the standard config in `mermaid-config.md`.

## Best Practices

1. **Keep slides clean** - Use semantic classes instead of inline styles
2. **Use padding modifiers** - Prevent content overflow with `pad-tight`
3. **Reference configs** - Copy from `mermaid-config.md` for consistency
4. **Maintain hierarchy** - Use appropriate card types for visual importance
5. **Test responsiveness** - Check slides at different viewport sizes

## File Organization

- **Styles are modular** - Each CSS file has a specific purpose
- **Configuration is separate** - Mermaid config lives in its own file
- **Documentation inline** - Check CSS files for detailed usage comments

## Contributing

When adding new styles:
1. Add to appropriate CSS file (or create new one if needed)
2. Update `styles/index.ts` to import new stylesheets
3. Document usage in CSS comments
4. Update this README if adding new patterns
