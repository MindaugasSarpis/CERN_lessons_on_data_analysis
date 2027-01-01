---
layout: cover
title: "Describing Data and Probability"
aims: [reproducibility, data-and-files]
---

<!--
**Before the lecture:** a coin for each student (slide 49); run the slide 33 prompt on the room's chat tools with `penguins.csv`.
**If late, skip in this order:** the slider presses of slide 45, slide 27, slide 9, the last two presses of slide 53.
**Say:** a table of 344 penguins, one row per bird.
**Ask:** of a column of 342 lengths you are told only the mean. What do you know about one bird? Take two answers, write them on the board.
(~1 min)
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

<div class="note-text mt-sm">The 344 birds are a sample of those that nest on three islands.</div>

<!--
**Say:** three islands, three summers, 2007 to 2009; each row is one adult bird at its nest. Row 4 is a bird with no measurement: the file writes `NA`.
**If asked:** the species are Adelie 152, Chinstrap 68, Gentoo 124.
(~3 min)
-->

---
class: fill
hideInToc: true
---

# What Was Measured on Each **Bird**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_measures.svg">

<div class="note-text mt-sm">In row 1 the bill is 39.1 mm long and 18.7 mm deep.</div>

<!--
**Say:** row 1 also has a flipper of 181 mm and a mass of 3750 g. The bill is measured along its upper ridge; depth is its height at the base. Mass in grams, the rest in millimetres.
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# Flipper Lengths of 342 Birds and Their **Mean**

<img v-if="$clicks < 1" class="fig fig-fill mt-sm" src="/figures/viz_p08_flipper_mean.svg">
<img v-else class="fig fig-fill mt-sm" src="/figures/viz_p08_flipper_hist.svg">

<div v-if="$clicks < 1" class="note-text mt-sm">342 of the 344 birds were measured.</div>
<div v-else class="note-text mt-sm">Each bar counts the birds in a bin of 5 mm; the mean’s bin holds 19.</div>

<!--
**Ask:** where will most of the 342 birds lie? Everyone draws the bars they expect on paper, around the mean. One peak at about 200 mm is the likely drawing.
**Do:** click: the birds. The peaks are at 190–195 mm (62 birds) and 215–220 mm (36); the mean lies between them, in a bin of 19, 6% of the birds. Compare with the answers on the board.
**Ask:** why two peaks? Write the reasons on the board.
**Ask:** when someone says "species": Adelie, Chinstrap or Gentoo, which fills the bin of the mean? Count the hands, write the three numbers down, leave both questions open until slide 62.
**Say:** a correct mean, and few birds near it. Which numbers do describe this column, and which rows do they leave out?
**If asked:** the median is 197 mm; 6 birds measure 201 mm, the nearest whole millimetre to the mean.
(~3.5 min)
-->

---
layout: section
hideInToc: true
---

# Checking a **Table**

Before any mean, we count the missing cells and find out why.

<!--
**Say:** 342 values went into the 200.9 mm. First: which two are missing, and can the others be trusted?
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

<div class="note-text mt-sm">This file writes NA.</div>

<!--
**Say:** an empty cell or a word cannot be added; −999 can, and nothing warns. The mark is found in the file or its description, then counted.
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

<div v-click class="note-text mt-sm">2 × 5 + 9 × 1 = 19 cells in 11 rows are NA.</div>

<!--
**Ask:** four columns miss 2 cells each and sex misses 11, 19 in all: how many birds is that? 11: rows 4 and 272 miss all five, nine more rows miss only the sex. Click.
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

<div class="note-text mt-sm">Sex was read from a blood sample.</div>

<!--
**Skip if late.**
**Say:** the reasons are in the `Comments` column of the package's raw table, the same 344 birds with 17 columns. Rows 9–12 are the two pairs of nests N5 and N6 on Torgersen, 9 November 2007: missing values come in clusters. A primer is the short piece of DNA that starts the copying of a gene in the test.
**If asked:** the nine birds without sex but with a mass weigh 4006 g on average, against 4202 g for all 342.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Five Checks, Each with a **Count**

<div class="note-text">Each rule is written before the count.</div>

<FiveChecks src="p8_tables" field="five_checks" instruction="Plant a mistake and read which check counts it." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: Completeness 11 rows; the other four checks 0.
**Ask:** a mass of 3750 g is typed as 3.75, in kilograms: which of the five checks counts it?
**Do:** press "mass in kg": Units 1.
**Do:** press "row 1 twice": Uniqueness 1.
**Ask:** and NA written as −999? Completeness is the likely answer.
**Do:** press "NA as −999": Units 2, Consistency 2; Completeness stays at 11 rows.
**If asked:** each press starts from the published file. "mass in kg" makes row 1 3.75 g, so Units finds 3.75–6300 g; "row 1 twice" gives 345 rows; "NA as −999" leaves Completeness at 11 rows, 11 cells. Optional presses: "a depth erased", Completeness 12 and Consistency 1; "adelie", Validity 1.
**Say:** the zeros are written down too. A rule comes from what a column means, not from the values found in it; a zero counts only because the rule can catch a mistake. −999 passes Completeness; Units catches it, and Consistency 2: its rule "bill longer than deep" fails, since −999 is not longer than −999. Each press starts from the published file.
**If asked:** this table has no bird id; the raw table has one, so Uniqueness here means no two rows equal in every column. A flipper typed in centimetres, 18.1, breaks Units as well.
(~3 min)
-->

---
hideInToc: true
---

# Rows Left When Every NA Row Is **Dropped**

<QuickCheck>
<template #task>

Drop the 11 rows with an `NA`: rows left, bills lost?

</template>
<template #answer>

333 rows left; 9 measured bills lost.

</template>
</QuickCheck>

<!--
**If asked:** 11 rows dropped, but 2 of them had no bill length.
(~1 min)
-->

---
hideInToc: true
class: cern
---

# ATLAS Data Certified for Physics, **2015–2018**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_dq_chain.svg">

<div class="note-text mt-sm">95.6% of the recorded proton–proton data at 13 TeV was certified for physics (arxiv.org/abs/1911.04632).</div>

