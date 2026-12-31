---
layout: cover
title: "Machine Learning: from a Threshold to a Language Model"
aims: [tool-agnosticism, reproducibility]
---

<!--
**Say:** one file of simulated collisions, labelled signal or background, and one book. From a single cut to one neuron; then the same neuron once for every word, up to the reply of a chat assistant. Every step by hand on numbers of the two files.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# … an electronic computer … that [the Navy] expects will be able to walk, talk, see, write, reproduce itself and be **conscious of its existence**.

The New York Times, 8 July 1958, p. 25, on the Navy's perceptron

<!--
**Say:** in July 1958 it was a program on an IBM 704; the machine was still to be built. In its textbook form a perceptron compares one weighted sum with zero. The slide "The Score u: a Weighted Sum of Two Columns" builds the same thing on this file.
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

# The Accuracy of Two Rules on 100 000 **Rows**

<div class="note-text">Accuracy is the share of rows a rule labels right.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_opening.svg">

<!--
**Say:** no rule was built on these 100 000 rows.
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

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_collision.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Row `100000` | |
|--|--|
| x₁, the transverse mass | 51.655 GeV |
| x₂, the tau momentum | 32.638 GeV |
| `Label` | s (signal) |

</div>

<div class="note-text mt-sm">A classifier reads the features of a row and gives it a label.</div>

</div>

</div>

<!--
**Say:** signal is a Higgs boson decaying to two taus, one seen as an electron or muon, one as hadrons; the background is mostly Z bosons decaying to two taus, top pairs, and W bosons with jets. A W gives a transverse mass up to about 80 GeV.
**Say:** a feature is a column given to the rule; the label is the column it has to produce; the classifier is the rule. Two of the 30 columns carry the lecture; both have a value on every row. The transverse mass is a mass computed from the lepton and the missing momentum; the tau momentum is the tau's momentum across the beam.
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

<div class="note-text mt-md">The baseline is the accuracy of a rule that ignores the features.</div>

<!--
**Say:** the baseline is counted on the rows the rules are built on, the 250 000 training rows.
**Say:** on the 100 000 other rows the same rule gives 0.660, the first bar of the opening.
**Ask:** a model is right on 70% of the rows. Good?
**If asked:** always signal: 85 667 ÷ 250 000 = 0.343.
(~1.5 min)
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

<div class="note-text mt-sm">The cut calls rows below 30 GeV signal and gets 174 402 right, 69.8%.</div>

<!--
**Do:** name the four cells: signal kept, signal lost, false alarms, background rejected.
**Say:** truth in the rows, the decision in the columns. 49 488 + 124 914 = 174 402 right: four points above the baseline.
**Say:** row 100000, at 51.655 GeV, is signal and removed: one of the 36 179 signal rows this cut loses.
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
  \pm \text{ of a share} = \frac{\sqrt{n}}{N} \times \sqrt{1 − \text{share}} = 0.0026 \times 0.650 = 0.0017
" />

<div class="note-text mt-md">With n = 49 488 and N = 85 667, the efficiency is 0.5777 ± 0.0017.</div>

<!--
**Say:** in the ±, n is the rows counted and N all rows of the share.
**Say:** efficiency, also called sensitivity or recall: the share of true signal kept. The table of four counts is also called a confusion matrix. Efficiency and false-alarm rate are read along a row, purity down a column.
**If asked:** √n ÷ N is the ± of a small share (small share: the last factor is 1); n cannot exceed N, so a large share scatters less, by √(1 − share). At a share of 0.02 the factor is 0.99.
**If asked:** 50 random blocks of 5000 rows scatter by 0.0115; the expression gives 0.0119, √n ÷ N alone 0.0184 (For the Curious).
(~2.5 min)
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

<div class="note-text">Most rows are right at 28.4 GeV; with a miss costing 5, the cheapest cut is 66.7 GeV.</div>

<ThresholdCounts src="p14_scores" set="mt" :cut="30" :costs="true" class="fig-fill mt-sm" />

<!--
**Say:** at 28.4 GeV 174 556 rows are right, 69.8%.
**Do:** drag the cut to 20 GeV: 0.430, 0.168, 0.571, 69.4%; to 40 GeV: 0.695, 0.314, 0.536, 68.9%.
**Do:** the cost of a miss to 5: the mark of the cheapest cut moves from 28.4 to 66.7 GeV (signal lost 9161, false alarms 93 490, cost 139 295).
**Say:** no cut empties both wrong cells: the two histograms overlap. Cost = signal lost × cost of a miss + false alarms × cost of a false alarm; which cut is best depends on the two costs.
**Ask:** which cost is higher for a trigger, which for a claimed discovery?
(~3 min)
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

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_points.svg">

<div>

<FormulaSteps steps="
  x_1 = 51.655, \quad x_2 = 32.638
  w_1 x_1 = −0.03 \times 51.655 = −1.550
  w_2 x_2 = 0 \times 32.638 = 0
  b = 0.9
  u = −1.550 + 0 + 0.9 = −0.650
" />

<div class="note-text mt-md">Row <code>100000</code> is ringed. With these weights, u > 0 is the cut at 30 GeV.</div>

</div>

</div>

<!--
**Say:** read aloud "x one", "w one": x₁ the transverse mass, x₂ the tau momentum of this row, in GeV; w₁ and w₂ the weights, per GeV; b the bias, the constant term of a line; u the score, with no unit. The subscript counts columns, not rows. Here w₁ = −0.03, w₂ = 0, b = 0.9.
**Say:** u > 0 says 0.9 > 0.03 x₁, which is x₁ < 30 GeV: the cut, written as a sum. The second column has the weight 0 and does nothing yet. A unit that computes this sum and compares it with zero is called a neuron. The left half is 2000 training rows as points, one colour per label.
(~3 min)
-->

---
hideInToc: true
---

# Where the Score Is Zero: a **Line**

<FormulaSteps steps="
  −0.03 x_1 + 0.9 = 0
  x_1 = 30
  −0.03 x_1 + 0.04 x_2 − 0.9 = 0
  x_2 = 0.75 x_1 + 22.5
  u = −1.550 + 0.04 \times 32.638 − 0.9 = −1.144
" />

<div class="note-text mt-md">The line is upright for w₂ = 0 and tilts for w₂ = 0.04.</div>

<!--
**Say:** w₁ and w₂ turn the line, b shifts it. Above the tilted line u > 0: signal. At x₁ = 51.655 the line stands at 0.75 × 51.655 + 22.5 = 61.2 GeV; row 100000 has x₂ = 32.6, below it.
**Say:** row 100000 lies on the background side of both lines: a signal row, it gets −0.650 from the first line and −1.144 from the second. The second set of weights is called "by hand" from here on.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Boundary for Any w₁, w₂ and **b**

<div class="note-text">The upright line gets 174 402 rows right. The tilted line gets 180 403.</div>

<PerceptronPlayground src="p14_points" :w1="-0.03" :w2="0" :b="0.9" row="100000" class="fig-fill mt-sm" />

<!--
**Do:** it opens on the cut at 30 GeV, 174 402 right, 69.8%; row 100000 is ringed, u = −0.650. Press "by hand" (w₂ to 0.04, b to −0.9): 180 403, 72.2%, and u = −1.550 + 1.306 − 0.9 = −1.144. Click another row.
**Ask:** can any line put the two colours on two sides?
**If asked:** "doubled" (−0.06, 0.08, −1.8): the same line, the same rows right; u of row 100000 doubles to −2.288. "trained" (−0.0257, 0.0201, −0.316): 178 914, 71.6%, u = −0.988. "always background": 164 333, 65.7%.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Share of Signal per 10 **GeV**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_share.svg">

<div class="card card-primary pad-compact table-compact">

| x₁ (GeV) | signal ÷ rows | share |
|--|--|--|
| 0–10 | 20 747 ÷ 35 419 | 0.59 |
| **50–60** | **6 100 ÷ 21 929** | **0.28** |
| 80–90 | 1 754 ÷ 19 301 | 0.09 |

</div>

</div>

<div class="note-text mt-sm">The cut gives 50 to 60 GeV the share 0; the rows give 0.28.</div>

