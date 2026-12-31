---
layout: cover
title: "Kit Gallery"
---

# Dr. Mindaugas Šarpis

# Best Research and Data Analysis Practices from CERN

## Kit Gallery

<!--
The demo kit, the slide forms and the demos of Fitting by Gradient Descent, each in its opening state. Not a lecture: a deck for the gates (`pnpm qa --only kit-gallery`, `node scripts/check-demos.mjs --only kit-gallery`).
(~0 min)
-->

---
layout: quote
---

# "Every number shown is the number used."

The kit contract, section 3

<!--
(~0 min)
-->

---
hideInToc: true
class: demo
clicks: 2
---
# Misses, Squares and S as the Guess **Moves**

<div class="note-text">S: the sum of the squared misses. The misses cancel (+0.38); their squares do not. Lowest at 8.095 °C: S = 3.02.</div>

<MissSquares src="p10_yearly_means" :stage="$clicks" :mu="8" :tangent="false" class="fig-fill mt-sm" />

<!--
**Do:** stage 1: press "8.5": only 2024 stays above; back to "8". Click: the squares; drag the slider. Click: the curve; "8": 3.06; "8.5": 3.68; "the mean": 3.02, the misses add to 0.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# From the Secant to the **Tangent**

<div class="note-text">Secant: the line through two points of the curve. Tangent: the line that touches it at one point. The tangent's slope: the derivative.</div>

<SecantTangent src="p10_yearly_means" :mu="8" :h="1" class="fig-fill mt-sm" />

<!--
**Do:** h = 1: +3.24; 0.1, 0.01, 0.001: −0.36, −0.72, −0.756; then drag the point: right of 8.095 the slope is positive, at 8.095 it is 0.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# The Step Size **η**

<div class="note-text">η = 0.1 settles; 0.25 swings between 5 and 11.19; 0.3 flies off. The steps settle for η below 0.25.</div>

<DescentSteps src="p10_yearly_means" :eta="0.1" :start="5" class="fig-fill mt-sm" />

<!--
**Do:** η = 0.1, five steps: 7.476, 7.971, 8.070, 8.090, 8.094; then 0.2 (zigzags, settles: 9.95, 6.98, 8.76), 0.25 (swings between 5 and 11.19), 0.3 (flies off), 0.01 (creeps).
(~0 min)
-->

---
hideInToc: true
class: demo
---
# The Descent Path on the Surface of **S**

<div class="note-text">S as the height over the map: 5.11 at the start, 4.19 at the bottom. The steps settle for η below 0.0034, set by the steep direction.</div>

<DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" :start="0" unit="per-year" class="fig-fill mt-sm" />

<!--
**Do:** 0, 1, 2, 3: a goes 0.061, 0.017, 0.052 °C per year, back and forth across the valley; play: the zigzag, then the creep to (0.105, 7.56); η = 0.0035: wider each step; 0.004: flies off by step 10; the start on the valley floor (−0.05, 8.55): no zigzag.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# The Descent Drawn as the Fitted **Line**

<div class="note-text">Each point of the path is one line through the ten years. 291 steps until a is within 0.0005 °C per year of its final value.</div>

<LineDescent src="p10_yearly_means" :steps="0" :bars="false" s-axis="linear" class="fig-fill mt-sm" />

<!--
**Do:** 0, 1, 2, 3: the line tilts up, back, up; play: it settles on the dashed line; η = 0.004, 10 steps: it swings wider.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# One Standard Error of the Mean Raises χ² by **1**

<div class="note-text">0, 1, 2 standard errors (0.24 °C each) from 8.03 °C: χ² = 9.00, 10.00, 13.00. Δ, "delta": change in. Δχ² = 1, then 4.</div>

<SlopeChi2 src="p10_yearly_means" param="mean" class="fig-fill mt-sm" />

<!--
**Do:** "best": 9.00; "±1": 7.79 and 8.27, χ² = 10.00 both times; "±2": 13.00.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# χ² Around the Best **Slope**

<div class="note-text">One standard error of the slope, σ<sub>a</sub>, raises χ² by 1: from 8.00 to 9.00. â = +1.05 ± 0.80 °C per decade.</div>

<SlopeChi2 src="p10_yearly_means" :x0="2015" class="fig-fill mt-sm" />

