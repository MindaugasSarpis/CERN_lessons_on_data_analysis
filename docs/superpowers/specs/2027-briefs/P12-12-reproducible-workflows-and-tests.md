# Build brief · P12 · Reproducible Workflows and Tests

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief and the design disagree, the design holds, except
for the decisions listed first, which need the owner's word through Home.
Revised on 17 December 2026 after the critic's review (27 issues; what was
done with each is in section 12).

Marks on numbers: **(computed)** = computed on 17 Dec 2026 in plain Python
(3.14.4) from the three files downloaded that day from their public
addresses (checksums in 1.1); *verify* = from memory or a published page, to
be checked on the build day; *to compute* = printed by the week's data script
or recorded in a terminal when the deck is built. Number forms (style guide
5, enforced by `check-style.mjs` and `fmt.js`): a thin space from five
digits upward (12 890, 89 673), four-digit numbers closed (2121, 1865); no
space before % (95%, 2%); minus as U+2212. Division (style guide 5): a
stacked fraction in every `FormulaSteps` or `$$` step that defines a
quantity; ÷ in running arithmetic in captions, tables, quick checks and
notes; "/" on a slide only inside code and file paths.

Revised again on 17 December 2026 for the cross-course coherence fixes
(eleven findings over all fourteen briefs); what changed in this brief is
listed in section 13.

Revised on 22 December 2026 after the review of the whole course: the seed
slide, the ± of the difference of the two trends, its start years. What
changed, and how the slide numbers below map to the deck's, is in section 14;
where an earlier section disagrees with it, section 14 holds.

## 0. Step 0 and the decisions to confirm before the build

### Step 0 (blocking): commit the downloads of 17 Dec 2026

GISTEMP's table is replaced in place about the middle of each month, and
past values are revised with it. After the January 2027 update the copy of
17 Dec 2026 cannot be downloaded again, and the room's row on slide 6 (July
to December 2026 with `***`), the 147 rows of slide 11 and the 2026 rows of
1.1 would change in structure, not only in their digits. A download is the
one step a chain cannot repeat (slide 9 says so to the room).

- The three copies every number of this brief was computed from are on the
  workstation in `/tmp/p12data/` (`gistemp/GLB.Ts+dSST.csv`,
  `hadcrut/HadCRUT.5.2.0.0.global.monthly.csv`,
  `hadcrut/HadCRUT.5.2.0.0.global.annual.csv`). Their sha256 were checked
  again at this revision and equal 1.1. `/tmp` is not a store.
- **Before any other work on P12, and before 15 January 2027:** copy the
  three files to `figures/data/p12/`, check their sha256 against 1.1, and
  commit them with a README (addresses, download date, sha256, licences).
  This revision edits one file and could not do it.
- If the copies are gone: download again. HadCRUT5's two files are named by
  version and should still match (the annual file's checksum at its address
  matched on 17 Dec). If GISTEMP's checksum differs, try the Wayback Machine
  for the copy of 17 Dec 2026. If that fails, the deck is built on the new
  download: "the last unfinished year" and "its months" replace "2026" and
  "July–December" everywhere, the room's row is the newest unfinished year,
  and the data script reprints every number and count of 1.1.

### Decisions

**D1. Which files, which years.** The design says "about 145 years each" and
leaves the files open. Used below:

- GISTEMP v4, `GLB.Ts+dSST.csv` (the global land-ocean table): the column
  `J-D` (January–December mean) of each year.
- HadCRUT5 in its current version, **5.2.0.0** (released 18 Sep 2026, read on
  the Met Office page on 17 Dec), the **monthly** global series; the chain
  makes the yearly means itself and keeps a year only with 12 months.
- HadCRUT5's **annual** summary file is used for one thing only: the yearly
  95% limits of the band in `TwoTeams` (section 4). Its values are not
  used: it gives 2026 a value from nine months with no mark. Its values for
  1880–2025 equal the chain's own yearly means within 4 × 10⁻⁸ °C
  (computed), so the limits belong to the same numbers.