<!--
**Say:** ATLAS is an experiment at CERN's Large Hadron Collider. The same two steps as the five checks: a rule per part of the detector, and a count of what passed. Data are flagged in luminosity blocks, about one minute each; the good blocks go into the Good Runs List, which every analysis reads.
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
**Say:** the rows are checked. Now the mean, and the spread around it, are built from four birds whose values can be added by hand.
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

<div class="note-text mt-md"><em>i</em> numbers the rows with a value, 1 to <em>N</em> = 4.</div>

<!--
**Say:** row 5 is *i* = 4: the row with NA gets no number. N = 4 here; 342 in the whole column. *i* is a label, not a measurement; here it starts at 1, where Python counts from 0. The rows numbered are the rows that have a value, and N counts them.
(~1.5 min)
-->

---
class: fill
hideInToc: true
---

# The i-th Value: **xᵢ**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_four_bills.svg">

<div class="note-text mt-sm">x<sub>i</sub> is the i-th value. x<sub>4</sub> = 36.7 mm is in row 5 of the file.</div>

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

<div class="note-text mt-sm">Start at 0 and add each value once.</div>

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

$\bar{x}$, read “x bar”, is the mean: the sum divided by the count.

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

<div class="note-text mt-sm">A deviation is a value minus the mean. The deviations always add to 0.</div>

<!--
**Say:** they add to 0 for any values, so their mean says nothing about the spread.
**If asked:** why 0: Σ(xᵢ − $\bar{x}$) = Σxᵢ − N × $\bar{x}$ = 155.6 − 4 × 38.9 = 0, since $\bar{x}$ is Σxᵢ ÷ N.
**Ask:** how can a spread be measured if the deviations always cancel? Square them first.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Each Deviation Drawn as a **Square**

<div class="note-text">A square is never negative, so nothing cancels. The squares add to 7.20 mm².</div>

<MissSquares src="p8_penguins" field="four_bills" unit="mm" x-label="bird i" y-label="bill length (mm)" line-label="line at" sum-label="sum of the squares" :presets="[39.5, 38, 'the mean']" :mu="38.9" :min="37.5" :max="40.5" :step="0.1" stage="squares" instruction="Move the line and read the sum." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: the line on the mean, 38.9 mm; the squares add to 7.20 mm².
**Ask:** the line moves off the mean: does the total area grow or shrink? Four squares change at once.
**Do:** press "39.5": 8.64.
**Do:** press "38": 10.44.
**Do:** press "the mean": 7.20, the smallest.
**If asked:** the four squares at the mean are 0.04, 0.36, 1.96 and 4.84 mm².
**Say:** for a line at m the sum is 7.20 + 4 × (m − 38.9)²: 8.64 at 39.5, 10.44 at 38. The second part is never negative, so the mean gives the smallest sum (the same identity as in Why the Divisor Is N − 1).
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

The variance is the sum of the squares divided by N − 1. Its unit is mm².

</div>

<!--
**Say:** the divisor is N − 1, since $\bar{x}$ came from these same values. The four values lie closer to their own mean than to any other number (the demo: 7.20 was the smallest sum), so their squares are too small for the whole column. Whether ÷ 3 corrects this is tested by drawing.
**If asked:** the reason, with the numbers of a draw, is in For the Curious.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Variance of Four Bills, Drawn 100 000 **Times**

<div class="note-text">29.72 mm² is the mean squared deviation of all 342 bills.</div>

<FourDraws src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm" x-label="bill length (mm)" count-label="bills" :size="4" :seed="8" :batches="[1000, 100000]" instruction="Draw four bills, then many: compare ÷ 4 with ÷ 3." class="fig-fill mt-sm" />

<!--
**Say:** four bills should tell the spread of the column they come from: ÷ 4 or ÷ 3? Here the 342 bills are the whole pool, so the target is the plain mean of their squares, 29.72 mm².
**Do:** the opening state: target 29.72 mm², no draw.
**Ask:** ÷ 4 always gives three quarters of ÷ 3. Which of them lands on 29.72 mm² on average, or neither?
**Do:** press "draw four": ÷ 4 = 43.4, ÷ 3 = 57.9 mm².
**Do:** press "100 000 draws": ÷ 4 = 22.3, ÷ 3 = 29.7 mm².
**If asked:** the first four bills are 34.5, 45.7, 37.8 and 51.3 mm; one draw lands far from the target on either side. "1000 draws" gives 22.1 and 29.5 mm².
**Say:** four values lie closer to their own mean than to the mean of all 342, so ÷ 4 comes out at 0.75 of the target; ÷ 3 agrees on average. The draws are seeded: a fixed start number makes them repeat. A bill can be drawn twice.
**If asked:** For the Curious splits the first draw's 183.8 mm² into 173.6 and 10.2.
**If asked:** ÷ 3 is right for s² on average, not for s: the root of four bills averages 5.13 mm over the 100 000 draws, against 5.45 mm for all 342.
(~4 min)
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

<div class="note-text mt-md">The standard deviation is the root of the variance, in mm.</div>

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

In cm, 3.91, 3.95, 4.03, 3.67: mean, s², s?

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
| $\bar{x}$ | 38.9 mm | 43.92 mm |
| $s^2$ | 2.40 mm² | 29.81 mm² |
| $s$ | 1.55 mm | 5.46 mm |

</div>

<!--
**Say:** for the 342: Σ x = 15 021.3 mm, the squares add to 10 164.2 mm²; divided by N 29.72 mm², by N − 1 29.81 mm². For four values the divisor changes the first digit (1.80 or 2.40 mm²), for 342 the third.
**Ask:** why is s larger for 342 birds than for four? The four are Adelie of one island; the 342 are three species. A large s can come from several groups in one column: back to the reasons on the board.
**If asked:** 29.81 uses N − 1 because the 342 are a sample of the birds on the islands; in the draws of four they were the whole pool, so the target there was 29.72.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Bills Within One s of the **Mean**

<div class="note-text">The band runs <em>k</em> times <em>s</em> = 5.46 mm either side of the mean, 43.92 mm.</div>

<SpreadBand src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm" x-label="bill length (mm)" instruction="Guess the share inside, then count; move k." class="fig-fill mt-sm" />

