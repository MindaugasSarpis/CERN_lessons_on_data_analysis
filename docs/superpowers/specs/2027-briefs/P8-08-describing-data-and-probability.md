# Build brief · P8 · Describing Data and Probability

Date: 17 December 2026; revised the same day after the critic's review (24
issues; what was done with each is in section 9), and again in the
cross-course coherence pass (14 fixes; what changed here is in section 10).
Branch `ff2027`. Planning
only: this file changes no deck, page, component or script. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (the build
design; its section numbers are cited as "design 6.1") and
`docs/style-guide.md`.

**Changed in the deck on 22 Dec 2026** (the course review,
`2026-12-22-course-2027-review.md`, items 7.4 and 8.1 to 8.5, error 23; the
slide numbers in this brief are the old ones): the draws of four bills stand
right after the variance (slide 22); slide 37 is new, one bird drawn at
random 10, 100 and 1000 times (4, 45 and 438 Adelie, seed 8); the quick
check on Gentoo and Biscoe gave way to the product rule, slide 42; slide 43
counts the purity too; slide 46 derives P(A) × P(B) from the product rule,
and the coin's four outcomes moved to slide 48; the two panels of *r* show
the sides of the two means (297 and 45; 107 and 235); the islands demo names
the confounder, and Simpson's paradox comes after it, slide 58, with the
count per species (244 and 98). 76 slides, 123 min by the notes: inside the
band 105–145, 5 min over the aim of 110–118, for the draw of one bird, the
product rule and the counts behind *r*. The first three items of the skip
list on the lecture page (5 min) bring it to 118 min when the room needs the
time. The second check on slide 46 is the cell of slide 42, Adelie on Biscoe
(0.216 against 0.128 counted).

Marks on numbers: **(c)** = computed on 17 Dec 2026 from the file downloaded
that day (plain Python, the scripts are not kept; the week's data script must
print each number again); *verify* = from a published value, the 2026 deck or
memory; *to compute* = not yet worked out. In the revision every **(c)**
number that a changed slide uses was computed again from the same downloads
(the penguin file's sha256 matched).

Numbers follow style guide 5: a space before a unit, none before % (53.0%);
four-digit numbers closed (4202 g, 2650), a thin space from five digits
upward (15 021.3, 100 000), and in a table column that mixes four- and
five-digit numbers every number gets it. This brief types an ordinary space
where the slide will carry the thin space (U+2009); `fmt.js` and
`check-style.mjs` set and check it.

Division follows the rule of style guide 5 (cross-course fix 2): a stacked
fraction in every `FormulaSteps` or `$$` step that defines a quantity
(written here as `\frac{a}{b}`); ÷ in running arithmetic in captions,
tables, quick checks, readouts and notes; "/" only inside code and file
paths. The fraction bar is laddered once, in P1 (26 ÷ 31, then the same as
26 over 31); this deck uses it without a ladder.

## 1. Header

| | |
|--|--|
| Week | P8 |
| Title | Describing Data and Probability |
| Slug | `08-describing-data-and-probability` |
| Source file | `lectures/content/slides/08_Describing_Data_and_Probability.md` (new; the 2026 `08_Data_Quality_and_Uncertainty.md` stays until the archive move of design 11.1) |
| Manifest | `"style": 2027`, `"timing": "notes"`, `"draft": true` until release, block as P7 and P9 |
| Cover | `layout: cover`, `title`, `aims: [reproducibility, data-and-files]` (`aims` takes exactly four keys: `tool-agnosticism`, `reproducibility`, `automation`, `data-and-files`); a `python:` block only if the one runner of For the Curious is kept |
| Lecture page | `lectures/workbook/docs/lectures/lecture_8.md`, rewritten: plan by slide numbers, "Uses", "Used later in", "Lecture notes" by slide ranges, the folded "For the lecturer" block (skip list, swaps, props) |
| Seminar page | `lectures/workbook/docs/seminars/seminar_08.md`, rebuilt (section 6) |
| Data script | `figures/src/p08_data.py`: reads the files, writes `public/data/p08_*.json`, prints every number of this brief |
| Static figures | family modules, prefix `viz_<family>_` (no `viz_p08_`): a new family `penguins` (`figures/src/penguins.py`, `viz_penguins_*.svg`, reading `public/data/p08_penguins.json`); one figure each in the families `probability` and `cleaning`; the box plot from `explainers.py` (section 8) |

### 1.1 Data sets (`datasets.json` entries)

**Palmer penguins** (the lecture's file; every main-path number comes from it,
the rapid test of slide 42 aside)

| Field | Value |
|--|--|
| What | body measurements of 344 adult penguins of three species, nesting on three islands of the Palmer Archipelago, Antarctica, 2007–2009 |
| Who made it | Kristen Gorman and the Palmer Station Long Term Ecological Research programme (Gorman, Williams and Fraser, PLoS ONE 9(3): e90081, 2014); packaged by Allison Horst, Alison Hill and Kristen Gorman, `palmerpenguins`, 2020, doi:10.5281/zenodo.3960218 |
| Address | `https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv` (200 on 17 Dec 2026, 15 241 bytes, sha256 `f204db2c753b0937caac3cb35258562c14f073e4bbc76be24b4c51ce22767a93`); project page `https://allisonhorst.github.io/palmerpenguins/` (200) |
| Licence | CC0 (the package README, read 17 Dec 2026) |
| Columns and size | 344 rows, 8 columns: `species`, `island`, `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g`, `sex`, `year` **(c)** |
| How it marks what it does not know | the text `NA`: 19 cells in 11 rows **(c)** |
| Checked | 17 December 2026 |

Two rows shown verbatim on the data slide: row 1
`Adelie,Torgersen,39.1,18.7,181,3750,male,2007` and row 4
`Adelie,Torgersen,NA,NA,NA,NA,NA,2007` **(c)**.

The reasons for the `NA` come from the raw table of the same package
(`…/inst/extdata/penguins_raw.csv`, 200 on 17 Dec 2026, 53 098 bytes, 344
rows, 17 columns, column `Comments`) **(c)**; it is cited on slide 9, not
introduced as a second data set. The raw table also shows how the birds were
chosen: 172 nests with two adults each (`Individual ID` N1A1, N1A2, …); in
the 163 nests where both are sexed, one is male and one female; every row has
`Stage` = "Adult, 1 Egg Stage" **(c)**. Slides 44 and 58 use this.

**The rapid test** (slide 42) is a published 2 × 2 table, not a file:
Cochrane review CD013705, rapid antigen tests in people without symptoms,
sensitivity 53.0%, specificity 99.6%, example prevalence 0.5%. The 2026
delivery log (1 Dec 2026) records these as read on the review's page in its
2025 update: *verify* the version and the three percentages again at build.

**UC Berkeley graduate admissions, 1973** (off the main path since the
revision: For the Curious 4–6, and the swap of section 1.4; its own short
card before its first number)

| Field | Value |
|--|--|
| What | applicants to the six largest departments, autumn 1973, counted by admission, sex and department |
| Who made it | Bickel, Hammel and O'Connell, "Sex Bias in Graduate Admissions: Data from Berkeley", Science 187 (1975) 398–404 (*verify* pages); the table is R's `UCBAdmissions` |
| Address | `https://vincentarelbundock.github.io/Rdatasets/csv/datasets/UCBAdmissions.csv` (200 on 17 Dec 2026, 590 bytes, sha256 `92ae5a362fd3a09847ee388823286381b847b48fd1c9a1eca387c987a1b5eba3`) |
| Licence | *verify* (R's `datasets` package; Rdatasets states the licence of each source package) |
| Columns and size | 24 rows, 5 columns: `rownames` (the row number, added by Rdatasets), `Admit`, `Gender`, `Dept`, `Freq`; the counts add to 4526 applicants **(c)** |
| How it marks what it does not know | no mark. What it leaves out: the departments are letters A to F, and the university's other departments are not in the table (the paper's count of departments: *verify*; not said until checked) |

Header and row 1, copied byte for byte from the download of 17 Dec (no
quotes, line ends LF) **(c)**:

```
rownames,Admit,Gender,Dept,Freq
1,Admitted,Male,A,512
```

**Severe COVID in Israel, 15 August 2021** (For the Curious 7, and the second
swap of section 1.4): a published table, not a file; its source line and the
note on its two copy typos are in section 5.2.

No number of the generated weather log appears in the deck.

### 1.2 Opening, question, answer

- **Opening object (slide 4):** the count and the groups first: 342 of 344
  birds measured, three species. Their flipper lengths in bins of 5 mm from
  170 mm: 2, 6, 24, 45, 62, 51, 19, 19, 35, 36, 24, 11, 8 **(c)**. Peaks at
  190–195 mm (62 birds) and 215–220 mm (36); mean 200.9 mm, between them
  **(c)**; on a click the bars are coloured by species. The median (197 mm
  **(c)**) is not on this slide: it is defined on slide 28. The two peaks
  and the mean between them are the finding the data visualisation lecture
  ends on; this slide leads with what that lecture cannot say, the count
  and the groups.
- **The question, in the note only (`**Ask:**`):** which numbers describe
  this column, and which rows do they leave out?
- **Answer slide (59):** flipper length 200.9 mm, s = 14.1 mm, from 342 of
  344 birds; by species Adelie 190.0 mm (s 6.5, 151 birds), Chinstrap
  195.8 mm (s 7.1, 68), Gentoo 217.2 mm (s 6.5, 123) **(c)**. What the one
  number leaves out: 2 birds not measured, the spread, the species. Exit
  object: a mean with its spread and its count.

### 1.3 Handover

- **Receives** (each re-derived here): a histogram counts values in bins
  (recall slide 4, the bridge slide "342 of 344 Birds Measured; Three
  **Species**"); the median by sorting (recall slide 28); the percentile,
  the quartiles and the box plot (recall slide 30, in the words of
  `terms.json`, on `viz_explainer_box`). Recall lines: the running total of
  a loop (slide 16, the words step of the Σ ladder, its note naming the
  loop); the mark for "unknown" (data card); *r* (slide 53); a power and *k*
  as a count of repeats (slides 48, 49); "Python counts from 0" (note of
  slide 14). Three recall slides (4, 28, 30): the limit of design 3.1.
- **Hands on:** the mean and s (P9); the 2 × 2 table in one layout, truth
  in the rows and the decision in the columns, efficiency and false-alarm
  rate read along a row, purity down a column (P13, P14); the product rule
  for independent events (P9, P11); the weighted mean (P14).
- **Notes only** (they name the notion and no week). Data slide: "**Say:** a
  histogram counts values in bins; today, the numbers that describe one
  column and the rows they leave out." Answer slide: "**Say:** the mean has
  a spread, s. How sure the mean itself is, from s and the count, is the
  next step."
- **Lecture page** (lecture titles as links, the notion in brackets; no
  week numbers). Uses: [Information and Data](lecture_1.md) (the mark a
  file writes for "unknown"); [Python and Environments](lecture_4.md) (the
  running total of a loop; Python counts from 0); [Algorithms and Data
  Structures](lecture_6.md) (sorting, the median, a percentile);
  [Data Visualisation](lecture_7.md) (a histogram and its bins; quartiles
  and the box plot). Used later in: [Uncertainty of a
  Measurement](lecture_9.md) (the uncertainty of a mean; the product rule);
  [A Signal on a Background, and How a Collaboration Checks
  It](lecture_11.md) (twenty looks; the product rule); [From a Laptop to
  the Grid](lecture_13.md) (signal and background counted in the 2 × 2
  table); [Machine Learning: from a Threshold to a Language
  Model](lecture_14.md) (the 2 × 2 table; a weighted mean). The link
  targets follow the file names of design 11 if a reorder renames them.
- **Self-contained:** no slide names another lecture; the checker's words
  ("last week", "Lecture N", "as we saw") stay out of visible text.

### 1.4 Parts

The design's two parts, each cut into two sections so that no stretch runs
past 40 min without a pause.

| Part of the design | Section slide | Slides | Minutes |
|--|--|--|--|
| – | front matter | 1–5 | 8 |
| A · Describing | `# Checking a **Table**` | 6–12 | 12 |
| A · Describing | `# Centre and **Spread**` | 13–33 | 40 |
| B · Probability and groups | `# Counting a **Probability**` | 34–51 | 39 |
| B · Probability and groups | `# A Table Split into **Groups**` | 52–60 | 17 |

60 main-path slides (design section 2: 50 to 62), 116 min by the notes, on
the shared brief's timing convention (section 7.1).

**The last section is the lightest in new notions:** every slide of it is on
the penguins, it has one demo (slide 57), and the answer and the recap follow
the demo within 6.5 min. The Berkeley admissions, with their own data card,
are off the main path (For the Curious 4–6).

**What a later start needs** (on the lecture page; the earlier claim that
Part B stands alone after slides 1–5 was not true and is dropped): a session
that begins at section 3 needs slides 3, 4 and 8 (the table, the 344 rows,
the 2 birds not measured). Section 4 and the answer use, in addition, the
mean (slide 18) and s (slide 23). Slide 55 states the mean of all 342 bills
with its division, 15 021.3 ÷ 342, so it does not lean on slide 25.

**Skip list** (on the lecture page, in this order, with the minutes each
gives back): the slider presses of slide 43, keeping its opening state (1);
slide 41, a second quick check on the lesson of slide 40 (1); slide 27 (2);
slide 9 (2); slide 50's last two presses, *k* = 14 and *k* = 1 (1). Slide 30
is not on the list: the quick check of slide 31 and the quartile mode of
slide 29's demo use its numbers. No slide that stays cites slide 9 or 27. No
clips in this deck.

**Swaps** (on the lecture page, under the skip list):

- *Admissions in place of the islands.* After slide 56, in place of slide 57,
  show For the Curious 4, 5 and 6 (the Berkeley card 2 min, `SimpsonSplit` on
  the admissions 3 min, the weighted mean of six rates 2.5 min): 7.5 min in
  place of 3. The first three items of the skip list (4 min) pay for it:
  116.5 min.
- *The vaccine table in place of the islands.* In place of slide 57, show
  For the Curious 7 (`SimpsonSplit` on severe COVID in Israel by age, 3 min
  with its source line, the same as slide 57). The lecturer asked for this
  example on 1 Dec 2026.

### 1.5 Reuse

| 2026 slide | Becomes | Change |
|--|--|--|
| L08 "How Files Mark a Missing **Value**" | slide 7 | the caption names this file's mark, `NA` |
| L08 "Five Checks, Each with a **Count**" | slide 10 | rules written from what the columns mean, with the penguin table's counts |
| L08 "Adding Up: the Sum Sign **Σ**" | slides 14–17 | one symbol per slide, on four bill lengths |
| L08 "The **Mean**" | slide 18 | `FormulaSteps`, \frac{155.6}{4} = 38.9 mm |
| L08 "How Far Each Hour Lies from the **Mean**" | slide 19 | the four deviations |
| L08 "Variance and Standard **Deviation**" | slides 20–23 | split in four: the picture, s², √, s |
| L08 "The Standard Deviation of the 87 552 **Hours**" | slides 25, 27 | 342 bill lengths |
| L08 "Why **N − 1**" | slide 26 (the check by 100 000 draws) and For the Curious 1 (the reason) | the numerical check on the main path |
| L08 "The Median Against the **Mean**" | slides 28, 29 | the median by sorting, then the demo |
| L08 "Percentiles of the 87 552 **Hours**" | slide 30 | body masses; a recall slide on `viz_explainer_box`, in the words of `terms.json` |
| L08 "Four Ways to Treat 120 Missing **Hours**" | slide 33 | the 2 missing bill lengths |
| L08 "P(frost): a Share of **Hours**", "Conditional **Probability**", "Are Neighbouring Hours **Independent**?" | slides 35–45 | species, island and sex in place of frost |
| L08 "A Rapid COVID Test on 100 000 **People**", "How Likely Is Infection After a Positive **Test**?" | slides 42, 43 | the same numbers; course vocabulary (efficiency, false-alarm rate, purity) |
| L14 "The Chance of a False Alarm in **Twenty Looks**" | slides 49, 50 | (1 − p)^k with p = 0.05, a ladder of powers, then the demo |
| L14 "What Allows the Word **Cause**" | slide 58 | a table on the penguins; the pendulum and the D⁰ leave |
| L08 "Severe COVID in Israel…", "The Same Severe Cases Split by **Age**", "Bayes' **Rule**", "The Correlation Coefficient **r**", "The Four Hours in **Python**" | For the Curious | on this deck's numbers |

Cut, with where it goes: the Gaussian, the standard error, hours that are
not independent (P9); covariance, the variance of a sum, of a·X + b and of a
mean (not taught; the lecturer lost the line there on 1 Dec 2026); the
binomial and Poisson slides (P9 For the Curious); "A Published Mean Changed
by Left-Out Rows" (pool; P12 may take it); every weather-log slide; the 3D
scene `hours-columns` (retired); the "or" rule of a table of counts (an
**If asked:** line on slide 37).

## 2. The main path, slide by slide

Forms: every card is `card card-primary` with a padding class; every caption
one `note-text` line; every formula enters through `<FormulaSteps>`, one new
symbol per slide; prose at most 25 words a slide, as `slide-words.mjs`
counts them (numbers and a bare P( ) count; KaTeX, tables, `FormulaSteps`
props and component props do not); the minus sign is U+2212; no space before
%; four-digit numbers closed; a stacked fraction in each `FormulaSteps` step,
÷ in captions, tables, quick checks, readouts and notes (the rule above
section 1). No Python on the main path (the lecturer, 7 Dec 2026, and the
style guide's section "Mathematics": a number goes through `FormulaSteps`;
Python stands on a slide only where code is the lecture's object, on
machine-check slides, and in at most one recall block per deck; this deck's
one block is For the Curious 8); no library call anywhere in the deck, the
machine's one line of 4.1 aside. `<QuickCheck>` takes its task and its answer as props.
Corner tags: Quick check, Demo, With the room, Machine check, CERN. A term is
defined in the visible text of the slide named as its "First on" (section
5.4). The word count after each caption below is from a draft of the visible
text run through `slide-words.mjs` on 17 Dec.

### Front matter (8 min)

#### 1 · Cover

`layout: cover` · NEW · (~0.5 min)

Note: **Say:** one table of 344 birds, described by numbers and by counts.

#### 2 · Quote

`layout: quote` · NEW · (~0.5 min)

"The theory of probabilities is at bottom nothing but common sense reduced
to calculus." Pierre-Simon Laplace, 1814 (*verify* the wording of the
English translation and the year).

#### 3 · `# The Data: Palmer **Penguins**`

default, `<DataCard>` · NEW · (~3 min)

The five-row card of section 1.1 and the two rows verbatim. Numbers: 344
rows, 8 columns, `NA` in 19 cells. Caption: "A sample: the 344 birds in
the table, of all that nest on the three islands." (16 words; "measured"
is left to slide 4, where 2 of the 344 were not) Note:
**Say:** three species, three islands, three summers; each row is one adult
bird at its nest. The histogram-and-bins **Say:** line of 1.3. **If asked:**
the species are Adelie 152, Chinstrap 68, Gentoo 124.

