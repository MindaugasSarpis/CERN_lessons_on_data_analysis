---
layout: cover
title: "Describing Data and Probability"
aims: [reproducibility, data-and-files]
---

<!--
**Say:** one table of 344 birds, described by numbers and by counts.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# The theory of probabilities is at bottom only common sense reduced to **calculus**.

Pierre-Simon Laplace, *A Philosophical Essay on Probabilities* (1814; English translation by F. W. Truscott and F. L. Emory, 1902)

<!--
**Say:** today a probability is a count: the rows where a statement is true, out of all the rows.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Palmer **Penguins**

<DataCard id="palmer-penguins" deck="p8" />

<div class="note-text mt-sm">A sample: the 344 birds in the table, of all that nest on the three islands.</div>

<!--
**Say:** a histogram counts values in bins; today, the numbers that describe one column and the rows they leave out.
**Say:** three species, three islands, three summers, 2007 to 2009; each row is one adult bird at its nest. Row 4 is a bird with no measurement: the file writes `NA`.
**If asked:** the species are Adelie 152, Chinstrap 68, Gentoo 124.
(~3 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# 342 of 344 Birds Measured; Three **Species**

<img v-if="$clicks < 1" class="fig fig-fill mt-sm" src="/figures/viz_p08_flipper_hist.svg">
<img v-else class="fig fig-fill mt-sm" src="/figures/viz_p08_flipper_hist_species.svg">

<div class="note-text mt-sm">Bins of 5 mm; peaks of 62 and 36 birds.</div>

<!--
**Ask:** which numbers describe this column, and which rows do they leave out?
**Say:** the bars hold 342 birds, not 344. The peaks are at 190–195 mm and 215–220 mm; the mean, 200.9 mm, lies between them.
**Do:** click: the bars split by species. The 62 are 47 Adelie and 15 Chinstrap; the 36 are all Gentoo.
**If asked:** the median is 197 mm.
(~2.5 min)
-->

---
class: fill
hideInToc: true
---

# What Was Measured on Each **Bird**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_measures.svg">

<div class="note-text mt-sm">Row 1: bill 39.1 mm long and 18.7 mm deep, flipper 181 mm, mass 3750 g.</div>

<!--
**Say:** the bill is measured along its upper ridge; depth is its height at the base. Mass in grams, the rest in millimetres.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# Checking a **Table**

A check is a rule with a count.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# How Files Mark a Missing **Value**

<div class="card card-primary pad-compact table-compact mt-md">

| Mark | Example | Can it be taken for a measurement? |
|--|--|--|
| an empty cell | `39.1,,181` | no |
| a word | `NA`, `NaN`, `n/a` | no |
| a number | `−999`, `9999` | yes: it enters every mean |

</div>

<div class="note-text mt-sm">This file writes NA. The mark is found in the file or its description, then counted.</div>

<!--
**Say:** an empty cell or a word cannot be added; −999 can, and nothing warns.
(~2 min)
-->

---
hideInToc: true
---

# The NA Cells of Each **Column**

<div class="card card-primary pad-compact table-compact mt-md">

| Column | Cells with `NA` |
|--|--|
| `species`, `island`, `year` | 0 |
| `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g` | 2 each, rows 4 and 272 |
| `sex` | 11 |

</div>

<div class="note-text mt-sm">19 cells in 11 rows; 342 of 344 birds have measurements.</div>

<!--
**Say:** the count comes before any mean.
**Ask:** how many rows have no NA at all? 344 − 11 = 333.
(~2 min)
-->

---
hideInToc: true
---

# Why 11 Rows Have an **NA**

<div class="card card-primary pad-compact table-compact mt-md">

| Reason written by the field team | Rows | Missing |
|--|--|--|
| “Adult not sampled.” | 4, 272 | four measurements and sex |
| “No blood sample obtained.” | 9, 10, 11, 12 | sex |
| “Sexing primers did not amplify.” | 48, 179, 219, 257, 269 | sex |

</div>

<div class="note-text mt-sm">Sex was read from a blood sample: none taken in 6 rows, the test failed in 5.</div>

<!--
**Say:** the reasons are in the `Comments` column of the package's raw table, the same 344 birds with 17 columns. Rows 9–12 are the two pairs of nests N5 and N6 on Torgersen, 9 November 2007: missing values come in clusters.
**If asked:** the nine birds without sex but with a mass weigh 4006 g on average, against 4202 g for all 342.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Five Checks, Each with a **Count**

<div class="note-text">Each rule is written before the count; the zeros are written down too.</div>

<FiveChecks src="p8_tables" field="five_checks" instruction="Plant a mistake and read which check counts it." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: Completeness 11 rows (19 cells); Validity, Uniqueness, Consistency and Units 0. Press "mass in kg" (row 1: 3750 → 3.75): Units 1, found 3.75–6300 g. Press "row 1 twice": 345 rows, Uniqueness 1. Press "NA as −999" (rows 4 and 272): Completeness still 11 rows, 11 cells; Units 2; Consistency 2. Optional: "a depth erased": Completeness 12, Consistency 1; "adelie": Validity 1.
**Say:** a rule comes from what a column means, not from the values found in it; a zero counts only because the rule can catch a mistake. −999 passes Completeness; Units catches it, and Consistency too: −999 is not longer than −999.
**If asked:** this table has no bird id; the raw table has one, so Uniqueness here means no two rows equal in every column. A flipper typed in centimetres, 18.1, breaks Units as well.
(~3 min)
-->

---
hideInToc: true
---

# Rows Left When Every NA Row Is **Dropped**

<QuickCheck>
<template #task>

344 rows, 11 with an `NA`, all dropped: rows left, and measured bills lost.

</template>
<template #answer>

333 rows left; 9 measured bills lost (2 rows had none).

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: cern
---

# ATLAS Data Certified for Physics, **2015–2018**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_dq_chain.svg">

<div class="note-text mt-sm">95.6% of the recorded proton–proton data at 13 TeV certified for physics. arxiv.org/abs/1911.04632</div>

<!--
**Say:** the same two steps as the five checks: a rule per part of the detector, and a count of what passed. Data are flagged in luminosity blocks, about one minute each; the good blocks go into the Good Runs List, which every analysis reads.
**If asked:** CMS publishes its lists of validated runs with its open data, for example opendata.cern.ch/record/14211.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# Centre and **Spread**

Four bill lengths by hand, then all 342.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# A Number for Each Measured Bird: ***i***

<div class="card card-primary pad-compact table-compact mt-md">

| Row of the file | 1 | 2 | 3 | 4 | 5 |
|--|--|--|--|--|--|
| `bill_length_mm` | 39.1 | 39.5 | 40.3 | `NA` | 36.7 |
| *i* | 1 | 2 | 3 | – | 4 |

</div>

<div class="card card-primary pad-compact mt-md">

*i*: which row, 1 to *N*. *N*: how many values; here 4.

</div>

<div class="note-text mt-sm"><em>i</em> counts the rows with a value: row 5 is <em>i</em> = 4.</div>

<!--
**Say:** N = 4 here; 342 in the whole column. *i* is a label, not a measurement; here it starts at 1, where Python counts from 0. The rows numbered are the rows that have a value, and N counts them.
(~1.5 min)
-->

---
class: fill
hideInToc: true
---

# The i-th Value: **xᵢ**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_four_bills.svg">

<div class="note-text mt-sm">x<sub>i</sub>, read “x i”: the value of row i. x<sub>4</sub> = 36.7 mm.</div>

<!--
**Say:** x is the column, the small number says which bird. Read x₁ aloud as "x one".
(~1 min)
-->

---
hideInToc: true
---

# The Running Total of Four Bill **Lengths**

<div class="card card-primary pad-compact table-compact mt-md">

<v-clicks>

| After bird *i* | total (mm) |
|--|--|
| 1 | 39.1 |
| 2 | 39.1 + 39.5 = 78.6 |
| 3 | 78.6 + 40.3 = 118.9 |
| 4 | 118.9 + 36.7 = 155.6 |

</v-clicks>

</div>

<div class="note-text mt-sm">Start at 0; add each value once.</div>

<!--
**Do:** four clicks, one bird each.
**Say:** this is the loop `total = total + x`, run four times.
(~1.5 min)
-->

---
hideInToc: true
---

# Adding Up: the Sum Sign **Σ**

<FormulaSteps steps="
  \sum_{i=1}^{N} x_i
  = x_1 + x_2 + x_3 + x_4
  = 39.1 + 39.5 + 40.3 + 36.7
  = 155.6 \, \text{mm}
" />

<div class="card card-primary pad-compact mt-md">

Σ, read “sum”: add x<sub>i</sub> once for each *i* from 1 to N.

</div>

<!--
**Say:** Σ is the running total written as one sign; it is the Greek capital S. "i = 1" under it says where to start, N over it where to stop.
(~2 min)
-->

---
hideInToc: true
---

# The Mean: **$\bar{x}$**

<img class="fig mt-sm" src="/figures/viz_p08_four_bills_mean.svg">

<FormulaSteps steps="
  \bar{x} = \frac{1}{N} \sum x_i
  = \frac{155.6}{4}
  = 38.9 \, \text{mm}
" />

<div class="note-text mt-sm">

$\bar{x}$, read “x bar”. The mean: the sum divided by the count.

</div>

<!--
**Say:** add, then divide by how many were added. The mark at 38.9 mm sits among the four dots.
(~2 min)
-->

---
hideInToc: true
---

# How Far Each Bill Lies from the **Mean**

<div class="card card-primary pad-compact table-compact mt-md">

| $i$ | 1 | 2 | 3 | 4 | Σ |
|--|--|--|--|--|--|
| $x_i$ (mm) | 39.1 | 39.5 | 40.3 | 36.7 | 155.6 |
| $x_i − \bar{x}$ (mm) | +0.2 | +0.6 | +1.4 | −2.2 | 0 |

</div>

<div class="note-text mt-sm">A deviation: a value minus the mean. They add to 0 for any values, so their mean says nothing about the spread.</div>

<!--
**Ask:** how can a spread be measured if the deviations always cancel?
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Each Deviation Drawn as a **Square**

<div class="note-text">A square is never negative, so nothing cancels: 7.20 mm².</div>

<MissSquares src="p8_penguins" field="four_bills" unit="mm" x-label="bird i" y-label="bill length (mm)" line-label="line at" mean-label="x̄" sum-label="sum of the squares" :presets="[39.5, 38, 'the mean']" :mu="38.9" :min="37.5" :max="40.5" :step="0.1" stage="squares" instruction="Move the line: the squares grow away from the mean." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: the line on the mean, 38.9 mm; squares 0.04, 0.36, 1.96, 4.84; sum 7.20 mm². Press "39.5": the sum is 8.64; "38": 10.44; "the mean": 7.20, the smallest.
**Say:** the bird 2.2 mm below the mean gives two thirds of the total area: a far value counts most.
(~3 min)
-->

---
hideInToc: true
---

# Variance: **s²**

<FormulaSteps steps="
  \sum (x_i − \bar{x})^2 = 0.04 + 0.36 + 1.96 + 4.84 = 7.20 \, \text{mm}^2
  \text{divided by} \; N : \; \frac{7.20}{4} = 1.80 \, \text{mm}^2
  s^2 = \frac{\sum (x_i − \bar{x})^2}{N − 1}
  = \frac{7.20}{4 − 1} = 2.40 \, \text{mm}^2
" />

<div class="note-text mt-md">

Variance: the squared deviations added and divided by N − 1. Not by N: $\bar{x}$ came from the same values. Unit: mm².

</div>

<!--
**Say:** the four values lie closer to their own mean than to any other number (the demo: 7.20 was the smallest sum), so dividing by 4 gives too little; dividing by 3 makes up for it.
**If asked:** the reason, with the numbers of a draw, is in For the Curious.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Variance of Four Bills, Drawn 100 000 **Times**

<div class="note-text">Four values lie closer to their own mean than to the mean of all 342: divided by 4, the result is a quarter too small.</div>

<FourDraws src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm" x-label="bill length (mm)" count-label="bills" :size="4" :seed="8" :batches="[1000, 100000]" instruction="Draw four bills, then many: compare ÷ 4 with ÷ 3." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: all 342 bills, their mean 43.92 mm, the mean of their 342 squares from it Σ ÷ 342 = 29.72 mm²; no draw. Press "draw four": 34.5, 45.7, 37.8, 51.3 mm, their mean 42.3 mm, Σ = 173.6 mm²; from 43.92 mm, the mean of all 342, the same four give 183.8 mm²; ÷ 4 = 43.4, ÷ 3 = 57.9. Again: 45.2, 48.7, 46.1, 36.7 mm; 20.3 and 27.0; the means over two draws 31.8 and 42.5. Press "1000 draws": 22.1 and 29.5 mm². Press "100 000 draws": 22.3 and 29.7 mm².
**Say:** four bills should tell the spread of the column they come from. Four are drawn at random from the 342, a bill can be drawn twice; the draws are seeded, so these numbers repeat. One draw lands far from 29.72 on either side. Here the 342 bills are everything there is to draw from, so their own spread is the plain mean of the squares, 29.72 mm². Divided by 3 the four-bill variance agrees with it on average; divided by 4 it is 22.3 ÷ 29.72 = 0.75 of it.
**If asked:** For the Curious splits 183.8 into 173.6 and 10.2.
(~3 min)
-->

---
class: fill
hideInToc: true
---

# The Side of a Square of 2.40 mm²: **√**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p08_mean_square.svg">

<div>

<FormulaSteps steps="
  \sqrt{2.40} = 1.55
  1.55^2 = 2.4025
  \approx 2.40
" />

<div class="card card-primary pad-compact mt-md">

√, read “root”: the side of a square with that area.

</div>

</div>

</div>

<!--
**Say:** the root undoes the square, and brings mm² back to mm: a square of 2.40 mm² has sides of 1.55 mm.
(~2 min)
-->

---
hideInToc: true
---

# Standard Deviation: **s**

<div class="grid-side gap-md mt-sm">

<FormulaSteps steps="
  s = \sqrt{s^2}
  = \sqrt{2.40 \, \text{mm}^2}
  = 1.55 \, \text{mm}
" />

<div class="card card-primary pad-compact table-compact">

| Step | Unit |
|--|--|
| $x_i$, $x_i − \bar{x}$ | mm |
| squares, $s^2$ | mm² |
| $s$ | mm |

</div>

</div>

<div class="note-text mt-md">The standard deviation: the root of the variance, in the unit of the values. It measures the spread.</div>

<!--
**Say:** s is how far a single value typically lies from the mean: the spread, in the unit of the values.
(~2 min)
-->

---
hideInToc: true
---

# The Four Bill Lengths in **Centimetres**

<QuickCheck>
<template #task>

3.91, 3.95, 4.03, 3.67 cm: the mean, s² and s, with units.

</template>
<template #answer>

3.89 cm; 0.0240 cm²; 0.155 cm.

</template>
</QuickCheck>

<!--
**If asked:** each value is ten times smaller, so the mean and s are ten times smaller, s² a hundred times.
(~1 min)
-->

---
hideInToc: true
---

# The Same Steps on All 342 Bill **Lengths**

<div class="card card-primary pad-compact table-compact mt-sm">

| | four birds | 342 birds |
|--|--|--|
| N | 4 | 342 |
| $\sum x_i$ | 155.6 mm | 15 021.3 mm |
| $\bar{x}$ | 38.9 mm | 43.92 mm |
| $\sum (x_i − \bar{x})^2$ | 7.20 mm² | 10 164.2 mm² |
| the same divided by N | 1.80 mm² | 29.72 mm² |
| $s^2$, divided by N − 1 | 2.40 mm² | 29.81 mm² |
| $s$ | 1.55 mm | 5.46 mm |

</div>

<!--
**Say:** for four values the divisor changes the first digit, for 342 the third.
**Ask:** why is s larger for 342 birds than for four? The four are Adelie of one island; the 342 are three species.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Bills Within One s of the **Mean**

<div class="note-text">The band: from mean − <em>k</em> s to mean + <em>k</em> s, with mean 43.92 mm and <em>s</em> = 5.46 mm.</div>

<SpreadBand src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm" x-label="bill length (mm)" instruction="Guess the share inside, then count; move k." class="fig-fill mt-sm" />

<!--
**Ask:** what share of the 342 bills lies within one s of the mean? Take two or three guesses.
**Do:** the opening state: k = 1, the band 38.46–49.38 mm, inside "? of 342"; take the guesses. Press "count": 69 below, 204 inside, 69 above; 204 of 342, 0.60. Press "2 s": 33.00–54.84 mm; 1 below, 336 inside, 5 above; 0.98. Optional: k to 3: all 342 inside.
**Say:** the band runs from 43.92 − 5.46 = 38.46 mm to 43.92 + 5.46 = 49.38 mm. The count is the check of what s means: most values within one s, nearly all within two.
(~2.5 min)
-->

---
hideInToc: true
---

# The Median: the Middle of the Sorted **Values**

<div class="card card-primary pad-compact table-compact mt-md">

| | sorted | median | mean |
|--|--|--|--|
| four bills | 36.7, **39.1**, **39.5**, 40.3 | (39.1 + 39.5) ÷ 2 = 39.3 mm | 38.9 mm |
| 342 bills | values 171 and 172: 44.4, 44.5 | 44.45 mm | 43.92 mm |

</div>

<div class="note-text mt-sm">Half the values lie below the median. With an even count: the mean of the two in the middle.</div>

<!--
**Say:** sorting first, then counting to the middle: 342 ÷ 2 = 171, so the 171st and the 172nd.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean and the Median When One Value Is **Wrong**

<div class="note-text">342 body masses: mean, median and s as one value is added or changed. Outlier: a value far from the rest.</div>

<MeanMedianDrag src="p8_penguins" field="body_mass_g" unit="g" x-label="body mass (g)" :typo-from="6300" :typo-to="63000" :add-value="-999" :mode-buttons="false" instruction="Drag a value or press a button: read mean, median, s." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: N 342, mean 4202 g, median 4050 g, s 802 g. Press "add a −999": 343 values, mean 4187 g, median 4050 g, s 849 g; the axis now starts at −2000 g. Press "63 000 for 6300" (it starts from the opening state): mean 4368 g, median 4050 g, s 3277 g; the axis reaches 70 000 g. Press "zoom to the birds": the wrong value is an arrow at the right edge. Drag it back to about 6300 g.
**Say:** this file writes NA; a file that wrote −999 would do this to every mean. Whether an outlier is a mistake is found in the source, not in the plot.
(~3 min)
-->

---
hideInToc: true
---

# Percentiles and Quartiles of the Body **Masses**

<div class="card card-primary pad-compact table-compact mt-sm">

| Share of the way along the 342 sorted masses | 5% | 25% | 50% | 75% | 95% |
|--|--|--|--|--|--|
| share × N places | 17.1 | 85.5 | 171 | 256.5 | 324.9 |
| value taken | 18th | 86th | 171st, 172nd | 257th | 325th |
| body mass | 3150 g | 3550 g | 4050 g | 4750 g | 5650 g |

</div>

<div class="note-text mt-md">A percentile: the value a given share of the way along the sorted list. Quartiles: the 25th and 75th percentiles.</div>

<!--
**Say:** the rule: count share × N places along the sorted values; a whole number, halfway between that value and the next; otherwise the next value up.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Box Plot of the 342 Body **Masses**

<div class="note-text">Box: the 25th to the 75th percentile. Whiskers: to the last values within 1.5 box lengths of the box.</div>

<MeanMedianDrag src="p8_penguins" field="body_mass_g" unit="g" x-label="body mass (g)" :typo-from="6300" :typo-to="63000" :add-value="-999" mode="quart" hold-axis keep-box instruction="Press a mistake and read the box and the whiskers." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: quartiles 3550, 4050 and 4750 g; the box holds the middle half of the birds, 4750 − 3550 = 1200 g wide; whiskers 2700 and 6300 g; no mass lies beyond 1.5 box lengths (1750 and 6550 g). Press "add a −999": the axis and the box do not move, whiskers 2700 and 6300 g, 1 value beyond, an arrow at the left edge marked −999 g. Press "63 000 for 6300": the upper whisker stops at 6050 g, 1 value beyond, an arrow at the right edge. Press "mean and s": mean 4368 g, s 3277 g, the band 1090–7645 g covers the whole axis; the box, dimmed, has not moved.
**Say:** a value beyond the whiskers is a value to look up in the source, not one to delete.
(~2 min)
-->

---
hideInToc: true
---

# The Lightest Bird Typed as 270 **g**

<QuickCheck>
<template #task>

2700 g typed as 270 g: which of mean, s, median, quartiles change?

</template>
<template #answer>

Mean 4202 → 4195 g, s 802 → 826 g; median, quartiles unchanged.

</template>
</QuickCheck>

<!--
**Say:** the median and the quartiles read a place in the sorted list; the lightest bird stays the lightest.
(~1 min)
-->

---
hideInToc: true
---

# The Mean Bill Length, by Hand and by **Machine**

<MachineCheck
  asked="What is the mean bill length? (penguins.csv given)"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="15 021.3 mm ÷ 342 = 43.92 mm; 342 of 344 values, 2 NA left out"
  machine="43.92 mm in all three runs; each said 2 rows are NA and the mean is over 342"
/>

<!--
**Say:** the number may be right. The count says which mean it is. Here all three runs read the file, left the 2 NA out and said so.
**If asked:** the same question as a specification (344 rows, NA is missing, the mean over the rows with a value, the counts, the code) gave the same 43.92 mm, 342 used, 2 left out, with a script of eleven lines.
(~3.5 min)
-->

---
hideInToc: true
---

# The Mean Bill Length for Each Treatment of **NA**

<MachineCheck part="check"
  verify="342 values behind the mean of 43.92 mm"
  validate="what the 2 NA are taken to be: left out, set to 0, or their whole rows dropped">

| The 2 `NA` are | Values in the mean | Mean |
|--|--|--|
| left out | 342 | **43.92 mm** |
| set to 0 | 344 | 43.67 mm |
| left out with every row that has any `NA` | 333 | 43.99 mm |
| read as −999, had the file used that mark | 344 | 37.86 mm |

</MachineCheck>

<div class="note-text mt-sm">A mean is reported with its count and its treatment of missing values.</div>

<!--
**Say:** each line is one decision in a script; a machine's answer is one of these lines. The three runs took the first; a script that drops every row with any NA takes the third without a word.
**If asked:** filling the 2 with their species' means gives 43.92 mm again and makes s smaller.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# Counting a **Probability**

A probability is a share of rows.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Three Species as Shares of 344 **Birds**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_species_bar.svg">

<div class="note-text mt-sm">Of 344 birds, 152 are Adelie: a share of 0.44.</div>

<!--
**Say:** species and island are never NA, so N = 344 here. Chinstrap 68, a share of 0.20; Gentoo 124, 0.36.
(~1 min)
-->

---
hideInToc: true
---

# The Probability of A: **P(A)**

<FormulaSteps steps="
  P(A) = \frac{\text{rows where} \; A \; \text{is true}}{N}
  P(\text{Adelie}) = \frac{152}{344}
  = 0.44
  P(\text{not Adelie}) = 1 − 0.44 = 0.56
" />

<div class="card card-primary pad-compact mt-md">

P(A), read “P of A”. A is a statement that is true or false for each row.

</div>

<!--
**Say:** a probability lies between 0 and 1; A and not A add to 1: 152 + 192 = 344.
(~2 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# One Bird Drawn at Random, 1000 **Times**

<img v-if="$clicks < 1" class="fig fig-fill mt-sm" src="/figures/viz_p08_one_bird_1.svg">
<img v-else-if="$clicks < 2" class="fig fig-fill mt-sm" src="/figures/viz_p08_one_bird_2.svg">
<img v-else class="fig fig-fill mt-sm" src="/figures/viz_p08_one_bird_3.svg">

<div class="note-text mt-sm">At random: each of the 344 birds has the same chance at every draw. The share of Adelie approaches P(Adelie).</div>

<!--
**Say:** one bird is drawn, written down and put back; A Adelie, C Chinstrap, G Gentoo. The line is the share of Adelie among the birds drawn so far. The first ten: 4 Adelie, 0.40.
**Ask:** where will the line be after 100 draws?
**Do:** click: 45 of 100, 0.45. Click: 438 of 1000, 0.438; the table has 152 ÷ 344 = 0.442.
**Say:** so a share of rows is also the chance for one row drawn at random. A coin is a table of two rows, heads and tails, drawn from again and again.
**If asked:** the draws are seeded, so they repeat.
(~2 min)
-->

---
hideInToc: true
---

# Two Columns Counted Together: Species and **Island**

<div class="card card-primary pad-compact table-compact mt-md">

| | Biscoe | Dream | Torgersen | all |
|--|--|--|--|--|
| Adelie | 44 | **56** | 52 | 152 |
| Chinstrap | 0 | 68 | 0 | 68 |
| Gentoo | 124 | 0 | 0 | 124 |
| all | 168 | 124 | 52 | 344 |

</div>

<FormulaSteps steps="
  P(\text{Adelie and Dream}) = \frac{56}{344}
  = 0.16
" />

<div class="note-text mt-sm">“And”: both true in the same row, one cell of the table.</div>

<!--
**Say:** "and" is one cell.
**If asked:** "or" is a row plus a column, the shared cell counted once: (152 + 124 − 56) ÷ 344 = 0.64.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Condition Makes the Table **Smaller**

<div class="note-text">Among the 124 birds on Dream, 56 are Adelie.</div>

<CountsTable src="p8_penguins" field="species_by_island" margin-label="all" instruction="Click an island or a species to count only its birds." class="fig-fill mt-sm" />

<!--
**Do:** click the column "Dream": the other columns dim; the readout shows 56 ÷ 124 = 0.45, 68 ÷ 124 = 0.55, 0 ÷ 124 = 0. Click the row "Adelie": 44 ÷ 152 = 0.29, 56 ÷ 152 = 0.37, 52 ÷ 152 = 0.34.
**Say:** a condition changes what is counted below the line.
(~3 min)
-->

---
hideInToc: true
---

# Conditional Probability: **P(A | B)**

<FormulaSteps steps="
  P(A | B) = \frac{\text{rows where} \; A \; \text{and} \; B \; \text{are true}}{\text{rows where} \; B \; \text{is true}}
  P(\text{Adelie} | \text{Dream}) = \frac{56}{124}
  = 0.45
" />

<div class="card card-primary pad-compact mt-md">

The bar reads “given”: only the rows where B is true are counted.

</div>

<!--
**Say:** the table of 344 became a table of 124.
(~2 min)
-->

---
hideInToc: true
---

# Swapping the Condition Changes the Count Below the **Line**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **The Dream column**

<FormulaSteps steps="
  P(\text{Adelie} | \text{Dream}) = \frac{56}{124}
  = 0.45
" />

</div>

<div class="card card-primary pad-compact">

## **The Adelie row**

<FormulaSteps steps="
  P(\text{Dream} | \text{Adelie}) = \frac{56}{152}
  = 0.37
" />

</div>

</div>

<div class="note-text mt-md">56 birds above the line both times; 124 or 152 below it.</div>

<!--
**Say:** swapping A and B is the most common mistake with a conditional probability.
(~2 min)
-->

---
hideInToc: true
---

# The Adelie on Biscoe as a Product: **P(A | B) × P(B)**

<div class="card card-primary pad-compact table-compact mt-sm">

| | on Biscoe | all islands |
|--|--|--|
| Adelie | **44** | 152 |
| all birds | **168** | **344** |

</div>

<FormulaSteps steps="
  P(\text{Adelie and Biscoe}) = \frac{44}{344} = 0.128
  = \frac{44}{168} \times \frac{168}{344} = 0.262 \times 0.488 = 0.128
  = P(\text{Adelie} | \text{Biscoe}) \times P(\text{Biscoe})
  P(A \; \text{and} \; B) = P(A | B) \times P(B)
" />

<div class="note-text mt-md">The product rule. The 168 cancel, so it holds for any two statements about the rows.</div>

<!--
**Say:** the share of Adelie on the island, 44 of 168, times the share of the island among all birds, 168 of 344: the 168 is divided out and multiplied back in. The first fraction is P(Adelie | Biscoe), the second P(Biscoe). Nothing about penguins was used, only that both fractions count rows.
**Ask:** the same for the Gentoo on Biscoe? 124 ÷ 168 × 168 ÷ 344 = 0.738 × 0.488 = 0.360 = 124 ÷ 344. And P(Biscoe | Gentoo) = 124 ÷ 124 = 1: every Gentoo lives on Biscoe, not every bird on Biscoe is a Gentoo.
(~2.5 min)
-->

---
hideInToc: true
---

# A Rapid COVID Test on 100 000 **People**

<div class="card card-primary pad-compact table-compact mt-sm">

| 100 000 people, 0.5% infected | test positive | test negative | all |
|--|--|--|--|
| infected | 265 | 235 | 500 |
| not infected | 398 | 99 102 | 99 500 |
| all | 663 | 99 337 | 100 000 |

</div>

<FormulaSteps steps="
  \text{efficiency (sensitivity)} = P(\text{positive} | \text{infected}) = \frac{265}{500} = 0.53
  \text{false-alarm rate} = P(\text{positive} | \text{not infected}) = \frac{398}{99\,500} = 0.004
  \text{purity} = P(\text{infected} | \text{positive}) = \frac{265}{663} = 0.40
" />

<div class="note-text mt-sm">A 2 × 2 table: truth in the rows, decision in the columns. People without symptoms: Cochrane CD013705, 2025.</div>

<!--
**Say:** a rapid antigen test on people without symptoms, from a Cochrane review: a new table, of people.
**Do:** click once: the false-alarm rate.
**Ask:** a person tests positive. How likely are they infected? Collect two or three guesses, then click: 0.40.
**Say:** that person is one of the 663 in the positive column, drawn at random: 265 of them are infected. Efficiency and false-alarm rate are read along a row, purity down a column. The review gives 53.0% for people tested where testing was open to anyone, and 99.6% of the not infected testing negative.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The 663 People Who Test **Positive**

<div class="note-text">Of the 663 positive, 398 are not infected, 265 are. Base rate: the share infected before the test.</div>

<NaturalFrequencies src="p8_tables" field="rapid_test" instruction="Move the share infected and watch the positives." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: of the positive, 265 infected and 398 not; purity = P(infected | positive) = 265 ÷ 663 = 0.40. Share infected to 5%: 2650 infected, 380 not, 0.87; to 0.1%: 53 and 400, 0.12; back to 0.5%.
**Say:** 0.4% of the 99 500 not infected is more people than 53% of the 500 infected. P(positive | infected) = 0.53 and P(infected | positive) = 0.40 are different counts: the first is read along the infected row, the second down the positive column.
(~3 min)
-->

---
hideInToc: true
---

# Independent Events: Sex and **Species**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| 333 birds with sex known | female | of | share |
|--|--|--|--|
| Adelie | 73 | 146 | 0.50 |
| Chinstrap | 34 | 68 | 0.50 |
| Gentoo | 58 | 119 | 0.49 |
| all | 165 | 333 | 0.50 |

</div>

<div class="card card-primary pad-compact table-compact">

| Not independent | |
|--|--|
| P(Gentoo) | 124 ÷ 344 = 0.36 |
| P(Gentoo \| Biscoe) | 124 ÷ 168 = 0.74 |

</div>

</div>

<div class="note-text mt-md">Independent: B says nothing about A, P(A | B) = P(A). Then 165 ÷ 333 × 119 = 59.0 Gentoo females are expected; counted: 58.</div>

<!--
**Say:** knowing the species does not help guess the sex; knowing the island does help guess the species. Counts give independence only approximately: 58 females against 59.0.
**Say:** the study measured both adults of each nest, a male and a female: 172 nests of two birds. The equal sexes are how the birds were chosen, not a fact about penguins.
(~2 min)
-->

---
hideInToc: true
---

# Probabilities of Independent Events **Multiply**

<FormulaSteps steps="
  P(A \; \text{and} \; B) = P(A | B) \times P(B)
  \text{independent} : \; P(A | B) = P(A)
  P(A \; \text{and} \; B) = P(A) \times P(B)
" />

<div class="card card-primary pad-compact table-compact mt-md">

| A, B | counted | P(A \| B) × P(B) | P(A) × P(B) |
|--|--|--|--|
| female, Adelie (of 333) | 73 ÷ 333 = 0.219 | 0.500 × 0.438 = 0.219 | 0.495 × 0.438 = 0.217 |
| Adelie, Biscoe (of 344) | 44 ÷ 344 = 0.128 | 0.262 × 0.488 = 0.128 | 0.442 × 0.488 = 0.216 |

</div>

<div class="note-text mt-md">Sex and species: 0.217 against 0.219. Species and island: 0.216 against 0.128, since they are not independent.</div>

<!--
**Say:** the product rule holds always; for independent events P(A) may stand in place of P(A | B). First row: 0.495 for 0.500, a gap of 0.002. Second row: 0.442 for 0.262: fewer of the birds on Biscoe are Adelie than of all birds, so the product is too large, 0.216 for 0.128.
**If asked:** the first row is of the 333 birds with a known sex: 73 of 146 Adelie are female, 146 of 333 are Adelie (0.438; of all 344 birds 152, 0.442), 165 of 333 are female.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Five Coin Tosses **Each**

<div class="card card-primary pad-compact mt-md">

1. Toss a coin five times.
2. Five heads: stand.
3. Count them.

</div>

<div v-click class="note-text mt-md">Someone stands: 0.61 for 30 people; 0.47 for 20, 0.85 for 60.</div>

<!--
**Do:** everyone tosses one coin five times; who has five heads stands up; count those standing. Ask first who expects five heads from their own coin. Click after the count.
**Say:** each of you had 1 chance in 32; the room had many tries.
(~5 min)
-->

---
hideInToc: true
---

# Five Heads for One Person: 1 in **32**

<div class="grid-2 gap-md mt-sm">

<img class="fig" src="/figures/viz_p08_coin_outcomes.svg">

<div>

<FormulaSteps steps="
  \text{two heads} : \; \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}
" />

<div class="note-text mt-md">One toss does not change the next: independent, so the halves multiply.</div>

</div>

</div>

<div v-click="1" class="mt-md">

<FormulaSteps at="2" steps="
  \text{five heads} : \; \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} = \frac{1}{32} = 0.031
  \text{not five} : \; 1 − \frac{1}{32} = \frac{31}{32} = 0.969
