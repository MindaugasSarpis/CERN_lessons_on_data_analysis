# Build brief · P6 · Algorithms and Data Structures

Date: 17 December 2026, revised the same day after the critic's review (25
issues; what was not taken as written is in section 8), and again for the
nine cross-course coherence fixes (what each changed here is in section
9). Branch `ff2027`.
Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief decides something the design left open, or
departs from it, it says so under "Decisions". Planning only: this file
changes no deck, page, component or script. **Corrected on 22 December
2026** (section 10): the numbers marked "corrected" below, and the slide
numbers of the built deck.

Marks on numbers: **(checked)** = computed in this session, 17 Dec 2026,
from the file downloaded that day (sha256 begins `c0269123866a9363`; the
numbers added by the revision were computed from the same copy);
*verify* = from memory or a published value; *measure* = a run time, taken
on the planning workstation (CPython 3.14.4) and to be measured again by
the data script on the machine that builds the deck.

## 1. Header

| | |
|--|--|
| Week | P6 |
| Title | Algorithms and Data Structures |
| Slug | `06-algorithms-and-data-structures` |
| Deck source | `lectures/content/slides/06_Algorithms_and_Data_Structures.md` (the 2026 file `06_Version_Control.md` is archived by the shared step first) |
| Manifest | `"style": 2027`, `"timing": "notes"`, `"seminar": 6`; cover `aims: [automation, data-and-files]` |
| Lecture page | `lectures/workbook/docs/lectures/lecture_6.md` |
| Seminar page | `lectures/workbook/docs/seminars/seminar_06.md` (new; the 2026 Git page of that name is archived first) |
| Glossary | `lectures/content/glossary/06.md` from `terms.json` |
| Data script | `figures/src/p06_stations.py` → `public/data/p06_*.json`; prints every number of section 1.2 and every run time a slide shows (section 7.2) |
| Figure family | `figures/src/algorithms.py` → `public/figures/viz_algo_*.svg` |

### 1.1 The data set (the entry of `datasets.json`)

| Row of the data card | Content |
|--|--|
| What | The station list of GHCN-Daily: one line per weather station |
| Who made it | NOAA National Centers for Environmental Information (NCEI) |
| Address, licence | `https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt`; the licence row is the one the shared `datasets.json` brief writes once for `ghcn-vilnius` and `ghcnd-stations` alike (the station list belongs to the same NOAA record, `gov.noaa.ncdc:C00861`): NOAA's record quoted as P7 quotes it, the citation shortened to "Menne et al. (2012), doi:10.7289/V5D21VHZ" and "In most cases, electronic downloads of the data are free.", plus P1's "no licence named; not CC0". No WMO Resolution 40 sentence: the record has none. This brief words the terms no other way |
| Columns, size | Fixed width, 85 characters a line: id (1–11), latitude (13–20), longitude (22–30), elevation in m (32–37), state (39–40), name (42–71), GSN flag (73–75), HCN/CRN flag (77–79), WMO id (81–85). 133 041 lines, 11 441 526 bytes = 133 041 × 86 (checked; the file grows). The size is a common row of the shared entry; the five columns this deck uses (id, latitude, longitude, elevation, name) are its per-deck field `columns_used` |
| How it marks what it does not know | Elevation `-999.9` on 4737 lines, 3.6% (checked; the readme, section IV: "missing = -999.9", checked) |
| One line, verbatim | `LH000026730  54.6331   25.1000  156.0    VILNIUS                        GSN     26730` (line 41 656, checked); the per-deck field `row_verbatim` |

Format of the id (readme, checked): characters 1–2 a FIPS country code,
character 3 a network code, 4–11 the station's number. FIPS is not ISO:
`LH` is Lithuania, `LT` is Lesotho, `AS` is Australia (checked in
`ghcnd-countries.txt`, 219 lines).

**The code is the file's label, not a border.** 22 ids begin with `LH`
(lines 41 636–41 657). One of them is not in Lithuania: line 41 647,
`LH000026614  55.0800   21.9300   37.0    SOVETSK` (checked in the file),
is Sovetsk, the former Tilsit, in Kaliningrad Oblast, Russia (*verify* the
place on a map at the build; the coordinates are the file's). Every slide,
title, caption and figure therefore says "the 22 stations with the code
LH" or "the 22 LH stations", never "the 22 Lithuanian stations". The eight
stations of the Sorting part (slide 34) are all in Lithuania.

**A finding that changes the design's wording.** The design says the file
is "ordered by station id". It is almost so: comparing ids as Python
compares text, the order breaks in 8 places (checked): a block `CA1…` after
`CAN…` (line 24 520), `MQC00516271` inside the `USC…` block, `USP00381549`
after `USP00CA0003`, and five ids with lower-case letters
(`USS0010k05s` between `USS0010K02S` and `USS0010K06S`; "k" is code 107,
"K" is 75). Halving on the file as it comes misses 1192 of the 133 041 ids
with the deck's own halving and 1321 with `bisect.bisect_left` (checked;
the two loops read different middles once the order is broken, so their
miss counts differ). The deck sorts
the ids once and says so (slides 16 and 21); Vilnius is line 41 656 in the
file and in the sorted list alike, and the 22 LH ids are in order in the
file (checked).

### 1.2 Every number the slides and demos show

| Number | Value | Status |
|--|--|--|
| Lines, N | 133 041 | checked |
| Line of `LH000026730` | 41 656 | checked |
| Scan: steps to Vilnius; at worst | 41 656; 133 041 | checked |
| Scan, on average: four ids; the 22; all | (1 + 2 + 3 + 4) ÷ 4 = 2.5 = (1 + 4) ÷ 2; 253 ÷ 22 = 11.5 = (1 + 22) ÷ 2; (1 + 133 041) ÷ 2 = 66 521 | checked |
| Halving: steps to Vilnius; at most | 17; 18 | checked |
| Ids left before each of Vilnius's 17 steps | 133 041, 66 520, 33 260, 16 629, 8314, 4156, 2077, 1038, 518, 258, 128, 64, 31, 15, 7, 3, 1 | checked |
| Ids left, the longest search (the last id, `ZI000067991`) | 133 041, 66 520, 33 260, 16 630, 8315, 4157, 2078, 1039, 519, 259, 129, 64, 32, 16, 8, 4, 2, 1 (18 steps) | checked |
| Ids found in 17 steps; in 18; mean steps | 65 536; 1970; 16.03 | checked |
| log₂ 133 041; 2¹⁷; 2¹⁸ | 17.02; 131 072; 262 144 | checked |
| Places where the file is out of order; ids missed by the deck's halving on it; by `bisect.bisect_left` | 8; 1192; 1321 | checked |
| The 22 stations with the code LH | lines 41 636–41 657, in order; Vilnius is the 21st; SOVETSK (`LH000026614`, line 41 647, 55.08 N, 21.93 E) is the 12th | checked |
| Halving among the 22 for Vilnius | 4 steps (middle ids: the 11th NIDA, 17th UTENA, 20th LAZDIJAI, 21st VILNIUS; left: 22, 11, 5, 2) | checked |
| Halving among the 22 for Kaunas, `LH000026629` | 5 steps (the 11th, 17th, 14th, 15th, 16th) | checked |
| Largest of the 22 elevations | 168.0 m, DUKSTAS, 21 comparisons | checked |
| The eight stations (file order) | PALANGA 15.0, KLAIPEDA 6.0, SIAULIAI 106.0, PANEVEZYS 58.0, BIRZAI 60.0, NIDA 3.0, KAUNAS 77.0, VILNIUS 156.0 m | checked |
| Selection sort on the eight | 28 comparisons, 3 swaps; 22 of the 28 pairs of values are compared, 6 of them twice | checked |
| Merge sort on the eight | 15 comparisons: 4 + 4 + 7 (at most 17, at least 12 for any eight) | checked |
| Insertion sort on the eight (For the Curious) | 14 comparisons, 9 moves | checked |
| 32 bars (the 32 Latvian stations, `LG`, file order): selection; insertion; merge | 496 (27 swaps); 181 (151 moves); 116 | checked |
| 16 bars (the first 16 of them) | 120 (12 swaps); 38 (24 moves); 42 | checked |
| 32 bars against 8, selection sort | 496 ÷ 28 = 17.7 (4² = 16) | checked |
| Eight sorted; their sum, mean, median | 3, 6, 15, 58, 60, 77, 106, 156; 481; 481 ÷ 8 = 60.1 m; (58 + 60) ÷ 2 = 59 m | checked |
| A quarter of the way along the eight | 0.25 × 8 = 2 places: between the 2nd and 3rd values, 6 and 15 m (the course's one rule, 5.5: halfway, 10.5 m; Python's `statistics.quantiles` gives 8.25 m by its default rule, "exclusive", and 12.75 m by "inclusive") | checked |
| Elevations sorted: the mark; the lowest value that is not a mark | −999.9 m (4737 times); −350.0 m, GHOR SAFI (`JOM00040296`, Jordan) | checked |
| The largest elevation in the file | 5033.0 m, KAZBEK MOUNTAIN (`GG000037334`, Georgia, line 35 376, at 42.7000 N, 44.5170 E) | the line checked; the value *verify*: the coordinates are those of the summit of Mount Kazbek, whose published heights run from 5033 m to 5054 m (*verify*), and the weather station on Kazbek stood far lower (about 3650 m, *verify*). The file's number looks like the mountain's height, not a station's |
| Median of all 133 041 values; of the 128 304 real ones | 258.2 m (the 66 521st); 269.4 m (the 64 152nd and 64 153rd are both 269.4) | checked |
| Mean with the marks; without | 443.0 m; 496.2 m | checked |
| 25th and 75th percentile of the real elevations | 106.4 m (128 304 ÷ 4 = 32 076: the 32 076th and 32 077th values are both 106.4); 607.0 m (the 96 228th and 96 229th are both 607.0). Every rule of interpolation gives these two values | checked |
| 90th percentile (not on a slide) | 1461.0 m by the deck's rule (the 115 474th value) and by `statistics.quantiles` "exclusive"; 1460.97 m by "inclusive" | checked |
| N log₂ N; pairs N (N − 1) ÷ 2; N² | 2 264 559 (2.26 million); 8 849 887 320 (8.85 × 10⁹); 17 699 907 681 (1.77 × 10¹⁰) | checked |
| Merge sort of all ids: levels; at most; counted (shuffled with seed 2027) | 18; 18 × 133 041 = 2 394 738; 2 096 728 | checked |
| The demo's presets: N = 8; 1000; 2000; 10 000 | 8, 24, 28; 1000, 9966, 499 500; 2000, 21 932, 1 999 000; 10 000, 132 877, 49 995 000 | checked |
| From 1000 to 2000; from 1000 to 10 000 | 2, 2.2 and 4 times; 10, 13.3 and 100 times | checked |
| Nearest pair among the 22 | 231 pairs; PALANGA and KLAIPEDA, 26.1 km | checked |
| Places shared by two or more ids (same latitude and longitude) | 1321 places, 2749 stations | checked |
| Distances per second in plain Python; all pairs | 3.1 million; 47 min | *measure* |
| The 2000 ids (recipe in section 4): in the list | 1403 | checked |
| The same by a list scan per id: comparisons; upper bound | 169 004 756; 266 082 000 | checked |
| The same by the deck's halving on the sorted list: steps; upper bound | 32 667; 36 000 | checked |
| The same by the deck's halving on the file as it comes | 1392 found, 11 missed; 32 719 steps | checked |
| The same by `bisect` on the file as it comes (seminar) | 1390 found, 13 missed | checked |
| Comparisons, scan against halving | 169 004 756 ÷ 32 667 = 5174 | checked |
| Run times: list; halving; set; list ÷ halving; list ÷ set | 0.8 s; 0.003 s; 0.0002 s; about 270; about 5000 | *measure* (second run, 17 Dec: 0.81 s, 0.0031 s, 0.00017 s) |
| Hash of `LH000026730` | 76 + 72 + 48 + 48 + 48 + 48 + 50 + 54 + 55 + 51 + 48 = 598 = 37 × 16 + 6: bucket 6 | checked |
| Hash of `LH000026629` (Kaunas) | 605 = 37 × 16 + 13: bucket 13 | checked |
| The sums of the 22 | from 594 to 605, 11 different values | checked |
| The 22 in 16 buckets | 2 SILUTE; 3 PALANGA; 4 DOTNUVA; 5 BIRZAI, NIDA, RASEINIAI; 6 VILNIUS; 7 TELCHAJ, SIAULIAI, SOVETSK, KYBARTAI; 8 VEJAYCHAY, TAURAGE, UTENA; 9 UKMERGE; 10 KLAIPEDA, LAUKUVA; 12 PANEVEZYS, DUKSTAS; 13 KAUNAS, LAZDIJAI, VARENA; empty 0, 1, 11, 14, 15 | checked |
| Lookup comparisons in 16 buckets, against a scan | VILNIUS 1 against 21; VARENA 3 against 22; `LH000026731` 4, then "not there", against 22; mean over the 22: 39 ÷ 22 = 1.8 against 11.5 | checked |
| The 22 in 8 buckets | sizes 3, 1, 3, 1, 3, 6, 1, 4; mean 2.4 comparisons; VILNIUS bucket 6, 1; VARENA bucket 5, 6; `LH000026731` bucket 7, 4 | checked |
| The 22 in 4 buckets | sizes 6, 7, 4, 5; mean 3.4; VILNIUS bucket 2, 4; VARENA bucket 1, 7; `LH000026731` bucket 3, 5 | checked |
| The 22 in 32 buckets | the same 11 groups, in buckets 18–29 (VILNIUS 22, VARENA 29); 21 buckets empty; mean still 1.8: the sums span 594–605, fewer than 16 values, so no bucket splits | checked |
| The whole list in 16 buckets, sum of codes | 7756 to 8927 ids per bucket; a lookup compares 4165 ids on average | checked |
| Different sums among the 133 041 ids | 305 | checked |
| The whole list in 262 144 buckets: sum of codes; "multiply by 31, add the code" | 305 buckets used, the fullest holds 2200, 601 comparisons a lookup; 104 750 used, the fullest holds 7, 1.25 comparisons a lookup | checked |
| Memory of the container alone (`sys.getsizeof`): list; dict; set of the 133 041 ids | 1.1 MB; 3.8 MB; 4.2 MB | *measure* |
| Country codes; with one station | 218; 40 | checked |
| Stations per code | US 78 570 (59%), AS 17 088, CA 9906, BR 5989, MX 5249, IN 3807, SW 1721, SF 1166, RS 1123, GM 1120; LH 22 | checked |
| One pass against one scan per code | 133 041 steps against 218 × 133 041 = 29 002 938 | checked |
| Run times for the measured plot, For the Curious (selection sort 500, 1000, 2000, 4000 ids: 0.003, 0.011, 0.047, 0.21 s; merge sort 4000: 0.004 s; all ids 0.17 s, 0.18 s on the second run) | – | *measure* |

