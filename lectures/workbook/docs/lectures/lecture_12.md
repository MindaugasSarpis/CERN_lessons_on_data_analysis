# 12: Algorithms and Data Structures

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
counting from 0, `count = count + 1`); [Data
Visualisation](lecture_6.md) (a dict of counts; the median and a
percentile); [Describing Data and Probability](lecture_7.md) (*N*);
[Fitting by Gradient Descent](lecture_9.md) (a power as a slope on
logarithmic axes); its seminar uses [Reproducible Workflows and
Tests](lecture_11.md) (an analysis as steps that one command runs).
**Used later in:** From a Laptop to the Grid (steps and log₂; run time on
many machines); Machine Learning (a dict of counts; pairs of words).

## What the lecture covers

1. **The data and the question** (slides 1–4): the station list of
   GHCN-Daily; Vilnius among 133 041 stations.
2. **Searching** (slides 5–21): what an algorithm is; a list as numbered
   cells; a loop that keeps the largest value, turn by turn (demo); a scan
   for one id (demo) and its steps for N ids; how two ids compare; halving on the 22 LH
   stations, in Python, and on the whole list (demo); log₂ N and the most
   steps halving needs; the file out of order (demo) and the check of the
   order.
3. **A dict** (slides 22–33): a `dict`; a hash as arithmetic on codes;
   sixteen buckets; lookups (demo) and the comparisons in a bucket; list,
   sorted list and dict compared; a tally per country code (demo); the
   machine check.
4. **Sorting** (slides 34–49): eight stations; eight volunteers sorted by
   height (with the room); selection sort, its demo and its triangle of
   comparisons; merging two sorted lists (demo); merge sort, its demo and its count; many lookups,
   with the sort counted; the two ends of the sorted elevations; the median and a percentile
   (demo).
5. **Cost** (slides 50–57): the logarithmic axis; N, N log₂ N and all
   pairs (demo); a run time predicted from a smaller run; track finding at
   LHCb; the answer; the recap.
6. **For the Curious** (58–68), with the nearest pair of stations;
   **Check Yourself** (69–75); Glossary.

Five **Quick Check** slides (11, 19, 28, 45, 54) state a task; the answer
appears on a click.

## Mathematics used for the first time

| Notion | Slides | The number |
|--|--|--|
| the mean of 1 to *N*, (1 + *N*) ÷ 2 | 10 | a scan: at most N = 133 041 steps, on average (1 + N) ÷ 2 = 66 521 |
| log₂ *N*, the number of halvings | 15–17 | log₂ 12 = 3.58; log₂ 133 041 = 17.02 |
| 2^k > *N*: k steps of halving are enough | 18 | 133 041 < 2¹⁸ = 262 144: 18 at most; 17 to Vilnius |
| 1 + (others in the bucket) ÷ 2, the comparisons of a lookup | 27 | 22 ids in 16 buckets: 1.7 (counted 1.8); 133 041 in 262 144: 1.25 (counted 1.25) |
| the pairs among N, N (N − 1) ÷ 2 | 39–40 | 8 × 7 ÷ 2 = 28; 133 041 × 133 040 ÷ 2 = 8 849 887 320 |
| levels × N, the bound of merge sort | 44 | 3 × 8 = 24 (counted 15); 18 × 133 041 = 2 394 738 (counted 2 096 728) |
| the sort shared by many lookups | 46 | 2 096 728 ÷ (66 521 − 18) = 31.5: cheaper from the 32nd lookup on |
| a run time predicted by N² | 53 | 33.26² = 1106; 1106 × 0.14 s = 155 s = 2.6 min |

The median and a percentile (slides 48–49) are known; here they are read off
a sorted list of 128 304 elevations: 0.25 × 128 304 = 32 076 places: 106.4 m.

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
openings, since 2¹⁰ = 1024.

A list is stored as an array: values in numbered cells, side by side.
Python numbers the cells from 0, so cell 41 655 is line 41 656. Reading any
cell costs one step, because its place in memory is the start plus its
number times the size of a cell; halving depends on that.

