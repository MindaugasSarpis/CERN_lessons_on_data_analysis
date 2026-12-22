# Build brief · P14 · Machine Learning: from a Threshold to a Language Model

Date: 17 December 2026, revised the same day after the review (section 8)
and again for the cross-course coherence fixes (section 9).
Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (the design)
and `docs/style-guide.md`. Planning only: this file changes no deck, page,
component or script.

Marks on numbers: **(c)** = computed on 17 Dec 2026 from the file (numpy
2.5, pandas 3.1, scikit-learn 1.9.1), by scratch scripts outside the
repository; *verify* = from a published page or from memory; *to compute*
= not worked out yet; *to record* = the output of an LLM run made when the
deck is built. **`figures/src/p14_data.py` is committed with the first
draft of the deck, before any slide is written, and prints every (c)
number of this brief**; a number the script does not print is not used.

`opendata.cern.ch` did not answer in the morning of 17 Dec 2026 (HTTP 504
on the record page and on the file). The record page answered later that
day and was read (7.3); the file was not fetched from it. Every **(c)**
for record 328 was computed on a copy of
`atlas-higgs-challenge-2014-v2.csv.gz` held in a public GitHub repository
(65 630 848 bytes, sha256
`f370a6c17b2c8f552fb4620385cf8667f9943a5b1afb3f7c6ead84510d04a8dc`). The
data script downloads the file from the record itself and compares size and
checksum with these and with the record page before any number is used.

## 1. Header

### 1.1 Identity

| | |
|--|--|
| Week, title | P14 · Machine Learning: from a Threshold to a Language Model |
| Slug | `14-machine-learning` |
| Source file | `lectures/content/slides/14_Machine_Learning.md` (until the 2026 decks move to their archive prefix, `14_Concepts_of_Data_Analysis.md` also starts with `14_`; the manifest names the file; check the `NN` key of `gen-glossary.mjs`) |
| Manifest keys | `"style": 2027`, `"timing": "notes"`, `"draft": true`; `seminar` unset (its own number) |
| Lecture page | `lectures/workbook/docs/lectures/lecture_14.md` (new; the 2026 page of that number is in `lectures/workbook/parked/lectures/`) |
| Seminar page | `lectures/workbook/docs/seminars/seminar_14.md`, `# Seminar 14 · scikit-learn` |
| Data script | `figures/src/p14_data.py` → `public/data/p14_points.*`, `p14_scores.json`, `p14_text.json`, `p14_attention.json` |
| Aims on the cover | `aims: [tool-agnosticism, reproducibility]` (proposed: the idea before the library; a result with the check that was made on it) |

### 1.2 Data sets (entries for `datasets.json`)

**A. ATLAS Higgs machine-learning challenge 2014**

