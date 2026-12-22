---
layout: cover
title: "Machine Learning: from a Threshold to a Language Model"
aims: [tool-agnosticism, reproducibility]
---

<!--
**Say:** one file of simulated collisions, labelled signal or background, and one book. From a single cut to one neuron, then from next-word counts to a language model; every step by hand on numbers of the two files.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# … an electronic computer that [the Navy] expects will be able to walk, talk, see, write, reproduce itself and be **conscious of its existence**.

The New York Times, 8 July 1958, on the Navy's perceptron

<!--
**Say:** the machine of 1958 computed one weighted sum and compared it with zero. The slide "The Score u: a Weighted Sum of Two Columns" builds the same thing on this file.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: ATLAS Higgs Challenge **2014**

<DataCard id="atlas-higgs-328" deck="p14" />

<!--
**Say:** a selection kept some rows and lost others; today the rule that selects is found by the downhill step.
**Say:** the collisions are simulated, so the label of every row is known. `-999.0` means "cannot be computed for this collision", not a failed reading.
**If asked:** `DER_mass_MMC` has a mean of −48.8 GeV with the marks and 121.9 GeV without.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Accuracy of a Classifier and of "Always **Background**"

<div class="note-text">Accuracy: the share of rows a rule labels right. These 100 000 rows were not used to build either rule.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_opening.svg">

<!--
**Ask:** what did the second rule learn, and how can one tell? Hands up: who trusts the second number?
**Say:** both bars are counted on the same 100 000 rows: "always background" is right on 65 975 of them.
For the lecturer: the second rule is the best single cut over the 31 columns, found on the training rows; the deck answers it on the slide "What the Classifier at 100% Learned".
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# Classifying by a **Cut**

Each row gets one of two labels from its numbers.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Columns of One **Collision**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_collision.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Row `100000` | |
|--|--|
| x₁, the transverse mass | 51.655 GeV |
| x₂, the tau momentum | 32.638 GeV |
| `Label` | s (signal) |

</div>

<div class="note-text mt-sm">Feature: a column given to the rule. Label: the column it has to produce. Classifier: the rule.</div>

</div>

</div>

<!--
**Say:** signal is a Higgs boson decaying to two taus, one seen as an electron or muon, one as hadrons; the background is mostly Z bosons decaying to two taus, top pairs, and W bosons with jets. A W gives a transverse mass up to about 80 GeV.
**Say:** two of the 30 columns carry the lecture; both have a value on every row. The transverse mass is a mass computed from the lepton and the missing momentum; the tau momentum is the tau's momentum across the beam.
(~2 min)
-->

---
hideInToc: true
---

# The Baseline: Always **Background**

<FormulaSteps steps="
  \text{accuracy} = \frac{\text{rows right}}{\text{all rows}}
  = \frac{164\,333}{250\,000}
  = 0.657
" />

<div class="card card-primary pad-compact mt-md">

Always signal: 85 667 ÷ 250 000 = 0.343.

</div>

<div class="note-text mt-md">Baseline: the accuracy of a rule that ignores the features, on the rows the rules are built on.</div>

<!--
**Say:** on the 100 000 other rows the same rule gives 0.660, the first bar of the opening.
**Ask:** a model is right on 70% of the rows. Good?
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Four Counts of the Cut at 30 **GeV**

<div class="fig-fill grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_cut.svg">

<div class="card card-primary pad-compact table-compact">

| | kept | removed | all |
|--|--|--|--|
| signal | 49 488 | 36 179 | 85 667 |
| background | 39 419 | 124 914 | 164 333 |
| all | 88 907 | 161 093 | 250 000 |

</div>

</div>

<div class="note-text mt-sm">Signal if the transverse mass is below 30 GeV: 174 402 rows right, 69.8%.</div>

<!--
**Do:** name the four cells: signal kept, signal lost, false alarms, background rejected.
**Say:** truth in the rows, the decision in the columns. 49 488 + 124 914 = 174 402 right: four points above the baseline.
(~3 min)
-->

---
hideInToc: true
---

# Efficiency, False-Alarm Rate, **Purity**

<FormulaSteps class="mt-md" steps="
  \text{efficiency} = \frac{\text{signal kept}}{\text{all signal}} = \frac{49\,488}{85\,667} = 0.578
  \text{false-alarm rate} = \frac{\text{false alarms}}{\text{all background}} = \frac{39\,419}{164\,333} = 0.240
  \text{purity} = \frac{\text{signal kept}}{\text{all rows kept}} = \frac{49\,488}{88\,907} = 0.557
" />

<div class="note-text mt-md">The ± of a share: √n ÷ N × √(1 − share) = 0.0026 × 0.650. Efficiency: 0.5777 ± 0.0017.</div>

<!--
**Say:** efficiency, also called sensitivity or recall: the share of true signal kept. The table of four counts is also called a confusion matrix. Efficiency and false-alarm rate are read along a row, purity down a column.
**Say:** √n ÷ N is the ± of a small share (small share: the last factor is 1); n cannot exceed N, so a large share scatters less, by √(1 − share). At a share of 0.02 the factor is 0.99.
**If asked:** 50 random blocks of 5000 rows scatter by 0.0115; the expression gives 0.0119, √n ÷ N alone 0.0184 (For the Curious).
(~3 min)
-->

---
hideInToc: true
---

# The Cut Moved to 60 **GeV**

<QuickCheck>
<template #task>

The cut moves from 30 to 60 GeV: the three shares.

</template>
<template #answer>

| Efficiency | False-alarm rate | Purity | Right |
|--|--|--|--|
| 0.578 → 0.857 | 0.240 → 0.491 | 0.557 → 0.476 | 62.8%, below the baseline |

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: demo
---

# The Four Counts at Every **Cut**

<div class="note-text">Most rows right at 28.4 GeV: 174 556, 69.8%.</div>

<ThresholdCounts src="p14_scores" set="mt" :cut="30" :costs="true" class="fig-fill mt-sm" />

<!--
**Do:** drag the cut to 20 GeV: 0.430, 0.168, 0.571, 69.4%; to 40 GeV: 0.695, 0.314, 0.536, 68.9%; to 60 GeV: 0.857, 0.491, 0.476, 62.8%.
**Say:** no cut empties both wrong cells: the two histograms overlap.
(~3 min)
-->

---
hideInToc: true
---

# The Cheapest Cut for Two Costs of a **Miss**

<div class="card card-primary pad-compact table-compact mt-md">

| Cut (GeV) | Signal lost | False alarms | Both cost 1 | A miss costs 5 |
|--|--|--|--|--|
| 20 | 48 849 | 27 611 | 76 460 | 271 856 |
| 30 | 36 179 | 39 419 | **75 598** | 220 314 |
| 40 | 26 136 | 51 603 | 77 739 | 182 283 |
| 60 | 12 222 | 80 761 | 92 983 | 141 871 |
| 70 | 7869 | 100 421 | 108 290 | **139 766** |

</div>

<div class="note-text mt-md">Cost = signal lost × cost of a miss + false alarms × cost of a false alarm. In steps of 0.1 GeV: 28.4 and 66.7 GeV.</div>

<!--
**Say:** with both costs 1 the cheapest cut in steps of 0.1 GeV is 28.4 GeV, cost 75 444; with a miss costing 5 it moves to 66.7 GeV, cost 139 295 (signal lost 9161, false alarms 93 490).
**Do:** on the demo of the four counts at every cut, the two cost sliders move the mark of the cheapest cut to the same places.
**Ask:** which cost is higher for a trigger, which for a claimed discovery?
(~2 min)
-->

