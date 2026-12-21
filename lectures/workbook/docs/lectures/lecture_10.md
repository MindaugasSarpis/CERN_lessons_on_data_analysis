# 10: Fitting by Gradient Descent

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
[Data Visualisation](lecture_7.md) (an error bar, a logarithmic axis),
[Describing Data and Probability](lecture_8.md) (Σ, mean, s),
[Uncertainty of a Measurement](lecture_9.md) (standard error, z; μ, the
centre of a model).
**Used later in:** A Signal on a Background (the valley, pulls, χ²),
Reproducible Workflows and Tests (a known answer), Machine Learning (the
downhill step).

## What the lecture covers

1. **The data and the question** (slides 1–5): the daily means of Vilnius,
   the slopes from three start years, a yearly mean from 355 daily values.
2. **One number** (slides 6–21): four yearly means; the miss of each; the
   sum of squared misses S (demo); Σ; the slope of S from a nudge; from the
   secant to the tangent (demo); the derivative of one squared miss and of
   S; the minimum of S is the mean; the lowest point of a rope, found
   blindfolded (with the room); one step downhill in numbers; the update
   rule; the step size η (demo).
3. **A line** (slides 22–36): ten yearly means; the line f(x) = a x + b;
   two trial lines; S nudged along a; the partial derivatives; the map of
   S; the first step; the descent on the surface (demo) and as the fitted
   line (demo); the least-squares line; Minuit, written at CERN; the
   machine check.
4. **The uncertainty of the slope** (slides 37–49): mean, spread, standard
   error; error bars; the pull; χ²; one standard error raises χ² by 1
   (demo); the scatter about the line; χ² around the best slope (demo); the
   slope's ±; every start year (demo); what the ± does not cover;
   overfitting (demo).
5. **A known answer** (slides 50–53): eight planets on linear and
   logarithmic axes (demo); a power law.
6. **The answer** (slide 54), **Recap** (55), **For the Curious** (56–69),
   **Check Yourself** (70–76), Glossary and Symbols.

Four **Quick Check** slides (16, 21, 33, 43) state a task; the answer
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
| the update μ ← μ − η dS/dμ | 18–20 | 5 → 7.476 with η = 0.1 |
| the line f(x) = a x + b | 24 | f(9) = 8.4 °C |
| the partial derivatives ∂S/∂a, ∂S/∂b | 26, 27 | −20.30 and −0.65 |
| σ<sub>i</sub>, the pull z<sub>i</sub> | 39, 40 | z = 1.71 for 2024 |
| χ² and Δχ² = 1 | 41, 42 | 9.00, 10.00, 13.00 |
| σ<sub>a</sub>, the slope's ± | 45, 46 | ± 0.80 °C per decade |
| a power law on logarithmic axes | 52, 53 | × 10 in distance → × 31.6 in period |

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
a large miss counts more than a small one. The smallest sum of squares is
at the mean; the smallest sum of the sizes of the misses would be at the
median.

The nudge table (slide 11): moving μ from 8 by h and dividing the change
of S by h gives +3.24, −0.36, −0.72, −0.756 for h = 1, 0.1, 0.01, 0.001.
For this S the rate differs from the tangent's slope by exactly 4h,
because S(μ) = 3.0229 + 4 (μ − 8.095)². The algebra of slide 13 in full:
(d − h)² − d² = d² − 2dh + h² − d² = −2dh + h². The slope of a sum is the
sum of the slopes of its terms, so dS/dμ = −2 Σ d<sub>i</sub>. At the
lowest point it is 0: −2 Σ (y<sub>i</sub> − μ̂) = 0, Σ y<sub>i</sub> = N μ̂,
μ̂ = Σ y<sub>i</sub> ÷ N.

