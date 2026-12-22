---
layout: cover
title: "Inside a Computer"
aims: [tool-agnosticism, data-and-files]
---

<!--
**Ask:** how much memory does your laptop have, and how large is the largest file on it?
**Say:** three parts: how numbers are kept and added in bits; the machine that does it; how large a table is, on disk and in memory.
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# What I cannot create, I do not **understand**.

Richard Feynman, on his blackboard at Caltech, 1988

<!--
**Say:** today an adder is built from switches.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: K⁻π⁺ Pairs from **LHCb**

<DataCard id="lhcb-d0-401" deck="p2" />

<!--
**Say:** a line of a text file is bytes, and a rule kept elsewhere says what they mean; today a table of numbers from LHCb is followed down to its bytes, and then the machine that holds it.
**Say:** each row is one pair of particles found together; four numbers were kept for it. Today only this matters: 91 583 rows, four numbers each.
**If asked:** the mass peaks at 1865 MeV/c², the D⁰; `-100.0` marks a decay time that could not be computed. The record counts 53 948 events: one collision can give more than one pair.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Sizes of the Table as CSV, Compressed and **ROOT**

<div class="note-text">91 583 rows × 4 numbers. The first mass, <code>1880.649</code>: 8 bytes as text, 4 as a number.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_table_sizes.svg">

<!--
**Ask:** where do the bytes go? Collect two guesses, answer none.
**Say:** the same 366 332 numbers in three files; CSV is 3.0 times ROOT. ROOT is the binary file format of CERN's experiments. The hatched bar is a prediction: four numbers of 4 bytes a row.
(~2.5 min)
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

<div class="grid-side gap-md mt-md">

<BitBulbs static :start="49" readouts="binary,decimal" />

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| 32 + 16 + 1 | 49 |
| 2 × 2 × … × 2, eight times | 2⁸ = 256 patterns |

</div>

</div>

<div class="note-text mt-md">49 is the code of the character 1, the first byte of the first row.</div>

<!--
**Say:** one switch, two states; eight switches, 256 patterns. What a pattern means is a rule kept elsewhere: here the text table says 49 is "1".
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

<div class="note-text mt-md">Hexadecimal: 0–9, then A–F for 10–15; two digits are one byte: 2E = 2 × 16 + 14 = 46, the point.</div>

<!--
**Say:** as text each character has its byte. As a number the whole value is one pattern of 32 bits; the hexadecimal digits under the bits are only a short label for them.
**Ask:** which form does a calculation need?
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

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Hold**

Four in a row, one column each: `0111` and `0001`.

</div>

<div class="card card-primary pad-compact table-compact">

## **2. Count the ones, the carry included**

| Ones | Show | Pass |
|--|--|--|
| 0 | 0 | – |
| 1 | 1 | – |
| 2 | 0 | carry |
| 3 | 1 | carry |

</div>

<div class="card card-primary pad-compact">

## **3. Read**

The row shows `1000` = 8; three carry cards passed.

</div>

</div>

<!--
**Do:** four volunteers, one column each. Run 7 + 1, then 7 + 7 (`1110` = 14; the second and third person hold three ones), then 15 + 1: the row shows `0000` and the leftmost person holds a carry card with nobody to give it to. Keep that card in sight until the overflow slide.
**Ask:** before each sum: what will the row show?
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
---

# Logical Operations: AND, OR, **NOT**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

<img class="fig" src="/figures/viz_p02_gate_and.svg">

| A | B | AND |
|--|--|--|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

<img class="fig" src="/figures/viz_p02_gate_or.svg">

| A | B | OR |
|--|--|--|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

<img class="fig" src="/figures/viz_p02_gate_not.svg">

| A | NOT |
|--|--|
| 0 | 1 |
| 1 | 0 |

</div>

</div>

<!--
**Say:** a gate takes bits in and gives one bit out; its whole behaviour fits in a table of every input: a truth table. AND gives 1 only when both are 1; OR when at least one is; NOT turns the bit over.
(~1.5 min)
-->

---
hideInToc: true
---

# Exactly One of Two Inputs: **XOR**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| A | B | <span v-click="1">A OR B</span> | <span v-click="2">A AND B</span> | <span v-click="3">NOT (A AND B)</span> | <span v-click="4">XOR</span> |
|--|--|--|--|--|--|
| 0 | 0 | <span v-click="1">0</span> | <span v-click="2">0</span> | <span v-click="3">1</span> | <span v-click="4">0</span> |
| 0 | 1 | <span v-click="1">1</span> | <span v-click="2">0</span> | <span v-click="3">1</span> | <span v-click="4">1</span> |
| 1 | 0 | <span v-click="1">1</span> | <span v-click="2">0</span> | <span v-click="3">1</span> | <span v-click="4">1</span> |
| 1 | 1 | <span v-click="1">1</span> | <span v-click="2">1</span> | <span v-click="3">0</span> | <span v-click="4">0</span> |

