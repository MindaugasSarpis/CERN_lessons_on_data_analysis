# 2: Inside a Computer

Where do the bytes of a table go? The lecture follows one table from LHCb,
91 583 pairs of a kaon and a pion with four numbers each, down to its bits
and then into the machine that holds it. As text the table takes 3 926 142
bytes, compressed 1 742 225, in CERN's ROOT format 1 289 541, and as a
Python list of its masses alone 2 998 976. The lecture first builds an adder
from switches and a number with a fraction from bits; then the processor,
its clock and cores, memory as numbered cells and the levels of memory from
registers to tape; then sizes predicted before they are measured, the
operating system, processes and paths.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (bits, bytes and
hexadecimal; a file is bytes plus a rule kept elsewhere).
**Used later in:** [The Command Line](lecture_3.md) (processes, files,
paths); [Algorithms and Data Structures](lecture_6.md) (numbered cells, the
time of one access); [Data Visualisation](lecture_7.md) and
[Fitting by Gradient Descent](lecture_10.md) (the logarithmic axis);
A Signal on a Background, and How a Collaboration Checks It (the same
table); From a Laptop to the Grid (cores, sizes).

## What the lecture covers

1. **The data and the question** (slides 1–4): the LHCb table of CERN Open
   Data record 401; its sizes as CSV, compressed, predicted as numbers of
   4 bytes, and as ROOT.
2. **Numbers in bits** (slides 5–23): eight switches and 256 patterns; one
   mass as text and as bits; adding two bits; 7 + 1 in binary; four people
   add with a carry card (with the room); AND, OR, NOT; XOR; the half adder;
   a full adder and a chain of eight (demo); integers of fixed width;
   overflow; a number as sign, digits and a power of ten, then of two; 0.1 in
   binary; the 32 bits of a float32 (demo); the first row as text and as
   four float32.
3. **The machine** (slides 24–49): the parts of a computer; a transistor is
   a switch (two clips); switches make AND and OR; the CPU cycle; a toy CPU
   adds eight row lengths (demo); clock and cores; memory as numbered cells
   (demo); the machine check; a list holds addresses, an array the values; the
   transistor counts of nine chips on a linear axis, the logarithmic axis,
   both axes (demo), the doublings; the EUV clip; Timepix4; memory from
   registers to tape; the time of one access (demo); the CERN Tape Archive.
4. **Sizes and the operating system** (slides 50–57): prefixes; rows ×
   bytes per row; the size for any number of rows (demo); the operating
   system; a process; a file under a path.
5. **The answer** (slide 58), **Recap** (59), **For the Curious** (60–66),
   **Check Yourself** (67–73), Glossary.

Six **Quick Check** slides (11, 22, 33, 38, 44, 56) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols, a number from the
table pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| binary addition and the carry | 8–11 | `0111` + `0001` = `1000`, 7 + 1 = 8 |
| truth tables, from gates to an adder | 12–15 | 1 + 1 + 1 = `11` |
| integers of fixed width, overflow | 16, 17 | 127 + 1 = −128 in 8 signed bits |
| a float: sign, digits, power | 18–22 | 1880.649 = 1.8365713 × 2¹⁰; 0.1 is stored as 0.100000001490116 |
| the memory of a list | 34–38 | 91 583 × 8 = 732 664 bytes by hand; 2 998 976 measured |
| the logarithmic axis | 39–44 | 2300 to 208 billion: 8 tenfold steps, 26 doublings |
| orders of magnitude; rows × bytes per row | 51–53 | 91 583 × 43 = 3 938 069 bytes, measured 3 926 142 |

## Lecture notes

### The data and the question (slides 1–4)

The table comes from CERN Open Data record 401, "LHCb event file for real
measurement" (DOI 10.7483/OPENDATA.LHCb.E7EJ.JUWR), made by the LHCb
collaboration for the International Masterclasses and released under
Creative Commons Zero v1.0 Universal (CC0 1.0). Each row is a candidate for
the decay of a D⁰ meson into a kaon and a pion: a pair of particles found
together, with four numbers kept for it: `M`, the mass of the pair
(MeV/c²); `PT`, its momentum across the beam (MeV/c); `TAU`, its decay time
(ns); `IPCHI2`, how well it points back to the collision (no unit). The
record counts 53 948 collisions; one collision can give more than one pair,
so the table has 91 583 rows. `TAU` holds `-100.0` in 49 rows: the mark for
a decay time that could not be computed.