Names are written as the file writes them (ASCII, upper case: SIAULIAI,
VEJAYCHAY, TELCHAJ). The file changes; the data script stores the date and
the checksum of the copy it read and fails if a number of this table moved,
so the builder then updates slides and demos together.

### 1.3 Opening, question, answer

- **Opening object** (slide 4): Vilnius, `LH000026730`, is line 41 656 of
  133 041. A scan reads 41 656 ids to reach it; halving reads 17.
- **The question, in the note only** (`**Ask:**`): how many steps does it
  take to find one station among 133 041, and why so few?
- **Answer slide** (slide 55): the three counts for Vilnius (41 656 by a
  scan, 17 by halving, about 1 in Python's dict) with what each needs
  (nothing; a sorted list; a hash and buckets), then the exit object:
  stations per country code, a count per key.

### 1.4 Handover

- **Receives** (re-derived here): a list and a loop in Python (slides 8,
  9, two recall slides); memory as numbered cells (slide 8); the
  logarithmic axis (slide 50, the third recall slide). Recall lines: a
  character is a code (slide 13), 2^k as k doublings (slide 17), the
  remainder (slide 24), the mean as the sum ÷ the count (slide 47).
- **Hands on:** sorted order, the median and percentiles (P8); a dict of
  counts (P7's bins); cost as steps (P13); N² pairs (P14); log₂ (P13).
- **Bridge slide:** "One Station Found by **Scanning**" (slide 10), then
  halved to 17 steps (slide 16).
- **Exit object:** a count per key (slide 55).
- **`**Say:**` on the data-set slide:** "A list holds values in order and
  a loop reads them one by one; today we count the steps a loop takes."
  (It names the notion and no week: no "last week", no week number.)
- **`**Say:**` on the Answer slide:** "A count per key is what a histogram
  draws."
- **Lecture page, "Uses":** lecture titles as links, the notion in
  brackets: [Information and Data](lecture_1.md) (character codes, 2^k);
  [Inside a Computer](lecture_2.md) (memory cells, the logarithmic axis);
  [The Command Line](lecture_3.md) (a checksum); [Python and
  Environments](lecture_4.md) (a list, a loop, the remainder, counting
  from 0). **"Used later in":** [Data Visualisation](lecture_7.md) (bins);
  [Describing Data and Probability](lecture_8.md) (the median,
  percentiles); [From a Laptop to the Grid](lecture_13.md) (run time on
  many machines); [Machine Learning](lecture_14.md) (pairs of words). The
  builder takes each title from `decks.json` at the build, so a reorder
  or a Business School fold leaves the lines right.
- No visible text names another lecture.

### 1.5 Decisions taken in this brief

1. **The parts run Searching, A Dict, Sorting, Cost.** The design lists
   Searching, Sorting, Cost, A dict. With the dict last, the lecture ended
   on new syntax, an 11-term sum, buckets and a tally at minutes 92–115;
   the delivery log names that failure twice (13 Oct: the end "I just
   skipped through"; 1 Dec: the end of each lecture hardest). Now the
   three ways to find one id (a scan, halving, a hash) are told in the
   first hour, the room stands up at minute 68.5, and the last part is one
   recall slide, one demo, a quick check, a map and the CERN slide.
2. **The machine check closes A Dict** (minutes 59.5–67), right after the
   part whose fix (a set) it checks, as design 6.1 asks, and inside the
   50–80 window. It is the two slides of design 6.1 row 10: slide 31, the
   machine's answer beside the hand number 1403 where that number first
   exists, and slide 32, `part="check"`, where the checking numbers exist,
   48.5 min before the end.
3. **The counts for N sit with their sorts.** The triangle and
   N (N − 1) ÷ 2 follow selection sort (slides 39–40); "18 levels × N"
   follows merge sort (slide 44). The Cost part then only compares how the
   counts grow.
4. **Off the main path:** the table "steps for N, N log₂ N, all pairs"
   (its rows are the presets of `CostCurves`; the table is on the lecture
   page), the lookup table of the first draft (its numbers are the caption
   of the `HashBuckets` slide), and the measured log–log plot (For the
   Curious; the seminar measures the same run times).
5. **The room sorts by height and nothing else.** The card search by a
   ninth student is dropped: halving is shown on the paper dictionary
   (slide 6), on the 22 (slide 14), in code (slide 15) and on the whole
   list (slide 16). The design's "one found by halving" is the dictionary.
6. **The seminar's problem runs on a second open file** (OurAirports), as
   section 11.12 of the design asks; the 2000 ids are the showcase's live
   machine check; the nearest pair on the station list is the optional
   section.
7. **`CostCurves` draws the pairs, N (N − 1) ÷ 2, and prints N² beside
   them**, so the slide's title, its curve and the count the room derived
   (8.85 × 10⁹) agree, and the design's 1.77 × 10¹⁰ appears once, tied by
   "half".
8. **Python's numbering from 0 is restated on slide 8** in one line,
   because code with positions is on the slides and the deck is
   self-contained. It is not new here: the P4 brief has the card
   "positions are counted from 0". The merged `notation.json` now reads
   so: "Python counts from 0" first in P4, restated only where code shows
   positions, which slide 8 does.
9. **Percentile keeps its place in this deck** (the design's ledger gives
   P6 the ladder), defined in the words of `terms.json` used word for word
   in P6, P7 and P8: "the value a given share of the way along the sorted
   list". The numeric rule, "share × N places" (5.5), is the one every
   data script of the course uses. The small case on the eight
   (0.25 × 8 = 2 places) names the two values it lies between and no
   single number, because rules of interpolation differ on eight values;
   the file's 25th and 75th percentiles are shown because every rule gives
   the same value there (section 1.2). "Quartile" and "box plot" are not
   used in this deck: P7 defines them first.

## 2. Main path: 56 slides, 115.5 min

Every slide has a note ending in `(~N min)`. Prose on a slide stays at or
under 25 words; tables, code, numbers in tables and labels inside figures
are not prose. The "words" figure after a slide is its prose counted by
the rule of `scripts/slide-words.mjs` on the text drafted here (the rule
counts a number as a word; `133 041` is two); the builder runs the script
on the deck. Cards are `card card-primary pad-compact`. Captions are one
`note-text` line under the title. Titles carry the bold key word as
written.

Symbols introduced: *N* (slide 11), log₂ *N* (slide 18) and ≤, "at most"
(slide 18, its first use in the course, with one reading line; the merged
`notation.json` registers it so). "<" is not new: P4 introduced it in code
and read it aloud. No Σ, no x̄, no *i*, no O( ) on the main path;
"remainder" is a word.

**Numbers and operators on the slides** (style guide section 5 and the
new section "Mathematics", checked by `check-style.mjs`):

- Division: a stacked fraction in every `FormulaSteps` step that defines a
  quantity (slides 11 and 40); ÷ in running arithmetic in captions,
  tables, quick checks and notes (496 ÷ 28, 22 × 21 ÷ 2, the curve label
  N (N − 1) ÷ 2 of slide 51); "/" only inside code and file paths. The
  fraction bar is not new here: P1 ladders it on its share slide.
- Percent with no space before it (3.6%, 59%). A thin space from five
  digits upward (10 000, 133 041; `133\,041` inside `FormulaSteps`);
  four-digit numbers closed (4737, 1403, 9906), except in a table column
  that mixes four- and five-digit numbers, where every number gets the
  space (slides 17, 19, 32 and 46 below).
- `FormulaSteps` uses the course's stated subset (`\div`, `\frac`,
  `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`) and, beyond it,
  `\log_2`, `\le`, `<`, `^{}` on the base 2, `\text{}`, `\ldots`,
  `\quad` and `\,`; these are a request to the subset's owner (7.5,
  item 6), not a licence to widen it per deck.
- Python on slides: this is one of the decks whose object is code (P4,
  P5's script, P6, P12), so its five runner blocks stand; every number the
  lecture derives still goes through `FormulaSteps` (slides 11, 18, 24,
  40, 44), not through a runner block.

Python on the slides that the P4 deck does not have (checked against the
P4 brief, 17 Dec: it has `for … in`, `if`, `==`, `len`, an index,
`.append`, `//` and `%`, and no `while`, `break`, `range`, slice, `in` as
a test, dict, tuple assignment or comprehension): each is defined on the
slide where it first appears, in the caption or in a comment on its line
(slides 9, 10, 15, 23, 29, 31, 38).

### Opening (6.5 min)

**1 · Algorithms and Data Structures**
- Layout `cover`; frontmatter `title`, `aims`, and a `python:` prelude that
  defines `ids`, the 22 ids with the code LH, sorted (the file has these
  22 in order, checked; used by slides 10 and 15; the other runner blocks
  type their own lists).
- Source: NEW. Note: `**Say:**` what is counted today: steps. (~0.5 min)

**2 · Quote**
- Layout `quote`. "An algorithm must be seen to be believed." Donald
  Knuth, *The Art of Computer Programming*, vol. 1 (*verify* the wording
  and the section).
- Note: `**Say:**` every algorithm today is run step by step on a slide
  or by people. (~1 min)

**3 · The Data: GHCN's Station **List****
- Default layout, `<DataCard id="ghcnd-stations">`: the five rows of 1.1
  and the Vilnius line verbatim, its fields labelled (id, latitude,
  longitude, elevation, name).
- Numbers: 133 041 lines; 85 characters a line; `-999.9` on 4737 lines.
- Source: NEW (the form of 6.1). Note: `**Say:**` the line of 1.4;
  `**If asked:**` the first two letters are a FIPS country code, LH for
  Lithuania. The code is the file's label, not a border: SOVETSK,
  `LH000026614`, is in Kaliningrad, Russia, and the file files it under
  LH. (~3 min)

**4 · Vilnius Among 133 041 **Stations****
- `class: fill`; figure `viz_algo_opening.svg`: the list as one tall bar,
  line 41 656 marked; beside it two counters as text: "a scan: 41 656 ids
  read", "halving: 17 ids read".
- Source: NEW. Note: `**Ask:**` how many steps to find one station among
  133 041, and why so few? `**Say:**` 41 656 against 17: a factor of
  2450. (~2 min)

### Part 1 · Searching (33.5 min)

**5 · **Searching****
- Layout `section`; one line: "Finding one id among 133 041, with the
  steps counted." (10 words) (~0.5 min)

**6 · What an **Algorithm** Is**
- Default. One line: "An **algorithm**: a finite list of exact steps from
  an input to an output." One card, heading "A word in a paper
  dictionary", its steps on one line: "Open the middle · Before or
  after? · Keep that half · Repeat". 24 words. (A numbered list would add
  four: the rule counts "1." as a word.)
- Source: L03 "What an Algorithm Is", adapted (the pasta card leaves; the
  second example is slide 7).
- Note: `**Do:**` a paper dictionary of about 1000 pages: find a word the
  room names by halving, count the openings aloud (10, since 2¹⁰ = 1024).
  `**Say:**` exact, and it ends. (~2 min)

**7 · The Largest Number, Step by **Step****
- Default. One line: "Keep the largest so far; compare each next number
  with it." Under it a trace table on `[77, 6, 156, 106]` (elevations of
  Kaunas, Klaipėda, Vilnius, Šiauliai, in metres), one row per click:

  | Number read | Larger than `largest`? | `largest` |
  |--|--|--|
  | 77 | the first | 77 |
  | 6 | no | 77 |
  | 156 | yes | 156 |
  | 106 | no | 156 |

  Last line: "3 comparisons for 4 numbers." 16 words.
- Source: L03 "The Largest Number, Step by Step", rebuilt: its five
  numbered steps count 39 words by the rule, so the steps are the rows of
  the trace; its second card (the processor sentence) goes to the note.
- Note: `**Ask:**` one student reads `largest` after each row. `**Say:**`
  a comparison and a jump back: a processor knows little more. (~1.5 min)

**8 · A List in Memory: Numbered **Cells**** (recall slide 1)
- `class: fill`; figure `viz_algo_cells.svg` (diagram variant): a row of
  cells numbered 0, 1, 2, 3 … 41 655 … 133 040, each holding an id
  (`ACW00011604`, `ACW00011647`, `AE000041196`, `AEM00041194`, …
  `LH000026730` … `ZI000067991`; checked); an arrow to
  cell 66 520 labelled "one step, as for cell 0".
- Caption: "An **array**: values in numbered cells, side by side. Python
  numbers from 0: cell 41 655 is line 41 656." 20 words.
