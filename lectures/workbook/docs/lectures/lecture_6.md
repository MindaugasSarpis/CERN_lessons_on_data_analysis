# 6: Algorithms and Data Structures

How many steps does it take to find one station among 133 041, and why so
few? The lecture answers on one file: GHCN-Daily's station list, one line
per weather station. Vilnius, `LH000026730`, is line 41 656. Read from the
top, a program reads 41 656 ids to reach it; halving the sorted list reads
17; a dict computes its place from the key and reads about one. The
lecture counts the steps of each: a scan, halving and a hash; then the
comparisons of two sorts, selection sort (28 for eight values, 8.85 × 10⁹
for the whole list) and merge sort (15, and 2 096 728); then how those
counts grow with the length of the list.

The slides are schematic: code with its output, figures, demos, a formula
with its numbers. The section **Lecture notes** below says in full
sentences what the slides leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (character codes, 2^k);
[Inside a Computer](lecture_2.md) (memory cells, the logarithmic axis);
[The Command Line](lecture_3.md) (a checksum; a tally by key; the
remainder); [Python and Environments](lecture_4.md) (a list, a loop,
counting from 0, `count = count + 1`).
**Used later in:** [Data Visualisation](lecture_7.md) (counts in bins);
Describing Data and Probability (the median, percentiles); From a Laptop
to the Grid (run time on many machines); Machine Learning (pairs of
words).

## What the lecture covers

1. **The data and the question** (slides 1–4): the station list of
   GHCN-Daily; Vilnius among 133 041 stations.
2. **Searching** (slides 5–21): what an algorithm is; the largest number,
   step by step; a list as numbered cells; a loop with a counter; a scan
   and its steps for N ids; how two ids compare; halving on the 22 LH
   stations, in Python, and on the whole list (demo); log₂ N; the file out
   of order (demo).
3. **A dict** (slides 22–32): a `dict`; a hash as arithmetic on codes;
   sixteen buckets; lookups (demo); list, sorted list and dict compared; a
   tally per country code (demo); the machine check.
4. **Sorting** (slides 33–48): eight stations; eight volunteers sorted by
   height (with the room); selection sort, its demo, its code and its
   triangle of comparisons; merging; merge sort, its demo and its count;
   the two ends of the sorted elevations; the median and a percentile
   (demo).
5. **Cost** (slides 49–56): the logarithmic axis; N, N log₂ N and all
   pairs (demo); the nearest pair of stations; track finding at LHCb; the
   answer; the recap.
6. **For the Curious** (57–64), **Check Yourself** (65–71), Glossary.

Five **Quick Check** slides (12, 20, 27, 45, 52) state a task; the answer
appears on a click.

## Mathematics used for the first time

| Notion | Slides | The number |
|--|--|--|
| *N*, how many values | 11 | a scan: at most N = 133 041 steps, on average (1 + N) ÷ 2 = 66 521 |
| log₂ *N*, the number of halvings | 16–19 | log₂ 133 041 = 17.02: 17 steps to Vilnius, 18 at most |
| ≤, "at most" | 18 | 2¹⁷ = 131 072 < 133 041 ≤ 2¹⁸ = 262 144 |
| the pairs among N, N (N − 1) ÷ 2 | 39–40 | 8 × 7 ÷ 2 = 28; 133 041 × 133 040 ÷ 2 = 8 849 887 320 |
| levels × N, the bound of merge sort | 42–44 | 3 × 8 = 24 (counted 15); 18 × 133 041 = 2 394 738 (counted 2 096 728) |
| the median and a percentile | 47–48 | (58 + 60) ÷ 2 = 59 m; 0.25 × 128 304 = 32 076 places: 106.4 m |

**The course's rule for a percentile**, used by every data script of the
course: share × N places along the sorted values; a whole number: halfway
between that value and the next; otherwise the next value up. For the
eight elevations, 0.25 × 8 = 2 places: halfway between the 2nd and the 3rd,
(6 + 15) ÷ 2 = 10.5 m. Libraries interpolate differently on few values
(Python's `statistics.quantiles` gives 8.25 m by its default rule,
"exclusive", and 12.75 m by "inclusive"); on the 128 304 real elevations
every rule gives the same 106.4 m and 607.0 m.