The file at the public address is `MasterclassData.root` (1 289 541 bytes),
in ROOT, the binary format of CERN's experiments. `D0_KPi.csv` (3 926 142
bytes) is its four filled columns written as text by `root_to_csv.py`,
committed with it in the workbook's `data/` folder. Every one of the
366 332 values of the CSV is the shortest decimal text of the 32-bit number
in the ROOT file, in the same order: nothing is lost either way.

### Numbers in bits (slides 5–23)

Eight switches have 2⁸ = 256 patterns. The pattern `00110001` is 32 + 16 +
1 = 49, and the text rule called ASCII says 49 is the character "1", the
first byte of the file's first row. The same mass, 1880.649, is 8 bytes as
text (one per character, the point is `2E` = 46) and 4 bytes as a number:
the 32 bits `01000100 11101011 00010100 11000101`, labelled `44 EB 14 C5`
in hexadecimal.

Adding in binary is adding in decimal with a column that overflows at two:
1 + 1 = 10, write 0 and carry 1. In 7 + 1 = `0111` + `0001` the carry runs
through three columns, as in 999 + 1. Each column needs only one rule:
count the ones, the carry included; show the last bit of the count; pass a
carry when the count is 2 or 3. That is what the four volunteers do and
what a full adder does.

A logic gate takes bits in and gives one bit out; its truth table lists the
output for every input. AND gives 1 only when both inputs are 1, OR when at
least one is, NOT turns a bit over. XOR, "exactly one of two", is (A OR B)
AND NOT (A AND B). The sum column of the two-bit addition table is XOR of
the inputs and the carry column is AND: a half adder. A full adder also
takes the carry from the right: two half adders and an OR. Eight full
adders in a chain add two bytes; a carry out of the last one has nowhere to
go.

A binary file or an array fixes the width of each integer: 8 bits hold 0
to 255, 16 bits 0 to 65 535, 32 bits 0 to 4 294 967 295. Counting the
91 583 rows needs 17 bits (2¹⁶ = 65 536 is too few). Past the top the
pattern wraps round without an error: `01111111` + 1 = `10000000`, which is
128 read as unsigned and 128 − 256 = −128 read as signed, where the
patterns from `10000000` on stand for their value minus 256.

A number with a fraction is kept as a sign, digits and a power: 1880.649 =
1.880649 × 10³ and 0.00041271152 = 4.1271152 × 10⁻⁴, where 10⁻⁴ means
1 ÷ 10⁴. A computer uses a power of two: the largest one below the number,
2¹⁰ = 1024 for the mass, so 1880.649 = 1.8365713 × 2¹⁰, with the digits
then written in binary. This triple is a floating-point number; float32
keeps it in 32 bits: 1 for the sign, 8 for the power (stored plus 127) and
23 for the digits after the leading 1, which is always 1 and not stored. 24
binary digits are about 7 decimal digits. One tenth has no end in binary,
0.000110011001100…, as one third has none in decimal; rounded to 24 binary
digits it is stored as 0.100000001490116. The float just below is
0.0999999940395355: 0.1 lies between the two, and the nearer one is kept.
The step from one float to the next grows with the number: 0.0000000075
near 0.1, 0.00012 near the mass, 2 from 16 777 216 on, where 16 777 217 is
stored as 16 777 216. In 64-bit floats, which keep 53
binary digits (about 16 decimal), 0.1 + 0.2 gives 0.30000000000000004.
Measured numbers are therefore compared within a tolerance.

The first row is 43 bytes as text (8 + 9 + 13 + 9 characters, 3 commas, a
line end) and 16 bytes as four float32; text rows run from 32 to 48 bytes,
binary rows are all 16. Neither form says what the numbers mean: that rule
is kept elsewhere.

### The machine (slides 24–49)

The processor (CPU) runs instructions; memory (RAM) holds what is being
worked on and loses it without power; storage (an SSD) keeps the files. The
laptop of the slides is an Apple M2 Pro with 12 CPU cores, 19 GPU cores,
16 GB of memory and 1 TB of storage.

