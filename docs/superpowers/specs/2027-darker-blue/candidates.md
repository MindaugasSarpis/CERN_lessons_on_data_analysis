# A darker blue for the 2027 theme: four candidates

1 January 2027, branch `r27-s2-blue` (from `blocks-2027` after the lecture axis was removed). The owner: "I want dark theme like this but also a darker blue." Nothing is merged or deployed; the owner picks from the sheets.

Only the accent changes: the token `--accent` and the first series colour `--c1`, which has its value. The ground, the type and the layout are as they are.

## The candidates

| | Colour | On the slides' ground `#0a0c10` | On the front page's ground `#050507` |
|--|--|--|--|
| now | `#7dd3fc` | 11.7 : 1 | 12.2 : 1 |
| A | `#59aaf8` | 7.9 : 1 | 8.3 : 1 |
| B | `#4696f8` | 6.5 : 1 | 6.8 : 1 |
| C | `#3786f6` | 5.5 : 1 | 5.7 : 1 |
| D | `#3378f5` | 4.8 : 1 | 5.0 : 1 |

Small text needs 4.5 : 1 and a thin rule 3 : 1; all four pass on both grounds. D is the darkest blue that keeps 4.5 : 1 on the slides: a deeper one would be unreadable as small text. Dark text on an accent fill (a chosen button) has the same ratios.

The 2027 slides stand on `#0a0c10` (`html.course-2027`); `#050507` is the front page's ground.

## The sheets

`Downloads\r27-s2\darker-blue\`: one sheet per colour (`0-now-…`, `A-…` to `D-…`) and `side-by-side.png` (a row per slide, a column per colour). Each shows the same nine views of Lecture 10 and the 2027 front page:

| View | Where the accent shows |
|--|--|
| cover (slide 1) | the lecture number and its mark on the strip of 14 |
| section slide (5) | the title and the sentence under it, both in the accent |
| text slide (51) | none: a check that nothing else moved |
| demo (22, three presses) | the window's label and fill, the z curve, the large value |
| figure (11) | the signal window's fill and label |
| data card (3) | the link |
| quick check (15, answer open) | the answer |
| formula (21, last step) | the marked result |
| front page | the lecturer's name; further down, the block letters and the links |

The corner tags ("Demo", "Quick check") carry a short accent bar at the left.

## How the accent is set

`node scripts/set-accent.mjs '#3786f6'` writes the token and the three copies that cannot read a CSS variable. On this branch every stylesheet reads the token: the backdrop glows, the editor's hover and the links of rendered markdown were written as `rgba(125, 211, 252, …)` or `#7dd3fc` before.

What the token does not reach:

- **Figures.** 503 committed SVGs hold `#7dd3fc`. `figures/src/style.py` reads the token, so they are drawn again with `figures/src/build.py`; four figure modules (`git.py`, `lasting.py`, `lifecycle.py`, `gallery.py`) write the value themselves. For the sheets the value was replaced in Lecture 10's figure files, which gives the same picture as drawing them again.
- **The Mermaid and code themes** (`setup/mermaid.ts`, `setup/shiki.ts`), the front page's generator (`scripts/gen-landing.mjs`): the script writes them.
- **Not written by the script:** `public/favicon.svg`, the report page (`scripts/gen-review.mjs`), the student projects page (`scripts/build-ff2026.py`, frozen), one 2026 demo, one 2026 data file, two README tables.
- **The front page's 3D scene** has its own dim cyan in a shader (`landing/src/shaders/passes.glsl.js`). It stays as it is on the sheets, beside the darker accent.

## Two findings

**1. The fourth series colour.** The course's palette check (`figures/src/palette_check.py`, floor 9 between two series colours) fails for every darker blue: for a protan reader the new blue and the violet `--c4` `#8a8cfe` are 4.4 (A), 1.2 (B), 3.7 (C) and 7.6 (D) apart. Tested fix: `--c4` takes the former accent `#7dd3fc`. Then B, C and D pass every pair. The other way is to change `--accent` alone and leave `--c1` cyan: no figure is drawn again and the palette stays, but the figures' first series keeps the light cyan.

**2. Candidate A has two more neighbours.** It is 4.5 from the fifth series colour `#62b4e4` (floor 9; no replacement found among six tried) and 3.9 from the code colour of functions `#6cb6ff`, so operators and links in code would read as functions. B, C and D are clear of both (B 9.9 and 9.6; today's accent is 8.4 from the function colour).

## Risks

- A projector gives blue little light. D on a washed-out projector may lose the small accent text (the cover's lecture number, the corner tags); not tried on one.
- The section slide's title is large and reads in all four.

## Look files

`lectures/content/looks/blue-a.json` to `blue-d.json` hold the candidates in the toolkit's look format (`accent` and the `c4` change). Nothing reads them yet.
