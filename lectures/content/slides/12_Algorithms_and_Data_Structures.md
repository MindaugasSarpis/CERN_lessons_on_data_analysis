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
**Say:** one command can run a whole analysis; how long it runs depends on the steps inside. Today we count them: how many ids a program reads to find one station, and how many comparisons it makes to sort a list.
**Before the lecture:** a paper dictionary of about 1000 pages (slide 6); a terminal open in the folder with `ghcnd-stations.txt`, `ids2000.txt`, `scan2000.py` and `set2000.py` (slide 33); press one ▶ on slide 14 so the browser's Python is loaded.
**If late, skip in this order:** the "32" runs of slides 38, 41 and 43; the 8- and 4-bucket presses of slide 26; the quick checks of slides 28 and 45.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# An algorithm must be seen to be **believed**.

Donald E. Knuth, *The Art of Computer Programming*, Volume 1, section 1.1, “Algorithms”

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
**Say:** GHCN is the Global Historical Climatology Network, daily weather records collected by NOAA in the US. 133 041 lines of 85 characters and a line end, one per weather station: id, latitude, longitude, elevation in metres, name. `-999.9` stands on 4737 lines: the elevation is unknown.
**Say:** in the row on the card, GSN marks a station of the GCOS Surface Network, and 26730 is its World Meteorological Organization (WMO) number.
**If asked:** the first two letters are a FIPS country code, LH for Lithuania. The code is the file's own label: SOVETSK, `LH000026614`, is in Kaliningrad Oblast, Russia, and the file lists it under LH.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Vilnius Among 133 041 **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_opening.svg">

<!--
**Ask:** how many steps does it take to find one station among 133 041, and why so few? Halving: 17, since each step drops half of what is left.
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

## To find a word in a paper dictionary, open the middle and keep the half that holds it. Repeat.

<!--
**Props:** a paper dictionary of about 1000 pages.
**Do:** the room names a word; find it by halving, and count the openings aloud. About 10, since 2¹⁰ = 1024. No dictionary at hand: a thick book's pages, or go straight to the Say.
**Say:** exact, and it ends: each step says what to do, and the pages left shrink until one is left.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# A List in Memory as Numbered **Cells**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_cells.svg">

<div class="note-text mt-sm">An <strong>array</strong> keeps values in cells numbered from 0. A Python <strong>list</strong> keeps their addresses there.</div>

<!--
**Say:** Vilnius, line 41 656, is cell 41 655. Either way, reading any cell costs one step, because its place in memory is computed from its number: the start plus the number times the size of a cell. Cell 66 520 costs what cell 0 costs. Halving depends on this.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Loop Reads the Cells in **Order**

<div class="note-text">The 22 LH elevations in metres, in the file's order.</div>

<TraceLoop mode="max" src="p6_lh22" values="stations" field="elev" name="elevations" unit="m" class="fig-fill mt-sm" />

<!--
**Ask:** before each "step": is the next value larger than `largest`?
**Do:** "step" four times: 64 (VEJAYCHAY) is larger, 6 is not, 153 and 166 are; `steps` reads 4. "run": 168 m at cell 8, DUKSTAS, and no change after; printed `168 21`.
**Say:** keep the largest so far, compare each next value with it. `[1:]`: from the second value on. `steps` is a counter: one more each time round the loop. 22 values, 21 comparisons.
**If asked:** 21 of the 22 are in Lithuania; SOVETSK lies across the Nemunas, in Russia.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# One Station Found by **Scanning**

<div class="note-text">Vilnius takes 21 steps here, 41 656 in the whole file. <code>break</code> leaves the loop.</div>

<TraceLoop mode="find" src="p6_lh22" values="stations" field="id" name="ids" targets="LH000026502 LH000026730 LH000026731" class="fig-fill mt-sm" />

<!--
**Say:** a **scan**: read from the top until it is found. `break`: leave the loop.
**Ask:** before each "run": how many steps? PALANGA is the first id: 1. VILNIUS: 21. `LH000026731`, not a station: every id is read, 22.
**Do:** "PALANGA", "step": found, `break` lit, printed `1`. "VILNIUS", "run": 21. "not in the list", "run": `break` stays dim to the end, printed `22`.
**Say:** the whole file reads 41 656 ids to reach Vilnius, and 133 041 for an id that is not there.
(~3 min)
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
  \text{at most} \; N \; \text{steps} = 133\,041
  4 \; \text{ids, on average} : \; \frac{1 + 2 + 3 + 4}{4} = 2.5 = \frac{1 + 4}{2}
  N \; \text{ids, on average} : \; \frac{1 + N}{2} = 66\,521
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

Scan 1 000 000 ids. Steps at most? On average?

</template>
<template #answer>

1 000 000, and about 500 000.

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

| | `LH000026728` | `LH000026730` |
|--|--|--|
| places 1 to 9 | `LH0000267` | `LH0000267` |
| place 10 | `2`: code 50 | `3`: code 51 |

</div>

```py
"LH000026728" < "LH000026730"      # True: 50 < 51
```

<div class="note-text mt-sm">A code is a character's number in memory (ASCII). The first difference from the left decides.</div>

<!--
**Say:** halving needs to know which of two ids is smaller: the first place where they differ decides. Capital letters come before small ones: "K" is 75, "k" is 107, so `USS0010k05s` sorts after every `USS0010K…`.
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

