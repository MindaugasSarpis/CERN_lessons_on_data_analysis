# 9: Hardware, Fitting, Reproducibility

The last lecture of the course, on 8 December 2026, has two parts. **Part 1,
hardware**: the parts of a computer, the transistor they are all built from
and fifty years of its shrinking, the CPU and the GPU, work that splits
across many cores and work that does not, the FPGA, how the LHC experiments
use all three to choose, 40 million times a second, which collisions to
keep, and what comes next. **Part 2, fitting and automation**: ten years of
one weather station and whether it got warmer, answered by a straight line
found by walking downhill on the sum of squared misses, with its
uncertainty: −0.56 ± 0.77 °C per decade, so ten years cannot tell; then the
fit as a chain of steps written down, so that one command makes the answer
again from the raw file. The seminar of the same afternoon writes such a
chain with Snakemake.

The slides are schematic: diagrams, figures, live demos, a formula with its
numbers. The section **Lecture notes** below says in full sentences what
the slides leave to the spoken word.

## What the lecture covers

1. **Part 1 · Hardware** (slides 2–20): the main parts of a computer; the
   memory hierarchy; transistors, with two videos (how one switches, a zoom
   from a CPU down to its transistors) and fifty years of transistor counts;
   how chips are printed (a video on EUV lithography); a laptop CPU against
   a graphics card, with two videos (a CPU and a GPU painting a picture,
   inside a GPU chip); work that splits and work that does not; a sum on
   many cores in pairs (a demo); the FPGA; one collision's way to the disk at
   ATLAS, CMS and LHCb; which chip for which work; what comes next, with a
   video of a quantum chip; a quick check.
2. **Part 2 · Fitting** (slides 21–66):
   - the weather log and two years picked from ten (slides 22–24);
   - one number for four hours: the misses, why they are squared, the sum
     S, S against μ, the derivative and the derivative of a square
     (slides 25–32);
   - walking downhill: the update rule, three steps by hand, the step size
     live (a demo), where the steps stop: the mean (slides 33–38);
   - a line through ten years: two guessed lines, the update rule for a
     line, the path on the map of S(a, b) and **the path down the turning
     valley of S(a, b), with the step size live** (a demo), the best line
     (slides 39–46);
   - the uncertainty of the slope: error bars, σ, the Gaussian, a miss in
     error bars, χ² with a line moved by hand (a demo), Δχ² = 1, ten years
     cannot show the trend (slides 47–57);
   - what the line misses: residuals, a curve through every point,
     when a parameter earns its place, reading residuals (slides 58–63);
   - writing up the fit and the trend of the ten years (slides 64–66).
3. **Automation** (slides 67–76): the fit as a chain of files;
   `rebuild.sh`; delete the results, rebuild, compare; the environment
   written down; what goes into Git; the README; a step out of date; the
   same steps as rules.
4. **Recap** (slide 77), **For the Curious** (slides 78–133, outside the
   lecture time) and **Check Yourself** (slides 134–142).

Eight **Quick Check** slides (20, 32, 38, 46, 52, 57, 62 and 75) ask the room
one question each; the answer appears on a click.

## Mathematics used for the first time

The lecture teaches each tool once, where it is first needed, with numbers.

| Tool | Slide | As taught there |
|--|--|--|
| A logarithmic axis | 8 | Each mark ten times the one below: transistor counts from 2 300 to 208 billion fall on a straight line |
| Σ, a hat | 28 | Read aloud, with the four hours as the example |
| The derivative | 30–31 | The slope of S for a small nudge h; the rule d(y − μ)²/dμ = −2(y − μ) |
| Gradient descent, the step size η | 34–36 | μ ← μ − η · dS/dμ; from 20 with η = 0.1: 24.22, 25.064, 25.233; η = 0.3 flies off |
| Setting a derivative to zero | 37 | Where the steps stop, the slope is zero: the mean |
| A partial derivative | 42 | ∂S/∂a: the slope of S when only a moves; from (0, 7): −5.24 and −3.20 |
| An error bar | 48 | ± σ on each yearly mean: 2016, 7.60 ± 0.70, a bar from 6.90 to 8.30 °C; 7 of 10 bars reach 7.16 |
| The Gaussian bell, a density | 50 | μ = 7.16, σ = 0.70 °C: 68 % of the area within ± σ, 95 % within ± 2σ; 0.57 per °C at the top |
| A pull, χ² | 51, 53 | 2016: (7.605 − 7.16) / 0.70 = 0.636 error bars, squared 0.40; the flat line's χ² is 9.08 |