<!--
**Skip if late.**
**Ask:** what share of the 342 bills lies within one s of the mean? Take two or three guesses. Six in ten: 0.60.
**Do:** the opening state: k = 1, the band 38.46–49.38 mm, the count hidden; take the guesses.
**Do:** press "count": 204 of 342, 0.60.
**Do:** press "2 s": 336 of 342, 0.98.
**If asked:** at k = 1, 69 lie below and 69 above; at 2 s the band is 33.00–54.84 mm, 1 below and 5 above; at k = 3 all 342 are inside.
**If asked:** in any column fewer than a quarter of the values lie beyond 2 s: each adds more than 4 s² to a sum of squares that is (N − 1) s². Here 6 of 342. The share within one s depends on the shape.
**Say:** the band runs from 43.92 − 5.46 = 38.46 mm to 43.92 + 5.46 = 49.38 mm. The count is the check of what s means: most values within one s, nearly all within two.
(~2.5 min)
-->

---
hideInToc: true
---

# The Median: the Middle of the Sorted **Values**

<div class="card card-primary pad-compact table-compact mt-md">

| | sorted | median |
|--|--|--|
| four bills | 36.7, **39.1**, **39.5**, 40.3 | (39.1 + 39.5) ÷ 2 = 39.3 mm |
| 342 bills | values 171 and 172: 44.4, 44.5 | 44.45 mm |

</div>

<div class="note-text mt-sm">Half the values lie below the median.</div>

<!--
**Say:** with an even count, the median is the mean of the middle two. Sorting first, then counting to the middle: 342 ÷ 2 = 171, so the 171st and the 172nd. The means: 38.9 mm for the four, 43.92 mm for the 342.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Mean and the Median When One Value Is **Wrong**

<div class="note-text">An outlier is a value far from the rest.</div>

<MeanMedianDrag src="p8_penguins" field="body_mass_g" unit="g" x-label="body mass (g)" :typo-from="6300" :typo-to="63000" :add-value="-999" :mode-buttons="false" instruction="Drag a value or press a button: read mean, median, s." class="fig-fill mt-sm" />

<!--
**Say:** 342 body masses; one value is added or changed.
**Do:** the opening state: mean 4202 g, median 4050 g, s 802 g.
**Ask:** one −999 is added to the 342 masses; or one mass gets a zero too many, 63 000 g for 6300 g. Which moves more each time, the mean or the median?
**Do:** press "add a −999": mean 4187 g, median 4050 g.
**Do:** press "63 000 for 6300": mean 4368 g, median 4050 g.
**Do:** press "zoom to the birds", then drag the arrow back to about 6300 g.
**If asked:** with −999, N is 343 and s 849 g, and the axis starts at −2000 g; with 63 000 g, s is 3277 g and the axis reaches 70 000 g. Each mistake starts from the opening state.
**Say:** this file writes NA; a file that wrote −999 would do this to every mean. Whether an outlier is a mistake is found in the source, not in the plot.
(~3 min)
-->

---
hideInToc: true
---

# Percentiles and Quartiles of the Body **Masses**

<div class="card card-primary pad-compact table-compact mt-sm">

| Share of the 342 sorted masses | body mass |
|--|--|
| 5% | 3150 g |
| 25% | 3550 g |
| 50% | 4050 g |
| 75% | 4750 g |
| 95% | 5650 g |

</div>

<div class="note-text mt-md">A percentile is the value that share of the way along the sorted list.</div>

<!--
**Say:** the quartiles are the 25th and 75th percentiles. The rule: count share × N places along the sorted values; a whole number, halfway between that value and the next; otherwise the next value up. 5%: 17.1 places, the 18th value; 25%: 85.5, the 86th; 50%: 171, the 171st and 172nd; 75%: 256.5, the 257th; 95%: 324.9, the 325th.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Box Plot of the 342 Body **Masses**

<div class="note-text">The box holds the middle half. The whiskers reach the last values within 1.5 box lengths.</div>

<MeanMedianDrag src="p8_penguins" field="body_mass_g" unit="g" x-label="body mass (g)" :typo-from="6300" :typo-to="63000" :add-value="-999" mode="quart" hold-axis keep-box instruction="Press a mistake and read the box and the whiskers." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: the box 3550–4750 g, whiskers 2700 and 6300 g.
**Do:** press "add a −999": the box does not move; an arrow at the left edge.
**Ask:** 6300 g becomes 63 000 g: does the box move, does the upper whisker?
**Do:** press "63 000 for 6300": the upper whisker stops at 6050 g.
**Do:** press "mean and s": s 3277 g; the dimmed box has not moved.
**If asked:** the box is 1200 g wide and holds the middle half of the birds; the median is 4050 g; the limits 1.5 box lengths out are 1750 and 6550 g, and no mass lies beyond them. With 63 000 g the mean is 4368 g and the band 1090–7645 g.
**If asked:** 1.5 box lengths is a convention; on a Gaussian curve it leaves 0.7% of the values beyond the whiskers.
**Say:** look up a value beyond the whiskers in the source before deciding whether to delete it.
(~2 min)
-->

---
hideInToc: true
---

# The Lightest Bird Typed as 270 **g**

<QuickCheck>
<template #task>

2700 g typed as 270 g: which numbers change?

</template>
<template #answer>

The mean, s and the lower whisker change.

</template>
</QuickCheck>

<!--
**Say:** mean 4202 → 4195 g, s 802 → 826 g; the lower whisker stops at 2850 g, the next-lightest bird, and 270 g shows beyond it. The median and the quartiles stay: they read a place in the sorted list; the lightest bird stays the lightest.
(~1 min)
-->

---
hideInToc: true
---

# The Mean Bill Length, by Hand and by **Machine**

<MachineCheck
  asked="What is the mean bill length? (penguins.csv given)"
  tool="Claude, told to answer as a chat assistant that runs Python (not the chat app); file attached; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="15 021.3 mm ÷ 342 = 43.92 mm; 342 of 344 values, 2 NA left out"
  machine="43.92 mm in all three; each named the 2 NA and the 342 values"
/>

