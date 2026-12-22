# Build brief · P7 · Data Visualisation

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief decides something the design left open, or
differs from its week table, it says so under "Decisions" (1.6). Planning
only: this file changes no deck, page, component or script.

Marks on numbers: **(checked)** = computed in this session, 17 Dec 2026,
from the file downloaded that day (`LH000026730.csv`, 6 119 696 bytes,
sha256 begins `961626c02edd138f`; `faithful.csv`, sha256 begins
`5043db1e2c51c8e8`); *verify* = from memory, from the 2026 deck or from a
published value; *to compute* = worked out by the data script or measured
on the drawn figure when the deck is built. The week's data script must
print every checked number again.

Revised on 17 December 2026 after the review of that day (16 issues; what
was applied, and where the applied fix differs from the proposed one, is
in section 9, "Critic notes"). The numbers the revision added were
computed the same day from the same two files and from
`lectures/content/public/data/l07_gapminder.json`, and carry the same
mark.

Revised again on 17 December 2026 for the ten cross-course coherence
fixes of that day (division and the fraction bar, % and thousands, one
definition of quartile and box plot, shared data cards, hand-ons, the
seminar's fixed blocks, one timing convention, links in words, the
P7–P8 opening, Python on slides). What each changed here is listed in
section 10; the slides, the seminar and the timing below already carry
the changes.

Changed on 22 December 2026 after the review of that day
(`docs/superpowers/specs/2026-12-22-course-2027-review.md`, items
7.1–7.6). Where the text below differs, the deck holds:

- slides 20–26 are now: the expected count (20, before the demo, so that
  71.3 is known); `CountAgain` (21); the spread of 200 counts in four bins
  (22, new: the reason for the square root); an error bar on a count (23);
  its Quick Check (24); three bin widths with their error bars (25, new);
  a pull (26). The slides after them move by two, from 27 on;
- an error bar is read as "the bar of a draw reaches the expected count"
  (133 of 200 at 1–2 °C; 132 to 149 in four bins; 70% on average over 39
  bins), no longer as "140 of the other 199 draws land inside the bar",
  which holds for one bin only (39 of 199 at 20–21 °C);
- the median and the quartiles of the 26 maxima of July 2025 (48, new)
  come before the box plot of all days (49); the median income by age is
  now For the Curious (70);
- r (51) starts from the count of points on the same side of both means;
- the main path is 121 minutes; 3.3 and 3.4 carry the new switches.

Changed again on 22 December 2026 after the check of the built deck. Where
the text below differs, the deck holds:

- slide 12 has four planned presses (5, 1, 0.05, then "0 to 2 °C") and
  4 minutes: on the whole range the bars of 0.05 °C merge into one shape,
  and the comb shows only on 0 to 2 °C. Its readout counts the bins from
  the first one with a day to the last one (at 1 °C: 63 from −27 to
  36 °C, one empty, as slide 10 says; at 0.05 °C: 1249, 683 empty). The
  main path is 122 minutes;
- on slide 22 "spread" is defined in the caption (half the width of the
  middle 136 of the 200 counts) and used in step 2;
- slide 29's left figure has a legend with a sample of each line;
- slide 50's three panels have headings of one line ("Box plot",
  "Mirrored histogram", "Strip") and a caption with the bin width and the
  1500 days, so that the three temperature axes stand at one height;
- slide 56's foot line at step 1 is the question the room votes on, "How
  many times more warm days had 2006 than 2008?" (prop `question`), no
  longer a question about the lengths of the bars;
- the passages of sections 1.2, 2 and 7 that still read the error bar as
  "140 of the other 199 draws land inside" are marked where they stand.

## 1. Header

| | |
|--|--|
| Week | P7 |
| Title | Data Visualisation |
| Slug | `07-data-visualisation` (equal to the 2026 slug: the 2026 deck moves to its archive prefix before this deck is built, design 11.1) |
| Deck source | `lectures/content/slides/07_Data_Visualisation.md` (the 2026 file of that name is archived by the shared step first) |
| Manifest | `"style": 2027`, `"timing": "notes"`, `"seminar": 7`, `"draft": true` until release; cover `aims: [tool-agnosticism, data-and-files, reproducibility]` |
| Lecture page | `lectures/workbook/docs/lectures/lecture_7.md` (rewritten: plan by slide numbers, "Lecture notes", "Machine check", "For the lecturer") |
| Seminar page | `lectures/workbook/docs/seminars/seminar_07.md` (reworked from the 2026 page) |
| Glossary | `lectures/content/glossary/07.md` from `terms.json` |
| Data script | `figures/src/p07_maxima.py` → `public/data/p07_*.json`; prints every number of 1.1–1.2 |
| Figure family | `figures/src/maxima.py` → `public/figures/viz_maxima_*.svg`; shared drawings from `explainers.py`; the 2026 files `l07_*.json` and `viz_handson_*`, `viz_reading_*` stay untouched so the archived deck still builds |

### 1.1 Data sets (`datasets.json` entries)

**The lecture's data set: the daily maxima of the Vilnius record.** The
entry is `ghcn-vilnius`, whose common rows (maker, address, licence,
size, mark) the shared datasets brief writes once for every deck that
shows the file (P1, P6, P7, P10); `<DataCard id="ghcn-vilnius">` prints
them as written there. P7 adds only its per-deck fields: `columns_used`
(`TMAX`, `TMAX_ATTRIBUTES`) and `row_verbatim` (the row of 13 July 1959
below). The table gives the content P7 checked; where it differs from the
shared entry on the build day, the shared entry wins and the difference
is reported, not typed into the deck.

| Row of the data card | Content |
|--|--|
| What | The highest air temperature of each day at the weather station of Vilnius (54.63° N, 25.10° E, 156 m), column `TMAX`, in tenths of °C |
| Who made it | NOAA National Centers for Environmental Information, GHCN-Daily (Menne et al. 2012, doi:10.7289/V5D21VHZ); the Vilnius values come from three archives, named by a letter per value: `r` 26 989, `E` 11 675, `S` 4055 (checked; the letters' meaning from NOAA's readme, checked: All-Russian Research Institute of Hydrometeorological Information; European Climate Assessment and Dataset; Global Summary of the Day) |
| Address, licence | `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv`; the terms as NOAA's metadata record of the data set states them (`https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html`, read 17 Dec 2026), quoted on the card: under "Use Constraints", "Cite as: Menne, Matthew J., [ten more authors] (2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. [indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date]."; under "Fees", "In most cases, electronic downloads of the data are free." The card prints the citation (shortened to "Menne et al. (2012), doi:10.7289/V5D21VHZ"), that sentence, and P1's words "no licence named; not CC0" (the common licence row of `ghcn-vilnius`, the same in P1, P6, P7 and P10), and says nothing about WMO Resolution 40: the record has no such sentence (*verify* on the build day that the record still reads so) |
| Columns, size | 16 columns, 51 041 rows, one per day, 1 January 1881 to 24 August 2025, 6.1 MB (checked; the file grows). `TMAX` on 42 719 rows, the first on 1 January 1900 (checked) |
| How it marks what it does not know | An empty field, or no row for the day: no `TMAX` in 1881–1899, 1916 and 1917, and in each year 2010–2024 on 62 to 174 days; 8322 rows have the field empty (checked). A letter in the second field of `TMAX_ATTRIBUTES` when a value failed a check: 280 values, `I` 210, `D` 62 (all in 1914), `N` 6, `X` 2 (checked). 42 439 values remain |
| One row, verbatim | `"LH000026730","1959-07-13","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,"  354",",,r","  223",",,r","  292",",,r"` (`  354` is 35.4 °C, the highest value without a flag; checked) |

Numbers of the 42 439 unflagged daily maxima (all checked):

- mean 10.44 °C (10.4 on slides); median 10.5 °C (the 21 220th of the
  sorted values); quartiles 1.7 and 19.4 °C. All three by the course's one
  percentile rule (P6, 5.5: "share × N places along the sorted values; a
  whole number: halfway between that value and the next; otherwise the
  next value up"): 0.5 × 42 439 = 21 219.5 → the 21 220th; 0.25 × 42 439
  = 10 609.75 → the 10 610th, 1.7 °C; 0.75 × 42 439 = 31 829.25 → the
  31 830th, 19.4 °C (rechecked with that rule on the same file, sha256
  `961626c02edd138f`); lowest −27.0 °C on 31 January
  1956; highest 35.4 °C on 13 July 1959; 566 different values;
- bins of 1 °C, a value on an edge to the bin on its right, from −27 to
  36 °C: 63 bins, 62 with days. Days per bin from −27: 1, 0, 5, 3, 7, 2,
  11, 18, 21, 30, 39, 54, 80, 95, 122, 138, 177, 233, 316, 340, 435, 519,
  637, 710, 866, 971, 1242 (−1 to 0), 1857 (0 to 1), **2016** (1 to 2),
  1711, 1501, 1244, 1133, 1021, 1048, 1035, 1008, **997** (10 to 11),
  **961** (11 to 12, the lowest of the dip), 997, 1046, 1137, 1207, 1346,
  1377, 1446, 1413, **1490** (20 to 21), 1462, 1334, 1140, 1080, 924, 720,
  596, 418, 306, 176, 112, 56, 37, 14, 1 (35 to 36);
- of the 2016 days at 1–2 °C, 1889 (94%) are from November to March; of
  the 1490 days at 20–21 °C, 1369 (92%) are from May to September;
- bins of 10 °C from −30: 29, 774, 6269, 13 574, 11 927, 9470, 396; bins
  of 5 °C: 8329 at 0–5, 5245, 5138 at 10–15, 6789 at 15–20, 6506; bins of
  2 °C: 3873 at 0–2, 2952 at 20–22;
- between 0.0 and 2.0 °C all 21 tenths occur, so 20 of 41 bins of 0.05 °C
  are empty; 58% of all values end in an even tenth; in 1900–1920, 90%,
  and in 1905–1910 every value does (the record was then kept in steps of
  0.2 °C);
- four bands: below 0 °C 7072 days (16.7%), 0 to 10 °C 13 574 (32.0%),
  10 to 20 °C 11 927 (28.1%), 20 °C and above 9866 (23.2%); 396 days of
  30 °C or more, 29 below −20 °C;
- the two values with the flag `X`: 168.0 °C on 10 July 1904 and 198.0 °C
  on 27 August 1911; the flagged values run from −22.6 to 198.0 °C;
- ten default bins (NumPy's rule, which Matplotlib's `hist` uses: equal
  widths from the lowest to the highest value, an edge value to the right)
  on all 42 719 values: −27.0 to 198.0 °C, 22.5 °C wide: 3078, 26 856,
  12 783, 0, 0, 0, 0, 0, 1, 1. On the 42 439 unflagged: −27.0 to 35.4 °C,
  6.24 °C wide: 23, 205, 1067, 3564, 9701, 6591, 6838, 8870, 4945, 635;
- July 2025: `TMAX` on 26 of 31 days (blank on 3, 9, 10, 14, 30), in °C:
  21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3,
  23.3, 26.4, 25.8, 24.9, 25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5,
  23.0, 17.0; sum 642.8; tally in bins of 1 °C: 17–18: 1, 20–21: 1,
  21–22: 2, 22–23: 2, 23–24: 2, 24–25: 4, 25–26: 6, 26–27: 3, 27–28: 3,
  28–29: 2;
- years: 86 years have 360 or more measured days, the first 1918, the last
  2009; their yearly means run from 8.0 °C (1980) to 12.5 °C (1934), mean
  10.3 °C. Complete years 2003–2009, in order: mean 10.7, 10.6, 11.0,
  11.3, 11.8, 11.7, 10.8 °C; days below 0 °C ("ice days") 58, 56, 65, 64,
  46, 28, 53; days of 20 °C or more 85, 77, 96, 97, 96, 90, 93; days of
  25 °C or more 32, 20, 32, 36, 40, 24, 19. 2007 has 363 unflagged days
  (two values carry a flag);
- measured days per year since 2010: 241, 266, 242, 238, 247, 239, 260,
  273, 285, 300, 304, 291, 191, 215, 277, and 186 of the 236 days of 2025
  to 24 August. 2015:
  8 ice days in 239 measured days, 41 of the 90 days of January, February
  and December measured. 2022: no value from 30 August to 4 October (36
  days); 29 August 28.1 °C, 5 October 14.2 °C;
- July means of the daily maximum, the five complete Julys 2005–2009:
  24.9, 27.1, 21.6, 22.7, 23.2 °C (27.08 °C = 300.2 K, 21.61 °C = 294.8 K,
  ratio 1.02);
- monthly means, January to December: −2.8, −1.6, 3.2, 11.0, 17.9, 21.2,
  22.9, 22.0, 17.1, 10.2, 3.4, −0.7 °C (days 3560, 3346, 3701, 3601, 3720,
  3580, 3643, 3594, 3352, 3558, 3358, 3426);
- r over all days that have both values: maximum against the maximum of
  the day before 0.96 (41 246 days); maximum against the minimum of the
  day 0.92 (38 901); maximum against precipitation 0.10 (36 578); snow
  depth against the maximum, December to February, −0.26 (2399 days);
- densities (slides 16, 17, Check Yourself 2): 2016 ÷ 42 439 = 0.0475 per
  °C in the bin 1–2 °C; 3873 ÷ 42 439 = 0.0913, ÷ 2 °C = 0.0456 per °C in
  the bin 0–2 °C; 8329 ÷ 42 439 = 0.196, ÷ 5 °C = 0.039 per °C in the bin
  0–5 °C;
- the box of slide 47: the limits at 1.5 box lengths are −24.85 and
  45.95 °C; the last values inside them −24.8 and 35.4 °C; three values
  beyond the lower one: −24.9, −25.0 and −27.0 °C;
- monthly means of the daily maximum in two years, January to December,
  every month complete (slide 27): 1956: −1.8, −9.1, 1.7, 7.1, 17.85,
  24.9, 21.5, 19.8, 16.5, 10.0, −0.3, 0.0 °C; 2008: 0.2, 3.2, 5.1, 13.9,
  16.6, 21.5, 22.75, 22.9, 16.0, 11.8, 4.6, 1.3 °C (17.85 and 22.75 lie
  on a rounding edge and are given with two decimals; December 1956 is
  −0.00, written 0.0);
- ice days per year, 2003 to 2025 (slide 58): 58, 56, 65, 64, 46, 28, 53,
  44, 27, 36, 39, 30, 8, 12, 17, 50, 21, 9, 38, 21, 9, 13, 17; the last
  is 1 January to 24 August 2025, 186 measured days;
- the 62 values with the flag `D` are all of 1914;
- the line of slide 5: the 42 439 values form 1193 runs of consecutive
  measured days; 348 runs are a single day; the longest has 11 399 days.

**The sample of 1500 days** (seeded, written by the data script into
`p07_draws.json`; recipe: `numpy.random.default_rng(7)`, 200 calls of
`rng.choice(42439, 1500, replace=False)` over the unflagged values in
file order; all checked with this recipe):

- draw 1: 52 bins with days, values from −19.8 to 33.1 °C, mean 10.8 °C;
  tallest bins 69 days (1–2 °C), 67 (20–21 °C), 63 (0–1 °C), 59 (18–19);
  35 days at 10–11 °C;
- the bin 1–2 °C in the first ten draws: 69, 69, 74, 69, 90, 77, 63, 55,
  82, 76; in all 200: from 51 to 92, mean 70.6, standard deviation 8.1;
  the whole record predicts 2016 ÷ 42 439 × 1500 = 71.3;
- the bar of draw 1: 69 ± 8.3, from 60.7 to 77.3 days; of the other 199
  draws 140 land inside (70%). (Withdrawn as the reading of the bar on
  22 December 2026: the deck counts the bars that reach the expected
  count, 133 of 200 at 1–2 °C, slides 22 and 23; `spread4`,
  `draws_bar_reaches_running` in `p7.json`. The numbers of this item stay
  true.) Inside after each draw, as the demo counted it until then
  (draw: count, inside so far): 2: 69, 1 of 1; 3: 74, 2 of 2; 4: 69, 3
  of 3; 5: 90, 3 of 4; 6: 77, 4 of 5 (77 ≤ 77.3); 7: 63, 5 of 6; 8: 55, 5
  of 7; 9: 82, 5 of 8; 10: 76, 6 of 9; 11: 73, 7 of 10;
- the expected count at 20–21 °C: 1490 ÷ 42 439 = 0.0351 of the record,
  × 1500 = 52.7 days; draw 1 counts 67, bar 8.2: 67 − 52.7 = 14.3 days,
  14.3 ÷ 8.2 = +1.7 bars with the slide's numbers (1.75 unrounded, the
  value the lower panel plots). It is the farthest of the 37 bins that
  hold 10 days or more in draw 1; the next is 13–14 °C (49 days against
  37.0, +1.7). 26 of the 37 lie within one bar (the bins 16–17, 24–25
  and 18–19 °C stand at 1.00, 1.02 and 1.03 bars, just outside), all 37
  within two;
