---
layout: cover
title: "Uncertainty of a Measurement"
aims: [reproducibility, tool-agnosticism]
---

<!--
**Ask:** who has written a ± after a number in a lab report, and where did it come from? (Answers vary: a ruler's last mark, a calculator's s; today shows where a ± comes from.)
**Before the lecture:** dice or a dice roller on every phone and chalk (slide 10); a pocket calculator (slide 12); the `morley.csv` prompt run on the room's chat tool (slides 34, 40); pdgLive still lists the 2015 Higgs mass (slide 51).
**If late, skip in this order:** the σ slider on slide 19; the second shuffle on slide 38; "± 2" on slide 36; the σ slider on slide 22; slide 50.
**Say:** two data sets today: Michelson's speeds of light, 1879, and Rutherford and Geiger's counts of α particles, 1910.
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# It is better to be vaguely right than exactly **wrong**.

Carveth Read, *Logic: Deductive and Inductive* (1898), chapter XXII

<!--
**Say:** the ± tells how far off a number may be; many digits without a ± do not.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Michelson's 100 Measurements of the Speed of **Light**

<DataCard id="morley-1879" deck="p9" />

<!--
**Say:** a mean says where values lie and a standard deviation how far one value typically lies from it; today the mean itself gets a ±.
**Say:** a rotating mirror sent a flash to a fixed mirror 605 m away and back, 1211 m in all; the turn of the mirror in that time gives the speed. 100 values in four weeks, kept in order; each value, called a run, is a set of ten readings.
**If asked:** the speeds are in air, not corrected to vacuum. `Expt` numbers five blocks of 20 runs in a row; the blocks were drawn later (by Stigler in 1977, according to R's HistData package); R's help page calls them five experiments, but Michelson's table has no such division.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Mean of 100 Measurements Lies More Than 100 km/s Above the Speed of Light in **Air**

<img class="fig fig-fill mt-sm" src="/figures/viz_p09_opening.svg">

<div class="note-text mt-sm">The mean is 299 852.4 ± 7.9 km/s. Light in air, by three routes: 299 700.5 to 299 734.5 km/s.</div>

<!--
**Ask:** what does the ± 7.9 say, and what can it not say? Leave it open.
**Say:** the band is ten times narrower than the cloud of dots, and all three lines lie far outside it. The file holds speeds in air, so the reference is light in air. Three routes lead to it, and by each the mean lies at least 118 km/s too high.
**If asked:** 734.5 is given with the same data in R's MASS and HistData packages (after Stigler, 1977), without its derivation. 712 is the speed in vacuum ÷ 1.00027, for air at 24.7 °C; Michelson's own 80 km/s between air and vacuum gives 712.5. 700.5 is that 712.5 less the 12 km/s he added at the end for the warmth of his screw, scale and tape: the file's values lack it (the table is in For the Curious).
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Mean and s of Four **Measurements**

<div class="fig-fill grid-side mt-sm">

<img class="fig" src="/figures/viz_p09_four_runs.svg">

<div class="note-text">

$\bar{x}$ is the mean. s is how far one value typically lies from it.

</div>

</div>

<div class="mt-sm">

<FormulaSteps mode="morph" steps="
  \bar{x} = \frac{850 + 740 + 900 + 1070}{4}
  \bar{x} = \frac{850 + 740 + 900 + 1070}{4} = \frac{3560}{4} = 890.0
  s^2 = \frac{(−40)^2 + (−150)^2 + 10^2 + 180^2}{4 − 1}
  s^2 = \frac{(−40)^2 + (−150)^2 + 10^2 + 180^2}{4 − 1} = \frac{56\,600}{3} = 18\,866.7 \; \text{(km/s)}^2
  s = \sqrt{18\,866.7} = 137.4 \; \text{km/s}
" />

</div>

<!--
**Say:** the first four runs, in km/s minus 299 000. $\bar{x}$ is read "x bar". Below the line of s² stands N − 1, one less than the number of values, here 3. The deviations from 890.0 are −40, −150, +10, +180; the squares keep the signs from cancelling, and the root brings back km/s.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Spread of 100 Measurements and the Uncertainty of Their **Mean**

<img class="fig fig-fill mt-sm" src="/figures/viz_p09_michelson_hist.svg">

<div class="note-text mt-sm">One run scatters by s = 79.0 km/s. The mean, 852.4, has ± 7.9 km/s.</div>

<!--
**Say:** a histogram counts the values in bins. 79.0 describes one run; 7.9 describes the mean of a hundred. The long bar is s, the short one the ± of the mean.
**Ask:** which of the two would shrink with 400 runs? (The 7.9, to about 4; s stays near 79.)
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Counts**

A counted number scatters by about its square root.

<!--
**Say:** the ± of Michelson's mean is built up in steps. The first is the ± of a simpler measurement, a count.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Rutherford and Geiger's α-Particle **Counts**

<DataCard id="rutherford-geiger-1910" deck="p9" />

<!--
**Say:** polonium on a small disk in an emptied tube, closed by a zinc-sulphide screen. An α particle is the nucleus of a helium atom, thrown out when a polonium atom decays. Each makes one flash on the screen, seen through a microscope on about 1 mm² of it; at each flash a hand key marked a moving paper tape. Five days, read off later in intervals of 7.5 s: 2608 intervals, 326 min.
**If asked:** the paper does not say which of the two counted. Bateman's note at its end gives the expected number of intervals for each count.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The 2608 Intervals by Their Number of **Particles**

<img class="fig fig-fill mt-sm" src="/figures/viz_p09_rutherford_bars.svg">

<div class="note-text mt-sm">The 2608 intervals hold 10 097 particles, 3.87 per interval.</div>

<!--
**Do:** read three bars aloud: 57 intervals with no flash, 532 with four, one with fourteen.
**Ask:** the same source, the same 7.5 s each time; why is the count not 4 every time?
**Say:** each atom decays on its own, at no fixed moment. The line marks the mean, 3.87.
(~2.5 min)
-->

---
hideInToc: true
class: room
---

# Doubles in Ten Rolls of Two **Dice**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Roll**

Two dice, ten times.

</div>

<div class="card card-primary pad-compact">

## **2. Count**

The doubles.

</div>

<div class="card card-primary pad-compact">

## **3. Hands up**

0, 1, 2, 3, 4 or more.

</div>

</div>

<div class="note-text mt-md">Each student expects 1.67 doubles.</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| Doubles | 0 | 1 | 2 | 3 | 4 or more |
|--|--|--|--|--|--|
| Expected of 30 students | 4.8 | 9.7 | 8.7 | 4.7 | 2.1 |

</div>

<!--
**Props:** a dice roller on every phone, or two dice per student laid on the desks before the lecture (then 8 min); chalk.
**Do:** everyone rolls two dice ten times and counts the doubles, two equal faces: 10 ÷ 6 = 1.67 expected each.
**Do:** hands up for 0, 1, 2, 3, 4 or more; write the five tallies on the board.
**Do:** click: the expected tallies of 30 students, 4.8, 9.7, 8.7, 4.7, 2.1.
**Say:** everyone did the same experiment; the counts differ by about one.
**If asked:** the shares are 16.2, 32.3, 29.1, 15.5 and 7.0%. One student's count scatters by 1.18 = √(10 × (1 ÷ 6) × (5 ÷ 6)), a little under √1.67 = 1.29: the 5 ÷ 6 is the reason. With a chance per roll much smaller than one in six the two agree.
**If asked:** no double in ten rolls: (5 ÷ 6)¹⁰ = 0.162, times 30 students 4.8. One double: 10 × (1 ÷ 6) × (5 ÷ 6)⁹ = 0.323, where the 10 counts which roll it is.
(~6 min)
-->

---
hideInToc: true
---

# The Spread of the 2608 Counts: **s**

<div class="note-text">Each count's distance from the mean, 3.8715, is squared and added over all 2608 intervals.</div>

<div class="mt-md">

<FormulaSteps steps="
  57 \times (0 − 3.8715)^2 + 203 \times (1 − 3.8715)^2 + \ldots
  = 854.3 + 1673.8 + \ldots \; \text{(15 bars)}
  = 9636.0
  s = \sqrt{\frac{9636.0}{2608 − 1}}
  = \sqrt{3.696}
  = 1.92 \; \text{particles}
" />

</div>

<!--
**Say:** the same steps as for the four speeds: a bar stands for many equal intervals, so its squared distance is taken that many times. One count is typically 1.9 away from 3.87.
(~2.5 min)
-->

---
hideInToc: true
---

# A Count Scatters by About Its **Root**

<div class="card card-primary pad-compact table-compact mt-md">

| Counts | Mean | Scatter | √mean |
|--|--|--|--|
| 2608 intervals | 3.87 | s = 1.92 | 1.97 |
| doubles, 30 students | 1.67 | on the board | 1.29 |

</div>

<div class="note-text mt-md">A scatter of about √mean is called Poisson scatter.</div>

<!--
**Props:** the five tallies from the board; a pocket calculator.
**Say:** nothing was assumed about polonium or dice, only that the events come independently, at a steady rate, and each try has a small chance. For the dice the chance is 1 in 6, so 1.18 lies a little under 1.29 (For the Curious: The Scatter of the Doubles in Ten Rolls).
**If asked:** 1.92 against 1.97? In simulated sets s² ÷ mean is 1 give or take 0.03; the table has 3.696 ÷ 3.872 = 0.95, 1.6 of these below.
**Do:** s of the board's tallies, by the steps of the 2608 counts (tally × (doubles − 1.67)², added, ÷ (students − 1), root), written beside 1.18. With "4 or more" taken as 4 a room of 30 gives 1.15 give or take 0.15.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Counts Simulated for a Chosen **Mean**

<div class="note-text">Each interval is split into 100 000 moments; each holds a particle with chance mean ÷ 100 000.</div>

<PoissonCounts src="p9_rutherford" :mean="3.8715" :intervals="2608" :moments="100000" :seed="2027" instruction="Choose a mean, then simulate 2608 intervals." class="fig-fill mt-sm" />

<!--
**Do:** "simulate 2608 intervals": the bar at 4 reads 537 (the paper: 532).
**Do:** again: 512 at 4; s 1.93 beside √3.87 = 1.97.
**Do:** "average of 100 000 simulations": the stepped line, 508.4 at 4.
**Do:** mean 100: s 10.05 beside √100 = 10.
**Say:** "expected" is the average of 100 000 simulated sets. The simulation is the dice experiment with many more rolls and a much smaller chance per roll; the counts scatter by the root of their mean each time.
**If asked:** the first set's s is 1.92; between sets the bar at 4 scatters by 20.3. Mean 16 gives s 4.01, mean 1 gives 1.00.
(~4 min)
-->

---
hideInToc: true
---

# One Count and Its ±: n ± **√n**

<div class="card card-primary pad-compact mt-sm">

n: a count. <span v-click="1">Written n ± √n: the ± is its uncertainty.</span>

</div>

<div class="grid-2 gap-md mt-md">

<FormulaSteps at="2" steps="
  n \pm \sqrt{n}
  = 10\,097 \pm \sqrt{10\,097}
  = 10\,097 \pm 100 \; \text{particles}
" />

<div class="card card-primary pad-compact table-compact">

| Count | n ± √n |
|--|--|
| all particles | 10 097 ± 100 |
| intervals with four | 532 ± 23 |
| intervals with none | 57 ± 7.5 |

</div>

</div>

<!--
**Say:** n counts particles in an interval, or intervals in a bin. The bar at 4: the two simulated sets gave 537 and 512, the average 508.4: 532 ± 23 covers them. The number of intervals in a bin is a count too, so the same rule gives its ±. One count is the only estimate of its own mean, so its root stands in for its scatter.
**If asked:** N is how many rows; n is a count of events; the two letters are kept apart. With the 2608 fixed, a bar scatters by √(n × (1 − its share)): 20 at 4, a little under √508 = 22.5.
**If asked:** ± √n is rough for a small count. Added up from Poisson's expression, n ± √n holds the true mean in 68% of cases for a mean of 100, in 64% for 3.87, in 55% for 1.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# What an Error Bar **Shows**

<img class="fig fig-fill mt-sm" src="/figures/viz_p09_rutherford_errorbars.svg">

<div class="note-text mt-sm">Each bar is ± √n. The lower panel gives the pull, (count − expected) ÷ bar.</div>

<!--
**Say:** a bar says how far the count could have come out otherwise. The stepped line is the average of 100 000 simulated sets. Eight of twelve bars reach it, two in three. The count at 8 particles is the far one: (45 − 68.0) ÷ 6.7 = −3.4.
**If asked:** the counts at 12, 13 and 14 particles (0, 1, 1) have no number below: √0 = 0 is a bar of no length, and only 1.3, 0.4 and 0.1 intervals are expected there; together 2 counted against 1.8 expected. In roots of the expected 68.0 the count at 8 is 2.8 away.
**If asked:** what does a count of 0 say? A mean m gives 0 with chance e^(−m), which is 0.05 at m = 3.0; a larger mean would give 0 in fewer than 5% of cases.
(~2.5 min)
-->

---
hideInToc: true
---

# A Share and Its **±**

<div class="card card-primary pad-compact mt-md">

57 of the 2608 intervals had no particle.

</div>

<div class="grid-2 gap-md mt-md">

<FormulaSteps at="1" steps="
  \text{share} = \frac{n}{N}
  = \frac{57}{2608}
  = 0.0219
" />

<div v-click="3">

<FormulaSteps at="4" steps="
  \pm = \frac{\sqrt{n}}{N}
  = \frac{7.5}{2608}
  = 0.0029
" />

</div>

</div>

<div v-click="6" class="mt-md">

<FormulaSteps steps="
  \text{share} = 2.19 \pm 0.29\%
" />

</div>

<!--
**Say:** N is fixed by the experiment, so only n carries a ±; dividing by N divides the ± too.
**If asked:** the full rule is √n ÷ N × √(1 − share); here √(1 − share) is 0.99, so the ± stays 0.29%. For a share near one half the factor matters (For the Curious).
(~2.5 min)
-->

---
hideInToc: true
---

# A Share from 36 of 1200 **Parts**

<QuickCheck>
<template #task>

36 of 1200 parts fail a test: the share, with its ±.

</template>
<template #answer>

36 ± 6 parts; 36 ÷ 1200 = 3.00 ± 0.50%.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# From a Count to a **Rate**

<div class="card card-primary pad-compact mt-md">

10 097 ± 100 particles in 2608 × 7.5 s = 19 560 s.

</div>

<div class="mt-md">

<FormulaSteps steps="
  \text{rate} = \frac{10\,097}{19\,560}
  = 0.5162 \; \text{per s}
  \pm = \frac{100}{19\,560}
  = 0.0051 \; \text{per s}
  \text{rate} = 0.5162 \pm 0.0051 \; \text{per s}
" />

</div>

<div class="note-text mt-md">Both have a relative uncertainty of 1.0%.</div>

<!--
**Say:** the relative uncertainty is ± ÷ value: 100 ÷ 10 097 = 0.0051 ÷ 0.5162 = 1.0%. A fixed factor scales value and ± alike. The time is taken as exact; only the count scatters. The share was divided by N in the same way.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The ± of the Mean Interval by a Nudge of the **Rate**

<div class="note-text">A nudge is a small push of the input by its ±, σ. Propagation carries it through 1 ÷ rate.</div>

<PropagateBand src="p9_rutherford" field="rate" fn="1 / x" :x-min="0.1" :x-max="1.0" x-label="rate (per s)" y-label="mean interval (s)" guess mark-label="1910" instruction="Nudge the rate by its ±; read the change of the interval." class="fig-fill mt-sm" />

<!--
**Skip if late:** the last press (the σ slider).
**Ask:** the rate is known to 1.0%; the mean time between two particles, 1 ÷ rate = 1.937 s: to what ±? A guess in seconds. (± 0.019 s, also 1.0%.)
**Do:** "nudge +σ": the interval moves by −0.0189 s.
**Do:** "nudge −σ": +0.0194 s; the result row reads 1.937 ± 0.019 s.
**Do:** 0.05 under the σ slider: −0.171 and +0.208 s, no longer even.
**Say:** σ is read "sigma". The band of the output is the band of the input, carried through the curve; it works for any expression that can be evaluated twice.
**If asked:** the nudged rates: 0.5213 → 1.9183 s, 0.5111 → 1.9566 s. With 0.0051 under the σ slider and 0.2 under the rate slider: −0.124 and +0.131 s; the curve is steeper there.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# The **Gaussian**

One curve, set by a centre and a width.

<!--
**Say:** back to Michelson's 100 speeds. s is how far a value typically lies from the mean; the curve gives the share of values that lie closer or farther.
(~0.5 min)
-->

---
class: fill
hideInToc: true
---

# The Distance of the Run at 1070 from the **Mean**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p09_gauss_1.svg">

<div>

<div class="card card-primary pad-compact">

z: how many widths (s) a value lies from $\bar{x}$, the centre.

</div>

<div class="mt-sm">

<FormulaSteps steps="
  z = \frac{x − \bar{x}}{s}
  = \frac{1070 − 852.4}{79.0}
  = \frac{217.6}{79.0}
  = +2.75
" />

</div>

</div>

</div>

<!--
**Say:** z has no unit: km/s over km/s. A negative z lies below the centre; z keeps its sign: 740 → −1.42, 850 → −0.03, 620 → −2.94.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Height of the Curve One, Two, Three Widths **Out**

<div class="note-text">

The curve takes its centre μ and width σ from the runs. Its height ÷ top is $e^{-z^2/2}$.

</div>

<GaussianAreas src="p9_michelson" mode="height" :mu="852.4" :sigma="79.0" :mark="1070" x-label="speed − 299 000 (km/s)" y-label="runs in a bin of 50 km/s" instruction="Move the value; then show the curve and its widths." class="fig-fill mt-sm" />

<!--
**Skip if late:** the last two presses (the σ slider).
**Do:** the opening state: the value at 1070, z = +2.75.
**Do:** 620 under the value slider: z = −2.94.
**Do:** 852.4: z = 0; its bin holds 28 ± 5.3.
**Ask:** the curve's top is the centre's bin; one width out, how high is it, as a share of the top? (0.607.)
**Do:** "curve": the top, 25.2 per bin, against the file's 28.
**Do:** "widths": 0.607 of the top one width out, 0.135 two out, 0.011 three out.
**Do:** 50 under the σ slider: the top rises to 39.9 per bin.
**Do:** 150: the top falls to 13.3.
**Say:** μ = $\bar{x}$ = 852.4 and σ = s = 79.0 km/s; read μ "mu" and σ "sigma": Greek for the curve, Latin for the data. The square makes left and right alike; the minus makes it fall, faster and faster. e = 2.718… is a fixed number, as π is.
**If asked:** the curve per bin at 1, 2, 3 widths: 15.3, 3.4, 0.28; the file's bins there: 12 and 10; 1 and 3; 1 and 1. Why e and not 10: with e the areas come out simplest; any base gives the same shape with another width.
(~4.5 min)
-->

---
hideInToc: true
class: fill
---

# The Gaussian Curve and the Height of Its **Top**

<div class="fig-fill grid-side mt-sm">

<img class="fig" src="/figures/viz_p09_gauss_4.svg">

<div>

$$
\text{height} = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{z^2}{2}}
$$

