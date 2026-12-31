---
layout: default
class: s2-bleed
hideInToc: true
---

<S2Cover :lecture="3" title="The Command Line" data="log" />

<!--
Look proposal (branch r27-s2). Lecture 3, slide 1, rebuilt. Behind the title: the first twelve lines of the log, from the lecture's data file.
-->

---
class: s2-bleed
hideInToc: true
---

# The Web Server Log of NASA Kennedy Space Center, July 1995

<S2WebScene fallback="/figures/photo_s2_web_still.png" />

<div class="s2-shade"></div>

<div class="s2-over"><div class="s2-num">1 891 714<span class="unit">requests, one line each</span></div></div>

<div class="s2-cap">A browser asks, the server answers and writes one line.</div>

<div class="s2-credit">Log: Internet Traffic Archive, ita.ee.lbl.gov</div>

<!--
Lecture 3, slide 3, rebuilt. The data card's rows (who made it, licence, columns, the mark for an unknown size) move to this note and to the next slide, which reads one line field by field.
**Say:** every request the web server answered from 1 July 00:00:01 to 28 July 13:32:25, collected by Jim Dumoulin, Kennedy Space Center. "The traces may be freely redistributed." 205 242 368 bytes.
Needs WebGL2; without it the still of the same scene.
(~3 min)
-->

---
class: s2-foot
hideInToc: true
---

# The Busiest Hour in the Log of July 1995

<div class="s2-num">14 926<span class="unit">requests in one hour</span></div>

<S2HourBars />

<!--
Lecture 3, slide 4, rebuilt. The 662 bars are the hours of the file; the pointer reads any of them.
**Ask:** which hour, on whose clock, and how many lines were read to find it?
The hour as the file writes it: `13/Jul/1995:09`.
(~1.5 min)
-->

---
clicks: 6
hideInToc: true
---

# One Line of the Log, Field by Field

<S2Fields :wrap="3" :fields="[
  { text: '199.72.81.55', name: 'host', says: 'the computer that asked' },
  { text: '- -', name: 'two fields', says: 'not recorded' },
  { text: '[01/Jul/1995:00:00:01 -0400]', name: 'time', says: 'day/month/year:hour:minute:second and the zone' },
  { text: '&quot;GET /history/apollo/ HTTP/1.0&quot;', name: 'request', says: 'what was asked for' },
  { text: '200', name: 'status', says: 'sent' },
  { text: '6245', name: 'bytes', says: 'the size of the reply' },
]" />

<!--
Lecture 3, slide 5, rebuilt: the table of six rows becomes six presses on the line itself.
**Say:** spaces separate the fields, but the request holds spaces too; the quotes keep it together for a reader, not for every program. The line is one line of the file, shown on two rows.
(~2 min)
-->

---
clicks: 1
hideInToc: true
---

# The Parts of a Command

<S2Term
  :steps="[{ cmd: 'head -n 1 data/raw/jul95.log', out: ['199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] &quot;GET /history/apollo/ HTTP/1.0&quot; 200 6245'] }]"
  :parts="[{ text: 'head', name: 'program' }, { text: '-n 1', name: 'option' }, { text: 'data/raw/jul95.log', name: 'argument' }]"
/>

<!--
Lecture 3, slide 12, rebuilt: the three cards under the terminal become three names under the words of the command.
**Ask:** what will it print, before the press?
**Say:** the program is the first word; the option says how to work; the argument, what to work on. Options come before the arguments. `-n` and `-N` are different options.
(~2 min)
-->

---
class: demo demo-zoom
hideInToc: true
---

# Lines In and Out of Each Stage

<PipeStages src="p3_pipe" keyname="hour_of_day" stage="uniq -c" class="fig-fill" />

<!--
Lecture 3, slide 37: the same component, in the new colours and controls. Its caption (1 891 715 lines enter `uniq -c`, 25 leave; without `sort`, 663) is read off the demo and moves to this note.
(~3 min)
-->

