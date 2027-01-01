---
layout: cover
title: "Data Visualisation"
aims: [tool-agnosticism, data-and-files, reproducibility]
---

<!--
**Say:** this lecture draws mostly one column of one file, the daily maximum temperature, and checks each figure against the numbers.
**Before the lecture:** press ▶ once on slide 9, so that the browser's Python is loaded; if there is time, run the student's prompt of slide 34 on the room's own chat tool.
**If late, skip in this order:** slide 44 (Maunga Whau), 30 (label size), 61 (the line through the gap): 129 min without them.
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# The greatest value of a picture is when it forces us to notice what we never expected to **see**.

John W. Tukey, *Exploratory Data Analysis* (1977), Preface, p. vi

<!--
**Say:** Tukey drew data by hand before he computed with it. Here each choice in a figure, such as its bin width, is made from a number of the file.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Daily Maximum Temperatures of **Vilnius**

<DataCard id="ghcn-vilnius" deck="p7" />

<!--
**Say:** one row per day; today one column, `TMAX`, the highest temperature of the day. The table is too long to read row by row, so its values are counted and the counts are drawn.
**Say:** `  354` is tenths of a degree: 35.4 °C. An empty field is the file's mark for "not measured". 51 041 rows; `TMAX` on 42 719; 280 carry a letter in the flag field; 42 439 are used.
**If asked:** the letters: `I` failed a consistency check (for example a maximum below the day's minimum), `D` a duplicate check (62 days, all in 1914), `N` a check for a zero where none is plausible, `X` a bounds check.
(~2 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# 42 439 Daily Maxima in Bins of 1 **°C**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_hist_1c_mean.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_hist_1c.svg">

<div v-click="1" class="note-text mt-sm">The bin of the mean, 10–11 °C, holds 997 days, 1–2 °C 2016 and 20–21 °C 1490.</div>

<!--
**Say:** the mean: the 42 439 values added up ÷ 42 439, 10.4 °C. The axes are ready for the days, a bar per degree, as tall as its days; the numbers on the upright axis come with the bars.
**Ask:** sketch the bars on paper, half a minute. Where is the tallest, and how many of the 42 439 days lie in the degree that holds the mean? Hands up for the tallest bar near 10 °C; write two or three guesses of the number on the board and leave them there.
**Do:** click: the bars. 997 days, 1 in 43, lie at 10–11 °C, half as many as at 1–2 °C.
**Ask:** why are there so few days at the mean? Left open: the lecture asks first whether the dip is real, then which days make the peaks; the closing slide gives the reason.
**If asked:** 94% of the 2016 days at 1–2 °C are from November to March, 92% of the 1490 at 20–21 °C from May to September.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Every Daily Maximum at Its **Date**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_series.svg">

<div class="note-text mt-sm">The lowest is −27.0 °C on 31 January 1956, the highest 35.4 °C on 13 July 1959.</div>

<!--
**Say:** up and down, more than a hundred times; the empty stripe from August 1915 to the end of 1917, with no values; from 2010 to 2024 the line is broken often: 191 to 304 measured days a year.
**Ask:** what does this figure show that the histogram does not, and the other way round? The dates and the gaps; the histogram shows how many days lie at each value.
**Say:** the dip at the mean could still come from the bins, or from chance. The bin width is changed first, then 1500 days are drawn again and again.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# A **Histogram**

How values are counted in bins, and how wide a bin should be.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# A Histogram Counts Values in **Bins**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_bin.svg">

<div class="note-text mt-sm">A bin is an interval of values, here 1 °C wide.</div>

<!--
**Say:** each value goes into one bin, 21.8 into the bin "21 to 22"; the bar is as tall as the number of its values. The first three measured maxima of July 2025: 21.8, 27.3 and 22.9 °C.
**Say:** a value on an edge goes to the bin on its right.
**If asked:** 22.0 goes to 22–23.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The 26 Maxima of July 2025, Sorted into **Bins**

<div class="note-text">July 2025 has 26 values; five days are empty fields.</div>

<TallyByKey mode="bins" src="p07_july2025" :width="1" unit="°C" :start="1" class="fig-fill mt-sm" />

<!--
**Say:** the empty fields are 3, 9, 10, 14 and 30 July.
**Say:** each press reads one row, finds its bin and puts one more block on that bin's stack.
**Do:** "next row": 27.3 °C goes to the bin 27–28.
**Do:** "next row": 3 July has no value and goes into no bin.
**Do:** "all rows": the fullest bin, 25–26 °C, holds 6 days. The stacks are the histogram.
**If asked:** all counts: 17–18: 1, 20–21: 1, 21–22: 2, 22–23: 2, 23–24: 2, 24–25: 4, 25–26: 6, 26–27: 3, 27–28: 3, 28–29: 2.
**Ask:** which bins between 17 and 29 °C stay empty? 18–19 and 19–20.
(~3 min)
-->

---
hideInToc: true
---

# The Same Tally in Python: a dict of **Counts**

```py {monaco-run} {autorun:false}
maxima = [21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3, 23.3,
          26.4, 25.8, 24.9, 25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5, 23.0, 17.0]
counts = {}
for t in maxima:
    left = int(t // 1)                 # 21.8 -> 21, the bin 21 to 22
    counts[left] = counts.get(left, 0) + 1
print(sorted(counts.items()))
# [(17, 1), (20, 1), (21, 2), (22, 2), (23, 2), (24, 4), (25, 6), (26, 3), (27, 3), (28, 2)]
```

<div class="note-text mt-sm">A <strong>dict</strong> holds pairs <code>key: value</code>, here a bin's left edge and its count.</div>

<!--
**Prepared:** ▶ pressed once before the lecture, so that Python is loaded.
**Do:** press ▶: the ten pairs of the comment, 25: 6 the largest.
**Do:** change `int(t // 1)` to `int(t // 2) * 2` and press ▶: bins of 2 °C, 24: 10 the largest.
**If asked:** all of them: 16: 1, 20: 3, 22: 4, 24: 10, 26: 6, 28: 2.
**Say:** the same loop as the tally by hand. `{}` is an empty dict; `counts.get(left, 0)` reads the count under that key, 0 for a new bin; the line writes it back one higher.
**Say:** in the last line `counts.items()` gives the pairs (key, count); `sorted` puts them in the order of the key.
**Say:** `//` divides and rounds down.
**If asked:** −0.3 // 1 is −1, so −0.3 goes to the bin −1 to 0.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Reading One Bar: 2016 Days at 1 to 2 **°C**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_one_bar.svg">

<div class="note-text mt-sm">63 bins run from −27 to 36 °C, and one of them is empty.</div>

<!--
**Say:** the same loop over 42 439 values; a bar's height is the count of its bin. The y label names the bin width, because the count depends on it.
**If asked:** the empty bin is −26 to −25 °C.
(~2 min)
-->

---
hideInToc: true
---

# Days from 20 to 22 **°C**

<QuickCheck>
<template #task>

Bins 20–21 and 21–22 °C hold 1490 and 1462 days. How many from 20 to 22 °C?

</template>
<template #answer>

1490 + 1462 = 2952.

</template>
</QuickCheck>

<!--
**Say:** bins add; that is what a wider bin does.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# The Bin Width from 10 °C Down to 0.05 **°C**

<BinWidthExplorer :bin="10" src="p07_hist" class="fig-fill mt-sm" />

<!--
**Do:** it opens at 10 °C: one hump, 13 574 days at 0–10.
**Ask:** at which width do two peaks first show? At 5 °C.
**Do:** "5": two peaks, 8329 days at 0–5 and 6789 at 15–20.
**Do:** "1": 2016 and 1490 days.
**Do:** "0.05": the bars merge into one shape, though 683 of 1249 bins are empty.
**Do:** "0 to 2 °C": the comb, 20 of 41 bins empty.
**If asked:** at 5 °C the two bins between the peaks hold 5245 and 5138; at 1 °C there are 63 bins, one empty.
**Say:** too wide hides the shape; too narrow shows the file's step.
(~4 min)
-->

---
hideInToc: true
class: fill
---

# Why Every Other Bin Is Empty at 0.05 **°C**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_comb.svg">

<div class="note-text mt-sm">The file writes tenths: 21 values fill 21 of the 41 bins, 20 stay empty.</div>

<!--
**Say:** a bin narrower than the step of the file shows how the values were written down, not the temperatures. A bin width: wider than the file's step, narrow enough for the shape; 1 °C is ten steps.
**If asked:** at 0.1 °C the bars alternate, tall and short: 58% of the values end in an even tenth, and from 1905 to 1910 all do (For the Curious).
(~2 min)
-->

---
hideInToc: true
---

# The Width of Ten Bins from −27.0 to 35.4 **°C**

<QuickCheck>
<template #task>

Ten equal bins from −27.0 to 35.4 °C: how wide is one?

</template>
<template #answer>

(35.4 − (−27.0)) ÷ 10 = 6.24 °C.

</template>
</QuickCheck>

<!--
**Say:** from the lowest value to the highest. Ten bins is the default of a plotting library, a program that draws figures; 6.24 °C is more than 62 steps of the file.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Same Days in Bins of 1 °C and of 2 **°C**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_bin2.svg">

<div v-click class="note-text mt-sm">The bin 0–2 °C holds 1857 + 2016 = 3873 days, two bars of the left panel.</div>

<!--
**Ask:** before the click: the cold peak of the right panel is almost twice as tall as that of the left. Did the record gain cold days? No: each bar now holds two old bars, 1857 + 2016.
**Say:** the heights of two histograms with different bins cannot be compared.
(~1.5 min)
-->

---
hideInToc: true
---

# Density: the Share of Days per **°C**

<FormulaSteps steps="
  2016 \div 42\,439 = 0.0475 = 4.75\%
  0.0475 \div 1\ °C = 0.0475 \; \text{per}\ °C
  3873 \div 42\,439 = 0.0913 ; \quad 0.0913 \div 2\ °C = 0.0456 \; \text{per}\ °C
  \text{share} = \frac{\text{days in the bin}}{\text{all days}}
  \text{density} = \frac{\text{share}}{\text{bin width}}
" />

<!--
**Say:** first the share of the days, then per degree, so that a wider bin is not taller for being wider. Step 4: the share, days in the bin over all days, as in steps 1 and 3; step 5: that share over the bin width.
**Ask:** before step 3: what will the bin of 2 °C give? About the same.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# As Densities the Two Histograms **Agree**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_density.svg">

<div class="note-text mt-sm">Width times height, added over all bars, gives 1 for both.</div>

<!--
**Say:** density is what lets two histograms with different bins, or of different files, be laid over each other.
**Do:** optional, first to go when behind: back to the bin-width demo, press "density": the outline keeps its height while the width changes.
**If asked:** a smooth density curve replaces each value by a small bump and adds the bumps (For the Curious).
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# The Parts of a **Figure**

A predicted count, error bars, then the labels and axes.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# 1500 Days Drawn at Random from the **Record**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_sample.svg">

<div class="note-text mt-sm">The draw holds 69 days at 1–2 °C, 67 at 20–21 °C and 35 at 10–11 °C.</div>

<!--
**Say:** the next question is how far a count can be trusted.
**Say:** 1500 of the 42 439 days. A measurement is usually a sample; here the whole record is known, so the sample can be compared with it. The two peaks are still there, with a ragged edge.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# The Expected Count in 1500 **Days**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_expected_open.svg">
<img v-if="1 <= $clicks" class="fig fig-fill mt-sm" src="/figures/viz_p07_expected.svg">

<FormulaSteps mode="morph" class="mt-sm" steps="
  2016 \div 42\,439 = 0.0475
  0.0475 \times 1500 = 71.3 \; \text{days}
  \text{expected count} = \frac{\text{days of the bin in the record}}{\text{all days}} \times 1500
" />

<!--
**Say:** step 1: the share of the record in the bin 1–2 °C; step 2: that share of 1500 days. The step line gives this number for every bin. A prediction can also come from a formula; it is then drawn as a smooth curve.
**Ask:** 69 counted, 71.3 expected. Will every draw of 1500 days hold 69? No: the next slide draws again.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Count of One Bin in 200 **Draws**

<div class="note-text">Each draw takes 1500 days. The bin 1–2 °C expects 71.3 of them.</div>

<CountAgain src="p07_draws" :bins="[1, 20, 10, 31]" :bin="1" :first="1" :bars="false" class="fig-fill mt-sm" />

<!--
**Do:** "draw again": 69. Again: 74. Again: 69.
**Ask:** before "200 draws": how far from 71.3 will most counts land? Within about 8 days: the middle 136 lie from 62 to 79.
**Do:** "200 draws": the counts run from 51 to 92.
**Say:** the count is a measurement, and it varies around the expected count from one draw to the next.
**If asked:** the first draws: 69, 69, 74, 69, 90, 77, …; the mean of the 200 is 70.6.
**If asked:** the other three bins are 20–21, 10–11 and 31–32 °C.
(~4 min)
-->

---
hideInToc: true
class: fill
---

# The Scatter of 200 Counts in Four **Bins**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_spread_open.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_spread_counts.svg">
<img v-if="2 <= $clicks" class="fig fig-fill mt-sm" src="/figures/viz_p07_spread.svg">

<FormulaSteps mode="morph" class="mt-sm" steps="
  \text{expected count}: \; 71.3 \div 4.0 \approx 18 \; \text{times}
  \text{scatter}: \; 8.5 \div 2.0 = 4.25 \; \text{times}
  4.25 \times 4.25 \approx 18 : \; \text{4.25 is the square root of 18}
  \text{scatter} \approx \text{the square root of the expected count}
" />

<div class="note-text mt-sm">The scatter is half the width of the middle 136 of the 200 counts.</div>

<!--
**Say:** the 200 counts of each of the four bins, as in the demo. The scatter leaves out the 32 lowest and the 32 highest counts.
**If asked:** why 136? 136 of 200 is 68%, about two in three: the share an error bar is meant to cover.
**Ask:** before the second step: the bin 1–2 °C expects 18 times the days of 31–32 °C. Is its scatter 18 times as wide? The second step adds the column: 2.0 and 8.5.
**Say:** the bin with 18 times as many days has a scatter only 4.25 times as wide. 4.25 is √18. From the third step the last column appears: the root of each expected count, 2.0, 5.9, 7.3, 8.4, beside the half-widths 2.0, 5.5, 6.5, 8.5.
**Ask:** would "10% of the count" do as well as the root? No: it should hold about 136 of the 200 draws in every bin. The root holds 136 to 142; 10% holds 39 at 31–32 °C and 115 at 1–2 °C.
**If asked:** a fixed bar of 8.4 days holds 200, 170, 157 and 136 draws, from 31–32 to 1–2 °C.
**Say:** why the root: each drawn day adds 1 to the bin or nothing. The misses of separate days partly cancel, and what adds up over the days is their square. So with 18 times the days the squared scatter is 18 times as large, and the scatter itself √18.
**If asked:** the same with numbers. One drawn day falls in the bin (1) with share p = 0.0475, or not (0). Its squared distance from p is on average p(1 − p)² + (1 − p)p² = p(1 − p) = 0.0452. Over 1500 separate days the squares add, because the products of two different days average to zero: 1500 × 0.0452 = 67.9, and √67.9 = 8.2. For a small share 1 − p is near 1, and the root of the expected count, 8.4, is left. No day is drawn twice, which takes it to 8.1.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# An Error Bar on a **Count**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_repeats.svg">

<FormulaSteps mode="morph" class="mt-sm" steps="
  8.3 \times 8.3 \approx 69
  69 − 8.3 = 60.7 \quad \text{to} \quad 69 + 8.3 = 77.3 \; \text{days}
  \text{bar} = \text{the square root of the count}
" />

<div v-click="3" class="note-text mt-sm">133 of the 200 bars reach 71.3, about two in three.</div>

<!--
**Say:** a measurement has one draw and no expected count to take the root of. The root of the count itself stands in for it: 8.3 for 8.4. The bar runs from count − bar to count + bar. 
**Ask:** before the last click: 6 of these 10 bars reach the expected count, 71.3; how many of all 200? 133: about two bars in three reach it, one in three does not.
**Do:** optional: back to the demo, "bars" on: draws 1 to 6, 5 of 6 bars reach 71.3; "200 draws": 133 of 200.
**If asked:** in the four bins: 132 to 149 of 200. Draw 7 just misses: 63 + 7.9 = 70.9, under 71.3. Over the 39 bins with an expected count of 10 or more, 60% to 79% of the bars reach it, 70% on average.
**If asked:** the root needs separate draws. Days in a row are alike: over the 86 complete years, the days of 20 °C or more are 84 on average and scatter by 16, where the root gives 9.
(~2.5 min)
-->

---
hideInToc: true
---

# The Bar of a Bin with 36 **Days**

<QuickCheck>
<template #task>

A bin holds 36 days. Where does its error bar run?

</template>
<template #answer>

36 ± 6, from 30 to 42.

</template>
</QuickCheck>

<!--
**Say:** 6 × 6 = 36. Four times the days, twice the bar: 144 ± 12.
**If asked:** for small counts the root fails. At 31–32 °C 4.0 days are expected, and 3 of the 200 draws hold none: the root of 0 is no bar at all. So the root is used for bins of 10 days or more.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# Three Bin Widths on the Same 1500 **Days**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_widths.svg">

<div v-click class="note-text mt-sm">Peak − dip at 1 °C: 69 − 29 = 40, its bar √(69 + 29) = 9.9. At 0.2 °C: 16 ± 5.7. At 10 °C: no dip.</div>

<!--
**Ask:** the mean lies in a dip. From 1500 days alone, could the dip be chance?
**Say:** the bin width again, now with bars: 24 ± 4.9 at 0.2 °C, a fifth of the count, and neighbouring bins jump by about a bar; 480 ± 21.9 at 10 °C, a twentieth, and the dip is gone.
**Do:** click. The two counts scatter separately, so their bars add in squares: 8.3² + 5.4² = 69 + 29 = 98, and √98 = 9.9. The dip at 1 °C is 40 ÷ 9.9 = 4.0 bars deep, at 0.2 °C 16 ÷ 5.7 = 2.8.
**Say:** the dip is read at 11–12 °C, its lowest bin in this draw near the mean. In the bin of the mean itself, 10–11 °C with 35 days, it is 34 ± 10.2, 3.3 bars.
**Say:** the 200 draws agree: the count at 1–2 °C minus the count at 11–12 °C runs from 13 to 64, above zero in every draw, and the middle 136 differences span ± 10.5. The dip is in the record, not in the draw.
**If asked:** the fullest bin was picked after looking, which makes the peak a little too high: over the 200 draws the difference is 37 on average, not 40. In bins of 2 °C it is 68 ± 14.0, 4.9 bars; in bins of 5 °C 110 ± 21.6, 5.1.
**Do:** optional: back to the bin-width demo, "a sample of 1500": the bars appear; at 0.5 °C the peak is 38 ± 6.2, at 10 °C 480, 441, 334.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# A Pull: Distance from the Expected Count, in **Bars**

<div class="note-text">A pull is (count − expected count) ÷ bar, for bins of 10 days or more.</div>

<PullPanel src="p07_draws" class="fig-fill mt-sm" />

<!--
**Do:** it opens on draw 1 against the whole record: 37 bins of 10 days or more, all within two bars; the farthest is 20–21 °C, (67 − 52.66) ÷ 8.19 = +1.75 bars. The bar is the count's own, the root of 67.
**Ask:** will every bin of the next draw stay within two bars?
**Do:** "draw again": draw 2, 36 of its 38 bins do; tap 7–8 °C: (24 − 37.04) ÷ 4.90 = −2.66 bars, by chance alone.
**Ask:** in how many of the 200 draws is some bin beyond two bars?
**Do:** "200 draws": in 157. Of the 7701 bins 309 lie beyond two bars, 1 in 25.
**Say:** 7392 of the 7701 bins stay within two bars, a chance of 0.96 for one bin. A draw has 38.5 such bins on average, and 0.96 to the power 38.5 is 0.21: about 158 of 200 draws have one beyond.
**Do:** "1900–1915 only": the expected counts from those 16 years (mean 9.0 °C against 10.4 °C). Now 1454 bins lie beyond two bars, in every one of the 200 draws.
**Say:** with a wrong prediction neighbouring bins miss to the same side: draw 1 is low in every bin from −1 to 3 °C and high around 20 °C.
**If asked:** "1 °C warmer", the record moved up by 1 °C: 966 bins, in 197 draws.
**If asked:** why bars and not days? 14 days is much for a bin of 36 and little for a bin of 2016; counted in bars the bins can be compared.
**If asked:** ten bars away: the prediction, the bar or the value is wrong. In draw 1, 26 of the 37 bins lie within one bar, 70%, as for the bars that reach the expected count. A triangle at the edge of the lower panel: a pull beyond five bars.
**If asked:** the count's own root tilts the pulls: a low count gets a short bar. Of the 309 bins, 234 are low and 75 high. With the root of the expected count, 7–8 °C in draw 2 is −2.1, not −2.7.
(~4 min)
-->

---
hideInToc: true
class: fill
clicks: 6
title: The Parts of a Figure
---

<img v-if="$clicks === 0" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage1.svg">
<img v-if="$clicks === 1" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage2.svg">
<img v-if="$clicks === 2" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage3.svg">
<img v-if="$clicks === 3" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage4.svg">
<img v-if="$clicks === 4" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage5.svg">
<img v-if="$clicks === 5" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage6.svg">
<img v-if="$clicks === 6" class="fig fig-fill" src="/figures/viz_p07_anatomy_stage7.svg">

<!--
**Do:** six clicks, naming what each adds: the error bars; the expected count as a step line; axis labels with units and ticks; the legend; the lower panel of pulls; the names of the parts.
**Say:** each part answers a reader's question: what was measured, in which unit, how sure, compared with what, and does it agree. An axis gives each value a position; a tick is a mark on it with its value; a legend lists each colour or shape with a sample.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Axis Labels: Quantity and **Unit**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Before: the names in the file

<img class="fig fig-fill" src="/figures/viz_p07_labels_before.svg">

</div>

<div v-click>

## After: quantity (unit)

<img class="fig fig-fill" src="/figures/viz_p07_labels_after.svg">

</div>

</div>

<!--
**Ask:** before the click: in which unit is the left axis? Tenths of a degree; nothing on the plot says so.
**Say:** a label names the quantity and, in brackets, its unit.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# A Name at Each Line in Place of a **Legend**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_legend_before.svg">

<img class="fig fig-fill" src="/figures/viz_p07_legend_after.svg">

</div>

<div class="note-text mt-sm">The lines are monthly means of the daily maximum. February 1956 had −9.1 °C, February 2008 3.2 °C.</div>

<!--
**Say:** a legend lists each colour or shape with a sample; with two lines a name at the line needs no legend. One set of bars needs none either: the axis labels say it.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# Labels Sized for the **Room**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_size_small.svg">

<img class="fig fig-fill" src="/figures/viz_p07_size_room.svg">

</div>

<!--
**Skip if late.**
**Do:** ask the back row to read the left labels.
**Say:** the same plot; type sized for a printed page cannot be read from five metres.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Counts from 1 to 2016 on a Logarithmic **Axis**

<div class="note-text">On the logarithmic axis each mark is ten times the one below: 1, 10, 100, 1000 days.</div>

<LogAxes src="p07_log" x="middle" y="days" labels="names" x-label="daily maximum (°C)" y-label="days" log-axes="y" mode="line" ruler bins="25–26 °C,28–29 °C,31–32 °C,34–35 °C" class="fig-fill mt-sm" />

<!--
**Do:** it opens on the linear axis, 0 to 2500 days; the readout gives 924, 418, 112 and 14 days, bins 3 °C apart.
**Ask:** one day of the record reached 35.4 °C, alone in its bin: can it be seen on this axis? No; the 14 days of 34–35 °C barely.
**Do:** "log": the points of the warm end move up, clear of the axis.
**Say:** on the linear axis every bin beyond 32 °C lies close to zero; on the logarithmic axis the single day can be read. Equal distances are equal factors.
**Ask:** from 25 to 28 °C the days fall from 924 to 418, 2.2 times fewer. If every 3 °C more cost the same factor, what would the points follow on this axis? A straight line, with 86 days left at 34–35 °C.
**Do:** press the dots of 25–26 and 28–29 °C: × 2.2. Then 28–29 and 31–32 °C: × 3.7. Then 31–32 and 34–35 °C: × 8.0. The brackets grow, the last one stays in grey for comparison.
**Say:** the points bend down. The factor is not constant: 14 days ± 3.7, not 86. The logarithmic axis tells the two laws apart at a glance; on the linear axis both look like a curve that falls to zero.
**If asked:** a bell curve (a Gaussian) bends down on this axis as a parabola: its factor grows with each step, as here.
**If asked:** the 42 439 daily maxima in 63 bins of 1 °C, one empty. Points, not bars: a logarithmic axis has no zero for a bar to stand on. The line breaks at −26 to −25 °C: no day fell in that bin.
(~4 min)
-->

---
hideInToc: true
---

# Two Marks Apart on a Logarithmic **Axis**

<QuickCheck>
<template #task>

Points at the marks 10 and 1000 of a logarithmic axis: how many times larger is the second value?

</template>
<template #answer>

10 × 10 = 100.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill cern
---

# The Same Parts on a Figure of **LHCb**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_lhcb.svg">

<div class="note-text mt-sm">Charged particles from proton–proton collisions at 13 TeV. LHCb at CERN, JHEP 01 (2022) 166, CC BY 4.0</div>

<!--
**Say:** LHCb is an experiment at CERN's Large Hadron Collider. Across: the momentum of each charged particle across the beam; up: how often a collision of two protons makes such a particle. Points with error bars are the measurement; each line is the prediction of one simulation program; the lower panel divides each prediction by the measurement, so 1 means agreement. Both axes are logarithmic. A plot leaves the collaboration only after its review.
**Ask:** point at the error bar, a prediction, the lower panel. The labels on the figure name each one.
**If asked:** the paper: lhcbproject.web.cern.ch/Publications/LHCbProjectPublic/LHCb-PAPER-2021-010.html. The grey band on the left is where the detector cannot measure; above 1 GeV/c the predictions lie from about 5% (Pythia 8.1 LHCb) to 50% (QGSJetII-04) above the measurement, and Sibyll 2.3d far above it at the highest momenta.
(~2 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

<div v-if="$clicks === 0">

# A Machine's Histogram of the Daily **Maxima**

<MachineCheck
  asked="Plot the distribution of the daily maximum temperature."
  tool="Claude, told to answer as a chat assistant that runs Python (not the chat app); file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="42 439 values, the 280 flagged left out; bins of 1 °C"
  machine="42 717, 42 439 and 42 661 values; bins of 2, 1 and 1 °C"
/>

</div>

<img v-if="$clicks === 1" class="fig fig-fill" src="/figures/viz_p07_machine.svg">

<!--
**Say:** back to the Vilnius file: the histogram of its daily maxima, now asked of a machine.
**Prepared:** the three runs of 21 December 2026 are on the slide; a fresh run on the room's tool, if made before the lecture, replaces the machine row.
**Say:** the sentence as a student types it, the file given, three new sessions. All three divided by 10, found two peaks and drew the mean or the median, the middle of the sorted values, in the dip. A distribution is how many values lie where.
**Ask:** before the click: the machine gives three counts of days from one file. What in the file decides which is right? The flags: run 2 left out the 280 flagged values and agrees with the hand count.
**Do:** click: the first run's figure, as its code drew it: bins of 2 °C, 42 717 values.
(~4 min)
-->

---
hideInToc: true
---

# The Checks on the Machine's **Histograms**

<MachineCheck part="check"
  verify="the range of the values kept, and how many there are"
  validate="whether the 280 flagged rows are left out, and whether the bin suits steps of 0.1 °C">

| | Values kept | Flagged left out | Bin |
|--|--|--|--|
| By hand | 42 439 | 280 | 1 °C |
| Run 1 | 42 717 | 2 | 2 °C |
| Run 2 | 42 439 | 280 | 1 °C |
| Run 3 | 42 661 | 47, and 11 unflagged | 1 °C |

</MachineCheck>

<!--
**Say:** the checks do not need the machine's code. They need the range of the values kept, the flag column, and the bin width compared with 0.1 °C. All four kept −27.0 to 35.4 °C, so the range alone does not tell them apart.
**Say:** run 1 dropped only the two values flagged `X`, 168.0 and 198.0 °C. Run 2 used the file's own flags. Run 3 did not read them: its own rules (a maximum below the day's minimum, a range of −40 to 40 °C) left out 47 flagged values and 11 unflagged ones, and kept 233 flagged values.
**Say:** runs 1 and 2 are one model, so the choice differs without a change of model; run 3 is a smaller one.
**If asked:** run 3 also found 40 days of 1999 with a maximum of exactly 0 °C; 23 of them carry a flag.
(~4 min)
-->

---
layout: section
hideInToc: true
---

# Channels and **Charts**

How a mark shows a number, and which chart suits a comparison.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# The Visual **Channels**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_channels.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_hist_seasons.svg">

<div v-if="$clicks === 0" class="note-text mt-sm">In the histogram, temperature is a position on x and days are the length of a bar.</div>
<div v-if="$clicks === 1" class="note-text mt-sm">Colour adds the season.</div>

<!--
**Say:** a visual channel is a property of a mark that shows a value: position, length, angle, area, colour, shape, line width.
**Ask:** which channel could add the month to the histogram, and where would April lie? Colour; take a guess for April.
**Do:** click: the same days, coloured by month. November to March make the cold peak, May to September the warm one. April and October lie under the dip, where they give 576 of the 997 days at 10–11 °C. The thin outline is all days.
**Say:** the year has a cold half and a warm half, and the mean lies between them. Why the days thin out there is still open.
(~2.5 min)
-->

---
hideInToc: true
---

# How Exactly Each Channel Is **Read**

<div class="card card-primary pad-compact table-compact mt-md">

| Read most exactly first | On a figure |
|--|--|
| 1 · position on a common scale | bar chart, histogram, scatter plot |
| 2 · position on equal scales that are not aligned | panels side by side |
| 3 · length, direction, angle | stacked bars, a slope, a pie |
| 4–6 · area, volume, shading | bubbles, 3D bars, heatmap |

</div>

<div class="note-text mt-sm">W. S. Cleveland, R. McGill, J. Am. Stat. Assoc. 79 (1984) 531</div>

<!--
**Say:** Cleveland and McGill had people judge values from position, length and angle. The rest of the order is their hypothesis; shading comes last in it.
**Say:** the most important column goes on the best channel still free.
**Say:** a bar is read in two ways: its end as a position against the axis, and its length against the other bars. On an axis that starts above zero the position stays right and the length is wrong.
**If asked:** a scatter plot draws each row as a dot at its two values; a heatmap shows a value as the colour of a grid cell.
**If asked:** their full order after angle: 4 area, 5 volume and curvature, 6 shading and colour saturation. Colour as hue (red, green, blue) is not in their list: it names groups and has no order. In their experiments position was judged 1.4 to 2.5 times as accurately as length, and 1.96 times as accurately as angle.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Circle Areas for Radius 1, 1.41 and **2**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_area.svg">

<FormulaSteps mode="morph" class="mt-sm" steps="
  \text{radius 1}: \; 3.14 \times 1 \times 1 = 3.14
  \text{radius 2}: \; 3.14 \times 2 \times 2 = 12.56 = 4 \times 3.14
  \text{radius 1.41}: \; 3.14 \times 1.41 \times 1.41 = 6.24 \approx 2 \times 3.14
  \text{area} = 3.14 \times \text{radius} \times \text{radius}
" />

<!--
**Say:** the eye reads a circle by its area. 1.41 is √2. A value twice as large gets a circle 1.41 times as wide, not twice.
**If asked:** 1.41 × 1.41 = 1.99.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Five Columns of 142 Countries as a Bubble **Chart**

<div class="note-text">The five columns are income, life expectancy, population, continent and year. Gapminder Foundation, 1952–2007, CC BY 4.0</div>

<BubbleChart scale="log" src="p07_gapminder" class="fig-fill mt-sm" />

<!--
**Do:** "play": 1952 to 2007 in about 20 s.
**Ask:** before "linear": where on an axis from 0 to 50 000 US$ will most countries lie?
**Do:** "linear": they pile up at the left edge.
**Do:** "log": they spread; each mark ten times the one before.
**Say:** income on x, life expectancy on y, population as the area, continent as the colour, year as the motion: two positions, an area, a colour and motion; the logarithmic axis again, now across.
**If asked:** slide to 1992 and tap Rwanda: 23.6 years, 737 US$, 7.3 million people.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Palette Follows the Kind of **Variable**

<div class="grid-3 gap-md mt-sm fig-fill">

<div>

## Qualitative: names

<img class="fig fig-fill" src="/figures/viz_p07_palette_qualitative.svg">

</div>

<div>

## Sequential: low to high

<img class="fig fig-fill" src="/figures/viz_p07_palette_sequential.svg">

</div>

<div>

## Diverging: around a midpoint

<img class="fig fig-fill" src="/figures/viz_p07_palette_diverging.svg">

</div>

</div>

<!--
**Say:** a palette is the scale of the colour channel: names, an amount, or a distance from a midpoint such as 0 °C.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Weekly Mean Maxima 1921–2009 in Four **Palettes**

<div class="note-text">89 years of 52 weeks. A week with fewer than 4 measured days stays empty.</div>

<PaletteHeatmap palette="jet" src="p07_weekgrid" question pair class="fig-fill mt-sm" />

<!--
**Do:** it opens on the rainbow with two weeks as patches, A (yellow-green) and B (turquoise), and no colour bar.
**Ask:** which week is the warmer? Hands for A, for B, for "cannot say". Write the three numbers on the board.
**Do:** "viridis": the same two weeks. **Ask:** again, lighter is warmer: A or B? Write the numbers beside the first.
**Do:** "show the value": the weeks of all years and the colour bar appear. A 10.7 °C (the week of 2 April 1966), B 0.8 °C (29 October 1966). "greys": A is the lighter here too.
**Say:** ten degrees apart, and in the rainbow the two patches are equally light, 92 and 90 on a scale from black 0 to white 100; who was right knew the order of the rainbow by heart. In viridis they are 59 and 45. From about 1 to 16 °C the rainbow changes only its hue, and its sharp edges are in the palette, not in the weeks.
**Say:** with the colour bar beside it a value can be read from either palette. The rainbow lacks an order that is seen without the bar. The diverging palette marks 0 °C.
**If asked:** "coldest": the week of 8 January 1987, −16.8 °C; "warmest": the week of 30 July 1963, 32.0 °C. A tap picks any week; "show the value" reads it. The hatched weeks are empty: 12 in 1941, 30 in 1944, the last 4 of 2002.
(~4 min)
-->

---
hideInToc: true
class: fill
---

# Red and Green as Seen with **Deuteranopia**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_cvd.svg">

<div class="note-text mt-sm">Deuteranopia is one red–green deficiency. About 8% of men of European descent have one (Birch 2012).</div>

<!--
**Say:** the two groups on the left differ by red and green alone; on the right they look the same. Among women of European descent the share is 0.4%. The figure simulates a strong form; most of the 8% tell some reds and greens apart poorly, not never. In a room of 40, half of them men, one or two people. A second channel, a marker shape or a name at the line, still tells the groups apart.
**If asked:** J. Birch, J. Opt. Soc. Am. A 29 (2012) 313.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Maunga Whau as a Surface and as a Contour **Map**

<div class="note-text">87 × 61 heights from 94 to 195 m, R's <code>volcano</code>. A contour joins points of one height.</div>

<TurningSurface src="p07_volcano" question class="fig-fill mt-sm" />

<!--
**Skip if late.**
**Say:** Maunga Whau is a hill with a crater in Auckland; its heights come with R, a program for statistics.
**Do:** it turns by itself; a drag turns it by hand.
**Ask:** the highest ground lies above 190 m: where on the rim is it? On one side of the crater, a strip 45 m by 130 m.
**Do:** press the hill where the room points: a mark stays there.
**Do:** "map": a contour every 10 m from 100 to 190 m, the 190 m one heavier; the readout says how far the mark is from the highest cell, 195 m.
**Say:** height as a position in space shows the shape; height as colour and contours lets a value be read. The heights lie 10 m apart.
**If asked:** the heights were digitised by Ross Ihaka; R ships them as `volcano`. The rim across the crater reaches about 180 m; a mark there lies about 170 m from the highest cell.
(~3 min)
-->

---
hideInToc: true
---

# A Chart for Each Kind of **Comparison**

<div class="card card-primary pad-compact table-compact mt-md">

| What is compared | Chart | In the Vilnius record |
|--|--|--|
| Amounts across categories | bars from zero, dots | the means of five Julys |
| The distribution of one column | histogram, box plot | 42 439 maxima |
| Two columns, their association | scatter plot | a day and the day before |
| A change over time | line on a time axis | 86 yearly means |

</div>

<!--
**Say:** what is compared decides the chart. The two peaks were seen in a histogram, in the second row; whether a box plot of the same days shows them comes a little later. The last column is the record's own case of each. A box plot draws the median and the middle half of the values. A heatmap, not in the table, shows a value on a grid of two columns.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# July Means 2005–2009 as Bars from 0 °C and as **Dots**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Before: bars from 0 °C

<img class="fig fig-fill" src="/figures/viz_p07_july_bars.svg">

</div>

<div v-click>

## After: dots

<img class="fig fig-fill" src="/figures/viz_p07_july_dots.svg">

</div>

</div>

<div v-click="1" class="note-text mt-sm">As a ratio 27.1 ÷ 21.6 = 1.25, but in kelvin (°C + 273.15) it is 300.2 ÷ 294.8 = 1.02.</div>

<!--
**Ask:** before the click: was July 2006 1.25 times as warm as July 2007? The bars say so, 27.1 against 21.6.
**Say:** the first row of the table: an amount as bars from zero, or as dots. 0 °C is where water freezes, not "no temperature", so a bar from 0 °C has a length without a meaning, and "1.25 times warmer" says nothing about the air; on the kelvin scale the ratio is 1.02. A dot shows the value by its position only.
**Ask:** the bars of the histogram stand on zero. Why is that right there? A count has a zero that means none.
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# Life Expectancy in the Americas as Sorted **Dots**

<h2 v-if="$clicks === 0">Before: bars, alphabetical</h2>
<h2 v-if="$clicks === 1">After: sorted dots</h2>

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_lifeexp_alpha.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_lifeexp_dots.svg">

<div class="note-text mt-sm">25 countries of the Americas in 2007. Gapminder, CC BY 4.0</div>

<!--
**Ask:** before the click: which countries live longest? Canada, 80.7, then Costa Rica and Puerto Rico; finding them takes reading every row.
**Say:** from 60.9 years (Haiti) to 80.7 (Canada). Sorted, the ranking is read at once (6 countries at 78 or more), down the left column, then the right; dots, because a bar would have to start at zero, and most of its length would be the 60 years every country shares. Groups with an order of their own, ages or months, keep that order (For the Curious).
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 3
---

# Median and Quartiles of the July 2025 **Maxima**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_july_box_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_july_box_2.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p07_july_box_3.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p07_july_box_4.svg">

<FormulaSteps mode="morph" class="mt-sm" steps="
  0.5 \times 26 = 13 : \; (25.3 + 25.4) \div 2 = 25.35\ °C
  0.25 \times 26 = 6.5 \to \text{the 7th value}: \; 23.0\ °C
  0.75 \times 26 = 19.5 \to \text{the 20th value}: \; 26.4\ °C
  1.5 \times (26.4 − 23.0) = 5.1\ °C \; \text{beyond the box}: \; \text{17.9 and 31.5}\ °C
" />

<div class="note-text mt-sm">The quartiles are the values a quarter and three quarters of the way along the sorted list.</div>

<!--
**Say:** a percentile is the value a given share of the way along the sorted list; the quartiles are the 25th and 75th. Half of 26 is 13 places, a whole number: halfway between the 13th and the 14th value, the median, 25.35 °C. A quarter is 6.5 places, not a whole number: the next value up, the 7th. Three quarters: the 20th. The box runs from quartile to quartile and is 3.4 °C long. 1.5 box lengths, 5.1 °C, below and above it lie the limits; a whisker goes to the last value inside them, 20.2 and 28.2 °C; 31 July, 17.0 °C, is outside and stays a dot.
**Say:** the mean is 642.8 ÷ 26 = 24.7 °C, below the median: without the one cold day, 17.0 °C, it would be 25.0.
**If asked:** 1.5 box lengths is a convention. Libraries may interpolate between neighbours and give slightly different quartiles.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# A Box Plot: Median, Quartiles, **Whiskers**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_box.svg">

<div class="note-text mt-sm">Half of the 42 439 days lie in the box, from 1.7 to 19.4 °C. The whiskers reach up to 1.5 box lengths.</div>

<!--
**Say:** the same four steps on 42 439 values. Half of 42 439 is 21 219.5 places: the 21 220th value, 10.5 °C. A quarter: the 10 610th, 1.7 °C; three quarters: the 31 830th, 19.4 °C. The box holds the middle half of the days and is 17.7 °C long. The whiskers end at −24.8 and 35.4 °C; three colder days are dots: −24.9, −25.0, −27.0 °C.
**If asked:** the limits are −24.85 and 45.95 °C. Every rule for the quartiles gives 1.7, 10.5 and 19.4 °C here, because the neighbouring values are equal.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Box Plot, Mirrored Histogram and **Strip**

<div class="grid-3 gap-md mt-sm fig-fill">

<div>

## Box plot

<img class="fig fig-fill" src="/figures/viz_p07_box_upright.svg">

</div>

<div>

## Mirrored histogram

<img class="fig fig-fill" src="/figures/viz_p07_mirror.svg">

</div>

<div>

## Strip

<img class="fig fig-fill" src="/figures/viz_p07_strip.svg">

</div>

</div>

<div class="note-text mt-sm">The histogram is drawn to both sides. The strip shows 1500 of the days, each as a point.</div>

<!--
**Ask:** which of the three shows the two peaks? The mirrored histogram, and the strip less clearly; the box cannot.
**Say:** the histogram has bins of 1 °C. The box runs across both peaks and the dip; five numbers cannot say "two peaks". The strip shows the 1500 drawn days.
**If asked:** the mirrored histogram with a smoothed outline is called a violin plot (For the Curious).
(~1.5 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# r: How Near the Points Lie to a Straight **Line**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_r_sides.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_r_panels.svg">

<div v-if="$clicks === 1" class="note-text mt-sm">r is +1 on a rising line, −1 on a falling one, near 0 with no line.</div>

<!--
**Say:** a scatter plot gives two columns a position each; the dashed lines mark the two means. Today's maximum against yesterday's: 1356 of 1449 days lie on the same side of both means, warm after warm or cold after cold; 93 do not. Snow depth against the maximum, in winter: 1483 of 2399 days lie on opposite sides.
**Say:** r is one number for how near the points lie to a straight line. Each point gives a product of its two distances from the means, positive on the same side, negative on opposite sides; r is their sum, scaled so that a perfect line gives 1 or −1. The next slide works it out.
**Do:** click: r is 0.96, 0.92, 0.09 and −0.26.
**Ask:** which panel would let you predict tomorrow? The first: yesterday's maximum against today's, r = 0.96.
**If asked:** r is more than this count: it also weighs how far each point lies from the two means. Panels 1–3: the days of the 1500 drawn that have both values; panel 4: 2399 days of December to February with a snow depth.
**If asked:** most of the 0.96 is the season. With the usual temperature of each calendar day taken off, r is 0.78 (41 246 pairs). A straight line from yesterday's maximum misses today's by about 3.0 °C; without it the scatter is 10.5 °C.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Anscombe's Four Tables with the Same **r**

<div class="note-text">F. J. Anscombe (1973): 11 points each, means of 9.0 and 7.5. Table I: r = 55.01 ÷ √(110 × 41.27) = 0.82.</div>

<DragOneR src="p07_anscombe" class="fig-fill mt-sm" />

<!--
**Say:** the means are of x and of y. r in numbers, for table I: for each point take its distance from the mean of x and from the mean of y. The point (14, 9.96): 5.0 and 2.46, product 12.3. The 11 products add to 55.01; the squared distances add to 110 in x and to 41.27 in y. r = 55.01 ÷ √(110 × 41.27). The root, 67.4, is the largest sum these distances can give, reached when all points lie on one rising line; so r is at most 1. A point on the same side of both means adds a positive product, on opposite sides a negative one.
**Do:** it opens on table I, points around a line: 10 on the same side of both means, 0 on opposite sides.
**Ask:** before each press: the same two means and the same r as table I; what does this table look like? The presses answer it.
**Do:** "II": a curve. "III": a line with one point off it. "IV": ten points at x = 8, one at x = 19. The readout stays at 9.00, 7.50 and 0.82.
**Do:** back on "III", drag the point (13, 12.74) straight down to (13, 8.5), onto the line of the other ten: r goes from 0.82 to 1.00.
**Say:** r did not tell the four tables apart; the plot does. One point of the eleven moved r from 0.82 to 1.00: r also weighs how far each point lies from the two means.
**If asked:** table IV, (19, 12.5) down to (19, 7.0): r = 0.00. Table I, (14, 9.96) down to (14, 2.5): r = 0.23. F. J. Anscombe, The American Statistician 27 (1973) 17.
(~4 min)
-->

---
hideInToc: true
class: fill
---

# The Yearly Mean of the Daily Maxima on a Time **Axis**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_yearly.svg">

<div class="note-text mt-sm">The coldest of 86 complete years was 1980 at 8.0 °C, the warmest 1934 at 12.5 °C.</div>

<!--
**Ask:** do these years get warmer? Hands for yes, for no. The eye cannot settle it: it takes a fit with an uncertainty.
**Say:** a complete year here: 360 or more measured days; their mean is 10.3 °C. A time series: each value at its date, a line between neighbours, so a change is read as a slope. The line stops where a year is incomplete.
(~1.5 min)
-->

---
hideInToc: true
---

# The Chart for Four Shares of the **Days**

<QuickCheck>
<template #task>

<div class="table-compact">

| Below 0 °C | 0 to 10 °C | 10 to 20 °C | 20 °C and above |
|--|--|--|--|
| 16.7% | 32.0% | 28.1% | 23.2% |

</div>

The shares of the days: which chart, in which order?

</template>
<template #answer>

Four bars from zero, in the order of temperature.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Misleading **Marks**

Figures whose marks do not follow the numbers.

<!--
**Say:** the histogram could be trusted because its marks follow the numbers. Here are figures of the same record whose marks do not; the reason for the dip comes right after them.
(~0.5 min)
-->

---
hideInToc: true
class: "fill room"
clicks: 2
---

# Days of 20 °C or More, 2005–**2009**

<AxisStartBars src="p07_warm_days" :start="88" :max="88" :top="100" :stage="$clicks + 1" question="How many times as many warm days had 2006 as 2008?" ylabel="days of 20 °C or more" source="NOAA NCEI, GHCN-Daily, Vilnius" class="fig-fill mt-sm" />

<div v-click="2" class="note-text mt-sm">From 88 the bars of 2006 and 2008 are 4.5 times apart, from 0 only 1.08 times.</div>

<!--
**Props:** none; the room answers with hands.
**Do:** step 1: "How many times as many warm days had 2006 as 2008? Hands up for about the same, for twice, for four times or more." Count the hands aloud.
**Do:** step 2: the numbers, 97 and 90: 1.08 times.
**Do:** step 3: drag the axis from 88 to 0: the ratio of the two bars falls from 4.5 to 1.08.
**Say:** the bars were 9 and 2 units long, so one looks 4.5 times as tall as the other. A bar is read by its length, so its axis starts at zero. Expected: most hands on "four times or more".
**If asked:** 7 days more is no news by itself: over the 86 complete years the number of warm days is 84 on average and scatters by 16.
(~5 min)
-->

---
hideInToc: true
---

# Tufte's Lie **Factor**

<FormulaSteps steps="
  \text{days, 2008 to 2006}: \; (97 − 90) \div 90 = 0.078
  \text{bars from 88}: \; (9 − 2) \div 2 = 3.5
  \text{effect} = \frac{\text{change}}{\text{starting value}}
  \text{lie factor} = \frac{\text{effect shown}}{\text{effect in the data}} = 3.5 \div 0.078 = 45
" />

<div class="note-text mt-md">Tufte (1983): a lie factor below 0.95 or above 1.05 distorts.</div>

<!--
**Say:** step 1, the effect in the data, 90 to 97 days; step 2, the effect shown by the bars from 88, 2 to 9 units long. Bars from 0 give 0.078 ÷ 0.078 = 1.0. One number for how far a figure exaggerates: the change the eye sees divided by the change in the numbers.
**Ask:** what lie factor has a figure that shows a fall as a rise? A negative one.
**If asked:** E. R. Tufte, The Visual Display of Quantitative Information, p. 57: "greater than 1.05 or less than .95 indicate substantial distortion".
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# Ice Days as Circles Sized by **Radius**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Radius follows the days

<img v-if="$clicks === 0" class="fig fig-fill" src="/figures/viz_p07_ice_circles_open.svg">
<img v-if="1 <= $clicks" class="fig fig-fill" src="/figures/viz_p07_ice_circles.svg">

</div>

<div v-click="1">

## Bars from zero

<img class="fig fig-fill" src="/figures/viz_p07_ice_bars.svg">

</div>

</div>

<div v-click="1" class="note-text mt-sm">2005 had 1.41 times the ice days of 2007, but a circle with 2.0 times the area.</div>

<!--
**Ask:** before the click: by the circles, how many times as many ice days had 2005 as 2007? Most say about twice.
**Say:** an ice day: a day whose maximum stays below 0 °C. 65 days against 46 is 1.41 times; lie factor 1.0 ÷ 0.41 = 2.4. The circle of 2005 looks twice as large; the count is 41% higher. Where circles are wanted, the area follows the value.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Days of 25 °C or More, Added Up and per **Year**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Misleading: added up since 2003

<img class="fig fig-fill" src="/figures/viz_p07_running_total.svg">

</div>

<div v-click="1">

## Honest: each year's own count

<img class="fig fig-fill" src="/figures/viz_p07_summer_days.svg">

</div>

</div>

<div v-click="1" class="note-text mt-sm">From 2007 to 2008 the days fell from 40 to 24, while the total rose.</div>

<!--
**Ask:** before the click: which year had the fewest hot days? It can be read only from the smallest step of the total, 184 to 203: 2009, with 19.
**Say:** the year fell by 40%, the total rose from 160 to 184, by 15%: a lie factor of −0.38. A change from year to year needs each year's own count. The total: 32, 52, 84, 120, 160, 184, 203; the years: 32, 20, 32, 36, 40, 24, 19.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# A Count from Years with Days **Missing**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Misleading: every year a bar

<img class="fig fig-fill" src="/figures/viz_p07_ice_all_bad.svg">

</div>

<div v-click>

## Honest: incomplete years hollow

<img class="fig fig-fill" src="/figures/viz_p07_ice_all_good.svg">

</div>

</div>

<div v-click="1" class="note-text mt-sm">2015 shows 8 ice days, but only 239 of its 365 days have a maximum.</div>

<!--
**Ask:** before the click: did the ice days fall from 53 to 8 in six years? These bars cannot tell: from 2010 many winter days have no maximum; only the filled bars compare.
**Say:** of the January, February and December of 2015, 41 of 90 days were measured, and 6 of them were ice days, 15%; in 2009 it was 50 of 90, 56%. The file has the mean temperature of every day: these three months average 0.0 °C in 2015 and −3.7 °C in 2009, so 2015 was milder. But 24 more days of 2015 have a mean below zero and no maximum, so its ice days number between 8 and 32, not 8.
**Say:** From 2010 the file has an empty field on many winter days, and a day without a value cannot be an ice day. The honest figure shows which bars can be compared: the filled ones. The last bar is 2025, to 24 August.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# June to October 2022 as a **Line**

<div class="grid-2 gap-md mt-sm fig-fill">

<div>

## Every value joined to the next

<img class="fig fig-fill" src="/figures/viz_p07_gap_bad.svg">

</div>

<div v-click="1">

## The gap left open

<img class="fig fig-fill" src="/figures/viz_p07_gap_good.svg">

</div>

</div>

<div v-click="1" class="note-text mt-sm">29 August 2022 had 28.1 °C and 5 October 14.2 °C. No maximum was recorded in between.</div>

<!--
**Skip if late.**
**Ask:** before the click: how warm was 15 September 2022 in Vilnius? The left figure says about 22 °C; the file has no maximum for that day.
**Say:** the line on the left runs through 36 days without a maximum. The file does have that day's mean, 12.6 °C. In September the maximum is usually 4 to 7 °C above the mean, so 17 to 20 °C is likelier than 22.
(~1.5 min)
-->

---
hideInToc: true
---

# Bars of 50 and 52 on an Axis from **48**

<QuickCheck>
<template #task>

Bars of 50 and 52, the axis from 48: the lie factor?

</template>
<template #answer>

Shown 1, data 0.04: 1 ÷ 0.04 = 25.

</template>
</QuickCheck>

<!--
**Say:** from 48 the bars are 2 and 4 long: shown (4 − 2) ÷ 2 = 1; data (52 − 50) ÷ 50 = 0.04; 1 ÷ 0.04 = 25.
(~1 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# The Mean of 10.4 °C on the Two-Peaked **Histogram**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p07_hist_1c.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p07_cycle_open.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p07_cycle.svg">

<div v-if="$clicks === 0" class="note-text mt-sm">&nbsp;</div>
<div v-if="$clicks === 1" class="note-text mt-sm">The year passes its mean fastest: 9 days there, 45 in the warmest degree.</div>
<div v-if="$clicks === 2" class="note-text mt-sm">With scatter: 1100 at the mean, 1350 at each peak.</div>

<!--
**Say:** the opening left open why so few days lie at the mean. The dip is not made by the bins and not by chance; cold months and warm months make the peaks. The guesses on the board were for this degree.
**Ask:** before the click: where in its swing does a pendulum spend the least time? In the middle, where it is fastest; the most at its turning points.
**Do:** click. The temperature swings once a year about its mean, drawn as a cosine, 13.35 °C each way. It passes the degree at the middle twice, 9 days a year in all, and stays 45 days in the degree at the top.
**Ask:** if each day followed the cosine exactly, where would the peaks be? At its two ends, −3 and 24 °C. Each real day lies some degrees above or below it, 4.6 °C typically.
**Do:** click: the cosine with that scatter. The scatter moves the peaks inwards, to 1–2 and 19–20 °C: about 1350 days at each, 1100 at the mean. Counted: 2016, 1490 and 997.
**Say:** the model gives the two peaks and the dip. It misses the cold peak, 1350 against 2016, and has too many days below zero: near 0 °C something holds the temperature, probably melting snow and ice.
**Say:** that is what the mean leaves out: it names the degree the year passes fastest. The figure shows it because each choice was made on a number: the 42 439 values with the flagged left out, bins of 1 °C, ten steps of the file, the axis from zero.
**If asked:** the cosine alone spends 1 ÷ (π × 13.35) = 2.4% of the year in the degree at its middle, 1012 days of 42 439, and 12% in the degree at each turning point; the scatter spreads those into two broad peaks. The cosine is the best one of period a year through all values.
**Say:** the next lecture describes such a histogram, two peaks with a mean between them, by numbers.
(~4.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now | In the record |
|--|--|--|
| Histogram | pick a bin width, compute a density | 2016 days at 1–2 °C |
| Figure | read an error bar, a pull, a log axis | 69 ± 8.3 days |
| Charts | choose a channel and a palette, read r | r = 0.96 |
| Marks | start bars at zero, compute a lie factor | 97 and 90 days |

</div>

<!--
**Say:** one line per part, each with a number of today. The bars from 88 had a lie factor of 45. Charts: the main column on position, the chart for what is compared. Marks: radius for area, a running total, incomplete years, a line through a gap.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Second examples and the figures behind the notes, for after the lecture.

---
hideInToc: true
class: fill
---

# What the Bins of 0.1 °C Show About 1900–**1915**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_even_tenths.svg">

<div class="note-text mt-sm">Share of the values that end in an even tenth: 0.66 in 1900, about 0.5 from 1918. In 1905–1910 it is 1.00: a record in steps of 0.2 °C.</div>

---
hideInToc: true
class: demo
---

# The Twelve Months Behind the Two **Peaks**

<div class="note-text">Monthly means of the daily maximum: January −2.8 °C, July 22.9 °C.</div>

<MonthHistograms src="p07_month_hist" class="fig-fill mt-sm" />

<!--
**Do:** it opens on January: mean −2.8 °C, fullest bin 0 to 1 °C with 392 days. Press "play": the hump moves right to July, 22.9 °C, fullest bin 21 to 22 °C with 352 days, and back to December. Reset: January again.
**Say:** the grey outline is all days ÷ 12; the two peaks of the year are the months that stay near 0 °C and those near 20 °C.
-->

---
hideInToc: true
class: demo
---

# A Running Mean over 1 to 61 **Days**

<div class="note-text">2008 and 2009: each day −12.9 to 31.0 °C; over 21 days −4.3 to 24.6 °C; over 61 days −1.9 to 23.2 °C.</div>

<SmoothingWindow src="p07_daily" class="fig-fill mt-sm" />

<!--
**Do:** it opens at 21 days: −4.3 to 24.6 °C. Slide to 1 day: the thick line is every day, −12.9 to 31.0 °C. Slide to 61 days: −1.9 to 23.2 °C. Reset: 21 days again.
**Say:** each point is the mean of the day and the same number of days on each side. A wider window removes the day-to-day jumps and keeps the year; the highest point drops from 31.0 to 23.2 °C.
-->

---
hideInToc: true
class: fill
---

# A Smooth Density: a Small Bump for Each **Value**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_density_smooth.svg">

<div class="note-text mt-sm">Each bump spreads 0.7 °C to each side, a choice like the bin width. Mirrored: the violin plot.</div>

---
hideInToc: true
class: fill
---

# Median Income by Age Group, in the Order of **Age**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_income_by_value.svg">

<img class="fig fig-fill" src="/figures/viz_p07_income_by_age.svg">

</div>

<div class="note-text mt-sm">USA 2016, thousand dollars: 42 at 15–24, 77 at 45–54, 31 at 75 and over. US Census Bureau, after C. O. Wilke</div>

<!--
**Say:** age groups have an order of their own; sort by value only when the categories have none.
**If asked:** the table is the Census Bureau's H10, median household income by age of the householder.
-->

---
hideInToc: true
class: fill
---

# Two Y-Axes or Two **Panels**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_two_axes.svg">

<img class="fig fig-fill" src="/figures/viz_p07_two_panels.svg">

</div>

<div class="note-text mt-sm">Monthly means 1991–2009: July 23.8 °C and 57.0 mm. Two y-axes let either scale be stretched to make the lines cross anywhere.</div>

---
hideInToc: true
class: fill
---

# Years Drawn as Equal **Steps**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_co2_steps.svg">

<img class="fig fig-fill" src="/figures/viz_p07_co2_years.svg">

</div>

<div class="note-text mt-sm">CO₂ at Mauna Loa: 1990 → 2000: +15.3 ppm, 1.53 a year; 2000 → 2005: +10.3 ppm, 2.05 a year. NOAA GML</div>

---
hideInToc: true
class: fill
---

# Small Multiples with a Shared **Axis**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_small_multiples.svg">

<div class="note-text mt-sm">Life expectancy in 142 countries, 1952–2007. Gapminder, CC BY 4.0</div>

---
hideInToc: true
class: fill
---

# Many Points as Hexagonal **Bins**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_hexbin.svg">

<div class="note-text mt-sm">41 246 days: the maximum against the maximum of the day before, r = 0.96. A hexagon's shade: its days.</div>

---
hideInToc: true
class: fill
---

# Deaths by Cause, 1854–56: Nightingale's **Roses**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_nightingale.svg">

<div class="note-text mt-sm">Deaths in the British army in the East, drawn by Florence Nightingale in 1858.</div>

---
hideInToc: true
class: fill
---

# Napoleon's Army in Russia, 1812: Minard's **Map**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_minard.svg">

<div class="note-text mt-sm">Drawn by Charles Joseph Minard in 1869. The width of the band is the number of soldiers.</div>

---
hideInToc: true
class: fill
---

# A Pie in Perspective and the Same Shares as **Bars**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_pie3d.svg">

<img class="fig fig-fill" src="/figures/viz_p07_bands_bars.svg">

</div>

<div class="note-text mt-sm">The front wedge is 16.7% of the days and 38% of the ink. The longest bar is 32.0%.</div>

---
hideInToc: true
class: fill
---

# A Window Picked for Its **Slope**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p07_window_bad.svg">

<img class="fig fig-fill" src="/figures/viz_p07_window_good.svg">

</div>

<div class="note-text mt-sm">2004 → 2007: 10.6 → 11.8 °C, +1.2 °C · 2007 → 2009: −1.0 °C · all 86 complete years: mean 10.3 °C</div>

---
hideInToc: true
class: demo
---

# Four Columns of 1236 Days as a Turning **Scatter**

<div class="note-text">Maximum, minimum and precipitation as positions, the month as colour.</div>

<TurningScatter src="p07_scatter4" class="fig-fill mt-sm" />

<!--
**Do:** drag to turn. "above": maximum against minimum, one band. "front": maximum against precipitation, 655 days at 0 mm on the floor, at most 33.2 mm. "Jun–Aug": 287 days in colour, 169 of them at 0 mm. Reset.
**Say:** each flat view is a scatter of two columns; turning adds the third, the colour the fourth.
-->

---
hideInToc: true
class: fill
---

# Maximum, Minimum, Their Difference and Precipitation as Parallel **Coordinates**

<img class="fig fig-fill mt-sm" src="/figures/viz_p07_parallel.svg">

<div class="note-text mt-sm">1236 days, a line each, the month as colour. r of neighbouring axes: 0.92, 0.26, −0.13.</div>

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
  question="A rain gauge file writes steps of 0.5 mm. A histogram of its values uses bins of 0.1 mm. What does it show?"
  :options="['The shape of the rainfall, in more detail', 'Four of every five bins empty: the step of the file', 'A smooth density', 'Fewer values than the file holds']"
  :correct="1"
  explanation="Every value is a multiple of 0.5 mm, so only one bin in five can hold any: a comb that shows how the file was written."
/>

---
hideInToc: true
---

<MCQ
  question="A bin 5 °C wide holds 8329 of 42 439 days. What is its density?"
  :options="['0.196 per °C', '0.039 per °C', '0.98 per °C', '1666 days per °C']"
  :correct="1"
  explanation="Share 8329 ÷ 42 439 = 0.196; divided by the width, 0.196 ÷ 5 °C = 0.039 per °C."
/>

---
hideInToc: true
---

<MCQ
  question="A bin holds 225 days. From where to where does its error bar run?"
  :options="['From 220 to 230', 'From 210 to 240', 'From 200 to 250', 'From 112 to 338']"
  :correct="1"
  explanation="15 × 15 = 225: the bar is 15 days, from 225 − 15 = 210 to 225 + 15 = 240."
/>

---
hideInToc: true
---

<MCQ
  question="A bin holds 30 days; the expected count is 42. How far is the point from the expected count?"
  :options="['12 bars above', 'About 2.2 bars below', 'About 0.4 bars below', 'Exactly on it']"
  :correct="1"
  explanation="The bar of 30 is about 5.5 (5.5 × 5.5 = 30). (30 − 42) ÷ 5.5 = −2.2: 2.2 bars below."
/>

---
hideInToc: true
---

<MCQ
  question="Two bars show 80 and 84; the value axis starts at 76. What is the lie factor?"
  :options="['1.05', '2', '10', '20']"
  :correct="3"
  explanation="Bars of 4 and 8: shown (8 − 4) ÷ 4 = 1; in the data (84 − 80) ÷ 80 = 0.05; 1 ÷ 0.05 = 20."
/>

---
hideInToc: true
---

<MCQ
  question="A map shows how far each region lies below or above its long-term mean, from −3 to +3 °C. Which palette fits?"
  :options="['Qualitative', 'Sequential', 'Diverging, centred on 0', 'A rainbow']"
  :correct="2"
  explanation="A distance from a midpoint, below and above: two hues that meet at 0."
/>
