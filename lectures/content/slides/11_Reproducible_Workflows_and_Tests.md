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
**Ask:** who has opened a script of their own from a year ago and could not make it run?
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

# The Data: Two Analyses of the Global **Temperature**

<div class="grid-2 gap-md mt-sm">

<DataCard id="gistemp-v4" deck="p12" />

<DataCard id="hadcrut5-monthly" deck="p12" />

</div>

<div class="note-text mt-sm">An <strong>anomaly</strong>: a temperature minus the mean of a reference period: 1951–1980 (GISTEMP), 1961–1990 (HadCRUT5).</div>

<!--
**Say:** two teams, each with its own method and code, answer one question: how much warmer the Earth's surface is than it was. Every hand-in so far was one script and an environment file; today several scripts are put in a chain that one command runs.
**Do:** point at the two reference periods, and at `***` in GISTEMP's row of 2026.
**If asked:** HadCRUT5 starts in 1850, GISTEMP in 1880. The links open each data set's page; the files' own addresses are on the lecture page. GISTEMP's page states no licence; it asks to be cited with the date of access, with Lenssen et al. (2024).
(~3 min)
-->

---
hideInToc: true
---

# The Results Deleted and Rebuilt by One **Command**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ shasum -a 256 results/trends.txt
63f5d02d56033f9f…  results/trends.txt
$ rm -r results
$ bash rebuild.sh
...
7 tests passed
$ shasum -a 256 results/trends.txt
63f5d02d56033f9f…  results/trends.txt
```

</div>

<div class="card card-primary pad-compact">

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

</div>

<div class="note-text mt-sm">A <strong>checksum</strong>: one number computed from all the bytes of a file. The same bytes give the same number.</div>

<!--
**Ask:** what must another person have to get this line on their own laptop? Leave it open.
**Say:** the two teams differ by 0.0046 °C per decade, 2% of the trend; and the file was made again from nothing while you watched.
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

<div class="grid-3 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **1. Read**

</div>

<div class="card card-primary pad-compact">

## **2. Compute**

</div>

<div class="card card-primary pad-compact">

## **3. Call out**

</div>

</div>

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
**Do:** hand out the half-sheets (lecture page, "For the lecturer"): left half A, right half B; three minutes; write every number called out on the board, then click.
**Say:** the table is NASA's own row for 2026; `***` stands for a month not yet published. Procedure A does not say what to do with it, so the room gave more than one answer.
**Ask:** which sentence would you add to A?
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

<div class="note-text mt-md">Without the <code>if</code>: <code>ValueError: could not convert string to float: '***'</code>.</div>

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

<div class="note-text mt-sm">A <strong>workflow</strong>: a chain of files, each made from the ones before by one step. <code>data/raw/</code> is never edited.</div>

<!--
**Say:** the opening line came out of five steps. Each reads files and writes one; nothing is typed by hand in between. Everything in `results/` is written by a script.
**Ask:** if someone sends you only "0.0046", what would you need to check it?
(~2 min)
-->

---
hideInToc: true
---

# The Two Downloads and Their **Checksums**

<div class="card card-primary pad-compact table-compact mt-sm">

| | GISTEMP | HadCRUT5 |
|--|--|--|
| Address | `data.giss.nasa.gov/…/GLB.Ts+dSST.csv` | `metoffice.gov.uk/…/HadCRUT.5.2.0.0…monthly.csv` |
| The method's version | v4 | 5.2.0.0 |
| Downloaded | 17 December 2026 | 17 December 2026 |
| Bytes | 12 890 | 89 673 |
| sha256, first 16 digits | `013cf13e48b738c7` | `0374543a368f896c` |

</div>

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ curl -L -o data/raw/gistemp.csv \
    https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv
```

</div>

<div class="note-text mt-sm">Both files grow every month. The README records the date and the checksum.</div>

<!--
**Say:** a download is the one step the chain cannot repeat: next month the same address serves another file. So the two raw files are kept, never edited, with the day they were fetched.
**If asked:** the version in an address names the method, not the month: HadCRUT 5.2.0.0 ends in September 2026, GISTEMP in November.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Byte Sum of One Row, and the Row with One Digit **Changed**

<TextBytes mode="sum" src="p12_row" checksum-label="checksum: last byte of the sum" instruction="Change the last digit; read the sum and its last byte." class="fig-fill mt-sm" />

