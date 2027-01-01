---
layout: cover
title: "Machine Learning: from a Threshold to a Language Model"
aims: [tool-agnosticism, reproducibility]
---

<!--
**Say:** one file of simulated collisions, labelled signal or background, and one book. From a single cut to one neuron; then the same neuron once for every word, up to the reply of a chat assistant.
**Before the lecture:** run the prompt of slide 30 in five new chats, the file attached (lecture page); open opendata.cern.ch/record/328 for slide 32; room on the board for two scores (slide 41).
**If late, skip in this order:** 50 the layers and trained numbers of GPT-2 (2 min), 39 counts and shares of the next word (1.5), 53 the shares at five temperatures (3), 33 rows right at each cut (1.5), the cost press on 11 (1): 9 min.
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
**Say:** a selection kept some rows and lost others; today the numbers of the rule that selects are found from rows with a known label, step by step.
**Say:** ATLAS is one of the four large detectors of the LHC at CERN. The collisions are simulated, so the label of every row is known. `-999.0` means "cannot be computed for this collision", not a failed reading.
**Say:** 250 000 rows build the rules: the training rows. 100 000 other rows are never used in a step and measure the result: the test rows.
**If asked:** `DER_mass_MMC` has a mean of −48.8 GeV with the marks and 121.9 GeV without.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Accuracy of Two Rules on 100 000 **Rows**

<div class="note-text">Accuracy is the share of rows a rule labels right, here of 100 000 test rows.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_opening.svg">

<!--
**Say:** test rows: no rule was built on them; they only count.
**Ask:** what did the second rule learn, and how can one tell? Hands up: who trusts the second number? (Left open: slide 58 answers it.)
**Say:** both bars are counted on the same 100 000 rows: "always background" is right on 65 975 of them.
For the lecturer: the second rule is the best single cut over the 30 columns and `Weight`, found on the training rows; the deck answers it on the slide "What the Classifier at 100% Learned".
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
**Say:** signal is a Higgs boson decaying to two tau leptons, one seen as an electron or muon (the lepton), one as hadrons; the background is mostly Z bosons decaying to two taus, top pairs, and W bosons with jets, narrow sprays of hadrons. A W gives a transverse mass up to about 80 GeV.
**Say:** a feature is a column given to the rule; the label is the column it has to produce; the classifier is the rule. Two of the 30 columns carry the lecture; both have a value on every row. The transverse mass is a mass computed from the lepton and the missing momentum; the tau momentum is the tau's momentum across the beam.
**If asked:** the transverse mass is √(2 p<sub>lep</sub> p<sub>miss</sub> (1 − cos Δφ)), from the two momenta across the beam and the angle Δφ between them. Row 100000: 51.626 and 16.824 GeV, Δφ = 2.137 radians, cos Δφ = −0.536: √(1737.1 × 1.536) = 51.66 GeV; the file has 51.655, as these inputs are rounded. For a lepton and a neutrino from one W it stays at or below the W mass, 80 GeV, apart from the W's width and the resolution.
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

<div class="note-text mt-md">A baseline rule ignores the features. Rules are built on the 250 000 training rows.</div>

<!--
**Say:** the baseline is the accuracy of a rule that ignores the features. Here baseline means that accuracy, not a reference period.
**Say:** on the 100 000 other rows the same rule gives 0.660, the first bar of the opening.
**Ask:** a model is right on 70% of the rows. Good? (4 points above always background, 65.7%: not much.)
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
**If asked:** where √(1 − share) comes from: a row counts 1 with probability p, else 0. Its mean squared distance from p is p (1 − p)² + (1 − p) p² = p (1 − p). N independent rows add to N p (1 − p) = n (1 − p); the root, divided by N, is the expression.
**If asked:** 50 random blocks of 5000 rows scatter by 0.0115; the expression gives 0.0119, √n ÷ N alone 0.0184 (For the Curious).
(~2.5 min)
-->

---
hideInToc: true
---

# The Cut Moved to 60 **GeV**

<QuickCheck>
<template #task>

| At 60 GeV | kept | all |
|--|--|--|
| signal | 73 445 | 85 667 |
| background | 80 761 | 164 333 |

The three shares, and the rows right.

</template>
<template #answer>

| Efficiency | False-alarm rate | Purity | Right |
|--|--|--|--|
| 0.578 → 0.857 | 0.240 → 0.491 | 0.557 → 0.476 | 62.8%, below the baseline |