</div>

<img v-click="4" class="fig" src="/figures/viz_p02_gate_xor.svg">

</div>

<div v-click="4" class="note-text mt-md">XOR = (A OR B) AND NOT (A AND B): one or the other, not both.</div>

<!--
**Say:** built from the three gates of AND, OR and NOT, column by column; it gets its own symbol because adders need it.
(~1 min)
-->

---
hideInToc: true
---

# The Half Adder: One Column of the **Addition**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| A | B | carry | sum |
|--|--|--|--|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

</div>

<img class="fig" src="/figures/viz_p02_half_adder.svg">

</div>

<div class="note-text mt-md">The sum column is XOR, the carry column is AND.</div>

<!--
**Say:** the four cases of adding two bits are two truth tables, one for the sum and one for the carry. Two gates add two bits. It is half an adder because it cannot take a carry from the right.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Full Adder, and Eight in a **Chain**

<div class="note-text">Full adder: two half adders and an OR take A, B and the carry from the right.</div>

<GateAdder src="p02_adder" mode="full" class="fig-fill mt-sm" />

<!--
**Do:** full adder: click A, B and the carry in: sum 1, carry 1 (three ones, `11`), the last row of the table lit. Press "chain". "7 + 1": `00000111` + `00000001` = `00001000`, 8. Press "step" three times: the carry moves one column a press and the sum row reads `00000100`, `00000000`, `00001000`. "127 + 1": `01111111` + `00000001` = `10000000`, the readout says 128, after 7 carry moves. "255 + 1": `00000000`, the carry out of the last block in the warning colour. "run" plays the carry moves again.
**Ask:** before each of the four presses (1 + 1 + 1, 7 + 1, 127 + 1, 255 + 1): what will the readout show?
**Say:** the table is the rule card of the four volunteers: count the ones, show the last bit, pass the carry. The chain has eight columns and no ninth: the volunteer with the card nobody took.
(~4 min)
-->

---
hideInToc: true
---

# Integers of Fixed **Width**

<div class="card card-primary pad-compact table-compact mt-md">

| Bits | Patterns | Values |
|--|--|--|
| 8 | 256 | 0 to 255 |
| 16 | 65 536 | 0 to 65 535 |
| 32 | 4 294 967 296 | 0 to 4 294 967 295 |
| 64 | about 1.8 × 10¹⁹ | 0 to about 1.8 × 10¹⁹ |

</div>

<div class="note-text mt-md">91 583 rows: 2¹⁶ = 65 536 is too few, 2¹⁷ = 131 072 is enough: 17 bits. A program counts them in a 32-bit integer.</div>

<!--
**Say:** a binary file or an array fixes the width of each number in advance; that is what makes every row the same size.
**If asked:** a clock that counts seconds since 1970 in 32 signed bits runs out on 19 January 2038.
(~1.5 min)
-->

---
hideInToc: true
---

# Overflow: **127 + 1** in 8 Bits

<div class="grid-side gap-md mt-sm">

<img class="fig" src="/figures/viz_p02_dial.svg">

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| `01111111` + 1 | `10000000` |
| unsigned | 128 |
| signed | 128 − 256 = −128 |

</div>

</div>

<div class="note-text mt-md">No error is raised. How the bits are read, unsigned or signed, is a rule kept outside them.</div>

<!--
**Say:** half of the patterns are given to the negative numbers, the ones that start with 1: a pattern from `10000000` on stands for its value − 256. The adder did nothing wrong: it has eight columns.
**Ask:** a 16-bit unsigned counter shows 65 535; one more event? 0.
(~2 min)
-->

---
hideInToc: true
---

# A Number with a Fraction: Sign, Digits, **Power**

<div class="grid-side gap-md mt-md">

<FormulaSteps steps="
  1880.649 = 1.880649 \times 1000
  = 1.880649 \times 10^3
  0.0001 = 1 \div 10\,000
  = \frac{1}{10\,000} = \frac{1}{10^4}
  10^{−4} = \frac{1}{10^4}
  0.00041271152 = 4.1271152 \times 0.0001
  = 4.1271152 \times 10^{−4}
" />

<div class="card card-primary pad-compact table-compact">

| | Sign | Digits | Power |
|--|--|--|--|
| `M` | + | 1.880649 | 3 |
| `TAU` | + | 4.1271152 | −4 |