---
layout: section
hideInToc: true
---

# One **Neuron**

A weighted sum of two columns, compared with zero.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Score u: a Weighted Sum of Two **Columns**

<FormulaSteps steps="\text{score} = \text{weight} \times \text{mass} + \text{weight} \times \text{momentum} + \text{constant}" />

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_points.svg">

<div>

<FormulaSteps steps="
  x_1 = 10.418
  w_1 x_1 = −0.03 \times 10.418 = −0.313
  w_2 x_2 = 0.04 \times 78.800 = +3.152
  b = −0.9
  u = −0.313 + 3.152 − 0.9 = 1.939
" />

<div class="note-text mt-md">The ringed row: x₁ = 10.418, x₂ = 78.800. Signal if u > 0. The subscript counts columns, not rows.</div>

</div>

</div>

<!--
**Say:** read aloud "x one", "w one": x₁ the transverse mass, x₂ the tau momentum of this row, in GeV; w₁ and w₂ the weights, per GeV; b the bias, the constant term of a line; u the score, with no unit. Here w₁ = −0.03, w₂ = 0.04, b = −0.9.
**Say:** a weighted mean without the division. A unit that computes this and compares it with zero is called a neuron. The left half is 2000 training rows as points, one colour per label.
(~3 min)
-->

---
hideInToc: true
---

# Where the Score Is Zero: a **Line**

<FormulaSteps steps="
  −0.03 x_1 + 0.04 x_2 − 0.9 = 0
  x_2 = 0.75 x_1 + 22.5
  x_1 = 0 : \quad x_2 = 22.5
  x_1 = 100 : \quad x_2 = 97.5
" />

<div class="card card-primary pad-compact mt-md">

w₂ = 0, b = 0.9, w₁ = −0.03: the line stands upright at 30 GeV, the cut of the four counts.

</div>

<!--
**Say:** w₁ and w₂ turn the line, b shifts it. Above the line u > 0: signal.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Boundary for Any w₁, w₂ and **b**

<div class="note-text">Upright at 30 GeV: 174 402 right. With w₁ = −0.03, w₂ = 0.04, b = −0.9: 180 403.</div>

<PerceptronPlayground src="p14_points" :w1="-0.03" :w2="0" :b="0.9" row="100000" class="fig-fill mt-sm" />

<!--
**Do:** it opens on the cut at 30 GeV, 174 402 right, 69.8%; row 100007 is ringed, u = 0.587. Press "by hand" (w₂ to 0.04, b to −0.9): 180 403, 72.2%, and u = −0.313 + 3.152 − 0.9 = 1.939. Click another row.
**Ask:** can any line put the two colours on two sides?
**If asked:** "doubled" (−0.06, 0.08, −1.8): the same line, the same rows right; u of row 100007 doubles to 3.879. "trained" (−0.0257, 0.0201, −0.316): 178 914, 71.6%. "always background": 164 333, 65.7%.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Share of Signal per 10 **GeV**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_share.svg">

<div class="card card-primary pad-compact table-compact">

| x₁ (GeV) | rows | signal | share |
|--|--|--|--|
| 0–10 | 35 419 | 20 747 | 0.59 |
| 10–20 | 29 010 | 16 071 | 0.55 |
| 20–30 | 24 478 | 12 670 | 0.52 |
| 30–40 | 22 227 | 10 043 | 0.45 |
| 40–50 | 21 143 | 7 814 | 0.37 |
| 50–60 | 21 929 | 6 100 | 0.28 |
| 60–70 | 24 013 | 4 353 | 0.18 |
| 70–80 | 25 106 | 2 786 | 0.11 |
| 80–90 | 19 301 | 1 754 | 0.09 |

</div>

</div>

<div class="note-text mt-sm">The cut at 30 GeV calls 30 to 40 GeV background: share 0. The rows say 0.45.</div>

<!--
**Say:** the share per bin is P(signal | 30 to 40 GeV), by counting. The neuron should give a number between 0 and 1 that follows these shares; the next slides build it.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# The Number e Raised to a **Power**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_exp.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| u | −2 | 0 | 2 |
|--|--|--|--|
| e<sup>u</sup> | 0.135 | 1 | 7.39 |

</div>

<FormulaSteps class="mt-md" steps="
  e^{1.939} = 6.95
  e^{−1.939} = \frac{1}{e^{1.939}}
  = \frac{1}{6.95} = 0.144
" />

<div class="note-text mt-md">e = 2.718… A negative power: 1 divided by the positive power.</div>

</div>

</div>

<!--
**Say:** e² is 2.718 × 2.718 = 7.39; the power need not be whole. e to any power is never 0 and never negative.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# From a Step to the **Sigmoid**

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_sigmoid.svg">

<div>

<FormulaSteps steps="
  e^{−1.939} = 0.144
  1 + 0.144 = 1.144
  \frac{1}{1.144} = 0.874
  \text{sigmoid}(u) = \frac{1}{1 + e^{−u}}
" />

<div class="card card-primary pad-compact table-compact mt-md">

| u | −2 | 0 | 2 |
|--|--|--|--|
| 1 + e<sup>−u</sup> | 8.39 | 2 | 1.135 |
| 1 ÷ (1 + e<sup>−u</sup>) | 0.12 | 0.50 | 0.88 |

</div>

<div class="note-text mt-sm">ŷ = sigmoid(u): the probability of signal.</div>

</div>

</div>

<!--
**Say:** ŷ is read "y hat": computed by the model. y is the label: 1 for signal, 0 for background. 1 + e to the −u is never below 1, so ŷ stays between 0 and 1. σ stays the width of a Gaussian, so the function is written as a word.
(~3 min)
-->

---
hideInToc: true
---

# The Score and ŷ of One **Row**

<QuickCheck>
<template #task>

x₁ = 20 GeV, x₂ = 50 GeV, with w₁ = −0.03, w₂ = 0.04, b = −0.9: u, ŷ and the label.

</template>
<template #answer>

| u | e<sup>−u</sup> | ŷ | Label |
|--|--|--|--|
| −0.6 + 2.0 − 0.9 = 0.5 | 0.607 | 1 ÷ 1.607 = 0.62 | signal |

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# ln p: the Power of e That Gives **p**

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_ln.svg">

<div>

<FormulaSteps steps="
  e^{0} = 1 : \quad \ln \, 1 = 0
  e^{−0.693} = 0.5 : \quad \ln \, 0.5 = −0.693
  \ln \, 0.1 = −2.303
  \ln \, 0.01 = −4.605
  \ln \, 0.25 = \ln \, (0.5 \times 0.5)
  = −0.693 − 0.693 = −1.386
" />

<div class="note-text mt-md">The ln of a product is the sum of the ln's. Each factor of 10 lost in p adds −2.30.</div>

</div>

</div>

<!--
**Say:** ln is read "natural log": the power of e that gives the number, the curve of e read from the height back to the power. ln of a number between 0 and 1 is negative; −ln p turns it into a positive number that grows as p falls.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Loss of One Row: −ln **p**

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_loss.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Row | Label | ŷ | p | −ln p |
|--|--|--|--|--|
| `100007` | s | 0.874 | 0.874 | 0.134 |
| `100001` | b | 0.217 | 0.783 | 0.245 |
| `100000` | s | 0.242 | 0.242 | 1.421 |

</div>

<FormulaSteps class="mt-sm" steps="0.874 \times 0.783 \times 0.242 = 0.166" />