The rope (slide 17): with a fixed pace the volunteer overshoots and steps
back and forth across the lowest point; with steps that shrink where the
rope flattens, they settle. Each step of gradient descent on this S
multiplies the gap to 8.095 by 1 − 8η: for η = 0.01 by 0.92 (a creep), 0.1
by 0.2 (settles), 0.125 by 0 (one step), 0.2 by −0.6 (zigzags and
settles), 0.25 by −1 (swings for ever between 5 and 11.19), 0.3 by −1.4
(flies off).

### A line (slides 22–36)

With x counted in years since 2015 the ten values are fitted by f(x) =
a x + b: a is the slope in °C per year, b the line's value in 2015. Two
picked years give any answer (2020 to 2021: −1.65 °C in one year); a line
uses all ten. The miss is always data minus model, d<sub>i</sub> =
y<sub>i</sub> − f(x<sub>i</sub>), also called the residual.

Nudging a by h with b held, each miss shrinks by h x<sub>i</sub>, and (d −
hx)² − d² = −2dhx + h²x²; checked on 2024 (x = 9, d = 1.323). The rate
differs from the partial derivative by 285 h for a (285 = Σ x²) and by 10 h
for b.

The map (slide 28) is the surface S(a, b) seen from above. The valley is
narrow: S rises 584 times faster per unit across it than along it,
because x runs from 0 to 9. The largest step size that settles is 2 ÷
584.35 = 0.0034; with η = 0.003 it takes 291 steps to reach the bottom,
since the flat direction is slow. With x counted from the middle year the
two numbers would be 2 × 82.5 = 165 and 2 × 10 = 20, and the walk much
shorter.

Minuit (slide 34) evaluates S at chosen points, estimates from them both
how fast S changes and how that rate itself changes, and so takes steps of
the right length in both directions at once: 32 calls of S from (0, 8),
where plain descent needs 291 steps of two sums each. Minuit was written
at CERN by F. James and M. Roos (Comput. Phys. Commun. 10 (1975) 343); it
is used today as Minuit2 in ROOT and as iminuit from Python. SciPy's
`minimize` in the seminar takes 3 iterations and 15 calls of S.

### The machine check (slides 35–36)

The question as a student types it: "Is Vilnius getting warmer? Fit the
yearly means.", with `LH000026730.csv` attached. Run on 21 December 2026 in
three new chats of an assistant that runs Python. All three answered "yes"
and ran code:

| Run | Years kept | Slope | Its ± |
|--|--|--|--|
| 1 | 136 (years with ≥ 330 days) | +0.05 °C per decade | ± 0.04, a 95% interval; two more windows from 1951 (+0.28) and 1981 (+0.48) with one standard error, in one table |
| 2 | 134 (every month ≥ 20 days) | +0.054 °C per decade | ± 0.040, a 95% interval |
| 3 | 134 (≥ 350 days; missing `TAVG` filled with (`TMAX` + `TMIN`) ÷ 2) | +0.54 °C per century | ± 0.20 per century, one standard error |

By hand, 1881–2024 gives +0.054 ± 0.020 °C per decade (one standard
error); 1991–2024 gives +0.55 ± 0.11. The machines' slopes are right for
the years they took, but each chose the years itself, and two gave a 95%
interval where a ± means one standard error. The check on slide 36: the
same years by hand, the start year named, the ± given and where it comes
from.

The same question as a specification: "The file is NOAA GHCN-Daily for
Vilnius. `TAVG` is the daily mean in tenths of °C; a blank is a day not
measured. Take the yearly mean of `TAVG` for every year with at least 350
values. Fit a straight line by least squares to 1991–2024. Give the slope
in °C per decade with its standard error, the number of years, the first
and last year and the scatter about the line. Show the code. Repeat from
1961 and from 2015." Both prompts are run live in the seminar.

### The uncertainty of the slope (slides 37–49)

σ<sub>i</sub> is the scatter of one year about the model, √(S ÷ (N − number
of fitted parameters)): 0.753 °C about the mean, 0.724 °C about the line.
It stands for the weather from year to year, far larger than the
thermometer's own uncertainty, and it is the right ± for a trend. Because
σ<sub>i</sub> is taken from the same ten values, χ² at its lowest equals N
minus the number of parameters (9.00 and 8.00) by construction: here χ²
gives the ±, it does not test the model. Testing a model by χ² needs
σ<sub>i</sub> from elsewhere, for example from counting.

