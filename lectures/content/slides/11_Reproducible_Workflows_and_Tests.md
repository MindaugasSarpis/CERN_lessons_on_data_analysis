---
layout: cover
title: "Reproducible Workflows and Tests"
aims: [reproducibility, automation]
python:
  prelude: |
    # years 1970-2025 and both series on the baseline 1961-1990 (results/anomalies.csv, 4 decimals)
    years = list(range(1970, 2026))
    gistemp = [-0.0697, -0.1797, -0.0897, 0.0603, -0.1697, -0.1097, -0.1997, 0.0803, -0.0297, 0.0603,
               0.1603, 0.2203, 0.0403, 0.2103, 0.0603, 0.0203, 0.0803, 0.2203, 0.2903, 0.1703,
               0.3503, 0.3103, 0.1203, 0.1303, 0.2103, 0.3503, 0.2303, 0.3703, 0.5103, 0.2803,
               0.2903, 0.4403, 0.5303, 0.5203, 0.4403, 0.5803, 0.5403, 0.5703, 0.4503, 0.5603,
               0.6303, 0.5103, 0.5503, 0.5803, 0.6503, 0.8003, 0.9103, 0.8203, 0.7503, 0.8803,
               0.9103, 0.7503, 0.7903, 1.0703, 1.1803, 1.0903]
    hadcrut5 = [-0.0974, -0.2154, -0.1004, 0.0426, -0.1764, -0.1128, -0.2169, 0.0996, -0.0001, 0.084,
                0.1881, 0.2427, 0.0264, 0.2161, 0.0417, 0.0437, 0.0901, 0.2365, 0.2765, 0.1744,
                0.3548, 0.3345, 0.1211, 0.1625, 0.2288, 0.3724, 0.273, 0.4172, 0.5743, 0.3201,
                0.3276, 0.4854, 0.5388, 0.5405, 0.4643, 0.6034, 0.5687, 0.5879, 0.4617, 0.5921,
                0.6766, 0.5345, 0.574, 0.6211, 0.6704, 0.8208, 0.9278, 0.84, 0.7564, 0.8909,
                0.9192, 0.7699, 0.8041, 1.1115, 1.1795, 1.0652]

    def mean(values):
        return sum(values) / len(values)

    def trend(years, values):
        """The slope of the least-squares line, in °C per decade (scripts/trend.py)."""
        n = len(years)
        x_mean = sum(years) / n
        y_mean = sum(values) / n
        sxy = sum((x - x_mean) * (y - y_mean) for x, y in zip(years, values))
        sxx = sum((x - x_mean) ** 2 for x in years)
        return 10 * sxy / sxx
---

<!--
**Before the lecture:** half-sheets A and B for slide 7; the folder `two-teams` for slides 19 and 43 (lecture page, "For the lecturer").
**If late, skip in this order:** slide 11, slide 38 (saves 3.5 min).
**Ask:** who has opened a script of their own from a year ago and could not make it run? A show of hands; no answer needed.
**Say:** today's subject is the folder behind a number: its steps, its tests, its environment.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# An article about computational science in a scientific publication is not the scholarship itself, it is merely **advertising** of the scholarship.

Jonathan Buckheit and David Donoho, *WaveLab and Reproducible Research* (1995), after Jon Claerbout

<!--
**Say:** the paper shows the number; the scholarship is the data, the code and the steps that made it. Today we keep those, so that another person gets the same number.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: GISTEMP v4, from **NASA**

<DataCard id="gistemp-v4" deck="p12" />

<div class="note-text mt-sm">An <strong>anomaly</strong> is a temperature minus the mean of a reference period, here 1951–1980.</div>

<!--
**Say:** two teams, each with its own method and code, answer one question: how much warmer the Earth's surface is than it was. Today several scripts are put in a chain that one command runs. A second team, working alone, checks the first. The first team: NASA's Goddard Institute.
**Do:** point at the last row of the card: `***` in December and the year of 2026.
**If asked:** `D-N` is the mean of December to November, `DJF` of December to February. GISTEMP starts in 1880. The link opens the data set's page; the file's own address is on the lecture page. GISTEMP's page states no licence; it asks to be cited with the date of access, with Lenssen et al. (2024).
(~2 min)
-->

---
hideInToc: true
---

# The Data: HadCRUT5, from the **Met Office**

<DataCard id="hadcrut5-monthly" deck="p12" />

<div class="note-text mt-sm">Its anomalies are counted from another reference period, 1961–1990.</div>

<!--
**Say:** the second team: the Met Office Hadley Centre with the University of East Anglia, its own thermometer records and code. Its zero is the mean of 1961–1990, not 1951–1980.
**If asked:** HadCRUT5 starts in 1850. Open Government Licence v3.
(~1.5 min)
-->

---
hideInToc: true
---

# The Two Trends and Their **Difference**

<div class="card card-primary pad-compact mt-md">

## **results/trends.txt**

```text
GISTEMP 1970-2025
  trend +0.2021 ± 0.0087 °C per decade
  ...
HadCRUT5 1970-2025
  trend +0.2067 ± 0.0086 °C per decade
  ...
difference 0.0046 °C per decade
```

</div>

<div class="note-text mt-sm">One command rebuilds this file from the two downloads.</div>

<!--
**Ask:** what must another person have to get this line on their own laptop? Leave it open.
**Say:** a trend is the slope of a line through the yearly values: the rise in ten years. The two teams differ by 0.0046 °C per decade, 2% of the trend.
**Ask:** which number in the file has no ±? The difference. Leave that open too.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# A Chain of **Files**

Each result is written by a script from the files before it.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: room
---

# The Mean of July–December 2026 by Two Written **Procedures**

<div class="note-text mt-sm">The left half uses procedure A, the right half B, for three minutes.</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Jul | Aug | Sep | Oct | Nov | Dec |
|--|--|--|--|--|--|
| 1.24 | 1.44 | 1.39 | 1.54 | 1.72 | `***` |

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| Half | Procedure | Expected |
|--|--|--|
| Left: A | Add the six values. Divide by 6. | <span v-click="1">7.33 ÷ 6 = 1.22, or no answer</span> |
| Right: B | Add the values that are numbers. Divide by how many you added. | <span v-click="1">7.33 ÷ 5 = 1.47</span> |

</div>

<!--
**Props:** half-sheets, one per pair, procedure A and procedure B (lecture page, "For the lecturer").
**Do:** hand out the half-sheets: left half A, right half B; three minutes, then each pair calls out its mean; write every number on the board, then click.
**Say:** the table is NASA's own row for 2026; `***` stands for a month not yet published. Procedure A does not say what to do with it, so the room gave more than one answer.
**Ask:** which sentence would you add to A? What to do with `***`, for example: leave the month out and divide by the five months given, 1.47.
(~6 min)
-->

---
hideInToc: true
---

# The Procedure Written as a **Script**

```py {monaco-run} {autorun:false}
row = ["1.24", "1.44", "1.39", "1.54", "1.72", "***"]
total, n = 0, 0
for text in row:
    if text != "***":
        total = total + float(text)
        n = n + 1
print(n, round(total / n, 2))   # 5 1.47
```

<div class="note-text mt-md">Without the <code>if</code>, the script stops with <code>ValueError: could not convert string to float: '***'</code>.</div>

<!--
**Do:** press ▶.
**Say:** a script is a procedure with nothing left open: it either says what happens to the mark or stops with an error message. NASA's own file writes `***` for the year 2026, too.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Analysis as a Chain of **Files**

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_chain.svg">

<div class="note-text mt-sm">In a <strong>workflow</strong>, each file is made from the ones before it by one step.</div>

<!--
**Say:** `data/raw/` is never edited. The opening line came out of five steps. Each reads files and writes one; nothing is typed by hand in between. Everything in `results/` is written by a script.
**Ask:** if someone sends you only "0.0046", what would you need to check it? The raw files with their date, the scripts, and their order.
(~2 min)
-->

---
hideInToc: true
---