## Lecture notes

### The data and the question (slides 1–4)

The station list of GHCN-Daily, the Global Historical Climatology Network
of daily weather records, is published by NOAA's National Centers for
Environmental Information at
`https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt`. The
copy of 17 December 2026 (SHA-256 `c0269123…2056`; the same file on 21
December) has 133 041 lines of 85 characters and a line end, 11 441 526 =
133 041 × 86 bytes, ASCII only. Its readme (version 3.35) gives the
columns: id (characters 1–11), latitude (13–20), longitude (22–30),
elevation in metres (32–37), state (39–40), name (42–71), GSN flag
(73–75), HCN/CRN flag (77–79), WMO id (81–85). An unknown elevation is
written `-999.9` ("missing = -999.9"), on 4737 lines, 3.6%. The id's
first two characters are a FIPS country code, the third a network code,
the rest the station's number. FIPS is not ISO: `LH` is Lithuania, `LT`
Lesotho, `AS` Australia (`ghcnd-countries.txt`, 219 lines).

The file's terms: NOAA's record `gov.noaa.ncdc:C00861` asks for the
citation Menne, M. J., et al. (2012): Global Historical Climatology
Network - Daily (GHCN-Daily), Version 3, doi:10.7289/V5D21VHZ, with the
access date; "In most cases, electronic downloads of the data are free."
No licence is named; it is not CC0.

The code is the file's label, not a border. 22 ids begin with `LH` (lines
41 636–41 657, in order). One of them, line 41 647, `LH000026614  55.0800
21.9300   37.0    SOVETSK`, is Sovetsk, the former Tilsit, in Kaliningrad
Oblast, Russia, on the south bank of the Nemunas, 2.8 km from the town's
coordinates. The lecture says "the 22 stations with the code LH".

Vilnius, `LH000026730  54.6331   25.1000  156.0    VILNIUS
GSN     26730`, is line 41 656.

### Searching (slides 5–21)

An algorithm is a finite list of exact steps from an input to an output.
Finding a word in a paper dictionary of about 1000 pages by opening the
middle, keeping the half that holds the word and repeating takes about 10
openings, since 2¹⁰ = 1024. The largest of four numbers (77, 6, 156, 106:
the elevations of Kaunas, Klaipėda, Vilnius and Šiauliai) takes 3
comparisons; of the 22 LH elevations, 21 comparisons give 168 m, DUKSTAS.

A list is stored as an array: values in numbered cells, side by side.
Python numbers the cells from 0, so cell 41 655 is line 41 656. Reading any
cell costs one step, because its place in memory is the start plus its
number times the size of a cell; halving depends on that.

A scan reads from the top until it finds the id: 21 steps for Vilnius
among the 22, 41 656 in the whole list, 133 041 for an id that is not
there. With N ids and every id asked for equally often, the steps 1, 2,
…, N are evenly spaced, so their mean is halfway between the first and the
last: (1 + N) ÷ 2 = 66 521 for the whole list; for four ids, (1 + 2 + 3 +
4) ÷ 4 = 2.5; for the 22, 253 ÷ 22 = 11.5.

Ids are compared as text, code by code from the left: `LH000026728` comes
before `LH000026730` because at place 10 the code of "2" (50) is smaller
than that of "3" (51). Capital letters come before small ones: "K" is 75,
"k" is 107.

Halving reads the middle id of what is left: equal to the wanted one,
found; smaller, keep the right half; larger, keep the left half. Among the
22 LH ids Vilnius takes 4 steps (the 11th NIDA, the 17th UTENA, the 20th
LAZDIJAI, the 21st VILNIUS; ids left 22, 11, 5, 2), Kaunas `LH000026629`
5 (the 11th, 17th, 14th, 15th, 16th). In the sorted list of 133 041 ids
Vilnius takes 17 steps (ids left 133 041, 66 520, 33 260, 16 629, 8314,
4156, 2077, 1038, 518, 258, 128, 64, 31, 15, 7, 3, 1; the first middle is
`US1GAMT0005`, place 66 521 of the sorted list); the last id, `ZI000067991`, takes 18, the
most any id needs. 65 536 ids are found in 17 steps, 1970 in 18; the mean
is 16.03.

