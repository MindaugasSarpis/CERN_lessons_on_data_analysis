# Rolling out the darker blue

Prepared on `r27-s2-blue`; not run on any shared branch. It waits for the owner's word after he has seen `A-final.png`.

## The step

On the branch that takes the colour, with a clean working tree:

```bash
export PATH=~/micromamba/envs/outreach_talks/bin:$PATH
render-slot scripts/roll-accent.sh '#59aaf8' --c4 '#7dd3fc' --c5 '#a84af1' --fn '#7dd3fc'
```

It needs these commits of `r27-s2-blue` first (all leave the colour as it is): the accent read from its token in the theme's styles and the workbook stylesheet, `scripts/set-accent.mjs`, `scripts/roll-accent.sh`, and `figures/src/hardware.py` (the FPGA diagram of Lecture 13 takes the accent from the token).

What it does:

1. `scripts/set-accent.mjs` writes `--accent`, `--c1`, `--c4`, `--c5` in `theme/styles/tokens.css`, the accent's copies in `setup/mermaid.ts`, `setup/shiki.ts`, `scripts/gen-landing.mjs`, `public/favicon.svg` and the workbook's `stylesheets/course.css`, and the function colour in `setup/shiki.ts`.
2. `figures/src/palette_check.py` must pass; if not, the tree is put back and the script stops.
3. The 2027 figure families (`p01` to `p14`, `p07b`) and `hardware` are drawn with `~/micromamba/envs/figures/bin/python`. Of `hardware` only `viz_hardware_fpga.svg` is kept, the one a 2027 deck shows.
4. It prints the counts and commits nothing.

## Expected result

From the trial run of 1 January 2027 (50 s, then put back):

| | |
|--|--|
| palette check | passed |
| files other than figures | 6 (18 lines each way) |
| figures changed | 266: the 265 of the trial run and `viz_hardware_fpga.svg` |
| 2027 figures that still hold `#7dd3fc` | 60, the ones that use the fourth series colour |
| bitmaps in the changed figures | 0 |

Per family in the trial run: p01 16, p02 36, p03 3, p04 7, p05 15, p06 25, p07 63, p08 17, p09 12, p10 17, p11 10, p12 5, p13 20, p14 19.

## Lecture 6 changes size too

41 figures of Lecture 6 (`viz_p07_*`) change on any redraw, with the colours untouched: `figures/src/sizes.json` was measured again on 31 December, after those figures were drawn. The rollout therefore also gives them their measured sizes. Deck `06-data-visualisation` needs its own look after the rollout (overflow gate and a contact sheet), or those 41 are redrawn and checked in a commit of their own before the colour.

## After the step

1. `git diff --stat`; open a few figures of each family.
2. By hand: the contrast table in `lectures/content/theme/README.md` and the colours named in `theme/mermaid-config.md`.
3. Gates, in the background, one call each through `render-slot`:
   - `pnpm qa --only 06-data-visualisation` (the size changes) and `pnpm qa --only 10-a-signal-on-a-background` (the sample deck). The colour changes no layout, so the other decks need the fidelity, style and fonts checks only, which `pnpm qa --only <slug>` runs per deck; a full `pnpm qa` once before anything goes to `main`.
   - `cd lectures/workbook && mkdocs build --strict`.
4. A contact sheet of the 14 views of `A-final.md` from the real build, compared with `A-final.png`, plus Lecture 13's FPGA slide.
5. One commit for the tokens and copies, one for the figures.

## The look file

`lectures/content/looks/blue-a.json` holds the same four values in the toolkit's look format (accent, c4, c5, code function), for the session that builds named looks. `blue-b.json` to `blue-d.json` are the candidates that were not picked; they can be deleted at rollout.

## Not part of this

Nothing goes to `main`, nothing is deployed. The 2026 edition, the report page and the student projects page keep their cyan.
