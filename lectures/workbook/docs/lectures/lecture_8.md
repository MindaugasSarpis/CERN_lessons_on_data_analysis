# 8: Uncertainty of a Measurement

What does a ± say, and what can it not say? The lecture answers on two
records. Michelson's 100 measurements of the speed of light, 1879, give a
mean of 299 852.4 ± 7.9 km/s, which lies 118 to 152 km/s above the speed of
light in air, depending on the route to that value. Rutherford and Geiger's
counts of α particles, 1910, show that a count scatters by about its square
root. From the counts the lecture builds n ± √n, the ± of a share and of a
rate, and the ± of a calculated number by a nudge; then the Gaussian and its
areas; then the ± of a mean, s ÷ √N, from the rule that independent
uncertainties add in squares; then what no ± from scatter shows, an offset
shared by every run; and last, two measured numbers compared and combined.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Data Visualisation](lecture_6.md) (a histogram and an error bar
read off a figure); [Describing Data and Probability](lecture_7.md) (the
mean and the standard deviation).
**Used later in:** [Fitting by Gradient Descent](lecture_9.md) (the
uncertainty of each point, the pull, χ²); A Signal on a Background, and
How a Collaboration Checks It (√n per bin, significance, statistical
against systematic); From a Laptop to the Grid and Machine Learning: from
a Threshold to a Language Model (the ± of a share).

## What the lecture covers

1. **The data and the question** (slides 1–6): Michelson's 100
   measurements; their mean more than 100 km/s above the speed of light in air; the mean
   and s of four runs; the spread of 100 runs and the uncertainty of their
   mean.
2. **Counts** (slides 7–19): Rutherford and Geiger's 2608 intervals, by
   their number of particles; doubles in ten rolls of two dice (with the
   room); s of the counts; a count scatters by about its root; counts
   simulated for a chosen mean (demo); n ± √n; what an error bar shows; a
   share and its ±; from a count to a rate; the ± of the mean interval by a
   nudge (demo).
3. **The Gaussian** (slides 20–26): z; the height of the curve and of the
   histogram one, two, three widths out, μ and σ (demo); the height of the
   top; the area between −z and +z (demo); the areas counted on the 100
   measurements.
4. **The ± of a Mean** (slides 27–41): the four sums of two deviations;
   the uncertainty of a sum as the long side of a triangle (demo);
   independent uncertainties add in squares; two runs added, and the rule
   checked on 50 pairs of the file; the sum of N; s ÷ √N; the machine
   check; 1000 means drawn at random (demo); what ± one standard error
   means (demo); the distance from the reference in standard errors; five
   blocks of twenty runs, as measured, shuffled and by day (demo), and the
   scatter of their means; the machine's ± checked; writing a result.
5. **An Offset** (slides 42–44): statistical and systematic uncertainty;
   the ± and the offset as runs are added (demo).
6. **Comparing Two Measurements** (slides 45–53): the difference of two
   measured numbers in uncertainties; the share of cases beyond |z|; the
   Higgs boson mass measured twice in 2012 (CERN); two measurements of one
   quantity combined (demo); the first 20 runs against the other 80;
   statistical and systematic ± with four times the data; the answer to
   the opening question; the recap.
7. **For the Curious** (slides 54–66), with the root of a count derived
   from the squares rule (62, 63); **Check Yourself** (67–75), Glossary and
   Symbols.

Four **Quick Check** slides (17, 26, 50, 51) state a
task; the answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the records pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| a count n and its ± √n | 12–15 | 10 097 ± 100 particles |
| the ± of a share, √n ÷ N | 16 | 57 ÷ 2608 = 2.19 ± 0.29% |
| a fixed factor; relative uncertainty | 18 | 0.5162 ± 0.0051 per s, 1.0% |
| propagation by a nudge | 19 | 1.937 ± 0.019 s |
| z, a distance in widths | 21 | (1070 − 852.4) ÷ 79.0 = +2.75 |
| e and the Gaussian's heights | 22 | 0.607, 0.135, 0.011 at z = 1, 2, 3 |
| μ, σ; the height of the top | 22, 23 | 25.2 values per bin |
| the areas 68.3, 95.4, 99.7% | 24, 25 | 67, 97, 100 of the 100 runs |
| σ₁, σ₂: adding in squares | 28–31 | √(3² + 4²) = 5; √(79.0² + 79.0²) = 111.7 km/s |
| σ<sub>x̄</sub> = s ÷ √N, the standard error | 32, 33 | 79.0 ÷ √100 = 7.9 km/s |
| c, z against a reference | 37 | 117.9 ÷ 7.9 = +14.9 |
| σ<sub>stat</sub>, σ<sub>syst</sub> | 43 | 7.9 (15) km/s; Michelson's systematic ± 45 km/s (of his ± 51) |
| x̄₁, x̄₂: two means compared; \|z\| | 46, 47 | 0.2145 ÷ 0.0771 = +2.8; 0.5% |
| the weighted mean, weights 1 ÷ σ² | 49 | 125.69 ± 0.42 GeV |
| √n from the squares rule (For the Curious) | 62, 63 | doubles: 1.18; particles: √3.87 = 1.97 |