#### 4 · `# 342 of 344 Birds Measured; Three **Species**`

`class: fill` · NEW (opening; bridge; recall slide 1 of 3) · (~2.5 min)

Figure `viz_penguins_flipper_hist.svg` (the bins drawn as the explainer
draws them): the 13 bins of flipper length, a line at the mean labelled
"mean 200.9 mm", counts on the two peak bars. No line at the median. On a
click, `viz_penguins_flipper_hist_species.svg` on the same axes: each bar
split in three colours by species, with no band and no table (those wait
for the answer, slide 59). Caption: "342 of 344 birds measured; three
species. A bin is 5 mm wide; a bar counts its birds; peaks of 62 and 36."
(23 words) Note: **Ask:** which numbers describe this column, and which
rows do they leave out? **Say:** the bars hold 342 birds, not 344. The
peaks are at 190–195 mm and 215–220 mm; after the click, the 62 are 47
Adelie and 15 Chinstrap, the 36 are all Gentoo **(c)**. **If asked:** the
median is 197 mm.

#### 5 · `# What Was Measured on Each **Bird**`

default · NEW · (~1.5 min)

Diagram `viz_penguins_measures.svg` (the diagram variant; drawn for the course,
not the package's bitmap artwork): a penguin's head and body with bill
length, bill depth, flipper length and body mass marked, each with its unit
and the value of row 1 (39.1 mm, 18.7 mm, 181 mm, 3750 g). Note: **Say:**
the bill is measured along its upper ridge; depth is its height.

### Section 1 · Checking a Table (12 min)

#### 6 · Section · `# Checking a **Table**`

`layout: section` · (~0.5 min)

One line: "A check is a rule with a count."

#### 7 · `# How Files Mark a Missing **Value**`

default, table · L08, same title · (~2 min)

The 2026 table (empty cell; `NA`, `NaN`, `n/a`; `-999`, `9999`). Caption:
"This file writes NA. The mark is found in the file or its description,
then counted." (16 words) Note: **Say:** an empty cell cannot be taken for a
measurement; −999 can.

#### 8 · `# The NA Cells of Each **Column**`

default, table · NEW · (~2 min)

| Column | `NA` |
|--|--|
| `species`, `island`, `year` | 0 |
| `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g` | 2 each, rows 4 and 272 |
| `sex` | 11 |

Caption: "19 cells in 11 rows; 342 of 344 birds have measurements." **(c)**
Note: **Say:** the count comes before any mean. **Ask:** how many rows have
no NA at all? 333.

#### 9 · `# Why 11 Rows Have an **NA**`

default, table · NEW · (~2 min)

From the `Comments` column of the raw table **(c)**:

| Reason written by the field team | Rows | Missing |
|--|--|--|
| "Adult not sampled." | 4, 272 | four measurements and sex |
| "No blood sample obtained." (twice with "for sexing") | 9, 10, 11, 12 | sex |
| "Sexing primers did not amplify." | 48, 179, 219, 257, 269 | sex |

Caption: "Sex was read from a blood sample. The reason for a missing value
is part of the data." (18 words) Note: **Say:** rows 9–12 are the two pairs
of nests N5 and N6 on Torgersen, dated 9 November 2007: missing values come
in clusters. **If asked:** the nine birds without sex have a mean mass of
4006 g against 4202 g for all **(c)**.

#### 10 · `# Five Checks, Each with a **Count**`

default, `table-compact` · L08, same title · (~2.5 min)

Each rule is taken from what a column means or from how the birds were
measured, and is written before the file is counted; the observed values are
the evidence, not the rule.

| Check | The rule, written before the count | Rows that break it |
|--|--|--|
| Completeness | a value in every cell | 11 (19 cells) |
| Validity | species and island each one of three names; sex `male` or `female`; year 2007, 2008 or 2009, the study's three seasons | 0, the `NA` aside |
| Uniqueness | no row twice | 0 |
| Consistency | a bird has all four measurements or none; its bill is longer than it is deep | 0 (2 birds have none; the smallest length − depth is 13.5 mm) |
| Units | bill length 25–70 mm, bill depth 10–25 mm, flipper 150–250 mm, body mass 2000–7000 g | 0 (found: 32.1–59.6 mm, 13.1–21.5 mm, 172–231 mm, 2700–6300 g) |

All **(c)**; the four limits of the Units row are the sizes of an adult of
these species, *verify* against a source named in the lecture notes (section
7.5, item 7). Caption: "Each rule is written before the count; the zeros are
written down too." (13 words) Note: **Say:** a rule comes from what a column
means, not from the values found in it. A mass typed in kilograms, 3.75, or
a flipper in centimetres, 18.1, breaks the Units rule. **If asked:** this
table has no bird id; the raw table has one.

#### 11 · Quick check · `# Rows Left When Every NA Row Is **Dropped**`

`<QuickCheck>` · NEW · (~1 min)

Task: "344 rows; `NA` in 11 of them. Every row with an `NA` is dropped. Rows
left, and rows that lacked a bill length." Answer on the click: 333 left; 2
lacked a bill length, so 9 measured bills were dropped with them **(c)**.

#### 12 · CERN · `# ATLAS Data Certified for Physics, **2015–2018**`

default, corner tag CERN · NEW · (~2 min)

Diagram `viz_cleaning_dq_chain.svg`: recorded collisions → a flag per detector
part for each short stretch of data-taking → the list of good runs → the
analysis. One number: 95.6% of the recorded proton–proton data at 13 TeV
were certified for physics (ATLAS, JINST 15 (2020) P04003; read in the
abstract on 17 Dec 2026). `note-text`: `arxiv.org/abs/1911.04632`. Note:
**Say:** the same two steps as slide 10: a rule per part of the detector,
and a count of what passed. **If asked:** CMS publishes its lists of
validated runs with its open data (opendata.cern.ch, *verify* a record
number at build: the portal returned 504 on 17 Dec). *verify* the length of
a luminosity block (about one minute) before saying it.

### Section 2 · Centre and Spread (40 min)

The ladder of Σ, x̄, the deviation, s², √ and s runs over slides 14–27:
picture (15, 16, 20), words (16, 19), one symbol per slide (14, 15, 17, 18,
21, 22, 23), a number with its unit through every step, a check (19: the
deviations add to 0; 20: the demo shows 7.20; 26: 100 000 draws for the
divisor; 27: a count on all 342). Four values first, then 342. N − 1 is met
with both of its numbers (slide 21: 7.20 ÷ 4 = 1.80, then 7.20 ÷ 3 = 2.40)
and checked on the main path (slide 26). The section's words follow the
term list of design 6.2: "spread" is how far data lie from their mean,
measured by s; "width", "scatter" and "uncertainty" are not used here
except "counts scatter" in the lecture notes of slide 44.

#### 13 · Section · `# Centre and **Spread**`

`layout: section` · (~0.5 min)

One line: "Four bill lengths by hand, then all 342."

#### 14 · `# A Number for Each Measured Bird: **i**`

default, table · NEW · (~1.5 min)

The first five rows of `bill_length_mm` with their row of the file and
their *i*: 39.1 (row 1, *i* = 1), 39.5 (row 2, 2), 40.3 (row 3, 3), `NA`
(row 4, no *i*), 36.7 (row 5, 4) **(c)**; a last table row "N = 4 here; 342
in the whole column". Symbol card: "*i*: which row, 1 to N." Caption: "*i*
counts the rows that have a value: row 5 is *i* = 4." (19 words with the
card) Note: **Say:** *i* is a label, not a measurement; here it starts at 1,
where Python counts from 0. The registry's meaning of *i*, "which row, 1 …
N", stays: the rows numbered are the rows that have a value, and N counts
them.

#### 15 · `# The i-th Value: **xᵢ**`

default · NEW · (~1 min)

A dot strip of the four on an axis in mm (`viz_penguins_four_bills.svg`), each
dot labelled: x₁ = 39.1 mm, x₂ = 39.5 mm, x₃ = 40.3 mm, x₄ = 36.7 mm. Read
aloud "x one". Note: **Say:** x is the column, the small number says which
bird.

#### 16 · `# The Running Total of Four Bill **Lengths**`

