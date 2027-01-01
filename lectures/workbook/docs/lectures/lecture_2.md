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
paths); [Data Visualisation](lecture_6.md) and
[Fitting by Gradient Descent](lecture_9.md) (the logarithmic axis);
A Signal on a Background, and How a Collaboration Checks It (the same
table); [Algorithms and Data Structures](lecture_12.md) (numbered cells, the
time of one access); From a Laptop to the Grid (cores, sizes).

## What the lecture covers

1. **The data and the question** (slides 1–4): the LHCb table of CERN Open
   Data record 401; its sizes as CSV, compressed, predicted as numbers of
   4 bytes, and as ROOT.
2. **Numbers in bits** (slides 5–32): eight switches and 256 patterns; one
   mass as text and as bits; adding two bits; 7 + 1 in binary; four people
   add with a carry card (with the room); AND, OR, NOT; XOR; the half adder;
   a full adder and a chain of eight (demo); integers of fixed width;
   overflow; the powers of ten from 10³ to 10⁻⁴; a number as sign, digits and
   a power of ten, then of two; the places right of the binary point; 0.1 in
   binary, found by doubling; the first mass written into a float32 one
   digit a click and read back (the main slide); the 32
   bits of a float32 (demo); the first row as text and as four float32.
3. **The machine** (slides 33–63): the parts of a computer; a transistor is
   a switch (two clips); switches make AND and OR; the adder counted in
   transistors; the CPU cycle; a toy CPU adds eight row lengths (demo); clock
   and cores; memory as numbered cells (demo); the machine check, with a
   list's addresses and an array's values between its two slides; the
   transistor counts of five chips (all nine in For the Curious); nine on a
   linear axis, the logarithmic axis, both axes (demo), the doublings; the EUV clip; Timepix4; memory from
   registers to tape; the time of one access (demo); the CERN Tape Archive.
4. **Sizes and the operating system** (slides 64–74): prefixes; rows ×
   bytes per row, from one row, from eight, and between two bounds; the size
   for any number of rows (demo); the operating system; a file under a path
   and what the operating system keeps beside its bytes; a process; one file
   open in two programs, then in three processes.
5. **The answer** (slide 75), **Recap** (76), **For the Curious**
   (77–84), **Check Yourself** (85–91), Glossary.

Six **Quick Check** slides (11, 31, 44, 49, 57, 73) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols, a number from the
table pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| binary addition and the carry | 8–11 | `0111` + `0001` = `1000`, 7 + 1 = 8 |
| truth tables, from gates to an adder | 12–18 | 1 + 1 + 1 = `11` |
| integers of fixed width, overflow | 19–21 | 127 + 1 = −128 in 8 signed bits |
| a negative power | 22–24 | 0.00041271152 = 4.1271152 × 10⁻⁴ |
| a float: sign, digits, power | 23–26, 30, 31 | 1880.649 = 1.8365713 × 2¹⁰ |
| a fraction in binary; rounding to 24 digits | 27–30 | `0.101` = 0.625; 0.1 is stored as 0.100000001490116; 1880.649 as 15 406 277 ÷ 8192 |
| the memory of a list | 45–49 | 91 583 × 8 = 732 664 bytes by hand; + 91 583 × 24 + 68 320 = 2 998 976 |
| the logarithmic axis | 50–57 | 2300 to 208 billion: 8 tenfold steps, 26 to 27 doublings |
| orders of magnitude; rows × bytes per row | 65–68 | 91 583 × 43 = 3 938 069 bytes, measured 3 926 142 |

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

### Numbers in bits (slides 5–32)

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
patterns from `10000000` on stand for their value minus 256. The reason:
`11111111` + 1 gives `00000000` in eight columns, so `11111111` must be the
number that gives 0 when 1 is added, −1 = 255 − 256. The same adder then
serves both readings.