</div>

</div>

<div class="mt-sm">

<FormulaSteps mode="morph" steps="
  \text{top} = \frac{1}{79.0 \times 2.507} = 0.005049 \; \text{per km/s}
  0.005049 \times 100 \; \text{values} \times 50 \; \text{km/s} = 25.2 \; \text{per bin}
  \text{one width out:} \; 25.2 \times 0.607 = 15.3 \; \text{per bin}
" />

</div>

<!--
**Say:** the factor in front makes the whole area 1, so an area under the curve is a share of the values. A bin's number is a count, so it scatters about the curve by its root.
**If asked:** one width out the file has 12 and 10, against 15.3 ± √15.3 = 15.3 ± 3.9: 0.8 and 1.4 roots away. The other bins: 28 against 25.2 at the centre, 1 and 3 against 3.4 two widths out, 1 and 1 against 0.28 three out.
**If asked:** √(2π) = 2.507.
**If asked:** why π: the area under e^(−x²/2), squared, is the volume under e^(−r²/2) over a plane. Added in rings of length 2πr it is 2π × 1, so the area is √(2π).
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Area Between −z and **+z**

<GaussianAreas src="p9_michelson" mode="central" :mu="852.4" :sigma="79.0" :z="1" x-label="speed − 299 000 (km/s)" histogram instruction="Set z and read the shaded share." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: z = 1, 68.3%; 67 of the 100 inside.
**Do:** 2 under the z slider: 95.4%, 97 inside.
**Do:** 3: 99.7%, all 100 inside.
**Do:** 1, then 150 under the σ slider: the curve widens, the share stays 68.3%.
**Say:** the areas depend only on z, so they are the same for every Gaussian.
**If asked:** z = 1 spans 773.4 to 931.4 km/s; with σ = 150, 97 of the 100 lie inside. z = 1.96 holds 95.0% (drag the z slider); the count of values inside follows the file, not the curve.
**If asked:** 68.3% has no closed formula; it is strips added up. Four strips 0.5 wide from −1 to +1: 2 × 0.5 × (0.969 + 0.755) ÷ 2.507 = 0.688; twenty strips give 0.683.
(~3 min)
-->