default, table · NEW (the words step of the Σ ladder, with a recall line in its note: the loop's running total) · (~1.5 min)

| After bird | 1 | 2 | 3 | 4 |
|--|--|--|--|--|
| total (mm) | 39.1 | 78.6 | 118.9 | 155.6 |

**(c)**. Caption: "Start at 0; add each value once." Note: **Say:** this is
the loop `total = total + x`, run four times.

#### 17 · `# Adding Up: the Sum Sign **Σ**`

default, `<FormulaSteps>` · L08, same title · (~2 min)

Steps (one per click): `Σ xᵢ`; `= x₁ + x₂ + x₃ + x₄`; `= 39.1 + 39.5 + 40.3
+ 36.7`; `= 155.6 mm`. Symbol card: "Σ, read 'sum': add xᵢ once for each *i*
from 1 to N" (12 words, xᵢ in KaTeX); the "*i* = 1" under the sign and the
"N" over it are labelled in the formula. Note: **Say:** Σ is the running
total written as one sign; it is the Greek capital S.

#### 18 · `# The Mean: **x̄**`

default, `<FormulaSteps>` · L08 "The **Mean**" · (~2 min)

Steps: `x̄ = \frac{1}{N} Σ xᵢ`; `= \frac{155.6}{4}`; `= 38.9 mm`. The dot strip of slide
15 with a mark at 38.9. Symbol card: "x̄, read 'x bar'. The mean: the sum
divided by the count." (12 words) Note: **Say:** add, then divide by how
many were added.

#### 19 · `# How Far Each Bill Lies from the **Mean**`

default, table · L08 "How Far Each Hour Lies from the **Mean**" · (~1.5 min)

| *i* | 1 | 2 | 3 | 4 | Σ |
|--|--|--|--|--|--|
| *xᵢ* (mm) | 39.1 | 39.5 | 40.3 | 36.7 | 155.6 |
| *xᵢ* − *x̄* (mm) | +0.2 | +0.6 | +1.4 | −2.2 | 0 |

**(c)**. Caption: "A deviation: a value minus the mean. They add to 0 for
any values, so their mean says nothing about the spread." (22 words) Note:
**Ask:** how can a spread be measured if the deviations always cancel?

#### 20 · Demo · `# Each Deviation Drawn as a **Square**`

`class: demo`, `fig-fill` · `MissSquares` (existing, changed: section 3.1) · (~3 min)

Opening state: the four bills as points, a line at the mean, labelled "x̄ =
38.9 mm", each deviation as a square: 0.04, 0.36, 1.96, 4.84 mm²; the
readout "sum of the squares = 7.20 mm²" **(c)**. Caption: "A square is never
negative, so nothing cancels: 7.20 mm²." Note: **Do:** press "39.5": the sum
is 8.64; "38": 10.44; "the mean": 7.20, the smallest. **Say:** the bird
2.2 mm below the mean gives two thirds of the total area: a far value counts
most.

#### 21 · `# Variance: **s²**`

default, `<FormulaSteps>` · L08 "Variance and Standard **Deviation**" · (~2.5 min)

Steps, each with its number: `Σ (xᵢ − x̄)² = 0.04 + 0.36 + 1.96 + 4.84 =
7.20 mm²`; `divided by N: \frac{7.20}{4} = 1.80 mm²`; `s² = \frac{Σ (xᵢ −
x̄)²}{N − 1}`; `= \frac{7.20}{4 − 1} = 2.40 mm²` **(c)**. Caption: "The variance: the
squared deviations added and divided by N − 1. Not by N: x̄ came from the
same values. Unit: mm²." (22 words) Note: **Say:** the four values lie
closer to their own mean than to any other number (the demo: 7.20 was the
smallest sum), so dividing by 4 gives too little; dividing by 3 makes up for
it. The check with numbers comes once the whole column is done. **If
asked:** the reason in three lines is in For the Curious.

#### 22 · `# The Side of a Square of 2.40 mm²: **√**`

default, `<FormulaSteps>` · NEW · (~2 min)

Figure `viz_penguins_mean_square.svg`: one square of area 2.40 mm² with its side
marked 1.55 mm, in the scale of the demo's squares. `<FormulaSteps>`:
`√2.40 = 1.55`, `because 1.55² = 2.4025 ≈ 2.40`. Symbol card: "√, read
'root': the side of a square with that area." (10 words) Note: **Say:** the
root undoes the square, and brings mm² back to mm.

#### 23 · `# Standard Deviation: **s**`

default, `<FormulaSteps>` · L08 "Variance and Standard **Deviation**" · (~2 min)

Steps: `s = √s²`; `= √2.40 mm²`; `= 1.55 mm`. A table of the units through
the steps: *xᵢ* mm; *xᵢ* − *x̄* mm; squares mm²; s² mm²; s mm. Caption: "The
standard deviation: the root of the variance, in the unit of the values.
Four bills: 38.9 mm, s = 1.55 mm." (21 words) Note: **Say:** s is how far a
single value typically lies from the mean.

#### 24 · Quick check · `# The Four Bill Lengths in **Centimetres**`

`<QuickCheck>` · NEW · (~1 min)

Task: "3.91, 3.95, 4.03, 3.67 cm: the mean, s² and s, with units." Answer:
3.89 cm; 0.0240 cm²; 0.155 cm **(c)**.

#### 25 · `# The Same Steps on All 342 Bill **Lengths**`

default, table · L08 "The Standard Deviation of the 87 552 **Hours**" · (~1.5 min)

| | four birds | 342 birds |
|--|--|--|
| N | 4 | 342 |
| Σ *xᵢ* | 155.6 mm | 15 021.3 mm |
| *x̄* | 38.9 mm | 43.92 mm |
| Σ (*xᵢ* − *x̄*)² | 7.20 mm² | 10 164.2 mm² |
| the same divided by N | 1.80 mm² | 29.72 mm² |
| *s²*, divided by N − 1 | 2.40 mm² | 29.81 mm² |
| *s* | 1.55 mm | 5.46 mm |

**(c)**. Note: **Say:** for four values the divisor changes the first digit,
for 342 the third. **Ask:** why is s larger for 342 birds than for four? The
four are Adelie of one island; the 342 are three species.

#### 26 · `# The Variance of Four Bills, Drawn 100 000 **Times**`

default, table · L08 "Why **N − 1**" (its numerical check) · (~2 min)

Four bills are drawn at random from the 342, with replacement (a bill can be
drawn twice), and the sum of their squared deviations from their own mean is
divided by 4 and by 3; this is repeated 100 000 times with a fixed seed.

| Four bills drawn from the 342, 100 000 times | Mean over the draws |
|--|--|
| Σ (*xᵢ* − *x̄*)² ÷ 4 | 22.3 mm² |
| Σ (*xᵢ* − *x̄*)² ÷ 3 | 29.7 mm² |
| all 342 bills, divided by N = 342 | 29.72 mm² |

**(c)** (seed 8, Python's generator; the data script prints its own and the
table takes them). Caption: "Four values lie closer to their own mean than
to the column's: divided by 4, the result is a quarter too small." (22
words) Note: **Say:** the draws are with replacement and the seed is fixed,
so these numbers repeat. Here the 342 bills are everything there is to draw
from, so their own spread is the plain mean of the squares, 29.72 mm².
Divided by 3 the four-bill variance agrees with it on average; divided by 4
it is 22.3 ÷ 29.72 = 0.75 of it. **If asked:** For the Curious has the
reason in three lines.

#### 27 · `# The Bills Within One s of the **Mean**`

`class: fill` · NEW · (~2 min)

Figure `viz_penguins_bill_hist_sd.svg`: 342 bill lengths in bins of 2 mm from
32 mm (3, 19, 40, 38, 36, 31, 37, 44, 37, 39, 11, 5, 0, 2), the mean, the
band 38.46–49.38 mm shaded **(c)**. Caption: "204 of 342 bills (60%) lie
within one s of the mean; 336 (98%) within two." **(c)** (16 words) Note:
**Say:** the count is the check of what s means: most values within one s,
nearly all within two.

#### 28 · `# The Median: the Middle of the Sorted **Values**`

default, table · L08 "The Median Against the **Mean**" (recall slide 2 of 3) · (~2 min)

| | sorted | median | mean |
|--|--|--|--|
| four bills | 36.7, **39.1**, **39.5**, 40.3 | (39.1 + 39.5) ÷ 2 = 39.3 mm | 38.9 mm |
| 342 bills | values 171 and 172: 44.4, 44.5 | 44.45 mm | 43.92 mm |

**(c)**. Caption: "Half the values lie below the median. With an even count:
the mean of the two in the middle." (19 words) Note: **Say:** sorting first,
then counting to the middle.

#### 29 · Demo · `# The Mean and the Median When One Value Is **Wrong**`

`class: demo`, `fig-fill` · NEW `MeanMedianDrag` (section 3.2) · (~3 min: three presses)

Opening state: 342 body masses as a dot strip; mean 4202 g, median 4050 g,
s = 802 g **(c)**. Caption: "342 body masses: mean, median and s as one
value is added or changed. Outlier: a value far from the rest." (21 words)
Note: **Do:** press "add a −999": mean 4187 g, median 4050 g, s 849 g.
Press "63 000 for 6300" (it starts from the opening state): mean 4368 g,
median 4050 g, s 3277 g **(c)**. Drag the heaviest dot back. **Say:** this
file writes NA; a file that wrote −999 would do this to every mean. Whether
an outlier is a mistake is found in the source, not in the plot.

#### 30 · `# Percentiles and Quartiles of the Body **Masses**`

default · L08 "Percentiles of the 87 552 **Hours**" · recall slide 3 of 3 (percentile, quartiles, box plot) · (~2 min)

| Share of the way along the 342 sorted masses | 5% | 25% | 50% | 75% | 95% |
|--|--|--|--|--|--|
| share × N places | 17.1 | 85.5 | 171 | 256.5 | 324.9 |
| value taken | 18th | 86th | 171st and 172nd | 257th | 325th |
| Body mass | 3150 g | 3550 g | 4050 g | 4750 g | 5650 g |

**(c)**, by the course's one rule (P6's lecture page, 5.5): count share × N
places along the sorted values; a whole number, halfway between that value
and the next; otherwise the next value up. Linear interpolation (pandas'
default) gives the same five values here **(c)**. Under it the box plot
drawn by `viz_explainer_box` on the body masses (the explainer's drawing
the data visualisation lecture introduced, its parts labelled: box, line,
whiskers; file `viz_explainer_box_masses.svg`): box 3550–4750 g, line at
4050 g, whiskers to 2700 and 6300 g; no value lies beyond 1.5 box lengths
(1750 and 6550 g) **(c)**. Caption, word for word from `terms.json`: "A
percentile: the value a given share of the way along the sorted list.
Quartiles: the 25th and 75th percentiles." (20 words) The box plot's
`terms.json` sentence (P7's) stands as the drawing's title, word for word;
if caption and title together pass 25 words, the percentile sentence moves
to the table's head. Note: **Say:** the box holds the middle half of the
birds: 1200 g wide. **Do (optional):** go back one slide and press
"quartiles and whiskers".

#### 31 · Quick check · `# The Lightest Bird Typed as 270 **g**`

`<QuickCheck>` · NEW · (~1 min)

Task: "2700 g is typed as 270 g. Which of the mean, s, the median and the
quartiles change?" Answer: mean 4202 → 4195 g; s 802 → 826 g; median 4050 g
and quartiles 3550, 4750 g unchanged **(c)**.

#### 32 · Machine check · `# The Mean Bill Length, by Hand and by **Machine**`

`<MachineCheck>` · NEW · machine check, slide 1 of 2: the machine's answer
beside the hand number, where that number first exists (minutes 54–57.5) ·
(~3.5 min)

Two rows, "By hand | The machine". By hand: 15 021.3 mm ÷ 342 = 43.92 mm;
342 of 344 values, 2 `NA` left out. The machine: the real run of the day
(what was asked: "What is the mean bill length?"; the tool; the date; whether
code ran). Details: section 4. Note: **Say:** the number may be right. The
count says which mean it is.

#### 33 · Machine check · `# The Mean Bill Length for Each Treatment of **NA**`

`<MachineCheck part="check">`, table · L08 "Four Ways to Treat 120 Missing
**Hours**" · machine check, slide 2 of 2: the checking numbers (minutes
57.5–60, 56 min before the end) · (~2.5 min)

The check, one line above the table: "Ask how many values went into the
mean: 342, 344 or 333."

| The 2 `NA` are | Values in the mean | Mean |
|--|--|--|
| left out | 342 | **43.92 mm** |
| set to 0 | 344 | 43.67 mm |
| left out together with every row that has any `NA` | 333 | 43.99 mm |
| read as −999, had the file used that mark | 344 | 37.86 mm |

**(c)**. Caption: "A mean is reported with its count and its treatment of
missing values." (13 words; 24 with the check line) Note: **Say:** each line
is one decision in a script; the machine's answer is one of these lines.
**If asked:** filling with the species' means gives 43.92 mm again and makes
s smaller.

### Section 3 · Counting a Probability (39 min)

The ladder of P(A) and P(A | B): picture (35, 37, 38), words (35, 38),
symbol (36, 39), the number (36, 39, 40), the check (38: the demo prints the
same fractions). The ladder of a power of a probability goes forwards: the
product for independent events (45), the room (46), one person (47), the
powers of 31 ÷ 32 one at a time up to the room's 30 (48), the same steps with
p = 0.05 (49), the check by seeded runs (50). No 30th power appears before
its first, second and third.

#### 34 · Section · `# Counting a **Probability**`

`layout: section` · (~0.5 min)

One line: "A probability is a share of rows."

#### 35 · `# Three Species as Shares of 344 **Birds**`

default · NEW · (~1 min)

A bar of 344 units cut in three (`viz_penguins_species_bar.svg`): Adelie 152,
Chinstrap 68, Gentoo 124; shares 0.44, 0.20, 0.36 **(c)**. Caption: "Of 344
birds, 152 are Adelie: a share of 0.44." (10 words) Note: **Say:** species
and island are never NA, so N = 344 here.

#### 36 · `# The Probability of A: **P(A)**`

default, `<FormulaSteps>` · L08 "P(frost): a Share of **Hours**" · (~2 min)

Steps: `P(A) = \frac{rows where A is true}{N}`; `P(Adelie) = \frac{152}{344}`;
`= 0.44`; `P(not Adelie) = 1 − 0.44 = 0.56`. Symbol card: "P(A), read 'P of
A'. A is a statement that is true or false for each row." (18 words) Note:
**Say:** a probability lies between 0 and 1; A and not A add to 1 (192 + 152
= 344).

