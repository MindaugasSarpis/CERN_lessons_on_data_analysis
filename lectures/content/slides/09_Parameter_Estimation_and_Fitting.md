---
layout: cover
title: "Hardware, Fitting, Reproducibility"
---

# Dr. Mindaugas Šarpis

# Best Research and Data Analysis Practices from CERN

## Hardware, Fitting, Reproducibility

##### <span class="aims-badge">🔧 tool-agnostic · ♻️ reproducibility</span>

<!--
**Ask:** who has drawn a trend line in a spreadsheet? Where did its two numbers come from?
**Say:** three parts: how a computer does the sums, on a CPU, a GPU or an FPGA; then, on a weather station's log, how a fit answers a question, with how sure it is; and how to make the answer rebuildable with one command.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Part 1 · **Hardware**

Transistors, processors and memory, and the chips of the LHC triggers.

<!--
**Say:** the parts of a computer and what they are made of; then the chips that do the sums, and how the LHC experiments use them.
(~0.5 min)
-->
---
hideInToc: true
---
# The Main Parts of a **Computer**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Part | What it does | In this laptop, an Apple M2 Pro |
| --- | --- | --- |
| CPU | runs a program, one step after another | 12 cores |
| GPU | one step on many numbers at once | 19 cores |
| memory (RAM) | holds what is being worked on | 16 GB |
| storage (SSD) | keeps files when the power is off | 1 TB |
| network | reaches other computers | Wi-Fi, Ethernet |

</div>

<!--
**Say:** every computer, from a phone to a CERN server, has these parts. The CPU does the work step by step; memory holds the numbers it works on, and loses them at power-off; storage keeps the files. The GPU, first built for pictures, does one step on many numbers at once.
**Ask:** how much memory has your laptop? Write the smallest and the largest in the room on the board.
(~2 min)
-->

---
hideInToc: true
---
<VideoPlayer src="Laptop_CPU_Teardown.mp4" autoplay />

<!--
**Say:** a laptop opened down to its processor: performance and efficiency cores, graphics cores, cache; six transistors make one AND gate.
**If asked:** Branch Education, "How do Transistors Build into a CPU?" (2025), an excerpt.
(~2.5 min)
-->

---
hideInToc: true
---
# Transistors and Logic **Gates**

<div class="grid-3 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **A switch**

Gate on: current flows, **1**. Off: **0**.

</div>

<div class="card card-primary card-glass pad-compact">

## **Gates**

Two in a row: AND. Side by side: OR.

</div>

<div class="card card-primary card-glass pad-compact">

## **Count**

M2 Pro: **40 billion**. Intel 4004 (1971): **2 300**.

</div>

</div>

<!--
**Say:** a transistor is a switch with no moving parts: a small voltage on its gate opens or closes a channel in silicon. Two switches in a row pass current only when both are on: that is AND. Logic gates, then adders, then a whole CPU, all from switches. Fifty years took the count from a few thousand to tens of billions on one chip.
(~2 min)
-->

---
hideInToc: true
---
<VideoPlayer src="Transistor_FinFET_Switch.mp4" autoplay />

<!--
**Say:** one transistor of today, a FinFET: the gate wraps a thin fin of silicon. 1 V on the gate opens the channel, 0 V closes it.
**If asked:** Branch Education, "How do Transistors Build into a CPU?" (2025), an excerpt.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# Transistors per Chip, 1971–**2024**

<div class="note-text">Each mark on the axis is ten times the one below: 2 300 in 1971, 208 billion in 2024.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_hardware_transistors.svg">

<!--
**Say:** the number of transistors on one chip has doubled about every two years since 1971: Moore's law. On an axis where each step is ten times the one before, steady doubling is a straight line.
**Ask:** how many doublings from 2 300 to 208 billion? About 26: 2 to the 26th is 67 million, and 2 300 × 67 million is about 150 billion.
(~2 min)
-->

---
hideInToc: true
---
<VideoPlayer src="EUV_Machine_3D.mp4" autoplay />

<!--
**Say:** ASML's EUV machine, opened: the photomask goes in, a 300 mm wafer goes onto its stage, mirrors carry the 13.5 nm light from the mask to the wafer, and the stage steps one design about 100 times across the wafer in 18 seconds.
**If asked:** Branch Education, "The EUV Photolithography System" (2025), made with input from ASML, an excerpt; the tin-droplet light source is in another part of the same video.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# The Memory **Hierarchy**

<div class="note-text">Each level away from the CPU is larger and slower: an SSD read takes about 300 000 register reads.</div>

<MemoryScale class="fig-fill mt-sm" />

<!--
**Do:** start on "time": registers, cache, RAM, SSD on an axis where each mark is ten times the one before. Press "in human time": if a register read took 1 second, RAM would take 5.6 minutes and the SSD 3.9 days. Press "+ hard disk, network": a hard disk 1.1 years, one round trip Vilnius–CERN 4.9 years. Optionally "size": the slow levels are the large ones.
**Say:** the CPU waits for numbers more often than it computes. Close to it, a little fast memory; far from it, a lot of slow memory.
(~2.5 min)
-->

---
hideInToc: true
---
<VideoPlayer src="DRAM_Cell_1T1C.mp4" autoplay />

<!--
**Say:** one bit of RAM is one transistor and one capacitor: charged is 1, empty is 0. The charge leaks, so every cell is refreshed many times a second.
**If asked:** Branch Education, "How does Computer Memory Work?" (2024), an excerpt.
(~2 min)
-->

---
hideInToc: true
---

# A Laptop CPU and a Graphics **Card**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

| | Laptop CPU | Graphics card |
| --- | --- | --- |
| Model | Apple M2 Pro | Nvidia RTX 4090 |
| Cores | 12 | 16&nbsp;384 |
| A core | fast, any program | simple |
| Good at | different steps | one step, many numbers |
| Memory | shared, 16 GB | own, 24 GB |

</div>

<img src="/figures/gpu1.webp" class="rounded" style="display:block;margin:0 auto;max-height:260px;">

</div>

<div class="note-text mt-md">GPU: graphics processing unit. The chips marked VRAM are its memory.</div>

<!--
**Say:** the GPU was built for pictures: millions of pixels, each computed the same way at once. A GPU core does not run Python; a program hands the card an array and one operation, and the card applies it to every element. The data is copied to the card first.
**Ask:** which of the two would you give a sum over a million numbers?
**If asked:** the numbers are the makers' specifications; CUDA cores are Nvidia's name for its small cores.
(~2 min)
-->

---
hideInToc: true
---

<VideoPlayer src="CPU_vs_GPU_Demo.mp4" autoplay />

<!--
**Say:** a CPU paints a picture one dot after another; a GPU fires all the dots at once. The same picture, the work split differently.
(~2 min)
-->

---
hideInToc: true
---
# Parallel and Sequential **Work**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Work | Each step needs | On many cores |
| --- | --- | --- |
| brighten 12 million pixels | only its own pixel | **all at once** |
| 1 % interest for 12 months | last month's balance | **one after another** |

</div>