</template>
</QuickCheck>

<!--
**Say:** purity: 73 445 ÷ (73 445 + 80 761); rows right: signal kept plus background removed, 73 445 + 83 572.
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
**Say:** most rows right at 28.4 GeV: 174 556, 69.8%. No single cut on any of the 30 columns does better: at best 69 733 of 100 000 test rows.
**Do:** drag the cut to 40 GeV: 68.9% right.
**Do:** skip if late: the cost of a miss to 5: the cheapest cut moves to 66.7 GeV, cost 139 295.
**Say:** no cut empties both wrong cells: the two histograms overlap. Which cut is best depends on the two costs.
**Ask:** which cost is higher for a trigger, which for a claimed discovery? (A trigger decides which collisions are recorded and loses a missed one for ever: a miss costs more. A discovery: a false alarm costs more.)
**If asked:** 20 GeV: 0.430, 0.168, 0.571, 69.4%. Cost = signal lost × cost of a miss + false alarms × cost of a false alarm.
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

# The Line on Which the Score Is **Zero**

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
**Do:** it opens on the cut at 30 GeV: 174 402 right; row 100000 ringed, u = −0.650.
**Do:** press "by hand": 180 403 right; u = −1.144.
**Do:** click another row: its u.
**Ask:** can any line put the two colours on two sides? (No: they overlap; the best line here still leaves 28% of the rows wrong.)
**If asked:** "doubled" (−0.06, 0.08, −1.8): the same line, the same rows right. "trained": 178 914, u = −0.988. "always background": 164 333.
(~4 min)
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
**Say:** the other bins: 10–20 GeV 0.55, 20–30 0.52, 30–40 0.45, 40–50 0.37, 60–70 0.18, 70–80 0.11. Row 100000 lies in the bold bin. The share per bin is P(signal | 50 to 60 GeV), the probability of signal given that x₁ lies in this bin, by counting: 6100 of 21 929. The neuron should give a number between 0 and 1 that follows these shares.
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

<div class="note-text mt-md">ŷ = sigmoid(u), the neuron's probability of signal, is 0.343 for row <code>100000</code>.</div>

</div>

</div>

<!--
**Say:** the bin of row 100000 holds 0.28.
**Say:** at u = −2, 0, 2 the sigmoid gives 1 ÷ 8.39 = 0.12, 1 ÷ 2 = 0.50, 1 ÷ 1.135 = 0.88.
**Say:** ŷ is read "y hat": computed by the model. y is the label: 1 for signal, 0 for background. 1 + e to the −u is never below 1, so ŷ stays between 0 and 1. The step said 0 for this row; the sigmoid says 0.343. σ stays the width of a Gaussian, so the function is written as a word.
**If asked:** why this function? Solved for u it reads u = ln(ŷ ÷ (1 − ŷ)), the ln of signal to background: ln(0.343 ÷ 0.657) = −0.650. The neuron assumes that this ln is a straight sum of the columns. That is exact for two Gaussian clouds of the same shape; here it is an approximation, and the next demo shows where it fails.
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
**Say:** dots: the share of signal per 10 GeV of the 250 000 training rows; curve: ŷ = sigmoid(w₁ x₁ + b), with w₂ = 0.
**Do:** it opens on the step of the cut at 30 GeV; the bin of row 100000 holds 0.28.
**Do:** press "sigmoid": row 100000 gets 0.343.
**Ask:** where is ŷ = 0.5 for w₁ = −0.03, b = 0.9? (u = 0: x₁ = 0.9 ÷ 0.03 = 30 GeV.)
**Do:** w₁ to −0.06: ŷ = 0.5 moves to 15 GeV.
**Do:** press "trained on x₁": ŷ = 0.5 at 20.3 GeV; row 100000 gets 0.296.
**If asked:** moving w₁ while the step is shown switches the view to the sigmoid. Trained on x₁: w₁ = −0.0276, b = 0.559, mean loss 0.5696 against 0.5759. Above 90 GeV the shares rise again; one sigmoid cannot follow them (For the Curious).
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
**Say:** p is ŷ for a signal row and 1 − ŷ for a background row: row 100001 has ŷ = 0.238, so p = 0.762. Losses of rows add. The rows are separate collisions, independent of each other, so the probability that all three labels come out right is the product of the three. The best weights make this product largest; ln turns it into a sum, and the minus turns "largest" into "smallest". Row 100000 is the row the cut gets wrong: it carries 1.070 of the 1.78.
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
**Ask:** row 100000 is signal with ŷ = 0.343: which way must w₁ move? (Up, toward 0: ŷ must rise, and x₁ is positive.)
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
**Say:** the first eight rows start from the cut at 30 GeV (w₁ = −0.03, w₂ = 0, b = 0.9), and each asks for its own step. The mean is small: a gain for one row is a loss for another.
**Say:** the slope of a mean loss is the mean of the slopes, so the mean step is downhill for all eight together.
**Ask:** why is the walk in GeV so slow? (The input multiplies the step: x₁ reaches 969 and the input of b is 1, so one η cannot suit both.)
**If asked:** x₁ and y − ŷ of the other seven: 68.768, −0.238; 162.172, −0.019; 81.417, −0.176; 16.915, −0.597; 13.550, −0.621; 28.862, 0.491; 10.418, 0.357. Mean for w₂ −0.12, for b −0.018. All 250 000 rows, η = 0.0001: mean loss 0.5759 → 0.5701 in 20 000 passes.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean Loss after Each **Pass**

