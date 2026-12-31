---
layout: cover
title: "Fitting by Gradient Descent"
aims: [tool-agnosticism, reproducibility]
---

<!--
**Say:** today one question about one station: whether Vilnius has warmed, by how much, and how sure the number is. A fit answers it, and we build the fit by hand before any library does it.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# All models are wrong but some are **useful**.

George E. P. Box, *Robustness in the Strategy of Scientific Model Building* (1979)

<!--
**Say:** a model is a formula with numbers left open; the data choose them. No model is the truth, but a good one answers the question.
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

# The Vilnius Slope Depends on the Start **Year**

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
**Ask:** is Vilnius warming, by how much, and how sure is the number?
**Say:** three windows of the same record, three slopes, three sizes of ±. By the end of today each of these numbers is made by hand, with its ±.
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
**Say:** 2024 has 355 daily means; their sum is 33 095 tenths of a degree. Nine years of the record have fewer than 360 days: 1941 has 212 and is not counted; 2025, 236 days to 24 August, is not counted either.
**If asked:** 2024 lacks 11 days, most of them in the cold season; how much that moves the year comes later.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# One **Number**

One number fitted to four yearly means.

<!--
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

<div class="note-text mt-md">The model is one number, μ, for all four years. Is it 8 or 8.5 °C?</div>

<!--
**Ask:** hands up for 8, hands up for 8.5. Why?
**Say:** a model is a formula with numbers left open, its parameters; the data set them. Here the model is one number, μ, read "mu": the centre of the four values.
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
**Say:** the four misses add to +0.38 °C.
**Say:** read "d i equals y i minus mu". For the guess 8: −0.95, −0.45, +0.46, +1.32. Two years lie below the line, two above.
**Ask:** which year does 8 °C miss most?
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
**Say:** the sizes, signs dropped, add to 3.18 °C anywhere from 7.55 to 8.46.
**Do:** stage 1, the misses: press "8.5": only 2024 stays above; back to "8". Click: the squares. Click: the curve; "8": 3.06; "8.5": 3.68; "the mean": 3.02. Then "sizes": 7.55, 8, 8.46: 3.18 each time; back to "squares".
**Say:** a plain sum lets a miss above cancel a miss below. The sizes do not cancel either, but every μ between the two middle values gives the same sum: no single best guess. The squares have one lowest point, the minimum of S, and a slope at every μ that tells which way it lies.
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
**Do:** h = 1: +3.24; then 0.1, 0.01, 0.001: −0.36, −0.72, −0.756. Then drag the point: right of 8.095 the slope is positive, at 8.095 it is 0.
**Say:** as h shrinks the secant turns onto the tangent. The derivative is the slope of the curve at one point: how much S changes per unit of μ.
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

$\hat{\mu}$, read “mu hat”, is the value the data choose. For any N it is the mean.

</div>

<!--
**Say:** at the lowest point the slope is 0. Setting it to 0 and solving gives the mean, μ̂ = Σ y_i ÷ N: the mean is the number with the smallest sum of squared misses, for any data. Ten years: 80.326 ÷ 10 = 8.03 °C.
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
**Say:** S is its lowest value plus N times the distance from the mean, squared. The more values, the faster S rises. This form comes back when the mean gets its ±. Checked at 7.55: 3.0229 + 4 × 0.545² = 4.2110; at 8.5: 3.0229 + 4 × 0.405² = 3.6790, the values of S.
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
**Do:** two students hold a rope of about 5 m at shoulder height so that it sags to knee height; tape marks the floor under the lowest point. Round 1: the blindfolded volunteer keeps a hand on the rope and takes one fixed pace per call: they end stepping back and forth across the tape; stop after four calls. Round 2: a long step where it is steep, a short one where it is flat.
**Ask:** before round 2: will it settle?
**Say:** expected in round 2: within a hand's width of the tape in about 5 calls (2 m, 1 m, 0.5 m, 0.25 m, 0.12 m if each step halves the gap).
(~5 min)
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
**Say:** the rope in one line: the slope says which way, η says how far. The slope at 5 is −2 × (32.38 − 4 × 5) = −24.76; the step is against it, by a tenth of it: μ moves up to 7.476. The new value replaces the old.
**If asked:** η is chosen by hand; machine learning calls it the learning rate and S the loss.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Step Size **η**

<div class="note-text">At η = 0.1 the steps settle, at 0.25 they swing, at 0.3 they fly off.</div>

