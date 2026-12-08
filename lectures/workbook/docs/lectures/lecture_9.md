# 9: Hardware, Fitting, Reproducibility

The last lecture of the course, on 8 December 2026, has two parts. **Part 1,
hardware**: the parts of a computer, the transistor they are built from, how
chips are made, memory, the CPU and the GPU, work that runs in parallel and
work that does not, the FPGA, the trigger chains of the LHC experiments and
the computing behind them, and current directions in hardware. **Part 2,
fitting and automation**: a straight line through ten yearly means of one
weather station, found by gradient descent, with its uncertainty,
−0.56 ± 0.77 °C per decade, so ten years cannot tell; a second descent on
the D⁰ mass peak measured at LHCb; then the analysis as a chain of steps
that one command reruns. The seminar of the same afternoon writes such a
chain with Snakemake.

The slides are schematic: figures, live demos, a formula with its numbers.
The section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

## What the lecture covers

1. **Part 1 · Hardware** (slides 2–26): the main parts of a computer and a
   laptop opened down to its processor (video); transistors and logic gates,
   one transistor switching (video), transistors per chip 1971–2024, how
   chips are printed (video); the memory hierarchy (demo) and one bit of RAM
   (video); a laptop CPU and a graphics card, a CPU and a GPU painting a
   picture (video); parallel and sequential work, a GPU against a CPU
   (video), a sum in parallel (demo), Amdahl's law (demo); the FPGA; the trigger chains of ATLAS,
   CMS and LHCb, a trigger cut on LHCb data (demo), the grid (video); four kinds of chips; current directions in hardware, a quantum chip (video); a quick
   check.
2. **Part 2 · Fitting** (slides 27–73):
   - the data: an hourly weather log and its yearly means (slides 28–30);
   - one parameter, four values: the misses, the sum of squared misses, S
     against μ (demo), the derivative (demo) and the derivative of a square
     (slides 31–37);
   - gradient descent: the update rule, a short video, the step size (demo),
     the minimum of S is the mean (slides 38–43);
   - fitting a line: two models, two trial lines, gradient descent for two
     parameters, the descent path on the surface of S(a, b) (the main demo),
     the same descent on the data, the least-squares line (slides 44–51);
   - a second example: the D⁰ meson at LHCb and gradient descent on its peak
     (demo), where the starting values decide (slides 52–53);
   - the uncertainty of the slope: error bars, σ, the Gaussian, the pull and
     χ², χ² of a trial line (demo), χ² around its minimum (demo), intervals
     of the slope, leaving one year out (demo) (slides 54–64);
   - residuals: the residuals of the line, overfitting (demo), when to add a
     parameter, what residuals show (slides 65–70);
   - the result: reporting a fit, the trend of the ten years and how many
     years it needs (demo) (slides 71–73).
3. **Automation** (slides 74–83): the analysis as a chain of files;
   `rebuild.sh`; rebuild and compare; the environment file; what goes into
   Git; the README; out-of-date steps (demo); the chain as rules.
4. **Recap** (slide 84) and **Check Yourself** (slides 85–93).

Eight **Quick Check** slides (26, 37, 43, 51, 59, 64, 69 and 82) ask the
room one question each; the answer appears on a click.

## Mathematics used for the first time

The lecture teaches each tool once, where it is first needed, with numbers.

| Tool | Slide | As taught there |
|--|--|--|
| A logarithmic axis | 7, 9, 17 | Each mark ten times the one below: transistor counts from 2 300 to 208 billion; access times from 0.3 ns to 0.1 ms; cores from 1 to 100 000 |
| Σ, the sum of squared misses S | 33 | S(25) = 5.29 + 0.36 + 0.16 + 1.96 = 7.77 |
| The derivative | 35–36 | The secant's slope (S(μ + h) − S(μ)) / h becomes the tangent's as h shrinks: 1.8, −1.8, −2.16, −2.196 → −2.2; d(y − μ)²/dμ = −2(y − μ) |
| Gradient descent, the step size η | 39–41 | μ ← μ − η · dS/dμ; from 20 with η = 0.1: 24.22, 25.064, 25.233; η = 0.3 flies off |
| Setting a derivative to zero | 42 | Where the steps stop, the slope is zero: the mean |
| A partial derivative | 47 | ∂S/∂a: the slope of S when only a moves; from (0, 7): −5.24 and −3.20 |
| An error bar, σ | 55–56 | ± σ on each yearly mean, σ = 0.70 °C from the scatter of the ten |
| The Gaussian, a density | 57 | μ = 7.16, σ = 0.70 °C: 68 % within ± σ, 95 % within ± 2σ |
| A pull, χ² | 58, 60 | 2016: (7.605 − 7.16) / 0.70 = 0.636 error bars, squared 0.40; the flat line's χ² is 9.08 |
| Δχ² = 1 | 61 | One σ of the slope raises χ² from 8.56 to 9.56 |

