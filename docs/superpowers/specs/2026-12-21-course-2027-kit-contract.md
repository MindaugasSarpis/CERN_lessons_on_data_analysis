# Course 2027: the kit contract

Date: 21 December 2026. Branch `ff2027`. The interfaces that the shared
pieces of the 2027 build (the demo kit, the slide forms, the registries,
the figure explainers) and every 2027 deck agree on. Written before the
pieces are built, so they can be built in parallel. Inputs: the build
design (`2026-12-17-course-2027-build-design.md`, "the design"), its
section 6, and the briefs in `2027-briefs/`. Where a brief and this file
disagree on an interface (a path, a prop name), this file holds; the
content (numbers, wording) stays the brief's.

## 1. Data

- The week's data script is `figures/src/data2027/pNN_<slug>.py`, run with
  `~/micromamba/envs/figures/bin/python -I`. Downloads go to
  `~/claude_sessions/data-cache/course2027/` (outside the repository); every
  source is checked against its recorded SHA-256.
- Output: `lectures/content/data2027/pNN*.json` (not `public/data/`, as the
  briefs say). These are bundled by Vite, so a deploy carries a content
  hash and a browser never shows old numbers.
- A component takes its data by a `src` prop naming the file without path
  or extension, `src="p10_yearly_means"`, and loads it with the kit's
  `useData(src)` (an `import.meta.glob('../../data2027/*.json')` with lazy
  imports, so a deck bundles only the files it uses). A component holds no
  data constants.
- `pNN.json` holds `name -> {value, unit, how[, source, quote]}`: every
  number the slides and notes print, for checking by hand.

## 2. Slide forms (components in `lectures/content/components/`)

### `<DataCard>`

```md
<DataCard id="ghcn-vilnius" deck="p10" />
```

Renders the five-row table of design 6.1, row 3, then one row of the file
verbatim in a code line, then its reading in `--dim` (one short line).
Rows, in this order and with these labels: **What**, **Who made it**,
**Address and licence**, **Columns and size**, **How it marks what it does
not know**. Reads `lectures/content/datasets.json`:

```json
{
  "ghcn-vilnius": {
    "name": "Daily weather of Vilnius",
    "common": {
      "maker": "...", "address": "https://...", "licence": "...",
      "size": "...", "mark": "...", "checked": "2026-12-17", "sha256": "..."
    },
    "decks": {
      "p10": {
        "what": "...", "columns_used": "...",
        "row_verbatim": "\"LH000026730\",\"2024-07-01\",...",
        "row_reading": "  226 = 22.6 °C"
      }
    }
  }
}
```

A deck's fields override nothing in `common`; a file shared by decks shows
the same maker, address, licence, size and mark in each. The table uses
`table-compact`; the address prints as a link; long verbatim rows scroll
horizontally inside their box, never overflow. Zero overflow at 980 × 552
with the slide title above it.

### `<QuickCheck>`

```md
---
---

# The Smallest S of Three **Values**

<QuickCheck>
<template #task>

Values 1, 2 and 6: the μ with the smallest S, and S there.

</template>
<template #answer>

3, the mean: 4 + 1 + 9 = 14 (at 2: 1 + 0 + 16 = 17).

</template>
</QuickCheck>
```

The task shows at once; the answer on the next click (one `v-click`,
counted by Slidev, so the clicker and both windows agree). Corner tag
"Quick check" (the component adds the class `quick-check` to its slide's
layout element, or draws the tag itself in the same place and style as the
other tags). One card, `card card-primary pad-compact`, task above a rule,
answer below.

### `<MachineCheck>`

```md
<MachineCheck
  asked="Is Vilnius getting warmer? Fit the yearly means."
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes"
  hand="+0.55 ± 0.11 °C per decade, 1991–2024 (34 years)"
  machine="+0.054 °C per decade, all years, no ±"
/>

<MachineCheck part="check" check="The same years by hand: the same slope? Its start year: named? Its ±: given, and from what?">

| Start | By hand | The machine |
|--|--|--|
| ... | ... | ... |

</MachineCheck>
```

`part="answer"` (default): a two-row table, rows "By hand" and "The
machine", columns "Result" and, for the machine row, a line under it with
the prompt as asked, the tool, the date and whether code ran. `part="check"`:
the slot (a table) and then the check line in the accent colour. Both carry
the corner tag "Machine check". The tool is named as it was run: what it
is, what it was told and given, how many sessions (workbook page `checks.md`,
"How the runs were made"); a committed file names no model version.

### Corner tags

One tag, bottom right, in the style of the existing `.live` tag
(`custom-slides.css`), set by the slide's frontmatter class:

| Class | Tag |
|--|--|
| `demo` | Demo |
| `room` | With the room |
| `live` | Live |
| `cern` | CERN |
| (from `<QuickCheck>`) | Quick check |
| (from `<MachineCheck>`) | Machine check |

