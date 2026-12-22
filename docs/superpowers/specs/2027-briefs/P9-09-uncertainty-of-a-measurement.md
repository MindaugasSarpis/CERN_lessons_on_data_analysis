# Build brief · P9 · Uncertainty of a Measurement

Date: 17 December 2026, revised the same day after the critic's review
(section 12) and again for the cross-course coherence fixes (section 13).
Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief and the design disagree, the design holds, except
for the decisions listed first, which need the owner's word through Home.

Marks on numbers: **(computed)** = recomputed in this session, 17 Dec 2026,
from `morley.csv` and `newcomb.csv` downloaded from Rdatasets, or from the
published table typed into a script; *verify* = from memory or a published
value, to be checked on the build day; *to compute* = printed by the week's
data script when the deck is built. Slides write a thin space in numbers
from five digits upward (10 097, 19 560) and close four-digit numbers (2608,
9636.0), except in a table column that mixes the two, where every number
gets it; no space before % (2.19%); minus as U+2212 (style guide 5).
Division as style guide 5: a stacked fraction in every `FormulaSteps` or
`$$` step that defines a quantity (written `\frac{…}{…}` below); ÷ in
running arithmetic in captions, tables, quick checks and notes; "/" on a
slide only inside code and file paths (and in the unit km/s).

## 0. Decisions to confirm before the build

**D1. The reference for Michelson's mean (changes the opening number;
settled by reading Stigler 1977, not by a choice).** The design compares the
mean of `morley`, 299 852.4 km/s, with *c* = 299 792.458 km/s: 59.9 km/s,
7.6 standard errors. The help pages of the same data in two R packages, read
on 17 Dec 2026, give another reference: MASS `michelson`: "Measurements of
the speed of light in air … The currently accepted value, on this scale of
measurement, is 734.5"; HistData `Michelson`: "the 'true' value is taken to
be 734.5, arrived at by taking the 'true' speed of light in a vacuum to be
299,792.5 km/sec, and adjusting for the velocity in air" (origin: Stigler
1977, Table 6, *verify* in the paper).

734.5 is **not** *c* divided by the refractive index of air. With
n − 1 = 2.7 to 2.9 × 10⁻⁴ (visible light, summer air at sea level), *c* ÷ n
is 299 705 to 299 712 km/s (computed), 80 to 87 km/s under *c*; 734.5 is
only 58 km/s under *c*. The 58 km/s equals the distance from the file's
mean to Michelson's own value in vacuum (299 910 − 299 852.4 = 57.6 km/s,
*verify* the 299 910). A likely origin, from memory, *verify*: Michelson's
reduction added 12 km/s for temperature and 80 km/s for vacuum, and his
1882 revision took 34 km/s off: 12 + 80 − 34 = 58.

Used in every slide below, until Table 6 is read: the reference is
**"the reference value on the file's scale, 299 734.5 km/s"**: *c* in
vacuum minus the 58 km/s of Michelson's own corrections (Stigler 1977). No
slide calls it "today's value for light in air". *c* is named once with its
value. The lesson is unchanged.

| Number | Design (*c* in vacuum) | This brief (reference on the file's scale) |
|--|--|--|
| reference | 299 792.458 km/s | 299 734.5 km/s |
| mean − reference | 59.9 km/s | 117.9 km/s |
| ÷ 7.9 (s ÷ √100) | 7.6 | 14.9 |
| ÷ 15.4 (five block means) | 3.9 | 7.7 |
| ÷ 17.7, 3.95, 0.79 (N = 20, 400, 10 000) | 3.4, 15.2, 76 | 6.7, 29.8, 149 |

All of both columns (computed). If the paper does not explain the 58 km/s,
use the left column and put one line on the data card: "speeds in air;
Michelson added 58 km/s to reach his value in vacuum" (the 58 from his
paper, *verify*).

**D2. Three section slides.** Counts (with the ± of a number computed from
a count), Gaussian, Mean. The design's part 1 (Counts, 50 min) holds two
ideas, a count and the Gaussian; each gets its own section slide, so each
part stands alone (design 6.1 allows two to four). There is no fourth part:
the rate and the nudge close Counts, on the same data, and the deck ends on
Michelson's values.

**D3. The machine check is two slides (design 6.1 row 10, as amended on
17 Dec 2026), no longer a decision.** Slide 37 puts the machine's answer
beside the hand number s ÷ √100 = 7.9 km/s, right after slide 36 derives
it, at minutes 77.5 to 80, inside the window of 50 to 80. Slide 44
(`part="check"`) stands right after the two numbers that check it (14.9
standard errors, slide 41; 34.4 against 17.7 km/s, slide 43), at minutes
94.5 to 97, 17 min before the end. To make room, the critic-revised
version's slide 35 (two counts added) moved to For the Curious 10, and its
slides 36 and 37 moved up one place; slides 38 to 53 keep their numbers.

**D4. Eight registry rows are first on P9's main path**: n, z, *e*, μ and
σ, σ with a subscript (σ₁, σ₂ on slide 33; σ_x̄ on slide 36), ± defined,
*c*, | |. Four changes to the registry follow, all in the one merged
`notation.json` built before P10: *h* moves to For the Curious here, so its
first main-path week is P10 (symbol card on P10's slide 11); the row
"|a − b|" becomes "| |: the size of a number, its sign dropped" (used as
|z|), so a and b stay reserved for the line of P10; "σ₁, σ₂: two
independent uncertainties" is added; π is added as a constant known from
school ("π = 3.14…"), named on slide 24's card and not counted as new.
The merged row for μ reads "the centre of a model: the one number of a
constant model (P10), a Gaussian's centre (P9, P11)".

**D5. Six demo slides; three new components, one port, one new component of
priority 2.** `SystematicShift` is built as a mode of `MeanSpread`
(`mode="band"`), not as a component of its own (the design's tables in 7 and
9 list it as NEW: they change). `MeanSpread`'s "in a row" switch leaves the
main path: its number, 32.4 km/s, is a row of slide 43's table.
`PropagateBand` stays on the main path as slide 20, priority 2: if it is
not built, slide 20 is a figure and a three-row table (given below), and the
deck has five demos.

**D6. With the room: 6 min, not the form's 5** (a phone dice roller as the
default; with dice on the desks, 8 min).

Smaller choices made here, no confirmation needed: Poisson's expression (For
the Curious) is written with n and x̄, so no λ, k or k! appears anywhere; the
Gaussian's height is never called f(x) (f is the line of P10); "rate",
"interval", "share" and "height" are words, never letters (r is the
correlation coefficient); "deviation" is the word for how far one
measurement lies from the long-run mean, "miss" is kept for data minus
model (P10), and "error" stands on a slide only in "error bar", "standard
error", "systematic error" and "error message" (design 6.2); "slope", never
"steepness". The words for variation follow design 6.2: "spread" is how far
data lie from their mean, measured by s; "width" is σ of a curve;
"scatter" is the spread of repeats about what is expected (a count, a mean
of a block); "uncertainty" is the ± of a result.

## 1. Header

