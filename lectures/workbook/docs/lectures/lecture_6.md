# 6: Data Visualisation

What does the mean of a column leave out that a figure shows? The lecture
answers on one column of one file: the daily maximum temperature of the
Vilnius station, NOAA's GHCN-Daily record, 42 439 values from 1900 to
2025. Their mean is 10.4 °C, and a histogram in bins of 1 °C shows
two groups of days: one peak at 1–2 °C (2016 days), one at
20–21 °C (1490 days), and the mean in the dip between them (997 days).
The lecture builds the histogram from its bins; then the parts of a
figure (an expected count, an error bar on a count, a pull, axes, labels,
a legend, a logarithmic axis); then which visual channel and which chart
suit which comparison; then five figures whose marks do not follow their
numbers, each beside its honest version.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (a table with units);
[The Command Line](lecture_3.md) (counting by key); [Python and
Environments](lecture_4.md) (a loop, a list); [Inside a
Computer](lecture_2.md) (the logarithmic axis). A dict, the median, a
percentile and the square root are explained here from their first number.
**Used later in:** [Describing Data and Probability](lecture_7.md) (the
shape of a distribution; quartiles and the box plot again); [Uncertainty
of a Measurement](lecture_8.md) (the error bar); [Fitting by Gradient
Descent](lecture_9.md) (points against a prediction, the pull); A Signal
on a Background (a count per bin with its bar); Algorithms and Data
Structures (a dict of counts; the median and a percentile).

## What the lecture covers

1. **The data and the question** (slides 1–5): the daily maxima of
   Vilnius, their histogram in bins of 1 °C, every value at its date.
2. **A histogram** (slides 6–17): a bin; the 26 maxima of July 2025
   sorted into their bins (demo); the same tally in Python; reading one bar;
   the bin width from 10 °C to 0.05 °C (demo); the comb at the file's
   step; bins of 1 °C and of 2 °C; density.
3. **The parts of a figure** (slides 18–35): 1500 days drawn at random;
   the expected count; the count of one bin in 200 draws (demo); the scatter
   of the counts in four bins, which grows as the square root of the expected count; an error bar on a count; three bin widths
   with their error bars; a pull against three predictions (demo); the parts of a figure assembled; axis
   labels; a name at each line; label size; the logarithmic axis (demo); a figure
   of LHCb; the machine check.
4. **Channels and charts** (slides 36–54): the visual channels and how
   exactly each is read; circle area and radius; a bubble chart of 142
   countries (demo); palettes; weekly means in four palettes (demo);
   red–green colour-vision deficiency; Maunga Whau as a surface and a map
   (demo); a chart for each kind of comparison; bars or dots; sorted dots;
   median and quartiles of 26 sorted values; the box plot; the box beside a
   mirrored histogram and a strip;
   r, counted and then read from scatter plots; Anscombe's four tables, a
   point dragged (demo); a
   time series.
5. **Misleading marks** (slides 55–64): an axis from 88 and from zero
   (with the room); the lie factor; circles sized by radius; a running
   total; a count from years with days missing; a line through a gap; the
   answer; the recap.
6. **For the Curious** (65–80), **Check Yourself** (81–87), Glossary.

Six **Quick Check** slides (11, 14, 24, 32, 54, 62) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, the deck's number pushed
through, and a check. No new symbol: square root, density, expected
count, pull and lie factor are words; ± and r are read.

| Notion | Slides | The number |
|--|--|--|
| a bin, a value on an edge to its right | 7–10 | 21.8 °C to the bin 21–22 °C; 2016 days at 1–2 °C |
| the bin width against the file's step | 12–14 | 0.05 °C: 21 values, 41 bins, 20 empty; ten default bins: 6.24 °C |
| share and density | 15–17 | 2016 ÷ 42 439 = 0.0475 per °C; 3873 ÷ 42 439 ÷ 2 °C = 0.0456 per °C |
| the expected count | 20 | 2016 ÷ 42 439 × 1500 = 71.3 days |
| the square root in words: the scatter of a count | 22 | 71.3 ÷ 4.0 ≈ 18; 8.5 ÷ 2.0 = 4.25; 4.25 × 4.25 ≈ 18 |
| an error bar on a count | 23–25 | 69 ± 8.3 (8.3 × 8.3 ≈ 69); 133 of 200 bars reach 71.3 |
| a pull | 26 | (67 − 52.66) ÷ 8.19 = +1.75 bars; 26 of 37 bins within one bar |
| circle area, radius × radius | 39 | radius 1.41: 6.24 ≈ 2 × 3.14 |
| median, percentile, quartiles | 48 | 26 values: 25.35 °C; the 7th and 20th: 23.0 and 26.4 °C |
| the box plot | 48–49 | July 2025: whiskers 20.2 and 28.2 °C; all days: quartiles 1.7 and 19.4 °C |
| r, counted, then read | 51–52 | same side 1356, opposite 93: 0.96; also 0.92, 0.09, −0.26; Anscombe's 0.82 four times |
| the lie factor | 57 | 3.5 ÷ 0.078 = 45; from zero 1.0 |

**The course's rule for a percentile**: share × N places along the sorted
values; a whole number: halfway between that value and the next;
otherwise the next value up. For the 26 maxima of July 2025: 0.5 × 26 =
13 places, so halfway between the 13th and the 14th value, 25.35 °C; 0.25
× 26 = 6.5, the 7th, 23.0 °C; 0.75 × 26 = 19.5, the 20th, 26.4 °C. For the
42 439 maxima: 0.5 × 42 439 =
21 219.5 places, so the 21 220th value, 10.5 °C, the median; 0.25 ×
42 439 = 10 609.75, the 10 610th, 1.7 °C; 0.75 × 42 439 = 31 829.25, the
31 830th, 19.4 °C. Python's `statistics.quantiles`, by both of its
methods, gives the same three numbers here, because the neighbours are
equal.

## Lecture notes

### The data and the question (slides 1–5)

NOAA's Global Historical Climatology Network keeps one row per day for
the Vilnius station, `LH000026730` (54.63° N, 25.10° E, 156 m), at
`https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv`:
51 041 rows and 16 columns, 1 January 1881 to 24 August 2025, 6 119 696
bytes (the copy of 17 December 2026; the same file on 21 December).
`TMAX` is the highest air temperature of the day in tenths of a degree
Celsius, written right-aligned with spaces: `  354` is 35.4 °C. The row of
13 July 1959, the highest value without a flag:

