# 7: Describing Data and Probability

Which numbers describe one column of a table, and which rows do they leave
out? The lecture answers on one file: the Palmer penguins, 344 adult birds
of three species on three islands of the Palmer Archipelago, Antarctica,
measured in 2007–2009. Their flipper lengths have two peaks and a mean of
200.9 mm between them. The lecture first checks the table with five rules,
each with a count; then builds the mean, the variance and the standard
deviation by hand on four bill lengths and on all 342; then counts
probabilities as shares of rows, draws birds at random to see a share
become a chance, writes P(A and B) as a product, and multiplies P(A) and
P(B) for independent events; and ends by splitting the table into groups,
where a mean of all birds turns out to be a weighted mean of the species,
and the sign of *r* turns.

The slides are schematic: tables, figures, demos, a formula with its
numbers. The section **Lecture notes** below says in full sentences what
the slides leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (the mark a file writes for
"unknown"); [Python and Environments](lecture_4.md) (the running total of
a loop; Python counts from 0); [Data Visualisation](lecture_6.md) (a
histogram and its bins; the median, a percentile, quartiles and the box
plot).
**Used later in:** [Uncertainty of a Measurement](lecture_8.md) (the
uncertainty of a mean; the product rule); A Signal on a Background, and
How a Collaboration Checks It (twenty looks; the product rule);
[Algorithms and Data Structures](lecture_12.md) (*N*, how many values); From a
Laptop to the Grid (signal and background counted in the 2 × 2 table);
Machine Learning: from a Threshold to a Language Model (the 2 × 2 table; a
weighted mean).

## What the lecture covers

1. **The data and the question** (slides 1–5): the Palmer penguins; 342 of
   344 birds measured, three species; what was measured on each bird.
2. **Checking a Table** (slides 6–12): how files mark a missing value; the
   NA cells of each column; why 11 rows have an NA; five checks, each with
   a count (demo); ATLAS data certified for physics (CERN).
3. **Centre and Spread** (slides 13–34): *i* and *x<sub>i</sub>*; the
   running total and Σ; the mean; deviations; each deviation as a square
   (demo); the variance; the variance of four bills drawn 100 000 times
   (demo); the root and the standard deviation; the same steps on all 342
   bills; the bills within one s (demo); the median; the mean and the median when one
   value is wrong (demo); percentiles and quartiles; the box plot (demo); the
   machine check.
4. **Counting a Probability** (slides 35–54): species as shares; P(A); one
   bird drawn at random, 10, 100 and 1000 times; two columns counted
   together; a condition makes the table smaller (demo);
   P(A | B); swapping the condition; a rapid test on 100 000 people and
   its three shares; the 663 who test positive (demo); P(A and B) as a
   product; independent events; probabilities
   multiply; five coin tosses each (with the room); powers of 31 ÷ 32;
   twenty looks at noise; at least one false find in *k* looks (demo).