<DescentSteps src="p10_yearly_means" :eta="0.1" :start="5" class="fig-fill mt-sm" />

<!--
**Say:** at 0.25 the steps swing between 5 and 11.19.
**Do:** η = 0.1, five steps: 7.476, 7.971, 8.070, 8.090, 8.094. Then 0.2: zigzags and settles (9.95, 6.98, 8.76); 0.25: swings between 5 and 11.19; 0.3: flies off; 0.01: creeps.
**Ask:** before 0.25 and before 0.3 only: settle, swing or fly off?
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
**Say:** every number of the fit comes from the ten values as printed (all ten: For the Curious, "The Ten Yearly Means and the Misses of the Flat Line"). 2021 is the coldest, 2024 the warmest. The mean: 80.326 ÷ 10 = 8.03 °C.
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
**Say:** a rate is difference ÷ time: the means of the first and last five years give (8.215 − 7.850) ÷ 5 = 0.073 °C per year. Two picked years give any answer: 2020 to 2021 is −1.65 °C in one year. A line uses all ten. 2024 was measured at 9.323: this trial line misses it by +0.923. From here, "slope" means a.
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
**Say:** S is 5.11 for line A and 6.28 for line B.
**Ask:** line A is flat at 8 (a = 0, b = 8), line B rises 0.2 °C a year from 7.5: which has the smaller S?
**Do:** "line B": S = 6.28; click 2021: it misses by −1.65 °C, and that one square is 2.73 of the 6.28. "line A": 5.11. Then a nudge with b held at 8: the a slider one step to 0.001: S 5.1133 → 5.0933, a change of −20.0 per unit of a. Drag a on: the lowest S of this cut is at a = 0.036, S = 4.75.
**If asked:** the change ÷ h comes closer to −20.30 as the nudge shrinks; it differs from it by 285 h.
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

<div class="note-text mt-md">∂, read “partial”, is the change of S when one parameter moves and the other is held.</div>

<!--
**Say:** the two together are the gradient of S.
**Say:** the misses are those of the flat line at 8, summed over the ten years (year by year in "For the Curious"). 2024 alone gives 11.907 of the 10.149; the other nine together give −1.758. The nudge on the demo gave −20.0.
**If asked:** b nudged by 0.001 gives −0.642 = −0.652 + 10 × 0.001.
(~2.5 min)
-->

---
hideInToc: true
---

# The First Step of the Line, in **Numbers**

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
**Say:** the first step lowers S from 5.11 to 4.94.
**Ask:** before the first click: from (0, 8), with S = 5.11, which way is downhill? The arrow has 20.30 along a and 0.65 along b; the lowest point is at (0.105, 7.56), S = 4.19.
**Say:** close contours: S changes fast. η = 0.003, a in °C per year. The update rule, once for each parameter, each with its own partial derivative. The step goes mostly along a, because S changes much faster that way.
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
**Do:** steps 0: the arrow at (0, 8) lies along a; "above": the contour map, the start on the contour 5.11. Steps 1, 2, 3: a goes 0.061, 0.017, 0.052 °C per year, back and forth across the valley, and the line tilts up, back, up. Play: the zigzag, then the creep to (0.105, 7.56); the line settles on the dashed one, a within 0.0005 of the end after 291 steps. η = 0.0035: wider each step; 0.004: flies off at step 6. The start on the valley floor (−0.05, 8.55): no zigzag.
**Say:** the steep direction sets how large η may be, the flat one how many steps it takes. S: 5.11 at the start, 4.19 at the bottom.
**If asked:** from above the arrow is not at a right angle to the contour, because a and b have different scales on the axes.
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
**Say:** â and b̂ wear the hat: chosen by the data. The line with the smallest sum of squared misses is the least-squares line. From here the slope is given in °C per decade.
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

The steep direction across the valley.

</template>
</QuickCheck>

<!--
**Say:** 0.25 ÷ 0.0034 = 73: across its valley the line's S curves 73 times more sharply than S of the four values, and the sharpest direction caps the step.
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
**Say:** Minuit was written at CERN by F. James and M. Roos (Comput. Phys. Commun. 10 (1975) 343) and is used today as Minuit2 inside ROOT and from Python as iminuit. From values of S alone it estimates both slopes and how they change, so its steps have the right length in both directions of the valley at once.
**If asked:** the 32 calls include the ones from which it estimates the derivatives; HESSE, which computes the ±, adds 10. The count depends on the version.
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
**Say:** the question as a student types it, with the file, in three new sessions. All three ran code and chose every complete year from 1881 without being asked: +0.054 °C per decade, ten times smaller than the slope since 1991. Two, of one model, printed a 95% interval as the ±; the third, a smaller model, gave the slope per century with one standard error.
**Ask:** which number answers "is Vilnius getting warmer"?
(~3.5 min)
-->

