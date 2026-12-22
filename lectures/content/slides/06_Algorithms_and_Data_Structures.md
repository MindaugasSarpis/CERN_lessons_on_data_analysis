---
layout: cover
title: "Algorithms and Data Structures"
aims: [automation, data-and-files]
python:
  prelude: |
    # ids: the 22 station ids with the code LH, sorted (the file has them in this order)
    ids = ["LH000026502", "LH000026507", "LH000026509", "LH000026515", "LH000026518",
           "LH000026524", "LH000026529", "LH000026531", "LH000026547", "LH000026600",
           "LH000026603", "LH000026614", "LH000026615", "LH000026620", "LH000026621",
           "LH000026629", "LH000026633", "LH000026634", "LH000026713", "LH000026728",
           "LH000026730", "LH000026737"]
---

<!--
**Say:** today we count steps: how many ids a program reads to find one station, and how many comparisons it makes to sort a list.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# An algorithm must be seen to be **believed**.

Donald E. Knuth, *The Art of Computer Programming*, Volume 1, section 1.1, "Algorithms"

<!--
**Say:** every algorithm today is run step by step, on a slide or by people in the room. Knuth's sentence goes on: "and the best way to learn what an algorithm is all about is to try it."
(~1 min)
-->

---
hideInToc: true
---

# The Data: GHCN's Station **List**

<DataCard id="ghcnd-stations" deck="p6" />

<!--
**Say:** a list holds values in order and a loop reads them one by one; today we count the steps a loop takes.
**Say:** 133 041 lines of 85 characters, one per weather station: id, latitude, longitude, elevation in metres, name. `-999.9` stands on 4737 lines: an elevation nobody wrote down.
**If asked:** the first two letters are a FIPS country code, LH for Lithuania. The code is the file's label, not a border: SOVETSK, `LH000026614`, is in Kaliningrad Oblast, Russia, and the file files it under LH.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Vilnius Among 133 041 **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_opening.svg">

<!--
**Ask:** how many steps does it take to find one station among 133 041, and why so few?
**Say:** Vilnius, `LH000026730`, is line 41 656. Read from the top: 41 656 ids. Halving: 17. A factor of 2450.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Searching**

Finding one id among 133 041, with the steps counted.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# What an **Algorithm** Is

<div class="note-text">An <strong>algorithm</strong>: a finite list of exact steps from an input to an output.</div>

<div class="card card-primary pad-compact mt-md">

## **A word in a paper dictionary**

Open the middle · Before or after? · Keep that half · Repeat

</div>

<!--
**Do:** a paper dictionary of about 1000 pages: the room names a word; find it by halving, and count the openings aloud. About 10, since 2¹⁰ = 1024.
**Say:** exact, and it ends: each step says what to do, and the pages left shrink until one is left.
(~2 min)
-->

---
hideInToc: true
---

# The Largest Number, Step by **Step**

<div class="note-text">Keep the largest so far; compare each next number with it.</div>

<div class="card card-primary pad-compact table-compact mt-md">

<v-clicks>

| Number read | Larger than `largest`? | `largest` |
|--|--|--|
| 77 | the first | 77 |
| 6 | no | 77 |
| 156 | yes | 156 |
| 106 | no | 156 |

</v-clicks>

</div>

<div class="note-text mt-sm">3 comparisons for 4 numbers.</div>

<!--
**Do:** four clicks, one row each. The numbers are the elevations of Kaunas, Klaipėda, Vilnius and Šiauliai, in metres.
**Ask:** one student reads `largest` aloud after each row.
**Say:** a comparison and a jump back to the next number: a processor does little more than this.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# A List in Memory: Numbered **Cells**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_cells.svg">

<div class="note-text mt-sm">An <strong>array</strong>: values in numbered cells, side by side. Python numbers from 0: cell 41 655 is line 41 656.</div>

<!--
**Say:** reading any cell costs one step, because its place in memory is computed from its number: the start plus the number times the size of a cell. Cell 66 520 costs what cell 0 costs. Halving depends on this.
(~1.5 min)
-->

---
hideInToc: true
---

# A Loop Reads the Cells in **Order**

```py {monaco-run} {autorun:false}
elevations = [15, 64, 6, 153, 166, 106, 58, 60, 168, 5, 3,
              37, 35, 69, 111, 77, 106, 73, 59, 133, 156, 111]
largest = elevations[0]
steps = 0
for value in elevations[1:]:
    steps = steps + 1
    if value > largest:
        largest = value
print(largest, steps)        # 168 21
```

<div class="note-text mt-sm">The elevations in metres of the 22 stations with the code LH. <code>[1:]</code>: from the second value on.</div>

<!--
**Ask:** how many comparisons for 22 values? 21.
**Say:** `steps` is a counter: one more each time round the loop. 168 m is DUKSTAS.
**If asked:** 21 of the 22 are in Lithuania; SOVETSK lies across the Nemunas, in Russia.
(~2 min)
-->

---
hideInToc: true
---

# One Station Found by **Scanning**

```py {monaco-run} {autorun:false}
wanted = "LH000026730"
steps = 0
for station in ids:          # the 22 ids with the code LH
    steps = steps + 1
    if station == wanted:
        break
print(steps)                 # 21
```

<div class="note-text mt-sm">Among the 22: 21 steps. In the whole list: 41 656. For an id that is not there: 133 041. <code>break</code>: leave the loop.</div>

<!--
**Say:** a **scan**: read from the top until it is found.
**Ask:** and for an id that is not in the list? Every id is read: 22 here, 133 041 in the file.
(~2.5 min)
-->

---
hideInToc: true
---

# The Steps of a Scan for *N* **Ids**

<div class="note-text"><em>N</em>: how many values.</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Wanted | PALANGA | VEJAYCHAY | KLAIPEDA | TELCHAJ |
|--|--|--|--|--|
| Steps | 1 | 2 | 3 | 4 |

