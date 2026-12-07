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

From the transistor to the chips that choose LHC collisions.

<!--
**Say:** you asked about graphics cards and FPGAs. First the job the LHC gives them, then the chips.
(~0.5 min)
-->
---
hideInToc: true
---
# The Main Parts of a **Computer**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Part | What it does | In this laptop, an Apple M2 Pro |
| --- | --- | --- |
| 🧠 CPU | runs a program, one step after another | 12 cores |
| 🎨 GPU | one step on many numbers at once | 19 cores |
| ⚡ memory (RAM) | holds what is being worked on | 16 GB |
| 💽 storage (SSD) | keeps files when the power is off | 1 TB |
| 🌐 network | reaches other computers | Wi-Fi, Ethernet |

</div>

<!--
**Say:** every computer, from a phone to a CERN server, has these parts. The CPU does the work step by step; memory holds the numbers it works on, and loses them at power-off; storage keeps the files. The GPU, first built for pictures, does one step on many numbers at once.
**Ask:** how much memory has your laptop? Write the smallest and the largest in the room on the board.
(~2 min)
-->

---
hideInToc: true
---
# The Memory **Hierarchy**

<div class="card card-primary card-glass pad-compact table-compact mt-sm">

| Level | Where | Holds | One access |
| --- | --- | --- | --- |
| 🏎️ Registers | inside the CPU | a few hundred bytes | under 1 ns |
| ⚡ Cache | on the CPU chip | megabytes | a few ns |
| 🧠 RAM | next to the CPU | gigabytes | about 100 ns |
| 💽 SSD | a drive | terabytes | about 0.1 ms |

</div>

<div class="note-text mt-md">Each level away from the CPU: larger and slower. An SSD read takes about a million register reads.</div>

<!--
**Say:** the CPU waits for numbers more often than it computes. Close to it, a little fast memory; far from it, a lot of slow memory. 0.1 ms is 100 000 ns.
**If asked:** a hard disk with a spinning plate takes about 10 ms per access, a hundred times an SSD.
(~2 min)
-->

---
hideInToc: true
---
# Built from **Transistors**

<div class="grid-3 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 🔌 **A switch**

Gate on: current flows, **1**. Off: **0**.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔗 **Gates**

Two in a row: AND. Side by side: OR.

</div>

<div class="card card-success card-glass pad-compact">

## 🔢 **Count**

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
---
<VideoPlayer src="Inside_a_CPU_Zoom.mp4" autoplay />

<!--
**Say:** from a whole processor down to its transistors: cores, wires in 17 layers, and fins a few tens of nanometres wide, next to a hair.
**If asked:** Branch Education, "How are Microchips Made?" (2024), an excerpt.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# Fifty Years of **Transistors**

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
<VideoPlayer src="EUV_Lithography_IBM.mp4" autoplay />

<!--
**Say:** how such a pattern is printed: light of 13.5 nm, made from tin droplets hit by a laser, through a mask and mirrors onto the wafer, layer after layer.
**If asked:** IBM Research, "How EUV lithography works" (2023), CC BY.
(~2 min)
-->

---
hideInToc: true
---

# The Laptop's CPU and a Graphics **Card**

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
<VideoPlayer src="GPU_Inside_GA102.mp4" autoplay />

<!--
**Say:** inside a graphics card's chip: 28 billion transistors, grouped into 84 blocks with 128 small cores each, 10 752 in all. Each block runs one instruction on many numbers.
**If asked:** Branch Education, "How do Graphics Cards Work?" (2024), an excerpt.
(~2.5 min)
-->

---
hideInToc: true
---
# Work That Splits, Work That Does **Not**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Work | Each step needs | On many cores |
| --- | --- | --- |
| 🖼️ brighten 12 million pixels | only its own pixel | **all at once** |
| 🏦 1 % interest for 12 months | last month's balance | **one after another** |

</div>

<div class="note-text mt-md">100 € → 101.00 → 102.01 → 103.03 → … → 112.68 € after 12 months.</div>

<!--
**Say:** brightening a photo multiplies every pixel by the same number; no pixel needs another, so a GPU gives each its own core. A savings account grows by 1 % a month: each month starts from last month's balance, so the months run one after another however many cores there are.
**Ask:** which kind of work is a sum of a million numbers? It looks like the account, one addition after another; the next slide splits it.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# A Sum on Many Cores: Add in **Pairs**

<PairSum class="fig-fill mt-sm" />

<!--
**Do:** press "next round" three times: 4 5 14 8, then 9 22, then 31. Then move the slider to 32 numbers and press "all rounds": 5 rounds.
**Say:** a sum looks like the savings account, but it splits: one core adds the eight numbers one after another, seven additions in a row. Many cores each add one pair at the same time; the pairs' sums are added in pairs again. For a million numbers that is 20 rounds, since 2 to the 20th, 1 048 576, is the first power of two above a million.
**Ask:** what has to happen between two rounds? Every core waits for the others: the rounds themselves run one after another.
(~3 min)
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

# One Collision's Way to the **Disk**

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

# Which Chip for Which **Work**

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
# What Comes **Next**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| What | Example |
| --- | --- |
| 🔬 the gate all around the channel | TSMC's "2 nm" chips, 2025 |
| 🧩 several chips in one package | Nvidia B200: two dies, 208 billion transistors |
| ⚛️ quantum chips | Google Willow: 105 qubits, 2024 |
| 💥 more collisions at CERN | High-Luminosity LHC from about 2030 |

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

<div class="card card-warning card-glass pad-compact mt-md">

❓ A billion numbers added in pairs: how many rounds?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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

Ten years of one weather station, a line through them, and how sure it is.

<!--
**Say:** the second part: one weather station's log, and a fit that says whether it got warmer, and how sure that is. The fit is found by walking downhill; the maths for it comes first, on four numbers.
(~0.5 min)
-->

---
hideInToc: true
---

# The Weather Log: One Station, Hour by **Hour**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary card-glass pad-compact">

## 📄 **The first rows of `weather.csv`**

```text
time,temp_c,humidity_pct,wind_ms
2016-01-01T00:00,-4.4,93,2.5
2016-01-01T01:00,-4.8,95,2.6
...
```

</div>

<div class="card card-secondary card-glass pad-compact table-compact">

## 🔢 **In numbers**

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

# Two Years Picked from **Ten**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

📈 The mean of each year of the weather log, 2016 to 2025.

</div>

<div class="card card-success card-glass pad-compact">

2017 → 2023: **+1.80 °C**

</div>

<div class="card card-warning card-glass pad-compact">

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

# One Number for Four **Hours**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

## 🌡️ **21 July 2019, 20:00 to 23:00**

| 20:00 | 21:00 | 22:00 | 23:00 |
| --- | --- | --- | --- |
| 27.3 °C | 25.6 °C | 24.6 °C | 23.6 °C |

</div>

<div class="card card-warning card-glass pad-compact mt-md">

❓ One number for all four hours: 25 °C or 26 °C?

</div>

<!--
**Say:** the smallest fit there is: a model with one number, μ, for four values. Before any formula, a guess by eye.
**Ask:** hands up for 25, hands up for 26. Why?
(~1.5 min)
-->
---
hideInToc: true
---

# The Miss of Each **Hour**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Hour | Value (°C) | Guess (°C) | Miss = value − guess |
| --- | --- | --- | --- |
| 20:00 | 27.3 | 25 | +2.3 |
| 21:00 | 25.6 | 25 | +0.6 |
| 22:00 | 24.6 | 25 | −0.4 |
| 23:00 | 23.6 | 25 | −1.4 |

</div>

<div class="note-text mt-md">Above the guess: a plus; below: a minus.</div>

<!--
**Say:** for each hour, how far the guess of 25 °C is off. Two hours lie above it, two below.
**Ask:** which hour does 25 °C miss most?
(~1.5 min)
-->
---
hideInToc: true
---

# Adding Up the Misses: Why **Squares**

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## ➕ **The misses as they are**

2.3 + 0.6 − 0.4 − 1.4 = **+1.1**

Above and below cancel.

</div>

<div class="card card-success card-glass pad-compact">

## ✖️ **The misses squared**

5.29 + 0.36 + 0.16 + 1.96 = **7.77**

All positive; a large miss counts most.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

$$S(\mu) = \sum_{i=1}^{4} (y_i - \mu)^2, \qquad S(25) = 7.77$$

</div>

<!--
**Say:** a plain sum lets a miss above cancel a miss below: two hours 10 °C off on either side would add up to 0. Squares are never negative, and 2.3 squared counts more than four times 0.6 squared. S is the measure of the miss: the best guess makes it smallest.
**Ask:** is S(26) larger or smaller than 7.77? Larger: 9.57.
(~2 min)
-->
---
hideInToc: true
---

# Reading the **Formulas**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Symbol | Read | Example |
| --- | --- | --- |
| $y_i$ | value number i | $y_1$ = 27.3, $y_4$ = 23.6 |
| $\sum_{i=1}^{N} y_i$ | add the values, i from 1 to N | 27.3 + 25.6 + 24.6 + 23.6 = 101.1 |
| $\hat\mu$ | the value the data choose, "mu hat" | 25.275 |
| $\hat y_i$ | the model's value for point i | 25 for every hour, with the guess μ = 25 |
| $\sigma$ | the scatter of one value | 0.70 °C for a yearly mean |

</div>