</div>

</div>

<!--
**Say:** 10³ is three tenfold steps up; 10⁻⁴ is four down: the minus in a power means "divide by". Seven or eight digits and a power cover a mass of 1880 and a time of 0.0004 with the same care.
(~2 min)
-->

---
hideInToc: true
---

# The Same Mass as Digits × a Power of **Two**

<div class="grid-side gap-md mt-md">

<FormulaSteps steps="
  2^{10} = 1024 \text{ fits under } 1880.649
  2^{11} = 2048 \text{ does not}
  \text{digits} = \frac{1880.649}{2^{10}} = \frac{1880.649}{1024} = 1.8365713
  1880.649 = 1.8365713 \times 2^{10}
" />

<div>

<div class="card card-primary pad-compact table-compact">

| Sign | Digits | Power |
|--|--|--|
| + | 1.8365713 | 10 |

</div>

<div class="card card-primary pad-compact mt-sm">

float32 keeps 24 binary digits, about 7 decimal: 2²⁴ = 16 777 216.

</div>

</div>

</div>

<div class="note-text mt-md">Floating-point number (float): sign, digits, power; float32 keeps it in 32 bits.</div>

<!--
**Say:** a computer counts in twos, so the power is a power of two: the largest one below the number. The digits, 1.8365713, are then written in binary too. A float is this triple; float32 is the name of the 32-bit form.
(~2 min)
-->

---
hideInToc: true
---

# 0.1 Has No End in **Binary**

<div class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| one third in decimal | 0.3333… |
| one tenth in binary | 0.000110011001100… |

</div>

<FormulaSteps class="mt-sm" steps="
  \frac{1}{16} = 0.0625
  + \frac{1}{32} = 0.09375
  + \frac{1}{256} = 0.09765625
  + \frac{1}{512} = 0.099609375
" />

<div class="note-text mt-sm">Rounded to 24 binary digits: 0.100000001490116 (cut off: 0.099999994).</div>

<!--
**Do:** one click per binary digit that is 1; read the sum aloud each time.
**Say:** tenths are to base 2 what thirds are to base 10. The 24 digits are counted from the first 1. The stored number is the nearest one that 24 binary digits can write; here the nearest lies above 0.1, because the 25th digit is 1.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The 32 Bits of a float32 and the Value They **Store**

<div class="note-text">Sign 1 bit, power 8 bits, digits 23 bits. The leading 1 is always 1, so it is not stored: 23 bits hold 24 digits.</div>

<FloatBits src="p02_floats" :value="1880.649" class="fig-fill mt-sm" />

<!--
**Do:** opens on 1880.649: sign `0`, power `10001001` (read out as 10), digits `11010110001010011000101`; bytes `44 EB 14 C5`, the four bytes of the mass as a number; stored 1880.6490478515625, step to the next float 0.00012, 1 in 15 million. Press 0.1: `3D CC CC CD`, stored 0.100000001490116, step 0.0000000075. Next float "down": `3D CC CC CC`, 0.0999999940395355, the cut-off value of the slide before, the last square changed; "up" returns. Press −100.0: the sign square turns on, `C2 C8 00 00`, stored exactly, −1.5625 × 2⁶. Press 16 777 217: stored 16 777 216, step 2. The field takes the room's own numbers.
**Ask:** before the three presses: 0.1, above or below? −100.0, exact? 16 777 217, what is stored?
**Say:** the step grows with the number; its share of the number stays near one part in ten million. 0.1 lies between two patterns, and the float keeps the nearer one.
**If asked:** the eight power squares read 137 = 10 + 127; the power is stored plus 127, so that the stored pattern is never negative.
(~3 min)
-->

---
hideInToc: true
---

# 0.1 + 0.2 in 64-Bit **Floats**

<div class="note-text">64-bit float: 53 binary digits, about 16 decimal; Python's float.</div>

<QuickCheck>
<template #task>

0.1 + 0.2 in 64-bit floats.

</template>
<template #answer>

0.30000000000000004, not 0.3.

</template>
</QuickCheck>

<!--
**Say:** after the answer: two measured numbers are compared within a tolerance, never for equality.
(~1 min)
-->

---
hideInToc: true
---

# The First Row as Text and as Four **float32**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **As text: 43 bytes**

```text
1880.649,3000.9534,0.00041271152,1299.1675↵
```

Rows of the file: 32 to 48 bytes.

</div>

<div class="card card-primary pad-compact">

## **As four float32: 16 bytes**

```text
44 EB 14 C5 45 3B 8F 41
39 D8 61 34 44 A2 65 5C
```