```text
"LH000026730","1959-07-13","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,"  354",",,r","  223",",,r","  292",",,r"
```

`TMAX` stands on 42 719 rows, the first on 1 January 1900. It is absent
in 1881–1899, 1916 and 1917, and in each year 2010–2024 on 62 to 174
days: 8322 rows have the field empty. Each value carries three flags in
`TMAX_ATTRIBUTES`, separated by commas: measurement, quality, source. A
letter in the second place marks a value that failed a check. NOAA's
readme (version 3.35) gives the letters: "D = failed duplicate check; I =
failed internal consistency check; N = failed naught check; X = failed
bounds check". Here 280 values carry one: `I` 210, `D` 62 (all of 1914),
`N` 6, `X` 2 (168.0 °C on 10 July 1904 and 198.0 °C on 27 August 1911).
42 439 values remain. The third flag names the archive the value came
from: `r` (All-Russian Research Institute of Hydrometeorological
Information–World Data Center) 26 989 values, `E` (European Climate
Assessment and Dataset) 11 675, `S` (Global Summary of the Day) 4055.

The file's terms: NOAA's record `gov.noaa.ncdc:C00861` asks for the
citation Menne, M. J., et al. (2012): Global Historical Climatology
Network - Daily (GHCN-Daily), Version 3, doi:10.7289/V5D21VHZ, with the
access date; "In most cases, electronic downloads of the data are free."
No licence is named; it is not CC0.

The 42 439 values: mean 10.44 °C, median 10.5 °C, quartiles 1.7 and
19.4 °C, lowest −27.0 °C on 31 January 1956, highest 35.4 °C on 13 July
1959, 566 different values. Of the 2016 days at 1–2 °C, 1889 (94%) fall
from November to March; of the 1490 days at 20–21 °C, 1369 (92%) from May
to September. The two peaks are winter and summer, and the mean lies
where few days are.

The series (slide 5) joins each measured day to the next and leaves the
line open where a day has no value: 1193 runs of consecutive measured
days, 348 of them a single day (drawn as a dot), the longest 11 399 days.

### A histogram (slides 6–17)

A histogram counts values in bins of equal width, one bar per bin; a bin
is an interval of values, and a value on an edge goes to the bin on its
right (the rule of NumPy and Matplotlib). Counting into bins is counting
by key, with the bin as the key: in Python the left edge, `int(t // 1)`
for bins of 1 °C, `int(t // 2) * 2` for bins of 2 °C (`//` rounds down,
so −0.3 goes to −1 to 0). The counts are kept in a dict: pairs `key: value`,
here a bin's left edge and its count; `counts.get(left, 0)` gives the count
under a key, or 0 for a key that is not there yet. The 26 measured days of July 2025 (3, 9, 10, 14
and 30 July are empty) fall as 17–18: 1, 20–21: 1, 21–22: 2, 22–23: 2,
23–24: 2, 24–25: 4, 25–26: 6, 26–27: 3, 27–28: 3, 28–29: 2.

All 42 439 values in bins of 1 °C from −27 to 36 °C: 63 bins, one empty
(−26 to −25 °C). Wide bins blur the shape: in bins of 10 °C from −30 the
counts are 29, 774, 6269, 13 574, 11 927, 9470, 396, one hump. In bins of
5 °C two peaks show: 8329 at 0–5 °C and 6789 at 15–20 °C, with 5138 at
10–15 °C. Bins narrower than the file's step show the step: the file
writes tenths, so between 0.0 and 2.0 °C there are 21 possible values, and
bins of 0.05 °C leave 20 of 41 empty. Over the whole record, from −27.0 to
35.4 °C, such bins number 1249, and 683 of them are empty; drawn on one
axis from −30 to 40 °C they are too narrow to tell apart (1400 bin widths
across the plot) and merge into one shape, so the demo's last press is the
range 0 to 2 °C, where the comb shows. A plotting library's default, ten
equal bins from the lowest to the highest value, gives (35.4 − (−27.0)) ÷
10 = 6.24 °C, a width nobody chose; with the two `X` values in, 22.5 °C.

Counts from bins of different widths cannot be compared: the tallest bar
is 2016 days per 1 °C and 3873 days per 2 °C (1857 + 2016). Divided by
all days, a count is a share; divided again by the bin width, a density,
the share per °C: 0.0475 per °C in the bin 1–2 °C, 0.0456 per °C in the
bin 0–2 °C, 0.039 per °C in the bin 0–5 °C. The widths times the heights
of all bars add up to 1 at any bin width, so histograms of different bins,
or of files of different size, can be laid over each other.

### The parts of a figure (slides 18–35)

The 1500 days are drawn at random from the 42 439 (NumPy's generator with
seed 7, `rng.choice(42439, 1500, replace=False)`, 200 times, over the
unflagged values in file order; the draws are written into the data
file, so the notes can quote them). Draw 1: 52 bins with days, from
−19.8 to 33.1 °C, mean 10.8 °C; 69 days at 1–2 °C, 67 at 20–21 °C, 35 at
10–11 °C.

The expected count of a bin is what 1500 days that follow the whole
record would hold: the bin's share of the record times 1500. At 1–2 °C:
2016 ÷ 42 439 = 0.0475, × 1500 = 71.3 days. The step line through all
bins is a prediction; a prediction from a formula would be drawn as a
smooth curve.

In the 200 draws the bin 1–2 °C counts from 51 to 92 days, mean 70.6. A
scatter needs a rule before it can be a number: sort the 200 counts, leave
out the 32 lowest and the 32 highest, and take half the distance between
the ends of the 136 that remain. The same for three more bins, chosen
because their expected counts differ:

| Bin | Expected | Middle 136 of 200 | Half of it | Square root of the expected | Lowest and highest |
|--|--|--|--|--|--|
| 31–32 °C | 4.0 | 2 to 6 | 2.0 | 2.0 | 0, 11 |
| 10–11 °C | 35.2 | 29 to 40 | 5.5 | 5.9 | 22, 51 |
| 20–21 °C | 52.7 | 46 to 59 | 6.5 | 7.3 | 33, 74 |
| 1–2 °C | 71.3 | 62 to 79 | 8.5 | 8.4 | 51, 92 |

