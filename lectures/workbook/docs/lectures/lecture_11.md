# 11: A Signal on a Background, and How a Collaboration Checks It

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

**Uses:** [Data Visualisation](lecture_7.md) (a histogram, a logarithmic
axis); [Describing Data and Probability](lecture_8.md) (twenty looks);
[Uncertainty of a Measurement](lecture_9.md) (√n, the Gaussian, z,
statistical against systematic); [Fitting by Gradient
Descent](lecture_10.md) (the miss, the pull, χ², the walk downhill,
Δχ² = 1).
**Used later in:** [Reproducible Workflows and Tests](lecture_12.md) (a
known-answer test, a second analysis); From a Laptop to the Grid (signal and background after
a trigger cut); Machine Learning: from a Threshold to a Language Model (two
classes in one column; checks fixed before the result).

## What the lecture covers

1. **The data and the question** (slides 1–4): the quote; the LHCb file
   and its four columns; the peak in the first 100 rows and in all
   91 583.
2. **A Signal on a Background** (slides 5–35): the mass of a kaon–pion
   pair; the masses the selection kept; a count per bin and its √n; each
   bin's σ<sub>i</sub>; the signal window and two sidebands; the first 100
   rows counted; the background expected in the window; the yield; the
   yield as rows are added (demo); background alone, counted 305 times;
   the significance z, and as rows are added (demo); the tail area beyond
   z, from the areas within ± z, and from 1 to 5 (demo); evidence and
   observation; the model in two parts, a line and a Gaussian; the miss
   and the pull in one bin; χ²; one step downhill; the fitted model and
   its pulls (demo); the fitted numbers and their ±; the mass against the
   world average; the machine check.
3. **How a Collaboration Checks a Result** (slides 36–51): histograms of
   background only (demo); the chance that some bin of 45 is above 3; the
   750 GeV excess of 2015–2016; local and global significance; the mass
   under 120 selections; what is fixed before the window is opened; the
   review chain; two halves of the file with the pass marks fixed first
   (with the room); the cross-check; two results corrected after
   publication (LHCb's R<sub>K</sub>, OPERA's neutrinos); the closure test
   (demo); the independent analysis; the Higgs boson, 4 July 2012 (CERN).
4. **The answer** (slide 52), **Recap** (53), **For the Curious**
   (54–63), **Check Yourself** (64–70), Glossary and Symbols.

Five **Quick Check** slides (14, 23, 33, 40, 49) state a task; the answer
appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| σ<sub>i</sub> = √n<sub>i</sub> for a count | 8, 9 | √3746 = 61.2 in the bin 1862–1864 MeV/c² |
| the background expected in the window, N<sub>bkg</sub> | 12 | (17 + 17) × 48 ÷ 40 = 40.8 |
| the yield, N<sub>sig</sub> = n − N<sub>bkg</sub> | 13 | 57 − 40.8 = 16.2 |
| the significance z = N<sub>sig</sub> ÷ √N<sub>bkg</sub> | 17 | 16.2 ÷ 6.39 = 2.5 |
| the tail area p | 19–21 | (1 − 0.9973) ÷ 2 = 0.0013 for z = 3; 0.0062 for 2.5 |
| the line a (m − 1865) + b | 25 | −1.51 × (−2) + 1414.1 = 1417.1 candidates |
| the Gaussian e<sup>−½((m − μ) ÷ σ)²</sup> | 26 | 0.982 × 2191 = 2150.7 candidates |
| the pull and χ² of a five-parameter model | 27, 28 | +178.2 ÷ 61.2 = +2.91; χ² = 53.4 for 40 |
| the difference of two values in units of √(σ₁² + σ₂²) | 32 | 0.368 ÷ 0.104 = 3.5 |
| the chance that some bin of N is above z, 1 − (1 − p)<sup>N</sup> | 38 | 1 − 0.99865<sup>45</sup> = 0.059 |

## Lecture notes

### The data and the question (slides 1–4)

The file is CERN Open Data record 401, the data of the LHCb masterclass on
the D⁰ lifetime, released under CC0. It holds 91 583 rows, one per
candidate: a kaon and a pion of opposite charge found together in one
collision of 2012. Four columns are filled: `M`, the mass of the pair in
MeV/c², computed from the two measured momenta; `PT`, its momentum
transverse to the beam; `TAU`, its decay time (49 rows carry `-100.0`, no
valid time); and `IPCHI2`, how well the pair points back to the collision.
Only `M` is used. The question of the opening slide, when a bump is a
signal, is left open until slide 52, which answers it with the numbers
of the whole lecture.

### A Signal on a Background (slides 5–35)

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

The significance measures the excess in units of what background alone
scatters by. Counted 305 times in a region with no D⁰, the background
follows a Gaussian whose width is the root of its mean; a window with
background only would scatter about 40.8 by √40.8 = 6.4. The first 100 rows
lie 2.5 of those widths above: "2.5 sigma". z grows about as √N:
14.8 after 1500 rows, 119 with all rows. The note-text gives the
significance with the background taken as exact; its own ± (7.0 on 40.8,
from the 34 sideband rows) lowers it to 1.7 (For the Curious).

The tail area answers the question behind every significance: if only
background were there, how often would the count be this high or higher?
It is the Gaussian's share beyond z on one side, half of what lies outside
± z: 0.16, 0.023 and 0.0013 for z = 1, 2 and 3; 2.9 × 10⁻⁷ for z = 5. From
3 to 5 the tail falls by a factor of about 4700. Particle physics calls
z ≥ 3 evidence and z ≥ 5 observation: conventions, set high because many
places are looked at and not every effect is in the ±. Other fields use
p < 0.05, about z = 1.6 on one side.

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
comes from measured momenta: if the detector reads every momentum 0.021%
too low, the peak moves by the whole difference. Setting that scale
against a known value is calibration; this file, made for teaching, comes
without one, so the result reads value ± statistical, the systematic part
unknown. LHCb's published masses carry a calibrated scale.