log₂ N, read "log two of N", is the number of halvings that bring N down
to one: log₂ 8 = 3, log₂ 1024 = 10, log₂ 131 072 = 17, log₂ 133 041 =
17.02. Since 2¹⁷ = 131 072 < 133 041 ≤ 2¹⁸ = 262 144, halving needs at
most 18 steps. Doubling the list adds one step: 19 for 266 082 ids, 20 for
1 000 000, 21 for 2 000 000.

The file is almost in order of id, not quite: comparing ids as Python
compares text, the order breaks in 8 places (a block `CA1…` after `CAN…` at
line 24 520; `MQC00516271` among `USC…`; `USP00381549` after `USP00CA0003`;
five ids with small letters, the first `USS0010k05s` at line 129 752).
Halving on the file as it comes misses 1192 of the 133 041 ids and reports
each as not there; after sorting it misses none. Vilnius is line 41 656 in
the file and in the sorted list alike.

The demo of slide 21 runs the loop on the file as it comes. For
`USS0010K06S`, line 129 753, it takes 17 steps; at step 14, with 15 ids
left, the middle is `USS0010k05s` at line 129 752, which compares as
larger, so the left half is kept and the wanted id is dropped; steps 15 to
17 read lines 129 748, 129 750 and 129 751, and the answer is "not found".
On the sorted list the same id is found in 14 steps at place 129 752. For
Vilnius the file as it comes gives the right answer, 17 steps to line
41 656: 131 849 of the 133 041 ids are still found, so the fault does not
show on a few tries.

### A dict (slides 22–32)

A dict holds pairs `key: value`; a list finds a value by its number, a
dict by its key. A key that is not there gives `KeyError`.

A hash turns the key into a number. The lecture's hash adds the codes of
the eleven characters: for `LH000026730`, 76 + 72 + 48 + 48 + 48 + 48 + 50
+ 54 + 55 + 51 + 48 = 598; the remainder after dividing by 16, 598 = 37 ×
16 + 6, is the bucket: 6. The buckets are cells of an array, so reaching
one costs one step; inside a bucket the ids are compared one by one. This
is a hash table. The 22 LH ids fall into 11 of 16 buckets (sums from 594 to
605):

| Bucket | Stations |
|--|--|
| 2 | SILUTE |
| 3 | PALANGA |
| 4 | DOTNUVA |
| 5 | BIRZAI, NIDA, RASEINIAI |
| 6 | VILNIUS |
| 7 | TELCHAJ, SIAULIAI, SOVETSK, KYBARTAI |
| 8 | VEJAYCHAY, TAURAGE, UTENA |
| 9 | UKMERGE |
| 10 | KLAIPEDA, LAUKUVA |
| 12 | PANEVEZYS, DUKSTAS |
| 13 | KAUNAS, LAZDIJAI, VARENA |
| 0, 1, 11, 14, 15 | empty |

Lookups in the 16 buckets against a scan of the 22:

| Looked up | Sum | Bucket | Comparisons in the bucket | A scan |
|--|--|--|--|--|
| VILNIUS, `LH000026730` | 598 | 6 | 1 | 21 |
| VARENA, `LH000026737` | 605 | 13 | 3 | 22 |
| not a station, `LH000026731` | 599 | 7 | 4, then "not there" | 22 |
| mean over the 22 | | | 39 ÷ 22 = 1.8 | 11.5 |

With 8 buckets the mean is 2.4 comparisons, with 4 buckets 3.4. With 32
it stays 1.8: the 22 sums lie between 594 and 605, fewer than 16
different values, so no bucket splits. A hash helps only as far as it
spreads the keys. The sum of the codes spreads the whole list badly: the
133 041 ids have only 305 different sums, so 16 buckets hold 7756 to 8927
ids each and a lookup compares 4165 ids on average; in 262 144 buckets the
sum uses 305 buckets, the fullest holds 2200, and a lookup compares 601.
"Multiply by 31, then add the code" uses 104 750 buckets, the fullest
holds 7, and a lookup compares 1.25. Python's hash for text, SipHash
(siphash13 since Python 3.11), spreads keys further, and its table grows
as keys are added.