<FormulaSteps steps="
  −\ln \, 0.166 = 1.80
  = 0.134 + 0.245 + 1.421
" />

<div class="note-text mt-sm">p: the probability given to the true label. Losses of rows add; the mean over 250 000 rows: 0.567.</div>

</div>

</div>

<!--
**Say:** p is ŷ for a signal row and 1 − ŷ for a background row. The probability that all three labels come out right is the product of the three. The best weights make this product largest; ln turns it into a sum, and the minus turns "largest" into "smallest", which the downhill step can find. Row 100000 is the one the neuron gets wrong: it carries 1.421 of the 1.80.
(~3 min)
-->

---
hideInToc: true
---

# The Loss of a Signal Row with ŷ = **0.1**

<QuickCheck>
<template #task>

ŷ = 0.1: the loss of a signal row, and of a background row.

</template>
<template #answer>

| Row | p | −ln p |
|--|--|--|
| signal | 0.1 | 2.30 |
| background | 0.9 | 0.11 |

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Loss Has a Slope at Every **b**

<div class="note-text">Downhill: a number moves against the slope of the loss, by η times the slope.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_step_loss.svg">

<!--
**Say:** the first eight rows, w₁ = −0.03, w₂ = 0; the line stands at x₁ = b ÷ 0.03. Above: the wrong rows counted, 3 at b = 0.9, flat between jumps; each jump is a row crossing the line. Below: the mean loss, a valley, lowest at b = 0.805.
**Say:** the count changes only when the line crosses a row; between two rows it gives no direction. The loss has a slope everywhere. η, "eta": the step size; ←: becomes.
(~2.5 min)
-->

---
hideInToc: true
---

# The Update: the Miss Times the **Input**

<div class="card card-primary pad-compact table-compact">

| Row `100000`, y = 1 | w₁ | w₂ | b | ŷ | loss |
|--|--|--|--|--|--|
| the cut at 30 GeV | −0.03 | 0 | 0.9 | 0.343 | 1.070 |

</div>

<FormulaSteps class="mt-sm" steps="
  \text{slope} = (1.06644 − 1.06983) \div 0.0001 = −33.9
  (y − \hat{y}) x_1 = (1 − 0.343) \times 51.655 = 33.9
  (y − \hat{y}) x_2 = 0.657 \times 32.638 = 21.4
  w_1 \leftarrow w_1 + \eta (y − \hat{y}) x_1
  = −0.03 + 0.0001 \times 0.657 \times 51.655 = −0.0266
  w_2 \leftarrow 0 + 0.0001 \times 0.657 \times 32.638 = 0.0021
" />

<div class="note-text mt-sm">After the step: ŷ = 0.400, loss 0.916.</div>

<!--
**Say:** w₁ raised by 0.0001 takes the loss from 1.06983 to 1.06644: slope −33.9. The same number from the row: the miss y − ŷ, data minus model, times x₁. For w₂ the nudge gives −21.4, and 0.657 × 32.638 = 21.4. The slope of the loss in a weight is minus the miss times that weight's input; the step goes against it, with η = 0.0001. b moves by η (y − ŷ): 0.9001.
**Say:** why this holds is three rates multiplied (For the Curious).
**If asked:** a straight line fitted by least squares has the same update; it is derived on this row in For the Curious.
(~3 min)
-->

---
hideInToc: true
---

# The Mean Step over Eight **Rows**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| Row | Label | x₁ | y − ŷ | (y − ŷ) x₁ |
|--|--|--|--|--|
| `100000` | s | 51.655 | 0.657 | 33.9 |
| `100001` | b | 68.768 | −0.238 | −16.4 |
| `100002` | b | 162.172 | −0.019 | −3.0 |
| `100003` | b | 81.417 | −0.176 | −14.3 |
| `100004` | b | 16.915 | −0.597 | −10.1 |
| `100005` | b | 13.550 | −0.621 | −8.4 |
| `100006` | s | 28.862 | 0.491 | 14.2 |
| `100007` | s | 10.418 | 0.357 | 3.7 |

</div>

<div>

<FormulaSteps steps="
  \text{sum} = 33.9 − 16.4 − \ldots + 3.7 = −0.4
  \text{mean} = \frac{−0.4}{8} = −0.05
  w_1 \leftarrow −0.03 + 0.0001 \times (−0.05)
  = −0.030005
" />

<div class="note-text mt-md">Signal rows pull w₁ up, background rows down. All 250 000 rows, η = 0.0001: mean loss 0.5759 → 0.5701 after 20 000 passes.</div>

</div>

</div>

<!--
**Say:** the slide before moved the weights for one row. Here the first eight rows start from the same numbers, the cut at 30 GeV (w₁ = −0.03, w₂ = 0, b = 0.9), and each asks for its own step. The mean of the eight is small, because a gain for one row is a loss for another.
**Say:** the same mean for w₂ is −0.12 and for b −0.018. The slope of a mean loss is the mean of the slopes, so this mean step is downhill for all eight rows together.
**Ask:** why is the walk in GeV so slow? The input multiplies the step: x₁ reaches 969 and the input of b is 1, so one η cannot suit both.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Mean Loss, Pass by **Pass**

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_training.svg">

<div>

<FormulaSteps steps="
  x_1 \to \frac{51.655 − 49.240}{35.345} = 0.068
  w_1 = \frac{−0.907}{35.345} = −0.0257
" />

<div class="card card-primary pad-compact table-compact mt-md">

| Trained | rescaled | per GeV |
|--|--|--|
| w₁ | −0.907 | −0.0257 |
| w₂ | 0.451 | 0.0201 |
| b | −0.800 | −0.316 |

</div>

<div class="note-text mt-sm">Rescaled (→): minus the mean, divided by the standard deviation.</div>

</div>

</div>

<div class="note-text mt-sm">One pass: the mean step over the 250 000 training rows. Test rows: in no step.</div>

<!--
**Say:** x₁ has mean 49.240 GeV and standard deviation 35.345 GeV over the training rows; x₂ 38.707 and 22.412. After rescaling both columns have mean 0 and standard deviation 1, so one step size suits all three numbers: η = 0.5. The weights are divided by the standard deviation to read per GeV again.
**Say:** the rows the steps use are the training set; the rows kept apart to measure the result are the test set. The start, 0.693, is −ln 0.5: with all three numbers 0 every row gets ŷ = 0.5. Then 0.663, 0.640, 0.572 after 10 passes, 0.5527 after 100, the same after 1000.
**If asked:** b per GeV: −0.800 + 0.907 × 49.240 ÷ 35.345 − 0.451 × 38.707 ÷ 22.412 = −0.316.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Mean Loss and Rows Right, by Hand and **Trained**

<div class="fig-fill grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_calibration.svg">

<div class="card card-primary pad-compact table-compact">

| | By hand | Trained |
|--|--|--|
| mean loss | 0.567 | 0.553 |
| training rows right | 180 403 | 178 914 |
| test rows right | 72 302 | 71 727 |
| rows with u > 1 | 21 353 | 6949 |
| their mean ŷ | 0.85 | 0.82 |
| their share of signal | 0.66 | 0.63 |

</div>

</div>

<div class="note-text mt-sm">The downhill step lowers the loss, not the count of wrong rows.</div>