- Source: NEW (the cell drawing of P2, on this file).
- Note: `**Say:**` reading any cell costs one step, because its place is
  computed from its number. Halving depends on this. (~1.5 min)

**9 · A Loop Reads the Cells in **Order**** (recall slide 2)
- Default; one runner block, full width:

  ```py
  elevations = [15, 64, 6, 153, 166, 106, 58, 60, 168, 5, 3,
                37, 35, 69, 111, 77, 106, 73, 59, 133, 156, 111]
  largest = elevations[0]
  steps = 0
  for value in elevations[1:]:
      steps = steps + 1
      if value > largest:
          largest = value
  print(largest, steps)        # 168 21
  ```
- Caption: "The elevations in metres of the 22 stations with the code LH.
  `[1:]`: from the second value on." 18 words.
- Source: NEW (the loop of L05 "for: Once for Each Item", on this file).
  The block was run on 17 Dec: it prints `168 21`.
- Note: `**Ask:**` how many comparisons for 22 values? 21. `**Say:**`
  `steps` is a counter: one more each time round. `**If asked:**` 21 of
  the 22 are in Lithuania; SOVETSK lies across the Nemunas. (~2 min)

**10 · One Station Found by **Scanning**** (bridge)
- Default; one runner block:

  ```py
  wanted = "LH000026730"
  steps = 0
  for station in ids:          # the 22 ids with the code LH
      steps = steps + 1
      if station == wanted:
          break
  print(steps)                 # 21
  ```
- Caption with the numbers: "Among the 22: 21 steps. In the whole list:
  41 656. For an id that is not there: 133 041. `break`: leave the loop."
  24 words.
- Source: NEW. Run on 17 Dec: prints `21`.
- Note: `**Say:**` a **scan**: read from the top until it is found.
  `**Ask:**` and for an id that is not in the list? (~2.5 min)

**11 · The Steps of a Scan for ***N*** Ids**
- Default. One line: "*N*: how many values." Under it a two-row table,
  the small case on the first four of the 22:

  | Wanted | PALANGA | VEJAYCHAY | KLAIPEDA | TELCHAJ |
  |--|--|--|--|--|
  | Steps | 1 | 2 | 3 | 4 |

  Then `FormulaSteps` (stack), one line per click:
  `N = 133\,041` →
  `\text{at most } N \text{ steps} = 133\,041` →
  `4 \text{ ids, on average}: \frac{1 + 2 + 3 + 4}{4} = 2.5 = \frac{1 + 4}{2}` →
  `N \text{ ids, on average}: \frac{1 + N}{2} = 66\,521`.
  4 words of prose.
- Source: NEW. Rungs: picture (slide 4 and the four cells here), words
  (slide 10), symbol and number (here; the small case before N), check
  (slide 12; the scan's 11.5 = (1 + 22) ÷ 2 in the caption of slide 26).
- Note: `**Say:**` the steps 1, 2, 3, 4 are evenly spaced, so their mean
  is halfway between the first and the last: 2.5. The same holds for
  1 to N. `**If asked:**` the average holds when every id is asked for
  equally often. (~2 min)

**12 · A Scan of 1 000 000 **Ids**** (`QuickCheck`)
- Task: "A scan of 1 000 000 ids: steps at most, and on average."
  Answer on a click: 1 000 000; about 500 000. 19 words. (~1 min)

**13 · How Two Ids **Compare****
- Default; a two-row table of characters over their codes for
  `LH000026728` and `LH000026730`, the first differing pair lit: "2" = 50,
  "3" = 51; one line: `"LH000026728" < "LH000026730"`. Second row on a
  click: "K" = 75, "k" = 107.
- Caption (recall line): "A character is a code. Text compares code by
  code, from the left." 15 words with the line of code.
- Source: NEW. It stands before the halving slides, which use "smaller"
  for an id; the second click is what slide 21 rests on.
- Note: `**Say:**` "smaller" for an id means this. Capital letters come
  before small ones: "K" is 75, "k" is 107. (~1.5 min)

**14 · Halving a Sorted **List****
- `class: fill`; figure `viz_algo_halving_22.svg`: the 22 ids with the
  code LH as a row of cells, four rows deep, one per step; the middle cell
  lit, the dropped half in `--dim`. Steps: 11th NIDA `…603` (smaller: keep
  the right), 17th UTENA `…633` (smaller), 20th LAZDIJAI `…728` (smaller),
  21st VILNIUS `…730` (found). Left: 22, 11, 5, 2.
- Caption: "Read the middle id. Equal to the wanted one: found. Smaller:
  keep the right half. Larger: keep the left half. 4 steps, not 21."
  24 words.
- Source: NEW. Small case before the whole file.
- Note: `**Do:**` four clicks, one row each. `**Say:**` the dictionary of
  slide 6, on ids. (~2 min)

**15 · Halving in **Python****
- Default; one runner block (10 lines; every name on a line of its own):

  ```py
  wanted = "LH000026730"
  low = 0                      # ids: the 22 LH ids, sorted
  high = len(ids) - 1          # low, high: the ends of what is left
  while low <= high:
      middle = (low + high) // 2
      print(middle + 1, ids[middle])   # 11, 17, 20, 21
      if ids[middle] == wanted:
          break
      if ids[middle] < wanted: low = middle + 1
      else: high = middle - 1
  ```
- Output (run on 17 Dec): `11 LH000026603`, `17 LH000026633`,
  `20 LH000026728`, `21 LH000026730`: the four rows of slide 14.
- Caption: "`while`: repeat as long as the condition holds. `//`: divide
  and drop the remainder. Four lines printed: 4 steps." 18 words.
- Source: NEW. The block prints each middle instead of counting: with
  three separate assignments a counter would make 12 lines, and the
  printed rows are the picture of slide 14.
- Note: `**Do:**` run it; change `wanted` to `"LH000026629"`, Kaunas:
  five lines, the 11th, 17th, 14th, 15th, 16th (checked). `**Say:**`
  `low` and `high` are the ends of what is left. `**If asked:**`
  `if …: …` on one line is the same `if` with its block beside it.
  (~4 min)

**16 · Halving the Sorted List of 133 041 **Ids**** (`class: demo`)
- `<HalvingSearch src="/data/p06_halving.json" class="fig-fill" />`.
- Caption: "Vilnius: 17 ids read. A scan: 41 656." 8 words.
- Note: `**Do:**` press "step" 17 times; the readout "ids left" gives
  133 041, 66 520, 33 260, 16 629, 8314, 4156, 2077, 1038, 518, 258, 128,
  64, 31, 15, 7, 3, 1; the first middle is `US1GAMT0005`, place 66 521 of the
  sorted list.
  Then "last id": 18 steps. Then "not in the list": 17 steps, "not
  found", against a scan of 133 041. `**Say:**` the ids are sorted first;
  each step throws half away. (~3 min)

**17 · Ids Left After Each **Halving****
- Default; two cards side by side (`grid-2`), `table-compact`. Left,
  "Halved from 133 041": the 18 values of the longest search in two
  columns of nine (a table of nine rows: step, ids left, step, ids left):
  steps 1–9: 133 041, 66 520, 33 260, 16 630, 8 315, 4 157, 2 078,
  1 039, 519 (this column mixes four- and five-digit numbers, so every
  number gets the thin space); steps 10–18: 259, 129, 64, 32, 16, 8, 4,
  2, 1. Right, "Doubled
  from 1": k and 2^k in six rows, k = 0, 1, 2, 3, 17, 18 (1, 2, 4, 8,
  131 072, 262 144), and one line under the table: "133 041 lies between
  2¹⁷ and 2¹⁸."
- Caption (recall line): "2^k: k doublings. Read backwards: k halvings."
  14 words with the line in the card.
- Source: NEW. Nine rows and a header in a card fit the frame; eighteen
  do not (CLAUDE.md, "Tables in cards overflow"). Looked at rendered with
  `pnpm review 6`, with 25 px left at the bottom for the CI fonts.
- Note: `**Say:**` 17 halvings bring 131 072 down to 1. 133 041 is a
  little more, so some ids need an 18th step: 1970 of them. (~2 min)

**18 · log₂ *N*: the Number of **Halvings****
- Default; one line of words: "log₂ N, read 'log two of N': how many
  halvings until one is left." (14 words.) Then `FormulaSteps` (stack),
  one line per click:
  `\log_2 8 = 3` (8 → 4 → 2 → 1) →
  `\log_2 1024 = 10` →
  `\log_2 131\,072 = 17` →
  `\log_2 133\,041 = 17.02` →
  `2^{17} = 131\,072 < 133\,041 \le 2^{18} = 262\,144`.
  With the last line, one reading line under it: "≤ reads 'at most'."
  (4 words; 18 on the slide.) This is the first ≤ of the course.
- Source: NEW. The ladder of log₂ N: demo (16), table (17), words and
  symbol (18), number (18), check (19, 20).
- **Corrected 22 Dec 2026** (section 10): the last step, with ≤, is gone;
  rounding up is wrong at a power of 2 (8 ids take 4 steps, 1024 take 11).
- Note: `**Say:**` 17.02 is not a whole number: 17 halvings leave one id
  or two. The 2 is always written. The last line, read aloud: "2 to the
  17 is less than 133 041, which is at most 2 to the 18."
  `**If asked:**` on a calculator: log 133 041 ÷ log 2. (~3 min)

**19 · Steps of a Scan and of **Halving****
- Default; one table, `table-compact`:

  | N | Scan, at most | Halving, at most |
  |--|--|--|
  | 22 | 22 | 5 |
  | 1 000 | 1 000 | 10 |
  | 133 041 | 133 041 | 18 |
  | 2 × 133 041 = 266 082 | 266 082 | 19 |
  | 1 000 000 | 1 000 000 | 20 |
- Caption: "From 133 041 to 266 082 ids: a scan takes at most 266 082
  steps, halving 19." 17 words.
- **Replaced 22 Dec 2026** (section 10) by the one rule: k steps are enough
  once N < 2^k.
- Source: NEW. (~1.5 min)

**20 · Halving 2 000 000 **Ids**** (`QuickCheck`)
- Task: "1 000 000 ids take at most 20 steps by halving. 2 000 000 ids
  take at most …" Answer: 21. 19 words. (~1 min)

**21 · Where the File Is Out of **Order****
- Default; one card with three lines of the file (ids only, in a code
  block), lines 129 751–129 753: `USS0010K02S`, `USS0010k05s`,
  `USS0010K06S`, the middle one in `--warn`; a two-row table: "Halving on
  the file as it comes: 1192 of 133 041 ids not found" / "After sorting:
  0".
- Caption: "8 places out of order. Halving does not report it: it
  answers 'not there'." 14 words.
- Source: NEW (checked today, 1.1).
- Note: `**Say:**` halving trusts the order. Check the order once, or
  sort. `**If asked:**` the other breaks: a block `CA1…` after `CAN…`, one
  id `MQC…` among `USC…`. (~2.5 min)

### Part 2 · A Dict (27 min, the machine check included)

**22 · A **Dict****
- Layout `section`; one line: "A value found by its key in about one
  step." (10 words) (~0.5 min)