A set is a dict with keys only. Finding an id: a list by a scan, at most
133 041 steps, needing nothing; a sorted list by halving, at most 18,
needing the list sorted once; a dict or a set by a hash, about one step,
needing memory for the buckets. For the 133 041 ids the containers alone
take 1.1 MB (list), 3.8 MB (dict) and 4.2 MB (set), by `sys.getsizeof`.

A tally is a dict of counts: for each row, its key (here the first two
characters of the id) and one more on that key's count. One pass over the
133 041 rows gives 218 codes: US 78 570 (59%), AS 17 088, CA 9906, BR 5989,
MX 5249, IN 3807, SW 1721, SF 1166, RS 1123, GM 1120; LH 22; 40 codes have
one station each. One scan of the file per code would take 218 × 133 041 =
29 002 938 steps.

### The machine check (slides 31–32)

Run on 21 December 2026: a chat assistant that runs Python, with the 2000
ids (`ids2000.txt`, one per line) and the station list attached, in three
new chats. The question as a student types it:

```text
Find which of these 2000 station ids are in GHCN's station list.
```

The same question as a specification: the station list at
`https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt`; an id
is characters 1–11 of a line; a match is exact and case-sensitive (1679
ids of the list contain small letters); the answer is the number of the
2000 lines found, the number of different ids found, and the ids; report
the method, the number of comparisons and the run time.

The 2000 ids are made by the data script, and in Seminar 6 by hand:
`random.Random(2027)`; 1000 ids drawn from the list; 1000 more drawn and
their last character replaced by the next one ("9" becomes "0", "Z"
becomes "A"); shuffled. Of the 2000 lines, 1403 are in the list: the 1000,
and 403 of the changed ones, which are other stations' ids. Six ids are
drawn twice, so the 2000 lines hold 1994 different ids, of which 1397 are
in the list.

| Chat | Method | Led with | Also said |
|--|--|--|--|
| 1 | `S = set(sid)`, then `[x for x in ids if x in S]` | 1403 of 2000, 597 not | 1994 different ids, 1397 found; case-sensitive, 27 ids with small letters |
| 2 | `stations = set(l[:11] for l in st_lines)`, then `in stations` over the different ids | 1397 of 1994 different ids | 1403 counting every line; the six repeated ids named |
| 3 | `stations` a dict of id to line numbers, then `in stations` | 1403 lines, 1397 different ids | the 597 by prefix; "the station file is a snapshot" |

The expectation of the brief, `in` on a list inside a loop (169 004 756
comparisons), did not happen: all three built a set (or a dict) of the
133 041 ids before testing one id. The slide shows that run, and the check
keeps the list version as the contrast. What the check finds is the
count: two of the three led with the 2000 lines (1403), one with the 1994
different ids (1397); each said the other number further down. Chat 3
found its repeated ids with `ids.count(x)` for each of the 2000 lines, a
scan of 2000 for each: 4 million comparisons, harmless at this size and a
cost that grows as N².

The check on slide 32, with the three scripts below:

| Method | Comparisons | Seconds | In the list |
|--|--|--|--|
| A scan per id (`in` on a list) | 169 004 756 | 0.65 | 1403 |
| A set, one lookup per id | about 2 000 | 0.00003 (0.003 to build the set) | 1403 |
| The halving loop, on the sorted list | 32 667 | 0.002 | 1403 |
| The same loop, on the file as it comes | 32 719 | – | 1392 |

At most 2000 × 133 041 = 266 082 000 comparisons for the scan, and at most
2000 × 18 = 36 000 steps for halving. The scan makes 5174 times the
comparisons of halving and takes about 350 times the seconds: `in` runs
inside Python's compiled code, the halving loop line by line. `bisect` on
the file as it comes finds 1390 (13 missed): it halves to the end, while
the lecture's loop stops when it reads the wanted id, so on a list out of
order the two read different middles.