| | |
|--|--|
| Week, title | P9 · Uncertainty of a Measurement |
| Slug | `09-uncertainty-of-a-measurement` |
| Source file | `lectures/content/slides/09_Uncertainty_of_a_Measurement.md` (the 2026 `09_…` deck moves to the archive prefix first, design 11.1) |
| Manifest | `"style": 2027`, `"timing": "notes"`, block and `seminar` per the shared brief |
| Cover frontmatter | `layout: cover`, `title: "Uncertainty of a Measurement"`, `aims: [reproducibility, tool-agnosticism]` |
| Glossary | `lectures/content/glossary/09.md` (2027), terms of section 6 |
| Data script | `figures/src/p09_data.py` (the shared manifest brief's form `pNN_data.py`), reading `morley.csv` and holding the 1910 table as a typed constant with its citation; writes `public/data/p09_michelson.json`, `public/data/p09_rutherford.json`; prints every number of sections 2–6 |
| Static figure family | `counts` (new, design 6.5; every file `viz_counts_*`, no `viz_p09_`), plus the shared `explainers.py` drawings: error bar and √n; the Gaussian and its areas |

### 1.1 Data set A: Michelson's 100 measurements of the speed of light, 1879

| Row of the data card | Content |
|--|--|
| What | 100 measurements of the speed of light in air with a rotating mirror, 5 June – 2 July 1879, US Naval Academy, Annapolis |
| Who made it | A. A. Michelson (published 1880, Astronomical Papers of the American Ephemeris, vol. 1, *verify*: the brief's first draft said 1882, the year of his second determination); tabulated by S. M. Stigler, Annals of Statistics 5 (1977), Table 6; R's `morley` |
| Address, licence | `https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv` (200 on 17 Dec 2026); measurements of 1879, public domain; the R `datasets` package is GPL (*verify* the wording for the card) |
| Columns, size | `Expt` 1–5, `Run` 1–20, `Speed` in km/s minus 299 000; 100 rows in time order; `Expt` numbers five blocks of 20 consecutive runs (computed; who made the blocks: *verify*, facts item 3) |
| How it marks "unknown" | no mark: every row has a value. The file does not say that the speeds are in air, nor which corrections were applied |
| One row verbatim | `001,1,1,850` (header `rownames,Expt,Run,Speed`) (computed) |

Numbers (all computed from the file): mean 852.4; s = 79.01; s ÷ √100 = 7.90;
smallest 620, largest 1070, median 850. First four runs 850, 740, 900, 1070:
mean 890.0, sum of squared deviations 56 600, s = 137.4. Bins of 50 km/s from
600 (left edge included): 1, 1, 6, 12, 27, 28, 10, 11, 3, 1. The bins that
hold x̄ and x̄ ± s, ± 2s, ± 3s (615.4, 694.4, 773.4, 852.4, 931.4, 1010.4,
1089.4): 1, 1, 12, 28, 10, 3, 1. Inside x̄ ± s (773.4 to 931.4): 67; inside
± 2s (694.4 to 1010.4): 97, outside are 620, 650, 1070; inside ± 3s (615.4
to 1089.4): 100. Block means 909.0, 856.0, 845.0, 820.5, 831.5; their s
34.37; ÷ √5 = 15.37. Per block s = 104.9, 61.2, 79.1, 60.0, 54.2 and
s ÷ √20 = 23.5, 13.7, 17.7, 13.4, 12.1. The first 20 runs against the other
80: 909.0 ± 23.5 against 838.25 ± 7.21 (s = 64.5, ÷ √80); difference 70.75;
combined ± 24.5; z = +2.88 (from the rounded 23.5 and 7.2, as on slide 45:
24.6 and +2.9); a Gaussian puts 0.39% of cases beyond that on either
side. s ÷ √N for N = 1, 2, 4, 16, 20, 100, 400, 10 000: 79.0, 55.9,
39.5, 19.8, 17.7, 7.9, 3.95, 0.79. Means of 20 runs in a row (81 windows)
scatter by 32.4. Reference: see D1.

### 1.2 Data set B: Rutherford and Geiger's α-particle counts, 1910

| Row of the data card | Content |
|--|--|
| What | flashes of α particles from a polonium source on a zinc-sulphide screen, counted in intervals of 7.5 s (an eighth of a minute) (*verify* in the paper: the source, the screen, who counted and how the flashes were recorded) |
| Who made it | E. Rutherford and H. Geiger, with a note by H. Bateman, "The probability variations in the distribution of α particles", Philosophical Magazine 20 (1910) 698–707 |
| Address, licence | doi:10.1080/14786441008636955 (*verify*, and one open scan); published 1910, public domain. Not on Rdatasets (index searched 17 Dec 2026): the table is typed into the data script |
| Columns, size | particles in an interval (0 to 14); number of intervals; 15 rows; 2608 intervals, 10 097 particles |
| How it marks "unknown" | no mark. The 0 beside 12 particles is a count of zero, not a missing value |
| One row verbatim | `4  532` |

The table, *verify* each entry against the paper (the two published totals,
2608 and 10 097, come out of it, computed):

| Particles | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|
| Intervals | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 | 45 | 27 | 10 | 4 | 0 | 1 | 1 |

Numbers (computed from this table): mean 10 097 ÷ 2608 = 3.8715. Squared
deviations, row by row: 57 × (0 − 3.8715)² = 854.4, 203 × (1 − 3.8715)² =
1673.9, then 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1,
375.6, 203.3, 0, 83.3, 102.6; their sum 9636.0; s = √(9636.0 ÷ 2607) =
√3.696 = 1.92; √3.87 = 1.97. Total time 2608 × 7.5 s = 19 560 s = 326 min.
Rate 10 097 ÷ 19 560 = 0.5162 per s; √10 097 = 100.5; ± 0.0051 per s
(1.0%). Mean interval 1 ÷ 0.5162 = 1.937 s ± 0.019 s. Expected intervals
for a mean of 3.8715 by Poisson's expression: 54.3, 210.3, 407.1, 525.3,
508.4, 393.7, 254.0, 140.5, 68.0, 29.2, 11.3, 4.0, 1.3, 0.4, 0.1. Of the 12
bars from 0 to 11, 8 reach the expected value within ± √n; the bar at 4 is
the closest call (532 − 508.4 = 23.6 against √532 = 23.1). Between
simulated sets of 2608 intervals the bar at 4 scatters by 20.2
(√(508.4 × (1 − 508.4 ÷ 2608))); √508 = 22.5.

### 1.3 Opening, question, answer, handover

- **Opening object (slide 4):** 299 852.4 ± 7.9 km/s from 100 measurements;
  117.9 km/s, 14.9 standard errors, above the reference value on the same
  scale, 299 734.5 km/s.
- **The question, in the notes only** (`**Ask:**` on slide 4): what does a
  ± say, and what can it not say?
- **Answer slide (52):** the ± from the scatter, 7.9 km/s, says how far the
  mean of 100 independent runs lies from the long-run mean of this apparatus.
  The five block means scatter by 34.4, twice the 17.7 expected: the runs
  are not independent, ± 15. Either way the mean is 117.9 km/s from the
  reference: an offset shared by all runs, which no scatter shows.
- **Exit object:** a value with its ± and its distance from a reference:
  "299 852 ± 15 km/s; 118 km/s, 7.7 standard errors, above the reference
  299 734.5 km/s".
- **Receives** (re-derived here): the mean and s (recall slide 5, on four of
  Michelson's values); a histogram (recall slide 6); an error bar as
  something read (recall slide 16). Three recall slides, the limit.
- **Hands on:** the uncertainty of one point from the scatter of repeats
  (P10); √n (P11); z (P10, P11); statistical against systematic (P11); the ±
  of a share (P13, P14).
- **Bridge slide:** 6, "The Spread of 100 Measurements and the
  Uncertainty of Their **Mean**".
- **Links in words, notes only; each names the notion and no week, and no
  "last week" or "next week" (design 3.1 item 4).** Data-set slide 3:
  "**Say:** a mean says where values lie and a standard deviation how far
  one value typically lies from it; today the mean itself gets a ±."
  Answer slide 52: "**Say:** a value with its ± is what a fit takes in:
  each point of a line can carry one, and then the slope gets its own."
- **Lecture page** (lecture titles as links, the notion in brackets; the
  file names as the workbook has them on the build day): "Uses:
  [Describing Data and Probability](lecture_8.md) (the mean and the
  standard deviation); [Data Visualisation](lecture_7.md) (a histogram and
  an error bar read off a figure)." "Used later in: [Fitting by Gradient
  Descent](lecture_10.md) (the uncertainty of each point, the pull, χ²);
  [A Signal on a Background, and How a Collaboration Checks
  It](lecture_11.md) (√n per bin, significance, statistical against
  systematic); [From a Laptop to the Grid](lecture_13.md) and [Machine
  Learning: from a Threshold to a Language Model](lecture_14.md) (the ± of
  a share)."
- **Business School block:** Counts up to slide 18 (a share and its ±) and
  Mean stand alone (a mean and its ±, the difference of two means with its
  ± on slides 45–46, an offset no sample size removes); Gaussian is needed
  for z; slides 19–20 (rate, nudge) can be left out.

## 2. The main path, slide by slide

53 slides, 114 min by the notes, timed on the shared brief's convention: a
demo slide 3 min plus 1 per predicted press beyond three; a FormulaSteps
slide 2 to 3; the room 6 (stated); no clips. Every card is `card
card-primary` with a padding class; captions are one `note-text` line; no
emoji; no library call; no Python on any slide except what the machine
check shows (style guide, "Mathematics": code stands on a slide only where
it is the lecture's object, and P9 is not such a deck); no slide over 25
words of prose (tables, formulas and numbers do not count). Corner tags as
design 6.1. "FS" = `FormulaSteps`, one step per click, the changed part in
the accent, written in its one stated subset (\div, \frac, \times,
\approx, \leftarrow, |, e^{}, %; × and √ below stand for \times and the
root sign). In the list, "Quick check:" before a title is
the corner tag, not part of the title. No note points forward to a later
slide; a note may point back.

**Digits.** A result written "value ± uncertainty" has its ± to two
significant digits and its value to the same decimal place: 0.5162 ± 0.0051
per s, 1.937 ± 0.019 s, 909 ± 24 km/s, 299 852 ± 15 km/s, 57 ± 7.5. A count
is written in full (10 097 ± 100). Spreads laid side by side in a table
(79.0, 39.5, 19.8; 34.4 against 17.7) and intermediate FS steps keep one
digit more. Every FS line follows from the digits printed on the line
before, so a calculator gives the same.

### Opening (10.5 min)

**1.** Cover · `layout: cover` · NEW · (~1 min)
- Title from the manifest; aims in words.
- Note: **Ask:** who has written a ± after a number in a lab report, and
  where did it come from? **Say:** two data sets today: Michelson's speeds
  of light (1879) and Rutherford and Geiger's counts (1910).

**2.** Quote · `layout: quote` · reuse L08 slide 2 · (~0.5 min)
- "It is better to be vaguely right than exactly **wrong**." Carveth Read,
  *Logic: Deductive and Inductive* (1898) (*verify* wording and year).

**3.** `# The Data: Michelson's 100 Measurements of the Speed of **Light**` ·
default, `<DataCard>` · NEW · (~2.5 min)
- The five rows of 1.1 and the row `001,1,1,850`; under it "850 means
  299 850 km/s".
- Note: **Say:** a rotating mirror and a light path of about 600 m and
  back (*verify*); 100 runs in four weeks, kept in order; `Expt` numbers
  each 20 runs in a row. The handover line of 1.3. **If asked:** measured
  in air; *c* in vacuum is 299 792.458 km/s.

**4.** `# The Mean of 100 Measurements Lies 118 km/s Above the Reference
**Value**` · `class: fill` · NEW figure `viz_counts_michelson_opening.svg` ·
(~2 min)
- Figure: the 100 values as a dot strip over speed (km/s), a band at
  299 852.4 ± 7.9, a `--dim` line at 299 734.5.
- `note-text`: 299 852.4 ± 7.9 km/s · reference on the file's scale
  299 734.5 km/s · 117.9 km/s apart.
- Note: **Ask:** what does the ± 7.9 say, and what can it not say? Leave it
  open. **Say:** the band is ten times narrower than the cloud of dots, and
  the line is far outside it. **If asked:** the reference is *c* in vacuum
  minus the 58 km/s of Michelson's own corrections (wording after D1).

**5.** `# The Mean and s of Four **Measurements**` · default · adapt L08 "The
Mean", "Variance and Standard Deviation" · recall slide 1 · (~2.5 min)
- Left card: the four runs 850, 740, 900, 1070 km/s as a number line with
  the mean marked.
- FS: `x̄ = \frac{850 + 740 + 900 + 1070}{4}` → `= \frac{3560}{4}` →
  `= 890.0 km/s`; then `s² = \frac{(−40)² + (−150)² + 10² + 180²}{4 − 1}`
  → `= \frac{56 600}{3}` → `= 18 866.7 (km/s)²` → `s = 137.4 km/s`.
- Recall lines (`note-text`): "x̄: add, divide by how many. s: the typical
  distance of one value from the mean; N − 1 below the line, here 3." (No
  reason for N − 1 here or anywhere in P9: its derivation is P8's.)
- Note: **Say:** each symbol named again as it appears: x̄ "x bar", Σ as
  "add all four", the squares keep signs from cancelling, the root brings
  back km/s.

**6.** `# The Spread of 100 Measurements and the Uncertainty of Their
**Mean**` · `class: fill` · NEW figure `viz_counts_michelson_hist.svg` · bridge, recall slide 2 ·
(~2 min)
- Figure: the 100 values in bins of 50 km/s (counts 1, 1, 6, 12, 27, 28,
  10, 11, 3, 1), axes "speed − 299 000 (km/s)" and "measurements per
  50 km/s"; a bar of length s at the mean; a second, short bar of 7.9.
- `note-text`: a histogram counts values in bins · x̄ = 852.4 km/s ·
  s = 79.0 km/s · the mean is quoted ± 7.9 km/s.
- Note: **Say:** 79.0 describes one run; 7.9 describes the mean of a
  hundred. **Ask:** which of the two would shrink with 400 runs?

### Counts (35 min)

**7.** `# **Counts**` · `layout: section` · (~0.5 min)
- One line: "A counted number scatters by about its square root."

**8.** `# The Data: Rutherford and Geiger's α-Particle **Counts**` · default,
`<DataCard>` · NEW · (~2.5 min)
- The five rows of 1.2 and the row `4  532`.
- Note: **Say:** each α particle makes one flash on the screen; the flashes
  were counted for 2608 intervals of 7.5 s, 326 min in all. (Who counted
  and how the flashes were recorded: said only after facts item 2.)
  **If asked:** Bateman's note at the end of the paper gives the expected
  number of intervals for each count.

**9.** `# The Table of 2608 **Intervals**` · default · NEW · (~2 min)
- The two-row table of 1.2 (`table-compact`).
- FS under it: `\frac{10 097 particles}{2608 intervals}` → `= 3.87
  particles per interval`.
- Note: **Do:** read three cells aloud: 57 intervals with no flash, 532
  with four, one with fourteen. **Say:** the same source, the same 7.5 s.

**10.** `# The Table as **Bars**` · `class: fill` · NEW figure
`viz_counts_rutherford_bars.svg` · (~1.5 min)
- Bars over "particles in 7.5 s", height "intervals"; a `--dim` line at the
  mean 3.87.
- Note: **Ask:** the source did not change; why is the count not 4 every
  time? **Say:** each atom decays on its own, at no fixed moment.

**11.** `# Doubles in Ten Rolls of Two **Dice**` · `class: room` · NEW ·
(~6 min)
- Three-step diagram: roll two dice ten times → count the doubles → hands
  up for 0, 1, 2, 3, 4 or more. Expected mean 10 ÷ 6 = 1.67 doubles.
- A tally table filled on the board; on a click the slide shows the tallies
  expected for 30 students: 4.8, 9.7, 8.7, 4.7, 2.1 (shares 16.2, 32.3,
  29.1, 15.5, 7.0%).
- Note: **Do:** by default everyone rolls on a phone (any roller of two
  dice; *verify* one address on the build day); with dice laid on the desks
  before the lecture, 8 min. Write the five tallies; add the room's total:
  for 30 students 50 doubles in 300 rolls, expected within about ± 7.
  **Say:** everyone did the same experiment; the counts differ by about
  one. **If asked:** exactly, 1.18 = √(10 × (1 ÷ 6) × (5 ÷ 6)); the
  5 ÷ 6 is why it is a little under √1.67 = 1.29. With a chance per roll
  much smaller than one in six the two agree.

**12.** `# The Spread of the 2608 Counts: **s**` · default · NEW · (~2.5 min)
- Recall line: "s: the typical distance of one count from the mean,
  3.8715."
- In words, over the FS: "add (count − mean)² over all 2608 intervals".
- FS: `57 × (0 − 3.8715)² + 203 × (1 − 3.8715)² + …` →
  `= 854.4 + 1673.9 + … (15 rows)` → `= 9636.0`; then
  `s = √\frac{9636.0}{2608 − 1}` → `= √3.696` → `= 1.92 particles`.
- Note: **Say:** the same steps as for the four speeds: a row of the table
  stands for many equal intervals, so its squared distance is taken that
  many times. One count is typically 1.9 away from 3.87.

**13.** `# A Count Scatters by About Its **Root**` · default · adapt parked 09
deck "√N, Checked on the Mass Column" (pattern) · (~1.5 min)
- A two-row table: "2608 intervals: mean 3.87, s = 1.92, √3.87 = 1.97";
  "the room's doubles: total from the board, expected 50 for 30 students,
  √50 = 7.1".
- `note-text`: a count scatters by about the square root of its mean;
  this is called Poisson scatter.
- Note: **Say:** nothing was assumed about polonium or dice; only that
  events come independently. **Do:** write the room's total beside 50 and
  its distance beside 7.1; point at the board's tallies beside slide 11's
  expected ones.

**14.** `# Counts Simulated for a Chosen **Mean**` · `class: demo` · NEW
component `PoissonCounts` · (~4 min: four presses)
- Opening state: the 2608 intervals as bars; mean 3.87, √mean 1.97, s 1.92.
- `note-text`: simulated: 100 000 moments per interval, a particle in each
  with chance mean ÷ 100 000 · expected = the average bar of 1000 simulated
  sets.
- Note: **Do:** press "simulate 2608 intervals" twice and read the bar at 4
  each time (seeded values *to compute*): the bars move by about their own
  roots, s stays near 1.97. Press "average of 1000 simulations": the
  stepped line appears; at 4 it reads about 508. Slide the mean to 100: s
  near 10. **Say:** the simulation is the dice experiment with many more
  rolls and a much smaller chance per roll. With a mean of 3.87 the counts
  scatter by 1.97, with 100 by 10: the square root each time. **If
  asked:** a mean of 16 gives 4.

**15.** `# One Count and Its ±: n ± **√n**` · default · NEW · (~2.5 min)
- Symbol card: "n: a count, of particles in an interval or of intervals in
  a bin." One click: "written n ± √n; the ± is its uncertainty."
- FS: `n ± √n` → `= 10 097 ± √10 097` → `= 10 097 ± 100 particles`.
- A three-row table: 10 097 ± 100 (all particles); 532 ± 23 (intervals with
  four); 57 ± 7.5 (intervals with none).
- A fourth row on a click, "the bar at 4": 532 in the table; the two
  values of slide 14's two simulated sets (*to compute*); 508.4 on
  average; √532 = 23.
- Note: **Say:** the number of intervals in a bin is a count too, so the
  same rule gives its ±. One count is the only estimate of its own mean, so
  its root stands in for its scatter. **If asked:** N is how many rows; n is
  a count of events; the two letters are kept apart all course. With the
  2608 fixed, a bar scatters by √(n × (1 − its share)): 20 at 4, a little
  under √508 = 22.5.

**16.** `# What an Error Bar **Shows**` · `class: fill` · adapt L08 "What an
Error Bar Shows"; NEW figure `viz_counts_rutherford_errorbars.svg` (the
shared "error bar and √n" drawing) · recall slide 3 · (~2 min)
- Figure: each count as a dot with a line from n − √n to n + √n; the
  expected values (the average bar of 100 000 simulated sets, printed by
  the data script) as a stepped `--dim` line; one bar labelled "532 ± 23".
- `note-text`: dot = the count · bar = ± √n · 8 of the 12 bars from 0 to 11
  reach the expected line.
- Note: **Say:** a bar says how far the count could have come out
  otherwise. Eight of twelve bars reach the line, two in three.

**17.** `# A Share and Its **±**` · default · adapt L10 "An Error Bar on a
Share" (its p(1 − p) form goes to For the Curious) · (~2.5 min)
- Card: "57 of the 2608 intervals had no particle."
- FS: `share = \frac{n}{N}` → `= \frac{57}{2608}` → `= 0.0219`; then
  `± = \frac{√n}{N}` → `= \frac{7.5}{2608}` → `= 0.0029` →
  `2.19 ± 0.29%`.
- Note: **Say:** N is fixed by the experiment, so only n carries a ±;
  dividing by N divides the ± too. **If asked:** the full rule is
  √n ÷ N × √(1 − share); times √(1 − share): 0.99 here, so the ± stays
  0.29%. For a share near one half the factor matters; For the Curious 4
  has that case.

**18.** `# Quick check: A Share from 36 of 1200 **Parts**` · `<QuickCheck>` ·
NEW · (~1 min)
- Task: "36 of 1200 parts fail a test. The share that fails, with its ±."
  Answer on a click: 36 ± 6 parts; 3.00 ± 0.50%.

**19.** `# From a Count to a **Rate**` · default · NEW · (~2.5 min)
- Card: "10 097 ± 100 particles in 2608 × 7.5 s = 19 560 s".
- FS: `rate = \frac{10 097}{19 560}` → `= 0.5162 per s`; then
  `± = \frac{100.5}{19 560}` → `= 0.0051 per s` →
  `0.5162 ± 0.0051 per s`.
- `note-text`: a fixed factor scales the value and its ± alike · relative
  uncertainty = ± ÷ value: 1.0% before and after.
- Note: **Say:** the time is taken as exact; only the count scatters. The
  share on slide 17 was divided by N in the same way.

**20.** `# The ± of the Mean Interval by a Nudge of the **Rate**` ·
`class: demo` · NEW component `PropagateBand` (priority 2) · (~4 min:
four presses)
- Opening state: the curve "mean interval (s) = 1 ÷ rate (per s)"; a band
  0.5162 ± 0.0051 per s on the horizontal axis and the band it gives on the
  vertical; readout: rate 0.5162 → interval 1.9372 s.
- `note-text`: propagation: push the rate by its ±, read how far the
  interval moves: 1.937 ± 0.019 s.
- Note: **Do:** press "nudge +σ": rate 0.5213 → 1.9183 s, a change of
  −0.0189 s. Press "nudge −σ": rate 0.5111 → 1.9566 s, +0.0194 s. Then
  widen σ to 0.05: −0.17 and +0.21 s, no longer even. Move the rate to 0.2:
  the same σ of 0.0051 gives −0.12 and +0.13 s; the curve is steeper there.
  **Say:** the band of the output is the band of the input, carried through
  the curve. It works for any expression that can be evaluated twice.
- **If the component is not built:** default layout, `grid-side`: the
  static figure `viz_counts_propagate.svg` (the opening state) beside a
  table, one row per click: rate 0.5162 → interval 1.9372 s; rate + 0.0051
  → 1.9183 s, −0.0189 s; rate − 0.0051 → 1.9566 s, +0.0194 s; result line
  "mean interval 1.937 ± 0.019 s"; the same `note-text`; (~2.5 min).

### Gaussian (17.5 min)

**21.** `# The **Gaussian**` · `layout: section` · (~0.5 min)
- One line: "One curve, set by a centre and a width."

**22.** `# The Distance from the Centre in Widths: **z**` · `grid-side`:
figure `viz_counts_gauss_1.svg` (state 1 of 4 of one drawing: slide 6's
histogram with x̄ = 852.4 and s = 79.0 marked and a second axis in z under
the first) beside the FS · NEW · (~2.5 min)
- Words card: "z: how many widths a value lies from the centre."
- FS: `z = \frac{x − x̄}{s}` → `= \frac{1070 − 852.4}{79.0}` →
  `= \frac{217.6}{79.0}` → `= +2.75`.
- `note-text`: 740 → −1.42 · 850 → −0.03 · 620 → −2.94.
- Note: **Say:** z has no unit: km/s over km/s. A negative z is below the
  centre; z keeps its sign.

**23.** `# The Histogram at the Centre and One, Two, Three Widths **Out**` ·
`class: fill` · figure state 2 (seven markers on the bins that hold
z = −3 … +3) · NEW · (~1.5 min)
- Table beside the figure, values per bin read off the file: z = 0: 28
  (27 in the bin beside it); −1 and +1: 12 and 10; −2 and +2: 1 and 3; −3
  and +3: 1 and 1.
- `note-text`: most values near the centre, fewer and fewer farther out,
  alike on both sides.
- Note: **Say:** one peak; one width out the bins hold less than half of
  the top; three widths out, one value each.

**24.** `# The Heights as Powers of **e**` · `grid-side`: figure state 3
(seven points, height in units of the top, over z) beside the FS · NEW ·
(~3 min)
- Symbol card: "*e* = 2.718…, a fixed number, as π = 3.14… is."
- FS: `\frac{height}{top} = e^{−\frac{z²}{2}}` → `z = 1: e^{−0.5} =
  \frac{1}{e^{0.5}} = \frac{1}{√2.718}` → `= \frac{1}{1.649} = 0.61`;
  then `z = 2: e^{−2} = \frac{1}{e^{2}} = \frac{1}{2.718²}` →
  `= \frac{1}{7.39} = 0.14`; then `z = 3: e^{−4.5} = \frac{1}{e^{4.5}}` →
  `= \frac{1}{90.0} = 0.011`. (Exponents only through `e^{}`, the one
  power in the subset; 2.718² uses a superscript character.)
- Note: **Say:** the square makes left and right alike; the minus makes it
  fall; z² makes it fall faster and faster. One width out the curve is at
  six tenths of its top; two out, one seventh; three out, one hundredth.
  **If asked:** why *e* and not 10: with *e* the areas come out simplest;
  any base gives the same shape with another width.

**25.** `# The Centre μ and the Width σ of the **Curve**` · `grid-side`:
figure state 3 with the line drawn through the points, the axis in km/s, μ
and μ ± σ marked · adapt L08 "The Gaussian Curve" · (~1.5 min)
- Symbol card: "μ: the centre of the curve. σ: its width."
- `note-text`: Greek for the curve, Latin for the data: μ = x̄ = 852.4 km/s,
  σ = s = 79.0 km/s.
- Note: **Say:** "mu" and "sigma". The curve is laid on the data by giving
  it the data's mean and standard deviation; one width out is 773.4 and
  931.4 km/s.

**26.** `# The Gaussian Curve and the Height of Its **Top**` · `grid-side`:
figure state 4 (the curve over the histogram, in values per bin) beside the
formula · adapt L08 "The Gaussian Curve" · (~2.5 min)
- `$$ \text{height} = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{z^2}{2}},
  \quad z = \frac{x-\mu}{\sigma} $$` then FS: `top = \frac{1}{σ √(2π)}` →
  `= \frac{1}{79.0 × 2.507}` → `= 0.005049 per km/s` → `× 100 values ×
  50 km/s = 25.2 values per bin` → `one width out: 25.2 × 0.61 = 15.3`.
- `note-text`: curve 25.2, 15.3, 3.4, 0.28 per bin at z = 0, 1, 2, 3 ·
  file 28; 12 and 10; 1 and 3; 1 and 1.
- Note: **Say:** the factor in front makes the whole area 1, so an area
  under the curve is a share of the values. **If asked:** √(2π) = 2.507; π
  as in a circle.

**27.** `# The Area Between −z and **+z**` · `class: demo` · NEW component
`GaussianAreas` (central mode) · (~3 min: three presses)
- Opening state: μ = 852.4, σ = 79.0, z = 1, shaded area 68.3%.
- Note: **Do:** z to 2 and 3: 95.4%, 99.7%. Then move σ: the curve widens,
  the areas stay. **Say:** the areas belong to z, not to km/s: the same for
  every Gaussian. **If asked:** z = 1.96 holds 95.0%; moving μ slides the
  curve and changes no area either.

**28.** `# The Areas Counted on the 100 **Measurements**` · default · adapt
L08 "The Gaussian Check in Numbers" · (~2 min)
- Table: x̄ ± s, 773.4 to 931.4 km/s: Gaussian 68.3%, file 67 of 100;
  ± 2s, 694.4 to 1010.4: 95.4%, 97; ± 3s, 615.4 to 1089.4: 99.7%, 100.
- Note: **Say:** counted, not assumed. Slide 16's bars did the same: 8 of
  12 inside one root. **If asked:** not every file is Gaussian; a count
  with a small mean is lopsided, as the table of 2608 intervals is.

**29.** `# Quick check: Values Beyond Two **Widths**` · `<QuickCheck>` · NEW ·
(~1 min)
- Task: "A Gaussian with σ = 79.0 km/s and 100 values. How many lie
  farther than 2σ from the centre?" Answer: 100 − 95.4 = 4.6, about 5; the
  file has 3 (620, 650, 1070).

### Mean (46 min)

**30.** `# The ± of a **Mean**` · `layout: section` · (~0.5 min)
- One line: "How far the mean of N measurements lies from the long-run
  mean."

**31.** `# The Four Sums of a Deviation of ±3 and a Deviation of **±4**` ·
default · NEW · (~2 min)
- Words card: "deviation: how far one measurement lies from the long-run
  mean."
- Table, one row per click: (+3, +4) → +7, square 49; (+3, −4) → −1, 1;
  (−3, +4) → +1, 1; (−3, −4) → −7, 49.
- FS: `mean of the squares = \frac{49 + 1 + 1 + 49}{4}` → `= 25` →
  `√25 = 5`.
- Note: **Say:** two deviations, each high or low by the toss of a coin.
  In two of the four cases they partly cancel. The typical size of the sum
  is 5, not 7. **Ask:** when would it be 7? When both always go the same
  way.

**32.** `# The Uncertainty of a Sum, Drawn as the Long Side of a
**Triangle**` · `class: demo` · NEW component `AddInSquares` · (~3 min:
three presses)
- Opening state: sides 3 and 4 at a right angle, the long side 5; beside it
  the histogram of 2000 simulated sums, spread 4.93 (*to compute* with the
  kit's seed).
- Note: **Do:** set the sides to 1 and 1: 1.41. To 79 and 79: 111.7. To 10
  and 1: 10.05. **Say:** squares that add are the sides of a right-angled
  triangle; the drawing is a way to remember the rule, the simulated sums
  are its check. With 10 and 1 the sum's uncertainty is 10.05: the smaller
  one adds half a percent.

**33.** `# Independent Uncertainties Add in **Squares**` · default · NEW ·
(~2.5 min)
- Symbol card: "σ₁, σ₂: two independent uncertainties. σ: the uncertainty
  of their sum."
- `$$ \sigma^2 = \sigma_1^2 + \sigma_2^2 $$` then FS:
  `σ = √(σ₁² + σ₂²)` → `= √(3² + 4²)` → `= √25` → `= 5`.
- `note-text`: independent: one deviation says nothing about the other.
- Note: **Say:** "sigma one", "sigma two". Squares add, not the
  uncertainties themselves. The same holds for a difference: a deviation
  has no preferred sign. **If asked:** the middle term, 2 × first ×
  second, averages to zero; For the Curious 7 writes it out. (The letters a
  and b are not used in P9: they are the line's from P10 on.)

**34.** `# Two of Michelson's Measurements **Added**` · default · NEW ·
(~2 min)
- FS: `σ_sum = √(79.0² + 79.0²)` → `= √12 482` → `= 111.7 km/s`.
- `note-text`: not 79.0 + 79.0 = 158.0.
- Note: **Say:** each run scatters by s = 79.0; two runs added scatter by
  79.0 × √2.

**35.** `# The Sum of N **Measurements**` · default · NEW · (~2 min)
- FS: `σ_sum² = s² + s² + … (N times) = N s²` → `σ_sum = s √N`; a table:
  N = 2: 111.7; N = 4: 158.0; N = 100: 790 km/s.
- Note: **Say:** a hundred runs added scatter by ten times one run, not a
  hundred times.

**36.** `# The Mean of N Measurements: s ÷ **√N**` · default · adapt L08 "The
Standard Error of a Mean" · (~2.5 min)
- Symbol card: "σ_x̄: the uncertainty of the mean, its standard error."
- FS: `sum of 100 runs: ± 790 km/s` → `mean = \frac{sum}{100}:
  ± \frac{790}{100}` → `= 7.9 km/s`; then `σ_x̄ = \frac{s √N}{N}` →
  `= \frac{s}{√N}` → `= \frac{79.0}{√100}` → `= 7.9 km/s`.
- `note-text`: the mean of 100 runs wanders a tenth as far as one run.
- Note: **Say:** the mean is the sum divided by N, and a fixed divisor
  divides the uncertainty too, as on slides 17 and 19. This is the 7.9 of
  the opening. It holds for independent runs.

**37.** `# The Mean and Its ± from the File, Asked of a **Machine**` ·
`<MachineCheck>` (the answer part) · NEW · (~2.5 min)
- Two columns, "By hand | The machine": what was asked (the prompt as a
  student writes it, section 5), the tool, the date, whether code ran; the
  machine's value and ± beside the hand number of slide 36,
  s ÷ √100 = 79.0 ÷ 10 = 7.9 km/s, and beside the file's mean, 852.4.
  Content from the real run (section 5).
- Note: **Do:** read the machine's number and its sentence about the ±
  aloud. **Ask:** does its ± agree with slide 36's? **Say:** the arithmetic
  agrees. What the ± covers was not asked, and not said.

**38.** `# 1000 Means of N Measurements Drawn at **Random**` · `class: demo` ·
existing `MeanSpread`, ported to the kit, on Michelson's values, mode
"random" · adapt L08 "The Spread of 1000 Means" · (~4 min: four presses)
- Opening state N = 1.
- `note-text`: each mean: N values drawn from the 100, each value put back
  after it is drawn · s ÷ √N = 79.0, 39.5, 19.8, 7.9 km/s for N = 1, 4, 16,
  100.
- Note: **Do:** from N = 1, press 4, 16, 100: the spread of the 1000 means beside
  s ÷ √N: about 79.5 against 79.0, 39.5 against 39.5, 19.6 against 19.8, 7.9
  against 7.9 (*to compute* with the component's generator). "Zoom in" at
  100: a bell. **Say:** putting each value back is called drawing with
  replacement; the rule holds at every N, and the means come out Gaussian.

**39.** `# What ± One Standard Error **Means**` · `class: fill` · adapt L08
slide of the same title; NEW figure `viz_counts_intervals.svg` · (~2 min)
- Figure: 50 means of 20 random draws, each with ± s ÷ √20 = 17.7 km/s, a
  line at 852.4; intervals that do not hold it in `--warn`.
- `note-text`: 31 of these 50 hold 852.4 · of 2000, 68.6% (computed with a
  Python seed; *to compute* again by the figure's script).
- Note: **Say:** ± one standard error: an interval that holds the long-run
  mean in about two repetitions of three; ± two, in 19 of 20. A bare ± is
  one standard error. It speaks of scatter only.

**40.** `# Quick check: The Runs Needed for a Smaller **±**` · `<QuickCheck>` ·
(~1 min)
- Task: "100 runs give ± 7.9 km/s. The number of runs for half of it,
  ± 4.0 km/s, and for a tenth, ± 0.79 km/s." Answer: 400; 10 000.

**41.** `# The Distance from the Reference Value in Standard **Errors**` ·
default · NEW · (~2.5 min)
- Symbol card: "*c*: the speed of light in vacuum, 299 792.458 km/s."
- FS: `z = \frac{value − reference}{uncertainty}` →
  `= \frac{299 852.4 − 299 734.5}{7.9}` → `= \frac{117.9}{7.9}` →
  `= +14.9`.
- `note-text`: reference on the file's scale: 299 734.5 km/s · a Gaussian
  puts 0.3% of cases beyond 3 on either side.
- Note: **Say:** the same z as for one value against the centre: a
  distance counted in uncertainties, with its sign. Scatter alone does not
  give 14.9. **If asked:** *c* is exact since 1983, by the definition of
  the metre. The reference is *c* minus 58 km/s, Michelson's own
  corrections between this table and vacuum (wording after D1; not "the
  speed in air": *c* divided by the refractive index of air is about
  299 710 km/s).

**42.** `# The 100 Runs in Order, in Five Blocks of **Twenty**` ·
`class: fill` · NEW figure `viz_counts_five_blocks.svg` · (~2 min)
- Figure: the 100 values in run order, five blocks of 20 consecutive runs,
  each with its mean as a short line: 909.0, 856.0, 845.0, 820.5, 831.5
  km/s; a `--dim` line at 734.5.
- Note: **Ask:** do the five lines look like five draws from one cloud?
  **Say:** the first block sits high; all five sit above the reference.
  **If asked:** the blocks are the file's column `Expt` (who made them:
  facts item 3).

**43.** `# The Scatter of the Five Block **Means**` · default · NEW ·
(~3 min)
- Table, one row per click: "expected for 20 independent runs:
  s ÷ √20 = 17.7 km/s"; "the five block means scatter by 34.4 km/s"; "81
  means of 20 neighbouring runs scatter by 32.4 km/s".
- FS (on a click): `σ_x̄ = \frac{34.4}{√5}` → `= 15.4 km/s`; then
  `z = \frac{117.9}{15.4}` → `= +7.7`.
- Note: **Say:** twice the expected scatter, with the file's blocks and
  with any 20 neighbours: runs close in time share something, so 20 of them
  are not 20 independent values. Taking the five block means as five values
  gives ± 15, not 7.9. The mean is still 7.7 of those from the reference.

**44.** `# The Machine's ± Checked on the Five **Blocks**` ·
`<MachineCheck part="check">` · NEW · (~2.5 min)
- One row: the machine's answer of slide 37, as it gave it; then the check
  in one line: "117.9 km/s from the reference = 14.9 standard errors; five
  block means scatter by 34.4 km/s, not 17.7". Content from the real run
  (section 5).
- Note: **Do:** read the machine's sentence about the ± aloud again, as on
  slide 37. **Ask:** what would you check before quoting it? **Say:** the
  arithmetic is right; the ± assumes independent runs, and the blocks show
  they are not. What the ± covers was not asked, and not said.

**45.** `# The Difference of Two Measured Numbers in **Uncertainties**` ·
default, optional figure `viz_counts_two_numbers.svg` (two dots with bars)
in `grid-side` · adapt L14 "Comparing Two Numbers" · (~2 min)
- Card: "the first 20 runs: x̄₁ = 909 ± 24 km/s · the other 80:
  x̄₂ = 838.3 ± 7.2 km/s" (each ± is s ÷ √N of its own runs; σ₁ and σ₂ as
  on slide 33).
- `$$ z = \frac{\bar{x}_1-\bar{x}_2}{\sqrt{\sigma_1^2+\sigma_2^2}} $$`
  then FS: `z = \frac{909.0 − 838.3}{√(23.5² + 7.2²)}` →
  `= \frac{70.7}{24.6}` → `= +2.9`.
- Note: **Say:** "x bar one", "x bar two": the two means compared. A
  difference of two uncertain numbers has the squares rule's ±. With an
  exact reference, σ₂ = 0 and this is slide 41's z. The
  split, the first block against the rest, follows the order of the runs
  and was not chosen by their values.

**46.** `# The Share of Cases Beyond |z| = 1, 2, **3**` · default · NEW ·
(~1.5 min)
- Symbol card: "|z|: the size of z, its sign dropped. |−2.9| = 2.9."
- Table: |z| beyond 1: 100 − 68.3 = 31.7% of cases; 2: 100 − 95.4 = 4.6%;
  3: 100 − 99.73 = 0.27%; 2.9: 0.4%.
- Note: **Say:** the areas of slide 27, read from the outside. The first
  20 runs and the other 80 differ by 2.9 combined uncertainties: chance
  gives that in 4 cases of 1000. **If asked:** the highest block against
  the lowest (1 against 4) gives 3.3, but that pair is the largest of ten,
  picked after looking: about one chance in a hundred (10 × 0.0011), not
  one in a thousand.

**47.** `# Statistical and Systematic **Uncertainty**` · default, one table ·
adapt L14 "Two Kinds of Uncertainty" (the pendulum leaves) · (~2.5 min)

| | Statistical, σ_stat | Systematic, σ_syst |
|--|--|--|
| what it describes | scatter from run to run | how far an offset shared by every run could be |
| with more runs | narrows as 1 ÷ √N | does not narrow |
| how it is found | from the data: s ÷ √N, block means | estimated by the experimenter from the instrument and the method |
| here | 7.9 km/s (15 from the blocks) | not in the file |

- `note-text`: the offset found afterwards against the reference: 117.9
  km/s, a systematic error.
- Note: **Say:** an uncertainty is stated before the true value is known;
  the offset is what turns out afterwards. Michelson's scatter could not show
  the offset; only a later, different measurement did. **If asked:**
  Michelson quoted about ± 50 km/s for his result, which includes what his
  instrument could be wrong by (*verify* before saying it; once verified,
  the last cell reads "Michelson's own estimate: about ± 50 km/s").

**48.** `# The ± and the Offset as Runs Are **Added**` · `class: demo` ·
`MeanSpread` in `mode="band"` (the design's `SystematicShift`) · (~3 min:
three presses)
- Opening state: N = 100: 299 852.4 ± 7.9 km/s; 117.9 km/s; z = 14.9.
- `note-text`: if the same mean and spread held with N runs.
- Note: **Do:** N = 20: ± 18, z = 6.7. N = 400: ± 4.0, z = 29.8.
  N = 10 000: ± 0.79, z = 149. **Say:** the band narrows around 852.4; the
  distance to the reference stays 117.9 km/s, so z grows from 6.7 to 149.

**49.** `# The Higgs Boson Mass in the Particle Data Group's **Listings**` ·
default, corner tag "CERN" · NEW · (~2 min)
- One quoted entry: "125.09 ± 0.21 ± 0.11 GeV, ATLAS and CMS, 2015": the
  first ± statistical, the second systematic (*verify* in the listing); the
  edition of the listings named under it.
- FS: `√(0.21² + 0.11²)` → `= √0.0562` → `= 0.24 GeV`.
- `note-text`: the address (section 5).
- Note: **Say:** the Particle Data Group collects every published
  measurement of each particle; GeV is the unit of mass used for
  particles; the Higgs boson was found at CERN in 2012. Every measurement
  in the listings carries both parts, kept apart, because only one of them
  narrows with data.

**50.** `# Quick check: Four Times the **Data**` · `<QuickCheck>` · (~1 min)
- Task: "125.09 ± 0.21 (statistical) ± 0.11 (systematic) GeV. With four
  times the data, each part." Answer: 0.21 ÷ 2 = 0.105; 0.11 stays;
  together 0.24 → 0.15.

### Writing a result, answer, recap (5 min)

**51.** `# Writing a Result with Its **±**` · default · adapt L08 slide of the
same title · (~2 min)
- Table, two rows: "as the program prints it: 852.4 ± 7.901054781905178";
  "as it is written: 299 852.4 ± 7.9 km/s, the standard error of 100
  runs".
- `note-text`: ± to two significant digits; value to the same decimal
  place; the unit and how the ± was found.
- Note: **Say:** digits beyond the ± claim a precision nobody has. With
  the blocks' ±: 299 852 ± 15 km/s. Steps of a calculation on these slides
  keep one digit more than the result.

**52.** `# The ± of Michelson's Mean and Its Distance from the Reference
**Value**` · default · NEW · Answer · (~2 min)
- A three-row table: "± 7.9 km/s: s ÷ √100, if the 100 runs were
  independent"; "± 15 km/s: from the five block means"; "117.9 km/s above
  the reference 299 734.5 km/s: an offset shared by all runs".
- Last line, the exit object: "299 852 ± 15 km/s; 118 km/s, 7.7 standard
  errors, above the reference 299 734.5 km/s."
- Note: **Say:** a ± says how far the number would move if the same
  experiment were repeated. It cannot say what all repetitions share. The
  handover line of 1.3.

**53.** `# **Recap**` · default, one table · (~1 min)

| Part | You can now |
|--|--|
| **Counts** | write a count as n ± √n and a share as n ÷ N ± √n ÷ N, and carry a ± through an expression by a nudge |
| **Gaussian** | turn a distance into z and read 68.3, 95.4, 99.7% |
| **Mean** | find s ÷ √N, test it on blocks of runs, compare two numbers, and tell a statistical uncertainty from an offset |

- Note: one number per row: 532 ± 23 and 1.937 ± 0.019 s; 67 of 100 inside
  ± s; 7.9 against 15 km/s, z = +2.9, 117.9 km/s.

### Skip list (lecture page, "For the lecturer")

In this order: on slide 20 the two nudge buttons only, no widening of σ
and no move of the rate (−1; the demo to cut short first); slide 23 (−1.5;
slide 24's figure shows the points); slide 40 (−1). No clips in this deck.
Props: none by default (phones); optionally two dice per student laid on
the desks before the lecture (+2 min), chalk for the tally. The deck is
9 min above the band's lower edge: the skip list is for a slow day, not for
the plan. (The first draft's first skip, two counts added, is now For the
Curious 10.)

## 3. Mathematics: the ladders

Each notion, its five rungs and the slides that carry them. Every rung is
visible on a slide; the "Words" column names the card or `note-text` that
holds the everyday sentence.

| Notion | Picture | Words | Symbols, one per slide | Number through it | Check |
|--|--|--|--|--|--|
| n ± √n | 10 bars; 11 dice | 13 `note-text` | n (15) | 10 097 ± 100 (15) | 14 simulation; 15 the bar at 4; 16 bars against the expected line |
| s on a table (recall) | 10 | 12 recall line and the line in words | none new | 854.4 + 1673.9 + … = 9636.0; √(9636.0 ÷ 2607) = 1.92 (12) | 13: against √3.87 = 1.97 |
| The expected line | 14 stepped line | 14 `note-text` | none | 508 at 4 (14) | For the Curious 1: Poisson's expression gives 508.4 |
| Share and its ± | 9 table | 17 card | n ÷ N, √n ÷ N (17) | 57 ÷ 2608 = 2.19 ± 0.29% | Quick check 18; large share in For the Curious |
| A factor | – | 19 `note-text` | none new | 0.5162 ± 0.0051 per s (19) | 1.0% before and after |
| Propagation by a nudge | 20 band on the curve | 20 `note-text` | none new (*h* in For the Curious) | 1.9372 → 1.9183, 1.9566 (20) | 20: the band read off the curve; seminar: simulated draws |
| z | 22 second axis | 22 card | z (22) | (1070 − 852.4) ÷ 79.0 = +2.75 | 28 counting; reused 41, 43, 45 |
| Gaussian | 23 markers; 24 points | 23 `note-text` | *e* (24); μ, σ (25) | 0.61, 0.14, 0.011 (24); top 25.2 per bin (26) | 26: curve against bins; 27 demo; 28: 67 and 97 of 100 |
| Squares rule | 31 table; 32 triangle | 31 words card ("deviation"); 33 `note-text` | σ₁, σ₂ (33) | 3, 4 → 5; 79.0, 79.0 → 111.7 (34) | 32 simulated sums; For the Curious 10: √260 both ways |
| s ÷ √N | 6 two bars | 36 `note-text` | σ_x̄ (36) | 790 ÷ 100 = 7.9 (36); s√N: 158.0, 790 (35) | 37 the machine's ± beside it; 38 `MeanSpread`; 39 intervals |
| Comparing two numbers | 45 figure | 45 card | x̄₁, x̄₂ (45); \| \| (46) | 70.7 ÷ 24.6 = +2.9 (45) | 45: σ₂ = 0 gives slide 41; 46: 0.4% |
| Statistical, systematic | 42 blocks | 47 table | σ_stat, σ_syst (47) | 17.7 against 34.4 and 32.4; ± 15 (43) | 48 band; 49 the PDG entry |
| *c* | 4 line | 41 card | *c* (41) | 299 792.458; reference 299 734.5 | – |

Rules for the builder: every `$$` block on the main path (slides 26, 33,
45) is followed by an FS block with the deck's numbers (checker 6.6); the
unit is carried through every step ((km/s)² on slide 5); a letter is named
and read aloud on the slide where it first appears; "rate", "interval",
"share", "height" stay words; z keeps its sign everywhere
((value − reference) / uncertainty), and |z| is what the table of slide 46
reads. Recalled, not laddered: Σ, x̄, s, N − 1, √, the histogram, the error
bar; π is named on slide 24's card and registered (D4). `FormulaSteps` is
used in its one stated subset for all decks (\div, \frac, \times,
\approx, \leftarrow, |, e^{}, %); every division in an FS step is a
stacked fraction, ÷ stays in captions, tables, quick checks and notes.
Check that `|`, `e^{…}` with a fraction in the exponent, a fraction under
√ and the superscript characters render before writing slides 12, 24
and 46.

Layout against overflow (CI fonts are 15–20 px taller; a stacked fraction
is taller than a line with ÷): slides 22, 24, 25 and 26 use `grid-side`
(figure about 3:2, the card and FS beside it); slide 36 holds a symbol
card, one FS and one `note-text`, its table of N = 1, 4, 16, 100 is slide
38's caption; slide 45 holds a card, the `$$` block and one FS, the tail
table has slide 46 to itself. Look at these six, and slides 5, 12 and 31
(fractions with long numerators), at every click.

## 4. Demos

Build order: `PoissonCounts`, `GaussianAreas`, `AddInSquares`, the
`MeanSpread` port with `mode="band"`; then `PropagateBand` and
`MeanSpread`'s "in a row" switch (both priority 2).

### With the room: doubles in ten rolls (slide 11)

Props: by default a phone per student with any roller of two dice; option:
two dice per student, on the desks before the lecture (8 min instead of 6).
Steps: ten rolls, count the doubles, hands up per count. Expected
(computed): mean 1.67; shares of 0, 1, 2, 3, 4+ doubles 16.2, 32.3, 29.1,
15.5, 7.0%; expected tallies for 30 students 4.8, 9.7, 8.7, 4.7, 2.1; for
20, 30, 40, 60 students the room's total is 33 ± 6, 50 ± 7, 67 ± 8,
100 ± 10. The scatter of one student's count is
1.18 = √(10 × (1 ÷ 6) × (5 ÷ 6)) against √1.67 = 1.29: the ratio,
√(5 ÷ 6) = 0.91, does not depend on the
number of rolls; it goes to 1 as the chance per roll gets small. The slide
does not ask for the room's s: slide 13 uses the room's total and the
tallies.

### Existing: `MeanSpread` (slides 38, 48; For the Curious 8)

Port to the kit (`DemoFrame`, `useDemoSync`, `fmt.js`). Changes: data by
`src="data/p09_michelson.json"` as a list of 100 values in file order (today
it reads counts per 0.1 °C); props for the unit ("km/s"), the axis (600 to
1100), the noun ("measurements") and the chips (1, 4, 16, 20, 100); draws
**with replacement**. Readout: "spread of the means" beside "s ÷ √N =
79.0 ÷ √N". Header numbers to check (computed with a Python seed; since
the build the demo replays the stored draws of the data script, 80.6, 38.9,
19.1, 17.1, 7.90): random 79.5, 39.5, 19.6, 18.0,
7.9 against 79.0, 39.5, 19.8, 17.7, 7.9. Instruction line: "Pick how
many measurements go into each mean."

`mode="band"` (slide 48; replaces the design's `SystematicShift`):

- Draws: the 100 values as a dot strip over "speed − 299 000 (km/s)"; a
  `--dim` line at the reference (prop, 734.5); the mean as a line with a
  band of ± s ÷ √N.
- Model: the mean stays 852.4 and s stays 79.0 for every N; only the band,
  s ÷ √N, changes. Nothing is simulated and no run is added to the strip.
  Label under the readout: "if the same mean and spread held with N runs".
- Controls: chips for N (20, 100, 400, 10 000); reset.
- Printed: mean ± s ÷ √N (the ± to two significant digits); mean − reference
  in km/s; z from the unrounded numbers. N = 20: ± 18, 117.9, 6.7; 100:
  ± 7.9, 14.9; 400: ± 4.0, 29.8; 10 000: ± 0.79, 149 (computed, exact in
  this model).
- Instruction: "Add runs: watch the band and the distance to the line."

Switch "random or in a row" (priority 2; For the Curious 8 only): every
window of N neighbouring runs, 97 windows for N = 4, 85 for 16, 81 for 20;
chips above 20 disabled; in a row 55.7 (N = 4), 34.5 (16), 32.4 (20).

### NEW: `PoissonCounts` (slide 14; priority 1)

- Draws: bars over "particles in 7.5 s" (0 to 14) for the 2608 intervals of
  `p09_rutherford.json`; after "simulate", a second set of bars in the
  accent; after "average of 1000 simulations", the average bars as a
  stepped `--dim` line.
- Simulation: one interval is 100 000 moments, a particle in each with
  chance mean ÷ 100 000; the count is the number of particles. The
  component may draw that count with any exact sampler for it; the header
  says which. Nothing in the component uses Poisson's expression.
- Controls: a slider for the mean (0.5 to 100; the axis rescales);
  "simulate 2608 intervals" (seeded, so the note can quote it); "average of
  1000 simulations"; a tick box "± √n" that adds the bars of slide 16;
  reset.
- Printed: mean, √mean, s of the counts shown (data: 3.87, 1.97, 1.92);
  for the bar under the pointer: its value, and after the average its mean
  and its spread over the 1000 sets (at 4: about 508 and about 20, *to
  compute*).
- The data script computes the same average over 100 000 sets for the mean
  3.8715 and writes it to `p09_rutherford.json`: slide 16's figure and the
  "8 of 12" use those numbers, because 1000 sets leave ± 0.6 on the bar at
  4, enough to move it across its error bar.
- Instruction: "Choose a mean, then simulate 2608 intervals."

### NEW: `GaussianAreas` (slide 27; priority 1; tail mode is P11's)

- Draws: a Gaussian over "speed − 299 000 (km/s)" with a second axis in z;
  the area between μ − zσ and μ + zσ shaded; the histogram of the 100
  values behind it, switchable.
- Controls: sliders μ (700 to 1000), σ (20 to 150), z (0 to 4, step 0.01);
  buttons z = 1, 2, 3; prop `mode="central"`; reset.
- Printed: the shaded share in % (68.3, 95.4, 99.7; 95.0 at 1.96; 99.6 at
  2.9), the two ends in km/s (773.4 and 931.4 at z = 1), and, with the
  histogram on, how many of the 100 values lie inside (67, 97, 100).
- Instruction: "Set z and read the shaded share."

### NEW: `AddInSquares` (slide 32; priority 1)

- Draws: left, a right-angled triangle with sides σ₁ and σ₂ and its long
  side; right, three histograms on one axis: 2000 draws of the first
  deviation, of the second, of their sum. Labels say "first deviation",
  "second deviation", "their sum"; the words "miss" and "error" are not
  used, nor the letters a and b (the line's, from P10 on).
- Controls: two sliders (0 to 100, any unit; presets "3 and 4", "79 and
  79", "10 and 1"); "draw again"; reset.
- Printed: √(σ₁² + σ₂²) beside the spread of the 2000 sums (5 beside
  about 4.9), and σ₁ + σ₂ in `--dim` for comparison (7).
- Instruction: "Set two uncertainties; compare the long side with the simulated
  sum."

### NEW: `PropagateBand` (slide 20; priority 2: the table of slide 20 stands in)

- Draws: the curve "mean interval (s) = 1 ÷ rate (per s)" for rates 0.1 to
  1.0; a vertical band x ± σ, the horizontal band it maps to, and the
  tangent at x in `--dim`.
- Controls: sliders x (0.2 to 0.9) and σ (0.001 to 0.1); buttons "nudge
  +σ" and "nudge −σ" that mark the end point and print its row; reset. The
  function is a prop, so another deck can pass its own.
- Printed, from the four-digit inputs shown: the output at x, at x + σ and
  at x − σ with the two changes; the result with its ±. Opening state:
  0.5162 → 1.9372 s; 0.5213 → 1.9183 s, −0.0189 s; 0.5111 → 1.9566 s,
  +0.0194 s; 1.937 ± 0.019 s (computed). σ = 0.05: 1.766 and 2.145 s,
  −0.171 and +0.208 s. Rate 0.2, σ = 0.0051: −0.124 and +0.131 s.
- A histogram of simulated outputs is not drawn on the main path (the
  seminar does that, example 5).
- Instruction: "Nudge the rate by its ±; read the change of the interval."

All components: data by `src`, no constants in the component; symbol labels
from `notation.json`; every state passes `scripts/check-demos.mjs`.

## 5. The machine check and the CERN link

### Machine check (slides 37 and 44)

Two slides, as design 6.1 row 10: slide 37 puts the machine's answer
beside the hand number s ÷ √100 = 7.9 km/s, where that number first exists
(slide 36), inside minutes 50 to 80; slide 44, `part="check"`, holds the
check line where the checking numbers exist (slides 41 and 43), 17 min
before the end. Both slides show the same real run.

- **Prompt as a student writes it:** "Here is `morley.csv`, Michelson's
  measurements of the speed of light. What is the speed of light from these
  100 measurements, with its uncertainty?"
- **As a specification:** "`morley.csv`: `Expt` 1–5 (blocks of 20
  consecutive runs), `Run` 1–20, `Speed` = measured speed of light in km/s
  minus 299 000. Give the mean with its standard error and say what the ±
  covers. Give the five block means and say whether their scatter agrees
  with s ÷ √20. Compare the mean with the reference 299 734.5 km/s, in
  standard errors."
- **Run on:** two current chat tools, one of them with code execution, on
  the build day; the slide records the tool, the date and whether code ran.
  The full prompts and answers go on the lecture page under "Machine
  check".
- **Expected failure, an expectation to confirm by the real run:** the
  answer 299 852 ± 8 km/s given as the whole result, the ± read as the
  whole uncertainty, perhaps with "close to the modern value". If the real
  run already names the blocks or the systematic, the slide shows that, and
  the check is still done by hand.
- **The check, both numbers derived before slide 44:** the distance to
  the reference, 117.9 km/s = 14.9 standard errors (slide 41); the scatter
  of the five block means, 34.4 km/s, against 17.7 (slide 43).

### CERN link (slide 49)

- The Particle Data Group's listing of the Higgs boson mass: the entry of
  the combined ATLAS and CMS measurement, 125.09 ± 0.21 (stat) ± 0.11
  (syst) GeV (Phys. Rev. Lett. 114, 191803, 2015; arXiv:1503.07589).
- Address for the `note-text`: `https://pdglive.lbl.gov` → H → mass
  (*verify* the direct address and that the entry is still listed with both
  parts in the current edition; name the edition on the slide).
- The three things the note says for a room that has not met them: what
  the Particle Data Group is, what GeV is, where and when the Higgs boson
  was found.

## 6. Recap, For the Curious, Check Yourself, glossary

**Recap:** slide 53.

**For the Curious** (`layout: section`, `# For the **Curious**`, 0 min):

1. "The Expected Number of Intervals with n **Particles**": FS
   `share = \frac{e^{−x̄} x̄ⁿ}{1 × 2 × … × n}`, x̄ = 3.87: n = 0: 0.0208,
   54.3 intervals (57 seen); n = 4: 508.4 (532 seen); the 15 values of 1.2
   beside the averages of the simulations: the expression is the shortcut
   that gives the same numbers. Pattern: parked 09 deck "From Binomial to
   Poisson" (its derivation is not reused).
2. "A Count with a Large Mean Is Nearly **Gaussian**": `PoissonCounts` at
   mean 100 with a Gaussian of μ = 100, σ = 10. Counts from 90 to 110 hold
   70.65%; the Gaussian from 89.5 to 110.5, half a count added at each
   end, holds 70.63%; from 90 to 110 it holds 68.3% (all three computed).
3. "How √n Compares with **n**" (the main path's slide 17 of the first
   draft): n = 4: ± 2, 50%; 25: ± 5, 20%; 100: ± 10, 10%; 400: ± 20,
   5%; 10 000: ± 100, 1%; relative uncertainty = √n ÷ n.
4. "The ± of a Share Near One **Half**" (no letter p: a share stays a
   word): FS `± = \frac{√n}{N} × √(1 − share)` → 67 of 100:
   `= \frac{√67}{100} × √0.33` → `= 0.0819 × 0.574` → `= 0.047`:
   0.67 ± 0.047, which holds 0.683. For 57 of 2608 the last factor is 0.99
   and the ± stays 0.0029: for a small share the last factor is 1, the form
   of slide 17. From L10 "An Error Bar on a Share", rewritten without its
   p(1 − p).
5. "A Small Nudge h and the **Slope**": symbol card "h: a small nudge of
   the input"; FS `slope = \frac{interval at (rate + h) − interval at
   rate}{h}`: h = 0.1: −3.14; 0.01: −3.68; 0.001: −3.75 s²; σ_interval =
   |slope| × σ_rate = 3.75 × 0.0051 = 0.019 s (computed). The word is
   "slope", never "steepness". (Off the main path: *h* is first on a main
   path in P10, slide 11.)
6. "Relative Uncertainties of a Product or a **Ratio**": they add in
   squares; a count known to 1.0% and a clock known to 0.5% give a rate
   to √(1.0² + 0.5²) = 1.1%; 1 ÷ rate keeps 1.0% (0.019 ÷ 1.937).
7. "The Squares Rule Written **Out**": (first + second)² = first² + 2 ×
   first × second + second², on the four cases of slide 31: the middle
   term is +24, −24, −24, +24, mean 0. (Words, not a and b: those letters
   are the line's.)
8. "Means of 20 Runs, Random or in a **Row**": `MeanSpread` with its
   switch: about 18 against 17.7 at random, 32.4 for the 81 windows in a
   row (only if the switch is built).
9. Optional, after verification: Michelson's corrections to vacuum and his
   own ±.
10. "Two Counts Added: the Squares Rule Gives the Root of the **Sum**" (the
    main path's slide 35 until the 2027 timing convention): card "57 ± 7.5
    intervals with no particle, 203 ± 14 with one"; FS `57 + 203 = 260`;
    `± = √((√57)² + (√203)²)` → `= √(57 + 203)` → `= √260 = 16.1` →
    `260 ± 16`. 260 is a count too, and its own root is 16.1: the squares
    rule and the root rule for counts agree.

The first draft's "Why N − 1" (Michelson's four runs) is not in P9: the
derivation of N − 1 is P8's For the Curious 1, with its numerical check on
P8's main path; P9 slide 5 recalls N − 1 with one number and no reason.

**Check Yourself** (`layout: section`, `# Check **Yourself**`, `<MCQ>`,
answers on the workbook page):

1. A bin holds 900 events. Its ±: **30** (not 900, 450, 9).
2. 25 independent measurements have s = 10 mm. The standard error of their
   mean: **2 mm** (not 10, 0.4, 5).
3. Two independent uncertainties of 6 and 8 combine to: **10** (not 14, 2,
   7).
4. A result is 10.0 ± 0.3; an exact reference is 11.2. z is: **−4 (4
   standard errors below)** (not −1.2, −0.3, −40).
5. With four times the data, which part of "± 0.21 (statistical) ± 0.11
   (systematic)" halves: **the statistical one**.
6. The share of a Gaussian's values within two widths of its centre:
   **95.4%** (not 68.3, 99.7, 90).
7. A counter registers 400 events in 100 s. The rate with its ±: **4.00 ±
   0.20 per s** (not 4.00 ± 0.05, 4.00 ± 2.0, 400 ± 20).

**Glossary** (`glossary/09.md`; meanings from `terms.json`; "First on" = the
slide title):

| Term first defined here | First on |
|--|--|
| count | One Count and Its ±: n ± √n |
| uncertainty: the ± of a result | One Count and Its ±: n ± √n |
| scatter: the spread of repeats about what is expected | A Count Scatters by About Its Root |
| Poisson scatter | A Count Scatters by About Its Root |
| simulation | Counts Simulated for a Chosen Mean |
| relative uncertainty | From a Count to a Rate |
| propagation | The ± of the Mean Interval by a Nudge of the Rate |
| z | The Distance from the Centre in Widths: z |
| width: σ of a curve | The Centre μ and the Width σ of the Curve |
| Gaussian | The Gaussian Curve and the Height of Its Top |
| deviation: how far one measurement lies from the long-run mean | The Four Sums of a Deviation of ±3 and a Deviation of ±4 |
| adding in squares (quadrature) | Independent Uncertainties Add in Squares |
| independent measurements | Independent Uncertainties Add in Squares |
| standard error | The Mean of N Measurements: s ÷ √N |
| drawing with replacement | 1000 Means of N Measurements Drawn at Random |
| statistical uncertainty | Statistical and Systematic Uncertainty |
| systematic uncertainty | Statistical and Systematic Uncertainty |
| systematic error (offset) | Statistical and Systematic Uncertainty |

Each term is visible on its slide: "uncertainty" on slide 15's click,
"scatters" and "Poisson scatter" in slide 13's `note-text`, "simulated" in
slide 14's, "relative uncertainty" in slide 19's, "propagation" in slide
20's, "width" on slide 25's card, "deviation" on slide 31's card, "each
value put back" in slide 38's, "a systematic error" in slide 47's. The four
words for variation (spread, width, scatter, uncertainty) take their
meanings from design 6.2 and `terms.json`; a row whose term `terms.json`
places first in an earlier deck is dropped here. Defined again here in the
list's words: mean, standard deviation, spread, histogram, bin, error bar,
share.

## 7. The seminar: NumPy

Page: the 2027 seminar page of week 9, started from
`lectures/workbook/parked/seminars/seminar_09_numpy.md` (its Part 1 and its
page shape; its fitting examples belong to P10). Recipe:
`docs/seminar-page-recipe.md`. `<!-- ~120 min -->`. Today's question: "How
sure is a number, and how do you check the ± a program hands you?" Nothing
handed out; every output on the page printed by a real run on the build
day.

**Part 1 · Set up (12 min).** The fixed Part 1 block of
`docs/seminar-page-recipe.md`, copied as it stands there: a new folder
`~/uncertainty-s09`; the environment `analysis` in the recipe's one tested
form (decided there, on Windows and macOS, between P7's single replacing
`conda create … --yes` line and the two-branch form), always with
`-c conda-forge`, `python=3.14` and the week's library, `numpy`; `conda
activate analysis`; `conda env export --from-history > environment.yml`.
Then this week's lines: `python -c "import numpy; print(numpy.
__version__)"`; fetch the two open files once with `curl -O`: `morley.csv`
(section 1.1) and, for Part 3, `newcomb.csv`
(`https://vincentarelbundock.github.io/Rdatasets/csv/MASS/newcomb.csv`, 66
rows, 200 on 17 Dec 2026). **Check:** `wc -l` gives 101 and 67.

**Part 2 · Showcase (40 min + card 3 min).** Each one script of at most
25 lines, run by the lecturer.

1. **The mean of 100 measurements and its ±, and the same asked of an
   LLM.** `np.genfromtxt("morley.csv", delimiter=",", names=True)`;
   `speed.mean()`, `speed.std(ddof=1)`, `/ np.sqrt(speed.size)`. Output
   (computed): 852.4, 79.01, 7.90. Then the machine-check prompt live,
   under-specified and as a specification. **Notice:** `std()` without
   `ddof=1` divides by N: 78.61. **Ask the room:** which of the two answers
   do you trust, and what would you check first?
2. **Five blocks of 20 runs as the rows of an array.**
   `speed.reshape(5, 20)`, `.mean(axis=1)`, `.std(ddof=1)` of the five,
   `/ np.sqrt(5)`. Output (computed): 909.0 856.0 845.0 820.5 831.5; 34.37;
   15.37; beside `79.01 / np.sqrt(20)` = 17.67. **Ask the room:** which ±
   goes into the report, 7.9 or 15?
3. **A ± checked by simulation.** `rng = np.random.default_rng(2027)`;
   `rng.choice(speed, size=(10_000, 100)).mean(axis=1).std(ddof=1)` (about
   7.9, *to compute*); the same line with `np.median(..., axis=1)`: the ±
   of a median, for which the lecture gave no expression (*to compute*).
   **Notice:** simulation gives a ± where no formula is at hand.
4. **Counts: the 1910 table and simulated counts.** The two rows of the
   table typed as arrays; `np.repeat(particles, intervals)` rebuilds the
   2608 counts: mean 3.8715, `std(ddof=1)` 1.9225, `np.sqrt(mean)` 1.9676
   (computed); `rng.poisson(3.87, 2608)` beside it (*to compute*). **Ask
   the room:** with a mean of 100 per interval, how far would the counts
   scatter?
5. **Propagation by a nudge and by simulation.** `rate = 10097 / 19560`,
   `sigma_rate = np.sqrt(10097) / 19560`;
   `1 / (rate + sigma_rate) - 1 / rate` (−0.0191) and with `- sigma_rate`
   (+0.0195); `(1 / rng.normal(rate, sigma_rate, 100_000)).std()` (0.0193
   with seed 2027, computed). The common mistake beside its fix: the same
   with `sigma_rate = 0.1`, where one ± no longer describes the result: the
   nudge gives −0.314 and +0.465 s, and the 16th and 84th percentiles of
   the simulated intervals, `np.percentile(..., [16, 84])`, are 1.625 and
   2.403 s, −0.312 and +0.466 from 1.937 (computed, seed 2027; stable to
   0.005 over seeds). The fix: quote the two ends, not one ±. The variable
   is `sigma_rate`, never `s` (s is the standard deviation). Not 0.2: there
   0.5% of the draws are at or below zero and `1 / rate` has no meaning.

**Library card:** `np.genfromtxt`, `np.array`, `.size`, `.mean`,
`.std(ddof=1)`, `np.sqrt`, `np.median`, `np.percentile`, `.reshape`,
`axis=`, `np.repeat`, `np.random.default_rng(seed)`, `rng.choice`,
`rng.normal`, `rng.poisson`, `np.abs`.

**Part 3 · The problem, in pairs, any tools, LLMs expected (50 min).**
File: Newcomb's 66 measurements of the passage time of light over a known
distance, 1882 (MASS `newcomb` via Rdatasets; the time in millionths of a
second is 24.8 + value ÷ 1000; the reference value on this scale is 33.02,
from the R help page read on 17 Dec 2026, origin Stigler 1977, *verify*
with facts item 11; licence as for `morley`, *verify*). Question: "What
passage time did Newcomb measure, with its ±, and does it agree with the
reference value?"

- **Predict** (5): the size of the ± as a share of the spread of one
  measurement (√66 is about 8); agree or not, and one reason.
- **Solve** (25): the mean, s, s ÷ √N, z against 33.02. Computed: 26.21,
  10.75, 1.32, z = −5.1.
- **Check the machine's work** (10): (1) the smallest and largest value by
  eye: −44 and −2 lie far from the other 64; did the machine keep them,
  drop them, or not say? (2) without them: 27.75, 5.08, 0.64, z = −8.3: the
  tidier sample is farther from the reference; (3) the ± of the mean by
  simulation against s ÷ √N (1.32 both ways, computed); the first three
  values' mean by hand.
- **Hand in** (10): the recipe's fixed hand-in block: the script,
  `environment.yml`, one result line, and the check log of three lines
  "the prediction, the check, its number", kept in `AI_USE.md` (the file
  every seminar adds to from Seminar 1 on). This week's result line:
  "value ± uncertainty, unit, how the ± was found, z; what the ± does not
  cover".
- Folded: Hint 1 (how the file codes the time); Hint 2 (`ddof=1`); Hint 3
  (`data[data > 0]`); one solution with its real output. Variant: the same
  on a column of the student's project data.

**Part 4 · Show and discuss (15 min).** Two or three pairs show their
line. Questions with folded answers: who dropped the two values, and on
what ground; why does dropping them make the disagreement larger (the ±
halves, the offset stays); what would Newcomb have needed to find the
offset (a second method). The idea in one sentence: a ± from scatter is
checked by simulation; an offset is found only against another
measurement.

**Optional, if the room is fast:** the speed from the passage time
(distance 7442 m, *verify*), with its ± by a nudge and by simulation.

**Your project (optional):** one number of your project with its ±, how
the ± was found, and one thing that could shift every value the same way.

## 8. Timing

| Part | Slides | Minutes by the notes |
|--|--|--|
| Opening | 1–6 | 10.5 |
| Counts | 7–20 | 35 |
| Gaussian | 21–29 | 17.5 |
| Mean | 30–50 | 46 |
| Writing a result, answer, recap | 51–53 | 5 |
| **Main path** | **53** | **114** |

Timed on the shared brief's convention (a demo slide 3 min plus 1 per
predicted press beyond three; a FormulaSteps slide 2 to 3; the room 6,
stated; no clips). Inside the band 105–145 and the aim of 110 to 118. With
dice on the desks: 116. If `PropagateBand` is not built: 112.5 (slide 20 as
a table, 2.5 min). Presses per demo slide: 14 four, 20 four, 27 three, 32
three, 38 four, 48 three. The machine check is two slides (D3): the
machine's answer on slide 37 at minutes 77.5 to 80, the check on slide 44
at 94.5 to 97, 17 min before the end. The last new idea is on slide 47,
which ends at minute 103; 11 min follow: a demo, the CERN entry, a quick
check, writing a result, the answer, the recap. Counted inside the 114:
data cards 5, room 6, six demo slides 21, machine check 5 (two slides of
2.5), CERN 2, four quick checks 4, three recall slides 6.5. For the
Curious, Check Yourself, Glossary and Symbols: 0 min.
Seminar: 120 min (12 + 43 + 50 + 15).

## 9. Reuse and what is left out

| From 2026 | Goes to |
|--|--|
| L08 slide 2 (quote) | slide 2 |
| L08 "The Mean", "Variance and Standard Deviation" | slide 5, on four runs |
| L08 "The Gaussian Curve", "The Areas Under the Gaussian", "The Gaussian Check in Numbers" | slides 22–28, built in four states |
| L08 "The Standard Error of a Mean", "The Spread of 1000 Means", "What ± One Standard Error Means", "What an Error Bar Shows" | slides 36, 38, 39, 16 |
| L08 "Means of 1000 Hours, Random or in a Row" | slide 43's third row; For the Curious 8 (the switch) |
| L08 "Writing a Result with Its ±" | slide 51 |
| L14 "Comparing Two Numbers", "Two Kinds of Uncertainty" | slides 45–46, 47 |
| L10 "An Error Bar on a Share" | slide 17 (√n ÷ N); its p(1 − p) form in For the Curious 4 |
| Parked 09 deck "√N, Checked on the Mass Column", "From Binomial to Poisson" | patterns for slide 13 and For the Curious 1 |
| L08 "Error Propagation: Sums and Factors" | For the Curious 6 |
| L08 "Why N − 1" | not in P9: P8's For the Curious 1 |

Not reused: L08's covariance block, "When Hours Are Not Independent" and
the yearly-means block (their lesson is carried by the five blocks), "The
Gaussian in Python" and "How the Standard Error Shrinks with N" (the
seminar's), every number of the generated weather log, the D⁰ lifetime, the
Vilnius July check.

## 10. Gates and house rules

Gates: `pnpm qa --only 09-uncertainty-of-a-measurement` with the style
checker failing; `pnpm timing:check`; `node scripts/slide-words.mjs
09-uncertainty-of-a-measurement --max 25`; `scripts/check-demos.mjs` for
the components; `mkdocs build --strict` (without `-q`); contact sheets read
in batches; FS slides and demos looked at on every click; heavy renders
under `flock /tmp/slidev-stage-shots.lock`. Figures regenerated only with
`~/micromamba/envs/figures/bin/python figures/src/build.py --only counts`;
`grep -c '<image'` = 0.

House rules: no library call on a slide; no question-first slide (the
question lives in `**Ask:**`); no slogan; no other lecture named in visible
text; U+2212; a thin space from five digits, four-digit numbers closed;
no space before %; a stacked fraction in FS and `$$`, ÷ in running
arithmetic, "/" only in code and paths; no Python on a slide but the
machine check's; "error" only in "error bar", "standard error",
"systematic error", "error message"; every figure vector, no title inside
a plot; axes "quantity (unit)"; a deck never sends the room to a file; no
"made up" label; no forward reference in a note.

**Depends on, before P9 is built:**

- The style-guide update promised in design 6.6. `docs/style-guide.md`
  still says a demo is marked `class: live` (2.4) and a card is
  `card card-primary card-glass` (3). This brief follows the design: design
  6.1 (`class: demo`, `class: room`; `class: live` only for a terminal) and
  design 6.2 (`card card-primary`, no `card-glass`) supersede style guide
  2.4 and 3. If the style guide has not been updated on the build day, the
  builder follows this paragraph, not the style guide.
- Style guide section 5 (division, percent, thousands) and its new
  section "Mathematics" (when Python stands on a slide), with
  `check-style.mjs` and `fmt.js` enforcing them; `FormulaSteps` with the
  one stated subset (\div, \frac, \times, \approx, \leftarrow, |, e^{},
  %).
- The one merged `notation.json`, built before P10: the changes of D4 (*h*
  first on a main path in P10, slide 11; "| |: the size of a number";
  "σ₁, σ₂: two independent uncertainties"; π; μ as "the centre of a
  model: the one number of a constant model (P10), a Gaussian's centre
  (P9, P11)"); x̄₁, x̄₂ as "the two means compared".
- The design's tables 7 and 9: `SystematicShift` becomes
  `MeanSpread mode="band"`; `PropagateBand` prints the nudge rows. Design
  6.1 row 10: the machine check as two slides (answer part, `part="check"`).
- `terms.json` and design 6.2: "drawing with replacement", "systematic
  error (offset)"; the four words for variation (spread, width, scatter,
  uncertainty) and "deviation" as used here.
- `docs/seminar-page-recipe.md`: the fixed Part 1 block (its tested form)
  and the fixed hand-in block with `AI_USE.md`.
- Design 5's ledger row for the ± of a share: √n ÷ N × √(1 − share),
  "small share: the last factor is 1".

## 11. Facts to verify before or during the build

1. **D1:** the reference 734.5 on the scale of `morley` and its origin, in
   Stigler 1977, Table 6. Record on the lecture page why it differs from
   *c* ÷ n: for Annapolis in June 1879 (about 25 °C, sea level, visible
   light) n − 1 is 2.7 to 2.9 × 10⁻⁴ (*verify* with a refractive-index
   formula for the paper's own temperature and pressure), *c* ÷ n = 299 705
   to 299 712 km/s, 22 to 29 km/s under 299 734.5. To check against
   Michelson's paper: mean in air 299 852; + 12 temperature; + 80 vacuum =
   299 944 ± 51; revised in 1882 to 299 910 ± 50; 12 + 80 − 34 = 58 (all
   from memory). If the 58 km/s cannot be explained: the left column of
   D1's table and the data-card line given there.
2. Rutherford and Geiger's table, entry by entry, against the 1910 paper;
   the source (polonium), the screen (zinc sulphide), the interval (an eighth of a
   minute), who counted and how the flashes were recorded (a microscope, a
   tape: nothing of this is said on slide 8 before it is read in the
   paper), the page range and the DOI; one open scan for the data card.
3. **Before slides 41–52 are built:** what the five sets of `Expt` are.
   R's `morley` says "five experiments, each consisting of 20 consecutive
   runs"; HistData says Stigler divided the 100 measurements, in time
   order, into 5 sets of 20. The brief writes "blocks of 20 consecutive
   runs" everywhere, which is true either way. Only if Michelson's paper
   shows five experiments of his own may slides 42, 43, 52 and the recap
   say "experiments", and slide 43's note name what changed between them.
4. Michelson: the dates 5 June – 2 July 1879, Annapolis, the length of the
   light path; the year and place of publication (1880, Astronomical
   Papers of the American Ephemeris, vol. 1; the volume is also cited as
   1882); his published value and ± (299 944 ± 51, later 299 910 ± 50 km/s
   in vacuum) before slide 47's last cell, its "If asked" or For the
   Curious 9 uses them.
5. The licence line for `morley` and `newcomb` on the data cards.
6. *c* = 299 792.458 km/s exact since 1983 (the definition of the metre).
7. The quote: Carveth Read, 1898, exact wording.
8. The PDG entry: 125.09 ± 0.21 ± 0.11 GeV (ATLAS and CMS, 2015) as listed,
   the current edition, the direct address; the year of the Higgs boson's
   discovery (2012) for the note.
9. The machine check's real answer on the build day (the failure in
   section 5 is an expectation).
10. Seeded numbers printed by the components and the figure scripts: slide
    14 (simulated s; the bar at 4 in two sets; its average, about 508, and
    spread, about 20, over 1000 sets), slide 16 (the averages over 100 000
    sets and that 8 of 12 bars still reach them), 32 (4.93), 38 (spreads
    of means), 39 (31 of 50; 68.6%).
11. Newcomb: the reference 33.02 and the distance (7442 m in the brief;
    7443.73 m is also cited): compute distance ÷ *c* and ÷ (*c* ÷ n) and
    record how 33.02 arises, as for item 1.
12. That `FormulaSteps` renders, in its stated subset, `|…|`,
    `e^{−\frac{z²}{2}}` (a fraction in the exponent), a fraction under √
    (slide 12) and the superscript characters (2.718², σ₁²).
13. The seminar's outputs marked *to compute*, and `std()` without `ddof`:
    78.61.
14. A phone roller of two dice that works without an account, for slide
    11's note.
15. That `check-style.mjs` counts the words of a table as the brief
    assumes (not counted): slides 43, 46, 47, 51 rely on it.

## 12. Critic notes

The review of 17 Dec 2026 raised 33 issues. All are applied above; where
the applied fix differs from the one proposed, the reason is here. Old
slide numbers are those of the first draft.

**Old → new slide numbers.** 1–16 unchanged; 17 → For the Curious 3; 18 →
17; 19 → 18 (new task); 20 → 21; 21 cut; 22–24 → 22–24; 25 → 25 and 26;
26–28 → 27–29; 29–33 → 30–34; 34 → 35; 35 → 36; 36–39 → 38–41; 40 → 37
and 44 (the machine check in two parts, section 13); 41 → 42; 42 → 43; 43 →
a row of 43 and For the Curious 8; 44 → 47; 45 → 48; 46 → 49; 47 → 50; 48
cut; 49 → 19; 50 and 51 → 20; 52 → For the Curious 5; 53 → For the Curious
10 (it was slide 35 until section 13);
54 → Check Yourself 7; 55 and 56 → 45 and 46; 57 → 51; 58 → 52; 59 → 53.

- **Issues 10 and 21, "keep the machine check before minute 80": not
  possible together with their other fixes.** The first draft reached it
  at minute 78. The fixes add before it: the rate and the nudge (5.5 min,
  issue 10), the two block slides (5, issue 21), the room at a realistic
  length (+1, issue 6), two counts added (1, issue 10), longer FS on slides
  12 and 24 (+1). They remove: slides 17 and 21 (3.5), the fourth section
  slide. That gives minute 90. Holding 80 would need the check before the
  numbers that check it, which is the forward reference issue 21 objects
  to. Chosen then: the complete check line at minute 90. Superseded by
  section 13, item 9: the check is split in two, the machine's answer at
  minute 77.5 beside the hand number 7.9, the check line at 94.5 (D3).
- **Issue 10:** slide 54 (quick check on a rate) went to Check Yourself 7
  to keep that minute; four quick checks remain (design: 4–6). The two
  slides 55–56 stay two (45, 46) after the move, so that the formula with
  its FS and the tail table with the new symbol | | do not share a slide
  (issues 15 and 32).
- **Issues 2 and 3:** the first of issue 3's two fixes is used (the first
  20 runs against the other 80, z = +2.9, 0.4%), so issue 2's sentence
  about "the first and fourth blocks, 3.3" is not on a slide; it is slide
  46's "If asked", with the factor of ten.
- **Issue 6:** 6 min with phones as the default, not 8; dice on the desks
  remain an option at 8. The "room preset" for `PoissonCounts` is not
  built: slide 13 uses the room's total and tallies, as the issue's first
  fix says.
- **Issue 7:** the simulated bar at 4 does not move "from 532": 532 is the
  table's value, the simulated sets average 508.4. Slide 15 shows 532, two
  simulated values and 508.4. With the 2608 fixed the bar scatters by 20.2,
  under √508 = 22.5, for the same reason as the dice (issue 5); the note
  says so.
- **Issue 8:** an average of 1000 sets leaves ± 0.6 on the bar at 4, and
  that bar misses its expected value by 23.6 against a bar of 23.1: the
  "8 of 12" could become 9. The button shows 1000 sets; the figure and the
  count use 100 000 sets from the data script. The simulation itself is
  defined on the slide (moments with a small chance), otherwise "simulated"
  would be the asserted thing.
- **Issue 9:** the two terms in the proposed step belong to different
  means (854.4 to 3.8715, 1672.1 to 3.87). The slide uses 3.8715 for both:
  854.4 + 1673.9.
- **Issue 11:** *h* leaves P9's main path, so the registry's "h: P9, P10"
  becomes P10 on a main path (D4).
- **Issue 15:** z signed needs |z| for the table, so the registry row
  "|a − b|" is widened to "| |" (D4).
- **Issue 18:** π is registered and named on slide 24's card; it is not
  counted among the eight new symbols (known from school).
- **Issue 24:** the two-digit rule is applied to results written "value ±
  uncertainty". Spreads compared in a table keep one decimal (79.0, 39.5,
  19.8, 7.9; 34.4 against 17.7), because the comparison with the demo
  (79.5 against 79.0) needs it; a count is written in full. The mean
  interval's nudge rows are computed from the four-digit rate shown
  (1.9183 and 1.9566, not 1.9181 and 1.9567), so a calculator agrees.
- **Issue 26:** both proposed reductions are used in part: the "in a row"
  switch leaves the main path (its number is a table row), and
  `PropagateBand` drops to priority 2 with a static fallback but keeps a
  slide, because it carries the course's "rate of change" thread (design
  3.2) and the deck then has exactly six demos.