<!--
**Prepared:** the prompt run on the room's chat tools before the lecture, `penguins.csv` attached; replace the machine's line if it differs.
**Say:** the count, 342, shows which rows went into the mean. Here all three runs read the file, left the 2 NA out and said so.
**If asked:** the same question as a specification (344 rows, NA is missing, the mean over the rows with a value, the counts, the code) gave the same 43.92 mm, 342 used, 2 left out, with a script of eleven lines.
**Ask:** another script gives 43.67 mm from the same file, with no mistake in its sum: what did it do with the 2 NA?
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

<div class="note-text mt-sm">Report the count and the treatment of NA with the mean.</div>

<!--
**Say:** each line is one decision in a script; a machine's answer is one of these lines. The three runs took the first; a script that drops every row with any NA takes the third without a warning.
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
**Say:** the mean said where the column is centred. The first picture also held a count, 19 birds of 342 near the mean; a count divided by a count is a probability.
(~0.5 min)
-->

---
hideInToc: true
---

# Three Species as Shares of 344 **Birds**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_species_bar.svg">

<div class="note-text mt-sm">152 of the 344 birds are Adelie, a share of 0.44.</div>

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
  P(\text{Adelie}) = \frac{152}{344} = 0.44
  P(\text{not Adelie}) = 1 − 0.44 = 0.56
  P(\text{flipper 200 to 205 mm}) = \frac{19}{342} = 0.06
" />

<div class="card card-primary pad-compact mt-md">

P(A) is read “P of A”. A is a statement, true or false for each row.

</div>

<!--
**Say:** a probability lies between 0 and 1; A and not A add to 1: 152 + 192 = 344. The last line is the bin that holds the mean flipper length, 19 of the 342 measured birds: a bird drawn at random lies there with probability 0.06.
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

<div class="note-text mt-sm">At random means every bird has the same chance.<span v-if="$clicks >= 2"> The share approaches P(Adelie) = 0.44.</span></div>

<!--
**Say:** one bird is drawn, written down and put back; A Adelie, C Chinstrap, G Gentoo. The line is the share of Adelie among the birds drawn so far. The first ten: 4 Adelie, 0.40.
**Ask:** where will the line be after 100 draws, and after 1000? Take two numbers for each.
**Do:** click: 45 of 100, 0.45. Click: 438 of 1000, 0.438, and the dashed line of the table, 152 ÷ 344 = 0.442.
**Say:** so a share of rows is also the chance for one row drawn at random. A coin is a table of two rows, heads and tails, drawn from again and again.
**If asked:** the draws are seeded, so they repeat.
**If asked:** how near? One draw is 1 (Adelie) or 0, with variance 0.442 × 0.558 = 0.247; the share of n draws scatters by √(0.247 ÷ n): 0.050 at 100, 0.016 at 1000. The draws came out 0.008 and 0.004 away.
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

<div class="note-text mt-sm">“And” means both are true in the same row, so it is one cell of the table.</div>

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
**Do:** click the column "Dream": 56 ÷ 124 = 0.45 Adelie.
**Ask:** and of the Adelie, what share lives on Dream: the same 0.45, more or less?
**Do:** click the row "Adelie": 56 ÷ 152 = 0.37 on Dream.
**If asked:** on Dream, 68 ÷ 124 = 0.55 Chinstrap and 0 Gentoo; of the Adelie, 44 ÷ 152 = 0.29 on Biscoe and 52 ÷ 152 = 0.34 on Torgersen.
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

<div class="note-text mt-md">Both have 56 birds above the line, but 124 or 152 below it.</div>

<!--
**Say:** swapping A and B is a common mistake with a conditional probability.
(~2 min)
-->

---
hideInToc: true
---

# A Rapid COVID Test on 100 000 **People**

<div class="card card-primary pad-compact table-compact mt-sm">

| Infected | Positive among the infected | Positive among the others |
|--|--|--|
| 0.5% | 53.0% | 0.4% |

</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| 100 000 people | test positive | test negative | all |
|--|--|--|--|
| infected | 265 | 235 | 500 |
| not infected | 398 | 99 102 | 99 500 |
| all | 663 | 99 337 | 100 000 |

</div>

<div class="note-text mt-sm">Rates for people without symptoms, from Cochrane review CD013705 (2025), applied to 100 000 people.</div>

<!--
**Say:** a rapid antigen test, which looks for a protein of the virus, on people without symptoms, from a Cochrane review: a new table, of people. Three rates are known.
**Ask:** a person tests positive. How likely are they infected? Everyone writes a number, then hands up: above one half, or below?
**Do:** click: the rates as counts. 0.5% of 100 000 is 500; 53% of 500 is 265; 0.4% of 99 500 is 398. A 2 × 2 table: truth in the rows, decision in the columns. The answer to the guess is counted from it: 0.40.
(~2.5 min)
-->

---
hideInToc: true
---

# Three Shares of the Rapid **Test**

<FormulaSteps steps="
  \text{efficiency (sensitivity)} = P(\text{positive} | \text{infected}) = \frac{265}{500} = 0.53
  \text{false-alarm rate} = P(\text{positive} | \text{not infected}) = \frac{398}{99\,500} = 0.004
  \text{purity} = P(\text{infected} | \text{positive}) = \frac{265}{663} = 0.40
" />

<div class="note-text mt-md">Efficiency and the false-alarm rate are read along a row, purity down a column.</div>

<!--
**Do:** click once: the false-alarm rate. Click again: purity, 0.40; compare with the room's guesses.
**Say:** that person is one of the 663 in the positive column, drawn at random: 265 of them are infected. The review gives 53.0% for people tested where testing was open to anyone, and 99.6% of the not infected testing negative.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The 663 People Who Test **Positive**

<div class="note-text">The base rate is the share infected before the test.</div>

<NaturalFrequencies src="p8_tables" field="rapid_test" instruction="Move the share infected and watch the positives." class="fig-fill mt-sm" />

