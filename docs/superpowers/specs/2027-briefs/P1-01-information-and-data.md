# Build brief · P1 · Information and Data

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (called "the
design" below) and `docs/style-guide.md`. Revised the same day after a
critic's review (21 issues; what was done with each is in section 11, and
what was not followed, with the reason, in the Critic notes of section 12),
and again for the eight cross-course coherence fixes (what each changed
here is in section 13). Where this brief and the design disagree, the design holds; the eight
decisions that depart from it are listed in section 9, and the lines of the
design, the style guide and the shared files that must change before this
deck is built are listed in section 11.

Marks on numbers: **(checked)** = computed on 17 Dec 2026 from the file
fetched that day at its public address, by the brief's session or by the
review's (the Vilnius file had the same SHA-256 in both; scripts and files in
a temp folder outside the repository, nothing committed); *verify* = from the
2026 decks, from memory or from a published value; *to run* = produced when
the deck is built. In the tables of this brief "→" means "rounded for the
slide"; on a slide the sign is ≈ (section 2).

## 0. After the interactive pass (22 December 2026)

The deck as built differs from the sections below in these points; the deck
and its lecture page (`lectures/workbook/docs/lectures/lecture_1.md`) hold.

- **Slide numbers.** Slide 9 is now a demo, `Doublings`, and takes over
  slide 14 ("The Bits That Number 31 Days, Then 51 041 Rows"), which left
  the deck. Every slide from 15 on is one lower than written here: the
  Quick checks are 14, 18, 30, 37, 52; the demos 9, 13, 20, 22, 33, 36, 54;
  the machine check 43–45 (it starts at minute 80.0, as before); the
  answer 56; the recap 57. The main path has 58 slides and 114.5 min.
- **The ladder "bits needed to number things"** is now: picture, words and
  number on slide 9 (the demo: 3 bits, 8 patterns, too few for 31 days; 5
  bits, 32, enough; the 51 041 rows: 16 bits, 65 536, 14 495 unused); check
  on slide 14 (366 days: 9 bits). "16 bits, two bytes" is said on slide 11.
- **`Doublings`** (`components/Doublings.vue`, data `p01_bits.json`): a
  slider "bits" (1 to 16), buttons "31 days" and "51 041 rows", reset; a
  strip of boxes, eight to a row, the last "too few" and the first
  "enough" marked. Over each box its number of bits ("3 bits"), not a
  power of two: slide 10 introduces 2<sup>k</sup>. The slide's caption
  asks "How many bits number 31 days? And 51 041 rows?".
- **`TwoAnswers`** has three views. Steps (slide 33): two rows of buttons
  in place of the two switches, "divide by" (26 days measured, all 31
  days) and "then by 10" (yes, no); instruction "Change a step and read
  the mean." Blanks (slide 54): as in 3.4, with the stops 17.0, 24.7 and
  28.2 under the slider. Flags (slide 36, new; data
  `p01_flagged_months.json`): July 1904 and August 1911 with the
  `X`-flagged maximum left in or left out: 23.9 and 19.1 °C; 28.8 and
  23.0 °C. The table of the two rows that stood on that slide is its
  caption now.
- **`BitBulbs` and `TextBytes`** are as their header comments say, not as
  3.2 and 3.3: the bulbs stay clickable with 16 and 32 bits; the names of
  the ASCII codes come from `p01_ascii.json`; `TextBytes` offers the words
  `Vilnius`, `Šiauliai`, `°C` and the change `204 → 205` as buttons, from
  its data files.
- **Static figures.** `viz_p01_doublings_31.svg` and
  `viz_p01_doublings_51041.svg` are no longer on a slide; the files and
  their code in `figures/src/p01_figures.py` are kept.

### After the review of the same day

- **Slide numbers.** One slide is new (11), two left the main path and one
  moved, so the numbers of the list above are again out of date. The main
  path has 57 slides and 115.0 min: demos 9, 14, 20, 22, 32, 35, 52; Quick
  checks 15, 18, 36, 50; the machine check 43–44, still from minute 80.0;
  the answer 55; the recap 56.