Every row: 16 bytes.

</div>

</div>

<div class="note-text mt-md">Neither form says what the four numbers mean.</div>

<!--
**Say:** text can be read in any editor and every digit costs a byte. Binary is fixed in size and needs the rule: which kind of number, in which order. Here nothing is lost going from one to the other: all 366 332 values print back the same.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The **Machine**

Switches, a processor that steps through instructions, and memory from registers to tape.

<!--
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
| GPU | many small sums at once, for images | 19 cores |
| Memory (RAM) | holds what is being worked on; lost without power | 16 GB |
| Storage (SSD) | keeps the files | 1 TB |
| Network | reaches other computers | Wi-Fi |

</div>

<div class="note-text mt-md">1 MB = 1 million bytes; 1 GB = 1000 MB; 1 TB = 1000 GB.</div>

<!--
**Ask:** the smallest and the largest memory in the room, on the board.
**Say:** memory holds what is being worked on and loses it without power; storage keeps files. This laptop is an Apple M2 Pro.
(~2 min)
-->

---
hideInToc: true
---

<VideoPlayer src="Laptop_CPU_Teardown.mp4" credit="Branch Education, 'The Engineering that Runs the Digital World: How do CPUs Work?' (15 November 2025), excerpt" autoplay />

<!--
**Say:** before the clip: a laptop opened down to its processor. It shows performance and efficiency cores, graphics cores and cache, and at the end six transistors wired into one AND gate.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# A Transistor Is a **Switch**

<div class="note-text">Gate: the transistor's control input (not a logic gate).</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_transistor_switch.svg">

<!--
**Say:** a switch with no moving parts, worked by a voltage: 1 V on the gate lets current flow from source to drain, a 1; 0 V stops it, a 0. Because a voltage works it, one switch can work another.
(~1.5 min)
-->

---
hideInToc: true
---

<VideoPlayer src="Transistor_FinFET_Switch.mp4" credit="Branch Education, 'How do Transistors Build into a CPU? How do Transistors Work?' (21 June 2025), excerpt" autoplay />

<!--
**Say:** before the clip: one transistor of today, a FinFET, where the gate wraps a thin fin of silicon.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Switches in a Row Make AND, Side by Side **OR**

<div class="note-text">In a chip an AND gate takes 6 transistors (Branch Education, 'How do CPUs Work?', 15 November 2025).</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_series_parallel.svg">

<!--
**Say:** two switches in a row pass current only when both are on: AND. Two side by side pass it when either is on: OR. The gates of the adder are made of these; the chain of eight adders is a few hundred transistors.
**If asked:** four transistors make "not AND", two more turn it over.
(~1.5 min)
-->

---
hideInToc: true
---

# The CPU Cycle: Fetch, Decode, **Execute**

<div class="grid-side gap-md mt-sm">

<img class="fig" src="/figures/viz_p02_cycle.svg">

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| As text | `ADD cell 3` |
| As a byte | `0001 0011` |
| `0001` | add |
| `0011` | cell 3 |

</div>

</div>

<!--
**Say:** fetch reads the next instruction from memory; decode finds which operation, on which cell; execute runs it through the gates. An instruction is itself a number in memory: half of this byte names the operation, half the cell. The adder is what "execute" uses.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# A Toy CPU Adds the Lengths of Eight **Rows**

<div class="note-text">Cells 0–7: the lengths in bytes of the file's first eight rows. Register: a cell inside the processor.</div>

<FetchExecute src="p02_row" :register-bits="16" class="fig-fill mt-sm" />

<!--
**Do:** press "step" three times: fetch (program counter 8, cell 8 lit, byte `0001 0000`), decode ("add the number in cell 0"), execute: the register shows 43. Step on, three presses an instruction: 87, 130, 172, 212, 254. At 254 press "8 bits" (254 still fits) and step three times: 41, the lost carry in the warning colour (297 − 256). Press "16 bits": 297. "run" to the end: 340, eight instructions, 24 ticks. Clock buttons: 1 tick a second 24 s, 1000: 24 ms, 1 million: 24 µs, 3 billion: 8 ns.
**Ask:** before the first execute: what will the register show? At 254, before the seventh instruction: what would an 8-bit register show next? Before the 3-billion button: how long?
**Say:** 340 bytes is the size of rows 1 to 8 of the file. A processor does only this, three billion times a second.
(~3 min)
-->

---
hideInToc: true
---

# The Clock and the **Cores**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Clock | about 3 billion ticks a second, 3 GHz |
| One tick | 0.33 ns: light travels 10 cm |
| Cores | 12, each a processor with its own registers, running its own program |