## Lecture notes

### The data and the question (slides 1–6)

Michelson measured the speed of light at the US Naval Academy, Annapolis,
from 5 June to 2 July 1879, with a rotating mirror: a flash went from the
turning mirror to a fixed mirror 1986.23 feet (605.4 m) away and back, and
in that time the turning mirror moved on by a small angle, read on a
micrometer. Each of the 100 values is one "set" of ten readings ("This
was repeated till ten observations were taken, when the mirror was
stopped, temperature noted, and beats counted. This was called a set of
observations."). His report is part III of the Astronomical Papers of the
American Ephemeris and Nautical Almanac, vol. 1 (1882), pp. 109–145, with a
note by Simon Newcomb dated 20 February 1880; the text and table are on
Project Gutenberg (ebook 11753). `morley.csv`,
R's copy, has the columns `Expt`, `Run` and `Speed`, the speed in km/s
minus 299 000; its 100 values equal, row by row, the column "Velocity of
light in air" of Michelson's table. The file does not say that the
speeds are in air.

The `Expt` column numbers five blocks of 20 runs in a row. They are not
five experiments of Michelson's: S. M. Stigler divided the 100
measurements, in time order, into five sets of 20 for a paper of 1977
(HistData's help page). R's help page for `morley` does call them "five
experiments"; Michelson's table has no such division. Two block boundaries fall between two sets of the
same day (13 and 17 June).

The file holds speeds in air, so it is compared with the speed of light in
air, reached by three routes. (1) 299 734.5 km/s is what R's MASS and
HistData packages give with the same data: "The currently accepted value, on
this scale of measurement, is 734.5" (MASS); "arrived at by taking the
'true' speed of light in a vacuum to be 299,792.5 km/sec, and adjusting for
the velocity in air" (HistData). The DASL data library reports that
S. M. Stigler (1977) reached it by applying the corrections used by
Michelson; the steps are in none of the sources read for this lecture, and
Stigler's paper itself was not read. (2) *c* divided by 1.00027, how many times
slower light travels in air at 24.7 °C, the mean temperature of Michelson's
table (76.4 °F; Ciddor's formula, green light), is 299 712 km/s. Michelson's
own step between air and vacuum was 80 km/s, and *c* − 80 is 299 712.5: the
two agree within 1 km/s. (3) Michelson takes
75.6 °F as the average temperature of his experiments (the mean of his
table's column is 76.4 °F), so his instruments were 13.1 °F warmer
than the temperature he corrects them to, 62.5 °F. For the expansion of his
micrometer screw, brass scale and steel tape he multiplied the final result
by 1.00004, + 12 km/s; the 100 values in the file lack this. On the file's
scale light in air is therefore 12 km/s lower still, 299 792.5 − 80 − 12 =
299 700.5 km/s. Routes 2 and 3 are the same speed of light in air, without
and with that correction; only the first differs from them for a reason not
found. The mean of the file lies 117.9, 140.4 and 151.9 km/s above the
three. The lecture computes z with the first, the highest, because it gives
the smallest distance: 14.9 standard errors of 7.9 km/s, or 7.7 of 15.4; the
other two give 17.8 and 19.2 (9.1 and 9.9). *c* in vacuum, 299 792.458 km/s,
is not on the file's scale; the distance to it, 59.9 km/s or 7.6 standard
errors (3.9), mixes air and vacuum. The conclusion is the same for each of
the four: scatter alone does not explain the distance. Michelson's own value
in vacuum was 299 944 ± 51 km/s (299 852 + 12 for his instruments + 80 for
the air), 151.5 km/s above *c*, 3.0 of his own ±.

The four runs of slide 5: 850, 740, 900, 1070; mean 890.0; deviations −40,
−150, +10, +180; their squares add to 56 600 (km/s)²; divided by 3,
18 866.7; s = 137.4 km/s. On all 100: mean 852.4, s = 79.0 km/s, and the
mean is quoted ± 7.9 km/s. The bins of slide 6 (50 km/s from 600 km/s)
hold 1, 1, 6, 12, 27, 28, 10, 11, 3, 1 runs.

### Counts (slides 7–19)

Rutherford and Geiger (with a note by H. Bateman), Philosophical
Magazine 20 (1910) 698–707: "The source of radiation was a small disk
coated with polonium, which was placed inside an exhausted tube, closed at
one end by a zinc sulphide screen. The scintillations were counted in the
usual way by means of a microscope on an area of about one sq. mm. of
screen." Each flash was "recorded on a chronograph tape by closing an
electric circuit by hand"; the counting took 5 days, and the tape was read
off in intervals of 7.5 s. The paper does not say which of the two
counted. The table (p. 701) adds four parts; its totals are 2608 intervals
and 10 097 particles, a mean of 3.8715 per interval and 326 min in all.
The open scan is on Zenodo (record 1430880, CC0). The paper notes that the
bar at 4 particles is "nearly 5 per cent. larger than the theoretical":
532 against 508.

The dice (slide 10): a double has a chance of 1 in 6, so ten rolls give 1.67
doubles on average. The shares of 0, 1, 2, 3 and 4 or more doubles are 16.2,
32.3, 29.1, 15.5 and 7.0%. One student's count scatters by √(10 × 1/6 × 5/6)
= 1.18, a little under √1.67 = 1.29 (derived in For the Curious, slide 62). On slide 12 the s
of the room's own counts is worked out on the board by the steps of slide
11: with 30 students, and "4 or more" taken as 4, it comes out at 1.15 give
or take 0.15. With a much smaller chance per try the factor √(1 − chance)
goes to 1 and the scatter is the root of the count: polonium atoms are many,
and each decays in a 7.5 s interval with a tiny chance.

s of the 2608 counts (slide 11): each row of the table stands for many
equal intervals, so its squared distance from 3.8715 is counted that
many times: 57 × 3.8715² = 854.3, 203 × 2.8715² = 1673.8, …; the 15 rows add
to 9636.0; ÷ 2607 = 3.696; s = 1.92. The root of the mean is 1.97.

The simulation (slide 13) splits each interval into 100 000 moments and
lets a particle appear in each with a chance of mean ÷ 100 000. Its
average over many sets is the expected number of intervals with each
count; Poisson's expression (For the Curious) gives the same numbers
without simulating. Over 100 000 simulated sets the bar at 4 averages
508.4; between sets it scatters by 20 (√(508.4 × (1 − 508.4 ÷ 2608))).
The two sets the demo shows have 537 and 512 intervals at 4 particles,
beside the 532 of the table, and s = 1.92 and 1.93. With a mean of 100 a
set has s = 10.05, with 16 it has 4.01, with 1 it has 1.00.

Why the root stands in for the scatter (slide 14): a single count is the
only estimate of its own mean, and a count scatters by the root of its
mean. The same rule gives the ± of each bar of a histogram. Eight of the
twelve bars from 0 to 11 reach the expected line within ± √n, as two in
three should.

The lower part of slide 15's figure gives the distance of each count from
the expected line in units of its own bar, (count − expected) ÷ √count:
+0.4, −0.5, −1.2, 0.0, +1.0, +0.7, +1.2, −0.1, −3.4, −0.4, −0.4 and 0.0 for
0 to 11 particles (at 4 particles 1.02, so the bar just misses the line).
The far one is at 8 particles: 45 intervals against 68.0 expected. A bar of
√45 = 6.7 is itself too short because the count came out low; in units of
the root of the expected number, √68.0 = 8.2, the distance is −2.8. The
counts at 12, 13 and 14 particles are 0, 1 and 1 against 1.3, 0.4 and 0.1
expected, together 2 against 1.8. They have no number in the figure: the bar
of a count of 0 has no length, and with less than about one interval
expected ± √n describes nothing.

A share (slide 16): with N fixed by the experiment, only n scatters, so
the share n ÷ N carries √n ÷ N. The full rule has a further factor
√(1 − share), which matters only for a large share. A rate (slide 18):
10 097 ± 100 particles in 19 560 s, the time taken as exact: 0.5162 ±
0.0051 per s, 1.0% either way. The mean interval between particles is
1 ÷ rate (slide 19). A nudge is a small push of an input, made to see how
far the output moves; pushed by the input's own ±, it carries the ± through
the calculation (propagation). The room guesses the ± first; then moving
the rate by its ± moves the interval from
1.9372 s to 1.9183 and to 1.9566 s, by −0.0189 and +0.0194 s (the
differences of the intervals as the demo prints them, to four decimals),
1.937 ± 0.019 s. With a ± of 0.05 per s, ten times larger, the two changes
differ (−0.171, +0.208 s): the curve bends, and one ± no longer describes
the result. At a rate of 0.2 per s the same ± of 0.0051 moves the interval
by −0.124 and +0.131 s: the curve is steeper there.

### The Gaussian (slides 20–26)

z counts how many widths a value lies from the centre, with its sign:
(1070 − 852.4) ÷ 79.0 = +2.75. The histogram of the 100 runs has one peak
and falls off alike on both sides: 28 runs in the bin of the centre, 12 and
10 one width out, 1 and 3 two widths out, 1 and 1 three out. The curve laid
on it has its centre μ at the mean, 852.4, and its width σ equal to s,
79.0 km/s: Greek letters for the curve, Latin for the data. Its height, as
a share of its top, is e<sup>−z²/2</sup>: 0.607 at z = 1, 0.135 at 2,
0.011 at 3 (the demo of slide 22 draws these points). e = 2.718… is a
fixed number, as π is. A wider curve has a lower top: 39.9 values per bin
for σ = 50 km/s, 13.3 for 150. The factor 1 ÷ (σ √(2π)) in front
makes the whole area 1; times 100 values and a bin of 50 km/s it gives
25.2 values in the top bin of the 100 runs (28 in the file). One width out
the curve gives 15.3; a bin's number is a count and scatters about it by
√15.3 = 3.9, so the file's 12 and 10 lie 0.8 and 1.4 roots away. The areas
between −z and +z belong to z, not to the unit: 68.3% for z = 1, 95.4%
for 2, 99.7% for 3, 95.0% for 1.96. Counted on the file: 67, 97 and 100 of
the 100 runs.

### The ± of a mean (slides 27–41)

Two independent deviations of ±3 and ±4, each high or low by the toss of a
coin, give four sums: +7, −1, +1, −7. The mean of their squares is 25: a
typical sum of 5, not 7. In general (first + second)² = first² + second² +
2 × first × second, and the middle term averages zero when the two do not
depend on each other: independent uncertainties add in squares. Two runs
added scatter by 79.0 × √2 = 111.7 km/s.

Slide 31 tests that on the file. With the 100 runs in a shuffled order, 50
sums of two scatter by 111.7 km/s, the rule's number to the digit, which is
luck: 50 sums give their scatter only roughly. Over 1000 shuffled orders it
is 111.8 give or take 8, from 85.5 to 131.6. With the runs paired as they
were measured, 1 and 2, 3 and 4, the 50 sums scatter by 137.0, more than in
any of the 1000 shuffled orders. The table "The Squares Rule Written Out"
(For the Curious) shows where the difference sits: averaged over the 50
pairs (÷ 49) and rounded to tens, first² + second² is 12 550 (km/s)² for
neighbours and 12 610 for the shuffled pairs, but 2 × first × second is
+6220 for neighbours and −140 for the shuffled ones; 12 550 + 6220 = 18 770
= 137.0². Neighbouring runs tend to lie on the same side of the mean: they
are not independent.

N independent runs added scatter by s √N; the mean, the sum divided by N,
by s √N ÷ N = s ÷ √N: 7.9 km/s for 100 runs. That is the standard error of
the mean. Four times the runs halve it: 400 runs give ± 4.0 km/s.

A count is a sum too, so the same rule gives its root (For the Curious, slides 62 and 63).
Count a roll of two dice as 1 for a double and 0 for none. Its mean is 1/6.
One roll in six lies 5/6 above it, five in six lie 1/6 below; the mean of
the squares is 1/6 × (5/6)² + 5/6 × (1/6)². Both terms hold 1/6 × 5/6, and
what is left of them, 5/6 + 1/6, is 1, so the mean of the squares is 1/6 ×
5/6 = 0.139: chance × (1 − chance), whatever the chance. Ten independent
rolls add ten of these: 1.39, and the root is 1.18 doubles. For the α
particles each interval is 100 000 moments, each with a particle by a chance
of 3.8715 ÷ 100 000 = 0.0000387. One minus that chance is 0.99996, so the
mean of the squares of one moment is the chance itself, and 100 000 of them
add to 3.87: the mean count. The root of the mean count, 1.97, is therefore
the scatter; the table has 1.92. This is why a count n carries ± √n, and why
the rule needs events that are rare in each moment and independent.

Drawn at random from the 100 runs, 1000 means of N = 1, 4, 16 and 100
scatter by 80.6, 38.9, 19.1 and 7.90 km/s, beside s ÷ √N = 79.0, 39.5, 19.8
and 7.90 (slide 35). Drawing the measured values again with replacement and
reading the spread of the recomputed number is called the bootstrap; it
needs no formula, so it also gives the ± of a median. An interval of ± one
standard error holds the long-run mean in about two repetitions of three. In
the demo of slide 36, 40 of the first 50 intervals hold it, more than the 34
expected, and 35 of the next 50; the 40 sets of 50 hold it between 27 and 42
times, and all 2000 intervals 1368 times, 68.4%. With ± two standard errors
1923 of the 2000 hold it, 96.2% beside the Gaussian's 95.4%: these 2000
means scatter by 17.2 km/s, a little less than the 17.7 used for the ±.

The z of the mean against the highest of the three values for light in air
is 117.9 ÷ 7.9 = +14.9: far beyond anything scatter gives. The five blocks of 20 runs answer part of
it: their means, 909.0, 856.0, 845.0, 820.5 and 831.5, scatter by
34.4 km/s, twice the 17.7 expected for 20 independent runs; the 81 means of
any 20 neighbouring runs scatter by 32.4. The same 100 values in a
shuffled order give block means that scatter by 18.1, 13.2 and 9.4 km/s
(the three orders of slide 38's demo); over 1000 shuffled orders the
scatter is typically 17.4 km/s, and one order of the 1000 reaches 34.4.
Runs close in time share
something (the setting of the apparatus, the air, the observer's eye), so
the 100 runs are not 100 independent values. Taking the five block means
as five values gives ± 15.4 km/s, and z = 7.7.

Michelson's table gives the date of every run, so the demo can also sort
the runs by day: 18 days with 1 to 10 runs each. Within a day the runs
scatter by 62.5 km/s about the mean of the day. If the days shared nothing,
the mean of a day with n runs would lie within 62.5 ÷ √n of 852.4 about two
times in three, and beyond three times that in 3 cases of 1000. Four of the
18 days lie beyond 3: 9 June (958.0 km/s, 5 runs, z = +3.8), 12 June
(740.0, 3 runs, −3.1), 13 June (940.0, 10 runs, +4.4) and 21 June (791.0,
10 runs, −3.1). Runs of one day share something that changes from day to
day.

The step from 7.9 to 15.4 is a factor of 34.4 ÷ 17.7 = 1.95. The Particle
Data Group does the same with an average whose inputs scatter more than
their own ± allow: "We increase our quoted error … by a scale factor S"
(Review of Particle Physics 2024, introduction, section 5.2.2), where S is
this ratio written with χ², a sum that the lecture on fitting explains.

### The machine check (slides 34 and 40)

By kind ([Course map of the checks](../checks.md)): verification, the
mean and ± 7.9 km/s again by hand; validation, whether 100 runs count as
100 independent values (the blocks say no: ± 15), what a block is, and a
reference on the file's own scale, in air.

The question as a student types it: "Here is `morley.csv`, Michelson's
measurements of the speed of light. What is the speed of light from these
100 measurements, with its uncertainty?", with `morley.csv` given. Run
on 22 December 2026 in three new sessions of Claude, told to answer as a
chat assistant that may run Python, run 3 with a smaller model than runs 1
and 2 ([how the runs were made](../checks.md#runs)).
All three ran code. The expected failure, a bare ± 8 read as the whole
uncertainty, did not happen: all three found the blocks' scatter and gave
± 15 as the more honest ±. All three called the blocks "5 experiments",
which the file does not say, and compared the mean with the speed of light
in vacuum, while the file holds speeds in air.

| Run | Result | The blocks | Compared with |
|--|--|--|--|
| 1 | 299 852 ± 8 km/s, "too optimistic"; ± 15 "between-experiment-aware" | "5 experiments of 20 runs", ANOVA F = 4.29, p = 0.003, "a shared systematic error per experiment" | 299 792.458: "about 60 km/s too high", 7.6 standard errors naive, about 4 with ± 15 |
| 2 | 299 852 ± 8 km/s; "a more honest uncertainty is about ± 15" | the same ANOVA; a 95% interval of ± 43 (t, 4 degrees of freedom) | the same: 7.6 and about 4 |
| 3 | 299 852 ± 15 km/s; ± 8 "too optimistic" | the same ANOVA; ± 43 for 95% | "about 4 standard errors away" |

Runs 2 and 3 widen ± 15.4 to ± 43 for 95%. With only five block means,
their s is itself uncertain, and the t-distribution with 5 − 1 = 4 degrees
of freedom allows for that: 95% lies within 2.78 standard errors, not
1.96, and 2.78 × 15.4 = 43. The lecture does not use t.

The answers in full:

??? note "Run 1"
    From the 100 measurements, the speed of light comes out as
    **299,852 ± 8 km/s** (mean ± standard error). The 8 is only the
    statistical part, and I'd call it too optimistic. The
    between-experiment-aware uncertainty is about ±15 km/s.

    The file doesn't say what the `Speed` column means. These are the
    standard Michelson data from R's `morley` set, where `Speed` is km/s
    minus 299,000. I assumed that, so a value of 850 means 299,850 km/s.

    **Simple analysis, treating all 100 as one sample**: the mean of
    `Speed` is 852.4, the standard deviation is 79.0 and the median is
    850. The standard error is 79.0 / √100 = 7.9. That gives 299,852.4 ±
    7.9 km/s. A 95% interval is about ±15.7, so roughly 299,837 to
    299,868 km/s. The file has no missing values or duplicates. The range
    is 620 to 1070, so there are a few high and low outliers, but the
    median agrees with the mean.

    **Why ±8 is too optimistic.** The 100 measurements are 5 experiments
    of 20 runs each, and the experiments don't agree with each other
    (means 909.0, 856.0, 845.0, 820.5, 831.5; standard deviations 104.9,
    61.2, 79.1, 60.0, 54.2). An ANOVA across experiments gives F = 4.29
    and p = 0.003, so the differences between experiments are real.
    Experiment 1 is the high one. That means a shared systematic error per
    experiment, and the 100 runs are not independent. A standard error
    treating them as independent understates the uncertainty. Using the
    scatter of the five experiment means instead, the standard error is
    15.4 km/s. The result is then 299,852 ± 15 km/s.

    **Compared with the modern value.** The modern value is 299,792.458
    km/s. Michelson's result is about 60 km/s too high. That is roughly
    7.6 standard errors on the naive ±7.9 and about 4 on the ±15 version.
    The difference is a systematic bias in the apparatus or method, not
    statistical noise. It also shows that the statistical uncertainty
    alone misses most of the real error.

??? note "Run 2"
    From these 100 measurements the speed of light is 299,852 ± 8 km/s
    (standard error, 1 sigma). A more honest uncertainty is about ± 15
    km/s, because the five experiments disagree with each other.

    **Units.** The `Speed` column in `morley.csv` is km/s with 299,000
    subtracted, as in the standard Michelson-Morley dataset. A value of
    852.4 means 299,852.4 km/s.

    **Simple estimate, treating all 100 values as independent**: mean
    852.4, so 299,852.4 km/s; sample standard deviation 79.0 km/s;
    standard error 79.0 / √100 = 7.9 km/s; 95% interval about ±15.7 km/s,
    so 299,837 to 299,868 km/s; median 850, so the mean is not being
    pulled much by outliers. The range is 620 to 1070.

    **Why the ±8 is too small.** The 100 values are 5 experiments of 20
    runs each, and the experiments differ more than chance allows (the
    same five means and standard deviations as run 1). A one-way ANOVA
    across experiments gives F = 4.29, p = 0.003. Experiment 1 is high and
    noisier than the rest. The runs inside an experiment share setup
    conditions, so they are not fully independent.

    **More defensible uncertainty.** Treat the 5 experiment means as the
    independent units. Their spread is 34.4 km/s, so the standard error of
    the grand mean is 34.4 / √5 ≈ 15.4 km/s. A 95% interval using a
    t-distribution with 4 degrees of freedom is about ±43 km/s.

    **Result:** c ≈ 299,852 ± 8 km/s (statistical, naive), or ± 15 km/s
    allowing for experiment-to-experiment variation.

    **Comparison with the modern value.** The modern value is 299,792.458
    km/s, about 60 km/s below this mean. That is roughly 7.6 sigma against
    the naive error and about 4 sigma against the ±15 km/s error. So the
    data are biased high by something the scatter does not capture, a
    systematic error in the apparatus or method. The 100 runs cannot
    reveal that bias on their own. The quoted uncertainty is only the
    random part.

??? note "Run 3"
    The speed of light from Michelson's 100 runs is 299 852 km/s, with an
    uncertainty of about ±15 km/s (1 standard error, 5 experiments). If
    you ignore the experiment-to-experiment differences, the uncertainty
    is ±8 km/s, but that is too optimistic.

    The file has 5 experiments of 20 runs each. The values are speeds in
    km/s minus 299 000, which is how Michelson's data is usually stored,
    so I added 299 000 back. Mean of all 100 runs: 852.4, so c = 299 852.4
    km/s. Standard deviation of the runs: 79.0. Treating the 100 runs as
    independent gives a standard error of 7.9 km/s, and a 95% interval of
    about 299 837 to 299 868. The runs are not independent, though. The
    experiment means are 909, 856, 845, 820.5 and 831.5, and a one-way
    ANOVA gives F = 4.29, p = 0.003. Each experiment has its own offset,
    so the right error bar comes from the spread between experiments:
    15.4 km/s. A 95% interval from that is about ±43 km/s (t with 4
    degrees of freedom), so roughly 299 810 to 299 895 km/s.

    Result: c = 299 852 ± 15 km/s (1 standard error). The accepted value,
    299 792.458 km/s, lies about 60 km/s below this, roughly 4 standard
    errors away. That is a systematic offset in the 1879 measurements that
    the spread of the runs does not capture.

By hand: 852.4 ± 79.0 ÷ √100 = 299 852.4 ± 7.9 km/s; the five block means
scatter by 34.4 km/s against 17.7 expected, ± 15.4; against light in air,
118 to 152 km/s, at least 14.9 or 7.7 standard errors. The check on
slide 40: the arithmetic agrees; what the blocks are (20 runs in a row,
not experiments) and which reference is on the file's scale (light in
air, not in vacuum) the machine did not check: it mixed air and vacuum and
gave 59.9 km/s, where the file's own scale gives 118 to 152.

The same question as a specification: "`morley.csv`: `Expt` 1–5 (blocks
of 20 consecutive runs), `Run` 1–20, `Speed` = measured speed of light in
km/s minus 299 000. Give the mean with its standard error and say what the
± covers. Give the five block means and say whether their scatter agrees
with s ÷ √20. Compare the mean with the reference 299 734.5 km/s, in
standard errors." Both prompts are run live in the seminar.

A result (slide 41) is written with its ± to two significant digits, the value to
the same decimal place, its unit and how the ± was found: 299 852.4 ±
7.9 km/s, the standard error of 100 runs; with the blocks' ±, 299 852 ±
15 km/s.

### An offset (slides 42–44)

A statistical uncertainty describes scatter from run to run, is found from
the data and narrows as 1 ÷ √N. A systematic uncertainty is how far an
offset shared by every run could be, estimated by the experimenter from
the instrument and the method; more runs do not narrow it. Michelson gave
± 51 km/s for his vacuum value: "the total constant error, in the most
unfavorable case, where the errors are all in the same direction, would
be .00015. Adding to this the probable error of the result, .00002, we
have for the limiting value of the error of the final result ±.00017.
This corresponds to an error of ±51 kilometers." Of the 51, about 45 km/s
are his systematic estimate (.00015 of the speed); the other 6 are the
probable error of his mean, a statistical part (the 19th-century ±,
0.674 standard errors, which holds half the cases). The offset, 118 to 152 km/s
against light in air, was found only afterwards, against later, different
measurements: a systematic error.

### Two measurements compared and combined (slides 45–53)

Two measured numbers are compared by the squares rule, which asks that they
be independent. Rutherford and Geiger's table is printed in four parts:
"For convenience the tape was measured up in four parts, the results of
which are given separately in horizontal columns I. to IV." They are
separate stretches of the tape, so separate counts. Parts I and II together
hold 5513 particles in 1388 intervals, 3.9719 ± 0.0535 per interval (√5513 ÷
1388 = 0.0535); parts III and IV hold 4584 in 1220, 3.7574 ± 0.0555.
The difference, 0.2145, over √(0.0535² + 0.0555²) = 0.0771 gives z = +2.8; a
Gaussian puts 0.5% of cases beyond |z| = 2.8, both sides together. Was the
average really constant? The counting took five days, and "in order to
correct for the decay, the polonium was moved daily closer to the screen in
order that the average number of α particles impinging on the screen should
be nearly constant": it was kept constant by hand. The paper does not say
that the parts follow each other in time, so no more is read into the
difference here. The four parts alone read 4.01, 3.92, 3.75 and 3.76. They
can be paired in three ways, and the other two pairings give z = 0.8 and
0.9; whoever looks at all three and shows the largest has up to three times
0.5%.

The two papers of 2012 on the discovery of the Higgs boson give its mass as
126.0 ± 0.4 (stat) ± 0.4 (sys) GeV (ATLAS, Physics Letters B 716 (2012)
1–29, arXiv:1207.7214) and 125.3 ± 0.4 (stat.) ± 0.5 (syst.) GeV (CMS, the
same volume from page 30, arXiv:1207.7235). For a comparison the two parts
of each add in squares, since scatter and offset are independent: 0.57 and
0.64 GeV. The difference, 0.7 GeV, is 0.8 of the combined 0.86: the two
agree.

Two measurements that agree are combined into one (slide 49). The mean of N
runs has σ = s ÷ √N; turned round, N = s² ÷ σ²: the ± tells how many runs a
measurement is worth. The s is common to both and drops out, so each value
counts in proportion to 1 ÷ σ², its weight: 1 ÷ 0.566² = 3.125 and 1 ÷
0.640² = 2.439, shares of 56% and 44%. The weighted mean is (3.125 × 126.0
+ 2.439 × 125.3) ÷ 5.564 = 125.69 GeV. Joining two sets of runs adds their
N, so the weights add: 1 ÷ σ² = 5.564 and σ = 0.42 GeV, narrower than
either. The demo moves CMS's ±: at 0.566 GeV, ATLAS's own, the weights are one
half each, the result is the midpoint 125.65 ± 0.40 GeV, and σ ÷ √2 is
s ÷ √N for N = 2; at 2.0 GeV ATLAS holds 93% of the weight and the result
is 125.95 ± 0.54 GeV. A second check: the two halves of the 1910
tape, weighted by their intervals, give back 3.8715. The rule takes the two
measurements as independent, their systematic parts too, which for two
different detectors is nearly so.

In 2015 ATLAS and CMS combined all their data of 2011 and 2012: 125.09 ±
0.21 ± 0.11 GeV, statistical then systematic (pdgLive, 2026 release, H
mass; Phys. Rev. Lett. 114, 191803; arXiv:1503.07589); together √(0.21² +
0.11²) = 0.24 GeV. The listing's average of all measurements is 125.13 ±
0.11 GeV.

The weights of a combination rest on the ± that go into it (slide 50).
Michelson's first 20 runs give 909.0 ± 23.5 km/s and the other 80 give
838.25 ± 7.21, each ± s ÷ √N of its own runs; z = 70.7 ÷ 24.6 = 2.9, so
with these ± they do not agree, and the weighted mean, 844.4 ± 6.9 km/s,
would lie 8 km/s below the plain mean of the 100 runs. But s ÷ √N takes the
runs as independent, and the block means showed that they scatter 1.95
times as far. With both ± enlarged by 1.95, z = 1.5: the two agree. The
result of the lecture stays the plain mean of the 100 runs, 299 852 ± 15
km/s: the weights would rest on the s of each part, 104.9 km/s for the first
20 runs against 64.5 for the rest, and that s leaves out the shift that
neighbouring runs share.

??? info "For the lecturer"

    **Props for slide 10:** none by default: everyone rolls two dice ten
    times with a dice roller on a phone. Optionally two dice per student
    laid on the desks before the lecture (8 min instead of 6); chalk for
    the tally.

    **Skip list, in this order:** on slide 19 the two nudge buttons only,
    no widening of σ (−0.5 min); on slide 38 one shuffle, not two (−0.5); on
    slide 36 no "± 2" (−0.5); on slide 22 no σ slider (−1); slide 50
    (−1.5). The CERN slide and the machine check stay.

    **Slide 12, the s of the room:** tally × (doubles − 1.67)² for the five
    tallies ("4 or more" taken as 4), added, divided by the number of
    students less one, and the root: a pocket calculator, one minute. With
    the expected tallies of 30 students it gives 1.15, a little under 1.18
    because a count above 4 is taken as 4.

    **The demos replay stored draws** (made once by the week's data
    script, seed 2027): the numbers in the notes are the numbers on the
    screen, at every showing. The means of the counts demo are the four
    stored ones (1, 3.87, 16, 100), and the block demo has three shuffled
    orders.

    **A Business School block** takes Counts up to slide 17 (a share and
    its ±) and the ± of a Mean, An Offset and Comparing Two Measurements (a mean and
    its ±, an offset no sample size removes, the difference of two means); the
    Gaussian is needed for z; slides 18–19 (rate, nudge) can be left out.

    **Before the lecture:** run the student's prompt on the room's own
    chat tools with `morley.csv` attached (the recorded runs used no chat
    product, and another tool may answer otherwise), and replace the machine rows of
    slides 34 and 40 if the answer differs. Open pdgLive, H, mass, and
    check that the 2015 entry (slide 51) is still listed with both parts.

## Check yourself

1. 30.
2. 2 mm.
3. 10.
4. −4: four standard errors below.
5. 0.63 mm: the statistical part ÷ √16 = 0.2, the systematic 0.6 stays, √(0.2² + 0.6²) = 0.63.
6. 95.4%.
7. 4.00 ± 0.20 per s.
8. 400: four times the runs, half the ±.

## Paired seminar

[Seminar 8 · NumPy](../seminars/seminar_08.md): the mean of Michelson's 100
runs and its ±, and the same asked of a chat tool live; the five blocks of
20 runs as the rows of an array; the ± checked by the bootstrap; the 1910
counts beside simulated ones; a ± carried through a formula by a nudge and
by simulation; then a problem: what passage time did Newcomb measure, with
its ±, and does it agree with the reference? It ends with one mean and its ±
in each student's project.