## The lecture, part by part

The lecture is slides 1–84 and its notes add up to about 158 min, of which
19 min are nine videos: more than the two-hour slot, so leave some out (the
list below). Slides 85–93 are the self-check quizzes, outside lecture time.
To jump, type the slide number and press Enter.

| Slides | Part | About |
|--|--|--|
| 1–26 | Opening and Part 1 · Hardware | 56.5 min, 18 of them videos |
| 27–53 | Part 2: the data, one parameter, gradient descent, a line, the D⁰ peak | 47 min |
| 54–73 | Part 2: the uncertainty, residuals, the result | 34.5 min |
| 74–83 | Automation | 18.5 min |
| 84 | Recap | 1 min |

To fit two hours, leave out some of:

- videos: slide 4 (a laptop opened), slide 8 (EUV lithography), slide 10
  (one bit of RAM), slide 14 (a GPU against a CPU), slide 22 (the grid), slide 25
  (the quantum chip): about 12.5 min;
- slide 60 (a line moved by hand), slide 63 (leaving one year out) and
  slide 67 (overfitting), about 8 min;
- slides 16–17 (Amdahl's law), about 4.5 min.

- **Do not cut** slides 31–36 (one parameter, step by step), slides 39–42
  (gradient descent), slide 48 (the descent on the surface of S(a, b), the
  main demo), slide 61 (χ² around its minimum) and slide 73 (the trend of
  the ten years).
- **Live demos**: slides 9, 15, 17, 21, 32–34, 35, 41, 48, 49, 53, 60, 61,
  63, 67, 73 and 81. Each follows the presenter's window in the audience window; its moves
  are in the speaker note.
- No slide runs Python.
- **Videos** (slides 4, 6, 8, 10, 12, 14, 22, 25, 40) play from the
  course's video release and have sound: check the room's speakers.
- **Every number on a hardware slide** has its source in
  [the facts file of the course repository](https://github.com/mindaugassarpis/CERN_lessons_on_data_analysis/blob/main/docs/research/2026-12-week9-hardware-facts.md);
  every number of the fitting part is printed by
  `python figures/src/fitting.py`.

## Lecture notes

### Part 1 · Hardware (slides 2–26)

Every computer, from a phone to a CERN server, has the same main parts
(slide 3). The CPU (central processing unit) runs a program, one step after
another; the GPU (graphics processing unit), first built for pictures, does
one step on many numbers at once; memory (RAM) holds what is being worked
on and loses it when the power goes off; storage, an SSD, keeps the files;
the network reaches other computers. The laptop of the slides, an Apple M2
Pro, has 12 CPU cores, 19 GPU cores, 16 GB of memory and a 1 TB SSD. The
video of slide 4 opens such a laptop down to its processor.

All of it is built from transistors (slide 5). A transistor is a switch with
no moving parts: a voltage on its gate opens a channel in the silicon, and
current flows (1), or it does not (0). Two switches in a row pass current
only when both are on: an AND gate; two side by side: an OR gate. Gates make
adders, adders make a CPU. The video of slide 6 shows one transistor of
today, a FinFET, switching. The Intel 4004 of 1971 had 2 300 transistors;
Apple's M2 Pro has 40 billion, Nvidia's B200 208 billion (slide 7). On an
axis where each mark is ten times the one below, fifty years of doubling
about every two years is a straight line: about 26 doublings. Chips are
printed with light of 13.5 nm, in machines made by one company, ASML: the
video of slide 8 opens one, with the photomask, the mirrors that carry the
light to the wafer, and the stage that steps one design about 100 times
across a 300 mm wafer in 18 seconds.

The CPU waits for numbers more often than it computes (slide 9). Close to
it sits a little fast memory, farther away a lot of slow memory: a register
answers in under 1 ns, the cache in a few ns, RAM in about 100 ns, an SSD in
about 0.1 ms, as long as about 300 000 register reads. If a register read
took one second, RAM would take 5.6 minutes and an SSD 3.9 days. One bit of
RAM is one transistor and one capacitor (slide 10).

A graphics card's GPU has thousands of small cores, 16 384 in an Nvidia RTX
4090, against the laptop CPU's twelve (slide 11). A GPU core does not run
Python: a program copies an array to the card's own memory, 24 GB on that
card, names one operation, and the card applies it to every element at once.
Whether that helps depends on the work (slide 13). Brightening a photo
multiplies each of its 12 million pixels by the same number: no pixel needs
another, so every pixel can have its own core. A savings account at 1 % a
month grows from 100 € to 112.68 € in 12 months, each month from the balance
of the month before: the months run one after another, however many cores
there are. Even a sum can be shared out (slide 15): added in pairs, eight
numbers take three rounds, 4 5 14 8, then 9 22, then 31; a million numbers
take 20 rounds, since 2²⁰ = 1 048 576 is the first power of two above a
million, against 999 999 additions in a row. No program splits entirely: if a
fraction p of the work runs in parallel on N cores and the rest, 1 − p, one
step after another, the speed-up is S(N) = 1 / ((1 − p) + p / N), Amdahl's law
(slides 16–17). With p = 95 %, 12 cores give 7.74 times, 16 384 cores 19.98
times, and no number of cores more than 1 / (1 − p) = 20.

An FPGA (field-programmable gate array) has no program that runs step by
step (slide 18). It is a grid of logic blocks, and loading a file connects
some of them into one circuit: four energies added, the sum compared with a
threshold, keep or drop. All blocks work at every tick of the chip's clock,
so the answer comes after the same few steps every time. An ASIC is wired
once, when it is made.

The LHC experiments use all of them (slide 19). The bunches of protons cross
every 25 ns, 40 million times a second. ATLAS and CMS decide first in
FPGA-based hardware, the Level-1 trigger: within 2.5 µs at ATLAS and about
4 µs at CMS they keep about 100 000 crossings a second, one in 400. A farm
of CPUs, the software trigger, then keeps a few thousand a second (ATLAS:
about 3000). LHCb has no hardware trigger since 2022: about 500 graphics
cards reconstruct all crossings with colliding bunches, 30 million a second
or about 5 TB a second. What a cut does to real data is shown on an LHCb file (slides 20–21,
the LHCb masterclass file of the CERN Open Data Portal, record 401): 91 583
pairs of a kaon and a pion, each with the mass of the pair and its
transverse momentum pT, the momentum across the beam. Pairs from a D⁰ meson
make a peak at 1865 MeV/c² on random pairs, and carry more pT on average
(4165 against 3232 MeV/c). A threshold on pT lowers the number kept and makes
the peak stand out: at 6000 MeV/c, 4 % of the candidates remain and the ratio
of D⁰ to random pairs under the peak rises from 0.78 to 4.95, but 89 % of
the D⁰ are lost, and above about 7000 MeV/c the ratio falls again. What is kept goes to the CERN Data Centre and from
there to the Worldwide LHC Computing Grid, about 365 000 jobs at once on
800 000 cores (slide 22). The table of slide 23 sums up the four
kinds of chips: a CPU for a few long chains of different steps, a GPU for
one step on millions of numbers, an FPGA for one fixed computation with a
fixed delay, an ASIC for one computation for good.

Current directions (slide 24): transistors with the gate all around the
channel (TSMC's "2 nm" chips, in production since late 2025; "2 nm" is a
name, the smallest repeating distances are tens of nanometres); several
chips in one package (Nvidia's B200: two dies, 208 billion transistors);
quantum chips (Google's Willow, December 2024, 105 qubits, slide 25); and at
CERN the High-Luminosity LHC from about 2030, with up to 200 collisions per
crossing and new FPGA triggers that decide within 10 to 12.5 µs.

### Part 2 · Fitting: the data (slides 27–30)

The data of the fitting part is one file, `weather.csv`: one weather
station, one row per hour, from 1 January 2016 00:00 to 31 December 2025
23:00. Each row holds the time, the air temperature in °C (`temp_c`), the
relative humidity in % and the wind speed in m/s. That is 87 672 hours,
3653 days of 24 hours. For five days, 22 to 26 July 2019, the temperature
sensor was down, and the station wrote `-999` in 120 rows: a mark for "no
reading", not a temperature. Without them, 87 552 measured hours remain,
and their mean is 7.16 °C. The mean of each year makes ten points (slide
26); two of them, picked, give any answer: from 2017 to 2023 the yearly mean
rose by 1.80 °C, from 2023 to 2025 it fell by 2.33 °C. A fit uses all ten
points at once and says how sure its answer is.

### One parameter, four values (slides 31–37)

The maths of the fit is built on the smallest fit there is: one number μ for
four values, the four measured hours of the evening of 21 July 2019: 27.3,
25.6, 24.6 and 23.6 °C. A guess by eye, 25 °C, misses each hour by its value
minus the guess: +2.3, +0.6, −0.4 and −1.4 (slide 32). Added as they are,
the misses cancel (+1.1); squared, they are all positive and a large miss
counts most: S(25) = 5.29 + 0.36 + 0.16 + 1.96 = 7.77 (slide 33). That sum of
squared misses, S(μ), is the measure of the miss. Against μ it is a
parabola, lowest at 25.275 °C, the mean of the four (slide 34). The
derivative is the slope of S at one point (slide 35): the slope of the
secant through μ and μ + h, (S(μ + h) − S(μ)) / h, becomes the slope of the
tangent as h shrinks; at μ = 25: 1.8 for h = 1, −1.8, −2.16, −2.196 for
h = 0.1, 0.01, 0.001, and −2.2 in the limit. The rule for the derivative of
a square, d(y − μ)²/dμ = −2(y − μ), summed over the four hours, gives −2.2
exactly (slide 36).

### Gradient descent (slides 38–43)

The derivative says which way S falls. Gradient descent steps that way, a
little, and repeats: μ ← μ − η · dS/dμ, with η, the step size, chosen by hand
(slide 39). Where the slope is negative μ grows, where it is positive μ
shrinks; the steps shorten by themselves, because the slope goes to zero at
the bottom. From μ = 20 with η = 0.1 the slope is −2 × (101.1 − 80) = −42.2,
so μ becomes 20 + 0.1 × 42.2 = 24.22; then 25.064, 25.233: the gap to 25.275
shrinks fivefold each step (slide 41). Each step multiplies the gap by
1 − 8η: η = 0.1 settles, 0.2 zigzags and settles, 0.25 swings for ever
between 20 and 30.55, 0.3 flies off, and 0.01 creeps. Where the steps stop,
the slope is zero (slide 42): −2 Σ(yᵢ − μ) = 0 gives μ = (sum of the values)
/ (number of values), the mean: 25.275 °C for the four hours, 7.16 °C for
the ten yearly means. A computer finds the best fit of almost any model this
way; the same idea trains neural networks.

### Fitting a line (slides 44–53)

A constant has one parameter, μ; a line T = a·x + b two, the slope a and the
intercept b, with x the year counted from 2016 (slide 45). For each line, S
adds up the squared misses of the ten yearly means: a flat line at 7.16
gives 4.45, a line rising 0.1 °C a year from 6.7 gives 6.19 (slide 46). The
update rule moves both parameters at once, each against its own slope of S,
its partial derivative (slide 47): from a = 0, b = 7 and η = 0.003,
∂S/∂a = −5.24 and ∂S/∂b = −3.20, so the first step goes to a = 0.0157,
b = 7.0096. Over the slope and the intercept S is a surface, a narrow valley
(slide 48): the path crosses it, then creeps along its floor to
a = −0.056 °C a year (−0.56 per decade, the unit used from here on) and
b = 7.41 °C. Across the valley S is 103 times steeper than along it, so one
η has to suit both; above η = 0.0034 the steps overshoot across the valley
and fly off. On the data (slide 49) the same walk is a line that swings, then
settles; with one year per step instead of all ten, stochastic gradient
descent, the way neural networks are trained, the line ends near the best
line but keeps swinging. The end of the path is the least-squares line
(slide 50): S = 4.20, through the middle year and the mean, (4.5, 7.16).

The same method fits a physics measurement (slides 52–53). LHCb recorded
91 583 pairs of a kaon and a pion and computed the mass of each pair (the
LHCb masterclass file of the CERN Open Data Portal, record 401). Where the
pair came from a D⁰ meson, the mass sits near 1865 MeV/c²: a peak on the flat
part of random pairs. In 45 bins of 2 MeV/c², each count n scatters by
about √n. The model is a Gaussian on a straight line; gradient descent on χ²
over the peak's position μ and width σ, with the other three parameters
held at their best values, finds μ = 1864.47 MeV/c² and σ = 7.65 MeV/c², χ² =
53.36, from a start near the peak. From a start far from it the surface is a
flat plain where the slope says nothing: the walk misses the peak. The
starting values decide.

### The uncertainty of the slope (slides 54–64)

Each yearly mean gets an error bar of ± 0.70 °C (slide 55): σ, the scatter
of the ten means themselves, s = √(4.451 / 9) (slide 56); seven of the ten
bars reach 7.16 °C, about two in three, as the Gaussian of slide 57 says. A
miss is then counted in error bars before it is squared (slide 58): 2016
lies 7.605 − 7.16 = 0.445 °C above the flat line at 7.16, which is 0.636
error bars, its pull; squared, 0.40. χ², "chi-squared", adds these squares
over all points: 9.08 for the flat line, 8.56 for the least-squares line
(slide 60), which is S = 4.20 divided by 0.70². Moving the slope away from
its best value and letting the intercept follow, χ² rises as a parabola from
8.56 (slide 61). Where it has risen by 1 lies one standard deviation of the
slope: −0.56 ± 0.77 °C per decade. Zero, no trend, lies 0.72 σ away; the
68 % interval runs from −1.3 to +0.2, the 95 % interval from −2.1 to +1.0
(slide 62). Leaving one year out shows how much a single year weighs
(slide 63): without the cold 2025 the slope is +0.22 ± 0.90 °C per decade,
without the warm 2023 −1.03 ± 0.81; the ten such slopes scatter by about
one σ, and every interval contains zero. Ten years of one station are too
few to measure a trend of this size.

### Residuals and the result (slides 65–73)

What the line leaves, the residuals, sums to zero; the largest, 2023, is
1.29 °C above the line (slide 66). More parameters always lower χ²: a
polynomial of degree 9 has ten parameters, passes through all ten points
with χ² = 0, and forecasts 307 °C for 2026 (slide 67). A parameter is worth
adding when it lowers χ² by clearly more than 1; the slope of the ten years
lowers it by 0.52, so the data do not yet ask for it (slide 68). Residuals
show what χ² hides (slide 70): a pattern means a missing term, a run of
points on one side means neighbouring points are alike and the ± is too
small, and one point far off is checked at its source (2019 typed as 2.27
instead of 7.27 has a pull of −6.2 and turns the slope to +0.35 °C per
decade).

A fit is reported with its model, its data and where σ comes from, the
method, each parameter with its ± and unit, χ², a figure with the
residuals, and what the ± leaves out, such as a new sensor or a moved
station, which moves every later year together (slide 72). In one sentence:
a least-squares line through the ten yearly means, 2016–2025, σ = 0.70 °C
each from their scatter, gives −0.56 ± 0.77 °C per decade, χ² = 8.56 for ten
points and two parameters. With the same σ, the ± of a slope falls as N to
the power 1.5 (slide 73): twenty years would measure it to ± 0.27, forty to
± 0.10.

### Automation (slides 74–83)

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

A step is out of date when one of its inputs, data or script, was saved
after its output (slide 81): after an edit of `fit_line.py` only the fit
runs; after an edit of the first script, all four, since each rerun output
is newer than the next step's input. Written as rules, each step says what
it reads, what it writes and which script makes it; a tool such as Snakemake
reads the rules, draws the chain itself and runs only what is out of date.

## Check yourself

No quiz interrupts the lecture. The deck closes with a self-check section,
slides 85–93: eight quiz slides for students to try afterwards. The same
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

[Seminar 9 · Snakemake](../seminars/seminar_09.md) writes such a chain as
rules, for six weather stations around the Baltic Sea at once: one rule with
a wildcard downloads each station's daily record from NOAA, the next ones
make the yearly means and fit a line per station, and a summary draws the
warming stripes of every station beside its slope. `snakemake -c 4` runs the
independent jobs of different stations at the same time, the work that
splits of Part 1, and `snakemake --dag` draws the chain as a picture. In
pairs, LLMs allowed, the room asks whether the warming sped up after 1990:
every station is faster, but none by enough to be sure (Vilnius:
0.41 ± 0.24 °C per decade faster).

## Slides that left the deck

On 1 December 2026 the deck became the last lecture of the semester and
took in hardware and reproducibility (design:
`docs/superpowers/specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md`).
On 7 December it was reworked into two parts with gradient descent at the
centre of the fit (design:
`docs/superpowers/specs/2026-12-07-lecture-9-two-parts-descent-design.md`).

| Earlier slides | What happened | Reason |
|--|--|--|
| The section For the Curious (the closed form with its five sums, the likelihood, the tables of χ² and pulls, the yearly cycle, the derivations, the pendulum and the D⁰ fits) | Parked in `lectures/content/parked/09_for_the_curious.md`; the D⁰ peak is on the main path as a second example of gradient descent | Lecturer, 7 Dec 2026: "No need for 'for the curious' just make sure everything flows nicely" |
| Python runners, number-heavy tables (notation, three steps by hand, χ² year by year) | Demos with sliders and 3D surfaces | Lecturer, 7 Dec 2026: "I usually don't have time to go through python snippets, let's focus on interactive demos with sliders, 3d rotations"; "some slides are mathematical, heavy on numbers some are figurative again" |
| Gradient descent in For the Curious | The centre of Part 2, slides 35–50 | Lecturer, 7 Dec 2026: "These surfaces with a path downhill are very good, I want them as the main star of the fitting lecture but with self contained introduction to the maths behind it" |
| A short hardware part | Part 1, slides 2–23, with videos | Lecturer, 7 Dec 2026: "There is too little about hardware, I want to introduce a bit the main components, show something about GPU, show something about future hardware, some videos on transistors" |
| Titles stated as principles, questions or slogans | Titles that name what the slide shows | Lecturer, 7 Dec 2026: "'A model has parameters' is not a statement for a lecture"; "no question first"; "I like laconic / textbook like lectures" |

## Further reading

- **J. R. Taylor**, *An Introduction to Error Analysis*: chapter 8, the
  straight line by least squares, with the uncertainties of slope and
  intercept.
- **Branch Education**, *How do Transistors Build into a CPU?* (2025), *How
  does Computer Memory Work?* (2024) and *How do Graphics Cards Work?*
  (2024), on YouTube: the long versions of the videos of slides 4, 6, 10
  and 14.
- **Branch Education**, *The EUV Photolithography System* (2025), made with
  input from ASML; **CERN**, the Worldwide LHC Computing Grid (CERN
  Document Server);
  **Google Quantum AI**, *Meet Willow* (2024); **3Blue1Brown**, *Gradient
  descent, how neural networks learn*: the videos of slides 8, 18, 21
  and 36.
- **R. Aaij et al.**, *Allen: A high level trigger on GPUs for LHCb*,
  Computing and Software for Big Science 4, 7 (2020),
  [arXiv:1912.09161](https://arxiv.org/abs/1912.09161): the GPU trigger of
  slide 17.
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

- A computer is a CPU, a GPU, memory, storage and a network, all built from
  transistors: 2 300 on one chip in 1971, 208 billion in 2024.
- A CPU runs a few long chains of different steps; a GPU runs one step on
  millions of independent numbers; an FPGA is wired for one computation and
  answers after a fixed delay. The work decides which one pays.
- A fit makes one measure of the miss, the sum of squared misses S, as small
  as it can be. Gradient descent finds that lowest point by stepping against
  the slope of S, again and again; the step size decides whether it creeps,
  settles or flies off. For one number the answer is the mean.
- One σ of a parameter raises χ² by 1. For the ten yearly means the slope
  is −0.56 ± 0.77 °C per decade: ten years cannot tell a trend from zero.
- Residuals show what χ² hides; more parameters always lower χ², and a
  curve through every point forecasts nonsense.
- An analysis written as a chain of files, with one command that rebuilds
  it from the raw file, can be checked: delete the results, rebuild,
  compare. Git keeps what cannot be made, and a rule says what each step
  reads and writes.