<!--
**Say:** the other bins: 10–20 GeV 0.55, 20–30 0.52, 30–40 0.45, 40–50 0.37, 60–70 0.18, 70–80 0.11. Row 100000 lies in the bold bin. The share per bin is P(signal | 50 to 60 GeV), by counting: 6100 of 21 929. The neuron should give a number between 0 and 1 that follows these shares.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Number e Raised to a **Power**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_exp.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| u | −2 | 0 | 2 |
|--|--|--|--|
| e<sup>u</sup> | 0.135 | 1 | 7.39 |

</div>

<FormulaSteps class="mt-md" steps="
  e^{0.650} = 1.916
  e^{−0.650} = \frac{1}{1.916}
  = 0.522
" />

<div class="note-text mt-md">e is 2.718… A negative power is 1 divided by the positive power.</div>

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

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_sigmoid.svg">

<div>

<FormulaSteps steps="
  e^{−u} = e^{0.650} = 1.916
  \frac{1}{1 + 1.916} = 0.343
  \text{sigmoid}(u) = \frac{1}{1 + e^{−u}}
" />

<div class="note-text mt-md">ŷ = sigmoid(u), the probability of signal, is 0.343 for row <code>100000</code>.</div>

</div>

</div>

<!--
**Say:** the bin of row 100000 holds 0.28.
**Say:** at u = −2, 0, 2 the sigmoid gives 1 ÷ 8.39 = 0.12, 1 ÷ 2 = 0.50, 1 ÷ 1.135 = 0.88.
**Say:** ŷ is read "y hat": computed by the model. y is the label: 1 for signal, 0 for background. 1 + e to the −u is never below 1, so ŷ stays between 0 and 1. The step said 0 for this row; the sigmoid says 0.343. σ stays the width of a Gaussian, so the function is written as a word.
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
class: demo
---

# The Sigmoid against the Shares per 10 **GeV**

<div class="note-text">The dots are the shares of signal per 10 GeV; the curve is ŷ.</div>

<SigmoidShares src="p14_shares" :w1="-0.03" :b="0.9" view="step" row="100000" class="fig-fill mt-sm" />

<!--
**Say:** the curve has w₂ = 0.
**Say:** the dots count the 250 000 training rows; the curve is ŷ = sigmoid(w₁ x₁ + b).
**Do:** it opens on the cut at 30 GeV as a step: ŷ = 1 below 30 GeV, 0 above; the bin of row 100000, 50 to 60 GeV, holds 0.28. Press "sigmoid" (the same w₁ = −0.03, b = 0.9): row 100000 at 51.655 GeV gets 0.343.
**Ask:** where is ŷ = 0.5 for w₁ = −0.03, b = 0.9? (u = 0: x₁ = 0.9 ÷ 0.03 = 30 GeV.)
**Do:** w₁ to −0.06: the curve steepens; ŷ = 0.5 moves to 15 GeV (0.9 ÷ 0.06). A weight moved in the step view shows the sigmoid. Press "trained on x₁" (one neuron on x₁ alone, trained): w₁ = −0.0276, b = 0.559; ŷ = 0.5 at 20.3 GeV, row 100000 gets 0.296.
**If asked:** its mean loss (the next slides) is 0.5696, against 0.5759 for the sigmoid with the cut's weights.
**Say:** above 90 GeV the shares rise again; one sigmoid of x₁ cannot follow them (For the Curious).
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# ln p: the Power of e That Gives **p**

<div class="grid-2 gap-md mt-sm fig-fill">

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

<div class="note-text mt-md">The ln of a product is the sum of the ln's.</div>

</div>

</div>

<!--
**Say:** each factor of 10 lost in p adds −2.30.
**Say:** ln is read "natural log": the power of e that gives the number, the curve of e read from the height back to the power. ln of a number between 0 and 1 is negative; −ln p turns it into a positive number that grows as p falls.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Loss of One Row: −ln **p**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_loss.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Row | Label | p | −ln p |
|--|--|--|--|
| `100000` | s | 0.343 | 1.070 |
| `100001` | b | 0.762 | 0.272 |
| `100007` | s | 0.643 | 0.442 |

</div>

<FormulaSteps class="mt-sm" steps="
  \text{product} = 0.343 \times 0.762 \times 0.643
  = 0.168
  −\ln \, 0.168 = 1.78
  = 1.070 + 0.272 + 0.442
" />

<div class="note-text mt-sm">p is the probability of the true label; the mean loss of 250 000 rows is 0.576.</div>

</div>

</div>

<!--
**Say:** p is ŷ for a signal row and 1 − ŷ for a background row: row 100001 has ŷ = 0.238, so p = 0.762. Losses of rows add. The probability that all three labels come out right is the product of the three. The best weights make this product largest; ln turns it into a sum, and the minus turns "largest" into "smallest", which the downhill step can find. Row 100000 is the row the cut gets wrong: it carries 1.070 of the 1.78.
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

<div class="note-text">The downhill step moves a number by η times the slope, against it.</div>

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

<div v-click="5" class="note-text mt-sm">After the step: ŷ = 0.400, loss 0.916.</div>

<!--
**Ask:** row 100000 is signal with ŷ = 0.343: which way must w₁ move?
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

| Row | Label | (y − ŷ) x₁ |
|--|--|--|
| `100000` | s | 0.657 × 51.655 = 33.9 |
| `100001` | b | −16.4 |
| `100002` | b | −3.0 |
| `100003` | b | −14.3 |
| `100004` | b | −10.1 |
| `100005` | b | −8.4 |
| `100006` | s | 14.2 |
| `100007` | s | 3.7 |

</div>

<div>

<FormulaSteps steps="
  \text{sum} = 33.9 − 16.4 − \ldots + 3.7 = −0.4
  \text{mean} = \frac{−0.4}{8} = −0.05
  w_1 \leftarrow −0.03 + 0.0001 \times (−0.05)
  = −0.030005
" />

<div class="note-text mt-md">Signal rows pull w₁ up and background rows pull it down.</div>

</div>

</div>

<!--
**Say:** the slide before moved the weights for one row. Here the first eight rows start from the same numbers, the cut at 30 GeV (w₁ = −0.03, w₂ = 0, b = 0.9), and each asks for its own step. The mean of the eight is small, because a gain for one row is a loss for another.
**Say:** x₁ and y − ŷ of the others: 68.768, −0.238; 162.172, −0.019; 81.417, −0.176; 16.915, −0.597; 13.550, −0.621; 28.862, 0.491; 10.418, 0.357.
**Say:** the same mean for w₂ is −0.12 and for b −0.018. On all 250 000 rows with η = 0.0001 the mean loss goes from 0.5759 to 0.5701 in 20 000 passes. The slope of a mean loss is the mean of the slopes, so this mean step is downhill for all eight rows together.
**Ask:** why is the walk in GeV so slow? The input multiplies the step: x₁ reaches 969 and the input of b is 1, so one η cannot suit both.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean Loss, Pass by **Pass**

<div class="note-text">A pass is one mean step over the training rows, each column rescaled to mean 0, spread 1.</div>

<PerceptronPlayground src="p14_points" mode="train" run="rescaled" :pass="0" row="100000" class="fig-fill mt-sm" />

<!--
**Ask:** which reaches the lower loss first: rescaled, from 0, with η = 0.5, or in GeV, from the cut, with η = 0.0001?
**Do:** it opens on "rescaled", pass 0: no line, loss 0.693 = −ln 0.5 (every row ŷ = 0.5), 164 333 right. Play: 0.663 after 1 pass, 0.572 after 10, 0.5527 after 100 and at 3000: w₁ = −0.0257, w₂ = 0.0201, b = −0.316 per GeV. Press "in GeV": 0.5759 at the cut, 0.5701 after 20 000 passes. Rescaled, the loss is below 0.5759 after 9 passes and below 0.5701 after 11.
**Say:** rescaled: x₁ minus its mean, 49.240 GeV, divided by its standard deviation, 35.345 GeV (x₂: 38.707 and 22.412); row 100000: (51.655 − 49.240) ÷ 35.345 = 0.068. Then one η suits all three numbers. Trained on the rescaled columns: −0.907, 0.451, −0.800; divided by the standard deviations, per GeV.
**Say:** rows right: 179 629 after one pass, 178 924 at the end (178 914 with the weights rounded as printed): the loss falls and the count falls with it. The rows the steps use are the training set; the rows kept apart to measure the result, in no step, are the test set.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Mean Loss and Rows Right, by Hand and **Trained**

