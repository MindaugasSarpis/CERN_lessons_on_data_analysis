# 9: Fitting by Gradient Descent

Is Vilnius warming, by how much, and how sure is the number? The lecture
answers on the station's own record, NOAA's daily file for Vilnius since
1881, made into one mean per year. It fits one number to four yearly means
by walking downhill on the sum of squared misses; then a straight line to
ten years, with the same walk on a surface; then gives the slope its ±
from how fast χ² rises around its lowest point. It ends on eight planets,
where the answer is known: a slope of 1.5 on logarithmic axes.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (a station record, one row
per day), [Python and Environments](lecture_4.md) (a rate),
[Data Visualisation](lecture_6.md) (an error bar, a logarithmic axis),
[Describing Data and Probability](lecture_7.md) (Σ, mean, s),
[Uncertainty of a Measurement](lecture_8.md) (standard error, z; μ, the
centre of a model).
**Used later in:** A Signal on a Background (the valley, pulls, χ²),
Reproducible Workflows and Tests (a known answer),
[Algorithms and Data Structures](lecture_12.md) (a power as a slope on
logarithmic axes), Machine Learning (the downhill step).

## What the lecture covers

1. **The data and the question** (slides 1–5): the daily means of Vilnius,
   the slopes from three start years, a yearly mean from 355 daily values.
2. **One number** (slides 6–21): four yearly means; the miss of each; the
   sum of squared misses S beside the sum of their sizes (demo); Σ; the
   slope of S from a nudge; from the secant to the tangent (demo); the
   derivative of one squared miss and of S; the minimum of S is the mean;
   how fast S rises from there; the lowest point of a rope, found
   blindfolded (with the room); the update rule; the step size η (demo).
3. **A line** (slides 22–34): ten yearly means; the line f(x) = a x + b;
   two trial lines and S nudged along a (demo); one squared miss when a
   moves; the partial derivatives; the first step on the map of S; the
   descent on the surface and as the fitted line (one demo); the
   least-squares line; Minuit, written at CERN; the machine check.
4. **The uncertainty of the slope** (slides 35–51): mean, spread, standard
   error; error bars; the pull; χ²; χ² around the mean; one standard error
   raises χ² by 1 (demo); the spread about the line; S as the slope
   moves; the ± of the slope from the rise of χ²; χ² around the best slope (demo); the slope's ±;
   every start year (demo); the fall of χ² when a term is added; effects not
   included in the ±; overfitting (demo).
5. **A known answer** (slides 52–56): eight planets on linear and
   logarithmic axes (demo); a power law.
6. **The answer** (slide 57), **Recap** (58), **For the Curious** (59–72),
   **Check Yourself** (73–79), Glossary and Symbols.

Four **Quick Check** slides (17, 21, 31, 42) state a task; the answer
appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the record pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| the miss d<sub>i</sub> = y<sub>i</sub> − μ | 8 | 9.32 − 8 = +1.32 °C |
| S = Σ d<sub>i</sub>² | 9, 10 | 3.059 °C² at μ = 8 |
| the nudge h and the derivative | 11–14 | −0.76 at μ = 8 |
| the minimum of S is the mean, μ̂ | 15 | 32.38 ÷ 4 = 8.095 °C |
| S(μ) = S(μ̂) + N (μ − μ̂)² | 16 | 3.0229 + 4 × 0.095² = 3.0590 at μ = 8 |
| the update μ ← μ − η dS/dμ | 19, 20 | 5 → 7.476 with η = 0.1 |
| the line f(x) = a x + b | 24 | f(9) = 8.4 °C |
| the partial derivatives ∂S/∂a, ∂S/∂b | 25–27 | −20.30 and −0.65 |
| σ<sub>i</sub>, the pull z<sub>i</sub> | 37, 38 | z = 1.71 for 2024 |
| χ² and Δχ² = 1 | 39–41 | 9.00, 10.00, 13.00 |
| σ<sub>a</sub>, the slope's ± | 44–47 | 0.724 ÷ √82.5 = 0.0797 °C per year, 0.80 per decade |
| the fall of χ² when a term is added | 49 | 1.32² = 1.74 |
| a power law on logarithmic axes | 55, 56 | × 10 in distance → × 31.6 in period |