<!--
**Do:** "best": +1.05, χ² = 8.00; drag to each side: the line tilts around the mean point; "−1σ_a", "+1σ_a": +0.26 and +1.85, χ² = 9.00; "no trend": 9.74, 1.3 standard errors from the best.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# **Overfitting**: a Polynomial Through Every Point

<div class="note-text">A polynomial of degree 2 adds c x² to the line, degree 3 adds a term in x³. Degree 9: ten parameters for ten points.</div>

<PolyDegree src="p10_yearly_means" :degree="1" class="fig-fill mt-sm" />

<!--
**Do:** degree 1: χ² = 8.00, 2025: 8.61 °C; then degree 9 at once: χ² = 0, 2025: 211 °C.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# χ² of a Trial **Line**

<FitLine src="p10_yearly_means" slope-first :x0="2015" class="fig-fill mt-sm" />

<!--
**Do:** "best fit": 0.105, 7.56, χ² = 8.00; click 2024: its pull.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# χ² over Slope and Constant Term: One Lowest **Point**

<Chi2Valley src="p10_yearly_means" class="fig-fill mt-sm" />

<!--
**Do:** the views along, across, above.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# One Year per **Step**

<LineDescent src="p10_yearly_means" mode="one" :eta="0.001" s-axis="log" class="fig-fill mt-sm" />

<!--
**Do:** 500, 5000: S swings near its lowest value, not at it.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# The Slope and Its ± for Every Start **Year**

<div class="note-text">From 1961: +0.393 ± 0.057. From 1991: +0.55 ± 0.11. From 2015: +1.05 ± 0.80 °C per decade.</div>

<StartYear src="p10_yearly_means" class="fig-fill mt-sm" />

<!--
**Do:** "2015", then drag back: 2010 +1.30 ± 0.37, 1991, 1961; z grows from 1.3 to 6.9.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# Period Against Distance on Linear and Logarithmic **Axes**

<div class="note-text">On a logarithmic axis each mark is ten times the one below.</div>

<LogAxes src="p10_planets" x="semimajor_axis_1e6km" y="sidereal_period_days" labels="names" x-label="distance (10⁶ km)" y-label="period (days)" :line="true" :fit="true" :descend="true" :eta="0.1" class="fig-fill mt-sm" />

<!--
**Do:** linear: four planets in the corner; "best line": Mercury at −2443 days; switch both axes to log: the points line up; "slope 1": S = 0.857; "descend", η = 0.1, six presses: 1.34, 1.45, 1.48, 1.494, 1.498, 1.499.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# Transistors per Package on a Linear and a Logarithmic **Axis**

<div class="note-text">On a logarithmic axis each mark is ten times the one below.</div>

<LogAxes src="p02_transistors" x="year" y="transistors" labels="names" x-label="year" y-label="transistors per package" log-axes="y" :doubling="2" class="fig-fill mt-sm" />

<!--
**Do:** switch the vertical axis to logarithmic; click the first and the last point; "doubling every 2 years".
(~0 min)
-->

---
hideInToc: true
class: demo
---
# Switch the Bits of One Byte and Read the **Number**

<div class="note-text">8 bits: 256 patterns. 16 bits: 65 536. 32 bits: 4 294 967 296.</div>

<BitBulbs :start="65" readouts="binary,decimal,hex,character" class="fig-fill mt-sm" />

<!--
**Do:** opening state 01000001 = 65 = hex 41 = A, 64 + 1 = 65. Click the bulb 32: 97, hex 61, a. "16 bits": 65 536 patterns; "32 bits": 4 294 967 296. Reset.
(~0 min)
-->

---
hideInToc: true
---
# One Byte as a Picture: `A` and `a` Differ in One **Bit**

<BitBulbs static :start="65" readouts="binary,decimal,hex,character" class="mt-md" />

<BitBulbs static :start="97" :accent="32" readouts="binary,decimal,hex,character" class="mt-md" />

<TextBytes text="24.7" static class="mt-md" />

<!--
The static forms: no controls. 65 = 01000001 = hex 41 = A; 97 = 01100001 = hex 61 = a, the bulb 32 in the accent; 24.7 = 32 34 2E 37.
(~0 min)
-->

---
hideInToc: true
---
# Eight Switches Hold 256 **Patterns**

<div class="grid-side gap-md mt-md">

<BitBulbs static :start="49" readouts="binary,decimal" />

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| 32 + 16 + 1 | 49 |
| 2 × 2 × … × 2, eight times | 2⁸ = 256 patterns |