From the first row to the last the expected count grows 18 times and the
scatter 4.25 times. The square root of a number is the number that, times
itself, gives it, and 4.25 × 4.25 ≈ 18: the scatter grows as the square
root of the expected count, and is about equal to it. Two simpler rules
fail on the same draws. Of the 200 counts, within 10% of the expected
count lie 39, 94, 106 and 115 (rows in the order of the table); within 8.4
days, 200, 170, 157 and 136; within the square root, 142, 136, 142 and
136. The square root is the only one of the three that means the same in
every bin.

Why the root: one drawn day falls in the bin with probability p, its share
of the record, or it does not. Write 1 for yes and 0 for no. The average is
p, and the squared distance from it is on average p × (1 − p)² + (1 − p) ×
p² = p(1 − p); at 1–2 °C, 0.0475 × 0.9525 = 0.0452. Add n separate days: the
squared distance of the sum from its average np is the sum of the n squares
plus products of two different days, and each product averages to zero, since
one day says nothing about another. So the squared scatter is np(1 − p) =
1500 × 0.0452 = 67.9, and the scatter √67.9 = 8.2. When the share is small,
1 − p is near 1 and only √(np) is left, the square root of the expected
count, here √71.3 = 8.4. No day is drawn twice, which multiplies the squared
scatter by 1 − 1500 ÷ 42 439 = 0.965 and gives 8.1.

A real measurement has one draw and no expected count. The square root of
the count itself stands in for it: the root of 69 is 8.3, where the root
of 71.3 is 8.4. So an error bar on a count runs from the count minus its
square root to the count plus it, for draw 1 from 60.7 to 77.3. What it
says: the bar reaches the expected count in about two draws out of three.
Of the 200 draws 133 reach 71.3 at 1–2 °C, 149 reach 52.7 at 20–21 °C, 136
reach 35.2 at 10–11 °C, 132 reach 4.0 at 31–32 °C. Over the 39 bins with
an expected count of 10 or more the share runs from 60% to 79% and is 70%
on average. The first draws at 1–2 °C, with the number of bars that reach
71.3 so far:

| Draw | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|--|--|--|--|--|--|--|--|--|--|--|
| Count | 69 | 69 | 74 | 69 | 90 | 77 | 63 | 55 | 82 | 76 |
| Reached so far | 1 | 2 | 3 | 4 | 4 | 5 | 5 | 5 | 5 | 6 |

Draw 7 misses narrowly: its bar ends at 63 + 7.9 = 70.9 days, under 71.3,
though on the figure of slide 23 its cap seems to touch the line.

The bar does not say where the next counts will land. Two of three counts
of other draws lie inside the bar of draw 1 only if draw 1 happens to be
near the expected count: at 20–21 °C draw 1 is a high one, 67 ± 8.2, and
39 of the other 199 draws land inside its bar, though the bars of 149
draws reach the expected 52.7. Why the counts scatter by the square root,
and why about two in three, is derived where uncertainty is the subject.

The same 1500 days in six bin widths (the peak: the fullest bin of the
cold peak; the dip: the bin that holds 11.0 °C):

| Width | Bins with days | Peak | Dip | Typical count (median) |
|--|--|--|--|--|
| 0.2 °C | 222 | 1.4–1.6: 24 ± 4.9 | 11.0–11.2: 8 ± 2.8 | 7 |
| 0.5 °C | 97 | 0.5–1.0: 38 ± 6.2 | 11.0–11.5: 17 ± 4.1 | 16 |
| 1 °C | 52 | 1–2: 69 ± 8.3 | 11–12: 29 ± 5.4 | 31.5 |
| 2 °C | 27 | 0–2: 132 ± 11.5 | 10–12: 64 ± 8.0 | 64 |
| 5 °C | 11 | 0–5: 288 ± 17.0 | 10–15: 178 ± 13.3 | 146 |
| 10 °C | 6 | 0–10: 480 ± 21.9 | none: 441, then 334 | 270.5 |

A narrow bin holds few days, and its bar is a large part of its count: 4.9
of 24, a fifth, against 21.9 of 480, a twentieth. At 0.2 °C neighbouring
bins differ by about a bar, so most of the jumps say nothing; at 10 °C the
bars are short and the dip is gone. At 1 °C peak and dip are both there,
and far apart in bars.

Is the dip chance? The difference of two counts that scatter separately
scatters by the root of the sum of the squared bars, and the square of a
count's bar is the count: √(69 + 29) = 9.9. So at 1 °C the dip is 40 ± 9.9
days deep, 4.0 bars; at 0.2 °C 24 − 8 = 16 ± 5.7, 2.8 bars; at 2 °C 68 ±
14.0, 4.9; at 5 °C 110 ± 21.6, 5.1; at 10 °C there is no dip. The 200 draws
check it at 1 °C: the count at 1–2 °C minus the count at 11–12 °C runs from
13 to 64, is above zero in every draw and 37 on average, and half the width
of its middle 136 values is 10.5. The fullest bin of draw 1 was picked after
looking, so its 40 is a little high.

A pull is the distance of a count from its expected count, counted in
bars. At 20–21 °C: expected 1490 ÷ 42 439 × 1500 = 52.7, counted 67, its
bar 8.2: (67 − 52.7) ÷ 8.2 = +1.7; unrounded, (67 − 52.66) ÷ 8.19 = +1.75, as the demo prints it. It is the farthest of
the 37 bins that hold 10 days or more; the next is 13–14 °C, 49 days
against 37.0, also +1.7. 26 of the 37, 70%, lie within one bar (the bins
16–17, 24–25 and 18–19 °C just miss, at 1.001, 1.02 and 1.03 bars), all 37
within two. A distance in days says little: 14 days is much for a bin of
36 and little for a bin of 2016. Here the pull is measured against a
prediction from the whole record; a fitted model is the usual prediction.

A bin farther than two bars is not yet a discovery. Draw 2 has 24 days at
7–8 °C where 37.0 are expected, 2.7 bars low, though it was drawn from the
same record as the others. In the 200 draws 7701 bins hold 10 days or
more; 309 of them, 1 in 25, are more than two bars from their expected
count, and 157 of the 200 draws have at least one such bin.