#### 37 · `# Two Columns Counted Together: Species and **Island**`

default, table · NEW · (~1.5 min)

| | Biscoe | Dream | Torgersen | all |
|--|--|--|--|--|
| Adelie | 44 | 56 | 52 | 152 |
| Chinstrap | 0 | 68 | 0 | 68 |
| Gentoo | 124 | 0 | 0 | 124 |
| all | 168 | 124 | 52 | 344 |

**(c)**. One line on a click, in KaTeX: P(Adelie and Dream) = 56 ÷ 344 =
0.16 **(c)**. Caption: "'And': both true in the same row, one cell of the
table." (12 words with the line) Note: **Say:** "and" is one cell. **If
asked:** "or" is a row plus a column, the shared cell counted once: (152 +
124 − 56) ÷ 344 = 0.64 **(c)**. The "or" rule is not on the slide: nothing
later in the deck uses it.

#### 38 · Demo · `# A Condition Makes the Table **Smaller**`

`class: demo` · NEW `CountsTable` (section 3.3) · (~3 min: two presses)

Opening state: the table of slide 37. Caption: "Among the 124 birds on
Dream, 56 are Adelie." Note: **Do:** click the column "Dream": the other
columns dim; the readout shows 56 ÷ 124 = 0.45, 68 ÷ 124 = 0.55, 0 ÷ 124 =
0. Click the row "Adelie": 44 ÷ 152 = 0.29, 56 ÷ 152 = 0.37, 52 ÷ 152 =
0.34 **(c)**. **Say:** a condition changes what is counted below the line.

#### 39 · `# Conditional Probability: **P(A | B)**`

default, `<FormulaSteps>` · L08 "Conditional **Probability**" · (~2 min)

Steps: `P(A | B) = \frac{rows where A and B are true}{rows where B is true}`;
`P(Adelie | Dream) = \frac{56}{124}`; `= 0.45`. Symbol card: "The bar reads
'given': only the rows where B is true are counted." (13 words) Note:
**Say:** the table of 344 became a table of 124.

#### 40 · `# Swapping the Condition Changes the Count Below the **Line**`

default, two cards · NEW · (~2 min)

Left card: the Dream column lit, P(Adelie | Dream) = \frac{56}{124} = 0.45.
Right card: the Adelie row lit, P(Dream | Adelie) = \frac{56}{152} = 0.37
**(c)** (both as `$$` steps with the stacked fraction, since the caption
reads its line). Caption: "56 birds above the line both times; 124 or 152
below it." (12 words) Note: **Say:** swapping A and B is the most common
mistake with a conditional probability.

#### 41 · Quick check · `# Gentoo and Biscoe: Two Conditional **Probabilities**`

`<QuickCheck>` · NEW · (~1 min; first on the skip list after the presses of 43)

Task: "P(Gentoo | Biscoe) and P(Biscoe | Gentoo), from the table." Answer:
124 ÷ 168 = 0.74; 124 ÷ 124 = 1 **(c)**.

#### 42 · `# A Rapid COVID Test on 100 000 **People**`

default, table · L08, same title · (~2.5 min)

A source line first (this table is not the penguins): "Rapid antigen tests,
people without symptoms: Cochrane review CD013705." (*verify* year)

| 100 000 people, 0.5% infected | test positive | test negative | all |
|--|--|--|--|
| infected | 265 | 235 | 500 |
| not infected | 398 | 99 102 | 99 500 |
| all | 663 | 99 337 | 100 000 |

On clicks, as `<FormulaSteps>` (not counted as prose): `efficiency (also
called sensitivity) = P(positive | infected) = \frac{265}{500} = 0.53`;
`false-alarm rate = P(positive | not infected) = \frac{398}{99 500} =
0.004`. Caption: "A 2 × 2 table: truth in the rows, the test's decision in
the columns." (23 words with the source line) This is the course's one 2 × 2
layout, drawn the same way in P13 (the trigger's table: D⁰ and random pairs
in the rows; kept, removed, all in the columns) and P14; the margins are
labelled "all"; the table comes from the shared component of section 3.3.
Note: **Ask:** a person tests positive. How likely are they infected?
Collect two or three guesses. **Say:** efficiency and false-alarm rate are
read along a row, purity down a column.

#### 43 · Demo · `# The 663 People Who Test **Positive**`

`class: demo`, `fig-fill` · NEW `NaturalFrequencies` (section 3.4) · (~3 min: three presses)

Opening state: 100 000 → 500 and 99 500 → 265, 235, 398, 99 102; the two
positive groups drawn to one scale. Readout: purity = P(infected |
positive) = 265 ÷ 663 = 0.40. Caption: "0.4% of the 99 500 not infected is
more people than 53% of the 500 infected. Base rate: the share infected
before the test." (24 words) Note: **Do:** share infected to 5%: 2650 true,
380 false, 0.87; to 0.1%: 53 true, 400 false, 0.12; back to 0.5%. **Say:**
P(positive | infected) = 0.53 and P(infected | positive) = 0.40 are
different counts: the first is read along the infected row, the second down
the positive column.

#### 44 · `# Independent Events: Sex and **Species**`

default, two tables · L08 "Are Neighbouring Hours **Independent**?" · (~2 min)

| 333 birds with sex known | female | of | share |
|--|--|--|--|
| Adelie | 73 | 146 | 0.50 |
| Chinstrap | 34 | 68 | 0.50 |
| Gentoo | 58 | 119 | 0.49 |
| all | 165 | 333 | 0.50 |

**(c)**. Beside it, a second small table: P(Gentoo) = 124 ÷ 344 = 0.36;
P(Gentoo | Biscoe) = 124 ÷ 168 = 0.74: not independent. Caption: "A and B
are independent when B says nothing about A: P(A | B) = P(A). Counts give it
only approximately: 0.49 against 0.50." (19 words, the formula in KaTeX)
Note: **Say:** knowing the species does not help guess the sex; knowing the
island does help guess the species. The study measured the two adults of
each nest, a male and a female: 172 nests of two birds **(c)**. The equal
sexes are how the birds were chosen, not a fact about penguins. Lecture
notes: counts scatter, so a counted share is never exactly equal to another;
"close to" is as much as a table can show.

#### 45 · `# Probabilities of Independent Events **Multiply**`

default · NEW · (~2 min)

Figure `viz_probability_coin_outcomes.svg`: the four outcomes of two tosses
(HH, HT, TH, TT), one shaded. `<FormulaSteps>`: `P(heads and heads) = 1 of 4
outcomes`; `= \frac{1}{2} × \frac{1}{2}`; `= 0.25`; then the check on the
file: `P(female and Adelie) = \frac{73}{333} = 0.219`; `P(female) × P(Adelie) = 0.495 × 0.438 =
0.217` **(c)**. Caption: "Only for independent events. Gentoo and Biscoe:
124 ÷ 344 = 0.36, not 0.36 × 0.49 = 0.18." **(c)** (8 words, the numbers in
KaTeX) Note: **Say:** one toss does not change the next; the island does
change which species is likely.

#### 46 · With the room · `# Five Coin Tosses **Each**`

`class: room` · NEW · (~5 min, stated: the shared convention's 5 to 8, at its low end for a room of about 30)

Three-step diagram: (1) everyone tosses a coin five times; (2) stand up
with five heads; (3) count those standing. Expected, shown after the count:
with 30 people someone stands with probability 0.61; 20 people 0.47, 40
people 0.72, 60 people 0.85 **(c)**. Note: **Do:** ask who expects five
heads from their own coin, then run it. **Say:** each of you had 1 chance
in 32; the room had many tries. Props (lecture page): a coin each, or a
coin-toss page on a phone.

#### 47 · `# Five Heads for One Person: 1 in **32**`

default, `<FormulaSteps>` · NEW · (~2 min)

Steps: `five heads: \frac{1}{2} × \frac{1}{2} × \frac{1}{2} × \frac{1}{2} ×
\frac{1}{2} = \frac{1}{32}`; `= 0.031`; `not five heads: 1 − \frac{1}{32} =
\frac{31}{32}`; `= 0.969` **(c)**. The 32 outcomes of five
tosses are not drawn: the four of slide 45 were. Note: **Say:** five
independent tosses, five factors of one half.

#### 48 · `# Nobody with Five Heads Among 1, 2, 3 … 30 **People**`

default, table on clicks · NEW (recall line: a power counts its factors) · (~2 min)

| People | 1 | 2 | 3 | 4 | 5 | 10 | 20 | 30 |
|--|--|--|--|--|--|--|--|--|
| nobody has five heads | 0.969 | 0.938 | 0.909 | 0.881 | 0.853 | 0.728 | 0.530 | 0.386 |
| somebody has | 0.031 | 0.062 | 0.091 | 0.119 | 0.147 | 0.272 | 0.470 | 0.614 |

**(c)**, every entry from 31 ÷ 32 = 0.96875 exactly. The columns 1 to 5
come one per click, each the one before × 0.96875; then 10, 20 and 30. Under the
table, in KaTeX: 0.969³⁰ = 0.39; 1 − 0.39 = 0.61. Caption: "People toss
independently: each further person multiplies by 31 ÷ 32. A power counts
the factors: 0.969³⁰ has 30." (17 words) Note: **Say:** 1 chance in 32 for one
person; 0.61 for a room of 30.

#### 49 · `# Twenty Looks, Each with a 5% Chance of a False **Find**`

default, `<FormulaSteps>` and a table · L14 "The Chance of a False Alarm in **Twenty Looks**" · (~2.5 min)

Symbol on the first click: *p*. Steps: `P(no false find in k looks) = (1 −
p)^k`; `p = 0.05, k = 20: (1 − 0.05)²⁰ = 0.95²⁰`; `= 0.36`; `at least one:
1 − 0.36 = 0.64` **(c)**.

| Looks *k* | 1 | 2 | 3 | 14 | 20 |
|--|--|--|--|--|--|
| no false find: (1 − *p*)^k = 0.95^k | 0.95 | 0.9025 | 0.857 | 0.488 | 0.358 |
| at least one | 0.05 | 0.10 | 0.14 | 0.51 | 0.64 |

**(c)**. Symbol card: "*p*: the probability of a false find in one look."
Caption: "A look: another column, another group, another threshold, another
binning." (20 words with the card) Note: **Say:** the same steps as the
coins, with 0.95 in place of 31 ÷ 32; *k* counts the looks as it counted the
people. From 14 looks on, a false find is more likely than not.

#### 50 · Demo · `# At Least One False Find in k **Looks**`

`class: demo`, `fig-fill` · NEW `TwentyLooks` (section 3.5) · (~4 min: four presses)

Opening state: *k* = 20; 1 − 0.95²⁰ = 0.64 beside the share of 1000 seeded
runs with a find (*to compute* from the seeded generator; about 0.64).
Note: **Do:** press "run once"; "run 1000"; then *k* = 14: 0.51; *k* = 1:
0.05 (the last two presses are on the skip list). **Say:** nothing is there in any box. The computed share and
the counted share agree.

#### 51 · Quick check · `# Ten Looks at **Noise**`

`<QuickCheck>` · NEW · (~1 min)

Task: "Ten looks at noise, 5% each: the probability of at least one false
find." Answer: 1 − 0.95¹⁰ = 1 − 0.60 = 0.40 **(c)**.

### Section 4 · A Table Split into Groups (17 min)

The lightest section in new notions: every slide is on the penguins. *r* is
read once, not derived: a picture with two numbers (53), then the same
points by species (54). The weighted mean: three rows of this file with the
check that it returns the mean of all birds (55), a quick check (56), the
picture with bar widths (57); no symbol. The last new notion is on slide 58;
the answer and the recap follow the demo within 6.5 min.

#### 52 · Section · `# A Table Split into **Groups**`

`layout: section` · (~0.5 min)

One line: "Means and *r* within groups and over the whole table."

#### 53 · `# r Read on Two Scatter **Plots**`

`class: fill`, two panels · NEW · (~2 min)

Figure `viz_penguins_r_two.svg`: body mass against flipper length, *r* = +0.87;
bill depth against bill length, *r* = −0.24, all 342 birds in one colour
**(c)**. Caption: "*r* lies between −1 and +1: the sign gives the direction,
the size how close the points lie to a line." (21 words) Note: **Say:**
longer flippers go with heavier birds, closely: +0.87. Longer bills go with
shallower bills, weakly: −0.24.

#### 54 · `# Bill Depth Against Bill Length, by **Species**`

`class: fill` · NEW · (~2 min)

The right panel of slide 53 alone (`viz_penguins_depth_length_all.svg`), then on
a click the same points in three colours (`…_species.svg`, same axes), the
three values in the figure's legend: +0.39 (Adelie, 151 birds), +0.65
(Chinstrap, 68), +0.64 (Gentoo, 123) **(c)**. Caption after the click:
"Positive within each species, −0.24 over all 342 birds. Simpson's paradox:
a relation that reverses when the table is split into groups." **(c)** (22
words) Note: **Say:** Gentoo have long, shallow bills; the three clouds lie
side by side and the line through all of them tilts down.

#### 55 · `# The Mean of All Birds from Three Species **Means**`

default, table · NEW · (~2 min)

| Species | Birds | Mean bill length |
|--|--|--|
| Adelie | 151 | 38.79 mm |
| Chinstrap | 68 | 48.83 mm |
| Gentoo | 123 | 47.50 mm |

On clicks, as `<FormulaSteps>`: `plain mean of the three: \frac{38.79 +
48.83 + 47.50}{3} = 45.04 mm`; `weighted by the birds: \frac{151 × 38.79 +
68 × 48.83 + 123 × 47.50}{342}`; `= 43.92 mm`; `all 342 bills:
\frac{15 021.3}{342} = 43.92 mm` **(c)**. Caption: "A weighted mean: each group counts as often as
it has rows." (12 words) Note: **Say:** the Adelie are the largest group and
have the shortest bills, so they pull the mean down. The weighted sum is
15 020.2 mm, not 15 021.3, because the three means are rounded; both give
43.92.

