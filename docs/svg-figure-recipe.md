# SVG Diagram Recipe

Reusable template + palette for hand-built SVG figures that match the deck's dark, glass-card aesthetic. Used by `data_types.svg`. (`git_flow.svg` and the other Lecture 6 diagrams are drawn by `figures/src/git.py` since 27 Oct 2026: a hand-built SVG with live text falls back to a system font inside `<img>`, while the matplotlib pipeline embeds Space Grotesk as outlines.)

## Scripted figures and diagrams (2027 edition)

A new figure is scripted, not hand-built: the module `style` of
presentation-style (`node_modules/presentation-style/mpl/style.py`; README,
"Figures") is the one source of its look, and a family is a module of
`figures/src/` listed in `figures/src/families.json`. To write its SVGs, in
the micromamba environment `figures`, which the command takes by itself:

```bash
pnpm figures --only <family>
```

Colours are taken from `style`, never typed: the build recolours the
committed SVG when the look changes one.

- **Plots**: a 2027 family `pNN` is the module `figures/src/pNN_figures.py`,
  makes `viz_pNN_<name>.svg` and reads `lectures/content/data2027/`.
  Colours: `style.C1` … `style.C6` (the tokens `--c1` … `--c6`), `style.WARN`
  for a failure, `style.OK` for a check that passed, `style.DIM` for
  reference lines. No title inside a figure: `style.panel_label(ax, text)`
  is the only text above an axes, and `style.save()` refuses a suptitle or
  any other axes title. Numbers as the slides write them: `style.signed`,
  `style.pm`, `style.thousands`.
- **One picture per notion**: `figures/src/explainers.py` draws the error
  bar, the miss and the pull, the derivative as a slope, the map of a
  surface, the areas of a Gaussian (and names the ones still to build). A
  deck calls the function with its own numbers; it does not redraw the
  notion.
- **Diagrams** (boxes and arrows: Git, chains, hardware blocks):
  `fig, ax = style.diagram(w, h)` in slide pixels, then `style.dbox`,
  `style.darrow`, `style.dtext`, `style.dcode`. Face: Space Grotesk, with
  Space Mono for code; text of 16 px is the slide's card text. Accent for
  what a step adds or moves, `WARN` for a failure, a dashed box for a place
  still empty.
- Sizes: `explainers.SIDE` (6.2 × 4.3 in, a plot beside its caption),
  `WIDE` (9.4 × 3.5, the full width under a title and a caption), `FULL`
  (10.9 × 6.1, a slide of its own); `pnpm exec course figures measure
  --only <slug>` then records the exact box in `figures/src/sizes.json`.

The rest of this page is the older recipe for hand-built SVG, in the colours
of 2026: a look does not change them.

## Canvas

- `viewBox="0 0 1600 900"` for full-slide diagrams (16:9). Use `1600 x 1100` when you need a taller layout.
- Slides embed via `layout: image` + `backgroundSize: contain`.

## Palette (semantic)

Close to the `card-*` classes of the theme:

| Role        | Accent (stroke/title) | Fill-top    | Fill-bot    |
|-------------|-----------------------|-------------|-------------|
| primary     | `#38bdf8` (sky)       | `#1e293b`   | `#0f172a`   |
| secondary   | `#f59e0b` (amber)     | `#78350f`   | `#1c1917`   |
| success     | `#10b981` (emerald)   | `#064e3b`   | `#0b1220`   |
| info        | `#60a5fa` (blue)      | `#1e3a8a`   | `#0f172a`   |
| accent      | `#c084fc` (violet)    | `#581c87`   | `#1e1b4b`   |
| warning     | `#eab308` (yellow)    | `#78350f`   | `#1c1917`   |
| neutral/muted | `#94a3b8` (slate)   | `#0b1220`   | `#0b1220`   |

Text colors: titles `#f1f5f9`, body `#e2e8f0`, subtle `#94a3b8`, faint `#64748b`.

## Drop-in `<defs>`