</div>

<!--
**Say:** the clock sets the pace: one step of the cycle per tick. A program written as one list of steps uses one core; the other eleven run other programs.
**If asked:** Apple publishes no clock rate for the M2 Pro; about 3.5 GHz is quoted elsewhere. 3 GHz is a round number for the arithmetic.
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
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Memory Is a Row of Numbered **Cells**

<div class="note-text">Text rows: 32 to 48 bytes, found by counting line ends. Equal cells: mass n at byte (n − 1) × 4.</div>

<SeekRow src="p02_seek" class="fig-fill mt-sm" />

<!--
**Do:** opens on mass 1: 16 bytes of header (the narrow first block) before its row, 1 line end counted; its cell starts at byte 0. Press 8: 313 bytes, 8 line ends; cell 7 × 4 = 28. Press 1000: 42 858 bytes, 1000 line ends; cell 999 × 4 = 3996. Press 91 583: 3 926 099 bytes, all of the file but its last row; cell 91 582 × 4 = 366 328.
**Ask:** before 1000: about how many bytes come before row 1000 (1000 × 43 = 43 000), and where does its cell start? Before 91 583: the same two.
**Say:** the number of a cell is its address. Equal sizes make any cell one multiplication away; a row of text has to be searched for. The toy CPU had 17 cells; this laptop's memory has 16 billion, one byte each.
(~3 min)
-->

---
hideInToc: true
---

# The Memory of 91 583 Masses in a Python List, by Hand and by the **Machine**

<div class="note-text">Python, a programming language, keeps each number as a 64-bit float: 8 bytes. A list is its ordinary container.</div>

<MachineCheck
  asked="How much memory do 91 583 masses take in Python? (the file attached)"
  tool="a chat assistant that runs Python, the file attached; three new chats"
  date="21 December 2026"
  ran="yes, in all three"
  hand="91 583 × 8 bytes = 732 664 bytes, 0.73 MB"
  machine="3.0 MB as a list (2 998 976 bytes, 32 bytes a mass); 0.73 MB as an array; the same in all three"
/>

<!--
**Ask:** before the click: 8 bytes a number; how many MB?
**Do:** read the machine's row aloud before the hand's.
**Say:** the question as a student types it, with the file, in three new chats. All three ran code on the file and gave 3.0 MB for a list, four times the hand's number, and 0.73 MB for an array.
(~2.5 min)
-->

---
hideInToc: true
---

# One Recorded Line Measures the **List**

<MachineCheck part="check" check="The list and one item measured apart: 8 bytes of address in the list, 24 of object for each number.">

| Check | By hand | The machine |
|--|--|--|
| Bytes a number | 8 | 32 (8 + 24) |
| The list | 732 664 bytes | 2 998 976 bytes |

</MachineCheck>

```py
sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])
2998976
```

<div class="note-text">Recorded on 64-bit CPython 3.14.</div>

<!--
**Say:** the line adds the size of the list itself, 800 984 bytes, and 91 583 times the size of one item, 24 bytes: 2 998 976, four times the hand's 732 664. The machine was right; the hand counted the values only, which is right for an array and not for a list.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# A List Holds Addresses, an Array Holds the **Values**

<div class="note-text">The same 91 583 numbers: 32.7 bytes each as a list, 8 as an array.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_list_array.svg">

<!--
**Say:** a Python list can hold anything, so it holds addresses, the numbers of memory cells, and every number is an object with a label: 800 984 + 2 197 992 = 2 998 976 bytes. An array fixes the kind of number, as a binary file does: 732 744 bytes. Following 91 583 addresses is also 91 583 jumps through memory.
**If asked:** 8 + 24 = 32 bytes a number; a list built one item at a time keeps spare room for growth, hence 32.7; a copy made with `list()` takes 732 728 for the list itself.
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
**If asked:** measured as `array('f')`: 366 412 bytes, 0.37 MB.
(~1 min)
-->

---
hideInToc: true
---

# Transistors per Chip Package, 1971–**2024**

<div class="card card-primary pad-compact table-compact mt-sm">

| Chip | Year | Transistors |
|--|--|--|
| Intel 4004 | 1971 | 2 300 |
| Intel 8086 | 1978 | 29 000 |
| Intel 80386 | 1985 | 275 000 |
| Intel Pentium | 1993 | 3.1 million |
| Intel Pentium 4 | 2000 | 42 million |
| Intel Core 2 Duo | 2006 | 291 million |
| Nvidia H100 | 2022 | 80 billion |
| Apple M2 Pro | 2023 | 40 billion |
| Nvidia B200 (two dies) | 2024 | 208 billion |