" />

</div>

<!--
**Say:** two tosses have four outcomes, one of them HH: a half of a half. Five heads: five tosses, five factors of one half; the 32 outcomes are the four of two tosses, doubled three more times.
(~2 min)
-->

---
hideInToc: true
---

# Nobody with Five Heads Among 1, 2, 3 … 30 **People**

<div class="grid-main gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

<v-clicks>

| People | nobody has five heads | somebody has |
|--|--|--|
| 1 | 0.969 | 0.031 |
| 2 | 0.969 × 0.969 = 0.938 | 0.062 |
| 3 | 0.938 × 0.969 = 0.909 | 0.091 |
| 4 | 0.881 | 0.119 |
| 5 | 0.853 | 0.147 |
| 10 | 0.728 | 0.272 |
| 20 | 0.530 | 0.470 |
| 30 | 0.386 | 0.614 |

</v-clicks>

</div>

<div class="card card-primary pad-compact">

$0.969^{30} = 0.39$

$1 − 0.39 = 0.61$

</div>

</div>

<div class="note-text mt-sm">People toss independently: each further person multiplies by 31 ÷ 32. A power counts the factors: 0.969³⁰ has 30.</div>

<!--
**Do:** one click per row; each row is the one before × 31 ÷ 32 = 0.96875.
**Say:** 1 chance in 32 for one person; 0.61 for a room of 30.
(~2 min)
-->