| Row of the data card | Content |
|--|--|
| What | one row per simulated proton–proton collision as the ATLAS detector would record it; each row labelled signal or background. The record page, read 17 Dec 2026: signal, "events in which Higgs bosons (with a fixed mass of 125 GeV) were produced"; background, "other known processes that can produce events with at least one electron or muon and a hadronic tau, mimicking the signal" |
| Who made it | the ATLAS collaboration, for the Higgs boson machine-learning challenge (Kaggle, May to September 2014: CERN Open Data's page on the challenge, read 17 Dec 2026); documentation: Adam-Bourdarios et al., "Learning to discover: the Higgs boson machine learning challenge" (*verify the citation*) |
| Address, licence | `https://opendata.cern.ch/record/328`, title "Dataset from the ATLAS Higgs Boson Machine Learning Challenge 2014"; DOI 10.7483/OPENDATA.ATLAS.ZBP2.M5T8; CC0-1.0 (all three read on the page, 17 Dec 2026). File `atlas-higgs-challenge-2014-v2.csv.gz` (*verify the name and size in the page's file list*: the page text reports one file of 186.5 MiB, which is the size of the CSV once unpacked) |
| Columns, size | 35 columns × 818 238 rows (the page: 818 238 events); 65.6 MB compressed, 195.5 MB as CSV **(c)**: `EventId`; 30 quantities (13 `DER_…`, 17 `PRI_…`); `Weight`; `Label` (`s` or `b`); `KaggleSet`; `KaggleWeight` |
| How it marks what it does not know | `-999.0` where a quantity cannot be computed for that collision, in 11 columns: `DER_mass_MMC` on 124 602 rows (15.2%), the three columns of the leading jet on 327 371 (40.0%), the seven that need two jets on 580 253 (70.9%); 223 574 rows have no mark **(c)**. The record page says "undefined" and does not print the value: *verify* `-999.0` in the documentation |
| One row, verbatim (cut with `…` on the slide) | `100000,138.47,51.655,97.827,…,113.497,0.00081448039868,s,t,0.00265331133733` **(c)** |

Rows by `KaggleSet` and `Label` **(c)**; the letters as the record page
explains them (read 17 Dec 2026):

| `KaggleSet` | the page's word | rows | background | signal | name on slides |
|--|--|--|--|--|--|
| `t` | training | 250 000 | 164 333 | 85 667 | the training rows |
| `b` | public leaderboard | 100 000 | 65 975 | 34 025 | the test rows |
| `v` | private leaderboard | 450 000 | 296 317 | 153 683 | not used |
| `u` | unused | 18 238 | 12 053 | 6 185 | not used |
| all | | 818 238 | 538 678 | 279 560 | – |

The first 250 000 rows of the file are the training rows (`EventId`
100000–349999). **The 100 000 test rows do not follow as a block: they lie
singly among the `v` and `u` rows, from row 250 001 to the end of the file
(c).** The seminar's set-up depends on this (section 6, Part 1).

The two columns of the lecture, both defined on every row **(c)**:

- x₁ = `DER_mass_transverse_met_lep`, "the transverse mass" (GeV): a mass
  computed from the lepton and the missing momentum; 0.0 to 968.7; on the
  training rows mean 49.240, s 35.345.
- x₂ = `PRI_tau_pt`, "the tau momentum" (GeV): the momentum of the tau
  candidate across the beam; 20.0 to 764.4; mean 38.707, s 22.412.

One sentence of physics for the note of slide 6, each *verify* in the
challenge documentation: signal is H → ττ with one tau seen as an electron
or muon and one as hadrons; the background is mostly Z → ττ, top pairs and
W bosons with jets; a W gives a transverse mass up to about 80 GeV.

**B. Faraday, "The Chemical History of a Candle"**

| Row of the data card | Content |
|--|--|
| What | six lectures for a young audience on what happens in a candle flame |
| Who made it | Michael Faraday, Royal Institution, London (Christmas 1860–61, *verify*); edited by William Crookes; the impression of Chatto & Windus, 1908 **(c, title page)** |
| Address, licence | Project Gutenberg eBook 14474, `https://www.gutenberg.org/ebooks/14474`, plain text `https://www.gutenberg.org/cache/epub/14474/pg14474.txt`; public domain in the USA, Project Gutenberg licence **(c, file header)** |
| Size | 33 236 words, 2450 different ones, in the six lectures **(c)**; by lecture 5772, 4763, 5605, 5057, 6016, 6023 |
| How it marks what it does not know | it has no mark: a pair of words the text never holds has the count 0 |
| One sentence, verbatim | "Now, that water was produced by the candle." (Lecture III) **(c)** |

The card's sentence is not the sentence of the room demo. "You see how it
burns in the air." (Lecture IV **(c)**; the first draft said Lecture III)
appears on no slide, in no demo passage and in no caption before slide 39.

File checked: 246 936 bytes, sha256
`ee17c709443e87dd8d36e2f8d7065e54344bc5182e0dc856c08f058fbd9b013f`,
"most recently updated: October 20, 2026" **(c)**. The script records the
download date and checksum.

The rule that makes the words, written on the lecture page and applied by
the script **(c)**:

1. the text between the `*** START` and `*** END` lines;
2. from the second `LECTURE I.` (the first is in the contents) to the
   second `LECTURE ON PLATINUM`: the six candle lectures with their
   headings; the lecture on platinum and the notes are left out;
3. text in square brackets removed (123 items: figure labels, note numbers);
4. `’` read as `'`, `_` as a space, everything in lower case;
5. a word is a run of letters, with one inner apostrophe allowed.

### 1.3 The numbers of the deck

**Record 328, all rows (c)**

- `DER_mass_MMC`: mean −48.8 GeV with the marks, 121.9 GeV without; signal
  is 7.4% of the 124 602 rows with the mark (9189) and 39.0% of the rest.
- `Weight`: signal rows hold four values (0.000461025, 0.000461282,
  0.000814480, 0.005720683); background rows run from 0.019533 to 2.386316.
  Sum over signal rows 691.99, over background rows 410 999.85: signal is
  0.17% of the collisions the file stands for and 34.2% of its rows.
  `Weight` < 0.01: all 279 560 signal rows and no background row. On the
  training rows `Weight` has s = 0.572: the gap between the classes
  (0.0057 to 0.0195) is 0.024 of that spread.

**Training rows, 250 000 (c)**

- Always background: 164 333 right, 65.7%. Always signal: 85 667, 34.3%.
- Rows per 10 GeV of x₁, from 0 (the last bin is 150 and above):
  signal 20 747, 16 071, 12 670, 10 043, 7814, 6100, 4353, 2786, 1754,
  1033, 608, 431, 300, 210, 162, 585; background 14 672, 12 939, 11 808,
  12 184, 13 329, 15 829, 19 660, 22 320, 17 547, 10 469, 5637, 3100,
  1671, 997, 655, 1516.
- Share of signal per 10 GeV of x₁: 0.59, 0.55, 0.52, 0.45, 0.37, 0.28,
  0.18, 0.11, 0.09 (to 90 GeV); then 0.09, 0.10, 0.12 and 0.21 above
  120 GeV.
- The cut "signal if x₁ < cut", truth in rows, the decision in columns:

| cut (GeV) | signal kept | signal lost | false alarms | background rejected | efficiency | false-alarm rate | purity | right |
|--|--|--|--|--|--|--|--|--|
| 20 | 36 818 | 48 849 | 27 611 | 136 722 | 0.430 | 0.168 | 0.571 | 173 540, 69.4% |
| 28.4 | 47 743 | 37 924 | 37 520 | 126 813 | 0.557 | 0.228 | 0.560 | 174 556, 69.8% |
| 30 | 49 488 | 36 179 | 39 419 | 124 914 | 0.578 | 0.240 | 0.557 | 174 402, 69.8% |
| 40 | 59 531 | 26 136 | 51 603 | 112 730 | 0.695 | 0.314 | 0.536 | 172 261, 68.9% |
| 60 | 73 445 | 12 222 | 80 761 | 83 572 | 0.857 | 0.491 | 0.476 | 157 017, 62.8% |
| 66.7 | 76 506 | 9 161 | 93 490 | 70 843 | 0.893 | 0.569 | 0.450 | 147 349, 58.9% |
| 70 | 77 798 | 7 869 | 100 421 | 63 912 | 0.908 | 0.611 | 0.437 | 141 710, 56.7% |

  In steps of 0.1 GeV the most rows are right at 28.4 GeV. The best single
  cut on any of the 30 columns is this one; no other column reaches 69.3%.
- **Cost** = signal lost × cost of a miss + false alarms × cost of a false
  alarm.

| cut (GeV) | 20 | 30 | 40 | 60 | 70 | 80 |
|--|--|--|--|--|--|--|
| both cost 1 | 76 460 | 75 598 | 77 739 | 92 983 | 108 290 | 127 824 |
| a miss costs 5 | 271 856 | 220 314 | 182 283 | 141 871 | 139 766 | 148 156 |

  **The cheapest cut in steps of 0.1 GeV: 28.4 GeV when both cost 1 (cost
  75 444); 66.7 GeV when a miss costs 5 (cost 139 295: 5 × 9161 +
  93 490).** In steps of 1 GeV: 28 and 67 GeV. Among the five cuts of the
  slide's table the lowest are 30 and 70 GeV. (The first draft's "from 30
  to 60 GeV" held only among its four cuts.)
- **The ± of a share.** Efficiency at 30 GeV: 49 488 ÷ 85 667 = 0.5777.
  √n ÷ N = √49 488 ÷ 85 667 = 0.0026; times √(1 − 0.5777) = 0.650: 0.0017.
  On the slides: 0.5777 ± 0.0017. Check: the training rows shuffled
  (`numpy.random.default_rng(0)`) and cut into 50 blocks of 5000 rows
  give 50 efficiencies with s = 0.0115; for one block √n ÷ N = 0.0184, and
  with the factor 0.0119. For a share of 0.75 of 100 000 rows: 0.0027 ×
  0.50 = 0.0014.
- The first eight rows:

| `EventId` | `DER_mass_MMC` | x₁ | x₂ | `Label` |
|--|--|--|--|--|
| 100000 | 138.470 | 51.655 | 32.638 | s |
| 100001 | 160.937 | 68.768 | 42.014 | b |
| 100002 | −999.0 | 162.172 | 32.154 | b |
| 100003 | 143.905 | 81.417 | 22.647 | b |
| 100004 | 175.864 | 16.915 | 28.209 | b |
| 100005 | 89.744 | 13.550 | 53.651 | b |
| 100006 | 148.754 | 28.862 | 28.850 | s |
| 100007 | 154.916 | 10.418 | 78.800 | s |

  With w₁ = −0.03, w₂ = 0 the line stands at x₁ = b ÷ 0.03. At b = 0.9
  (30 GeV) three of the eight are wrong (100000, 100004, 100005). Moving b
  from 0 to 5, the count of wrong rows reads 3, 2, 3, 4, 3, 2, 3, 4, 5,
  with jumps at b = 0.31, 0.41, 0.51, 0.87, 1.55, 2.06, 2.44, 4.87. The
  mean loss of the eight is 0.5689 at b = 0.9 and lowest, 0.5680, at
  b = 0.805.
- The cut as a score (brief notation: w₁, w₂, b): −0.03, 0, 0.9: u = 0 at
  x₁ = 30 GeV; 174 402 right with exact arithmetic (floating point puts two
  rows at 30.000 on the other side: 174 404); mean loss 0.576.
- The neuron set by hand: −0.03, 0.04, −0.9: signal kept 41 739, lost
  43 928, false alarms 25 669, rejected 138 664; 180 403 right, 72.2%;
  mean loss 0.567. Its line: x₂ = 0.75 x₁ + 22.5.
- Three rows through it: 100007: u = −0.313 + 3.152 − 0.9 = 1.939,
  ŷ = 0.874, loss 0.134. 100001: u = −2.063 + 1.681 − 0.9 = −1.282,
  ŷ = 0.217, p = 0.783, loss 0.245. 100000: u = −1.550 + 1.306 − 0.9 =
  −1.144, ŷ = 0.242, loss 1.421.
- The three together: 0.874 × 0.783 × 0.242 = 0.166 (the product of the
  three shown numbers; 0.1653 unrounded); −ln 0.166 = 1.80; 0.134 + 0.245 +
  1.421 = 1.800.
- One update on row 100000 from −0.03, 0, 0.9 with η = 0.0001:
  u = −0.650, ŷ = 0.343, loss 1.070, y − ŷ = 0.657. Nudge of w₁ by
  +0.0001: the loss goes from 1.06983 to 1.06644, by −0.00339: slope −33.9;
  (y − ŷ) x₁ = 0.657 × 51.655 = 33.9. Nudge of w₂ by +0.0001: the loss
  changes by −0.00214: slope −21.4; (y − ŷ) x₂ = 0.657 × 32.638 = 21.4.
  The step: w₁ ← −0.03 + 0.0001 × 0.657 × 51.655 = −0.0266; w₂ ← 0 +
  0.0001 × 0.657 × 32.638 = 0.0021; b ← 0.9001; then u = −0.404, ŷ = 0.400,
  loss 0.916.
- Training on two columns (both ÷ 100, start at 0, 0, 0, η = 1, the mean
  step over all rows): mean loss 0.693 (start, = −ln 0.5), 0.656 (pass 1),
  0.638 (2), 0.607 (10), 0.556 (100), 0.553 (1000; unchanged at 3000). Per
  GeV: −0.0257, 0.0201, −0.316. With these rounded numbers: signal kept
  38 168, lost 47 499, false alarms 23 587, rejected 140 746; 178 914
  right, 71.6%.
- In GeV with η = 0.0001, from the cut at 30 GeV: mean loss 0.5759 → 0.5701
  after 20 000 passes, still far from 0.5527 (for an **If asked:**).
- Share of signal per unit of the trained u, beside the sigmoid at the
  middle of the bin: −3 to −2: 0.083, 0.076 (25 025 rows); −2 to −1: 0.141,
  0.182 (80 060); −1 to 0: 0.421, 0.378 (79 268); 0 to 1: 0.617, 0.622
  (54 806); 1 to 2: 0.643, 0.818 (5472); above 2: about 0.58 (1477).
- **One neuron on the 30 columns, by the lecture's own update** (each
  column rescaled with the training rows' mean and s; start at 0; η = 0.5;
  the mean step over all rows; 3000 passes; the loss falls at every pass):
  mean loss 0.6931, 0.6425 (pass 1), 0.5486 (10), 0.5069 (100), 0.4975
  (1000 and 3000). Training rows right: 187 560, 75.0%. Row 100000 through it:
  x₁ rescaled, (51.655 − 49.240) ÷ 35.345 = 0.068; the 30 products add to
  0.492, the largest +1.599 (`DER_mass_jet_jet`), +0.911
  (`DER_deltar_tau_lep`), −0.490 (`PRI_jet_num`), −0.440 (`DER_mass_vis`);
  b = −0.911; u = −0.419; ŷ = 0.397 (a signal row called background).
- **The same with `Weight` as a 31st column** (same step, 3000 passes):
  mean loss 0.131 and still falling; the weight on `Weight` is −11.1, the
  next largest in size 0.76. After 1000 passes 94 150 test rows are right,
  after 3000 passes 95 091: the count keeps rising with more passes.
- `DER_mass_MMC`, rows with a value (211 886): share of signal 0.02 below
  60 GeV, 0.09 (60–80), 0.17 (80–90), 0.28 (90–100), 0.44 (100–110), 0.59
  (110–120), 0.68 (120–130), 0.69 (130–140), 0.63 (140–150), 0.45
  (150–170), 0.16 (170–200), 0.05 above 200. One cut, signal above
  107.8 GeV: 169 726 right, 67.9%. A window, 110 to 155 GeV: signal kept
  53 283, lost 32 384, false alarms 29 632, rejected 134 701; 187 984
  right, 75.2% (For the Curious).

**Test rows, 100 000 (c)**

| rule | right (signal kept, lost, false alarms, rejected) |
|--|--|
| always background | 65 975 |
| one cut, x₁ < 30 GeV | 69 732 (at 28.4 GeV: 69 727) |
| one neuron, two columns, trained | 71 727 |
| one neuron, 30 columns, the lecture's update | 75 058 (18 223, 15 802, 9140, 56 835) |
| the mass window 110–155 GeV (For the Curious) | 75 370 |
| one neuron, 30 columns and `Weight`, the lecture's update, 3000 passes | 95 091 (33 379, 646, 4263, 61 712) |
| the best single cut over the 31 columns, found on the training rows: `Weight` below a cut in the gap | 100 000 |

The 30-column neuron at three cuts on ŷ: 0.3: 28 189, 5836, 22 540,
43 435; efficiency 0.828, false-alarm rate 0.342, purity 0.556, 71.6%
right. 0.5: 0.536, 0.139, 0.666, 75.1%. 0.7: 7013, 27 012, 2173,
63 802; 0.206, 0.033, 0.763, 70.8%. With `Weight`, at 0.3: 33 905, 120,
6812, 59 163 (93.1%); at 0.7: 30 932, 3093, 1976, 63 999 (94.9%).

For the seminar only, scikit-learn 1.9.1 (`StandardScaler` +
`LogisticRegression(max_iter=500)`;
`HistGradientBoostingClassifier(random_state=0)`): the pipeline on 30
columns 75 059 (18 225, 15 800, 9141, 56 834), one row more than the
lecture's update (its fit carries a penalty and another minimiser); with
`Weight` 99 663 (34 019, 6, 331, 65 644); boosted trees on 30 columns
83 944 (24 595, 9430, 6626, 59 349), with `Weight` 100 000. **None of
these four numbers is on a slide.**

The rows the boosted trees keep at 0.5 stand, by their weights, for 475
signal collisions among 27 463 background ones: a purity of 1.7%, against
78.8% counted in rows (seminar page). For the Curious 9 shows the same
for the 30-column neuron, whose purity in rows is 0.666 (*to compute*).

**The text (c)**

- 33 236 words; 2450 different; 1021 occur once; 15 303 different pairs;
  27 102 different triples. Possible contexts: 2450; 2450² = 6.0 × 10⁶;
  2450³ = 1.5 × 10¹⁰.
- Most frequent: the 2271, of 1156, and 1063, it 930, a 849, is 767.
- Ids in order of first appearance: lecture 0, i 1, a 2, candle 3, the 4,
  flame 5, … duty 2449. "now that water was produced by the candle" =
  159 60 309 274 228 19 4 3.
- After "carbonic" (64): acid 63, oxide 1. After "lime" (43): water 31,
  and 3, which 2. After "the" (2271): air 137, candle 115, water 94, flame
  78, same 74; 524 different words. After "at" (118): the 45, once 18, home
  6, then one, a, it with 5 each; the 49 other occurrences are spread over
  further words. After "of" (1156): the 330 (0.285), a 63, this 58.
- After "piece of" (51): wood 7 (0.14), potassium 6, paper 5, cane 4,
  charcoal 3; "the" does not follow.
- "you see how it burns in the air" (the room's sentence), each word given
  the one before: see 112 ÷ 665 = 0.168; how 32 ÷ 263 = 0.122; it 13 ÷ 86 =
  0.151; burns 24 ÷ 930 = 0.026; in 9 ÷ 51 = 0.176; the 205 ÷ 645 = 0.318; air
  137 ÷ 2271 = 0.060. The most frequent follower is the text's word at 5 of
  the 7 places (not after "see": the 33, what 33, how 32; not after "it":
  is 190). Product of the seven shares: 2.7 × 10⁻⁷.
- Always the most frequent follower, from "the": "the air and the air and
  the air …". Drawn by the shares with the demo kit's generator
  (`mulberry32(3)`, the same in the script and in the browser): "the acid
  and by the bladder will do not merely let us and". The script prints its
  line; the demo draws the same one.
- **Counts made on one part, tried on another.** Counts from Lectures I–V
  (27 213 words, 2212 different, 13 097 different pairs), tried on
  Lecture VI (6023 words, 6022 pairs): 3610 pairs occur in I–V, with a
  mean loss of 3.20; 2412 pairs (40%) never occur there: p = 0, and
  −ln 0 has no finite value. The same counts on Lectures I–V themselves:
  3.09. Equal shares for the 2212 words: ln 2212 = 7.70. (Counts of the
  whole text on the whole text: 3.16, not on a slide.)
- "a piece of ___", four candidates (the, wood, potassium, paper), counts
  at that distance and shares among the four: "of", one back: 330, 9, 7, 6
  → 0.938, 0.026, 0.020, 0.017; "piece", two back: 1, 7, 6, 5 → 0.053,
  0.368, 0.316, 0.263; "a", three back: 41, 1, 4, 4 → 0.82, 0.02, 0.08,
  0.08. Scores 0, 3, 0 → e³ = 20.09, total 22.09 → weights 0.045, 0.909,
  0.045 → weighted mean 0.128, 0.337, 0.292, 0.244. For "wood": 0.045 ×
  0.02 + 0.909 × 0.368 + 0.045 × 0.026 = 0.337. Loss of "wood": −ln 0.026 =
  3.65 from "of" alone, −ln 0.337 = 1.09 with the weights.

**Functions (c)**

- e to a power: e⁻² = 0.135, e⁰ = 1, e² = 7.39; e^1.939 = 6.95; e^−1.939 =
  1 ÷ 6.95 = 0.144; 1 + 0.144 = 1.144; 1 ÷ 1.144 = 0.874. e^−0.5 = 0.607;
  1 ÷ 1.607 = 0.62.
- sigmoid at −2, 0, 2: 0.119, 0.500, 0.881 (0.12, 0.50, 0.88); at −1.5:
  0.18.
- ln p at 1, 0.5, 0.1, 0.01: 0, −0.693, −2.303, −4.605 (the design's table
  0, 0.69, 2.30, 4.61 is the same, rounded). ln 0.25 = −1.386 = −0.693 −
  0.693. −ln 0.9 = 0.105.
- **Softmax on "at ___" with scores = ln of the counts:** ln 45 = 3.807,
  ln 18 = 2.890, ln 6 = 1.792; e^score 45.0, 18.0, 6.0; total 69.0; shares
  0.652, 0.261, 0.087, the counted shares among the three (45, 18, 6 of
  69). T = 0.5 doubles each score, which squares e^score: 2025, 324, 36;
  total 2385; 0.849, 0.136, 0.015. T = 2 gives the square roots: 6.71,
  4.24, 2.45; total 13.40; 0.501, 0.317, 0.183. T = 3: 0.445, 0.328, 0.227.
  T = 0.1: 1.000, 0.000, 0.000.
- Check Yourself only: scores 2.0, 1.0, 0.1: e^score 7.389, 2.718, 1.105;
  total 11.213; shares 0.659, 0.242, 0.099; at T = 2: 0.502, 0.304, 0.194.
- Pairs: 8² = 64; 1000² = 1 000 000; 33 236² = 1 104 631 696 = 1.1 × 10⁹.

### 1.4 Opening, question, answer

- **Opening (slide 4).** Two bars on the 100 000 test rows: "always
  background" is right on 65 975 (66.0%); a classifier given the 30
  columns and `Weight` is right on 100 000. That classifier is the best
  single cut over the 31 columns, found on the training rows; the slide
  does not say so, the note does. If a recorded LLM run of section 4 used
  `Weight`, its classifier and number stand here instead, with tool and
  date.
- **Question, in the note as `**Ask:**`.** What did the second rule learn,
  and how can one tell?
- **Answer (slide 55).** The table of 1.3 "Test rows" as bars, every bar a
  rule built in this lecture; the rule at 100% is one cut, on `Weight`, a
  column no recorded collision has. How to tell: the baseline, each column
  left out in turn, the prompt asked five times.
- **Exit object.** A check log of three lines (the prediction, the check,
  its number), the form kept in `AI_USE.md` from Seminar 1 on and carried
  into the project.

### 1.5 Handover

- **Receives, each re-derived here.** A cut and its four counts (slide 8,
  the course's 2 × 2 layout: truth in the rows, the decision in the
  columns, as in P8 and P13); a loss and a downhill step (slide 25);
  counts by key turned into shares (slide 37); N × N pairs (slide 49).
  Four recall slides, the limit for P14. One recall line besides: P13's
  graphics card as many small multiply-adds (slide 51).
- **Hands on.** To the presentations: the check log of `AI_USE.md` and the
  questions after the talk.
- **Bridge slides.** "The Four Counts of the Cut at 30 **GeV**" (slide 8)
  at the entry; "From Two Classes to **Many**" (slide 34) at the joint. The
  design's table 3.3 still names the first draft's title for slide 8.
- **`**Say:**` in the note of slide 3.** "A selection kept some rows and
  lost others; today the rule that selects is found by the downhill step."
- **`**Say:**` in the note of slide 55.** "In your talk, each number comes
  with the check you made on it; that is the three lines of this log."
  Both lines name the notion and no week, and no note says "last week"
  or "next week" (design 3.1 item 4).
- **Lecture page, "Uses"** (lecture titles as links, the notion in
  brackets; no week numbers and no P-ids, so the lines survive a reorder
  and a Business School fold):
  [Algorithms and Data Structures](lecture_6.md) (a dict of counts and
  N²); [Describing Data and Probability](lecture_8.md) (the 2 × 2 table
  and the weighted mean); [Uncertainty of a Measurement](lecture_9.md)
  (the ± of a share); [Fitting by Gradient Descent](lecture_10.md) (the
  valley and the step); [A Signal on a Background, and How a
  Collaboration Checks It](lecture_11.md) (signal and background);
  [From a Laptop to the Grid](lecture_13.md) (a cut's kept share; a
  graphics card as many small multiply-adds).
- **Lecture page, "Used later in".** The presentations (the check log of
  `AI_USE.md`).
- **Business School blocks, from the same slides.** (a) Front + Parts 1–2
  stand alone. (b) Parts 3–4 need three things from the first half, and
  each is restated where it is used: e and ln (a recall line on slide 43,
  on the text's own counts: ln 45 = 3.807, e^3.807 = 45.0); the loss −ln p
  (a recall line on slide 50, on "wood": p = 0.026, loss 3.65); the prompt
  (printed again on slide 53). Slide 34's left column says "one collision:
  signal 0.874, background 0.126" without the row's number. With these the
  block runs without Parts 1–2 for a room that has met e and ln; a room
  that has not gets slides 19 and 22 first (4.5 min, no number of record
  328 on either except 1.939, which the lecturer replaces by 2). The first
  draft's plain claim that Parts 3–4 stand alone is withdrawn.

### 1.6 Decisions taken in this brief

1. **The two columns are the transverse mass and the tau momentum.** Both
   are defined on every row, and of 45 pairs tried (ten columns without a
   mark) they give one neuron the most rows right. The `-999.0` mark
   stays on the data card and in one caption (slide 28).
2. **"Training rows" and "test rows" on slides, never the letters.**
   `KaggleSet` uses `b` for the test rows and `Label` uses `b` for
   background; the letters appear only on the data card. Slide 4 uses the
   test rows before the term exists and calls them "rows not used to build
   either rule"; slide 27 names them.
3. **Weights are per GeV, three numbers the room can multiply:** set by
   hand (w₁ = −0.03, w₂ = 0.04, b = −0.9), trained (−0.0257, 0.0201,
   −0.316). The script trains on the columns ÷ 100 with η = 1 and converts
   back; slides and demos use the rounded numbers, and every count is the
   count of the rounded numbers. **No visible text writes "w = (…)":**
   every caption names w₁, w₂ and b one by one.
4. **The hand-set neuron is right on more rows (180 403) than the trained
   one (178 914), with a higher loss (0.567 against 0.553).** The note of
   slide 27 carries the full `**If asked:**` text (it is written out in
   section 2, not pointed to).
5. **Every accuracy on a slide comes from a rule built in the lecture:**
   66.0, 69.7, 71.7, 75.1, 95.1, 100.0%. Boosted trees are on no slide;
   they belong to the seminar page.
6. **The hidden layer leaves the main path.** The window in `DER_mass_MMC`
   (two cuts, three neurons) and the scene `xor-ridge` are For the Curious
   3 and 4. The main path keeps one sentence: "network: neurons whose
   outputs are the inputs of other neurons" at its first use (slide 32),
   and "hidden layer" in the caption of slide 51.
7. **Six `class: demo` slides, the design's limit:** 11, 16, 31, 38, 44,
   49. Slide 31 (`ThresholdCounts` with and without `Weight`) stays a demo
   and is not on the skip list: it shows the answer to the opening. No
   exception is asked for.
8. **Softmax is derived from the counts.** Scores equal to ln of the
   counts after "at" (3.807, 2.890, 1.792) give the counted shares back
   exactly; the temperature slides and the demo use the same three scores.
   The textbook scores 2.0, 1.0, 0.1 remain only in Check Yourself 5.
9. **The update is read off two nudges on one row of this file** (slide
   26): the slope of the loss in w₁ is −33.9, which is −(y − ŷ) x₁; the
   same for w₂. The chain rule (why) is For the Curious 1; the straight
   line's update is For the Curious 14, derived there on this file's row.
   No slide leans on a line fitted in another lecture.
10. **Softmax, sigmoid and loss are written as words.** No s for a score
    (s is the standard deviation), no z, no bold vectors, no Σ and no j on
    the main path (the sum over 30 columns is written out with "…").
11. **`Weight` is explained as what it is** before it is called a leak:
    added over a set of rows, it gives the number of recorded collisions
    the set stands for (*verify* the documentation's words; the record page
    says only "the event weight"). Leakage is defined as "an input that
    exists only because the label is known".
12. **The machine check is two slides** (design 6.1 row 10): the
    machine's answer beside the hand number where that number first
    exists (slide 29, beside the 75.1% of slide 28, minutes 57.5–60.5 of
    118, inside the window of 50 to 80), and `part="check"` where the
    checking numbers exist (slide 30, the leak in `Weight`, minutes
    60.5–63.5, 54.5 min before the end). Slide 31, the demo with and
    without `Weight`, follows them; slide 53 (five runs) belongs to Part 4,
    not to the machine check.
13. **One rule for the ± of a share, on every slide and on the seminar
    page: √n ÷ N × √(1 − share).** √n ÷ N alone is its value for a small
    share (small share: the last factor is 1) and its upper limit for any
    share. The course writes it so in every deck (cross-course fix 4,
    section 9): P9's For the Curious 4 reads ± = √n ÷ N × √(1 − share),
    without p (p is the probability of the true label from slide 23 on);
    P9 slide 17 and P13 slide 22 keep the small-share form on the slide
    and give the factor in an `**If asked:**`. Never √n ÷ N alone beside
    an observed spread.
14. **The 30-column neuron is fitted by the lecture's own update** on
    columns rescaled to mean 0 and spread 1, and the rescaling is on the
    slide (one caption line with row 100000's number in the note).
15. **Off the main path:** the hidden layer, XOR, Rosenblatt's rule, the
    likelihood, the chain rule, backpropagation, the ROC curve, the
    calibration figure, the straight line's update, cross-validation,
    k-means, word vectors by month, the class `Perceptron`.

## 2. Main path: 56 slides, about 118 min

Every slide: prose ≤ 25 words; `card card-primary` with a padding class;
one caption as `note-text`; U+2212; a note ending `(~N min)`. "L10", "L11",
"L16" are `10_Classification_and_the_Perceptron.md`,
`11_From_Neurons_to_Language_Models.md`, `16_Machine_Learning_and_AI.md`.
Every formula enters through `<FormulaSteps>`, **one new symbol or one new
operation per click, each with its number**, each read aloud in the note.

**Division, numbers and code (style guide sections 5 and "Mathematics",
checked by `check-style.mjs`).** A step of `FormulaSteps` that defines a
quantity is a stacked fraction (`\frac`), and the number steps of that
quantity keep the bar (efficiency, purity, a share, a slope, e to a
negative power, the sigmoid, score over T); running arithmetic in
captions, tables, quick checks and notes uses ÷; "/" stands on a slide
only inside code and file paths. The fraction bar is not laddered here:
it was laddered once in P1 and is used in every deck since. `FormulaSteps`
uses the course's subset (\div, \frac, \times, \approx, \leftarrow, |,
e^{}, %); this deck also needs `\ln` (slides 22, 23) and `\text{}` (slide
20), which are not in the stated subset (open question 5). No space
before %; four-digit numbers closed (9140, 2271), a thin space from five
digits up (49 488), except in a table column that mixes four- and
five-digit numbers, where every number gets it (slides 12 and 18).
A number goes through `FormulaSteps`, not through Python: no runner block
and no recall block in this deck. No library call on any slide; the one
exception is the single line of the LLM's code on the machine-check slide
29. A note names another slide by its title, never by its number (the
numbers below are for this brief only).

**Timing convention (the shared brief).** A demo slide 3 min plus 1 per
predicted press beyond three (the presses are the ones the `**Do:**`
names); a `FormulaSteps` slide 2 to 3; the room 5 (the convention's 5 to
8, stated); clips counted (none here). The minutes below follow it.

### Front (5.5 min)

**1. (cover)** · `layout: cover` · 0.5 min
- `title: "Machine Learning: from a Threshold to a Language Model"`.
- Source: NEW (form of 6.1).

**2. … an electronic computer that [the Navy] expects will be able to
walk, talk, see, write, reproduce itself and be **conscious of its
existence**.** · `layout: quote` · 0.5 min
- The New York Times, 8 July 1958, on the Navy's perceptron. The wording
  was found on 17 Dec 2026 in secondary sources only; *verify* it and the
  date against the newspaper's archive before the slide is written.
- Source: L10 slide 3, cut to its clause (23 words, 31 in the first
  draft; "[the Navy]" stands for the sentence's "it").
- Note: the machine was one weighted sum; the slide "The Score u: a
  Weighted Sum of Two Columns" builds it.

**3. The Data: ATLAS Higgs Challenge **2014**** · `<DataCard>` · 3 min
- The card of 1.2 A and the first row.
- Source: NEW.
- Note: simulated, so the label is known; `-999.0` means "cannot be
  computed for this collision", not a failed reading. The `**Say:**` of
  1.5. **If asked:** `DER_mass_MMC` has a mean of −48.8 GeV with the marks
  and 121.9 GeV without.

**4. The Accuracy of a Classifier and of "Always **Background**"** · default · 1.5 min
- Two bars with their counts, both on the same 100 000 rows: "always
  background" 65 975 (66.0%); "a classifier given the 30 columns and
  `Weight`" 100 000.
- Caption: "Accuracy: the share of rows a rule labels right. These 100 000
  rows were not used to build either rule."
- Source: NEW.
- Note: **Ask:** the question of 1.4. Hands: who trusts the second number?
  For the lecturer: the second bar is the best single cut over the 31
  columns.

### Part 1 · Classifying by a Cut (16.5 min)

**5. Classifying by a **Cut**** · `layout: section` · 0.5 min
- Line: "Each row gets one of two labels from its numbers."

**6. The Columns of One **Collision**** · `class: fill` · 2 min
- Diagram `viz_perceptron_collision.svg` (diagram variant): a lepton, a tau
  candidate, missing momentum, jets. Beside it row 100000: x₁ = 51.655 GeV,
  x₂ = 32.638 GeV, `Label` s.
- Caption: "Feature: a column given to the rule. Label: the column it has
  to produce. Classifier: the rule."
- Source: L10 "One Evening as Numbers", new content.
- Note: the physics sentence of 1.2. **Say:** two of the 30 columns carry
  the lecture; both have a value on every row.

**7. The Baseline: Always **Background**** · default · 2 min
- `FormulaSteps`: `\text{accuracy} = \frac{164\,333}{250\,000}`;
  `= 0.657`. Second card, running arithmetic: always signal,
  85 667 ÷ 250 000 = 0.343.
- Caption: "Baseline: the accuracy of a rule that ignores the features.
  Here on the 250 000 rows the rules are built on."
- Source: L10 "The Baseline: Never Frost".
- Note: on the 100 000 other rows the same rule gives 0.660, the first bar
  of the slide before. **Ask:** a model is right on 70% of the rows.
  Good?

**8. The Four Counts of the Cut at 30 **GeV**** · `class: fill` · 3 min (recall slide)
- Left: `viz_perceptron_cut_328.svg`, the two histograms of x₁ in 10 GeV
  bins (1.3) with the cut at 30 GeV. Right: the 2 × 2 table from the
  shared table component that `TriggerCut` (P13) and `ThresholdCounts`
  also use: rows signal (49 488 | 36 179 | 85 667), background (39 419 |
  124 914 | 164 333), all (88 907 | 161 093 | 250 000); columns kept,
  removed, all. Truth in the rows, the decision in the columns, as in P8
  and P13.
- Caption: "Signal if the transverse mass is below 30 GeV: 174 402 rows
  right, 69.8%."
- Source: L10 "A Threshold on the Temperature"; table layout of the course.
- Note: **Do:** name the four cells: signal kept, signal lost, false
  alarms, background rejected. **Say:** four points above the baseline.

**9. Efficiency, False-Alarm Rate, **Purity**** · default · 3 min
- Three `FormulaSteps`, one per click group, each a stacked fraction
  and then its numbers:
  `\text{efficiency} = \frac{\text{signal kept}}{\text{all signal}}`;
  `= \frac{49\,488}{85\,667} = 0.578`;
  `\text{false-alarm rate} = \frac{\text{false alarms}}{\text{all background}}`;
  `= \frac{39\,419}{164\,333} = 0.240`;
  `\text{purity} = \frac{\text{signal kept}}{\text{all rows kept}}`;
  `= \frac{49\,488}{88\,907} = 0.557`.
- Caption (recall line): "The ± of a share: √n ÷ N × √(1 − share) = 0.0026
  × 0.650. Efficiency: 0.5777 ± 0.0017."
- Source: L16 "The Confusion Matrix", in the course's vocabulary.
- Note: "efficiency, also called sensitivity or recall", once. The table is
  also called a confusion matrix. **Say:** efficiency and false-alarm rate
  are read along a row, purity down a column. **Say:** √n ÷ N is the ± of
  a small share (small share: the last factor is 1); n cannot exceed N,
  so a large share scatters less, by √(1 − share). At a share of 0.02 the
  factor is 0.99. **If asked:** 50 random
  blocks of 5000 rows scatter by 0.0115; the expression gives 0.0119,
  √n ÷ N alone 0.0184 (For the Curious).

**10. The Cut Moved to 60 **GeV**** · `<QuickCheck>` · 1 min
- Task: "The cut moves from 30 to 60 GeV. Say which of the three shares
  rise." Answer on a click: efficiency 0.857, false-alarm rate 0.491,
  purity 0.476; 62.8% right, below the baseline.

**11. The Four Counts at Every **Cut**** · `class: demo` · 3 min
- `<ThresholdCounts set="mt" :cut="30">` (3.3).
- Caption: "Most rows right at 28.4 GeV: 174 556, 69.8%."
- Source: NEW.
- Note: **Do:** 20 GeV: 0.430, 0.168, 0.571, 69.4%; 40 GeV: 0.695, 0.314,
  0.536, 68.9%; 60 GeV: 0.857, 0.491, 0.476, 62.8%. **Say:** no cut
  empties both wrong cells: the two histograms overlap.

**12. The Cheapest Cut for Two Costs of a **Miss**** · default · 2 min
- Table: cut 20, 30, 40, 60, 70 GeV; signal lost; false alarms; cost when
  both cost 1 (76 460, 75 598, 77 739, 92 983, 108 290); cost when a miss
  costs 5 (271 856, 220 314, 182 283, 141 871, 139 766). The lowest of
  each column marked: 30 GeV and 70 GeV. The column "signal lost" mixes
  four- and five-digit numbers (48 849 … 7 869), so every number in it
  keeps the thin space.
- Caption: "Cost = signal lost × cost of a miss + false alarms × cost of a
  false alarm. In steps of 0.1 GeV: 28.4 and 66.7 GeV."
- Source: L10 "Missed Frosts and False Alarms"; L16 "The Threshold Is a
  Choice".
- Note: **Do:** on the demo "The Four Counts at Every Cut", both costs 1:
  the mark of the cheapest cut stands at 28.4 GeV, cost 75 444; cost of a
  miss 5: it moves to 66.7 GeV, cost 139 295 (signal lost 9161, false
  alarms 93 490). **Ask:** which cost is higher for a trigger, which for a
  claimed discovery?

### Part 2 · One Neuron (46 min)

**13. One **Neuron**** · `layout: section` · 0.5 min
- Line: "A weighted sum of two columns, compared with zero."

**14. The Score u: a Weighted Sum of Two **Columns**** · `class: fill` · 3 min
- Left: `viz_perceptron_points_328.svg`, 2000 training rows as points
  (x₁ across, x₂ up, two colours) with the cut at 30 GeV; row 100007
  ringed.
- Right, one click each, every symbol with its number for row 100007:
  1. the words: "score = weight × transverse mass + weight × tau momentum
     + constant";
  2. `x_1 = 10.418` (GeV, the transverse mass of this row);
  3. `w_1 x_1 = −0.03 × 10.418 = −0.313`;
  4. `+ w_2 x_2 = 0.04 × 78.800 = +3.152`;
  5. `+ b = −0.9`;
  6. `u = −0.313 + 3.152 − 0.9 = 1.939`.
- Caption: "Signal if u > 0. Here w₁ = −0.03, w₂ = 0.04, b = −0.9. The
  subscript counts columns, not rows."
- Source: L10 "Weighted Sum, Bias, Step" and "8 December 2025 Through the
  Neuron".
- Note: read aloud: "x one", "w one"; w a weight (per GeV), b the bias, u
  the score (no unit). **Say:** the weighted mean without the division; b
  is the constant term of a line. A unit that does this is called a
  neuron. The explainer for a scatter in two colours is this slide's left
  half.

**15. Where the Score Is Zero: a **Line**** · default · 2 min
- `FormulaSteps`: `−0.03 x_1 + 0.04 x_2 − 0.9 = 0`; `x_2 = 0.75 x_1 +
  22.5`; x₁ = 0: 22.5 GeV; x₁ = 100: 97.5 GeV. Second card: "w₂ = 0,
  b = 0.9: the line stands upright at 30 GeV, the cut of the four counts."
- Source: L10 "Where the Output Changes".
- Note: w₁ and w₂ turn the line, b shifts it.

**16. The Boundary for Any w₁, w₂ and **b**** · `class: demo` · 3 min (3 presses)
- `<PerceptronPlayground>` on the training rows (3.2).
- Caption: "Upright at 30 GeV: 174 402 right. With w₁ = −0.03, w₂ = 0.04,
  b = −0.9: 180 403."
- Source: L10 "The Decision Boundary Is a Line".
- Note: **Do:** it opens on the cut at 30 GeV, 69.8%; w₂ to 0.04, b to
  −0.9: 72.2%; tap row 100007: u = 1.939. (The "always background" preset,
  164 333, 65.7%, stays in the component for an `**If asked:**`; the
  baseline slide already showed it.) **Ask:** can any line put the two colours on two
  sides?

**17. The Line with w₁, w₂ and b **Doubled**** · `<QuickCheck>` · 1 min
- Task: "w₁ = −0.06, w₂ = 0.08, b = −1.8. State where the line lies and
  what u is for row 100007." Answer: the same line; u = 3.879 (2 × 1.93946).

**18. The Share of Signal per 10 **GeV**** · `class: fill` · 2.5 min
- Table (rows, signal, share) for nine bins from 0 to 90 GeV (1.3) beside
  `viz_perceptron_share_328.svg`: the shares with their ± (the rule of
  slide 9) and a step at 30 GeV. The column "signal" mixes four- and
  five-digit numbers (20 747 … 1 754), so every number in it keeps the
  thin space.
- Caption: "30 to 40 GeV: 10 043 of 22 227 rows are signal, 0.45. The cut
  at 30 GeV calls this bin background: share 0."
- Source: L10 "Frost by Counting, per Degree" (slide 32).
- Note: recall line in words: P(signal | 30 to 40 GeV), by counting.
  **Say:** the neuron should give a number between 0 and 1 that follows
  these shares; the next slides build it.

**19. The Number e Raised to a **Power**** · `class: fill` · 2 min
- Left: `viz_perceptron_exp.svg` (new): the curve of e to the power u from
  −2 to 2, three points marked. Right, on clicks: the table e⁻² = 0.135,
  e⁰ = 1, e² = 7.39; then `e^{1.939} = 6.95`; `e^{−1.939} = \frac{1}{e^{1.939}}`;
  `= \frac{1}{6.95} = 0.144`.
- Caption: "e = 2.718… A negative power: 1 divided by the positive power."
- Source: NEW.
- Note: recall line for e. **Say:** e² is 2.718 × 2.718 = 7.39; the power
  need not be whole. The result is never 0 and never negative.

**20. From a Step to the **Sigmoid**** · `class: fill` · 3 min
- `FormulaSteps`, the number first, the name last: `e^{−1.939} = 0.144`;
  `1 + 0.144 = 1.144`; `\frac{1}{1.144} = 0.874`; then `\text{sigmoid}(u) =
  \frac{1}{1 + e^{−u}}`. Table (running arithmetic, ÷) from the three
  numbers of the slide before:
  u = −2: 1 ÷ (1 + 7.39) = 0.12; u = 0: 1 ÷ (1 + 1) = 0.50; u = 2: 1 ÷ (1 +
  0.135) = 0.88. Figure `viz_perceptron_sigmoid.svg` (restyled) with the
  step.
- Caption: "ŷ = sigmoid(u): the neuron's probability that the row is
  signal."
- Source: L10 "The Sigmoid".
- Note: ŷ read "y hat": computed by the model. y is the label, 1 for signal,
  0 for background. sigma stays the width of a Gaussian, so the function is
  written as a word. **Say:** 1 + e^−u is never below 1, so ŷ stays
  between 0 and 1.

**21. The Score and ŷ of One **Row**** · `<QuickCheck>` · 1 min
- Task: "x₁ = 20 GeV, x₂ = 50 GeV, with w₁ = −0.03, w₂ = 0.04, b = −0.9.
  Compute u and ŷ; state the label." Answer on a click: u = −0.6 + 2.0 −
  0.9 = 0.5; e^−0.5 = 0.607; ŷ = 1 ÷ 1.607 = 0.62; signal.

**22. ln p: the Power of e That Gives **p**** · `class: fill` · 3 min
- Left: the curve of slide 19 again, read from the height to the power
  (`viz_perceptron_ln.svg`, new: arrows from p = 0.5 and p = 0.1 on the
  vertical axis to −0.693 and −2.303 on the horizontal one).
- `FormulaSteps`, one line per click: `e^{0} = 1`, so `\ln 1 = 0`;
  `e^{−0.693} = 0.5`, so `\ln 0.5 = −0.693`; `\ln 0.1 = −2.303`;
  `\ln 0.01 = −4.605`. Then one product: `0.5 × 0.5 = 0.25`; `\ln 0.25 =
  −1.386 = −0.693 − 0.693`.
- Caption: "The ln of a product is the sum of the ln's. Each factor of 10
  lost in p adds −2.30."
- Source: L10 "The Natural Logarithm, ln".
- Note: ln read "natural log". **Say:** ln of a number between 0 and 1 is
  negative; −ln p turns it into a positive number that grows as p falls.

**23. The Loss of One Row: −ln **p**** · `class: fill` · 3 min
- Table of three rows through the hand-set neuron: ŷ; p = the probability
  given to the true label (ŷ for signal, 1 − ŷ for background); −ln p:
  100007: 0.874, 0.874, 0.134; 100001: 0.217, 0.783, 0.245; 100000: 0.242,
  0.242, 1.421.
- `FormulaSteps` under the table: all three labels right together: `0.874
  × 0.783 × 0.242`; `= 0.166`; `−\ln 0.166 = 1.80`; `= 0.134 + 0.245 +
  1.421`.
- Figure `viz_perceptron_cross_entropy.svg` (restyled) with the three rows
  marked.
- Caption: "Loss of a row: −ln p. The losses of rows add; the mean over
  the 250 000 rows is 0.567."
- Source: L10 "What the Loss Charges"; the product from L10 "The
  Probability of What Happened", on three rows.
- Note: recall line in words: the probability that all three happen is the
  product. **Say:** the best weights make this product largest; ln turns
  it into a sum, and the minus makes "largest" into "smallest", which the
  downhill step can find. Row 100000 is the one the neuron gets wrong: it
  carries 1.421 of the 1.80.

**24. The Loss of a Signal Row with ŷ = **0.1**** · `<QuickCheck>` · 1 min
- Task: "A signal row gets ŷ = 0.1. State its loss. Then the loss of a
  background row with the same ŷ." Answer on a click: −ln 0.1 = 2.30;
  p = 0.9, −ln 0.9 = 0.11.

**25. The Loss Has a Slope at Every **b**** · `class: fill` · 2.5 min (recall slide)
- `viz_perceptron_step_loss_328.svg`, two panels over b with w₁ = −0.03,
  w₂ = 0 on the first eight rows: wrong rows counted (3 at b = 0.9; flat
  between jumps); the mean loss (a valley, lowest at b = 0.805). **Under
  the panels a strip of the eight rows**: x₁ and label, in the two colours
  (10.4 s, 13.6 b, 16.9 b, 28.9 s, 51.7 s, 68.8 b, 81.4 b, 162.2 b), each
  jump of the upper panel lined up with its row (b = 0.03 × x₁).
- Caption: "Downhill: a number moves against the slope of the loss, by η
  times the slope."
- Source: L10 "Counting Errors Gives No Slope".
- Note: the walk downhill, on this deck's loss. η, "eta": the step size;
  ←: becomes. **Say:** the count changes only when the line crosses a row;
  between two rows it gives no direction.

**26. The Update: the Miss Times the **Input**** · default · 3 min
- Row 100000 from the cut at 30 GeV (w₁ = −0.03, w₂ = 0, b = 0.9): ŷ =
  0.343, loss 1.070. Three click groups:
  1. the slope by a nudge: "w₁ raised by 0.0001: loss 1.06983 → 1.06644";
     `\text{slope} = \frac{−0.00339}{0.0001} = −33.9`;
  2. the same number from the row: `(y − ŷ) x_1 = (1 − 0.343) × 51.655 =
     33.9`; then for w₂: nudge −21.4, `(y − ŷ) x_2 = 0.657 × 32.638 =
     21.4`;
  3. the step against the slope, η = 0.0001: `w_1 ← w_1 + η (y − ŷ) x_1`;
     `= −0.03 + 0.0001 × 0.657 × 51.655 = −0.0266`; `w_2 ← 0 + 0.0001 ×
     0.657 × 32.638 = 0.0021`.
- Caption: "After the step ŷ rises from 0.343 to 0.400; the loss falls
  from 1.070 to 0.916."
- Source: L10 "One Step Downhill"; the nudge from L10 slide 80.
- Note: y − ŷ is the miss, data minus model. b moves by η (y − ŷ):
  0.9001. **Say:** two nudges, two columns: the slope of the loss in a
  weight is minus the miss times that weight's input. Why this holds is
  three rates multiplied (For the Curious). **If asked:** a straight line
  fitted by least squares has the same update; it is derived on this row
  in For the Curious. `\leftarrow` is in the course's `FormulaSteps`
  subset.

**27. The Mean Loss, Pass by **Pass**** · `class: fill` · 3 min
- Left: `viz_perceptron_training_328.svg`, the mean loss against the pass
  on a **linear** axis from 0 to 100: 0.693, 0.656 (1), 0.638 (2), 0.607
  (10), 0.556 (100); a dashed line at 0.553, the value after 1000 passes.
- Right, a table: trained w₁ = −0.0257, w₂ = 0.0201, b = −0.316; training
  rows right 178 914 of 250 000; test rows right 71 727 of 100 000; a
  check row: "u from 0 to 1: 54 806 rows, 0.617 signal; sigmoid(0.5) =
  0.622".
- Caption: "One pass: the mean step over the 250 000 training rows. Test
  rows: never used for a step."
- Source: L10 "Five Passes over the Training Evenings", "Train on
  2016–2022, Test on 2023–2025".
- Note: terms: training set, test set. **Say:** the start, 0.693, is
  −ln 0.5: with all three numbers 0 every row gets ŷ = 0.5. **If asked:**
  the numbers set by hand (w₁ = −0.03, w₂ = 0.04, b = −0.9) are right on
  more training rows, 180 403 against 178 914, with a higher mean loss,
  0.567 against 0.553: the loss asks for probabilities that match the
  counted shares, not for the most rows right at u = 0. **If asked:** the
  script trains on the two columns divided by 100 with η = 1 and converts
  back to per GeV; in GeV with η = 0.0001 the same walk goes from 0.5759 to
  0.5701 in 20 000 passes.

**28. One Neuron on All 30 **Columns**** · `class: fill` · 2 min
- `FormulaSteps`: `u = w_1 x_1 + w_2 x_2 + b`; `u = w_1 x_1 + w_2 x_2 +
  … + w_{30} x_{30} + b`. No Σ.
- Picture: `viz_perceptron_products_328.svg` (new), row 100000's 30
  products as one bar per column, four named (+1.599, +0.911, −0.490,
  −0.440), their sum 0.492, then b = −0.911, u = −0.419, ŷ = 0.397.
- Table of the test rows: always background 65 975; one cut 69 732; two
  columns 71 727; 30 columns 75 058.
- Caption: "Each column rescaled to mean 0 and spread 1 before the step.
  Eleven columns hold −999.0; the sum takes it as a number."
- Source: NEW.
- Note: 31 numbers, one update for each; the same step, η = 0.5, 3000
  passes. Rescaled: x₁ of row 100000 is (51.655 − 49.240) ÷ 35.345 = 0.068.
  **If asked:** why rescale: a column in GeV runs to 1000, an angle to 3;
  the update multiplies by the input, so one step size cannot suit both.

**29. A Classifier from One **Prompt**** · `<MachineCheck>` · 3 min
- The two-row table of section 4: by hand 75.1% and the baseline 66.0%;
  the machine's accuracy, tool, date, whether code ran (*to record*). The
  one line of its code that chooses the input columns (Python on a slide
  only here, on the machine-check slide). The first of the machine
  check's two slides: the machine's answer beside the hand number, on the
  slide after the one where 75.1% first exists.
- Caption: the check in one line: "The baseline; the accuracy without each
  column in turn; the prompt asked five times."
- Source: NEW.

**30. What the Column `Weight` **Holds**** · `class: fill`, `<MachineCheck part="check">` · 3 min
- The second slide of the machine check: the checking numbers exist
  here (the baseline 66.0% beside the machine's number, and one cut on
  `Weight` that labels every row right).
- `viz_perceptron_weight_328.svg`: `Weight` on a logarithmic axis, two
  colours; nothing between 0.0057 and 0.0195. Table: signal rows 279 560,
  sum 692; background rows 538 678, sum 410 999.8; `Weight` < 0.01: every
  signal row, no background row.
- Caption: "`Weight`, added over rows: the number of recorded collisions
  they stand for. Logarithmic axis: each mark is ten times the one
  before." (*verify* the first sentence in the documentation.)
- Source: L16 "Data Leakage" and "A Leak in the LHCb File", on this file.
- Note: term: leakage, an input that exists only because the label is
  known. A recorded collision has no `Weight`. **Say:** one cut, `Weight`
  below 0.01, labels all 818 238 rows right. This is the first
  logarithmic axis of the deck; its line is in the caption.

**31. The Scores with and without `Weight`** · `class: demo` · 3 min (3 presses)
- `<ThresholdCounts set="neuron30" alt="neuron30_weight" :cut="0.5">`.
- Caption: "30 columns: 75 058 of 100 000 right. With `Weight`: 95 091;
  its weight is −11.1, the next largest 0.76."
- Source: NEW.
- Note: **Do:** tick "add `Weight`": the two histograms part; signal lost
  646, false alarms 4263. Untick; cut to 0.3: efficiency 0.828,
  false-alarm rate 0.342. **Say:** more passes raise 95 091 further
  (94 150 after 1000 passes); the test rows hold `Weight` too, so they
  cannot show the leak.

**32. Classifiers in the ATLAS Challenge and in FPGA **Triggers**** · default, corner tag "CERN" · 1.5 min
- Two cards. The challenge: this file; May to September 2014; 1785 teams
  (CERN Open Data's page on the challenge writes "almost 1,785 teams";
  *verify* the count against the CERN Bulletin). `hls4ml`: "a Python
  package for machine learning inference in FPGAs" (its page, version
  1.3.1, read 17 Dec 2026): a trained network, neurons whose outputs are
  the inputs of other neurons, turned into a circuit.
- Caption: `opendata.cern.ch/record/328` · `fastmachinelearning.org/hls4ml`.
- Source: NEW.
- Note: a trigger has to label each collision before the next ones arrive.
  FPGA: a chip whose circuit is loaded from a file. The page quotes no
  latency; none goes on the slide unless it is read in the hls4ml paper
  (*verify*).

### Part 3 · Next-Word Counts (19.5 min)

**33. Next-Word **Counts**** · `layout: section` · 0.5 min
- Line: "A classifier with one class for every word."

**34. From Two Classes to **Many**** · default · 1.5 min
- Two columns. Two classes, one probability: one collision, signal 0.874,
  background 0.126. Many classes, one share per word: after "at" (118
  times): the 45, once 18, home 6, other words 49.
- Caption: "Language model: text in, a share for each possible next word
  out."
- Source: L16 "From Two Classes to Many", without the formula.
- Note: 0.874 is the ŷ of row 100007.

**35. The Data: Faraday's Lectures on a **Candle**** · `<DataCard>` · 2 min
- The card of 1.2 B; the sentence "Now, that water was produced by the
  candle."
- Source: NEW.
- Note: the rule that makes the words is on the lecture page. A text has
  no mark for "unknown": an unseen pair has the count 0. The room's
  sentence of the slide "The Room as a Next-Word Model" must not be read
  out here.

**36. Words Become **Ids**** · default · 1 min
- Code-type block: lecture 0, i 1, a 2, candle 3, the 4, flame 5, …, duty
  2449. Below: "now that water was produced by the candle" over 159 60 309
  274 228 19 4 3.
- Caption: "An id tells words apart; 309 − 4 says nothing. Token: a word or
  a piece of one."
- Source: L11 "Words Become Ids".

**37. Which Word Follows **Which**** · default · 3 min (recall slide)
- Table, three words with their followers: carbonic (64): acid 63, oxide
  1; lime (43): water 31, and 3, which 2; the (2271): air 137, candle 115,
  water 94, … 524 different. `FormulaSteps`, a stacked fraction:
  `\text{share of acid after carbonic} = \frac{\text{count of carbonic acid}}{\text{count of carbonic}}`;
  `= \frac{63}{64}`; `= 0.98`.
- Caption: "Next-word counts: a tally with the word before as the key.
  15 303 different pairs."
- Source: L11 "Count Which Word Follows Which", "Next-Word Probabilities
  from Counts".
- Note: P(acid | carbonic), by counting. **Say:** J. R. Firth, 1957, in "A
  Synopsis of Linguistic Theory": "You shall know a word by the company it
  keeps" (found on 17 Dec 2026 through Quote Investigator; *verify* the
  wording there).

**38. The Words That Follow a Chosen **Word**** · `class: demo` · 3 min (3 presses)
- `<NextWordCounts>` (3.4) on the opening paragraph of Lecture I.
- Caption: "Generating: draw a word from the row of the last word, append
  it, repeat."
- Source: NEW; L11 "Generating Text", "What the Model Wrote".
- Note: **Do:** click "the": air 137, candle 115, water 94; press
  "generate" on "most frequent": "the air and the air and the air …";
  switch to "drawn" (the switch draws the line again from the same word):
  the script's line (1.3). **If asked:** "you": see 112, will 94, have
  42; "at": the 45, once 18, home 6 (the counts after "at" are on the
  slide "From Two Classes to Many").
  **Say:** in the drawn line every pair of neighbouring words occurs in
  the text; the line as a whole is not a sentence of the text.

**39. The Room as a Next-Word **Model**** · `class: room` · 5 min
- Three-step diagram: the lecturer shows the words so far; one row of
  seats says the next word; the text's word and the counted model's word
  appear. The sentence is revealed word by word and is on no earlier
  slide.
- Caption: "The counted model names the text's word at 5 of 7 places."
- Source: NEW.
- Note: section 3.1. **Ask** after "in the ___": which words did the room
  use that the counted model cannot see?

**40. One Word of Context Is Not **Enough**** · default · 2.5 min
- Left: "a piece of ___": after "of": the 330 of 1156; after "piece of"
  (51): wood 7, potassium 6, paper 5, the 0. Right, table: context of 1, 2,
  3 words → 2450, 6.0 × 10⁶, 1.5 × 10¹⁰ rows; seen in the text: 2450,
  15 303, 27 102.
- Caption: "Rows needed for three words of context: 1.5 × 10¹⁰. The text
  has 33 236 words."
- Source: L11 "One Word of Context Is Not Enough".
- Note: **Say:** a table cannot be filled; the next part computes the
  shares from weights instead of looking them up.

**41. The Word after "piece **of**"** · `<QuickCheck>` · 1 min
- Task: "A model with two words of context has just written 'piece of'.
  Name its most frequent next word and the share." Answer on a click:
  wood, 7 of 51, 0.14; "the", first after "of" alone with 330 of 1156,
  has 0 of 51.

### Part 4 · A Language Model (27.5 min)

**42. A Language **Model**** · `layout: section` · 0.5 min
- Line: "The same next-word shares, computed by a network."

**43. Softmax: Scores into **Shares**** · default · 3 min
- Words first: "e to the power of each score, divided by the total."
- A table built on clicks for the, once, home after "at": the counts 45,
  18, 6; the scores, ln of each count: 3.807, 2.890, 1.792; e^score: 45.0,
  18.0, 6.0; the total 69.0; the shares 0.652, 0.261, 0.087.
- Recall line (`note-text`): "e = 2.718…; ln 45 = 3.807: the power of e
  that gives 45."
- Caption: "Scores equal to ln of the counts give the counted shares back.
  A network computes such scores."
- Source: L11 "Softmax"; the scores from this text's counts.
- Note: e to any power is positive; the division makes the shares add to
  1. **Say:** softmax and ln undo each other here; a network does not
  count, it computes three scores as weighted sums of what came before,
  and softmax turns them into shares.

**44. The Shares at Five **Temperatures**** · `class: demo` · 4 min (4 presses)
- `<SoftmaxTemperature prompt="at" :words="['the','once','home']"
  :scores="[3.807, 2.890, 1.792]" :t="1" />`.
- Caption: "Each chip divides every score by one number before softmax."
- Note: **Do:** it opens on 0.652, 0.261, 0.087; chip 0.5: the 0.849;
  "draw" (one press draws twenty words); chip 2: 0.501, home 0.183;
  "draw" again. **If asked:** chip 3: 0.445, 0.328, 0.227.

**45. The Scores Divided by a Temperature **T**** · default · 2 min
- `FormulaSteps`: `\frac{\text{score}}{T}`; `\frac{3.807}{0.5} = 3.807 +
  3.807`; `e^{3.807 +
  3.807} = 45 × 45 = 2025` (a sum of powers is a product, as on the slide
  of ln). Table, three rows of e^(score ÷ T) and shares: T = 0.5: 2025,
  324, 36 → 0.849, 0.136, 0.015; T = 1: 45, 18, 6 → 0.652, 0.261, 0.087;
  T = 2: 6.71, 4.24, 2.45 → 0.501, 0.317, 0.183.
- Caption: "T: the temperature. T = 0.5 squares 45, 18 and 6; T = 2 takes
  their square roots."
- Source: L11 "Softmax with a Temperature".

**46. A Temperature Close to **Zero**** · `<QuickCheck>` · 1 min
- Task: "T = 0.1. State what the model writes after 'at', every time."
  Answer on a click: "the", share 1.000 to three decimals: the scores
  become 38.07, 28.90, 17.92.

**47. What Each Earlier Word Says about the Next **Word**** · default · 1.5 min
- "a piece of ___" and a table: rows a, piece, of; columns the, wood,
  potassium, paper: 0.82, 0.02, 0.08, 0.08; 0.05, 0.37, 0.32, 0.26; 0.94,
  0.03, 0.02, 0.02.
- Caption: "Each row: counts at that distance in the text, as shares of the
  four."
- Source: L11 "Which Earlier Word Decides".

**48. Attention: a Weighted Mean of the **Rows**** · default · 3 min
- Three click groups:
  1. the score of a pair, drawn as two arrows and their products
     (`viz_language_pair_score.svg`, new): "of" asks with (3, 0); "piece"
     holds (1, 0): `3 × 1 + 0 × 0 = 3`; "a" holds (0, 1): `3 × 0 + 0 × 1 =
     0`; "of" itself (0, 1): 0;
  2. softmax of the scores 0, 3, 0: e^score 1, 20.09, 1; total 22.09;
     weights 0.045, 0.909, 0.045;
  3. the weighted mean of the three rows, for "wood": `0.045 × 0.02 +
     0.909 × 0.368 + 0.045 × 0.026`; `= 0.337`. The row of results: the
     0.13, wood 0.34, potassium 0.29, paper 0.24.
- Caption: "Attention: scores by multiply-and-add, weights by softmax, then
  a weighted mean. 'the' falls from 0.94 to 0.13."
- Source: L11 "Where the Scores Come From", "Attention: a Weighted
  Average", without bold letters.
- Note: the multiply-and-add is the neuron's score: weight × input, added.
  The weights add to 1, so the sum is already the mean. **Say:** the
  number lists are set by hand here; in a model they are trained by the
  downhill step.

**49. The Scores of N Words: N × **N**** · `class: demo` · 3 min (3 presses; recall slide)
- `<AttentionLines>` (3.5).
- Caption: "8 words: 64 scores. 1000 words: 1 000 000. If the whole text
  were one context: 33 236² = 1.1 × 10⁹."
- Source: NEW; L11 "Attention in a Large Model".
- Note: **Do:** click "piece", then "of"; move N to 1000. **Say:** a model
  does this in every layer, within its context, a fixed number of tokens;
  the arrangement is called a transformer (Vaswani et al., 2017,
  *verify*).

**50. Pretraining: the Loss −ln p at Every **Word**** · default · 2.5 min
- Recall line (`note-text`): "Loss of a word: −ln p, for the word the text
  holds."
- Table 1: "wood" after "a piece of": from "of" alone p = 0.026, loss
  3.65; with the attention weights p = 0.337, loss 1.09.
- Table 2, counts from Lectures I–V tried on Lecture VI (6022 pairs):
  3610 pairs seen before, mean loss 3.20; 2412 pairs (40%) never seen:
  p = 0, no finite loss. On Lectures I–V themselves: 3.09. Equal shares
  for 2212 words: 7.70.
- Caption: "Pretraining: downhill on the mean of −ln p over a very large
  text."
- Source: L11 "Pretraining"; the split NEW.
- Note: **Say:** the counts are tried on a lecture they were not made
  from, as the neuron was tried on test rows. A counted table gives p = 0
  to four pairs in ten; softmax never gives 0, so a network has a finite
  loss on every word.

**51. The Number of **Parameters**** · `class: fill` · 1.5 min
- `viz_language_sizes.svg` regenerated, a logarithmic axis: 3 (one neuron,
  two columns), 31 (one neuron, 30 columns), 15 303 (the counted pairs),
  1.5 × 10⁹ (GPT-2, 2019), 1.75 × 10¹¹ (GPT-3, 2020) (*verify both in the
  papers*).
- Caption: "Parameter: a trained number. Hidden layer: neurons whose
  outputs feed another neuron."
- Recall line (`note-text`), receiving P13's hand-on: "Each parameter:
  one multiply-add per token, side by side on a graphics card." Caption
  and line together: 25 words, the limit; the line is the fix's sentence
  ("each parameter is one multiply-add per token: the work a graphics
  card does side by side") cut by three words to fit, and the full
  sentence is the `**Say:**`.
- Source: L11 "The Number of Parameters".
- Note: the large models stack many hidden layers. A hidden layer of two
  neurons on this deck's file is in For the Curious. **Say:** each
  parameter is one multiply-add per token: the work a graphics card does
  side by side.

**52. Instruction **Tuning**** · default · 1.5 min
- Diagram of two steps: after pretraining the model continues text; then
  more training on instructions with good answers. Code-type block: a chat
  as one text, the reply drawn token by token.
- Source: L11 "Instruction Tuning".

**53. The Accuracy Reported by Five Runs of the **Prompt**** · default · 2 min
- The prompt in code type above the table: "Train a classifier for signal
  against background and report the accuracy." Table of its five recorded
  runs: the accuracy reported, the columns used, whether a baseline was
  given (*to record*).
- Caption: "The ± of a share near 0.75 of 100 000 rows: 0.0014. A wider
  spread comes from the tool, not from the rows." (The share and its ± are
  recomputed from the recorded runs.)
- Source: NEW.
- Note: the reply is drawn word by word, as on the slide "The Shares at
  Five Temperatures", over a whole reply. ± = √n ÷ N × √(1 − share) =
  0.0027 × 0.50.

**54. What an LLM Is Not: the Check for Each **Case**** · default · 2 min
- One table, four rows, three keyword cells each, no sentence:

| Not | Example | Check |
|--|--|--|
| a database | a reference with a DOI | open it |
| a calculator | 33 236² = 1 104 631 696; its reply *to record* | compute it |
| a reader of your file | "the file has 818 238 rows" | count the rows |
| the same twice | five runs, five accuracies | ask five times |

- Source: L11 "What an LLM Is Not" and "What to Check, and How", merged.
- Note: the sentences behind each row are in the lecture page's "Lecture
  notes": a fact is a likely continuation; digits are tokens; it sees only
  what is in the prompt; the reply is drawn. `slide-words.mjs` is run on
  this slide first.

### Answer and recap (3 min)

**55. What the Classifier at 100% **Learned**** · `class: fill` · 2 min
- `viz_perceptron_answer_328.svg`: bars for the test rows, each named by
  its rule: always background 66.0; one cut on the transverse mass 69.7;
  one neuron, two columns 71.7; one neuron, 30 columns 75.1; the same with
  `Weight` 95.1; one cut on `Weight` 100.0.
- Beside it the check log in three lines: prediction "without `Weight`, no
  single cut is far above 70%"; check "each of the 31 columns left out in
  turn"; number "without `Weight`: 69.7%; without any other column:
  100%".
- Source: NEW.
- Note: the `**Say:**` of 1.5. If the opening shows a recorded LLM run,
  the last bar and the log hold its numbers (*to record*).

**56. **Recap**** · default · 1 min
- The table of 5.1.

### The ladders, by slide

| Notion | Picture | Words | Symbols | A number through it | Check |
|--|--|--|--|--|--|
| Four counts and three shares | 8 | 8 | words in a stacked fraction (9) | 9 | 10, 11 |
| Score u | 14 (points) | 14, click 1 | 14, one per click | 14: 1.939 | 16 (the demo prints 1.939), 21 |
| Boundary u = 0 | 14 | 15 | 15 | 15: 22.5 and 97.5 GeV | 16, 17 |
| e to a power | 19 (curve) | 19 | e restated | 19: 0.135, 1, 7.39; 0.144 | 20 (its table from the same three numbers) |
| Sigmoid, ŷ | 18 | 18, 20 | 20, after its number | 20: 0.874; 0.12, 0.50, 0.88 | 21; 27 (0.617 counted beside 0.622) |
| ln | 22 (the curve read backwards) | 22 | 22 | 22: 0, −0.693, −2.303, −4.605 | 22 (ln 0.25 = −0.693 − 0.693) |
| Loss −ln p | 23 (curve with three rows) | 23 | none new | 23: 0.134, 0.245, 1.421; 0.166 and 1.80 | 24; 27 (0.693 → 0.553) |
| Update | 25 | 25 | 26, after the two nudges | 26: −33.9; −0.0266, 0.0021 | 26 (the loss falls to 0.916), 27 |
| Sum over 30 columns | 28 (a bar per column) | 28 | none new (written out with "…") | 28: 0.492 − 0.911 = −0.419 | 31 |
| Share of a next word | 37 (table) | 37 | none (words) | 37: 0.98 | 38, 41 |
| Softmax | 34 | 43 | none (words) | 43: 0.652, 0.261, 0.087 | 43 (the counted shares), 44 |
| Temperature T | 44 (the demo's bars) | 44 caption | 45 | 45: 0.849, 0.652, 0.501 | 46 |
| Score of a pair | 48 (two arrows and their products) | 48 | none | 48: 3 and 0 | 49 |
| Weighted mean of rows | 47 | 48 | none | 48: 0.337 | 49 |

Every notion has its picture before its symbol. New symbols on the main
path, five of the eight allowed: x₁ and x₂, w₁ and w₂, u (14); ln (22);
T (45). Restated at first use: b, ŷ, y, e, η, ←, n, N, the logarithmic
axis (slide 30). Σ and j are not used on the main path.

### Skip list, in this order

Slide 49 (the demo, 3 min; the caption of slide 48 then gains "N words:
N × N scores"), slide 12 (2 min), slide 51 (1.5 min; its graphics-card
line then moves to a `**Say:**` of slide 52, so P13's hand-on is still
received): 111.5 min without them. No clip in this deck. Slides 28, 31 and 48 are not on the list: each
carries a step a later slide uses.

## 3. Demos

One with the room, five components on six demo slides, all on the kit of
the design's 6.4.

### 3.1 With the room: the room is a next-word model (slide 39)

- Props: none. The slide reveals one word per click.
- The sentence, "You see how it burns in the air." (Lecture IV), is new to
  the room: the data card and the ids slide show another sentence, and the
  passage of `NextWordCounts` is the opening paragraph of Lecture I.
- Steps: (1) "You ___": the first row of seats agrees on one word; the
  slide shows the text's word (see) and the counted model's (see, 112 of
  665). (2) One row per word, to "You see how it burns in the ___". (3)
  The count on the slide: the counted model 5 of 7; the room's score beside
  it.
- Expected: the room misses "how" and "burns" like the counted model and
  gets "air"; it uses the words before the last one, which the counted
  model cannot.
- For the lecturer block of the lecture page: the seven shares of 1.3.

### 3.2 Existing components

| Component | Slide | Props, data | Opening state and the numbers of `**Do:**` | Changes needed |
|--|--|--|--|--|
| `PerceptronPlayground` | 16 | `src="data/p14_points…"`, `:w1="-0.03" :w2="0" :b="0.9"`, `row="100007"`, axis names and units, class names, presets | 174 402 (69.8%); "always background" 164 333; tilted 180 403 (72.2%); "trained" 178 914; row 100007: u = 1.939 | data, labels, ranges and presets by props (w₁, w₂ in steps of 0.0001 from −0.1 to 0.1, b in steps of 0.001 from −3 to 3); the label u in place of z; readouts "w₁", "w₂", "b", never "w = (…)"; "signal" and "background"; counts over all 250 000 rows, in exact integer arithmetic (the columns as integers of MeV; a file of about 2 MB fetched on entering the slide; about 2000 rows drawn); kit chrome and `useDemoSync` |
| `SoftmaxTemperature` | 44 | as on slide 44 | T = 1: 0.652, 0.261, 0.087; the numbers of 1.3 | figure-look; the label "score" in place of s; one press of "draw" draws twenty words at the chosen T; kit chrome |
| `FormulaSteps`, `MCQ` | many | – | – | none for the course's subset (\div, \frac, \times, \approx, \leftarrow, \|, e^{}, %); `\ln` and `\text{}` are used here and are outside it (open question 5) |
| `DataCard`, `QuickCheck`, `MachineCheck` | 3, 35; 10, 17, 21, 24, 41, 46; 29 | from `datasets.json` and frontmatter | – | built with the kit |
| `Explain3D name="xor-ridge"` | For the Curious 4 | the toolkit's scene, pin v0.12.1 | loss 0.696 → 0.003; first hidden neuron 0.03, 0.98, 0.98, 1.00; second 0.00, 0.05, 0.05, 0.93 | the scene's labels h₁, h₂ become "hidden 1", "hidden 2" (h is a nudge in the registry; a toolkit change, or until it is released a caption line "h₁, h₂ here: the outputs of the two hidden neurons"); after any pin bump `pnpm-lock.yaml` keeps `path: /packages/explain3d` |

### 3.3 NEW · `ThresholdCounts` (slides 11 and 31; priority 1)

- **Draws.** Two histograms over one axis, signal and background, in the
  two colours of the deck; the cut as a draggable line; the kept side
  tinted. Beside it the 2 × 2 table, drawn by the shared table component
  that P13's `TriggerCut` also uses: truth in the rows (signal,
  background, all), the decision in the columns (kept, removed, all);
  efficiency and false-alarm rate read along a row, purity down a column.
  With
  `:costs="true"`, a small mark on the axis at the cheapest cut for the
  two costs chosen.
- **Controls.** Drag the cut (keys move it one step); two sliders "cost of
  a miss", "cost of a false alarm" (1 to 10, shown with `:costs="true"`); a
  tick box "add `Weight`" when `alt` is set; a toggle "ROC" (For the
  Curious); `reset`.
- **Prints.** The four counts; efficiency, false-alarm rate, purity;
  accuracy beside the baseline; the cost, and the cheapest cut with its
  cost. With the tick box, the accuracy in `--warn`.
- **Props.** `src="data/p14_scores.json"`, `set`, `alt`, `:cut`, `:costs`.
- **Data.** Per set: unit, direction (signal below or above the cut), the
  step, and the cumulative counts of each class at every step, so each
  number is exact. Sets: `mt` (x₁ of the training rows, 0.1 GeV steps,
  signal below), `neuron30` and `neuron30_weight` (ŷ of the test rows from
  the lecture's own update, 1.3; steps of 0.01, signal above).
- **Checked against the slides.** `mt`: the seven rows of the cut table of
  1.3 (20, 28.4, 30, 40, 60, 66.7, 70 GeV); the cheapest cut 28.4 GeV with
  cost 75 444 at costs 1 and 1, and 66.7 GeV with cost 139 295 at 5 and 1.
  `neuron30` at 0.3, 0.5, 0.7; `neuron30_weight` at 0.5 (33 379, 646,
  4263, 61 712).

### 3.4 NEW · `NextWordCounts` (slide 38; priority 1)

- **Draws.** A passage (the opening paragraph of Lecture I, about 120
  words) as clickable words; for the chosen word a bar per follower, the
  eight most frequent, and "… n more".
- **Controls.** Click a word; "generate" (12 words from the chosen word,
  seeded, one per click of "next"); a switch between "most frequent" and
  "drawn" that draws the line again from the same word (one press, as the
  `**Do:**` of slide 38 counts it);
  `reset`.
- **Prints.** The word's count; each follower's count and share; the number
  of different followers; the generated line.
- **Data.** `data/p14_text.json`: the passage, and the 15 303 pairs with
  their counts (about 0.2 MB).
- **Checked against the slides.** the, you, at, of, carbonic, lime (1.3);
  the two generated lines. The script records which of the six words the
  passage holds (the, you and of; not at, carbonic, lime: all six are
  buttons of the demo). It was planned to check that the passage holds "the",
  "you" and "at" and does not hold the room's sentence.

### 3.5 NEW · `AttentionLines` (slide 49; priority 2)

- **Draws.** "a piece of ___" with a line from the chosen word to each
  word, its width the weight; below, the row of each word (slide 47) and
  their weighted mean as four bars. A second panel: an N × N grid for N up
  to 8, then a counter.
- **Controls.** Click a word (it gets the score 3, the others 0); a slider
  for N (3, 8, 100, 1000, 33 236, the last labelled "the whole text as one
  context"); `reset`.
- **Prints.** The weights (0.909, 0.045, 0.045); the weighted mean (0.13,
  0.34, 0.29, 0.24 for "piece"); N × N (9, 64, 10 000, 1 000 000, 1.1 ×
  10⁹).
- **Data.** `data/p14_attention.json`: the three rows of 1.3.
- A static figure of the opening state can stand in for it.

### 3.6 Static figures

New functions in `figures/src/perceptron.py` and `language.py`, reading the
JSON of the data script; file names end in `_328` or `_candle`, so the 2026
SVGs stay for the 2026 decks. Restyled with new numbers:
`viz_perceptron_threshold` (slide 8), `viz_perceptron_unit` (14),
`viz_perceptron_sigmoid` (20), `viz_perceptron_cross_entropy` (23),
`viz_perceptron_step_loss` (25, with the strip of eight rows),
`viz_perceptron_training` (27, linear axis), `viz_language_sizes` (51),
`viz_language_llm` (52); For the Curious: `viz_perceptron_network`,
`viz_language_nudge`, `viz_ml_backprop`, `viz_ml_roc_curve`,
`viz_perceptron_sigmoid_slope`, the calibration, the window. New on the
main path: the collision diagram (6), the points (14), the shares (18),
the curve of e (19) and the same read backwards (22), the 30 products
(28), `Weight` (30), the pair score (48), the answer bars (55). No title
inside a plot; every panel vector.

## 4. The machine check and the CERN link

### 4.1 Machine check (slides 29 and 30; the demo 31 and the five runs of 53 build on it)

- **As a student writes it.** "Train a classifier for signal against
  background and report the accuracy", with the file, or with its header
  and five rows where the tool takes no file of 65.6 MB.
- **As a specification.** "The file has 818 238 rows. `Label` is `s` or
  `b`. Use only the 30 columns whose names begin with `DER_` or `PRI_`;
  `-999.0` marks a value that is not defined. Train on the rows with
  `KaggleSet` `t`, test on those with `b`. Report the accuracy on the test
  rows, the accuracy of 'always background' on the same rows, the four
  counts, and the code."
- **Runs.** Each prompt five times in new chats, on each free tool the
  room is likely to use, when the deck is built; tool, tier, date, and
  whether it ran code or only wrote it (then the lecturer runs the code and
  says so).
- **Expected, to confirm (an expectation, not a transcript).** `Weight` or
  `KaggleWeight` among the inputs, an accuracy of 99 to 100%; no baseline;
  a random split in place of the file's own; `-999.0` used as a number
  without a word; a chat without code giving a number from memory. If the
  tool leaves `Weight` out, the slide shows that, and slide 30 shows what
  one added column does.
- **The check.** The baseline (66.0%); the accuracy with each column left
  out in turn; the spread of the five answers beside the ± of a share
  (decision 13).
- **By hand, on the slide.** One neuron on 30 columns by the lecture's
  update: 75 058 of 100 000.
- **CERN practice named.** Training and test samples kept apart; a
  classifier's output compared between simulation and recorded data
  (*verify the wording*).
- **Lecture page.** Both prompts, the five replies and the code in full, in
  "Lecture notes".

### 4.2 CERN link (slide 32)

- `https://opendata.cern.ch/record/328`: the page was read on 17 Dec 2026
  (title, DOI, CC0-1.0, 818 238 events, the column descriptions); open it
  again on the build day and check the file's name, size and checksum.
- `https://opendata.cern.ch/docs/atlas-higgs-machine-learning-challenge`:
  read on 17 Dec 2026: "ran from May to September 2014", "almost 1,785
  teams".
- `https://fastmachinelearning.org/hls4ml/`: read on 17 Dec 2026
  (documentation of hls4ml 1.3.1): "a Python package for machine learning
  inference in FPGAs"; "We create firmware implementations of machine
  learning algorithms using high-level synthesis (HLS)". No latency is
  stated on the page.

## 5. Recap, For the Curious, Check Yourself, Glossary

### 5.1 Recap (slide 56)

Row labels equal the section keywords (Cut, Neuron, Counts, Model).

| Part | You can now |
|--|--|
| Cut | count the four cells of a cut, compare an accuracy with the baseline, choose a cut from the cost of each error |
| Neuron | push a row through u and the sigmoid, compute its loss, make one update, find a column that leaks the label |
| Counts | count which word follows which, turn the counts into shares, generate text from them |
| Model | compute softmax at a temperature and a weighted mean of rows, name the check for each kind of reply |

### 5.2 For the Curious (0 min)

1. "The Slope of the Loss as a Product of Three **Rates**": NEW
   `NudgeChain` (design, section 9): w₁ → u → ŷ → loss for row 100000 at
   the cut of 30 GeV: 51.655, 0.2254, −2.915; product −33.93; the direct
   nudge beside it **(c)**. Source: L10 slide 80, L11 "The Chain Rule".
2. "From the Probability of All Labels to the **Loss**": the three-row
   product of slide 23 carried to all 250 000 rows; L10 "The Probability
   of What Happened", "From the Likelihood to the Loss".
3. "A Mass Window Needs Two **Cuts**" (the first draft's slide 29):
   `viz_perceptron_window_328.svg`, the share of signal per bin of
   `DER_mass_MMC`, a peak between 110 and 155 GeV; three neurons: "above
   110", "above 155", "the first and not the second". One cut: 169 726
   training rows right; the window: 187 984. Rows 100000 (138.47, signal)
   and 100001 (160.937, background) through the three neurons; −999.0 lies
   below both cuts. Source: L11 "A 2-2-1 Network, Weights Set by Hand".
4. "The Output of Two Hidden Neurons over Two **Inputs**" (the first
   draft's slide 30): `<Explain3D name="xor-ridge">`. Caption: "The four
   corner points (0, 0), (0, 1), (1, 0), (1, 1), not rows of record 328:
   signal where exactly one input is 1. Loss 0.696 → 0.003." Labels as in
   3.2.
5. "Backward Through Two **Layers**": L11 "Backward, One Link at a Time",
   on the window network of item 3.
6. "Rosenblatt's Rule of **1958**": the step as output, the same update;
   L10 "The Rule".
7. "u as a Height over Every **Collision**": `Explain3D neuron-plane`,
   only if the toolkit releases the scene on record 328.
8. "The ROC **Curve**": the toggle of `ThresholdCounts`; L16 "The ROC
   Curve by Hand".
9. "The Kept Rows as Recorded **Collisions**": the rows the 30-column
   neuron keeps at 0.5, counted by their `Weight`: signal collisions among
   background ones and the purity they give (*to compute*), against 0.666
   counted in rows.
10. "What −999.0 Does to a **Mean**": −48.8 and 121.9 GeV; signal is 7.4%
    of the rows with the mark **(c)**.
11. "With Two Classes, Softmax Is the **Sigmoid**": scores (2, 0) give
    0.881.
12. "The Counted Share of Signal per Unit of **u**" (the second panel of
    the first draft's slide 24): `viz_perceptron_calibration_328.svg`, the
    six bins of 1.3 with their ±, and the sigmoid. Between u = −3 and 1
    (239 159 rows) the curve and the counted shares differ by at most
    0.05; above 1 the neuron is too sure.
13. "The ± of a Large **Share**": n cannot exceed N. 50 random blocks of
    5000 training rows: the efficiency of the cut at 30 GeV scatters by
    s = 0.0115; √n ÷ N for one block is 0.0184; times √(1 − 0.5777):
    0.0119 **(c)**. The share is written as the word "share", never p
    (p is the probability of the true label in this deck; the registry
    keeps p for that).
14. "A Straight Line Has the Same **Update**": on row 100000, a line
    ŷ = a x₁ + b with a = 0, b = 0.5 against y = 1: the miss 0.5, miss²
    0.25; a raised by 0.0001: miss² 0.24486, slope −51.4; −2 (y − ŷ) x₁ =
    −2 × 0.5 × 51.655 = −51.7; the update a ← a + η × 2 (y − ŷ) x₁, the
    2 taken into η **(c, by hand; the script prints it)**. Source: L10
    slide 45.

### 5.3 Check Yourself (0 min)

1. A classifier is right on 70% of rows of which 66% are background.
   Answer: four points above "always background".
2. The cut moves from 30 to 60 GeV. Answer: efficiency and false-alarm
   rate both rise (0.58 → 0.86, 0.24 → 0.49); fewer rows right.
3. `u = −0.03 × 60 + 0.04 × 30 − 0.9`. Answer: −1.5; ŷ = 0.18;
   background.
4. A background row gets ŷ = 0.9. Its loss. Answer: p = 0.1; 2.30.
5. Scores 2.0, 1.0, 0.1 at T = 2. The share of the first. Answer: 0.50,
   down from 0.66 at T = 1.
6. A model is right on every test row. The first check. Answer: which
   columns it was given; each left out in turn.

(The first draft's items 3 and 4 are now the quick checks of slides 21 and
24.)

### 5.4 Glossary (`glossary/14.md`, First on = the slide title)

First defined here, the 24 terms of the design's list for P14: label,
feature, classifier (6); accuracy (4); baseline (classifier) (7);
confusion matrix (9); threshold (the cut on a score, 11); weight, bias,
score, neuron (14); sigmoid (20); loss (23); training set, test set (27);
leakage (30); token (36); next-word counts (37); softmax (43); temperature
(45); attention (48); pretraining (50); hidden layer (51); instruction
tuning (52).

The glossary table holds these 24 rows (its limit is 25). Defined again on
the slides in the list's words, without a row of their own: 2 × 2 table,
cut, efficiency, false-alarm rate, purity (8, 9); weighted mean (14, 48);
step size (25); simulation, signal, background (3); logarithmic axis (30);
FPGA (32); parameter (51); LLM, prompt, machine check (29). "Network" is
defined at its first use (32) and has no row. "weight" is a neuron's
number; the file's column is `Weight` in code type.

## 6. The seminar: Seminar 14 · scikit-learn

`<!-- ~120 min -->`. One library, scikit-learn, from conda-forge. Built
from the parked Seminars 10, 11 and 16. Outputs marked **(c)** are from
scikit-learn 1.9.1 on 17 Dec 2026; every output on the page is printed
again by a real run when the page is built.

**Today's question:** how well does an LLM find the daily maxima that NOAA
flagged in the Vilnius record?

### Part 1 · Set up (12 min)

1. A new, empty folder. **First** the lecture's file, fetched once with
   `curl -L -O` from the record (65.6 MB compressed; *verify* against the
   record's file list, 7.3), so that it downloads while the rest is set
   up.
2. The fixed Part 1 block of `docs/seminar-page-recipe.md`, copied as
   it stands there (its one form, tested on Windows and macOS before the
   first page is built), with scikit-learn as this week's library: it
   holds `-c conda-forge`, `python=3.14`, the week's library (here
   `scikit-learn`), `conda activate analysis` and
   `conda env export --from-history > environment.yml`. No form of its
   own on this page. **Check:** `(818238, 35)` from `pandas.read_csv`.
3. **The page is built on the whole file; there is no cut-down file.** The
   first draft's fallback, the first 100 000 rows, holds training rows
   only, so every output after the first fails. A file with both sets
   cannot be made by stopping the download early either: the test rows lie
   among rows 250 001 to 818 238 **(c)**, so any filter on `KaggleSet`
   reads the stream to its end and saves no download. "Before the
   session": the lecturer checks that the record answers and times the
   download on the room's network; on a slow network one download per
   pair. If the record does not answer on the day, the page names a second
   public address that serves a file with the same sha256 (*to find and
   verify*: `repository.cern/records/6edxa-d5h55` is the candidate); the
   page prints the checksum and the pair checks it with the course's one
   checksum card (the form tested at P3's build: `shasum -a 256` if it
   runs in Git Bash; the same card in P3, P12 and every seminar page).

### Part 2 · Showcase (40 min)

1. **A baseline and one neuron on 30 columns (9 min).** Read the file;
   training rows `KaggleSet == "t"`, test rows `"b"`;
   `DummyClassifier(strategy="most_frequent")`; `make_pipeline(
   StandardScaler(), LogisticRegression(max_iter=500))`. Output: 0.6597 and
   0.7506 **(c)**. **Notice:** nine points above the baseline; 75 059 rows
   right, one more than the lecture's update gave by hand (75 058). **Ask
   the room:** what does the neuron do with −999.0?
2. **The four counts, and three cuts on the score (9 min).**
   `confusion_matrix` → `[[56834 9141] [15800 18225]]`; `predict_proba`
   cut at 0.3, 0.5, 0.7: efficiency 0.828, 0.536, 0.206; false-alarm rate
   0.342, 0.139, 0.033; purity 0.556, 0.666, 0.764 **(c)**. **Notice:**
   scikit-learn puts background in the first row; the course's table puts
   signal first.
3. **The machine check, live (10 min).** The lecture's prompt typed into an
   LLM, its code run; then the same prompt as a specification. On the page:
   `HistGradientBoostingClassifier(random_state=0)` on 30 columns: 0.8394;
   with `Weight`: 1.0000; `DecisionTreeClassifier(max_depth=1)` on `Weight`
   alone: 1.0000 **(c)**, its cut printed (*to compute*; any value between
   0.0057 and 0.0195 gives the same); a loop that leaves each of the 31
   columns out. The page says which of this was the LLM's own and which
   was added by hand. **Ask the room:** which of the two results do you
   trust, and what would you check first?
4. **Rows seen and rows not seen (8 min).** `RandomForestClassifier(
   n_estimators=100, random_state=0)`: 1.0000 on the training rows, 0.8371
   on the test rows **(c)**; a single deep tree as the faster variant (*to
   compute*). **Notice:** the accuracy on rows a model learned from says
   nothing.
5. **Five splits, five accuracies (4 min).** `train_test_split` with seeds
   0 to 4 on all rows (`test_size=0.2`), the boosted trees: 0.8429,
   0.8419, 0.8421, 0.8405, 0.8420 **(c)**: mean 0.8419, s = 0.0009. Beside it the ± of a
   share of 0.842 of 163 648 test rows: √n ÷ N × √(1 − share) = 0.0023 ×
   0.40 = 0.0009 **(c)**. **Notice:** the two agree; √n ÷ N alone would be
   0.0023, because it ignores that n cannot exceed N.

**Library card:** `read_csv`, `DummyClassifier`, `StandardScaler`,
`make_pipeline`, `LogisticRegression`, `fit`, `predict`, `predict_proba`,
`score`, `confusion_matrix`, `HistGradientBoostingClassifier`,
`DecisionTreeClassifier`, `RandomForestClassifier`, `train_test_split`.

**If time runs short:** leave out example 4.

### Part 3 · The problem (50 min: predict 5, solve 25, check 10, hand in 10)

In pairs, with any tools; the LLM is the instrument being measured.

- **File (not the lecture's).** GHCN-Daily, station `LH000026730`,
  `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv`,
  NOAA NCEI, US government data (licence wording as in `datasets.json`);
  51 041 rows; sha256 `961626c0…8071` on 17 Dec 2026 **(c)**. `TMAX` is in
  tenths of °C; the second field of `TMAX_ATTRIBUTES` is NOAA's quality
  flag: 280 of 42 719 maxima are flagged (I 210, D 62, N 6, X 2) **(c)**.
  Meaning of the letters (I internal consistency, D duplicate, N naught, X
  bounds): *verify* in the readme.
- **The sample (c).** Three years, 1064 days with a maximum, 118 flagged:

| year | days | flagged | what the flagged days look like |
|--|--|--|--|
| 2002 | 365 | 25 (I) | December: the maximum below the minimum |
| 1999 | 365 | 23 (I 18, N 5) | a maximum of 0.0 °C beside a daily mean of up to 14 °C |
| 1914 | 334 | 70 (D 62, I 8) | values that look ordinary on their own |

- **Predict.** Of the 118 flagged days, how many will the LLM name? How
  many of the 946 others? One reason each.
- **Solve.** Write `DATE`, `TMAX`, `TMIN`, `TAVG` in °C for the three
  years to a file, without the flags. In five new chats: "Which of these
  days have a wrong daily maximum? Answer with the dates only, one per
  line." Save the five replies; count each against the flags with
  `confusion_matrix`: four counts, efficiency, false-alarm rate, purity.
- **Check the machine's work.** (1) "Flag nothing" is right on 946 of
  1064 days, 88.9%: an accuracy says little here. (2) A second
  instrument of one line, `TMAX < TMIN or TMAX < TAVG`: 50 of 118 found
  (2002: 25 of 25; 1999: 23 of 23; 1914: 2 of 70), 16 false alarms **(c)**.
  (3) Every date in a reply exists in the file. (4) The spread of the five
  efficiencies beside the ± of one of them, √n ÷ N × √(1 − share), the
  rule of example 5; a wider spread is the LLM's own draw.
- **Hand in** (the recipe's fixed block): the script, `environment.yml`,
  one result line, and the check log of three lines, "the prediction, the
  check, its number", added to `AI_USE.md` (kept from Seminar 1 on). The
  result line of this week: the LLM's efficiency and false-alarm rate,
  each with its ± (the same rule) and the spread of five runs, the
  one-line rule's beside them.
- **Hints (folded).** The quality flag is the second field of the
  attributes; dates in a reply by the pattern `\d{4}-\d{2}-\d{2}`; a
  reply's dates as a set.
- **One solution (folded).** The script with its real output; the LLM's
  numbers *to record*.

### Part 4 · Show and discuss (15 min)

Two or three pairs show their two numbers. Questions with folded answers:
why 1914 is hard for the rule (a duplicate shows only against other
months); whether NOAA's flag is the truth (16 unflagged days of the sample
fail the one-line rule); what a temperature of 0 would change in the
spread. The idea in one sentence: an LLM is measured like any classifier,
with counts against a reference, more than once.

### Optional

- A classmate's repository cloned, its one command run in a fresh
  environment, one referee issue opened (15 min).
- Your project: one use of an LLM in it, logged in its `AI_USE.md` in the
  same three lines (15 min). Nothing is due outside class.

## 7. Timing, gates, facts to verify

### 7.1 Timing by the notes

| Part | Slides | Minutes |
|--|--|--|
| Front | 1–4 | 5.5 |
| Classifying by a Cut | 5–12 | 16.5 |
| One Neuron | 13–32 | 46 |
| Next-Word Counts | 33–41 | 19.5 |
| A Language Model | 42–54 | 27.5 |
| Answer, recap | 55–56 | 3 |
| Main path | 56 slides | 118 |

Timed on the shared convention (section 2): demo slides 3 min plus 1 per
press beyond three; `FormulaSteps` slides 2 to 3; the room 5. Against the
first timing (116): the six demos 16.5 → 19 (slides 16 and 38 lose the
presses that repeated a number already shown, 44 keeps four); slides 7,
19 and 45 rise to 2; slides 14, 23, 26 and 48 fall to 3.

Inside it: two data cards 5; machine check 6 (slides 29–30, minutes
57.5–63.5); CERN 1.5; six demo slides 19; the room 5; six quick checks 6;
four recall slides 11.5 (8, 25, 37, 49). The last new idea is on slide 52;
7 min follow it. Slides 19–27, the steep steps (e, the sigmoid, ln, the
loss, the update, training), take 21.5 min against 16 in the first
draft. Classification takes 68 min and language 47 against the
design's 55 and 55; the skip list takes 2 min from the first half and 4.5
from the second. 56 slides, inside the design's 50 to 62. Seminar:
12 + 40 + 50 + 15 = 117 of 120.

### 7.2 Gates

`pnpm qa --only 14-machine-learning` with the style checker failing;
`pnpm timing:check`; `node scripts/slide-words.mjs 14-machine-learning
--max 25` (slides 54, 50 and 30 first); `scripts/check-demos.mjs`;
`pnpm qa:runners` (no runner block is planned; the gate confirms it);
`mkdocs build --strict` without `-q`; contact sheets read in batches.
Heavy renders inside `flock /tmp/slidev-stage-shots.lock`. Slides 14, 19,
20, 22, 23, 26, 43 and 48 are looked at on every click.

House rules that bind the build: no library call on a slide; no title
ending in "?"; no slogan; no other lecture named in visible text; U+2212;
every figure vector; a deck never sends the room to a file; `python`, never
`python3`.

### 7.3 Facts: checked on 17 Dec 2026, and still to verify

**Read on their pages on 17 Dec 2026.**

- Record 328: title, DOI, CC0-1.0, 818 238 events; `KaggleSet` t =
  training, b = public leaderboard, v = private leaderboard, u = unused;
  `Weight` "The event weight"; `KaggleWeight` "Weight normalised within
  each Kaggle dataset"; the two sentences on signal and background of 1.2.
- CERN Open Data's page on the challenge: May to September 2014; "almost
  1,785 teams".
- hls4ml's page: the sentence of slide 32; version 1.3.1; no latency.
- Firth: 1957, "A Synopsis of Linguistic Theory", through Quote
  Investigator (a secondary source).

**To verify before the slides are written (not at build).**

1. The quote of slide 2 against the newspaper's archive: wording, date,
   and that the clause can be cut as shown.
2. Record 328's file list: the file's name, its size (the page text gives
   186.5 MiB, the copy used here is 65.6 MB compressed and 195.5 MB
   unpacked) and its checksum against the copy used here.
3. In the challenge documentation: the citation; the value `-999.0`; what
   signal and background are in the words of the physics sentence of 1.2;
   what `Weight` is, for the caption of slide 30.
4. The number of teams against the CERN Bulletin (a search result gives
   1785 teams, 1942 players).
5. GPT-2 and GPT-3 parameter counts as their papers state them; Vaswani et
   al., 2017.
6. Faraday: the years of the lectures and of the first edition; the
   Gutenberg file's checksum on the build day (the file was updated on
   20 October 2026 and may change again).
7. GHCN-Daily: the meaning of the flags I, D, N, X; the licence wording.
8. A latency for hls4ml, only if the slide is to show one: from the
   paper, not the page.

**To compute or record when the deck is built.**

9. `p14_data.py`, committed with the first draft: every **(c)** of 1.3
   printed again from the record's own file, among them the cheapest cuts,
   the two neurons by the lecture's update, the counts made on Lectures
   I–V, and the three shuffled-block numbers of the ±.
10. The LLM runs: five per prompt per tool, with tool, tier, date and how
    the answer was made; the reply to 33 236² for slide 54; for the
    seminar, the five runs on the three years.
11. The size of the points file for `PerceptronPlayground` against the
    deck's load time.
12. The seminar's download timed on the room's network; a second public
    address with the same checksum.

## 8. Critic notes

The review of 17 Dec 2026 raised 32 issues. All are applied above. Where
the fix differs from the one proposed, or where a computation changed the
issue's own numbers, the reason is here. Old slide numbers are those of
the first draft.

**Old → new slide numbers.** 1–18 unchanged; new 19 (e to a power); 19 →
20; new 21 (quick check, from Check Yourself 3); 20 → 22; 21 → 23; new 24
(quick check, from Check Yourself 4); 22 → 25; 23 → 26; 24 → 27 and For
the Curious 12; 25 → 28; 26 → 29; 27 → 30; 28 → 31; 29 → For the Curious
3; 30 → For the Curious 4; 31 → 32; 32–38 → 33–39; 39 → the caption and
note of 38; 40 → 40; 41 → 41 (new task); 42 → 42; 43 → 43; 44 → 45; 45 →
44; 46 → 46; 47 → 47; 48 and 49 → 48; 50 → 49; 51 → 50; 52 → 51; 53 → 52;
54 and 56 → 54; 55 → 53; 57 → 55; 58 → 56.

- **Issue 1 (cheapest cut).** Right, and the issue's own estimate of
  "near 70 GeV" also moves once computed: in steps of 0.1 GeV the cheapest
  cut for a miss costing 5 is 66.7 GeV (cost 139 295), for equal costs
  28.4 GeV (75 444). The slide's table gains the 70 GeV row and its caption
  gives the two exact cuts; the demo marks the cheapest cut.
- **Issues 2 and 3 (the ± of a share).** One rule everywhere: √n ÷ N ×
  √(1 − share) (decision 13), so slide 9 reads 0.5777 ± 0.0017. The factor
  is shown on the main path rather than only in an `**If asked:**`,
  because slide 53 and the seminar put the ± beside an observed spread.
  Checked twice on data: the seminar's five seeds (0.0009 both ways) and
  50 shuffled blocks of training rows (0.0115 against 0.0119). Blocks in
  file order scatter about 20% more than the rule (0.0140 for 50 blocks),
  so the check is made on shuffled rows and says so. P9 and P13 now take
  this wording (cross-course fix 4, section 9): their slides keep
  n ÷ N ± √n ÷ N and add "times √(1 − share)" in an `**If asked:**`, and
  P9's For the Curious 4 drops the p. Open question 1 is settled.
- **Issue 4 (the room's sentence).** Applied, and one more error found:
  the sentence is in Lecture IV, not III. The data card and the ids slide
  use "Now, that water was produced by the candle." (Lecture III).
- **Issue 7 (the straight-line row).** Dropped from the main path. The
  update is now read off two nudges on row 100000 (slide 26), which needs
  nothing from another lecture; the line's update is For the Curious 14,
  derived on the same row. This departs from the design's ledger line
  "the neuron's update from the line's update (P14)": the design should
  read "from two nudges on one row".
- **Issue 8 (the opening and answer bars).** Applied with different
  numbers from the ones proposed. "The 30-column neuron with `Weight`:
  99.7%" is scikit-learn's fit. By the lecture's own update the gap in
  `Weight` is 0.024 of the column's spread, and the neuron reaches 94.2%
  after 1000 passes and 95.1% after 3000, still rising. So the bar at
  100% is the best single cut over the 31 columns (a rule the lecture
  defines in Part 1), the neuron with `Weight` is the bar at 95.1%, and
  boosted trees are on no slide. Both the opening and the answer use the
  test rows.
- **Issues 9 and 10 (XOR, seven demos).** Slide 30 moved to For the
  Curious 4 with a new title, a caption that says the four points are not
  from record 328, and renamed labels. That leaves six demo slides, the
  design's limit. Slide 28 (now 31) stays a demo rather than a static
  figure: issue 10 allows either, and the slide shows the opening's
  answer; it left the skip list. The design's demo plan (section 7) still
  lists `xor-ridge` on the main path.
- **Issue 11 (scope).** The main path is 116 min, not 113 to 115. Removed:
  the hidden layer and the scene (4.5 min), the calibration panel, the
  separate generating slide, one of the two closing tables; 48 and 49
  merged. Added: e to a power as its own slide, 1 min each on ln, the loss
  and the update, and the two quick checks issue 27 asks for (2 min). The
  24 glossary terms are the design's list for P14 (its section 8) and are
  unchanged; a shorter list is a change to the design (re-timed to 118 on
  the shared convention, section 9). If 118 is still too
  long, the next cut is slide 12 (first on the skip list after the demo).
  The larger question, whether this is two lectures, is open question 2.
- **Issue 13 (Σ over columns).** Σ is dropped rather than indexed; j is
  then unused on the main path. `notation.json` keeps its row for P14 only
  if a For the Curious slide uses it.
- **Issue 15 (the 30-column neuron).** Computed now, not left to the
  build: columns rescaled, η = 0.5, 3000 passes, loss falling at every
  pass: 75 058 test rows right (18 223, 15 802, 9140, 56 835), one row
  below scikit-learn's 75 059. With η = 1 the loss rises at pass 2, so
  0.5 is used. The seminar's "nine points above the baseline" holds.
- **Issue 16 (the pretraining loss).** Applied with the split asked for:
  counts from Lectures I–V, tried on Lecture VI: 40% of its pairs have
  p = 0; on the rest the mean loss is 3.20, against 3.09 on the text the
  counts came from.
- **Issue 17 (the quick check).** The second of the two proposals is used
  ("piece of": wood, 7 of 51 = 0.14), because its counts are on the slide
  just before and the task is the step of that slide.
- **Issue 18 (softmax).** Applied, and taken one step further than
  proposed: the temperature slides and the demo use the same ln-of-count
  scores, not 2.0, 1.0, 0.1. Two sets of scores for the same three words
  would need a sentence of explanation, and with the counts T has a
  reading the room can check (T = 0.5 squares 45, 18, 6; T = 2 takes their
  roots). The scores are shown with three decimals (3.807, 2.890, 1.792);
  with two, the shares come out 0.653, 0.260. The design's "2.0, 1.0, 0.1
  give 0.659, 0.242, 0.099" remains in Check Yourself 5.
- **Issues 19 and 11 (48 and 49).** Merged into slide 48 in three click
  groups, as both issues allow; the multiply-and-add is the neuron's score
  again, so the slide holds no notion that is new to the deck. It is not
  on the skip list.
- **Issue 21 (the Business School block).** The plain claim is withdrawn
  (1.5). Instead of a recall slide, two recall lines (slides 43 and 50)
  and the restated prompt (53): a recall slide of e and ln in Part 3 would
  repeat slides 19 and 22 half an hour after them for the full lecture,
  and P14 already has its four recall slides. The line on slide 50 uses
  "wood" (p = 0.026, loss 3.65) rather than "the" after "of": −ln of the
  rounded 0.285 is 1.26, of 330 ÷ 1156 it is 1.25.
- **Issue 26 (the closing tables).** The two tables are merged into one of
  four rows with three keyword cells each, which also shortens the ending
  to 7 min after the last new idea.
- **Issue 28 (the seminar's fallback file).** The issue is right that the
  first 100 000 rows break the page. Its fix does not do what a fallback
  is for: the test rows are spread over rows 250 001 to 818 238, so a
  filter on `KaggleSet` needs the whole download. Decided: the page is
  built on the whole file; a second public address covers an outage (open
  question 3).
- **Issue 32 (facts).** Read on their pages today: the record page, the
  team count and dates, the hls4ml page, Firth's source (7.3). Two
  consequences: the hls4ml page quotes no latency, so slide 32 shows none;
  the record page calls `Weight` "the event weight" and no more, so the
  caption of slide 30 stays *verify*. The quote is cut to its clause; its
  wording was found only in secondary sources and is the first item to
  verify. `p14_data.py` is committed with the first draft.
- **Issues 5, 6, 12, 14, 20, 22–25, 27, 29–31:** applied as proposed
  (slides 14, 19, 20, 22, 23; 27 and 30; the captions; the ladder table;
  the titles and section keywords; the wording; six quick checks; notes
  that name slides by title; the strip of eight rows; slide 49's caption).

**Open questions for the lecturer.**

1. (Settled by cross-course fix 4.) The ± of a share is
   "√n ÷ N × √(1 − share)" in P9, P13 and P14; P9 and P13 give the factor
   in an `**If asked:**`.
2. One lecture or two: 118 min (116 before the shared timing convention) with five symbols and 24 terms. The
   alternative is classification in P14 and language models in a session
   of their own, which the 14-week run sheet does not have.
3. The seminar when the record does not answer: a second public address
   with the same checksum, if one is found; otherwise the lecturer's copy
   with its checksum printed on the page, which would be the one file
   handed out in the course.
4. The opening: the best single cut over 31 columns (100 000 of 100 000)
   stands in until an LLM run that used `Weight` is recorded; if no tool
   uses `Weight`, the cut stays.
5. `FormulaSteps` subset: this deck writes `\ln` (slides 22, 23) and
   `\text{…}` (sigmoid, efficiency, purity, slope, share as words in a
   formula: slides 7, 9, 20, 26, 37, 45), which the stated subset (\div,
   \frac, \times, \approx, \leftarrow, |, e^{}, %) does not name. Add
   both to the subset (P10 and P11 likely need `\ln` too), or write ln
   and the word quantities in some other form the checker accepts.

## 9. Cross-course coherence fixes (17 Dec 2026)

What this brief changed for the ten cross-course fixes; the fixes that
concern other briefs only are listed as "nothing here".

1. **The 2 × 2 layout.** P14 already had truth in the rows and the
   decision in the columns. Slide 8 now names the margins (rows signal,
   background, all; columns kept, removed, all) as in P13 slide 19, and
   `ThresholdCounts` draws its table with the shared component that
   `TriggerCut` uses (3.3). Slide 9's note: "efficiency and false-alarm
   rate are read along a row, purity down a column". P11 is not in this
   brief's thread (its "Uses" line names P11 for signal and background
   only).
2. **Division.** Stacked fractions in the `FormulaSteps` that define a
   quantity (slides 7, 9, 19, 20, 26, 37, 45); ÷ in captions, tables,
   quick checks, notes and the seminar page; "/" removed everywhere
   outside code and paths (√n ÷ N; the seven shares of the room's
   sentence; `test_size=0.2` for "80/20"). The subset question is open
   question 5.
3. **Percent and thousands.** No space before % anywhere; four-digit
   numbers closed (9140, 2271, 1064, 1785 …); the thin space kept in the
   table columns that mix four- and five-digit numbers (the `KaggleSet`
   table's signal column, the cut table's "signal lost", slides 12 and
   18).
4. **The ± of a share.** P14's wording becomes the course's; "/" → ÷;
   the line in For the Curious 13 that wrote the share as p is gone;
   "small share: the last factor is 1" on slide 9's note; decision 13,
   the critic note on issues 2 and 3 and open question 1 updated.
5. **Checksum.** Nothing on the slides; the seminar's checksum step uses
   the course's one card, tested at P3's build.
6. **Hand-ons.** Slide 51 receives P13's graphics card (recall line,
   shortened to fit 25 words; the full sentence as `**Say:**`); Receives
   and "Uses" name it; the skip list keeps it on slide 52 if 51 is
   skipped.
7. **Seminar blocks.** Part 1 and the hand-in copy the recipe's two fixed
   blocks; the check log in three lines lives in `AI_USE.md` from
   Seminar 1 on.
8. **Timing.** Re-timed on the shared convention: 118 min, 56 slides;
   demos 3 min plus 1 per press beyond three (presses trimmed on slides
   16, 38 and 44); the machine check is two slides (29 answer, 30
   `part="check"`, minutes 57.5–63.5).
9. **Links in words.** "Uses" names lecture titles as links with the
   notion in brackets; the two `**Say:**` lines already name no week.
10. **Python on a slide.** None in this deck except the one line of the
    LLM's code on the machine-check slide; stated in section 2.

## 10. Corrections after the course review (22 December 2026)

From `2026-12-22-course-2027-review.md`, items 14.1 to 14.5 and its errors
21 and 22, every number computed again by the week's data script. The deck
and its lecture page follow this section where it differs from the ones
above. The main path has 57 slides; numbers in brackets are the new slides.

- **Slides that left the main path or moved.** The quick checks "The Line
  with w₁, w₂ and b Doubled" (now a line in the note of 16) and "The Word
  after 'piece of'" (its numbers stand on the slide before it) are gone.
  "The Kept Rows as Recorded Collisions" (32) stands before the demo with
  and without `Weight` (33) and is the CERN slide; the cards on the
  challenge and hls4ml are in For the Curious (66).
- **New slides.** "The Mean Step over Eight Rows" (26), "Mean Loss and Rows
  Right, by Hand and Trained" (28), "Fixed Weights and Attention in a
  Second Context" (49). In For the Curious "The Shares One Line Cannot
  Follow" (69) replaces the calibration slide.
- **Training on two columns** uses the rescaling and the step of the 30
  columns: mean 0, spread 1, η = 0.5 (it was ÷ 100, η = 1). Mean loss
  0.6931, 0.6628 (pass 1), 0.6401 (2), 0.5718 (10), 0.5527 (100 and 1000).
  The trained numbers per GeV, 178 914 and 71 727 are unchanged. The 0.656,
  0.638, 0.607 and 0.556 of section 1.3 belong to the old recipe.
- **By hand beside trained:** test rows right 72 302 and 71 727; rows with
  u > 1 21 353 and 6949, mean ŷ 0.85 and 0.82, counted share 0.66 and 0.63.
  Decision 4's "probabilities that match the counted shares" does not hold
  at the ends: below u = −3 mean ŷ 0.027 and share 0.193, above 2 0.933 and
  0.578. The counted share of a bin is compared with the mean ŷ of its rows
  (0.583 for u from 0 to 1), not with sigmoid at the bin's middle (0.622).
- **Kept rows as collisions** (For the Curious 9's *to compute*), test rows,
  `KaggleWeight`: keep all 692 and 411 000, ratio 1.08; x₁ < 30 GeV 397 and
  51 366, 1.75; the 30-column neuron at 0.5 342 and 28 889, 1.2%, 2.01;
  largest at ŷ > 0.41, 2.05. N_sig ÷ √N_bkg holds with N_bkg from the
  simulation, taken as known. The simulated sum itself scatters by 404.
- **The marks:** −999.0 as a number 75 058; the column's mean 75 096; with
  three columns that say "marked" 75 202 (+144 ± 48, from the rows that
  change side).
- **Attention** uses one vocabulary of five words (the, wood, potassium,
  paper, acid) and two contexts. "piece" holds (1, 0), "carbonic" (0, 1),
  the other words (0, 0); "of" asks (3, 0), "carbonic" (0, 3). Losses with
  the weight 0.909 always two back 1.09 and 0.88, always one back 3.20 and
  0.07, by attention 1.09 and 0.07. The mean loss over the 8 places where
  one of the five words follows "a piece of": 2.03 at score 0, 1.28 at 3,
  1.21 at 6, limit 1.20.
- **`AttentionLines` (50)**: contexts "a piece of" and "of the carbonic", a
  slider for the score (0 to 6), the weights, the weighted mean and the mean
  loss; the N × N grid of 3.5 becomes a caption. **`ThresholdCounts`** prints
  N_sig ÷ √N_bkg beside the accuracy for the set `neuron30`.
- **Runs 2, 4 and 5** of the machine check chose a cut on the rows they
  scored: three of five, not two.
- **The text's counts** in 1.3 hold (33 236 words, 2450 different, 1021 once,
  15 303 pairs, 27 102 triples; Lecture V 6016 words): the script's pattern
  is letters only, as the word rule says. For one day (22 December) its
  pattern `[^\W\d_]+` also took the book's fraction and index characters
  (⅕, ⅙, ⅓, ¾, ⁴, ⁷, ⁹, ₁₀: 14 tokens, 8 different, in "1⅙ ounce",
  "10⁴⁄₁₀ grains") and gave 33 250, 2458, 1026, 15 317, 27 118 and 6030;
  the deck, the lecture page and the data card carried those and are back
  on the counts of 1.3.

### 10.1 The demos as built (22 December 2026)

- **Row 100007 at the doubled weights**: u = 3.87892, printed 3.879 (the
  note and the question of 3.2 said 3.878).
- **`PerceptronPlayground`** reads `p14_points.json`: the 2000 drawn rows and
  all 250 000 rows packed (x₁ sorted, its gaps as LEB128, x₂ as three bytes,
  the labels as bits), so every count on the slide is counted in the browser
  over all rows, in whole MeV and whole units of the weights. The sliders
  step by 0.001 (w₁, w₂, range ±0.1) and 0.1 (b, range ±3); the presets hold
  the finer values of "trained". Five presets: the cut at 30 GeV, by hand,
  doubled, trained, always background.
- **`ThresholdCounts`** reads `p14_scores.json`: the counts at every step of
  the cut, the stops of the chips, and for the set `mt` the two costs (1 to
  10) with the cheapest cut. At a cost of a miss of 10 the cheapest cut is
  294.7 GeV, beyond the drawn axis (0 to 150 GeV): the mark stays at the
  frame's edge and the readout gives the value.
- **`NextWordCounts`**: the passage is the first two sentences of
  Lecture I (88 words; the whole paragraph, 174 words, does not fit the
  panel). It holds "the", "you" and "of", not "at", "carbonic" or "lime":
  the six words of the slides are buttons, and every count is over the whole
  text. The drawn lines use the kit's generator (`mulberry32`, seed 3, then
  4, 5), ported to the data script, which records the same lines.
- **`SoftmaxTemperature`**: the scores are the natural logarithms of the
  counts 45, 18, 6, unrounded in the arithmetic and printed to three
  decimals. "draw" draws twenty words (seed 14, then 15); the tallies are in
  `p14_text.json`.
- **`NudgeChain`** (For the Curious): row 100000 at the cut of 30 GeV, the
  three rates and, for h = 0.01, 0.001 and 0.0001, the three ratios and the
  change of the loss ÷ h (−30.79, −33.63, −33.90 against −33.93).
- **The xor-ridge scene** is the addon's `Explain3D`, which has no frame of
  the demo kit and no reset; its slide is `class: fill`, not `class: demo`.
  The scene labels its two buttons h₁ and h₂; the caption says what they are.