<div class="fig-fill grid-side gap-md mt-sm" style="grid-template-columns: 1fr 1fr;">

<img class="fig fig-fill" src="/figures/viz_p14_calibration.svg">

<div class="card card-primary pad-compact table-compact">

| | By hand | Trained, rounded |
|--|--|--|
| mean loss | 0.567 | 0.553 |
| training rows right | 180 403 | 178 914 |
| rows with u > 1: mean ŷ | 0.85 | 0.82 |
| … their share of signal | 0.66 | 0.63 |

</div>

</div>

<div class="note-text mt-sm">The trained neuron has the lower mean loss and 1489 fewer training rows right.</div>

<!--
**Say:** by hand: w₁ = −0.03, w₂ = 0.04, b = −0.9. A row counts as right on its side of the line, whether ŷ is 0.51 or 0.99; the loss charges for the number ŷ. The trained neuron gives up 1489 right rows and has the lower loss.
**Say:** the figure: the rows sorted by u into seven groups; across, what the neuron says (the mean ŷ of the group); up, what the rows say (the counted share of signal). On the dashed line the two agree.
**Say:** u > 1 holds for 21 353 rows by hand and 6949 trained. Test rows right: 72 302 by hand, 71 727 trained.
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

<div class="grid-side gap-md mt-sm fig-fill">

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

<div class="note-text mt-sm">Eleven of the columns hold the mark −999.0. The neuron reads it as a number.</div>

<!--
**Say:** 31 numbers, one update for each; the same rescaling and the same step, η = 0.5, 3000 passes. Row 100000: the 30 products add to 0.492, the largest +1.599 (`DER_mass_jet_jet`) and +0.911 (`DER_deltar_tau_lep`); b = −0.911; u = −0.419; ŷ = 0.397: a signal row called background.
**Say:** the mark replaced by the column's mean: 75 096; with three added columns that say "marked": 75 202. The ± of 75 058 rows right is √75 058 × √(1 − 0.751) = 137 rows, so the mean in place of the mark changes nothing that can be seen.
**If asked:** the three added columns (no `DER_mass_MMC`, no leading jet, no second jet; 1 or 0): 1216 rows become right and 1072 wrong. Only these rows scatter: +144 ± √2288 = +144 ± 48.
(~2 min)
-->

---
hideInToc: true
---

# A Classifier from One **Prompt**

<MachineCheck
  asked="Train a classifier for signal against background and report the accuracy"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; five new sessions"
  date="22 December 2026"
  ran="yes, in all five"
  hand="75.1% of the test rows (one neuron, 30 columns); always background 66.0%"
  machine="84.1 to 84.2% of 100 000, 450 000 or 550 000 test rows (boosted trees, 30 columns, Weight left out); always background 65.8 to 66.0%"
/>

<!--
**Say:** five new sessions on 22 December 2026, the file given; run 3 a smaller model, the other four one model. Each ran code: boosted trees (many small cuts added up) on the 30 columns, `Weight` and `KaggleWeight` left out, `-999.0` as missing, the baseline given. Three of the five said why the weights stay out; run 2: "The weights are derived from the label, so using them would leak the answer."
**Say:** what to check is still there: each chose its own test rows (`b` and `v` together, `b` and `v` apart, or `v` only). Only run 3 gave a number for our 100 000 test rows: 84.1%, beside our 75.1%. Three picked a cut on the test rows and reported a score from it.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# What the Column `Weight` **Holds**

<div class="fig-fill grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p14_weight.svg">

<div class="card card-primary pad-compact table-compact">

| `Weight` | signal | background |
|--|--|--|
| rows | 279 560 | 538 678 |
| < 0.01 | all | none |
| sum | 692 | 411 000 |

</div>

</div>

<MachineCheck part="check"
  verify="the prompt run five times, by two models: 84.1 to 84.2%"
  validate="the baseline on the same rows; only columns a recorded collision has; which rows chose the cut" />

<div class="note-text mt-sm">The sum of <code>Weight</code> counts recorded collisions.</div>

<!--
**Say:** on the axis each mark is ten times the one before.
**Say:** leakage: an input that exists only because the label is known. A recorded collision has no `Weight`. One cut, `Weight` below 0.01, labels all 818 238 rows right, row 100000 too: signal is 34.2% of the rows and 0.17% of the collisions they stand for. Nothing lies between 0.0057 and 0.0195.
**Say:** a logarithmic axis: from 0.001 to 0.01 is the same length as from 0.01 to 0.1.
**Say:** all five replies of 22 December 2026 left `Weight` out; the check is what shows whether a reply did. One added column takes the neuron from 75 058 to 95 091 right (the slide "The Scores with and without Weight").
(~2.5 min)
-->

---
hideInToc: true
class: cern
---

# The Kept Rows as Recorded **Collisions**

<div class="card card-primary pad-compact table-compact mt-sm">

| Rule, on the test rows | N<sub>sig</sub> | N<sub>bkg</sub> | N<sub>sig</sub> ÷ √ N<sub>bkg</sub> |
|--|--|--|--|
| keep all | 692 | 411 000 | 1.08 |
| x₁ < 30 GeV | 397 | 51 366 | 1.75 |
| 30 columns, ŷ > 0.5 | 342 | 28 889 | 2.01 |

</div>

<FormulaSteps class="mt-md" steps="
  \sqrt{28\,889} = 170
  \frac{N_{\text{sig}}}{\sqrt{N_{\text{bkg}}}} = \frac{342}{170} = 2.01
" />

<div class="note-text mt-md">N sums <code>KaggleWeight</code>, so these rows stand for all collisions.</div>

<div class="note-text mt-sm">opendata.cern.ch/record/328</div>

<!--
**Say:** √N<sub>bkg</sub> is the scatter of the background count.
**Say:** signal among the kept rows: 0.340, 0.553, 0.666; among the collisions they stand for: 0.17%, 0.77%, 1.2%. Three rows right in four, and 1 kept collision in 85 is a Higgs boson: the rows of the file are not in the proportion of recorded collisions. `Weight` is how a result is counted; it is never what a rule may read.
**Say:** the background count scatters by its root, 170; the 342 signal collisions are 2.0 times that. No sideband is measured here: the background comes from the simulation and is taken as exact. With a background read off sidebands the root would hold their ± too.
**Say:** N is a sum of the column `KaggleWeight`: the test rows' `Weight` multiplied by one number per label (8.21 signal, 8.14 background), so that these 100 000 rows stand for all 692 and 411 000 collisions. Summed by `Weight` itself, the kept rows give 41.6 and 3547.1.
**If asked:** how exact is it? The 9140 background rows that make 28 889 scatter by √(sum of the squared weights) = 404: these test rows alone do not know the background to 170. A result needs many more simulated rows.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Rows Right and N<sub>sig</sub> ÷ √ N<sub>bkg</sub> at Each **Cut**

<div class="note-text">

At ŷ = 0.5 the neuron gets 75 058 test rows right, and $N_{\text{sig}} \div \sqrt{N_{\text{bkg}}} = 2.01$.

</div>

<ThresholdCounts src="p14_scores" set="neuron30" :cut="0.5" class="fig-fill mt-sm" />

<!--
**Say:** the neuron on 30 columns.
**Ask:** does the cut with the most rows right also give the largest N<sub>sig</sub> ÷ √N<sub>bkg</sub>?
**Do:** cut to 0.41: N<sub>sig</sub> ÷ √N<sub>bkg</sub> is largest, 2.05, with 74 688 rows right against 75 058 at 0.5. To 0.3: 1.93; to 0.7: 70 815 right.
**Say:** the most rows right is not the best search: a search counts kept collisions against the scatter of the background.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The **Scores** with and without `Weight`

<div class="note-text">With <code>Weight</code> added, 75 058 rows right become 95 091; its weight is −11.1.</div>