<div class="note-text mt-sm">The last byte of the sum: what is left after every whole 256. sha256 does the same job with 64 hexadecimal digits: <code>0374543a368f896c…</code></div>

<!--
**Do:** the row of December 2024 with its line end: 38 bytes, sum 1865 = 7 × 256 + 73, checksum 73. Press "1884487 → 1884488": sum 1866, checksum 74.
**Say:** a sum of bytes is a checksum one can do by hand; sha256 is the one used, because two different files practically never share it. Equal checksums: equal files.
(~1.5 min)
-->

---
hideInToc: true
---

# The Yearly Tables and the Rows They **Drop**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

## **yearly_gistemp.py**

| | |
|--|--|
| Reads | `data/raw/gistemp.csv` from line 2 |
| Keeps | `Year`, `J-D` |
| Drops | a row with `***` |

</div>

<div class="card card-primary pad-compact table-compact">

## **yearly_hadcrut.py**

| | |
|--|--|
| Reads | `data/raw/hadcrut5.csv`, 2121 months |
| Keeps | a year with 12 months |
| Drops | a year with fewer |

</div>

</div>

<div class="card card-primary pad-compact mt-sm">

## **What they print**

```text
147 rows read, 146 years kept, 1 dropped (2026: ***)
177 years read, 176 kept, 1 dropped (2026: 9 months)
```

</div>

<div class="note-text mt-sm">HadCRUT5's own annual file gives 2026 a value, 1.13 °C, from nine months, without a mark.</div>

<!--
**Say:** every step prints what it kept and what it dropped, with the reason. The two files mark an unfinished year in two ways: one with `***`, one not at all.
(~2 min)
-->

---
hideInToc: true
---

# The Years in Both **Tables**

<QuickCheck>
<template #task>

One table holds 1880–2025, the other 1850–2025. The years `baseline.py` can compare.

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

# The Baseline: the Mean of a Reference **Period**

<div v-click class="note-text">The <strong>baseline</strong> (reference period): the mean over a reference period. An anomaly: a temperature minus its baseline.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_baseline.svg">

<!--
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

<div class="note-text mt-sm">The mean: the sum of the values divided by how many there are, here 30.</div>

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

<div class="note-text">Mean difference over 146 years: 0.083 °C before, 0.009 °C after. The trends do not move.</div>

<TwoTeams src="p12_two_teams" mode="series" :year="2024" sync-id="series" class="fig-fill mt-sm" />

<!--
**Ask:** before the press: will the trend of GISTEMP change?
**Do:** opening state "own baselines": GISTEMP lies above, on average by 0.083 °C; point at 2024: 1.28 and 1.19. Press "both on 1961–1990": the readout shows 0.100 and 0.008 subtracted, the lines fall on each other, mean difference 0.009 °C, 2024: 1.18 and 1.18. The trends read +0.2021 and +0.2067 in both states.
**Say:** moving a baseline shifts a whole line up or down; it cannot tilt it.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Trend: the Slope of a Line Through 1970–**2025**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p12_two_teams_trend.svg">

<div>

<FormulaSteps steps="
  \text{rise} = 0.2021 \times 5.5
  = 1.11 °C
" />

<div class="card card-primary pad-compact table-compact mt-sm">

| °C per decade | trend |
|--|--|
| GISTEMP | +0.2021 ± 0.0087 |
| HadCRUT5 | +0.2067 ± 0.0086 |

</div>

<div class="note-text mt-sm">The fitted line: the smallest sum of squared misses. ±: one standard error, from the scatter about the line, 0.105 °C.</div>

</div>

</div>

<!--
**Say:** a miss is a point minus the line; the fit picks the slope that makes the squared misses add up to the least. GISTEMP's line rises 0.2021 °C per decade for 5.5 decades: 1.11 °C from 1970 to 2025. Its largest misses: 2024, 0.26 °C above; 1993, 0.16 °C below. `trend.py` computes the slope and writes the text file; `plot.py` draws this figure from the table and that file.
**If asked:** neighbouring years are not independent, so the published uncertainty of such a trend is larger than 0.0087. 1992 and 1993 followed the eruption of Pinatubo in June 1991, about 0.5 °C cooler (USGS).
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

<div class="note-text mt-sm"><code>set -e</code>: the first failing step stops the rest (its exit status is not 0).</div>

<!--
**Say:** the five steps in their order, in one file. Anyone with the folder types one line. Without `set -e` a failed step would let the next one read an old file.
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