Against a wrong prediction the far bins come many at a time. The demo of
slide 26 switches the prediction. Against the days of 1900–1915 alone
(5304 days, mean 9.0 °C, the whole record 10.4 °C), draw 1 has 20 of its
37 bins within one bar and 31 within two, the farthest 3.3 bars away;
against the whole record made 1 °C warmer, 21 and 32, the farthest 2.8.
Over the 200 draws 1454 and 966 bins lie beyond two bars, against 309
for the right prediction, and 200 and 197 of the 200 draws have such a
bin.

The parts of a figure, each answering a reader's question: the points
(what was measured), the error bars (how sure), the expected count (compared
with what), axis labels with units and ticks (in which unit), the legend
(which mark is which), the lower panel of pulls (does it agree). An axis
label names the quantity and, in brackets, its unit; the file's names
(`TMAX`, ticks from −270 to 354) say neither. With two lines, a name at
the end of each line needs no legend: the monthly means of the daily
maximum in 1956 and 2008 differ most in February, −9.1 and 3.2 °C. Type
sized for a printed page cannot be read from the back of a lecture room.

On a logarithmic axis each mark is ten times the one below, so equal
distances are equal factors: the counts 1 (35–36 °C), 14 (34–35 °C), 112
(31–32 °C) and 2016 all read on one axis, where on a linear axis every
bin beyond 32 °C lies on the floor. A logarithmic axis has no zero, so
the counts are drawn as points. The demo opens on the linear axis; on
the logarithmic one, the ruler compares bins 3 °C apart: from 25–26 to
28–29 °C the days fall from 924 to 418, 2.2 times; from there to 31–32 °C
(112 days) 3.7 times; from there to 34–35 °C (14 days) 8.0 times. This
decides between two laws. If every 3 °C cost the same factor, the points
would lie on a straight line on this axis and 924 ÷ 2.21³ = 86 days would be
left at 34–35 °C; the record has 14, with a bar of 3.7. The points bend
down: the factor grows with the temperature, as it does in the tail of a
bell curve, which on this axis is a parabola.

The CERN figure (slide 33) is Figure "final_0" of LHCb, "Measurement of
prompt charged-particle production in pp collisions at √s = 13 TeV",
JHEP 01 (2022) 166, arXiv:2107.10090, LHCb-PAPER-2021-010, CC BY 4.0:
the cross-section of charged particles in the pseudorapidity interval
2.0–2.5 against their transverse momentum, measured points with error
bars against five simulation programs (Pythia 8.3, EPOS-LHC, QGSJetII-04,
Sibyll 2.3d, Pythia 8.1 LHCb), and a lower panel "model/data", each
prediction divided by the measurement: 1 means agreement. The parts are
those of slides 19–31, with a ratio where the lecture's lower panel
subtracts; the light-grey area is outside the detector's acceptance. A
figure leaves the collaboration only after its internal review.

### The machine check (slides 34–35)

By kind ([Course map of the checks](../checks.md)): verification, the
range and the count of the values kept; validation, which rows (the 280
flagged) and which bin width: three runs made three choices of rows.

