# 10: A Signal on a Background, and How a Collaboration Checks It

When is a bump in a histogram a signal? The lecture answers on one file:
91 583 kaon–pion pairs recorded by LHCb, of which some come from the decay
of a D⁰ meson and the rest are background. In the first 100 rows, 57 lie
in the signal window where 40.8 are expected; in all rows, 55 112 where
33 377 are expected. The first part counts a yield with sidebands, turns
the excess into a significance and a tail area, fits a Gaussian on a line
with its pulls and χ², and sets the fitted mass against the world average.
The second part shows how a collaboration keeps itself from being fooled
by its own data: the look-elsewhere effect, the choice of cuts, a
procedure fixed before the window is opened, the review chain, a
cross-check, a closure test with a known answer, and a second, independent
analysis.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Data Visualisation](lecture_6.md) (a histogram, a logarithmic
axis); [Describing Data and Probability](lecture_7.md) (twenty looks);
[Uncertainty of a Measurement](lecture_8.md) (√n, the Gaussian, z,
statistical against systematic); [Fitting by Gradient
Descent](lecture_9.md) (the miss, the pull, χ², the walk downhill,
Δχ² = 1).
**Used later in:** [Reproducible Workflows and Tests](lecture_11.md) (a
known-answer test, a second analysis); From a Laptop to the Grid (signal and background after
a trigger cut); Machine Learning: from a Threshold to a Language Model (two
classes in one column; checks fixed before the result).

## What the lecture covers

1. **The data and the question** (slides 1–4): the quote; the LHCb file
   and its four columns; the peak in the first 100 rows and in all
   91 583.
2. **A Signal on a Background** (slides 5–42): the mass of a kaon–pion
   pair; the masses the selection kept; a count per bin and its √n; each
   bin's σ<sub>i</sub>; the signal window and two sidebands; the first 100
   rows counted; the background expected in the window; the yield; the
   yield as rows are added (demo); background alone, counted 305 times;
   the ± of the expected background; the significance z as the rows
   arrive (demo); a window with no D⁰ read every 10 rows (demo) and read
   once; the tail area beyond
   z, from the areas within ± z, and from 1 to 5 (demo); evidence and
   observation; the model in two parts, a line and a Gaussian; the miss
   and the pull in one bin; χ²; one step downhill; the fitted model and
   its pulls, from the background line alone (demo); the fitted numbers and their ±; the mass against the
   world average; the machine check.
3. **How a Collaboration Checks a Result** (slides 43–60): histograms of
   background only (demo); the chance that some bin of 45 is above 3; the
   750 GeV excess of 2015–2016; local and global significance; the mass
   under 120 selections, chosen by the room (demo); what is fixed before the window is opened; the
   review chain; two halves of the file with the pass marks fixed first
   (with the room); two halves split by `PT`, and the mass in four
   quarters of `PT`; the cross-check of
   range, bin width and shapes (demo); two
   results corrected after publication (LHCb's R<sub>K</sub>, OPERA's
   neutrinos); the closure test (demo) and the yield it corrects; the
   independent analysis; the Higgs boson, 4 July 2012 (CERN).
4. **The answer** (slide 61), **Recap** (62), **For the Curious**
   (63–75), **Check Yourself** (76–82), Glossary and Symbols.

Five **Quick Check** slides (15, 29, 35, 47, 58) state a task; the answer
appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| σ<sub>i</sub> = √n<sub>i</sub> for a count | 9, 10 | √3746 = 61.2 in the bin 1862–1864 MeV/c² |
| the background expected in the window, N<sub>bkg</sub> | 13 | (17 + 17) × 48 ÷ 40 = 40.8 |
| the yield, N<sub>sig</sub> = n − N<sub>bkg</sub> | 14 | 57 − 40.8 = 16.2 |
| the ± of the expected background | 19 | 1.2 × (34 ± 5.8) = 40.8 ± 7.0 |
| the significance z = N<sub>sig</sub> ÷ √(N<sub>bkg</sub> + σ<sub>bkg</sub>²), σ<sub>bkg</sub> the ± of N<sub>bkg</sub> | 21 | 16.2 ÷ √(40.8 + 7.0²) = 1.7 |
| the tail area p; ≥, "at least", and ≤, "at most" (slide 28) | 25–28 | (1 − 0.9973) ÷ 2 = 0.0013 for z = 3; 0.044 for 1.7 |
| the line a (m − 1865) + b | 31 | −1.51 × (−2) + 1414.1 = 1417.1 candidates |
| the Gaussian e<sup>−½((m − μ) ÷ σ)²</sup> | 32 | 0.982 × 2191 = 2150.7 candidates |
| the pull and χ² of a five-parameter model | 33, 34 | +178.2 ÷ 61.2 = +2.91; χ² = 53.4 for 40 |
| the difference of two values in units of √(σ₁² + σ₂²) | 39 | 0.368 ÷ 0.104 = 3.5 |
| the chance that some bin of N is above z, 1 − (1 − p)<sup>N</sup> | 45 | 1 − 0.99865<sup>45</sup> = 0.059 |