<!--
**Say:** by hand: w₁ = −0.03, w₂ = 0.04, b = −0.9. A row counts as right on its side of the line, whether ŷ is 0.51 or 0.99; the loss charges for the number ŷ. The trained neuron gives up 1489 right rows and has the lower loss.
**Say:** the figure: the rows sorted by u into seven groups; across, what the neuron says (the mean ŷ of the group); up, what the rows say (the counted share of signal). On the dashed line the two agree.
**Say:** by hand, 21 353 rows get ŷ of 0.85 on average, and 0.66 of them are signal: too sure. Training lowers the summed loss of these rows by 4775 (mean loss 0.92 → 0.70); on all the others it rises by 1265, so in total it falls by 3510.
**Say:** the trained neuron agrees within 0.05 from u = −3 to 1 (239 159 rows). At the ends it does not: below −3 it says 0.03 and 0.19 are signal; above 2 it says 0.93 and 0.58 are. One line cannot bend (For the Curious).
(~2 min)
-->

---
hideInToc: true
class: fill
---

# One Neuron on All 30 **Columns**

<FormulaSteps steps="
  u = w_1 x_1 + w_2 x_2 + b
  u = w_1 x_1 + w_2 x_2 + \ldots + w_{30} x_{30} + b
" />

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_products.svg">

<div class="card card-primary pad-compact table-compact">

| Of 100 000 test rows | right |
|--|--|
| always background | 65 975 |
| one cut | 69 732 |
| two columns, by hand | 72 302 |
| two columns, trained | 71 727 |
| 30 columns, trained | 75 058 |

</div>

</div>

<div class="note-text mt-sm">Eleven columns hold −999.0. Taken as a number: 75 058. Replaced by the column's mean: 75 096. With three columns that say "marked": 75 202.</div>

<!--
**Say:** 31 numbers, one update for each; the same rescaling and the same step, η = 0.5, 3000 passes. Row 100000: the 30 products add to 0.492, the largest +1.599 (`DER_mass_jet_jet`) and +0.911 (`DER_deltar_tau_lep`); b = −0.911; u = −0.419; ŷ = 0.397: a signal row called background.
**Say:** the ± of 75 058 rows right is √75 058 × √(1 − 0.751) = 137 rows, so the mean in place of the mark changes nothing that can be seen.
**If asked:** the three added columns (no `DER_mass_MMC`, no leading jet, no second jet; 1 or 0): 1216 rows become right and 1072 wrong. Only these rows scatter: +144 ± √2288 = +144 ± 48.
(~2 min)
-->

---
hideInToc: true
---

# A Classifier from One **Prompt**

<MachineCheck
  asked="Train a classifier for signal against background and report the accuracy"
  tool="an assistant that runs Python, the file attached; five new chats"
  date="22 December 2026"
  ran="yes, in all five"
  hand="75.1% of the test rows (one neuron, 30 columns); always background 66.0%"
  machine="84.2% of 450 000 or 550 000 test rows (boosted trees, 30 columns, Weight left out as a leak); always background 65.8–65.9%"
/>

<!--
**Say:** five new chats on 22 December 2026, the file attached. Each ran code: boosted trees (many small cuts added up) on the 30 columns, `Weight` and `KaggleWeight` left out "because they would leak the answer", `-999.0` as missing, the baseline given.
**Say:** what to check is still there: each chose its own test rows (`b` and `v`, or `v` only), so 84.2% and our 75.1% are not on the same rows; three picked a cut on the test rows and reported a score from it.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# What the Column `Weight` **Holds**

<MachineCheck part="check"
  verify="the prompt asked five times: 84.1 to 84.2% each time"
  validate="the baseline on the same rows; only columns a recorded collision has; which rows chose the cut">

<div class="table-compact">

| Column `Weight` | rows | sum of `Weight` |
|--|--|--|
| signal | 279 560 | 692 |
| background | 538 678 | 410 999.8 |
| below 0.01 | every signal row | no background row |

</div>

</MachineCheck>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_weight.svg">

<div class="note-text mt-sm">Sum of <code>Weight</code>: recorded collisions. Logarithmic axis: each mark is ten times the one before.</div>

<!--
**Say:** leakage: an input that exists only because the label is known. A recorded collision has no `Weight`. One cut, `Weight` below 0.01, labels all 818 238 rows right: signal is 34.2% of the rows and 0.17% of the collisions they stand for. Nothing lies between 0.0057 and 0.0195.
**Say:** this is the first logarithmic axis of the deck; its reading is in the caption.
**Say:** all five replies of 22 December 2026 left `Weight` out; the check is what shows whether a reply did. One added column takes the neuron from 75 058 to 95 091 right (the slide "The Scores with and without Weight").
(~2.5 min)
-->

---
hideInToc: true
class: cern
---

# The Kept Rows as Recorded **Collisions**

<div class="card card-primary pad-compact table-compact mt-sm">

| Rule, on the test rows | Signal among kept rows | N<sub>sig</sub> | N<sub>bkg</sub> | Signal among collisions | N<sub>sig</sub> ÷ √N<sub>bkg</sub> |
|--|--|--|--|--|--|
| keep all | 0.340 | 692 | 411 000 | 0.17% | 1.08 |
| x₁ < 30 GeV | 0.553 | 397 | 51 366 | 0.77% | 1.75 |
| 30 columns, ŷ > 0.5 | 0.666 | 342 | 28 889 | 1.2% | 2.01 |

</div>

<FormulaSteps class="mt-md" steps="
  \sqrt{28\,889} = 170
  \frac{N_{\text{sig}}}{\sqrt{N_{\text{bkg}}}} = \frac{342}{170} = 2.01
" />

<div class="note-text mt-md">N: sums of <code>KaggleWeight</code>: <code>Weight</code> scaled so these rows stand for all collisions. √N<sub>bkg</sub>: scatter of the background count (simulated, taken as known).</div>

<div class="note-text mt-sm">opendata.cern.ch/record/328</div>

<!--
**Say:** three rows right in four, and 1 kept collision in 85 is a Higgs boson: the rows of the file are not in the proportion of recorded collisions. `Weight` is how a result is counted; it is never what a rule may read.
**Say:** the background count scatters by its root, 170; the 342 signal collisions are 2.0 times that. No sideband is measured here: the background comes from the simulation and is taken as exact. With a background read off sidebands the root would hold their ± too.
**Say:** N is a sum of the column `KaggleWeight`: the test rows' `Weight` multiplied by one number per label (8.21 signal, 8.14 background), so that these 100 000 rows stand for all 692 and 411 000 collisions. Summed by `Weight` itself, the kept rows give 41.6 and 3547.1.
**If asked:** how exact is it? The 9140 background rows that make 28 889 scatter by √(sum of the squared weights) = 404: these test rows alone do not know the background to 170. A result needs many more simulated rows.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Scores with and without `Weight`

<div class="note-text">30 columns: 75 058 of 100 000 right. With <code>Weight</code>: 95 091; its weight is −11.1, the next largest 0.76.</div>

<ThresholdCounts src="p14_scores" set="neuron30" alt="neuron30_weight" :cut="0.5" class="fig-fill mt-sm" />

<!--
**Do:** cut to 0.41: N_sig ÷ √N_bkg is largest, 2.05, with 74 688 rows right against 75 058 at 0.5: the most rows right is not the best search. Back to 0.5; tick "add `Weight`": the two histograms part; signal lost 646, false alarms 4263. Then N_sig ÷ √N_bkg has no value: a recorded collision has no `Weight` to read.
**If asked:** cut 0.3: efficiency 0.828, false-alarm rate 0.342, ratio 1.93.
**Say:** more passes raise 95 091 further (94 150 after 1000 passes); the test rows hold `Weight` too, so they cannot show the leak.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# Next-Word **Counts**

