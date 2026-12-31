# Visual review 2: the 14 decks of 2027 on the real font (31 Dec 2026)

Read-only review (Opus, medium) of the after contact sheets at d91ac970 (Lecture Sans renders since S1's fix 18c42cd1), with doubtful slides opened at full size; deck 05 from the sheets only. Review 1 (at b3380c1d) was on the system fallback font. Slide numbers are the `.qa-shots/<slug>/slide-NNN.png` numbers.

Expected: "Video not available" on 01/4, 10, 66; 02/35, 37, 58; 13/11, 56, 70 (no local videos in a worktree).

Known and already assigned, seen again: small runner code (04/18, 22; 06/9; 11/25, 26, 30; 12/14, 21); near-empty slides; purple and gold in 12–14; Space Grotesk in figures (10/50; 12/4, 13; 13/37); part-bar collisions (05/47, 10/82); "K doublings" (12/79); hyphen minus (13/3); raw underscores (09/75, 13/81).

## Broken

- 14/26: the formula and caption run to the slide edge (the overflow gate misses it).
- 14/28: the table card covers the caption and runs to the bottom edge.
- 04/41: the code card is clipped on the right, the grid unbalanced (04/42 the same, tiny).
- 10/52: N_sig, μ and the pulls have no values, no fit is drawn, the pull strips are empty (check whether a click fills them).

## Across decks

1. Numbers, units, ranges and code chips break across lines in dozens of places ("85 / 667", "3.18 / °C", "± / 0.0087", "-n / 1", "1915-07-31" in two). Fix in the theme: no-break spaces inside numbers and before units, `white-space: nowrap` on inline code, ranges and "a ± b".
2. Narrow table columns wrap one word per line, and table text size swings between neighbouring slides (08/36, 37, 45, 49 tiny; 46, 47, 54 large; tiny tables in 07, 11, 14). One table size, balanced column widths.
3. Matplotlib figures in a serif face (06, 11–14) with small ticks (06/5, 25, 60, 69–73; 06/60 rotated labels unreadable). Off-palette colours beyond the known decks: purple 01/63, 11/51; gold 08/58, 10/48, 53, 72; viridis 09/29, 60, 10/68, 14/65; green for outliers 10/24, 36, 72; red where nothing failed 02/8, 68. Align `figures/src/style.py` with the theme font and palette.
4. Cards past the right margin: 03/9, 15; 04/47, 49; 05/48, 70; 07/42; 08/29.
5. Demos that open empty or name a button that does not exist: 09/54 ("Press descend"), 10/22, 12/31; 11/10 a small demo under a large empty band.
6. The 💻/🍎/🪟 label headings start with a ~60 px gap: the emoji did not render on the capture machine (03, 05, 11, 13 …). Check on the lecture laptop, or ship an emoji font.
7. Data-card text about 11 px: 01/12, 02/3, 03/3, 04/3, 10/3. Machine-check slides: the source line wraps leaving a lone "·" (11/34, 12/32, 13/34, 14/30), and each deck sets them at a different size (06/34 tiny).
8. Tables with an empty header row (a bare rule): 02/6, 21, 41, 43, 60, 63, 77; 08/53, 54; 10/60.

## Per deck (worth fixing unless marked)

- **01**: 22 "64 + 1" leaves the 1 alone; 73 the date breaks; 48 last column one word per line; 72 cells wrap; 28, 30, 62 card headings on two lines; 5 "12639" without a thin space (minor).
- **02**: 19 the 64-bit maximum splits; 34, 61, 63 headers and first columns wrap; 52 the linear-vs-log figure squeezed, labels tiny; 3 the data card lists the columns twice.
- **03**: 12, 33, 55 code chips split; 23, 24 the mod-256 strip unreadable; 46 two misaligned formula columns with a terminal card between.
- **04**: 7, 8 the "What" column wraps to 4–5 lines; 51 "45 235 604 events" splits; 56 the ValueError on five lines; 47 headings "zsh (Linux)", not "zsh · Git Bash" (minor).
- **05**: 5 "2 147 483 647" splits; 29 the title breaks inside its quote; 45, 48 one word per line; 59, 61 chips break in "--global", "?? README.md"; 8, 31 "12 424.6" (12 commits, mean 424.6) reads as twelve thousand; 27 the revert slide shows a Python FileNotFoundError and no `git revert` (check the click state); 15 the "zsh · Git Bash" heading wraps.
- **06**: 4, 63, 78 ranges split ("20– / 21 °C"); 30 "Labels sized for the room" has small labels; 47 "Before:" without "After:"; 56 no y tick numbers (check).
- **07**: 10 table columns run together (broken in review 1 too); 28, 30, 72 numbers split from units; 46 "124 ÷ / 344"; 61 the title breaks in "s = 14.1 mm"; 40, 43, 44, 56 tiny tables beside large formulas.
- **08** (mostly fine): 4, 15, 63 numbers split.
- **09**: 13, 26 arithmetic breaks mid-expression under an oversized heading; 4, 46, 56, 70 "±" values split; 9, 23, 44 "3.18 / °C"; 60 point labels overlap.
- **10**: 40 "21 / 281", 51 "45 / 792"; 58 a "For the Curious" pointer in a caption (minor).
- **11**: 16, 45, 58 "± / 0.0087", "79.8 / fb⁻¹"; 6 the title breaks "July–December / 2026"; 47, 50, 67 tiny tables.
- **12**: 7 "41 / 656", 35 "156.0 / m"; 9, 13, 30 demo cells too small for a projector; 62 station names overlap.
- **13**: 21–24, 41 ragged formulas (align on "="); 71 a date on three lines; 30, 38 tiny figures; 65–69 five identical table cards in a row (a photo or simple diagram each).
- **14**: 6, 8, 10, 29 numbers split ("51.655 / GeV"); 54 "10⁻⁵" alone on a line; 42–44, 56, 57 tiny tables; 58 yellow bars (minor).