- **Place values are derived** (slide 11, "A New Place When the Patterns Run
  Out"): counting by tens and by bulbs, a new place opens when the patterns
  have run out and is worth their number. Slide 12 then writes 26 by tens
  and by twos; 31 is for the room to predict with `BitBulbs`. `BitBulbs` has a button "+1" (7 to 8, 31 to 32).
- **"What an LLM Is Not"** (slide 41) follows "How an Answer About a File Is
  Made" and names a recorded run in each of its three rows. "Not a
  database" and "Not a calculator" are cut: no run shows them. For the
  second, a run with values pasted into a chat without code is still to do.
- **ATLAS and CMS** (slide 54) follow "What Goes with the Number 24.7 °C":
  each number with the two parts of its uncertainty side by side, not
  joined; the joining rule belongs to P9.
- **Off the main path:** "`A` and `a` Differ in One Bit" is in For the
  Curious; the Quick check on the share of calendar days with a row is cut
  (its numbers are on the lecture page).

## 1. Header

| | |
|--|--|
| Week | P1, first of 14 teaching weeks |
| Title | Information and Data |
| Slug | `01-information-and-data` |
| Source file | `lectures/content/slides/01_Information_and_Data.md` (new; the 2026 `01_Orientation.md` keeps its slug `01-orientation` until the 2026 decks move to their archive prefix) |
| Manifest | `{"slug": "01-information-and-data", "title": "Information and Data", "block": "A", "srcs": ["01_Information_and_Data.md"], "style": 2027, "timing": "notes", "seminar": 1, "draft": true}` |
| Cover frontmatter | `layout: cover`, `title: Information and Data`, `aims: [tool-agnosticism, reproducibility, automation, data-and-files]` |
| Lecture page | `lectures/workbook/docs/lectures/lecture_1.md` (rewritten) |
| Seminar page | `lectures/workbook/docs/seminars/seminar_01.md` (rewritten from Seminars 1 and 3) |
| Data script | `figures/src/p01_information_and_data.py` → `public/data/p01_july2025.json`, `public/data/p01_lines.json` |
| Glossary | `lectures/content/glossary/01.md`, meanings from `terms.json` |

### 1.1 The data set (entry for `datasets.json`, key `ghcn-vilnius`)

The shared `datasets.json` brief writes the entry once, for every deck
that shows the file (P1, P6's licence row, P7, P10): the common rows
(maker, address, licence, size, mark) are the same words in every deck;
this deck adds only its per-deck fields `columns_used` (`DATE`, `TMAX`,
`TMAX_ATTRIBUTES`, `TAVG`, `TAVG_ATTRIBUTES`) and `row_verbatim` (line
12 191, below). The station list of slide 22 is the entry
`ghcnd-stations` (P6's 1.1), with the same licence row.

| Field | Value |
|--|--|
| What | One row per day at the Vilnius weather station (54.6331° N, 25.1° E, 156 m): precipitation, snow depth, daily maximum, minimum and mean temperature |
| Who made it | NOAA National Centers for Environmental Information, GHCN-Daily, station `LH000026730`; the values reach NOAA from three sources (letters `r`, `E`, `S` in the file) |
| Address | `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv` (200 on 17 Dec 2026; the server's Last-Modified was 15 Dec 2026, checked) |
| Rule of the file | In two places, neither of them the file (all checked). **Units and flag letters:** `https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt`, version 3.35, section III: `TMAX = Maximum temperature (tenths of degrees C)` and the meaning of every flag letter; the section is written for the fixed-width `.dly` form of the record. **The order of the three flags:** `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/doc/GHCND_documentation.pdf`, section B: "Observation(s) \| Measurement Flag \| Quality Flag \| Source Flag \| Time of Observation". The folder's own `doc/readme.txt` is the same `.dly` readme at version 3.34 and does not describe this CSV; the PDF is written for NOAA's order form and gives the unit as the user's choice. The wide layout itself (one column and one `…_ATTRIBUTES` column per element) is named only by the file's first line |
| Licence (common row, the one wording of every deck) | NOAA's metadata record of the data set (`gov.noaa.ncdc:C00861`, read 17 Dec 2026, checked) quoted as P7 quotes it: the citation, shortened on the card to "Menne et al. (2012), doi:10.7289/V5D21VHZ", with the access date, and "In most cases, electronic downloads of the data are free."; then "no licence named; not CC0". No sentence on WMO Resolution 40: the record has none. The record also states use and liability terms (lecture page). Values marked `E` come from the European Climate Assessment and those marked `r` from the All-Russian institute's archive: whether their terms limit passing the file on is *verify* on the build day |
| Size (common row) | 51 041 rows, 16 columns, 6 119 696 bytes (6.1 MB on the card), 1 January 1881 to 24 August 2025 (checked). SHA-256 on 17 Dec 2026: `961626c0…6472fe8071`. NOAA rewrites the file (how often: *verify*): the script prints all of these and fails if one differs from the slides |
| Bytes | plain ASCII, no byte above 7F; 51 042 line ends, each one byte `0A`, no `0D` (checked) |
| Columns | `STATION`, `DATE`, `LATITUDE`, `LONGITUDE`, `ELEVATION`, `NAME`, then five value columns `PRCP`, `SNWD`, `TMAX`, `TMIN`, `TAVG`, each followed by its `…_ATTRIBUTES` |
| The attributes of a value | three flags separated by commas, in the order measurement, quality, source; each may be empty: `,,S` is 3 characters, `H,,S` and `,X,E` are 4. Every one of the 185 061 filled attributes fields of this file has three places (checked); other stations add a fourth, the time of observation |
| How it marks what it does not know | an empty field for a value not measured; no row at all for 1790 of the 52 831 calendar days; a quality flag (the second of the three comma-separated flags) on a value that failed one of NOAA's checks, empty when the value passed |

Numbers of the file that the slides and demos show (the data script prints
each one; all **checked**):

| Number | Value |
|--|--|
| Line 12 191 of the file, 31 July 1915 (`row_verbatim`) | `"LH000026730","1915-07-31","54.6331","25.1","156.0","VILNIUS, LH","    7",",,r",,,"  204",",,E","   95",",,E","  159",",,r"` : 123 characters, then the line end `0A`: 124 bytes; the `TMAX` field is characters 83–89, bytes `22 20 20 32 30 34 22`, at offset `00152E2C` of the file |
| The checksum of that line (the course's one rule for `TextBytes`: the line end is a cell and is in the sum) | the 123 characters sum to 5837 (checked); with the line end `0A` = 10 the 124 bytes sum to 5847 = hex `16 D7` (22 × 256 = 5632, 5847 − 5632 = 215); its last byte `D7` = 13 × 16 + 7 = **215**. With `204` changed to `205`: 5848 = hex `16 D8`, last byte `D8` = 216. With `204` changed to `240`: the sum and its last byte stay 5847 and 215 (not on this deck; P3 slide 28 derives it). The data script prints all three, *to run* |
| Line 50 989, 2 July 2025 | `"LH000026730","2025-07-02","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  273",",,S","  126",",,S","  208","H,,S"` : 112 characters. Its `TMAX` flags are `,,S` (empty, empty, `S`), its `TAVG` flags `H,,S` (`H`, empty, `S`) |
| July 2025, `TMAX` (tenths of °C), days 1–31 | 218, 273, –, 229, 219, 278, 280, 248, –, –, 202, 248, 265, –, 262, 253, 233, 264, 258, 249, 259, 282, 226, 257, 254, 256, 270, 245, 230, –, 170; all attributes `,,S` |
| July 2025 | 31 rows (lines 50 988 to 51 018); `TMAX` on 26; blank on 3, 9, 10, 14, 30; sum 6428; smallest 170 (31 July), largest 282 (22 July); no quality flag |
| The four means | 6428 ÷ 26 = 247.23 → 247.2; 247.2 ÷ 10 = 24.72 → **24.7 °C**; 6428 ÷ 31 = 207.35 → 207.4; 207.4 ÷ 10 → 20.7 |
| First five days of July 2025 | 218 + 273 + 229 + 219 = 939; 939 ÷ 4 = 234.75; 234.75 ÷ 10 = 23.475 → 23.5 °C; with 5 for 4: 939 ÷ 5 = 187.8; 187.8 ÷ 10 = 18.78 → 18.8 °C |
| The range the blanks allow | all five blank days at 170: 6428 + 5 × 170 = 7278; 7278 ÷ 31 = 234.77 → 234.8; 234.8 ÷ 10 → 23.5 °C. All five at 282: 6428 + 5 × 282 = 7838; 7838 ÷ 31 = 252.84 → 252.8; 252.8 ÷ 10 → 25.3 °C. All five at 247: 7663 ÷ 31 ÷ 10 = 24.72 → 24.7 °C |
| `TAVG` of July 2025 | on all 31 days, sum 5852, mean 18.9 °C; on the 5 days without `TMAX` 18.2 °C, on the other 26 days 19.0 °C |
| `TMAX` over the record | on 42 719 of 51 041 rows; quality flag empty on 42 439, `I` 210, `D` 62, `N` 6, `X` 2 (280 flagged); source `r` 26 989, `E` 11 675, `S` 4055; the measurement flag empty on all 42 719; unflagged values from −27.0 °C (31 January 1956) to 35.4 °C (13 July 1959) |
| `TAVG` over the record | on 50 814 rows: flags `,,r` on 39 179, `H,,S` on 11 635 (`H`: the average of hourly values, readme section III) |
| The two `X` rows | 10 July 1904: `TMAX` ` 1680`, `,X,E`, `TMIN` `  110`, `TAVG` `  146`; 27 August 1911: ` 1980`, `,X,E`, `  155`, `  173` |
| Shares | 26 ÷ 31 = 0.839 → 0.84, 84%; 5 ÷ 31 = 0.161 → 0.16; 51 041 ÷ 52 831 = 0.966 → 0.97, 97%; 280 ÷ 42 719 = 0.0066 → 0.66%, 1 in 153 |
| The 1790 days without a row | 1883: 306; 1884: 72; 1890: 30; 1892: 31; 1915: 153; 1916: 366; 1917: 365; 1920: 153; 1941: 86; 1944: 214; 2021: 3; 2024: 11. So 884 from 1915 to 1917, 378 in 1883 and 1884, 300 in 1941 and 1944 |
| Powers of two | 2, 4, 8, 16, 32 for 1 to 5 bits; 256, 512, 1024, 2048, 4096, 8192, 16 384, 32 768, 65 536 for 8 to 16 bits; 4 294 967 296 for 32 bits. 31 days: 16 is too few, 32 is enough, 5 bits. 366 days: 256 is too few, 512 is enough, 9 bits. 51 041 rows: 32 768 is too few, 65 536 is enough, 16 bits |
| Text | `A` = 65 = `01000001` = hex 41 (4 × 16 + 1); `a` = 97 = `01100001` = hex 61; `L` `H` = hex 4C 48 (76, 72); `2` `0` `4` = hex 32 30 34; space = hex 20; `Š` = U+0160 = `C5 A0` in UTF-8 = `D0` in Windows-1257; `C5 A0` read as Windows-1257 = `Å` and a no-break space; `Šiauliai`: 8 characters, 9 bytes in UTF-8; `°C` = `C2 B0 43` in UTF-8, read as Windows-1257 `Ā°C` (Python's codecs) |
| NOAA's station list `ghcnd-stations.txt` | 133 041 lines, no byte above 7F; 22 stations under the country code `LH`, all without diacritics: line 41 641 `LH000026524` `SIAULIAI`, line 41 642 `PANEVEZYS`, line 41 657 `VARENA` |
| CERN Open Data record 328 | title "Dataset from the ATLAS Higgs Boson Machine Learning Challenge 2014"; DOI `10.7483/OPENDATA.ATLAS.ZBP2.M5T8`; "released under the Creative Commons Zero v1.0 Universal license", with a request to cite the DOI; one file `atlas-higgs-challenge-2014-v2.csv.gz`, 65 630 848 bytes, checksum `adler32:e4717bbe` (the downloaded file gives the same value); 818 238 rows, 35 columns; `DER_deltaeta_jet_jet` is `-999.0` on 580 253 rows (0.709 → 0.71); rows 100000 to 100002 have `DER_mass_MMC` 138.47, 160.937, `-999.0`. The record's page calls 10 of the 35 columns "undefined if PRI_jet_num ≤ 1" and nowhere writes −999.0 |

### 1.2 Opening, question, answer

- **Opening object:** line 12 191 of the file (31 July 1915), verbatim, on the
  data card. **Opening number** (slide 4): the mean daily maximum in July
  2025 was 24.7 °C, from 26 of 31 days. The other three numbers the same
  file gives (247.2, 207.4, 20.7) are not on slide 4; they appear on slides
  34–35, where each is explained.
- **Question, kept in the notes** (`**Ask:**` on slide 4 and again on slide
  57): what must be known so that two people get the same number from one
  file?
- **Answer slide** (57): 24.7 °C from 26 of 31 days, none flagged; 23.5 to
  25.3 °C is the range the five blank days allow; made from the file at its
  address, `TMAX` ÷ 10, blanks left out. It ends on the exit object: the
  four characters `24.7` as the bytes `32 34 2E 37`.

### 1.3 Handover

- **Receives:** nothing. No recall slide, no recall line.
- **Hands on:** a file is bytes plus a rule kept elsewhere; every file has a
  mark for "unknown"; a result is a number, how far off it could be and how
  it was made; the fixed form of the machine check; 2^k.
- **Bridge slide** (23): "One Line of the File, Byte by **Byte**".
- **Exit object:** a line of bytes (P2 opens on one mass as text and bits).
- **`**Say:**` lines (notes only; the two the handover form allows, and no
  other spoken reference to another lecture; each names the notion and no
  week, no "next lecture", no "last week"):** slide 3: "This record comes
  back twice: all its daily maxima as one picture, and its yearly means with
  a line through them." Slide 57: "A number is text in a file and bits in a
  machine; how a machine holds 24.7 in its bits is the course's next step."
- **Lecture page** (titles as links, the notion in brackets; no week
  numbers, no P-ids, no "Lecture N"): "Uses: nothing." "Used later in:
  [Inside a Computer](lecture_2.md) (a value as bits);
  [The Command Line](lecture_3.md) (the checksum, derived, and the
  remainder); [Python and Environments](lecture_4.md) (the mean as a loop);
  [Algorithms and Data Structures](lecture_6.md) (2^k, read backwards as
  halvings); [Data Visualisation](lecture_7.md) (the same record, every
  daily maximum); [Describing Data and Probability](lecture_8.md) (the mean
  as a symbol); [Uncertainty of a Measurement](lecture_9.md) (the ±);
  [Fitting by Gradient Descent](lecture_10.md) (the same record, its yearly
  means); [Reproducible Workflows and Tests](lecture_12.md) (provenance,
  licences); [Machine Learning](lecture_14.md) (how a language model works;
  record 328)." The link targets follow the manifest's order on the build
  day; the titles hold through a reorder.
- **Self-contained:** no visible text names another lecture. The course
  plan (slide 5) shows the fourteen titles as the course's plan, without
  "Lecture N", "next week" or "as we saw".
- **Parts that stand alone:**
  - Part 2 with slides 3–4 (a Business School block can take it without
    Part 1; it needs only "tenths").
  - Of Part 3, slides 50–53 only (record 328, licences, the mark). When
    Part 1 was not given, the lecturer says what a checksum is on slide 50
    (the line is in that slide's note).
  - Slides 54–57 need Part 2: its 24.7 °C, its 26 days and its five blank
    days. A Business School block takes them only together with Part 2.
  - The physics-specific slides are 48 (ATLAS and CMS) and 52–53 (record
    328's −999.0); the skip list of the lecture page names them.

## 2. The main path, slide by slide

59 slides, the closing clip counted, 114.5 min by the notes on the
course's one timing convention (section 7.1). Rules for every slide of this deck:

- Every card is `card card-primary` with a padding class; no emoji; a
  caption is one `note-text` line; minus signs are U+2212. Corner tags come
  from `class: demo`, `class: room` and the slide-form components.
- No Python and no shell on any slide.
- **Division: ÷, and the bar from slide 30** (the course's one rule, style
  guide section 5, checked by `check-style.mjs`). Before slide 30 every
  division is ÷. Slide 30 ladders the fraction bar once for the whole
  course: `26 \div 31`, then the same written as 26 over 31, read aloud
  "26 over 31". From slide 30 on, a `FormulaSteps` step that divides is a
  stacked fraction (`\frac`); captions, tables, quick checks and notes keep
  ÷ for running arithmetic. "/" stands on a slide only inside code and file
  paths (none on this deck's main path).
- **A rounded value is written with ≈**, never with "=". The sign is read
  aloud at its first use (slide 30: "is about"). "→" is not used for
  rounding on a slide.
- **Numbers are typed by the course's one rule** (style guide section 5):
  no space before % (`84%`); a thin space from five digits upward
  (`51 041`), four-digit numbers closed (`5847`, `6428`), except in a table
  column or a row of figure labels that mixes four- and five-digit numbers,
  where every number gets it (slides 14 and 36).
- **No "<", no "≤", no "mod", no "±"** on a slide of this deck. A comparison
  is written in words ("16 is too few, 32 is enough"); "<" comes first in
  P4 as code, read aloud, and "≤" on P6 slide 18 (the merged
  `notation.json`).
- **A table cell holds at most 4 words** (a name, an identifier or a number
  with its unit counts as one word). `slide-words.mjs` skips tables, so the
  builder counts the cells by hand. The Recap's cells hold up to three such
  items.
- A term is defined on the slide where it first appears, in the `note-text`
  line or a label; the glossary's "First on" names that slide (section 5.4).

Minutes: opening 8 (0–8); Part 1 38 (8–46); Part 2 46 (46–92), the LLM
slides from minute 72, the machine check from 80 to 88; Part 3 22.5
(92–114.5), the closing clip counted.

### Opening (8 min)

**1.** Cover · `layout: cover` · NEW · (~0.5 min)
- Title from the manifest; the four aims in words from `aims:`.
- Note: **Say:** the lecturer's name and the room's Tuesday.

**2.** Quote · `layout: quote` · L01 (the caption of "The Mean Temperature, Computed Two Ways") · (~0.5 min)
- "The first principle is that you must not fool yourself, and you are the
  easiest person to fool." Richard Feynman, Caltech, 1974 (*verify* wording
  against the commencement address "Cargo Cult Science").

**3.** `# The Data: the Vilnius Station's Daily **Record**` · `<DataCard set="ghcn-vilnius">` · NEW (pattern: L02 "The Parts of a Data Record") · (~3 min)
- The five rows of the data card, the common rows of the shared entry, in
  the same words as in P6, P7 and P10: what; who made it; address and
  licence (the citation "Menne et al. (2012), doi:10.7289/V5D21VHZ", "In
  most cases, electronic downloads of the data are free.", "no licence
  named; not CC0"); size ("51 041 rows, one per day; 16 columns; 6.1 MB");
  the marks (an empty field, a missing row, a quality flag). Then this
  deck's `row_verbatim`, line 12 191. If
  123 characters do not fit at 14 px, the card cuts the row to
  `"LH000026730","1915-07-31",…,"  204",",,E",…`.
- Note: **Do:** read the row aloud: station, date, place, then values.
  **Say:** the handover line of 1.3. **If asked:** 1790 calendar days have
  no row: 884 of them from 1915 to 1917, 378 in 1883 and 1884, 300 in 1941
  and 1944 (checked).

**4.** `# The Mean Daily Maximum in **July** 2025 Was 24.7 °C` · default · L01 "The Mean Temperature, Computed Two Ways", rebuilt · (~2 min)
- One card: **24.7 °C**, "from 26 of 31 days of `TMAX`". `note-text`: "The
  mean (the average): the values added, divided by how many there are."
- "Mean" is defined here, in words; slide 32 does it by hand.
- Note: **Ask:** what must be known so that two people get the same number
  from one file? Take two answers, write them on the board, do not resolve.

**5.** `# The Course Plan, Week by **Week**` · `class: fill` · L01 "The Path of the Course", redrawn (`viz_course_path_2027.svg`, diagram variant); it also carries what is kept of "The Four Aims", "What You Hand In" and "Before the Next Session" · (~2 min)
- The fourteen titles of the design's section 1 in order, as one row of
  boxes in three groups (tools; data and statistics; scale and models),
  then two boxes "Presentations", then one box "The project: the whole
  grade" with the four aims under it as four labels. `note-text`: "Each
  Tuesday: a lecture, then its seminar. The whole grade is one project."
- The only course-administration slide of the deck. The tables of the four
  aims, of the project's parts and of what to bring are on the lecture page
  and in the seminar (section 5.5).
- Note: **Say:** nothing else is graded: no homework, no test. The data and
  the question are the student's own; the project is judged on the four
  aims of the cover. The seminar follows today and needs a laptop that
  programs may be installed on (*verify* against the 2027 timetable and the
  course description). Today goes down to what a file is made of, then back
  up to 24.7 °C.

### Part 1 · Information in Bits (38 min)

**6.** `# Information in **Bits**` · `layout: section` · NEW · (~0.5 min)
- One line: "What a file is made of: switches, patterns, numbers, characters."

**7.** `# A Switch Has Two **States**` · default, `grid-2` · L03 "Binary: Base 2" + "Bit: Binary Digit" · (~1 min)
- Two SVG bulbs (`viz_bytes_switch.svg`): off = 0, on = 1. `note-text`:
  "A bit (binary digit): one switch, 0 or 1."
- Ladder 2^k, rung 1 (picture). "Bit" and "binary" are defined here.
- Note: **Say:** every file and every number in a computer is rows of such
  switches.

**8.** `# The Patterns of One, Two and Three **Bulbs**` · `class: fill` · NEW (`viz_bytes_patterns.svg`) · (~1.5 min)
- Three panels, one per click: 1 bulb, 2 patterns (0, 1); 2 bulbs, 4
  patterns (00, 01, 10, 11); 3 bulbs, 8 patterns (000 … 111), each drawn as
  bulbs with its digits under it.
- Rung 1 (picture), continued.
- Note: **Ask:** before the third click: how many patterns with three bulbs?
  **Say:** the third bulb is off for the four old patterns and on for the
  same four again.

**9.** `# Each Added Bit Doubles the Number of **Patterns**` · default, one table · L03 "n Bits Hold 2ⁿ Values" (left card) · (~1.5 min)
- Table `| Bits | Patterns | As a product |`: 1, 2, 2; 2, 4, 2 × 2; 3, 8,
  2 × 2 × 2; 4, 16, 2 × 2 × 2 × 2; 8, 256, eight twos multiplied.
- Rung 2 (words): the title is the sentence.
- Note: **Do:** let the room say the fourth row before it shows.

**10.** `# Repeated Doubling, Written as a **Power**` · default, `<FormulaSteps>` · NEW · (~2.5 min)
- Steps, one per click: `2 \times 2 \times 2 = 8`; `2^{3} = 8`;
  `2^{8} = 256`; `2^{k}` (the subset's raised number, `^{}`). `note-text`: "2^k, read "two to the k": k bits have
  2^k patterns."
- Rung 3 (the symbol: the power, then the letter k) and rung 4 (256).
  The first of this deck's two new signs; registry row "2^k".
- Note: **Say:** the small raised number counts the twos. k is how many
  bits. **If asked:** 2⁰ = 1: no switch, one pattern.

**11.** `# Eight Bits Are One **Byte**` · default · L03 "Counting from 0 to 4 in Binary" + "Byte = 8 Bits" · (~2 min)
- A row of eight boxes with the place values 128, 64, 32, 16, 8, 4, 2, 1
  (`viz_bytes_place_values.svg`). Two patterns worked: `00000101` = 4 + 1 =
  5; `01000001` = 64 + 1 = 65. `note-text`: "A byte: 8 bits, 2⁸ = 256
  patterns, the numbers 0 to 255."
- Note: **Say:** each place is worth twice the place to its right. A file's
  size is counted in bytes: this file has 6 119 696.

**12.** `# Eight Volunteers Show One **Byte**` · `class: room` · NEW (the design's room activity) · (~5 min)
- Three-step diagram: (1) eight people in a row, each holding a card 128 …
  1; an arm up is 1; (2) the row counts 0, 1, 2, 3, 4, 5:
  `00000000` … `00000101`; (3) the row shows `01000001` = 64 + 1 = **65**.
- Props (lecture page, "For the lecturer"): eight A4 cards with 128, 64,
  32, 16, 8, 4, 2, 1.
- Note: **Do:** call the numbers 0 to 5, one every few seconds; then ask
  for 65 and let the row work it out. Write `01000001 = 65` on the board
  and leave it there. **Ask:** the largest number this row can show? 255.

**13.** `# Switch the Bits of One Byte and Read the **Number**` · `class: demo`, `<BitBulbs readouts="binary,decimal" />` · NEW component · (~3 min: a demo slide, three predicted presses)
- `note-text`: "8 bits: 256 patterns. 16 bits: 65 536. 32 bits:
  4 294 967 296."
- Rung 5 (the check): the count the buttons print equals 2^k.
- Note: **Do:** three presses, each predicted by the room first: click the
  bulbs for 65 (bulbs 64 and 1), the room's byte; press 16 bits: 65 536
  patterns; press 32 bits: 4 294 967 296. **Say:** 16 more doublings
  between the last two. (The count 0 to 5 and the 255 were done by the
  room on slide 12 and are not repeated here.)

**14.** `# The Bits That Number 31 Days, Then 51 041 **Rows**` · `class: fill` · L03 "n Bits Hold 2ⁿ Values" (right card), redrawn (`viz_bytes_doublings.svg`) · (~2.5 min)
- The method is taught here, on the small case first. Click 1: a strip of
  doublings 2, 4, 8, 16, 32 (2¹ to 2⁵), the count 31 marked between 16 and
  32; line "31 days: 16 is too few, 32 is enough. 5 bits." Click 2: a
  second strip with every doubling from 2⁸ to 2¹⁶ (256, 512, 1 024, 2 048,
  4 096, 8 192, 16 384, 32 768, 65 536: one row of labels that mixes four-
  and five-digit numbers, so every one gets the thin space), the count
  51 041 marked between 32 768 and 65 536; line "51 041 rows: 32 768 is too few, 65 536 is
  enough. 16 bits, two bytes."
- The notion "bits needed to number things": picture (the strips), words
  (too few, enough), the small case, then the file. No letter N, no "<",
  no "≤".
- Note: **Say:** to tell things apart, keep doubling until the count is
  reached; the number of doublings is the number of bits. **If asked:** 16
  bits leave 14 495 patterns unused.

**15.** `# The Bits That Number the Days of a **Year**` · `<QuickCheck>` · NEW · (~1 min)
- Task: "A leap year has 366 days. Find the fewest bits that give each day
  its own pattern." Answer on a click: 9 bits; 2⁸ = 256 is too few,
  2⁹ = 512 is enough.
- A new count, after the method of slide 14. (It is not the 133 041 station
  lines: those are another deck's number.)

**16.** `# Hexadecimal: One Digit for Four **Bits**` · default, `table-compact` · L03 "Hexadecimal: Base 16" · (~1.5 min)
- The 16-row table decimal, binary, hex in two halves. Under it:
  `0100 0001` is written `41`; 4 × 16 + 1 = 65.
- Note: **Say:** sixteen digits, 0 to 9 and A to F. A byte is always two hex
  digits, the first worth sixteen times the second; every view of a file's
  bytes writes them so. **Ask:** `1100`? C, which is 12.

**17.** `# ASCII: a Number for Each **Character**` · default, `table-compact` · L03 "The ASCII Table" (table only; the sort card and the `printf` lines are cut) · (~2 min)
- `note-text`: "ASCII: 7 bits, the numbers 0 to 127." The excerpt of the
  table with the cells of this file lit in the accent: space 32, `"` 34,
  `,` 44, `0` 48, `2` 50, `4` 52, `A` 65, `H` 72, `L` 76.
- Note: **Say:** a table agreed in 1963 turns numbers into characters. The
  character `2` is the number 50, not the number 2. **Ask:** which
  character is the 65 on the board? A.

**18.** `` # `A` and `a` Differ in One **Bit** `` · default, two `<BitBulbs static>` rows · NEW component, its static form · (~1 min)
- Two rows of bulbs, no controls: `01000001`, 65, hex 41, `A`; under it
  `01100001`, 97, hex 61, `a`, the bulb worth 32 lit in the accent.
  `note-text`: "The room's byte, read as a character; one more bulb, 32,
  makes the small letter."
- Static in the coherence pass: as a demo it would cost 3 min on the
  course's timing convention and push the machine check past minute 80;
  its two presses become the picture of the two states. Not a demo slide.
- Note: **Say:** capital and small letters differ in one bit, the one worth
  32. **If asked:** the character `2` is the number 50.

**19.** `# Two Bytes of the File, Read with the ASCII **Table**` · `<QuickCheck>` · NEW · (~1 min)
- Task: "The second and third bytes of the row are `4C 48`. Read them as
  characters." Answer: `L` (4C = 76) and `H` (48 = 72), the start of the
  station id `LH000026730`.

**20.** `# Unicode and UTF-8: the Letters Beyond **ASCII**` · default, `grid-2` · L03 "Unicode and UTF-8" (the live file-name demo is cut) · (~2 min)
- Left card "Unicode": a number, the code point, for every character:
  `A` U+0041; `Š` U+0160; `°` U+00B0. Right card "UTF-8": the bytes for a
  code point: `A` → `41`; `Š` → `C5 A0`; `°` → `C2 B0`. `note-text`: "A
  character encoding: the table from characters to bytes."
- Note: **Say:** ASCII has no Š. Unicode numbers every letter of every
  script; UTF-8 writes the ASCII ones in one byte, as before, and the others
  in two to four. **If asked:** how the two bytes are packed is in For the
  Curious.

**21.** `# Vilnius and Šiauliai as **Bytes**` · `class: demo`, `<TextBytes text="Vilnius" />` · NEW component · (~3 min: three predicted presses)
- `note-text`: "`Vilnius`: 7 characters, 7 bytes. `Šiauliai`: 8 characters,
  9 bytes."
- Note: **Do:** opening state `Vilnius`: `56 69 6C 6E 69 75 73`. Type
  `Šiauliai`: `C5 A0 69 61 75 6C 69 61 69`. Switch to "read as
  Windows-1257": the first two bytes show `Å` and a no-break space. Switch
  back. **Say:** the bytes did not change, the table did.

**22.** `# Bytes Read by the Wrong **Table**` · default, `grid-2` · L03 "Mojibake: Bytes Read by the Wrong Table" · (~1.5 min)
- Left card "UTF-8 bytes, read as Windows-1257": `Šiauliai` → `Å iauliai`;
  `°C` → `Ā°C`. Right card "NOAA's station list": `SIAULIAI`, `PANEVEZYS`,
  `VARENA` (lines 41 641, 41 642 and 41 657, checked): ASCII only, 133 041
  lines without one byte above 7F. `note-text`: "The bytes are right. The
  file is opened again with the right table."
- Note: **Say:** a file does not say which table wrote it. NOAA avoids the
  question and loses the letters. **If asked:** Windows-1257 is the
  one-byte table for the Baltic languages; in it Š is `D0`.

**23.** `# One Line of the File, Byte by **Byte**` · `class: demo`, `<TextBytes mode="line" src="/data/p01_lines.json" line="1915-07-31" :mark="[83, 89]" checksum-label="checksum (the last byte of the sum)" />` · NEW component; the bridge slide · (~3 min: a demo slide, two presses)
- The 123 characters and the line end over their 124 bytes, the `TMAX`
  field lit: `"  204"` = `22 20 20 32 30 34 22`; the last cell is the line
  end, `↵` over `0A` (the course's one rule for `TextBytes`: the line end
  is a cell and is in the sum). `note-text`: "The characters `204` are the
  bytes `32 30 34`. That they mean 20.4 °C is not in the file."
- The readout pushes the line's own number through the checksum, in three
  cells: "bytes: 124"; "sum of the bytes: 5847 = hex `16 D7`"; "checksum
  (the last byte of the sum): `D7` = 215". "Checksum" is defined by that
  label (a prop, so that P3 can add its own line) and the note. The word
  "mod" is not on the slide. The checksum is named and shown, not derived:
  one readout and one changed character; no swap, no remainder (P3 derives
  both).
- Note: **Say:** a checksum is one number computed from all the bytes of a
  file. Here the bytes are added, the line end too, 5847, and the last byte
  of the sum is kept: `D7`, which the table of slide 16 reads as
  13 × 16 + 7 = 215. **Do:** change `204` to `205` in the line: the sum is
  5848, hex `16 D8`, and the checksum goes from 215 to 216; press reset.
  **Say:** a file is bytes, plus a rule kept somewhere else. The second
  part is that rule. **If asked:** the last cell, `0A`, is the line end: a
  byte of the file like any other, so it is in the sum.

**24.** `# Mariner 4: a Picture Coloured by Hand from 40 000 **Numbers**` · default, `grid-side` (photo beside three facts) · L01 "Mariner 4: a Picture from Numbers and a Key" · (~2 min)
- Photo: the hand-coloured picture of Mars, JPL, July 1965 (bitmap, at
  least twice its displayed size; credit NASA/JPL-Caltech, *verify* the
  image and its credit). Facts: 14–15 July 1965; 200 × 200 = 40 000
  numbers per picture; a key from each number to a pastel.
- Note: **Say:** the numbers arrived before the computer could draw them;
  Richard Grumm's team printed them on strips and coloured them by the
  key. Anyone with the numbers and the key gets the same picture.
  **If asked:** sources as in the 2026 note (NSSDC; Scientific American;
  Caltech magazine).

**25.** Clip: Mariner 4 · `<VideoPlayer src="NASA_Mars_Mariner_4_Pan_Audio.mp4" credit="NASA/JPL-Caltech" />` · L01 · (~0.5 min)
- 0:20. Note: **Do:** let it run. (Credit *verify*.)

### Part 2 · Reading a File by Its Rule (46 min)

**26.** `# Reading a File by Its **Rule**` · `layout: section` · NEW · (~0.5 min)
- One line: "Units, blanks and flags: what the bytes do not say."

**27.** `# One Row of July 2025, Field by **Field**` · default · NEW (pattern: L01 "Ten Years from a Weather Station") · (~1.5 min)
- Line 50 989 verbatim (2 July 2025), and under it a table
  `| Column | In the row |`: `DATE` `2025-07-02`; `TMAX` `  273`;
  `TMAX_ATTRIBUTES` `,,S`; `TMIN` `  126`; `TAVG` `  208`; `PRCP`, `SNWD`
  empty. `note-text`: "CSV: one row (here a day) per line; a column is the
  same field of every row, named on line 1."
- "CSV", "row" and "column" are defined here.
- Note: **Say:** the first six fields are the same on every row. **Ask:**
  how warm was it? Collect "273" and "27.3" without settling it.

**28.** `` # The Unit of `TMAX` Is Written in NOAA's **Readme** `` · default, `<FormulaSteps>` · L02 "The Unit of Each Column, from Its Values" · (~2.5 min)
- One card with the readme's line verbatim:
  `TMAX = Maximum temperature (tenths of degrees C)`. Steps:
  `273 \div 10 = 27.3` with the unit °C. `note-text`: "Read as °C, 170 to
  282 is above boiling; read as tenths, 17.0 to 28.2 °C."
- "Unit" is defined here.
- Note: **Say:** the rule lives at another address than the file. The
  values confirm it: no afternoon in Vilnius reaches 170 °C. **If asked:**
  tenths let NOAA store whole numbers. **If asked:** the rule is in two
  places: the units and the flag letters in section III of `readme.txt`,
  which is written for another layout of the same record; the order of the
  three flags in the PDF of the file's own folder (1.1).

**29.** `# A Blank Marks a Day Not **Measured**` · default · L02 "How Missing Values Are Marked" · (~2 min)
- The row of 3 July 2025 cut to its end:
  `…,"VILNIUS, LH",,,,,,,"  127",",,S","  235","H,,S"` with the empty
  `TMAX` field lit. A table `| File | "Unknown" is written |`: this file,
  an empty field; NOAA's fixed-width form, `-9999`; other files, `NA`,
  `-999`. `note-text`: "July 2025: no maximum on 3, 9, 10, 14 and 30 July."
- "Mark" is defined here: how a file writes "unknown".
- Note: **Say:** between two commas there is nothing: that is the mark.
  Every file has one; it is the first thing to look for.

**30.** `# 26 of 31 Days, Written as a **Share**` · default, `grid-side` · NEW (`viz_bytes_share_days.svg`) · (~2.5 min: a `FormulaSteps` slide of four steps)
- Picture: 31 squares in calendar order, 26 filled, 5 empty (3, 9, 10, 14,
  30). Steps (`<FormulaSteps>`), one per click: `26 \div 31`;
  `\frac{26}{31}`, the same division written with the bar; `\approx 0.84`;
  `= 84\%`. `note-text`: "A share: the part divided by the whole. 26 over
  31 is 26 ÷ 31. ≈ is read "is about": 0.8387… rounded."
- Ladder "share": picture, words, number. The second of this deck's two new
  signs, ≈, is read aloud here. The fraction bar is laddered here once for
  the whole course: first `26 \div 31`, then the same as 26 over 31, read
  aloud. It is not a new quantity and not a registry row (÷ is none
  either); from this slide on every dividing step of a `FormulaSteps` is a
  stacked fraction.
- Note: **Say:** the bar is ÷ with the two numbers where its dots were:
  the part on top, the whole underneath; read "26 over 31". A share is always
  between 0 and 1; 84% is 84 of every 100. **Ask:** the share of days
  without a maximum? 5 ÷ 31 ≈ 0.16.

**31.** `# The Share of Calendar Days That Have a **Row**` · `<QuickCheck>` · NEW · (~1 min)
- Task: "From 1 January 1881 to 24 August 2025 the calendar has 52 831
  days. The file has 51 041 rows. Give the share of days with a row."
  Answer: 51 041 ÷ 52 831 ≈ 0.97, 97%; 1790 days have no row.

**32.** `# The Mean of Four Days, by **Hand**` · default, `grid-side`, `<FormulaSteps>` · NEW (`viz_bytes_mean_four.svg`) · (~2 min)
- Picture: the first five days of July 2025 as bars with the file's values
  on them (218, 273, –, 229, 219), day 3 empty; a level line at 234.75.
  Steps, in the file's tenths, the unit last:
  `218 + 273 + 229 + 219 = 939`; `\frac{939}{4} = 234.75`;
  `\frac{234.75}{10} \approx 23.5` °C. `note-text`: "Add the values, divide
  by how many there are, then by 10 for °C." (The steps use the bar of
  slide 30; the caption and the notes keep ÷.)
- Ladder "mean, in words": picture, sentence, the small case. The three
  steps are the three steps of slide 33, in the same order.
- Note: **Say:** the mean is the level all bars would have if they shared
  their heights evenly. It must lie between the smallest and the largest:
  218 and 273. 23.475 is written 23.5, to one decimal. **Ask:** why 4 and
  not 5? Divided by 5 it gives 187.8, which is 18.8 °C.

**33.** `# The Mean Daily Maximum of July 2025, Step by **Step**` · default, `<FormulaSteps>` · L01 "The Mean Temperature, Computed Two Ways", rebuilt · (~2 min)
- The same three steps on the whole month:
  `218 + 273 + … + 170 = 6428` (the ellipsis typed as a character, no token); `\frac{6428}{26} \approx 247.2`;
  `\frac{247.2}{10} \approx 24.7` °C. `note-text`: "26 values, in tenths of
  °C."
- The whole month after the small case; the deck's number pushed through.
- Note: **Say:** three steps, and two of them are choices the file does
  not make for us: the 26 and the 10. **If asked:** 6428 ÷ 26 = 247.23….

**34.** `# The Mean with Each Step Left **Out**` · `class: demo`, `<TwoAnswers src="/data/p01_july2025.json" />` · NEW component · (~3 min: three predicted presses)
- Opening state: both switches on, 24.7 °C. `note-text`: "Sum 6428, in
  tenths of °C, from 26 of 31 days."
- The check of the mean: the demo prints the number of slide 33. The
  slider for the blank days is hidden on this slide (section 3.4).
- Note: **Do:** switch "divide by 10" off: 247.2. On again; switch "divide
  by the days measured" off: the five empty days count as 0 and the line
  drops to 20.7. Both off: 207.4. Reset. **Say:** four numbers from one
  file, and nothing in the file says which is right.

**35.** `# What Each Reading of the File Gives for the **Mean**` · default, one table · L01 "What Each Choice Gives for the Mean" · (~1 min: the four rows were just printed by the demo of slide 34; only the `TAVG` line is new)
- Table `| Divided by 10 | Blank days | Mean |`: yes, left out,
  **24.7 °C**; yes, counted as 0, 20.7 °C; no, left out, 247.2; no,
  counted as 0, 207.4. `note-text`: "With the column `TAVG` taken for
  `TMAX`: 18.9 °C."
- Note: **Say:** 247.2 and 207.4 are caught at a glance. 20.7 and 18.9
  look like July in Vilnius: only the count of days and the name of the
  column catch them.

**36.** `# The Three Flags After Each **Value**` · default, `grid-2`, `table-compact` · NEW (the readme, section III; the PDF, section B) · (~2.5 min)
- Two attributes of the row of slide 27, each drawn as three places
  separated by two commas, the places labelled measurement, quality,
  source: `,,S` of `TMAX` (empty, empty, `S`) and `H,,S` of `TAVG` (`H`,
  empty, `S`). Left table, the quality flag of the 42 719 maxima: empty
  (passed every check) 42 439; `I` 210; `D` 62; `N` 6; `X` 2. Right table,
  source: `r` 26 989; `E` 11 675; `S` 4 055 (the column mixes four- and
  five-digit numbers, so all three carry the thin space; the left column
  has no four-digit number). `note-text`: "The quality flag:
  the second place. Empty: the value passed NOAA's checks."
- "Quality flag" is defined here. A flag is found by its place between the
  commas, never by counting characters: `,,S` has 3 characters, `H,,S` 4.
- Note: **Say:** NOAA does not delete a doubtful value; it marks it and
  leaves the choice to the reader. **If asked:** `I` failed the internal
  consistency check, `D` the duplicate check, `N` the naught check, `X`
  the bounds check; `r` is the All-Russian institute's archive, `E` the
  European Climate Assessment, `S` the Global Summary of the Day; `H` on a
  mean says it is the average of hourly values. In this file no maximum
  has a measurement flag, 11 635 daily means have `H` (checked).

**37.** `# Two Maxima That Failed the Bounds **Check**` · default, one table · NEW · (~1.5 min)
- Table `| Date | TMAX | Flags | As °C | TMIN that day |`: 10 July
  1904, ` 1680`, `,X,E`, 168.0, 11.0 °C; 27 August 1911, ` 1980`, `,X,E`,
  198.0, 15.5 °C.
- Note: **Say:** the values stay in the file, with an X in the second
  place. A mean, a maximum or a plot that ignores the quality flag takes
  them in. **If asked:** what was meant is not known; the slide does not
  guess.

**38.** `# The Share of Maxima with a Quality **Flag**` · `<QuickCheck>` · NEW · (~1 min)
- Task: "280 of the 42 719 maxima carry a quality flag. Give the share."
  Answer: 280 ÷ 42 719 ≈ 0.0066, 0.66%: 1 value in 153.

**39.** `# Kinds of **Variables**` · default, `table-compact` · L02 "Kinds of Variables" · (~1.5 min)
- Table `| Kind | In this file | A mean? |`, four rows: continuous, `TMAX`
  20.4 °C, yes; discrete (a count), days measured: 26, yes; nominal (a
  label), `STATION`, the source flag, no: counted; a time, `DATE`, no: put
  in order. `note-text`: "A variable: what one column records.
  `LH000026730` is a label, not a number."
- "Variable" is defined here ("column" on slide 27). No row for a kind the
  file does not have.
- Note: **Ask:** which kind is a postcode? **Say:** the kind decides which
  summary and which picture make sense. **If asked:** a ranked kind, such
  as a grade, is called ordinal; this file has none.

**40.** `# Decimal Point and Decimal **Comma**` · default, `grid-3` · L02 "Decimal Point and Decimal Comma" · (~1.5 min)
- Three cards: "English" `1915-07-31,20.4`; "Lithuanian"
  `1915-07-31;20,4`; "This file" `"1915-07-31",…,"  204"`. `note-text`:
  "A file does not say which sign it uses."
- Note: **Say:** with a decimal comma the comma cannot separate the
  fields, so `;` does. NOAA's tenths need neither sign. A spreadsheet
  decides from the computer's region.

**41.** `# A Language Model Continues a **Text**` · `class: fill` · L11 "From a Prompt to the Next Token", redrawn without softmax, vectors or temperature (`viz_language_next_piece.svg`) · (~2 min)
- Figure: the prompt → the model → the likely next piece of text →
  appended to the prompt → again. `note-text`: "A large language model
  (LLM): next-piece prediction, learned from a very large text. The
  prompt: the text it is given."
- "LLM" and "prompt" are defined here.
- Note: **Say:** it writes one piece at a time, each chosen as a likely
  continuation of everything before it.

**42.** `# What an LLM Is **Not**` · default, `grid-2` · L11 "What an LLM Is Not" (four `card-primary`, no emoji) · (~2 min)
- Four cards, a heading and one line each: "Not a database": a fact comes
  out as likely text. "Not a calculator": digits are predicted like words.
  "Not reading your file": unless the file is given. "Not the same twice":
  asked again, it may differ.
- Note: **Say:** a wrong answer comes in the same fluent style as a right
  one; the style says nothing about the truth.

**43.** `# How an Answer About a File Is **Made**` · default, one table · NEW (the design's "whether code ran") · (~1.5 min)
- Table `| The tool | It used | Ask for |`: answered from memory, none of
  the file, –; read pasted lines, those lines only, the rows read; ran
  code, the whole file, the code.
- Note: **Say:** the same chat window can do any of the three. Of the N
  tools tried on \<date\>, k read the whole file (*to run*, section 4.1;
  the sentence is said only with the two numbers of the runs). Which of
  the three happened is the first thing to find out.

**44.** `# The Same Question, Written as a **Specification**` · default, two code blocks, `v-click` on the second · L11 "A Prompt Without and With Context" · (~2.5 min)
- Block "As asked":
  `What was the mean maximum temperature in July 2025?`
- Block "As a specification" (five lines):
  `LH000026730.csv, NOAA GHCN-Daily: one row per day.`
  `TMAX is in tenths of °C; an empty TMAX was not measured.`
  `The second comma-separated field of TMAX_ATTRIBUTES is a quality flag (empty = passed).`
  `Mean TMAX of July 2025 in °C, flagged and empty values left out.`
  `Report the days used, the days left out, and the code.`
- "Specification" is defined here (`note-text`: "A specification: the
  question with the rule of the file written into it.").
- Note: **Say:** the second prompt is the rule of the file, written down.
  Whatever the first leaves open, the model fills with what is likely in
  general. **Ask:** which three facts of the last half hour are in it?

**45.** `# The Machine's Mean for July 2025, Beside the Mean by **Hand**` · `<MachineCheck>` · NEW · (~5 min)
- The two-row table "By hand | The machine": what was asked (the first
  prompt of slide 44, with the file); the tool and its tier; the date;
  whether code ran; the answer and the days it used. By hand: 24.7 °C, 26
  of 31 days, 0 flagged. The machine's cells: *to run* (section 4). Where
  five runs differ, the five answers in one line.
- Note: **Do:** read the machine's row aloud before the hand's. **Ask:**
  which of the numbers of slide 35 is this? **Say:** which tool, which
  date; the full prompt, code and answer are on the lecture page.

**46.** `# The Checks of the Machine's **Number**` · `<MachineCheck part="check">` · NEW · (~3 min)
- Table `| Check | By hand | The machine |`: a plausible range, 15 to
  35 °C, *to run*; days used, 26 of 31, *to run*; quality flags, 0 of 26,
  *to run*. Under it the specification's run in one line: answer, days
  used, days left out (*to run*). `note-text`: "A machine check: the
  number by hand, the machine's number, and the check that tells them
  apart."
- "Machine check" is defined here. This is its fixed form for the whole
  course.
- Note: **Say:** three checks that take a minute and need no code: a
  plausible range for a July afternoon in Vilnius, a count, a flag. If the
  tool was right, the checks are how we know.

**47.** `# The Course's Rules for **LLMs**` · default, one table · NEW (plan 5.4) · (~2 min)
- Directly after the machine check, so that "with its check" has just been
  done. Table `| Rule | In practice |`, cells of at most 4 words: use
  them, seminars and project; say where, `AI_USE.md`, with its check; you
  answer for it, any number, any line; the method, the script, never
  chat; keep out, personal data, grades, keys. `note-text`: "`AI_USE.md`:
  a file of the project; one entry per result, with its check."
- Note: **Say:** `AI_USE.md` is read for its checks, not for how little
  the tool was used. A result its author cannot explain does not count.
  Free tools are enough; a key or a password is never committed.

**48.** `# ATLAS and CMS Measure One Mass **Independently**` · default, `grid-2` · NEW (L01 "Where CERN Uses the Skills of This Course" is cut) · (~2 min)
- Two cards: "ATLAS, 2012: 126.0 GeV"; "CMS, 2012: 125.3 GeV" (*verify*
  both, and the date written on the cards, against the two discovery
  papers, Phys. Lett. B 716 (2012) 1–29 and 30–61). `note-text`: "Two
  detectors, two teams, two sets of code, one collider."
- Note: **Say:** the machine check at the scale of two collaborations
  (about 3000 authors each: *verify* against the two author lists, and say
  the number only if it holds): a second answer made without looking at
  the first. **If asked:** each quoted about ±0.6 GeV; the two agree
  within their uncertainties taken together (the papers give 126.0 ± 0.4
  ± 0.4 and 125.3 ± 0.4 ± 0.5 GeV: *verify* on the build day). **If
  asked:** GeV is the unit of mass used for particles.
- Nothing about uncertainty is on the slide or in a **Say:** line: this
  deck does not introduce it.

### Part 3 · The Parts of a Result (22.5 min, the closing clip counted)

**49.** `# The Parts of a **Result**` · `layout: section` · NEW · (~0.5 min)
- One line: "Where a file came from, what may be done with it, what goes
  with a number."

**50.** `# What CERN Open Data Record 328 **Carries**` · default, `table-compact`, corner tag "CERN" · L02 "The Parts of a Data Record" · (~2.5 min)
- Table `| A record carries | Record 328 | The Vilnius file |`, cells of
  at most 4 words: title, ATLAS Higgs challenge, 2014,
  GHCN-Daily `LH000026730`; identifier, DOI
  `10.7483/OPENDATA.ATLAS.ZBP2.M5T8`, DOI `10.7289/V5D21VHZ`; licence,
  CC0, none named, not CC0; file, 65 630 848 bytes, 6 119 696 bytes; checksum,
  `adler32:e4717bbe`, none given (*verify*); description, on its page, at
  two other addresses. `note-text`: "Provenance: where a file came from.
  DOI: an identifier that stays valid. `opendata.cern.ch/record/328`"
- "Provenance" and "DOI" are defined here.
- Note: **Say:** read the record before the data. A DOI keeps working when
  the portal moves. The checksum is the number of slide 23, made by a
  better rule: it says whether my copy is the file the record means; the
  file downloaded on 17 Dec 2026 gives `e4717bbe` (checked). **If Part 1
  was not given:** a checksum is one number computed from all the bytes of
  a file. **If asked:** the record's full title is in 1.1; the Vilnius
  file's DOI names the whole data set, not this station.

**51.** `# Open-Data **Licences**` · default, `grid-2`, four cards · L02 "Open-Data Licences" · (~1.5 min)
- Four cards, a heading and one short line each: "CC0, public domain": no
  conditions (record 328). "CC BY": the source is credited. "CC BY-SA,
  ODbL": what is made from it stays open. "No licence named, not CC0": the
  maker's terms apply (the Vilnius file: its citation is asked). `note-text`: "A
  licence: what may be done with a file."
- "Licence" is defined here. The Vilnius file is not in the CC0 card.
- Note: **Say:** the licence is checked before a file or a table made from
  it is put online, the project repository included. **If asked:** NOAA's
  record asks for the citation "Menne et al. (2012), doi:10.7289/V5D21VHZ"
  with the access date and says "In most cases, electronic downloads of
  the data are free."; it names no licence and is not CC0 (the common
  licence row of `ghcn-vilnius`); record 328 is CC0 and still asks that
  its DOI be cited (both checked).

**52.** `# Record 328 Writes −999.0 Where a Column Is **Undefined**` · default · L02 "−999 in a CERN File" · (~2 min)
- The four lines of the 2026 slide (4 of 35 columns, rows 100000 to
  100002). `note-text`: "`DER_deltaeta_jet_jet`, the separation of two
  jets: −999.0 on 580 253 of 818 238 rows, a share of 0.71."
- −999.0 is a mark, not a value: the title says what the file writes and
  where.
- Note: **Say:** the Vilnius file leaves a field empty when nothing was
  measured. This file writes a number, and for another reason: a collision
  with one jet has no separation between two. A mean with the marks in it
  would be mostly marks. **If asked:** the record's page says "undefined"
  for ten columns and does not write −999.0; that number is in the
  challenge's documentation (record 329, *verify*).

**53.** `# A Mean with the Mark Read as a **Number**` · `<QuickCheck>` · L02 "The Mean With and Without the −999 Rows", on record 328 · (~1 min)
- Task: "`DER_mass_MMC` of the three rows: 138.47, 160.937, −999.0. Give
  the mean with the mark left out, and with it read as a number." Answer:
  299.407 ÷ 2 ≈ 149.7; (299.407 − 999.0) ÷ 3 ≈ −233.2.

**54.** `# How Far Five Blank Days Can Move the **Mean**` · default, `grid-side`, `<FormulaSteps>` · NEW (`viz_bytes_blank_days.svg`) · (~3 min)
- Picture: the 26 bars of July 2025 and the five blank days as outlined
  bars, first at 170 (the month's lowest value), on the fourth click at
  282 (its highest). Steps, the three steps of slide 33 with 31 days:
  `6428 + 5 \times 170 = 7278`; `\frac{7278}{31} \approx 234.8`;
  `\frac{234.8}{10} \approx 23.5` °C; then
  `6428 + 5 \times 282 = 7838`; `\frac{7838}{31} \approx 252.8`;
  `\frac{252.8}{10} \approx 25.3` °C. `note-text`: "If each blank day lay
  between 17.0 and 28.2 °C, the month's lowest and highest maximum."
- The one quantitative idea of Part 3, derived on the slide: picture,
  sentence, the deck's numbers, then the demo of slide 55 as its check.
- Note: **Say:** nobody knows the five maxima. Suppose none was colder
  than the coldest measured day or warmer than the warmest: then the mean
  of all 31 days lies between these two numbers. **If asked:** it is an
  "if": a blank day may have been colder than 17.0 °C.

**55.** `# The Mean as the Blank Days Take Each **Value**` · `class: demo`, `<TwoAnswers src="/data/p01_july2025.json" blanks />` · NEW component, its third control · (~3 min: a demo slide, two presses)
- Opening state: the slider "value given to the 5 blank days" at 17.0 °C,
  the five days as outlined bars, the mean of 31 days 23.5 °C.
  `note-text`: "Mean of 31 days: 23.5 °C at 17.0, 25.3 °C at 28.2."
- The check of slide 54: the demo prints its two numbers.
- Note: **Do:** move the slider to 28.2: 25.3 °C. Move it to 24.7: the
  mean is 24.7 °C, the mean of the 26 measured days. **Say:** whatever the
  five days were, inside the month's own range, the mean stays between
  23.5 and 25.3 °C. **If asked:** the range is not even on both sides of
  24.7 (1.2 below, 0.6 above), because 17.0 is further from 24.7 than 28.2
  is.

**56.** `# What Goes with the **Number** 24.7 °C` · default, `grid-3` · L01 "What a Result Needs", rebuilt · (~2.5 min)
- Three cards, a heading and its content: "The number": **24.7 °C**. "How
  far off it could be": 23.5 to 25.3 °C, the range the five blank days
  allow. "How it was made": `LH000026730.csv` fetched \<date\>,
  `TMAX ÷ 10`, 26 of 31 days, none flagged. `note-text`: "A result: a
  number with these two things beside it."
- "Result" is defined here. No "±" on the slide or in the note: the range
  is a bound from this lecture's arithmetic, not a standard error, and it
  is not even on both sides of 24.7.
- Cards, not a table, so that `slide-words.mjs` counts the words.
- Note: **Say:** the board's answers from the first minutes go into the
  third card. With the third card another person gets 24.7 again; with
  the second they know how far to trust it.

**57.** `# July 2025: 24.7 °C from 26 Days, and How It Was **Made**` · default; the Answer · NEW · (~3 min)
- One card: **24.7 °C**; "26 of 31 days, none flagged; 23.5 to 25.3 °C is
  the range the five blank days allow". Under it one line in code type:
  `TMAX ÷ 10, blanks left out, LH000026730.csv fetched <date>`. At the
  foot, the exit object: `2` `4` `.` `7` over `32 34 2E 37`, drawn with
  `<TextBytes text="24.7" static />` (the cells of slides 21 and 23, no
  controls; not a demo slide).
- Note: **Ask:** the opening question again: what must be known so that
  two people get the same number? The unit, the mark, the flags, the file
  and its date. **Say:** written into a file, the result is characters and
  bytes again; with "26 of 31" beside it a reader can tell 24.7 from 20.7.
  Then the handover line of 1.3.

**58.** `# **Recap**` · default, one table · NEW · (~1 min)
- `| Part | You can now |`, each cell up to three items of at most 4
  words: **Bits**: read a byte; count 2^k patterns; read bytes as text.
  **Rule**: find unit, mark, flags; take a mean, a share; check a
  machine's number. **Result**: read a record; name a licence; say what
  goes with a number.
- Row labels equal the section keywords (Bits, Rule, Result).

**59.** Closing clip · `<VideoPlayer src="lhcb_thanks.mp4" credit="CERN / LHCb" />` · L01 · (~2.5 min)
- 2:28, while the room packs up. Counted at its length, as the course's
  timing convention counts every clip; first on the skip list.

### Counts against the design's limits

| | This deck | Limit |
|--|--|--|
| Main-path slides | 59, the closing clip counted | 50–62 (design section 2, as the coherence pass sets it) |
| Minutes by the notes | 114.5, on the course's timing convention (7.1) | aim 110–118, band 105–145 |
| Demo slides | 5 (13, 21, 23, 34, 55), three components; slide 18 shows `BitBulbs` static, slide 57 `TextBytes` static | 3–6 |
| With the room | 1 (12), 5 min, stated in its note | at least 1; 5–8 min, stated |
| Live | 0 | at most 3 |
| Clips | 2 (25, 59), both counted (0.5 and 2.5 min) | at most 3 |
| Quick checks | 5 (15, 19, 31, 38, 53) | 4–6 |
| Machine check | two slides: 45 (the machine's answer beside the hand's 24.7) at minutes 80–85; 46 (`part="check"`) at 85–88, 26.5 min before the end | design 6.1 row 10: the first slide inside minutes 50–80, the check slide at least 15 min before the end |
| New signs | 2 (2^k on slide 10; ≈ on slide 30); the fraction bar on slide 30 is the second form of ÷, laddered here for the course, not a registry row | at most 2 |
| Prose per slide | at most 25 words; the prompts of 44 and the file lines are code; table cells at most 4 words | 25 |
| After the last new idea (56) | 6.5 min (57, 58, the clip 59) | at most 10 |
| Course administration | 1 slide (5), 2 min, and the LLM rules (47), 2 min | – |

**Skip list** (lecture page), in this order: slide 59; slide 25; slide 18;
slide 31; slides 52–53.

### The ladders, in one place

| Notion | Picture | Words | Symbol | The deck's number | Check |
|--|--|--|--|--|--|
| Power of two | 7, 8 (bulbs) | 9 ("each added bit doubles") | 10 (2 × 2 × 2 → 2³ → 2^k) | 10, 11 (2⁸ = 256) | 12 (the room: 65), 13 (`BitBulbs`: 256, 65 536, 4 294 967 296) |
| Bits needed to number things | 14 (two strips of doublings) | 14 ("too few", "enough"; keep doubling until the count is reached) | none (no letter N, no "<") | 14 (31 days: 5 bits; 51 041 rows: 16 bits) | 15 (366 days: 9 bits) |
| A share | 30 (31 squares) | 30 ("the part divided by the whole") | 30 (26 ÷ 31, then the same as the bar, 26 over 31, read aloud; ≈ read aloud) | 30 (26 ÷ 31 ≈ 0.84) | 31 (0.97), 38 (0.0066), 52 (0.71) |
| A mean, in words | 32 (four bars and their level) | 4, 32 ("add the values, divide by how many") | the bar of slide 30 in its steps; no letter (x̄ and Σ come in P8) | 32 (939 over 4, over 10 ≈ 23.5), 33 (6428 over 26, over 10 ≈ 24.7) | 34 (`TwoAnswers` prints 24.7; the mean lies between 17.0 and 28.2), 53 |
| A checksum (named, not derived) | 23 (the line over its bytes) | 23 ("one number computed from all the bytes") | none (no "mod") | 23 (124 bytes with the line end; 5847 = hex 16 D7; last byte D7 = 215) | 23 (`204` to `205`: 216) |
| The range the blank days allow | 54 (five outlined bars at 170, then at 282) | 54 ("if each blank day lay between the lowest and the highest") | none (no "±") | 54 (7278 ÷ 31 ÷ 10 ≈ 23.5; 7838 ÷ 31 ÷ 10 ≈ 25.3) | 55 (the slider prints 23.5, 25.3 and, at 24.7, 24.7) |

Rows of the merged `notation.json` that apply: 2^k; N (words only); x̄
(words only: "the mean"); k (first here, as the count of bits; P8 adds its
own reading). No Σ, no ±, no √, no log, no "<", no "≤" on this deck. The
elementary signs + − × ÷ = % and ≈ and the fraction bar are not registry
rows; `FormulaSteps` uses only the course's stated subset (`\div`,
`\frac`, `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`), of which
this deck uses `\div`, `\frac`, `\times`, `\approx`, `%` and the raised
number `^{}` of `2^{k}` (section 3.5).
Nothing of this deck's mathematics goes to For the Curious.

## 3. Demos

### 3.1 With the room (slide 12)

Eight volunteers, eight cards (128 … 1). Count 0 to 5, then show 65.
Expected: `00000101` for 5; `01000001` = 64 + 1 = 65, read as `A` on slide
17. About 5 min. If the room has fewer than eight who will stand: four
people, cards 8 … 1, count 0 to 5, then 9.

### 3.2 `BitBulbs` (NEW, priority 1; demo slide 13; static on 18)

- **Draws:** eight bulbs in a row (SVG, off and on), the place values 128 …
  1 under them, in the diagram look.
- **Controls:** a click on a bulb switches it; buttons `8 bits`, `16 bits`,
  `32 bits`, `reset` (last). With 16 or 32 the row shows that many smaller
  bulbs and only the count of patterns is printed.
- **Readouts** (`DemoReadout`, chosen by the prop `readouts`): binary
  (`01000001`), decimal (65), hex (41), character (`A`; for 0–31 and 127
  the name of the control code in `--dim`); patterns: 256, 65 536,
  4 294 967 296.
- **Props:** `readouts` (list), `start` (0–255, default 0), `static` (no
  controls, no instruction line, the readouts kept; `accent` names the bulb
  to light, slide 18's 32).
- **Instruction line:** "Click a bulb to switch it."
- **Data:** none; the ASCII names are a table inside the kit's `fmt.js`
  helpers, not a data constant of the component.
- **Header numbers to check:** 5 = `00000101`; 65 = `01000001` = 41 = `A`;
  97 = `01100001` = 61 = `a`; 50 = `2`; 215 = `D7`; 255; 256; 65 536;
  4 294 967 296.

### 3.3 `TextBytes` (NEW, priority 1; demo slides 21 and 23; static on 57)

- **Draws:** a row of character cells over a row of byte cells (two hex
  digits each); a character of two bytes spans two byte cells. In
  `mode="line"` the row wraps to the slide's width and the cells in `mark`
  are lit in the accent. **The course's one rule for `TextBytes`: the line
  end is a cell and is in the sum**: in `mode="line"` the last cell is
  `↵` over `0A`, counted in "bytes" and added to the sum, in P1, P3 and
  every later deck. The word mode (slide 21) and the static cells (slide
  57) show a word, not a line, and have no line-end cell: `Vilnius` stays
  7 bytes and `24.7` four (open for the shared brief, section 13).
- **Controls:** a text field (the text can be edited in place); in the word
  mode a switch "read as UTF-8 / Windows-1257", which re-reads the same
  bytes by the other table and shows what an editor would show; `reset`.
  With the prop `static`: no controls, no readouts, no instruction line.
- **Readouts**, three cells, labelled as on slide 23: "bytes" (124); "sum
  of the bytes", in decimal and as hex bytes (`5847 = hex 16 D7`); the
  checksum, as a hex byte and in decimal (`D7 = 215`), under the label the
  prop `checksum-label` gives (P1: "checksum (the last byte of the sum)";
  P3 sets its own and adds its tying line, "the last byte of the sum is
  what is left after every whole 256"). The component computes the last
  byte as the remainder of the sum on division by 256; on this deck
  neither "mod" nor "remainder" is shown (P3 introduces the remainder).
- **Props:** `text` or `src` + `line` (a key of `p01_lines.json`), `mode`
  (`word`, `line`), `mark` (first and last character, counted from 1),
  `checksum-label`, `static`.
- **Instruction line:** "Type a word, or change one character."
- **Data:** `public/data/p01_lines.json`, written by the data script: the
  lines of 31 July 1915 and 2 July 2025 verbatim, each with its line
  number, its length in characters and in bytes with the line end, and its
  byte sum with the line end. The Windows-1257 table (128 entries) is one
  JSON file of the kit, generated from Python's `cp1257` codec.
- **Header numbers to check:** `Vilnius` = `56 69 6C 6E 69 75 73`;
  `Šiauliai` = `C5 A0 69 61 75 6C 69 61 69`, 8 characters, 9 bytes; read as
  Windows-1257: `Å`, no-break space, `iauliai`; the 1915 line: 123
  characters and the line end, 124 bytes, sum 5847 = hex `16 D7`, checksum
  `D7` = 215; with `205` for `204`: 5848, `16 D8`, 216; with `240` for
  `204`: 5847, 215 (a check of the component for P3's slide 28, not shown
  on this deck); `24.7` = `32 34 2E 37`.

### 3.4 `TwoAnswers` (NEW, priority 1; slides 34 and 55)

- **Draws:** the 31 days of July 2025 as bars on the kit's axis (x: day of
  July; y: daily maximum, labelled "(°C)" or "(tenths of °C)" by the first
  switch); the five days without a value as empty slots, as bars of height
  0 in `--warn` when they are counted as 0, or as outlined bars at the
  slider's value; a horizontal line at the mean.
- **Controls:** two switches, "divide by 10" and "divide by the days
  measured" (off: divide by 31); a slider "value given to the 5 blank
  days", 17.0 to 28.2 °C in steps of 0.1 (`DemoSlider`); `reset`. The prop
  `blanks` shows the slider and hides the two switches (slide 55); without
  it the two switches show and the slider is hidden (slide 34). One
  component, two views, one data file.
- **Readouts:** slide 34: sum 6428; divided by 26 or 31; the mean: 24.7 °C,
  20.7 °C, 247.2 or 207.4. Slide 55: the value given; the sum with the
  five days, 6428 + 5 × value in tenths; the mean of 31 days in °C.
- **Props:** `src` (`p01_july2025.json`: 31 entries with day, value in
  tenths or null, attributes; the file's address, date fetched and
  SHA-256), `blanks`.
- **Instruction line:** slide 34: "Switch a step off and read the mean."
  Slide 55: "Move the slider and read the mean of 31 days."
- **Opening states:** slide 34: both switches on, 24.7 °C (so print and
  overview show the lecture's number). Slide 55: the slider at 17.0 °C,
  23.5 °C.
- **Header numbers to check:** 24.7, 247.2, 20.7, 207.4; the slider at
  17.0: sum 7278, mean 23.5 °C; at 28.2: 7838, 25.3 °C; at 24.7: 7663,
  24.7 °C. `check-demos.mjs` reads the slider at its minimum, middle
  (22.6: (6428 + 5 × 226) ÷ 31 ÷ 10 = 24.38 → 24.4 °C, *to run*) and
  maximum.

### 3.5 Slide-form components and kit requirements (built before this deck)

`DataCard` (slide 3), `QuickCheck` (15, 19, 31, 38, 53), `MachineCheck`
(45, 46; a prop `part="check"` for the second slide, or two tables in one
component: for the shared brief to settle). `VideoPlayer` needs its
`credit` prop.

`FormulaSteps` is used on 10, 28, 30, 32, 33 and 54. It gets one stated
subset for all decks: `\div`, `\frac`, `\times`, `\approx`, `\leftarrow`,
`|`, `e^{}`, `%` (today its binary operators are `\cdot`, `\times`, `\pm`,
`\mp`; `\approx` is already there; `\div` is **required, not optional**).
This deck uses `\div` (10, 28, 30), `\frac` (30, 32, 33, 54: from slide
30 on every dividing step is a stacked fraction), `\times`, `\approx`,
`%` and the raised number of `2^{k}` (10), read as the subset's `^{}`.
If the shared brief reads `e^{}` as the exponential only, the subset must
name the raised number of `2^{k}` too, or slide 10 writes its powers as
plain text (2³, 2⁸, 2ᵏ) under the steps (open, section 13).

### 3.6 Static figures (family `bytes`, `figures/src/bytes.py`; diagram variant)

`viz_bytes_switch.svg` (7), `viz_bytes_patterns.svg` (8),
`viz_bytes_place_values.svg` (11), `viz_bytes_doublings.svg` (14),
`viz_bytes_share_days.svg` (30), `viz_bytes_mean_four.svg` (32),
`viz_bytes_blank_days.svg` (54). Family `language`:
`viz_language_next_piece.svg` (41). Diagram: `viz_course_path_2027.svg`
(5). One bitmap, the Mariner 4 photo (24). The PNG bulbs of 2026 are not
used.

## 4. The machine check and the CERN link

### 4.1 The machine check (slides 44–46)

- **As a student writes it:** "What was the mean maximum temperature in
  July 2025?", with `LH000026730.csv` attached (6.1 MB).
- **As a specification:** the five lines of slide 44. Its third line names
  the quality flag by its place between the commas, not by a character
  count.
- **Run when the deck is built**, on at least two free tools the room is
  likely to use and one that runs code, each prompt five times in new
  chats. Record for each run: tool and tier, date, whether the file was
  accepted, whether code ran, how many rows were read, the answer, the
  days used. The slides show one real run of each prompt with its date;
  the lecture page holds the full prompts, the code and the answers. The
  runs also give the two numbers of slide 43's note (N tools, k that read
  the whole file).
- **Failures to expect (expectations, not a transcript; never shown as
  one):** tenths read as degrees (247.2); a chat that cannot take 6.1 MB
  answers from memory or reads the first lines only; `TAVG` taken for
  `TMAX` (18.9 °C); the five blank days dropped without a word, which
  gives the right 24.7 with no count of days; a blank read as 0 (20.7).
  If every run is right, the slide shows that and the checks that
  confirm it.
- **The check:** a plausible range (15 to 35 °C; the record's highest
  unflagged maximum is 35.4 °C); the days used, 26 of 31; the values with
  a quality flag, 0 of 26. In the seminar also five rows by hand: 1, 2,
  4, 5, 6 July are 21.8, 27.3, 22.9, 21.9, 27.8 °C.
- **CERN practice named with it:** slide 48, two independent experiments.

### 4.2 The CERN link (slide 50, corner tag "CERN")

`https://opendata.cern.ch/record/328`, DOI
`10.7483/OPENDATA.ATLAS.ZBP2.M5T8`. The portal answered 504 in the brief's
session and 200 in the review's, on the same day; the numbers of 1.1 were
then read from the record's page and API and recounted from its file (all
checked): CC0 1.0, one file of 65 630 848 bytes with `adler32:e4717bbe`,
818 238 rows × 35 columns, `-999.0` on 580 253 rows of
`DER_deltaeta_jet_jet`, the three rows of slides 52–53. On the build day
the script reads them again.

## 5. Recap, For the Curious, Check Yourself, glossary

### 5.1 Recap

Slide 58, as written above.

### 5.2 For the Curious (0 min, after the Recap)

1. `# How UTF-8 Packs a Code **Point**` (L03, with Š for ą): U+0160 =
   `1 0110 0000`; as 11 bits `00101 100000`; pattern `110xxxxx 10xxxxxx`;
   `11000101 10100000`; `C5 A0`. A code block highlighted line by line.
2. `# The Same Record in NOAA's Fixed-Width **Form**`: one line per month
   and element, 31 values, `-9999` for a day without a value (readme,
   checked); the address of `LH000026730.dly` *verify*.
3. `# The Five Blank Days, Read from Another **Column**`: `TAVG` on 3, 9,
   10, 14, 30 July is 23.5, 16.0, 15.9, 18.9, 16.9 °C, mean 18.2 °C; on
   the other 26 days 19.0 °C (checked). The blank days were cooler, so
   24.7 °C is more likely too high than too low.
4. `# Line Ends: One Byte or **Two**`: this file ends each line with `0A`
   (51 042 of them, no `0D`, checked); a file written on Windows often has
   `0D 0A`. The `0A` is the last cell of slide 23's line and is in its sum,
   5847; with `0D 0A` the same line would sum to 5860 and its checksum
   would be `E4` = 228.
5. `# The Bits of One Mariner 4 **Picture**`: 6 bits per value, 2⁶ = 64
   shades; 40 000 × 6 = 240 000 bits; at 8⅓ bits per second, 8 hours (all
   three *verify*; the 2026 note found sources that disagree on the time).
The 2026 item 6, "A Change This Checksum Does Not See" (`204` changed to
`240`, the same sum), is gone in the coherence pass: P3 slide 28 owns the
swap and derives it, and this deck names the checksum without deriving it.

### 5.3 Check Yourself (5 questions, `<MCQ>`, 0 min; answers on the lecture page)

1. "How many patterns do 10 bits have?" 20 / 100 / 512 / **1024**. Ten
   doublings: 2¹⁰ = 1024.
2. "The row of 31 July 1915 holds `204` for `TMAX`. What says that this is
   20.4 °C?" the file's first line / **NOAA's readme, which gives `TMAX` in
   tenths of °C** / the three flags after the value / the file's name.
3. "July 2025 has `TMAX` on 26 of 31 days, and the values add up to 6428.
   Which is the mean daily maximum?" 247.2 °C / 207.4 °C / **24.7 °C** /
   20.7 °C. 6428 ÷ 26 ÷ 10; 20.7 counts the five blank days as 0.
4. "An editor shows `Å iauliai` where `Šiauliai` was written. What
   happened?" the file was damaged in the download / the letter was typed
   wrongly / **the bytes are right and were read by another table than the
   one that wrote them** / the font lacks the letter.
5. "A chat tool answers `24.7 °C` to the question as asked. Which says most
   about whether it read the file correctly?" the number of decimals / the
   same answer when asked again / **the number of days it used, and its
   code** / how sure the reply sounds.

### 5.4 Glossary: terms first defined here

Term, then the slide it is first on (the `First on` column). Meanings come
from `terms.json`. 25 terms, the upper limit of CLAUDE.md's 8–25 rows.

| Term | First on |
|--|--|
| bit ("binary" is in its meaning: "a binary digit") | A Switch Has Two States |
| byte | Eight Bits Are One Byte |
| hexadecimal | Hexadecimal: One Digit for Four Bits |
| ASCII | ASCII: a Number for Each Character |
| character encoding, code point, UTF-8 | Unicode and UTF-8: the Letters Beyond ASCII |
| file, checksum (named) | One Line of the File, Byte by Byte |
| format, CSV, column | One Row of July 2025, Field by Field |
| unit | The Unit of `TMAX` Is Written in NOAA's Readme |
| mark (missing-value mark) | A Blank Marks a Day Not Measured |
| share | 26 of 31 Days, Written as a Share |
| mean | The Mean Daily Maximum in July 2025 Was 24.7 °C |
| quality flag | The Three Flags After Each Value |
| variable | Kinds of Variables |
| LLM, prompt | A Language Model Continues a Text |
| specification | The Same Question, Written as a Specification |
| machine check | The Checks of the Machine's Number |
| provenance, DOI | What CERN Open Data Record 328 Carries |
| licence | Open-Data Licences |
| result | What Goes with the Number 24.7 °C |

Changes from the first version: "binary" is no longer a row of its own (it
was mapped to a slide that never says the word); "column (variable)" is two
rows, "column" on the CSV slide and "variable" on slide 39, which keeps the
count at 25; "mean" is first on slide 4, where its definition now stands;
"prompt" is first on slide 41 (it was claimed by two slides); "machine
check" is first on slide 46, whose caption defines it. "Row" is defined on
slide 27 inside the meaning of "CSV" and has no row of its own.

### 5.5 What moves from the slides to the lecture page

The lecture page `lecture_1.md` carries, in its "Lecture notes" section,
what the review took off the main path: the four aims, each with what it
means for the number 24.7 °C (the 2026 table of slide "The Four Aims"); the
parts of the project and how each is graded (the list *verify* against the
course description, plan section 6); the full wording of the rules for
LLMs; what to bring to the seminar; the full prompts, code and answers of
the machine check; the skip list; "Uses" and "Used later in". The slides do
not send the room there.

## 6. The seminar (`seminar_01.md`, rewritten)

VS Code, its Hex Editor, a browser and an LLM chat: no terminal, no Python
(neither is installed yet). Nothing is handed out; every file is typed from
the page or saved from its public address with the browser. The "library"
of this week is the editor.

### The first screen (the recipe's layout)

```text
# Seminar 1 · Information and Data

**Paired lecture:** 01 Information and Data · **Format:** a showcase, then a problem, in class

<!-- ~120 min -->

**Today's question:** do NOAA's daily record and the State Data Agency's
table give the same July for Vilnius?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything happens in VS Code, a browser and an LLM chat.

**If time runs short:** leave out section 2 of Part 2 (the two encodings);
its commands are on the editor card.

??? info "Before the session"   (room, you, the two addresses with source and licence)
```

No run-sheet table: the recipe removed it on 18 Oct 2026 at the lecturer's
request (Critic notes). The plan is visible on the first screen through the
question, the "If time runs short" line and four part headings with their
minutes: 15, 45, 45, 15.

### Part 1 · Set up (15 min)

Install VS Code and its Hex Editor extension; make a new, empty folder
`vilnius-s01` with `data/raw`; open it in VS Code. Nothing else: the README
and its Markdown come in Part 2, where there is something to write. (From
Seminar 1 sections 1–3 and Seminar 3 section 1.) A pair with a laptop that
cannot install shares the neighbour's screen and installs in the break.
The recipe's fixed Part 1 block (`conda create` of `analysis` with
`python=3.14` and the week's library, `conda activate analysis`,
`conda env export --from-history > environment.yml`) does not apply here:
this seminar installs no Python. It starts on the first page that makes
`analysis`, copied as the recipe gives it.

### Part 2 · Showcase (45 min; the lecturer runs it from the page)

1. **The lecture's file, and the machine check live** (15 min). Save
   `LH000026730.csv` into `data/raw` (source and citation in one line).
   `Ctrl+End`: the Status Bar shows `Ln 51043`. 51 043 − 1 (the empty line
   after the last line end) − 1 (the line of column names) = 51 041 rows.
   `Ctrl+G`, `12191`: the row of 31 July 1915 with `"  204"`. Open with the
   Hex Editor and find the text `1915-07-31` (not an offset: an offset
   breaks when NOAA rewrites the file); a few bytes further on the same
   line: `22 20 20 32 30 34 22`. Then the question as asked, to an LLM,
   live, with the file attached. **If the chat does not take a 6.1 MB
   file:** in VS Code search for `"2025-07-`, select the 31 lines, and
   paste them under the file's first line; the page prints these 32 lines
   folded. Then the five-line specification. Real output: 24.7 °C from 26
   days (line numbers and the LLM's answers recomputed on the day). The
   lecturer then makes `AI_USE.md` in the folder and types its first entry
   as the model of the course's check log, three lines: the prediction,
   the check, its number (e.g. "predicted 20 to 30 °C; counted the days
   used; 26 of 31"). **Notice:** which of the two answers names its days. **Ask the room:**
   which of the two do you trust, and what would you check first?
2. **One line with Lithuanian letters, in UTF-8 and in Windows-1257**
   (8 min; Seminar 3, section 4, unchanged). Typed: `Šiaulių AMS: 6 °C`.
   Real output from the 2026 page: 21 bytes in UTF-8
   (`C5 A0 … C5 B3 … C2 B0 43 0A`), 18 in Windows-1257 (`D0 … F8 … B0`);
   reopened with the wrong table: `�iauli� AMS: 6 �C`. **Notice:**
   **Reopen with Encoding** changes what is shown, **Save with Encoding**
   changes the bytes.
3. **A table of the State Data Agency, and the README that describes it**
   (19 min). Indicator `S2R003`, "Vidutinė temperatūra" (the Official
   Statistics Portal, `osp.stat.gov.lt`): eight towns, July, January and
   the year, 30 years (1990, 1995–2023), 720 values in °C with one decimal,
   last updated 21 June 2024 (checked on 17 Dec 2026 through the portal's
   REST address
   `https://osp-rs.stat.gov.lt/rest_json/data/S2R003_M1010201_1`, 21 878
   bytes, plain ASCII with `\u` escapes). The portal's CSV export is saved
   into `data/raw`, opened in VS Code and in the Hex Editor: the separator
   `3B`, the decimal comma `2C`, the bytes of `ė` and `ū` (`EB`, `FB` in
   Windows-1257; `C4 97`, `C5 AB` in UTF-8). Then `README.md` is made, with
   its preview beside it, and the Markdown comes as it is needed: a
   heading, a list, a link, a table, a code span. Its **Data** section
   holds, for each of the two files: source, licence or terms, date
   fetched, unit, mark for "unknown", separator, decimal sign, encoding.
   The export's separator, decimal sign, encoding and the licence:
   *verify* on the day (the design expects `;`, a decimal comma and
   Windows-1257). If the export differs or is not offered, the page types
   six lines in that form (Vilnius, July, 2018–2023: 19,5; 17,1; 17,6;
   22,4; 17,7; 18,1, from the same table) and saves them with **Save with
   Encoding** > **Baltic (Windows 1257)**. **Notice:** the comma means two
   things in two files. **Ask the room:** what would a program that
   expects `,` between fields make of `22,4`?
4. **Editor card** (3 min): Go to Line, Find, the Status Bar's `Ln`,
   `UTF-8` and `LF`; Reopen and Save with Encoding; Open With > Hex
   Editor, find by text and by hex; the Markdown used (heading, list,
   link, table, code span).

Cut on review: the showcase of CERN Open Data record 328 (the record is
slide 50 of the lecture) and the Markdown exercise of Part 1.

### Part 3 · The problem, in pairs (45 min)

"Does NOAA's daily record give the State Data Agency's mean July
temperature for Vilnius?" The problem's file is the State Data Agency's
table; NOAA's record is what it is checked against. Each pair takes one
year from the lecturer, so that the room covers the 30 years (2008, 2021
and 2023 are always given out). Only a year whose July has all its `TAVG`
values is given out: the data script prints the count for each of the 30
Julys and the page lists the years. On 17 Dec 2026 all 30 had 31 values,
none flagged (checked).

1. **Predict:** by how much may two honest sources differ for one July,
   and why? One number, one reason.
2. **Solve:** the table's value for that July; NOAA's value: the mean of
   the `TAVG` fields of that July, divided by 10. With an LLM (the lines
   pasted from VS Code after a search for `"2021-07-`), a spreadsheet, or
   by hand.
3. **Check the machine's work:** count the days used, and say how many the
   month has; the unit (tenths); the column (`TAVG`, not `TMAX`); the
   quality flag, read as the second place between the commas (in `H,,S`
   it is empty: `H` is the measurement flag); the first five days added by
   hand; the answer against the prediction.
4. **Hand in** (the recipe's fixed block; this week has no script and no
   `environment.yml`, since nothing is installed that runs code): in
   `README.md`, the two values, their difference and how each was
   obtained; the one result line, also on the board; and the check log of
   three lines, the prediction, the check, its number, in `AI_USE.md`, the
   file the showcase made and every later seminar keeps.

Numbers for the folded solution (all checked on 17 Dec 2026):

| July | State Data Agency | NOAA: sum of 31 `TAVG` ÷ 31 ÷ 10 | First five days by hand | Line of 1 July |
|--|--|--|--|--|
| 2023 | 18.1 °C | 5557 → 17.9 °C | 178 + 158 + 172 + 191 + 192 = 891 | 50 268 |
| 2021 | 22.4 °C | 6871 → 22.2 °C | 228 + 221 + 206 + 212 + 218 = 1085 | 49 538 |
| 2008 | 15.8 °C | 5482 → 17.7 °C | 156 + 166 + 177 + 173 + 167 = 839 | 44 793 |

Over the 30 years the two sources differ by at most 0.31 °C in 29 years;
in 2008 by 1.9 °C. Folded hints: where a July starts (the search with the
quote mark); the tenths; the column. The solution block does not say which
source is wrong for 2008.

### Part 4 · Show and discuss (15 min)

Two or three pairs show their line. Three questions about the board: why
two honest sources differ by 0.1 to 0.3 °C (two definitions of a day's
mean; rounding to one decimal); what to do about 2008 (a third source:
Open-Meteo's reanalysis at the station's coordinates gives 17.66 °C for
July 2008, checked on 17 Dec 2026, CC BY 4.0; then a note to the table's
maker; never an edit of the raw file); which check caught which machine
error in the room.

### The project step (optional, 15 min, beyond the 120)

On the student's own idea: one sentence with the question; the data source
with its address, licence, unit and mark for "unknown"; the project's own
`AI_USE.md`, its first entry in the same three-line form (the prediction,
the check, its number) with the tool named. The page gives the
parts of the project and how each is graded here (section 5.5). The
seminar's own work does not depend on it.

## 7. Timing and the facts to verify

### 7.1 Timing

| Block | Slides | Minutes |
|--|--|--|
| Opening, with the course plan | 1–5 | 8 |
| Part 1 · Information in Bits | 6–25 | 38 |
| Part 2 · Reading a File by Its Rule | 26–48 | 46 |
| of which the file | 26–40 | 26 |
| of which the LLM, the prompt, the machine check, the rules | 41–47 | 18 |
| of which CERN | 48 | 2 |
| Part 3 · The Parts of a Result, with the closing clip | 49–59 | 22.5 |
| **Main path** | **59** | **114.5** |

Timed on the course's one convention (the shared brief): a demo slide 3 min
plus 1 per predicted press beyond three (13, 21, 34: three presses; 23, 55:
two; all 3 min); a `FormulaSteps` slide 2 to 3 min (10 and 28: 2.5; 30:
2.5 with the bar's step; 32, 33: 2; 54: 3); the room 5 to 8 min, stated in
the note (12: 5); every clip counted at its length (25: 0.5; 59: 2.5).
Against the version before the convention (111.5): 13 +0.5, 23 −0.5, 30
+0.5, 35 −0.5 (the demo of 34 has just printed its four rows), 55 +0.5,
59 +2.5; slide 18 is static, so its 1 min stands. 114.5 lies in the aim
of 110 to 118.

The machine check is two slides, as design 6.1 row 10 now fixes it: 45,
the machine's answer beside the hand's 24.7, starts at minute 80, the
last minute inside 50 to 80; 46, `part="check"`, ends at minute 88,
26.5 min before the end. Every minute added before slide 45 moves it past
the limit: a slide added to Part 1 or to the file slides of Part 2 needs a
cut of the same length before slide 45, and the first cut on hand is
slide 31 (1 min).

Seminar: 15 + 45 + 45 + 15 = 120 min, the project step beyond it.

### 7.2 Facts to verify before or while the deck is built

Still open:

1. NOAA rewrites `LH000026730.csv` (Last-Modified 15 Dec 2026; how often
   is not stated in the readme): on the build day the script prints the
   row count, the size, the SHA-256, the July 2025 values, the flag
   counts, the count of fields per attributes, the missing days per year
   and line 12 191 again; a changed number changes the slides.
2. Whether the terms of the European Climate Assessment (`E`) and of the
   All-Russian institute's archive (`r`) limit passing on the values that
   reach NOAA from them. Until then the file stays in `data/raw` and is
   not put online by the course or by a student's repository.
3. ATLAS 126.0 ± 0.4 (stat) ± 0.4 (syst) GeV and CMS 125.3 ± 0.4 (stat)
   ± 0.5 (syst) GeV in Phys. Lett. B 716 (2012) 1–29 and 30–61; the date
   on the two cards; the number of authors of each paper ("about 3000").
4. Mariner 4: 21 pictures and part of a 22nd, 200 × 200 values, 14–15 July
   1965; 6 bits per value and 8⅓ bits per second (For the Curious only);
   the photo of the hand-coloured picture, its resolution and its credit.
5. The Feynman sentence, word for word, and its year.
6. Windows-1257: checked here with Python's `cp1257` codec; check what VS
   Code shows for the no-break space in `Å iauliai`.
7. The State Data Agency: the licence of its open data; whether the portal
   exports `S2R003` as CSV, and that export's separator, decimal sign and
   encoding; the table's 2008 values for Vilnius (July 15.8, January −0.4)
   against NOAA (17.7, −1.8) and Open-Meteo (17.7, −1.5): the page states
   the three numbers and names no source as wrong.
8. The machine check: every cell marked *to run*; which free tools accept
   a 6.1 MB CSV; the number of tools tried and of those that read the
   whole file (slide 43's note); the dates.
9. The credits of the two clips; that `lhcb_thanks.mp4` is in the video
   release.
10. The project's parts, the presentation weeks, and that the seminar
    follows the lecture on the same Tuesday, against the course
    description and the timetable of 2027 (slide 5, lecture page).
11. The address of `LH000026730.dly` and one of its lines (For the
    Curious).
12. Where −999.0 is written down for record 328 (its page says only
    "undefined"; the challenge's documentation is record 329).
13. Whether NOAA gives a checksum for a by-station file (slide 50 says
    "none given").
14. The line checksum with the line end in the sum (5847 = hex `16 D7`,
    215; with `205`: 216): computed from the checked 5837 and the checked
    line end `0A`, not yet printed by a script; the data script prints
    the sum of each line of `p01_lines.json` with its line end.

Settled by the review on 17 Dec 2026 (all checked; the script prints them
again on the build day):

- The 1790 days without a row, by year (1.1). The first version's "most
  lie in the 1910s and 1940s" was wrong as worded: 884 are in 1915–1917,
  378 in 1883–1884, 300 in 1941 and 1944.
- `PANEVEZYS` and `VARENA` are in the station list (lines 41 642 and
  41 657).
- NCEI's record `gov.noaa.ncdc:C00861`: "Cite as: Menne … doi:10.7289/V5D21VHZ
  [access date]", a use liability and a distribution liability clause; no
  CC0, no Creative Commons licence.
- Record 328: every number of 1.1, the checksum recomputed from the file.
- The 30 Julys of the seminar each have 31 `TAVG` values, none flagged.
- Where the rule of this CSV is written (1.1, "Rule of the file").

## 8. Reuse and cuts

| 2026 | Becomes |
|--|--|
| L03 "Binary: Base 2", "Bit", "Counting from 0 to 4 in Binary", "Byte = 8 Bits", "n Bits Hold 2ⁿ Values", "Hexadecimal: Base 16" | 7, 9, 11, 14, 16 (n becomes k; PNG bulbs become SVG) |
| L03 "The ASCII Table", "Unicode and UTF-8", "Mojibake", "How UTF-8 Packs a Code Point" | 17, 20, 22; For the Curious 1 |
| L03 "The First Five Bytes of weather.csv" | the pattern of 23, on the real line |
| L01 "The Mean Temperature, Computed Two Ways", "What Each Choice Gives for the Mean" | 4, 33, 35 |
| L01 "Mariner 4", "What a Result Needs", "The Path of the Course" | 24, 56, 5 |
| L01 "The Four Aims", "What You Hand In", "Before the Next Session" | the last box and the caption of slide 5; the tables on the lecture page and in the seminar (section 5.5) |
| L02 "The Unit of Each Column", "How Missing Values Are Marked", "The Mean With and Without the −999 Rows", "−999 in a CERN File", "Kinds of Variables", "Decimal Point and Decimal Comma", "The Parts of a Data Record", "Open-Data Licences" | 28, 29, 53, 52, 39, 40, 50, 51 |
| L11 "From a Prompt to the Next Token", "What an LLM Is Not", "A Prompt Without and With Context" | 41, 42, 44 |
| Clips of L01 | 2 of 20: Mariner 4, the closing clip |

Cut, and where it goes: "Before and After" (four slides), "A Show of
Hands", "Habits for This Course", "Learning Outcomes", "Course Structure",
"Schedule", "The Definition of Data", "Unary", "Decimal: Base 10", "Where
Hex Appears", the 18 other clips (the CERN aerial clip among them: it gave
the next slide nothing): parked (`lectures/content/parked/`). The editor,
Markdown and the project folder: the seminar. Binary addition, fixed-width
integers, overflow, floats, text against binary formats: P2. The checksum
derived by hand, the remainder (laddered first there) and the swap the sum
does not see (the old For the Curious 6): P3. The data plan and personal data:
P12. The text-sort card of the ASCII slide and the Python snippet "Text and
Bytes in Python": not used (no code on this deck).

## 9. Decisions taken in this brief

1. **The order inside Part 2.** The design lists "the mean two ways" before
   units, blanks and flags. Here the unit (28) and the blank (29) come
   first, then the mean (32–35): each choice is on a slide before the
   number that depends on it.
2. **No ± in this deck.** The design's Part 3 and its handover row say "a
   result as a number, its ± and how it was made". The range 23.5 to
   25.3 °C is a bound on another quantity (the mean of all 31 days), is
   not even on both sides of 24.7 and is not a standard error. The slides
   say "how far off it could be" and "the range the five blank days
   allow". The registry row for ± stays as it is: P7 read, P9 defined.
3. **ATLAS and CMS** stand on their own slide (48), at the end of Part 2;
   the tagged CERN slide is record 328 (50).
4. **The seminar's problem** compares the State Data Agency's table with
   NOAA's record. The design names the export only for the showcase; the
   comparison gives the room a real disagreement (2008) to deal with.
5. **Section titles.** "One file, two answers" is the design's name for
   Part 2; as a slide title it fails the title test (a pair to decode), so
   the section slide reads "Reading a File by Its **Rule**".
6. **The course's administration is one slide after slide 4, and the LLM
   rules follow the machine check.** The design puts the four aims, the
   LLM policy, the project and the grade into Part 3. Part 3 is now record
   328, licences, the mark, the range, the result, the answer and the
   recap, with 4 min after its last new idea. The aims, the project's
   parts and what to bring go to the lecture page and the seminar. A
   block of three slides after slide 4 was the other choice; it would have
   started the machine check at minute 83.
7. **Slides: 59 with the closing clip**, inside the 50 to 62 that design
   section 2 now gives. Nothing was added to reach the count.
8. **≈ is this deck's second new sign**, read aloud on slide 30; "<" and
   "≤" are written as words. Division is ÷ until slide 30, where the
   fraction bar is laddered once for the course (26 ÷ 31, then 26 over
   31, read aloud); after it every dividing `FormulaSteps` step is a
   stacked fraction, and captions, tables, quick checks and notes keep ÷.
   The bar is counted as a second form of ÷, not as a third new sign.

## 10. Gates and house rules

Before the first slide is written: the style guide is amended as the
design's 6.6 requires (section 11, items 1–2). A builder who reads today's
`docs/style-guide.md` finds `card-glass` and `class: live` for a demo; this
brief and the design say `card card-primary` and `class: demo` /
`class: room`.

Gates: `pnpm qa --only 01-information-and-data` with `check-style.mjs`
failing; `pnpm timing:check`; `node scripts/check-demos.mjs` for the three
components; `node scripts/slide-words.mjs 01-information-and-data --max 25`,
and the table cells counted by hand (at most 4 words); a search of the
deck's visible text for `mod`, `±`, `<`, `≤` and "three characters",
each with no hit, and for `\frac` and `÷` by slide: `\frac` on no slide
before 30, and in every dividing `FormulaSteps` step from 30 on; " %"
(a space before %) with no hit; four-digit numbers closed outside the
tables and strips of slides 14 and 36; `mkdocs build --strict` (without `-q`);
screenshots read as contact sheets; heavy renders inside
`flock /tmp/slidev-stage-shots.lock`. `pnpm qa:runners` has nothing to press
on this deck.

House rules: no library call and no code to run on a slide; no
question-first slide (a quick check comes after the slide that teaches its
method); no slogan and no teaser (no number on a slide without its unit
and what it is); no visible reference to another lecture, and no spoken
one beyond the two handover lines; U+2212 for every minus that is not a
byte of the file (`-999.0` and `-9999` in code type keep the file's
hyphen); every figure vector, the Mariner photo the one bitmap; a deck
never sends the room to a file or to the workbook; no "made up" label and
no invented data: every number on a slide is printed by the data script
from the real file.

## 11. The review of 17 December 2026: what changed, and what must change elsewhere

Each issue of the review, and where its fix is:

| # | Issue | Fix in this brief |
|--|--|--|
| 1 | ATLAS and CMS: "smaller than either's uncertainty" was false | sentence deleted; the comparison only under **If asked:** (48) |
| 2 | "three characters" of the attributes | "three flags separated by commas" in 1.1, slides 36, 37, 44, 46, Check Yourself 2, the seminar; `H,,S` of the same row as the second drawing |
| 3 | "its ±" on a P1 slide | no ± anywhere; slide 56 retitled; decision 2 rewritten |
| 4 | "mod 256" | readout "checksum (the last byte of the sum)", 5837 = hex 16 CD, CD = 205 (23); 3.3. Since the coherence pass: 5847 = hex 16 D7, D7 = 215, the line end in the sum (section 13) |
| 5 | Part 3 carried the admin tables | one course slide (5); LLM rules after the machine check (47); cells of at most 4 words |
| 6 | The range asserted in a note | derived on slide 54, checked by the slider on 55; old slide 59 folded into the Answer |
| 7 | Two orders of the unit conversion | slide 32 in tenths, the same three steps as 33; ≈ for a rounded value |
| 8 | Fraction bar and ÷ mixed; "<", "≤" unannounced | ÷ until slide 30, the bar laddered there and used in every dividing `FormulaSteps` step after it, ÷ in captions, tables, quick checks and notes (the coherence pass, section 13); comparisons in words |
| 9 | Quick check before its method | slide 14 teaches 31 days, then 51 041 rows; the check (15) is on 366 days |
| 10 | Teaser caption on slide 4 | caption replaced by the definition of the mean; keyword on "July" |
| 11 | Titles and wordings | slides 13, 24, 52 retitled; "a plausible range" (46); caption of 28 |
| 12 | The Vilnius file under CC0 | out of the CC0 card (51); licence row of 1.1 and of the data card |
| 13 | Where the rule of this CSV is written | 1.1 "Rule of the file"; **If asked:** on 28 (see Critic notes) |
| 14 | Part 3 does not stand alone; spoken forward references | 1.3 rewritten; the lines deleted from the notes of 23 and 41 |
| 15 | Row, column, mean used before they are defined | mean on 4; row and column on 27; slide 39 without the ordinal row |
| 16 | 26 glossary terms; two wrong mappings | 25 terms (5.4) |
| 17 | Seminar Part 1 of 30 min | 15 min; Markdown in showcase 3; the record 328 showcase cut; the first screen written out |
| 18 | Fragile seminar steps | 51 043 − 1 − 1 spelled out; find by text; count of `TAVG` per July; a fallback for the upload |
| 19 | Unchecked claims in notes | three settled by computation (7.2), two tied to *to run* or *verify*; "1 in 153" |
| 20 | Decorative clip, repeated demos | clip cut; slide 18 at 1 min (static since the coherence pass, section 13); 59 folded into 57 |
| 21 | Style guide against the brief | section 10 and the list below; old slides 57 and 58 are now one slide with a title that names no lecture |

Changes this brief needs in files it may not edit:

1. **`docs/style-guide.md`** (before this deck is built, in the commit of
   the checker, design 6.6): `card card-primary` without `card-glass`; the
   slide forms `class: demo`, `class: room`, `class: live` with their
   corner tags; the vocabulary of design 6.2; a section "Mathematics" with
   the ladder and the course's rules as the coherence pass sets them
   (section 5): a stacked fraction in every `FormulaSteps` or `$$` step
   that defines a quantity, ÷ in running arithmetic in captions, tables,
   quick checks and notes, "/" only inside code and file paths, the bar
   laddered once on P1 slide 30; ≈ for a rounded value; no space before
   %; a thin space from five digits upward, four-digit numbers closed
   except in a column that mixes four- and five-digit numbers; a
   comparison in words until "<" comes in P4 (as code, read aloud) and
   "≤" on P6 slide 18.
2. **`check-style.mjs`** (and `fmt.js`): accept the elementary tokens
   `\times`, `\div`, `\approx` and `\frac` (after P1 slide 30) without a
   registry row; enforce the division, percent and thin-space rules of
   item 1; for a deck marked 2027, flag `\pm`, `\le` and "mod" before the
   week that introduces them.
   If the cross-lecture-word check comes to include the bare word
   "lecture", slide 5's caption ("a lecture, then its seminar") is this
   deck's one allowed exception.
3. **`slide-words.mjs`:** count the words of table cells (today a table is
   skipped), or report cells of more than 4 words.
4. **The design, P1 data row:** "three attribute characters per value
   (measurement, quality, source)" becomes "three flags per value,
   separated by commas (measurement, quality, source), each of which may
   be empty".
5. **The design, P1 parts, its handover row in 3.3, and the P1 machine
   check:** "its ±" becomes "how far off it could be"; Part 3 no longer
   holds the aims, the policy and the grade; "the order of magnitude"
   becomes "a plausible range".
6. **`datasets.json`, keys `ghcn-vilnius` and `ghcnd-stations`** (not yet
   in the repository; the shared brief writes the four shared entries
   once): the common rows of 1.1 (maker, address, licence as P7 quotes
   NOAA's record plus "no licence named; not CC0", size 6.1 MB, mark), the
   attributes and the two addresses of the rule among them; this deck's
   per-deck fields `columns_used` and `row_verbatim`.
7. **`FormulaSteps.vue`:** the course's stated subset, `\div` among it.
8. **`terms.json`:** the 25 terms of 5.4, "binary" inside the meaning of
   "bit", "row" inside the meaning of "CSV".

## 12. Critic notes

Where the review was not followed to the letter, and why.

- **Issue 13, the address to cite.** The review asks to cite the access
  folder's own `doc/readme.txt` for this CSV. That file was fetched on
  17 Dec 2026: it is the same `.dly` readme (version 3.34, older than the
  3.35 under `pub/`) and does not describe the wide CSV either. The
  folder's PDF gives the order measurement, quality, source, but is
  written for NOAA's order form and gives the unit as "Fahrenheit or
  Celsius as per user preference". So the brief cites the PDF, section B,
  for the order of the flags, section III of `readme.txt` for the unit and
  the letters, and says that the wide layout is named only by the file's
  first line. The **If asked:** line "two places" is on slide 28.
- **Issue 17, the run sheet.** `docs/seminar-page-recipe.md` no longer
  asks for one: the run-sheet table was removed on 18 Oct 2026 ("don't
  need the run sheet in the seminar, it clutters the text"). The brief
  writes out the first screen the recipe does require (question, where
  the typing happens, "If time runs short", "Before the session") and
  gives the four parts their minutes.
- **Issue 5, the first of its two fixes.** A 5-min block after slide 4
  starts the machine check at minute 83, past the design's limit of 80.
  The second fix was taken: one slide, the rest on the lecture page and
  in the seminar. Even so the check starts at minute 80 exactly (7.1).
- **Issue 5, "cells of at most 4 words" in the Recap.** The design fixes
  the Recap as `| Part | You can now |`; a cell of 4 words cannot say what
  a part taught. Its cells hold up to three items of at most 4 words.
- **Issue 6, one slide.** The derivation and the slider are two slides (54
  and 55), not both on old slide 53: six steps and a demo do not fit one
  slide, and the ladder wants the number before its check. The result
  (56) follows as a third slide. Demo slides stay at 6.
- **Issue 9, the table of doublings.** It runs from 2⁸, not 2¹⁰: it starts
  at the byte's 256, which the room already has, and so also holds the
  512 of the quick check.
- **Issue 10, the keyword.** Of the two offered forms the keyword on a
  word ("in **July** 2025") was taken, with the number kept in the title.
- **Issue 14, the note of slide 3.** Its **Say:** line about the record
  coming back twice stays: it is one of the two spoken links the design's
  handover form (3.1, point 4) allows, and it names no lecture.
- **Issue 15, "mean".** Its definition was put on slide 4 in full, not
  only the gloss "(average)", so the glossary's "First on" is slide 4.
- **Issue 2, a fact that qualifies it.** In this file no `TMAX` value has
  a measurement flag (0 of 42 719, checked), so the old line "the second
  character" gave right answers for `TMAX` here. It is still wrong as a
  rule of the file: `TAVG` has `H,,S` on 11 635 rows, and the seminar's
  problem reads `TAVG`. The fix stands.
- **Issue 18, two facts.** The offset `00152E2C` was still right on the
  second fetch, and all 30 Julys have 31 `TAVG` values. Both fixes stand
  all the same: the page finds by text and counts the days.
- **Issue 19, the station list.** Besides the two names: one of the "22
  Lithuanian stations" is `SOVETSK` (`LH000026614`), so the brief now says
  "22 stations under the country code `LH`".
- **Issues 2, 3, 21, the other files.** This revision may edit only this
  brief. The lines of the design, the style guide, `datasets.json` and the
  scripts that must follow are listed in section 11.

## 13. The cross-course coherence fixes of 17 December 2026: what each changed here

| # | Fix | What changed in this brief |
|--|--|--|
| 1 | Division in one rule; the bar laddered once, in P1 | Section 2's rule "÷ everywhere" became "÷, and the bar from slide 30". Slide 30 has four steps: `26 \div 31`, `\frac{26}{31}` read "26 over 31", `\approx 0.84`, `= 84\%` (2.5 min). The dividing steps of 32, 33 and 54 are stacked fractions; 10 and 28 (before 30) keep `\div`; captions, tables, quick checks and notes keep ÷. 3.5 names the course's `FormulaSteps` subset; the gates of section 10 search `\frac` by slide; decision 8, the ladder table, section 11 items 1, 2 and 7 and issue 8 follow |
| 2 | Percent closed; a thin space from five digits | `84%`, `97%`, `0.66%` (1.1, slides 30, 31, 38); four-digit numbers stay closed (`5847`, `6428`, `1790`); the strip of slide 14 (`1 024` to `65 536`) and the source column of slide 36 (`4 055`) mix four- and five-digit numbers and carry the thin space throughout |
| 3 | One checksum rule, the line end in the sum | 1.1, slide 23, 3.3 and the ladder table: 124 bytes, 5847 = hex `16 D7`, checksum `D7` = 215; `205` gives 216. The readout label is the prop `checksum-label`. The checksum is shown and one character changed, nothing derived; For the Curious 6 (the swap) is gone (P3 slide 28 owns it); `BitBulbs` checks 215 = `D7` instead of 205 = `CD`. For the Curious 4 adds the line end's share of the sum (`0D 0A`: 5860, `E4` = 228). The remainder is P3's (section 8) |
| 4 | One data card per shared file | 1.1 is split into common rows (maker, address, licence, size, mark) and this deck's per-deck fields `columns_used` and `row_verbatim`. The licence row quotes NOAA's record as P7 does, plus "no licence named; not CC0"; no WMO sentence; 6.1 MB. Slide 3's card, slide 50's licence cell, slide 51's fourth card and its note use those words; the station list of slide 22 is the entry `ghcnd-stations` with the same licence row |
| 5 | One merged `notation.json` | The ladder's closing paragraph names the rows of `notation.json` this deck uses (2^k, k first as the count of bits, N and x̄ in words only). "<" and "≤" stay words here; section 2 and section 11 item 1 now say where they come (P4 as code, read aloud; P6 slide 18, "at most") |
| 6 | Two fixed seminar blocks | The recipe's Part 1 block is named and does not apply (no Python this week). Hand in follows the fixed block: the result line, `README.md`, and the check log of three lines (the prediction, the check, its number) in `AI_USE.md`, which showcase 1 makes and fills with the lecturer's model entry; no script and no `environment.yml` this week. The project step uses the same three-line form |
| 7 | One timing convention | Re-timed in 7.1: 13 (3 presses, 3 min), 21, 34 (3 min), 23 and 55 (2 presses, 3 min); slide 18 became a static `BitBulbs` slide (1 min) rather than a 3-min demo, so that the machine check still starts at minute 80; 35 at 1 min; the closing clip counted at 2.5 min. Main path 114.5 min, 59 slides (inside 50 to 62). The machine check keeps its two slides, 45 and 46 |
| 8 | Links in words | The lecture page's "Used later in" gives titles as links with the notion in brackets; slide 57's `**Say:**` line no longer says "the next lecture" |

Open for the shared briefs (this brief may not settle them):

1. **The line end outside line mode.** Fix 3 says the line end is a cell
   of `TextBytes` and is in the sum. Slide 21 (`Vilnius`, 7 bytes) and the
   exit object of 57 (`24.7`, four bytes) show words, not lines; this
   brief applies the rule to `mode="line"` only. If the shared rule means
   every mode, slide 21's caption and the exit object change.
2. **The raised number in the subset.** The stated subset lists `e^{}`;
   slide 10 needs `2^{3}`, `2^{8}`, `2^{k}`. This brief reads `e^{}` as the
   raised-number form; if it means the exponential only, the subset names
   `^{}` or slide 10 writes the powers as text (3.5).
3. **Where the machine's answer stands.** Design 6.1 row 10 wants it
   "where that number first exists"; 24.7 by hand first exists on slide
   33. Slide 45 comes later because the specification of slide 44 needs
   the flags (36) and the LLM slides (41–44); the fix names P1's 45 and 46
   as the model, so the order stays. Its start, minute 80, leaves no
   margin; slide 31 is the first cut if a minute is added before it.
4. **`DataCard`'s prop.** P1 and P2 write `set=`, P6 and P7 `id=`; the
   shared brief picks one and every brief follows.
5. **The fraction bar and the limit of two new signs.** This brief counts
   the bar as a second form of ÷, not a new sign. If the checker counts it
   as a sign, P1 has three and either the limit or the count needs a line
   in the design.