</div>

<FormulaSteps class="mt-md" steps="
  N = 133\,041
  \text{at most } N \text{ steps} = 133\,041
  4 \text{ ids, on average} : \; \frac{1 + 2 + 3 + 4}{4} = 2.5 = \frac{1 + 4}{2}
  N \text{ ids, on average} : \; \frac{1 + N}{2} = 66\,521
" />

<!--
**Say:** the steps 1, 2, 3, 4 are evenly spaced, so their mean lies halfway between the first and the last: 2.5. The same holds for 1 to N: (1 + 133 041) ÷ 2 = 66 521.
**If asked:** the average holds when every id is asked for equally often.
(~2 min)
-->

---
hideInToc: true
---

# A Scan of 1 000 000 **Ids**

<QuickCheck>
<template #task>

A scan of 1 000 000 ids: steps at most, and on average.

</template>
<template #answer>

1 000 000; about 500 000.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# How Two Ids **Compare**

<div class="card card-primary pad-compact table-compact mt-md">

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|--|--|--|--|--|--|--|--|--|--|--|--|
| `LH000026728` | L | H | 0 | 0 | 0 | 0 | 2 | 6 | 7 | **2** | 8 |
| codes | 76 | 72 | 48 | 48 | 48 | 48 | 50 | 54 | 55 | **50** | 56 |
| `LH000026730` | L | H | 0 | 0 | 0 | 0 | 2 | 6 | 7 | **3** | 0 |
| codes | 76 | 72 | 48 | 48 | 48 | 48 | 50 | 54 | 55 | **51** | 48 |

</div>

```py
"LH000026728" < "LH000026730"      # True: 50 < 51 at place 10
```

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| character | `K` | `k` |
|--|--|--|
| code | 75 | 107 |

</div>

<div class="note-text mt-sm">A character is a code. Text compares code by code, from the left.</div>

<!--
**Say:** "smaller" for an id means this: the first place where two ids differ decides. Capital letters come before small ones: "K" is 75, "k" is 107, so `USS0010k05s` sorts after every `USS0010K…`.
(~1.5 min)
-->

---
hideInToc: true
clicks: 3
---

# Halving a Sorted **List**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_halving_22_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_halving_22_2.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p06_halving_22_3.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p06_halving_22_4.svg">

<div class="note-text mt-sm">Read the middle id. Equal to the wanted one: found. Smaller: keep the right half. Larger: keep the left half. 4 steps, not 21.</div>

<!--
**Do:** three clicks, one row each: the 11th, NIDA `…603`, smaller, keep the right; the 17th, UTENA `…633`, smaller; the 20th, LAZDIJAI `…728`, smaller; the 21st, VILNIUS `…730`, found. Ids left: 22, 11, 5, 2.
**Say:** the dictionary, on ids.
(~2 min)
-->

---
hideInToc: true
---

# Halving in **Python**

```py {monaco-run} {autorun:false}
wanted = "LH000026730"
low = 0                      # ids: the 22 LH ids, sorted
high = len(ids) - 1          # low, high: the ends of what is left
while low <= high:
    middle = (low + high) // 2
    print(middle + 1, ids[middle])   # 11, 17, 20, 21
    if ids[middle] == wanted:
        break
    if ids[middle] < wanted: low = middle + 1
    else: high = middle - 1
```

<div class="note-text mt-sm"><code>while</code>: repeat as long as the condition holds. <code>//</code>: divide and drop the remainder. Four lines printed: 4 steps.</div>

<!--
**Do:** run it: `11 LH000026603`, `17 LH000026633`, `20 LH000026728`, `21 LH000026730`, the four rows of the figure. Then change `wanted` to `"LH000026629"`, Kaunas: five lines, the 11th, 17th, 14th, 15th, 16th.
**Say:** `low` and `high` are the ends of what is left; each step moves one of them past the middle.
**If asked:** `if …: …` on one line is the same `if` with its block beside it.
(~4 min)
-->

---
hideInToc: true
class: demo
---

# Halving the Sorted List of 133 041 **Ids**

<div class="note-text">Vilnius: 17 ids read. A scan: 41 656.</div>

<HalvingSearch src="p6_halving" class="fig-fill mt-sm" />

<!--
**Ask:** before the first press: how many ids are left after one step?
**Do:** press "step" 17 times; "ids left" reads 133 041, 66 520, 33 260, 16 629, 8314, 4156, 2077, 1038, 518, 258, 128, 64, 31, 15, 7, 3, 1. The first middle is `US1GAMT0005`, place 66 521 of the sorted list: "larger: keep the left half". From 15 ids left each id is a cell with its last four characters; the 17th middle is place 41 656, VILNIUS, "found". Then "last id", "all steps": 18 steps, place 133 041. Then "not in the list", `LH000026731`, "all steps": 17 steps, "none left: not found", against a scan of 133 041.
**Say:** the ids are sorted first; each step throws half of what is left away. A place is a position in the sorted list; Vilnius is place 41 656 there and line 41 656 of the file.
(~3 min)
-->

---
hideInToc: true
---

# Ids Left After Each **Halving**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **Halved from 133 041**

| Step | Ids left | Step | Ids left |
|--|--|--|--|
| 1 | 133 041 | 10 | 259 |
| 2 | 66 520 | 11 | 129 |
| 3 | 33 260 | 12 | 64 |
| 4 | 16 630 | 13 | 32 |
| 5 | 8 315 | 14 | 16 |
| 6 | 4 157 | 15 | 8 |
| 7 | 2 078 | 16 | 4 |
| 8 | 1 039 | 17 | 2 |
| 9 | 519 | 18 | 1 |

</div>

<div class="card card-primary pad-compact table-compact">

## **Doubled from 1**

| k | 2<sup>k</sup> |
|--|--|
| 0 | 1 |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 17 | 131 072 |
| 18 | 262 144 |

133 041 lies between 2¹⁷ and 2¹⁸.