<ThresholdCounts src="p14_scores" set="neuron30" alt="neuron30_weight" :cut="0.5" class="fig-fill mt-sm" />

<!--
**Say:** the next largest weight is 0.76.
**Do:** at 0.5, press "add Weight": the two histograms part; signal lost 646, false alarms 4263. N<sub>sig</sub> ÷ √N<sub>bkg</sub> shows "–": a recorded collision has no `Weight` to read.
**Say:** more passes raise 95 091 further (94 150 after 1000 passes); the test rows hold `Weight` too, so they cannot show the leak.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# A Language **Model**

A classifier with one class for every word.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Faraday's Lectures on a **Candle**

<DataCard id="gutenberg-faraday-candle" deck="p14" />

<!--
**Say:** six lectures Michael Faraday gave to a young audience at the Royal Institution. The rule that makes the words is on the lecture page: lower case, a word is a run of letters. A text has no mark for "unknown": a pair it never holds has the count 0.
**Say:** the row of the card is a question of Lecture IV of the book. It is followed from here to its answer.
(~2 min)
-->

---
hideInToc: true
---

# An Id for Every **Word**

<div class="card card-primary pad-compact table-compact mt-sm">

| | why | does | a | piece | of | potassium | decompose | water |
|--|--|--|--|--|--|--|--|--|
| id | 420 | 80 | 2 | 177 | 31 | 1428 | 1963 | 309 |
| times in the text | 39 | 59 | 849 | 57 | 1156 | 20 | 1 | 295 |

</div>

<div class="note-text mt-md">An id is a word's place in the list of 2450 words.</div>

<!--
**Say:** 1428 − 31 means nothing.
**Say:** 2450 different words, so 2450 ids, in order of first appearance: lecture 0, i 1, a 2, … duty 2449. A model reads ids, not letters.
(~0.5 min)
-->

---
hideInToc: true
---

# Ids of Words and of Their **Pieces**

<div class="card card-primary pad-compact table-compact mt-sm">

| Pieces made from | Pieces | Tokens of the question |
|--|--|--|
| the characters | 28 | 38 |
| t·h → th, th·e → the | 28 + 2 | 38 |
| 300 such merges | 28 + 300 | 15: wh·y does a piece of po·t·ass·i·um de·com·pose water |

</div>

<div class="note-text mt-md">A token is a word or a piece of one.</div>

<!--
**Say:** a list of whole words has no id for a word it never met: Lecture VI holds 331 words, 238 different ones, that Lectures I–V never do. Pieces answer that. Start from the 28 characters of the words: 26 letters, the apostrophe and æ; inside the words, join the pair of neighbours that stands most often into a new piece; count again; repeat. "t h" stands 4871 times, then "th e" 3123 times: two merges make "the". After 300 merges the question is 15 tokens, as on the slide; from the characters alone it is 38: w·h·y d·o·e·s a p·i·e·c·e o·f …
**If asked:** GPT-2, a language model of 2019, reads 50 257 pieces, made this way from bytes (byte pair encoding). In this lecture a token is a whole word from here on, so that every count can be read.
(~1.5 min)
-->

---
hideInToc: true
---

# Which Word Follows **Which**

<div class="card card-primary pad-compact table-compact">

| Word (count) | Followers |
|--|--|
| of (1156) | the 330, a 63, this 58, … 228 different |
| piece (57) | of 51, and 3, on 1, started 1, which 1 |
| decompose (1) | water 1 |

</div>

<FormulaSteps class="mt-md" steps="
  \text{share of “of” after “piece”} = \frac{\text{count of “piece of”}}{\text{count of “piece”}}
  = \frac{51}{57}
  = 0.895
" />

<div class="note-text mt-md">The text holds 15 303 different pairs of neighbouring words.</div>

<!--
**Say:** the counts are a tally keyed by the word before.
**Say:** P(of | piece), by counting: count by key, then divide by the key's count. "decompose" stands once, before "water": its share is 1 ÷ 1, from one place of the text.
**Say:** J. R. Firth, 1957: "You shall know a word by the company it keeps."
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Words That Follow a Chosen **Word**

<div class="note-text">To generate, draw a word from the last word's row, append it, and repeat.</div>

<NextWordCounts src="p14_text" word="of" class="fig-fill mt-sm" />

<!--
**Do:** it opens on "of": the 330, a 63, this 58, and 220 more. Button "piece": of 51 of 57, one long bar; every bar is a share on the same scale from 0 to 1. The text at the left shows sentences with the word, the word after it underlined.
**Ask:** before "generate" on "most frequent": what will it write after "because"?
**Do:** press the button "because", then "generate" on "most frequent": "because the air and the air and the air …". Switch to "drawn": "because of the light the bladder will do not merely let us and". "generate" again: "because when i am about to do not sour it still higher you".
**Say:** in the drawn line every pair of neighbouring words stands in the text; the line as a whole does not.
(~3 min)
-->

---
hideInToc: true
class: room
---

# The Room Continues an Answer, One Word **Each**

<div class="note-text">Before each click, one row of seats says the next word.</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| Why does a piece of potassium decompose water? | Text | Counted model | Share of the text's word |
|--|--|--|--|
| ___ | <span v-click="1">because</span> | <span v-click="1">and</span> | <span v-click="1">3 ÷ 295 = 0.010</span> |
| <span v-click="1">Because ___</span> | <span v-click="2">it</span> | <span v-click="2">the</span> | <span v-click="2">15 ÷ 69 = 0.217</span> |
| <span v-click="2">Because it ___</span> | <span v-click="3">finds</span> | <span v-click="3">is</span> | <span v-click="3">1 ÷ 930 = 0.001</span> |
| <span v-click="3">Because it finds ___</span> | <span v-click="4">oxygen</span> | <span v-click="4">oxygen</span> | <span v-click="4">1 ÷ 1 = 1.000</span> |
| <span v-click="4">Because it finds oxygen ___</span> | <span v-click="5">in</span> | <span v-click="5">and</span> | <span v-click="5">5 ÷ 122 = 0.041</span> |
| <span v-click="5">Because it finds oxygen in ___</span> | <span v-click="6">the</span> | <span v-click="6">the</span> | <span v-click="6">205 ÷ 645 = 0.318</span> |
| <span v-click="6">Because it finds oxygen in the ___</span> | <span v-click="7">water</span> | <span v-click="7">air</span> | <span v-click="7">94 ÷ 2271 = 0.041</span> |

</div>

<!--
**Do:** the steps for the room: read the question and the answer so far; one row of seats says the next word aloud; compare the text with the model. One click per word. The blank stands on the slide first: one row of seats agrees on the next word of the answer and says it aloud; the click shows the text's word, the counted model's and the next blank. Two scores on the board: the room's places right of 7, and the counted model's 2.
**Say:** the counted model is right at 2 of 7 places.
**Ask:** at "in the ___": which words did the room use that the counted model cannot see?
**Say:** the counted model reads one word: after "water" it says "and", after "the" it says "air". "finds" stands once in the text, before "oxygen": the counted model is sure, from one place.
(~5 min)
-->

---
hideInToc: true
class: fill
---

# One Word of Context Is Not **Enough**

<div class="grid-side gap-sm mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_two_contexts.svg">

<div class="card card-primary pad-compact table-compact">

## **Rows of a table of next-word counts**

| Context | Possible | In the text |
|--|--|--|
| 1 word | 2450 | 2450 |
| 2 words | 6.0 × 10⁶ | 15 303 |
| 3 words | 1.5 × 10¹⁰ | 27 102 |

</div>

</div>

<div class="note-text mt-sm">The context is the words a model reads before the next one.</div>

<!--
**Say:** with "of" alone the model says "the", 330 of 1156; after "piece of" the text never holds "the": wood 7, potassium 6, paper 5 of 51 (the number on each bar is its count). The question goes on with potassium. A table of every context cannot be filled: 2450 × 2450 × 2450 rows from 33 236 words. The shares have to be computed from weights instead of looked up.
(~2 min)
-->

---
hideInToc: true
---

# The Sigmoid Written for Two **Classes**

<div class="card card-primary pad-compact table-compact mt-md">