<div class="note-text mt-md">Everything in <code>results/</code> is written by the scripts, so it can be deleted and written again.</div>

<!--
**Live:** in the prepared folder `two-teams` (lecture page, "For the lecturer"), the terminal at 18 pt: the two checksums, `rm -r results`, `bash rebuild.sh`, the checksums again.
**Do:** if the terminal fails, click through the recorded steps.
**Ask:** which folder must never be deleted? `data/raw`: the one thing the scripts cannot make.
**If asked:** the figure is left out of the comparison; its file differs from run to run though the picture is the same.
(~3.5 min)
-->

---
hideInToc: true
---

# The Seed of a Step That Draws at **Random**

<div class="card card-primary pad-compact table-compact mt-sm">

| Run | First years drawn | ± of GISTEMP's trend, °C per decade | sha256 of the file |
|--|--|--|--|
| no seed, run 1 | 1982, 1988, 2019, … | 0.0103 | `76963e03f00bd845…` |
| no seed, run 2 | 2005, 1999, 2014, … | 0.0097 | `92a415d3e466eae8…` |
| seed 2027, run 1 | <span v-click="1">1976, 1995, 1970, …</span> | <span v-click="1">0.0094</span> | <span v-click="1"><code>ba818f81bce68d1b…</code></span> |
| seed 2027, run 2 | <span v-click="2">1976, 1995, 1970, …</span> | <span v-click="2">0.0094</span> | <span v-click="2"><code>ba818f81bce68d1b…</code></span> |

</div>

<div class="note-text mt-md">±: the scatter of 1000 slopes, each of 56 years drawn from the 56, each put back. A <strong>seed</strong>: the number the draws start from.</div>

<!--
**Say:** another way to a ±, without a formula: draw 56 of the 56 years at random, a year may come twice; fit the line; do it 1000 times; the slopes scatter by about 0.010. The two runs without a seed answer alike, and no checksum can match.
**Ask:** before the clicks: the program is started with the number 2027, twice. What happens?
**Do:** click for run 1, click for run 2: the same years, the same ±, the same checksum.
**Say:** a computer's random numbers come from a rule, each from the one before; the seed is where the rule starts. A seed makes the digits repeat; it does not make them truer: seed 1 gives 0.0098. So the script names its seed, and a second seed is tried once: here the ± stays at 0.009 to 0.010.
**If asked:** these ± are a little above the 0.0087 of the trend's slide: the formula takes one scatter for all years, and the last 14 years scatter more about the line, 0.12 °C against 0.09 to 0.10.
**If asked:** 1000 draws leave the ± itself uncertain by about 2%, 0.0002. Python keeps the sequence of `random()` for a seed from version to version; 3.11 and 3.14 give this checksum.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Out-of-Date **Steps**

<div class="note-text">Out of date: an input, data or script, saved after the output.</div>

<StaleChain src="p12_chain" rules class="fig-fill mt-sm" />

<!--
**Do:** click `plot.py`: "saved at 10", later than `two_teams.svg`'s 9; press "run": only `plot.py` runs. Reset. Click `trend.py`, "run all": `trend` and then `plot`, because `plot.py` reads `trends.txt`. Reset. Click `yearly_hadcrut.py`, "run all": four steps run; `yearly_gistemp.py` does not.
**Say:** a step is out of date when one of its inputs was saved after its output. The panel writes the clicked step as a rule: input, output, script.
**Ask:** after an edit to `baseline.py`, which steps run?
(~3 min)
-->

---
hideInToc: true
---

# The Step That Does Not Rerun After a New **gistemp.csv**

<QuickCheck>
<template #task>

A new download replaces `data/raw/gistemp.csv`. The one step of the five not run again.

</template>
<template #answer>

`yearly_hadcrut.py`: no arrow leads to it from `gistemp.csv`.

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

<div class="note-text mt-md">The output file: the rule's <strong>target</strong>. The input files: its <strong>dependencies</strong>.</div>

<!--
**Say:** the same facts as one arrow of the diagram: what it reads, what it writes, which script. A tool that reads such rules draws the chain itself and runs only the out-of-date steps: Snakemake is one; Make is the oldest.
**If asked:** `rebuild.sh` reruns everything every time, which is fine while the whole chain takes a second.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Tests**

A fact known without the code, checked by the code on every run.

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