---
hideInToc: true
---

# The Check: the Slope, Its Start Year, Its **±**

<MachineCheck part="check"
  verify="the same years by hand give +0.054 °C per decade, as the machine did"
  validate="which start year? A ± of one standard error or two? Is a line right with 12 years in a row above it?">

| Start | By hand (°C per decade) | Longest run on one side |
|--|--|--|
| 2015 | +1.05 ± 0.80 | 3 years |
| 1991 | +0.55 ± 0.11 | 5 years |
| 1961 | +0.393 ± 0.057 | 7 years |
| 1881 | +0.054 ± 0.020 | 12 years |

</MachineCheck>


<!--
**Say:** the machine's +0.054 ± 0.040 is the 1881 row. At CERN, before a fit's number is trusted, the same fit is run on 1000 simulated samples with a known slope (toys).
**Say:** the machine's slope is right for the years it took, but it chose the years itself, and its ± is two standard errors, not one (a 95% interval). A run: years one after another on the same side of the line. The machine's line has twelve, 2013 to 2024. Where a ± comes from is the next part.
**Say:** a toy is a simulated sample: data drawn by the computer from a model with a known answer.
**If asked:** half of all sequences of fair coin tosses reach a run of 3, 5, 6 and 7 for these numbers of years; 12 in 134 comes in 3% of them.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# The Uncertainty of the **Slope**

From how fast S rises around its lowest point.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# The Ten Yearly Means: Mean, Spread, Standard **Error**

<FormulaSteps steps="
  s^2 = \frac{\sum (y_i − 8.033)^2}{N − 1} = \frac{5.103}{9} = 0.567
  s = \sqrt{0.567} = 0.753 °C
  \frac{s}{\sqrt{N}} = \frac{0.753}{\sqrt{10}} = 0.238 °C
  \text{mean} : \; 8.03 ± 0.24 °C
" />

<div class="note-text mt-md">s is the spread of the years. The mean of ten is √10 times better known.</div>

<!--
**Say:** the standard deviation with N − 1, then the standard error of the mean.
**If asked:** neighbouring years are treated as independent.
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

<div class="note-text mt-sm">σ<sub>i</sub>, one year's scatter, is used as its ±. Here it is s = 0.753 °C.</div>

</div>

</div>

<!--
**Say:** the bar is weather from year to year, not a doubt about the thermometer: a year's mean of 355 days is known far better than 0.75 °C. About two bars in three reach the right value; 2016, 2017, 2021 and 2024 do not.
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

# χ²: the Squared Pulls, **Added**

<FormulaSteps steps="
  \chi^2 = \sum z_i^2
  = 9.00
  = \frac{S}{\sigma_i^2} = \frac{5.103}{0.567}
" />

<div class="note-text mt-md">χ² is 9.00 = N − 1 because σ<sub>i</sub> came from these ten values.</div>

