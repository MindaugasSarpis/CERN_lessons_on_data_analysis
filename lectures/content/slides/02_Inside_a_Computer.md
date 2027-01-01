---
layout: cover
title: "Inside a Computer"
aims: [tool-agnosticism, data-and-files]
---

<!--
**Say:** three parts: how numbers are kept and added in bits; the machine that does it; how large a table is, on disk and in memory.
**If late, skip in this order:** 37 (the FinFET clip), 59–60 (Timepix4), 73 (Quick Check), 68 (the size demo); saves 8 min.
**Before the lecture:** the 16 paper cards for slide 10 (8 bit cards and 4 answer cards, each 0 on one side and 1 on the other; 4 carry cards); Activity Monitor, and a terminal in the folder of `D0_KPi.csv`, for slides 72 and 74; the table ready to open in an editor and a spreadsheet.
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# What I cannot create, I do not **understand**.

Richard Feynman, on his blackboard at Caltech, 1988

<!--
**Say:** today an adder, the circuit that adds two numbers, is built from switches.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: K⁻π⁺ Candidates from **LHCb**

<DataCard id="lhcb-d0-401" deck="p2" />

<!--
**Say:** last week ended on the size of a text file. Today's file is a table of numbers; it is followed down to its bits, and the adder is built from the same bits.
**Say:** LHCb is a detector at CERN's Large Hadron Collider (LHC). Each row is one candidate: a kaon and a pion found together, 91 583 rows. Four numbers are kept for it: `M` the mass, `PT` the momentum across the beam, `TAU` the decay time, `IPCHI2` how far its path passes from the collision point, in uncertainties, squared.
**If asked:** the mass peaks at 1865 MeV/c², the D⁰; `-100.0` marks a decay time that could not be computed. The record counts 53 948 events: one collision can give more than one pair.
(~2.5 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# The Sizes of the Table as CSV, Compressed and **ROOT**

<div class="note-text">91 583 rows × 4 numbers = 366 332 values, the same in every file.</div>

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p02_table_sizes_0.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p02_table_sizes_1.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p02_table_sizes.svg">

<!--
**Say:** a bit is a 0 or a 1; a byte is eight bits. CSV is the text table, a row a line, commas between the fields: 3.9 million bytes, about 11 for each value.
**Ask:** a computer calculates with a number such as 1880.649 in 4 bytes. How large would a file of these 366 332 numbers be? A minute, on paper. (366 332 × 4, about 1.5 million bytes.)
**Do:** first click: the prediction, hatched: 16 bytes a row.
**Say:** ROOT is the binary file format of CERN's experiments; its file holds the same values, each kept in 4 bytes, and a description of the table. CERN keeps an exabyte of such data, a million disks of 1 TB, so the bytes of one value matter there.
**Ask:** is the ROOT file larger than your prediction, equal to it, or smaller? A show of hands for each; write the counts on the board, they are read again at the end.
**Do:** second click: all four bars.
**Say:** smaller, and no value was lost or rounded. CSV is 3.0 times ROOT. Compressed is the same text made smaller by the program gzip.
**Ask:** two things to explain: why does text take 11 bytes a value, and how can a file hold 4-byte numbers in less than 4 bytes each? Collect two guesses, answer none.
(~4 min)
-->

---
layout: section
hideInToc: true
---

# Numbers in **Bits**

A number is a pattern of bits; adding is done by switches.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Eight Switches Hold 256 **Patterns**

<BitBulbs static :start="49" readouts="binary,decimal" class="mt-md" />

<div class="note-text mt-md">32 + 16 + 1 = 49. Eight switches, one byte: 2⁸ = 256 patterns.</div>

<!--
**Say:** one switch, two states; eight switches, 2 × 2 × … × 2 = 256 patterns. 49 is the code of the character 1, the first byte of the first row. What a pattern means is set by a rule: the text table ASCII says 49 is "1".
(~1.5 min)
-->

---
hideInToc: true
---

# One Mass, as Text and as **Bits**

<div v-click class="card card-primary pad-compact table-compact mt-md">

## **As text: 8 bytes**

| 1 | 8 | 8 | 0 | . | 6 | 4 | 9 |
|--|--|--|--|--|--|--|--|
| `31` | `38` | `38` | `30` | `2E` | `36` | `34` | `39` |

</div>

<div v-click class="card card-primary pad-compact table-compact mt-md">

## **As a number: 4 bytes**

| `01000100` | `11101011` | `00010100` | `11000101` |
|--|--|--|--|
| `44` | `EB` | `14` | `C5` |

</div>

<div class="note-text mt-md">Hexadecimal writes a byte as two digits. <code>2E</code> = 2 × 16 + 14 = 46, the point.</div>

<!--
**Say:** as text each character has its byte. As a number the whole value is one pattern of 32 bits; the hexadecimal digits under the bits are only a short label for them.
**Ask:** which form does a calculation need? (The bits: a number is added as one pattern.)
**If asked:** hexadecimal counts 0–9, then A–F for 10–15.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Adding Two Bits: the Four **Cases**

<div class="note-text">1 + 1 = 10: write 0, carry 1, as 9 + 1 = 10 in decimal.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_bit_sums.svg">

<!--
**Say:** in decimal a column overflows at ten, in binary at two. The carry is the 1 that moves one column to the left.
(~1 min)
-->

---
hideInToc: true
---

# Binary Addition: **7 + 1**

<div class="card card-primary pad-compact table-compact mt-md">

| | 8 | 4 | 2 | 1 |
|--|--|--|--|--|
| carry | <span v-click="3">1</span> | <span v-click="2">1</span> | <span v-click="1">1</span> | |
| 7 | 0 | 1 | 1 | 1 |
| + 1 | 0 | 0 | 0 | 1 |
| sum | <span v-click="4">1</span> | <span v-click="3">0</span> | <span v-click="2">0</span> | <span v-click="1">0</span> |

</div>

<div v-click="4" class="note-text mt-md"><code>1000</code> = 8, after three carries.</div>

<!--
**Do:** one column per click, from the right; say the carry aloud: 1 + 1 = 0 carry 1; 1 + 0 + 1 = 0 carry 1; 1 + 0 + 1 = 0 carry 1; 0 + 0 + 1 = 1.
**Say:** the carry runs through three columns, as in 999 + 1.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Four People Add 7 + 1 with a Carry **Card**

<div class="card card-primary pad-compact table-compact mt-md">

| Ones in your column | Show | Pass left |
|--|--|--|
| 0 | 0 | – |
| 1 | 1 | – |
| 2 | 0 | a carry card |
| 3 | 1 | a carry card |

</div>

<div class="note-text mt-md">Count the ones, the carry card included.</div>

<!--
**Props:** 8 bit cards and 4 answer cards, each with 0 on one side and 1 on the other (the bit cards are turned for each sum; they start as A = 0 1 1 1, B = 0 0 0 1), 4 carry cards; about 2 min to set up.
**Do:** four volunteers in a row, one column each; each holds one bit card of A and one of B. The rightmost person goes first; each waits for a carry card from the right. Run 7 + 1 first, as a rehearsal, since its answer is known (the row shows `1000` = 8; three carry cards passed), then 7 + 7 (`1110` = 14; the second and third person hold three ones), then 15 + 1: the row shows `0000` and the leftmost person holds a carry card with nobody to give it to. Put that card on the desk; it comes back at 255 + 1 in the adder demo.
**Ask:** before 7 + 7 and before 15 + 1: what will the row show?
**Say:** each of you did the same small job and knew nothing about the others' numbers.
(~7 min)
-->

---
hideInToc: true
---

# Binary Addition: **6 + 3**

<QuickCheck>
<template #task>

Add `0110` and `0011`.

</template>
<template #answer>

`1001` = 9, with two carries.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# Logical Operations: AND, OR, **NOT**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_gates.svg">

<!--
**Say:** the volunteers followed a rule card; a chip follows the same rule with logic gates. A gate takes bits in and gives one bit out.
(~0.5 min)
-->

---
hideInToc: true
---

# The Truth Tables of AND, OR and **NOT**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| A | B | AND |
|--|--|--|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

| A | B | OR |
|--|--|--|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

| A | NOT |
|--|--|
| 0 | 1 |
| 1 | 0 |

</div>

</div>

<!--
**Say:** its whole behaviour fits in a table of every input: a truth table. AND gives 1 only when both are 1; OR when at least one is; NOT turns the bit over.
(~1 min)
-->

---
hideInToc: true
---

# Exactly One of Two Inputs: **XOR**

<div class="card card-primary pad-compact table-compact mt-md">

| A | B | XOR |
|--|--|--|
| 0 | 0 | <span v-click="1">0</span> |
| 0 | 1 | <span v-click="1">1</span> |
| 1 | 0 | <span v-click="1">1</span> |
| 1 | 1 | <span v-click="1">0</span> |

</div>

<!--
**Say:** XOR gives 1 when exactly one input is 1.
**Ask:** after the click: where was this column before? (The digit written down when two bits are added.)
**Say:** it can be built from the three gates. Column by column: A OR B is 0 1 1 1; A AND B is 0 0 0 1; NOT (A AND B) is 1 1 1 0; both of the first and the third give 0 1 1 0.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# XOR Wired from OR, AND and NOT, and Its Own **Symbol**

<div class="note-text">XOR = (A OR B) AND NOT (A AND B): one or the other, but not both.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_gate_xor.svg">

<!--
**Say:** it gets its own symbol because adders need it.
(~0.5 min)
-->

---
hideInToc: true
---

# The Half Adder: One Column of the **Addition**

<div class="card card-primary pad-compact table-compact mt-md">

| A | B | carry | sum |
|--|--|--|--|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

</div>

<div class="note-text mt-md">The sum column is XOR, the carry column is AND.</div>

<!--
**Say:** the four cases of adding two bits are two truth tables, one for the sum and one for the carry.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Half Adder: an XOR and an **AND**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_half_adder.svg">

<!--
**Say:** two gates add two bits. It is half an adder because it cannot take a carry from the right.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# A Full Adder, and Eight in a **Chain**

<div class="note-text">A full adder is two half adders and an OR. It takes A, B and the carry from the right.</div>

<GateAdder src="p02_adder" mode="full" class="fig-fill mt-sm" />

<!--
**Do:** full adder: click A, B and the carry in: sum 1, carry 1 (three ones, `11`), the last row of the table lit. Press "chain". "7 + 1": `00000111` + `00000001` = `00001000`, 8. Press "step" three times: the carry moves one column a press and the sum row reads `00000100`, `00000000`, `00001000`. "127 + 1": `01111111` + `00000001` = `10000000`, the readout says 128, after 7 carry moves. "255 + 1": `00000000`, the carry out of the last block in the warning colour. "run" plays the carry moves again.
**Ask:** before 1 + 1 + 1: sum and carry? Before "step" on 7 + 1: what will the row read after one move, with the carry still on its way? Before 127 + 1: how many carry moves (7)? Before 255 + 1: what will the readout show?
**Say:** the table is the rule card of the four volunteers: count the ones, show the last bit, pass the carry. The chain has eight columns and no ninth, so the last carry has no place, like the card on the desk.
(~4 min)
-->

---
hideInToc: true
---

# Integers of Fixed **Width**

<div class="card card-primary pad-compact table-compact mt-md">

| Bits | Patterns | Largest value |
|--|--|--|
| 8 | 256 | 255 |
| 16 | 65 536 | 65 535 |
| 32 | about 4.3 billion | 4 294 967 295 |
| 64 | about 1.8 × 10¹⁹ | 2⁶⁴ − 1 |

</div>

<div class="note-text mt-md">91 583 rows need 17 bits: 2¹⁷ = 131 072.</div>

<!--
**Say:** counting from 0, n bits hold 0 to 2ⁿ − 1. 2¹⁶ = 65 536 is too few for 91 583 rows, 2¹⁷ = 131 072 is enough; a program counts them in a 32-bit integer. 2⁶⁴ = 18 446 744 073 709 551 616. A binary file or an array (values side by side in memory) fixes the width of each number in advance; that is what makes every row the same size.
**If asked:** a clock that counts seconds since 1970 in 32 signed bits runs out on 19 January 2038.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The 256 Patterns of 8 Bits, Read Unsigned and **Signed**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_dial.svg">

<!--
**Say:** unsigned runs from 0 to 255, signed from −128 to 127. Half of the patterns are given to the negative numbers, the ones that start with 1: a pattern from `10000000` on stands for its value − 256.
**Say:** why 256: `11111111` + 1 is `00000000`, as the last press of the adder showed, so `11111111` has to be the number that gives 0 when 1 is added, −1 = 255 − 256. The same adder then works for both readings.
(~1 min)
-->

---
hideInToc: true
---

# Overflow: **127 + 1** in 8 Bits

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| `01111111` + 1 | `10000000` |
| unsigned | 128 |
| signed | 128 − 256 = −128 |

</div>

<div class="note-text mt-md">No error is raised.</div>

<div v-click class="note-text mt-md">Boeing 787, 2015: a generator counter overflows after 248 days. In hundredths of a second, 2³¹ is 248.6 days.</div>

<!--
**Say:** the adder has eight columns, and both readings are of the same eight bits. The program sets which one applies, unsigned or signed.
**Ask:** a 16-bit unsigned counter shows 65 535; add 1, what does it show? (0.) Before the click: a signed 32-bit counter adds 1 every hundredth of a second; after how long does it overflow: hours, days, months, years?
**Say:** the American aviation authority (FAA) ordered in 2015 that the electrical power of every 787 be switched off at least every 120 days, because a counter in its generator control units overflows after 248 days of continuous power. With all four units started together, all four would stop together, and with them the aircraft's alternating current. A signed 32-bit counter that adds 1 every hundredth of a second passes its largest value, 2³¹ − 1, after 21 474 836 s, 248.6 days.
**If asked:** the directive, 2015-09-07, gives the 248 days and "software counter"; the 32 bits and the hundredth of a second are worked back from the 248 days. A directive of 2018, 2018-20-15, replaced it with new software.
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 5
---

# Powers of Ten, Each a Tenth of the One **Before**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_2.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_3.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_4.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_5.svg">
<img v-if="$clicks === 4" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_6.svg">
<img v-if="$clicks === 5" class="fig fig-fill mt-sm" src="/figures/viz_p02_powers_7.svg">

<div v-click="5" class="note-text mt-sm">10⁻⁴: four divisions by ten from 1, so 0.0001 = 1 ÷ 10 000.</div>

<!--
**Say:** the numbers so far were whole; the decay time in the first row is 0.00041271152. Powers of ten write such a number.
**Do:** opens on 10³, 10² and 10¹; five clicks, one power each; say both arrows aloud: the value 1000 ÷ 10 = 100, the power 3 − 1 = 2.
**Ask:** after 10¹: what must 10⁰ be? 10 ÷ 10 = 1.
**Say:** one step to the right divides by ten and takes one off the power. The rule does not stop at 1: the minus counts the steps below it.
(~1.5 min)
-->

---
hideInToc: true
---

# Two Numbers of the Row as Digits × a Power of **Ten**

<FormulaSteps steps="
  1880.649 = 1.880649 \times 1000
  = 1.880649 \times 10^3
  0.00041271152 = 4.1271152 \times 0.0001
  = 4.1271152 \times 10^{−4}
" />

<!--
**Say:** the digits are kept between 1 and 10; the power says how many tenfold steps the point has moved.
(~1 min)
-->

---
hideInToc: true
---

# A Number with a Fraction: Sign, Digits, **Power**

<div class="card card-primary pad-compact table-compact mt-md">

| | Sign | Digits | Power |
|--|--|--|--|
| `M` | + | 1.880649 | 3 |
| `TAU` | + | 4.1271152 | −4 |

</div>

<!--
**Say:** seven or eight digits and a power are enough for a mass of 1880 and for a time of 0.0004.
(~0.5 min)
-->

---
hideInToc: true
---

# The Same Mass as Digits × a Power of **Two**

<FormulaSteps steps="
  2^{10} = 1024 \; \text{fits under} \; 1880.649
  2^{11} = 2048 \; \text{does not}
  \text{digits} = \frac{1880.649}{2^{10}} = \frac{1880.649}{1024} = 1.8365713
  1880.649 = 1.8365713 \times 2^{10}
" />

<!--
**Say:** a computer counts in twos, so the power is a power of two: the largest one below the number. The digits, 1.8365713, are then written in binary too.
(~1 min)
-->

---
hideInToc: true
---

# A float32 Keeps 24 Binary **Digits**

<div class="card card-primary pad-compact mt-md">

## **2²⁴ = 16 777 216: about 7 decimal digits**

</div>

<div class="note-text mt-md">A floating-point number (float) is a sign, digits and a power. A float32 keeps one in 32 bits.</div>

<!--
**Say:** a float is the triple of the slide before: sign +, digits 1.8365713, power 10. float32 is the name of the 32-bit form; with 24 binary digits every whole number up to 16 777 216 is kept exactly, so about 7 decimal digits.
**Say:** how a fraction is written in binary digits is still missing: what stands to the right of the point.
(~1 min)
-->

---
hideInToc: true
class: fill
clicks: 5
---

# Binary Places, Each Half of the One **Before**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_2.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_3.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_4.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_5.svg">
<img v-if="$clicks === 4" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_6.svg">
<img v-if="$clicks === 5" class="fig fig-fill mt-sm" src="/figures/viz_p02_places_7.svg">

<div v-click="5" class="note-text mt-sm">The mass's digits, 1.8365713, begin <code>1.1101</code> in binary; each further digit comes closer.</div>

<!--
**Do:** opens on 2⁰, 2⁻¹ and 2⁻²; two clicks for 2⁻³ and 2⁻⁴, a division by two each; then one number a click, its ones added up: `0.101` = 0.625, `0.11` = 0.75, `1.1101` = 1.8125.
**Ask:** before `0.11`: which places are added? (1/2 + 1/4 = 0.75.)
**Say:** right of the point each place is half the one before, as in decimal it is a tenth. 1.8125 is 0.024 short of the mass's digits after four places; 23 places leave less than one ten-millionth.
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 6
---

# The Binary Digits of **0.1**

<div class="note-text">Double it: the digit that arrives before the point is the next digit.</div>

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_2.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_3.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_4.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_5.svg">
<img v-if="$clicks === 4" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_6.svg">
<img v-if="$clicks === 5" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_7.svg">
<img v-if="$clicks === 6" class="fig fig-fill mt-sm" src="/figures/viz_p02_doubling_8.svg">

<div v-click="6" class="note-text mt-sm">Rounded to 24 binary digits, it is 0.100000001490116.</div>

<!--
**Do:** opens on 0.625 = `0.101`: when nothing is kept, the digits end. Then 0.1, a row a click: 0.2, 0.4 and 0.8 give 0; 1.6 gives 1 and keeps 0.6; 1.2 gives 1 and keeps 0.2. The last click draws the way back to the start of the second row.
**Ask:** after the fifth row: what comes next?
**If asked:** doubling moves every binary digit one place left, as × 10 does in decimal.
**Say:** 0.2 was there before, so the same four digits, 0011, come again and never stop; the zero of the first row stands alone. One third does it in decimal: 10 ÷ 3 = 3 and 1 is kept, always 1.
**Say:** a computer keeps 24 digits, counted from the first 1. The 25th is a 1, so the last one is rounded up and the stored number lies above 0.1.
**If asked:** cut off after 24 digits it would be 0.099999994.
(~3 min)
-->

---
hideInToc: true
class: demo
clicks: 25
---

# The First Mass, 1880.649, Written into a **float32**

<MassIntoBits src="p02_moment" :start="2" class="fig-fill mt-sm" />

<!--
**Do:** opens with the first two digits set: 1880 − 1024 = 856, 1; 856 − 512 = 344, 1. Then one click a digit; before each, the room calls 1 or 0, the largest place first: 344 − 256 = 88, 1; 88 < 128, 0; 88 − 64 = 24, 1; 24 < 32, 0; 24 − 16 = 8, 1; 8 − 8 = 0, 1; nothing left: 4, 2, 1 take 0. After the point, double and read the digit before the point: 0.649 → 1.298, 1; 0.596, 0; 1.192, 1; 0.384, 0; 0.768, 0; 1.536, 1; 1.072, 1; 0.144, 0; 0.288, 0; 0.576, 0; 1.152, 1; 0.304, 0; 0.608, 0. The 24 squares are full. One more doubling, 1.216: the 25th digit is 1 with 0.216 left, more than half a place, so the last digit goes up, `…100` to `…101`. Then the point moves 10 places left, × 2¹⁰: sign 0, power 10 + 127 = 137 = `10001001` (the power is stored plus 127, so the pattern is never negative); the leading 1 is always 1 and is not stored. Then the bytes: `44 EB 14 C5`. Last click: back.
**Ask:** before each digit: 1 or 0? Before the 25th: up or down? Before the last click: above or below 1880.649?
**Say:** at the end: with 13 places after the point, the 24 digits read as one whole number count steps of 1 ÷ 8192: 15 406 277 ÷ 8192 = 1880.6490478515625, 0.0000479 above the mass in the file. These four bytes are the mass as a number: 4 bytes, where the text took 8.
**If asked:** the floats beside it are 1880.64892578125 and 1880.649169921875. Above 2048 one more digit stands before the point and one fewer after it: the step doubles to 0.000244. For 0.1 the step is 1 ÷ 2²⁷: 0.1 × 2²⁷ = 13 421 772.8, rounded to 13 421 773.
(~5 min)
-->

---
hideInToc: true
class: demo
---

# The 32 Bits of a float32 and the Value They **Store**

<div class="note-text">The sign takes 1 bit, the power 8 and the digits 23. The leading 1 is not stored.</div>

<FloatBits src="p02_floats" :value="1880.649" class="fig-fill mt-sm" />

<!--
**Do:** opens on 1880.649, the bits of the slide before: step 0.00012.
**Do:** press 0.1: stored 0.100000001490116.
**Do:** press −100.0: the sign square turns on; stored exactly.
**Do:** press 16 777 217: stored 16 777 216.
**Ask:** before each press: 0.1: is the step there larger or smaller than at 1880 (smaller, 0.0000000075)? −100.0: exact (yes, −1.5625 × 2⁶)? 16 777 217, what is stored (16 777 216, the step is 2)?
**Say:** the step grows with the number; its share of the number stays near one part in ten million. 0.1 lies between two patterns, and the float keeps the nearer one.
**If asked:** the line under the bits shows "asked" between two floats, the nearer one stored; the step near 0.1 is 0.0000000075. 16 777 217 is exactly halfway between two floats; the rule then takes the pattern whose last bit is 0. The field takes the room's own numbers.
**Say:** the leading 1 is always 1, so 23 bits hold 24 digits.
**If asked:** the eight power squares read 137 = 10 + 127; the power is stored plus 127, so that the stored pattern is never negative. "down" and "up" step to the neighbouring floats.
(~2.5 min)
-->

---
hideInToc: true
---

# 0.1 + 0.2 in 64-Bit **Floats**

<div class="note-text">Python's float has 64 bits and keeps about 16 decimal digits.</div>

<QuickCheck>
<template #task>

0.1 + 0.2 in 64-bit floats: is it exactly 0.3?

</template>
<template #answer>

No: 0.30000000000000004.

</template>
</QuickCheck>

<!--
**Say:** Python is a programming language. Its 64-bit float keeps 53 binary digits; Python prints this sum as 0.30000000000000004. After the answer: two measured numbers are compared within a tolerance, never for equality.
**If asked:** 0.1 and 0.2 are both stored a little too large. The sum of the two stored numbers lies exactly halfway between two floats 5.6 × 10⁻¹⁷ apart; the tie rule takes the upper one. 0.3 typed by hand is stored as the lower one.
(~1 min)
-->

---
hideInToc: true
---

# The First Row as Text and as Four **float32**

<div class="card card-primary pad-compact mt-md">

## **Text format: 43 bytes**

```text
1880.649,3000.9534,0.00041271152,1299.1675↵
```

</div>

<div class="card card-primary pad-compact mt-md">

## **Binary format, four float32: 16 bytes**

```text
44 EB 14 C5 45 3B 8F 41
39 D8 61 34 44 A2 65 5C
```

</div>

<div class="note-text mt-md">Neither form says what the four numbers mean.</div>

<!--
**Say:** the rows of the file are 32 to 48 bytes as text; as four float32 every row is 16 bytes. Text can be read in any editor and every digit costs a byte. Binary is fixed in size and needs the rule: which kind of number, in which order. Here nothing is lost going from one to the other: all 366 332 values print back the same.
**Ask:** which part of the opening question is answered now? (Why text is larger. Why ROOT is smaller than 16 bytes a row is still open.)
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The **Machine**

Switches, a processor that steps through instructions, and memory from the chip to tape.

<!--
**Say:** the adder and the 32 bits were drawings so far. This part is the machine that holds the bits and does the adding, and what a table costs in its memory.
(~0.5 min)
-->

---
hideInToc: true
---

# The Main Parts of a **Computer**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | What it does | In this laptop |
|--|--|--|
| CPU (processor) | runs the instructions | 12 cores |
| GPU | many small sums at once | 19 cores |
| Memory (RAM) | holds the work in progress | 16 GB |
| Storage (SSD) | keeps the files | 1 TB |

</div>

<div class="note-text mt-md">1 MB is a million bytes, 1 GB is 1000 MB and 1 TB is 1000 GB.</div>

<!--
**Ask:** the smallest and the largest memory in the room, on the board.
**Say:** a core is one processor on the chip. The GPU's sums were first for images; the same kind of chip now trains language models. Memory holds what is being worked on and loses it without power; storage keeps files. This laptop is an Apple M2 Pro; it reaches other computers over Wi-Fi.
(~2 min)
-->

---
hideInToc: true
---

<VideoPlayer src="Laptop_CPU_Teardown.mp4" credit="Branch Education, ‘The Engineering that Runs the Digital World: How do CPUs Work?’ (15 November 2025), excerpt" autoplay />

<!--
**Say:** before the clip: a laptop opened down to its processor. It shows performance and efficiency cores, graphics cores and cache (a small, fast memory on the chip), and at the end six transistors wired into one AND gate.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# A Transistor Is a **Switch**

<div class="note-text">The gate is the transistor's control input, not a logic gate.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_transistor_switch.svg">

<!--
**Say:** a switch with no moving parts, worked by a voltage: 1 V on the gate lets current flow from source to drain, its two ends, a 1; 0 V stops it, a 0. Because a voltage works it, one switch can work another.
**If asked:** how a voltage closes it: the gate is insulated from the silicon, and its electric field draws electrons into a thin layer under it that joins source and drain. At 0 V a little current still leaks. Chips also use the opposite kind, closed at 0 V.
(~1.5 min)
-->

---
hideInToc: true
---

<VideoPlayer src="Transistor_FinFET_Switch.mp4" credit="Branch Education, ‘How do Transistors Build into a CPU? How do Transistors Work?’ (21 June 2025), excerpt" autoplay />

<!--
**Skip if late.**
**Say:** before the clip: one transistor of today, a FinFET, where the gate wraps a thin fin of silicon.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Two Switches in a Row, and Side by **Side**

<div class="note-text">Press a switch to close it. The lamp lights when current can pass.</div>

<SwitchGates src="p02_switches" mode="switches" class="fig-fill mt-sm" />

<!--
**Do:** opens in a row, both switches open, lamp dark. Close A: still dark. Close B too: lit, AND. Press "side by side", open both, close A alone: lit, OR.
**Ask:** before closing B in a row: does the lamp light? Side by side with only A closed? After each: which gate is this?
**Say:** the gates of the adder are made of these. In a chip an AND gate takes 6 transistors (Branch Education, ‘How do CPUs Work?’, 15 November 2025).
**If asked:** why 6 and not 2: a chip joins the output to 1 V or to 0 V, never leaves it loose, which takes twice the switches: four for "not AND", two more to turn it over.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Adder of Eight Columns, Counted in **Transistors**

<div class="note-text">NOT takes 2 transistors, AND 6, OR 6 (Wikipedia, “Transistor count”, read 22 December 2026).</div>

<SwitchGates src="p02_switches" mode="count" :start="2" sync-id="count" class="fig-fill mt-sm" />

<!--
**Do:** opens with XOR 6 + 6 + 2 + 6 = 20 and the half adder 20 + 6 = 26 built. Press "build" twice: full adder 2 × 26 + 6 = 58; eight columns 8 × 58 = 464. Then "4004": 2300 / 464, about 5 adders. Then "M2 Pro": 40 billion / 464, about 86 million.
**Ask:** before "M2 Pro": how many of these adders would this laptop's 40 billion transistors make?
**Say:** the adder is taken apart as it was built: XOR = (A OR B) AND NOT (A AND B), four gates. The Intel 4004 of 1971, the first processor on one chip that was sold, had about as many transistors as five such adders (4.96).
**Say:** an adder only adds what it is given. Something has to bring it the numbers, one pair after another: the cycle of the processor.
**If asked:** designers draw a full adder directly, with 24 transistors: 192 for eight columns.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The CPU Cycle: Fetch, Decode, **Execute**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_cycle.svg">

<!--
**Say:** fetch reads the next instruction from memory; decode finds which operation, on which cell (a numbered place in memory); execute runs it through the gates.
(~1 min)
-->

---
hideInToc: true
---

# One Instruction as a **Byte**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| As text | `ADD cell 3` |
| As a byte | `0001 0011` |
| `0001` | add |
| `0011` | cell 3 |

</div>

<!--
**Say:** an instruction is itself a number in memory: half of this byte names the operation, half the cell. The adder is what "execute" uses.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# A Toy CPU Adds the Lengths of Eight **Rows**

<div class="note-text">Cells 0–7 hold the lengths of rows 1–8 in bytes. A register is a cell inside the processor.</div>

<FetchExecute src="p02_row" :register-bits="16" class="fig-fill mt-sm" />

<!--
**Do:** "step" three times: fetch, decode, execute; the register shows 43.
**Do:** "step" on, three presses an instruction, to 254.
**Do:** "8 bits", then three steps: 41, the lost carry in the warning colour.
**Do:** "16 bits": 297; "run": 340 after 24 ticks.
**Do:** the 3-billion clock button: 8 ns.
**Ask:** before the first execute: what will the register show (43)? At 254: what would an 8-bit register show next (297 − 256 = 41)? Before the 3-billion button: how long (24 ticks, 8 ns)?
**Say:** the program counter is a register holding the address of the next instruction. 340 bytes is the size of rows 1 to 8 of the file. A processor repeats this cycle, at about three billion ticks a second.
**If asked:** at fetch the program counter shows 8, and cell 8 holds the byte `0001 0000`, decoded as "add the number in cell 0". The other clock buttons: 1 tick a second, 24 s; 1000, 24 ms; 1 million, 24 µs.
(~4 min)
-->

---
hideInToc: true
---

# The Clock and the **Cores**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Clock | about 3 billion ticks a second, 3 GHz |
| One tick | 0.33 ns |
| Cores | 12 processors on one chip |

</div>

<!--
**Say:** the clock sets the pace: one step of the cycle per tick; in one tick light travels 10 cm. Each core has its own registers and runs its own program. A program written as one list of steps uses one core; the other eleven run other programs.
**If asked:** Apple publishes no clock rate for the M2 Pro; about 3.5 GHz is quoted elsewhere. 3 GHz is a round number for the arithmetic.
**If asked:** one step a tick is the toy CPU. A real core overlaps the steps and can finish several instructions in a tick, but waits about 300 ticks for a number that has to come from RAM (100 ns).
(~2 min)
-->

---
hideInToc: true
---

# The Toy CPU on 91 583 **Masses**

<QuickCheck>
<template #task>

One instruction a mass, 3 ticks each, 3 GHz: ticks and time?

</template>
<template #answer>

91 583 × 3 = 274 749 ticks: 0.09 ms.

</template>
</QuickCheck>

<!--
**Say:** this holds if every mass is at hand when the processor asks for it. The masses are in memory, and how one of them is found there comes first.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Memory Is a Row of Numbered **Cells**

<div class="note-text">An address is the number of a memory cell. Here one cell holds one mass, 4 bytes.</div>

<SeekRow src="p02_seek" class="fig-fill mt-sm" />

<!--
**Do:** opens on mass 1: 16 bytes of header (the narrow first block) before its row, 1 line end counted; its cell starts at byte 0. Press 8: 313 bytes, 8 line ends; cell 7 × 4 = 28. Press 1000: 42 858 bytes, 1000 line ends; cell 999 × 4 = 3996. Press 91 583: 3 926 099 bytes, all of the file but its last row; cell 91 582 × 4 = 366 328.
**Ask:** before 1000: about how many bytes come before row 1000 (1000 × 43 = 43 000), and where does its cell start? Before 91 583: the same two.
**Say:** a text row is found by counting line ends; the rows are 32 to 48 bytes long. Mass n starts at byte (n − 1) × 4. Equal sizes make any cell one multiplication away; a row of text has to be searched for. The toy CPU had 17 cells; this laptop's memory has 16 billion, one byte each.
**Say:** these cells are 4 bytes each, packed side by side. Python's own container for numbers, the list, is stored in another way, so its memory is worked out next by hand and measured.
(~3 min)
-->

---
hideInToc: true
---

# The Memory of 91 583 Masses in a Python List, by Hand and by the **Machine**

<div class="note-text">Python keeps each number as a 64-bit float of 8 bytes. A list is its ordinary container.</div>

<div v-click>

<MachineCheck
  asked="How much memory do 91 583 masses take in Python? (the file given)"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="91 583 × 8 bytes = 732 664 bytes, 0.73 MB"
  machine="3.0 MB as a list (2 998 976 bytes, 32.7 bytes a mass); 0.73 MB as an array; the same in all three"
/>

</div>

<!--
**Ask:** before the click: 8 bytes a number; how many MB? (0.73.)
**Do:** read the machine's row aloud before the hand's.
**Say:** this is a machine check: the same task, typed as a student would, with the file, given to Claude, told to answer as a chat assistant that runs Python, in three new sessions; its answers are checked against ours.
**Say:** all three ran code on the file and gave 3.0 MB for a list, four times the hand's number, and 0.73 MB for an array.
**Ask:** the list takes 33 bytes a mass, and the number itself is 8: what else must a list keep for each item?
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Memory Cells of a List and of an **Array**

<ListArrayMemory src="p02_listarray" class="fig-fill mt-md" />

<!--
**Do:** opens on 4 masses as a list: 4 addresses, each pointing to a 24-byte float object. Press "array": one block of four 8-byte values. Slide to 91 583: 2 998 976 bytes as a list, 732 744 as an array.
**Ask:** before "array": which of these bytes can go if every item is known to be the same kind of number? (The addresses and the labels.)
**Say:** a Python list can hold anything, so it holds addresses, the numbers of memory cells, and every number is an object with a label: 800 984 + 2 197 992 = 2 998 976 bytes. An array fixes the kind of number, as a binary file does. Following 91 583 addresses is also 91 583 jumps through memory.
**If asked:** a copy made with `list()` keeps almost no spare room: 732 728 bytes for the list itself.
(~3 min)
-->

---
hideInToc: true
---

# The Memory of the List, Added Up from Its **Parts**

<MachineCheck part="check"
  verify="2 998 976 bytes, added up again from their parts"
  validate="list or array: 32.7 bytes a mass, or 8">

<FormulaSteps steps="
  \text{addresses} = 91\,583 \times 8 = 732\,664 \; \text{bytes}
  \text{numbers} = 91\,583 \times 24 = 2\,197\,992 \; \text{bytes}
  \text{both} = 732\,664 + 2\,197\,992 = 2\,930\,656 \; \text{bytes}
  \text{with header and spare room} = 2\,930\,656 + 68\,320 = 2\,998\,976 \; \text{bytes}
  \text{a mass} = \frac{2\,998\,976}{91\,583} = 32.7 \; \text{bytes}
" />

</MachineCheck>

<!--
**Do:** after the first step: the hand's number, 732 664, is the addresses alone; the numbers themselves come on top.
**Say:** the machine was right: the hand counted 8 bytes a mass, which is an array. In a list each mass costs 8 bytes of address and 24 of object, 32 bytes; the rest is spare room. The hand's 732 664 passes verification (the steps were done as written: the product is right); it fails validation (it answers for an array, and the question was a list).
**If asked:** 24 bytes a number and 68 320 of header and spare room are measured on 64-bit CPython 3.14. The spare room is what the list measures, 800 984 bytes, minus its addresses; 56 bytes of it are the list's own header. A list built one item at a time keeps places for the next items.
(~2.5 min)
-->

---
hideInToc: true
---

# The Masses as an Array of **float32**

<QuickCheck>
<template #task>

91 583 masses as 4-byte floats: how many bytes?

</template>
<template #answer>

91 583 × 4 = 366 332 bytes: an eighth of the list.

</template>
</QuickCheck>

<!--
**Say:** 366 332 is also the number of values in the whole table: one column at 4 bytes a number, or four columns counted once.
**If asked:** measured as `array('f')`: 366 412 bytes, 0.37 MB.
(~1 min)
-->

---
hideInToc: true
---

# Transistors per Chip Package, 1971–**2024**

<div class="grid-main gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| Chip | Year | Transistors |
|--|--|--|
| Intel 4004 | 1971 | 2 300 |
| Intel Pentium | 1993 | 3.1 million |
| Nvidia H100 | 2022 | 80 billion |
| Apple M2 Pro | 2023 | 40 billion |
| Nvidia B200 (two dies) | 2024 | 208 billion |

</div>

<div class="note-text">A package is the part soldered to the board.</div>

</div>

<!--
**Say:** back to the chip itself, and how it came to hold 40 billion transistors: the adder of eight columns took 464; these are whole chips. A package holds one piece of silicon (a die) or more; the B200 holds two, about 104 billion each. The H100 and the B200 are GPUs for training language models. Four more chips lie between these: the 8086, 80386, Pentium 4 and Core 2 Duo; all nine are in For the Curious.
**Ask:** how would you draw nine such numbers? (On a logarithmic axis.)
**If asked:** sources: the 4004, Computer History Museum; the Pentium, Wikipedia, “Transistor count”; the H100, the B200 and the M2 Pro, their makers' pages.
**If asked:** the counts are of the processor's dies; memory chips in the same package are not counted.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The Nine Counts on a Linear **Axis**

<div class="note-text">Six of the nine points cannot be told from zero.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_transistors_linear.svg">

<!--
**Say:** the axis runs from 0 to 220 billion; 291 million is 0.13% of it. The first 35 years are flat.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# A Logarithmic Axis: Each Mark Ten Times the One **Below**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_log_axis.svg">

<!--
**Say:** on a linear axis each mark adds the same amount; on this one each mark multiplies by the same amount. Zero is not on it.
(~1 min)
-->

---
hideInToc: true
---

# Three Counts Read off the Logarithmic **Axis**

<div class="card card-primary pad-compact table-compact mt-md">

| Count | Between |
|--|--|
| <span v-click="1">2300</span> | <span v-click="1">10³ and 10⁴</span> |
| <span v-click="2">208 billion</span> | <span v-click="2">10¹¹ and 10¹²</span> |
| <span v-click="3">3.1 million</span> | <span v-click="3">10⁶ and 10⁷, halfway</span> |

</div>

<div v-click="3" class="note-text mt-md">Half a step: × 3.16, since 3.16 × 3.16 ≈ 10.</div>

<!--
**Say:** each mark is × 10. The middle of a step is not 5. Two equal distances are two equal factors, and the factor that gives 10 when used twice is 3.16 (3.16 × 3.16 = 9.99). On a linear scale from 1 million to 10 million, 3.1 million would stand 23% of the way up.
**If asked:** 2300 stands 36% of the way up from 10³ to 10⁴, on a linear scale 14%. The small marks are 2 to 9 times the mark below.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Transistors per Package on a Linear and a Logarithmic **Axis**

<div class="note-text">The same nine counts on both axes.</div>

<LogAxes src="p02_transistors" x="year" y="transistors" labels="names" x-label="year" y-label="transistors per package" log-axes="y" :doubling="2" ruler class="fig-fill mt-sm" />

<!--
**Do:** opens linear, the picture of the nine counts. Switch the vertical axis to logarithmic: the points glide onto a straight line. Click the 8086 and the Pentium 4: × 1448, 3.2 tenfold steps, 10.5 doublings. Click the 80386 and the Core 2 Duo: × 1058, 3.0 steps, 10.0 doublings, a bracket of nearly the same length; the first one stays in grey beside it. Click the 4004 and the B200: × 90 million, 8.0 steps, 26.4 doublings. Switch on "doubling every 2 years": the dashed line runs close to eight of the nine points; the M2 Pro, a laptop chip, lies 3.9 times below it.
**If asked:** the line starts at the 4004 and is not fitted; seven counts are within a factor 1.6 of it.
**Ask:** before the switch to logarithmic: what shape? Before the 4004 and the B200: how many tenfold steps (8)? Before the doubling line: through the points?
**Say:** the two short brackets are 22 and 21 years wide and about as high: the same factor in the same time. That is what a straight line on this axis means.
(~3 min)
-->

---
hideInToc: true
---

# Doublings from the 4004 to the **B200**

<FormulaSteps steps="
  \text{factor} = 208\,000\,000\,000 \div 2300
  \approx 90\,000\,000 = 90 \times 10^6
  10^3 \approx 1024 = 2^{10} \text{, so} \; 10^6 \approx 2^{20}
  2^6 = 64 \; \text{and} \; 2^7 = 128 \text{: 90 lies between}
  \text{doublings} = 20 + 6 \; \text{to} \; 20 + 7 = 26 \; \text{to} \; 27
  \text{years per doubling} = 53 \div 27 \; \text{to} \; 53 \div 26 = 1.96 \; \text{to} \; 2.04
" />

<!--
**Say:** the ruler read 26.4 doublings; the same number without it, from two powers of two.
**Say:** ten doublings are about three tenfold steps, so a million is about twenty doublings; what is left, 90, is six to seven more. One doubling every two years for 53 years: Moore's observation.
(~1.5 min)
-->

---
hideInToc: true
---

# Years per Doubling with the Line Ended at Another **Chip**

<div class="card card-primary pad-compact table-compact mt-md">

| Line ends at | Doublings | Years | Years per doubling |
|--|--|--|--|
| Apple M2 Pro, 2023 | 24 to 25 | 52 | 2.1 to 2.2 |
| Nvidia H100, 2022 | 25 to 26 | 51 | 2.0 |
| One die of the B200, 2024 | 25 to 26 | 53 | 2.0 to 2.1 |

</div>

<!--
**Say:** the factors from the 4004 are 17, 35 and 45 million. The rows go the same way: 17 lies between 2⁴ and 2⁵, 35 and 45 between 2⁵ and 2⁶. The B200 is two dies in one package. Ending the line at another of the last three chips changes the answer little: 2.0 to 2.2 years.
**If asked:** with a calculator the doublings are 26.4, and 24.1, 25.1 and 25.4 for the three rows. 2²⁶ = 67 108 864, 2²⁷ = 134 217 728.
**If asked:** a straight line fitted to log₂ of all nine counts, each weighted the same, gives 2.07 ± 0.04 years per doubling; the counts scatter around it by a factor of about 1.5.
(~1 min)
-->

---
hideInToc: true
---

# Tenfold Steps from the 4004 to the **Pentium**

<QuickCheck>
<template #task>

2300 transistors in 1971, 3.1 million in 1993: how many tenfold steps?

</template>
<template #answer>

3.1 million ÷ 2300 = 1348: three steps and a little.

</template>
</QuickCheck>

<!--
**Say:** three tenfold steps in 22 years, mostly by printing the same switch smaller. How that is done is in the clip.
(~1 min)
-->

---
hideInToc: true
---

<VideoPlayer src="EUV_Machine_3D.mp4" credit="Branch Education, ‘The $200M Machine that Prints Microchips: The EUV Photolithography System’ (30 August 2025), excerpt" autoplay />

<!--
**Say:** before the clip: a chip is printed layer by layer with light through a mask; this machine prints the smallest patterns.
**If asked:** about 10 nm, 45 silicon atoms.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# A Chip Designed at CERN: **Timepix4**

<img class="fig fig-fill mt-sm" src="/figures/photo_p02_timepix4.jpg">

<div class="note-text mt-sm">Photo: L. Scharenberg et al., arXiv:2412.16950, CC BY 4.0.</div>

<!--
**Skip if late.**
**Say:** chips printed in this way are not only processors: this one was built for particle detectors by the Medipix4 collaboration at CERN.
**If asked:** the chip's page: medipix.web.cern.ch. The photo shows a Timepix4 on its carrier board.
(~1 min)
-->

---
hideInToc: true
---

# The Pixels of **Timepix4**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Pixels | 229 376 = 448 × 512 |
| Pixel to pixel | 55 µm |
| Area | about 7 cm² |
| Made in | 65 nm CMOS |

</div>

<div class="note-text mt-md">Each pixel counts and times a particle's hits.</div>

<!--
**Skip if late.**
**Say:** 65 nm CMOS is the process that makes the chip, named by a feature size. The same family of chips is used for X-ray imaging in medicine.
(~0.5 min)
-->

---
hideInToc: true
---

# Memory and Storage, from Registers to **Tape**

<div class="card card-primary pad-compact table-compact mt-md">

| Without power | Levels, smallest first |
|--|--|
| lost | registers, cache, RAM (16 GB) |
| kept | SSD (1 TB), hard disk, tape (18–50 TB) |

</div>

<!--
**Say:** back to memory, and how long the processor waits for it: near the processor a little fast memory, far from it a lot of slow storage. Registers sit inside the CPU and hold a few hundred bytes; cache is on the chip, megabytes; RAM beside the chip; the SSD on the board; a hard disk, about 10 TB; a tape is a cartridge on a shelf.
**If asked:** the two tape sizes are the native capacities of the cartridges CERN's archive uses most: IBM's LTO-9 page and the TS1170 drive's paper.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Time of One Access, Level by **Level**

<div class="note-text">Latency is the time of one access.</div>

<MemoryScale src="p02_memory" view="time" class="fig-fill mt-sm" />

<!--
**Do:** opens on "time" with four levels: registers 0.3 ns, cache 3 ns, RAM 100 ns, SSD 100 µs. "In human time": a register read is 1 second, cache 10 seconds, RAM 5.6 minutes, SSD 3.9 days. "+ hard disk, another computer": hard disk 1.1 years; the grey bar below, another computer (Vilnius–CERN and back), about 4.4 years. "+ tape": about 13 000 years (in "time": about 2 minutes to the first byte). "Size": 500 B to 1 EB, the slow levels are the large ones.
**Ask:** before "in human time": RAM, how long? Before the hard disk and the other computer, and before the tape: how long?
**Say:** back to the 91 583 masses: the additions took 0.09 ms. If each mass of the list had to be fetched from RAM on its own, 91 583 × 100 ns = 9 ms, a hundred times longer, and the processor would mostly wait. An array brings neighbouring masses into the cache together.
**Say:** a register read takes about one tick of the clock. In the time and size views each long mark is ten times the one before. No linear axis shows 0.3 ns and two minutes together. Another computer is a link, not a level.
**If asked:** the 42 ms: `ping cern.ch` from Vilnius, 22 December 2026, four answers 41.9–42.1 ms; the demo prints beside it the least it can be: 1645 km there and as much back, 3290 km ÷ 200 000 km/s in glass = 16 ms, "in human time" 1.7 years. "In human time" the marks are 1 s, 1 min, 1 hour, 1 day, 1 year, 100 years, 10 000 years, not ten times apart.
**If asked:** the times are orders of magnitude, not measured on this laptop; RAM, SSD and disk follow the list “Latency Numbers Every Programmer Should Know”.
(~3 min)
-->

---
hideInToc: true
class: cern
---

# The CERN Tape **Archive**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| LHC data stored, December 2025 | 1 exabyte = 10¹⁸ bytes |
| Tapes | <span v-click>about 60 000</span> |
| The ROOT file of this lecture, 1.29 MB | fits 7.8 × 10¹¹ times |

</div>

<div class="note-text mt-md">home.cern, “CERN hits one exabyte of stored experimental data from the LHC”, 17 December 2025 · cta.web.cern.ch</div>

<!--
**Ask:** before the click: with 18 TB on a tape, how many tapes? (10¹⁸ ÷ 1.8 × 10¹³ = 56 000.)
**Say:** most of it is on tape; if all of it were, 10¹⁸ ÷ 60 000 = 17 TB a tape on average. A robot fetches the cartridge and a drive winds to the file: a few minutes before the first byte. Data read rarely is kept where a byte costs least. At an exabyte, a format three times smaller needs a third of the tapes.
**If asked:** the archive as a whole holds over 1.4 EB, the LHC's exabyte and the data of other experiments.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# Sizes and the Operating **System**

Predicting the size of a file, then what the operating system does with files and programs.

<!--
**Say:** the bytes of one number and the cells that hold it are known, so the size of a whole file can be worked out before it is opened.
(~0.5 min)
-->

---
hideInToc: true
---

# Prefixes from Kilobytes to **Exabytes**

<div class="card card-primary pad-compact table-compact mt-md">

| Prefix | Bytes | In this lecture |
|--|--|--|
| kB | 10³ | the first row: 43 bytes, 0.043 kB |
| MB | 10⁶ | the ROOT file: 1.3 MB |
| GB | 10⁹ | this laptop's memory: 16 GB |
| TB | 10¹² | its storage: 1 TB; a tape: 18 TB |
| EB | 10¹⁸ | CERN's stored LHC data |

</div>

<!--
**Say:** each prefix is three tenfold steps; PB = 10¹⁵ lies between TB and EB.
**If asked:** 1 MiB is 2²⁰ = 1 048 576 bytes; file managers differ in which they print.
(~1.5 min)
-->

---
hideInToc: true
---

# Predicted Size: Rows × Bytes per **Row**

<div class="note-text">The order of magnitude of a number is its power of ten.</div>

<FormulaSteps steps="
  10^4 \times 10^1 = 10^5
  9 \times 10^4 \times 4 \times 10^1 = 36 \times 10^4 \times 10^1 = 36 \times 10^5
  \text{predicted size} = \text{rows} \times \text{bytes per row}
  = 91\,583 \times 43
  = 3\,938\,069 \; \text{bytes}
  = 3.9 \; \text{MB}
" />

<!--
**Say:** the size of this file is known since the start; it is worked out here as for a file that has not been written yet, and then checked.
**Do:** the first two steps in the head with the room: 9 × 10⁴ rows, 4 × 10¹ bytes a row; multiply the 9 and the 4, add the tenfold steps: 36 × 10⁵ bytes is about 4 MB. Then the exact steps.
(~1.5 min)
-->

---
hideInToc: true
---

# The Predictions Against the Measured **Size**

<div class="card card-primary pad-compact table-compact mt-md">

| Bytes per row | Predicted |
|--|--|
| 43, the first row | <span v-click>3 938 069</span> |
| 42.5, rows 1–8 | <span v-click>3 892 278</span> |
| 32, the shortest | <span v-click>2 930 656</span> |
| 48, the longest | <span v-click>4 395 984</span> |
| **Measured** | <span v-click>**3 926 142**</span> |

</div>

<!--
**Ask:** before the first click: no row is shorter than 32 bytes or longer than 48; between which two sizes must the file lie? Before the second click: will the mean of eight rows predict better than one row? (Here it does not: one row happens to lie nearer to the mean of all.)
**Say:** the first row predicts 0.3% too much, the first eight, 340 ÷ 8 = 42.5 bytes a row, 0.9% too little. The shortest and the longest row put the file between 2.9 and 4.4 MB.
**Say:** the mean row is 42.87 bytes and the header adds 16. When a measured size is far from the prediction, something about the file is not understood.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Size of the Table for Any Number of **Rows**

<div class="note-text">The prediction is rows × bytes per row; the measurement is the file on disk.</div>

<RowsTimesBytes src="p02_sizes" class="fig-fill mt-sm" />

<!--
**Skip if late.**
**Do:** the measured size is drawn at 91 583 rows. Opens on "CSV text": 91 583 × 43, predicted 3 938 069, measured 3 926 142. "four float32": 91 583 × 16 = 1 465 328; the measured ROOT file, 1 289 541, is smaller. "CSV compressed": no prediction, measured 1 742 225. "CSV text" again and the rows to 1 billion: 43 GB, past the memory line; "four float32": 16 GB, the whole memory of this laptop.
**Ask:** before "CSV compressed": why can no prediction be made? Before 1 billion rows: does the table still fit into this laptop's 16 GB as text, and as float32? (As text it stops fitting at about 370 million rows.)
**Say:** ROOT compresses each column on its own: 1 273 130 bytes of numbers and 16 411 that describe the table. A compressed size is not found by multiplying; it is measured.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# What the Operating System **Does**

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_os.svg">

<!--
**Say:** the size on disk is settled; who keeps the file there, and who gives a program its memory, is the operating system. Programs (an editor, a browser, Python) sit on the operating system (macOS, Windows, Linux), which sits on the hardware. A program's additions run on the processor directly; for a file, more memory or the screen it has to ask the operating system. The computers of CERN's data centre run Linux.
(~2 min)
-->

---
hideInToc: true
---

# A File Is Bytes Under a **Path**

<div class="card card-primary pad-compact table-compact mt-md">

| | Path |
|--|--|
| macOS | `/Users/you/inside-a-computer/D0_KPi.csv` |
| Windows | `C:\Users\you\inside-a-computer\D0_KPi.csv` |

</div>

<!--
**Say:** first what the operating system does with files: it finds each one by its path. A path is the way from the top folder down to the file, one folder at a time.
(~1 min)
-->

---
hideInToc: true
---

# What the Operating System Keeps Beside the **Bytes**

<div class="card card-primary pad-compact table-compact mt-md">

| Kept beside the bytes | |
|--|--|
| Name | `D0_KPi.csv` |
| Size | 3 926 142 bytes |
| Changed | the day it was saved |
| Owner | the user who saved it |

</div>

<!--
**Say:** the bytes are the file's content; the name, the place and the dates are kept by the operating system, outside it.
(~1 min)
-->

---
hideInToc: true
class: live
---

# A Running Program Is a **Process**

<div class="card card-primary pad-compact table-compact mt-md">

| Column | What it shows |
|--|--|
| Name | the program that runs |
| PID | the process id: its number |
| % CPU | its share of the cores now |
| Memory | the bytes it holds in RAM |

</div>

<div class="note-text mt-md">Activity Monitor on macOS, Task Manager on Windows.</div>

<!--
**Prepared:** Activity Monitor; a terminal in the folder of `D0_KPi.csv`.
**Live:** open Activity Monitor (Task Manager, Details tab, on Windows). On the CPU tab read "Processes" at the bottom; on the Memory tab sort by Memory and read the five largest. In a terminal in the data folder start `python`, find it in the list and write its memory on the board; then type `masses = [float(r.split(",")[0]) for r in open("D0_KPi.csv").readlines()[1:]]` and read its memory again.
**Say:** then what it does with programs. A terminal is the window where commands are typed; the line typed there keeps the first number of every row in a list. A program is a file; a process is that program running, with a number, its own memory and a share of the cores. Hundreds of processes take turns on twelve cores, a few milliseconds each.
**Ask:** before the line is run: by how much will the memory of `python` grow? (At least by the list, 3.0 MB.)
**If asked:** measured on Linux, Python 3.14: from 9 to 15 MB. The list is 3.0 MB of the growth; the whole text was in memory too while it was read. Another system prints other numbers.
**Ask:** which process on your laptop holds the most memory now?
(~2.5 min)
-->

---
hideInToc: true
---

# Two Programs Open the Same **File**

<QuickCheck>
<template #task>

An editor and a spreadsheet open the 3.9 MB table: copies on disk, in memory?

</template>
<template #answer>

One on disk; two in memory, one per process.

</template>
</QuickCheck>

<!--
**Skip if late.**
(~1 min)
-->

---
hideInToc: true
class: live
---

# The Memory of Three Processes with the Table **Open**

<div class="card card-primary pad-compact table-compact mt-md">

| Process, table open | Its own copy in memory |
|--|--|
| An editor | the text, 3.9 MB and more |
| A spreadsheet | 91 583 rows of cells |
| Python | the masses as a list, 3.0 MB |

</div>

<div class="note-text mt-md">One file on disk; each process keeps its own data in RAM.</div>

<!--
**Prepared:** `D0_KPi.csv` ready to open in an editor and a spreadsheet; `python` with the masses from slide 72.
**Live:** open the table in an editor and a spreadsheet, load the masses in `python` as two slides back; in Activity Monitor read each process's memory aloud. Each total is larger than its copy of the table: the program itself is in memory too.
**Say:** the text is 3 926 142 bytes, the list 2 998 976. Every row in Activity Monitor is a process, with its own memory. A program can also be started by typing its name.
(~1.5 min)
-->

---
hideInToc: true
---

# Bytes per Value in Five Forms of the **Table**

<div class="card card-primary pad-compact table-compact mt-md">

| Form | Bytes | Bytes per value |
|--|--|--|
| CSV | 3 926 142 | <span v-click="1">10.7</span> |
| CSV compressed | 1 742 225 | <span v-click="2">4.8</span> |
| Four float32 | 1 465 328 | <span v-click="1">4.0</span> |
| ROOT | 1 289 541 | <span v-click="2">3.5</span> |
| Python list, masses only | 2 998 976 | <span v-click="4">32.7</span> |

</div>

<div v-click="2" class="note-text mt-md">91 582 of 91 583 masses begin with the byte <code>44</code>.</div>

<div v-click="3" class="note-text mt-sm">In ROOT: <code>M</code> 3.16 bytes a value, <code>PT</code> 3.43, <code>TAU</code> 3.57, <code>IPCHI2</code> 3.74.</div>

<!--
**Say:** back to the hands and the two guesses on the board.
**Say:** first click: where two thirds of the CSV go: as text a value is 9.7 characters on average and one comma or line end, 10.7 bytes; as a number it is four.
**Ask:** before the second click: what repeats from one mass to the next, if all lie near 1865? (The sign and the power.)
**Say:** second click: why ROOT is under four: the first byte of a float32 is the sign and seven bits of the power, and every mass but one lies between 512 and 2048, so it is `44`. ROOT keeps each column together and compresses it: a frequent byte gets a short code, a rare byte a longer one.
**Ask:** before the third click, a test of this: the first byte takes 2 different values in `M`, 4 in `PT`, 10 in `TAU` and 19 in `IPCHI2`. Which column shrinks most, which least?
**Say:** third click: the order is the same, from 3.16 to 3.74 bytes a value. For the masses the size follows too: `44` is one byte in four, 1/4 = 2⁻², so its code has 2 bits; the second byte needs about 5.5 bits and each of the last two 8.8. Together 25.1 bits, 3.13 bytes; the file has 3.16.
**If asked:** a byte that is a share p of the column gets a code of about log₂(1/p) bits. This gives 3.13, 3.36, 3.51 and 3.69 bytes for the four columns, 1 to 2% under the file: a real code has a whole number of bits, and the codes are stored too.
**Say:** fourth click: in memory the list takes 8 times the masses' 366 332 bytes as float32.
**Say:** the table is a file under a path, and a program reads it as a process. Next week the same two things, files and processes, are worked from the keyboard.
(~4 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Bits | add in binary; spot an overflow; say why 0.1 is inexact |
| Machine | name the parts; read a log axis; rank access times |
| System | predict a file's size; read a process list and a path |

</div>

<!--
**Ask:** another table: 3 million rows of six measured numbers. How large is it as float32, as CSV, and as Python lists? Will its ROOT file be above or below the float32 size, and which kind of column would shrink most? Two minutes in pairs. (18 million values: × 4 = 72 MB; × 10.7 = about 190 MB; × 32 = about 580 MB. ROOT: below 72 MB; most for a column whose values lie within one power of two, or repeat.)
**Say:** 4 bytes as float32 and 32 in a Python list hold for any number; 11 in CSV holds for numbers written with about nine characters, as here.
**Say:** the adder of the first slides is the same one the processor used on the row lengths: 464 transistors, eight columns, and a ninth bit that is lost.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Derivations and second examples, for after the lecture.

---
hideInToc: true
---

# The Power of a float32 Is Stored Plus **127**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Power of 1880.649 | 10 |
| Stored | 10 + 127 = 137 = `10001001` |
| Eight bits | 1 to 254 stored, powers −126 to 127 |
| `00000000` and `11111111` | kept for zero, tiny numbers, infinity and “not a number” |

</div>

---
hideInToc: true
---

# The Binary Digits of **1880.649**

<FormulaSteps steps="
  1024 \; \text{fits under} \; 1880.649, \; 2048 \; \text{does not} : \; \text{power} \; 10
  \frac{1880.649}{1024} = 1.8365713\ldots
  = 1.11010110001010011000101_2
  \text{stored:} \; 1880.6490478515625
" />

<div class="note-text mt-md">23 binary digits after the leading 1; the 24th was rounded.</div>

---
hideInToc: true
---

# The Steps Between **Floats**

<div class="card card-primary pad-compact table-compact mt-md">

| Near | Step to the next float32 |
|--|--|
| 1 | 0.00000012 |
| 0.1 | 0.0000000075 |
| 1880.649 | 0.00012 |
| 16 777 216 | 2 |

</div>

<div class="note-text mt-md">The step is 0.6 to 1.2 ten-millionths of the number, for powers from −126 to 127.</div>

---
hideInToc: true
---

# Byte **Order**

<div class="card card-primary pad-compact table-compact mt-md">

| | Bytes of 1880.649 |
|--|--|
| In the ROOT file | `44 EB 14 C5` |
| In this laptop's memory | `C5 14 EB 44` |

</div>

<div class="note-text mt-md">The ROOT file writes the largest byte first; Intel and Apple processors keep the smallest first.</div>

---
hideInToc: true
---

# The Four Columns Inside the ROOT **File**

<div class="card card-primary pad-compact table-compact mt-md">

| Column | Bytes on disk | Of 366 332 |
|--|--|--|
| `D0_MM` | 289 317 | 79% |
| `D0_PT` | 314 364 | 86% |
| `D0_TAU` | 327 369 | 89% |
| `D0_MINIPCHI2` | 342 080 | 93% |
| The description of the table | 16 411 | |

</div>

<div class="note-text mt-md">The tree, ROOT's table, declares 152 columns; 148 of them hold no data.</div>

---
hideInToc: true
---

# Transistors per Chip Package: All Nine **Chips**

<div class="card card-primary pad-compact table-compact mt-md">

| Chip | Year | Transistors |
|--|--|--|
| Intel 4004 | 1971 | 2 300 |
| Intel 8086 | 1978 | 29 000 |
| Intel 80386 | 1985 | 275 000 |
| Intel Pentium | 1993 | 3.1 million |
| Intel Pentium 4 | 2000 | 42 million |
| Intel Core 2 Duo | 2006 | 291 million |
| Nvidia H100 | 2022 | 80 billion |
| Apple M2 Pro | 2023 | 40 billion |
| Nvidia B200 (two dies) | 2024 | 208 billion |

</div>

<!--
**If asked:** the counts are of the processor's dies; memory chips in the same package are not counted.
-->

---
hideInToc: true
---

# Permissions: Read, Write, **Run**

<div class="card card-primary pad-compact table-compact mt-md">

| `D0_KPi.csv` | Read | Write | Run |
|--|--|--|--|
| Owner | yes | yes | no |
| Group | yes | no | no |
| Everyone else | yes | no | no |

</div>

<div class="note-text mt-md">Written <code>rw-r--r--</code>.</div>

---
layout: section
hideInToc: true
---

# Check **Yourself**

Questions on this lecture, for after it.

---
hideInToc: true
---

<MCQ
  question="What is `0101` + `0111` in binary?"
  :options="['1010', '1100', '1110', '0010']"
  :correct="1"
  explanation="5 + 7 = 12 = 1100: three carries, from the 1s, 2s and 4s columns."
/>

---
hideInToc: true
---

<MCQ
  question="An 8-bit signed integer holds 127, and 1 is added. What does it hold?"
  :options="['128', '0', '−128', 'An error is raised']"
  :correct="2"
  explanation="01111111 + 1 = 10000000, read as signed: 128 − 256 = −128. No error is raised."
/>

---
hideInToc: true
---

<MCQ
  question="Which value does a float32 store for 0.1?"
  :options="['Exactly 0.1', '0.100000001490116', '0.099999994', '0.1000000000000000055']"
  :correct="1"
  explanation="0.1 has no end in binary; rounded to 24 binary digits it becomes 0.100000001490116, the nearest float32, above 0.1."
/>

---
hideInToc: true
---

<MCQ
  question="A table of 2 000 000 rows and five float32 columns, as binary: about how large?"
  :options="['10 MB', '40 MB', '80 MB', '400 MB']"
  :correct="1"
  explanation="2 000 000 × 5 × 4 bytes = 40 000 000 bytes = 40 MB."
/>

---
hideInToc: true
---

<MCQ
  question="On a logarithmic axis, two equal distances mean:"
  :options="['Equal differences', 'Equal factors', 'Equal times', 'Nothing: the axis is not to scale']"
  :correct="1"
  explanation="Each mark is ten times the one below, so equal distances multiply by the same factor."
/>

---
hideInToc: true
---

<MCQ
  question="One million floats in a Python list take about:"
  :options="['4 MB', '8 MB', '32 MB', '1 GB']"
  :correct="2"
  explanation="8 bytes of address and a 24-byte object each: about 32 bytes a number, 32 MB (measured 32 448 728 bytes). As an array, 8 MB."
/>
