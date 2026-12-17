# Build brief · P2 · Inside a Computer

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design"); where this brief and the design disagree, the design holds, except
for the decisions listed first, which need the owner's word through Home.

Revised on 17 December 2026 after the critics' review (22 issues). What was
taken differently from the critics' wording, and why, is in section 9.

Marks on numbers: **(computed)** = recomputed in this session, 17 Dec 2026,
from the two files in the repository
(`lectures/workbook/docs/data/D0_KPi.csv`, sha256 `25c3c972…1505136`;
`MasterclassData.root`, sha256 `8694a2ed…f23b039b`, the value written in
`root_to_csv.py`) with Python 3.14.10 and uproot 5.7.7, or from NOAA's
by-station file fetched the same day; *verify* = from memory or a published
page, to be checked on the build day; *to record* = measured on the build
laptop when the deck is built. Recomputed again in the revision: the byte
lengths of the first eight rows, the two float32 neighbours of 0.1, the
share 291 ÷ 220 000, the ratios of the list's size, and the branch count of
the ROOT file. Numbers follow style guide section 5: a thin space from five
digits upward (10 000), four-digit numbers closed (1024, 2300), except in a
table column that mixes four- and five-digit numbers, where every number
gets it (the chip table of slide 39); minus as U+2212; a hyphen only where
the file's own bytes are shown (`-100.0`); no space before %. Division as
section 5 rules it: a stacked fraction in a `FormulaSteps` step that defines
a quantity, ÷ in running arithmetic (captions, tables, quick checks, notes),
"/" only in code, file paths and addresses.

Revised again on 17 December 2026 for the eight cross-course coherence fixes
(division, number format, the shared data cards, the notation registry, the
seminar's fixed blocks, one timing convention and the two-slide machine
check, links in words, the deck's frame). One slide was added (the check
of the machine check, 36), so every slide from the old 36 on is one higher;
what changed is listed in section 9, items 13–20.

## 0. Decisions to confirm before the build

Each decision carries the critics' recommendation; the owner's word comes
through Home.

**D1. The file has a mark for "unknown" (corrects the design).** The design
says the table "marks nothing as unknown". The column `TAU` holds `-100.0`
in 49 rows (computed); `root_to_csv.py` says "-100 = invalid". The data card
shows it: "`-100.0` in `TAU`, 49 rows". The same line belongs in the shared
`datasets.json` entry, so P11 and P13 show it too. The other thing the file
hides stays the lecture's subject: one table has several sizes.
Critics: accept.

**D2. The ROOT file holds the same rows (the design's *verify*, now
computed).** `DecayTree` has 91 583 entries. uproot 5.7.7 counts 152
branches, all with different names (`len(tree.branches)` and
`len(tree.keys())`, counted twice on 17 Dec 2026); 4 hold data and 148 hold
none. The docstring of `root_to_csv.py` says 147, and how that was counted
is not known: the number stays *verify* until ROOT's own count is read on
the build day, and the docstring is corrected in the commit that builds the
deck. The four filled branches are float32: `D0_MM`, `D0_PT`, `D0_TAU`,
`D0_MINIPCHI2`. Every one of the 366 332 text values of the CSV is the
shortest decimal text of the float32 in the ROOT file, in the same row
order. The licence is CC0 1.0, as the P11 brief opened the record on
17 Dec 2026 (the page's mark "Creative Commons Zero v1.0 Universal"; the
metadata's `license` field is empty); this brief's own fetch that day met a
504. The data card shows no branch count until ROOT's own count is read.
Critics: accept, after the recount.

**D3. Minutes per part: 39 / 49.5 / 20.5, not 32 / 45 / 30.** Part 1 grows to 39
min: the adder is built in visible steps (two bits, 7 + 1, the room, the
gates, the half adder, the full adder and its chain), the room takes 7 min
(three sums with four volunteers), and the float is built in four steps
(decimal, base 2, 0.1, the demo). Part 2 holds the machine check (two
slides, 4.5 min, D5), which the design lists in Part 3. Part 3 is the
lightest. Total 115.5 min on the shared timing convention (8.1).
Critics: accept, with Part 1 retimed (the room 7 min, 0.1 in binary
2.5 min).

**D4. Six demo slides, six components (resolved).** `GateAdder` is one
slide: it opens on one full adder with its eight-row table, and a "chain"
button shows the eight blocks. The picture of 32 squares in three groups is
`FloatBits`' opening state and no longer a slide of its own. `FloatBits`
stays on the main path as the check of the float ladder.
Critics: merge the two adder slides and fold the picture into `FloatBits`;
do not cut `FloatBits`.

**D5. The machine check sits at minutes 66–70.5 of 115.5, after "Memory Is
a Row of Numbered Cells", as two slides (35: the machine's answer beside
the hand number; 36: `part="check"`), with its explanation and quick check
(37, 38) running to minute 74; Part 2 changes its order to put it there.** Design 6.1 asks for minutes 50–80 and never the last 15. The
by-hand number, 91 583 × 8 bytes, needs nothing from Part 3, and the
addresses of slide 37 follow the numbered cells of slide 34 directly. With
the other fixes of the review, the design's order of Part 2 (transistors,
chip counts, CPU, memory) would put the numbered cells at minute 80.5 and
the check at 80.5–87.5. This brief therefore runs Part 2 as: parts of a
computer, transistors and gates, the CPU cycle and the clock, numbered cells
and the machine check, then the chip counts with the logarithmic axis, then
memory from registers to tape. Two things follow from the order and are
built in: the clock control of `FetchExecute` is four buttons, not a
logarithmic slider (the explainer of the logarithmic axis comes later), and
slide 25 states MB, GB and TB in one caption (the prefix table is in
Part 3). Alternative for Home: the design's order, with the check from
about minute 80 (at the window's edge or past it; 80.5–87.5 before the
re-timing of 8.1).
Critics: take the place after the numbered cells.

**D6. Two CERN touches.** The slide with the corner tag "CERN" is the CERN
Tape Archive (slide 49). Timepix4 (slide 46) is a short slide after the
chips, without the tag, second on the skip list.
Critics: accept.

**D7. No Python runs on a slide of this deck.** Python is taught in P4. The
machine check shows one recorded line and its output, with the words
"recorded on 64-bit CPython 3.14" on the slide. It must not be a runner
block: Pyodide is a 32-bit build, where a float object and an address have
other sizes (*verify*: expected 16 and 4 bytes), so ▶ would print a number
that differs from the slide.
Critics: accept, with the recording stated on the slide.

**D8. Permissions leave the main path (new; departs from the design's part
list).** The design ends Part 3 on "processes, files and permissions". The
review found four new ideas in the last 12 minutes, against design 6.1 ("the
last part is the lightest") and the 2026 verdict on endings. Permissions add
nothing to "where do the bytes go?". The slide moves to For the Curious; the
term "permission" keeps its glossary row, with that slide as "First on".

**D9. The EUV clip replaces the DRAM clip; GPUs and future hardware are
P13's (new).** The lecturer asked on 7–8 Dec 2026 for "a better video
showing in 3D the EUV machine" and for "something about GPU" and "something
about future hardware". This deck shows the EUV clip (`EUV_Machine_3D.mp4`,
slide 45) after the chip counts, in place of the DRAM clip; three clips
stay. GPUs are on P13's main path (its brief, slides 12–13). Quantum chips
are P13's For the Curious, slide 10, a table; the Willow clip enters there
only if a main-path clip leaves (design, decision 8). For Home: whether a
For the Curious table is enough for "future hardware" in 2027.

Smaller choices, no confirmation needed: XOR is introduced as "exactly one
of two", built from AND, OR and NOT on its own slide (the half adder needs
it; L03 had only AND, OR, NOT); negative integers get one slide (the same 8
bits read as unsigned and as signed), two's-complement arithmetic stays
parked; the parts of a float are named in words (sign, digits, power), never
by letters (registry: retired); `FloatBits` offers 1880.649, 0.1 and −100.0,
not −16.3 (a number of the generated weather log); the chip series keeps
its nine points and labels the last one "B200 (two dies)" under the title
"Transistors per Chip Package"; hexadecimal is a label under bits, with one
worked byte on slide 7 and no arithmetic in hexadecimal anywhere else on the
main path.

## 1. Header