**23 · A `dict`: Values Found by a **Key****
- Default; magic-move, four steps (L05's form): a dict of two stations
  `{"LH000026730": "VILNIUS", "LH000026629": "KAUNAS"}`; a lookup
  (`VILNIUS`); a new key (`"LH000026509": "KLAIPEDA"`); a key that is not
  there (`KeyError: 'LH000026731'`).
- Caption: "A **dict** holds pairs `key: value`. A list finds a value by
  its number, a dict by its key." 19 words.
- Source: L05 "A dict: Values Found by a Name", adapted. The P4 deck has
  no dict, so this is its first slide in the course.
- Note: `**Ask:**` step 4: what does a key that is not there give?
  `**Say:**` no scan and no sorted order: the place is computed from the
  key. (~2 min)

**24 · A Hash: an Id Turned into a **Number****
- Default; above, the characters of `LH000026730` over their codes (the
  drawing of slide 13). Below, `FormulaSteps` (stack):
  `76 + 72 + 48 + 48 + 48 + 48 + 50 + 54 + 55 + 51 + 48 = 598` →
  `598 = 37 \times 16 + 6` →
  `\text{remainder } 6: \text{ bucket } 6`.
- Caption (recall line): "A **hash**: arithmetic on the key's codes. The
  remainder after dividing by 16 is one of 0 … 15." 18 words.
- Source: NEW. Rungs: picture, words, number; check on slide 27.
- Note: `**Say:**` the same key always gives the same bucket. In Python:
  `598 % 16`. (~3 min)

**25 · Sixteen Buckets for the 22 LH **Stations****
- `class: fill`; figure `viz_algo_buckets.svg`: 16 boxes numbered 0–15
  holding the names of 1.2 (bucket 7 holds four, bucket 6 VILNIUS alone,
  five are empty).
- Caption: "A **hash table**: the buckets, in an array. 22 ids in 11
  buckets; 5 are empty." 16 words.
- Source: NEW. Note: `**Say:**` the bucket's number is a cell number:
  one step to reach it (slide 8). (~2 min)

**26 · Lookups in 16 **Buckets**** (`class: demo`)
- `<HashBuckets src="/data/p06_hash.json" class="fig-fill" />`.
- Caption: "VILNIUS: 1 comparison, a scan 21. VARENA: 3 against 22. On
  average 1.8 against 11.5." 15 words.
- Note: `**Do:**` "drop all": 22 ids fall into 11 of the 16 buckets. Look
  up VILNIUS: 598, bucket 6, 1 comparison (a scan: 21). `**Ask:**` before
  four presses, a prediction each: VILNIUS's comparisons; "not a
  station"; the average at 8 buckets; the average at 32 buckets. VARENA: 605,
  bucket 13, 3 (22). "not a station", `LH000026731`: 599, bucket 7, 4
  comparisons, then "not there" (a scan: 22). Buckets to 8, then 4: the
  average rises from 1.8 to 2.4 to 3.4. Buckets to 32: still 1.8.
  `**Say:**` fewer buckets, fuller buckets. More buckets help only while
  the hash spreads the keys: the 22 sums lie between 594 and 605, so at
  32 no bucket splits. Python's hash spreads its keys, and its table
  grows with them. (~4 min: 3, plus 1 for the fourth predicted press)

**27 · The Bucket of **LH000026629**** (`QuickCheck`)
- Task: "Kaunas, `LH000026629`: the codes add up to 605. Its bucket of
  16 is …" Answer: 605 = 37 × 16 + 13: bucket 13. 19 words. (~1 min)

**28 · Steps to Find One Id: List, Sorted List, **Dict****
- Default; one table (the form of L05 "Four Containers"):

  | Container | Finds an id by | Steps | Needs |
  |--|--|--|--|
  | list | a scan | at most 133 041 | nothing |
  | sorted list | halving | at most 18 | the list sorted once |
  | dict or set | a hash | about 1 (Python's dict) | memory for the buckets |
- Caption: "A **set**: a dict with keys only." 7 words.
- Source: L05 "Four Containers", rebuilt.
- Note: `**Say:**` memory is traded for steps: the dict's table for the
  133 041 ids takes 3.8 MB, the list 1.1 MB (*measure*). `**If asked:**`
  "about 1" is Python's dict. The slide's hash, the sum of the codes,
  gives only 305 different sums for the 133 041 ids, so a bucket of 16
  would hold about 8000 of them. A hash that multiplies by 31 before it
  adds each code spreads them: 1.25 comparisons a lookup in 262 144
  buckets (checked). (~2 min)

**29 · A Tally: a Dict of **Counts****
- Default; one runner block on six ids typed on the slide:

  ```py
  six = ["LH000026730", "EN000026027", "LG000026218",
         "LH000026629", "EN000026029", "LG000026227"]
  counts = {}
  for station in six:
      code = station[:2]            # the first two characters
      if code not in counts:        # a new key starts at 0
          counts[code] = 0
      counts[code] = counts[code] + 1
  print(counts)        # {'LH': 2, 'EN': 2, 'LG': 2}
  ```
- Caption: "The key: the first two characters. The value: how many so
  far." 12 words.
- Source: NEW. Run on 17 Dec: prints `{'LH': 2, 'EN': 2, 'LG': 2}`; the
  six ids are in the file (checked).
- Note: `**Say:**` one pass over the rows; each row costs one lookup.
  (~2 min)

**30 · Stations per Country **Code**** (`class: demo`)
- `<TallyByKey src="/data/p06_tally.json" class="fig-fill" />`.
- Caption: "133 041 rows, one pass: 218 codes. US 78 570, AS 17 088,
  CA 9906 … LH 22." 17 words.
- Note: `**Do:**` "next row" six times: each row walks to its key and
  the count rises. "All rows": 218 keys; US 78 570 (59%), AS 17 088
  (Australia), CA 9906, BR 5989, MX 5249, IN 3807; LH 22. `**Say:**` one
  scan per code would cost 218 × 133 041 = 29 million steps.
  `**If asked:**` the codes are FIPS: AS is Australia, LT is Lesotho.
  (~3 min)

**31 · Which of 2000 Ids Are in the **List**** (`MachineCheck`, the answer)
- `<MachineCheck>`: the table "By hand | The machine", its texts as
  props; the machine's answer stands beside the hand number 1403, where
  that number first exists (design 6.1 row 10).
  - Asked: "Find which of these 2000 station ids are in GHCN's station
    list."
  - By hand: a set of the 133 041 ids, then one lookup per id: about
    2000 steps; 1403 of the 2000 are in the list.
  - The machine: the real run (tool, date, whether the code ran), its
    answer, and the one line of its code that does the search.
    *Expected, to be confirmed by the run:*
    `found = [s for s in wanted if s in ids]` with `ids` a list.
  - Check, one line: "Count the steps; run a second method; the answers
    must agree."
- Caption, on the slide under the machine's line: "For each id in
  `wanted`, keep it if it is in `ids`. `in` on a list is a scan."
  19 words. If the machine's real line has another form, the caption
  reads that line in the same way: what is repeated, what is tested, and
  what the test costs.
- Note: `**Say:**` `in` is written as one word and costs up to 133 041
  comparisons each time. `**Ask:**` how many comparisons for 2000 ids?
  At most 2000 × 133 041 = 266 million. (~4 min)

**32 · The Check: Count the Steps, Run a Second **Method**** (`MachineCheck`, the check; `class: live`)
- `<MachineCheck part="check">`, the second of the design's two slides,
  where the checking numbers exist; its table, as props:

  | Method | Comparisons | Seconds | In the list |
  |--|--|--|--|
  | A scan per id (`in` on a list) | 169 004 756 | 0.8 | 1403 |
  | A set, one lookup per id | about 2 000 | 0.0002 | 1403 |
  | The lecture's halving loop, on the sorted list | 32 667 | 0.003 | 1403 |
  | The same loop, on the file as it comes | 32 719 | – | 1392 |
- Caption: "Rows 1 to 3 agree: 1403. Row 4 misses 11 ids and reports no
  error." 15 words. (The Seconds column is *measure*: written by the data
  script, section 7.2. The Comparisons column mixes four-digit and larger
  numbers, so "2 000" takes the thin space; the last column, four digits
  only, stays closed.)
- Rows 3 and 4 are the loop of slide 15 with a counter (the script is on
  the lecture page), not `bisect`: `bisect` on the file as it comes finds
  1390.
- Note: `**Live:**` run the scan script and the set script in the
  terminal, timed. `**Say:**` one word changed, `set(ids)`: about 5000
  times fewer seconds (*measure*). Row 4 is slide 21: 11 of the 2000
  missed, with no error; only a second method shows it. `**If asked:**`
  the halving makes 5200 times fewer comparisons than the scan and takes
  about 270 times fewer seconds (*measure*): `in` runs inside Python's
  compiled code, the loop of slide 15 line by line. (~3.5 min)

### Part 3 · Sorting (35 min)

**33 · **Sorting****
- Layout `section`; one line: "Putting a list in order, with the
  comparisons counted." (9 words)
- Note: `**Say:**` halving needed a sorted list. Now what sorting one
  costs. (~0.5 min)

**34 · Eight Stations and Their **Elevations****
- Default; a table of the eight in file order (name as the file writes
  it, elevation in m): PALANGA 15.0, KLAIPEDA 6.0, SIAULIAI 106.0,
  PANEVEZYS 58.0, BIRZAI 60.0, NIDA 3.0, KAUNAS 77.0, VILNIUS 156.0.
- Source: NEW. Note: `**Say:**` eight of the 22, small enough to count
  every comparison. (~1 min)

**35 · Eight Volunteers Sorted by **Height**** (`class: room`)
- A three-step diagram, its steps on one line: "Compare two at a time ·
  The shortest of those left steps to the front · Repeat on the rest".
  The expected number as a formula: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28
  comparisons. 19 words.
- Props: none.
- Source: NEW.
- Note: `**Do:**` eight volunteers in a row. Find the shortest by
  comparing two at a time; the room counts each comparison aloud: 7.
  The shortest steps to the front. Again among the seven left: 6. To the
  end: 28. (~5 min)

**36 · Selection Sort: the Smallest to the **Front****
- Default; one card of three numbered steps (find the smallest of the
  unsorted part; swap it to the front of that part; repeat on the rest);
  under it the count as a formula: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28
  comparisons. 23 words.
- Source: NEW. Note: `**Say:**` what the room just did. The count does
  not depend on the values. (~1.5 min)

**37 · Selection Sort on the Eight **Elevations**** (`class: demo`)
- `<SortSteps src="/data/p06_sort.json" algorithm="selection"
  class="fig-fill" />`.
- Caption: "28 comparisons, 3 swaps. On 32 bars: 496 comparisons."
  9 words.
- Note: `**Do:**` "compare" seven times: NIDA (3 m) is found, swapped to
  the front. "Run": the counter stops at 28 comparisons, 3 swaps. Then
  "32 bars", "run": 496. `**Say:**` four times the bars: 496 ÷ 28 = 17.7
  times the comparisons, close to 4² = 16. (~3 min)

**38 · Selection Sort in **Python****
- Default; one runner block (10 lines) on the eight elevations with a
  counter:

  ```py
  heights = [15, 6, 106, 58, 60, 3, 77, 156]
  comparisons = 0
  for start in range(len(heights) - 1):              # start: 0, 1, … 6
      smallest = start
      for later in range(start + 1, len(heights)):   # the places after start
          comparisons = comparisons + 1
          if heights[later] < heights[smallest]:
              smallest = later
      heights[start], heights[smallest] = heights[smallest], heights[start]  # swap two cells
  print(heights, comparisons)    # [3, 6, 15, 58, 60, 77, 106, 156] 28
  ```
- Caption: "A loop inside a loop: for each place, a scan of the rest.
  `x, y = y, x`: swap two values." 20 words.
- Source: NEW. Run on 17 Dec: prints `[3, 6, 15, 58, 60, 77, 106, 156]
  28`. The longest line has 91 characters (a full-width editor holds
  about 100): looked at rendered. Names follow the registry: no `k` (the
  halvings of slide 17), no `a` (a slope), no `j`.
- Note: `**Say:**` the inner loop is the scan of slide 10, started one
  place later each time. `smallest` and `later` are places, not values.
  `**If asked:**` `range(7)` gives 0 to 6; `range(3, 8)` gives 3 to 7.
  Python reads both values on the right before it stores either.
  (~2.5 min)

**39 · The Comparisons of Selection Sort as a **Triangle****
- `class: fill`; figure `viz_algo_triangle.svg`: 7 + 6 + … + 1 dots as a
  staircase; on a click a second staircase, turned, completes an 8 × 7
  rectangle of 56 dots.
- Caption: "Two triangles make 8 × 7 = 56. One is 28." 9 words.
- Source: NEW.
- Note: `**Say:**` the room's 28, drawn. One comparison for each pair of
  places, a start and a later place: 7 + 6 + … + 1 = 28, the number of
  pairs among eight. (~2 min)

**40 · Comparisons of Selection Sort for ***N*** Values**
- Default; `FormulaSteps` (stack):
  `(N - 1) + (N - 2) + \ldots + 1 = \frac{N (N - 1)}{2}` →
  `N = 8: \frac{8 \times 7}{2} = 28` →
  `N = 32: \frac{32 \times 31}{2} = 496` →
  `N = 133\,041: \frac{133\,041 \times 133\,040}{2} = 8\,849\,887\,320`.
- Caption: "About half of *N*². The number of pairs among *N* things."
  12 words.
- Source: NEW. Rungs: room (35), words (36), demo (37), picture (39),
  symbols and numbers (40; 8 and 32 before the whole list), check (the
  demo's 496; slide 45).
- Note: `**Say:**` 8.85 × 10⁹ comparisons: about 4 min in plain Python
  (*measure*, extrapolated from 4000 ids). (~2 min)

**41 · Merging Two Sorted **Lists****
- `class: fill`; figure `viz_algo_merge_two.svg`: `[6, 15, 58, 106]` and
  `[3, 60, 77, 156]` above, the merged row below, built in 7 clicks
  (`v-click` layers): 3, 6, 15, 58, 60, 77, 106, then 156 moved without a
  comparison.
- Caption: "Compare the two fronts, take the smaller. 7 comparisons for
  8 values." 12 words.
- Source: NEW. Note: `**Say:**` each comparison places one value, so
  merging N values takes fewer than N comparisons. (~2 min)

**42 · Merge Sort: Halve, Sort the Halves, **Merge****
- `class: fill`; figure `viz_algo_merge_levels.svg`: four rows: the eight
  alone; pairs `[6, 15] [58, 106] [3, 60] [77, 156]` (4 comparisons);
  fours `[6, 15, 58, 106] [3, 60, 77, 156]` (2 + 2 = 4); the sorted eight
  (7). At the right of each row its comparisons.
- Caption: "3 levels, since log₂ 8 = 3. At most 8 comparisons a level:
  at most 24. Counted: 4 + 4 + 7 = 15." 20 words.
- Source: NEW. Note: `**Say:**` halving again: 8, 4, 2, 1 gives three
  levels. `**If asked:**` any eight values take 12 to 17. (~2.5 min)

**43 · Merge Sort on the Eight **Elevations**** (`class: demo`)
- `<SortSteps src="/data/p06_sort.json" algorithm="merge"
  class="fig-fill" />`.
- Caption: "15 comparisons against 28. On 32 bars: 116 against 496."
  10 words.
- Note: `**Do:**` "run" on 8: 15. "32 bars", "run": 116. Switch to
  selection on the same 32: 496. `**Say:**` 28 ÷ 15 is about 2;
  496 ÷ 116 is about 4. (~3 min)

**44 · Comparisons of Merge Sort for ***N*** Values**
- Default; `FormulaSteps` (stack), the small case first:
  `\text{comparisons} \le \text{levels} \times N` →
  `N = 8: 3 \times 8 = 24 \quad (\text{counted: } 15)` →
  `N = 133\,041: 18 \text{ levels} \quad (\log_2 133\,041 = 17.02, \text{ rounded up})` →
  `18 \times 133\,041 = 2\,394\,738 \text{ at most} \quad (\text{counted: } 2\,096\,728)`.
- **Corrected 22 Dec 2026** (section 10): the 18 is the chain of larger
  halves (133 041, 66 521, 33 261 … 2, 1), since a sort keeps every value;
  the search reaches 1 after 17.
- Source: NEW. Levels are a whole number: the bound is 18 × N, not
  17.02 × N.
- Note: `**Say:**` 2.1 million comparisons against selection sort's
  8.85 × 10⁹: about 4000 times fewer. Books write this growth
  N log₂ N: 17.02 × 133 041 = 2.26 million. It gives the size, not the
  exact count. `**If asked:**` counted on the ids in a shuffled order;
  0.2 s in plain Python (*measure*). (~2.5 min)

**45 · Comparisons to Sort 16 **Values**** (`QuickCheck`)
- Task: "16 values. Selection sort: 15 + 14 + … + 1 comparisons. Merge
  sort: at most 16 a level, log₂ 16 levels." Answer: 120; at most 64.
  22 words. (~1 min)

**46 · The Two Ends of the Sorted **List****
- Default; a table of the list sorted by elevation, `table-compact`:

  | Place in the sorted list | Elevation | Station |
  |--|--|--|
  | 1 to 4 737 | −999.9 m (in `--warn`) | 4737 lines |
  | 4 738 | −350.0 m | GHOR SAFI, Jordan |
  | … | | |
  | 133 041 | 5033.0 m in the file | KAZBEK MOUNTAIN, Georgia |
- Caption: "A sort brings the marks and the doubtful values to the two
  ends. `-999.9`: the mark for an unknown elevation, 3.6% of the lines."
  24 words. (The first column mixes four- and six-digit places, so 4 737
  and 4 738 take the thin space; the caption's running numbers stay
  closed.)
- Source: NEW. The slide never says "the highest station": 5033.0 m is
  what the file holds.
- Note: `**Ask:**` which station is the lowest? `**Say:**` not the first
  4737: those are marks. Ghor Safi lies by the Dead Sea. At the other
  end, the file gives KAZBEK MOUNTAIN 5033.0 m at 42.70 N, 44.52 E: the
  summit's coordinates and a published height of the summit; the weather
  station on Kazbek stood far lower, near 3650 m (*verify* all three
  before the note is used). Look at both ends of a sorted column before
  using it. (~2 min)

**47 · The Median and a Percentile from the Sorted **List****
- Default; the eight sorted values in a row of cells: 3, 6, 15, 58, 60,
  77, 106, 156. Under it a table, one row per click; the 4th and 5th
  cells light with row 1, the 2nd and 3rd with row 2:

  | | Where | The eight |
  |--|--|--|
  | Median | the middle of the sorted list; an even count: halfway between the two middle values | (58 + 60) ÷ 2 = 59 m |
  | 25th **percentile** | the share 0.25: a quarter of the way along | 0.25 × 8 = 2 places: between the 2nd and 3rd, 6 and 15 m |
  | Mean | no sorting: the sum ÷ the count | 481 ÷ 8 = 60.1 m |

  Row 3 is the recall line for the mean, which this deck uses here and
  on slide 48.
- Caption: "The **median**: as many values below it as above. A
  **percentile**: the value a given share of the way along the sorted
  list." 23 words. The second sentence is the `terms.json` definition,
  word for word, as P7 and P8 use it.
- Source: NEW. Rungs, median: picture (the cells), words (the caption),
  number (59 m), check (slide 48 and Check Yourself 4). Percentile:
  picture (the 2nd and 3rd cells), words (the caption), the rule "share ×
  N places" on the small case (row 2: 0.25 × 8 = 2), number on the file
  (slide 48: 0.25 × 128 304 = 32 076), check (the seminar's example 4
  prints it).
- Note: `**Say:**` no formula beyond share × N: sort, then count along.
  The mean needs no sorting. `**If asked:**` halfway between 6 and 15 is 10.5 m; libraries
  place it by other rules (Python's `statistics.quantiles` gives 8.25 m
  for these eight). With many values the rules agree. (~2.5 min)

**48 · The Median and the Mean of All **Elevations****
- `class: fill`; figure `viz_algo_sorted_elev.svg`: elevation (m)
  against place in the sorted list for the 128 304 real values, the
  median and the two quarter places marked; beside it a table:

  | | With the 4737 marks | Without |
  |--|--|--|
  | Median | 258.2 m | 269.4 m |
  | Mean | 443.0 m | 496.2 m |
- Caption: "A quarter of the way along: 106.4 m, the 25th
  **percentile**. Three quarters: 607.0 m." 15 words.
- Source: NEW.
- Note: `**Say:**` the marks move the mean by 53 m and the median by
  11 m. `**If asked:**` 128 304 values: the 64 152nd and 64 153rd are
  both 269.4 m. A quarter of 128 304 is 32 076: the 32 076th and
  32 077th are both 106.4 m. (~2 min)

### Part 4 · Cost (10.5 min), then Answer and Recap (3 min)

**49 · **Cost****
- Layout `section`; one line: "The steps an algorithm takes, as the list
  grows." (9 words) (~0.5 min)

**50 · The Logarithmic **Axis**** (recall slide 3)
- `class: fill`; the course's one drawing of a log axis
  (`explainers.py`) with this deck's numbers: four counts of steps for
  the 133 041 ids, each labelled in the figure: halving 18; a scan
  133 041; merge sort 2 096 728; selection sort 8 849 887 320. First on a
  linear axis, where three of them sit at zero, then on an axis whose
  marks are 1, 10, 100 … 10¹⁰.
- Caption: "Each mark is ten times the one below." 8 words.
- Note: `**Say:**` equal distances are equal factors. (~1.5 min)

**51 · Steps for *N*, *N* log₂ *N* and All **Pairs**** (`class: demo`)
- `<CostCurves class="fig-fill" />`: three curves on logarithmic axes,
  labelled "N (a scan)", "N log₂ N (how merge sort grows)" and
  "N (N − 1) ÷ 2 (all pairs: selection sort)".
- Caption: "The **cost**: how the steps grow with *N*. From 1000 to
  2000: 2, 2.2 and 4 times." 17 words.
- Note: `**Do:**` preset 8: 8, 24, 28. 1000: 1000, 9966, 499 500. 2000:
  2000, 21 932, 1 999 000. 10 000: 10 000, 132 877, 49 995 000. To the
  end: 133 041; 2 264 559; 8 849 887 320 (the readout adds N² =
  17 699 907 681: the pairs are half of it). Switch to linear axes: two
  curves lie on the floor. `**Say:**` twice the list, four times the
  pairs: that is "grows as N²". One tenfold step in N, from 1000 to
  10 000: N moves up one mark, the pairs two marks, N log₂ N a little
  more than one. N log₂ N is the size of merge sort's count, not the
  count: 2.26 million lies between the 2 096 728 counted and the bound
  2 394 738. (~3 min)

**52 · A List Twice as **Long**** (`QuickCheck`)
- Task: "A program compares every pair of rows and takes 10 s. On twice
  the rows it takes about …" Answer: 40 s. 20 words. (~1 min)

**53 · The Nearest Pair of **Stations****
- `class: fill`; figure `viz_algo_pairs_lt.svg`: the 22 stations with the
  code LH by longitude and latitude, each dot named, the 231 pairs as
  thin lines, the shortest in the accent: PALANGA and KLAIPEDA, 26.1 km.
- Caption: "22 stations: 231 distances. 133 041 stations: 8.85 × 10⁹
  distances, 47 min in plain Python." 15 words. (*measure* the minutes)
- Source: NEW.
- Note: `**Say:**` every pair, once: the triangle again, 22 × 21 ÷ 2.
  `**If asked:**` in the whole list the answer is 0 km: 1321 places carry
  two or more ids. (~2.5 min)

**54 · Track Finding at LHCb: Hits Joined in Pairs and **Triplets**** (CERN)
- Default, corner tag "CERN"; a diagram `viz_algo_track_hits.svg`: three
  detector planes with hits, the pairs between neighbouring planes as
  thin lines, one triplet lit as a track. Labels inside the figure: "a
  plane of the detector", "a hit: where a particle crossed a plane",
  "30 million collisions a second", "about 500 graphics cards" (both
  numbers from the paper's abstract, checked; "MHz" is not on the slide).
- `note-text`, two lines: "A **trigger** keeps or drops each collision,
  30 million a second. A **track**: one particle's hits on successive
  planes." and the address, "doi.org/10.1007/s41781-020-00039-7".
  23 words. The full citation (Allen, Comput. Softw. Big Sci. 4, 7, 2020)
  is on the lecture page; with it the slide would count 36.
- Note: `**Say:**` Allen is the first level of LHCb's trigger. Joining
  every hit with every hit grows as N². The trigger joins only hits in
  neighbouring planes and narrow windows, and does it in parallel.
  (~2 min)

**55 · The Steps to Find **Vilnius**** (Answer)
- Default; left, a table:

  | To find Vilnius | Steps | Needs |
  |--|--|--|
  | a scan | 41 656 | nothing |
  | halving | 17 (at most 18: log₂ 133 041 = 17.02) | a sorted list |
  | a dict | about 1 (Python's dict) | a hash and buckets |

  Right, the exit object: the ten largest counts per country code as
  horizontal bars (`viz_algo_tally_top.svg`).
- Note: `**Say:**` the opening's question, answered: each halving throws
  away half of what is left, and a hash computes the place. Then the
  line of 1.4. (~2 min)

**56 · **Recap****
- One table `| Part | You can now |`, rows equal to the section key
  words, in their order:
  - Searching: count the steps of a scan (N) and of halving (log₂ N);
    check that a list is sorted before halving it.
  - A Dict: compute a bucket from a key; count per key in one pass.
  - Sorting: sort by selection and by merging; read the median from the
    middle of a sorted list.
  - Cost: say how the steps grow (N, N log₂ N, N²) and predict a run
    time from a smaller run.
- (~1 min)

### Counts against the gates

| Gate | Value |
|--|--|
| Main-path slides | 56 (design section 2: 50 to 62) |
| `class: demo` | 6 (slides 16, 26, 30, 37, 43, 51) |
| `class: room` | 1 (slide 35) |
| `class: live` | 1 (slide 32) |
| `QuickCheck` | 5 (slides 12, 20, 27, 45, 52) |
| Recall slides | 3 (slides 8, 9, 50) |
| Clips | 0 |
| Machine check | two slides, as design 6.1 row 10 asks: slide 31 (`MachineCheck`, the answer beside the hand number) and slide 32 (`part="check"`); minutes 59.5–67, closing the second of four sections, 48.5 min before the end |
| Last new idea | the cost, slide 51, ending at minute 107; 8.5 min before the end |
| Words | no slide over 25 by the drafted text; the fullest are slides 6, 10, 14 and 46 (24 each) |
| `$$` blocks | none outside `FormulaSteps` |
| Stacked fractions | slides 11 and 40, the steps that define a quantity; ÷ everywhere else, "/" only in code |
| Percent, thousands | no space before %; thin space from five digits; the mixed columns of slides 17, 19, 32 and 46 spaced throughout |

**Skip list** (lecture page): first the 32-bar runs of slides 37 and 43;
then slide 38 (the seminar types the same sort); then the bucket-count
presses of slide 26; then slide 48's quarter places.

**A Business School block** can take slides 1–32 alone (Searching, A Dict
and the machine check, 67 min); slide 54 is the physics-specific one.

## 3. Demos

All on the kit of the design's 6.4 (`DemoFrame`, `DemoSlider`,
`DemoButtons` with `reset` last, `DemoReadout`, `useDemoSync`, `fmt.js`);
data by a `src` prop from `public/data/p06_*.json`; no data constant in a
component; one instruction line of at most 60 characters.

### 3.1 With the room (slide 35)

Eight volunteers, no props. Selection sort by height, two people compared
at a time, the room counting aloud: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28. Five
minutes: about two to bring eight people to the front and explain, three
for 28 comparisons. A second physical moment, in a note only: the paper
dictionary of slide 6 (10 openings for about 1000 pages), which is the
lecture's halving by hand.

### 3.2 NEW `HalvingSearch` (slide 16, priority 1)

- **Draws:** the sorted list as one horizontal bar, lines 1 to 133 041;
  the part still in play in the accent, the rest in `--dim`; a tick at
  the middle with its line number, id and name. Under it a second bar:
  the part still in play at full width, so the 12th halving can still be
  seen. Under that a scan bar that fills to the wanted line.
- **Controls:** preset buttons "Vilnius" (`LH000026730`, default),
  "Kaunas" (`LH000026629`), "first id" (`ACW00011604`), "last id"
  (`ZI000067991`), "not in the list" (`LH000026731`); "step"; "all
  steps"; "reset".
- **Readout:** step; ids left; the middle id; "smaller", "larger",
  "found" or "not found"; the scan's count; log₂ N = 17.02.
- **Numbers (checked):** Vilnius 17 steps, line 41 656, ids left as in
  1.2, middles, each with its place in the sorted list, `US1GAMT0005` (66 521), `CAN08205900` (33 260),
  `SF000298630` (49 890), `KZ000038444` (41 575), `MXN00024141` (45 732),
  `MXN00012201` (43 653), `MXN00007021` (42 614), `MXN00002020` (42 094),
  `ML000061270` (41 834), `LYM00062120` (41 704), `LH000026515` (41 639),
  `LT002970830` (41 671), `LH000026728` (41 655), `LOM00011826` (41 663),
  `LO000011934` (41 659), `LH000026737` (41 657), `LH000026730` (41 656).
  Kaunas 15 steps, line 41 651. First id 17 steps. Last id 18 steps. Not
  in the list: 17 steps; its scan: 133 041.
- **Data:** `p06_halving.json`: N and, per preset, the trace (ids left,
  middle line, middle id, name, verdict) and the scan count, written by
  the data script from the sorted ids. No id list in the browser.

### 3.3 NEW `SortSteps` (slides 37, 43; For the Curious; priority 1)

- **Draws:** bars with the station name under each and the elevation
  above; the two bars being compared in the accent; the sorted part in
  `--fg`, the rest in `--dim`. Merge mode: the levels as rows, a merged
  row filling under its two halves.
- **Controls:** prop `algorithm` ("selection", "insertion", "merge": one
  per slide, no chooser on the main path); "compare" (one comparison per
  click); "run"; three size buttons, "8", "16" and "32"; "reset".
- **Readout:** comparisons; swaps (selection) or moves (insertion).
- **Numbers (checked):** 8 bars (the eight of slide 34): selection 28 and
  3 swaps; merge 15; insertion 14 and 9 moves. 16 bars: 120 and 12; 42;
  38 and 24. 32 bars: 496 and 27; 116; 181 and 151.
- **Data:** `p06_sort.json`: the eight; the 32 Latvian stations (`LG`) in
  file order, the first 16 of them for the middle size.

### 3.4 NEW `CostCurves` (slide 51, priority 2: the lecture page's table as a static figure can stand in)

- **Draws:** N, N log₂ N and the pairs N (N − 1) ÷ 2 against N from 8 to
  133 041, both axes logarithmic (`useAxis`), each curve labelled with
  the algorithm it belongs to; a vertical marker at the slider's N with a
  dot on each curve.
- **Controls:** a slider for N (logarithmic travel); preset buttons 8,
  1000, 2000, 10 000, 133 041; a switch "linear axes"; "reset".
- **Readout:** N; N log₂ N; the pairs; "N² = …: the pairs are half of
  it".
- **Numbers (checked):** 8: 8, 24, 28 (N² 64). 1000: 1000, 9966, 499 500
  (1 000 000). 2000: 2000, 21 932, 1 999 000 (4 000 000). 10 000: 10 000,
  132 877, 49 995 000 (100 000 000). 133 041: 133 041; 2 264 559;
  8 849 887 320 (17 699 907 681).
- **Data:** none but N's range, as props; labels from `notation.json`.

### 3.5 NEW `HashBuckets` (slide 26, priority 2: slide 25 and the lookup table of the lecture page can stand in)

- **Draws:** the buckets as boxes in a row; an id shown as characters
  over codes, their sum, the division with its remainder, then the id
  moving into its bucket; in a lookup the comparisons inside the bucket
  lit one by one, and beside them a list scan's comparisons.
- **Controls:** "drop next id", "drop all" (the 22 ids with the code LH,
  file order); lookups "VILNIUS", "VARENA", "not a station"; four
  bucket buttons, "4", "8", "16" and "32"; "reset".
- **Readout:** sum; remainder; comparisons in the bucket; a scan's
  comparisons; the mean over the 22.
- **Numbers (checked):**

  | Buckets | Sizes of the buckets in use | Mean comparisons | VILNIUS | VARENA | `LH000026731` |
  |--|--|--|--|--|--|
  | 4 | 6, 7, 4, 5 | 3.4 | bucket 2: 4 | bucket 1: 7 | bucket 3: 5, "not there" |
  | 8 | 3, 1, 3, 1, 3, 6, 1, 4 | 2.4 | bucket 6: 1 | bucket 5: 6 | bucket 7: 4, "not there" |
  | 16 | the contents of 1.2: 11 in use, 5 empty | 1.8 | bucket 6: 1 | bucket 13: 3 | bucket 7: 4, "not there" |
  | 32 | the same 11 groups in buckets 18–29, 21 empty | 1.8 | bucket 22: 1 | bucket 29: 3 | bucket 23: 4, "not there" |

  A scan: VILNIUS 21, VARENA 22, `LH000026731` 22, mean 11.5. From 16 to
  32 buckets nothing changes, because the 22 sums lie between 594 and
  605; the note of slide 26 says so.
- **Data:** `p06_hash.json`: the 22 ids and names.

### 3.6 NEW `TallyByKey` (slide 30; reused in P7 for bins; priority 1)

- **Draws:** left, rows of the file (id and name) arriving one at a
  time; right, a tally table of key and count with a bar per key, the
  row walking to its key.
- **Controls:** "next row"; "all rows"; "reset". Props: `src`, `mode`
  ("key" here, "bins" in P7), `pin` (a key always shown: `LH`).
- **Readout:** rows read; keys so far.
- **Numbers (checked):** all rows: 133 041 read, 218 keys; the ten
  largest counts of 1.2 with the country names of `ghcnd-countries.txt`;
  LH 22.
- **Data:** `p06_tally.json`: 30 rows for the walk, drawn from the file
  with seed 2027 (in file order the first 78 000 keys would come in
  runs), and the full tally.

### 3.7 Static figures (`figures/src/algorithms.py`, all vector)

`viz_algo_opening`, `viz_algo_cells`, `viz_algo_halving_22`,
`viz_algo_buckets`, `viz_algo_merge_two`, `viz_algo_merge_levels`,
`viz_algo_triangle`, `viz_algo_sorted_elev` (a step line thinned to about
2000 points, no bitmap), `viz_algo_pairs_lt`, `viz_algo_track_hits`,
`viz_algo_tally_top`; `viz_algo_measured` for For the Curious; the log
axis of slide 50 comes from `explainers.py`. Diagram variant for cells,
halving, merge, buckets and hits; no title inside a plot. A figure that
shows the 22 names every dot, SOVETSK included, and draws no border.

## 4. Machine check and CERN link

### 4.1 The machine check (slides 31–32)

- **As a student writes it:** "Find which of these 2000 station ids are
  in GHCN's station list."
- **As a specification** (lecture page): the file's address; an id is
  characters 1–11 of a line; a match is exact and case-sensitive (1679
  ids contain lower-case letters, checked); the answer is the number
  found and the ids; report the run time.
- **The 2000 ids** (made by the data script, printed on the lecture
  page): `random.Random(2027)`; 1000 ids drawn from the list; 1000 more
  drawn and their last character replaced by the next one ("9" becomes
  "0"); shuffled. 1403 are in the list: the 1000, and 403 of the changed
  ones that are other stations' ids (checked).
- **Tools and date:** two current assistants, one with code execution
  and one without, run in the week before the lecture; the slide shows
  the real run with its date.
- **Expected, an expectation until the run confirms it:** membership
  tested with `in` on a list inside a loop or a comprehension:
  169 004 756 comparisons (at most 2000 × 133 041 = 2.7 × 10⁸), about
  0.8 s (*measure*). Also to look for: halving on the file as it comes
  (1392 by the lecture's loop, 1390 by `bisect`, not 1403); ids changed
  by `.upper()` or `.strip()`.
- **If the machine uses a set at once:** the slide shows that run; row 1
  of slide 32 keeps the list version as the contrast, and the check is
  unchanged.
- **The check:** count the comparisons; run a second method (a set:
  about 2000 lookups, 0.0002 s; the lecture's halving loop on the sorted
  list: 32 667 steps, 0.003 s); the answers must agree: 1403.
- **Which halving:** every count on the slides comes from the loop of
  slide 15 with a counter. `bisect.bisect_left` appears only in the
  seminar, which says once that it lands on a different id than the
  lecture's loop when the order is broken, so its miss counts differ
  (1321 against 1192 over all ids; 13 against 11 on the 2000).
- **Lecture page:** the full prompt, the answer and the three scripts
  (scan, set, halving with a counter) in a folded block under "Machine
  check".

### 4.2 The CERN link (slide 54)

- Allen, the first level of LHCb's trigger, runs on graphics cards at the
  full collision rate of 30 MHz, on about 500 cards (abstract of the
  paper, read today). R. Aaij et al., "Allen: A high-level trigger on
  GPUs for LHCb", Comput. Softw. Big Sci. 4, 7 (2020),
  `https://doi.org/10.1007/s41781-020-00039-7` (arXiv:1912.09161).
- The slide defines its own words for a mixed room: a trigger, a track
  (the `note-text` line), a hit and a plane (labels in the figure); the
  rate is written "30 million collisions a second".
- To check on the build day: that the address opens; that "pairs and
  triplets of hits" describes Allen's track seeding in the vertex
  detector (*verify* in the paper's section on the VELO, "Search by
  triplet"); the present number of cards.

## 5. Recap, For the Curious, Check Yourself, glossary

### 5.1 Recap

Slide 56, as listed.

### 5.2 For the Curious (0 min, after the Recap)

1. **Insertion Sort on the Eight **Elevations**** (`SortSteps`,
   `algorithm="insertion"`): 14 comparisons, 9 moves; on 32 bars 181
   against merge sort's 116.
2. **A Sum of Codes Is a Weak **Hash****: the 133 041 ids have only 305
   different sums; `LH000026730` and `LH000026703` give the same sum for
   any number of buckets. In 262 144 buckets the sum uses 305 of them and
   a lookup compares 601 ids on average; "multiply by 31, then add the
   code" uses 104 750 and compares 1.25 (checked). Python's own hash is
   of this second kind (*verify* its name and form).
3. **The Nearest Pair with a Sort **First****: Finland's 922 stations:
   424 581 distances for all pairs; sorted by latitude and compared only
   within 0.1°: 11 909 distances, the same pair, 24 m apart (checked).
4. **Halving ROOT's History of 99 890 **Commits**** (corrected 22 Dec
   2026; 60 000 was invented): 17 tests, since 2¹⁶ = 65 536 < 99 890 <
   2¹⁷ = 131 072; the count is Lecture 5's (`p5.json`).
5. **How Textbooks Write a **Cost****: O(N), O(N log N), O(N²): the
   growth without the factor.
6. **A List That Is Almost **Sorted****: Python's `sorted` on the file's
   order: 0.0006 s; on a shuffled copy: 0.02 s (*measure*). It looks for
   runs that are already in order.
7. **Seconds Measured Against ***N**** (the main-path slide of the first
   draft): `viz_algo_measured.svg`, run time (s) against N on log axes
   for a scan, merge sort and selection sort in plain Python at N = 500,
   1000, 2000, 4000, 8000 and (scan, merge sort) up to 133 041; selection
   sort's line continued dashed to 133 041 (about 4 min, extrapolated,
   against merge sort's 0.2 s; *measure*). Read in marks: one tenfold
   step in N moves the scan up one mark and selection sort two. The
   measurements are stored by the data script with the machine and the
   date.

### 5.3 Check Yourself (six `<MCQ>`, 0 min; question text in plain words and `code` spans only)

1. Halving finds an id in a sorted list of 1 000 000 ids in at most:
   20 steps (correct) / 1000 / 500 000 / 1 000 000.
2. A list grows from 1000 to 2000 values. Selection sort's comparisons
   grow about: 4 times (correct; 499 500 to 1 999 000) / 2 times /
   2.2 times / 1000 times.
3. Halving on a list that is not in order: may answer "not there" for an
   id that is there (correct) / stops with an error / takes N steps /
   sorts the list first.
4. The median of 3, 6, 15, 58, 60, 77, 106, 156: 59 (correct) / 58 /
   60 / 60.1.
5. The codes of `AB` are 65 and 66. With 16 buckets, the hash "sum of
   the codes, remainder after dividing by 16" gives bucket: 3 (correct;
   131 = 8 × 16 + 3) / 8 / 11 / 131.
6. `x in ids`, with `ids` a list of 133 041 values, costs at worst:
   133 041 comparisons (correct) / 18 / 1 / 17.02.

Answers and one line of reasoning each on the lecture page.

### 5.4 Glossary

First defined here (`terms.json`, week P6), with the slide that explains
each ("First on"):

| Term | First on |
|--|--|
| algorithm | What an Algorithm Is |
| array | A List in Memory: Numbered Cells |
| scan (linear search) | One Station Found by Scanning |
| halving (binary search) | Halving a Sorted List |
| log₂ | log₂ N: the Number of Halvings |
| dict | A dict: Values Found by a Key |
| hash | A Hash: an Id Turned into a Number |
| hash table | Sixteen Buckets for the 22 LH Stations |
| sort | Selection Sort: the Smallest to the Front |
| comparison | Selection Sort: the Smallest to the Front |
| median | The Median and a Percentile from the Sorted List |
| percentile | The Median and a Percentile from the Sorted List |
| cost | Steps for N, N log₂ N and All Pairs |

"Cost" and "percentile" are defined in visible text on their slides (the
caption of slide 51; the caption of slide 47), not in a note. The meaning
of "percentile" in `terms.json` is the course's one sentence, used word
for word in P6, P7 and P8: "the value a given share of the way along the
sorted list".

Also in this deck's table, in the list's own words (first defined
earlier): list, loop, mark, mean, remainder, logarithmic axis, tally.
New to `terms.json` if the list's owner agrees: set (slide 28), selection
sort, merge sort.

### 5.5 What the lecture page holds beyond the plan and the notes

The table "steps for N, N log₂ N and all pairs" (rows N = 8, 1 000,
2 000, 133 041: its columns mix four-digit and larger numbers, so every
number in them takes the thin space, 9 966 too); the lookup table of the 16
buckets (VILNIUS, VARENA, `LH000026731`: sum, bucket, comparisons, a
scan); the course's one rule for a percentile, written here first and
used by every data script of the course (P7's 1.7 and 19.4 °C and P8's
3550 and 4750 g are reprinted by it): "share × N places along the sorted
values; a whole number: halfway between that value and the next;
otherwise the next value up", and that libraries interpolate differently
on few values; the machine check's prompt, answer and three scripts; the 2000
ids' recipe; the full citation of Allen; the run times with machine and
date; "For the lecturer": a paper dictionary of about 1000 pages, no other
props.

## 6. The seminar: `seminar_06.md`, "Seminar 6 · Algorithms"

`<!-- ~120 min -->`. Library of the week: Python's standard library
(`time`, `bisect`). Nothing is handed out; the page fetches two open files
by code. Every output on the page is printed by a real run when the page
is built; the numbers below are today's and are marked.

### Part 1 · Set up (10 min)

1. A new, empty folder `algorithms`; then the fixed Part 1 block of
   `docs/seminar-page-recipe.md`, copied as it stands there (its one tested
   form of making `analysis`, chosen on Windows and macOS before any page
   is built; this brief does not pick it): `-c conda-forge`,
   `python=3.14`, the week's library, `conda activate analysis`, and
   `conda env export --from-history > environment.yml`. The week's
   library is Python's standard library (`time`, `bisect`, `statistics`,
   `collections`), so the block installs no package beyond `python=3.14`,
   and the page says so in one line.
2. A script `stations.py`, typed from the page: it downloads
   `ghcnd-stations.txt` with `urllib.request` if the file is not in the
   folder, reads it, and makes `ids = [line[:11] for line in lines]`.
   Source line, the licence row of the shared `ghcnd-stations` entry:
   NOAA NCEI; cite Menne et al. (2012), doi:10.7289/V5D21VHZ; no licence
   named, not CC0.
   **Check:** `len(ids)` prints about 133 000 (133 041 on 17 Dec 2026);
   the room writes down today's number.

### Part 2 · Showcase (60 min, five examples and the card)

**2. A scan and its time.**
Idea: a loop with a counter and a clock.
Outline: `time.perf_counter()` before and after a scan for
`"LH000026730"`; then `ids.index(...)`.
Output: 41 656 steps; about 0.5 ms (*measure*).
**Notice:** `index` and `in` are the same scan, written shorter.
**Ask the room:** which id costs the most?

**3. Halving with `bisect`, and the order it trusts.**
Idea: halving is one library call; it does not check the order.
Outline: `ids == sorted(ids)` (False); a loop that counts the places
where an id is smaller than the one before (8); `bisect.bisect_left` on
the file's order for every id (1321 not found, checked); `ids.sort()`,
again (0); one search timed (about 1 µs against 0.5 ms, *measure*).
One sentence on the page: the lecture's loop stops when it reads the
wanted id, `bisect_left` always halves to the end, so on a list that is
out of order the two land on different ids and miss different numbers
(1192 on the lecture's slide, 1321 here).
**Notice:** no error, only wrong answers.
**Ask the room:** how would you have noticed without the second run?

**4. Sorting by a column: the two ends, the median, a percentile.**
Idea: `sorted` with a `key`; the mark comes first.
Outline: `rows = [(float(line[31:37]), line[41:71].strip()) for …]`;
`sorted(rows)[:3]` (three times −999.9); the marks counted (4737) and
dropped; the lowest value left (−350.0 m, GHOR SAFI) and the largest
(5033.0 m, KAZBEK MOUNTAIN, printed with its latitude and longitude:
42.7000, 44.5170); the median by the middle of the sorted list and by
`statistics.median` (269.4 m); the value a quarter of the way along
(106.4 m); the mean with and without the marks (443.0 and 496.2 m). Then
the lecture's selection sort, typed, timed on 1000, 2000 and 4000
elevations beside `sorted` (*measure*; about 0.01, 0.05, 0.2 s: four
times per doubling).
**Notice:** the time of the hand-written sort quadruples; `sorted`
barely moves. The largest value's coordinates are a mountain's summit
(*verify* the station's real height before the page says more).
**Ask the room:** how long for all 133 041?

**5. A dict keyed by id, and a tally.**
Idea: a lookup without a scan; a count per key in one pass.
Outline: `station = {line[:11]: line for line in lines}`;
`station["LH000026730"]`; a tally of `line[:2]` with a plain dict, then
`collections.Counter(...).most_common(5)`; 100 000 lookups in the dict
and 100 lookups in the list, timed (*measure*).
Output: 218 codes; US 78 570, AS 17 088, CA 9906, BR 5989, MX 5249.
**Notice:** FIPS codes: `AS` is Australia, `LH` Lithuania; and the code
is the file's label: one of the 22 `LH` lines, SOVETSK, lies in
Kaliningrad.
**Ask the room:** which countries have one station? (40 codes.)

**6. The machine check, live.**
Idea: the lecture's prompt, run now, and checked.
Outline: the 2000 ids made by the four lines of 4.1 (typed); the prompt
"Find which of these 2000 station ids are in GHCN's station list" given
to an assistant; its script saved as `machine.py` and run with a clock;
the same with `set(ids)`; both counts printed.
Output: 1403 both times; about 0.8 s and 0.0002 s (*measure*).
**Notice:** what the machine chose, and whether it said why.
**Ask the room:** what would 2 million ids against this list cost each
way?

**7. Library card.**
`time.perf_counter`, `list.index`, `in`, `sorted(…, key=…)`, `list.sort`,
`bisect.bisect_left`, `statistics.median`, `dict`, `set`,
`collections.Counter`, each with the one line used above.

### Part 3 · The problem, in pairs (35 min)

**8. Which two airports of Germany are nearest to each other, and how
many distances did it take to find them?**

File: OurAirports `airports.csv`,
`https://davidmegginson.github.io/ourairports-data/airports.csv`, public
domain (*verify* on ourairports.com/data); 86 551 rows and 19 columns on
17 Dec 2026 (checked; it changes daily); read with the `csv` module. The
function for the distance in km between two points (the haversine
expression) is typed from the page: it is not the lesson.

1. **Predict.** Germany has 1435 rows (`iso_country` is `DE`). Before
   any code: how many distances for all pairs (1435 × 1434 ÷ 2 =
   1 028 895), and how many seconds, from the rate of one timed distance?
2. **Solve.** LLMs are expected. All pairs first; the count of distances
   printed with the answer.
3. **Check the machine's work.**
   - The count of distances against the prediction.
   - The same code on Lithuania's 77 rows (`iso_country` is `LT`: this
     file uses ISO codes, the station list FIPS; 2926 distances) against
     a search by eye in the sorted output: Paluknys Heli Base and
     Paluknys Airfield, 0.92 km (checked).
   - Which rows it counted: the column `type` holds heliports and closed
     airfields. All 1435 rows: two entries of one hospital helipad in
     Frankfurt, 81 m apart. Airports only (small, medium, large; 841
     rows, 353 220 distances): Teck Glider Field and Nabern-Teck
     Airfield, 0.50 km (checked).
   - Whether it imported a package that is not in the environment.
4. **Hand in.** The fixed hand-in block of `docs/seminar-page-recipe.md`,
   as every seminar page has it: the script, `environment.yml`, one
   result line, and the check log of three lines, "the prediction, the
   check, its number", added to the student's `AI_USE.md`, kept from
   Seminar 1 on. Here: the result line names the pair, the distance, the
   rows counted and why, the number of distances and the seconds, and
   what all 86 551 rows would cost (3.75 × 10⁹ distances); the check log
   reads, for example, "predicted 1 028 895 distances; counted by the
   script; 1 028 895".

Folded hints: the pairs loop of the lecture's selection sort; sorting by
latitude and comparing only rows within 0.1° (one degree of latitude is
111 km). Folded solution: both versions with their counts.

### Part 4 · Show and discuss (15 min)

**9. Three questions about the pairs' answers.** Which rows did you
count, and did the machine ask? Whose count of distances is below
1 028 895, and is the answer the same? What in `airports.csv` is not
known (the elevation is in feet and empty on 15 066 rows, checked)?

### Optional, if the room is fast

**10. The nearest pair of weather stations in Finland.** 922 stations,
424 581 distances; the nearest are 24 m apart, two ids at one airfield;
with the latitude band 11 909 distances (checked). In the Netherlands one
pair is 0 km apart: one place under two ids.

### The project step

In the student's own repository: time each step of the analysis with
`time.perf_counter`; name the slowest step and how its cost grows with
the number of rows (N, N log₂ N or N²) in one line of the README.

## 7. Timing, gates, facts to verify

### 7.1 Timing (by the notes)

Re-timed on the course's one convention (shared brief): a demo slide 3 min
plus 1 per predicted press beyond three; a `FormulaSteps` slide 2 to 3; the
room 5 to 8, stated; clips counted. Aim 110 to 118.

| Block | Slides | Minutes | From–to |
|--|--|--|--|
| Opening | 1–4 | 6.5 | 0–6.5 |
| Searching | 5–21 | 33.5 | 6.5–40 |
| A Dict | 22–30 | 19.5 | 40–59.5 |
| The machine check | 31–32 | 7.5 | 59.5–67 |
| Sorting | 33–48 | 35 | 67–102 |
| Cost | 49–54 | 10.5 | 102–112.5 |
| Answer, Recap | 55–56 | 3 | 112.5–115.5 |
| **Main path** | **56** | **115.5** | |

The demos by the convention, with the presses the room predicts:

| Slide | Demo | Predicted presses | Minutes |
|--|--|--|--|
| 16 | `HalvingSearch` | ids left after step 1; steps for "last id"; steps for "not in the list" | 3 |
| 26 | `HashBuckets` | VILNIUS's comparisons; "not a station"; the average at 8 buckets; the average at 32 | 4 |
| 30 | `TallyByKey` | the largest code after "all rows"; the count of keys | 3 |
| 37 | `SortSteps`, selection | the bar that goes to the front; 496 on 32 bars | 3 |
| 43 | `SortSteps`, merge | 15 on 8; 116 on 32 | 3 |
| 51 | `CostCurves` | the pairs from 1000 to 2000; marks moved from 1000 to 10 000; the linear axes | 3 |

The other presses of each note (the 17 steps of slide 16, the six rows of
slide 30, the 4 buckets of slide 26) are shown, not predicted, and cost
nothing extra. `FormulaSteps` slides: 11 (2), 18 (3), 24 (3), 40 (2), 44
(2.5), all inside 2 to 3. The room (slide 35): 5 min, stated in its note
and in 3.1 (two to bring eight people forward, three for 28
comparisons). Clips: none.

Inside it: demos 19 min; with the room 5; quick checks 5; recall slides
5; the machine check 7.5; the CERN link 2; the data card 3. For the
Curious, Check Yourself, Glossary and Symbols: 0 min. Seminar: 120 min
(10 + 60 + 35 + 15).

Costs changed by the review: slide 15 from 2.5 to 4 min (a ten-line loop,
run and edited live); the live check from 2 to 3.5 (two scripts run and
timed); slide 11 from 1.5 to 2 and slide 47 from 2 to 2.5 (a small case
each); slide 38 from 2 to 2.5; the room slide stays at 5 with its second
half gone. Paid for by three slides off the main path (decision 4:
−5.5 min).

### 7.2 Gates

`pnpm qa --only 06-algorithms-and-data-structures` (overflow, fidelity,
the style checker failing); `pnpm timing:check`; `node
scripts/check-demos.mjs` for the five new components;
`node scripts/slide-words.mjs 06-algorithms-and-data-structures --max 25`;
`pnpm qa:runners --only 06-algorithms-and-data-structures` (five runner
blocks: slides 9, 10, 15, 29, 38; each printed value checked against its
comment); `mkdocs build --strict` without `-q`;
contact sheets read in batches. Heavy renders inside
`flock /tmp/slidev-stage-shots.lock`. Magic-move (slide 23), the
click-built figures (slides 14, 39, 41), the click-built tables (slides
7, 47) and the two-column table of slide 17 are looked at on every click.

**Run times come from the data script, not from this brief.** Every
number on a slide that depends on a run time (the Seconds column of slide
32; "47 min" on slide 53; in notes: "about 5000 times" and "about 270
times" on slide 32, "about 4 min" on slide 40, "0.2 s" on slide 44,
"3.8 MB" on slide 28; For the Curious 6 and 7) is written by
`p06_stations.py` into `p06_measured.json` with the machine and the date
and printed as one table. The script's `--check` mode reads the deck
source and fails when one of these numbers differs from the stored one,
so a caption cannot keep a value that was never measured.

### 7.3 House rules that bind this deck

No library call on a slide (the one exception: the machine's own line on
slide 31, read aloud in its caption). No question as a title; questions go
to `**Ask:**`. No slogan. No visible reference to another lecture. U+2212
in −999.9 and −350.0; the hyphen only in the file's own `-999.9` in code
type. Every figure vector. `python`, never `python3`. The deck never sends
the room to a file. Names as the file writes them. "The 22 stations with
the code LH", never "the 22 Lithuanian stations"; "5033.0 m in the file",
never "the highest station".

### 7.4 Facts to verify before or at the build

1. The file on the build day: lines, bytes, the line of Vilnius, the 8
   breaks of order, the 4737 marks (the data script reprints all of 1.2
   and fails on a change).
2. NOAA's terms for GHCN-Daily: the card takes the licence row of the
   shared `datasets.json` entry (1.1); check on the build day that NOAA's
   record `gov.noaa.ncdc:C00861` still reads as quoted there and still has
   no WMO Resolution 40 sentence.
3. Knuth's sentence on slide 2: wording and place.
4. Every run time marked *measure*, on the lecturer's laptop (7.2): the
   scan, one halving, the 2000 ids three ways, selection and merge sort
   at five sizes, distances per second (so "47 min" and "about 4 min"),
   the memory of the three containers.
5. The machine's real answer to the prompt, on two tools, with the date;
   whether it scans a list (the expectation) or uses a set; the caption
   of slide 31 then reads the machine's real line.
6. Allen: that the address opens; "pairs and triplets" against the
   paper's VELO section ("Search by triplet"); the number of graphics
   cards today; 30 MHz (in the abstract, read 17 Dec 2026).
7. Slide 54's diagram against a figure of the paper (planes, hits,
   windows), so the drawing shows what Allen does.
8. The 2000 ids' recipe gives 1403 on the build day's file, 1392 by the
   lecture's loop on the file as it comes.
9. KAZBEK MOUNTAIN, `GG000037334`: that 42.7000 N, 44.5170 E is the
   summit of Mount Kazbek; the summit's published heights (5033 m in
   older sources, 5054 m in newer ones); where the weather station stood
   and at what height (about 3650 m). Until then
   slide 46 says only "5033.0 m in the file", and the note's sentence
   about the station is left out.
10. SOVETSK, `LH000026614`, 55.08 N, 21.93 E: Sovetsk in Kaliningrad
    Oblast, on a map.
11. OurAirports: the licence line; rows on the build day; Germany's and
    Lithuania's nearest pairs again (the file changes daily).
12. Python's `statistics.quantiles` on the eight (8.25 m "exclusive",
    12.75 m "inclusive", computed 17 Dec with Python 3.14.4) on the build
    day's Python; the name and form of Python's string hash (For the
    Curious 2).
