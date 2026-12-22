# P4 · Python and Environments: build brief

Date: 17 December 2026, revised the same day after the critic's review (26
issues; what was not taken as written is in section 8), and again for the
eleven cross-course coherence fixes (section 9). Branch `ff2027`.
Planning only: this file changes no deck, page, component or script. It is
written from `docs/superpowers/specs/2026-12-17-course-2027-build-design.md`
("the design") and `docs/style-guide.md`; where they and this brief
disagree, they hold, except for the decisions listed next.

Marks on numbers: **(c)** = computed in this session, 17 Dec 2026, from the
file fetched that day at its public address (Python 3.14.4); *verify* = from
memory or a published value; *at build* = recorded from a real run when the
deck is built.

## 0. Decisions taken in this brief

1. **The machine check closes Part 2, not Part 3.** The design lists it at
   the end of Part 3, which puts it at minute 92 of 105. Its rule 6.1
   (row 10, as revised) wants two slides: the machine's answer beside the
   hand number where that number first exists, inside minutes 50 to 80,
   and `part="check"` where the checking numbers exist, at least 15 min
   before the end. Here the answer (slide 35) runs at minutes 74–78, right
   after slide 33 makes the hand numbers 8.64 and 26.34; the checks
   (slide 36) end at minute 81, 30 min before the end. The failure that
   needs the word "environment" (an import the environment lacks) is shown
   in Part 3, on slide 46, right after the activation.
2. **The room runs the loop on five `sdev` values** (0.31, 0.37, 0.24, 0.31,
   0.47), which three students can add aloud. **The roles are the reader,
   `total` and `count`.** The design (section 7) names the third role `i`;
   `i` is the registry's "which row" (first used in P8), and the role counts
   the values added, which the code calls `count`. The second sheet is
   labelled `count`.
3. **The two-frame traceback stops on the header line**, not on a `#` line:
   its last line is `ValueError: invalid literal for int() with base 10:
   'year'` **(c)**. On a `#` line the same message quotes the whole line of
   70 characters and does not fit a slide.
4. **The counter in the code is named `count`**, on every slide, in
   `TraceLoop`, in `yearly_mean` and in the seminar. The expression of
   slides 20 and 22 says "count" too, so one quantity has one name. The
   registry's N (how many values), n (a counted number of events, P7 and
   P9) and i (which row, P8) are not used in this deck. `TraceLoop`'s table
   has the columns position, `value`, `total`, `count` (the design's
   section 9 lists `i` and `n`). No mathematical symbol is new on this main
   path (design, section 4: P2–P5 none).
5. **The seminar's problem file is NSIDC's December Arctic sea-ice extent**
   (one mark, `-9999`, in the value column itself). Fallback: NOAA's global
   monthly CH₄. Both were fetched and read today.
6. **Two scripts on one module.** `rise.py` works out the rise;
   `sdev_mean.py` works out the mean of `sdev` with the rule for the mark.
   Both import `co2.py`, whose `read_rows` keeps three items a row: year,
   `average`, `sdev`. The exit folder holds both scripts, so each number of
   the Answer slide is printed by a file in it (section 2.1, run today).
7. **`SmoothingWindow` leaves the main path** (For the Curious, first
   entry). The design's section 7 lists it among P4's main-path demos; it is
   not on a ladder and the answer does not need it, and its 3 min pay for
   the slide on `count = count + 1`, the five-value expression and the
   second script. Main-path demo slides: five (6, 21, 24, 41, 46).
8. **`TracebackSteps` is used on two slides**: case 1 (two frames) after the
   module, where two files first exist (41); case 2 (`ModuleNotFoundError`)
   right after the activation (46). **The activation (45) is `class: live`.**
9. **The package example is uproot, and the CERN slide shows two CMS Open
   Data records** that name their software (records 6004 and 30522, read
   today), not a table of addresses.
10. **51 main-path slides**, inside the design's 50–62 (section 2, as
    revised). Eleven of them are magic-move slides and five are
    `FormulaSteps` slides, built click by click, and one is the 5-minute
    room slide. A magic-move is not cut into one slide a step: that would
    break the picture of one program that grows.

## 1. Header

| | |
|--|--|
| Week, title | P4 · Python and Environments |
| Slug | `04-python-and-environments` |
| Source file | `lectures/content/slides/04_Python_and_Environments.md` (path to be confirmed by the shared manifest brief; the 2026 file `04_Command_Line_and_Files.md` keeps its name) |
| Manifest keys | `"style": 2027`, `"timing": "notes"`, `"split": {"lecture": 105, "seminar": 135}` (band 92–127 min) |
| Cover | `layout: cover`, `title: "Python and Environments"`, `aims: [automation, reproducibility]` (two of the four keys `tool-agnosticism`, `reproducibility`, `automation`, `data-and-files`), a `python:` block only if a runner needs a prelude |
| Parts | A Spreadsheet and a **Script** (10.5 min) · A Program, Grown in **Steps** (55.5 min + the machine check, 7 min) · Modules and **Environments** (30 min) |
| Main path | 51 slides, 111 min by the notes on the shared timing convention (section 7.1) |

### 1.1 The data set

Entry `co2-mlo` of `lectures/content/datasets.json`, written once by the
shared datasets brief and shared with P5's card. The common rows (maker,
address, licence, size, mark) are the same in both decks; P5 takes this
licence row, the file header's own words, in place of its own wording. The
per-deck fields for P4: `columns_used` = `year`, `average`, `sdev`, and
`ndays` in quick check 9; `row_verbatim` = the first row below.