<div class="note-text">A pass is one mean step on columns rescaled to mean 0 and standard deviation 1.</div>

<PerceptronPlayground src="p14_points" mode="train" run="rescaled" :pass="0" row="100000" class="fig-fill mt-sm" />

<!--
**Ask:** which reaches the lower loss first: rescaled, from 0, with η = 0.5, or in GeV, from the cut, with η = 0.0001? (Rescaled: below the GeV run's final 0.5701 after 11 passes.)
**Do:** it opens on "rescaled", pass 0: loss 0.693 = −ln 0.5.
**Do:** play: 0.5527 at 3000 passes.
**Do:** press "in GeV": 0.5701 after 20 000 passes.
**Say:** rescaled: x₁ minus its mean, 49.240 GeV, divided by its standard deviation (the typical distance from the mean), 35.345 GeV; row 100000: 0.068. Then one η suits all three numbers.
**Say:** rows right: 179 629 after one pass, 178 924 at the end. The loss keeps falling while the count falls: rows right do not follow the loss.
**If asked:** back in GeV, w₁ and w₂ divided by the standard deviations, b corrected by the means: −0.0257, 0.0201, −0.316. 178 914 with the weights rounded as printed. x₂: mean 38.707, standard deviation 22.412.
**If asked:** can the walk end in a wrong valley? Not for one neuron: the slope of each row's loss changes by ŷ (1 − ŷ) x₁² per unit of w₁, never negative, and the same holds along every direction, so the loss has one valley. The run in GeV has not reached its bottom yet: 0.5701 against 0.5527.
(~4 min)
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
**Say:** the figure: the rows sorted by u into seven groups; across, the mean ŷ of the group; up, the counted share of signal. On the dashed line the two agree.
**Say:** by hand, 21 353 rows get ŷ of 0.85 on average, and 0.66 of them are signal: ŷ is too high.
**If asked:** the loss split by rows, the test counts and the groups are on the lecture page.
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
**Prepared:** the prompt run in five new chats before the lecture (lecture page, "For the lecturer").
**Say:** five new sessions on 22 December 2026, the file given; run 3 a smaller model, the other four one model. Each ran code: boosted trees (many small cuts added up) on the 30 columns, `Weight` and `KaggleWeight` (how many recorded collisions a row stands for) left out, `-999.0` as missing, the baseline given. Three of the five said why the weights stay out; run 2: "The weights are derived from the label, so using them would leak the answer."
**Say:** check the test rows. Each run chose its own: our 100 000 test rows with 450 000 others of the file, the two sets apart, or the 450 000 only. Only run 3 gave a number for our 100 000 test rows: 84.1%, beside our 75.1%. Three picked a cut on the test rows and reported a score from it.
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
**Prepared:** opendata.cern.ch/record/328 open in a tab.
**Say:** N is a sum of `KaggleWeight`: the test rows' `Weight` times 8.21 for signal, 8.14 for background, so that these 100 000 rows stand for all 692 and 411 000 collisions.
**Say:** two kept rows in three are signal (0.666), but only 1 kept collision in 85 is a Higgs boson: the rows of the file are not in the proportion of recorded collisions. `Weight` is used to count a result; a rule may not read it.
**Say:** √N<sub>bkg</sub> = 170 is the scatter of the background count; 342 is 2.0 times that. This ratio is the significance z, the excess divided by its scatter, with the background known exactly (simulated, not measured beside the signal).
**If asked:** how exact? The 9140 background rows behind 28 889 scatter by √(sum of the squared weights) = 404, more than 170: a result needs many more simulated rows. Summed by `Weight` itself the kept rows give 41.6 and 3547.1.
**If asked:** and if the expected background is wrong by 1%? That is 289 collisions, more than the 170: √(170² + 289²) = 335, and 342 ÷ 335 = 1.0. With 1 signal in 85, the background must be known to well under 1%.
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
**Skip if late.**
**Ask:** does the cut with the most rows right also give the largest N<sub>sig</sub> ÷ √N<sub>bkg</sub>? (No: the largest, 2.05, is at 0.41, with 74 688 rows right against 75 058 at 0.5.)
**Do:** cut to 0.41: N<sub>sig</sub> ÷ √N<sub>bkg</sub> = 2.05.
**Say:** a search counts kept collisions against the scatter of the background, not rows right.
**Say:** the 0.41 is read off the test rows, which makes its 2.05 slightly too good. Chosen on the training rows the cut is 0.40, and the test rows then give 2.04.
**If asked:** at 0.3: 1.93; at 0.7: 70 815 right.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The **Scores** with and without `Weight`

<div class="note-text">Adding <code>Weight</code> takes 75 058 rows right to 95 091; its rescaled weight is −11.1.</div>

<ThresholdCounts src="p14_scores" set="neuron30" alt="neuron30_weight" :cut="0.5" class="fig-fill mt-sm" />

<!--
**Do:** at 0.5, press "add Weight": the histograms part; 95 091 right. N<sub>sig</sub> ÷ √N<sub>bkg</sub> shows "–": a recorded collision has no `Weight`.
**Say:** the test rows hold `Weight` too, so they cannot show the leak. The next largest weight is 0.76.
**If asked:** 94 150 after 1000 passes, 95 091 after 3000, and still rising. Signal lost 646, false alarms 4263.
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
**Say:** six lectures Michael Faraday gave to a young audience at the Royal Institution. The rule that makes the words: lower case, a word is a run of letters. A text has no mark for "unknown": a pair it never holds has the count 0.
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
**Say:** 2450 different words, so 2450 ids, in order of first appearance: lecture 0, i 1, a 2, … duty 2449. A model reads ids, not letters. The difference of two ids, 1428 − 31, means nothing.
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

# Counts and Shares of the Next **Word**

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
**Skip if late.**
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
**Do:** it opens on "of": eight bars, from the 330, a 63, this 58, then "… 220 more".
**Do:** button "piece": one long bar, "of", 51 of 57.
**Ask:** what will "most frequent" write after "because"? (A loop: "because the air and the air and the air …".)
**Do:** "because", then "generate" on "most frequent": the loop.
**Do:** switch to "drawn", then "generate": a new line at each press.
**Say:** a table of these counts that writes text is called the counted model from here on. In the drawn line every pair of neighbouring words stands in the text; the line as a whole does not.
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
**Props:** none; room on the board for two scores, the room's places right of 7 and the counted model's.
**Do:** one click per word. The blank stands first; one row of seats says the next word aloud; the click shows the text's word, the counted model's and the next blank.
**Say:** the counted model is right at 2 of 7 places.
**Ask:** at "in the ___": which words did the room use that the counted model cannot see? (The earlier ones, "potassium", "oxygen", "water": the model reads only "the" and says "air".)
**Say:** "finds" stands once in the text, before "oxygen": the counted model gives it the share 1, from one place.
(~5 min)
-->

---
hideInToc: true
class: fill
---

# The Next Word after One and after Two Words of **Context**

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
**Say:** the same division works for any number of classes. For the next word there are 2450, one neuron each, all reading the same input. After "of" the text holds the 330, potassium 7, 226 other words 819, of 1156.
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
**Say:** the update of the neuron, the miss times the input, for four neurons at once. The input is 1 ("the last word is of") and η = 1, so the new score is the miss.
**Say:** the miss of "the": its share in the text minus the model's, 0.938 − 0.250 = 0.688.
**Say:** the mean loss: 1.386 with equal shares, 0.846 after one step, 0.302 after 1000 steps, and no lower: the shares are then the text's. Pretraining is this step on the mean loss of the next word.
**If asked:** the nudge: the score of "the" up by 0.01 takes the mean loss from 1.3863 to 1.3794, a slope of −0.69, minus the miss. The 0.688 place by place: (330 × 0.750 − 22 × 0.250) ÷ 352. After 1000 steps the scores are the ln of the counts up to one constant: 2.8656 − (−1.1417) = 4.007 = ln 330 − ln 6. A word that never follows "of" has a share that falls for ever and never reaches 0.
**If asked:** why the slope is minus the miss: the loss of one place is −score of its word + ln(sum of all e<sup>score</sup>). Raising a score by a little changes the second part by e<sup>score</sup> ÷ sum, the share, and the first by −1 if it is the word of the text: share − 1 or share − 0.
**If asked:** why no lower than 0.302: that is the loss when the shares are the text's own, −Σ share × ln share = 0.061 + 0.094 + 0.078 + 0.069 = 0.302.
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
**Say:** the neuron of the collisions, 2450 times, one for each next word. Its two inputs are two trained numbers of the word before; the scores go through softmax.
**Do:** it opens after 3000 passes on "will": nearest may, would, must, cannot, should, can.
**Do:** pass 0: one clump, mean loss 7.80; back to 3000: 4.86.
**Do:** chip "of", then "next word": u of "the" = 8.889, written out.
**Do:** chip "because", then "draw": one word drawn and appended.
**Say:** words followed by the same words end up near each other; the model was given no list of verbs.
**Say:** 12 250 numbers in place of a table of 6.0 × 10⁶ cells; mean loss 4.86 against 3.16 for the counted pairs.
**If asked:** "decompose" before "water": counted share 1, the two numbers 0.038. Trained on Lectures I–V, tried on VI: 5.43 after 300 passes, 5.60 after 3000 (For the Curious). x₁ of "of" up by 0.01: u of "the" up by 0.030; w₁ up by 0.01: up by 0.002.
(~5 min)
-->

---
hideInToc: true
class: fill
---

# The Next Word Counted from Each of Three Earlier **Words**

<img class="fig fig-fill mt-sm" src="/figures/viz_p14_three_rows.svg">

<div class="note-text mt-sm">Two places after “piece”, the largest counts are those of wood, potassium and paper.</div>

<!--
**Say:** the two trained numbers belong to the last word alone; the earlier words are not read. The figure counts the next word at each distance; one back, "piece" is followed by "of", 51 of 57; two back, by wood 7, potassium 6, paper 5. After "of" alone "the" leads; two places after "piece", wood, potassium and paper. The counts: after "of" one back 330, 9, 7, 6, 0; "piece" two back 1, 7, 6, 5, 0; "a" three back 41, 1, 4, 4, 1.
**Say:** the place is part of the input: one place after "piece" stands "of"; two places after it, what the piece is made of. "of the" stands 330 times, "the of" never. The transformer, the kind of model published in 2017 that GPT-2, a language model of 2019, and the chat assistants are, adds a list of numbers for the place to the list of the word.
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
**Ask:** in "a piece of ___", which of the three words tells you the next one? ("piece": it says what the piece is made of.)
**Say:** each word has two lists of two numbers, the one it asks with and the one it holds. "of" asks with (3, 0); "piece" holds (1, 0); "a" and "of" hold (0, 0), set by hand here. Multiplied and added, they give the score of a pair: 3 for "of" with "piece", 0 for the others. Softmax of 0, 3, 0 gives the weights 0.045, 0.909, 0.045.
**Say:** each row is shared out over the five words: "a" 4 of 51 = 0.078, "piece" 6 of 19 = 0.316, "of" 7 of 352 = 0.020.
**Say:** in the mean, "the" falls from 0.94 to 0.13 and potassium rises from 0.02 to 0.29; the first choice is now wood, 0.34. The loss of potassium falls from 3.92 to 1.23.
**If asked:** in a trained model each word answers with a list of numbers, and the next word's scores are computed from the mixed list.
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
**Do:** it opens on "a piece of", score 3: mean loss 1.28.
**Do:** score to 0: equal weights, 2.03; to 6: 1.21. Back to 3.
**Ask:** in "of the carbonic ___", which word should get the weight? ("carbonic", the last word: carbonic acid.)
**Do:** switch to "of the carbonic": the 0.909 moves to the last word; acid 0.93, mean loss 0.07.
**Say:** the loss has a slope in the score, so the downhill step would raise the 3 and move the lists that make it.
**Say:** a fixed place is right in one of the two contexts; weights computed from the lists are right in both.
**If asked:** the 8 places are those of the 28 "a piece of" where one of the five words follows (potassium 4, paper 3, wood 1). −ln p of "acid": 0.88 with the weight always two back, 0.07 by the lists. The loss cannot go below 1.20.
(~4 min)
-->

---
hideInToc: true
---

# Layers and Trained Numbers of **GPT-2**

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
**Skip if late.**
**Say:** GPT-2: a language model OpenAI published in 2019 with its trained numbers, so its parts can be counted; these are the numbers of the largest of its four sizes.
**Say:** a layer is attention, then neurons: about 12 tables of 1600 × 1600 numbers; × 48 layers = 1.47 × 10⁹; with the lists of the 50 257 pieces, 1.55 × 10⁹. The paper says 1542 million.
**Say:** context: 1 word here, 3 with attention, 1024 tokens in GPT-2.
**If asked:** the 50 257 sums reuse the pieces' lists, so they are counted once. A round asks with several lists side by side (heads). GPT-2 was trained on 40 GB of text. GPT-3, 2020: 96 layers, lists of 12 288 numbers, 12 × 12 288² × 96 = 1.74 × 10¹¹; the paper says 175.0 billion. Later models read more at once; the tool's documentation gives its number.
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
**Skip if late.** (Its point, a reply is drawn, is said on the slide before.)
**Ask:** before the chip 0.1: what does the model write after "of", every time? ("the": its share becomes 1.000.)
**Do:** chip 0.1, then "draw": twenty times "the".
**Do:** chip 2, then "draw": about 16 times "the", the rest the three others; "draw" again: another tally.
**Say:** a reply is drawn. No temperature makes potassium the first choice: the order of the scores stays.
**If asked:** chip 3: 0.543, 0.164, 0.150, 0.143; chip 0.5: the 0.998.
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
**Say:** unpacked, the file is 195.5 MB of text. The program read all of it; the model read what the program printed. The tool, not the model, runs the program and appends the output to the session's text; "84.2%" is 0.8415… read off that line.
**Say:** the number was computed by Python; the choices were drawn by the model: which rows, which columns, which method. Three of five runs chose a cut on the rows they then scored.
**Say:** a sentence about the code is drawn like any other: run 2 wrote "300 iterations at most" over code that sets 500. An iteration here adds one tree.
**If asked:** auc: the area under the ROC curve (For the Curious); 1 for a perfect rule, 0.5 for one that ignores the features.
(~2.5 min)
-->

---
hideInToc: true
---

# Checks for the Reply of a Language **Model**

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
**Say:** one line per row, each seen today:
**Say:** 1.2 × 10⁻⁵ for a false sentence → open the source.
**Say:** two draws agree 0.880; four runs chose two sets of rows → ask five times.
**Say:** the program read 195.5 MB, the model read the printed lines → count the rows yourself.
**Say:** 0.8415… copied as 84.2% → find the printed line.
**Say:** three of five chose a cut on the test rows → ask which rows.
**Say:** the first four set the reply against what was asked for: verification. The last sets what was asked for against the question: validation.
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
**Say:** the check log: the prediction (slide 11: no single cut above 69 733) is for a cut without `Weight`; the count, and the 30 columns and `Weight` left out in turn, are for the one cut at 100%.
**Say:** the row of "The Columns of One Collision": the cut, the neuron by hand, the trained neuron and the 30 columns all call it background (ŷ = 0.34, 0.24, 0.27, 0.40). With `Weight` its product alone is −11.14 × (−0.877) = +9.77, and ŷ is 0.79; the cut on `Weight` calls it signal, 0.00081 < 0.01.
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
**If asked:** in letters, for y = 1: the slope of −ln ŷ is −1 ÷ ŷ; that of ŷ = 1 ÷ (1 + e<sup>−u</sup>) is e<sup>−u</sup> ÷ (1 + e<sup>−u</sup>)² = ŷ (1 − ŷ) = 1.916 ÷ 2.916² = 0.225. The ŷ cancels: −(1 − ŷ) x₁. For y = 0 the loss is −ln(1 − ŷ), its slope 1 ÷ (1 − ŷ), and the product is ŷ x₁. Both are −(y − ŷ) x₁.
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

<div class="note-text">The four corner points (0, 0), (0, 1), (1, 0), (1, 1), not rows of the ATLAS file: signal where exactly one input is 1. Loss 0.696 → 0.003. The buttons' h₁, h₂: the outputs of the two hidden neurons, which the third neuron reads.</div>

<Explain3D name="xor-ridge" class="fig-fill mt-sm" />

<!--
**If asked:** why one neuron cannot do it: u must be at most 0 at (0, 0) and (1, 1), so b ≤ 0 and w₁ + w₂ + b ≤ 0, together w₁ + w₂ + 2b ≤ 0. It must be above 0 at (1, 0) and (0, 1): w₁ + b > 0 and w₂ + b > 0, together w₁ + w₂ + 2b > 0. Both cannot hold.
-->

---
hideInToc: true
---

# Backpropagation through Two **Layers**

<div class="card card-primary pad-compact mt-md">

The window network: the slope of the loss in a weight of a hidden neuron is minus the miss, times the output neuron's weight on it, times that neuron's own slope, times its input: one product of rates per link, from the output back to the inputs.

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

A trained network turned into a circuit on an FPGA, a chip whose circuit is loaded from a file.

</div>

</div>

<div class="note-text mt-md">opendata.cern.ch/record/328 · fastmachinelearning.org/hls4ml</div>

---
hideInToc: true
---

# The Mean of a Column with and without **−999.0**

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
-->

---
hideInToc: true
---

# Two and Eight Numbers per Word, on Faraday's Lecture **VI**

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
| 1 | 84.2% | 550 000: ours and 450 000 others | 65.9% | ROC area 0.910 |
| 2 | 84.2% | 550 000: ours and 450 000 others | 65.9% | AMS 4.99, cut picked on the test rows |
| 3 | 84.1%, 84.2% | ours, then the 450 000 others | 66.0%, 65.8% | ROC area 0.909, 0.911 |
| 4 | 84.2% | the 450 000 others | 65.8% | AMS 3.56, cut picked on the test rows |
| 5 | 84.2% | the 450 000 others | 65.8% | AMS 3.56, cut picked on the test rows |

</div>

<div class="note-text mt-md">Run 3: a smaller model. All five: 30 columns, <code>Weight</code> left out. ± of a share near 0.84 of 450 000 rows: 0.0005; the five lie within 0.001.</div>

<!--
**Say:** "ours" are the 100 000 test rows of this lecture, marked `b` in the file; the 450 000 others are marked `v`. The same method five times, so the accuracies agree to 0.001; what changed is the test rows chosen and what else came with the number. Runs 1, 2, 4 and 5 are one model and still chose two sets of rows; the third set, run 3's, may come from the smaller model. A reply is drawn word by word, as on the slide "The Shares at Five Temperatures", so ask more than once.
**If asked:** run 3 wrote 0.659 for "always background" on the `v` rows; its program printed 0.6585, the count is 296 317 ÷ 450 000 = 0.65848, so 65.8%: 0.659 is a number rounded twice.
**Say:** ± = √n ÷ N × √(1 − share) = √378 900 ÷ 450 000 × √0.158 = 0.0014 × 0.40 = 0.0005.
**If asked:** AMS is the challenge's own score, a significance from the weighted signal and background kept; a cut chosen on the rows it is scored on gives an optimistic value. The winning entry of 2014 had 3.806 on the `v` rows (Adam-Bourdarios et al., 2015, Table 2): it can be set beside runs 4 and 5, which used `v` alone, not beside run 2's 4.99 (`b` + `v`; whether that run rescaled its weights was not checked).
**If asked:** AMS = √(2 ((s + b + 10) ln(1 + s ÷ (b + 10)) − s)), s and b the weighted signal and background kept; the 10 steadies small selections. For s much smaller than b it is s ÷ √b: the 342 and 28 889 of slide 32 give 2.01 both ways.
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
  explanation="First check what the model was given: one column can hold the label, as `Weight` does in this file."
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