### The machine check (slides 34–35)

The question as a student types it, with the file attached: "Fit the D0
mass peak in D0_KPi.csv." Run on 22 December 2026 in three new chats of an
assistant that runs Python, with the file in its working folder. All three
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
and took background in. Run 3's χ² of 136.6 for 94 has a chance of 0.3%;
its largest pull, −4.3, sits in the first bin, at the file's edge. Each
answer named the 0.4 MeV/c² below the world average; none checked it.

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

### How a Collaboration Checks a Result (slides 36–51)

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
global 2.1, 1 in 56.

The choice of cuts. 120 selections of rows (cuts on `PT`, `TAU` and
`IPCHI2`) give masses between 5.5 and 1.2 standard errors below the world
average; 70 of the 120 lie within one of their own ± of the mass with no
cut, 116 within two. The selections share rows, so the figure cannot say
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
collaboration; the journal's referees. The boxes on slide 43 are
descriptions, not any collaboration's own names for its stages.

The two halves (with the room). Rows 1–45 791 and 45 792–91 583 are fitted
separately after the room has fixed three pass marks: the suggested ones
are the two yields within two standard errors of their difference, the
two masses likewise, and at least 40 of 45 pulls within ± 2 in each half.
The ± of a difference is the two ± added in squares, √(194² + 195²) = 275.
First half: N<sub>sig</sub> = 10 532 ± 194, μ = 1864.51 ± 0.14, 45 of 45
pulls within ± 2; second half: 10 469 ± 195, 1864.43 ± 0.14, 43 of 45. The
yields are 63 apart (0.2 standard errors), the masses 0.08 (0.4). This is
a split-half cross-check, not blinding: the room has seen every row.

The cross-check repeats the result with one choice changed. A range of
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
each of 200 histograms. The fit finds 19 809 ± 273 in the first, a mean of
20 001 over 200, a scatter of 259, and 139 of 200 (70%) within one ± of
20 000, where a ± should give 68%. The procedure without a background
returns 97 772 in the first sample and 98 125 on average, none within its
±. The real file cannot show such a mistake by itself, because its true
yield is not known.

The independent analysis. A reader of the fit's code can find a mistake
in that code; what the method leaves out shows only when a second method
is run. The count of the first part gives 21 735 ± 308 on the same rows,
742 above the fit's 20 993: the count takes the peak's wide foot as
signal, the single Gaussian does not, and the two-Gaussian fit, 21 583,
sits between. ATLAS and CMS go further: two detectors, two teams, two sets
of collisions. On 4 July 2012 each announced a new boson near 125 GeV with
its own analyses and its own review: ATLAS at 5.9 (a tail area of
1.7 × 10⁻⁹) and 126.0 ± 0.4 ± 0.4 GeV, CMS at 5.0 and 125.3 ± 0.4 ± 0.5 GeV
(Phys. Lett. B 716 (2012), pages 1 and 30).

The answer (slide 52): 57 against 40.8 in the first 100 rows is z = 2.5
with the background taken as exact and 1.7 with its ±; one window was
looked at; all rows give z = 119; N<sub>sig</sub> = 21 000 ± 280 (stat)
± 900 (method); m = 1864.472 ± 0.096 MeV/c² (stat), 0.37 below the world
average; the closure test returns the planted yield; the second analysis
lies within the method's ±. A test with a known answer and a second
analysis are what a project needs built in, and one command can rebuild a
result and run its tests.

??? info "For the lecturer"

    **The envelope for slide 44:** a card in a closed envelope, written
    before the lecture: "First half (rows 1–45 791): N_sig = 10 532 ± 194,
    μ = 1864.51 ± 0.14 MeV/c², 45 of 45 pulls within ± 2. Second half
    (rows 45 792–91 583): N_sig = 10 469 ± 195, μ = 1864.43 ± 0.14 MeV/c²,
    43 of 45 pulls within ± 2." A student holds it from step 1 and opens
    it on slide 45.

    **Skip list, in this order:** the "Gaussian only" state of slide 30
    and of slide 48 (about 2 min); slide 39, the 750 GeV excess (2 min;
    slide 38 keeps the effect); slide 43, the review chain (2 min). The
    room slide, the closure test and the CERN slide stay.

    **A Business School block** takes the second part (slides 36–51) after
    a lead-in of six slides: 3 (the data), 4 (the opening), 10 (window and
    sidebands), 17 (significance), 19 (the tail area) and 30 (the fitted
    model and its pulls), about 13.5 min.

    **Before the lecture:** run the student's prompt on the room's own
    chat tools and replace the machine rows of slides 34 and 35 if the
    answers differ; prepare the envelope.

## Check yourself

1. 300 and 100.
2. 5.8.
3. 0.0013.
4. 0.13.
5. The model does not describe the data.
6. The fit run on generated data with a known yield.

## Paired seminar

[Seminar 11 · Signal and Background](../seminars/seminar_11.md): the
procedure written into a README before the window is opened; the
background from the sidebands, the yield and its tail area, the fit with
its pulls, a closure test and a cross-check, all with SciPy on the LHCb
file; the lecture's prompt run live; then a problem on CMS's J/ψ → μ⁺μ⁻
events of record 545, with a chat tool's analysis to check.
