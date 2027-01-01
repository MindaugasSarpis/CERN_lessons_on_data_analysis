# Darker blue A with its full palette

1 January 2027, branch `r27-s2-blue`. The owner picked candidate A (`#59aaf8`) with option 1: the first series colour follows the accent and the fourth takes the former accent. Two more values had to move, because A is too close to them. Nothing here is rolled out: the branch holds the script and the notes, the colour in the tree is still `#7dd3fc`. The owner sees `A-final.png` first.

## What changes

| Token | Where it shows | Now | With A |
|--|--|--|--|
| `--accent`, `--c1` | titles, links, marks, the first series of every figure | `#7dd3fc` | `#59aaf8` |
| `--c4` | the fourth series of a figure | `#8a8cfe` violet | `#7dd3fc` (the former accent) |
| `--c5` | the fifth series of a figure | `#62b4e4` blue | `#a84af1` purple |
| code: functions | function names in code blocks | `#6cb6ff` | `#7dd3fc` |

Unchanged: `--c2` `#fb9584`, `--c3` `#8ff2b0`, `--c6` `#c79412`, `--warn`, `--ok`, `--dim`, `--fg`, the ground, the type, the layout.

Contrast of the new values on the slides' ground `#0a0c10` (front page `#050507` in brackets): accent 7.9 : 1 (8.3), `--c4` 11.7 (12.2), `--c5` 4.6 (4.8). Small text needs 4.5 : 1.

## Distances

`figures/src/palette_check.py` measures 100 × the OKLab distance of each pair after simulating each kind of colour vision. Floors: two series colours 9, a series colour and `--warn` 11, and `--ok` or `--dim` 8, and `--fg` 9. It judges normal, protan and deutan; tritan is printed. The full new palette passes (exit 0).

The pairs that involve a changed colour:

| Pair | normal | protan | deutan | tritan | floor |
|--|--|--|--|--|--|
| accent – c4 `#7dd3fc` | 12.0 | 12.0 | 12.5 | 9.8 | 9 |
| accent – c5 `#a84af1` | 22.9 | 18.6 | 12.9 | 21.8 | 9 |
| accent – c2 | 25.5 | 17.1 | 22.4 | 27.2 | 9 |
| accent – c3 | 25.9 | 25.2 | 25.9 | 16.2 | 9 |
| accent – c6 | 27.8 | 27.0 | 27.6 | 23.0 | 9 |
| accent – warn | 32.3 | 28.8 | 33.3 | 24.3 | 11 |
| accent – ok | 16.4 | 15.3 | 14.5 | 7.8 | 8 |
| accent – dim | 12.3 | 12.2 | 11.9 | 11.2 | 8 |
| accent – fg | 28.2 | 24.6 | 29.4 | 27.1 | 9 |
| c4 – c2 | 23.1 | 18.3 | 16.1 | 28.5 | 9 |
| c4 – c3 | 15.6 | 15.0 | 14.9 | 6.9 | 9 |
| c4 – c5 | 32.1 | 30.6 | 25.4 | 29.1 | 9 |
| c4 – c6 | 26.6 | 28.2 | 25.0 | 26.4 | 9 |
| c4 – warn | 25.5 | 24.0 | 25.0 | 22.9 | 11 |
| c4 – ok | 10.9 | 8.5 | 8.0 | 3.2 | 8 |
| c4 – dim | 17.4 | 18.7 | 16.0 | 18.5 | 8 |
| c4 – fg | 17.1 | 12.6 | 16.9 | 19.3 | 9 |
| c5 – c2 | 30.6 | 28.4 | 32.5 | 18.9 | 9 |
| c5 – c3 | 45.3 | 42.9 | 37.9 | 33.1 | 9 |
| c5 – c6 | 36.5 | 35.0 | 34.7 | 13.3 | 9 |
| c5 – warn | 44.1 | 42.5 | 43.5 | 23.6 | 11 |
| c5 – ok | 37.6 | 32.6 | 26.1 | 28.1 | 8 |
| c5 – dim | 23.3 | 20.6 | 18.6 | 11.7 | 8 |
| c5 – fg | 43.0 | 43.1 | 42.1 | 37.5 | 9 |

The protan distance between A and the new c4 is 12.0 (floor 9).

Three numbers to know:

- c4 – ok is at the floor for deutan readers (8.0) and 3.2 for tritan. These are the same two colours as the accent and `--ok` today, so the pair is as it was; it only moved from "accent" to "fourth series".
- c4 – c3 is 6.9 for tritan readers (not judged). Also the same two colours as c1 – c3 today.
- accent – ok is 7.8 for tritan readers (not judged); 14.5 or more for the three judged kinds.