13. Slide 17 rendered: the nine-row table and the six-row table inside
    the frame with 25 px to spare.
14. The archive step for the 2026 files `06_Version_Control.md` and
    `seminar_06.md` before this deck takes the number 6.

Settled in this revision, no longer open: the `HashBuckets` counts for 4,
8 and 32 buckets (computed, 3.5); which Python the P4 deck already has
(checked against the P4 brief; the list is at the head of section 2).

### 7.5 Requests to the owners of shared files

This brief edits none of them.

1. `notation.json` (settled by the merged registry, kept here as the
   record): *i*, "Python counts from 0", first in P4, restated only where
   code shows positions (P6 slide 8; in P8 it moves to the note); "≤: at
   most", first on P6 slide 18 with one reading line; "<" first in P4 as
   code. P6 adds no other symbol beyond *N* and log₂ *N*.
2. The design, section 2 (P6): the part order and minutes of decision 1;
   the machine check after A Dict; the room demo without "one found by
   halving" (section 7 of the design too); the bridge "then halved to 17"
   (18 is the most any id needs).
3. The design, section 9, `CostCurves`: the third curve is the pairs,
   N (N − 1) ÷ 2, with N² in the readout (decision 7).
4. `terms.json`: "set", "selection sort", "merge sort" (not in the
   design's list for P6). "Percentile" is settled: "the value a given
   share of the way along the sorted list", word for word in P6, P7 and
   P8; quartiles and box plot are P7's.
5. `datasets.json`, the entry `ghcnd-stations` (written once by the
   shared brief): common rows maker, address, licence (the `ghcn-vilnius`
   row, 1.1), size (11 441 526 bytes on 17 Dec 2026), mark (`-999.9`
   elevation, 4737 lines); per-deck fields `columns_used` and
   `row_verbatim` as in 1.1; and the sentence "the code is the file's
   label, not a border", for any later deck that shows the `LH` lines.
6. The `FormulaSteps` subset (`\div`, `\frac`, `\times`, `\approx`,
   `\leftarrow`, `|`, `e^{}`, `%`): this deck also needs `\log_2`, `\le`,
   `<`, `^{}` on the base 2, `\text{}`, `\ldots`, `\quad` and `\,` (the
   last one forced by the thin-space rule of style guide section 5). If
   the owner keeps the subset as stated, slide 44 moves its "(counted:
   15)" and "(counted: 2 096 728)" into the note and the caption (no
   `\quad`, no `\text{}`), slide 40's general sum writes the character "…"
   in place of `\ldots`, and `\log_2`, `\le` and `\,` go back to the
   subset's owner before the build: slides 18 and 44 cannot do without
   them.