## Lecture notes

### The data and the question (slides 1–5)

NOAA's Global Historical Climatology Network keeps one row per day for
the Vilnius station, `LH000026730`, from 1 January 1881 to 24 August 2025:
51 041 rows, 16 columns. `TAVG` is the daily mean in tenths of a degree; a
blank field is a day not measured. Each value carries three attribute
letters; the third names its source: `r` (the All-Russian Research
Institute of Hydrometeorological Information) to 31 December 1993, `S`
(the Global Summary of the Day) from 1 January 1994. NOAA's readme says
that a `TAVG` from source `S` is the average of hourly readings, while
other sources make it "in a variety of ways": the way the daily mean is
made changes on that day.

A yearly mean is the mean of the year's daily means; a year counts with at
least 350 days. 134 years count (1881–2024); 1916, 1917 and 1944 have no
values at all, and nine years have fewer than 360 days (1883: 59, 1941:
212, 2024: 355).

### One number (slides 6–21)

Why squares: a plain sum of misses lets a miss above cancel a miss below
(the four misses from 8 °C add to +0.38); a square is never negative, and
a large miss counts more than a small one. The sizes of the misses, signs
dropped, do not cancel either, and their sum is a fair measure too, but it
has no single lowest point here: it is 3.18 °C for every μ from 7.55 to
8.46, since moving μ between the two middle values brings it nearer to two
of them by as much as it takes it away from the other two. The sum of
sizes is smallest at the median, S at the mean, and S has a slope at every
μ, which is what walking downhill needs.

The nudge table (slide 11): moving μ from 8 by h and dividing the change
of S by h gives +3.24, −0.36, −0.72, −0.756 for h = 1, 0.1, 0.01, 0.001.
For this S the rate differs from the tangent's slope by exactly 4h,
because S(μ) = 3.0229 + 4 (μ − 8.095)². The algebra of slide 13 in full:
(d − h)² − d² = d² − 2dh + h² − d² = −2dh + h². The slope of a sum is the
sum of the slopes of its terms, so dS/dμ = −2 Σ d<sub>i</sub>. At the
lowest point it is 0: −2 Σ (y<sub>i</sub> − μ̂) = 0, Σ y<sub>i</sub> = N μ̂,
μ̂ = Σ y<sub>i</sub> ÷ N.

How fast S rises (slide 16): write each miss as the miss from the mean
minus the distance of the guess from the mean, y<sub>i</sub> − μ =
(y<sub>i</sub> − μ̂) − (μ − μ̂). Squared and added, the middle term is
−2 (μ − μ̂) Σ (y<sub>i</sub> − μ̂) = 0, because the misses from the mean add
to 0. What is left is S(μ) = S(μ̂) + N (μ − μ̂)²: with N = 4, S at 8 is
3.0229 + 4 × 0.095² = 3.0590.

The rope (slide 18): with a fixed pace the volunteer overshoots and steps
back and forth across the lowest point; with steps that shrink where the
rope flattens, they settle. Each step of gradient descent on this S
multiplies the gap to 8.095 by 1 − 8η: for η = 0.01 by 0.92 (a creep), 0.1
by 0.2 (settles), 0.125 by 0 (one step), 0.2 by −0.6 (zigzags and
settles), 0.25 by −1 (swings for ever between 5 and 11.19), 0.3 by −1.4
(flies off).

### A line (slides 22–34)

With x counted in years since 2015 the ten values are fitted by f(x) =
a x + b: a is the slope in °C per year, b the line's value in 2015. Two
picked years give any answer (2020 to 2021: −1.65 °C in one year); a line
uses all ten. The miss is always data minus model, d<sub>i</sub> =
y<sub>i</sub> − f(x<sub>i</sub>), also called the residual.

