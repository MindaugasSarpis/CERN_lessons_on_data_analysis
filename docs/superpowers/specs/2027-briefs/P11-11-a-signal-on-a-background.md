# Build brief · P11 · A Signal on a Background, and How a Collaboration Checks It

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief and the design disagree, the design holds, except
for the decisions listed first, which need the owner's word through Home.
Revised the same day after a review of 23 issues; what was changed, and
where the applied fix differs from the proposed one, is in section 12.
Revised again the same day for the thirteen cross-course coherence fixes
(division, percent and thousands, the letters a and b, the shared data
card, the registry, hand-ons, the seminar blocks, timing, links in words,
the deck's frame, the words for variation, Python on slides); what each
changed here is in section 13. Slide numbers are this brief's ids and were
kept through that revision: slides 33 and 43 left the main path (For the
Curious 10 and 11), so from id 34 on the deck's position is the id minus
one, from id 44 on minus two; the lecture page counts positions.

Marks on numbers: **(computed)** = recomputed on 17 Dec 2026 from
`lectures/workbook/docs/data/D0_KPi.csv` (91 583 rows, 3 926 142 bytes)
with NumPy and SciPy of the `figures` environment; **(opened)** = read on its
public page on 17 Dec 2026; *verify* = from memory, from a 2026 slide or from
a secondary source, to be checked on the build day; *to compute* = printed by
the week's data script when the deck is built. Every number of sections 1–6
without a mark is (computed). Slides follow style guide 5: minus as
U+2212; no space before % (23.7%); a thin space from five digits upward
(21 735), four-digit numbers closed (1864.47), except in a table column
that mixes four- and five-digit numbers, where every number gets it
(slide 31).

**Corrected on 22 December 2026** after the course review: the significance
carries the ± of the expected background, the second part has two checks
that can fail, and the R_K slide is written down. Section 14 lists every
change and the deck's present slide numbers; where an older section
disagrees with section 14, section 14 holds. The numbers below were
corrected in place.

## 0. Decisions to confirm before the build

**D1. The opening's 1.7 is a low block of 100 rows.** The first 100 rows give
57 against 40.8 ± 7.0: 1.7. The same count on other rows:

| Rows | z = N_sig ÷ √(N_bkg + its ±²) |
|--|--|
| first 50, 60, 70 | 3.1, 3.5, 2.2 |
| first 100, 150, 200 | 1.7, 3.4, 3.7 |
| the 915 blocks of 100 rows | median 2.7; two in three between 1.4 and 4.1; 39% at 3 or more; 6% at 5 or more |

Recommended, and used below: the opening stays as designed (it is what the
first 100 rows give); the path of z over the first 300 rows is For the
Curious 11 (slide 43 of the first revision; an analyst who stops at the
first 3 stops at 50 rows, z = 3.1), and `CandidateCount` has a
button "another 100 rows". Nothing on a slide calls 1.7 typical.

**D2. z includes the ± of N_bkg (reversed on 22 December 2026).** N_bkg is
1.2 × a count of 34 rows, so it carries ± 7.0 of its own, and the
difference n − N_bkg scatters, with background alone, by √(40.8 + 7.0²) =
9.5: z = 1.7 for the first 100 rows, 3.7 for 200, 80 for all. The first
version divided by √40.8 (2.5, 5.5, 119) and named the correction in a
caption. The file refutes that rule: on a window with no D⁰ (1899–1909
MeV/c², 305 blocks of 300 rows) it scatters by 1.41 and puts 10 blocks
above 3; with the ± of N_bkg in the squares z scatters by 1.00 and puts 4
there. N_sig ÷ √N_bkg stays right for a background known exactly, as from
a large simulation (For the Curious). The ± of the yield itself is still
off the main path.

**D3. The PDG edition.** pdgLive (opened) shows the 2026 edition: D⁰ mass
1864.84 ± 0.04 MeV (OUR FIT). The design quotes 1864.84 ± 0.05 (the 2024
edition). Used below: the 2026 value; the fitted mass is then 3.5 standard
errors below it (3.4 with ± 0.05).

**D4. The envelope holds a split-half check, not a blinded result.** The
design asks for "the result in a sealed envelope opened after the room has
fixed" the checks. The room has seen every row of this file by slide 4, and
the fit of all rows by slide 30, so nothing of this file can be blinded; in
the first draft the "sealed" second half followed by subtraction from two
numbers already shown. Used below: slide 46 is a cross-check on the two
halves of the file. Neither half is shown alone before it (`CandidateCount`
has no stop at 45 791), the envelope holds both halves' fits, and the three
pass marks are on the differences between the halves, which no slide gives
and which do not follow from the sum. What the room practises is fixing a
pass mark before the comparison is seen. Blinding is defined on slide 44,
with the sentence that today's file was not blinded, and is done for real
in the seminar, on a file whose window nobody in the room has seen.
The alternative, part 1 on rows 1 to 45 791 only, would change the design's
registered numbers (80; 20 993 ± 276; the readouts of `CandidateCount`) and
the machine check, which runs on the file a student attaches: not taken.

**D5. Six demo slides, five components; two changes to the design's list.**
`CandidateCount` is shown twice (the yield, then z). `PeakValley` moves to
For the Curious 4, where it stays a live demo: it repeats the descent demo
of the fitting week, and the step it shows is on the static slide 29 with
its numbers. `BlindWindow` (the design's priority 2) is not built: on this
file it has nothing hidden to open (D4). NEW `ClosureTest` takes its place
as the last demo, on the practice that carries part 2. Main-path demos:
slides 15, 18, 21, 30, 38, 49 (design 6.1: at most 6).

**D6. The regions do not end on the fit's bin edges.** Window 1841–1889 and
sidebands 1816–1836, 1894–1914 are the design's (their numbers are
registered); the fit's 45 bins of 2 MeV/c² have even edges. Used below:
`CandidateCount` counts rows, not bars, and draws the three regions as bands
at their exact masses. A window of 1840–1890 would end on bin edges and give
(seen, expected, z) 59, 42.5, 1.7; 122, 76.2, 3.5; 917, 571.2, 9.6;
56 577, 34 767.5, 78: not taken.

**D7. The seminar's files.** `opendata.cern.ch` answered from the build
machine on 17 Dec 2026, in the revision session (it had not earlier that
day). Record 401 (opened): title "LHCb event file for real measurement",
DOI 10.7483/OPENDATA.LHCb.E7EJ.JUWR, published 2014, the CC0 1.0 mark on
the record page; `MasterclassData.root` fetched: 1 289 541 bytes, sha256
`8694a2ed…3b039b`, the value `root_to_csv.py` records. Part 1 fetches that
file and writes the CSV with eight lines of `uproot`. Fallback, a second
public address and not a course copy: the record's own XRootD address,
`root://eospublic.cern.ch//eos/opendata/lhcb/MasterclassDatasets/D0lifetime/2014/MasterclassData.root`
(from the record's metadata, opened), read by `uproot` with `fsspec-xrootd`
from conda-forge (*verify* that it installs and reads on Windows and
macOS; the HTTPS port of `eospublic.cern.ch` did not answer today). If
that fails on Windows, no second public address exists for Windows, and
serving the workbook's CSV would be an exception to "nothing handed out"
that needs the owner's word. The problem runs on the CMS dimuon events of
record 545 (opened: CC0-1.0; `Dimuon_DoubleMu.csv`, 13 935 840 bytes,
100 000 rows, column `M` in GeV).

**D8. 52 main-path slides, 114.5 min on the course's timing convention**
(design section 2 after the cross-course fixes: 50–62 slides, aim
110–118): six demo slides and the room activity take 28 min; slides 33 and
43 moved to For the Curious; the first draft's 57 slides at 115 min were
too dense in part 1 (section 8).

**D9. Division, by the course's one rule** (style guide section 5, checked
by `check-style.mjs`; cross-course fix 2): a stacked fraction in every
`FormulaSteps` or `$$` step that defines a quantity (z, N_bkg, *p*, the
Gaussian's height, the top of the peak); ÷ in running arithmetic in
captions, tables, quick checks, demo labels and notes; "/" on a slide only
inside code and file paths. The fraction bar is laddered once, in P1, so
this deck uses it without a word. `FormulaSteps` takes the course's one
subset: \div, \frac, \times, \approx, \leftarrow, |, e^{}, %. This deck
also needs √, Σ, powers (², ⁴⁵), subscripts (N_bkg, z_i) and, in For the
Curious 3, π, which the stated subset does not list (fact 14). The first
revision's rule ("/" in formulas) is withdrawn.

## 1. Header

| | |
|--|--|
| Week, title | P11 · A Signal on a Background, and How a Collaboration Checks It |
| Slug | `11-a-signal-on-a-background` |
| Source file | `lectures/content/slides/11_A_Signal_on_a_Background.md` (the 2026 `11_…` deck moves to the archive prefix first, design 11.1) |
| Manifest | `"style": 2027`, `"timing": "notes"`, block and `seminar` per the shared brief |
| Cover frontmatter | `layout: cover`, `title: "A Signal on a Background, and How a Collaboration Checks It"`, `aims: [reproducibility]` |
| Glossary | `lectures/content/glossary/11.md` (2027), terms of section 6 |
| Data script | `figures/src/p11_data.py` (the shared manifest brief's name, cross-course fix 11): reads `D0_KPi.csv`, writes `public/data/p11_candidates.json`, `p11_peak.json`, `p11_bumps.json`, `p11_closure.json`, prints every number of sections 1–6 |
| Static figures | family module `figures/src/signal.py` (family `signal`, design 6.5), files `viz_signal_*.svg`, no `viz_p11_` prefix; plus the shared `explainers.py` drawings: error bar and √n; the Gaussian and its areas; fit components and a tail area; miss and pull |

### 1.1 Data set: K⁻π⁺ candidates of LHCb, `D0_KPi.csv`

Entry `lhcb-d0-401` of `datasets.json`, shared with P2 and P13
(cross-course fix 5). The shared brief writes its common rows once (maker,
address, licence, size, mark), marked (common) below, and every deck shows
them as written; this deck adds the per-deck fields `columns_used` and
`row_verbatim`:

| Field | Value |
|--|--|
| What | 91 583 candidates: pairs of a kaon (K⁻) and a pion (π⁺) from proton–proton collisions at the LHC, one row per pair. The record was published in 2014 and names no year of data taking (opened); no year on the card in any deck |
| Who made it (common) | the LHCb collaboration, for the International Masterclasses; record title "LHCb event file for real measurement" (opened) |
| Address (common) | `https://opendata.cern.ch/record/401`, file `MasterclassData.root`, 1 289 541 bytes; DOI 10.7483/OPENDATA.LHCb.E7EJ.JUWR (opened; the file fetched, its sha256 equal to the one in `root_to_csv.py`) |
| Licence (common) | CC0 1.0: the record page carries the mark "Creative Commons Zero v1.0 Universal" (opened); the `license` field of the record's metadata is empty. The shared entry takes this row as written |
| Columns | `M` mass of the pair, MeV/c²; `PT` momentum across the beam, MeV/c; `TAU` decay time, ns; `IPCHI2`, no unit; `columns_used` here: `M`, `PT`, `TAU`, `IPCHI2` (`M` throughout; the other three for the 120 selections, `PT` also to split the rows) |
| Size (common) | 91 583 rows, 3 926 142 bytes as CSV, four columns; written from the ROOT file by `lectures/workbook/docs/data/root_to_csv.py`. No count of the ROOT file's columns or branches on any card until ROOT's own count is read (P2 D2) |
| How it marks "unknown" (common) | `-100.0` in `TAU`, 49 rows; no mark in `M`; no `NaN`. What the selection removed is not in the file |
| One row (`row_verbatim`) | `1880.649,3000.9534,0.00041271152,1299.1675` |
| Checked | 17 Dec 2026 |

The record's metadata gives "about 60k events" and `number_events` 53 948;
the tree written to the CSV has 91 583 rows. Slides say "candidates" and
"rows", never "events"; the entry count is read again when `get_data.py`
runs on the build day (no `uproot` on the build machine today).

Numbers of the mass column: range 1766.2 to 2453.7 MeV/c²; all rows but 3 in
1808–1920 (the three: 1766.2096, 1920.3453, 2453.6584); 91 244 rows in
1815–1915, 339 outside; the count per 0.25 MeV/c² rises from 12 at 1814.0 to
about 180 at 1816.25 and falls from about 150 at 1914.25 to 16 at 1915.5: the
selection's edges. 84 680 rows in 1820–1910 (the fit's range); 90 120 in
1816–1914. The sidebands end about 1 MeV/c² inside the edges: a sideband
moved outward counts too little background.

### 1.2 Opening, question, answer, handover

- **Opening object (slide 4):** the same peak in the first 100 candidates
  (57 in the window where 40.8 are expected: 1.7) and in all 91 583 (55 112
  against 33 377: 80).
- **The question, in the notes only** (`**Ask:**` on slide 4): when is a
  bump a signal?
- **Answer slide (53):** a bump is a signal when (1) its count stands far
  above what the background alone gives, the number of places looked at
  counted; here one window, because the D⁰ mass is known (100 rows: 1.7
  with the background's own ±; all rows: 80); (2)
  the procedure and its pass marks were fixed before the result was seen;
  (3) the same procedure returns a known answer (20 000 planted,
  19 809 ± 273 found); (4) a second analysis agrees or the difference is
  understood (20 993 ± 276 against 21 735 ± 309). The result as written:
  N_sig = 21 000 ± 280 (stat) ± 900 (method); m = 1864.472 ± 0.096 MeV/c²
  (stat), 0.37 below the world average.
- **Exit object:** a test with a known answer and a second analysis: the
  last two lines of the Answer slide.
- **Receives** (re-derived here; four recalls, the limit for P11): √n on a
  count (slide 8, the bridge); the Gaussian (slide 16); χ² made small by
  walking downhill (slide 28, with its one step on slide 29); twenty looks
  (slide 39).
- **Hands on:** a procedure fixed before the result is seen (P14);
  signal and background in a window (P13, P14); the known-answer test and
  the independent analysis (P12). P12 receives no fixed procedure
  (cross-course fix 7c). P11 draws no 2 × 2 table of truth against
  decision and is not a step of that thread, which runs P8 → P13 → P14
  (cross-course fix 1).
- **Bridge slide:** 8, "A Count per Bin and Its **√n**".
- **Links in words, notes only.** Data-set slide 3: "**Say:** a count with
  its √n, the Gaussian, χ² and the walk downhill are each worked again
  today, on this file; new are the background under a peak and the checks
  that come before a claim." Answer slide 53: "**Say:** a test with a known
  answer and a second analysis are what a project needs built in, and one
  command can rebuild a result and run its tests." Both lines name the
  notion and no week (design 3.1 item 4).
- **Lecture page** (`lectures/workbook/docs/lectures/lecture_11.md`),
  lectures by title as links, the notion in brackets, no week numbers
  (cross-course fix 10): "Uses: [Data Visualisation](lecture_7.md) (a
  histogram, a logarithmic axis); [Describing Data and
  Probability](lecture_8.md) (twenty looks); [Uncertainty of a
  Measurement](lecture_9.md) (√n, the Gaussian, z, statistical against
  systematic); [Fitting by Gradient Descent](lecture_10.md) (the miss, the
  pull, χ², the walk downhill, Δχ² = 1)." "Used later in: [Reproducible
  Workflows and Tests](lecture_12.md) (a known-answer test, a second
  analysis); [From a Laptop to the Grid](lecture_13.md) (signal and
  background after a trigger cut); [Machine Learning: from a Threshold to
  a Language Model](lecture_14.md) (two classes in one column; checks
  fixed before the result)." Link targets follow the manifest on the build
  day.
- **Business School block:** part 2 (slides 37–54) stands alone after a
  lead-in of six slides: 3 (the data), 4 (the opening), 10 (window and
  sidebands), 17 (significance), 19 (the tail area) and 30 (the fitted
  model and its pulls), about 13.5 min as written (the plan's B9 takes the
  review half). Three recall lines inside part 2 carry the rest: the tail
  area beyond 3 on slide 39, the pull on slide 46, χ² against the degrees
  of freedom on slide 48. Part 1 is the physics-specific part.

## 2. The main path, slide by slide

52 slides, 114.5 min on the course's timing convention (section 8). Every card is `card card-primary` with a
padding class; captions are one `note-text` line; no emoji; no library call;
no Python on the main path (style guide, "Mathematics": this deck is not
about code); no slide over 25 words of prose (tables, formulas and numbers do not count).
Corner tags as design 6.1. "FS" = `FormulaSteps`, one step per click, the
changed part in the accent. "Quick check:", "Machine check:" and "CERN:"
before a title are corner tags, not part of the title. Division follows D9: a
stacked fraction in a defining step, ÷ in running arithmetic. The letter z
stands only for a distance counted in uncertainties: the significance of a
yield (17), the pull of a bin (27), a value against a reference (32); the
peak's own widths are written out as (m − μ) ÷ σ, with the recall line
"(m − μ) ÷ σ: the distance from the centre in widths" on slides 16 and 26,
which ties the expression to the z with which P9 builds the Gaussian; on a
slide it is not called z. On slides z is
written as a number ("z = 1.7"); "1.7 sigma" is spoken. Where a result is
stated (slides 31, 32, 53) its ± has two significant digits, the registry's
rule; tables that compare variants and demo readouts keep the fit's digits
(20 993 ± 276), so a difference can be recomputed from them. The captions
and recall lines below are content, not final wording: where a caption and
a recall line together pass 25 words, the recall line moves into the note.

### Opening (6 min)

**1.** Cover · `layout: cover` · NEW · (~0.5 min)
- Title from the manifest; aim in words.
- Note: **Say:** one file of LHCb, one peak; first how much of it is signal
  and how sure that is, then how a collaboration checks such a number
  before it is published.

**2.** Quote · `layout: quote` · reuse L14 slide 2 · (~0.5 min)
- "The first principle is that you must not fool yourself, and you are the
  easiest person to **fool**." Richard Feynman, Caltech commencement
  address, 1974 (*verify* wording and punctuation).

**3.** `# The Data: K⁻π⁺ Pairs from **LHCb**` · default, `<DataCard>` · adapt
L09 slide of the same title · (~3 min)
- The five rows of 1.1 and the row `1880.649,3000.9534,0.00041271152,1299.1675`.
- Note: **Say:** LHCb is one of the four large detectors of the LHC. Each
  row is a kaon and a pion found together in one collision; `M` is the mass
  of the pair, computed from their momenta. Today only `M` is used. The
  handover line of 1.2. **If asked:** `-100.0` in `TAU` marks 49 rows without a
  valid decay time; `IPCHI2` says how well the pair points back to the
  collision.

**4.** `# The Peak in 100 Candidates and in All **91 583**` · `class: fill` ·
NEW figure `viz_signal_opening.svg` · (~2 min)
- Two panels, mass of the pair (MeV/c²) against candidates per bin, each
  bar ± √n: the first 100 rows in 14 bins of 8 MeV/c² from 1808 (1, 4, 9,
  6, 4, 9, 16, 10, 12, 5, 10, 5, 7, 2); all rows in bins of 2 MeV/c². The
  window as an accent band, the sidebands as `--dim` bands. Panel labels:
  "first 100 candidates" and "all 91 583".
- `note-text`: 100 candidates: 57 in the window, 40.8 expected · all
  91 583: 55 112, 33 377 expected.
- Note: **Ask:** when is a bump a signal? Leave it open. **Say:** the left
  panel is the first 100 rows of the file on the right. Whether 57 against
  40.8 is a peak is what the first part answers with a number.

### A Signal on a Background (62.5 min)

**5.** `# A Signal on a **Background**` · `layout: section` · (~0.5 min)
- One line: "A peak is counted above what would be there without it."

**6.** `# The Mass of a Kaon–Pion **Pair**` · `grid-side`, NEW diagram
`viz_signal_candidate.svg` (diagram variant) · NEW · (~2 min)
- Diagram: a collision point; a D⁰ that flies a few millimetres and decays
  into K⁻ and π⁺; beside it two tracks from the collision point itself.
- Table: candidate: a pair that passed the selection · signal: pairs from a
  D⁰, *m* near 1865 MeV/c² · background: other pairs, any *m*.
- Symbol card: "*m*: the mass of the pair, computed from the two momenta."
- Note: **Say:** a D⁰ is a particle of a charm quark and an up antiquark;
  it lives 0.4 ps and is seen only through what it decays into. From one
  row nobody can tell signal from background: only the counts can.
  **If asked:** the expression with energies and momenta is in For the
  Curious; MeV/c² is the unit of mass, 1865 MeV/c² is about twice a proton.

**7.** `# The Masses Kept by the **Selection**` · `class: fill` · NEW figure
`viz_signal_range.svg` · (~1.5 min)
- All 91 583 masses in bins of 1 MeV/c² from 1800 to 1930; under it a strip
  over the file's whole range, 1760–2460, with the two far rows marked.
- `note-text`: 91 244 rows in 1815–1915 MeV/c² · 339 outside · two rows at
  1766.2 and 2453.7.
- Note: **Say:** whoever made the file kept pairs between about 1815 and
  1915; what lies outside is not in the file, so nothing can be said about
  it. Two rows set the file's minimum and maximum. **If asked:** nobody
  documented the two rows; they are left out by the range, and the range is
  stated.

**8.** `# A Count per Bin and Its **√n**` · `grid-side`, explainer drawing
"error bar and √n" with this deck's numbers (`viz_signal_sqrtn.svg`) ·
adapt L07 "An Error Bar on a Count: ± √n" (recall 1; the bridge) ·
(~2 min)
- Left card: first 1500 rows, bin 1860–1862 MeV/c²: *n* = 64, √64 = 8.0 ·
  the same bin in the file's 61 blocks of 1500 rows: mean 56.1,
  √56.1 = 7.5 · 40 of the 61 counts within 56.1 ± 7.5.
- Right: the 61 counts as dots (40 to 69), a band 56.1 ± 7.5 about their
  mean, the first block's 64 marked.
- Note: **Say:** a count repeats only within about its root. The file holds
  the same measurement 61 times, so the claim can be counted: the mean is
  56.1, and 40 of the 61 counts, two in three, lie within one root of it.
  With one block alone, 64 ± 8 is what is known. **If asked:** the 61
  counts scatter by 6.8; the first block's 64 lies just above the band,
  which ends at 63.6.

**9.** `# Each Bin Has Its Own **σ_i**` · default · NEW · (~2 min)
- Recall line: "σ_i: the uncertainty of point *i*; for a count, √n_i."
- FS: `σ_i = √n_i` → `= √3746` → `= 61.2`.
- Table, all rows, bins of 2 MeV/c²: 1820–1822: 1443 ± 38.0 (2.6%) ·
  1862–1864: 3746 ± 61.2 (1.6%) · 1908–1910: 1310 ± 36.2 (2.8%).
- Note: **Say:** a tall bin has a longer bar and a smaller relative one.
  From here on every point carries a bar of its own length.

**10.** `# The Signal Window and Two **Sidebands**` · `class: fill` · NEW
figure `viz_signal_regions.svg` · (~2 min)
- All rows in bins of 2 MeV/c²; window 1841–1889 (48 MeV/c² wide) in the
  accent; sidebands 1816–1836 and 1894–1914 (20 each) in `--dim`; the two
  gaps unshaded.
- `note-text`: window: where a D⁰ can be · sidebands: background only · the
  gaps hold the peak's tails and are not counted.
- Note: **Say:** the idea of the whole first part: count where the signal
  can be, and estimate from both sides what would be there without it.
  **If asked:** the sidebands sit equally far from 1865 on both sides, so a
  background that falls along a straight line is averaged correctly.

**11.** `# Window and Sidebands Counted in the First 100 **Candidates**` ·
default · NEW · (~1.5 min)
- Table: lower sideband 17 · window 57 · upper sideband 17 · gaps and edges
  9 · total 100.
- Note: **Say:** the small case first: 100 rows can be counted by hand.
  **Ask:** with no D⁰ at all, how many of the 57 would be there?

**12.** `# The Background Expected in the **Window**` · default · NEW ·
(~2 min)
- Symbol card: "N_bkg: the background expected in the window."
- FS: `N_bkg = (17 + 17) × \frac{48}{40}` → `= 34 × 1.2` → `= 40.8`.
- `note-text`: the sidebands are 40 MeV/c² wide together, the window 48.
- Note: **Say:** 34 background rows in 40 MeV/c² is 0.85 per MeV/c²; the
  window is 48 wide. Nobody counted 40.8 rows: it is an expectation, and it
  rests on 34 rows.

**13.** `# The Yield: Seen Minus **Expected**` · default · NEW · (~2 min)
- Symbol card: "N_sig: the yield, the number of signal candidates."
- FS: `N_sig = n − N_bkg` → `= 57 − 40.8` → `= 16.2`.
- Note: **Say:** *n* is the count in the window. 16 of the first 100 rows
  are D⁰ decays, by this count; which 16 nobody can say.

**14.** `# Quick check: The Yield from the First 200 **Candidates**` ·
`<QuickCheck>` · NEW · (~1 min)
- Task: "First 200 rows: 120 in the window, 33 and 28 in the sidebands.
  N_bkg and N_sig." Answer: 61 × 1.2 = 73.2; 120 − 73.2 = 46.8.

**15.** `# The Yield as Candidates Are **Added**` · `class: demo` · NEW
component `CandidateCount` (`:show-z="false"`) · (~4 min: four presses)
- Opening state: N = 100: seen 57, expected 40.8, N_sig = 16.2.
- Note: **Do:** "another 100 rows" twice: seen 63, 62; expected 32.4,
  37.2; N_sig = 30.6, 24.8. "All 915 blocks": the strip of 915 yields,
  from −9.4 to 58.8, two in three between 13.8 and 33.8. Then "all":
  55 112 seen, 33 376.8 expected, N_sig = 21 735. **Say:** the yield of
  100 rows repeats within about ± 10, and so does
  the expected background, which rests on some 30 sideband rows; the first
  100 rows are on the low side. With all rows the yield is 21 735, 23.7%
  of the file. **If asked:** 12 of the 915 blocks give a yield below zero;
  the rule that gives the ± of a yield from its counts is in For the
  Curious, and the switch "±" shows it here.

**16.** `# Background Alone, Counted 305 **Times**` · `grid-side`, explainer
drawing "the Gaussian and its areas" (`viz_signal_bkg_only.svg`) · NEW
(recall 2) · (~2.5 min)
- Recall line: "(m − μ) ÷ σ: the distance from the centre in widths."
- Figure: the count in the upper sideband (1894–1914 MeV/c², no D⁰ there)
  in each of the file's 305 blocks of 300 rows, as a histogram; over it the
  Gaussian with μ = 43.6 and σ = √43.6 = 6.6, marks at μ ± σ. Real counts:
  no label "simulated".
- Card: mean 43.6 · scatter 6.4 · √43.6 = 6.6 · 211 of 305 within
  43.6 ± 6.6 (Gaussian: 68.3%) · from 24 to 58.
- `note-text`: the window with background alone: 40.8 expected,
  √40.8 = 6.4.
- Note: **Say:** a region with no D⁰, counted 305 times. The counts scatter
  by about their root, and their histogram follows the Gaussian, with
  centre μ and width σ; here the value on the axis is a count, and
  (count − μ) ÷ σ is its distance from the centre in widths. The heights
  at one, two and three widths from the centre are 0.61, 0.14 and 0.011 of the top. A window holding only
  background would do the same about 40.8, with a width of 6.4. The first
  100 rows gave 57. **If asked:** why one sideband and blocks of 300: in
  blocks of a fixed number of rows, a region that holds a large share of
  them scatters by less than its root (both sidebands in blocks of 100:
  mean 30.4, scatter 4.8, √30.4 = 5.5); the upper sideband holds 15% of
  the rows.

**17.** `# Significance: the Excess in Units of **Scatter**` ·
default · NEW · (~2.5 min)
- Recall line: "z: a distance counted in uncertainties, (value − reference)
  ÷ uncertainty."
- Table: the count in the window scatters by √40.8 = 6.4, the expected
  background by 7.0, their difference by √(40.8 + 7.0²) = 9.5.
- FS: `z = \frac{n − N_bkg}{\sqrt{N_bkg + (its ±)^2}}` →
  `= \frac{57 − 40.8}{\sqrt{40.8 + 7.0^2}}` → `= \frac{16.2}{9.5}` → `= 1.7`.
- Before it a slide for the ± of N_bkg, after it the check on a window with
  no D⁰: section 14, slides 17 and 19 of the deck.

**18.** `# Significance as Candidates Are **Added**` · `class: demo` ·
`CandidateCount` (`:show-z="true"`) · (~3 min: three presses)
- Opening state: N = 100: 57, 40.8 ± 7.0, z = 1.7.
- Note: **Do:** 1500: 10.0. All: 80. "All 915 blocks": the strip of 915
  values of z. **Say:** z grows about as √N: 10.0 × √(91 583 ÷ 1500) =
  10.0 × 7.8 = 78, against 80. Of the file's 915 blocks of 100 rows, two
  in three give between 1.4 and 4.1; the median is 2.7. (200 rows give
  3.7.)

**19.** `# The Tail Area Beyond **z**` · `class: fill` · explainer drawing "a
tail area" (`viz_signal_tail.svg`) · NEW · (~1 min)
- The Gaussian of the difference seen − expected with background alone
  (centre 0, width 9.5, the scatter of n − N_bkg of the slide on z) with
  the area from 57 − 40.8 = 16.2 upward shaded; a second axis in
  z = (n − N_bkg) ÷ 9.5.
- `note-text`: tail area: with background alone, the share of differences
  at z or beyond; the p-value, *p*.
- Note: **Say:** the question behind every significance: if only
  background were there, how often would the count stand this far above
  the expectation, or further?

**20.** `# Tail Areas from the Areas Within **± z**` · default · NEW ·
(~2 min)
- FS: `p = \frac{1 − 0.683}{2}` → `= 0.16 for z = 1`; then
  `\frac{1 − 0.954}{2} = 0.023 for z = 2`; then
  `\frac{1 − 0.9973}{2} = 0.0013 for z = 3`.
- Note: **Say:** 68.3% of a Gaussian lies within one width; the rest is
  split between two tails, and an excess asks about the upper one only.

**21.** `# Tail Areas for z from 1 to **5**` · `class: demo` · `GaussianAreas`
(`mode="tail"`, the component of P9) · (~3 min: three presses)
- Opening state: seen − expected with background alone, centre 0, width
  9.5, z = 1.7 (the excess 57 − 40.8 = 16.2): *p* = 0.044, 1 in 23.
- Recall line: "logarithmic axis: each mark ten times the one below."
- Note: **Do:** z = 3: 0.0013 (1 in 741), slide 20's value. Press
  "logarithmic axis", then z = 5: 2.9 × 10⁻⁷, 1 in 3.5 million. **Say:**
  from 3 to 5 the tail falls by a factor of about 4700. **If asked:** z = 1
  and 2 give 0.16 (1 in 6) and 0.023 (1 in 44), slide 20's numbers.

**22.** `# Evidence at z = 3, Observation at z = **5**` · default · NEW ·
(~1.5 min)
- Table: z ≥ 3, *p* ≤ 0.0013: "evidence" · z ≥ 5, *p* ≤ 2.9 × 10⁻⁷:
  "observation" · this file: 100 rows 1.7, 200 rows 3.7, all rows 80.
- Note: **Say:** 3 and 5 are conventions of particle physics. Why 5 and
  not 3: many places are looked at, and not every effect is in the ±; both
  come in the second part. **If asked:** other fields use *p* < 0.05, about
  z = 1.6 on one side.

**23.** `# A Count of 240 Where 200 Are **Expected**` · `<QuickCheck>` ·
NEW · (~1 min)
- Task: a window of 240 candidates, sidebands of the same total width with
  200: z and the tail area. Answer: 40 ÷ √(200 + 200) = 2.0; *p* = 0.023,
  1 in 44.

**24.** `# A Model in Two Parts: a Line and a **Gaussian**` · `class: fill` ·
explainer drawing "fit components" (`viz_signal_components_1…3.svg`, three
states on clicks) · adapt L09 "A Second Example: the D⁰ Meson at LHCb" ·
(~2 min)
- State 1: the 45 bins of 2 MeV/c², 1820–1910, each ± √n. State 2: the
  background line. State 3: the Gaussian on top, the sum drawn through the
  points.
- `note-text`: expected count in a bin = background there + peak there.
- Note: **Say:** counting gives a yield, not where the peak sits, how wide
  it is, or whether the shape is right. For those the histogram needs a
  model: a curve with a few numbers to set. The numbers on the next three
  slides are the ones the fit arrives at.

**25.** `# The Background Part: a Straight **Line**` · default · NEW ·
(~2 min)
- Recall line: "*a*: the slope; *b*: the constant term, here the level at
  1865 MeV/c²."
- FS: `a (m − 1865) + b` → `= −1.51 × (1863 − 1865) + 1414.1` →
  `= 3.0 + 1414.1` → `= 1417.1 candidates`.
- Note: **Say:** the slope is in candidates per bin per MeV/c²: the
  background falls by 1.5 from one MeV/c² to the next. The line is measured
  from 1865 so that *b* is the level under the peak.

**26.** `# The Peak Part: a Gaussian Around **μ**` · default · NEW ·
(~2.5 min)
- Recall lines: "μ: the centre of a model, here the Gaussian's; σ: its
  width, here not an uncertainty" · "(m − μ) ÷ σ: the distance from the
  centre in widths."
- FS: `\frac{height}{top} = e^{−\frac{1}{2}\left(\frac{m − μ}{σ}\right)^2}` →
  `\frac{1863 − 1864.47}{7.65} = −0.19` →
  `e^{−\frac{1}{2} × (−0.19)^2} = 0.982` → `0.982 × 2191 = 2150.7 candidates`.
- `note-text`: one, two, three widths from the centre: 0.61, 0.14, 0.011
  of the top · top: 2191 candidates per bin, the height at which the
  peak's 45 bars add up to N_sig = 20 993.
- Note: **Say:** the bin at 1863 sits a fifth of a width below the centre,
  so the peak there is at 98% of its top. The model's third number is the
  yield, not the top: the top is the height at which all the peak's bars
  together are N_sig. **If asked:** the top from the yield in one
  expression is in For the Curious. (2150.7 is from the unrounded 0.98163
  and 2190.9; the script prints the steps so that they agree on the slide.)

**27.** `# Model, Miss and Pull in One **Bin**` · default, explainer drawing
"miss and pull" beside the table · adapt L07 "A Pull: (Count − Fit) ÷ Error
Bar" · (~2 min)
- Table, bin 1862–1864: background 1417.1 · peak 2150.7 · model 3567.8 ·
  counted 3746 · miss *d_i* = +178.2 · σ_i = 61.2 · pull
  *z_i* = +178.2 ÷ 61.2 = +2.91.
- Note: **Say:** the miss is data minus model; the pull is the miss in
  units of the bin's own bar. This bin has the largest pull of the 45.

**28.** `# χ² of the Model with Five **Parameters**` · default · adapt L07
"The Fitted Curve: the Smallest χ²" (recall 3) · (~2 min)
- Recall line: "χ²: the squared pulls added over all bins."
- FS: `χ² = Σ z_i²` → `= (−0.99)² + … + 2.91² + … + (−1.04)²` →
  `= 53.4 over 45 bins`.
- Table: N_sig, μ, σ, *a*, *b* · a trial with μ = 1855, σ = 12: χ² =
  11 589.
- Note: **Say:** the fit looks for the five numbers with the smallest χ².
  No formula gives them: the model is not a straight line in μ and σ. So
  the minimum is found by walking downhill, one step on the next slide.
  (The trial keeps the other three numbers at their fitted values.)

**29.** `# One Step Downhill in μ and **σ**` · `grid-side`, NEW figure
`viz_signal_valley.svg` (χ² over μ and σ as contour lines at 100, 1000,
10 000; the start, the first three steps and the bottom marked) · adapt
L09 "Gradient Descent on the D⁰ Peak" (recall 3, its step) · (~2 min)
- Recall line: "each step: μ ← μ − η × (slope of χ² in μ), the same for σ;
  η: the step size, here 0.001; ← is read 'becomes'."
- FS: `μ ← 1855 − 0.001 × (−1591)` → `= 1856.6` →
  `σ ← 12 − 0.001 × 996 = 11.0` → `χ²: 11 589 → 8219`.
- `note-text`: after 2, 3, 10 and 100 steps: χ² = 5502, 3498, 144, 53.4.
- Note: **Say:** the slope says which way χ² rises; each number moves
  against its slope by a small step. χ² falls in μ towards larger masses,
  so μ grows; it rises with σ, so σ shrinks. After 100 steps the walk
  stands at μ = 1864.47, σ = 7.65, χ² = 53.4. **If asked:** the walk as a
  demo, with other starts and step sizes, is in For the Curious: a start at
  (1830, 12) ends on the line alone, χ² = 10 453, so the starting values
  matter.

**30.** `# The Fitted Model and Its **Pulls**` · `class: demo` · NEW component
`PeakFit` · (~3 min: three presses)
- Opening state: the best fit: N_sig = 20 993 ± 276, μ = 1864.472 ± 0.096,
  σ = 7.645 ± 0.099 MeV/c², χ² = 53.4 for 40 degrees of freedom; pulls: 25 of
  45 within ± 1, 42 within ± 2.
- Note: **Do:** drag μ to 1869.5: the pulls run from −17.6 to +14.3, χ² =
  2775. "Best fit". Then "Gaussian only": σ = 33.3, χ² = 4368 for 42, pulls
  from −12 to +23, "yield" 97 599.
  **Say:** 45 bins minus 5 fitted numbers leave 40 degrees of freedom; a
  model that fits gives a χ² near that. Without a background the Gaussian
  widens to cover it and reports more signal than the range has rows:
  84 680. **If asked:** 53.4 for 40 is on the high side (a chance of 8%);
  a peak with two widths fits better (For the Curious).

**31.** `# The Fitted Numbers and Their **±**` · default · NEW · (~1.5 min)
- Table: N_sig 20 990 ± 280 · μ 1 864.472 ± 0.096 MeV/c² · σ 7.645 ± 0.099
  MeV/c² · *b* 1 414.1 ± 7.7 · *a* −1.51 ± 0.22 (one column of values that
  mixes four- and five-digit numbers, so each has the thin space, style
  guide 5).
- Recall line: "±: how far a number moves, the other four refitted, before
  χ² rises by 1."
- Check, on the slide: "μ + 0.096, the other four refitted: χ² 53.4 →
  54.4."
- Note: **Say:** the ± of a fitted number is read off the valley: the
  distance at which χ² has risen by 1, with the other numbers free to
  follow. The count gave 21 740: the two yields are compared in the second
  part.

**32.** `# The Fitted Mass Against the World **Average**` · default · adapt
L14 "Why 3.4σ Is Not a Discovery" · (~2.5 min)
- Recall line: "| |: the size of a number, its sign dropped; σ₁, σ₂: two
  independent uncertainties, added in squares."
- FS: `|m of the fit − m of the reference|` →
  `= |1864.472 − 1864.84| = 0.368` →
  `\sqrt{σ_1^2 + σ_2^2} = \sqrt{0.096^2 + 0.04^2} = 0.104` →
  `z = \frac{0.368}{0.104}` → `= 3.5, the fitted mass below`.
- `note-text`: world average 1864.84 ± 0.04 MeV/c² (Particle Data Group,
  2026) · the ± 0.096 is statistical · a momentum scale 0.023% low moves
  the peak by 0.37 MeV/c².
- Note: **Say:** the mass comes from measured momenta. If the detector
  reads every momentum 0.023% too low, two parts in ten thousand, the
  peak moves by the whole difference. Setting a scale against a known
  value is calibration; this file comes without one, so the result reads
  value ± statistical, the systematic part unknown. **If asked:** the file
  is for teaching; LHCb's published masses carry a calibrated scale.

**33.** Moved to For the Curious 10 (cross-course fix 9) · 0 min.

**34.** `# Quick check: The Pull of a Bin with 1600 **Candidates**` ·
`<QuickCheck>` · NEW · (~1 min)
- Task: "A bin holds 1600 candidates; the model says 1520. The pull, and
  what the bin adds to χ²." Answer: σ_i = √1600 = 40; 80 ÷ 40 = +2.0; 4.0.

**35.** `# Machine check: The Machine's Fit of the **Peak**` ·
`<MachineCheck>` · NEW · (~2.5 min)
- The two-row table "By hand | The machine": asked "Fit the D0 mass peak in
  D0_KPi.csv."; the tool, the date, whether code ran; the mass, the width
  and the yield it gave beside 1864.472 ± 0.096, 7.645 ± 0.099, 20 993 ± 276.
- The real run's histogram as a figure if it made one.
- Note: per section 5. **Say:** the answer comes with code and a plot. What
  is checked is on the next slide, and none of it needs the machine.

**36.** `# Machine check: Four Checks of the Machine's **Fit**` ·
`<MachineCheck part="check">` · NEW · (~2.5 min)
- Table: the range: minimum and maximum of `M`, 1766.2 and 2453.7; ten
  bins over them are 68.7 MeV/c² wide and three hold all rows but one
  (14 575, 69 648, 7359) · the sidebands: 27 814 rows, so 33 377 background
  rows under the peak · the pulls: χ² for the degrees of freedom · the
  mass against 1864.84 ± 0.04 MeV/c².
- Note: **Say:** each check is one number that was on a slide today. The
  same prompt written as a specification (range, bins, model, what to
  report) is on the lecture page with its answer.

### How a Collaboration Checks a Result (46 min)

**37.** `# How a Collaboration **Checks** a Result` · `layout: section` ·
(~0.5 min)
- One line: "The procedure is fixed before the result is seen, and people
  who did not produce it repeat it."

**38.** `# Histograms of Background Only, Drawn **Again**` · `class: demo` ·
NEW component `BumpHunt` · (~4 min: four presses)
- Opening state: one simulated histogram of 45 bins with no peak (the
  fitted line: 1480 candidates per bin at 1821, 1348 at 1909), the bin with
  the largest excess marked with its z.
- Note: **Do:** "new data" three times, reading the largest z aloud (seed
  45: 1.1, 1.7, 2.2). Then "100 draws": some bin above 2 in
  about 65 of 100, above 3 in about 6. **Say:** there is no signal in any
  of these. With 45 bins to look at, a bin two roots high is the normal
  case. (Seeded counts: *to compute* by the component; seed 45 gave 60 and
  5; 10 000 draws gave 65.8% and 6.8%.)

**39.** `# The Chance That Some Bin of 45 Is Above **3**` · default · adapt
L14 "The Chance of a False Alarm in Twenty Looks" (recall 4) · (~3 min)
- Recall line: "tail area beyond z = 3: 0.00135, the Gaussian's share more
  than three widths above its centre."
- FS: `one bin above 3: p = 0.00135` → `one bin not above: 0.99865` →
  `all 45 not above: 0.99865⁴⁵ = 0.941` → `at least one above:
  1 − 0.941 = 0.059`.
- `note-text`: for z above 2: 1 − 0.97725⁴⁵ = 0.64 · the look-elsewhere
  effect · local: one bin; global: any bin.
- Note: **Say:** independent chances multiply. A local 3 in 45 bins is a
  1-in-17 event, not 1 in 741. Twenty looks at a 5% chance give the same
  0.64. The D⁰ window was one look: its mass was known before the file was
  opened. **If asked:** the demo's 6.8% against 5.9%: counts are not
  exactly Gaussian, the upper tail is a little heavier.

**40.** `# The 750 GeV Excess, December 2015 to August **2016**` · default ·
adapt L14 "A Bump at 750 GeV" · (~2 min)
- Table "| ATLAS | CMS": local: 3.9 | 3.4 · global: 2.1 | 1.6 · data: 2015
  | 2012 and 2015 · August 2016, four to five times the data: no excess |
  no excess.
- `note-text`: pairs of photons with a mass near 750 GeV · JHEP 09 (2016)
  001 · Phys. Rev. Lett. 117, 051802.
- Note: **Say:** both experiments saw more photon pairs than expected near
  the same mass, and both gave the global number with the local one. With
  the 2016 data the excess disappeared. **If asked:** CMS went from 3.3 to
  12.9 fb⁻¹ at 13 TeV (arXiv:1609.02507, opened); ATLAS from 3.2 to 15.4
  (*verify*: ATLAS-CONF-2016-059), and saw no excess in 36.7 fb⁻¹
  (arXiv:1707.04147, opened). First shown on 15 December 2015 with local
  3.6 and 2.6 (*verify*); the table's numbers are the published analyses
  (opened).

**41.** `# Quick check: Local and Global **Significance**` · `<QuickCheck>` ·
NEW · (~1 min)
- Task: "ATLAS, 2015: 3.9 at one mass, 2.1 counting every mass and width
  searched. The two tail areas, as 1 in …" Answer: 1 in 20 800 and 1 in
  56.

**42.** `# The Fitted Mass Under 120 Selections of **Rows**` · `class: fill` ·
figure `viz_signal_selections.svg`, regenerated from
`viz_concepts_selections.svg` · adapt L14 "120 Ways to Select Rows" ·
(~2.5 min)
- The 120 fitted masses, sorted, each with its own ±; the mass with no cut
  marked; a line at 1864.84 with its ± 0.04 as a band.
- `note-text`: cut: a threshold on a column · 6 on `PT` × 5 on `IPCHI2` × 4
  on `TAU` = 120 · masses from 1864.22 to 1864.65 MeV/c², each ± 0.08 to
  0.17.
- Note: **Say:** each cut can be defended afterwards. Read each mass with
  its own bar: 70 of the 120 lie within one of their own ± of the mass
  with no cut, 1864.47, and 116 within two. Against the world average the
  same 120 results stand between 5.5 and 1.2 standard errors below it. Who
  chooses the cuts after seeing this figure chooses which of the two is
  reported. **If asked:** the lowest and the highest are 0.44 apart, with
  ± 0.11 and ± 0.15; the selections share rows, so this figure cannot say
  whether a cut moves the mass. Twenty groups of rows drawn by lot, which
  share none, are in For the Curious. (The 49 rows with `-100.0` in `TAU` are
  left out of all 120; with no cut that leaves 91 534 rows and
  1864.474 ± 0.096.)

**43.** Moved to For the Curious 11 (cross-course fix 9) · 0 min.

**44.** `# What Is Fixed Before the Window Is **Opened**` · default · adapt
L14 "Decide Before You Look" · (~2 min)
- Table "Fixed | Here": the rows: all, no cut · the window and sidebands:
  1841–1889; 1816–1836, 1894–1914 · the model and range: Gaussian on a
  line, 1820–1910, bins of 2 MeV/c² · the checks and their pass marks:
  three, fixed with the room two slides on.
- `note-text`: blinding: the signal window stays covered until all four
  are written down and reviewed.
- Note: **Say:** the choice of cuts on the last slide, and of when to stop
  adding rows, is taken away by writing it down first. LHC analyses that search for something new do
  this as a rule. Today's file was not blinded: its peak was on the fourth
  slide. **If asked:** medicine does the same: a trial is registered with
  what it will measure before the first patient.

**45.** `# The Review Chain of an LHC **Result**` · default · adapt L14 "A
Result at an LHC Experiment" · (~2 min)
- `class: fill`, a scripted diagram at the card's text size
  (`viz_p11_review_chain.svg`), five rows from the top, each with who and
  what is read or checked: analysis note (written by the analysts; every
  selection, fit, check and number; the code) → working group (colleagues
  on the same topic; the method, in talks, step by step) → reviewers
  (members outside the analysis; the note, line by line; more checks asked
  for) → whole collaboration (every member may comment; the result and the
  text of the paper) → journal referees (physicists chosen by the journal;
  the paper, before it is published). A dashed line after the reviewers:
  the window is opened once the method is accepted.
- `note-text`: analysis note: every selection, fit, check and number of a
  result, with its code.
- Note: **Say:** the reviewers are a few members who did not do the
  analysis. Then every member may comment; the journal's referees come
  last. From the first note to the paper: many months, often more than a
  year. The boxes carry descriptions, not any collaboration's own names
  for its stages; those are named only after they are checked on each
  collaboration's public pages (section 11).

**46.** `# Two Halves of the File, the Pass Marks Fixed **First**` ·
`class: room` · NEW · (~7 min)
- Three-step diagram: (1) the room fixes three checks of the two halves
  and their pass marks, on the board; (2) the fit of slide 44 on rows 1 to
  45 791 and on rows 45 792 to 91 583; (3) the envelope is opened and each
  mark is read.
- Card: shown so far: all rows, N_sig = 20 993 ± 276, μ = 1864.472 ± 0.096
  MeV/c² · not shown: either half alone.
- `note-text`: cross-check: the result repeated with one choice changed,
  here the rows · pull: (count − model) ÷ √count.
- Note: **Do:** hand the envelope to a student before step 1. Suggested
  pass marks: the two yields within two standard errors of their
  difference; the two masses likewise; at least 40 of 45 pulls within ± 2
  in each half. Write the room's choices as they say them; the envelope
  stays closed until all three are on the board. **Say:** the same
  procedure on two sets of rows that share none: a split-half check. The
  sum of the two yields is known from the fit of all rows; how the halves
  differ is on no slide, and the marks are on the differences. The ± of a
  difference, the first half's yield against the second's (the masses
  likewise): the two ± added in squares, √(194² + 195²) = 275. **If asked:** this is not
  blinding, the room has seen every row; blinding needs rows nobody has
  looked at, which the seminar's file is.

**47.** `# The Two Halves **Opened**` · `class: fill` · NEW figure
`viz_signal_halves_1…2.svg` (two states on a click) · (~2 min)
- State 1: the two halves' histograms, 45 bins each, ± √n, no curve; the
  three pass marks listed with empty results. State 2: both fits drawn and
  the results filled in. Fitted values only: first half N_sig =
  10 532 ± 194, μ = 1864.51 ± 0.14 MeV/c², 45 of 45 pulls within ± 2 ·
  second half 10 469 ± 195, 1864.43 ± 0.14, 43 of 45.
- `note-text` (state 2): yields 63 apart, ± 275: 0.2 · masses 0.08 apart,
  ± 0.19: 0.4.
- Note: **Do:** the student opens the envelope and reads the card; one
  click. Each mark is read against the board; with the suggested marks all
  three pass. **Say:** the three pass marks were on the board before
  either half's fit was shown.

**48.** `# Cross-Check: Another Range, Bin Width and Background **Shape**` ·
default, `table-compact` · NEW · (~3.5 min)
- Recall line: "degrees of freedom: bins − fitted numbers; a model that
  fits gives a χ² near them."
- Table "Variant | N_sig | μ (MeV/c²) | χ² | degrees of freedom": as fixed:
  20 993 ± 276, 1864.47, 53.4, 40 · range 1830–1900: 20 653 ± 304,
  1864.48, 43.9, 30 · bins of 3 MeV/c²: 21 017 ± 277, 1864.50, 31.1, 25 ·
  background a parabola: 19 898 ± 418, 1864.46, 43.3, 39 · peak of two
  Gaussians: 21 583 ± 358, 1864.45, 37.4, 38.
- `note-text`: the yields span 1685, six times ± 276 · the mass moves by
  0.05, half its ±.
- Note: **Say:** here the choice changed is the range, the bin width or a
  shape. The mass moves by half its ±, the yield by six times its ±: how
  much of the peak's foot is called background depends on the shapes. That
  span is a systematic uncertainty of the method: 21 000 ± 280 (stat)
  ± 900 (method). **If asked:** ± 900 is about half the span from 19 898
  to 21 735, the count's yield included.

**49.** `# Closure Test: a Generated Peak of Known **Yield**` · `class: demo` ·
NEW component `ClosureTest` · (~4 min: four presses)
- Opening state: one generated histogram, labelled "simulated": 20 000
  signal candidates from a Gaussian at 1864.47, width 7.65, on the fitted
  line; its fit drawn; planted 20 000, found 19 809 ± 273.
- `note-text`: planted 20 000 · found 19 809 ± 273 · 200 samples: mean
  20 001, 139 within one ± of 20 000.
- Note: **Do:** "another sample": 19 928 ± 274; the histogram of found
  yields gains a bar. "200 samples": mean 20 001, scatter 259, 139 of 200
  within one ± of 20 000. Switch to "Gaussian only": found 97 773; "200
  samples": mean 98 125, none within one ±. **Say:** the same code on data where the answer is
  known. The fixed procedure returns the planted yield within its ± about
  two times in three, as a ± should. The procedure without a background
  returns 98 000 where 20 000 were planted; the real file cannot show such
  a mistake by itself, because its true yield is not known. (Seeded,
  `default_rng(11)`, the 200 samples drawn in order, the first being the
  one shown: *to compute* again by the script.) **If asked:** 139 of 200
  is 70%; 68% is expected.

**50.** `# Quick check: The Closure Test's Yield Against the Planted
**Value**` · `<QuickCheck>` · NEW · (~1 min)
- Task: "Planted 20 000, found 19 809 ± 273. The distance in standard
  errors, and whether the test passes at two." Answer: −191 ÷ 273 = −0.7;
  it passes.

**51.** `# Independent Analysis: a Second Person's **Code**` · default ·
adapt L14 "Review and Repetition" · (~2.5 min)
- Table: analysis A, the fit: 20 993 ± 276 · analysis B, count and
  subtract: 21 735 ± 309 · the difference: 742, on the same rows.
- `note-text`: the same rows, so the 742 is the two methods, not scatter ·
  the ± of a counted yield: For the Curious.
- Note: **Say:** a reader of A's code can find a mistake in A's code. What
  A's method leaves out shows only when a second method is run. Here B
  counts the peak's wide foot as signal and A's single Gaussian does not;
  the two-Gaussian fit, 21 583, sits between. ATLAS and CMS go further:
  two detectors, two teams, two sets of collisions.

**52.** `# CERN: The Higgs Boson, 4 July **2012**` · default, optional
`<VideoPlayer credit="CERN">` · NEW · (~5 min: 2.5 for the slide, 2.5 for
the clip, counted)
- Table: ATLAS: local 5.9, mass 126.0 GeV · CMS: local 5.0, mass 125.3
  GeV · two detectors, two teams, announced on the same day.
- `note-text`: home.cern/science/physics/higgs-boson · arXiv:1207.7214 ·
  arXiv:1207.7235.
- Note: **Say:** each experiment had its own analyses and its own review;
  each alone reached about 5. Two independent results are what "observed"
  rests on. ATLAS gives its 5.9 also as a tail area: 1.7 × 10⁻⁹. The
  numbers are those of the two papers of that summer (arXiv:1207.7214,
  arXiv:1207.7235, opened). **If asked:** on 4 July itself the two talks
  gave 5.0 and 4.9 (*verify*); the journal is Phys. Lett. B 716, pages 1
  and 30 (*verify*, for the lecture page). The clip (the seminar of 4 July
  2012, *verify* the record and its terms) is counted in the main path;
  if its terms do not allow it, the slide drops to 2.5 min and the deck
  to 112.

**53.** `# When a Bump Is a **Signal**` · default · NEW (the Answer) ·
(~2.5 min)
- Table: 100 candidates: 57 against 40.8 · z = 1.7 with the ± of
  the background (tail area 0.044) · one window: the D⁰
  mass is known · all 91 583: 55 112 against 33 377, z = 80 ·
  N_sig = 21 000 ± 280 (stat) ± 900 (method) · *m* = 1864.472 ± 0.096
  MeV/c² (stat), 0.37 below the world average.
- Then, on a click, two lines: closure test: 20 000 planted, 19 809 ± 273
  found · second analysis: 21 735 ± 309 against 20 993 ± 276.
- Note: **Say:** the opening's two numbers, with what the lecture added: a
  tail area, the looks counted (here one), a procedure and its pass marks
  fixed first, a known answer returned, a second method. The handover line
  of 1.2.

**54.** `# **Recap**` · default · (~1.5 min)
- The table of section 6.

### Skip list (lecture page, "For the lecturer")

In this order: the clip on slide 52 (2.5 min); the second showing of
`CandidateCount`, slide 18 (3; say its numbers over slide 22's table);
slide 45, the review chain (2; say it over slide 44). Together 7.5 min.
Slides 33 and 43 of the first revision are For the Curious 10 and 11.

## 3. Mathematics: the ladders

Rungs: (1) picture or demo, (2) words, (3) symbols, one new per slide, (4)
this deck's number pushed through, (5) a check. New symbols on the main
path, the budget's four: *m* (6), N_bkg (12), N_sig (13), *p* as a tail
area (19). Recalled with one line or one recall slide: *n*, √, σ_i, ±, μ (the
centre of a model, here a Gaussian's), σ, *e*, z, *a* and *b* (the line's
slope and constant term, nothing else), *d_i*, z_i, χ², Δ, η, ←, | | (the
size of a number, its sign dropped), σ₁ and σ₂ (two independent
uncertainties, slide 32). Written as words: the
top of the peak, the bin width, degrees of freedom, significance. No *h* (a
nudge), no S, no capital Z, no σ( ), no λ, no π on the main path.

| Notion | 1 picture | 2 words | 3 symbols | 4 number | 5 check |
|--|--|--|--|--|--|
| Count and subtract | 10 | 10, 11 | 12 N_bkg, 13 N_sig | 12, 13 | 14 (quick check), 15 (demo) |
| How far a yield of 100 rows repeats | 15 (another 100 rows) | 15 | none; the two rules are For the Curious 1 | 915 yields scatter by 10.4 | For the Curious 1: 10.3 |
| Significance of a yield | 16 | 17 | 17 (z recalled) | 17 | 18 (demo; z grows as √N) |
| Tail area | 19 | 19 | 19 *p* | 20 | 21 (demo), 23 |
| Look-elsewhere | 38 (demo) | 39 | none new | 39 | 38's counter, 41 |
| A model in two parts | 24 | 24 | 25, 26 (none new) | 25–27 | 30 (demo shows 3567.8 and +2.91) |

Recalled, each on this file: √n (8, 9); the Gaussian (16, 26); pull and χ²
(27, 28); the step downhill (29); Δχ² = 1 (31); comparing two numbers and
adding in squares (32, 46); a product of independent chances (39); the logarithmic
axis (21).

The order of part 1 after the review: count (11), subtract (12, 13),
background alone and its scatter (16), z (17), tail area (19–21). Between
N_sig and z no second ± is introduced.

## 4. Demos

All on the kit of design 6.4 (`DemoFrame`, `useDemoSync`, `fmt.js`, seeded
draws); data by `src`, no constants in a component; symbol labels from
`notation.json`.

### With the room: the two halves (slides 46–47)

- Props: one envelope, sealed before the lecture; one printed card; the
  board. Listed in the lecture page's "For the lecturer" block.
- The card: "Rows 1 to 45 791. Fit: N_sig = 10 532 ± 194; μ = 1864.51 ±
  0.14 MeV/c²; σ = 7.60 ± 0.14 MeV/c²; χ² = 29.8 for 40; 45 of 45 pulls
  within ± 2. Rows 45 792 to 91 583. Fit: N_sig = 10 469 ± 195; μ =
  1864.43 ± 0.14 MeV/c²; σ = 7.70 ± 0.14 MeV/c²; χ² = 49.3 for 40; 43 of
  45 pulls within ± 2. Yields 63 apart, ± 275: 0.2. Masses 0.08 apart,
  ± 0.19: 0.4."
- Only fitted yields appear on the card and on slide 47; no counted yield
  of a half is shown anywhere. From the fit's own digits the differences
  are 62.4 ± 275.7 and 0.081 ± 0.193.
- No slide or demo before slide 47 shows a half alone: `CandidateCount`
  has no stop at 45 791. The two fitted yields add up to 21 001, against
  20 993 for all rows.
- 7 min: 1 for the set-up, 4 for the three marks, 2 for the ± of a
  difference and the reading of the card's lines against the board.

### `GaussianAreas`, tail mode (slide 21; the component is P9's)

- Added by this week: `mode="tail"`: the area from z upward shaded; axis
  "seen − expected, background alone (candidates)" with a second axis in
  z; props `mu`, `sigma`, `mark` (here 0, 9.5, 16.2: the difference
  n − N_bkg, whose scatter the 9.5 is, not the count).
- Controls: slider z (0 to 6, step 0.01); buttons 1, 2, 3, 5; "logarithmic axis"
  (the vertical axis, so the tail stays visible to z = 6); reset.
- Printed: *p* and "1 in …": 0.159 (6.3), 0.0228 (44), 0.00135 (741),
  2.87 × 10⁻⁷ (3.5 million); at the mark, z = 1.7: 0.044 (23).
- Instruction: "Set z and read the tail."
- As built: `src="p11_tail"` (centre 0, width 9.474, mark 16.2, with the
  count 57 and the expectation 40.8 it comes from, written by the data
  script; the three props are checked against the file at the slide's
  decimals). The mark's line is labelled "57 − 40.8 = 16.2"; the readout
  row is "excess at z". The label of the tail's edge moves to the left of
  its line near the right edge, the mark's label to the top when the edge
  is left of it; the logarithmic axis reaches 30 at its top, above z = 1. The tail mode is `GaussianTail.vue`, which
  `GaussianAreas` renders for `mode="tail"`; the central mode and Lecture 9
  are unchanged. The readout opens at z = 1.71.

### NEW: `CandidateCount` (slides 15, 18; priority 1)

- Draws: the mass of the first N rows, 1808–1920 MeV/c², in bars of 2
  MeV/c² (8 MeV/c² below N = 500), each ± √n; the window and the two
  sidebands as bands at their exact masses. Under the plot, on "all 915
  blocks", a strip of the 915 blocks' yields (or their z with `show-z`).
- Controls: a slider for N on a logarithmic scale with stops 100, 200, 300, 500,
  1000, 1500, 3000, 10 000, 30 000, 91 583 (no stop at half the file, D4);
  buttons 100, 200, 1500, all; "another 100 rows" (steps through the
  file's 915 blocks of 100); "all 915 blocks"; prop `show-z`; a switch "±"
  (off at the start, for For the Curious 1); reset.
- Printed: seen, expected, N_sig, and with `show-z` z: 57, 40.8, 16.2, 1.7
  (100) · 120, 73.2, 46.8, 3.7 (200) · 307, 181.2, 125.8, 6.3 (500) · 895,
  548.4, 346.6, 10.0 (1500) · 55 112, 33 376.8, 21 735, 80 (all). Blocks 2
  to 6 of 100 rows: 63, 32.4, 30.6, 3.6 · 62, 37.2, 24.8, 2.7 · 64, 33.6,
  30.4, 3.5 · 61, 37.2, 23.8, 2.6 · 59, 36.0, 23.0, 2.6. Over the 915
  blocks: expected from 18.0 to 56.4, mean 36.4, scatter 5.7; N_sig from
  −9.4 to 58.8, mean 23.7, scatter 10.4, two in three between 13.8 and
  33.8, 12 below zero; z: median 2.7, two in three between 1.4 and 4.1.
  With the switch "±": 40.8 ± 7.0, 16.2 ± 10.3 (100) · 73.2 ± 9.4,
  46.8 ± 14.4 (200) · 548.4 ± 25.7, 346.6 ± 39.4 (1500) · 33 376.8 ± 200.1,
  21 735 ± 309 (all).
- Data: `p11_candidates.json`: per stop, the counts in 112 bins of 1
  MeV/c² from 1808 (bars and regions are sums of them, so every number
  shown is the number used); for each block of 100, its three counts.
- Instruction: "Add candidates and read the yield."
- As built: the slider moves over the ten stops; "all 915 blocks" draws,
  under the first plot, a histogram of the 915 yields (or of z) with the
  middle 68% as a band and the block shown as a line. The file also holds
  each block's counts in 14 bars of 8 MeV/c² (`blocks100.bars8`), from
  which a block of 100 is drawn. N_sig of all rows prints as 21 735.2.

### NEW: `PeakFit` (slide 30; priority 1)

- Draws: the 45 bins with ± √n, the model as a curve with its background
  line dashed; below, a panel of the 45 pulls with lines at 0 and ± 2.
- Controls: sliders N_sig (0 to 30 000), μ (1850 to 1880), σ (3 to 15),
  *b* (1000 to 1800), *a* (−5 to 5); "best fit"; switch "with background /
  Gaussian only" (the second sets *a* = *b* = 0 and jumps to that model's
  own best fit); reset.
- Printed: χ² and the degrees of freedom (40, or 42); how many pulls lie
  within ± 1 and ± 2 and the largest; at the best fit N_sig ± and μ ±
  beside 1864.84 MeV/c². Best fit: 20 993 ± 276; 1864.472 ± 0.096; 7.645 ±
  0.099; 1414.1; −1.51; χ² 53.4; 25 and 42 of 45; +2.91. Gaussian only: top
  2337, μ 1863.6, σ 33.3, χ² 4368; 40 of 45 pulls beyond ± 2; −12.0 to
  +23.0; area 97 599.
- Data: `p11_peak.json` (the 45 counts, both best fits with their ±, the
  reference mass and its edition).
- Instruction: "Move a slider and watch the pulls."
- As built: in "Gaussian only" the sliders for *a* and *b* are hidden, N_sig
  runs to 120 000 and σ to 45; the readout adds "candidates in the 45
  bins: 84 680". The readout's rows: "χ², degrees of freedom" (53.4, 40),
  "pulls within ± 1, ± 2", "pulls from, to" (two decimals below 10, one
  from 10). The largest pull is marked in the pull panel, its number past
  the end of its stem with the readout's decimals; the pulls' axis reaches
  1.8 times the largest pull at least.

### NEW: `BumpHunt` (slide 38; priority 1)

- Draws: 45 bins drawn from the fitted background line (1480 to 1348 per
  bin; 63 634 in all), each ± √n, the line itself, the bin with the
  largest z marked; under the readout the label "z = (count − expected) ÷
  √expected", so that part 2 can be taught without part 1.
- Controls: "new data" (seeded); "100 draws" (a counter runs); button "the
  file" (the real 45 bins against the same line); reset.
- Printed: the largest local z of this draw; over the draws so far, in how
  many some bin was above 2 and above 3, beside the expected 0.64 and
  0.059; for "the file", 61.9 at 1863 MeV/c².
- Data: `p11_bumps.json` (the line's 45 values; the first 100 draws of
  the script's 10 000 as stored counts, `draws`: the component draws
  nothing itself). Draws 1 to 3: largest z 1.1, 1.7, 2.1.
- Instruction: "Draw new data and find the tallest bin."

### NEW: `ClosureTest` (slide 49; priority 1)

- Draws: left, one generated histogram of the 45 bins (the fitted line
  plus a Gaussian of the planted yield at 1864.472, width 7.645), each
  ± √n, with the fit of the chosen procedure and the label "simulated";
  right, the found yields so far as a histogram, a line at the planted
  yield, the current sample's value with its ± as a bar.
- Controls: "another sample" (the next of 200 seeded samples); "200
  samples"; switch "as fixed / Gaussian only" (the procedure); buttons
  "planted 20 000" and "planted 5000"; reset.
- Printed: planted; found ±; over the samples so far their number, the
  running mean and how many lie within one ± of the planted yield. As
  fixed, planted 20 000: samples 1 to 3: 19 809 ± 273, 19 928 ± 274,
  20 021 ± 277; mean of the first 10: 20 016; 200 samples: mean 20 001,
  scatter 259, 139 within one ±, 192 within two. Planted 5000:
  4848 ± 238, 4949 ± 239, 5032 ± 250; 200: mean 5016, scatter 231, 136
  within one ±. Gaussian only, planted 20 000: 97 773 ± 572, 98 157,
  98 045; 200: mean 98 125, none within one ±; planted 5000: 130 552,
  width 63.6; 200: mean 132 015. (Seed 11: *to compute* again by the
  script.)
- Data: `p11_closure.json`, written by the script: for each planted yield
  the 200 samples' 45 counts and, for each procedure, the fitted numbers
  with their ±. The component fits nothing itself, so the numbers on the
  slide, in the seminar's `closure.py` and in the demo are the same run.
- Instruction: "Draw another sample and compare found with planted."
- As built (after the review): the two buttons of the planted yield are
  replaced by the switch planted peak "one width / two widths", both at
  20 000 (prop `planted`); "planted 5000" is not a button. Two widths, as
  fixed: sample 1 19 254 ± 272; 200: mean 19 442, scatter 276, 31 within
  one ±. Two widths, Gaussian only: 98 473 ± 578; mean 98 835. The stored
  fit rows carry the line's *a* and *b*, so the fit drawn is the stored
  one.

### Not built: `BlindWindow`

The design lists it at priority 2 (three tick boxes, then "open"). On this
file every row has been shown before it would open (D4), and three tick
boxes leave nothing to explore. Slide 47's two-state figure carries the
moment of opening; the three things ticked are the table of slide 44.

### In For the Curious: `PeakValley` (existing)

As it is (design section 7): χ² over μ and σ for the 45 bins, *A*, *c0*,
*c1* held at 2190.9, 1414.1, −1.508. Its numbers are those of its header
(checked against today's fit: 53.36 at 1864.47, 7.645; slopes at (1855, 12):
−1591 in μ, +996 in σ; step 1 at (1856.59, 11.00) with χ² = 8219). Port to
the kit's chrome with the other descent demos; its axis letters stay μ and
σ. Slide 29's figure and numbers come from the same model.

As built: `edition2027/PeakValley2027.vue` on `DemoScene3D`, with
`src="p11_peak"` (the bins and the best fit); `components/PeakValley.vue`
is the switch, and without `src` the 2026 component
(`edition2026/PeakValley2026.vue`) renders as before. The height is
log₁₀ χ², its axis labelled so with ticks 2, 3, 4; beside the surface the
45 bins with the curve of the step shown. It opens standing still, seen
from the front right (azimuth −68°, 52° above), where the three axes, the
starts and the walk into the pit are drawn clear of one another; "turn"
starts the turning, "reset" and a double-click bring the opening view
back.

## 5. The machine check and the CERN link

### Machine check (slides 35–36)

- **Prompt as a student writes it:** "Fit the D0 mass peak in D0_KPi.csv."
  (with the file attached).
- **As a specification:** "`D0_KPi.csv`: 91 583 rows; `M` is the mass of a
  K⁻π⁺ pair in MeV/c². The selection kept about 1815–1915; two rows lie at
  1766.2 and 2453.7. Histogram `M` from 1820 to 1910 in 45 bins of 2
  MeV/c², each bin ± √n. Fit a Gaussian on a straight line by least
  squares with those uncertainties. Report the yield (the Gaussian's area
  in candidates), the centre and the width with their ±, χ² and the
  degrees of freedom, the pulls, and the centre against 1864.84 ± 0.04
  MeV/c². Give the code."
- **Run on:** two current chat tools the room uses, one with code
  execution, on the build day; five runs where the answers differ; the
  slide records the tool, the date and whether code ran. Full prompts and
  answers on the lecture page under "Machine check".
- **Expected failure, an expectation to confirm by the real run:** a
  default histogram over the file's range, ten bins of 68.7 MeV/c² with
  counts 14 575, 69 648, 7359, 0, 0, 0, 0, 0, 0, 1; one Gaussian without a
  background. What such a fit gives on this file: on the ten bins a centre
  of 1863.2 and a width of 35; on the 45 bins a width of 33.3 with χ² =
  4368 for 42; from the column's mean and standard deviation 1864.10 and
  25.6. No yield in any of the three. If the real run already fits a
  background, the slide shows that and the four checks are still done.
- **The check:** the range (1766.2 to 2453.7; 339 rows outside 1815–1915);
  the sidebands (27 814 rows, so 33 377 under the peak that a fit without
  background calls signal); the pulls (χ² against the degrees of freedom);
  the mass against 1864.84 ± 0.04 MeV/c², Particle Data Group, 2026
  edition.

### CERN link (slide 52; the whole second part is CERN practice)

- The Higgs boson, announced by ATLAS and CMS on 4 July 2012. Address for
  the `note-text`: `https://home.cern/science/physics/higgs-boson` (opened:
  the page names the date and both collaborations).
- The slide's numbers are the two papers' (opened): arXiv:1207.7214
  (ATLAS: "a significance of 5.9 standard deviations, corresponding to a
  background fluctuation probability of 1.7 × 10⁻⁹"; mass 126.0 ± 0.4 ±
  0.4 GeV) and arXiv:1207.7235 (CMS: "a local significance of 5.0 standard
  deviations"; mass 125.3 ± 0.4 ± 0.5 GeV). A Gaussian tail beyond exactly
  5.9 is 1.8 × 10⁻⁹; the slide quotes the paper's 1.7.
- Further addresses for the lecture page: the 750 GeV analyses
  arXiv:1606.03833 (ATLAS: local 3.8 and 3.9, global 2.1, 3.2 fb⁻¹; opened)
  and arXiv:1606.04093 (CMS: local 3.4, global 1.6; opened);
  arXiv:1609.02507 (CMS, 12.9 fb⁻¹ of 2016: no significant excess; opened);
  arXiv:1707.04147 (ATLAS, 36.7 fb⁻¹: no significant deviation; opened);
  `https://pdglive.lbl.gov/view/S032M` (the D⁰ mass; opened).

## 6. Recap, For the Curious, Check Yourself, glossary

### Recap (slide 54)

| Part | You can now |
|--|--|
| A signal on a background | count a yield with sidebands; turn an excess into a significance and a tail area; read a fit of a peak on a line by its pulls; compare a fitted mass with a reference |
| How a collaboration checks a result | count the looks behind a significance; fix a procedure and its pass marks before the result is seen; run a cross-check, a closure test and a second analysis; tell a local significance from a global one |

### For the Curious (0 min; `layout: section`, `# For the **Curious**`)

1. `# The ± of the Expected Background and of the **Yield**`: the two
   slides the main path gave up. Recall lines: "a count has ± √n; a factor
   scales the ± with the value"; "independent uncertainties add in
   squares". FS: `34 ± √34 = 34 ± 5.8` → `× 1.2` → `N_bkg = 40.8 ± 7.0` →
   `7.0² = 1.2² × 34 = 49.0`; then `57 ± √57 = 57 ± 7.5` →
   `√(7.5² + 7.0²) = √(57 + 49.0)` → `= 10.3` → `N_sig = 16 ± 10`. Check
   on the file: the yields of the 915 blocks of 100 rows scatter by 10.4.
   First 200 rows: √(120 + 1.2² × 61) = √(120 + 87.8) = 14.4: 47 ± 14.
   `CandidateCount` with its switch "±" on: 21 735 ± 309 for all rows.
2. `# The Background's Own Uncertainty in the **Significance**`: FS
   `z = \frac{16.2}{\sqrt{40.8 + 7.0^2}}` → `= \frac{16.2}{9.5}` → `= 1.7`; all rows:
   21 735 ÷ √(33 377 + 200.1²) = 80; the exact chance of 57 or more where
   40.8 are expected: 0.0095, z = 2.35.
3. `# The Peak's Top from the **Yield**`: FS
   `top = \frac{N_sig × bin width}{σ × \sqrt{2π}}` →
   `= \frac{20 993 × 2 MeV/c²}{7.645 MeV/c² × 2.507}` →
   `= 2191 candidates per bin` → `check: the Gaussian's values in the 45
   bins add up to 20 993`. One line: the area of a Gaussian is its top ×
   its width × √(2π). π is in the merged `notation.json`
   as P9 registers it (cross-course fix 6e); this slide only uses it.
4. `# Gradient Descent on the D⁰ **Peak**`: `class: demo`, existing
   `PeakValley`, reuse of the L09 slide of the same title. **Do:** steps
   0, 1, 2, 3, 10: χ² 11 589, 8219, 5502, 3498, 144, then 53.36. Start
   (1830, 12) and 500 steps: the Gaussian shrinks to a needle between the
   bins, χ² ends at 10 453, the line alone. The height is χ² on a logarithmic
   scale; the other three parameters are held at their best values.
5. `# A Peak of Two **Gaussians**`: widths 5.1 and 8.9 MeV/c², 24% and
   76% of the yield; χ² = 37.4 for 38 against 53.4 for 40; N_sig =
   21 583 ± 358. `PeakFit`'s pulls beside it as a figure.
6. `# The Mass of a Pair from Two **Momenta**`: the expression with the two
   energies and momenta, one worked pair (*to compute*; the file holds no
   momenta, so the numbers are a typed example and say so).
7. `# OPERA, 2011 to **2012**`: adapt L14 "Review and Repetition":
   neutrinos from CERN to Gran Sasso, 730 km, 60 ns early; made public
   with a request for checks; a loose fibre connector and a clock fault
   found by OPERA itself (*verify* each number and date). ICARUS, in the
   same hall, measured the neutrinos' arrival times: no early arrival
   (arXiv:1203.3433, opened: 7 events, "compatible with the simultaneous
   arrival of all events"; *verify* the journal reference). Not an LHC
   experiment; a result made public before its cross-checks.
8. `# Twenty Groups Drawn by **Lot**`: reuse L14: the file split at random
   into 20 groups that share no rows, the peak fitted in each: masses from
   1863.42 to 1865.33 MeV/c², each ± 0.39 to 0.47; one group 2.6 of its ±
   below the fit of all rows, two beyond 1.96 (seed 14, reproduced today;
   *to compute* again with the 2027 script).
9. `# The Decay Time and a Likelihood **Fit**`: the design's "likelihood
   fit of the lifetime". Not ready as designed: the sideband-subtracted
   mean decay time above 0.2 ps is 0.54 ps, above 0.5 ps 0.61 ps, above 1
   ps 0.84 ps, against the D⁰ lifetime of 0.410 ps (*verify*): the
   selection and D⁰ from heavier particles shape the column. Build it only
   as "what a selection does to a distribution", or leave it out.
10. `# The Width of the Peak Is the Detector's **Resolution**`: slide 33 of
    the first revision. Table: fitted width σ = 7.645 ± 0.099 MeV/c², 0.41%
    of the mass · the D⁰'s own width, from its lifetime of 0.41 ps:
    1.6 × 10⁻⁹ MeV/c². `note-text`: resolution: the width of the peak a
    detector gives to one true mass. Note: **Say:** every D⁰ has the same
    mass to nine digits. The 7.65 is how well LHCb measures two momenta. A
    better detector gives a narrower peak on the same background, so the
    same yield stands out more.
11. `# Significance While the First 300 Candidates Are **Added**`: slide 43
    of the first revision, `class: fill`, figure `viz_signal_stopping.svg`,
    adapt L14 "Stopping When It Looks Good". z against the number of rows,
    every 10 rows from 20 to 300; lines at 3 and 5; marked points:
    50 rows 3.1, 100 rows 1.7, 200 rows 3.7. `note-text`: stopping
    at the first 3 reports 3.1 at row 50; at 100 rows, 1.7. Note: **Say:** the same file, the same
    formula, read in order. Whoever looks after every ten rows and stops at
    the first 3 stops at row 50. The number of rows is fixed before the
    first look.

### Check Yourself (0 min; answers on the lecture page)

1. A window holds 400 candidates; sidebands of the same total width hold
   300. N_bkg and N_sig: **300 and 100** · 300 and 700 · 360 and 40 · 150
   and 250.
2. The same counts: the significance, the sidebands' own ± included:
   **4.1** · 5.8 · 10 · 1.7.
3. The tail area beyond z = 3: **0.0013** · 0.05 · 0.003 · 2.9 × 10⁻⁷.
4. 100 bins with no signal; the chance that at least one is above 3:
   **0.13** (1 − 0.99865¹⁰⁰) · 0.0013 · 0.5 · 0.87.
5. A fit of 45 bins with 3 parameters gives χ² = 4368. It says: **the
   model does not describe the data** · the error bars are too long · the
   yield is large · the fit has converged.
6. A closure test is: **the fit run on generated data with a known
   yield** · a second person's fit of the same file · a fit over another
   range · a review of the code.

### Glossary (`glossary/11.md`; meanings from `terms.json`)

First defined in this week (design section 8), with "First on":

| Term | First on |
|--|--|
| candidate, signal, background, invariant mass | The Mass of a Kaon–Pion Pair |
| signal window, sideband | The Signal Window and Two Sidebands |
| yield | The Yield: Seen Minus Expected |
| significance | Significance: the Excess in Units of Scatter |
| tail area (p-value) | The Tail Area Beyond z |
| calibration | The Fitted Mass Against the World Average |
| resolution | The Width of the Peak Is the Detector's Resolution (For the Curious 10) |
| look-elsewhere effect | The Chance That Some Bin of 45 Is Above 3 |
| cut | The Fitted Mass Under 120 Selections of Rows |
| blinding | What Is Fixed Before the Window Is Opened |
| analysis note | The Review Chain of an LHC Result |
| cross-check | Two Halves of the File, the Pass Marks Fixed First |
| closure test | Closure Test: a Generated Peak of Known Yield |
| independent analysis | Independent Analysis: a Second Person's Code |

Defined again here in the list's words: count (8), Gaussian (16), z (17),
pull and χ² (27, 28), degrees of freedom (30, 48), statistical and
systematic uncertainty (32, 48). "Threshold" is used once, in the
definition of a cut (slide 42); no title uses it for 3 and 5.

## 7. The seminar: a peak, its yield and its checks (SciPy)

Page: a new `lectures/workbook/docs/seminars/seminar_11.md`, shape of
`docs/seminar-page-recipe.md`, model `seminar_09.md`. `<!-- ~120 min -->`.
Title `# Seminar 11 · Signal and Background`. Today's question: "How many
D⁰ decays are in the file, what is their mass, and would the procedure have
found the right answer?" Nothing handed out; LLMs allowed and expected;
every output on the page printed by a real run on the build day. The
outputs below are today's (computed) and are printed again then.

**Part 1 · Set up (13 min).** A new folder `~/peak-s11`; the environment
`analysis` by the recipe's fixed Part 1 block (`docs/seminar-page-recipe.md`,
cross-course fix 8), copied as it stands: its one tested form (P7's single
replacing line or the two-branch form, decided on Windows and macOS before
any page is built), `-c conda-forge`, `python=3.14`, the week's library and
what it needs (`scipy numpy matplotlib uproot`), `conda activate analysis`,
`conda env export --from-history > environment.yml`; the data from its
record: `curl -LO
https://opendata.cern.ch/record/401/files/MasterclassData.root` (CERN Open
Data record 401, LHCb, CC0; 1 289 541 bytes, sha256 `8694a2ed…3b039b`,
fetched and checked on 17 Dec 2026), then `get_data.py`, eight lines of
`uproot` that write the four filled columns to `D0_KPi.csv`. **Check:**
`wc -l D0_KPi.csv` gives 91584. `uproot` is used for these eight lines
only; the week's library is SciPy (iminuit stays optional, one folded
block). **If the portal does not answer:** a folded block with the
record's second public address, `get_data.py` reading
`root://eospublic.cern.ch//eos/opendata/lhcb/MasterclassDatasets/D0lifetime/2014/MasterclassData.root`
after `conda install -n analysis -c conda-forge fsspec-xrootd` and the
export line again (*verify* on Windows and macOS). No course-hosted copy is named on the page (D7).

**Part 2 · Showcase (41 min + card 3 min).** Five scripts of at most 25
lines each, run by the lecturer from the page.

1. **The procedure written down, then the background from the sidebands,
   the window not drawn (11 min).** First `README.md`, typed (3 min): the
   rows, the window and sidebands, the model and range, three checks with
   pass marks; saved before `sidebands.py` exists. Then `sidebands.py`:
   `np.histogram` of the 20 sideband bins, a line with
   `scipy.optimize.curve_fit(..., sigma=np.sqrt(n), absolute_sigma=True)`.
   Output: level 1390.0 ± 8.3 candidates per bin at 1865, slope −1.53 ±
   0.21, χ² = 14.7 for 18; predicted in 1841–1889: 33 359 ± 200 (the
   scaled count: 33 377 ± 200). Figure `img/s11/sidebands.svg`, the window
   a grey box. **Notice:** the README is saved before any script looks at
   the window. **Ask the room:** which of its four lines would you be
   tempted to change after seeing the peak, and what count in the window
   would mean "no signal"?
2. **The window opened: the yield, its ±, its significance (6 min).**
   `open.py`: 55 112 seen; 21 753 ± 308 above the line; `scipy.stats.norm.sf`
   for the tail of 3 and 5; the first 100 rows: 57, 40.8 ± 7.0, z = 1.7,
   tail area 0.044. **Notice:** the yield's ± and the significance are two
   different numbers. **Ask the room:** which of them falls when the
   sidebands are made narrower?
3. **The fit and its pulls, and the same asked of an LLM (12 min).**
   `fit.py`: the five-parameter model, `curve_fit` with `p0`, `np.sqrt
   (np.diag(pcov))`, a two-panel figure with the pulls. Output: N_sig =
   20 993 ± 276; μ = 1864.472 ± 0.096; σ = 7.645 ± 0.099; χ² = 53.4 for 40;
   the centre 3.5 standard errors below 1864.84 ± 0.04. Then the
   machine-check prompt live, as a student writes it and as a
   specification. **Notice:** without `sigma=` and `absolute_sigma=True`
   the ± are rescaled. **Ask the room:** which of the two fits do you
   trust, and what would you check first?
4. **The closure test (7 min).** `closure.py`: `rng =
   np.random.default_rng(11)`, `rng.poisson` of line + 20 000 planted,
   the same `fit` function. Output: 19 809 ± 273; 200 samples: mean
   20 001, scatter 259, 139 within one ± (the run of the lecture's
   `ClosureTest`). **Ask the room:** what would a mean of 19 000 say
   about the 20 993?
5. **The cross-check (5 min).** `crosscheck.py`: the range, the bin width,
   a parabola, in one loop. Output: the table of slide 48. **Notice:** the
   mass moves by 0.05, the yield by 1100.

**Library card:** `np.loadtxt`, `np.histogram`, `np.sqrt`,
`scipy.optimize.curve_fit` (`p0`, `sigma`, `absolute_sigma`), `np.diag`,
`scipy.stats.norm.sf`, `scipy.stats.norm.isf`, `scipy.stats.chi2.sf`,
`np.random.default_rng`, `rng.poisson`, `plt.errorbar`, `plt.subplots(2, 1,
sharex=True)`, `fig.savefig`; folded: `iminuit.Minuit` with
`iminuit.cost.LeastSquares`.

**Part 3 · The problem (48 min: predict 5, solve 28, check 8, hand in 7).**
"How many J/ψ → μ⁺μ⁻ decays are in 100 000 CMS events with two muons, and
what mass do they give?" File: `Dimuon_DoubleMu.csv`, fetched by the code
from `https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv` (CERN
Open Data record 545, CMS, 2011 collisions, CC0-1.0; opened and fetched on
17 Dec 2026: 13 935 840 bytes, 100 000 rows, 21 columns: `Run`, `Event`,
then `type`, `E`, `px`, `py`, `pz`, `pt`, `eta`, `phi`, `Q` for each muon,
and `M` in GeV; first row `M` = 17.4922). All J/ψ numbers *to compute*.
Nobody in the room has seen this file's window: the README written in
"Solve" is the blinding the lecture defines. The page carries
`jpsi_llm.py`, an analysis an LLM wrote for this file on the build day,
with its real output, and says which of its mistakes the LLM made and
which were planted by hand. Candidates, to be settled by the real run: no
background term; no `sigma=`, so every bin weighs the same; the yield
taken as the top times the width without the bin width; a fit range
chosen after three tries, left in a comment; the mass compared with the
world average without any ±.
- **Predict:** the J/ψ mass is 3096.9 MeV; will the peak be wider or
  narrower than the D⁰'s 7.65 MeV, and will the yield be nearer 500, 5000
  or 50 000? One reason each.
- **Solve:** write the procedure in `README.md` first, looking only at the
  sidebands; then count and subtract, then fit.
- **Check the machine's work:** for each mistake of `jpsi_llm.py`, the check
  that exposes it and its number (the pulls; the yield against the rows in
  range; χ² against the degrees of freedom; a closure test with a planted
  yield).
- **Hand in** (the recipe's fixed block): the script (`jpsi.py`),
  `environment.yml`, one result line "N_sig = … ± … (stat) ± … (method);
  *m* = … ± … MeV" in `README.md` beside the procedure written first, and
  the check log of three lines "the prediction, the check, its number",
  kept in `AI_USE.md` as in every seminar from Seminar 1 on.
- Folded hints; the list of mistakes and the solution stay off the public
  page until after the session (plan 5.3; a folded block in the session's
  own build, or a printout).

**Part 4 · Show and discuss (15 min).** Three pairs write their yield and
mass on the board. The spread of the yields across pairs beside each
pair's ±; which choices differ; which planted mistake took longest and which
check found it.

**Your project (optional, 15 min).** In the student's own repository:
write in the README, before the result is looked at, the question, the
rows used, the method, and three checks with pass marks; commit, so the
commit carries the date. The seminar's hand-in does not depend on it.

## 8. Timing

Timed on the course's one convention (shared brief, cross-course fix 9): a
demo slide 3 min plus 1 for each predicted press beyond three; a
`FormulaSteps` slide 2 to 3; the room 5 to 8, stated (here 7); clips
counted; every other slide by its note.

| Part | Slides | Minutes |
|--|--|--|
| Opening | 1–4 | 6 |
| A signal on a background | 5–36, without 33 | 62.5 |
| How a collaboration checks a result, answer, recap | 37–54, without 43 | 46 |
| **Main path** | **52** | **114.5** |

Inside the course's aim of 110–118 and the band 105–145; 52 slides, inside
design section 2's 50–62. Without the clip (if its terms do not allow it):
112.

Demo slides, with the presses after the opening state: 15 (four presses,
4 min), 18 (three, 3), 21 (three, 3), 30 (three, 3), 38 (four, 4), 49
(four, 4): 21 min. `FormulaSteps` slides: 9, 12, 13, 20, 25, 28 and 29 at
2; 17, 26 and 32 at 2.5; 39 at 3.

The machine check is two slides (design 6.1 row 10): slide 35, the
machine's fit beside the hand fit, from minute 63.5 to 66, after the fit's
numbers first stand on slides 30 and 31; slide 36, `part="check"`, from
minute 66 to 68.5, where every checking number already exists (the range
on 7, the sidebands on 10–12, the pulls on 30, the world average on 32),
46 min before the end. The last new idea is the independent analysis on
slide 51; after it come the CERN slide with its clip, the answer and the
recap, 9 min (design 6.1: at most 10). The last demo is the closure test
on slide 49.

Counted inside the 114.5: data card 3, room 7, six demo slides 21, machine
check 5, CERN with the clip 5, five quick checks 5, the four recalls 11.5
(slides 8, 16, 28–29, 39): 57.5 min. The other 57 min are 31 slides. For
the Curious, Check Yourself, Glossary and Symbols: 0 min. Seminar: 120 min
(13 + 44 + 48 + 15).

The first revision gave 111 min by one pass per slide and, beside it, a
delivery estimate of about 122 with the clip left out; both are
withdrawn. On the convention, the changes from 111: slides 33 and 43 to
For the Curious (−3.5); the clip counted (+2.5); the demos timed by their
presses, with fewer presses (+2: on slide 15 "another 100 rows" twice
instead of five times and the buttons 200 and 1500 left out; on slide 18
the walk through five blocks left out; on slide 21 z = 1 and 2, which
slide 20 gives, moved to an **If asked:**; on slide 38 three draws instead
of five; on slide 49 the second sample and the switch back left out); the
`FormulaSteps` slides 9, 13, 20 and 25 raised to 2 (+2.5). The lecture
page's plan marks the skip list's three items as the ones to drop at the
first delay.

What the review took off part 1: the two ± slides (3 min, now For the
Curious 1), the top from the yield (2, For the Curious 3), `PeakValley`
(2.5, For the Curious 4). What it added: slide 29, the step downhill with
its numbers (2), and 0.5 min each on slides 26 and 31.

## 9. Reuse and what is left out

| From 2026 | Goes to |
|--|--|
| L14 slide 2 (Feynman) | slide 2 |
| L09 "The Data: K⁻π⁺ Pairs from LHCb" | slide 3, as a `DataCard` |
| L07 "An Error Bar on a Count: ± √n" | slide 8, in bins of 2 MeV/c² |
| L09 "A Second Example: the D⁰ Meson at LHCb" | slide 24, in three states |
| L07 "The Fitted Curve: the Smallest χ²", "A Pull: (Count − Fit) ÷ Error Bar" | slides 28, 27 |
| L09 "Gradient Descent on the D⁰ Peak" (`PeakValley`) | slide 29 (one step, a static figure); the demo in For the Curious 4 |
| L08 "The Areas Under the Gaussian" | slides 16, 20 (the tails from the areas) |
| L14 "Why 3.4σ Is Not a Discovery", "Two Kinds of Uncertainty" | slides 32, 48 |
| L14 "The Chance of a False Alarm in Twenty Looks" | slide 39, on 45 bins |
| L14 "120 Ways to Select Rows", "Stopping When It Looks Good", "Decide Before You Look" | slides 42, 43 (on the file's own rows), 44 |
| L14 "A Result at an LHC Experiment", "Review and Repetition", "A Bump at 750 GeV" | slides 45, 51, 40 |
| L14 "Twenty Groups, Drawn by Lot", OPERA | For the Curious 8, 7 |
| `figures/src/fitting.py` (`d0_hist`, `d0_fit`), `concepts.py` (`selections`) | `figures/src/p11_data.py` (the numbers and the JSON) and `figures/src/signal.py` (the static figures) |

Not reused: L07's parts-of-a-figure on 1500 rows in bins of 3 MeV/c² (P7
has its own data); L14's pendulum numbers ("Dropping Two Rows", g); the
trigger cut on `PT` (P13); the hospital star-sign example (the 45 bins
carry it); every number of the generated weather log.

## 10. Gates and house rules

Gates: `pnpm qa --only 11-a-signal-on-a-background` with the style checker
failing; `pnpm timing:check`; `node scripts/slide-words.mjs
11-a-signal-on-a-background --max 25`; `scripts/check-demos.mjs` for the six
components (`CandidateCount`, `GaussianAreas`, `PeakFit`, `BumpHunt`,
`ClosureTest`, and `PeakValley` in For the Curious); `mkdocs build
--strict` (without `-q`); contact sheets read in batches; FS slides, the
three states of slide 24, the two states of slide 47 and every demo looked
at on each click; heavy renders under `flock /tmp/slidev-stage-shots.lock`.
Figures only with `~/micromamba/envs/figures/bin/python
figures/src/build.py --only signal`, and the JSON from
`figures/src/p11_data.py` in the same environment; `grep -c '<image'` = 0 (slide 29's
valley is drawn as contour lines, not as an image).

House rules: no library call and no Python on a slide, a number goes
through `FormulaSteps` (style guide, "Mathematics"; the machine's code on
slide 35 stands on a machine-check slide, which the rule allows); no question-first slide (questions
live in `**Ask:**`); no slogan; no other lecture named in visible text;
U+2212; no space before %; a thin space from five digits upward
(style guide 5); a stacked fraction in a defining step, ÷ in running
arithmetic, "/" only in code and paths (D9); "error" only in error bar,
standard error, systematic error and error message, and "logarithmic
axis" in full; every figure vector, no title inside a plot, axes "quantity (unit)";
a deck never sends the room to a file; generated data are labelled
"simulated", which is what they are, and real counts (slides 8, 15, 16)
are not; no student's project framed as the course example.

## 11. Facts to verify before or during the build

1. Record 401, confirmed on 17 Dec 2026: the page answers; title, DOI
   10.7483/OPENDATA.LHCb.E7EJ.JUWR, published 2014, the CC0 1.0 mark; the
   file's size and sha256. Still open: that the tree has 91 583 entries
   when read with `uproot` on the build day (the record's metadata says
   53 948 events); that the XRootD address of D7 reads on Windows and
   macOS with `fsspec-xrootd`.
2. The owner's word on D1–D9, above all D4 (a split-half check in the
   envelope, no blinded result), D5 (`PeakValley` off the main path,
   `ClosureTest` in place of `BlindWindow`), D2 (the ± of a yield off the
   main path) and D7 (no course-hosted fallback).
3. The world-average D⁰ mass and its edition on the build day (pdgLive, 17
   Dec 2026: 1864.84 ± 0.04 MeV, 2026 edition; 2024 edition: ± 0.05), and
   z of slide 32 with it. The D⁰ lifetime, 0.410 ps, and the width it
   gives, 1.6 × 10⁻⁹ MeV.
4. The momentum scale of slide 32, corrected: 0.368 MeV ÷ 1597 MeV =
   0.023% (computed; 1597 MeV is p*² (1 ÷ E_K + 1 ÷ E_π) for a D⁰ at rest,
   the kaon and pion masses kept; averaged over the directions of a D⁰ of
   50 GeV/c, 0.024%). The first version used (M² − m_K² − m_π²) ÷ M = 1724
   MeV, which scales the energies with the momenta.
5. 750 GeV: ATLAS's 15.4 fb⁻¹ of August 2016 (ATLAS-CONF-2016-059, not
   opened); the first showing on 15 December 2015 with local 3.6 (ATLAS)
   and 2.6 (CMS). Opened today: the published numbers on slide 40
   (arXiv:1606.03833, arXiv:1606.04093), CMS's 12.9 fb⁻¹ of 2016 with no
   significant excess (arXiv:1609.02507), ATLAS's 36.7 fb⁻¹
   (arXiv:1707.04147). "More than 500 theory papers" is on no slide and in
   no note; it returns only with a source that was opened.
6. Higgs: opened today: 5.9 and 126.0 GeV (arXiv:1207.7214), local 5.0 and
   125.3 GeV (arXiv:1207.7235). Still open: 5.0 and 4.9 as presented on 4
   July 2012 (an "If asked" only); the journal reference Phys. Lett. B 716,
   pages 1 and 30; a CERN clip of the seminar with its record and terms,
   if one is used.
7. The review stages at CMS, ATLAS and LHCb, and when a blind analysis
   opens its window, against each collaboration's public pages. Until
   then slide 45's boxes are descriptions and no stage is given a
   collaboration's name.
8. The Feynman quote, word for word (Caltech, 1974).
9. OPERA: 60 ns, 730 km, the two faults, the dates; the journal reference
   of ICARUS's measurement (arXiv:1203.3433, title and abstract opened).
10. The 120 selections with the 2027 script (reproduced today with
    `concepts.py`'s cuts): masses 1864.22 to 1864.65, own ± 0.081 to
    0.169, 70 and 116 of 120 within one and two of their own ± of the
    mass with no cut, 5.5 to 1.2 standard errors below 1864.84 ± 0.04
    (5.3 to 1.2 with ± 0.05).
11. Seeded numbers, printed again by the script and the components: slide
    38 (60 and 5 of 100; 65.8% and 6.8%), slide 49 and the seminar
    (19 809 ± 273; 20 001; 259; 139 of 200; 97 773; 98 125), For the
    Curious 8 (seed 14).
12. The machine check's real answers on the build day (section 5's failure
    is an expectation).
13. The seminar: record 545 confirmed today (CC0-1.0, the file's size, row
    count and columns); open: the J/ψ numbers; the real mistakes of
    `jpsi_llm.py`; that `uproot` reads the LHCb file as fetched on Windows
    and macOS; every output marked (computed) printed again.
14. That `FormulaSteps` renders the stacked fractions of slides 12, 17,
    20, 26 and 32 and For the Curious 2 and 3, `e^{…}` with a fraction in
    the exponent, the arrow ←, a subscript in `N_bkg` and `N_sig`, and a
    power 45. √, Σ, powers, subscripts and π are not in the subset the
    shared brief states for all decks (\div, \frac, \times, \approx,
    \leftarrow, |, e^{}, %): the shared brief adds them, or says how a deck
    writes a root and a sum.
15. `GaussianAreas` has the tail mode and the button "logarithmic axis"
    when P9 is built.
16. For the Curious 9 (the decay time): the physics of the 0.54 ps before
    any slide names a lifetime.
17. Settled by the cross-course fixes: the division rule (D9) in style
    guide section 5 and `check-style.mjs`; π in the merged `notation.json`
    as P9 registers it. Still open for the shared brief: the subset of
    fact 14; slide 16's recall line (fix 6f) reads (m − μ) ÷ σ above an axis
    of counts, where the value is not a mass (section 13, item 6).

## 12. Critic notes

The review of 17 Dec 2026 raised 23 issues. All are applied above; where
the applied fix differs from the one proposed, or the issue's own claim
needed a correction, the reason is here. In the table below, "old" numbers
are the first draft's; in the notes every slide number is the new one
unless it says "old".

**Old → new slide numbers.** 1–13 unchanged; 14 and 15 → For the Curious
1; 16–28 → 14–26; 29 → For the Curious 3 (its content also a line of 26);
30 → 27; 31 → 28 and 29; 32 → For the Curious 4; 33–39 → 30–36; 40–42 →
37–39; 43–45 → 42–44; 46 → 46; 47 → 47 (a figure); 48 → 48; 49 → 49 (a
demo); 50 → 51; 51 → 50; 52 → 45; 53 → 40; 54 → 52; 55 → 41; 56 → 53;
57 → 54.

- **Issue 1 (the envelope is not blind): neither proposed fix is taken as
  written.** Part 1 on the first half would change the design's registered
  numbers and the machine check (D4). "`BlindWindow` on rows no slide has
  used" has no such rows: slide 4 shows the whole file. Applied: the
  exercise is a split-half check and is called a cross-check on the slide;
  what is hidden is real, because no half is shown alone before slide 47
  and the pass marks are on the differences between the halves, which do
  not follow from the sum of 20 993. Blinding keeps its definition on
  slide 44 with the sentence that this file was not blinded, and the
  seminar's J/ψ file is the blind one.
- **Issue 2:** slide 47 and the card carry fitted yields only. The counted
  yield of a half (10 990 ± 218) is on no slide; count against fit stays
  with slide 51.
- **Issue 3:** the first fix (the two ± slides to For the Curious, with
  the visible step 7.0² = 1.2² × 34 = 49.0). In their place the main path
  shows the scatter by counting: `CandidateCount`'s "another 100 rows" and
  the strip of 915 yields (scatter 10.4, the rule gives 10.3). One ±
  remains on the main path without its derivation, the ± 309 of the
  counted yield on slides 51 and 53; slide 51's caption points to For the
  Curious, and the slide's argument (742 on the same rows) does not rest
  on it.
- **Issues 3 and 4 together:** the Answer slide's "1.7 with its ±" needs
  the ± of N_bkg, which issue 3 takes off the main path. Both hold through
  one `note-text` line on slide 17 that names 1.7 as the value with the
  background's own ± counted in; the two steps to it are For the Curious
  1 and 2.
- **Issue 5:** the order differs from the proposed 51 → 53/54 → 56 → 57
  (old numbers).
  The 750 GeV case moved forward to slide 40, directly after local and
  global are defined, with its quick check (41); the review chain went to
  slide 45, after "what is fixed" and before the room; the Higgs slide
  follows the independent analysis as its case. After the last new idea
  (51): 6.5 min.
- **Issue 6:** the second option (`PeakValley` to For the Curious) and
  `ClosureTest` in place of `BlindWindow`. `CandidateCount` keeps two
  showings: with the ± slides gone, the first showing is where the room
  sees a yield scatter from block to block, and the second where z does.
- **Issue 7:** the recall line with one step's numbers is on the new
  static slide 29, since old slide 32 left the main path. It gives both
  updates (μ: 1855 → 1856.6; σ: 12 → 11.0), because χ² = 8219 is the value
  after both. The Δχ² check is on slide 31 as 53.4 → 54.4 (computed:
  53.36 → 54.36).
- **Issue 8:** both fixes: the lead-in is listed as six slides, and slides
  39, 46 and 48 carry recall lines. The lead-in is about 14 min, not the
  first draft's five.
- **Issue 10:** moved to For the Curious 3 with the bin width and its unit
  in the first step and the sum over bins as the last. The main path
  defines the top by that sum (slide 26). The registry entry for π is a
  request to the shared brief: this brief may not edit `notation.json`.
  Settled by cross-course fix 6e: P9 registers π (section 13).
- **Issue 11:** "/" in formulas, "÷" in sentences, applied through this
  brief. The style guide's section 5 and `check-style.mjs` are not this
  brief's files: D9 and fact 17 carry the request. Titles of 2026 slides
  quoted in section 9 keep their "÷". Superseded the same day by the
  course's rule (cross-course fix 2; D9 and section 13).
- **Issue 13:** each selection is shown with its own ±, and the range of
  those ± (0.08 to 0.17) is on the slide. The issue's premise holds for
  most selections but not all: some cuts remove more background than
  signal and give a smaller ± than the 0.096 of all rows. Because the
  selections share rows, the slide makes no claim that the spread exceeds
  scatter; it shows that the distance from the world average runs from
  5.5 to 1.2 by the choice of cuts. The twenty groups stay in For the
  Curious 8 and are named in the "If asked".
- **Issue 17:** the band 56.1 ± 7.5 about the mean is drawn, with 40 of
  61 inside. The first block's 64 lies just outside it (the band ends at
  63.6); the note says so.
- **Issue 18: the fix as written would show the wrong width.** The two
  sidebands counted in the 915 blocks of 100 rows have mean 30.4 and
  scatter 4.8, not √30.4 = 5.5, and 76% of them lie within one root: a
  block has exactly 100 rows, and a region holding 30% of them cannot
  scatter freely. Applied: the upper sideband alone (15% of the rows) in
  the 305 blocks of 300 rows: mean 43.6, scatter 6.4, √43.6 = 6.6, 211 of
  305 inside. The slide has no simulated counts at all; the window's 40.8
  and 6.4 are a caption and the next slide's curve.
- **Issue 20:** the README is the head of showcase item 1, not part of
  Part 1, which would otherwise pass the recipe's 15 min. Five scripts.
- **Issue 21:** the portal answered from the build machine in the revision
  session and the file's checksum was confirmed, so "another network" was
  not needed. The second address is the record's XRootD address; whether
  it reads on Windows is open, and the course-hosted copy is named only as
  an exception that needs the owner's word (D7).
- **Issue 22:** the Higgs slide now shows the papers' numbers, opened
  today (5.9 and local 5.0), instead of the day's 5.0 and 4.9; the 750 GeV
  slide says "four to five times the data", with CMS's 12.9 fb⁻¹ opened
  and ATLAS's 15.4 still to verify; the 500 papers are gone; slide 45
  names no collaboration's stage.
- **Issue 23:** applied: 111 min by the notes, a delivery estimate of
  about 122 beside it, the room at 7 min, slide 33 on the skip list.
  Re-timed by cross-course fix 9: 114.5 min on one convention, no separate
  estimate, slide 33 in For the Curious (section 8).
- **Issues 9, 12, 14, 15, 16, 19:** applied as proposed. Three more
  two-beat lines of the first draft were rewritten in the same pass: "an
  effect to understand, not a menu" (old 43, deleted), "the mass does not
  care; the yield does" (old 48) and "independent chances multiply; that
  is the whole step" (old 42).

## 13. Cross-course coherence fixes

Thirteen fixes were made across the briefs on 17 Dec 2026. What each
changed in this brief:

1. **The one 2 × 2 layout.** P11 draws no such table. 1.2 now says that
   P11 is not a step of the thread (P8 → P13 → P14); its hand-on to P13 and
   P14 is signal and background in a window. Design 3.2 and P8's 1.3 and
   lecture page drop P11 in their own files.
2. **Division.** D9 rewritten to the course's rule. Stacked fractions in
   the defining steps of slides 12, 17, 20, 26 and 32 and For the Curious
   2 and 3; ÷ in the recall line of 17, the tables of D1 and 27, the
   `note-text` of 46, `BumpHunt`'s label and the heading of D2; slide 48's
   "53.4 / 40" became two columns, χ² and degrees of freedom; the list
   separators of D6 and of slide 15's note became commas. The
   `FormulaSteps` subset lists no √, Σ, powers or π, which this deck needs
   (fact 14).
3. **Percent and thousands.** No space before % anywhere in the brief.
   Four-digit numbers stay closed, except in slide 31's column of values,
   which mixes four- and five-digit numbers (1 864.472, 1 414.1).
4. **a and b.** *a* and *b* stand only for the line (slides 25 and 31,
   `PeakFit`). Slide 32's recall line is "| |: the size of a number, its
   sign dropped; σ₁, σ₂: two independent uncertainties", and its first step
   names the two masses; slide 46's note names the two halves' yields and
   masses.
5. **The shared data card.** 1.1 is the entry `lhcb-d0-401` with its
   common rows marked; no column or branch count ("147 columns declared"
   removed); no year; the licence as opened (CC0 1.0); the mark written
   "`-100.0` in `TAU`, 49 rows" in 1.1 and in the notes of slides 3 and 42.
6. **The registry.** μ reads "the centre of a model" on slide 26 and in
   section 3. The recall line "(m − μ) ÷ σ: the distance from the centre in
   widths" stands on slides 16 and 26. π is P9's entry, only used in For
   the Curious 3. No *h*; ≤ only in slide 22's table (first in P6), "<"
   only in slide 22's note; no *i* as a position. Open: on slide 16 the
   axis holds counts, so the recall line's *m* is not a mass there; the
   note reads it as (count − μ) ÷ σ. If the shared brief prefers, slide 16
   carries the line in the note only.
7. **Hand-ons.** P12 no longer receives "a procedure fixed before the
   result is seen" (1.2 and the lecture page); it receives the known-answer
   test and the second analysis. Design 3.3 drops it in its own file.
8. **The seminar blocks.** Part 1 copies the recipe's fixed block (its
   form still to be decided on Windows and macOS; `python=3.14`;
   `conda activate analysis`; the export to `environment.yml`). The hand-in
   is the script, `environment.yml`, one result line and the three-line
   check log in `AI_USE.md`.
