---
layout: cover
title: "Python and Environments"
aims: [automation, reproducibility]
---

<!--
**If late, skip in this order:** slide 9, slide 30, the demo on slide 44 (saves 7.5 min).
**Before the lecture:** five cards and two sheets, `total` and `count`, with a marker (slide 20); a terminal in Miniforge's `base` with the `analysis` environment made (slide 48).
**Say:** no Python is assumed. One program is written line by line on one data file; then its functions go into a file of their own, a module, and Python with its packages into a folder of its own, an environment.
(~1 min)
-->

---
layout: quote
hideInToc: true
---

# Programs must be written for people to read, and only incidentally for machines to **execute**.

Harold Abelson and Gerald Jay Sussman, *Structure and Interpretation of Computer Programs*, preface to the first edition

<!--
**Say:** a program is written for a reader first: the next person, or ourselves in a year. Today's program is short enough to read aloud.
(~1 min)
-->

---
hideInToc: true
---

# The Data: Mauna Loa Monthly **CO₂**

<DataCard id="co2-mlo" deck="p4" />

<!--
**Say:** a typed command starts a program that someone else wrote. Today the program is ours, and it reads this file line by line.
**Say:** NOAA is the United States' ocean and atmosphere agency, Scripps an oceanography institute in California. 867 lines: 41 lines of notes that start with `#`, one header, 825 months from March 1958 to November 2026. Fetched on 21 December 2026; NOAA adds a row a month.
**Do:** point at `-9.99` in the row: the mark for "no information".
**If asked:** two months that NOAA interpolated (December 1975, April 1984) have `unc` 0.00 and `sdev` −9.99. After the 2022 eruption seven months, December 2022 to June 2023, come from Maunakea (the file's header).
(~3 min)
-->

---
hideInToc: true
class: fill
clicks: 1
---

# The Rise of CO₂ in the First and the Last **Decade**

<img v-if="$clicks < 1" class="fig fig-fill mt-sm" src="/figures/viz_p04_co2_record_first.svg">
<img v-else class="fig fig-fill mt-sm" src="/figures/viz_p04_co2_record.svg">

<div class="note-text">8.6 ppm in the first ten years<span v-if="$clicks >= 1">, 26.3 ppm in the last ten</span>.</div>

<!--
**Ask:** the record runs to 2026. At the pace of its first ten years, where is it in 2025? 8.6 ppm in ten years is 57 ppm in 66: about 373. Each writes down a guess: higher, lower or the same.
**Do:** click: 427.35 ppm, 54 above the straight line. The last ten years rose 26.3 ppm.
**Ask:** how would another person get these two numbers from the file, in a spreadsheet and in a script? Left open; slide 53 answers it, file by file.
**Say:** a script is a text file of steps the computer runs. The zigzag is the year: plants take CO₂ up in the northern summer. The four points are yearly means.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# A Spreadsheet and a **Script**

One column, averaged by a spreadsheet's formula.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: demo
---

# The Mean of `sdev` in a **Spreadsheet**

<div class="note-text"><code>sdev</code> is how much the days of one month differ, in ppm.</div>

<AverageWithMark src="p4_co2" :script="false" class="fig-fill mt-sm" />

<div v-click class="note-text mt-sm">1974: (4 × (−9.99) + 2.64) ÷ 12 = −3.11. The eight measured months: 2.64 ÷ 8 = 0.33.</div>

<!--
**Say:** the opening's column, `average`, has no marks. `sdev` has 196 in the whole file, so it shows what a formula does with them.
**Ask:** the measured cells lie between 0.22 and 0.47. Between which two numbers must their mean lie? The same two.
**Do:** AVERAGE: −3.11.
**Ask:** can days differ by less than nothing? No; so which cells did the formula use? All twelve.
**Do:** AVERAGEIF, which averages only the cells above 0: 0.33.
**Do:** the switch "whole column": −1.99 and 0.51.
**Say:** a spread cannot be negative; the sheet gave −1.99 with no warning. Below 0 means no information (Scripps, to April 1974) or a month NOAA interpolated, filled in from other months.
**Do:** click for the arithmetic: −39.96 + 2.64 = −37.32, over 12.
**Say:** the whole column: 196 marks add −1958.04, the 629 measured months +319.84; −1638.20 ÷ 825 = −1.99.
**If asked:** rows 233 to 244 are the months of 1974. Some spreadsheets write `,` between arguments; a Lithuanian system may not read `315.71` as a number.
(~4 min)
-->

---
hideInToc: true
---

# The Old `.xls` Format Holds 65 536 **Rows**

<div class="card card-primary pad-compact table-compact mt-md">

| | Old `.xls` | `.xlsx` |
|--|--|--|
| Bits for the row number | 16 | 20 |
| Rows | 2¹⁶ = 65 536 | 2²⁰ = 1 048 576 |

</div>

<!--
**Say:** a second way a sheet loses data: its rows are numbered in bits, each a 0 or a 1. 16 bits give 2¹⁶ = 65 536 patterns, so a row number of 16 bits stops at row 65 536. A row past it is not stored.
(~1 min)
-->

---
hideInToc: true
---

# 15 841 COVID-19 Cases Left Out of England's **Figures**

<div class="stat-grid mt-lg" style="grid-template-columns: repeat(2, 1fr)">
  <div class="stat"><span class="stat-num">15 841</span><div class="stat-label">positive cases left out</div></div>
  <div class="stat"><span class="stat-num">8</span><span class="stat-unit">days</span><div class="stat-label">25 Sep to 2 Oct 2020</div></div>
</div>


<!--
**Say:** the sheet showed a full table and a total; the rows past the limit were not there. Public Health England's statement names "the maximum file size"; the press named the old `.xls` row limit of the slide before.
**If asked:** PHE, statement of 4 October 2020; The Register, 5 October 2020.
(~1.5 min)
-->

---
hideInToc: true
---

# Spreadsheet Errors in Published **Research**

<div class="card card-primary pad-compact table-compact mt-md">

| What | When | How many |
|--|--|--|
| Gene names shown as dates, `SEPT2` as `2-Sep` | 2016 | 704 of 3597 papers |
| Human genes renamed for this reason | 2019 | 27 |
| A mean over rows 30 to 44, meant 30 to 49 | 2010, found 2013 | one of three errors |

</div>

<!--
**Skip if late.**
**Say:** each error was found years later, by people who had the file. The third is by the economists Reinhart and Rogoff: mean growth of countries with public debt above 90% of a year's output, −0.1%; with all three errors corrected, 2.2%. The rows left out are one of the three.
**If asked:** Ziemann, Eren and El-Osta, Genome Biology 17 (2016) 177; genes renamed April to October 2019, rule published August 2020 (Bruford and others, Nature Genetics 52, 754–758); Herndon, Ash and Pollin, PERI working paper 322 (2013).
(~2.5 min)
-->

---
hideInToc: true
---

# `AVERAGE` over a Column with a **Mark**

<QuickCheck>
<template #task>

`ndays` of 1974: four cells −1, eight adding to 189 days. `AVERAGE`?

</template>
<template #answer>

(189 − 4) ÷ 12 = 15.4 days. Without the marks, 189 ÷ 8 = 23.6.

</template>
</QuickCheck>

<!--
**Say:** `ndays` is the number of days measured in a month. 15.4 days is a possible answer, so this mean does not look wrong; −1.99 ppm did.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Steps of a **Program**

From one value to the rise per decade.

<!--
(~0.5 min)
-->

---
class: fill
hideInToc: true
---

# A Typed Command Starts **Python**

<img class="fig fig-fill mt-sm" src="/figures/viz_p04_command_starts.svg">

<!--
**Say:** the shell, the program that reads what is typed in the terminal (its window), starts the program `python`; `python` first checks that the whole of `rise.py` reads as Python, then runs it from the top, one line at a time; what it prints comes back to the terminal. A script is a text file of steps.
(~1.5 min)
-->

---
hideInToc: true
---

# A Name for a **Value**: `=`

````md magic-move {lines: true}
```py
first = 315.71              # March 1958, ppm
```
```py
first = 315.71              # March 1958, ppm
highest = 432.34            # May 2026
```
```py
first = 315.71              # March 1958, ppm
highest = 432.34            # May 2026
print(highest - first)      # 116.63
```
````

<div class="card card-primary pad-compact mt-md">

| | |
|--|--|
| `=` | works out the right side, then puts the name on it |
| `#` | the rest of the line is for the reader |
| `print(…)` | a **function** that writes its input, given in brackets, to the terminal |

</div>

<!--
**Ask:** what does `print(first)` show, the word or the number?
**Say:** the number, 315.71: a name stands for its value. `print` is the first function: its name, then its input in brackets. The next one, `len`, also gives a result back.
(~2 min)
-->

---
hideInToc: true
---

# A `list`: Values in **Order**

````md magic-move {lines: true}
```py
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
print(year_1959[0])       # 315.58
```
```py
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
print(year_1959[0])       # 315.58
print(year_1959[4])
```
```py
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
print(year_1959[0])       # 315.58
print(year_1959[4])       # 318.29
print(len(year_1959))     # 12
```
````

<div class="note-text mt-sm">Positions count from 0. <code>len(…)</code> gives the number of items.</div>

<!--
**Say:** the twelve monthly means of 1959 in ppm, January first.
**Ask:** on the first click: which number will position 4 print? Counted from 0 it is the fifth, on the next click: 318.29, May, the highest of the year.
**Say:** `len(year_1959)` stands for the number it gives back, 12; `print` then shows it. The inner brackets are worked out first.
(~2.5 min)
-->

---
hideInToc: true
---

# A Number Read from a File Is **Text**

````md magic-move {lines: true}
```py
line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"
parts = line.split(",")
print(len(parts))         # 8
```
```py
line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"
parts = line.split(",")
print(len(parts))         # 8
print(parts[3])           # 315.71
```
```py
line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"
parts = line.split(",")
print(len(parts))         # 8
print(parts[3])           # 315.71
print(parts[3] + "1")
```
```py
line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"
parts = line.split(",")
print(len(parts))         # 8
print(parts[3])           # 315.71
print(parts[3] + "1")     # 315.711
```
````

<div class="card card-primary pad-compact table-compact mt-sm">

| character | `3` | `1` | `5` | `.` | `7` | `1` |
|--|--|--|--|--|--|--|
| its byte, as two hex digits | 33 | 31 | 35 | 2E | 37 | 31 |

</div>

<div class="note-text mt-sm"><code>line.split(",")</code> is a method, a function of the text written after a dot.</div>

<!--
**Say:** a file holds bytes, groups of eight bits; each character here is one byte, and `3` is the byte 33 in hexadecimal, base 16. `split` cuts the line at each comma into a list of 8 texts.
**Ask:** on the second click: what does the last line print? The next click shows `315.711`: six characters and one more, not yet a number.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Text to Number: `float()`

<div class="note-text"><code>str</code> is text, <code>float</code> a number, <code>int</code> a whole number. <code>int("1958") + 1</code> gives <code>1959</code>.</div>

<PlusTypes src="p4_plustypes" class="fig-fill mt-sm" />

<!--
**Ask:** March and April 1958 as read from the file, 315.71 and 317.45: what does `+` give? Not 633.16.
**Do:** "+" with both as read: `'315.71317.45'`, two texts end to end.
**Do:** left "float(…)", "+": TypeError.
**Do:** right "float(…)", "+": 633.16.
**Do:** "1", "+": 316.71.
**Say:** a TypeError means the operation does not fit these kinds of value. A spreadsheet reads the gene name `SEPT2` as a date; `float` stops with an error that quotes the text.
**If asked:** left "as read" with "1" gives TypeError again; "average" gives ValueError from `float()`. `'…'` and `"…"` write the same text.
(~3 min)
-->

---
hideInToc: true
---

# What `+` Does with Text and with **Numbers**

<QuickCheck>
<template #task>

What do `"-9.99" + "1"` and `float("-9.99") + 1` give?

</template>
<template #answer>

The first gives the text `-9.991`, the second the number −8.99.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# Add One to a **Count**: `count = count + 1`

````md magic-move {lines: true}
```py
count = 0
count = count + 1
print(count)   # 1
```
```py
count = 0
count = count + 1
count = count + 1
count = count + 1
print(count)
```
```py
count = 0
count = count + 1
count = count + 1
count = count + 1
print(count)   # 3
```
````

<div class="card card-primary pad-compact mt-md">

The right side is worked out first, with the value `count` has now.

</div>

<!--
**Do:** the room says the value of `count` aloud at each line: 0, 1, 2, 3.
**Say:** the same name on both sides of `=`: the old value goes in, the new one comes out, and the name moves to the result. It is not an equation.
(~1.5 min)
-->

---
hideInToc: true
---

# `for`: Once for Each **Item**

```py {monaco-run} {autorun:false}
cells = [0.31, 0.37, 0.24, 0.31, 0.47]
for value in cells:
    print(value)
```

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| `for ... :` | the line ends with `:` |
| the block | indented by 4 spaces, run once per item |
| `value` | names each item in turn |

</div>

<!--
**Say:** five `sdev` values, May to September 1974.
**Ask:** how many lines does it print? Five.
**Do:** press ▶ after the room answers.
(~2.5 min)
-->

---
hideInToc: true
class: room
---

# Three Students Run the **Loop**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Reader**

Says the next value.

</div>

<div class="card card-primary pad-compact">

## **2. `total`**

Adds it, says the new total.

</div>

<div class="card card-primary pad-compact">

## **3. `count`**

Adds one.

</div>

</div>

<!--
**Props:** five cards, 0.31, 0.37, 0.24, 0.31, 0.47; two sheets labelled `total` and `count`; a marker.
**Do:** three volunteers: a reader with the cards, two who write each new value on their sheet, both starting at 0.
**Do:** the room says each total first: 0.31, 0.68, 0.92, 1.23, 1.70; count 5.
**Say:** a start value before the loop, an update inside it, the result after it.
(~5 min)
-->

---
hideInToc: true
---

# The Mean of Five Values: Total ÷ **Count**

<FormulaSteps steps="
  \text{mean} = \frac{\text{total}}{\text{count}}
  = \frac{0.31 + 0.37 + 0.24 + 0.31 + 0.47}{5}
  = \frac{1.70}{5}
  = 0.34 \,\text{ppm}
" />

<div class="note-text mt-md">Add every value, divide by how many.</div>

<!--
**Say:** the two sheets of the room, one divided by the other.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# The Loop, Turn by **Turn**

<TraceLoop src="p4_co2" values="year_1959" unit="ppm" class="fig-fill mt-sm" />

<div class="note-text mt-sm"><code>round(x, 2)</code> keeps 2 decimals of the number.</div>

<!--
**Do:** "step": 315.58.
**Do:** "step": 632.07; the room says it first.
**Ask:** the lowest month is 313.33, the highest 318.29. What will the mean be near? About 316.
**Do:** "run": printed `12 315.98`.
**Say:** the two sheets of the room are two names; the lit lines are the ones this turn ran.
**If asked:** unrounded, the second total prints 632.0699999999999: a float is rounded.
(~3 min)
-->

---
hideInToc: true
---

# The Mean of the Twelve **Months** of 1959

<FormulaSteps mode="morph" steps="
  \text{mean} = \frac{\text{total}}{\text{count}}
  \text{mean} = \frac{315.58 + 316.49 + \ldots + 315.58}{12}
  \text{mean} = \frac{3791.78}{12}
  \text{mean} = \frac{3791.78}{12} = 315.98 \,\text{ppm}
" />

<div v-click class="mt-md">

```py {monaco-run} {autorun:false}
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
total = sum(year_1959)      # about 3791.78
count = len(year_1959)      # 12
mean = total / count        # about 315.98
print(round(mean, 2))       # 315.98
```

</div>

<!--
**Do:** click to show the code, press ▶: `315.98`.
**Say:** `sum` and `len` come with Python; the loop is what they do. One function a line, each result with its name. This is the 315.98 of the opening figure.
**If asked:** unrounded, `sum` gives 3791.7799999999997, and the mean is 315.9816666666666; the loop's mean is 315.9816666666667: the last digit of a float.
(~3 min)
-->

---
hideInToc: true
---

# A Condition Is True or **False**: `if`

<div class="grid-2 gap-md mt-sm">

````md magic-move {lines: true}
```py
value = -9.99
print(value < 0)        # True
print(value == -9.99)   # True
if value < 0:
    print("a mark")     # a mark
```
```py
for value in [-9.99, 0.31, 0.37]:
    if value < 0:
        continue
    print(value)        # 0.31, 0.37
```
````

```text
co2_mm_mlo.csv, lines 33–35:
# Missing months have been interpolated,
  for NOAA data indicated by negative stdev
# and uncertainty. We have no information
  for SIO data about Ndays, stdv, unc
# so that they are also indicated by
  negative numbers
```

</div>

<div class="note-text mt-sm"><code>==</code> asks whether two values are equal. <code>continue</code> skips the rest of the block and takes the next item.</div>

<!--
**Say:** the rule for the mark comes from the file's own header. SIO is Scripps. Negative `sdev`: no information (Scripps, to April 1974) or an interpolated month (NOAA).
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Mean of `sdev` With and **Without** the `if`

<TraceLoop src="p4_co2" values="sdev_1974" name="cells" unit="ppm" with-if class="fig-fill mt-sm" />

<!--
**Ask:** the same twelve cells, no `if`: what will it print? The sheet's −3.11.
**Do:** "run", switch off: `12 -3.11`.
**Ask:** with the `if`: where will `count` stop? At 8.
**Do:** "with the if", then "step": the first item is a mark, `continue` lit, no row added.
**Do:** "run": `8 0.33`.
**Say:** the sheet's two formulas, with the rule visible. Python prints the minus as a hyphen.
(~3 min)
-->

---
hideInToc: true
---

# Read a File Line by **Line**: `open`

<div class="grid-2 gap-md mt-md">

```py
count = 0
for line in open("co2_mm_mlo.csv"):
    count = count + 1
print(count)
```

<div v-click class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ python count.py
867
```

</div>

</div>

<div v-click="1" class="note-text mt-sm">41 notes + 1 header + 825 months = 867 lines</div>

<!--
**Say:** `open` hands the loop one line of text at a time.
**Ask:** the file holds 825 months. What will the script print? The click shows 867: the notes and the header are lines too.
**If asked:** the browser's Python cannot read a file on this laptop, so the output is recorded.
(~3 min)
-->

---
hideInToc: true
---

# Skip the **Lines** That Start with `#`

````md magic-move {lines: true}
```py
count = 0
for line in open("co2_mm_mlo.csv"):
    if line.startswith("#"):
        continue
    count = count + 1
print(count)    # 826
```
```py
count = 0
for line in open("co2_mm_mlo.csv"):
    if line.startswith("#"):
        continue
    parts = line.split(",")
    year = int(parts[0])
    count = count + 1
print(count)
```
```py
count = 0
for line in open("co2_mm_mlo.csv"):
    if line.startswith("#"):
        continue
    parts = line.split(",")
    year = int(parts[0])
    count = count + 1
print(count)
# ValueError: invalid literal for int()
# with base 10: 'year'
```
```py
count = 0
for line in open("co2_mm_mlo.csv"):
    if line.startswith("#"):
        continue
    if line.startswith("year"):
        continue
    parts = line.split(",")
    year = int(parts[0])
    count = count + 1
print(count)    # 825
```
````

<div v-click="2" class="note-text mt-sm">A traceback shows where Python stopped. Its last line says why.</div>

<!--
**Ask:** 826 is one more than 825: which line is left? The header.
**Ask:** on the first click: what will `int` do with the header? It stops, on the next click.
**Say:** the last line: `int` cannot make a whole number of the text `year`; base 10 is decimal. `startswith` is a method of the text, like `split`.
(~3 min)
-->

---
hideInToc: true
---

# The **Line** That Holds January 1974

<QuickCheck>
<template #task>

41 `#` lines, the header, then months from March 1958. January 1974 is on line:

</template>
<template #answer>

41 + 1 + 10 + 15 × 12 = 232 lines before it: 233.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# All 825 Rows in One **List**

```py {1,5-6}
rows = []
for line in open("co2_mm_mlo.csv"):
    ...
    parts = line.split(",")
    rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
print(len(rows), rows[0], rows[824])
```

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ python rows.py
825 [1958, 315.71, -9.99] [2026, 429.18, 0.55]
```

</div>

<!--
**Say:** the two `if` tests stand as `...`. Each row is a small list: the year, the monthly mean, its `sdev`. `append` is a method of the list: it adds one item at the end.
(~2 min)
-->

---
class: fill
hideInToc: true
---

# 825 Months in Rows of **Twelve**: `//` and `%`

<div class="grid-side gap-md mt-sm fig-fill">

<div>
<img v-if="$clicks < 2" class="fig fig-fill" src="/figures/viz_p04_months_grid.svg">
<img v-else class="fig fig-fill" src="/figures/viz_p04_months_grid_years.svg">
</div>

<div>

<FormulaSteps steps="
  825 = 68 \times 12 + 9
" />

```py
print(825 // 12, 825 % 12)   # 68 9
```

<div class="note-text mt-sm"><code>%</code> gives what is left after every whole 12 is taken out.</div>


</div>

</div>

<!--
**Skip if late.**
**Do:** second click: the same months coloured by calendar year.
**Say:** `//` counts the whole rows, `%` gives the 9 left over. The record starts in March, so a row of twelve holds months of two years: a yearly mean has to pick its rows by the year.
(~2 min)
-->

---
hideInToc: true
---

# The Input and the Result of a **Function**

<div class="card card-primary pad-compact mt-md">

| Call | Input | Result |
|--|--|--|
| `len(year_1959)` | a list | <code v-click="1">12</code> |
| `float("315.71")` | a text | <code v-click="1">315.71</code> |
| `round(315.9817, 2)` | a number; how many decimals | <code v-click="1">315.98</code> |
| `yearly_mean(rows, 1959)` | the 825 rows; a year | <code v-click="2">315.9816666666667</code> |

</div>

<div v-click="2" class="note-text mt-sm">Python has no <code>yearly_mean</code>, so we write it.</div>

<!--
**Ask:** what goes in and what comes out, line by line? The first click shows three results.
**Say:** a function is known by its input and its result. The last row is the one this question needs: the rows and a year in, that year's mean out, on the second click.
(~1.5 min)
-->

---
hideInToc: true
---

# The Yearly Mean as a **Function**: `def`

````md magic-move {lines: true}
```py
total = 0.0
count = 0
for row in rows:
    if row[0] == 1959:
        total = total + row[1]
        count = count + 1
print(round(total / count, 2))             # 315.98
```
```py
def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count

print(round(yearly_mean(rows, 1959), 2))   # 315.98
```
```py
def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count

print(round(yearly_mean(rows, 1959), 2))   # 315.98
print(round(yearly_mean(rows, 2025), 2))   # 427.35
```
````

<div v-click="1" class="card card-primary pad-compact table-compact mt-sm">

| `year` is | rows added | `total`, `count` | `return` hands back |
|--|--|--|--|
| 1959 | 12 of 825 | 3791.78, 12 | 315.98 |
| <span v-click="2">2025</span> | <span v-click="2">12 of 825</span> | <span v-click="2">5128.19, 12</span> | <span v-click="2">427.35</span> |

</div>

<!--
**Say:** `def` names a block and its inputs; nothing runs yet. The call puts `rows` and 1959 on the names in the brackets, the block runs, and `return` hands the result back to the line that called.
**Do:** read the call across the table: 825 rows are looked at, 12 pass the `if`, 3791.78 ÷ 12 = 315.98.
**Ask:** what changes for 2025? One number in the call; the next click shows it.
**If asked:** the table is rounded; `return` hands back 315.9816666666667.
**If asked:** a year the file does not have ends in `ZeroDivisionError`: no row matched, so `count` stays 0.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# A Ten-Year Step Along the Yearly **Means**

<div class="note-text">67 yearly means, 1959–2025. A step is the mean <em>n</em> years later minus the start year's mean.</div>

<RiseStep src="p4_co2" :from="1959" :years="10" unit="ppm" y-label="yearly mean CO₂ (ppm)" class="fig-fill mt-sm" />

<!--
**Ask:** the first step is the smaller of the opening's two. Does each later start give more than the one before it? Drag and watch for a step that gets shorter: 1961 gives 8.68, less than the 8.77 of 1960.
**Do:** drag "from" to 1987: +14.57 ppm.
**Do:** drag on to 2015: +26.34 ppm, the largest of the 57 start years; 1959 gives the smallest.
**Do:** "1959", then "years" to 20: +20.86 ppm.
**Ask:** +20.86 ppm in 20 years, or +26.34 ppm in 10: which climbs faster? The second: 2.63 ppm a year against 1.04.
**Say:** a wider step rises more, so two steps are compared by rise over time.
(~3 min)
-->

---
hideInToc: true
---

# A Rate: Difference ÷ **Time**

<FormulaSteps steps="
  \text{rate} = \frac{\text{rise}}{\text{time}}
  = \frac{325 − 316}{1969 − 1959}
  = \frac{9 \,\text{ppm}}{10 \,\text{years}}
  = 0.9 \,\text{ppm per year}
" />

<div class="note-text mt-md">The yearly means of 1959 and 1969, in whole ppm.</div>

<!--
**Say:** round numbers first: 1959 and 1969 to the whole ppm. The unit is the rise's unit per the time's unit.
(~2 min)
-->

---
hideInToc: true
---

# The Rate in the First and in the Last **Decade**

<div class="grid-2 gap-md mt-md">

<FormulaSteps steps="
  \text{rate} = \frac{324.62 − 315.98}{10}
  = \frac{8.64}{10}
  = 0.86 \,\text{ppm per year}
" />

<FormulaSteps steps="
  \text{rate} = \frac{427.35 − 401.01}{10}
  = \frac{26.34}{10}
  = 2.63 \,\text{ppm per year}
" />

</div>

```py
(yearly_mean(rows, 1969) - yearly_mean(rows, 1959)) / 10
```

<div v-click class="note-text mt-sm">26.34 ÷ 8.64 = 3.05: the last ten years rose three times as fast as the first ten.</div>

<!--
**Say:** per decade 8.6 and 26.3 ppm, the numbers of the opening. Both rises took ten years, so their ratio is the ratio of the rates.
**If asked:** NOAA gives ± 0.12 ppm on a yearly mean (its file `co2_annmean_mlo.csv`). With the two errors independent, a rise has ± 0.17 ppm, a rate ± 0.02 ppm per year, and 3.05 is ± 0.06.
(~2.5 min)
-->

---
hideInToc: true
---

# The Rate from 1959 to **2025**

<QuickCheck>
<template #task>

315.98 ppm in 1959, 427.35 ppm in 2025. The rate over these 66 years?

</template>
<template #answer>

(427.35 − 315.98) ÷ 66 = 111.37 ÷ 66 = 1.69 ppm per year.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# The Rise per Decade, Asked of a **Machine**

<MachineCheck
  asked="Python for the rise of CO2 per decade"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="8.64 ppm (1959 to 1969) and 26.34 ppm (2015 to 2025), from 825 rows"
  machine="Runs 1 and 2: 8.1 and 26.2 ppm per decade, lines fitted inside 1960–1969 and 2020–2026, and 4.64 and 4.6 ppm, the change of the decade means from the 1950s to the 1960s. Run 3: 17, one line through all months."
/>

<div class="note-text mt-sm">The fitted line lies closest to the points of <code>deseasonalized</code>: 8.1 ppm is its climb in ten years. 8.64 ppm is 1969 minus 1959.</div>

<!--
**Say:** the prompt as a student writes it, with the file, in three new sessions; all three ran code. Two runs, of one model, fitted a line inside each calendar decade; the third, a smaller model, one line through all 825 months.
**Ask:** 8.64, 8.1 and 4.64 ppm for the first decade, and 17 for all of it. Which of them answer the question?
**Say:** 8.1 and 8.64 are two fair readings of "rise per decade": a slope from the 120 months of 1960 to 1969, and a difference from 1959 to 1969. The prompt did not say which. The line also uses another column, `deseasonalized`, with the yearly cycle taken out; by hand we took `average`. 17 is one slope for the whole record and hides that the rise has tripled. 4.64 is for the checks. Run 1's own difference, 1960 to 1970, is 8.77.
(~4 min)
-->

---
hideInToc: true
clicks: 1
---

# Three Checks of the Machine's **Script**

<MachineCheck part="check"
  :class="{ 'check-held': $clicks < 1 }"
  verify="All 825 rows are read. The mean of 1959 by hand is 315.98 ppm."
  validate="A decade is 120 months. Two runs give the first 22, and all three give the last 83.">

| Check | By hand | Run 1 | Run 2 | Run 3 |
|--|--|--|--|--|
| Rows read | 825 | 825 | 825 | 825 |
| Months in the first and last calendar decade | 120, 120 | 22, 83 | 22, 83 | 120, 83 |
| Rise, 2015 to 2025 (ppm) | 26.34 | 26.34 | 26.34 | – |
| Mean of 1959 | 3791.78 ÷ 12 = 315.98 | – | 315.98 | 315.98 |

</MachineCheck>

<style>
.check-held :deep(.machine-check-line) { visibility: hidden; }
</style>


<!--
**Ask:** which row fails? The months per group: 22 and 83, not 120. The click writes it down.
**Say:** count the rows, then the months in each group, then one year by hand.
**Say:** the runs were not blind to it: runs 1 and 2 warned that the 1950s and the 2020s are not full decades, and run 2 printed 8.64 and 26.34 as well. The 4.64 still stood in their tables.
**If asked:** runs 2 and 3 print the 2025 mean, 5128.19 ÷ 12 = 427.35.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Machine's Decades Hold 22 and 83 **Months**

<div class="grid-2 gap-md mt-sm">

<FormulaSteps steps="
  1958 \,\text{//}\, 10 = 195
  195 \times 10 = 1950
" />

<div v-click="2">

<FormulaSteps at="3" steps="
  \text{1950s:} \; 10 + 12 = 22 \,\text{months}
  \text{2020s:} \; 6 \times 12 + 11 = 83 \,\text{months}
" />

</div>

</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p04_decades.svg">

<div v-click="4" class="note-text mt-sm">Runs 1 and 2: 4.64 and 4.6 ppm in 71 months. In 120 months: 4.64 ÷ 71 × 120 = 7.8 ppm.</div>

<!--
**Say:** `//` divides and keeps the whole number: `1958 // 10` is 195; times 10, 1950, the group's name. The clicks: 10 + 12 = 22 months, and 6 × 12 + 11 = 83.
**Say:** the two means differ by 4.64 ppm, and that is not the rise of ten years: a mean stands in the middle of its months, and the figure shows the middles 71 months apart, not 120.
**Do:** the last click scales it to 120 months.
**Say:** 7.8 ppm is near the 8.64 by hand.
**If asked:** the machine's line: `d["decade"] = (d["year"] // 10) * 10`.
**If asked:** the 7.8 takes the rise as a straight line; the climb is getting steeper, and the 22 months are not whole years.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# Modules and **Environments**

Where the program's functions and Python itself come from.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# A Module: a File of **Functions**, `co2.py`

````md magic-move {lines: true}
```py
# co2.py: read NOAA's monthly CO2 file

def read_rows(path):
    rows = []
    for line in open(path):
        ...
        rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
    return rows
```
```py
# co2.py: read NOAA's monthly CO2 file

def read_rows(path):
    rows = []
    for line in open(path):
        ...
    return rows


def yearly_mean(rows, year):
    total = 0.0
    count = 0
    ...
    return total / count
```
````

<!--
**Say:** a module is a `.py` file of definitions; it prints nothing. `read_rows` is the loop over the lines with its two `if` tests; `yearly_mean` is the function of the twelve months.
(~2.5 min)
-->

---
hideInToc: true
---

# Use the **Module**: `import co2`

```py
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
first = co2.yearly_mean(rows, 1969) - co2.yearly_mean(rows, 1959)
last = co2.yearly_mean(rows, 2025) - co2.yearly_mean(rows, 2015)
print(len(rows), round(first, 2), round(last, 2))
```

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ ls
co2.py  co2_mm_mlo.csv  rise.py
$ python rise.py
825 8.64 26.34
```

</div>

<!--
**Say:** the script has only the lines for this question; the reading of the file is in the module, written once. The dot again: `co2.read_rows` is the function `read_rows` of the module `co2`.
(~2.5 min)
-->

---
hideInToc: true
---

# A Second Script on the Same **Module**: `sdev_mean.py`

<div class="grid-main gap-md mt-sm">

````md magic-move {lines: true}
```py
total = 0.0
count = 0
for value in cells:
    if value < 0:
        continue
    total = total + value
    count = count + 1
print(count, round(total / count, 2))
```
```py
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
total = 0.0
count = 0
for row in rows:
    if row[2] < 0:
        continue
    total = total + row[2]
    count = count + 1
print(count, round(total / count, 2))
```
````

<div v-click="2" class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ python sdev_mean.py
629 0.51
```

</div>

</div>

<div v-click="2" class="note-text mt-sm">

Without the `if`, the script prints `825 -1.99`, the sheet's `AVERAGE`.

</div>

<!--
**Ask:** 825 rows, 196 marks: what will `count` be? 825 − 196 = 629.
**Say:** the sheet's −1.99 and the 0.51, now from the whole file. The rule for the mark is one line of this script; the module reads the file for both scripts.
**If asked:** 0.51 is the mean of 629 monthly spreads. To join spreads into one, their squares are averaged: the root of that mean is 0.55 ppm.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Traceback Through Two Files, Read **Upward**

<TracebackSteps src="p4_tracebacks" case="1" start="what,where" class="fig-fill mt-sm" />

<!--
**Skip if late.**
**Do:** it opens on the last line: `ValueError` in `co2.py`, line 9.
**Do:** click the frame above: called from `rise.py`, line 3.
**Say:** a frame is one entry of the traceback: a file and a line. The header test was taken out of `co2.py`; the script that called it is one frame up.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Where `import` Looks for a **Module**

<div class="note-text">Place 3 holds installed packages, code added to Python.</div>

<SearchOrder src="p4_search" place="place" labels="analysis:new environment,installed:after the install" class="fig-fill mt-sm" />

<!--
**Do:** `import co2`: place 1, `co2.py`.
**Do:** `import math`: place 2.
**Ask:** `import numpy`: in which place? Nowhere yet.
**Do:** `import numpy`: all three passed, `ModuleNotFoundError`.
**Do:** "after the install": place 3, `numpy`.
**Say:** the script's folder, the standard library (the modules that come with Python), the installed packages, in that order. pip is Python's own installer; an environment is one Python with the packages installed for it.
(~2.5 min)
-->

---
hideInToc: true
---

# The Package `uproot` and What It **Needs**

<div class="card card-primary pad-compact table-compact mt-md">

| uproot, on conda-forge | |
|--|--|
| Name and version | `uproot` 5.7.9 |
| Needs | `awkward` 2.4.6 or later, `numpy`, and five more |
| Added to a Python-only environment | <span v-click>21 packages, 29.5 MB (Linux)</span> |

</div>

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ conda install uproot
```

</div>

<div class="note-text mt-sm"><code>conda</code>, a package manager, installs from a channel, an online collection: here conda-forge.</div>

<!--
**Say:** a package is files with a name, a version and a list of what it needs. uproot reads the files of ROOT, the analysis program of CERN. The other five: `cramjam`, `fsspec`, `packaging`, `xxhash`, `typing_extensions`.
**Ask:** one package asked for, seven needed: how many are installed? 21, because each of the seven has its own list, and conda reads them all.
**If asked:** conda comes with Miniforge, an installer set to conda-forge. The count differs on macOS and Windows.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# An Environment: One Python and Its **Packages**

<div class="note-text"><code>base</code> comes with Miniforge. <code>conda create -n analysis python=3.14</code> makes another, a folder of its own.</div>

<SearchOrder src="p4_search" mode="python" place="place" class="fig-fill mt-sm" />

<!--
**Do:** "base", `python`: folder 1 of `PATH`, `…/bin`.
**Do:** `import numpy`: `ModuleNotFoundError`.
**Do:** "analysis": folder 1 is `…/envs/analysis/bin`, the same error.
**Do:** "analysis + install": place 3, `numpy`.
**Say:** Miniforge is the installer of Python and conda; `PATH` is the list of folders the shell searches for a program. A project gets its own Python and packages, so an upgrade for one cannot break another.
**Say:** an example: uproot 5.7.9 needs awkward 2.4.6 or later, uproot 4.3.7 needs awkward below 2. Place 3 is one folder and holds one `awkward`, so an old and a new analysis need two folders.
(~2.5 min)
-->

---
hideInToc: true
class: live
---

# Activation Puts the Environment **First** on `PATH`

<div class="grid-2 gap-md mt-md">

<div v-click class="card card-primary pad-compact">

## 💻 **zsh (Linux)**

```text
(base) $ echo $PATH | tr ':' '\n'
…/bin
…/condabin
/usr/local/bin
...
(base) $ type python
python is …/bin/python
```

</div>

<div v-click class="card card-primary pad-compact">

## 💻 **zsh (Linux)**

```text
(analysis) $ echo $PATH | tr ':' '\n'
…/envs/analysis/bin
…/condabin
/usr/local/bin
...
(analysis) $ type python
python is …/envs/analysis/bin/python
```

</div>

</div>

<div class="note-text mt-sm"><code>PATH</code> lists the folders the shell searches, first to last. <code>…</code> stands for Miniforge's folder.</div>

<!--
**Prepared:** a terminal in `base`, with `analysis` made.
**Live:** `echo $PATH | tr ':' '\n'` and `type python`; then `conda activate analysis` and the same two lines. The cards on the clicks are the fallback.
**Say:** `tr ':' '\n'` puts each folder on its own line; `type python` prints which file the shell would run.
**Ask:** the same word, `python`, typed twice: why does another program answer? The first folder of the list changed, and the shell takes the first `python` it finds.
**If asked:** the cards were recorded on Linux with zsh. On a Mac `…` is `/Users/<you>/miniforge3`; in Git Bash `/c/Users/<you>/miniforge3/envs/analysis/python`, without `bin`.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# The Machine's **Script** Stops in `analysis`

<TracebackSteps src="p4_tracebacks" case="2" choose start="what,where" class="fig-fill mt-sm" />

<!--
**Do:** it opens on what and where: `ModuleNotFoundError`, `machine_rise.py` line 2.
**Ask:** what has to change, the script or the environment? Either.
**Do:** "edit the script": `rise.py` prints `825 8.64 26.34`.
**Do:** "install into analysis": 115 packages; the script prints its fitted lines, 8.1 and 26.2.
**Say:** the script needs NumPy (arrays), pandas (tables) and Matplotlib (figures). The Python it was written in had NumPy; `analysis` does not. A changed environment has to be written down.
(~3.5 min)
-->

---
hideInToc: true
---

# Write the Environment **Down**: `environment.yml`

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ conda env export --from-history > environment.yml
```

On another laptop:

```text
$ conda env create -f environment.yml
```

</div>

````md magic-move
```yaml
name: analysis
channels:
  - conda-forge
dependencies:
  - python=3.14
```
```yaml
name: analysis
channels:
  - conda-forge
dependencies:
  - python=3.14
  - pandas
  - numpy
  - matplotlib
```
````

</div>

<!--
**Say:** the environment as a text file, kept beside the script: first as `rise.py` needs it; on the click, after the install for the machine's script. Only what was asked for is listed, not the 115. Python is held at 3.14; the three packages carry no version, so a rebuild next year takes the versions of that day. A version written after a name, as Python's is, would hold it.
**If asked:** delete the last line, `prefix:`, which names a folder on this laptop.
(~2 min)
-->

---
hideInToc: true
---

# What a `ModuleNotFoundError` on a Second Laptop **Means**

<QuickCheck>
<template #task>

Laptop 2 stops on `import uproot` with `ModuleNotFoundError`; laptop 1 runs it.

</template>
<template #answer>

Laptop 2 has another environment active, or `uproot` was never installed there.

</template>
</QuickCheck>

<!--
**Say:** first `type python`, to see which environment answers. Then activate the right one, or install `uproot` and write it into `environment.yml`.
(~1 min)
-->

---
hideInToc: true
class: cern
---

# A CMS Open Data Record Names Its **Software**

<div class="card card-primary pad-compact table-compact mt-md">

| | Record 6004 | Record 30522 |
|--|--|--|
| Data | CMS, 2012: 29 308 627 events, 2 279 files | CMS, 2016: 45 235 604 events, 29 files |
| Made with | release `CMSSW_5_3_7_patch5` | release `CMSSW_10_6_26` |
| Read with | release `CMSSW_5_3_32`, in a container image | “common ROOT and Python tools” |

</div>

<div class="note-text mt-sm">The records: opendata.cern.ch/record/6004 and opendata.cern.ch/record/30522.</div>

<!--
**Say:** CMS is an experiment at the LHC, CERN's collider, and these are two of its public data sets. An event is what it records of one crossing of the beams; a container image is a file that holds a system with its software. CMSSW is the software of CMS; a release is one numbered version of all of it. The record of 2012 names the release that reads it, as `environment.yml` names our Python. The record of 2016 needs no CMSSW: CMS's getting-started page for these files names uproot.
(~2 min)
-->

---
hideInToc: true
---

# The Rise and the Mean of `sdev`, Rebuilt from a Folder of Text **Files**

<div class="grid-2 gap-md mt-md">

<div v-click class="card card-primary pad-compact table-compact">

| File | What it writes down |
|--|--|
| `co2_mm_mlo.csv` | the data, as fetched on 21 December 2026 |
| `co2.py` | which lines are read: no `#` lines, no header |
| `sdev_mean.py` | which months count: `sdev` not below 0 |
| `rise.py` | which years are compared |
| `environment.yml` | the Python it ran on: 3.14 |

</div>

<div v-click class="card card-primary pad-compact">

## **A new environment, made from the file**

```text
$ conda env create -f environment.yml
...
$ conda activate analysis
$ python rise.py
825 8.64 26.34
$ python sdev_mean.py
629 0.51
```

</div>

</div>

<!--
**Ask:** back to the opening: which files does another person need to get 8.6 and 26.3, and what does each one settle? The click: the data file, because NOAA adds a row a month and revises recent ones, and four files of text.
**Say:** a sheet can work out the rise too, and its `AVERAGE` gave −1.99 for `sdev` without a word about the marks. In the folder each choice is a line someone can read.
**Do:** the second click: recorded on 1 January 2027 with a new install of conda and only these five files. The environment is made from its file, then one command rebuilds each number. The rise is 0.86 and 2.63 ppm a year, a factor 3.05.
**Say:** the changes to each of these files can also be recorded, as a history.
**If asked:** the two scripts need only Python; pandas, NumPy and Matplotlib are in the file for the machine's script. 138 packages were installed, on Linux.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Script | say why a sheet's `AVERAGE` gave −1.99 ppm for a spread, and a script 0.51 |
| Program | follow a loop's total and count, skip a mark with `if`, work out a rate: 0.86 and 2.63 ppm per year |
| Environments | say where `import` looks, and write an environment down |

</div>

<!--
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Second examples, for after the lecture.

---
hideInToc: true
class: demo
---

# A Mean over 12 Months Removes the Yearly **Cycle**

<div class="note-text">Window 12 is the mean of a month and the 11 before it. Over the whole record, CO₂ falls in 306 of 824 months at window 1 and in 8 of 813 at window 12.</div>

<SmoothingWindow src="p4_co2" unit="ppm" step="month" mode="trailing" :window="1" zoom-from="2016-01" y-label="CO₂ (ppm)" instruction="Slide to 12 months." class="fig-fill mt-sm" />

<!--
**Do:** it opens on the whole record, window 1: falls in 306 of 824 months.
**Do:** "2016–2026": falls in 47 of 130.
**Do:** slide to 12: falls in 0 of 130.
**Do:** "whole record": falls in 8 of 813.
**Say:** the yearly cycle is 4.96 ppm in 1959 and 6.14 ppm in 2025; the 12-month mean removes it and keeps the rise.
**Say:** twelve months hold each calendar month once. One step on, the new month comes in and the same month of last year goes out, so the mean moves by their difference ÷ 12. It falls only when a month is below the one a year before: 8 times.
-->

---
hideInToc: true
---

# Three Kinds of **Error**

<div class="card card-primary pad-compact table-compact mt-md">

| What happens | Example | Python says |
|--|--|--|
| Will not start | `for value in cells` without `:` | `SyntaxError: expected ':'` |
| Stops with a traceback | `int("year")` | `ValueError: invalid literal for int() with base 10: 'year'` |
| Runs and is wrong | `AVERAGE` over the marks | nothing: −1.99 |

</div>

---
hideInToc: true
---

# A `float` Is **Rounded**

<div class="card card-primary pad-compact table-compact mt-md">

| | Printed |
|--|--|
| 315.58 + 316.49 | 632.0699999999999 |
| `sum(year_1959) / 12` | 315.9816666666666 |
| the loop, `total / count` | 315.9816666666667 |
| `round(total / count, 2)` | 315.98 |

</div>

<div class="note-text mt-sm">A float holds the nearest binary fraction. <code>sum</code> adds with compensation since Python 3.12; the loop does not.</div>

---
hideInToc: true
---

# The Rise in Six **Decades**

<div class="card card-primary pad-compact table-compact mt-md">

| From | 1959 | 1969 | 1979 | 1989 | 1999 | 2009 |
|--|--|--|--|--|--|--|
| Rise in ten years (ppm) | 8.64 | 12.22 | 16.37 | 15.33 | 19.10 | 24.01 |

</div>

<div class="note-text mt-sm">Yearly mean ten years later minus yearly mean of the start year. 2015 to 2025: 26.34.</div>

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
  question="A column of 825 cells holds 196 marks `-9.99`. `AVERAGE` divides the total by:"
  :options="['629', '196', '825', '12']"
  :correct="2"
  explanation="AVERAGE counts every number in the range, the marks too: 825 cells. Without the marks, 629."
/>

---
hideInToc: true
---

<MCQ
  question="The expression `'315.71' + '1'` gives:"
  :options="['316.71', 'the text 315.711', '315.72', 'a TypeError']"
  :correct="1"
  explanation="Two texts joined end to end: 315.711. A number appears only after float()."
/>

---
hideInToc: true
---

<MCQ
  question="A loop over `[-9.99, 0.31, 0.37]` with `if value < 0: continue` before the two updates ends with:"
  :options="['count = 3, total = −9.31', 'count = 2, total = −9.31', 'count = 3, total = 0.68', 'count = 2, total = 0.68']"
  :correct="3"
  explanation="The mark is skipped before either update: two values added, 0.31 + 0.37 = 0.68."
/>

---
hideInToc: true
---

<MCQ
  question="401.01 ppm in 2015 and 427.35 ppm in 2025 give a rate of:"
  :options="['2.63 ppm per year', '26.34 ppm per year', '0.38 ppm per year', '42.7 ppm per year']"
  :correct="0"
  explanation="(427.35 − 401.01) ÷ 10 = 26.34 ÷ 10 = 2.63 ppm per year."
/>

---
hideInToc: true
---

<MCQ
  question="In a traceback, the kind of error is named on:"
  :options="['the first line', 'the line with the file name', 'the last line', 'every line']"
  :correct="2"
  explanation="Read from the last line up: what went wrong, then where, then who called it."
/>

---
hideInToc: true
---

<MCQ
  question="After `conda activate analysis`, `type python` shows another path because:"
  :options="['Python was copied', 'the folder of the environment is now first on PATH', 'the script changed', 'base was deleted']"
  :correct="1"
  explanation="Activation puts the environment's folder at the front of PATH; the shell takes the first python it finds."
/>