The largest of the 22 LH elevations takes one pass: keep the largest so
far and compare each next value with it. `largest` starts at the first
value, 15 m (PALANGA), and changes four times, to 64, 153, 166 and 168 m
(DUKSTAS, cell 8); after that no value is larger. 22 values, 21
comparisons; the counter `steps` gains one each time round the loop.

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

Slide 16 places 133 041 between two powers of 2: 2¹⁷ = 131 072 and
2¹⁸ = 262 144, so the longest search, for the last id, takes 18 steps
(the ids left before each step are on slide 64, in For the Curious). A
step reads the middle id, drops it and one side, so what stays is at most
half of what was left, rounded down: of 33 260 ids the middle is the
16 630th, with 16 629 before it and 16 630 after.

log₂ N, read "log two of N", is the number of halvings that bring N down
to 1: log₂ 8 = 3 (8, 4, 2, 1), log₂ 16 = 4, log₂ 131 072 = 17. Between
two powers of 2 it is not a whole number: 12 lies between 8 and 16, so
log₂ 12 lies between 3 and 4, 3.58; 133 041 is 1.5% more than 131 072, so
log₂ 133 041 is a little more than 17, 17.02.

The most steps follow from the same halving. After k steps at most
N ÷ 2^k ids are left. When that is less than 1, none is left and the
search has ended: k steps are enough once N < 2^k. Hence 4 steps for 8
ids (8 < 16), 5 for 22 (22 < 32), 10 for 1000 (1000 < 1024), 18 for
133 041 (133 041 < 262 144). At an exact power of 2 the number is one more
than log₂ N, because the last id left has to be read too: 1024 ids take up
to 11 steps, 131 072 up to 18. The data script ran the loop for every id
of sorted lists of 8, 22, 1000, 1024, 131 072 and 133 041 and counted at
most 4, 5, 10, 11, 18 and 18 steps. Doubling the list adds one step: 19
for 266 082 ids, 20 for 1 000 000, 21 for 2 000 000.

The file is almost in order of id, not quite: comparing ids as Python
compares text, the order breaks in 8 places (a block `CA1…` after `CAN…` at
line 24 520; `MQC00516271` among `USC…`; `USP00381549` after `USP00CA0003`;
five ids with small letters, the first `USS0010k05s` at line 129 752).
Halving on the file as it comes misses 1192 of the 133 041 ids and reports
each as not there; after sorting it misses none. Vilnius is line 41 656 in
the file and in the sorted list alike.

The demo of slide 20 runs the loop on the file as it comes. For
`USS0010K06S`, line 129 753, it takes 17 steps; at step 14, with 15 ids
left, the middle is `USS0010k05s` at line 129 752, which compares as
larger, so the left half is kept and the wanted id is dropped; steps 15 to
17 read lines 129 748, 129 750 and 129 751, and the answer is "not found".
On the sorted list the same id is found in 14 steps at place 129 752. For
Vilnius the file as it comes gives the right answer, 17 steps to line
41 656: 131 849 of the 133 041 ids are still found, so the fault does not
show on a few tries.

Slide 21 checks the order: one pass over the list, each id compared with
the one before it, counts the places where an id is smaller. For the whole
file that is 133 040 comparisons and 8 breaks, against 2 096 728
comparisons to merge sort the ids when shuffled; no break means that
halving can be trusted. On the three lines 129 751 to 129 753 (`USS0010K02S`,
`USS0010k05s`, `USS0010K06S`) it counts 1, on the 22 LH ids 0.

### A dict (slides 22–33)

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
divides the keys evenly. The sum of the codes divides the whole list badly: the
133 041 ids have only 305 different sums, so 16 buckets hold 7756 to 8927
ids each and a lookup compares 4165 ids on average; in 262 144 buckets the
sum uses 305 buckets, the fullest holds 2200, and a lookup compares 601.
"Multiply by 31, then add the code" uses 104 750 buckets, the fullest
holds 7, and a lookup compares 1.25. Python's hash for text, SipHash
(siphash13 since Python 3.11), divides keys more evenly still, and its table grows
as keys are added.