</div>

</div>

<div class="note-text mt-md">49 is the code of the character 1.</div>

<!--
The static bulbs in the wide column of a `grid-side`: 00110001 = 49.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# A Word as Characters, Code Points and **Bytes**

<div class="note-text"><code>Šiauliai</code>: 8 characters, 9 bytes. Read as Windows-1257: 9 characters.</div>

<TextBytes text="Šiauliai" class="fig-fill mt-sm" />

<!--
**Do:** opening state `C5 A0 69 61 75 6C 69 61 69`, 8 characters, 9 bytes. "Windows-1257": Å, a no-break space, iauliai, 9 characters. "Vilnius": 7 and 7. "°C": `C2 B0 43`, read as Ā°C. Reset.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# One Line of the File, Byte by **Byte**

<div class="note-text">The characters <code>204</code> are the bytes <code>32 30 34</code>.</div>

<TextBytes mode="line" src="p01_lines" line="1915-07-31" :mark="[83, 89]" checksum-label="checksum (the last byte of the sum)" class="fig-fill mt-sm" />

<!--
**Do:** opening state 124 bytes, sum 5847 = hex 16 D7, checksum D7 = 215. "204 → 205": 5848 = hex 16 D8, D8 = 216. Reset.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# What a Sum of Bytes Misses: a **Swap**

<div class="note-text">A sum does not see the order of the bytes.</div>

<TextBytes mode="sum" src="p3_line1" checksum-label="sum of the bytes mod 256" class="fig-fill mt-sm" />

<!--
**Do:** opening state 5330, 20, 210. "6245 → 6246": 5331, 20, 211. Reset. "6245 → 6254": 5330, 20, 210 again.
(~0 min)
-->

---
hideInToc: true
class: demo
---
# The Descent on the Surface of S and on the **Data**

<div class="note-text">Each point of the path is one line. The arrow: where the next step goes. A contour: the (a, b) of one S.</div>

<DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" :start="0" unit="per-year" arrow line :contours="[4.3, 4.6, 5.11, 6, 8, 12]" class="fig-fill mt-sm" />

<!--
**Do:** steps 0: the arrow at (0, 8) lies along a, the partial derivatives are −20.30 and −0.65; "above": the contour map, the start on the contour 5.11. 1, 2, 3: a goes 0.0609, 0.0171, 0.0521, the line tilts up, back, up. Play: the path creeps to (0.105, 7.56), the line settles on the dashed one.
(~0 min)
-->

---
hideInToc: true
---
# The Data: Daily Mean Temperatures of Vilnius Since **1881**

<DataCard id="ghcn-vilnius" deck="p10" />

<!--
(~0 min)
-->

---
hideInToc: true
---
# The Smallest S of Three **Values**

<QuickCheck>
<template #task>

Values 1, 2, 6: the μ with the smallest S, and that S.

</template>
<template #answer>

3, the mean: 4 + 1 + 9 = 14. At 2: 17.

</template>
</QuickCheck>

<!--
(~0 min)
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
(~0 min)
-->

---
hideInToc: true
---
# The Check: the Slope, Its Start Year, Its **±**

<MachineCheck part="check"
  verify="the same years by hand: +0.054 °C per decade again"
  validate="the start year; a ± of one standard error or two; a straight line, with 12 years in a row above it">

| Start | Years | By hand (°C per decade) | The machine |
|--|--|--|--|
| 2015 | 10 | +1.05 ± 0.80 | – |
| 1991 | 34 | +0.55 ± 0.11 | – |
| 1961 | 64 | +0.393 ± 0.057 | – |
| 1881 | 134 | +0.054 ± 0.020 | +0.054 ± 0.040 (95%) |

</MachineCheck>

<!--
(~0 min)
-->

---
hideInToc: true
class: room
---
# With the Room: the Lowest Point of a **Rope**

- The corner tag of `class: room`: an activity with the room.

<!--
(~0 min)
-->

---
hideInToc: true
class: live
---
# Live: the Lecturer Types in a **Terminal**

- The corner tag of `class: live`.

<!--
**Live:** nothing here: the slide shows the tag.
(~0 min)
-->

---
hideInToc: true
class: cern
---
# At CERN: a Fit Is Tested on Simulated **Samples**

- The corner tag of `class: cern`: where the idea is used at CERN.

<!--
(~0 min)
-->