</div>

<div class="note-text mt-sm">Package: the part soldered to the board, holding one piece of silicon (a die) or more. The B200 holds two, about 104 billion each.</div>

<!--
**Ask:** how would you draw these nine numbers?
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
---

# A Logarithmic Axis: Each Mark Ten Times the One **Below**

<div class="grid-side gap-md mt-sm">

<img class="fig" src="/figures/viz_p02_log_axis.svg">

<div>

<div v-click class="card card-primary pad-compact">

2300 lies between 10³ and 10⁴.

</div>

<div v-click class="card card-primary pad-compact mt-sm">

208 billion lies between 10¹¹ and 10¹².

</div>

<div v-click class="card card-primary pad-compact mt-sm">

About 8 tenfold steps apart.

</div>

</div>

</div>

<div class="note-text mt-md">Equal distances are equal factors.</div>

<!--
**Say:** on a linear axis each mark adds the same amount; on this one each mark multiplies by the same amount. Zero is not on it.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Transistors per Package on a Linear and a Logarithmic **Axis**

<div class="note-text">On a logarithmic axis each mark is ten times the one below.</div>

<LogAxes src="p02_transistors" x="year" y="transistors" labels="names" x-label="year" y-label="transistors per package" log-axes="y" :doubling="2" class="fig-fill mt-sm" />

<!--
**Do:** opens linear, the picture of the nine counts. Switch the vertical axis to logarithmic: the points glide onto a straight line. Click the first and the last point: 2300 (4004, 1971), 208 billion (B200, two dies, 2024). Switch on "doubling every 2 years": the dashed line runs through the points.
**Ask:** before the switch to logarithmic: what shape? Before the doubling line: through the points?
**Say:** a straight line on this axis means the same factor every year.
(~3 min)
-->

---
hideInToc: true
---

# Doublings from the 4004 to the **B200**

<FormulaSteps steps="
  \text{factor} = \frac{208\,000\,000\,000}{2300} \approx 90\,000\,000
  2^{10} = 1024 \approx 10^3
  2^{26} = 67\,108\,864 \qquad 2^{27} = 134\,217\,728
  2300 \times 2^{26} = 154 \text{ billion} \qquad 2300 \times 2^{27} = 309 \text{ billion}
  \text{years per doubling} = \frac{53 \text{ years}}{26} = 2.0 \text{ years}
" />

<!--
**Say:** ten doublings are about three tenfold steps. 208 billion lies between 26 and 27 doublings of 2300. One doubling every two years for 53 years: Moore's observation.
(~2 min)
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
(~1 min)
-->

---
hideInToc: true
---

<VideoPlayer src="EUV_Machine_3D.mp4" credit="Branch Education, 'The $200M Machine that Prints Microchips: The EUV Photolithography System' (30 August 2025), excerpt" autoplay />

<!--
**Say:** before the clip: a chip is printed layer by layer with light through a mask; this machine prints the smallest patterns.
**If asked:** about 10 nm, 45 silicon atoms.
(~2.5 min)
-->

---
hideInToc: true
---

# A Chip Designed at CERN: **Timepix4**

<div class="grid-side gap-md mt-sm">

<img class="fig" src="/figures/photo_p02_timepix4.jpg">

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| Pixels | 448 × 512 = 229 376 |
| Pixel to pixel | 55 µm |
| Area | about 7 cm² |
| Made in | 65 nm CMOS |

</div>

</div>

<div class="note-text mt-md">Each pixel has its own circuit that counts and times a particle's hit. Photo: L. Scharenberg et al., arXiv:2412.16950, CC BY 4.0.</div>

<!--
**Say:** built for particle detectors by the Medipix4 collaboration at CERN; the same family of chips is used for X-ray imaging in medicine.
**If asked:** the chip's page: medipix.web.cern.ch. The photo shows a Timepix4 on its carrier board.
(~1.5 min)
-->

---
hideInToc: true
---

# Memory and Storage, from Registers to **Tape**

<div class="card card-primary pad-compact table-compact mt-md">

| Level | Where | Holds | Keeps without power |
|--|--|--|--|
| Registers | inside the CPU | a few hundred bytes | no |
| Cache | on the chip | megabytes | no |
| RAM | beside the chip | 16 GB | no |
| SSD | on the board | 1 TB | yes |
| Hard disk | in a drive | about 10 TB | yes |
| Tape | a cartridge on a shelf | 18 TB (LTO-9) to 50 TB (3592 JF) | yes |

</div>