# The Two Downloads and Their **Checksums**

<div class="card card-primary pad-compact table-compact mt-sm">

| | GISTEMP | HadCRUT5 |
|--|--|--|
| Downloaded | 17 December 2026 | 17 December 2026 |
| Bytes | 12 890 | 89 673 |
| sha256, first 16 digits | `013cf13e48b738c7` | `0374543a368f896c` |

</div>

<div class="note-text mt-sm">A <strong>checksum</strong> is one number computed from every byte of a file.</div>

<!--
**Say:** sha256 is the rule that computes it: 64 hexadecimal digits, which two different files practically never share. The README records each checksum with the date. A download is the one step the chain cannot repeat: both files grow every month, and the same address serves another file. So the two raw files are kept, never edited, with the day they were fetched.
**If asked:** the download is one line, `curl -L -o data/raw/gistemp.csv https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv`. The version in an address names the method, not the month: HadCRUT 5.2.0.0 ends in September 2026, GISTEMP (v4) in November.
**If asked:** how rare is a shared sha256? 64 hexadecimal digits are 256 bits, 2²⁵⁶ = 1.2 × 10⁷⁷ values. A billion files make 5 × 10¹⁷ pairs, so the chance that any two agree is about 4 × 10⁻⁶⁰.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Byte Sum Before and After One Digit **Changes**

<TextBytes mode="sum" src="p12_row" checksum-label="checksum: last byte of the sum" instruction="Change the last digit; read the sum and its last byte." class="fig-fill mt-sm" />

<div class="note-text mt-sm">The last byte is the remainder after dividing by 256.</div>

<!--
**Skip if late.**
**Do:** opening state, the row of December 2024: sum 1865 = 7 × 256 + 73, checksum 73.
**Do:** press "1884487 → 1884488": checksum 74.
**Say:** a sum of bytes is a checksum one can do by hand; sha256 does the same job with 64 hexadecimal digits (`0374543a368f896c…` for the HadCRUT5 file) and is the one used, because two different files practically never share it. Two files with the same sha256 are taken as equal.
(~1.5 min)
-->

---
hideInToc: true
---

# The Yearly Tables and the Rows They **Drop**

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ python scripts/yearly_gistemp.py
147 rows read, 146 years kept, 1 dropped (2026: ***)
$ python scripts/yearly_hadcrut.py
177 years read, 176 kept, 1 dropped (2026: 9 months)
```

</div>

<div class="note-text mt-md">HadCRUT5's own annual file gives 1.13 °C for 2026, from nine months, unmarked.</div>

<!--
**Say:** `yearly_gistemp.py` reads `data/raw/gistemp.csv` from line 2, keeps `Year` and `J-D`, drops a row with `***`; `yearly_hadcrut.py` reads 2121 months and keeps a year only with all 12. Every step prints what it kept and what it dropped, with the reason. The two files mark an unfinished year in two ways: one with `***`, one not at all.
(~2 min)
-->

---
hideInToc: true
---

# The Years in Both **Tables**

<QuickCheck>
<template #task>

One table holds 1880–2025, the other 1850–2025. Which years are in both?

</template>
<template #answer>

1880–2025: 146 years.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# Two Reference Periods in the GISTEMP **Series**

<div v-click class="note-text">The <strong>baseline</strong> is the mean over a reference period.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_baseline.svg">

<!--
**Do:** click: the definition.
**Say:** zero on this axis is not 0 °C; it is the average of thirty chosen years. NASA chose 1951–1980. The Met Office chose 1961–1990, which were 0.10 °C warmer on NASA's scale, so the same year gets a smaller number from them.
**If asked:** GISTEMP's FAQ: "trends do not depend on the choice of the base period".
(~2.5 min)
-->

---
hideInToc: true
---

# Moving a Series to the Baseline 1961–**1990**

<div class="grid-main gap-md mt-sm">

<div class="card card-primary pad-compact">

## **GISTEMP**

<FormulaSteps steps="
  \text{baseline} = \frac{\text{sum of the 30 values}}{30}
  = \frac{2.99}{30}
  = 0.0997 °C
  \text{2024} = 1.28 − 0.0997
  = 1.18 °C
" />

</div>

<div class="card card-primary pad-compact table-compact">

## **HadCRUT5**

| | °C |
|--|--|
| baseline | 0.0080 |
| 2024 on 1961–1990 | 1.187 − 0.0080 = 1.179 |

</div>

</div>

<div class="note-text mt-sm">The mean is the sum of the values divided by their number, here 30.</div>

<!--
**Say:** one subtraction per year, the same number for every year of a series. Each series loses its own mean over 1961–1990, so both are then measured from the same thirty years.
**Ask:** what is GISTEMP's mean over 1961–1990 after the move? Zero.
**If asked:** HadCRUT5's mean over its own reference period is 0.008 °C and not 0 (GISTEMP's: 0.0003): each team sets its zero month by month and place by place, so the yearly global mean over the period does not come out at exactly 0.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Two Series on Their Own Baselines and on 1961–**1990**

<div class="note-text">On average the two differ by 0.083 °C before the move and 0.009 °C after.</div>

<TwoTeams src="p12_two_teams" mode="series" :year="2024" sync-id="series" class="fig-fill mt-sm" />

<!--
**Ask:** before the press: will the trend of GISTEMP change? No: +0.2021 in both states.
**Do:** opening state "own baselines": GISTEMP above by 0.083 °C on average.
**Do:** press "both on 1961–1990": the lines fall on each other, 2024 at 1.18 and 1.18.
**If asked:** the readout shows 0.100 and 0.008 subtracted; the mean difference is then 0.009 °C; the trends read +0.2021 and +0.2067 in both states.
**Say:** moving a baseline shifts a whole line up or down; it cannot tilt it.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Trend: the Slope of a Line Through 1970–**2025**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p12_two_teams_trend.svg">

<div>

<div class="card card-primary pad-compact table-compact">

| °C per decade | trend |
|--|--|
| GISTEMP | +0.2021 ± 0.0087 |
| HadCRUT5 | +0.2067 ± 0.0086 |

</div>

<div class="note-text mt-sm">The line minimises the squared misses. Its ± comes from their scatter, 0.105 °C.</div>

</div>

</div>

<!--
**Say:** the ± is one standard error; it comes from the scatter of the points about the line, 0.105 °C. A miss is a point minus the line; the fit picks the slope that makes the squared misses add up to the least. GISTEMP's line rises 0.2021 °C per decade for 5.5 decades: 1.11 °C from 1970 to 2025. Its largest misses: 2024, 0.26 °C above; 1993, 0.16 °C below. `trend.py` computes the slope and writes the text file; `plot.py` draws this figure from the table and that file.
**If asked:** neighbouring years are not independent, so the published uncertainty of such a trend is larger than 0.0087. 1992 and 1993 followed the eruption of Pinatubo in June 1991, about 0.5 °C cooler (USGS).
**If asked:** how much larger? A year's miss and the next year's correlate with r = 0.29 for GISTEMP; the rule in For the Curious turns ± 0.0087 into ± 0.012. HadCRUT5: r = 0.20, ± 0.0086 becomes ± 0.011.
**If asked:** the scatter is √(sum of the squared misses ÷ (56 − 2)) = √(0.599 ÷ 54) = 0.105 °C; the 2 stands for the two fitted numbers, slope and constant.
(~2.5 min)
-->

---
hideInToc: true
---

# A Script for the Chain: **rebuild.sh**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **rebuild.sh**

```bash
set -e
mkdir -p results
python scripts/yearly_gistemp.py
python scripts/yearly_hadcrut.py
python scripts/baseline.py
python scripts/trend.py
python scripts/plot.py
python scripts/test_trend.py
```

</div>

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ bash rebuild.sh
...
baseline: 146 years on 1961-1990, ...
trend: +0.2021 and +0.2067 °C per decade, ...
plot: results/two_teams.svg
7 tests passed
```

</div>

</div>

<div class="note-text mt-sm">With <code>set -e</code>, a step whose exit status is not 0 (success) stops the rest.</div>