<!--
**Say:** of the 663 positive, 398 are not infected, 265 are.
**Do:** the opening state: purity 265 ÷ 663 = 0.40.
**Skip if late:** the two slider presses; keep the opening state.
**Ask:** ten times more people are infected: does a positive result mean more, or less?
**Do:** share infected to 5%: purity 0.87.
**Do:** share infected to 0.1%: purity 0.12; then back to 0.5%.
**If asked:** at 5%, 2650 infected and 380 not among the positive; at 0.1%, 53 and 400.
**If asked:** the slider keeps the 53.0% and the 99.6% fixed; in practice both depend on who is tested. Purity hangs on the 99.6%: with 99.5% it is 0.35, with 99.7% 0.47.
**Say:** 0.4% of the 99 500 not infected is more people than 53% of the 500 infected. P(positive | infected) = 0.53 and P(infected | positive) = 0.40 are different counts: the first is read along the infected row, the second down the positive column.
(~3 min)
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
  P(\text{Adelie and Biscoe}) = \frac{44}{344} = \frac{44}{168} \times \frac{168}{344} = 0.262 \times 0.488 = 0.128
  P(A \; \text{and} \; B) = P(A | B) \times P(B) = P(B | A) \times P(A)
  P(A | B) = \frac{P(B | A) \times P(A)}{P(B)}
  P(\text{infected} | \text{positive}) = \frac{0.53 \times 0.005}{0.00663} = 0.40
" />

<div class="note-text mt-sm">The product rule, then Bayes’ rule: both sides divided by P(B).</div>

<!--
**Say:** back to the penguins, "and" and "given" in one line: 44 Adelie of 344 birds, 168 birds on Biscoe. The share of Adelie on the island, 44 of 168, times the share of the island among all birds, 168 of 344: the 168 is divided out and multiplied back in. The first fraction is P(Adelie | Biscoe), the second P(Biscoe). Nothing about penguins was used, only that both fractions count rows.
**Say:** the same cell along the Adelie row: 44 ÷ 152 × 152 ÷ 344 = 0.289 × 0.442 = 0.128. Two products for one cell; divide both by P(B) and one conditional gives the other: P(A | B) = P(B | A) × P(A) ÷ P(B), Bayes' rule. For the test: 0.53 × 0.005 ÷ 0.00663 = 0.40, the purity counted from the table; 0.00663 = 0.53 × 0.005 + 0.004 × 0.995 is the share of all people who test positive.
**Ask:** the same for the Gentoo on Biscoe? 124 ÷ 168 × 168 ÷ 344 = 0.738 × 0.488 = 0.360 = 124 ÷ 344. And P(Biscoe | Gentoo) = 124 ÷ 124 = 1: every Gentoo lives on Biscoe, not every bird on Biscoe is a Gentoo.
(~3.5 min)
-->

---
hideInToc: true
---

# Independent Events: Sex and **Species**

<div class="card card-primary pad-compact table-compact mt-md">

| 333 birds with sex known | female | share |
|--|--|--|
| Adelie | 73 of 146 | 0.50 |
| Chinstrap | 34 of 68 | 0.50 |
| Gentoo | 58 of 119 | 0.49 |
| all | 165 of 333 | 0.50 |

</div>

<div class="note-text mt-md">Independent means that B (species) says nothing about A (female), so P(A | B) = P(A).</div>

<!--
**Say:** an event is a statement that is true or false for a row drawn at random. Knowing the species does not help guess the sex; knowing the island does help guess the species: P(Gentoo) = 124 ÷ 344 = 0.36, P(Gentoo | Biscoe) = 124 ÷ 168 = 0.74. Counts give independence only approximately: 165 ÷ 333 × 119 = 59.0 Gentoo females expected, 58 counted.
**Say:** the study measured both adults of each nest, a male and a female: 172 nests of two birds. The equal sexes are how the birds were chosen, not a fact about penguins.
**If asked:** 119 birds with a chance of one half give a count that scatters by √(119 × 0.5 × 0.5) = 5.5, so 58 against 59.0 is no sign of dependence.
(~2 min)
-->

---
hideInToc: true
---

# Probabilities of Independent Events **Multiply**

<FormulaSteps steps="
  \text{independent} : \; P(A | B) = P(A)
  P(A \; \text{and} \; B) = P(A) \times P(B)
" />

<div class="card card-primary pad-compact table-compact mt-md">

| A, B | counted | P(A) × P(B) |
|--|--|--|
| female, Adelie (of 333) | 73 ÷ 333 = 0.219 | 0.495 × 0.438 = 0.217 |
| Adelie, Biscoe (of 344) | 44 ÷ 344 = 0.128 | 0.442 × 0.488 = 0.216 |

</div>

<div class="note-text mt-md">The product matches the count for sex and species, but not for island and species.</div>

<!--
**Say:** the product rule holds always: P(A | B) × P(B) gives the counted 0.219 and 0.128 exactly. For independent events P(A) may stand in place of P(A | B). First row: P(female) = 0.495 stands in for P(female | Adelie) = 0.500; the products differ by 0.002. Second row: 0.442 for 0.262: fewer of the birds on Biscoe are Adelie than of all birds, so the product is too large, 0.216 for 0.128.
**If asked:** the first row is of the 333 birds with a known sex: 73 of 146 Adelie are female, 146 of 333 are Adelie (0.438; of all 344 birds 152, 0.442), 165 of 333 are female.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Five Coin Tosses **Each**

<div class="card card-primary pad-compact mt-md">

Stand up if five tosses all give heads.

</div>

<div v-click class="note-text mt-md">In a room of 30, someone stands with probability 0.61.</div>

<!--
**Props:** a coin for each student, or a coin-toss page on a phone.
**Do:** everyone tosses one coin five times; who has five heads stands up; count those standing. Ask first who expects five heads from their own coin. Click after the count.
**Say:** each of you had 1 chance in 32; the room had many tries. For 20 people 0.47, for 40 0.72, for 60 0.85.
**If asked:** expected: 30 ÷ 32 ≈ 1 person standing in a room of 30; if nobody stands, (31 ÷ 32)³⁰ = 0.39.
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

</div>

</div>

<div v-click="1" class="mt-md">

<FormulaSteps at="2" steps="
  \text{five heads} : \; \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} = \frac{1}{32} = 0.031
  \text{not five} : \; 1 − \frac{1}{32} = \frac{31}{32} = 0.969
" />

</div>

