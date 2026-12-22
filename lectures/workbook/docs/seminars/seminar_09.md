# Seminar 9 · SciPy

**Paired lecture:** 09 Fitting by Gradient Descent · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How fast has Vilnius warmed, with what ±, and does the tool change the answer?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 5 (gradient descent against `minimize`); its call is on the library card.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda (Python,
      NumPy, pandas, Matplotlib and SciPy: about 110 MB on a Mac and 250 MB
      on Windows, less when conda has them already) and for the data. Each
      pair needs one chat tool for section 3 and Part 3, the one they use.
    - **No file is handed out.** The scripts fetch their data from public
      addresses when they run, or the data are typed from this page:
        - the daily record of the Vilnius station since 1881,
          `LH000026730.csv` (6.1 MB, about 6 s, read by section 2 each time
          it runs): NOAA NCEI, GHCN-Daily, version 3.35 by its readme. No
          licence is named (a US government work; not CC0); NOAA asks for
          the citation Menne et al. 2012,
          [doi:10.7289/V5D21VHZ](https://doi.org/10.7289/V5D21VHZ), with
          the date of access; "In most cases, electronic downloads of the
          data are free.";
        - the distance and period of the eight planets, typed in section 6:
          NASA's planetary fact sheets, one page per planet
          (`https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html`
          and the same for the other seven), by Dr. David R. Williams,
          NSSDCA, NASA Goddard Space Flight Center; a US government work;
        - the confirmed exoplanets, Part 3 (479 kB): NASA Exoplanet
          Archive, Planetary Systems Composite Parameters,
          [doi:10.26133/NEA13](https://doi.org/10.26133/NEA13); no licence
          named; the archive asks for its acknowledgement ("This research
          has made use of the NASA Exoplanet Archive, which is operated by
          the California Institute of Technology, under contract with the
          National Aeronautics and Space Administration under the Exoplanet
          Exploration Program.") and the date of access;
        - the monthly CO₂ at Mauna Loa, section 11 (optional): NOAA Global
          Monitoring Laboratory; its header asks for "fair credit" and the
          citation of its makers.
    - **The numbers** on this page were printed on 21 December 2026 with
      Python 3.14.10, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1. Sections 2
      to 6 use the years up to 2024 and typed values, so they print the
      same on the day; the station file has ended on 24 August 2025 since
      then, and days added to it change only the first number of section 2. The exoplanet table grows every week: its counts and
      the last digit of its slopes move. SciPy's call counts in section 5
      may differ with another version.
    - **Before section 3:** open one chat tool that runs code and, if the
      room has one, one that only reads text.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell); the Python
      extension: [Setup, step 7](../setup.md#extensions).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and its list { #start }

<!-- 0:00 · 12 min -->

An environment is a folder with its own Python and its own packages; `analysis` is the course's, made again at the start of each seminar.

1. In VS Code, **View** > **Terminal**. Make the folder and go into it.

    ```text
    $ mkdir ~/fit-seminar
    $ cd ~/fit-seminar
    $ pwd
    /Users/smilte/fit-seminar
    ```

2. **File** > **Open Folder...** > `fit-seminar` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is empty.

3. Make `analysis` with Python and the five packages of today, from
   conda-forge. `--yes` answers conda's questions: an older `analysis` on
   this laptop is replaced. A few minutes.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 numpy=2.5 pandas=3.1 matplotlib-base=3.11 scipy=1.18 --yes
    ...
    #     $ conda activate analysis
    ```

    SciPy is today's library: fits, minimisers, statistics, built on
    NumPy. `matplotlib-base` is Matplotlib without a window library of
    several hundred MB. `conda: command not found`: install Miniforge as on
    the [Setup page, steps 2–4](../setup.md#shell), then open a new
    terminal.

4. Switch it on, and ask SciPy for its version.

    ```text
    $ conda activate analysis
    $ python -c "import scipy; print(scipy.__version__)"
    1.18.1
    ```

5. Write the environment into a file. Click `environment.yml` in the
   Explorer, delete its last line, `prefix: ...` (a folder on this laptop),
   save (`Ctrl+S`, macOS `Cmd+S`). The packages may stand in another order.

    ```text
    $ conda env export --from-history > environment.yml
    ```

    ```yaml title="environment.yml"
    name: analysis
    channels:
      - conda-forge
    dependencies:
      - python=3.14
      - numpy=2.5
      - pandas=3.1
      - matplotlib-base=3.11
      - scipy=1.18
    ```

6. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**). It is the log of what a chat tool did for you and how you
   checked it, one entry of four lines per result, which begin
   `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

7. Tell VS Code which Python to use: `Ctrl+Shift+P` (macOS `Cmd+Shift+P`),
   `Python: Select Interpreter`, pick the entry with `envs/analysis` in its
   path. The Status Bar shows `analysis`.

**Check:** `(analysis)` at the start of the prompt, `1.18.1` (the last digit may be higher), and `environment.yml` and `AI_USE.md` in the Explorer.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five complete scripts; the room watches or types along.
For each: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal. A script that draws opens a
window; close it and the prompt comes back. The figure is also saved as an
SVG file in the folder.

### 2. The yearly means of Vilnius and a line with `linregress` { #linregress }

<!-- 0:12 · 12 min -->

`scipy.stats.linregress(x, y)` returns the least-squares line and the ± of its slope, worked out from the scatter of the points about the line.

```python title="yearly.py"
import math
import pandas as pd
from scipy import stats

URL = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network"
       "-daily/access/LH000026730.csv")
days = pd.read_csv(URL, usecols=["DATE", "TAVG"], parse_dates=["DATE"])
temp = days["TAVG"] / 10                     # tenths of a degree -> °C
by_year = temp.groupby(days["DATE"].dt.year).agg(["count", "mean"])
print(len(days), "days; 1883:", by_year.loc[1883, "count"], "days, mean",
      round(by_year.loc[1883, "mean"], 2), "°C")
years = by_year[by_year["count"] >= 350]["mean"]    # 350 days or more
print(len(years), "years from", years.index[0], "to", years.index[-1])
ten = years.loc[2015:2024]
print("2015-2024:", ten.round(3).tolist())


def pm(value, error):
    """The value and its ±, the ± to two significant digits."""
    places = max(1 - math.floor(math.log10(error)), 0)
    return f"{value:+.{places}f} ± {error:.{places}f}"


r = stats.linregress(ten.index - 2015, ten)  # x: years since 2015
print("slope", pm(r.slope, r.stderr), "°C per year,",
      f"intercept {r.intercept:.3f} °C")
for start in [1881, 1961, 1991, 2015]:
    part = years.loc[start:2024]
    r = stats.linregress(part.index, part)
    print(f"from {start}, {len(part)} years:",
          pm(10 * r.slope, 10 * r.stderr), "°C per decade")
```

```text
$ python yearly.py
51041 days; 1883: 59 days, mean -5.63 °C
134 years from 1881 to 2024
2015-2024: [8.213, 7.273, 7.228, 7.922, 8.613, 8.698, 7.048, 7.547, 8.461, 9.323]
slope +0.105 ± 0.080 °C per year, intercept 7.559 °C
from 1881, 134 years: +0.054 ± 0.020 °C per decade
from 1961, 64 years: +0.393 ± 0.057 °C per decade
from 1991, 34 years: +0.55 ± 0.11 °C per decade
from 2015, 10 years: +1.05 ± 0.80 °C per decade
```

`TAVG` is the daily mean in tenths of a degree, and empty on a day without
one; `count` counts the days that have a value. `r.slope`, `r.intercept`
and `r.stderr` (the ± of the slope) are three fields of the result; `pm`
rounds the ± to two significant digits and the value to the same place.

**Notice:** 1883 has 59 days and a "mean" of −5.63 °C, January and February; the rule of 350 days keeps it out. From 2015 the slope is +1.05 ± 0.80 °C per decade, from 1961 +0.393 ± 0.057.

**Ask the room:** which of the four lines is the warming of Vilnius?

??? note "Answer"
    Each, for its years. From 2015 the slope is 1.05 ÷ 0.80 = 1.3 standard
    errors from zero: ten years of weather leave it open. From 1961 it is
    0.393 ÷ 0.057 = 6.9 standard errors from zero. From 1881 the slope is
    small because the early decades were not colder than the 1960s to
    1980s. A slope is reported with its first and last year and its ±.

---

### 3. The two prompts, run live, against section 2 { #machine-check }

<!-- 0:24 · 10 min -->

A chat tool's fit is checked against a fit whose years and ± are known: section 2's output.

1. Download the station file once, to attach it.

    ```text
    $ curl -O https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv
    ```

2. Open a new chat. Attach `LH000026730.csv` (or paste its address), then
   the question as a student types it, word for word:

    ```text
    Is Vilnius getting warmer? Fit the yearly means.
    ```

3. On the board, beside section 2's output: the machine's slope, its unit,
   its years (first, last, how many), its ±, and what kind of ± it is.

4. A second new chat, the same file, and the question as a specification:

    ```text
    The file is NOAA GHCN-Daily for Vilnius. TAVG is the daily mean in
    tenths of °C; a blank is a day not measured. Take the yearly mean of
    TAVG for every year with at least 350 values. Fit a straight line by
    least squares to 1991–2024. Give the slope in °C per decade with its
    standard error, the number of years, the first and last year and the
    scatter about the line. Show the code. Repeat from 1961 and from 2015.
    ```

5. The same five items on the board. Then each pair writes its check log
   into `AI_USE.md`, one entry of four lines for each prompt. For the first
   prompt and run 2 of the reference below, the entry reads:

    ```text
    - Tool: Claude, told to answer as a chat assistant that runs Python; the file given; 21 December 2026.
    - Predicted: the machine fits every year of the file and gives no ±.
    - Verified: section 2 from 1881, 134 years: +0.054 ± 0.020 °C per decade; the machine's +0.054, 134 years.
    - Validated: the years were the machine's choice, from 1991 section 2 has +0.55 ± 0.11; its ± 0.040 is a 95% interval, not one standard error.
    ```

The reference: the first prompt, run on 21 December 2026 in three new
sessions of Claude, told to answer as a chat assistant that runs Python;
run 3 a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code and answered "yes".

| Run | Years kept | Slope | Its ± |
|--|--|--|--|
| 1 | 136 (years with 330 days or more) | +0.05 °C per decade | ± 0.04, a 95% interval |
| 2 | 134 (every month with 20 days or more) | +0.054 °C per decade | ± 0.040, a 95% interval |
| 3 | 134 (350 days or more; a missing `TAVG` filled with (`TMAX` + `TMIN`) ÷ 2) | +0.54 °C per century | ± 0.20 per century, one standard error |

**Notice:** the three slopes are right for the years each machine chose, and each chose them without being asked; two gave a 95% interval where a ± is one standard error.

**Ask the room:** which of the two answers do you trust, and what would you check first?

??? note "Answer"
    The one you can redo: the specification names the years, the unit and
    the kind of ±, so section 2's output checks it line by line. Check the
    years first (first, last, how many), then the ±: a 95% interval is
    about twice one standard error (0.040 against 0.020).

---

### 4. A fit with error bars: `curve_fit`, the pulls, and χ² one ± away { #curve-fit }

<!-- 0:34 · 15 min -->

Before the code: the deck's slide "χ² of a Trial Line" (in For the Curious) on the projector. The room proposes two lines; write their χ² on the board.

`scipy.optimize.curve_fit` fits any function you write. Given each point's
± (`sigma`, and `absolute_sigma=True`), it returns the ± of each parameter.
Here every year gets σ<sub>i</sub> = 0.724 °C, the scatter of one year about
the line, √(S ÷ (N − 2)) = √(4.189 ÷ 8). The ten values are the means of
section 2, typed.

```python title="fit.py"
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

y = np.array([8.213, 7.273, 7.228, 7.922, 8.613,
              8.698, 7.048, 7.547, 8.461, 9.323])  # 2015 to 2024, °C
x = np.arange(10)                                  # years since 2015


def line(x, a, b):
    return a * x + b


(a, b), _ = curve_fit(line, x, y)        # the best line, no ± yet
sigma = np.full(10, np.sqrt(sum((y - line(x, a, b)) ** 2) / (10 - 2)))
(a, b), cov = curve_fit(line, x, y, sigma=sigma, absolute_sigma=True)
err_a, err_b = np.sqrt(np.diag(cov))     # the ± of a and of b
pulls = (y - line(x, a, b)) / sigma
print(f"sigma_i = {sigma[0]:.3f} °C, a = {a:.3f} ± {err_a:.3f} °C per year,",
      f"b = {b:.2f} ± {err_b:.2f} °C")
print("pulls:", pulls.round(2), f"chi2: {sum(pulls ** 2):.2f}")
print("correlation of a and b:", round(cov[0, 1] / (err_a * err_b), 2))
(b_new,), _ = curve_fit(lambda x, b: line(x, a + err_a, b), x, y)
for b_try in [b_new, b]:                 # b refitted, then b held
    chi2 = sum(((y - line(x, a + err_a, b_try)) / sigma) ** 2)
    print(f"a = {a + err_a:.4f}, b = {b_try:.3f}: chi2 = {chi2:.2f}")

fig, (top, bottom) = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1],
                                  layout="constrained")
top.errorbar(x + 2015, y, yerr=sigma, fmt="o", capsize=3)
top.plot(x + 2015, line(x, a, b))
top.set_ylabel("Yearly mean (°C)")
bottom.plot(x + 2015, pulls, "o")
bottom.axhline(0, color="grey")
bottom.set_ylabel("Pull")
bottom.set_xlabel("Year")
fig.savefig("fit.svg")
plt.show()
```

```text
$ python fit.py
sigma_i = 0.724 °C, a = 0.105 ± 0.080 °C per year, b = 7.56 ± 0.43 °C
pulls: [ 0.9  -0.54 -0.75  0.07  0.87  0.85 -1.58 -1.03  0.08  1.13] chi2: 8.00
correlation of a and b: -0.84
a = 0.1849, b = 7.201: chi2 = 9.00
a = 0.1849, b = 7.559: chi2 = 11.45
```

`cov` is a 2 × 2 table: its diagonal holds the squares of the two ±, the
other two cells how a and b move together. `lambda x, b: ...` is a function
without a name, written in one line: here the line with its slope fixed at
a + err_a, so that only b is fitted. A pull is a miss counted in
error bars, (y − line) ÷ σ<sub>i</sub>; χ² is the sum of the squared pulls.

The figure (`fit.svg`): the ten years with their error bars and the line
in the upper panel, the ten pulls under it, between −1.58 (2021) and
+1.13 (2024).

![The figure fit.svg as the code draws it](img/s10_scipy/fit.svg)

**Notice:** χ² is 8.00 at the best line, against the board's two lines. Moved one ± up, a = 0.1849, with b refitted: 9.00. With b held at 7.559: 11.45.

**Ask the room:** why does χ² rise more when b is held?

??? note "Answer"
    b is the line in 2015. Held there, a steeper line pivots about 2015
    and misses the later years more. Refitted, b drops from 7.559 to 7.201
    and the line pivots near the middle of the years: slope and intercept
    move together, the correlation −0.84. The ± of a is the step that
    raises χ² by 1 with b following.

---

### 5. Gradient descent against `minimize` { #minimize }

<!-- 0:49 · 8 min -->

The loop steps against the gradient with one fixed step size η; `scipy.optimize.minimize` finds the lowest point of the same S on its own.

```python title="descent.py"
import numpy as np
from scipy.optimize import minimize

y = np.array([8.213, 7.273, 7.228, 7.922, 8.613,
              8.698, 7.048, 7.547, 8.461, 9.323])  # 2015 to 2024, °C
x = np.arange(10)                                  # years since 2015


def S(p):                                # the sum of squared misses
    a, b = p
    return sum((y - (a * x + b)) ** 2)


best = minimize(S, [0.0, 8.0])           # the library, from (0, 8)
print(f"minimize: {best.nit} iterations, {best.nfev} calls of S,",
      f"a = {best.x[0]:.4f}, b = {best.x[1]:.3f}, S = {best.fun:.3f}")

a, b, eta, steps = 0.0, 8.0, 0.003, 0    # the walk, from (0, 8)
while abs(a - best.x[0]) > 0.0005 or abs(b - best.x[1]) > 0.005:
    d = y - (a * x + b)                  # the ten misses
    a, b = a + eta * 2 * sum(d * x), b + eta * 2 * sum(d)   # one step down
    steps += 1
print(f"descent: {steps} steps, a = {a:.4f}, b = {b:.3f}, S = {S((a, b)):.3f}")
```

```text
$ python descent.py
minimize: 3 iterations, 15 calls of S, a = 0.1052, b = 7.559, S = 4.189
descent: 291 steps, a = 0.1047, b = 7.562, S = 4.189
```

The loop stops when a is within 0.0005 and b within 0.005 of the line
`minimize` found. `best.nfev` counts the calls of S.

**Notice:** the walk takes 291 steps, each with two sums over the ten years; `minimize` takes 15 calls of S and finds the same line.

**Ask the room:** what does the library use that the loop does not?

??? note "Answer"
    How the gradient changes. From the values of S at nearby points it
    estimates the gradient and, step by step, the shape of the valley:
    steep across, flat along. So it takes a step of the right length in
    each direction. The loop has one η for both, and η must be small for
    the steep direction (below 2 ÷ 584.35 = 0.0034), so it crawls along
    the flat one. `minimize`'s method here is BFGS; the 15 calls include
    those it spends on estimating the gradient.

---

### 6. Eight planets: a power law fitted in days and as a line on the logs { #planets }

<!-- 0:57 · 10 min -->

A fit counts the misses in the units it is given: days, or, on the logs, ratios.

The semimajor axis (the mean distance from the Sun) and the sidereal
period (a full turn against the stars) of each planet, from NASA's
per-planet fact sheets (`https://nssdc.gsfc.nasa.gov/planetary/factsheet/`,
then `mercuryfact.html`, `venusfact.html` and so on), read on 17 December
2026, typed:

| Planet | Semimajor axis (10⁶ km) | Sidereal period (days) |
|--|--|--|
| Mercury | 57.909 | 87.969 |
| Venus | 108.210 | 224.701 |
| Earth | 149.598 | 365.256 |
| Mars | 227.956 | 686.980 |
| Jupiter | 778.479 | 4 332.589 |
| Saturn | 1432.041 | 10 755.699 |
| Uranus | 2867.043 | 30 685.400 |
| Neptune | 4514.953 | 60 189.018 |

```python title="planets.py"
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from scipy.optimize import curve_fit

# Semimajor axis (10⁶ km) and sidereal period (days), NASA's fact sheets
names = ["Mercury", "Venus", "Earth", "Mars",
         "Jupiter", "Saturn", "Uranus", "Neptune"]
d = np.array([57.909, 108.210, 149.598, 227.956,
              778.479, 1432.041, 2867.043, 4514.953])
T = np.array([87.969, 224.701, 365.256, 686.980,
              4332.589, 10755.699, 30685.400, 60189.018])

r = stats.linregress(np.log10(d), np.log10(T))      # a line on the logs
print(f"on the logs: k = {r.slope:.5f} ± {r.stderr:.5f}")


def power(d, c, k):
    return c * d ** k


(c, k), cov = curve_fit(power, d, T, p0=(1, 1.5))   # T = c d^k, in days
print(f"directly:    k = {k:.4f} ± {np.sqrt(cov[1, 1]):.4f}, c = {c:.3f}")
for name, miss in zip(names, T - power(d, c, k)):
    print(f"{name:8} {miss:+7.1f} days")

fig, ax = plt.subplots(figsize=(7, 4.5), layout="constrained")
ax.loglog(d, T, "o")
ax.loglog(d, 10 ** r.intercept * d ** r.slope, label="Line on the logs")
ax.loglog(d, power(d, c, k), "--", label="Power law fitted in days")
ax.set_xlabel("Semimajor axis (10⁶ km)")
ax.set_ylabel("Sidereal period (days)")
ax.legend(frameon=False)
fig.savefig("planets.svg")
plt.show()
```

```text
$ python planets.py
on the logs: k = 1.49902 ± 0.00060
directly:    k = 1.4926 ± 0.0034, c = 0.211
Mercury     -2.4 days
Venus       -5.1 days
Earth       -7.3 days
Mars       -11.6 days
Jupiter    -36.0 days
Saturn     -94.4 days
Uranus    +107.5 days
Neptune    -34.7 days
```

`p0` is the start of the search for c and k. `ax.loglog` draws both axes
logarithmic: each mark ten times the one below.

The figure (`planets.svg`): the eight planets on one straight row from
Mercury to Neptune, both fitted lines through them, one on top of the other.

![The figure planets.svg as the code draws it](img/s10_scipy/planets.svg)

**Notice:** in days the fit follows the outer planets: Mercury is missed by 2.4 days, Uranus by 107.5. The fit in days gives k = 1.4926 ± 0.0034 from any of six starts between `p0=(1e-6, 1)` and `(1000, 0.1)`; the line on the logs gives 1.49902 ± 0.00060.

**Ask the room:** Kepler's third law says 1.5. Which of the two do you report, and why do they differ?

??? note "Answer"
    The line on the logs. Each period is known to about the same fraction
    of itself, so the misses that count are ratios, and on the logs a 1%
    miss counts the same for Mercury and for Neptune. In days, Uranus's
    miss of 107.5 days is longer than Mercury's whole period, and the fit
    bends to the outer planets. On the logs k is (1.5 − 1.49902) ÷ 0.00060 = 1.6
    standard errors from 1.5. NASA's summary table on the same site gives
    1.49781 ± 0.00074, 3.0 standard errors away: for the four outer planets
    it prints the tropical periods (a turn measured against the slowly
    moving equinox), not the sidereal ones.

---

### 7. Library card { #card }

<!-- 1:07 · read during Part 3 -->

Every call of the examples and of the solution below, one line each.

| Call | What it does |
|--|--|
| `pd.read_csv(URL, usecols=["DATE", "TAVG"], parse_dates=["DATE"])` | two columns of a CSV file at an address, the date read as a date |
| `values.groupby(dates.dt.year).agg(["count", "mean"])` | per year: how many values, and their mean |
| `table.dropna(subset=["a", "b"])` | the rows that have both a and b |
| `r = stats.linregress(x, y)` | the least-squares line: `r.slope`, `r.intercept`, `r.stderr` (the ± of the slope) |
| `curve_fit(f, x, y, p0=(1, 1.5))` | the parameters of `f(x, ...)` with the least squared misses, searched from `p0` |
| `curve_fit(f, x, y, sigma=s, absolute_sigma=True)` | the same, each point with its ± `s`; returns the parameters and their table `cov` |
| `np.sqrt(np.diag(cov))` | the ± of each parameter |
| `lambda x, b: line(x, a + err_a, b)` | a function without a name in one line: its arguments before the colon, its result after it |
| `cov[0, 1] / (err_a * err_b)` | the correlation of the first two parameters, from −1 to +1 |
| `best = minimize(S, [0.0, 8.0])` | the lowest point of `S` from a start: `best.x`, `best.fun`, `best.nit`, `best.nfev` |
| `np.log10(x)`, `np.cbrt(x)` | the logarithm to base 10, the cube root, of every element |
| `ax.errorbar(x, y, yerr=s, fmt="o", capsize=3)` | points with error bars of ± `s` |
| `ax.loglog(x, y, "o")` | points on two logarithmic axes |
| `plt.subplots(2, 1, sharex=True, height_ratios=[3, 1])` | a large panel over a small one, one x-axis: the fit and its pulls |

---

## Part 3 · The problem { #part-3 }

### 8. Do the periods of exoplanets grow as their distance to the power 1.5? { #problem }

<!-- 1:07 · 35 min -->

NASA's Exoplanet Archive lists every confirmed planet around another star;
its composite table holds one row per planet, each value taken from a
published paper. The query below asks for six columns: the planet and its
star, the period `pl_orbper` in days, the semimajor axis `pl_orbsmax` in
au (the Earth's distance from the Sun is 1 au), the host's mass `st_mass`
in solar masses, and how it was found. A blank is a value not known.

```text
https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_name,hostname,pl_orbper,pl_orbsmax,st_mass,discoverymethod+from+pscomppars&format=csv
```

Source: NASA Exoplanet Archive, Planetary Systems Composite Parameters,
doi:10.26133/NEA13, 479 kB and 6488 planets on 21 December 2026; no
licence named, the archive's acknowledgement asked (under "Before the
session").

Work in pairs, with any tools, an LLM too: the work is the idea and the checks, not the typing.

1. **Predict** (5 min), on paper, before any code: the slope on
   logarithmic axes; how many of the rows have both values; whether its ±
   will be larger or smaller than for the eight planets, and why.
2. **Solve** (15 min). A line on the logs with the ± of its slope, for
   all planets and for the planets of hosts between 0.9 and 1.1 solar
   masses; one figure with the pulls under it.
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
        - The rows used: how many, and why the others were left out.
        - One planet by hand: 51 Peg b, 0.052 au from a star of 1.07 solar
          masses. Kepler's law in the Earth's units gives 365.256 ×
          0.052<sup>1.5</sup> ÷ √1.07 days; set it against the table's
          period.
    - **Validate**, the specification against the question:
        - The slope against Kepler's 1.5, in standard errors: do the
          planets chosen and the model suit the law?
        - The largest pull: look the planet up at its source (its page on
          the archive names the paper of each value). Do not delete it.
        - The result against your prediction; where they differ, which was
          wrong, and why.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (5 min). The script (it fits both slopes and draws the
   figure with the pulls), `environment.yml`, one result line (both slopes
   with their ±), and the check log in `AI_USE.md`.

??? tip "Hint 1: the blanks"
    358 rows have no period and 506 no distance. `pd.read_csv(URL)` reads
    a blank as `NaN`; `table.dropna(subset=["pl_orbper", "pl_orbsmax"])`
    keeps the rows with both.

??? tip "Hint 2: the logs and the pulls"
    `np.log10` of both columns, then `stats.linregress(log_distance,
    log_period)`: its slope is k. With σ<sub>i</sub> = √(S ÷ (N − 2)) on
    the logs, a pull is a miss on the logs ÷ σ<sub>i</sub>.
    `pulls.abs().idxmax()` gives the row of the largest.

??? tip "Hint 3: the host's mass"
    Kepler's law with the star's mass M: the period squared grows as the
    distance cubed ÷ M. A planet of a light star takes longer at the same
    distance. Select the hosts of 0.9 to 1.1 solar masses, or divide each
    distance by ∛M before taking its log.

??? note "One solution"
    ```python title="exoplanets.py"
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from scipy import stats

    URL = ("https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+"
           "pl_name,hostname,pl_orbper,pl_orbsmax,st_mass,discoverymethod+"
           "from+pscomppars&format=csv")
    planets = pd.read_csv(URL)
    blank = planets[["pl_orbper", "pl_orbsmax"]].isna().sum().tolist()
    print(len(planets), "planets; blank period, distance:", blank)
    both = planets.dropna(subset=["pl_orbper", "pl_orbsmax"])
    logd, logT = np.log10(both["pl_orbsmax"]), np.log10(both["pl_orbper"])
    r = stats.linregress(logd, logT)
    print(f"all {len(both)}: slope {r.slope:.4f} ± {r.stderr:.4f},",
          f"{(1.5 - r.slope) / r.stderr:.0f} standard errors from 1.5")

    sun_like = both[(both["st_mass"] > 0.9) & (both["st_mass"] < 1.1)]
    r_sun = stats.linregress(np.log10(sun_like["pl_orbsmax"]),
                             np.log10(sun_like["pl_orbper"]))
    print(f"hosts of 0.9 to 1.1 solar masses, {len(sun_like)}:",
          f"slope {r_sun.slope:.4f} ± {r_sun.stderr:.4f}")

    known = both.dropna(subset=["st_mass"])
    scaled = known["pl_orbsmax"] / np.cbrt(known["st_mass"])  # distance ÷ ∛mass
    r_m = stats.linregress(np.log10(scaled), np.log10(known["pl_orbper"]))
    print(f"distance ÷ ∛(host mass), {len(known)}:",
          f"slope {r_m.slope:.4f} ± {r_m.stderr:.4f}")

    misses = logT - (r.intercept + r.slope * logd)
    sigma = np.sqrt((misses ** 2).sum() / (len(both) - 2))  # σ_i, in the logs
    pulls = misses / sigma
    worst = pulls.abs().idxmax()
    print("largest pull:", both.loc[worst, "pl_name"], round(pulls[worst], 1),
          both.loc[worst, ["pl_orbper", "pl_orbsmax"]].tolist())

    fig, (top, bottom) = plt.subplots(2, 1, sharex=True, height_ratios=[3, 1],
                                      figsize=(8, 6), layout="constrained")
    top.plot(logd, logT, ".", markersize=2, alpha=0.4)
    grid = np.linspace(logd.min(), logd.max(), 2)
    top.plot(grid, r.intercept + r.slope * grid, color="C3",
             label=f"slope {r.slope:.4f} ± {r.stderr:.4f}")
    top.set_ylabel("log₁₀ period (days)")
    top.legend(frameon=False)
    bottom.plot(logd, pulls, ".", markersize=2, alpha=0.4)
    bottom.axhline(0, color="grey")
    bottom.set_ylabel("Pull")
    bottom.set_xlabel("log₁₀ distance (au)")
    fig.savefig("exoplanets.svg")
    plt.show()
    ```

    ```text
    $ python exoplanets.py
    6488 planets; blank period, distance: [358, 506]
    all 5631: slope 1.4654 ± 0.0021, 16 standard errors from 1.5
    hosts of 0.9 to 1.1 solar masses, 1901: slope 1.4942 ± 0.0028
    distance ÷ ∛(host mass), 5631: slope 1.4970 ± 0.0011
    largest pull: Gaia-14 AB b 27.4 [1344.0, 0.0336]
    ```

    The figure (`exoplanets.svg`): 5631 points along one line on the logs,
    from 0.0044 au and 0.09 day to 7506 au; under it the pulls, 98% of them
    between −3 and +3, the largest +27.4.

    By hand, 51 Peg b: 0.052<sup>1.5</sup> = 0.01186; × 365.256 = 4.331; ÷ √1.07
    = 4.19 days, against 4.23 days in the table.

    The largest pull, Gaia-14 AB b: 1344 days at 0.0336 au, both from one
    paper (Gaia Collaboration et al. 2026). Kepler's law puts a 1344-day
    orbit around a star of 0.987 solar masses at about 2.4 au: one of the
    two values is not the orbit's. The row stays; the question goes to the
    paper.

    All 5631 planets give 1.4654 ± 0.0021, (1.5 − 1.4654) ÷ 0.0021 = 16
    standard errors below 1.5. The planets of hosts of 0.9 to 1.1 solar
    masses give 1.4942 ± 0.0028; with each distance divided by ∛M, all
    5631 give 1.4970 ± 0.0011, 2.7 standard errors from 1.5. The closest
    planets circle light stars more often (median 0.79 solar masses inside
    0.03 au, 1.09 between 1 and 10 au), and that tilts the line of all
    planets.

**With your own project data:** a quantity that may grow as a power of another. Fit a line on the logs with the ± of its slope, draw the pulls, look up the largest one.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' fits { #discuss }

<!-- 1:42 · 8 min -->

Two or three pairs show their figure and their result line.

**Ask the room:** some pairs got 1.47, others 1.49. What differed?

??? note "Answer"
    The planets in the fit. All 5631 give 1.4654 ± 0.0021; the 1901 of
    hosts of 0.9 to 1.1 solar masses give 1.4942 ± 0.0028. A selection
    is part of the answer: the result line names it.

**Ask the room:** 1.4654 ± 0.0021 has the smallest ±. Is it the best answer?

??? note "Answer"
    No. The ± says how well 5631 points pin the line, and it shrinks as
    the table grows. It does not cover a model that leaves out the star's
    mass: dividing by ∛M moves the slope by 0.032, fifteen times the ±.

**Ask the room:** what did a chat tool's version leave out?

??? note "Answer"
    The pairs' logs answer. Look for rows dropped without a count, a fit
    in days rather than on the logs, the largest pull deleted, a slope
    without its ±, or a 95% interval given as the ±.

A fitted number is reported with its ±, its selection and its model; the ± covers only the scatter.

---

### 10. Your project: one fit { #project }

<!-- 1:50 · 10 min -->

One fit on your own project data, begun now and committed. Its script stands
in the project's folder and runs there, in today's `analysis`. Under
`dependencies:` in the project's `environment.yml`, one line, `- scipy=1.18`
(no such file yet: `cp ~/fit-seminar/environment.yml .` in the project's
folder). In the project's `README.md`, five lines:

1. The model: what is fitted to what (a line, a power law, a constant).
2. σ<sub>i</sub>: the ± of one point, and where it comes from (the scatter
   about the model, a count, the instrument).
3. The parameter with its ±, the ± to two significant digits.
4. The figure with the misses or the pulls under it, its file name.
5. The selection: the first and last year, the rows left out, and why.

Without data for a fit yet: the same five lines for the fit you plan.

Commit the script, `environment.yml` and `README.md`; the figure is made
again by the script.

---

## Optional, if the room is fast { #optional }

### 11. CO₂ at Mauna Loa: a line against a curve { #co2 }

<!-- — · 10 min -->

NOAA Global Monitoring Laboratory's monthly CO₂ at Mauna Loa since March
1958, its makers credited as its header asks:
`https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv`. The misses of
a line show whether a line is the model.

```python title="co2.py"
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

URL = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv"
months = pd.read_csv(URL, comment="#")
by_year = months.groupby("year")["average"].agg(["count", "mean"])
ppm = by_year[by_year["count"] == 12]["mean"]     # full years only
x = ppm.index - 1959                              # years since 1959
print(len(ppm), "full years,", ppm.index[0], "to", ppm.index[-1])

fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
for degree, name in [(1, "line"), (2, "parabola")]:
    p = np.polyfit(x, ppm, degree)
    misses = ppm - np.polyval(p, x)
    scatter = np.sqrt((misses ** 2).sum() / (len(ppm) - degree - 1))
    signs = "".join("+" if m > 0 else "-" for m in misses)
    rise = np.polyval(np.polyder(p), [0, 66])    # ppm per year, 1959 and 2025
    print(f"{name}: scatter {scatter:.2f} ppm,",
          f"rise {rise.round(2)} ppm per year")
    print("  signs of the misses:", signs)
    ax.plot(ppm.index, misses, "o-", markersize=3, label=name)
ax.axhline(0, color="grey")
ax.set_xlabel("Year")
ax.set_ylabel("Miss (ppm)")
ax.legend(frameon=False)
fig.savefig("co2.svg")
plt.show()
```

```text
$ python co2.py
67 full years, 1959 to 2025
line: scatter 4.62 ppm, rise [1.67 1.67] ppm per year
  signs of the misses: +++++++++++++-+---------------------------------------+++++++++++++
parabola: scatter 0.76 ppm, rise [0.79 2.56] ppm per year
  signs of the misses: ++++----------+-----++++++++++++++-----+-----------------++-+++++++
```

`np.polyfit(x, y, 2)` fits a parabola; `np.polyder(p)` is its slope, so
`rise` is the yearly rise in 1959 and in 2025.

![The line and the parabola through the yearly means of CO₂, with the misses of each](img/s10_scipy/co2.svg)

**Notice:** the line misses the first 13 years above, 40 of the next 41 below, the last 13 above: a pattern, not scatter. The parabola's scatter is 0.76 ppm against the line's 4.62.

**Ask the room:** the line's slope comes with a small ±. Does that make 1.67 ppm per year right?

??? note "Answer"
    No. A ± from the scatter assumes the misses are random about the
    model. Runs of 13 and 40 misses of one sign say the model is wrong:
    the yearly rise grew from 0.79 to 2.56 ppm.

### 12. 1000 simulated decades { #toys }

<!-- — · 5 min -->

At CERN a fit's ± is checked on simulated samples with a known answer (toys): draw ten values about the fitted line, fit them, repeat.

```python title="toys.py"
import numpy as np
from scipy import stats

x = np.arange(10)                        # 2015 to 2024 as 0 to 9
a, b, sigma = 0.1052, 7.559, 0.724       # the fitted line and σ_i
rng = np.random.default_rng(2027)        # seeded: the same draws every run
slopes = []
errors = []
for toy in range(1000):
    y = a * x + b + rng.normal(0, sigma, size=10)   # one simulated decade
    r = stats.linregress(x, y)
    slopes.append(10 * r.slope)          # °C per decade
    errors.append(10 * r.stderr)
slopes = np.array(slopes)
print(f"1000 slopes: mean {slopes.mean():+.2f},",
      f"scatter {slopes.std(ddof=1):.2f} °C per decade")
inside = np.abs(slopes - 10 * a) < np.array(errors)
print(inside.sum(), f"of 1000 lie within their own ± of {10 * a:.2f}")
```

```text
$ python toys.py
1000 slopes: mean +1.04, scatter 0.81 °C per decade
629 of 1000 lie within their own ± of 1.05
```

`default_rng(2027)` is a seeded generator: the same 1000 decades on every
laptop. `rng.normal(0, sigma, size=10)` draws ten values from a Gaussian
of width σ<sub>i</sub>.

**Notice:** the 1000 slopes scatter by 0.81 °C per decade; `linregress` gives the ten real years ± 0.80. 629 of 1000 lie within one of their own ± of the true 1.05: fewer than 68%, because with ten points each ± is itself an estimate (Student's t).

---

## Aims practised

- ♻️ **Reproducibility:** each number comes from one script that fetches
  its data from a public address or types it; `environment.yml` lists the
  packages with their versions; a result line names its selection.
- 🔧 **Tool-agnosticism:** the same slope by hand, by `linregress`, by
  `curve_fit`, by a loop and by `minimize`; a chat tool's slope is checked
  against them.
- ⚙️ **Automation:** run `exoplanets.py` again and the fit follows the
  archive's newest table, with the same checks.