---
hideInToc: true
---

# Twenty Looks, Each with a 5% Chance of a False **Find**

<div class="grid-main gap-md mt-sm">

<FormulaSteps steps="
  P(\text{no false find in} \; k \; \text{looks}) = (1 − p)^k
  = (1 − 0.05)^{20}
  = 0.95^{20} = 0.36
  P(\text{at least one}) = 1 − 0.36 = 0.64
" />

<div class="card card-primary pad-compact table-compact">

| Looks *k* | none: 0.95<sup>k</sup> | at least one |
|--|--|--|
| 1 | 0.95 | 0.05 |
| 2 | 0.9025 | 0.10 |
| 3 | 0.857 | 0.14 |
| 14 | 0.488 | 0.51 |
| 20 | 0.358 | 0.64 |

</div>

</div>

<div class="note-text mt-sm"><em>p</em>: the probability of a false find in one look. A look: another column, another group, another threshold, another binning.</div>

<!--
**Say:** the same steps as the coins, with 0.95 in place of 31 ÷ 32; k counts the looks as it counted the people. From 14 looks on, a false find is more likely than not.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# At Least One False Find in k **Looks**

<div class="note-text">Each box is a look at noise; a box lights with probability 0.05.</div>

<TwentyLooks src="p8_tables" field="twenty_looks" instruction="Nothing is there. Press run and count the false finds." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: k = 20, 0.95²⁰ = 0.36, at least one 1 − 0.36 = 0.64. Press "run once": box 20 lights, 1 of 1 runs has a find. Press "run 1000": 616 of the 1000 runs have a find, 0.62. Then k to 14 and "run 1000": 0.51 computed, 487 of 1000 counted, 0.49; k to 1 and "run 1000": 0.05 computed, 49 of 1000 counted, 0.05 (the last two are on the skip list).
**Say:** nothing is there in any box. The computed share and the counted share agree.
(~4 min)
-->