#### 56 · Quick check · `# The Mean of 100 and of 300 Birds **Together**`

`<QuickCheck>` · NEW · (~1 min)

Task: "100 birds with a mean bill of 40 mm and 300 with a mean of 48 mm: the
mean of all 400." Answer: (100 × 40 + 300 × 48) ÷ 400 = 18 400 ÷ 400 =
46 mm, not 44 mm **(c)**.

#### 57 · Demo · `# Mean Body Mass on Three Islands, Split by **Species**`

`class: demo`, `fig-fill` · NEW `SimpsonSplit` (section 3.6), on the penguins · (~3 min: three presses)

Opening state: three bars, bar width = birds measured: Biscoe 4716 g (167
birds), Dream 3713 g (124), Torgersen 3706 g (51) **(c)**. Caption: "Mean
body mass on three islands. Bar width: the birds measured there." (12 words)
Note: **Ask:** does living on Biscoe make a penguin 1000 g heavier? **Do:**
press "split by species": bars grouped by species.

| | Biscoe | Dream | Torgersen |
|--|--|--|--|
| Adelie | 3710 g (44) | 3688 g (56) | 3706 g (51) |
| Chinstrap | – | 3733 g (68) | – |
| Gentoo | 5076 g (123) | – | – |

**(c)**. Press the Biscoe bar: the readout shows (44 × 3710 + 123 × 5076) ÷
167 = 4716 g. Press "merge": the bars slide back into 4716, 3713 and 3706 g.
**Say:** an Adelie weighs the same on every island, within 22 g. Biscoe's
mean is high because 123 of its 167 birds are Gentoo: an island's mean is
the weighted mean of its species. Watch the widths, not the heights.

#### 58 · `# What Allows the Word **Cause**`

default, table · L14, same title · (~2.5 min)

| Before "A causes B", rule out | In this lecture |
|--|--|
| chance | twenty looks: a false find with probability 0.64 |
| a confounder: a third column that goes with both | species: it goes with the island and with body mass; with bill length and with bill depth |
| selection: which rows are in the table | adults at study nests, in the egg stage; 2 of 344 not measured |

Caption: "In an experiment the treatment is assigned at random (by drawing
lots): then no third column goes with it." (19 words) Note: **Say:** nobody
assigned a bird to an island or a bill to a bird: the table is an
observation. **If the admissions or the vaccine table were shown:** the
department, and age, are the confounders there.

#### 59 · Answer · `# Flipper Length: 200.9 mm, s = 14.1 mm, 342 of 344 **Birds**`

`class: fill` · NEW (the answer) · (~2.5 min)

Figure `viz_penguins_flipper_species.svg`: the histogram of slide 4, the
bars stacked in three colours as after its click, and the band from mean − s
to mean + s (186.9–215.0 mm; 215 of 342 birds, 63%) **(c)**; the label
reads "mean − s to mean + s", since ± is not used before P9.

| | birds | mean | s |
|--|--|--|--|
| all | 342 | 200.9 mm | 14.1 mm |
| Adelie | 151 | 190.0 mm | 6.5 mm |
| Chinstrap | 68 | 195.8 mm | 7.1 mm |
| Gentoo | 123 | 217.2 mm | 6.5 mm |

**(c)**. Caption: "One number leaves out the 2 birds not measured, the
spread and the species." (14 words) Note: **Say:** the two peaks of the
first picture are two groups of species; the mean of all lies between them
because it is their weighted mean. Then the handover **Say:** line of 1.3.

#### 60 · `# **Recap**`

default, table · (~1.5 min)

Section 5.1.

## 3. Demos

Six demo slides (20, 29, 38, 43, 50, 57), one with the room (46), no live
terminal slide, no clip. All components on the kit of design 6.4
(`DemoFrame`, `DemoSlider`, `DemoButtons` with `reset` last, `DemoReadout`,
`useDemoSync`, `fmt.js`), data by a `src` prop from `public/data/p08_*.json`,
symbol labels from `notation.json`, one line of instruction of at most 60
characters; readouts write running arithmetic with ÷ and numbers through
`fmt.js` (no space before %, four-digit numbers closed). `check-demos.mjs`
presses every button once and sets every slider to its minimum, middle and
maximum. Minutes follow the shared timing convention: a demo slide 3 min
plus 1 per predicted press beyond three (slides 20, 29, 38, 43, 57: 3 min
each; slide 50: 4 min).

### 3.1 `MissSquares` (existing, changed)

Today it holds the four hours of 21 July 2019 as constants. It draws "μ = …"
on the line, names its slider μ, prints Σ (yᵢ − μ) and S = Σ (yᵢ − μ)², has
an S(μ) axis in its `curve` stage, and calls each difference a "miss". In
this deck μ, y, S and "miss" must not appear: μ is P9's Gaussian centre, y
is P10's measured value, S and the miss are P10's. Every label becomes a
prop, filled from `notation.json`:

- Data and axes: `src` (or `:values="[39.1, 39.5, 40.3, 36.7]"`),
  `unit="mm"`, `x-label="bird i"`, `y-label="bill length (mm)"`.
- The line: `line-label="line at"`, and `mean-label="x̄"`: the line reads
  "x̄ = 38.9 mm" when it is on the mean and "line at 39.5 mm" elsewhere. The
  slider is named "line (mm)". The prop that sets the opening position keeps
  its name in the code (`mu`) but draws no glyph.
- The values: `value-symbol="xᵢ"`; the differences `diff-label="xᵢ − line"`,
  and with the line on the mean `diff-label-mean="xᵢ − x̄ (deviation)"`. The
  word is "deviation", and only for the line on the mean (slide 19 defines a
  deviation as a value minus the mean).
- The readouts: "sum of the differences = …" (0 on the mean) and
  `sum-label="sum of the squares"`: "sum of the squares = 7.20 mm²".
- `:presets="[39.5, 38, 'the mean']"`, `stage="squares"`.
- Slider: the line from 37.5 to 40.5 mm in steps of 0.1 mm.
- Printed: each square to two decimals and their sum. At 38.9: 0.04, 0.36,
  1.96, 4.84, sum 7.20. At 39.0: 7.24. At 38.5: 7.84. At 39.5: 8.64. At
  38.0: 10.44. At 40.0: 12.04 **(c)**.
- The same pixels per mm on both axes, so a square looks square.
- Instruction line: "Move the line: the squares grow away from the mean."
- The `curve` stage and the tangent are not used in this deck.
- The `aria-label` takes the same words (today it reads "the line mu").
- **Gate:** `check-demos.mjs` asserts for this deck's instance, in every
  state it visits, that the rendered text holds no "μ", no "y" as a symbol,
  no "S" as a symbol and no "miss".

### 3.2 NEW `MeanMedianDrag` (priority 1)

- **Draws:** the 342 body masses as stacked dots on one axis in g (the
  values are multiples of 25 g); a triangle under the axis at the mean, a
  line at the median, a band from mean − s to mean + s (no ± in this deck).
- **Controls:** drag any dot (the heaviest, 6300 g, is marked); buttons
  "add a −999", "63 000 for 6300" (each starts from the opening state),
  "zoom to the birds", `reset`; a switch
  with two labelled positions, "mean and s" and "quartiles and whiskers". When a value leaves the frame the
  axis rescales in one animated step.
- **Printed:** N, mean, median, s; in the second mode the quartiles and the
  whisker ends.
- **Numbers (c):** opening 342, 4202 g, 4050 g, 802 g. After "add a −999":
  343, 4187 g, 4050 g, 849 g. After "63 000 for 6300": 342, 4368 g, 4050 g,
  3277 g. Quartile mode: 3550, 4050, 4750 g; whiskers 2700 and 6300 g.
- **Data:** `p08_penguins.json`, key `body_mass_g`.
- **Instruction:** "Drag a dot, or press a button, and read the three
  numbers."

### 3.3 NEW `CountsTable` (priority 1)

- **Draws:** a table of counts with its margins (labelled "all"); props
  `rows`, `cols`, `counts`, so the species × sex table and the rapid test's
  2 × 2 table can use it later. The table itself is the course's one shared
  table component (design 6.4): the 2 × 2 layout, truth in the rows and the
  decision in the columns, which P13's `TriggerCut` and P14's
  `ThresholdCounts` take as well; `CountsTable` adds the conditioning
  clicks on top of it.
- **Controls:** click a column head or a row head to make it the condition
  (the rest dims, each lit cell shows count ÷ margin); click a cell for
  both conditionals of that cell; "no condition" (each cell as a share of
  the total); `reset`.
- **Printed:** one readout line in the registry's notation, for example
  "P(Adelie | Dream) = 56 ÷ 124 = 0.45".
- **Numbers (c):** the table of slide 37; Dream: 0.45, 0.55, 0; Adelie:
  0.29, 0.37, 0.34; Biscoe: 0.26, 0, 0.74; no condition: 56 ÷ 344 = 0.16.
- **Data:** `p08_penguins.json`, key `species_by_island`.
- **Instruction:** "Click an island or a species to count only its birds."

### 3.4 NEW `NaturalFrequencies` (priority 1)

- **Draws:** 100 000 people as a bar split into infected and not infected,
  each split again by the test (four counts), and under it the positives
  alone: true and false positives drawn to one scale. A magnified inset
  keeps the 500 infected visible.
- **Controls:** sliders "share infected" (0.1% to 20%, opening 0.5%),
  "efficiency" (opening 53%), "false-alarm rate" (opening 0.4%); `reset`.
- **Printed:** the four counts, positives together, purity as a fraction
  and a decimal.
- **Numbers (c):** 0.5%: 500, 265, 235, 398, 99 102, 663, 265 ÷ 663 =
  0.40. 5%: 2650 and 380, 0.87. 0.1%: 53 and 400, 0.12. 10%: 5300 and
  360, 0.94. Counts are rounded to whole people; the fraction uses the
  rounded counts (every number shown is the number used).
- **Data:** `p08_rapid_test.json` (the three opening values and the source
  line).
- **Instruction:** "Move the share infected and watch the positives."

### 3.5 NEW `TwentyLooks` (priority 2)

- **Draws:** *k* boxes in a row, each a look at noise; a box lights in
  `--warn` with probability *p*. Under it a strip of 1000 seeded runs, the
  runs with at least one lit box marked.
- **Controls:** a slider for *k* (1 to 50, opening 20); buttons "run once",
  "run 1000", `reset`. Props `p` (default 0.05), `seed`, and labels, so the
  room's numbers (`:p="1/32"`, `:k="30"`: 0.61) can be shown from the
  lecturer's laptop if wanted.
- **Printed:** (1 − *p*)^k = 0.95^k, 1 − 0.95^k, and the share of the 1000
  runs with a find.
- **Numbers:** *k* = 1: 0.05; 14: 0.51; 20: 0.64; 50: 0.92 **(c)**; the
  three seeded shares *to compute* and quote in the note.
- **Instruction:** "Nothing is there. Press run and count the false finds."

### 3.6 NEW `SimpsonSplit` (priority 1)

One component for three tables: the penguins on the main path (slide 57),
the admissions and the vaccine table in For the Curious. A rate is the mean
of a column of 0 and 1, so one rule covers all three: a group's overall
value is the weighted mean of its strata, Σ (count × value) ÷ Σ count.

- **Draws:** one bar per group (its overall value); after the split, the
  bars grouped by stratum, one bar per group that has rows in the stratum,
  bar width proportional to its count, height its value. An empty cell (no
  Chinstrap on Biscoe) draws nothing.
- **Props:** `groups` (the bars compared: three islands; men and women;
  vaccinated and not), `strata` (the column to split by: species;
  departments; age groups), `cells` (for each group and stratum the count
  and either the cases, for a rate, or the mean), `unit` (g or %), `labels`,
  `split-label` ("split by species", "split by department", "split by age").
- **Controls:** buttons for the split, "merge", `reset`; hovering or
  clicking a bar prints its counts; clicking an overall bar prints its
  weighted mean with the numbers shown.
- **Printed:** each overall value with its count; per stratum the values
  and counts; one summary line computed from the data: "Adelie: 3688 to
  3710 g on the three islands"; "women admitted more often in 4 of 6".
- **Numbers, penguins (c):** overall Biscoe 4716 g (167), Dream 3713 g
  (124), Torgersen 3706 g (51). Split: Adelie 3710 g (44), 3688 g (56),
  3706 g (51); Chinstrap on Dream 3733 g (68); Gentoo on Biscoe 5076 g
  (123). Readouts: (44 × 3710 + 123 × 5076) ÷ 167 = 4716 g; (56 × 3688 +
  68 × 3733) ÷ 124 = 3713 g. Each readout holds with the rounded numbers it
  shows; the data script asserts it.
- **Numbers, admissions (c):** the tables of For the Curious 5 and 6.
- **Data:** `p08_penguins.json`, key `mass_by_island_species`;
  `p08_berkeley.json`; `p08_covid_israel.json`.
- **Instruction:** "Split the islands by species; watch the widths." For
  the admissions: "Split the applicants by department; watch the widths."

### 3.7 With the room (slide 46)

Props: a coin each. Expected numbers by room size in the "For the lecturer"
block: 20 people 0.47, 25: 0.55, 30: 0.61, 40: 0.72, 60: 0.85, 100: 0.96;
on average 30 ÷ 32 = 0.94 people with five heads in a room of 30 **(c)**.
If nobody stands: (31 ÷ 32)³⁰ = 0.39, said aloud and then built up on slides
47 and 48.

## 4. Machine check and CERN link

### 4.1 Machine check (slides 32, 33)

Two slides, the form of design 6.1 row 10: slide 32 sets the machine's
answer beside the hand number where that number first exists (minutes
54–57.5, inside 50 to 80); slide 33, `part="check"`, holds the checking
numbers, the mean for each count (minutes 57.5–60, 56 min before the end).