---
hideInToc: true
---

# `grep -c 404` Counts 16 045 Lines

<QuickCheck>
<template #task>

`grep -c 404` prints 16 045; status 404 is on 10 845 requests. Name the other 5200.

</template>
<template #answer>

`404` in sizes and paths: `200 4045`.

</template>
</QuickCheck>

<!--
Lecture 3, slide 31, rebuilt: the same words, no box, no corner tag.
(~1 min)
-->

---
hideInToc: true
---

# The Share of Requests with No Size

<FormulaSteps steps="
  \text{share} = \frac{\text{requests with no size}}{\text{requests}}
  = \frac{19\,726}{1\,891\,714}
  = 1.04\%
" />

<!--
Lecture 3, slide 46, rebuilt: one formula with the file's numbers pushed through it. The small case (2 of the 11 requests of the demo, 0.18) and the `awk` line that counts the requests with a size (1 871 988) each get a slide of their own.
(~1.5 min)
-->

---
class: s2-bleed
hideInToc: true
---

<S2Backdrop kind="penguins" />

<div class="s2-section">
<div class="s2-section-word">Centre and Spread</div>
<div class="s2-section-line">Four bill lengths by hand, then all 342.</div>
</div>

<!--
Lecture 7, slide 13, rebuilt. Behind the words: the 342 measured birds, bill depth against bill length, coloured by species.
(~0.5 min)
-->

---
class: fill
clicks: 1
hideInToc: true
---

# 342 of 344 Birds Measured; Three Species

<img v-if="$clicks < 1" class="fig fig-fill" src="/figures/viz_p08_flipper_hist.svg">
<img v-else class="fig fig-fill" src="/figures/viz_p08_flipper_hist_species.svg">

<div class="s2-cap">Bins of 5 mm; peaks of 62 and 36 birds.</div>

<!--
Lecture 7, slide 4: the same two figures, larger, on the deep ground.
(~2.5 min)
-->

---
hideInToc: true
---

# The NA Cells of Each Column

| Column | Cells with `NA` |
|--|--|
| `species`, `island`, `year` | 0 |
| the four measurements | 2 each, rows 4 and 272 |
| `sex` | 11 |

<div class="s2-cap">19 cells in 11 rows; 342 of 344 birds have measurements.</div>

<!--
Lecture 7, slide 8, rebuilt: no box; the four column names of the second row (`bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g`) are on the slide before and in this note.
(~2 min)
-->

---
hideInToc: true
---

# The Mean: $\bar{x}$

<FormulaSteps steps="
  \bar{x} = \frac{1}{N} \sum x_i
  = \frac{155.6}{4}
  = 38.9 \, \text{mm}
" />

<div class="s2-cap">x̄, read “x bar”: the sum divided by the count.</div>

<!--
Lecture 7, slide 18, rebuilt: the formula alone. The figure of the four bills with the mean marked gets the slide before this one.
(~2 min)
-->

---
class: demo
hideInToc: true
---

# Bill Length, Bill Depth and Body Mass of 342 Birds

<S2Penguins3D />

<!--
Lecture 7, beside slide 59 (SplitScatter, which stays): the third measurement added. Drawn as SVG by explain3d: no GPU.
**Do:** "from above": the flat plot of bill depth against bill length, r = −0.24. "by species": three groups. Turn it: the Gentoo are the heavy birds with the shallow bills.
(~2 min)
-->

---
hideInToc: true
---

# Rows Left When Every NA Row Is Dropped

<QuickCheck>
<template #task>

344 rows, 11 with an `NA`, all dropped: rows left, and measured bills lost.

</template>
<template #answer>

333 rows left; 9 measured bills lost (2 rows had none).

</template>
</QuickCheck>

<!--
Lecture 7, slide 11, rebuilt.
(~1 min)
-->

---
class: fill
hideInToc: true
---