| Row `100000` | score | e<sup>score</sup> | share |
|--|--|--|--|
| signal | −0.650 | 0.522 | 0.343 |
| background | 0 | 1 | 0.657 |
| total | | 1.522 | 1 |

</div>

<FormulaSteps class="mt-md" steps="
  \frac{e^{−0.650}}{e^{−0.650} + e^{0}} = \frac{0.522}{1.522} = 0.343
  \frac{1}{1 + e^{0.650}} = \frac{1}{2.916} = 0.343
" />

<div class="note-text mt-md">Background gets the score 0; a language model scores each of 2450 next words.</div>

<!--
**Say:** the neuron gave one score, u, for signal; background had none. Give background the score 0. e to each score, divided by their total, is 0.343 for row 100000: the sigmoid, written for two classes. (Divide top and bottom by e to the −0.650: 1 over 1 plus e to the 0.650.)
**Say:** the same division works for any number of classes. For the next word there are 2450, one neuron each, all reading the same input. After "of" the text holds the 330, potassium 7, 226 other words 819, of 1156. Which scores give these shares?
(~2 min)
-->

---
hideInToc: true
---

# Softmax: Scores into **Shares**

<div class="card card-primary pad-compact table-compact mt-md">

<v-clicks at="+0">

| After “of”, four of its 228 followers | the | wood | potassium | paper | total |
|--|--|--|--|--|--|
| count | 330 | 9 | 7 | 6 | 352 |
| score = ln count | 5.799 | 2.197 | 1.946 | 1.792 | |
| e<sup>score</sup> | 330 | 9.00 | 7.00 | 6.00 | 352 |
| share | 0.938 | 0.026 | 0.020 | 0.017 | 1 |

</v-clicks>

</div>

<div v-click="4">

<FormulaSteps class="mt-md" steps="\text{the text's word after “a piece of”: potassium} : \quad −\ln \, (7 \div 352) = 3.92" />

</div>

<div class="note-text mt-md">Softmax takes e to the power of each score and divides by the total.</div>

<!--
**Say:** the loss of a word is −ln of the share given to the word the text holds.
**Say:** scores equal to ln of the counts give the counted shares back: softmax and ln undo each other. ln 330 = 5.799 is the power of e that gives 330. e to any power is positive; the division makes the shares add to 1, and no share is ever 0. Four of the 228 words that follow "of" are enough to follow by hand; a model scores all 2450.
**Say:** the loss of a row was −ln of the probability given to its true label. For a text the label is the next word: potassium, share 7 ÷ 352 = 0.020, loss 3.92. Had the text gone on with "the": −ln 0.938 = 0.06.
(~2.5 min)
-->

---
hideInToc: true
---

# One Downhill Step on the Four **Scores**

<div class="card card-primary pad-compact table-compact mt-sm">

<v-clicks at="+0">

| After “of”, 352 places | the | wood | potassium | paper | mean loss |
|--|--|--|--|--|--|
| all scores 0: share | 0.250 | 0.250 | 0.250 | 0.250 | 1.386 |
| score after one step: the miss | +0.688 | −0.224 | −0.230 | −0.233 | |
| its share | 0.455 | 0.183 | 0.182 | 0.181 | 0.846 |
| after 1000 steps: the text's share | 0.938 | 0.026 | 0.020 | 0.017 | 0.302 |

</v-clicks>

</div>

<div v-click="2">

<FormulaSteps at="3" class="mt-sm" steps="
  \text{score} \leftarrow \text{score} + \eta \times \text{miss}
  \text{“the”} \leftarrow 0 + 1 \times (0.938 − 0.250) = 0.688
  \text{slope} = (1.3794 − 1.3863) \div 0.01 = −0.69
" />

</div>

<div class="note-text mt-sm">Pretraining is this step, on a very large text.</div>

<!--
**Say:** pretraining takes this step on the mean loss of the next word.
**Say:** the shares in the text are 0.938, 0.026, 0.020, 0.017 (the slide before). The update of the neuron, the miss times the input, for four neurons at once. With η = 1 and scores starting at 0, the new score is the miss. At a place where the text goes on with "the", y is 1 for "the" and 0 for the three others. The miss of "the" there is 1 − 0.250 = 0.750; at the 22 other places it is 0 − 0.250. The mean over the 352 places: (330 × 0.750 − 22 × 0.250) ÷ 352 = 0.688, the share in the text minus the share of the model. The input is 1, "the last word is of", so the step is η times the miss; η = 1.
**Say:** the check is the nudge again: raise the score of "the" by 0.01 and the mean loss falls from 1.3863 to 1.3794, a slope of −0.69, which is minus the miss.
**Say:** the mean loss: ln 4 = 1.386 with equal shares, 0.846 after one step, 0.302 after 1000, and no lower: the shares are then the text's. No step took a ln, and still the scores arrive at the ln of the counts, up to one constant: 2.8656 − (−1.1417) = 4.007 = ln 330 − ln 6.
**If asked:** a word that never follows "of" has a miss below 0 at every step: its score keeps falling and its share never reaches 0.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Two Numbers for Every **Word**

<div class="note-text">

Each word holds two trained numbers; a next word scores $u = w_1 x_1 + w_2 x_2 + b$.

</div>

<WordLists src="p14_wordlists" word="will" :pass="3000" class="fig-fill mt-sm" />

<!--
**Say:** the two numbers are x₁ and x₂.
**Say:** the scores then go through softmax.
**Do:** it opens after 3000 passes, mean loss 4.86, on "will": its nearest words are may, would, must, cannot, should, can. Pass 0: one clump, loss 7.80, and the nearest are weight, and, me, power. Pass 100: 5.30. Back to 3000; press "centre", where the seven names stand apart, then "all". Chip "piece": quantity, full, nature, form, part, bulk.
**Do:** chip "of", then "next word": the two numbers of "of" (0.227, −0.776); the score of "the" written out, 3.030 × 0.227 + (−1.978) × (−0.776) + 6.666 = 8.889; the bars of the shares, the counted shares beside them. Chip "because", then "draw" three times: "i", "must", "shall". Each press draws one word from the bars and appends it, and that word's two numbers are the next input.
**Say:** the neuron of the collisions, 2450 times: one for each next word. Its two inputs are no longer measured; they are two numbers of the word before, and they are trained too. Raise x₁ of "of" by 0.01 and u of "the" rises by 3.030 × 0.01 = 0.030; raise w₁ by 0.01 and it rises by 0.227 × 0.01 = 0.002. The loss has a slope in both, so the step moves both.
**Say:** words that are followed by the same words end up near each other. The model was given the order of the words and no list of verbs.
**Say:** 12 250 numbers in place of a table of 6.0 × 10⁶ cells, of which the text fills 15 303. Two numbers cannot hold what the table holds: mean loss 4.86 against 3.16 for the counted pairs. They also spread a certainty the counts took from one place: "decompose" stands once, before "water"; the counted share is 1, the two numbers say 0.038.
**If asked:** trained on Lectures I–V and tried on Lecture VI: 5.43 after 300 passes, 5.60 after 3000; the counted table has the share 0 at 2412 of the 6022 pairs (For the Curious).
(~4 min)
-->

---
hideInToc: true
class: fill
---

# What Each Earlier Word Says about the Next **Word**

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_three_rows.svg">

<div class="note-text mt-sm">In “a piece of ___”, the word two back, “piece”, votes for wood, potassium and paper.</div>

<!--
**Say:** the figure counts the next word at each distance; one back, "piece" is followed by "of", 51 of 57; two back, by wood 7, potassium 6, paper 5. "of" alone votes for "the"; "piece" votes for wood, potassium and paper. The counts: after "of" one back 330, 9, 7, 6, 0; "piece" two back 1, 7, 6, 5, 0; "a" three back 41, 1, 4, 4, 1.
**Say:** the place is part of the input: one place back "piece" says "of"; two places back it says what the piece is made of. "of the" stands 330 times, "the of" never. The transformer, the kind of model published in 2017 that GPT-2 and the chat assistants are, adds a list of numbers for the place to the list of the word.
**If asked:** the text holds "a piece of" 28 times: potassium 4, paper 3, wood 1; the 7 of 51 for wood belongs to "piece of".
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Attention: a Weighted Mean of the **Rows**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_pair_score.svg">