- **As a student writes it:** `penguins.csv` attached; "What is the mean
  bill length?"
- **As a specification:** "The file penguins.csv has 344 rows; a missing
  value is written NA. Take the column bill_length_mm (millimetres). Give
  its mean over the rows where it is not NA, to two decimals, the number of
  rows used and the number left out, and show the code."
- **Run on:** each free tool the room is likely to use, on the day the deck
  is built; the slide shows one real run with tool, date and whether code
  ran. Five runs of the short prompt; if the five answers differ, all five
  are shown.
- **Expected, to confirm at build (an expectation, not a transcript):** the
  answer 43.92 mm with no word about the 2 `NA` and no count; or the whole
  table passed through a "drop missing rows" step, 43.99 mm from 333 rows;
  or a number given from memory without reading the file (this table is in
  many tutorials). If the tool answers correctly and states the count, the
  slide shows that.
- **The check:** the count. 342 = 344 − 2; 15 021.3 ÷ 342 = 43.92. Slide 33
  gives the mean for each count: 342 → 43.92, 344 → 43.67, 333 → 43.99 mm.
- **On the slide, at most one line of the machine's code**, if that line
  made the difference (the only library call the deck may show).
- **Lecture page:** both prompts, the code and the full answers under
  "Lecture notes", slides 32–33.
- **Seminar:** the same two prompts are run live in showcase step 3.

### 4.2 CERN link (slide 12)

Data-quality flags: runs marked good or bad before analysis. Address:
`https://arxiv.org/abs/1911.04632` (ATLAS Collaboration, "ATLAS data
quality operations and performance for 2015–2018 data-taking", JINST 15
(2020) P04003). Read on 17 Dec 2026 in the abstract: 95.6% of the recorded
proton–proton collision data at 13 TeV certified for physics analysis. To
open again on the build day; a second address to *verify* then: a CMS list
of validated runs on `opendata.cern.ch`.

## 5. Recap, For the Curious, Check Yourself, glossary

### 5.1 Recap (slide 60)

| Part | You can now |
|--|--|
| Table | write five rules for a table and report the count each one fails by; name the mark for a missing value and count it |
| Spread | compute Σ, the mean, the variance and s by hand, with units; say when the median is the safer number |
| Probability | count P(A) and P(A \| B) from a table, tell P(A \| B) from P(B \| A), multiply for independent events |
| Groups | split a table by a third column before reading a mean or an r; name what must be ruled out before the word cause |

Row labels equal the section keywords (Table, Spread, Probability, Groups).

### 5.2 For the Curious (0 min; `layout: section`, `# For the **Curious**`)

1. `# Why the Divisor Is **N − 1**` (from L08 "Why **N − 1**"): the reason
   in three lines; its numerical check is on the main path (slide 26: 22.3,
   29.7 and 29.72 mm²). x̄ is the value that makes the sum of squares
   smallest (slide 20), so squares taken from x̄ are smaller than squares
   taken from the mean of the whole column; on average they are
   \frac{N − 1}{N} of them (a `FormulaSteps` step): \frac{3}{4} for four
   values (22.3 ÷ 29.72 = 0.75); dividing by N − 1 in place of N makes up
   for it. This is the only place in the course where the derivation stands:
   P9's For the Curious 8 is deleted in the cross-course pass (section 7.3,
   dependency 5).
2. `# The Formula of **r**` (from L08 "The Correlation Coefficient **r**"),
   in `FormulaSteps` on the first four measured birds: lengths 39.1, 39.5,
   40.3, 36.7 mm; depths 18.7, 17.4, 18.0, 19.3 mm; means 38.9 and
   18.35 mm; products of the deviations 0.07, −0.57, −0.49, −2.09, sum
   −3.08 mm²; s 1.549 and 0.827 mm; r = \frac{−3.08}{3 × 1.549 × 0.827} =
   −0.80 **(c)**. The word covariance is not used.
3. `# Bayes' **Rule**` (from L08), in `FormulaSteps`: P(infected | positive)
   = \frac{P(positive | infected) × P(infected)}{P(positive)} =
   \frac{0.53 × 0.005}{0.00663} = 0.40 **(c)**, beside the count
   265 ÷ 663.
4. `# The Data: Berkeley Graduate Admissions, **1973**` (short
   `<DataCard>`): the card of section 1.1 and the header with row 1
   verbatim, `rownames,Admit,Gender,Dept,Freq` and `1,Admitted,Male,A,512`.
   Numbers: 4526 applicants, 24 counts, six departments. Note: **Say:** a
   table of counts, not of people: each row says how many; the first column
   is only the row number. The university was checking itself for bias in
   admissions. **If asked:** the paper's university-wide figures (8442 men,
   44% admitted; 4321 women, 35%, *verify*) are a different table from
   these six departments (44.5% and 30.4%); the number of departments in
   the whole study is not said unless checked.
5. Demo · `# Admission Rates, Overall and by **Department**`
   (`SimpsonSplit`, 3 min when swapped in: two presses). Opening state: two bars,
   men 1198 of 2691 = 44.5%, women 557 of 1835 = 30.4% **(c)**. Caption:
   "Applicants to the six largest departments, 1973." Note: **Ask:** is
   this bias against women? **Do:** press "split by department": six pairs,
   bar width = applicants.

   | | A | B | C | D | E | F |
   |--|--|--|--|--|--|--|
   | men | 62.1% | 63.0% | 36.9% | 33.1% | 27.7% | 5.9% |
   | women | 82.4% | 68.0% | 34.1% | 34.9% | 23.9% | 7.0% |

   **(c)**. Women are admitted more often in A, B, D and F. Press "merge":
   the bars slide back into 44.5% and 30.4%. **Say:** watch the widths, not
   the heights.
6. `# Each Overall Rate as a Weighted Mean of Six **Rates**` (about 2.5 min
   when swapped in). The table now holds what is weighted: each sex's
   applications and rate in each department.

   | Dept. | men: applied | men: admitted | women: applied | women: admitted |
   |--|--|--|--|--|
   | A | 825 | 62.1% | 108 | 82.4% |
   | B | 560 | 63.0% | 25 | 68.0% |
   | C | 325 | 36.9% | 593 | 34.1% |
   | D | 417 | 33.1% | 375 | 34.9% |
   | E | 191 | 27.7% | 393 | 23.9% |
   | F | 373 | 5.9% | 341 | 7.0% |
   | all | 2691 | 44.5% | 1835 | 30.4% |

   **(c)**. `<FormulaSteps>`, the same form as slide 55 (count × value,
   added, divided by the count of all). Women: `\frac{108 × 82.4% + 25 ×
   68.0% + 593 × 34.1% + 375 × 34.9% + 393 × 23.9% + 341 × 7.0%}{1835}`;
   `= \frac{89 + 17 + 202 + 131 + 94 + 24}{1835}`; `= \frac{557}{1835} =
   30.4%`. Men: `\frac{825 × 62.1% + 560 × 63.0% + 325 × 36.9% + 417 ×
   33.1% + 191 × 27.7% + 373 × 5.9%}{2691} = \frac{1198}{2691} = 44.5%`
   **(c)**; each product, rounded to
   whole people, is that department's admitted count. Caption: "Simpson's
   paradox. The confounder: the department each applicant chose." (10
   words) Lecture notes: the department goes with where each sex applied
   and with how many it admits: 51% of the men and 7% of the women applied
   to A and B, the two departments that admit most; the plain means of the
   six rates are 38.1% (men) and 41.7% (women) **(c)**.
7. Demo · `# Severe COVID in Israel by Vaccination and by **Age**` (L08's
   two slides as one `SimpsonSplit`, 3 min when swapped in): 301 of
   5 634 634 vaccinated and 214 of 1 302 912 not vaccinated; under 50: 11
   of 3 501 118 and 43 of 1 116 834; 50 and over: 290 of 2 133 516 and 171
   of 186 078 (*verify* against the source named on the 2026 slide). Source
   line on the slide: "Severe COVID patients in hospital, 15 August 2021,
   Israeli Ministry of Health; table by J. Morris, 17 August 2021, counts
   as printed." Morris's post notes two copy typos in his own table, in his
   words "the 91.9 was 90.9 and 2,133,516 was 2,170,563", and says the
   rates are right (delivery log, 1 Dec 2026). The counts as printed add to
   the table's totals (3 501 118 + 2 133 516 = 5 634 634; 11 + 290 = 301),
   and the 2026 slides use them. At build: read the post again, decide
   which numbers the slide shows, and say so in the source line.
8. `# The Four Bill Lengths in **Python**` (from L08 "The Four Hours in
   **Python**"): the one runner of the deck, plain Python, prints `38.9`
   and `2.4 1.55`. It is the deck's one recall block allowed by the style
   guide's section "Mathematics": it shows the loop already built (the
   running total of slide 16, then the squares), nothing new. Needs the
   cover's `python:` block and `pnpm qa:runners`. Drop it if the deck is to
   stay without a runner.

### 5.3 Check Yourself (`<MCQ>`, 0 min)

1. A column of 344 cells holds 2 `NA`; the other 342 add to 15 021.3 mm.
   The mean with the `NA` set to 0: 43.92, **43.67**, 43.99, 37.86 mm.
2. The values 2, 4, 4, 6 mm. Their s: 1.41, **1.63**, 2.00, 2.67 mm.
3. One mass of 6300 g is typed as 63 000 g. Which number stays the same:
   the mean, s, **the median**, the sum.
4. 68 Chinstrap, all on Dream; 124 birds on Dream; 344 birds in all.
   P(Chinstrap | Dream): 0.20, 0.36, **0.55**, 1.
5. Five independent looks at noise, each with a 5% chance of a false
   find. At least one false find: 0.05, **0.23**, 0.25, 0.77.
6. Mean body mass: Biscoe 4716 g, Torgersen 3706 g; the Adelie alone: 3710 g
   and 3706 g. The islands differ because: Biscoe has more food; **most
   birds on Biscoe are Gentoo**; the means are wrong; chance.

Each question at most three lines; `code` spans only inside `question=`.
Answers on the lecture page.

### 5.4 Glossary

First defined here (design 8; `terms.json`, "First on" = the slide title;
each is defined in the visible text of that slide): sample (3, the caption),
deviation (19), variance (21), standard deviation (23), outlier (29, the
caption), probability (36), conditional probability (39), 2 × 2 table (42),
efficiency (sensitivity) (42), false-alarm rate (42), purity (43, the
readout), base rate (43, the caption), independent events (44), Simpson's
paradox (54), weighted mean (55), confounder (58), cause (58).

