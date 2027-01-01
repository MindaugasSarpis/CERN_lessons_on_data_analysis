---
layout: cover
title: "From a Laptop to the Grid"
aims: [automation, data-and-files]
---

<!--
**Ask:** how many cores has your laptop, and how fast is the Wi-Fi in this room? The smallest and the largest go on the board; the Wi-Fi comes back on slide 47.
**Do:** if late, skip in this order: the packet demo (slide 52), the clip (11), slide 56, slide 15; the notes add up to 125 min.
**Before the lecture:** 32 cards on the first 32 seats (slide 30); a terminal for `ping cern.ch` (slide 50); the data script run with `--measure` on this laptop (lecture page).
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# Vague but **exciting**…

Mike Sendall, on the cover of Tim Berners-Lee's proposal *Information Management: a Proposal*, CERN, March 1989

<!--
**Say:** the proposal was a way for physicists at different institutes to read one another's documents. Sendall led the group and wrote this on his copy.
**If asked:** the annotated copy is in CERN's archive; the line is quoted on the W3C's web history pages.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: K⁻π⁺ Candidates from **LHCb**

<DataCard id="lhcb-d0-401" deck="p13" />

<!--
**Say:** LHCb is a detector at CERN's Large Hadron Collider. A D⁰ is a short-lived particle that can decay into a kaon and a pion.
**Say:** each row is a kaon and a pion found together; pairs from a D⁰ have a mass near 1865 MeV/c², random pairs any mass.
**Say:** school students use this file in LHCb's masterclass to measure the D⁰ lifetime; today the column is `PT`.
**If asked:** the record holds a ROOT file; the CSV is its four filled columns in the same row order.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# A Cut on PT Keeps 3649 of 91 583 **Candidates**

<div class="note-text">Kept: candidates with PT above 6000 MeV/c, 4% of all. 89% of the D⁰ are lost.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_cut_before_after.svg">

<!--
**Ask:** the cut throws away 89% of the D⁰ in the file. Who would choose it, and why? Left open: slide 58 answers it.
**Say:** the lecture follows one collision from the detector to this plot. The p<sub>T</sub> of the plot is the column PT of the file, the momentum across the beam.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The **Trigger**

40 million bunch crossings a second; a small share was stored.

<!--
**Say:** a trigger decides, while the collisions happen, which of them are stored.
(~0.5 min)
-->

---
class: fill
hideInToc: true
---

# Bunches Cross Every 25 **ns**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p13_bunch_crossings.svg">

<div>

<FormulaSteps steps="
  \text{rate} = \frac{1}{\text{time apart}}
  = \frac{1 \; \text{s}}{25 \; \text{ns}}
  = 40\,000\,000
  = 40 \; \text{MHz}
" />


</div>

</div>

<div class="note-text mt-md">In 2022–2026 about 30 million of the 40 million crossings a second at LHCb held collisions.</div>

<!--
**Say:** a bunch crossing: two bunches of protons meet; a rate: how many times a second.
**Say:** 25 ns is 0.000 000 025 s.
**If asked:** why 30 and not 40 million? The ring of 26 659 m has 3564 places for a bunch, 25 ns apart, and a bunch goes round 11 245 times a second: 3564 × 11 245 = 40.1 million. Not every place is filled; 30 million ÷ 11 245 is about 2670 places with a crossing at LHCb.
(~2 min)
-->

---
hideInToc: true
---

# One Second of LHCb Collisions in **Bytes**

<FormulaSteps steps="
  \text{LHCb, one second:} \; 30\,000\,000 \times 170 \; \text{kB} = 5 \; \text{TB}
  \text{to fill a disk of 1 TB:} \; 1 \div 5 = 0.2 \; \text{s}
  \text{written to storage in one second} = 10 \; \text{GB}
  \text{stored: 1 byte in} \; 5 \; \text{TB} \div 10 \; \text{GB} = 500
" />

<div class="note-text mt-md">Bandwidth is the number of bytes a link or a disk takes per second.</div>

<!--
**Say:** rows times bytes per row, as for any file. In 2022–2026 LHCb read out every crossing with collisions: at most 40 Tbit/s, 5 TB a second. Nothing stores that for years, so the choice is made while the data flows.
**If asked:** LHCb's papers: at most 40 Tbit/s at 30 MHz (the Allen paper, 2020); about 4 TB/s at nominal luminosity (LHCb Upgrade I paper, 2024); about 10 GB/s written to storage (2025).
**Say:** the masterclass file for scale: 91 583 × 43 bytes = 3.9 MB.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Rate After Each Trigger **Level**

<div class="note-text">The trigger picks, crossing by crossing, what is stored. Each mark is ten times the one before.</div>

<RateFunnel src="p13_trigger_rates" experiment="lhcb" class="fig-fill mt-sm" />

<!--
**Say:** a level is one stage of the decision; what it keeps goes on to the next. ATLAS and CMS are two other detectors at the LHC.
**Do:** opens on LHCb: 1 in 30 go on, 1 MHz.
**Do:** press ATLAS: 1 in 400 after the first level.
**Do:** drag the first level to 1 in 40: the next level must keep 1 in 333.
**Say:** on a linear axis the last two bars could not be seen. The looser the first level, the more the next one must take.
**If asked:** LHCb passed 167 GB a second (5 TB ÷ 30), so a 1 TB disk would be full after 6 s; storage took about 10 GB a second. ATLAS: 40 MHz, 100 kHz, 3 kHz; 1 in 33 at the second level, 1 in 13 333 overall.
(~3 min)
-->

---
hideInToc: true
---

# The Share of Crossings CMS Kept at Its First **Level**

<QuickCheck>
<template #task>

CMS's first level kept 110 000 of 40 million crossings. One in how many?

</template>
<template #answer>

40 million ÷ 110 000 = 364.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# A Laptop CPU and a Graphics **Card**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| | Apple M2 Pro | Nvidia RTX 4090 |
|--|--|--|
| Cores | 12 | 16 384 |
| A core | any program | multiply, add |
| Good at | different steps | one step on many numbers |
| Memory | 16 GB, shared | 24 GB of its own |

</div>

<img class="fig fig-fill" src="/figures/gpu1.webp">

</div>

<div class="note-text mt-md">A core is the part of a chip that runs one step at a time.</div>

<!--
**Say:** the first level sees every crossing; how much it can compute depends on its chip. CPU: central processing unit, the chip that runs a laptop's programs.
**Say:** a graphics card does not run Python; a program hands it an array and one operation, and the data is copied to the card first. 91 583 ÷ 16 384 = 5.6, so six passes of one comparison.
**Ask:** which of the two would you give a sum over a million numbers? Answer: the graphics card if the numbers are already on it; copying them there first can cost more than the sum.
**If asked:** the makers' pages: 12-core CPU (Apple); 16 384 CUDA cores, 24 GB (Nvidia).
(~2 min)
-->