---
hideInToc: true
---

# Ten Looks at **Noise**

<QuickCheck>
<template #task>

Ten looks at noise, 5% each: the probability of at least one false find.

</template>
<template #answer>

1 − 0.95¹⁰ = 1 − 0.60 = 0.40.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# A Table Split into **Groups**

Means and *r* within groups and over the whole table.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# r Read on Two Scatter **Plots**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_r_two.svg">

<div class="note-text mt-sm"><em>r</em>, from −1 to +1. Its sign here: the larger count, same side of both means or opposite. Its size: how close to a line.</div>

<!--
**Say:** the two lines are the two means. A filled point is on the same side of both: a long flipper and a heavy bird, or a short one and a light bird. An open point is on opposite sides. Flipper and mass: 297 of 342 on the same side, 45 opposite, r = +0.87. Bill length and depth: 107 and 235, r = −0.24. r adds the products of the two deviations, so a bird far from both means counts more than one near them; the count agrees with the sign here, it does not have to.
**If asked:** the formula is in For the Curious.
(~2.5 min)
-->

---
hideInToc: true
---

# The Mean of All Birds from Three Species **Means**

<div class="card card-primary pad-compact table-compact mt-sm">

| Species | Birds | Mean bill length |
|--|--|--|
| Adelie | 151 | 38.79 mm |
| Chinstrap | 68 | 48.83 mm |
| Gentoo | 123 | 47.50 mm |