Nudging a by h with b held (on the demo of slide 25, h = 0.001: S from
5.1133 to 5.0933, a rate of −20.0), each miss shrinks by h x<sub>i</sub>,
and (d − hx)² − d² = −2dhx + h²x² (slide 26). For 2024, x = 9 and d = 1.323: with
h = 0.001 both sides divided by h give −23.73, and as h shrinks the rate
becomes −2 × 1.323 × 9 = −23.81. Slide 27 adds the ten products
d<sub>i</sub> x<sub>i</sub>: 2024 alone gives 11.907 of the 10.149, the
other nine −1.758. The rate
differs from the partial derivative by 285 h for a (285 = Σ x²) and by 10 h
for b.

The map (slides 28, 29) is the surface S(a, b) seen from above. The valley is
narrow: S curves about 100 times more sharply across it than along it
(584.35 against 5.65), because x runs from 0 to 9. The largest step size that settles is 2 ÷
584.35 = 0.0034; with η = 0.003 it takes 291 steps to reach the bottom,
since the flat direction is slow. With x counted from the middle year the
two numbers would be 2 × 82.5 = 165 and 2 × 10 = 20, and the walk much
shorter.

Minuit (slide 32) evaluates S at chosen points, estimates from them both
how fast S changes and how that rate itself changes, and so takes steps of
the right length in both directions at once: 32 calls of S from (0, 8),
where plain descent needs 291 steps of two sums each. Minuit was written
at CERN by F. James and M. Roos (Comput. Phys. Commun. 10 (1975) 343); it
is used today as Minuit2 in ROOT and as iminuit from Python. SciPy's
`minimize` in the seminar takes 3 iterations and 15 calls of S.

### The machine check (slides 33–34)

By kind ([Course map of the checks](../checks.md)): verification, the
machine's years fitted again by hand (+0.054) and the fit tried on a known
answer (1.49902 ± 0.00060 for 1.5, slides 52–56); validation, the start
year, what the ± is, and whether a straight line suits 134 years.

The question as a student types it: "Is Vilnius getting warmer? Fit the
yearly means.", with `LH000026730.csv` given. Run on 21 December 2026 in
three new sessions of Claude, told to answer as a chat assistant that may
run Python, run 3 with a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three answered "yes"
and ran code:

| Run | Years kept | Slope | Its ± |
|--|--|--|--|
| 1 | 136 (years with ≥ 330 days) | +0.05 °C per decade | ± 0.04, a 95% interval; two more windows from 1951 (+0.28) and 1981 (+0.48) with one standard error, in one table |
| 2 | 134 (every month ≥ 20 days) | +0.054 °C per decade | ± 0.040, a 95% interval |
| 3 | 134 (≥ 350 days; missing `TAVG` filled with (`TMAX` + `TMIN`) ÷ 2) | +0.54 °C per century | ± 0.20 per century, one standard error |

By hand, 1881–2024 gives +0.054 ± 0.020 °C per decade (one standard
error); 1991–2024 gives +0.55 ± 0.11. The machines' slopes are right for
the years they took, but each chose the years itself, and two gave a 95%
interval where a ± means one standard error. The check on slide 34: the
same years by hand, the start year named, the ± given and where it comes
from, and the misses in order: scattered, or in runs. A run is a number of
years one after another on the same side of the line. The longest is 3
years from 2015, 5 from 1991, 7 from 1961 and 12 from 1881 (2013–2024).
Half of all sequences of fair coin tosses as long as these reach 3, 5, 6
and 7; a run of 12 in 134 tosses comes in 3% of them.

The same question as a specification: "The file is NOAA GHCN-Daily for
Vilnius. `TAVG` is the daily mean in tenths of °C; a blank is a day not
measured. Take the yearly mean of `TAVG` for every year with at least 350
values. Fit a straight line by least squares to 1991–2024. Give the slope
in °C per decade with its standard error, the number of years, the first
and last year and the scatter about the line. Show the code. Repeat from
1961 and from 2015." Both prompts are run live in the seminar.