Slide 27 derives the "about one" of a dict. A lookup in a bucket is a
short scan: in bucket 7, with four ids, 1, 2, 3 and 4 comparisons, on
average 2.5. That is one comparison for the id itself plus half of the
three others, since on average half of them stand before it. If the hash divides the ids evenly, an id shares its bucket
with (N − 1) ÷ buckets others on average, so a lookup takes
1 + (N − 1) ÷ buckets ÷ 2 comparisons:

| Ids | Buckets | Hash | Others in the bucket | By the rule | Counted |
|--|--|--|--|--|--|
| 22 | 4 | sum of codes | 5.25 | 3.6 | 3.4 |
| 22 | 8 | sum of codes | 2.6 | 2.3 | 2.4 |
| 22 | 16 | sum of codes | 1.3 | 1.7 | 1.8 |
| 133 041 | 262 144 | × 31, then add | 0.5 | 1.25 | 1.25 |

The 22 are counted with the sum of the codes, the whole list with
"multiply by 31, then add the code". With the sum of the codes the
whole list would take 601 comparisons in the same 262 144 buckets, not
1.25: the rule holds only for a hash that divides the ids evenly. With such a
hash and more buckets than ids the number stays near one however long the
list is. 262 144 = 2¹⁸ is also the number
of cells in the table of Python's set of these ids: (4 194 520 − 216) ÷ 16
bytes. (Python looks for a free cell elsewhere in the table when a cell is
taken, instead of keeping several keys in one bucket; the effect is the
same, a few comparisons at most.)

A set is a dict with keys only. Finding an id: a list by a scan, at most
133 041 steps, needing nothing; a sorted list by halving, at most 18,
needing the list sorted first; a dict or a set by a hash, about one step,
needing memory for the buckets. For the 133 041 ids the containers alone
take 1.1 MB (list), 3.8 MB (dict) and 4.2 MB (set), by `sys.getsizeof`.

A tally is a dict of counts: for each row, its key (here the first two
characters of the id) and one more on that key's count. One pass over the
133 041 rows gives 218 codes: US 78 570 (59%), AS 17 088, CA 9906, BR 5989,
MX 5249, IN 3807, SW 1721, SF 1166, RS 1123, GM 1120; LH 22; 40 codes have
one station each. One scan of the file per code would take 218 × 133 041 =
29 002 938 steps.

### The machine check (slides 32–33)

By kind ([Course map of the checks](../checks.md)): verification, three
methods with one count (1403) and the comparisons of the scan and of the
halving loop counted; a fourth, the halving loop on an unsorted file,
misses 11 without an error. Validation, whether lines or different ids are
counted (1403 or 1397).

Run on 21 December 2026: Claude, told to answer as a chat assistant that
may run Python, given the 2000
ids (`ids2000.txt`, one per line) and the station list, in three
new sessions, run 3 with a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). The question as a student types it:

```text
Find which of these 2000 station ids are in GHCN's station list.
```

The same question as a specification: the station list at
`https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt`; an id
is characters 1–11 of a line; a match is exact and case-sensitive (1679
ids of the list contain small letters); the answer is the number of the
2000 lines found, the number of different ids found, and the ids; report
the method, the number of comparisons and the run time.

The 2000 ids are made by the data script, and in Seminar 12 by hand:
`random.Random(2027)`; 1000 ids drawn from the list; 1000 more drawn and
their last character replaced by the next one ("9" becomes "0", "Z"
becomes "A"); shuffled. Of the 2000 lines, 1403 are in the list: the 1000,
and 403 of the changed ones, which are other stations' ids. Six ids are
drawn twice, so the 2000 lines hold 1994 different ids, of which 1397 are
in the list.

| Run | Method | Led with | Also said |
|--|--|--|--|
| 1 | `S = set(sid)`, then `[x for x in ids if x in S]` | 1403 of 2000, 597 not | 1994 different ids, 1397 found; case-sensitive, 27 ids with small letters |
| 2 | `stations = set(l[:11] for l in st_lines)`, then `in stations` over the different ids | 1397 of 1994 different ids | 1403 counting every line; the six repeated ids named |
| 3 | `stations` a dict of id to line numbers, then `in stations` | 1403 lines, 1397 different ids | the 597 by prefix; "the station file is a snapshot" |