??? note "Chat 1, as asked: the answer"

    Of your 2000 station ids, 1403 are in GHCN's station list (ghcnd-stations.txt) and 597 are not.

    Six ids appear twice in your file, so you have 1994 distinct ids. Of those, 1397 are in the station list and 597 are not. The 597 that are missing are all distinct.

    How I matched: I took the first 11 characters of each line in ghcnd-stations.txt, which is the station id field. The file has 133,041 stations, and every line is 85 characters wide with an 11-character id. I then checked each of your ids for an exact match.

    Details:
    - Matching was case-sensitive and exact. 27 of your ids contain lowercase letters, for example `US10buff013` and `US1Cust5477`. Real GHCN ids can be mixed case, and many of these matched. Uppercasing them would have broken those matches. None of the missing ids would match if case were ignored, so case is not why any are missing.
    - Your file ends with a blank line, which I ignored. There was no stray whitespace.
    - The missing ids are mostly US ones (374 of the 597), then Canadian (75), Brazilian (35) and Indian (24). Examples: `BR00D5-009B`, `CAN06140349`, `USC00210755`, `USS0009J01T`, `KZ000038585`. They are well-formed 11-character ids that are simply not in this station file.

    I saved both lists:
    - found.txt has the 1403 matching ids, in your order, duplicates kept.
    - not_found.txt has the 597 ids that are not in the station list.

??? note "Chat 2, as asked: the answer"

    Of your 2,000 ids, 1,397 are in GHCN's station list (`ghcnd-stations.txt`) and 597 are not.

    - The 2,000 lines hold only 1,994 distinct ids, because 6 ids appear twice: US1WIBR0022, US1OHAT0013, ASN00012126, ASN00083005, MXN00015068 and MXN00008097. Counting each id once gives 1,397 found and 597 not found, 1,994 in total. Counting every line gives 1,403 found and 597 not found.
    - I matched exactly on the 11-character station id, which is the first 11 columns of each line in the station file. The file has 133,041 stations, each with a unique id.
    - I compared case-sensitively because some real GHCN ids contain lowercase letters, for example `US10buff013`. Of your 27 mixed-case ids, 19 match exactly. Uppercasing the ids found nothing extra, so the 597 misses are not a case problem.
    - I did not check why the 597 are missing. Examples are BR00D5-009B, CAN06140349, USC00210755, USS0009J01T, KZ000038585 and MXN00024000.
    - The two result lists are saved next to your files:
      - `found.txt` has the 1,397 ids that are in the list.
      - `missing.txt` has the 597 ids that are not.

??? note "Chat 3, as asked: the answer"

    Of the 2000 lines in ids2000.txt, 1403 are in the GHCN station list (ghcnd-stations.txt) and 597 are not. The 1403 matches cover 1397 distinct ids. Six ids appear twice in the input (ASN00012126, ASN00083005, MXN00008097, MXN00015068, US1OHAT0013, US1WIBR0022); all six are in the station list.

    The 597 ids that are not in the list are in ids_missing.txt (one per line, sorted). The matched ids are in ids_found.txt. The 597 missing ids are mostly US1 (201), USC (145) and CAN (67), then BR (35), IN (24) and USR (12).

    Notes on the matching:
    - Matching is on the first 11 characters of each station line, which is the GHCN station id. Every line in the station file has an 11-character id, so no id was truncated.
    - Matching is case-sensitive. 27 input ids contain lowercase letters, 19 of them match. The 8 unmatched lowercase ids (for example US10adam020, US10ceda027, US10keit021) have no case-insensitive match in the file either.
    - The station file is a snapshot. An id missing here may be a station that is absent from this file version, not one GHCN has never had. I did not check any other GHCN list (e.g. GHCN-Monthly).