The question as a student types it: "Plot the distribution of the daily
maximum temperature.", with `LH000026730.csv` given. Run on 21
December 2026 in three new sessions of Claude, told to answer as a chat
assistant that may run Python ([how the runs were made](../checks.md#runs)).
All three ran code, divided by 10 and found two peaks; none used the
library's default of ten bins. They differed in what they left out,
runs 1 and 2 too, which are one model; run 3 is a smaller one:

| Run | Left out | Values kept | Bins |
|--|--|--|--|
| 1 | the two `X` values (168.0, 198.0 °C) | 42 717 | 2 °C, from −27 |
| 2 | all 280 values with a quality flag | 42 439 | 1 °C, from −27 |
| 3 | its own rules: a maximum below the day's minimum (56 days, 45 of them flagged `I`), and outside −40 to 40 °C (2) | 42 661 | 1 °C, from −40, as a density |

By hand: 42 439 values, bins of 1 °C. Run 2 matches it bar for bar. Run
1 keeps 278 flagged values; run 3 keeps 233 flagged values and drops 11
that carry no flag. The three checks of slide 35 need no code from the
machine: the range of the values kept (−27.0 to 35.4 °C in all three; in
the file, with the flags, to 198.0), the flag column (how many of the 280
letters were left out), and the bin width against the file's step of
0.1 °C. Run 3 found a fault the flags miss: 40 days of 1999 with a
maximum of exactly 0 °C (18 flagged `I`, 5 `N`, 17 without a flag).

The expected failure, the library's default of ten bins on all 42 719
values, did not happen in these runs. It would give bins of 22.5 °C from
−27.0 to 198.0 °C, holding 3078, 26 856, 12 783, 0, 0, 0, 0, 0, 1 and 1
values; the same three checks find it.

The same question as a specification: "From `LH000026730.csv` take the
column `TMAX`, tenths of °C; leave out the rows where it is empty and the
rows whose `TMAX_ATTRIBUTES` has a letter in its second field; divide by
10; count the values in bins of 1 °C from −27 to 36 °C; label the axes
'daily maximum (°C)' and 'days per 1 °C'; print how many values were used
and the lowest and the highest."

??? note "Run 1: the full answer"

    Here is the distribution of the daily maximum temperature (`TMAX`)
    for the Vilnius station in your file.

    **Figure:** `tmax_distribution.png` (also `.svg`). It is a histogram
    with 2 °C bins and the mean and median marked.

    What the file contains and what I did with it:

    - **Data:** 42,719 days with a `TMAX` value, from 1 Jan 1900 to 24
      Aug 2025. The file starts in 1881, but `TMAX` is empty before 1900.
    - **Units:** the values are stored in tenths of a degree Celsius
      (GHCN-Daily format), so I divided by 10.
    - **Two values removed:** 1904-07-10 (168.0 °C) and 1911-08-27
      (198.0 °C). Both carry the quality flag `X` (failed quality check),
      and neighbouring days are around 15–24 °C. They look like a decimal
      slip (16.8 and 19.8), but I can't be sure, so I dropped them rather
      than correct them. The plot uses the remaining 42,717 days.

    What the plot shows:

    - **Two humps, not one bell.** One peak sits at about 0 to +3 °C,
      which is the winter days hovering around freezing. A second,
      broader peak sits at about 17 to 23 °C, the summer days. Spring and
      autumn days fill the dip between them at about 5 to 13 °C.
    - **Mean and median are almost the same (10.4 and 10.5 °C).** They
      sit in the dip between the humps, so they are not a typical
      temperature on any actual day. This is why a single average
      describes this variable poorly.
    - **Range:** −27.0 °C to +35.4 °C. The cold tail is longer than the
      warm one, and the skew is small (−0.11).

    The distribution pools all seasons and all 126 years. If you want it
    for one season or to compare decades, that is a small change to the
    script.

    The final script (two short exploration scripts before it read the
    columns and the two outliers):

    ```python
    import pandas as pd, numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    df = pd.read_csv("LH000026730.csv")
    df["DATE"] = pd.to_datetime(df["DATE"])
    # GHCN-Daily stores temperature in tenths of a degree C
    df["tmax"] = df["TMAX"] / 10.0
    d = df.dropna(subset=["tmax"]).copy()
    print("TMAX days:", len(d), d.DATE.min().date(), d.DATE.max().date())
    flag = d["TMAX_ATTRIBUTES"].str.split(",").str[1]
    print("quality flags:\n", flag.value_counts(dropna=False))
    bad = d[flag == "X"]
    print("failed quality check (flag X):\n", bad[["DATE", "tmax"]])
    d = d[flag != "X"]
    t = d["tmax"]
    print(t.describe())
    print("mean %.2f median %.2f" % (t.mean(), t.median()))
    print("skew", t.skew())

    fig, ax = plt.subplots(figsize=(9, 5.2))
    bins = np.arange(np.floor(t.min()), np.ceil(t.max()) + 2, 2)
    ax.hist(t, bins=bins, color="#4C78A8", edgecolor="white", linewidth=0.6)
    ax.axvline(t.mean(), color="#E45756", lw=2, label=f"mean {t.mean():.1f} °C")
    ax.axvline(t.median(), color="#222222", lw=2, ls="--", label=f"median {t.median():.1f} °C")
    ax.set_xlabel("Daily maximum temperature (°C)")
    ax.set_ylabel("Number of days")
    ax.set_title(f"Vilnius: daily maximum temperature, {d.DATE.min().year}–{d.DATE.max().year} (n = {len(t):,} days)")
    ax.legend(frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig("tmax_distribution.png", dpi=150)
    fig.savefig("tmax_distribution.svg")
    ```

??? note "Run 2: the full answer"

    Here is the distribution of the daily maximum temperature (`TMAX`) as
    a histogram with 1 °C bins. The red line marks the median.

    The file is the NOAA GHCN-Daily record for Vilnius (station
    LH000026730). I made three choices you may want to know about:

    - **Units:** `TMAX` is stored in tenths of a degree Celsius, so I
      divided by 10. Without that, the axis would run from -270 to 1980.
    - **Flagged values dropped:** 280 of the 42,719 `TMAX` readings carry
      a quality-control flag (I, D, N or X), so I dropped them. Two of
      them were obviously wrong: 168 °C on 1904-07-10 and 198 °C on
      1911-08-27. That leaves 42,439 days.
    - **Missing values:** `TMAX` is empty for the first 19 years of the
      file, so the plot covers 1900-01-01 to 2025-08-24. Some days within
      that span are also missing and are not plotted.

    What the plot shows:

    - The mean is 10.4 °C and the median is 10.5 °C. The standard
      deviation is 10.5 °C.
    - The range is -27.0 °C to 35.4 °C (the 35.4 °C was on 1959-07-13).
    - The middle half of days falls between 1.7 °C and 19.4 °C.
    - The distribution has two peaks, not one bell. One is a tall, narrow
      peak at about 0 to 3 °C. The other is a broader, lower one at about
      17 to 22 °C.
    - The two peaks are probably the winter and summer seasons. I did not
      check that by splitting the data by month.
    - The median falls in the dip between the two peaks. It is therefore
      not a typical day, and the mean has the same problem.

    If you want, I can split it by season or month, use another bin
    width, or show a single decade.

    The final script (four short exploration scripts before it read the
    columns, the extremes and the flags):

    ```python
    import pandas as pd, numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = pd.read_csv("LH000026730.csv")
    d["q"] = d.TMAX_ATTRIBUTES.str.split(",").str[1].str.strip()
    d["tmax"] = d.TMAX / 10            # GHCN-Daily stores tenths of a degree C
    raw = d.dropna(subset=["tmax"])
    ok = raw[raw.q.fillna("") == ""]   # drop rows with a quality-control flag
    t = ok.tmax
    print(len(raw), "TMAX values;", len(raw) - len(ok), "flagged and dropped;", len(t), "kept")
    print(ok.DATE.min(), ok.DATE.max())
    print(t.describe().round(1))
    print("skew", round(t.skew(), 2))

    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    bins = np.arange(np.floor(t.min()), np.ceil(t.max()) + 1, 1)
    ax.hist(t, bins=bins, color="#3b6ea5", edgecolor="white", linewidth=0.4)
    med = t.median()
    ax.axvline(med, color="#c0392b", lw=1.6)
    ax.text(med + 0.5, ax.get_ylim()[1] * 0.95, f"median {med:.1f} °C", color="#c0392b", va="top")
    ax.set_xlabel("Daily maximum temperature (°C)")
    ax.set_ylabel("Number of days")
    ax.set_title(f"Vilnius, daily maximum temperature, {ok.DATE.min()[:4]}–{ok.DATE.max()[:4]} (n = {len(t):,} days)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(f"tmax_distribution.{ext}")
    ```

??? note "Run 3: the full answer"

    The figure shows the distribution of daily maximum temperature (TMAX)
    for Vilnius (station LH000026730), 1900 to 2025 (last date in the
    file: 2025-08-24).

    - Days used: 42,661 (of 42,719 days with a TMAX value).
    - Mean 10.4 °C, median 10.5 °C, standard deviation 10.5 °C.
    - 5th to 95th percentile: -6.2 °C to 26.4 °C. Minimum -27.0 °C,
      maximum 35.4 °C.
    - The distribution is bimodal. One peak sits near 0 to 3 °C (winter
      days) and one near 20 °C (summer days). That is why the spread is
      so wide: the histogram mixes seasons. Monthly mean TMAX runs from
      -2.8 °C in January to 22.9 °C in July.

    Data cleaning, before plotting:

    - The file stores temperatures in tenths of a degree, so I divided by
      10.
    - I removed 56 days where TMAX was below that day's TMIN, which is
      impossible.
    - I removed 2 days outside -40 to 40 °C (1904-07-10 at 168 °C and
      1911-08-27 at 198 °C, both flagged X,E). Vilnius records are far
      below 40 °C.
    - Not removed: 1999 has 40 days with TMAX exactly 0 °C. 18 of them
      are inconsistent with TMIN and are in the 56 removed. The other 22
      have TMIN at or below 0 °C, so the rule does not catch them. They
      are a likely defect block, and they sit in the winter peak. They
      are still in the plot. Check them against the source before using
      the distribution for anything quantitative.
    - TMAX is missing for all of the 1880s and 1890s, and for about 29%
      of days in the 2010s and 2020s. The plot therefore starts in 1900.

    The final script (three exploration scripts before it read the
    columns, the outliers and the zeros of 1999):

    ```python
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    SRC = "LH000026730.csv"
    OUT = "tmax_distribution"

    df = pd.read_csv(SRC, dtype=str)
    df["DATE"] = pd.to_datetime(df["DATE"])
    # GHCN-Daily values are in tenths of a degree Celsius
    df["tmax"] = pd.to_numeric(df["TMAX"].str.strip(), errors="coerce") / 10.0
    df["tmin"] = pd.to_numeric(df["TMIN"].str.strip(), errors="coerce") / 10.0

    raw = df["tmax"].dropna()
    print("days with TMAX:", len(raw))

    # Rule 1: a daily maximum below the same day's minimum is impossible
    below_min = df["tmax"] < df["tmin"]
    # Rule 2: outside a plausible range for Vilnius (record high ~35 C, record low ~-35 C)
    implausible = (df["tmax"] > 40) | (df["tmax"] < -40)

    print("removed, TMAX below TMIN:", int((below_min & df["tmax"].notna()).sum()))
    print("removed, outside -40..40 C:", int((implausible & df["tmax"].notna()).sum()))
    clean = df.loc[df["tmax"].notna() & ~below_min & ~implausible, ["DATE", "tmax"]].copy()
    print("days kept:", len(clean))

    x = clean["tmax"].to_numpy()
    stats = {"n": len(x), "mean": x.mean(), "median": np.median(x), "sd": x.std(ddof=1),
             "min": x.min(), "p5": np.percentile(x, 5), "p95": np.percentile(x, 95), "max": x.max()}
    for k, v in stats.items():
        print(f"{k}: {v:.2f}" if isinstance(v, float) else f"{k}: {v}")

    month_means = clean.groupby(clean["DATE"].dt.month)["tmax"].mean()
    print(month_means.round(1).to_string())

    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150)
    bins = np.arange(-40, 40.5, 1.0)
    ax.hist(x, bins=bins, density=True, color="#4C78A8", edgecolor="white", linewidth=0.4)
    ax.axvline(stats["mean"], color="#E45756", lw=1.6, label=f"mean {stats['mean']:.1f} °C")
    ax.axvline(stats["median"], color="#F58518", lw=1.6, ls="--", label=f"median {stats['median']:.1f} °C")
    ax.set_xlabel("Daily maximum temperature (°C)")
    ax.set_ylabel("Share of days per 1 °C bin")
    ax.set_title(f"Vilnius (LH000026730): daily maximum temperature, {clean['DATE'].min():%Y} to "
                 f"{clean['DATE'].max():%Y}, n = {stats['n']:,} days", fontsize=11, loc="left")
    ax.set_xlim(-40, 40)
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "Source: attached GHCN-Daily file. Removed: TMAX below TMIN (same day), "
             "and TMAX outside -40 to 40 °C.", fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT + ".png", dpi=150)
    fig.savefig(OUT + ".svg")
    ```

The answers are quoted as the runs gave them (their own number format);
the scripts are shown with the file paths shortened to the file's name
and two long lines of run 3 wrapped. The figure on slide 34, after the
click, is run 1's, drawn as SVG by its own code.

### Channels and charts (slides 36–54)

A visual channel is one way a mark can carry a number: position, length,
angle, area, colour, shape, line width. Cleveland and McGill (J. Am.
Stat. Assoc. 79 (1984) 531–554) let people judge the same values from
different marks. Their two experiments measured position on a common scale,
length and angle; the rest of their order (unaligned scales, area, volume,
shading) is a hypothesis, from their reasoning and earlier experiments.
Position was judged 1.4 to 2.5 times as accurately as length, and 1.96 times
as accurately as angle. Colour as hue is not in their list: it names groups
and has no order. The most important column goes on the most exact channel
still free.

The eye reads a circle by its area, which grows as radius × radius: a
value twice as large needs a circle 1.41 times as wide (1.41 × 1.41 =
1.99). The bubble chart puts five columns of 142 countries (Gapminder,
1952–2007, CC BY 4.0) on two positions, an area, a colour and motion. On
a linear income axis most countries lie in the first tenth of the width;
on a logarithmic one they spread.

A palette is the scale of the colour channel: qualitative for names,
sequential for an amount, diverging for a distance below and above a
midpoint such as 0 °C. The weekly means of 1921–2009 (89 years × 52
weeks, 4582 of 4628 cells with at least 4 measured days; coldest 8–14
January 1987, −16.8 °C; warmest 30 July–5 August 1963, 32.0 °C) show that
a rainbow puts sharp edges where the data have none: its lightness rises
and falls along the scale. In the demo the room sees two weeks as
patches, without the colour bar, and says which is the warmer. A is the
week of 2 April 1966, 10.7 °C; B is the week of 29 October 1966, 0.8 °C.
The rainbow draws both almost equally light (CIE lightness 92 and 90 of
100): only who knows the order of its hues can answer. Viridis gives 59
and 45, the greys 59 and 41, and the lighter week is the warmer. With the
colour bar beside it a value can be read from either palette; the rainbow
lacks an order that is seen without the bar. About 8% of men and 0.4% of women of European
descent have a red–green colour-vision deficiency (J. Birch, J. Opt. Soc.
Am. A 29 (2012) 313); a second channel, a marker shape or a name at the
line, still tells the groups apart. Maunga Whau's heights (R's `volcano`,
87 × 61 on a 10 m grid, 94 to 195 m, digitised by Ross Ihaka, part of R,
GPL 2 or later) show a shape as a surface and a readable value as a
contour map. Before the map the room presses where it thinks the top is;
the map then draws the 190 m line heaviest and says whether the mark lies
inside it and how far it is from the highest point, 195 m.

Amounts across categories go on bars from zero or on dots. A temperature
in °C has no zero that means none: the July means of the daily maximum,
2005–2009, are 24.9, 27.1, 21.6, 22.7 and 23.2 °C, and the bar of 2006
looks 1.25 times as long as that of 2007, but in kelvin, whose zero is
the lowest temperature there is, the ratio is 300.2 ÷ 294.8 = 1.02. A dot
gives the value a position and claims no length. The 25 countries filed
under "Americas" in the Gapminder table of 2007 run from 60.9 years
(Haiti) to 80.7 (Canada); six live 78 years or more (the United States
78.2, Cuba 78.3, Chile 78.6, Puerto Rico 78.7, Costa Rica 78.8, Canada
80.7). Categories with an order of their own keep it (slide 70): median household
income in the USA in 2016 by age of the householder (US Census Bureau,
table H10, as prepared by C. O. Wilke for *Fundamentals of Data
Visualization*) rises from 42 thousand dollars at 15–24 to 77 at 45–54
and falls to 31 at 75 and over.

A percentile is the value a given share of the way along the sorted list;
the median is the 50th, the quartiles are the 25th and the 75th. The 26
maxima of July 2025, sorted: 17.0, 20.2, 21.8, 21.9, 22.6, 22.9, 23.0,
23.3, 24.5, 24.8, 24.8, 24.9, 25.3, 25.4, 25.6, 25.7, 25.8, 25.9, 26.2,
26.4, 26.5, 27.0, 27.3, 27.8, 28.0, 28.2. Half of 26 is 13 places, a whole
number: halfway between the 13th and the 14th value, (25.3 + 25.4) ÷ 2 =
25.35 °C, the median. A quarter is 6.5 places: the next value up, the 7th,
23.0 °C. Three quarters is 19.5: the 20th, 26.4 °C. The mean, 642.8 ÷ 26 =
24.7 °C, lies below the median, pulled down by the one cold day.

A box plot draws the quartiles as a box, the median as a line, and
whiskers to the last value within 1.5 box lengths of the box; values
beyond are dots. For July 2025 the box is 26.4 − 23.0 = 3.4 °C long, 1.5
box lengths are 5.1 °C, the limits 17.9 and 31.5 °C, the whiskers end at
20.2 and 28.2 °C, and 31 July, 17.0 °C, is a dot. For the daily maxima the box runs from 1.7 to 19.4 °C
(17.7 °C long), the median is 10.5 °C, the limits are 1.7 − 26.55 =
−24.85 and 19.4 + 26.55 = 45.95 °C, the whiskers end at −24.8 and 35.4 °C,
and three colder days are dots: −24.9, −25.0 and −27.0 °C. The box runs
across both peaks and the dip: five numbers cannot say "two peaks". The
mirrored histogram shows them; with a smoothed outline it is called a
violin plot.

A scatter plot gives two columns a position each, one dot per row. Draw
the mean of each column as a line and the plot falls into four parts. A
point above both means or below both is on the same side; above one and
below the other, on opposite sides. If the columns rise together, most
points are on the same side; if one falls as the other rises, most are on
opposite sides:

| Pair | Days | Same side | Opposite | r |
|--|--|--|--|--|
| the maximum, the maximum of the day before | 1449 | 1356 | 93 | 0.96 |
| the maximum, the day's minimum | 1367 | 1247 | 120 | 0.92 |
| the maximum, the day's precipitation | 1297 | 683 | 614 | 0.09 |
| snow depth, the maximum, December to February | 2399 | 916 | 1483 | −0.26 |

The first three rows are the days of the 1500 drawn that have both values
(on all 41 246 days with the day before, r is also 0.96). r, the
correlation, is +1 on a rising line, −1 on a falling one, near 0 with no
line. The count gives its sign and, roughly, its size, but r also weighs
how far each point is from the two means. Anscombe's four tables (F. J.
Anscombe, The American Statistician 27 (1973) 17) show the difference: 11
points each, mean of x 9.0, mean of y 7.5 and r = 0.82 in all four, with
10, 9, 9 and 7 points on the same side, 0, 1, 1 and 4 on opposite sides,
and one on a mean line in each of the first three. They look nothing
alike: a line with scatter, a curve, a line with one point off it, and ten
points at one x with one point that makes the
slope. In the demo a point can be dragged. The far point of table III
moved down to the line of the other ten, (13, 8.5), gives r = 1.00; the
far point of table IV moved down to 7.0 gives r = 0.00; one point of
table I moved from (14, 9.96) to (14, 2.5) gives r = 0.23. A time series puts each value at its date and joins neighbours:
86 years have 360 or more measured days (1918–2009), from 8.0 °C (1980)
to 12.5 °C (1934), mean 10.3 °C. Whether they rise is a question for a
fit with an uncertainty, not for the eye.

