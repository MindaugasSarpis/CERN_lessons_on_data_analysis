# Plan: one style package and a 2D interactive engine in presentation_tools

Date: 8 December 2026. Status: a plan, not started. The lecturer has not yet
confirmed scheduling; Home keeps it for the break.

## What the lecturer said (8 Dec 2026)

- "Do we have an engine for interactive slides? And visualizations?"
- "Also style file which is uniform, academic, not sloppy"
- "Maybe this should be with presentation tools. It works for keynotes,
  lectures and some of it for scientific talks even"

## Where things stand in the course repo

- **3D has an engine**: `slidev-addon-explain3d` (toolkit, `packages/explain3d`),
  pinned by the course at v0.12.1. Scenes are data; the engine draws SVG,
  turns, drags, syncs presenter and audience, and has golden-SVG tests.
  `DescentValley.vue` and `PeakValley.vue` reuse its engine modules.
- **2D has no engine**: 31 components in `lectures/content/components/`, about
  18 000 lines, 350–900 lines each. Each writes its own axes, ticks, log
  scales, sliders, buttons, readouts and data loading. The presenter ↔
  audience sync (BroadcastChannel) is copied into 21 of them.
- **The look is defined in five places** that only partly agree:
  `theme/styles/tokens.css` (colours), `theme/styles/layouts.css` (heading
  scale), `components/figure-look/figure-look.css` (demo plots),
  `figures/src/style.py` (static figures), explain3d's `engine/palette.js`.
  Controls differ between demos (pill or rectangular buttons, uppercase
  labels, number formats).
- A theme rule broke one demo on 7 Dec (`.fig-fill > div` forced
  `flex-direction: column` on PairSum's control row): a shared layout
  contract would have caught it.

## What to build, in presentation_tools (worktree, never the main checkout)

1. **Style package** (`packages/style` or similar)
   - One source, `tokens.json`: colours with their roles (accent = the thing
     discussed, warn = failure, dim = reference), fonts (sans for text, STIX
     for figures and maths), the type scale, line widths, tick lengths,
     spacing.
   - Generated from it: CSS variables for Slidev themes, Python constants for
     matplotlib (`style.py`), the explain3d palette.
   - Three profiles on one base: **lecture** (dense, numbers on the slide),
     **keynote** (large type, few words, full-bleed figures), **scientific
     talk** (the physics-paper figure look, compact axes).
   - One controls stylesheet: slider, button row, readout table; plain,
     rectangular, no glass or glow.
2. **2D interactive engine** (beside `explain3d`)
   - Axes with linear and log scales, ticks, the figure look.
   - Marks: points with error bars, lines, histograms, bands, annotations.
   - Controls: slider, button row, readout; pointer drag on a plot.
   - Presenter ↔ audience sync written once; pause when the slide is not
     active; a layout contract for `class: fill` slides.
   - Golden SVGs and a headless smoke test, as explain3d has.
   - Target: a new demo is 100–200 lines declaring data, marks and controls.
3. **Lint** (`style-lint`, runnable from any deck's QA): colours that are not
   tokens, one-off font sizes, emoji, extra card variants, a hyphen used as a
   minus sign, missing space before a unit.
4. **Style guide** (`docs/style.md`): numbers (− U+2212, thin space in
   thousands, space before units), axis labels as "quantity (unit)", captions
   as one plain sentence, titles that name what the slide shows, when colour
   may carry meaning.

## Migration of the course (first client)

- Pin the release as for explain3d; move the 31 demos one at a time, with
  `pnpm review <deck> --since <ref>` screenshots before and after.
- Start with Lecture 9's sixteen demos (the newest, the most alike):
  MemoryScale, PairSum, AmdahlLaw, TriggerCut, MissSquares, SecantTangent,
  DescentSteps, DescentValley, LineDescent, PeakValley, FitLine, SlopeChi2,
  LeaveOneOut, PolyDegree, MoreYears, StaleChain.
- Then replace the five style sources by the generated files, and add the
  lint to `pnpm qa`.

## Size and order

A few days of toolkit work. Order: tokens and generated outputs; controls
stylesheet; the 2D engine with two demos ported as proof (DescentSteps,
SlopeChi2); lint; the guide; then the course migration deck by deck.

## Open questions for the lecturer

- Profiles: are lecture, keynote and scientific talk the right three?
- Should the talks in `outreach_talks` move to the style package in the same
  pass, or after the course?
