# 9: Hardware, Fitting, Reproducibility

The last lecture of the course, on 8 December 2026, has three parts. First
the machines that do the sums: what a CPU, a GPU and an FPGA are each built
for, and how the LHC experiments use all three to choose, 40 million times a
second, which collisions to keep. Then one question of a weather station's
log, is it getting warmer, answered by a fit: a model with parameters,
least squares, χ² and the straight line through the ten yearly means, with
its uncertainty: −0.56 ± 0.77 °C per decade, so ten years cannot tell. Last,
the fit as a chain of steps written down, so that one command makes the
answer again from the raw file. The seminar of the same afternoon writes
that chain with Snakemake.

The slides are schematic: diagrams, tables, formulas with their numbers,
code with its output. The section **Lecture notes** below says in full
sentences what the slides leave to the spoken word.

## What the lecture covers

1. **Hardware** (slides 2–11): a laptop CPU against a graphics card; the
   CPU-against-GPU video; terms that need only their own value against steps
   that need the step before; a sum on many cores added in pairs; when a GPU
   pays off; the FPGA as logic wired for one computation; one collision's way
   to the disk at ATLAS, CMS and LHCb; which chip for which work; a quick
   check.
2. **The weather log and the question** (slides 12–14): one station, an hour
   per row from 2016 to 2025, 87 672 hours of which 120 are marked `-999`;
   the 87 552 measured hours average 7.16 °C; two years picked from ten give
   +1.80 or −2.33 °C.
3. **Fitting** (slides 15–57): three models with one, two and three
   parameters; error bars; one number for four hours, step by step (a guess,
   the miss of each hour, why the misses are squared, the sum S), the
   derivative, the mean as the least-squares value; where σ = 0.70 °C comes
   from, the Gaussian, a miss counted in error bars and χ²; two guessed
   lines, a line moved by hand, and the best line, where every nudge raises
   χ², with χ² over slope and intercept as a surface that turns in 3D; the best line from five sums; the uncertainty of the slope from
   Δχ² = 1; residuals and pulls; too many parameters; writing up a fit; the
   answer.
4. **Reproducible analysis** (slides 58–67): the fit as a chain of files;
   `rebuild.sh`; delete the results, rebuild, compare; the environment
   written down; what goes into Git; the README; when a step is out of date;
   the same steps as rules.
5. **Recap** (slide 68), **For the Curious** (slides 69–122, outside the
   lecture time) and **Check Yourself** (slides 123–131).

Six **Quick Check** slides (11, 27, 33, 47, 53 and 66) ask the room one
question each; the answer appears on a click.

## Mathematics used for the first time

The lecture teaches each tool once, where it is first needed, with numbers.

| Tool | Slide | As taught there |
|--|--|--|
| An error bar | 17 | ± σ on each yearly mean: 2016, 7.60 ± 0.70, a bar from 6.90 to 8.30 °C; 7 of 10 bars reach 7.16 |
| Σ, a hat | 22 | Read aloud, with the four hours as the example |
| The derivative | 24–25 | The slope of S for a small nudge h; the rule d(y − μ)²/dμ = −2(y − μ) |
| Setting a derivative to zero | 26 | The lowest point of S, where the slope is zero: the mean |
| The Gaussian bell, a density | 30 | μ = 7.16, σ = 0.70 °C: 68 % of the area within ± σ, 95 % within ± 2σ; 0.57 per °C at the top |
| A pull, χ² | 31–32 | 2016: (7.605 − 7.16) / 0.70 = 0.636 error bars, squared 0.40; the ten squares add up to 9.08 |

## The lecture, part by part

The lecture is slides 1–68 and its notes add up to about 117 min, inside
the two-hour slot. Slides 69–122 are the optional section For the Curious
(the likelihood, the gradient descent with its 3D valley, the yearly cycle,
the derivations moved off the main path, the CERN examples) and slides
123–131 the
self-check quizzes; neither takes lecture time. To jump, type the slide
number and press Enter.