</div>

<FormulaSteps steps="
  \text{plain} : \; \frac{38.79 + 48.83 + 47.50}{3} = 45.04 \, \text{mm}
  \text{weighted} : \; \frac{151 \times 38.79 + 68 \times 48.83 + 123 \times 47.50}{342} = 43.92 \, \text{mm}
  \text{all 342 bills} : \; \frac{15\,021.3}{342} = 43.92 \, \text{mm}
" />

<div class="note-text mt-md">A weighted mean: each group counts as often as it has rows.</div>

<!--
**Say:** the Adelie are the largest group and have the shortest bills, so they pull the mean down. The weighted sum is 15 020.2 mm, not 15 021.3, because the three means are rounded; both give 43.92.
(~2 min)
-->

---
hideInToc: true
---

# The Mean of 100 and of 300 Birds **Together**

<QuickCheck>
<template #task>

100 birds, mean bill 40 mm; 300, mean 48 mm: the mean of all 400.

</template>
<template #answer>

(100 × 40 + 300 × 48) ÷ 400 = 46 mm, not 44.

</template>
</QuickCheck>

<!--
**Say:** 18 400 ÷ 400 = 46: the 300 count three times as often as the 100. 44 is the plain mean of the two means.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Mean Body Mass on Three Islands, Split by **Species**