<!--
**Say:** 2024 alone adds 2.94, its pull of 1.71 squared.
**Say:** χ², read "chi squared": the squared pulls added. One error bar away adds 1, two add 4. Year by year: 0.06, 1.02, 1.14, 0.02, 0.59, 0.78, 1.71, 0.42, 0.32, 2.94. S divided by one number: the same minimum as S.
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
**Do:** "best": 9.00. "±1": 7.79 and 8.27, 9.00 + 1.00² = 10.00 both times. "±2": 9.00 + 2.00² = 13.00.
**Say:** Δ, "delta": change in. One standard error is 0.24 °C. The ± of the mean is where χ² has risen by 1; two of them raise it by 2² = 4.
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
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Scatter of the Ten Years About the **Line**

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
**Say:** with σ_i = 0.724: the line 4.189 ÷ 0.524 = 8.00, the flat line 5.103 ÷ 0.524 = 9.74. The largest pull is 2021, −1.58; 7 of 10 lie inside ± 1. The flat line had χ² = 9.00 with its own σᵢ, 0.753; with the line's 0.724 it has 9.74. Ten values less two fitted numbers: 8 degrees of freedom.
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
**Say:** for every slope the best b is the one whose misses add to 0, so the line always passes the mean point. A slope larger by one unit lowers the miss of a year by that year's distance from the middle, x − 4.5. Squared and added, the squares give 4.189 and 82.5 (a − 0.1052)²; the doubled products add to 0, as they did for the mean.
**Say:** check at a = 0, the flat line: 5.103, its S. The same form as for the mean, with 82.5 where 10 stood.
**If asked:** why the products add to 0: both partial derivatives are 0 at the best line; the algebra is in "For the Curious".
(~1.5 min)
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
**Say:** years far from the middle hold the line best: more years, a larger sum, a smaller ±.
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
**Say:** one σ<sub>a</sub> takes χ² from 8.00 to 9.00.
**Do:** "best": +1.05, χ² = 8.00. Drag to each side: the line tilts around the mean point. "−1σₐ", "+1σₐ": +0.26 and +1.85, χ² = 9.00. "no trend": 8.00 + 1.32² = 9.74.
**Say:** the intercept follows the slope; χ² rises by 1 one standard error away, as it did for the mean.
**If asked:** Minuit reports a parameter's ± the same way: where χ² has risen by 1.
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
**Say:** with many points ± 1 covers 68%, ± 2 covers 95%; here σ_i comes from ten points, so 95% needs ± 2.31. Zero is 1.05 ÷ 0.80 = 1.3 standard errors away. 1000 simulated decades: the true slope within ± 1 in 629, within ± 2.31 in 950. Ten years do not establish the trend: zero lies inside the 95% range. They do not exclude one either: +2 per decade is inside as well.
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
**Ask:** before the drag: will the ± grow or shrink with more years?
**Do:** "2015", drag back to 2010 (+1.30 ± 0.37), "1961" (z = 6.9), then "1881": the ± is the smallest, and the last twelve pulls lie on one side.
**Say:** the start year is a choice of the analyst and belongs beside the number. A small ± does not say that a line describes the years: the pulls under it say that. From 1881: 24 of the 30 years 1961–1990 below, all of the last ten above, on average by 1.17 °C.
**If asked:** a run of 12 on one side somewhere in 134 fair coin tosses: 3% of cases; ten years named before looking: 2 × 0.5¹⁰ = 0.2%.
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
**Say:** an unneeded term falls by that much 1 time in 20.
**Say:** the fall is (number ÷ its ±)²: 1.32² = 1.74. One rule for both rows: a term stays if χ² falls by more than 3.84 = 1.96²; an unneeded one takes off 1 on average, and passes 3.84 in 1 case of 20. Ten years: neither; they do not establish the trend. From 1991: the slope, no bend: a line is enough. From 1961 the bend stays too, 5.21: its slope runs from −0.1 °C per decade in 1961 to +0.9 in 2024, and the line's +0.39 is the average. From 1881 the bend takes off 23: not a straight line.
**If asked:** with σᵢ from the same ten points the 1-in-20 fall is 2.31² = 5.3; 3.84 is its value for many points (4.15 for 34 years, 4.0 for 64). Every row keeps its answer.
**If asked:** the 1994 change of source taken out, the bend from 1991 gives 4.4; neighbouring years alike (the next slide) bring that to 2.8 to 3.6, below the limit. From 1961 the same allowance turns 5.2 into 3.2 to 4.2: the record does not settle that bend, and the answer from 1991 does not use it.
(~2.5 min)
-->

---
hideInToc: true
---

# What the ± Does Not **Cover**

<div class="card card-primary pad-compact table-compact mt-md">

| What | Size |
|--|--|
| The start year | +0.393 from 1961, +1.30 from 2010 |
| Source change, 1994 | a step of 0.25 °C |
| Neighbouring years alike | ± up to 1.3 times larger |
| Missing days, 2024 | 9.32 → 9.16 °C |

</div>

<!--
**Say:** the daily mean comes from source `r` to 1993 and `S` from 1994; the step taken out: +0.55 → +0.51 from 1991, +0.393 → +0.336 from 1961. Neighbouring years: a year's miss and the next have correlation r = 0.24 (0 unrelated, 1 the same); the ± from 1961 grows 0.057 → 0.073, z 6.9 → 5.4. Missing days: 2024 has 355 of 366, filled with their 1991–2020 means; ten years +1.05 → +0.97.
**Say:** the ± comes from the scatter alone: a statistical uncertainty. A change in how the value is made shifts every later year: a systematic one. From 1961 the shift, 0.058, is as large as the ±, 0.057.
**If asked:** the daily maximum and minimum change their source on the same day, so 0.25 °C is the size of the effect, not a correction.
**If asked:** likeness of neighbours: means of 8 misses in a row scatter by 0.29 °C, as independent years would (0.30); means of 4 by 0.56 against 0.42. So 1.3 is the larger estimate.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# **Overfitting**: a Polynomial Through Every Point

