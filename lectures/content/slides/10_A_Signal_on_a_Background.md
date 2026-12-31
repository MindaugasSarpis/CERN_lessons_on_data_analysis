---
layout: cover
title: "A Signal on a Background, and How a Collaboration Checks It"
aims: [reproducibility]
---

<!--
**Say:** one file of LHCb, one peak. First how much of it is signal and how sure that number is; then how a collaboration checks such a number before it is published.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# The first principle is that you must not fool yourself—and you are the easiest person to **fool**.

Richard P. Feynman, commencement address at Caltech (1974)

<!--
**Say:** the second half of today is a list of ways a collaboration keeps itself from being fooled by its own data.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: K⁻π⁺ Pairs from **LHCb**

<DataCard id="lhcb-d0-401" deck="p11" />

<!--
**Say:** LHCb is one of the four large detectors of the LHC. Each row is a kaon and a pion found together in one collision; `M` is the mass of the pair, computed from their momenta. `M` is used throughout; `PT`, `TAU` and `IPCHI2` for the 120 selections, and `PT` to split the rows.
**Say:** a count with its √n, the Gaussian, χ² and the walk downhill are each worked again today, on this file; new are the background under a peak and the checks that come before a claim.
**If asked:** `-100.0` in `TAU` marks 49 rows without a valid decay time; a small `IPCHI2` is a pair that points back to the collision.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Peak in 100 Candidates and in All **91 583**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_opening.svg">

<div class="note-text mt-sm">100 candidates: 57 in the window, 40.8 expected · all 91 583: 55 112, 33 377 expected.</div>

<!--
**Ask:** when is a bump a signal? Leave it open.
**Say:** the left panel is the first 100 rows of the file on the right. Whether 57 against 40.8 is a peak is what the first part answers with a number.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# A Signal on a **Background**

A peak is counted above what would be there without it.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: fill
---

# The Mass of a Kaon–Pion **Pair**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_candidate.svg">

<div class="note-text mt-sm"><em>m</em>: the mass of the pair, computed from the two momenta.</div>

<!--
**Say:** a D⁰ is a particle of a charm quark and an up antiquark; it lives 0.4 ps and is seen only through what it decays into. Its kaon and pion leave a few millimetres from the collision; a background pair comes from the collision itself.
**If asked:** the expression with energies and momenta is in For the Curious; MeV/c² is the unit of mass, and 1865 MeV/c² is about twice a proton.
(~1 min)
-->

---
hideInToc: true
---

# The Kinds of Pair in the **File**

<div class="card card-primary pad-compact table-compact mt-md">

| Word | Means |
|--|--|
| candidate | a pair that passed the selection |
| signal | pairs from a D⁰, *m* near 1865 MeV/c² |
| background | other pairs, any *m* |

</div>

<!--
**Say:** from one row nobody can tell signal from background: only the counts can.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Masses Kept by the **Selection**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_range.svg">

<div class="note-text mt-sm">91 244 rows in 1815–1915 MeV/c² · 339 outside · two rows at 1766.2 and 2453.7.</div>

<!--
**Say:** whoever made the file kept pairs between about 1815 and 1915; what lies outside is not in the file, so nothing can be said about it. Two rows set the file's minimum and maximum.
**If asked:** nobody documented the two rows; they are left out by the range, and the range is stated.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# A Count per Bin and Its **√n**

<div class="fig-fill grid-side gap-md mt-sm">

<img class="fig" src="/figures/viz_p11_sqrtn.svg">

<div class="card card-primary pad-compact table-compact">

| Bin 1860–1862 MeV/c² | |
|--|--|
| first 1500 rows, *n* | 64 |
| √64 | 8.0 |
| 61 blocks, mean | 56.1 |
| √56.1 | 7.5 |
| blocks within ± 7.5 | 40 |

</div>

</div>

<!--
**Say:** a count repeats only within about its root. The file holds the same measurement 61 times, so the claim can be counted: the mean is 56.1, and 40 of the 61 counts, two in three, lie within one root of it. With one block alone, 64 ± 8 is what is known.
**If asked:** the 61 counts scatter by 6.8; the first block's 64 lies just above the band, which ends at 63.6.
(~2 min)
-->

---
hideInToc: true
---

# Each Bin Has Its Own **σ<sub>i</sub>**

<FormulaSteps steps="
  \sigma_i = \sqrt{n_i}
  = \sqrt{3746}
  = 61.2
" />

<div class="card card-primary pad-compact table-compact mt-md">

| All rows, bin (MeV/c²) | Count ± √n | Relative |
|--|--|--|
| 1820–1822 | 1443 ± 38.0 | 2.6% |
| 1862–1864 | 3746 ± 61.2 | 1.6% |
| 1908–1910 | 1310 ± 36.2 | 2.8% |

</div>

<div class="note-text mt-sm">σ<sub>i</sub>: the uncertainty of point <em>i</em>; for a count, √n<sub>i</sub>.</div>

<!--
**Say:** a tall bin has a longer bar and a smaller relative one. From here on every point carries a bar of its own length.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Signal Window and Two **Sidebands**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_regions.svg">

<div class="note-text mt-sm">Window: where a D⁰ can be · sidebands: background only · the gaps hold the peak's tails and are not counted.</div>

<!--
**Say:** the idea of the whole first part: count where the signal can be, and estimate from both sides what would be there without it. The window is 1841–1889 MeV/c², 48 wide; the sidebands 1816–1836 and 1894–1914, 20 each.
**If asked:** the sidebands sit equally far from 1865 on both sides, so a background that falls along a straight line is averaged correctly.
(~2 min)
-->

---
hideInToc: true
---

# Window and Sidebands Counted in the First 100 **Candidates**

<div class="card card-primary pad-compact table-compact mt-md">

| Region (MeV/c²) | Rows |
|--|--|
| lower sideband, 1816–1836 | 17 |
| window, 1841–1889 | 57 |
| upper sideband, 1894–1914 | 17 |
| gaps and edges | 9 |
| total | 100 |

</div>

<!--
**Say:** the small case first: 100 rows can be counted by hand.
**Ask:** with no D⁰ at all, how many of the 57 would be there?
(~1.5 min)
-->

---
hideInToc: true
---

# The Background Expected in the **Window**

<FormulaSteps steps="
  N_{\text{bkg}} = (17 + 17) \times \frac{48}{40}
  = 34 \times 1.2
  = 40.8
" />

<div class="note-text mt-md">N<sub>bkg</sub>: the background expected in the window. The sidebands are 40 MeV/c² wide together, the window 48.</div>

<!--
**Say:** 34 background rows in 40 MeV/c² is 0.85 per MeV/c²; the window is 48 wide. Nobody counted 40.8 rows: it is an expectation, and it rests on 34 rows.
(~2 min)
-->

---
hideInToc: true
---

# The Yield: Seen Minus **Expected**

<FormulaSteps steps="
  N_{\text{sig}} = n − N_{\text{bkg}}
  = 57 − 40.8
  = 16.2
" />

<div class="note-text mt-md">N<sub>sig</sub>: the yield, the number of signal candidates. <em>n</em>: the count in the window.</div>

<!--
**Say:** 16 of the first 100 rows are D⁰ decays, by this count; which 16 nobody can say.
(~2 min)
-->

---
hideInToc: true
---

# The Yield from the First 200 **Candidates**

<QuickCheck>
<template #task>

First 200 rows: window 120, sidebands 33 and 28. N<sub>bkg</sub> and N<sub>sig</sub>.

</template>
<template #answer>

61 × 1.2 = 73.2; 120 − 73.2 = 46.8.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: demo
---

# The Yield as Candidates Are **Added**

