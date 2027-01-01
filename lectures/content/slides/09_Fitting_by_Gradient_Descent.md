---
layout: cover
title: "Fitting by Gradient Descent"
aims: [tool-agnosticism, reproducibility]
---

<!--
**Say:** today's question is whether Vilnius has warmed, by how much, and how sure the number is. The fit is built by hand, without a library.
**Before the lecture:** a rope of about 5 m, a scarf and tape (slide 18); the student's prompt of slide 33 rerun on the room's chat tools; the two addresses of slide 32 open.
**If late, skip in this order:** slide 31 (1 min); slide 42 (1 min); the runs marked "skip if late" on slides 20, 29 and 55 (2 min).
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# All models are wrong but some are **useful**.

George E. P. Box, *Robustness in the Strategy of Scientific Model Building* (1979)

<!--
**Say:** a model is a formula with numbers left open; a fit sets them from the data. A straight line does not describe every year, but its slope gives the warming per decade.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Daily Mean Temperatures of Vilnius Since **1881**

<DataCard id="ghcn-vilnius" deck="p10" />

<!--
**Say:** a station's record is one row per day, and its days drawn over the years show the seasons; today each year becomes one number.
**Say:** `TAVG` is the daily mean in tenths of a degree: `  226` is 22.6 °C. A blank field is a day not measured. The letter `S` names the source of the value.
**If asked:** the source letter changes on 1 January 1994, from `r` to `S`; the way the daily mean is made changes with it.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Warming Rate of Vilnius Depends on the Start **Year**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_opening.svg">

<div class="card card-primary pad-compact table-compact">

| Years | N | Slope (°C per decade) |
|--|--|--|
| 2015–2024 | 10 | +1.05 ± 0.80 |
| 1991–2024 | 34 | +0.55 ± 0.11 |
| 1961–2024 | 64 | +0.393 ± 0.057 |

</div>

</div>

<!--
**Ask:** is Vilnius warming, by how much, and how sure is the number? (Answered on slide 57: yes, +0.55 ± 0.11 °C per decade since 1991.)
**Say:** a straight line is drawn through the yearly means from each start year; its slope is the warming in °C per ten years. N is the number of years, and the ± is how far the slope could typically be off by chance. By the end of today each of these numbers is made by hand, with its ±.
(~2 min)
-->

---
hideInToc: true
---

# A Yearly Mean from the Daily **Values**

<FormulaSteps steps="
  \text{mean} = \frac{\text{sum}}{\text{days}}
  = \frac{33\,095}{355} = 93.23 \; \text{tenths}
  = 9.32 °C
" />

<div class="note-text mt-md">A year counts if it has at least 350 days. 2024 has 355.</div>

<!--
**Say:** 2024 has 355 daily means, summing to 33 095 tenths of a degree: 9.32 °C. Seven years before 2025 have fewer than 350 days and are not counted (1941 has 212); 2025, 236 days to 24 August, is not counted either. 2024, with 355, counts.
**If asked:** 2024 lacks 11 days, most of them in the cold season; how much that moves the year is on slide 50.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# One **Number**

The simplest model, fitted to four yearly means.

<!--
**Say:** a line has two numbers to fit. The method is built first on a model with one.
(~0.5 min)
-->

---
hideInToc: true
---

# Four Yearly Means, 2021–**2024**

<div class="card card-primary pad-compact table-compact mt-md">

| 2021 | 2022 | 2023 | 2024 |
|--|--|--|--|
| 7.05 °C | 7.55 °C | 8.46 °C | 9.32 °C |

</div>

<div class="note-text mt-md">The model is one number, μ, for all four years. Two guesses: 8 and 8.5 °C.</div>

<!--
**Ask:** hands up for 8, hands up for 8.5. Why? (Both are guesses by eye; the fit gives 8.095.)
**Say:** a model is a formula with numbers left open, its parameters; a fit sets them from the data. Here it is one number, μ, read "mu".
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The Miss of Each **Value**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_misses.svg">

<div>

<FormulaSteps steps="
  d_i = y_i − \mu
  d_4 = 9.32 − 8
  = +1.32 °C
" />

<div class="note-text mt-md">y<sub>i</sub> is the i-th value and d<sub>i</sub> its miss. </div>

</div>

</div>

<!--
**Say:** read "d i equals y i minus mu". At 8 the misses are −0.95, −0.45, +0.46, +1.32; they add to +0.38 °C.
**Ask:** which year does 8 °C miss most? (2024, by +1.32 °C.)
(~2.5 min)
-->

---
hideInToc: true
class: demo
clicks: 2
---

# Misses, Squares and S as the Guess **Moves**

<div class="note-text">S, the sum of squared misses, is lowest at 8.095 °C. </div>

<MissSquares src="p10_yearly_means" :stage="$clicks" :mu="8" :tangent="false" sizes :presets="[7.55, 8, 8.46, 8.5]" class="fig-fill mt-sm" />

<!--
**Do:** "8.5": only 2024 stays above the guess; back to "8".
**Do:** click twice, the squares and then the curve: S = 3.06 at 8.
**Do:** "the mean": S = 3.02, the lowest.
**Do:** "sizes", the misses without their signs: they add to 3.18 at 7.55, 8 and 8.46 alike.
**Say:** plain misses cancel, and sizes give no single best guess; squares have one lowest point, and a slope that points to it.
**If asked:** the sum of sizes is smallest at the median; one wild value moves it less.
(~3.5 min)
-->

---
hideInToc: true
---

# The Sum S, Written with **Σ**

<FormulaSteps steps="
  S = d_1^2 + d_2^2 + d_3^2 + d_4^2
  = \sum d_i^2
  = 0.9025 + 0.2025 + 0.2116 + 1.7424
  = 3.059 °C^2
" />

<div class="note-text mt-md">Σ, read “sum”, adds over the four years.</div>

<!--
**Say:** S is in degrees squared. The best guess is the one that makes S smallest.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Slope of S from a **Nudge**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_nudge.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| h | S(8 + h) | change of S ÷ h |
|--|--|--|
| 1 | 6.299 | +3.24 |
| 0.1 | 3.023 | −0.36 |
| 0.01 | 3.0518 | −0.72 |

</div>

<div class="note-text mt-sm">h is a nudge of μ away from 8. As h shrinks, the rate nears −0.76.</div>

</div>

</div>

<!--
**Say:** move μ a little, see how much S changes, divide by the size of the move. At μ = 8, S = 3.059; the rate is in °C² per °C. h = 1 gives the wrong sign: the far point lies past the bottom.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# From the Secant to the **Tangent**

<div class="note-text">A secant passes through two points, a tangent touches at one. The tangent's slope is the derivative.</div>

<SecantTangent src="p10_yearly_means" :mu="8" :h="1" class="fig-fill mt-sm" />

