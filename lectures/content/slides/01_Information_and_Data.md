---
layout: cover
title: "Information and Data"
aims: [tool-agnosticism, reproducibility, automation, data-and-files]
---

<!--
**Say:** the lecturer's name, and that each lecture is followed by its seminar. Today: one file of a weather station, from the switches it is made of up to one number it gives.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# The first principle is that you must not fool yourself—and you are the easiest person to **fool**.

Richard P. Feynman, *Cargo Cult Science*, Caltech commencement address (1974)

<!--
**Say:** a number from data can look right and be wrong. Today: what has to be known about a file before its numbers can be trusted.
(~0.5 min)
-->

---
hideInToc: true
---

<VideoPlayer src="ff_zoom_master.mp4" :autoplay="false" hq credit="Google Earth" />

<!--
**Do:** press play when the room is settled and let it run before a word of admin (4:42).
**If asked:** a Google Earth pull-back from the roof of the Physics Faculty at Saulėtekis, Vilnius, out to the cosmic web.
(~5 min)
-->

---
layout: section
hideInToc: true
---

# CERN and Its **Data**

A laboratory near Geneva: its accelerators, its detectors and the files they write.

<!--
**Say:** before the weather file, the place this course is named after: what it builds, what it measures, how much it stores.
(~0.5 min)
-->

---
hideInToc: true
---

<VideoPlayer src="ATLAS-VIDEO-2021-001-001-1080p.mp4" credit="CERN / ATLAS" />

<!--
**Do:** let it run: the ATLAS detector, its cavern 100 m down, its control room (0:49).
**Say:** ATLAS is one of four large experiments on the LHC. The next slides follow a proton from a bottle of hydrogen to a collision in such a detector.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# CERN in Three **Numbers**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/photo_p01_cern.jpg">

<div class="stack-tight">

<div class="card card-primary pad-compact">

## **26.7 km**

LHC ring, 100 m down

</div>

<div class="card card-primary pad-compact">

## **12 639**

users in 2025

</div>

<div class="card card-primary pad-compact">

## **1 EB**

of LHC data stored, December 2025

</div>

<div class="note-text">EB: 10<sup>18</sup> bytes. Photo: M. Brice/CERN, CC BY-SA 4.0.</div>

</div>

</div>