??? note "The check: three scripts and their output"

    ```python title="scan2000.py"
    import time

    ids = [line[:11] for line in open("ghcnd-stations.txt").read().splitlines()]
    wanted = open("ids2000.txt").read().split()
    comparisons = 0
    found = 0
    for s in wanted:
        for station in ids:
            comparisons = comparisons + 1
            if station == s:
                found = found + 1
                break
    print(found, comparisons)
    start = time.perf_counter()
    found = [s for s in wanted if s in ids]
    print(len(found), round(time.perf_counter() - start, 2), "s")
    ```

    ```text
    $ python scan2000.py
    1403 169004756
    1403 0.66 s
    ```

    ```python title="set2000.py"
    import time

    ids = [line[:11] for line in open("ghcnd-stations.txt").read().splitlines()]
    wanted = open("ids2000.txt").read().split()
    start = time.perf_counter()
    known = set(ids)
    built = time.perf_counter() - start
    start = time.perf_counter()
    found = [s for s in wanted if s in known]
    print(len(found), round(built, 4), "s to build,", round(time.perf_counter() - start, 5), "s to look up")
    ```

    ```text
    $ python set2000.py
    1403 0.0046 s to build, 0.00011 s to look up
    ```

    ```python title="halving2000.py"
    ids = [line[:11] for line in open("ghcnd-stations.txt").read().splitlines()]
    wanted = open("ids2000.txt").read().split()


    def halving(lst, s):
        low, high, steps = 0, len(lst) - 1, 0
        while low <= high:
            middle = (low + high) // 2
            steps = steps + 1
            if lst[middle] == s:
                return True, steps
            if lst[middle] < s:
                low = middle + 1
            else:
                high = middle - 1
        return False, steps


    for name, lst in [("as it comes", ids), ("sorted", sorted(ids))]:
        results = [halving(lst, s) for s in wanted]
        print(name, sum(1 for f, n in results if f), sum(n for f, n in results))
    ```

    ```text
    $ python halving2000.py
    as it comes 1392 32719
    sorted 1403 32667
    ```

    The seconds of these runs differ from the table's, which are the
    fastest of several repeats taken by the data script (below).

### Sorting (slides 33–48)

The eight stations of the sorting part, in file order: PALANGA 15.0,
KLAIPEDA 6.0, SIAULIAI 106.0, PANEVEZYS 58.0, BIRZAI 60.0, NIDA 3.0,
KAUNAS 77.0, VILNIUS 156.0 m; all eight are in Lithuania.

To sort is to put values in order; a comparison is one check of which of
two values comes first, the step a sort is counted in. Selection sort finds
the smallest value of the unsorted part, swaps it to the front of that
part and repeats on the rest: 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28 comparisons
for eight values, whatever the values, and 3 swaps here; 22 of the 28
pairs of values are compared, 6 of them twice. Drawn as dots, the
comparisons are a staircase; two staircases make an 8 × 7 rectangle of 56,
so one is 28, the number of pairs among eight. For N values the count is
(N − 1) + (N − 2) + … + 1 = N (N − 1) ÷ 2: 496 for 32, 8 849 887 320 for
133 041, about half of N². In plain Python that is about 2.6 minutes,
measured on 4000 ids and scaled by N². In the demo, four times the bars
(32 against 8) gives 496 ÷ 28 = 17.7 times the comparisons, close to
4² = 16.

Merging two sorted lists compares their fronts and takes the smaller:
`[6, 15, 58, 106]` and `[3, 60, 77, 156]` merge in 7 comparisons, and the
last value moves without one. Merge sort halves the list, sorts each half
the same way and merges: the eight take 3 levels (log₂ 8 = 3), at most 8
comparisons a level, at most 24; counted, 4 + 4 + 7 = 15 (any eight values
take 12 to 17). The 133 041 ids, shuffled with seed 2027, take 18 levels
(17.02 rounded up: levels are whole), at most 18 × 133 041 = 2 394 738
comparisons, counted 2 096 728, about 4200 times fewer than selection
sort; 0.16 s in plain Python. Books write this growth N log₂ N: 17.02 ×
133 041 = 2 264 559, the size of the count, not the count. On the 32
Latvian stations (`LG`, file order) selection sort makes 496 comparisons
and 27 swaps, merge sort 116, insertion sort 181 (151 moves); on the first
16 of them 120 (12 swaps), 42 and 38 (24 moves).