<div class="note-text mt-md">100 € → 101.00 → 102.01 → 103.03 → … → 112.68 € after 12 months.</div>

<!--
**Say:** brightening a photo multiplies every pixel by the same number; no pixel needs another, so a GPU gives each its own core. A savings account grows by 1 % a month: each month starts from last month's balance, so the months run one after another however many cores there are.
**Ask:** which kind of work is a sum of a million numbers? It looks like the account, one addition after another, yet it splits: added in pairs.
(~2.5 min)
-->

---
hideInToc: true
---
<VideoPlayer src="GPU_vs_CPU_Ship_Jet.mp4" autoplay />

<!--
**Say:** a GPU is a cargo ship, 10 000 cores carrying a large load slowly; a CPU is a jet, a few fast cores that can go anywhere.
**If asked:** Branch Education, "How do Graphics Cards Work?" (2024), an excerpt.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# A Sum in Parallel: Pairwise **Addition**

<PairSum class="fig-fill mt-sm" />

<!--
**Do:** press "next round" three times: 4 5 14 8, then 9 22, then 31. Then move the slider to 32 numbers and press "all rounds": 5 rounds.
**Say:** a sum looks like the savings account, but it splits: one core adds the eight numbers one after another, seven additions in a row. Many cores each add one pair at the same time; the pairs' sums are added in pairs again. For a million numbers that is 20 rounds, since 2 to the 20th, 1 048 576, is the first power of two above a million.
**Ask:** what has to happen between two rounds? Every core waits for the others: the rounds themselves run one after another.
(~3 min)
-->

---
hideInToc: true
---
# Amdahl's **Law**

<div class="card card-primary card-glass pad-compact mt-md">

A fraction p of the work runs in parallel on N cores, the rest, 1 − p, one step after another:

$$S(N) = \frac{1}{(1 - p) + p / N}, \qquad S(\infty) = \frac{1}{1 - p}$$

</div>

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| p | 12 cores | 16 384 cores | any number |
| --- | --- | --- | --- |
| 95 % | 7.74 | 19.98 | at most 20 |

</div>

<!--
**Say:** S is the speed-up: the time on one core divided by the time on N cores. The parallel part shrinks to p/N, the sequential part stays 1 − p. With 95 % parallel, 12 cores give 7.74 times, 16 384 cores 19.98 times, and no number of cores more than 20: the 5 % that cannot be split sets the limit.
**If asked:** Gene Amdahl, 1967.
(~2 min)
-->

---
hideInToc: true
class: fill
---
# Speed-Up Against the Number of **Cores**

<AmdahlLaw class="fig-fill mt-sm" />

<!--
**Do:** start at p = 95 %, N = 12: 7.74. Press 16 384: 19.98, almost the ceiling of 20: 1365 times the cores for 2.6 times the speed-up. Press 99 %: the ceiling rises to 100, and 16 384 cores give 99.4. Press 50 %: at most 2 on any machine.
**Say:** both axes are logarithmic: each mark is ten times the one before. The dotted line is everything in parallel, S = N; every real program bends away from it towards its ceiling, set by the part that cannot be split.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The **FPGA**: Logic Wired for One Computation

<img class="fig fig-fill mt-sm" src="/figures/viz_hardware_fpga.svg">

<div class="note-text mt-sm">FPGA: field-programmable gate array. The same delay every time; a new file rewires it. An ASIC is wired once, for good.</div>

<!--
**Say:** an FPGA has no program that runs step by step. Loading a file connects its logic blocks into one circuit: here four energies added and the sum compared with a threshold. All blocks work at every tick of its clock, so the answer comes after the same few steps, every time.
**Ask:** what would you want from a chip that has to decide about 40 million collisions a second?
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Trigger Chains of ATLAS, CMS and **LHCb**

<img class="fig fig-fill mt-sm" src="/figures/viz_hardware_collision_path.svg">

<div class="note-text mt-sm">ATLAS, CMS: FPGAs keep 1 crossing in 400. LHCb, since 2022: about 500 GPUs see all crossings with colliding bunches.</div>

<!--
**Say:** the bunches of the LHC cross every 25 ns, 40 million times a second. ATLAS and CMS decide in FPGAs within 2.5 to 4 µs and keep 100 000 a second; a farm of CPUs then keeps a few thousand (ATLAS: about 3000). LHCb dropped its hardware trigger in 2022: about 500 graphics cards reconstruct all crossings with colliding bunches, 30 million a second, 5 TB a second, and keep about one in 30 to 60.
**Ask:** a decision every 25 ns, the same delay every time: which kind of chip could do it? Keep the answer for the end of the part.
**If asked:** sources in the lecture notes: the ATLAS Run 3 papers, CMS trigger talks, LHCb's Allen paper (2020).
(~4 min)
-->

---
hideInToc: true
---
# The Data: K⁻π⁺ Pairs from **LHCb**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| What | Value |
| --- | --- |
| candidates | 91 583 kaon–pion pairs |
| mass M | of the pair, MeV/c²; a peak at the D⁰ mass, 1865 |
| transverse momentum pT | across the beam, MeV/c |
| source | CERN Open Data Portal, LHCb masterclass, record 401 |

</div>

<div class="note-text mt-md">A trigger keeps a candidate only if it passes a cut, decided in microseconds.</div>

<!--
**Say:** a real LHCb file. Each row is a pair of a kaon and a pion found together; the mass of the pair is computed from their momenta. Pairs from a D⁰ meson give a mass near 1865 MeV/c²; random pairs give any mass. pT is the momentum across the beam: particles from heavy decays tend to carry more of it.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# A Trigger Cut on **pT**

<TriggerCut class="fig-fill mt-sm" />

<!--
**Do:** start at "none": the peak on a broad layer of random pairs, S/B = 0.78, all 91 583 kept. Press 3000, 4000, 6000: half the candidates go at 3000, 4 % are left at 6000, and S/B rises to 4.95. Point at "11.2 % of the D⁰", then drag on to 10 000: S/B falls back to 3.13, and only 271 D⁰ are left.
**Say:** D⁰ decays carry more momentum across the beam than random pairs: 4165 against 3232 MeV/c on average. A cut on pT lowers the rate a disk must take and makes the peak stand out, but it also throws signal away: a trigger trades rate and purity against what is lost.
**If asked:** the file itself was already selected: almost nothing lies below 2500 MeV/c, so cuts up to there change nothing. B is a straight line through the side bands; S is what the window holds above it.
(~3 min)
-->

---
hideInToc: true
---
<VideoPlayer src="WLCG_Grid_Live.mp4" autoplay />

<!--
**Say:** the data does not stay at CERN: the Worldwide LHC Computing Grid runs about 365 000 jobs at once on 800 000 cores around the world.
**If asked:** CERN, OPEN-VIDEO-2018-041-001, © CERN.
(~1.5 min)
-->

---
hideInToc: true
---