<div>

<FormulaSteps steps="
  \text{piece} : \; 3 \times 1 + 0 \times 0 = 3
  \text{a} : \; 3 \times 0 + 0 \times 0 = 0
  \frac{e^{3}}{e^{0} + e^{3} + e^{0}} = \frac{20.09}{22.09} = 0.909
  \frac{e^{0}}{22.09} = \frac{1}{22.09} = 0.045
" />

<div class="note-text mt-md">Softmax turns the scores into weights for a mean of the rows.</div>

</div>

</div>

<div v-click="4">

<FormulaSteps class="mt-sm" steps="\text{potassium} : \; 0.045 \times 0.078 + 0.909 \times 0.316 + 0.045 \times 0.020 = 0.292" />

</div>

<!--
**Say:** in the mean, "the" falls from 0.94 to 0.13 and potassium rises from 0.02 to 0.29.
**Ask:** in "a piece of ___", which of the three words tells you the next one?
**Say:** the last word asks, every word answers. "of" asks with the two numbers (3, 0); "piece" holds (1, 0); "a" and "of" itself hold (0, 0): lists of the kind every word has, set by hand here. The multiply-and-add is the neuron's score. Softmax of 0, 3, 0 gives the weights 0.045, 0.909, 0.045; they add to 1, so the weighted sum is already the mean. The row of results: the 0.13, wood 0.34, potassium 0.29, paper 0.24, acid 0.00.
**Say:** the first choice is now wood; the text holds potassium, with 0.29. Its loss falls from −ln (7 ÷ 352) = 3.92 to −ln 0.292 = 1.23.
**Say:** here each word answers with a counted row, so that every number can be checked. In a trained model it answers with a list of numbers, and the scores of the next word are computed from the mixed list, as in the demo of two numbers.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Mean Loss against the Score of a **Pair**

<div class="note-text">The mean loss falls as the score rises.</div>

<AttentionLines src="p14_attention" context="piece" :score="3" :rules="true" class="fig-fill mt-sm" />

<!--
**Say:** weights computed from the lists fit both contexts.
**Do:** it opens on "a piece of", score 3: weights 0.045, 0.909, 0.045, mean loss 1.28 over the 8 places of the text (potassium 4, paper 3, wood 1). Score to 3.5: 1.25. To 0: three equal weights, 2.03. To 6: 1.21; it cannot go below 1.20. Back to 3.
**Ask:** before the switch: in "of the carbonic ___", which word should get the weight?
**Do:** switch to "of the carbonic": the 0.909 moves to the last word, acid 0.93, mean loss 0.07; at 0 it is 0.70. The lines "at the score 3" read, for potassium: 1.23 by the lists, 1.23 with the weight always two back, 3.33 always one back; for acid: 0.07, 0.88, 0.07.
**Say:** the 3 was set by hand; the downhill step would raise it. From 3 to 3.5 the mean loss falls from 1.28 to 1.25: the loss has a slope in the score, and the step that moved the four scores moves the lists that make it.
**Say:** −ln p of "acid" after "of the carbonic": 0.88 with the weight always two back, 0.07 by the lists. A fixed place is right in one of the two contexts. Weights computed from the lists are right in both: "carbonic" holds (0, 1) and asks (0, 3).
(~3 min)
-->

---
hideInToc: true
---

# The Parts of GPT-2, **Counted**

<div class="card card-primary pad-compact table-compact mt-sm">

| | Built in this lecture | GPT-2, the largest of four, 2019 |
|--|--|--|
| tokens | 2450 words | 50 257 pieces |
| numbers a token holds | 2 | 1600 |
| layers | one round of attention, by hand | 48 |
| trained numbers | 12 250 | 1.5 × 10⁹ |

</div>

<FormulaSteps class="mt-sm" steps="
  48 \times 12 \times 1600^2 = 1.47 \times 10^9
  1.47 \times 10^9 + 50\,257 \times 1600 = 1.55 \times 10^9
" />

<div class="note-text mt-sm">A parameter is a number set by training; a layer is one round of attention.</div>

<!--
**Say:** GPT-2: a language model OpenAI published in 2019 together with its trained numbers, so its parts can be counted. The paper has four sizes, 12 to 48 layers; these are the numbers of the largest.
**Say:** the same parts, more of each. A layer is one round: every token's list is mixed by attention with the lists before it, then passed through neurons; the lists that come out are the input of the next round. A round holds about 12 tables of 1600 × 1600 numbers: four for attention, eight for its neurons. 48 rounds: 1.47 × 10⁹. With the lists of the 50 257 pieces: 1.55 × 10⁹; the paper's table says 1542 million. The weights of the 50 257 sums are these same lists, used a second time, so they are counted once; the lecture's own model keeps two sets.
**Say:** the scores of the next token: here 2450 weighted sums of 2 numbers, in GPT-2 50 257 weighted sums of 1600. The context is what the model reads at once: 1 word here, 3 with attention; 1024 tokens in GPT-2. Every pair of them can have a score: 1024 × 1024 = 1 048 576 cells, half of them unused, because a token does not look ahead; and a round asks with several lists side by side (heads), each with such a table of its own. Faraday's six lectures are 33 236 words: at the last word, 32 212 are out of reach. GPT-2 was trained on 40 GB of text, about 220 000 times the six lectures.
**If asked:** 1024 tokens is the context of 2019; later models read more at once, and the documentation of the tool in use gives its number.
**If asked:** GPT-3, 2020: 96 layers, lists of 12 288 numbers, a context of 2048 tokens; 12 × 12 288² × 96 = 1.74 × 10¹¹, and the paper says 175.0 billion. Each parameter is about one multiply-add per token: the work a graphics card does side by side.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# A Chat **Assistant**

A language model that continues a question with an answer.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# The Scores Divided by a Temperature **T**

<FormulaSteps steps="
  \text{score} \div T = 5.799 \div 2 = 2.900
  e^{2.900} = \sqrt{330} = 18.17
" />

<div class="card card-primary pad-compact table-compact mt-md">

| T | the | wood | potassium | paper | two draws agree |
|--|--|--|--|--|--|
| 0.5 | 0.998 | 0.001 | 0.000 | 0.000 | 0.997 |
| 1 | 0.938 | 0.026 | 0.020 | 0.017 | 0.880 |
| 2 | 0.692 | 0.114 | 0.101 | 0.093 | 0.510 |

</div>

<div class="note-text mt-md">T divides every score before softmax. T = 2 takes the square roots of the counts.</div>

<!--
**Say:** the model does not write its first choice; it draws from the shares, as the counted model did. Before the draw every score is divided by T, the temperature. Half a power is a square root: 18.17 × 18.17 = 330, so e to half of 5.799 is 18.17. A low T sharpens the shares toward the first choice; a high T flattens them. T = 2 gives the square roots of 330, 9, 7, 6; T = 0.5 their squares.
**Say:** two draws give the same word with probability 0.9375² + 0.0256² + 0.0199² + 0.0170² = 0.880 at T = 1 and 0.510 at T = 2. Over a reply of many words two draws part: the same question, two answers.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Shares at Five **Temperatures**

<div class="note-text">Each chip is a temperature. “draw” writes twenty next words.</div>

<SoftmaxTemperature src="p14_text" prompt="of" :words="['the', 'wood', 'potassium', 'paper']" :scores="[5.799, 2.197, 1.946, 1.792]" :t="1" class="fig-fill mt-sm" />

<!--
**Ask:** before the chip 0.1: what does the model write after "of", every time?
**Do:** it opens on 0.938, 0.026, 0.020, 0.017; two draws agree with probability 0.880. Chip 0.1: the share of "the" is 1.000; "draw": twenty times "the". Chip 2: the 0.692, potassium 0.101; "draw": the 16, wood 1, potassium 1, paper 2; "draw" again: 15, 1, 1, 3.
**Say:** the same shares, two presses, two tallies: a reply is drawn. No temperature makes potassium the first choice: the order of the scores stays.
**If asked:** chip 3: 0.543, 0.164, 0.150, 0.143. Chip 0.5: the 0.998. At 1, two presses: 20, 0, 0, 0 and 17, 3, 0, 0.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# A Question Continued by Its **Answer**

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_chat_line.svg">