A classifier with one class for every word.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# From Two Classes to **Many**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **Two classes**

| One collision | |
|--|--|
| signal | 0.874 |
| background | 0.126 |

</div>

<div class="card card-primary pad-compact table-compact">

## **Many classes**

| After "at" (118 times) | |
|--|--|
| the | 45 |
| once | 18 |
| home | 6 |
| other words | 49 |

</div>

</div>

<div class="note-text mt-md">Language model: text in, a share for each possible next word out.</div>

<!--
**Say:** 0.874 is the ŷ of row 100007. With many classes, one share per word; the counts on the right come from the book of the next slide.
(~1.5 min)
-->

---
hideInToc: true
---

# The Data: Faraday's Lectures on a **Candle**

<DataCard id="gutenberg-faraday-candle" deck="p14" />

<!--
**Say:** six lectures Michael Faraday gave to a young audience at the Royal Institution. The rule that makes the words is on the lecture page: lower case, a word is a run of letters. A text has no mark for "unknown": a pair it never holds has the count 0.
(~2 min)
-->

---
hideInToc: true
---

# Words Become **Ids**

<div class="card card-primary pad-compact table-compact mt-md">

| lecture | i | a | candle | the | flame | … | duty |
|--|--|--|--|--|--|--|--|
| 0 | 1 | 2 | 3 | 4 | 5 | … | 2449 |

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| now | that | water | was | produced | by | the | candle |
|--|--|--|--|--|--|--|--|
| 159 | 60 | 309 | 274 | 228 | 19 | 4 | 3 |

</div>

<div class="note-text mt-md">Ids in order of first appearance; 309 − 4 says nothing. Token: a word or a piece of one.</div>

<!--
**Say:** 2450 different words, so 2450 ids. A model reads ids, not letters.
(~1 min)
-->

---
hideInToc: true
---

# Which Word Follows **Which**

<div class="card card-primary pad-compact table-compact">

| Word (count) | Followers |
|--|--|
| carbonic (64) | acid 63, oxide 1 |
| lime (43) | water 31, and 3, which 2 |
| the (2271) | air 137, candle 115, water 94, … 524 different |

</div>

<FormulaSteps class="mt-md" steps="
  \text{share of acid after carbonic} = \frac{\text{count of carbonic acid}}{\text{count of carbonic}}
  = \frac{63}{64}
  = 0.98
" />

<div class="note-text mt-md">Next-word counts: a tally with the word before as the key. 15 303 different pairs.</div>

<!--
**Say:** P(acid | carbonic), by counting: count by key, then divide by the key's count.
**Say:** J. R. Firth, 1957: "You shall know a word by the company it keeps."
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Words That Follow a Chosen **Word**

<div class="note-text">Generating: draw a word from the row of the last word, append it, repeat.</div>

<NextWordCounts src="p14_text" word="of" class="fig-fill mt-sm" />

<!--
**Do:** click "the": air 137, candle 115, water 94, and 516 more. Click the bar of "air": and 37. Press the button "the", then "generate" on "most frequent": "the air and the air and the air …". Switch to "drawn" (the switch draws the line again from the same word): "the acid and by the bladder will do not merely let us and".
**Say:** in the drawn line every pair of neighbouring words occurs in the text; the line as a whole is not a sentence of the text.
**If asked:** "you": see 112, will 94, have 42; "at": the 45, once 18, home 6.
(~3 min)
-->

---
hideInToc: true
class: room
---

# The Room as a Next-Word **Model**

<div class="grid-3 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **1. Read**

The words so far.

</div>

<div class="card card-primary pad-compact">

## **2. Say**

One row of seats, aloud.

</div>

<div class="card card-primary pad-compact">

## **3. Compare**

Text against model.

</div>

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

<v-clicks>

| Words so far | Text | Counted model | Share of the text's word |
|--|--|--|--|
| You ___ | see | see | 112 ÷ 665 = 0.168 |
| … see ___ | how | the | 32 ÷ 263 = 0.122 |
| … how ___ | it | it | 13 ÷ 86 = 0.151 |
| … it ___ | burns | is | 24 ÷ 930 = 0.026 |
| … burns ___ | in | in | 9 ÷ 51 = 0.176 |
| … in ___ | the | the | 205 ÷ 645 = 0.318 |
| … the ___ | air | air | 137 ÷ 2271 = 0.060 |

</v-clicks>

</div>

<div class="note-text mt-sm">Counted model: the text's word at 5 of 7 places.</div>

<!--
**Do:** one click per word. Before each click, one row of seats agrees on the next word and says it aloud; then the text's word and the counted model's appear. Keep the room's score on the board.
**Ask:** after "in the ___": which words did the room use that the counted model cannot see?
**Say:** expected: the room misses "how" and "burns" like the counted model and gets "air"; it uses the words before the last one, which the counted model cannot. After "see" the model's first choice is a tie: the 33, what 33, how 32.
(~5 min)
-->

---
hideInToc: true
---

# One Word of Context Is Not **Enough**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **a piece of ___**

| After | Count | the | wood | potassium | paper |
|--|--|--|--|--|--|
| of | 1156 | 330 | 9 | 7 | 6 |
| piece of | 51 | 0 | 7 | 6 | 5 |

</div>

<div class="card card-primary pad-compact table-compact">

## **Rows of the table**

| Context | Possible | Seen in the text |
|--|--|--|
| 1 word | 2450 | 2450 |
| 2 words | 6.0 × 10⁶ | 15 303 |
| 3 words | 1.5 × 10¹⁰ | 27 102 |

</div>

</div>

<div class="note-text mt-md">Rows needed for three words of context: 1.5 × 10¹⁰. The text has 33 236 words.</div>

<!--
**Say:** with "of" alone the model says "the"; with "piece of" it says "wood". A table of every context cannot be filled; the next part computes the shares from weights instead of looking them up.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# A Language **Model**

The same next-word shares, computed by a network: neurons that feed other neurons.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Softmax: Scores into **Shares**

<div class="card card-primary pad-compact mt-md">

e to the power of each score, divided by the total.

</div>

<div class="card card-primary pad-compact table-compact mt-md">

<v-clicks>

| After "at" | the | once | home | total |
|--|--|--|--|--|
| count | 45 | 18 | 6 | 69 |
| score = ln count | 3.807 | 2.890 | 1.792 | |
| e<sup>score</sup> | 45.0 | 18.0 | 6.00 | 69.0 |
| share | 0.652 | 0.261 | 0.087 | 1 |

</v-clicks>

</div>

<div class="note-text mt-md">e = 2.718…; ln 45 = 3.807: the power of e that gives 45.</div>

<!--
**Say:** scores equal to ln of the counts give the counted shares back. e to any power is positive; the division makes the shares add to 1. Softmax and ln undo each other here. A network does not count: it computes three scores as weighted sums of what came before, and softmax turns them into shares.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Shares at Five **Temperatures**

<div class="note-text">Each chip divides every score by one number before softmax.</div>

<SoftmaxTemperature src="p14_text" prompt="of" :words="['the', 'wood', 'potassium', 'paper']" :scores="[5.799, 2.197, 1.946, 1.792]" :t="1" class="fig-fill mt-sm" />

