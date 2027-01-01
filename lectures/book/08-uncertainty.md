---
title: Uncertainty of a Measurement
label: ch-uncertainty
---

This chapter is about the number that stands after the sign ±. It shows how that number is found from the data, what it states, and what it leaves out. Two records serve as examples throughout: Michelson's measurements of the speed of light from 1879, and the α particles that Rutherford and Geiger counted in 1910. Two measurements made at CERN in 2012 are added at the end.

The chapter uses the histogram and the error bar (Chapter 6), and the mean, the standard deviation and the chance of independent events (Chapter 7). By the end of it you can

- give a count, a share and a rate their ±, and carry a ± through a formula;
- turn a distance into standard deviations and say how often chance gives a larger one;
- give the mean of repeated measurements its ±, and test on the data whether that ± is large enough;
- tell a statistical uncertainty from a systematic one;
- compare two measurements of one quantity, and combine them.

The pieces of Python run in order, as one session, in a folder that holds the file `morley.csv`. Each is followed by what it prints.

(sec-u-records)=
## Two records

### The speed of light, 1879

From 5 June to 2 July 1879 Albert Michelson measured the speed of light at the US Naval Academy in Annapolis [@Michelson1882]. A flash went from a turning mirror to a fixed mirror {n}`michelson.distance_mirrors[1]:.1f` m away and back. In that time the turning mirror moved on by a small angle; the angle, the speed of the mirror and the distance give the speed of light. Michelson's table has 100 values, and each of them stands for a set of ten readings. We call one such value a *run*.

The data set `morley` of the language R [@RMorley] holds the 100 runs in the order in which they were made, as speeds in km/s from which 299 000 has been subtracted. The first five read

$$
850,\quad 740,\quad 900,\quad 1070,\quad 930 ,
$$

so the first run gave 299 850 km/s. In this chapter a speed below 2000 km/s is always on this shortened scale.