---
hideInToc: true
---

<VideoPlayer src="CPU_vs_GPU_Demo.mp4" credit="NVIDIA, Mythbusters Demo GPU versus CPU (2009), youtube.com/watch?v=1vXFxEzozcE, excerpt" autoplay />

<!--
Skip if late.
**Say:** a CPU paints one dot after another; a graphics card fires all the dots at once.
**Ask:** the first level of ATLAS had 2.5 µs for each decision, the same delay every time: could either of these two chips promise that? Answer: neither.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The **FPGA**: Logic Wired for One Computation

<div class="note-text">FPGA stands for field-programmable gate array. Its delay never changes, and a new file rewires it.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_hardware_fpga.svg">

<!--
**Say:** an FPGA has no program that runs step by step. Loading a file connects its logic blocks into one circuit: here four energies added and the sum compared with a threshold. Every block works at every tick of the clock, so the answer comes after the same few ticks, every time.
(~2.5 min)
-->

---
hideInToc: true
---

# Four Kinds of **Chips**

<div class="card card-primary pad-compact table-compact mt-md">

| Chip | Built for | At the LHC, 2022–2026 |
|--|--|--|
| CPU | a few long chains of different steps | a software trigger |
| GPU, the chip of a graphics card | one step on millions of numbers | LHCb's first trigger level |
| FPGA | one fixed computation, rewirable, a fixed delay | the first level of ATLAS and CMS |
| ASIC | one computation, wired for good | a detector's readout chips |

</div>

<div class="note-text mt-md">GPU stands for graphics processing unit, ASIC for application-specific integrated circuit.</div>

<!--
**Say:** which chip suits the work depends on how many numbers there are, how independent they are, and how soon the answer is due.
(~2 min)
-->

---
hideInToc: true
---

# A Chip for Each of Three **Tasks**

<QuickCheck>
<template #task>

A line through ten points, one step on millions of numbers, a fixed 2.5 µs decision?

</template>
<template #answer>

CPU, graphics cards, FPGA.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Trigger Chains of ATLAS, CMS and **LHCb**

<div class="note-text">ATLAS and CMS decided first on FPGAs, then on CPUs. LHCb decided first on graphics cards.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_collision_path.svg">

<!--
Skip if late.
**Say:** the levels of the rate demo in the run of 2022–2026, each with the chip that decided. ATLAS: FPGAs within 2.5 µs kept 1 crossing in 400, a farm of CPUs kept about 3000 a second. CMS: FPGAs within about 4 µs kept 110 000 a second, the CPUs about 5000. LHCb: about 500 graphics cards saw all 30 million crossings with collisions and kept about 1 MHz; CPUs then wrote about 10 GB a second.
**If asked:** sources in the lecture notes: the ATLAS Run 3 trigger paper (2024), the CMS Run 3 detector paper (2023), LHCb's Allen paper (2020) and its 2025 trigger paper.
(~2 min)
-->

---
hideInToc: true
---

# Transverse Momentum: the Column **PT**

<img class="fig mt-lg" src="/figures/viz_p13_pt.svg">

<div class="note-text mt-lg">PT, written <em>p</em><sub>T</sub> on the plots, is the part of the momentum across the beam, in MeV/c.</div>

<!--
**Say:** back to the file: a cut on its column PT is the same kind of choice as a trigger's.
**Say:** the beams carry no momentum across their own line, so all of it comes from the collision; the decay of a heavy particle gives its products more.
**If asked:** p<sub>T</sub> = √(p<sub>x</sub>² + p<sub>y</sub>²) = p × sin θ, with the beam along z and θ the angle to it. LHCb looks close to the beam: at θ = 0.1 rad, p<sub>T</sub> = 3000 MeV/c belongs to p = 3000 ÷ 0.0998 = 30 050 MeV/c.
(~0.75 min)
-->

---
hideInToc: true
class: fill
---

# PT of the 91 583 **Candidates**

<div class="note-text">The median is 3049 MeV/c, the mean 3449 and the largest 64 510. The count axis is logarithmic.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_pt_hist.svg">

<!--
**Say:** on the count axis each mark is ten times the one below: 233 candidates lie above 12 000 MeV/c. The median: half of the candidates lie below it. The first row of the file has 3000.95.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The D⁰ Peak on a Background of Random **Pairs**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p13_d0_window.svg">

<div>

<FormulaSteps steps="
  \text{seen} = 55\,112
  \text{sidebands} = 14\,496 + 13\,318 = 27\,814
  N_{\text{bkg}} = 27\,814 \times \frac{48}{40} = 33\,377
  N_{\text{sig}} = 55\,112 − 33\,377 = 21\,735
  \frac{N_{\text{sig}}}{N_{\text{bkg}}} = 0.65
" />

<div class="note-text mt-md">Each error bar is √n. The last line is the ratio of signal to background.</div>

</div>

</div>

<!--
**Say:** no row says "D⁰"; the yield is a count minus an expected count. The window is 1841–1889 MeV/c², 48 wide; the sidebands, 1816–1836 and 1894–1914, are taken to hold only random pairs, 40 MeV/c² together. With the same number of them per MeV/c² under the peak, the window holds 48 ÷ 40 of their count.
**If asked:** the left sideband has 725 per MeV/c², the right one 666. They lie equally far from the middle of the window, so a background that falls along a straight line gives the same 33 377; a curved one does not.
**Say:** a candidate is a pair that may come from the decay; signal the candidates from the D⁰, background the rest; the yield N<sub>sig</sub>, the number of signal candidates. The bars of √n: a count n, repeated, scatters by about √n.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# A Cut on PT, Moved from 0 to 10 000 **MeV/c**

<div class="note-text">A cut keeps a candidate only if its PT is above a chosen value.</div>

<TriggerCut src="p13_d0_trigger" :cut="0" class="fig-fill mt-sm" />

<!--
**Do:** start at "none": signal to background 0.65.
**Do:** press 3000: 53.1% kept.
**Do:** press 4000: 18.3% kept.
**Do:** press 6000: 3.98% kept and 11.1% of the D⁰.
**Do:** drag to 10 000: 280 D⁰ left.
**Say:** D⁰ decays carry more PT than random pairs, 4155 against 3226 MeV/c on average, so the cut removes more background than signal, and still most of the signal. A trigger makes the same kind of choice, earlier, on every crossing; this cut is made on a file that was already triggered and selected.
**If asked:** signal to background is 1.05 at 3000, 2.29 at 4000, 4.22 at 6000, 4.44 at 7000 and 2.72 at 10 000.
(~5 min)
-->

---
hideInToc: true
---

# The Cut at 6000 MeV/c as Four **Counts**

<div class="card card-primary pad-compact table-compact mt-md">

| In the window | kept, PT &gt; 6000 | removed | all |
|--|--|--|--|
| D⁰ (N<sub>sig</sub>) | 2423 | 19 312 | 21 735 |
| random pairs (N<sub>bkg</sub>) | 574 | 32 803 | 33 377 |
| seen | 2997 | 52 115 | 55 112 |