9. **Timing.** Section 8 rewritten on the one convention: 52 slides,
   114.5 min, the clip counted; slides 33 and 43 are For the Curious 10 and
   11; demo presses trimmed; the separate delivery estimate withdrawn; the
   machine check is two slides, 36 marked `part="check"`. Slide ids kept
   (header).
10. **Links in words.** The lecture page names lectures by title, as links,
    with the notion in brackets; the Answer slide's `**Say:**` line no
    longer says "next"; sections 4 and 9 say P7, P9 and P13 instead of week
    numbers.
11. **The deck's frame.** `aims: [reproducibility]` already used one of the
    four keys; every title already carries one bold keyword; the data
    script is renamed `figures/src/p11_data.py`; static figures stay in the
    family module `signal.py` as `viz_signal_*`.
12. **Words for variation.** "scatter" is kept for repeats of a count or a
    yield about what is expected (slides 8, 15, 16, 17, 49 and the
    `CandidateCount` readouts); "width" for σ of a curve; slide 48's
    "spread" is now "span"; the resolution's `note-text` (For the Curious
    10) says "width". "Error" stands only in error bar, standard error and
    the 2026 titles of section 9: the seminar's wrong lines are "planted
    mistakes", and the notes of slides 49 and 51 say "mistake".
    "Logarithmic axis" in full, with the recall line on slide 21 and the
    component's button renamed.