<div class="note-text">Bar width: the birds measured. Confounder: a third column that goes with both columns compared, here species.</div>

<SimpsonSplit src="p8_penguins" field="mass_by_island_species" unit="g" split-label="split by species" color-by="stratum" instruction="Split the islands by species; watch the widths." class="fig-fill mt-sm" />

<!--
**Ask:** does living on Biscoe make a penguin 1000 g heavier?
**Do:** the opening state: Biscoe 4716 g (167 birds), Dream 3713 g (124), Torgersen 3706 g (51). Press "split by species": Adelie 3710 g (44), 3688 g (56), 3706 g (51); Chinstrap on Dream 3733 g (68); Gentoo on Biscoe 5076 g (123). Press the Biscoe bar: (44 × 3710 + 123 × 5076) ÷ 167 = 4716 g. Press "merge".
**Say:** an Adelie weighs the same on every island, within 22 g. The 1000 g between the islands is gone inside a species: nothing reverses, the difference vanishes. Biscoe's mean is high because 123 of its 167 birds are Gentoo: an island's mean is the weighted mean of its species. Species goes with the island and with the mass: a confounder. Watch the widths, not the heights.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Bill Depth Against Bill Length, by **Species**

<div v-click class="note-text">Simpson's paradox: a relation that reverses when the table is split into groups.</div>