</div>

</div>

<div class="note-text mt-sm">2<sup>k</sup>: k doublings. Read backwards: k halvings.</div>

<!--
**Say:** the left table is the last id, `ZI000067991`, the longest search. 17 halvings bring 131 072 down to 1. 133 041 is a little more, so some ids need an 18th step: 1970 of them.
(~2 min)
-->

---
hideInToc: true
---

# log₂ *N*: the Number of **Halvings**

<div class="note-text">log₂ N, read "log two of N": how many halvings until one is left.</div>

<FormulaSteps class="mt-md" steps="
  \log_2 8 = 3 \quad (8 , 4 , 2 , 1)
  \log_2 1024 = 10
  \log_2 131\,072 = 17
  \log_2 133\,041 = 17.02
  2^{17} = 131\,072 < 133\,041 \le 2^{18} = 262\,144
" />

<div v-click="4" class="note-text mt-sm">≤ reads "at most".</div>

<!--
**Say:** 17.02 is not a whole number: 17 halvings leave one id or two. The 2 is always written. The last line, read aloud: "2 to the 17 is less than 133 041, which is at most 2 to the 18."
**If asked:** on a calculator: log 133 041 ÷ log 2.
(~3 min)
-->

---
hideInToc: true
---

# Steps of a Scan and of **Halving**

<div class="card card-primary pad-compact table-compact mt-md">

| N | Scan, at most | Halving, at most |
|--|--|--|
| 22 | 22 | 5 |
| 1 000 | 1 000 | 10 |
| 133 041 | 133 041 | 18 |
| 2 × 133 041 = 266 082 | 266 082 | 19 |
| 1 000 000 | 1 000 000 | 20 |

</div>

<div class="note-text mt-sm">From 133 041 to 266 082 ids: a scan takes at most 266 082 steps, halving 19.</div>

<!--
**Say:** the halving column is log₂ N rounded down, plus one last look: 22 gives 4 + 1 = 5.
(~1.5 min)
-->

---
hideInToc: true
---

# Halving 2 000 000 **Ids**

<QuickCheck>
<template #task>

1 000 000 ids take at most 20 steps by halving. 2 000 000 ids take at most …

</template>
<template #answer>

21: one more halving.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Where the File Is Out of **Order**

<div class="note-text">The file as it comes: 8 places out of order. On line 129 752 the id has a small k.</div>

<HalvingSearch src="p6_halving_file" instruction="Press all steps, then sorted first. Compare the verdicts." class="fig-fill mt-sm" />

<!--
**Ask:** `USS0010K06S` is line 129 753 of the file: will halving find it?
**Do:** "all steps": 17 steps. At step 14, 15 ids are left and the cells read J35S … K02S, k05s, K06S, M01S …; the middle is `USS0010k05s`, line 129 752, "larger: keep the left half": K06S, the id wanted, is in the half that is dropped. Steps 15 to 17 read lines 129 748, 129 750, 129 751; then "not found: it is line 129 753"; of 133 041 ids, 1192 are not found. "sorted first", "all steps": found in 14 steps at place 129 752; not found: 0. "Vilnius", "as it comes", "all steps": found in 17 steps, line 41 656.
**Say:** a small "k" is 107 and sorts after "K", 75: the loop keeps the wrong half and reports no error. 131 849 ids are still found, so nothing looks wrong. Check the order once, or sort.
**If asked:** the other breaks: a block `CA1…` after `CAN…` at line 24 520, one id `MQC00516271` among `USC…`, `USP00381549` after `USP00CA0003`, four more ids with small letters.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# A **Dict**

A value found by its key in about one step.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# A `dict`: Values Found by a **Key**

````md magic-move {lines: true}
```py
station = {"LH000026730": "VILNIUS",
           "LH000026629": "KAUNAS"}
```
```py
station = {"LH000026730": "VILNIUS",
           "LH000026629": "KAUNAS"}
print(station["LH000026730"])    # VILNIUS
```
```py
station = {"LH000026730": "VILNIUS",
           "LH000026629": "KAUNAS"}
print(station["LH000026730"])    # VILNIUS
station["LH000026509"] = "KLAIPEDA"
print(len(station))              # 3
```
```py
station = {"LH000026730": "VILNIUS",
           "LH000026629": "KAUNAS"}
print(station["LH000026730"])    # VILNIUS
station["LH000026509"] = "KLAIPEDA"
print(len(station))              # 3
print(station["LH000026731"])
# KeyError: 'LH000026731'
```
````

<div class="note-text mt-sm">A <strong>dict</strong> holds pairs <code>key: value</code>. A list finds a value by its number, a dict by its key.</div>

<!--
**Ask:** before step 4: what does a key that is not there give?
**Say:** no scan and no sorted order: the place of the pair is computed from the key.
(~2 min)
-->

---
hideInToc: true
---

# A Hash: an Id Turned into a **Number**

<div class="card card-primary pad-compact table-compact mt-md">

| `L` | `H` | `0` | `0` | `0` | `0` | `2` | `6` | `7` | `3` | `0` |
|--|--|--|--|--|--|--|--|--|--|--|
| 76 | 72 | 48 | 48 | 48 | 48 | 50 | 54 | 55 | 51 | 48 |

</div>

<FormulaSteps class="mt-md" steps="
  76 + 72 + 48 + 48 + 48 + 48 + 50 + 54 + 55 + 51 + 48 = 598
  598 = 37 \times 16 + 6
  \text{remainder } 6 : \; \text{bucket } 6
" />

<div class="note-text mt-sm">A <strong>hash</strong>: arithmetic on the key's codes. The remainder after dividing by 16 is one of 0 … 15.</div>

<!--
**Say:** the same key always gives the same bucket. In Python the remainder is `598 % 16`, which gives 6.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Sixteen Buckets for the 22 LH **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_buckets.svg">