<!--
**Say:** near the processor a little fast memory, far from it a lot of slow storage.
**If asked:** the two tape sizes are the native capacities of the cartridges CERN's archive uses most: IBM's LTO-9 page and the TS1170 drive's paper.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Time of One Access, Level by **Level**

<div class="note-text">Latency: the time of one access. In the time and size views, each long mark is ten times the one before.</div>

<MemoryScale src="p02_memory" view="time" class="fig-fill mt-sm" />

<!--
**Do:** opens on "time" with four levels: registers 0.3 ns, cache 3 ns, RAM 100 ns, SSD 100 µs. "In human time": a register read is 1 second, cache 10 seconds, RAM 5.6 minutes, SSD 3.9 days. "+ hard disk, another computer": hard disk 1.1 years; under the rule, apart from the levels, another computer, Vilnius–CERN and back: about 4.9 years. "+ tape": about 13 000 years (in "time": about 2 minutes to the first byte). "Size": 500 B to 1 EB, the slow levels are the large ones.
**Ask:** before "in human time": RAM, how long? Before the hard disk and the other computer, and before the tape: how long?
**Say:** a register read takes about one tick of the clock. No linear axis shows 0.3 ns and two minutes together. Another computer is a link, not a level: its grey bar is longer than the hard disk's, and "slowest level" and the ratio leave it out.
**If asked:** the 46 ms: `ping cern.ch` from Vilnius, 2026; light in glass needs 16.5 ms for the 1645 km there and back. "In human time" the marks are 1 s, 1 min, 1 hour, 1 day, 1 year, 100 years, 10 000 years, not ten times apart.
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
| LHC data stored, December 2025 | 1 exabyte = 10¹⁸ bytes, most of it on tape |
| Tapes | about 60 000 |
| On average | 10¹⁸ ÷ 60 000 = 17 TB a tape |
| The ROOT file of this lecture, 1.3 MB | fits 7.8 × 10¹¹ times |

</div>

<div class="note-text mt-md">home.cern, "CERN hits one exabyte of stored experimental data from the LHC", 17 December 2025 · cta.web.cern.ch</div>

<!--
**Say:** a robot fetches the cartridge and a drive winds to the file: a few minutes before the first byte. Data read rarely is kept where a byte costs least. At an exabyte the size of a format is a number of tapes: a format three times smaller needs a third of the tapes.
**If asked:** the archive as a whole holds over 1.4 EB, the LHC's exabyte and the data of other experiments.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# Sizes and the Operating **System**

A size is predicted before it is measured; the operating system keeps the files and runs the programs.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Prefixes: kB, MB, GB, TB, PB, **EB**

<div class="card card-primary pad-compact table-compact mt-md">

| Prefix | Bytes | In this lecture |
|--|--|--|
| – | 1 | the first row of the file: 43 bytes |
| kB | 10³ | |
| MB | 10⁶ | the CSV: 3.9 MB |
| GB | 10⁹ | this laptop's memory: 16 GB |
| TB | 10¹² | its storage: 1 TB; a tape: 18 TB |
| PB | 10¹⁵ | |
| EB | 10¹⁸ | CERN's LHC data on tape |

</div>

<!--
**Say:** each prefix is three tenfold steps.
**If asked:** 1 MiB is 2²⁰ = 1 048 576 bytes; file managers differ in which they print.
(~1.5 min)
-->

---
hideInToc: true
---

# Predicted Size: Rows × Bytes per **Row**

<div class="grid-side gap-md mt-md">

<FormulaSteps steps="
  10^4 \times 10^1 = 10^5
  9 \times 10^4 \times 4 \times 10^1 = 36 \times 10^4 \times 10^1 = 36 \times 10^5
  \text{predicted size} = \text{rows} \times \text{bytes per row}
  = 91\,583 \times 43
  = 3\,938\,069 \text{ bytes}
  = 3.9 \text{ MB}
" />

<div v-click class="card card-primary pad-compact">

Measured: 3 926 142 bytes, 0.3% less.

</div>

</div>

<div class="note-text mt-md">Order of magnitude: the power of ten of a number; 36 × 10⁵ is about 4 MB.</div>

<!--
**Do:** the first two steps in the head with the room: 9 × 10⁴ rows, 4 × 10¹ bytes a row; multiply the 9 and the 4, add the tenfold steps. Then the exact steps.
**Say:** 43 is the first row; the mean row is 42.87 bytes and the header adds 16. A prediction within a percent, made before the file was opened: when the measured size is far from it, something about the file is not understood.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Size of the Table for Any Number of **Rows**