Defined again here in the list's words: histogram and bin (4, the caption),
mark (7), mean (18), median (28), percentile, quartile and box plot (30,
word for word from `terms.json`: percentile "the value a given share of the
way along the sorted list" (P6's), quartiles "the 25th and 75th
percentiles" (P7's), box plot in P7's sentence), machine check (32),
correlation (53).

Words for variation, as design 6.2 and `terms.json` fix them: "spread" (how
far data lie from their mean, measured by s) is this deck's word; "scatter"
appears once, in the lecture notes of slide 44 (counts scatter); "width"
only in "bar width" and "bin width"; "uncertainty" not used. "Error" stands
on a slide only in "error bar", "standard error", "systematic error" and
"error message", none of which this deck uses; a wrong value is a
"mistake" (slides 29 and 40).

Symbols first used here (8 registry rows, the deck's budget): *i* (14),
*xᵢ* (15), Σ (17), *x̄* (18), *s²* and *s* (21, 23), √ (22), P(A) and
P(A | B) (36, 39), *p* (49, used in (1 − *p*)^k). Read only: *r* (53).
Recalled: N, a power, *k* (the row for *k* in the merged `notation.json`
gains "looks (repeats)": section 7.3). Not in this deck: *n*, μ, σ, ±, z,
y, S, and no "<" or "≤" (comparisons are in words: "at least one", "more
likely than not"; the Units rule of slide 10 is written as ranges).

## 6. The seminar: pandas

Page `seminar_08.md`, by `docs/seminar-page-recipe.md` (run sheet on the
first screen), declared `<!-- ~120 min -->`: 12 + 43 + 50 + 13 = 118 min,
2 min of slack. Library of the week: pandas, one new package in the
environment `analysis`. Nothing handed out; both tables are read by the code
from their public addresses. Every output on the page is printed by a real
run when the page is built; the numbers below are what plain Python gave on
17 Dec **(c)** and are there to check the run against.

**Today's question:** was the ozone over New York in the summer of 1973
higher on hot days, and what do 37 empty cells do to the answer?

### Part 1 · Set up (12 min)

1. A new, empty folder `seminar-08`, then the fixed Part 1 block of
   `docs/seminar-page-recipe.md`, copied as it stands, with this week's
   library: one tested `conda` form (P7's single replacing line or the
   two-branch form, whichever the recipe settles on after the test on
   Windows and macOS), always `-c conda-forge` and `python=3.14`, here with
   `pandas` (and the libraries of the weeks before, as the recipe's block
   lists them); `conda activate analysis`; `conda env export
   --from-history > environment.yml`. **Check:** `python -c "import pandas;
   print(pandas.__version__)"` prints a version.

### Part 2 · Showcase on the penguins (43 min: 8 + 9 + 7 + 8 + 8 + 3)

Each example: the idea, a complete script the lecturer runs from the page,
its real output, **Notice:**, **Ask the room:**.

2. **Read the table from its address and count the NA of each column**
   (8 min). `pd.read_csv(URL)`, `.shape`, `.dtypes`, `.head()`,
   `.isna().sum()`. Output to expect: `(344, 8)`; NA counts 0, 0, 2, 2, 2,
   2, 11, 0. **Notice:** `read_csv` turned the text `NA` into a missing
   value without being told. **Ask the room:** what would it have done with
   −999? (`na_values=` is the answer.)
3. **The mean bill length, from an LLM and from the page** (9 min). The
   lecture's two prompts run live; then `df["bill_length_mm"].agg(["count",
   "mean", "std"])`: 342, 43.92, 5.46; `.fillna(0).mean()`: 43.67;
   `df.dropna(subset=["bill_length_mm"]).shape`: `(342, 8)`;
   `df.dropna().shape`: `(333, 8)`, and
   `df.dropna()["bill_length_mm"].mean()`: 43.99. **Notice:** three counts,
   three means; `.mean()` skips a missing value without a word; `dropna()`
   without `subset=` drops 9 measured bills. **Ask the room:** which of the
   answers do you trust, and what would you check first?
4. **Five checks, each a line with a count** (7 min).
   `df.duplicated().sum()` → 0; `df["species"].value_counts()` → 152, 124,
   68; `(~df["body_mass_g"].dropna().between(2000, 7000)).sum()` → 0 (the
   lecture's Units rule); `df["year"].value_counts().sort_index()` → 110,
   114, 120; `df.describe()` for the ranges (32.1–59.6 mm, 172–231 mm,
   2700–6300 g).
5. **A summary table by species** (8 min).
   `df.groupby("species")["flipper_length_mm"].agg(["count", "mean", "std",
   "median"])` → Adelie 151, 190.0, 6.5, 190; Chinstrap 68, 195.8, 7.1,
   196; Gentoo 123, 217.2, 6.5, 216; then `.quantile([0.25, 0.5, 0.75])` of
   `body_mass_g` → 3550, 4050, 4750. **Notice:** `std` divides by N − 1;
   `quantile` interpolates between neighbours, where the lecture counts
   share × N places, and the two rules give the same three values here.
6. **Two columns together: a table of counts, and r** (8 min).
   `pd.crosstab(df["species"], df["island"], margins=True)` → the lecture's
   table; `normalize="columns"` → P(species | island), 0.45 for Adelie on
   Dream; `normalize="index"` → P(island | species), 0.37. Then
   `df["bill_length_mm"].corr(df["bill_depth_mm"])` → −0.24, and the same
   two columns of `df[df["species"] == "Gentoo"]` → 0.64 **(c)**. **Ask the
   room:** which of the two tables answers "where do the Adelie live"?
7. **Library card** (3 min), the calls used above and no others: `read_csv`
   (`na_values`), `shape`, `dtypes`, `head`, `isna`, `dropna` (`subset`),
   `fillna`, `agg`, `value_counts`, `between`, `duplicated`, `describe`,
   `groupby().agg()`, `quantile`, `crosstab` (`margins`, `normalize`),
   `corr`.

### Part 3 · The problem, in pairs (50 min: predict 5, solve 25, check 10, hand in 10)

**The table:** daily air quality in New York, May to September 1973, R's
`airquality` via Rdatasets,
`https://vincentarelbundock.github.io/Rdatasets/csv/datasets/airquality.csv`
(200 on 17 Dec 2026, 3315 bytes). Sources named in R's documentation: ozone
from the New York State Department of Conservation, weather from the
National Weather Service (*verify* the wording and the licence). 153 rows, 7
columns: `rownames` (the row number, added by Rdatasets), `Ozone` (parts per
billion), `Solar.R`, `Wind` (miles per hour), `Temp` (degrees Fahrenheit),
`Month`, `Day` **(c)**. It marks a missing value with an empty cell: 37 in
`Ozone`, 21 of them in June, and 7 in `Solar.R` **(c)**.

**The page carries an analysis of about 25 lines that an LLM wrote for the
question**, generated when the page is built, with mistakes planted by
hand. One rule for what the page says about them (plan 5.3, with the
owner's decision 4e of 14 Dec: the answers to the planted mistakes are
folded on the public page like every other solution): above the script the
page states that an LLM wrote it and how many mistakes were planted by
hand; the list of the mistakes, which of them are the LLM's own and which
were planted, and their numbers are in the folded solution. Nothing is
published after the session. (Design 6.2: in a seminar file a wrong line is
a "planted mistake"; "error" is kept for "error bar", "standard error",
"systematic error" and "error message".)

Mistakes to plant by hand, each with the number that exposes it **(c)**:

| Planted mistake in the script | Its number | The right number |
|--|--|--|
| empty cells filled with 0 before the mean | mean ozone 31.9 ppb | 42.1 ppb from 116 days |
| "a hot day is above 30" with `Temp` taken as °C | 153 of 153 days are hot (the coldest day is 56 °F) | 80 °F = 26.7 °C: 73 of 153 days |
| N quoted as `len(df)` | 153 | 116 days with ozone |
| the mean of the five monthly means given as the mean of the days | 40.7 ppb | 42.1 ppb (June has 9 measured days) |
| P(hot \| high ozone) reported as P(high ozone \| hot) | 30 ÷ 31 = 0.97 | 30 ÷ 57 = 0.53 (ozone above 60 ppb, at least 80 °F) |
| "heat causes ozone" from r = 0.70 alone | – | sunlight and wind go with both (r with wind −0.60) |

1. **Predict**, on paper: higher or lower on hot days, by what factor; how
   many of the 153 days have an ozone value.
2. **Solve.** Find the mistakes with any tools; correct the script. Expected
   answer: 62.4 ppb on the 57 hot days with a value against 22.6 ppb on the
   59 others; medians 63 and 20 ppb **(c)**.
3. **Check the machine's work.** For each mistake: the check that exposes
   it and its number (a count, five rows by hand, a unit).
4. **Hand in**, the fixed hand-in block of `docs/seminar-page-recipe.md`
   copied as it stands: the corrected script, `environment.yml`, one result
   line (the two means with their counts: 62.4 ppb from 57 days, 22.6 ppb
   from 59), and the check log of three lines, "the prediction, the check,
   its number", added to `AI_USE.md`, the file each student keeps from
   Seminar 1 on.

Folded hints: the empty cells by month (5, 21, 5, 5, 1); °F to °C; the two
conditionals as a `crosstab`; *r* with `corr`. Folded solution, with the
list of mistakes.

### Part 4 · Show and discuss (13 min)

Two or three pairs show one mistake each and the check that found it. Then:
June has 9 measured days of 30; what does leaving June's gaps out do to a
summer mean? (The mean of the monthly means weighted by days is 40.9 ppb
against 42.1 ppb **(c)**.)

### Your project (optional)

The five checks on the project's own table, each with its count, written
into the README; the table's mark for a missing value named and counted.

Aims practised: reproducibility (a rule with a count, written down);
efficient work with data and files.

## 7. Timing, gates and the facts to verify

### 7.1 Timing (by the notes, `"timing": "notes"`)

On the shared brief's one timing convention: a demo slide 3 min plus 1 per
predicted press beyond three; a `FormulaSteps` slide 2 to 3 min; the room
5 to 8 min, stated; clips counted (this deck has none). Aim 110 to 118.

| Block | Slides | Minutes |
|--|--|--|
| Front matter | 1–5 | 8 |
| Checking a Table | 6–12 | 12 |
| Centre and Spread (machine check at minutes 54–60) | 13–33 | 40 |
| Counting a Probability | 34–51 | 39 |
| A Table Split into Groups | 52–60 | 17 |
| **Main path** | **60** | **116** |

Re-timed from 112.5 min: the `FormulaSteps` slides 18, 22, 23, 36 and 47
rise to 2 min (+3.5); the demos move to the convention (29 and 57 −0.5
each, 38 +0.5, 43 −0.5, 50 +1, after slide 29's reset press and slide 50's
second and third "run once" were dropped). No stretch runs past 40 min
without a section slide.

Inside it: the data slide 3; six demos 19 (3 + 3 + 3 + 3 + 4 + 3); with the
room 5 (and 4 for its calculation, slides 47 and 48); machine check 6, two
slides (54–57.5 and 57.5–60, design 6.1 row 10); CERN 2; six quick checks 6;
three recall slides 6.5 (4, 28, 30). The last section holds one demo (slide
57) at minutes 106.5–109.5; the last new notion is on slide 58; the answer
and the recap end 6.5 min after the demo. For the Curious, Check Yourself
and the glossary count 0. The swap to the admissions adds 4.5 min (120.5
min), paid by the first three items of the skip list (4 min): 116.5 min.

### 7.2 Gates

`pnpm qa --only 08-describing-data-and-probability` with the style checker
failing; `pnpm timing:check`; `node scripts/slide-words.mjs
08-describing-data-and-probability --max 25`; `scripts/check-demos.mjs`
(with the assertion of section 3.1); `pnpm qa:runners --only
08-describing-data-and-probability` if the runner stays; `mkdocs build
--strict` without `-q`; contact sheets read in batches; heavy renders under
`flock /tmp/slidev-stage-shots.lock`. Figures regenerated only with
`~/micromamba/envs/figures/bin/python figures/src/build.py --only
penguins,probability,cleaning,explainers` after `figures/src/p08_data.py`
has written the JSON; a first regeneration of `probability` and `cleaning`
rewrites their pre-9-Nov SVGs (commit them, or `git checkout` the ones not
meant to change); `grep -c '<image'` = 0 on `viz_penguins_*.svg`,
`viz_probability_coin_outcomes.svg`, `viz_cleaning_dq_chain.svg` and
`viz_explainer_box_masses.svg`. The lecture page's
slide numbers recounted after any slide is added or removed; the glossary's
"First on" titles re-run after any title changes.

**Word count of a draft, 17 Dec** (the visible text of every main-path slide
of section 2, run through `slide-words.mjs`; tables, KaTeX and component
props are not counted): no slide over 25. The fullest: slide 43, 24;
slide 33, 24 with its check line; slides 4 and 42, 23; slides 19, 21, 26
and 54, 22; slide 30, 20 plus the box plot's `terms.json` title (to count
once that sentence exists). Slides 42, 44
and 45 pass only with their formulas in `FormulaSteps` or KaTeX; a
conditional probability typed as plain text costs five words. To run again
on the built deck.

### 7.3 Dependencies outside this brief

This brief changes none of these files; the deck is not built before each is
done.

1. **The style-guide update of design 6.6**, in one commit with the checker:
   `card-glass` retired (the style guide still requires `card card-primary
   card-glass`; this brief uses `card card-primary`, design 6.2); the slide
   classes `demo`, `room` and `live` (the style guide still marks a demo
   `class: live`; this brief uses design 6.1); the section "Mathematics"
   (a number goes through `FormulaSteps`; Python on a slide only where code
   is the lecture's object, on machine-check slides, and in one recall
   block per deck), with CLAUDE.md's Lectures paragraph amended in the same
   commit; style guide 5's rules for division (stacked fraction, ÷, "/"
   only in code and paths) and for the thin space. Built before that
   commit, the deck breaks one of the two documents.
2. **`check-style.mjs`** and **`fmt.js`** gain "no space before %", "four
   digits closed, a thin space from five digits up" and the division rule
   (style guide 5), so all 2027 decks agree. The model deck L09 writes a
   space before % ten times; the style guide wins.
3. **The merged `notation.json`**, made before P10 is built: the row for
   *k* gains "looks (repeats)"; the row for *i* stays "which row, 1 … N"
   (slide 14's caption says which rows are numbered), and "Python counts
   from 0" is first in P4 and stands in this deck only in a note (slide
   14). **`terms.json`**: the sentences for percentile (P6), quartiles and
   box plot (P7) that slide 30 uses word for word, and the four words for
   variation (spread, width, scatter, uncertainty) of design 6.2.
4. **`check-demos.mjs`**: the assertion of section 3.1 (no μ, y, S or
   "miss" in this deck's `MissSquares`).
5. **The P9 brief and the design** (settled in the cross-course pass, fix
   6): P9's For the Curious 8, "Why N − 1", is deleted and its 9 and 10
   renumbered; "and the derivation of N − 1" leaves the design's P9
   Mathematics line and the P8 and P9 reuse lists where it is double; P9
   slide 5 recalls s with "N − 1", one number and no reason. The derivation
   stands in this deck only (For the Curious 1).
6. **The build design**, where this brief now differs from it: 1.4 item 4,
   the P8 entry of section 2, the P8 row of section 7 and the `SimpsonSplit`
   row of section 9 name Berkeley as the main-path case. Here the main path
   is on the penguins throughout, `SimpsonSplit` opens on the islands and
   takes means as well as rates, and Berkeley is For the Curious 4–6 with a
   swap. If the lecturer prefers the admissions on the main path, the swap
   of 1.4 is that deck.
7. **`FormulaSteps`**: the one stated subset for all decks is \div,
   \frac, \times, \approx, \leftarrow, |, e^{}, %, which now covers the bar
   of P(A | B), % and the stacked fractions of this deck. This deck also
   needs Σ (\sum), √ (\sqrt), x̄ (\bar{x}), subscripts (x_i) and powers
   (s^2, 0.95^{20}, (1 − p)^k), which the stated list does not name: the
   subset is to name them, or say that the list covers operators only.
   Test the steps of slides 17, 18, 21–23, 36, 39, 42, 45, 47 and 49 on a
   draft.
8. **`QuickCheck`** (shared brief): task and answer as props, so the word
   gate does not count them; the tasks here are at most 23 words anyway.

### 7.4 House rules that bind this deck

No library call on a slide (one line of the machine's code excepted). No
question-first slide: a question is an `**Ask:**` in the note or a quick
check that states its task. No slogan, no pair-play in a title. No visible
reference to another lecture, and no week number or "last week" in a note.
U+2212 for every minus (−999, −0.24, −2.2). No space before %; four-digit
numbers closed; division as in style guide 5. Every figure vector. A deck never sends the room to a file.
The penguin table is introduced on its own slide before its first number;
the rapid test carries its source line; the Berkeley table and the vaccine
table, when shown, carry their card and source line. Words, not symbols:
efficiency, false-alarm rate, purity. *n*, μ, σ and ± do not appear (P9); y,
S and "miss" do not appear (P10); "cut" is not used (a threshold is called a
threshold here). "Error" only in the four fixed phrases, none used here; a
wrong value is a mistake.

### 7.5 Facts to verify or compute before the deck is built

1. The quote: Laplace's sentence, its English wording, the work and year.
2. Berkeley (For the Curious 4–6): the paper's volume and pages (Science
   187, 398–404, 1975); that the table is the six largest departments; the
   number of departments in the full study (not said unless checked); the
   university-wide figures (8442 men, 44%; 4321 women, 35%) before the **If
   asked:** line uses them; the licence under which Rdatasets gives
   `UCBAdmissions`.
3. The rapid test: the version and year of Cochrane review CD013705 and
   its three values (53.0%, 99.6%, 0.5%); the delivery log of 1 Dec 2026
   says "2025 update".
4. ATLAS: reopen arXiv:1911.04632 on the build day (95.6% read in the
   abstract on 17 Dec 2026); the length of a luminosity block before it is
   said; one CMS validated-runs record on `opendata.cern.ch` (the portal
   answered 504 on 17 Dec).
5. The severe-COVID table (For the Curious 7): the eight counts against the
   source named on the 2026 slide; Morris's own note on two copy typos
   ("the 91.9 was 90.9 and 2,133,516 was 2,170,563"): which numbers are the
   corrected ones, and the slide's source line written to say which are
   shown.
6. Penguins, in Gorman et al. 2014: the method of sexing (a blood sample;
   the comments say "sexing primers") before the caption of slide 9 is
   written; that both adults of each study nest were sampled, in the
   paper's words, before the **Say:** line of slide 44 (the raw table has
   172 nests of two birds **(c)**); the egg stage, for slide 58; the sha256
   of `penguins.csv` recorded in the data script; the address of the raw
   table.