<!--
**Do:** it opens on 0.652, 0.261, 0.087. Chip 0.5: the 0.849. "draw" (one press draws twenty words): the 17, once 3, home 0. Chip 2: the 0.501, home 0.183.
**If asked:** "draw" at 2: 13, 4, 3; chip 3: 0.445, 0.328, 0.227; chip 0.1: 1.000, and twenty times "the".
(~3 min)
-->

---
hideInToc: true
---

# The Scores Divided by a Temperature **T**

<FormulaSteps steps="
  \frac{\text{score}}{T}
  \frac{3.807}{0.5} = 3.807 + 3.807
  e^{3.807 + 3.807} = 45 \times 45 = 2025
" />

<div class="card card-primary pad-compact table-compact mt-md">

| T | e<sup>score ÷ T</sup> | shares: the, once, home |
|--|--|--|
| 0.5 | 2025, 324, 36 | 0.849, 0.136, 0.015 |
| 1 | 45, 18, 6 | 0.652, 0.261, 0.087 |
| 2 | 6.71, 4.24, 2.45 | 0.501, 0.317, 0.183 |

</div>

<div class="note-text mt-md">T: the temperature. T = 0.5 squares 45, 18 and 6; T = 2 takes their square roots.</div>

<!--
**Say:** a sum of powers is a product, as on the slide of ln: e to (3.807 + 3.807) is 45 × 45. A low T sharpens the shares toward the top word; a high T flattens them.
(~2 min)
-->

---
hideInToc: true
---

# A Temperature Close to **Zero**

<QuickCheck>
<template #task>

T = 0.1. State what the model writes after "at", every time.

</template>
<template #answer>

"the", share 1.000 to three decimals: the scores become 38.07, 28.90, 17.92.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# What Each Earlier Word Says about the Next **Word**

<div class="card card-primary pad-compact table-compact mt-md">

| a piece of ___ | the | wood | potassium | paper | acid |
|--|--|--|--|--|--|
| a (three back) | 0.80 | 0.02 | 0.08 | 0.08 | 0.02 |
| piece (two back) | 0.05 | 0.37 | 0.32 | 0.26 | 0 |
| of (one back) | 0.94 | 0.03 | 0.02 | 0.02 | 0 |

</div>

<div class="note-text mt-md">Each row: counts at that distance in the text, as shares of five words. A model gives all 2450 a share.</div>

<!--
**Say:** "of" alone votes for "the"; "piece" votes for wood, potassium and paper. The counts: after "of" one back 330, 9, 7, 6, 0; "piece" two back 1, 7, 6, 5, 0; "a" three back 41, 1, 4, 4, 1.
**If asked:** the text holds "a piece of" 28 times: potassium 4, paper 3, wood 1; the 7 of 51 belongs to "piece of".
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Attention: a Weighted Mean of the **Rows**

<div class="grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_pair_score.svg">

<div>

<FormulaSteps steps="
  \text{piece} : \; 3 \times 1 + 0 \times 0 = 3
  \text{a} : \; 3 \times 0 + 0 \times 0 = 0
  \frac{e^{3}}{e^{0} + e^{3} + e^{0}} = \frac{20.09}{22.09} = 0.909
  \frac{e^{0}}{22.09} = \frac{1}{22.09} = 0.045
" />

<div class="note-text mt-md">Scores by multiply-and-add, weights by softmax, then a weighted mean. "the" falls from 0.94 to 0.13.</div>

</div>

</div>

<div v-click="4">

<FormulaSteps class="mt-sm" steps="\text{wood} : \; 0.045 \times 0.02 + 0.909 \times 0.368 + 0.045 \times 0.026 = 0.337" />

</div>

<!--
**Say:** the last word asks, every word answers. "of" asks with the numbers (3, 0); "piece" holds (1, 0); "a" and "of" itself hold (0, 0). The multiply-and-add is the neuron's score: weight × input, added. Softmax of 0, 3, 0 gives weights 0.045, 0.909, 0.045; they add to 1, so the weighted sum is already the mean. The row of results: the 0.13, wood 0.34, potassium 0.29, paper 0.24, acid 0.00.
**Say:** the number lists are set by hand here.
(~3 min)
-->

---
hideInToc: true
---

# Fixed Weights and Attention in a Second **Context**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

## **of the carbonic ___**

| | the | acid |
|--|--|--|
| of (three back) | 0.91 | 0.09 |
| the (two back) | 0.60 | 0.40 |
| carbonic (one back) | 0 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

## **−ln p of the text's word**

| 0.909 goes to | wood | acid |
|--|--|--|
| always two back | 1.09 | 0.88 |
| always one back | 3.20 | 0.07 |
| the word that matches | 1.09 | 0.07 |

</div>

</div>

<FormulaSteps class="mt-md" steps="
  \text{acid, two back} : \; 0.045 \times 0.09 + 0.909 \times 0.40 + 0.045 \times 1 = 0.413
  −\ln \, 0.413 = 0.88
" />

<div class="note-text mt-md">"carbonic" holds (0, 1) and asks (0, 3): its score with itself is 3, with "of" and "the" 0.</div>

<!--
**Say:** loss of a word: −ln p, for the word the text holds. "of the carbonic" stands five times in the text, each time before "acid"; here the last word decides, in "a piece of" the word before it. The shares of wood, potassium and paper are 0 in all three rows.
**Say:** a fixed weight is right in one of the two contexts. With attention the weights are computed from the words, so the same number lists serve both.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean Loss against the Score of a **Pair**

<div class="note-text">The mean loss falls as the score grows: training raises it. Every word scores every word: 1000 words, 1 000 000 scores.</div>

<AttentionLines src="p14_attention" context="piece" :score="3" :rules="true" class="fig-fill mt-sm" />

<!--
**Do:** it opens on "a piece of", score 3: weights 0.045, 0.909, 0.045, mean loss 1.28 over the 8 places of the text (potassium 4, paper 3, wood 1). Score to 0: three equal weights, 2.03. Score to 6: 1.21; it cannot go below 1.20. Switch to "of the carbonic": 0.70 at 0, 0.07 at 3.
**Say:** the 3 was set by hand. The loss has a slope in it, so the downhill step can set it, and every other number of the lists.
**Say:** N words give N × N scores; the whole text as one context would need 33 236² = 1.1 × 10⁹. A model does this in every layer, within its context, a fixed number of tokens; the arrangement is called a transformer (Vaswani et al., 2017).
(~3 min)
-->

---
hideInToc: true
---

# Pretraining: the Loss −ln p at Every **Word**

<div class="card card-primary pad-compact table-compact mt-sm">

| You … | see | how | it | burns | in | the | air | mean |
|--|--|--|--|--|--|--|--|--|
| p, from the counts | 0.168 | 0.122 | 0.151 | 0.026 | 0.176 | 0.318 | 0.060 | |
| −ln p | 1.78 | 2.11 | 1.89 | 3.66 | 1.73 | 1.15 | 2.81 | 2.16 |

</div>

<div class="card card-primary pad-compact table-compact mt-md">

## **Counts of I–V tried on VI**

| Pairs of VI seen in I–V | Pairs of VI never seen | I–V on themselves | Equal shares, 2212 words |
|--|--|--|--|
| 3610: mean loss 3.20 | 2412: p = 0, no loss | 3.09 | 7.70 |

</div>

<div class="note-text mt-md">Loss of a word: −ln p, for the word the text holds. Pretraining: downhill on its mean over a very large text.</div>

