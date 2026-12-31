# A new look for the 2027 lectures: proposal

31 December 2026. Branch `r27-s2`. Nothing in the live decks is changed; the owner picks before any rollout.

The sample is one draft deck of 29 slides (`look-s2`, source `lectures/content/slides/98_Look_Proposal.md`), rebuilt from slides of Lectures 3, 7 and 10, plus five slides for the shared components. The folder `pairs/` holds each slide as it is now beside the new one; each picture names the lecture slide and what the new slide needs from the machine.

## What the look is

- **Ground and type.** Black `#020203`, the ground of the Tokyo talk (the toolkit's own token is `#050507`; one of the two should be chosen for all). One face for text and numbers, Space Grotesk, the face of the talks and of `presentation-style`. Code in the course's mono face. Plots keep their serif face.
- **One main thing per slide.** A small title at the top left (26 px on the 980 px slide). Under it one thing, large: a number (132 px) with its naming word in light blue, a line (24–34 px), a figure at full width, a table as large rows, a terminal, a formula, a demo. At most one caption line at the foot. The rest is in the speaker note.
- **Gone:** the scale at the foot with its labels and slide number, the corner tags ("Quick check", "Machine check", "Demo"), cards and boxes, borders round plots, grey chips behind inline code. The slide number can stay in the presenter view.
- **The lecture's own data behind covers and section slides:** twelve lines of the NASA log (Lecture 3), the 342 penguins (Lecture 7), the K⁻π⁺ mass spectrum with its error bars (Lecture 10). No stock pictures, no ornaments.
- **No amber.** The theme's orange warning colour (`#fbbf24`) is not in the look. A value that is wrong or missing takes the palette's coral (`#fb9584`), an answer or a mark its green; both come from the tokens, so every component follows in every deck.
- **Colours** are read from `presentation-style`'s `tokens.json` when the deck starts; none are copied into the course.

## Which toolkit parts

| Part | Tag | Used for |
|--|--|--|
| `presentation-style` | `style-v0.1.3` | colour tokens, the type faces |
| `slidev-addon-visuals` | `visuals-v0.13.0` | the scene `web` behind the log slide (sample slide 2) |
| `slidev-addon-explain3d` | `v0.12.1` (as pinned now) | 3D that draws as SVG: the penguins in three measures (slide 13), the χ² valley (slide 24) |
| `slidev-addon-stage` | `v1.0.0-rc.11` | only as a dependency of visuals; its kit gave the number and caption forms |

The pins are added on this branch only.

## Which parts are package changes

The owner, 31 Dec 2026: the toolkit is the plug-and-play solution and the course holds only content. So the look is designed as a named look of the toolkit, and a deck selects it by name: one key, `"look": "s2"`, in the deck list. The sample already works that way; its look files sit in the course only until the toolkit has them.

| Part of the look | In the sample | Goes to | Kind of change |
|--|--|--|--|
| Tokens: ground, number inks, hairlines, surface, type sizes, paddings, the warning colour set to the palette's coral | head of `look-s2.css` (18 values), `look-s2.ts` | `presentation-style`, `tokens.json`, as a named look | new token set |
| Slide CSS: the slide's flow, title, number, line, caption, credit, tables, code, formulas, figures, full-bleed, section, quick check, machine check, pills | `look-s2.css` | `presentation-style`, `slidev/styles/` | new stylesheet under the look's name |
| The switch: class on the page, tokens applied, no scale at the foot, no corner tags | `global-top.vue`, `gen-entries.mjs` | `presentation-style`, its Slidev layer | new |
| Cover and section with data behind | `S2Cover`, `S2Backdrop` | `presentation-style` layouts; the deck passes its data | new components (today they import the course's files) |
| Terminal typed on clicks, a line read field by field, a strip of bars | `S2Term`, `S2Fields`, `S2HourBars` | `presentation-style`, `slidev/components/` | new components, data as props |
| Lighter DataCard, MachineCheck, FiveChecks | `S2DataCard`, `S2MachineCheck`, `S2FiveChecks` | where the present three go in the toolkit; they replace them | component change |
| A WebGL scene on a slide with its still fallback | `S2WebScene` and a copied still | `slidev-addon-visuals`: a slide wrapper per scene, each shipped with its still | package change |
| 3D explainers' look: pills, tick and name sizes, colours | CSS variables set in `look-s2.css` | `slidev-addon-explain3d`: colours from the style tokens, the button column not fixed at 150 px | small package change |
| Demos' type sizes | not solved in the sample | the demo frame in the toolkit sets them from the tokens | package change |
| The busy-slide gate | `scripts/slide-load.mjs` | `presentation-course`, with the limits as options | new check |

What stays in the course for the look: the key `"look": "s2"`, the slides, the data, and the two 3D scenes' specifications (penguins, χ² valley), which are content.

## What changes for demos and figures

- **Demos keep their data and logic.** Buttons become pills, plot borders go, the demo takes the full width. A demo that sets its type sizes inside its own component (PipeStages, GateAdder, FloatBits and others) needs an edit of the component; the theme cannot reach those sizes.
- **New interactive forms in the sample:** a file line read field by field on clicks (slide 4); a terminal typed on clicks (slide 5); 662 hourly counts as bars that the pointer reads (slide 3); two 3D scenes that turn by dragging (slides 13, 24).
- **3D without a GPU:** explain3d draws SVG. The two scenes run on any laptop and print as their first view.
- **GPU scenes** (WebGL2) only where a real thing is shown, each with a still picture as fallback. The sample has one (slide 2).
- **Figures** stay the committed SVGs, shown at full width with one caption line. Their colours should come from the toolkit's palette; today `figures/src/style.py` holds its own copy, so the figures are regenerated once in the rollout.

## What each sample slide needs

Slide 2 needs WebGL2; without it (or in print, in the overview, with reduced motion, after a lost context) it shows a still. Slides 13 and 24 are explain3d, SVG on the CPU. The other 26 slides are text, SVG and formulas. No slide needs a GPU to be readable.

## One main point per slide: the rule and the gate

Rule: a slide of the main path shows one element and at most 25 words; what explains it is in the note.

Gate: `node scripts/slide-load.mjs --edition 2027 --check` (one deck: `node scripts/slide-load.mjs <slug>`). Per slide: words ≤ 25; main elements ≤ 1 (a table, a code block with its output, a figure, a demo, a formula, a quick check, a machine check, a data card, one group of cards); cards ≤ 3; a table ≤ 6 rows and ≤ 3 columns; code ≤ 8 lines; formula steps ≤ 3.

Result on Lectures 2–14 at the branch's base (`d449d585`): **291 of 692 main-path slides fail** (elements 215, table 76, formula 76, code 21, cards 7, words 0). `busy-slides.md` lists each one with a suggested split or cut, and the items the lecture reviewers reported that a count cannot see (small type inside demos, empty space, figure size). The sample passes: 0 of 29.

Three places where the strict gate disagrees with the course's own rules, for the owner to decide: a formula beside the small table its numbers come from (40 slides; the course asks for real numbers after each expression); 2 × 2 count tables with totals need 4 columns; a formula of 4 short steps. Most suggestions are splits, so the decks get longer in slides and the timing check must be run again after the rollout.

## Lighter shared components

| Component | Now | Proposed | Pairs |
|--|--|--|--|
| DataCard | five registry rows, about 90–100 words | the count, one row as the file holds it, its reading, a credit line; one press opens the five rows | L07 s03, L02 s03 |
| MachineCheck | results with the question, the tool, the date and whether code ran | by hand against the machine, two large values with one line each; one press opens the rest, which is also in the note | L07 s33, L02 s46 |
| FiveChecks | a rule table in small type | five names with five counts; a press on a check shows its rule; pills plant a mistake | L07 s10 |

All three read the same data as the present components.

## Risks

- **Projector.** Dim text (`#8b97a6` on black), the credit line (about 12 px) and hairlines can vanish on a washed-out projector. Not tried on one. The fix is a second set of token values for bright rooms, in the toolkit.
- **Laptop GPU.** The WebGL2 scene ran here only in headless Chromium with software rendering. Its frame rate on the lecture laptop and over HDMI is not measured.
- **Fallbacks.** The still for slide 2 is a copy of the toolkit's reference picture; the visuals package does not ship stills, so each scene needs one made. A lost WebGL context falls back to the still; a crash of the GPU process that sends no event is not covered.
- **Click targets.** Slidev animates every property of a click-revealed element for 0.1 s, so a size change on one never settles while it is measured (found on Lecture 14, slide 19). The look's CSS limits that animation to opacity and movement; the rule must go with the look into the toolkit.
- **Text fit.** The 2027 theme shrinks long text to fit (`fit.ts`); the sample turns that off and relies on the overflow check (0 overflow on 29 slides). A long title wraps.
- **Two check findings on the sample come from the checks:** the word-space check measures the dim log lines behind the cover as text (slide 1); the 3D check counts paths and a points-only scene has four (slide 13). Both checks need a change in the rollout.
- **Checked:** the course QA on Lectures 3, 7 and 10 with the look files present passes, and their 248 slides are pixel for pixel as before. **Not run:** `check-demos`, `timing:check`, WebKit, a real projector, a real GPU.
- **Lockfile.** `pnpm-lock.yaml` gained the three toolkit packages on this branch (additive; the existing `path:` entries are kept).
- **The base moved.** Lectures 7 and 10 were edited on `blocks-2027` after the "now" pictures and the counts were taken.

## Questions for the owner

1. Is this the look for Lectures 2–14, and what should change before the rollout?
2. The gate: strict as above (291 slides to rework), or with the three exceptions?
3. May a lecture use a WebGL2 scene where a still fallback exists, or SVG 3D only?
4. The slide number: presenter view only?
5. The data behind covers and section slides: keep?