| | |
|--|--|
| Week, title | P2 · Inside a Computer |
| Slug | `02-inside-a-computer` |
| Source file | `lectures/content/slides/02_Inside_a_Computer.md` (the 2026 `02_…` deck moves to the archive prefix first, design 11.1) |
| Manifest | `"style": 2027`, `"timing": "notes"`, block and `seminar` per the shared brief |
| Cover frontmatter | `layout: cover`, `title: "Inside a Computer"`, `aims: [tool-agnosticism, data-and-files]` (two of the four keys of the shared manifest brief: `tool-agnosticism`, `reproducibility`, `automation`, `data-and-files`) |
| Glossary | `lectures/content/glossary/02.md` (2027), terms of section 6 |
| Data script | `figures/src/p02_data.py` (the shared manifest brief's name), reading the two files; writes `public/data/p02_sizes.json`, `p02_row.json`, `p02_transistors.json`, `p02_memory.json`; prints every number of sections 1–6 |
| Static figures | family `hardware` (exists: `viz_hardware_transistors.svg`); the new diagram-variant drawings of 3.8 join it as `viz_hardware_*` (no `viz_p02_` prefix); the shared `explainers.py` drawing of the logarithmic axis |
| Symbols new on the main path | none (design 4). Used: 2^k and 10^k (first P1); 10⁻⁴ is built on slide 18 from 1 ÷ 10 000 and written as the stacked fraction 1 over 10⁴ (the fraction bar is laddered in P1, slide 30); words for everything else. No "<" or "≤" on a slide: comparisons in words ("<" first in P4 as code, "≤" first on P6 slide 18) |

### 1.1 The data set (entry `lhcb-d0-401` of `datasets.json`, shared with P11 and P13)

`<DataCard set="lhcb-d0-401">` prints the entry's common rows, written once
in the shared datasets brief and the same in every deck, and this deck's
two per-deck fields.

| Row of the data card | Content | Where it is written |
|--|--|--|
| What | pairs of a kaon and a pion recorded by LHCb: candidates for the decay D⁰ → K⁻π⁺ | with the common rows (the fix lists five; this first row goes with them) |
| Who made it | the LHCb collaboration, for the International Masterclasses; record title "LHCb event file for real measurement" | common (maker) |
| Address | CERN Open Data record 401, `opendata.cern.ch/record/401`, DOI `10.7483/OPENDATA.LHCb.E7EJ.JUWR`, file `MasterclassData.root` | common |
| Licence | CC0 1.0: the record page's mark "Creative Commons Zero v1.0 Universal" (opened for the P11 brief, 17 Dec 2026) | common |
| Size | 91 583 rows; as CSV 3 926 142 bytes, as ROOT 1 289 541 bytes (computed). No count of the ROOT file's branches (D2) | common |
| How it marks "unknown" | `-100.0` in `TAU`, 49 rows (computed, D1) | common (mark) |
| Columns used | all four: `M` (mass of the pair, MeV/c²), `PT` (MeV/c), `TAU` (ns), `IPCHI2` (no unit) | per deck, `columns_used` |
| One row verbatim | `1880.649,3000.9534,0.00041271152,1299.1675` (the first row; header `M,PT,TAU,IPCHI2`) (computed) | per deck, `row_verbatim` |

No year on the card: the record names none. The units keep their solidus
(MeV/c²): a unit symbol, not a division (section 9, item 13).

The two forms. `MasterclassData.root` is the file at the public address
(`…/record/401/files/MasterclassData.root`). `D0_KPi.csv` is its four filled
columns written as text by `lectures/workbook/docs/data/root_to_csv.py`
(committed with the file); it is served from the workbook's `data/` folder.

### 1.2 Every number the slides and demos show

All (computed) unless marked.

| Thing | Number |
|--|--|
| CSV | 3 926 142 bytes; 91 584 line ends (LF, no CR); header 16 bytes; 91 583 rows |
| A row of the CSV | mean 42.87 bytes (line end included), shortest 32, longest 48; the first row 43 = 8 + 9 + 13 + 9 characters, 3 commas, 1 line end |
| The first eight rows, in bytes | 43, 44, 43, 42, 40, 42, 43, 43 (line end included); running sums 43, 87, 130, 172, 212, 254, 297, 340; 8 × 43 = 344 |
| The column `M` as text | 8 characters in the first row; 9 in 80 440 rows, 8 in 9989, 7 in 1030, 6 in 124 |
| Predicted, text | 91 583 × 43 = 3 938 069 bytes; measured 3 926 142: 0.3% less |
| Predicted, four float32 | 91 583 × 4 × 4 = 1 465 328 bytes |
| CSV compressed | gzip (level 6) 1 742 225 bytes; a zip made by Python's `zipfile` 1 742 325; the laptop's own zip *to record* |
| ROOT | 1 289 541 bytes = 1 273 130 (the four columns, each compressed on its own: `D0_MM` 289 317, `D0_PT` 314 364, `D0_TAU` 327 369, `D0_MINIPCHI2` 342 080) + 16 411 (the description of the tree). Uncompressed the columns are 1 466 592 bytes: 1 465 328 of values and 1264 of headers |
| Bytes per value (366 332 values) | text 10.7; text gzipped 4.8; float32 4.0; ROOT 3.5 |
| Ratios | CSV ÷ ROOT 3.04; CSV ÷ gzip 2.25; the gzipped text (1 742 225) is larger than the float32 columns not compressed (1 465 328) |
| The first mass as text | `1880.649`: bytes `31 38 38 30 2E 36 34 39`; `2E` = 2 × 16 + 14 = 46, the point |
| The first mass as float32 | `44 EB 14 C5` = `01000100 11101011 00010100 11000101`; stored value 1880.6490478515625; step to the next float 0.000122 |
| The first mass in base 2 | 2¹⁰ = 1024 fits under 1880.649, 2¹¹ = 2048 does not; 1880.649 ÷ 1024 = 1.8365713; 1880.649 = 1.8365713 × 2¹⁰; the digits in binary `1.11010110001010011000101` |
| The first row as four float32 | `44 EB 14 C5 45 3B 8F 41 39 D8 61 34 44 A2 65 5C` (16 bytes, the byte order of the ROOT file) |
| 0.1 as float32 | `3D CC CC CD`; stored 0.100000001490116 (exactly 0.100000001490116119384765625): rounded up, because the 25th binary digit is 1. Cut off instead: `3D CC CC CC` = 0.099999994. Step 0.0000000075. As digits and power: 1.6 × 2⁻⁴ |
| −100.0 as float32 | `C2 C8 00 00`; stored exactly (1.5625 × 2⁶) |
| 0.1 + 0.2 in 64-bit floats | 0.30000000000000004; a 64-bit float keeps 53 binary digits, about 16 decimal digits |
| Range of `M` | 1766.2096 to 2453.6584; mean 1864.10 |
| Masses in Python (3.14.10, 64-bit) | list built by a comprehension: `sys.getsizeof` 800 984; one float 24; 800 984 + 91 583 × 24 = 2 998 976 bytes, 32.7 per mass. Copied with `list()`: 732 728, total 2 930 720. `array('d')` 732 744; `array('f')` 366 412. By hand: 91 583 × 8 = 732 664; × 4 = 366 332 |
| The list against the files | 2 998 976 ÷ 366 332 (the masses as float32) = 8.2; ÷ 1 289 541 (the ROOT file) = 2.3 |
| Bits for the row count | 2¹⁶ = 65 536 is too few for 91 583, 2¹⁷ = 131 072 is enough: 17 bits |
| Transistors | 2300 (Intel 4004, 1971); 208 billion (Nvidia B200, 2024: two dies of about 104 billion each in one package); ratio 9.0 × 10⁷, 7.96 tenfold steps, 26.4 doublings; 2²⁶ = 67 108 864; 2300 × 2²⁶ = 154 billion, × 2²⁷ = 309 billion; 53 years ÷ 26.4 = 2.0 years (sources: `docs/research/2026-12-week9-hardware-facts.md`) |
| The other chips | 8086 (1978) 29 000; 386 (1985) 275 000; Pentium (1993) 3.1 million; Pentium 4 (2000) 42 million; Core 2 Duo (2006) 291 million; H100 (2022) 80 billion; M2 Pro (2023) 40 billion (same file). On a linear axis to 220 billion, 291 million is 0.13% of the axis |
| Toy CPU | the eight row lengths: 43 + 44 + 43 + 42 + 40 + 42 + 43 + 43 = 340; running sums as above; 8 instructions, 24 ticks; 24 s at 1 tick a second, 24 ms at 1000, 24 µs at 1 million, 8 ns at 3 billion. An 8-bit register would fail at the seventh sum: 254 + 43 = 297, more than 255, shown as 297 − 256 = 41. All 91 583 masses the same way: 274 749 ticks, 0.092 ms |
| Memory levels | as `MemoryScale` holds them (registers 0.3 ns, cache 3 ns, RAM 100 ns, SSD 100 µs, hard disk 10 ms); tape: about 2 min to the first byte (*verify*), in human time about 13 000 years. Apart from the levels: another computer, Vilnius–CERN and back, 46 ms |
| CERN tape | 1 exabyte of LHC data, "most of the data on magnetic tape", about 60 000 tapes (CERN news, 17 December 2025, read 17 Dec 2026): 1 EB ÷ 60 000 = 16.7 TB a tape on average, if all of it were on tape. The native capacity of one cartridge: *verify*. 1 EB ÷ 1 289 541 bytes = 7.8 × 10¹¹ copies of the ROOT file |
| The laptop of the slides | Apple M2 Pro: 12 CPU cores, 19 GPU cores, 16 GB, 1 TB (L09's slide); clock rate *verify* |

### 1.3 Opening, question, answer

- **Opening object (slide 4).** The first row's mass, `1880.649`: 8 bytes as
  text, 4 as a number (the slide says "float32" only from slide 19, where it
  is defined). The whole table: 3.9 MB as CSV, 1.7 MB compressed, 1.3 MB as
  ROOT; predicted as four 4-byte numbers a row 1 465 328 bytes.
- **Question, in the note only** (`**Ask:**`): where do the bytes go?
- **Answer slide (58).** The table of forms with bytes per value (10.7, 4.8,
  4.0, 3.5), the list in Python (32.7 bytes per mass), and three rows of the
  build laptop's process list: the programs that have the table open, with
  their memory. Exit object: the process list.

### 1.4 Receives, hands on

| | |
|--|--|
| Receives | a value is a pattern of bits. Re-derived on slide 6 (8 switches, 256 patterns, on the pattern `00110001`, the character "1" that starts the first row); hexadecimal restated on slide 7 with its digits and one worked byte |
| Hands on | a process and a file under a path (P3); memory as numbered cells and its latencies (P6); cores (P13); the logarithmic axis (P6, P7, P10, P11); predicting a size before measuring it (every seminar's Predict step) |
| Bridge slide | 7, "One Mass, as Text and as **Bits**" |
| Exit object | the process list (slides 55 and 58) |
| `**Say:**` on the data-set slide | "A line of a text file is bytes, and a rule kept elsewhere says what they mean; today a table of numbers from LHCb is followed down to its bytes, and then the machine that holds it." |
| `**Say:**` on the Answer slide | "Every row of this list is a program someone started: a process, with its own memory. A program can also be started by typing its name." |
| Lecture page, "Uses" | [Information and Data](lecture_1.md) (bits, bytes and hexadecimal; a file is bytes plus a rule kept elsewhere) |
| Lecture page, "Used later in" | [The Command Line](lecture_3.md) (processes, files, paths); [Algorithms and Data Structures](lecture_6.md) (numbered cells, the time of one access); [Data Visualisation](lecture_7.md) and [Fitting by Gradient Descent](lecture_10.md) (the logarithmic axis); [A Signal on a Background, and How a Collaboration Checks It](lecture_11.md) (the same table); [From a Laptop to the Grid](lecture_13.md) (cores, sizes). Titles as links with the notion in brackets, never "week N" (the shared form; a title survives a reorder and a Business School fold) |

Parts a Business School block can take alone: Part 2 (The Machine) and
Part 3 (Sizes and the Operating System). From Part 1 it needs slides 6, 7
and 23 only; the machine check states its own 8 bytes a number.

Skip list, in this order: the FinFET clip (28; slide 27 draws the same
switch), Timepix4 (46), the Quick Check "Two Programs Open the Same File"
(56), the demo `RowsTimesBytes` (53; its sizes are on slides 52 and 58).
The XOR slide (13) is not on the list: slides 14 and 15 draw the XOR symbol.
`FloatBits` is not on it either: it carries the picture of the 32 bits.

## 2. The main path, slide by slide

59 slides, 115.5 min (timed by the convention of 8.1). Form of each entry: number · title · layout or class
· source · minutes; then what it shows, its numbers, the note's gist. Titles
are written with their bold key word. Card style `card card-primary` with a
padding class; one `note-text` caption at most; prose at most 25 words.
Notes say what is on the slide; none points to a later slide or to the
workbook.

### Front (6.5 min)

**1 · Cover** · `layout: cover` · 1 min
Title "Inside a Computer"; aims from frontmatter.
Note. **Ask:** how much memory does your laptop have, and how large is the
largest file on it? **Say:** three parts: how numbers are kept and added in
bits; the machine that does it; how large a table is, on disk and in memory.

**2 · Quote** · `layout: quote` · 0.5 min
"What I cannot create, I do not understand." Richard Feynman, on his
blackboard, 1988 (*verify* the wording against the Caltech Archives
photograph).
Note. **Say:** today an adder is built from switches.

**3 · The Data: K⁻π⁺ Pairs from **LHCb**** · default, `<DataCard>` · L09 "The
Data: K⁻π⁺ Pairs from LHCb", rebuilt · 2.5 min
The rows of 1.1: the common rows of `lhcb-d0-401` and this deck's columns and first row verbatim.
Note. **Say:** the line of 1.4. Each row is one pair of particles found
together; four numbers were kept for it. Today only this matters: 91 583
rows, four numbers each. **If asked:** the mass peaks at 1865 MeV/c², the
D⁰; `-100.0` marks a decay time that could not be computed.

**4 · The Sizes of the Table as CSV, Compressed and **ROOT**** · `class: fill` ·
NEW · 2.5 min
Static figure `viz_hardware_table_sizes.svg`: four horizontal bars on a linear
axis in bytes, labelled with their numbers: CSV 3 926 142; CSV compressed
1 742 225; as numbers of 4 bytes each, predicted, 1 465 328 (hatched: a
prediction); ROOT 1 289 541.
Caption: "91 583 rows × 4 numbers. The first mass, `1880.649`: 8 bytes as
text, 4 as a number."
Note. **Ask:** where do the bytes go? Collect two guesses, answer none.
**Say:** the same 366 332 numbers in three files; CSV is 3.0 times ROOT.
ROOT is the binary file format of CERN's experiments.

### Part 1 · Numbers in Bits (39 min)

**5 · Numbers in **Bits**** · `layout: section` · 0.5 min
One line: "A number is a pattern of bits; adding is done by switches."

**6 · Eight Switches Hold 256 **Patterns**** · default (recall slide) · L03 "Byte
= 8 Bits", "n Bits Hold 2ⁿ Values" · 1.5 min
The bulbs drawing of P1 (`BitBulbs` locked, or its SVG), set to
`00110001`. Under it the place values 128 64 32 16 8 4 2 1 and 32 + 16 + 1
= 49. Right: 2 × 2 × … × 2 (eight times) = 2⁸ = 256 patterns.
Caption: "49 is the code of the character 1, the first byte of the first
row."
Note. **Say:** one switch, two states; eight switches, 256 patterns. What a
pattern means is a rule kept elsewhere: here the text table says 49 is "1".

**7 · One Mass, as Text and as **Bits**** · default (bridge) · L02 "A Row as
Text and as Binary", narrowed to one value · 2 min
Two rows, built by two clicks; hexadecimal is the small label under each
byte.
Text: the eight characters `1 8 8 0 . 6 4 9`, each over its byte
`31 38 38 30 2E 36 34 39`: 8 bytes.
Number: the 32 bits `01000100 11101011 00010100 11000101` over their label
`44 EB 14 C5`: 4 bytes.
Caption: "Hexadecimal: 0–9, then A–F for 10–15; two digits are one byte:
2E = 2 × 16 + 14 = 46, the point."
Note. **Say:** as text each character has its byte. As a number the whole
value is one pattern of 32 bits. **Ask:** which form does a calculation
need?

**8 · Adding Two Bits: the Four **Cases**** · default · NEW (the rule of L03's
caption, shown) · 1 min
Four small sums with bulbs: 0 + 0 = 0; 0 + 1 = 1; 1 + 0 = 1; 1 + 1 = 10.
Under the last: "write 0, carry 1", beside 9 + 1 = 10 in decimal.
Note. **Say:** in decimal a column overflows at ten, in binary at two.

**9 · Binary Addition: **7 + 1**** · default · L03 "Binary Addition: 7 + 1" ·
2 min
A table (HTML or SVG, not a `$$` block: the checker wants `FormulaSteps`
after one), four columns with place values 8 4 2 1 above. Rows: carries,
`0111` (7), `0001` (1), the sum. One click per column from the right: 1 + 1
= 0 carry 1; 1 + 0 + 1 = 0 carry 1; 1 + 0 + 1 = 0 carry 1; 0 + 0 + 1 = 1.
Result `1000` = 8.
Note. **Do:** one column per click, say the carry aloud. **Say:** the carry
runs through three columns, as in 999 + 1.

**10 · Four People Add 7 + 1 with a Carry **Card**** · `class: room` · NEW ·
7 min
Three-step diagram. (1) Four volunteers in a row hold the bits of 0111 and
0001, one column each. (2) From the right: count the ones you hold, the
carry card included; a small table gives the rule: 0 → show 0; 1 → show 1;
2 → show 0, pass the carry; 3 → show 1, pass the carry. (3) The row reads
`1000` = 8; three carry cards were passed.
Note. **Do:** run 7 + 1, then 7 + 7 (`1110` = 14; the second and third
person hold three ones), then 15 + 1: the row shows `0000` and the leftmost
person holds a carry card with nobody to give it to. Keep that card in
sight until the overflow slide (17). **Say:** each of you did the same small
job and knew nothing about the others' numbers. Props in the lecture page's
"For the lecturer" block: 8 bit cards, 4 two-sided answer cards, 4 carry
cards.

**11 · Binary Addition: **6 + 3**** · `<QuickCheck>` · NEW · 1 min
Statement: add `0110` and `0011`. Answer on a click: `1001` = 9; two
carries.

**12 · Logical Operations: AND, OR, **NOT**** · default · L03 "Logical
Operations" · 1.5 min
Three cards, each a gate symbol (SVG, `viz_hardware_gates.svg`) over its truth
table. AND: 1 only when both are 1. OR: 1 when at least one is 1. NOT: turns
the bit over.
Note. **Say:** a gate takes bits in and gives one bit out; its whole
behaviour fits in a table of every input: a truth table.

**13 · Exactly One of Two Inputs: **XOR**** · default · NEW · 1 min
One truth table grown by clicks, columns: A, B, A OR B, A AND B, NOT (A AND
B), and the last: (A OR B) AND NOT (A AND B) = 0 1 1 0. Its symbol beside
it.
Note. **Say:** "one or the other, not both". Built from the three gates of
the slide before; given its own symbol because adders need it.

**14 · The Half Adder: One Column of the **Addition**** · default · NEW · 1.5 min
Left: the four cases of slide 8 as a table A, B → carry, sum (00 → 0 0; 01
→ 0 1; 10 → 0 1; 11 → 1 0). Right: static diagram `viz_hardware_half_adder.svg`:
A and B into an XOR (sum) and an AND (carry).
Caption: "The sum column is XOR, the carry column is AND."
Note. **Say:** the addition table is two truth tables, one for the sum and
one for the carry. Two gates add two bits. It is half an adder because it
cannot take a carry from the right.

**15 · A Full Adder, and Eight in a **Chain**** · `class: demo`,
`<GateAdder>` · NEW · 4 min
The demo opens on one full adder: two half adders and an OR, five gates,
wires lit when 1; the eight-row truth table beside it with the current row
lit. The button "chain" shows eight full-adder blocks, the carry wire from
each to its left neighbour, two rows of switches and a readout in binary
and decimal.
Note. **Do:** full adder: A = 1, B = 1, carry in 1 → sum 1, carry 1 (three
ones, `11`). Press "chain". Preset "7 + 1": `00000111` + `00000001` =
`00001000`, 8; press "step" three times to watch the carry move. Preset
"127 + 1": `01111111` + `00000001` = `10000000`; the readout says 128.
Preset "255 + 1": `00000000`, the carry out of the last block lit in the
warning colour. **Ask:** before each of the four predicted presses (1 + 1 + 1,
7 + 1, 127 + 1, 255 + 1): what will the readout show? **Say:** the table is the rule card of the four volunteers:
count the ones, show the last bit, pass the carry. The chain has eight
columns and no ninth: the volunteer with the card nobody took.

**16 · Integers of Fixed **Width**** · default · L03 "Integers of Fixed Width" ·
1.5 min
Table: bits 8, 16, 32, 64; patterns 256; 65 536; 4 294 967 296; about 1.8 ×
10¹⁹; the values 0 to 255, 0 to 65 535, 0 to 4 294 967 295, ….
Caption: "91 583 rows: 2¹⁶ = 65 536 is too few, 2¹⁷ = 131 072 is enough: 17
bits. A program counts them in a 32-bit integer."
Note. **Say:** a binary file or an array fixes the width of each number in
advance; that is what makes every row the same size. **If asked:** a clock
that counts seconds since 1970 in 32 signed bits runs out on 19 January
2038.

**17 · Overflow: **127 + 1** in 8 Bits** · default · L03 "Overflow: 127 + 1 in 8
Bits" without the NumPy block, with the dial of "Negative Numbers" · 2 min
Static figure `viz_hardware_dial.svg`: the 256 patterns on a circle, labelled
twice: outside 0 … 255 (unsigned), inside 0 … 127, then −128 … −1 (signed:
a pattern from `10000000` on stands for its value − 256). Beside it:
`01111111` + 1 = `10000000`: 128 as unsigned; 128 − 256 = −128 as signed.
Caption: "No error is raised. How the bits are read (unsigned or signed) is
a rule kept outside them."
Note. **Say:** half of the patterns are given to the negative numbers, the
ones that start with 1. The adder did nothing wrong: it has eight columns.
**Ask:** a 16-bit unsigned counter shows 65 535; one more event? 0.

**18 · A Number with a Fraction: Sign, Digits, **Power**** · default,
`<FormulaSteps>` · L03 "Floating Point: Scientific Notation", in words ·
2 min
Steps: `1880.649 = 1.880649 × 1000`; `= 1.880649 × 10³`. Then three boxes:
sign +; digits 1.880649; power 3. On the next clicks, the first row's `TAU`:
`0.0001 = 1 ÷ 10 000` (arithmetic, ÷); `= \frac{1}{10 000} = \frac{1}{10^4}`;
`10^{-4} = \frac{1}{10^4}` (the step that defines the negative power: a
stacked fraction);
`0.00041271152 = 4.1271152 × 0.0001 = 4.1271152 × 10⁻⁴`: sign +, digits
4.1271152, power −4.
Note. **Say:** 10³ is three tenfold steps up; 10⁻⁴ is four down: the minus
in a power means "divide by". Seven or eight digits and a power cover a
mass of 1880 and a time of 0.0004 with the same care.
(For the builder: no letters for the three parts.)

**19 · The Same Mass as Digits × a Power of **Two**** · default,
`<FormulaSteps>` · NEW (the step L03 "float32: Sign, Exponent, Mantissa"
asserted) · 2 min
Steps, the comparison in words: `2¹⁰ = 1024` fits under 1880.649;
`2¹¹ = 2048` does not; `digits = \frac{1880.649}{2^{10}} = \frac{1880.649}{1024} = 1.8365713`
(defines the digits: a stacked fraction); `1880.649 = 1.8365713 × 2¹⁰`. Three boxes:
sign +; digits 1.8365713; power 10. Last line: "float32 keeps 24 binary
digits, about 7 decimal: 2²⁴ = 16 777 216."
Caption: "Floating-point number (float): sign, digits, power; float32 keeps
it in 32 bits."
Note. **Say:** a computer counts in twos, so the power is a power of two:
the largest one below the number. The digits, 1.8365713, are then written
in binary too. A float is this triple; float32 is the name of the 32-bit
form.

**20 · 0.1 Has No End in **Binary**** · default · NEW (L03's caption "9.4 has
no end in binary", shown) · 2.5 min
Two lines. "One third in decimal = 0.3333…" and "one tenth in binary =
0.000110011001100…". Under the binary digits their place values as stacked
fractions (1 over 2, over 4, over 8, over 16, over 32, …; no "/" on the
slide) and the running sums by four clicks: 0.0625; 0.09375;
0.09765625; 0.099609375; …. Last line: "rounded to 24 binary digits:
0.100000001490116 (cut off: 0.099999994)".
Note. **Do:** one click per digit that is 1; read the sum aloud each time.
**Say:** tenths are to base 2 what thirds are to base 10. The 24 digits are
counted from the first 1. The stored number is the nearest one that 24
binary digits can write; here the nearest lies above 0.1.

**21 · The 32 Bits of a float32 and the Value They **Store**** ·
`class: demo`, `<FloatBits>` · NEW (opens on the picture of L03 "float32:
Sign, Exponent, Mantissa") · 3 min
Caption: "Sign 1 bit, power 8 bits, digits 23 bits. The leading 1 is always
1, so it is not stored: 23 bits hold 24 digits."
Note. **Do:** opens on 1880.649, the number of slide 19: sign `0`, power
`10001001` (read out as 10), digits `11010110001010011000101`; bytes
`44 EB 14 C5` (the four bytes of slide 7); stored 1880.6490478515625, step
to the next float 0.000122. Pick 0.1: stored 0.100000001490116, step
0.0000000075. Pick −100.0: the sign square turns on; stored exactly. Type
16777217: stored 16 777 216, step 2. **Ask:** before the three predicted
presses (0.1: above or below?; −100.0: exact?; 16777217: what is stored?).
**Say:** the step grows with the
number; its share of the number stays near one part in ten million. **If
asked:** the eight power squares read 137 = 10 + 127; the power is stored
plus 127, so that the stored pattern is never negative.

**22 · 0.1 + 0.2 in 64-Bit **Floats**** · `<QuickCheck>` · L03 "The Sum of the
Nine Daily Means", reduced · 1 min
One `note-text` line above the statement: "64-bit float: 53 binary digits,
about 16 decimal digits; Python uses it."
Statement: a program adds 0.1 and 0.2 in 64-bit floats. Answer on a click:
0.30000000000000004, not 0.3. Two measured numbers are compared within a
tolerance, never for equality.

**23 · The First Row as Text and as Four **float32**** · default · L02 "A Row as
Text and as Binary", on the first row · 2 min
Two cards. As text: `1880.649,3000.9534,0.00041271152,1299.1675` and a line
end: 43 bytes; rows of the file run from 32 to 48 bytes. As four float32:
`44 EB 14 C5 45 3B 8F 41 39 D8 61 34 44 A2 65 5C`: 16 bytes, every row.
Caption: "Neither form says what the four numbers mean."
Note. **Say:** text can be read in any editor and every digit costs a byte.
Binary is fixed in size and needs the rule: which kind of number, in which
order. Here nothing is lost going from one to the other: all 366 332 values
print back the same.

### Part 2 · The Machine (49.5 min)

**24 · The **Machine**** · `layout: section` · 0.5 min
One line: "Switches, a processor that steps through instructions, and
memory from registers to tape."

**25 · The Main Parts of a **Computer**** · default · L09 same title · 2 min
Table: part, what it does, in this laptop (CPU, 12 cores; GPU, 19 cores;
memory, 16 GB; storage, 1 TB; network).
Caption: "1 MB = 1 million bytes; 1 GB = 1000 MB; 1 TB = 1000 GB."
Note. **Ask:** the smallest and the largest memory in the room, on the
board. **Say:** memory holds what is being worked on and loses it without
power; storage keeps files.

**26 · clip** · `<VideoPlayer src="Laptop_CPU_Teardown.mp4" credit="Branch
Education, 'The Engineering that Runs the Digital World: How do CPUs Work?'
(15 November 2025), excerpt">` · L09 · 2.5 min (2:16)

**27 · A Transistor Is a **Switch**** · default · L09 "Transistors and Logic
Gates", first card, drawn · 1.5 min
Static diagram `viz_hardware_transistor_switch.svg`: source, gate, drain; gate at 1 V:
current flows, 1; gate at 0 V: none, 0.
Caption: "Gate: the transistor's control input (not a logic gate)."
Note. **Say:** a switch with no moving parts, worked by a voltage, so one
switch can work another.

**28 · clip** · `<VideoPlayer src="Transistor_FinFET_Switch.mp4"
credit="Branch Education, 'How do Transistors Build into a CPU? How do
Transistors Work?' (21 June 2025), excerpt">` · L09 · 2.5 min (2:18)

**29 · Switches in a Row Make AND, Side by Side **OR**** · default · L09
"Transistors and Logic Gates", second card, drawn · 1.5 min
Static diagram `viz_hardware_series_parallel.svg`: two switches in a row (current only when both are on: AND);
two side by side (current when either is on: OR); beside each the truth
table of slide 12.
Caption: "In a chip an AND gate takes 6 transistors." Source line, lower
left: the clip of slide 26 (its last scene wires 6 transistors into an AND
gate; `videos/manifest.toml`).
Note. **Say:** the gates of Part 1 are made of these; the chain of eight
adders is a few hundred transistors. **If asked:** four transistors make
"not AND", two more turn it over.

**30 · The CPU Cycle: Fetch, Decode, **Execute**** · default · L03 "How the CPU
Runs an Algorithm" · 2 min
Static diagram `viz_hardware_cycle.svg`: three boxes in a ring. Fetch: read the
next instruction from memory. Decode: which operation, on which cell.
Execute: run it through the gates. Under it one instruction as text and as
a byte: `ADD cell 3` = `0001 0011` (`0001`: add; `0011`: cell 3).
Note. **Say:** an instruction is itself a number in memory: half of this
byte names the operation, half the cell. The adder of Part 1 is what
"execute" uses.

**31 · A Toy CPU Adds the Lengths of Eight **Rows**** · `class: demo`,
`<FetchExecute>` · NEW · 3 min
Caption: "Cells 0–7: the lengths in bytes of the file's first eight rows."
Note. **Do:** press "step" through the first instruction: fetch, decode,
execute; the register shows 43. Step on: 87, 130, 172, 212, 254, 297, 340.
Eight instructions, 24 ticks. Clock buttons: 1 tick a second (24 s), 1000,
1 million, 3 billion (8 ns). Three predicted presses: the first execute
(43), the seventh instruction (below), the 3-billion button (8 ns). **Ask:** at 254, before the seventh
instruction: what would an 8-bit register show next? 297 − 256 = 41, the
overflow of slide 17; this register has 16 bits. **Say:** 340 bytes is the
size of rows 1 to 8 of the file. A processor does only this, three billion
times a second.

**32 · The Clock and the **Cores**** · default · NEW · 2 min
Table. Clock: about 3 billion ticks a second (3 GHz; this laptop's value
*verify*). One tick: 0.33 ns, in which light travels 10 cm. Cores: 12; each
is a processor of its own with its own registers, running its own program.
Note. **Say:** a program written as one list of steps uses one core; the
other eleven run other programs.

**33 · The Toy CPU on 91 583 **Masses**** · `<QuickCheck>` · NEW · 1 min
Statement: one instruction per mass, three ticks each, 3 billion ticks a
second. Answer on a click: 274 749 ticks, 0.09 ms.

**34 · Memory Is a Row of Numbered **Cells**** · default · NEW · 2 min
Static diagram `viz_hardware_cells.svg`: a strip of 4-byte cells with their
byte numbers 0, 4, 8, 12 above and the first masses inside (1880.649,
1860.6599, 1913.8755, 1888.7571). By a click: "cells are numbered from 0:
mass 1 at byte 0, mass 1000 at byte 999 × 4 = 3996".
Caption: "In the text file rows are 32 to 48 bytes: row 1000 is found by
counting line ends from the start."
Note. **Say:** the number of a cell is its address. Equal sizes make any
cell one step away. The toy CPU had 17 cells; this laptop's memory has 16
billion, one byte each.

**35 · The Memory of 91 583 Masses in a Python List, by Hand and by the
**Machine**** · `<MachineCheck>` · NEW · 2.5 min
The first of the two slides of design 6.1 (as P1's slides 45 and 46), at
minute 66, where the hand number first exists. One `note-text` line first:
"Python, a programming language, keeps each number as a 64-bit float: 8
bytes. A list is its ordinary container." Then the two-row table "By hand |
The machine" with what was asked (the memory of a list of the 91 583
masses read from column `M`), the tool, the date, whether code ran, the
answer. By hand: 91 583 × 8 bytes = 732 664 bytes, 0.73 MB. The machine:
the real run of section 4 (*to run*).
Note. **Ask:** before the click: 8 bytes a number; how many MB? **Do:** read
the machine's row aloud before the hand's. **Say:** what was asked, and
what the tool did.

**36 · One Recorded Line Measures the **List**** · `<MachineCheck
part="check">` · NEW · 2 min
The second slide of the machine check, minutes 68.5–70.5, 45 min before
the end. Table `| Check | By hand | The machine |`: bytes a number, 8, the
machine's (*to run*); the list, 732 664 bytes, the machine's (*to run*).
Under it the check in one line, with its output:
`sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])` → `2998976`
(2 998 976 bytes, 3.0 MB), and under it "recorded on 64-bit CPython 3.14".
Note. **Say:** the line adds the size of the list itself, 800 984 bytes,
and 91 583 times the size of one item, 24 bytes: four times the hand's
732 664.

**37 · A List Holds Addresses, an Array Holds the **Values**** · default ·
NEW · 2.5 min
Static diagram `viz_hardware_list_array.svg`, two rows. A list: a strip of
8-byte cells, each an address, with arrows to separate boxes of 24 bytes (8
of value, 16 of bookkeeping): 800 984 + 2 197 992 = 2 998 976 bytes. An
array: one strip of 8-byte cells holding the values: 732 744 bytes.
Caption: "The same 91 583 numbers: 32.7 bytes each as a list, 8 as an
array."
Note. **Say:** a Python list can hold anything, so it holds addresses, the
cell numbers of slide 34, and every number is an object with a label. An
array fixes the kind of number, as a binary file does. Following 91 583
addresses is also 91 583 jumps through memory. **If asked:** 8 + 24 = 32
bytes a number; the list also keeps spare room for growth, hence 32.7; a
copy takes 732 728.

**38 · The Masses as an Array of **float32**** · `<QuickCheck>` · NEW · 1 min
Statement: the 91 583 masses as an array of 4-byte floats. Answer on a
click: 91 583 × 4 = 366 332 bytes, 0.37 MB (measured 366 412): an eighth of
the list.

**39 · Transistors per Chip Package, 1971–**2024**** · default · NEW (the data
of `viz_hardware_transistors.svg` as a table) · 1.5 min
Table of the nine chips of 1.2: chip, year, transistors (2 300 … 208
billion; the column mixes four- and five-digit numbers, so every count gets
the thin space, 2 300 and 29 000). The last row reads "Nvidia B200 (two
dies)".
Caption: "Package: the part soldered to the board, holding one piece of
silicon (a die) or more. The B200 holds two, about 104 billion each."
Note. **Ask:** how would you draw these nine numbers? **If asked:** the
counts are of the processor's dies; memory chips in the same package are
not counted.

**40 · The Nine Counts on a Linear **Axis**** · `class: fill` · NEW · 1 min
Static figure `viz_hardware_transistors_linear.svg`: the same points, y
axis from 0 to 220 billion; the last point labelled "B200 (two dies)".
Caption: "Six of the nine points cannot be told from zero."
Note. **Say:** 291 million is 0.13% of the axis. The first 35 years are
flat.

**41 · A Logarithmic Axis: Each Mark Ten Times the One **Below**** · default ·
the shared explainer of the logarithmic axis (`explainers.py`) · 2 min
The explainer drawing: a vertical ruler with marks 1 000; 10 000; 100 000;
… 1 000 000 000 000 (a column of marks that mixes four- and five-digit
numbers: all with the thin space), equal distances between them; 2300 and
208 billion placed on it; a bracket "one step = × 10". Beside it, by clicks: 2300 lies
between 10³ and 10⁴; 208 billion between 10¹¹ and 10¹²; about 8 tenfold
steps apart.
Caption: "Equal distances are equal factors."
Note. **Say:** on a linear axis each mark adds the same amount; on this one
each mark multiplies by the same amount. Zero is not on it.

**42 · Transistors per Package on a Linear and a Logarithmic **Axis**** ·
`class: demo`, `<LogAxes src="/data/p02_transistors.json">` · L09
"Transistors per Chip, 1971–2024" · 3 min
Note. **Do:** opens linear (slide 40's picture). Two predicted presses: the
switch to logarithmic (what shape?) and the doubling line (through the
points?). Switch the vertical axis to
logarithmic: the points glide onto a straight line. Click the first and the
last point: 2300 (4004, 1971), 208 billion (B200, two dies, 2024). Switch
on "doubling every 2 years": the dashed line runs through the points.
**Say:** a straight line on this axis means the same factor every year.

**43 · Doublings from the 4004 to the **B200**** · default,
`<FormulaSteps>` · L09's `**Ask:**` on the same slide, built up · 2 min
Steps: `factor = \frac{208 000 000 000}{2300} \approx 90 000 000` (defines
the factor: a stacked fraction); `2¹⁰ = 1024`: ten doublings are about three
tenfold steps; `2²⁶ = 67 108 864`, `2²⁷ = 134 217 728`;
`2300 × 2²⁶ = 154 billion`, `2300 × 2²⁷ = 309 billion`;
`years per doubling = \frac{53 years}{26} = 2.0 years`.
Note. **Say:** 208 billion lies between 26 and 27 doublings. One doubling
every two years for 53 years: Moore's observation. (`FormulaSteps` takes the
shared subset of every deck: \div, \frac, \times, \approx, \leftarrow, |,
e^{}, %.)

**44 · Tenfold Steps from the 4004 to the **Pentium**** · `<QuickCheck>` · NEW ·
1 min
Statement: 2300 transistors in 1971, 3.1 million in 1993. Count the
tenfold steps. Answer on a click: 3.1 million ÷ 2300 = 1348: three steps
and a little.

**45 · clip** · `<VideoPlayer src="EUV_Machine_3D.mp4" credit="Branch
Education, 'The $200M Machine that Prints Microchips: The EUV
Photolithography System' (30 August 2025), excerpt">` · L09 (slide 8 since
8 Dec 2026, at the lecturer's request) · 2.5 min (2:03)
Note. **Say:** before the clip: a chip is printed layer by layer with light
through a mask; this machine prints the smallest patterns. **If asked:**
about 10 nm, 45 silicon atoms (the same video; research file).

**46 · A Chip Designed at CERN: **Timepix4**** · default (no corner tag, D6) ·
NEW · 1.5 min
A photograph (bitmap, at least twice its displayed size, with credit) and
three numbers: 448 × 512 = 229 376 pixels; 55 µm from pixel to pixel; about
7 cm² (all *verify* on `medipix.web.cern.ch`). One line: each pixel has its
own circuit that counts and times a particle's hit.
Address in `note-text`: `medipix.web.cern.ch`.
Note. **Say:** built for particle detectors by the Medipix collaborations at
CERN; the same family of chips is used for X-ray imaging in medicine.

**47 · Memory and Storage, from Registers to **Tape**** · default · L03 / L09
"The Memory Hierarchy" as a table · 1.5 min
Table: level, where, holds, keeps its bytes without power. Registers
(inside the CPU, a few hundred bytes, no); cache (on the chip, megabytes,
no); RAM (16 GB, no); SSD (1 TB, yes); hard disk (about 10 TB, yes); tape
(about 17 TB a tape on average in CERN's archive, yes, on a shelf).
Note. **Say:** near the processor a little fast memory, far from it a lot
of slow storage.

**48 · The Time of One Access, Level by **Level**** · `class: demo`,
`<MemoryScale extras tape>` · L09 "The Memory Hierarchy" · 3 min (three
predicted presses: human time, tape, another computer)
Caption: "Each mark on the axis is ten times the one before."
Note. **Do:** "time": registers 0.3 ns to SSD 100 µs. "In human time": a
register read is 1 second, cache 10 seconds, RAM 5.6 minutes, SSD 3.9 days,
hard disk 1.1 years, tape about 13 000 years; under the rule, apart from
the levels, another computer (Vilnius–CERN and back): 4.9 years. "Size":
the slow levels are the large ones. **Say:** a register read takes about
one tick of the clock. The logarithmic axis again: no linear axis shows
0.3 ns and two minutes together.

**49 · The CERN Tape **Archive**** · default, corner tag "CERN" · NEW · 2 min
Three numbers as a table: 1 exabyte (10¹⁸ bytes) of LHC data stored,
December 2025, most of it on tape; about 60 000 tapes; about 17 TB each on
average. Under it: "1.3 MB, the ROOT file of this lecture, fits 7.8 × 10¹¹
times."
Address in `note-text`: `home.cern` (the news item "CERN hits one exabyte of
stored experimental data from the LHC", 17 December 2025) and the archive's
own page (*verify* address).
Note. **Say:** a robot fetches the cartridge and a drive winds to the file:
minutes before the first byte. Data read rarely is kept where a byte costs
least. At this scale a format three times smaller needs a third of the
tapes.

### Part 3 · Sizes and the Operating System (20.5 min)

**50 · Sizes and the Operating **System**** · `layout: section` · 0.5 min
One line: "A size is predicted before it is measured; the operating system
keeps the files and runs the programs."

**51 · Prefixes: kB, MB, GB, TB, PB, **EB**** · default · L03 "File Sizes",
rebuilt · 1.5 min
Table: prefix, bytes as 10^k, one thing of this lecture. kB 10³; MB 10⁶
(the CSV, 3.9 MB); GB 10⁹ (the laptop's memory, 16 GB); TB 10¹² (its
storage, 1 TB; a tape of CERN's archive, about 17 TB on average); PB 10¹⁵;
EB 10¹⁸ (CERN's tape archive). First row: the first row of the file, 43
bytes.
Note. **Say:** each prefix is three tenfold steps. **If asked:** 1 MiB is
2²⁰ = 1 048 576 bytes; file managers differ in which they print.

**52 · Predicted Size: Rows × Bytes per **Row**** · default, `<FormulaSteps>` ·
L02 "Count the Rows: in the Editor and by Arithmetic", turned round · 3 min
Steps: `10⁴ × 10¹ = 10⁵` (four tenfold steps, then one more);
`9 × 10⁴ × 4 × 10¹ = 36 × 10⁵`: about 4 MB;
`predicted size = rows × bytes per row`; `= 91 583 × 43`;
`= 3 938 069 bytes`; `= 3.9 MB`. On the last click, beside it: "measured:
3 926 142 bytes, 0.3% less".
Note. **Do:** the first two steps in the head with the room: 9 × 10⁴ rows,
4 × 10¹ bytes a row; multiply the 9 and the 4, add the tenfold steps. Then
the exact steps. **Say:** 43 is the first row; the mean row is 42.87 bytes
and the header adds 16. A prediction within a percent, made before the file
was opened: when the measured size is far from it, something about the file
is not understood.

**53 · The Size of the Table for Any Number of **Rows**** · `class: demo`,
`<RowsTimesBytes src="/data/p02_sizes.json">` · NEW · 3 min
Note. Three predicted presses: "four float32" (larger or smaller than
ROOT?), "CSV compressed", 1 billion rows. **Do:** opens on CSV: predicted 3 938 069, measured 3 926 142. Button
"four float32": 91 583 × 16 = 1 465 328; the measured ROOT file, 1 289 541,
is smaller. Button "CSV compressed": no prediction, measured 1 742 225. Move
the rows to 1 billion: 43 GB as text, 16 GB as float32, the whole memory of
this laptop. **Say:** ROOT compresses each column on its own: 1 273 130
bytes of numbers and 16 411 that describe the table. A compressed size is
not found by multiplying; it is measured.

**54 · What the Operating System **Does**** · default · NEW · 2 min
Static diagram `viz_hardware_os.svg`, three layers: programs (an editor, a
browser, Python); the operating system (macOS, Windows, Linux); hardware
(CPU, memory, storage, network). Four labels on the middle layer: shares
the cores, hands out memory, keeps the files, guards who may do what.
Note. **Say:** no program touches the hardware itself; it asks the
operating system. The computers at CERN run Linux.

**55 · A Running Program Is a **Process**** · default · NEW · 2.5 min
A table of five real rows of the build laptop's process list (*to record*:
name, process id, CPU share, memory), among them the program that holds the
91 583 masses as a list. Under it: the number of processes running and the
number of cores (*to record*; 12 cores).
Note. **Say:** a program is a file; a process is that program running, with
a number, its own memory and a share of the cores. Hundreds of processes
take turns on twelve cores, a few milliseconds each. **Ask:** which process
on your laptop holds the most memory now?

**56 · Two Programs Open the Same **File**** · `<QuickCheck>` · NEW · 1 min
Statement: an editor and a spreadsheet both open the 3.9 MB table. How many
copies on disk, how many in memory? Answer on a click: one on disk, two in
memory, one in each process (their sizes *to record*).

**57 · A File Is Bytes Under a **Path**** · default · NEW (L03 "Data and Code
as Files") · 2 min
The path of the table on the build laptop, split into its folders, for
macOS and for Windows (two lines). A table of what the operating system
keeps beside the bytes: name `D0_KPi.csv`; size 3 926 142 bytes; changed
(date *to record*); owner.
Note. **Say:** the bytes are the file's content; the name, the place and
the dates are kept by the operating system, outside it. A path is the way
from the top folder down to the file.

**58 · Where the Bytes of the Table **Go**** · default (Answer) · NEW · 3.5 min
Left, a table: form, bytes, bytes per value. CSV 3 926 142, 10.7; CSV
compressed 1 742 225, 4.8; four float32 columns 1 465 328, 4.0; ROOT
1 289 541, 3.5; the masses as a Python list 2 998 976, 32.7. Right, three
rows of the process list with the table open (*to record*): an editor, a
spreadsheet, Python.
Note. **Say:** as text every digit, comma and line end is a byte. As
numbers a value is four bytes. ROOT compresses each column on its own. In
memory the list takes 8 times the masses' 366 332 bytes as float32. Then
the line of 1.4.

**59 · **Recap**** · default · 1.5 min
One table, `| Part | You can now |`, rows equal to the section key words.
Bits: add two binary numbers with their carries; say what 8 bits cannot
hold; say why 0.1 is not stored exactly. Machine: name what the CPU, memory
and storage each do; read a logarithmic axis; order the levels from
registers to tape by the time of one access. System: predict a file's size
from rows × bytes per row and compare it with the measured one; read a
process list; say what a path is.

### 2.1 The ladders (design 5), by slide

| Notion | Picture | Words | Symbols, one at a time | A number pushed through | Check |
|--|--|--|--|--|--|
| Binary addition and the carry | 8 (bulbs) | 8 ("write 0, carry 1") | none new; place values 8 4 2 1 on 9 | 9 (7 + 1 = 8), 10 (the room) | 11 (6 + 3), 15 (the chain shows the same 8) |
| Truth table to adder | 12 (gate symbols) | 13 ("exactly one"), 14 ("sum is XOR, carry is AND") | none | 15 (1 + 1 + 1 = `11`) | 15 (127 + 1 = `10000000`), 17 (read as −128) |
| A float | 18 (three boxes) | 19 (the definition: sign, digits, power) | 10³, then 10⁻⁴ as the stacked fraction 1 over 10⁴ (18); 2¹⁰ (19) | 18 (1880.649, 0.00041271152), 19 (1880.649 = 1.8365713 × 2¹⁰), 20 (0.1 → 0.100000001490116) | 21 (`FloatBits` prints the same bits and values), 22 (0.1 + 0.2) |
| The memory of a list | 34 (numbered cells), 37 (list and array) | 35 (the `note-text` line), 37 (address, object) | none | 35 (91 583 × 8 = 732 664) | 36 (measured 2 998 976), 38 (366 332 as float32) |
| The logarithmic axis | 39 (table), 40 (linear axis) | 41 ("each mark ten times the one below") | 10^k, 2^k (P1's) | 41 (8 tenfold steps), 43 (26 doublings) | 42 (demo), 44 (4004 to Pentium), 48 (used again) |
| Orders of magnitude; rows × bytes per row | 4 (bars), 23 (one row, 43 bytes), 31 (eight rows, 340 bytes) | 52, third step | 10⁴ × 10¹ = 10⁵ (52); 10^k in the prefix table (51) | 52 (91 583 × 43 = 3 938 069) | 52 (measured 3 926 142), 53 (demo) |

Recall lines (one `note-text` line each): hexadecimal and its digits (7);
bits needed for 91 583 rows (16); a file is bytes plus a rule (23); MB, GB
and TB (25); Python's 64-bit float (35); the mark `-100.0` (3). Recall
slide: 6. No `$$` block on the main path; every expression above is a
`FormulaSteps` block or a table.

## 3. Demos

One with the room, six demo slides from six components. All new components
on the kit of design 6.4 (`DemoFrame`, `DemoSlider`, `DemoButtons` with
`reset` last, `DemoReadout`, `useDemoSync`, `fmt.js`); data by a `src` prop;
one line of instruction at the foot; each header lists the numbers checked
against the slides.

### 3.1 With the room (slide 10)

Four volunteers are full adders. Props: 8 bit cards (A = 0 1 1 1, B = 0 0 0
1), 4 two-sided answer cards, 4 carry cards. Expected: 7 + 1 → `1000`,
three carries; 7 + 7 → `1110`; 15 + 1 → `0000` and one carry card left
over. 7 min: about 2 to place the volunteers and explain the rule card,
then three sums.

### 3.2 `GateAdder` (NEW, priority 1; slide 15)

- **Draws.** Gate symbols (the shapes of `viz_hardware_gates.svg`) joined by
  wires; a wire carrying 1 is in the accent colour, 0 in `--dim`. Opening
  state `full`: two half adders and an OR, beside the eight-row table with
  the current row lit. State `chain`: eight full-adder blocks right to
  left, two rows of eight switches, the carry wires between blocks.
- **Controls.** Switches A, B, carry in; the buttons "full adder" and
  "chain"; in `chain` the presets "7 + 1", "127 + 1", "255 + 1", a "step"
  button (the carry moves one column) and "run"; `reset`.
- **Prints.** Sum and carry; in `chain` both numbers and the result in
  binary and decimal. 7 + 1 = 8; 127 + 1 = `10000000` = 128; 255 + 1 =
  `00000000` with the carry out in `--warn`.
- **Props.** `mode` (`full` or `chain`; opens on `full`), `presets` (array
  of pairs), `width` (8), `signed` (adds the signed reading, 127 + 1 =
  −128; off on slide 15, since slide 17 carries it).
- **Data.** None; presets by props. The half adder is the static slide 14
  and is not a state of the demo.

### 3.3 `FloatBits` (NEW, priority 2; slide 21)

- **Draws.** 32 squares in three groups with word labels: sign (1 bit),
  power of two (8 bits), digits (23 bits); under the power group the power
  as a number, under the digits group the digits as a decimal number with
  the leading 1 drawn outside the squares in `--dim`; the four bytes in
  hexadecimal as a label under the bits.
- **Controls.** Buttons 1880.649 (the opening state), 0.1, −100.0; a field
  to type a number; `reset`.
- **Prints.** Typed; digits × 2^power; stored (15 significant digits); step
  to the next float. 1880.649 → `44 EB 14 C5`, 1.8365713 × 2¹⁰,
  1880.6490478515625, 0.000122. 0.1 → `3D CC CC CD`, 1.6 × 2⁻⁴ (printed
  with its meaning, "÷ 16"), 0.100000001490116, 0.0000000075. −100.0 →
  `C2 C8 00 00`, 1.5625 × 2⁶, exact. 16777217 → 16 777 216, step 2.
- **Data.** None; the values come from the browser's own 32-bit floats
  (`Math.fround`, `DataView`), so every number shown is the number used.

### 3.4 `LogAxes` (NEW, priority 1; slide 42; again in P10 with the planets)

- **Draws.** One data set as points with name labels in a framed plot
  (`useAxis`), here year against transistors per chip package; the last
  point's label reads "B200 (two dies)".
- **Controls.** A switch per axis, linear or logarithmic (here only the
  vertical one is offered); a tick box "doubling every 2 years" (a dashed
  line from the first point); click a point for its values. The points
  glide between the two axes (0.65 s).
- **Prints.** The clicked chip, year and count; "2300 (4004, 1971) → 208
  billion (B200, two dies, 2024): 26 doublings, 8 tenfold steps". On the
  logarithmic axis the marks read 1 thousand, 1 million, 1 billion.
- **Data.** `p02_transistors.json`: the nine chips of 1.2 with their
  sources and, for the B200, the field that says two dies. P10 passes the
  planets and a draggable line by props.

### 3.5 `FetchExecute` (NEW, priority 2; slide 31)

- **Draws.** Memory as 17 numbered cells: cells 0–7 hold 43 44 43 42 40 42
  43 43 (the lengths in bytes of the file's first eight rows), cells 8–16
  hold the program `ADD cell 0` … `ADD cell 7`, `STOP`, each shown as text
  and as a byte (`0001` and the cell number; `STOP` = `0000 0000`). A box
  for the program counter (starts at 8), one for the instruction being
  read, one register of 16 bits (starts at 0). The cell being read is lit.
- **Controls.** "step" (one phase: fetch, decode, execute), "run", clock
  buttons 1, 1000, 1 million and 3 billion ticks a second (buttons, not a
  logarithmic slider: this slide comes before the explainer of the
  logarithmic axis), `reset`.
- **Prints.** The phase; the instruction in words ("add the number in cell
  3"); the register; the instructions done; ticks; the time at the chosen
  clock. Register after each instruction: 43, 87, 130, 172, 212, 254, 297,
  340. After 8 instructions: 340, 24 ticks; 24 s, 24 ms, 24 µs, 8 ns.
- **Props.** `values` (the eight numbers), `registerBits` (16).
- **Data.** The eight numbers by a prop, written by the data script into
  `p02_row.json` from the file.

### 3.6 `MemoryScale` (exists; slide 48), changes

- A tape row: about 2 minutes to the first byte (*verify* on the archive's
  pages or a talk of its team), holds 1 EB (CERN's archive; about 17 TB a
  tape on average), shown by the prop `tape` or a third state of the "+"
  button. In human time 120 s ÷ 0.3 ns = 4.0 × 10¹¹ s: about 13 000 years.
- The levels are the rows of slide 47 and no others: registers, cache, RAM,
  SSD, hard disk, tape. The network round trip is not a level: it is drawn
  under a rule, apart, labelled "another computer (Vilnius–CERN and back)",
  and its button reads "+ hard disk, another computer". No slide, caption
  or note counts the levels.
- The time axis grows to 10³ s, the size axis to 10¹⁸ bytes.
- Ported to the kit: levels from `p02_memory.json` by `src`, not constants;
  the laptop's sizes are those of slide 25.
- Numbers of the note as today's header: 1 second, 10 seconds, 5.6
  minutes, 3.9 days, 1.1 years, 4.9 years.

### 3.7 `RowsTimesBytes` (NEW, priority 1; slide 53)

- **Draws.** Two horizontal bars on a logarithmic axis in bytes with the
  prefix marks of slide 51: predicted (rows × bytes per row) and, where a
  file exists, measured. Two reference lines: the laptop's memory (16 GB)
  and storage (1 TB).
- **Controls.** Sliders: rows (1 to 10⁹, logarithmic; opens at 91 583),
  bytes per row (opens at 43). Format buttons: "CSV text" (43), "four
  float32" (16), "CSV compressed" (measured only); `reset`.
- **Prints.** rows × bytes per row = bytes, with the prefix form. CSV:
  3 938 069 beside 3 926 142. Four float32: 1 465 328 beside ROOT
  1 289 541. Compressed: 1 742 225. The measured bar shows only at 91 583
  rows.
- **Data.** `p02_sizes.json`, written by the data script from the two
  files.

### 3.8 Static figures to draw (all vector, diagram variant where boxes and arrows)

All in the family `hardware` (`figures/src/hardware.py`), prefix
`viz_hardware_`: `viz_hardware_table_sizes` (4), `viz_hardware_gates` (12,
13), `viz_hardware_half_adder` (14), `viz_hardware_dial` (17),
`viz_hardware_transistor_switch` (27; not `…_transistor`, too close to the
existing `viz_hardware_transistors`), `viz_hardware_series_parallel` (29),
`viz_hardware_cycle` (30), `viz_hardware_cells` (34),
`viz_hardware_list_array` (37), `viz_hardware_transistors_linear` (40), the
logarithmic-axis explainer (41, shared), `viz_hardware_os` (54). The
existing `viz_hardware_transistors.svg` stays for the 2026 deck.

### 3.9 Clips (three; titles and dates as `videos/manifest.toml` gives them)

| Slide | File | Source, as the manifest writes it | Length |
|--|--|--|--|
| 26 | `Laptop_CPU_Teardown.mp4` | Branch Education, 'The Engineering that Runs the Digital World: How do CPUs Work?' (2025-11-15) | 2:16 |
| 28 | `Transistor_FinFET_Switch.mp4` | Branch Education, 'How do Transistors Build into a CPU? How do Transistors Work?' (2025-06-21) | 2:18 |
| 45 | `EUV_Machine_3D.mp4` | Branch Education, 'The $200M Machine that Prints Microchips: The EUV Photolithography System' (2025-08-30) | 2:03 |

Not used: `DRAM_Cell_1T1C.mp4` (Branch Education, 'How does Computer Cache,
Memory, and Storage Work?', 2026-05-28); its entry stays in the manifest for
the 2026 deck. A credit on a slide writes the date as the style guide does
(15 November 2025).

## 4. Machine check and CERN link

### 4.1 The machine check (slides 35–36; explained on 37, quick check 38)

- **Prompt, as a student writes it:** "How much memory do 91 583 masses
  take in Python?"
- **The same as a specification:** "A Python list holds 91 583 floats, read
  from the column M of a CSV file with `[float(v) for v in column]`
  (CPython 3.14, 64-bit). How many bytes do the list and its items take
  together? Give code that measures it with `sys.getsizeof`, and say what
  the number includes."
- **Run on:** each free tool the room is likely to use, on the build day;
  record the tool, the date, whether it ran code, and five runs of the
  first prompt in new chats (the spread is shown if it is not zero).
- **Expectation, not a transcript:** 8 bytes each, 732 664 bytes, 0.73 MB,
  which is right for an array and not for a list. A tool that answers 32
  bytes each (8 of address + 24 of object) has it right; the slide then
  shows that, and the check that confirms it.
- **Before the by-hand row,** one `note-text` line: "Python, a programming
  language, keeps each number as a 64-bit float: 8 bytes. A list is its
  ordinary container." Nobody in the room has Python yet (P4); the slide
  does not ask anyone to run anything.
- **The check:** one recorded line and its output, the only code on the
  deck (style guide, section 6):
  `sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])` → `2998976`,
  with "recorded on 64-bit CPython 3.14" (3.14.10), on slide 36 (`part="check"`).
  Its two parts, in the note of slide 36 and on slide 37: the list 800 984, one item 24 (computed). As
  `array('d')` 732 744. The "what was asked" row says how the list was
  made: a copy made with `list()` takes 732 728.
- **On the lecture page:** both prompts, the tool's full answer, the line
  and its two parts, and the sentence "8 bytes of address in the list, 24
  bytes of object for each number". The slide's note does not send the
  room there.
- **CERN practice named in the note of slide 49:** at an exabyte the size
  of a format is a number of tapes.
- Not a runner block (D7).

### 4.2 The CERN link

- **Slide 49, the CERN Tape Archive.** "CERN hits one exabyte of stored
  experimental data from the LHC", home.cern, 17 December 2025 (read on
  17 Dec 2026: one exabyte, about 60 000 tapes, most of the data on
  magnetic tape). The slide says "about 60 000 tapes, about 17 TB each on
  average"; it does not call 17 TB the capacity of a cartridge. The native
  capacity of the cartridges in use, the address of the archive's own page
  and the time to the first byte: *verify* on the build day; if the native
  capacity is found, the table of slide 47 cites it with its source.
- **Slide 46, Timepix4.** `medipix.web.cern.ch/medipix4`: 448 × 512 pixels,
  55 µm, 65 nm CMOS, CERN with Nikhef and IFAE (*verify* each on the page).

## 5. Recap, For the Curious, Check Yourself

**Recap:** slide 59.

**For the Curious** (`layout: section`, 0 min), six slides:

1. "The Power of a float32 Is Stored Plus **127**" (L03 "float32: Sign,
   Exponent, Mantissa", in words): 10 + 127 = 137 = `10001001`; with eight
   bits the powers run from −126 to 127.
2. "1880.649, Bit by **Bit**" (L03 "−16.3 as a float32", on the mass):
   1024 fits under 1880.649 and 2048 does not, so the power is 10; 1880.649 ÷ 1024 =
   1.8365713…, its binary digits rounded to 23 after the leading 1.
3. "The Steps Between **Floats**" (L03 same title): near 1 the step is
   0.00000012; near 1880.649, 0.000122; from 16 777 216 on, 2.
4. "Byte **Order**" (L03 same title): the ROOT file writes the first mass
   as `44 EB 14 C5`; this laptop's memory holds `C5 14 EB 44`.
5. "The Four Columns Inside the ROOT **File**": a table of the compressed
   size of each column, 289 317, 314 364, 327 369 and 342 080 of 366 332
   bytes (79, 86, 89 and 93%), and 148 declared columns that are empty
   (*verify*, D2: 152 − 4 by uproot's count; 143 if the docstring's 147
   were right).
6. "Permissions: Read, Write, **Run**" (moved from the main path, D8): a
   3 × 3 table: rows owner, group, everyone else; columns read, write, run;
   cells "yes" or "no" for this file: yes yes no; yes no no; yes no no.
   Caption: "Written `rw-r--r--`." (*to record* on the build laptop.)

**Check Yourself** (`<MCQ>`, 0 min; answers on the lecture page):

1. `0110` + `0011` in binary: `1001`.
2. An 8-bit signed integer holds 127 and 1 is added: −128.
3. The value a float32 stores for 0.1: 0.100000001490116.
4. A table of 2 000 000 rows and five float32 columns, as binary: 40 MB.
5. On a logarithmic axis two equal distances mean: equal factors.
6. One million floats in a Python list take about: 32 MB (8 as an array).

## 6. Terms

First defined here (design 8; meanings from `terms.json`): transistor,
logic gate, truth table, adder, carry, integer of fixed width, overflow,
floating-point number, text format, binary format, CPU, instruction, clock,
core, register, memory, storage, latency, order of magnitude, logarithmic
axis, operating system, process, permission. 23 rows in
`glossary/02.md`; "First on" = the slide titles of section 2;
floating-point number: slide 19; permission: For the Curious 6 (D8).

Defined again here in the list's words: bit, byte, hexadecimal (slides 6,
7), file, format, CSV (23, 57), mark (3). Two senses of "gate" are kept
apart on slide 27 (the transistor's control input) and slide 12 (the logic
gate).

## 7. The seminar

New page, `lectures/workbook/docs/seminars/seminar_02.md` (2027 numbering:
the page takes its week's number), `# Seminar 2 · Inside a Computer`,
`<!-- ~120 min -->`. Before the shell (P3) and before Python (P4): the room
uses a browser, the file manager, the process list, VS Code with the Hex
Editor and a spreadsheet program. No terminal.

Goal line: "Build an adder from gates, then predict the size of a table
before measuring it: as text, zipped, as a spreadsheet file and in memory."

### Part 1 · Set up (10 min)

A new, empty folder `inside-a-computer`, made in the file manager and
opened in VS Code. The Hex Editor, for anyone who does not have it from
Seminar 1, in one line: in VS Code open Extensions, search "Hex Editor"
(Microsoft, `ms-vscode.hexeditor`), press Install. A spreadsheet program on
one laptop of each pair: Excel, or LibreOffice Calc (free,
`libreoffice.org`; *verify* the installers for macOS and Windows and their
size on the build day); a pair with neither starts the install now and it
finishes during examples 1 and 2. The logic simulator opened in the
browser: CircuitVerse, `circuitverse.org/simulator` (MIT licence; *verify*
on the build day that it runs without an account; fallback: Falstad's
circuit simulator, `falstad.com/circuit`, GPL, no account, *verify*). The
process list opened: Activity Monitor (macOS, the Memory tab) or Task
Manager (Windows, Processes, sorted by memory), in tabs, macOS first.
**Check:** an empty canvas in the browser; a process list with the browser
near the top; a `.csv` file opens in the pair's spreadsheet program. The
recipe's fixed Part 1 block (the `analysis` environment, `python=3.14`,
`conda activate analysis`, `conda env export --from-history >
environment.yml`) begins with the first seminar that installs Miniforge;
this page has no terminal and no Python and makes no environment.

### Part 2 · Showcase (50 min), five examples the lecturer runs from the page

1. **A half adder from two gates** (10 min). Two inputs, an XOR to "sum",
   an AND to "carry". Real output: the four rows of the truth table read
   off the simulator (00 → 0 0; 01 → 0 1; 10 → 0 1; 11 → 1 0), as a
   screenshot made on the build day. **Notice:** the carry is 1 only for
   1 + 1. **Ask the room:** which gate alone gives the carry?
2. **A 4-bit adder** (12 min). A full adder (two XOR, two AND, one OR)
   saved as a block, four in a chain. Real output: 7 + 1 → `1000`; 15 + 1 →
   `0000` with the carry out lit. **Notice:** the carry moves one block at
   a time. **Ask the room:** what does it show for 9 + 9? (`0010` and a
   carry out: 18 does not fit in 4 bits.)
3. **The laptop's process list** (8 min). Real output from the lecturer's
   laptop (*to record*): the number of processes, the number of cores,
   memory in use of the total. Then the browser before and after five new
   tabs. A browser runs about one process per tab, so there is no single
   row to read: on Windows, Task Manager's one grouped row for the browser
   (its count of processes in brackets, its memory); on macOS, Activity
   Monitor's search field with the browser's name (the number of rows and
   the sum of their memory). **Notice:** five tabs add processes, each with
   its own memory; closing a tab gives its memory back. **Ask the room:**
   which process holds the most on your laptop?
4. **A typed table, predicted and measured** (12 min). The header and the
   first five rows of the lecture's table typed from the page into
   `d0_first5.csv` (source and licence in one line, as the shared
   `lhcb-d0-401` entry: CERN Open Data record 401, CC0 1.0). Predicted from the characters: 16 + 43 + 44 + 43 + 42 + 40 = 228
   bytes (computed); measured in the file's properties, with `LF` checked in
   the status bar (234 with Windows line ends). Then zipped with the file
   manager (*to record*; Python's `zipfile` gives 264 bytes, more than the
   file) and saved as a spreadsheet file from LibreOffice Calc or Excel
   (`.ods` or `.xlsx`; *to record*, several kB). Scaled to all rows:
   91 583 × 42.4 = 3 883 119 bytes; the real file has 3 926 142. Then the
   ROOT file saved from its public address: 1 289 541 bytes; in the Hex
   Editor its first four bytes are `root` (*verify*) and the column names
   can be read, the numbers cannot. **Notice:** for five rows the zip and
   the spreadsheet file are larger than the text; a format has a fixed cost
   and a cost per row. **Ask the room:** from how many rows on does the zip
   win?
5. **The machine check, live** (8 min). The prompt of 4.1 asked of the
   seminar's LLM; then the line of the lecture's slide and its two parts
   run on the lecturer's Python (the room types nothing). Real output:
   800984, 24, 2998976. **Notice:** the answer was a size per number; the
   check counted the list and its items apart. **Ask the room:** what would
   you add to the prompt?

**Tool card** (in place of a library card): the simulator's parts used
(input, output, AND, OR, XOR, a block); the process list's columns (name,
process id, CPU share, memory) and how each system shows a program made of
several processes; where the file manager prints a size in bytes, and
"size" against "size on disk"; VS Code's status bar (`LF`, `UTF-8`); the
Hex Editor; "Save as" in the spreadsheet program.

### Part 3 · The problem, in pairs (45 min)

"How large is the daily record of the Vilnius weather station: as text,
zipped, as a spreadsheet file, and open in a spreadsheet?" The file: NOAA
GHCN-Daily, station `LH000026730`, by-station CSV at
`www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv`
(200 on 17 Dec 2026), introduced on the page with the common rows of the
shared `ghcn-vilnius` entry: one row a day since 1881, 16 columns, 51 041
rows, 6.1 MB (computed); the licence row as the entry writes it: no
licence named, not CC0; NOAA's record of the data set asks for the
citation "Menne et al. (2012), doi:10.7289/V5D21VHZ" and says "In most
cases, electronic downloads of the data are free." (P7's quotation of the
record).

- **Predict.** The header and the first three rows are on the page (184
  bytes and 100 bytes each, computed). Predict the size of all 51 041
  rows; guess by what factor a zip shrinks it; guess the memory of the
  spreadsheet with it open. Written down before anything is downloaded.
- **Solve.** Save the file with the browser. Measure four numbers: the
  file in bytes, the zip, the spreadsheet file saved from it, and the
  spreadsheet program's row in the process list with the file open and
  closed (LibreOffice Calc and Excel each run as one process; *verify* on
  the build day).
- **Check the machine's work.** Ask an LLM: "How big is a CSV file with
  51 041 rows and 16 columns, and how much smaller is it zipped?" Compare
  with the four measurements; write what the tool would have needed to
  know.
- **Hand in.** The recipe's fixed block, as far as this week allows: a
  table "predicted | measured" for the four numbers in `README.md` of the
  folder; one result line (the largest miss and its reason); and the check
  log of three lines, the prediction, the check, its number, added to
  `AI_USE.md`, the file begun in Seminar 1. No script and no
  `environment.yml` this week: nothing runs in Python before P4.
- **Folded hints.** Open the file in VS Code and go to its last lines;
  count which columns are filled in 1881 and in 2025; look at what repeats
  in every row.
- **Folded solution** (computed on 17 Dec 2026; the file grows): predicted
  51 041 × 100 = 5 104 100 bytes; measured 6 119 696, a mean row of 119.9
  bytes, because recent rows fill more columns (the last rows are 101 to
  126 bytes). Zip 573 791 bytes (Python's `zipfile`; the laptop's own *to
  record*): 10.7 times smaller, where the LHCb table shrank 2.25 times; 53
  bytes of every row (station, coordinates, name) are the same. The
  spreadsheet file and the memory *to record*.

### Part 4 · Show and discuss (15 min)

Two pairs put their table on the projector. Three questions: whose
prediction of the size was closest, and what did it assume; why one table
zips eleven times and another twice; what the spreadsheet's process held
beside the file.

### The project step (optional)

In the project's README: the data file's format (text or binary, which),
its encoding, its size in bytes, rows × bytes per row beside the measured
size, and how it marks what it does not know.

## 8. Timing, gates, house rules, facts to verify

### 8.1 Timing

| Block | Slides | Minutes | Ends at minute |
|--|--|--|--|
| Front | 1–4 | 6.5 | 6.5 |
| Part 1 · Numbers in Bits | 5–23 | 39 | 45.5 |
| Part 2 · The Machine | 24–49 | 49.5 | 95 |
| Part 3 · Sizes and the Operating System | 50–59 | 20.5 | 115.5 |
| Main path | 59 | 115.5 | |

Timed by the shared convention: a demo slide 3 min plus 1 per predicted
press beyond three (a press the room predicts before it is made); a
`FormulaSteps` slide 2 to 3; the room 5 to 8, stated; clips counted at
their length plus the sentence before them.

Of these: the data card 2.5; the room 7 (stated, 3.1); six demo slides 19:
`GateAdder` 4 (four predicted presses), `FloatBits` 3 (three), `FetchExecute`
3 (three), `LogAxes` 3 (two), `MemoryScale` 3 (three), `RowsTimesBytes` 3
(three); four `FormulaSteps` slides 9 (18 and 19 2 each, 43 2, 52 3); three
clips 7.5 (2:16, 2:18, 2:03); six quick checks 6; the machine check 4.5 on
two slides (35, minutes 66–68.5; 36, `part="check"`, 68.5–70.5, 45 min
before the end), with the explanation (37) and its quick check (38) to
minute 74; two CERN slides 3.5. The float ladder (18–22) takes 10.5 min.
The last new idea is slide 57, which ends at minute 110.5; answer and recap
take 5 min.
Part 3 brings three new ideas after its demo (operating system, process,
path), 7.5 min with their quick check. Seminar 120 min (10 + 50 + 45 + 15).

How the minutes moved in the revision, from 112: the room +2; 0.1 in binary
+1; the decimal float slide +0.5 (the step 10⁻⁴); the base-2 slide in place
of the picture slide +1; one adder demo in place of two −1; the EUV clip in
place of the DRAM clip +0.5; Permissions −1.5. Sum +2.5. Then, on the
shared convention, from 114.5: `GateAdder` −0.5, `FloatBits` +0.5,
`FetchExecute` −1, `LogAxes` +0.5, `RowsTimesBytes` +0.5; the machine check
on two slides, the list-and-array slide 2.5, +1. Sum +1, to 115.5.

### 8.2 Gates

`pnpm qa --only 02-inside-a-computer` (overflow, fidelity, the style
checker failing); `pnpm timing:check`; `scripts/check-demos.mjs` on the six
components; `node scripts/slide-words.mjs 02-inside-a-computer --max 25`;
`mkdocs build --strict` (not `-q`); screenshots read as contact sheets,
slides 7, 9, 13, 18, 19, 20, 43 and 52 at every click. Heavy renders under
`flock /tmp/slidev-stage-shots.lock`. `pnpm qa:runners` has nothing to
press here (D7).

### 8.3 House rules restated

No library call on a slide (the one line of the machine check is the
allowed exception and is a recorded output, not a runner). No
question-first slide: every question is an `**Ask:**` or a `QuickCheck`
statement. No slogan. No reference to another lecture in visible text
(slides 6 and 7 re-derive; they do not say "last week"); no note names a
week number or says "last week" or "next week". A note says what
is on its slide: no "comes later", no "next slide", no pointer to the
workbook. U+2212 for minus, the hyphen only in the file's own `-100.0`; no
space before %. Dates in visible text in full (17 December 2025). Every
figure vector; the one bitmap is the Timepix4 photograph. Four-digit
numbers closed, a thin space from five digits (section 5). ÷ in running
arithmetic, a stacked fraction in a defining `FormulaSteps` step, "/" only
in code and paths. No "<" or "≤" on a slide: comparisons in words. No terminal on a
slide (the shell is P3's), so no `class: live`. No letters for a float's
parts; no log₂, N or Σ (first in P6 and P8). A deck never sends the room to
a file. Hexadecimal is a label; the one sum in it is on slide 7.

### 8.4 Facts to verify on the build day

1. Record 401's page: title, file list and checksum. The licence, CC0 1.0,
   was opened for the P11 brief on 17 Dec 2026 (this brief's fetch met a
   504); the build day only confirms it.
2. The number of declared branches (D2): 152 by uproot 5.7.7, counted
   twice; 147 in `root_to_csv.py`. Read ROOT's own count; then correct the
   docstring and For the Curious 5 (148 empty columns) in the same commit.
3. The quote's wording and year (slide 2).
4. The M2 Pro's clock rate; the build laptop's parts if it is another
   machine (slides 25, 32).
5. Closed: "an AND gate takes 6 transistors" is in the teardown clip
   (`videos/manifest.toml`, the note of `Laptop_CPU_Teardown.mp4`: "6
   transistors wired into an AND gate"). Slide 29 cites the clip.
6. Closed: the three clips' credit lines are those of 3.9, copied from the
   manifest. Check only that the EUV excerpt still plays from the deck's
   video host.
7. Timepix4: pixels, pitch, process, area, the photograph's licence.
8. The tape archive: its page's address; the time to the first byte; that
   "1 EB on about 60 000 tapes" still stands; the native capacity of the
   cartridges in use (slides 47, 49, 51 say "about 17 TB on average" until
   then).
9. `MemoryScale`'s latencies stay orders of magnitude from the research
   file; the tape row's value once item 8 is known.
10. Pyodide's `sys.getsizeof` values (D7).
11. The machine check's real runs: tools, date, five answers; the line's
    output on the build laptop's CPython (2998976 on 3.14.10).
12. The process list rows, the number of processes, the memory of an
    editor, a spreadsheet and Python with the table open (slides 55, 56,
    58).
13. The file's "changed" date and owner as the build laptop shows them
    (slide 57); its permissions (For the Curious 6).
14. The laptop's own zip of the CSV (Python's `zipfile`: 1 742 325).
15. Seminar: CircuitVerse without an account, or the fallback; the first
    bytes `root` of the ROOT file; the sizes of the five-row zip and
    spreadsheet file; the Vilnius file's size on the day (it grows); its
    zip and spreadsheet sizes and the spreadsheet's memory; LibreOffice
    Calc's installers and their size, and that Calc and Excel each show as
    one process; how Task Manager and Activity Monitor show the browser
    before and after five tabs; the Hex Editor's install line.
16. Closed by the shared kit: `FormulaSteps` takes one subset in every deck
    (\div, \frac, \times, \approx, \leftarrow, |, e^{}, %). Slides 18,
    19 and 43 use \frac in their defining steps and \div in arithmetic;
    52 needs neither.
17. The B200's two dies of about 104 billion each (research file, line 30,
    from Nvidia's page): read the page again, since slide 39 states it.

## 9. Critic notes

The review's 22 issues are all applied. Where the brief does something
other than the wording of a fix, the reason is here.

1. **Issue 1, the minutes of the machine check.** The fix assumes "Memory
   Is a Row of Numbered Cells" ends at minute 73. With the other fixes
   applied (the room 7 min, the float ladder, the EUV clip before the
   cells) the design's order ends that slide at minute 80.5, so the check
   would run 80.5–87.5 and still miss the window. The brief keeps the check
   right after the numbered cells, as asked, and moves the chip counts
   behind it: the cells end at minute 67 and the check runs 67–74. This
   changes the order inside Part 2, so it is decision D5, with the design's
   order as the alternative.
2. **Issues 2, 6 and 15 against issue 4, on the old slide 20.** The picture
   of 32 squares is folded into `FloatBits`' opening state, with the caption
   asked for. A slide stays in its place with other content: the step
   1880.649 = 1.8365713 × 2¹⁰ and the definition of a floating-point
   number, which issue 4 asks for "on slide 20 (or the `FloatBits`
   caption)". A demo's one caption of 25 words cannot hold a definition, a
   worked step and the rule of the leading 1; the caption carries the bit
   counts and the leading 1 only. The title is new ("The Same Mass as
   Digits × a Power of **Two**"), so the number-play title is gone. The
   main path still comes to 114.5 min.
3. **Issue 4, "float32" before its definition.** Besides the definition on
   slide 19, slide 4's bar is labelled "as numbers of 4 bytes each", so the
   word float32 first appears where it is defined.
4. **Issues 7 and 18, the skip list.** Both lists start with the DRAM clip,
   which issue 11 removes. The clip named first is the FinFET clip, because
   slide 27 draws the same switch; the EUV clip has no drawn twin and was
   asked for by the lecturer. `FloatBits` leaves the list: it now carries
   the picture of the 32 bits. Design 6.1 wants a demo on the list, so
   `RowsTimesBytes` is named last.
5. **Issue 8.** The first option is taken (all nine points, "B200 (two
   dies)", the title "Transistors per Chip Package"). The caption adds what
   is counted, the processor's dies, because the packages of the H100 and
   the M2 Pro also hold memory chips that the counts leave out.
6. **Issue 11, the clip's name and place.** The manifest's file is
   `EUV_Machine_3D.mp4`, not `EUV_Lithography_3D`. It sits after the quick
   check that closes the doublings (slide 43), one slide later than "after
   slide 35", so the check follows its formula directly. Willow and GPUs:
   decision D9 names P13 for both.
7. **Issue 12.** Both suggestions are used: the register has 16 bits, and
   the overflow at 297 is the `**Ask:**`. The clock control became four
   buttons because the demo now comes before the explainer of the
   logarithmic axis (D5).
8. **Issue 13.** Beyond the eight notes named, the same faults were removed
   from the notes of the half adder ("all along"), the toy CPU ("nothing
   else happens in a processor") and the cores ("a subject of its own").
   The `**Do:**` on slide 10 still names slide 17: it is a stage direction
   for the lecturer about a prop.
9. **Issue 20.** The recount was made in this revision: uproot 5.7.7 gives
   152 branches with 152 different names, 4 with data. The mark *verify*
   stays, because the docstring's 147 has no known origin and ROOT's own
   count has not been read.
10. **Issue 1, "32 (8 + 24)".** Adopted. The measured 32.7 bytes a mass is
    larger because the list built by a comprehension keeps spare room; the
    note of slide 36 says so.
11. **Consequences of the new place of the machine check, not asked for by
    an issue.** Slide 25 gains the caption that states MB, GB and TB (the
    prefix table comes after the check); the old title "Where the 3.0 MB
    Go" became "A List Holds Addresses, an Array Holds the **Values**",
    since it echoed the Answer slide's title; D6's Timepix4 slide loses its
    corner tag, which D6 already gave to the tape archive alone.
12. **Issue 7, Permissions.** Moved to For the Curious as asked. The
    design's part list names permissions on the main path, so this is
    decision D8; the brief for P3 does not use the term.

Slide numbers in items 1–12 are those of the first revision, before the
check slide 36 was added.

13. **Coherence fix 1, division.** Defining steps in `FormulaSteps` are
    stacked fractions (slides 18, 19, 43); running arithmetic keeps ÷;
    slide 20's place values were written with "/" and are now stacked
    fractions. Units such as MeV/c² keep their solidus on the data card:
    they are unit symbols, not a division. If the style guide's section 5
    does not name units as the exception, the card writes "MeV per c²"
    (for Home and the style-guide brief).
14. **Coherence fix 2, numbers.** Four-digit numbers closed (1024, 2048,
    2300, 1000, 3996, 1348, 9989, 1030, 1264). Two readings of the table
    exception: the chip table of slide 39 keeps 2 300 (a column with 29 000
    in it), and so do the marks of the ruler on slide 41 (a vertical column
    of marks with 10 000 under 1 000); the point labels and clicks there
    write 2300. No "%" had a space before it.
15. **Coherence fix 3, data cards.** 1.1 is now the `lhcb-d0-401` entry's
    common rows plus `columns_used` and `row_verbatim`; licence CC0 1.0 as
    P11 opened it; no year; no branch count. The Vilnius file of the
    seminar takes the `ghcn-vilnius` licence row (P7's quotation plus "no
    licence named; not CC0"), 6.1 MB, no WMO sentence. The fix names five
    common rows; the card's first row, "What", is kept with them.
16. **Coherence fix 4, notation.** "<" and "≤" left slide 19, For the
    Curious 2 and the number table of 1.2: comparisons in words ("1024
    fits under 1880.649, 2048 does not"). Slide 34 counts memory cells from
    0; it says nothing about Python, so the registry's "Python counts from
    0" (P4) is not restated here.
17. **Coherence fix 5, seminar.** The page has no terminal and no Python,
    so the fixed Part 1 block does not apply and is said not to; the hand-in
    takes the fixed block's README result line and the three-line check log
    in `AI_USE.md`; no script and no `environment.yml`.
18. **Coherence fix 6, timing and the machine check.** Re-timed on the
    shared convention (8.1): 115.5 min, 59 slides. The machine check is two
    slides, as P1's: 35 (the machine's answer beside the hand's 732 664, at
    minute 66, where that number first exists) and the new 36
    (`part="check"`, the recorded line, 45 min before the end). The old
    slide 35 held both in one.
19. **Coherence fix 7, links in words.** "Uses" and "Used later in" are
    lecture titles as links with the notion in brackets; the two `**Say:**`
    lines name no week and say neither "last week" nor "next week".
20. **Coherence fix 8, the frame.** Data script `figures/src/p02_data.py`;
    every static figure in the family `hardware` with the prefix
    `viz_hardware_` (the fix lists P8, P11 and P12 for renaming; P2 used
    `viz_p02_` too and is renamed with them); `aims` from the four keys.
    New titles (35, 36) carry one bold keyword.