<CandidateCount src="p11_candidates" :n="100" :show-z="false" class="fig-fill mt-sm" />

<!--
**Do:** opening state N = 100: seen 57, expected 40.8, N<sub>sig</sub> = 16.2. "another 100 rows" twice: seen 63, 62; expected 32.4, 37.2; N<sub>sig</sub> = 30.6, 24.8. "all 915 blocks": under the plot, the histogram of the 915 yields, from −9.4 to 58.8, two in three between 13.8 and 33.8. Then "all": 55 112 seen, 33 376.8 expected, N<sub>sig</sub> = 21 735.2.
**Say:** the yield of 100 rows repeats within about ± 10, and so does the expected background, which rests on some 30 sideband rows; the first 100 rows are on the low side. With all rows the yield is 21 735, 23.7% of the file.
**If asked:** 12 of the 915 blocks give a yield below zero; the ± of a yield from its counts is in For the Curious, and the switch "±" shows it here.
(~4 min)
-->

---
hideInToc: true
class: fill
---

# Background Alone, Counted 305 **Times**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_bkg_only.svg">

<!--
**Say:** a region with no D⁰, 1894–1914 MeV/c², counted 305 times. The counts scatter by about their root, and their histogram follows the Gaussian, with centre μ and width σ.
**If asked:** why one sideband and blocks of 300: in blocks of a fixed number of rows, a region that holds a large share of them scatters by less than its root (both sidebands in blocks of 100: mean 30.4, scatter 4.8, √30.4 = 5.5); the upper sideband holds 15% of the rows.
(~1 min)
-->

---
hideInToc: true
---

# The 305 Counts Against a Gaussian of Width **√μ**

<div class="card card-primary pad-compact table-compact mt-md">

| Upper sideband | |
|--|--|
| blocks | 305 of 300 rows |
| mean μ | 43.6 |
| scatter, measured | 6.4 |
| σ = √43.6 | 6.6 |
| within 43.6 ± 6.6 | 211 of 305; Gaussian 68.3% |
| from, to | 24, 58 |

</div>

<div class="note-text mt-md">(count − μ) ÷ σ: the distance from the centre in widths.</div>

<!--
**Say:** here the value on the axis is a count, and (count − μ) ÷ σ is its distance from the centre in widths. The heights at one, two and three widths from the centre are 0.61, 0.14 and 0.011 of the top. A window holding only background would do the same about 40.8, with a width of 6.4.
(~1 min)
-->

---
hideInToc: true
---

# The ± of the Expected **Background**

<FormulaSteps steps="
  34 \pm \sqrt{34} = 34 \pm 5.8
  1.2 \times (34 − 5.8) = 1.2 \times 28.2 = 33.8
  1.2 \times (34 + 5.8) = 1.2 \times 39.8 = 47.8
  N_{\text{bkg}} = 40.8 \pm 7.0
" />

<div class="note-text mt-md">34: the rows counted in the two sidebands. A factor scales the ± with the value: 1.2 × 5.8 = 7.0.</div>

<!--
**Say:** the 40.8 rests on a count of 34, and a count repeats only within about its root. Another 34 rows could as well have been 28 or 40; times 1.2 that is 34 or 48 expected in the window, 7 to either side.
(~1.5 min)
-->

---
hideInToc: true
---

# The Scatter of Seen − Expected Without **Signal**

<div class="card card-primary pad-compact table-compact mt-md">

| With background alone | Scatter |
|--|--|
| the count in the window | √40.8 = 6.4 |
| the expected background | 7.0 |
| their difference, *n* − N<sub>bkg</sub> | √(40.8 + 7.0²) = 9.5 |

</div>

<div class="note-text mt-md">Independent uncertainties add in squares.</div>

<!--
**Say:** with no D⁰ in the window, the difference between seen and expected is still not zero: the window's count scatters by √40.8 = 6.4, and the expectation by 7.0. The two come from different rows, so they are independent and add in squares: 40.8 + 49.0 = 89.8, whose root is 9.5.
(~1 min)
-->

---
hideInToc: true
---

# Significance: the Excess in Units of **Scatter**

<FormulaSteps steps="
  z = \frac{n − N_{\text{bkg}}}{\sqrt{N_{\text{bkg}} + \sigma_{\text{bkg}}^2}}
  = \frac{57 − 40.8}{\sqrt{40.8 + 7.0^2}}
  = \frac{16.2}{9.5} = 1.7
" />

<div class="note-text mt-md">σ<sub>bkg</sub> = 7.0: the ± of N<sub>bkg</sub> · z: (value − reference) ÷ uncertainty; for a yield, its significance.</div>

<!--
**Say:** the excess of 16.2 is 1.7 of those 9.5. Spoken: 1.7 sigma.
**If asked:** with the background known exactly, as from a large simulation, only √40.8 stays: 16.2 ÷ 6.39 = 2.5. For the Curious has both, and the chances from the counts themselves.
(~1.5 min)
-->

---
hideInToc: true
class: demo
clicks: 11
---

# The D⁰ Peak as the Rows **Arrive**

<SignalGrows src="p11_moment" class="fig-fill mt-sm" />

<!--
**Do:** press → for each stop. 20 rows: 12 seen, 9.6 ± 3.4 expected, z = 0.5. 50: 34 against 15.6 ± 4.3, z = 3.1. 70: 2.2. 100: 57 against 40.8 ± 7.0, 1.7. Then 200, 500, 1500: 3.7, 6.3, 10.0; 5000, 20 000: 19.8, 38.8. All: 55 112 against 33 376.8 ± 200.1, z = 80, and the dashed curve. The dashed level under the peak is the background expected from the sidebands. Then "window with no D⁰": all rows arrive again; z stays between −1.6 and +1.3 and ends at 1.1.
**Ask:** at 50 rows, z = 3.1: would you have announced a peak?
**Say:** by 100 rows it is back at 1.7: a doubt, not a peak. From 200 rows on it only climbs, as the root of the rows: 10.0 × √(91 583 ÷ 1500) = 78, against 80. Without a D⁰, 91 583 rows leave z where it started.
**If asked:** at 50 rows the sidebands hold 13 rows, a low count: the deck's z takes its ± from them alone and gives 3.1. With the ± from window and sidebands together it is 2.45 (the exact binomial chance, as a z: 2.34), so about 0.7 of the 3.14 is the formula; at 100 rows 1.71 against 1.55. The doubt stays a doubt.
**If asked:** of the file's 915 blocks of 100 rows, two in three give z between 1.4 and 4.1, median 2.7; 353 reach 3, 58 reach 5.
(~3.5 min)
-->

---
hideInToc: true
class: demo
clicks: 3
---

# A Window with No D⁰, Read Every 10 **Rows**

<div class="note-text">Window 1899–1909 MeV/c² · <em>z</em> = (window − sidebands) ÷ √(window + sidebands)</div>

<EmptyStretches src="p11_moment" class="fig-fill mt-sm" />

<!--
**Do:** opening state: stretch 1, rows 1–300, z ends at −0.8. → stretch 92: z climbs to 3.5 at row 70, ends at 1.1. → all 305: 34 reach 2 at some look, drawn in orange; at row 300, 6 are at 2 or more, where one look expects 6.9. At 3: 3 at some look, 0 at row 300, where one look expects 0.4. → "D⁰ window": the same stretches, 251 of 305 at 3 or more at row 300.
**Say:** watched after every 10 rows, one empty window in nine reaches 2 at some moment: five times as many as when it is read once, at a number of rows fixed in advance. A real signal keeps climbing; a fluctuation falls back.
**Say:** this slide takes the ± of z from window and sidebands together. The deck's z takes it from the sidebands alone, and at row 30 they hold about 2 rows: a low count there makes z too large. With it, 29 of 305 reach 3 at some look and 4 end there.
**If asked:** 2000 files of rows drawn at random, with no signal: this z gives 34.3 at some look and 6.8 at row 300 for z ≥ 2, 2.1 and 0.37 for z ≥ 3; the deck's z gives 27.2 and 2.5 for z ≥ 3. With all 91 583 rows the two agree: 1.15 and 1.14.
(~2.5 min)
-->