The expectation of the brief, `in` on a list inside a loop (169 004 756
comparisons), did not happen: all three built a set (or a dict) of the
133 041 ids before testing one id. The slide shows that run, and the check
keeps the list version as the contrast. What the check finds is the
count: two of the three led with the 2000 lines (1403), one with the 1994
different ids (1397); each said the other number further down.
Runs 1 and 2 are one model and led with different counts. Run 3
found its repeated ids with `ids.count(x)` for each of the 2000 lines, a
scan of 2000 for each: 4 million comparisons, harmless at this size and a
cost that grows as N².

The check on slide 33, with the three scripts below:

| Method | Comparisons | Seconds | In the list |
|--|--|--|--|
| A scan per id (`in` on a list) | 169 004 756 | 0.65 | 1403 |
| A set, one lookup per id | about 2 000 | 0.00003 (0.003 to build the set) | 1403 |
| The halving loop, on the sorted list (the sort not counted) | 32 667 | 0.002 | 1403 |
| The same loop, on the file as it comes | 32 719 | – | 1392 |

At most 2000 × 133 041 = 266 082 000 comparisons for the scan, and at most
2000 × 18 = 36 000 steps for halving. The scan makes 5174 times the
comparisons of halving and takes about 300 times the seconds: `in` runs
inside Python's compiled code, the halving loop line by line. `bisect` on
the file as it comes finds 1390 (13 missed): it halves to the end, while
the lecture's loop stops when it reads the wanted id, so on a list out of
order the two read different middles.

??? note "Run 1, as asked: the answer"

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

??? note "Run 2, as asked: the answer"

    Of your 2,000 ids, 1,397 are in GHCN's station list (`ghcnd-stations.txt`) and 597 are not.

    - The 2,000 lines hold only 1,994 distinct ids, because 6 ids appear twice: US1WIBR0022, US1OHAT0013, ASN00012126, ASN00083005, MXN00015068 and MXN00008097. Counting each id once gives 1,397 found and 597 not found, 1,994 in total. Counting every line gives 1,403 found and 597 not found.
    - I matched exactly on the 11-character station id, which is the first 11 columns of each line in the station file. The file has 133,041 stations, each with a unique id.
    - I compared case-sensitively because some real GHCN ids contain lowercase letters, for example `US10buff013`. Of your 27 mixed-case ids, 19 match exactly. Uppercasing the ids found nothing extra, so the 597 misses are not a case problem.
    - I did not check why the 597 are missing. Examples are BR00D5-009B, CAN06140349, USC00210755, USS0009J01T, KZ000038585 and MXN00024000.
    - The two result lists are saved next to your files:
      - `found.txt` has the 1,397 ids that are in the list.
      - `missing.txt` has the 597 ids that are not.

??? note "Run 3, as asked: the answer"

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
    fastest of several repeats taken by the data script (below). The set
    lookups differ most: 0.00003 s is the fastest of five repeats, and from
    the second repeat on each id's hash is already computed and kept with
    the text; `set2000.py` times one run, 0.00011 s, hashes included.

### Sorting (slides 34–49)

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
133 041, about half of N². The loop in Python is the first slide of For
the Curious (slide 59), and Seminar 12 types it. In the demo, four times
the bars (32 against 8) gives 496 ÷ 28 = 17.7 times the comparisons, close to
4² = 16.