## 8. Critic notes

All 25 issues of the review were taken. Where the fix differs from the one
proposed, or the premise did not hold when the numbers were computed:

- **2 (Kazbek).** Taken as proposed. One thing more, from memory and
  marked *verify*: 5033 m is a height that older sources give for the
  summit itself, so the file's number is probably the mountain's, with
  the mountain's coordinates (7.4, item 9).
- **3 (the average of a scan).** "On average" stays, with its small case:
  four ids, (1 + 2 + 3 + 4) ÷ 4 = 2.5 = (1 + 4) ÷ 2. The reason given is
  "evenly spaced, so the mean is halfway between the first and the last",
  which needs no sum formula; the sum 1 + 2 + … + N is still first built
  on slides 39–40. The 2N line is the fourth row of slide 19's table.
- **7 (the 18-row table).** Two columns of nine; the 2^k card has the six
  rows proposed. The design's ledger says "a table of 18 rows": it is
  still 18 values.
- **8 (percentile).** Kept in this deck (decision 9), with the click on
  the eight as proposed. The first draft's method was "the value at place
  p × n, rounded up"; the rule is now named (5.5), as "share × N places",
  the course's one rule. The slides show only
  percentiles on which every rule agrees; the 90th (1461.0 against
  1460.97) is on no slide.