<!--
**Say:** the five steps in their order, then the tests, in one file. Anyone with the folder types one line. Without `set -e` a failed step would let the next one read an old file.
**If asked:** the last line checks the results and stops the rebuild if a check fails.
(~2 min)
-->

---
hideInToc: true
class: live
---

# Delete the Results, Rebuild, **Compare**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ shasum -a 256 results/trends.txt results/anomalies.csv
63f5d02d56033f9f…  results/trends.txt
b78354819c20b611…  results/anomalies.csv
```
```text
$ rm -r results
$ ls
README.md  data  environment.yml  rebuild.sh  scripts
$ bash rebuild.sh
...
7 tests passed
```
```text
$ shasum -a 256 results/trends.txt results/anomalies.csv
63f5d02d56033f9f…  results/trends.txt
b78354819c20b611…  results/anomalies.csv
```
````

</div>

<div class="note-text mt-md">The scripts write all of <code>results/</code>, so it can be deleted and written again.</div>

<!--
**Prepared:** the folder `two-teams`, its chain run once (lecture page, "For the lecturer").
**Live:** in `two-teams`, the terminal at 18 pt: the two checksums, `rm -r results`, `bash rebuild.sh`, the checksums again.
**Do:** if the terminal fails, click through the recorded steps.
**Ask:** which folder must never be deleted? `data/raw`: the one thing the scripts cannot make.
**If asked:** the figure is left out of the comparison; its file differs from run to run though the picture is the same.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# The Seed of a Step That Draws at **Random**

<div class="note-text">The ± comes from a bootstrap: 1000 slopes on years drawn with repeats. A <strong>seed</strong> fixes the draws.</div>

<SeededDraws src="p12_seeds" class="fig-fill mt-sm" />

<!--
**Say:** a step that draws at random writes another checksum on every run. The example is another way to a ±, the bootstrap: draw 56 of the 56 years at random, a year may come twice; fit the line; do it 1000 times; the slopes scatter by about 0.010.
**Do:** "no seed", press "run" twice: 0.0101, then 0.0099.
**Ask:** before the next press: the program is started with the seed 2027, twice. What happens? The same years and the same ± both times.
**Do:** "seed 2027", "run" twice: 0.0094 both times.
**Do:** "seed 1": 0.0098.
**Say:** a computer's random numbers come from a rule, each from the one before; the seed is where the rule starts. A seed makes the digits repeat; the ± is no more accurate for it. So the script names its seed, and a second seed is tried once: here the ± stays at 0.009 to 0.010.
**If asked:** each run without a seed writes another checksum; seed 2027 draws 1976, 1995, 1970, … and writes `ba818f81bce68d1b` both times. These ± are a little above the 0.0087 of the trend's slide: the formula takes one scatter for all years, and the last 14 years scatter more about the line, 0.12 °C against 0.09 to 0.10. 1000 draws leave the ± itself uncertain by about 2%. Python keeps the sequence of `random()` for a seed from version to version; 3.11 and 3.14 give this checksum. The runs without a seed were recorded on 31 December 2026.
**If asked:** single years are drawn, each independent of the others, so this ± leaves out the likeness of neighbouring years, as the formula does.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# Out-of-Date **Steps**

<div class="note-text">A step is out of date when its script or an input was saved after its output.</div>

<StaleChain src="p12_chain" rules class="fig-fill mt-sm" />

<!--
**Do:** click `plot.py` (saved at 10, its figure at 9), press "run": only `plot.py` runs.
**Do:** reset; click `trend.py`, "run all": `trend`, then `plot`.
**Do:** reset; click `yearly_hadcrut.py`, "run all": four steps run, `yearly_gistemp.py` does not.
**Say:** the panel writes the clicked step as a rule: input, output, script.
**Ask:** after an edit to `baseline.py`, which steps run? `baseline.py`, `trend.py`, `plot.py`; the two yearly tables do not run.
(~3 min)
-->

---
hideInToc: true
---

# The Step That Does Not Rerun After a New **gistemp.csv**

<QuickCheck>
<template #task>

A new `data/raw/gistemp.csv` arrives. Which of the five steps does not rerun?

</template>
<template #answer>

`yearly_hadcrut.py`, which does not read it.

</template>
</QuickCheck>

<!--
**Say:** the other four have the new file somewhere before them.
(~1 min)
-->

---
hideInToc: true
---

# The Chain as **Rules**

<div class="card card-primary pad-compact mt-sm">

## **One step, written as a rule**

```text
rule baseline:
    input: "results/gistemp.csv", "results/hadcrut5.csv"
    output: "results/anomalies.csv"
    script: "scripts/baseline.py"
```

</div>

<div class="note-text mt-md">The output file is the rule's <strong>target</strong>. The input files are its <strong>dependencies</strong>.</div>

<!--
**Say:** the same facts as one arrow of the diagram: what it reads, what it writes, which script. A tool that reads such rules draws the chain itself and runs only the out-of-date steps: Snakemake is one; Make is the oldest.
**If asked:** `rebuild.sh` reruns everything every time, which is fine while the whole chain takes a second. The two yearly tables do not depend on each other: no arrow joins them, so either may run first, or both at once.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Tests**

A test checks a result against an answer known in advance, on every run.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# The Mean of Four Years, by **Hand**

<div class="grid-main gap-md mt-md">

<FormulaSteps steps="
  \bar{x} = \frac{0.85 + 0.89 + 1.17 + 1.28}{4}
  = \frac{4.19}{4}
  = 1.0475 °C
" />

<div class="card card-primary pad-compact table-compact">

| GISTEMP | °C |
|--|--|
| 2021 | 0.85 |
| 2022 | 0.89 |
| 2023 | 1.17 |
| 2024 | 1.28 |

</div>

</div>

<div class="note-text mt-md">The bar over x, read “x bar”, marks the mean of the values.</div>

<!--
**Say:** a pencil gives 1.0475, and so does any calculator. Nothing of the chain is needed for it. That is what makes it usable as a test: the number comes from outside the code.
(~2 min)
-->

---
hideInToc: true
---

# Stop on a False Statement: **assert**

```py {monaco-run} {autorun:false}
assert 2025 - 1880 + 1 == 146
print("still running")
assert 2025 - 1880 + 1 == 147   # AssertionError
print("never printed")
```

<div class="note-text mt-md">If the statement after <code>assert</code> is false, the program stops.</div>

<!--
**Do:** press ▶: one line printed, then the error message.
**Say:** 146 is the number of years the README states; 147 is what a table would hold that kept the unfinished 2026.
(~2 min)
-->

---
hideInToc: true
---

# A Test of mean on Four Known **Values**

```py {monaco-run} {autorun:false}
def mean(values):
    return sum(values) / len(values)