<div class="note-text mt-sm">Read the middle, keep the half that can hold Vilnius. Halving takes 4 steps, a scan 21.</div>

<!--
**Do:** three clicks, one row each: the 11th, NIDA `…603`, smaller, keep the right; the 17th, UTENA `…633`, smaller; the 20th, LAZDIJAI `…728`, smaller; the 21st, VILNIUS `…730`, found. Ids left: 22, 11, 5, 2.
**Say:** the dictionary, on ids. Equal: found; smaller: keep the right half; larger: keep the left half.
(~2 min)
-->

---
hideInToc: true
---

# Halving in **Python**

```py {monaco-run} {autorun:false}
wanted = "LH000026730"
low, high = 0, len(ids) - 1    # the ends of what is left
while low <= high:
    middle = (low + high) // 2
    print(middle + 1, ids[middle])   # 11, 17, 20, 21
    if ids[middle] == wanted: break
    if ids[middle] < wanted: low = middle + 1
    else: high = middle - 1
```

<div class="note-text mt-sm"><code>while</code>: repeat as long as the condition holds. <code>//</code>: divide and drop the remainder.</div>

<!--
**Do:** run it: `11 LH000026603`, `17 LH000026633`, `20 LH000026728`, `21 LH000026730`, the four rows of the figure. Then change `wanted` to `"LH000026629"`, Kaunas: five lines, the 11th, 17th, 14th, 15th, 16th.
**Say:** `ids` holds the 22 LH ids, sorted. `low, high = 0, 21`: two names set on one line, the ends of what is left; each step moves one of them past the middle. Four lines printed: 4 steps.
**If asked:** `if …: …` on one line is the same `if` with its block beside it.
(~4 min)
-->

---
hideInToc: true
class: demo
---

# Halving the Sorted List of 133 041 **Ids**

<div class="note-text">Halving reads 17 ids to find Vilnius, a scan 41 656.</div>

<HalvingSearch src="p6_halving" class="fig-fill mt-sm" />

<!--
**Ask:** before the first press: how many ids are left after one step? 66 520.
**Do:** "step": 66 520 ids left.
**Do:** "all steps": 17 steps, Vilnius at place 41 656.
**Do:** "last id", "all steps": 18 steps.
**Do:** "not in the list", "all steps": 17 steps, "none left".
**If asked:** the first middle is `US1GAMT0005`, place 66 521. From 15 ids left the cells show each id's last four characters.
**Say:** the ids are sorted first; each step throws half of what is left away. A place is a position in the sorted list; Vilnius is place 41 656 there and line 41 656 of the file.
(~3 min)
-->

---
hideInToc: true
---

# 133 041 Lies Between 2¹⁷ and **2¹⁸**

<div class="card card-primary pad-compact table-compact mt-md">

| k | 2<sup>k</sup>: 1 doubled k times |
|--|--|
| 17 | 131 072 |
| | <span class="warn">133 041 ids</span> |
| 18 | 262 144 |

</div>

<div class="note-text mt-sm">The last id takes the most steps, 18.</div>

<!--
**Say:** steps 1 to 17 can reach at most 1 + 2 + 4 + … + 65 536 = 131 071 ids. 133 041 is more, so the last 1970 ids, `ZI000067991` among them, need step 18.
**If asked:** the ids left before each step of that search are in For the Curious.
(~2 min)
-->

---
hideInToc: true
---

# log₂ *N*: the Number of **Halvings**

<div class="note-text">log₂ N, read “log two of N”: how many halvings bring N down to 1.</div>

<FormulaSteps class="mt-md" steps="
  \log_2 8 = 3 \quad (8 , \; 4 , \; 2 , \; 1)
  \log_2 16 = 4 \quad (16 , \; 8 , \; 4 , \; 2 , \; 1)
  8 < 12 < 16 : \; \log_2 12 = 3.58
  \log_2 131\,072 = 17
  \log_2 133\,041 = 17.02
" />

<!--
**Ask:** before the third line: log₂ 12 lies between which two whole numbers?
**Say:** 12 lies between 8 and 16, so its log₂ lies between 3 and 4: 3.58. 133 041 is just above 131 072, 1.5% more, so its log₂ is just above 17. The 2 is always written.
**If asked:** on a calculator: log 12 ÷ log 2, log 133 041 ÷ log 2.
(~3 min)
-->

---
hideInToc: true
---

# The Most Steps Halving **Needs**

<div class="note-text">Each step leaves at most half of what was left.</div>

<FormulaSteps class="mt-md" steps="
  \text{after} \; k \; \text{steps, at most} \; \frac{N}{2^k} \; \text{ids are left}
  \frac{N}{2^k} < 1 : \; \text{none is left. So} \; k \; \text{steps are enough once} \; N < 2^k
  22 < 2^5 = 32 : \; \text{at most} \; 5
  133\,041 < 2^{18} = 262\,144 : \; \text{at most} \; 18
" />

<!--
**Say:** fewer than one id left means none left: the search has ended. So look for the first power of 2 above N; its k is the most steps.
**Say:** twice the ids, 266 082 < 2¹⁹ = 524 288: at most 19, one step more; a scan, up to 266 082 steps.
**Ask:** 8 ids, and 8 is itself a power of 2: why 4 steps and not 3? 8, 4, 2, 1: the last id left has to be read too. 2³ = 8 is not above 8; 2⁴ = 16 is.
**If asked:** the loop, run for every one of 8, 22 and 133 041 ids, takes at most 4, 5 and 18 steps. The dictionary's 1000 pages: 1000 < 2¹⁰ = 1024, at most 10.
(~2.5 min)
-->