χ² as a function of the mean is χ²(μ) = 9 + ((μ − 8.033) ÷ 0.238)²: one
standard error away adds 1, k away adds k². For the slope, with b following
it, χ²(a) = 8 + ((a − â) ÷ σ<sub>a</sub>)²; with b held at its best value
χ² rises faster (11.45 one standard error away), because the line then
pivots about 2015 instead of the middle year.

σ<sub>a</sub> = σ<sub>i</sub> ÷ √Σ(x<sub>i</sub> − 4.5)² = 0.724 ÷ √82.5 =
0.0797 °C per year: the slope is better known when the years lie far from
their middle. 1000 simulated decades (ten values drawn about the fitted
line with a scatter of 0.724 °C, fitted each time) give slopes with a
scatter of 0.81 °C per decade, beside the formula's 0.80. With 8 degrees
of freedom the 68% and 95% ranges are a little wider (Student's t).

What the ± leaves out (slide 48): the start year, the change of source in
1994 and the missing days are not scatter; they shift every later year or
the whole fit. The 1994 test: `TAVG` minus (`TMAX` + `TMIN`) ÷ 2 averages
−0.21 °C in 1984–1993 and +0.03 °C in 1994–1997, a step of 0.25 °C on the
day the source changes. `TMAX` and `TMIN` change their source on the same
day, so the step may lie on either side of the difference: 0.25 °C is the
size of the effect, not a correction. Filling 2024's eleven missing days
with their 1991–2020 means lowers 2024 from 9.32 to 9.16 °C, because the
missing days are mostly cold-season days.

Overfitting (slide 49): a polynomial of degree 9 has ten parameters and
passes through all ten points, χ² = 0, and predicts 211 °C for 2025.

### A known answer (slides 50–53)

Distance is the semimajor axis, the mean distance from the Sun; the period
is the sidereal one, a full turn against the stars, from NASA's per-planet
fact sheets. On logarithmic axes each mark is ten times the one below, and
a straight line of slope k means: distance × 10 gives period × 10<sup>k</sup>.
The fit is made on the logs, so that a 1% miss counts the same for Mercury
and Neptune. Kepler's third law: the period squared grows as the distance
cubed, k = 1.5. The fit gives 1.49902 ± 0.00060, 1.6 standard errors from
1.5. The summary table of the same site prints tropical periods for the
outer planets and gives 1.49781 ± 0.00074, three standard errors away: a
known answer found a fault in the data (For the Curious).

??? info "For the lecturer"

    **Props for slide 17:** a rope of about 5 m, a scarf, tape. Two
    students hold the ends at shoulder height so that it sags to knee
    height; tape on the floor under the lowest point.

    **Skip list, in this order:** the η = 0.01 run of slide 20 and the
    linear "best line" press of slide 52 (about 1 min); slide 31,
    `LineDescent` (3 min; the descent stays on slide 30). The CERN slide
    and the machine check stay.

    **A Business School block** takes slides 1–36, then 37–39, 44, 46, 47,
    48 and 49; it leaves out 40–43, 45 and the planets (50–53).

    **Before the lecture:** run the student's prompt on the room's own
    chat tools and replace the machine row of slide 35 if the answer
    differs; open the two addresses of slide 34.

## Check yourself

1. 5, the mean; S = 26.
2. To a smaller μ.
3. Each overshoots further: they grow.
4. Its pull is 2: it adds 4.
5. 0.80.
6. y × 100.

## Paired seminar

[Seminar 10 · SciPy](../seminars/seminar_10.md): the yearly means and a
line with `linregress`; the lecture's two prompts run live; `curve_fit`
with error bars, pulls and Δχ² = 1; the planets fitted two ways; then a
problem on the exoplanets of NASA's archive.