A slide carries at most one tag.

### The cover

`layout: cover` with `title` and `aims: [tool-agnosticism, reproducibility]`
in the cover's frontmatter. The cover renders the aims as words (the four
aims of the course: tool-agnosticism, reproducibility, automation, efficient
work with data and files), and the term and week from the manifest
(`decks.json`: `"term": "Autumn 2027"`, the week from the deck's position).
No emoji badge, no "Inspired by" line.

## 3. The demo kit (`lectures/content/components/demo/`)

As the design's 6.4, with these names:

| File | What |
|--|--|
| `DemoFrame.vue` | slots `plot`, `controls`, `readout`; prop `instruction` (≤ 60 characters, `--dim`, at the foot); fills the space a `fig-fill` figure takes |
| `DemoSlider.vue` | label, min, max, step, `v-model`, the value printed by `fmt` |
| `DemoButtons.vue` | a row of buttons; `reset` always last |
| `DemoReadout.vue` | label–value rows in tabular figures |
| `useDemoSync.js` | `useDemoSync(name, initialState)` → a reactive state that presenter and audience share (Slidev's shared state), restored on re-entry; print, export and overview show the initial state |
| `useData.js` | `useData(src)` → a ref filled from `data2027/<src>.json` |
| `fmt.js` | `fmt(x, {digits, sig, sign, unit})`: U+2212, thin space from five digits up, four-digit numbers closed, never "−0", no space before %, one space before other units |
| `useAxis.js` | linear and log scales, ticks in, the sizes and fonts of `figure-look.css` |
| `rng.js` | a seeded generator (mulberry32) so a note can quote the numbers |

Rules: plots in Figure Serif, controls and diagram demos in the slides'
sans; colours only from tokens (`--accent`, `--warn`, `--ok`, `--dim`,
`--c1` … `--c6`); symbol labels as `notation.json` writes them; every
number shown is the number used; each component's header comment lists the
numbers it was checked against.

`scripts/check-demos.mjs [--only <slug>]` (Playwright, run under
`render-slot`): on every `class: demo` slide of a
`"style": 2027` deck, every slider at its minimum, middle and maximum and
every button once; fails on overflow, "NaN", "Infinity", a hyphen before a
digit in visible text, "−0", or an audience window that differs from the
presenter's; writes one screenshot per state to `.qa-demos/<slug>/`.

## 4. Registries

| File | Holds | Used by |
|--|--|--|
| `lectures/content/datasets.json` | section 2's `DataCard` entries, one per file, with each deck's fields | `DataCard`, the lecture pages |
| `lectures/content/notation.json` | the registry of design section 4: symbol, LaTeX, read as, meaning, first week, rule; plus `retired` | `check-style.mjs`, demo labels, the generated "Symbols" slide, the workbook page "Symbols" |
| `lectures/content/terms.json` | term, one-line meaning, first week, other names (design section 8) | the generated Glossary slides and the workbook's A–Z glossary |

A 2027 deck's glossary source stays `lectures/content/glossary/NN.md`
(`| Term | Meaning | First on |`), but its Meaning column is filled from
`terms.json` by the generator, so a term reads the same in every deck. The
"Symbols" slide follows the Glossary: the symbols this deck uses, in the
registry's words.

## 5. Static figures

`figures/src/style.py` stays the one source; `figures/src/explainers.py`
draws the one picture per notion of design 6.5, each a function taking the
deck's own numbers. 2027 figures are named `viz_pNN_<name>.svg` and made by
`figures/src/pNN_figures.py` (family `pNN`), reading the week's
`data2027/` JSON. Colours: `--c1` … `--c6` and `--warn` enter `tokens.css`
and `style.py` in the same commit.

## 6. Manifest

A 2027 deck's entry in `decks.json`:

```json
{"slug": "09-fitting-by-gradient-descent", "title": "Fitting by Gradient Descent",
 "block": "C", "srcs": ["09_Fitting_by_Gradient_Descent.md"], "optional": false,
 "draft": true, "style": 2027, "timing": "notes", "edition": 2027, "seminar": 9}
```

The 2026 decks keep their entries until P7 is built; then they move to an
archive prefix (design 11.1) and `"edition": 2026`.

## 7. Branches

The shared pieces are built on branches from `ff2027` in their own
worktrees and merged into `ff2027` by the session that owns `ff2027`:
`ff2027-kit` (demo kit, slide forms, corner tags, `check-demos.mjs`, the
P10 demos), `ff2027-reg` (registries, generators, the cover, the style
checker's 2027 rules, the style guide), `ff2027-fig` (`style.py`,
`explainers.py`, tokens, the P10 figures). Decks are written on `ff2027`.