13. **Python on slides.** None on the main path, which section 2 now
    states: this deck is not about code. The machine's code on slide 35
    stands on a machine-check slide (section 10).

## 14. Corrections of 22 December 2026 (course review)

From `2026-12-22-course-2027-review.md`, items 11.1 to 11.5 and errors 2 and
17, with the critic's items 5, 6, 7, 13 and 15. Every number was recomputed
by the week's data script and is in `p11.json` under the key named. Slide
numbers here are the deck's.

| Slide | Change | Key |
|--|--|--|
| 4 | the panel labels name the rows only: no significance before it is defined | – |
| 17, new | `# The ± of the Expected **Background**`: 34 ± 5.8, × 1.2 at both ends, 40.8 ± 7.0 (~1.5 min) | `first100.N_bkg_err` |
| 18 | z = 16.2 ÷ √(40.8 + 7.0²) = 1.7 | `first100.z` |
| 19, new | `# z of a Window with No **D⁰**`: 305 blocks; scatter 1.41 and 10 above 3 without the ± of N_bkg, 1.00 and 4 with it (~2 min) | `empty.*` |
| 20–24 | z 1.7, 3.7, 10.0, 80; tail area 0.044, 1 in 23; blocks: median 2.7 | `first*.z`, `blocks100.*`, `tail.first100` |
| 25 | the quick check on 240 against 200 ± √200: z = 2.0 | `quick.tail.z` |
| 34 | momentum scale 0.023% | `scale.pct` |
| 42 | the answer gains the ratio, 371 looks (exactly 375; CMS about 165) | `looks.*` |
| 46, 47 | the envelope holds two cards; the yields' mark does not carry over to the second | – |
| 48, new | `# Two Halves Split at the Middle **PT**`: masses 0.50 ± 0.25 apart, 2.0; the quarters of PT, the top one 0.63 below the world average (~2.5 min) | `ptlow.*`, `pthigh.*`, `pthalves.*`, `ptq*` |
| 50 | the R_K row beside OPERA (below) | `pub.rk*`, `pub.opera*` |
| 51 | the closure test with a planted peak of one width or two: 20 001 and 139 of 200, 19 442 and 31 of 200 | `closure20000.*`, `closure2w20000.*` |
| 52 | the quick check turns 19 442 of 20 000 into a correction: 20 993 ÷ 0.972 ≈ 21 600 | `corrected.*` |
| 53 | about 600 of the 742 explained by the two widths; ± 900 (method) kept | `corrected.*` |
| For the Curious | the ± of the yield; the background known exactly or from the sidebands (2.5, 2.35, 1.7, 1.45); background only, given z ≥ 3 (0.77 and 0.97 measured, 0.26 and 0.78 with the Gaussian); stopping at the first 3 | `first100.*`, `swap.*`, `stopping.path` |