<div class="note-text mt-md">The bar over x, read “x bar”: the mean of the values.</div>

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

<div class="note-text mt-md"><code>assert</code> and a statement: when it is true, nothing happens; when it is false, the program stops.</div>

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

<div class="note-text mt-md">A <strong>test</strong>: the code run on an input whose answer is known, and an <code>assert</code> of that answer.</div>

<!--
**Ask:** before ▶: does it pass?
**Do:** press ▶: `AssertionError: 1.0474999999999999`.
**Ask:** is `mean` wrong, or the test?
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Size of the Difference Between the Computed Mean and **1.0475**

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_tolerance.svg">

<div class="note-text mt-sm">Close enough: the two numbers differ by at most the <strong>tolerance</strong>. 0.85 is stored as 0.84999999999999997780.</div>

<!--
**Say:** on a logarithmic axis each mark is ten times the one before. 0.85 has no exact form in bits; the computer keeps the nearest number it can, a hair below. Each of the four values is stored a hair off, and their sum is rounded once more. The code is right; `==` asks for more digits than a float can promise.
**If asked:** on Python 3.11 the same line passes: its `sum` returns exactly 4.19 (checked on 3.11.18).
(~2 min)
-->

---
hideInToc: true
---

# Compare Within a **Tolerance**

<div class="note-text">| |: the size of a number, its sign dropped; <code>abs</code> in Python. ≤: at most.</div>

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
**Say:** the tolerance is chosen far above the rounding, 10⁻¹⁶, and far below the last digit written, 0.0001 °C. 1.3967 is what a `mean` gives that divides by N − 1.
(~3 min)
-->

---
hideInToc: true
---