Merging two sorted lists compares their fronts and takes the smaller:
`[6, 15, 58, 106]` and `[3, 60, 77, 156]` merge in 7 comparisons, and the
last value moves without one. Merge sort halves the list, sorts each half
the same way and merges: the eight take 3 levels (log₂ 8 = 3), at most 8
comparisons a level, at most 24; counted, 4 + 4 + 7 = 15 (any eight values
take 12 to 17). The number of levels is the number of halvings that bring
the list to single values, with the larger half each time: 133 041,
66 521, 33 261, 16 631, 8316, 4158, 2079, 1040, 520, 260, 130, 65, 33, 17,
9, 5, 3, 2, 1, which is 18. A sort keeps every value, so an odd length
leaves a larger half; a search drops the id it has read, so it comes down
to 1 after 17 halvings and reads that last id at step 18. The 133 041 ids,
shuffled with seed 2027, take 18 levels, at most 18 × 133 041 = 2 394 738
comparisons, counted 2 096 728, about 4200 times fewer than selection
sort; 0.16 s in plain Python. Books write this growth N log₂ N: 17.02 ×
133 041 = 2 264 559, the size of the count, not the count. On the 32
Latvian stations (`LG`, file order) selection sort makes 496 comparisons
and 27 swaps, merge sort 116, insertion sort 181 (151 moves); on the first
16 of them 120 (12 swaps), 42 and 38 (24 moves).

Halving needs the list sorted, and the sort has its own cost, once. A scan
reads 66 521 ids on average, a halving at most 18, so each lookup saves
66 503; the merge sort of the shuffled ids makes 2 096 728 comparisons, and
2 096 728 ÷ 66 503 = 31.5: from the 32nd lookup on, sorting first costs
less (slide 46).

| Lookups | A scan each (66 521 on average) | The sort, then at most 18 steps each |
|--|--|--|
| 1 | 66 521 | 2 096 746 |
| 10 | 665 210 | 2 096 908 |
| 31 | 2 062 151 | 2 097 286 |
| 32 | 2 128 672 | 2 097 304 |
| 2 000 | 133 042 000 | 2 132 728 |

For the 2000 ids of the machine check, counted: the sort and the halving
together make 2 096 728 + 32 667 = 2 129 395 comparisons, 79 times fewer
than the scan's 169 004 756. That is more than the table's 133 042 000,
because 597 of the 2000 ids are not in the list and each of those reads all
133 041; the other 1403 read 63 848 on average. The crossing at 32 is that of a shuffled
list; the file as it comes has only 8 breaks and sorts for less.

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

The demo of slide 49 moves the share along the sorted values: 0.75 ×
128 304 = 96 228 places, 607.0 m; 0.9 × 128 304 = 115 473.6, so the
115 474th value, 1461.0 m. The mean, 496.2 m, lies between the values at
70% (485.9 m) and 71% (503.2 m): 90 483 of the 128 304 values, 70.5%, are
below it. With the 4737 marks put back the list has 133 041 values, the
first 4737 of them −999.9 m: the value at 3% is −999.9 m, at 4% 0.0 m, and
91 495 values, 68.8%, are below the mean of 443.0 m.

### Cost (slides 50–57)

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

Slide 53 predicts a run time from a smaller run. Selection sort of 4000
ids makes 4000 × 3999 ÷ 2 = 7 998 000 comparisons and took 0.14 s. Twice
the ids, four times the comparisons: 0.56 s predicted for 8000, 0.63 s
measured, 12% more. The whole list is 133 041 ÷ 4000 = 33.26 times as
long, so it makes 33.26² = 1106 times the comparisons: 1106 × 0.14 s =
155 s, 2.6 minutes. The prediction gives the size, not the exact time: the
seconds of one comparison change a little with the length of the list.

