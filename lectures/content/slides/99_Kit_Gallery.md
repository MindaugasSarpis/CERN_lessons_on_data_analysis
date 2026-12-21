---
layout: cover
title: "Kit Gallery"
---

# Dr. Mindaugas Šarpis

# Best Research and Data Analysis Practices from CERN

## Kit Gallery

<!--
The demo kit, the slide forms and the demos of week P10, each in its opening state. Not a lecture: a deck for the gates (`pnpm qa --only kit-gallery`, `node scripts/check-demos.mjs --only kit-gallery`).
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