5. **A Table Split into Groups** (slides 55–63): the mean of all birds
   from three species means; mean body mass on three islands, split by
   species (demo; a confounder); *r* on two scatter plots, the birds
   counted by the sides of the two means; bill depth against bill length by species
   (Simpson's paradox; demo); what must be ruled out before "A causes B"; the answer; the
   recap.
6. **For the Curious** (64–71), **Check Yourself** (72–78), Glossary and
   Symbols.

Five **Quick Check** slides (11, 25, 32, 54, 57) state a task; the
answer appears on a click.

## Mathematics used for the first time

| Notion | Slides | The number |
|--|--|--|
| *N*, how many values; *i*, which row; *x<sub>i</sub>*, the i-th value | 14–15 | N = 4; x<sub>4</sub> = 36.7 mm, row 5 of the file |
| Σ, the sum | 16–17 | 39.1 + 39.5 + 40.3 + 36.7 = 155.6 mm |
| *x̄*, the mean | 18 | 155.6 ÷ 4 = 38.9 mm; all 342: 15 021.3 ÷ 342 = 43.92 mm |
| a deviation, *x<sub>i</sub>* − *x̄* | 19 | +0.2, +0.6, +1.4, −2.2 mm; they add to 0 |
| *s²*, the variance | 20–22 | 7.20 ÷ (4 − 1) = 2.40 mm² (÷ 4: 1.80 mm²) |
| √, the root | 23 | √2.40 = 1.55, since 1.55² = 2.4025 |
| *s*, the standard deviation | 24 | 1.55 mm; all 342: 5.46 mm |
| P(A), a probability | 36–37 | P(Adelie) = 152 ÷ 344 = 0.44 |
| a share as the chance of one draw | 38 | 438 Adelie in 1000 draws, 0.438; 152 ÷ 344 = 0.442 |
| P(A \| B), a conditional probability | 39–42 | P(Adelie \| Dream) = 56 ÷ 124 = 0.45; P(Dream \| Adelie) = 56 ÷ 152 = 0.37 |
| P(A and B) = P(A \| B) × P(B), the product rule | 46 | 0.262 × 0.488 = 44 ÷ 344 = 0.128 |
| P(A) × P(B) for independent events | 47–51 | 0.495 × 0.438 = 0.217 against 73 ÷ 333 = 0.219; (31 ÷ 32)³⁰ = 0.39 |
| *p*, the probability of one look; (1 − *p*)<sup>k</sup> | 52–53 | 1 − 0.95²⁰ = 0.64 |
| the sides of the two means and the sign of *r* | 59, 60 | 107 on the same side, 235 opposite: −0.24 |
| a weighted mean | 56–58 | (151 × 38.79 + 68 × 48.83 + 123 × 47.50) ÷ 342 = 43.92 mm |

## Lecture notes

### The data and the question (slides 1–5)

The quote is from Laplace's *Essai philosophique sur les probabilités*
(1814), in the English translation by F. W. Truscott and F. L. Emory
(*A Philosophical Essay on Probabilities*, Wiley, 1902): "the theory of
probabilities is at bottom only common sense reduced to calculus". A
variant with "nothing but" circulates; the 1902 translation says "only".

The Palmer penguins were measured by Kristen Gorman and the Palmer
Station Long Term Ecological Research programme (K. B. Gorman, T. D.
Williams and W. R. Fraser, "Ecological sexual dimorphism and environmental
variability within a community of Antarctic penguins (genus
*Pygoscelis*)", PLoS ONE 9(3): e90081, 2014), and packaged as
`palmerpenguins` by Allison Horst, Alison Hill and Kristen Gorman (2020,
doi:10.5281/zenodo.3960218). The file is
`https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv`:
15 241 bytes, 344 rows and 8 columns (`species`, `island`,
`bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g`,
`sex`, `year`), SHA-256 `f204db2c…7a93`, the same on 17 and 21 December
2026. The package's README: "Data are available by CC-0 license". The
file writes `NA` for a value not known: 19 cells in 11 rows. Row 1 is
`Adelie,Torgersen,39.1,18.7,181,3750,male,2007`; row 4,
`Adelie,Torgersen,NA,NA,NA,NA,NA,2007`, is a bird with no measurement.

The 344 birds are a sample: the rows the table holds, of all the birds
that nest on the three islands. The paper says how they were chosen:
"When study nests were found at the one-egg stage, both adults were
captured to obtain blood samples used for molecular sexing and SI
analyses, and measurements of structural size and body mass." Species:
Adelie 152, Chinstrap 68, Gentoo 124.

The opening histogram counts the 342 flipper lengths in 13 bins of 5 mm
from 170 mm: 2, 6, 24, 45, 62, 51, 19, 19, 35, 36, 24, 11, 8. The peaks
are at 190–195 mm (62 birds: 47 Adelie and 15 Chinstrap) and 215–220 mm
(36, all Gentoo). The mean, 200.9 mm, lies between them, in the bin from
200 to 205 mm, which holds 19 of the 342 birds, 6%: 6 Adelie, 12 Chinstrap
and 1 Gentoo. Slide 5 shows the mean alone first, and the room draws the
bars it expects around it, mostly one peak; the birds follow on a click.
The mean is correct, and few birds are near it. The median is 197 mm.
The room's reasons for the two peaks, and its guess of the species that
fills the bin of the mean, stay open until slide 62.

The bill is measured along its upper ridge (the culmen), its depth as its
height at the base; flipper length in millimetres, body mass in grams.

### Checking a Table (slides 6–12)

A file marks a value it does not know in one of three ways: an empty
cell, a word (`NA`, `NaN`, `n/a`) or a number (`−999`, `9999`). The first
two cannot be added; a number can, and enters every mean without a
warning. The mark is found in the file or in its description, then
counted.

The `NA` of each column: none in `species`, `island` and `year`; two in
each of the four measurements, in rows 4 and 272; eleven in `sex`. That
is 19 cells in 11 rows; 333 rows have no `NA` at all, and 342 birds have
their four measurements.

The reasons are in the `Comments` column of the package's raw table,
`…/inst/extdata/penguins_raw.csv` (53 098 bytes, the same 344 birds in
the same order, 17 columns). Rows 4 and 272: "Adult not sampled." Rows 9,
10, 11 and 12: "No blood sample obtained." (rows 10 and 11 add "for
sexing"). Rows 48, 179, 219, 257 and 269: "Sexing primers did not
amplify." (row 48 adds "Not enough blood for isotopes."). Sex was read
from DNA in a blood sample. Rows 9–12 are the two adults of the nests N5
and N6 on Torgersen, both dated 9 November 2007: missing values come in
clusters. The nine birds without sex but with a mass weigh 4006 g on
average, against 4202 g for all 342.

A check is a rule with a count. Each rule is written from what a column
means, before the file is counted, and its count is written down, zeros
included:

| Check | The rule | Rows that break it |
|--|--|--|
| Completeness | a value in every cell | 11 rows (19 cells) |
| Validity | species and island each one of three names; sex `male` or `female`; year 2007, 2008 or 2009, the study's three seasons | 0, the `NA` aside |
| Uniqueness | no row twice | 0 |
| Consistency | a bird has all four measurements or none; its bill is longer than it is deep | 0; 2 birds have none; the smallest length − depth is 13.5 mm |
| Units | bill length 25–70 mm, bill depth 10–25 mm, flipper 150–250 mm, body mass 2000–7000 g | 0; found 32.1–59.6 mm, 13.1–21.5 mm, 172–231 mm, 2700–6300 g |

The limits of the Units rule are generous bounds around the size of an
adult penguin of these species, chosen so that a value in the wrong unit
falls outside: a mass typed in kilograms (3.75) or a flipper in
centimetres (18.1). The table has no bird id, so Uniqueness here means
that no two rows are equal in every column; the raw table has an id per
bird.

Slide 10 is a demo: the table of the five checks, and five buttons that
each plant one mistake in a copy of the file and count the five rules
again. Row 1's mass written in kilograms (3750 → 3.75): Units counts 1,
and the masses found run from 3.75 to 6300 g. Row 1 written twice (345
rows): Uniqueness 1. The eight `NA` measurements of rows 4 and 272
written −999: Completeness still 11 rows, now 11 cells (the `NA` of
`sex`); Units 2, with −999 the smallest value of all four columns;
Consistency 2, since −999 − (−999) = 0 is not a bill longer than deep,
and no bird is left with no measurement. Row 1's bill depth erased:
Completeness 12 rows (20 cells), Consistency 1 (three measurements of
four). `Adelie` typed `adelie` in row 1: Validity 1. The kilograms, the
double row and the lower-case name are each counted by one check; the
erased depth and the −999 by two. With the −999 Completeness counts
fewer cells than in the published file: a mark that is a number passes
the rule "a value in every cell".

The CERN link: ATLAS certifies its data before any analysis uses them.
Each part of the detector flags each luminosity block, a stretch of
data-taking of about one minute ("In general one LB corresponds to a time
period of 60 s"), and the blocks that pass every flag go into the Good
Runs List, the files every analysis reads. Of the proton–proton data
recorded at 13 TeV in 2015–2018, 95.6% were certified for physics (ATLAS
Collaboration, "ATLAS data quality operations and performance for
2015–2018 data-taking", JINST 15 (2020) P04003,
[arXiv:1911.04632](https://arxiv.org/abs/1911.04632), abstract, read on
21 December 2026). CMS publishes its lists of validated runs with its open
data, for example
[opendata.cern.ch/record/14211](https://opendata.cern.ch/record/14211).

### Centre and Spread (slides 13–34)

*i* numbers the rows that have a value, from 1 to N: the first five rows
of `bill_length_mm` are 39.1, 39.5, 40.3, `NA` and 36.7 mm, so row 5 of
the file is *i* = 4 and N = 4 (342 in the whole column). *i* is a label,
not a measurement; Python counts from 0. *x<sub>i</sub>* is the value of
row *i*: x<sub>1</sub> = 39.1 mm, x<sub>4</sub> = 36.7 mm.

The running total of a loop, `total = total + x`, gives 39.1, 78.6, 118.9,
155.6 mm. Σ, the Greek capital S, read "sum", writes it as one sign:
Σ x<sub>i</sub> adds x<sub>i</sub> once for each *i* from 1 to N. The mean
*x̄*, read "x bar", is the sum divided by the count: 155.6 ÷ 4 = 38.9 mm.

A deviation is a value minus the mean: +0.2, +0.6, +1.4 and −2.2 mm. The
deviations add to 0 for any values, because the mean is what makes them
balance; so their mean says nothing about the spread. Squared, they
cannot cancel: 0.04, 0.36, 1.96 and 4.84 mm², 7.20 mm² in all. The bird
2.2 mm below the mean gives 4.84 of the 7.20, two thirds. Moving the line
away from the mean makes the sum grow: 7.24 at 39.0 mm, 7.84 at 38.5, 8.64
at 39.5, 10.44 at 38.0, 12.04 at 40.0; it is smallest at the mean.

The variance *s²* is the squared deviations added and divided by N − 1:
7.20 ÷ 3 = 2.40 mm². Divided by N it would be 1.80 mm². The four values
lie closer to their own mean than to the mean of the whole column (the
sum of squares is smallest at their own mean), so dividing by N gives too
little on average; N − 1 makes up for it.

The check of N − 1 by drawing (slide 22, a demo): four bills drawn at
random from the 342, with replacement, the sum of their squared
deviations from their own mean divided by 4 and by 3, 100 000 times. The
demo's generator is mulberry32 with seed 8; each bill is the value at
place ⌊u × 342⌋ of the column, counted from 0, for the next number *u*
between 0 and 1. The first draw is 34.5, 45.7, 37.8 and 51.3 mm: mean
42.3 mm, sum of squares 173.6 mm², 43.4 mm² divided by 4 and 57.9 mm² by
3. Taken from 43.92 mm, the mean of all 342 bills, the squares of the same
four add to 183.8 mm², more than from their own mean; that holds in every
draw. The second, 45.2, 48.7, 46.1 and 36.7 mm, gives 20.3 and 27.0 mm²;
over the two draws the means are 31.8 and 42.5 mm². One draw says
little. After 1000 draws: 22.1 and 29.5 mm². After 100 000: 22.3 mm² and
29.7 mm². Here the
342 bills are all there is to draw from, so their own spread is the plain mean
of their squares from 43.92 mm, 29.72 mm². Divided by 3 the four-bill variance agrees
with it on average; divided by 4 it is 22.3 ÷ 29.72 = 0.75 of it, the
(N − 1) ÷ N = 3 ÷ 4 of For the Curious.

The root, √, is the side of a
square with that area: √2.40 = 1.55, since 1.55² = 2.4025. The standard
deviation *s* is the root of the variance, in the unit of the values:
1.55 mm. It measures the spread, how far data lie from their mean. In
centimetres the four bills give 3.89 cm, 0.0240 cm² and 0.155 cm: s
follows the unit, s² its square.

All 342 bills: Σ x<sub>i</sub> = 15 021.3 mm, *x̄* = 43.92 mm, the sum
of squared deviations 10 164.2 mm², divided by N 29.72 mm², by N − 1
29.81 mm², s = 5.46 mm. For four values the divisor changes the first
digit, for 342 the third. s is larger than for the four because the four
are Adelie of one island and the 342 are three species.

The meaning of s, counted: 204 of the 342 bills (60%) lie within one s of
the mean, between 38.46 and 49.38 mm; 336 (98%) within two s. The bills
in bins of 2 mm from 32 mm: 3, 19, 40, 38, 36, 31, 37, 44, 37, 39, 11, 5,
0, 2.

The median is the middle of the sorted values: as many below it as
above. With an even count it is the mean of the two in the middle: for
the four bills (39.1 + 39.5) ÷ 2 = 39.3 mm; for the 342, the 171st and
172nd, 44.4 and 44.5 mm, so 44.45 mm (mean 43.92 mm).

The body masses (all multiples of 25 g): N = 342, mean 4202 g, median
4050 g, s = 802 g. An outlier is a value far from the rest. One added
value of −999, a mark read as a number, gives 343 values, mean 4187 g,
median 4050 g, s 849 g. The heaviest bird, 6300 g, typed as 63 000 g
gives mean 4368 g, median 4050 g, s 3277 g. The band from mean − s to
mean + s is 3400–5004 g for the 342, 3338–5035 g with the −999 and
1090–7645 g with the 63 000: with the typing mistake it holds every
other bird. On the box plot of slide 31 the box stays 3550–4750 g in
both cases; the whiskers are 2700 and 6300 g with the −999 and 2700 and
6050 g with the 63 000, and the wrong value is the one point beyond them. The median does not move: it
reads a place in the sorted list. Whether an outlier is a mistake is found
in the source, not in the plot. The lightest bird typed as 270 g in place
of 2700 g: mean 4195 g, s 826 g; median and quartiles unchanged. On the box
plot the lower whisker moves to 2850 g, the next-lightest bird, and 270 g
lies beyond it.

A percentile is the value a given share of the way along the sorted list;
the quartiles are the 25th and 75th percentiles. The course's rule:
count share × N places along the sorted values; a whole number, halfway
between that value and the next; otherwise the next value up. For the
342 masses: 5% → 17.1 places, the 18th value, 3150 g; 25% → 85.5, the
86th, 3550 g; 50% → 171, halfway between the 171st and 172nd, 4050 g;
75% → 256.5, the 257th, 4750 g; 95% → 324.9, the 325th, 5650 g. Linear
interpolation, pandas' default, gives the same five values here. The box
plot draws the quartiles as a box, the median as a line, and whiskers to
the last values within 1.5 box lengths: the box is 3550–4750 g, 1200 g
wide, the fences 1750 and 6550 g, the whiskers 2700 and 6300 g; no mass
lies beyond them.

### The machine check (slides 33–34)

By kind ([Course map of the checks](../checks.md)): verification, the
count behind the mean (342); validation, what the 2 `NA` are taken to be.
The five checks of slide 10 set a table against rules written before
the count, which is verification, although one of them is named Validity
and such checks are often called data validation.

Run on 21 December 2026: Claude, told to answer as a chat assistant that
may run Python, given `penguins.csv`, in three new sessions, run 3 with a
smaller model than runs 1 and 2 ([how the runs were made](../checks.md#runs)). The question as a student
types it:

```text
What is the mean bill length?
```

The same question as a specification:

```text
The file penguins.csv has 344 rows; a missing value is written NA. Take
the column bill_length_mm (millimetres). Give its mean over the rows where
it is not NA, to two decimals, the number of rows used and the number left
out, and show the code.
```

All three runs used code on the file and answered 43.92 mm, and each said
that 2 rows are `NA` and that the mean is over the other 342. The
expectation of the brief (a mean with no count, a mean of the 333
complete rows, or a number from memory) did not happen. The slide shows
what did happen; the check still applies, since the count is what tells
the four means apart:

| The 2 `NA` are | Values in the mean | Mean |
|--|--|--|
| left out | 342 | 43.92 mm |
| set to 0 | 344 | 15 021.3 ÷ 344 = 43.67 mm |
| left out with every row that has any `NA` | 333 | 43.99 mm |
| read as −999, had the file used that mark | 344 | 37.86 mm |

Filling the two with their species' means (an Adelie and a Gentoo) gives
43.92 mm again and makes s smaller (5.454 against 5.460 mm). A script
that calls `dropna()` on the whole table before taking the mean gets the
third line without a word.

??? note "Run 1, as asked: the answer"

    The mean bill length is **43.92 mm**. That is 43.9219 before rounding.

    The file has 344 rows. Two of them have no bill length (they are marked `NA`), so I left them out and averaged the other 342. The script is at mean_bill.py.

??? note "Run 2, as asked: the answer"

    The mean bill length is **43.92 mm**.

    I took it from the `bill_length_mm` column of `penguins.csv`. The file has 344 rows, and 2 of them have no bill length (they show as `NA`). The mean is over the other 342 penguins: 43.9219 mm before rounding.

??? note "Run 3, as asked: the answer"

    The mean bill length is 43.92 mm (43.9219 to four decimals).

    I averaged the bill_length_mm column of penguins.csv across 342 penguins. Two rows have NA for bill length and were left out, so the file's 344 data rows give 342 values. No value failed to parse.

    The script is mean_bill.py.

??? note "Run 4, the specification in a fourth session: the answer"

    The mean of bill_length_mm over the rows where it is not NA is **43.92 mm**.

    - Rows in the file: 344
    - Rows used (value present): 342
    - Rows left out (NA): 2

    The unrounded mean is 43.9219298245614. I checked that 342 + 2 = 344. I used only the standard library, so there are no pandas or NaN-handling surprises. The script treats the literal `NA` (and an empty cell) as missing.

    ```python
    import csv, sys
    path = sys.argv[1]
    vals, na = [], 0
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            v = row["bill_length_mm"].strip()
            if v == "NA" or v == "":
                na += 1
            else:
                vals.append(float(v))
    print(len(vals) + na, len(vals), na, f"{sum(vals)/len(vals):.2f}", sum(vals)/len(vals))
    ```

    It printed `344 342 2 43.92 43.9219298245614`.

    The pandas equivalent is `s = pd.read_csv("penguins.csv", na_values="NA")["bill_length_mm"]`, then `round(s.mean(), 2)`, `s.notna().sum()` and `s.isna().sum()`.

The paths in the answers are shortened to the file names.

### Counting a Probability (slides 35–54)

A probability is the share of the rows where a statement is true:
P(A) = rows where A is true ÷ N, read "P of A". Species and island are
never `NA`, so N = 344: P(Adelie) = 152 ÷ 344 = 0.44, P(Chinstrap) = 0.20,
P(Gentoo) = 0.36. A probability lies between 0 and 1, and A and not A add
to 1: P(not Adelie) = 192 ÷ 344 = 0.56. The bin that holds the mean
flipper length has 19 of the 342 measured birds, so a bird drawn at random
lies there with probability 19 ÷ 342 = 0.06.

A share of rows is also the chance of one draw (slide 38). At random means
that each of the 344 birds has the same chance of being drawn; 152 of the
344 are Adelie. One bird is drawn, written down and put back, again and
again (mulberry32 with seed 8, each bird the row at place ⌊u × 344⌋ of the
file, counted from 0). The first ten are Adelie, Gentoo, Adelie, Gentoo,
Gentoo, Gentoo, Chinstrap, Adelie, Gentoo, Adelie: 4 of 10 Adelie, 0.40.
After 100 draws 45, 0.45; after 1000, 438, 0.438, beside the table's
0.442. The share of the first draws jumps, since one bird of two or three
is a large part; the share of a thousand moves little. A coin is a table
of two rows, heads and tails, drawn from again and again; the person who
tests positive on slide 44 is one draw from the 663 of the positive
column.

Two columns counted together give a table of counts:

| | Biscoe | Dream | Torgersen | all |
|--|--|--|--|--|
| Adelie | 44 | 56 | 52 | 152 |
| Chinstrap | 0 | 68 | 0 | 68 |
| Gentoo | 124 | 0 | 0 | 124 |
| all | 168 | 124 | 52 | 344 |

"And" is one cell: P(Adelie and Dream) = 56 ÷ 344 = 0.16. "Or" is a row
plus a column with the shared cell counted once: (152 + 124 − 56) ÷ 344 =
0.64.

A condition makes the table smaller. P(A | B), read "P of A given B",
counts only the rows where B is true: P(A | B) = rows where A and B are
true ÷ rows where B is true. On Dream: P(Adelie | Dream) = 56 ÷ 124 =
0.45, P(Chinstrap | Dream) = 68 ÷ 124 = 0.55, P(Gentoo | Dream) = 0. Among
the Adelie: on Biscoe 44 ÷ 152 = 0.29, on Dream 56 ÷ 152 = 0.37, on
Torgersen 52 ÷ 152 = 0.34. Swapping the condition changes the count below
the line: P(Dream | Adelie) = 0.37, not 0.45. P(Gentoo | Biscoe) = 124 ÷
168 = 0.74, but P(Biscoe | Gentoo) = 124 ÷ 124 = 1: every Gentoo of the
table lives on Biscoe.

The rapid test: the Cochrane review CD013705 of rapid antigen tests
(Cochrane Database of Systematic Reviews, 28 November 2025,
doi:10.1002/14651858.CD013705.pub4) gives, for people without symptoms
tested where testing was open to anyone, a sensitivity of 53.0% and a
specificity of 99.6%, and works the example of a prevalence of 0.5%. On
100 000 people: 500 infected, of whom 265 test positive and 235 negative;
99 500 not infected, of whom 398 test positive and 99 102 negative; 663
positive in all. Slide 43 shows the three rates first, and the counts on a
click, after the room has guessed. The table is a 2 × 2 table: four counts, the truth in
the rows and the test's decision in the columns, with margins labelled
"all". Efficiency (also called sensitivity, or recall) is the share of
true cases kept, read along the infected row: P(positive | infected) =
265 ÷ 500 = 0.53. The false-alarm rate is the share of non-cases kept,
read along the other row: P(positive | not infected) = 398 ÷ 99 500 =
0.004. Purity is the share of kept cases that are true, read down the
positive column: P(infected | positive) = 265 ÷ 663 = 0.40; the review
gives the same 40%. It is counted on slide 44 as the other two are, after
the room has guessed it; the demo of slide 45 then moves the share
infected. The base rate is the share with the condition before
any test, here 0.5%: 0.4% of 99 500 people is more people than 53% of 500.
Of the positive, those infected are the true positives, those not infected
the false positives. At 5% infected: 2650 true and 380 false positives, purity 0.87; at 0.1%:
53 and 400, 0.12; at 10%: 5300 and 360, 0.94. The first slider of the
demo has eight stops; the other four: 0.2%, 106 and 399, 0.21; 1%, 530
and 396, 0.57; 2%, 1060 and 392, 0.73; 20%, 10 600 and 320, 0.97. Counts
are rounded to whole people.

The product rule (slide 46) puts "and" and "given" together. The cell
Adelie and Biscoe holds 44 of the 344 birds, 0.128. Write the same
fraction with the 168 birds of Biscoe between: 44 ÷ 168 × 168 ÷ 344, where
the 168 is divided out and multiplied back in. The first factor is
P(Adelie | Biscoe) = 0.262, the second P(Biscoe) = 0.488, and 0.262 ×
0.488 = 0.128. No property of penguins was used, so for any two statements
about the rows P(A and B) = P(A | B) × P(B). For the Gentoo on Biscoe:
0.738 × 0.488 = 0.360 = 124 ÷ 344.

The same cell can be reached along the Adelie row: 44 ÷ 152 × 152 ÷ 344 =
0.289 × 0.442 = 0.128, which is P(Biscoe | Adelie) × P(Adelie). The two
products are equal, and dividing both by P(B) gives Bayes' rule: P(A | B) =
P(B | A) × P(A) ÷ P(B). With the three rates of the rapid test, 0.53 ×
0.005 ÷ 0.00663 = 0.40, the purity counted on slide 44; 0.00663 is the
share of all people who test positive, 663 ÷ 100 000.

Independent events: B says nothing about A, P(A | B) = P(A). Among the
333 birds with a known sex, 165 are female (0.50): 73 of 146 Adelie
(0.50), 34 of 68 Chinstrap (0.50), 58 of 119 Gentoo (0.49). Knowing the
species does not help guess the sex. If the two were exactly independent,
165 ÷ 333 × 119 = 59.0 of the Gentoo would be female; 58 are. Counts
scatter, so a counted share is never exactly equal to another; "close to" is as much as a table can
show. The equal sexes are how the birds were chosen, both adults of each
nest, a male and a female (172 nests of two birds in the raw table; in the
163 nests where both are sexed, one male and one female), not a fact
about penguins. Island and species are not independent: P(Gentoo) = 0.36,
P(Gentoo | Biscoe) = 0.74.

For independent events the product rule becomes shorter (slide 48): P(A | B)
is P(A), so P(A and B) = P(A) × P(B). Two cells of the penguin table show
when that may be written:

| A, B | counted | P(A \| B) × P(B) | P(A) × P(B) |
|--|--|--|--|
| female, Adelie (of 333) | 73 ÷ 333 = 0.219 | 0.500 × 0.438 = 0.219 | 0.495 × 0.438 = 0.217 |
| Adelie, Biscoe (of 344) | 44 ÷ 344 = 0.128 | 0.262 × 0.488 = 0.128 | 0.442 × 0.488 = 0.216 |

The third column gives the count in both rows, as the product rule always
does. In the last column P(A) stands in place of P(A | B): 0.495 for 0.500
in the first row, a gap of 0.002 in the product; 0.442 for 0.262 in the
second, and the product is 0.216 where 0.128 is counted, because the
species depends on the island: 44 of the 168 birds on Biscoe are Adelie,
152 of all 344. The first row is of the 333 birds with a known sex, so its
P(Adelie) is 146 ÷ 333 = 0.438, not 152 ÷ 344 = 0.442.

Two coin tosses have four outcomes, HH, HT, TH, TT, and heads twice is one
of the four: one toss does not change the next, and 1 ÷ 2 × 1 ÷ 2 = 0.25
(slide 50, after the room has tossed).

Five tosses give five heads with probability 1 ÷ 2 × 1 ÷ 2 × 1 ÷ 2 ×
1 ÷ 2 × 1 ÷ 2 = (1 ÷ 2)⁵ = 1 ÷ 32 = 0.031, and anything else with 31 ÷ 32 = 0.96875. People toss independently, so
each further person multiplies the chance that nobody has five heads by
31 ÷ 32: 0.969, 0.938, 0.909, 0.881, 0.853 for one to five people, 0.728
for 10, 0.530 for 20, 0.386 for 30. A power counts the factors:
0.969³⁰ = 0.39, so somebody in a room of 30 has five heads with
probability 0.61. On average a room of 30 holds 30 ÷ 32 = 0.94 people
with five heads.

The same steps with a look at noise: *p* is the probability of a false
find in one look, here 0.05. A look is another column, another group,
another threshold, another binning. In *k* independent looks, P(no false
find) = (1 − *p*)<sup>k</sup>: 0.95, 0.9025, 0.857 for one to three
looks, 0.488 for 14, 0.358 for 20; at least one false find: 0.05, 0.10,
0.14, 0.51, 0.64. From 14 looks on a false find is more likely than not;
for 50 looks, 0.92; for 10, 1 − 0.60 = 0.40. The demo's 1000 runs (its
generator, mulberry32 with seed 8, a fresh generator for each *k*) count
616 runs with a find at *k* = 20, 487 at *k* = 14 and 49 at *k* = 1:
0.62, 0.49 and 0.05 against the computed 0.64, 0.51 and 0.05. At
*k* = 20 the first run has its find in look 20, the second in look 5.

### A Table Split into Groups (slides 55–63)

A weighted mean counts each group as often as it has rows. The mean bill
length by species: Adelie 38.79 mm (151 birds), Chinstrap 48.83 mm (68),
Gentoo 47.50 mm (123). The plain mean of the three is 45.04 mm; weighted
by the birds, (151 × 38.79 + 68 × 48.83 + 123 × 47.50) ÷ 342 = 43.92 mm,
the mean of all 342 bills. The weighted sum is 15 020.2 mm, not 15 021.3,
because the three means are rounded; both give 43.92. A quick check:
(100 × 40 + 300 × 48) ÷ 400 = 18 400 ÷ 400 = 46 mm, not 44.

Mean body mass by island: Biscoe 4716 g (167 birds weighed), Dream 3713 g
(124), Torgersen 3706 g (51). Split by species: the Adelie weigh 3710 g on
Biscoe (44), 3688 g on Dream (56) and 3706 g on Torgersen (51), within
22 g; the Chinstrap on Dream 3733 g (68); the Gentoo, all on Biscoe,
5076 g (123). Biscoe's mean is high because 123 of its 167 birds are
Gentoo: (44 × 3710 + 123 × 5076) ÷ 167 = 4716 g, and Dream's (56 × 3688 +
68 × 3733) ÷ 124 = 3713 g. An island's mean is the weighted mean of its
species. The difference between the islands vanishes inside a species; it
does not reverse. Species is a confounder here: a third column that goes
with both columns compared, with the island and with the body mass.

*r* says how closely two columns follow a line: +1 on a rising line, −1
on a falling one, near 0 with no line. On these plots its sign can be read
from a count (slide 59). Draw the mean of each column as a line; a bird is on the same side of both
if both its values lie above their means, or both below, and on opposite
sides if one is above and the other below. Body mass and flipper length:
297 of the 342 birds on the same side, 45 on opposite sides, *r* = +0.87.
Bill depth and bill length: 107 and 235, *r* = −0.24. No bird lies exactly
on a mean. The two deviations multiplied are positive on the same side and
negative on opposite sides, and *r* adds these products; so a bird far
from both means counts more in *r* than a bird near them. In every plot of
this lecture the larger count has the sign of *r*; it does not have to: one
bird far enough from both means can outweigh several near them.

Bill depth against bill length again, now by species (slide 60). Over all
342 birds, with means 43.92 and 17.15 mm, 107 are on the same side and 235
opposite. Each species about its own two means:

| Species | Birds | Mean length, depth | Same side | Opposite | *r* |
|--|--|--|--|--|--|
| Adelie | 151 | 38.79, 18.35 mm | 93 | 58 | +0.39 |
| Chinstrap | 68 | 48.83, 18.42 mm | 55 | 13 | +0.65 |
| Gentoo | 123 | 47.50, 14.98 mm | 96 | 27 | +0.64 |
| added | 342 | | 244 | 98 | |

The same birds, and the count turns from 107 against 235 to 244 against
98: within every species a longer bill goes with a deeper one. The minus
over all birds comes from the means of the species. A Gentoo's bill is on
average 8.7 mm longer than an Adelie's and 3.4 mm shallower, so the step
from one cloud of points to the other goes down while each cloud goes up.
Simpson's paradox is a relation that reverses when the table is split into
groups; the confounder is again the species.

Cause means a change in one thing that brings a change in
another. Before "A causes B", rule out chance (twenty looks give a false
find with probability 0.64), a confounder (a third column that goes with
both columns compared: species goes with the island and with body mass,
and with bill length and with bill depth), and selection (which rows are
in the table: adults at study nests, in the egg stage; 2 of 344 not
measured). In an experiment the treatment is assigned at random, by
drawing lots, so a third column goes with it only by chance. Nobody assigned a bird to
an island or a bill to a bird: the table is an observation.

The answer (slide 62 shows the opening histogram in one colour, then by
species): flipper length 200.9 mm, s = 14.1 mm, from 342 of 344 birds.
By species: Adelie 190.0 mm (s 6.5 mm, 151 birds), Chinstrap 195.8 mm
(s 7.1 mm, 68), Gentoo 217.2 mm (s 6.5 mm, 123). The band from mean − s to
mean + s, 186.9–215.0 mm, holds 215 of the 342 birds, 63%. Within a
species s is 6.5 to 7.1 mm; over all 342 birds, 14.1 mm. The two
peaks of the opening histogram are two groups of species, and the mean of
all lies between them because it is their weighted mean: (151 × 190.0 +
68 × 195.8 + 123 × 217.2) ÷ 342 = 200.9 mm.

How much of the spread is species? The squares of the 342 deviations from
200.9 mm add to 67 427 mm². Taken inside each species, from the species'
own mean, they add to 14 953 mm²; the other 52 473 mm² are 151, 68 and
123 times the squared distance of each species' mean from 200.9 mm. So 78%
of the sum is the distance between the species, and 22% the spread within
them.

A condition turns the count around in the bin of the mean. Of all 342
birds 68 are Chinstrap, P(Chinstrap) = 0.20, the smallest of the three
shares; of the 19 birds from 200 to 205 mm 12 are, P(Chinstrap | 200 to
205 mm) = 12 ÷ 19 = 0.63, the largest.

### For the Curious (slides 64–71)

**Why N − 1.** For any draw of four bills the squares taken from the mean
of all 342, 43.92 mm, are the squares taken from the draw's own mean *x̄*
plus 4 × (*x̄* − 43.92)²: each deviation from 43.92 is the deviation from
*x̄* plus the same step *x̄* − 43.92, and the cross terms cancel because
the deviations from *x̄* add to 0. In the first draw of slide 22 that is
183.8 = 173.6 + 4 × (42.325 − 43.92)² = 173.6 + 10.2 mm². Over the 100 000
draws the means of the three parts are 118.86 = 89.12 + 29.74 mm². The
first, divided by 4, is the column's own 29.7 mm². The last part, which
squares from *x̄* lack, is one quarter of the first, 1 of N: what is left,
89.12, is three quarters, N − 1 of N, and 89.12 ÷ 3 = 29.7 again. The
quarter is counted here on the draws; that it is exactly 1 ÷ N on average
follows from how much the mean of N values scatters.

**The formula of *r*.** For the first four measured birds: lengths 39.1,
39.5, 40.3, 36.7 mm, mean 38.9 mm; depths 18.7, 17.4, 18.0, 19.3 mm, mean
18.35 mm. The products of the deviations: 0.07, −0.57, −0.49, −2.09 mm²,
sum −3.08 mm². s of the lengths 1.549 mm, of the depths 0.827 mm.
*r* = −3.08 ÷ (3 × 1.549 × 0.827) = −3.08 ÷ 3.843 = −0.80. Four birds of
one species; over all 151 Adelie *r* is +0.39. Four points say little.

**Bayes' rule.** P(infected | positive) = P(positive | infected) ×
P(infected) ÷ P(positive) = 0.53 × 0.005 ÷ 0.00663 = 0.40, the same as the
count 265 ÷ 663.

**Berkeley, 1973.** The table: P. J. Bickel, E. A. Hammel and J. W.
O'Connell, "Sex Bias in Graduate Admissions: Data from Berkeley", Science
187 (1975) 398–404 (pages as Crossref gives them; R's documentation
prints 398–403); R's `UCBAdmissions`, "Aggregate data on applicants to
graduate school at Berkeley for the six largest departments in 1973
classified by admission and sex", via Rdatasets,
`https://vincentarelbundock.github.io/Rdatasets/csv/datasets/UCBAdmissions.csv`
(590 bytes, 24 rows, 5 columns: `rownames`, `Admit`, `Gender`, `Dept`,
`Freq`; header `rownames,Admit,Gender,Dept,Freq`, row 1
`1,Admitted,Male,A,512`). No licence is stated for the data; Rdatasets:
"My understanding is that these datasets are free to re-distribute." The
counts add to 4526 applicants. The paper's whole study is a different
table: 12 763 applications to 101 departments, 8442 men (about 44%
admitted) and 4321 women (about 35%).

In the six departments, men 1198 of 2691 were admitted (44.5%), women 557
of 1835 (30.4%). By department, A to F:

| Dept. | men: applied | men: admitted | women: applied | women: admitted |
|--|--|--|--|--|
| A | 825 | 62.1% | 108 | 82.4% |
| B | 560 | 63.0% | 25 | 68.0% |
| C | 325 | 36.9% | 593 | 34.1% |
| D | 417 | 33.1% | 375 | 34.9% |
| E | 191 | 27.7% | 393 | 23.9% |
| F | 373 | 5.9% | 341 | 7.0% |
| all | 2691 | 44.5% | 1835 | 30.4% |

Women are admitted more often in A, B, D and F. Each overall rate is the
weighted mean of the six rates, weighted by applications: women (89 + 17
+ 202 + 131 + 94 + 24) ÷ 1835 = 557 ÷ 1835 = 30.4%; men (512 + 353 + 120
+ 138 + 53 + 22) ÷ 2691 = 1198 ÷ 2691 = 44.5%. The confounder is the
department each applicant chose: 51% of the men and 7% of the women
applied to A and B, the two departments that admit most. The plain means
of the six rates are 38.1% (men) and 41.7% (women).

**Severe COVID in Israel, 15 August 2021.** The counts as printed in
J. Morris's table of 17 August 2021 (Israeli Ministry of Health data;
[covid-datascience.com](https://www.covid-datascience.com/post/israeli-data-how-can-efficacy-vs-severe-disease-be-strong-when-60-of-hospitalized-are-vaccinated)):
severe cases 301 of 5 634 634 fully vaccinated (5.3 per 100 000) and 214
of 1 302 912 not vaccinated (16.4); under 50, 11 of 3 501 118 (0.3) and
43 of 1 116 834 (3.9); 50 and over, 290 of 2 133 516 (13.6) and 171 of
186 078 (91.9). Morris later added: "My original table had two typos --
the 91.9 was 90.9 and 2,133,516 was 2,170,563 … These were powerpoint cut
and paste typos, and did not affect the %, cases per 100k, or
effectiveness numbers." The counts as printed add to the table's totals
(3 501 118 + 2 133 516 = 5 634 634; 11 + 290 = 301) and give the printed
rates; 2 170 563 would give 13.4 per 100 000 and a total of 5 671 681. The
slide shows the counts as printed and says so. Age is the confounder: 38%
of the vaccinated are 50 or over (2 133 516 of 5 634 634), against 14% of
the not vaccinated (186 078 of 1 302 912), and severe disease is far more
common there; within each age group the vaccinated rate is the lower one.

??? info "For the lecturer"

    **Props:** a coin for each student (or a coin-toss page on a phone)
    for slide 49. Expected by room size, someone with five heads: 20
    people 0.47, 25: 0.55, 30: 0.61, 40: 0.72, 60: 0.85, 100: 0.96; on
    average 0.94 people with five heads in a room of 30. If nobody
    stands: (31 ÷ 32)³⁰ = 0.39, said aloud, then built up on slides 50 and
    51. No purchase is assumed; about 100 dice or a Geiger counter would
    add nothing this lecture needs.

    **The machine check:** run the student's prompt on the room's own chat
    tools before the lecture, with `penguins.csv` attached (the recorded runs used no chat
    product, and another tool may answer otherwise), and replace
    the machine's line of slide 33 if the answer differs (a mean with no
    count, or 43.99 mm from 333 rows). Slide 34 holds whatever the tools
    answer.

    **Skip list, in this order, with the minutes each gives back:** the
    slider presses of slide 45, keeping its opening state (1); slide 27
    (2.5); slide 9 (2); slide 53's last two presses, *k* = 14 and *k* = 1
    (1). Slide 30 is not on the list: the box plot of slide 31 and the
    quick check of slide 32 use its numbers.

    **Swaps:** *the admissions in place of the islands*: after slide 57,
    in place of slide 58, show slides 68, 69 and 70 (the Berkeley card 2
    min, the split 3 min, the weighted mean of six rates 2.5 min): 7.5
    min in place of 3, paid by the first three items of the skip list:
    131.5 min. *The vaccine table in place of the islands*: in place of
    slide 58, show slide 71 (3 min, the same as slide 58). On slide 61
    the confounder then reads the department, or age; slide 60 follows
    either.

    **A later start:** a session that begins at slide 35 needs slides 3,
    5 and 8 (the table, the 344 rows, the 2 birds not measured); slides
    55–63, the answer among them, also use the mean (slide 18) and s
    (slide 24).
    Slide 56 states the mean of all 342 bills with its division, so it
    does not lean on slide 26.

    **The Units rule (slide 10):** its four limits are generous bounds
    chosen before the count; no published table of adult sizes was
    opened for them. Name a field guide's ranges here if the room asks
    where they come from.

    **Demos:** eleven on the main path (slides 10, 20, 22, 27, 29, 31,
    40, 45, 53, 58 and 60) and two in For the Curious (69 and 71). Each has a reset
    button; the presenter's window and the room's show the same state.
    On slides 29 and 31 a value is dragged with the mouse; every other demo is
    worked with buttons and sliders. The components: `FiveChecks`,
    `MissSquares` (2027), `FourDraws`, `SpreadBand`, `MeanMedianDrag`
    (slides 29 and 31), `CountsTable`, `NaturalFrequencies`, `TwentyLooks`,
    `SimpsonSplit` and `SplitScatter`; their numbers
    are read from `data2027/p8*.json`, written by
    `figures/src/data2027/p8_08_describing_data_and_probability.py` (`p8` is
    the lecture's id, not its week).

## Check yourself

1. 43.67 mm: 15 021.3 ÷ 344; the zeros add nothing to the sum and two to
   the count.
2. 1.63 mm: squared deviations 4, 0, 0, 4; 8 ÷ 3 = 2.67 mm²; √2.67 = 1.63.
   1.41 divides by 4.
3. The median: the heaviest bird stays the heaviest. The mean goes from
   4202 to 4368 g; s and the sum change too.
4. 0.55: 68 ÷ 124. 0.20 is P(Chinstrap); P(Dream | Chinstrap) = 1.
5. 0.23: 1 − 0.95⁵ = 1 − 0.77. 0.25 counts the runs with two finds twice.
6. Most birds on Biscoe are Gentoo: 123 of 167, 5076 g on average; an
   Adelie weighs the same on both islands.

## Paired seminar

[Seminar 7 · pandas](../seminars/seminar_07.md): the penguin table read
from its address with pandas, its `NA` counted per column; the lecture's
machine check run live and the mean for each count; the five checks as
lines of pandas; a summary table by species; a table of counts and its
conditional shares, and *r*; then a problem: was the ozone over New York
in the summer of 1973 higher on hot days, checked against a script an LLM
wrote and six mistakes planted in it.