# A Test That Cannot Fail and a Test Seen to **Fail**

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
```

1.3967: the test stops it.

</div>

</div>

<div class="note-text mt-md">Worth a test: a count (146 years), a value by hand (1.0475), a mistake that happened once.</div>

<!--
**Say:** a test that has never failed may be checking nothing. Break the code on purpose once, see the test stop it, put the line back.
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

<div class="note-text mt-md">Made from the answer: 0.02 °C per year is 0.20 °C per decade. A method is tried first where the answer is known.</div>

<!--
**Say:** nobody knows the true trend of the Earth, so the real series cannot test `trend`. A series made from a chosen slope can: put 0.20 in, get 0.20 out. `trend(years, values)` returns °C per decade; its body is not on the slide, and the test does not need it.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Four Tests Run on a Trend Function with a Planted **Mistake**

<div class="note-text">Known answers: a line (0.20), a constant (0.00), the line plus 0.10 (0.20), the line without 2000 (0.20).</div>

<KnownAnswerTests src="p12_tests" class="fig-fill mt-sm" />

<!--
**Do:** "no mistake": passes 4 of 4, GISTEMP 0.2021. "Per year, not per decade": 1 of 4 (only the constant), GISTEMP 0.0202. "No constant term": 2 of 4, the constant returns 0.135 and the shifted line 0.227; GISTEMP 0.1556. "Position used as the year": 3 of 4, only the missing year catches it (0.205); GISTEMP still 0.2021, because no year is missing in the real table.
**Say:** each test catches some mistakes; the line alone lets two of the three through. The third mistake gives the right trend on the real table and waits for the first table with a gap.
**Ask:** which of the three mistakes would you have noticed from the GISTEMP number alone?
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

<div class="note-text mt-sm">The last line of <code>rebuild.sh</code> runs the tests; with <code>set -e</code> a failed test fails the rebuild.</div>

<!--
**Say:** four tests check one function on cases made by hand; three check the files against the numbers the README states. With `***` read as 0.0 in `yearly_gistemp.py`, the count next to it stops the rebuild, exit status 1. The end of the chain does not see it: `baseline.py` keeps only the years in both tables, HadCRUT5 has no 2026, so `anomalies.csv` still has 146 rows and the trend is still 0.2021. 0.00005 is half of the last digit written.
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
  machine="1.28 and 1.19 as published, 0.09 apart; on 1961–1990: 1.18 and 1.18, 0.001 to 0.003 apart; on other periods up to 0.03"
/>

<!--
**Say:** the question as a student types it, with the two files, in three new sessions. All three ran code, saw the two reference periods in the data unasked, and moved both series to 1961–1990: 1.18 and 1.18. All three then added that the difference is "0.00 to 0.03" depending on the period chosen.
**Ask:** which reference period is each of the machine's numbers on?
(~3.5 min)
-->

---
hideInToc: true
---

# Three Checks of the Machine's 2024 **Difference**

<MachineCheck part="check"
  verify="a series against itself plus 0.10 must give 0.00 in every year; both on 1961–1990: 1.18 and 1.18 °C"
  validate="the reference period of each number, named before the subtraction">

| The check | Must give | The three runs |
|--|--|--|
| The same code on GISTEMP and on GISTEMP + 0.10 | 0.00 °C in every year | not asked, not run |
| Both on 1961–1990: 0.100 and 0.008 subtracted | 1.18 and 1.18 °C | 1.18 and 1.18 in all three |
| The reference period of each number | named | named, read off the data |

</MachineCheck>

<div class="note-text mt-sm">A plain subtraction gives 1.28 − 1.19 = 0.09 °C: the offset of the two baselines, not a disagreement.</div>

<!--
**Say:** the first check is a known answer again: a series compared with itself must differ by nothing, whatever baseline it is on; a method that reports 0.10 there has measured the baseline. The machines' "up to 0.03" is true: the difference in one year depends on the period both are moved to, because the two series do not drift by the same amount; on 1991–2020 it is 0.029.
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
| `sum` of 0.85, 0.89, 1.17, 1.28 | 4.19 | 4.1899999999999995 |
| their mean | 1.0475 | 1.0474999999999999 |
| `== 1.0475` | `True` | `False` |
| `results/anomalies.csv`, sha256 | `ee916cac56fc181a…` | `b78354819c20b611…` |
| `results/trends.txt`, sha256 | `63f5d02d56033f9f…` | `63f5d02d56033f9f…` |

</div>

<div class="note-text mt-sm">Since 3.12, <code>sum</code> corrects floats for rounding: 68 of 146 rows of <code>anomalies.csv</code> change their last digit; 0.2067 stays 0.2067.</div>

<!--
**Say:** the same numbers, the same line of code, another last digit. The test of the mean with `==` failed here today and passes on a laptop with Python 3.11. An exact comparison of the table does not survive the upgrade; the four digits written in `trends.txt` do. The version of Python is part of the result.
**Ask:** which two things keep that test passing on both laptops? A tolerance, or the same Python on both.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Two Packages Asked For, and the Packages They **Bring**

<img class="fig fig-fill mt-sm" src="/figures/viz_p12_packages.svg">

<div class="note-text mt-sm">2 asked for; 80 installed on macOS and Windows, 86 on Linux. A <strong>dependency</strong>: what a step or a package needs before it can run.</div>

<!--
**Say:** a package names the packages it needs, each with a range of versions; they name theirs. The word is the one used for a step's input files: what must be there first. Nobody chose the grey squares.
**If asked:** counted by a dry-run solve of `python=3.14 matplotlib-base=3.11` on conda-forge, 17 December 2026.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Version One Line Installs, by the Date of the **Install**

<div class="note-text"><code>environment.yml</code>: the file conda makes the environment from. <code>=3.10</code>: every 3.10.x. A <strong>pin</strong>, <code>=3.10.8</code>: that version only.</div>

<VersionOnDate src="p12_releases" class="fig-fill mt-sm" />

<!--
**Ask:** before the last drag: which of the three lines gives the same program in a year?
**Do:** opening state, 1 December 2025: all three lines install 3.10.8. Drag the date to 30 April 2026 (or press that date's button): the line with no version and `=3.10` now get 3.10.9; the pin stays at 3.10.8. Drag to 17 December 2026: no version gets 3.11.2, `=3.10` gets 3.10.9, the pin 3.10.8.
**Say:** a line without a version follows every release; a range follows the releases inside it; a pin names one version. `conda list` prints the exact versions to pin.
**If asked:** 3.10.8 reads major 3, minor 10, patch 8. By the semantic-versioning convention a major release may break old code, a minor one adds, a patch fixes; Python and Matplotlib also change behaviour in minor releases, as `sum` did in 3.12.
(~3 min)
-->

---
hideInToc: true
---

# The Python That the Line python=3.14 **Installs**

<QuickCheck>
<template #task>

`- python=3.14`; conda-forge has 3.14.11 and 3.15.3. The version a new environment gets now, and after 3.14.12.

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
**Say:** the laptop's own environment holds everything ever installed into it. A new one, made from the file and nothing else, is the colleague's laptop, tried on your own. Step 2: the line `- matplotlib-base=3.11.2` added, the environment made again.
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

<div class="note-text mt-md">A commit: a recorded version of every staged file. A <strong>fresh clone</strong>: a new copy of the repository with nothing made in it yet.</div>

<!--
**Live:** in the folder of the earlier live slide; seconds, no network.
**Do:** after `ls`, point at the missing `results`; if the terminal fails, click through the recorded steps.
**Ask:** before `bash rebuild.sh`: will the checksum be the one of this morning?
**Say:** cloning a folder on the same laptop is the stranger's copy without the network: only what is in Git arrives.
(~3 min)
-->

---
hideInToc: true
---

# What Goes into **Git**

<div class="card card-primary pad-compact table-compact mt-sm">

| | In Git | Why |
|--|--|--|
| `data/raw/*.csv`, with date and checksums in the README | yes | the addresses serve other files next month |
| `scripts/*.py`, `rebuild.sh` | yes | they make every result |
| `environment.yml`, `README.md` | yes | what to install, how to run |
| `results/` | no | made by `rebuild.sh` |
| the conda environment | no | made from `environment.yml` |

</div>

<!--
**Say:** commit what cannot be made again, leave out what can. `.gitignore` names `results/`.
**If asked:** a raw file too large for Git stays where it was published; the README gives its address and checksum.
(~1.5 min)
-->

---
hideInToc: true
---

# A Result Tried in Another Folder, Laptop and **Year**

<div class="card card-primary pad-compact table-compact mt-sm">

| Another… | Tried with | Finds |
|--|--|--|
| folder | a fresh clone | a file never committed |
| laptop | an environment from `environment.yml` alone | a package never written down (Matplotlib) |
| year | pinned versions | a release that changes a digit: 1.0475 → 1.0474999999999999 |

</div>

<!--
**Say:** another person, another computer, a later time: each can be tried in a minute, on your own laptop.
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
| input | `results/gistemp.csv`, `results/hadcrut5.csv` | simulated events of a new model; the search's own data and background kept |
| script | `scripts/baseline.py` | the search's code in its environment, run by a workflow on REANA |
| output | `results/anomalies.csv` | a limit on the new model |
| when | – | searched in 2018 (79.8 fb⁻¹); run again in 2019 on a dark-Higgs model |

</div>

<div class="note-text mt-sm">Analysis preservation: code, workflow and environment kept so the analysis runs again. reana.io · analysispreservation.cern.ch · zenodo.org</div>

<!--
**Say:** ATLAS searched for dark matter with a Higgs boson decaying to two b quarks (ATLAS-CONF-2018-039). In 2019 the same analysis, kept with RECAST, was run on a model its authors had not looked at, a dark Higgs boson, and excluded mediator masses up to 3.2 TeV (ATL-PHYS-PUB-2019-032). The old search gave a new result without being written again.
**If asked:** CERN Analysis Preservation keeps the code, workflow and notes of the LHC collaborations; REANA runs CWL, Serial, Snakemake and Yadage workflows; Zenodo, launched by CERN in 2013, gives each version of a deposit its own identifier.
(~2.5 min)
-->

---
layout: section
hideInToc: true
---

# Data for **Others**

What a stranger needs in order to use a file, and what must not be published.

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
| Findable | an address; no identifier of the file | a version in the address; a DOI for the method paper |
| Accessible | HTTPS, no login | HTTPS, no login |
| Interoperable | CSV with a title line above the header; `***` | CSV with units in the column names |
| Reusable | no licence stated; cite the page and the paper; code published | Open Government Licence v3; method paper |

</div>

<div class="note-text mt-sm">Wilkinson et al. (2016), Scientific Data, doi:10.1038/sdata.2016.18.</div>

<!--
**Say:** four questions a stranger asks of a data set: can I find it, fetch it, read it, and am I allowed to use it. Both files could be fetched, read and reused on 17 December, which is why this lecture could be built on them. GISTEMP's table has an address but no permanent identifier, so "find" is answered only in part: the address may serve another file next month.
**Ask:** which of the four does your project folder answer so far?
(~3 min)
-->

---
hideInToc: true
class: room
---

# What Counts as Personal **Data**

<div class="grid-3 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **1. Read the row**

</div>

<div class="card card-primary pad-compact">

## **2. Hands up: personal?**

</div>

<div class="card card-primary pad-compact">

## **3. The answer**

</div>

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| Data | Personal? | Why |
|--|--|--|
| the two temperature files | <span v-click="1">no</span> | <span v-click="1">no person in them</span> |
| exam grades with names | <span v-click="2">yes</span> | <span v-click="2">the person is named</span> |
| grades with student numbers | <span v-click="3">yes</span> | <span v-click="3">the university can link the number</span> |
| a survey with age, postcode and sex | <span v-click="4">usually</span> | <span v-click="4">the three together can single out one person</span> |
| a photo of a face, a voice, a GPS track | <span v-click="5">yes</span> | <span v-click="5">each can identify a person</span> |
| the mean grade of 200 students | <span v-click="6">no</span> | <span v-click="6">nobody can be singled out</span> |

</div>

<div class="note-text mt-sm">“Any information relating to an identified or identifiable natural person”: GDPR, Article 4.</div>

<!--
**Do:** read each row aloud; a show of hands before each click; say the count of hands aloud. Expected: rows 3 and 4 split the room.
**Say:** most data in most fields has people in it. Such a file does not go into a public repository as it is. A row is personal as long as someone can link it back, with a key or with another table: row 4 needs no name for that.
**If asked:** the university's data protection officer answers questions on a real project; this slide is not legal advice.
(~5 min)
-->

---
hideInToc: true
---

# Grades with Student Numbers, Names **Removed**

<QuickCheck>
<template #task>

Grades with student numbers, no names. Into a public repository: yes or no?

</template>
<template #answer>

No: the university links each number to a person.

</template>
</QuickCheck>

<!--
(~1 min)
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

<div class="note-text mt-sm">An <strong>independent analysis</strong>: a second team doing the analysis alone, compared only at the end. The four words: The Turing Way.</div>

<!--
**Say:** the first cell can be reached in an afternoon and is a property of a folder. The two teams of today sit in the cell below it: independent in method, not in data, since both start from mostly the same thermometers.
**If asked:** the US National Academies' report of 2019 uses "reproducible" and "replicable" the same way; some older papers swap the two words.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Yearly Difference Between the Two **Teams**

<div class="note-text">HadCRUT5 minus GISTEMP. Both on 1961–1990: 0.04 °C apart in a typical year.</div>

<TwoTeams src="p12_two_teams" mode="difference" :starts="[1970, 1980, 1990, 2000]" sync-id="difference" class="fig-fill mt-sm" />

<!--
**Do:** opening state "own baselines": HadCRUT5 below GISTEMP in 137 of 146 years, mean −0.083 °C, 27 years within ± 0.05 °C, 50 inside the band. Press "both on 1961–1990": the bars scatter around zero, 104 of 146 within ± 0.05 °C, the largest +0.15 °C in 1937, inside the band in 128 of 146. Press "line from 1970": +0.0046 ± 0.0016 °C per decade; the differences scatter about it by 0.020 °C. Then 1980: +0.0009 ± 0.0020; 1990: −0.0056 ± 0.0026; 2000: −0.0097 ± 0.0036.
**Ask:** before 1990: will the sign stay?
**Say:** the slope of this line is the difference of the two trends, and it has a ± of its own. From 1970 it is 2% of the trend, from 2000 4%, with the other sign: the differences do not follow one line, so no single number says how the two teams drift apart. The start year is named beside the slope.
**If asked:** the band is HadCRUT5's own 95% interval for each year, from its annual file: 0.12 °C each way in 1880, 0.10 in 1950, 0.04 in 2024. The close agreement does not show that the thermometers are right: the teams use mostly the same ones (GHCN v4 and ERSST v5; CRUTEM5 and HadSST4), and a systematic error of theirs is in both series.
(~4 min)
-->

---
hideInToc: true
---

# The ± of the Difference Between the Two **Trends**

<div class="grid-2 gap-md mt-xs">

<div class="card card-primary pad-compact">

## **From the two trends, if independent**

σ₁, σ₂: their ±.

<FormulaSteps steps="
  \sigma = \sqrt{\sigma_1^2 + \sigma_2^2}
  = \sqrt{0.0087^2 + 0.0086^2}
  = 0.0122
  \text{ratio} = \frac{0.0046}{0.0122} = 0.4
" />

</div>

<div class="card card-primary pad-compact">

## **From the difference in each year**

<FormulaSteps steps="
  \sigma = \frac{\text{scatter}}{\sqrt{\sum (x_i − \bar{x})^2}}
  = 0.0087 \times \frac{0.0196}{0.1053}
  = 0.0016
  \text{ratio} = \frac{0.0046}{0.0016} = 2.9
" />

</div>

</div>

<div class="note-text mt-xs">Scatter: 0.0196 °C; GISTEMP's 0.1053. Same 56 years xᵢ, same root. Ratio: difference ÷ σ. 2024: both above their lines, +0.26, +0.23 °C.</div>

<!--
**Say:** left: σ₁ and σ₂ are the ± of the two trends; for two independent numbers the squares add, for a difference as for a sum. The ratio is then 0.4: nothing to see. But a warm year is warm in both series: in 2024 both stand above their lines, by 0.26 and 0.23 °C. The two misses are not independent, and most of each cancels in the subtraction.
**Say:** right: subtract first, year by year, then fit. The ± of a slope is the scatter about the line over the root of the summed squares of the years' distances from their mean. Both fits use the same 56 years, so the root is the same, 121 years, and σ goes as the scatter: 0.0196 °C about the line of the differences, 0.1053 °C about GISTEMP's own. Now the ratio is 2.9.
**Ask:** which card describes these data? The second: it uses that the years are the same.
**If asked:** the check on GISTEMP: 0.1053 ÷ 121 = 0.00087 °C per year, 0.0087 per decade. Neighbouring years are alike too: a year's miss and the next year's correlate with r = 0.51, so the 56 years count as about 18; the σ becomes 0.0028 and the ratio 1.6 (For the Curious).
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Difference of the Trends from a Fresh **Clone**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p12_chain_parallel.svg">

<div class="card card-primary pad-compact table-compact">

## **HadCRUT5 − GISTEMP**

| Line | °C per decade |
|--|--|
| 1970–2025 | +0.0046&nbsp;±&nbsp;0.0016 |
| 1990–2025 | −0.0056&nbsp;±&nbsp;0.0026 |

| Checked by | Result |
|--|--|
| a&nbsp;fresh&nbsp;clone | the same checksum |
| seven&nbsp;tests | 7 of 7 pass |
| a&nbsp;second&nbsp;team | 0.04 °C apart on one baseline |

</div>

</div>

<div class="note-text mt-sm">1970–2025, a year like the one before counted: ± 0.0028 (For the Curious). No arrow joins the two yearly steps: either may run first.</div>

<!--
**Say:** the answer to the opening question: the raw files with their date and checksum, the scripts and their order, the environment file with pins, the tests, all committed. The number the opening file gave without a ± has one now: +0.0046 ± 0.0016 from 1970, 1.6 to 2.9 of its ±, and the other sign from 1990. The rebuild makes the number repeat; it does not decide what the number shows.
**Say:** the clone and the seven tests are verification: the steps repeat and return their known answers. The second team, with its own data, is the one row that is validation.
**Say:** five of the seven tests were seen to fail today. The two yearly tables do not depend on each other; steps like these can run at the same time. How long a step runs depends on how many rows it reads, and on how it searches and sorts them.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Files | write an analysis as a chain of files that one command rebuilds; say which steps are out of date after an edit; name the seed of a step that draws at random; move two series to one baseline before comparing them |
| Tests | check a function against a known answer within a tolerance, and see the test fail once |
| Environments | pin versions, and rebuild in a fresh environment and a fresh clone |
| Others | say whether a file can be found, fetched, read and reused, and whether it is personal data; say what stayed the same when a result was obtained again; give a difference its own ± and its start year |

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

<div class="note-text mt-md">“sum() now uses Neumaier summation to improve accuracy and commutativity when summing floats”: What's New in Python 3.12.</div>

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

<div class="note-text mt-md">Exact on any line, so it passes all four known-answer tests. What separates the two methods is the ±.</div>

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

<div class="note-text mt-md">Without the two arguments, Python on Windows before 3.15 writes the second row on a Lithuanian laptop. <code>data/raw/*.csv -text</code> in <code>.gitattributes</code> keeps the raw files' bytes.</div>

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

<div class="note-text mt-md">GitHub Actions and GitLab CI are two services that do this; the fresh clone of the lecture, run by a machine on every commit.</div>

---
hideInToc: true
---

# The System Too: **Containers**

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

<div class="note-text mt-md">GDPR: the EU's General Data Protection Regulation, in force since 25 May 2018.</div>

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