<!--
**Say:** the symbols of the lecture, each once, with a number: the four hours, and σ of the ten yearly means.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# S Is Smallest at the **Mean**

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact table-compact">

| μ (°C) | S(μ) (°C²) |
| --- | --- |
| 24 | 13.97 |
| 25 | 7.77 |
| **25.275** | **7.47** |
| 26 | 9.57 |

The lowest point: 101.1 / 4 = **25.275**, the mean.

</div>

<img class="fig" src="/figures/viz_fitting_sum_squares.svg">

</div>

<!--
**Say:** S is a parabola in μ, with one lowest point. It lies at 25.275, the mean of the four hours.
**If asked:** S(μ) = 7.4675 + 4 (μ − 25.275)²: four hours, so the parabola rises four times as fast as one square.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The **Derivative**: How Fast S Changes

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact">

Nudge μ by a small h:

$$\frac{dS}{d\mu} \approx \frac{S(\mu + h) - S(\mu)}{h}$$

At μ = 25, h = 0.001:

(7.767804 − 7.770000) / 0.001 = **−2.196**

Negative: S falls as μ grows. Zero: the bottom.

</div>

<img class="fig" src="/figures/viz_fitting_tangent.svg">

</div>

<!--
**Say:** the derivative is the slope of the curve at one point: how much S changes per unit of μ, for a very small step. The orange line touches the curve at 25 with slope −2.2; at the mean the touching line is flat.
**If asked:** S(25.001) = 7.767804. Smaller h gives −2.1996, −2.19996: the limit is −2.2.
(~2.5 min)
-->

---
hideInToc: true
---

# The Derivative of a **Square**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## ✏️ **One term,** $d = y - \mu$

$$(d - h)^2 - d^2 = -2dh + h^2$$

Divide by h: $-2d + h$. Let h shrink:

$$\frac{d}{d\mu}(y - \mu)^2 = -2\,(y - \mu)$$

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔢 **Checked**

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

<div class="card card-warning card-glass pad-compact mt-md">

❓ Values 1, 2 and 6: which μ makes S smallest, and what is S there?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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

# Walking **Downhill**

Step against the slope of S until it is flat.

<!--
**Say:** the derivative says which way S falls. Step that way, a little, and repeat. A computer finds the best fit of almost any model this way; the same idea trains every neural network.
(~0.5 min)
-->

---
hideInToc: true
---

# The Update **Rule**

<div class="card card-primary card-glass pad-compact mt-md">

## 👣 **Gradient descent**

$$\theta \;\leftarrow\; \theta - \eta\,\frac{dS}{d\theta}$$

</div>

<div class="grid-3 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## θ

the number being fitted: μ now, a and b later

</div>

<div class="card card-accent card-glass pad-compact">

## η

the **step size** (learning rate), chosen by hand

</div>

<div class="card card-info card-glass pad-compact">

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

# Three Steps by **Hand**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 🌡️ **The four hours**

$\dfrac{dS}{d\mu} = -2\,(101.1 - 4\mu)$

Start μ = 20, η = 0.1.

</div>

<div class="card card-secondary card-glass pad-compact table-compact">

| Step | μ | dS/dμ | μ − 0.1 × dS/dμ |
| --- | --- | --- | --- |
| 1 | 20 | −42.2 | **24.22** |
| 2 | 24.22 | −8.44 | **25.064** |
| 3 | 25.064 | −1.688 | **25.233** |

</div>

</div>

<div class="card card-success card-glass pad-compact mt-md">

The gap to 25.275 shrinks fivefold each step: 5.275, 1.055, 0.211, 0.042.

</div>

<!--
**Do:** the first row on the board: −2 × (101.1 − 80) = −42.2; 20 + 0.1 × 42.2 = 24.22.
**Say:** each step closes four fifths of the gap, without knowing where the bottom is.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---
# Choose the Step Size, **Live**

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

# Where the Steps Stop: the **Mean**

<div class="card card-primary card-glass pad-compact mt-md">

## 🎯 **At the bottom the derivative is zero**

$$\frac{dS}{d\mu} = -2\sum_{i=1}^{N} (y_i - \hat\mu) = 0 \quad\Longrightarrow\quad \sum_i y_i = N\hat\mu \quad\Longrightarrow\quad \hat\mu = \frac{1}{N}\sum_i y_i$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🌡️ **Four hours**

$\hat\mu$ = 101.1 / 4 = **25.275 °C**

</div>

<div class="card card-success card-glass pad-compact">

## 📅 **Ten years**

$\hat\mu$ = 71.60 / 10 = **7.16 °C**

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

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

<div class="card card-warning card-glass pad-compact mt-md">

❓ Start at μ = 20 with η = 0.2: does it settle?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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
# A Line Through Ten **Years**

Two numbers to fit, and S over them as a surface.

<!--
**Say:** the same walk downhill, now for a line: a slope and an intercept, so S is a surface, not a curve.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# A Flat Line and a Sloped **Line**

<div class="card card-info card-glass pad-compact mt-sm">

🧩 Open numbers: μ for the flat line; a and b for the sloped one. **Fitting** finds their best values.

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

# Two Guessed **Lines**

<div class="card card-info card-glass pad-compact mt-sm">

📐 $f(x) = a\,x + b$, x = years since 2016. The sticks are the misses. Which line is best of all?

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

# The Update Rule for a **Line**

<div class="card card-primary card-glass pad-compact mt-md">

## 👣 **One step for each, with** $\hat y_i = a\,x_i + b$ **and** $S = \sum (\hat y_i - y_i)^2$

$$a \leftarrow a - \eta \sum_i 2\,(\hat y_i - y_i)\,x_i \qquad\qquad b \leftarrow b - \eta \sum_i 2\,(\hat y_i - y_i)$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## 🔢 **From a = 0, b = 7, η = 0.003**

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

# The Path **Downhill**

<div class="card card-info card-glass pad-compact mt-sm">

🗺️ Lines of equal S, like heights on a map: 500 steps from (0, 7) to (−0.56 per decade, 7.41). Right: S above its lowest value.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_descent_line.svg">

<!--
**Say:** the slope now in °C per decade, ten times the number per year: −0.056 a year is −0.56 a decade. Across the valley S is steep, along it nearly flat: the steepness differs 103 times, and one η has to suit both. Right: how far S still is above its lowest value, on an axis where each mark is ten times smaller than the one above; it falls tenfold every 60 steps or so.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---
# The Path Down the Valley of **S(a, b)**

<div class="note-text">S as the height over the map: 4.71 at (0, 7), 4.20 at the bottom.</div>

<DescentValley class="fig-fill mt-sm" />

<!--
**Do:** press 0, then 1, 2, 3: the first steps jump across the steep valley (0.157, 0.020, 0.104 per decade). Press play: the zigzag, then the long creep along the floor to (−0.56, 7.41). Press "along the valley" and set η = 0.0034: the path swings from wall to wall; 0.004 and "from above": it flies off at step 6. Drag to turn.
**Say:** each step goes against the slope of S in both directions at once. Across the valley S is 103 times steeper than along it, so one η has to suit both: the steep side sets how large η may be, the flat side how many steps it takes.
**If asked:** the steps diverge for η above 0.0034, two divided by the steepness across the valley.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Best **Line**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-success card-glass pad-compact">

📉 **S = 4.20**, below A (4.45) and B (6.19): where the path ends.

</div>

<div class="card card-info card-glass pad-compact">

Through (4.5, 7.16): the middle year and the mean. 7.41 − 0.056 × 4.5 = 7.16.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_best_line.svg">

</div>