## The fifth series colour

With A as the first colour, today's `--c5` `#62b4e4` is 4.5 away from it (floor 9). A search over the OKLCH space (in gamut, at least 4.5 : 1 on `#0a0c10`) gave 79 545 candidates; 6 734 pass the check, 5 295 of them for tritan readers too.

Chosen: purple `#a84af1`. Every pair is at least 3.7 above its floor for all four kinds of vision. With it the six series colours are six hue families: blue, coral, mint, cyan, purple, ochre.

A blue works as well: steel blue `#5578c1` passes with 4.0 to spare (to the accent 14.5, 15.4, 14.0, 15.4; to `--dim` 13.1, 12.0, 14.2, 12.0). It was not chosen because three of the six colours would then be blues (accent, cyan, steel), and three blues in one figure read as an ordered scale, which a set of categories is not.

Others that pass: `#ab40fa` (purple, more vivid, 4.2 to spare), indigo `#636beb` (4.0 to spare; to the accent 15.9, 16.8, 14.8, 14.9). Teal falls next to `--ok` (best 1.8 to spare) and amber next to `--warn` and `--c6`.

`--c5` is used by 10 figures of the 2027 decks, `--c4` by 60; one figure uses both (`viz_p07_palette_qualitative.svg`, Lecture 6 slide 41).

## The code colour of functions

Today's `#6cb6ff` is 3.9 from A (3.7 protan, 4.0 deutan, 3.0 tritan), and the accent paints operators, headings, links and the cursor in code. Functions take the former accent `#7dd3fc`. Its distances to the other code colours, with today's function colour against today's accent in brackets:

| To | normal | protan | deutan | tritan |
|--|--|--|--|--|
| accent | 12.0 [8.4] | 12.0 [8.4] | 12.5 [8.6] | 9.8 [6.8] |
| text `#e6ebf1` | 14.4 [21.6] | 9.9 [18.2] | 14.0 [22.6] | 16.8 [21.8] |
| comment `#a9b6c5` | 9.6 [10.4] | 9.4 [8.5] | 7.7 [10.5] | 11.8 [10.4] |
| keyword `#c4a7ff` | 13.6 [11.0] | 9.5 [1.1] | 4.8 [3.8] | 14.3 [13.6] |
| string `#9fdc6c` | 19.8 [25.4] | 19.7 [24.4] | 19.3 [25.1] | 8.1 [11.1] |
| number `#ffa261` | 24.1 [26.6] | 20.8 [21.4] | 20.2 [25.2] | 27.1 [26.4] |

Functions move closer to plain text and further from the accent and from keywords. Functions and keywords stay close for deutan readers (4.8, today 3.8); the palette check does not cover code colours.

## The sheet

`A-final.png` (2578 × 2972): the old and the new swatches, then 14 views, today's palette on the left and A's on the right.

| View | Deck, slide |
|--|--|
| cover, section slide, text slide, demo, figure, data card with a link, quick check, formula | Lecture 10: 1, 5, 51, 22, 11, 3, 15, 21 |
| figure with colours 1 to 5 | Lecture 6, slide 41 |
| figure with colours 1 to 4 | Lecture 7, slide 5 |
| figure with colours 1, 2, 5, 6 | Lecture 6, slide 77 |
| figure with colours 1 to 4 | Lecture 10, slide 33 |
| code | Lecture 4, slide 41 |
| front page | 2027 list |

The two Lecture 6 figures are also larger on the right. That is not the colour: the figure sizes of that lecture were measured again on 31 December after its figures were drawn, and any redraw applies them (see `rollout.md`).

The sheet came from a trial run of the rollout in the working tree (then put back): palette check passed, 6 files and 265 figures changed. The FPGA diagram of Lecture 13 (`viz_hardware_fpga.svg`) was not in that run; it follows the accent since the commit after it and is not on the sheet.

## What the token does not reach

- The front page's 3D scene tint (`landing/src/shaders/passes.glsl.js`, `vec3(0.30, 0.55, 0.72)`): a dimmed blue of its own, not the accent. Left as it is.
- `scripts/gen-review.mjs` (the report page) and `scripts/build-ff2026.py` (the student projects page) type `#7dd3fc` themselves. Both pages belong to 2026 and stay cyan.
- The figures of the 2026 decks (335 SVGs) and their modules (`git.py`, `lasting.py`, `lifecycle.py`, `gallery.py`): the 2026 edition is served from its archive.
- `theme/README.md` and `theme/mermaid-config.md` name the old values in their tables: to be edited by hand at rollout.