- the bin 20–21 °C: draw 1 counts 67 ± 8.2; only 39 of the other 199 land
  inside that bar (the first draw was a high one);
- r on the 1500 days of draw 1: 0.96 (1449 days with both values), 0.92
  (1367), 0.09 (1297);
- of the 1500 days of draw 1, 1236 have a maximum, a minimum and a
  precipitation (minimum from −31.7 to 19.6 °C; precipitation 0 on 655
  days, at most 33.2 mm); only 72 have a snow depth too (the file has a
  snow depth on 3889 rows, the first on 4 January 1973).

**Gallery sources, each with a source line on its slide:**

| Slide | Data | Source line |
|--|--|--|
| 38 | income, life expectancy, population of 142 countries, 1952–2007; Rwanda 1992: 23.6 years (checked in the file: 23.599) | Gapminder Foundation, CC BY 4.0 (as in `l07_gapminder.json`) |
| 42 | 87 × 61 heights of Maunga Whau | R's `volcano`, digitised by Ross Ihaka (*verify* the licence line) |
| 45 | life expectancy in 2007 of the 25 countries that the table of slide 38 files under "Americas": from 60.9 years (Haiti) to 80.7 (Canada); 6 at 78 or more (United States 78.2, Cuba 78.3, Chile 78.6, Puerto Rico 78.7, Costa Rica 78.8, Canada 80.7); 3 below 70 (Haiti 60.9, Bolivia 65.6, Trinidad and Tobago 69.8) (checked in the file) | the Gapminder line of slide 38; drawn by the script, no value typed by hand (the 26 "approximate values" of `figures/src/amounts.py` are not used) |
| 46 | median household income by age group, USA 2016 | US Census Bureau, after C. O. Wilke, *Fundamentals of Data Visualization* (*verify* the table) |
| 50 | Anscombe's four tables | F. J. Anscombe, *The American Statistician* 27 (1973) |
| 29 | one approved LHCb figure, chosen by the rule of 4.2 | LHCb collaboration, the paper it comes from, with its licence line (*verify*) |

**The seminar's second file** (not used in the lecture): Old Faithful,
`https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv`,
272 rows, columns `eruptions` (min) and `waiting` (min); waiting: mean
70.9, median 76, standard deviation 13.6, from 43 to 96 min, 51 different
values; bins of 5 min from 40: 1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11,
1; 100 waits below 68 min (mean 54.8) and 172 from 68 min (mean 80.3);
ten default bins are 5.3 min wide; r of the two columns 0.90 (all
checked); the file writes whole minutes, a step of 1 min. Source: W. Härdle, *Smoothing Techniques* (1991), R package
`datasets` (*verify* the licence line to print).

### 1.2 Opening, question, answer

- **Opening object (slide 4):** the 42 439 daily maxima in bins of 1 °C:
  two peaks, at 1–2 °C (2016 days) and at 20–21 °C (1490 days); the mean,
  10.4 °C, lies in the dip (997 days at 10–11 °C).
- **The question (in the note of slide 4, never on a slide):** "**Ask:**
  what does the mean, 10.4 °C, leave out that this figure shows?"
- **The answer (slide 61):** the histogram of slide 4 with every choice
  named: which values (42 439 of 42 719), which bins (1 °C, ten times the
  file's step), which axes (days per 1 °C, from zero), and what the mean
  hides (two peaks, 2016 and 1490 days, with 997 at the mean).
- **Exit object:** a histogram with two peaks and the mean between them.

### 1.3 Handover

- **Receives** (each re-derived here): a table of rows and columns with
  units (the data card, slide 3); counting by key (recall slide 7, the
  bridge slide "A Histogram Counts Values in **Bins**": three values walk
  into their bins); the logarithmic axis (recall slide 30); the median and
  a percentile by sorting (recall slide 47, with the percentile in P6's
  `terms.json` sentence). Three recall slides, the allowed number. Slide 9
  is the deck's one recall block of Python (style guide, "Mathematics"):
  the counting loop of slide 7's notion, already built in a dict; it
  recalls no fourth notion.
- **Hands on:** the shape of a distribution; the quartiles and the box
  plot in their `terms.json` sentences (P8 uses both again, word for word,
  and draws `viz_explainer_box` again with its masses as a recall); an
  error bar to read; points
  against an expected count, and the distance between them counted in
  bars; the logarithmic axis once more.
- **Notes only** (the two allowed `**Say:**` lines; they name the notion
  and no week, no "last week", no lecture number, design 3.1 item 4).
  Slide 3: "**Say:** a file is bytes read as rows, one row per day, each
  column with a unit; today one column of it, counted by value." Slide
  61: "**Say:** the figure that ends today, a histogram with two peaks
  and a mean between them, is where the description of data by numbers
  starts."
- **Lecture page** (lecture titles as links, the notion in brackets; the
  form of every brief). Uses: [Information and Data](lecture_1.md) (a
  table with units); [The Command Line](lecture_3.md) and [Algorithms and
  Data Structures](lecture_6.md) (counting by key); [Inside a
  Computer](lecture_2.md) (the logarithmic axis); [Algorithms and Data
  Structures](lecture_6.md) (the median and a percentile from the sorted
  list). Used later in: [Describing Data and Probability](lecture_8.md)
  (the shape of a distribution; quartiles and the box plot again);
  [Uncertainty of a Measurement](lecture_9.md) (the error bar); [Fitting
  by Gradient Descent](lecture_10.md) (points against a prediction, the
  pull); [A Signal on a Background](lecture_11.md) (a count per bin with
  its bar).

### 1.4 Parts

| Part (section keyword) | Slides | Minutes | Stands alone for a Business School block |
|--|--|--|--|
| Front matter | 1–5 | 8 | with any part |
| A **Histogram** | 6–17 | 22.5 | yes |
| The Parts of a **Figure** (with the machine check and the CERN link) | 18–33 | 33 | yes; slides 20–25 and 29 (the error bar, the expected count, the pull, their assembly, the LHCb plot) are the physics-specific run and fold together; 26–28 and 30–33 stand without them |
| Channels and **Charts** | 34–52 | 35 | yes |
| Misleading and **Honest** | 53–62 | 18 | yes |

62 slides, 116.5 min by the notes, timed by the course's one convention
(7.1). The last part is the lightest; after the last new notion with a
formula (the lie factor, slide 55) there are 10 min. Skip list, first to
go first: slide 42 (`TurningSurface`, 3 min), slide 46 (income by age,
1.5), slide 28 (label size, 1), slide 59 (the line through the gap, 1.5):
109.5 min without them. Anscombe's tables (slide 50) are not
on the list: they are the check of r. No clips.

### 1.5 Reuse

40 of the 62 slides adapt 2026 slides (about 50 of them; several
bad-then-honest pairs become one slide with a click); 22 are new. Every
weather figure is redrawn from hours of the generated log to days of the
real record.

- **Kept, redrawn on the daily maxima:** "The Same Hours Counted in Bins
  of 1 °C", "Every Hour from 2016 to 2025", "A Histogram Counts Values in
  Bins", "The Range and the Bin Width", "Drag the Bin Width…", "The Parts
  of a Figure" with its three explainers (titles without formulas; the
  explainers now come before the assembly), "Axis Labels with Units", "Axis
  Labels: Size", "A Legend Without Samples", "The Logarithmic Scale",
  "Three Ways to Draw a Distribution" (the violin as a mirrored
  histogram), "Bars That Do Not Start at Zero" with "The Same Bars from
  Zero" (one slide), "Tufte's Lie Factor", the frost-hours circles, the
  running total, "A Line Through Missing Data", "Every Choice in the Two
  Figures", the Recap.
- **Kept as they are (in-plot titles removed, placed with `fig-fill`):**
  "The Visual Channels", "The Palette Follows the Kind of Variable", "Red
  and Green, Simulated", "Median Income by Age Group", "Anscombe's
  Quartet", "Which Chart for Which Question", the bubble chart and Maunga
  Whau.
- **Kept, rebuilt from a file:** "The Ranking of Visual Channels" (the
  table corrected to the six groups of the paper); the three
  life-expectancy slides (merged; the 26 hand-typed values of
  `figures/src/amounts.py` are replaced by 25 rows of the Gapminder table
  the deck already shows).
- **To the seminar:** "Figure, Axes, Artists", "Plot Every Hour:
  `ax.plot`", the two `ax.hist` slides, "Saving a Figure", the reference
  section "In Matplotlib".
- **To For the Curious (5.2):** `MonthHistograms`, `SmoothingWindow`, two
  y-axes or two panels, years drawn as equal steps, small multiples,
  hexagonal bins, Nightingale and Minard, the smooth density, the pie in
  perspective, "A Window Chosen for Its Story", and from "Beyond Two
  Axes" the four-variable scatter (`TurningScatter`) and the parallel
  coordinates, both ported to the deck's days.
- **Parked** (`lectures/content/parked/`): the Titanic bin-width and
  density slides, stacked and 3D bars, proportions and pies, the pair
  plot, overlapping points, the slopegraph, data-ink, colour to highlight,
  title as the finding, annotations, the reference line, the rest of
  "Beyond Two Axes" (the static surface, contours, 3D planes, ten panels),
  CERN's accelerators, the corner plot (its file, the D⁰ candidates, is
  P11's). "Error Bars: a Mean ± Its Standard Error" and "How Far a Fitted
  Line Could Move" are not parked: their notions belong to P9 and P10.
- **Dropped:** every figure of the generated weather log; the school pass
  rates of `AxisStartBars`; the hand-typed life expectancies; the D⁰
  figures of the anatomy (the D⁰ file is P11's; here the parts are shown
  on the deck's own days, and LHCb appears as the CERN link).

### 1.6 Decisions (differences from the design's week table)

1. **`TMAX` starts in 1900, not 1881,** and since 2010 a sixth to a half
   of each year's days have no `TMAX`. The deck says so on the data card
   and uses it (slides 5, 58, 59). Every count per year uses the complete
   years 2003–2009.
2. **The ten default bins hold 3078, 26 856 and 12 783 days,** not 3142,
   26 963 and 12 612: the design's numbers count an edge value into the
   bin on its left (64 values at −4.5 °C, 171 at 18.0 °C); Matplotlib
   counts it to the right.
3. **The machine check sits at the end of the second part** (minutes
   55.5–63.5), not in the first: the form asks for minutes 50–80 (design
   6.1, row 10), and its three checks use the logarithmic axis and the
   axis labels taught just before it. It has the two slides of design 6.1
   row 10: the machine's answer beside the hand-made histogram (slide 32,
   at minute 55.5) and `<MachineCheck part="check">` (slide 33), where the
   checking numbers exist, 53 min before the end. Here the two slides are
   adjacent because the hand number of slide 4 cannot be checked against
   the machine before the logarithmic axis (slide 30) exists.
4. **`AxisStartBars` shows counts, not July means.** A temperature in °C
   has no zero that means "none", so a bar from 0 °C and the ratio 27.1 ÷
   21.6 mean nothing (in kelvin the ratio is 1.02). The bars are the days
   of 20 °C or more in 2005–2009 (96, 97, 96, 90, 93). The five July means
   are drawn in the third part, as a choice of chart (slide 44: bars from
   0 °C, then dots), before any bar is cut.
5. **The error bar, the expected count and the pull are shown on the
   deck's own days:** 1500 days drawn at random as points with bars, and
   beside them what all 42 439 days predict for 1500, one expected count
   per bin, drawn as a step line. No second data set, no fit, no χ². The
   2026 anatomy on the D⁰ peak is replaced. The slides do not call the
   step line "the curve": in P10 and P11 a curve is a fitted function.
6. **Each part is explained before the assembly names it.** The second
   part runs: the sample (19), the count repeated (20), the error bar
   (21, 22), the expected count (23), the pull (24), and only then "The
   Parts of a Figure" (25), which adds nothing unexplained except the
   words axis, tick, label and legend; those get their slides next
   (26–28).
7. **`PaletteHeatmap`'s real grid** is the mean daily maximum of each week
   of each year, 1921–2009 (the years with the fewest gaps).
8. **One new misleading-then-honest pair** beyond 2026 in the last part: a
   count from years with days missing (slide 58). The pairs on a cut axis,
   radius for area, a running total and a line through a gap stay, on real
   days; perspective (the pie) and the picked window move to For the
   Curious, so that the last part holds 10 min after the lie factor.
9. **"Pull" is said here and defined in P10's words;** `terms.json` lists
   it with P10 as the week of its ladder and P7 as "read". Slide 24 says
   once that the pull here is measured against a prediction from the whole
   record; in P10 it is measured against a fit.
10. **Every formula starts from the deck's number.** Each `FormulaSteps`
    pushes a number through first, one operation per click, and ends on
    the word formula as its summary line (slides 16, 21, 23, 24, 37, 55).
    The number steps keep ÷ (running arithmetic); the step that defines
    the quantity is a stacked fraction (style guide section 5; the bar was
    laddered in P1 as "26 ÷ 31, the same as 26 over 31"). Slide 16
    defines two quantities, share and density, each on its own step.
11. **The life expectancies come from the Gapminder table of slide 38**
    (2007, the 25 countries it files under "Americas"), drawn by a script.
    No value on a slide is typed by hand.