<!--
**Do:** click: five heads, 1 ÷ 32; click: not five, 31 ÷ 32.
**Say:** one toss does not change the next: independent, so the halves multiply. Two tosses have four outcomes, one of them HH: a half of a half. Five heads: five tosses, five factors of one half; the 32 outcomes are the four of two tosses, doubled three more times.
**If asked:** the one half is assumed, not measured: both sides equally likely. Then all 32 outcomes are equally likely too.
(~2 min)
-->

---
hideInToc: true
---

# Nobody with Five Heads Among 1 to 30 **People**

<div class="grid-main gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

<v-clicks>

| People | nobody has five heads | somebody has |
|--|--|--|
| 1 | 0.969 | 0.031 |
| 2 | 0.969 × 0.969 = 0.938 | 0.062 |
| 10 | 0.728 | 0.272 |
| 30 | 0.386 | 0.614 |

</v-clicks>

</div>

<div class="card card-primary pad-compact">

$0.969^{30} = 0.39$

$1 − 0.39 = 0.61$

</div>

</div>

<div class="note-text mt-sm">Each further person multiplies by 31 ÷ 32, so 30 people give 30 factors.</div>

<!--
**Do:** one click per row; each row is the one before × 31 ÷ 32 = 0.96875. People toss independently. A power counts the factors: 0.969³⁰ has 30. Also: 3 people 0.938 × 0.969 = 0.909, 4: 0.881, 5: 0.853, 20: 0.530.
**Say:** 1 chance in 32 for one person; 0.61 for a room of 30.
(~2 min)
-->

---
hideInToc: true
---

# Twenty Looks, Each with a 5% Chance of a False **Find**

<FormulaSteps steps="
  P(\text{no false find in} \; k \; \text{looks}) = (1 − p)^k
  = (1 − 0.05)^{20}
  = 0.95^{20} = 0.36
  P(\text{at least one}) = 1 − 0.36 = 0.64
" />

<div class="note-text mt-md">Independent looks, each at another column or group. A false find: a result on pure noise, chance <em>p</em>.</div>

<!--
**Ask:** one look finds something in pure noise with a chance of 5%. Twenty looks: what chance of at least one? Take guesses before the second line.
**Say:** a find is a result that looks like something is there; a false find is one on pure noise, in data where nothing is there. Here each look gives one with probability 0.05. A look: another column, group, threshold or binning. The same steps as the coins, with 0.95 in place of 31 ÷ 32; k counts the looks, as 30 counted the people. One look 0.05, two 0.10, three 0.14; from 14 looks on (0.51), a false find is more likely than not.
**If asked:** two binnings or thresholds on the same rows share their noise, so such looks are not independent: for twenty of them the chance lies between 0.05, as for one look, and 0.64.
**If asked:** 5% is a convention; particle physics asks for about 3 in 10 million before it claims a discovery.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# At Least One False Find in k **Looks**

<div class="note-text">Each box is an independent look at noise. A box lights with probability 0.05.</div>

<TwentyLooks src="p8_tables" field="twenty_looks" instruction="Nothing is there. Press run and count the false finds." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: k = 20, at least one false find 0.64.
**Ask:** how many of the 20 boxes will light? On average 20 × 0.05 = 1.
**Do:** press "run once": box 20 lights.
**Do:** press "run 1000": 616 of 1000 runs have a find, 0.62.
**Skip if late:** the last two presses. **Do:** k to 14, "run 1000": 487 of 1000, 0.51 computed. **Do:** k to 1, "run 1000": 49 of 1000, 0.05 computed.
**Say:** nothing is there in any box. The computed share and the counted share agree.
**If asked:** do they agree? 642 of 1000 are expected, and such a count scatters by √(1000 × 0.64 × 0.36) = 15: 616 is 1.7 of these away. At k = 14, 487 against 512: 1.6.
(~4 min)
-->

---
hideInToc: true
---

# At Least One False Find in Ten **Looks**

<QuickCheck>
<template #task>

Ten independent looks at noise, 5% each: at least one false find?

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

Means, and how two columns go together, within groups and over the whole table.

<!--
**Say:** chance can make one find in twenty looks. The bin of the mean holds 19 birds, and a count of 19 scatters by about √19 = 4, far from the 62 and the 36 of the two peaks. What does a mean say when a table holds several groups?
(~0.5 min)
-->

---
hideInToc: true
---

# The Mean of All Birds from Three Species **Means**

<FormulaSteps steps="
  \text{plain} : \; \frac{38.79 + 48.83 + 47.50}{3} = 45.04 \, \text{mm}
  \text{weighted} : \; \frac{151 \times 38.79 + 68 \times 48.83 + 123 \times 47.50}{342} = 43.92 \, \text{mm}
  \text{all 342 bills} : \; \frac{15\,021.3}{342} = 43.92 \, \text{mm}
" />

<div class="note-text mt-md">In a weighted mean, each group counts as often as it has rows.</div>

<!--
**Say:** mean bill length: Adelie 38.79 mm (151 birds), Chinstrap 48.83 mm (68), Gentoo 47.50 mm (123). The Adelie are the largest group and have the shortest bills, so they pull the mean down. The weighted sum is 15 020.2 mm, not 15 021.3, because the three means are rounded; both give 43.92.
(~2 min)
-->

---
hideInToc: true
---

# The Mean of 100 and of 300 Birds **Together**

<QuickCheck>
<template #task>

100 birds at 40 mm, 300 at 48 mm: the mean bill?

</template>
<template #answer>

18 400 ÷ 400 = 46 mm.

</template>
</QuickCheck>

<!--
**Say:** (100 × 40 + 300 × 48) ÷ 400 = 18 400 ÷ 400 = 46: the 300 count three times as often as the 100. 44 is the plain mean of the two means.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Mean Body Mass on Three **Islands**

<div class="note-text">Bar width is the number of birds.<span v-click> A confounder is a third column that goes with both columns compared.</span></div>

<SimpsonSplit src="p8_penguins" field="mass_by_island_species" unit="g" split-label="split" color-by="stratum" instruction="Guess why Biscoe is higher, then split and press a bar." class="fig-fill mt-sm" />