Sorted by elevation, the list shows its marks and its doubtful values at
the two ends. Places 1 to 4737 hold `-999.9`, the mark. The lowest real
value, place 4738, is −350.0 m, GHOR SAFI (`JOM00040296`), by the Dead Sea
in Jordan. The largest, place 133 041, is 5033.0 m, KAZBEK MOUNTAIN
(`GG000037334`, line 35 376) at 42.7000 N, 44.5170 E: 0.14 km from the
summit of Mount Kazbek in Georgia, whose published heights are 5033 m in
older sources, 5047 m, and 5054 m since a measurement of 2019. The weather
station on the mountain stands by the Gergeti Glacier at about 3650 m. The
file's number is the mountain's, not the station's: look at both ends of a
sorted column before using it.

The median is the middle of the sorted values, as many below it as above;
with an even count, halfway between the two middle values: for the eight,
(58 + 60) ÷ 2 = 59 m, while their mean is 481 ÷ 8 = 60.1 m. A percentile is
the value a given share of the way along the sorted list (the rule is
above, under "Mathematics"). Of all 133 041 elevations the median is
258.2 m (the 66 521st) with the marks and 269.4 m without them (of 128 304
real values the 64 152nd and the 64 153rd are both 269.4 m); the mean
443.0 m with the marks and 496.2 m without. The marks move the mean by
53 m and the median by 11 m. The 25th percentile of the real values is
106.4 m (0.25 × 128 304 = 32 076: the 32 076th and 32 077th are both
106.4 m), the 75th 607.0 m.

The demo of slide 48 moves the share along the sorted values: 0.75 ×
128 304 = 96 228 places, 607.0 m; 0.9 × 128 304 = 115 473.6, so the
115 474th value, 1461.0 m. The mean, 496.2 m, lies between the values at
70% (485.9 m) and 71% (503.2 m): 90 483 of the 128 304 values, 70.5%, are
below it. With the 4737 marks put back the list has 133 041 values, the
first 4737 of them −999.9 m: the value at 3% is −999.9 m, at 4% 0.0 m, and
91 495 values, 68.8%, are below the mean of 443.0 m.

### Cost (slides 49–56)

The cost of an algorithm is how its steps grow with N. On a logarithmic
axis each mark is ten times the one below, so the four counts for the
whole list, halving 18, a scan 133 041, merge sort 2 096 728 and selection
sort 8 849 887 320, all fit on one axis, where on a linear axis three of
them sit at zero.

| N | N (a scan) | N log₂ N (how merge sort grows) | N (N − 1) ÷ 2 (all pairs) | N² |
|--|--|--|--|--|
| 8 | 8 | 24 | 28 | 64 |
| 1 000 | 1 000 | 9 966 | 499 500 | 1 000 000 |
| 2 000 | 2 000 | 21 932 | 1 999 000 | 4 000 000 |
| 10 000 | 10 000 | 132 877 | 49 995 000 | 100 000 000 |
| 133 041 | 133 041 | 2 264 559 | 8 849 887 320 | 17 699 907 681 |

From 1000 to 2000 values the three grow 2, 2.2 and 4 times; from 1000 to
10 000, 10, 13.3 and 100 times. Twice the rows, four times the pairs: a
program that compares every pair of rows and takes 10 s takes about 40 s
on twice the rows.

The nearest pair of the 22 LH stations takes 22 × 21 ÷ 2 = 231 distances:
PALANGA and KLAIPEDA, 26.1 km. For the 133 041 stations all pairs are
8.85 × 10⁹ distances, about 38 minutes in plain Python at 3.9 million
distances a second (measured on the 1 028 895 pairs of Germany's airports,
below). In the whole list the answer is 0 km: 1321 places carry two or
more ids (2749 stations).