<SplitScatter src="p8_penguins" field="length_depth_species" unit="mm" x-label="bill length (mm)" y-label="bill depth (mm)" instruction="Guess the sign of r, then split by species." class="fig-fill mt-sm" />

<!--
**Ask:** before any press: the sign of r for these 342 birds?
**Do:** the opening state: all 342 birds in one colour, the mean lines at 43.92 and 17.15 mm, r shown as "?". Press "show the sides": 107 on the same side, 235 opposite, r = −0.24: longer bills are shallower. Press "split by species": Adelie 151 birds, 93 and 58, r = +0.39; Chinstrap 68, 55 and 13, +0.65; Gentoo 123, 96 and 27, +0.64; sum 244 and 98. In every species a longer bill goes with a deeper one. Optional: press "Gentoo": that species alone, its means 47.50 and 14.98 mm; press it again.
**Ask:** the same birds, and the sign turned. Where does the minus come from?
**Do:** press "species means": Adelie 38.79 and 18.35 mm, Chinstrap 48.83 and 18.42, Gentoo 47.50 and 14.98; from Adelie to Gentoo 8.7 mm longer and 3.4 mm shallower: the minus over all birds is the step from one species to another. Species is the confounder again. Click: the definition of Simpson's paradox.
(~3.5 min)
-->

---
hideInToc: true
---

# What Must Be Ruled Out Before “A Causes **B**”

<div class="card card-primary pad-compact table-compact mt-md">

| Before “A causes B”, rule out | In this lecture |
|--|--|
| chance | twenty looks: a false find with probability 0.64 |
| a confounder: a third column that goes with both | species: it goes with the island, body mass, bill length and bill depth |
| selection: which rows are in the table | adults at study nests, in the egg stage; 2 of 344 not measured |

</div>

<div class="note-text mt-sm">In an experiment the treatment is assigned at random (by drawing lots): then no third column goes with it.</div>

<!--
**Say:** cause: a change in one thing that brings a change in another. Nobody assigned a bird to an island or a bill to a bird: the table is an observation.
**If the admissions or the vaccine table were shown:** the department, and age, are the confounders there.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Flipper Length: 200.9 mm, s = 14.1 mm, 342 of 344 **Birds**

<div class="grid-side fig-fill gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p08_flipper_species.svg">

<div class="card card-primary pad-compact table-compact">

| | birds | mean | s |
|--|--|--|--|
| all | 342 | 200.9 | 14.1 |
| Adelie | 151 | 190.0 | 6.5 |
| Chinstrap | 68 | 195.8 | 7.1 |
| Gentoo | 123 | 217.2 | 6.5 |

</div>

</div>

<div class="note-text mt-sm">Mean and s in mm. Within a species, s is 6.5 to 7.1 mm; over all 342 birds, 14.1 mm.</div>