---
hideInToc: true
---

# Halving 1024 **Ids**

<QuickCheck>
<template #task>

1024 sorted ids, and 2¹⁰ = 1024. Halving takes at most … steps.

</template>
<template #answer>

11: 1024 < 2¹¹ = 2048.

</template>
</QuickCheck>

<!--
**Say:** 10 steps are enough for 1023 ids. 1024 is not below 2¹⁰, so one id more needs one step more.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Where the File Is Out of **Order**

<div class="note-text">The file has 8 places out of order. A small k (107) sorts after K (75).</div>

<HalvingSearch src="p6_halving_file" instruction="Press all steps, then sorted first. Compare the answers." class="fig-fill mt-sm" />

<!--
**Ask:** `USS0010K06S` is line 129 753 of the file: will halving find it? No.
**Do:** "all steps": 17 steps, not found.
**Do:** "sorted first", "all steps": 14 steps, found.
**If asked:** at step 14 the middle is `USS0010k05s`, line 129 752, and K06S falls in the dropped half. On the file as it comes 1192 of 133 041 ids are not found.
**Say:** a small "k" is 107 and sorts after "K", 75: the loop keeps the wrong half and reports no error. 131 849 ids are still found, so nothing looks wrong. Check the order once, or sort.
**If asked:** the other breaks: a block `CA1…` after `CAN…` at line 24 520, one id `MQC00516271` among `USC…`, `USP00381549` after `USP00CA0003`, four more ids with small letters.
(~3 min)
-->

---
hideInToc: true
---

# The Order of a List, Checked in One **Pass**

```py {monaco-run} {autorun:false}
three = ["USS0010K02S", "USS0010k05s", "USS0010K06S"]   # lines 129 751 to 129 753
breaks = 0
before = three[0]
for station in three[1:]:
    if station < before:
        breaks = breaks + 1
    before = station
print(breaks)                # 1
```

<div class="note-text mt-sm">The whole file has 8 breaks in 133 040 comparisons.</div>

<!--
**Say:** each id is compared with the one before it. In order, no id is smaller than the one before: 0 breaks, and halving can be trusted.
**Do:** run it: 1, since "K" (75) comes before "k" (107). Then write `ids` for `three`, twice: 0, the 22 LH ids are in order.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# A **Dict**

A value found by its key in about one step.

<!--
**Say:** halving needs the list sorted first. A dict does not need the order.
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

<div class="note-text mt-sm">A <strong>dict</strong> holds <code>key: value</code> pairs. A list looks up by number, a dict by key.</div>

<!--
**Ask:** before step 4: what does a key that is not there give? A KeyError, and the program stops.
**Say:** a dict pairs keys with values. It needs no scan and no sorted order: the place of a pair is computed from its key.
(~2 min)
-->

---
hideInToc: true
---

# An Id Turned into a Number by a **Hash**

<div class="card card-primary pad-compact table-compact mt-md">

| `L` | `H` | `0` | `0` | `0` | `0` | `2` | `6` | `7` | `3` | `0` |
|--|--|--|--|--|--|--|--|--|--|--|
| 76 | 72 | 48 | 48 | 48 | 48 | 50 | 54 | 55 | 51 | 48 |

</div>

<FormulaSteps class="mt-md" steps="
  76 + 72 + 48 + 48 + 48 + 48 + 50 + 54 + 55 + 51 + 48 = 598
  598 = 37 \times 16 + 6
  \text{remainder} = 6 : \; \text{bucket} \; 6
" />

<div class="note-text mt-sm">A <strong>hash</strong> turns the key's ASCII codes into its <strong>bucket</strong>, a place numbered 0 to 15.</div>

<!--
**Say:** a bucket is the cell of a table where the key is kept. The same key always gives the same bucket. In Python the remainder is `598 % 16`, which gives 6.
**If asked:** a file's checksum is also a number computed from its bytes; it is compared with a kept one to see whether the file changed.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# Sixteen Buckets for the 22 LH **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_buckets.svg">

<div class="note-text mt-sm">A <strong>hash table</strong> is an array of buckets. The 22 ids fill 11 of 16.</div>

<!--
**Say:** the bucket's number is a cell number: one step to reach it, as any cell of an array. Bucket 7 holds four ids; VILNIUS has bucket 6 to itself.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Lookups in 16 **Buckets**

<div class="note-text">A lookup takes 1.8 comparisons on average, a scan 11.5. VILNIUS takes 1, VARENA 3.</div>

<HashBuckets src="p6_hash" class="fig-fill mt-sm" />

<!--
**Skip if late:** the presses on 8 and 4 buckets.
**Ask:** before two presses, a prediction each: the comparisons for "not a station" (4); the average at 8 buckets (2.4).
**Do:** "drop next id": PALANGA, 595, bucket 3.
**Do:** "drop all": the 22 ids fill 11 of the 16 buckets.
**Do:** look up VILNIUS: 1 comparison. VARENA: 3.
**Do:** "not a station": 4 comparisons, then "not there".
**Do:** buckets to 8: average 2.4; to 4: 3.4.
**Say:** with fewer buckets, each holds more ids. The scan's 11.5 is (1 + 22) ÷ 2.
(~3.5 min)
-->

---
hideInToc: true
---

# The Comparisons of a Lookup in a **Bucket**