## Lecture notes

### The data and the question (slides 1–4)

The file is CERN Open Data record 401, the data of the LHCb masterclass on
the D⁰ lifetime, released under CC0. It holds 91 583 rows, one per
candidate: a kaon and a pion of opposite charge found together in one
collision of 2011 (the portal's masterclass page: "during 2011 data
taking"; LHCb's masterclass proceedings say 2012). Four columns are
filled: `M`, the mass of the pair in
MeV/c², computed from the two measured momenta; `PT`, its momentum
transverse to the beam; `TAU`, its decay time (49 rows carry `-100.0`, no
valid time); and `IPCHI2`, how well the pair points back to the collision.
`M` is used throughout; `PT`, `TAU` and `IPCHI2` for the 120 selections,
and `PT` to split the rows. The question of the
opening slide, when a bump is a signal, is left open until slide 61, which answers it with the numbers
of the whole lecture.

### A Signal on a Background (slides 5–42)

A D⁰ is a meson of a charm quark and an up antiquark; it lives 0.41 ps and
is seen only through what it decays into, here K⁻π⁺. One row cannot say
whether it is a D⁰ decay or a chance pair: only counts can. The selection
that made the file kept pairs between about 1815 and 1915 MeV/c²; two rows,
at 1766.2 and 2453.7, set its minimum and maximum, and nothing outside the
range can be said.

A count repeats only within about its root. The file allows the claim to
be counted: in 61 blocks of 1500 rows, the bin 1860–1862 MeV/c² holds 56.1
on average, and 40 of the 61 counts lie within 56.1 ± 7.5. Each bin
therefore carries its own bar, σ<sub>i</sub> = √n<sub>i</sub>; a tall bin
has a longer bar and a shorter relative one (1.6% against 2.8%).

The signal window is 1841–1889 MeV/c², 48 wide; the sidebands 1816–1836
and 1894–1914, 20 each, placed equally far from 1865 so that a background
falling along a straight line is averaged correctly. In the first 100 rows
the sidebands hold 34 rows, 0.85 per MeV/c², so 40.8 are expected in the
window; 57 are there, and the yield is 16.2. With all rows: 55 112 seen,
33 376.8 expected, a yield of 21 735, 23.7% of the file. The yield of 100
rows repeats within about ± 10 (the 915 blocks of the file give yields from
−9.4 to 58.8; two in three lie between 13.8 and 33.8).

The expected background has a ± of its own. It rests on the 34 rows of the
sidebands, and a count of 34 repeats only within √34 = 5.8. Multiplied by
1.2, both ends of 34 ± 5.8 move: 28.2 becomes 33.8 and 39.8 becomes 47.8,
so N<sub>bkg</sub> = 40.8 ± 7.0. A factor scales the ± with the value.

The significance measures the excess in units of what the difference
between seen and expected scatters by when there is no signal. Two things
scatter. The first is the count in the window. Counted 305 times in a
region with no D⁰, the background follows a Gaussian whose width is the
root of its mean; a window with background only would scatter about 40.8
by √40.8 = 6.4. The second is the expectation itself, by 7.0. The two
come from different rows, so they are independent and add in squares:
√(40.8 + 7.0²) = √(40.8 + 49.0) = 9.5. The first 100 rows lie
16.2 ÷ 9.5 = 1.7 of those above: "1.7 sigma".

The rule is checked on a window that holds no signal: 1899–1909 MeV/c²,
inside the upper sideband, with the sidebands 1894–1899 and 1909–1914, in
305 blocks of 300 rows. A distance counted in uncertainties must scatter
by 1. Divided by √N<sub>bkg</sub> alone, z scatters by 1.41, and 10 of the
305 empty windows stand above 3, where a Gaussian of width 1 gives 0.4.
With the ± of N<sub>bkg</sub> in the squares it scatters by 1.00, and 4
stand above 3. (Four are still more than 0.4: a count near 22 has a longer
upper tail than the Gaussian. From the counts' own distribution about 2.5
of 305 are expected.) The shorter z = N<sub>sig</sub> ÷ √N<sub>bkg</sub> is right when the
background is known without a ± worth counting, as from a large
simulation; here it would give 2.5. For the Curious sets both beside the
chances computed from the counts themselves.

As the rows arrive, z does not climb at once. After 20 rows it is 0.5,
after 50 it is 3.1, after 100 it is back at 1.7. From 200 rows on every
stop is higher: 3.7, 6.3 after 500, 10.0 after 1500, 80 with all rows, about as
the root of the number of rows (10.0 × √(91 583 ÷ 1500) = 78). Of the 915
blocks of 100 rows, two in three give a z between 1.4 and 4.1; the median
is 2.7, and 353 of them reach 3. A window with no D⁰, read after every 10
rows of its 300, behaves otherwise: of the 305 such stretches, 34 reach 2
at some look and 6 are at 2 or more at row 300, where one look at a fixed
number of rows expects 6.9. Read after every 10 rows, about five times as
many empty windows reach 2 as when each is read once, at row 300.

The tail area answers the question behind every significance: if only
background were there, how often would the count stand this far above the
expectation, or further? With background alone the difference, seen −
expected, scatters about 0 with the width of slide 20: 9.5 for the first
100 rows, where the excess is 57 − 40.8 = 16.2, z = 1.7. The figure of
slide 25 and the demo of slide 27 draw that Gaussian, centre 0 and width
9.5, shaded from 16.2 upward.
The tail area is the Gaussian's share beyond z on one side, half of what lies outside
± z: 0.16, 0.023 and 0.0013 for z = 1, 2 and 3; 2.9 × 10⁻⁷ for z = 5. From
3 to 5 the tail falls by a factor of about 4700. Particle physics calls
z ≥ 3 evidence and z ≥ 5 observation: conventions, set high because many
places are looked at and not every effect is in the ±. Other fields use
p < 0.05, about z = 1.6 on one side; the first 100 rows, with z = 1.7 and
a tail area of 0.044 (1 in 23), would pass that and are far from evidence. The Gaussian is an approximation
for such small counts: the counts themselves give 0.074, 1 in 14, which
would not pass.

The tail area is not the chance that a result is background. For the
Curious turns the condition round on this file's own numbers: of 100 000
windows of which 1 in 100 holds a peak like this one, 386 of the 1000 with
a peak reach z = 3 (353 of the 915 blocks do), and 1298 of the 99 000 empty
ones, if 4 of 305 empty windows do, as measured. Of the windows at 3 or
more, 1298 ÷ (386 + 1298) = 77% are then background only; with 1 peak in
1000 windows, 97%. With the Gaussian's 0.00135 in place of the measured
share the two are 26% and 78%. The measured share is itself uncertain, 4 ± 2
of 305; from the counts' own distribution it is 0.8%.

Counting gives a yield, not where the peak sits, how wide it is, or
whether its shape is right. For those the histogram needs a model: a line
for the background, measured from 1865 so that its constant term is the
level under the peak, and a Gaussian of centre μ and width σ whose area is
the yield. In the bin 1862–1864 MeV/c² the line gives 1417.1 and the peak
2150.7; the model 3567.8 against 3746 counted, a miss of +178.2 and a pull
of +2.91, the largest of the 45. χ² adds the squared pulls; the fit looks
for the five numbers with the smallest χ², and since the model is not a
straight line in μ and σ, it walks downhill: from (1855, 12), χ² falls from
11 589 to 8219 in one step of η = 0.001, and after 100 steps stands at
μ = 1864.47, σ = 7.65, χ² = 53.4. A start at (1830, 12) ends on the line
alone, χ² = 10 453: the starting values matter.

The fit gives N<sub>sig</sub> = 20 993 ± 276, μ = 1864.472 ± 0.096 and σ =
7.645 ± 0.099 MeV/c², χ² = 53.4 for 40 degrees of freedom (a chance of 8%;
25 of 45 pulls within ± 1, 42 within ± 2). The ± of each number is the
distance at which χ² has risen by 1 with the other four refitted. Without
a background the Gaussian widens to 33.3 MeV/c² and claims 97 600
candidates, more than the 84 680 rows in the range: χ² = 4368 for 42 says
the model does not describe the data.

The world average of the D⁰ mass is 1864.84 ± 0.04 MeV/c² (Particle Data
Group, 2026). The fit lies 0.368 below it, 3.5 standard errors. The mass
comes from measured momenta: if the detector reads every momentum 0.023%
too low, the peak moves by the whole difference. (With the kaon and pion
masses kept, a scale error e moves the mass of a D⁰ at rest by e × 1597
MeV/c²: 0.368 ÷ 1597 = 0.023%; averaged over the directions of a fast D⁰,
0.024%.) Setting that scale against a known value is calibration. LHCb
does it with J/ψ → μ⁺μ⁻ and B⁺ → J/ψ K⁺ decays and gave the calibrated
scale a ± of 0.03% in its own measurement of the D⁰ mass, 1864.75 ± 0.15
± 0.11 MeV/c² (JHEP 06 (2013) 065, arXiv:1304.6865). This file, made for
teaching, comes with no word on its scale, so the result reads value ±
statistical, the systematic part unknown.

### The machine check (slides 40–42)

By kind ([Course map of the checks](../checks.md)): verification, one
machine's fit done a second way on its own range and shapes (run 3, a χ²
fit on 1 MeV/c² bins: 21 282 candidates against 21 281) and the closure
test (20 001 for 20 000, slide 57); validation, the range, the
background's shape, χ², the world average, the cross-checks and the second
analysis. The mass by hand, 1864.47 against the machines' 1864.46 to
1864.47 MeV/c², is validation too: the hand took another range and other
shapes. The masses agree whatever shape was chosen; the yields part by the
shape given to the peak's foot.