### Misleading marks (slides 55–64)

The days of 20 °C or more in 2005–2009 were 96, 97, 96, 90 and 93. On an
axis from 88 the bars of 2006 and 2008 are 9 and 2 units long, 4.5 times
apart; the values are 1.08 times apart. Tufte's lie factor is the effect
shown divided by the effect in the data, each effect a change over its
starting value: shown (9 − 2) ÷ 2 = 3.5, in the data (97 − 90) ÷ 90 =
0.078, lie factor 45; from zero, 1.0. Tufte: "Lie Factors greater than
1.05 or less than .95 indicate substantial distortion" (E. R. Tufte, *The
Visual Display of Quantitative Information*, 1983, p. 57).

Ice days, days whose maximum stays below 0 °C, in 2003–2009: 58, 56, 65,
64, 46, 28, 53. Circles with the radius following the days give 2005
(65) twice the area of 2007 (46), where the count is 1.41 times: lie
factor 1.0 ÷ 0.41 = 2.4. A running total of the days of 25 °C or more
(32, 52, 84, 120, 160, 184, 203) never falls, though 2008 had 24 such
days against 40 in 2007: −40% in the data, +15% in the total, lie factor
−0.38. Since 2010 the file has an empty `TMAX` on many days, most of them
in winter (2015: 239 of 365 days measured, 41 of the 90 days of January,
February and December), so the ice days of incomplete years cannot be
compared with complete ones: 2003–2025: 58, 56, 65, 64, 46, 28, 53, 44,
27, 36, 39, 30, 8, 12, 17, 50, 21, 9, 38, 21, 9, 13, 17 (2025 to 24
August). The file has the mean temperature of every day of 2015: January,
February and December average 0.0 °C, against −3.7 °C in 2009, so 2015
was milder. But 24 days of 2015 have a mean below zero and no maximum, so
its ice days number between 8 and 32. From 30 August to 4 October 2022 no
maximum was recorded (36 days); a line joined across the gap shows about
22 °C on 15 September. The mean of that day is in the file, 12.6 °C; in
September the maximum is usually 4 to 7 °C above the mean.