---
hideInToc: true
class: fill
---

# z of a Window with No **D⁰**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_empty_window.svg">

<div class="note-text mt-sm">Window 1899–1909 MeV/c², its sidebands 1894–1899 and 1909–1914. Gaussian of width 1: 0.4 of 305 above 3.</div>

<!--
**Say:** the same 305 stretches, read once, at row 300, with the deck's z. A z that is a distance in uncertainties must scatter by 1. Divided by √N<sub>bkg</sub> alone it scatters by 1.41, and 10 empty windows stand above 3. With the ± of N<sub>bkg</sub> in the squares it scatters by 1.00, and 4 do.
**If asked:** 12 blocks above 2, where the Gaussian gives 6.9. A count near 22 has a longer upper tail than the Gaussian: from the counts' own distribution about 2.5 of 305 are expected above 3. The sidebands are as wide as the window here, so the ± of N<sub>bkg</sub> squared is N<sub>bkg</sub> itself and the root is √(2 × N<sub>bkg</sub>). The form of the slide before, (window − sidebands) ÷ √(window + sidebands), puts 0 of 305 above 3 and 6 above 2.
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Tail Area Beyond **z**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_tail.svg">

<div class="note-text mt-sm">Tail area: with background alone, the share of differences at z or beyond; the p-value, <em>p</em>.</div>

<!--
**Say:** the question behind every significance: if only background were there, how often would seen minus expected be this large or larger? With background alone the difference *n* − N<sub>bkg</sub> scatters about 0 by 9.5, the scatter of the significance slide. The Gaussian of centre 0 and width 9.5, shaded from 57 − 40.8 = 16.2 upward: 0.044, 1 in 23.
(~1 min)
-->

---
hideInToc: true
---

# Tail Areas from the Areas Within **± z**

<FormulaSteps steps="
  p = \frac{1 − 0.683}{2} = 0.16 \quad \text{for} \; z = 1
  p = \frac{1 − 0.954}{2} = 0.023 \quad \text{for} \; z = 2
  p = \frac{1 − 0.9973}{2} = 0.0013 \quad \text{for} \; z = 3
" />

<div class="note-text mt-md">68.3%, 95.4% and 99.73% of a Gaussian lie within one, two and three widths of its centre.</div>

<!--
**Say:** the rest is split between two tails, and an excess asks about the upper one only.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Tail Areas for z from 1 to **5**

<div class="note-text">Logarithmic axis: each mark ten times the one below.</div>

<GaussianAreas src="p11_tail" mode="tail" :mu="0" :sigma="9.5" :mark="16.2" class="fig-fill mt-sm" />

<!--
**Do:** opening state: seen − expected with background alone, centre 0, width 9.5; z = 1.71 (the excess 57 − 40.8 = 16.2): p = 0.044, 1 in 23. Buttons z = 1, 2, 3: 0.16, 0.023, 0.0013 (1 in 741). Press "logarithmic axis", then z = 5: 2.9 × 10⁻⁷, 1 in 3.5 million.
**Say:** from 3 to 5 the tail falls by a factor of about 4700.
**If asked:** z = 1 and 2 give 0.16 (1 in 6) and 0.023 (1 in 44).
(~2.5 min)
-->

---
hideInToc: true
---

# Evidence at z = 3, Observation at z = **5**

<div class="card card-primary pad-compact table-compact mt-md">

| z | *p* | Called |
|--|--|--|
| ≥ 3 | ≤ 0.0013 | evidence |
| ≥ 5 | ≤ 2.9 × 10⁻⁷ | observation |

</div>

<div class="note-text mt-sm">≥ reads “at least”, ≤ “at most”.</div>

<div class="card card-primary pad-compact table-compact mt-md">

| This file | 100 rows | 200 rows | all rows |
|--|--|--|--|
| z | 1.7 | 3.7 | 80 |

</div>

<!--
**Say:** 3 and 5 are conventions of particle physics. Why 5 and not 3: many places are looked at, and not every effect is in the ±; both come in the second part.
**If asked:** other fields use p < 0.05, about z = 1.6 on one side: the first 100 rows would pass it.
(~1.5 min)
-->

---
hideInToc: true
---

# A Count of 240 Where 200 Are **Expected**

<QuickCheck>
<template #task>

Window: 240 candidates; sidebands of the same total width: 200. z and the tail area.

</template>
<template #answer>

40 ÷ √(200 + 200) = 2.0; 0.023, 1 in 44.

</template>
</QuickCheck>

<!--
**Say:** the 200 expected carry ± √200, so their square is 200 again.
(~1 min)
-->

---
hideInToc: true
class: fill
clicks: 2
---

# A Model in Two Parts: a Line and a **Gaussian**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p11_components_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p11_components_2.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p11_components_3.svg">

<div class="note-text mt-sm">Expected count in a bin = background there + peak there.</div>

<!--
**Do:** state 1, the 45 bins of 2 MeV/c² from 1820 to 1910, each ± √n; click: the background line; click: the Gaussian on top, the sum through the points.
**Say:** counting gives a yield, not where the peak sits, how wide it is, or whether the shape is right. For those the histogram needs a model: a curve with a few numbers to set. The numbers on the next three slides are the ones the fit arrives at.
(~2 min)
-->

---
hideInToc: true
---

# The Background Part: a Straight **Line**

<FormulaSteps steps="
  a \, (m − 1865) + b
  = −1.51 \times (1863 − 1865) + 1414.1
  = 3.0 + 1414.1
  = 1417.1 \quad \text{candidates}
" />

<div class="note-text mt-md"><em>a</em>: the slope; <em>b</em>: the constant term, here the level at 1865 MeV/c². The bin at 1863 MeV/c².</div>

<!--
**Say:** the slope is in candidates per bin per MeV/c²: the background falls by 1.5 from one MeV/c² to the next. The line is measured from 1865 so that b is the level under the peak.
(~2 min)
-->

---
hideInToc: true
---

# The Peak Part: a Gaussian Around **μ**

<FormulaSteps steps="
  \frac{\text{height}}{\text{top}} = e^{−\frac{1}{2} \left(\frac{m − \mu}{\sigma}\right)^2}
  \frac{1863 − 1864.47}{7.65} = −0.19
  e^{−\frac{1}{2} \times (−0.19)^2} = 0.982
  0.982 \times 2191 = 2150.7 \quad \text{candidates}
" />

<div class="note-text mt-md">μ: the Gaussian's centre; σ: its width, here not an uncertainty. One, two, three widths out: 0.61, 0.14, 0.011 of the top.</div>

<!--
**Say:** (m − μ) ÷ σ is the distance from the centre in widths. The bin at 1863 sits a fifth of a width below the centre, so the peak there is at 98% of its top. The model's third number is the yield, not the top: the top, 2191 candidates per bin, is the height at which the peak's 45 bars add up to N<sub>sig</sub> = 20 993.
**If asked:** the top from the yield in one expression is in For the Curious. (2150.7 is from the unrounded 0.98162 and 2190.9.)
(~2.5 min)
-->

---
hideInToc: true
---

# Model, Miss and Pull in One **Bin**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p11_miss_pull.svg">