[](#fig-u-opening) shows all the runs. They scatter between {n}`michelson.min_max_median[0]:.0f` and {n}`michelson.min_max_median[1]:.0f`, and their mean is {n}`michelson.mean:.1f`. The narrow band around the mean is the subject of this chapter: the result is written

$$
\text{speed of light in air} = %{michelson.mean_full:.1f} \pm %{michelson.se:.1f}\ \text{km/s}.
$$

```{figure} figures/viz_p09_opening.pdf
:label: fig-u-opening
:width: 98%
Michelson's 100 runs; runs with the same value are stacked. The band is the mean with its ±. The dashed lines are three values for the speed of light in air, from [](#tab-u-air).
```

The speed of light in vacuum is known today: it is 299 792.458 km/s exactly, because the metre is defined by it. Michelson's 100 values, however, are speeds in air, where light is slower by about 80 km/s. What the mean has to be compared with is light in air on the scale of the file, and there are three ways to get that number ([](#tab-u-air)). They differ by up to 34 km/s. The mean of the runs lies above all three, by at least {n}`ref4.offsets[0]:.1f` km/s.

```{table} Three values for the speed of light in air, and how far the mean of the 100 runs lies above each. *c* is the speed in vacuum.
:label: tab-u-air
| Route | Value (km/s) | Mean − value (km/s) |
|:--|--:|--:|
| Given with the data in the R packages MASS and HistData [@RMASS; @RHistData] | 299 734.5 | {n}`ref4.offsets[0]:.1f` |
| *c* divided by 1.00027, the refractive index of air at the mean temperature of the table, 24.7 °C | 299 711.9 | {n}`ref4.offsets[1]:.1f` |
| *c* minus the two corrections Michelson himself applied later: 80 km/s for the air, 12 km/s for the warmth of his instruments | 299 700.5 | {n}`ref4.offsets[2]:.1f` |
```

A distance of 118 km/s is fifteen times the ± of 7.9 km/s. Two things are behind this: [](#sec-u-mean) finds that 7.9 is too small, and [](#sec-u-offset) deals with what no such ± can show.

### Counts of α particles, 1910

Ernest Rutherford and Hans Geiger placed a small disk coated with polonium in an emptied tube closed by a zinc sulphide screen [@RutherfordGeiger1910]. Each α particle that struck the screen made a flash, seen through a microscope, and for each flash a key was pressed that marked a moving paper tape. The tape of five days was then divided into intervals of 7.5 s, and the flashes in each interval were counted. There are {n}`rg.intervals:.0f` intervals with {n}`rg.particles:.0f` particles in all, a mean of {n}`rg.mean:.2f` particles per interval.

The source was the same and the intervals were equally long, yet the count was not the same each time ([](#fig-u-bars)). In 57 intervals there was no flash at all; one interval had 14. Each atom decays on its own, at no fixed moment, and so the number that decay in 7.5 s varies. This variation is not a fault of the apparatus. It is part of what is measured, and it sets a limit to what a single count can tell.

```{figure} figures/viz_p09_rutherford_bars.pdf
:label: fig-u-bars
:width: 95%
The 2608 intervals of 7.5 s, sorted by the number of α particles counted in them.
```

(sec-u-spread)=
## The spread of one run and the uncertainty of the mean

For $N$ measured values $x_1, x_2, \ldots, x_N$ the mean is

```{math}
:label: eq-u-mean
\bar x = \frac{x_1 + x_2 + \ldots + x_N}{N} = \frac{1}{N}\sum_{i=1}^{N} x_i ,
```

and the standard deviation $s$ measures how far one value typically lies from it:

```{math}
:label: eq-u-s
s = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N} (x_i - \bar x)^2}\, .
```

The distances are squared so that those above and below the mean do not cancel, and the root brings the result back to the unit of the data. Why the sum is divided by $N-1$ and not by $N$ is shown in [](#sec-u-nminus1).

````{prf:example} The mean and the standard deviation of four runs
:label: ex-u-four
The first four runs are 850, 740, 900 and 1070 km/s. Their mean is

$$
\bar x = \frac{850 + 740 + 900 + 1070}{4} = \frac{%{slide5.first4_sum:.0f}}{4} = %{slide5.first4_mean:.1f}\ \text{km/s}.
$$

The distances from it are $-40$, $-150$, $+10$ and $+180$ km/s. Their squares add up to

$$
1600 + 22\,500 + 100 + 32\,400 = %{slide5.first4_ss:.0f}\ (\text{km/s})^2 ,
$$

and therefore

$$
s = \sqrt{\frac{%{slide5.first4_ss:.0f}}{4-1}} = \sqrt{%{slide5.first4_var:.1f}} = %{slide5.first4_s:.1f}\ \text{km/s}.
$$

The run of 1070 km/s alone contributes 32 400 of the 56 600. With so few values $s$ depends strongly on single runs.
````

For the 100 runs a short program does the same sums.

```python
import numpy as np

data = np.genfromtxt("morley.csv", delimiter=",", names=True)
speed = data["Speed"]                  # km/s minus 299 000, in air

N = speed.size
mean = speed.mean()
s = speed.std(ddof=1)                  # ddof=1: divide by N - 1
print(f"N = {N}, mean = {mean:.1f} km/s, s = {s:.1f} km/s")
```

```text
N = 100, mean = 852.4 km/s, s = 79.0 km/s
```

Two questions can be asked about these runs, and the answers differ ([](#fig-u-hist)).

- *How far does one run typically lie from the mean?* By $s = 79.0$ km/s. This is a property of the apparatus and the observer. With 400 runs instead of 100 it would still be about 79 km/s.
- *How far does the mean of 100 runs typically lie from the mean that very many runs would give?* By much less, because high and low runs partly cancel in the sum. This is the uncertainty of the mean, {n}`michelson.se:.1f` km/s, and it does become smaller with more runs.

We call the mean that very many runs made in the same way would approach the *long-run mean*. It need not be the true speed of light. If every run is too high by the same amount, then so is the long-run mean.

```{figure} figures/viz_p09_michelson_hist.pdf
:label: fig-u-hist
:width: 95%
The 100 runs in bins of 50 km/s. The long bar is $s$, the spread of one run; the short bar is the uncertainty of the mean.
```

The step from 79.0 to 7.9 needs a rule for how uncertainties add. Before that we look at counts, where the size of the scatter is known in advance.

(sec-u-counts)=
## Counts

### The scatter of a count

````{prf:example} The scatter of the 2608 counts
:label: ex-u-scounts
One bar of [](#fig-u-bars) stands for many equal intervals, so its squared distance from the mean, {n}`rg.mean:.4f`, is taken that many times:

$$
57 \times (0 - 3.8715)^2 + 203 \times (1 - 3.8715)^2 + \ldots = %{rg.sq_dev_rows[0]:.1f} + %{rg.sq_dev_rows[1]:.1f} + \ldots = %{rg.sq_dev_sum:.1f} ,
$$

with one term for each of the 15 bars. Dividing by $N - 1 = 2607$ and taking the root gives

$$
s = \sqrt{\frac{%{rg.sq_dev_sum:.1f}}{2607}} = \sqrt{%{rg.var:.3f}} = %{rg.s:.2f}\ \text{particles}.
$$

The square root of the mean is almost the same number: $\sqrt{3.8715} = %{rg.sqrt_mean:.2f}$.
````

Counts of independent events scatter by about the square root of their mean, as long as each single chance is small. Rolling two dice shows both the rule and its limit. A double has the chance 1/6, so ten rolls give {n}`slide11.mean_and_scatter[0]:.2f` doubles on average. The root of that is {n}`slide11.mean_and_scatter[2]:.2f`, while the actual scatter of the number of doubles is {n}`slide11.mean_and_scatter[1]:.2f`, somewhat less, because 1/6 is not a small chance. Both numbers are derived in [](#sec-u-root).

(sec-u-poisson)=
### The Poisson distribution

How many intervals should have 0, 1, 2, … particles? Divide an interval into a large number $M$ of short moments, so short that two particles never fall into the same one. Let a particle appear in each moment with the small chance $p$, independently of all the others. The mean number of particles in an interval is then $\lambda = Mp$.

````{prf:proof}
The chance $P(0)$ that no moment has a particle is the product of $M$ equal chances:

$$
P(0) = (1-p)^M = \Bigl(1 - \frac{\lambda}{M}\Bigr)^{M} \longrightarrow e^{-\lambda} \qquad\text{as } M \text{ grows.}
$$

Next we compare the chance of $n$ particles with that of $n-1$. Take any pattern with $n-1$ filled moments and fill one more. There are $M-n+1$ empty moments to choose from, and each pattern with $n$ particles is reached in $n$ ways, once for each particle that could have been the last. Filling a moment replaces a factor $1-p$ by $p$. Therefore

$$
\frac{P(n)}{P(n-1)} = \frac{M-n+1}{n}\cdot\frac{p}{1-p} \longrightarrow \frac{Mp}{n} = \frac{\lambda}{n} ,
$$

since $M$ is very large and $p$ very small. Starting from $P(0)$ and multiplying by $\lambda/1$, $\lambda/2$, …, $\lambda/n$ gives the result.
````

```{math}
:label: eq-u-poisson
P(n) = \frac{\lambda^n}{n!}\, e^{-\lambda} , \qquad n! = 1 \times 2 \times \ldots \times n , \quad 0! = 1 .
```

This is the *Poisson distribution*. It has a single parameter, the mean $\lambda$.

````{prf:example} The expected number of intervals
:label: ex-u-poisson
For $\lambda = 3.8715$ the chance of no particle is $e^{-3.8715} = %{ftc1.share_0:.5f}$, so of 2608 intervals we expect $2608 \times %{ftc1.share_0:.5f} = %{rg.expected_poisson[0]:.1f}$ to be empty. The table has 57. The next numbers follow from the ratio $\lambda/n$:

$$
\begin{aligned}
n = 1:&\quad %{rg.expected_poisson[0]:.1f} \times 3.8715 / 1 = %{rg.expected_poisson[1]:.1f} ,\\
n = 2:&\quad %{rg.expected_poisson[1]:.1f} \times 3.8715 / 2 = %{rg.expected_poisson[2]:.1f} ,\\
n = 3:&\quad %{rg.expected_poisson[2]:.1f} \times 3.8715 / 3 = %{rg.expected_poisson[3]:.1f} ,\\
n = 4:&\quad %{rg.expected_poisson[3]:.1f} \times 3.8715 / 4 = %{rg.expected_poisson[4]:.1f} .
\end{aligned}
$$

The steps are carried out with more digits than are printed.
````

[](#tab-u-poisson) sets the expected numbers beside the counted ones. They agree well, but not exactly, and the question is how large a difference is still to be expected.

```{table} The intervals with *n* particles: counted in 1910, and expected for a Poisson distribution with the same mean.
:label: tab-u-poisson
| *n* | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| counted | 57 | 203 | 383 | 525 | 532 | 408 | 273 | 139 | 45 |
| expected | {n}`rg.expected_poisson[0]:.1f` | {n}`rg.expected_poisson[1]:.1f` | {n}`rg.expected_poisson[2]:.1f` | {n}`rg.expected_poisson[3]:.1f` | {n}`rg.expected_poisson[4]:.1f` | {n}`rg.expected_poisson[5]:.1f` | {n}`rg.expected_poisson[6]:.1f` | {n}`rg.expected_poisson[7]:.1f` | {n}`rg.expected_poisson[8]:.1f` |
```

### One count and its ±

Usually there is only one count, not 2608 of them. Its scatter cannot be read off a histogram then. But the count $n$ is itself an estimate of its own mean, and a count scatters by the root of its mean. So a single count is written

```{math}
:label: eq-u-rootn
n \pm \sqrt n .
```

All particles together are $10\,097 \pm \sqrt{10\,097} = 10\,097 \pm 100$. The number of intervals in a bar of a histogram is a count as well: the bar at four particles is $532 \pm \sqrt{532} = 532 \pm 23$, and the expected {n}`rg.expected_poisson[4]:.1f` lies just outside that range.

The *relative uncertainty* of a count, $\sqrt n / n = 1/\sqrt n$, falls slowly. A count of 100 is known to 10%, a count of 10 000 to 1%: a hundred times as many events for a tenth of the relative uncertainty.

[](#fig-u-errorbars) draws every count with its bar $\pm\sqrt n$. The lower panel shows each difference in units of its own bar, a number called the *pull*:

```{math}
:label: eq-u-pull
\text{pull} = \frac{\text{counted} - \text{expected}}{\sqrt{\text{counted}}} .
```

```{figure} figures/viz_p09_rutherford_errorbars.pdf
:label: fig-u-errorbars
:width: 98%
The counts with error bars $\pm\sqrt n$. The stepped line is the expected number, here the average of 100 000 simulated records; it agrees with equation [](#eq-u-poisson) to within a tenth of an interval. Below: the pulls, with the band from $-1$ to $+1$.
```

Of the twelve bars from 0 to 11 particles, eight reach the expected line and four do not. About one in three is expected to miss, because an error bar of this kind is not a limit. If all twelve bars touched the line, we would suspect that they were too long.

The one large pull is at eight particles, $(45 - %{rg.expected_sim_100k[8]:.1f})/\sqrt{45} = -3.4$. Part of that is the fault of the bar. A count that happens to come out low also gets a bar that is too short. Measured in the root of the *expected* number, $\sqrt{68.0} = 8.2$, the distance is {n}`rg.dev_in_expected_root[8]:.1f`. For very small counts the rule $\pm\sqrt n$ fails altogether: no interval had 12 particles, and $0 \pm 0$ would claim a certainty nobody has. With an expectation below about ten, use the Poisson distribution itself.

### A share and a rate

If a count is divided by a number that is known exactly, its ± is divided by the same number.

````{prf:example} A share and a rate
:label: ex-u-rate
*The share of empty intervals.* Of the 2608 intervals, 57 had no particle:

$$
\frac{57}{2608} = %{slide17.share[0]:.4f} , \qquad \pm\frac{\sqrt{57}}{2608} = \pm\frac{%{slide15.counts[2]:.2f}}{2608} = \pm %{slide17.share[1]:.4f} ,
$$

so the share is $%{slide17.share[2]:.2f} \pm %{slide17.share[3]:.2f}\%$.

*The rate of particles.* The 2608 intervals of 7.5 s last 19 560 s:

$$
\frac{10\,097}{19\,560\ \text{s}} = %{rg.rate[0]:.4f}\ \text{per s} , \qquad \pm\frac{%{rg.sqrt_particles:.1f}}{19\,560\ \text{s}} = \pm %{rg.rate[1]:.4f}\ \text{per s}.
$$

The relative uncertainty of the rate, $0.0051/0.5162 = 1.0\%$, is that of the count, $100/10\,097$.
````

For a large share there is a correction. When $n$ of $N$ cases have a property, $n$ cannot exceed $N$, and its scatter is smaller than $\sqrt n$ by the factor $\sqrt{1 - n/N}$ (this is the 5/6 of the dice again, see [](#sec-u-root)). For 57 of 2608 the factor is {n}`slide17.share_full_rule[0]:.2f` and can be left out; for 67 of 100 it is {n}`ftc4.share_half[1]:.2f` and cannot.

(sec-u-propagation)=
### Carrying a ± through a formula

On average, how much time passes between two particles? The mean interval is one divided by the rate, $1/0.5162 = 1.937$ s. To find its ±, change the rate by its own ± and see how far the result moves. Such a small change of an input is a *nudge*, and carrying an uncertainty from an input to a result is called *propagation*.

````{prf:example} The mean time between two particles
:label: ex-u-nudge
With the rate $0.5162 \pm 0.0051$ per s:

$$
\begin{aligned}
\text{rate} + 0.0051:&\quad 1/0.5213 = %{slide20.nudge_4digit[1]:.4f}\ \text{s, a change of } %{slide20.nudge_4digit[2]:+.4f}\ \text{s};\\
\text{rate} - 0.0051:&\quad 1/0.5111 = %{slide20.nudge_4digit[3]:.4f}\ \text{s, a change of } %{slide20.nudge_4digit[4]:+.4f}\ \text{s}.
\end{aligned}
$$

The two changes are nearly equal in size, and the result is $1.937 \pm 0.019$ s, again with a relative uncertainty of 1.0% ([](#fig-u-propagate)).
````

```{figure} figures/viz_p09_propagate.pdf
:label: fig-u-propagate
:width: 100%
The curve 1 ÷ rate. On the right, close to the measured rate, the band of the rate is carried through the curve to a band of the mean interval.
```

Close to the measured value the curve is almost a straight line, and how far the result moves is set by its slope. If $y = f(x)$ and $\sigma_x$ is the uncertainty of $x$, then

```{math}
:label: eq-u-prop
\sigma_y = \left|\frac{\mathrm{d}f}{\mathrm{d}x}\right| \sigma_x .
```

Here the slope of $1/x$ is $-1/x^2 = -1/0.5162^2 = -3.75\ \text{s}^2$, and $3.75 \times 0.0051 = 0.019$ s, as before.

Equation [](#eq-u-prop) holds only while the curve is nearly straight over the width of the ±. If the rate were known only to $\pm 0.05$ per s, the two nudges would give {n}`slide20.nudge_sigma_005[2]:+.3f` and {n}`slide20.nudge_sigma_005[3]:+.3f` s. They are no longer equal, and the result should then be given with two different numbers, one for each side. Nudging in both directions shows this; the formula does not.

(sec-u-gauss)=
## The Gaussian distribution

### Distances in standard deviations

Is a run of 1070 km/s unusual? Its distance from the mean is 217.6 km/s, and whether that is much depends on how far the runs scatter. So the distance is counted in standard deviations:

```{math}
:label: eq-u-z
z = \frac{x - \bar x}{s} .
```

For this run $z = (1070 - 852.4)/79.0 = %{slide22.z_1070_740_850_620[0]:+.2f}$; for the slowest run, 620 km/s, $z = %{slide22.z_1070_740_850_620[3]:+.2f}$. The number $z$ has no unit, and so it can be compared between quantities of any kind.

### The curve

The histogram of the runs has one peak and falls off on both sides in about the same way. Many sums of small independent effects have this shape, and it is described by the *Gaussian* or *normal* distribution:

```{math}
:label: eq-u-gauss
f(x) = \frac{1}{\sigma\sqrt{2\pi}}\; e^{-z^2/2} , \qquad z = \frac{x - \mu}{\sigma} .
```

It has two parameters: $\mu$, the position of the centre, and $\sigma$, the width. Greek letters are used for the curve and Latin letters for the data. When the curve is laid over the runs, $\bar x$ is taken for $\mu$ and $s$ for $\sigma$.

The factor $e^{-z^2/2}$ gives the shape. It is 1 at the centre, {n}`slide24.heights[0]:.3f` one width out, {n}`slide24.heights[1]:.3f` two widths out and {n}`slide24.heights[2]:.3f` three widths out. The factor in front makes the whole area under the curve equal to 1. The area over any range is then the share of the values that fall into it. It follows that a wider curve is also lower.

````{prf:example} The curve laid over the histogram of the runs
:label: ex-u-curve
With $\sigma = 79.0$ km/s the height at the centre is

$$
\frac{1}{79.0 \times %{slide26.sqrt_2pi:.3f}} = %{slide26.top_density:.5f}\ \text{per km/s}.
$$

A bin is 50 km/s wide, so near the centre it holds the share $0.00505 \times 50 = 0.252$ of the values. Of 100 runs that is {n}`slide26.curve_per_bin[0]:.1f`. One width out it is $%{slide26.curve_per_bin[0]:.1f} \times 0.607 = %{slide26.curve_per_bin[1]:.1f}$.

The histogram has 28 runs in the central bin and, in the bins one width out, 12 and 10. Each of these is a count, so we expect it to differ from the curve by about its root: $\sqrt{15.3} = %{slide26.file_against_curve[0]:.1f}$. The differences, $-3.3$ and $-5.3$, are {n}`slide26.file_against_curve[1]:.1f` and {n}`slide26.file_against_curve[2]:.1f` in this unit. The curve describes the runs within their scatter ([](#fig-u-gauss)).
````

```{figure} figures/viz_p09_gauss_4.pdf
:label: fig-u-gauss
:width: 76%
The Gaussian with $\mu = 852.4$ and $\sigma = 79.0$ km/s over the histogram of the runs. The numbers are its heights in runs per bin.
```

(sec-u-areas)=
### The areas

Of all values of a Gaussian, {n}`slide27.areas_1_2_3[0]:.1f`% lie within one $\sigma$ of the centre, {n}`slide27.areas_1_2_3[1]:.1f`% within two and {n}`slide27.areas_1_2_3[2]:.1f`% within three ([](#fig-u-areas)). These shares belong to $z$ and are the same for every Gaussian, whatever its centre, width and unit. The area has no simple formula; it is computed numerically.

```{figure} figures/viz_p09_areas.pdf
:label: fig-u-areas
:width: 88%
The share of the values of a Gaussian between $-z$ and $+z$, for $z = 1$, 2 and 3.
```

We can count the same shares on the runs.

```python
for k in (1, 2, 3):
    inside = np.abs(speed - mean) < k * s
    print(f"within {k} s: {inside.sum()} of {N}")
```

```text
within 1 s: 67 of 100
within 2 s: 97 of 100
within 3 s: 100 of 100
```

The expected numbers are 68.3, 95.4 and 99.7. Turned around, they say how often chance alone gives a larger distance: in 31.7% of cases more than $1\sigma$, in 4.6% more than $2\sigma$, in {n}`slide46.beyond[2]:.2f`% more than $3\sigma$. These three numbers are used whenever two results are compared ([](#sec-u-compare)).

Not everything is Gaussian. The counts of [](#fig-u-bars) are not: they cannot fall below zero, and the tail on the right is longer than the one on the left. But the larger its mean, the more closely a Poisson distribution follows a Gaussian with $\mu = \lambda$ and $\sigma = \sqrt\lambda$. For $\lambda = 100$ a count falls between 90 and 110 in {n}`ftc2.mean100[0]:.1f`% of cases, and the Gaussian gives the same {n}`ftc2.mean100[1]:.1f`% for the range from 89.5 to 110.5.

(sec-u-mean)=
## The uncertainty of a mean

### The sum of two uncertain numbers

Suppose one number is off by 3, up or down with equal chance, and another by 4, also up or down. How far off is their sum? There are four equally likely cases.

```{table} The four sums of a deviation of ±3 and a deviation of ±4.
:label: tab-u-four
| First | Second | Sum | Square of the sum |
|--:|--:|--:|--:|
| +3 | +4 | +7 | 49 |
| +3 | −4 | −1 | 1 |
| −3 | +4 | +1 | 1 |
| −3 | −4 | −7 | 49 |
```

The mean of the four squares is $(49+1+1+49)/4 = 25$, and its root is 5. The typical deviation of the sum is 5, not 7, because in half of the cases the two deviations partly cancel. And $5^2 = 3^2 + 4^2$.

To see that this holds in general, call the deviations $a$ and $b$, and write $\langle\ldots\rangle$ for the average over very many repetitions. The squared uncertainties are $\sigma_1^2 = \langle a^2\rangle$ and $\sigma_2^2 = \langle b^2\rangle$.

````{prf:proof}
For every single repetition

$$
(a+b)^2 = a^2 + b^2 + 2ab .
$$

Averaging over the repetitions gives

$$
\sigma_{\text{sum}}^2 = \sigma_1^2 + \sigma_2^2 + 2\,\langle ab\rangle .
$$

If $a$ and $b$ are *independent*, then knowing $a$ says nothing about $b$. For each value of $a$, positive and negative values of $b$ then balance, and $\langle ab\rangle = 0$.
````

```{math}
:label: eq-u-squares
\sigma_{\text{sum}} = \sqrt{\sigma_1^2 + \sigma_2^2} \qquad\text{for independent deviations.}
```

Independent uncertainties add in squares. The same holds for a difference, since $(a-b)^2 = a^2 + b^2 - 2ab$ has the same average. Because of the squares the larger uncertainty dominates: 10 and 1 give $\sqrt{101} = 10.05$.

````{prf:example} Testing the rule on pairs of runs
:label: ex-u-pairs
Each run scatters by 79.0 km/s. The sum of two independent runs should then scatter by

$$
\sqrt{79.0^2 + 79.0^2} = \sqrt{%{slide34.sum_two_sq:.0f}} = %{slide34.sum_two:.1f}\ \text{km/s}.
$$

The 100 runs make 50 pairs. If the runs are first put into a random order, the 50 sums scatter by {n}`pairs.shuffled_1000[0]:.0f` km/s on average over 1000 such orders, between {n}`pairs.shuffled_spread[1]:.1f` and {n}`pairs.shuffled_spread[2]:.1f` km/s in a single one. The rule holds.

If the runs are paired as they were measured, the first with the second, the third with the fourth, and so on, the 50 sums scatter by {n}`pairs.neighbours[3]:.1f` km/s. None of the 1000 random orders gave that much. The middle term shows why. Let $a$ be the deviation of the first run of a pair from the mean of the 50 first runs, and $b$ that of the second run from the mean of the 50 second runs. The averages over the pairs are, rounded to tens,

| (km/s)² | $\langle a^2 + b^2\rangle$ | $\langle 2ab\rangle$ | $\langle (a+b)^2\rangle$ |
|:--|--:|--:|--:|
| runs in a random order | 12 610 | −140 | 12 470 |
| runs as measured | 12 550 | +6220 | 18 770 |

Neighbouring runs tend to lie on the same side of the mean. They are not independent, and [](#sec-u-blocks) works out what that does to the uncertainty of the mean.
````

(sec-u-se)=
### The mean of *N* measurements

Add $N$ independent measurements that each scatter by $\sigma$. By equation [](#eq-u-squares), applied again and again, the squares add $N$ times:

$$
\sigma_{\text{sum}}^2 = \sigma^2 + \sigma^2 + \ldots = N\sigma^2 , \qquad \sigma_{\text{sum}} = \sigma\sqrt N .
$$

The sum grows like $N$, but its scatter only like $\sqrt N$. The mean is the sum divided by the fixed number $N$, and so is its uncertainty:

```{math}
:label: eq-u-se
\sigma_{\bar x} = \frac{\sigma\sqrt N}{N} = \frac{\sigma}{\sqrt N} \approx \frac{s}{\sqrt N} .
```

This is the *standard error of the mean*. In the last step the unknown $\sigma$ is replaced by its estimate from the data, $s$. For Michelson's runs it is $79.0/\sqrt{100} = 7.9$ km/s.

To halve the standard error takes four times as many measurements: 400 runs would give {n}`slide38.s_over_sqrtN[6]:.1f` km/s. To gain one more decimal digit takes a hundred times as many.

(sec-u-nminus1)=
### Why *s* is divided by *N* − 1

The standard deviation should tell how far the values lie from the long-run mean $\mu$. That mean is not known, so $\bar x$ takes its place. But $\bar x$ was computed from the same values and lies closer to them than $\mu$ does. The sum of squares in equation [](#eq-u-s) is therefore a little too small, and we can work out by how much.

````{prf:proof}
Write $x_i - \mu = (x_i - \bar x) + (\bar x - \mu)$, square it and add over all $i$. The middle terms contain $\sum_i (x_i - \bar x)$, which is zero by the definition of the mean. What remains is

$$
\sum_i (x_i-\mu)^2 = \sum_i (x_i-\bar x)^2 + N(\bar x - \mu)^2 .
$$

Now average over many repetitions. The left side gives $N\sigma^2$. In the last term $\langle(\bar x-\mu)^2\rangle$ is the squared uncertainty of the mean, $\sigma^2/N$ by equation [](#eq-u-se), so that term gives $\sigma^2$. Hence

$$
\Bigl\langle \sum_i (x_i-\bar x)^2 \Bigr\rangle = N\sigma^2 - \sigma^2 = (N-1)\,\sigma^2 ,
$$

and dividing the sum by $N-1$ gives $\sigma^2$ on average.
````

We can watch this happen by drawing four runs at random, many times over, and treating the 100 runs as the whole from which they are drawn.

```python
rng = np.random.default_rng(2027)
fours = rng.choice(speed, size=(100_000, 4))
print(f"all 100 runs:            {speed.var():.0f}")
print(f"fours, divided by N:     {fours.var(axis=1).mean():.0f}")
print(f"fours, divided by N - 1: {fours.var(axis=1, ddof=1).mean():.0f}")
```

```text
all 100 runs:            6180
fours, divided by N:     4643
fours, divided by N - 1: 6191
```

Dividing by $N = 4$ gives three quarters of the true value, as the derivation says. Dividing by 3 puts it right. For 100 runs the difference is small: {n}`michelson.s_ddof0:.1f` instead of {n}`michelson.s:.1f` km/s. In NumPy, `std()` divides by $N$ unless `ddof=1` is given.

(sec-u-root)=
### Why a count scatters by its root

A count is also a sum, and equation [](#eq-u-squares) gives its scatter. Look at one trial that succeeds with chance $p$, and let it count 1 for a success and 0 otherwise. Its mean is $p$. A success lies $1-p$ above the mean, a failure $p$ below it. The mean of the squared deviations is

$$
p\,(1-p)^2 + (1-p)\,p^2 = p\,(1-p)\,\bigl[(1-p) + p\bigr] = p\,(1-p) .
$$

The number of successes in $M$ independent trials is the sum of $M$ such terms, so

```{math}
:label: eq-u-binomial
\sigma^2 = M\,p\,(1-p) .
```

For the doubles in ten rolls of two dice this is $10 \times \tfrac16 \times \tfrac56 = %{root.ten_rolls[0]:.2f}$, and $\sigma = %{root.ten_rolls[1]:.2f}$, the number quoted in [](#sec-u-counts).

For the α particles, divide the interval of 7.5 s into 100 000 moments. The chance of a particle in one of them is $3.8715/100\,000 = 0.0000387$, and $1-p = 0.99996$ is 1 for all practical purposes. What remains is

$$
\sigma^2 = Mp = \lambda , \qquad \sigma = \sqrt\lambda ,
$$

the root of the mean, here $\sqrt{3.87} = 1.97$. The derivation also shows what the rule needs: the events must be independent, and each single chance must be small.

(sec-u-bootstrap)=
### Checking the standard error without a formula

There is a second way to find how far a mean scatters. Draw 100 values at random from the 100 measured ones, putting each back before the next is drawn; some runs are then taken twice, others not at all. Compute the mean. Repeat this many times and look at the spread of the means. The method is called the *bootstrap*.

```python
rng = np.random.default_rng(2027)
draws = rng.choice(speed, size=(10_000, 100))     # 10 000 new sets of 100
means = draws.mean(axis=1)
medians = np.median(draws, axis=1)
print(f"s / sqrt(N):       {s / np.sqrt(N):.2f} km/s")
print(f"spread of means:   {means.std(ddof=1):.2f} km/s")
print(f"spread of medians: {medians.std(ddof=1):.2f} km/s")
```

```text
s / sqrt(N):       7.90 km/s
spread of means:   7.84 km/s
spread of medians: 8.04 km/s
```

The spread of the means agrees with the formula. The last line gives the uncertainty of the median, for which this chapter has no formula at all.

[](#fig-u-means) repeats the experiment for means of 1, 4, 16 and 100 draws. The spread falls as equation [](#eq-u-se) says. The shape changes too. The single runs are ragged, but the means of 16 and of 100 draws follow a smooth, symmetric bell. Means of many independent values come out close to Gaussian even if the values themselves are not, which is known as the *central limit theorem*.

```{figure} figures/viz_p09_means.pdf
:label: fig-u-means
:width: 88%
The means of $N$ values drawn at random from the 100 runs, 1000 means for each $N$. The vertical line is the mean of the 100 runs, 852.4 km/s.
```

### What ± one standard error says

In practice there is one mean and its ±, and the long-run mean is unknown. In a simulation it is known. In [](#fig-u-intervals) 20 values are drawn from the 100 runs, and their mean is given the bar $79.0/\sqrt{20} = 17.7$ km/s. This is done again and again. The long-run mean of such draws is exactly 852.4.

```{figure} figures/viz_p09_intervals.pdf
:label: fig-u-intervals
:width: 100%
Fifty means of 20 draws, each with ± one standard error. Forty of the intervals hold the long-run mean, ten do not.
```

Of 2000 such intervals {n}`slide39.hold[1]:.1f`% hold the long-run mean. This is the meaning of ± one standard error: *an interval made in this way holds the long-run mean in about two cases out of three*. With ± two standard errors it is about 95%; here 96.2% of the 2000 did. Unless something else is stated, a ± in a physics paper is one standard error, and missing it once in three times is normal.

(sec-u-blocks)=
### When the runs are not independent

The standard error rests on the assumption that the runs are independent, and [](#ex-u-pairs) has already shown that neighbouring runs are not. To see how much this matters, cut the record into five blocks of 20 runs in the order of measuring ([](#fig-u-blocks)).[^blocks] If all runs were independent, the five block means would scatter by $79.0/\sqrt{20} = 17.7$ km/s.

[^blocks]: The column `Expt` of the file numbers these five blocks, and the help page of R calls them experiments. They are not: the record was divided in this way in a paper of 1977 [@RHistData], and two of the boundaries fall inside a day of measuring.

```{figure} figures/viz_p09_five_blocks.pdf
:label: fig-u-blocks
:width: 95%
The 100 runs in the order of measuring, with the mean of each block of 20.
```

```python
blocks = speed.reshape(5, 20).mean(axis=1)
scatter = blocks.std(ddof=1)
print("block means:", blocks)
print(f"their scatter: {scatter:.1f} km/s, expected {s / np.sqrt(20):.1f} km/s")

rng = np.random.default_rng(2027)
shuffled = [rng.permutation(speed).reshape(5, 20).mean(axis=1).std(ddof=1)
            for _ in range(1000)]
print(f"1000 random orders: {np.sum(np.array(shuffled) >= scatter)} "
      "scatter as much or more")
print(f"from the blocks: +- {scatter / np.sqrt(5):.1f} km/s")
```

```text
block means: [909.  856.  845.  820.5 831.5]
their scatter: 34.4 km/s, expected 17.7 km/s
1000 random orders: 1 scatter as much or more
from the blocks: +- 15.4 km/s
```

The block means scatter twice as far as independent runs allow. Putting the same 100 values into a random order makes the excess disappear, so it lies in the order, not in the values. Runs made close together in time share something: the setting of the mirrors, the state of the air, the eye of the observer. Twenty runs in a row are then worth fewer than twenty independent ones.

A cautious remedy is to take the five block means as five measurements. By equation [](#eq-u-se) their mean, which is again 852.4, has the uncertainty

```{math}
:label: eq-u-blocks
\sigma_{\bar x} = \frac{%{blocks.s_of_means:.1f}}{\sqrt 5} = %{blocks.se_from_blocks:.1f}\ \text{km/s} ,
```

which is {n}`blocks.factor[0]:.2f` times the 7.9 found before. The Particle Data Group enlarges the uncertainty of an average by a factor of the same kind when its inputs scatter more than their own ± allow, and calls it the scale factor $S$ [@PDG2024].

The result of the 100 runs is therefore $299\,852 \pm 15$ km/s. Plotting the data in the order in which they were taken, before the order is thrown away by a histogram, is what reveals the problem.

(sec-u-offset)=
## What the scatter does not show

### The distance from the reference

With equation [](#eq-u-z), applied to a mean and its standard error, the distance of Michelson's result from the speed of light in air is

$$
z = \frac{\text{value} - \text{reference}}{\text{uncertainty}} = \frac{%{michelson.mean_full:.1f} - 299\,734.5}{15.4} = \frac{%{open.mean_minus_ref:.1f}}{15.4} = %{open.z_ref_blocks:+.1f} .
$$

We took the reference that lies closest; the other two in [](#tab-u-air) give {n}`ref4.z_blocks[1]:.1f` and {n}`ref4.z_blocks[2]:.1f`. Chance alone gives more than 3 in only {n}`slide46.beyond[2]:.2f`% of cases. A distance of more than seven standard errors is not scatter. All 100 runs are too high by roughly the same amount, and because they share it, nothing in the 100 numbers reveals it.

### Statistical and systematic uncertainty

Two kinds of uncertainty have to be kept apart.

- The **statistical uncertainty** $\sigma_{\text{stat}}$ describes the scatter from run to run. It is found from the data, and it shrinks as $1/\sqrt N$.
- The **systematic uncertainty** $\sigma_{\text{syst}}$ describes how large an offset shared by all runs could be. It has to be estimated from knowledge of the instrument and the method: how well the distance was measured, how well the clock was checked, which correction was applied for the temperature. It does not shrink with more runs.

[](#fig-u-more) shows the difference. If more runs had been made with the same apparatus, the standard error would have gone down and the offset would have stayed. With 10 000 runs the result would have been $852.4 \pm 0.8$ on the shortened scale, and as wrong as before. Counted in standard errors the distance would even have grown, from 15 to 149.

```{figure} figures/viz_p09_more_runs.pdf
:label: fig-u-more
:width: 84%
The standard error $s/\sqrt N$ falls as runs are added. The distance from the reference value does not. Both axes are logarithmic. The runs are taken as independent.
```

Michelson knew this distinction. For his final value, in vacuum, he gave 299 944 ± 51 km/s. Of the 51, about 45 km/s are his estimate for constant errors that all go in the same direction, and the remaining 6 come from the scatter. His value lies 151.5 km/s above *c*, three times his own ±. The offset was larger than he believed possible, and it was found only when the speed of light was measured again by other methods.

An uncertainty is stated before the true value is known; an *error*, the actual distance from the true value, is known only afterwards, if ever. If the systematic and the statistical part are independent, they add in squares to a total uncertainty. In a result they are usually given separately, so that a reader can tell which of the two would improve with more data.

### The same question asked of a language model

On 22 December 2026 the file `morley.csv` was given to Claude in three new sessions, with the question: "What is the speed of light from these 100 measurements, with its uncertainty?" All three answers had the mean and the 7.9 km/s right, and all three noticed on their own that the blocks scatter too much and gave ±15 km/s. All three also compared the result with the speed of light in *vacuum*, and called the five blocks of the file "experiments". The arithmetic was correct; what was not checked is what the numbers in the file mean. That part of the work is left to the person who asks. The workbook page of this lecture has the three answers in full.

(sec-u-compare)=
## Comparing and combining two measurements

### The difference of two results

Two measurements of the same quantity never agree exactly. To judge the difference, compare it with its own uncertainty, which by equation [](#eq-u-squares) is $\sqrt{\sigma_1^2 + \sigma_2^2}$:

```{math}
:label: eq-u-compare
z = \frac{\bar x_1 - \bar x_2}{\sqrt{\sigma_1^2 + \sigma_2^2}} .
```

The rule asks that the two be independent. If the second is an exactly known reference, $\sigma_2 = 0$, and we are back at the distance from a reference.

````{prf:example} Two halves of the tape of 1910
:label: ex-u-halves
Rutherford and Geiger printed their counts in four parts. Parts I and II together have 5513 particles in 1388 intervals, parts III and IV have 4584 in 1220. Per interval this is

$$
\begin{aligned}
\bar x_1 &= \tfrac{5513}{1388} \pm \tfrac{\sqrt{5513}}{1388} = %{parts.per_interval[0]:.4f} \pm %{parts.per_interval[1]:.4f} ,\\
\bar x_2 &= \tfrac{4584}{1220} \pm \tfrac{\sqrt{4584}}{1220} = %{parts.per_interval[2]:.4f} \pm %{parts.per_interval[3]:.4f} .
\end{aligned}
$$

The difference is {n}`parts.diff[0]:.4f`, its uncertainty $\sqrt{0.0535^2 + 0.0555^2} = %{parts.diff[1]:.4f}$, and $z = %{parts.diff[2]:+.1f}$. Chance gives a distance of 2.8 or more in {n}`parts.beyond[1]:.1f`% of cases.

Was the source weaker in the second half? It may have been: polonium decays, and the paper says that the source was moved closer to the screen every day to make up for that. But four parts can be paired in three ways, and the other two pairings give $z = 0.8$ and $0.9$. Whoever tries all three and reports only the largest finds a $z$ this large by chance up to three times as often. How many comparisons were made has to be reported with the result.
````

There is no sharp border between agreement and disagreement. A common reading is that up to $|z| \approx 2$ the two results are compatible, that above 3 something is wrong with one of them or with its ±, and that the range between calls for more data. In particle physics a new effect is claimed only from $|z| = 5$ on.

### The mass of the Higgs boson, 2012

In July 2012 two experiments at CERN, ATLAS and CMS, announced a new particle, the Higgs boson. Their papers give its mass [@ATLAS2012; @CMS2012]:

$$
\begin{aligned}
\text{ATLAS:}&\quad 126.0 \pm 0.4\,(\text{stat}) \pm 0.4\,(\text{syst})\ \text{GeV} ,\\
\text{CMS:}&\quad 125.3 \pm 0.4\,(\text{stat}) \pm 0.5\,(\text{syst})\ \text{GeV}.
\end{aligned}
$$

The unit GeV is used for the masses of particles; the proton has 0.94 GeV. Adding the two parts in squares gives $\sqrt{0.4^2+0.4^2} = %{higgs2012.totals[0]:.2f}$ GeV for ATLAS and $\sqrt{0.4^2+0.5^2} = %{higgs2012.totals[1]:.2f}$ GeV for CMS. The difference is

$$
z = \frac{126.0 - 125.3}{\sqrt{0.57^2 + 0.64^2}} = \frac{0.7}{%{higgs2012.z[1]:.2f}} = %{higgs2012.z[0]:+.1f} .
$$

The two agree. They were made with different detectors by different people, so this is strong support for both.

(sec-u-weighted)=
### The weighted mean

Two results that agree can be combined into one that is better than either. The plain average of the two is not the best choice, because the more precise result should count for more. But how much more? We write the combination as

$$
\bar x = w_1 \bar x_1 + w_2 \bar x_2 , \qquad w_1 + w_2 = 1 ,
$$

and look for the weights that make its uncertainty as small as possible.

````{prf:proof}
The two are independent, so $\sigma^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2$. Put $w_2 = 1 - w_1$ and set the derivative with respect to $w_1$ to zero:

$$
2 w_1 \sigma_1^2 - 2(1-w_1)\,\sigma_2^2 = 0 \qquad\Longrightarrow\qquad w_1\sigma_1^2 = w_2\sigma_2^2 .
$$

The weights are in proportion to $1/\sigma_1^2$ and $1/\sigma_2^2$. Dividing by their sum $W = 1/\sigma_1^2 + 1/\sigma_2^2$ makes them add up to 1, and then

$$
\sigma^2 = \frac{1}{W^2}\left(\frac{\sigma_1^2}{\sigma_1^4} + \frac{\sigma_2^2}{\sigma_2^4}\right) = \frac{1}{W^2}\,W = \frac1W .
$$
````

```{math}
:label: eq-u-weighted
\bar x = \frac{\bar x_1/\sigma_1^2 + \bar x_2/\sigma_2^2}{1/\sigma_1^2 + 1/\sigma_2^2} , \qquad \frac{1}{\sigma^2} = \frac{1}{\sigma_1^2} + \frac{1}{\sigma_2^2} .
```

The formula can be read as counting runs. A mean of $N$ runs has $\sigma^2 = s^2/N$, so $1/\sigma^2$ is in proportion to $N$. It tells how many runs a result is worth. Joining two sets of runs adds their numbers, and each set counts by its number of runs. With more than two results each of the sums gets more terms.

````{prf:example} The two masses combined
:label: ex-u-higgs
The weights before division by their sum are

$$
\frac{1}{0.566^2} = %{higgs2012.weights[0]:.3f} , \qquad \frac{1}{0.640^2} = %{higgs2012.weights[1]:.3f} , \qquad W = %{higgs2012.combined[1]:.3f} ,
$$

so ATLAS counts for {n}`higgs2012.weights[2]:.0f`% and CMS for {n}`higgs2012.weights[3]:.0f`%. The combined mass is

$$
\frac{3.125 \times 126.0 + 2.439 \times 125.3}{5.564} = %{higgs2012.combined[2]:.2f}\ \text{GeV} , \qquad \sigma = \frac{1}{\sqrt{5.564}} = %{higgs2012.combined[3]:.2f}\ \text{GeV}.
$$

The result, $125.69 \pm 0.42$ GeV, is more precise than either input ([](#fig-u-combine)). It treats the systematic uncertainties of the two detectors as independent, which is an approximation.
````

```{figure} figures/viz_p09_combine.pdf
:label: fig-u-combine
:width: 84%
The mass of the Higgs boson from the two papers of 2012, each with its total uncertainty, and the weighted mean.
```

In 2015 the two experiments combined all their data of 2011 and 2012 and found $125.09 \pm 0.21\,(\text{stat}) \pm 0.11\,(\text{syst})$ GeV [@ATLASCMS2015]. The value of 2012 lies 0.60 GeV higher, 1.4 times its own uncertainty.

### When not to combine

A combination can be no better than the uncertainties that go into it.

````{prf:example} The first 20 runs and the other 80
:label: ex-u-first20
Michelson's first 20 runs give {n}`compare.first20[0]:.1f` ± {n}`compare.first20[1]:.1f` km/s and the other 80 give {n}`compare.other80[0]:.1f` ± {n}`compare.other80[2]:.1f` km/s, each with its own $s/\sqrt N$. They differ by {n}`compare.diff:.1f` km/s, and $z = %{compare.z:.1f}$: taken at face value, the two disagree. The weighted mean would be {n}`compare.weighted[0]:.1f` ± {n}`compare.weighted[1]:.1f` km/s, 8 km/s below the mean of all the runs.

But the block means have shown that $s/\sqrt N$ is too small for this record, by a factor of {n}`blocks.factor[0]:.2f`. With both uncertainties enlarged by it, $z = %{compare.enlarged[0]:.1f}$, and the two parts agree. The weights of the weighted mean would have rested on a wrong ±. The plain mean of all the runs with the ± of 15 km/s remains the better statement.
````

(sec-u-writing)=
## Writing a result

[](#tab-u-summary) collects the formulas of this chapter and what each of them needs.

```{table} The formulas of this chapter.
:label: tab-u-summary
| Quantity | Uncertainty | Needs |
|:--|:--|:--|
| one count $n$ | $\sqrt n$ | independent events, each with a small chance; $n$ not too small |
| share $n/N$ | $\sqrt n/N \times \sqrt{1 - n/N}$ | independent cases, $N$ fixed |
| $y = f(x)$ | $\lvert\mathrm{d}f/\mathrm{d}x\rvert\,\sigma_x$ | a curve nearly straight over $\pm\sigma_x$ |
| sum or difference | $\sqrt{\sigma_1^2 + \sigma_2^2}$ | independent deviations |
| mean of $N$ values | $s/\sqrt N$ | independent values |
| weighted mean | $1/\sqrt{1/\sigma_1^2 + 1/\sigma_2^2}$ | independent results with trustworthy $\sigma$ |
```

A program prints `852.4 ± 7.901054781905178`. Most of these digits mean nothing, because the ± itself is known only roughly. A result has four parts:

1. the value, rounded to the same decimal place as its ±;
2. the ±, with two significant digits;
3. the unit;
4. how the ± was found, and what it does not cover.

For Michelson's runs: *the speed of light in air is $299\,852 \pm 15$ km/s; the ± is the standard error from the means of five blocks of 20 runs, and it does not cover an offset shared by all runs.* In the steps of a calculation keep at least one digit more than in the result, and round only at the end.

(sec-u-exercises)=
## Exercises

```{exercise} A count and a rate
:label: xr-u-rate
A detector registers 1600 events in 5 minutes. Give the count, and the rate per second, with their uncertainties. For how long must it run until the rate is known to 1%?
```

```{exercise} Two counts added and subtracted
:label: xr-u-background
(a) In the record of 1910, 57 intervals had no particle and 203 had one. Give the number of intervals with at most one particle and its ±, first by adding in squares, then by treating the sum as one count. (b) A detector counts 400 events with a source in front of it, and 100 events in the same time without the source. How many events came from the source, with what ±? Why is the ± not $\sqrt{300}$?
```

```{exercise} The next bar
:label: xr-u-five
Use the ratio $P(n)/P(n-1) = \lambda/n$ to get the expected number of intervals with five particles from that with four, {n}`rg.expected_poisson[4]:.1f`. The record has 408. Is the difference unusual?
```

```{exercise} Outside two standard deviations
:label: xr-u-outside
A machine makes 500 parts whose lengths follow a Gaussian with $\mu = 20.00$ mm and $\sigma = 0.05$ mm. Parts shorter than 19.90 mm or longer than 20.10 mm are rejected. How many rejects do you expect, and how far may the number vary?
```

```{exercise} The next four runs
:label: xr-u-four
Runs 5 to 8 of Michelson's record are 930, 850, 950 and 980 km/s. Compute their mean, $s$ and the standard error. Compare the mean with that of the first four runs, {n}`slide5.first4_mean:.1f` km/s with $s = %{slide5.first4_s:.1f}$ km/s ([](#ex-u-four)). Do the two agree?
```

```{exercise} The volume of a ball
:label: xr-u-ball
The radius of a steel ball is $r = 10.0 \pm 0.1$ mm. Find its volume $V = \tfrac43\pi r^3$ and the ± of the volume, once by nudging the radius in both directions and once by equation [](#eq-u-prop). Show that the relative uncertainty of $V$ is three times that of $r$.
```

```{exercise} One day of measuring
:label: xr-u-day
On 13 June 1879 Michelson made ten runs with a mean of {n}`days.means[5]:.1f` km/s. Within a day the runs scatter by {n}`days.within_s:.1f` km/s. How many standard errors does the mean of that day lie from 852.4? What do you conclude?
```

```{exercise} More data for the Higgs boson
:label: xr-u-higgs
The combined mass of 2015 is $125.09 \pm 0.21\,(\text{stat}) \pm 0.11\,(\text{syst})$ GeV. What is its total uncertainty? What would it be with 4 times the data, and with 100 times the data, if the systematic part stayed as it is?
```

```{exercise} A combination is never worse
:label: xr-u-never
Show from equation [](#eq-u-weighted) that the weighted mean of two results always has a smaller uncertainty than the better of the two. What happens when $\sigma_2$ is ten times $\sigma_1$?
```

```{exercise} Newcomb's measurement, with Python
:label: xr-u-newcomb
In 1882 Simon Newcomb measured 66 times how long light takes to cover a fixed distance. The file `newcomb.csv` [@RMASS] holds the times in a column `dat`, as billionths of a second after 24 800. On this scale the modern value is 33.02. Compute the mean, $s$, the standard error and $z$ against the modern value. Then look at the smallest values, and repeat the calculation without the two that are negative. Which of the two results would you report?
```

(sec-u-solutions)=
## Solutions

```{solution} xr-u-rate
:label: sol-u-rate
The count is $1600 \pm \sqrt{1600} = 1600 \pm 40$. Dividing by 300 s gives a rate of $5.33 \pm 0.13$ per s. The relative uncertainty is $40/1600 = 2.5\%$. For 1% we need $1/\sqrt n = 0.01$, that is $n = 10\,000$ events, which take $10\,000/5.33 = 1875$ s, about 31 minutes: 6.25 times as long for a relative uncertainty 2.5 times as small.
```

```{solution} xr-u-background
:label: sol-u-background
(a) The sum is $57 + 203 = 260$. In squares, $\sqrt{\sqrt{57}^2 + \sqrt{203}^2} = \sqrt{57 + 203} = 16.1$. As one count, $\sqrt{260} = 16.1$. The two rules agree, as they must. (b) $400 - 100 = 300$ events come from the source. The two counts are independent and their uncertainties are 20 and 10, so the ± is $\sqrt{400 + 100} = 22.4$: the result is $300 \pm 22$. The number 300 was not counted. It is a difference of two counts, and both of them scatter.
```

```{solution} xr-u-five
:label: sol-u-five
$508.4 \times 3.8715/5 = %{rg.expected_poisson[5]:.1f}$. The record has 14.3 more. In units of $\sqrt{408} = 20.2$ this is a pull of $+0.7$, which is not unusual.
```

```{solution} xr-u-outside
:label: sol-u-outside
The limits lie 0.10 mm, that is $2\sigma$, from the centre. Outside them are $100 - 95.45 = 4.55\%$ of the parts, $500 \times 0.0455 = 22.8$. The number of rejects is a count and scatters by about $\sqrt{22.8} = 4.8$. About 23 ± 5 rejects are to be expected.
```

```{solution} xr-u-four
:label: sol-u-four
The mean is $3710/4 = 927.5$ km/s. The distances are $+2.5$, $-77.5$, $+22.5$ and $+52.5$; their squares add up to 9275, and $s = \sqrt{9275/3} = 55.6$ km/s. The standard error is $55.6/\sqrt4 = 27.8$ km/s. For the first four runs it is $137.4/\sqrt 4 = 68.7$ km/s. Then

$$
z = \frac{927.5 - 890.0}{\sqrt{27.8^2 + 68.7^2}} = \frac{37.5}{74.1} = +0.5 .
$$

The two agree. Note how different the two values of $s$ are, 137.4 and 55.6, although both come from the same apparatus: four values determine $s$ only roughly.
```

```{solution} xr-u-ball
:label: sol-u-ball
$V = \tfrac43\pi \times 1000 = 4188.8$ mm³. With $r = 10.1$ mm the volume is 4315.7 mm³, a change of $+126.9$; with $r = 9.9$ mm it is 4064.4 mm³, a change of $-124.4$. The slope is $\mathrm dV/\mathrm dr = 4\pi r^2 = 1256.6$ mm², and $1256.6 \times 0.1 = 125.7$ mm³. So $V = 4190 \pm 130$ mm³. In general

$$
\frac{\sigma_V}{V} = \frac{4\pi r^2\,\sigma_r}{\tfrac43 \pi r^3} = 3\,\frac{\sigma_r}{r} ,
$$

here 3% for a radius known to 1%.
```

```{solution} xr-u-day
:label: sol-u-day
The standard error of ten runs is $62.5/\sqrt{10} = 19.8$ km/s. The distance is $940.0 - 852.4 = 87.6$ km/s, and $z = %{days.z[5]:+.1f}$. If the days shared nothing but chance, a distance beyond 3 would occur in 3 cases of 1000. Runs of the same day have something in common that changes from day to day, in agreement with [](#sec-u-blocks). Of the 18 days of the record, {n}`days.beyond_3[0]:.0f` lie beyond 3.
```

```{solution} xr-u-higgs
:label: sol-u-higgs
The total is $\sqrt{0.21^2 + 0.11^2} = 0.24$ GeV. Four times the data halve the statistical part to 0.105 GeV, and the total becomes $\sqrt{0.105^2 + 0.11^2} = 0.15$ GeV. A hundred times the data give 0.021 GeV and a total of 0.112 GeV. From then on only better control of the systematic uncertainty helps.
```

```{solution} xr-u-never
:label: sol-u-never
Both terms on the right of $1/\sigma^2 = 1/\sigma_1^2 + 1/\sigma_2^2$ are positive, so $1/\sigma^2$ is larger than each of them, and $\sigma$ is smaller than both $\sigma_1$ and $\sigma_2$. If $\sigma_2 = 10\,\sigma_1$, then $1/\sigma^2 = 1.01/\sigma_1^2$ and $\sigma = 0.995\,\sigma_1$. The second result has a weight of 1% and improves the uncertainty by half a percent.
```

````{solution} xr-u-newcomb
:label: sol-u-newcomb
The same few lines serve both cases.

```python
times = np.genfromtxt("newcomb.csv", delimiter=",", names=True)["dat"]
print("smallest:", np.sort(times)[:3])
for label, t in (("all", times), ("positive", times[times > 0])):
    se = t.std(ddof=1) / np.sqrt(t.size)
    print(f"{label}: N = {t.size}, mean = {t.mean():.2f}, "
          f"s = {t.std(ddof=1):.2f}, +- {se:.2f}, "
          f"z = {(t.mean() - 33.02) / se:+.1f}")
```

```text
smallest: [-44.  -2.  16.]
all: N = 66, mean = 26.21, s = 10.75, +- 1.32, z = -5.1
positive: N = 64, mean = 27.75, s = 5.08, +- 0.64, z = -8.3
```

With all 66 values $z = %{newcomb.all[3]:.1f}$: the measurement disagrees with the modern value. Without the two negative values, $-44$ and $-2$, the standard error halves, and the disagreement *grows* to {n}`newcomb.positive[4]:.1f`. The mean moved closer to the modern value, but the ± shrank more. Leaving out values that look wrong has made the result look more precise without removing the offset.

A value may be dropped for a reason found outside the numbers, such as a note in the logbook. Lying far from the rest is a reason to look more closely, not a reason to drop it. Without such a note, report the result with all the values and mention the other one.
````