- Common complete years: **1880–2025, 146 years** (computed). Common
  baseline: **1961–1990** (HadCRUT5's own). Trend: **1970–2025, 56 years**
  (a straight line is a fair model there; over 1880–2025 it is not).
- The deck uses the copies of 17 Dec 2026 (step 0), named with their date
  and checksum on the slides.

**D2. Minutes per part, and what left the main path.** The baseline (the
week's one new piece of mathematics) is a step of the chain, so its ladder
and `TwoTeams` sit in part 1. The CERN slide closes part 3 ("after one
command"). Part 4 ends on a demo, the answer and the recap (design 6.1).
Two slides of the first version left the main path after the review: "A
Data Plan on One Page" (to the lecture page and For the Curious; the design
has it in part 4) and "Read a Version Number and a Range" (to the lecture
page; what a range allows is the caption of the new demo). Budget: 39.5, 29,
19, 20 min (design: 28, 24, 22, 22); total 114 min on 53 slides, by the
shared brief's timing convention (section 8).

**D3. `KnownAnswerTests` has the design's three planted mistakes.** The
first version added a fourth switch, "first and last year only", and
presented the second team as the check that catches it. That was wrong: the
chain computes both trends with one `trend.py`, so the method moves both
series (GISTEMP 0.2109, HadCRUT5 0.2114, computed), and the two then agree
more closely than before. The method is also not a mistake, only less
precise. It moves to For
the Curious with what does separate the two methods, the ±: ± 0.027 against
± 0.0087 °C per decade (computed).

**D4. Six terms added to the design's list for P12:** anomaly,
pseudonymised, and The Turing Way's four words for a repeated analysis:
reproducible, replicable, robust, generalisable. GISTEMP against HadCRUT5 is
**robust** (the same thermometers for the most part, another analysis), not
replicable. "Dependency" gets one meaning for both uses: what a step or a
package needs before it can run.

**D5. No test runner on a slide.** The tests are plain `assert` in
`scripts/test_trend.py`, seven of them, run as the last line of
`rebuild.sh`. pytest is named once in a note. (A lecture teaches the idea;
the 2026 slide "A Test Runner Runs Every Test" goes to For the Curious.)

**D6. One demo more than the design's list: `VersionOnDate`** (slide 38).
The first version's Environments part had 19.5 min of tables and recorded
terminals with no demo and no live moment. Now slide 41 (a fresh clone,
rebuilt) is `class: live` (the deck's second, of three allowed), and slide
38 is a slider over conda-forge's real release dates of `matplotlib-base`.
The deck has five demo slides (the design allows six).

**D7. The result files have the same bytes on every system.** Every
`open()` of the chain names `encoding="utf-8"`, and every write also
`newline="\n"`. Without them Python on Windows before 3.15 writes `±` and
`°` in the locale's encoding and ends every line with two bytes, so the
checksum of `trends.txt` would differ from macOS for two reasons. The line
is shown once, in For the Curious.

Smaller choices, no confirmation needed: differences are written as sizes
with the higher series named ("GISTEMP lies 0.083 °C higher"), so no sign
convention has to be remembered; a ± is written with two significant digits
and its value to the same decimal place (+0.2021 ± 0.0087), on every slide,
in every demo and in `trends.txt`; the SVG figure is left out of the
checksum comparison (its bytes may change per run, *verify*, For the
Curious).

## 1. Header

| | |
|--|--|
| Week, title | P12 · Reproducible Workflows and Tests |
| Slug | `12-reproducible-workflows-and-tests` |
| Source file | `lectures/content/slides/12_Reproducible_Workflows_and_Tests.md` (the 2026 `12_Code_That_Lasts.md` moves to the archive prefix first, design 11.1) |
| Manifest | `"style": 2027`, `"timing": "notes"`, block and `seminar` per the shared brief |
| Cover frontmatter | `layout: cover`, `title: "Reproducible Workflows and Tests"`, `aims: [reproducibility, automation]`, and a `python:` block whose `prelude` defines `years`, `gistemp`, `hadcrut5` (the 56 yearly values 1970–2025 on the baseline 1961–1990, pasted from the data script), `mean` and `trend` |
| Glossary | `lectures/content/glossary/12.md` (2027), terms of section 6 |
| Data script | `figures/src/p12_data.py` (shared manifest brief: `pNN_data.py` writing `public/data/pNN_*.json`), reading the three committed copies in `figures/data/p12/` (step 0); writes `public/data/p12_two_teams.json`, `p12_chain.json`, `p12_tests.json`, `p12_releases.json`; prints every number of sections 2–6 |
| Static figures | family `workflows` (`figures/src/workflows.py`, prefix `viz_workflows_` as its existing pendulum figures; `viz_p12_` is not used, shared manifest brief): `viz_workflows_baseline.svg`, `viz_workflows_two_teams_trend.svg`, `viz_workflows_tolerance.svg`, `viz_workflows_packages.svg`; the chain as a diagram-variant figure `viz_workflows_chain.svg` (design 6.5), also used with a highlight on the Answer slide |
| Lecture page | `lectures/workbook/docs/lectures/lecture_12.md` (new; the parked `lecture_12.md` is a source for the notes on tests and environments) |

### 1.1 The data: two analyses of the global temperature

The entry of `datasets.json` (two files, one card with two columns; a third
file for the yearly limits only).

| | GISTEMP v4 | HadCRUT5 (5.2.0.0) |
|--|--|--|
| What | global mean surface temperature anomaly, °C, per month and per year | the same quantity, per month, with a 95% interval |
| Who made it | NASA Goddard Institute for Space Studies | Met Office Hadley Centre and the Climatic Research Unit, University of East Anglia |
| Address | `https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv` | `https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv` |
| On the slide | `data.giss.nasa.gov/…/GLB.Ts+dSST.csv` | `metoffice.gov.uk/…/HadCRUT.5.2.0.0…monthly.csv` |
| Licence | a US government work, free to use with the citation (*verify* the wording on the GISTEMP page; the page did not answer on 17 Dec when the file was downloaded, and the host did not answer at all at this revision) | Open Government Licence v3 (read on the HadCRUT5 page on 17 Dec) |
| Cite as | GISTEMP Team, *GISS Surface Temperature Analysis (GISTEMP), version 4*, with the access date; Lenssen et al. (*verify* year and journal) | Morice et al. (2021), J. Geophys. Res. Atmos. (the citation on the page; *verify* DOI 10.1029/2019JD032361) |
| Reference period | 1951–1980 (its mean over those years: 0.0003 °C, computed) | 1961–1990 (stated on the page; its yearly mean over those years: 0.008 °C, computed) |
| Columns | 19: `Year`, 12 months, `J-D`, `D-N`, `DJF`, `MAM`, `JJA`, `SON`; values with two decimals, written `.87` and `-.19` | 4: `Time` (`1850-01`), `Anomaly (deg C)`, lower and upper confidence limit (2.5%, 97.5%) |
| Size (computed) | 149 lines: one title line (`Land-Ocean: Global Means`), the header, 147 rows 1880–2026; 12 890 bytes | 2122 lines: the header and 2121 months, January 1850 to September 2026; 89 673 bytes |
| How it marks what it does not know | `***` in 4 cells: `Dec` and `J-D` of 2026; `D-N` and `DJF` of 1880 (no December 1879) | no mark: 2026 has nine rows; its annual file gives 2026 a value, 1.13 °C, from those nine months |
| sha256, first 16 digits (computed) | `013cf13e48b738c7` | `0374543a368f896c` |
| One row verbatim | `2024,1.25,1.43,1.39,1.32,1.16,1.23,1.20,1.30,1.21,1.34,1.29,1.26,1.28,1.29,1.35,1.29,1.24,1.28` | `2024-12,1.1313747,1.0743006,1.1884487` |

The slide shows the short form of each address (host and file name); the
full addresses are on the lecture page and in `datasets.json`. The data-set
slide is checked for overflow at CI font heights: it is the slide with the
most text.

Full checksums of the copies of 17 Dec 2026:

- GISTEMP: `013cf13e48b738c7a15e702c780d85bcc35bb16903e3ad98e88c74850d739b6a`
- HadCRUT5 monthly: `0374543a368f896c2d9da3ef03630aba1f3b7126fbe6d98f164128456e4ab922`
- HadCRUT5 annual (same folder, `…summary_series.global.annual.csv`; 178
  lines: the header and 177 years 1850–2026; 7047 bytes; used for the
  yearly limits only):
  `ef11ff5df760d5b80a80704379c055e0870e3a4d65aa1b840417ad514ead597c`

All three files are ASCII with one-byte line ends (computed). Git on
Windows may rewrite such line ends on checkout, which would change the
checksums of `data/raw/` in a clone: the folder carries a `.gitattributes`
with `data/raw/*.csv -text` (*verify* on a Windows laptop).

Both addresses serve a file that grows each month (HadCRUT.5.0.2.0 ends in
February 2025, 5.1.0.0 in July 2026, 5.2.0.0 in September 2026, GISTEMP in
November 2026; all computed on 17 Dec). The version in an address names the
method, not the month of the data.

**Numbers the slides and demos show (all computed unless marked).**

| Quantity | Value |
|--|--|
| GISTEMP years with `J-D` | 146 (1880–2025); 2026 dropped (`***`) |
| HadCRUT5 years with 12 months | 176 (1850–2025); 2026 dropped (9 months) |
| Years in both | 146 (1880–2025) |
| GISTEMP, sum and mean over 1961–1990 | 2.99 °C over 30 years; 0.0997 °C |
| HadCRUT5, mean over 1961–1990 | 0.0080 °C |
| 2024, own baselines | GISTEMP 1.28, HadCRUT5 1.187 (1.19): 0.09 °C apart |
| 2024, both on 1961–1990 | 1.180 and 1.179: 0.00 °C apart (0.001) |
| 2025, own / common | 1.19 and 1.07 (0.12 apart) / 1.09 and 1.07 (0.03 apart) |
| Mean difference over 146 years | own baselines: GISTEMP 0.083 °C higher; on 1961–1990: 0.009 °C lower |
| Mean size of the yearly difference | 0.086 °C → 0.039 °C |
| Years within 0.05 °C of each other | 27 → 104 of 146 |
| Largest yearly difference | 0.23 °C (1892) → 0.15 °C (1937) |
| HadCRUT5's own 95% interval, half-width, from the annual file's limits | 0.123 °C in 1880, 0.100 in 1950, 0.042 in 2024 (slides: 0.12, 0.10, 0.04) |
| The same from yearly means of the monthly limits (not used: it overstates the uncertainty of a yearly mean) | 0.205, 0.143, 0.057 °C |
| Years in which GISTEMP lies inside HadCRUT5's 95% interval | 50 → 128 of 146 |
| Trend 1970–2025, GISTEMP | +0.2021 ± 0.0087 °C per decade (0.20207, ± 0.00871; scatter about the line 0.105 °C) |
| Trend 1970–2025, HadCRUT5 | +0.2067 ± 0.0086 °C per decade (0.20671, ± 0.00858; scatter 0.104 °C) |
| The fitted lines at 1970 and at 2025 | GISTEMP −0.172 and +0.939 °C, a rise of 1.11 °C = 0.2021 × 5.5 decades; HadCRUT5 −0.170 and +0.967 °C, a rise of 1.14 °C |
| Largest misses of GISTEMP's line | +0.26 °C (2024); −0.16 °C (1993; 1992 is next, −0.15) |
| Difference of the two trends | 0.0046 °C per decade, 2% of the trend |
| A line fitted to the yearly difference itself (HadCRUT5 minus GISTEMP) | 0.0046 ± 0.0016 °C per decade (scatter of the difference 0.020 °C) |
| The trend before and after the move | unchanged: 0.2021 and 0.2021; 0.2067 and 0.2067 (the 16th digit of HadCRUT5's moves) |
| First and last year only (For the Curious) | GISTEMP: (1.090 − (−0.070)) ÷ 5.5 = 0.2109; HadCRUT5 0.2114; ± 0.105 × √2 ÷ 5.5 = ± 0.027 °C per decade (on the slide: stacked fractions) |
| Four yearly values by hand | GISTEMP 2021–2024: 0.85, 0.89, 1.17, 1.28; sum 4.19; mean 1.0475 |
| The same in Python 3.12 and later | sum 4.1899999999999995, mean 1.0474999999999999, 2.2 × 10⁻¹⁶ from 1.0475 (3.14.4 computed here; 3.12 to 3.15 checked by the critic); in Python 3.11.18: 4.19 and 1.0475 |
| 0.85 as it is stored | 0.84999999999999997780 |
| The room's table | GISTEMP July–December 2026: 1.24, 1.44, 1.39, 1.54, 1.72, `***`; sum 7.33; ÷ 5 = 1.47; ÷ 6 = 1.22 |
| The whole of 2026 | eleven months, sum 14.40; ÷ 11 = 1.31; ÷ 12 = 1.20; NASA's `D-N` (Dec 2025–Nov 2026) 1.29; `J-D` `***` |
| A line of 0.02 °C per year, 1970–2025, through `trend` | 0.2 |
| `***` of 2026 read as 0.0 in `yearly_gistemp.py` | `results/gistemp.csv` has 147 rows; `results/anomalies.csv` still 146 (HadCRUT5 has no 2026); the trend 1970–2025 still 0.2021 |
| Results of the planted mistakes | section 4, `KnownAnswerTests` |

The ± of a trend is the standard error of the fitted slope, from the
scatter about the line. Neighbouring years are not independent, so
published trend uncertainties are larger: one `**If asked:**` line, slide
16.

### 1.2 Opening, question, answer, handover

- **Opening object (slide 4).** A recorded terminal: the checksum of
  `results/trends.txt`, `rm -r results`, `bash rebuild.sh`, the same
  checksum; beside it the file, cut to three lines: +0.2021 ± 0.0087 and
  +0.2067 ± 0.0086 °C per decade, difference 0.0046.
- **The question, in the note only.** `**Ask:**` what must another person
  have to get this line on their own laptop?
- **Answer slide (52).** 0.0046 °C per decade, now with what the lecture
  added: rebuilt by one command in a fresh clone with the same checksum;
  7 of 7 tests pass, five of them seen to fail today; a second team 0.04 °C
  apart in a typical year. It ends on the exit object: the chain with its
  two yearly-table steps drawn side by side, no arrow between them.
- **Receives** (re-derived here): a script with an exit status and a
  checksum (recall slide 10, lines on 17 and 31); `environment.yml` (line on
  38); a commit and a clone (line on 41); the mean (lines on 14 and 23); the
  logarithmic axis (on the axis of 26); | |, the size of a number (line on
  27); a fitted slope and its ± (recall slide 16); a fit tried where the
  answer is known (line on 29); an independent analysis (defined again on
  50). Not received: "a procedure fixed before the result is seen" (the
  coherence fixes drop this deck from that hand-on of A Signal on a
  Background, its lecture page and design 3.3; this deck has no such
  slide).
- **Hands on:** a graph of steps with independent branches (received by
  From a Laptop to the Grid on its batch-system slide: "jobs: steps that
  need nothing from each other, run at the same time"); a fresh clone
  rebuilt by one command (the presentations).
- **Bridge slide:** 8, "The Analysis as a Chain of **Files**".
- **`**Say:**` lines.** Data-set slide: "every hand-in so far was one
  script and an environment file; today several scripts are put in a chain
  that one command runs." (True by the seminar recipe's fixed hand-in
  block, kept since Seminar 1.) Answer slide: "the two yearly tables do not
  depend on each other; steps like these can run at the same time." These
  two are the deck's only words about the rest of the course; they name
  notions and no week ("last week", "next week" and week numbers stay out
  of every note).
- **Lecture page.** Lectures are named by title, as links, with the notion
  in brackets (titles survive a reorder and a Business School fold; week
  numbers do not). Uses: [The Command Line](lecture_3.md) (a script, exit
  status, checksum), [Python and Environments](lecture_4.md)
  (`environment.yml`), [Git and GitHub](lecture_5.md) (commit, clone),
  [Describing Data and Probability](lecture_8.md) (the mean),
  [Uncertainty of a Measurement](lecture_9.md) (| |, the size of a number;
  ±), [Fitting by Gradient Descent](lecture_10.md) (a slope),
  [A Signal on a Background](lecture_11.md) (a known answer, an independent
  analysis). Used later in: [From a Laptop to the Grid](lecture_13.md)
  (independent steps side by side),
  [Machine Learning](../seminars/seminar_14.md) seminar (a classmate's
  repository rebuilt), the presentations. The page also takes what left the
  slides: the data plan on one page, the reading of a version number, the
  full addresses of the files.
- **Business School block.** Part 1 (with the baseline) stands alone. Parts
  2 and 3 need the chain of part 1. Part 4 stands alone up to slide 49; its
  last slides (50–52) use part 1's rebuild and baseline, so a block that
  takes part 4 alone either ends at slide 49 or shows slides 13–15 first.

## 2. The main path, slide by slide

53 slides, 114 min by the notes. Every card is `card card-primary` with a
padding class; captions are one `note-text` line; no emoji except the shell
label `💻 zsh · Git Bash`; no library call; no slide over 25 words of prose
(tables, formulas, code and numbers do not count). Corner tags as design
6.1. "FS" = `FormulaSteps`, one step per click. "Quick check:" before a
title is the corner tag, not part of the title. Terminal blocks are static
fences with recorded output (*to compute* when the chain is built in a
scratch folder); Python is in runner blocks. Python stands on this deck's
slides because code is the lecture's object (style guide, section
"Mathematics": P4, P5's script, P6, P12); every number of a derivation
still goes through `FormulaSteps` (slides 14, 16, 23, 27).

The chain, used from slide 8 on (five scripts, seven files):

| Step | Reads | Writes |
|--|--|--|
| `yearly_gistemp.py` | `data/raw/gistemp.csv` | `results/gistemp.csv` |
| `yearly_hadcrut.py` | `data/raw/hadcrut5.csv` | `results/hadcrut5.csv` |
| `baseline.py` | the two yearly tables | `results/anomalies.csv` |
| `trend.py` | `results/anomalies.csv` | `results/trends.txt` |
| `plot.py` | `results/anomalies.csv` and `results/trends.txt` | `results/two_teams.svg` |

`trend.py` is the only place a line is fitted. It writes the slope, its ±
and the fitted line's value at 1970 and at 2025; `plot.py` draws the lines
from those numbers and fits nothing. `results/trends.txt`, seven lines,
UTF-8 (D7):

```text
GISTEMP 1970-2025
  trend +0.2021 ± 0.0087 °C per decade
  line -0.172 °C in 1970, +0.939 °C in 2025
HadCRUT5 1970-2025
  trend +0.2067 ± 0.0086 °C per decade
  line -0.170 °C in 1970, +0.967 °C in 2025
difference 0.0046 °C per decade
```

`rebuild.sh` runs the five steps in this order and then
`python scripts/test_trend.py` (seven tests, slide 31).

### Opening (6.5 min)

**1.** Cover · `layout: cover` · NEW · (~0.5 min)
- Title from the manifest; aims in words.
- Note: **Ask:** who has opened a script of their own from a year ago and
  could not make it run? **Say:** today's subject is the folder behind a
  number: its steps, its tests, its environment.

**2.** Quote · `layout: quote` · reuse L12 slide 2 · (~0.5 min)
- "An article about computational science in a scientific publication is
  not the scholarship itself, it is merely **advertising** of the
  scholarship." J. Buckheit and D. Donoho (1995), after Jon Claerbout
  (*verify* wording).

**3.** `# The Data: Two Analyses of the Global **Temperature**` · default,
`<DataCard>` with two columns · NEW · (~3 min)
- The rows of 1.1: what, who, address (the short form) and licence, columns
  and size, the mark; one row of each file verbatim.
- `note-text`: an anomaly: °C above the mean of a reference period ·
  1951–1980 for GISTEMP · 1961–1990 for HadCRUT5.
- Note: **Say:** two teams, each with its own method and code, answer one
  question: how much warmer is the Earth's surface than it was. The
  handover line of 1.2. **Do:** point at the two reference periods.
  **If asked:** HadCRUT5 starts in 1850, GISTEMP in 1880.

**4.** `# The Results Deleted and Rebuilt by One **Command**` · default ·
adapt L12 "Delete the Results, Rebuild, Compare" · (~2.5 min)
- Left card `💻 zsh · Git Bash`: `shasum -a 256 results/trends.txt` → 16
  digits; `rm -r results`; `bash rebuild.sh`; `...`; the checksum again,
  equal (*to compute*).
- Right card `results/trends.txt`, cut to its three lines of results (`...`
  for the two `line` rows): `trend +0.2021 ± 0.0087 °C per decade` under
  `GISTEMP 1970-2025`, `trend +0.2067 ± 0.0086 °C per decade` under
  `HadCRUT5 1970-2025`, `difference 0.0046 °C per decade`.
- `note-text`: a checksum: a number computed from every byte of a file.
- Note: **Ask:** the question of 1.2; leave it open. **Say:** two teams
  differ by 0.0046 °C per decade, 2% of the trend; and the line was made
  again from nothing while you watched.

### A Chain of Files (39.5 min)

**5.** `# A Chain of **Files**` · `layout: section` · (~0.5 min)
- One line: "Each result is written by a script from the files before it."

**6.** `# The Mean of July–December 2026 by Two Written **Procedures**` ·
`class: room` · NEW · (~6 min)
- Three-step diagram: read your half's procedure and the six printed values
  → compute → both halves call out their number.
- Card A: "Add the six values. Divide by 6." Card B: "Add the values that
  are numbers. Divide by how many you added."
- On a click: A gives 7.33 ÷ 6 = 1.22 or no answer; B gives 7.33 ÷ 5 = 1.47.
- Note: **Do:** hand out the half-sheets (lecture page, "For the
  lecturer"); three minutes; write every number called out on the board.
  **Say:** the table is NASA's own row for 2026; `***` stands for a month
  not yet published. Procedure A does not say what to do with it, so the
  room gave more than one answer. **Ask:** which sentence would you add to
  A?

**7.** `# The Procedure Written as a **Script**` · default · adapt L05 "Skip
the −999 Rows: continue" · (~2 min)
- Runner block (9 lines): `row = ["1.24", "1.44", "1.39", "1.54", "1.72",
  "***"]`; a loop with `if text != "***":` adding `float(text)` and counting;
  `print(n, round(total / n, 2))   # 5 1.47`.
- `note-text`: without the `if`: `ValueError: could not convert string to
  float: '***'`.
- Note: **Do:** press ▶. **Say:** a script is a procedure with nothing left
  open: it either says what happens to the mark or stops with an error
  message.
  NASA's own file writes `***` for the year 2026, too.

**8.** `# The Analysis as a Chain of **Files**` · default (bridge) · adapt
L09 slide 75 and L13 "The Pipeline as a Diagram" · (~2 min)
- `viz_workflows_chain.svg` or a mermaid graph (dagre): the seven files as boxes,
  the five scripts on the arrows, as in the table above; two arrows lead
  into `baseline.py` and two into `plot.py`.
- `note-text`: a workflow: a chain of steps that one command runs · each
  arrow: one script · `data/raw/` is never edited.
- Note: **Say:** the opening line came out of five steps. Each reads files
  and writes one; nothing is typed by hand in between. Everything in
  `results/` is written by a script. **Ask:** if someone sends you only
  "0.0046", what would you need to check it?

**9.** `# The Two Downloads and Their **Checksums**` · default,
`table-compact` · NEW · (~2 min)
- Table, two columns: address (the short form); what the address names (the
  method's version: v4, 5.2.0.0); downloaded (17 Dec 2026); bytes (12 890;
  89 673); sha256, first 16 digits.
- One command line under it: `curl -L -o data/raw/gistemp.csv <address>`.
- `note-text`: both files grow every month · the README records the date
  and the checksum.
- Note: **Say:** a download is the one step the chain cannot repeat: next
  month the same address serves another file. So the two raw files are
  kept, never edited, with the day they were fetched.

**10.** `# The Byte Sum of One Row, and the Row with One Digit **Changed**`
· default · recall slide 1; picture as in The Command Line (`TextBytes`
look, static, by the shared rule: the line end is a cell and is in the sum)
· (~1.5 min)
- The row `2024-12,1.1313747,1.0743006,1.1884487` as 37 characters and the
  line end, 38 cells above their bytes (`32 30 32 34 2D … 0A`); sum of the
  bytes 1865; readout labelled as in `TextBytes`, "checksum (the last byte
  of the sum)": 73 (computed: 1865 = 7 × 256 + 73).
- On a click the last digit becomes 8: sum 1866, checksum 74 (computed).
- `note-text`: the last byte of the sum: what is left after every whole 256
  · sha256 does the same job with 64 hexadecimal digits:
  `0374543a368f896c…` for the whole file.
- Note: **Say:** a sum of bytes is a checksum one can do by hand; sha256
  is the one used, because two different files practically never share
  it. Equal checksums: equal files.

**11.** `# The Yearly Tables and the Rows They **Drop**` · default, `grid-2`
· NEW · (~2 min)
- Card `yearly_gistemp.py`: skips line 1, a title; keeps `Year` and `J-D`;
  drops a row with `***`. Printed: `147 rows read, 146 years kept, 1
  dropped (2026: ***)`.
- Card `yearly_hadcrut.py`: 2121 months grouped by year; a year needs 12.
  Printed: `177 years read, 176 kept, 1 dropped (2026: 9 months)`.
- `note-text`: HadCRUT5's own annual file gives 2026 a value, 1.13 °C,
  from nine months, without a mark.
- Note: **Say:** every step prints what it kept and what it dropped, with
  the reason. The two files mark an unfinished year in two ways: one with
  `***`, one not at all.

**12.** Quick check: `# The Years in Both **Tables**` · `<QuickCheck>` ·
NEW · (~1 min)
- Task: one table has 1880–2025, the other 1850–2025. The years
  `baseline.py` can compare. Answer on a click: 1880–2025, 146 years.

**13.** `# The Baseline: the Mean of a Reference **Period**` · `class:
fill` · NEW figure `viz_workflows_baseline.svg` · ladder A, rungs 1–2 ·
(~2.5 min)
- Figure: GISTEMP's yearly values 1880–2025; the years 1951–1980 shaded,
  their mean drawn as the zero line; the years 1961–1990 shaded in a second
  tone, their mean drawn at +0.10 °C. Axes "year", "temperature anomaly
  (°C)".
- On a click, `note-text`: the baseline: the mean over a reference period ·
  an anomaly is a temperature minus its baseline.
- Note: **Say:** zero on this axis is not 0 °C; it is the average of thirty
  chosen years. NASA chose 1951–1980. The Met Office chose 1961–1990, which
  were 0.10 °C warmer on NASA's scale, so the same year gets a smaller
  number from them. **If asked:** absolute global temperature is known far
  less well than its change, which is why both teams publish anomalies
  (*verify* the wording on the GISTEMP FAQ).

**14.** `# Moving a Series to the Baseline 1961–**1990**` · default · NEW ·
ladder A, rungs 3–4 · (~3 min)
- FS in words, one step per click (`\text{}`), the definition as a stacked
  fraction: `baseline = \frac{\text{sum of the 30 values, 1961–1990}}{30}`
  → `= \frac{2.99}{30}` → `= 0.0997 °C`; then `2024 on the baseline
  1961–1990 = 1.28 − 0.0997` → `= 1.18 °C` (GISTEMP).
- Second card, the same two lines for HadCRUT5: `baseline = 0.0080 °C`;
  `1.187 − 0.008 = 1.179 °C`.
- Recall line (`note-text`): the mean: the sum of the values divided by how
  many there are, here 30.
- No letter on this slide: the baseline is a mean over 30 of the 146 years,
  and the registry's x̄ and i mean the whole data and a row number.
- Note: **Say:** one subtraction per year, the same number for every year
  of a series. Each series loses its own mean over 1961–1990, so both are
  then measured from the same thirty years. **Ask:** what is GISTEMP's mean
  over 1961–1990 after the move? Zero. **If asked:** HadCRUT5's mean over
  its own reference period is 0.008 °C and not 0 (GISTEMP's: 0.0003):
  each team sets its zero month by month and place by place, so the yearly
  global mean over the period does not come out at exactly 0 (*verify* the
  wording on the HadCRUT5 page).

**15.** `# The Two Series on Their Own Baselines and on 1961–**1990**` ·
`class: demo` · NEW `TwoTeams` (mode `series`) · ladder A, rung 5 ·
(~3 min)
- `note-text`: mean difference over 146 years: 0.083 °C before, 0.009 °C
  after · trends unchanged.
- Note: **Do:** opening state "own baselines": GISTEMP lies above, on
  average by 0.083 °C; point at 2024: 1.28 and 1.19. Press "both on
  1961–1990": the readout shows 0.100 and 0.008 subtracted, the lines fall
  on each other, mean difference 0.009 °C, 2024: 1.18 and 1.18. Point at the
  trends: +0.2021 and +0.2067 in both states. **Say:** moving a baseline
  shifts a whole line up or down; it cannot tilt it. **Ask:** before the
  press: will the trend of GISTEMP change?

**16.** `# The Trend: the Slope of a Line Through 1970–**2025**` ·
`grid-side` · NEW figure `viz_workflows_two_teams_trend.svg` (the chain's own
figure) · recall slide 2; the drawings "points with a fitted line" and
"miss" of `explainers.py` with this deck's numbers · (~2.5 min)
- Figure: both series on 1961–1990, 1880–2025, as points; the two fitted
  lines over 1970–2025; two misses of GISTEMP's line drawn as in the shared
  "miss" picture: 2024 (+0.26 °C) and 1993 (−0.16 °C).
- Beside it, FS: `rise of the line = 0.2021 °C per decade × 5.5 decades` →
  `= 1.11 °C` (GISTEMP, 1970 to 2025); under it the two results: +0.2021 ±
  0.0087 and +0.2067 ± 0.0086 °C per decade.
- `note-text`: the fitted line: the one with the smallest sum of squared
  misses · ±: one standard error, from the scatter about the line, 0.105 °C.
- Note: **Say:** a miss is a point minus the line; the fit picks the slope
  that makes the squared misses add up to the least. The points scatter
  about the line by 0.105 °C, and that scatter sets the ±. `trend.py`
  computes it and writes the text file; `plot.py` draws this figure from
  the table and that file. **If asked:** neighbouring years are not
  independent, so the published uncertainty of such a trend is larger than
  0.0087. 1992 followed the eruption of Pinatubo (*verify*).

**17.** `# A Script for the Chain: **rebuild.sh**` · default, `grid-2` ·
adapt L09 slide 76 · (~2 min)
- Card `rebuild.sh`: `set -e`, `mkdir -p results`, the five `python
  scripts/….py` lines in the chain's order, `python scripts/test_trend.py`.
- Card `💻 zsh · Git Bash`: `$ bash rebuild.sh` and one printed line per
  step (the lines of slide 11, `baseline: 146 years on 1961-1990`, `trend:
  +0.2021 and +0.2067 °C per decade, difference 0.0046`, `plot:
  results/two_teams.svg`, `7 tests passed`).
- `note-text`: `set -e`: the first failing step stops the rest (its exit
  status is not 0).
- Note: **Say:** the five steps in their order, in one file. Anyone with
  the folder types one line. Without `set -e` a failed step would let the
  next one read an old file. **If asked:** the last line checks the
  results and stops the rebuild if a check fails.

**18.** `# Delete the Results, Rebuild, **Compare**` · `class: live` · reuse
L12 slide 54 as the fallback (magic-move, three steps) · (~3.5 min)
- The three steps of slide 4, typed: `shasum -a 256 results/trends.txt
  results/anomalies.csv`; `rm -r results`; `bash rebuild.sh`; the checksums
  again.
- `note-text`: everything in `results/` is written by the scripts, so it
  can be deleted and written again.
- Note: **Live:** in the prepared folder, the terminal at 18 pt. **Do:**
  if the terminal fails, click through the recorded steps. **Ask:** which
  folder must never be deleted? `data/raw`: the one thing the scripts
  cannot make. **If asked:** the figure is left out of the comparison; its
  file can differ from run to run though the picture is the same.

**19.** `# Out-of-Date **Steps**` · `class: demo` · existing `StaleChain`
with this chain as props and the rule panel · (~3 min)
- `note-text`: out of date: an input, data or script, saved after the
  output.
- Note: **Do:** click `plot.py`: "saved at 10", later than
  `two_teams.svg`'s 9; press "run": only `plot.py` runs. Reset. Click
  `trend.py`, "run all": two steps run, `trend` and then `plot`, because
  `plot.py` reads `trends.txt`. Reset. Click `yearly_hadcrut.py`, "run
  all": four steps run (`yearly_hadcrut`, `baseline`, `trend`, `plot`);
  `yearly_gistemp.py` does not. **Say:** a step is out of date when one of
  its inputs was saved after its output. The rule panel shows the clicked
  step as input, output, script. **Ask:** after an edit to `baseline.py`,
  which steps run?

**20.** Quick check: `# The Step That Does Not Rerun After a New
**gistemp.csv**` · `<QuickCheck>` · adapt L09 slide 82 · (~1 min)
- Task: `data/raw/gistemp.csv` is replaced by next month's download. The
  one step of the five that does not run again. Answer: `yearly_hadcrut.py`:
  no arrow leads from `gistemp.csv` to it; the other four have the new file
  somewhere before them.

**21.** `# The Chain as **Rules**` · default · reuse L09 slide 83 · (~2 min)
- Card "One step, written as a rule": `rule baseline:` with `input:` (the
  two yearly tables), `output: "results/anomalies.csv"`, `script:
  "scripts/baseline.py"`.
- `note-text`: the output file: the rule's target · the input files: its
  dependencies.
- Note: **Say:** the same facts as one arrow of the diagram: what it
  reads, what it writes, which script. A tool that reads such rules draws
  the chain itself and runs only the out-of-date steps: Snakemake is one;
  Make is the oldest. **If asked:** `rebuild.sh` reruns everything every time,
  which is fine while the whole chain takes a second.

### Tests (29 min)

**22.** `# **Tests**` · `layout: section` · (~0.5 min)
- One line: "A fact known without the code, checked by the code on every
  run."

**23.** `# The Mean of Four Years, by **Hand**` · default, `grid-2` · adapt
L12 slide 20 · (~2 min)
- Left: a four-row table, GISTEMP 2021–2024: 0.85, 0.89, 1.17, 1.28 °C.
- Right, FS, the definition as a stacked fraction: `x̄ = \frac{0.85 + 0.89
  + 1.17 + 1.28}{4}` → `= \frac{4.19}{4}` → `= 1.0475 °C`.
- Recall line: x̄, "x bar": the mean of the values.
- Note: **Say:** a pencil gives 1.0475, and so does any calculator.
  Nothing of the chain is needed for it. That is what makes it usable as a
  test: the number comes from outside the code.

**24.** `# Stop on a False Statement: **assert**` · default · adapt L12
slide 21 · (~2 min)
- Runner: `assert 2025 - 1880 + 1 == 146`; `print("still running")`;
  `assert 2025 - 1880 + 1 == 147   # AssertionError`; `print("never
  printed")`.
- `note-text`: `assert` and a statement: when it is true, nothing happens;
  when it is false, the program stops.
- Note: **Do:** press ▶: one line printed, then the error message. **Say:** 146 is
  the number of years the README states; 147 is what a table would hold
  that kept the unfinished 2026.

**25.** `# A Test of mean on Four Known **Values**` · default · adapt L12
slide 22 · (~2 min)
- Runner: `def mean(values): return sum(values) / len(values)`; `four =
  [0.85, 0.89, 1.17, 1.28]`; `assert mean(four) == 1.0475, mean(four)   #
  AssertionError`.
- `note-text`: a test: the code run on an input whose answer is known, and
  an `assert` of that answer.
- Note: **Ask:** before ▶: does it pass? **Do:** press ▶:
  `AssertionError: 1.0474999999999999`. **Ask:** is `mean` wrong, or the
  test?

**26.** `# The Size of the Difference Between the Computed Mean and
**1.0475**` · `class: fill` · NEW figure `viz_workflows_tolerance.svg` · ladder
B, rungs 1–2 · (~2 min)
- Figure: one logarithmic axis, "size of the difference (°C), each mark ten
  times the one before", from 10⁻¹⁶ to 1, with four labelled marks: 2.2 ×
  10⁻¹⁶ (the computed mean against 1.0475); 10⁻⁹ (the tolerance); 10⁻⁴ (the
  last digit written of 1.0475); 0.35 (a mean divided by N − 1). The axis
  left of the tolerance is shaded "passes", right of it "fails". (A linear
  axis cannot show these: the tolerance is 4.5 million times the rounding.)
- `note-text`: close enough: the two numbers differ by at most the
  tolerance · 0.85 is stored as 0.84999999999999997780.
- Note: **Say:** 0.85 has no exact form in bits; the computer keeps the
  nearest number it can, a hair below. Each of the four values is stored a
  hair off, and their sum is rounded once more. The code is right; `==`
  asks for more digits than a float can promise. **If asked:** on Python
  3.11 the same line passes: its `sum` returns exactly 1.0475 (checked on
  3.11.18).

**27.** `# Compare Within a **Tolerance**` · default · adapt L12 slide 25 ·
ladder B, rungs 3–5 · (~3 min)
- FS (`mode="morph"`): `|result − expected| ≤ tolerance` (`\text{}` for
  the three words) → `|1.0474999999999999 − 1.0475| ≤ 10⁻⁹` → `2.2 ×
  10⁻¹⁶ ≤ 10⁻⁹`, true. Second line for a wrong mean: `|1.3967 − 1.0475| ≤
  10⁻⁹` → `0.35 ≤ 10⁻⁹`, false. (a and b are kept for the line in every
  deck, so no letters here.)
- Runner under it (4 lines): `print(abs(mean(four) - 1.0475))   #
  2.220446049250313e-16`; `print(abs(mean(four) - 1.0475) <= 1e-9)   #
  True`.
- Recall line: | |: the size of a number, its sign dropped; `abs` in
  Python.
- Note: **Do:** click through, then ▶. **Say:** the tolerance is chosen
  far above the rounding, 10⁻¹⁶, and far below the last digit written,
  0.0001 °C. 1.3967 is what a `mean` gives that divides by N − 1.

**28.** `# A Test That Cannot Fail and a Test Seen to **Fail**` · default,
`grid-2` · adapt L12 slide 31 · (~2 min)
- Card "Cannot fail": `assert mean(four) == mean(four)`.
- Card "Seen to fail once": `return sum(values) / (len(values) - 1)` gives
  1.3967; the test stops it; the line is put back.
- `note-text`: worth a test: a count (146 years), a value by hand
  (1.0475), a mistake that happened once.
- Note: **Say:** a test that has never failed may be checking nothing.
  Break the code on purpose once, see the test stop it, repair it.

**29.** `# A Test with a Known **Answer**` · default · adapt L13 "A Test with
a Known Answer" (data made from the answer; no library) · (~2.5 min)
- Runner: `line = [0.02 * (y - 1970) for y in years]`;
  `print(trend(years, line))   # 0.2`; `assert abs(trend(years, line) -
  0.20) <= 1e-9`.
- `note-text`: values made from the answer: 0.02 °C per year is 0.20 °C
  per decade · `trend(years, values)` returns °C per decade.
- Recall line: a method is tried first where the answer is known.
- Note: **Say:** nobody knows the true trend of the Earth, so the real
  series cannot test `trend`. A series made from a chosen slope can: put
  0.20 in, get 0.20 out. The body of `trend` is not on the slide, and the
  test does not need it.

**30.** `# Four Tests Run on a Trend Function with a Planted **Mistake**` ·
`class: demo` · NEW `KnownAnswerTests` · (~3 min)
- `note-text`: four known answers: a line (0.20) · a constant (0.00) · the
  line plus 0.10 (0.20) · the line with the year 2000 missing (0.20).
- Note: **Do:** "no mistake": passes 4 of 4, GISTEMP 0.2021. "Per year, not
  per decade": 1 of 4 (only the constant), GISTEMP 0.0202. "No constant
  term": 2 of 4, the constant returns 0.135 and the shifted line 0.227;
  GISTEMP 0.1556. "Position used as the year": 3 of 4, only the missing
  year catches it (0.205); GISTEMP still 0.2021, because no year is missing
  in the real table. **Say:** each test catches some mistakes; the line alone
  lets two of the three through. The third mistake gives the right trend on
  the real table and waits for the first table with a gap. **Ask:** which
  of the three mistakes would you have noticed from the GISTEMP number
  alone?

**31.** `# The Seven Tests in **test_trend.py**` · default, `grid-2` · adapt
L12 slides 27, 30, 48 · (~3 min)
- Card `scripts/test_trend.py`, cut: `...` for the four known answers of
  slide 30; `assert rows("results/gistemp.csv") == 146`; `assert
  rows("results/anomalies.csv") == 146`; `assert abs(gistemp_trend -
  0.2021) <= 0.00005`; `print("7 tests passed")`.
- Card, two outcomes (recorded, *to compute*): as built: `7 tests passed`.
  With the `***` of 2026 read as 0.0 in `yearly_gistemp.py`:
  `AssertionError: 147` at the first count, exit status 1. The other two
  asserts alone would pass: `anomalies.csv` still has 146 rows and the
  trend is still 0.2021 (computed).
- `note-text`: the last line of `rebuild.sh` runs the tests · with `set -e`
  a failed test fails the rebuild.
- Note: **Say:** four tests check one function on cases made by hand;
  three check the files against the numbers the README states. The planted
  mistake is stopped by the count next to it. The end of the chain does not
  see it, because `baseline.py` keeps only the years in both tables and
  HadCRUT5 has no 2026. 0.00005 is half of the last digit written.
  **If asked:** a test runner such as pytest finds and runs every function
  named `test_…`; the idea is the same.

**32.** Quick check: `# A Tolerance of 1 on the Mean of Four **Years**` ·
`<QuickCheck>` · NEW · (~1 min)
- Task: `assert abs(mean(four) - 1.0475) <= 1`, with a `mean` that divides
  by N − 1. Passes or fails? Answer: passes: 0.35 ≤ 1; the tolerance is
  wider than the mistake.

**33.** Machine check: `# The Difference Between the Two Series in **2024**`
· `<MachineCheck>` · NEW · (~3.5 min)
- Two-row table "By hand | The machine": asked: "By how much do GISTEMP
  and HadCRUT5 differ in 2024?"; by hand, both on 1961–1990: 1.18 and
  1.18, 0.00 °C apart; the machine: its number, the tool, the date,
  whether code ran (the real run; section 5).
- Note: **Say:** read what was asked and what came back. **Ask:** which
  reference period is each of the machine's two numbers on?

**34.** Machine check: `# Three Checks of the Machine's 2024
**Difference**` · `<MachineCheck part="check">` · NEW · (~2.5 min)
- A three-row table: the check | what it must give | what it gave: both
  series on one period first (0.100 and 0.008 subtracted) | 0.00 °C; the
  same code on GISTEMP and on GISTEMP + 0.10 | 0.00 °C in every year; the
  count of years used | 146.
- `note-text`: a plain subtraction gives 1.28 − 1.19 = 0.09 °C: the offset
  of the two baselines, not a disagreement.
- Note: **Say:** the second check is a known answer again: a series
  compared with itself must differ by nothing, whatever baseline it is on.
  A method that reports 0.10 there has measured the baseline.

### Environments (19 min)

**35.** `# **Environments**` · `layout: section` · (~0.5 min)
- One line: "Which Python and which packages a result was made with."

**36.** `# Python 3.12 Changed the Last Digit of the **Mean**` · default,
`table-compact` · adapt L12 slide 34, rebuilt on this file · (~2 min)
- Table, columns "Python 3.11" and "Python 3.12 to 3.15": `sum` of 0.85,
  0.89, 1.17, 1.28: 4.19 | 4.1899999999999995; their mean: 1.0475 |
  1.0474999999999999; `== 1.0475`: `True` | `False`; HadCRUT5's trend, all
  digits: two numbers that differ in the last digits (*to compute* on the
  chain's own table under 3.11 and 3.14; from the annual file they were
  0.20671259375290496 | 0.206712593752905); written in `trends.txt`:
  0.2067 | 0.2067.
- `note-text`: since 3.12, `sum` corrects floats for rounding · 0.2067
  stays 0.2067; an exact comparison does not survive the upgrade.
- Note: **Say:** the same four numbers, the same line of code, another
  last digit. The test of the mean with `==` failed here today and passes
  on a laptop with Python 3.11. The version of Python is part of the
  result. **Ask:** which two things keep that test passing on both
  laptops? A tolerance, or the same Python on both.

**37.** `# Two Packages Asked For, and the Packages They **Bring**` · `class:
fill` · NEW figure `viz_workflows_packages.svg` (the method of `lasting.py`) ·
(~1.5 min)
- Figure: one square per package of an environment made from `python=3.14
  matplotlib-base=3.11`; the two asked for in the accent.
- `note-text`: 2 asked for · N installed on macOS, N on Windows, N on
  Linux (*to compute* by a dry-run solve on conda-forge, with its date) ·
  a dependency: a package that another package needs before it can run.
- Note: **Say:** a package names the packages it needs, each with a range
  of versions; they name theirs. The word is the one used for a step's
  input files: what must be there first. Nobody chose the grey squares.

**38.** `# The Version One Line Installs, by the Date of the **Install**` ·
`class: demo` · NEW `VersionOnDate` · replaces L12 slides 35 and 40 ·
(~3 min)
- `note-text`: `environment.yml`: the file conda makes the environment
  from · `=3.10`: every 3.10.x · a pin, `=3.10.8`: that version only.
- Note: **Do:** opening state, 1 December 2025: all three lines install
  3.10.8. Drag the date to 30 April 2026: the line with no version and
  `=3.10` now get 3.10.9; the pin stays at 3.10.8. Drag to 17 December
  2026: no version gets 3.11.2, `=3.10` gets 3.10.9, the pin 3.10.8 (dates
  from conda-forge's file list, read on 17 Dec 2026; *to compute* again).
  **Say:** a line without a version follows every release; a range follows
  the releases inside it; a pin names one version. `conda list` prints the
  exact versions to pin. **Ask:** before the last drag: which of the three
  lines gives the same program in a year? **If asked:** 3.10.8 reads major
  3, minor 10, patch 8. By the semantic-versioning convention a major
  release may break old code, a minor one adds, a patch fixes; Python and
  Matplotlib also change behaviour in minor releases, as `sum` did in
  3.12.

**39.** Quick check: `# The Python That the Line python=3.14
**Installs**` · `<QuickCheck>` · NEW · (~1 min)
- Task: `- python=3.14` in `environment.yml`. conda-forge has 3.14.11 and
  3.15.3 (read on 17 Dec 2026; *to compute* on the build day). The version
  a new environment gets today, and after 3.14.12 is released. Answer:
  3.14.11, then 3.14.12; never 3.15.

**40.** `# An Environment Made from the File **Alone**` · default,
magic-move in two steps · adapt L12 slide 44 · (~2 min)
- Card `💻 zsh · Git Bash` (recorded, *to compute*). Step 1: `conda env
  create -n check -f environment.yml`; `conda activate check`; `bash
  rebuild.sh`; the four printed steps; `ModuleNotFoundError: No module
  named 'matplotlib'`; `echo $?` → `1`. Step 2: `- matplotlib-base=3.11.2`
  added to the file, the environment made again, `bash rebuild.sh`, `7
  tests passed`.
- `note-text`: Matplotlib was installed by hand and never written into the
  file.
- Note: **Say:** the laptop's own environment holds everything ever
  installed into it. A new one, made from the file and nothing else, is
  the colleague's laptop, tried on your own.

**41.** `# A Fresh Clone Holds Only What Was **Committed**` · `class: live`
· adapt L12 slide 55; the recorded run as the fallback (magic-move, two
steps) · (~3 min)
- Typed: `git clone two-teams two-teams-check`; `cd two-teams-check`; `ls`
  → no `results`; `bash rebuild.sh`; `...`; `7 tests passed`; `shasum -a
  256 results/trends.txt`, equal to slide 4's.
- Recall line: a commit: a saved state of the tracked files · a fresh
  clone: a new copy made from the commits alone.
- Note: **Live:** in the folder of slide 18; seconds, no network. **Do:**
  after `ls`, point at the missing `results`; if the terminal fails, click
  through the recorded steps. **Say:** cloning a folder on the same laptop
  is the stranger's copy without the network: only what is in Git arrives.
  **Ask:** before `bash rebuild.sh`: will the checksum be the one of this
  morning?

**42.** `# What Goes into **Git**` · default, `table-compact` · adapt L09
slide 79 · (~1.5 min)
- Table: `data/raw/*.csv` with the date and checksums in the README | yes
  | the addresses serve other files next month; `scripts/*.py`,
  `rebuild.sh` | yes | they make every result; `environment.yml`,
  `README.md` | yes | what to install, how to run; `results/` | no | made
  by `rebuild.sh`; the conda environment | no | made from
  `environment.yml`.
- Note: **Say:** commit what cannot be made again, leave out what can.
  **If asked:** a raw file too large for Git stays where it was published;
  the README gives its address and checksum.

**43.** `# A Result Tried in Another Folder, Laptop, Year and **System**` ·
default, `table-compact` · adapt L12 slide 58 · (~2 min)
- Table "Another… | Tried with | Finds": folder | a fresh clone | a file
  never committed; laptop | an environment from `environment.yml` alone |
  a package never written down; year | pinned versions | a release that
  changes a digit (1.0475 → 1.0474999999999999); system | macOS beside
  Windows | with the encoding and the line end named in the scripts: the
  same checksum of `trends.txt`; without: other bytes for `±`, `°` and
  each line end (*verify* on a Windows laptop with Python 3.14 and
  with 3.15; if not verified, the row is dropped).
- Note: **Say:** another person, another computer, a later time: each can
  be tried in a minute.

**44.** CERN: `# A Preserved ATLAS Search, Run Again on a New **Model**` ·
default, `table-compact` · NEW · (~2.5 min)
- One dated case, shown as the three facts of slide 21's rule. Table "A
  rule | In the chain | In the preserved search": input |
  `results/gistemp.csv`, `results/hadcrut5.csv` | simulated events of a new
  model; the search's own data and background estimate are kept; script |
  `scripts/baseline.py` | the search's own code with its environment, run
  by a workflow file on REANA; output | `results/anomalies.csv` | a limit
  on the new model.
- A line of dates under it: the search of 2018, run again in 2019 on a
  model its authors had not looked at (ATLAS note ATL-PHYS-PUB-2019-032,
  RECAST; *verify* the note, the two years and the model before the slide
  is written; if no case can be verified, the slide shows REANA's rule
  form beside slide 21's and names no search).
- `note-text`: analysis preservation: an analysis's code, workflow and
  environment kept so that it runs again · reana.io ·
  analysispreservation.cern.ch · zenodo.org.
- Note: **Say:** an analysis at the LHC is asked the same question years
  later, by people who did not write it: does one command still give the
  number? Here the answer was yes, and the old search gave a new result
  without being written again. **If asked:** CERN Analysis Preservation
  keeps the code, workflow and notes of the LHC collaborations; Zenodo is
  run by CERN and gives any student's repository a DOI per version
  (*verify*); REANA runs Snakemake files among others (*verify*).

### Data for Others (20 min)

**45.** `# Data for **Others**` · `layout: section` · (~0.5 min)
- One line: "What a stranger needs in order to use a file, and what must
  not be published."

**46.** `# **FAIR**, Checked on the Two Files` · default, `table-compact` ·
adapt L13 "FAIR" and "FAIR, Checked on Two Cases" · (~3 min)
- Table, rows Findable, Accessible, Interoperable, Reusable; columns
  GISTEMP | HadCRUT5: F: an address, no DOI: partly | a version in the
  address, a DOI for the paper (*verify* whether the data set has its
  own); A: HTTPS, no login (both); I: CSV with a title line above the
  header, `***` | CSV with units in the column names; R: a US government
  work, method paper and code published (*verify*) | Open Government
  Licence v3, method paper.
- `note-text`: Wilkinson et al., Scientific Data 3, 160018 (2016).
- Note: **Say:** four questions a stranger asks of a data set: can I find
  it, fetch it, read it, and am I allowed to use it. Both files could be
  fetched, read and reused on 17 December, which is why this lecture could
  be built on them. GISTEMP's table has an address but no permanent
  identifier, so "find" is answered only in part: the address may serve
  another file next month. **Ask:** which of the four does your project
  folder answer so far?

**47.** `# What Counts as Personal **Data**` · `class: room`,
`table-compact`, one row per click · adapt L14 slide 53 · (~5 min: the
room, at the shared convention's lower end; six rows, a show of hands and
a count for each)
- A line of three steps above the table: read the row → hands up if it is
  personal data → the answer on a click.
- Table "Data | Personal? | Why": the two temperature files | no | no
  person in them; exam grades with names | yes | the person is identified;
  grades with student numbers | yes | the university can link the number;
  a survey with age, postcode and sex | usually | the combination can
  single out one person; a photo of a face, a voice recording, a GPS track
  | yes | each can identify a person; the mean grade of 200 students | no |
  nobody can be singled out.
- `note-text`: "any information relating to an identified or identifiable
  natural person", GDPR, Article 4.
- Note: **Do:** a show of hands before each click; say the count of hands
  aloud. Expected: rows 3 and 4 split the room. **Say:** most data in most
  fields has people in it. Such a file does not go into a public
  repository as it is. **If asked:** the data protection officer of the
  university answers questions on a real project; this slide is not legal
  advice.

**48.** `# Two Data Sets Re-identified After Names Were **Removed**` ·
default, `table-compact` · adapt L14 slide 54 · (~2 min)
- Table "Case | Published | What identified people": Sweeney (2000) |
  postcode, date of birth, sex | 87% of the US population likely unique
  on the three (1990 census; 63% in a 2006 recount on the 2000 census,
  Golle) (*verify* both); Netflix (2006) | 100 million film ratings, names
  removed | public reviews on another site (Narayanan and Shmatikov, 2008)
  (*verify*).
- `note-text`: pseudonymised: names replaced by a code, a key exists;
  still personal data · anonymous: no reasonable means links a row to a
  person.
- Note: **Say:** a row is personal as long as someone can link it back,
  with a key or with another table.

**49.** Quick check: `# Grades with Student Numbers, Names **Removed**` ·
`<QuickCheck>` · NEW · (~1 min)
- Task: a table of grades with student numbers, no names. Can it go into a
  public repository? Answer: no: the university links each number to a
  person; pseudonymised data is personal data.

**50.** `# What Stays the Same When an Analysis Is **Repeated**` · default,
`table-compact` · adapt L13 "What Reproducible Means" · (~2.5 min)
- A 2 × 2 table, one cell per click. Columns: the same data | other data.
  Row "the same analysis": **reproducible**: `rm -r results`, `bash
  rebuild.sh`, the same checksum | **replicable**: an LHC analysis run
  again on the next year's collisions. Row "another analysis":
  **robust**: GISTEMP and HadCRUT5, mostly the same thermometers, +0.2021
  and +0.2067 °C per decade | **generalisable**: ATLAS and CMS, two
  detectors and two teams.
- `note-text`: an independent analysis: a second team's own method and
  code on the same question · the four words: The Turing Way.
- Note: **Say:** the first cell can be reached in an afternoon and is a
  property of a folder. The two teams of today sit in the cell below it:
  independent in method, not in data, since both start from mostly the
  same thermometers. **If asked:** the US National Academies' report of
  2019 uses "reproducible" and "replicable" the same way; some older
  papers swap the two words.

**51.** `# The Yearly Difference Between the Two **Teams**` · `class: demo` ·
NEW `TwoTeams` (mode `difference`) · (~3 min)
- `note-text`: both series minus their own mean over 1961–1990 (0.100 and
  0.008 °C) · then 0.04 °C apart in a typical year (mean size of the
  yearly difference, 146 years).
- Note: **Do:** opening state "own baselines": GISTEMP above in 137 of 146 years, mean
  0.083 °C, 27 of 146 years within ± 0.05 °C, GISTEMP inside the band in
  50 years. Press "both on 1961–1990": the bars scatter around zero, 104
  of 146 within ± 0.05 °C, the largest 0.15 °C in 1937, inside the band in
  128 of 146 years. The band is HadCRUT5's own 95% interval for each
  year, from its annual file: 0.12 °C each way in 1880, 0.10 in 1950, 0.04
  in 2024. **Say:** the line has risen 1.1 °C since 1970; the teams differ
  by about a thirtieth of that in a typical year. Different methods, mostly the
  same thermometers (GHCN stations and sea-surface records for NASA,
  CRUTEM5 and HadSST4 for the Met Office; *verify* GISTEMP's inputs).
  **Ask:** the two teams agree this closely: does that show the
  thermometers are right? No: a systematic error in the thermometers both use would
  be in both series.

**52.** `# The Difference of the Two Trends, Rebuilt from a Fresh **Clone**`
· default · NEW (Answer) · (~2 min)
- Top: 0.0046 °C per decade (+0.2021 ± 0.0087 and +0.2067 ± 0.0086).
- A three-row table "Checked by | Result": a fresh clone, rebuilt by one
  command | the same checksum; seven tests, five of them seen to fail
  today | 7 of 7 pass; a second team, its own method | 0.04 °C apart in a
  typical year.
- Bottom: `viz_workflows_chain.svg` with `yearly_gistemp.py` and
  `yearly_hadcrut.py` highlighted side by side; `note-text`: no arrow joins
  these two steps: either may run first.
- Note: **Say:** the answer to the opening question: the raw files with
  their date and checksum, the scripts and their order, the environment
  file with pins, the tests, all committed. The `**Say:**` line of 1.2.
  **If asked:** 0.0046 lies well inside either ±, but the two ± are not
  independent: both series carry the same thermometers and the same warm
  and cold years. A line fitted to the yearly difference itself gives
  0.0046 ± 0.0016 °C per decade: small, and not zero.

**53.** `# **Recap**: You Can Now…` · default, `table-compact` · (~1 min)
- The table of section 6.

### Skip list (lecture page, "For the lecturer")

Leave out first, in this order (the deck's numbers): slide 10 (its line is
on slide 4); slide 38; slide 44. Slide 51 stays: it carries the ± of the
lecture's number (section 14). The two live
slides (18, 41) fall back to their recorded steps. No clips in this deck.

## 3. Mathematics: the ladders

No new symbol (design 4: P12 none). Registry rows used: N (in "N − 1"), x̄
(slide 23, the mean of the four values), ±, | | ("the size of a number,
its sign dropped", the registry's row since the coherence fixes; it
replaces the old row "|a − b|"). "Tolerance", "trend", "baseline",
"anomaly", "result" and "expected" are words, never letters; slide 14 is
written in words with numbers and has no letter at all. The letters a and
b are reserved for the line in every deck; this deck does not write them on
the main path (slide 16 says "slope" and "rise" in words). Every quantity a
step defines is a stacked fraction (slides 14, 23; For the Curious 3);
running arithmetic in captions, tables and notes uses ÷.

**Ladder A · a baseline as a subtracted mean (first here).** "Anomaly" is
defined in one line on the data-set slide, where the word first appears
(style guide 1); the ladder builds the baseline.

| Rung | Slide | What is on it |
|--|--|--|
| 1 picture | 13 | GISTEMP's series with two shaded reference periods and their means at 0.00 and +0.10 °C |
| 2 words | 13 (click) | "the baseline: the mean over a reference period; an anomaly is a temperature minus its baseline" |
| 3 the expression, in words | 14 | "baseline =" the sum of the 30 values, 1961–1990, over 30, as a stacked fraction, then "2024 on the baseline 1961–1990 = its value − the baseline", one step per click, each read aloud |
| 4 the number | 14 | 2.99 over 30 (stacked) = 0.0997; 1.28 − 0.0997 = 1.18; 1.187 − 0.008 = 1.179 |
| 5 the check | 15 | `TwoTeams`: mean difference 0.083 → 0.009 °C; 2024: 0.09 → 0.00; the trends do not move |

**Ladder B · a tolerance (first here; | | recalled).**

| Rung | Slide | What is on it |
|--|--|--|
| 1 picture | 26 | four sizes of a difference on one logarithmic axis: 2.2 × 10⁻¹⁶ (rounding), 10⁻⁹ (the tolerance), 10⁻⁴ (the last digit written), 0.35 (a mistake) |
| 2 words | 26 | "the two numbers differ by at most the tolerance" |
| 3 symbols | 27 | \|result − expected\| ≤ tolerance; the recall line for \| \|, the size of a number |
| 4 the number | 27 | 2.2 × 10⁻¹⁶ ≤ 10⁻⁹ true; 0.35 ≤ 10⁻⁹ false |
| 5 the check | 27, 32 | the runner prints both; the quick check with a tolerance of 1 |

**Recalled, each on this deck's numbers:** the checksum as a sum of bytes
(slide 10, by the shared `TextBytes` rule with the line end in the sum:
1865, its last byte 73, then 74; the remainder recalled in The Command
Line's sentence form, "what is left after every whole 256", not laddered
again); the mean (slide 14: 2.99 over 30; slide 23: 4.19 over 4, both
stacked); the logarithmic axis (slide 26, read on its own axis
label); the slope of a fitted line, a miss and the ± (slide 16: 0.2021 ×
5.5 = 1.11 °C; misses of +0.26 and −0.15 °C; scatter 0.105 °C); a float
stored a hair off (slide 26: 0.85 as 0.84999999999999997780); a known
answer (slide 29); exit status (slides 17, 31, 40). Small case before the
whole: four years by hand before the 146; one row's bytes before the
file's sha256.

**For the Curious only:** the body of `trend` with Σ, x̄ and ȳ (the closed
form of Fitting's For the Curious); why `sum` changed in Python 3.12; the
trend from the first and the last year with its ±.

## 4. Demos

Five demo slides (15, 19, 30, 38, 51), two with the room (6, 47), two live
(18, 41).

### With the room: one mean by two written procedures (slide 6)

- Props: half-sheets, one per pair, in two versions. Both print the six
  values of GISTEMP for July–December 2026 (1.24, 1.44, 1.39, 1.54, 1.72,
  `***`) and one procedure: A "Add the six values. Divide by 6." or B "Add
  the values that are numbers. Divide by how many you added." Left half of
  the room A, right half B. Listed in the lecture page's "For the
  lecturer" block.
- Expected: B: 7.33 ÷ 5 = 1.47 from everyone. A: 1.22 from those who skip
  the mark and divide by 6, 1.47 from those who repair the procedure, no
  answer from those who stop. The board shows two or three numbers for A,
  one for B.
- For the note: the whole year gives 1.31 (÷ 11) or 1.20 (÷ 12); NASA's
  own columns give `***` for January–December and 1.29 for December–
  November.

### With the room: a show of hands on six kinds of data (slide 47)

No props. One row per click; hands up for "personal data" before each
click. Expected: the room agrees on rows 1, 2, 5 and 6 and splits on rows 3
(student numbers) and 4 (age, postcode and sex), which the next slide and
its quick check take up.

### Existing: `StaleChain` (slide 19), with two changes

- **The chain as props.** `files`: id, label, column and row of the box,
  `raw` for a file with no step before it. `steps`: id, script, `inputs`
  (an array: `baseline.py` has two, `plot.py` has two: `anomalies.csv` and
  `trends.txt`), `output`. `start`: the opening save times. A step is out
  of date when its script or any input was saved after its output. With no
  props the component draws the 2026 chain, so Lecture 9 of 2026 stays
  deployable.
- **A rule panel.** The clicked step written as a rule (`input:`,
  `output:`, `script:`), in the slides' code type, beside the chain.
- Kit chrome (`DemoFrame`, `DemoButtons` with reset last, `useDemoSync`),
  data from `public/data/p12_chain.json`.
- Save times are labelled in words on screen, "saved at 9"; no letter for
  a time (none is in the registry).
- Opening state: the five scripts saved at 1; the two raw files at 5; the
  two yearly tables at 6; `anomalies.csv` at 7; `trends.txt` at 8;
  `two_teams.svg` at 9.
- Cases for the header and the `**Do:**` line (by the rule; to re-check in
  the component): `plot.py` saved → `plot` alone; `trend.py` → `trend`,
  `plot`; `baseline.py` → `baseline`, `trend`, `plot`; `yearly_hadcrut.py`
  or `hadcrut5.csv` → `yearly_hadcrut`, `baseline`, `trend`, `plot`, and
  `yearly_gistemp` does not run; the same on the GISTEMP branch (the quick
  check of slide 20).

### NEW: `TwoTeams` (slides 15 and 51; priority 1)

- **Draws.** Mode `series`: the yearly anomalies 1880–2025 of GISTEMP and
  HadCRUT5 as two lines (`--c1`, `--c2`), axes "year" and "temperature
  anomaly (°C)", the reference period shaded on the year axis, the zero
  line in `--dim`. Mode `difference`: GISTEMP minus HadCRUT5 per year as
  bars, with HadCRUT5's own 95% interval as a band around zero, the same distance each way.
- **Controls.** `DemoButtons`: "own baselines" (opening state), "both on
  1961–1990", reset. Hover or click a year: its two values. Prop `mode`;
  two instances in one deck need different sync ids.
- **Printed numbers (computed).** The mean subtracted from each series: 0
  and 0, then 0.100 and 0.008 °C. Mean difference over 146 years: GISTEMP
  0.083 °C higher, then 0.009 °C lower. Mean size of the yearly
  difference: 0.086, then 0.039 °C. 2024: 1.28 and 1.19, then 1.18 and
  1.18. Trends 1970–2025: +0.2021 and +0.2067 °C per decade in both
  states. Mode `difference` adds: years within ± 0.05 °C: 27, then 104 of
  146; the largest: 0.23 °C in 1892, then 0.15 °C in 1937; years inside
  the band: 50, then 128 of 146; the band, each way ("width" is kept for σ of a curve): 0.12 °C in 1880,
  0.10 in 1950, 0.04 in 2024.
- **Data.** `public/data/p12_two_teams.json` from the data script: year,
  the two yearly values on their own baselines, the two reference means,
  and HadCRUT5's two limits for each year **from the annual summary
  file** (1.1). The limits are not made by averaging the monthly limits:
  that gives 0.205, 0.143 and 0.057 °C, about 1.5 times too wide for a
  yearly mean. The data script asserts that the annual file's values equal
  the chain's yearly means within 10⁻⁶ °C before it takes the limits. The
  component subtracts and fits itself, so every number shown is the number
  used. A difference lies "inside the band" when its size is at most the
  half-width of that year.
- Instruction line: "Press a baseline; read the mean difference."

### NEW: `KnownAnswerTests` (slide 30; priority 1)

- **Draws.** Left: a card for `trend(years, values)`, "returns °C per
  decade", with the planted line in `--warn` when a mistake is chosen, in
  words and one line of code. Right: a table of the four tests: the input
  as a small line plot and in words, the known answer, the value returned,
  pass in `--ok` or fail in `--warn`. Under it: "passes: 3 of 4" (a
  number, no letter) and, in `--dim`, "on GISTEMP 1970–2025 it returns …".
- **Controls.** `DemoButtons`: "no mistake", "per year, not per decade", "no
  constant term", "position used as the year", reset (the design's three
  planted mistakes).
- **The four tests** (tolerance 10⁻⁹; years 1970–2025): T1 a line rising
  0.02 °C per year → 0.20; T2 the value 0.5 every year → 0.00; T3 the line
  of T1 plus 0.10 (a moved baseline) → 0.20; T4 the line of T1 with the
  year 2000 missing → 0.20. The same four are the first four asserts of
  `scripts/test_trend.py`.
- **Printed numbers (computed).**

| Chosen | T1 | T2 | T3 | T4 | Passes | On GISTEMP |
|--|--|--|--|--|--|--|
| no mistake | 0.20 | 0.00 | 0.20 | 0.20 | 4 of 4 | 0.2021 |
| per year, not per decade | 0.02 | 0.00 | 0.02 | 0.02 | 1 of 4 | 0.0202 |
| no constant term (a line through zero at the first year) | 0.20 | 0.135 | 0.227 | 0.20 | 2 of 4 | 0.1556 |
| position in the list used as the year | 0.20 | 0.00 | 0.20 | 0.205 | 3 of 4 | 0.2021 |

- **Data.** `public/data/p12_tests.json`: the four test series and the 56
  GISTEMP values on the baseline 1961–1990 (the chain's own table); the
  four methods are computed in the component with the arithmetic of the
  data script, which prints the table above for the header. The method
  without a constant term is the only one whose answer moves with the
  baseline: 0.1556 here, 0.1825 on NASA's own.
- Not in the demo: "first and last year only". It passes 4 of 4 and
  returns 0.2109; it is a less precise method, not a mistake, and no check
  of this deck catches it (D3). For the Curious 3 shows it with its ±.
- Instruction line: "Pick a mistake; read which tests fail."

### NEW: `VersionOnDate` (slide 38; priority 2: the table of the first version can stand in)

- **Draws.** A time axis from 1 December 2025 to 17 December 2026 with one
  tick per release of `matplotlib-base` on conda-forge, labelled with its
  version; a vertical marker "environment made on" with its date. Under
  the axis three rows, one per way of writing the line in
  `environment.yml`: `- matplotlib-base`, `- matplotlib-base=3.10`, `-
  matplotlib-base=3.10.8`; each row shows the version it installs on the
  marker's date, in the accent when it differs from the opening state.
  Diagram demo: the slides' sans, code type for the lines.
- **Controls.** `DemoSlider` for the date (by day); reset.
- **Rule shown.** The newest release that the line allows and that exists
  on that date; "no release yet" when there is none. Stated in the header
  and in the lecture notes: a real solve also weighs the other packages,
  so this is the usual outcome, not a guarantee.
- **Printed numbers** (first upload of each version, read from
  `api.anaconda.org/package/conda-forge/matplotlib-base/files` on 17 Dec
  2026; *to compute* again by the data script): 3.10.8 on 13 Nov 2025;
  3.10.9 on 24 Apr 2026; 3.11.0 on 16 Jun 2026; 3.11.1 on 20 Jul 2026;
  3.11.2 on 17 Sep 2026. On 1 Dec 2025: 3.10.8, 3.10.8, 3.10.8. On 30 Apr
  2026: 3.10.9, 3.10.9, 3.10.8. On 17 Dec 2026: 3.11.2, 3.10.9, 3.10.8.
- **Data.** `public/data/p12_releases.json`: version and first upload
  date, with the date the list was read; the three lines as a prop.
- Instruction line: "Drag the date; read what each line installs."

### Live: results deleted and rebuilt (slide 18), a fresh clone rebuilt (slide 41)

A scratch folder `two-teams` prepared before the lecture from the committed
chain (the deck's repository keeps it under `figures/data/p12/chain/` or as
the data script's own steps; decided in the demo-kit brief), with its
`.gitattributes` and one commit. Slide 41 clones that folder beside itself
and rebuilds: a few seconds, no network. Each live slide's magic-move holds
the recorded run as the fallback. The folder is the lecturer's; nothing is
handed to the room. Builder's detail, not on a slide: `trend.py` keeps its
file writing under `if __name__ == "__main__":`, so `test_trend.py` can
take the function from it.

### `FormulaSteps`

Slides 14, 16, 23, 27 (and For the Curious 3). The component's stated
subset for all decks is `\div`, `\frac`, `\times`, `\approx`,
`\leftarrow`, `|`, `e^{}`, `%`. Slides 14 and 23 use `\frac` for the
quantity they define (the baseline, x̄); slide 16 uses `\times`; slide 27
uses `|`. This deck needs five forms outside the subset, to be settled in
the shared brief before the build (open item, section 13): `\text{}` (the
words of slides 14, 16 and 27: "baseline", "rise of the line", "result",
"expected", "tolerance"), `\le` (slide 27), a power of ten `10^{-9}`,
`10^{-16}` (slide 27; the form of `e^{}`), `\bar{x}` (slide 23) and
`\sqrt{}` (For the Curious 3 only). If the subset is not widened, slide 27
falls back to a `$$` block and slide 23 writes "the mean" in words.

## 5. The machine check and the CERN link

### Machine check (slides 33–34; minutes 69–75)

Two slides, as design 6.1 row 10: slide 33 (`<MachineCheck>`) puts the
machine's answer beside the hand number, slide 34 (`<MachineCheck
part="check">`) runs the checks where their numbers exist: the known answer
(slides 29–30) and the count of years (slide 31). Both sit inside minutes
50 to 80; slide 34 ends 39 min before the end. One departure, stated: the
hand number (1.18 and 1.18 in 2024) first exists on slides 14–15, at
minute 29 to 32, before the window, so slide 33 recalls it in its table
rather than standing beside slide 15 (which would put the machine's answer
at minute 32 and split the pair across the window). Open item for the
design (section 13).

- **As a student writes it:** "By how much do GISTEMP and HadCRUT5 differ
  in 2024?" Run once with the two files attached and once with none.
- **As a specification:** "Two files are attached. GISTEMP v4,
  `GLB.Ts+dSST.csv`: anomalies in °C relative to 1951–1980; line 1 is a
  title; use the column `J-D`; `***` means not available. HadCRUT.5.2.0.0,
  global monthly: anomalies relative to 1961–1990; a year counts with 12
  months. Move both to 1961–1990 by subtracting each series' own mean over
  those 30 years. Give the two means subtracted, the two values for 2024,
  their difference and the code. Then run the same code on GISTEMP and on
  a copy with 0.10 added to every value, and give that difference."
- **Tools and record.** Each free tool the room is likely to use, run on
  the build day: its name, the date, whether it ran code or read the text,
  whether it used the files or its memory.
- **Expected, to confirm (an expectation, not a transcript):** a plain
  subtraction, 1.28 − 1.19 = 0.09 °C, with no word on the reference
  periods; or two numbers from memory on a third baseline (1850–1900).
- **By hand:** both on 1961–1990: 1.180 and 1.179, 0.00 °C apart
  (computed).
- **The check:** which period each number is on; the known answer (a
  series against itself moved by 0.10 must give 0.00); the count of years
  used, 146. If the tool gets it right, the slide shows that and the same
  check confirming it.
- **Lecture page:** both prompts, the tool's code and its full answer
  under "Lecture notes · The machine check".
- **In the seminar, live:** another prompt, "Make this analysis
  reproducible", and a fresh clone of what comes back (section 7).

### CERN link (slide 44)

- The slide is one dated case, not a list of services: an ATLAS search
  kept with its code, environment and workflow, and run again on a new
  model through RECAST on REANA. Candidate: ATL-PHYS-PUB-2019-032 (a 2018
  search for dark matter with a Higgs boson decaying to two b quarks,
  re-run in 2019 on a dark-Higgs model; all *verify* on the CERN Document
  Server before the slide is written). A second candidate if the first
  does not hold: ATL-PHYS-PUB-2020-007 (*verify*).
- The three addresses go into the `note-text` line: REANA,
  `https://reana.io` (answered on 17 Dec; documentation at
  `https://docs.reana.io`); CERN Analysis Preservation,
  `https://analysispreservation.cern.ch` (answered on 17 Dec); Zenodo,
  `https://zenodo.org` (refused a script on 17 Dec, HTTP 403: open in a
  browser on the build day).
- To verify on the day: the note's number, years and model; the workflow
  languages REANA runs (Snakemake among them); that Zenodo is run by CERN
  and mints a DOI per version. If no case can be verified, the fallback of
  slide 44 applies and no search is named.

## 6. Recap, For the Curious, Check Yourself, glossary

### Recap (slide 53)

| Part | You can now |
|--|--|
| **Files** | write an analysis as a chain of files that one command rebuilds; say which steps are out of date after an edit; move two series to one baseline before comparing them |
| **Tests** | check a function against a known answer within a tolerance, and see the test fail once |
| **Environments** | pin versions, and rebuild in a fresh environment and a fresh clone |
| **Others** | say whether a file can be found, fetched, read and reused, and whether it is personal data; say what stayed the same when a result was obtained again |

### For the Curious (`layout: section`, 0 min)

1. "The trend Function, Line by **Line**": the eight lines of `trend` with
   the closed-form slope.
2. "Why sum Changed in Python **3.12**" (L12 slide 77, on the four years:
   the exact sum of the stored values is 4.189 999 999 999 999 946 7…; 4.19
   and 4.1899999999999995 are both 4.4 × 10⁻¹⁶ from it; computed).
3. "The Trend from the First and the Last Year **Only**": FS on GISTEMP,
   as stacked fractions: `\frac{1.090 − (−0.070)}{5.5 \text{ decades}} =
   0.2109 °C per decade`, beside the fitted 0.2021; it passes all four
   known-answer tests, because it is exact on any line. Then its ±: two
   years, each scattering 0.105 °C about the line, give `\frac{0.105 \times
   \sqrt{2}}{5.5} = ± 0.027`, three times the fitted
   line's ± 0.0087 (computed). What separates the two methods is the ±,
   not a test and not the second team: HadCRUT5 by the same method gives
   0.2114.
4. "A Figure Whose Bytes Change on Every **Run**" (the date and the ids
   inside an SVG; *verify* with the chain's `plot.py`, and how to fix them).
5. "The Same Bytes on **Windows**": the one line `open(path, "w",
   encoding="utf-8", newline="\n")`; without it, on Windows before Python
   3.15, `±` is the byte B1 instead of C2 B1 and every line ends with 0D 0A
   instead of 0A (*verify* on a Windows laptop with 3.14 and with 3.15);
   `.gitattributes` for `data/raw`.
6. "A Test Runner Runs **Every** Test" (L12 slide 32).
7. "Every Push Rebuilt: Continuous **Integration**" (L12 slide 74).
8. "The System Too: **Containers**" (L12 slide 75; REANA runs each step in
   one, *verify*).
9. "A Data Plan on One **Page**" (L14 slides 49–50, on this lecture's
   folder: Data | two files, 12 890 and 89 673 bytes, reused, fetched 17 Dec
   2026; Documents | README: addresses, date, checksums, columns, units;
   Storage | laptop, a remote repository, an external disk; Legal | no
   personal data; US government work; Open Government Licence v3; Sharing |
   code and `results/` to Zenodo with a DOI; Who | the author; no cost;
   `note-text`: a data plan: what data there will be and what happens to
   it, during the project and after; the six headings are those of Science
   Europe, *verify*) and "GDPR for a **Researcher**" (L14 slide 55).

### Check Yourself (`<MCQ>`, 0 min; answers on the lecture page)

1. `rm -r results`, then `bash rebuild.sh`, and `trends.txt` has another
   checksum. What does that show? (A result did not come from the raw
   files and the scripts alone.)
2. `baseline.py` is edited. Which steps rerun? (`baseline.py`, `trend.py`,
   `plot.py`.)
3. Which line can fail? `assert mean(v) == mean(v)`; `assert abs(mean(v) -
   1.0475) <= 1e-9`; `assert True`. (The second.)
4. GISTEMP gives 1.28 for 2024, HadCRUT5 1.19. What comes before the
   subtraction? (Both moved to one reference period.)
5. `- matplotlib-base` with no version in `environment.yml`. What does a
   new environment get in a year? (The newest release of that day.)
6. A `trend` passes the test with a line of 0.20 °C per decade. Which
   planted mistake can it still hold? `returns °C per year`; `uses the
   position in the list as the year`; `returns the last value`. (The
   second: that line has no missing year.)

### Glossary (`glossary/12.md`; First on = the slide title; 25 rows, the limit)

First defined here (meanings to `terms.json`), each on the slide named, in
visible text: anomaly (3); baseline (reference period) (13); workflow (8);
out of date (19); rule (21); target (21); dependency (21, again on 37);
test (25); tolerance (26); known answer (29); pin (38); fresh clone (41);
analysis preservation (44); FAIR (46); personal data (47); pseudonymised
(48); reproducible, replicable, robust, generalisable (50); data plan (For
the Curious 9). Defined again in the list's words, with a row here:
checksum (4, 10); exit status (17); `environment.yml` (38); independent
analysis (50). Defined again on their slides, rows of their own decks'
glossaries only: script (7), commit and clone (41), mark (3), miss and
fitted line (16), logarithmic axis (26). "Baseline" is always written with
"reference period" at first use (design 8).

## 7. The seminar: Snakemake

Page `lectures/workbook/docs/seminars/seminar_12.md`, from
`seminar_09.md` of 2026 (written and tested on Linux on 7 Dec 2026; never
run in a room or on Windows). `<!-- ~120 min -->`. Library of the week:
Snakemake (from bioconda, the channel added to the environment with
`conda config --env --append channels bioconda`; Graphviz from
conda-forge). pandas, Matplotlib and the fit come from earlier weeks.
Nothing is handed out; every file is fetched by the workflow at its public
address. Everything is done in class: no step of the page is left for
home. Run sheet on the first screen (`docs/seminar-page-recipe.md`).

**Today's question:** has the warming around the Baltic Sea sped up since
1990, and can one command rebuild the answer from an empty folder?

**Part 1 · Set up (12 min).** A new folder with `scripts/`; `git init`;
then the fixed Part 1 block of `docs/seminar-page-recipe.md`, copied as it
stands, in the one form the recipe chooses after testing on Windows and
macOS (P7's single replacing `conda create … --yes` line, or "install if
`analysis` exists, else create"; this brief does not choose): `-c
conda-forge`, `python=3.14`, the week's library (`snakemake-minimal=9`,
with `graphviz=14`, pandas and Matplotlib), `conda activate analysis`,
`conda env export --from-history > environment.yml`. This week's one
addition, between the activation and the export: the channel line `conda
config --env --append channels bioconda` (Snakemake comes from bioconda,
CLAUDE.md's one exception), so that the export names it; whether the
`prefix:` line is deleted is the recipe block's rule, not this page's.
Then `snakemake --version`, `dot -V`. Check: the versions printed, `-
bioconda` in the file. (2026 page, section 1, plus `git init`.) Both version lines
match a release today: `snakemake-minimal` 9.27.2 on bioconda and
`graphviz` 14.1.2 on conda-forge (read on 17 Dec 2026); they are read
again on the build day and the page prints what `snakemake --version` and
`dot -V` gave on that day.

**Part 2 · Showcase (40 min).** The lecturer runs; the room watches and may
type along. Each example: the idea, the code, its real output (*to compute*
on the build day), **Notice:**, **Ask the room:**.

1. **The lecture's chain as three rules (8 min).** Idea: a rule names
   input, output and script; a wildcard `{team}` makes one download rule
   serve both addresses. Outline: `TEAMS = {"gistemp": …, "hadcrut5": …}`;
   `rule download` (`scripts/download.py`, standard library);
   `rule anomalies` (pandas: `skiprows=1`, `na_values="***"`; months
   grouped by year, 12 needed; each minus its mean over 1961–1990);
   `rule trend`; `snakemake -c 2`. Output to print: the two trends (0.2021
   and 0.2067 on the files of 17 Dec 2026; the page says the last digits
   move when NASA adds a month), the offsets 0.100 and 0.008.
   **Ask the room:** which rules can run at the same time?
   **Fallback, on the page in a folded block:** a dated, recorded run of
   this example (the two downloads with their sizes, the job list, the two
   trends). `data.giss.nasa.gov` did not answer from the workstation on 17
   Dec 2026, twice. If it does not answer in the room, the lecturer reads
   the recorded run and goes on with example 2, whose files come from
   another host.
2. **One rule downloads any station (6 min).** The 2026 page's section 2:
   `data/raw/{station}.csv` from GHCN-Daily; `snakemake -c 1
   data/raw/Vilnius.csv`; `snakemake -n`.
3. **Six stations through the same rules, the figure and the picture of
   the workflow (10 min).** The 2026 sections 3 and 4, shortened:
   `expand(...)`, `rule all`, `snakemake -c 4`, `snakemake --dag | dot
   -Tsvg > dag.svg`. Output: the six slopes 1991–2024 as on the 2026 page
   (complete years to 2024, so they print the same).
4. **A test as the last rule, and the pins (8 min).** `scripts/test_fit.py`
   with two plain `assert`s: the fit function on a series rising 0.20 °C
   per decade returns 0.20 within 10⁻⁹; the Vilnius slope 1991–2024 is 0.55
   within 0.005 (the 2026 page's value; *to compute* again). `rule test`
   added to `rule all`. The factor 10 removed once: the rule fails,
   Snakemake stops; put back. Then `conda list` and the exact versions
   written into `environment.yml`.
5. **The machine check, live (8 min).** The folder of example 1 given to an
   LLM or an agent with "Make this analysis reproducible". Its version
   committed, cloned into a new folder (`git clone . ../check`), an
   environment made from its file, its one command run. The room lists
   what stops. Expected, to confirm: an absolute path, an install without
   versions, a file never committed. A dated, recorded run is on the page
   as the fallback.

**Library card (3 min).** The 2026 card, plus `rule test` and the pinned
`environment.yml`.

**Part 3 · The problem, in pairs (45 min; LLMs expected).** On the six
Baltic stations (not the lecture's files): did the warming speed up after
1990? **Predict** (5): faster, slower or the same, by how much, one
reason, on paper. **Solve** (20): the years as a wildcard; one `snakemake
-c 4` writes a fit per station and period and a table of the two slopes
with their difference and its ±. **Check the machine's work** (12): the
Vilnius difference and its ± by hand from the two fit files; one test with
a known answer, seen to fail once; `rm -r results`, `snakemake -c 4`, the
same table; a commit, `git clone . ../check`, `snakemake -c 4` there.
**Hand in** (8), the recipe's fixed hand-in block: the script (here the
`Snakefile` with `scripts/`), the pinned `environment.yml`, one result line
(the Vilnius difference with its ±), and the check log of three lines,
"the prediction, the check, its number", added to `AI_USE.md`, kept since
Seminar 1 (the prediction of Predict; the check: the fresh clone rebuilt
by `snakemake -c 4`; its number: the Vilnius difference it printed, equal
to the one by hand). Folded hints and one solution as on the 2026 page.

**Part 4 · Show, discuss, and the project step (20 min).** Show and
discuss (10): the 2026 page's three questions (did it speed up; are seven
stations seven times as sure; what a classmate needs besides `results/`),
then one pair runs `snakemake -n` in its fresh clone on the projector.
The project step (10, in class): each student opens the project's own
folder and writes its one command (`rebuild.sh` or a `Snakefile`) for the
steps that exist so far, runs it once, and writes under "How to rebuild"
in the README what is still missing from this list: one test with a known
answer, pins, a fresh clone rebuilt, the check log in `AI_USE.md` brought
up to date.
The list is finished in the project time of the weeks that follow, in
class.

**Optional, if the room is fast:** the 2026 section 5 (a seventh station:
only its jobs and the figure run).

**Before the session (folded block):** the 2026 block, with the Windows
test done on a real laptop in Git Bash (`-c 4` and `dot` included) and its
date written in; WSL2 as the fallback.

Seminar: 12 + 40 + 3 + 45 + 20 = 120 min.

## 8. Timing

| Part | Slides | Minutes by the notes |
|--|--|--|
| Opening | 1–4 | 6.5 |
| A Chain of Files | 5–21 | 39.5 |
| Tests | 22–34 | 29 |
| Environments | 35–44 | 19 |
| Data for Others | 45–53 | 20 |
| **Main path** | **53** | **114** |

Timed by the shared brief's one convention: a demo slide 3 min plus 1 per
predicted press beyond three (no demo here has more than three predicted
presses: 15, 19, 30, 38 and 51 take 3 each); a `FormulaSteps` slide 2 to 3
(14: 3, 16: 2.5, 23: 2, 27: 3); a moment with the room 5 to 8, stated
(6: 6, 47: 5, raised from 3); clips counted (none in this deck). The total,
114, is inside the aim of 110 to 118.

Inside the 114 min: two moments with the room (11), five demo slides (15),
two live slides (6.5), the machine check (6), the CERN slide (2.5), five
quick checks (5), two recall slides (4). Every part has a demo or a live
moment: Files 15, 18, 19; Tests 30; Environments 38, 41; Others 47, 51.
The machine check runs from minute 69 to 75. The last new idea is on slide
50; the demo, the answer and the recap after it take 6 min. For the
Curious and Check Yourself count 0. The deck has 53 main-path slides,
inside the design's 50–62; the two room moments, the two live slides and
the five demos take 32.5 min on nine slides.

## 9. Reuse and what is left out

| From | Reused as |
|--|--|
| L09 slides 75–77, 79, 81–83 | slides 8, 17, 18, 42, 19, 20, 21 (the weather chain replaced by this one; 20 with a new task) |
| L12 slides 2, 20–22, 25, 27, 30, 31 | slides 2, 23–25, 27, 31, 28 |
| L12 slides 34, 44, 54, 55, 58 | slides 36, 40, 4 and 18, 41, 43 |
| L12 slides 35, 40 | the caption and the data of the demo on slide 38; slide 35's table to the lecture page |
| L13 "The Pipeline as a Diagram", "A Test with a Known Answer", "What Reproducible Means", "FAIR", "FAIR, Checked on Two Cases" | slides 8, 29, 50, 46 |
| L14 slides 53, 54 | slides 47, 48 |
| L14 slides 49–50 | For the Curious 9 and the lecture page |
| L05 "Skip the −999 Rows: continue" | slide 7 |

Left out, and where it goes: L12 modules and objects (slides 5–18: not
reused, design); L12 "Why the Last Digit Is 2" (the note of slide 26 and
For the Curious 2); L12 slides 36–38, 41–43, 45 (one figure, slide 37; the
rest to the lecture page); L12 "One Command" 47–52 (folded into slides 17
and 31); L12 slide 32 and L13's pytest slides (For the Curious 6; D5);
L09 slides 78 and 80 (the environment file and the README: the caption of
slide 38, the table of slide 42); L13 argparse, config files, Make,
Docker, venv and `requirements.txt` (not in the course's tool set, or For
the Curious 7–8); L14 slides 48, 51, 55, 56 (lecture page; For the Curious
9); every number of the generated weather log and of the pendulum.

## 10. Gates and house rules

- `pnpm qa --only 12-reproducible-workflows-and-tests` with
  `check-style.mjs` failing on a 2027 deck; `pnpm timing:check`;
  `node scripts/check-demos.mjs` for `TwoTeams`, `KnownAnswerTests`,
  `VersionOnDate`, `StaleChain`; `node scripts/slide-words.mjs
  12-reproducible-workflows-and-tests --max 25`; `pnpm qa:runners --only
  12-reproducible-workflows-and-tests` (slides 7, 24, 25, 27, 29; the two
  expected error messages are named in a comment); `mkdocs build --strict` without
  `-q`; screenshots read as contact sheets. Heavy renders under `flock
  /tmp/slidev-stage-shots.lock`.
- The runner is Pyodide 0.26.4: confirm its Python gives
  1.0474999999999999 for the mean of slide 25; if not, the slide's numbers
  follow the runner and slide 36 names it.
- No library call on a slide; the terminal lines `curl`, `conda`, `git`,
  `bash`, `shasum -a 256` are static fences in a `💻 zsh · Git Bash` card,
  the only card label with an emoji. The card form for a checksum is the
  one The Command Line's build settles by testing whether `shasum -a 256`
  runs in Git Bash, and the same form is used in The Command Line, this
  deck and every seminar page: one `💻 zsh · Git Bash` card with `shasum -a
  256` if it runs; otherwise, on slides 4, 18 and 41, the pair of cards `🍎
  macOS · zsh` (`shasum -a 256`) and `🪟 Windows · Git Bash` (`sha256sum`).
  This deck follows that result and does not test it again. `python`,
  never `python3`. No question-first slide; no slogan; no reference to
  another lecture in visible text; U+2212 (a hyphen stays inside the
  verbatim file `trends.txt` and in the files' own rows, where the bytes
  are the point); every figure vector; a deck never sends the room to a
  file. The magic-move slides (18, 40, 41) and the click-by-click tables
  (47, 50) are checked at every step by eye; the data-set slide at CI font
  heights.
- Every title was read against the test of the skill
  `writing-lecture-slides` at this revision; eight were replaced (section
  12). The builder runs `grep '^# '` on the finished deck and reads the
  list once more.
- The seminar page is run from an empty folder on Linux and on a Windows
  laptop before it is released.

## 11. Facts to verify before or during the build

1. **Step 0:** the three copies of 17 Dec 2026 committed to
   `figures/data/p12/` with their sha256 equal to 1.1, before 15 January
   2027. If GISTEMP's copy is lost: the Wayback Machine, or the data-driven
   wording of step 0.
2. GISTEMP's terms of use and citation as written on its page, and the
   year and journal of the Lenssen et al. paper (the page did not answer
   on 17 Dec 2026).
3. GISTEMP's reference period 1951–1980 as stated on its page (confirmed
   only numerically: mean 0.0003 °C) and what `***` stands for in its own
   words.
4. GISTEMP's inputs (GHCN v4 stations, ERSST v5), and whether its code is
   published.
5. The DOI of Morice et al. (2021), 10.1029/2019JD032361; whether the
   HadCRUT5 data set has a DOI of its own (slide 46, row F).
6. That HadCRUT.5.2.0.0 is still the current version on the build day, and
   that both files are updated in place each month; whether past values
   change with an update.
7. Why HadCRUT5's yearly global mean over 1961–1990 is 0.008 °C and not 0,
   in the wording of its page or paper (slide 14, `**If asked:**`).
8. The quote of Buckheit and Donoho (1995): wording and attribution.
9. The recorded terminals: the checksum of `results/trends.txt` (slides 4,
   18, 41), the printed lines of `rebuild.sh` with `7 tests passed` (17),
   the planted `***` mistake stopping at the first count with
   `AssertionError: 147` (31), the fresh environment's error message and its
   repair (40).
10. The trend row of slide 36 on the chain's own table, under Python 3.11
    and 3.14; the Python version inside the runner; 1.0474999999999999 on
    3.15 (the critic's check, to repeat).
11. On a Windows laptop with Python 3.14 and with 3.15, in Git Bash: that
    `trends.txt` and `anomalies.csv` have the same sha256 as on macOS with
    `encoding="utf-8", newline="\n"`, and what differs without them; that
    a clone keeps the bytes of `data/raw/*.csv` with the `.gitattributes`
    line. (Whether `shasum -a 256` exists in Git Bash is settled at The
    Command Line's build; this deck takes its card form.)
12. Whether Matplotlib's SVG output differs from run to run, and the
    settings that fix it (For the Curious 4; the note of slide 18).
13. The conda-forge numbers: packages installed for `python=3.14
    matplotlib-base=3.11` on three systems (slide 37); the release dates
    of `matplotlib-base` 3.10.8 to 3.11.2 (slide 38; read on 17 Dec 2026,
    to read again); the newest 3.14.x and 3.15.x of `python` (slide 39).
14. The ATLAS case of slide 44: ATL-PHYS-PUB-2019-032, its two years, the
    search and the new model; REANA's workflow languages; Zenodo's
    operator and DOI per version.
15. The Turing Way's four definitions (reproducible, replicable, robust,
    generalisable) and its citation; the National Academies' report of
    2019 for the `**If asked:**` line of slide 50.
16. Sweeney (2000), 87% "likely unique" on the 1990 census; Golle (2006),
    63% on the 2000 census; the Netflix data of 2006 and Narayanan and
    Shmatikov (2008); GDPR Article 4's wording.
17. Science Europe's six headings for a data management plan; Horizon
    Europe's requirement (For the Curious 9 and the lecture page).
18. The machine check's real runs, with tool, date and whether code ran;
    the seminar's "Make this analysis reproducible" run.
19. The seminar on Windows in Git Bash; Snakemake's and Graphviz's
    versions on the day (9.27.2 and 14.1.2 on 17 Dec 2026); the recorded
    fallback run of example 1; the Vilnius slope 1991–2024 (0.55) from the
    workflow.
20. The wording on absolute global temperature for the note of slide 13;
    Pinatubo and 1992 for the note of slide 16.

## 12. Critic notes

All 27 issues of the review of 17 December 2026 were taken; none was
found wrong as a whole. The numbers were recomputed from the three files
before the changes. Issues 6, 7, 12, 14, 15, 20, 22, 24, 26 and 27 were
fixed as the critic wrote them. Where the fix differs from the critic's
wording:

- **1 (first and last year).** The switch is dropped from the demo, which
  returns to the design's three planted mistakes; the method is kept as For
  the Curious 3 with its ± (0.027 against 0.0087). Slide 51's `**Ask:**`
  and quiz question 6 are new; the second team is no longer presented as
  a check of the trend method.
- **2 (`***` as 0.0).** The first fix was taken: `test_trend.py` counts
  `results/gistemp.csv`. Confirmed by computation: 147 rows there, 146 in
  `anomalies.csv`, trend 0.2021 unchanged. 0.183 was GISTEMP alone over
  1970–2026 and is on no slide now.
- **3 (the band).** Taken from the annual file (0.123, 0.100, 0.042 °C);
  a count was added: GISTEMP inside the band in 50, then 128 of 146
  years.
- **4 (the copies).** The copies were still in `/tmp/p12data/` at this
  revision with matching checksums; step 0 makes their commit blocking.
  This revision was allowed to edit this file only.
- **5 (two digits).** Taken, with one correction: GISTEMP's ± is 0.0087
  (0.00871), not 0.0086; HadCRUT5's is 0.0086 (0.00858). The difference is
  written 0.0046 everywhere. The `**If asked:**` line adds the fit to the
  yearly difference, 0.0046 ± 0.0016.
- **8 (the chain).** `trend.py` writes the line's values at 1970 and 2025
  rather than a constant term at year 0 (−39.98 °C would mean nothing to
  the room). Slide 20 asks for the step that does not rerun after a new
  `gistemp.csv`.
- **9 (the tests).** Seven, not six: the four known answers and three
  facts of the result files (issue 2 added one count).
- **10 (no homework).** Only the seminar had "at home"; slide 6's
  half-sheets are used in the room. The project step is the last 10 min
  of Part 4.
- **11 (Environments).** Both fixes: slide 41 is live, and a new demo,
  `VersionOnDate`, replaces the two tables (D6). The old slide 37 went to
  the lecture page.
- **13 (the tolerance figure).** The logarithmic axis, with its reading written on
  the axis label.
- **16 (titles).** The eight suggested titles were taken as written
  (slides 10, 15, 24, 25, 28, 34, 48, 50). Five more titles changed with
  their slides: 13, 20, 26, 31, 43; slides 38, 39 and 44 are new.
- **17 (the card label).** One `💻 zsh · Git Bash` card with `shasum -a
  256`, pending the Git Bash check; the pair of cards otherwise. The
  Command Line's brief has the same non-standard label on its rebuild
  slide; that file was not edited here.
- **18 (encoding).** UTF-8 with `newline="\n"` (D7), not an ASCII file:
  an ASCII file would still end its lines differently on Windows. A
  related trap was added: Git's line-end conversion of `data/raw` on
  Windows (`.gitattributes`).
- **19 (part 4).** The data plan left the main path, which departs from
  the design's part 4 (D2). Slide 47 is a show of hands.
- **21 (CERN).** Built on one case, with a stated fallback if the case
  cannot be verified: a slide on an unverified search would be worse than
  the table.
- **23 (anomaly).** The label "defined on slide 13" was not used: it is a
  forward reference. Slide 3 keeps the one-line definition, because the
  word first appears there; slide 13 was retitled and its ladder is the
  baseline's.
- **25.** The first version's line "they return in ten minutes" in the
  note of slide 3 was a forward reference too and was removed.
- **Beyond the issues.** "Four Tests of a Reproducible Result" was
  retitled (slide 43): "test" means an `assert` in this deck. Slide 40
  gained a second step, the repaired file, so that the Answer slide's
  claims are all things the room saw.

## 13. Cross-course coherence fixes (17 December 2026)

Eleven findings over all fourteen briefs; what each changed here. Slide
numbers, slide count (53) and the order of the deck are unchanged.

1. **Division.** Slides 14 and 23 define their quantity (the baseline, x̄)
   as a stacked fraction in `FormulaSteps` (was ÷ on 14 and "/" on 23); For
   the Curious 3 likewise. ÷ stays in captions, tables, quick checks and
   notes (slide 6, the room's table); "/" only in code. Section 4 states the
   shared `FormulaSteps` subset and the five forms this deck needs beyond
   it (open item 1).
2. **Percent and thousands.** Every "95 %", "2 %", "87 %", "63 %", "2.5 %"
   became "95%" and so on. Thousands: 12 890 and 89 673 keep the thin
   space; four-digit numbers (2121, 2122, 7047, 1865) were already closed.
   The header states both rules.
3. **a and b.** Slide 27 writes `|result − expected| ≤ tolerance`; the
   recall line reads "| |: the size of a number, its sign dropped". The
   registry row "|a − b|" is "| |" in section 3, 1.2 and the lecture page.
4. **The checksum of a line.** Slide 10 follows the shared `TextBytes`
   rule: 38 cells with the line end, sum 1865, checksum 73; one digit
   changed: 1866, 74 (computed; was 37 cells, 1855, 63 and 64). The readout
   label is the component's ("checksum (the last byte of the sum)"); the
   remainder is recalled in The Command Line's sentence, not laddered. The
   `shasum` card form is the one The Command Line's build settles, used here
   and on every seminar page (section 10).
5. **Hand-ons.** The graph of steps with independent branches is named
   with its receiver (From a Laptop to the Grid, batch-system slide). "A
   procedure fixed before the result is seen" is marked as not received.
   The data-set `**Say:**` line is now "every hand-in so far was one script
   and an environment file".
6. **Seminar forms.** Part 1 copies the recipe's fixed block (`python=3.14`,
   the week's library, `conda activate analysis`, `conda env export
   --from-history > environment.yml`; was `-f environment.yml` and
   "activated (or made)"), with the bioconda channel line as the week's one
   addition. Hand in is the fixed block: the script, `environment.yml`, one
   result line, and the three-line check log in `AI_USE.md` (added; the
   table, the clone's last lines and the two sentences left the hand-in).
   Part 4's project step brings the log up to date.
7. **Timing.** Re-timed on the shared convention: slide 47 (the room) 3 →
   5 min; every demo 3 min (none has more than three predicted presses);
   `FormulaSteps` slides 2 to 3. Main path 112 → 114 min (Data for Others
   18 → 20); 53 slides, inside the design's 50–62. The machine check is
   two slides, slide 34 now `<MachineCheck part="check">`, minutes 69–75
   (open item 2).
8. **Links in words.** The lecture page names lectures by title, as links,
   with the notion in brackets (was titles without links, one shortened:
   "Describing Data", "Uncertainty", "Fitting"). The two `**Say:**` lines
   name no week; that rule is stated in 1.2.
9. **Frame.** Every title already carried one bold keyword; `aims` uses
   the four keys. The data script is `figures/src/p12_data.py`; the static
   figures are `viz_workflows_*` (was `viz_p12_*`), the prefix of the
   existing family module `figures/src/workflows.py`.
10. **Words for variation.** "Planted error" became "planted mistake"
    (slide 30's title, its demo's buttons and instruction line, slide 31's
    note, quiz 6, D3); "error" stays only in "standard error", "systematic
    error" (slide 51's `**Ask:**`, was "an error in the thermometers") and
    error messages (slides 7, 24, 40). "Scatter" is used as the term list
    has it (about the line, about zero). The `TwoTeams` readout says "the
    band, each way" instead of "half-width", since "width" is σ of a curve.
    1.2 writes "logarithmic axis".
11. **Python on slides.** Section 2 states why this deck has runner blocks
    (code is the lecture's object, style guide "Mathematics"); numbers
    still go through `FormulaSteps`.

**Open items (for the shared brief or the design, through Home):**

1. `FormulaSteps` subset: this deck needs `\text{}`, `\le`, a power of ten
   (`10^{-9}`), `\bar{x}` and, in For the Curious only, `\sqrt{}`.
   Widen the subset, or slide 27 falls back to `$$` and slide 23 writes
   "the mean" in words.
2. Machine check placement: the hand number (2024 on one baseline) first
   exists at minute 29 to 32, before the window of 50 to 80. This brief
   keeps both slides inside the window, after the known-answer tests; the
   design's row 10 should say which rule wins when the two disagree.
3. Part 1's form (single replacing line or two branches) is the recipe's
   choice after the Windows and macOS test; this page copies it.
4. The tolerance figure's axis label reads "each mark ten times the one
   before" (a horizontal axis); A Signal on a Background's recall line
   reads "the one below". One wording for both is the shared brief's call.

## 14. The review of 22 December 2026, applied

Source: `2026-12-22-course-2027-review.md`, items 12.1 and 12.2, critic
items 11 and 25, errors 18 and 19. Not applied: 12.3 (the owner decides).

**Slide numbers.** The deck has one slide more: this brief's 19–47 are the
deck's 20–48, 48 is the deck's 67 (For the Curious), 49–51 keep their
number, 52 is new, 52–53 are the deck's 53–54. 54 slides on the main path,
119 min by the notes.

- **The seed (slide 19, new).** The ± of GISTEMP's trend from 1000 draws of
  its 56 years, each put back. No seed: 0.0103 and 0.0097, two checksums;
  seed 2027 twice: 0.0094, one checksum. The program is
  `figures/data/p12/trend_resampled.py` (standard library). The review's
  0.0097 for seed 2027 came from another generator. For the Curious: a rule
  that makes random numbers by hand.
- **The yearly difference (slide 51).** Drawn as HadCRUT5 minus GISTEMP, so
  that its line has the sign of the difference of the trends. The line is
  fitted from a chosen start year to 2025: 1970 +0.0046 ± 0.0016; 1980
  +0.0009 ± 0.0020; 1990 −0.0056 ± 0.0026; 2000 −0.0097 ± 0.0036 °C per
  decade: 2%, 0.4%, −2% and −4% of GISTEMP's trend over the same years (the
  review's "a twentieth from 2000" divides by the trend from 1970).
- **Its ± (slide 52, new).** As two independent numbers √(0.0087² +
  0.0086²) = 0.0122, ratio 0.4; from the difference in each year 0.0087 ×
  0.0196 ÷ 0.1053 = 0.0016, ratio 2.9. The rule is on the slide. With
  neighbouring years alike (r = 0.51) ± 0.0028, ratio 1.6: on the answer
  slide as a number, derived in For the Curious (slide 59), checked with
  4000 simulated series (factor 1.75 against √3.04 = 1.74).
- **Layout, from the first build of the deck** (22 December): slides 3, 11,
  17 and 28 were wider or taller than the frame, and on 14 and 24 the formula
  lay under the card beside it. The data cards are shorter and link each data
  set's page (the files' addresses are on slide 9 and the lecture page); the
  printed lines of slide 11 have a card of their own; 17's output is cut with
  `...`; 14 and 24 use `grid-main`. GISTEMP's licence reads "no licence
  stated", as on the FAIR slide.
- **Paid with** the re-identification cases (this brief's slide 48, 2 min).

`TwoTeams`, mode `difference`, as the deck uses it:
`src="p12_two_teams" mode="difference" :starts="[1970, 1980, 1990, 2000]"
sync-id="difference"`. Controls: "own baselines" (opening), "both on
1961–1990", then "line from 1970 / 1980 / 1990 / 2000", reset (no line).
Bars and band as in section 4 with the sign turned; the line from the start
year to 2025 over the bars; readout "line from 1970: +0.0046 ± 0.0016 °C per
decade · scatter 0.020 °C". Slope and ± are the same on either baseline. The
component may fit the line itself; `difference_lines` in
`p12_two_teams.json` holds the values it must give.

## 15. The demos as built (22 December 2026)

Slide numbers are the deck's. Six slides carry `class: demo`: 10, 15, 20,
31, 39, 51. Slide 10 held its demo before (`TextBytes`, with a `**Do:**`
line) without the class; with the class `check-demos` presses it too. No
demo was added to the main path.

Where the build differs from section 4:

- **Every demo reads its file by `src`** (`lectures/content/data2027/`), the
  kit's rule; none takes its data as props. `StaleChain` therefore takes
  `src="p12_chain"` and `rules`, not `files`, `steps` and `start` as props;
  the place of each box is `layout` in `p12_chain.json` (`[column, row]`).
  With no `src` the name draws the chain of 2026
  (`components/edition2026/StaleChain2026.vue`), so Lecture 9 of 2026 is
  unchanged.
- **`TwoTeams`** (`src`, `mode` `series` or `difference`, `starts`, `year`,
  `both`, `sync-id`): the difference is HadCRUT5 minus GISTEMP in both modes
  (section 14). The component subtracts the reference means and fits the
  lines itself from the rows; `series`, `reference_period`, `trend_period`
  and `near` in `p12_two_teams.json` name what it reads. Series mode marks
  one year (`:year="2024"`, a press in the plot moves it) and shows what is
  subtracted from each series, the marked year and the trend. Difference
  mode: the band is HadCRUT5's 95% interval around zero; a press on a bar
  reads that year and the band's half-width there.
- **`KnownAnswerTests`** (`src`, `mistake`, `sync-id`): the four inputs, their
  known answers and the tolerance come from `p12_tests.json` (`tests[]` with
  `words`, `gistemp_period`); each of the four versions of `trend` is run in
  the browser on those inputs and on GISTEMP 1970–2025. The planted line is
  shown as code beside what it does.
- **`VersionOnDate`** (`src`, `lines`, `sync-id`): a slider of days from
  1 December 2025 to 17 December 2026 and a button for each of the three
  dates of `states` in `p12_releases.json`. The time axis starts at the day
  of the release that is the newest on the opening date. The rule (newest
  release on or before the date that the line allows) runs in the component;
  the three `states` of the file are what it must give.
- **`TextBytes`** (slide 10): unchanged, `mode="sum"` with `src="p12_row"`;
  the readout label is "checksum: last byte of the sum" (the longer one left
  its column).

Static figures, after `measure-figures` on the built deck: the baseline
(slide 13), the trend (16) and the tolerance (27) are drawn at the size of
their boxes (`BASELINE_IN`, `TREND_IN`, `TOLERANCE_IN` in
`figures/src/p12_figures.py`), the packages (38) 280 px high. The two chain
diagrams already matched.

Slides changed because of what the build showed: 9 (the `curl` command on
two lines: one line ran past its card), 28 (the formula above the code: side
by side the editor was 294 px wide and scrolled), 59 (`grid-2`: the formula
was wider than its column), 63 (shorter test lines; the output as pytest
9.2.0 prints it, cut with `...`: two tests, `.F`, `1 failed, 1 passed`), 72
(the options without backticks, which an option shows as typed).