</div>

<div v-click class="note-text mt-md">After the cut the sidebands hold 256 + 222 = 478, and 478 × 48 ÷ 40 = 574.</div>

<!--
**Do:** the rows are the truth, the columns the cut's decision. Read the column "all" first, the counts of the peak slide; click: the sidebands after the cut give 574 random pairs among the 2997 seen, so 2423 D⁰; then "removed" is all minus kept.
**Say:** four counts describe any cut: the signal kept and removed, the background kept and removed.
**Ask:** which of the four are zero for a perfect cut? Answer: the D⁰ removed (19 312) and the random pairs kept (574).
(~2 min)
-->

---
hideInToc: true
---

# Efficiency: the Share of the D⁰ That Is **Kept**

<FormulaSteps steps="
  \text{efficiency} = \frac{\text{kept D}^0}{\text{all D}^0}
  = \frac{2423}{21\,735} = 0.111 = 11.1\%
  \text{lost} = \frac{19\,312}{21\,735} = 88.9\%
" />

<div class="note-text mt-md">Efficiency is also called sensitivity or recall.</div>

<!--
**Say:** of all the D⁰, the share that passed: the D⁰ row of the four counts, 2423 of 21 735. The demo showed the same 11.1%.
(~2 min)
-->

---
hideInToc: true
---

# False-Alarm Rate and **Purity**

<FormulaSteps steps="
  \text{false-alarm rate} = \frac{\text{kept random pairs}}{\text{all random pairs}}
  = \frac{574}{33\,377} = 1.7\%
  \text{purity} = \frac{\text{kept D}^0}{\text{all kept}}
  = \frac{2423}{2997} = 81\%
  \text{purity before the cut} = 21\,735 \div 55\,112 = 39\%
" />

<div class="note-text mt-md">In a detector the false-alarm rate is called the fake rate.</div>

<!--
**Say:** efficiency and false-alarm rate are read along a row, purity down a column.
**If asked:** their ±: the false-alarm rate comes from 478 of 27 814 sideband candidates, 1.72 ± 0.08%. The purity is 1 − 574 ÷ 2997; with ± 26.2 on the 574 and ± 54.7 on the 2997 it is 80.8 ± 0.9%.
(~2 min)
-->

---
class: fill
hideInToc: true
---

# The ± of a Kept **Share**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p13_error_bar.svg">

<div>

<FormulaSteps steps="
  \frac{n}{N} \pm \frac{\sqrt{n}}{N}
  \frac{3649}{91\,583} = 0.03984
  \sqrt{3649} = 60.4
  \frac{60.4}{91\,583} = 0.00066
  3.984 \pm 0.066\%
" />

<div class="note-text mt-md">n is the number of rows that pass, N the number of all rows.</div>

</div>

</div>

<!--
**Say:** a count n has the ± √n, 3649 ± 60, and the share inherits it: both are divided by all rows. Read "n over N, plus or minus root n over N".
**If asked:** times √(1 − share): 0.98 here, so 3.984 ± 0.065%; for a small share the factor is close to 1.
(~2 min)
-->

---
hideInToc: true
---

# The ± of the Yield After the **Cut**

<FormulaSteps steps="
  \text{seen} = 2997 \pm \sqrt{2997} = 2997 \pm 54.7
  \text{sidebands} = 478 \pm \sqrt{478} = 478 \pm 21.9
  N_{\text{bkg}} = (478 \pm 21.9) \times \frac{48}{40} = 573.6 \pm 26.2
  \sqrt{54.7^2 + 26.2^2} = 60.7
  N_{\text{sig}} = 2423 \pm 61
  61 \div 2423 = 2.5\%
" />

<div class="note-text mt-md">Without the cut the yield is 21 735 ± 308, 1.4%.</div>

<!--
**Say:** the yield is a count minus an expected count, and both were counted. The expected 574 comes from 478 candidates, so it carries their ±, scaled by the same 48 ÷ 40.
**Say:** the cut removes background, and still makes the yield less precise: 2.5% against 1.4%, because it leaves 2423 of the 21 735.
**If asked:** the efficiency, 2423 ÷ 21 735 = 11.15%, gets ± 0.28% from the 60.7 alone, but 21 735 contains the 2423. Split it into kept, 2423 ± 61, and removed, 19 312 ± 302, which share no candidate: ± = √((0.889 × 60.7)² + (0.111 × 302)²) ÷ 21 735 = √(54.0² + 33.5²) ÷ 21 735 = 0.29%.
**Say:** a factor scales the ±; independent ± add in squares.
**If asked:** ± 308 is the counting alone. The outer halves of the sidebands give 33 024 random pairs in the window, the inner halves 33 730, 706 ± 400 more; a fit of one Gaussian on a straight line to the same file gives 20 993 D⁰. The choice of method moves the yield by about 700, more than the 308.
(~2 min)
-->

---
hideInToc: true
---

# The Significance z of the D⁰ **Peak**

<FormulaSteps steps="
  \text{scatter of the random pairs} = \sqrt{574} = 24.0
  \text{± of the expected 574} = 26.2
  \sqrt{24.0^2 + 26.2^2} = 35.5
  z = \frac{N_{\text{sig}}}{35.5} = \frac{2423}{35.5} = 68
  \text{without the cut:} \; \sqrt{183^2 + 200^2} = 271
  z = \frac{21\,735}{271} = 80
" />

<div class="note-text mt-md">z: how many times larger the yield is than the scatter of a window without D⁰.</div>

<!--
**Say:** the ± of the yield uses what was seen, 2997. z asks how large an excess chance would give with no D⁰ there: random pairs alone, expected 574, scatter by 24.0, and the 574 is known only to ± 26.2.
**Say:** the same two parts without the cut: the 33 377 random pairs scatter by √33 377 = 183, and their 27 814 sideband candidates give 1.2 × √27 814 = ± 200. The cut lowers z from 80 to 68: the peak is purer, but it holds fewer D⁰.
**If asked:** N<sub>sig</sub> ÷ √N<sub>bkg</sub>, here 2423 ÷ 24.0 = 101, holds only for a background known without a ± of its own, as from a large simulation. With these sidebands it is too large by √2.2 = 1.48.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Purity, z and the ± at Every **Cut**

<div class="note-text">z and the ± of the yield include the sidebands' own ±.</div>

<TriggerCut src="p13_d0_trigger" :cut="4000" view="z" sync-id="z" class="fig-fill mt-sm" />