7. Slide 10, the Units rule: a source for the four limits (the sizes of
   adult Adelie, Chinstrap and Gentoo penguins), named in the lecture notes.
8. `TwentyLooks`: the share of 1000 seeded runs with a find at *k* = 1, 14
   and 20, from the component's generator.
9. Slide 26: the two means of the 100 000 draws with replacement from the
   data script's own seed (22.3 and 29.7 mm² with seed 8 on 17 Dec).
10. The machine check: run both prompts on the build day; record tool,
    date, whether code ran, the count it reports; five runs of the short
    prompt.
11. The seminar: every pandas output printed by a real run; the pandas
    version; `airquality`'s source wording and licence; the LLM-written
    analysis generated on the build day and its own mistakes listed apart
    from the planted ones in the folded solution; the recipe's Part 1 block
    as the recipe settles it after its test on Windows and macOS.
12. The `DataCard` short form and the `QuickCheck` props, once the shared
    briefs (design 11, the four shared briefs) have fixed them; the cover's
    `aims:` keys are fixed (section 1).
13. `FormulaSteps` on the steps of 7.3 item 7 (the bar of P(A | B), %, the
    stacked fractions, Σ, √, x̄, powers, words inside a step).
14. `slide-words.mjs` on the built deck: no main-path slide over 25.
15. Every number marked **(c)** printed again by `p08_data.py`; the
    script fails if one differs from this brief, and asserts that each
    weighted-mean line holds with the rounded numbers it shows (slides 55,
    57; For the Curious 6), and that the five percentiles of slide 30 come
    from the rule "share × N places".
16. Slide 30: the box plot's `terms.json` sentence (P7's), and the word
    count of caption and title together.

## 8. New and changed pieces, in one list

New components: `MeanMedianDrag`, `CountsTable`, `NaturalFrequencies`,
`TwentyLooks`, `SimpsonSplit` (all in the design's section 9; `SimpsonSplit`
with means as well as rates, section 3.6). Changed: `MissSquares` (data,
unit and every label as props; no μ, y, S or "miss" in this deck);
`FormulaSteps` only if the test of 7.3 item 7 asks for it. Shared forms
used: `DataCard`, `QuickCheck`, `MachineCheck`, `FormulaSteps`, `MCQ`.

New static figures, all SVG, in family modules with the prefix
`viz_<family>_` (no `viz_p08_`; cross-course fix 11). New family `penguins`
(`figures/src/penguins.py`): `viz_penguins_flipper_hist`,
`viz_penguins_flipper_hist_species`, `viz_penguins_measures`,
`viz_penguins_four_bills`, `viz_penguins_mean_square`,
`viz_penguins_bill_hist_sd`, `viz_penguins_species_bar`,
`viz_penguins_r_two`, `viz_penguins_depth_length_all`,
`viz_penguins_depth_length_species`, `viz_penguins_flipper_species`.
Family `probability`: `viz_probability_coin_outcomes`. Family `cleaning`:
`viz_cleaning_dq_chain`. From `explainers.py` (one picture per notion): the
box plot of slide 30, `viz_explainer_box` drawn on the body masses
(`viz_explainer_box_masses`; the 2026 plan's `viz_p08_mass_box` is
dropped), and the bins of slide 4.

Data script `figures/src/p08_data.py` (renamed from `p08_penguins.py`); it
writes the JSON that the `penguins` module and the components read.

Data files: `public/data/p08_penguins.json` (keys `body_mass_g`,
`species_by_island`, `mass_by_island_species`), `p08_berkeley.json`,
`p08_rapid_test.json`, `p08_covid_israel.json`.

## 9. Critic notes

The review of 17 Dec raised 24 issues. All were taken; the lines below say
which of the offered fixes was chosen, and where a fix was not applied as
written and why.

- **1 (the last section).** Option (a): the main path stays on the
  penguins and Berkeley moves to For the Curious 4–6 with a swap. One
  addition, so that the section keeps a demo: `SimpsonSplit` opens on the
  penguins (mean body mass by island, split by species; all numbers
  **(c)**). Slide 52's reading of *r* stays as one slide (now 53); without
  the second data set the section is 17.5 min and has four notions. This
  differs from design 1.4 item 4 (7.3, dependency 6).
- **2 (the weighted mean of six rates).** Both offered fixes are applied
  (rates per sex in the table; `FormulaSteps` for the women, then the men),
  but the weights are the applications, not the shares 0.059, 0.014, …:
  with the rounded shares the men's line adds to 44.55, which rounds to
  44.6 and not to the 44.5% shown, and the kit's rule is that every number
  shown is the number used. With counts, each product is the department's
  admitted count (89, 17, 202, …) and the form equals slide 55's.
- **3 (N − 1).** Slide 21 shows the division by 4 and then by 4 − 1. The
  100 000 draws are on the main path as slide 26, after the whole column
  (slide 25) and not directly after slide 21: the check needs the column's
  29.72 mm², and a simulation between s² and √ would break the ladder of
  slides 21–23. "With replacement" and "divided by N" are stated. The P9
  brief could not be edited from here (7.3, dependency 5; settled since in
  the cross-course pass, section 10).
- **7 (*p* and *k*).** *p* is kept and used: (1 − *p*)^k with 0.05 pushed
  through. P11 needs the symbol.
- **10 (wording).** All nine lines rewritten; the section line reads "Means
  and *r* …" because the main path no longer shows rates. L14's picture
  "Twenty Groups, Drawn by Lot" is not reused on slide 58: it is drawn from
  the LHCb file, which this deck does not introduce.
- **12 (%).** Applied throughout this brief; the checker's rule is a
  dependency (7.3, item 2), since this brief may not edit scripts.
- **16 (Part B alone).** The claim is dropped; the lecture page lists what
  a later start needs (section 1.4).
- **19 (the vaccine table).** The swap is in section 1.4; the typo note
  quotes Morris's sentence as the delivery log records it. Which of each
  pair is the corrected number is left to *verify*: the printed counts are
  the ones that add to the table's totals.
- **20 (the Berkeley file).** Partly wrong: the Rdatasets file does not
  quote its strings. Row 1 is `1,Admitted,Male,A,512`, as the brief had it;
  the header is `rownames,Admit,Gender,Dept,Freq`, so the file has 5
  columns, as the critic said. Both lines are now copied from the bytes of
  the download. The same `rownames` column is added to the seminar's
  `airquality` table (7 columns).
- **22 (*i*).** The registry row is left as it is; the caption of slide 14
  says which rows are numbered.
- **24 (the seminar).** Part 2 is 43 min (example 4 at 7 min, the card at
  3), `corr` and `dropna(subset=)` are used in examples 6 and 3, and the
  error list follows the owner's decision 4e (folded on the page).
- Issues 4, 5, 6, 8, 9, 11, 13, 14, 15, 17, 18, 21 and 23 are applied as
  written: sections 3.1; 1.4; slides 47–49; slide 44; slide 10; the titles
  of slides 26, 40, 41 and of sections 1 and 2; 7.3 item 1; section 5.4 and
  the captions of slides 3, 4, 29, 42, 43; 7.2; slide 56; slide 27; slide
  49; slides 37 and 45.

## 10. Cross-course coherence pass (17 Dec 2026)

What each of the 14 cross-course fixes changed in this brief; fixes that
ask nothing of P8 are marked so.

1. **One 2 × 2 layout.** Slide 42 keeps truth in the rows and the decision
   in the columns, its margins now labelled "all" (as P13's table), and its
   note gains "efficiency and false-alarm rate are read along a row, purity
   down a column"; slide 43's note says which count is read where.
   `CountsTable` sits on the one shared table component that P13's
   `TriggerCut` and P14's `ThresholdCounts` take (3.3). P11 leaves the
   2 × 2 thread in 1.3 and on the lecture page (hands on to P13 and P14).
   Slide 37's margins are "all" too, so the deck has one word for them.
2. **Division.** Every `FormulaSteps` and `$$` step that defines a quantity
   takes a stacked fraction (slides 18, 21, 36, 39, 40, 42, 45, 47, 55; For
   the Curious 1, 2, 3, 6); captions, tables, quick checks, readouts and
   notes take ÷; "/" remains only in code (`:p="1/32"`) and file paths. The
   rule stands above section 1. Slide 40 uses the stacked form because its
   caption reads the line. 7.3 item 7 records that the stated `FormulaSteps`
   subset names operators only; this deck also needs Σ, √, x̄, subscripts
   and powers.
3. **Percent and thousands.** No space before % (already so); four-digit
   numbers closed, a thin space from five digits up (stated above section
   1; no four-digit number in this brief carried a space, and no table
   column mixes four- and five-digit numbers).
4. **Percentile, quartile, box plot.** Slide 30 becomes recall slide 3 of 3,
   with the `terms.json` sentences word for word, the rule "share × N
   places" shown as a table row (17.1, 85.5, 171, 256.5, 324.9 places) and
   reprinting 3150, 3550, 4050, 4750 and 5650 g (re-computed on 17 Dec from
   the same file, sha256 matched; linear interpolation gives the same five),
   and the drawing `viz_explainer_box` on the masses. The claim "the
   course's one drawing of a box plot" and "the deck's only definition" are
   gone. To keep the limit of three recall slides, slide 16 is now the
   words step of the Σ ladder with a recall line in its note, not a recall
   slide.
5. **Notation.** *i*: "Python counts from 0" moves from slide 14's caption
   to its note (first in P4). *k* keeps its request "looks (repeats)" in the
   merged `notation.json`. No μ, no "<" or "≤" in this deck (5.4).
6. **N − 1.** The derivation stays in For the Curious 1 only; 7.3
   dependency 5 now records P9's deletion as settled.
7. Nothing asked of P8 (P12's hand-in line is made true by the recipe's
   hand-in block, which this seminar copies: fix 8).
8. **Seminar blocks.** Part 1 copies the recipe's fixed block
   (`python=3.14`, `-c conda-forge`, pandas, `conda activate analysis`,
   `conda env export --from-history > environment.yml`; the form waits for
   the Windows and macOS test). The hand-in copies the recipe's block: the
   script, `environment.yml`, one result line, and the three-line check
   log "the prediction, the check, its number" in `AI_USE.md`.
9. **Timing.** Re-timed on the shared convention: 116 min (was 112.5),
   60 slides; section 2 at exactly 40 min after slide 29 lost its reset
   press. The machine check is two slides (32 at minutes 54–57.5, the
   answer beside the hand number; 33 `part="check"` at 57.5–60). The
   admissions swap is 120.5 min before, 116.5 after, its skip-list
   payment.
10. **Links in words.** The lecture page names lectures by title as links,
    the notion in brackets; the data slide's **Say:** line names the
    notion and no week.
11. **Frame forms.** `aims: [reproducibility, data-and-files]`; the data
    script is `figures/src/p08_data.py` writing `public/data/p08_*.json`;
    the figures move to `viz_penguins_*`, `viz_probability_coin_outcomes`,
    `viz_cleaning_dq_chain` and `viz_explainer_box_masses` (section 8, 7.2).
    Every title already carried one bold keyword.
12. **Words for variation.** "Spread" is this deck's word; "scatter" once,
    in the lecture notes of slide 44; "error" leaves slides 29 and 40 and
    the seminar ("planted mistake"); slide 59's band and `MeanMedianDrag`'s
    band read "mean − s to mean + s", since ± is not used before P9 (7.4
    already said so; the figure label contradicted it). Recorded in 5.4.
13. **Slide 4.** Title and caption lead with "342 of 344 birds measured;
    three species" (slide 3's caption no longer says all 344 were
    measured); the bars are coloured by species on a click (47 Adelie
    and 15 Chinstrap in the 62-bird peak, all 36 Gentoo in the other,
    **(c)** on 17 Dec); the **Ask:** is "which numbers describe this
    column, and which rows do they leave out?" (1.2 and slide 4).
14. **Python on slides.** Section 2's forms cite the style guide's section
    "Mathematics"; For the Curious 8 is named as the deck's one recall
    block; 7.3 item 1 records CLAUDE.md's amendment in the same commit.

Open, for the lecturer or the shared briefs: the box plot's `terms.json`
sentence (slide 30's word count waits for it); the `FormulaSteps` subset
for Σ, √, x̄, subscripts and powers; the recipe's Part 1 form after its
Windows and macOS test.