The answer (slide 63): the mean, 10.4 °C, leaves out that there are two
kinds of day, winter near 1–2 °C and summer near 20–21 °C, and about half
as many days per degree between them (997 at 10–11 °C, of which April and
October give 576). The histogram shows it because each
choice was made on a number: the 42 439 unflagged values of 42 719; bins
of 1 °C, ten steps of the file; days per 1 °C on an axis from zero.

Why the dip lies at the mean: over a year the temperature swings about its
mean, like a pendulum, and passes the middle fastest. The best cosine of
period one year through the 42 439 values has an amplitude A = 13.35 °C.
Write T = A cos φ for the distance from the mean, with the angle φ growing
evenly in time. T changes by A sin φ for each step of φ, and at the mean
sin φ = 1, so one degree there takes 1 ÷ A of an angle, twice a year, out of
2π: a share of 1 ÷ (π × 13.35) = 2.4% per °C, 1012 of the 42 439 days. The
bin of the mean holds 997. At a turning point the cosine spends arccos(1 −
1 ÷ 13.35) ÷ π = 12% of the year within one degree. The days scatter about
the cosine by 4.6 °C, which spreads each turning point into a broad peak:
cosine and scatter together give two peaks of about 1350 days, at 1–2 and
19–20 °C, and 1100 between them. The record has more at 1–2 °C, 2016:
winter days gather just above 0 °C, probably because melting snow and ice
hold the air there.