<!--
**Ask:** before any press: which cut gives the largest z, which the purest peak, which the smallest ±? Answer: three different cuts, 3750, 7000 and 3000.
**Do:** opens at 4000: z = 95.4.
**Do:** press "largest z": 3750, z = 95.7.
**Do:** press "purest": 7000, purity 81.6%.
**Do:** press "smallest ±": 3000, ± 1.38%.
**Do:** drag to 6000: z = 68.2, the cut of the opening slide.
**Say:** each of the three has its best value at another cut. The kept share is what the disk must take, the efficiency what is lost; the cut depends on what the file is for.
**Say:** the best values are flat: purity 80.8 ± 0.9% at 6000 and 81.6 ± 1.2% at 7000, z 95.4 at 4000 and 95.7 at 3750. Another sample of the same size could put each best cut a few steps away.
**If asked:** a cut picked for the largest z on the rows that also give the yield reports a z slightly too large; an analysis picks it on simulation or on other rows.
**Ask:** which cut for a disk that holds 20% of the candidates? Answer: 4000, 18.3% kept, z within 0.3 of the largest.
**If asked:** at 4000 the ± is 1.50%; at 7000 z = 53.1 and ± 3.27%; at 3000 z = 88.0; at 6000 ± 2.51%.
(~3 min)
-->
---
hideInToc: true
class: fill
---

# 69 of 91 583 Candidates Lie Below 2500 **MeV/c**

<div class="note-text">The file was selected before: every share here is a share of selected candidates.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_pt_low.svg">

<!--
**Say:** 68 candidates between 2250 and 2500 MeV/c, 25 184 between 2500 and 2750, one at 755. The portal's page says the candidates were "pre-selected using loose criteria" and names no requirement on PT; the step in the counts is what the file shows. What a selection removed is absent and leaves no mark. The same holds for the trigger: no analysis sees what the trigger dropped.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# Many **Cores**

Work shared between cores.

<!--
**Say:** the cut looks at each row by itself, so the rows can be shared between cores.
(~0.5 min)
-->

---
hideInToc: true
---

# Parallel and Sequential **Work**

<div class="card card-primary pad-compact table-compact mt-md">

| Work | Each step needs | On many cores |
|--|--|--|
| is PT above 6000, for 91 583 rows | only its own row | all at once: parallel |
| 1% interest for 12 months | last month's balance | one after another: sequential |

</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| Work | Each step needs | On many cores |
|--|--|--|
| the sum of 91 583 values of PT | the total so far | parallel, when added in pairs |

</div>

<div class="note-text mt-md">100 € → 101.00 → 102.01 → … → 112.68 € after 12 months.</div>

<!--
**Ask:** before the click: which kind is a sum? It looks like the account. Answer: parallel, when added in pairs (the click).
**Say:** parallel: done at the same time on several cores; sequential: one step after another, each waiting for the one before.
(~2.5 min)
-->

---
hideInToc: true
class: room
---

# 32 Numbers Added in **Pairs**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. One adder**

32 numbers: 31 additions.

</div>

<div class="card card-primary pad-compact">

## **2. The room**

Neighbours add in pairs: 16, 8, 4, 2, 1.

</div>

<div class="card card-primary pad-compact">

## **3. Both timed**

5 rounds against 31 additions.

</div>

</div>

<!--
**Props:** 32 cards, 3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5, one on each of the first 32 seats; the same numbers on one sheet for the lone adder; a phone as a stopwatch.
**Do:** start the lone adder and the room at once; write the two times on the board.
**Do:** neighbours add their two cards; one keeps the sum and turns to the next pair; stop the clock when one card is left: 155.
**Do:** fewer than 32 people or no cards: the first 16 numbers, sum 80, 4 rounds against 15 additions.
**Ask:** what did the room wait for between two rounds? Answer: the slowest pair, and finding the next partner.
**Say:** the room wins only if a round takes under a fifth of the lone adder's time.
**If asked:** standing up and pairing 2 min; the rounds 3 min; the times and the question 3 min.
(~8 min)
-->

---
hideInToc: true
class: demo
---

# A Sum in Rounds of **Pairs**

<div class="note-text">The same 32 numbers as the cards. A machine's round lasts one addition.</div>

<PairSum src="p13_cards" :n="32" class="fig-fill mt-sm" />

<!--
**Do:** press "all rounds": 5 rounds, 155, the room's sum.
**Say:** the same 32 numbers; on a machine each round is as long as one addition, and every core waits for the others before the next round.
(~3 min)
-->

---
hideInToc: true
---

# Rounds Needed for N Numbers: log₂ **N**

<FormulaSteps steps="
  32 \to 16 \to 8 \to 4 \to 2 \to 1
  \text{rounds} = \log_2 \, N \text{, rounded up}
  \log_2 \, 32 = 5 \quad \text{because} \; 2^5 = 32
" />

<div class="card card-primary pad-compact table-compact mt-md">

| N | 8 | 32 | 91 583 | 1 000 000 |
|--|--|--|--|--|
| rounds | 3 | 5 | 17 | 20 |
| additions in a row | 7 | 31 | 91 582 | 999 999 |

</div>

<div class="note-text mt-sm">log₂ N is the number of halvings until one is left.</div>

<!--
**Say:** each round halves how many numbers are left. 2¹⁶ = 65 536 < 91 583 ≤ 2¹⁷ = 131 072. Read aloud: "65 536 is less than 91 583, which is at most 131 072"; log₂ 91 583 = 16.48, so 17 rounds.
**If asked:** 17 rounds need a core for every pair, 45 791 in the first round. With 12 cores each adds its own 7632 numbers, 7631 additions, then 4 rounds join the 12 sums: 7635 in a row in place of 91 582, 12.0 times fewer.
(~2 min)
-->

---
hideInToc: true
---

# Rounds for a Billion **Numbers**

<QuickCheck>
<template #task>

A billion numbers are added in pairs. How many rounds?

</template>
<template #answer>

30: 2³⁰ = 1 073 741 824.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# The Sum of the PT Column as a **Loop**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

```python
total = 0.0
for v in pt:
    total += v
print(total)
```

```text
315863189.718998
```

</div>

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| additions | 91 583, one after another |
| time | 0.63 ms |
| machine | Ryzen 7 9800X3D, 22 December 2026 |

</div>

</div>

<div class="note-text mt-md">A process is a running program with its own memory. Four can run on four cores.</div>

<!--
**Say:** the sum gives the mean PT: 315 863 189.7 ÷ 91 583 = 3449 MeV/c. This loop is one process on one core, one addition after another. The time is the smallest of five runs on the machine named in the table: other programs can only lengthen a run.
**If asked:** the loop starts from 0.0, so it makes one addition more than the 91 582 of the table of rounds.
**If asked:** 6.9 ns a row; the machine has 16 logical cores.
(~2 min)
-->

---
hideInToc: true
---

# The Same Sum on Four **Processes**

<MachineCheck
  asked="The loop pasted, then: Make this sum faster with multiprocessing."
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="22 December 2026"
  ran="yes, all three"
  hand="the loop: 0.63 ms for 91 583 additions"
  machine="all three: the sum on a pool of processes takes longer than the loop, 22 to 100 ms where it was timed alone; 93–96% of the run is reading the file"