A transistor is a switch worked by a voltage on its gate (the transistor's
control input, not a logic gate): 1 V lets current through, 0 V stops it.
Two in a row pass current only when both are on, an AND; two side by side
when either is, an OR. In a chip an AND gate takes six transistors: four
make "not AND" and two more turn it over, as the teardown clip shows.

The CPU repeats a cycle: fetch the next instruction from memory, decode
which operation on which cell, execute it through the gates. An instruction
is itself a number: in the toy byte `0001 0011`, `0001` means add and
`0011` names cell 3. The toy CPU of slide 31 adds the lengths of the file's
first eight rows (43, 44, 43, 42, 40, 42, 43, 43 bytes) into a register, a
cell inside the processor: 43, 87, 130, 172, 212, 254, 297, 340, in eight
instructions and 24 ticks of its clock. An 8-bit register would overflow at
the seventh: 297 − 256 = 41. At 3 billion ticks a second (3 GHz) one tick
is 0.33 ns, in which light travels 10 cm, and all 91 583 masses take
274 749 ticks, 0.09 ms. Each of the 12 cores is a processor of its own.
Apple publishes no clock rate for the M2 Pro; 3 GHz is a round number.

Memory is a row of numbered cells; the number of a cell is its address.
With 4 bytes a mass, mass 1000 sits at byte 999 × 4 = 3996, one
multiplication away; in the text file, whose rows are 32 to 48 bytes long,
row 1000 is found only by counting line ends from the start: 1000 of them,
with 42 858 bytes before the row. For the last mass, 91 583, the cell is at
byte 91 582 × 4 = 366 328, and the text row starts after 3 926 099 of the
file's 3 926 142 bytes.

A Python list holds, for each item, the 8-byte address of an object; a
Python float is an object of 24 bytes (8 of value, 16 of bookkeeping). The
list of the 91 583 masses, built with `[float(v) for v in column]`, takes
800 984 bytes itself (it keeps spare room for growth; a copy made with
`list()` takes 732 728) and its items 91 583 × 24 = 2 197 992: 2 998 976
bytes in all, 32.7 a mass. An array fixes the kind of number, as a binary
file does: `array('d')` takes 732 744 bytes, `array('f')` 366 412.