<!--
**Do:** h = 1: the rate is +3.24, the wrong sign (the far point lies past the bottom).
**Do:** h = 0.001: −0.756.
**Do:** drag the point to 8.095: the slope is 0.
**Say:** as h shrinks the secant turns onto the tangent; its slope is the derivative, the change of S per unit of μ.
**If asked:** h = 0.1 and 0.01 give −0.36 and −0.72.
(~3 min)
-->

---
hideInToc: true
---

# The Derivative of One Squared **Miss**

<div class="grid-2 gap-md mt-md">

<div>

<FormulaSteps steps="
  (d − h)^2 − d^2 = −2 d h + h^2
  \frac{(d − h)^2 − d^2}{h} = −2 d + h
  h \to 0 : \quad −2 d
" />

</div>

<div class="card card-primary pad-compact">

## **Checked on 2024**

d = 1.32, h = 0.01:

(1.31² − 1.32²) ÷ 0.01 = −2.63

−2 × 1.32 + 0.01 = −2.63

</div>

</div>

<!--
**Say:** raising μ by h shrinks every miss by h. The change of one square, divided by h, is −2d + h; as h shrinks it becomes −2d.
(~2.5 min)
-->

---
hideInToc: true
---

# The Derivative of **S**

<FormulaSteps steps="
  \frac{d S}{d \mu} = −2 d_1 − 2 d_2 − 2 d_3 − 2 d_4
  = 1.90 + 0.90 − 0.92 − 2.64
  = −0.76
  = −2 \sum d_i
" />

<div class="note-text mt-md">Read “d S by d mu”. The nudges closed in on the same −0.76.</div>

<!--
**Say:** four terms, one per year, each −2 times its miss: the slope of a sum is the sum of the slopes of its terms. Their sum, −0.76, is what the nudges were closing in on (h = 0.01: −0.72; 0.001: −0.756). Negative: S falls as μ grows.
(~2 min)
-->

---
hideInToc: true
---

# The Minimum of S Is the **Mean**

<FormulaSteps steps="
  −2 \sum (y_i − \hat{\mu}) = 0
  \sum (y_i − \hat{\mu}) = \sum y_i − N \hat{\mu}
  32.38 − 4 \hat{\mu} = 0
  \hat{\mu} = \frac{32.38}{4} = 8.095 °C
" />

<div class="note-text mt-md">

$\hat{\mu}$, read “mu hat”, is the fitted value of μ. For any N it is the mean.

</div>

<!--
**Say:** at the lowest point the slope is 0. Setting it to 0 and solving gives the mean, μ̂ = Σ y_i ÷ N: the mean is the number with the smallest sum of squared misses, for any data.
(~2.5 min)
-->

---
hideInToc: true
---

# How Fast S Rises from Its Lowest **Point**

<FormulaSteps steps="
  S(\mu) = S(\hat{\mu}) + N (\mu − \hat{\mu})^2
  = 3.0229 + 4 (\mu − 8.095)^2
  \mu = 8 : \quad 3.0229 + 4 \times 0.095^2 = 3.0590
" />

<div class="note-text mt-md">Here N = 4. Twice as far from the mean gives four times the rise.</div>

<!--
**Say:** S is its lowest value plus N times the distance from the mean, squared. The more values, the faster S rises. Checked at 7.55: 3.0229 + 4 × 0.545² = 4.2110; at 8.5: 3.0229 + 4 × 0.405² = 3.6790, the values of S.
**If asked:** the algebra is in "For the Curious".
(~1.5 min)
-->

---
hideInToc: true
---

# The Smallest S of Three **Values**

<QuickCheck>
<template #task>

Which μ gives 1, 2 and 6 the smallest S, and what is it?

</template>
<template #answer>

The mean, $\mu = 3$, with $S = 4 + 1 + 9 = 14$.

</template>
</QuickCheck>

<!--
**Say:** at μ = 2, S is 17.
(~1 min)
-->

---
hideInToc: true
class: room
---

# The Lowest Point of a Rope, Found **Blindfolded**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Feel**

Which way is down?

</div>

<div class="card card-primary pad-compact">

## **2. Step**

Long where steep, short where flat.

</div>

<div class="card card-primary pad-compact">

## **3. Repeat**

Each call, until the steps are tiny.

</div>

</div>