<!--
**Say:** CERN, founded in 1954, now 25 member states; Lithuania an associate member since January 2018. The yellow ring is the LHC, 26 659 m around. Users are scientists of other institutes who work with CERN, 34 of them Lithuanian. In December 2025 the stored LHC data passed one exabyte, on about 60 000 tapes.
**If asked:** sources: home.cern (the LHC's facts and figures; "CERN hits one exabyte of stored experimental data", 17 December 2025); CERN Personnel Statistics 2025, table 1c (12 639 users on 31 December 2025).
(~2 min)
-->

---
hideInToc: true
class: demo
---

# A Proton's Way from a Hydrogen Bottle to the **LHC**

<div class="note-text">Energy in eV: what one electron gains across 1 volt. c: the speed of light.</div>

<AcceleratorChain src="p01_accelerators" class="fig-fill mt-sm" />

<!--
**Do:** opening state: the bottle, 45 keV, 0.979% of c. **Ask:** before each press, how close to c? Press "next" five times: Linac4 160 MeV, 52%; PSB 2 GeV, 94.8%; PS 26 GeV, 99.939%; SPS 450 GeV, 99.99978%; LHC 6.8 TeV, 99.99999905%, 2.85 m/s slower than light. Reset.
**Say:** from the PS on, the energy grows 17 times and then 15 times while the speed changes in the fourth decimal and beyond: no energy brings a proton to c.
**If asked:** Linac4 accelerates H⁻ ions, a proton with two electrons; a foil at the entrance of the PSB strips the electrons. Run 3 ran at 6.8 TeV; its last beam was on 27 June 2026, and the LHC is now being upgraded.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Which Layers of a Detector Record Each **Particle**

<div class="note-text">Inside out: tracker, two calorimeters, magnet, muon chambers. Guess first, then show.</div>

<DetectorLayers src="p01_detector" class="fig-fill mt-sm" />

<!--
**Do:** pick each particle; the room says which layers light up before "show". Electron: tracker and ECAL. Photon: ECAL only, no track. Muon: the tracker and the muon chambers, through everything. Charged hadron: tracker and HCAL. Neutral hadron: HCAL only. Neutrino: nothing. Reset.
**Say:** the detector records signals in its layers, and the particle is named from the layers that answered. A neutrino is found from what the others do not balance.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# What LHCb **Keeps** of 30 Million Crossings

<div class="note-text">Each step up the scale is ten times the one below. MHz: a million a second.</div>

<RateFunnel src="p13_trigger_rates" experiment="lhcb" bytes class="fig-fill mt-sm" />

<!--
**Do:** opening state LHCb: 30 MHz of crossings, 5 TB a second read out, 1 in 30 kept by the first level, software on graphics cards (HLT1): 1 MHz, 167 GB a second; a 1 TB disk is full after 6 s. Drag to 1 in 10 000: 3 kHz, 33 min. Press ATLAS: 40 MHz × 3.0 MB = 120 TB a second, 100 kHz go on, about 6 GB a second stored. Press CMS: 64 TB a second. Reset.
**Say:** what is kept is written as bytes, about 10 GB a second at LHCb. What a byte is comes next.
(~3 min)
-->

---
hideInToc: true
---

# The Course's Four Aims, Seen at **CERN**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Tool-agnosticism**

ROOT files read in Python by Uproot

</div>

<div class="card card-primary pad-compact">

## **Reproducibility**

5 PB of open data, opendata.cern.ch

</div>

<div class="card card-primary pad-compact">

## **Automation**

2 million computing tasks a day

</div>

<div class="card card-primary pad-compact">

## **Efficient work with data & files**

7 billion files in EOS (2022)

</div>

</div>

<!--
**Say:** the course is graded on these four aims. ROOT is CERN's own file format and program; Uproot reads its files without it, so an analysis is not tied to one tool. The open data portal keeps the files with their records, record 328 among them. The Worldwide LHC Computing Grid starts and checks its jobs without a person typing them. EOS, CERN's disk store, held more than seven billion files in June 2022.
**If asked:** sources: github.com/scikit-hep/uproot5 ("Uproot does not depend on C++ ROOT"); opendata.cern.ch ("more than five petabytes"); home.cern/science/computing/grid (1.4 million cores, 170 sites in 42 countries, over 2 million tasks a day); home.cern/science/computing/storage.
(~2 min)
-->

---
hideInToc: true
---

<VideoPlayer src="CERN_Data_Centre_Drone.mp4" credit="CERN" />

<!--
**Do:** let it run to about 1:00, then go on: a drone through the CERN Data Centre, its racks of servers and its tape store (CERN-VIDEO-2017-014-001).
(~1 min)
-->

---
hideInToc: true
---

# Three Questions, Asked of One Weather **File**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **How many bytes?**

6 119 696, as text

</div>

<div class="card card-primary pad-compact">

## **What is missing?**

5 days of July 2025

</div>

<div class="card card-primary pad-compact">

## **Is my copy the same?**

no checksum given

</div>

</div>

<!--
**Say:** every file in that data centre is asked the same three things: how many bytes it has, what is missing from it, whether a copy is the same file. A 6 MB weather file asks them at a size a room can check by hand. The rest of today is that file; record 328 of CERN's portal comes back at the end with a checksum.
(~1 min)
-->

---
hideInToc: true
---

# The Data: the Vilnius Station's Daily **Record**

<DataCard id="ghcn-vilnius" deck="p1" />

<!--
**Do:** read the row aloud: the station's id, the date, the place, its height, then the values, each followed by its flags.
**Say:** this record comes back twice: all its daily maxima as one picture, and its yearly means with a line through them.
**If asked:** 1790 calendar days have no row: 884 of them from 1915 to 1917, 378 in 1883 and 1884, 300 in 1941 and 1944.
(~3 min)
-->

---
hideInToc: true
---

# The Mean Daily Maximum in **July** 2025

<div class="card card-primary pad-balanced mt-lg">

## **24.7 °C**

from 26 of 31 days of `TMAX`

</div>

<div class="note-text mt-md">The mean (the average): the values added, divided by how many there are.</div>

<!--
**Ask:** what must be known so that two people get the same number from one file? Take two answers, write them on the board, do not resolve them.
**Say:** the same file gives other numbers too, read another way; by the end of today each of them is explained.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The Course and Its **Project**

How the sessions run, what is graded, what is handed in, what to bring.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Course Plan, Lecture by **Lecture**

<img class="fig fig-fill" src="/figures/viz_p01_course_path.svg">

<div class="note-text">Each lecture is followed by its seminar: weekly at the Faculty of Physics, in blocks at the Business School.</div>

<!--
**Say:** fourteen lectures, each with its seminar, then the project presentations. A seminar is about two hours, all of it in class: no homework, and no session needs a file from an earlier one.
(~1.5 min)
-->

---
hideInToc: true
---

# The Grade: One Project, Judged on Four **Aims**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Tool-agnosticism**

another tool, same number

</div>

<div class="card card-primary pad-compact">

## **Reproducibility**

someone else rebuilds it

</div>

<div class="card card-primary pad-compact">

## **Automation**

nothing done by hand

</div>

<div class="card card-primary pad-compact">

## **Data and files**

raw files kept, with source

</div>

</div>

<div class="note-text mt-md">Your own question and data. Seminars: not graded.</div>

<!--
**Say:** the whole grade is one individual project, on a question and data of the student's choice, developed through the course in a GitHub repository. No homework, no test. It is judged on the four aims as far as the lectures given have taken them.
**If asked:** seminars are not graded and attendance is not marked; the project's steps are done in them.
(~1.5 min)
-->

---
hideInToc: true
---

# What You Hand **In**, and When

<div class="card card-primary pad-compact table-compact mt-md">

| What | Where | When |
|--|--|--|
| the code and the data | your project on GitHub | [date] |
| a one-page report, in English | in the project | [date] |
| a 10–30 s video of the project | linked from it | [date] |
| a presentation | in class | [date] |

</div>

<!--
**Say:** the report, the video and the presentation all describe the one repository. Nothing is due outside class before that day. A first idea can be talked through at an early seminar.
**If asked:** AI tools are allowed; the author must understand the code and explain it, and each checked result goes into the project's `AI_USE.md`.
(~1.5 min)
-->

---
hideInToc: true
---

# Habits for This **Course**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Do**

- come to the seminars
- do each step yourself
- add to it weekly
- stuck 15 minutes: ask

</div>

<div class="card card-primary pad-compact">

## **Avoid**

- catching up late
- “it ran once” as proof

</div>

</div>

<!--
**Say:** a five-minute question in class saves an evening at home. Ask the lecturer, a neighbour, the documentation or an AI assistant, as long as you understand what comes back.
(~1 min)
-->

---
hideInToc: true
---

# Before the **Seminar**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **A laptop**

Windows, macOS or Linux, charged

</div>

<div class="card card-primary pad-compact">

## **Install rights**

university or work laptop: check you can install

</div>

<div class="card card-primary pad-compact">

## **Installed in class**

VS Code, Git, Miniforge, GitHub: Seminars 1, 3, 4, 5

</div>

</div>

<!--
**Say:** everything is installed in class; no programming experience is assumed. Today's seminar installs VS Code and its Hex Editor.
**Say:** now back to the file: today goes down to what it is made of, then back up to 24.7 °C.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Information in **Bits**

What a file is made of: switches, patterns, numbers, characters.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# A Switch Has Two **States**

<img class="fig fig-fill" src="/figures/viz_p01_switch.svg">

<div class="note-text">A bit (binary digit): one switch, 0 or 1.</div>

<!--
**Say:** every file and every number in a computer is rows of such switches. Off is written 0, on is written 1.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Patterns of One, Two and Three **Bulbs**

<div class="grid-3 gap-md mt-sm fig-fill">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_1.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_2.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_3.svg">

</div>

<!--
**Do:** three clicks: one bulb, 2 patterns; two bulbs, 4; three bulbs, 8.
**Ask:** before the third click: how many patterns with three bulbs?
**Say:** the third bulb is off for the four old patterns and on for the same four again.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Each Added Bit Doubles the Number of **Patterns**

<div class="note-text">How many bits number 31 days? And 51 041 rows?</div>

<Doublings src="p01_bits" :start="3" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 3 bits, 2 × 2 × 2 = 8 patterns, too few for the 31 days of a month. **Ask:** four bits? Drag to 4: 16, too few. Drag to 5: 32, enough, 1 pattern unused.
**Do:** press "51 041 rows", the rows of the file, and drag on; the room says when to stop. 15 bits: 32 768, too few. 16 bits: 65 536, enough, 14 495 unused. Reset: 3 bits.
**Say:** one more bit: every old pattern with the new bit off, and again with it on. To give each thing its own pattern, keep doubling until the count is reached.
(~3 min)
-->

---
hideInToc: true
---

# Repeated Doubling, Written as a **Power**

<FormulaSteps steps="
  2 \times 2 \times 2 = 8
  2^{3} = 8
  2^{8} = 256
  2^{k} \; \text{patterns}
" />

<div class="note-text mt-md">2<sup>k</sup>, read “two to the k”: k bits have 2<sup>k</sup> patterns.</div>

<!--
**Say:** the small raised number counts the twos that are multiplied. k is how many bits.
**If asked:** 2⁰ = 1: no switch, one pattern.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# A New Binary Place After the Last **Pattern**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p01_new_place_decimal.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_new_place_binary.svg">

</div>

<div class="note-text mt-sm">A new place is worth the number of patterns of the places to its right.</div>

<!--
**Say:** left, counting as we always do: one place writes ten numbers, 0 to 9; the next number, 10, needs a second place, and a 1 there is worth ten. Two places write a hundred, 0 to 99; the third is worth a hundred.
**Ask:** three bulbs write 0 to 7; what does 8 need?
**Do:** one click: the same with bulbs, the patterns of one, two and three bulbs in counting order. 8 needs a fourth bulb: 1000. It is worth 8 = 2³, the patterns of the three to its right.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Eight Bits Are One **Byte**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p01_place_values.svg">

<FormulaSteps steps="
  26 = 2 \times 10 + 6 \times 1
  26 = 16 + 10
  = 16 + 8 + 2
  \to 00011010
" />

</div>

<div class="note-text mt-sm">A place in the sum is 1, any other 0. A byte: 8 bits, 2⁸ = 256 patterns, the numbers 0 to 255.</div>

<!--
**Say:** eight places, each worth twice the place to its right, up to 2⁷ = 128. To read a byte, add the places whose bulb is on: 4 + 1 = 5, 64 + 1 = 65.
**Do:** three clicks, the other way round: 26, the days of July 2025 with a maximum, by tens (2 tens, 6 ones) and by twos. Take the largest place that fits: 26 − 16 = 10, then 10 − 8 = 2, then 2 − 2 = 0.
**Say:** last click, one digit under each place: 128 no, 64 no, 32 no, 16 yes, 8 yes, 4 no, 2 yes, 1 no: 00011010, 1 × 16 + 1 × 8 + 0 × 4 + 1 × 2 + 0 × 1.
**Say:** a file's size is counted in bytes: the Vilnius file has 6 119 696. The 16 bits that number its 51 041 rows are two bytes.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Eight Volunteers Show One **Byte**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Line up**

Cards 128 … 1; an arm up is 1.

</div>

<div class="card card-primary pad-compact">

## **2. Count**

0 to 5: `00000000` … `00000101`

</div>

<div class="card card-primary pad-compact">

## **3. Show 65**

`01000001` = 64 + 1

</div>

</div>

<div class="note-text mt-md">Expected: 5 as 00000101; 65 as 01000001.</div>

<!--
**Do:** eight volunteers stand in a row, each with an A4 card: 128, 64, 32, 16, 8, 4, 2, 1 from the room's left. Call the numbers 0 to 5, one every few seconds; then ask for 65 and let the row work it out. Write `01000001 = 65` on the board and leave it there.
**Ask:** the largest number this row can show? 255, every arm up.
**If asked:** with fewer than eight volunteers: four, cards 8 … 1, count 0 to 5, then 9.
(~5 min)
-->

---
hideInToc: true
class: demo
---

# Switch the Bits of One Byte and Read the **Number**

<div class="note-text">8, 16 and 32 bits: how many patterns each?</div>

<BitBulbs readouts="binary,decimal" class="fig-fill mt-sm" />

<!--
**Do:** the room predicts each press. Click the bulbs 4, 2 and 1: 7. Press "+1": 8, `00001000`, three bulbs out and the next one on. Click 16, 4, 2 and 1: 31, the days of July, `00011111`. Press "+1": 32, `00100000`. Press "16 bits": 65 536 patterns; press "32 bits": 4 294 967 296. Reset.
**Say:** a new bulb each time all those to its right are on. Sixteen more doublings between the last two counts.
(~3 min)
-->

---
hideInToc: true
---

# The Bits That Number the Days of a **Year**

<QuickCheck>
<template #task>

A leap year: 366 days. The fewest bits that give each day its own pattern.

</template>
<template #answer>

9 bits: 2⁸ = 256 too few, 2⁹ = 512 enough.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# Hexadecimal: One Digit for Four **Bits**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-snug table-compact">

| Decimal | Binary | Hex |
|--|--|--|
| 0 | 0000 | 0 |
| 1 | 0001 | 1 |
| 2 | 0010 | 2 |
| 3 | 0011 | 3 |
| 4 | 0100 | 4 |
| 5 | 0101 | 5 |
| 6 | 0110 | 6 |
| 7 | 0111 | 7 |

</div>

<div class="card card-primary pad-snug table-compact">

| Decimal | Binary | Hex |
|--|--|--|
| 8 | 1000 | 8 |
| 9 | 1001 | 9 |
| 10 | 1010 | A |
| 11 | 1011 | B |
| 12 | 1100 | C |
| 13 | 1101 | D |
| 14 | 1110 | E |
| 15 | 1111 | F |

</div>

</div>

<div class="note-text mt-sm"><code>0100 0001</code> is written <code>41</code>: 4 × 16 + 1 = 65.</div>

<!--
**Say:** sixteen digits, 0 to 9 and A to F. A byte is always two hex digits, the first worth sixteen times the second; every view of a file's bytes writes them so.
**Ask:** `1100`? C, which is 12.
(~1.5 min)
-->

---
hideInToc: true
---

# ASCII: a Number for Each **Character**

<div class="card card-primary pad-compact table-compact mt-md">

| Character | space | `"` | `,` | `0` | `2` | `4` | `A` | `H` | `L` |
|--|--|--|--|--|--|--|--|--|--|
| Number | 32 | 34 | 44 | 48 | 50 | 52 | 65 | 72 | 76 |
| Hex | 20 | 22 | 2C | 30 | 32 | 34 | 41 | 48 | 4C |

</div>

<div class="note-text mt-md">ASCII: 7 bits, the numbers 0 to 127. Above: the characters of one row of the Vilnius file.</div>

<!--
**Say:** a table agreed in 1963 turns numbers into characters. The character `2` is the number 50, not the number 2.
**Ask:** which character is the 65 on the board? A.
(~2 min)
-->

---
hideInToc: true
---

# Two Bytes of the File, Read with the ASCII **Table**

<QuickCheck>
<template #task>

Bytes 2 and 3 of the row are `4C 48`. Read them as characters.

</template>
<template #answer>

`L` (76) and `H` (72): the start of `LH000026730`.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# Unicode and UTF-8: the Letters Beyond **ASCII**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **Unicode: a number for every character**

| Character | Code point |
|--|--|
| `A` | U+0041 |
| `Š` | U+0160 |
| `°` | U+00B0 |

</div>

<div class="card card-primary pad-compact table-compact">

## **UTF-8: the bytes of a code point**

| Character | Bytes |
|--|--|
| `A` | `41` |
| `Š` | `C5 A0` |
| `°` | `C2 B0` |

</div>

</div>

<div class="note-text mt-md">A character encoding: the table from characters to bytes.</div>

<!--
**Say:** ASCII has no Š. Unicode numbers every letter of every script: its number is the code point, written U+ and four hex digits. UTF-8 writes the ASCII characters in one byte, as before, and the others in two to four.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Vilnius and Šiauliai as **Bytes**

<div class="note-text"><code>Vilnius</code>: 7 characters, 7 bytes. <code>Šiauliai</code>: 8 characters, 9 bytes.</div>

<TextBytes text="Vilnius" class="fig-fill mt-sm" />

<!--
**Do:** opening state `Vilnius`: `56 69 6C 6E 69 75 73`, 7 characters, 7 bytes. Press "Šiauliai": `C5 A0 69 61 75 6C 69 61 69`, 8 characters, 9 bytes, `Š` over two byte cells. Press "Windows-1257": the first two bytes show `Å` and a no-break space, 9 characters. Press "UTF-8". Reset.
**Say:** the bytes did not change, the table did.
(~3 min)
-->

---
hideInToc: true
---

# Bytes Read by the Wrong **Table**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **UTF-8 bytes, read as Windows-1257**

| Written | Shown |
|--|--|
| `Šiauliai` | `Å iauliai` |
| `°C` | `Ā°C` |

</div>

<div class="card card-primary pad-compact table-compact">

## **NOAA's station list: ASCII only**

| Line | Station |
|--|--|
| 41 641 | `SIAULIAI` |
| 41 642 | `PANEVEZYS` |
| 41 657 | `VARENA` |

</div>

</div>

<div class="note-text mt-md">The bytes are right; the file is opened again with the right table. NOAA's list: 133 041 lines, no byte above 7F.</div>

<!--
**Say:** a file does not say which table wrote it. NOAA avoids the question and loses the letters.
**If asked:** Windows-1257 is the one-byte table for the Baltic languages; in it Š is `D0`.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# One Line of the File, Byte by **Byte**

<div class="note-text">The characters <code>204</code> are the bytes <code>32 30 34</code>. That they mean 20.4 °C is not in the file.</div>

<TextBytes mode="line" src="p01_lines" line="1915-07-31" :mark="[83, 89]" checksum-label="checksum (the last byte of the sum)" class="fig-fill mt-sm" />

<!--
**Say:** 123 characters and the line end, 124 bytes; the `TMAX` field `"  204"` is `22 20 20 32 30 34 22`.
**Say:** a checksum is one number computed from all the bytes of a file. Here the bytes are added, the line end too: 5847, hex `16 D7`. Its last byte is kept: `D7`, which is 13 × 16 + 7 = 215.
**Do:** press "204 → 205": the sum is 5848, hex `16 D8`, and the checksum goes from 215 to 216. Reset.
**Say:** a file is bytes, plus a rule kept somewhere else. The rest of today is that rule.
**If asked:** the last cell, `0A`, is the line end: a byte of the file like any other, so it is in the sum.
(~3 min)
-->

---
class: fill
hideInToc: true
---

# Mariner 4: Coloured by Hand from 40 000 **Numbers**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/photo_p01_mariner4_hand_coloured.jpg">

<div class="card card-primary pad-compact">

14–15 July 1965

200 × 200 = 40 000 numbers per picture

A key from each number to a pastel shade

</div>

</div>

<div class="note-text">Photo: NASA/JPL-Caltech/Dan Goods.</div>

<!--
**Say:** Mariner 4 flew past Mars and sent 21 pictures and part of a 22nd as numbers. The numbers arrived before the computer could draw them; Richard Grumm's team at JPL printed them on strips and coloured them by the key.
**If asked:** sources: NASA's NSSDC page of Mariner 4; Scientific American, "First View of Mars Was a Paint-by-Numbers"; Caltech magazine, "A Planet Painted by Hand".
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Mariner 4's Numbers, Coloured by a **Key**

<div class="note-text">Numbers read from NASA's digital copy of the first picture (PIA14032): 0 to 63, dark high.</div>

<MarinerKey src="p01_mariner4" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 625 numbers, no key. **Ask:** what is in the picture? Press "1965 key": six crayons, 9 numbers each, 0 to 9 left uncoloured; the bright edge of Mars and dark space. Press "wrong key": the same numbers, the crayons reversed, a negative. Drag the band width to 1: only 63 to 58 coloured. Press "50 × 50". Reset.
**Say:** only the key was changed. It is not in the numbers: in 1965 it was a sheet of paper beside them.
**If asked:** the camera's own numbers are archived at NASA, not handed out; these are read from NASA's digital copy, its greys written as 0 to 63. The 1965 key listed its bands in the camera's own numbers, 50–45 down to 25–20.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# Reading a File by Its **Rule**

Units, blanks and flags: what the bytes do not say.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# One Row of July 2025, Field by **Field**

```text
"LH000026730","2025-07-02","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  273",",,S","  126",",,S","  208","H,,S"
```

<div class="card card-primary pad-compact table-compact mt-sm">

| Column | In the row |
|--|--|
| `DATE` | `2025-07-02` |
| `PRCP`, `SNWD` | empty |
| `TMAX` | `  273` |
| `TMAX_ATTRIBUTES` | `,,S` |
| `TMIN` | `  126` |
| `TAVG` | `  208` |

</div>

<div class="note-text mt-sm">CSV: one row (here a day) per line; a column is the same field of every row, named on line 1.</div>

<!--
**Say:** line 50 989 of the file. The first six fields, station to name, are the same on every row.
**Ask:** how warm was it that day? Collect "273" and "27.3" without settling it.
(~1.5 min)
-->

---
hideInToc: true
---

# The Unit of `TMAX` Is Written in NOAA's **Readme**

<div class="card card-primary pad-compact mt-md">

```text
TMAX = Maximum temperature (tenths of degrees C)
```

</div>

<FormulaSteps class="mt-md" steps="
  273 \div 10 = 27.3 \text{ °C}
" />

<div class="note-text mt-md">As °C, 170 to 282 is above boiling; as tenths, 17.0 to 28.2 °C. Unit: what one step is worth.</div>

<!--
**Say:** the rule lives at another address than the file: NOAA's readme, section III. The values confirm it: no afternoon in Vilnius reaches 170 °C.
**If asked:** tenths let NOAA store whole numbers.
**If asked:** the rule is in two places: the units and the flag letters in section III of `readme.txt`, written for another layout of the same record; the order of the three flags in the PDF of the file's own folder, section B.
(~2.5 min)
-->

---
hideInToc: true
---

# A Blank Marks a Day Not **Measured**

```text
…,"VILNIUS, LH",,,,,,,"  127",",,S","  235","H,,S"
```

<div class="card card-primary pad-compact table-compact mt-sm">

| File | “Unknown” is written |
|--|--|
| This file | an empty field |
| NOAA's fixed-width form | `-9999` |
| Other files | `NA`, `-999` |

</div>

<div class="note-text mt-sm">The row of 3 July 2025: TMAX empty. No maximum on 3, 9, 10, 14 and 30 July. A mark: how a file writes “unknown”.</div>

<!--
**Say:** between two commas there is nothing: that is the mark. Every file has one; it is the first thing to look for.
(~2 min)
-->

---
hideInToc: true
---

# 26 of 31 Days, Written as a **Share**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p01_share_days.svg">

<FormulaSteps steps="
  26 \div 31
  = \frac{26}{31}
  \approx 0.84
  = 84\%
" />

</div>

<div class="note-text mt-sm">A share: the part divided by the whole. 26 over 31 is 26 ÷ 31. ≈ is read “is about”: 0.8387… rounded.</div>

<!--
**Say:** the bar is ÷ with the two numbers where its dots were: the part on top, the whole underneath; read "26 over 31". A share always lies between 0 and 1; 84% is 84 of every 100.
**Ask:** the share of days without a maximum? 5 ÷ 31 ≈ 0.16.
(~2.5 min)
-->

---
class: fill
hideInToc: true
---

# The Mean of Four Days, by **Hand**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p01_mean_four.svg">

<FormulaSteps steps="
  218 + 273 = 491
  491 + 229 = 720
  720 + 219 = 939
  \frac{939}{4} = 234.75
  \frac{234.75}{10} \approx 23.5 \text{ °C}
" />

</div>

<div class="note-text mt-sm">1 to 5 July 2025, day 3 blank. Add the values, divide by how many there are, then by 10 for °C.</div>

<!--
**Say:** the mean is the level all bars would have if they shared their heights evenly. It must lie between the smallest and the largest, 218 and 273. 23.475 is written 23.5, to one decimal.
**Ask:** why 4 and not 5? Divided by 5 it gives 187.8, which is 18.8 °C.
(~2 min)
-->

---
hideInToc: true
---

# The Mean Daily Maximum of July 2025, Step by **Step**

<FormulaSteps steps="
  218 + 273 + … + 170 = 6428
  \frac{6428}{26} \approx 247.2
  \frac{247.2}{10} \approx 24.7 \text{ °C}
" />

<div class="note-text mt-md">26 values, in tenths of °C.</div>

<!--
**Say:** the same three steps on the whole month. Two of them are choices the file does not make for us: the 26 and the 10.
**If asked:** 6428 ÷ 26 = 247.23….
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean with Each Step Left **Out**

<div class="note-text">Sum 6428, in tenths of °C, from 26 of 31 days.</div>

<TwoAnswers src="p01_july2025" class="fig-fill mt-sm" />

<!--
**Do:** opening state 24.7 °C; the room says each number before the press. "then by 10": press "no": 247.2. Press "yes". Press "all 31 days": the five blank days stand at 0 and the line drops to 20.7 °C. Press "no": 207.4. Reset: 24.7 °C.
**Say:** four numbers from one file, and nothing in the file says which is right.
(~3 min)
-->

---
hideInToc: true
---

# What Each Reading of the File Gives for the **Mean**

<div class="card card-primary pad-compact table-compact mt-md">

| Divided by 10 | Blank days | Mean |
|--|--|--|
| yes | left out | **24.7 °C** |
| yes | counted as 0 | 20.7 °C |
| no | left out | 247.2 |
| no | counted as 0 | 207.4 |

</div>

<div class="note-text mt-md">With the column <code>TAVG</code> taken for <code>TMAX</code>: 18.9 °C.</div>

<!--
**Say:** 247.2 and 207.4 are caught at a glance. 20.7 and 18.9 look like July in Vilnius: only the count of days and the name of the column catch them.
(~1 min)
-->

---
hideInToc: true
---

# The Three Flags After Each **Value**

<div class="card card-primary pad-compact table-compact mt-sm">

| Attributes | Measurement | Quality | Source |
|--|--|--|--|
| `,,S` of `TMAX` | empty | empty | `S` |
| `H,,S` of `TAVG` | `H` | empty | `S` |

</div>

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| Quality flag | Maxima |
|--|--|
| empty (passed) | 42 439 |
| `I` | 210 |
| `D` | 62 |
| `N` | 6 |
| `X` | 2 |

</div>

<div class="card card-primary pad-compact table-compact">

| Source flag | Maxima |
|--|--|
| `r` | 26 989 |
| `E` | 11 675 |
| `S` | 4 055 |

</div>

</div>

<div class="note-text mt-sm">The quality flag: the second place. Empty: the value passed NOAA's checks.</div>

<!--
**Say:** three places, separated by commas, each may be empty. A flag is found by its place between the commas, never by counting characters: `,,S` has 3 characters, `H,,S` has 4.
**If asked:** `I` failed the internal consistency check, `D` the duplicate check, `N` the naught check, `X` the bounds check; `r` is the All-Russian institute's archive, `E` the European Climate Assessment, `S` the Global Summary of the Day; `H` on a mean says it is the average of hourly values. No maximum in this file has a measurement flag; 11 635 daily means have `H`.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Two Maxima That Failed the Bounds **Check**

<div class="note-text">10 July 1904: <code>TMAX</code> <code> 1680</code>, flags <code>,X,E</code>: 168.0 °C. 27 August 1911: <code> 1980</code>, <code>,X,E</code>.</div>

<TwoAnswers src="p01_flagged_months" flags class="fig-fill mt-sm" />

<!--
**Say:** NOAA does not delete a doubtful value; it marks it, with an X in the second place, and leaves the choice to the reader.
**Do:** opening state July 1904, every value in: 23.9 °C from 31 days. **Ask:** a believable July? July 2025 gave 24.7. Press "left out": 19.1 °C from 30 days. Press "August 1911": 23.0 °C from 29 days. Press "left in": 28.8 °C from 30. Reset.
**Say:** one day in 31 moved the mean from 19.1 to 23.9 °C, and 23.9 looks like a July: only the X catches it.
**If asked:** 19.1 °C is ordinary for those years: with flagged values left out, the July means of 1900 to 1913 run from 18.5 °C (1902) to 24.3 °C (1901). The minima of the two days were 11.0 and 15.5 °C. What was meant is not known. The highest maximum without a flag is 35.4 °C, 13 July 1959.
(~3 min)
-->

---
hideInToc: true
---

# The Share of Maxima with a Quality **Flag**

<QuickCheck>
<template #task>

280 of the 42 719 maxima carry a quality flag. Give the share.

</template>
<template #answer>

280 ÷ 42 719 ≈ 0.0066, 0.66%: 1 value in 153.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# Kinds of **Variables**

<div class="card card-primary pad-compact table-compact mt-md">

| Kind | In this file | A mean? |
|--|--|--|
| continuous | `TMAX`, 20.4 °C | yes |
| discrete (a count) | days measured, 26 | yes |
| nominal (a label) | `STATION`, source flag | no: counted |
| a time | `DATE` | no: put in order |

</div>

<div class="note-text mt-md">A variable: what one column records. <code>LH000026730</code> is a label, not a number.</div>

<!--
**Ask:** which kind is a postcode? A label: its digits are not a quantity.
**Say:** the kind decides which summary and which picture make sense.
**If asked:** a ranked kind, such as a grade, is called ordinal; this file has none.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# An LLM Continues a **Text**

<img class="fig fig-fill" src="/figures/viz_p01_next_piece.svg">

<div class="note-text">A large language model (LLM): next-piece prediction, learned from a very large text. The prompt: the text it is given.</div>

<!--
**Say:** it writes one piece at a time, each chosen as a likely continuation of everything before it; the piece is added to the text and the model is asked again.
(~2 min)
-->

---
hideInToc: true
---

# How an Answer About a File Is **Made**

<div class="card card-primary pad-compact table-compact mt-md">

| The tool | It used | Seen in | Ask for |
|--|--|--|--|
| answered from memory | none of the file | 1 run, no file given | – |
| read pasted lines | those lines only | not tried | the rows read |
| ran code | the whole file | 6 runs, the file given | the code |

</div>

<!--
**Say:** which of the three happened is the first thing to find out. On 21 December 2026 Claude, told to answer as a chat assistant, was given this file in six new sessions: all six ran code on the whole file, so the arithmetic was Python's. On 22 December one session was asked about two other temperature records with no file: it answered from memory. Pasted lines were not tried.
(~1.5 min)
-->

---
hideInToc: true
---

# What Three LLM **Runs** Did with This **File**

<div class="card card-primary pad-compact mt-md">

| Seen | Asked | Answer |
|--|--|--|
| no file given | how much two published temperature records differ in 2024; no file given | numbers from memory, no code |
| three runs, three counts | “Plot the distribution of the daily maximum temperature”; this file, three runs | 42 439 maxima: none flagged<br>42 717, same model: `X` left out<br>42 661, smaller model: own rules |
| a check read from the wrong place | the mean maximum of July 2025; this file | “none of the recorded values carries a quality flag”: true, but read from the wrong place |

</div>

<div class="note-text mt-md">Runs of 21 and 22 December 2026. The file has 42 719 maxima.</div>

<!--
**Say:** each row is what was seen on 21 or 22 December 2026, not a rule about every model. First: one session, no file given; it said itself that the numbers were from memory. With the two files given, three sessions read them.
**Say:** second: one question, three new sessions, three rules for what to leave out. The first two are one model, and they already differ: every flagged value left out, or only the two marked `X`. The third is a smaller model; its rule: a maximum below the day's minimum, or outside −40 to 40 °C.
**Say:** third: one run of three, the smaller model's. The sentence happens to be true, 0 of 26 are flagged, but it was read from the first place, which is empty for all 42 719 maxima, instead of the second. So it checked nothing.
(~2 min)
-->

---
hideInToc: true
---

# The Same Question, Written as a **Specification**

<div class="card card-primary pad-compact">

## **As asked**

```text
What was the mean maximum temperature in July 2025?
```

</div>

<div v-click class="card card-primary pad-compact mt-sm">

## **As a specification**

```text
LH000026730.csv, NOAA GHCN-Daily: one row per day.
TMAX is in tenths of °C; an empty TMAX was not measured.
The second comma-separated field of TMAX_ATTRIBUTES is a quality flag (empty = passed).
Mean TMAX of July 2025 in °C, flagged and empty values left out.
Report the days used, the days left out, and the code.
```

</div>

<div class="note-text mt-sm">A specification: the question with the rule of the file written into it.</div>

<!--
**Say:** the second prompt is the rule of the file, written down. Whatever the first leaves open, the model fills with what is likely in general.
**Ask:** which three facts of the last half hour are in it? The unit, the mark, the quality flag.
(~2.5 min)
-->

---
hideInToc: true
---

# The Machine's Mean Beside the Hand **Mean**

<MachineCheck
  asked="What was the mean maximum temperature in July 2025?"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="24.7 °C, from 26 of 31 days, 0 flagged"
  machine="24.7 °C in all three, from 26 days; the 5 blank days named and left out"
/>

<!--
**Do:** read the machine's row aloud before the hand's.
**Ask:** which of the numbers of the table of four readings is this? 24.7: the tenths and the blanks were both handled.
**Say:** all three runs used code on the whole file, divided by 10 and left the five blank days out. Two, of one model, said nothing about quality flags; the third, a smaller model, checked them, at the wrong place. The full prompts, code and answers are written down with the date.
(~3.5 min)
-->

---
hideInToc: true
---

# The Checks of the Machine's **Number**

<MachineCheck part="check"
  verify="the days used; the quality flag, second place"
  validate="15–35 °C for July; 26 days for a month of 31">

| Kind | Check | By hand | The machine |
|--|--|--|--|
| verification | days used | 26 of 31 | 26 of 31, three |
| verification | quality flag, second place | 0 of 26 | 2 unchecked, 1 read the first place |
| validation | July afternoon, 15–35 °C | 24.7 °C | 24.7 °C, three of three |
| validation | 26 days for a month of 31 | 5 blank | 5 blank, named and left out, three |
| | as a specification | 24.7 °C | 24.72 °C, three of three |

</MachineCheck>

<div class="note-text mt-sm">A machine check: the number by hand, the machine's number, and the check that tells them apart.</div>

<!--
**Say:** two kinds of check. Verification sets the result against its specification: were the steps done as written? The specification is ours, the rule of the file from two slides back, whether or not the machine was given it. The days were counted, 26; the flag has its place, the second.
**Say:** validation sets the specification against the question: is the mean of 26 measured days the mean maximum of the month, and is 24.7 °C possible for July afternoons in Vilnius? The fourth row is open: nobody has said how far five blank days can move it.
**If asked:** why is the range validation, if it catches tenths read as degrees? The range is in no file: it is what is known of July here. A check is named by what the number is compared with, not by the mistake it catches.
**Say:** here the tool was right, and the checks are how we know. One run read the quality flag from the first place, which is empty for every maximum of this file: a step done wrong that the number did not show.
**Say:** asked as a specification, all three reported 26 days used, 5 left out, 0 flagged, the flag read at the second place.
(~4 min)
-->

---
hideInToc: true
---

# The Course's Rules for **LLMs**

<div class="card card-primary pad-compact table-compact mt-md">

| Rule | In practice |
|--|--|
| use them | seminars and project |
| say where | `AI_USE.md`: predicted, verified, validated |
| you answer for it | any number, any line |
| the method | the code, never chat |
| keep out | personal data, grades, keys |

</div>

<div class="note-text mt-md"><code>AI_USE.md</code>: a file of the project; one entry per result, the tool named first.</div>

<!--
**Say:** `AI_USE.md` is read for its checks, not for how little the tool was used. A result its author cannot explain does not count. Free tools are enough; a key or a password is never committed.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The Parts of a **Result**

Where a file came from, what may be done with it, what goes with a number.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: cern
---

# What CERN Open Data Record 328 **Carries**

<div class="card card-primary pad-compact table-compact mt-sm">

| A record carries | Record 328 | The Vilnius file |
|--|--|--|
| title | ATLAS Higgs challenge, 2014 | GHCN-Daily `LH000026730` |
| identifier | DOI `10.7483/OPENDATA.ATLAS.ZBP2.M5T8` | DOI `10.7289/V5D21VHZ` |
| licence | CC0 | none named, not CC0 |
| file | 65 630 848 bytes | 6 119 696 bytes |
| checksum | `adler32:e4717bbe` | none given |
| description | on its page | at two other addresses |

</div>

<div class="note-text mt-sm">Provenance: where a file came from. DOI: an identifier that stays valid. opendata.cern.ch/record/328</div>

<!--
**Say:** read the record before the data. A DOI keeps working when the portal moves. The checksum is the number of the line read byte by byte, made by a better rule: it says whether my copy is the file the record means; the file downloaded on 17 December 2026 gives `e4717bbe`.
**If Part 1 was not given:** a checksum is one number computed from all the bytes of a file.
**If asked:** the record's full title is "Dataset from the ATLAS Higgs Boson Machine Learning Challenge 2014"; the Vilnius file's DOI names the whole data set, not this station.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Checksums of One Line of Record **328**

<div class="note-text">Line 2 of the file, EventId 100000. The record's <code>adler32:e4717bbe</code> covers all 65 630 848 bytes.</div>

<TextBytes mode="line" src="p01_record328" line="line2" digest="adler32,sha256" checksum-label="its last byte, hex" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 235 bytes, adler32 `1d042e11`. Press "138.47 → 138.48": one byte, `37` to `38`; adler32 `1de32e12`, and 61 of the 64 hex digits of SHA-256 change. Reset.
**Say:** adler32 is quick and the record's own; SHA-256 is the one to trust when a copy must be the file. A copy that gives `e4717bbe` for the whole download is the file the record names.
(~2.5 min)
-->

---
hideInToc: true
---

# Open-Data **Licences**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **CC0, public domain**

No conditions (record 328).

</div>

<div class="card card-primary pad-compact">

## **CC BY**

Credit the source.

</div>

<div class="card card-primary pad-compact">

## **CC BY-SA, ODbL**

Derivatives stay open.

</div>

<div class="card card-primary pad-compact">

## **No licence named, not CC0**

Maker's terms: Vilnius asks a citation.

</div>

</div>

<div class="note-text mt-md">Licence: what may be done with a file.</div>

<!--
**Say:** the licence is checked before a file, or a table made from it, is put online, the project's repository included.
**If asked:** NOAA's record asks for the citation "Menne et al. (2012), doi:10.7289/V5D21VHZ" with the access date and says "In most cases, electronic downloads of the data are free."; it names no licence and is not CC0. Record 328 is CC0 and still asks that its DOI be cited.
(~1.5 min)
-->

---
hideInToc: true
---

# Record 328 Writes −999.0 Where a Column Is **Undefined**

```text
EventId,DER_mass_MMC,DER_deltaeta_jet_jet,PRI_jet_num
100000,138.47,0.91,2
100001,160.937,-999.0,1
100002,-999.0,-999.0,1
```

<div class="note-text mt-md"><code>DER_deltaeta_jet_jet</code>, the separation of two jets: −999.0 on 580 253 of 818 238 rows, a share of 0.71.</div>

<!--
**Say:** 4 of the 35 columns of simulated ATLAS collisions. The Vilnius file leaves a field empty when nothing was measured. This file writes a number, and for another reason: a collision with one jet has no separation between two. A mean with the marks in it would be mostly marks.
**If asked:** the record's page calls ten columns "undefined" and does not write −999.0; the number is in the challenge's documentation, record 329: "their value is −999.0, which is outside the normal range of all variables".
(~2 min)
-->

---
hideInToc: true
---

# A Mean with the Mark Read as a **Number**

<QuickCheck>
<template #task>

`DER_mass_MMC`: 138.47, 160.937, −999.0. The mean without the mark, and with it read as a number.

</template>
<template #answer>

299.407 ÷ 2 ≈ 149.7; (299.407 − 999.0) ÷ 3 ≈ −233.2.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
class: fill
hideInToc: true
---

# How Far Five Blank Days Can Move the **Mean**

<div class="grid-side gap-md mt-sm fig-fill">

<div>
<img v-if="$clicks < 2" class="fig fig-fill" src="/figures/viz_p01_blank_days_170.svg">
<img v-else class="fig fig-fill" src="/figures/viz_p01_blank_days_282.svg">
</div>

<FormulaSteps steps="
  \frac{6428 + 850}{31} \approx 234.8
  \frac{234.8}{10} \approx 23.5 \text{ °C}
  \frac{6428 + 1410}{31} \approx 252.8
  \frac{252.8}{10} \approx 25.3 \text{ °C}
" />

</div>

<div class="note-text mt-sm">Five days at 17.0 °C, the month's lowest maximum: 5 × 170 = 850. At 28.2 °C, its highest: 5 × 282 = 1410.</div>

<!--
**Say:** nobody knows the five maxima. Suppose none was colder than the coldest measured day or warmer than the warmest: then the mean of all 31 days lies between these two numbers.
**If asked:** it is an "if": a blank day may have been colder than 17.0 °C.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Mean as the Blank Days Take Each **Value**

<div class="note-text">Mean of 31 days: 23.5 °C at 17.0, 25.3 °C at 28.2.</div>

<TwoAnswers src="p01_july2025" blanks class="fig-fill mt-sm" />

<!--
**Do:** opening state 17.0 °C: 6428 + 5 × 170 = 7278, 23.5 °C. Press the stop 28.2 under the slider: 7838, 25.3 °C. Press the stop 24.7: 7663, 24.7 °C, the mean of the 26 measured days. Reset.
**Say:** whatever the five days were, inside the month's own range, the mean stays between 23.5 and 25.3 °C.
**If asked:** the range is not even on both sides of 24.7 (1.2 below, 0.6 above), because 17.0 is further from 24.7 than 28.2 is.
(~3 min)
-->

---
hideInToc: true
---

# What Goes with the **Number** 24.7 °C

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **The number**

24.7 °C

</div>

<div class="card card-primary pad-compact">

## **How far off it could be**

23.5 to 25.3 °C, as the blank days allow

</div>

<div class="card card-primary pad-compact">

## **How it was made**

`LH000026730.csv`, 17 December 2026; ÷ 10; 26 days

</div>

</div>

<div class="note-text mt-md">A result: a number, and these two.</div>

<!--
**Say:** the board's answers from the first minutes go into the third card. With the third card another person gets 24.7 again; with the second they know how far to trust it.
**Say:** the second card closes the validation left open at the machine check: 26 measured days stand for the month to within 23.5 to 25.3 °C, if no blank day lay outside the month's own range.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# ATLAS and CMS Measure One Mass **Independently**

<img class="fig fig-fill" src="/figures/viz_p01_two_masses.svg">

<div class="note-text">2012: two detectors, two teams, two sets of code. A bar: mass minus and plus that part. GeV: a unit of mass.</div>

<!--
**Say:** July 2012: two results, each a number and how far off it could be, in GeV, the unit used for the mass of particles. Two detectors, two teams of about 2900 authors each, two sets of code at one collider: a second answer, made without looking at the first.
**Say:** each paper names two parts. One comes from how many collisions were counted, and more data make it smaller; the other from the method, such as the detector's energy scale. They stand side by side, as printed: nothing is added up.
**Ask:** 0.7 GeV apart: do the two disagree? The bars overlap: ATLAS's begin at 125.6, CMS's end at 125.7 and 125.8. So these numbers do not show a disagreement; the rule that decides it is part of the uncertainty of a measurement. A bar is not a wall: the true mass may lie outside it.
**If asked:** ATLAS 126.0 ± 0.4 (stat) ± 0.4 (sys) GeV, Phys. Lett. B 716 (2012) 1–29; CMS 125.3 ± 0.4 (stat.) ± 0.5 (syst.) GeV, Phys. Lett. B 716 (2012) 30–61; both submitted on 31 July 2012. In 2015 the two together gave 125.09 ± 0.21 ± 0.11 GeV (Phys. Rev. Lett. 114, 191803), 0.9 below the ATLAS number of 2012: outside both of its bars.
(~2.5 min)
-->

---
hideInToc: true
---

# The Result for **July** 2025 and How It Was **Made**

<div class="card card-primary pad-compact mt-sm">

## **24.7 °C**

26 of 31 days, none flagged; 23.5 to 25.3 °C as the blank days allow.

```text
TMAX ÷ 10, blanks left out, LH000026730.csv fetched 17 December 2026
```

</div>

<TextBytes text="24.7" static class="mt-md" />

<!--
**Ask:** the opening question again: what must be known so that two people get the same number? The unit, the mark, the flags, the file and its date.
**Say:** written into a file, the result is characters and bytes again: `32 34 2E 37`. With "26 of 31" beside it a reader can tell 24.7 from 20.7.
**Say:** a number is text in a file and bits in a machine; how a machine holds 24.7 in its bits is the course's next step.
(~3 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Data | follow a proton to a collision; say which layers see which particle and what is kept |
| Project | say what is graded, what is handed in and when |
| Bits | read a byte; count 2<sup>k</sup> patterns; read bytes as text |
| Rule | find unit, mark, flags; take a mean, a share; verify and validate a machine's number |
| Result | read a record; name a licence; say what goes with a number |

</div>

<!--
(~1 min)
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

# `A` and `a` Differ in One **Bit**

<BitBulbs static :start="65" readouts="binary,decimal,hex,character" class="mt-md" />

<BitBulbs static :start="97" :accent="32" readouts="binary,decimal,hex,character" class="mt-md" />

<div class="note-text mt-md">The room's byte, read as a character; one more bulb, 32, makes the small letter.</div>

---
hideInToc: true
---

# How UTF-8 Packs a Code **Point**

```text {1|2|3|4|5}
Š = U+0160 = 1 0110 0000
as 11 bits:  00101 100000
pattern:     110xxxxx 10xxxxxx
filled:      11000101 10100000
hex:         C5 A0
```

<div class="note-text mt-md">Two bytes: the first starts 110, the second 10, so a reader knows where a character begins.</div>

---
hideInToc: true
---

# The Same Record in NOAA's Fixed-Width **Form**

```text
LH000026730202507TMAX  218  S  273  S-9999     229  S  219  S  278  S ...
```

<div class="note-text mt-md">One line per month and element, 31 values of 8 characters each: <code>-9999</code> for a day without a value. pub/data/ghcn/daily/all/LH000026730.dly</div>

---
hideInToc: true
---

# The Five Blank Days, Read from Another **Column**

<div class="card card-primary pad-compact table-compact mt-md">

| July 2025 | 3 | 9 | 10 | 14 | 30 |
|--|--|--|--|--|--|
| `TAVG` (°C) | 23.5 | 16.0 | 15.9 | 18.9 | 16.9 |

</div>

<div class="note-text mt-md">TAVG on the five blank days: 18.2 °C; on the other 26: 19.0 °C. The blank days were cooler: 24.7 °C is more likely too high than too low.</div>

---
hideInToc: true
---

# Line Ends: One Byte or **Two**

<div class="card card-primary pad-compact table-compact mt-md">

| Line end | Bytes of the 1915 line | Sum | Last byte |
|--|--|--|--|
| `0A` (this file) | 124 | 5847 | `D7` = 215 |
| `0D 0A` (often on Windows) | 125 | 5860 | `E4` = 228 |

</div>

<div class="note-text mt-md">This file ends each of its 51 042 lines with <code>0A</code> and holds no <code>0D</code>.</div>

---
hideInToc: true
---

# Decimal Point and Decimal **Comma**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **English**

`1915-07-31,20.4`

</div>

<div class="card card-primary pad-compact">

## **Lithuanian**

`1915-07-31;20,4`

</div>

<div class="card card-primary pad-compact">

## **This file**

`"1915-07-31",…,"  204"`

</div>

</div>

<div class="note-text mt-md">A file does not say which sign it uses.</div>

<!--
**Say:** with a decimal comma the comma cannot separate the fields, so `;` does. NOAA's tenths need neither sign. A spreadsheet decides from the computer's region settings.
-->

---
hideInToc: true
---

# The Bits of One Mariner 4 **Picture**

<FormulaSteps steps="
  2^{6} = 64 \; \text{shades}
  40\,000 \times 6 = 240\,000 \; \text{bits}
  \frac{240\,000 \times 3}{25} = 28\,800 \; \text{s} = 8 \; \text{h}
" />

<div class="note-text mt-md">6 bits per value; sent at 8⅓ = 25 ÷ 3 bits per second (NASA NSSDC). Sources disagree on the hours per picture.</div>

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
  question="How many patterns do 10 bits have?"
  :options="['20', '100', '512', '1024']"
  :correct="3"
  explanation="Ten doublings: 2¹⁰ = 1024."
/>

---
hideInToc: true
---

<MCQ
  question="The row of 31 July 1915 holds `204` for `TMAX`. What says that this is 20.4 °C?"
  :options="['The file\'s first line', 'NOAA\'s readme, which gives TMAX in tenths of °C', 'The three flags after the value', 'The file\'s name']"
  :correct="1"
  explanation="The unit is not in the file: section III of NOAA's readme gives TMAX in tenths of degrees C."
/>

---
hideInToc: true
---

<MCQ
  question="July 2025 has `TMAX` on 26 of 31 days, and the values add up to 6428. Which is the mean daily maximum?"
  :options="['247.2 °C', '207.4 °C', '24.7 °C', '20.7 °C']"
  :correct="2"
  explanation="6428 ÷ 26 ÷ 10 ≈ 24.7 °C; 20.7 counts the five blank days as 0."
/>

---
hideInToc: true
---

<MCQ
  question="An editor shows `Å iauliai` where `Šiauliai` was written. What happened?"
  :options="['The file was damaged in the download', 'The letter was typed wrongly', 'The bytes are right and were read by another table than the one that wrote them', 'The font lacks the letter']"
  :correct="2"
  explanation="C5 A0 is Š in UTF-8; read by Windows-1257 the two bytes are Å and a no-break space."
/>

---
hideInToc: true
---

<MCQ
  question="A chat tool answers `24.7 °C` to the question as asked. Which says most about whether it read the file correctly?"
  :options="['The number of decimals', 'The same answer when asked again', 'The number of days it used, and its code', 'How sure the reply sounds']"
  :correct="2"
  explanation="The days used (26 of 31) and the code show which reading of the file it took."
/>

---
hideInToc: true
---

<MCQ
  question="You come to every lecture but skip the seminars because you know the ideas already. What does that cost?"
  :options="['Marks for attendance, taken off for each missed seminar', 'Nothing: the seminars repeat the lectures', 'Practice in what the project is graded on', 'A test at the end of the course']"
  :correct="2"
  explanation="Seminars are not graded and attendance is not marked; the project is graded on the four aims, which are learned by doing them in the seminars."
/>