<div class="card card-primary pad-compact table-compact mt-sm">

| Training | What the model does after a question |
|--|--|
| Pretraining, on any text | continues it as any text |
| Instruction tuning: more training, on instructions and good answers | continues it with an answer |

</div>

<div class="note-text mt-sm">Question and answer are one text, continued token by token.</div>

<!--
**Say:** the figure is Lecture IV as printed: one of 88 question marks in the six lectures. The text itself continues a question with its answer. A pretrained model continues any text; more training on instructions paired with good answers makes it continue a question with an answer. The chat tool writes the question into one text; the model gives the shares of the next token, one is drawn and appended, and so on, until the token that means "end of text" is drawn.
**Say:** under the counted pairs the seven words of this answer have the shares 0.010, 0.217, 0.001, 1.000, 0.041, 0.318, 0.041: product 1.3 × 10⁻⁹, once in 780 million draws.
**If asked:** the answers used in instruction tuning are written by people; in a second step people rank the model's own answers, a second model is trained to predict the ranking, and the first is trained to raise that score (Ouyang et al., 2022).
(~1.5 min)
-->

---
hideInToc: true
---

# A Sentence Built from Pairs of the **Text**

<QuickCheck>
<template #task>

| oxygen does | does not | not support | support combustion |
|--|--|--|--|
| 1 of 122 | 29 of 59 | 1 of 230 | 2 of 3 |

The share of “oxygen does not support combustion” after “oxygen”, and whether the text holds the sentence.

</template>
<template #answer>

| Share | The text holds |
|--|--|
| 1 ÷ 122 × 29 ÷ 59 × 1 ÷ 230 × 2 ÷ 3 = 1.2 × 10⁻⁵ | “the nitrogen does not support combustion”; “this oxygen supports the combustion” |

</template>
</QuickCheck>

<!--
**Say:** every pair of the sentence stands in the text; the sentence does not, and it is false. With "nitrogen" in front the same four words have the share 7.5 × 10⁻⁵, and that sentence is Faraday's. After "not" the counted model no longer knows which gas the sentence began with. Attention can give weight to that first word. What comes out is still a share for every next word, and no number that says whether the sentence is true.
(~1 min)
-->

---
hideInToc: true
---

# The Parts of One Reply: Program, Output, **Answer**

<div class="card card-primary pad-compact table-compact mt-sm">

<v-clicks at="+0">

| Written by | Text (runs 1 and 2 of five, 22 December 2026) |
|--|--|
| the course, as a student types it | `Train a classifier for signal against background and report the accuracy`, the file given |
| the model, token by token | a program of 18 lines; near its end: `print('acc',accuracy_score(yt,pred),'auc',roc_auc_score(yt,p))` |
| the tool that ran the program | `acc 0.8415854545454545 auc 0.9100056899365148` |
| the model, token by token | 84.2% |
| the model, in run 2 | “300 iterations at most”; its program sets `max_iter=500` |

</v-clicks>

</div>

<div class="note-text mt-md">In a tool call the model writes a program; the tool runs it.</div>

<!--
**Say:** the tool appends the program's output to the text.
**Say:** unpacked, the file is 195.5 MB of text. The program read it, all of it; the model read what the program printed. The model writes text that is a program. The tool around the model, not the model, runs the program on the file and appends what it printed to the session's text. The model then continues that text: "84.2%" is 0.8415… read off the appended line.
**Say:** the number was computed by Python. The choices were drawn by the model: which rows to test on, which columns, which method. Five runs of this prompt gave 84.1 to 84.2%. The four of one model tested on two different sets of rows, the one of a smaller model on a third; three chose a cut on the rows they then scored.
**Say:** a number in a reply is as good as the printed line it was copied from. A sentence about the code is drawn like any other sentence: run 2 wrote "300 iterations at most" over code that sets 500.
(~2.5 min)
-->

---
hideInToc: true
---

# Five Things a Language Model Does, with **Checks**

<div class="card card-primary pad-compact table-compact mt-md">

| The model | Check |
|--|--|
| gives shares to words, no number for “true” | verify: open the source |
| draws every token | verify: ask five times |
| reads only its context | verify: count the rows yourself |
| writes digits as tokens, unless a tool computes | verify: find the printed line |
| chooses what the prompt left open | validate: ask which rows chose it |

</div>

<!--
**Say:** five things the model does, each seen in this lecture, and the check that follows from it. Seen today: "oxygen does not support combustion" at 1.2 × 10⁻⁵; two draws agree 0.880, and four runs of one model chose two sets of test rows; a file of 195.5 MB of which the model read the printed lines; 0.8415854545454545 printed by Python, copied as 84.2%; three of five runs chose a cut on the test rows. A statement is a likely continuation, not a lookup: open the source. A reply is drawn: ask more than once; one model alone chose two sets of test rows in four runs. It reads what is in its context, here what its program printed: count the rows yourself. Digits are tokens unless a program computed them: find the line the program printed. A choice comes with every answer and the reply may not name it: ask which rows, which columns, which cut.
**Say:** four of the five set the reply against what was asked for: verification. The last sets what was asked for against the question: validation.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# What the Classifier at 100% **Learned**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_answer.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| Check log | |
|--|--|
| predicted | no single cut far above 70% |
| verified | 100 000 of 100 000 test rows, counted again |
| validated | each column left out in turn: without `Weight` 69.7%; no recorded collision has it |

</div>

<div class="note-text mt-sm">Row <code>100000</code>, signal: ŷ = 0.40 on 30 columns, 0.79 with <code>Weight</code>.</div>

</div>

</div>