| Slides | Part | About |
|--|--|--|
| 1–11 | Opening and hardware | 23 min |
| 12–14 | The weather log and the question | 4.5 min |
| 15–57 | Fitting | 69.5 min |
| 58–67 | Reproducible analysis | 18.5 min |
| 68 | Recap | 1 min |

If time runs short, leave out slide 35 (the line moved by hand), slide 37
(the 3D surface) and slide 51 (a curve through every point): about 7 min.

- **Do not cut** slide 14 (the question), slides 19–23 (the misses, step by
  step), slides 43–46 (the slope and its ±) and slide 57 (the answer).
- **Slide 25** steps one click at a time; **slide 35** is a line the
  room moves by hand (the FitLine figure, offline); **slide 37** turns in
  3D by itself, a drag turns it, and its buttons show it along the valley,
  across it and from above.
- No slide of the main path runs Python; the runners left are in For the
  Curious.
- **Slide 4** is the video of a CPU and a GPU painting the same picture
  (it plays from the course's video release).
- **Every number on a hardware slide** has its source in
  [the facts file of the course repository](https://github.com/mindaugassarpis/CERN_lessons_on_data_analysis/blob/main/docs/research/2026-12-week9-hardware-facts.md);
  every number of the fitting part is printed by
  `python figures/src/fitting.py`.

## Lecture notes

### Hardware (slides 2–11)

A laptop's CPU (central processing unit) has a few cores, twelve in an
Apple M2 Pro; each is fast and can run any program, a long chain of
different steps. A graphics card's GPU (graphics processing unit) has
thousands of small cores, 16 384 in an Nvidia RTX 4090. They were built for
pictures, where millions of pixels are computed the same way at the same
time. A GPU core does not run Python: a program copies an array to the
card's own memory, 24 GB on that card, names one operation, and the card
applies it to every element at once.

Whether that helps depends on the work (slide 5). The squares of eight
numbers, 3, 1, 4, 1, 5, 9, 2 and 6, add up to 173: each square needs only
its own number, so eight cores could compute the eight squares at once. The
longest run of heads in ten coin tosses, HHTHHHHTTH, is 4. To count it,
each toss needs the count of the toss before: the steps depend on each
other and run one after another, however many cores there are.

Even a sum can be shared out (slide 6). Eight numbers added one after
another take seven additions in a row. Added in pairs, four cores each add
one pair, then two cores add the four results in pairs, then one core adds
the last two: three rounds, 4 5 14 8, then 9 22, then 31. A million numbers
take 20 rounds, since 2²⁰ = 1 048 576 is the first power of two above a
million, against 999 999 additions in a row. Between two rounds every core waits for the others.

A GPU pays when there is one step to do on millions of independent numbers:
images, simulated collisions, the training of a neural network. It does not
pay for small data, since copying the numbers to the card and back takes
longer than the sum; for steps that each need the last; or for a Python
loop, which runs on the CPU whatever card is in the machine.

An FPGA (field-programmable gate array) works differently again. It has no
program that runs step by step. It is a grid of logic blocks, and loading a
file connects some of them into one circuit: in the figure of slide 8,
four energies are added in pairs, the sum is compared with a threshold, and
the answer is keep or drop. All blocks work at every tick of the chip's
clock, so the answer comes after the same few steps every time. Loading
another file wires the same chip for another computation. An ASIC
(application-specific integrated circuit) is wired once, when it is made,
and can never change.

The LHC experiments use all three (slide 9). The bunches of protons cross
every 25 ns, 40 million times a second, far more than any disk can take.
ATLAS and CMS decide first in FPGA-based hardware, the Level-1 trigger:
within 2.5 µs at ATLAS and about 4 µs at CMS, while the detector holds the
data in its buffers, they keep about 100 000 crossings a second, one in 400.
A farm of CPUs, the software trigger, then keeps a few thousand a second for
the disk (ATLAS: about 3000). LHCb took another way in 2022: it has no
hardware trigger, and about 500 graphics cards reconstruct all crossings
with colliding bunches, 30 million a second or about 5 TB of data a second,
keeping one in 30 to 60 for a second software stage on CPUs.

The part ends with a table (slide 10): a CPU for a few long chains of
different steps (reading a file line by line, a software trigger), a GPU
for one step on millions of numbers (a sum of a million squares, LHCb's
first trigger), an FPGA for one fixed computation with a fixed delay (the Level-1
trigger of ATLAS and CMS), an ASIC for one computation for good (the
readout chips of a detector). A straight line through ten points runs on
the laptop's CPU in microseconds.

### The weather log and the question (slides 12–14)

The data of the whole lecture is one file, `weather.csv`: one weather
station, one row per hour, from 1 January 2016 00:00 to 31 December 2025
23:00. Each row holds the time, the air temperature in °C (`temp_c`), the
relative humidity in % and the wind speed in m/s. That is 87 672 hours,
3653 days of 24 hours. For five days, 22 to 26 July 2019, the temperature
sensor was down, and the station wrote `-999` in 120 rows: a mark for "no
reading", not a temperature. Without them, 87 552 measured hours remain,
and their mean is 7.16 °C.

The question is whether it is getting warmer. The mean of each year makes
ten points. Picking two of them gives any answer one likes: from the cold
2017 to the warm 2023 the yearly mean rose by 1.80 °C, from 2023 to 2025 it
fell by 2.33 °C. A fit uses all ten points at once and says how sure its
answer is. The lecture builds the fit, then writes it down so that it can
be made again.

### Fitting (slides 15–57)

A model is a formula with numbers left open, its parameters; fitting sets
them from the data. Slide 15 shows three models of the log: one number μ
for every year; a straight line T = a·x + b with a slope and an intercept;
and a yearly wave with a level, a size and the coldest day (that one is
fitted in For the Curious). Each yearly mean gets an error bar of
± 0.70 °C, how far one yearly mean typically lies from the long-run value;
seven of the ten bars reach 7.16 °C, about two in three as such a bar
should. Every fit has three parts: the model, the data with their scatter,
and a measure of the miss; the fit is the set of parameter values with the
smallest miss.

The smallest fit is one number for four values, the four measured hours of
the evening of 21 July 2019: 27.3, 25.6, 24.6 and 23.6 °C. It starts with a
guess by eye, 25 or 26 °C (slide 19). The miss of each hour is its value
minus the guess: with 25, +2.3, +0.6, −0.4 and −1.4 (slide 20). Added as they
are, misses above and below cancel (+1.1), so a guess far off on both sides
could still add up to zero; squared, they are all positive and a large miss
counts most: 5.29 + 0.36 + 0.16 + 1.96 = 7.77 (slide 21). That sum of
squared misses, S(μ), is the measure of the miss. Plotted against μ it is a
parabola, lowest at 25.275 °C, the mean of the four. The derivative is
the slope of S at one point: how much S changes for a small step h of μ,
divided by h. A nudge of h = 0.001 at μ = 25 gives −2.196; the rule for the
derivative of a square, d(y − μ)²/dμ = −2(y − μ), summed over the four
hours, gives −2.2 exactly (slide 25). Where S is lowest its slope is zero, and setting
the derivative to zero gives μ = (sum of the values) / (number of values):
the mean. The mean is the least-squares value of any data; for the ten
yearly means it is 7.16 °C.

For the ten yearly means, each point has an error bar: σ = 0.70 °C, the
scatter of the ten means themselves, s = √(4.451 / 9). A miss is then
counted in error bars before it is squared (slide 31): 2016 lies
7.605 − 7.16 = 0.445 °C above the flat line at 7.16, which is 0.636 error
bars, its pull; squared, 0.40. χ², "chi-squared", adds these squares over
all points: for the flat line, 9.08 (slide 32). A point one error bar away
adds 1, two error bars away 4. (Why exactly squares: with Gaussian scatter
the most probable model is the one with the smallest χ²; the derivation,
through the likelihood, is in For the Curious.) Two guessed lines give
larger values, and on slide 35 the room moves a line by hand to find a
smaller one. At the best line, every nudge raises χ²: a slope 0.02 °C per
year higher or lower gives 8.80 instead of 8.56, an intercept 0.2 °C
higher or lower 9.38 (slide 36). Slide 37 shows χ² over every slope and
intercept as a surface that turns: a narrow valley with one lowest point.

The best line comes from setting both derivatives of χ² to zero: two
equations, the normal equations, which need five sums of the data, the
number of points N and the sums of x, y, x² and x·y, with x the year
counted from 2016. For the ten years, Σx = 45, Σy = 71.60, Σx² = 285,
Σxy = 317.62; the slope comes out −0.056 °C per year, −0.56 per decade, and
the line starts at 7.41 °C in 2016. Slide 41 pushes the ten years
through the formulas.

How sure is the slope? Moving the slope away from its best value and
letting the intercept follow, χ² rises as a parabola from its minimum of
8.56. Where it has risen by 1 lies one standard deviation of the slope:
−0.56 ± 0.77 °C per decade. Zero, no trend, lies 0.7 σ away; within one σ
the slope can be anything from −1.3 to +0.2, falling and rising lines alike.
Ten years of one station are too few to measure a trend of this size.

What the line leaves, the residuals, sums to zero; the largest, 2023, is
1.29 °C above the line. Divided by σ they are the pulls: about two in three
should lie within ± 1, here seven of ten, and none beyond ± 2. More
parameters always lower χ²: a polynomial of degree 9 has ten parameters,
passes through all ten points with χ² = 0, and forecasts 307 °C for 2026.
A parameter earns its place when it lowers χ² by clearly more than 1; the
slope of the ten years lowers it by 0.52, so the data do not yet ask for
it. Residuals show what χ² hides: a pattern means a missing term, a run of
points on one side means neighbouring points are alike and the ± is too
small, and one point far off is checked at its source (2019 typed as 2.27
instead of 7.27 has a pull of −6.2 and turns the slope to +0.35 °C per decade).

A fit is reported with its model, its data and where σ comes from, the
method, each parameter with its ± and unit, χ², a figure with the
residuals, and what the ± leaves out, such as a new sensor or a moved
station, which moves every later year together. In one
sentence: a least-squares line through the ten yearly means, 2016–2025,
σ = 0.70 °C each from their scatter, gives −0.56 ± 0.77 °C per decade,
χ² = 8.56 for ten points and two parameters. With the same σ, the ± of a
slope falls as N to the power 1.5: twenty years would measure the slope to
± 0.27, forty to ± 0.10.

### Reproducible analysis (slides 58–67)

The answer, −0.56 ± 0.77, came out of four steps, each reading files and
writing one: `check_hours.py` drops the 120 marked hours and writes
`results/hours_checked.csv`; `yearly_means.py` writes the ten means;
`fit_line.py` writes the slope and its ± to `results/fit.txt`;
`plot_fit.py` draws `results/fit.svg`. The raw file is never edited.
`rebuild.sh` runs the four in order; with `set -e` the first failing step
stops the rest instead of letting the next one read an old or missing file.
Deleting `results/` and running `bash rebuild.sh` again gives the same
line, `slope -0.56 ± 0.77 °C per decade`: whatever the scripts write can be
deleted, since it can be made again.

`environment.yml`, written by `conda env export --from-history`, names the
packages as they were asked for (Python and Matplotlib), so another laptop
makes the same environment. Git keeps what cannot be made: the raw file,
the scripts, `rebuild.sh`, `environment.yml` and the README. It leaves out
`results/` and the conda environment itself, which `rebuild.sh` and
`conda env create -f environment.yml` make. The README says where the data
came from, the three commands that rebuild everything, and the result they
give.

A step is out of date when one of its inputs was saved after its output.
The table of slide 65 gives every file a save time and finds the steps to
run: after an edit of `fit_line.py`, only the fit; after an edit of the
first script, all three, since each rerun output is newer than the next
step's. Written as rules, each step says what it
reads, what it writes and which script makes it; a tool such as Snakemake
reads the rules, draws the chain itself and runs only what is out of date.

## Check yourself

No quiz interrupts the lecture. The deck closes with a self-check section,
slides 123–131: eight quiz slides for students to try afterwards. The same
questions, with their answers:

1. Which value of μ makes the sum of squared misses Σ(y − μ)² smallest for
   the three values 2, 4 and 9?
   *5, the mean: the derivative −2Σ(y − μ) is zero where Σy = 3μ.*
2. Three points have residuals 0.2, −0.3 and 0.1 from a model, each with
   σ = 0.1. What is χ²?
   *14: the pulls are 2, −3 and 1, their squares 4, 9 and 1.*
3. A fit with one parameter has χ² = 12.0 at its minimum, θ = 5.00. At
   θ = 5.20 the χ² is 13.0. What is the uncertainty of θ?
   *0.20: one σ raises χ² by 1.*
4. A polynomial with ten parameters is fitted to ten yearly means. What
   happens?
   *It passes through every point: χ² = 0, nothing is left to test, and its
   forecast is unreliable; for the weather log it says 307 °C for 2026.*
5. Which of the two can many GPU cores share out: the sum of a million
   squares, or the longest run of heads in a million coin tosses?
   *The sum of squares: each square needs only its own number. Each step of
   the run length needs the count of the toss before.*
6. Why do ATLAS and CMS make their first trigger decision in FPGAs?
   *The decision is due within microseconds, 40 million times a second,
   with the same delay every time.*
7. `fit_line.py` was edited after `results/fit.txt` was written; nothing
   else changed. Which steps must run again?
   *Only the fit; the figure reads `yearly_means.csv`, which has not
   changed.*
8. Which of these belongs in Git: `environment.yml`, `results/fit.svg`, the
   conda environment folder?
   *`environment.yml`: the results are made by `rebuild.sh`, the environment
   by conda from `environment.yml`.*

## Paired seminar

[Seminar 9 · Snakemake](../seminars/seminar_09.md) writes the chain of the
lecture as rules: a workflow that downloads the daily record of the Vilnius
station from NOAA, makes the yearly means, fits a line (+0.55 ± 0.11 °C per
decade, 1991–2024) and draws it, and reruns only the fit and the figure when
the years change (1961–2024: +0.39 ± 0.06). In pairs, LLMs allowed, the room
extends it to a second station with a wildcard and asks whether Warsaw warms
faster than Vilnius: +0.81 ± 0.12 against +0.55 ± 0.11, a difference of
0.26 ± 0.16 that 34 years cannot settle.

## Slides that left the deck

On 1 December 2026 the deck became the last lecture of the semester and
took in hardware and reproducibility (design:
`docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md`).
The deck of 10 November can be read with
`git show 4c9fbb8:lectures/content/slides/09_Parameter_Estimation_and_Fitting.md`.

| Earlier slides | What happened | Reason |
|--|--|--|
| Walking Downhill: the update rule, three steps by hand, a step too large, the step size live, descent for a line, the path and the 3D valley | For the Curious, slides 89–99 | The lecture keeps the closed form; the descent is not needed for the answer |
| A Curve: the yearly cycle, its descent and its residuals; neighbouring days; the trend from 3648 days; too few parameters | For the Curious, slides 76 and 100–110 | The main path fits the line only |
| Why the Squares; How Probable Is 2016?; the logarithm; the derivatives of χ² for a line; why x counts from 2016; the slope as r times the spreads; σₐ in closed form; the intercept and its ±; the line's value for 2026; why Δχ² = 1; the ten years in a table and the sums pushed through; the ± with more years | For the Curious, slides 75–88 | Derivations and variance algebra leave the main path (lecturer, 1 Dec 2026: "I lost track at the end with variances / covariances") |
| What χ² Should Be; When χ² Is Not a Test; A Shift the Fit Cannot See; The Same Line by Every Method | For the Curious, slides 106–112 | Degrees of freedom are not on the main path any more |
| Reporting a Fit as a list and two sentences | A table, slide 56 | Schematic slides |
| Which μ Fits Four Hours? (misses, squares and S in three clicks) | Replaced on 3 December by slides 19–21, one step each | Lecturer, 3 Dec 2026: "a more gradual introduction, it gets very complicated very fast" |
| Ten Years Around a Flat Line; The Likelihood of Ten Years; Maximum Likelihood Is Minimum χ² | For the Curious, slides 72–74, on 3 December; χ² is introduced in words on slide 31 | The same |
| The Slope of S by Formula and by Nudge; Too Many Parameters (the table of six polynomials) | For the Curious, slides 70–71, on 7 December | Lecturer, 7 Dec 2026: "Review and simplify"; slide 25 already checks the derivative, slide 51 carries the numbers of the table |
| A Checklist for a Fit | Removed on 7 December | It repeated the table of slide 56 |
| The Python runners of the main path (squares and coin tosses, pairs, the five sums, the save times) | Tables, on 7 December evening; demos with sliders follow | Lecturer, 7 Dec 2026: "I usually don't have time to go through python snippets, let's focus on interactive demos with sliders, 3d rotations" |
| The weather log and the question before the hardware (slides 2–4) | Slides 12–14, on 7 December, after the hardware, which no longer uses the log | Lecturer, 7 Dec 2026: "first hardware, no need for slides 2-4" |
| The two quizzes on gradient descent and degrees of freedom, the slope of three points and the honest ± of 3648 days | Replaced by quizzes on hardware and reproducibility | Their topics left the main path |

## Further reading

- **J. R. Taylor**, *An Introduction to Error Analysis*: chapter 8, the
  straight line by least squares, with the uncertainties of slope and
  intercept.
- **R. J. Barlow**, *Statistics: A Guide to the Use of Statistical Methods
  in the Physical Sciences*: likelihood, χ² and fitting.
- **R. Aaij et al.**, *Allen: A high level trigger on GPUs for LHCb*,
  Computing and Software for Big Science 4, 7 (2020),
  [arXiv:1912.09161](https://arxiv.org/abs/1912.09161): the GPU trigger of
  slide 9.
- **ATLAS Collaboration**, *The ATLAS trigger system for LHC Run 3*,
  [arXiv:2401.06630](https://arxiv.org/abs/2401.06630): the Level-1 trigger
  and the software trigger.
- **CMS Level-1 trigger**, talks at CHEP 2024
  ([indico.cern.ch/event/1338689](https://indico.cern.ch/event/1338689/contributions/6076477/))
  and IEEE 2020 ([indico.global/event/6798](https://indico.global/event/6798/contributions/57473/)):
  FPGAs, a fixed latency of about 4 µs, 100 to 110 kHz.
- **Snakemake** documentation, [snakemake.readthedocs.io](https://snakemake.readthedocs.io):
  the tool of the seminar.

## Take-aways

- A CPU runs a few long chains of different steps; a GPU runs one step on
  millions of independent numbers; an FPGA is wired for one computation and
  answers after a fixed delay. The work decides which one pays.
- A model is a formula with parameters; fitting sets them by making one
  measure of the miss as small as it can be. The mean is the value with the
  smallest sum of squared misses.
- With Gaussian scatter, the most probable parameters have the smallest
  χ² = Σ(y − model)² / σ²: maximum likelihood is least squares.
- One σ of a parameter raises χ² by 1. For the ten yearly means the slope
  is −0.56 ± 0.77 °C per decade: ten years cannot tell a trend from zero.
- Residuals show what χ² hides; more parameters always lower χ², and a
  curve through every point forecasts nonsense.
- An analysis written as a chain of files, with one command that rebuilds
  it from the raw file, can be checked: delete the results, rebuild,
  compare. Git keeps what cannot be made, and a rule says what each step
  reads and writes.