<div class="note-text mt-sm">A <strong>hash table</strong>: the buckets, in an array. 22 ids in 11 buckets; 5 are empty.</div>

<!--
**Say:** the bucket's number is a cell number: one step to reach it, as any cell of an array. Bucket 7 holds four ids; VILNIUS has bucket 6 to itself.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Lookups in 16 **Buckets**

<div class="note-text">VILNIUS: 1 comparison, a scan 21. VARENA: 3 against 22. On average 1.8 against 11.5.</div>

<HashBuckets src="p6_hash" class="fig-fill mt-sm" />

<!--
**Do:** "drop next id" three times: PALANGA 595 = 37 × 16 + 3, bucket 3; VEJAYCHAY 600, bucket 8; KLAIPEDA 602, bucket 10. "drop all": the 22 ids fall into 11 of the 16 buckets. Look up VILNIUS: 598, bucket 6, 1 comparison (a scan: 21). VARENA: 605, bucket 13, 3 (a scan: 22). "not a station", `LH000026731`: 599, bucket 7, 4 comparisons, then "not there" (a scan: 22). Buckets to 8, then 4: the average rises from 1.8 to 2.4 to 3.4. Buckets to 32: still 1.8.
**Ask:** before three presses, a prediction each: the comparisons for "not a station"; the average at 8 buckets; the average at 32.
**Say:** fewer buckets, fuller buckets. More buckets help only while the hash spreads the keys: the 22 sums lie between 594 and 605, so at 32 no bucket splits. Python's hash spreads its keys, and its table grows with them. The scan's 11.5 is (1 + 22) ÷ 2.
(~4 min)
-->

---
hideInToc: true
---

# The Bucket of **LH000026629**

<QuickCheck>
<template #task>

Kaunas, `LH000026629`: the codes add up to 605. Its bucket of 16 is …

</template>
<template #answer>

605 = 37 × 16 + 13: bucket 13.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# Steps to Find One Id: List, Sorted List, **Dict**

<div class="card card-primary pad-compact table-compact mt-md">