<div class="card card-primary pad-compact table-compact">

| Bin 1862–1864 MeV/c² | |
|--|--|
| background | 1417.1 |
| peak | 2150.7 |
| model | 3567.8 |
| counted | 3746 |
| miss *d<sub>i</sub>* | +178.2 |
| σ<sub>i</sub> | 61.2 |
| pull *z<sub>i</sub>* = *d<sub>i</sub>* ÷ σ<sub>i</sub> | +2.91 |

</div>

</div>

<!--
**Say:** the miss is data minus model; the pull is the miss in units of the bin's own bar. This bin has the largest pull of the 45.
(~2 min)
-->

---
hideInToc: true
---

# χ² of the Model with Five **Parameters**

<FormulaSteps steps="
  \chi^2 = \sum z_i^2
  = (−0.99)^2 + \ldots + 2.91^2 + \ldots + (−1.04)^2
  = 53.4 \quad \text{over 45 bins}
" />

<div class="card card-primary pad-compact table-compact mt-md">

| Parameters | A trial: μ = 1855, σ = 12 |
|--|--|
| N<sub>sig</sub>, μ, σ, *a*, *b* | χ² = 11 589 |

</div>

<div class="note-text mt-sm">χ²: the squared pulls added over all bins.</div>

<!--
**Say:** the fit looks for the five numbers with the smallest χ². No formula gives them: the model is not a straight line in μ and σ. So the minimum is found by walking downhill, one step on the next slide. (The trial keeps the other three numbers at their fitted values.)
(~2 min)
-->

---
hideInToc: true
---

# One Step Downhill in μ and **σ**

<div class="grid-2 gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p11_valley.svg">

<div>

<FormulaSteps steps="
  \mu : \; 1855 − 0.001 \times (−1591)
  = 1856.6
  \sigma : \; 12 − 0.001 \times 996
  = 11.0
  \chi^2 : \; 11\,589 \to 8219
" />

<div class="note-text mt-md">η = 0.001, the step size; each number moves against its slope. After 2, 3, 10, 100 steps: χ² = 5502, 3498, 144, 53.4.</div>

</div>

</div>

<!--
**Say:** each step: μ ← μ − η × (slope of χ² in μ), the same for σ. The slope says which way χ² rises; each number moves against its slope by a small step. χ² falls in μ towards larger masses, so μ grows; it rises with σ, so σ shrinks. After 100 steps the walk stands at μ = 1864.47, σ = 7.65, χ² = 53.4.
**If asked:** the walk as a demo, with other starts and step sizes, is in For the Curious: a start at (1830, 12) ends on the line alone, χ² = 10 453, so the starting values matter.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Fitted Model and Its **Pulls**

<PeakFit src="p11_peak" stages class="fig-fill mt-sm" />

<!--
**Ask:** opening state, the background line alone. Before looking at the lower panel: where will the pulls be largest, and with which sign? And what will the Gaussian do to them?
**Do:** the line alone (b = 1414, a = −1.51): χ² = 10 453; pulls from −1.47 to +38.1, the largest at 1863 MeV/c²; every bin from 1845 to 1885 above +2.
**Do:** "add the Gaussian": the best fit: N<sub>sig</sub> = 20 993 ± 276, μ = 1864.472 ± 0.096, σ = 7.645 ± 0.099 MeV/c², χ² = 53.4 for 40 degrees of freedom; 25 of 45 pulls within ± 1, 42 within ± 2. Drag μ to 1869.5: the pulls run from −17.6 to +14.3, χ² = 2775. "best fit". Then "Gaussian only": σ = 33.3, χ² = 4368 for 42, pulls from −12.0 to +23.0, "yield" 97 599.
**Say:** 45 bins minus 5 fitted numbers leave 40 degrees of freedom; a model that fits gives a χ² near that. Without a background the Gaussian widens to cover it and reports more signal than the range has rows: 84 680.
**If asked:** 53.4 for 40 is on the high side (a chance of 8%); a peak with two widths fits better (For the Curious).
(~3.5 min)
-->

---
hideInToc: true
---

# The Fitted Numbers and Their **±**

<div class="card card-primary pad-compact table-compact mt-md">

| Parameter | Value |
|--|--|
| N<sub>sig</sub> | 20 990 ± 280 |
| μ | 1864.472 ± 0.096 MeV/c² |
| σ | 7.645 ± 0.099 MeV/c² |
| *b* | 1414.1 ± 7.7 |
| *a* | −1.51 ± 0.22 |

</div>

<div class="note-text mt-md">±: how far a number moves, the other four refitted, before χ² rises by 1. μ + 0.096: χ² 53.4 → 54.4.</div>

<!--
**Say:** the ± of a fitted number is read off the valley: the distance at which χ² has risen by 1, with the other numbers free to follow. The count gave 21 740: the two yields are compared in the second part.
(~1.5 min)
-->

---
hideInToc: true
---

# The Fitted Mass Against the World **Average**

<FormulaSteps steps="
  |1864.472 − 1864.84| = 0.368
  \sqrt{\sigma_1^2 + \sigma_2^2} = \sqrt{0.096^2 + 0.04^2} = 0.104
  z = \frac{0.368}{0.104}
  = 3.5 \quad \text{below}
" />

<div class="note-text mt-md">World average 1864.84 ± 0.04 MeV/c², Particle Data Group, 2026 · the ± 0.096 is statistical · a momentum scale 0.023% low moves the peak by 0.37 MeV/c².</div>

<!--
**Say:** | | is the size of a number, its sign dropped; σ₁ and σ₂ are two independent uncertainties, added in squares. The mass comes from measured momenta. If the detector reads every momentum 0.023% too low, two parts in ten thousand, the peak moves by the whole difference. Setting a scale against a known value is calibration; this file comes with no word on one, so the result reads value ± statistical, the systematic part unknown.
**If asked:** the file is for teaching. LHCb sets its scale with J/ψ → μ⁺μ⁻ and B⁺ → J/ψ K⁺ decays and gave it ± 0.03% for its own D⁰ mass, 1864.75 ± 0.15 ± 0.11 MeV/c² (JHEP 06 (2013) 065). 0.023% is for a D⁰ at rest with the kaon and pion masses kept; averaged over the directions of a fast one, 0.024%.
(~2.5 min)
-->

---
hideInToc: true
---

# The Pull of a Bin with 1600 **Candidates**

<QuickCheck>
<template #task>

A bin: 1600 counted, 1520 expected by the model. Its pull and what it adds to χ².

</template>
<template #answer>

√1600 = 40; 80 ÷ 40 = +2.0; it adds 4.0.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# A Machine's Fit of the D⁰ **Peak**

<MachineCheck
  asked="Fit the D0 mass peak in D0_KPi.csv."
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="22 December 2026"
  ran="yes"
  hand="yield 20 993 ± 276; μ = 1864.472 ± 0.096 MeV/c²; σ = 7.645 ± 0.099 MeV/c² (45 bins, 1820–1910)"
  machine="μ = 1864.46 ± 0.10 MeV/c² in all three; yields 21 281 ± 275, 21 900 ± 460, 26 740 ± 980 (unbinned fits, about 1815–1914)"
/>

<!--
**Say:** the question as a student types it, with the file, in three new sessions. All three ran code, cut the range near the file's edges and fitted a background: a line or an exponential. The mass agrees with ours to 0.01. The yields differ by 5500: two of the fits gave the peak a second, wider Gaussian, and in one it reached 30 MeV/c², the limit the machine had set, and took background as signal. Those two are one model; run 3 is a smaller one.
**Say:** the answer comes with code and a plot. What is checked is on the next slide, and none of it needs the machine.
(~2.5 min)
-->