```xml
<defs>
  <!-- one gradient per semantic color you use -->
  <linearGradient id="gPrimary" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%"   stop-color="#1e293b" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="#0f172a" stop-opacity="0.9"/>
  </linearGradient>
  <!-- repeat for gSecondary, gAccent, gSuccess, gInfo, gWarning -->

  <!-- soft drop shadow used on every card -->
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="4"/>
    <feOffset dx="0" dy="3"/>
    <feComponentTransfer><feFuncA type="linear" slope="0.35"/></feComponentTransfer>
    <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>

  <!-- explicit per-color arrowheads (DO NOT use context-stroke — poor renderer support) -->
  <marker id="arrAmber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="#f59e0b"/>
  </marker>
  <!-- repeat: arrGreen #10b981, arrPurple #c084fc, arrBlue #60a5fa, arrGray #94a3b8 -->
  <!-- for two-headed arrows, add an `-S` variant with refX="1" -->

  <style>
    .card-title { font-size: 22px; font-weight: 700; text-anchor: middle; }
    .card-sub   { font-size: 14px; fill: #94a3b8; text-anchor: middle; }
    .cmd        { font-family: 'JetBrains Mono','Fira Code',monospace; font-weight: 600; }
  </style>
</defs>
```

Set the root `<svg>` font: `font-family="'Inter','Helvetica Neue',Arial,sans-serif"`.

## Building blocks

### Glass card (node / container)

```xml
<g filter="url(#soft)">
  <rect x="X" y="Y" width="W" height="H" rx="16"
        fill="url(#gPrimary)" stroke="#38bdf8" stroke-width="2"/>
</g>
<text x="X+W/2" y="Y+36" class="card-title" fill="#38bdf8">📊 Title</text>
<text x="X+W/2" y="Y+60" class="card-sub">one-line caption</text>
```

- `rx="16"` for large cards, `rx="10–12"` for small leaves.
- Put the `<rect>` inside a `<g filter="url(#soft)">` so only the shape casts the shadow (not text).

### Leaf / code chip

Small rect, no shadow, mono font:

```xml
<rect x="X" y="Y" width="W" height="70" rx="10" fill="#0b1220" stroke="#334155" stroke-width="1.5"/>
<text x="X+20" y="Y+30" font-size="18" fill="#e2e8f0" class="cmd">📄 file1.txt</text>
<text x="X+20" y="Y+52" font-size="13" fill="#64748b">status</text>
```

### Arrows

- Solid forward promotion: `stroke-width="3"`, semantic accent color, `marker-end="url(#arrGreen)"`.
- Dashed for inspect/undo: `stroke-dasharray="5 4"`, `stroke="#94a3b8"`, `stroke-width="2"`.
- Two-headed (compare): `marker-start="url(#arrGrayS)" marker-end="url(#arrGray)"`.

### Connectors in hierarchies

Bezier curves between parent and child:

```xml
<path d="M Px Py Q Mx My Cx Cy" stroke="#f59e0b" stroke-width="2" fill="none" opacity="0.7"/>
```

Use `stroke-dasharray="3 4"` + `opacity="0.5"` for leaf-level (weaker) connectors.

## Layout conventions

- **Title**: `<text x="800" y="60" text-anchor="middle" font-size="36" font-weight="700" fill="#f1f5f9">`
- **Subtitle**: `font-size="18" fill="#94a3b8"` at `y="92"`.
- **Legend** (if needed): bottom-left, `x="70" y="1020"`, `font-size="13"`.
- Leave ~60 px top margin and ~40 px bottom margin so nothing gets clipped under slide chrome.

## Gotchas

- **`fill="context-stroke"` on markers is not portable.** Define one marker per color.
- **XML comments cannot contain `--`.** Write "cached" not `--cached`.
- **Emoji fonts differ per renderer.** Keep emojis, but don't rely on exact pixel-level alignment.
- Validate with `xmllint --noout path.svg` before committing.

## Using in a Slidev slide

```md
---
hideInToc: true
layout: image
image: /figures/your_diagram.svg
backgroundSize: contain
---
```

Or inline for small inserts:

```md
<img src="/figures/your_diagram.svg" class="w-full" />
```

## Existing diagrams as references

- `git_flow.svg` — 4-lane swim diagram, solid+dashed arrows (now drawn by `figures/src/git.py`).
- `data_types.svg` — hierarchy tree with colored branches and leaf chips.
