---
layout: cover
title: "Python and Environments"
aims: [automation, reproducibility]
---

<!--
**Say:** no Python is assumed. One file, one program grown line by line, then what the program needs around it.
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
**Say:** 867 lines: 41 lines of notes that start with `#`, one header, 825 months from March 1958 to November 2026. Fetched on 21 December 2026; NOAA adds a row a month.
**Do:** point at `-9.99` in the row: the mark for "no information".
**If asked:** two months that NOAA interpolated (December 1975, April 1984) have `unc` 0.00 and `sdev` −9.99. After the 2022 eruption seven months, December 2022 to June 2023, come from Maunakea (the file's header).
(~3 min)
-->

---
hideInToc: true
class: fill
---

# The Rise of CO₂ in the First and the Last **Decade**

<img class="fig fig-fill mt-sm" src="/figures/viz_p04_co2_record.svg">

<div class="note-text">Yearly means: 315.98 ppm in 1959, 427.35 ppm in 2025. Ten-year rise: 8.6 ppm from 1959, 26.3 ppm to 2025.</div>

<!--
**Ask:** why a script and not a spreadsheet?
**Say:** the zigzag is the year: plants take CO₂ up in the northern summer. The four points are yearly means; the two brackets are the rises of the first and the last ten years.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# A Spreadsheet and a **Script**

One column, averaged by a formula and by a script.

<!--
(~0.5 min)
-->

---
hideInToc: true
class: demo
---

# The Mean of `sdev` in a **Spreadsheet**

<div class="note-text"><code>sdev</code>: how much the days of one month differ, in ppm. Negative: no information (Scripps, to April 1974) or an interpolated month (NOAA).</div>

<AverageWithMark src="p4_co2" :script="false" class="fig-fill mt-sm" />

<!--
**Do:** AVERAGE (12 cells lit, −3.11), AVERAGEIF (8 lit, 0.33), then the switch to "whole column": −1.99 and 0.51.
**Say:** a spread cannot be negative; the sheet gave −1.99 with no warning. The sheet's rows 233 to 244 are the twelve months of 1974.
**If asked:** some spreadsheets write `,` between arguments; a Lithuanian system may not read `315.71` as a number at all.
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

<div class="note-text mt-sm">16 bits give 2¹⁶ = 65 536 patterns.</div>

<div v-click class="card card-primary pad-compact table-compact mt-md">

| What | When | How many | Source |
|--|--|--|--|
| Positive COVID-19 cases left out of England's daily figures | 25 September to 2 October 2020 | 15 841 | Public Health England |

</div>

<!--
**Say:** the sheet showed a full table and a total; the rows past the limit were not there. Public Health England's statement names "the maximum file size"; the press named the old `.xls` row limit.
**If asked:** PHE, statement of 4 October 2020; The Register, 5 October 2020.
(~2.5 min)
-->

---
hideInToc: true
---

# Spreadsheet Errors in Published **Research**

<div class="card card-primary pad-compact table-compact mt-md">

| What | When | How many | Source |
|--|--|--|--|
| Gene names shown as dates: `SEPT2` as `2-Sep` | 2016 | 704 of 3597 papers with gene lists | Ziemann and others, *Genome Biology* |
| Human genes renamed for this reason | 2019 | 27 | HUGO Gene Nomenclature Committee |
| A mean over rows 30 to 44 instead of 30 to 49 | 2010, found in 2013 | one of three errors behind 2.2%, not −0.1% | Reinhart and Rogoff; Herndon, Ash and Pollin |

</div>

<!--
**Say:** each error was found years later, by people who had the file. Written steps can be read the same day.
**Say:** the 2.2% against −0.1% is growth above 90% debt; the row range was one of three errors that together made the difference.
**If asked:** Ziemann, Eren and El-Osta, Genome Biology 17 (2016) 177; the genes were renamed from April to October 2019 (dates in HGNC's database), the rule was published in August 2020 (Bruford and others, Nature Genetics 52, 754–758); Herndon, Ash and Pollin, PERI working paper 322 (2013).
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

(189 − 4) ÷ 12 = 15.4 days; without the marks 189 ÷ 8 = 23.6.

</template>
</QuickCheck>

<!--
**Say:** 15.4 days is a possible answer, so this mean does not look wrong; −1.99 ppm did.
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

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ python rise.py
825 8.64 26.34
```

</div>

<!--
**Say:** the shell starts the program `python`; `python` reads `rise.py` from the top, one line at a time; what it prints comes back to the terminal. A script is a text file of steps.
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
| `print(…)` | a **function**: named steps, their input in brackets. `print` writes its input to the terminal |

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
print(year_1959[4])       # 318.29
```
```py
year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,
             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]
print(year_1959[0])       # 315.58
print(year_1959[4])       # 318.29
print(len(year_1959))     # 12
```
````

<div class="note-text mt-sm">Positions are counted from 0. <code>len(…)</code>: a function that counts the items and gives the number back.</div>

<!--
**Ask:** which month is position 4? May, the highest of the year.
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
print(parts[3] + "1")     # 315.711
```
````

<div class="card card-primary pad-compact table-compact mt-sm">

| character | `3` | `1` | `5` | `.` | `7` | `1` |
|--|--|--|--|--|--|--|
| its byte, as two hex digits | 33 | 31 | 35 | 2E | 37 | 31 |

</div>

<div class="note-text mt-sm"><code>line.split(",")</code>: a function that belongs to the text, written after a dot (a method).</div>

<!--
**Say:** a file holds bytes; each character is stored as one byte, and `3` is the byte 33. Read as text they are six characters, not yet a number. `split` cuts the line at each comma into a list of 8 texts.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Text to Number: `float()`

<div class="note-text"><code>str</code>: text. <code>float</code>: a number. <code>int</code>: a whole number, and <code>int("1958") + 1</code> gives <code>1959</code>.</div>

<PlusTypes src="p4_plustypes" class="fig-fill mt-sm" />

<!--
**Do:** "+" with both as read: `'315.71317.45'`, the two texts end to end. Left "float(…)", "+": TypeError, a number and a text. Right "float(…)", "+": 633.16. "1", "+": 316.71; left "as read", "+": TypeError again. "average", "+": ValueError, from `float()`; the `+` is not reached.
**Say:** Python does not guess. Where the sheet made `SEPT2` a date, `float` stops and names the text. `average` is the header's fourth part.
**If asked:** Python prints a text between single quotes; `'…'` and `"…"` write the same text.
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

The text `-9.991`; the number −8.99.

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
print(count)   # 3
```
````

<div class="card card-primary pad-compact mt-md">

The right side first, with the value `count` has now; then the name goes on the result. Not an equation.

</div>

<!--
**Do:** the room says the value of `count` aloud at each line: 0, 1, 2, 3.
**Say:** the same name on both sides of `=`: the old value goes in, the new one comes out.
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

<div class="note-text mt-md">Expected totals: 0.31, 0.68, 0.92, 1.23, 1.70; count 5.</div>

<!--
**Do:** three volunteers. The reader holds five cards, 0.31, 0.37, 0.24, 0.31, 0.47; the two others hold sheets labelled `total` and `count`, both starting at 0, and write each new value with a marker. The room says each total before `total` does.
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

<div class="note-text mt-sm"><code>round(x, 2)</code>: a function of two inputs, a number and how many decimals to keep.</div>

<!--
**Do:** "step" twice, the room says each total first (315.58, then 632.07); then "run": the other ten turns, total 3791.78, count 12, printed `12 315.98`.
**Say:** the two sheets of the room are two names; the computer keeps the total. The lit lines are the ones this turn ran. `round` keeps two decimals of the mean.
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
co2_mm_mlo.csv, lines 34–35:
# and uncertainty. We have no information
  for SIO data about Ndays, stdv, unc
# so that they are also indicated by
  negative numbers
```

</div>

<div class="note-text mt-sm"><code>==</code> asks “equal?”. <code>continue</code>: skip the rest of the block, take the next item.</div>

<!--
**Say:** the rule for the mark comes from the file's own header, not from a guess. SIO is Scripps. Negative `sdev`: no information (Scripps, to April 1974) or an interpolated month (NOAA).
**If asked:** line 33 says the same of the two months NOAA interpolated, December 1975 and April 1984.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Mean of `sdev` With and **Without** the `if`

<TraceLoop src="p4_co2" values="sdev_1974" name="cells" unit="ppm" with-if class="fig-fill mt-sm" />

<!--
**Do:** "run" with the switch off: total −37.32, printed `12 −3.11`. Press "with the if": two lines enter the loop and the trace starts again. "step" once: the first item is a mark, `continue` is lit, the two lines below it are dim and the table gains no row. "run": total 2.64, count 8, printed `8 0.33`.
**Say:** the sheet's two formulas, with the rule visible. Python prints the minus as a hyphen, `12 -3.11`.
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

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ python count.py
867
```

</div>

</div>

<div class="note-text mt-sm">The first line, as <code>print(line)</code> shows it: <code>#</code> and 68 dashes.</div>

<!--
**Say:** `open` hands the loop one line of text at a time. 867 lines: notes, the header, the months.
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

<div class="note-text mt-sm">A traceback is Python's report of where it stopped. Its last line says what went wrong.</div>

<!--
**Ask:** before the second step: which line is left that is not data? The header.
**Say:** `startswith` is a method of the text, like `split`.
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

<div class="note-text mt-sm">%: what is left after every whole 12 is taken out.</div>

<div v-click="2" class="note-text mt-sm">By calendar year: 10 + 67 × 12 + 11 = 825. <code>//</code> counts rows of twelve, not years.</div>

</div>

</div>

<!--
**Say:** `%` gives the remainder, with the year's 12 in place of a byte's 256; `//` counts the whole rows. The record starts in March, so each row of twelve holds months of two years; a yearly mean needs the twelve months of one year. A script that cuts the list every twelve items gets this wrong.
(~2 min)
-->

---
hideInToc: true
---

# Functions So Far: **Input** and Result

<div class="card card-primary pad-compact mt-md">

| Call | Input | Result |
|--|--|--|
| `len(year_1959)` | a list | <code v-click="1">12</code> |
| `float("315.71")` | a text | <code v-click="1">315.71</code> |
| `int("1958")` | a text | <code v-click="1">1958</code> |
| `"1958,3".split(",")` | the text before the dot; where to cut | <code v-click="1">['1958', '3']</code> |
| `round(315.9817, 2)` | a number; how many decimals | <code v-click="1">315.98</code> |
| `yearly_mean(rows, 1959)` | the 825 rows; a year | <code v-click="2">315.9816666666667</code> |

</div>

<div v-click="2" class="note-text mt-sm">Python does not come with <code>yearly_mean</code>: we write it.</div>

<!--
**Ask:** what goes in and what comes out, line by line? The first click shows five results.
**Say:** a function is known by its input and its result. The last row is the one this question needs: the rows and a year in, that year's mean out, on the second click.
(~1.5 min)
-->

---
hideInToc: true
---

# Write a Step **Once**: `def`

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

<div class="note-text mt-sm"><code>def</code> names a block and its inputs; <code>return</code> hands the result back.</div>

<!--
**Ask:** what changes for 2025? One number in the call.
**If asked:** a year the file does not have ends in `ZeroDivisionError`: no row matched, so `count` stays 0.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# A Ten-Year Step Along the Yearly **Means**

<div class="note-text">67 yearly means, 1959–2025. The step: the mean <em>n</em> years later minus the mean of the start year.</div>

<RiseStep src="p4_co2" :from="1959" :years="10" unit="ppm" y-label="yearly mean CO₂ (ppm)" class="fig-fill mt-sm" />

<!--
**Do:** drag "from" 1959 → 1987 → 2015: +8.64, +14.57, +26.34 ppm; the first and the last are the smallest and the largest of the 57 start years. Press "1959", widen "years" from 10 to 20: +20.86 ppm.
**Ask:** +20.86 ppm in 20 years from 1959, or +26.34 ppm in 10 years from 2015: which climbs faster?
**Say:** the same width, three times the height: 8.64 against 26.34. A wider step rises more, so two steps are compared by the rise over the time it took.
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

<div class="note-text mt-md">ppm gained per year.</div>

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

<div v-click class="note-text mt-sm">Back: 0.86 ppm per year × 10 years = 8.6 ppm; 2.63 × 10 = 26.3 ppm.</div>

<!--
**Say:** 26.34 ÷ 8.64 = 3.05: three times as fast. Per decade: 8.6 and 26.3 ppm, the numbers of the opening.
(~2.5 min)
-->

---
hideInToc: true
---

# The Rate over the Whole **Record**

<QuickCheck>
<template #task>

315.98 ppm in 1959, 427.35 ppm in 2025. The rate over the whole record?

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
  machine="8.1 and 26.2 ppm per decade (lines fitted inside 1960–1969 and 2020–2026); run 3: 17, one line through all months"
/>

<!--
**Say:** the prompt is as a student writes it, with the file, in three new sessions. All three ran code. Two, of one model, fitted a line inside each calendar decade, from 1960–1969 to 2020–2026, the last of 83 months; the third, a smaller model, led with one line through all 825 months, 17 ppm per decade.
**Ask:** which decades did it take, and from how many months each?
(~4 min)
-->

---
hideInToc: true
---

# Four Checks of the Machine's **Script**

<MachineCheck part="check"
  verify="825 rows read; the mean of 1959 by hand, 315.98 ppm"
  validate="a decade is 120 months: the first holds 22 in two runs, the last 83 in all three">

| Check | By hand | Run 1 | Run 2 | Run 3 |
|--|--|--|--|--|
| Rows read | 825 | 825 | 825 | 825 |
| Months, first and last decade | 120, 120 | 22, 83 | 22, 83 | 120, 83 |
| Mean of 1959 | 3791.78 ÷ 12 = 315.98 | – | 315.98 | 315.98 |
| Mean of 2025 | 5128.19 ÷ 12 = 427.35 | 427.35 | 427.35 | 427.35 |

</MachineCheck>

<div class="note-text mt-sm">Runs 1 and 2: <code>d["decade"] = (d["year"] // 10) * 10</code></div>

<!--
**Say:** count the rows first; then the months in each group; then one year by hand, from twelve numbers of the file.
**Ask:** which of the checks fails? The months per group: 22 and 83, not 120.
**Say:** run 2 also printed the hand numbers, 8.64 and 26.34, as a side check; it led with the fitted lines.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Decades Cut at 1960, 1970, …: 22 and 83 **Months**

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

<div class="note-text mt-sm">Runs 1 and 2 printed this change too: 4.64 and 4.6 ppm. By hand, 1959 to 1969: 8.64 ppm in 120 months.</div>

<!--
**Say:** the machine's line, on one year: `1958 // 10` counts the whole tens, 195; times 10 it is 1950, the group's name. 2026 gives 2020.
**Say:** then the months, a line a click: 10 of 1958 and 12 of 1959; six full years, 2020 to 2025, and 11 months of 2026.
**Ask:** the means differ by 4.64 ppm. Is that the rise of ten years? No: a mean stands in the middle of its months. Half of 22 is 11 months to the end of 1959, half of 120 is 60 months into the 1960s: 11 + 60 = 71 months, 5.9 years.
**If asked:** 4.64 ÷ 71 × 120 = 7.8 ppm in 120 months, near the 8.64 of 1959 to 1969.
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
**Say:** the script holds its own question; how a line is read is in the module, written once. The dot again: `co2.read_rows` is the function `read_rows` of the module `co2`.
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

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ python sdev_mean.py
629 0.51
```

</div>

</div>

<div class="note-text mt-sm">

Without the `if`: `825 -1.99`, the sheet's `AVERAGE`.

</div>

<!--
**Say:** the sheet's −1.99 and the 0.51, now from the whole file. The rule for the mark is one line of this script; the module reads the file for both scripts.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Traceback Through Two Files, Read **Upward**

<TracebackSteps src="p4_tracebacks" case="1" start="what,where" class="fig-fill mt-sm" />

<!--
**Do:** it opens read from the bottom: the last line (what: `ValueError` on `'year'`) and the frame above it (where: `co2.py`, line 9; lines 7 to 11 of the file, the line with `int` lit). Click the frame above that (called from: `rise.py`, line 3, in its lines 1 to 5); click the last line to go back.
**Say:** the header test was taken out of `co2.py`. The error is in the module; the script that called it is named one frame up.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Where `import` Looks: Three **Places**

<SearchOrder src="p4_search" place="place" labels="analysis:new environment,installed:after the install" class="fig-fill mt-sm" />

<!--
**Do:** `import co2` (place 1 lit, `co2.py`), `import math` (place 1 passed, place 2 lit), `import numpy` (all three passed, `ModuleNotFoundError` in the box); then the switch "after the install": the same import runs again, place 3 lit, `numpy`.
**Say:** searched in order: the script's own folder (`co2.py`), the standard library that comes with Python (`math`, `csv`), the installed packages. A name found in none ends the program with `ModuleNotFoundError`. In a new environment the third place holds one package, pip.
(~2.5 min)
-->

---
hideInToc: true
---

# A Package: Files, a Version and What It **Needs**

<div class="card card-primary pad-compact table-compact mt-md">

| uproot, on conda-forge | |
|--|--|
| Files | Python modules |
| Name and version | `uproot` 5.7.9 |
| Needs | `awkward`, `cramjam`, `numpy`, `fsspec`, `packaging`, `xxhash`, `typing_extensions` |
| Added to a Python-only environment | 21 packages, 29.5 MB (Linux) |

</div>

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ conda install uproot
```

</div>

<div class="note-text mt-sm"><code>conda</code>: a package manager. It installs packages from a channel, here conda-forge.</div>

<!--
**Say:** uproot is a Python package that reads the files of ROOT, the analysis program of CERN. One package asked for, 21 installed: conda reads what each needs.
**If asked:** conda comes with Miniforge, an installer set to conda-forge. The count differs on macOS and Windows.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# An Environment: One Python and Its **Packages**

<div class="note-text"><code>conda create -n analysis python=3.14</code>: a new environment, a folder of its own.</div>

<SearchOrder src="p4_search" mode="python" place="place" class="fig-fill mt-sm" />

<!--
**Do:** in "base": `python` (folder 1 of `PATH` lit, `python is …/bin/python`), `import numpy` (three places passed, `ModuleNotFoundError`); the switch "analysis" (folder 1 is now `…/envs/analysis/bin`, the same error); "analysis + install" (place 3 lit, `numpy`).
**Say:** a project gets its own folder of Python and packages; an upgrade for one project cannot break another. The shell takes the first folder of `PATH` that holds a `python`; that Python searches its own three places.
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

<div class="note-text mt-sm"><code>PATH</code>: the folders the shell searches, the first one first. <code>…</code>: Miniforge's folder. In Git Bash: <code>…/envs/analysis</code>, without <code>bin</code>.</div>

<!--
**Live:** in a terminal, `echo $PATH | tr ':' '\n'` and `type python`; then `conda activate analysis` and the same two lines: the prompt changes from `(base)` to `(analysis)`. The two cards on the clicks are the fallback.
**Ask:** which line of the list changed? The first; so another `python` answers.
**Say:** `PATH` is one text with a `:` between folders; `tr` puts each on a line of its own. Nothing is copied: the environment's `bin` takes the place of base's.
**If asked:** the cards were recorded on Linux with zsh. `…` is `/Users/<you>/miniforge3` on a Mac (`/opt/homebrew/Caskroom/miniforge/base` where Homebrew installed it); in Git Bash the path is `/c/Users/<you>/miniforge3/envs/analysis/python`, without `bin`.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# The Machine's **Script** in `analysis`: `ModuleNotFoundError`

<TracebackSteps src="p4_tracebacks" case="2" choose start="what,where" class="fig-fill mt-sm" />

<!--
**Do:** it opens read: what (`ModuleNotFoundError: No module named 'numpy'`), where (`machine_rise.py`, line 2, the `import`); the panel asks "the script, or the environment?", the two buttons on.
**Ask:** what has to change, the script or the environment?
**Do:** press the room's choice, then the other; the traceback dims and the panel under it shows the change and the run after it. "edit the script": rewritten with the standard library only, as `rise.py`; `python rise.py` prints `825 8.64 26.34`. "install into analysis": `conda install numpy pandas matplotlib`, 3 packages asked for, 115 installed (Linux); `python machine_rise.py co2_mm_mlo.csv` gets past its three imports and gives the machine's fitted lines, 8.1 and 26.2 ppm per decade (slide 36): another method, so other numbers. The row "fixed by" says which of the two changed.
**Say:** it ran where the machine wrote it and stops here: the script is the same, the environment is not. `analysis` holds Python and pip, no NumPy. The script imports NumPy, pandas and Matplotlib; NumPy comes first, so the traceback names it alone.
**Say:** both ways work. `rise.py` imports none of the three packages, so the environment stays as it was; the install changes the environment, and a changed environment has to be written down: the next slide.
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
**Say:** the environment as a text file, kept beside the script: first as `rise.py` needs it; on the click, after the install for the machine's script. Only what was asked for is listed, not the 115.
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

The package, in laptop 2's environment: install it, or rebuild it from `environment.yml`.

</template>
</QuickCheck>

<!--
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

<div class="note-text mt-sm">opendata.cern.ch/record/6004 · opendata.cern.ch/record/30522</div>

<!--
**Say:** CMSSW is the software of the CMS experiment; a release is one numbered version of all of it. The record of 2012 names the release that reads it, as `environment.yml` names our Python. The record of 2016 needs no CMSSW: CMS's getting-started page for these files names uproot.
(~2 min)
-->

---
hideInToc: true
---

# The Rise and the Mean of `sdev`, Rebuilt from a Folder of Text **Files**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Rise per decade | 8.64 and 26.34 ppm |
| Rise per year | 0.86 and 2.63 ppm |
| Last decade ÷ first | 3.05 |
| Mean of `sdev` | sheet −1.99; script 0.51 from 629 rows |

</div>

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ ls
co2.py  co2_mm_mlo.csv  environment.yml  rise.py  sdev_mean.py
$ python rise.py
825 8.64 26.34
$ python sdev_mean.py
629 0.51
```

</div>

<!--
**Say:** the answer to the opening question. A sheet can work out the rise too. What the folder adds is written down: `co2.py` says which lines are read (the `#` lines and the header are skipped), `sdev_mean.py` has the rule for the mark, `environment.yml` the Python they ran on; one command rebuilds each number.
**Say:** a folder of text files gives both numbers. Each of these files can also keep a history of its changes.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Script | say what `AVERAGE` does with a mark, and what a script records that a sheet does not |
| Program | read a loop value by value; keep a running total and a count; skip a mark with `if`; read a file line by line; work out a rate |
| Environments | say where `import` looks; make an environment and write it down; read a traceback from the last line up |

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

<div class="note-text">Window 12: the mean of a month and the 11 before it. Whole record, falls: 306 of 824 months at window 1, 8 of 813 at 12.</div>

<SmoothingWindow src="p4_co2" unit="ppm" step="month" mode="trailing" :window="1" zoom-from="2016-01" y-label="CO₂ (ppm)" instruction="Slide to 12 months." class="fig-fill mt-sm" />

<!--
**Do:** whole record, 1 month: falls in 306 of 824 months. Press "2016–2026": the readout now covers the 131 months shown, falls in 47 of 130. Slide to 12: the zigzag goes, falls in 0 of 130, the line runs from 401.23 to 429.09 ppm. Press "whole record": the rise stays, 315.37 to 429.09 ppm, falls in 8 of 813 months.
**Say:** the yearly cycle is 4.96 ppm in 1959 and 6.14 ppm in 2025.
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

<div class="note-text mt-sm">A float holds the nearest binary fraction; <code>sum</code> adds with compensation, the loop does not.</div>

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
  :options="['825', '629', '196', '12']"
  :correct="0"
  explanation="AVERAGE counts every number in the range, the marks too: 825 cells. Without the marks, 629."
/>

---
hideInToc: true
---

<MCQ
  question="The expression `'315.71' + '1'` gives:"
  :options="['the text 315.711', '316.71', '315.72', 'a TypeError']"
  :correct="0"
  explanation="Two texts joined end to end: 315.711. A number appears only after float()."
/>

---
hideInToc: true
---

<MCQ
  question="A loop over `[-9.99, 0.31, 0.37]` with `if value < 0: continue` before the two updates ends with:"
  :options="['count = 2, total = 0.68', 'count = 3, total = −9.31', 'count = 2, total = −9.31', 'count = 3, total = 0.68']"
  :correct="0"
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
  :options="['the last line', 'the first line', 'the line with the file name', 'every line']"
  :correct="0"
  explanation="Read from the last line up: what went wrong, then where, then who called it."
/>

---
hideInToc: true
---

<MCQ
  question="After `conda activate analysis`, `type python` shows another path because:"
  :options="['the folder of the environment is now first on PATH', 'Python was copied', 'the script changed', 'base was deleted']"
  :correct="0"
  explanation="Activation puts the environment's folder at the front of PATH; the shell takes the first python it finds."
/>