/>

<!--
**Say:** multiprocessing is Python's module for running several processes; a pool is a group of them that shares out the work.
**Say:** the question as a student types it, with the file, in three new sessions. All three ran code, timed a pool of processes on the sum, found it slower than the loop, and moved to reading the file, which takes about 95% of the run.
**Ask:** the three chat answers say four processes are slower here. When would four be faster? (Slide 37: from about 100 passes over the rows.)
(~4 min)
-->

---
hideInToc: true
class: fill
---

# The Sum of PT Timed Four Ways on One **Machine**

<MachineCheck part="check"
  verify="the two sums agree to three decimals"
  validate="reading the file takes 93–96% of the run">

<img class="fig fig-fill" src="/figures/viz_p13_three_ways.svg">

</MachineCheck>

<div class="note-text mt-sm">Overhead is the fixed price of splitting a run over processes.</div>

<!--
**Say:** the four ways, timed on one machine: the loop 0.63 ms; four processes started each time 14.4 ms, 23 times the loop; four processes already running 2.87 ms; one array operation, a single NumPy call on the whole column, 0.011 ms. The sums: 315 863 189.718998 and, in four parts, 315 863 189.7190018. The three chat answers were right.
**Say:** at CERN a trigger algorithm is timed on the trigger's own hardware before it may run.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Where Four Processes Become **Faster**

<div class="note-text">Each mark on the time axis is ten times the one before.</div>

<ProcessOverhead src="p13_overhead" class="fig-fill mt-sm" />

<!--
**Do:** slider at 1 pass: four processes 14.4 ms, 23 times the loop's 0.63 ms.
**Do:** move to 100 passes: four processes are now the shorter bar.
**Do:** move to 1000 passes: 3.58 times faster, not 4.
**Say:** the price is fixed and the work grows. Four processes still do not give four times.
**If asked:** the bars cross between 30 and 100 passes; 100 passes are 9 158 300 additions; at 1000 the bars read 637 ms and 178 ms. The processes were started with Python's method "forkserver"; another method has another fixed price.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# A Run of 100 s, of Which 95 s **Split**

<img class="fig fig-fill mt-md" src="/figures/viz_p13_amdahl_bar.svg">

<!--
**Say:** a picture of where the time goes, with round numbers so that the arithmetic can be done aloud: the work on the rows, 95 s, splits; reading the file and collecting the results, 5 s, does not.
(~1.5 min)
-->

---
hideInToc: true
---

# The Same Run on 12 **Cores**

<img class="fig mt-sm" src="/figures/viz_p13_amdahl_bar_12.svg">

<FormulaSteps class="mt-md" steps="
  5 \; \text{s} + 95 \; \text{s} \div 12 = 12.92 \; \text{s}
  \text{speed-up} = \frac{\text{time on one core}}{\text{time on 12 cores}}
  = \frac{100}{12.92} = 7.74
" />

<!--
**Say:** the 95 s cut into 12 pieces side by side; the 5 s stay. Speed-up: the time on one core divided by the time on many.
**Ask:** twelve cores, 7.74 times: where did the rest go? Answer: to the 5 s that do not split.
(~2.5 min)
-->

---
hideInToc: true
---

# The Run Time on More **Cores**

<div class="card card-primary pad-compact table-compact mt-md">

| Cores | Whole run | Speed-up |
|--|--|--|
| 1 | 100 s | 1 |
| 12 | 12.92 s | 7.74 |
| 100 | 5.95 s | 16.8 |
| 16 384 | 5.006 s | 19.98 |

</div>

<div class="note-text mt-md">The run never drops below 5 s, so the speed-up stays under 20.</div>

<!--
**Say:** the ceiling is 100 s ÷ 5 s = 20. From 12 to 16 384 cores, 1365 times the cores, the speed-up grows 2.6 times.
**Say:** the 95 s become 7.92 s on 12 cores, 0.95 s on 100, 0.006 s on 16 384.
(~2 min)
-->

---
hideInToc: true
---

# Amdahl's **Law**

<FormulaSteps steps="
  f = \frac{95}{100} = 0.95 , \quad 1 − f = 0.05
  \text{share of the one-core time} = (1 − f) + f \div \text{cores}
  \text{speed-up} = \frac{1}{(1 − f) + f \div \text{cores}}
  = \frac{1}{0.05 + 0.95 \div 12} = \frac{1}{0.1292} = 7.74
  \text{ever more cores:} \; \frac{1}{1 − f} = 20
" />

<div class="note-text mt-md">f is the share of the work that splits. Gene Amdahl stated the law in 1967.</div>

<!--
**Say:** line by line: f, the share that splits, and 1 − f, the share that does not; the run on several cores as a share of the one-core time; the speed-up is one over it; the round run's numbers through it; and with ever more cores the second term vanishes.
**If asked:** the law keeps the work fixed. If the work grows with the cores so that the run stays 100 s long, 12 cores do 5 + 12 × 95 = 1145 s of one-core work in 100 s: 11.45 times (Gustafson, 1988).
(~3 min)
-->

---
hideInToc: true
---

# f of the Sum of PT, from One and Two **Processes**

<FormulaSteps steps="
  \text{1 process} = 633 \; \text{ms}, \quad \text{2 processes} = 330 \; \text{ms}
  \text{half of the part that splits} = 633 − 330 = 303 \; \text{ms}
  \text{the part that splits} = 2 \times 303 = 606 \; \text{ms}
  \text{the rest} = 633 − 606 = 27 \; \text{ms}
  f = \frac{606}{633} = 0.957
  \text{12 cores:} \; \frac{1}{0.043 + 0.957 \div 12} = 8.15 , \quad \text{at most} \; \frac{1}{0.043} = 23.3
" />

<div class="note-text mt-md">The sum was repeated 1000 times on a Ryzen 7 9800X3D, 22 December 2026.</div>