---
hideInToc: true
---

# The Areas Counted on the 100 **Measurements**

<div class="card card-primary pad-compact table-compact mt-md">

| Range | Gaussian | File |
|--|--|--|
| $\bar{x} \pm s$ | 68.3% | 67 of 100 |
| $\bar{x} \pm 2s$ | 95.4% | 97 of 100 |
| $\bar{x} \pm 3s$ | 99.7% | 100 of 100 |

</div>

<!--
**Say:** the values of the file are counted from 773.4 to 931.4, 694.4 to 1010.4 and 615.4 to 1089.4 km/s. The error bars of the counts did the same: 8 of 12 inside one root.
**If asked:** not every file is Gaussian; a count with a small mean is lopsided, as the 2608 counts are.
(~2 min)
-->

---
hideInToc: true
---

# Values Beyond Two **Widths**

<QuickCheck>
<template #task>

100 values from a Gaussian: how many beyond 2σ?

</template>
<template #answer>

About 5 (100 − 95.4 = 4.6). The file has 3.

</template>
</QuickCheck>

<!--
**Say:** the file's three: 620, 650 and 1070 km/s.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# The ± of a **Mean**

How far the mean of N measurements typically lies from the mean of many more.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# The Four Sums of a Deviation of ±3 and a Deviation of **±4**

<div class="card card-primary pad-compact mt-sm">

Deviation here: one run minus the long-run mean, the average many more runs would approach.

</div>

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| First | Second | Sum | Square |
|--|--|--|--|
| +3 | +4 | +7 | 49 |
| <span v-click="1">+3</span> | <span v-click="1">−4</span> | <span v-click="1">−1</span> | <span v-click="1">1</span> |
| <span v-click="2">−3</span> | <span v-click="2">+4</span> | <span v-click="2">+1</span> | <span v-click="2">1</span> |
| <span v-click="3">−3</span> | <span v-click="3">−4</span> | <span v-click="3">−7</span> | <span v-click="3">49</span> |

</div>

<div v-click="4">

<FormulaSteps at="5" steps="
  \text{mean of the squares} = \frac{49 + 1 + 1 + 49}{4}
  = 25
  \sqrt{25} = 5
" />

</div>

</div>

<!--
**Say:** a mean is a sum divided by N, so the ± of a sum comes first. Take two deviations, each high or low by the toss of a coin. In two of the four cases they partly cancel. The typical size of the sum is 5, not 7.
**Ask:** when would it be 7? When both always go the same way.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Uncertainty of a Sum, Drawn as the Long Side of a **Triangle**