### The uncertainty of the slope (slides 35–51)

σ<sub>i</sub> is the spread of one year about the model, √(S ÷ (N − number
of fitted parameters)): 0.753 °C about the mean, 0.724 °C about the line.
It stands for the weather from year to year, far larger than the
thermometer's own uncertainty, and it is the right ± for a trend. Because
σ<sub>i</sub> is taken from the same ten values, χ² at its lowest equals N
minus the number of parameters (9.00 and 8.00) by construction: here χ²
gives the ±, it does not test the model. Testing a model by χ² needs
σ<sub>i</sub> from elsewhere, for example from counting.

Why one standard error raises χ² by 1 (slide 40). For the ten years S(μ) =
5.103 + 10 (μ − 8.033)², the form of slide 16. Dividing by σ<sub>i</sub>² =
0.753² gives χ²(μ) = 9.00 + 10 (μ − 8.033)² ÷ 0.753², and 10 ÷ 0.753² is
1 ÷ 0.238², because 0.753 ÷ √10 = 0.238 °C is the standard error of the
mean. So χ²(μ) = 9.00 + ((μ − 8.033) ÷ 0.238)²: the rise is the distance
from the mean, counted in standard errors, squared. One away adds 1, k
away adds k².

The slope goes the same way (slide 44). For every slope a the best b is the
one whose misses add to 0, b = 8.033 − 4.5 a, so the line always passes the
mean point (4.5, 8.033) and turns about it. The miss of year i is then the
best line's miss minus (a − 0.1052)(x<sub>i</sub> − 4.5). Squared and
added over the ten years: the squares of the best line's misses give 4.189,
the squares of the second part give (a − 0.1052)² Σ (x<sub>i</sub> − 4.5)² =
82.5 (a − 0.1052)², and the doubled products add to 0, because both partial
derivatives are 0 at the best line (slide 65). So S(a) = 4.189 +
82.5 (a − 0.1052)². At a = 0 this is 4.189 + 82.5 × 0.10524² = 5.103, the
flat line's S. Dividing by
0.724² gives χ²(a) = 8.00 + ((a − 0.1052) ÷ 0.0797)² with σ<sub>a</sub> =
0.724 ÷ √82.5 = 0.0797 °C per year: the slope is better known when the
years lie far from their middle. A flat line, a = 0, is 1.32 standard
errors away: 8.00 + 1.32² = 9.74. With b held at its best value χ² rises
faster (11.45 one standard error away), because the line then pivots about
2015 instead of the middle year.

What ± 0.80 means (slide 47). When σ<sub>i</sub> is known, 68% of
repetitions lie within one standard error and 95% within 1.96. Here
σ<sub>i</sub> is itself an estimate from ten points, and with 8 degrees of
freedom the shares come from Student's t: 65% within one standard error,
95% within 2.31. The 95% range of the slope is −0.78 to +2.89 °C per
decade. 1000 simulated decades (ten values drawn about the fitted line with
a spread of 0.724 °C, fitted each time) give slopes with a scatter of
0.81; the true slope lies within one of their own standard errors in 629,
within 2.31 in 950. Zero is inside the range: **ten years do not establish
the trend.**

Does a straight line describe the years? The ± does not say (slides
48, 49). From 1881 the slope has the smallest ± of all, +0.054 ± 0.020, and
z = 2.7, but its misses run: 22 of the 32 years to 1920 lie above, 24 of
the 30 years 1961–1990 below (mean −0.68 °C), all of the last ten above
(mean +1.17 °C), the last twelve in a row. A run of twelve or more somewhere
in 134 fair coin tosses comes in 3% of cases. (Ten years named beforehand
fall all on one side in 2 × 0.5¹⁰ = 0.2%; these were picked after looking.)

The same question in χ² (slide 49): add a term and see how far χ² falls.
The fall is the square of the added number ÷ its ±, so a term that is not
needed takes off 1 on average, and more than 3.84 = 1.96² in 1 case of 20.
With σ<sub>i</sub> taken from the same few points the limit is a little
higher, Student's t squared: 5.3 for ten years, 4.15 for 34, 4.0 for 64. No
row of the table changes its answer. The rule: a term stays if χ² falls by
more than the limit.