# r Read on Two Scatter Plots

<img class="fig fig-fill" src="/figures/viz_p08_r_two.svg">

<div class="s2-cap"><em>r</em>, from −1 to +1: +0.87 on the left, −0.24 on the right.</div>

<!--
Lecture 7, slide 55: the caption of 30 words cut to the two numbers; how the sign is read (same side of both means, or opposite) is said, and stays in this note.
(~2.5 min)
-->

---
hideInToc: true
---

# The Mean Bill Length, by Hand and by Machine

<MachineCheck
  asked="What is the mean bill length? (penguins.csv given)"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="15 021.3 mm ÷ 342 = 43.92 mm; 342 of 344 values, 2 NA left out"
  machine="43.92 mm in all three runs; each said 2 rows are NA and the mean is over 342"
/>

<!--
Lecture 7, slide 33: the same component without its corner tag.
(~3.5 min)
-->

---
class: s2-bleed
hideInToc: true
---

<S2Cover :lecture="10" title="A Signal on a Background, and How a Collaboration Checks It" data="mass" />

<!--
Lecture 10, slide 1, rebuilt. Behind the title: the 45 bins of the K⁻π⁺ mass with their ± √n, from the lecture's data file.
-->

---
hideInToc: true
---

# The Data: K⁻π⁺ Pairs from LHCb

<div class="s2-num">91 583<span class="unit">K⁻π⁺ pairs</span></div>

<div class="s2-line">Each row: a kaon and a pion found together.</div>

<div class="s2-credit">LHCb collaboration, CERN Open Data record 401, CC0 1.0</div>

<!--
Lecture 10, slide 3, rebuilt: the data card's number first. Its other rows (4 columns M, PT, TAU, IPCHI2; −100.0 in TAU marks 49 rows; 3.9 MB as CSV) move to this note and to a second slide with one row of the file.
(~3 min)
-->

---
class: fill
hideInToc: true
---

# The Signal Window and Two Sidebands

<img class="fig fig-fill" src="/figures/viz_p11_regions.svg">

<div class="s2-cap">Window: where a D⁰ can be. Sidebands: background only.</div>