<AddInSquares src="p9_normal_draws" :sigma1="3" :sigma2="4" :presets="[[1, 1], [79, 79], [10, 1]]" :draws="2000" :seed="2027" instruction="Set two uncertainties; compare the long side with the sums." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: sides 3 and 4, long side 5.00; the 2000 simulated sums spread by 5.03.
**Do:** "10 and 1": long side 10.05.
**Say:** squares that add are the sides of a right-angled triangle; the drawing is a way to remember the rule, the simulated sums are its check. With 10 and 1 the smaller one adds half a percent.
**If asked:** the sums for 10 and 1 spread by 10.16; "1 and 1": 1.41, sums 1.42; "79 and 79": 111.7, sums 112.5.
(~2 min)
-->

---
hideInToc: true
---

# Independent Uncertainties Add in **Squares**

<div class="card card-primary pad-compact mt-sm">

σ is the uncertainty of the sum of two.

</div>

<div class="mt-sm">

<FormulaSteps steps="
  \sigma^2 = \sigma_1^2 + \sigma_2^2
  \sigma = \sqrt{\sigma_1^2 + \sigma_2^2}
  = \sqrt{3^2 + 4^2}
  = \sqrt{25}
  = 5
" />

</div>

<div class="note-text mt-md">Independent: one deviation says nothing about the other.</div>

<!--
**Say:** read "sigma one", "sigma two". σ is an uncertainty here, as for the rate; on the curve it was the width. Both measure scatter. The squares add, not the uncertainties themselves. The same holds for a difference: a deviation has no preferred sign.
**If asked:** the middle term, 2 × first × second, averages to zero (For the Curious).
**If asked:** for deviations that are not independent the term stays: σ² = σ₁² + σ₂² + 2 r σ₁ σ₂, with r their correlation; r = +1 gives σ₁ + σ₂. Michelson's neighbouring runs have r = 0.54.
(~2.5 min)
-->

---
hideInToc: true
---

# Two of Michelson's Measurements **Added**

<div class="mt-md">

<FormulaSteps steps="
  \sigma_{\text{sum}} = \sqrt{79.0^2 + 79.0^2}
  = \sqrt{12\,482}
  = 111.7 \; \text{km/s}
" />

</div>

<div v-click="3" class="card card-primary pad-compact table-compact mt-md">

| 50 sums of two runs | Scatter (km/s) |
|--|--|
| paired in a shuffled order | 111.7 |
| 1000 shuffled orders, smallest to largest | 85.5 to 131.6 |
| <span v-click="4">paired as measured: runs 1 and 2, 3 and 4, …</span> | <span v-click="4">137.0</span> |

</div>

<!--
**Say:** each run scatters by s = 79.0 km/s; two runs added scatter by 79.0 × √2, not by 158. The file as its own check: in a shuffled order the rule holds, within what one order varies: over 1000 orders 112 give or take 8. Runs measured one after the other give 137.0, more than any of the 1000, because both tend to lie on the same side of the mean. They are not independent.
**If asked:** the first order's 111.7 equals the rule's to the digit by luck; the next two give 113.6 and 119.5. The middle term of the neighbours is in For the Curious.
(~2.5 min)
-->

---
hideInToc: true
---

# The Sum of N **Measurements**

<div class="grid-main gap-md mt-md">

<FormulaSteps steps="
  \sigma_{\text{sum}}^2 = s^2 + s^2 + \ldots = N s^2
  \sigma_{\text{sum}} = s \sqrt{N}
" />

<div class="card card-primary pad-compact table-compact">

| N | s √N (km/s) |
|--|--|
| 2 | 111.7 |
| 4 | 158.0 |
| 100 | 790 |

</div>

</div>

<!--
**Say:** a hundred independent runs added scatter by ten times one run, not a hundred times.
(~2 min)
-->

---
hideInToc: true
---

# The Mean of N Measurements: s ÷ **√N**

<div class="card card-primary pad-compact mt-sm">

$\sigma_{\bar{x}}$ is the uncertainty of the mean, its standard error.

</div>

<div class="mt-md">

<FormulaSteps steps="
  \sigma_{\bar{x}} = \frac{\sigma_{\text{sum}}}{N} = \frac{790}{100} = 7.9 \; \text{km/s}
  \sigma_{\bar{x}} = \frac{s \sqrt{N}}{N} = \frac{s}{\sqrt{N}}
  \sigma_{\bar{x}} = \frac{79.0}{\sqrt{100}} = 7.9 \; \text{km/s}
" />

</div>

<!--
**Say:** the mean is the sum divided by N, and a fixed divisor divides the uncertainty too, as for the share and the rate. This is the 7.9 of the opening: the mean of 100 runs scatters a tenth as much as one run. It holds for independent runs.
(~2.5 min)
-->

---
hideInToc: true
---

# The Mean and Its ± from the File, Asked of a **Machine**

<MachineCheck
  asked="Here is morley.csv, Michelson's measurements of the speed of light. What is the speed of light from these 100 measurements, with its uncertainty?"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="22 December 2026"
  ran="yes, in all three"
  hand="852.4 ± 79.0 ÷ √100: 299 852.4 ± 7.9 km/s"
  machine="299 852 ± 8 km/s in two runs, ± 15 in the third; all three: ± 8 too small"
/>

<!--
**Do:** read the machine's numbers and its sentence about the ± aloud.
**Ask:** does its ± agree with the hand number? What did it compare the mean with? (Yes, 7.9; it compared with light in vacuum, not in air.)
**Say:** the file has a column `Expt` that splits the 100 runs into five blocks of 20 in a row; all three found that the five blocks disagree, so ± 8 is too small. The arithmetic agrees: 852.4, 79.0, 7.9. All three also took the five blocks of `Expt` as five experiments, and compared the mean with the speed of light in vacuum. The run that led with ± 15 was a smaller model than the other two.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# 1000 Means of N Measurements Drawn at **Random**

<div class="note-text">The bootstrap draws N measured values with replacement and takes their mean, 1000 times.</div>

<MeanSpread src="p9_michelson" field="speed" mode="random" :n="1" :chips="[1, 4, 16, 20, 100]" unit="km/s" x-label="speed − 299 000 (km/s)" :x-min="600" :x-max="1100" noun="measurements" instruction="Pick how many measurements go into each mean." class="fig-fill mt-sm" />

<!--
**Do:** N = 1: the 1000 means spread by 80.6 km/s, beside s ÷ √1 = 79.0.
**Do:** 4: 38.9 beside 39.5.
**Do:** 16: 19.1 beside 19.8.
**Do:** 100: 7.90 beside 7.90.
**Do:** "zoom in": a bell from 813 to 892.
**Say:** putting each value back is called drawing with replacement; doing it to the measured values to find a ± is called the bootstrap. The rule holds at every N, and the means come out Gaussian. The bootstrap needs no formula, so it also gives the ± of a median.
**If asked:** sums and means of many independent values come out nearly Gaussian whatever the shape of one value: the central limit theorem. The 100 speeds are near Gaussian already; a count with a large mean is a second case (For the Curious).
**If asked:** drawing at random also removes the order, so the bootstrap gives 7.9 as the formula does and misses what neighbouring runs share. The median, redrawn in the same way: 850 ± 8.
(~4 min)
-->

---
hideInToc: true
class: demo
---

# What ± One Standard Error **Means**

<div class="note-text">Each mean of 20 draws has ± 17.7 km/s. An interval holds 852.4 or misses it.</div>

<IntervalCoverage src="p9_michelson" draws="p9_michelson_draws" :n="20" :per-set="50" :levels="[1, 2]" unit="km/s" y-label="mean of 20 draws − 299 000 (km/s)" instruction="Draw 50 more; then widen to ± 2 standard errors." class="fig-fill mt-sm" />

<!--
**Skip if late:** the last press ("± 2").
**Do:** the opening state: 40 of the 50 intervals hold 852.4.
**Do:** "next 50": 35; so far 75 of 100.
**Do:** "all 2000": 1368, 68.4%.
**Do:** "± 2": 1923 of 2000, 96.2%.
**Say:** the 20 draws come from the 100 values, so their long-run mean is 852.4 exactly. ± one standard error: an interval that holds the long-run mean in about two repetitions of three; ± two, in 19 of 20. A bare ± is one standard error. It covers scatter only.
**If asked:** the 40 sets of 50 hold it 27 to 42 times. 96.2% against the Gaussian's 95.4%: the 2000 means scatter by 17.2 km/s, a little less than the 17.7 used for the ±.
**If asked:** the ± here uses the s of all 100 runs. With each set's own s, which also scatters, they are 68% and 95%: at 50 values the difference is small.
(~3 min)
-->