## The lecture, part by part

The lecture is slides 1–77 and its notes add up to about 139 min, of which
14 min are six videos. Slides 78–133 are the optional section For the
Curious (the closed form with its five sums, the likelihood, the tables of
χ² and pulls, the yearly cycle, the derivations moved off the main path,
the CERN examples) and slides 134–142 the self-check quizzes; neither takes
lecture time. To jump, type the slide number and press Enter.

| Slides | Part | About |
|--|--|--|
| 1–20 | Opening and Part 1 · Hardware | 43 min, 14 of them videos |
| 21–38 | Part 2: the weather log, four hours, walking downhill | 30.5 min |
| 39–66 | Part 2: the line, its uncertainty, what it misses, the write-up | 45.5 min |
| 67–76 | Automation | 18.5 min |
| 77 | Recap | 1 min |

If time runs short:

- leave out videos: slide 7 (inside a CPU), slide 9 (EUV lithography),
  slide 12 (inside a GPU) and slide 19 (the quantum chip), about 9 min;
- leave out slide 53 (the line moved by hand) and slide 60 (a curve
  through every point), about 5 min.

- **Do not cut** slides 25–31 (the four hours, step by step), slides 34–37
  (walking downhill), slide 44 (the path down the valley, the main demo),
  slides 54–56 (the slope and its ±) and slide 66 (the trend of the ten
  years).
- **Live demos**: slide 14 (sums in pairs: "next round"), slide 36 (the
  step size on the four hours), slide 44 (the path down the valley of
  S(a, b): η, play, the views, drag to turn), slide 53 (a line the room
  moves by hand). Each follows the presenter's window in the audience
  window; slide 31 steps one click at a time.
- No slide of the main path runs Python; the runners left are in For the
  Curious.
- **Videos** (slides 6, 7, 9, 11, 12, 19) play from the course's video
  release and have sound: check the room's speakers.