<!--
**Say:** the two peaks of the first picture are two groups of species; the mean of all lies between them because it is their weighted mean. The band, mean − s to mean + s, 186.9–215.0 mm, holds 215 of 342 birds, 63%.
**Say:** the mean has a spread, s. How sure the mean itself is, from s and the count, is the next step.
(~2.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Table | write five rules for a table and report the count each one fails by; name the mark for a missing value and count it |
| Spread | compute Σ, the mean, the variance and s by hand, with units; say when the median is the safer number |
| Probability | count P(A) and P(A \| B) from a table, tell P(A \| B) from P(B \| A), write P(A and B) as a product; multiply P(A) and P(B) for independent events |
| Groups | split a table by a third column before reading a mean or an r; name what must be ruled out before the word cause |

</div>

<!--
(~1.5 min)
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

# Why the Divisor Is **N − 1**

<FormulaSteps steps="
  \sum (x_i − 43.92)^2 = \sum (x_i − \bar{x})^2 + 4 \, (\bar{x} − 43.92)^2
  \text{first draw} : \; 183.8 = 173.6 + 10.2 \, \text{mm}^2
  \text{mean of 100 000 draws} : \; 118.86 = 89.12 + 29.74 \, \text{mm}^2
  \frac{118.86}{4} = 29.7 , \quad \frac{89.12}{3} = 29.7 \, \text{mm}^2
" />

<div class="note-text mt-md">

Four bills drawn from the 342, whose mean is 43.92 mm and Σ ÷ 342 is 29.72 mm². The deviations from $\bar{x}$ add to 0, so no cross term. Squares from $\bar{x}$ lack the last part, on average one quarter of the left side.

</div>

---
hideInToc: true
---

# The Formula of **r**

<FormulaSteps steps="
  r = \frac{\sum (x_i − \bar{x})(y_i − \bar{y})}{(N − 1) \, s_x \, s_y}
  = \frac{0.07 − 0.57 − 0.49 − 2.09}{3 \times 1.549 \times 0.827}
  = \frac{−3.08}{3.843}
  = −0.80
" />

<div class="note-text mt-md">The first four measured birds: lengths 39.1, 39.5, 40.3, 36.7 mm; depths 18.7, 17.4, 18.0, 19.3 mm; means 38.9 and 18.35 mm. Four birds of one species: −0.80; all 151 Adelie: +0.39.</div>

---
hideInToc: true
---

# Bayes' **Rule**

<FormulaSteps steps="
  P(\text{infected} | \text{positive}) = \frac{P(\text{positive} | \text{infected}) \times P(\text{infected})}{P(\text{positive})}
  = \frac{0.53 \times 0.005}{0.00663}
  = 0.40
" />

<div class="card card-primary pad-compact mt-sm">

Counted: 265 ÷ 663 = 0.40.

</div>

<div class="note-text mt-md">The same purity, from the three shares of the rapid test in place of its counts.</div>

---
hideInToc: true
---

# The Data: Berkeley Graduate Admissions, **1973**

<DataCard id="ucb-admissions-1973" deck="p8" />

<div class="note-text mt-sm">4526 applicants to the six largest departments, in 24 counts.</div>

<!--
**Say:** a table of counts, not of people: each row says how many; the first column is only the row number. The university was checking itself for bias in admissions.
**If asked:** the paper's figures for all 101 departments (8442 men, about 44% admitted; 4321 women, about 35%) are a different table from these six departments (44.5% and 30.4%).
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Admission Rates, Overall and by **Department**

<div class="note-text">Applicants to the six largest departments, 1973.</div>

<SimpsonSplit src="p8_tables" field="berkeley" unit="%" split-label="split by department" instruction="Split the applicants by department; watch the widths." class="fig-fill mt-sm" />

<!--
**Ask:** is this bias against women?
**Do:** the opening state: men 1198 of 2691 = 44.5%, women 557 of 1835 = 30.4%. Press "split by department": six pairs, bar width = applicants. Men 62.1, 63.0, 36.9, 33.1, 27.7, 5.9%; women 82.4, 68.0, 34.1, 34.9, 23.9, 7.0% (A to F). Women are admitted more often in A, B, D and F. Press "merge".
**Say:** watch the widths, not the heights.
(~3 min)
-->

---
hideInToc: true
---

# Each Overall Rate as a Weighted Mean of Six **Rates**

<div class="card card-primary pad-compact table-compact mt-sm">

| Dept. | men: applied | men: admitted | women: applied | women: admitted |
|--|--|--|--|--|
| A | 825 | 62.1% | 108 | 82.4% |
| B | 560 | 63.0% | 25 | 68.0% |
| C | 325 | 36.9% | 593 | 34.1% |
| D | 417 | 33.1% | 375 | 34.9% |
| E | 191 | 27.7% | 393 | 23.9% |
| F | 373 | 5.9% | 341 | 7.0% |
| all | 2691 | 44.5% | 1835 | 30.4% |

</div>

<FormulaSteps steps="
  \text{women} = (108 \times 82.4\% + \ldots + 341 \times 7.0\%) \div 1835
  = (89 + 17 + 202 + 131 + 94 + 24) \div 1835 = 30.4\%
  \text{men} = (512 + 353 + 120 + 138 + 53 + 22) \div 2691 = 44.5\%
" />

<div class="note-text mt-sm">Admitted: 557 women, 1198 men. Simpson's paradox. The confounder: the department each applicant chose.</div>

<!--
**Say:** each product, rounded to whole people, is that department's admitted count. 51% of the men and 7% of the women applied to A and B, the two departments that admit most. The plain means of the six rates: 38.1% for men, 41.7% for women.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Severe COVID in Israel by Vaccination and by **Age**

<div class="note-text">Severe COVID patients in hospital, 15 August 2021, Israeli Ministry of Health; table by J. Morris, 17 August 2021, counts as printed.</div>

<SimpsonSplit src="p8_tables" field="israel" unit="per 100 000" split-label="split by age" instruction="Split by age; watch the widths." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: 301 of 5 634 634 vaccinated, 5.3 per 100 000; 214 of 1 302 912 not vaccinated, 16.4. Press "split by age": under 50, 11 of 3 501 118 (0.3) and 43 of 1 116 834 (3.9); 50 and over, 290 of 2 133 516 (13.6) and 171 of 186 078 (91.9).
**Say:** most vaccinated people are over 50, where severe disease is far more common: age is the confounder. Within each age group the vaccinated rate is the lower one.
**If asked:** Morris later wrote that his table had two copy typos, "the 91.9 was 90.9 and 2,133,516 was 2,170,563"; the counts as printed add up to the table's totals and give his rates, so the slide shows them.
(~3 min)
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
  question="A column of 344 cells holds 2 NA; the other 342 add to 15 021.3 mm. The mean with the NA set to 0 is:"
  :options="['43.92 mm', '43.67 mm', '43.99 mm', '37.86 mm']"
  :correct="1"
  explanation="15 021.3 ÷ 344 = 43.67 mm: the two zeros add nothing to the sum and two to the count."
/>

---
hideInToc: true
---

<MCQ
  question="The values 2, 4, 4, 6 mm. Their s is:"
  :options="['1.41 mm', '1.63 mm', '2.00 mm', '2.67 mm']"
  :correct="1"
  explanation="Mean 4; squared deviations 4, 0, 0, 4, sum 8; 8 ÷ 3 = 2.67 mm², whose root is 1.63 mm. Dividing by 4 gives 1.41."
/>

---
hideInToc: true
---

<MCQ
  question="One mass of 6300 g is typed as 63 000 g. Which number stays the same?"
  :options="['the mean', 's', 'the median', 'the sum']"
  :correct="2"
  explanation="The median reads the middle of the sorted list; the heaviest bird stays the heaviest. The mean goes from 4202 to 4368 g."
/>

---
hideInToc: true
---

<MCQ
  question="68 Chinstrap, all on Dream; 124 birds on Dream; 344 birds in all. P(Chinstrap | Dream) is:"
  :options="['0.20', '0.36', '0.55', '1']"
  :correct="2"
  explanation="Only the 124 birds on Dream are counted: 68 ÷ 124 = 0.55. 68 ÷ 344 = 0.20 is P(Chinstrap); P(Dream | Chinstrap) = 1."
/>

---
hideInToc: true
---

<MCQ
  question="Five independent looks at noise, each with a 5% chance of a false find. At least one false find:"
  :options="['0.05', '0.23', '0.25', '0.77']"
  :correct="1"
  explanation="1 − 0.95⁵ = 1 − 0.77 = 0.23. Adding 5 × 0.05 = 0.25 counts the runs with two finds twice."
/>

---
hideInToc: true
---

<MCQ
  question="Mean body mass: Biscoe 4716 g, Torgersen 3706 g; the Adelie alone: 3710 g and 3706 g. The islands differ because:"
  :options="['Biscoe has more food', 'most birds on Biscoe are Gentoo', 'the means are wrong', 'chance']"
  :correct="1"
  explanation="123 of Biscoe's 167 birds are Gentoo, 5076 g on average; an Adelie weighs the same on both islands."
/>
