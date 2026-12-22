# Build brief · P13 · From a Laptop to the Grid

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (the design)
and `docs/style-guide.md`. Planning only: this file changes no deck, page,
component or script. Revised on 17 December 2026 after the critic's review
of 26 points; where a point was changed or not taken as written, section 8
("Critic notes") says why. Revised again on 17 December 2026 for the twelve
cross-course coherence fixes; section 9 lists what they changed here and
what stays open.

Marks on numbers: **(computed)** = computed in this session from
`lectures/workbook/docs/data/D0_KPi.csv` by scripts kept outside the
repository (the week's data script must print each again); **(read)** =
read on the named page on 16–17 December 2026; **(search)** = found by a
web search on 17 December 2026, the page itself not opened; *verify* = from
the 2026 decks, the research note, a search or memory, to be checked on the
build day; *to measure* = a time to be measured on the lecturer's laptop.

Numbers are written as the style guide's section 5 rules: no space before
% (3.98%); a thin space (U+2009) from five digits upward (91 583, 10 000),
four-digit numbers closed (3649), except in a table column that also holds
five-digit numbers, where every number of four digits or more takes it
(3 649 under 91 583). In this brief an ordinary space inside a number
stands for the thin space.

## 1. Header

### 1.1 Identity

| | |
|--|--|
| Week, title | P13 · From a Laptop to the Grid |
| Slug | `13-from-a-laptop-to-the-grid` |
| Source file | `lectures/content/slides/13_From_a_Laptop_to_the_Grid.md` (until the 2026 decks move to their archive prefix, two files start with `13_`; the manifest names the file) |
| Manifest keys | `"style": 2027`, `"timing": "notes"`, `"draft": true`; `seminar` unset (its own number) |
| Lecture page | `lectures/workbook/docs/lectures/lecture_13.md` |
| Seminar page | `lectures/workbook/docs/seminars/seminar_13.md`, `# Seminar 13 · Computing` |
| Data script | `figures/src/p13_data.py` → `public/data/p13_d0_trigger.json`, `public/data/p13_trigger_rates.json`; the same script with `--measure`, run once on the lecturer's laptop → `public/data/p13_overhead.json` (a plain run reads that file and never overwrites it) |
| Static figures | family modules with the prefix `viz_<family>_`: `hardware.py` (`viz_hardware_*`), `computing.py` (`viz_computing_*`) and a new family `network.py` (`viz_network_*`); no `viz_p13_` |
| Aims on the cover | `aims: [automation, data-and-files]` |
| Sections | three: **Trigger** (the design's part 1), **Cores** and **Machines** (the design's part 2, cut after Amdahl's law, so the recap has three rows) |
| Main path | 55 slides, 116.5 min by the course's timing convention (section 7) |

### 1.2 The data set

One file in the lecture. NYC taxi trips are in the seminar only. The entry
`lhcb-d0-401` of `datasets.json` is the one P2 and P11 use: its common rows
(maker, address, licence, size, mark) are written once in the shared
brief, so the three decks show the same facts; this deck's own fields are
`columns_used: [M, PT]` and `row_verbatim` (the row below), and its card
lights the row of `PT`. The card gives no branch count of the ROOT file
and no year. The mass window and
the sidebands are P11's as well (decided, section 7), so one file gives the
room one D⁰ yield in both decks.

| Row of the data card | Content | Status |
|--|--|--|
| What | pairs of a kaon and a pion recorded by LHCb: candidates for the decay D⁰ → K⁻π⁺ | – |
| Who made it | the LHCb collaboration, for the International Masterclasses (the exercise on the D⁰ lifetime); record title "LHCb event file for real measurement" | opened by P11 on 17 Dec 2026 (its decision D7). No year on the card: the record names none. The year is said only in slide 54's `**If asked:**`: "during 2011 data taking" (read, `opendata.cern.ch/docs/lhcb-masterclass`), "the LHCb 2012 data set" in LHCb's proceedings (`pos.sissa.it/224/228`, read), *verify* |
| Address, licence | CERN Open Data record 401, `opendata.cern.ch/record/401`, file `MasterclassData.root`, 1 289 541 bytes; DOI `10.7483/OPENDATA.LHCb.E7EJ.JUWR`; CC0 1.0: the record page carries the mark "Creative Commons Zero v1.0 Universal" | opened by P11 on 17 Dec 2026; the `license` field of the record's metadata is empty |
| Columns, size | 91 583 rows × 4 columns: `M` (mass of the pair, MeV/c²), `PT` (momentum across the beam, MeV/c), `TAU` (decay time, ns), `IPCHI2` (no unit); 3 926 142 bytes (3.9 MB) as CSV | (computed) |
| How it marks "unknown" | `-100.0` in `TAU`, 49 rows | (computed) |
| One row verbatim | `1880.649,3000.9534,0.00041271152,1299.1675` | (computed) |

The record's file is `MasterclassData.root`; `D0_KPi.csv` is its four
filled columns written as text by
`lectures/workbook/docs/data/root_to_csv.py` and served from the workbook's
`data/` folder (its public address *verify*).

What this deck adds about the file, on slide 25: a selection leaves no
mark. 69 candidates have `PT` below 2500 MeV/c (68 between 2250 and 2500,
one at 755.3) and 25 184 lie between 2500 and 2750 (computed). The portal's
page on the masterclass says the candidates were "pre-selected using loose
criteria" and gives the mass range 1816–1914 MeV; it names no requirement
on `PT` (read). The slide therefore states the counts and draws no edge of
a selection.

`p13_data.py` reads the CSV, writes `p13_d0_trigger.json` (for each cut the
rows kept and the rows in the window and in each sideband, counted on the
rows; the mass histogram of the kept candidates; `l09_d0_trigger.json`
stays for the 2026 deck) and `p13_trigger_rates.json` (a table typed in the
script, each number with its source), and prints every number of 1.3.
`p13_data.py --measure` is run once on the lecturer's laptop and writes
`p13_overhead.json` (a plain run reads it and leaves it alone); it records
the machine, the system, the Python version, the start method and the date,
and each time is the smallest of five runs.

### 1.3 Every number the slides and demos show

**The column `PT` (computed):** minimum 755.3, maximum 64 510, mean 3448.9,
median 3048.9 MeV/c; 233 candidates above 12 000; the sum of the column
315 863 189.719 MeV/c.

**The mass window (computed; P11's window and sidebands):** signal window
1841–1889 MeV/c² (48 wide); sidebands 1816–1836 and 1894–1914 (20 each, 40
together) with 14 496 and 13 318 candidates, 27 814 together; expected
background in the window 27 814 × 48 ÷ 40 = 33 377 (33 376.8); seen
55 112; N_sig = 55 112 − 33 377 = 21 735; signal to background 0.65. These
are the numbers of P11's brief (55 112, 33 377, 21 735). Histograms: 49
bins of 2 MeV/c² from 1816 to 1914 (90 120 rows). The window's edges fall
inside bins, so the regions are drawn as bands at their exact masses and
their rows are counted, not their bars (P11's decision D6). D⁰ mass
1864.84 MeV/c² (PDG; P11's brief read the 2026 edition on pdgLive,
*verify*). Mean `PT`: 3226 in the sidebands, 3593 in the window, 4155 for
the D⁰ alone (window minus 1.2 × sidebands; computed).

**The cut `PT` > cut (computed).** N_bkg is 1.2 × a count, so it is not a
whole number. Rule for the script, the slides and `TriggerCut`: counts are
rounded to whole candidates first, and every ratio is computed from the
rounded counts, so a calculator gives the slide's digits.

| Cut (MeV/c) | Kept candidates | Kept share | Seen in window | Sidebands | N_bkg | N_sig | Efficiency | False-alarm rate | Purity | Signal to background |
|--|--|--|--|--|--|--|--|--|--|--|
| none | 91 583 | 100% | 55 112 | 14 496 + 13 318 | 33 377 | 21 735 | 100% | 100% | 39.4% | 0.65 |
| 3 000 | 48 636 | 53.1% | 31 657 | 6 646 + 6 223 | 15 443 | 16 214 | 74.6% | 46.3% | 51.2% | 1.05 |
| 4 000 | 16 776 | 18.3% | 12 568 | 1 645 + 1 540 | 3 822 | 8 746 | 40.2% | 11.5% | 69.6% | 2.29 |
| 6 000 | 3 649 | 3.98% | 2 997 | 256 + 222 | 574 | 2 423 | 11.1% | 1.72% | 80.8% | 4.22 |
| 7 000 | 2 068 | 2.26% | 1 709 | 141 + 121 | 314 | 1 395 | 6.4% | 0.94% | 81.6% | 4.44 |
| 10 000 | 506 | 0.55% | 383 | 41 + 45 | 103 | 280 | 1.29% | 0.31% | 73.1% | 2.72 |

At 6000: the sidebands hold 256 + 222 = 478; 478 × 48 ÷ 40 = 574 (573.6);
removed 19 312 D⁰ (88.9%) and 32 803 random pairs; removed in the window
52 115. Signal to background at other cuts: 6500: 4.28; 7250: 4.41; 7500:
4.19; 8000: 4.03. It is largest at 7000.

**The ± of the kept share (computed):** 3649 ÷ 91 583 = 0.03984;
√3649 = 60.4; 60.4 ÷ 91 583 = 0.00066; so 3.984 ± 0.066% (the ± in two
significant digits, the value to the same decimal). This is the
small-share form of the course's one rule, ± = √n ÷ N × √(1 − share)
(P14's wording; for a small share the last factor is 1). Here
√(1 − 0.03984) = √0.96016 = 0.98, and the full expression gives
0.00066 × 0.98 = 0.00065: 3.984 ± 0.065% (by hand; `p13_data.py` prints
both forms again). Slide 22 shows the small-share form and gives the
factor in its `**If asked:**`; the seminar, which sets the ± beside an
observed spread, uses the full expression.

**The ± of the yield, For the Curious only (computed):** seen 2997 ± 54.7
(√2997); expected 573.6 ± 26.2 (1.2 × √478); the yield 2423 ± 60.7
(√(54.7² + 26.2²)), written 2423 ± 61. As a share of 21 735:
11.15 ± 0.28%. The denominator is a yield too (21 735 ± 308, P11's
number), and the 2423 are among the 21 735, so the two are not
independent; the 0.28% leaves that out.

**Rates (from `docs/research/2026-12-week9-hardware-facts.md`, read 1 Dec
2026, unless marked; every number *verify* on the build day):** bunches
cross every 25 ns: 1 s ÷ 25 ns = 40 000 000 a second = 40 MHz. ATLAS:
40 MHz → 100 kHz (FPGAs, within 2.5 µs; 1 in 400) → about 3 kHz (a farm of
CPUs; 1 in 33); overall 1 in 13 000. CMS: 40 MHz → up to 110 kHz (FPGAs,
about 4 µs; the note gives "about 4 µs (3.8 µs)", and 3.8 is written only
if confirmed for Run 3; 40 000 000 ÷ 110 000 = 364: about 1 in 360) → its
software trigger's output in Run 3 (not in the note). LHCb since 2022:
about 30 MHz of crossings with collisions, all read out, about 5 TB a
second (5 TB ÷ 30 million = about 170 kB a crossing); about 500 graphics
cards keep 1 in 30 to 60 (0.5–1 MHz; 5 TB ÷ 30 = 170 GB a second, a 1 TB
disk full after 6 s; 5 TB ÷ 60 = 83 GB, 12 s); the second level, on CPUs,
writes about 10 GB a second to storage (search: an LHCb paper,
arXiv:2502.09557, "the final output of HLT2 to storage … 10 GB/s"; an LHCb
talk of December 2024 gives 10 GB/s to tape, of which 3.6 GB/s stays on
disk, and a first-level output of about 1.2 MHz in October 2024). The
primary source is to be opened on the build day: the LHCb Upgrade Trigger
and Online TDR (CERN-LHCC-2014-016) or the Computing Model of the Upgrade
LHCb Experiment (CERN-LHCC-2018-014). With it: 5 TB ÷ 10 GB = 500, "1 byte
in 500". Without it, the row, the "1 in 500" and the 10 GB of the answer
slide are dropped. The second level's output in crossings a second is not
sourced and is not shown.

**LHCb in 2011, for one `**If asked:**` only (*verify*, "The LHCb trigger
and its performance in 2011", JINST 8 P04022):** a hardware first level
with at most 1 MHz out, then software that stored about 3 kHz.

**Chips (the makers' pages, as in 2026):** Apple M2 Pro 12 cores, 16 GB;
Nvidia RTX 4090 16 384 cores, 24 GB. 91 583 rows ÷ 16 384 cores = 5.6: six
passes of one comparison (computed).

**Rounds of pairs (computed):** 8 numbers 3 rounds, 7 additions in a row;
16 numbers 4 rounds, 15 additions, sum 80; 32 numbers 5 rounds, 31
additions, sum 155 (the first 32 digits of π); 91 583 numbers 17 rounds
(2¹⁶ = 65 536 < 91 583 ≤ 2¹⁷ = 131 072; log₂ 91 583 = 16.48); a million 20
rounds (2²⁰ = 1 048 576); a billion 30 (2³⁰ = 1 073 741 824).

**Amdahl, the round run (computed):** a run of 100 s, of which 95 s split.

| Cores | The 95 s become | Whole run | Speed-up |
|--|--|--|--|
| 1 | 95 s | 100 s | 1 |
| 12 | 7.92 s | 12.92 s | 7.74 |
| 100 | 0.95 s | 5.95 s | 16.8 |
| 16 384 | 0.006 s | 5.006 s | 19.98 |
| any number | more than 0 | more than 5 s | under 20 |

f = 0.95: 1 ÷ (0.05 + 0.95 ÷ 12) = 1 ÷ 0.1292 = 7.74; ceiling 1 ÷ 0.05 =
20. f = 0.99: 10.81 on 12 cores, ceiling 100. f = 0.5: 1.85 on 12 cores,
1.82 on 10, ceiling 2. f = 0.9: 5.71 on 12 cores, 5 on 9, ceiling 10.

**Amdahl, the measured run (*to measure*; the planning workstation's two
times stand in):** the sum of `PT` repeated 1000 times over the rows: one
process 623 ms, four processes 200 ms. 623 − 200 = 423 ms; four processes
remove three quarters of the part that splits, so that part is
423 ÷ 0.75 = 564 ms and the rest is 623 − 564 = 59 ms;
f = 564 ÷ 623 = 0.905. Through the law: on 4 cores
1 ÷ (0.095 + 0.905 ÷ 4) = 1 ÷ 0.321 = 3.1 (623 ÷ 200 = 3.1); on 12 cores
1 ÷ (0.095 + 0.0754) = 5.87; with ever more cores 1 ÷ 0.095 = 10.5.
Predicted for two processes: 59 + 564 ÷ 2 = 341 ms (For the Curious 1
sets the measured time beside it).

**Times of the sum of `PT` (*to measure* on the lecturer's laptop).** As an
indication only, measured in this session on the planning workstation
(Linux, 16 logical cores, Python 3.14.4, start method `forkserver`): the
loop 0.62 ms; one array operation 0.014 ms; four processes, started each
time, 16.6 ms (27 times the loop); four processes already running 3.2 ms.
The 2026 deck's numbers on the Apple M2 Pro (start method `spawn`):
1.53 ms, 0.018 ms, 91 ms, 1.9 ms. The sum repeated over the rows, one
process against four (this session): 10 passes: 6.2 against 19.7 ms; 30:
18.7 against 25.0; 100: 63.5 against 36.8; 300: 187 against 65; 1000: 623
against 200 (3.1 times). Four processes win from about 4 million additions
on this machine. The sums: 315 863 189.718998 (the loop) and
315 863 189.719001 (four parts): the last digits differ.

**Network (computed unless marked):** 100 Mbit/s = 12.5 MB/s (8 bits to
the byte). 3 926 142 bytes ÷ 12.5 MB/s = 0.31 s. 1 TB = 10¹² bytes ÷
12.5 MB/s = 80 000 s = 22 h; at 1 Gbit/s 2.2 h; at 100 Gbit/s 80 s. A
petabyte at 100 Gbit/s: 80 000 s, 22 h. 3.9 MB in packets of 1500 bytes:
2618 packets. Vilnius–CERN along the surface: 1645 km (great circle,
54.69° N 25.28° E to 46.23° N 6.06° E); light in glass about
200 000 km/s (*verify*); one way 8.23 ms, there and back 16.5 ms;
`ping cern.ch` from Vilnius 46 ms (the 2026 measurement; *to measure*).
91 583 requests × 46 ms = 4213 s = 70 min; one request: 0.046 + 0.31 =
0.36 s; at 1 Gbit/s 0.046 + 0.031 = 0.08 s. 46 ms ÷ 100 ns = 460 000.

**Grid (read on `home.cern/science/computing/grid` and
`/science/computing/data-centre`):** about 1.4 million computer cores and
1.5 exabytes of storage, over 170 sites in 42 countries; over 2 million
tasks a day; more than 12 000 physicists. CERN Data Centre: 450 000
processor cores, 10 000 servers (in slide 51's note). The counts of Tier 1
and Tier 2 sites *verify* on `wlcg.web.cern.ch`.

**The web (all *verify*; `info.cern.ch` answered on 16 Dec 2026 and
refused on 17 Dec with an expired certificate):** Tim Berners-Lee's
proposal, March 1989 (CERN's timeline gives no day); his group leader Mike
Sendall wrote "Vague, but exciting" on its cover (search: CERN's archive
and history pages); `info.cern.ch`, the address of the first website,
online in 1991; the page shown there today is the copy of 1992, restored
in 2013; the software put in the public domain on 30 April 1993.

### 1.4 Opening, question, answer

- **Opening object (slide 4):** the mass histogram of all 91 583 candidates
  beside that of the 3649 with `PT` > 6000 MeV/c, both without error bars.
  The cut keeps 4% of the candidates and loses 89% of the D⁰. Signal to
  background (0.65 → 4.22) is not on this slide: it is built on slides
  17–18.
- **The question, in the notes only:** how the data of one collision gets
  from the detector to a plot on a laptop. `**Ask:**` on slide 4: "The cut
  throws away 89% of the D⁰ the detector was built to record. Who would
  choose it, and why?"
- **Answer slide (54):** one chain on LHCb's own path, with this deck's
  numbers: 30 MHz of crossings with collisions → about 500 graphics cards
  keep 1 in 30 to 60 (0.5–1 MHz) → the second software level → storage
  (about 10 GB a second, if sourced) → Tier 0 at CERN → the grid's sites →
  a file of selected candidates, this lecture's: 91 583 rows, 3.9 MB,
  labelled "LHCb masterclass file" (the year only in the note's
  `**If asked:**`) → a laptop (0.36 s to fetch, about a
  millisecond to sum) → the cut's four counts and the ± of its kept share.
  ATLAS and CMS are on slides 8, 9 and 15 only.
- **Exit object:** the 2 × 2 table of the cut at 6000 MeV/c in the
  course's one layout (truth in the rows, the cut's decision in the
  columns, as P8 and P14 draw it): 2423, 19 312, 574, 32 803.

### 1.5 Handover

- **Receives, each derived again here:** cores (slide 10, a recall line);
  latency and the memory tiers (slide 47, a recall line; `MemoryScale` in
  For the Curious); cost as steps and log₂ (slides 29–30); signal and
  background in a window (slide 17); the 2 × 2 table, truth in the rows
  (slide 19); the ± of a share (slide 22); the logarithmic axis (recall
  lines on slides 8, 16, 41, 45); rows × bytes per row (slide 7); a process
  (slide 32, its caption); a graph of steps with independent branches, as
  jobs that need nothing from each other (slide 50, a recall line).
- **Recall slides (three, the limit):** 17 (window and sidebands), 22 (the
  ± of a share), 30 (log₂ N as rounds).
- **Hands on:** a cut's kept share as a choice (slide 23: no cut is best in
  every column); a graphics card as many small multiply-adds (slide 10;
  received by P14 on its slide 51).
- **Bridge slide:** 27, "Parallel and Sequential **Work**", on the file's
  own rows.
- **The two `**Say:**` lines, neither naming another lecture nor a week
  (no week number and no "last week" in any note).** Data
  slide: "School students use this file in LHCb's masterclass to measure
  the D⁰ lifetime; today the column is `PT`." Answer slide: "The cut at
  6000 was chosen by hand, by reading four counts."
- **Lecture page (the only place where the links between lectures are
  written; lecture titles as links, the notion in brackets, no week
  numbers).** Uses: [Inside a Computer](lecture_2.md) (cores and
  latencies); [Algorithms and Data Structures](lecture_6.md) (steps and
  log₂); [Describing Data and Probability](lecture_8.md) (the 2 × 2
  table); [Uncertainty of a Measurement](lecture_9.md) (the ± of a share);
  [A Signal on a Background](lecture_11.md) (signal and background in a
  window); [Reproducible Workflows and Tests](lecture_12.md) (a graph of
  steps with independent branches, here run as jobs at the same time).
  Used later in: [Machine Learning: from a Threshold to a Language
  Model](lecture_14.md) (a threshold as a choice; a graphics card as many
  small multiply-adds). The link targets follow the manifest's order on
  the build day.
- **Business School block:** slide 3, then slides 26–53, then the recap's
  rows Cores and Machines. Slide 3 goes first because slides 27, 32–35 and
  48 use the column `PT` and the size of the file; for this block the
  lecturer reads it as "one column of 91 583 numbers, 3.9 MB, from CERN
  Open Data record 401", and that sentence is in the lecture page's "For
  the lecturer" block. Slide 54 answers the physics question of slide 4
  and is left out. Slides 10–14 (the chips) can open the block. The block
  is 3 + 64.5 + 1 = 68.5 min without the chips, 78 min with them.

## 2. The main path, slide by slide

Every content slide: a title, the boxes (`card card-primary` with a padding
class), at most one `note-text` caption, the note. At most 25 words of
prose. The column is written `PT` (code type in text, plain in titles) and
"transverse momentum" in words; it has no symbol. Yields are N_sig and
N_bkg; their ratio is "signal to background". Each line below gives the
form, the source and the minutes of the note.

Division follows the style guide's section 5: a rung of `FormulaSteps` (or
a `$$` step) that defines a quantity is a stacked fraction, written here
as `\frac{a}{b}`, and the rung that pushes this deck's numbers through it
keeps the bar; any other arithmetic, in captions, tables, quick checks,
notes and plain rungs, uses ÷; "/" stands on a slide only inside code and
file paths (units such as MeV/c and MB/s: section 9, open point 2). The
fraction bar was laddered in P1, so it needs no rung of its own here.

### Opening (6.5 min)

**1 · Cover** · `layout: cover` · 1 min
- Title from the manifest; aims in words.
- Note: **Ask:** how many cores has your laptop, and how fast is the Wi-Fi in this room? The smallest and the largest go on the board.

**2 · Quote** · `layout: quote` · 0.5 min
- "Vague, but exciting." Mike Sendall, on Tim Berners-Lee's proposal, CERN, March 1989 (*verify* the wording, the place and the date on CERN's own page).
- Note: **Say:** the proposal was a way for physicists at different institutes to read one another's documents; Sendall led the group and wrote this on its cover.
- The line attributed to Seymour Cray (two oxen or 1024 chickens) is not used: it puts a question to the room on a slide, and no primary source was found.

**3 · The Data: K⁻π⁺ Candidates from **LHCb**** · default, `<DataCard>` · adapts L09 "The Data: K⁻π⁺ Pairs from LHCb" · 3 min
- The five rows of 1.2 and the row `1880.649,3000.9534,0.00041271152,1299.1675` with its four values labelled; the row of `PT` lit.
- Note: **Say:** each row is a kaon and a pion found together; pairs from a D⁰ have a mass near 1865 MeV/c², random pairs any mass. Then the `**Say:**` line of 1.5. **If asked:** the record holds a ROOT file; the CSV is its four filled columns in the same row order.

**4 · A Cut on PT Keeps 3649 of 91 583 **Candidates**** · `class: fill` · NEW figure `viz_hardware_cut_before_after.svg` · 2 min
- Two mass histograms on one mass axis (1816–1914 MeV/c², bins of 2, plain steps without error bars): all candidates; those with `PT` > 6000 MeV/c. Labels in the plot: "91 583 candidates", "3649 candidates".
- Caption: "`PT` > 6000 MeV/c: 4% of the candidates kept, 89% of the D⁰ lost."
- Note: **Ask:** the question of 1.4. **Say:** the lecture follows one collision from the detector to this plot.

### Section 1 · The **Trigger** (40.5 min)

**5 · The **Trigger**** · `layout: section` · 0.5 min
- Line: "40 million bunch crossings a second; a small share is stored."

**6 · Bunches Cross Every 25 **ns**** · default, `FormulaSteps` · NEW figure `viz_network_bunch_crossings.svg` (diagram variant: two trains of bunches meeting, a time axis with marks 25 ns apart) · 2 min
- Ladder: the picture; "rate: how many times a second"; rate = `\frac{1}{\text{time between crossings}}`; `\frac{1 s}{25 ns}` = 40 000 000 a second = 40 MHz.
- Terms defined here: bunch crossing, rate.
- Note: **Say:** each crossing is one picture taken by the detector. **If asked:** at LHCb about 30 million of the 40 million slots hold colliding bunches.

**7 · One Second of LHCb Collisions in **Bytes**** · default, `FormulaSteps` · NEW · 2.5 min
- A table of four rows, one per click: this lecture's file, 91 583 rows × 43 bytes = 3.9 MB; one second at LHCb, 30 million crossings × about 170 kB = about 5 TB; a laptop disk of 1 TB, full after 0.2 s; written to storage, about 10 GB a second: 1 byte in 500 (the fourth row only with its source, 1.3).
- Caption: "Bandwidth: the bytes a link or a disk takes per second."
- Note: **Say:** rows times bytes per row, as for any file. Nothing stores 5 TB a second for years, so the choice is made while the data flows.

**8 · The Rate After Each Trigger **Level**** · `class: demo` · NEW `RateFunnel` · 3 min
- Caption: "Trigger: the system that decides, crossing by crossing, what is stored. Each mark on the axis is ten times the one below."
- The bars are labelled "bunch crossings", "after the first level", "stored"; no chip is named yet.
- **Do:** start on ATLAS: 40 MHz, 100 kHz, 3 kHz; "1 in 400", "1 in 33", "1 in 13 000". Drag the first level to 1 in 40: 1 MHz go on, and the next level must keep 1 in 330. Press LHCb: 30 MHz in, 1 in 30: 1 MHz and 170 GB a second go on; a 1 TB disk is full after 6 s.
- **Say:** on a linear axis the last two bars could not be seen. The looser the first level, the more the next one must take.

**9 · The Share of Crossings CMS Keeps at Its First **Level**** · `<QuickCheck>` · NEW · 1 min
- Task: "The first trigger level of CMS keeps up to 110 000 of 40 million crossings a second. One crossing in how many?" On a click: "40 000 000 ÷ 110 000 = 364: about 1 in 360."

**10 · A Laptop CPU and a Graphics **Card**** · default, `grid-2` · L09 slide; the photo `gpu1.webp` stays (a photo, at twice its shown size) · 2 min
- Table: model (Apple M2 Pro; Nvidia RTX 4090); cores (12; 16 384); a core (fast, any program; simple: multiply, add); good at (different steps; one step on many numbers); memory (16 GB, shared; 24 GB of its own).
- Caption (recall line, cores): "Core: the part of a chip that runs one step at a time. 91 583 rows on 16 384 cores: six passes."
- Note: **Say:** a graphics card does not run Python; a program hands it an array and one operation, and the data is copied to the card first. **Ask:** which of the two would you give a sum over a million numbers?

**11 · (clip) `CPU_vs_GPU_Demo.mp4`** · `<VideoPlayer credit="…">` · L09 · 2 min
- Note: **Say:** a CPU paints one dot after another; a graphics card fires all the dots at once. **Ask:** the first level of ATLAS has 2.5 µs for each decision, the same delay every time: could either of these two chips promise that?

**12 · The **FPGA**: Logic Wired for One Computation** · `class: fill` · L09 slide, figure `viz_hardware_fpga.svg` · 2.5 min
- Caption: "FPGA: field-programmable gate array. The same delay every time; a new file rewires it."
- Note: L09's note (four energies added, the sum compared with a threshold; every block works at every tick of the clock).

**13 · Four Kinds of **Chips**** · default · L09 slide · 2 min
- Table: CPU, a few long chains of different steps, a software trigger; GPU (the chip of a graphics card), one step on millions of numbers, LHCb's first trigger level; FPGA, one fixed computation that can be rewired, a fixed delay, the first level of ATLAS and CMS; ASIC, one computation wired for good, a detector's readout chips.
- Terms defined here: GPU, ASIC (FPGA on slide 12).
- Note: **Say:** which chip suits the work depends on how many numbers there are, how independent they are, and how soon the answer is due.

**14 · Which Chip for Which **Work**** · `<QuickCheck>` · NEW (from L09's closing Ask) · 1 min
- Task: "A straight line through ten points; one comparison on 30 million crossings a second; a decision within 2.5 µs, always." On a click: "The laptop's CPU; graphics cards; an FPGA."

**15 · The Trigger Chains of ATLAS, CMS and **LHCb**** · `class: fill` · L09 slide of the same title, figure `viz_hardware_collision_path.svg` (no title inside the plot, colours from the tokens) · 2 min
- Every chip in the figure has been defined on slides 10–13; the rates are those of slide 8.
- Caption: "ATLAS and CMS: FPGAs first, then a farm of CPUs. LHCb: graphics cards first, on every crossing with collisions."
- Numbers in the figure: ATLAS and CMS decide in FPGAs within 2.5 and about 4 µs and keep 1 crossing in 400 and in 360; a farm of CPUs then keeps about 3000 a second (ATLAS); LHCb's 500 graphics cards see every crossing with collisions.
- Note: L09's note, without its Ask (now on slide 11). **Say:** the levels of slide 8, each with the chip that decides.

**16 · Transverse Momentum: the Column **PT**** · `grid-side` · NEW figures `viz_hardware_pt.svg` (diagram: the beam line, one track, its momentum arrow and the part across the beam) and `viz_hardware_pt_hist.svg` (bins of 250 MeV/c, a logarithmic count axis) · 1.5 min
- Numbers: first row 3000.95 MeV/c; median 3049; mean 3449; largest 64 510.
- Caption: "`PT`: the part of the momentum across the beam, in MeV/c. The count axis is logarithmic."
- Note: **Say:** the beams carry no momentum across their own line, so all of it comes from the collision; the decay of a heavy particle gives its products more.

**17 · The D⁰ Peak on a Background of Random **Pairs**** · `class: fill` · recall slide (window and sidebands) · adapts L09 "A Second Example: the D⁰ Meson at LHCb"; the drawing "fit components" of `explainers.py` with this deck's numbers · 3 min
- The mass histogram (1816–1914 MeV/c², bins of 2) with √n error bars, the window 1841–1889 as an accent band, the two sidebands 1816–1836 and 1894–1914 as `--dim` bands, the dashed line through them.
- Numbers, one per click: (1) seen in the window: 55 112; (2) sidebands: 14 496 + 13 318 = 27 814 in 40 MeV/c²; (3) the window is 48 MeV/c² wide: 27 814 × 48 ÷ 40 = 33 377 (N_bkg); (4) N_sig = 55 112 − 33 377 = 21 735; (5) signal to background: 21 735 ÷ 33 377 = 0.65.
- Caption: "Error bar: √n of the count in the bin."
- Note: **Say:** no row says "D⁰"; the yield is a count minus an expected count. The sidebands hold only random pairs; with the same number of them per MeV/c² under the peak, a region 48 wide holds 48 ÷ 40 of their count. Said again in the term list's words: candidate, signal, background, signal window, sideband, yield.

**18 · A Cut on PT, Moved from 0 to 10 000 **MeV/c**** · `class: demo` · `TriggerCut` (L09), relabelled, on `p13_d0_trigger.json` · 5 min (five presses: 3 + 2)
- Caption: "Cut: a candidate is kept only if its `PT` is above a chosen value."
- **Do:** start at "none": 91 583 kept, signal to background 0.65. Press 3000, 4000, 6000: 53.1%, 18.3%, 3.98% kept; 1.05, 2.29, 4.22. Point at "11.1% of the D⁰". Drag to 7000 (4.44) and on to 10 000: 2.72, and 280 D⁰ left.
- **Say:** D⁰ decays carry more `PT` than random pairs, 4155 against 3226 MeV/c on average, so the cut removes more background than signal, and still most of the signal. A trigger makes the same kind of choice, earlier, on every crossing; this cut is made on a file that was already triggered and selected.

**19 · The Cut at 6000 MeV/c as Four **Counts**** · default · NEW; the course's one 2 × 2 table component (the one `TriggerCut` and P14's `ThresholdCounts` use), truth in the rows and the decision in the columns, as P8 and P14 draw it · 2 min
- The table, by clicks: first the column "all" from slide 17; then, as one line under the table, the sidebands after the cut: 256 + 222 = 478; 478 × 48 ÷ 40 = 574, and the column "kept"; then the column "removed", all minus kept.

| In the window | kept, `PT` > 6000 | removed | all |
|--|--|--|--|
| D⁰ (N_sig) | 2423 | 19 312 | 21 735 |
| random pairs (N_bkg) | 574 | 32 803 | 33 377 |
| seen | 2997 | 52 115 | 55 112 |

- Caption: "Truth in the rows, the cut's decision in the columns."
- Note: **Say:** four counts describe any cut: what it kept and what it removed, of what was wanted and of what was not. The kept column is counted as slide 17 counted: seen, the sidebands, the difference. **Ask:** which of the four would the experiment like to be zero?

**20 · Efficiency: the Share of the D⁰ That Is **Kept**** · default, `FormulaSteps` · NEW · 2 min
- Ladder: the D⁰ row of the table lit; in words, "of all D⁰, the share that passed"; efficiency = `\frac{\text{kept D⁰}}{\text{all D⁰}}`; `\frac{2423}{21\,735}` = 0.111 = 11.1%; lost 19 312 ÷ 21 735 = 88.9%.
- Caption: "Efficiency, also called sensitivity or recall."
- The check (rung 5): `TriggerCut` at 6000 showed 11.1%.

**21 · False-Alarm Rate and **Purity**** · default, `FormulaSteps` · NEW · 2 min
- False-alarm rate (in a detector: fake rate) = `\frac{\text{kept random pairs}}{\text{all random pairs}}` = `\frac{574}{33\,377}` = 1.7%. Purity = `\frac{\text{kept D⁰}}{\text{all kept}}` = `\frac{2423}{2997}` = 81%; before the cut 21 735 ÷ 55 112 = 39%.
- Note: **Say:** efficiency and false-alarm rate are read along a row, purity down a column.

**22 · The ± of a Kept **Share**** · default, `FormulaSteps` · recall slide; the drawing "error bar and √n" of `explainers.py` · 2 min
- Ladder: a count n with its ± √n (the drawing, n = 3649: ± 60); in words, "the share inherits the count's ±"; `\frac{n}{N} \pm \frac{\sqrt{n}}{N}`, one symbol per click (n the rows that pass, N all rows, each read aloud); `\frac{3649}{91\,583}` = 0.03984; √3649 = 60.4; `\frac{60.4}{91\,583}` = 0.00066; kept share 3.984 ± 0.066%.
- This is the small-share form of the course's one rule, √n ÷ N × √(1 − share); the factor is in the note, not on the slide.
- Nothing else carries a ± on the main path: the efficiency stays 11.1%. The ± of a yield (a count minus an expected count) is For the Curious 4.
- Note: **Say:** every rung is on the slide: a count, its root, both divided by all rows. **If asked:** times √(1 − share): 0.98 here, so 3.984 ± 0.065%; for a small share the factor is close to 1. **If asked:** the efficiency's ± needs the ± of a difference, which is in For the Curious.

**23 · Kept Share, Efficiency and Purity at Five **Cuts**** · default, `table-compact` · NEW · 2 min
- The table of 1.3 with the columns cut, kept share, efficiency, purity, signal to background; rows 3 000, 4 000, 6 000, 7 000, 10 000 (thin spaces throughout the column, which holds 10 000); the row 6 000 in the accent.
- Note: **Say:** no row is best in every column. The kept share is what the disk must take, the efficiency what is lost, the purity how the plot looks: the cut is a choice. **Ask:** which cut for a disk that holds 20% of the candidates?

**24 · The Efficiency of a Cut at 4000 **MeV/c**** · `<QuickCheck>` · NEW · 1 min
- Task: "At 4000 MeV/c, 8746 of the 21 735 D⁰ are kept. The efficiency?" On a click: "8746 ÷ 21 735 = 40.2%."

**25 · 69 of 91 583 Candidates Lie Below 2500 **MeV/c**** · `class: fill` · NEW figure `viz_hardware_pt_low.svg` (the `PT` histogram from 0 to 6000 MeV/c, bins of 250, a logarithmic count axis, two bars labelled with their counts; no hatch, no drawn edge) · 1.5 min
- Numbers in the plot: 68 candidates between 2250 and 2500 MeV/c; 25 184 between 2500 and 2750; one at 755 MeV/c.
- Caption: "A file holds only what was selected into it: every share here is a share of those candidates."
- Note: **Say:** the record's page says the candidates were "pre-selected using loose criteria" and names no requirement on `PT`; the step in the counts is what the file shows. What a selection removed is absent and leaves no mark. The same holds for the trigger: no analysis sees what the trigger dropped. **If asked:** if the build day finds the selection written down, the slide quotes it with its source.

### Section 2 · Many **Cores** (42 min)

**26 · Many **Cores**** · `layout: section` · 0.5 min
- Line: "Work shared between cores."

**27 · Parallel and Sequential **Work**** · default · the bridge slide; L09's slide of the same title on this deck's rows · 2.5 min

| Work | Each step needs | On many cores |
|--|--|--|
| is `PT` above 6000, for 91 583 rows | only its own row | all at once: parallel |
| 1% interest for 12 months | last month's balance | one after another: sequential |
| the sum of 91 583 values of `PT` | the total so far | parallel, when added in pairs |

- Caption: "100 € → 101.00 → 102.01 → … → 112.68 € after 12 months."
- Terms defined here: parallel, sequential. The third row on a click.
- Note: **Ask:** before the click: which kind is a sum? It looks like the account.

**28 · 32 Numbers Added in **Pairs**** · `class: room` · NEW · 8 min
- A three-step diagram: (1) one student adds 32 numbers in a row, 31 additions; (2) 32 students hold one number each; in every round neighbours add and one of each pair sits down: 16, 8, 4, 2, 1; (3) both timed: 5 rounds against 31 additions; the sum is 155.
- The 8 minutes: standing up and pairing 2; the five rounds and the lone adder, timed, 3; both times on the board and the Ask 3. The cards are on the seats before the lecture starts.
- Props (lecture page, "For the lecturer"): 32 cards with 3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5; the same numbers on one sheet for the lone adder; a phone as a stopwatch.
- Fallbacks, on the lecture page: with fewer than 33 people or little time, the first 16 cards: sum 80, 4 rounds against 15 additions. Seated version: neighbours add their two numbers, write the sum on one card and pass it along the row; a row of eight ends with one card after 3 rounds, and four rows add their four cards at the front in 2 more.
- Note: **Do:** start both at once; write the two times on the board. **Ask:** what did the room wait for between two rounds?

**29 · A Sum in Rounds of **Pairs**** · `class: demo` · `PairSum` (L09), as it is · 3 min (one press; the convention's floor)
- Opens on the 32 numbers of the cards (`:n="32"`).
- **Do:** press "all rounds": 5 rounds, 155, the room's sum.
- **Say:** the same 32 numbers; a machine's round is as long as one addition.

**30 · Rounds Needed for N Numbers: log₂ **N**** · default, `FormulaSteps` · recall slide (log₂ as halvings) · 2 min
- Ladder: each round halves how many numbers are left (32, 16, 8, 4, 2, 1); "log₂ N: the halvings until one is left"; rounds = log₂ N, rounded up; log₂ 32 = 5, because 2⁵ = 32.
- Table: N 8, 32, 91 583, 1 000 000; rounds 3, 5, 17, 20; additions in a row 7, 31, 91 582, 999 999.
- Caption: "2¹⁶ = 65 536 < 91 583 ≤ 2¹⁷ = 131 072."
- Note: **Say:** the caption read aloud: "65 536 is less than 91 583, which is at most 131 072" (< and ≤ are registered earlier, in P4 and P6; read here, not introduced).

**31 · Rounds for a Billion **Numbers**** · `<QuickCheck>` · L09's quick check · 1 min
- On a click: "30: 2³⁰ = 1 073 741 824."

**32 · The Sum of the PT Column as a **Loop**** · default · adapts L15 "One Sum, Written as a Loop" · 2 min
- A static fence, plain Python without an import: `total = 0.0`, `for v in pt:`, `    total += v`, `print(total)`; its output as the laptop prints it. This is the deck's one recall block (style guide, "Mathematics": a loop already built); the only other Python on a slide is the machine check's line on slide 33.
- Table: 91 583 additions; the time on this laptop, named with its model (*to measure*; 2026: 1.53 ms); per row (2026: 16.7 ns).
- Caption: "Process: a running program with its own memory; four processes can run on four cores."
- Note: **Say:** this loop is one process on one core, one addition after another. A time without its machine is not a measurement.

**33 · The Same Sum on Four **Processes**** · `<MachineCheck>` · NEW; replaces L15 "The Sum on Four Processes Is Slower" · 4 min
- The first of the machine check's two slides: the machine's answer beside the hand number where that number first exists (the loop's time, slide 32).
- The table "By hand | The machine": what was asked ("Make this sum faster with multiprocessing"); the tool, the date, whether it ran code; its one line, `parts = pool.map(loop_sum, chunks)`; the two times side by side.
- The slide shows the real run of the build day (section 4).
- Note: **Say:** the room has just shown that a sum splits. **Ask:** by what factor will four processes be faster?

**34 · The Sum of PT Timed Four Ways on One **Laptop**** · `class: fill`, `<MachineCheck part="check">` around the figure · adapts L15's figure `viz_computing_three_ways.svg` (no title inside the plot) · 2.5 min
- The second slide of the machine check: the check (a stopwatch, one process and four, the smallest of five) and its numbers.
- Four bars on a logarithmic axis: the loop; four processes, started each time; four processes already running; one array operation (all *to measure*; 2026: 1.53 ms, 91 ms, 1.9 ms, 0.018 ms).
- Caption: "Apple M2 Pro, 12 cores (the laptop of the measurement). Overhead: the fixed price of splitting: starting the processes, sending the numbers, collecting the results."
- Note: **Say:** the check is a stopwatch: one process and four, the smallest of five runs each. At CERN a trigger algorithm is timed on the trigger's own hardware before it may run. Term defined here: overhead.

**35 · Where Four Processes Become **Faster**** · `class: demo` · NEW `ProcessOverhead` · 3 min
- **Do:** slider at "once over the rows": four processes far slower. Move to 10, 100, 1000 passes: the bars cross (on the planning workstation between 30 and 100 passes, about 4 million additions); at 1000 the readout shows 623 ms against 200 ms, about 3 times, not 4.
- **Say:** the price is fixed and the work grows. Four processes still do not give four times.

**36 · A Run of 100 s, of Which 95 s **Split**** · `class: fill` · NEW figure `viz_network_amdahl_bar.svg` (one horizontal bar of 100 s: "the work on the rows, 95 s" in the accent; "reading the file and collecting the results, 5 s" in `--dim`) · 1.5 min
- Note: **Say:** a picture of where the time goes, with round numbers so that the arithmetic can be done aloud.

**37 · The Same Run on 12 **Cores**** · default, `FormulaSteps` · adapts L15 "Speeding Up One Part" (numbers before letters) · 2.5 min
- The bar again, its 95 s cut into 12 pieces side by side. Steps: 95 s ÷ 12 = 7.92 s; 5 s + 7.92 s = 12.92 s; speed-up = `\frac{\text{time on one core}}{\text{time on 12 cores}}` = `\frac{100}{12.92}` = 7.74.
- Term defined here: speed-up.
- Note: **Ask:** twelve cores, 7.74 times: where did the rest go?

**38 · The Run Time on More **Cores**** · default, `table-compact` · NEW · 2 min
- The Amdahl table of 1.3, a row per click; the last row "any number: more than 5 s, under 20 times".
- Caption: "100 s ÷ 5 s = 20."
- Note: **Say:** from 12 to 16 384 cores, 1365 times the cores, the speed-up grows 2.6 times.

**39 · Amdahl's **Law**** · default, `FormulaSteps` · adapts L09 "Amdahl's Law" · 3 min
- Ladder, one line per click: (1) f, "the share of the work that splits": f = `\frac{95}{100}` = 0.95; (2) the share that does not: 1 − f = 0.05; (3) the run on several cores, as a share of the one-core time: (1 − f) + `\frac{f}{\text{cores}}`; (4) speed-up = `\frac{1}{(1 - f) + \frac{f}{\text{cores}}}`; (5) the number through: `\frac{1}{0.05 + \frac{0.95}{12}}` = `\frac{1}{0.1292}` = 7.74; (6) with ever more cores: `\frac{1}{1 - f}` = 20.
- Symbol card (registry): "f: the share of the work that splits".
- Caption: "Gene Amdahl, 1967."
- f is the deck's one new symbol; "speed-up" and "cores" stay words.

**40 · f of the Sum of PT, from Two Measured **Times**** · default, `FormulaSteps` · NEW; from L15 "Amdahl, Tested", on the two times of slide 35 · 2 min
- Ladder, one line per click (the lecturer's laptop, *to measure*; the planning workstation's numbers below): (1) the sum repeated 1000 times: one process 623 ms, four processes 200 ms; (2) in words: "four processes remove three quarters of the part that splits"; (3) 623 − 200 = 423 ms; 423 ÷ 0.75 = 564 ms split; (4) the rest: 623 − 564 = 59 ms; (5) f = `\frac{564}{623}` = 0.905; (6) through the law: on 12 cores `\frac{1}{0.095 + \frac{0.905}{12}}` = 5.87; with ever more cores `\frac{1}{0.095}` = 10.5.
- Caption: the laptop's model and the date of the measurement.
- Note: **Say:** the law, on this deck's own sum and this laptop's own times: f is measured, not chosen. The 59 ms are the overhead of slide 34 and the parts that run one after another.

**41 · Speed-Up Against the Number of **Cores**** · `class: demo` · `AmdahlLaw` (L09), relabelled · 4 min (four presses: 3 + 1)
- Caption (recall line): "Both axes are logarithmic."
- **Do:** f = 95%, 12 cores: 7.74. Press 16 384: 19.98, under the ceiling of 20. Press "measured": f = 90.5%: 3.1 on 4 cores, as timed; 5.87 on 12; ceiling 10.5. Press 99%: 10.81 on 12 cores, ceiling 100. Press 50%: at most 2.
- **Say:** the dotted line is all of the work splitting; every real program bends away from it.

**42 · Speed-Up When Half of the Work **Splits**** · `<QuickCheck>` · L15's exercise · 1 min
- Task: "Half of a run splits, over 10 cores. The speed-up?" On a click: "1 ÷ (0.5 + 0.05) = 1.82; at most 2."

### Section 3 · Many **Machines** (22.5 min)

**43 · Many **Machines**** · `layout: section` · 0.5 min
- Line: "Data too large to move is computed where it is stored."

**44 · Time to Move a File: Size ÷ **Bandwidth**** · default, `FormulaSteps` · adapts one row of L15 "Memory, Disk, Network: Measured" · 2.5 min
- Ladder: a link of 100 Mbit/s carries 12.5 MB a second (8 bits to the byte); time = `\frac{\text{size}}{\text{bandwidth}}`; `\frac{3.9 MB}{12.5 MB a second}` = 0.31 s.
- Note: **Say:** bandwidth again, as for the disk at the detector: bytes per second.

**45 · Time to Move One **Terabyte**** · `class: fill` · L15 slide, figure `viz_computing_move_1tb.svg` (no title inside the plot) · 2 min
- Caption: "10¹² bytes ÷ 12.5 MB/s = 80 000 s = 22 hours. The axis is logarithmic."
- Bars on a logarithmic axis: 100 Mbit/s 22 h; 1 Gbit/s 2.2 h; 100 Gbit/s 80 s; off the laptop's SSD about 4 min (*to measure*).
- Note: **Say:** a petabyte on a link of 100 Gbit/s: 22 hours again.

**46 · The Limit Set by **Light**** · `grid-side`, `FormulaSteps` · L15 slide; NEW figure `viz_network_light.svg` (a map sketch, Vilnius to Geneva, 1645 km) · 2 min
- Steps on the left, the map on the right: time = `\frac{\text{distance}}{\text{speed}}`; `\frac{1645 km}{200 000 km a second}` = 8.23 ms; there and back: 16.5 ms.
- Caption: "Round trip: a request there and its answer back. Light in glass fibre covers about 200 000 km a second."
- Term defined here: round trip.
- Note: **Say:** no link answers from CERN in less than 16.5 ms, whatever its bandwidth.

**47 · The Round Trip to CERN, **Measured**** · `class: live`, `grid-2` · NEW (the live half of L15 "The Limit Set by Light") · 1.5 min
- Two cards, because the command differs: `🍎 zsh`: `ping -c 4 cern.ch`; `🪟 Git Bash`: `ping cern.ch`; under each, two lines of its recorded output (*to measure*; about 46 ms from Vilnius).
- Caption (recall line, latency): "Measured 46 ms; the limit is 16.5 ms. A read from memory takes about 100 ns: 460 000 times less."
- Note: **Live:** run the command of the lecturer's system and compare with 16.5 ms. **Say:** the cable does not run straight and every router adds a little; a faster link does not shorten this wait. **If asked:** on macOS `ping` runs until Ctrl-C without `-c 4`; on Windows it stops after four answers.

**48 · One Request per Row of the **File**** · `<QuickCheck>` · from L15 "The Limit Set by Light" · 1 min
- Task: "A program asks a server at CERN for the 91 583 rows one at a time, 46 ms each. How long?" On a click: "91 583 × 46 ms = 4213 s = 70 minutes. One request for all rows: 0.046 + 0.31 = 0.36 s."

**49 · A File in Packets from Vilnius to **CERN**** · `class: demo` · NEW `PacketRoute` · 3 min
- Caption: "Packet: a piece of about 1500 bytes, sent on its own; 3.9 MB is 2618 packets."
- The demo adds the two numbers the room already has: the round trip (slides 46–47) and size ÷ bandwidth (slides 44–45). The far end of the route is labelled "info.cern.ch · the address of the first website", with no year: the source gives the address, the first server ran at CERN by the end of 1990, and 1991 is the year the software was released.
- **Do:** opens on 3.9 MB at 100 Mbit/s and 46 ms: 0.046 + 0.31 = 0.36 s, "sending is the larger part". Bandwidth to 1 Gbit/s: 0.08 s, "waiting is the larger part". Press "one request per row": 70 min for the 3.9 MB, the quick check's number, and the faster link does not shorten it. Two presses, 3 min; the terabyte stays on slide 45 (its button is in the component for questions).
- **Say:** two numbers describe a link: how much it carries a second, and how long one answer takes. The web was written at CERN to move documents between institutes: the proposal of the quote slide.

**50 · What a Batch System **Does**** · `class: fill` · adapts L15 "A Cluster Is Shared" and "What the Batch System Does"; NEW figure `viz_network_batch.svg` (diagram variant: laptop → login node → queue → three compute nodes, with the labels "a job script: commands, cores, memory, time", "waits in the queue", "starts on a free node", "output in a log file") · 2 min
- Caption (recall line, a graph of steps): "Job: a program with its request, run with nobody watching. Jobs: steps that need nothing from each other, run at the same time."
- Terms defined here: batch system, job.
- Note: **Say:** hundreds of users share thousands of cores; a program decides who runs where. A job that passes its time or memory limit is stopped. Slurm is the batch system at many universities, HTCondor at CERN.

**51 · The Worldwide LHC Computing **Grid**** · `class: fill`, corner tag "CERN" · the CERN slide · adapts L15 "The LHC Computing Grid"; NEW figure `viz_network_tiers.svg` · 2 min
- A diagram of three tiers: Tier 0, CERN: all raw data on tape, the first reconstruction; Tier 1, national centres: second copies, reprocessing; Tier 2, universities: simulation and analyses. One label ties it to the deck's file: "LHCb's data are recorded at Tier 0; this lecture's 3.9 MB, the LHCb masterclass file, is a selection of them." No year on the slide (section 1.2).
- `note-text`: "About 1.4 million cores and 1.5 exabytes at over 170 sites in 42 countries · wlcg.web.cern.ch".
- Terms defined here: grid, tier.
- Note: **Say:** a tier is a role, not a size; every site runs a batch system of its own. Tier 0 is the CERN Data Centre: 10 000 servers, 450 000 cores, and the tape.

**52 · The Job Goes to the **Data**** · default · L15 slide, cut to a diagram · 2 min
- Two arrows of very different width between a laptop and a site: a job script of a few kilobytes, under a second; a petabyte of data at 100 Gbit/s, 22 hours.
- Caption: "A catalogue says which site holds which file; each job is sent to a site that has its input."
- Note: **Say:** split by files, compute where the data is, merge the outputs: the room's pairs again. Among thousands of jobs some fail and are sent again, so a job must be safe to run twice. **If asked:** LHCb's system is called DIRAC.

**53 · (clip) `WLCG_Grid_Live.mp4`** · `<VideoPlayer credit="CERN, OPEN-VIDEO-2018-041-001">` · L09 · 1.5 min
- Note: **Say:** transfers between the sites in August 2017; the counters at the lower left show about 365 000 running jobs.

**54 · One LHCb Collision, from the Detector to a **Plot**** · `class: fill` · the Answer · NEW figure `viz_network_collision_to_plot.svg` (diagram variant, the chain of 1.4) · 2 min
- The chain on LHCb's own path, each box with its number: 30 MHz of crossings with collisions; 500 graphics cards keep 1 in 30 to 60; the second level; storage; Tier 0; the grid; the file, "LHCb masterclass file · 91 583 rows, 3.9 MB"; the laptop. At its end the table of slide 19 (truth in the rows) with "kept share 3.984 ± 0.066%, efficiency 11.1%".
- Note: the answer to slide 4's question: the cut is the price of a disk of fixed size and of a clean peak. Then the `**Say:**` line of 1.5. **If asked:** the chain shows LHCb's trigger since 2022; the masterclass file holds collisions of 2011 (the portal's masterclass page; LHCb's proceedings say 2012; *verify*), when the first level was hardware (*verify*, 1.3).

**55 · **Recap**** · default · 1 min

| Part | You can now |
|--|--|
| Trigger | say why a trigger exists and which chip decides at each level; give a cut's four counts, its efficiency and the ± of its kept share |
| Cores | tell parallel from sequential work, time a loop on one process and on four, and compute a speed-up and its ceiling from f |
| Machines | estimate a transfer time from size, bandwidth and round trip, and say why a job is sent to the data |

### Mathematics: ladders and recalls

| Notion | Here | Rungs, as consecutive slides | Numbers |
|--|--|--|--|
| Speed-up and Amdahl's law | laddered | 36 the picture (the bar); 37 words and the first number (12 cores); 38 the small case repeated (a table of cores); 39 the symbols, f first, a line per click, the number pushed through; 40 the deck's own measured times through the same expression; 41 the check (`AmdahlLaw` shows 7.74, 19.98 and the measured 3.1); 42 a quick check | 100 s, 95 s, 12.92 s, 7.74, 19.98, 20; 623 ms, 200 ms, f = 0.905, 5.87, 10.5 |
| Window, sidebands, yield | recall slide 17 | the picture; seen; the two sideband counts added; × 48 ÷ 40; the difference; the ratio; the same steps after the cut on slide 19 | 55 112; 14 496 + 13 318 = 27 814; 33 377; 21 735; 0.65; 256 + 222 = 478; 574 |
| Efficiency, false-alarm rate, purity | defined again | 18 the demo; 19 the four counts (truth in the rows); 20 and 21 the ratios with their numbers, efficiency and false-alarm rate along a row, purity down a column; 24 a quick check | 2423, 19 312, 574, 32 803; 11.1%, 1.7%, 81% |
| The ± of a share, ± = √n ÷ N × √(1 − share) (small share: the last factor is 1) | recall slide 22, small-share form; the factor in the `**If asked:**` | the drawing, words, the symbols by clicks (stacked fractions), 3649 and 91 583 through | 3.984 ± 0.066%; with the factor 0.98: 3.984 ± 0.065% |
| The ± of a yield | For the Curious 4 only | seen ± √seen; expected ± 1.2 × √478; added in squares; the remark on the denominator | 2423 ± 61; 11.15 ± 0.28% |
| log₂ N as rounds | recall slide 30 | 28 the room; 29 the demo; 30 words, symbol, numbers; 31 a quick check | 5, 17, 20, 30 |
| The logarithmic axis | recall lines on 8, 16, 41, 45 | "each mark ten times the one below" | – |
| Rate; bytes a second; time = size ÷ bandwidth; time = distance ÷ speed; round trip + size ÷ bandwidth | arithmetic in `FormulaSteps` on 6, 7, 44, 46; the sum of the last two in `PacketRoute` on 49, after both | words, then the numbers | 40 MHz; 5 TB; 0.31 s; 22 h; 8.23 ms; 0.36 s |

Symbol budget: one new symbol, f, with the registry's symbol card on
slide 39, "f: the share of the work that splits" (`notation.json`; in P10
f is the line, so the card is needed). Used with a recall line: n, N, √,
±, log₂, 2^k, N_sig, N_bkg, < (P4) and ≤ (P6, "at most"), read aloud on
slide 30. Not used: p or s as shares of work, S(N), S, B, k or any other
letter for cores or processes, a symbol for `PT`, Σ (the sum is "the sum
of the `PT` column"), μ, i. Every `$$` block is followed by a
`FormulaSteps` block. Fractions: stacked in defining rungs, ÷ elsewhere
(section 2's opening paragraph). Python on a slide: slide 32's loop (the
deck's one recall block) and slide 33's machine-check line; no other code,
since numbers go through `FormulaSteps` (style guide, "Mathematics").

## 3. Demos

Six on the main path (the limit), one with the room, one live. All on the
demo kit (`DemoFrame`, `useDemoSync`, `fmt.js`), data by `src`.

| Slide | Component | Status | Props and data | Opening state |
|--|--|--|--|--|
| 8 | `RateFunnel` | NEW, priority 1 | `src="data/p13_trigger_rates.json"`, `experiment="atlas"` | ATLAS: 40 MHz, 100 kHz, 3 kHz |
| 18 | `TriggerCut` | existing, changed | `src="data/p13_d0_trigger.json"`, `:cut="0"` | no cut, 91 583 kept, 0.65 |
| 29 | `PairSum` | existing, as it is | `:n="32"` | the 32 numbers of the cards |
| 35 | `ProcessOverhead` | NEW, priority 2 | `src="data/p13_overhead.json"` | once over the rows |
| 41 | `AmdahlLaw` | existing, changed | `:f="0.95"`, `:cores="12"`, `measured-src="data/p13_overhead.json"` | 7.74 |
| 49 | `PacketRoute` | NEW, priority 2 | `:size-bytes="3926142"`, `:rtt-ms="46"`, `:mbit="100"` | 0.36 s |
| For the Curious | `MemoryScale` | existing | `view="human"`, `extras` | a register 1 s, the network 4.9 years |

**Changes to existing components.**
- `TriggerCut`: its 2 × 2 readout comes from the course's one shared 2 × 2 table component, the one P14's `ThresholdCounts` uses, in the one layout (truth in the rows: D⁰, random pairs, seen; the decision in the columns: kept, removed, all). It reads, for each cut, the rows in the window and in each sideband from the JSON (counted on the rows by `p13_data.py`) and no longer adds bins; the mass axis 1816–1914 with the three regions as bands at 1841–1889, 1816–1836 and 1894–1914; N_bkg = sidebands × 48 ÷ 40, rounded, and every ratio from the rounded counts (1.3). The readout's S, B and S/B become N_sig, N_bkg and "signal to background" (the registry keeps S for the sum of squared misses); the axis label "`PT` (MeV/c)"; "efficiency" beside "% of the D⁰"; no label calls the cut a trigger; the kit's chrome; the numbers of 1.3 in its header. The design lists it "as it is"; the changes follow from the registry and from P11's window.
- `AmdahlLaw`: prop `p` → `f`; labels "share that splits, f", "cores", "speed-up"; the ceiling "at most 1 ÷ (1 − f)"; the marks "12, a laptop" and "16 384, a graphics card"; no S(N); a button "measured" that sets f to the value of slide 40 (computed from the two times in `p13_overhead.json`) and marks the measured point at 4 cores.
- `PairSum`: none. Its 32 numbers are the room's cards.

**NEW `RateFunnel`.** Draws one horizontal bar per stage on a logarithmic
axis from 1 to 10⁸ crossings a second: "bunch crossings", "after the first
level", "stored"; under the first level's bar the time it has (ATLAS
2.5 µs, CMS about 4 µs). No chip is named: the chips are defined on slides
10–13 and placed on the levels on slide 15. Controls: buttons ATLAS, CMS,
LHCb, each setting the slider to that experiment's real value; a slider
"the first level keeps 1 in …" from 10 to 10 000 (steps of 1, 2, 5, and
the real values 30, 60, 360, 400, each marked on the track with its
experiment); `reset`. Printed: the rate of each stage; the share kept at
each step and overall ("1 in 400", "1 in 33", "1 in 13 000"); when the
slider moves, the rate that goes on and the share the next level must then
keep to store the same rate (ATLAS at 1 in 40: 1 MHz, "1 in 330"). For
LHCb the first bar is 30 MHz, and a second line gives bytes: 5 TB a second
in; after the first level 5 TB ÷ the slider's number (1 in 30: 170 GB a
second, a 1 TB disk full after 6 s; 1 in 60: 83 GB, 12 s); what storage
takes (about 10 GB a second, shown only with its source). LHCb's "stored"
bar in crossings a second is drawn only if that rate is sourced.
Instruction: "Press an experiment; loosen or tighten its first level and
read what the next stage must take." Data: the typed, sourced table of
`p13_data.py`.

**NEW `ProcessOverhead`.** Draws three bars on a logarithmic time axis in
ms: a Python loop, one array operation, four processes. Control: a slider
"passes over the rows" through the measured points 1, 3, 10, 30, 100, 300,
1000 (91 583 to 91.6 million additions); `reset`. Printed: the three
times; "four processes ÷ loop"; the fixed price (the four-process time at
one pass); "four processes are faster from … additions". The slider stops
only at measured points, so every number shown was measured. Under the
plot, small, on one line: the machine, the system by its short name, the
Python version and the date (the start method stays in the file and in the
slide's note). Colours as in the figure of the four times: the loop C1,
four processes C2, the array operation C3. Data: `p13_overhead.json`; its
times at 1000 passes are the two times of slide 40. Instruction: "Give the
processes more work; compare the two bars." (horizontal bars do not cross).
If it is not built in time, slide 34's figure and a table of the seven
points stand in.

**NEW `PacketRoute`.** Shown after the round trip and size ÷ bandwidth
have each had their slide. Draws a line from Vilnius to CERN (1645 km)
with routers on it (three diamonds, a drawing: no router was counted, so
no number of routers is printed; the recorded ping came back with ttl=48,
about 16 routers from a start of 64), the far end labelled
"info.cern.ch · the address of the first website", the file as a row of packets leaving one
after another, and a time bar in two parts, "waiting for the answer" and
"sending the bytes". Controls: a slider for the bandwidth (10 Mbit/s to
100 Gbit/s in steps of 1, 2, 5); a slider for the round trip (16.5 ms,
the limit set by light, to 300 ms; opens at 46); buttons "3.9 MB" and
"1 TB"; a switch "one request / one request per row"; `reset`. Printed:
the packets (2618; with one request per row 91 583, one per answer); the transfer time = round trip + size ÷ bandwidth with
both terms (0.046 + 0.31 = 0.36 s; 22 h for 1 TB); in words, which part is
the larger. The model is stated in the header and the note: one wait, then
the bytes at the full rate; no slow start, no lost packets. Instruction:
"Change the link, then the file; read which part is the larger."

**With the room (slide 28), 8 min.** Expected: the sum 155; 5 rounds
against 31 additions. The room wins only if a round takes under a fifth of
the lone adder's time; if the lone adder wins, that is slide 34's
overhead, seen in the room. Fallbacks (16 cards; seated) on the lecture
page.

**Live (slide 47).** `ping -c 4 cern.ch` on macOS, `ping cern.ch` in Git
Bash: about 46 ms from Vilnius. The recorded output of both stays on the
slide if the network fails.

**Skip list, in this order:** `PacketRoute` (49, 3 min; its numbers are on
44, 45, 47 and 48); the clip of slide 11 (2 min; its Ask moves to slide
10); slide 23 (2 min); slide 15 (2 min).

## 4. Machine check and CERN link

**Machine check (two slides, 33–34, minutes 68 to 74.5 of 116.5).**
Slide 33 sets the machine's answer beside the hand number where that
number first exists (the loop's time of slide 32); slide 34 is
`part="check"`, where the checking numbers (the stopwatch times) exist,
42 min before the end.

- As a student writes it: the loop pasted, then "Make this sum faster with
  multiprocessing."
- As a specification: "This loop adds 91 583 floats, the column `PT` of
  `D0_KPi.csv`, in about 1 ms on an Apple M2 Pro (12 cores, Python 3.14).
  Would splitting it over processes make it faster? Give the code, time one
  process and four on the same machine, the smallest of five runs each, and
  say from how much work four processes win."
- Tools: the free chat tools the room uses, each run on the build day;
  recorded: the tool, the date, whether it ran code or only wrote it. Five
  runs of the first prompt; their spread is shown where it is not zero.
- Expected, as an expectation and not a transcript: code with `Pool(4)`
  and `pool.map` over four chunks, offered as faster; timed, it is tens of
  times slower than the loop (27 times on the planning workstation, 60
  times in the 2026 deck). Also likely: no `if __name__ == "__main__":`
  line, which the code needs on macOS and Windows, and on Linux since
  Python 3.14 (the default start method there was `forkserver` in this
  session). If the tool answers that four processes will be slower, the
  slide shows that answer and the timing that confirms it.
- The check: one process and four, both timed on one machine, the smallest
  of five; the two sums compared (they differ in the last digits).
- The full prompts, the code and the answers go into the "Lecture notes" of
  the lecture page. The one line allowed on the slide is the `pool.map`
  line.
- The CERN practice, in slide 34's note: a trigger algorithm is timed on
  the trigger's own hardware before it may run.

**CERN link (slide 51, and the lecture's line).** The CERN slide is the
WLCG (51), with the corner tag, the address in its `note-text` and a label
that places this lecture's file on the tiers. The lecture's line runs
through the triggers (slides 8 and 15), the batch system and the grid
(50–53) and the answer (54). The web is two dated lines: the quote of
slide 2 (March 1989) and the label at the far end of `PacketRoute` (the address, no year);
the page itself is For the Curious 12. Addresses: `wlcg.web.cern.ch`
(answered on 16 Dec 2026); `home.cern/science/computing/grid` and
`home.cern/science/computing/data-centre` (numbers read);
`opendata.cern.ch/docs/lhcb-masterclass` (read 17 Dec);
`opendata.cern.ch/record/401` (504 on 16 Dec: to open on the build day);
`info.cern.ch` (read 16 Dec; an expired certificate on 17 Dec).

## 5. Recap, For the Curious, Check Yourself, glossary

**Recap:** slide 55; its row labels are the section keywords: Trigger,
Cores, Machines.

**For the Curious (0 min).** The Data Centre clip is not in the deck (the
lecturer, 8 Dec 2026: "Don't need slide 18"; its two numbers are in slide
51's note). With two clips on the main path, the deck's third clip is the
Willow clip of item 11.

1. "The Two Times Predict a **Third**": the check of slide 40. From 59 ms that do not split and 564 ms that do: on two processes 59 + 564 ÷ 2 = 341 ms predicted; the measured time beside it (*to measure*, from `p13_overhead.json` with a point at two processes). The 2026 run as an indication: 1.964 s and 1.044 s on 1 and 2 processes gave 1.840 s and 0.124 s; predicted for 4: 0.584 s, measured 0.586 s; for 8: predicted 0.354 s, measured 0.406 s.
2. "A Mean of Means Is Not the **Mean**": L15 "What Splits and What Does Not", on `PT`: the first 10 000 rows average 3474.8 MeV/c, the other 81 583 average 3445.8; the mean of the two means is 3460.3; the mean of all rows is 3448.9 (computed). A sum and a count merge from parts; a median does not.
3. "The Sum Changes in the Last **Digits**": L15 slide; 315 863 189.718998 against 315 863 189.719001 (*to measure* on the laptop).
4. "The ± of a Yield After a Sideband **Subtraction**": NEW, `FormulaSteps`, the numbers of 1.3: seen 2997 ± √2997 = 2997 ± 54.7; sidebands 478 ± √478 = 478 ± 21.9, × 48 ÷ 40: 573.6 ± 26.2; the difference, the two ± added in squares: √(54.7² + 26.2²) = 60.7; N_sig = 2423 ± 61; as a share of 21 735: 11.15 ± 0.28%. Last line: "21 735 is a yield with a ± of its own, and the 2423 are among them: the full ± is larger work." Recall caption: "Independent uncertainties add in squares."
5. "One Access, from a Register to **CERN**": `MemoryScale` in human time with the network row.
6. "The High-Luminosity LHC: 200 Collisions per **Crossing**": from the research note: from June 2030; the first level of ATLAS 1 MHz within 10 µs, of CMS 750 kHz within 12.5 µs.
7. "Clocks That Agree Within a Nanosecond: White **Rabbit**": developed at CERN, open hardware (`ohwr.org`).
8. "The CERN Open Hardware **Licence**" (`ohwr.org/cernohl`).
9. "One Software Folder for Every Site: **CVMFS**": `/cvmfs`, read-only, one numbered release at every site (from L15 "The Job Goes to the Data").
10. "Simulated Collisions: **Geant4**" (`geant4.web.cern.ch`).
11. "Quantum **Chips**": the quantum row of L09 "Current Directions in Hardware" as a table: Google Willow, 105 qubits, December 2024; the CERN Quantum Technology Initiative (`quantum.cern`); then the Willow clip.
12. "The First Website: **info.cern.ch**": a vector drawing of the page as the figure, no quoted prose; three dated lines: "March 1989: Tim Berners-Lee's proposal at CERN"; "1991: info.cern.ch online; the page shown is the copy of 1992"; "30 April 1993: the software put in the public domain" (all *verify*).

**Check Yourself (`<MCQ>`, 0 min; the right answer first here, shuffled in the deck):**

1. A trigger keeps 100 000 of 40 million crossings a second. The share kept? 1 in 400 · 1 in 40 · 1 in 4000 · 1 in 2.5
2. Which chip gives the same delay for every decision? An FPGA · a CPU · a graphics card · an SSD
3. A cut keeps 8746 of 21 735 D⁰. Its efficiency? 40% · 18% · 60% · 2.5
4. 90 s of a 100 s run split over 9 cores. The speed-up? 5 · 9 · 10 · 4.5
5. 1024 numbers are added in pairs. How many rounds? 10 · 512 · 1023 · 32
6. 1 GB over a link of 100 Mbit/s takes? 80 s · 10 s · 8 s · 22 h

**Glossary: 25 rows, the limit of the house rule (8–25).**

- First defined here (`terms.json`, week P13), 18 rows: bunch crossing,
  rate, trigger, kept share, GPU, FPGA, ASIC, parallel, sequential,
  speed-up, Amdahl's law, overhead, batch system, job, grid, tier,
  bandwidth, packet. (The design's term list has "rate" under P4 as well;
  `terms.json` keeps one of the two rows. "Round trip" is defined in slide
  46's caption and is not a term of the list.)
- Defined again here, 7 rows, in the list's words: candidate, signal,
  background, sideband, yield, efficiency (sensitivity), purity.
- Recalled on a slide in the list's words, with no row in this deck's
  glossary (they stay with their first decks and in the workbook's A–Z
  page): core, process, latency, logarithmic axis, order of magnitude,
  log₂, invariant mass, signal window, cut, 2 × 2 table, false-alarm rate
  ("fake rate" in a detector).

## 6. The seminar

Page `seminar_13.md`, `<!-- ~120 min -->`, started from the parked
`lectures/workbook/parked/seminars/seminar_15.md` (its sections 3, 4, 5 and
7; its section 6, the job in the background, becomes the optional end).
Library of the week: **pyarrow** (Parquet, through pandas). NumPy is
already in `analysis`; `multiprocessing` and `time` are standard library.
Question of the day: "How long does this laptop need for one month and for
one year of New York taxi trips, and do four processes help?" The page
writes "processes" for how many run at once, never a letter.

**Part 1 · Set up (15 min).** A new, empty folder `computing-s13`. The
environment block is copied from `docs/seminar-page-recipe.md`, the fixed
Part 1 block every seminar uses; its form (P7's single replacing line or
the two-branch form) is decided there after a test on Windows and macOS,
and this page takes whichever is chosen. Its contents for this week:
`python=3.14`, the week's library pyarrow (with pandas and numpy),
conda-forge, then `conda activate analysis`, then
`conda env export --from-history > environment.yml`. Until the recipe
decides, the two-branch form stands in:

- `analysis` exists (`conda env list` shows it): `conda install -n analysis -c conda-forge python=3.14 pandas numpy pyarrow`, then `conda activate analysis`.
- it does not: `conda create -n analysis -c conda-forge python=3.14 pandas numpy pyarrow`, then `conda activate analysis`.
- then: `conda env export --from-history > environment.yml`.

The number of cores: `python -c "import os; print(os.cpu_count())"`. The
lecture's file fetched with `curl -O` from its public address; the speed
under "Dload" written down. Check: `(analysis)` in the prompt;
`environment.yml` in the folder; the cores and the download speed on
paper.

**Part 2 · Showcase (50 min), run by the lecturer.** Each example is a
complete script with its real output (computed on the build day; the page
says that times differ per laptop), **Notice:** and **Ask the room:**.

1. **The sum of `PT`, five times (the lecture's file).** Idea: a time has
   noise; the smallest of five is kept. Code: the column read with `csv`,
   the loop inside `time.perf_counter()`, five runs; then the sum and the
   count of the first 10 000 rows and of the other 81 583. Output: five
   times and the sum 315863189.719 (this session: 0.62 ms); the two sums
   and the two counts. **Notice:** the two sums add up to the whole sum
   and the two counts to 91 583, so the mean of all rows, 3448.9, follows
   from the parts; the two means are 3474.8 and 3445.8, and their mean,
   3460.3, is not the mean of all rows. Sums and counts merge from parts;
   means do not. Part 3's check uses this.
2. **The machine check, live.** The prompt "Make this sum faster with
   multiprocessing" typed into an LLM, then the specification of section 4;
   both answers saved as scripts and timed. Output: the two times.
   **Ask the room:** which of the two do you trust, and what would you
   check first? **Notice:** `if __name__ == "__main__":`, and functions at
   the top level of the file.
3. **One step vectorised.** Idea: one array operation replaces the loop.
   Code: `numpy.loadtxt` of the column, `pt.sum()`, the cut as
   `(pt > 6000).sum()`. Output: the time (this session 0.014 ms, 44 times
   faster than the loop), 3649 kept, the time per row in ns.
4. **A job worth splitting: the ± of the kept share by resampling.** Idea:
   2000 independent draws split over processes, and two measured times give
   f. Code: a function that draws 91 583 rows with replacement and returns
   the kept share; `Pool(processes).map` over 2000 seeds, run with 1, 2
   and 4 processes. Output: the spread of the 2000 shares beside the
   course's rule, √n ÷ N × √(1 − share) = 0.065% (the full expression,
   since it stands beside an observed spread; 200 draws in this session
   gave 0.073%); the three
   times; from the times on 1 and 4 processes the part that splits and f,
   by the lecture's steps (the difference ÷ 0.75), and the predicted time
   for 2 processes beside the measured one.
5. **CSV against Parquet on one month of taxi trips.** Data: the
   yellow-taxi trips of January 2024, NYC Taxi and Limousine Commission,
   `https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet`:
   49 961 641 bytes, 2 964 624 rows, 19 columns (the file's footer read in
   this session); terms *verify* on the TLC's trip-record page. Code: the
   download timed and compared with size ÷ the speed of Part 1;
   `pandas.read_parquet` timed; the table written with `to_csv` and its
   size; `read_csv` timed; `read_parquet(columns=["trip_distance",
   "total_amount"])` timed. Output: two sizes and four times.

**Library card:** `time.perf_counter`, `os.cpu_count`,
`multiprocessing.Pool` and `Pool.map`, `numpy.loadtxt`, `ndarray.sum`,
`numpy.random.default_rng`, `pandas.read_parquet` (and `columns=`),
`DataFrame.to_csv`, `pandas.read_csv`.

**Part 3 · The problem, in pairs, LLMs expected (40 min).** Not the
lecture's file: the green-taxi trips of 2024, twelve Parquet files at
`…/trip-data/green_tripdata_2024-MM.parquet` (January: 1 362 284 bytes,
56 551 rows, 20 columns, read in this session; June 1 326 194 and December
1 312 306 bytes), fetched by the pair's own code. Question: which month of
2024 had the longest mean trip, what is the mean over the year, and how
long would this laptop need for every month since the files begin, with one
process and with four?

- **Predict** (written before any code): the download time of the twelve
  files from the speed of Part 1; whether four processes will be faster
  for twelve files of about 1.3 MB; the year's mean distance, to one
  digit.
- **Solve:** one function per month that returns the count and the sum of
  `trip_distance`, and how many rows have a distance of 0 or above 100
  miles (the file has no mark for a doubtful value); the twelve months with
  one process and with four, each timed, the smallest of three.
- **Check the machine's work:** the LLM's parallel version timed against
  the plain one; the twelve counts added against the count of all rows; the
  year's mean from the sums and counts against the mean of the twelve
  monthly means (they differ, as the two means of example 1 did; say
  why); f from the times on 1 and 4 processes, and the ceiling it sets.
- **Hand in (the recipe's fixed block):** the script, which prints the
  table (month, rows, mean distance), the two times, f and the estimate
  for all months; `environment.yml`; one result line (the longest mean
  trip's month, the year's mean, the time for all months on one process
  and on four); and the check log, three lines, "the prediction, the
  check, its number", added to the pair's `AI_USE.md`, kept from
  Seminar 1 on.
- Folded hints (the address pattern in a loop; `Pool.map` needs a function
  at the top level) and a folded solution with its real output.

**Part 4 · Show and discuss (15 min).** Three questions: whose four
processes were slower, and what was the fixed price; f across the room's
laptops; whose mean of means differed from the mean, and by how much.

**Your project (optional, 15 min).** Time the one command that rebuilds
your analysis; find its slowest step with `time.perf_counter()`; write the
time, the machine and the date into the README. No course example is
framed as the student's project.

**If the taxi data's terms do not allow the use:** example 5 writes the
Vilnius station file (NOAA NCEI, GHCN-Daily, 6.1 MB as CSV) to Parquet
itself and compares the two reads; the problem then uses twelve station
files.

## 7. Timing and facts to verify

**Timing by the notes, on the course's one convention** (shared brief): a
demo slide 3 min plus 1 per predicted press beyond three; a
`FormulaSteps` slide 2 to 3; the room 5 to 8, stated; clips counted. Aim
110 to 118.

| Part | Slides | Minutes |
|--|--|--|
| Opening | 1–4 | 6.5 |
| Trigger | 5–25 | 42.5 |
| Cores | 26–42 | 44.5 |
| Machines, answer, recap | 43–55 | 23 |
| **Main path** | **55** | **116.5** |

The re-timing against the revision before it (111.5 min): slide 18 from
3.5 to 5 (five presses); slide 29 from 1.5 to 3 (the demo floor); slide 41
from 3 to 4 (four presses); slides 21 and 46 from 1.5 to 2 (the
`FormulaSteps` floor); slide 49 stays at 3 because its `**Do:**` drops the
terabyte press (slide 45 shows the terabyte) and keeps two. Slides 8
(two presses) and 35 (three) stay at 3.

Inside it: the data card 3; the machine check 6.5 (minutes 68–74.5); the
CERN slide 2; six demos 21 (3 + 5 + 3 + 3 + 4 + 3); with the room 8,
stated (the convention's upper end; the cards are on the seats before the
lecture); two clips 3.5; six quick checks 6; three recall slides 7; one
live slide 1.5. The last new idea (slide 52) ends at minute 112; the clip,
the answer and the recap take the last 4.5. 55 slides, inside the design's
50 to 62. The seminar: 15 + 50 + 40 + 15 = 120 min.

Changes of the first revision to the path (before the re-timing above): out, the Data Centre clip (2.5 min)
and the slide on the first website (2 min); in, slide 40 (f from two
measured times, 2 min) and slide 47 (the live half of the light slide,
whose 3 min are now 1.5 + 1.5); slide 28 from 5 to 8 min, slide 29 from 3
to 1.5, slide 15 (the trigger chains, moved behind the chips) from 3 to 2,
slide 17 from 2.5 to 3, slide 22 from 2.5 to 2.

**Decided before the build: the mass window.** This deck uses P11's window
(1841–1889) and sidebands (1816–1836, 1894–1914), so the file gives one
D⁰ yield in both decks, 21 735, and the 2 × 2 thread runs on one set of
numbers: signal to background 0.65 → 4.22, efficiency 11.1%. Every number
of 1.3 and of slides 4 and 17–24, the `TriggerCut` header and quiz 3 are
computed with it; `p13_d0_trigger.json` is generated with it. What follows
outside this file, for the session that owns the design: its P13 opening
line reads "0.78 to 4.95" (now 0.65 → 4.22; this deck's opening slide no
longer shows either), and it lists `TriggerCut` "as it is". If the
lecturer prefers `TriggerCut`'s old window (1846–1884), section 1.2 must
say that the facts of the data card are shared with P11 and the window is
not, and 1.3 returns to 20 942, 26 698, 0.78 → 4.95.

**Facts to verify or measure before the deck is built.**

1. Record 401: title, maker, licence (CC0 1.0 mark) and file
   (`MasterclassData.root`, 1 289 541 bytes) were opened by P11 on 17 Dec
   2026 and are written once in `datasets.json` (`lhcb-d0-401`); left to
   check here: the public address of the CSV.
2. The year of the file's collisions, for slide 54's `**If asked:**` only
   (2011 on the portal's masterclass page, 2012 in LHCb's proceedings; the
   record names none), and whether the masterclass's selection is written
   down anywhere (a requirement on `PT`, slide 25).
3. The PDG edition for 1864.84 MeV/c².
4. Every trigger number of 1.3 on the experiments' own pages: ATLAS
   100 kHz, 2.5 µs and about 3 kHz; CMS up to 110 kHz, "about 4 µs"
   against 3.8 µs for Run 3, and its software trigger's output; LHCb
   30 MHz, about 500 graphics cards, 1 in 30 to 60, 5 TB a second.
5. LHCb's bytes written to storage a second (about 10 GB): the primary
   source opened (CERN-LHCC-2014-016 or CERN-LHCC-2018-014, or a Run 3
   LHCb paper); the split between tape and disk; the second level's output
   in crossings a second. Without a source the row of slide 7, the "1 in
   500" and the 10 GB of slides 8 and 54 are dropped.
6. The share of the 40 million slots that hold colliding bunches.
7. LHCb's trigger in 2011 (1 MHz after a hardware level, about 3 kHz
   stored), for slide 54's `**If asked:**`.
8. The source and terms of `CPU_vs_GPU_Demo.mp4` (its manifest entry has no
   notes), the credit lines of the two main-path clips and of the Willow
   clip.
9. The quote: Sendall's words, where he wrote them and the date, on CERN's
   own page.
10. All times, on the lecturer's laptop, with the machine, the system, the
    Python version and the start method recorded: the loop, one array
    operation, four processes (started each time; already running), the
    seven points of `ProcessOverhead` and one at two processes, the two
    times of slide 40 and the f they give, the SSD's rate.
11. `ping cern.ch`: the time from Vilnius and two lines of output, recorded
    on macOS (`ping -c 4`) and in Git Bash on Windows.
12. The speed of light in glass (about 200 000 km/s); the 1645 km.
13. WLCG: the counts of Tier 1 and Tier 2 sites; home.cern's numbers (1.4
    million cores, 1.5 exabytes, 170 sites, 42 countries; the Data Centre's
    450 000 cores and 10 000 servers) again on the build day.
14. The web: March 1989; `info.cern.ch` online in 1991; the page shown is
    the copy of 1992, restored in 2013; 30 April 1993; the present address
    of CERN's page on the birth of the web; `info.cern.ch`'s certificate.
15. The machine check's real runs, five times, on the build day.
16. The numbers of For the Curious: the High-Luminosity LHC, White Rabbit,
    the version of the open hardware licence, Geant4, Willow.
17. The TLC's terms of use for the trip records; the sizes and row counts
    of the twelve green files; pyarrow on conda-forge for Python 3.14 on
    win-64 and osx-arm64; Part 1 as the recipe's fixed block decides it,
    and, if that is the two-branch form, that `conda install -n analysis`
    leaves the environment's other packages in place.
18. Every number of 1.3 printed again by `p13_data.py` with P11's window,
    equal to P11's 55 112, 33 377 and 21 735; the mean `PT` of the D⁰
    alone (4155 MeV/c); the kept share's ± in both forms (0.066% and, with
    √(1 − share), 0.065%).

**Gates.** `pnpm qa --only 13-from-a-laptop-to-the-grid` with the style
checker failing; `pnpm timing:check`; `scripts/check-demos.mjs`;
`node scripts/slide-words.mjs 13-from-a-laptop-to-the-grid --max 25`;
`mkdocs build --strict` without `-q`; the screenshots read as contact
sheets, slides 17, 19, 39 and 40 at every click; every heavy render inside
`flock /tmp/slidev-stage-shots.lock`. The deck has no runner block (its
code cannot be timed in a browser), so `pnpm qa:runners` has nothing to
press.

**House rules restated.** No library call on a slide except the machine
check's one line; Python only on slides 32 (the recall block) and 33;
fractions stacked in defining rungs, ÷ elsewhere, "/" only in code and
paths; no space before %, thin spaces from five digits; no question-first slide; no slogan; no other lecture
named in visible text or in a `**Say:**` line; no forward reference;
U+2212; every figure vector, the one photo at twice its shown size; zsh
and Git Bash in one card except on slide 47, where the command differs;
`python` never `python3`; the deck sends nobody to a file or to the
workbook.

## 8. Critic notes

All 26 points of the review are taken. These are the places where the
revision differs from the fix as it was written, and why.

- **Point 2 (the answer chain).** Taken, with one addition. The file's
  collisions were recorded in 2011 (2012 in one source), before LHCb's
  graphics-card trigger of 2022, so a chain of the 2022 trigger ending in
  this file would be wrong the other way. Since the coherence fixes
  (section 9, fix 5) the file's box reads "LHCb masterclass file" with no
  year, as the shared data card does, and the note's `**If asked:**` gives
  the year (2011, or 2012 in one source) and the 2011 trigger.
- **Point 3 (slide 18's title).** Neither proposed title: "A Cut on PT"
  would nearly repeat slide 4's title. The title says what the demo does,
  "A Cut on PT, Moved from 0 to 10 000 MeV/c"; the `**Say:**` line is
  added as asked.
- **Point 4 (the measured f).** A slide of its own (40), not a rung on 39:
  slide 39 already has six clicks, and getting f from two times takes four
  small steps. The numbers are the planning workstation's until the
  laptop's are measured.
- **Point 6 (the trigger slides).** Reordered as proposed, with the chains
  figure last. The quick check is kept but asks about CMS's first level
  (1 in 360), a number the demo's `**Do:**` does not show, so the three
  ATLAS rates are no longer shown three times.
- **Point 9 (two significant digits).** The share is 3649 ÷ 91 583 =
  3.984%, not 3.980%: written "3.984 ± 0.066%". The efficiency's ±
  (11.15 ± 0.28% with P11's window) is in For the Curious only.
- **Point 11 (slide 3's `**Say:**` line).** The masterclass uses the file
  to measure the D⁰ lifetime, not the peak; the line says so.
- **Point 14 (the web).** The slide is gone; the WLCG slide is the CERN
  slide. The dated line sits as the label at the far end of
  `PacketRoute`'s route and in the quote of slide 2, because slides 44 and
  49 each have their one caption already; the page is For the Curious 12.
- **Point 15 (the room).** 8 min is over the design's 5 min for a "with
  the room" slide; the brief keeps 8 and says where they come from.
- **Point 17 (slide 34's caption).** The caption names the laptop and
  still defines "overhead": the deck has no other slide for that term.
- **Point 18 (slide 5).** The section title is "The **Trigger**" (the
  house form is words plus one bold keyword); the recap's row is
  "Trigger".
- **Point 20 (glossary).** "Rate" stands in the design's term list under
  both P4 and P13; that is noted in section 5 for whoever writes
  `terms.json`.
- **Point 22 (10 GB a second).** A search found the number in an LHCb
  paper and an LHCb talk; neither page was opened here, so it stays
  *verify* with the rule that the row is dropped without a source.
- **Point 23 (slide 25).** The portal's masterclass page was read: "pre-
  selected using loose criteria", no requirement on `PT`. The slide shows
  the two counts on either side of 2500 MeV/c and draws no edge.
- **Point 25 (a mean of means).** The seminar's example 1 carries it as a
  **Notice:** with the two numbers; slide 27 keeps three rows, since the
  bridge slide already defines two terms.

## 9. Cross-course coherence fixes (17 December 2026)

What the twelve fixes changed in this brief, and what stays open for the
shared briefs.

1. **The 2 × 2 table.** Slide 19 transposed to the course's layout (rows
   D⁰, random pairs, seen; columns kept, removed, all) with the caption
   "Truth in the rows, the cut's decision in the columns."; slide 20 lights
   the D⁰ row; slide 21's note reads efficiency and false-alarm rate along a
   row, purity down a column; the exit object is 2423, 19 312, 574, 32 803;
   `TriggerCut` takes its readout from the shared 2 × 2 component that
   `ThresholdCounts` uses.
2. **Division.** Defining rungs and the rung that pushes numbers through
   them are stacked fractions (`\frac`) on slides 6, 20, 21, 22, 37, 39, 40,
   44, 46; ÷ in 1.3, slide 17's note, slide 42's quick check and
   `AmdahlLaw`'s ceiling label; no "/" left in a formula.
3. **Percent and thousands.** No space before % anywhere; four-digit
   numbers closed except in the columns of 1.3's cut table and slide 23's
   cut column, which hold five-digit numbers.
4. **The ± of a share.** Slide 22 keeps √n ÷ N with the `**If asked:**`
   "times √(1 − share): 0.98 here" (3.984 ± 0.065%, by hand, to be
   reprinted by `p13_data.py`); the seminar's comparison with the observed
   spread uses the full expression; the ladder table names the one rule.
5. **The D⁰ data card.** The `datasets.json` entry `lhcb-d0-401`; licence
   CC0 1.0 as P11 opened it; no year and no branch count on the card; the
   answer slide's box and slide 51's label read "LHCb masterclass file",
   and the year moved to slide 54's `**If asked:**`.
6. **Notation.** f has the registry's symbol card on slide 39; < and ≤ are
   read aloud on slide 30 as recalls.
7. **Hand-ons.** Slide 50's caption carries the recall line "Jobs: steps
   that need nothing from each other, run at the same time" (Slurm and
   HTCondor moved to the note); Receives and the lecture page's "Uses" name
   P12's graph of steps. The graphics-card hand-on is received on P14's
   slide 51.
8. **The seminar.** Part 1 copies the recipe's fixed block (python=3.14,
   pyarrow, conda-forge, `conda activate analysis`,
   `conda env export --from-history > environment.yml`); the hand-in is
   the script, `environment.yml`, one result line and the three-line check
   log in `AI_USE.md`.
9. **Timing.** Re-timed on the convention: 116.5 min, 55 slides; the
   machine check is two slides (33 the answer beside the hand number, 34
   `part="check"`), minutes 68 to 74.5.
10. **Links in words.** The lecture page names lectures by title as links
    with the notion in brackets; the two `**Say:**` lines name no week.
11. **Frame.** `aims: [automation, data-and-files]`; the overhead
    measurement is `p13_data.py --measure`, not a second script; figure
    prefixes are family names (`hardware`, `computing`, a new `network`).
12. **Python on slides.** Slide 32's loop is the deck's one recall block;
    slide 33's line is the machine check's; nothing else.

**Open points for the shared briefs.**

1. The stated `FormulaSteps` subset (\div, \frac, \times, \approx,
   \leftarrow, |, e^{}, %) has no square root, ±, subscripted logarithm or
   superscript. This deck needs `\sqrt` and `\pm` (slide 22), `\log_2` and
   powers of 2 (slide 30) and "−" inside a stacked denominator (slide 39).
   The subset should add at least `\sqrt`, `\pm`, `\log_2` and `^{}`, or
   say how these slides write them.
2. Units with a solidus (MeV/c, MeV/c², MB/s, Mbit/s, km/s) stand on many
   slides. The rule "'/' only inside code and file paths" should either
   name unit symbols as an exception or say how they are written ("MB a
   second" on slides 44 and 46 here; MeV/c has no word form).
3. Part 1's environment block waits for the recipe's decision between the
   single replacing line and the two-branch form.
4. The lecture-page link targets (`lecture_2.md` … `lecture_14.md`)
   assume the 2027 pages are numbered by week; the manifest decides on the
   build day.
5. The name of the shared 2 × 2 component is for the components brief.

## 10. Corrections after the review of the course (22 December 2026)

The deck was corrected after a review of all lectures; where this brief
says something else, this section holds. Slide numbers are the deck's own
(78 slides, 58 to the Recap).

1. **f from one and two processes (slides 41, 42).** f was computed from
   one and four processes and then shown to give the time on four, which it
   does by construction. Now the program runs with 1, 2, 4 and 8 processes
   at 1000 passes, each time including the start of the processes: 633,
   330, 178 and 107 ms (Ryzen 7 9800X3D, 16 logical cores, 22 December
   2026; the smallest of five, the cases taking turns, other programs under
   one core). From the first two: 2 × (633 − 330) = 606 ms split, 27 ms do
   not, f = 0.957; 8.15 on 12 cores, ceiling 23.3. Predicted for four 178.5
   ms, measured 178; for eight 102.8 ms, measured 107 (4% longer). The
   first For the Curious item ("The Two Times Predict a Third") is dropped.
2. **The ± of the yield and the significance z (slides 23–25).** The yield
   slide moves from For the Curious to the main path. z = N_sig ÷ √(N_bkg +
   (1.2 √sidebands)²) = 2423 ÷ 35.5 = 68 at 6000 MeV/c, 80 without the cut;
   N_sig ÷ √N_bkg = 101 holds only for a background known without a ± of
   its own. The table of cuts gets a row "none" and the columns z and ± of
   N_sig in place of signal to background: z 80, 88, 95, 68, 53, 19; ± 1.4,
   1.4, 1.5, 2.5, 3.3, 8.0%. In steps of 250 MeV/c the purest cut is 7000,
   the largest z 3750 (95.7), the smallest ± 3000 (1.38%). The quick check
   on the cut at 4000 is dropped: it repeated a question of Check Yourself.
   A second `TriggerCut` with `view="z"` is in For the Curious (slide 60).
3. **Amdahl's law on the grid (slide 54, new).** f = 0.95 on 1 400 000
   cores gives 20.0; half the cores' worth needs 1 − f = 0.000 000 7; the
   grid finishes 2 000 000 jobs a day, 23 a second, because they need
   nothing from each other.
4. **Numbers.** The sum printed by the loop is 315863189.718998; it makes
   91 583 additions, starting from 0.0; 5 s + 7.92 s = 12.92 s; light 8.23
   ms one way; one request 0.042 + 0.314 = 0.36 s.
5. **Figures.** The static figures are the family `p13`
   (`figures/src/p13_figures.py`, `viz_p13_*`), not the families named in
   this brief.
6. **Data for the demos.** `AmdahlLaw` reads `measured-src="p13_amdahl"`;
   `p13_d0_trigger.json` carries z, `err_sig`, `err_sig_pct` for each cut
   and the three `marks`; `p13_overhead.json` carries `processes_1000`.
7. **Minutes.** 123.5 to the Recap (116.5 before).
8. **The demos as built.** Every demo reads a data file of this week, all
   written by `figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py`:
   `RateFunnel` `p13_trigger_rates` (with `slider_stops`, `axis_hz` and
   LHCb's disk of 1 TB and its stored bytes); `TriggerCut` `p13_d0_trigger`
   (with `pt_hist` and the mass histogram of each cut, `mass_hist.by_cut`);
   `PairSum` `p13_cards` (the 32 numbers); `ProcessOverhead`
   `p13_overhead`; `AmdahlLaw` `p13_amdahl` (with `points` and `marks`);
   `PacketRoute` `p13_route`; `MemoryScale` `p13_memory` (the levels of
   week 2 and this week's round trip of 42 ms). `TriggerCut`, `AmdahlLaw`
   and `PairSum` keep their 2026 form under `components/edition2026/` and
   show the 2027 one when `src` (or `measured-src`, `f`) is set.
   `AmdahlLaw` draws its curve with f = 0.957 as slide 41 prints it: 3.54
   on four and 6.15 on eight, where the predicted times give 3.55 and
   6.16. `TriggerCut` draws its 2 × 2 table itself, in the layout of
   `ThresholdCounts`: no shared table component exists that a demo can
   hold. `VideoPlayer` has the prop `credit`.