| Field | Value |
|--|--|
| Name | Mauna Loa monthly mean CO₂ |
| What | CO₂ in dry air at Mauna Loa Observatory, Hawaii, one value a month, in ppm (molecules of CO₂ per million molecules of air) |
| Who made it (common) | C. D. Keeling, Scripps Institution of Oceanography, March 1958 to April 1974; NOAA Global Monitoring Laboratory since May 1974 (the file's header, read today) |
| Address (common) | `https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv` (200 on 17 Dec 2026); page `gml.noaa.gov/ccgg/trends/` |
| Licence (common) | "made freely available to the public and the scientific community" (the file's header); NOAA asks for a citation (*verify* the citation text on the trends page) |
| Columns | `year, month, decimal date, average, deseasonalized, ndays, sdev, unc` |
| Size (common) | 865 lines: 40 lines starting `#`, 1 header, 824 months (March 1958 to October 2026); 38 821 bytes, LF line ends **(c)**; one row is added a month |
| How it marks "unknown" (common) | `-1` in `ndays` (195 rows), `-9.99` in `sdev` (196 rows), `-0.99` in `unc` (194 rows); never in `average` **(c)** |
| One row, verbatim (`row_verbatim`, P4) | `1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99` |
| Checked | 17 Dec 2026; the file says `File Creation: Thu Nov 19 14:14:34 2026` |

Data script (to write, per design 6.4, in the shared form
`figures/src/pNN_data.py` → `public/data/pNN_*.json`): `figures/src/p04_data.py` reads the
file, writes `public/data/p04_co2.json` (`fetched`, `first: "1958-03"`,
`average`, `sdev`, `ndays`, `unc`, `yearly`) and prints every number below.
The deck shows the numbers of one fetch and names its date on the data card.

Every number the slides and demos show:

| Number | Value | Status |
|--|--|--|
| Lines, `#` lines, header, rows | 865, 40, 1 (line 41), 824 | (c) |
| First and last row | March 1958, 315.71 ppm (line 42); October 2026, 426.69 ppm | (c) |
| Lowest and highest month | 312.42 ppm (October 1958); 432.34 ppm (May 2026) | (c) |
| Marks | `sdev` −9.99: 196 (March 1958 to April 1974, December 1975, April 1984); `ndays` −1: 195; `unc` −0.99: 194 | (c) |
| The header's rule for the marks, lines 32–34 verbatim | `# Missing months have been interpolated, for NOAA data indicated by negative stdev` / `# and uncertainty. We have no information for SIO data about Ndays, stdv, unc` / `# so that they are also indicated by negative numbers` | (c) |
| `=AVERAGE(G42:G865)` (all 824 `sdev` cells) | −1.99 ppm (sum −1638.73) | (c), to record in a real spreadsheet *at build* |
| `sdev` without the marks | 0.51 ppm from 628 rows (0.15 to 1.31) | (c) |
| Line of January 1974 | 232 (before it: 40 + 1 + 10 + 15 × 12 = 231 lines); December 1974 is line 243 | (c) |
| The 12 `sdev` cells of 1974 (sheet rows 232–243) | −9.99 ×4, then 0.31, 0.37, 0.24, 0.31, 0.47, 0.22, 0.43, 0.29 | (c) |
| `AVERAGE` of those 12 | −3.11 (sum −37.32) | (c) |
| Without the 4 marks | 0.33 from 8 cells (sum 2.64) | (c) |
| The 12 `ndays` cells of 1974 (quick check, slide 9) | −1 ×4, then 13, 25, 24, 26, 22, 24, 26, 29; `AVERAGE` 15.4 days (sum 185); without the marks 23.6 days from 8 cells (sum 189) | (c) |
| The room's five values (May to September 1974) | totals 0.31, 0.68, 0.92, 1.23, 1.70; mean 0.34 ppm | (c) |
| The twelve means of 1959 | 315.58, 316.49, 316.65, 317.72, 318.29, 318.15, 316.54, 314.80, 313.84, 313.33, 314.81, 315.58 | (c) |
| Running totals, 1959 | 315.58, 632.07, 948.72, 1266.44, 1584.73, 1902.88, 2219.42, 2534.22, 2848.06, 3161.39, 3476.20, 3791.78 | (c) |
| Yearly means | 1959: 315.98; 1969: 324.62; 2015: 401.01; 2025: 427.35 ppm (sums 3791.78, 3895.45, 4812.15, 5128.19) | (c); 2025 may be revised by NOAA, recheck *at build* |
| Rise, first and last decade | 8.64 ppm (1959 to 1969); 26.34 ppm (2015 to 2025); ratio 3.05 | (c) |
| Rates | 0.86 and 2.63 ppm per year; back: 0.86 × 10 = 8.6 and 2.63 × 10 = 26.3 ppm; whole record 111.37 ppm ÷ 66 years = 1.69 ppm per year | (c) |
| Yearly cycle | 1959: 318.29 (May) to 313.33 (October), 4.96 ppm; 2025: 430.51 (May) to 424.37 (September), 6.14 ppm | (c) |
| Mean of the last 12 months (For the Curious) | from 315.37 (to February 1959) to 428.87 (to October 2026), 813 points | (c) |
| Months in which the line falls (For the Curious) | window 1: 306 of 823; 6: 368; 12: 8; 24: 1 | (c) |
| `824 // 12`, `824 % 12` | 68, 8; 68 × 12 + 8 = 824 | (c) |
| Calendar years | 10 months of 1958, 67 full years (1959 to 2025), 10 months of 2026: 10 + 67 × 12 + 10 = 824 | (c) |
| The rows as lists | `824 [1958, 315.71, -9.99] [2026, 426.69, 0.35]` | (c) |
| `python rise.py` | `824 8.64 26.34` | (c), Python 3.14.4 |
| `python sdev_mean.py` | `628 0.51`; with the `if` taken out, `824 -1.99` | (c), Python 3.14.4 |

### 1.2 Opening, question, answer

- **Opening object** (slide 4): the 824 monthly means as one curve with four
  numbers: 315.98 ppm in 1959, 427.35 ppm in 2025; 8.6 ppm in the decade
  from 1959, 26.3 ppm in the decade to 2025. The spreadsheet's `AVERAGE` of
  `sdev` (−1.99 against 0.51) opens Part 1 on slide 6.
- **Question, in the notes only** (`**Ask:**` on slide 4): why a script and
  not a spreadsheet?
- **Answer slide** (50), in two halves, each printed by a file of the exit
  folder:
  - the mark, which answers the question: the sheet's −1.99 beside
    `sdev_mean.py`'s `628 0.51`. The sheet shows no rule; the script holds
    the line `if row[2] < 0:`.
  - the rise, the deck's number: `rise.py` prints `824 8.64 26.34`, that is
    0.86 and 2.63 ppm per year, 3.05 times. A sheet can work this out too;
    the folder adds the lines that are read (`co2.py`), the Python they ran
    on (`environment.yml`) and one command that rebuilds the number.
  - The note claims no rule for a mark in `rise.py`: `average` has no marks.

### 1.3 Handover

| | |
|--|--|
| Receives | a typed command starts a program (recall slide 11, on `python rise.py`); a line of a file is text (bridge slide 14); the remainder, laddered in P3 (slides 26–27; recalled on slide 29); the fraction bar read as "over", laddered in P1 (its share slide, 30), used in this deck's `FormulaSteps` |
| Bridge slide | 14, "A Number Read from a File Is **Text**": `315.71` is six characters until `float()` |
| Recall lines | slide 7: 16 bits give 2¹⁶ = 65 536 patterns; slide 14: a character's byte, written as two hex digits (`3` is 33); slide 29: "`%`: what is left after every whole 12 is taken out, the remainder" (P3's sentence form); slide 45: the shell takes the first folder of `PATH` that holds the name |
| Hands on | a script and `environment.yml` (P5); the constructs of P5's `mean_co2.py`: the loop over `open(...)`, `startswith`, `continue`, `split`, `float`, `count = count + 1`, `round` (P5 adds `.replace` only; this deck has no `+=`, no slice and no f-string); a loop with a counter (P6); the running total (P8, as Σ and x̄); a rate (P10, as *a*) |
| Exit object | a folder of text files: two scripts, a module, an environment file, the data |
| `**Say:**`, data-set slide note | "A typed command starts a program that someone else wrote. Today the program is ours, and it reads this file line by line." |
| `**Say:**`, Answer slide note | "A folder of text files gives both numbers. Each of these files can also keep a history of its changes." |
| Lecture page, "Uses" | [Information and Data] (a file as bytes and text; the fraction bar); [Inside a Computer] (floating-point numbers); [The Command Line] (a typed command, `PATH`, a script; the remainder) |
| Lecture page, "Used later in" | [Git and GitHub, Alone and Together] (the folder under Git; a script built of this deck's constructs); [Algorithms and Data Structures] (a loop with a step counter); [Describing Data and Probability] (the running total as Σ); [Fitting by Gradient Descent] (a rate as a slope); [Reproducible Workflows and Tests] (pins in `environment.yml`) |

No visible slide text names another lecture. The two `**Say:**` lines above
are the links in words that the handover form (design 3.1, item 4) puts in
the notes of the data-set slide and the Answer slide; they name the notion,
never a week ("last week", "next week" and week numbers stay out of every
note); no other note points ahead. On the lecture page each title in
brackets is a link to that lecture's page (paths from the shared manifest
brief), with the notion after it in round brackets: titles survive a
reorder and a Business School fold, week numbers do not.

### 1.4 Mathematics: the ladders

No new symbol. Every expression is written in words and numbers, through
`FormulaSteps`, in the one subset the style guide states for all decks
(`\div`, `\frac`, `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`;
the words as `\text{}`, with `\ldots` on slide 22 and the thin space `\,`
before a unit: the components brief confirms these three belong to the
subset). Division follows style guide
section 5: a stacked fraction in every `FormulaSteps` step that defines a
quantity (slides 20, 22, 32, 33); ÷ in running arithmetic in captions,
tables, quick checks and notes (slides 9, 34, 36, the titles of 20 and 32);
"/" only inside code and file paths. The fraction bar is not laddered
here: P1 ladders it on its share slide (26 ÷ 31, then 26 over 31). The
order on the slides is the ladder's: picture, words, expression, number,
then the code or the demo; the small case by hand comes before the larger
one.

Python on a slide (the style guide's section "Mathematics"): a number goes
through `FormulaSteps`; Python stands on a slide where code is the
lecture's object. This deck is one of those (with P5's script, P6 and
P12), so its code slides are the lecture itself; slide 36 shows the one
library line of the machine's code.

| Notion | Picture | Words | Expression, one step a click | Number pushed through | Check |
|--|--|--|--|--|--|
| Accumulating loop and the mean | slide 19, three students on five values | slide 20: "add every value, divide by how many" | slide 20: mean = total over count, a stacked fraction, on the five values of the room | slide 20: (0.31 + 0.37 + 0.24 + 0.31 + 0.47) ÷ 5 = 1.70 ÷ 5 = 0.34 ppm; slide 21: `TraceLoop` on twelve; slide 22: (315.58 + … + 315.58) ÷ 12 = 3791.78 ÷ 12 = 315.98 ppm | slide 22, last click: `sum` and `len`, rounded to two decimals, print the same 315.98 |
| Rate as difference ÷ time | slide 31: two steps drawn on the yearly means | slide 32: "ppm gained per year" | slide 32: rate = rise over time, a stacked fraction, on round numbers | (325 − 316) ppm ÷ 10 years = 0.9; slide 33: 8.64 ÷ 10 = 0.86 and 26.34 ÷ 10 = 2.63 ppm per year | slide 33, last click, back through the expression: 0.86 ppm per year × 10 years = 8.6 ppm and 2.63 × 10 = 26.3 ppm, the two steps of slide 31 and the two brackets of slide 4. Quick check 34 applies the rate to the whole record (1.69) |
| Remainder (recalled, not laddered: P3 ladders it on slides 26–27, and `terms.json` defines it first there) | slide 29: 824 squares in rows of 12 | the recall line in P3's sentence form: "`%`: what is left after every whole 12 is taken out, the remainder" | `824 = 68 \times 12 + 8`; in code `824 // 12`, `824 % 12` | 68 and 8 | 68 × 12 + 8 = 824; by calendar year, 10 + 67 × 12 + 10 = 824 |

Recalled, not laddered: 2¹⁶ (slide 7) and the remainder (slide 29). For
the Curious holds no derivation.

## 2. The slide list of the main path

Form of each entry: **number. Title** · layout or class · source · minutes;
then what it shows, its numbers, the note. Every content slide: at most 25
words of prose, `card card-primary`, no emoji except the system label
`💻 zsh · Git Bash`, U+2212 for a minus in prose (code keeps the hyphen), a
note ending `(~N min)`. Numbers as style guide section 5 writes them: no
space before % (`2.2%`); a thin space from five digits up (`65 536`), four
digits closed (`3597`), except in a table column that mixes four- and
five-digit numbers, where every number gets it (slide 49); ÷, the stacked
fraction and "/" as in section 1.4. Every title carries one bold keyword,
in P3's form (decision 14 there): the last plain word of the title; where
the title ends in a command or a code span, the plain word before it. A
year or a number is not a keyword (slides 22, 27). Titles were run through
the test of `writing-lecture-slides`. The minutes follow the shared timing
convention (section 7.1).

Form of the code slides, to settle with the shared components brief: a
`{monaco-run}` block cannot be a step of a magic-move. Where an entry says
"magic-move", the steps are static `py` fences as in the 2026 deck, each
step a complete program that runs as it stands, with its real output in a
comment or in the output card below it; where it says "runner", it is one
runner block.

### Front (8 min)

**1.** Cover · `layout: cover` · form of design 6.1 · 1 min
- Note: **Say:** no Python is assumed. One file, one program grown line by
  line, then what the program needs around it.

**2.** Quote · `layout: quote` · NEW · 1 min
- "Programs must be written for people to read, and only incidentally for
  machines to execute." Harold Abelson and Gerald Jay Sussman, *Structure
  and Interpretation of Computer Programs*, 1985 (*verify* wording and
  year).

**3.** `# The Data: Mauna Loa Monthly **CO₂**` · default, `<DataCard>` · NEW · 3 min
- The five rows of 1.1 and the first row verbatim.
- Numbers: 865 lines = 40 + 1 + 824; marks −1, −9.99, −0.99.
- Note: **Say:** the line of 1.3. **Do:** point at `-9.99` in the row.
  **If asked:** two interpolated months (December 1975, April 1984) have
  `unc` 0.00 and `sdev` −9.99; since the 2022 eruption seven months come
  from Maunakea (the file's header).

**4.** `# The Rise of CO₂ in the First and the Last **Decade**` · `class: fill` ·
NEW figure `viz_python_co2_record.svg` · 3 min
- The 824 months as a line, ppm against year; the yearly means of 1959,
  1969, 2015, 2025 as four marked points; two brackets labelled 8.6 ppm and
  26.3 ppm.
- Note: **Ask:** why a script and not a spreadsheet? **Say:** the zigzag is
  the year: plants take CO₂ up in summer.

### Part 1 · A Spreadsheet and a Script (10.5 min)

**5.** `# A Spreadsheet and a **Script**` · `layout: section` · 0.5 min
- One line: "One column, averaged by a formula and by a script."

**6.** `` # The Mean of `sdev` in a **Spreadsheet** `` · `class: demo`,
`<AverageWithMark>` · adapts L05 "The Mean of weather.csv in a Spreadsheet"
· 4 min (four presses)
- Caption: "`sdev`: how much the days of one month differ, in ppm.
  Negative: no information (Scripps, to April 1974) or an interpolated
  month (NOAA)."
- Numbers: 12 cells, −3.11; 8 cells, 0.33; whole column −1.99 (824 cells),
  0.51 (628).
- The button "script" shows words, not code (no Python has been taught
  yet): "a script: cells below 0 skipped", and its result `8 0.33`.
- Note: **Do:** AVERAGE (12 cells lit, −3.11), AVERAGEIF (8 lit, 0.33),
  script (`8 0.33`), then the switch to "whole column", which shows the
  three results at once: −1.99, 0.51, `628 0.51`. **Say:**
  a spread cannot be negative; the sheet gave −1.99 with no warning.
  **If asked:** some spreadsheets write `,` between arguments; a Lithuanian
  system may not read `315.71` as a number at all.

**7.** `` # The Old `.xls` Format Holds 65 536 **Rows** `` · default, two tables, no
sentence caption · L05, same title (45 words of prose in 2026 by
`slide-words.mjs` **(c)**; here the facts sit in table cells) · 2.5 min
- Table 1:

  | | Old `.xls` | `.xlsx` |
  |--|--|--|
  | Bits for the row number | 16 | 20 |
  | Rows | 2¹⁶ = 65 536 | 2²⁰ = 1 048 576 |

- Recall line (`note-text`): "16 bits give 2¹⁶ = 65 536 patterns."
- Table 2, on a click (what, when, how many, source): positive COVID-19
  cases left out of England's daily figures · 25 September to 2 October
  2020 · 15 841 · Public Health England (*verify* the figures and the
  source).
- The 2026 rows about `weather.csv` are dropped (no generated data).
- Note: **Say:** the sheet showed a full table and a total; the rows past
  the limit were not there. **If asked:** the source of the PHE figures.

**8.** `# Spreadsheet Errors in Published **Research**` · default, one table, no
sentence caption · L05, same title (77 words in 2026 **(c)**) · 2.5 min

  | What | When | How many | Source |
  |--|--|--|--|
  | Gene names shown as dates: `SEPT2` as `2-Sep` | 2016 | 704 of 3597 papers with gene lists | Ziemann and others, *Genome Biology* |
  | Human genes renamed for this reason | 2020 | 27 | HUGO Gene Nomenclature Committee |
  | A mean over rows 30 to 44 instead of 30 to 49 | 2010, found in 2013 | 2.2%, not −0.1% | Reinhart and Rogoff; Herndon, Ash and Pollin |

- Every cell *verify* (the three references of the 2026 note).
- Note: **Say:** each error was found years later, by people who had the
  file. Written steps can be read the same day. **If asked:** the three
  references.

**9.** `` # `AVERAGE` over a Column with a **Mark** `` · `<QuickCheck>` · NEW · 1 min
- A column and a mark the room has not seen worked: `ndays`, the days
  measured in a month, −1 where unknown.
- Task: the twelve `ndays` cells of 1974: four hold −1, the other eight add
  to 189 days. Answer on a click: (189 − 4) ÷ 12 = 15.4 days; without the
  marks 189 ÷ 8 = 23.6 days **(c)**.
- Note: **Say:** 15.4 days is a possible answer, so this mean does not look
  wrong; −1.99 ppm did.

### Part 2 · A Program, Grown in Steps (55.5 min, then the machine check, 7 min)

**10.** `# A Program, Grown in **Steps**` · `layout: section` · 0.5 min
- One line: "From one value to the rise per decade."

**11.** `# A Typed Command Starts **Python**` · default, recall slide · adapts the
parked "Python Is a Program" · 1.5 min
- Diagram (`viz_python_command_starts.svg`, diagram variant): the shell
  starts `python`; `python` reads `rise.py` from the top; the output returns
  to the terminal. Below, one `💻 zsh · Git Bash` card:
  `$ python rise.py` and `824 8.64 26.34`.
- Note: **Say:** a script is a text file of steps; `python` reads it from
  the top, one line at a time.

**12.** `` # A Name for a **Value**: `=` `` · default, magic-move · L05, same title ·
2 min

```py
first = 315.71              # March 1958, ppm
highest = 432.34            # May 2026
print(highest - first)      # 116.63
```

- Card: "`=`: work out the right side, then put the name on it. `#`: the
  rest of the line is for the reader."
- Note: **Ask:** what does `print(first)` show, the word or the number?

**13.** `` # A `list`: Values in **Order** `` · default, magic-move · L05, same title ·
2.5 min

```py
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
print(year_1959[0])       # 315.58
print(year_1959[4])       # 318.29
print(len(year_1959))     # 12
```

- Card: positions are counted from 0; `len` counts the items.
- Note: **Ask:** which month is position 4? May, the highest of the year.

**14.** `# A Number Read from a File Is **Text**` · default, magic-move, bridge and
recall slide · adapts L05 "Text: a str, Position by Position" and the first
step of "A Loop over the Lines of a File" · 2.5 min

```py
line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"
parts = line.split(",")
print(len(parts))         # 8
print(parts[3])           # 315.71
print(parts[3] + "1")     # 315.711
```

- Caption: "`line.split(",")`: a function that belongs to the text, written
  after a dot (a method)."
- Under it a two-row table, the recall line in its row labels: "character"
  `3 1 5 . 7 1`; "its byte, as two hex digits" `33 31 35 2E 37 31` **(c)**.
- Note: **Say:** a file holds bytes; each character is stored as one byte,
  and `3` is the byte 33. Read as text they are six characters, not yet a
  number. `split` cuts the line at each comma into a list of 8 texts.

**15.** `` # Text Is Not a **Number**: `float()` `` · default, magic-move in three
steps, each a complete program, with the output card below · L05, same
title · 2.5 min

Step 1, output `TypeError: can only concatenate str (not "int") to str`
**(c)**:

```py
text = "315.71"
print(text + 1)
```

Step 2, output `316.71` and `1959`:

```py
text = "315.71"
value = float(text)
print(value + 1)          # 316.71
print(int("1958") + 1)    # 1959
```

Step 3, output `ValueError: could not convert string to float: 'average'`
**(c)**:

```py
print(float("average"))
```

- One line defines the term: "A value has a type: `"315.71"` is text
  (`str`), `315.71` a number (`float`), `1958` a whole number (`int`)."
- Note: **Say:** Python does not guess. Where the sheet made `SEPT2` a date,
  `float` stops and names the text. `average` is the header's fourth part.
  `int()` does the same for a whole number such as the year.

**16.** `` # What `+` Does with Text and with **Numbers** `` · `<QuickCheck>` · NEW ·
1 min
- Task: `"-9.99" + "1"` and `float("-9.99") + 1`. Answer: the text
  `-9.991`; the number −8.99 **(c)**.

**17.** `` # Add One to a **Count**: `count = count + 1` `` · default, magic-move in
four steps · L05, same title (34 words in 2026 **(c)**; the card is cut) ·
1.5 min

```py
count = 0
count = count + 1
count = count + 1
count = count + 1
print(count)   # 3
```

- Steps as in 2026: one update and `print` (1), then three updates (3).
- Card: "The right side first, with the value `count` has now; then the
  name goes on the result. Not an equation."
- Note: **Do:** the room says the value of `count` aloud at each click: 0,
  1, 2, 3. **Say:** the same name on both sides of `=`: the old value goes
  in, the new one comes out.

**18.** `` # `for`: Once for Each **Item** `` · default, runner · L05, same title, first
step only · 2.5 min

```py
cells = [0.31, 0.37, 0.24, 0.31, 0.47]
for value in cells:
    print(value)
```

- Table of three rows: the `for` line ends with `:`; the block is indented
  by 4 spaces; `value` names each item in turn.
- Numbers: five `sdev` values, May to September 1974; five lines printed.
- Note: **Ask:** how many lines does it print?

**19.** `# Three Students Run the **Loop**` · `class: room` · NEW · 5 min
(the room, stated: the convention's 5 to 8)
- Three-step diagram: the reader says the next value; `total` adds it and
  says the new total; `count` adds one. Expected: 0.31, 0.68, 0.92, 1.23,
  1.70; count 5.
- Props (lecture page, "For the lecturer"): five cards with the values, two
  sheets labelled `total` and `count`, a marker.
- Note: **Do:** three volunteers; the room says each total before `total`
  does. **Say:** a start value before the loop, an update inside it, the
  result after it.

**20.** `# The Mean of Five Values: Total ÷ **Count**` · default, `FormulaSteps` ·
NEW · 2 min

```
\text{mean} = \frac{\text{total}}{\text{count}}
= \frac{0.31 + 0.37 + 0.24 + 0.31 + 0.47}{5}
= \frac{1.70}{5}
= 0.34 \,\text{ppm}
```

- Caption: "Add every value, divide by how many."
- Note: **Say:** the two sheets of the room, one divided by the other.

**21.** `# The Loop, Turn by **Turn**` · `class: demo`, `<TraceLoop>` on the twelve
means of 1959 · replaces L05's table of the same title · 3 min (three
presses)

```py
total = 0.0
count = 0
for value in year_1959:
    total = total + value
    count = count + 1
print(round(total / count, 2))
```

- Numbers: the twelve running totals of 1.1; count 12; 315.98.
- Note: **Do:** "step" through two turns (315.58, then 632.07), then "run":
  3791.78, 315.98. **Say:** the two sheets of the room are two names; the
  computer keeps the total. `round(x, 2)` keeps two decimals. **If asked:**
  unrounded, the second total prints 632.0699999999999: a float is rounded.

**22.** `# The Mean of the Twelve **Months** of 1959` · default, `FormulaSteps`,
then one runner line · NEW · 2.5 min

```
\text{mean} = \frac{\text{total}}{\text{count}}
= \frac{315.58 + 316.49 + \ldots + 315.58}{12}
= \frac{3791.78}{12}
= 315.98 \,\text{ppm}
```

- Last click, the check:
  `print(round(sum(year_1959) / len(year_1959), 2))` prints `315.98`.
  Unrounded, Python 3.14 prints 315.9816666666666 from `sum` and
  315.9816666666667 from the loop **(c)**: keep `round` on the slide.
- Note: **Say:** `sum` and `len` are built in; the loop is what they do.
  This is the 315.98 of the opening figure.

**23.** `` # A Condition Is True or **False**: `if` `` · default, magic-move in two
steps · adapts L05 "Choose a Block: if, elif, else" (no `elif`) and "Skip
the −999 Rows: continue" · 2.5 min

Step 1:

```py
value = -9.99
print(value < 0)        # True
print(value == -9.99)   # True: == asks "equal?"
if value < 0:
    print("a mark")     # a mark
```

Step 2:

```py
for value in [-9.99, 0.31, 0.37]:
    if value < 0:
        continue
    print(value)        # 0.31, then 0.37
```

- Beside it, a `text` fence labelled "`co2_mm_mlo.csv`, lines 33–34", the
  file's own words: `# and uncertainty. We have no information for SIO data
  about Ndays, stdv, unc` / `# so that they are also indicated by negative
  numbers`.
- Captions (24 words together): "Negative `sdev`: no information (Scripps,
  to April 1974) or an interpolated month (NOAA)." "`continue`: skip the
  rest of the block, take the next item."
- Note: **Say:** the rule for the mark comes from the file's own header, not
  from a guess. SIO is Scripps. **If asked:** line 32 says the same of the
  two months NOAA interpolated, December 1975 and April 1984.

**24.** `` # The Mean of `sdev` With and **Without** the `if` `` · `class: demo`,
`<TraceLoop>` on the 12 cells of 1974, with its switch · replaces L05 "Skip
the −999 Rows: continue" · 3 min (three presses: run, the switch, a step
to the first mark)

```py
total = 0.0
count = 0
for value in cells:
    if value < 0:
        continue
    total = total + value
    count = count + 1
print(count, round(total / count, 2))
```

- Numbers: switch off, `12 -3.11` (total −37.32); switch on, `8 0.33`
  (total 2.64).
- Note: **Do:** run with the switch off, then turn it on and step to the
  first mark; point at `continue`: the two lines below it are skipped. **Say:** the sheet's two
  formulas, with the rule visible.

**25.** `` # Read a File Line by **Line**: `open` `` · default, static `python` fence
and a `💻 zsh · Git Bash` card with the real output · L05 "Read a File:
open", simplified · 3 min

```py
count = 0
for line in open("co2_mm_mlo.csv"):
    count = count + 1
print(count)
```

- Output: `865`. Under it the file's first line as `print(line)` shows it.
- Note: **Say:** `open` hands the loop one line of text at a time.
  **If asked:** the browser's Python cannot read a file on this laptop, so
  the output is recorded.

**26.** `` # Skip the **Lines** That Start with `#` `` · default, magic-move in three
steps · NEW · 3 min
- Step 1: `if line.startswith("#"): continue` inside the loop; prints `825`.
- Step 2: `parts = line.split(",")`, `year = int(parts[0])`; the program
  stops: `ValueError: invalid literal for int() with base 10: 'year'`
  **(c)**.
- Step 3: a second `if line.startswith("year"): continue`; prints `824`.
- Caption: "A traceback is Python's report of where it stopped. Its last
  line says what went wrong."
- Note: **Ask:** before step 2: which line is left that is not data?
  **Say:** `startswith` is a method of the text, like `split`.

**27.** `# The **Line** That Holds January 1974` · `<QuickCheck>` · NEW · 1 min
- Task: 40 lines start with `#`, then the header, then the months from
  March 1958. Answer on a click: 40 + 1 + 10 + 15 × 12 = 231 lines come
  before it; January 1974 is line 232 **(c)**, the first row of the sheet
  on slide 6.

**28.** `# All 824 Rows in One **List**` · default, the last step of slide 26's
magic-move carried on, and its output · adapts L05 "All Temperatures of a
File: temps(path)" · 2 min

```py
rows = []
for line in open("co2_mm_mlo.csv"):
    ...
    parts = line.split(",")
    rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
print(len(rows), rows[0], rows[823])
```

- The two `if` tests of slide 26 stay collapsed as `...`; the three new
  lines are lit (`rows = []`, `rows.append(…)`, the `print`).
- Output: `824 [1958, 315.71, -9.99] [2026, 426.69, 0.35]` **(c)**.
- Note: **Say:** each row is a small list: the year, the monthly mean, its
  `sdev`. `append` is a method of the list: it adds one item at the end.

**29.** `` # 824 Months in Rows of **Twelve**: `//` and `%` `` · default, recall
slide, `FormulaSteps` beside `viz_python_months_grid.svg` · NEW · 2 min
- 824 squares in rows of 12: 68 full rows and a row of 8. `FormulaSteps`:
  `824 = 68 \times 12 + 8`. Code card: `print(824 // 12, 824 % 12)` gives
  `68 8`.
- Recall line (`note-text`), in P3's sentence form: "`%`: what is left
  after every whole 12 is taken out, the remainder."
- On a click the same squares are coloured by calendar year, with one
  caption: "By calendar year: 10 + 67 × 12 + 10 = 824. `//` counts rows of
  twelve, not years."
- Note: **Say:** the remainder again, now with the year's 12 in place of
  a byte's 256; `//` counts the whole rows. The record starts in March, so
  each row of twelve holds months of two years; a yearly mean needs the
  twelve months of one year. A script that cuts the list every twelve
  items gets this wrong.

**30.** `` # Write a Step **Once**: `def` `` · default, magic-move in three steps · L05,
same title · 3 min

```py
def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count

print(round(yearly_mean(rows, 1959), 2))   # 315.98
```

- Step 1 is the loop with 1959 written in it; step 2 wraps it in `def`;
  step 3 adds the call for 2025: 427.35.
- Caption: "`def` names a block and its inputs; `return` hands the result
  back."
- Note: **Ask:** what changes for 2025? One number in the call. **If
  asked:** a year the file does not have ends in `ZeroDivisionError`
  **(c)**.

**31.** `# Yearly Means, 1959–2025, with Two Ten-Year **Steps**` · `class: fill` ·
NEW figure `viz_python_co2_rate.svg` · 1.5 min
- The 67 yearly means as points; two right-angled steps: 10 years across and
  8.64 ppm up (1959 to 1969); 10 years across and 26.34 ppm up (2015 to
  2025).
- Note: **Say:** the same width, three times the height.

**32.** `# A Rate: Difference ÷ **Time**` · default, `FormulaSteps` · NEW · 2 min

```
\text{rate} = \frac{\text{rise}}{\text{time}}
= \frac{325 - 316}{1969 - 1959}
= \frac{9 \,\text{ppm}}{10 \,\text{years}}
= 0.9 \,\text{ppm per year}
```

- Caption: "ppm gained per year."
- Note: **Say:** round numbers first; the unit is the rise's unit per the
  time's unit.

**33.** `# The Rate in the First and in the Last **Decade**` · default, two
`FormulaSteps` columns and one line of code · NEW · 2.5 min
- Each column a stacked fraction, one step a click:

```
\text{rate} = \frac{324.62 - 315.98}{10}
= \frac{8.64}{10}
= 0.86 \,\text{ppm per year}
```

```
\text{rate} = \frac{427.35 - 401.01}{10}
= \frac{26.34}{10}
= 2.63 \,\text{ppm per year}
```

- Code: `(yearly_mean(rows, 1969) - yearly_mean(rows, 1959)) / 10`.
- Last click, the check, back through the expression: 0.86 ppm per year ×
  10 years = 8.6 ppm; 2.63 × 10 = 26.3 ppm: the two steps of the figure.
- Note: **Say:** 26.34 ÷ 8.64 = 3.05: three times as fast. Per decade: 8.6
  and 26.3 ppm, the numbers of the opening.

**34.** `# The Rate over the Whole **Record**` · `<QuickCheck>` · NEW · 1 min
- Task: 315.98 ppm in 1959, 427.35 ppm in 2025. Answer: 111.37 ppm ÷ 66
  years = 1.69 ppm per year.

**35.** `# The Rise per Decade, Asked of a **Machine**` · `<MachineCheck>` (the
machine's answer beside the hand numbers of slide 33) · NEW · 4 min
- The two-row table "By hand | The machine": what was asked, the tool, the
  date, whether code ran, what came back; all from the real run (section 4).
  By hand: 8.64 and 26.34 ppm from 824 rows.
- Note: **Say:** the prompt is as a student writes it. **Ask:** which
  decades did it take, and from how many months each?

**36.** `# Three Numbers That Check the Machine's **Script**` ·
`<MachineCheck part="check">`, table · NEW · 3 min
- Rows: rows read, 824; the mean of 1959 by hand, 3791.78 ÷ 12 = 315.98;
  the mean of 2025, 5128.19 ÷ 12 = 427.35. A fourth column holds the
  machine's values from the run. Under it, the single line of its code the
  check is about (the one allowed library line).
- Note: **Say:** count the rows first; then one year by hand, from twelve
  numbers of the file. **Ask:** which of the three would catch decades cut
  at 1960, 1970, …? (The specification form of the prompt is in the lecture
  page's "For the lecturer" block, not on the slide and not in what is
  said.)

### Part 3 · Modules and Environments (30 min)

**37.** `# Modules and **Environments**` · `layout: section` · 0.5 min
- One line: "Where the program's functions and Python itself come from."

**38.** `` # A Module: a File of **Functions**, `co2.py` `` · default, magic-move in two
steps · L05, same title · 2.5 min
- Step 1: a first line `# co2.py: read NOAA's monthly CO2 file` and
  `read_rows(path)` (the loop of slide 28 with `return rows`), shown cut
  with `...`; step 2: `yearly_mean` added, cut the same way. The file in
  full is in section 2.1.
- Note: **Say:** a module is a `.py` file of definitions; it prints nothing.

**39.** `` # Use the **Module**: `import co2` `` · default, static fence and a
`💻 zsh · Git Bash` card · L05 "Use the Module: import weather" · 2.5 min

```py
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
first = co2.yearly_mean(rows, 1969) - co2.yearly_mean(rows, 1959)
last = co2.yearly_mean(rows, 2025) - co2.yearly_mean(rows, 2015)
print(len(rows), round(first, 2), round(last, 2))
```

- Output: `$ python rise.py` and `824 8.64 26.34`.
- Note: **Say:** the script holds its own question; how a line is read is in
  the module, written once. The dot again: `co2.read_rows` is the function
  `read_rows` of the module `co2`.

**40.** `` # A Second Script on the Same **Module**: `sdev_mean.py` `` · default,
magic-move in two steps and a `💻 zsh · Git Bash` card · NEW · 1.5 min
- Step 1: the eight lines of slide 24, as the room knows them. Step 2: the
  changed lines lit: `import co2` and
  `rows = co2.read_rows("co2_mm_mlo.csv")` on top, `for row in rows:`, and
  `row[2]` where `value` stood (the file in full: section 2.1).
- Output: `$ python sdev_mean.py` and `628 0.51` **(c)**.
- Caption: "Without the `if`: `824 -1.99`, the sheet's `AVERAGE`."
- Note: **Say:** the sheet's −1.99 and the 0.51, now from the whole file.
  The rule for the mark is one line of this script; the module reads the
  file for both scripts.

**41.** `# A Traceback Through Two Files, Read from the Last Line **Up**` ·
`class: demo`, `<TracebackSteps case="1">` · adapts the parked "Anatomy of
a Traceback" · 3 min (three clicks)
- `rise.py` with the header test removed from `co2.py`; two frames; last
  line `ValueError: invalid literal for int() with base 10: 'year'`
  **(c)**.
- Note: **Do:** click the last line (what), the frame above it (where:
  `co2.py`, line 9, the line with `int`), the frame above that (called
  from: `rise.py`, line 3). **Say:** the error is in the module; the script
  that called it is named one frame up.

**42.** `` # Where `import` Looks: Three **Places** `` · default,
`viz_python_import_places.svg` (diagram variant) · adapts L05 "What import weather
Does" · 1.5 min
- Three shelves, searched in order: the script's folder (`co2.py`), the
  standard library that comes with Python (`math`, `csv`), the installed
  packages (pip only, until a package is installed; the real list and its
  count from `conda list` and `python -m pip list` *at build*).
- Note: **Say:** a name found on no shelf ends the program with
  `ModuleNotFoundError`.

**43.** `# A Package: Files, a Version and What It **Needs**` · default, table and
one terminal card · L04 "What a Package Is" · 2 min
- Table for uproot on conda-forge: files; name and version; the packages it
  needs; its source, a channel. The version, the names of the packages it
  needs and the count `conda install uproot --dry-run` would add to a
  Python-only environment *at build*.
- Caption: "`conda`: a package manager. It installs packages from a
  channel, here conda-forge."
- Card: `conda install uproot`.
- Note: **Say:** uproot is a Python package that reads the files of ROOT,
  the analysis program of CERN. One package asked for, several installed:
  conda reads what each needs. **If asked:** conda comes with Miniforge, an
  installer set to conda-forge.

**44.** `# An Environment: One Python and Its **Packages**` · default,
`viz_python_environments.svg` (diagram variant) and one terminal card · L04 "conda:
Packages for Python, in Environments" and L05 "An Environment: One Python
and Its Packages" · 2 min
- Two folders, `base` and `analysis`, each with its own `python` and its own
  packages. Card: `conda create -n analysis python=3.14` (version *at
  build*), with one caption: "`conda create`: a new environment, a folder
  of its own."
- Note: **Say:** a project gets its own folder of Python and packages; an
  upgrade for one project cannot break another.

**45.** `` # Activation Puts the Environment **First** on `PATH` `` · `class: live` ·
L04 "Activation Changes PATH" · 3 min
- The lecturer types in a terminal: `type python`, `conda activate
  analysis`, `type python`. The slide holds the same three lines with their
  recorded output, shown on a click as the fallback: the path changes from
  `…/base/bin/python` to `…/envs/analysis/bin/python` (recorded *at build*;
  Git Bash paths in the note).
- Recall line: "The shell takes the first folder of `PATH` that holds
  `python`."
- Lecture page, "For the lecturer": the environment `analysis` exists on
  the lecturer's laptop before the lecture; the terminal starts in `(base)`.
- Note: **Live:** the three commands, the prompt changing from `(base)` to
  `(analysis)`. **Ask:** which `python` answers after activation? **Say:**
  nothing is copied; one list changes order.

**46.** `` # The Machine's **Script** in `analysis`: `ModuleNotFoundError` `` ·
`class: demo`, `<TracebackSteps case="2">` · NEW · 3 min (two clicks and
the room's answer)
- The machine's script of slide 35 run in `analysis`; one frame, line 2;
  last line `ModuleNotFoundError: No module named 'numpy'`, as recorded on
  21 December 2026 (seminar page, section 7). This brief had expected
  pandas before any run; pandas and Matplotlib are the script's other two
  imports. On a click: `conda install numpy pandas matplotlib` (115
  packages on Linux, recorded 22 December 2026).
- Note: **Do:** click the last line (what), then the frame (where: line 2,
  the `import`). **Ask:** what has to change, the script or the
  environment? **Say:** it ran where the machine wrote it and stops here:
  the script is the same, the environment is not.

**47.** `` # Write the Environment **Down**: `environment.yml` `` · default, one
terminal card and the file · L04, same title · 2 min

```text
name: analysis
channels:
  - conda-forge
dependencies:
  - python=3.14
```

- Card: `conda env export --from-history > environment.yml` (the form of
  the seminar recipe's fixed block); on another laptop
  `conda env create -f environment.yml`.
- Note: **Say:** the environment as a text file, kept beside the script.
  **If asked:** delete the line `prefix:`, which names this laptop.

**48.** `` # What a `ModuleNotFoundError` on a Second Laptop **Means** `` ·
`<QuickCheck>` · NEW · 1 min
- Task: a script runs on one laptop and stops on another with
  `ModuleNotFoundError: No module named 'uproot'`. Answer on a click: the
  environment on the second laptop lacks the package; install it there, or
  rebuild the environment from the project's `environment.yml`.

**49.** `# A CMS Open Data Record Names Its **Software**` · default, corner tag
"CERN", one table · NEW · 2 min

  | | Record 6004 | Record 30522 |
  |--|--|--|
  | Data | CMS, 2012: 29 308 627 events, 2 279 files | CMS, 2016: 45 235 604 events, 29 files |
  | Made with | release `CMSSW_5_3_7_patch5` | release `CMSSW_10_6_26` |
  | Read with | release `CMSSW_5_3_32`, in a container image | "common ROOT and Python tools", such as uproot |

- `2 279` carries the thin space: its column mixes it with an
  eight-digit count (style guide section 5); the years stay closed.
- All cells from the two records' pages, read today **(c)**; "such as
  uproot" *verify* against the record's getting-started page.
- Address in `note-text`: `opendata.cern.ch/record/6004` ·
  `opendata.cern.ch/record/30522`.
- Note: **Say:** CMSSW is the software of the CMS experiment; a release is
  one numbered version of all of it. The record of 2012 names the release
  that reads it, as `environment.yml` names our Python. The record of 2016
  is in a format the package of slide 43 reads.

**50.** `` # The Rise and the Mean of `sdev`, Rebuilt from a Folder of Text **Files** `` · default, Answer slide · NEW · 2 min
- Left, two rows: the rise, 8.64 and 26.34 ppm per decade, that is 0.86 and
  2.63 ppm per year, 3.05 times; the mean of `sdev`, the sheet's −1.99
  beside the script's 0.51 from 628 rows. Right: one terminal card,

```text
$ ls
co2.py  co2_mm_mlo.csv  environment.yml  rise.py  sdev_mean.py
$ python rise.py
824 8.64 26.34
$ python sdev_mean.py
628 0.51
```

- Note: **Say:** the answer to the opening question. A sheet can work out
  the rise too. What the folder adds is written down: `co2.py` says which
  lines are read (the `#` lines and the header are skipped), `sdev_mean.py`
  has the rule for the mark, `environment.yml` the Python they ran on; one
  command rebuilds each number. Then the line of 1.3 (no week named).
- Lecture page, "For the lecturer": the two commands may be typed live from
  a folder made by the seminar's steps; the recorded card stays on the
  slide.

**51.** `# **Recap**` · default, one table · 1.5 min (section 5.1)

### 2.1 The exit folder, in full (run today, Python 3.14.4)

`co2.py` (the line numbers are those of the traceback on slide 41):

```py
# co2.py: read NOAA's monthly CO2 file

def read_rows(path):
    rows = []
    for line in open(path):
        if line.startswith("#"):
            continue
        if line.startswith("year"):
            continue
        parts = line.split(",")
        rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
    return rows


def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count
```

`rise.py`: the six lines of slide 39; prints `824 8.64 26.34` **(c)**.

`sdev_mean.py`; prints `628 0.51` **(c)**; with the two lines of the `if`
taken out, `824 -1.99` **(c)**:

```py
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
total = 0.0
count = 0
for row in rows:
    if row[2] < 0:
        continue
    total = total + row[2]
    count = count + 1
print(count, round(total / count, 2))
```

`environment.yml`: the five lines of slide 47. `co2_mm_mlo.csv`: the file
of 1.1.

## 3. Demos

Five demo slides (6, 21, 24, 41, 46), one with the room (19), one `class:
live` (45), no clip. Timed on the shared convention: a demo slide 3 min
plus 1 per predicted press beyond three (6: four presses, 4 min; 21, 24,
41: three, 3 min; 46: two, 3 min); the room 5 min, stated. All components on the kit of design 6.4 (`DemoFrame`,
`DemoButtons` with `reset` last, `DemoReadout`, `useDemoSync`, `fmt.js`);
data from `public/data/p04_co2.json` by a `src` prop; no data constant in a
component; each header lists the numbers checked against the slides.

### 3.1 With the room: three students run the loop (slide 19)

- Roles: the reader (holds five cards, reads the next), `total` (adds and
  says the new total), `count` (counts the values added). Decision 2.
- Values: 0.31, 0.37, 0.24, 0.31, 0.47 (`sdev`, May to September 1974).
- Expected: totals 0.31, 0.68, 0.92, 1.23, 1.70; count 5; the mean, 0.34
  ppm, is written on the next slide.
- Props: five cards, two sheets labelled `total` and `count`, a marker.

### 3.2 NEW `AverageWithMark` (slide 6), priority 1

- Draws: a spreadsheet grid, rows 232 to 243, columns A `year`, B `month`,
  G `sdev`; a formula bar; a result cell.
- Controls: buttons AVERAGE, AVERAGEIF, script, reset; a switch with two
  positions, "12 cells" and "whole column". Turning it to "whole column"
  shows the three results of the whole column at once, so the slide takes
  four presses.
- Shows per button: for the two formulas the formula text
  (`=AVERAGE(G232:G243)`, `=AVERAGEIF(G232:G243;">0")`); for "script" the
  words "a script: cells below 0 skipped" and no code; the cells used, lit;
  a mark that entered the result in `--warn`.
- Printed numbers: 12 cells, −3.11; 8 cells, 0.33; script `8 0.33`. Whole
  column: `G42:G865`, −1.99 from 824 cells with 196 marks; 0.51 from 628;
  script `628 0.51`.
- Instruction line: "Press each button: which cells does it use?"

### 3.3 NEW `TraceLoop` (slides 21 and 24), priority 1

- Draws: the code with a pointer on the current line; the list as a row of
  cells with a marker on the current item; a table that gains one row a
  turn: position (from 0), `value`, `total`, `count`.
- Props: `values` (a key of the JSON), `unit`, `withIf` (shows the switch).
  The code it draws names the counter `count` (decision 4).
- Controls: step, run, reset; the switch "with the `if`" adds the two lines
  and replays.
- Printed numbers, slide 21 (the twelve means of 1959): the totals of 1.1,
  count 12, mean 315.98. Slide 24 (the 12 `sdev` cells of 1974): without
  the `if`, totals −9.99, −19.98, −29.97, −39.96, −39.65, −39.28, −39.04,
  −38.73, −38.26, −38.04, −37.61, −37.32, `12 -3.11`; with it, 0.31, 0.68,
  0.92, 1.23, 1.70, 1.92, 2.35, 2.64, `8 0.33`. A skipped turn shows the
  pointer jump from `continue` to the `for` line and adds no row.
- Totals are shown as `round(total, 2)`; the header says so (the raw floats
  are 632.0699999999999 and 0.6799999999999999 **(c)**).
- Instruction line: "Step: say the next total before it appears."

### 3.4 NEW `TracebackSteps` (slides 41 and 46), priority 2

- Draws: the recorded traceback on the right; on the left the file the
  clicked frame names, with the frame's line lit.
- Prop: `case` (1 or 2), one case a slide. Controls: click a frame or the
  last line; reset.
- Case 1, slide 41 (recorded today on Python 3.14.4 from the files of 2.1
  with the header test taken out of `co2.py`; record again *at build*,
  paths cut to `…/`):

```text
Traceback (most recent call last):
  File "…/rise.py", line 3, in <module>
    rows = co2.read_rows("co2_mm_mlo.csv")
  File "…/co2.py", line 9, in read_rows
    rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
                 ~~~^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'year'
```

- Case 2, slide 46: the machine's script, as recorded: `File
  "…/machine_rise.py", line 2`, `import numpy as np`,
  `ModuleNotFoundError: No module named 'numpy'`.
- Printed: a label per click: "what", "where", "called from".
- Static stand-in until it is built: the two tracebacks as `<pre>` blocks
  with `v-click` highlights.

### 3.5 Live: the activation (slide 45)

- Three commands typed by the lecturer: `type python`, `conda activate
  analysis`, `type python`. What the room must see: the prompt going from
  `(base)` to `(analysis)` and the path of `python` changing.
- Needs: the environment `analysis` on the lecturer's laptop (lecture page,
  "For the lecturer"). Fallback: the recorded output on the slide, on a
  click.

### 3.6 Existing `SmoothingWindow` (For the Curious), changed

Today it draws daily means of two years with a centred window of 1 to 61
days, °C ticks and month ticks (`data/l07_daily.json`). Needed, by props, so
the L07 use stays as it is:

- `src="data/p04_co2.json"`, `unit="ppm"`, `step="month"`,
  `mode="trailing"` (each point is the mean of that month and the
  `window − 1` before it), windows 1 to 24 with stops at 1, 6, 12, 24;
  `:window="1"` at the start.
- Axes: years (a tick every 10 years), ppm (a tick every 20).
- Two buttons, "whole record" and "2016–2026" (the cycle is 5 ppm on a
  rise of 115).
- Readout: the window in months; the lowest and highest point of the thick
  line (12 months: 315.37 and 428.87 ppm); "falls in k of m months" (306 of
  823; 368 of 818 at 6; 8 of 812 at 12; 1 of 800 at 24).
- The kit's chrome and `useDemoSync`.
- Instruction line: "Slide to 12 months."

### 3.7 Static figures and diagrams (vector, `fig-fill`)

`viz_python_co2_record` (slide 4), `viz_python_co2_rate` (31),
`viz_python_months_grid` (29, two states: rows of twelve; the same squares
coloured by calendar year); diagram variant: `viz_python_command_starts`
(11), `viz_python_import_places` (42), `viz_python_environments` (44). One
family module, `figures/src/python.py`, with the prefix `viz_python_`
(shared manifest brief: `viz_<family>_`, never `viz_p04_`); it reads
`public/data/p04_co2.json`, which `figures/src/p04_data.py` writes.

## 4. The machine check and the CERN link

### 4.1 The machine check (slides 35 and 36, `part="check"`; slide 46)

- **Prompt as a student writes it:** "Python for the rise of CO2 per
  decade", with `co2_mm_mlo.csv` attached (38 821 bytes).
- **The same as a specification:** "Write a Python script that uses only the
  standard library, for the file co2_mm_mlo.csv. Lines that start with # are
  comments; the next line is the header year,month,decimal
  date,average,deseasonalized,ndays,sdev,unc. Use the column average (ppm).
  Negative values in ndays, sdev and unc mean unknown. Compute the mean of
  each calendar year that has 12 months, then the rise from 1959 to 1969 and
  from 2015 to 2025. Print the number of data rows read and the four yearly
  means."
- **Run on:** each free chat tool the room is likely to use, five times for
  the first prompt, with the date, the tier and whether the tool ran code.
  The slide shows that run.
- **Expected, to confirm, never shown as a transcript:**
  1. An import that `analysis` lacks: runs in the tool's own sandbox, stops
     in `analysis` with `ModuleNotFoundError` (slide 46). Recorded: `import
     numpy as np`, line 2.
  2. `pd.read_csv(path)` without `comment="#"`: `ParserError: Error
     tokenizing data. C error: Expected 1 fields in line 8, saw 2`
     (reproduced today, pandas 3.1.1).
  3. Decades formed as `year // 10 * 10`: the 1950s hold 22 months and the
     2020s 82; the "rises" come out as 4.64 ppm (1950s to 1960s) and
     21.04 ppm (2010s to 2020s) against 8.64 and 26.34 (reproduced today).
     The same family of error as slide 29's rows of twelve.
  4. One straight line through all months: about 16 ppm per decade (first
     to last row: 16.18), one number for a rate that tripled.
  5. Marks read as data only if the script uses `sdev`, `unc` or `ndays`
     (the mean of `sdev` is then −1.99).
- **The check:** run it in the environment and read the traceback; rows
  read, 824; the first and the last full year by hand, 3791.78 ÷ 12 = 315.98
  and 5128.19 ÷ 12 = 427.35.
- If the tool answers correctly, the slide shows that and the same three
  numbers confirming it.
- **Lecture page:** both prompts, the code and the full answers in "Lecture
  notes", keyed to slides 35–36; the remark that the specification form
  exists goes into the "For the lecturer" block. No slide and no `**Say:**`
  line sends the room to the page.

### 4.2 The CERN link (slides 43 and 49)

- Slide 43's package is uproot: a Python package of the Scikit-HEP project
  that reads and writes ROOT files without ROOT installed. Addresses, each
  200 on 17 Dec 2026: `https://uproot.readthedocs.io/`,
  `https://scikit-hep.org/`, `https://github.com/scikit-hep/uproot5`,
  `https://anaconda.org/conda-forge/uproot`, `https://root.cern/`.
- *At build:* what `conda install uproot --dry-run` adds to a Python-only
  environment (names, number of packages, download size).
- Slide 49's two records, read today through
  `https://opendata.cern.ch/api/records/<id>` (both 200; the record pages
  200) **(c)**:

  | | Record 6004 | Record 30522 |
  |--|--|--|
  | Title | `/DoubleMuParked/Run2012B-22Jan2013-v1/AOD` | `/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD` |
  | DOI | `10.7483/OPENDATA.CMS.YLIC.86ZZ` | `10.7483/OPENDATA.CMS.ZQS3.LGLP` |
  | Data, published | 2012, 8 TeV; 2017 | 2016, 13 TeV; 2024 |
  | Events, files, bytes | 29 308 627; 2 279; 8 650 555 403 090 | 45 235 604; 29; 42 213 844 893 |
  | Licence | CC0-1.0 | CC0-1.0 |
  | Processed with | release `CMSSW_5_3_7_patch5`, global tag `FT_R_53_V18::All` | release `CMSSW_10_6_26`, global tag `106X_dataRun2_v35` |
  | For analysis | release `CMSSW_5_3_32`, global tag `FT53_V21A_AN6`, container image `cmssw_5_3_32-slc6_amd64_gcc472` | "their analysis does not require the use of CMSSW or CMS open data environments. They can be analysed with common ROOT and Python tools." |

- The practice is sourced by these two records; the sentence "an analysis
  at CERN records the software release it ran on" is not on the slide.
- *Verify at build:* that uproot is named in CMS's getting-started page for
  NanoAOD, or keep the slide's cell as the record's own words only.

## 5. Recap, For the Curious, Check Yourself, glossary

### 5.1 Recap (slide 51)

| Part | You can now |
|--|--|
| Script | say what `AVERAGE` does with a mark, and what a script records that a sheet does not |
| Steps | read a loop value by value; keep a running total and a count; skip a mark with `if`; read a file line by line; work out a rate |
| Environments | say where `import` looks; make an environment and write it down; read a traceback from the last line up |

### 5.2 For the Curious (0 min)

1. `# A Mean over 12 Months Removes the Yearly **Cycle**` (`class: demo`,
   `SmoothingWindow`, section 3.6; the main-path slide 28 of the first
   draft). Caption: "Each point: the mean of that month and the months
   before it." Numbers: at 1 month the line falls in 306 of 823 months; at
   12 in 8; the 12-month line runs from 315.37 to 428.87 ppm; the cycle is
   4.96 ppm in 1959 and 6.14 ppm in 2025. Note: **Do:** "2016–2026", slide
   from 1 to 12: the zigzag goes; "whole record": the rise stays. (~3 min
   if promoted.)
2. `# Three Kinds of **Error**` (parked, same title): will not start
   (`SyntaxError`, a missing `:`); stops with a traceback (`ValueError` on
   `'year'`); runs and is wrong (−1.99, no message). First to promote if the
   deck must grow.
3. `` # A `float` Is **Rounded** `` (L05, same title): the running total
   632.0699999999999, the two last digits of the mean of 1959 (`sum`
   against the loop), and `round(total, 2)`.
4. `# The Rise in Six **Decades**`: 8.64, 12.21, 16.37, 15.33, 19.10, 24.01 ppm
   for 1959–1969 to 2009–2019 **(c)**, as bars.
5. `# NOAA's Own Line Without the **Cycle**`: the column `deseasonalized` beside
   the 12-month mean.
6. `# PyPI and conda-forge: Where Packages Come **From**` and
   `# Reading a Version **Number**` (L05), counts *at build*.

Cut and not reused: the type catalogue, `dict` and the four containers
(P6), the catalogue of methods (three methods stay on the main path,
`split`, `startswith` and `append`, each named as a method where it first
appears: slides 14, 26, 28), the figure and JSON slides, classes, `brew`
and `winget` (seminar set-up).

### 5.3 Check Yourself (`<MCQ>`, `code` spans only, each question ≤ 3 lines)

1. A column of 824 cells holds 196 marks `-9.99`. `AVERAGE` divides the
   total by: **824** · 628 · 196 · 12.
2. `"315.71" + "1"` gives: **the text `315.711`** · 316.71 · 315.72 · a
   `TypeError`.
3. A loop over `[-9.99, 0.31, 0.37]` with `if value < 0: continue` before
   the two updates ends with: **`count` = 2, `total` = 0.68** · `count` = 3,
   `total` = −9.31 · `count` = 2, `total` = −9.31 · `count` = 3,
   `total` = 0.68.
4. 401.01 ppm in 2015 and 427.35 ppm in 2025 give a rate of: **2.63 ppm per
   year** · 26.34 ppm per year · 0.38 ppm per year · 42.7 ppm per year.
5. In a traceback, the kind of error is named on: **the last line** · the
   first line · the line with the file name · every line.
6. After `conda activate analysis`, `type python` shows another path
   because: **the environment's folder is now first on `PATH`** · Python
   was copied · the script changed · `base` was deleted.

Questions 1 and 6 ask what no quick check asks (the divisor; the cause of
the changed path). Answers go on the workbook's lecture page.

### 5.4 Glossary (`lectures/content/glossary/04.md`, meanings from `terms.json`)

First defined here, with "First on":

| Term | First on |
|--|--|
| value, name | A Name for a Value: `=` |
| list | A `list`: Values in Order |
| method | A Number Read from a File Is Text |
| type | Text Is Not a Number: `float()` |
| loop | `for`: Once for Each Item |
| running total | The Loop, Turn by Turn |
| condition | A Condition Is True or False: `if` |
| traceback | Skip the Lines That Start with `#` |
| function | Write a Step Once: `def` |
| rate | A Rate: Difference ÷ Time |
| module | A Module: a File of Functions, `co2.py` |
| package | A Package: Files, a Version and What It Needs |
| conda (a package manager) | A Package: Files, a Version and What It Needs |
| package channel | A Package: Files, a Version and What It Needs |
| environment | An Environment: One Python and Its Packages |
| `environment.yml` | Write the Environment Down: `environment.yml` |

16 rows (the design's list for P4 plus method, conda and package channel;
to add to `terms.json` in the shared brief). The term is written "package
channel" because "channel" alone is P7's term for a visual channel (design,
section 8): one word, one meaning.

Defined again here in the list's words: mark (slide 3), mean (20), script
(11), text and floating-point number (14, 15), byte (14), remainder (29,
in P3's sentence), `PATH` (45). The glossary's "First on" column holds the
titles without the bold, as `gen-glossary.mjs` matches them.

## 6. The seminar (135 min)

Page: the 2027 seminar page of week 4 (file name from the shared manifest
brief), started from the 2026 `seminar_05.md`; shape of
`docs/seminar-page-recipe.md`; `<!-- ~135 min -->` (30 + 45 + 50 + 10). The
room types in VS Code's terminal (zsh, Git Bash); nothing is handed out;
the week's library is Python's standard library (`csv`, `statistics`). Goal
line: "By how much did the Arctic's December sea ice change per decade?"

### Part 1 · Set up (30 min; longer than later weeks: the first install)

1. **Miniforge** from `conda-forge.org/download` (200 today): the installer,
   `conda init zsh` or `conda init bash`, a new terminal, `(base)` in the
   prompt. From the 2026 Seminar 4 sections 1–2 and the Setup page.
2. **A folder and the environment:** `mkdir ~/co2-s04`, then the fixed
   Part 1 block of `docs/seminar-page-recipe.md`, copied as it stands: the
   one form tested on Windows and macOS (P7's single replacing line or the
   two-branch form; on this first seminar with conda the environment does
   not exist yet), always with `python=3.14`, and the week's library
   (here none: the standard library comes with Python);
   `conda activate analysis`; at the end of Part 1
   `conda env export --from-history > environment.yml`. Then `type python`,
   `python --version`. **Check:** `(analysis)` in the prompt and a path
   that ends in `envs/analysis/bin/python` (Git Bash:
   `envs/analysis/python`).
3. **Three lines at the `>>>` prompt:** the five values of the lecture's
   room demo typed as a list; `round(sum(cells) / len(cells), 2)`; expected
   0.34 (unrounded, Python prints 0.33999999999999997 **(c)**).

### Part 2 · Showcase (45 min), run by the lecturer from the page

Outputs below are of the file as fetched on 17 Dec 2026; the page says the
room's counts grow by one row a month.

| # | Shows | Code outline | Real output |
|--|--|--|--|
| 4 | A file fetched and counted | `curl -O` of the NOAA address; `count_lines.py`: a loop with three counters (all lines, `#` lines, rows) | `865 40 824` **(c)** |
| 5 | The mean of a column with a mark, by column name | `sdev_mean.py`, the lecture's script written with the week's library: the non-`#` lines into a list, `csv.DictReader`, `float(row["sdev"])`, the loop with and without `if value < 0` | `824 -1.99` and `628 0.51` **(c)** |
| 6 | A module used by two scripts | `co2.py` (`read_rows`, `yearly_mean`, section 2.1); `rise.py` as slide 39; `cycle.py`: highest minus lowest month of a year, with `max`, `min` | `824 8.64 26.34`; `1959 4.96`, `2025 6.14` **(c)** |
| 7 | The machine's script, run here | the lecture's prompt asked live, the answer saved as `machine_rise.py`, run in `analysis`; then the prompt as a specification | *at build*; expected a traceback read from its last line |
| 8 | The environment written down and rebuilt | `conda env export --from-history > environment.yml`; delete `prefix:`; `conda env create -n analysis-copy -f environment.yml`; run `rise.py` there; `conda env remove -n analysis-copy` | the same `824 8.64 26.34`; the file of slide 47 |

Each example ends with **Notice:** and **Ask the room:** with a folded
answer. For 7: "Which of the two scripts do you trust, and what do you check
first?" (the rows read, then one year by hand).

**Library card:** `open`, `for line in`, `str.startswith`, `str.split`,
`float`, `int`, `list.append`, `len`, `sum`, `max`, `min`, `round`, `def`
and `return`, `import`, `csv.DictReader` (and its `skipinitialspace=True`,
`fieldnames`), `statistics.mean`; in the shell: `conda create -n`,
`conda activate`, `conda list`, `conda env export --from-history`,
`conda env create -f`, `type python`.

### Part 3 · The problem, in pairs, LLMs expected (50 min)

- **File:** NSIDC Sea Ice Index, December, northern hemisphere:
  `https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv`
  (200 today; 2352 bytes; *verify* version, citation and terms of use).
  Header `year, mo,source_dataset, region, extent,   area`, with spaces; 48
  rows, 1978 to 2025; extent and area in million km²; the row of 1987 holds
  `-9999` in both **(c)**.
- **Question:** by how much did the December sea-ice extent of the Arctic
  change per decade?
- **Predict:** the sign and a size, with one reason, before any code.
- **Solve:** a script and a function in a module, in `analysis`; any tools.
- **Check the machine's work:** (1) rows read and rows used: 48 and 47;
  (2) the first ten Decembers by hand: 13.35 million km² from 9 values, not
  −987.89 from 10 **(c)**; (3) the unit and the sign; (4) two single years
  against two ten-year means: 1979 to 1989 gives +0.05 and 2015 to 2025
  −0.82 million km² per decade **(c)**.
- **Hand in** (the recipe's fixed block): the script (with its module),
  `environment.yml`, one result line (the change per decade with its
  unit), and the check log of three lines, "the prediction, the check, its
  number", added to `AI_USE.md` (kept from Seminar 1 on).
- **One solution** (folded): the last ten Decembers, 2016–2025, average
  11.73; the difference is −1.61 million km² between two ten-year means
  38 years apart, −0.42 per decade **(c)**; recompute *at build* (a row for
  2026 arrives in January 2027). Its check log records the first run's
  message: with plain `csv.DictReader(f)` the keys are `'year'`, `' mo'`,
  `'source_dataset'`, `' region'`, `' extent'`, `'   area'`, and
  `row["extent"]` stops with `KeyError: 'extent'` **(c)**.
- **Hints** (folded, one each):
  1. The header has spaces after its commas: print `reader.fieldnames`
     first, or open the file with
     `csv.DictReader(f, skipinitialspace=True)`; the keys are then `year`,
     `mo`, `source_dataset`, `region`, `extent`, `area` **(c)**.
  2. `float("  13.67")` works as it is.
  3. Count the rows before the mean.
  4. Print the smallest value read.
- **Fallback file:** NOAA's global monthly CH₄,
  `https://gml.noaa.gov/webdata/ccgg/trends/ch4/ch4_mm_gl.csv`: 45 `#`
  lines, a blank line after the header, 518 months from July 1983, `-9.99`
  in the two uncertainty columns of the last 7 months **(c)**.
- **With project data:** the same question on the student's own file.

### Part 4 · Show and discuss (10 min)

Two or three pairs show their number. Questions with folded answers: who
had about −988, and which line let the mark in; who met `KeyError:
'extent'`, and what `fieldnames` showed; why two single Decembers and two
ten-year means give different rates; what the machine's script imported,
and whether it ran in `analysis`.

### Optional · Your project (15 min, outside the 135)

In the project's folder: `environment.yml` (the same export line),
`AI_USE.md` with this week's check log, and a first script that prints
the rows read from the project's data file and the number of marks it
found. Nothing in the seminar depends on it.

## 7. Timing, skip list, gates, facts to verify

### 7.1 Timing by the notes

Shared timing convention (shared brief): a demo slide 3 min plus 1 per
predicted press beyond three; a `FormulaSteps` slide 2 to 3 min; the room
5 to 8 min, stated; clips counted (none here). Aim 110 to 118 min.

| Block | Slides | Minutes | Ends at |
|--|--|--|--|
| Front | 1–4 | 8 | 8 |
| Part 1 · Script | 5–9 | 10.5 | 18.5 |
| Part 2 · Steps | 10–34 | 55.5 | 74 |
| Machine check | 35–36 | 7 | 81 |
| Part 3 · Environments | 37–51 | 30 | 111 |

Minutes per slide. Front: 1, 1, 3, 3. Part 1: 0.5, 4, 2.5, 2.5, 1.
Part 2 (10–34): 0.5, 1.5, 2, 2.5, 2.5, 2.5, 1, 1.5, 2.5, 5, 2, 3, 2.5, 2.5,
3, 3, 3, 1, 2, 2, 3, 1.5, 2, 2.5, 1. Machine check: 4, 3. Part 3
(37–51): 0.5, 2.5, 2.5, 1.5, 3, 1.5, 2, 2, 3, 3, 2, 1, 2, 2, 1.5.

Changed from the first timing (107.5): demo slides 6 (+0.5), 21 (−0.5),
24 (−0.5), 41 (+0.5), 46 (+1.5); `FormulaSteps` slides 20 (+1), 22
(+0.5), 29 (+0.5). 111 min on 51 slides: inside the aim of 110 to 118 and
inside the band 92–127 of the split 105 and 135. Five quick checks (9, 16,
27, 34, 48), five demo slides, one with the room, one live, two recall
slides (11, 14), one recall slide for the remainder (29) and four recall
lines (7, 14, 29, 45). The machine's answer (slide 35) runs from minute 74
to 78, inside the window of 50–80; the checks (36) end at minute 81, 30 min
before the end. The last new idea, `environment.yml` (slide 47), ends at
minute 104.5; a quick check, the CERN link, the answer and the recap follow
in 6.5 min. If the deck must grow: promote "Three Kinds of Error" (2 min),
113.

**Skip list** (lecture page, in this order): slide 8 (2.5 min); slide 29
(2 min; the remainder is a recall); the demo to leave out first, slide 41
(3 min; the room has met a traceback on slide 26).

**Business School:** the front, Part 1 and slides 10–24 stand alone as "a
spreadsheet, a script, and reading code value by value" (53 min); slides
42–48 stand alone after slide 11 as "packages and environments" (14.5
min).
The two recall lines on bits and bytes (7, 14) let this block start a
course.

### 7.2 Gates

`pnpm qa --only 04-python-and-environments` (overflow, fidelity, style
checker failing, its rules for ÷ and the stacked fraction, %, the thin
space and the bold keyword of each title included), `pnpm timing:check`, `node scripts/check-demos.mjs`,
`node scripts/slide-words.mjs 04-python-and-environments --max 25`,
`pnpm qa:runners --only 04-python-and-environments`, `mkdocs build
--strict` without `-q`, contact sheets read in batches; magic-move slides
looked at on every click, and every magic-move step run once as a program;
heavy renders under `flock /tmp/slidev-stage-shots.lock`.

Slides to watch for the 25-word limit, because they carry two short lines:
14 (the method caption; the byte recall sits in table labels), 23 (two
captions, 24 words; the header's words sit in a fence), 7 and 8 (tables
only).

House rules restated: no library call on a slide (one line of the machine's
code excepted); no question-first slide; no slogan; no other lecture named
in visible text; U+2212; every figure vector; zsh and Git Bash in one card,
`python` not `python3`; the deck never sends the room to a file or to the
workbook.

### 7.3 Facts to verify or record at build

1. The NOAA file on the day of the build: rows, last month, the yearly mean
   of 2025 (recent months are revised), every number of 1.1 reprinted by
   `p04_data.py`, the line number of January 1974, the last row's `sdev`.
2. NOAA's citation text and terms on `gml.noaa.gov/ccgg/trends/`.
3. What a real spreadsheet shows on opening the CSV (LibreOffice Calc and
   Excel, English and Lithuanian settings): the `#` lines, the decimal
   point, `=AVERAGE(G42:G865)` = −1.99, the `AVERAGE` of the twelve `ndays`
   cells of 1974 = 15.4, `;` or `,` between arguments.
4. Public Health England, October 2020: 15 841 cases, 25 September to
   2 October, the `.xls` row limit; the source and its date. The 20 bits of
   the `.xlsx` row number (1 048 576 = 2²⁰).
5. Gene names (704 of 3597 papers, 2016, Ziemann and others; 27 genes
   renamed, 2020) and Reinhart–Rogoff (rows 30–44 against 30–49; 2.2%
   against −0.1%; found in 2013 by Herndon, Ash and Pollin).
6. The quote's wording, authors and year.
7. Versions at build: Miniforge, conda, Python; the real output of
   `conda create`, `type python` before and after activation (macOS and Git
   Bash), `conda env export --from-history`.
8. What a new `python=3.14` environment holds: `conda list` (count; whether
   pip is in it) and `python -m pip list`, for the third shelf of slide 42.
9. uproot on conda-forge: version, the packages it needs, the number and
   download size `conda install uproot --dry-run` adds to a Python-only
   environment; the five addresses on the day.
10. The machine-check runs: tools, dates, tiers, whether code ran, the five
    answers; which of the five expected failures appear; whether any run
    imports a package (slide 46, or its fallback `import uproot`).
11. Both tracebacks recorded on the course's Python (the caret line differs
    by version).
12. Every magic-move step and every runner comment against a real run and
    `pnpm qa:runners` (the browser's Python may differ from 3.14 in a last
    digit; the slides print rounded values).
13. CMS Open Data records 6004 and 30522 on the day (titles, counts,
    releases, the quoted sentence); whether CMS's NanoAOD getting-started
    page names uproot.
14. The sea-ice file: address and version (`v4.0`), citation and terms, the
    rows on the day, the `-9999` of 1987, the numbers of Part 3, the
    header's spaces and the `KeyError`.
15. The seminar run once on Windows with Git Bash (Miniforge installer,
    `conda init bash`, the recipe's Part 1 block on a laptop without
    `analysis`, the Python prompt in VS Code's terminal).
16. The 2027 paths of the source file and the seminar page (shared manifest
    brief), the family module `figures/src/python.py` (`viz_python_`), and
    the three new entries of `terms.json` (method, conda, package channel).
17. The live slide 45 rehearsed on the lecturer's laptop: `analysis` exists,
    the terminal starts in `(base)`.

## 8. Critic notes

All 26 issues of the review were taken. Where the fix differs from the one
proposed, or part of an issue was kept as it was:

- **1 (two programs).** Fix (a), with one piece of (b): `read_rows` keeps
  `sdev` as a third item, and `sdev_mean.py` is a second script on the same
  module (slide 40, section 2.1, run today). `read_rows` does not skip the
  marks: dropping 196 rows there would leave 628 rows for the yearly means
  and change `824 8.64 26.34`. The Answer note says the lines read are
  chosen in `co2.py`, which `rise.py` imports; it does not say `rise.py`
  itself skips them.
- **5 (slide 15).** The fix is taken (three steps, each a complete
  program). The premise that `pnpm qa:runners` would flag the slide holds
  only for a runner block; the 2026 slide is a static magic-move, which
  does not run. Section 2 now says which form each code slide has.
- **8 (`count = count + 1`).** Placed after quick check 16 and directly
  before `for` (slide 17), so the update is one slide away from the loop
  that uses it.
- **10 (slide count).** The main path stays at 51 slides, then below the
  design's 60–70, now inside its revised 50–62 (decision 10). The machine
  check ran 72.5–79.5, not the 71–78 of the review; after the re-timing of
  section 9 it runs 74–81, with the answer inside 50–80. Part 2 went from
  56 to 54.5 min: slide 28 of the first draft out (−3), slide 17 in
  (+1.5), the five-value expression in (+1), the twelve-value slide
  shorter (−1). Part 3 went from 25.5 to 28 min: slide 40 (+1.5), the live
  slide (+0.5), the traceback demo on two slides (+0.5). The re-timing of
  section 9 makes them 55.5 and 30 (section 7.1).
- **11 (live).** Slide 45 is live. The second traceback case follows the
  activation (46), not the environment slide: the run needs `(analysis)`
  active. A live `python rise.py` is left to the lecturer (lecture page):
  it needs a prepared folder, and `**Do:**` may not lean on a file beside
  the deck; the recorded card stays.
- **12 (conda, channel).** The caption is split over two slides: "installs
  packages from a channel" on 43, "a new environment" on 44, since an
  environment is defined on 44. The glossary term is "package channel",
  because P7 owns "channel".
- **13 (pip).** "pip only, until a package is installed" is taken, with the
  real list recorded at build: whether conda adds pip to a new environment
  depends on conda's own setting, which this session could not run.
- **16 (MCQ 6).** Replaced by a question on activation and `PATH`, not
  reworded: any wording about `ModuleNotFoundError` on a second laptop
  repeats quick check 48.
- **18 (forward references).** The two notes are cut. The Answer slide's
  link in words stays, since design 3.1 (item 4) puts one in the Answer
  slide's note; fix 9 of section 9 rewords it to name the notion and no
  week: "Each of these files can also keep a history of its changes."
- **19 (CERN).** Two records, not one: record 6004 names a release and a
  container image; record 30522 says its files need no CMSSW, which is the
  case uproot serves. NumPy stays only as the import the machine's script
  stops on (slide 46).
- **24 (seminar minutes).** Part 3 gets the 5 min (50); the split stays
  105/135.

## 9. Cross-course coherence fixes (17 Dec 2026)

What each of the eleven fixes changed in this brief; what lies with other
briefs is named, not done here.

1. **Division.** Section 1.4 states the rule (stacked fraction in each
   `FormulaSteps` step that defines a quantity, ÷ in running arithmetic,
   "/" only in code and paths) and the shared `FormulaSteps` subset, which
   now has `\div`; "the component has no `\div`" is gone. Slide 33's two
   columns become stacked fractions. The fraction bar is received from P1
   (1.3, Receives), not laddered here.
2. **Percent and thousands.** `2.2%`, `−0.1%` (slide 8, 7.3 item 5);
   `2 279` in slide 49's column and in 4.2's table, the only column that
   mixes four- and eight-digit counts; four-digit numbers elsewhere stay
   closed. Section 2's preamble states both rules.
3. **The remainder.** Laddered in P3 (`terms.json` first there); slide 29
   becomes a recall slide with P3's sentence ("`%`: what is left after
   every whole 12 is taken out, the remainder"), `FormulaSteps`
   `824 = 68 \times 12 + 8`, and keeps the calendar-year click. The ladder
   table of 1.4 marks the row recalled. The checksum (`TextBytes`) and the
   `shasum` card do not touch this deck or its seminar.
4. **Data card.** The entry is `co2-mlo`, shared with P5: common rows
   marked in 1.1; this deck's licence row (the file header's words) is the
   one both decks show; per-deck `columns_used` and `row_verbatim` named.
5. **P5's script.** 1.3 (Hands on) lists the constructs P5's
   `mean_co2.py` uses, all built here, and states that this deck has no
   `+=`, slice or f-string; P5 adds `.replace` only.
6. **Hand-ons.** Nothing of (a)–(c) concerns P4. For (d), the seminar's
   hand-in is now one script (with its module) and `environment.yml`, so
   P12's line "every hand-in so far was one script and an environment
   file" holds for this week.
7. **Seminar blocks.** Part 1, step 2 copies the recipe's fixed block
   (`python=3.14`, the week's library, `conda activate analysis`,
   `conda env export --from-history > environment.yml`); showcase 8 and
   slide 47 use the same export line. Part 3's hand-in is the recipe's
   fixed block, with the check log in `AI_USE.md`; the optional project
   step adds `AI_USE.md`. Open: which Part 1 form the recipe takes, after
   the test on Windows and macOS (7.3 item 15).
8. **Lengths.** Re-timed on the shared convention (7.1): 107.5 → 111 min,
   51 slides (inside the revised 50–62). The machine check is two slides
   as design 6.1 row 10 now asks: `<MachineCheck>` (35) at minutes 74–78,
   `<MachineCheck part="check">` (36) ending at 81, 30 min before the end.
   The skip list and the Business School blocks carry the new minutes.
9. **Links in words.** "Uses" and "Used later in" name lectures by title,
   as links, with the notion in brackets; both `**Say:**` lines name the
   notion and no week.
10. **Frame.** Every slide title carries one bold keyword in P3's form
    (section 2 and For the Curious); the cover's `aims` uses two of the
    four keys; the data script is `figures/src/p04_data.py` →
    `public/data/p04_co2.json`; the six static figures move from
    `viz_co2_…`, `viz_months_grid`, `viz_command_starts_python`,
    `viz_import_places`, `viz_environments` to one family, `viz_python_…`
    in `figures/src/python.py`.
11. **Python on slides.** 1.4 states the style guide's rule and that this
    deck is one where code is the lecture's object; its code slides stay.
    Amending CLAUDE.md's Lectures paragraph is the style-guide commit's
    task, not this brief's.

Left to confirm in the shared briefs: that `\text{}`, `\ldots` and `\,`
belong to the `FormulaSteps` subset (slides 20, 22, 32, 33); that years
in a mixed table column stay closed (slide 49); that ÷ may stand in a
title (slides 20 and 32: a title is neither a `FormulaSteps` step nor
code).