**The correction by the closure test.** The review quotes 19 448, the fit of
the expected counts without scatter, and 21 589 from it. The slide shows the
mean of the 200 samples the demo draws, 19 442 ± 19, which gives 21 595; both
round to 21 600, the number printed. The two widths come from the file's own
fit with two Gaussians (21 583), so the correction is no second measurement.

**The cause of the PT trend is open.** One wrong momentum scale would move
the four quarters alike; against each other they give χ² = 7.6 for 3 degrees
of freedom (5.5%). LHCb's own calibrated scale carried ± 0.03%
(arXiv:1304.6865).

**The slide on two corrected results (50).** `class: fill`, figure
`viz_p11_corrected.svg`, (~3 min). Table: LHCb, R_K, the same 9 fb⁻¹: 2021,
0.846 (+0.044, −0.041), 3.1 from 1; 2022, 0.949 (+0.048, −0.047) · OPERA,
CERN to Gran Sasso, 730 km: 2011, 60.7 ± 6.9 ± 7.4 ns early (arXiv:1109.4897
version 1); 2012, 6.5 ± 7.4 (+8.3, −8.0) ns (version 4, published as JHEP 10
(2012) 093). `note-text`: R_K: hadrons taken for electrons, shifts 0.064 +
0.038 · OPERA: a fibre connector of the master clock. On the main path by
the owner's decision.