12. **Percentages and thousands follow the one rule of style guide
    section 5,** settled by the cross-course fix of 17 Dec 2026 and
    enforced by `check-style.mjs` and `fmt.js`: no space before % (94%,
    70%, −40%); a thin space from five digits upward (42 439, 13 574);
    four-digit numbers closed (2016, 8329), except in a table column that
    mixes four- and five-digit numbers, where every number gets it (the
    one table that may, slide 32's "By hand | The machine", once the real
    run's numbers are in: 3078 beside 26 856 is then written "3 078"). The
    demos' readouts get the rule from `fmt.js`.
13. **Python on a slide only as the style guide's section "Mathematics"
    allows.** A number goes through `FormulaSteps`; the one runner block,
    slide 9, is the deck's one recall block: a loop already built (the
    count by key in a dict), shown on the deck's 26 values. Matplotlib
    stays off the slides (the machine's code is on the lecture page).
14. **One definition each of percentile, quartile and box plot,** from
    `terms.json`, word for word: percentile (P6's sentence, recalled on
    slide 47), quartiles "the 25th and 75th percentiles" (defined here
    first), box plot (defined here first, the sentence of slide 47, which
    P8 repeats). The numbers come from P6's rule (1.1). The 2026 wording
    "the middles of the two halves" is dropped.

## 2. The main path, slide by slide

Forms: `default` unless said; `class: fill` with `fig-fill` for every
figure; cards `card card-primary pad-compact`; captions one `note-text`
line; corner tags Quick check, Demo, With the room, Machine check, CERN.
No slide carries more than 25 words of prose. No symbol is introduced:
"square root", "density", "expected count", "pull" and "lie factor" are
words; ± and r are read. Word formulas are stepped with `FormulaSteps`
(words as `\text{…}`), one operation per click: the deck's number first,
the word formula last, as the summary line. Operators only from the
course's one `FormulaSteps` subset: `\div`, `\frac`, `\times`, `\approx`,
`\leftarrow`, `|`, `e^{}`, `%`. ± and the root sign are not in it, so ±
stands only in captions, notes and readouts, and slide 21 writes the
bar's two ends out.

Division, three forms (style guide section 5, checked by
`check-style.mjs`): the step of a `FormulaSteps` that defines a quantity
is a stacked fraction, read aloud "over" (density, share, expected count,
pull, lie factor); ÷ in running arithmetic, in number steps, captions,
tables, quick checks and notes; "/" on a slide only inside code (slide
9's `//`) and file paths. Toggle labels carry no slash: the buttons read
"linear" and "log", "counts" and "density".

Numbers on slides, pages and figures: U+2212 for every minus; a thin space
(U+2009) from five digits upward (42 439, 51 041, 13 574), four-digit
numbers closed (2016, 8329) except in a table column that mixes the two;
no space before % (decision 12). This brief types a plain space in
thousands so that its numbers can be searched; the builder does not copy
it. `fmt.js` (demos) and `style.py` (figures) write the thin space; in
slide text it is typed.

**The ladders** (each rung a slide, in order):

| Notion | Picture | Words | Number pushed through | Check |
|--|--|--|--|--|
| Bin | 7 (three values walk) | 7 | 8 (26 days), 9 (code), 10 (2016 days) | 11 |
| Bin width | 12 (demo) | 13 | 13 (21 values, 41 bins, 20 empty) | 14 |
| Density | 15 (two heights) | 16 | 16 (0.0475 and 0.0456 per °C) | 17, and the demo's density switch |
| Error bar on a count (slide numbers of the deck since 22 December 2026) | 21 (demo), 22 (the spread of 200 counts in four bins) | 23 | 23 (69 − 8.3 to 69 + 8.3) | 23 (133 of 200 bars reach 71.3), 24 |
| Quartile, box plot | 47 (the box built on the sorted values) | 47 (the `terms.json` sentences) | 47 (the 10 610th and 31 830th values: 1.7, 19.4 °C) | 48 |
| An expected count and a pull | 23, 24 | 23, 24 | 23 (52.7 days), 24 (+1.7 bars) | 24 (26 of 37 within one bar); 25 names the parts |
| Square root, in words | 21 | 21 | 21 (8.3 × 8.3 = 69), 37 (1.41 × 1.41 = 2.0) | 22, 56 |
| Logarithmic axis (recalled) | 30 | 30 | 30 (1, 14, 112, 2016 days) | 31 |
| r, read | 49 (four panels) | 49 | 49 (0.96, 0.92, 0.09, −0.26) | 50 (0.82 four times) |
| Lie factor | 54 | 55 | 55 (45, then 1.0) | 56, 57, 60 |

### Front matter (8 min)

**1. Cover** · `layout: cover` · L07 cover, without the badge and the
"Inspired by" line · (~1 min)
Note: **Say:** one column of one file, drawn until its shape and its
faults can be read.

**2. Quote** · `layout: quote` · L07 · (~0.5 min)
"The greatest value of a picture is when it forces us to notice what we
never expected to see." John W. Tukey, *Exploratory Data Analysis* (1977)
(*verify* the wording).

**3. The Data: Daily Maximum Temperatures of **Vilnius**** · `<DataCard
id="ghcn-vilnius">` · NEW · (~3 min)
The common rows of the shared entry (maker, address, licence with "no
licence named; not CC0", 6.1 MB, the mark) and P7's per-deck fields: the
columns used and the row of 13 July 1959 verbatim. Numbers: 51 041
rows, `TMAX` on 42 719, 280 with a letter, 42 439 used. Note: the
**Say:** line of 1.3; then: `  354` is tenths, 35.4 °C; an empty field is
the file's mark for "not measured". **If asked:** `I` failed a consistency
check (for example a maximum below the day's minimum), `D` a duplicate
check (62 days, all of 1914; checked), `N` a zero where none is plausible, `X` a bounds
check.

**4. 42 439 Daily Maxima in Bins of 1 **°C**** · `class: fill` · L07 "The
Same Hours Counted in Bins of 1 °C" · opening · (~2 min)
Figure `viz_maxima_hist_1c`: the histogram from −27 to 36 °C, y "days per
1 °C" from zero, a thin line at the mean. One caption, which carries the
recall line of the mean: "Mean, the 42 439 values added up ÷ 42 439:
10.4 °C · 1–2 °C: 2016 days · 10–11 °C: 997 · 20–21 °C: 1490".
Note: the **Ask:** of 1.2. **Say:** a bar per degree, as tall as its days;
the mean lies in the dip. 94% of the days of the cold peak are from
November to March, 92% of the warm peak from May to September.

**5. Every Daily Maximum at Its **Date**** · `class: fill` · L07 "Every
Hour from 2016 to 2025" · (~1.5 min)
Figure `viz_maxima_series`: the 42 439 values on a time axis, 1900–2025,
as one thin line that joins each day to the next and is left open wherever
a day has no value; a day with no measured neighbour shows as a dot (3.9).
Caption: "Lowest −27.0 °C, 31 January 1956 · highest 35.4 °C,
13 July 1959 · no values in 1916–1917". Note: **Say:** the yearly cycle,
more than a hundred times; the white stripe of 1916–1917; from 2010 the
line is broken more and more often: 191 to 304 measured days a year. **Ask:** what does this figure show that
the histogram does not, and the other way round?

### Section 1 · A Histogram (22.5 min)

**6. `# A **Histogram**`** · `layout: section` · (~0.5 min)
One line: "Values counted in bins of equal width."

**7. A Histogram Counts Values in **Bins**** · `class: fill` · L07 title,
NEW content · bridge slide; recall slide 1 of 3 · (~2 min)
Drawing `viz_explainer_bin` (from `explainers.py`, the one picture of the
notion): the first three maxima of July 2025, 21.8, 27.3 and 22.9 °C,
dropping into the bins 21–22, 27–28 and 22–23 °C on a temperature axis.
Caption: "A bin: an interval of values, here 1 °C wide. A value on an edge
goes to the bin on its right." Note: **Say:** counting by key, with the
bin as the key: the key of 21.8 is "21 to 22". **If asked:** 22.0 goes to
22–23.

**8. The 26 Maxima of July 2025 Walk into Their **Bins**** · `class:
demo` · NEW · (~3 min)
`<TallyByKey mode="bins" src="data/p07_july2025.json" :width="1"
:start="1" class="fig-fill" />`, opening with 1 July (21.8 °C) already in
its bin, as slide 7 left it. Caption: "31 days, 26 values: 3, 9, 10, 14
and 30 July are empty fields." Note: **Do:** three presses: "next row"
twice (27.3, then 3 July, which has no value and walks nowhere); "all
rows":
17–18: 1, 20–21: 1, 21–22: 2, 22–23: 2, 23–24: 2, 24–25: 4, 25–26: 6,
26–27: 3, 27–28: 3, 28–29: 2. **Say:** the stacks are the histogram; the
fullest bin, 25–26 °C, holds 6 days. **Ask:** which bins between 17 and
29 °C stay empty? 18–19 and 19–20.

**9. The Same Tally in Python: a dict of **Counts**** · default, runner ·
NEW · the deck's one recall block (style guide, "Mathematics": a loop
already built, counting by key in a dict) · (~2 min)
One runner block, full width, plain Python:

```py
maxima = [21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3, 23.3,
          26.4, 25.8, 24.9, 25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5, 23.0, 17.0]
counts = {}
for t in maxima:
    left = int(t // 1)                 # 21.8 -> 21, the bin 21 to 22
    counts[left] = counts.get(left, 0) + 1
print(sorted(counts.items()))
# [(17, 1), (20, 1), (21, 2), (22, 2), (23, 2), (24, 4), (25, 6), (26, 3), (27, 3), (28, 2)]
```

Note: **Do:** press ▶; change `// 1` to `// 2` and `int(t // 2) * 2`:
bins of 2 °C, 16: 1, 20: 3, 22: 4, 24: 10, 26: 6, 28: 2. **Say:** the key
is the left edge of the bin. **If asked:** `//` rounds down, so −0.3 goes
to the bin −1 to 0.

**10. Reading One Bar: 2016 Days at 1 to 2 **°C**** · `class: fill`,
`grid-side` · L07 "The Temperatures as a Histogram" (the figure, not the
code) · (~2 min)
Figure `viz_maxima_one_bar`: the histogram of slide 4, the bar 1–2 °C in
the accent colour, its height read on the y axis. Card: "x: daily maximum
(°C)" / "y: days per 1 °C" / "63 bins from −27 to 36 °C; one is empty".
Note: **Say:** the same loop over 42 439 values; a bar's height is the
count of its bin; the y label names the bin width, because a count means
nothing without it. **If asked:** the empty bin is −26 to −25 °C.

**11. Days from 20 to 22 **°C**** · `<QuickCheck>` · NEW · (~1 min)
Task: "The bins 20–21 and 21–22 °C hold 1490 and 1462 days. How many days
had a maximum from 20 up to 22 °C?" Answer on the click: 1490 + 1462 =
2952. Note: **Say:** bins add; that is what a wider bin does.

**12. The Bin Width from 10 °C Down to 0.05 **°C**** · `class: demo` ·
L07 "Drag the Bin Width from 10 °C to 0.05 °C" · (~4 min: four presses,
since 22 December 2026)
`<BinWidthExplorer :bin="10" src="data/p07_hist.json" class="fig-fill"
/>`. Caption: "10 °C: one hump · 5 °C: two · 1 °C: 2016 and 1490 days ·
0.05 °C from 0 to 2 °C: a comb". Note: **Do:** opening at 10 °C: 13 574 days at 0–10,
one hump; then four presses: 5 °C: 8329 at 0–5 and 6789 at 15–20 with
5138 between; 1 °C; 0.05 °C: 683 of 1249 bins empty, yet the bars merge
on the whole range; "0 to 2 °C": the comb, 20 of 41 bins empty (slide 13
explains it on a figure of the same range). **Ask:** at which
width do two peaks first show? At 5 °C. **Say:** too wide hides the shape; too
narrow shows the file's step.

**13. Why Every Other Bin Is Empty at 0.05 **°C**** · `class: fill`,
`grid-side` · L07 "The Range and the Bin Width" · (~2 min)
Figure `viz_maxima_comb`: 0 to 2 °C in bins of 0.05 °C. Card: "The file
writes tenths: 0.0, 0.1, …, 2.0" / "21 values, 41 bins, 20 empty" / "Bin
width: wider than the file's step, narrow enough for the shape". Note:
**Say:** a bin narrower than the step of the file shows how the values
were written down, not the temperatures. 1 °C is ten steps. **If asked:**
at 0.1 °C the bars alternate, tall and short: 58% of the values end in an
even tenth, and from 1905 to 1910 all do (For the Curious).

**14. The Width of Ten Bins from −27.0 to 35.4 **°C**** · `<QuickCheck>`
· NEW · (~1 min)
Task: "A plotting library cuts the range from the lowest value, −27.0 °C,
to the highest, 35.4 °C, into ten equal bins. How wide is one?" Answer:
(35.4 − (−27.0)) ÷ 10 = 62.4 ÷ 10 = 6.24 °C. Note: **Say:** a width nobody
chose: the library's default.

**15. The Same Days in Bins of 1 °C and of 2 **°C**** · `class: fill` ·
NEW · density, the picture · (~1.5 min)
Figure `viz_maxima_bin2`: two panels with their own count axes, bins of
1 °C (tallest 2016) and of 2 °C (tallest 3873, at 0–2 °C). Caption:
"Tallest bars: 2016 days per 1 °C · 3873 days per 2 °C. The heights
cannot be compared." Note: **Ask:**
did the cold peak get taller? No: each bar now holds two old bars, 1857 +
2016.

**16. Density: the Share of Days per **°C**** · default · NEW (the term
from L07 "Density: a Smoothed Histogram") · density, words and number ·
(~3 min)
`FormulaSteps`, one step per click, the number first:
1. share of the days in the bin 1–2 °C: 2016 ÷ 42 439 = 0.0475 (4.75% of
   the days)
2. per °C of bin width: 0.0475 ÷ 1 °C = 0.0475 per °C
3. the bin 0–2 °C: 3873 ÷ 42 439 = 0.0913; 0.0913 ÷ 2 °C = 0.0456 per °C
4. share = \frac{\text{days in the bin}}{\text{all days}}
5. density = \frac{\text{share}}{\text{bin width}}

No caption: steps 4 and 5 are the summary lines, stacked fractions read
"over". Note: **Say:** first the share of the days, then per degree, so
that a wider bin is not taller for being wider. Step 4: the share, days
in the bin over all days, as in steps 1 and 3; step 5: that share over
the bin width. **Ask:** before step 3: what will the bin of 2 °C give?
About the same.

**17. As Densities the Two Histograms **Agree**** · `class: fill` · NEW ·
density, the check · (~1.5 min)
Figure `viz_maxima_density`: the outlines of slide 15 on one axis,
"density (per °C)". Caption: "Width × height of all bars, added up: 1 for
both." Note: **Do:** (optional, not in the minutes; first to go when
behind) return to the demo of slide 12 and press "density": the outline
keeps its height while the width changes. **Say:** density is
what lets two histograms with different bins, or of different files, be
laid over each other. **If asked:** a smooth density curve replaces each
value by a small bump and adds the bumps (For the Curious).

### Section 2 · The Parts of a Figure (33 min)

Order: each part is explained on its own slide (20–24) before the assembly
(25) names it; axis labels, the legend and the label size follow (26–28).

**18. `# The Parts of a **Figure**`** · `layout: section` · L07
"Mechanics of a Figure" · (~0.5 min)
One line: "What each mark on a plot stands for."

**19. 1500 Days Drawn at Random from the **Record**** · `class: fill` ·
NEW · (~1.5 min)
Figure `viz_maxima_sample`: the histogram of draw 1 in bins of 1 °C.
Caption: "1500 of the 42 439 days: 69 at 1–2 °C, 67 at 20–21 °C, 35 at
10–11 °C." (checked, 1.1) Note: **Say:** a measurement is usually a
sample, not the whole; here the whole is known, so the sample can be
judged against it.
The two peaks are still there, with a ragged edge. **Ask:** would another
1500 days give 69 again?

**20. The Count of One Bin in 200 **Draws**** · `class: demo` · NEW ·
error bar, the picture · (~4 min: four presses)
`<CountAgain src="data/p07_draws.json" :bin="1" class="fig-fill" />`,
opening with the band off (3.4): the draw as a plain histogram, the counts
of the bin as dots. Caption: "Each draw: 1500 days. The bin 1–2 °C: 69,
69, 74, 69, 90, 77, …" Note: **Do:** "draw again" three times: 69, 74,
69; then "200 draws": the counts run from 51 to 92, mean 70.6.
**Ask:** before "200 draws": how far from 69 will most counts land?
**Say:** the count is a measurement, and it scatters from one draw to the
next.

**21. An Error Bar on a **Count**** · `class: fill`, `grid-side` · L07
"An Error Bar on a Count: ± √n" · error bar, words and number · (~2.5 min)
Left, `FormulaSteps` (no ± and no root sign: neither is in the shared
subset):
1. the square root of 69: 8.3 (8.3 × 8.3 = 69)
2. from 69 − 8.3 = 60.7 to 69 + 8.3 = 77.3 days
3. bar = the square root of the count, drawn from count − bar to count +
   bar

Right, figure `viz_maxima_repeats`: the 200 counts as dots on the count
axis, the bar of draw 1 as a band with the label "error bar of draw 1".
(Superseded on 22 December 2026; the deck holds. This is now slide 23,
after the new slide 22, which gives the reason for the square root. Its
figure: the first ten draws, each count with its bar, against the
expected 71.3. Caption: "Of all 200 draws, 133 bars reach 71.3. In four
bins: 132 to 149 of 200, about two in three." Note: **Say:** the root of
the count stands in for the root of the expected count, 8.3 for 8.4; the
bar says how far away the expected count may well be: about two bars in
three reach it. **Do:** (optional) back to the demo, "bars" on: 5 of the
first 6 bars reach 71.3; "200 draws": 133 of 200. The earlier caption and
note read the bar as "140 of the other 199 draws land inside it", which
holds for this bin only: at 20–21 °C it is 39 of 199.)

**22. The Bar of a Bin with 36 **Days**** · `<QuickCheck>` · NEW ·
(~1 min)
Task: "A bin holds 36 days. From where to where does its error bar run?"
Answer: 6 × 6 = 36, so 36 ± 6: from 30 to 42 days. Note: **Say:** four
times the days, twice the bar: 144 ± 12.

**23. The Expected Count: What All 42 439 Days Predict for **1500**** ·
`class: fill`, `grid-side` · L07 "The Fitted Curve…", without the fit and
without χ² · (~2 min)
Left, `FormulaSteps`:
1. share of the record in the bin 20–21 °C: 1490 ÷ 42 439 = 0.0351
2. of 1500 days: 0.0351 × 1500 = 52.7 days
3. expected count = \frac{\text{days of the bin in the whole record}}{\text{all days}} \times 1500

Right, figure `viz_maxima_expected`: the points with their bars and the
expected counts as a step line, one step per bin; a name at each ("1500
days", "expected from all 42 439 days"), no legend box. Note: **Say:** the
step line is a prediction for every bin: the count expected in 1500 days
that follow the whole record. A prediction can also come from a formula;
it is then drawn as a smooth curve. **Ask:** the point at 20–21 °C is 67.
Is that far from 52.7?

**24. A Pull: the Distance from the Expected Count, in **Bars**** ·
`class: fill`, `grid-side` · L07 "A Pull…", without χ²/ndf · (~2.5 min)
Left, `FormulaSteps`:
1. distance: 67 − 52.7 = 14.3 days
2. in bars of 8.2 days: 14.3 ÷ 8.2 = +1.7 bars
3. pull = \frac{\text{count} − \text{expected count}}{\text{bar}}

Right, figure `viz_maxima_pull`: the plot of slide 23 with a lower panel,
"distance from the expected count (bars)", the bin 20–21 °C marked.
Caption: "37 bins of 10 days or more: 26 within one bar, all 37 within
two. This one is the farthest." Note: **Say:** a distance in days says
little: 14 days is much for a bin of 36 and little for a bin of 2016.
Counted in bars the bins can be compared: 26 of the 37 lie within one bar,
all 37 within two. The pull here is measured against a prediction from the
whole record. **Ask:** what would a point ten bars away say? That the
prediction, the bar or the value is wrong.

**25. The Parts of a Figure** (title in the frontmatter only) · `class:
fill`, seven stacked stages on clicks · L07 "The Parts of a Figure",
redrawn · the assembly · (~3 min)
Figures `viz_maxima_anatomy_stage1` … `7`: (1) the counts of slide 19 as
points; (2) the error bar of slide 21 through each point; (3) the expected
count of slide 23 as a step line; (4) axis labels with units, ticks;
(5) the legend: "1500 days", "expected from all days"; (6) the lower panel
of slide 24; (7) the names of the parts: axis, tick, label, legend, point,
error bar, expected count, lower panel. Note: **Do:** six clicks, naming
what each adds; the bar, the step line and the lower panel are those of
the last four slides. **Say:** each part answers a reader's question: what
was measured, in which unit, how sure, compared with what, and does it
agree.

**26. Axis Labels: Quantity and **Unit**** · `class: fill`, `grid-2`,
"Before:" and "After:" on a click · L07 "Axis Labels with Units" ·
(~1 min)
Figures `viz_maxima_labels_before` (axes called `TMAX` and `count`, ticks
−270 … 354) and `viz_maxima_labels_after` ("daily maximum (°C)", "days
per 1 °C"). Note: **Ask:** before the click: in which unit is the left
axis? Tenths of a degree; nothing on the plot says so. **Say:** a label
names the quantity and, in brackets, its unit.

**27. A Name at Each Line in Place of a **Legend**** · `class: fill`,
`grid-2` · L07 "A Legend Without Samples" and "Direct Labels", on the
record · (~1 min)
Figures `viz_maxima_legend_before` and `_after`: the monthly means of the
daily maximum in 1956 and in 2008, two lines; left a legend of two names
without samples, right a name at the end of each line. Caption: "February
1956: −9.1 °C · February 2008: 3.2 °C" (checked, 1.1). Note: **Say:** a
legend lists each colour or shape with a sample; with two lines a name at
the line needs no legend. One set of bars needs none either: the axis
labels say it.

**28. Labels Sized for the **Room**** · `class: fill`, `grid-2` · L07
"Axis Labels: Size", redrawn on the histogram of slide 4 · on the skip
list · (~1 min)
Figures `viz_maxima_size_small` and `_room`: the histogram of slide 4
twice, its labels and tick numbers sized for a printed page and for a
slide. Note: **Do:** ask the back row to read the left labels. **Say:**
the same plot; type sized for a page cannot be read from five metres.

**29. The Same Parts on an Approved Plot of **LHCb**** · `class: fill` ·
NEW · CERN link · (~2 min)
One figure of an LHCb paper, chosen on the build day by the rule of 4.2:
measured points with error bars, a prediction (a simulation or a model's
expectation) drawn as a line or as steps, a lower panel that sets the two
against each other (a pull or a ratio), the label "LHCb". No fitted curve
with components: this deck has no fit. Three labels are added on the
slide, outside the published figure, each with a line to its part: "error
bar", "prediction", "lower panel: data against prediction". The address
in `note-text`. Note: **Say:** one plain line on what the x axis measures,
written when the figure is chosen (for the candidate of 4.2: "across: how
many charged particles one collision of two protons produced"). The three
parts of the last ten minutes are here: the bar, the prediction, the lower
panel. A plot leaves the collaboration only after its review. **Ask:**
point at the error bar, the prediction, the lower panel. **If asked:**
where the lower panel is a ratio: it divides where ours subtracted; 1
means agreement. Where the label reads "LHCb Preliminary": a result shown
before its paper is reviewed (*verify* the wording against LHCb's rule).

**30. Counts from 1 to 2016 on a Logarithmic **Axis**** · `class: fill` ·
L07 "The Logarithmic Scale", on the record · recall slide 2 of 3 ·
(~2 min)
Figure `viz_maxima_log`: the histogram of slide 4 twice, the count axis
linear and logarithmic (as points, not bars). Caption: "Each mark ten
times the one below: 1, 10, 100, 1000 days. 35–36 °C: 1 day · 34–35 °C:
14 · 31–32 °C: 112." Note: **Say:** on the linear axis every bin beyond
32 °C lies on the floor; on the logarithmic axis the single day of 35.4 °C
can be read. Equal distances are equal factors. **If asked:** points, not
bars: a logarithmic axis has no zero for a bar to stand on.

**31. Two Marks Apart on a Logarithmic **Axis**** · `<QuickCheck>` · NEW
· (~1 min)
Task: "On a logarithmic axis one point sits at the mark 10, another at
the mark 1000. How many times larger is the second count?" Answer: two
tenfold steps: 10 × 10 = 100 times.

**32. An LLM's Histogram of the Daily **Maxima**** · `<MachineCheck>`,
`class: fill` · NEW · machine check, part 1: the machine's answer beside
the hand number (the histogram of slide 4) · (~4 min)
The two-row table "By hand | The machine": what was asked ("Plot the
distribution of the daily maximum temperature."), the tool and version,
the date, whether its code ran. Under it the machine's own figure, drawn
again as SVG from the machine's code (4.1). Expected, to be confirmed by
the real run: ten bins from −27.0 to 198.0 °C; three bars, 3078, 26 856
and 12 783 days. Note: **Ask:** what looks wrong before any number is
checked? **Say:** the axis runs to 198 °C; three bars hold 42 717 of
42 719 values; no unit on the axis.

**33. Three Checks on the Machine's **Histogram**** · `<MachineCheck
part="check">`, a three-row table, one row per click · NEW · machine
check, part 2 · (~4 min)

| Check | Found |
|--|--|
| The range: the lowest and highest value | −27.0 and 198.0 °C; on a logarithmic count axis two bars of 1 day, at 168 and 198 °C |
| The flag column | 280 values carry a letter; both of these carry `X` |
| The bin width against the file's step | 22.5 °C against 0.1 °C; without the flagged values 6.24 °C: 9701 and 8870 days with 6591 between |

Note: **Say:** none of the three checks needs the machine's code: a
printed range, one more column, one division. With bins of 1 °C on the
42 439 values the two peaks of slide 4 return. **If asked:** the full
prompt, the answer and the code are on the lecture page.

### Section 3 · Channels and Charts (35 min)

**34. `# Channels and **Charts**`** · `layout: section` · L07 "Chart
Families" · (~0.5 min)
One line: "Each column of a table takes one channel."

**35. The Visual **Channels**** · `class: fill` · L07 · (~1.5 min)
Figure `viz_aesthetic_mapping_common_aesthetics` (in-plot title removed).
Caption: "The histogram: temperature → position on x, days → the length
of a bar." Note: **Say:** position, length, angle, area, colour, shape,
line width. Every figure is a set of such choices. **Ask:** which channel
could add the month to the histogram? Colour.

**36. How Exactly Each Channel Is **Read**** · default, `table-compact` ·
L07 "The Ranking of Visual Channels", corrected to the paper's six groups
· (~2 min)

| Read most exactly first | On a figure |
|--|--|
| 1 · position on a common scale | bar chart, histogram, scatter plot |
| 2 · position on equal scales that are not aligned | panels side by side |
| 3 · length, direction, angle | a stacked bar's segments, a slope, a pie's wedges |
| 4 · area | bubbles |
| 5 · volume, curvature | 3D bars |
| 6 · shading, colour saturation | heatmap |

No caption. Source line, in the place and type of a figure's source: "W.
S. Cleveland, R. McGill, J. Am. Stat. Assoc. 79 (1984) 531". Note:
**Say:** people judged the same values from each kind of mark. Cleveland
and McGill measured position, length and angle; the rest of the order is
their reasoning, a conjecture, and shading comes last by it. The most
important column goes on the best channel still free. **If asked:** colour
as hue (red, green, blue) is not in their list: it names groups and has no
order.

**37. Circle Area and Radius: 1, 1.41, **2**** · `class: fill`,
`grid-side` · L07 "Ink in Proportion to the Value" · (~2 min)
Drawing `viz_explainer_area`: three circles of radius 1, 1.41 and 2 on
squared paper, areas 1, 2 and 4 times the first. Left, `FormulaSteps`:
1. radius 1: 3.14 × 1 × 1 = 3.14 squares
2. radius 2: 3.14 × 2 × 2 = 12.56 squares, 4 times
3. radius 1.41: 3.14 × 1.41 × 1.41 = 6.24 squares, 2.0 times
4. area = 3.14 × radius × radius

Note: **Say:** the eye reads a circle by its area. 1.41 is the square
root of 2: times itself it gives 2. A value twice as large gets a circle
1.41 times as wide, not twice. **If asked:** 1.41 × 1.41 = 1.99.

**38. Five Columns of 142 Countries as a Bubble **Chart**** · `class:
demo` · L07 · (~3 min)
`<BubbleChart class="fig-fill" />` with the new switch "linear" and "log".
Caption: "x: income per person · y: life expectancy · area: population ·
colour: continent · motion: the year. Gapminder, CC BY 4.0". Note:
**Do:** three presses: play from 1952 (about 20 s); "linear": most
countries pile up at the left edge; "log": each mark ten times the one
before. **Say:** two positions, an area, a colour and motion; the
logarithmic axis again, now across. **If asked:** drag to 1992 and tap
Rwanda: 23.6 years (checked: 23.599 in the file).

**39. The Palette Follows the Kind of **Variable**** · `class: fill`,
`grid-3` · L07 · (~1.5 min)
Figures `viz_color_palette_qualitative`, `_sequential`, `_diverging`.
Labels: "Qualitative: names" / "Sequential: low to high" / "Diverging:
below and above a midpoint". Note: **Say:** a palette is the scale of the
colour channel: names, an amount, or a distance from a midpoint such as
0 °C.

**40. Weekly Means 1921–2009 in Rainbow, Viridis, Diverging and **Grey****
· `class: demo` · L07 "Rainbow and Viridis", on the record · (~3 min)
`<PaletteHeatmap palette="jet" src="data/p07_weekgrid.json"
class="fig-fill" />`: the week of the year across, the year up
(1921–2009), the colour the mean daily maximum of that week. Caption:
"89 years × 52 weeks; a week with fewer than 4 measured days stays
empty." Note: **Do:** start on the rainbow; three presses: viridis, the
diverging palette, greys. **If asked:** tap the week of 8 January 1987,
−16.8 °C, and of 30 July 1963, 32.0 °C. **Ask:** on the rainbow, where are the sharp
edges? In the palette, not in the weeks. **Say:** in viridis and greys
the lightness rises with the value; the diverging palette marks 0 °C.

**41. Red and Green as Seen with **Deuteranopia**** · `class: fill` · L07
"Colour-Vision Deficiency" and "Red and Green, Simulated", merged ·
(~1.5 min)
Figure `viz_pitfalls_of_color_use_red_green_cvd_sim`. Caption: "About 8%
of men and 0.4% of women of European descent have a red–green
colour-vision deficiency (Birch 2012). Add a shape or a label." Note:
**Say:** the figure simulates a strong form; most of the 8% tell some
reds and greens apart poorly, not never. In a room of 40, half of them
men, one or two people. A second channel, a marker shape or a name at the
line, still tells the groups apart.

**42. Maunga Whau as a Surface and as a Contour **Map**** · `class:
demo` · L07 · first on the skip list · (~3 min: two presses)
`<TurningSurface class="fig-fill" />`. Caption: "87 × 61 heights on a
10 m grid, 94 to 195 m. R's `volcano`." Note: **Do:** drag to turn; press
MAP: the same heights flat, lines every 10 m. **Say:** height as a
position in space shows the shape; height as colour and lines lets a
value be read.

**43. Which Chart for Which **Comparison**** · default, `table-compact` ·
L07 "Which Chart for Which Question" · (~1.5 min)

| What is compared | Chart |
|--|--|
| Amounts across categories | bars from zero, dots |
| The distribution of one column | histogram, box plot |
| Two columns, their association | scatter plot |
| A change over time | line on a time axis |
| A value on a grid of two columns | heatmap |

Note: **Say:** what is compared decides the chart.

**44. July Means 2005–2009 as Bars from 0 °C and as **Dots**** · `class:
fill`, `grid-2`, "Before:" and "After:" on a click · NEW · (~1.5 min)
Figures `viz_maxima_july_bars` (the July means of the daily maximum,
2005–2009, as bars from 0 °C: 24.9, 27.1, 21.6, 22.7, 23.2) and
`viz_maxima_july_dots` (the same as dots on an axis from 20 to 28 °C).
Caption: "27.1 ÷ 21.6 = 1.25 · in kelvin (°C + 273.15): 300.2 ÷ 294.8 =
1.02". Note: **Say:** the first row of the table: an amount as bars from
zero, or as dots. 0 °C is where water freezes, not "no temperature", so a
bar from 0 °C has a length without a meaning, and "1.25 times warmer" is
not a statement about the air; on the kelvin scale, whose zero is the
lowest temperature there is, the ratio is 1.02. A dot gives the value a
position and claims no length. **Ask:** the bars of the histogram stand on
zero. Why is that right there? A count has a zero that means none.

**45. Life Expectancy in the 25 Countries of the Americas as Sorted
**Dots**** · `class: fill`, `grid-2`, "Before:" and "After:" on a click ·
L07 "Life Expectancy in Alphabetical Order", "…as Sorted Bars", "The Dot
Plot", merged, redrawn from the Gapminder table of slide 38 · (~1.5 min)
Figures `viz_p07_lifeexp_alpha` (the 25 countries in alphabetical order,
as bars) and `viz_p07_lifeexp_dots` (sorted, as dots), both drawn by the
script from `p07_gapminder.json`: the year 2007, the continent "Americas".
Caption: "2007: from 60.9 years (Haiti) to 80.7 (Canada); 6 countries at
78 or more. Gapminder, CC BY 4.0". Note: **Ask:** before the click: which
countries live longest? The eye visits every row. **Say:** sorted, the
ranking is read at once; dots, because a bar would have to start at zero
and spend its ink on the 60 years every country shares.

**46. Median Income by Age Group, in the Order of **Age**** · `class:
fill`, `grid-2` · L07 · on the skip list · (~1.5 min)
Figures `viz_amounts_income_by_value_bad` and
`viz_amounts_income_by_age_good`. Caption: "USA 2016, thousand dollars:
42 at 15–24, 77 at 45–54, 31 after 75 (*verify*)." Note: **Say:** age
groups have an order of their own; sort by value only when the categories
have none.

**47. A Box Plot: Median, Quartiles, **Whiskers**** · `class: fill` · NEW
(from the note of L07 "Three Ways to Draw a Distribution") · recall slide
3 of 3 (the median and a percentile from the sorted list) · the first
definition of quartile and box plot in the course · (~2.5 min)
Drawing `viz_explainer_box` (the course's one box-plot drawing, in
`explainers.py`, its values passed in; P8 draws it again with its masses
as a recall) on the daily maxima, built on three clicks over the sorted
values, each step by the course's percentile rule (1.1): the 21 220th
value, 10.5 °C (the median; 0.5 × 42 439 = 21 219.5 places); the
10 610th and the 31 830th, 1.7 and 19.4 °C (the quartiles; 0.25 × 42 439
= 10 609.75 and 0.75 × 42 439 = 31 829.25 places), joined as a box;
whiskers to the last value within 1.5 box lengths, −24.8 and 35.4 °C;
three colder days as dots (−24.9, −25.0, −27.0 °C; all checked, 1.1).
Caption, the two `terms.json` sentences word for word (23 words):
"Quartiles: the 25th and 75th percentiles. Box plot: the quartiles as a
box, the median as a line, whiskers within 1.5 box lengths." Note:
**Say:** the recall line of the percentile, P6's `terms.json` sentence
word for word: "a percentile: the value a given share of the way along
the sorted list". Sort the 42 439 values; a quarter of the way along,
10 609.75 places, is not a whole place, so the next value up, the
10 610th: 1.7 °C. The box holds the middle half of the days and is
17.7 °C long. **If asked:** 1.5 box lengths is a convention; the limits
are −24.85 and 45.95 °C; libraries interpolate between neighbours, and
here every rule gives 1.7, 10.5 and 19.4 °C (the neighbours are equal;
`statistics.quantiles`, both methods, checked).

**48. The Box Hides the Two **Peaks**** · `class: fill`, `grid-3` · L07
"Three Ways to Draw a Distribution" · (~1.5 min)
Figures `viz_maxima_box`, `viz_maxima_mirror`, `viz_maxima_strip` (the
strip on the 1500 days of draw 1), the three on one upright temperature
axis. Labels: "Box plot" / "Histogram in bins of 1 °C, with its mirror
image" / "Strip: each day a point". The middle panel is the density
histogram of slide 17 turned upright and mirrored, with its steps left as
they are; no smoothed outline on the main path. Note: **Ask:** which of
the three shows that the days are two seasons? **Say:** the box runs
across both peaks and the dip; five numbers cannot say "two peaks". **If
asked:** the mirrored histogram with a smoothed outline is called a violin
plot (For the Curious).

**49. r: How Near the Points Lie to a Straight **Line**** · `class:
fill` · L07 "Visualising Associations", on the record · (~2.5 min)
Figure `viz_maxima_r_panels`, four scatter plots, a point per day, r and
the number of days printed in each. Panels 1 to 3, on the 1500 days of
draw 1: the maximum against the maximum of the day before, r = 0.96
(1449 days with both values); against the minimum of the day, 0.92
(1367); against the precipitation of the day, 0.09 (1297). Panel 4: snow
depth against the maximum on all 2399 days of December to February that
have both, −0.26. Caption: "r: +1 on a rising line, −1 on a falling one,
near 0 with no line. Panels 1–3: the 1500 drawn days; panel 4: 2399
winter days." Note: **Say:** a scatter plot gives two columns a position
each. r is one number for how near the points lie to a straight line;
today it is read from the panels, not computed. **Ask:** which panel
would let you predict tomorrow?

**50. Anscombe's Four Tables with the Same **r**** · `class: fill` · L07
"Anscombe's Quartet" · the check of r, not on the skip list · (~2 min)
Figure `viz_distributions_i_anscombes_quartet`, shown on a click after
the caption: "Four tables of 11 points: mean of x 9.0, mean of y 7.5,
r = 0.82 in all four." Note: **Do:** read the numbers first. **Ask:**
what do the four tables look like? **Say:** a line with scatter, a curve,
a line with one point off it, ten points at one x and one point that
makes the slope. The number r did not tell them apart; the plot does.

**51. The Yearly Mean of the Daily Maxima on a Time **Axis**** · `class:
fill` · NEW · (~1.5 min)
Figure `viz_maxima_yearly`: the 86 complete years, 1918–2009, as points
joined by a line; a year with fewer than 360 measured days has no point
and breaks the line. Caption: "Coldest 1980: 8.0 °C · warmest 1934:
12.5 °C · mean 10.3 °C". Note: **Say:** a time series: each value at its
date, a line between neighbours, so a change is read as a slope. The line
stops where a year is incomplete. **If asked:** whether these years rise
is a question for a fit, with an uncertainty; not for the eye.

**52. The Chart for Four Shares of the **Days**** · `<QuickCheck>` · NEW
· (~1 min)
Task: "Below 0 °C: 16.7% of the days. 0 to 10 °C: 32.0%. 10 to 20 °C:
28.1%. 20 °C and above: 23.2%. Which chart, and in which order?"
Answer: four bars from zero, in the order of temperature: amounts across
categories that have an order of their own.

### Section 4 · Misleading and Honest (18 min)

**53. `# Misleading and **Honest**`** · `layout: section` · L07
"Misleading Figures" · (~0.5 min)
One line: "Figures whose marks do not follow the numbers."

**54. Days of 20 °C or More on an Axis from 88, Then from **Zero**** ·
`class: room`, `clicks: 2` · L07 "Bars That Do Not Start at Zero" and "The
Same Bars from Zero", one slide, on the record · with the room · (~5 min)
`<AxisStartBars :values="[96, 97, 96, 90, 93]" :labels="['2005', '2006',
'2007', '2008', '2009']" :start="88" :max="88" :top="100"
:stage="$clicks + 1" ylabel="days of 20 °C or more" source="NOAA NCEI,
GHCN-Daily, Vilnius" class="fig-fill" />`. One component draws the three
steps, so the bars stay where they are from step to step: (1) five bars,
2005–2009, the value axis starting at 88, its numbers and the values
hidden, the handle locked; (2) the numbers: 96, 97, 96, 90, 93 days;
(3) the handle free: the axis is dragged from 88 to 0. Caption, from
step 2: "Bars of 2006 and 2008: 4.5 times apart at 88, 1.08 times at 0.
The values: 1.08 times." Note: **Do:** step 1: "How many times more warm
days had 2006 than 2008? Hands up for about the same, for twice, for four
times or more." Count the hands aloud. Step 2: 97 and 90: 1.08 times.
Step 3: drag from 88 to 0 while the room watches the ratio of the two
bars fall from 4.5 to 1.08. **Say:** the bars were 9 and 2 units long;
nobody misread, the figure was drawn to be read that way. A bar is read
by its length, so its axis starts at zero. Expected: most hands on "four
times or more".

**55. Tufte's Lie **Factor**** · default · L07 · (~2.5 min)
`FormulaSteps`:
1. effect in the data, 2008 → 2006: (97 − 90) ÷ 90 = 0.078
2. effect shown, bars from 88: (9 − 2) ÷ 2 = 3.5
3. effect = \frac{\text{change}}{\text{starting value}}
4. 3.5 ÷ 0.078 = 45
5. lie factor = \frac{\text{effect shown}}{\text{effect in the data}}
6. bars from 0: 0.078 ÷ 0.078 = 1.0

Caption: "Tufte (1983): below 0.95 or above 1.05 distorts." Note:
**Say:** one number for how far a figure exaggerates: the change the eye
sees divided by the change in the numbers. **Ask:** what lie factor has a
figure that shows a fall as a rise? A negative one.

**56. Ice Days as Circles Sized by **Radius**** · `class: fill`,
`grid-2`, "Misleading:" and "Honest:" · L07 "Frost Hours as Circles Sized
by Radius" and "The Same Frost Hours as Bars", merged · (~1.5 min)
Figures `viz_maxima_ice_circles` (days with a maximum below 0 °C, 2003 to
2009, radius following the days) and `viz_maxima_ice_bars`. Caption:
"2007: 46 days · 2005: 65 days, 1.41 times · circle area 2.0 times · lie
factor 1.0 ÷ 0.41 = 2.4". Note: **Say:** the circle of 2005 says twice as
many; the numbers say 41% more: slide 37 in use. Where circles are
wanted, the area follows the value.

**57. A Running Total Hides a **Fall**** · `class: fill`, `grid-2` · L07
"A Running Total Hides a Fall" and "Warm Hours Year by Year", merged ·
(~1.5 min)
Figures `viz_maxima_running_total` (days of 25 °C or more, added up since
2003: 32, 52, 84, 120, 160, 184, 203) and `viz_maxima_summer_days` (each
year's own count: 32, 20, 32, 36, 40, 24, 19). Caption: "2007 → 2008:
40 → 24 days, −40% · the total: 160 → 184, +15% · lie factor −0.38".
Note: **Ask:** which year had the fewest hot days? The total cannot say:
it never falls. **Say:** a change from year to year needs each year's own
count.

**58. A Count from Years with Days **Missing**** · `class: fill`,
`grid-2`, "Misleading:" and "Honest:" on a click · NEW · (~1.5 min)
Figures `viz_maxima_ice_all_bad` (ice days per year 2003–2025 as equal
bars: 58, 56, 65, 64, 46, 28, 53, 44, 27, 36, 39, 30, 8, 12, 17, 50, 21,
9, 38, 21, 9, 13, 17) and `viz_maxima_ice_all_good` (the same, the years
with fewer than 360 measured days drawn hollow, their measured days
written under them). In both the last bar is labelled "2025, to
24 August". Caption: "2015: 8 ice days · 239 of 365 days measured · of
January, February and December: 41 of 90". Note: **Ask:** did the ice
days fall from 53 to 8 in six years? **Say:** the data card's last row,
drawn: from 2010 the file has an empty field on many winter days, and a
day without a value cannot be an ice day. The honest figure shows which
bars can be compared: the filled ones.

**59. A Line Drawn Through 36 Days Without a **Value**** · `class: fill`,
`grid-2` · L07 "A Line Through Missing Data", on the record · last on the
skip list · (~1.5 min)
Figures `viz_maxima_gap_bad` and `_good`: the daily maxima from 1 June to
31 October 2022, joined across every empty field, and with the gaps left
open. Caption: "29 August: 28.1 °C · 30 August to 4 October: no value ·
5 October: 14.2 °C". Note: **Ask:** how warm was 15 September 2022 in
Vilnius? The left figure says about 22 °C; nobody measured it. **Say:**
the line on the left is drawn, not measured.

**60. Bars of 50 and 52 on an Axis from **48**** · `<QuickCheck>` · L07
quiz · (~1 min)
Task: "Two bars show 50 and 52. The value axis starts at 48. How many
times longer is the second bar, and what is the lie factor?" Answer: 4 ÷
2 = 2 times; shown (4 − 2) ÷ 2 = 1, in the data (52 − 50) ÷ 50 = 0.04:
25.

**61. The Histogram of the Start, with Its Choices **Stated**** · `class:
fill`, `grid-side` · L07 "Every Choice in the Two Figures" · the answer ·
(~2 min)
Figure `viz_maxima_hist_1c` (slide 4). Card, four lines: "Values: 42 439
of 42 719, the flagged left out" / "Bins: 1 °C, ten steps of the file" /
"Axis: days per 1 °C, from zero" / "Mean 10.4 °C: 997 days; peaks: 2016
and 1490". Note: **Say:** the answer to the opening: the mean leaves out
that there are two kinds of day and few between them; the figure shows it
because each choice was made on a number. The second **Say:** line of
1.3. **Ask:** point at each line: which slide gave it?

**62. **Recap**: You Can Now…** · default · L07 Recap · (~1 min)
The table of 5.1. Note: **Say:** one line per part, each with a number of
today: 2016 days; 69 ± 8.3; r = 0.96; a lie factor of 45.

## 3. Demos

Six demo slides on the main path and one slide with the room that carries
a seventh component (the design's limit for P7 is seven); three more
components in For the Curious. All on the kit of design 6.4 (`DemoFrame`,
`useDemoSync`, `fmt.js`, a `src` prop, no data constants in a component).
Each demo slide is timed by the course's one convention (7.1): 3 min, plus
1 min per predicted press beyond three; the notes plan three presses on
slides 8, 38 and 40 (3 min each), four on slides 12 and 20 (4 min each;
slide 12 since 22 December 2026), two on slide 42 (3 min). Further presses are `**If asked:**` lines. Toggle labels
carry no slash (2, "Division").

### 3.1 With the room: `AxisStartBars` in three steps (slide 54; existing, changed)

A show of hands on a cut axis, then the axis dragged to zero, on one
slide.

- **Props:** those of slide 54; new: `source` (the source line) and
  `stage` (1: axis numbers and values hidden, handle locked; 2: numbers
  shown, handle locked; 3: handle free), bound to the slide's clicks. The
  default school values are removed.
- **Numbers (checked):** at 88 the bars of 2006 and 2008 are 9 and 2
  units long, 4.5 times; the values 97 and 90, 1.08 times; at 0 the bars
  are 1.08 times apart.
- **Lecture page, "For the lecturer":** count the hands aloud before
  step 2; ask one person who said "four times" what they looked at; then
  drag.

- **As built (22 December 2026):** `<AxisStartBars src="p07_warm_days"
  :start="88" :max="88" :top="100" :stage="$clicks + 1" …>` on a slide of
  `class: "fill room"`. The labels and values come from
  `p07_warm_days.json` (2005–2009: 96, 97, 96, 90, 93), no longer from the
  slide. The two bars compared are the longest and the shortest (prop
  `compare` names two others). From step 2 the readout gives "bars, 2006
  ÷ 2008" (4.5 times at 88, 1.08 at 0) and "values, 2006 ÷ 2008" (1.08
  times); the cut baseline and the handle take the warning colour from
  step 2 while the axis starts above 0. The foot line changes with the
  step; at step 1 it is the prop `question`, what the room votes on: "How
  many times more warm days had 2006 than 2008?" (since the check of
  22 December 2026; a question about the lengths of the bars has 4.5
  times as its right answer and shows no misreading).

### 3.2 NEW `TallyByKey`, `mode="bins"` (slide 8; shared with P6; priority 1)

- **Draws:** left, the rows of July 2025 (date and value, an empty value
  shown as an empty cell) arriving one at a time; right, a temperature
  axis from 17 to 29 °C with one box per value stacking on its bin, the
  count above each stack. A row without a value fades without moving.
- **Controls:** "next row", "all rows", "reset". Props: `src`, `mode`
  ("bins"), `width` (1), `unit` ("°C"), `start` (rows placed at the
  opening; 1 on slide 8, so that the first row continues slide 7's
  drawing).
- **Readout:** rows read, values placed, rows without a value (31, 26, 5
  at the end).
- **Numbers (checked):** the tally of 1.1; the fullest bin 25–26 °C, 6
  days.
- **Data:** `p07_july2025.json`: 31 rows, `date`, `tmax` (null for the
  five empty fields).

### 3.3 `BinWidthExplorer` (slide 12; existing, changed)

- **Data:** `p07_hist.json`: `days` 42 439, `mean` 10.44, `k0` −270,
  `counts`: the days at each tenth from −27.0 to 35.4 °C (625 entries).
- **Changes:** the range from the data (−30 to 40 °C; bins start at
  −30 °C, a multiple of every width); the y label "days per bin"; the
  zoom button "0 to 2 °C" kept (since 22 December 2026 the fourth planned
  press: the comb shows only there); a new
  switch with the two buttons "counts" and "density" (density = count ÷
  days ÷ width, y label "density (per °C)"); the kit's chrome and sync.
- **Opening state:** 10 °C, counts.
- **Numbers of the `**Do:**` line (checked):** 10 °C: 13 574 at 0–10; 5 °C:
  8329, 5138, 6789; 1 °C: 2016 and 1490; 0.05 °C on 0–2 °C: 20 of 41 bins
  empty; density at 1 °C: 0.0475 per °C at 1–2 °C.
- **Added 22 December 2026:** a switch "all days" / "a sample of 1500"
  (`p07_hist.json` → `sample.counts`, 625 tenths from `k0`; draw 1 of the
  200), off at the opening. With the sample each bar of the histogram
  carries its error bar, ± the square root of its count (hidden at "all
  days", because slide 12 comes before the error bar). Numbers: 0.5 °C:
  97 bins with days, 38 ± 6.2 at 0.5–1.0; 1 °C: 52, 69 ± 8.3 at 1–2; 5 °C:
  11, 288 ± 17.0 at 0–5; 10 °C: 6, 480 ± 21.9, 441 ± 21.0, 334.

- **As built (22 December 2026):** buttons "10, 5, 2, 1, 0.5, 0.1, 0.05"
  under "bin width, °C"; "counts" / "density"; "all days" / "a sample of
  1500"; "−30 to 40 °C" / "0 to 2 °C"; "reset". A tap on a bar reads that
  bin; without a tap the readout follows the fullest bin. Readout: bins,
  bins with days (and how many are empty), the bin, the days in it (with
  the sample: ± the root), with "density" its density. Bins of 0.1 °C
  and narrower are centred on the tenths. Up to 14 bins carry their
  count. The mean of the days shown is a dashed line.
- **Changed after the check of 22 December 2026:** the readout counts the
  bins from the first one with a day to the last one, of those shown, and
  names that range under the count (1 °C: 63, −27 to 36 °C, 62 with days,
  1 empty; 0.05 °C: 1249, −27 to 35.4 °C, 566 with days, 683 empty,
  `bins005_all` in `p7.json`; on 0 to 2 °C: 41, 20 empty); before, it
  counted every bin of the axis from −30 to 40 °C (70 at 1 °C). The
  instruction line: "Press 5, 1, 0.05, then 0 to 2 °C. Tap a bar for its
  count."

### 3.4 NEW `CountAgain` (slide 21; priority 1; rewritten 22 December 2026)

- **Call:** `<CountAgain src="p07_draws" :bins="[1, 20, 10, 31]" :bin="1"
  :first="1" :bars="false" class="fig-fill mt-sm" />`.
- **Draws:** top, the histogram of the current draw in bins of 1 °C as
  bars, as on slide 19, the chosen bin in the accent colour, the expected
  counts as a thin step line (explained on slide 20). Bottom, a strip on
  one count axis, 0 to 100 days for every bin, so that the spreads can be
  compared: every draw's count as a dot, the expected count as a stroke
  in the accent colour; after 200 draws a bracket over the middle 136.
  With "bars" on: the last ten draws' counts each with ± its square root,
  the bars that do not reach the expected count in coral.
- **Controls:** "draw again", "200 draws", four bin buttons ("1–2 °C",
  "20–21 °C", "10–11 °C", "31–32 °C"), "bars" (a switch, off at the
  opening), "reset" (draw 1, bin 1–2 °C, bars off). A change of bin keeps
  the number of draws. Props: `src`, `bins`, `bin` (left edges), `first`
  (the draw shown at the opening), `bars`.
- **Readout.** Bars off: "draw 6 of 200 · 77 days · expected 71.3 · so far
  69 to 90"; after 200: "200 draws · 51 to 92 · middle 136: 62 to 79, half
  of it 8.5". Bars on: "root of 71.3: 8.4 · bars that reach 71.3: 5 of 6";
  after 200: "133 of 200".
- **Numbers (recomputed 22 December 2026; `spread4`,
  `draws_bar_reaches_running` in `p7.json`).** The middle 136: the sorted
  counts from the 33rd to the 168th. "Reaches": |count − expected| ≤ the
  root of the count.

| Bin | Expected (root) | Draws 1–6 | Reach after 6 | Reach after 200 | Middle 136, half | Lowest, highest |
|--|--|--|--|--|--|--|
| 1–2 °C | 71.3 (8.4) | 69, 69, 74, 69, 90, 77 | 5 | 133 | 62–79, 8.5 | 51, 92 |
| 20–21 °C | 52.7 (7.3) | 67, 59, 67, 56, 45, 59 | 3 | 149 | 46–59, 6.5 | 33, 74 |
| 10–11 °C | 35.2 (5.9) | 35, 38, 22, 35, 29, 24 | 3 | 136 | 29–40, 5.5 | 22, 51 |
| 31–32 °C | 4.0 (2.0) | 7, 5, 6, 3, 5, 3 | 5 | 132 | 2–6, 2.0 | 0, 11 |

- **Data:** `p07_draws.json`: `edges`, `record` (the 63 counts of all
  days), `size`, `draws` (200 × 63 counts). Expected = record ÷ 42 439 ×
  1500. The draws are recorded, not made in the browser, so the notes can
  quote them.

- **As built (22 December 2026), where it differs from the above:** the
  strip of dots stands at the right of the histogram and shares its axis
  of days (0 to 110, the largest count, 92, plus its root), so a dot is at
  the height of its bar; the chosen bin is filled in the text colour and
  the expected counts are the line in the first series colour, as on the
  static slides 19–22; the middle 136 are bracketed in the second series
  colour and the other 64 dots are dimmed. The readout has one line per
  quantity ("draw", "days at 1–2 °C", "expected", "so far", "middle 136",
  "half of it"; with bars "root of 71.3", "bars that reach 71.3").
  `p07_draws.json` also carries `days` and `middle` (136).

### 3.5 `BubbleChart` (slide 38; existing, changed)

Palette to the tokens `--c1` … `--c6`; a new switch with the two buttons
"linear" and "log" for the income axis (prop `scale`, default "log"; linear from 0 to 50 000
US$); kit chrome. Data and the other props as in 2026
(`l07_gapminder.json` copied to `p07_gapminder.json`).

**As built (22 December 2026):** `<BubbleChart scale="log"
src="p07_gapminder" …>`. A slider over the twelve years of the file
(1952 to 2007), "play" (1.8 s a step, about 20 s in all; the window that
pressed it keeps the clock), "linear" / "log", "reset". Only years of the
file are shown; between two of them the bubbles glide. The log axis runs
from 200 to 150 000 US$ (the file: 241 to 113 523); on the linear axis the
readout counts the countries beyond 50 000 US$ (Kuwait until 1977). Five
countries are named (prop `labels`), each where its name is clear of the
others. A tap
on a bubble names it, draws its path and reads life expectancy, income and
population; a tap on a continent's name dims the others. Continents in
the series colours 1, 3, 2, 6, 4. `p07_gapminder.json` also carries
`short` (seven shorter country names).

### 3.6 `PaletteHeatmap` (slide 40; existing, changed)

- **Changes:** the grid's size, axis ticks and labels, the two colour
  ranges and the cell text read from the data file; an empty cell drawn
  in the background colour.
- **Data:** `p07_weekgrid.json`: 89 rows (1921–2009) × 52 columns (weeks
  of 7 days from 1 January; the last one or two days of a year left out);
  a cell is the mean of the week's measured maxima when at least 4 are
  measured, else null: 4582 of 4628 cells filled (checked).
- **Numbers (checked):** coldest 8–14 January 1987, −16.8 °C; then 5–11
  February 1929, −16.4; warmest 30 July–5 August 1963, 32.0 °C; then the
  same week of 1994, 31.8.

- **As built (22 December 2026):** buttons "rainbow", "viridis",
  "diverging", "greys"; "coldest", "warmest" (they pick the week); a tap
  or a drag on the grid picks any week; "reset". Readout: the palette, its
  range (−20 to 35 °C; diverging −35 to 35 °C), "4582 of 4628" weeks with a
  value, the week picked and its mean. The 256 colours of each palette
  and the two ranges are in `p07_weekgrid.json` (`palettes`, `seq`,
  `div`); a colour bar with the range stands at the right.

### 3.7 `TurningSurface` (slide 42)

As it is, with the kit's chrome.

**As built (22 December 2026):** `<TurningSurface src="p07_volcano" …>` on
the kit's `DemoScene3D`. Buttons "surface", "map", "turn", "reset". The
map is the same surface from straight above with the lines of equal
height every 10 m (100 to 190 m, heavier at 100 and 150 m) lying on it;
the lines are in `p07_volcano.json` (`contours`, computed by the data
script with contourpy). South to north runs to the right, east to west
upwards, as R draws the data; the axes are named "north (m)" and "west
(m)". In the map the scene's frame is lower (1.95 times as wide as it is
high), so that the name of the upright axis has room left of the map. The
height is drawn at twice its true scale. The readout: 87 × 61 heights,
lowest 94 m, highest 195 m; in the map also "a line every 10 m" and
"lines 100 to 190 m".

### 3.8 For the Curious or the seminar

- `MonthHistograms`: `p07_month_hist.json`, the daily maxima of each
  month in bins of 1 °C from −30 to 40 °C; means and days per month of
  1.1 (checked).
- `SmoothingWindow`: `p07_daily.json`, the 731 daily maxima of 2008 and
  2009: each day from −12.9 °C (21 December 2009) to 31.0 °C (19 July
  2009); the mean over 21 days from −4.3 to 24.6 °C, over 61 days from
  −1.9 to 23.2 °C (checked).
- `TurningScatter` (For the Curious 12; existing, changed): a `src` prop,
  axis labels and units from the data file, the kit's sync.
  `p07_scatter4.json`: the 1236 days of draw 1 that have a maximum, a
  minimum and a precipitation (checked): x the maximum, y the minimum
  (−31.7 to 19.6 °C), z the precipitation (0 on 655 days, at most
  33.2 mm), the colour the month. Three positions and a colour: four
  columns of each day.

**As built (22 December 2026).** `MonthHistograms`: a slider of the month,
"play" (1.2 s a month, January to December), "reset"; the month's
histogram over the outline of all days ÷ 12; readout: the month, its mean,
its days, its fullest bin (January 0 to 1 °C with 392 days, July 21 to
22 °C with 352). `TurningScatter` on `DemoScene3D`: views "above"
(maximum against minimum), "front" (maximum against precipitation),
"side" (in a flat view the axis seen end-on is not drawn); "months" keeps
one season in colour (Dec–Feb 291, Mar–May
329, Jun–Aug 287, Sep–Nov 329 days); "turn", "reset"; a key of the twelve
month colours; the axis labels come from `labels` in the data file.
The readout: the days shown, the ranges of maximum and minimum, the
largest precipitation and the days with 0 mm (655 of 1236; by season 124,
176, 169, 186). The slide's title is now "Four Columns of 1236 Days as a
Turning Scatter" and its caption one line, so that the demo has room.

### 3.9 Static figures (all vector, no title inside a plot)

`figures/src/maxima.py`: `viz_maxima_hist_1c`, `_series`, `_one_bar`,
`_comb`, `_bin2`, `_density`, `_sample`, `_repeats`, `_expected`, `_pull`,
`_anatomy_stage1` … `7`, `_labels_before`, `_labels_after`,
`_legend_before`, `_legend_after`, `_size_small`, `_size_room`, `_log`,
`_box`, `_mirror`, `_strip`, `_r_panels`, `_yearly`, `_july_bars`,
`_july_dots`, `_ice_circles`, `_ice_bars`, `_running_total`,
`_summer_days`, `_ice_all_bad`, `_ice_all_good`, `_gap_bad`, `_gap_good`;
for For the Curious: `_pie3d`, `_bands_bars`, `_window_bad`,
`_window_good`, `_parallel`, `_density_smooth`. The same script draws
`viz_p07_lifeexp_alpha` and `viz_p07_lifeexp_dots` from
`p07_gapminder.json`. `explainers.py`: `viz_explainer_bin`,
`viz_explainer_area`, `viz_explainer_box`, the error bar, the logarithmic
axis. The machine's figure of slide 32 is made by running the machine's
code with `savefig` to SVG. The cut bars of slide 54 are drawn by the
component, not by a figure.

**`viz_maxima_series` (slide 5).** Not 42 439 markers. One thin line
(about 0.4 px) that joins each measured day to the next and is left open
wherever a day has no value: 1193 runs of consecutive days (checked). A
run of a single day (348 of them, checked) is a move of zero length with
round line caps, so it shows as a dot. Coordinates with one decimal; no
bitmap. Limits: the SVG at most 1 MB (about 13 bytes a day gives about
0.55 MB); slide 5 measured on the phone profile of the QA build
(Playwright, CPU slowed four times), the time from the slide change to
the figure painted reported in the build notes. If the file or the time
is too large, one path per year, or the daily lowest and highest of each
week as a band, with the caption saying so.

## 4. Machine check and CERN link

### 4.1 The machine check (slides 32–33)

- **As a student writes it:** "Plot the distribution of the daily maximum
  temperature." The file attached, or its address given.
- **As a specification** (lecture page): from `LH000026730.csv` at the
  address of 1.1 take the column `TMAX`, tenths of °C; leave out the rows
  where it is empty and the rows whose `TMAX_ATTRIBUTES` has a letter in
  its second field; divide by 10; count the values in bins of 1 °C from
  −27 to 36 °C; label the axes "daily maximum (°C)" and "days per 1 °C";
  print how many values were used and the lowest and the highest.
- **Tools:** two current assistants that run code and one that does not,
  each named with its version and the date on the slide; run on the build
  day and again in the week before the lecture.
- **Expected failure (an expectation, to be confirmed by the real run):**
  `ax.hist` with its default of ten bins on all 42 719 values: −27.0 to
  198.0 °C, 22.5 °C wide; 3078, 26 856, 12 783, 0, 0, 0, 0, 0, 1, 1
  (checked). Other failures to look for: the axis left in tenths (to
  1980); no unit; no count of the values used; a reply that calls the
  shape "roughly normal". If the tool drops the flagged values by itself,
  the slide shows that run and the third check still stands (6.24 °C
  against the step).
- **The check:** the three rows of slide 33: the range, the flag column,
  the bin width against the file's step.
- **On the slide:** the real run. The machine's figure is drawn again as
  SVG from its own code (only the output format changed); if the tool
  gave no code, the figure is shown as it came, as a photo of at least
  twice its displayed size, and the lecture page says so.
- **Lecture page:** a folded block "Machine check" with the full prompt,
  the full answer, the code, the tool, the date.

### 4.2 The CERN link (slide 29)

- **What:** one approved LHCb figure made of the parts this deck has
  explained and of no other: measured points with error bars; a prediction
  (a simulation or a model's expectation) as a line or as steps; a lower
  panel that sets data against prediction (a pull, or a ratio); the label
  "LHCb".
- **What it must not need:** a fitted curve, fit components, an
  invariant-mass axis. A fit and its components are P10's and P11's; the
  mass m first appears in P11. If, on the build day, no figure without a
  fit can be used, the note names the curve as a fit ("a curve fitted to
  the points, the subject of a later lecture") and does not say that every
  part was taught.
- **On the slide:** the published figure unchanged; three labels outside
  it with a line to their part ("error bar", "prediction", "lower panel:
  data against prediction"); in the note one plain line on what the x axis
  measures, and, where the lower panel is a ratio, that 1 means agreement.
- **A candidate (*verify* the figures before choosing):** LHCb,
  "Measurement of charged particle multiplicities and densities in pp
  collisions at √s = 7 TeV in the forward region", Eur. Phys. J. C 74
  (2014) 2888, arXiv:1402.4430, LHCb-PAPER-2013-070, CC BY (the reference
  and the licence checked on 17 Dec 2026; that its figures set the
  measured points against the generators' predictions with a lower panel
  is from memory). Its x axes are a number of charged particles, a
  pseudorapidity or a transverse momentum; only the first can be said in
  one plain line, so the multiplicity figure is the one to take.
- **Where else to look:** the list of LHCb's public results,
  `https://lhcbproject.web.cern.ch/Publications/LHCbProjectPublic/Summary_all.html`,
  or a conference note in
  `https://cds.cern.ch/collection/LHCb%20Conference%20Contributions`
  (both answered 200 on 17 Dec 2026). The slide's `note-text` gives the
  address of the chosen paper or note, not of the list.
- **To settle on the build day (*verify*):** the figure and its
  reference; that it is offered as a vector file (PDF or EPS, converted
  to SVG) or else placed as a photo at twice its size; the licence line;
  LHCb's own wording of what "Preliminary" means, if the label is on the
  figure.

## 5. Recap, For the Curious, Check Yourself, glossary

### 5.1 Recap (slide 62)

| Part | You can now |
|--|--|
| **Histogram** | count values in bins; choose a bin width against the file's step; turn counts into a density |
| **Figure** | read an error bar on a count, an expected count and a pull; name the parts of a plot; read a logarithmic axis |
| **Charts** | put the main column on position; pick a palette; choose the chart for what is compared; read r from a scatter plot |
| **Honest** | start bars at zero; work out a lie factor; spot radius for area, a running total, a count from incomplete years, a line through a gap |

### 5.2 For the Curious (0 min; `layout: section`, `# For the **Curious**`)

1. "What the Bins of 0.1 °C Show About 1900–**1915**": the share of
   values ending in an even tenth per year: 0.66 in 1900, 1.00 in
   1905–1910, about 0.5 from 1918 (checked).
2. "The Twelve Months Behind the Two **Peaks**": `MonthHistograms`.
3. "A Running Mean over 1 to 61 **Days**": `SmoothingWindow` on 2008 and
   2009.
4. "A Smooth Density: a Small Bump for Each **Value**": the daily maxima
   as a density curve over the histogram of slide 17
   (`viz_maxima_density_smooth`); mirrored, it is the violin plot that
   slide 48 names in its note.
5. "Two Y-Axes or Two **Panels**": the monthly means of the daily maximum
   and the monthly precipitation, 1991–2009 (July: 23.8 °C and 57.0 mm,
   checked), L07's pair redrawn.
6. "Years Drawn as Equal **Steps**": L07's pair on CO₂ at Mauna Loa (NOAA
   GML; numbers *verify* from the 2026 slide). The source line and terms
   come from the shared `datasets.json` entry `co2-mlo`, which quotes P4's
   header of the file, the same words as P4 and P5.
7. "Small Multiples with a Shared **Axis**": L07.
8. "Many Points as Hexagonal **Bins**": L07, or the 41 246 pairs of
   maximum and maximum of the day before (all days, slide 49's first
   panel on the whole record).
9. "Deaths by Cause, 1854–56: Nightingale's **Roses**" and "Napoleon's
   Army in Russia, 1812: Minard's **Map**": L07, with their source lines.
10. "A Pie in Perspective and the Same Shares as **Bars**": L07's pair on
    the four bands of slide 52 (`viz_maxima_pie3d`, `_bands_bars`): the
    front wedge holds 16.7% of the days and *to compute* % of the ink
    (measured on the drawn figure, with its lie factor); the bars answer
    at once: 0 to 10 °C, 32.0%. From the main path of the first draft.
11. "A Window Picked for Its **Slope**": L07's pair (`viz_maxima_window_bad`:
    the yearly means 2004–2007 on an axis from 10.4 to 12.0 °C;
    `_window_good`: all 86 complete years with a line at their mean,
    10.3 °C, the window shaded): 2004 → 2007: 10.6 → 11.8 °C, +1.2 °C;
    2007 → 2009: −1.0 °C (checked). From the main path of the first
    draft.
12. "Maximum, Minimum, Precipitation and Month of 1236 Days as a Turning
    **Scatter**": `TurningScatter` (3.8): four columns of each day, three
    as positions and one as colour. L07's "Turn the Four-Variable
    Scatter", on the deck's days.
13. "Maximum, Minimum, Their Difference and Precipitation as Parallel
    **Coordinates**": figure `viz_maxima_parallel`: the same 1236 days, a
    line each across four upright axes, the month as colour: five columns
    of each day. L07's "Five Variables of Each Day: Parallel Coordinates",
    redrawn; the r of each pair of neighbouring axes *to compute* for the
    note.

Items 12 and 13 are the figures of four and five variables that the
lecturer asked for towards the end (8 November 2026); they are ported, not
parked.

### 5.3 Check Yourself (`<MCQ>`, 0 min; answers on the lecture page)

Every question has numbers that are on no slide of the main path, so it
asks for the step, not for the memory of a slide.

1. A rain gauge file writes steps of 0.5 mm. A histogram of its values
   uses bins of 0.1 mm. What does it show? (Four of every five bins
   empty: the file's step.)
2. A bin 5 °C wide holds 8329 of 42 439 days. What is its density?
   (8329 ÷ 42 439 = 0.196; ÷ 5 °C = 0.039 per °C.)
3. A bin holds 225 days. From where to where does its error bar run?
   (15 × 15 = 225: from 210 to 240 days.)
4. A bin holds 30 days; the expected count is 42. How far is the point
   from the expected count? (Bar 5.5; (30 − 42) ÷ 5.5 = −2.2: 2.2 bars
   below.)
5. Two bars show 80 and 84; the value axis starts at 76. How does the
   second bar look beside the first, and what is the lie factor? (Bars
   of 4 and 8: twice as long. Shown (8 − 4) ÷ 4 = 1, in the data
   (84 − 80) ÷ 80 = 0.05: lie factor 20.)
6. A map shows how far each region lies below or above its long-term
   mean, from −3 to +3 °C. Which palette fits? (Diverging, centred on 0.)

### 5.4 Glossary

First defined here (the design's list): axis, tick, legend, histogram,
bin, bin width, density, error bar, channel, palette, scatter plot, box
plot, quartile, time series, lie factor, correlation. "First on": axis,
tick, legend → "The Parts of a Figure"; histogram, bin → "A Histogram
Counts Values in Bins"; bin width → "Why Every Other Bin Is Empty at
0.05 °C"; density → "Density: the Share of Days per °C"; error bar → "An
Error Bar on a Count"; channel → "The Visual Channels"; palette → "The
Palette Follows the Kind of Variable"; scatter plot, correlation → "r:
How Near the Points Lie to a Straight Line"; box plot, quartile → "A Box
Plot: Median, Quartiles, Whiskers"; time series → "The Yearly Mean of the
Daily Maxima on a Time Axis"; lie factor → "Tufte's Lie Factor".
The `terms.json` sentences of quartile ("the 25th and 75th
percentiles") and box plot ("the quartiles as a box, the median as a
line, whiskers within 1.5 box lengths") are the course's only ones, used
word for word here (slide 47) and in P8 (slide 30, a recall).

Defined again here in the list's words: mark and quality flag (3), mean
(4), tally (7), logarithmic axis (30), median and percentile (47; the
percentile in P6's sentence, "the value a given share of the way along
the sorted list"), machine check (32).
Said here and defined in P10's words: pull (24). "Expected count" is two
plain words on slides 23 to 25 and no glossary term; P11 defines the
expected number of events in its own week.

## 6. The seminar: Matplotlib

Page `seminar_07.md`, reworked from the 2026 page by
`docs/seminar-page-recipe.md`; `<!-- ~120 min -->`. One library:
Matplotlib. The files are read with the standard library (`csv`,
`urllib.request`, `datetime`, `random`); no NumPy, no pandas. Nothing is
handed out: each script fetches its file from the public address. Every
output on the page is printed by a real run when the page is built
(*to compute*); the numbers below are what the lecture's data script
gives.

### Part 1 · Set up (12 min)

Nothing here leans on an earlier session: the same three steps on a
laptop that has an environment `analysis` and on one that has none.

1. A new, empty folder `figures-s07` with `data/` and `results/`; VS Code
   opened on it.
2. The environment: the fixed Part 1 block of
   `docs/seminar-page-recipe.md`, copied as it stands there, with
   Matplotlib as the week's library. Its form (P7's single replacing line
   `conda create -n analysis -c conda-forge python=3.14 matplotlib-base
   --yes`, or the two-branch form "install if `analysis` exists, else
   create") is decided once for every seminar by the shared step after a
   test on Windows and on macOS with the Miniforge of the Setup page; this
   page does not choose. Whatever the form, the block holds
   `python=3.14`, `-c conda-forge`, `matplotlib-base`, then `conda
   activate analysis` and `conda env export --from-history >
   environment.yml`, which lists `conda-forge`, `python=3.14` and
   `matplotlib-base`. **Check:** `python -c "import matplotlib;
   print(matplotlib.__version__)"` prints a version. The page says in one
   line that `analysis` is the course's environment and is made in each
   seminar.
3. `fetch.py`: downloads `LH000026730.csv` into `data/` once and prints
   its row count, 51 041 or more.

### Part 2 · Showcase (4 examples, 39 min, then the card, 3 min)

Each example: a complete script the lecturer runs from the page, its
figure, **Notice:**, **Ask the room:**.

1. **The machine's histogram, then bins of 1 °C** (`hist.py`, 10 min).
   The lecture's prompt is typed into an LLM live; its code is run as it
   comes. Then the script: read `TMAX` with `csv`, print the range (−27.0
   to 198.0), drop the rows with a letter in the flag field (42 719 →
   42 439), `ax.hist(values, bins=range(-27, 37))`, labels with units,
   `fig.savefig` as SVG and PNG. Calls: `plt.subplots`, `ax.hist`,
   `ax.set_xlabel`, `ax.set_ylabel`, `fig.savefig`. Notice: 2016 and 1490.
2. **1500 days with error bars, the expected count as a step line, a
   logarithmic axis** (`sample.py`, 10 min). `random.seed(7)`,
   `random.sample`; counts per bin; `ax.errorbar(centres, counts,
   yerr=bars, fmt="o")`, `ax.step` for the expected counts (the whole
   record's count of each bin ÷ 42 439 × 1500), `ax.legend`, then
   `ax.set_yscale("log")`. Notice: the count and bar of the bin 1–2 °C
   (*to compute*: Python's generator gives other draws than the
   lecture's).
3. **Two panels on one time axis: the summer of 2022 with its gaps**
   (`gaps.py`, 10 min). `plt.subplots(2, 1, sharex=True)`; dates from
   `datetime.date.fromisoformat`; an empty field kept as `float("nan")`
   so the line breaks; the second panel: measured days per month as bars
   from zero (July 9, August 7, September 0, checked). Calls: `ax.plot`,
   `ax.bar`, `fig.autofmt_xdate`, `ax.set_ylim`. Notice: 29 August
   28.1 °C, then nothing until 5 October.
4. **Income and life expectancy of 142 countries on a linear and a
   logarithmic axis** (`countries.py`, 9 min; from 2026's section 6).
   The script fetches
   `https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv`
   (answered 200 on 17 Dec 2026: 1704 rows, the columns `rownames`,
   `country`, `continent`, `year`, `lifeExp`, `pop`, `gdpPercap`) and
   keeps the 142 rows of 2007. The page's source line: "Data: Gapminder
   Foundation, gapminder.org, CC BY 4.0. Excerpt: the R package
   `gapminder` by Jennifer Bryan (CC0), as a CSV file from Rdatasets."
   (the package's licence read in its DESCRIPTION file on 17 Dec 2026;
   *verify* Gapminder's own line on gapminder.org on the build day).
   `ax.scatter(x, y, s=area)`, the area following the population;
   `ax.set_xscale("log")`. Notice: on the linear axis most countries lie
   in the first tenth of the width.

**Library card:** `plt.subplots(rows, cols, sharex=…)`, `ax.hist`,
`ax.errorbar`, `ax.step`, `ax.plot`, `ax.bar`, `ax.scatter`,
`ax.set_xlabel`, `ax.set_ylabel`, `ax.set_ylim`, `ax.set_xscale`,
`ax.set_yscale`, `ax.legend`, `fig.savefig`; one line each on what an
Axes is and how to reach one of several (`axs[0]`).

### Part 3 · The problem, in pairs (50 min: predict 5, solve 25, check 10, hand in 10)

**Which bin width and which chart tell a visitor how long to wait for
the next eruption of Old Faithful?** The file: `faithful.csv` at the
address of 1.1, 272 eruptions, the columns `eruptions` and `waiting`,
both in minutes, `waiting` in whole minutes. Any tools, an LLM too. The
lecture's opening (two peaks, the mean between) is not asked again: the
hand-in is a bin width and a chart, each with its reason.

1. **Predict**, before any code: a sketch of the histogram of the 272
   waits, and the bin width at which you expect its shape to show.
2. **Solve.** One script, `faithful.py`, that fetches the file, prints
   the count, the lowest and highest wait and the file's step, and draws
   the waits at three widths: the file's step (1 min), the library's ten
   default bins, and one width the pair chooses. It saves the one figure
   that answers the visitor, with labelled axes, units and the bin width
   stated: a histogram of `waiting`, or `waiting` against the length of
   the eruption before it (`eruptions`), whichever the pair can defend.
   Then the result line: the width, the chart and the wait it gives.
3. **Check the machine's work.** Three checks, each with its number: the
   count (272) and the bars added up (272 again); the range (43 to
   96 min); the chosen width against the file's step and the default
   (below 1 min every other bin is empty: the step; at 1 min each bin is
   one whole minute and holds 0 to 15 eruptions, ragged; ten default bins
   are 5.3 min wide, a width nobody chose).
4. **Hand in** (the fixed block of `docs/seminar-page-recipe.md`):
   `faithful.py`, `environment.yml`, the one result line, and the check
   log of three lines in `AI_USE.md`, kept there since Seminar 1: the
   prediction, the check, its number. The figure is not handed in: the
   script makes it again.

Folded hints: try 20, 10 and 5 min from 40; a second figure, `waiting`
against `eruptions`. Folded solution (checked 17 Dec 2026, sha256 of the
file `5043db1e2c51c8e8`): bins of 20 min from 40: 77, 103, 92, one broad
hump; 10 min: 21, 56, 26, 77, 80, 12, two groups; 5 min: 1, 20, 32, 24,
17, 9, 23, 54, 57, 23, 11, 1; 1 min: one whole minute per bin, 0 to 15
eruptions each, ragged. Ten default bins (5.3 min): 16, 28, 26, 24, 9, 23, 62, 55, 23, 6.
The chart for the visitor, who has just seen an eruption: `waiting`
against `eruptions` (r = 0.90). After an eruption shorter than 3 min, 97
waits, mean 54.5 min; after a longer one, 175 waits, mean 80.0 min. A
result line: "bins of 5 min; after a short eruption wait about 55 min,
after a long one about 80."

### Part 4 · Show and discuss (15 min)

Three pairs show their figure. Questions: which bin width, and why;
which chart answers a visitor who has just watched an eruption; which of
the lecture's checks found something in the machine's first answer.

### Your project (optional)

One figure of the project's main column, made by one script from the raw
file: units on both axes, the bin width stated, the values left out
counted.

### Optional, if the room is fast

The days of 20 °C or more in 2005–2009 as bars with the axis at 88 and at
0 (`ax.set_ylim`), and the lie factor of the first.

## 7. Timing and the facts to verify

### 7.1 Timing (by the notes, `"timing": "notes"`)

Timed by the course's one convention (the shared brief): a demo slide
3 min plus 1 per predicted press beyond three; a `FormulaSteps` slide 2
to 3; the room 5 to 8, stated; clips counted (none here); the aim 110 to
118 min.

| Part | Slides | Minutes |
|--|--|--|
| Front matter | 1–5 | 8 |
| A Histogram | 6–17 | 22.5 |
| The Parts of a Figure | 18–33 | 33 |
| Channels and Charts | 34–52 | 35 |
| Misleading and Honest | 53–62 | 18 |
| **Main path** | **62** | **116.5** |

Inside it: 6 demo slides 19 min (8, 12, 38, 40: three presses, 3 min
each; 20: four presses, 4 min; 42: two presses, 3 min); with the room 5,
stated (slide 54, the seventh component); `FormulaSteps` slides 14.5 (16:
3; 21, 24, 55: 2.5; 23, 37: 2); machine check 8 (two slides, minutes
55.5–63.5); CERN 2; 6 quick checks 6 (slides 11, 14, 22, 31, 52, 60); 3
recall slides 6.5 (7, 30, 47); data card 3. The re-timing on the
convention added 2.5 min (slides 20, 40, 42) after the extra presses of
slides 8, 12, 20, 38 and 40 were cut to `**If asked:**` lines or
dropped; the optional return to the demo on slide 17 is not counted. The
last part is the lightest, 18 min. After the lie factor (slide 55): 56,
57, 58, 59, 60, 61 and 62, together 10 min (design 6.1: at most 10); of
them only slide 58 shows something not drawn before, and it is the data
card's last row. With the whole skip list out: 109.5 min. Seminar: 12 +
42 + 50 + 15 = 119 min.

### 7.2 Gates

`pnpm qa --only 07-data-visualisation` with `check-style.mjs` failing;
`pnpm timing:check`; `scripts/check-demos.mjs` on the seven components
(`AxisStartBars` at its three stages); `node scripts/slide-words.mjs
07-data-visualisation --max 25`; `pnpm qa:runners --only
07-data-visualisation` (slide 9); `mkdocs build --strict` without `-q`;
`grep -c '<image' public/figures/viz_maxima_*.svg` = 0;
`viz_maxima_series.svg` at most 1 MB and slide 5's paint time on the phone
profile reported; no "N %", no plain space inside a number, no
thin space in a closed four-digit number outside a mixed table column,
no "/" outside code and paths, a stacked fraction in each defining
`FormulaSteps` step and no operator outside the shared subset
(`check-style.mjs`, decisions 10 and 12);
screenshots read as contact sheets, the pairs of section 4 and of slides
44 and 45 at both clicks, slide 54 at its three; heavy renders under
`flock /tmp/slidev-stage-shots.lock`.

The data script `p07_maxima.py` prints every number of 1.1 and 1.2 and
stops with an error when a printed number differs from the one a slide,
a note or a demo header quotes: the inside count after each of draws 2 to
11, the 133 of 200 bars that reach 71.3 (slides 22 and 23; until
22 December 2026 "the 140 of 199"), the 26 of 37 and 37 of 37, the monthly means of 1956
and 2008, the whiskers and the three values beyond them, the ice days of
2003–2025, the 62 `D` flags of 1914, the 35 days at 10–11 °C in draw 1,
the three densities, the 1236 days of the scatter.

### 7.3 House rules that bind this deck

No library call on a slide; Python on a slide only as the style guide's
section "Mathematics" allows: slide 9 is the deck's one recall block, a
loop already built, in plain Python; every number goes through
`FormulaSteps`; Matplotlib appears only as the machine's code on the
lecture page (decision 13). No question-first slide:
every question is an `**Ask:**` or a Quick check. No slogan: every title,
section line and caption passed the test of the skill
`writing-lecture-slides` (list the `# ` titles and run it again before
handing the deck back). No other lecture named in visible text, and no
week number, lecture number or "last week" in a note (design 3.1 item
4). U+2212 for
every minus (−27.0); U+2009 in thousands; no space before %. Every figure
vector. Every number of the record from the data script, none from the
generated weather log, none typed by hand into a figure script. Whatever a
figure shows for the first time has its explainer on that slide or the
one before: no error bar before slide 21, no step line before 23, no
lower panel before 24, no scatter plot of the record before 49, no
smoothed density on the main path. The deck sends nobody to a file.

### 7.4 Facts to verify or compute before the deck is built

1. **The shared rules this deck waits for** (shared step, not this
   deck's builder; settled in their wording by the cross-course fixes of
   17 Dec 2026, to be written into `docs/style-guide.md` section 5 and
   the new section "Mathematics", `check-style.mjs`, `fmt.js`,
   `terms.json`, `datasets.json` and `docs/seminar-page-recipe.md` before
   the deck is built): % without a space and the thin space from five
   digits (decision 12); the three forms of division and the
   `FormulaSteps` subset (decision 10); Python on slides (decision 13);
   the sentences of percentile, quartiles and box plot (decision 14; the
   box plot's sentence of slide 47 is P7's proposal for `terms.json`);
   the common rows of `ghcn-vilnius` and `co2-mlo`; the seminar's fixed
   Part 1 and hand-in blocks. P7 is written in those forms.
2. The design's ten default bins (3142, 26 963, 12 612) against this
   brief's (3078, 26 856, 12 783): confirm with `numpy.histogram` in the
   data script and correct the design's section 10.
3. The design's "TMAX, 42 719 values in 51 041 rows" holds; add that the
   first `TMAX` is 1 January 1900 and that 2010–2024 have 191 to 304
   measured days a year.
4. The data card's terms line: that NOAA's metadata record still reads as
   quoted in 1.1 (read on 17 Dec 2026; the landing page
   `…/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00861`
   answered 503 that day, the geoportal record 200).
5. The meaning of the flags `I`, `D`, `N`, `X` and of the source letters
   as quoted from NOAA's readme (read on 17 Dec; quote the lines on the
   lecture page).
6. Tukey's sentence and its page in *Exploratory Data Analysis* (1977).
7. The sample's numbers of 1.1 with the stated seed and recipe, printed
   by the data script; if the recipe changes, slides 19–25, 48 and 49
   change with it.
8. The six groups of Cleveland and McGill against the paper itself (J.
   Am. Stat. Assoc. 79, 1984, from page 531; the page range), and which
   of them their experiments measured (slide 36's note).
9. Birch (2012), J. Opt. Soc. Am. A 29, 313: "about 8% in men and about
   0.4% in women" of European descent (read in the abstract on 17 Dec
   2026; check the reference line).
10. The US Census table of slide 46 (42, 77 and 31 thousand dollars).
11. The licence lines of R's `volcano` and `faithful`, and Gapminder's
    own line on gapminder.org.
12. The LHCb figure by the rule of 4.2: the candidate's figures, the
    file format, the licence line, one plain line for its x axis; the
    wording on "Preliminary" only if the label is on the figure.
13. The real runs of the machine check, with tool, version and date.
14. Tufte's limits of 0.95 and 1.05 for the lie factor (*The Visual
    Display of Quantitative Information*, 1983).
15. The form of the recipe's fixed Part 1 block (P7's single replacing
    `conda create … python=3.14 … --yes` against the two-branch form),
    tested by the shared step on a laptop that has `analysis` and on one
    that has none, on macOS and on Windows; the Matplotlib version to
    pin; every output of the seminar's five scripts.
16. The size of `viz_maxima_series.svg` and slide 5's paint time on the
    phone profile.
17. *To compute:* the share of ink of the front wedge and the lie factor
    of For the Curious 10; the r between neighbouring axes of For the
    Curious 13; the CO₂ numbers of For the Curious 6 from NOAA GML's
    file.

Settled in the revision of 17 Dec 2026 (no longer open): Rwanda 1992 is
23.6 years in the Gapminder file (23.599); the life expectancies of
slide 45 come from that file; the numbers of slides 19, 27, 47 and 58
that carried no mark are in 1.1 as checked; the 62 `D` flags are all in
1914.

## 8. New and changed pieces, in one list

- **New components:** `CountAgain` (3.4); `TallyByKey` with `mode="bins"`
  (3.2, built for P6); the shared `DataCard`, `QuickCheck`, `MachineCheck`.
- **Changed components:** `BinWidthExplorer` (range from the data, a
  density switch), `AxisStartBars` (real counts, `source`, the three
  stages of slide 54), `PaletteHeatmap` (grid from the data),
  `BubbleChart` (tokens, a linear/log button), `MonthHistograms` and
  `SmoothingWindow` (`src` on the daily maxima), `TurningScatter` (`src`
  on the days of draw 1); `TurningSurface` as it is.
- **Data script:** `figures/src/p07_maxima.py` → `p07_hist.json`,
  `p07_july2025.json`, `p07_draws.json`, `p07_weekgrid.json`,
  `p07_month_hist.json`, `p07_daily.json`, `p07_scatter4.json`,
  `p07_gapminder.json`, `p07_volcano.json`; it prints and checks the
  numbers listed in 7.2.
- **Figures:** the family `maxima` (3.9) with the two life-expectancy
  figures, and three explainers.
- **Pages:** `lecture_7.md` (plan by slide numbers, Lecture notes, Machine
  check, For the lecturer with the skip list and the room's steps, the
  answers to Check Yourself); `seminar_07.md` (section 6);
  `glossary/07.md`.
- **Shared files touched:** `datasets.json` (only P7's per-deck fields
  `columns_used` and `row_verbatim` on `ghcn-vilnius`; the common rows,
  and `co2-mlo` for For the Curious 6, are the shared brief's),
  `terms.json` (the 16 terms of 5.4, with the box-plot sentence of slide
  47 as P7's proposal; "pull" marked as read in P7), `decks.json` (the
  manifest keys of section 1).

## 9. Critic notes

The review of 17 December 2026 raised 16 issues. All 16 are applied
above. Where the applied fix differs from the proposed one, or a number in
the review did not hold, the reason is here. Old slide numbers are those
of the first draft.

**Old → new slide numbers.** 1–19 unchanged; 20 → 25; 21–23 → 26–28;
24–28 → 20–24; 29–43 unchanged; 44–51 → 45–52; 52 → 53; 53 and 54 → 54;
55 unchanged; 56 → 44; 57 → 56; 58 → For the Curious 10; 59 → 57; 60 →
58; 61 → For the Curious 11; 62–65 → 59–62.

- **Issue 1 (the anatomy before its explainers): the first option,
  reordered.** One thing more than proposed: the top panel of
  `CountAgain` drew every point with an error bar, which on the new
  slide 20 would again come one slide before the explainer. It now draws
  plain bars, and the band is a switch that is off at the opening. The
  figure of slide 23 names its two series at the marks, so the legend box
  first appears on slide 25, where it is named.
- **Issue 2 (the readout): confirmed, 4 of 5.** Recomputed on the file
  (sha256 961626c0…): after draws 2 to 6 the counts 69, 74, 69, 90, 77
  give 4 inside. The readout example is corrected, the inside count of
  each of the first ten draws is in 1.1 and 3.4, and the data script
  checks them.
- **Issue 5 (the last part): applied, and slide 58 (old 60) cut from 2 to
  1.5 min.** With the proposed moves the slides after the lie factor
  added up to 10.5 min; the design allows 10. The `If asked` of old 60
  became the first words of its `Say`. Main path 114 min, not 114.5.
- **Issue 6 (number before formula): applied to every `FormulaSteps`,**
  not only to the density: slides 21, 23, 24, 37 and 55 also began with
  the word formula (decision 10).
- **Issue 7 (counted shares): the count is 26 of 37, not 27.** The first
  draft and the review both quote 27 within one bar. Recomputed with the
  bar as the square root of the draw's count: 26 bins lie within one bar;
  the bins 16–17, 24–25 and 18–19 °C stand at 1.00, 1.02 and 1.03 bars
  (1.001, 1.018, 1.027) and are outside. 27 counted the first of them
  after rounding. All 37 lie within two. The same check found that the
  pull of the bin 20–21 °C is 1.75 unrounded; the slide's own numbers
  give 14.3 ÷ 8.2 = 1.74, so the slide keeps "+1.7 bars" and 1.1 records
  both.
- **Issue 10, slide 44 (old): rebuilt on the Gapminder table, not on an
  OWID or WHO file.** The deck already shows that table on slide 38 with
  its source line, so slide 45 needs no further data set; the numbers
  (25 countries, 60.9 to 80.7 years) were computed from the file in the
  repository.
- **Issue 10, the data card: no sentence on WMO Resolution 40 at all.**
  NOAA's metadata record for the data set, read on 17 Dec 2026, has no
  such sentence; the card quotes what the record does say (the citation
  to use; "In most cases, electronic downloads of the data are free.").
- **Issue 10, colour vision: 0.4% of women, not 0.5%.** Birch (2012)
  gives "about 8% in men and about 0.4% in women" for people of European
  descent. The caption also said they "see red and green alike", which
  holds only for the strongest forms; it now says "have a red–green
  colour-vision deficiency".
- **Issue 11, the fourth example: the lie factor is 20, not 10.** Bars of
  80 and 84 on an axis from 76 are 4 and 8 units long. By the deck's own
  formula (slides 55 and 60) the effect shown is (8 − 4) ÷ 4 = 1, the
  effect in the data (84 − 80) ÷ 80 = 0.05, the lie factor 20. The
  review's 0.5 divides by the longer bar.
- **Issue 12 (four or more variables): without the snow depth.** Of the
  1500 days of draw 1 only 72 have a snow depth (the file has it on 3889
  rows, from 1973). The two ported figures use the 1236 days that have
  maximum, minimum and precipitation, with the month as colour:
  `TurningScatter` (four columns) and the parallel coordinates (five,
  with the day's range). The corner plot stays parked: its file is P11's.
- **Issue 13 (% and thousands): this file cannot settle the rule.** The
  style guide and `check-style.mjs` are not this brief's to edit. The
  brief now writes the guide's form (94%), names the disagreement between
  the guide, Lecture 9 and the other briefs as the first item of 7.4, and
  tells the builder to type U+2009 in thousands. The brief itself keeps a
  plain space in thousands so that its numbers can be searched, as the
  design and the other briefs do.
- **Issue 16 (the environment): one line that replaces, not one that
  updates.** `conda install -n analysis` stops when the environment is
  missing, and `conda create` stops to ask when it is there. `conda
  create … --yes` goes through in both cases by replacing an old one,
  which fits the rule that each seminar page makes `analysis` in its
  Part 1. Not run in this
  session (the workstation has no conda): item 15 of 7.4, with the two
  lines of the 2026 Seminar 8 as the fallback.

Issues 3, 4, 8, 9, 14 and 15 are applied as proposed: slide 28 on the
histogram and the violin as a mirrored histogram; the LHCb figure chosen
for points, a prediction and a lower panel, with a candidate named; the r
panels on draw 1 with their counts and Anscombe's tables off the skip
list; the six titles, the caption of slide 36 and the section line; "the
expected count" as a step line in place of "the curve"; the daily maxima
as one open line with a size limit.

Issues 13 and 16 are settled since by the cross-course fixes 2 and 6 of
section 10: the % and thousands rule is the style guide's, and the
environment line is the recipe's fixed Part 1 block, whose form the
shared step tests.

## 10. Cross-course coherence fixes (17 December 2026)

Ten fixes for the whole course; what each changed in this brief. Where a
fix belongs to the shared step (style guide, `check-style.mjs`,
`terms.json`, `datasets.json`, the seminar recipe, the design), this
brief only writes in the agreed form and lists the dependency in 7.4,
item 1.

1. **Division and the fraction bar.** The defining step of each
   `FormulaSteps` is a stacked fraction: share and density (slide 16,
   now five steps, the definition split in two), expected count (23),
   pull (24), effect and lie factor (55, now six steps with "effect =
   change over starting value" written out). Number steps, captions,
   quick checks and notes keep ÷. No "/" on a slide outside code and
   paths: the toggles read "linear" and "log", "counts" and "density".
   Only the shared operator subset; ± is not in it, so slide 21 writes
   the bar's ends as 69 − 8.3 and 69 + 8.3 (section 2, decision 10).
2. **% and thousands.** No change of form was needed (94%, 42 439, 2016);
   the table-column exception is stated, with slide 32's table as the one
   place it may apply (decision 12); the gates of 7.2 check it.
3. **Quartile, percentile, box plot.** Slide 47 drops "the middles of
   the two halves" and uses P6's rule ("share × N places"): the 10 610th
   and 31 830th sorted values, 1.7 and 19.4 °C, rechecked on the file
   (`statistics.quantiles` agrees); its caption carries the `terms.json`
   sentences of quartiles and box plot, its note recalls P6's percentile
   sentence word for word; `viz_explainer_box` is the course's one
   box-plot drawing, which P8 reuses with its masses (decision 14, 1.1,
   1.3, 5.4).
4. **Data cards.** Slide 3 is `<DataCard id="ghcn-vilnius">`; P7 writes
   only `columns_used` and `row_verbatim`; the licence row adds P1's "no
   licence named; not CC0"; 6.1 MB; no WMO sentence. For the Curious 6
   takes its source line from `co2-mlo` (1.1, 5.2, 8).
5. **Hand-ons.** Nothing of P7's own was unreceived. The hand-in now
   holds an environment file, so P12's line "every hand-in so far was
   one script and an environment file" holds for P7; the quartiles and
   the box plot are handed to P8 by name (1.3).
6. **Seminar blocks.** Part 1 copies the recipe's fixed block with
   `python=3.14`, `-c conda-forge`, `matplotlib-base`, `conda activate`
   and the export; its form is the shared step's test, not this page's
   choice. The hand-in is the fixed block: `faithful.py`,
   `environment.yml`, one result line, the three-line check log in
   `AI_USE.md` (the prediction, the check, its number), replacing "what
   was asked, what it gave, which check caught what" (section 6).
7. **Timing.** Re-timed on the one convention: 116.5 min (was 114),
   inside 110 to 118. Demo presses planned to three (four on slide 20),
   the rest to `**If asked:**`; slides 20, 40 and 42 gain 1, 0.5 and
   1 min. 62 slides, inside 50 to 62. The machine check is two slides,
   answer at minute 55.5 and `part="check"` 53 min before the end
   (1.4, decision 3, 3, 7.1).
8. **Links in words.** The lecture page names lectures by title as links
   with the notion in brackets; slide 3's `**Say:**` drops "in the first
   week" and names the notion only (1.3, 7.3).
9. **The P7–P8 opening.** P7's slide 4 stays (P8 changes its own). The
   seminar's problem keeps Old Faithful but asks for a bin width and a
   chart, each with its reason; "the mean lies between the peaks" is
   neither the hand-in nor a check, and Part 4 asks which chart answers
   a visitor who has just seen an eruption. New numbers, checked on
   `faithful.csv` (sha256 `5043db1e2c51c8e8`): bins of 20 and 10 min,
   the ten default bins, and the waits after eruptions shorter than 3 min
   (97, mean 54.5 min) and longer (175, mean 80.0 min) (section 6).
10. **Python on slides.** Slide 9 is marked as the deck's one recall
    block under the style guide's "Mathematics" section; nothing else
    changes: no other runner block, no library call (decision 13, 7.3).