<!--
**Ask:** does living on Biscoe make a penguin 1000 g heavier? Take two reasons before any press. No: an Adelie weighs the same on every island; Biscoe has the Gentoo.
**Do:** the opening state: Biscoe 4716 g, Dream 3713 g, Torgersen 3706 g.
**Do:** press "split", by species: the Adelie 3710, 3688 and 3706 g.
**Do:** press the Biscoe bar: (44 × 3710 + 123 × 5076) ÷ 167 = 4716 g.
**Do:** click: the definition of a confounder. Then press "merge".
**If asked:** the counts are 167, 124 and 51 birds; the Chinstrap on Dream weigh 3733 g (68), the Gentoo on Biscoe 5076 g (123).
**If asked:** is 22 g nothing? The 151 Adelie masses have s = 459 g, and the mean of about 50 birds scatters by s ÷ √50 = 65 g, so 22 g is well inside chance.
**Say:** the Adelie means of the three islands agree within 22 g. For the Adelie the 1000 g between the islands is gone. Biscoe's mean is high because 123 of its 167 birds are Gentoo: an island's mean is the weighted mean of its species. Species goes with the island and with the mass: a confounder, a third column that goes with both columns compared.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# r Read on Two Scatter **Plots**

<img class="fig fig-fill mt-sm" src="/figures/viz_p08_r_two.svg">

<div class="note-text mt-sm"><em>r</em>, from −1 to +1, measures how closely two columns follow a line. Filled points lie on one side of both means.</div>

<!--
**Say:** now two columns at once. r runs from −1 to +1. It says how closely two columns follow a line: its size, how close to a line; its sign here, the larger count, same side or opposite. The two lines are the two means. A filled point is on the same side of both: a long flipper and a heavy bird, or a short one and a light bird. An open point is on opposite sides. Flipper and mass: 297 of 342 on the same side, 45 opposite, r = +0.87. Bill length and depth: 107 and 235, r = −0.24. r adds the products of the two deviations, so a bird far from both means counts more than one near them; the count agrees with the sign here, it does not have to.
**If asked:** the formula is in For the Curious.
**If asked:** why −1 to +1? Write both deviations in units of s, u and v: r = Σuv ÷ (N − 1). Σ(u − v)² = 2 (N − 1)(1 − r) is never negative, so r ≤ 1; Σ(u + v)² gives r ≥ −1.
**If asked:** r sees lines only: for x = −2, −1, 0, 1, 2 and y = x², r is 0.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Bill Depth Against Bill Length, by **Species**

<div v-click class="note-text">Simpson's paradox is a relation that reverses when the table is split into groups.</div>

<SplitScatter src="p8_penguins" field="length_depth_species" unit="mm" x-label="bill length (mm)" y-label="bill depth (mm)" instruction="Guess the sign of r within one species, then split." class="fig-fill mt-sm" />

<!--
**Ask:** before any press: over all 342 birds r is −0.24. What is its sign within one species? Hands up for plus, for minus.
**Do:** the opening state: one colour, r shown as "?".
**Do:** press "show the sides": 107 same, 235 opposite, r = −0.24.
**Do:** press "split by species": r = +0.39, +0.65 and +0.64.
**If asked:** the mean lines of all birds are at 43.92 and 17.15 mm. By species: Adelie 151 birds, 93 and 58; Chinstrap 68, 55 and 13; Gentoo 123, 96 and 27; sum 244 and 98. Pressing "Gentoo" shows that species alone, its means 47.50 and 14.98 mm.
**Ask:** where does the minus over all birds come from? The step between the species.
**Do:** press "species means": from Adelie to Gentoo, 8.7 mm longer and 3.4 mm shallower.
**Do:** click: the definition of Simpson's paradox.
**If asked:** the species means are Adelie 38.79 and 18.35 mm, Chinstrap 48.83 and 18.42, Gentoo 47.50 and 14.98.
**If asked:** could r be chance? With the depths shuffled among the 342 birds r scatters about 0 by 1 ÷ √341 = 0.054: −0.24 is 4.3 of these away. For the species, 1 ÷ √(N − 1) is 0.08, 0.12 and 0.09: 4.8, 5.3 and 7.1 away.
(~3.5 min)
-->

---
hideInToc: true
---

# What Must Be Ruled Out Before “A Causes **B**”

<div class="card card-primary pad-compact table-compact mt-md">

| Rule out | In this lecture |
|--|--|
| chance | twenty looks: 0.64 for a false find |
| a confounder | species, with island, mass and bill |
| selection: which rows are in | adults at study nests; 2 of 344 not measured |

</div>

<div class="note-text mt-sm">An experiment assigns the treatment at random, so a third column goes with it only by chance.</div>