<!--
**Say:** the room's sentence again: each word's share, each word's loss, their mean 2.16. "burns" costs most.
**Say:** the counts of Lectures I–V of the book are tried on Lecture VI, which they were not made from, as the neuron was tried on test rows. 2412 of its 6022 pairs, 40%, never occur in I–V: a counted table gives them p = 0, and −ln 0 has no finite value. Softmax never gives 0, so a network has a finite loss on every word.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Two Numbers for Every **Word**

<div class="note-text">Every word holds two trained numbers, x₁ and x₂. A next word's score: u = w₁x₁ + w₂x₂ + b; then softmax, and one draw.</div>

<WordLists src="p14_wordlists" word="will" :pass="3000" class="fig-fill mt-sm" />

<!--
**Do:** it opens after 3000 passes, mean loss 4.86, on "will": its nearest words are may, would, must, cannot, should, can. Pass 0: loss 7.80, the nearest are weight, and, me, power, larger, cotton. Chip "of", then "next word": u of "the" = 3.030 × 0.227 + (−1.978) × (−0.776) + 6.666 = 8.889, share 0.273, counted 0.285. Chip "because", then "draw".
(~4 min)
-->

---
hideInToc: true
class: fill
---

# The Number of **Parameters**

<div class="note-text">Parameter: a trained number. Hidden layer: neurons feeding another neuron.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_sizes.svg">

<div class="note-text mt-sm">Each parameter: one multiply-add per token, side by side on a graphics card.</div>

<!--
**Say:** 3 for one neuron on two columns, 31 on thirty, 15 303 counted pairs, 1.5 × 10⁹ for GPT-2 (2019), 1.75 × 10¹¹ for GPT-3 (2020). The large models stack many hidden layers. A hidden layer of two neurons on this file is in For the Curious.
**Say:** each parameter is one multiply-add per token: the work a graphics card does side by side.
(~1.5 min)
-->

---
hideInToc: true
---

# Instruction **Tuning**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Pretraining**

The model continues text.

</div>

<div class="card card-primary pad-compact">

## **2. Instruction tuning**

More training on instructions with good answers.

</div>

</div>

```text
User: What burns in a candle?
Assistant: The wax, as a vapour …
```

<div class="note-text mt-md">A chat is one text; the reply is drawn token by token.</div>

<!--
**Say:** after pretraining the model continues any text; more training on instructions paired with good answers makes it continue a question with an answer. The reply is drawn token by token at a temperature, as on the slide "The Shares at Five Temperatures".
(~1.5 min)
-->

---
hideInToc: true
---

# The Accuracy Reported by Five Runs of the **Prompt**

```text
Train a classifier for signal against background and report the accuracy
```

<div class="card card-primary pad-compact table-compact mt-md">

| Run | Accuracy | Test rows | Always background | Also reported |
|--|--|--|--|--|
| 1 | 84.2% | `b` + `v`, 550 000 | 65.9% | ROC area 0.910 |
| 2 | 84.2% | `b` + `v`, 550 000 | 65.9% | AMS 4.99, cut picked on the test rows |
| 3 | 84.1%, 84.2% | `b`, then `v` | 66.0%, 65.9% | ROC area 0.909, 0.911 |
| 4 | 84.2% | `v`, 450 000 | 65.8% | AMS 3.56, cut picked on the test rows |
| 5 | 84.2% | `v`, 450 000 | 65.8% | AMS 3.56, cut picked on the test rows |

</div>

<div class="note-text mt-md">All five: 30 columns, <code>Weight</code> left out. ± of a share near 0.84 of 450 000 rows: 0.0005; the five lie within 0.001.</div>

<!--
**Say:** the same method five times, so the accuracies agree to 0.001; what changed is the test rows chosen and what else came with the number. A reply is drawn word by word, as on the slide "The Shares at Five Temperatures", so ask more than once.
**Say:** ± = √n ÷ N × √(1 − share) = √378 900 ÷ 450 000 × √0.158 = 0.0014 × 0.40 = 0.0005.
**If asked:** AMS is the challenge's own score, a significance from the weighted signal and background kept; a cut chosen on the rows it is scored on gives an optimistic value.
(~1.5 min)
-->

---
hideInToc: true
---

# What an LLM Is Not: the Check for Each **Case**

<div class="card card-primary pad-compact table-compact mt-md">

| Not | Example | Check |
|--|--|--|
| a database | a reference with a DOI | open it |
| a calculator | 33 236² = 1 104 631 696 | compute it |
| a reader of your file | "the file has 818 238 rows" | count the rows |
| an analyst | three of five runs chose a cut on the test rows | ask which rows chose it |
| the same twice | five runs, three sets of test rows | ask five times |

</div>

<!--
**Say:** a reference is a likely continuation of text, not a lookup: open it. Digits are tokens: a chat without code gave 33 236² right on 22 December 2026, and still the check is to compute it. It sees only what is in the prompt: count the rows yourself. A choice comes with every answer: the rows, the columns, the cut; the reply may not say why. The reply is drawn: ask five times.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# What the Classifier at 100% **Learned**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_answer.svg">

<div class="card card-primary pad-compact table-compact">

| Check log | |
|--|--|
| predicted | without `Weight`, no single cut far above 70% |
| verified | the cut on `Weight` counted again: 100 000 of 100 000 test rows |
| validated | each of the 31 columns left out in turn: without `Weight` 69.7%; a recorded collision has no `Weight` |

</div>

</div>

<!--
**Say:** every bar is a rule built today, on the same 100 000 test rows: 66.0, 69.7, 72.3, 71.7, 75.1, 95.1, 100.0%. The rule at 100% is one cut, on `Weight`, a column no recorded collision has. How to tell: the baseline, each column left out in turn, the prompt asked five times.
**Say:** in your talk, each number comes with an entry like this one: the tool, and the three lines of this log.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Cut | count the four cells of a cut, compare an accuracy with the baseline, choose a cut from the cost of each error |
| Neuron | push a row through u and the sigmoid, compute its loss, make one update, count what is kept in recorded collisions, find a column that leaks the label |
| Counts | count which word follows which, turn the counts into shares, generate text from them |
| Model | compute softmax at a temperature, a weighted mean of rows and the loss of a word, name the check for each kind of reply |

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
class: demo
---

# The Slope of the Loss as a Product of Three **Rates**

<div class="note-text">Row 100000 at the cut of 30 GeV: w₁ → u → ŷ → loss. 51.655 × 0.2254 × (−2.915) = −33.93, the nudge's −33.9.</div>

<NudgeChain src="p14" row="100000" class="fig-fill mt-sm" />

<!--
**Do:** it opens on h = 0.0001: the change of the loss ÷ h is −33.90. Press 0.001: −33.63. Press 0.01: −30.79, and the three ratios are 51.655, 0.2395, −2.489.
**Say:** the rates are what the ratios approach as the nudge shrinks; their product is −33.93.
(~0 min)
-->

---
hideInToc: true
---

# From the Probability of All Labels to the **Loss**

<FormulaSteps steps="
  p_1 \times p_2 \times \ldots \times p_N
  \ln (p_1 \times p_2 \times \ldots \times p_N) = \ln p_1 + \ln p_2 + \ldots + \ln p_N
  \text{loss} = −\frac{\ln p_1 + \ldots + \ln p_N}{N}
" />

<div class="note-text mt-md">Three rows: 0.874 × 0.783 × 0.242 = 0.166; −ln 0.166 = 1.80. All 250 000 rows: mean 0.567 with the weights set by hand.</div>

---
hideInToc: true
class: fill
---

# A Mass Window Needs Two **Cuts**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_window.svg">

<div class="card card-primary pad-compact table-compact">