| Years | χ², flat line | χ², line | χ², line with c x² | fall for the slope | fall for c x² |
|--|--|--|--|--|--|
| 2015–2024 | 9.74 | 8.00 | 7.13 | 1.74 | 0.87 |
| 1991–2024 | 55.91 | 32.00 | 28.71 | 23.9 | 3.29 |
| 1961–2024 | 109.10 | 62.00 | 56.79 | 47.1 | 5.21 |
| 1881–2024 | 138.87 | 132.00 | 108.78 | 6.87 | 23.2 |

Each row uses the σ<sub>i</sub> of its own line. Ten years need neither the
slope nor the bend. From 1991 the slope stays and the bend does not: a line
is enough. From 1961 the bend stays as well: the curve's slope runs from
−0.1 °C per decade in 1961 to +0.9 in 2024, and the line's +0.39 is the
average over the 64 years. From 1881 the bend takes off three times as much
as the slope: a straight line does not describe the years.

Two of the effects of slide 50 move the bends' falls: the 1994 change of
source (its 0.25 °C taken out), and neighbouring years alike. The second is
estimated in two ways: the fall divided by (1 + r) ÷ (1 − r), and a fit in
which a year and the one k years later are correlated by r<sup>k</sup>.

| Years | fall for c x² | 1994 step out | neighbours alike | both |
|--|--|--|--|--|
| 1991–2024 | 3.29 | 4.39 | 2.2 to 2.8 | 2.8 to 3.6 |
| 1961–2024 | 5.21 | 5.00 | 3.2 to 4.2 | 3.0 to 4.1 |
| 1881–2024 | 23.2 | 18.4 | 13 to 14 | 11 to 12 |

From 1991, with both, the bend stays below the limit, and the slope's fall,
23.9, is still 12.6 to 13.8. From 1961 the bend lies on either side of the
limit: the record does not settle it. That is why the answer is the slope from
1991, and why the slope from 1961 stands on slide 57 as an average with a
bend beside it.

What the ± leaves out (slide 50): the start year, the change of source in
1994 and the missing days are not part of the spread; they shift every later year or
the whole fit. The 1994 test: `TAVG` minus (`TMAX` + `TMIN`) ÷ 2 averages
−0.21 °C in 1984–1993 and +0.03 °C in 1994–1997, a step of 0.25 °C on the
day the source changes. `TMAX` and `TMIN` change their source on the same
day, so the step may lie on either side of the difference: 0.25 °C is the
size of the effect, not a correction. In 2000–2009 the difference is −0.54 to
−0.25 °C, so the step is not constant. Filling 2024's eleven missing days
with their 1991–2020 means lowers 2024 from 9.32 to 9.16 °C, because the
missing days are mostly cold-season days.

The formula for σ<sub>a</sub> takes the years as independent. From 1961 the
miss of a year and of the next go together a little, r = 0.24. If that
likeness dies away as r, r², r³ over the following years, the ± grows by
√((1 + r) ÷ (1 − r)) = 1.28, from 0.057 to 0.073, and z falls from 6.9 to
5.4; from 1991 (r = 0.19) by 1.22, z from 4.9 to 4.0. Means of blocks of
misses check it: for blocks of 4 years they scatter by 0.56 °C, where
independent years would give 0.42, for blocks of 8 by 0.29 against 0.30.
The factor 1.3 is therefore the larger estimate; the trend stays.

Overfitting (slide 51): a polynomial is a sum of powers of x, its degree
the highest one. Degree 9 has ten parameters and passes through all ten
points: χ² = 0. It misses 2014, a measured year outside the fit (7.70 °C),
by 124 °C. Leaving out each of the ten years in turn, fitting the other
nine and comparing the year with the curve gives a typical miss (the root
of the mean square) for each degree:

| Degree | χ² | fall | miss of 2014 (°C) | typical miss of a year left out (°C) |
|--|--|--|--|--|
| 0 | 9.74 | – | −0.33 | 0.79 |
| 1 | 8.00 | 1.74 | +0.25 | 0.82 |
| 2 | 7.13 | 0.87 | −0.40 | 0.87 |
| 3 | 6.68 | 0.45 | +0.35 | 1.30 |
| 4 | 2.94 | 3.74 | −3.39 | 1.32 |
| 5 | 2.08 | 0.86 | −6.83 | 2.46 |
| 6 | 0.76 | 1.32 | +2.44 | 1.64 |
| 7 | 0.75 | 0.01 | +4.69 | 11.35 |
| 8 | 0.29 | 0.45 | −39.66 | 38.73 |
| 9 | 0 | 0.29 | +123.79 | – |

χ² falls with every degree, whether the term is needed or not; the miss of
a year left out does not. On ten years the flat line does as well as the
sloped one, the same answer as the 95% range and the fall of 1.74 gave: ten
years do not establish the trend. The largest fall, 3.74 at degree 4, is
below 3.84, and the largest of nine falls is that large by chance in 39% of
cases. On more years the line wins: 0.67 against 0.85 °C from 1991, 0.86
against 1.12 °C from 1961. A bend gives 0.65 and 0.84 °C, 0.02 °C better than
the line in both: for predicting one year it hardly matters.

### A known answer (slides 52–56)

Distance is the semimajor axis, the mean distance from the Sun; the period
is the sidereal one, a full turn against the stars, from NASA's per-planet
fact sheets. On logarithmic axes each mark is ten times the one below, and
a straight line of slope k means: distance × 10 gives period × 10<sup>k</sup>.
The fit is made on the logs, so that a 1% miss counts the same for Mercury
and Neptune. Kepler's third law: the period squared grows as the distance
cubed, k = 1.5. The fit gives 1.49902 ± 0.00060, 1.6 standard errors from
1.5. The ± comes from the planets' misses from the line, shown under the
plot once the descent has settled: Uranus +0.45%, Saturn −0.33%, Neptune
−0.25%, the other five within 0.11%. The rounding of the printed values is
far smaller. The summary table of the same site prints tropical periods for the
outer planets and gives 1.49781 ± 0.00074, three standard errors from 1.5
(For the Curious).

??? info "For the lecturer"

    **Props for slide 18:** a rope of about 5 m, a scarf, tape. Two
    students hold the ends at shoulder height so that it sags to knee
    height; tape on the floor under the lowest point. The volunteer starts
    at one end, about 2 m from the tape; in round 1 the pace is about
    1.5 m; you call each step.

    **Skip list, in this order** (also in the cover slide's note): slide
    31, the Quick Check on the largest step size (1 min); slide 42, the
    Quick Check on χ² one and two standard errors away (1 min); the runs
    marked "skip if late" in the notes: η = 0.2 and 0.01 on slide 20, η =
    0.004 on slide 29, the linear "best line" on slide 55 (2 min). The
    CERN slide and the machine check stay.

    **A Business School block** takes slides 1–34, then 35–37, 43, 47, 48,
    50 and 51; it leaves out 38–42, 44–46, 49 and the planets (52–56). On
    slide 48 say "miss in error bars" for "pull".

    **Before the lecture:** run the student's prompt on the room's own
    chat tools (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine row of slide 33 if the answer
    differs; open the two addresses of slide 32.

## Check yourself

1. 5, the mean; S = 26.
2. To a smaller μ.
3. Each overshoots further: they grow.
4. Its pull is 2: it adds 4.
5. 0.80.
6. y × 100.

## Paired seminar

[Seminar 9 · SciPy](../seminars/seminar_09.md): the yearly means and a
line with `linregress`; the lecture's two prompts run live; `curve_fit`
with error bars, pulls and Δχ² = 1; the planets fitted two ways; then a
problem on the exoplanets of NASA's archive.