The CERN link: Allen is the first level of the trigger of LHCb, the
software that keeps or drops each collision as it happens; it runs on
graphics cards at the full rate of 30 million collisions a second, on
about 500 cards (R. Aaij et al., "Allen: A high-level trigger on GPUs for
LHCb", Comput. Softw. Big Sci. 4, 7 (2020),
[doi:10.1007/s41781-020-00039-7](https://doi.org/10.1007/s41781-020-00039-7),
arXiv:1912.09161). A track is one particle's hits on successive detector
planes; joining every hit with every hit grows as N². In the vertex
detector (26 planes of silicon pixel sensors) Allen sorts the hits of every
plane by angle "for fast look-up when combining hits to tracks", forms
"seeds of three hits from consecutive layers ("triplets")" and extends
them to the other layers in parallel (the paper, section on the VELO).

The answer: a scan reads 41 656 ids to find Vilnius and needs nothing;
halving reads 17 (at most 18) and needs the list sorted; a dict reads
about one and needs a hash and buckets. The exit object is the count per
country code, a count per key.

**Run times.** Every time on the slides and in the notes was taken by the
data script `figures/src/data2027/p6_06_algorithms_and_data_structures.py
--measure` on 21 December 2026, on a Linux laptop (WSL2, x86-64, 16
cores) with CPython 3.14.4, the fastest of a few repeats
(`lectures/content/data2027/p6_measured.json`):

| Run | Seconds |
|--|--|
| A scan for Vilnius, a loop; `ids.index` | 0.00083; 0.00020 |
| The 2000 ids: `in` on a list; halving loop; set lookups; set built and looked up | 0.65; 0.0018; 0.00003; 0.0028 |
| Selection sort of 500, 1000, 2000, 4000, 8000 ids | 0.0021, 0.0085, 0.034, 0.14, 0.63 |
| Merge sort of 500, 1000, 2000, 4000, 8000 ids; all 133 041 | 0.00037, 0.00078, 0.0017, 0.0036, 0.0078; 0.16 |
| Selection sort of all ids, from 4000 by (N ÷ 4000)² | about 155 (2.6 min) |
| `sorted` on the ids in file order; shuffled | 0.00064; 0.020 |
| Germany's 1 028 895 airport distances | 0.26 (3.9 million a second) |
| All pairs of the 133 041 stations, from that rate | about 2260 (38 min) |
| 100 000 dict lookups; 100 `index` lookups | 0.0042; 0.034 |

??? info "For the lecturer"

    **Props:** a paper dictionary of about 1000 pages (slide 6). Slide 35
    needs eight volunteers and nothing else.

    **Before the lecture:** press one ▶ (slide 9) so that the browser's
    Python is loaded. For slide 32, the folder of the three scripts above
    with `ghcnd-stations.txt` and `ids2000.txt` (made by `make2000.py` of
    Seminar 6), and a terminal open in it; the run times differ on the
    lecturer's laptop: run `p6_06_algorithms_and_data_structures.py
    --measure` there once and use its numbers.

    **The machine check:** run the student's prompt on the room's own chat
    tools before the lecture and replace the machine's line of slide 31 if
    the answer differs. If a tool scans a list, slide 31 shows that line,
    and its caption reads it: for each wanted id, a scan of the list.

    **Skip list, in this order:** the 32-bar runs of slides 37 and 43;
    slide 38 (the seminar types the same sort); the bucket-count presses of
    slide 26; the presses of slide 48 after "with the marks"; the second
    id of slide 21.

    **A Business School block** can take slides 1–32 alone (Searching, A
    Dict and the machine check, 67 min); slide 54 is the physics-specific
    one.

    **Demos:** eight slides of the main path carry one (16, 21, 26, 30,
    37, 43, 48, 51) and slide 58 of For the Curious; each has a reset
    button, and the presses are in the slide's note. A demo's state is the
    same in the presenter window and on the projector.

## Check yourself

1. 20 steps: 2²⁰ = 1 048 576 is the first power of 2 at or above
   1 000 000.
2. 4 times: all pairs, 499 500 to 1 999 000.
3. It may answer "not there" for an id that is there: it trusts the order.
4. 59: halfway between the 4th and 5th values, (58 + 60) ÷ 2.
5. Bucket 3: 65 + 66 = 131 = 8 × 16 + 3.
6. 133 041 comparisons: `in` on a list is a scan.

## Paired seminar

[Seminar 6 · Algorithms](../seminars/seminar_06.md): the station list
fetched by a module; a scan timed; halving with `bisect` on the file as it
comes and after sorting; the elevations sorted, their two ends, the median
and a percentile; a dict keyed by id and a tally of country codes; the
lecture's machine check run live; then a problem: which two airports of
Germany are nearest to each other, and how many distances did it take?