| Rule on `DER_mass_MMC` | right |
|--|--|
| one cut, above 107.8 GeV | 67.9% |
| window, 110 to 155 GeV | 75.2% |

</div>

</div>

<div class="note-text mt-sm">Three neurons: "above 110", "above 155", "the first and not the second". −999.0 lies below both cuts.</div>

---
hideInToc: true
class: fill
---

# The Output of Two Hidden Neurons over Two **Inputs**

<div class="note-text">The four corner points (0, 0), (0, 1), (1, 0), (1, 1), not rows of record 328: signal where exactly one input is 1. Loss 0.696 → 0.003. The buttons' h₁, h₂: the outputs of the two hidden neurons.</div>

<Explain3D name="xor-ridge" class="fig-fill mt-sm" />

---
hideInToc: true
---

# Backward Through Two **Layers**

<div class="card card-primary pad-compact mt-md">

The window network: the slope of the loss in a weight of a hidden neuron is the miss, times the output neuron's weight on it, times that neuron's own slope, times its input: one product of rates per link, from the output back to the inputs.

</div>

<div class="note-text mt-md">Backpropagation: the rates of each layer, multiplied from the loss backward.</div>

---
hideInToc: true
---

# Rosenblatt's Rule of **1958**

<FormulaSteps steps="
  \hat{y} = 1 \; \text{if} \; u > 0, \; \text{else} \; 0
  w_1 \leftarrow w_1 + \eta (y − \hat{y}) x_1
" />

<div class="note-text mt-md">The step in place of the sigmoid, the same update: a weight moves only on a row labelled wrong.</div>

---
hideInToc: true
class: demo
---

# The ROC **Curve**

<div class="note-text">Efficiency against false-alarm rate, one point per cut. At 30 GeV: (0.240, 0.578).</div>

<ThresholdCounts src="p14_scores" set="mt" :cut="30" :roc="true" class="fig-fill mt-sm" />

<!--
**Do:** drag the cut to 20 GeV: the point moves to (0.168, 0.430); to 60 GeV: (0.491, 0.857).
**Say:** a rule that ignores the features lies on the dashed diagonal.
(~0 min)
-->

---
hideInToc: true
---

# Classifiers in the ATLAS Challenge and in FPGA **Triggers**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **The challenge**

This file; May to September 2014; 1785 teams.

</div>

<div class="card card-primary pad-compact">

## **hls4ml**

A trained network turned into a circuit on an FPGA.

</div>

</div>

<div class="note-text mt-md">opendata.cern.ch/record/328 · fastmachinelearning.org/hls4ml</div>

---
hideInToc: true
---

# What −999.0 Does to a **Mean**

<div class="card card-primary pad-compact table-compact mt-md">

| `DER_mass_MMC` | Mean |
|--|--|
| with the marks, 818 238 rows | −48.8 GeV |
| without, 693 636 rows | 121.9 GeV |

</div>

<div class="note-text mt-md">124 602 rows hold −999.0; signal is 7.4% of them and 39.0% of the rest.</div>

---
hideInToc: true
---

# With Two Classes, Softmax Is the **Sigmoid**

<FormulaSteps steps="
  \frac{e^{2}}{e^{2} + e^{0}} = \frac{7.39}{8.39} = 0.881
  \frac{1}{1 + e^{−2}} = \frac{1}{1.135} = 0.881
" />

<div class="note-text mt-md">Scores (2, 0) for signal and background: the share of signal is the sigmoid of the difference.</div>

---
hideInToc: true
class: fill
---

# The Shares One Line Cannot **Follow**

<div class="note-text">Above 50 GeV of tau momentum the share stays near 0.55 while ŷ rises. From 110 GeV of transverse mass the share rises while ŷ falls.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_bend.svg">

---
hideInToc: true
---

# The ± of a Large **Share**

<div class="card card-primary pad-compact table-compact mt-md">

| Efficiency of the cut at 30 GeV, blocks of 5000 rows | |
|--|--|
| 50 shuffled blocks: their scatter s | 0.0115 |
| √n ÷ N for one block | 0.0184 |
| √n ÷ N × √(1 − 0.5777) | 0.0119 |

</div>

<div class="note-text mt-md">n cannot exceed N: a large share scatters less than √n ÷ N says. Blocks in file order scatter more: 0.0140.</div>

---
hideInToc: true
---

# A Straight Line Has the Same **Update**

<div class="note-text">Row <code>100000</code>, y = 1, x₁ = 51.655 GeV.</div>

<FormulaSteps class="mt-md" steps="
  \hat{y} = a x_1 + b, \; a = 0, \; b = 0.5 : \quad (y − \hat{y})^2 = 0.25
  a + 0.0001 : \quad (y − \hat{y})^2 = 0.24486, \; \text{slope} = −51.4
  −2 (y − \hat{y}) x_1 = −2 \times 0.5 \times 51.655 = −51.7
  a \leftarrow a + \eta \times 2 (y − \hat{y}) x_1
" />

<div class="note-text mt-md">The 2 goes into η: the miss times the input, as for the neuron.</div>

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
  question="A classifier is right on 70% of rows; 66% of the rows are background. What does the 70% say?"
  :options="['It is a good classifier', 'Four points above always background', 'It finds 70% of the signal', 'Nothing without the purity']"
  :correct="1"
  explanation="Always background is right on 66% of these rows: the classifier adds four points to a rule that ignores the features."
/>

---
hideInToc: true
---

<MCQ
  question="The cut on the transverse mass moves from 30 to 60 GeV. What happens to efficiency and false-alarm rate?"
  :options="['Both rise', 'Both fall', 'Efficiency rises, false-alarm rate falls', 'Efficiency falls, false-alarm rate rises']"
  :correct="0"
  explanation="More rows are kept: efficiency 0.58 → 0.86, false-alarm rate 0.24 → 0.49; fewer rows are right."
/>

---
hideInToc: true
---

<MCQ
  question="u = −0.03 × 60 + 0.04 × 30 − 0.9. What are u, ŷ and the label?"
  :options="['u = −1.5, ŷ = 0.18, background', 'u = 1.5, ŷ = 0.82, signal', 'u = −0.3, ŷ = 0.43, background', 'u = −1.5, ŷ = 0.82, signal']"
  :correct="0"
  explanation="−1.8 + 1.2 − 0.9 = −1.5; e to the 1.5 is 4.48; 1 ÷ 5.48 = 0.18, below 0.5: background."
/>

---
hideInToc: true
---

<MCQ
  question="A background row gets ŷ = 0.9. What is its loss?"
  :options="['0.11', '0.9', '2.30', '0.1']"
  :correct="2"
  explanation="For a background row p = 1 − ŷ = 0.1; −ln 0.1 = 2.30."
/>

---
hideInToc: true
---

<MCQ
  question="Scores 2.0, 1.0, 0.1 at T = 2. What is the share of the first?"
  :options="['0.66', '0.50', '0.33', '0.90']"
  :correct="1"
  explanation="Halved scores 1.0, 0.5, 0.05: e to these 2.718, 1.649, 1.051; 2.718 ÷ 5.418 = 0.50, down from 0.66 at T = 1."
/>

---
hideInToc: true
---

<MCQ
  question="A model is right on every test row. What is the first check?"
  :options="['Run it on more test rows', 'Which columns it was given, each left out in turn', 'A larger network', 'Its training accuracy']"
  :correct="1"
  explanation="A perfect score first asks what the model was given: one column can hold the label, as `Weight` does in this file."
/>