| Container | Finds an id by | Steps | Needs |
|--|--|--|--|
| list | a scan | at most 133 041 | nothing |
| sorted list | halving | at most 18 | the list sorted once |
| dict or set | a hash | about 1 (Python's dict) | memory for the buckets |

</div>

<div class="note-text mt-sm">A <strong>set</strong>: a dict with keys only.</div>

<!--
**Say:** memory is traded for steps: for the 133 041 ids the dict's table takes 3.8 MB, the set 4.2 MB, the list 1.1 MB.
**If asked:** "about 1" is Python's dict. The slide's hash, the sum of the codes, gives only 305 different sums for the 133 041 ids, so a bucket of 16 would hold about 8000 of them. A hash that multiplies by 31 before it adds each code spreads them: 1.25 comparisons a lookup in 262 144 buckets.
(~2 min)
-->

---
hideInToc: true
---

# A Tally: a Dict of **Counts**

```py {monaco-run} {autorun:false}
six = ["LH000026730", "EN000026027", "LG000026218",
       "LH000026629", "EN000026029", "LG000026227"]
counts = {}
for station in six:
    code = station[:2]            # the first two characters
    if code not in counts:        # a new key starts at 0
        counts[code] = 0
    counts[code] = counts[code] + 1
print(counts)        # {'LH': 2, 'EN': 2, 'LG': 2}
```

<div class="note-text mt-sm">The key: the first two characters. The value: how many so far.</div>

<!--
**Say:** one pass over the rows; each row costs one lookup. EN is Estonia, LG Latvia.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Stations per Country **Code**

<div class="note-text">133 041 rows, one pass: 218 codes. US 78 570, AS 17 088, CA 9906 … LH 22.</div>

<TallyByKey src="p6_tally" mode="key" pin="LH" class="fig-fill mt-sm" />

<!--
**Ask:** before "all rows": which code is the largest, and how many keys?
**Do:** "next row" six times: line 28 399, THREE HILLS TOWN, walks to CA; then US, BR, AS, US, US: 6 rows read, 4 keys, US 3, LH 0. "all rows": 133 041 rows, 218 keys; US 78 570 (59%), AS 17 088 (Australia), CA 9906, BR 5989, MX 5249, IN 3807; 207 keys more; LH 22.
**Say:** one scan per code would cost 218 × 133 041 = 29 million steps; the tally takes one pass.
**If asked:** the codes are FIPS: AS is Australia, LT is Lesotho. 40 codes have one station each.
(~3 min)
-->

---
hideInToc: true
---

# Which of 2000 Ids Are in the **List**

<MachineCheck
  asked="Find which of these 2000 station ids are in GHCN's station list."
  tool="a chat assistant that runs Python, the 2000 ids and the station list attached; three new chats"
  date="21 December 2026"
  ran="yes, in all three"
  hand="1403 of the 2000 lines are in the list, 1397 different ids (six stand twice)"
  machine="all three: a set of the 133 041 ids first. Two led with 1403 lines, one with 1397 ids"
/>

```py
S = set(sid)                         # sid: the first 11 characters of every line
found = [x for x in ids if x in S]
```

<div class="note-text mt-sm">For each id in <code>ids</code>, keep it if it is in the set <code>S</code>. <code>in</code> on a set: one bucket, about one comparison.</div>

<!--
**Say:** the prompt as a student types it, both files attached, in three new chats. All three ran code and built a set of the 133 041 ids before testing a single id: no scan. In this chat `ids` holds the 2000 wanted ids.
**Ask:** the same line with `sid`, a list, in place of `S`: how many comparisons for 2000 ids? At most 2000 × 133 041 = 266 million.
**Say:** `in` is written as one word whatever it costs: on a set one bucket, on a list a scan.
(~4 min)
-->

---
hideInToc: true
class: live
---

# The Check: Count the Steps, Run a Second **Method**

<MachineCheck part="check" check="A second method: the same count? Lines or different ids? The steps: counted?">

| Method | Comparisons | Seconds | In the list |
|--|--|--|--|
| A scan per id (`in` on a list) | 169 004 756 | 0.65 | 1403 |
| A set, one lookup per id | about 2 000 | 0.00003 | 1403 |
| The halving loop, on the sorted list | 32 667 | 0.002 | 1403 |
| The same loop, on the file as it comes | 32 719 | – | 1392 |

</MachineCheck>

<div class="note-text mt-sm">Rows 1 to 3 agree: 1403. Row 4 misses 11 ids and reports no error.</div>

<!--
**Live:** run the scan script and the set script in the terminal, each timed.
**Say:** one word changed, `set(ids)`: the 2000 lookups take about 20 000 times fewer seconds. Building the set costs 0.003 s once. Row 4 is the file out of order: 11 of the 2000 missed, with no error; only a second method shows it. The 1403 counts lines; six ids stand twice, so 1397 different ids.
**If asked:** the halving loop makes 5200 times fewer comparisons than the scan and takes about 350 times fewer seconds: `in` runs inside Python's compiled code, the loop line by line.
(~3.5 min)
-->

---
layout: section
hideInToc: true
---

# **Sorting**

Putting a list in order, with the comparisons counted.

<!--
**Say:** halving needed a sorted list. Now what sorting one costs.
(~0.5 min)
-->

---
hideInToc: true
---

# Eight Stations and Their **Elevations**

<div class="card card-primary pad-compact table-compact mt-md">

| PALANGA | KLAIPEDA | SIAULIAI | PANEVEZYS | BIRZAI | NIDA | KAUNAS | VILNIUS |
|--|--|--|--|--|--|--|--|
| 15.0 m | 6.0 m | 106.0 m | 58.0 m | 60.0 m | 3.0 m | 77.0 m | 156.0 m |

</div>

<div class="note-text mt-sm">In the order of the file. Names as the file writes them.</div>

<!--
**Say:** eight of the 22, small enough to count every comparison.
(~1 min)
-->

---
hideInToc: true
class: room
---

# Eight Volunteers Sorted by **Height**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Compare**

Two at a time.

</div>

<div class="card card-primary pad-compact">

## **2. Step forward**

The shortest of those left, to the front.

</div>

<div class="card card-primary pad-compact">

## **3. Repeat**

On the rest.

</div>

</div>

<div class="note-text mt-md">Expected: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28 comparisons.</div>

<!--
**Do:** eight volunteers in a row, in any order. Find the shortest by comparing two at a time; the room counts each comparison aloud: 7. The shortest steps to the front. Again among the seven left: 6. To the end: 28.
(~5 min)
-->

---
hideInToc: true
---

# Selection Sort: the Smallest to the **Front**

<div class="card card-primary pad-compact mt-md">

1. Find the smallest of the unsorted part.
2. Swap it to the front.
3. Repeat.

</div>

<div class="note-text mt-sm">Eight values: 7 + 6 + … + 1 = 28 comparisons.</div>

<!--
**Say:** what the room just did. A **sort** puts values in order; a **comparison** is one check of which of two values comes first. The count does not depend on the values.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Selection Sort on the Eight **Elevations**

<div class="note-text">28 comparisons and 3 swaps sort the 8 elevations.</div>

<SortSteps src="p6_sort" algorithm="selection" class="fig-fill mt-sm" />

<!--
**Ask:** before the presses: which bar goes to the front first?
**Do:** "compare" seven times: NIDA (3 m) is the smallest of the pass and swaps with PALANGA (15 m); the first row of dots holds 7. "run": the counter stops at 28 comparisons, 3 swaps; the rows of dots hold 7, 6, 5, 4, 3, 2, 1. Then "32": the 32 stations of Latvia (code LG) in the order of the file, as the line under the bars says; "16" is the first 16 of them. "run": 496 comparisons, 27 swaps.
**Ask:** before "run" on 32: how many comparisons?
**Say:** four times the bars: 496 ÷ 28 = 17.7 times the comparisons, close to 4² = 16. A value already at the front stays: 7 passes, 3 swaps.
(~3 min)
-->

---
hideInToc: true
---

# Selection Sort in **Python**

```py {monaco-run} {autorun:false}
heights = [15, 6, 106, 58, 60, 3, 77, 156]
comparisons = 0
for start in range(len(heights) - 1):              # start: 0, 1, … 6
    smallest = start
    for later in range(start + 1, len(heights)):   # the places after start
        comparisons = comparisons + 1
        if heights[later] < heights[smallest]:
            smallest = later
    heights[start], heights[smallest] = heights[smallest], heights[start]  # swap two cells
print(heights, comparisons)    # [3, 6, 15, 58, 60, 77, 106, 156] 28
```

<div class="note-text mt-sm">A loop inside a loop: for each place, a scan of the rest. <code>x, y = y, x</code>: swap two values.</div>

<!--
**Say:** the inner loop is the scan of the opening part, started one place later each time. `smallest` and `later` are places, not values.
**If asked:** `range(7)` gives 0 to 6; `range(3, 8)` gives 3 to 7. Python reads both values on the right before it stores either.
(~2.5 min)
-->

---
hideInToc: true
clicks: 1
---

# The Comparisons of Selection Sort as a **Triangle**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_triangle_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_triangle_2.svg">

<div class="note-text mt-sm">Two triangles make 8 × 7 = 56. One is 28.</div>

<!--
**Say:** the room's 28, drawn. One comparison for each pair of places, a start and a later place: 7 + 6 + … + 1 = 28, the number of pairs among eight.
(~2 min)
-->

---
hideInToc: true
---

# Comparisons of Selection Sort for *N* **Values**

<FormulaSteps class="mt-md" steps="
  (N − 1) + (N − 2) + \ldots + 1 = \frac{N (N − 1)}{2}
  N = 8 : \; \frac{8 \times 7}{2} = 28
  N = 32 : \; \frac{32 \times 31}{2} = 496
  N = 133\,041 : \; \frac{133\,041 \times 133\,040}{2} = 8\,849\,887\,320
" />

<div class="note-text mt-md">About half of <em>N</em>². The number of pairs among <em>N</em> things.</div>

<!--
**Say:** 8.85 × 10⁹ comparisons: about 2.6 min in plain Python, measured on 4000 ids and scaled by N².
(~2 min)
-->

---
hideInToc: true
clicks: 7
---

# Merging Two Sorted **Lists**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_0.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_1.svg">
<img v-if="$clicks === 2" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_2.svg">
<img v-if="$clicks === 3" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_3.svg">
<img v-if="$clicks === 4" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_4.svg">
<img v-if="$clicks === 5" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_5.svg">
<img v-if="$clicks === 6" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_6.svg">
<img v-if="$clicks === 7" class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_two_7.svg">

<div class="note-text mt-sm">Compare the two fronts, take the smaller. 7 comparisons for 8 values.</div>

<!--
**Do:** seven clicks: 3, 6, 15, 58, 60, 77, 106 each placed after one comparison; with the seventh, 156 is moved without one.
**Say:** each comparison places one value, so merging N values takes fewer than N comparisons.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Merge Sort: Halve, Sort the Halves, **Merge**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_levels.svg">

<div class="note-text mt-sm">3 levels, since log₂ 8 = 3. At most 8 comparisons a level: at most 24. Counted: 4 + 4 + 7 = 15.</div>

<!--
**Say:** halving again: 8, 4, 2, 1 gives three levels. Pairs: 4 comparisons; fours: 2 + 2 = 4; the eight: 7.
**If asked:** any eight values take 12 to 17.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Merge Sort on the Eight **Elevations**

<div class="note-text">Selection sort: 28 comparisons on these 8 bars, 496 on 32.</div>

<SortSteps src="p6_sort" algorithm="merge" class="fig-fill mt-sm" />

<!--
**Ask:** before "run": how many comparisons on 8? And on 32?
**Do:** "run" on 8: 15 = 4 + 4 + 7, a count at the end of each level's row; at most 3 × 8 = 24. "32", "run": 116 = 16 + 20 + 27 + 22 + 31; at most 5 × 32 = 160.
**Say:** selection sort on the same 32 took 496. 28 ÷ 15 is about 2; 496 ÷ 116 is about 4: the gap widens as the list grows.
(~3 min)
-->

---
hideInToc: true
---

# Comparisons of Merge Sort for *N* **Values**

<FormulaSteps class="mt-md" steps="
  \text{comparisons} \le \text{levels} \times N
  N = 8 : \; 3 \times 8 = 24 \quad (\text{counted: } 15)
  N = 133\,041 : \; 18 \text{ levels} \quad (\log_2 133\,041 = 17.02 , \text{ rounded up})
  18 \times 133\,041 = 2\,394\,738 \text{ at most} \quad (\text{counted: } 2\,096\,728)
" />

<div class="note-text mt-md">18 levels: 133 041 halves 18 times before one is left.</div>

<!--
**Say:** 2.1 million comparisons against selection sort's 8.85 × 10⁹: about 4000 times fewer. Books write this growth N log₂ N: 17.02 × 133 041 = 2.26 million. It gives the size, not the exact count.
**If asked:** counted on the ids in a shuffled order; 0.16 s in plain Python. Levels are a whole number, so the bound is 18 × N, not 17.02 × N.
(~2.5 min)
-->

---
hideInToc: true
---

# Comparisons to Sort 16 **Values**

<QuickCheck>
<template #task>

16 values. Selection sort: 15 + 14 + … + 1. Merge sort: at most 16 a level, log₂ 16 levels.

</template>
<template #answer>

120; at most 4 × 16 = 64.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# The Two Ends of the Sorted **List**

<div class="card card-primary pad-compact table-compact mt-md">

| Place in the sorted list | Elevation | Station |
|--|--|--|
| 1 to 4 737 | <span class="warn">−999.9 m</span> | 4737 lines |
| 4 738 | −350.0 m | GHOR SAFI, Jordan |
| … | | |
| 133 041 | 5033.0 m in the file | KAZBEK MOUNTAIN, Georgia |

</div>

<div class="note-text mt-sm">A sort brings the marks and the doubtful values to the two ends. <code>-999.9</code>: the mark for an unknown elevation, 3.6% of the lines.</div>

<!--
**Ask:** which station is the lowest?
**Say:** not the first 4737: those are marks. Ghor Safi lies by the Dead Sea. At the other end the file gives KAZBEK MOUNTAIN 5033.0 m at 42.70 N, 44.52 E: 0.14 km from the summit of Mount Kazbek, and one of the summit's published heights (5033, 5047, 5054 m). The weather station on Kazbek stands by the Gergeti Glacier at about 3650 m. Look at both ends of a sorted column before using it.
(~2 min)
-->

---
hideInToc: true
clicks: 3
---

# The Median and a Percentile from the Sorted **List**

<img v-if="$clicks === 0" class="fig mt-sm" src="/figures/viz_p06_eight_sorted_0.svg">
<img v-if="$clicks === 1" class="fig mt-sm" src="/figures/viz_p06_eight_sorted_1.svg">
<img v-if="[2, 3].includes($clicks)" class="fig mt-sm" src="/figures/viz_p06_eight_sorted_2.svg">

<div class="card card-primary pad-compact table-compact mt-sm">

<v-clicks>

| | Where | The eight |
|--|--|--|
| Median | the middle of the sorted list; an even count: halfway between the two middle values | (58 + 60) ÷ 2 = 59 m |
| 25th **percentile** | the share 0.25: a quarter of the way along | 0.25 × 8 = 2 places: between the 2nd and 3rd, 6 and 15 m |
| Mean | no sorting: the sum ÷ the count | 481 ÷ 8 = 60.1 m |

</v-clicks>

</div>

<div class="note-text mt-sm">The <strong>median</strong>: as many values below it as above. A <strong>percentile</strong>: the value a given share of the way along the sorted list.</div>

<!--
**Do:** three clicks: the median (the 4th and 5th cells light), the 25th percentile (the 2nd and 3rd), the mean.
**Say:** no formula beyond share × N: sort, then count along. The mean needs no sorting.
**If asked:** halfway between 6 and 15 is 10.5 m; libraries place it by other rules (Python's `statistics.quantiles` gives 8.25 m for these eight). With many values the rules agree.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Median and the Mean of All **Elevations**

<div class="note-text">A quarter of the way along: the 25th <strong>percentile</strong>. The 4737 marks move the mean by 53 m, the median by 11 m.</div>

<SortedShare src="p6_sorted_elev" class="fig-fill mt-sm" />

<!--
**Ask:** before the slider moves: what stands a quarter of the way along? And the mean, 496.2 m: how far along is it?
**Do:** the opening, 50%: 0.5 × 128 304 = 64 152 places, 269.4 m, the median; mean 496.2 m; "values below the mean" stays empty until the slider moves. Slider to 25: 32 076 places, 106.4 m. To 75: 96 228 places, 607.0 m. To 90: 115 473.6 places, the 115 474th value, 1461.0 m. To 70, then 71: 485.9 m, 503.2 m; 70.5% of the values lie below the mean. "with the marks": 133 041 values, the first 4737 flat at −999.9 m; at 50% the 66 521st, 258.2 m; mean 443.0 m. Slider to 3: −999.9 m; to 4: 0.0 m.
**Say:** a percentile is read off the sorted list: the share times the count, then count along. The marks move the mean by 53 m and the median by 11 m.
**If asked:** of the 128 304 real values the 64 152nd and 64 153rd are both 269.4 m, the 32 076th and 32 077th both 106.4 m.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# **Cost**

The steps an algorithm takes, as the list grows.

<!--
(~0.5 min)
-->

---
hideInToc: true
clicks: 1
---

# The Logarithmic **Axis**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_log_axis_linear.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_log_axis.svg">

<div class="note-text mt-sm">Each mark is ten times the one below.</div>

<!--
**Do:** first the linear axis: halving 18, a scan 133 041 and merge sort 2 096 728 all sit at zero beside selection sort's 8 849 887 320. Click: the same four counts on marks 1, 10, 100 … 10¹⁰.
**Say:** equal distances are equal factors.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# Steps for *N*, *N* log₂ *N* and All **Pairs**

<div class="note-text">The <strong>cost</strong>: how the steps grow with <em>N</em>. At 1000: 1000, 9966 and 499 500 steps.</div>

<CostCurves src="p6_cost" :n-min="8" :n-max="133041" class="fig-fill mt-sm" />

<!--
**Ask:** before each press: the pairs from 1000 to 2000; how many marks each curve moves from 1000 to 10 000; what the linear axes show.
**Do:** preset 8: 8, 24, 28. 1000: 1000, 9966, 499 500. 2000: 2000, 21 932, 1 999 000; the column "× from 1000" reads 2, 2.2, 4.0. 1000, then 10 000: 10 000, 132 877, 49 995 000; × 10, 13.3, 100. 133 041: 133 041; 2 264 559; 8 849 887 320; × from 10 000: 13.3, 17.0, 177 (the readout adds N² = 17 699 907 681: the pairs are half of it). "linear axes": two curves lie on the floor.
**Say:** twice the list, four times the pairs: that is "grows as N²". One tenfold step in N, from 1000 to 10 000: N moves up one mark, the pairs two marks, N log₂ N a little more than one. The open dots are the comparisons counted on the slides before: selection sort's 28, 120, 496 lie on the pairs curve; merge sort's lie under N log₂ N, which is the size of its count, not the count: 2.26 million lies between the 2 096 728 counted and the bound 2 394 738.
(~3 min)
-->

---
hideInToc: true
---

# A List Twice as **Long**

<QuickCheck>
<template #task>

A program compares every pair of rows and takes 10 s. On twice the rows it takes about …

</template>
<template #answer>

About 40 s.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: fill
---

# The Nearest Pair of **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_pairs_lh.svg">

<div class="note-text mt-sm">22 stations: 231 distances. 133 041 stations: 8.85 × 10⁹ distances, 38 min in plain Python.</div>

<!--
**Say:** every pair, once: the triangle again, 22 × 21 ÷ 2 = 231. The nearest: PALANGA and KLAIPEDA, 26.1 km. The 38 min come from 3.9 million distances a second, measured on Germany's 1 028 895 airport pairs.
**If asked:** in the whole list the answer is 0 km: 1321 places carry two or more ids.
(~2.5 min)
-->

---
hideInToc: true
class: cern
---

# Track Finding at LHCb: Hits Joined in Pairs and **Triplets**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_track_hits.svg">

<div class="note-text mt-sm">A <strong>trigger</strong> keeps or drops each collision, 30 million a second. A <strong>track</strong>: one particle's hits on successive planes. doi.org/10.1007/s41781-020-00039-7</div>

<!--
**Say:** Allen is the first level of LHCb's trigger, on about 500 graphics cards. Joining every hit with every hit grows as N². Allen sorts the hits of each plane by angle, forms seeds of three hits from consecutive planes, "triplets", and extends them; it compares only hits in narrow windows, and does it in parallel.
(~2 min)
-->

---
hideInToc: true
---

# The Steps to Find **Vilnius**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| To find Vilnius | Steps | Needs |
|--|--|--|
| a scan | 41 656 | nothing |
| halving | 17 (at most 18: log₂ 133 041 = 17.02) | a sorted list |
| a dict | about 1 (Python's dict) | a hash and buckets |

</div>

<img class="fig fig-fill" src="/figures/viz_p06_tally_top.svg">

</div>

<!--
**Say:** the opening's question, answered: each halving throws away half of what is left, and a hash computes the place. On the right, the stations per country code: a count per key.
**Say:** a count per key is what a histogram draws.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Searching | count the steps of a scan (N) and of halving (log₂ N); check that a list is sorted before halving it |
| Dict | compute a bucket from a key; count per key in one pass |
| Sorting | sort by selection and by merging; read the median from the middle of a sorted list |
| Cost | say how the steps grow (N, N log₂ N, N²) and predict a run time from a smaller run |

</div>

<!--
(~1 min)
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

# Insertion Sort on the Eight **Elevations**

<div class="note-text">Each value moves left past the larger ones. 14 comparisons, 9 moves; on 32 bars 181, against merge sort's 116.</div>

<SortSteps src="p6_sort" algorithm="insertion" class="fig-fill mt-sm" />

<!--
**Do:** "run" on 8: 14 comparisons, 9 moves; the dots fill 14 of the 28 places, a pass 1, 1, 2, 2, 5, 2, 1. "32", "run": 181 comparisons, 151 moves.
-->

---
hideInToc: true
---

# A Sum of Codes Is a Weak **Hash**

<div class="card card-primary pad-compact table-compact mt-md">

| Hash, 262 144 buckets | Buckets in use | Fullest bucket | Comparisons a lookup |
|--|--|--|--|
| the sum of the codes | 305 | 2200 | 601 |
| multiply by 31, then add the code | 104 750 | 7 | 1.25 |

</div>

<div class="note-text mt-sm">The 133 041 ids have only 305 different sums. <code>LH000026730</code> and <code>LH000026703</code> share one, for any number of buckets.</div>

<!--
**Say:** Python's hash for text is SipHash (since Python 3.11 the variant siphash13): it mixes every character into every bit.
-->

---
hideInToc: true
---

# The Nearest Pair with a Sort **First**

<div class="card card-primary pad-compact table-compact mt-md">

| Finland's 922 stations | Distances | Nearest pair |
|--|--|--|
| all pairs | 424 581 | 24 m |
| sorted by latitude, compared within 0.1° | 11 909 | 24 m, the same pair |

</div>

<div class="note-text mt-sm">One degree of latitude is 111 km. Two ids at one airfield: LIPERI LENTOASEMA VERTAILUMITT and LIPERI JOENSUUN LENTOASEMA.</div>

---
hideInToc: true
---

# Halving a History of 60 000 **Commits**

<div class="card card-primary pad-compact mt-md">

60 000 commits, one of them broke a result: 16 tests find it, since 2¹⁶ = 65 536.

</div>

<div class="note-text mt-sm">Test the middle commit; keep the half where the result changed.</div>

---
hideInToc: true
---

# How Textbooks Write a **Cost**

<div class="card card-primary pad-compact table-compact mt-md">

| Here | Textbooks | Read |
|--|--|--|
| a scan: N steps | O(N) | order N |
| merge sort: about N log₂ N | O(N log N) | order N log N |
| all pairs: N (N − 1) ÷ 2 | O(N²) | order N squared |

</div>

<div class="note-text mt-sm">The growth without the factor: N (N − 1) ÷ 2 and N² are both O(N²).</div>

---
hideInToc: true
---

# A List That Is Almost **Sorted**

<div class="card card-primary pad-compact table-compact mt-md">

| Python's `sorted` on the 133 041 ids | Seconds |
|--|--|
| in the file's order, 8 places out of order | 0.0006 |
| shuffled | 0.02 |

</div>

<div class="note-text mt-sm"><code>sorted</code> looks for runs that are already in order and merges them.</div>

---
hideInToc: true
class: fill
---

# Seconds Measured Against **N**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_measured.svg">

<div class="note-text mt-sm">Plain Python. One tenfold step in N: the scan moves up one mark, selection sort two.</div>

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
  question="Halving finds an id in a sorted list of 1 000 000 ids in at most:"
  :options="['20 steps', '1000 steps', '500 000 steps', '1 000 000 steps']"
  :correct="0"
  explanation="2²⁰ = 1 048 576 is the first power of 2 at or above 1 000 000: 20 halvings."
/>

---
hideInToc: true
---

<MCQ
  question="A list grows from 1000 to 2000 values. Selection sort's comparisons grow about:"
  :options="['4 times', '2 times', '2.2 times', '1000 times']"
  :correct="0"
  explanation="All pairs: 499 500 for 1000 values, 1 999 000 for 2000. Twice the values, four times the pairs."
/>

---
hideInToc: true
---

<MCQ
  question="Halving on a list that is not in order:"
  :options="['may answer not there for an id that is there', 'stops with an error', 'takes N steps', 'sorts the list first']"
  :correct="0"
  explanation="It trusts the order and throws a half away: on the station list as it comes it misses 1192 of the 133 041 ids, with no error."
/>

---
hideInToc: true
---

<MCQ
  question="The median of 3, 6, 15, 58, 60, 77, 106, 156 is:"
  :options="['59', '58', '60', '60.1']"
  :correct="0"
  explanation="Eight values: halfway between the 4th and the 5th, (58 + 60) ÷ 2 = 59. The mean is 60.1."
/>

---
hideInToc: true
---

<MCQ
  question="The codes of `AB` are 65 and 66. With 16 buckets, the hash sum of the codes, remainder after dividing by 16, gives bucket:"
  :options="['3', '8', '11', '131']"
  :correct="0"
  explanation="65 + 66 = 131 = 8 × 16 + 3: bucket 3."
/>

---
hideInToc: true
---

<MCQ
  question="`x in ids`, with `ids` a list of 133 041 values, costs at worst:"
  :options="['133 041 comparisons', '18 comparisons', '1 comparison', '17.02 comparisons']"
  :correct="0"
  explanation="in on a list is a scan: an id that is not there is compared with every value."
/>