---
hideInToc: true
---

# The Distance from the Reference Value in Standard **Errors**

<div class="mt-md">

<FormulaSteps steps="
  z = \frac{\text{value} − \text{reference}}{\text{uncertainty}}
  = \frac{299\,852.4 − 299\,734.5}{7.9}
  = \frac{117.9}{7.9}
  = +14.9
" />

</div>

<div class="note-text mt-sm">299 734.5 km/s is the highest of the three values for light in air.</div>

<!--
**Say:** the same z as for one value against the centre: a distance counted in uncertainties, with its sign. The highest of the three values for light in air gives the smallest distance. Scatter alone goes beyond 3 standard errors in 0.3% of cases: it does not give 14.9. The two lower values for light in air give 17.8 and 19.2.
**If asked:** the reference is not c, the speed of light in vacuum, 299 792.458 km/s; c is exact, by the definition of the metre. The file's speeds are in air, so the reference is light in air; against c itself, 59.9 km/s and 7.6, the distance would mix air and vacuum.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The 100 Runs in Blocks of Twenty and by **Day**

<div class="note-text">Five blocks of 20 runs in the order measured; the runs span 18 days.</div>

<BlockMeans src="p9_michelson" field="speed" draws="p9_michelson_draws" :block="20" days="date_1879" :reference="734.5" unit="km/s" y-label="speed − 299 000 (km/s)" :y-min="590" :y-max="1160" instruction="Shuffle the runs and compare the scatter; then by day." class="fig-fill mt-sm" />

<!--
**Skip if late:** the second shuffle.
**Ask:** do the five lines look like five draws from one cloud? (No: they scatter twice as far as 20 independent runs allow.)
**Do:** the opening state: the block means scatter by 34.4 km/s against 17.7.
**Do:** "shuffle": 18.1.
**Do:** "shuffle" again: 13.2.
**Do:** "by day": 4 of the 18 days lie beyond ± 3.
**Say:** the values are the same in every order: the order measured carries the extra scatter; of 1000 shuffled orders one reaches 34.4. A Gaussian puts 3 days in 1000 beyond 3, not 4 in 18: runs of one day share something, such as the setting of the mirrors, the air or the observer's eye.
**If asked:** block means 909.0, 856.0, 845.0, 820.5, 831.5. The four days: 9 June +3.8, 12 June −3.1, 13 June +4.4, 21 June −3.1; a day's z = (its mean − 852.4) ÷ (62.5 ÷ √runs), where 62.5 km/s is the scatter within a day. The blocks are the file's column `Expt`: 20 runs in a row each, drawn by Stigler in 1977 according to R's HistData package, not Michelson's own experiments. Two block boundaries fall inside a day of measuring; a day has 1 to 10 runs.
(~3.5 min)
-->

---
hideInToc: true
---

# The Scatter of the Five Block **Means**

<div class="card card-primary pad-compact table-compact mt-md">

| | Scatter (km/s) | ÷ 17.7 |
|--|--|--|
| expected for 20 independent runs: s ÷ √20 | 17.7 | 1 |
| <span v-click="1">the five block means</span> | <span v-click="1">34.4</span> | <span v-click="1">1.95</span> |
| <span v-click="2">81 means of 20 neighbouring runs</span> | <span v-click="2">32.4</span> | <span v-click="2">1.83</span> |

</div>

<div class="mt-md">

<div v-click="3">

<FormulaSteps at="4" steps="
  \sigma_{\bar{x}} = \frac{34.4}{\sqrt{5}}
  = 15.4 \; \text{km/s}
  z = \frac{117.9}{15.4}
  = +7.7
" />

</div>

</div>

<!--
**Say:** twice the expected scatter, as the shuffle showed, with the file's blocks and with any 20 neighbours: runs close in time share something, so 20 of them are not 20 independent values. Taking the five block means as five values gives ± 15, not 7.9. The mean is still 7.7 of those from the reference.
**If asked:** 15.4 is also 7.9 × 1.95. The Particle Data Group enlarges the ± of an average in this way when its inputs scatter more than their own ± allow, and calls the factor S.
**If asked:** five values give a rough ±: s from five is known to 1 ÷ √(2 × 4) = 35%, so 15 ± 5, and 95% then takes ± 2.78 standard errors, not 1.96. The 18 day means, taken as 18 values, give ± 13.8; ten blocks of ten give ± 12.9.
(~2.5 min)
-->

---
hideInToc: true
---

# The Machine's ± Checked on the Five **Blocks**

<MachineCheck part="check"
  verify="299 852.4 ± 7.9 km/s again by hand"
  validate="the runs as independent: 34.4 against 17.7; what a block is; the reference, in air">

| | By hand | The machine, three runs |
|--|--|--|
| the five block means | scatter 34.4 against 17.7; ± 15.4 | the same; ± 15.4 |
| the blocks are | 20 runs in a row, drawn in 1977 | “5 experiments” |
| compared with | light in air: 299 700.5 to 299 734.5 | 299 792.458, in vacuum |

</MachineCheck>

<!--
**Do:** read the machine's sentence about the ± aloud again. Both found 7.9 km/s from the 100 runs.
**Ask:** what would you check before quoting it? (What a block is, and the reference: light in air.)
**Say:** the machine found the blocks' scatter itself. It called them experiments, as R's help page for the file does; Michelson's table has no such blocks. It also mixed air and vacuum: 60 km/s, 7.6 or about 4 standard errors, where the file's own scale gives 118 to 152 km/s, at least 14.9 or 7.7.
(~2.5 min)
-->

---
hideInToc: true
---

# Writing a Result with Its **±**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| As the program prints it | 852.4 ± 7.901054781905178 |
| As it is written | 299 852.4 ± 7.9 km/s, the standard error of 100 runs |

</div>

<div class="note-text mt-md">Give the ± two significant digits and the value the same last place.</div>

<!--
**Say:** significant digits are counted from the first digit that is not zero. Also give the unit and how the ± was found. The digits after the last place of the ± are not known. With the blocks' ±: 299 852 ± 15 km/s. The steps of a calculation keep one digit more than the result.
**If asked:** why two digits? s from N values is itself known to about 1 ÷ √(2 (N − 1)): 7% for 100 runs, so 7.9 is 7.9 ± 0.6.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# An **Offset**

A shift shared by many runs, which their scatter does not show.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Statistical and Systematic **Uncertainty**

<div class="card card-primary pad-compact table-compact mt-md">

| | Statistical, σ<sub>stat</sub> | Systematic, σ<sub>syst</sub> |
|--|--|--|
| describes | scatter from run to run | an offset shared by every run |
| with more runs | narrows as 1 ÷ √N | does not narrow |
| here | 7.9 km/s (15 from the blocks) | Michelson's estimate: ± 45 km/s |

</div>

<div class="note-text mt-md">The offset of 118 to 152 km/s, found later against light in air, is a systematic error.</div>

