<!--
Parked slides from slides/08_Data_Quality_and_Uncertainty.md, taken out on 2026-12-14.

The course review of 13-14 December 2026 found the answer of the lecture said
four times at the end. The answer stays on 'The ± That Belongs to 7.16' and in
the Recap table; the five-step chain, the README section and the checklist
left the deck. This file is not in decks.json: it is not built, not gated and
not deployed. A comment before each slide says where it stood. To restore one,
move it back into the lecture file.
-->

<!-- Parked 2026-12-14 from Lecture 8, after slide 'Which ± Belongs to 7.16?' and before the Recap: the answer in five steps, the README section and the checklist repeated the answer and the Recap -->
---
hideInToc: true
---

# How Sure Is 7.16? **Answered**

<div class="stack-tight mt-sm">

<div class="card card-primary card-glass pad-compact">

1\. **Valid rows:** 120 hours of −999 left out and counted; read as numbers they give 5.78 instead of 7.16

</div>

<div class="card card-primary card-glass pad-compact">

2\. **The hours:** two peaks, s = 8.85 °C, not Gaussian: 62.6 % within ± s

</div>

<div class="card card-primary card-glass pad-compact">

3\. **If independent:** s/√N = 8.85 / 295.9 = 0.030 °C

</div>

<div class="card card-primary card-glass pad-compact">

4\. **Not independent:** P(frost | frost the hour before) = 0.956; r of neighbouring hours 0.996

</div>

<div class="card card-primary card-glass pad-compact">

5\. **Ten yearly means:** s = 0.70 °C, 0.70 / √10 = 0.22: **7.16 ± 0.22 °C**

</div>

</div>

<!--
**Say:** the chain of the lecture in five numbers. Each step needs the one before: no ± before the rows are valid, no s/√N before independence is checked.
(~2 min)
-->

---
hideInToc: true
---

# The Answer in the **README**

<div class="card card-primary card-glass pad-compact mt-sm">

## **`README.md`, the section “How sure is the mean”**

```text
7.16 ± 0.22 °C: the standard error of the ten yearly means, which
scatter by 0.70 °C. The hours are not independent, so
8.85 / √87 552 = 0.030 °C is too small. Left out: 120 hours of
-999, 22 to 26 July 2019. `scripts/how_sure.py` computes it.
```

</div>

<div class="note-text mt-md">The number, its ±, how the ± was found, and what was left out: a reader can check each.</div>

<!--
**Say:** four lines that answer the question of the lecture for anyone who opens the project.
(~1 min)
-->

---
hideInToc: true
---

# A **Checklist** for a Mean

<div class="stack-tight mt-sm">

<div class="card card-primary card-glass pad-compact">

Is every **missing mark** declared, counted and left out, with the count in the README?

</div>

<div class="card card-primary card-glass pad-compact">

Is the **distribution** drawn: one peak or two, long tails or none?

</div>

<div class="card card-primary card-glass pad-compact">

Are the values **independent**, or does each repeat its neighbour?

</div>

<div class="card card-primary card-glass pad-compact">

Does the **±** come from independent values: years, not hours?

</div>

<div class="card card-primary card-glass pad-compact">

Is the result written as **value ± standard error**, with how the ± was found?

</div>

</div>

<!--
**Say:** five questions for any mean in the project report. A "no" means the number is not finished.
(~1 min)
-->