<!--
**Say:** for the mean, the lowest point could be solved for. For many models no such expression exists, and the lowest point is reached in steps.
**Props:** a rope of about 5 m, a scarf, tape. Two students hold the ends at shoulder height so it sags to knee height; tape on the floor under the lowest point.
**Do:** round 1: the blindfolded volunteer starts at one end, about 2 m from the tape, a hand on the rope; you call "step", a fixed pace of about 1.5 m; stop after four calls.
**Do:** round 2: a long step where the rope is steep, a short one where it is flat.
**Ask:** before round 2: will it settle? (Yes: within a hand's width of the tape in about 5 calls, 2, 1, 0.5, 0.25, 0.12 m.)
(~6 min)
-->

---
hideInToc: true
---

# The Update **Rule**

<FormulaSteps steps="
  \mu \leftarrow \mu − 0.1 \times \text{slope}
  \mu \leftarrow \mu − 0.1 \frac{d S}{d \mu}
  \mu \leftarrow \mu − \eta \frac{d S}{d \mu}
  5 − 0.1 \times (−24.76) = 7.476
" />

<div class="note-text mt-md">← means “becomes”, η (eta) the step size. Stepping against the gradient, the slope of S, is gradient descent.</div>

<!--
**Say:** as on the rope, the sign of the slope gives the direction; η times the slope gives the length of the step. The slope at 5 is −2 × (32.38 − 4 × 5) = −24.76; the step is against it, by a tenth of it: μ moves up to 7.476. The new value replaces the old.
**If asked:** η is chosen by hand; machine learning calls it the learning rate and S the loss.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Step Size **η**

<div class="note-text">The same start, μ = 5, with η = 0.1, 0.25 and 0.3.</div>

<DescentSteps src="p10_yearly_means" :eta="0.1" :start="5" class="fig-fill mt-sm" />

<!--
**Do:** η = 0.1, five presses: the steps settle at 8.094.
**Ask:** before 0.25 and before 0.3: settle, swing or fly off? (0.25 swings, 0.3 flies off.)
**Do:** 0.25: the steps swing between 5 and 11.19.
**Do:** 0.3: they fly off.
**Do** (skip if late): 0.2 zigzags and settles (9.95, 6.98, 8.76); 0.01 creeps.
**If asked:** each step multiplies the gap to 8.095 by 1 − 8η.
(~3 min)
-->

---
hideInToc: true
---

# One Step with a Step Size of **0.125**

<QuickCheck>
<template #task>

At μ = 5 the slope is −24.76. Where does a step of size 0.125 land?

</template>
<template #answer>

On the lowest point: $5 + 0.125 \times 24.76 = 8.095$.

</template>
</QuickCheck>

<!--
**If asked:** 1 − 8 × 0.125 = 0: the gap is gone after one step.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# A **Line**

With two parameters, S becomes a surface.

<!--
**Say:** one number cannot show warming. A line adds a second number, the change per year.
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# Ten Yearly Means, 2015–**2024**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_ten_years.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Year | x | °C |
|--|--|--|
| 2015 | 0 | 8.213 |
| 2021 | 6 | 7.048 |
| 2024 | 9 | 9.323 |

</div>

<div class="note-text mt-sm">x counts the years since 2015. The mean of the ten is 8.03 °C.</div>

</div>

</div>

<!--
**Say:** every number of the fit comes from these ten values (all ten in For the Curious). 2021 is the coldest, 2024 the warmest; the mean is 80.326 ÷ 10 = 8.03 °C.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The Line f(x) = a x + b with a = 0.1, b = **7.5**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_line_parts.svg">

<div>

<FormulaSteps steps="
  f(x) = a x + b
  f(9) = 0.1 \times 9 + 7.5
  = 8.4 °C
" />

<div class="note-text mt-md">a is the slope in °C per year, b the line's value in 2015.</div>

</div>

</div>

<!--
**Say:** a rate is difference ÷ time: the means of the first and last five years give (8.215 − 7.850) ÷ 5 = 0.073 °C per year. Two picked years can give a very different rate: 2020 to 2021 is −1.65 °C in one year. A line uses all ten. 2024 was measured at 9.323: this trial line misses it by +0.923. From here, "slope" means a.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Misses of Two Trial **Lines**

<div class="note-text">The miss is $d_i = y_i − f(x_i)$, also called the residual.</div>

<FitLine src="p10_yearly_means" measure="S" :a="0" :b="8" :presets="[{ label: 'line A', a: 0, b: 8 }, { label: 'line B', a: 0.2, b: 7.5 }]" class="fig-fill mt-sm" />

<!--
**Ask:** line A is flat at 8 (a = 0, b = 8), line B rises 0.2 °C a year from 7.5: which has the smaller S? (Line A, 5.11 against 6.28.)
**Do:** "line B": S = 6.28.
**Do:** click 2021: its miss is −1.65 °C, its square 2.73 of the 6.28.
**Do:** "line A": S = 5.11.
**Do:** the a slider one step, to 0.001: S 5.1133 → 5.0933, a change of −20.0 per unit of a.
**If asked:** dragging a on with b held at 8, the lowest S is 4.75 at a = 0.036; the change ÷ h nears −20.30 as the nudge shrinks.
(~3.5 min)
-->

---
hideInToc: true
---

# One Squared Miss When **a** Moves

<div class="grid-2 gap-md mt-md">

<div>

<FormulaSteps steps="
  (d − 9 h)^2 − d^2 = −18 d h + 81 h^2
  \frac{(d − 9 h)^2 − d^2}{h} = −18 d + 81 h
  h \to 0 : \quad −2 d \times 9
  \text{year} \; i : \quad −2 d_i x_i
" />

<div class="note-text mt-md">Raising a by h lifts the line at x = 9 by 9h.</div>

</div>

<div class="card card-primary pad-compact">

## **Checked on 2024**

$d = 1.323, \; h = 0.001$

$(1.314^2 − 1.323^2) \div 0.001$

$= −23.73$

$−18 \times 1.323$

$+ \, 81 \times 0.001 = −23.73$

</div>

</div>

<!--
**Say:** the same steps as for μ, with 9h in place of h: a year far from 2015 is moved more, so its miss counts x times.
**If asked:** b lifts every year by the same h: −2d, as for μ.
(~2 min)
-->

---
hideInToc: true
---

# The Partial Derivatives of **S**

<FormulaSteps steps="
  \frac{\partial S}{\partial a} = −2 \sum d_i x_i = −2 \times 10.149 = −20.30
  \frac{\partial S}{\partial b} = −2 \sum d_i = −2 \times 0.326 = −0.65
" />

<div class="note-text mt-md">At line A. ∂S/∂a, read “partial”, is the change of S as a moves and b is held.</div>

<!--
**Say:** the misses are those of line A (a = 0, b = 8), summed over the ten years (year by year in For the Curious); 2024 alone gives 11.907, the other nine −1.758. The two together are the gradient of S; the demo's nudge gave −20.0.
**If asked:** b nudged by 0.001 gives −0.642 = −0.652 + 10 × 0.001.
(~2.5 min)
-->

---
hideInToc: true
---

# The First Descent Step from Line **A**

<div class="grid-2 gap-md mt-md">

<FormulaSteps steps="
  a \leftarrow a − \eta \frac{\partial S}{\partial a}
  = 0 − 0.003 \times (−20.30) = 0.0609
  b \leftarrow b − \eta \frac{\partial S}{\partial b}
  = 8 − 0.003 \times (−0.65) = 8.0020
" />

<img class="fig" src="/figures/viz_p10_map_of_s_step.svg">

</div>

<div class="note-text mt-md">A contour joins the (a, b) with equal S.</div>

<!--
**Ask:** before the first click: from (0, 8), with S = 5.11, which way is downhill? (Mostly along a: the arrow has 20.30 along a and 0.65 along b.)
**Say:** the update rule once for each parameter, η = 0.003; the first step lowers S from 5.11 to 4.94. Close contours: S changes fast. The lowest point is (0.105, 7.56), S = 4.19.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Descent on the Surface of S and on the **Data**

<div class="note-text">Each point of the path is one line. It settles for η below 0.0034.</div>

<DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" unit="per-year" arrow line :contours="[4.3, 4.6, 5.11, 6, 8, 12]" class="fig-fill mt-sm" />

<!--
**Do:** steps 0: the arrow at (0, 8) along a; "above": the contour map.
**Do:** steps 1, 2, 3: a goes 0.061, 0.017, 0.052, back and forth across the valley.
**Do:** play: the line settles at (0.105, 7.56) after 291 steps.
**Do** (skip if late): η = 0.004: flies off at step 6.
**Say:** the steep direction sets how large η may be, the flat one how many steps it takes.
**If asked:** settled means a within 0.0005 °C per year and b within 0.005 °C of the lowest point.
**If asked:** η = 0.0035 swings wider each step; from the valley floor (−0.05, 8.55) there is no zigzag; the arrow is not at a right angle to the contour because a and b have different scales.
(~3.5 min)
-->
---
hideInToc: true
class: fill
---

# The Least-Squares **Line**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_best_line.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| $\hat{a}$ | 0.105 °C per year = 1.05 °C per decade |
| $\hat{b}$ | 7.56 °C |
| S | 4.19 (trial lines: 5.11, 6.28) |

</div>

<div class="note-text mt-sm">The line passes the mean point: 7.56 + 0.105 × 4.5 = 8.03 °C.</div>

</div>

</div>

<!--
**Say:** the hat on â and b̂ marks the fitted values. The line with the smallest sum of squared misses is the least-squares line. From here the slope is given in °C per decade.
**If asked:** the same numbers follow without steps, from both partial derivatives set to 0: â = 8.682 ÷ 82.5 = 0.105 and b̂ = 8.033 − 0.105 × 4.5 = 7.56 (For the Curious).
(~1.5 min)
-->

---
hideInToc: true
---

# The Largest Step Size, on Four Values and on the **Line**

<QuickCheck>
<template #task>

Why must η stay below 0.25 on four values but 0.0034 on the line?

</template>
<template #answer>

Across its valley the line's S curves 73 times more sharply.

</template>
</QuickCheck>

<!--
**Skip if late.**
**Say:** 0.25 ÷ 0.003423 = 73 (0.0034 is rounded): across its valley the line's S curves 73 times more sharply than S of the four values, and the sharpest direction caps the step.
**If asked:** the curvatures of the valley solve λ² − 590 λ + 3300 = 0, from 2Σx² = 570, 2Σx = 90 and 2N = 20: 584 across it, 5.6 along it. Steps settle below 2 ÷ 584 = 0.0034, as below 2 ÷ 8 = 0.25 on four values.
(~1 min)
-->

---
hideInToc: true
class: cern
---

# Minuit, a Minimiser Written at **CERN**

<div class="card card-primary pad-compact table-compact mt-md">

| From (0, 8) | Steps or calls | Sums over the ten years |
|--|--|--|
| Gradient descent, η = 0.003 | 291 steps, two partial derivatives each | 582 |
| Minuit (MIGRAD) | 32 calls of S | 32 |

</div>

<div class="note-text mt-sm">root.cern/doc/master/Minuit2Page.html and scikit-hep.org/iminuit</div>

<!--
**Prepared:** the two addresses open in tabs.
**Say:** a minimiser is a program that searches for the lowest point of a function such as S. Minuit was written at CERN by F. James and M. Roos (1975); it is used as Minuit2 in ROOT, CERN's data-analysis software, and as iminuit in Python. From values of S alone it estimates both partial derivatives and how they change, so its steps fit the valley in both directions.
**If asked:** the 32 calls include those that estimate the derivatives; HESSE, which computes the ±, adds 10; the count depends on the version. Paper: Comput. Phys. Commun. 10 (1975) 343.
(~2 min)
-->

---
hideInToc: true
---

# A Machine's Fit of the Yearly **Means**

<MachineCheck
  asked="Is Vilnius getting warmer? Fit the yearly means."
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes"
  hand="+0.55 ± 0.11 °C per decade, 1991–2024 (34 years)"
  machine="+0.054 ± 0.040 °C per decade, 1881–2024 (134 years); the ± a 95% interval"
/>

<!--
**Prepared:** the prompt rerun on the room's chat tools before the lecture; replace the machine row if the answer differs.
**Say:** the question as a student types it, with the file, in three new sessions. All three chose every complete year from 1881 without being asked: +0.054 °C per decade, ten times smaller than since 1991; two printed a 95% interval as the ±. One standard error is how far a fitted number typically lies from the true one; a 95% interval reaches about two of them to each side.
**Ask:** which number answers "is Vilnius getting warmer"? (Not this one alone: it depends on the start year the machine chose and on which ± it printed.)
**If asked:** the third session, a smaller model, gave the slope per century with one standard error.
(~3.5 min)
-->

---
hideInToc: true
---

# The Machine's Slope Checked by **Hand**

<MachineCheck part="check"
  verify="the same years by hand give +0.054 °C per decade, as the machine did"
  validate="the start year, chosen by the machine; its ±, two standard errors; the line, with 12 years in a row above it">

| Start | By hand (°C per decade) | Longest run on one side |
|--|--|--|
| 2015 | +1.05 ± 0.80 | 3 years |
| 1991 | +0.55 ± 0.11 | 5 years |
| 1961 | +0.393 ± 0.057 | 7 years |
| 1881 | +0.054 ± 0.020 | 12 years |

</MachineCheck>


<!--
**Say:** the machine's +0.054 ± 0.040 is the 1881 row: right for the years it took, but it chose the years itself, and its ± is two standard errors (a 95% interval). A run is years in a row on one side of the line; its line has twelve, 2013 to 2024.
**If asked:** in 10, 34, 64 and 134 fair coin tosses the longest run is typically 3, 5, 6 and 7; a run of 12 in 134 comes in 3% of cases.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# The Uncertainty of the **Slope**

From how fast S rises around its lowest point.

<!--
**Say:** first the ± of the mean of the ten years, then the same steps for the slope.
(~0.5 min)
-->

---
hideInToc: true
---

# The Mean of the Ten Years and Its Standard **Error**

<FormulaSteps steps="
  s^2 = \frac{\sum (y_i − 8.033)^2}{N − 1} = \frac{5.103}{9} = 0.567
  s = \sqrt{0.567} = 0.753 °C
  \frac{s}{\sqrt{N}} = \frac{0.753}{\sqrt{10}} = 0.238 °C
  \text{mean} : \; 8.03 ± 0.24 °C
" />

<div class="note-text mt-md">s is the spread of the years. The mean of ten is √10 times better known.</div>

<!--
**Say:** the standard deviation with N − 1 is the spread, s; the standard error of the mean is s ÷ √N.
**If asked:** neighbouring years are treated as independent, so the squares of their ± add: the sum of ten is off by √10 × 0.753 = 2.38 °C, the mean by a tenth of it, 0.238 °C.
**If asked:** why N − 1: about the true centre S averages 10σ². About the mean it is lower by 10 times the squared miss of the mean, on average 10 × σ² ÷ 10 = σ², and 9σ² is left.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# An Error Bar Is the Point ± **σ<sub>i</sub>**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_error_bars.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| 2015 | 8.21 ± 0.75 °C: 7.46 to 8.97 |
| bars reaching 8.03 | 6 of 10 |

</div>

<div class="note-text mt-sm">σ<sub>i</sub>, one year's spread, is used as its ±. Here it is s = 0.753 °C.</div>

</div>

</div>

<!--
**Say:** the bar shows how much the weather makes years differ; the thermometer adds little, since a year's mean of 355 days is known far better than 0.75 °C. About two bars in three reach the mean, 8.03 °C; 2016, 2017, 2021 and 2024 do not.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# A Miss Counted in Error Bars: the **Pull**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_error_bars_2024.svg">

<div>

<FormulaSteps steps="
  z_i = \frac{d_i}{\sigma_i}
  z_{2024} = \frac{9.323 − 8.033}{0.753}
  = 1.71
" />

<div class="note-text mt-md">z counts a miss in uncertainties. It is called the pull.</div>

</div>

</div>

<!--
**Say:** 2024 lies 1.29 °C above the mean, which is 1.71 error bars.
(~2 min)
-->

---
hideInToc: true
---

# χ², the Sum of the Squared **Pulls**

<FormulaSteps steps="
  \chi^2 = \sum z_i^2
  = 9.00
  = \frac{S}{\sigma_i^2} = \frac{5.103}{0.567}
" />

<div class="note-text mt-md">χ² is 9.00 = N − 1 because σ<sub>i</sub> came from these ten values.</div>

<!--
**Say:** χ², read "chi squared": the squared pulls added; one error bar away adds 1, two add 4. 2024 alone adds 2.94, its pull of 1.71 squared.
**If asked:** year by year 0.06, 1.02, 1.14, 0.02, 0.59, 0.78, 1.71, 0.42, 0.32, 2.94; χ² is S divided by one number, so it has the same minimum.
(~2.5 min)
-->

---
hideInToc: true
---

# χ² Around the **Mean**

<FormulaSteps steps="
  S(\mu) = 5.103 + 10 (\mu − 8.033)^2
  \chi^2(\mu) = \frac{S(\mu)}{0.753^2} = 9.00 + \frac{10 (\mu − 8.033)^2}{0.753^2}
  = 9.00 + \frac{(\mu − 8.033)^2}{0.238^2}
  \mu = 8.033 + 0.238 : \quad 9.00 + 1^2 = 10.00
" />

<div class="note-text mt-md">0.753 ÷ √10 = 0.238 °C is the standard error of the mean.</div>

<!--
**Say:** S rises from its lowest value by N times the distance squared, here N = 10. Divide by the squared error bar: the 10 goes under the square as √10, and what stands there is the standard error. So the distance is counted in standard errors, and its square is the rise.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# One Standard Error of the Mean Raises χ² by **1**

<div class="note-text">At 0, 1 and 2 standard errors from 8.03 °C, χ² is 9.00, 10.00 and 13.00.</div>

<SlopeChi2 src="p10_yearly_means" param="mean" :sigma-i="0.7530" class="fig-fill mt-sm" />

<!--
**Do:** "best": χ² = 9.00.
**Do:** "±1": 7.79 and 8.27, χ² = 10.00 at both.
**Do:** "±2": χ² = 13.00.
**Say:** one standard error, 0.24 °C, raises χ² by 1; two raise it by 2² = 4. That is the ± of the mean.
(~3 min)
-->

---
hideInToc: true
---

# χ² One and Two Standard Errors **Away**

<QuickCheck>
<template #task>

A fit's lowest χ² is 20.0. What is χ² one and two standard errors away?

</template>
<template #answer>

21.0, and $20.0 + 2^2 = 24.0$.

</template>
</QuickCheck>

<!--
**Skip if late.**
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Spread of the Ten Years About the **Line**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_pulls.svg">

<div>

<FormulaSteps steps="
  \sigma_i^2 = S / (N − 2)
  = 4.189 / 8 = 0.524
  \sigma_i = \sqrt{0.524}
  = 0.724 °C
" />

<div class="note-text mt-md">N − 2, as a and b were fitted. The line's χ² is 8.00, the flat line's 9.74.</div>

</div>

</div>

<!--
**Say:** ten values less two fitted numbers: 8 degrees of freedom; σᵢ = √(4.189 ÷ 8) = 0.724 °C. χ²: the line 4.189 ÷ 0.524 = 8.00; the flat line through the mean 5.103 ÷ 0.524 = 9.74 (9.00 with its own σᵢ, 0.753).
**Say:** the 8.00 is N − 2 because σᵢ was made from these ten misses. This χ² gives the ±; it cannot test whether a line is the right shape.
**If asked:** the largest pull is 2021, −1.58; 7 of 10 lie inside ±1.
(~2.5 min)
-->

---
hideInToc: true
---

# S as the Slope **Moves**

<FormulaSteps steps="
  d_i = \text{best line’s} \; d_i − (a − 0.1052)(x_i − 4.5)
  S(a) = 4.189 + 82.5 (a − 0.1052)^2
  a = 0 : \quad 4.189 + 82.5 \times 0.10524^2 = 5.103
" />

<div class="note-text mt-md">The line turns about the mean point (4.5, 8.033). $82.5 = \sum (x_i − 4.5)^2$.</div>

<!--
**Say:** for each slope the best b puts the line through the mean point (4.5, 8.033); S rises from 4.189 by 82.5 times the distance from the best slope, squared.
**Say:** check at a = 0, the flat line through the mean: 5.103 (line A at 8 had 5.11). The same form as for the mean, with 82.5 where 10 stood.
**If asked:** a slope larger by one lowers each year's miss by x − 4.5; the doubled products add to 0 because both partial derivatives are 0 at the best line (For the Curious).
(~2.5 min)
-->

---
hideInToc: true
---

# The ± of the Slope from the Rise of **χ²**

<FormulaSteps steps="
  \chi^2(a) = \frac{S(a)}{0.724^2} = 8.00 + \frac{(a − 0.1052)^2}{0.0797^2}
  \sigma_a = \frac{0.724}{\sqrt{82.5}} = 0.0797 °C \; \text{per year}
  a = 0 : \quad 8.00 + 1.32^2 = 9.74
" />

<div class="note-text mt-md">σ<sub>a</sub>, the slope's standard error, is 0.80 °C per decade.</div>

<!--
**Say:** σ_a is the distance at which χ² has risen by 1. The flat line lies 0.1052 ÷ 0.0797 = 1.32 of them away.
**Say:** years far from the middle fix the slope best, so more years make the sum larger and the ± smaller.
**If asked:** the same from the ten values: â = Σ (x − 4.5) y ÷ 82.5. Each y scatters by 0.724 on its own and the squares add, so â scatters by 0.724 × √82.5 ÷ 82.5 = 0.0797.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# χ² Around the Best **Slope**

<div class="note-text">One σ<sub>a</sub> raises χ² by 1. The slope is +1.05 ± 0.80 °C per decade.</div>

<SlopeChi2 src="p10_yearly_means" :x0="2015" class="fig-fill mt-sm" />

<!--
**Do:** "best": +1.05, χ² = 8.00.
**Do:** "−1σₐ", "+1σₐ": +0.26 and +1.85, χ² = 9.00.
**Do:** "no trend": χ² = 8.00 + 1.32² = 9.74.
**Say:** the line tilts about the mean point; one σₐ raises χ² by 1, as for the mean.
**If asked:** Minuit reports a parameter's ± the same way.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Slope of Ten Years and Its **±**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_slope_interval.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| | °C per decade |
|--|--|
| â | +1.05 ± 0.80 |
| 65%: ± 1 | +0.26 to +1.85 |
| 95%: ± 2.31 | −0.78 to +2.89 |

</div>

<div class="note-text mt-sm">Zero lies inside the 95% range.</div>

</div>

</div>

<!--
**Say:** here σᵢ comes from ten points, so 95% needs ± 2.31, not ± 2. Zero is 1.3 standard errors away and inside the 95% range: ten years do not establish the trend, nor exclude one (+2 per decade is inside too).
**Say:** a toy is a sample simulated from a model with a known answer; particle physicists run a fit on many of them before they trust its number. In 1000 simulated decades the true slope lies within ±1 in 629, within ±2.31 in 950.
**If asked:** the curve is Student's t with 8 degrees of freedom: the ± is itself an estimate, so its tails are wider than a Gaussian's.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Slope and Its ± for Every Start **Year**

<div class="note-text">From 2015 the slope is +1.05 ± 0.80 °C per decade, from 1961 +0.393 ± 0.057, from 1881 +0.054 ± 0.020.</div>

<StartYear src="p10_yearly_means" series="all_counted" :first="1881" :presets="[1881, 1961, 1991, 2015]" pulls class="fig-fill mt-sm" />

<!--
**Ask:** before the drag: will the ± grow or shrink with more years? (Shrink: ±0.37 from 2010, ±0.020 from 1881.)
**Do:** "2015", then drag back to 2010: +1.30 ± 0.37.
**Do:** "1961": z, the slope ÷ its ±, is 6.9.
**Do:** "1881": the smallest ±, and the last twelve pulls all above the line.
**Say:** the start year is the analyst's choice and belongs beside the number. Whether a line describes the years is seen in the pulls: from 1881 the last twelve all lie above it.
**If asked:** from 1881, 24 of the 30 years 1961–1990 lie below and all of the last ten above, by 1.17 °C on average; a run of 12 somewhere in 134 fair coin tosses comes in 3% of cases.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Fall of χ² When a Term Is **Added**

<div class="card card-primary pad-compact table-compact mt-sm">

| From | Slope a x added | Bend c x² added | Stays |
|--|--|--|--|
| 2015 | 1.74 | 0.87 | neither |
| 1991 | 23.9 | 3.29 | the slope |
| 1961 | 47.1 | 5.21 | both |
| 1881 | 6.87 | 23.2 | both |

</div>

<div class="note-text mt-sm">A term stays if χ² falls by more than 3.84.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p10_line_and_bend.svg">

<!--
**Say:** a term is one more piece of the formula; c x² bends the line. The fall is (slope ÷ its ±)²: 1.32² = 1.74. A term stays if χ² falls by more than 3.84 = 1.96²; an unneeded term does so 1 time in 20.
**Say:** ten years: neither. From 1991: the slope, no bend. From 1961 the bend stays too, 5.21, just over 3.84; with neighbouring years alike it drops to 3.2–4.2, so this bend is not firm. From 1881 the bend takes off 23: not a straight line.
**If asked:** with σᵢ from the same years the limit is a little higher; every row keeps its answer. From 1881 the slope itself is not firm: with neighbouring years alike its fall of 6.87 drops to 3.9–4.1, and with the 1994 step taken out too, to 1.9–2.1.
(~3.5 min)
-->

---
hideInToc: true
---

# Effects Not Included in the **±**

<div class="card card-primary pad-compact table-compact mt-md">

| What | Size |
|--|--|
| The start year | +0.393 (1961) to +1.30 (2010) |
| Source change, 1994 | a step of 0.25 °C, measured to 1997 |
| Neighbouring years alike | ± up to 1.3 times larger |
| Missing days, 2024 | 9.32 → 9.16 °C |

</div>

<!--
**Say:** the ± comes from the spread of the years alone: a statistical uncertainty. A change in how the value is made shifts every later year: a systematic one; from 1961 the shift, 0.058, is as large as the ±, 0.057.
**Say:** source `r` to 1993, `S` from 1994: the step taken out moves +0.55 to +0.51 from 1991. Neighbouring years alike (r = 0.24; 0 is unrelated, 1 is the same) grow the ± from 1961, 0.057 → 0.073. 2024's missing days filled with their 1991–2020 means: ten years +1.05 → +0.97.
**If asked:** the daily mean less the middle of the maximum and minimum averages −0.21 °C in 1984–1993 and +0.03 °C in 1994–1997, a step of 0.25 unrounded. In 2000–2009 it is −0.54 to −0.25 °C, so the step is not constant. The maximum and minimum change source on the same day, so 0.25 °C is the size of the effect, not a correction.
**If asked:** if the likeness dies away as r, r², r³, the ± grows by √((1 + r) ÷ (1 − r)) = √(1.24 ÷ 0.76) = 1.28.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# **Overfitting**: a Polynomial Through Every Point

<div class="note-text">A polynomial adds powers of x. Degree 8 follows chance, missing a left-out year by 38.7 °C.</div>

<PolyDegree src="p10_yearly_means" :degree="1" :check="2014" leave-out class="fig-fill mt-sm" />

<!--
**Say:** overfitting: so many parameters that the curve follows the chance ups and downs of these years.
**Do:** degree 1: χ² = 8.00, 2014 missed by +0.25 °C.
**Do:** degree 9: χ² = 0, 2014 missed by +124 °C.
**Do:** "one left out", degree 8: 2024 missed by +86 °C (+1.25 at degree 1).
**Say:** χ² falls with every degree; the miss of a left-out year does not. Typically a left-out year is missed by 0.79 °C with a flat line and 0.82 with the line: ten years do not establish the trend.
(~3.5 min)
-->

---
layout: section
hideInToc: true
---

# A Known **Answer**

Verification: the same fit on data whose slope is known, 1.5.

<!--
**Say:** the true slope of Vilnius cannot be looked up. So the same method is tried where the answer is known.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Eight Planets, Distance and **Period**

<DataCard id="nasa-planets" deck="p10" />

<!--
**Say:** NASA's planetary fact sheet: one row per planet, the distance from the Sun and the time of one turn.
(~1 min)
-->

---
hideInToc: true
---

# The Eight Planets from Mercury to **Neptune**

<div class="card card-primary pad-compact table-compact mt-sm">

| Planet | Distance (10⁶ km) | Period (days) |
|--|--|--|
| Mercury | 57.909 | 87.969 |
| Venus | 108.210 | 224.701 |
| Earth | 149.598 | 365.256 |
| Mars | 227.956 | 686.980 |
| Jupiter | 778.479 | 4 332.589 |
| Saturn | 1 432.041 | 10 755.699 |
| Uranus | 2 867.043 | 30 685.400 |
| Neptune | 4 514.953 | 60 189.018 |

</div>

<!--
**Say:** the whole data set is on the slide. Distance is the semimajor axis, the mean distance from the Sun; the period is the sidereal one, a full turn against the stars.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Period Against Distance on Linear and Logarithmic **Axes**

<div class="note-text">On a logarithmic axis each mark is ten times the one below.</div>

<LogAxes src="p10_planets" x="semimajor_axis_1e6km" y="sidereal_period_days" labels="names" x-label="distance (10⁶ km)" y-label="period (days)" :line="true" :fit="true" :descend="true" :eta="0.1" misses class="fig-fill mt-sm" />

<!--
**Do:** linear axes: four planets in the corner.
**Do** (skip if late): "best line": Mercury at −2443 days.
**Do:** both axes to log: the points line up.
**Do:** "slope 1": S = 0.857.
**Ask:** before the descent: is the slope above or below 1? (Above: the descent ends at 1.499.)
**Do:** "descend", six presses: the slope goes 1.34 … 1.499; the misses appear under the plot, the largest 0.45% for Uranus.
**Say:** the update rule of the four yearly means, with the line's slope in μ's place.
(~3 min)
-->

---
hideInToc: true
---

# A Straight Line on Logarithmic Axes Is a Power **Law**

<FormulaSteps steps="
  \text{distance} \times 10 \to \text{period} \times 10^{1.5} = \times 31.6
  \text{Jupiter: distance} \times 5.204 = \times 10^{0.7163}
  \text{period} \times 10^{0.7163 \times 1.5} = \times 10^{1.0745}
  = \times 11.87
" />

<div class="note-text mt-md">The measured ratio is 4332.589 ÷ 365.256 = 11.86. The fitted slope is 1.49902 ± 0.00060.</div>

<!--
**Say:** log₁₀ 5.204 = 0.7163: Jupiter is 0.7163 tenfold steps farther than Earth; the slope turns them into 1.0745 tenfold steps of period. The ± comes from the planets' misses from the line, up to 0.45% (Uranus); the rounding of the table is far smaller. It takes the misses as chance scatter; the table gives no uncertainties to test that. 1.5 lies 1.6 standard errors from the fit: the known answer is found. Kepler's third law: period² grows as distance³; (× 10)³ = 1000 = (× 31.6)². In a power law one quantity grows as a fixed power of the other, here 1.5.
**If asked:** why 1.5: on a circular orbit gravity turns the planet, GMm ÷ r² = 4π²mr ÷ T², so T² = 4π²r³ ÷ (GM) and T grows as r to the power 1.5. With GM = 1.32712 × 10²⁰ m³/s² for the Sun, Earth's distance gives 365.26 days.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Trend of Vilnius, with Its ± and Its Start **Year**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_answer.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| From | °C per decade | z |
|--|--|--|
| 2015 | +1.05 ± 0.80 | 1.3 |
| 1991 | +0.548 ± 0.112 | 4.9 |
| 1961, bend | +0.393 ± 0.057 | 6.9 |
| 1881, bend | +0.054 ± 0.020 | 2.7 |

</div>

<div class="note-text mt-sm">The ± leaves out the start year, the 1994 source change, missing days and neighbouring years alike.</div>

</div>

</div>

<!--
**Say:** yes, Vilnius has warmed: +0.55 ± 0.11 °C per decade since 1991, 4.9 standard errors from zero; a line is enough for these years (the bend's fall, 3.29, is below 3.84). With neighbouring years alike the ± grows from 0.11 to 0.14 and z falls to 4.0: the warming stays.
**Say:** from 1881 a bend stays: there the slope is an average over the years, not the pace of any one of them.
**If asked:** z is the slope ÷ its ± as shown; the 1991 row has one more figure (0.548 ÷ 0.112 = 4.9, as on the plot); from 1881, 0.054 ÷ 0.020 = 2.7 (2.62 unrounded).
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Number | write the sum of squared misses of a guess and step downhill to its lowest point |
| Line | fit a line with two parameters by gradient descent and say what limits the step size |
| Slope | give a fitted slope its ± from a rise of χ² by 1, with its start year and what the ± leaves out |
| Answer | test a fit where the answer is known: a power law as a line on logarithmic axes |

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

# The Ten Yearly Means and the Misses of the Flat **Line**

<div class="card card-primary pad-compact table-compact mt-md">

| Year | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | |
|--|--|--|--|--|--|--|--|--|--|--|--|
| x<sub>i</sub> | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Σ |
| y<sub>i</sub> (°C) | 8.213 | 7.273 | 7.228 | 7.922 | 8.613 | 8.698 | 7.048 | 7.547 | 8.461 | 9.323 | 80.326 |
| d<sub>i</sub> | 0.213 | −0.727 | −0.772 | −0.078 | 0.613 | 0.698 | −0.952 | −0.453 | 0.461 | 1.323 | 0.326 |
| d<sub>i</sub> x<sub>i</sub> | 0 | −0.727 | −1.544 | −0.234 | 2.452 | 3.490 | −5.712 | −3.171 | 3.688 | 11.907 | 10.149 |

</div>

<div class="note-text mt-md">The Σ column gives the partial derivatives: ∂S/∂a = −2 × 10.149 and ∂S/∂b = −2 × 0.326.</div>

---
hideInToc: true
class: demo
---

# χ² of a Trial **Line**

<FitLine src="p10_yearly_means" slope-first :x0="2015" class="fig-fill mt-sm" />

---
hideInToc: true
class: demo
---

# χ² over the Slope a and the Intercept **b**

<Chi2Valley src="p10_yearly_means" class="fig-fill mt-sm" />

---
hideInToc: true
---

# Slope and Intercept from the **Sums**

<FormulaSteps steps="
  \hat{a} = \frac{\sum (x_i − 4.5)(y_i − 8.033)}{\sum (x_i − 4.5)^2}
  = \frac{8.682}{82.5} = 0.1052 °C \; \text{per year}
  \hat{b} = 8.033 − 0.1052 \times 4.5 = 7.559 °C
" />

<div class="note-text mt-md">Setting both partial derivatives to 0 and solving gives these two lines: the line passes through the mean point (4.5, 8.033).</div>

---
hideInToc: true
---

# The Normal **Equations**

<FormulaSteps steps="
  \frac{\partial S}{\partial b} = 0 : \quad \sum y_i = \hat{a} \sum x_i + N \hat{b}
  80.326 = 45 \hat{a} + 10 \hat{b}
  \frac{\partial S}{\partial a} = 0 : \quad \sum x_i y_i = \hat{a} \sum x_i^2 + \hat{b} \sum x_i
  370.149 = 285 \hat{a} + 45 \hat{b}
" />

<div class="note-text mt-md">

Two equations, two unknowns: $\hat{a}$ = 0.1052, $\hat{b}$ = 7.559.

</div>

---
hideInToc: true
---

# S Around Its Lowest Point, in **Letters**

<FormulaSteps class="mt-md" steps="
  y_i − \mu = (y_i − \hat{\mu}) − (\mu − \hat{\mu})
  \sum (y_i − \mu)^2 = \sum (y_i − \hat{\mu})^2 − 2 (\mu − \hat{\mu}) \sum (y_i − \hat{\mu}) + N (\mu − \hat{\mu})^2
  \sum (y_i − \hat{\mu}) = 0 : \quad S(\mu) = S(\hat{\mu}) + N (\mu − \hat{\mu})^2
" />

<div class="note-text mt-sm">

The misses from the mean add to 0. For the slope, with $\hat{d}_i$ the misses of the best line:

</div>

<FormulaSteps class="mt-sm" steps="
  d_i = \hat{d}_i − (a − \hat{a}) (x_i − 4.5)
  \sum d_i^2 = \sum \hat{d}_i^2 − 2 (a − \hat{a}) \sum \hat{d}_i (x_i − 4.5) + (a − \hat{a})^2 \sum (x_i − 4.5)^2
  \sum \hat{d}_i (x_i − 4.5) = 0 : \quad S(a) = S(\hat{a}) + (a − \hat{a})^2 \sum (x_i − 4.5)^2
" />

<div class="note-text mt-sm">

Both partial derivatives are 0 at the best line: $\sum \hat{d}_i x_i = 0$ and $\sum \hat{d}_i = 0$, so $\sum \hat{d}_i (x_i − 4.5) = 0$.

</div>

---
hideInToc: true
class: fill
---

# 1000 Simulated **Decades**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p10_toys.svg">

<div class="card card-primary pad-compact">

Ten values drawn about 7.559 + 0.1052 x with a spread of 0.724 °C, fitted, 1000 times.

Mean slope +1.04, scatter 0.81 °C per decade. The true slope, +1.05, lies within one of a decade's own standard errors in 629 of 1000, within 2.31 in 950.

</div>

</div>

---
hideInToc: true
---

# The Spread of One Year, Estimated Three **Ways**

<div class="card card-primary pad-compact table-compact mt-md">

| Estimate | σ<sub>i</sub> |
|--|--|
| Ten years about their line | 0.72 °C |
| 34 years about their line | 0.64 °C |
| 34 years, differences of neighbours ÷ √2 | 0.55 °C |

</div>

<div class="note-text mt-md">Independent uncertainties add in squares, σ² = σ₁² + σ₂²: a difference of two years scatters by √2 σ<sub>i</sub>.</div>

---
hideInToc: true
---

# Each Step Multiplies the Gap by **1 − 8η**

<FormulaSteps steps="
  \frac{d S}{d \mu} = −2 (32.38 − 4 \mu) = 8 (\mu − 8.095)
  \mu − \eta \frac{d S}{d \mu} − 8.095 = (1 − 8 \eta)(\mu − 8.095)
" />

<div class="card card-primary pad-compact table-compact mt-md">

| η | 0.01 | 0.1 | 0.125 | 0.2 | 0.25 | 0.3 |
|--|--|--|--|--|--|--|
| 1 − 8η | 0.92 | 0.2 | 0 | −0.6 | −1 | −1.4 |
| Steps | creep | settle | one step | zigzag, settle | swing | fly off |

</div>

---
hideInToc: true
class: demo
---

# Gradient Descent with One Year per **Step**

<div class="note-text">Stochastic gradient descent: each step uses one year. 5000 steps end at (0.115, 7.55), S = 4.21. On a logarithmic axis each mark is ten times the one below.</div>

<LineDescent src="p10_yearly_means" mode="one" :eta="0.001" s-axis="log" class="fig-fill mt-sm" />

---
hideInToc: true
---

# The Likelihood of Ten **Years**

<FormulaSteps steps="
  p(y_i) = c \, e^{−z_i^2 / 2}
  p(y_1) \times p(y_2) \times \ldots \times p(y_{10}) = c^{10} \, e^{−\chi^2 / 2}
  −2 \ln (\text{product}) = \chi^2 − 20 \, \ln \, c
" />

<div class="note-text mt-md">If each year scatters as a Gaussian about the line, the product of the ten probabilities, the likelihood, is largest where χ² is smallest. ln: the power of <em>e</em> that gives the number after it.</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Slope | best | 1 standard error away | zero | 2 standard errors away |
|--|--|--|--|--|
| likelihood ÷ its largest value | 1 | 0.607 | 0.418 | 0.135 |

</div>

---
hideInToc: true
---

# One Value Typed **Wrong**

<div class="card card-primary pad-compact mt-md">

2016 typed as 2.273 °C in place of 7.273 °C: the slope of the ten years becomes +3.2 ± 2.0 °C per decade.

</div>

<div class="note-text mt-md">One wrong value moves the slope three-fold and the ± with it; its pull is the first thing to look at.</div>

---
hideInToc: true
---

# The Same Fit on the Summary Table's **Periods**

<div class="card card-primary pad-compact table-compact mt-md">

| Source | Jupiter | Neptune | Slope on log axes |
|--|--|--|--|
| Per-planet pages, sidereal | 4 332.589 | 60 189.018 | 1.49902 ± 0.00060 |
| Summary table | 4 331 | 59 800 | 1.49781 ± 0.00074 |

</div>

<div class="note-text mt-md">The summary table's outer periods are tropical; Kepler's law is about sidereal ones. Its slope lies 3.0 standard errors below 1.5.</div>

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
  question="Values 2, 4 and 9: which μ makes the sum of squared misses smallest?"
  :options="['4, the middle value', '5, the mean', '5.5, halfway between 2 and 9', '9, the largest']"
  :correct="1"
  explanation="The derivative −2 × (15 − 3μ) is zero at μ = 15 ÷ 3 = 5, the mean. S there: 9 + 1 + 16 = 26."
/>

---
hideInToc: true
---

<MCQ
  question="At a guess μ the derivative of S is +3.24. Where does the next step of gradient descent go?"
  :options="['To a larger μ', 'To a smaller μ', 'Nowhere: the step is zero', 'It depends on the sign of μ']"
  :correct="1"
  explanation="The update subtracts η times the derivative: a positive derivative moves μ down, against the slope."
/>

---
hideInToc: true
---

<MCQ
  question="The step size is above the largest one that settles. What do the steps do?"
  :options="['They settle more slowly', 'They stop after one step', 'Each overshoots further: they grow', 'They settle on another minimum']"
  :correct="2"
  explanation="Each step multiplies the gap by 1 − 8η here; beyond the limit that factor is below −1, so the gap grows and changes sign every step."
/>

---
hideInToc: true
---

<MCQ
  question="A point lies 1.5 °C above the line, with σᵢ = 0.75 °C. What does it add to χ²?"
  :options="['1.5', '2', '2.25', '4']"
  :correct="3"
  explanation="Its pull is 1.5 ÷ 0.75 = 2; its square, 4, is what it adds to χ²."
/>

---
hideInToc: true
---

<MCQ
  question="χ² is 8.0 at a slope of 1.05 and 9.0 at 0.25 and at 1.85. What is the slope's ±?"
  :options="['0.80', '1.0', '1.60', '8.0']"
  :correct="0"
  explanation="One standard error raises χ² by 1: 1.85 − 1.05 = 1.05 − 0.25 = 0.80."
/>

---
hideInToc: true
---

<MCQ
  question="A straight line of slope 2 on logarithmic axes. When x grows ten-fold, y grows:"
  :options="['× 2', '× 20', '× 100', '× 1000']"
  :correct="2"
  explanation="Slope 2 on log axes: one tenfold step of x gives two tenfold steps of y, 10² = 100."
/>