**Demos.** `GaussianAreas` mode "tail" with `sigma` 9.5 (since the check
of the same day on the difference n − N_bkg: `mu` 0, `mark` 16.2;
section 15). `CandidateCount`
with `show-z` prints N_bkg with its ± and z = N_sig ÷ √(N_bkg + (1.2² ×
sideband rows)). `ClosureTest` gains `peak="one" | "two"` and the switch
"planted peak: one width / two widths", read from `two_widths` in
`p11_closure.json`.

Minutes: 121 by the notes for 56 main-path slides, six of them demos, as
before.

## 15. After the check of 22 December 2026

The independent check of the corrected deck listed 13 findings (1 major).
What changed; no slide was added, removed or renamed, and no number of the
week changed:

| Slide | Change | Source |
|---|---|---|
| 21, 23 | the tail is the tail of the difference seen − expected with background alone: centre 0, width 9.5 (the scatter of n − N_bkg of slide 18, not of the count), shaded from 57 − 40.8 = 16.2; the top axis is z = (n − N_bkg) ÷ 9.5; figure, demo, `p11_tail.json`, notes and the lecture page | `first100.*`, `tail.first100` |
| 18 | caption: independent uncertainties add in squares; z is (value − reference) ÷ uncertainty, for a yield its significance | – |
| 32 | `PeakFit`: the readout fits its column ("χ², degrees of freedom": 53.4, 40); the largest pull's number stands past its stem, clear of the other stems and of the lines at ± 2 | `fit.*`, `gaussonly.*` |
| 23 | `GaussianTail`: the labels stay inside the frame at z = 6 and clear of the dashed line at z = 1 | – |
| 62 | `PeakValley`: a fixed opening view, no turning until "turn" is pressed | – |
| 36, 69 | "yield" and "the background expected in the window" in words where N_sig and N_bkg were printed without subscripts | – |
| 8, 29 | tables with one number in each row | `sqrtn.*`, `fit.pull_max` |
| 45 | the review chain as a scripted figure with who reads and what is checked at each of the five stages, and where the window is opened | – |
| 51 | the line above `ClosureTest`: planted 20 000 in each of 200 samples; within one ± of it 139 (one width), 31 (two widths) | `closure20000.*`, `closure2w20000.*` |
| 15, 20 | `CandidateCount`: the readout row "counted from the rows" is gone | – |
| 3 | the columns used: `M` throughout; `PT`, `TAU` and `IPCHI2` for the 120 selections, `PT` to split the rows (`datasets.json`, note, lecture page) | – |

Left for the kit (`DemoScene3D` and the engine under it, which this lecture
does not edit): beside an upright axis in a narrow scene the axis name is
pushed back into the picture, onto the tick labels and the surface (the
"above" view of slide 62: "σ (MeV/c²)" on the tick 10); a marker's label
keeps one side at every angle, so it cannot move to the left of its point
near the right edge after a drag; markers and lines are drawn through the
surface, so the minimum's dot shows below the pit's front edge.