- **Issue 1:** *c* ÷ n computed here (299 705 to 299 712 km/s). The origin
  of the 58 km/s in D1 is from memory and marked so.
- **Issue 31:** with σ = 0.1 the standard deviation of the simulated
  intervals is 0.45 to 0.46 depending on the seed; the page prints the two
  percentiles instead.

## 13. Cross-course coherence fixes (17 Dec 2026)

Applied above from the cross-course review of all 14 briefs; the numbers
are the review's findings. Only what touches P9 is listed.

1. **Division.** Every FS and `$$` division is a stacked fraction (slides
   5, 9, 12, 17, 19, 22, 24, 26, 31, 33, 36, 41, 43, 45; For the Curious 1,
   4, 5); ÷ in captions, tables, quick checks, notes and the recap ("/"
   gone from slides 11, 38, 39, 43, 47, 52, 53 and `MeanSpread`'s readout);
   FS written in the stated subset (section 3).
2. **Percent and thousands.** No space before % anywhere; four-digit
   numbers were already closed and five-digit ones spaced.
3. **a and b.** Slides 31 to 35 use σ₁, σ₂ and σ (slide 33's card), slide
   45 uses x̄₁, x̄₂ with σ₁, σ₂; `AddInSquares` and For the Curious 7 drop
   a and b; registry in D4.
4. **The ± of a share.** Slide 17 keeps √n ÷ N with the `**If asked:**`
   line "times √(1 − share): 0.99 here"; For the Curious 4 is rewritten
   without p as √n ÷ N × √(1 − share).
5. **Registry.** *h* first in P10, slide 11; μ as "the centre of a model";
   π; σ₁, σ₂; one merged `notation.json` (section 10). P9 uses no "<" or
   "≤", no i and no f.
6. **N − 1.** For the Curious 8 ("Why N − 1") deleted, 9 and 10 renumbered
   8 and 9; slide 5's recall line "N − 1 below the line, here 3", no
   reason.
7. **Hand-ons.** None of P9's change; its "Hands on" line already matches
   P10, P11, P13 and P14.
8. **Seminar.** Part 1 and the hand-in copy the recipe's two fixed blocks
   (`python=3.14`, `numpy`, `conda activate analysis`, `environment.yml`;
   the check log of three lines in `AI_USE.md`).
9. **Timing.** Re-timed on the convention (section 8): 114 min, 53
   slides. Demo slides by presses: 14 and 38 at 4 min, 20 at 4, 27 at 3
   (z = 1.96 and the move of μ to the note), 32 and 48 at 3; slides 34 and
   the old 35 at 2 each by the FS rule. The machine check is split (37 and
   44); to keep it inside minute 80 the old slide 35 (two counts added)
   became For the Curious 10 and slide 14 drops the mean of 16 to an
   `**If asked:**`.
10. **Links in words.** The lecture page names lectures by title, as
    links, with the notion in brackets; the two `**Say:**` lines (slides 3
    and 52) name the notion and no week; For the Curious 5 no longer says
    "as in week 10".
11. **Frame.** Data script `figures/src/p09_data.py`; figures `viz_counts_*`
    only; `aims` keys unchanged (`reproducibility`, `tool-agnosticism`);
    every title already had one bold keyword (slides 6, 31, 32, 33, 37 and
    44 retitled keep one).
12. **Words for variation.** "Error" as one measurement's distance from
    the long-run mean becomes "deviation" (slides 31 to 33, `AddInSquares`,
    slide 47's note); slide 6 says "the Uncertainty of Their Mean", slides
    32 and 33 "uncertainty", slide 13 "scatters"; glossary rows for
    uncertainty, scatter, width and deviation.
13. **Python on slides.** None, except what the machine check shows
    (section 2's preamble).

## 14. Changes after the review of 22 December 2026

From `2026-12-22-course-2027-review.md` (items 9.1 to 9.4 and 9.6, errors 5
to 8). The deck, its data script and the lecture page hold; where a section
above gives another number or slide, this one is newer. The deck has 77
slides and 122.5 min; the slide numbers above are the brief's own.

1. **Reference** (slides 4, 42, 45, 49, 56, 67). Three values for light in
   air: 299 734.5 (the R packages), 299 712 (*c* ÷ 1.00027, air at 24.7 °C;
   *c* − 80, Michelson's own step, gives 712.5), 299 700.5 km/s (*c* − 80 − 12:
   his + 12 is for the expansion of his screw, scale and tape, not for the
   air, and the file's values lack it). The mean lies 117.9, 140.4 and 151.9 km/s above them, 59.9 above *c* in vacuum. z is
   computed with the first, which gives the smallest distance.
2. **The root rule derived** (slides 38, 39, after s ÷ √N and the machine
   check, which so ends before minute 80): one roll is worth 1 or 0, mean
   of the squares 1/6 × 5/6 = 0.139, ten rolls 1.39, root 1.18; 100 000
   moments × 0.0000387 = 3.87, root 1.97. Slide 13's second row is the
   counts of 30 students (mean 1.67, s expected 1.18, √mean 1.29) in place of
   the room's total and √50.
3. **The squares rule on the file** (slides 34, 65): 50 sums of two runs
   scatter by 111.7 km/s in a shuffled order (1000 orders: 85.5 to 131.6),
   137.0 as measured. By day
   (slide 43): 4 of 18 days beyond |z| = 3.
4. **Two numbers compared** (slides 47, 48) on the parts of the 1910 tape,
   which are separate counts: 3.972 ± 0.053 against 3.757 ± 0.055, z = +2.8,
   0.5%. The first 20 runs against the other 80 (z = 2.9) are a quick check
   (slide 53), because their ± take the runs as independent; the two are
   compared, not combined: the result stays the plain mean, ± 15.
5. **Two numbers combined** (slides 51, 52): the Higgs boson mass of 2012,
   126.0 ± 0.4 ± 0.4 and 125.3 ± 0.4 ± 0.5 GeV, z = 0.8, weights 1 ÷ σ²,
   125.69 ± 0.42 GeV. The listing of the Particle Data Group (2015) stays in
   the quick check of slide 54 and in the notes.
6. **Error bars** (slide 16): the figure gives each count's distance from the
   line in its own ±; at 8 particles −3.4.
7. **Cut to pay for it:** the quick check "The Runs Needed for a Smaller ±"
   (now a question of Check Yourself), the second presses of the demos on
   slides 20 and 32.