<!--
**Say:** the end of the path of the slide before: no other line has a smaller S. The dashed lines are the two guesses. The best line passes through the mean point: the middle year and the mean of the ten.
(~1.5 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-warning card-glass pad-compact mt-md">

❓ The ten years with η = 0.006 instead of 0.003?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

**Flies off**: above η ≈ 0.0034 each step overshoots across the steep valley.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** the steep direction sets the largest step; the flat one sets how many steps it takes.
(~1 min)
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

# The Ten Yearly Means with Error **Bars**

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact">

## 📏 **A bar: the point ± σ**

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

# Where σ = 0.70 °C Comes **From**

<div class="card card-success card-glass pad-compact mt-md">

## 📅 **The scatter of the ten yearly means**

$$s = \sqrt{\frac{\sum_i (y_i - \bar y)^2}{N - 1}} = \sqrt{\frac{4.451}{9}} = 0.70\,{}^{\circ}\mathrm{C}$$

</div>

<div class="card card-info card-glass pad-compact mt-md">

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

# The Gaussian: a Bell of Width **σ**

<div class="fig-fill grid-side mt-sm">

<div class="card card-primary card-glass pad-compact">

## 🔔 **μ = 7.16 °C, σ = 0.70 °C**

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

# A Miss Counted in Error **Bars**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

## 📅 **2016 against the flat line at 7.16 °C, σ = 0.70 °C**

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

<div class="card card-warning card-glass pad-compact mt-md">

❓ A point 1.40 °C above the line, σ = 0.70 °C: what does it add to χ²?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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

# Your Line, **Live**

<div class="card card-warning card-glass pad-compact mt-sm">

❓ Drag the line or its ends; tap a year. Who can beat **9.08**, the flat line?

</div>

<FitLine class="fig-fill mt-sm" slope-first />

<!--
**Do:** drag the line up and down, then one end, while the room watches χ² and the bar of ten terms; tap 2023 and 2025, the largest terms. Take two lines from the room. Last, press "best fit": a = −0.056, b = 7.41, least squares 8.56.
**Say:** no line beats 8.56: the bottom of the valley of the walk downhill, now counted in error bars, 4.20 / 0.70² = 8.56.
**If asked:** "best fit" rounds the line to −0.056 and 7.41, so that line's own χ² reads 8.57; the exact minimum is the "least squares" mark, 8.56.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# χ² Around Its **Minimum**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

📈 −0.056 °C a year = **−0.56 °C per decade**.

</div>

<div class="card card-secondary card-glass pad-compact">

χ² is a parabola: **8.56** at −0.56, **9.56** at −0.56 ± 0.77.

</div>

<div class="card card-success card-glass pad-compact">

**One σ raises χ² by 1.**

</div>

</div>

<img class="fig" src="/figures/viz_fitting_chi2_slope.svg">

</div>

<!--
**Say:** from here the slope is given per decade, ten times the number per year: −0.56 reads more easily than −0.056. Move the slope away from its best value, let the intercept follow, and χ² climbs. Where it has risen by 1 lies one standard deviation of the slope. A narrow parabola means a well-known slope.
**Ask:** where does the parabola cross the dashed line of no trend? At 9.08, the flat line: less than 1 above the minimum.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Ten Years Cannot Show This **Trend**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-success card-glass pad-compact">

**−0.56 ± 0.77 °C per decade**

</div>

<div class="card card-info card-glass pad-compact">

Zero lies 0.7 σ away.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_band.svg">

</div>

<!--
**Say:** for this station, ten years do not say whether it got warmer. Every line in the fan fits within one σ, and they all pass near the mean point.
**Ask:** is it then not getting warmer? Not shown either way: ten years are too few to measure a trend of this size.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# What **± 0.77** Means

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

🔔 The slope: a Gaussian, σ = 0.77 °C per decade.

</div>

<div class="card card-secondary card-glass pad-compact">

**68 %**: −1.3 to +0.2

</div>

<div class="card card-accent card-glass pad-compact">

**95 %**: −0.56 ± 1.54, −2.1 to +1.0

</div>

<div class="card card-success card-glass pad-compact">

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
---
# Quick **Check**

<div class="card card-warning card-glass pad-compact mt-md">

❓ Lowest χ² = 20.0. What χ² marks one σ? Two σ?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

One σ: **21.0**. Two σ: 20.0 + 2² = **24.0**.

</div>

<!--
**Ask:** the question; wait for two or three answers from the room.
**Do:** click for the answer.
**Say:** the rule of slide "χ² Around Its Minimum": one σ raises χ² by 1, two σ by 4.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# What the Line **Misses**

Year by year, and with too many parameters.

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

<div class="card card-secondary card-glass pad-compact">

The largest, 2023: +1.29 °C.

</div>

<div class="card card-success card-glass pad-compact">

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
# A Curve Through Every **Point**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-warning card-glass pad-compact">

🎢 Degree 9, ten parameters: through all ten years, χ² = 0, and **307 °C** for 2026.

</div>

<div class="card card-success card-glass pad-compact">

The line, two parameters: χ² = 8.56, and 6.85 °C.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_too_many.svg">

</div>

<!--
**Say:** each added parameter lowers χ², down to 0 with ten parameters for ten points: then nothing is left to test. Between the points the curve swings wildly, and beyond the last one it shoots off. Fitting the noise is called overfitting.
**Ask:** which model would you use for 2026? The constant or the line: their forecasts, 7.16 and 6.85, differ by less than one year's scatter.
(~2 min)
-->

---
hideInToc: true
---

# When a Parameter Earns Its **Place**

<div class="card card-primary card-glass pad-compact mt-md">

## ⚖️ **A parameter earns its place**

when it lowers χ² by clearly more than 1.

</div>

<div class="card card-warning card-glass pad-compact mt-md">

## 📉 **The slope of ten years**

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

<div class="card card-warning card-glass pad-compact mt-md">

❓ A new parameter lowers χ² from 20.0 to 12.0. Keep it?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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

# Reading the **Residuals**

<div class="grid-3 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 🌊 **A pattern**

A term is missing.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔗 **Runs**

Neighbours alike: the ± is too small.

</div>

<div class="card card-accent card-glass pad-compact">

## 📍 **One point far off**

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

# Writing Up the **Fit**

What a reader needs, and the answer for the ten years.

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
**If asked:** a new sensor from 2021 reading 0.5 °C high would turn −0.56 into +0.20 ± 0.77 per decade, with χ² = 9.50, still a good fit: the ± from the scatter cannot see it (For the Curious, "A Shift the Fit Cannot See").
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Trend of the Ten **Years**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-warning card-glass pad-compact">

Two picked years: +1.80 or −2.33 °C.

</div>

<div class="card card-success card-glass pad-compact">

All ten: **−0.56 ± 0.77 °C per decade**.

</div>

<div class="card card-info card-glass pad-compact">

20 years would measure ± 0.27; 40 years ± 0.10.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_band.svg">

</div>

<!--
**Say:** back to the two picked years of the start of the part. Every year counts once, the scatter sets the ±, and the honest answer for this station is "not yet measurable".
**Ask:** what would you need to answer it? More years, from the same station and the same sensor.
**If asked:** with the same σ, the ± of a slope falls as N to the power 1.5: twice the years, 2.8 times smaller, 0.77 / 2.84 = 0.27; four times, 8 times smaller, 0.10.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# Rebuilding the Result with One **Command**

The four scripts behind the slope.

<!--
**Say:** the answer is a number; now the steps that made it, written down so that one command makes it again.
(~0.5 min)
-->
---
hideInToc: true
---

# The Fit as a Chain of **Files**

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

# One Command Rebuilds It: **rebuild.sh**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **rebuild.sh**

```bash
set -e
mkdir -p results
python scripts/check_hours.py
python scripts/yearly_means.py
python scripts/fit_line.py
python scripts/plot_fit.py
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 💻 **zsh · Git Bash**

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

# Delete the Results, Rebuild, **Compare**

<div class="card card-primary card-glass pad-compact mt-md">

## 💻 **zsh · Git Bash**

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

# The Environment, Written **Down**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 💻 **zsh · Git Bash**

```text
$ conda create -n weather -c conda-forge python matplotlib
$ conda env export --from-history > environment.yml
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 📄 **environment.yml**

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

# The README Says How to **Rebuild**

<div class="card card-primary card-glass pad-compact mt-md">

## 📄 **README.md**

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
---
# A Step Out of **Date**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Step | Reads, saved at | Writes, saved at | Out of date? |
| --- | --- | --- | --- |
| check_hours.py (1) | weather.csv 5 | hours_checked.csv 6 | no |
| yearly_means.py (1) | hours_checked.csv 6 | yearly_means.csv 7 | no |
| fit_line.py (**9**) | yearly_means.csv 7 | fit.txt 8 | **yes**: the script is newer |
| plot_fit.py (1) | yearly_means.csv 7 | fit.svg 8 | no |

</div>

<div class="note-text mt-md">Out of date: an input, data or script, saved after the output.</div>

<!--
**Say:** the numbers are the times each file was last saved. fit_line.py was edited at 9, after fit.txt was written at 8: only the fit runs again. Rerunning a step makes its output newer, so the steps after it follow: an edit of check_hours.py would rerun all four.
(~3 min)
-->

---
hideInToc: true
---
# Quick **Check**

<div class="card card-warning card-glass pad-compact mt-md">

❓ You recolour the line in plot_fit.py. Which steps rerun?

</div>

<div v-click class="card card-success card-glass pad-compact mt-md">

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

# The Same Steps as **Rules**

<div class="card card-primary card-glass pad-compact mt-md">

## 📄 **One step, written as a rule**

```python
rule fit:
    input:  "results/yearly_means.csv"
    output: "results/fit.txt"
    script: "scripts/fit_line.py"
```

</div>

<div class="note-text mt-md">A tool reads such rules, draws the chain itself and runs only the out-of-date steps.</div>

<!--
**Say:** the same information as the chain on the screen a few slides back, one step at a time: what it reads, what it writes, which script. Snakemake is such a tool; it came out of bioinformatics and is used in physics too.
(~2 min)
-->
---
hideInToc: true
---

# **Recap**: You Can Now…

<div class="card card-success card-glass pad-compact table-compact mt-md">

| Part | You can now |
| --- | --- |
| 🖥️ **Hardware** | match the work to a CPU, a GPU or an FPGA |
| 📈 **Fitting** | find a line by walking downhill on S, read its ± from Δχ² = 1 and its residuals |
| ♻️ **Reproducibility** | write an analysis as a chain of files that one command rebuilds |

</div>

<!--
**Say:** one line per part, each with a number from today: a million numbers in 20 rounds of pairs; −0.56 ± 0.77 °C per decade; bash rebuild.sh gives the same line after the results are deleted.
(~1 min)
-->
---
layout: section
hideInToc: true
---

# For the **Curious**

Derivations, matrices, faster minimisers, and two fits from physics.

<!--
**Say:** optional: for the time left, or to read after the lecture.
(~0.5 min)
-->

---
hideInToc: true
---

# The Slope of S by Formula and by **Nudge**

```py {monaco-run} {autorun:false}
y = [27.3, 25.6, 24.6, 23.6]            # 21 July 2019, 20:00 to 23:00
def S(mu):                              # the sum of squared deviations
    total = 0
    for v in y:
        total = total + (v - mu) ** 2
    return total
h = 0.001                               # a small nudge
for mu in [24, 25, 26]:
    slope = -2 * (sum(y) - 4 * mu)      # the formula
    print(mu, round(slope, 3), round((S(mu + h) - S(mu)) / h, 3))   # 25 -2.2 -2.196
```

<!--
**Do:** press ▶. Each row: μ, the slope by the formula, the slope by the nudge.
**Say:** the two columns agree to the third decimal; the rest is the h² of "The Derivative of a Square". A derivative worked out on paper is checked this way before a program uses it.
**Ask:** where does the sign change? Between 25 and 26: at 25.275.
(~2 min)
-->

---
hideInToc: true
---

# Too Many **Parameters**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

## 📈 **Polynomials through the ten years**

| Degree | Parameters | χ² | 2026 (°C) |
| --- | --- | --- | --- |
| 0 | 1 | 9.08 | 7.16 |
| 1 | 2 | 8.56 | 6.85 |
| 3 | 4 | 6.83 | 5.18 |
| 5 | 6 | 4.03 | −1.42 |
| 8 | 9 | 0.53 | 93.25 |
| 9 | 10 | 0.00 | 306.66 |

</div>

<div class="stack-tight" style="margin-top:0;">

<div class="card card-warning card-glass pad-compact">

## 🎢 **Every term lowers χ²**

and the forecast for 2026 goes wild.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🧵 **Degree 9**

Ten parameters, ten points: χ² = 0, nothing left to test.

</div>

</div>

</div>

<!--
**Say:** a polynomial of degree 9 has ten free numbers and passes through every point. It follows the weather of each year, not the climate, and its next value is nonsense.
**Ask:** which model would you use for 2026? The constant or the line: their forecasts, 7.16 and 6.85, differ by less than one year's scatter.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Three Parts of a **Fit**

<div class="card card-info card-glass pad-compact mt-sm">

🧩 A model with open parameters, data with their scatter, a measure of the miss. The fit: the parameter values with the **smallest miss**.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_parts.svg">

<!--
**Say:** every fit in physics, finance or machine learning has these three parts. Today: which measure of the miss, why, how to find its lowest point, and how sure that point is.
**If asked:** σ = 0.70 °C is how much the ten yearly means scatter around their mean.
(~1.5 min)
-->

---
hideInToc: true
---

# χ² of the Flat Line, Year by **Year**

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

| Year | y (°C) | y − 7.16 | pull | pull² |
| --- | --- | --- | --- | --- |
| 2016 | 7.605 | 0.445 | 0.64 | 0.40 |
| 2017 | 6.508 | −0.652 | −0.93 | 0.87 |
| 2018 | 7.975 | 0.815 | 1.16 | 1.35 |
| 2019 | 7.270 | 0.110 | 0.16 | 0.02 |
| 2020 | 6.831 | −0.329 | −0.47 | 0.22 |
| 2021 | 7.248 | 0.088 | 0.13 | 0.02 |
| 2022 | 6.600 | −0.560 | −0.80 | 0.64 |
| 2023 | 8.310 | 1.150 | 1.64 | 2.70 |
| 2024 | 7.273 | 0.113 | 0.16 | 0.03 |
| 2025 | 5.982 | −1.178 | −1.68 | 2.83 |

</div>

<div class="stack-tight" style="margin-top:0;">

<div class="card card-secondary card-glass pad-compact">

## 📏 **The pull**

$\dfrac{y_i - 7.16}{\sigma}$: the miss in units of σ = 0.70.

</div>

<div class="card card-success card-glass pad-compact">

## ➕ **The sum**

χ² = 0.40 + 0.87 + … + 2.83 = **9.08**

</div>

<div class="card card-warning card-glass pad-compact">

2023 and 2025 give 5.53 of the 9.08.

</div>

</div>

</div>

<!--
**Say:** a point one σ away adds 1, two σ away adds 4. The squares make the far points count most.
**Do:** first row on the board: 7.605 − 7.16 = 0.445; / 0.70 = 0.64; squared, 0.40.
(~2 min)
-->

---
hideInToc: true
---

# At the Best Line, Every Nudge Raises **χ²**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Line | a (°C per year) | b (°C, in 2016) | χ² |
| --- | --- | --- | --- |
| the best line | −0.056 | 7.41 | **8.56** |
| a + 0.02 | −0.036 | 7.41 | 8.80 |
| a − 0.02 | −0.076 | 7.41 | 8.80 |
| b + 0.2 | −0.056 | 7.61 | 9.38 |
| b − 0.2 | −0.056 | 7.21 | 9.38 |

</div>

<div class="note-text mt-md">At the lowest point the slope of χ² is zero in a and in b.</div>

<!--
**Say:** as for the four hours, where S was flat at its lowest point, now with two numbers: moving a or b either way raises χ². So at the best line both slopes of χ² are zero, and that gives two equations.
**If asked:** the table nudges the exact minimum, a = −0.0555, b = 7.4099. From the rounded −0.056 and 7.41, χ² reads 8.79 and 8.81, 9.37 and 9.40.
(~1.5 min)
-->
---
hideInToc: true
class: fill
---
# χ² over Slope and Intercept: One Lowest **Point**

<Chi2Valley class="fig-fill mt-sm" />

<!--
**Do:** let it turn once. Press "across it": a U, the best line at the bottom, 8.56. Press "along the valley": the floor falls gently to the same point. Drag to turn it by hand.
**Say:** every line is one point of the floor: its slope and its intercept. The height is its χ². The nudges of the table are the two orange points, both higher. At the lowest point the surface is flat in both directions.
**If asked:** the valley is narrow and slanted because slope and intercept trade off: a steeper line through the mean point needs a higher start in 2016.
(~2 min)
-->

---
hideInToc: true
---

# The **Pulls** of the Line

<div class="card card-primary card-glass pad-compact mt-md table-compact">

| 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.28 | −1.21 | 0.97 | 0.04 | −0.51 | 0.17 | −0.68 | 1.84 | 0.44 | −1.33 |

pull = residual / σ, σ = 0.70 °C

</div>

<div class="grid-3 mt-md gap-md">

<div class="card card-success card-glass pad-compact">

## 🎯 **Around 0**

They add up to 0.

</div>

<div class="card card-secondary card-glass pad-compact">

## 📏 **Two in three within ±1**

Here 7 of 10.

</div>

<div class="card card-accent card-glass pad-compact">

## ⚠️ **One in 20 beyond ±2**

Here none.

</div>

</div>

<!--
**Say:** pulls have no unit, so points with different σ can be compared on one scale. They add up to zero because of the second normal equation: the line passes through the mean point. These three checks describe a Gaussian of width 1: what a right model with the right σ leaves.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# The Best Line from Five **Sums**

Both slopes of χ² set to zero, and solved.

<!--
**Say:** the derivative of the first section, now for two parameters at once. The answer is a formula of five sums of the data.
(~0.5 min)
-->

---
hideInToc: true
---

# The Normal **Equations**

<div class="card card-primary card-glass pad-compact mt-md">

## 🟰 **Both derivatives zero, multiplied out (σ cancels)**

$$a\sum x_i^2 + b\sum x_i = \sum x_i y_i \qquad\qquad a\sum x_i + b\,N = \sum y_i$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## ➕ **The data enter through five numbers**

$$N, \qquad \sum x_i, \qquad \sum y_i, \qquad \sum x_i^2, \qquad \sum x_i y_i$$

</div>

<div class="card card-info card-glass pad-compact mt-md">

Two equations, two unknowns: the **normal equations**. Ten points or a million, still five sums.

</div>

<!--
**Do:** on the board, the second one: Σ(y_i − a x_i − b) = 0 splits into Σy_i − aΣx_i − N b = 0.
**Say:** σ is the same for every year, so it divides out: the best line does not depend on σ. Its uncertainty will.
(~2 min)
-->

---
hideInToc: true
---

# Slope and Intercept from the **Sums**

<div class="card card-primary card-glass pad-compact mt-md">

## ✂️ **Solve the two equations**

$$\Delta = N\sum x_i^2 - \Big(\sum x_i\Big)^2$$

$$\hat a = \frac{N\sum x_i y_i - \sum x_i \sum y_i}{\Delta} \qquad\qquad \hat b = \frac{\sum x_i^2 \sum y_i - \sum x_i \sum x_i y_i}{\Delta}$$

</div>

<div class="card card-info card-glass pad-compact mt-md">

📋 The formula behind a spreadsheet's trend line.

</div>

<!--
**Say:** multiply the second equation by Σx_i, the first by N, subtract: b drops out and â is left. The same for b̂.
**If asked:** Δ is zero only when all x_i are equal: then no line is defined.
(~2 min)
-->

---
hideInToc: true
---
# The Five Sums for the Ten **Years**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| N | Σx | Σy | Σx² | Σxy | Δ |
| --- | --- | --- | --- | --- | --- |
| 10 | 45 | 71.60 | 285 | 317.62 | 10 × 285 − 45² = 825 |

</div>

<div class="card card-success card-glass pad-compact mt-md">

$$\hat a = \frac{10 \times 317.62 - 45 \times 71.60}{825} = -0.056\,{}^{\circ}\mathrm{C}\text{ a year} \qquad \hat b = \frac{285 \times 71.60 - 45 \times 317.62}{825} = 7.41\,{}^{\circ}\mathrm{C}$$

</div>

<!--
**Say:** x is the year counted from 2016, 0 to 9; y the yearly mean. Five sums of the data, then the two formulas: the slope and the intercept of the line. Nothing in them knows about weather: any two columns of numbers go through the same steps.
(~2 min)
-->

---
hideInToc: true
---

# Each Step Multiplies the Gap by **1 − 8η**

<div class="card card-primary card-glass pad-compact mt-md">

## ✏️ **One step, the gap to the mean**

$\dfrac{dS}{d\mu} = -2N\,(\hat\mu - \mu)$, so

$$\mu_{\text{new}} - \hat\mu = (1 - 2N\eta)\,(\mu - \hat\mu) = (1 - 8\eta)\,(\mu - \hat\mu)$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md table-compact">

| η | 0.01 | 0.1 | 0.25 | 0.3 |
| --- | --- | --- | --- | --- |
| 1 − 8η | 0.92 | 0.2 | −1 | −1.4 |
| each step | creeps | settles | swings forever | flies off |

</div>

<!--
**Say:** the whole behaviour in one factor. Between 0 and 1: steady approach. Between −1 and 0: overshoot that still settles. −1: a swing that never ends. Beyond: each step lands farther away.
**Do:** check η = 0.1 against the table of three steps: the gap 5.275, then 1.055, 0.211.
(~2 min)
-->

---
hideInToc: true
---

# The Step Size in **Python**

```py {monaco-run} {autorun:false}
y = [27.3, 25.6, 24.6, 23.6]            # 21 July 2019, 20:00 to 23:00
mu, eta = 20.0, 0.1                     # <-- try eta = 0.25, 0.3, 0.01
for step in range(1, 6):
    slope = -2 * (sum(y) - 4 * mu)      # dS/dmu
    mu = mu - eta * slope
    print(step, round(mu, 3))           # 1 24.22 2 25.064 3 25.233 4 25.267 5 25.273
```

<div class="grid-2 mt-md gap-md" v-click>

<div class="card card-warning card-glass pad-compact">

η = 0.3: 32.66, 14.936, 39.75, 5.011, 53.645

</div>

<div class="card card-info card-glass pad-compact">

η = 0.01: 20.422, 20.81, 21.167, 21.496, 21.798

</div>

</div>

<!--
**Do:** press ▶ with 0.1, then change eta to 0.3, 0.25 and 0.01, pressing ▶ each time; the click shows two of the runs, for a room without the network.
**Ask:** before each run: will it settle, swing or fly off?
(~2.5 min)
-->

---
hideInToc: true
---

# Gradient Descent on Ten **Years**

```py {monaco-run} {autorun:false}
y = [7.6045, 6.5078, 7.9745, 7.2697, 6.8314, 7.2478, 6.5997, 8.3102, 7.2729, 5.9821]
a, b, eta = 0.0, 7.0, 0.003             # the start and the step size
for step in range(1, 501):
    ga, gb = 0, 0
    for x in range(10):                 # x = years since 2016
        r = a * x + b - y[x]            # the model minus the data
        ga, gb = ga + 2 * r * x, gb + 2 * r
    a, b = a - eta * ga, b - eta * gb
    if step in (1, 2, 3, 100, 500):
        print(step, round(a, 4), round(b, 3))   # ... 500 -0.0555 7.41
```

<!--
**Do:** press ▶: steps 1, 2, 3, 100, 500. Then set eta = 0.004 and run again.
**Say:** after 500 steps the closed form: −0.0555 and 7.41. With 0.004 the steps grow instead.
**If asked:** the first steps swing the slope up and down: 0.0157, 0.0020, 0.0105.
(~3 min)
-->

---
hideInToc: true
---

# No Closed Form for the **Cycle**

<div class="card card-primary card-glass pad-compact mt-md">

## 🌊 **The yearly cycle, three parameters**

$$T(d) = c - A\cos\frac{2\pi\,(d - d_0)}{365.25}$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 🚫 **d₀ inside the cosine**

$\partial\chi^2 / \partial d_0 = 0$ cannot be solved for d₀.

</div>

<div class="card card-success card-glass pad-compact">

## 👣 **What is left**

χ² and its slope at any point. Step downhill, repeat.

</div>

</div>

<!--
**Say:** d is the day, counted from 1 January 2016; c is the level, A the amplitude, d₀ the coldest day. The derivative with respect to d₀ has d₀ inside a cosine, and no rearranging gets it out.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Ten Years Around a Flat **Line**

<div class="card card-info card-glass pad-compact mt-sm">

📊 Model: 7.16 °C every year. Each yearly mean scatters around it as a Gaussian of σ = 0.70 °C, the scatter of the ten.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_gauss.svg">

<!--
**Say:** each orange bell is the probability density of a yearly mean if the model is right. The dotted line from each point to its bell is that density: high near the line, low for 2023 and 2025.
(~1.5 min)
-->

---
hideInToc: true
---

# The Likelihood of Ten **Years**

<div class="card card-primary card-glass pad-compact mt-md">

## ✖️ **Independent years: the densities multiply**

$$L(\mu) = \prod_{i=1}^{10} p(y_i \mid \mu)$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md table-compact">

| 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.47 | 0.37 | 0.29 | 0.56 | 0.51 | 0.57 | 0.41 | 0.15 | 0.56 | 0.14 |

L(7.16) = 0.47 × 0.37 × … × 0.14 ≈ **4 × 10⁻⁵**

</div>

<div class="card card-info card-glass pad-compact mt-md">

**Maximum likelihood**: the parameters that make L largest.

</div>

<!--
**Say:** L is the probability density of all ten values at once, read as a function of the model's parameters. A tiny number, and that is normal: ten densities below 1 multiplied.
**Ask:** which two years pull L down most? 2023 and 2025, the farthest from the line.
(~2 min)
-->

---
hideInToc: true
---

# Maximum Likelihood Is Minimum **χ²**

<div class="card card-primary card-glass pad-compact mt-md">

## 🪵 **The logarithm: a product becomes a sum**

$\ln(ab) = \ln a + \ln b$ and $\ln e^u = u$, so

$$-2\ln L = \sum_{i} \frac{\big(y_i - f(x_i)\big)^2}{\sigma^2} + \text{const} = \chi^2 + \text{const}$$

χ²: the squared misses in units of σ, added up.

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔢 **Line at 7.16**

−2 ln L = 20.33 = **9.08** + 11.25

</div>

<div class="card card-success card-glass pad-compact">

## 🎯 **Least squares**

Largest L, smallest χ²: the same parameters.

</div>

</div>

<!--
**Say:** f(x_i) is what the model says for point i: here 7.16 every year, or a line. The constant is 20 ln(0.70 √2π) = 11.25, the same for every model, so it never moves the minimum. With Gaussian scatter, the most probable model is the one with the smallest χ², "chi-squared".
**If asked:** with a different σ_i for each point, each term keeps its own σ_i²: a precise point counts more.
(~3 min)
-->

---
hideInToc: true
---

# Why **Δχ² = 1**

<div class="card card-primary card-glass pad-compact mt-md">

## 🔔 **Near the minimum χ² is a parabola, so L is a Gaussian in a**

$$\chi^2(a) = \chi^2_{\min} + \frac{(a - \hat a)^2}{\sigma_a^2} \quad\Longrightarrow\quad L \propto e^{-\chi^2/2} \propto e^{-(a - \hat a)^2 / 2\sigma_a^2}$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## 🔢 **At â ± σₐ**

$\left(\sigma_a / \sigma_a\right)^2 = 1$: χ² = 8.56 + 1 = **9.56**

</div>

<div class="card card-info card-glass pad-compact mt-md">

∝: proportional to. The width of that Gaussian is the uncertainty of the slope, σₐ.

</div>

<!--
**Say:** the likelihood of the slope is a Gaussian bell; its σ is read off where χ² has risen by 1. Two σ raise χ² by 4.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Too Few **Parameters**

<div class="card card-warning card-glass pad-compact mt-sm">

⚠️ A constant leaves the whole cycle in its residuals. A second cosine (k = 5) gains nothing: 2.94 °C again.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_too_few.svg">

<!--
**Say:** a pattern left in the residuals names the missing term: here a wave of one year. Once the residuals look like scatter, a further term gains almost nothing: 2.942 to 2.936 °C.
(~1.5 min)
-->

---
hideInToc: true
---

# The Logarithm Turns a Product into a **Sum**

<div class="card card-primary card-glass pad-compact mt-sm">

## 🪵 **ln x: the power of e = 2.718 that gives x**

$e^{-0.755} = 0.47$, so $\ln 0.47 = -0.755$; $\ln 0.37 = -0.994$; $\ln 1 = 0$, and below 1 ln is negative.

</div>

<FormulaSteps class="mt-md" steps="
  \ln(a b) = \ln \, a + \ln \, b
  \ln(0.47 \times 0.37) = \ln \, 0.1739 = -1.749
  \ln \, 0.47 + \ln \, 0.37 = -0.755 - 0.994 = -1.749
" />

<div class="card card-success card-glass pad-compact mt-md">

Ten years: L ≈ 3.9 × 10⁻⁵ and ln L = −10.16, the sum of the ten logarithms.

</div>

<!--
**Say:** a logarithm answers "e to what power?". Multiplying two numbers adds their logarithms, so the product of ten densities, a tiny number, becomes a sum of ten moderate ones.
**Do:** two clicks: the densities of 2016 and 2017 on the left, then on the right; both give −1.749.
**If asked:** ln is `math.log` in Python: math.log(0.47) = −0.755.
(~2 min)
-->

---
hideInToc: true
---

# The Ten Years in a **Table**

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

| Year | x | y (°C) | x² | x·y |
| --- | --- | --- | --- | --- |
| 2016 | 0 | 7.605 | 0 | 0 |
| 2017 | 1 | 6.508 | 1 | 6.508 |
| 2018 | 2 | 7.975 | 4 | 15.950 |
| 2019 | 3 | 7.270 | 9 | 21.810 |
| 2020 | 4 | 6.831 | 16 | 27.324 |
| 2021 | 5 | 7.248 | 25 | 36.240 |
| 2022 | 6 | 6.600 | 36 | 39.600 |
| 2023 | 7 | 8.310 | 49 | 58.170 |
| 2024 | 8 | 7.273 | 64 | 58.184 |
| 2025 | 9 | 5.982 | 81 | 53.838 |

</div>

<div class="stack-tight" style="margin-top:0;">

<div class="card card-success card-glass pad-compact">

## ➕ **The five sums**

N = 10

Σx = 45

Σy = 71.60

Σx² = 285

Σxy = 317.62

</div>

<div class="card card-info card-glass pad-compact">

x = years since 2016. y: three decimals.

</div>

</div>

</div>

<!--
**Say:** x counts the years from 2016, so the numbers stay small: Σx = 0 + 1 + … + 9 = 45, Σx² = 285.
**Do:** let the room check one row: 2018, x = 2: x² = 4, x·y = 15.950.
(~2 min)
-->

---
hideInToc: true
---

# The Sums Pushed **Through**

<div class="card card-primary card-glass pad-compact mt-sm">

➕ N = 10, Σx = 45, Σy = 71.60, Σx² = 285, Σxy = 317.62

</div>

<FormulaSteps mode="morph" class="mt-md" steps="
  \Delta = N \sum x_i^2 - (\sum x_i)^2
  \Delta = 10 \times 285 - 45^2
  \Delta = 2850 - 2025
  \Delta = 825
" />

<FormulaSteps mode="morph" class="mt-md" steps="
  â = \frac{N \sum x_i y_i - \sum x_i \sum y_i}{\Delta}
  â = \frac{10 \times 317.62 - 45 \times 71.60}{825}
  â = \frac{3176.2 - 3222.0}{825}
  â = -0.056 °C \; \text{a year}
" />

<FormulaSteps mode="morph" class="mt-md" steps="
  b̂ = \frac{\sum x_i^2 \sum y_i - \sum x_i \sum x_i y_i}{\Delta}
  b̂ = \frac{285 \times 71.60 - 45 \times 317.62}{825}
  b̂ = \frac{20\,406.0 - 14\,292.9}{825}
  b̂ = 7.41 °C
" />

<div class="card card-success card-glass pad-compact mt-md" v-click>

**−0.56 °C per decade**, starting from 7.41 °C in 2016.

</div>

<!--
**Do:** three clicks per formula, the sums in place of the symbols, the products, the result; the room can follow on a calculator.
**Say:** the slope is a small difference of two large numbers, 3176.2 and 3222.0: keep every digit of the sums until the end.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The ± with More **Years**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

σₐ falls as $N^{-3/2} = 1 / (N\sqrt{N})$: twice the years, 2.8 times smaller.

</div>

<div class="card card-secondary card-glass pad-compact table-compact">

| Years | σₐ (°C per decade) |
| --- | --- |
| 10 | 0.77 |
| 20 | 0.27 |
| 40 | 0.10 |

</div>

</div>

<img class="fig" src="/figures/viz_fitting_years_needed.svg">

</div>

<!--
**Say:** with the same σ = 0.70 a year, 20 years would put a slope of 0.56 per decade two σ from zero; 40 years would measure 0.2 per decade.
**If asked:** for N years one apart, Σ(x_i − x̄)² = N(N² − 1)/12.
(~1.5 min)
-->

---
hideInToc: true
---

# Why the **Squares**

<div class="grid-3 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## ➕ **Plain misses**

$\sum (y_i - \mu)$

μ = 100 gives −298.9: no lowest point.

</div>

<div class="card card-secondary card-glass pad-compact">

## 📏 **Sizes of misses**

$\sum |y_i - \mu|$

4.7 for every μ from 24.6 to 25.6: no single answer.

</div>

<div class="card card-success card-glass pad-compact">

## ◻️ **Squares**

$\sum (y_i - \mu)^2$

One lowest point. A large miss counts more: 2.3² = 5.29, 0.6² = 0.36.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

Gaussian scatter, too, leads to the squares.

</div>

<!--
**Say:** the plain sum can be pushed as low as we like, so it ranks nothing. The sum of sizes is flat between the two middle values: any μ from 24.6 to 25.6 ties, the median's range. The squares give one answer.
**If asked:** the sum of sizes is the right measure for scatter with long tails; it is minimised by the median.
(~2 min)
-->

---
hideInToc: true
---

# How Probable Is **2016**?

<div class="card card-primary card-glass pad-compact mt-sm">

## 🔔 **The Gaussian with the model's value as its centre: y = 7.605 (2016), μ = 7.16, σ = 0.70**

</div>

<FormulaSteps class="mt-md" steps="
  p(y | \mu) = \frac{1}{\sigma \sqrt{2\pi}} \exp(-\frac{(y - \mu)^2}{2 \sigma^2})
  = \frac{1}{0.70 \sqrt{2\pi}} \exp(-\frac{(7.605 - 7.16)^2}{2 \times 0.70^2})
  = \frac{0.82}{1.75}
  = 0.47 \; \text{per} °C
" />

<div class="note-text mt-md">A density: a window 0.1 °C wide at 7.6 holds a chance of about 0.47 × 0.1 = 0.047.</div>

<!--
**Do:** three clicks: the numbers of 2016 in place of the symbols; the two factors, e to the −0.20 = 0.82 and 0.70 √(2π) = 1.75; the density.
**Say:** 2016 lies (7.605 − 7.16) / 0.70 = 0.64 σ from the line, close, so its density is high.
(~2 min)
-->

---
hideInToc: true
---

# The Derivatives of χ² for a **Line**

<div class="card card-primary card-glass pad-compact mt-md">

## 📐 **χ² of a line**

$$\chi^2(a, b) = \frac{1}{\sigma^2}\sum_{i=1}^{N} (y_i - a\,x_i - b)^2$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## 🧭 **Partial derivatives: one parameter moves, the other stays**

$$\frac{\partial\chi^2}{\partial a} = -\frac{2}{\sigma^2}\sum_i x_i\,(y_i - a\,x_i - b), \qquad \frac{\partial\chi^2}{\partial b} = -\frac{2}{\sigma^2}\sum_i (y_i - a\,x_i - b)$$

</div>

<div class="card card-info card-glass pad-compact mt-md">

Raising a by h moves the miss of point i by $x_i h$: hence the extra $x_i$. At the lowest point both are **zero**.

</div>

<!--
**Say:** the rule of the square again: −2 times the miss, times how fast the miss changes with the parameter: x_i for a, 1 for b.
**If asked:** for line A (a = 0, b = 7.16), ∂χ²/∂a = 18.69; a nudge of 0.0001 gives 18.75. Positive: a smaller slope lowers χ².
(~2.5 min)
-->

---
hideInToc: true
---

# Why x Counts from **2016**

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 📅 **x = the year itself**

Δ = 10 × 40 824 285 − 20 205² = 408 242 850 − 408 242 025 = 825

b̂ = **119.35 °C**: the line in the year 0

</div>

<div class="card card-success card-glass pad-compact">

## 📍 **x = years since 2016**

Δ = 2850 − 2025 = 825

b̂ = **7.41 °C**: the line in 2016

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The same line, the same slope. The intercept is the line at **x = 0**: choose where x = 0 means something.

</div>

<!--
**Say:** with the calendar year, Δ is the difference of two nine-digit numbers that agree in their first six digits: a computer keeps enough digits, a calculator may not. And the intercept, 119 °C two thousand years ago, means nothing.
(~2 min)
-->

---
hideInToc: true
---

# The Slope as r Times the **Spreads**

<div class="card card-primary card-glass pad-compact mt-md">

## 📐 **With x and y measured from their means**

$$\hat a = \frac{\sum_i (x_i - \bar x)(y_i - \bar y)}{\sum_i (x_i - \bar x)^2} = r\,\frac{s_y}{s_x}$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔢 **Sums**

−4.581 / 82.5 = **−0.0555 °C a year**

</div>

<div class="card card-success card-glass pad-compact">

## 🔗 **Correlation**

r = −0.239, $s_y$ = 0.703 °C, $s_x$ = 3.03 years:

−0.239 × 0.703 / 3.03 = **−0.0555**

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

r, the correlation of x and y: from −1, points on a falling straight line, to +1, on a rising one. $s_x$, $s_y$: their standard deviations.

</div>

<!--
**Say:** the same slope, a third way: the correlation of Lecture 8, scaled from standard deviations of x to standard deviations of y. A weak correlation, −0.24, and a slope to match.
**If asked:** the five-sum formula is this one multiplied out.
(~2 min)
-->

---
hideInToc: true
---

# σₐ in Closed **Form**

<FormulaSteps class="mt-sm" steps="
  \sigma_a = \frac{\sigma}{\sqrt{\sum (x_i - \bar{x})^2}} = \sigma \sqrt{\frac{N}{\Delta}}
  = 0.70 \sqrt{\frac{10}{825}}
  = 0.70 \times 0.110
  = 0.077 °C \; \text{a year}
" />

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔢 **Per decade**

0.077 × 10 = **0.77 °C per decade**

</div>

<div class="card card-info card-glass pad-compact">

## 📏 **Equal σ for every point**

σ = 0.70 °C, the yearly means about their mean. No y in it: σ and the spread of the years decide it.

</div>

</div>

<!--
**Do:** three clicks: σ, N and Δ of the ten years in place of the symbols, the root, the result.
**Say:** Σ(x_i − x̄)² = 82.5 for the ten years: the farther apart the years, the better the slope is known. Doubling σ doubles σ_a.
**If asked:** â = Σ c_i y_i, a weighted sum of the ten y_i; the variances of independent terms add, so σ_a² = σ² Σ c_i² = σ² N / Δ.
**If asked:** σ from the residuals about the line instead, with n − 2 = 8: 0.72 °C and ± 0.80 per decade, the textbook error of a least-squares slope. The conclusion stays.
(~2 min)
-->

---
hideInToc: true
---

# The Intercept and Its **±**

<div class="card card-primary card-glass pad-compact mt-md">

## 📏 **The same way, for b**

$$\sigma_b = \sigma\sqrt{\frac{\sum x_i^2}{\Delta}} = 0.70 \times \sqrt{\frac{285}{825}} = 0.70 \times 0.588 = 0.41\,{}^{\circ}\mathrm{C}$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 📉 **Slope**

â = −0.056 ± 0.077 °C a year

</div>

<div class="card card-success card-glass pad-compact">

## 📍 **Intercept**

b̂ = 7.41 ± 0.41 °C, the line in 2016

</div>

</div>

<!--
**Say:** b is known less well than the mean of the ten years, ± 0.22, because 2016 lies at the edge of the data: the line pivots around its middle.
(~1.5 min)
-->

---
hideInToc: true
---

# The Line's Value for **2026**

<div class="card card-primary card-glass pad-compact mt-md">

## 🔮 **The line, one year past the data**

7.4099 − 0.0555 × 10 = 6.854 ≈ **6.85 °C**

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## 📏 **Its ±: the mean, and the slope times the distance from 2020.5**

<FormulaSteps mode="morph" steps="
  \sigma_f^2 = \frac{\sigma^2}{N} + (x - \bar{x})^2 \sigma_a^2
  \sigma_f^2 = \frac{0.70^2}{10} + 5.5^2 \times 0.0059
  \sigma_f^2 = 0.049 + 0.18
  \sigma_f^2 = 0.23 , \quad \sigma_f = 0.48 °C
" />

</div>

<div class="card card-success card-glass pad-compact mt-md">

One year scatters by 0.70 around the line: √(0.23 + 0.49) = 0.85. **2026: 6.0 to 7.7 °C.**

</div>

<!--
**Do:** three clicks on the middle line: the numbers, the two terms, σ_f.
**Say:** the farther from the middle of the data, the more the uncertain slope matters: the band around a fitted line widens at both ends. A single year adds its own scatter on top.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# A **Curve**: the Yearly Cycle

Three parameters, one of them inside a cosine.

<!--
**Say:** the same steps on a model that is not a line: the cycle of the seasons, fitted to the daily means.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Daily Means of Ten **Years**

<div class="card card-info card-glass pad-compact mt-sm">

📅 3648 days with 24 measured hours (five days of July 2019 are missing). Ten waves: no line can follow this.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_daily.svg">

<!--
**Ask:** read the waves: about where is the middle, how high is the summer above it, when is the coldest day?
**Say:** these three readings are the three parameters of the model.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# A Cosine with Three **Parameters**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-primary card-glass pad-compact">

$$T(d) = c - A\cos\frac{2\pi(d - d_0)}{365.25}$$

</div>

<div class="card card-secondary card-glass pad-compact">

**c**: the level. **A**: the amplitude, half of summer minus winter. **d₀**: the coldest day.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_cycle_parts.svg">

</div>

<!--
**Say:** the ten years folded onto one, each day at its place in the year. At d = d₀ the cosine is 1 and T = c − A, the coldest; half a year later it is −1 and T = c + A.
**If asked:** 365.25 days per turn, so the leap days keep the cycle in step.
(~2 min)
-->

---
hideInToc: true
---

# Two Days Pushed **Through**

<div class="card card-primary card-glass pad-compact mt-md">

## 👁️ **Read off the plot:** c = 7, A = 11, d₀ = 15

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## ❄️ **16 January 2016, d = 15**

2π (15 − 15) / 365.25 = 0, cos 0 = 1

T = 7 − 11 × 1 = **−4 °C**

</div>

<div class="card card-accent card-glass pad-compact" v-click>

## ☀️ **17 July 2016, d = 198**

2π (198 − 15) / 365.25 = 3.148, cos = −1.000

T = 7 + 11 = **18 °C**

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

With these values the misses of 3648 days: **2.952 °C** root mean square, √(the mean of the squared misses).

</div>

<!--
**Say:** starting values read off a plot are good enough when they put the curve near the data; the descent does the rest.
**If asked:** root mean square: the square root of the mean squared miss, a typical miss in °C.
(~2 min)
-->

---
hideInToc: true
---

# The Descent from the Starting **Values**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

| Step | c | A | d₀ | rms miss |
| --- | --- | --- | --- | --- |
| 0 | 7.00 | 11.00 | 15.0 | 2.952 |
| 1 | 7.18 | 11.09 | 15.0 | 2.944 |
| 10 | 7.18 | 11.18 | 15.2 | 2.943 |
| 100 | 7.18 | 11.18 | 15.8 | 2.941 |
| 300 | 7.18 | 11.18 | 15.9 | 2.941 |

</div>

<div class="stack-tight" style="margin-top:0;">

<div class="card card-secondary card-glass pad-compact">

The update rule, three derivatives at once, η = 0.5.

</div>

<div class="card card-info card-glass pad-compact">

c settles in 1 step, A in 10, d₀ in 300: the misses change little along d₀.

</div>

</div>

</div>

<!--
**Say:** the descent minimised the mean squared miss of the 3648 days, so η can be 0.5. A shift of the coldest day by one day changes the misses very little: the slow direction.
**If asked:** a fitting program also uses the curvature, and takes larger steps where the valley is flat: the Newton and Levenberg–Marquardt methods.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Fitted **Cycle**

<div class="card card-success card-glass pad-compact mt-sm">

🌊 c = **7.18 °C**, A = **11.18 °C**, d₀ = **15.9**: the coldest day 16 January (−4.00 °C), the warmest 17 July (18.36 °C).

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_cycle_fit.svg">

<!--
**Say:** one curve with three numbers describes 3648 days to within about 3 °C. Summer and winter differ by 2A = 22.4 °C.
**Ask:** where does the curve miss most? In cold spells, January 2017, 2019 and 2025, up to 9.5 °C below it, and the warm Junes of 2018 and 2019, up to 10.4 °C above.
(~1.5 min)
-->

---
hideInToc: true
---

# What χ² Should **Be**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## ➕ **One per point**

A right model: each pull² averages 1.

</div>

<div class="card card-secondary card-glass pad-compact">

## ➖ **Minus one per parameter**

Each fitted parameter takes about 1 off χ².

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

$$\langle\chi^2\rangle = N - k = \text{ndf}, \qquad \text{the degrees of freedom}$$

⟨χ²⟩: the average χ² over many repeats; N points, k parameters.

</div>

<div class="card card-success card-glass pad-compact mt-md">

The line: N = 10, k = 2, ndf = 8. χ² = 8.56: **1.07 per degree of freedom**.

</div>

<!--
**Say:** a line through two points always has χ² = 0: two parameters, no freedom left. So the expected χ² counts only the points the parameters did not use up.
**If asked:** χ² for a right model scatters around ndf by √(2 ndf), 4 for ndf = 8.
(~2 min)
-->

---
hideInToc: true
---

# When χ² Is Not a **Test**

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 🔁 **σ = 0.70 came from these ten points**

The flat line: χ² = 9.08 for ndf = 9, by construction.

</div>

<div class="card card-success card-glass pad-compact">

## 🔬 **A test needs σ from elsewhere**

The instrument's stated error, or repeated measurements.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

χ² far above ndf: a missed pattern or σ too small. Far below: σ too large.

</div>

<!--
**Say:** σ was the scatter of the yearly means around their mean. Then χ² of the flat line is (N − 1) s²/σ², 9 up to the rounding of σ: it cannot fail. Honest, but no test.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Residuals of the **Cycle**

<div class="card card-info card-glass pad-compact mt-sm">

🌀 Standard deviation (sd) of the residuals **2.94 °C**. Runs of warm and cold weeks: a day's residual predicts the next day's, **r = 0.875**.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_cycle_resid.svg">

<!--
**Say:** left: 2024, day by day; the weather stays warm or cold for a week or two. Right: every day's residual against the next day's: a tight cloud along the diagonal. r is the correlation of Lecture 8.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Neighbouring Days Are **Alike**

<div class="fig-fill grid-side mt-sm">

<div class="stack-tight" style="margin-top:0;">

<div class="card card-warning card-glass pad-compact">

📉 Days taken as independent: A = 11.18 **± 0.07** °C

</div>

<div class="card card-success card-glass pad-compact">

📅 One fit per year: 10.41 to 12.60, mean 11.20, scatter 0.79: **± 0.25** °C

</div>

<div class="card card-info card-glass pad-compact">

0.79 / √10 = 0.25: 3.6 times the ± of the fit. Same for the mean: 7.16 ± 0.03 by the hours, ± 0.22 by the years.

</div>

</div>

<img class="fig" src="/figures/viz_fitting_amplitudes.svg">

</div>

<!--
**Say:** 3648 days are not 3648 independent measurements: a warm week counts seven times. Ten separate years are close to independent, and their scatter gives the honest ±.
(~2 min)
-->

---
hideInToc: true
---

# The Same Trend from 3648 **Days**

<div class="card card-primary card-glass pad-compact mt-md">

## 🌊 **The cycle plus a trend, in °C per decade**

$$T(d) = c - A\cos\frac{2\pi(d - d_0)}{365.25} + \text{trend} \times \frac{d}{3652.5}$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 📉 **Days taken as independent**

trend = **−0.57 ± 0.17 °C per decade**: 3.4 σ from zero?

</div>

<div class="card card-success card-glass pad-compact">

## 📅 **The ten yearly means**

−0.56 **± 0.77**: the same slope, a ± more than four times larger.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

Many alike points give a small ± that is wrong: a common false discovery.

</div>

<!--
**Say:** the daily means hold the same information about the trend as the yearly means, and the fit agrees on the slope. Only the ± differs: the daily fit counts each warm or cold spell many times over.
(~2 min)
-->

---
hideInToc: true
---

# A Shift the Fit Cannot **See**

<div class="card card-warning card-glass pad-compact mt-md">

## 🔧 **Suppose a new sensor from 2021 reads 0.5 °C high**

The five later years rise by 0.5 °C; the fit runs as before.

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📉 **As measured**

−0.56 ± 0.77 °C per decade, χ² = 8.56

</div>

<div class="card card-secondary card-glass pad-compact">

## 📈 **With the shift**

**+0.20** ± 0.77 °C per decade, χ² = 9.50: still a good fit

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The ± is **statistical**: the scatter of the points. An error shared by many points is **systematic**: found in the station's records, not in χ².

</div>

<!--
**Say:** a step of 0.5 °C, smaller than one year's scatter, turns the sign of the trend, and neither χ² nor the residuals raise an alarm. This is why stations keep a log of every sensor change, and why physicists list their systematic uncertainties next to the statistical one.
**If asked:** the weights of 2021 to 2025 in the slope add to 0.152; 0.5 × 0.152 = 0.076 °C a year, 0.76 per decade.
(~2 min)
-->

---
hideInToc: true
---

# The Same Line by Every **Method**

<div class="card card-primary card-glass pad-compact table-compact mt-md">

| Method | a (°C a year) | b (°C) |
| --- | --- | --- |
| The five sums, by hand | −0.056 | 7.41 |
| The five sums, a loop in Python | −0.056 | 7.41 |
| Gradient descent from (0, 7), 500 steps | −0.0555 | 7.410 |

</div>

<div class="card card-success card-glass pad-compact mt-md">

🔧 A spreadsheet's trend line or a fitting library gives the same two numbers: least squares has one answer. A different answer means a different model, σ or data.

</div>

<!--
**Say:** the method is a tool and can be swapped; the model, the data and σ decide the result. That is what tool-agnostic means for a fit.
**If asked:** a spreadsheet's SLOPE and INTERCEPT use the formula of the five sums.
(~1.5 min)
-->

---
hideInToc: true
---

# σₐ, **Derived**

<div class="card card-primary card-glass pad-compact mt-md">

## ➕ **â is a weighted sum of the yᵢ**

$$\hat a = \sum_i c_i\,y_i, \qquad c_i = \frac{N x_i - \sum x_j}{\Delta}: \quad -0.0545,\ -0.0424,\ \dots,\ 0.0545$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## ➡️ **Independent yᵢ, each with σ: the variances add**

$$\sigma_a^2 = \sigma^2 \sum_i c_i^2 = \sigma^2\,\frac{N}{\Delta} = 0.49 \times 0.01212 = 0.00594, \qquad \sigma_a = 0.077$$

</div>

<div class="card card-info card-glass pad-compact mt-md">

Σcᵢ² = (N²Σx² − 2N(Σx)² + N(Σx)²) / Δ² = N / Δ. The weights are largest for the first and the last year.

</div>

---
hideInToc: true
class: fill
---

# Slope and Intercept Are **Correlated**

<div class="card card-info card-glass pad-compact mt-sm">

🔗 cov(a, b) = −σ² Σx / Δ = −0.0267, their correlation ρ = −0.84: a steeper line through (4.5, 7.16) starts higher. Count x from mid-2020 and ρ = 0, b = **7.16 ± 0.22**: the mean of the ten years, ± 0.70 / √10.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_ellipse.svg">

---
hideInToc: true
---

# The Normal Equations as **Matrices**

<div class="card card-primary card-glass pad-compact mt-md">

## 🧱 **The ten years**

$$\begin{pmatrix} 285 & 45 \\ 45 & 10 \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 317.62 \\ 71.60 \end{pmatrix} \quad\Longrightarrow\quad a = -0.0555, \; b = 7.410$$

</div>

<div class="card card-secondary card-glass pad-compact mt-md">

## 📐 **Any model linear in its parameters**

$$A^{\mathsf T}\!A\,\hat\theta = A^{\mathsf T}\mathbf y, \qquad V = \sigma^2 \big(A^{\mathsf T}\!A\big)^{-1}$$

A: one row per point, one column per parameter: here $(x_i, 1)$.

</div>

<div class="card card-info card-glass pad-compact mt-md">

V for the ten years: σₐ² = 0.0059, σ_b² = 0.169, cov = −0.0267, the numbers of the last slides.

</div>

---
hideInToc: true
---

# The Cycle as a Linear **Model**

<div class="card card-primary card-glass pad-compact mt-md">

## 🔀 **cos(u − v) = cos u cos v + sin u sin v**

$$c - A\cos\big(\omega(d - d_0)\big) = c + \alpha\cos\omega d + \beta\sin\omega d, \qquad \omega = \frac{2\pi}{365.25}$$

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🧮 **Linear in c, α, β**

Three columns: 1, cos ωd, sin ωd. Normal equations, no descent: c = 7.177, α = −10.763, β = −3.023.

</div>

<div class="card card-success card-glass pad-compact">

## ↩️ **Back to A and d₀**

A = √(α² + β²) = 11.18. d₀ from the angle of (−α, −β): 15.9.

</div>

</div>

---
hideInToc: true
---

# Newton's Step and **Levenberg–Marquardt**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 🏞️ **Why the descent is slow**

The curvature of S across the valley is 103 times that along it. One η, small enough across, creeps along.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🎯 **Newton: use the curvature too**

$$\delta = -H^{-1}\,\nabla S$$

From (0, 7), one step lands on (−0.0555, 7.410).

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

H: the second derivatives, $2\begin{pmatrix} 285 & 45 \\ 45 & 10 \end{pmatrix}$. **Levenberg–Marquardt** takes short downhill steps far away and Newton steps near the bottom: what fitting programs use.

</div>

---
hideInToc: true
class: fill
---

# The χ² Distribution and the **p-value**

<div class="card card-info card-glass pad-compact mt-sm">

🎲 If model and σ are right, χ² follows this curve. p: the chance of a χ² this large or larger. The line: 8.56 for 8, p = 0.38. The D⁰ peak of LHCb: 53.4 for 40, p = 0.08.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_chi2_dist.svg">

---
hideInToc: true
class: fill
---

# The Pendulum's **g**

<div class="card card-info card-glass pad-compact mt-sm">

🕰️ Nine lengths and the time of 10 swings, 0.1 s assumed on each. $T^2 = (4\pi^2/g)\,\ell$: slope 4.010 ± 0.037 s²/m, so **g = 9.84 ± 0.09 m/s²**; χ² = 2.65 for 7.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_pendulum_fit.svg">

---
hideInToc: true
class: fill
---

# The D⁰ Mass Peak of **LHCb**

<div class="card card-info card-glass pad-compact mt-sm">

⚛️ 91&nbsp;583 K⁻π⁺ masses: a peak, the D⁰ meson, on a flat part of random pairs. The fit takes 1820 to 1910 MeV/c², 45 bins; each bin's bar ± √n, the scatter of a count n.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_d0_data.svg">

---
hideInToc: true
class: fill
---

# The D⁰ Peak, **Fitted**

<div class="card card-info card-glass pad-compact mt-sm">

⚛️ A Gaussian on a straight line, five parameters, fitted by Levenberg–Marquardt: **μ = 1864.47 ± 0.10 MeV/c²**, χ² = 53.4 for 40.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_d0_fit.svg">

---
hideInToc: true
class: fill
---

# Too Few Terms on the D⁰ **Peak**

<div class="card card-info card-glass pad-compact mt-sm">

📉 A line leaves the peak in its pulls; a flat background leaves a tilt; a sloped one leaves scatter. The slope lowers χ² by 46.0: needed.

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_fitting_d0_models.svg">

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