# Four Kinds of **Chips**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Chip | Built for | Example |
| --- | --- | --- |
| **CPU** | a few long chains of different steps | reading a file line by line; a software trigger |
| **GPU** | one step on millions of numbers | brightening a photo; LHCb's first trigger |
| **FPGA** | one fixed computation, rewirable, a fixed delay | the Level-1 trigger of ATLAS and CMS |
| **ASIC** | one computation, for good | a detector's readout chips |

</div>

<!--
**Say:** the question is never which chip is fastest, but which one suits the work: how many numbers, how independent, and how soon the answer is due.
**Say:** back to the collisions: the FPGAs decide first, with a fixed delay; LHCb's GPUs reconstruct every crossing; a farm of CPUs keeps the last few thousand a second. A GPU pays for one step on millions of independent numbers, not for small data, where copying to the card costs more than the sum, nor for steps that need the last, nor for a Python loop.
**Ask:** a straight line through ten points: which chip? The laptop's CPU, in microseconds.
(~2 min)
-->
---
hideInToc: true
---
# Current Directions in **Hardware**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| What | Example |
| --- | --- |
| the gate all around the channel | TSMC's "2 nm" chips, 2025 |
| several chips in one package | Nvidia B200: two dies, 208 billion transistors |
| quantum chips | Google Willow: 105 qubits, 2024 |
| more collisions at CERN | High-Luminosity LHC from about 2030 |

</div>

<!--
**Say:** transistors stop shrinking as fast, so chips grow sideways and upwards: several dies in one package, layers stacked. Quantum chips solve a few kinds of problems far faster, not everything. At CERN the High-Luminosity LHC brings up to 200 collisions per crossing: the triggers of ATLAS and CMS get new FPGAs and a later decision, and LHCb keeps its GPUs.
**If asked:** "2 nm" is a name, not a size: the smallest repeating distances on such a chip are tens of nanometres.
(~2 min)
-->

---
hideInToc: true
---
<VideoPlayer src="Willow_Quantum_Chip.mp4" autoplay />