---
hideInToc: true
---

# The Three Runs Against the Fit by **Hand**

<div class="card card-primary pad-compact table-compact mt-md">

| Check | By hand | Run 1 | Run 2 | Run 3 |
|--|--|--|--|--|
| range (MeV/c²) | 1820–1910 | 1816–1912 | 1815–1912 | 1815–1914 |
| background | a line | a line | an exponential | an exponential |
| χ² for the degrees of freedom | 53.4 for 40 | 95 for 90 | 108.5 for 91 | 136.6 for 94 |
| mass against 1864.84 ± 0.04 | 3.5 below | 3.5 below | 3.6 below | 3.4 below |
| N<sub>sig</sub> | 20 993 ± 276 | 21 900 ± 460 | 26 740 ± 980 | 21 281 ± 275 |

</div>

<!--
**Say:** each check is one number that was on a slide today. χ² is near the degrees of freedom in three; run 3's 136.6 for 94 has a chance of 0.3%. The four agree on the mass, all about 3.5 standard errors below the world average: run 1 calls that agreement, runs 2 and 3 a possible calibration they did not check. The yield is where they part: it depends on the shape given to the peak's foot, which the cross-check of the second part measures. The same prompt written as a specification (range, bins, model, what to report) is on the lecture page; the seminar runs both.
(~1.5 min)
-->

---
hideInToc: true
---

# The Checks of the Machine's **Fit**

<MachineCheck part="check"
  verify="run 3's range and shapes fitted a second way, on 1 MeV/c² bins: 21 282 candidates against 21 281"
  validate="the range; the background's shape; χ² for the degrees of freedom; the mass against 1864.84 ± 0.04" />

<!--
**Say:** by kind: run 3 fitted its own range and shapes twice, 21 281 ± 275 without bins and 21 282 ± 269 on bins of 1 MeV/c²: the fit was done as written. The four masses agree to 0.01 although range and shapes differ; that tests the choices, so it is validation.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# How a Collaboration **Checks** a Result

The procedure is fixed before the result is seen, and people who did not produce it repeat it.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: demo
---

# Histograms of Background Only, Drawn **Again**

<BumpHunt src="p11_bumps" class="fig-fill mt-sm" />

<!--
**Do:** opening state: one simulated histogram of 45 bins with no peak, from the fitted line (1480 candidates per bin at 1821, 1348 at 1909), the bin with the largest excess marked with its z. Its largest z: 1.1. "new data" twice, reading the largest z aloud: 1.7, 2.1. Then "100 draws": some bin above 2 in 60 of 100, above 3 in 5.
**Say:** there is no signal in any of these. With 45 bins to look at, a bin two roots high is the normal case. Over 10 000 draws: 65.8% and 6.8%.
(~4 min)
-->

---
hideInToc: true
---

# The Chance That Some Bin of 45 Is Above **3**

<FormulaSteps steps="
  \text{one bin above 3:} \quad p = 0.00135
  \text{one bin not above:} \quad 1 − 0.00135 = 0.99865
  \text{all 45 not above:} \quad 0.99865^{45} = 0.941
  \text{at least one above:} \quad 1 − 0.941 = 0.059
" />

<div class="note-text mt-md">Look-elsewhere effect · local: one bin; global: any bin · above 2: 1 − 0.97725<sup>45</sup> = 0.64.</div>

<!--
**Say:** the tail area beyond z = 3 is 0.00135, the Gaussian's share more than three widths above its centre. Independent chances multiply. A local 3 in 45 bins is a 1-in-17 event, not 1 in 741. Twenty looks at a 5% chance give the same 0.64. The D⁰ window was one look: its mass was known before the file was opened.
**If asked:** the demo's 6.8% against 5.9%: counts are not exactly Gaussian, the upper tail is a little heavier.
(~3 min)
-->

---
hideInToc: true
---

# The 750 GeV Excess, December 2015 to August **2016**

<div class="card card-primary pad-compact table-compact mt-md">

| | ATLAS | CMS |
|--|--|--|
| local z | 3.9 | 3.4 |
| global z | 2.1 | 1.6 |
| collisions | 2015 | 2012 and 2015 |
| August 2016, four to five times the data | no excess | no excess |

</div>

<div class="note-text mt-md">Pairs of photons with a mass near 750 GeV · arXiv:1606.03833 · arXiv:1606.04093.</div>

<!--
**Say:** both experiments saw more photon pairs than expected near the same mass, and both gave the global number with the local one. With the 2016 data the excess disappeared.
**If asked:** the papers: JHEP 09 (2016) 001 (ATLAS), Phys. Rev. Lett. 117 (2016) 051802 (CMS). CMS went from 3.3 to 12.9 fb⁻¹ at 13 TeV (arXiv:1609.02507); ATLAS from 3.2 to 15.4 fb⁻¹ (ATLAS-CONF-2016-059), and saw no excess in 36.7 fb⁻¹ (arXiv:1707.04147). On 15 December 2015 the first showings gave local 3.6 (ATLAS) and 2.6 (CMS), as reported by Physics Today; the table's numbers are the published analyses.
(~2 min)
-->

---
hideInToc: true
---

# Local and Global **Significance**

<QuickCheck>
<template #task>

ATLAS, 2015: z = 3.9 local, 2.1 global. The tail areas, 1 in …; their ratio.

</template>
<template #answer>

1 in 20 800; 1 in 56. Ratio 371.

</template>
</QuickCheck>

<!--
**Say:** 20 800 ÷ 56 = 371: the search behaved like about 370 independent looks. For a small tail area, N looks multiply it by about N; so the ratio of the two counts the looks.
**If asked:** from 1 − (1 − p)^N, 375. CMS: 1 in 2970 and 1 in 18, about 165 looks.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Fitted Mass Under 120 Selections of **Rows**

<SelectionScan src="p11_selections" class="fig-fill mt-sm" />


<!--
**Ask:** in pairs, choose a cut on each column and read the fitted mass and its distance from the world average. Find a selection that agrees with 1864.84 within 2 standard errors.
**Do:** opening state, no cut: 1864.47 ± 0.10, 3.5 below. Take the pairs' choices; most land between 2 and 5.5 below ("closest so far" keeps the best). Only 6 of the 120 agree within 2, all with `TAU` > 0.0005 (`PT` > 4000, `IPCHI2` < 50, `TAU` > 0.0005: 1864.65 ± 0.15, 1.2 below). `PT` > 3500 alone: 1864.22 ± 0.11, 5.5 below. Then "all 120": masses 1864.22 to 1864.65, each ± 0.08 to 0.17.
**Say:** each cut can be defended afterwards. Read each mass with its own bar: 70 of the 120 lie within one of their own ± of the mass with no cut, 1864.47, and 116 within two. Against the world average the same 120 results stand between 5.5 and 1.2 standard errors below it. Who chooses the cuts after seeing this figure chooses which of the two is reported.
**If asked:** the lowest and the highest are 0.44 apart, with ± 0.11 and ± 0.15; the selections share rows, so this figure cannot say whether a cut moves the mass. Twenty groups of rows drawn by lot, which share none, are in For the Curious. (The 49 rows with `-100.0` in `TAU` are left out of all 120; with no cut that leaves 91 534 rows and 1864.474 ± 0.096.)
(~3.5 min)
-->

---
hideInToc: true
---

# What Is Fixed Before the Window Is **Opened**

<div class="card card-primary pad-compact table-compact mt-md">

| Fixed | Here |
|--|--|
| the rows | all, no cut |
| window and sidebands | 1841–1889; 1816–1836 and 1894–1914 MeV/c² |
| the model and its range | a Gaussian on a line, 1820–1910 MeV/c², bins of 2 MeV/c² |
| the checks and their pass marks | three, fixed with the room |