The CERN link: in the LHC run of 2022–2026, Allen was the first level of
the trigger of LHCb, the software that kept or dropped each collision as it
happened; it ran on graphics cards at the full rate of 30 million crossings
a second (30 million of the 40 million crossings a second held collisions), on
about 500 cards (R. Aaij et al., "Allen: A high-level trigger on GPUs for
LHCb", Comput. Softw. Big Sci. 4, 7 (2020),
[doi:10.1007/s41781-020-00039-7](https://doi.org/10.1007/s41781-020-00039-7),
arXiv:1912.09161). A track is one particle's hits on successive detector
planes; joining every hit with every hit grows as N². In the vertex
detector (26 planes of silicon pixel sensors) Allen sorted the hits of every
plane by angle "for fast look-up when combining hits to tracks", formed
"seeds of three hits from consecutive layers ("triplets")" and extended
them to the other layers in parallel (the paper, section on the VELO).

The answer: a scan reads 41 656 ids to find Vilnius and needs nothing;
halving reads 17 (at most 18, since 133 041 < 2¹⁸) and needs the list
sorted; a dict reads about one and needs a hash and buckets. The slide's table puts the three
side by side; the last sentence of its note, that every step ran on one core, one
after another, leads to work that is split.

### For the Curious (slides 58–68)

The nearest pair of the 22 LH stations takes 22 × 21 ÷ 2 = 231 distances:
PALANGA and KLAIPEDA, 26.1 km. For the 133 041 stations all pairs are
8.85 × 10⁹ distances, about 38 minutes in plain Python at 3.9 million
distances a second (measured on the 1 028 895 pairs of Germany's airports,
below). In the whole list the answer is 0 km: 1321 places carry two or
more ids (2749 stations).

Slide 65 halves a history of commits. ROOT's has 99 890 (21 December 2026);
if one of them broke a result, testing the middle one tells which half it
is in. The tested commit may be the one, so it stays in its half: 99 890,
49 945, 24 973 … 2, 1, 17 tests. The last commit left needs no test, since
one of them did break the result. A wanted id may be missing from the
list, so the last id left still has to be read. For 131 072 = 2¹⁷ commits
that makes 17 tests, for as many ids up to 18 steps.

### Run times

Every time on the slides and in the notes was taken by the
data script `figures/src/data2027/p6_06_algorithms_and_data_structures.py
--measure` on 21 December 2026, on a Linux laptop (WSL2, x86-64, 16
cores) with CPython 3.14.4, the fastest of a few repeats
(`lectures/content/data2027/p6_measured.json`; `p6` in a file's name is the
lecture's id, not its week):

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

    **Props:** a paper dictionary of about 1000 pages (slide 6). Slide 36
    needs eight volunteers and nothing else.

    **Before the lecture:** press one ▶ (slide 14) so that the browser's
    Python is loaded. For slide 33, the folder of the three scripts above
    with `ghcnd-stations.txt` and `ids2000.txt` (made by `make2000.py` of
    Seminar 12), and a terminal open in it; the run times differ on the
    lecturer's laptop: run `p6_06_algorithms_and_data_structures.py
    --measure` there once and use its numbers.

    **The machine check:** run the student's prompt on the room's own chat
    tools before the lecture (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine's line of slide 32 if
    the answer differs. If a tool scans a list, slide 32 shows that line,
    and its caption reads it: for each wanted id, a scan of the list.

    **Skip list, in this order** (also in the cover note): the "32" runs of
    slides 38, 41 and 43; the 8- and 4-bucket presses of slide 26 (slide 27
    has 8 and 16 buckets); the quick checks of slides 28 and 45.

    **A Business School block** can take slides 1–33 alone (Searching, A
    Dict and the machine check, 71.5 min); slide 55 is the physics-specific
    one.

    **Demos:** eleven slides of the main path carry one (8, 9, 15, 20,
    26, 31, 38, 41, 43, 49, 52) and slide 60 of For the Curious; each has a reset
    button, and the presses are in the slide's note. A demo's state is the
    same in the presenter window and on the projector.

## Check yourself

1. 20 steps: 1 000 000 < 2²⁰ = 1 048 576.
2. 4 times: all pairs, 499 500 to 1 999 000.
3. It may answer "not there" for an id that is there: it trusts the order.
4. 59: halfway between the 4th and 5th values, (58 + 60) ÷ 2.
5. Bucket 3: 65 + 66 = 131 = 8 × 16 + 3.
6. 133 041 comparisons: `in` on a list is a scan.

## Paired seminar

[Seminar 12 · Algorithms](../seminars/seminar_12.md): the station list
fetched by a module; a scan timed; halving with `bisect` on the file as it
comes and after sorting; the elevations sorted, their two ends, the median
and a percentile; a dict keyed by id and a tally of country codes; the
lecture's machine check run live; then a problem: which two airports of
Germany are nearest to each other, and how many distances did it take? It
ends with a test in each student's project, and the versions written down.