four = [0.85, 0.89, 1.17, 1.28]
assert mean(four) == 1.0475, mean(four)   # AssertionError
```

<div class="note-text mt-md">A <strong>test</strong> runs code on an input with a known answer and asserts it.</div>

<!--
**Ask:** before ▶: does it pass? No, on the Python 3.12 of this page.
**Do:** press ▶: `AssertionError: 1.0474999999999999`.
**Ask:** is `mean` wrong, or the test? The test: it uses `==` on floats, decimal numbers that the computer stores in bits and rounds.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# How Far the Computed Mean Is from **1.0475**

<div class="note-text">0.85 is stored as 0.84999999999999997780. A test passes when the miss is within the <strong>tolerance</strong>.</div>

<ToleranceWindow src="p12_tolerance" class="fig-fill mt-sm" />

<!--
**Say:** on a logarithmic axis each mark is ten times the one before. 0.85 has no exact form in bits; the computer keeps the nearest number it can, a hair below. Each of the four values is stored a hair off, and their sum is rounded once more: the right code misses 1.0475 by 2.2 × 10⁻¹⁶. A `mean` that divides by N − 1 misses it by 0.35.
**Do:** opening state "==": tolerance 0, both tests fail. Hand the slider to the room.
**Ask:** a tolerance that passes the right code and stops the wrong one? Anything between about 10⁻¹⁵ and 0.3.
**Do:** drag through the room's answers.
**Do:** press "10⁻⁹": sum/N passes, sum/(N−1) fails.
**If asked:** past 0.0001 °C, the last digit written of 1.0475, a test lets through a miss that the written number would show. on Python 3.11 the same line passes with `==`: its `sum` returns exactly 4.19 (checked on 3.11.18).
(~3 min)
-->

---
hideInToc: true
---

# Compare Within a **Tolerance**

<div class="note-text">| | is the size of a number without its sign, <code>abs</code> in Python. ≤ means at most.</div>

<FormulaSteps class="mt-sm" steps="
  |\text{result} − \text{expected}| \le \text{tolerance}
  |1.0474999999999999 − 1.0475| \le 10^{−9}
  2.2 \times 10^{−16} \le 10^{−9} \quad \text{true}
  |1.3967 − 1.0475| \le 10^{−9}
  0.35 \le 10^{−9} \quad \text{false}
" />

```py {monaco-run} {autorun:false}
four = [0.85, 0.89, 1.17, 1.28]
size = abs(mean(four) - 1.0475)
print(size, size <= 1e-9)  # 2.2...e-16 True
```

<!--
**Do:** click through, then ▶.
**Say:** 1.3967 is the mean that divides by N − 1: 4.19 ÷ 3.
**Say:** the tolerance is chosen far above the rounding, 10⁻¹⁶, and far below the last digit written, 0.0001 °C.
**If asked:** why 2.2 × 10⁻¹⁶? Between 1 and 2 neighbouring floats stand 2⁻⁵² = 2.2 × 10⁻¹⁶ apart: the miss is one such gap. The gap grows with the number, so for values near 10⁹ a fixed 10⁻⁹ is below the gap, and the tolerance is set as a share of the expected value.
(~2 min)
-->

---
hideInToc: true
---

# Which Test Stops the Mean **1.3967**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Cannot fail**

```python
assert mean(four) == mean(four)
```

</div>

<div class="card card-primary pad-compact">

## **Seen to fail once**

```python
return sum(values) / (len(values) - 1)
assert abs(mean(four) - 1.0475) <= 1e-9
```

With this line in `mean`, the result is 1.3967 and the assert stops it.

</div>

</div>

<!--
**Say:** worth a test: a count (146 years), a value by hand (1.0475), a mistake that happened once. A test that has never failed may be checking nothing. Break the code on purpose once, see the test stop it, put the line back.
(~2 min)
-->

---
hideInToc: true
---

# A Test with a Known **Answer**

```py {monaco-run} {autorun:false}
line = [0.02 * (y - 1970) for y in years]
print(trend(years, line))   # 0.2
assert abs(trend(years, line) - 0.20) <= 1e-9
```

<div class="note-text mt-md">The series is built from 0.02 °C per year, 0.20 °C per decade.</div>

<!--
**Say:** nobody knows the true trend of the Earth, so the real series cannot test `trend`. A series made from a chosen slope can: put 0.20 in, get 0.20 out. `trend(years, values)` returns °C per decade; its body is not on the slide, and the test does not need it.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Four Tests Run on a Trend Function with a Planted **Mistake**

<KnownAnswerTests src="p12_tests" class="fig-fill mt-sm" />

<!--
**Say:** four inputs with known answers: a line (0.20), a constant (0.00), the line plus 0.10 (0.20), the line without 2000 (0.20).
**Do:** "no mistake": 4 of 4 pass, GISTEMP 0.2021.
**Do:** "Per year, not per decade": 1 of 4, GISTEMP 0.0202.
**Do:** "No constant term": 2 of 4, GISTEMP 0.1556.
**Do:** "Position used as the year": 3 of 4, GISTEMP still 0.2021.
**If asked:** under "no constant term" the constant returns 0.135 and the shifted line 0.227. Under "position" only the missing year catches it (0.205): no year is missing in the real table.
**If asked:** without a constant term the slope is Σ t·y ÷ Σ t², t the years since 1970. For the constant 0.5: 0.5 × 1540 ÷ 56 980 = 0.0135 per year, 0.135 per decade. The shift of 0.10 adds 0.1 × 0.270 = 0.027: 0.227.
**Say:** each test catches some mistakes; the line alone lets two of the three through. The third mistake gives the right trend on the real table and shows only on a table with a gap.
**Ask:** which of the three mistakes would you have noticed from the GISTEMP number alone? Per year (0.0202, ten times too small); perhaps the constant term (0.1556); never the position.
(~3 min)
-->

---
hideInToc: true
---

# The Seven Tests in **test_trend.py**

<div class="card card-primary pad-compact mt-sm">

## **scripts/test_trend.py**, cut

```python
...                               # the four known answers of trend
assert n_gistemp == 146, n_gistemp           # rows of results/gistemp.csv
assert len(anomalies) == 146, len(anomalies)  # rows of results/anomalies.csv
assert abs(gistemp_trend - 0.2021) <= 0.00005, gistemp_trend
print("7 tests passed")
```

</div>

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **As built**

```text
7 tests passed
```

</div>

<div class="card card-primary pad-compact">

## **`***` read as 0.0**

```text
AssertionError: 147
```

</div>

</div>

<div class="note-text mt-sm"><code>rebuild.sh</code> runs the tests last. With <code>set -e</code>, a failed test stops it.</div>

<!--
**Say:** four tests check one function on cases made by hand; three check the files against the numbers the README states. With `***` read as 0.0 in `yearly_gistemp.py`, the count next to it stops the rebuild, exit status 1. The final trend does not show it: `baseline.py` keeps only the years in both tables, HadCRUT5 has no 2026, so `anomalies.csv` still has 146 rows and the trend is still 0.2021. 0.00005 is half of the last digit written.
**If asked:** a test runner such as pytest finds and runs every function named `test_…`; the idea is the same.
(~3 min)
-->

---
hideInToc: true
---

# A Tolerance of 1 on the Mean of Four **Years**

<QuickCheck>
<template #task>

`assert abs(mean(four) - 1.0475) <= 1`, with a `mean` that divides by N − 1. Passes or fails?

</template>
<template #answer>

Passes: 0.35 ≤ 1. The tolerance is wider than the mistake.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# The Difference Between the Two Series in **2024**

<MachineCheck
  asked="By how much do GISTEMP and HadCRUT5 differ in 2024?"
  tool="Claude, told to answer as a chat assistant that runs Python; files given; three new sessions"
  date="22 December 2026"
  ran="yes"
  hand="1.180 and 1.179 °C, both on 1961–1990: 0.001 °C apart"
  machine="0.09 as published; 1.18 and 1.18 on 1961–1990; up to 0.03 on other periods"
/>

<!--
**Say:** back to the two values for 2024, now asked of a machine: the question as a student types it, with the two files, in three new sessions. All three ran code, saw the two reference periods in the data unasked, and moved both series to 1961–1990: 1.18 and 1.18. All three then added that on other periods it is up to about 0.03 (one run: 0.07 on 1880–1900).
**Ask:** which reference period is each of the machine's numbers on? 0.09: each on its own; 1.18 and 1.18: both on 1961–1990.
(~3.5 min)
-->

---
hideInToc: true
---

# Three Checks of the Machine's 2024 **Difference**

<MachineCheck part="check"
  verify="row 1, a known answer; row 2, the subtraction by hand"
  validate="row 3, the reference period of each number">

| The check | The three runs |
|--|--|
| GISTEMP against GISTEMP + 0.10 must give 0.00 °C every year | not asked, not run |
| Both on 1961–1990: 1.18 and 1.18 °C | 1.18 and 1.18 in all three |
| The reference period of each number, named | named, read off the data |

</MachineCheck>

<!--
**Say:** a plain subtraction gives 1.28 − 1.19 = 0.09 °C, the offset of the two baselines; on 1961–1990 both give 1.18, with 0.100 and 0.008 subtracted. The first check is a known answer again: a series compared with itself must differ by nothing, whatever baseline it is on; a method that reports 0.10 there has measured the baseline. The machines' "up to 0.03" is true: the difference in one year depends on the period both are moved to, because the two series do not drift by the same amount; on 1991–2020 it is 0.027 with the yearly baselines of slides 14–16 (one run, from monthly values: 0.029).
**Say:** verification asks whether the result meets its specification: the known answers. Validation asks whether the specification fits the question: which reference period each number is on. The three runs did the second and third checks; none ran the first.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# **Environments**

Which Python and which packages a result was made with.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Python 3.12 Changed the Last Digit of the **Mean**

<div class="card card-primary pad-compact table-compact mt-sm">

| | Python 3.11 | Python 3.12 to 3.15 |
|--|--|--|
| the mean of 0.85, 0.89, 1.17, 1.28 | 1.0475 | 1.0474999999999999 |
| `== 1.0475` | `True` | `False` |
| `results/anomalies.csv`, sha256 | `ee916cac56fc181a…` | `b78354819c20b611…` |
| `results/trends.txt`, sha256 | `63f5d02d56033f9f…` | `63f5d02d56033f9f…` |

</div>

<div class="note-text mt-sm">Since 3.12, <code>sum</code> corrects rounding, and 68 of 146 rows of <code>anomalies.csv</code> change.</div>

<!--
**Skip if late.**
**Say:** the same numbers, the same line of code, another last digit: their `sum` is 4.19 on 3.11 and 4.1899999999999995 on 3.12; the trend 0.2067 stays 0.2067. The test of the mean with `==` failed here today and passes on a laptop with Python 3.11. After the upgrade an exact comparison of the table fails; the four digits written in `trends.txt` are the same. So the version of Python is recorded with the result.
**Ask:** which two things keep that test passing on both laptops? A tolerance, or the same Python on both.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Packages Installed for Python and **Matplotlib**

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_packages.svg">

<div class="note-text mt-sm">A <strong>dependency</strong> is what a step or a package needs before it can run.</div>

<!--
**Say:** a package is code written by others and installed beside your own. It names the packages it needs, each with a range of versions; they name theirs. The word is the one used for a step's input files: what must be there first. The grey squares are packages nobody asked for.
**If asked:** counted by a dry-run solve of `python=3.14 matplotlib-base=3.11` on conda-forge, 17 December 2026.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Version One Line Installs, by the Date of the **Install**

<div class="note-text">In <code>environment.yml</code>, <code>=3.10</code> allows any 3.10.x. A <strong>pin</strong>, <code>=3.10.8</code>, allows only that.</div>

<VersionOnDate src="p12_releases" class="fig-fill mt-sm" />

<!--
**Do:** opening state, 1 December 2025: all three lines install 3.10.8.
**Do:** drag to 30 April 2026 (or press its button): no version and `=3.10` get 3.10.9.
**Ask:** before the last drag: which of the three lines gives the same program in a year? The pin, `=3.10.8`.
**Do:** drag to 17 December 2026: no version gets 3.11.2; the pin stays at 3.10.8.
**Say:** conda installs what `environment.yml` lists, from conda-forge, a public collection of packages. A line without a version follows every release; a range follows the releases inside it; a pin names one version. `conda list` prints the exact versions to pin.
**If asked:** 3.10.8 reads major 3, minor 10, patch 8. By the semantic-versioning convention a major release may break old code, a minor one adds, a patch fixes; Python and Matplotlib also change behaviour in minor releases, as `sum` did in 3.12.
(~3 min)
-->

---
hideInToc: true
---

# Which Python the Line python=3.14 **Installs**

<QuickCheck>
<template #task>

Conda-forge has 3.14.11 and 3.15.3. What does `- python=3.14` install now, and after 3.14.12?

</template>
<template #answer>

3.14.11, then 3.14.12; never 3.15.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# An Environment Made from the File **Alone**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ conda env create -n check -f environment.yml
$ conda activate check
$ bash rebuild.sh
...
trend: +0.2021 and +0.2067 °C per decade, difference 0.0046
ModuleNotFoundError: No module named 'matplotlib'
$ echo $?
1
```
```text
$ cat environment.yml
...
  - python=3.14
  - matplotlib-base=3.11.2
$ conda env create -n check2 -f environment.yml
$ conda activate check2
$ bash rebuild.sh
...
7 tests passed
```
````