The question as a student types it, with the file given: "Fit the D0
mass peak in D0_KPi.csv." Run on 22 December 2026 in three new sessions of
Claude, told to answer as a chat assistant that may run Python, run 3 with
a smaller model than runs 1 and 2 ([how the runs were made](../checks.md#runs)). All three
ran code, cut the range near the file's edges and fitted a background. The
expected failure (a default histogram over the whole range, no
background) did not occur.

| Check | By hand | Run 1 | Run 2 | Run 3 |
|--|--|--|--|--|
| range (MeV/c²) | 1820–1910, 45 bins | 1816–1912, unbinned | 1815–1912, unbinned | 1815–1914, unbinned |
| background | a line | a line | an exponential | an exponential |
| peak | one Gaussian | two Gaussians, one mean | two Gaussians, one mean, the wider at its limit of 30 | one Gaussian |
| χ² for the degrees of freedom | 53.4 for 40 | 95 for 90 (1 MeV bins) | 108.5 for 91 (1 MeV bins) | 136.6 for 94 (1 MeV bins) |
| μ (MeV/c²) | 1864.472 ± 0.096 | 1864.46 ± 0.10 | 1864.459 ± 0.097 | 1864.47 ± 0.10 |
| against 1864.84 ± 0.04 | 3.5 below | 3.5 below: "agrees … to within about 0.4" | 3.6 below: "plausible as a … calibration offset", not investigated | 3.4 below: "I did not investigate a calibration offset" |
| N<sub>sig</sub> | 20 993 ± 276 | 21 900 ± 460, "roughly 22 000 ± 500" | 26 740 ± 980, "roughly 21 000 to 27 000" | 21 281 ± 275 |

The machines' masses agree with the fit by hand to 0.01. The yields part
by 5500, because the shape given to the peak's foot decides how much of it
is signal: run 2's second Gaussian grew to the limit its own code had set
and took background in. The two largest
yields are from one model, so the spread is not only one between models. Run 3's χ² of 136.6 for 94 has a chance of 0.3%;
its largest pull, −4.3, sits in the first bin, at the file's edge. Each
answer named the 0.4 MeV/c² below the world average; none checked it.

Done again for this page: the candidates in each run's range, counted in
the file, are 88 854, 89 482 and 90 748, as the runs say. Run 3's range
and shapes, fitted by least squares on 99 bins of 1 MeV/c², give
21 282 ± 269 candidates, μ = 1864.47 ± 0.10 MeV/c² and χ² = 136.6 for 94,
its own numbers.

The same question as a specification: "`D0_KPi.csv`: 91 583 rows; `M` is
the mass of a K⁻π⁺ pair in MeV/c². The selection kept about 1815–1915; two
rows lie at 1766.2 and 2453.7. Histogram `M` from 1820 to 1910 in 45 bins
of 2 MeV/c², each bin ± √n. Fit a Gaussian on a straight line by least
squares with those uncertainties. Report the yield (the Gaussian's area in
candidates), the centre and the width with their ±, χ² and the degrees of
freedom, the pulls, and the centre against 1864.84 ± 0.04 MeV/c². Give the
code." Both prompts are run live in the seminar.

The three answers in full, as the machines wrote them:

??? note "Run 1"
    **D0 mass peak fit: mean 1864.46 ± 0.10 MeV/c², effective width about 8.4 MeV/c², roughly 21,900 signal candidates**

    I fitted the D0 → Kπ invariant mass `M` in the window 1816–1912 MeV/c² with an unbinned maximum-likelihood fit.

    Model: signal, two Gaussians sharing one mean; background, a straight line; each component normalised on the window.

    | Quantity | Value |
    |---|---|
    | D0 mass (mean) | 1864.46 ± 0.10 MeV/c² |
    | Narrow Gaussian width σ1 | 6.0 ± 1.1 MeV/c² |
    | Wide Gaussian width σ2 | 10.0 ± 2.1 MeV/c² |
    | Narrow Gaussian fraction | 0.47 ± 0.35 |
    | Effective width √(f1σ1² + (1−f1)σ2²) | 8.4 MeV/c² |
    | Signal yield | 21,900 ± 460 |
    | Background yield | 67,000 |
    | Candidates in the window | 88,854 of 91,583 |
    | Background slope (relative change over the window) | −0.10 ± 0.014 |
    | χ²/ndf from the 1 MeV binned pulls | 95/90 |

    - The mean agrees with the PDG D0 mass of about 1864.8 MeV/c² to within about 0.4 MeV/c².
    - The pulls scatter around zero with nothing above about 3σ.
    - The two widths and the fraction are strongly anticorrelated, so their individual errors are large. Treat the effective width as the stable number.
    - Quote the signal yield as roughly 22,000 ± 500, not as five significant digits.

    Choices: window cut to 1816–1912 (the file has a sharp selection window of about 1814–1915 and one stray candidate at 2453 MeV; a first fit over 1810–1915 failed because the second Gaussian soaked up the background). Narrowing to 1820–1908 gives mean 1864.45, yield 21,600 ± 390, effective σ 8.15. A third check at 1825–1905 hung and was killed. BFGS reports "converged False" in the final run; errors from a numerical Hessian. TAU, PT, IPCHI2 not used.

??? note "Run 2"
    **D0 -> K pi mass fit**

    The D0 mass peak is at **m(D0) = 1864.46 ± 0.10 MeV/c² (statistical)**, with a core resolution of about 7.2 MeV. The mean is stable across every fit I tried (1864.455 to 1864.479). The signal yield is not well determined, because it depends on how the signal's wide tail is modelled.

    **The data.** D0_KPi.csv has 91,583 rows and the columns M, PT, TAU and IPCHI2. M is the K pi invariant mass in MeV. It was selected in a window of roughly 1812 to 1918 MeV, with sharp edges there. Three rows lie outside it (M = 1766, 2453.7 and 1920.3). I removed them by fitting only inside 1815 to 1912 MeV, which leaves 89,482 candidates. I did not use TAU, but it holds a sentinel value of -100 in 49 rows.

    **Method.** I used an unbinned extended-style maximum-likelihood fit: signal, two Gaussians with a common mean; background, an exponential, nearly flat; every component normalised inside the fit window; errors from a numerical Hessian of the negative log-likelihood.

    **Nominal fit, window 1815 to 1912 MeV, exponential background:** mean mu = 1864.459 ± 0.097 MeV; narrow Gaussian sigma1 = 7.24 MeV, with fraction 0.72; wide Gaussian sigma2 = 30 MeV, which is stuck at the upper bound I set; signal fraction 0.30, so N_sig = 26,740 ± 980 out of 89,482 candidates; background slope k = -0.10 over the window, nearly flat at about 650 to 700 candidates per MeV bin; binned chi2/ndf = 108.5/91 = 1.19 with 1 MeV bins.

    **Cross-checks:**

    | Window (MeV) | Background | mu (MeV) | Core sigma (MeV) | N_sig |
    |---|---|---|---|---|
    | 1815 to 1912 | linear | 1864.455 | 7.24 | 26,667 |
    | 1820 to 1905 | exponential | 1864.479 | 7.6 (second Gaussian collapses onto the first) | 20,955 ± 278 |
    | 1830 to 1900 | exponential | 1864.469 | 5.0 and 8.5 | 21,295 ± 441 |

    **Caveats:** Yield (model-dependent): the wide Gaussian is nearly degenerate with the background level, so the yield moves between about 21,000 and 27,000 with the window and model. Quote it as roughly 21,000 to 27,000. The ± 980 in the nominal fit does not include this model dependence. If you need a better yield, use a Crystal Ball or a fixed tail shape and a wider mass range. Window edges: the data are cut sharply at about 1812 and 1918 MeV. I stayed inside them. The first bin shows a pull near -3. PDG comparison: the PDG D0 mass is 1864.84 MeV. The fitted mean is about 0.4 MeV lower, which is about 4 sigma of the statistical error. That is plausible as a detector momentum-scale or calibration offset, but I did not investigate it. The 0.10 MeV error is statistical only.

    The plot is a data-with-fit panel plus a pull panel. It shows the total, signal and background curves, and the pulls have no large structure beyond the edge bin.

??? note "Run 3"
    D0 -> K pi mass peak fit, D0_KPi.csv (91,583 rows, columns M, PT, TAU, IPCHI2; no missing values).

    Result (main fit, unbinned extended maximum likelihood, window 1815-1914 MeV, 90,748 candidates):

    - Signal mean: 1864.47 +/- 0.10 MeV
    - Signal width sigma: 7.69 +/- 0.10 MeV (FWHM 18.1 MeV)
    - Signal yield: N_sig = 21,281 +/- 275
    - Background yield: N_bkg = 69,467 +/- 352 (exponential slope -0.00099 +/- 0.00014 per MeV)
    - Within +/-2 sigma of the mean: S = 20,313, B = 21,586, S/(S+B) = 0.49

    Cross-checks:

    - Binned chi2 fit (1 MeV bins, Poisson errors): N_sig = 21,282 +/- 269, mean 1864.47 +/- 0.10 MeV, sigma 7.71 +/- 0.10 MeV, chi2/ndf = 136.6/94. The binned pulls are mostly within +/-2; the largest, -4.3, is the first bin at the lower window edge.
    - Narrower window 1816-1913 MeV: mean 1864.48 +/- 0.10 MeV, sigma 7.66 +/- 0.10 MeV, N_sig = 21,167 +/- 276. The peak parameters are stable.
    - Double-Gaussian signal + exponential, window 1815-1914: N_sig = 26,960, with the second Gaussian pinned at its 30 MeV bound and a mean of 1864.45 MeV. Its likelihood improves by 13.1 for two extra parameters. Over 1816-1913 the double Gaussian gives N_sig = 22,040 with sigma1 6.27 MeV, sigma2 10.6 MeV. So the yield depends on the signal shape at the level of 4% (narrow window) to 27% (wide window); the single-Gaussian value is the one I would quote, with the shape systematic stated next to it.

    Method and caveats:

    - The sample has a soft edge near 1814.5-1815 and near 1914.5-1915, so events outside 1815-1914 were excluded (218 below and 121 above, plus the sentinel-like outliers). No selection on PT, TAU or IPCHI2 was applied, since none was requested.
    - The mass mean 1864.47 MeV sits about 0.4 MeV below the PDG D0 mass (1864.84 MeV). I did not investigate a calibration offset.

### How a Collaboration Checks a Result (slides 43–60)

| How a collaboration checks | Slides | Kind | Here |
|--|--|--|--|
| closure test, a peak of one width | 57 | verification: a known answer | 20 001 found for 20 000 planted; 139 of 200 within one ± |
| closure test, a peak of two widths | 57–58 | validation of the model, on simulated data | 19 442 found: 2.8% too few |
| cross-check: the rows in halves | 51–54 | validation | by row order 0.2 and 0.4 standard errors apart; by `PT` the masses 2.0 standard errors apart |
| cross-check: range, bin width, shapes | 55 | validation | the yields span 1685: ± 900 (method) |
| the world average | 41, 54 | validation: a reference | 3.5 standard errors below; open |
| independent analysis: count and subtract | 59 | validation: another method on the same rows | 21 735 ± 308 against 20 993 ± 276 |
| the looks counted | 44–47 | validation of what a significance of 3 means | some bin of 45 above 3: 0.059 |
| blinding | 49 | fixes the specification and the pass marks first | this file was not blinded |

The look-elsewhere effect. Histograms drawn from the fitted line with no
peak at all, 45 bins each, show a bin two roots high in 60 of 100 draws
and three roots high in 5 (over 10 000 draws: 65.8% and 6.8%). The tail
area beyond 3 is 0.00135 for one bin; the chance that none of 45
independent bins is above 3 is 0.99865<sup>45</sup> = 0.941, so some bin is
above 3 one time in 17, not one in 741. The significance of the one bin is
local; the chance of such an excess anywhere in the range is global.
Twenty looks at a 5% chance give the same 0.64 as 45 bins at z = 2. The
D⁰ window was one look: its mass was known before the file was opened.

The 750 GeV excess. In December 2015 ATLAS and CMS both saw more pairs of
photons than expected near a mass of 750 GeV; the published analyses
(arXiv:1606.03833, arXiv:1606.04093) gave local significances of 3.9 and
3.4 and global ones of 2.1 and 1.6. With four to five times the data of
2016, neither saw an excess. A local 3.9 is a tail area of 1 in 20 800; a
global 2.1, 1 in 56. For a small tail area, N looks multiply it by about
N, so the ratio counts the looks: 20 800 ÷ 56 = 371, and the search behaved
like about 370 independent looks (375 from 1 − (1 − p)<sup>N</sup>). For CMS, 1 in
2970 and 1 in 18: about 165.

The choice of cuts. 120 selections of rows (6 cuts on `PT`, 5 on
`IPCHI2`, 4 on `TAU`) give masses between 5.5 and 1.2 standard errors
below the world average. In class the pairs look for a selection that
agrees with it within two standard errors: 6 of the 120 do, all of them
with `TAU` above 0.0005 ns. 70 of the 120 lie within one of their own ±
of the mass with no cut, 116 within two. The selections share rows, so the figure cannot say
whether a cut moves the mass; who chooses the cut after seeing the figure
chooses which number is reported. Twenty groups of rows drawn by lot,
which share none, are in For the Curious.

Blinding. What is fixed before the window is opened: the rows, the window
and sidebands, the model and its range, the checks and their pass marks.
LHC analyses that search for something new do this as a rule; medicine
does the same when a trial is registered before its first patient. Today's
file was not blinded: its peak was on slide 4. The review chain: an
analysis note with every selection, fit, check and number, and the code;
the working group; reviewers from outside the analysis; the whole
collaboration; the journal's referees. Slide 50 lists the five with who
reads and what is read or checked: the analysts write the note; colleagues
on the same topic follow the method in talks, step by step; a few members
outside the analysis go through the note line by line and ask for more
checks; every member may comment on the result and the text of the paper;
physicists chosen by the journal read the paper before it is published.
The window is opened once the method is accepted, between the reviewers
and the whole collaboration. The rows are
descriptions, not any collaboration's own names for its stages, and who
allows the window to be opened differs between collaborations.

The two halves (with the room). Rows 1–45 791 and 45 792–91 583 are fitted
separately after the room has fixed three pass marks: the suggested ones
are the two yields within two standard errors of their difference, the
two masses likewise, and at least 40 of 45 pulls within ± 2 in each half.
The ± of a difference is the two ± added in squares, √(194² + 195²) = 275.
First half: N<sub>sig</sub> = 10 532 ± 194, μ = 1864.51 ± 0.14, 45 of 45
pulls within ± 2; second half: 10 469 ± 195, 1864.43 ± 0.14, 43 of 45. The
yields are 63 apart (0.2 standard errors), the masses 0.08 (0.4). This is
a split-half cross-check, not blinding: the room has seen every row.

Halves by row order can hardly fail: the order of the rows has nothing to
do with the mass. Halves split at the middle value of `PT`, 3048.9 MeV/c,
can. The mark on the yields does not carry over, since D⁰ mesons are not
as common among slow pairs as among fast ones: 5699 ± 186 at low `PT`,
15 327 ± 200 at high. The masses are 1864.82 ± 0.23 and 1864.32 ± 0.10,
0.50 ± 0.25 apart: 2.0 standard errors, at the edge of the mark. The
widths, 7.43 ± 0.24 and 7.75 ± 0.10, are 1.2 apart. In quarters of `PT` the
masses are 1864.69 ± 0.36, 1864.91 ± 0.29, 1864.59 ± 0.19 and 1864.21 ±
0.11. The three lower ones agree with the world average, 1864.84 ± 0.04;
the top one lies 0.63 below it, 5.3 standard errors (from the unrounded
fit). This does not say that the world average is wrong: the fit of all
rows is already 3.5 standard errors below it, and the quarters show that
most of the offset sits in the fastest pairs, which hold half of the D⁰.
The likely cause is the calibration of the momenta; nothing in the file
shows it, and a single wrong scale would move all four quarters by the same
0.37. Compared with each other, the four masses give χ² = 7.6 for 3 degrees
of freedom, a chance of 5.5%: neither equal nor clearly different. Several
splits were tried in preparing the slide, so the 2.7 standard errors
between the top quarter and the rest are a local number.

The cross-check repeats the result with one choice changed; the room
first says which will move more against its own ±, the mass or the yield.
A range of
1830–1900 gives 20 653 ± 304; bins of 3 MeV/c², 21 017 ± 277; a parabola
for the background, 19 898 ± 418; a peak of two Gaussians, 21 583 ± 358.
The mass moves by 0.05, half its ±; the yields span 1685, six times its ±.
That span is a systematic uncertainty of the method: N<sub>sig</sub> =
21 000 ± 280 (stat) ± 900 (method), the ± 900 about half the span from
19 898 to 21 735, the count's yield included.

Two results corrected after publication. LHCb's R<sub>K</sub>, the rate of
one B-meson decay into a kaon and two muons divided by the same with two
electrons, is 1.00 ± 0.01 in the Standard Model. In 2021 LHCb published
0.846 (+0.044, −0.041) from 9 fb⁻¹, 3.1 standard deviations below 1. In
2022 the same data were analysed again, with stricter identification of
electrons (a shift of 0.064) and with the remaining hadrons that look like
electrons modelled in the fit (0.038): 0.949 (+0.048, −0.047), about one
standard deviation from 1 (Phys. Rev. Lett. 131 (2023) 051803; Phys. Rev.
D 108 (2023) 032002). The two shifts add to 0.102 of the whole change of
0.103; the statistical part of the difference alone scatters by 0.033. A
background that was not in the model was not in the ±. OPERA timed
neutrinos sent from CERN to Gran Sasso, 730 km, and found them 60.7 ± 6.9
(stat) ± 7.4 (syst) ns early in 2011. The collaboration made the result
public with a request for checks; in 2012 a badly connected optical fibre
of the master clock and an oscillator fault were found, and the final
value is 6.5 ± 7.4 (+8.3, −8.0) ns, consistent with zero. ICARUS, in the
same hall, measured seven neutrinos arriving with the speed of light
(arXiv:1203.3433).

The closure test runs the same procedure on generated data where the
answer is known: 20 000 signal candidates planted on the fitted line in
each of 200 histograms. Planted as a Gaussian of one width, the fit finds
19 809 ± 273 in the first, a mean of 20 001 over 200, a scatter of 259,
and 139 of 200 (70%) within one ± of 20 000, where a ± should give 68%.
Such a peak is drawn from the model the fit assumes, so this test can only
find a mistake in the code. The file's peak has a wider foot: two
Gaussians, of 5.1 and 8.9 MeV/c² with 24% and 76% of the yield, describe
it better (χ² 37.4 for 38 against 53.4 for 40). Planted with these two
widths, the same fit finds 19 254 ± 272 in the first sample, 19 442 on
average, a scatter of 276, and 31 of 200 within one ±. It returns 2.8% too
few, because it gives part of the foot to the line. Turned round, this is
a correction: 19 442 ÷ 20 000 = 0.972, and the file's 20 993 ÷ 0.972 is
about 21 600, some 600 more. (A fit of the expected counts, without
scatter, finds 19 448 and gives 21 589.) The two widths come from a fit of
the same file, which gives 21 583, so the correction is no second
measurement. The procedure without a background returns 97 772 in the
first sample and 98 125 on average, none within its ±. The real file
cannot show either mistake by itself, because its true yield is not known.

The independent analysis. A reader of the fit's code can find a mistake in
that code; what the method leaves out shows only when a second method is
run. The count of the first part gives 21 735 ± 308 on the same rows, 742
above the fit's 20 993: the count takes the peak's wide foot as signal, the
single Gaussian does not. Of a peak with the two widths the count keeps
99.4% and the fit 97.2%; the 2.2% between them is about 470 of the 742, and
some 270 are left. Both use the same rows, and in simulated files their
difference scatters by about 180, so the rest is 1.5 of those. The quoted ±
900 (method) stays, because the shape given to the background moves the
yield as well: 19 898 with a parabola. ATLAS and CMS go further: two
detectors, two teams, two sets of collisions. On 4 July 2012 each announced
a new boson near 125 GeV with its own analyses and its own review: ATLAS at
5.9 (a tail area of 1.7 × 10⁻⁹) and 126.0 ± 0.4 ± 0.4 GeV, CMS at 5.0 and
125.3 ± 0.4 ± 0.5 GeV (Phys. Lett. B 716 (2012), pages 1 and 30).

The answer (slide 61): 57 against 40.8 ± 7.0 in the first 100 rows is
z = 1.7, a tail area of 0.044; one window was looked at; all rows give
z = 80; N<sub>sig</sub> = 21 000 ± 280 (stat) ± 900 (method); m =
1864.472 ± 0.096 MeV/c² (stat), 0.37 below the world average; the closure
test returns the planted yield for a peak of one width and 2.8% too few
for a peak of two; the second analysis lies within the method's ±. A test
with a known answer and a second analysis can be kept with a project, and
one command can rebuild a result and run its tests.

??? info "For the lecturer"

    **The envelope for slide 51:** two cards in a closed envelope, written
    before the lecture. Card 1: "First half (rows 1–45 791): N<sub>sig</sub> = 10 532 ± 194,
    μ = 1864.51 ± 0.14 MeV/c², 45 of 45 pulls within ± 2. Second half
    (rows 45 792–91 583): N<sub>sig</sub> = 10 469 ± 195, μ = 1864.43 ± 0.14 MeV/c²,
    43 of 45 pulls within ± 2." Card 2: "Low PT (below 3048.9 MeV/c): N<sub>sig</sub> =
    5699 ± 186, μ = 1864.82 ± 0.23 MeV/c², σ = 7.43 ± 0.24 MeV/c², 43 of 45
    pulls within ± 2. High PT: N<sub>sig</sub> = 15 327 ± 200, μ = 1864.32 ± 0.10
    MeV/c², σ = 7.75 ± 0.10 MeV/c², 43 of 45." A student holds the envelope
    from step 1, reads card 1 on slide 52 and card 2 on slide 53.

    **Skip list, in this order:** the "Gaussian only" state of slide 37
    and of slide 57 (about 2 min); slide 46, the 750 GeV excess (2 min;
    slide 45 keeps the effect); slide 50, the review chain (1.5 min). The
    room slide, the closure test and the CERN slide stay.

    **A Business School block** takes the second part (slides 43–60) after
    a lead-in of seven slides: 3 (the data), 4 (the opening), 11 (window and
    sidebands), 19 (the ± of the background), 21 (significance), 25 (the
    tail area) and 37 (the fitted model and its pulls), about 15 min.

    **Before the lecture:** run the student's prompt on the room's own
    chat tools (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine rows of slides 40 and 41 if the
    answers differ; prepare the envelope.

## Check yourself

1. 300 and 100.
2. 4.1 (5.8 without the sidebands' own ±).
3. 0.0013.
4. 0.13.
5. The model does not describe the data.
6. The fit run on generated data with a known yield.

## Paired seminar

[Seminar 10 · Signal and Background](../seminars/seminar_10.md): the
procedure written into a README before the window is opened; the
background from the sidebands, the yield and its tail area, the fit with
its pulls, a closure test and a cross-check, all with SciPy on the LHCb
file; the lecture's prompt run live; then a problem on CMS's J/ψ → μ⁺μ⁻
events of record 545, with an analysis written by an LLM to check.