<div class="note-text">One comparison, plus half the others in the bucket. The hash must divide the ids evenly.</div>

<FormulaSteps class="mt-sm" steps="
  \text{bucket} \; 7 : \; \frac{1 + 2 + 3 + 4}{4} = 2.5 = 1 + \frac{3}{2}
  22 \; \text{ids,} \; 16 \; \text{buckets:} \; \frac{21}{16} = 1.3 \; \text{others} , \; 1 + \frac{1.3}{2} = 1.7 \quad (\text{counted:} \; 1.8)
  133\,041 \; \text{ids,} \; 262\,144 \; \text{buckets:} \; \frac{133\,040}{262\,144} = 0.5 \;\to\; 1.25 \quad (\text{another hash, counted:} \; 1.25)
" />


<!--
**Say:** bucket 7 holds TELCHAJ, SIAULIAI, SOVETSK and KYBARTAI: 1, 2, 3 and 4 comparisons. The mean is 2.5: the id itself, and half of the 3 others, since on average half of them stand before it.
**Say:** the other ids are divided over the buckets, so an id shares its bucket with 21 ÷ 16 of them on average. The count over the 22 is 39 comparisons, 39 ÷ 22 = 1.8.
**Say:** the hash must divide the ids evenly. 22 ids in 8 buckets: 2.3 by the rule, 2.4 counted. The last line has another hash: multiply by 31 before adding each code. The sum of the codes gives the 133 041 ids only 305 different numbers; with it the same lookup would take 601 comparisons, not 1.25.
**Say:** with more buckets than ids, and a hash that divides them evenly, most ids are alone: about 1 comparison, for 22 ids or for 133 041.
**If asked:** 262 144 = 2¹⁸ is also the number of cells in Python's set of these ids.
(~2.5 min)
-->

---
hideInToc: true
---

# The Bucket of **LH000026629**

<QuickCheck>
<template #task>

The codes of Kaunas, `LH000026629`, add up to 605. Its bucket?

</template>
<template #answer>

Bucket 13: 605 = 37 × 16 + 13.

</template>
</QuickCheck>

<!--
**Skip if late.**
(~1 min)
-->

---
hideInToc: true
---

# Steps to Find One Id: List, Sorted List, **Dict**

<div class="card card-primary pad-compact table-compact mt-md">

| To find an id | Steps | Needs |
|--|--|--|
| list: a scan | at most 133 041 | nothing |
| sorted list: halving | at most 18 | the list sorted first |
| dict or set: a hash | about 1 | more buckets than ids |

</div>

<div class="note-text mt-sm">A <strong>set</strong>: a dict with keys only.</div>

<!--
**Say:** memory is traded for steps: for the 133 041 ids the dict's table takes 3.8 MB, the set 4.2 MB, the list 1.1 MB.
**If asked:** "about 1" is Python's dict, whose table grows with its keys. In 16 buckets the 133 041 ids would lie about 8000 to a bucket.
(~1.5 min)
-->

---
hideInToc: true
---

# A Tally Kept in a **Dict**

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

<div class="note-text mt-sm">The key is the first two characters, the value how many so far.</div>

<!--
**Say:** the loop counts stations, with the country code as the key; `if code not in counts` starts a new key at 0. One pass over the rows; each row costs one lookup. EN is Estonia, LG Latvia.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Stations per Country **Code**

<div class="note-text">One pass over 133 041 rows gives a count for each country code.</div>

<TallyByKey src="p6_tally" mode="key" pin="LH" :start="6" class="fig-fill mt-sm" />

<!--
**Ask:** before "all rows": which code is the largest, and how many keys? US, with 78 570; 218 keys.
**Do:** "next row": GUASIMON adds a fifth key, NU.
**Do:** "all rows": 218 keys, US 78 570 (59%), LH 22.
**If asked:** the opening has read six rows, 4 keys. After US come AS 17 088 (Australia), CA 9906, BR 5989.
**Say:** one scan per code would cost 218 × 133 041 = 29 million steps; the tally takes one pass.
**If asked:** the codes are FIPS: AS is Australia, LT is Lesotho. 40 codes have one station each. The demo reads the rows shuffled, not from the top of the file; the counts at the end are the same.
(~3 min)
-->

---
hideInToc: true
---

# Which of 2000 Ids Are in the **List**

<MachineCheck
  asked="Find which of these 2000 station ids are in GHCN's station list."
  tool="Claude, told to answer as a chat assistant that runs Python; files given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="1403 of the 2000 lines are in the list, 1397 different ids (six stand twice)"
  machine="all three: a set of the 133 041 ids first. Two led with 1403 lines, one with 1397 ids"
/>

```py
S = set(sid)                         # sid: the first 11 characters of every line
found = [x for x in ids if x in S]
```

<div class="note-text mt-sm">Keep each id that is in <code>S</code>. <code>in</code> on a set costs about one comparison.</div>

<!--
**Say:** the 2000 ids were made for this check: 1000 drawn from the station list, and 1000 more with their last character changed; 403 of these are other stations' ids.
**Say:** the prompt as a student types it, both files given, in three new sessions. All three ran code and built a set of the 133 041 ids before testing a single id: no scan. In the code shown, run 1's, `ids` holds the 2000 wanted ids and `sid` the 133 041 station ids.
**Ask:** the same line with `sid`, a list, in place of `S`: how many comparisons for 2000 ids? At most 2000 × 133 041 = 266 million.
**Say:** `in` is written as one word whatever it costs: on a set one bucket, on a list a scan.
(~4 min)
-->