<div class="note-text">A polynomial adds powers of x. Degree 8 misses a left-out year by 38.7 °C.</div>

<PolyDegree src="p10_yearly_means" :degree="1" :check="2014" leave-out class="fig-fill mt-sm" />

<!--
**Say:** a left-out year is missed by about 0.79 °C with a flat line and 0.82 with the line.
**Do:** degree 1: χ² = 8.00, 2014 missed by +0.25 °C (measured 7.70). Degree 9: χ² = 0, 2014 missed by +124 °C. Then "one left out", degree 1 and degree 8: 2024 missed by +1.25 and +86.
**Say:** ten parameters for ten points pass through every year and say nothing about a year outside. χ² falls with every degree; the miss of a year left out does not.
**Say:** the typical miss, the root of the mean squared miss of the ten years, each left out once, is 0.79 °C for a flat line and 0.82 for a sloped one: ten years do not establish the trend, the same answer as before.
**If asked:** the largest fall, 3.74 at degree 4, is below 3.84, and one of nine falls that large comes in 39% of cases by chance. From 1991 the line wins over the flat one, 0.67 against 0.85 °C; from 1961, 0.86 against 1.12. A bend gives 0.65 and 0.84: 0.02 °C better than the line in both.
(~3.5 min)
-->

---
layout: section
hideInToc: true
---

# A Known **Answer**

Verification: the same fit on data whose slope is known, 1.5.

<!--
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

# Distance and Period of the Eight **Planets**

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
**Say:** the fit's largest miss is 0.45%, for Uranus.
**Do:** linear: four planets in the corner. "best line": Mercury at −2443 days. Switch both axes to log: the points line up. "slope 1": S = 0.857. "descend", η = 0.1, six presses: 1.34, 1.45, 1.48, 1.494, 1.498, 1.499; the misses appear under the plot, in %.
**Ask:** before the descent: is the slope above or below 1?
**Say:** the update rule of the four yearly means, with the slope of this line in μ's place.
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
**Say:** log₁₀ 5.204 = 0.7163: Jupiter is 0.7163 tenfold steps farther than Earth; the slope turns them into 1.0745 tenfold steps of period. The ± comes from the planets' misses from the line, up to 0.45% (Uranus); the rounding of the table is far smaller. 1.5 lies 1.6 standard errors from the fit: the known answer is found. Kepler's third law: period² grows as distance³; (× 10)³ = 1000 = (× 31.6)². A straight line on logarithmic axes is a power law.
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

<div class="note-text mt-sm">The ± leaves out the start year, the 1994 change of source and the missing days.</div>

</div>

</div>

<!--
**Say:** z is the slope ÷ its ± as shown. The 1991 row carries one more figure, 0.548 ÷ 0.112 = 4.9, as on the plot; from 1881, 0.054 ÷ 0.020 = 2.7 (unrounded 0.0536 ÷ 0.0204 = 2.6).
**Say:** all years run to 2024.
**Say:** yes, Vilnius has warmed: +0.55 ± 0.11 °C per decade since 1991, five standard errors from zero, and a line is enough for these years (the bend's fall of 3.29 is below 3.84); with its start year and what the ± leaves out written beside it.
**Say:** the machine fitted a line from 1881. From 1961 and from 1881 a bend stays: there the slope is the average over the years, not the pace of any one of them.
**Say:** the same valley and the same step fit a peak on a background, where the error bars come from counting, and train a classifier.
**If asked:** "bend": a straight line does not describe those years. Not in the ±: the start year (+0.393 to +1.30); the 1994 source change (−0.04 from 1991, −0.06 from 1961); 2024's missing days filled in: the ten years' slope +1.05 → +0.97 (about −0.09 before rounding), −0.01 on the one from 1991.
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

# χ² over Slope and Intercept: One Lowest **Point**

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

Ten values drawn about 7.559 + 0.1052 x with a scatter of 0.724 °C, fitted, 1000 times.

Mean slope +1.04, scatter 0.81 °C per decade. The true slope, +1.05, lies within one of a decade's own standard errors in 629 of 1000, within 2.31 in 950.

</div>

</div>

---
hideInToc: true
---

# The Scatter of One Year, Estimated Three **Ways**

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

# One Year per **Step**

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