</div>

<div class="note-text mt-md">Matplotlib was installed by hand and never written into the file.</div>

<!--
**Say:** the laptop's own environment holds everything ever installed into it. A new one, made from the file and nothing else, holds what a colleague would get. Step 2: the line `- matplotlib-base=3.11.2` added, the environment made again.
(~2 min)
-->

---
hideInToc: true
class: live
---

# A Fresh Clone Holds Only What Was **Committed**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git clone two-teams two-teams-check
Cloning into 'two-teams-check'...
done.
$ cd two-teams-check
$ ls
README.md  data  environment.yml  rebuild.sh  scripts
```
```text
$ bash rebuild.sh
...
7 tests passed
$ shasum -a 256 results/trends.txt
63f5d02d56033f9f…  results/trends.txt
```
````

</div>

<div class="note-text mt-md">A <strong>fresh clone</strong> is a new copy of the repository, holding only committed files.</div>

<!--
**Prepared:** the folder `two-teams` of the earlier live slide.
**Live:** `git clone` in it; seconds, no network.
**Do:** after `ls`, point at the missing `results`; if the terminal fails, click through the recorded steps.
**Ask:** before `bash rebuild.sh`: will the checksum be the one of the earlier live slide, `63f5d02d…`? Yes: the clone holds all the chain needs.
**Say:** a clone made on the same laptop holds what a stranger would download: only what is in Git. Git keeps the recorded versions of a folder, each one a commit; the folder with its versions is a repository.
(~3 min)
-->

---
hideInToc: true
---

# What Goes into **Git**

<div class="card card-primary pad-compact table-compact mt-sm">

| | In Git | Why |
|--|--|--|
| `data/raw/*.csv` | yes | the addresses serve other files next month |
| `scripts/`, `rebuild.sh`, `environment.yml`, `README.md` | yes | they make every result, and say how |
| `results/` | no | made by `rebuild.sh` |
| the conda environment | no | made from `environment.yml` |

</div>

<!--
**Say:** commit what cannot be made again, leave out what can. The README holds the download date and the checksums. `.gitignore` names `results/`.
**If asked:** a raw file too large for Git stays where it was published; the README gives its address and checksum.
**If asked:** another system, Windows beside macOS, needs the encoding and the line end named in every `open()`; For the Curious shows the bytes.
(~2 min)
-->

---
hideInToc: true
class: cern
---

# A Preserved ATLAS Search, Run Again on a New **Model**

<div class="card card-primary pad-compact table-compact mt-sm">

| A rule | In the chain | In the preserved search |
|--|--|--|
| input | `results/gistemp.csv`, … | simulated events of a new model |
| script | `scripts/baseline.py` | the 2018 search's code, run again in 2019 |
| output | `results/anomalies.csv` | a limit on a dark Higgs model |

</div>

<div class="note-text mt-sm"><strong>Analysis preservation</strong> keeps the code, workflow and environment, so the analysis can run again.</div>

<!--
**Say:** ATLAS, one of the four large detectors of the LHC at CERN, searched for dark matter with a Higgs boson decaying to two b quarks (ATLAS-CONF-2018-039, 79.8 fb⁻¹), its own data and background kept. In 2019 the same analysis, kept with RECAST, a service for rerunning searches, was run on REANA, which runs workflows, on a model its authors had not looked at, a dark Higgs boson, and excluded masses of the mediator, the particle linking dark and ordinary matter, up to 3.2 TeV (ATL-PHYS-PUB-2019-032). The old search gave a new result without being written again.
**If asked:** reana.io, analysispreservation.cern.ch, zenodo.org. CERN Analysis Preservation keeps the code, workflow and notes of the LHC collaborations; REANA runs CWL, Serial, Snakemake and Yadage workflows; Zenodo, launched by CERN in 2013, gives each version of a deposit its own identifier.
**If asked:** the 3.2 TeV is a limit at 95% confidence for one choice of the model: dark matter of 200 GeV, couplings 0.25 to quarks and 1.0 to dark matter. Another choice gives another limit.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# Sharing Data with **Others**

What others need to use a file, what stays private, and how two teams compare.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# **FAIR**, Checked on the Two Files

<div class="card card-primary pad-compact table-compact mt-sm">

| | GISTEMP | HadCRUT5 |
|--|--|--|
| Findable | an address, no file identifier | a versioned address |
| Accessible | HTTPS, no login | HTTPS, no login |
| Interoperable | CSV, a title line, `***` | CSV, units in the header |
| Reusable | no licence stated | Open Government Licence v3 |

</div>

<div class="note-text mt-sm">The four questions are from Wilkinson et al. (2016), Scientific Data, doi:10.1038/sdata.2016.18.</div>

<!--
**Say:** four questions a stranger asks of a data set: can I find it, fetch it, read it, and am I allowed to use it. Both files could be fetched, read and reused on 17 December, which is why this lecture could be built on them. GISTEMP's table has an address but no permanent identifier, so "find" is answered only in part: the address may serve another file next month.
**If asked:** HadCRUT5's method paper has a DOI; GISTEMP asks to be cited with its page and paper, and publishes its code.
**Ask:** which of the four does your project folder answer so far? Usually accessible and interoperable; findable and reusable need an identifier and a licence.
(~3 min)
-->

---
hideInToc: true
class: room
---

# What Counts as Personal **Data**

<div class="card card-primary pad-compact table-compact mt-md">

| Data | Personal? | Why |
|--|--|--|
| exam grades with names | <span v-click="1">yes</span> | <span v-click="1">the person is named</span> |
| grades with student numbers | <span v-click="2">yes</span> | <span v-click="2">the university can link the number</span> |
| a survey with age, postcode and sex | <span v-click="3">usually</span> | <span v-click="3">the three together can single out one person</span> |
| the mean grade of 200 students | <span v-click="4">no</span> | <span v-click="4">nobody can be singled out</span> |

</div>

<div class="note-text mt-md">GDPR, Article 4: “any information relating to an identified or identifiable natural person”.</div>

<!--
**Do:** read each row aloud; a show of hands before each click; say the count of hands aloud. Expected: rows 2 and 3 split the room.
**Say:** GDPR is the EU's General Data Protection Regulation. The two temperature files have no person in them; a photo of a face, a voice or a GPS track can each identify one. A file about people does not go into a public repository as it is: grades with student numbers stay out even with the names removed. A row is personal as long as someone can link it back, with a key or with another table: row 3 needs no name for that.
**If asked:** the university's data protection officer answers questions on a real project; this slide is not legal advice.
(~4 min)
-->

---
hideInToc: true
---

# What Stays the Same When an Analysis Is **Repeated**

<div class="card card-primary pad-compact table-compact mt-sm">

| | The same data | Other data |
|--|--|--|
| The same analysis | <span v-click="1"><strong>Reproducible</strong>: <code>rm -r results</code>, <code>bash rebuild.sh</code>, the same checksum</span> | <span v-click="2"><strong>Replicable</strong>: an LHC analysis run again on the next year's collisions</span> |
| Another analysis | <span v-click="3"><strong>Robust</strong>: GISTEMP and HadCRUT5, mostly the same thermometers: +0.2021 and +0.2067</span> | <span v-click="4"><strong>Generalisable</strong>: ATLAS and CMS, two detectors and two teams</span> |

</div>

<div class="note-text mt-sm">In an <strong>independent analysis</strong>, a second team works alone and compares only at the end.</div>

<!--
**Say:** back to the two temperature series: they are one case of an analysis done twice, and there are four. The first cell can be reached in an afternoon and is a property of a folder. The two teams of today sit in the cell below it: independent in method, not in data, since both start from mostly the same thermometers.
**If asked:** the four words are those of The Turing Way. The US National Academies' report of 2019 uses "reproducible" and "replicable" the same way; some older papers swap the two words.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Yearly Difference Between the Two **Teams**

<div class="note-text">HadCRUT5 minus GISTEMP, both on 1961–1990. In a typical year they are 0.04 °C apart.</div>

<TwoTeams src="p12_two_teams" mode="difference" :starts="[1970, 1980, 1990, 2000]" both sync-id="difference" class="fig-fill mt-sm" />

<!--
**Do:** opening state "both on 1961–1990": 104 of 146 years within ± 0.05 °C.
**Do:** press "line from 1970": +0.0046 ± 0.0016 °C per decade.
**Do:** press 1980: +0.0009 ± 0.0020.
**Ask:** before 1990: will the sign stay? No.
**Do:** press 1990: −0.0056 ± 0.0026.
**Do:** press 2000: −0.0097 ± 0.0036.
**Say:** the slope of this line is the difference of the two trends, and it has a ± of its own. From 1970 it is 2% of the trend, from 2000 4%, with the other sign: the slope depends on the start year, so no single number says how the two teams drift apart. The start year is named beside the slope.
**If asked:** the largest difference is +0.15 °C, in 1937; about the line from 1970 the differences scatter by 0.020 °C; they lie inside the band in 128 of 146 years. The band is HadCRUT5's own 95% interval for each year, from its annual file: 0.12 °C each way in 1880, 0.10 in 1950, 0.04 in 2024. The close agreement does not show that the thermometers are right: the teams use mostly the same ones (GHCN v4 and ERSST v5; CRUTEM5 and HadSST4), and a systematic error of theirs is in both series. "own baselines" shows the offset again: below zero in 137 of 146 years, mean −0.083 °C.
**If asked:** is the change of sign real? Two separate lines: 1970–1989 +0.0143 ± 0.0072, 1990–2025 −0.0056 ± 0.0026. They differ by 0.0199 ± 0.0077, 2.6 of its ±; with neighbouring years alike, 1.8: not settled.
**If asked:** a 95% band should hold about 139 of 146 years; it holds 128. The band is the uncertainty of HadCRUT5 alone, without that of GISTEMP.
(~3 min)
-->

---
hideInToc: true
---

# The ± of the Difference, If the Two Trends Were **Independent**

<FormulaSteps class="mt-md" steps="
  \sigma = \sqrt{\sigma_1^2 + \sigma_2^2}
  = \sqrt{0.0087^2 + 0.0086^2}
  = 0.0122
  \text{ratio} = \frac{0.0046}{0.0122} = 0.4
" />

<div class="note-text mt-md">σ₁ and σ₂ are the trends' ±. The ratio divides the difference by σ.</div>

<!--
**Say:** for two independent numbers the squares add, for a difference as for a sum. The ratio is then 0.4: the difference is smaller than its ±.
**Ask:** are the two independent? In 2024 both series stand above their lines, by 0.26 and 0.23 °C: a warm year is warm in both.
(~1.5 min)
-->

---
hideInToc: true
---

# The ± of the Difference, from the Yearly **Differences**

<FormulaSteps class="mt-md" steps="
  \sigma = \frac{\text{scatter}}{\sqrt{\sum (x_i − \bar{x})^2}}
  = \frac{0.0196 \text{ (scatter of the differences)}}{121} \text{ per year}
  = 0.0016 \text{ per decade}
  \text{ratio} = \frac{0.0046}{0.0016} = 2.9
" />

<div class="note-text mt-md">x is the year. Both fits use the same 56 years, so the root, 121, is the same.</div>

<!--
**Say:** the two trends are not independent: a warm year is warm in both series. Subtract first, year by year, then fit. Most of each miss cancels in the subtraction. The ± of a slope is the scatter about the line over the root of the summed squares of the years' distances from their mean. Both fits use the same 56 years, so the root is the same, 121 years, and σ goes as the scatter. Now the ratio is 2.9.
**Ask:** which of the two slides describes these data? This one: it uses that the years are the same.
**If asked:** the check on GISTEMP: 0.1053 ÷ 121 = 0.00087 °C per year, 0.0087 per decade. Neighbouring years are alike too: a year's miss and the next year's correlate with r = 0.51, so the 56 years count as about 18; the σ becomes 0.0028 and the ratio 1.6 (For the Curious).
**If asked:** where the formula comes from: the slope is Σ (x − $\bar{x}$)·y ÷ Σ (x − $\bar{x}$)², so a miss d in the year x moves it by (x − $\bar{x}$)·d ÷ Σ (x − $\bar{x}$)². Independent misses add in squares: σ² = scatter² × Σ (x − $\bar{x}$)² ÷ (Σ (x − $\bar{x}$)²)² = scatter² ÷ Σ (x − $\bar{x}$)². For 56 years in a row Σ = 56 × (56² − 1) ÷ 12 = 14 630, and its root is 121.
**If asked:** the ± of the difference with the shared part kept: σ² = σ₁² + σ₂² − 2 r σ₁ σ₂; the misses of the two series correlate with r = 0.983, which gives 0.0016 again.
(~2 min)
-->

---
hideInToc: true
---

# The Opening Difference, with Its **±**

<div class="card card-primary pad-compact table-compact mt-md">

## **HadCRUT5 − GISTEMP**

| Line | °C per decade |
|--|--|
| 1970–2025 | +0.0046 ± 0.0016 |
| 1990–2025 | −0.0056 ± 0.0026 |

</div>

<div class="note-text mt-sm">Misses of neighbouring years correlate. With that, the two ± are 0.0028 and 0.0035.</div>

<!--
**Say:** the answer to the opening question: the raw files with their date and checksum, the scripts and their order, the environment file with pins, the tests, all committed. The number the opening file gave without a ± has one now: +0.0046 ± 0.0016 from 1970, 1.6 to 2.9 of its ±, and the other sign from 1990, 1.6 to 2.2 of its ±. The rebuild repeats the number; whether the two teams differ depends on its ± and the start year. For the Curious derives the 0.0028.
**Say:** this came from a fresh clone, with the same checksum, and 7 of 7 tests passing. The clone and the tests are verification; the second team, 0.04 °C apart on one baseline, is validation.
**Say:** five of the seven tests were seen to fail today: the four known answers on slide 32, the count on slide 33.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Files | rebuild a chain with one command, and name its out-of-date steps and its seed |
| Tests | test code on a known answer within a tolerance, and see the test fail once |
| Environments | pin versions, and rebuild in a fresh environment and a fresh clone |
| Others | check a file for FAIR and personal data; give a difference its ± and start year |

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
---

# The trend Function, Line by **Line**

<div class="grid-2 gap-md mt-sm">

```python
def trend(years, values):
    n = len(years)
    x_mean = sum(years) / n
    y_mean = sum(values) / n
    sxy = sum((x - x_mean) * (y - y_mean)
              for x, y in zip(years, values))
    sxx = sum((x - x_mean) ** 2 for x in years)
    return 10 * sxy / sxx
```

<FormulaSteps steps="
  \text{slope} = \frac{\sum (x_i − \bar{x})(y_i − \bar{y})}{\sum (x_i − \bar{x})^2}
  = \frac{\text{sxy}}{\text{sxx}} \text{ °C per year}
  \times 10 : \text{ °C per decade}
" />

</div>

<div class="note-text mt-md">The least-squares slope in closed form: the line passes through the point (mean of x, mean of y).</div>

---
hideInToc: true
---

# Why sum Changed in Python **3.12**

<div class="card card-primary pad-compact table-compact mt-sm">

| | Value | From the exact sum |
|--|--|--|
| The exact sum of the four stored values | 4.18999999999999994670… | – |
| Python 3.11: left to right | 4.19 | 4.4 × 10⁻¹⁶ |
| Python 3.12 and later: Neumaier summation | 4.1899999999999995 | 4.4 × 10⁻¹⁶ |

</div>

<div class="note-text mt-md">The exact sum lies exactly halfway between 4.19 and 4.1899999999999995. The two rules pick different neighbours (What's New in Python 3.12).</div>

---
hideInToc: true
---

# The Trend from the First and the Last Year **Only**

<div class="grid-2 gap-md mt-sm">

<FormulaSteps steps="
  \text{slope} = \frac{1.090 − (−0.070)}{5.5 \text{ decades}}
  = 0.2109 °C \; \text{per decade}
  \pm \frac{0.105 \times \sqrt{2}}{5.5} = \pm 0.027
" />

<div class="card card-primary pad-compact table-compact">

| GISTEMP, °C per decade | |
|--|--|
| the fitted line | +0.2021 ± 0.0087 |
| first and last year | +0.2109 ± 0.027 |
| HadCRUT5, first and last | +0.2114 |

</div>

</div>

<div class="note-text mt-md">Exact on any line, so it passes all four known-answer tests. The two methods differ in the ±: 0.0087 against 0.027.</div>

---
hideInToc: true
---

# The ± When Neighbouring Years Are **Alike**

<div class="grid-2 gap-md mt-md">

<FormulaSteps steps="
  \text{factor} = 1 + 2 \times (r + r^2 + r^3 + \ldots)
  \text{sum} = r + r^2 + r^3 + \ldots
  r \times \text{sum} = r^2 + r^3 + \ldots = \text{sum} − r
  \text{sum} = \frac{r}{1 − r} = \frac{0.51}{0.49} = 1.04
  \text{factor} = 1 + 2 \times 1.04 = 3.1
  \sigma = 0.0016 \times \sqrt{3.1} = 0.0028
" />

<div class="card card-primary pad-compact table-compact">

| The yearly differences | |
|--|--|
| r, a year's miss and the next year's | 0.51 |
| two years apart, assumed: r² | 0.26 |
| two years apart, in the data | 0.39 |
| 56 years count as 56 ÷ 3.1 | 18 |
| √3.1; in 4000 simulated series | 1.8; 1.8 |
| ratio: 0.0046 ÷ 0.0028 | 1.6 |

</div>

</div>

<div class="note-text mt-md">The factor is on σ². Each year counts once for itself, r for each neighbour, before and after, r² for each year two away.</div>

<!--
**If asked:** r comes from 56 years and has a ± of about √((1 − r²) ÷ 56) = 0.11. From r = 0.40 to 0.62 the factor runs from 2.3 to 4.3 and σ from 0.0024 to 0.0033: the ratio lies between 1.4 and 1.9.
**If asked:** the factor is exact for the mean of a long series; for a slope over 56 years it is an approximation, and the 4000 simulated series check it: 1.8 both ways.
-->

---
hideInToc: true
---

# Random Numbers from a Rule and a **Seed**

<FormulaSteps steps="
  \text{next} = \text{remainder of} \; (5 \times \text{last} + 3) \div 16
  5 \times 7 + 3 = 38 = 2 \times 16 + 6 \to 6
  5 \times 6 + 3 = 33 = 2 \times 16 + 1 \to 1
  \text{year} = 1970 + \text{whole part of} \; \frac{6}{16} \times 56 = 1991
" />

<div class="card card-primary pad-compact table-compact mt-sm">

| Seed 7 | 1st | 2nd | 3rd | 4th | 5th |
|--|--|--|--|--|--|
| number | 6 | 1 | 8 | 11 | 10 |
| number ÷ 16 × 56 | 21 | 3.5 | 28 | 38.5 | 35 |
| year drawn: 1970 + its whole part | 1991 | 1973 | 1998 | 2008 | 2005 |

</div>

<div class="note-text mt-sm">After 16 numbers 7 returns and the row repeats. Python's rule, the Mersenne Twister, repeats after 2<sup>19 937</sup> − 1.</div>

---
hideInToc: true
---

# A Figure Whose Bytes Change on Every **Run**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **Two runs of plot.py, diff**

```text
<dc:date>2026-12-22T00:25:06.259269</dc:date>
<dc:date>2026-12-22T00:25:17.791857</dc:date>
<path id="m3e5ffb9a64" d="M 0 0
<path id="mde288f48c6" d="M 0 0
```

</div>

<div class="card card-primary pad-compact">

## **The fix**

```python
plt.rcParams["svg.hashsalt"] = "two-teams"
fig.savefig("results/two_teams.svg",
            metadata={"Date": None})
```

</div>

</div>

<div class="note-text mt-md">Matplotlib 3.11.2 writes the time and random ids into an SVG. With the fix, two runs give the same checksum.</div>

---
hideInToc: true
---

# The Same Bytes on **Windows**

<div class="card card-primary pad-compact mt-sm">

```python
open("results/trends.txt", "w", encoding="utf-8", newline="\n")
```

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| `trends.txt` written as | ± | Line end | Bytes | sha256 |
|--|--|--|--|--|
| UTF-8, LF (the chain) | `C2 B1` | `0A` | 244 | `63f5d02d56033f9f…` |
| Windows-1257, CR LF | `B1` | `0D 0A` | 242 | `59e15451f675bf90…` |

</div>

<div class="note-text mt-md">Without <code>encoding=</code>, Windows Python before 3.15 writes Windows-1257 here. Without <code>newline=</code>, every Windows Python writes CR LF. <code>data/raw/*.csv -text</code> in <code>.gitattributes</code> keeps the raw files' bytes.</div>

---
hideInToc: true
---

# A Test Runner Runs **Every** Test

<div class="grid-2 gap-md mt-sm">

```python
from trend import trend

years = list(range(1970, 2026))
line = [0.02 * (y - 1970) for y in years]

def test_line():
    got = trend(years, line)
    assert abs(got - 0.20) <= 1e-9

def test_per_year():
    got = trend(years, line) / 10
    assert abs(got - 0.20) <= 1e-9
```

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ pytest -q scripts/test_known.py
.F
...
E       assert 0.18000000000000002 <= 1e-09
...
1 failed, 1 passed in 0.02s
```

</div>

</div>

<div class="note-text mt-md">pytest finds every function named <code>test_…</code>, runs each, and reports each failure with its values.</div>

---
hideInToc: true
---

# Every Push Rebuilt: Continuous **Integration**

<div class="card card-primary pad-compact table-compact mt-sm">

| On every push to the repository | |
|--|--|
| a new machine | nothing on it but the system |
| the environment | made from `environment.yml` |
| the chain | `bash rebuild.sh`, the tests last |
| the result | a green or a red mark beside the commit |

</div>

<div class="note-text mt-md">GitHub Actions and GitLab CI are two services that rebuild a fresh clone on every push.</div>

---
hideInToc: true
---

# What a Container Image Keeps Beyond **environment.yml**

<div class="card card-primary pad-compact table-compact mt-sm">

| Kept | `environment.yml` | A container image |
|--|--|--|
| Python and its packages | yes | yes |
| the system's own libraries | no | yes |
| the operating system | no | yes, Linux |

</div>

<div class="note-text mt-md">REANA runs each step of a workflow inside a container image named in the workflow file.</div>

---
hideInToc: true
---

# A Data Plan on One **Page**

<div class="card card-primary pad-compact table-compact mt-sm">

| Heading | This lecture's folder |
|--|--|
| Data | two files, 12 890 and 89 673 bytes, reused; fetched 17 December 2026 |
| Documentation | README: addresses, date, checksums, columns, units |
| Storage | the laptop, a remote repository, an external disk |
| Legal and ethical | no personal data; GISTEMP cited as asked; Open Government Licence v3 |
| Sharing | code and `results/` on Zenodo with a DOI |
| Responsibilities | the author; no cost |

</div>

<div class="note-text mt-md">A <strong>data plan</strong>: what data a project makes, where it is kept, who may use it. The six headings: Science Europe.</div>

---
hideInToc: true
---

# Two Data Sets Re-identified After Names Were **Removed**

<div class="card card-primary pad-compact table-compact mt-sm">

| Case | Published | What identified people |
|--|--|--|
| Sweeney (2000) | postcode, date of birth, sex | 87% of the US unique on the three (1990 census); 63% on the 2000 census (Golle, 2006) |
| Netflix (2006) | 100 480 507 film ratings of 480 189 subscribers, names removed | their public reviews on another site (Narayanan and Shmatikov, 2008) |

</div>

<div class="note-text mt-sm"><strong>Pseudonymised</strong>: names replaced by codes, with the key kept apart; still personal data. Anonymous: no reasonable means links a row to a person.</div>

---
hideInToc: true
---

# GDPR for a **Researcher**

<div class="card card-primary pad-compact table-compact mt-sm">

| Before collecting data about people | |
|--|--|
| a reason the law accepts | usually consent, or a task in the public interest |
| only what the question needs | no name where a code does |
| pseudonymised | the key kept apart, by fewer people |
| asked first | the university's data protection officer |

</div>

<div class="note-text mt-md">GDPR: the EU's General Data Protection Regulation, applied since 25 May 2018.</div>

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
  question="`rm -r results`, then `bash rebuild.sh`, and `trends.txt` has another checksum. What does that show?"
  :options="['The disk is faulty', 'A result did not come from the raw files and the scripts alone', 'sha256 changes with the time of day', 'Nothing: checksums of text files always differ']"
  :correct="1"
  explanation="The scripts read only data/raw and write results; if the same inputs give other bytes, something else entered: a file by hand, another version, the clock, a random draw without a seed."
/>

---
hideInToc: true
---

<MCQ
  question="`baseline.py` is edited. Which steps rerun?"
  :options="['baseline.py only', 'baseline.py, trend.py and plot.py', 'All five', 'yearly_gistemp.py and yearly_hadcrut.py']"
  :correct="1"
  explanation="anomalies.csv is now older than its script; trends.txt and two_teams.svg follow from it. The two yearly tables do not read anything baseline.py writes."
/>

---
hideInToc: true
---

<MCQ
  question="Which line can fail?"
  :options="['assert mean(v) == mean(v)', 'assert abs(mean(v) - 1.0475) <= 1e-9', 'assert True']"
  :correct="1"
  explanation="The other two are true whatever mean does: they check nothing."
/>

---
hideInToc: true
---

<MCQ
  question="GISTEMP gives 1.28 °C for 2024, HadCRUT5 1.19 °C. What comes before the subtraction?"
  :options="['Rounding both to one decimal', 'Both moved to one reference period', 'Converting to kelvin', 'Nothing: 0.09 °C is the difference']"
  :correct="1"
  explanation="Each is counted from its own baseline, 1951–1980 and 1961–1990; on 1961–1990 both are 1.18 °C."
/>

---
hideInToc: true
---

<MCQ
  question="`- matplotlib-base` with no version in `environment.yml`. What does a new environment get in a year?"
  :options="['The version installed today', 'The newest release of that day', 'The oldest release', 'An error']"
  :correct="1"
  explanation="A line without a version follows every release; only a pin names one version."
/>

---
hideInToc: true
---

<MCQ
  question="A `trend` passes the test with a line of 0.20 °C per decade. Which planted mistake can it still hold?"
  :options="['It returns °C per year', 'It uses the position in the list as the year', 'It returns the last value']"
  :correct="1"
  explanation="That line has no missing year, so position and year differ only by a constant: the slope is the same. Only a test with a gap catches it."
/>

---
hideInToc: true
---

<MCQ
  question="Two trends over the same 56 years: +0.2021 ± 0.0087 and +0.2067 ± 0.0086. How is the ± of their difference found?"
  :options="['√(0.0087² + 0.0086²) = 0.0122', '0.0087 + 0.0086 = 0.0173', 'From the scatter of the 56 yearly differences about their line: 0.0016', 'The smaller of the two: 0.0086']"
  :correct="2"
  explanation="Squares add for independent numbers. These two share the warm and the cold years, which cancel when each year is subtracted first."
/>