---
hideInToc: true
class: live
---

# The Check of 1403 by Scan, Set and **Halving**

<MachineCheck part="check"
  verify="three methods give 1403; the comparisons of the scan and of the halving loop counted"
  validate="what is counted: 1403 lines, or 1397 different ids">

| Method | Comparisons | Seconds | In the list |
|--|--|--|--|
| A scan per id (`in` on a list) | 169 004 756 | 0.65 | 1403 |
| A set, one lookup per id | about 2 000 | 0.00003 | 1403 |
| The halving loop, on the sorted list (the sort not counted) | 32 667 | 0.002 | 1403 |
| The same loop, on the file as it comes | 32 719 | – | 1392 |

</MachineCheck>

<div class="note-text mt-sm">The first three rows agree on 1403. The last misses 11 ids, with no error.</div>

<!--
**Prepared:** a terminal open in the folder with `ghcnd-stations.txt`, `ids2000.txt`, `scan2000.py` and `set2000.py` (the workbook's lecture page).
**Live:** `python scan2000.py` prints `1403 169004756`, then 1403 in about 0.65 s; `python set2000.py` prints 1403 and about 0.0001 s to look up. The seconds depend on the laptop.
**Say:** one change, a set of the station ids, `set(sid)` on slide 32: the 2000 lookups take thousands of times fewer seconds. Building the set costs 0.003 s once. Row 4 is the file out of order: 11 of the 2000 missed, with no error; only a second method shows it. The 1403 counts lines; six ids stand twice, so 1397 different ids.
**If asked:** the halving loop makes 5200 times fewer comparisons than the scan and takes about 300 times fewer seconds: `in` runs inside Python's compiled code, the loop line by line.
**If asked:** the table's 0.00003 s is the fastest of five repeats: from the second, each id's hash is already computed and kept with the text. One run, as in `set2000.py`, takes about 0.0001 s.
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

<div class="note-text mt-sm">In the order of the file, with the names as the file writes them.</div>

<!--
**Say:** eight of the 22, small enough to count every comparison.
(~1 min)
-->

---
hideInToc: true
class: room
---

# Eight Volunteers Sorted by **Height**

## The shortest one left steps to the front. Repeat.

<div class="note-text mt-md">Compare two at a time, and count every comparison aloud.</div>

<!--
**Props:** eight volunteers, nothing else.
**Do:** eight volunteers in a row, in any order. Find the shortest by comparing two at a time; the room counts each comparison aloud: 7. The shortest steps to the front. Again among the seven left: 6. To the end: 28.
(~5 min)
-->

---
hideInToc: true
---

# Selection Sort: the Smallest to the **Front**

<div class="card card-primary pad-compact mt-md">

1. Find the smallest unsorted value.
2. Swap it to the front.
3. Repeat.

</div>

<FormulaSteps class="mt-sm" steps="
  7 + 6 + 5 + 4 + 3 + 2 + 1 = 28 \; \text{comparisons for 8 values}
" />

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
**Skip if late:** the "32" run.
**Ask:** before the presses: which bar goes to the front first? NIDA, 3 m.
**Do:** "compare" seven times: NIDA swaps with PALANGA; 7 comparisons.
**Do:** "run": 28 comparisons, 3 swaps.
**Ask:** before "run" on 32: how many comparisons? 496.
**Do:** "32", "run": 496 comparisons.
**If asked:** the 32 are Latvia's stations (code LG) in the order of the file; "16" is the first 16 of them; 27 swaps.
**Say:** four times the bars: 496 ÷ 28 = 17.7 times the comparisons, close to 4² = 16. A value already at the front stays: 7 passes, 3 swaps.
(~3 min)
-->

---
class: fill
hideInToc: true
clicks: 1
---

# The Comparisons of Selection Sort as a **Triangle**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_triangle_1.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_triangle_2.svg">

<div class="note-text mt-sm">Two triangles make 8 × 7 = 56 dots, so one is 28.</div>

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

<div class="note-text mt-md">This is the number of pairs among <em>N</em> things, about half of <em>N</em>².</div>

<!--
**Say:** each of the N values pairs with N − 1 others, and each pair is counted once: half of N (N − 1). For the whole list, 8.85 × 10⁹ comparisons.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Merging Two Sorted **Lists**

<div class="note-text">Compare the two fronts and take the smaller. Each comparison places one value.</div>

<SortSteps src="p6_sort" algorithm="merge" last-merge sync-id="Two" class="fig-fill mt-sm" />

<!--
**Skip if late:** the "32" run.
**Ask:** before the first press: which value goes first, and which is compared with which? 6 against 3; 3 goes first.
**Do:** "compare" seven times: 7 comparisons; 156 moves without one.
**Do:** "32", "run": 31, at most 31.
**Say:** each comparison places one value, so merging N values takes fewer than N comparisons.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Merge Sort: Halve, Sort the Halves, **Merge**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_merge_levels.svg">

<div class="note-text mt-sm">Three levels, since log₂ 8 = 3. The comparisons counted are 4 + 4 + 7 = 15.</div>

<!--
**Say:** halving again: 8, 4, 2, 1 gives three levels. At most 8 comparisons a level: at most 24. Pairs: 4 comparisons; fours: 2 + 2 = 4; the eight: 7.
**If asked:** any eight values take 12 to 17.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# Merge Sort on the Eight **Elevations**

<div class="note-text">Selection sort took 28 comparisons on these 8 bars and 496 on 32.</div>

<SortSteps src="p6_sort" algorithm="merge" class="fig-fill mt-sm" />

<!--
**Skip if late:** the "32" run.
**Ask:** before "run": how many comparisons on 8? And on 32? 15 and 116.
**Do:** "run" on 8: 15 = 4 + 4 + 7; at most 3 × 8 = 24.
**Do:** "32", "run": 116; at most 5 × 32 = 160.
**Say:** selection sort on the same 32 took 496. 28 ÷ 15 is about 2; 496 ÷ 116 is about 4: the gap widens as the list grows.
(~3 min)
-->

---
hideInToc: true
---

# Comparisons of Merge Sort for *N* **Values**

<FormulaSteps class="mt-sm" steps="
  \text{comparisons} \le \text{levels} \times N
  8 , \; 4 , \; 2 , \; 1 : \; 3 \; \text{levels} , \; 3 \times 8 = 24 \; \text{at most} \quad (\text{counted:} \; 15)
  133\,041 , \; 66\,521 , \; \ldots , \; 2 , \; 1 : \; 18 \; \text{levels}
  18 \times 133\,041 = 2\,394\,738 \; \text{at most} \quad (\text{counted:} \; 2\,096\,728)
" />


<div class="note-text mt-sm">≤ reads “at most”. Halving for a sort rounds up (66 521), since no value is dropped.</div>

<!--
**Say:** halve until every piece is one value. 133 041 splits into 66 520 and 66 521; the larger half sets the number of levels: 133 041, 66 521, 33 261, 16 631, 8316, 4158, 2079, 1040, 520, 260, 130, 65, 33, 17, 9, 5, 3, 2, 1: 18. A search drops the id it reads, so its halves round down.
**Say:** 2.1 million comparisons against selection sort's 8.85 × 10⁹: about 4200 times fewer. Books write this growth N log₂ N: 17.02 × 133 041 = 2.26 million. It gives the size, not the exact count.
**If asked:** counted on the ids in a shuffled order; 0.16 s in plain Python. Levels are a whole number, so the bound is 18 × N, not 17.02 × N.
**If asked:** could another sort do much better? Not by comparing. k comparisons have at most 2^k outcomes, and N values stand in N! orders, so a shuffled list needs log₂ N! = 2 072 631 on average. Merge sort's 2 096 728 is 1.2% above.
(~3 min)
-->

---
hideInToc: true
---

# Comparisons to Sort 16 **Values**

<QuickCheck>
<template #task>

16 values. Comparisons of selection sort? Of merge sort, at most?

</template>
<template #answer>

120, and 4 × 16 = 64.

</template>
</QuickCheck>

<!--
**Skip if late.**
(~1 min)
-->

---
hideInToc: true
---

# After How Many Lookups a Sort First Costs **Less**

<div class="note-text">A scan costs 66 521 per lookup, halving 18. The sort is paid once.</div>

<FormulaSteps class="mt-sm" steps="
  66\,521 − 18 = 66\,503 \; \text{saved by each lookup}
  \frac{2\,096\,728}{66\,503} = 31.5 : \; \text{cheaper from the 32nd lookup on}
" />

<div v-click="2" class="card card-primary pad-compact table-compact mt-md">

| Lookups | A scan each | The sort, then halving |
|--|--|--|
| 31 | 2 062 151 | 2 097 286 |
| 32 | 2 128 672 | 2 097 304 |
| 2000 | 133 042 000 | 2 132 728 |

</div>

<!--
**Ask:** one id to find in a list that is not sorted: sort it first? No: one scan reads 66 521 ids on average, the sort alone makes 2 096 728 comparisons.
**Say:** for the 2000 ids of the machine check the scan made 169 004 756 comparisons, more than the 133 042 000 of the table: 597 of the 2000 are not in the list, and each of those reads all 133 041. The sort and the halving together make 2 096 728 + 32 667 = 2 129 395: 79 times fewer.
**If asked:** the sort is counted on the ids shuffled. The file as it comes has only 8 breaks and sorts for less.
**If asked:** this counts every comparison as equal. In seconds on that laptop: one scan with `in` 0.65 ÷ 2000 = 0.00033 s, `sorted` on the shuffled ids 0.02 s, so sorting pays from about the 60th lookup.
(~2 min)
-->

---
hideInToc: true
---

# The Two Ends of the List Sorted by **Elevation**

<div class="card card-primary pad-compact table-compact mt-md">

| Place in the sorted list | Elevation | Station |
|--|--|--|
| 1 to 4 737 | <span class="warn">−999.9 m</span> | 4737 lines |
| 4 738 | −350.0 m | GHOR SAFI, Jordan |
| … | | |
| 133 041 | 5033.0 m in the file | KAZBEK MOUNTAIN, Georgia |

</div>

<div class="note-text mt-sm">−999.9 marks an unknown elevation, on 3.6% of the lines. Sorted, the marks come first.</div>

<!--
**Say:** the same list, now sorted by elevation.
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

| | The eight | |
|--|--|--|
| Median | (58 + 60) ÷ 2 | 59 m |
| 25th **percentile** | 0.25 × 8 = 2 places: between 6 and 15 | 10.5 m |
| Mean | 481 ÷ 8, no sorting | 60.1 m |

</v-clicks>

</div>

<div class="note-text mt-sm">Half the values lie below the <strong>median</strong>. A given share lies below a <strong>percentile</strong>.</div>

<!--
**Do:** three clicks: the median (the 4th and 5th cells light), the 25th percentile (the 2nd and 3rd), the mean.
**Say:** an even count: the median is halfway between the two middle values. Both the median and the percentile need the list sorted, then a count along of share × N places. The mean needs one pass and no sorting.
**If asked:** halfway between 6 and 15 is 10.5 m; libraries place it by other rules (Python's `statistics.quantiles` gives 8.25 m for these eight). With many values the rules agree.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# The Median and the Mean of All **Elevations**

<div class="note-text">The 4737 marks move the mean by 53 m, the median by 11 m.</div>

<SortedShare src="p6_sorted_elev" class="fig-fill mt-sm" />

<!--
**Ask:** before the slider moves: what stands a quarter of the way along? 106.4 m. And the mean, 496.2 m: how far along is it? 70.5%.
**Do:** the opening, 50%: 269.4 m, mean 496.2 m.
**Do:** slider to 25: 106.4 m.
**Do:** "with the marks": 258.2 m, mean 443.0 m.
**If asked:** 75% reads 607.0 m, 90% 1461.0 m.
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
**Say:** the counts so far: 18, 133 041, 2.1 million and 8.85 × 10⁹, all for one length of list. Now the length changes.
(~0.5 min)
-->

---
class: fill
hideInToc: true
clicks: 1
---

# The Logarithmic **Axis**

<img v-if="$clicks === 0" class="fig fig-fill mt-sm" src="/figures/viz_p06_log_axis_linear.svg">
<img v-if="$clicks === 1" class="fig fig-fill mt-sm" src="/figures/viz_p06_log_axis.svg">

<div class="note-text mt-sm">Each mark is ten times the one below.</div>

<!--
**Do:** first the linear axis: halving 18, a scan 133 041 and merge sort 2 096 728 all sit at zero beside selection sort's 8 849 887 320. Click: the same four counts on marks 1, 10, 100 … 10¹⁰.
**Say:** on a logarithmic axis equal distances are equal factors, so 18 and 8 849 887 320 fit on one axis.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Steps for *N*, *N* log₂ *N* and All **Pairs**

<div class="note-text">The <strong>cost</strong> is how steps grow with <em>N</em>. At 1000, all pairs take 499 500.</div>

<CostCurves src="p6_cost" :n-min="8" :n-max="133041" class="fig-fill mt-sm" />

<!--
**Ask:** before the press on 2000: how many times do the pairs grow? 4 times.
**Do:** 1000, then 2000: × 2, 2.2, 4.0.
**Do:** 1000, then 10 000: × 10, 13.3, 100.
**If asked:** at 133 041 the pairs are 8 849 887 320, half of N². On "linear axes" two curves lie close to zero.
**Say:** twice the list, four times the pairs: that is "grows as N²". On logarithmic axes a power is a straight line and its slope is the power: 1 for the scan, 2 for the pairs. One tenfold step in N, from 1000 to 10 000: N moves up one mark, the pairs two marks, N log₂ N a little more than one. The open dots are the comparisons counted on the slides before: selection sort's 28, 120, 496 lie on the pairs curve; merge sort's lie under N log₂ N, which gives only the size of its count: 2.26 million lies between the 2 096 728 counted and the bound 2 394 738.
(~3 min)
-->

---
hideInToc: true
---

# The Run Time for 133 041 Ids, from a Run on **4000**

<div class="note-text">Selection sort in plain Python, timed on one laptop.</div>

<FormulaSteps class="mt-md" steps="
  4000 \; \text{ids:} \; \frac{4000 \times 3999}{2} = 7\,998\,000 \; \text{comparisons} , \; 0.14 \; \text{s}
  8000 \; \text{ids:} \; 2^2 \times 0.14 \; \text{s} = 0.56 \; \text{s} \quad (\text{measured:} \; 0.63 \; \text{s})
  \frac{133\,041}{4000} = 33.26
  33.26^2 = 1106
  1106 \times 0.14 \; \text{s} = 155 \; \text{s} = 2.6 \; \text{min}
" />

<!--
**Ask:** before the second line: twice the ids, how many seconds? Four times as many.
**Say:** the seconds follow the comparisons, and the comparisons grow as N²: 33.26 times the ids, 1106 times the comparisons.
**Say:** the check on 8000 ids: predicted 0.56 s, measured 0.63 s, 12% more. That is close enough to know that the full run takes minutes.
**If asked:** from the 8000 run instead: (133 041 ÷ 8000)² × 0.63 s = 174 s, 2.9 min. Each time is the fastest of a few repeats; the scaling takes the seconds per comparison as constant.
(~2 min)
-->

---
hideInToc: true
---

# All-Pairs Time on Twice the **Rows**

<QuickCheck>
<template #task>

Comparing every pair of rows takes 10 s. On twice the rows, about …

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
class: cern fill
---

# Track Finding at LHCb: Hits Joined in Pairs and **Triplets**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_track_hits.svg">

<div class="note-text mt-sm">A <strong>track</strong> is one particle's hits. The <strong>trigger</strong> kept or dropped 30 million crossings a second.</div>

<!--
**Say:** LHCb is a detector at CERN's Large Hadron Collider. A crossing: two bunches of protons meet inside it.
**Say:** in the run of 2022–2026, 30 million of the 40 million crossings a second held collisions at LHCb. Allen was the first level of LHCb's trigger, on about 500 graphics cards. In the figure 5 hits a plane give 5 × 5 = 25 pairs between two planes and 5 × 5 × 5 = 125 triplets, and at most 5 of these are particles: pairs grow as N², triplets as N³. Allen sorted the hits of each plane by angle, formed seeds of three hits from consecutive planes, "triplets", and extended them; it compared only hits in narrow windows, and did it in parallel. Source: doi.org/10.1007/s41781-020-00039-7.
**If asked:** 30 million crossings a second ÷ 500 cards = 60 000 a second for each card, 17 µs a crossing on average; a card works on many crossings at once.
(~2 min)
-->

---
hideInToc: true
---

# The Steps to Find **Vilnius**

<div class="card card-primary pad-compact table-compact mt-md">

| To find Vilnius | Steps | Needs |
|--|--|--|
| a scan | 41 656 | nothing |
| halving | 17 | a sorted list |
| a dict | about 1 | a hash and buckets |

</div>

<div class="note-text mt-sm">Halving takes at most 18 steps, since 133 041 < 2¹⁸.</div>

<!--
**Say:** the opening's question, answered: each halving throws away half of what is left, and a hash computes the place.
**Say:** every step counted here ran after the one before it, on one core. Work that can be split runs on many cores at once.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Searching | count the steps of a scan and of halving, and check the order first |
| Dict | find a key's bucket, and count per key in one pass |
| Sorting | count the comparisons of both sorts, and read the median of a sorted list |
| Cost | say how the steps grow with N, and predict a run time |

</div>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Code and second examples, for after the lecture.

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
**Say:** the inner loop is a scan, started one place later each time. `smallest` and `later` are places, not values.
**If asked:** `range(7)` gives 0 to 6; `range(3, 8)` gives 3 to 7. Python reads both values on the right before it stores either.
-->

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
**Do:** in the demo "Lookups in 16 Buckets", set 32 buckets: the average stays 1.8. The sums of the 22 LH ids lie between 594 and 605, fewer than 16 different values, so no bucket splits.
**Say:** Python's hash for text is SipHash (since Python 3.11 the variant siphash13): it mixes every character into every bit.
**If asked:** is 104 750 what an even hash gives? With 133 041 ÷ 262 144 = 0.51 ids a bucket, a bucket stays empty with chance e^−0.51 = 0.60, which leaves 104 335 in use.
-->

---
hideInToc: true
class: fill
---

# The Nearest Pair of **Stations**

<img class="fig fig-fill mt-sm" src="/figures/viz_p06_pairs_lh.svg">

<div class="note-text mt-sm">22 stations: 231 distances. 133 041 stations: 8.85 × 10⁹ distances, 38 min in plain Python.</div>

<!--
**Say:** every pair, once: the triangle again, 22 × 21 ÷ 2 = 231. The nearest: PALANGA and KLAIPEDA, 26.1 km. The 38 min come from 3.9 million distances a second, measured on Germany's 1 028 895 airport pairs.
**If asked:** in the whole list the answer is 0 km: 1321 places carry two or more ids.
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

# Ids Left at Each Step of the Longest **Search**

<div class="card card-primary pad-compact table-compact mt-md">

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

<div class="note-text mt-sm">With 33 260 ids left, the middle is the 16 630th: 16 629 lie before it and 16 630 after.</div>

<!--
**Say:** the ids left before each step of the search for the last id, `ZI000067991`. A step reads the middle id, drops it and one side: what stays is at most half, rounded down. 33 260 ids: 16 629, the middle one, 16 630.
-->

---
hideInToc: true
---

# Halving ROOT's History of 99 890 **Commits**

<div class="note-text">ROOT: CERN's data-analysis software. Suppose one commit, a saved change, broke a result: test the middle one, keep the half where it changed.</div>

<FormulaSteps class="mt-md" steps="
  99\,890 \; \text{commits:} \; 49\,945 , \; 24\,973 , \; \ldots , \; 2 , \; 1 \; \text{left} : \; 17 \; \text{tests}
  131\,072 \; \text{commits:} \; 65\,536 , \; 32\,768 , \; \ldots , \; 2 , \; 1 \; \text{left} : \; 17 \; \text{tests}
  131\,072 \; \text{ids:} \; 65\,536 , \; 32\,768 , \; \ldots , \; 2 , \; 1 , \; 0 \; \text{left} : \; 18 \; \text{steps}
" />

<div class="note-text mt-md">The last commit left needs no test. The last id left is read: the wanted one may be absent.</div>

<!--
**Say:** the commits left after each test, the larger half each time: 49 945, 24 973, 12 487, 6244, 3122, 1561, 781, 391, 196, 98, 49, 25, 13, 7, 4, 2, 1. The tested commit may be the one that broke the result, so it stays in its half; a search drops the id it has read.
**Say:** one of the commits did break it, so the last one left needs no test. A wanted id may be missing from the list, so the last one left is read: one step more at a power of 2.
**If asked:** 99 890 ids take at most 17 steps too: 99 890 < 2¹⁷ = 131 072. ROOT's history as of 21 December 2026.
-->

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
  explanation="1 000 000 < 2²⁰ = 1 048 576: at most 20 steps."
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
  explanation="Halving assumes the order and drops a half each step: on the station list as it comes it misses 1192 of the 133 041 ids, with no error."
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