Counters in real machines overflow in the same way. In 2015 the American
aviation authority ordered that the electrical power of every Boeing 787 be
switched off at least every 120 days: a software counter in its generator
control units overflows after 248 days of continuous power, and with all
four units started together the aircraft would lose its alternating current
([airworthiness directive 2015-09-07](https://www.federalregister.gov/documents/2015/05/01/2015-10066/airworthiness-directives-the-boeing-company-airplanes)).
The directive does not say how the counter is built. A signed 32-bit counter
that adds 1 every hundredth of a second fits: its largest value is
2³¹ − 1, and 2³¹ × 0.01 s = 21 474 836 s = 248.6 days.
A directive of 2018, 2018-20-15, replaced the order with new software.

Going down the powers of ten, each value is the one before divided by ten
and each power is one less: 10³ = 1000, 10² = 100, 10¹ = 10. The rule does
not stop there: 10⁰ = 1, 10⁻¹ = 0.1, 10⁻² = 0.01, 10⁻³ = 0.001, 10⁻⁴ =
0.0001. The minus counts the divisions by ten below 1, so 10⁻⁴ = 1 ÷ 10⁴.

A number with a fraction is kept as a sign, digits and a power: 1880.649 =
1.880649 × 10³ and 0.00041271152 = 4.1271152 × 10⁻⁴. A computer uses a power
of two: the largest one below the number,
2¹⁰ = 1024 for the mass, so 1880.649 = 1.8365713 × 2¹⁰, with the digits
then written in binary. This triple is a floating-point number; float32
keeps it in 32 bits: 1 for the sign, 8 for the power (stored plus 127) and
23 for the digits after the leading 1, which is always 1 and not stored. 24
binary digits are about 7 decimal digits.

Right of the binary point the places are halves of the one before, as they
are tenths in decimal: 2⁻¹ = 0.5, 2⁻² = 0.25, 2⁻³ = 0.125, 2⁻⁴ = 0.0625. So
`0.101` is 0.5 + 0.125 = 0.625 and `0.11` is 0.75. The digits of the mass,
1.8365713, begin `1.1101` = 1 + 0.5 + 0.25 + 0.0625 = 1.8125.

To find the digits of a fraction, double it again and again. Doubling moves
every binary digit one place to the left, as multiplying by ten does in
decimal, so the digit that arrives before the point is the next digit; it is
written down and taken off. 0.625 × 2 = 1.25: digit 1, keep 0.25; 0.25 × 2 =
0.5: digit 0; 0.5 × 2 = 1.0: digit 1, nothing left. That is `0.101` again,
and it ends.

| Row | Kept × 2 | Digit | Keep |
|--|--|--|--|
| 1 | 0.1 × 2 = 0.2 | 0 | 0.2 |
| 2 | 0.2 × 2 = 0.4 | 0 | 0.4 |
| 3 | 0.4 × 2 = 0.8 | 0 | 0.8 |
| 4 | 0.8 × 2 = 1.6 | 1 | 0.6 |
| 5 | 0.6 × 2 = 1.2 | 1 | 0.2 |

The fifth row keeps 0.2, the value the second row started from, so rows 2 to
5 come again for ever: 0.1 = 0.0 0011 0011 0011… One tenth has no end in
binary, as one third has none in decimal, where 10 ÷ 3 leaves 1 each time.

A float32 therefore rounds. The main slide of this part writes the first
mass of the file into a float32 one digit a click, and the room calls each
digit before it shows. The whole part, 1880, takes the places of two from
the largest that fits: 1880 − 1024 = 856, 856 − 512 = 344, 344 − 256 = 88,
128 does not fit, 88 − 64 = 24, 32 does not fit, 24 − 16 = 8, 8 − 8 = 0, and
4, 2 and 1 take 0: `11101011000`, 11 of the 24 digits. The 13 left go after
the point, found by doubling 0.649: 1.298, 0.596, 1.192, 0.384, 0.768,
1.536, 1.072, 0.144, 0.288, 0.576, 1.152, 0.304, 0.608, digits
`1010011000100`. One more doubling, 1.216, gives the 25th digit, a 1, with
0.216 left: more than half of the last place, so the last digit is rounded
up, to `…101`. Then the point moves 10 places to the left, × 2¹⁰; the sign
is 0, the power is stored as 10 + 127 = 137 = `10001001`, and the leading
1, always 1, is not stored: the 32 bits make the bytes `44 EB 14 C5`, the
four bytes of the mass as a number. Read back, the last of the 13 places
after the point is worth 2⁻¹³ = 1 ÷ 8192 = 0.000122, and every float32
from 1024 to 2048 is a whole number of these steps: the 24 digits as one
whole number are 15 406 277, and 15 406 277 ÷ 8192 = 1880.6490478515625
is what is stored, 0.0000479 above the number in the file
(1880.649 × 8192 = 15 406 276.608, and 15 406 277 is the nearest whole number). The next float below is 1880.64892578125. (The bytes
`44 EB 14 C5` are not 15 406 277 in hexadecimal: the leading 1 is not
stored, and `EB` is one bit of the power followed by seven bits of the
digits.) Above 2048 the whole part needs 12 digits, 12 are left, and the step
is 0.000244. For 0.1 the last digit kept is worth 2⁻²⁷: 0.1 × 2²⁷ =
13 421 772.8, rounded to 13 421 773, so 0.1 is stored as 0.100000001490116.
The float just below is 0.0999999940395355. The step grows with the number:
0.0000000075 near 0.1, 0.00012 near the mass, 2 from 16 777 216 on, where
16 777 217 is stored as 16 777 216: it lies exactly halfway between two
floats, 16 777 216 and 16 777 218, and the rule for a tie takes the pattern
whose last bit is 0. In 64-bit floats, which keep 53
binary digits (about 16 decimal), 0.1 + 0.2 gives 0.30000000000000004.
Measured numbers are therefore compared within a tolerance.

The first row is 43 bytes as text (8 + 9 + 13 + 9 characters, 3 commas, a
line end) and 16 bytes as four float32; text rows run from 32 to 48 bytes,
binary rows are all 16. Neither form says what the numbers mean: that rule
is kept elsewhere.

### The machine (slides 33–63)

The processor (CPU) runs instructions; memory (RAM) holds what is being
worked on and loses it without power; storage (an SSD) keeps the files. The
laptop of the slides is an Apple M2 Pro with 12 CPU cores, 19 GPU cores,
16 GB of memory and 1 TB of storage.

A transistor is a switch worked by a voltage on its gate (the transistor's
control input, not a logic gate): 1 V lets current through, 0 V stops it.
Two in a row pass current only when both are on, an AND; two side by side
when either is, an OR. In a chip an AND gate takes six transistors: four
make "not AND" and two more turn it over, as the teardown clip shows. Two
switches in a row are not enough there, because a chip joins the output of a
gate to 1 V or to 0 V and never leaves it loose, which doubles the count.

In the usual circuits of a chip (static CMOS) NOT takes 2 transistors, AND 6
and OR 6 (Wikipedia, "Transistor count", section "Logic functions", read on
22 December 2026). The lecture's adder can then be counted. XOR = (A OR B)
AND NOT (A AND B) has four gates: 6 + 6 + 2 + 6 = 20. A half adder, XOR and
AND, has 26; a full adder, two half adders and an OR, 2 × 26 + 6 = 58; eight
in a chain 464. The Intel 4004 of 1971, with 2300 transistors, had about as
many transistors as five such adders (2300 ÷ 464 = 4.96); the 40 billion of an
M2 Pro would make about 86 million.
Designers draw a full adder directly, with 24 transistors (the same table),
so a chip's own eight-column adder needs 192.

The CPU repeats a cycle: fetch the next instruction from memory, decode
which operation on which cell, execute it through the gates. An instruction
is itself a number: in the toy byte `0001 0011`, `0001` means add and
`0011` names cell 3. The toy CPU of slide 42 adds the lengths of the file's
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
Python float is an object of 24 bytes (8 of value, 16 of bookkeeping). For
the 91 583 masses the addresses are 91 583 × 8 = 732 664 bytes, which is the
number found by hand; the objects are 91 583 × 24 = 2 197 992 bytes more,
together 2 930 656, 32 bytes a mass. The list built with
`[float(v) for v in column]` measures 800 984 bytes itself, 68 320 more than
its addresses: spare room for growth, and 56 bytes of its own header (a copy
made with `list()` takes 732 728). In all 2 998 976 bytes, 32.7 a mass. An array fixes the kind of number, as a binary
file does: `array('d')` takes 732 744 bytes, `array('f')` 366 412.

Nine chips, from the Intel 4004 (1971, 2300 transistors) to the Nvidia
B200 (2024, 208 billion in one package of two dies of about 104 billion),
span a factor of 9.0 × 10⁷. On a linear axis to 220 billion six of the nine
points lie on zero. On a logarithmic axis each mark is ten times the one
below, so equal distances are equal factors and the counts fall on a
straight line. A value between two marks is placed by factors too: half a
step up is the factor that gives 10 when it is used twice, 3.16 (3.16 × 3.16
≈ 10), so 3.1 million stands about halfway from 10⁶ to 10⁷, where a linear
scale between the same two marks would put it at 23%. 2300 stands 36% of the
way from 10³ to 10⁴ (14% on a linear scale).

From the 4004 to the B200 the factor is 90 million = 90 × 10⁶. Ten doublings
are 1024, about a thousand, so a million is about twenty doublings; 90 lies
between 2⁶ = 64 and 2⁷ = 128, six to seven more. That is 26 to 27 doublings
(26.4 with a calculator) in 53 years: 53 ÷ 27 = 1.96 to 53 ÷ 26 = 2.04 years
each, Moore's observation. The B200's 208 billion are two dies in one
package. With another last chip, counted the same way, the time changes little.
To the M2 Pro the factor is 17 million, and 17 lies between 2⁴ and 2⁵: 24 to
25 doublings in 52 years, 2.1 to 2.2 years each. To the H100 it is 35 million,
between 2⁵ and 2⁶: 25 to 26 in 51 years, 2.0 each. To one die of the B200 it is
45 million: 25 to 26 in 53 years, 2.0 to 2.1 each. (With a calculator: 24.1,
25.1 and 25.4 doublings.) The ruler of the demo measures the factor
between any two chips: from the 8086 to the Pentium 4 × 1448 in 22 years,
from the 80386 to the Core 2 Duo × 1058 in 21, two brackets of nearly the same
length. Sources: `docs/research/2026-12-week9-hardware-facts.md`.

The levels of memory trade speed for size: registers take about 0.3 ns
(one tick), cache 3 ns, RAM 100 ns, an SSD 100 µs, a hard disk 10 ms, a
tape a few minutes to the first byte (2 minutes in the demo). With a
register read stretched to one second, RAM takes 5.6 minutes, the SSD 3.9
days, the hard disk 1.1 years and the tape about 13 000 years; a round trip
from Vilnius to CERN, 42 ms, would be 4.4 years. Another computer is a link,
not a level of memory: the demo draws it under a rule and leaves it out of
"slowest level" and the ratio. The 42 ms was measured with `ping cern.ch` from Vilnius on 22 December 2026: four answers from 41.9 to 42.1 ms, the run Lecture 13 prints. The distance gives a lower bound: 1645 km there and as
much back are 3290 km, and light in glass covers 200 000 km a second, so the
round trip takes at least 16 ms (1.7 years in the stretched time). The rest
of the 42 ms is cable that does not run straight, and the machines on the
way. The other latencies are orders of magnitude, not
measurements of this laptop.

CERN announced on 17 December 2025 that it stores one exabyte (10¹⁸ bytes)
of LHC data, most of it on magnetic tape, on about 60 000 tapes: 17 TB a
tape on average. The CERN Tape Archive (`cta.web.cern.ch`) holds over
1.4 EB in all; its cartridges hold 18 TB (LTO-9) to 50 TB (IBM 3592 JF)
natively. Timepix4, designed by the Medipix4 collaboration at CERN, has
448 × 512 pixels 55 µm apart on about 7 cm², made in 65 nm CMOS; each pixel
counts and times the hits of particles (`medipix.web.cern.ch/medipix4`).

### The machine check (slides 46 and 48)

By kind ([Course map of the checks](../checks.md)): verification, the
machine's 2 998 976 bytes added up again from their parts (slide 48);
validation, which container is meant: the hand's 732 664 bytes are right
for an array and four times too few for a list (slide 47).

The question as a student types it, with `D0_KPi.csv` given: "How much
memory do 91 583 masses take in Python?" Run on 21 December 2026 in three
new sessions of Claude, told to answer as a chat assistant that may run
Python, run 3 with a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code on the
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
check of slide 48 rebuilds the 2 998 976 bytes from their parts. The parts
were measured with these lines on 64-bit CPython 3.14.10:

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
what the number includes." (The Python that runs in a browser is a 32-bit
build, where an address takes 4 bytes, not 8: the same lines print other
numbers there.)

### Sizes and the operating system (slides 64–75)

Each prefix is three tenfold steps: kB 10³, MB 10⁶, GB 10⁹, TB 10¹², PB
10¹⁵, EB 10¹⁸ bytes (file managers that print MiB use 2²⁰ = 1 048 576). An
order of magnitude is the power of ten of a number. A size is predicted
before it is measured: 9 × 10⁴ rows × 4 × 10¹ bytes = 36 × 10⁵, about
4 MB; exactly, 91 583 × 43 = 3 938 069 bytes against 3 926 142 measured,
0.3% less, because the mean row is 42.87 bytes and the header adds 16. The
first eight rows, 340 bytes together, give 42.5 a row and 3 892 278 bytes,
0.9% under the measured size: a few rows more or fewer move the prediction by
about a percent. The shortest and the longest row, 32 and 48 bytes, bound it:
no file of 91 583 such rows is smaller than 2 930 656 or larger than
4 395 984 bytes. A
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

Bytes per value, for the 366 332 values: 10.7 as text, of which 9.7 are
characters of the number and one is a comma or a line end, 4.8 as gzipped text,
4.0 as float32, 3.5 as ROOT; in a Python list, 32.7 a mass.

Why ROOT needs less than 4 bytes a value: it keeps each column together and
compresses it, so that a frequent byte gets a short code and a rare one a
longer code. The first byte of a float32 holds the sign and seven of the eight bits of the
power. All masses but one lie between 512 and 2048, so 91 582 of the 91 583
begin with the byte `44`. The other columns spread over more powers of two,
and the more different first bytes a column has, the less it shrinks:

| Column | Different first bytes | Worked out from the codes | In the ROOT file |
|--|--|--|--|
| `M` | 2 | 3.13 bytes a value | 3.16 |
| `PT` | 4 | 3.36 | 3.43 |
| `TAU` | 10 | 3.51 | 3.57 |
| `IPCHI2` | 19 | 3.69 | 3.74 |

The third column is worked out as follows. A byte that makes up a share p of
all bytes of a column gets a code of about log₂(1/p) bits. In `M` the byte
`44` is one byte in four, p = 1/4 = 2⁻², so it costs 2 bits. The second
bytes cost 5.5 bits on average, and each of the last two, which take all 256
values about equally often, 8.8: more than 8, because the short codes are
taken. Together 2.0 + 5.5 + 8.8 + 8.8 = 25.1 bits = 3.13 bytes. The file
needs 1 to 2% more: a real code has a whole number of bits, and the codes
are stored with the data.

A float32 takes 4 bytes and a float in a Python list 32, whatever the number;
11 bytes in CSV hold for numbers written with about nine characters, as here. Three million rows of six numbers are 18 million values:
72 MB as float32, about 190 MB as CSV, about 580 MB in Python lists.

??? info "For the lecturer"

    **Props for slide 10:** 8 bit cards and 4 answer cards, each with 0 on
    one side and 1 on the other, and 4 carry cards, made of paper. The bit
    cards start as A = 0 1 1 1 and B = 0 0 0 1 and are turned for each sum.
    About 2 min to place four volunteers and explain the rule card, then
    three sums: 7 + 1 → `1000`, three carries;
    7 + 7 → `1110`; 15 + 1 → `0000` and one carry card left over. Optional,
    if bought: an LED or a lamp per volunteer instead of the answer cards.

    **Skip list, in this order:** the FinFET clip (37; slide 36 draws the
    same switch), Timepix4 (59 and 60), the Quick Check "Two Programs Open
    the Same File" (73), the demo `RowsTimesBytes` (68; its sizes are on
    slides 66, 67 and 75). The CERN slide and the machine check stay.

    **A Business School block** can take Part 2 (slides 33–63) and Part 3
    (64–76) alone; from Part 1 it needs slides 6, 7 and 32, and for slide 39
    the gates and the adder (12–18).

    **Two Live moments on the lecture laptop:** Activity Monitor (Task
    Manager on Windows) sorted by memory, the number of processes and a
    Python process holding the 91 583 masses as a list (slide 72); the table
    open in an editor, a spreadsheet and Python, each process's memory read
    aloud (slide 74). Check that the three clips play from
    the deck's video host. Run the student's prompt on the room's own chat
    tools (the recorded runs used no chat
    product, and another tool may answer otherwise) and replace
    the machine row of slide 46 if the answer differs.

## Check yourself

1. `1100`.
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