<!--
**Say:** the machine has 8 cores, each running two threads, so 16 logical cores. Here f comes from this machine's own times for the sum of PT. The same program ran twice, once with one process and once with two; both times include starting the processes. The 27 ms are that overhead and the parts that run one after another.
**If asked:** the loop of the demo took 637 ms, this program with one process 633 ms: two timings of the same work differ by a few milliseconds. With 637 in place of 633, f would be 0.964 and the ceiling 28.
(~2 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# The Law's Times for Four and Eight **Processes**

<div class="card card-primary pad-compact table-compact mt-sm">

| Processes | Predicted | Measured |
|--|--|--|
| 4 | 27 + 606 ÷ 4 = 178.5 ms | <span v-click="1">178 ms</span> |
| 8 | 27 + 606 ÷ 8 = 102.8 ms | <span v-click="2">107 ms, 4% longer</span> |

</div>

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p13_law_times_0.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p13_law_times_1.svg">
<img v-if="$clicks >= 2" class="fig fig-fill mt-sm" src="/figures/viz_p13_law_times_2.svg">

<!--
**Ask:** before the clicks: will the measured time of eight processes lie above the predicted one, on it or under it? Answer: above, 107 ms against 102.8.
**Do:** click: 178 ms, on the curve, 0.5 ms under the predicted time. Click: 107 ms, 4.2 ms above it. The hollow points, one and two processes, gave the 27 and the 606, so they lie on the law by construction.
**Say:** neither time was used to get f, so the two check the law. Eight take 4% longer than predicted: the law has no term that grows with the number of processes, and starting eight costs more than starting two.
**If asked:** the machine has 8 cores that run 16 threads; with all eight busy the clock is lower and the memory is shared, so some of the 4% may come from there. The times are each the smallest of five. With the loop's 637 ms in place of 633, the predicted time is 99.8 ms and eight processes are 7% longer: longer in both cases.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Speed-Up Against the Number of **Cores**

<div class="note-text">Both axes are logarithmic: each mark is ten times the one below.</div>

<AmdahlLaw :f="0.95" :cores="12" measured-src="p13_amdahl" class="fig-fill mt-sm" />

<!--
**Do:** opens at f = 95%, 12 cores: 7.74.
**Do:** press 16 384: 19.98, under the ceiling of 20.
**Do:** press 12 again: 7.74.
**Do:** press "measured": f = 95.7%, 8.15 on 12 cores.
**Do:** press 99%: 10.81 on 12 cores.
**Do:** press 50%: at most 2.
**Say:** the dotted line is all of the work splitting; with any f below 1 the curve bends away from it.
**If asked:** with "measured" the ceiling is 23.3; the timed points lie at 1.92 on 2 (hollow: it gave f), 3.56 on 4 (the curve: 3.54) and 5.92 on 8 (the curve: 6.15); the table beside the plot shows the 4% of the slide before. With 99% the ceiling is 100.
(~4 min)
-->

---
hideInToc: true
---

# Speed-Up When Half of the Work **Splits**

<QuickCheck>
<template #task>

Half of a run splits, over 10 cores. The speed-up?

</template>
<template #answer>

1 ÷ (0.5 + 0.05) = 1.82; at most 2.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Many **Machines**

Work on data too large to move runs where the data is stored.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Time to Move a File: Size ÷ **Bandwidth**

<FormulaSteps steps="
  100 \; \text{Mbit/s} \div 8 = 12.5 \; \text{MB/s}
  \text{time} = \frac{\text{size}}{\text{bandwidth}}
  = \frac{3.9 \; \text{MB}}{12.5 \; \text{MB/s}} = 0.31 \; \text{s}
" />

<div class="note-text mt-md">A byte is 8 bits.</div>

<!--
**Say:** bandwidth again, as for the disk at the detector: bytes per second. 3 926 142 bytes ÷ 12 500 000 bytes a second = 0.31 s.
**Say:** now the room's Wi-Fi from the board: 31.4 Mbit ÷ its speed in Mbit/s.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Time to Move One **Terabyte**

<div class="note-text">10¹² bytes ÷ 12.5 MB/s = 80 000 s = 22 hours. The axis is logarithmic.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_move_1tb.svg">

<!--
**Say:** 100 Mbit/s: 22 hours; 1 Gbit/s: 2.2 hours; 100 Gbit/s: 80 s. A petabyte, a thousand terabytes, on a link of 100 Gbit/s: 22 hours again.
(~2 min)
-->

---
class: fill
hideInToc: true
---

# The Shortest Possible Round Trip to **CERN**

<div class="grid-side gap-md mt-sm fig-fill">

<div>

<FormulaSteps steps="
  \text{time} = \frac{\text{distance}}{\text{speed}}
  = \frac{1645 \; \text{km}}{200\,000 \; \text{km/s}}
  = 8.23 \; \text{ms}
  \times \, 2 = 16.5 \; \text{ms}
" />

<div class="note-text mt-md">A round trip is there and back. Light in glass fibre travels at about 200 000 km/s.</div>

</div>

<img class="fig fig-fill" src="/figures/viz_p13_light.svg">

</div>

<!--
**Say:** Vilnius to CERN is 1645 km along the surface. No link answers from CERN in less than 16.5 ms, whatever its bandwidth.
**If asked:** glass slows light by its refractive index, about 1.45: 299 792 km/s ÷ 1.45 = 207 000 km/s.
(~2 min)
-->

---
hideInToc: true
class: live
---

# The Round Trip to CERN, **Measured**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## 🍎 **macOS · zsh**

```text
$ ping -c 4 cern.ch
64 bytes from ...: icmp_seq=0 time=41.9 ms
round-trip min/avg/max = 41.9/42.0/42.1 ms
```

</div>

<div class="card card-primary pad-compact">

## 🪟 **Windows · Git Bash**

```text
$ ping cern.ch
Reply from ...: bytes=32 time=42ms
Minimum = 42ms, ... Average = 42ms
```

</div>

</div>

<div class="note-text mt-md">The measured 42 ms is more than the 16.5 ms that light allows.</div>

<!--
**Prepared:** a terminal open; if `ping` gets no answer on the room's network, show the recorded lines on the slide.
**Say:** `ping` sends a small packet and times the answer.
**Live:** run the command of the lecturer's system and compare with 16.5 ms.
**Say:** the cable does not run straight and every router, a box that passes packets on, adds a little; a faster link does not shorten this wait.
**If asked:** on macOS `ping` runs until Ctrl-C without `-c 4`; on Windows it stops after four answers. The times shown are one run on the course's workstation on 22 December 2026 (four answers, 41.9 to 42.1 ms), written in each system's format; rerecord on both systems before the lecture.
**If asked:** a read from memory takes about 100 ns, 420 000 times less.
(~1.5 min)
-->

---
hideInToc: true
---

# One Request per Row of the **File**

<QuickCheck>
<template #task>

91 583 requests, one per row, 42 ms each: how long?

</template>
<template #answer>

91 583 × 0.042 s = 3846 s = 64 min.

</template>
</QuickCheck>

<!--
**Say:** one request for the whole file waits once: 0.042 s, then 0.314 s of sending, 0.36 s.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# A File in Packets from Vilnius to **CERN**

<div class="note-text">A packet is about 1500 bytes sent on its own. Routers, the diamonds, pass it on.</div>

<PacketRoute src="p13_route" :size-bytes="3926142" :rtt-ms="42" :mbit="100" class="fig-fill mt-sm" />

<!--
Skip if late.
**Do:** opens on 3.9 MB at 100 Mbit/s: 0.36 s, sending the larger part.
**Do:** bandwidth to 1 Gbit/s: 0.07 s, waiting the larger part.
**Do:** press "one request per row": 64 min, the quick check's number.
**Say:** two numbers describe a link: how much it carries a second, and how long one answer takes. The web was written at CERN to move documents between institutes: the proposal of the quote.
**If asked:** 0.042 + 0.314 = 0.36 s; 0.042 + 0.031 = 0.07 s. The file is 2618 packets; row by row it is 91 583 packets of about 43 bytes each, and a faster link does not shorten the 64 min.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# What a Batch System **Does**

<div class="note-text">A job is a program and its request for cores, memory and time.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_batch.svg">

<!--
**Say:** at a computing centre hundreds of users share thousands of cores; a program, the batch system, decides who runs where: a job script asks for commands, cores, memory and time, waits in the queue, starts on a free node, one computer of the centre, and writes its output to a log file. A job that passes its time or memory limit is stopped. Slurm is the batch system at many universities, HTCondor at CERN.
(~2 min)
-->

---
hideInToc: true
class: "fill cern"
---

# The Worldwide LHC Computing **Grid**

<div class="note-text">About 1.4 million cores and 1.5 exabytes at over 170 sites in 42 countries (home.cern/science/computing/grid).</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p13_tiers.svg">

<!--
**Say:** a grid: computing centres in many countries joined to run jobs and store data as one. A tier is a centre's role: Tier 0 is the CERN Data Centre, 10 000 servers and 450 000 cores, with all raw data on tape and the first reconstruction; fifteen Tier 1 centres keep second copies and reprocess; about 170 Tier 2 sites, mostly universities, simulate and analyse. Every site runs a batch system of its own.
**If asked:** over 2 million tasks a day for more than 12 000 physicists; CERN gives about 20% of the resources.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Time to Copy the Data and to Send the **Job**

<div class="note-text">Each job runs at a site that holds its part of the data.</div>

<JobToData src="p13_jobs" size="pb" :mbit="100000" :jobs="1" class="fig-fill mt-sm" />

<!--
**Do:** opens on 1 PB, 100 Gbit/s, one job: 93 days for the job.
**Do:** jobs to 10 000: the job sent to the data 13 min, the data copied first 22.4 h.
**Do:** press 3.9 MB: both under half a second.
**Say:** a catalogue says which site holds which file; each job is sent to a site that has its input. Split by files, compute where the data is, merge the outputs: the room's pairs again. Among thousands of jobs some fail and are sent again, so a job must be safe to run twice.
**If asked:** with one job the copy takes 94 days, nearly all of it reading; with 10 000 jobs 22.2 of the 22.4 h are the copy; at 3.9 MB the copy is the faster, one round trip fewer. The reading rate is this deck's file read and summed in plain Python on one core; the model has no queue. LHCb's system is called DIRAC.
(~3.5 min)
-->
---
hideInToc: true
---

# Amdahl's Law on 1.4 Million **Cores**

<FormulaSteps steps="
  \text{one job,} \; f = 0.95 \text{:} \; \frac{1}{0.05 + 0.95 \div 1\,400\,000} = 20.0
  \text{jobs:} \; \frac{2\,000\,000 \; \text{a day}}{86\,400 \; \text{s}} = 23 \; \text{finished a second}
" />

<div class="note-text mt-md">The law limits one job. The grid runs many such jobs side by side.</div>

<!--
Skip if late.
**Say:** one run with 5% that does not split ends 20 times sooner on the whole grid, as on 16 384 cores.
**Say:** the grid's two million jobs a day each run on a few cores, and none waits for another's result, so the ceiling of 20 holds for each job and not for the day.
(~1.5 min)
-->

---
hideInToc: true
---

<VideoPlayer src="WLCG_Grid_Live.mp4" credit="CERN, OPEN-VIDEO-2018-041-001" autoplay />

<!--
**Say:** transfers between the sites in August 2017; the counters at the lower left show about 365 000 running jobs.
(~1.5 min)
-->

---
hideInToc: true
---

# What the Cut at 6000 MeV/c **Changes**

<div class="card card-primary pad-compact table-compact mt-md">

| | no cut | PT > 6000 |
|--|--|--|
| candidates | 91 583 | 3649 |
| purity | 39% | 81% |
| z | 80 | 68 |
| ± of the yield | 1.4% | 2.5% |

</div>

<div class="note-text mt-md">The efficiency is 11.1%, so 89% of the D⁰ are lost.</div>

<!--
**Say:** the answer to the opening question: the cut at 6000 makes the file 25 times smaller and the peak purer, 81% against 39%. It loses 89% of the D⁰, z falls from 80 to 68, and the ± of the yield grows from 1.4% to 2.5%.
**Say:** 6000 is best in none of the three columns of the demo; it was chosen by hand, for a file 25 times smaller.
(~1.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Trigger | name the chip at each level and give a cut's four counts |
| Cores | get f from two timed runs and predict a third |
| Machines | estimate a transfer and say why a job goes to the data |

</div>

<!--
**Say:** in full: why a trigger exists and which chip decides at each level; parallel against sequential work and a loop timed on one process and on four; a transfer time from size, bandwidth and round trip, and what a million cores do for one job.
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

# One LHCb Collision, from the Detector to a **File**

<img class="fig mt-lg" src="/figures/viz_p13_collision_chain.svg">

<!--
**Say:** the path in 2022–2026: 30 MHz of crossings, about 500 graphics cards kept 1 in 30, the second level, about 10 GB a second to storage, Tier 0, the grid, a file of 91 583 rows and 3.9 MB, a laptop: 0.36 s to fetch, a millisecond to sum.
**If asked:** the chain shows LHCb's trigger of 2022–2026; the masterclass file holds collisions of 2011 (the portal's masterclass page; LHCb's masterclass proceedings say 2012), when the first level was hardware: below 1.1 MHz, then software that stored about 3 kHz.
-->

---
hideInToc: true
---

# Kept Share, Efficiency, Purity and z at Five **Cuts**

<div class="card card-primary pad-compact table-compact mt-md">

| Cut (MeV/c) | Kept share | Efficiency | Purity | z | ± of N<sub>sig</sub> |
|--|--|--|--|--|--|
| none | 100% | 100% | 39.4% | 80 | 1.4% |
| 3 000 | 53.1% | 74.6% | 51.2% | 88 | 1.4% |
| 4 000 | 18.3% | 40.2% | 69.6% | 95 | 1.5% |
| **6 000** | **3.98%** | **11.1%** | **80.8%** | **68** | **2.5%** |
| 7 000 | 2.26% | 6.4% | 81.6% | 53 | 3.3% |
| 10 000 | 0.55% | 1.29% | 73.1% | 19 | 8.0% |

</div>

<div class="note-text mt-md">In bold: the cut of the opening slide.</div>

---
hideInToc: true
---

# Means of Two Parts Against the Mean of All **PT**

<div class="card card-primary pad-compact table-compact mt-md">

| Rows | Count | Sum of PT (MeV/c) | Mean (MeV/c) |
|--|--|--|--|
| first 10 000 | 10 000 | 34 748 053 | 3474.8 |
| the other 81 583 | 81 583 | 281 115 136 | 3445.8 |
| all | 91 583 | 315 863 189 | 3448.9 |

</div>

<div class="note-text mt-md">The mean of the two means: 3460.3. Sums and counts merge from parts; means do not.</div>

---
hideInToc: true
---

# The Sum Changes in the Last **Digits**

<div class="card card-primary pad-compact table-compact mt-md">

| Added | Sum of PT (MeV/c) |
|--|--|
| row by row, one loop | 315 863 189.718998 |
| four quarters, then the four parts | 315 863 189.7190018 |
| exactly, rounded once | 315 863 189.719 |

</div>

<div class="note-text mt-md">A float keeps about 16 digits; a different order of additions rounds differently.</div>

---
hideInToc: true
---

# Half of 1.4 Million Cores for One **Job**

<FormulaSteps steps="
  \text{the two terms equal if} \; 1 − f = f \div \text{cores} \approx \frac{1}{1\,400\,000} = 0.000\,000\,7
  \text{then speed-up} = \frac{1}{2 \div 1\,400\,000} = 700\,000
" />

<div class="note-text mt-md">For half the speed-up, the part that does not split must be only 0.7 s of a million-second run.</div>

---
hideInToc: true
class: demo
---

# Access Times from a Register to **CERN**

<MemoryScale src="p13_memory" view="human" extras class="fig-fill mt-sm" />

<!--
**Do:** opens in human time, the hard disk and the other computer added: a register 1 second, RAM 5.6 minutes, a hard disk 1.1 years; Vilnius to CERN and back, 42 ms, 4.4 years.
-->

---
hideInToc: true
---

# The High-Luminosity LHC: 200 Collisions per **Crossing**

<div class="card card-primary pad-compact table-compact mt-md">

| | 2022–2026 | High-Luminosity LHC, from June 2030 |
|--|--|--|
| ATLAS, first level | 100 kHz within 2.5 µs | 1 MHz within 10 µs |
| CMS, first level | 110 kHz within about 4 µs | 750 kHz within 12.5 µs |

</div>

<div class="note-text mt-md">With more collisions per crossing, the first levels get more time and new FPGAs.</div>

---
hideInToc: true
---

# Clocks That Agree Within a Nanosecond: White **Rabbit**

<div class="card card-primary pad-compact table-compact mt-md">

| White Rabbit | |
|--|--|
| **under 1 ns** | between the clocks |
| **picoseconds** | precision |
| **10 km** | a typical link |
| **thousands** | of nodes |

</div>

<div class="note-text mt-md">White Rabbit has been part of the IEEE 1588 standard since 2019 (white-rabbit.web.cern.ch).</div>

---
hideInToc: true
---

# The CERN Open Hardware **Licence**

<div class="card card-primary pad-compact table-compact mt-md">

| Version 2, three variants | |
|--|--|
| **CERN-OHL-S** | strongly reciprocal |
| **CERN-OHL-W** | weakly reciprocal |
| **CERN-OHL-P** | permissive |

</div>

<div class="note-text mt-md">Anyone may use, study, modify and share a design under it (cern-ohl.web.cern.ch).</div>

---
hideInToc: true
---

# One Software Folder for Every Site: **CVMFS**

<div class="card card-primary pad-compact table-compact mt-md">

| CVMFS | |
|--|--|
| **`/cvmfs`** | one read-only folder |
| **HTTP** | from ordinary web servers |
| **on demand** | a file comes when read |
| **hashes** | every file checked |

</div>

<div class="note-text mt-md">Every grid site sees the same software (cernvm.cern.ch/fs).</div>

---
hideInToc: true
---

# Simulated Collisions: **Geant4**

<div class="card card-primary pad-compact table-compact mt-md">

| Geant4 | |
|--|--|
| **milli-eV** | thermal neutrons, the lowest energies |
| **100 TeV** | the highest, for some processes |
| **2003** | its first paper |
| **11.5** | release of 4 December 2026 |

</div>

<div class="note-text mt-md">Geant4 follows particles through matter step by step (geant4.web.cern.ch).</div>

---
hideInToc: true
---

# Quantum **Chips**

<div class="card card-primary pad-compact table-compact mt-md">

| What | Example |
|--|--|
| a quantum chip | Google Willow: 105 qubits, December 2024 |
| at CERN | the CERN Quantum Technology Initiative, quantum.cern |

</div>

---
hideInToc: true
---

<VideoPlayer src="Willow_Quantum_Chip.mp4" credit="Google Quantum AI, Meet Willow, our state-of-the-art quantum chip (2024), two excerpts" autoplay />

---
hideInToc: true
class: fill
---

# The First Website: **info.cern.ch**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p13_first_website.svg">

<div class="card card-primary pad-compact table-compact">

| When | What |
|--|--|
| March 1989 | Tim Berners-Lee's proposal at CERN |
| end of 1990 | the first web server and browser running at CERN |
| 30 April 1993 | the software put in the public domain |
| 2013 | the first website restored at info.cern.ch |

</div>

</div>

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
  question="A trigger keeps 100 000 of 40 million crossings a second. The share kept?"
  :options="['1 in 40', '1 in 400', '1 in 4000', '1 in 2.5']"
  :correct="1"
  explanation="40 000 000 ÷ 100 000 = 400: one crossing in 400."
/>

---
hideInToc: true
---

<MCQ
  question="Which chip gives the same delay for every decision?"
  :options="['A CPU', 'A graphics card', 'An FPGA', 'An SSD']"
  :correct="2"
  explanation="An FPGA is wired into one circuit: every block works at every tick of the clock, so the answer comes after the same number of ticks every time."
/>

---
hideInToc: true
---

<MCQ
  question="A cut keeps 8746 of 21 735 D⁰. Its efficiency?"
  :options="['18%', '40%', '60%', '2.5']"
  :correct="1"
  explanation="Efficiency: kept D⁰ ÷ all D⁰ = 8746 ÷ 21 735 = 40.2%."
/>

---
hideInToc: true
---

<MCQ
  question="90 s of a 100 s run split over 9 cores. The speed-up?"
  :options="['9', '4.5', '10', '5']"
  :correct="3"
  explanation="The 90 s become 10 s, the 10 s stay: 20 s in all. 100 ÷ 20 = 5; the ceiling is 1 ÷ 0.1 = 10."
/>

---
hideInToc: true
---

<MCQ
  question="1024 numbers are added in pairs. How many rounds?"
  :options="['512', '1023', '10', '32']"
  :correct="2"
  explanation="Each round halves the numbers left: 2¹⁰ = 1024, so 10 rounds."
/>

---
hideInToc: true
---

<MCQ
  question="1 GB over a link of 100 Mbit/s takes about how long?"
  :options="['8 s', '10 s', '22 h', '80 s']"
  :correct="3"
  explanation="100 Mbit/s ÷ 8 = 12.5 MB/s; 1000 MB ÷ 12.5 MB/s = 80 s."
/>