<div class="note-text">Predicted: rows × bytes per row. Measured: the file on disk, shown at 91 583 rows.</div>

<RowsTimesBytes src="p02_sizes" class="fig-fill mt-sm" />

<!--
**Do:** opens on "CSV text": 91 583 × 43, predicted 3 938 069, measured 3 926 142. "four float32": 91 583 × 16 = 1 465 328; the measured ROOT file, 1 289 541, is smaller. "CSV compressed": no prediction, measured 1 742 225. "CSV text" again and the rows to 1 billion: 43 GB, past the memory line; "four float32": 16 GB, the whole memory of this laptop.
**Ask:** before "four float32": larger or smaller than ROOT? Before "CSV compressed" and before 1 billion rows: how large?
**Say:** ROOT compresses each column on its own: 1 273 130 bytes of numbers and 16 411 that describe the table. A compressed size is not found by multiplying; it is measured.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# What the Operating System **Does**

<div class="note-text">It shares the cores, hands out memory, keeps the files and guards who may do what.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p02_os.svg">

<!--
**Say:** programs (an editor, a browser, Python) sit on the operating system (macOS, Windows, Linux), which sits on the hardware. No program touches the hardware itself; it asks the operating system. The computers at CERN run Linux.
(~2 min)
-->

---
hideInToc: true
---

# A Running Program Is a **Process**

<div class="card card-primary pad-compact table-compact mt-md">

| Name | Process id | CPU | Memory |
|--|--|--|--|
| *to record* | | | |
| *to record* | | | |
| *to record* | | | |
| Python, the 91 583 masses as a list | *to record* | | |
| *to record* | | | |

</div>

<div class="note-text mt-md">Processes running: <em>to record</em>. Cores: 12.</div>

<!--
**Say:** a program is a file; a process is that program running, with a number, its own memory and a share of the cores. Hundreds of processes take turns on twelve cores, a few milliseconds each.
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
(~1 min)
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

<div class="card card-primary pad-compact table-compact mt-md">

| Kept beside the bytes | |
|--|--|
| Name | `D0_KPi.csv` |
| Size | 3 926 142 bytes |
| Changed | the day it was saved |
| Owner | the user who saved it |

</div>

<!--
**Say:** the bytes are the file's content; the name, the place and the dates are kept by the operating system, outside it. A path is the way from the top folder down to the file, one folder at a time.
(~2 min)
-->

---
hideInToc: true
---

# Where the Bytes of the Table **Go**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| Form | Bytes | A value |
|--|--|--|
| CSV | 3 926 142 | 10.7 |
| CSV compressed | 1 742 225 | 4.8 |
| Four float32 | 1 465 328 | 4.0 |
| ROOT | 1 289 541 | 3.5 |
| Python list (masses) | 2 998 976 | 32.7 |

</div>

<div class="card card-primary pad-compact table-compact">

| Process, table open | Memory |
|--|--|
| An editor | *to record* |
| A spreadsheet | *to record* |
| Python | *to record* |

</div>

</div>

<!--
**Say:** as text every digit, comma and line end is a byte. As numbers a value is four bytes. ROOT compresses each column on its own. In memory the list takes 8 times the masses' 366 332 bytes as float32.
**Say:** every row of this list is a program someone started: a process, with its own memory. A program can also be started by typing its name.
(~3.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Bits | add two binary numbers with their carries; say what 8 bits cannot hold; say why 0.1 is not stored exactly |
| Machine | name what the CPU, memory and storage each do; read a logarithmic axis; order the levels from registers to tape by the time of one access |
| System | predict a file's size from rows × bytes per row and compare it with the measured one; read a process list; say what a path is |

</div>

<!--
(~1.5 min)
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
| `00000000` and `11111111` | kept for zero, tiny numbers, infinity and "not a number" |

</div>

---
hideInToc: true
---

# 1880.649, Bit by **Bit**

<FormulaSteps steps="
  1024 \text{ fits under } 1880.649, \; 2048 \text{ does not} : \; \text{power } 10
  \frac{1880.649}{1024} = 1.8365713\ldots
  = 1.11010110001010011000101_2
  \text{stored} : 1880.6490478515625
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

<div class="note-text mt-md">The step is about one ten-millionth of the number, everywhere.</div>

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
| The description of the tree | 16 411 | |

</div>

<div class="note-text mt-md">The tree declares 152 columns; 148 of them hold no data.</div>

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
  question="What is `0110` + `0011` in binary?"
  :options="['0101', '1001', '1111', '10001']"
  :correct="1"
  explanation="6 + 3 = 9 = 1001: two carries, from the 2s column and from the 4s column."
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