<!--
**Say:** a quantum chip computes with qubits, cooled close to absolute zero. Willow (Google, December 2024) has 105; its errors fall as more qubits are joined into one logical qubit.
**If asked:** Google Quantum AI, "Meet Willow" (2024), two excerpts.
(~2.5 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

A billion numbers added in pairs: how many rounds?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

**30**: 2³⁰ = 1 073 741 824, the first power of two above a billion.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** each round halves the count: 10 rounds to a thousand, 20 to a million, 30 to a billion.
(~1 min)
-->

---
layout: section
hideInToc: true
---
# Part 2 · **Fitting**

A straight line through ten yearly means, found by gradient descent, and its uncertainty.

<!--
**Say:** the second part: one weather station's log, and a fit that says whether it got warmer, and how sure that is. The fit is found by walking downhill; the maths for it comes first, on four numbers.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: an Hourly Weather **Log**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary card-glass pad-compact">

## **The first rows of `weather.csv`**

```text
time,temp_c,humidity_pct,wind_ms
2016-01-01T00:00,-4.4,93,2.5
2016-01-01T01:00,-4.8,95,2.6
...
```

</div>

<div class="card card-primary card-glass pad-compact table-compact">

## **In numbers**

| What | Count |
|--|--|
| hours, 2016 to 2025 | 87 672 |
| `temp_c` = −999 | 120 (22–26 July 2019) |
| measured hours | 87 552 |
| their mean | 7.16 °C |

</div>

</div>

<div class="note-text mt-md">From the station's operator, as received; never edited.</div>

<!--
**Say:** one weather station, one row per hour for ten years: the time, the temperature in °C, the relative humidity in %, the wind in m/s. −999 is the station's mark for "no reading": the sensor was down for five days in July 2019. Every number of the fit comes from the 87 552 measured hours.
**If asked:** 87 672 = 3653 days × 24; the ten years hold three leap days.
(~2 min)
-->
---
hideInToc: true
class: fill
---

# Yearly Means, 2016–**2025**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

The mean of each year of the weather log, 2016 to 2025.

</div>

<div class="card card-primary card-glass pad-compact">

2017 → 2023: **+1.80 °C**

</div>

<div class="card card-primary card-glass pad-compact">

2023 → 2025: **−2.33 °C**

</div>


</div>

<img class="fig" src="/figures/viz_fitting_year_means.svg">

</div>

<!--
**Ask:** hands up: warmer, colder, cannot tell?
**Say:** two years picked from ten give any answer we like. A line through all ten gives one number, and the lecture ends with that number and how sure it is.
**If asked:** the dashed line is the mean of all 87 552 hours, 7.16 °C.
(~2 min)
-->

---
hideInToc: true
layout: quote
---

# All models are wrong but some are **useful**.
George E. P. Box, *Robustness in the Strategy of Scientific Model Building* (1979)

<!--
**Say:** a model is a formula with numbers left open; the data choose them. No model is the truth, but a good one says whether it got warmer.
(~0.5 min)
-->

---
hideInToc: true
---

# One Parameter, Four **Values**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

## **21 July 2019, 20:00 to 23:00**

| 20:00 | 21:00 | 22:00 | 23:00 |
| --- | --- | --- | --- |
| 27.3 °C | 25.6 °C | 24.6 °C | 23.6 °C |

</div>

<div class="card card-primary card-glass pad-compact mt-md">

A guess by eye: 25 °C or 26 °C.

</div>

<!--
**Say:** the smallest fit there is: a model with one number, μ, for four values. Before any formula, a guess by eye.
**Ask:** hands up for 25, hands up for 26. Why?
(~1.5 min)
-->
---
hideInToc: true
class: fill
---
# The Miss of Each **Value**

<div class="note-text">Miss = value − guess: above the line a plus, below a minus.</div>

<MissSquares stage="misses" class="fig-fill mt-sm" />

<!--
**Say:** for each hour, how far the guess of 25 °C is off: +2.3, +0.6, −0.4, −1.4. Two hours lie above it, two below.
**Do:** press "26": every miss changes, and only 20:00 stays above the line.
**Ask:** which hour does 25 °C miss most?
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# The Sum of Squared **Misses**

<div class="note-text">The misses cancel (+1.1); their squares do not. S(μ) = Σ (yᵢ − μ)².</div>

<MissSquares stage="squares" class="fig-fill mt-sm" />

<!--
**Say:** a plain sum lets a miss above cancel a miss below: two hours 10 °C off on either side would add up to 0. Squares are never negative, and a large miss counts most: 2.3 squared is more than four times 0.6 squared. S is the measure of the miss; the best guess makes it smallest.
**Do:** drag the slider: the large squares grow faster than the small ones shrink. Press "26": 9.57; "25": 7.77.
(~2 min)
-->

---
hideInToc: true
class: fill
---
# S as a Function of **μ**

<div class="note-text">A parabola, lowest at the mean of the four: 101.1 / 4 = 25.275.</div>

<MissSquares class="fig-fill mt-sm" />

<!--
**Do:** press "25": the tangent falls, −2.2; "26": it rises, +5.8; then "the mean": the dot sits at the bottom, the tangent is flat, and the misses add up to 0.
**Say:** S is a parabola in μ, with one lowest point, at the mean of the four hours.
**If asked:** S(μ) = 7.4675 + 4 (μ − 25.275)²: four hours, so the parabola rises four times as fast as one square.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# The **Derivative**

<div class="note-text">The slope of the secant, (S(μ + h) − S(μ)) / h, becomes the slope of the tangent as h shrinks.</div>

<SecantTangent class="fig-fill mt-sm" />

<!--
**Do:** start at h = 1: the secant slope is +1.8, the wrong sign, because the far point lies past the bottom. Press 0.1, 0.01, 0.001: −1.8, −2.16, −2.196; the secant turns onto the tangent, slope −2.2. Then drag the point: right of 25.275 the slope is positive, at 25.275 it is 0.
**Say:** the derivative is the slope of the curve at one point: how much S changes per unit of μ, for a very small step. Negative: S falls as μ grows; zero: the bottom.
**If asked:** for this parabola the secant differs from the tangent by exactly 4h.
(~2.5 min)
-->

---
hideInToc: true
---

# The Derivative of a **Square**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **One term,** $d = y - \mu$

$$(d - h)^2 - d^2 = -2dh + h^2$$

Divide by h: $-2d + h$. Let h shrink:

$$\frac{d}{d\mu}(y - \mu)^2 = -2\,(y - \mu)$$

</div>

<div class="card card-primary card-glass pad-compact">

## **Checked**

<div v-click>

y = 27.3, μ = 25: d = 2.3

(2.29² − 2.3²) / 0.01 = −4.59 = −4.6 + 0.01

</div>

<div v-click>

All four hours:

$$\frac{dS}{d\mu} = -2\sum_i (y_i - \mu) = -2 \times 1.1 = -2.2$$

</div>

</div>

</div>

<!--
**Say:** raising μ by h shrinks every miss by h. The square changes by −2dh plus h², and the h² vanishes as h shrinks. A sum of terms has the sum of their derivatives.
**Do:** two clicks: one hour by the nudge, then all four by the rule; the nudge of the previous slide gave −2.196.
(~3 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

Values 1, 2 and 6: which μ makes S smallest, and what is S there?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

**3**, the mean: 4 + 1 + 9 = **14**.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**If asked:** (1 − 3)² + (2 − 3)² + (6 − 3)² = 4 + 1 + 9. The middle value, 2, gives 1 + 0 + 16 = 17.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Gradient **Descent**

Steps against the slope of S, repeated until it is flat.

<!--
**Say:** the derivative says which way S falls. Step that way, a little, and repeat. A computer finds the best fit of almost any model this way; the same idea trains every neural network.
(~0.5 min)
-->

---
hideInToc: true
---

# The Update **Rule**

<div class="card card-primary card-glass pad-compact mt-md">

## **Gradient descent**

$$\theta \;\leftarrow\; \theta - \eta\,\frac{dS}{d\theta}$$

</div>

<div class="grid-3 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## θ

the number being fitted: μ now, a and b later

</div>

<div class="card card-primary card-glass pad-compact">

## η

the **step size** (learning rate), chosen by hand

</div>

<div class="card card-primary card-glass pad-compact">

## −dS/dθ

downhill; it shrinks near the bottom

</div>

</div>

<!--
**Say:** where the slope is negative, θ grows; where positive, θ shrinks: always downhill. The steps shorten on their own, because the slope goes to zero at the bottom.
**If asked:** "gradient" is the list of all partial derivatives; for one parameter it is the derivative.
**If asked:** machine learning calls the number it minimises the loss; here it is S.
(~2 min)
-->

---
hideInToc: true
---
<VideoPlayer src="Gradient_Descent_3B1B.mp4" autoplay />

<!--
**Say:** the same idea in many dimensions: a ball rolling downhill, steps that shrink as the slope flattens; a surface can have several valleys, and the walk finds the one it starts in.
**If asked:** 3Blue1Brown, "Gradient descent, how neural networks learn", a 56-second excerpt with his credit.
(~1 min)
-->

---
hideInToc: true
class: fill
---
# The Step Size **η**

<DescentSteps class="fig-fill mt-sm" />

<!--
**Do:** η = 0.1: press "step" five times: 24.22, 25.064, 25.233, 25.267, 25.273. Then 0.2 (zigzags, settles), 0.25 (swings for ever between 20 and 30.55), 0.3 (flies off), 0.01 (creeps).
**Say:** each step multiplies the gap to the mean by the same factor, 1 − 8η: between 0 and 1 it settles, between −1 and 0 it zigzags and settles, below −1 it flies off. 8 is how fast the slope of S changes, twice the four hours.
**Ask:** before each run: will it settle, swing or fly off?
(~3 min)
-->

---
hideInToc: true
---

# The Minimum of S Is the **Mean**

<div class="card card-primary card-glass pad-compact mt-md">

## **At the bottom the derivative is zero**

$$\frac{dS}{d\mu} = -2\sum_{i=1}^{N} (y_i - \hat\mu) = 0 \quad\Longrightarrow\quad \sum_i y_i = N\hat\mu \quad\Longrightarrow\quad \hat\mu = \frac{1}{N}\sum_i y_i$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **Four hours**

$\hat\mu$ = 101.1 / 4 = **25.275 °C**

</div>

<div class="card card-primary card-glass pad-compact">

## **Ten years**

$\hat\mu$ = 71.60 / 10 = **7.16 °C**

</div>

</div>

<div class="card card-primary card-glass pad-compact mt-md">

$\hat\mu$, "mu hat": the value the data choose.

</div>

<!--
**Say:** setting the derivative to zero turns "find the lowest point" into an equation. Its solution is the mean, for any data: the mean is the number with the smallest sum of squared misses. The yearly means give 7.16, the mean of the log.
(~2 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

Start at μ = 20 with η = 0.2: does it settle?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

**Yes, zigzagging**: each step multiplies the gap by 1 − 8 × 0.2 = −0.6.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**If asked:** η = 0.25 swings forever (−1); η = 0.3 flies off (−1.4).
(~1 min)
-->

---
layout: section
hideInToc: true
---
# Fitting a **Line**

Two parameters: S over the slope and the intercept is a surface.

<!--
**Say:** the same walk downhill, now for a line: a slope and an intercept, so S is a surface, not a curve.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# Two Models: Constant and **Linear**

<div class="card card-primary card-glass pad-compact mt-sm">

Open numbers: μ for the flat line; a and b for the sloped one. **Fitting** finds their best values.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_two_models.svg">

<!--
**Say:** a parameter is a number the formula leaves open. x is the year counted from 2016.
**Ask:** in the right panel, what do a and b mean? a: °C per year; b: the value of the line in 2016.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# S for Two Trial **Lines**

<div class="card card-primary card-glass pad-compact mt-sm">

$f(x) = a\,x + b$, x = years since 2016; grey: the misses.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_guesses.svg">

<!--
**Say:** the grey sticks are the misses; S adds up their squares, as for the four hours: A 4.45, B 6.19. B misses 2025 by 1.62 °C: 2.62 of its 6.19.
**Ask:** where would you move line B to lower its χ²?
(~1.5 min)
-->

---
hideInToc: true
---

# Gradient Descent for Two **Parameters**

<div class="card card-primary card-glass pad-compact mt-md">

## **One step for each, with** $\hat y_i = a\,x_i + b$ **and** $S = \sum (\hat y_i - y_i)^2$

$$a \leftarrow a - \eta \sum_i 2\,(\hat y_i - y_i)\,x_i \qquad\qquad b \leftarrow b - \eta \sum_i 2\,(\hat y_i - y_i)$$

</div>

<div class="card card-primary card-glass pad-compact mt-md">

## **From a = 0, b = 7, η = 0.003**

<div v-click>

slopes: ∂S/∂a = −5.24, ∂S/∂b = −3.20

</div>

<div v-click>

a = 0 + 0.003 × 5.24 = **0.0157**, b = 7 + 0.003 × 3.20 = **7.0096**

</div>

</div>

<!--
**Say:** the same rule, once for each number. ŷ is what the model predicts, y the data; their difference times x_i drives the slope, the difference alone drives the intercept. ∂S/∂a, "partial", is the slope of S when only a moves and b stays.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# The Descent Path on the Surface of **S(a, b)**

<div class="note-text">S as the height over the map: 4.71 at (0, 7), 4.20 at the bottom.</div>

<DescentValley class="fig-fill mt-sm" />

<!--
**Do:** press 0, then 1, 2, 3: the first steps jump across the steep valley (0.157, 0.020, 0.104 per decade). Press play: the zigzag, then the long creep along the floor to (−0.56, 7.41). Press "along the valley" and set η = 0.0034: the path swings from wall to wall; 0.004 and "from above": it flies off at step 6. Drag to turn.
**Say:** from here the slope is given per decade, ten times the number per year: −0.056 a year is −0.56 a decade. Each step goes against the slope of S in both directions at once. Across the valley S is 103 times steeper than along it, so one η has to suit both: the steep side sets how large η may be, the flat side how many steps it takes.
**If asked:** the steps diverge for η above 0.0034, two divided by the steepness across the valley.
(~3 min)
-->

---
hideInToc: true
class: fill
---
# The Same Descent on the **Data**

<LineDescent class="fig-fill mt-sm" />

<!--
**Do:** press 0, then 1, 2, 3: the line tilts up (+0.157 per decade), back, up again: the zigzag across the valley, seen as the line swinging. Press play: the line settles on the dashed best line, and S − S_min falls in a straight line on the log axis. Then η = 0.004, 10 steps: the line swings wider each step. Reset; "one year": each step uses one year only; press 5000: the line ends near the best line, and S keeps swinging in a band.
**Say:** one step per year is stochastic gradient descent, how neural networks are trained on millions of examples: cheap steps, a noisy path, close to the bottom but never quite at it.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Least-Squares **Line**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

**S = 4.20**, the lowest; the trial lines: 4.45 and 6.19.

</div>

<div class="card card-primary card-glass pad-compact">

Through (4.5, 7.16): the middle year and the mean. 7.41 − 0.056 × 4.5 = 7.16.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_best_line.svg">

</div>

<!--
**Say:** where the descent ends: no other line has a smaller S. The dashed lines are the two guesses. The best line passes through the mean point: the middle year and the mean of the ten.
(~1.5 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

The ten years with η = 0.006 instead of 0.003?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

**Flies off**: above η ≈ 0.0034 each step overshoots across the steep valley.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** the steep direction sets the largest step; the flat one sets how many steps it takes.
(~1 min)
-->

---
hideInToc: true
class: fill
---
# A Second Example: the D⁰ Meson at **LHCb**

<div class="note-text">91 583 K⁻π⁺ masses: a peak, the D⁰, on random pairs. 45 bins of 2 MeV/c²; each bar ± √n.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_d0_data.svg">

<!--
**Say:** the same method on a physics measurement. LHCb recorded pairs of a kaon and a pion and computed the mass of each pair. Where the pair came from a D⁰ meson, the mass sits near 1865 MeV/c²: the peak; random pairs give the flat part under it. The data are the LHCb masterclass file of the CERN Open Data Portal (record 401). Each bin holds a count n, and a count scatters by about √n.
**If asked:** the model is a Gaussian, A·exp(−(m − μ)²/2σ²), on a straight line: five parameters. The demo fits the position μ and the width σ, the other three held at their best values.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# Gradient Descent on the D⁰ **Peak**

<div class="note-text">χ² over the peak's position μ and width σ: 53.36 at the bottom, μ = 1864.47 MeV/c², σ = 7.65 MeV/c².</div>

<PeakValley class="fig-fill mt-sm" />

<!--
**Do:** press 0, then 1, 2, 3, 10: the Gaussian slides onto the peak while χ² falls, 11 589, 8219, 5502, 3498, 144, then 53.36. Start (1830, 12) and 500: the walk misses the peak, the width shrinks to a needle between the bins, χ² ends at 10 453, the line alone. Start (1805, 5): the slopes are a thousand times smaller than near the peak, and the walk hardly moves.
**Say:** the height is χ² on a logarithmic scale. Near the peak the surface is a pit; far from it, a flat plain where the slope says nothing. Gradient descent finds the bottom it starts above: the starting values decide.
**If asked:** η above 0.0053 makes the steps in σ swing for ever between 6.29 and 9.14.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# The Uncertainty of the **Slope**

From how fast χ² rises around its lowest point.

<!--
**Say:** the uncertainty of a fitted parameter, from the shape of χ² around its lowest point.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# Error **Bars**

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact">

## **A bar: the point ± σ**

- σ = 0.70 °C: the typical miss of one yearly mean
- 2016: 7.60 ± 0.70, from 6.90 to 8.30 °C
- 7 of 10 bars reach 7.16

</div>

<img class="fig" src="/figures/viz_fitting_error_bars.svg">

</div>

<!--
**Say:** the dot is the measured value; the bar runs one σ below it and one σ above. A bar of ± σ reaches the right value about two times in three: here 7 of 10, and 2018, 2023 and 2025 miss. A figure with error bars says which ± it draws.
**If asked:** 0.70 is the standard deviation of the ten yearly means themselves: their squared deviations from 7.16 add up to 4.451, and √(4.451 / 9) = 0.70.
(~2 min)
-->

---
hideInToc: true
---

# The Scatter of the Yearly Means: **σ**

<div class="card card-primary card-glass pad-compact mt-md">

## **The scatter of the ten yearly means**

$$s = \sqrt{\frac{\sum_i (y_i - \bar y)^2}{N - 1}} = \sqrt{\frac{4.451}{9}} = 0.70\,{}^{\circ}\mathrm{C}$$

</div>

<div class="card card-primary card-glass pad-compact mt-md">

σ: the uncertainty of **one yearly mean**, the same for every year.

</div>

<!--
**Say:** σ is how far one yearly mean typically lies from the long-run value: the scatter of the ten means themselves, 0.70 °C. It is the error bar of every point of today's fit.
**If asked:** why not from the hours? They scatter by 8.85 °C, but neighbouring hours are alike, so 8.85 / √8760 = 0.09 °C would be far too small.
**If asked:** the 120 missing hours of July 2019 lower its mean by about 0.14 °C: filled with the 17.46 °C of 22–26 July in the other years, 2019 would be 7.41 instead of 7.27; well inside 0.70.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Gaussian **Distribution**

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact">

## **μ = 7.16 °C, σ = 0.70 °C**

- μ ± σ, 6.46 to 7.86: 68 %; 7 of 10 years
- μ ± 2σ, 5.76 to 8.56: 95 %; all 10
- top: 0.57 per °C, a density

</div>

<img class="fig" src="/figures/viz_fitting_bell.svg">

</div>

<!--
**Say:** the Gaussian, the bell curve, is how scatter from many small causes falls: centred on μ, as wide as σ. The area between two values is the chance of a value there, and the whole area is 1. The height is a density: 0.57 per °C at the top, so a window 0.1 °C wide around 7.16 holds a chance of about 0.057.
**Ask:** how many of ten years should fall outside μ ± σ? About three: here 2018, 2023 and 2025.
(~2 min)
-->

---
hideInToc: true
---

# The Pull and **χ²**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

## **2016 against the flat line at 7.16 °C, σ = 0.70 °C**

| Step | Number |
| --- | --- |
| the miss | 7.605 − 7.16 = 0.445 °C |
| in error bars, the **pull** | 0.445 / 0.70 = 0.636 |
| squared | 0.636² = 0.40 |

</div>

<div class="note-text mt-md">χ², "chi-squared": these squares added over all points.</div>

<!--
**Say:** the same squared miss as for the four hours, with one change: each miss is first divided by the point's error bar. A miss of one error bar adds 1, a miss of two adds 4, whatever the unit.
(~1.5 min)
-->
---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

A point 1.40 °C above the line, σ = 0.70 °C: what does it add to χ²?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

Pull 1.40 / 0.70 = **2**; it adds **4**.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** one error bar away adds 1, two add 4, three add 9.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# χ² of a Trial **Line**

<div class="card card-primary card-glass pad-compact mt-sm">

χ² for the flat line: **9.08**; for the least-squares line: **8.56**.

</div>

<FitLine class="fig-fill mt-sm" slope-first />

<!--
**Do:** drag the line up and down, then one end, while the room watches χ² and the bar of ten terms; tap 2023 and 2025, the largest terms. Take two lines from the room. Last, press "best fit": a = −0.056, b = 7.41, least squares 8.56.
**Say:** no line beats 8.56: the bottom of the valley of S, now counted in error bars, 4.20 / 0.70² = 8.56.
**If asked:** "best fit" rounds the line to −0.056 and 7.41, so that line's own χ² reads 8.57; the exact minimum is the "least squares" mark, 8.56.
(~3 min)
-->

---
hideInToc: true
class: fill
---
# χ² Around Its **Minimum**

<div class="note-text">One σ of the slope raises χ² by 1: from 8.56 to 9.56, at −0.56 ± 0.77 °C per decade.</div>

<SlopeChi2 class="fig-fill mt-sm" />

<!--
**Do:** start at "best": −0.56 per decade, χ² = 8.56. Drag the slider slowly to each side: the line tilts around the mean point, the dot climbs the parabola. Press "−1σ" and "+1σ": χ² = 9.56 both times. Press "no trend": the flat line at the mean, χ² = 9.08, 0.72 σ from the best: zero lies inside ± 1σ.
**Say:** move the slope away from its best value, let the intercept follow, and χ² rises as a parabola. Where it has risen by 1 lies one standard deviation of the slope. A narrow parabola means a well-known slope; this one is wide: ten years cannot tell a trend of this size from zero.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Intervals of the **Slope**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

The slope: a Gaussian, σ = 0.77 °C per decade.

</div>

<div class="card card-primary card-glass pad-compact">

**68 %**: −1.3 to +0.2

</div>

<div class="card card-primary card-glass pad-compact">

**95 %**: −0.56 ± 1.54, −2.1 to +1.0

</div>

<div class="card card-primary card-glass pad-compact">

Zero lies inside both.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_slope_gauss.svg">

</div>

<!--
**Say:** the 68/95 rule of the Gaussian, now for a fitted slope. Repeating the ten years many times, about two in three slopes would fall within one σ of the true one.
**If asked:** with only 8 degrees of freedom and σ taken from the data, the ranges are a little wider still (Student's t); the conclusion stays.
(~2 min)
-->

---
hideInToc: true
class: fill
---
# Leaving One Year **Out**

<div class="note-text">The same fit to nine years: how much does one year move the slope?</div>

<LeaveOneOut class="fig-fill mt-sm" />

<!--
**Do:** press "without 2025": the line tips upward, +0.22 ± 0.90 per decade; one cold year moves the slope by a full σ. Press "without 2023": −1.03 ± 0.81. Click 2025 as well: both out, −0.43 ± 0.99. Then "all ten".
**Say:** every point of the right plot is the slope of the other nine years. They scatter by about one σ, as the ± of 0.77 says, and every interval contains zero. The end years move the slope most: they have the longest lever arm.
(~2.5 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

Lowest χ² = 20.0. What χ² marks one σ? Two σ?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

One σ: **21.0**. Two σ: 20.0 + 2² = **24.0**.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** one σ raises χ² by 1, two σ by 4.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# **Residuals**

What the line leaves, and what too many parameters do.

<!--
**Say:** a fit always returns numbers. Whether to believe them is read from what is left over: the residuals, and χ².
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Residuals of the **Line**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

$r_i = y_i - \hat y_i$: what the line leaves.

</div>

<div class="card card-primary card-glass pad-compact">

The largest, 2023: +1.29 °C.

</div>

<div class="card card-primary card-glass pad-compact">

No pattern: up and down, no run.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_line_resid.svg">

</div>

<!--
**Say:** the grey band is ± σ. 2023 lies furthest out: 1.29 °C above the line.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# **Overfitting**

<PolyDegree class="fig-fill mt-sm" />

<!--
**Do:** start on the line, degree 1: χ² = 8.56, 2026: 6.85 °C. Move the slider up one step at a time: χ² falls at every step; at degree 9, ten parameters for ten points, χ² = 0 and 2026 is 307 °C.
**Say:** each added parameter lowers χ², down to 0 with ten parameters for ten points: then nothing is left to test. Between the points the curve swings, and beyond the last one it shoots off. Fitting the noise is called overfitting.
**Ask:** which model would you use for 2026? The constant or the line: their forecasts, 7.16 and 6.85, differ by less than one year's scatter.
(~2.5 min)
-->

---
hideInToc: true
---

# When to Add a **Parameter**

<div class="card card-primary card-glass pad-compact mt-md">

## **A parameter earns its place**

when it lowers χ² by clearly more than 1.

</div>

<div class="card card-primary card-glass pad-compact mt-md">

## **The slope of ten years**

χ² 9.08 → 8.56: **−0.52**. Not needed yet.

</div>

<!--
**Say:** the slope lowered χ² by less than 1: the data do not ask for it. The same answer as −0.56 ± 0.77: a trend cannot be told from zero.
**If asked:** a parameter that the data do not need lowers χ² by about 1 on average, from the scatter alone.
(~2 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

A new parameter lowers χ² from 20.0 to 12.0. Keep it?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

**Yes**: by 8, clearly more than 1. The ten years' slope: only 0.52.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.

(~1 min)
-->

---
hideInToc: true
---

# What Residuals **Show**

<div class="grid-3 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **A pattern**

A term is missing.

</div>

<div class="card card-primary card-glass pad-compact">

## **Runs**

Neighbours alike: the ± is too small.

</div>

<div class="card card-primary card-glass pad-compact">

## **One point far off**

2019 typed as 2.27: pull −6.2, slope +0.35 °C per decade.

</div>

</div>

<!--
**Say:** three things a residual plot shows that the fitted numbers hide. A pattern names the missing term; a run of points on one side means neighbours are alike and the ± is too small; one point far off is checked at its source. One mistyped value, 2.27 for 7.27, flips the slope to +0.35 per decade, and only its pull of −6 gives it away.
**If asked:** a point is corrected or removed only with a reason found in its source, never because it fits badly.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# The **Result**

How a fit is reported, and the trend of the ten years.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Reporting a **Fit**

<div class="card card-primary card-glass pad-compact table-compact mt-sm">

| What a reader needs | The trend of the weather log |
| --- | --- |
| the model | a straight line, $T = a\,x + b$ |
| the data | the ten yearly means, 2016–2025 |
| σ, and where it comes from | 0.70 °C, the scatter of the ten means |
| the method | least squares |
| each parameter ± uncertainty, unit | a = −0.56 ± 0.77 °C per decade |
| χ² | 8.56, ten points, two parameters |
| a figure | the points, the line, the residuals |
| what the ± leaves out | a new sensor or a moved station: a step in every later year |

</div>

<!--
**Say:** the left column is the checklist for any fit; the right one is today's. Written as one sentence: "a least-squares line through the ten yearly means, 2016–2025, σ = 0.70 °C each from their scatter: −0.56 ± 0.77 °C per decade, χ² = 8.56 for ten points and two parameters." Everything another person needs to check the number or redo it.
**If asked:** a new sensor from 2021 reading 0.5 °C high would turn −0.56 into +0.20 ± 0.77 per decade, with χ² = 9.50, still a good fit: the ± from the scatter cannot see it.
(~2 min)
-->

---
hideInToc: true
class: fill
---
# The Trend of the Ten **Years**

<div class="note-text">Two picked years: +1.80 or −2.33 °C. All ten: <strong>−0.56 ± 0.77 °C per decade</strong>.</div>

<MoreYears class="fig-fill mt-sm" />

<!--
**Do:** start at 10: the fan holds rising and falling lines, ± 0.77, so a slope of 0.56 is 0.7 σ from zero. Press 20: the fan narrows, ± 0.27, 2.1 σ; twenty years of this station end in 2035. Press 40: ± 0.10, 5.8 σ.
**Say:** every year counts once and the scatter sets the ±. With the same scatter per year, the ± of a slope falls as N to the power 1.5. The years after 2025 are an assumption, not data. The answer for this station today: not yet measurable.
**Ask:** what would you need to answer it? More years, from the same station and the same sensor.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Automation**

The steps behind the result, written down and rerun with one command.

<!--
**Say:** the answer is a number; now the steps that made it, written down so that one command makes it again.
(~0.5 min)
-->
---
hideInToc: true
---

# The Analysis as a Chain of **Files**

```mermaid {scale: 1.5}
graph LR
    A[weather.csv] -->|check_hours| B[hours_checked.csv]
    B -->|yearly_means| C[yearly_means.csv]
    C -->|fit_line| D[fit.txt]
    C -->|plot_fit| E[fit.svg]
```

<div class="note-text mt-md">Each arrow: one script in <code>scripts/</code>. weather.csv sits in <code>data/raw/</code>, never edited; the rest in <code>results/</code>.</div>

<!--
**Say:** today's answer, −0.56 ± 0.77, came out of four steps. Each reads files and writes one; nothing is typed by hand in between. Written down like this, the chain is the record of how the number was made.
**Ask:** if someone sends you only "−0.56 ± 0.77", what would you need to check it?
(~2 min)
-->

---
hideInToc: true
---

# A Script for the Chain: **rebuild.sh**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **rebuild.sh**

```bash
set -e
mkdir -p results
python scripts/check_hours.py
python scripts/yearly_means.py
python scripts/fit_line.py
python scripts/plot_fit.py
```

</div>

<div class="card card-primary card-glass pad-compact">

## **zsh · Git Bash**

```text
$ bash rebuild.sh
check_hours: 87552 hours kept, 120 dropped
yearly_means: 10 years
fit_line: slope -0.56 ± 0.77 °C per decade
plot_fit: results/fit.svg
```

</div>

</div>

<div class="note-text mt-md">set -e: the first failing step stops the rest.</div>

<!--
**Say:** the four steps in their order, in one file. Anyone with the folder types one line and gets the same results. set -e makes a failed step stop the script instead of letting the next step read an old or missing file.
(~2 min)
-->

---
hideInToc: true
---

# Rebuild and **Compare**

<div class="card card-primary card-glass pad-compact mt-md">

## **zsh · Git Bash**

```text
$ cat results/fit.txt
slope -0.56 ± 0.77 °C per decade
$ rm -r results
$ bash rebuild.sh
...
$ cat results/fit.txt
slope -0.56 ± 0.77 °C per decade
```

</div>

<div class="note-text mt-md">Everything in <code>results/</code> is written by the scripts, so it can be deleted and written again.</div>

<!--
**Say:** the test of a reproducible result: delete it, rebuild it, get the same line. If a number survives only in a file nobody can remake, it cannot be checked.
**Ask:** which folder must never be deleted? data/raw: the only thing the scripts cannot make.
(~2 min)
-->

---
hideInToc: true
---

# The Environment File: **environment.yml**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## **zsh · Git Bash**

```text
$ conda create -n weather -c conda-forge python matplotlib
$ conda env export --from-history > environment.yml
```

</div>

<div class="card card-primary card-glass pad-compact">

## **environment.yml**

```yaml
name: weather
channels:
  - conda-forge
dependencies:
  - matplotlib
  - python
```

</div>

</div>

<div class="note-text mt-md">The folder, rebuild.sh and environment.yml: everything another person needs.</div>

<!--
**Say:** the scripts need Python and Matplotlib. The file names the packages as they were asked for; conda env create -f environment.yml makes the same environment on another laptop.
**If asked:** the export also writes a prefix: line, the folder on this laptop; it is not needed elsewhere.
(~2 min)
-->

---
hideInToc: true
---

# What Goes into **Git**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| File or folder | Committed? | Why |
| --- | --- | --- |
| `data/raw/weather.csv` | yes | the only input; never edited |
| `scripts/*.py`, `rebuild.sh` | yes | they make every result |
| `environment.yml`, `README.md` | yes | what to install, how to run |
| `results/` | no | made by `rebuild.sh` |
| the conda environment itself | no | made from `environment.yml` |

</div>

<!--
**Say:** commit what cannot be made, leave out what can. A fresh clone plus two commands, conda env create and bash rebuild.sh, gives back every result.
**If asked:** a raw file too large for Git is kept where it was published, and the README gives its address and checksum.
(~2 min)
-->
---
hideInToc: true
---

# The **README**

<div class="card card-primary card-glass pad-compact mt-md">

## **README.md**

```markdown
# Weather station: is it getting warmer?

Data: data/raw/weather.csv, hourly, 2016-2025, from the station's operator.

    conda env create -f environment.yml
    conda activate weather
    bash rebuild.sh

Result: results/fit.txt, slope -0.56 ± 0.77 °C per decade.
```

</div>

<!--
**Say:** three things: where the data came from, the commands that rebuild everything, and the result they give, so a reader can check they got the same.
(~2 min)
-->
---
hideInToc: true
class: fill
---
# Out-of-Date **Steps**

<div class="note-text mt-sm">Out of date: an input, data or script, saved after the output.</div>

<StaleChain class="fig-fill mt-sm" />

<!--
**Do:** click fit_line.py: t = 9, later than fit.txt's 8, so the fit is out of date and the figure is not. Press "run": only fit_line.py runs. Reset, click yearly_means.py, press "run" once: now both the fit and the figure are out of date. Press "run all". Reset, click weather.csv ("new file"), "run all": all four steps run in order.
**Say:** a step is out of date when one of its inputs was saved after its output. Rerunning it makes its output newer, so the steps after it follow. A tool that reads the chain does this by itself.
**Ask:** after yearly_means.py, which steps run next?
(~3 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-primary card-glass pad-compact mt-md">

You recolour the line in plot_fit.py. Which steps rerun?

</div>

<div v-click class="card card-primary card-glass pad-compact mt-md">

Only **plot_fit.py**: every other output is still newer than its inputs.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.

(~1 min)
-->

---
hideInToc: true
---

# The Chain as **Rules**

<div class="card card-primary card-glass pad-compact mt-md">

## **One step, written as a rule**

```python
rule fit:
    input:  "results/yearly_means.csv"
    output: "results/fit.txt"
    script: "scripts/fit_line.py"
```

</div>

<div class="note-text mt-md">A tool reads such rules, draws the chain itself and runs only the out-of-date steps.</div>

<!--
**Say:** the same information as the chain of files, one step at a time: what it reads, what it writes, which script. Snakemake is such a tool; it came out of bioinformatics and is used in physics too.
(~2 min)
-->
---
hideInToc: true
---

# **Recap**: You Can Now…

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Part | You can now |
| --- | --- |
| **Hardware** | match the work to a CPU, a GPU or an FPGA |
| **Fitting** | find a line by walking downhill on S, read its ± from Δχ² = 1 and its residuals |
| **Reproducibility** | write an analysis as a chain of files that one command rebuilds |

</div>

<!--
**Say:** one line per part, each with a number from today: a million numbers in 20 rounds of pairs; −0.56 ± 0.77 °C per decade; bash rebuild.sh gives the same line after the results are deleted.
(~1 min)
-->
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
  question="Which value of μ makes the sum of squared misses Σ(y − μ)² smallest for the three values 2, 4 and 9?"
  :options="[
    '4, the middle value',
    '5, the mean',
    '5.5, halfway between the smallest and the largest',
    '9, the largest'
  ]"
  :correct="1"
  explanation="The derivative −2Σ(y − μ) is zero where Σy = 3μ: μ = 15 / 3 = 5, the mean. The middle value, 4, makes the sum of the sizes |y − μ| smallest instead."
/>

---
hideInToc: true
---

<MCQ
  question="Three points have residuals 0.2, −0.3 and 0.1 from a model, each with σ = 0.1. What is χ²?"
  :options="[
    '0.14',
    '1.4',
    '6',
    '14'
  ]"
  :correct="3"
  explanation="The pulls are 2, −3 and 1. Their squares are 4, 9 and 1, and the sum is 14. The point 3σ away gives 9 of the 14."
/>

---
hideInToc: true
---

<MCQ
  question="A fit with one parameter has χ² = 12.0 at its minimum, θ = 5.00. At θ = 5.20 the χ² is 13.0. What is the uncertainty of θ?"
  :options="[
    '1.0',
    '0.04',
    '0.20',
    '13.0'
  ]"
  :correct="2"
  explanation="One σ raises χ² by 1: σ = 5.20 − 5.00 = 0.20. At θ = 5.40, two σ away, χ² would be 12 + 4 = 16."
/>

---
hideInToc: true
---

<MCQ
  question="A polynomial with ten parameters is fitted to ten yearly means. What happens?"
  :options="[
    'It finds the true trend more exactly than a line',
    'It passes through every point: χ² = 0, nothing is left to test, and its forecast is unreliable',
    'χ² equals 10, one per point',
    'It gives the same forecast as the mean'
  ]"
  :correct="1"
  explanation="Ten free numbers can match ten points exactly. The curve follows each year's weather, and for the yearly means of the weather log it forecasts 307 °C for 2026."
/>

---
hideInToc: true
---

<MCQ
  question="Which of the two can many GPU cores share out: the sum of a million squares, or the longest run of heads in a million coin tosses?"
  :options="[
    'The sum of squares: each square needs only its own number',
    'The longest run: it is shorter',
    'Both alike',
    'Neither: a GPU cannot add'
  ]"
  :correct="0"
  explanation="Each square uses one number, so the squares can be computed at once and added in pairs. The run length at each toss needs the count of the toss before, so it runs one step after another."
/>
---
hideInToc: true
---

<MCQ
  question="Why do ATLAS and CMS make their first trigger decision in FPGAs?"
  :options="[
    'The decision is due within microseconds, with the same delay every time',
    'FPGAs run Python faster',
    'FPGAs store the collisions',
    'FPGAs are the cheapest computers'
  ]"
  :correct="0"
  explanation="Each crossing must be kept or dropped within 2.5 to 4 µs, 40 million times a second. Wired logic gives the answer after the same few steps every time."
/>
---
hideInToc: true
---

<MCQ
  question="`fit_line.py` was edited after `results/fit.txt` was written; nothing else changed. Which steps must run again?"
  :options="[
    'Only the fit',
    'All four steps',
    'The fit and the figure',
    'None'
  ]"
  :correct="0"
  explanation="Only the fit has an input newer than its output. The figure reads yearly_means.csv, which has not changed."
/>
---
hideInToc: true
---

<MCQ
  question="Which of these belongs in Git?"
  :options="[
    'environment.yml',
    'results/fit.svg',
    'the conda environment folder',
    'all three'
  ]"
  :correct="0"
  explanation="Commit what cannot be made: environment.yml says what to install. The results are made by rebuild.sh, the environment by conda from environment.yml."
/>