- **Every number on a hardware slide** has its source in
  [the facts file of the course repository](https://github.com/mindaugassarpis/CERN_lessons_on_data_analysis/blob/main/docs/research/2026-12-week9-hardware-facts.md);
  every number of the fitting part is printed by
  `python figures/src/fitting.py`.

## Lecture notes

### Part 1 · Hardware (slides 2–20)

Every computer, from a phone to a CERN server, has the same main parts
(slide 3). The CPU (central processing unit) runs a program, one step after
another; the GPU (graphics processing unit), first built for pictures, does
one step on many numbers at once; memory (RAM) holds what is being worked
on and loses it when the power goes off; storage, an SSD, keeps the files;
the network reaches other computers. The laptop of the slides, an Apple M2
Pro, has 12 CPU cores, 19 GPU cores, 16 GB of memory and a 1 TB SSD.

The CPU waits for numbers more often than it computes (slide 4). Close to
it sits a little fast memory, farther away a lot of slow memory: a register
answers in under 1 ns, the cache in a few ns, RAM in about 100 ns, an SSD in
about 0.1 ms. Each level away from the CPU is larger and slower; an SSD read
takes as long as about a million register reads.

All of it is built from transistors (slide 5). A transistor is a switch
with no moving parts: a voltage on its gate opens a channel in the silicon,
and current flows (1), or it does not (0). Two switches in a row pass
current only when both are on: an AND gate; two side by side: an OR gate.
Gates make adders, adders make a CPU. The first video (slide 6) shows one
transistor of today, a FinFET, switching; the second (slide 7) zooms from a
desktop processor down through its 17 layers of wires to transistors a few
tens of nanometres wide, next to a hair. The Intel 4004 of 1971 had 2 300
transistors; Apple's M2 Pro has 40 billion, Nvidia's B200 208 billion
(slide 8). On an axis where each mark is ten times the one below, fifty
years of doubling about every two years is a straight line: about 26
doublings from 2 300 to 208 billion. Chips are printed with light of
13.5 nm, made by a laser hitting droplets of tin, through a mask and a set
of mirrors, layer after layer (slide 9, a video of IBM Research).

A graphics card's GPU has thousands of small cores, 16 384 in an Nvidia
RTX 4090, against the laptop CPU's twelve (slide 10). A GPU core does not
run Python: a program copies an array to the card's own memory, 24 GB on
that card, names one operation, and the card applies it to every element at
once. The video of slide 11 paints one picture both ways; the one of slide
12 opens a GPU chip: 28 billion transistors in 84 blocks of 128 cores each.

Whether many cores help depends on the work (slide 13). Brightening a photo
multiplies each of its 12 million pixels by the same number: no pixel needs
another, so every pixel can have its own core, all at once. A savings
account at 1 % a month grows from 100 € to 101.00, 102.01, 103.03 and, after
12 months, 112.68 €: each month starts from the balance of the month
before, so the months run one after another, however many cores there are.
Even a sum can be shared out (slide 14). Eight numbers added one after
another take seven additions in a row. Added in pairs, four cores each add
one pair, then two cores add the four results, then one core the last two:
three rounds, 4 5 14 8, then 9 22, then 31. A million numbers take 20
rounds, since 2²⁰ = 1 048 576 is the first power of two above a million,
against 999 999 additions in a row.

An FPGA (field-programmable gate array) has no program that runs step by
step (slide 15). It is a grid of logic blocks, and loading a file connects
some of them into one circuit: in the figure, four energies are added in
pairs, the sum is compared with a threshold, and the answer is keep or
drop. All blocks work at every tick of the chip's clock, so the answer
comes after the same few steps every time. An ASIC is wired once, when it
is made.

The LHC experiments use all three (slide 16). The bunches of protons cross
every 25 ns, 40 million times a second, far more than any disk can take.
ATLAS and CMS decide first in FPGA-based hardware, the Level-1 trigger:
within 2.5 µs at ATLAS and about 4 µs at CMS they keep about 100 000
crossings a second, one in 400. A farm of CPUs, the software trigger, then
keeps a few thousand a second for the disk (ATLAS: about 3000). LHCb has no
hardware trigger since 2022: about 500 graphics cards reconstruct all
crossings with colliding bunches, 30 million a second or about 5 TB of data
a second. The table of slide 17 sums it up: a CPU for a few long chains of
different steps, a GPU for one step on millions of numbers, an FPGA for one
fixed computation with a fixed delay, an ASIC for one computation for good.

What comes next (slide 18): transistors with the gate all around the
channel (TSMC's "2 nm" chips, in production since late 2025; "2 nm" is a
name, the smallest repeating distances are tens of nanometres); several
chips in one package (Nvidia's B200: two dies, 208 billion transistors);
quantum chips (Google's Willow, December 2024, 105 qubits, slide 19); and at
CERN the High-Luminosity LHC from about 2030, with up to 200 collisions per
crossing, new FPGA triggers that decide within 10 to 12.5 µs, and GPUs in
the software triggers.

### Part 2 · Fitting: the weather log (slides 21–24)

The data of the fitting part is one file, `weather.csv`: one weather
station, one row per hour, from 1 January 2016 00:00 to 31 December 2025
23:00. Each row holds the time, the air temperature in °C (`temp_c`), the
relative humidity in % and the wind speed in m/s. That is 87 672 hours,
3653 days of 24 hours. For five days, 22 to 26 July 2019, the temperature
sensor was down, and the station wrote `-999` in 120 rows: a mark for "no
reading", not a temperature. Without them, 87 552 measured hours remain,
and their mean is 7.16 °C.

Did it get warmer? The mean of each year makes ten points (slide 23).
Picking two of them gives any answer one likes: from the cold 2017 to the
warm 2023 the yearly mean rose by 1.80 °C, from 2023 to 2025 it fell by
2.33 °C. A fit uses all ten points at once and says how sure its answer is.

### One number for four hours (slides 25–32)

The maths of the fit is built on the smallest fit there is: one number for
four values, the four measured hours of the evening of 21 July 2019: 27.3,
25.6, 24.6 and 23.6 °C. It starts with a guess by eye, 25 or 26 °C (slide
25). The miss of each hour is its value minus the guess: with 25, +2.3,
+0.6, −0.4 and −1.4 (slide 26). Added as they are, misses above and below
cancel (+1.1), so a guess far off on both sides could still add up to zero;
squared, they are all positive and a large miss counts most: 5.29 + 0.36 +
0.16 + 1.96 = 7.77 (slide 27). That sum of squared misses, S(μ), is the
measure of the miss. Plotted against μ it is a parabola, lowest at
25.275 °C, the mean of the four (slide 29). The derivative is the slope of
S at one point: how much S changes for a small step h of μ, divided by h. A
nudge of h = 0.001 at μ = 25 gives −2.196 (slide 30); the rule for the
derivative of a square, d(y − μ)²/dμ = −2(y − μ), summed over the four
hours, gives −2.2 exactly (slide 31).

### Walking downhill (slides 33–38)

The derivative says which way S falls. Gradient descent steps that way, a
little, and repeats: μ ← μ − η · dS/dμ, with η, the step size, chosen by
hand (slide 34). Where the slope is negative μ grows, where it is positive μ
shrinks; the steps shorten by themselves, because the slope goes to zero
at the bottom. From μ = 20 with η = 0.1 (slide 35): the slope is
−2 × (101.1 − 80) = −42.2, so μ becomes 20 + 0.1 × 42.2 = 24.22; then
25.064, 25.233: the gap to 25.275 shrinks fivefold each step. On slide 36
the step size is chosen live: each step multiplies the gap by 1 − 8η, so
η = 0.1 settles, 0.2 zigzags and settles, 0.25 swings for ever between 20
and 30.55, 0.3 flies off, and 0.01 creeps. Where the steps stop, the slope
is zero (slide 37): −2 Σ(yᵢ − μ) = 0 gives μ = (sum of the values) / (number
of values), the mean: 25.275 °C for the four hours, 7.16 °C for the ten
yearly means. A computer finds the best fit of almost any model this way;
the same idea trains every neural network.

### A line through ten years (slides 39–46)

A flat line has one open number, μ; a sloped line T = a·x + b two, the
slope a and the intercept b, with x the year counted from 2016 (slide 40).
For each line, S adds up the squared misses of the ten yearly means: a flat
line at 7.16 gives 4.45, a line rising 0.1 °C a year from 6.7 gives 6.19
(slide 41). The update rule now moves both numbers at once, each against
its own slope of S, its partial derivative (slide 42): from a = 0, b = 7 and
η = 0.003, ∂S/∂a = −5.24 and ∂S/∂b = −3.20, so the first step goes to
a = 0.0157, b = 7.0096. On a map of S(a, b) with lines of equal S, like
heights on a map (slide 43), the 500 steps cross a narrow valley, then
creep along it to a = −0.056 °C a year (−0.56 per decade, the unit used from
here on) and b = 7.41 °C. Slide 44 shows the same valley as a surface that
turns, with the path on it, and the step size live: across the valley S is
103 times steeper than along it, so one η has to suit both; above
η = 0.0034 the steps overshoot across the steep valley and fly off. The end
of the path is the best line (slide 45): S = 4.20, below both guesses,
through the middle year and the mean, (4.5, 7.16).

### The uncertainty of the slope (slides 47–57)

Each yearly mean gets an error bar of ± 0.70 °C (slide 48): σ, the scatter
of the ten means themselves, s = √(4.451 / 9) (slide 49); seven of the ten
bars reach 7.16 °C, about two in three as the Gaussian bell of slide 50
says. A miss is then counted in error bars before it is squared (slide
51): 2016 lies 7.605 − 7.16 = 0.445 °C above the flat line at 7.16, which is
0.636 error bars, its pull; squared, 0.40. χ², "chi-squared", adds these
squares over all points: 9.08 for the flat line; on slide 53 the room moves
a line by hand to find a smaller one, and the best line gives 8.56, which
is S = 4.20 divided by 0.70². Moving the slope away from its best value
and letting the intercept follow, χ² rises as a parabola from 8.56 (slide
54). Where it has risen by 1 lies one standard deviation of the slope:
−0.56 ± 0.77 °C per decade. Zero, no trend, lies 0.7 σ away; within one σ
the slope can be anything from −1.3 to +0.2, falling and rising lines alike
(slides 55–56). Ten years of one station are too few to measure a trend of
this size.

### What the line misses, and the write-up (slides 58–66)

What the line leaves, the residuals, sums to zero; the largest, 2023, is
1.29 °C above the line (slide 59). More parameters always lower χ²: a
polynomial of degree 9 has ten parameters, passes through all ten points
with χ² = 0, and forecasts 307 °C for 2026 (slide 60). A parameter earns
its place when it lowers χ² by clearly more than 1; the slope of the ten
years lowers it by 0.52, so the data do not yet ask for it (slide 61).
Residuals show what χ² hides (slide 63): a pattern means a missing term, a
run of points on one side means neighbouring points are alike and the ± is
too small, and one point far off is checked at its source (2019 typed as
2.27 instead of 7.27 has a pull of −6.2 and turns the slope to +0.35 °C per
decade).

A fit is reported with its model, its data and where σ comes from, the
method, each parameter with its ± and unit, χ², a figure with the
residuals, and what the ± leaves out, such as a new sensor or a moved
station, which moves every later year together (slide 65). In one
sentence: a least-squares line through the ten yearly means, 2016–2025,
σ = 0.70 °C each from their scatter, gives −0.56 ± 0.77 °C per decade,
χ² = 8.56 for ten points and two parameters. With the same σ, the ± of a
slope falls as N to the power 1.5: twenty years would measure the slope to
± 0.27, forty to ± 0.10 (slide 66).

### Automation (slides 67–76)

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
The table of slide 74 gives every file a save time: after an edit of
`fit_line.py`, only the fit runs; after an edit of the first script, all
four, since each rerun output is newer than the next step's input. Written
as rules, each step says what it reads, what it writes and which script
makes it; a tool such as Snakemake reads the rules, draws the chain itself
and runs only what is out of date.

## Check yourself

No quiz interrupts the lecture. The deck closes with a self-check section,
slides 134–142: eight quiz slides for students to try afterwards. The same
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
On 7 December it was reworked into two parts, Part 1 · Hardware and Part 2 ·
Fitting and automation, with gradient descent at the centre of the fit
(design: `docs/superpowers/specs/2026-12-07-lecture-9-two-parts-descent-design.md`).

| Earlier slides | What happened | Reason |
|--|--|--|
| Walking Downhill: the update rule, three steps by hand, the step size, descent for a line, the path and the 3D valley | Back on the main path, slides 33–45, with two demos for the step size | Lecturer, 7 Dec 2026: "These surfaces with a path downhill are very good, I want them as the main star of the fitting lecture but with self contained introduction to the maths behind it" |
| The best line in closed form: the normal equations, slope and intercept from the sums, the five sums of the ten years | For the Curious | The walk downhill reaches the same line |
| χ² of the flat line year by year, the pulls of the line, the nudges of the best line, χ² over slope and intercept, the three parts of a fit, 1 − 8η, reading the formulas as a table | For the Curious | Lecturer, 7 Dec 2026: "some slides are mathematical, heavy on numbers some are figurative again. I want a smooth introduction so I can present live" |
| Python runners of the main path | Demos (sums in pairs, the step size, the valley) or tables | Lecturer, 7 Dec 2026: "I usually don't have time to go through python snippets, let's focus on interactive demos with sliders, 3d rotations" |
| A short hardware part on CPUs, GPUs and FPGAs | Part 1, slides 2–20: the parts of a computer, transistors and their history, how chips are made, the GPU, what comes next, six videos | Lecturer, 7 Dec 2026: "There is too little about hardware, I want to introduce a bit the main components, show something about GPU, show something about future hardware, some videos on transistors" |
| Section titles stated as principles ("A Model Has Parameters") or questions ("Is It Getting Warmer?") | Titles that name what the part shows | Lecturer, 7 Dec 2026: "'A model has parameters' is not a statement for a lecture"; "no question first, I don't like that style" |
| A Checklist for a Fit | Removed | It repeated the table "Reporting a Fit" |
| A Curve: the yearly cycle and its descent; the likelihood; the derivatives and the variance algebra; degrees of freedom | For the Curious, since 1 and 3 December | Lecturer, 1 Dec 2026: "I lost track at the end with variances / covariances"; 3 Dec 2026: "it gets very complicated very fast" |

## Further reading

- **J. R. Taylor**, *An Introduction to Error Analysis*: chapter 8, the
  straight line by least squares, with the uncertainties of slope and
  intercept.
- **Branch Education**, *How do Transistors Build into a CPU?* (2025), *How
  are Microchips Made?* (2024) and *How do Graphics Cards Work?* (2024), on
  YouTube: the long versions of the videos of slides 6, 7 and 12.
- **IBM Research**, *How EUV lithography works* (2023), and **Google Quantum
  AI**, *Meet Willow* (2024): the videos of slides 9 and 19.
- **R. Aaij et al.**, *Allen: A high level trigger on GPUs for LHCb*,
  Computing and Software for Big Science 4, 7 (2020),
  [arXiv:1912.09161](https://arxiv.org/abs/1912.09161): the GPU trigger of
  slide 16.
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