??? info "For the lecturer"

    **Slide 56, with the room:** step 1, ask "How many times as many warm
    days had 2006 as 2008? Hands up for about the same, for twice, for
    four times or more." Count the hands aloud before step 2; ask one
    person who said "four times" what they looked at; then the numbers
    (97 and 90); then drag the axis from 88 to 0. `AxisStartBars` with
    `src="p07_warm_days"` (2005–2009: 96, 97, 96, 90, 93 days),
    `:start="88"`, `:stage` bound to the slide's clicks. From step 2 the
    readout gives the ratio of the two bars (4.5 times at 88, 1.08 at 0)
    beside the ratio of the two values (1.08).

    **Before the lecture:** run the student's prompt on the room's own
    chat tools (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine row of slide 34 if the answers
    differ; the three checks of slide 35 stay. Press ▶ once on slide 9 so
    that the browser's Python is loaded.

    **Slide 4, before the click:** the axes stand empty but for the mean.
    Half a minute for a sketch of the bars, then hands for "the tallest bar
    is near 10 °C" and two or three guesses of the number of days in the
    bin of the mean (997, 1 in 43). Then click.

    **Time:** the main path is 134.5 minutes by the notes.

    **Skip list, in this order:** slide 44 (Maunga Whau, 3 min), slide 30
    (label size, 1), slide 61 (the line through the gap, 1.5): 129 min
    without them. Slide 25 stays: it shows that the dip is not chance. Anscombe's tables
    (slide 52) stay: they are the check of r. Slide 48 stays: it defines
    the median and the quartiles.

    **Two demos have an optional second use:** slide 21 with the bars on,
    after slide 23 (5 of the first 6 bars reach 71.3, 133 of 200); slide
    12 with "a sample of 1500", after slide 25.

    **A Business School block** can take each part alone; slides 20–26
    and 33 (the expected count, the error bar, the pull, the LHCb figure)
    are the physics-specific run and fold together.

    **The demos' controls** (each has "reset" and one line of
    instruction at its foot; the audience's window follows the
    presenter's):

    - Slide 8: "next row", "all rows".
    - Slide 12: the bin widths 10 to 0.05 °C; "counts" / "density"; "all
      days" / "a sample of 1500"; "−30 to 40 °C" / "0 to 2 °C". A tap on a
      bar reads its count. The sequence of the note: 5, 1, 0.05, then "0
      to 2 °C"; at 0.05 °C on the whole range the bars merge, and the comb
      shows only after the last press. The readout counts the bins from
      the first one with a day to the last one and names that range: at
      1 °C 63 bins from −27 to 36 °C, one empty.
    - Slide 21: "draw again", "200 draws"; the bins 1–2, 20–21, 10–11 and
      31–32 °C; "bars".
    - Slide 40: the year (1952 to 2007 in steps of 5), "play" (about
      20 s), "linear" / "log". A tap on a bubble names the country and
      reads its three numbers; a tap on a continent's name dims the
      others.
    - Slide 42: "rainbow", "viridis", "diverging", "greys" for the two
      patches; "show the value" brings the grid, the colour bar, the
      dates and the values. "coldest", "warmest" or a tap on the grid leaves the
      patches and reads a week; "reset" brings them back.
    - Slide 44: "surface", "map", "turn"; a drag turns it.
    - For the Curious: slide 67, the month and "play"; slide 68, the
      window in days; slide 79, the views "above", "front", "side", a
      season under "months", "turn".

## Check yourself

1. Four of every five bins empty: the step of the file.
2. 0.039 per °C: 8329 ÷ 42 439 = 0.196, ÷ 5 °C.
3. From 210 to 240 days: 15 × 15 = 225.
4. About 2.2 bars below: (30 − 42) ÷ 5.5 = −2.2.
5. 20: bars of 4 and 8, shown (8 − 4) ÷ 4 = 1, in the data (84 − 80) ÷
   80 = 0.05.
6. Diverging, centred on 0.

## Paired seminar

[Seminar 6 · Visualisation](../seminars/seminar_06.md): Matplotlib on the
Vilnius file fetched in class: the lecture's prompt run live, then the
histogram in bins of 1 °C; 1500 days with error bars, the expected count
and a logarithmic axis; the summer of 2022 with its gaps on two panels;
142 countries on a linear and a logarithmic axis; then a problem: which
bin width and which chart tell a visitor how long to wait for the next
eruption of Old Faithful.