- **10 (the last part).** Option (a), taken further: the counts for N
  moved to their sorts (decision 3), so the last part has no formula.
  The Dict part keeps its lookup demo and the set; the lookup table and
  the measured plot left the main path.
- **11 (repeated numbers).** The table of slide 41 is the demo's presets
  and a table on the lecture page. The freed minutes went to the honest
  costs of issue 20, not to the dict part, which the reorder already
  moved out of the last half hour. 8.85 × 10⁹ still appears four times
  (slides 40, 50, 51, 53): it is the one count that selection sort, the
  curve and the nearest pair share. 1.77 × 10¹⁰ is in one readout;
  2.26 million in one readout and one note.
- **13 (three numbers for one thing).** Computed for the fix: the
  lecture's loop on the file as it comes finds 1392 of the 2000 and
  misses 11. The 13 of the proposed caption is `bisect`'s. The rows are
  labelled "the lecture's halving loop", not "the halving of slide 15": a
  slide number in visible text goes stale when a slide is added.
- **15 (new Python).** `break` is in the caption of slide 10. On slide 15
  three separate assignments and the counter make 12 lines, so the block
  prints each middle instead of counting (10 lines); its output is the
  picture of slide 14. The swap is in the caption of slide 38 with the
  letters x and y, since `a` is the registry's slope. `range`, which the
  review did not list and the P4 brief does not have, is explained in
  comments on its two lines.