Nine chips, from the Intel 4004 (1971, 2300 transistors) to the Nvidia
B200 (2024, 208 billion in one package of two dies of about 104 billion),
span a factor of 9.0 × 10⁷. On a linear axis to 220 billion six of the nine
points lie on zero. On a logarithmic axis each mark is ten times the one
below, so equal distances are equal factors and the counts fall on a
straight line: 7.96 tenfold steps, 26.4 doublings in 53 years, one doubling
every 2.0 years (Moore's observation). Sources:
`docs/research/2026-12-week9-hardware-facts.md`.

The levels of memory trade speed for size: registers take about 0.3 ns
(one tick), cache 3 ns, RAM 100 ns, an SSD 100 µs, a hard disk 10 ms, a
tape a few minutes to the first byte (2 minutes in the demo). With a
register read stretched to one second, RAM takes 5.6 minutes, the SSD 3.9
days, the hard disk 1.1 years and the tape about 13 000 years; a round trip
from Vilnius to CERN, 46 ms, would be 4.9 years. Another computer is a link,
not a level of memory: the demo draws it under a rule and leaves it out of
"slowest level" and the ratio. The 46 ms was measured with `ping cern.ch`
from Vilnius in 2026; light in glass needs at least 16.5 ms for the 1645 km
there and back. The other latencies are orders of magnitude, not
measurements of this laptop.

CERN announced on 17 December 2025 that it stores one exabyte (10¹⁸ bytes)
of LHC data, most of it on magnetic tape, on about 60 000 tapes: 17 TB a
tape on average. The CERN Tape Archive (`cta.web.cern.ch`) holds over
1.4 EB in all; its cartridges hold 18 TB (LTO-9) to 50 TB (IBM 3592 JF)
natively. Timepix4, designed by the Medipix4 collaboration at CERN, has
448 × 512 pixels 55 µm apart on about 7 cm², made in 65 nm CMOS; each pixel
counts and times the hits of particles (`medipix.web.cern.ch/medipix4`).

### The machine check (slides 35–36)

The question as a student types it, with `D0_KPi.csv` attached: "How much
memory do 91 583 masses take in Python?" Run on 21 December 2026 in three
new chats of a chat assistant that runs Python. All three ran code on the
file; all three gave the list and the array apart. The answers in full:

**Run 1.**

> 91,583 masses take about 0.73 MB as a NumPy float64 array, or about 3.0
> MB as a plain Python list of floats. I checked this by loading the `M`
> column from your file, which has exactly 91,583 rows.
>
> | Storage | Per value | Total for 91,583 values |
> |---|---|---|
> | NumPy `float64` array (or pandas column, or `array.array('d')`) | 8 bytes | 732,664 bytes, about 0.73 MB |
> | NumPy `float32` array | 4 bytes | 366,332 bytes, about 0.37 MB |
> | Python `list` of `float` | 8-byte pointer plus a 24-byte float object, so 32 bytes | 800,984 bytes for the pointers plus 2,197,992 bytes for the float objects, so 2,998,976 bytes, about 3.0 MB |
>
> - **Overhead:** Each container adds roughly 100 bytes of its own, which
>   is negligible here.
> - **float32 precision:** `float32` halves the memory, but it keeps only
>   about 7 significant digits. That is enough for masses near 1865 MeV
>   only if you don't need sub-keV precision.
> - **Other columns:** Each extra column of the same length (`PT`, `TAU`,
>   `IPCHI2`) costs the same again. All four columns as `float64` would be
>   about 2.9 MB.

**Run 2.**

> It depends on how you store them. I loaded the M (mass) column of your
> file, which has 91 583 values, and measured it on 64-bit CPython 3.14.
>
> | Storage | Memory |
> |---|---|
> | Python `list` of `float` objects | about 3.0 MB (2 998 976 bytes) |
> | NumPy `float64` array | 732 664 bytes of data (about 0.73 MB; 732 776 bytes counting the array object) |
> | `array.array('d')` | about 0.73 MB (732 744 bytes) |
> | NumPy `float32` array | 366 332 bytes (about 0.37 MB) |
>
> - **List:** the list itself holds one 8-byte pointer per element, which
>   is 800 984 bytes. Each float is a separate Python object of 24 bytes,
>   which adds another 2 197 992 bytes. Together that is about 3.0 MB,
>   roughly 33 bytes per mass.
> - **`float64` array:** the values are stored contiguously at 8 bytes
>   each, so 91 583 × 8 = 732 664 bytes. This is about 4 times smaller than
>   the list.
> - **`float32` array:** it is half the size again, but it keeps only about
>   7 significant digits. A mass like 1880.649 survives, but you should
>   check that it is precise enough for your fit.
>
> If you just want the data in memory, use a NumPy `float64` array. That
> is about 0.7 MB, which is small by any modern standard.
>
> These numbers cover only the mass column. Your file has four columns (M,
> PT, TAU, IPCHI2). As `float64` arrays they would take about 2.9 MB in
> total, or about 12 MB as lists of floats.

**Run 3.**

> The 91,583 mass values (column M of D0_KPi.csv, range 1766.2096 to
> 2453.6584) take about:
>
> - Plain Python list of float objects: about 3.0 MB (2,998,976 bytes).
>   That is the list's pointer array (800,984 bytes) plus 91,583 float
>   objects at 24 bytes each (2,197,992 bytes).
> - array.array('d') or NumPy float64 array: 732,664 bytes (about 0.73
>   MB), 8 bytes per value.
> - NumPy float32 array: 366,332 bytes (about 0.37 MB), half the precision.
>
> So in a plain list the values take about four times the memory they need
> in a NumPy or array.array. These figures cover the values only, not the
> rest of the CSV or the Python process.

The number by hand, 91 583 × 8 bytes = 732 664 bytes, counts the values
only: right for an array, not for a list. The expected failure, a tool that
gives 0.73 MB for a list, did not happen in these three runs: each counted
8 bytes of address in the list and 24 bytes of object for each number. The
check of slide 36 is one line run on 64-bit CPython 3.14.10, with its two
parts:

```pycon
>>> sys.getsizeof(masses)
800984
>>> sys.getsizeof(masses[0])
24
>>> sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])
2998976
```

(Run 1 rounds `array.array('d')` to 732 664; it measures 732 744 with its
header.) The same question as a specification: "A Python list holds 91 583
floats, read from the column M of a CSV file with `[float(v) for v in
column]` (CPython 3.14, 64-bit). How many bytes do the list and its items
take together? Give code that measures it with `sys.getsizeof`, and say
what the number includes." The slide shows the line as recorded, not as a
runner block: the Python that runs in a browser is a 32-bit build, where an
address takes 4 bytes, not 8, so it would print another number.

### Sizes and the operating system (slides 50–58)

Each prefix is three tenfold steps: kB 10³, MB 10⁶, GB 10⁹, TB 10¹², PB
10¹⁵, EB 10¹⁸ bytes (file managers that print MiB use 2²⁰ = 1 048 576). An
order of magnitude is the power of ten of a number. A size is predicted
before it is measured: 9 × 10⁴ rows × 4 × 10¹ bytes = 36 × 10⁵, about
4 MB; exactly, 91 583 × 43 = 3 938 069 bytes against 3 926 142 measured,
0.3% less, because the mean row is 42.87 bytes and the header adds 16. A
compressed size cannot be predicted by multiplying: gzip makes the CSV
1 742 225 bytes, still larger than the four float32 columns uncompressed
(1 465 328). ROOT compresses each column on its own: 1 273 130 bytes of
numbers and 16 411 that describe the table.

The operating system (macOS, Windows, Linux) sits between the programs and
the hardware: it shares the cores, hands out memory, keeps the files and
guards who may do what. A program is a file; a process is that program
running, with a number (its process id), its own memory and a share of the
cores. Two programs that open the same file make two copies in memory and
leave one on disk. A file is bytes under a path; the name, the size, the
dates and the owner are kept by the operating system, beside the bytes.

Bytes per value, for the 366 332 values: 10.7 as text, 4.8 as gzipped text,
4.0 as float32, 3.5 as ROOT; in a Python list, 32.7 a mass.

??? info "For the lecturer"

    **Props for slide 10:** 8 bit cards (A = 0 1 1 1, B = 0 0 0 1), 4
    two-sided answer cards (0 on one side, 1 on the other) and 4 carry
    cards, made of paper. About 2 min to place four volunteers and explain
    the rule card, then three sums: 7 + 1 → `1000`, three carries;
    7 + 7 → `1110`; 15 + 1 → `0000` and one carry card left over. Optional,
    if bought: an LED or a lamp per volunteer instead of the answer cards.

    **Skip list, in this order:** the FinFET clip (28; slide 27 draws the
    same switch), Timepix4 (46), the Quick Check "Two Programs Open the Same
    File" (56), the demo `RowsTimesBytes` (53; its sizes are on slides 52
    and 58). The CERN slide and the machine check stay.

    **A Business School block** can take Part 2 (slides 24–49) and Part 3
    (50–59) alone; from Part 1 it needs slides 6, 7 and 23.

    **Before the lecture, to record on the lecture laptop** (cells marked
    *to record* on the slides): five rows of Activity Monitor or Task
    Manager (name, process id, CPU share, memory), among them a Python
    process holding the 91 583 masses as a list, and the number of
    processes (slide 55); the memory of an editor, a spreadsheet and Python
    with the table open (slide 58). Check that the three clips play from
    the deck's video host. Run the student's prompt on the room's own chat
    tools and replace the machine row of slide 35 if the answer differs.

## Check yourself

1. `1001`.
2. −128.
3. 0.100000001490116.
4. 40 MB.
5. Equal factors.
6. About 32 MB (8 MB as an array).

## Paired seminar

[Seminar 2 · Inside a Computer](../seminars/seminar_02.md): a half adder
and a 4-bit adder in a browser logic simulator; the laptop's process list;
a typed table predicted, then measured as text, zipped, as a spreadsheet
file and as ROOT; the lecture's prompt live; then a problem on the size of
the Vilnius weather record.