<!--
**Say:** every bar is a rule built today, on the same 100 000 test rows: 66.0, 69.7, 72.3, 71.7, 75.1, 95.1, 100.0%. The rule at 100% is one cut, on `Weight`, a column no recorded collision has.
**Say:** the check log: the prediction is for a cut without `Weight`; the count and the 31 columns left out in turn are for the one cut at 100%.
**Say:** the row of slide 6: the cut, the neuron by hand, the trained neuron and the 30 columns all call it background (ŷ = 0.34, 0.24, 0.27, 0.40). With `Weight` its product alone is −11.14 × (−0.877) = +9.77, and ŷ is 0.79; the cut on `Weight` calls it signal, 0.00081 < 0.01. That is what the rule at 100% learned.
(~1.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Cut | count the four cells of a cut, compare an accuracy with the baseline |
| Neuron | push a row through u and the sigmoid, compute its loss, make one update, count what is kept in recorded collisions, find a column that leaks the label |
| Model | turn counts of next words into shares, compute softmax and the loss of a word, make one step on the scores, read a word's two numbers, compute a weighted mean of rows |
| Assistant | compute shares at a temperature, say which part of a reply the model wrote and which a tool computed, name the check for each, and its kind |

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
  \ln \, (p_1 \times p_2 \times \ldots \times p_N) = \ln \, p_1 + \ln \, p_2 + \ldots + \ln \, p_N
  \text{loss} = −\frac{\ln \, p_1 + \ldots + \ln \, p_N}{N}
" />

<div class="note-text mt-md">Three rows: 0.343 × 0.762 × 0.643 = 0.168; −ln 0.168 = 1.78. All 250 000 rows: mean 0.576 at the cut of 30 GeV.</div>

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
(~0 min)
-->

---
hideInToc: true
class: fill
---

# A Mass Window Needs Two **Cuts**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p14_window.svg">

<div class="card card-primary pad-compact table-compact">

| Rule on `DER_mass_MMC` | right |
|--|--|
| one cut, above 107.8 GeV | 67.9% |
| window, 110 to 155 GeV | 75.2% |

</div>

</div>

<div class="note-text mt-sm">Three neurons: “above 110”, “above 155”, “the first and not the second”. −999.0 lies below both cuts.</div>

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

# The Perceptron **Rule**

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

# Classifiers in the Challenge and in **Triggers**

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
| $\sqrt{n} \div N$ for one block | 0.0184 |
| $\sqrt{n} \div N \times \sqrt{1 - 0.5777}$ | 0.0119 |

</div>

<div class="note-text mt-md">

n cannot exceed N: a large share scatters less than $\sqrt{n} \div N$ says. Blocks in file order scatter more: 0.0140.

</div>

---
hideInToc: true
---

# A Straight Line Has the Same **Update**

<div class="note-text">Row <code>100000</code>, y = 1, x₁ = 51.655 GeV; the line ŷ = a x₁ + b.</div>

<FormulaSteps class="mt-md" steps="
  {a = 0, \; b = 0.5} : \quad (y − \hat{y})^2 = 0.25
  {a + 0.0001} : \quad (y − \hat{y})^2 = 0.24486
  \text{slope} = (0.24486 − 0.25) \div 0.0001 = −51.4
  −2 (y − \hat{y}) x_1 = −2 \times 0.5 \times 51.655 = −51.7
  a \leftarrow a + \eta \times 2 (y − \hat{y}) x_1
" />

<div class="note-text mt-md">The 2 goes into η: the miss times the input, as for the neuron.</div>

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

| 0.909 goes to | potassium | acid |
|--|--|--|
| always two back | 1.23 | 0.88 |
| always one back | 3.33 | 0.07 |
| the word that matches | 1.23 | 0.07 |

</div>

</div>

<FormulaSteps class="mt-md" steps="
  \text{acid, two back} : \; 0.045 \times 0.09 + 0.909 \times 0.40 + 0.045 \times 1 = 0.413
  −\ln \, 0.413 = 0.88
" />

<div class="note-text mt-md">“carbonic” holds (0, 1) and asks (0, 3): its score with itself is 3, with “of” and “the” 0.</div>

<!--
**Say:** loss of a word: −ln p, for the word the text holds. "of the carbonic" stands five times in the text, each time before "acid"; here the last word decides, in "a piece of" the word before it. The shares of wood, potassium and paper are 0 in all three rows.
**Say:** a fixed weight is right in one of the two contexts. With attention the weights are computed from the words, so the same number lists serve both.
(~0 min)
-->

---
hideInToc: true
---

# Two and Eight Numbers per Word, on Lecture **VI**

<div class="card card-primary pad-compact table-compact mt-md">

| Trained on Lectures I–V | numbers | mean loss on I–V | on Lecture VI |
|--|--|--|--|
| equal shares | 0 | 7.80 | 7.80 |
| counted pairs | 13 097 | 3.09 | no value: 2412 of 6022 pairs never seen |
| two numbers per word, 300 passes | 12 250 | 5.01 | 5.43 |
| two numbers per word, 3000 passes | 12 250 | 4.81 | 5.60 |
| eight numbers per word, 300 passes | 41 650 | 4.51 | 5.16 |
| eight numbers per word, 3000 passes | 41 650 | 3.90 | 5.77 |

</div>

<div class="note-text mt-md">More numbers and passes fit Lectures I–V better. On Lecture VI the loss is lower after 300 passes than after 3000.</div>

<!--
**Say:** after 1000 passes on Lecture VI: 5.48 with two numbers per word, 5.36 with eight, both between the two rows of the table. A model is judged on text no step has seen, as the neuron is on the test rows.
(~0 min)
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
| 3 | 84.1%, 84.2% | `b`, then `v` | 66.0%, 65.8% | ROC area 0.909, 0.911 |
| 4 | 84.2% | `v`, 450 000 | 65.8% | AMS 3.56, cut picked on the test rows |
| 5 | 84.2% | `v`, 450 000 | 65.8% | AMS 3.56, cut picked on the test rows |

</div>

<div class="note-text mt-md">Run 3: a smaller model. All five: 30 columns, <code>Weight</code> left out. ± of a share near 0.84 of 450 000 rows: 0.0005; the five lie within 0.001.</div>

<!--
**Say:** the same method five times, so the accuracies agree to 0.001; what changed is the test rows chosen and what else came with the number. Runs 1, 2, 4 and 5 are one model and still chose two sets of rows; the third set, run 3's, may come from the smaller model. A reply is drawn word by word, as on the slide "The Shares at Five Temperatures", so ask more than once.
**If asked:** run 3 wrote 0.659 for "always background" on the `v` rows; its program printed 0.6585, the count is 296 317 ÷ 450 000 = 0.65848, so 65.8%: 0.659 is a number rounded twice.
**Say:** ± = √n ÷ N × √(1 − share) = √378 900 ÷ 450 000 × √0.158 = 0.0014 × 0.40 = 0.0005.
**If asked:** AMS is the challenge's own score, a significance from the weighted signal and background kept; a cut chosen on the rows it is scored on gives an optimistic value. The winning entry of 2014 had 3.806 on the `v` rows (Adam-Bourdarios et al., 2015, Table 2): it can be set beside runs 4 and 5, which used `v` alone, not beside run 2's 4.99 (`b` + `v`; whether that run rescaled its weights was not checked).
(~0 min)
-->

---
hideInToc: true
---

# The Course's Recorded Checks, by **Kind**

<div class="card card-primary pad-compact table-compact mt-sm">

| Kind | Check | Recorded |
|--|--|--|
| verification | the machine's rows again by hand | the same each time: 24.7 °C, 427.35 ppm, 43.92 mm, ± 7.9 km/s, +0.054 °C per decade, 1.18 °C |
| | a second method, a count | 1403 by three methods; a halving search on an unsorted list missed 11 |
| | a known answer | 1.499 for 1.5; 20 001 for 20 000; 0.00 °C for 0 |
| | each step and sentence | one found wrong in five runs; the number stood |
| <span v-click="1">validation</span> | <span v-click="1">which rows</span> | <span v-click="1">42 717, 42 439 or 42 661 values kept; three sets of test rows in five runs</span> |
| | <span v-click="1">which definition</span> | <span v-click="1">which hour; a decade of 22 months; lines or ids</span> |
| | <span v-click="1">which years, which ±</span> | <span v-click="1">from 1881, unasked, 3 of 3; two standard errors, 2 of 3</span> |
| | <span v-click="1">which reference</span> | <span v-click="1">vacuum for air, 3 of 3; two periods seen, 3 of 3</span> |
| | <span v-click="1">which model</span> | <span v-click="1">yields from 21 281 to 26 740</span> |

</div>

<div class="note-text mt-sm">46 runs of Claude, in two sizes, three or five of each prompt: counts of what was seen, not rates.</div>

<!--
**Say:** the checks of the whole course, by kind; the upper rows first. In all 46 runs code ran, so the arithmetic was Python's; where the machine's rows were done again by hand, the number came back. A wrong step or sentence was found in five runs, and the number did not show it: a flag read at the wrong place, "every line has a time" (two runs), a script changed unasked, "300 iterations" for a code that sets 500.
**Do:** click: the lower rows.
**Say:** where the hand's number and the machine's differed, the prompt had left a choice open: the rows, the hour, the decade, the years, the reference, the model. A tool can be told each of these and can be asked to report them; which of them the question needs is not in the file. That is what a specification says, and what the line "Validated" of `AI_USE.md` records. In your talk, each number comes with both lines.
**If asked:** two runs carried an open choice out badly: a fit whose wider Gaussian ran to the limit its own code had set (26 740 for 20 993), and an agent session that rewrote a script nobody had asked about. The lectures of each row are on the workbook page "Course map of the checks".
(~1.5 min)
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

---
hideInToc: true
---

<MCQ
  question="Three words of context get the scores 0, 0 and 3. What are their weights?"
  :options="['0.045, 0.045, 0.909', '0, 0, 1', '0.333 each', '0.25, 0.25, 0.5']"
  :correct="0"
  explanation="e to the 3 is 20.09 and e to the 0 is 1: 20.09 ÷ 22.09 = 0.909, 1 ÷ 22.09 = 0.045."
/>

---
hideInToc: true
---

<MCQ
  question="A reply shows its code, the output `acc 0.8416` and the sentence: accuracy 84.2%, 300 iterations. Which part did Python compute?"
  :options="['The 0.8416 of the output', 'Both numbers of the sentence', 'The 300', 'Nothing']"
  :correct="0"
  explanation="Python printed the output. The sentence was written by the model, token by token: its 84.2% is copied from the output, its 300 is checked against the code."
/>