</div>

<div class="note-text mt-md">Blinding: the signal window stays covered until all four are written down and reviewed.</div>

<!--
**Say:** the choice of cuts on the last slide, and of when to stop adding rows, is taken away by writing it down first. LHC analyses that search for something new do this as a rule. Today's file was not blinded: its peak was on the fourth slide.
**If asked:** medicine does the same: a trial is registered with what it will measure before the first patient.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Review Chain of an LHC **Result**

<img class="fig fig-fill" src="/figures/viz_p11_review_chain.svg">

<div class="note-text">Analysis note: every selection, fit, check and number of a result, with its code.</div>

<!--
**Say:** read from the top. The reviewers are a few members who did not do the analysis. Once the method is accepted the window is opened; then every member may comment, and the journal's referees come last. From the first note to the paper: many months, often more than a year.
**If asked:** the rows are descriptions, not any collaboration's own names for its stages, and who allows the window to be opened differs between collaborations.
(~1.5 min)
-->

---
hideInToc: true
class: room
---

# Two Halves of the File, the Pass Marks Fixed **First**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Pass marks written**

Three, set by the room.

</div>

<div class="card card-primary pad-compact">

## **2. Both halves fitted**

Rows 1–45 791; 45 792–91 583. Then by `PT`.

</div>

<div class="card card-primary pad-compact">

## **3. Results shown**

Envelope opened.

</div>

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Shown so far: all rows | Not shown |
|--|--|
| N<sub>sig</sub> = 20 993 ± 276, μ = 1864.472 ± 0.096 MeV/c² | either half alone |

</div>

<div class="note-text mt-sm">Cross-check: one choice changed (here the rows).</div>