- **17 (numbering from 0).** Reworded here (decision 8); the registry is
  another owner's file (7.5).
- **18 (25 words).** Slide 6 as proposed: 24. Counting also showed that
  slide 7, the five numbered steps of L03, had 39 words and that the
  room slide and the CERN slide were over; all three are rebuilt (a trace
  table; steps on one line; the address without the full citation).
- **19 (CERN).** The two definitions are on the slide; "hit" and "plane"
  are labels in the figure. The citation line could not stay beside them
  within 25 words, so the slide keeps the address and the lecture page
  the citation.
- **20 (timing).** The card search is dropped, not moved to the seminar:
  the seminar's form has no room activity.
- **21 (32 buckets).** The premise of the fix did not hold. Computed: the
  22 sums lie between 594 and 605, so 32 buckets hold the same 11 groups
  as 16, and the mean stays 1.8. The first draft's "To 32: they fall" was
  wrong too. The demo keeps the 32 button, and the note says why nothing
  changes; the 4- and 8-bucket counts (3.4 and 2.4) carry "fewer buckets,
  more comparisons". The Answer slide says "about 1 (Python's dict)".
- **22 (loose arithmetic, run times).** 496 ÷ 28 = 17.7 is in the note.
  The doubt about merge sort's 0.17 s did not hold: a second run on the
  planning workstation gave 0.18 s for the 133 041 ids in plain Python.
  It stays *measure*, and 7.2 makes the data script the only source of
  run times.
- **24 (sorted list).** As proposed; in addition the prelude's comment
  and slide 16's note say that the ids are sorted first.

## 9. Cross-course coherence fixes (17 Dec 2026)

What each of the nine fixes changed in this brief; everything else stands.

1. **Division.** Stated in the head of section 2: a stacked fraction in
   the `FormulaSteps` steps that define a quantity (slides 11, 40), ÷ in
   running arithmetic, "/" only in code and paths; the fraction bar is
   P1's. The size and bucket buttons of `SortSteps` and `HashBuckets`
   are now written as separate buttons, not "8 / 16 / 32". The commands
   this deck needs beyond the stated `FormulaSteps` subset are a request
   (7.5, item 6).
2. **Percent and thousands.** "3.6%" and "59%" (1.1, 1.2, slides 30, 46).
   Four-digit numbers stay closed in running text; the mixed columns get
   the thin space throughout: slide 17 (8 315, 4 157, 2 078, 1 039),
   slide 19 (1 000), slide 32 (about 2 000), slide 46 (4 737, 4 738), and
   the lecture page's table of 5.5.
3. **Percentile.** The `terms.json` sentence, "the value a given share of
   the way along the sorted list", stands word for word in the caption of
   slide 47 (23 words); row 2 shows the rule on the eight (0.25 × 8 = 2
   places); 5.5 writes the course's one numeric rule as "share × N
   places", which the P7 and P8 data scripts reuse. This deck says neither
   "quartile" nor "box plot".
4. **Data card.** The licence row of `ghcnd-stations` is the shared
   `ghcn-vilnius` row (NOAA's record as P7 quotes it, plus "no licence
   named; not CC0"; no WMO sentence); size and mark are common rows,
   `columns_used` and `row_verbatim` per-deck fields; the seminar's source
   line and 7.4 item 2 follow it.
5. **Registry.** ≤ is introduced on slide 18 with the reading line "≤
   reads 'at most'" and its line read aloud in the note; "<" is P4's;
   *i* and counting from 0 as the merged `notation.json` has them
   (decision 8, 7.5 item 1).
6. **Seminar page.** Part 1 copies the recipe's fixed block (form decided
   there, `python=3.14`, standard library only, `conda activate
   analysis`, `environment.yml`); the hand-in copies the recipe's fixed
   block with the check log of three lines in `AI_USE.md`, which this page
   lacked.
7. **Timing.** Re-timed on the convention: slide 26 has four predicted
   presses, so 4 min; main path 115.5 min (aim 110 to 118), 56 slides.
   The machine check is the two slides of design 6.1 row 10 (slide 31
   the answer beside the hand number, slide 32 `part="check"`), minutes
   59.5–67, 48.5 min before the end. Decisions 1 and 2, the gates, the
   Business School block (67 min) and 7.1 carry the new minutes.
8. **Links in words.** The lecture page names lectures by title as links,
   the notion in brackets; the data-set slide's `**Say:**` names the
   notion and no week.
9. **Python on slides.** This deck is one whose object is code, so its
   five runner blocks stand; every derived number goes through
   `FormulaSteps` (head of section 2).

## 10. Corrections of 22 December 2026

After the review of the whole course
(`docs/superpowers/specs/2026-12-22-course-2027-review.md`, items 6.1 to
6.5, errors 3, 4 and 13). Where this section and sections 2 to 7 differ,
this one holds. New numbers are in `p6.json` (keys in brackets).

1. **One rule for the most steps of halving.** After k steps at most
   N ÷ 2^k ids are left; k steps are enough once N < 2^k: 8 ids 4, 22 ids
   5, 1000 ids 10, 1024 ids 11, 131 072 ids 18, 133 041 ids 18, 266 082
   ids 19 (`halving_enough`; the loop run for every id gives the same,
   `halving_longest_counted`). The slide "The Most Steps Halving Needs"
   replaces the table of slide 19; the quick check asks for 1024 ids. The
   log₂ slide keeps the number of halvings alone, with log₂ 12 = 3.58 as
   the step to 17.02.
2. **≤ moves to the merge sort slide**, its first use now.
3. **The dict's "about 1" derived:** a new slide, 1 + (others in the
   bucket) ÷ 2, against the counts (`hash_rule_counted`).
4. **The sort counted with the lookups:** a new slide; the sort pays from
   the 32nd lookup on, 2 096 728 ÷ (66 521 − 18) = 31.5
   (`lookups_scan_sort`, `lookups_crossing`). It stands after merge sort's
   count, not on the machine check: the 2 096 728 is derived only there.
   The check's row 3 says "the sort not counted".
5. **The order check and the run-time prediction**, which the Recap
   claims, have a slide each (`order_check`, `predict_selection`).
6. **Selection sort in Python moves to For the Curious**, to pay for part
   of the minutes; the seminar types the same loop, with a line that
   explains it.
7. **The whole list is counted with another hash** ("multiply by 31, then
   add the code"), and the slide of item 3 says so in its table: with the
   sum of the codes the count would be 601, not 1.25 (`hash_262144_sum`,
   `hash_262144_poly31`).
8. **The nearest pair of stations moves to For the Curious** (2.5 min),
   before the version with a sort first; Seminar 6's problem is the same
   search.
9. **ROOT's history** (5.2, item 4) also shows where commits and ids
   differ: 131 072 commits take 17 tests, as many ids up to 18 steps, since
   the last id left still has to be read (`root_history_halving`).

The built deck: 58 slides on the main path, 120.5 min (opening 6.5,
Searching 36.5, A Dict 21, the machine check 7.5, Sorting 36, Cost 10,
answer and recap 3). New slide numbers: the order check 22, a bucket's
comparisons 28, many lookups 47, the prediction 54; For the Curious from
59. The skip list is on the lecture page.