<!--
**Say:** cause: a change in one thing that brings a change in another. The treatment is what an experiment changes on purpose. Species goes with the island, body mass, bill length and bill depth; the birds are adults at study nests, in the egg stage. Nobody assigned a bird to an island or a bill to a bird: the table is an observation.
**If asked:** the direction must be settled too: r is the same with the two columns swapped, so it cannot tell "A causes B" from "B causes A".
**If the admissions or the vaccine table were shown:** the department, and age, are the confounders there.
(~2.5 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# Mean and s of the Flipper Lengths by **Species**

<div class="grid-side fig-fill gap-md mt-sm">

<img v-if="$clicks < 1" class="fig fig-fill" src="/figures/viz_p08_flipper_plain.svg">
<img v-else class="fig fig-fill" src="/figures/viz_p08_flipper_species.svg">

<div>

<div v-click="1" class="card card-primary pad-compact table-compact">

| | birds | mean (mm) | s (mm) |
|--|--|--|--|
| all | 342 | 200.9 | 14.1 |
| Adelie | 151 | 190.0 | 6.5 |
| Chinstrap | 68 | 195.8 | 7.1 |
| Gentoo | 123 | 217.2 | 6.5 |

</div>

<div v-click="1" class="note-text mt-sm">Three means describe the column; 2 of the 344 birds were not measured.</div>

<div v-click="2" class="card card-primary pad-compact table-compact mt-sm">

| Chinstrap | share |
|--|--|
| of all birds | 68 ÷ 342 = 0.20 |
| of 200–205 mm | 12 ÷ 19 = 0.63 |

</div>

</div>

</div>

<!--
**Say:** the first picture again, with s: 14.1 mm. Read out the reasons and the hands from the board.
**Ask:** which of the three species is the rarest in the table? And does it stay the rarest among the 19 birds in the bin of the mean? Hands up before the click.
**Do:** click: the species and their means.
**Say:** the answer to the first question. 200.9 mm is the weighted mean of three species, (151 × 190.0 + 68 × 195.8 + 123 × 217.2) ÷ 342, so it falls between their peaks: the 62 are 47 Adelie and 15 Chinstrap, the 36 are all Gentoo. Report three means, each with its s and its count, and the 2 of 344 birds that were not measured.
**Say:** within a species s is 6.5 to 7.1 mm; over all, 14.1 mm. The band, mean − s to mean + s, 186.9–215.0 mm, holds 215 of 342 birds, 63%.
**Do:** click: P(Chinstrap) is 68 of 342, 0.20. P(Chinstrap | 200–205 mm): of the 19 birds in that bin 12 are Chinstrap, 6 Adelie and 1 Gentoo: 0.63.
**If asked:** how much of the spread is species? The squares from the overall mean add to 67 427 mm²; inside the species, each from its own mean, to 14 953 mm². The rest, 52 473 mm², 78%, is the distance of the species' means from 200.9 mm.
**Say:** the values have a spread, s. How sure the mean itself is, from s and the count, is the next step.
(~4 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Table | count the missing cells, here 19 in 11 rows, and check a table with rules |
| Spread | compute the mean, s² and s by hand, here 38.9 mm, 2.40 mm², 1.55 mm |
| Probability | count P(A \| B), here 0.40 for the positive test; multiply independent events |
| Groups | split a table before reading a mean or r, here −0.24, then +0.39 to +0.65 |

</div>

<!--
**Say:** go back to the board: what does the mean say about one bird? Little, while the species are mixed. Within a species, more: about 190 mm for an Adelie, 196 mm for a Chinstrap, 217 mm for a Gentoo.
(~2 min)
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

<!--
**If asked:** why one quarter: $\bar{x}$ − 43.92 is the four deviations added and divided by 4. In its square the cross terms average 0 (independent draws); four squares of 29.72 mm² on average, divided by 16, leave 7.43 mm²; times 4 that is 29.72, one of the four parts of the left side. Counted: 29.74.
-->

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

<div class="note-text mt-md">The first four measured birds have lengths 39.1, 39.5, 40.3, 36.7 mm and depths 18.7, 17.4, 18.0, 19.3 mm, with means 38.9 and 18.35 mm. These four give −0.80; all 151 Adelie give +0.39.</div>

<!--
**If asked:** the sum divided by N − 1, −3.08 ÷ 3 = −1.03 mm², is the covariance. Divided by both s, 1.549 × 0.827 = 1.281 mm², it loses its unit: −0.80.
-->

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

<!--
**If asked:** from the product rule, written both ways: P(A | B) × P(B) = P(A and B) = P(B | A) × P(A); divide by P(B).
**If asked:** P(positive) adds the two rows: 0.53 × 0.005 + 0.004 × 0.995 = 0.00265 + 0.00398 = 0.00663.
-->

---
hideInToc: true
---

# The Data: Berkeley Graduate Admissions, **1973**

<DataCard id="ucb-admissions-1973" deck="p8" />

<div class="note-text mt-sm">4526 applicants to the six largest departments, in 24 counts.</div>

<!--
**Say:** a table of counts, not of people: each row says how many; the first column is only the row number. The university was checking itself for bias in admissions.
**If asked:** the paper's figures for all 101 departments (8442 men, about 44% admitted; 4321 women, about 35%) are a different table from these six departments (44.5% and 30.4%).
-->

---
hideInToc: true
class: demo
---

# Admission Rates, Overall and by **Department**

<div class="note-text">Applicants to the six largest departments, 1973.</div>

<SimpsonSplit src="p8_tables" field="berkeley" unit="%" split-label="split by department" instruction="Split the applicants by department, then press a bar." class="fig-fill mt-sm" />

<!--
**Ask:** is this bias against women? Not in this table: women are admitted more often in A, B, D and F; more of them applied to the departments that admit fewer.
**Do:** the opening state: men 44.5%, women 30.4%.
**Do:** press "split by department": women higher in A, B, D and F.
**Do:** press "merge".
**If asked:** men 1198 of 2691, women 557 of 1835. By department, men 62.1, 63.0, 36.9, 33.1, 27.7, 5.9%; women 82.4, 68.0, 34.1, 34.9, 23.9, 7.0% (A to F); bar width = applicants.
**Say:** the width of a bar is its number of applicants.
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

<div class="note-text mt-sm">557 women and 1198 men were admitted. The confounder is the department each applicant chose.</div>

<!--
**Say:** each product, rounded to whole people, is that department's admitted count. 51% of the men and 7% of the women applied to A and B, the two departments that admit most. The plain means of the six rates: 38.1% for men, 41.7% for women.
-->

---
hideInToc: true
class: demo
---

# Severe COVID in Israel by Vaccination and by **Age**

<div class="note-text">Severe COVID patients in hospital, 15 August 2021, Israeli Ministry of Health; table by J. Morris, 17 August 2021, counts as printed.</div>

<SimpsonSplit src="p8_tables" field="israel" unit="per 100 000" split-label="split by age" instruction="Split by age, then press a bar." class="fig-fill mt-sm" />

<!--
**Do:** the opening state: 5.3 vaccinated against 16.4 not vaccinated, per 100 000.
**Do:** press "split by age": under 50, 0.3 against 3.9; 50 and over, 13.6 against 91.9.
**If asked:** 301 of 5 634 634 vaccinated and 214 of 1 302 912 not; under 50, 11 of 3 501 118 and 43 of 1 116 834; 50 and over, 290 of 2 133 516 and 171 of 186 078.
**Say:** 38% of the vaccinated are 50 or over, against 14% of the not vaccinated, and severe disease is far more common there: age is the confounder. Within each age group the vaccinated rate is the lower one.
**If asked:** Morris later wrote that his table had two copy typos, "the 91.9 was 90.9 and 2,133,516 was 2,170,563"; the counts as printed add up to the table's totals and give his rates, so the slide shows them.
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