<!--
**Do:** hand the envelope, with its two cards, to a student before step 1. Suggested pass marks: the two yields within two standard errors of their difference; the two masses likewise; at least 40 of 45 pulls within ± 2 in each half. Write the room's choices as they say them; the envelope stays closed until all three are on the board. The same three are then written for halves split at the middle value of `PT`, the pair's momentum across the beam, 3048.9 MeV/c.
**Ask:** which mark does not carry over to the halves by `PT`? The yields: nothing makes D⁰ mesons as common at low `PT` as at high.
**Say:** a cross-check is the result repeated with one choice changed; here the rows. The same procedure on two sets of rows that share none: a split-half check. The sum of the two yields is known from the fit of all rows; how the halves differ is on no slide, and the marks are on the differences. The ± of a difference, the first half's yield against the second's (the masses likewise): the two ± added in squares, √(194² + 195²) = 275. A pull is (count − model) ÷ √count.
**If asked:** this is not blinding, the room has seen every row; blinding needs rows nobody has looked at, which the seminar's file is.
(~7 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# The Two Halves **Opened**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p11_halves_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p11_halves_2.svg">

<div v-click="1" class="note-text mt-sm">Yields 63 apart, ± 275: 0.2 standard errors · masses 0.08 apart, ± 0.19: 0.4.</div>

<!--
**Do:** the student opens the envelope and reads the first card; one click draws both fits. First half N<sub>sig</sub> = 10 532 ± 194, μ = 1864.51 ± 0.14, 45 of 45 pulls within ± 2; second half 10 469 ± 195, 1864.43 ± 0.14, 43 of 45. Each mark is read against the board; with the suggested marks all three pass.
**Say:** the three pass marks were on the board before either half's fit was shown. This split could hardly fail: the order of the rows has nothing to do with the mass.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# Two Halves Split at the Middle **PT**

<div class="card card-primary pad-compact table-compact mt-sm">

| | N<sub>sig</sub> | μ (MeV/c²) | σ (MeV/c²) | Pulls within ± 2 |
|--|--|--|--|--|
| low `PT` | 5699 ± 186 | 1864.82 ± 0.23 | 7.43 ± 0.24 | 43 of 45 |
| high `PT` | 15 327 ± 200 | 1864.32 ± 0.10 | 7.75 ± 0.10 | 43 of 45 |
| apart | not compared | 0.50 ± 0.25: 2.0 | 0.32 ± 0.26: 1.2 | |

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_pt_quarters.svg">

<div class="note-text mt-sm">Split at 3048.9 MeV/c. The top quarter's mass lies 0.63 below the world average.</div>

<!--
**Do:** the student reads the second card; the marks are read against the board: the masses stand at the edge of two standard errors, 0.50 ÷ 0.25 = 2.0.
**Say:** a split that can fail, because `PT` could matter to the mass. The fit of all rows already lies 3.5 standard errors below the world average; in quarters of `PT` the three lower ones agree with it, and the top one, which holds half of the D⁰, lies 0.63 below: 5.3 standard errors. So the world average is not in doubt; the offset belongs to this file, and most of it to the fastest pairs. The likely cause is the calibration of the momenta. Nothing in the file shows it, so it is written as open.
**If asked:** one wrong scale would move all four quarters by the same 0.37. Against each other the four give χ² = 7.6 for 3 degrees of freedom, a chance of 5.5%: neither equal nor clearly different. The top quarter against the other three is 2.7, and several splits were tried in preparing this slide, so that is a local number. (5.3 and 2.0 are from the unrounded fits, whose masses are 0.49 apart.)
(~2.5 min)
-->

---
hideInToc: true
class: demo
clicks: 1
---

# Cross-Check: Another Range, Bins or **Shape**

<PeakFit src="p11_peak" variants class="fig-fill mt-sm" />

<div v-click="1" class="note-text">The yields span 1685, six times ± 276 · the mass moves by 0.05, half its ±.</div>

<!--
**Ask:** before any press: which will move more against its own ±, the mass or the yield?
**Do:** press the four variants in turn, then click for the caption. N<sub>sig</sub> as fixed 20 993 ± 276; range 1830–1900: 20 653 ± 304, χ² 43.9 for 30; bins of 3 MeV/c²: 21 017 ± 277, 31.1 for 25; background a parabola: 19 898 ± 418, 43.3 for 39; peak of two Gaussians: 21 583 ± 358, 37.4 for 38. The mass: 1864.47, 1864.48, 1864.50, 1864.46, 1864.45.
**Say:** degrees of freedom are bins minus fitted numbers; a model that fits gives a χ² near them. Here the choice changed is the range, the bin width or a shape. The mass moves by half its ±, the yield by six times its ±: how much of the peak's foot is called background depends on the shapes. That span is a systematic uncertainty of the method: 21 000 ± 280 (stat) ± 900 (method).
**If asked:** ± 900 is about half the span from 19 898 to 21 735, the count's yield included.
(~3.5 min)
-->

---
hideInToc: true
class: fill
---

# Two Results Corrected After **Publication**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_corrected.svg">

<div class="card card-primary pad-compact table-compact mt-sm">

| | First | Corrected |
|--|--|--|
| LHCb, R<sub>K</sub>, the same 9 fb⁻¹ | 2021: 0.846 (+0.044, −0.041), 3.1 from 1 | 2022: 0.949 (+0.048, −0.047) |
| OPERA, neutrinos CERN to Gran Sasso, 730 km | 2011: 60.7 ± 6.9 ± 7.4 ns early | 2012: 6.5 ± 7.4 (+8.3, −8.0) ns |

</div>

<div class="note-text mt-sm">R<sub>K</sub>: hadrons taken for electrons, shifts 0.064 + 0.038 · OPERA: a fibre connector of the master clock.</div>

<!--
**Say:** R<sub>K</sub> is the rate of one B-meson decay with two muons divided by the same with two electrons; the Standard Model gives 1.00 ± 0.01. LHCb, my own collaboration, published 0.846 in 2021, 3.1 standard deviations below 1. In 2022 the same data were analysed again with stricter electron identification and with the remaining hadrons that look like electrons put into the fit: 0.949, about one standard deviation from 1. The two shifts, 0.064 and 0.038, add to 0.102 of the whole change of 0.103. The ± of 2021 did not contain them: a background that was not in the model is not in the ±.
**Say:** OPERA timed neutrinos over 730 km and found them 60.7 ns early. They made it public with a request for checks; in 2012 they found a badly connected optical fibre of the clock and an oscillator fault, and the final value is 6.5 ns, consistent with zero.
**If asked:** the 2022 papers: Phys. Rev. Lett. 131 (2023) 051803 and Phys. Rev. D 108 (2023) 032002; the statistical part of the 2021–2022 difference alone scatters by 0.033. ICARUS, in the same hall, measured 7 neutrinos arriving with the speed of light (arXiv:1203.3433).
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Closure Test: a Generated Peak of Known **Yield**

<div class="note-text">Planted: 20 000 in each of 200 samples. Within one ± of it: 139 (one width), 31 (two widths).</div>

<ClosureTest src="p11_closure" :planted="20000" peak="one" class="fig-fill mt-sm" />

<!--
**Do:** opening state, planted peak "one width": one simulated histogram, 20 000 signal candidates from a Gaussian at 1864.47, width 7.65, on the fitted line; its fit drawn; found 19 809 ± 273. "200 samples": mean 20 001, scatter 259, 139 of 200 within one ± of 20 000. Planted peak "two widths" (5.1 and 8.9, a quarter and three quarters of the yield): found 19 254 ± 272; "200 samples": mean 19 442, scatter 276, 31 of 200 within one ±. Back to "one width", fit "Gaussian only": 97 772 ± 572; "200 samples": mean 98 125, none within one ±.
**Say:** the same code on data where the answer is known. With a peak drawn from the fit's own model the planted yield comes back within its ± about two times in three, as a ± should: the code is right. The file's peak has a wider foot, which a Gaussian of two widths describes better. Planted so, the same fit returns 2.8% too few: it gives part of the foot to the line. That test fails, and it measures by how much.
**Say:** without a background the procedure returns 98 000 where 20 000 were planted. The real file cannot show either mistake by itself, because its true yield is not known.
**If asked:** 139 of 200 is 70%; 68% is expected. The first sample's −191 ÷ 273 = −0.7. A fit of the expected counts, with no scatter, finds 19 448.
(~5 min)
-->

---
hideInToc: true
---

# The Yield Corrected by the Closure **Test**

<QuickCheck>
<template #task>

Two widths: 20 000 planted, 19 442 found on average. The file's 20 993, corrected.

</template>
<template #answer>

19 442 ÷ 20 000 = 0.972; 20 993 ÷ 0.972 ≈ 21 600.

</template>
</QuickCheck>

<!--
**Say:** about 600 more. The correction is only as good as the two widths, and those come from a fit of this file (21 583 candidates), so it is no second measurement.
(~1.5 min)
-->

---
hideInToc: true
---

# Independent Analysis: a Second Person's **Code**

<div class="card card-primary pad-compact table-compact mt-md">

| Analysis | Method | N<sub>sig</sub> |
|--|--|--|
| A | the fit | 20 993 ± 276 |
| B | count and subtract | 21 735 ± 308 |
| difference | the same rows | 742 |
| of it, the peak's two widths | the closure test | about 600 |

</div>

<div class="note-text mt-md">The same rows, so the 742 is the two methods, not scatter · the ± of a counted yield: For the Curious.</div>

<!--
**Say:** a reader of A's code can find a mistake in A's code. What A's method leaves out shows only when a second method is run. Here B counts the peak's wide foot as signal and A's single Gaussian does not; the closure test puts that at about 600 of the 742, and some 140 are left. The quoted ± 900 (method) stays: the shape given to the background moves the yield as well, down to 19 898 with a parabola.
**If asked:** on the two-width peak, count and subtract keeps 99.4%.
**Say:** ATLAS and CMS go further: two detectors, two teams, two sets of collisions.
(~2.5 min)
-->

---
hideInToc: true
class: cern
---

# The Higgs Boson, 4 July **2012**

<div class="card card-primary pad-compact table-compact mt-md">

| | ATLAS | CMS |
|--|--|--|
| significance z | 5.9 | 5.0 (local) |
| mass | 126.0 GeV | 125.3 GeV |
| detector, team, review | its own | its own |

</div>

<div class="note-text mt-md">Announced the same day · home.cern/science/physics/higgs-boson · arXiv:1207.7214 · arXiv:1207.7235</div>

<!--
**Say:** each experiment had its own analyses and its own review; each alone reached about 5. Two independent results are what "observed" rests on. ATLAS gives its 5.9 also as a tail area: 1.7 × 10⁻⁹. The numbers are those of the two papers of that summer, Phys. Lett. B 716, pages 1 and 30.
**If asked:** the masses carry ± 0.4 ± 0.4 GeV (ATLAS) and ± 0.4 ± 0.5 GeV (CMS), statistical and systematic.
(~2.5 min)
-->

---
hideInToc: true
---

# When a Bump Is a **Signal**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| 100 candidates | 57 against 40.8 ± 7.0: z = 1.7, tail area 0.044 |
| one window | the D⁰ mass was known before the file was opened |
| all 91 583 | 55 112 against 33 377 ± 200: z = 80 |
| N<sub>sig</sub> | 21 000 ± 280 (stat) ± 900 (method) |
| *m* | 1864.472 ± 0.096 MeV/c² (stat), 0.37 below the world average |

</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| closure test | 20 000 planted: 20 001 found on average; 19 442 with two widths |
| second analysis | 21 735 ± 308 against 20 993 ± 276 |

</div>

<!--
**Say:** the opening's two numbers, with what the lecture added: a tail area, the looks counted (here one), a procedure and its pass marks fixed first, a known answer returned or missed by a measured amount, a second method.
**Say:** a test with a known answer and a second analysis are what a project needs built in, and one command can rebuild a result and run its tests.
**Say:** by kind: the closure test with one width verifies the fit, a known answer returned; with two widths it measures what the model leaves out, which is validation, as are the cross-checks, the second method and the world average. The rows, the model and the pass marks are fixed before either kind is run.
(~2.5 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Background | count a yield with sidebands; turn an excess into a significance, the background's ± included, and a tail area; read a fit of a peak on a line by its pulls; compare a fitted mass with a reference |
| Checks | count the looks behind a significance; fix a procedure and its pass marks before the result is seen; run a cross-check, a closure test and a second analysis; tell a local significance from a global one |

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

# The ± of the **Yield**

<FormulaSteps steps="
  57 \pm \sqrt{57} = 57 \pm 7.5
  N_{\text{bkg}} = 40.8 \pm 7.0
  \sqrt{7.5^2 + 7.0^2} = \sqrt{57 + 49.0} = 10.3
  N_{\text{sig}} = 16 \pm 10
" />

<div class="note-text mt-md">Here the signal is real, so the window's own count, 57, sets the first part. Checked: the 915 blocks' yields scatter by 10.4. All rows: 21 735 ± 308.</div>

---
hideInToc: true
---

# 57 Against 40.8 with the Background Known **Exactly**

<div class="card card-primary pad-compact table-compact mt-md">

| N<sub>bkg</sub> | From the Gaussian | From the counts themselves |
|--|--|--|
| known exactly | z = 2.5, tail area 0.0056 | 2.35, 0.0095 |
| from the 34 sideband rows | z = 1.7, tail area 0.044 | 1.45, 0.074 |

</div>

<div class="note-text mt-md">Exactly known: from a simulation so large that its own ± does not count. Last value: of 91 rows, each in the window with chance 48 ÷ 88, 57 or more.</div>

<!--
**Say:** z = N<sub>sig</sub> ÷ √N<sub>bkg</sub> belongs to a background known exactly. For a few dozen counts the Gaussian is itself an approximation, and its tail is a little too small.
-->

---
hideInToc: true
---

# Background Only, Given z of 3 or **More**

<div class="card card-primary pad-compact table-compact mt-sm">

| 100 000 windows, 1 in 100 with a peak | Windows | z ≥ 3 |
|--|--|--|
| a peak in the window | 1000 | 386 |
| background only | 99 000 | 1298 |

</div>

<FormulaSteps steps="
  P(\text{background only} | z \ge 3) = \frac{1298}{386 + 1298}
  = 0.77
" />

<div class="note-text mt-sm">P(A | B): the share of A among the cases with B.</div>

<!--
**Say:** the tail area is the share of empty windows with z of 3 or more. The question asked of a result runs the other way: of the windows with z of 3 or more, how many are empty? That depends on how rare a peak is.
-->

---
hideInToc: true
---

# Empty Windows at z ≥ 3: Measured and **Gaussian**

<div class="card card-primary pad-compact table-compact mt-md">

| P(background only, given z ≥ 3) | a peak in 1 of 100 windows | 1 of 1000 |
|--|--|--|
| empty windows at z ≥ 3 measured: 4 of 305 | 0.77 | 0.97 |
| from the Gaussian: 0.00135 | 0.26 | 0.78 |

</div>

<div class="note-text mt-md">A peak as in this file: 353 of 915 blocks of 100 rows at 3 or more.</div>

<!--
**Say:** the tail area is itself a model. The 305 empty windows of this file measure it: 4 of 305, 1.3%, with ± 0.7% of its own, ten times the Gaussian's 0.135%.
**If asked:** from the counts' own distribution the share is 0.8% at 22 expected and 0.6% at 36.
-->

---
hideInToc: true
---

# The Peak's Top from the **Yield**

<FormulaSteps steps="
  \text{top} = \frac{N_{\text{sig}} \times \text{bin width}}{\sigma \times \sqrt{2 \pi}}
  = \frac{20\,993 \times 2 \, \text{MeV/c²}}{7.645 \, \text{MeV/c²} \times 2.507}
  = 2191 \quad \text{candidates per bin}
" />

<div class="note-text mt-md">The area of a Gaussian is its top × its width × √(2π). Checked: its values in the 45 bins add up to 20 993.</div>

---
hideInToc: true
class: demo
---

# Gradient Descent on the D⁰ **Peak**

<PeakValley src="p11_peak" class="fig-fill mt-sm" />

<!--
**Do:** opening state: the start (1855, 12), 0 steps, η = 0.001. Steps 0, 1, 2, 3, 10: χ² 11 589, 8219, 5502, 3498, 144; 100: 53.36. Start (1830, 12) and 500 steps: the Gaussian shrinks to a needle between the bins, χ² ends at 10 453, the line alone. The height is χ² on a logarithmic scale; the other three parameters are held at their best values.
-->

---
hideInToc: true
class: fill
---

# A Peak of Two **Gaussians**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_two_gauss.svg">

---
hideInToc: true
---

# One Gaussian Against **Two**

<div class="card card-primary pad-compact table-compact mt-md">

| | One Gaussian | Two Gaussians |
|--|--|--|
| width (MeV/c²) | 7.645 | 5.1 (24%), 8.9 (76%) |
| χ² | 53.4 for 40 | 37.4 for 38 |
| N<sub>sig</sub> | 20 993 ± 276 | 21 583 ± 358 |

</div>

---
hideInToc: true
---

# The Mass of a Pair from Two **Momenta**

<FormulaSteps steps="
  m^2 = (E_K + E_\pi)^2 − (p_K + p_\pi)^2
  \text{D⁰ at rest: the two momenta opposite,} \; 861.06 \, \text{MeV/c each}
  E_K = 992.54, \quad E_\pi = 872.30 \, \text{MeV}
  m = 992.54 + 872.30 = 1864.84 \, \text{MeV/c²}
" />

<div class="note-text mt-md">A typed example: the file holds no momenta. Units with c = 1; each energy from its momentum and mass: K 493.677, π 139.570 MeV/c².</div>

---
hideInToc: true
class: fill
---

# Twenty Groups Drawn by **Lot**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_groups20.svg">

<div class="note-text mt-sm">20 groups that share no rows: masses 1863.42 to 1865.33 MeV/c², each ± 0.39 to 0.47 · one group 2.6 of its ± below the fit of all rows, two beyond 1.96.</div>

---
hideInToc: true
---

# The Width of the Peak Is the Detector's **Resolution**

<div class="card card-primary pad-compact table-compact mt-md">

| | MeV/c² |
|--|--|
| fitted width σ | 7.645 ± 0.099, 0.41% of the mass |
| the D⁰'s own width, from its lifetime of 0.410 ps | 1.6 × 10⁻⁹ |

</div>

<div class="note-text mt-md">Resolution: the width of the peak a detector gives to one true mass. A narrower peak on the same background makes the same yield stand out more.</div>

---
hideInToc: true
class: fill
---

# Significance While the First 300 Candidates Are **Added**

<img class="fig fig-fill mt-sm" src="/figures/viz_p11_stopping.svg">

<div class="note-text mt-sm">Stopping at the first 3: row 50, z = 3.1. At 100 rows, 1.7; at 200 rows, 3.7. The number of rows is fixed before the first look.</div>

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
  question="A window holds 400 candidates; sidebands of the same total width hold 300. The background expected in the window and the yield?"
  :options="['360 and 40', '300 and 100', '300 and 700', '150 and 250']"
  :correct="1"
  explanation="Sidebands of the same width predict 300 in the window; 400 − 300 = 100."
/>

---
hideInToc: true
---

<MCQ
  question="The same counts: the significance, the sidebands' own ± included?"
  :options="['5.8', '10', '4.1', '1.7']"
  :correct="2"
  explanation="100 ÷ √(300 + 300) = 100 ÷ 24.5 = 4.1. Leaving out the ± of the 300 expected gives 5.8."
/>

---
hideInToc: true
---

<MCQ
  question="The tail area beyond z = 3?"
  :options="['0.05', '0.003', '2.9 × 10⁻⁷', '0.0013']"
  :correct="3"
  explanation="(1 − 0.9973) ÷ 2 = 0.00135: one tail only."
/>

---
hideInToc: true
---

<MCQ
  question="100 bins with no signal: the chance that at least one is above z = 3?"
  :options="['0.0013', '0.13', '0.5', '0.87']"
  :correct="1"
  explanation="1 − 0.99865¹⁰⁰ = 1 − 0.874 = 0.13."
/>

---
hideInToc: true
---

<MCQ
  question="A fit of 45 bins with 3 parameters gives χ² = 4368. It says:"
  :options="['the model does not describe the data', 'the error bars are too long', 'the yield is large', 'the fit has converged']"
  :correct="0"
  explanation="42 degrees of freedom: a model that fits gives χ² near 42; 4368 is a hundred times that."
/>

---
hideInToc: true
---

<MCQ
  question="A closure test is:"
  :options="['a second person’s fit of the same file', 'a fit over another range', 'the fit run on generated data with a known yield', 'a review of the code']"
  :correct="2"
  explanation="The same procedure on data whose answer is known: does it return the planted yield within its ±?"
/>