<!--
Lecture 10, slide 11: the figure larger; the third fragment of its caption (the gaps hold the peak's tails and are not counted) is said.
(~2 min)
-->

---
hideInToc: true
---

# Window and Sidebands Counted in the First 100 Candidates

<div class="s2-table-num s2-key-2 s2-sum">

| Region (MeV/c²) | Rows |
|--|--|
| lower sideband, 1816–1836 | 17 |
| window, 1841–1889 | 57 |
| upper sideband, 1894–1914 | 17 |
| gaps and edges | 9 |
| total | 100 |

</div>

<!--
Lecture 10, slide 12, rebuilt: no box; the window's row, the one the next slide uses, in the mark colour.
(~1.5 min)
-->

---
hideInToc: true
---

# Significance: the Excess in Units of Scatter

<FormulaSteps steps="
  z = \frac{n − N_{\text{bkg}}}{\sqrt{N_{\text{bkg}} + \sigma_{\text{bkg}}^2}}
  = \frac{57 − 40.8}{\sqrt{40.8 + 7.0^2}}
  = \frac{16.2}{9.5} = 1.7
" />

<div class="s2-cap">σ<sub>bkg</sub> = 7.0: the ± of N<sub>bkg</sub>.</div>

<!--
Lecture 10, slide 21, rebuilt. The second half of the caption (z: value minus reference, over the uncertainty) is said.
(~1.5 min)
-->

---
class: demo
clicks: 10
hideInToc: true
---

# The D⁰ Peak as the Rows Arrive

<SignalGrows src="p11_moment" class="fig-fill" />

<!--
Lecture 10, slide 22: the same component in the new colours and controls.
(~3.5 min)
-->

---
hideInToc: true
---

# A Count of 240 Where 200 Are Expected

<QuickCheck>
<template #task>

Window: 240 candidates; sidebands of the same total width: 200. z and the tail area.

</template>
<template #answer>

40 ÷ √(200 + 200) = 2.0; 0.023, 1 in 44.

</template>
</QuickCheck>

<!--
Lecture 10, slide 29, rebuilt.
(~1 min)
-->

---
class: demo
hideInToc: true
---

# One Step Downhill in μ and σ

<S2Valley3D />

<!--
Lecture 10, slide 35, rebuilt: the map of χ² as a surface that turns; "from above" is the old figure. Drawn as SVG by explain3d: no GPU. The five lines of arithmetic of the step (μ: 1855 − 0.001 × (−1591) = 1856.6; σ: 12 − 0.001 × 996 = 11.0) get the slide after this one.
(~2 min)
-->

---
clicks: 1
hideInToc: true
---

# The Data: Palmer Penguins

<S2DataCard id="palmer-penguins" deck="p8" count="344" unit="birds, one row each" credit="Gorman, Williams and Fraser 2014; the package palmerpenguins, CC0" />

<!--
Lecture 7, slide 3, rebuilt: a lighter data card. On the slide: the size, one row as the file writes it, how to read it. One press opens the registry's five rows (who made it, address and licence, columns and size, the mark for a missing value); they are also in this note.
A sample: the 344 birds in the table, of all that nest on the three islands.
(~3 min)
-->

---
clicks: 1
hideInToc: true
---

# The Mean Bill Length, by Hand and by Machine

<S2MachineCheck
  hand-short="43.92 mm" hand-note="342 of 344 values, 2 NA left out"
  machine-short="43.92 mm" machine-note="in all three runs, over 342"
  asked="What is the mean bill length? (penguins.csv given)"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="15 021.3 mm ÷ 342 = 43.92 mm; 342 of 344 values, 2 NA left out"
  machine="43.92 mm in all three runs; each said 2 rows are NA and the mean is over 342"
/>

<!--
Lecture 7, slide 33, rebuilt: a lighter machine check. On the slide: the two results. One press opens what was asked, of which tool, when, and whether code ran.
(~3.5 min)
-->

---
hideInToc: true
---

# Five Checks, Each with a Count

<S2FiveChecks />

<!--
Lecture 7, slide 10, rebuilt: a lighter form of FiveChecks. On the slide: five names and five counts. A press on a check opens its rule; a press on a mistake plants it.
Each rule is written before the count; the zeros are written down too.
(~3 min)
-->

---
clicks: 1
hideInToc: true
---

# The Data: K⁻π⁺ Pairs from LHCb

<S2DataCard id="lhcb-d0-401" deck="p2" count="91 583" unit="K⁻π⁺ pairs, one row each" credit="The LHCb collaboration, CERN Open Data record 401, CC0" />

<!--
Lecture 2, slide 3, rebuilt with the lighter data card: the count, one row as the file holds it, its reading. One press opens who made it, the address, the licence, the columns and the mark.
(~2.5 min)
-->

---
clicks: 1
hideInToc: true
---

# 91 583 Masses in a Python List

<S2MachineCheck
  hand-short="0.73 MB" hand-note="91 583 × 8 bytes"
  machine-short="3.0 MB" machine-note="as a list, 32 bytes a mass; 0.73 MB as an array"
  asked="How much memory do 91 583 masses take in Python? (the file given)"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="91 583 × 8 bytes = 732 664 bytes, 0.73 MB"
  machine="3.0 MB as a list (2 998 976 bytes, 32 bytes a mass); 0.73 MB as an array; the same in all three"
/>

<!--
Lecture 2, slide 46, rebuilt with the lighter machine check: by hand against the machine. The question, the tool, the date and the full results open on one press and are in this note.
Python keeps each number as a 64-bit float: 8 bytes. A list is its ordinary container.
(~2.5 min)
-->