<!--
**Say:** the statistical part is found from the data (s ÷ √N, block means); the systematic part is estimated from the instrument and the method (Michelson's, in vacuum). An uncertainty is stated before the true value is known; the offset is found afterwards. Michelson's scatter could not show the offset; only later, different measurements did.
**If asked:** Michelson's ± 51 km/s is his limit for errors all in the same direction, 45 km/s, plus the probable error of his mean, 6 km/s (the 19th-century ±: 0.674 standard errors, holding half the cases); he rounded his final value to 299 940 km/s; his value in vacuum, 299 944 ± 51 km/s, lies 151.5 km/s above c, 3.0 of his ±.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The ± and the Offset as Runs Are **Added**

<div class="note-text">Suppose the same mean and spread held for N independent runs.</div>

<MeanSpread src="p9_michelson" field="speed" mode="band" :n="100" :chips="[20, 100, 400, 10000]" :reference="734.5" unit="km/s" x-label="speed − 299 000 (km/s)" :x-min="600" :x-max="1100" instruction="Add runs: watch the band and the distance to the line." class="fig-fill mt-sm" />

<!--
**Do:** the opening state, N = 100: ± 7.9 km/s, z = 14.9.
**Do:** 20: ± 18, z = 6.7.
**Do:** 400: ± 4.0, z = 29.8.
**Do:** 10 000: ± 0.79, z = 149.
**Say:** the band narrows around 852.4; the distance to the reference stays 117.9 km/s, so z grows from 6.7 to 149.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# Comparing Two **Measurements**

z gives their difference in uncertainties; weights give their average.

<!--
**Say:** Michelson's mean was compared with a reference taken as exact. Here both numbers carry a ±.
(~0.5 min)
-->

---
hideInToc: true
---

# The Difference of Two Measured Numbers in **Uncertainties**

<div class="card card-primary pad-compact table-compact mt-sm">

| The 1910 tape | n ÷ N | Per interval |
|--|--|--|
| parts I and II | 5513 ÷ 1388 | $\bar{x}_1$ = 3.9719, $\sigma_1$ = 0.0535 |
| parts III and IV | 4584 ÷ 1220 | $\bar{x}_2$ = 3.7574, $\sigma_2$ = 0.0555 |

</div>

$$
z = \frac{\bar{x}_1-\bar{x}_2}{\sqrt{\sigma_1^2+\sigma_2^2}}
$$

<FormulaSteps steps="
  z = \frac{3.9719 − 3.7574}{\sqrt{0.0535^2 + 0.0555^2}}
  = \frac{0.2145}{0.0771} = +2.8
" />

<!--
**Say:** back to the α-particle counts of 1910: do two halves of the tape give the same mean? Read "x bar one", "x bar two". Rutherford and Geiger measured up their tape in four parts and printed each: separate stretches, so separate counts, independent as the squares rule asks. The table has the first two together, particles over intervals, and the last two together, each with the root rule's ±. A difference of two uncertain numbers has the squares rule's ±. With an exact reference, σ₂ = 0 and this is the z against the reference.
**If asked:** σ = √n ÷ N is s ÷ √N with s = √mean, the root rule of slide 12. The four parts read 4.01, 3.92, 3.75 and 3.76 per interval. The paper: "in order to correct for the decay, the polonium was moved daily closer to the screen", so the average was kept nearly constant by hand. It does not say that the parts follow each other in time.
(~2 min)
-->

---
hideInToc: true
---

# The Share of Cases Beyond |z| = 1, 2, **3**

<div class="card card-primary pad-compact mt-sm">

|z| drops the sign: |+2.8| = 2.8.

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| \|z\| beyond | Share of cases |
|--|--|
| 1 | 100 − 68.3 = 31.7% |
| 2 | 100 − 95.4 = 4.6% |
| 3 | 100 − 99.73 = 0.27% |
| 2.8 | 0.5% |

</div>

<!--
**Say:** the areas under the Gaussian, read from the outside. The two halves of the tape differ by 2.8 combined uncertainties: chance gives that in 5 cases of 1000.
**If asked:** four parts can be paired in three ways; the other two give 0.8 and 0.9. Had we looked at all three and shown the largest, the chance would be up to three times 0.5%.
(~1.5 min)
-->

---
hideInToc: true
class: cern
---

# The Higgs Boson Mass Measured Twice in **2012**

<div class="card card-primary pad-compact table-compact mt-sm">

| Experiment at CERN | Mass ± statistical ± systematic (GeV) | σ: both ±, added in squares |
|--|--|--|
| ATLAS | 126.0 ± 0.4 ± 0.4 | √(0.4² + 0.4²) = 0.57 |
| CMS | 125.3 ± 0.4 ± 0.5 | √(0.4² + 0.5²) = 0.64 |

</div>

<div class="mt-md">

<FormulaSteps steps="
  z = \frac{126.0 − 125.3}{\sqrt{0.57^2 + 0.64^2}}
  = \frac{0.7}{0.86}
  = +0.8
" />

</div>

<div class="note-text mt-md">Both in Physics Letters B 716 (2012): arxiv.org/abs/1207.7214 and arxiv.org/abs/1207.7235.</div>

<!--
**Say:** ATLAS and CMS, two separate detectors at CERN, each measured the mass of the Higgs boson; these are the two papers of its discovery. Each paper keeps the two parts apart, because only the statistical one narrows with data; for a comparison they add in squares, since scatter and offset are independent. The two masses differ by 0.8 of their combined uncertainty: they agree.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Two Higgs Masses Combined by **Weights**

<div class="note-text">Each value is weighted by 1 ÷ σ². The combined σ is 1 ÷ √(sum of the weights).</div>

<CombineTwo src="p9_higgs" instruction="Predict the combined ±; then combine and move CMS." class="fig-fill mt-sm" />

<!--
**Ask:** the combined mass: will its ± be narrower than both, between the two, or wider? Hands up for each. (Narrower than both: ± 0.42.)
**Do:** "combine": 125.69 ± 0.42 GeV.
**Do:** 0.566 under CMS's σ, ATLAS's own: the midpoint, 125.65 ± 0.40.
**Do:** 2.0: 125.95 ± 0.54; ATLAS has 93% of the weight.
**Do:** drag CMS's mass to 125.3: z, ATLAS − CMS, +0.8.
**Say:** the mean of N runs has σ = s ÷ √N, so N = s² ÷ σ²; turned round, σ tells how many runs a measurement is worth. Think of both as made of runs with the same s; then 1 ÷ σ² counts the runs, and joining two sets adds their N, so the weights add.
**If asked:** weights 3.125 and 2.439, shares 56% and 44%; 0.40 = 0.566 ÷ √2. It takes the two systematic parts as independent, as two different detectors nearly are. With all the data of 2011 and 2012 the experiments combined to 125.09 ± 0.21 ± 0.11 GeV in 2015 (Particle Data Group, pdglive.lbl.gov, H, mass).
**If asked:** why these weights? With weights w and 1 − w, σ² = w² × 0.566² + (1 − w)² × 0.640². It is smallest at w = 0.56: 0.424; w = 0.5 gives 0.427, w = 1 gives 0.566.
**If asked:** were the two systematic parts one shared offset, the combined ± would be 0.53 GeV, not 0.42.
(~3.5 min)
-->

---
hideInToc: true
---

# The First 20 Runs Compared with the Other **80**

<QuickCheck>
<template #task>

First 20: 909.0 ± 23.5 km/s. Other 80: 838.3 ± 7.2. Agree?

</template>
<template #answer>

z = 2.9: no. Both ± × 1.95: z = 1.5, yes.

</template>
</QuickCheck>

<!--
**Skip if late.**
**Say:** z = 70.7 ÷ 24.6, and 24.6 is √(23.5² + 7.2²); 1.95 is the factor of the block means. Each ± is s ÷ √N, which takes the runs as independent; the block means scatter 1.95 times as far, so both ± are too small, and with them enlarged the two agree.
**If asked:** the result stays the plain mean of the 100 runs, 852 ± 15, not a weighted mean of the two: the weights would rest on the s of each part, 104.9 against 64.5, which leaves out what neighbouring runs share, and pull the mean 8 km/s down, to 844.4.
(~1.5 min)
-->

---
hideInToc: true
---

# Statistical and Systematic ± with Four Times the **Data**

<QuickCheck>
<template #task>

Higgs mass, 2015: 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV. The total ± with four times the data?

</template>
<template #answer>

0.21 ÷ 2 = 0.105; 0.11 stays. Total 0.15.

</template>
</QuickCheck>

<!--
**Say:** ATLAS and CMS combined, 2015, from all the data of 2011 and 2012. The two parts add in squares: √(0.21² + 0.11²) = 0.24; with four times the data √(0.105² + 0.11²) = 0.15.
**If asked:** "0.11 stays" is the simple case. A part of a systematic uncertainty that is itself measured with data, such as an energy scale, narrows with more data too.
(~1 min)
-->

---
hideInToc: true
---

# The ± of Michelson's Mean and Its Distance from the Speed of Light in **Air**

<div class="mt-lg">

<FormulaSteps steps="
  299\,852 \pm 15 \; \text{km/s}
  \frac{118}{15.4} = 7.7 \; \text{standard errors above light in air}
" />

</div>

<div class="note-text mt-md">± 15, not 7.9, because neighbouring runs are not independent. It leaves out any offset shared by every run.</div>

<!--
**Say:** ± 7.9 km/s if the 100 runs were independent; ± 15 from the five block means; 118 to 152 km/s above light in air, an offset shared by all runs. This ± is how far the mean would typically move if the same experiment were repeated. An offset shared by all repetitions is not in it.
**If asked:** with Michelson's own 45 km/s for a shared offset added in squares the ± is √(15.4² + 45²) = 48 km/s, and 118 to 152 km/s is 2.5 to 3.2 of these. His 45 was a limit, not a standard error.
**Say:** a value with its ± is what a fit takes in: each point of a line can carry one, and then the slope gets its own.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Counts | give a count, a share and a rate their ±, and carry one through 1 ÷ rate |
| Gaussian | turn a distance into z and read its share |
| Mean | give a mean its ± and test it on blocks of runs |
| Offset | tell a statistical uncertainty from a systematic one |
| Measurements | compare two measurements by z and combine them by weights |

</div>

<!--
**Say:** one number per row: 532 ± 23 and 1.937 ± 0.019 s; 67 of 100 inside ± s; 7.9 against 15 km/s; 118 to 152 km/s; z = +2.8 and 125.69 ± 0.42 GeV.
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

# The Expected Number of Intervals with n **Particles**

<FormulaSteps steps="
  \text{share} = \frac{e^{−\bar{x}} \, \bar{x}^n}{1 \times 2 \times \ldots \times n}
  n = 0 : \; e^{−3.8715} = 0.0208 ; \; \times 2608 = 54.3
  n = 4 : \; 0.0208 \times \frac{3.8715^4}{24} = 0.195 ; \; \times 2608 = 508.4
" />

<div class="card card-primary pad-compact table-compact mt-md">

| Particles | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|--|--|--|--|--|--|--|--|--|--|
| Table | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 | 45 |
| Expression | 54.3 | 210.3 | 407.1 | 525.3 | 508.4 | 393.7 | 254.0 | 140.5 | 68.0 |
| 100 000 simulated sets | 54.3 | 210.4 | 407.0 | 525.3 | 508.4 | 393.8 | 254.0 | 140.6 | 68.0 |

</div>

<div class="note-text mt-sm">Poisson's expression is the shortcut that gives what the simulation averages to. For n = 0 the product below the line is 1.</div>

<!--
**If asked:** where it comes from: no particle in any of 100 000 moments has the chance (1 − 3.8715 ÷ 100 000)^100 000 = 0.0208 = e^(−3.8715). The chance of n is that of n − 1 times 3.8715 ÷ n, so 54.3 × 3.8715 = 210.3, 210.3 × 3.8715 ÷ 2 = 407.1, and on to 525.3 and 508.4.
-->

---
hideInToc: true
class: demo
---

# A Count with a Large Mean Is Nearly **Gaussian**

<div class="note-text">Mean 100, counts from 90 to 110: expected 70.65% of the intervals; the Gaussian with μ = 100, σ = 10 holds 70.63% from 89.5 to 110.5, 68.3% from 90 to 110.</div>

<PoissonCounts src="p9_rutherford" :mean="100" :intervals="2608" :moments="100000" :seed="2027" gaussian instruction="Choose a mean, then simulate 2608 intervals." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: mean 100, set 1 under the Gaussian with centre 100 and width 10; s 10.05; set 1 holds 1822 of its 2608 intervals from 90 to 110, 69.9%. Press "simulate 2608 intervals": set 2, 1856, 71.2%. Press "average of 100 000 simulations": the stepped line lies on the curve; the average holds 70.7% from 90 to 110, the caption's 70.65% to one decimal.
**Say:** one set scatters about the expected share, as its bars scatter about the curve. The Gaussian needs the half steps, 89.5 to 110.5, because a count is a whole number.
**If asked:** press 3.87: the curve with centre 3.87 and width 1.97 does not stop at 0 particles, and the bars are not alike on both sides; from 2 to 5 the table holds 1848, 70.9%.
**If asked:** why Gaussian: one more count multiplies the chance by 100 ÷ (n + 1). At d above the mean that is about 1 − d ÷ 100; d such factors multiply to about e^(−d² ÷ 200), which is e^(−z²/2) with z = d ÷ 10. At 110 the chance is 0.59 of the top, at 90 0.63, the curve 0.61.
-->

---
hideInToc: true
---

# How √n Compares with **n**

<div class="card card-primary pad-compact table-compact mt-md">

| n | 4 | 25 | 100 | 400 | 10 000 |
|--|--|--|--|--|--|
| ± √n | 2 | 5 | 10 | 20 | 100 |
| √n ÷ n | 50% | 20% | 10% | 5% | 1% |

</div>

<div class="note-text mt-md">Relative uncertainty of a count: √n ÷ n = 1 ÷ √n. 100 times the count: relative ± 10 times smaller.</div>

---
hideInToc: true
---

# The ± of a Share Near One **Half**

<FormulaSteps steps="
  \pm = \frac{\sqrt{n}}{N} \times \sqrt{1 − \text{share}}
  67 \; \text{of} \; 100 : \; \frac{\sqrt{67}}{100} \times \sqrt{0.33}
  = 0.0819 \times 0.574
  = 0.047
" />

<div class="note-text mt-md">0.67 ± 0.047, which holds 0.683. For 57 of 2608 the last factor is 0.99: for a small share it is 1, and the ± is √n ÷ N.</div>

<!--
**If asked:** from the doubles in ten rolls: N independent rows scatter by √(N × share × (1 − share)) = √(100 × 0.67 × 0.33) = 4.7 rows; divided by the 100 rows, 0.047.
-->

---
hideInToc: true
---

# A Small Nudge h and the **Slope**

<div class="card card-primary pad-compact mt-sm">

h: a small nudge of the input.

</div>

<FormulaSteps steps="
  \text{slope} = \frac{\text{interval at (rate} + h) − \text{interval at rate}}{h}
  h = 0.1 : \; {−3.14} ; \; h = 0.01 : \; {−3.68} ; \; h = 0.001 : \; {−3.75} \; \text{s}^2
  \sigma_{\text{interval}} = |\text{slope}| \times \sigma_{\text{rate}} = 3.75 \times 0.0051 = 0.019 \; \text{s}
" />

<div class="note-text mt-md">The ± of an output: the slope of the curve times the ± of the input, for a small ±.</div>

<!--
**If asked:** the slope these h approach is the derivative of 1 ÷ rate, −1 ÷ rate² = −1 ÷ 0.5162² = −3.75 s².
-->

---
hideInToc: true
---

# Relative Uncertainties of a Product or a **Ratio**

<div class="card card-primary pad-compact mt-md">

Independent relative uncertainties add in squares: a count known to 1.0% and a clock to 0.5% give a rate known to √(1.0² + 0.5²) = 1.1%.

</div>

<div class="note-text mt-md">1 ÷ rate keeps the 1.0% of the rate: 0.019 ÷ 1.937 = 1.0%.</div>

<!--
**If asked:** nudge one input at a time: the count up by 1.0% moves the rate by +1.0%, the clock up by 0.5% moves it by −0.5%. The two independent changes add in squares: √(1.0² + 0.5²) = 1.1%.
-->

---
hideInToc: true
---

# The Squares Rule Written **Out**

<div class="card card-primary pad-compact table-compact mt-md">

| First | Second | first² + second² | 2 × first × second | (first + second)² |
|--|--|--|--|--|
| +3 | +4 | 25 | +24 | 49 |
| +3 | −4 | 25 | −24 | 1 |
| −3 | +4 | 25 | −24 | 1 |
| −3 | −4 | 25 | +24 | 49 |
| 50 pairs of runs, shuffled: average | | 12 610 | −140 | 12 470 = 111.7² |
| 50 pairs of neighbouring runs: average | | 12 550 | +6220 | 18 770 = 137.0² |

</div>

<div class="note-text mt-md">(first + second)² = first² + 2 × first × second + second²: for independent deviations the middle term averages 0; neighbouring runs lie on the same side of the mean more often than not, and it stays.</div>

---
hideInToc: true
---

# The Scatter of the Doubles in Ten **Rolls**

<div class="card card-primary pad-compact table-compact mt-sm">

| One roll, counted as | Chance | Distance from the mean, 1 ÷ 6 |
|--|--|--|
| 1, a double | 1 in 6 | 1 − 0.167 = +0.833 |
| 0, no double | 5 in 6 | 0 − 0.167 = −0.167 |

</div>

<div class="mt-md">

<FormulaSteps steps="
  \text{mean of the squares} = \frac{1}{6} \times 0.833^2 + \frac{5}{6} \times 0.167^2
  = 0.116 + 0.023 = 0.139
  = \frac{1}{6} \times \frac{5}{6} = \text{chance} \times (1 − \text{chance})
  \text{ten rolls:} \; \sigma^2 = 10 \times 0.139 = 1.39
  \sigma = \sqrt{1.39} = 1.18 \; \text{doubles}
" />

</div>

<!--
**Say:** a count of doubles is a sum of ten rolls, each worth 1 or 0, so the squares rule gives its scatter. One roll in six lies 0.833 above its mean, five in six lie 0.167 below: the mean of the squares is 0.139. Both terms hold 1/6 × 5/6, and what is left, 5/6 + 1/6, is 1: the chance times one minus the chance. Ten independent rolls add ten of them; the root is the 1.18 of the board.
-->

---
hideInToc: true
---

# The Root of the Mean for a Rare **Event**

<div class="card card-primary pad-compact mt-sm">

An interval: 100 000 moments, a particle in each with a chance of 0.0000387.

</div>

<div class="mt-md">

<FormulaSteps steps="
  \text{one moment:} \; \sigma^2 = \text{chance} \times (1 − \text{chance})
  = 0.0000387 \times 0.99996 = 0.0000387
  \text{100 000 moments:} \; \sigma^2 = 100\,000 \times 0.0000387 = 3.87
  \sigma = \sqrt{3.87} = 1.97 \; \text{particles}
" />

</div>

<div v-click="4" class="card card-primary pad-compact table-compact mt-md">

| Count | Mean | √(mean × (1 − chance)) | √mean |
|--|--|--|--|
| doubles in ten rolls | 1.67 | 1.18 | 1.29 |
| particles in 7.5 s | 3.87 | 1.97 | 1.97 |

</div>

<!--
**Say:** the same two steps for the α particles. The chance in one moment is tiny, so one minus the chance is 1 to four decimals: the mean of the squares is the chance itself, and 100 000 of them add to 3.87, the mean count. So σ² is the mean and σ its root. The table's s is 1.92. For the dice one minus the chance is 5 ÷ 6, and the root of the mean comes out a little too large.
**If asked:** the number of moments does not matter: a million moments with a tenth of the chance add to 3.87 again.
-->

---
hideInToc: true
class: demo
---

# Means of 20 Runs, Random or in a **Row**

<div class="note-text">Random: 17.1 against 17.7. In a row, the 81 windows of 20 neighbouring runs: 32.4.</div>

<MeanSpread src="p9_michelson" field="speed" mode="random" order-switch :n="20" :chips="[1, 4, 16, 20, 100]" unit="km/s" x-label="speed − 299 000 (km/s)" :x-min="600" :x-max="1100" noun="measurements" instruction="Switch from random draws to runs in a row." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: random draws, N = 20; the 1000 means spread by 17.1 km/s beside s ÷ √20 = 17.7. Press "runs in a row": the 81 means of 20 neighbouring runs spread by 32.4. Press 16: 85 means, 34.5 beside 19.8. Press 4: 97 means, 55.7 beside 39.5.
**Say:** neighbouring runs share something, so their means scatter more than s ÷ √N at every N shown.
-->

---
hideInToc: true
---

# Michelson's Mean Against Four Reference **Values**

<div class="card card-primary pad-compact table-compact mt-md">

| Reference | km/s | 299 852.4 lies above it by | ÷ 7.9 | ÷ 15.4 |
|--|--|--|--|--|
| in air, given in R's MASS and HistData packages (after Stigler, 1977) | 299 734.5 | 117.9 | 14.9 | 7.7 |
| in air at 24.7 °C: c ÷ 1.00027 | 299 712 | 140.5 | 17.8 | 9.1 |
| c − 80 (vacuum to air) − 12 (Michelson's correction for his warm screw, scale and tape, not in the file) | 299 700.5 | 151.9 | 19.2 | 9.9 |
| c, in vacuum: not the file's scale | 299 792.5 | 59.9 | 7.6 | 3.9 |

</div>

<div class="note-text mt-md">Michelson's value in vacuum: 299 852 + 12 + 80 = 299 944 ± 51 km/s, 151.5 km/s above c: 3.0 of his own ±. The ± 51: his limit for one-direction errors plus the statistical ± of his mean.</div>

---
hideInToc: true
---

# Two Counts Added: the Squares Rule Gives the Root of the **Sum**

<div class="card card-primary pad-compact mt-md">

57 ± 7.5 intervals with no particle, 203 ± 14 with one.

</div>

<FormulaSteps steps="
  57 + 203 = 260
  \pm = \sqrt{\sqrt{57}^2 + \sqrt{203}^2}
  = \sqrt{57 + 203}
  = \sqrt{260} = 16.1
  260 \pm 16
" />

<div class="note-text mt-md">260 is a count too, and its own root is 16.1: the squares rule and the root rule agree.</div>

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
  question="A bin of a histogram holds 900 events. What is its ±?"
  :options="['900', '450', '30', '9']"
  :correct="2"
  explanation="A count n carries ± √n: √900 = 30."
/>

---
hideInToc: true
---

<MCQ
  question="25 independent measurements have s = 10 mm. What is the standard error of their mean?"
  :options="['10 mm', '5 mm', '2 mm', '0.4 mm']"
  :correct="2"
  explanation="s ÷ √N = 10 ÷ √25 = 10 ÷ 5 = 2 mm."
/>

---
hideInToc: true
---

<MCQ
  question="Two independent uncertainties of 6 and 8 combine to:"
  :options="['14', '10', '7', '2']"
  :correct="1"
  explanation="They add in squares: √(6² + 8²) = √100 = 10."
/>

---
hideInToc: true
---

<MCQ
  question="A result is 10.0 ± 0.3; an exact reference is 11.2. What is z?"
  :options="['−0.3', '−1.2', '−4', '−40']"
  :correct="2"
  explanation="(10.0 − 11.2) ÷ 0.3 = −1.2 ÷ 0.3 = −4: four standard errors below the reference."
/>

---
hideInToc: true
---

<MCQ
  question="A length: 50.0 ± 0.8 (statistical) ± 0.6 (systematic) mm. With 16 times the data, the total ±?"
  :options="['0.25 mm', '0.35 mm', '0.63 mm', '1.0 mm']"
  :correct="2"
  explanation="Only the statistical part narrows: 0.8 ÷ √16 = 0.2. The two add in squares: √(0.2² + 0.6²) = 0.63 mm."
/>

---
hideInToc: true
---

<MCQ
  question="What share of a Gaussian's values lies within two widths of its centre?"
  :options="['68.3%', '90%', '95.4%', '99.7%']"
  :correct="2"
  explanation="Within μ ± 2σ: 95.4%. Within ± 1σ 68.3%, within ± 3σ 99.7%."
/>

---
hideInToc: true
---

<MCQ
  question="A counter registers 400 events in 100 s. The rate with its ±:"
  :options="['4.00 ± 0.05 per s', '4.00 ± 0.20 per s', '4.00 ± 2.0 per s', '400 ± 20 per s']"
  :correct="1"
  explanation="400 ± √400 = 400 ± 20 events; divided by the 100 s: 4.00 ± 0.20 per s."
/>

---
hideInToc: true
---

<MCQ
  question="100 independent runs give a mean with ± 7.9 km/s. How many runs give ± 4.0 km/s?"
  :options="['200', '400', '1000', '10 000']"
  :correct="1"
  explanation="s ÷ √N halves when N grows four times: 100 × 2² = 400. For a tenth of the ±, 100 × 10² = 10 000 runs."
/>
