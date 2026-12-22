# Seminar 6 · Visualisation

**Paired lecture:** 06 Data Visualisation · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Which bin width and which chart tell a visitor how long to wait for the next eruption of Old Faithful?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 6 (the countries on a log axis); its calls are on the library card.

??? info "Before the session"
    - **Room:** VS Code and Miniforge on every laptop (the
      [Setup](../setup.md) page, steps 1–4); internet for conda (on a Linux
      laptop on 21 December 2026: Python alone 51 MB, with Matplotlib and
      what it needs 126 MB) and for the three data files. Each pair needs
      one chat tool for Part 3, the one they use; the lecturer needs one
      that runs Python for section 3.
    - **No file is handed out.** The data come from three public addresses:
        - the daily weather of Vilnius since 1881, `LH000026730.csv`
          (6.1 MB),
          `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv`:
          NOAA National Centers for Environmental Information, GHCN-Daily.
          A US government work: no licence named; not CC0. Cite Menne et
          al. (2012), doi:10.7289/V5D21VHZ, with the access date; NOAA: "In
          most cases, electronic downloads of the data are free."
        - income, life expectancy and population of 142 countries,
          `https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv`:
          Data: Gapminder Foundation, gapminder.org, CC BY 4.0. Excerpt: the
          R package `gapminder` by Jennifer Bryan (CC0), as a CSV file from
          Rdatasets.
        - 272 eruptions of the Old Faithful geyser,
          `https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv`:
          W. Härdle, *Smoothing Techniques* (1991), the data set `faithful`
          of R's package `datasets`, which is part of R (R Core Team, GPL 2
          or later); Rdatasets' page names no separate licence.
    - **The numbers** on this page were printed on 21 December 2026 with
      Python 3.14 and Matplotlib 3.11.2 from conda-forge, on the Vilnius
      file of that day (6 119 696 bytes, 51 041 rows, the last day
      24 August 2025). The file grows: a later copy gives larger counts.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      Miniforge: [Setup, steps 2–4](../setup.md#git-python).

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and its file { #start }

<!-- 0:00 · 8 min -->

Today's library is Matplotlib, which draws figures; `analysis` is the course's environment, made anew in each seminar.

1. Make the folder with two folders in it, `data` for what is fetched and
   `results` for what the scripts make, and go into it; then **File** >
   **Open Folder...** > `figures-s06` > **Open**, and **View** >
   **Terminal**.

    ```text
    $ mkdir -p ~/figures-s06/data ~/figures-s06/results
    $ cd ~/figures-s06
    ```

2. Make `analysis` with Python and Matplotlib, from conda-forge, and switch
   it on. `--yes` answers conda's questions: an older `analysis` is
   replaced. `matplotlib-base` is Matplotlib without a window library: the
   figures go into files.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 matplotlib-base --yes
    ...
    $ conda activate analysis
    $ python --version
    Python 3.14.11
    $ python -c "import matplotlib; print(matplotlib.__version__)"
    3.11.2
    ```

3. Write the environment into a file; delete its last line, `prefix: ...`,
   and save.

    ```text
    $ conda env export --from-history > environment.yml
    ```

    ```yaml title="environment.yml"
    name: analysis
    channels:
      - conda-forge
    dependencies:
      - matplotlib-base
      - python=3.14
    ```

4. Make an empty file `AI_USE.md`: the log of what a chat tool did for you
   and how you checked it, one entry of four lines per result, which
   begin `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

**Check:** `(analysis)` at the start of the prompt, and a Matplotlib version printed (`3.11.2` or higher).

### 2. The Vilnius record, fetched once { #fetch }

<!-- 0:08 · 4 min -->

A module that downloads the file into `data/` the first time and gives every script its rows, each a dict keyed by the header.

```python title="fetch.py"
# fetch.py: the Vilnius record, fetched once into data/, read into rows
import csv
import os
import urllib.request

URL = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network"
       "-daily/access/LH000026730.csv")
PATH = "data/LH000026730.csv"
if not os.path.exists(PATH):
    urllib.request.urlretrieve(URL, PATH)

rows = list(csv.DictReader(open(PATH)))
print(len(rows), "rows,", rows[0]["DATE"], "to", rows[-1]["DATE"])
```

```text
$ python fetch.py
51041 rows, 1881-01-01 to 2025-08-24
```

One row per day. The columns used today: `DATE`; `TMAX`, the day's
highest temperature in tenths of °C, right-aligned with spaces (`"  354"`
is 35.4 °C), empty when it was not measured; `TMAX_ATTRIBUTES`, three
flags separated by commas, where a letter in the second one means the
value failed a quality check.

**Check:** 51 041 rows or more (the file grows), and `LH000026730.csv` in `data/`.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs four examples; the room watches or types along. Each
script sits beside `fetch.py` and saves its figure into `results/`;
`open results/hist.svg` (macOS) or `start results/hist.svg` (Git Bash)
shows it in the browser.

### 3. The machine's histogram, then bins of 1 °C { #hist }

<!-- 0:12 · 10 min -->

First the machine: the lecturer attaches `data/LH000026730.csv` to a chat tool that runs Python and types "Plot the distribution of the daily maximum temperature."; its code runs in the chat as it comes. Then three checks on its answer, each one number:

| Check | In the file |
|--|--|
| The range: the lowest and the highest value it drew | −27.0 to 198.0 °C on all 42 719 values; −27.0 to 35.4 °C without the flagged ones |
| The flag column: did it read `TMAX_ATTRIBUTES`? | 280 values carry a letter; two of them `X`, 168.0 and 198.0 °C |
| The bin width against the file's step, 0.1 °C | ten default bins on all values are 22.5 °C wide: 3078, 26 856, 12 783, 0, 0, 0, 0, 0, 1, 1 days |

On 21 December 2026, in three new sessions of Claude, told to answer as a
chat assistant that runs Python, the file given
([how the runs were made](../checks.md#runs)), every run divided by 10; one dropped only the two
values flagged `X` and drew bins of 2 °C on 42 717 values; another dropped
all 280 flagged values and drew bins of 1 °C on 42 439. Then the same by
hand, every choice in the code. `[f(row) for row in rows if test]` builds a
list in one line: the loop, the `if` and the append of a `for` loop.

```python title="hist.py"
import matplotlib.pyplot as plt
from fetch import rows

measured = [row for row in rows if row["TMAX"].strip()]   # empty: not measured
values = [int(row["TMAX"]) / 10 for row in measured]      # tenths of °C
print(len(values), "values, from", min(values), "to", max(values), "°C")

good = [int(row["TMAX"]) / 10 for row in measured
        if row["TMAX_ATTRIBUTES"].split(",")[1] == ""]    # no quality flag
print(len(good), "without a flag, from", min(good), "to", max(good), "°C")

fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
counts, edges, bars = ax.hist(good, bins=range(-27, 37))  # bins of 1 °C
print("1 to 2 °C:", int(counts[28]), "days; 20 to 21 °C:", int(counts[47]), "days")
ax.set_xlabel("Daily maximum temperature (°C), bins of 1 °C")
ax.set_ylabel("Days")
fig.savefig("results/hist.svg")
fig.savefig("results/hist.png")
```

```text
$ python hist.py
51041 rows, 1881-01-01 to 2025-08-24
42719 values, from -27.0 to 198.0 °C
42439 without a flag, from -27.0 to 35.4 °C
1 to 2 °C: 2016 days; 20 to 21 °C: 1490 days
```

![The daily maximum temperature of Vilnius, 42 439 days from 1900 to 2025 without a quality flag, in 63 bins of 1 °C from −27 to 36 °C: two peaks, 2016 days at 1 to 2 °C and 1490 at 20 to 21 °C, a dip of about 1000 days between 6 and 13 °C, a long tail down to −27 °C](img/s07/hist.svg)

`bins=range(-27, 37)` gives the edges −27, −26, …, 36: 63 bins of 1 °C,
ten steps of the file each; a value on an edge counts in the bin on its
right. `fig.savefig` picks the format from the name: the SVG is drawn in
lines, the PNG in pixels.

**Notice:** two peaks, 2016 days at 1–2 °C and 1490 at 20–21 °C, with a dip between; the machine's ten default bins hid both.

**Ask the room:** which days fill each peak?

??? note "Answer"
    Of the 2016 days at 1–2 °C, 1889 (94%) are from November to March: a
    winter day near freezing. Of the 1490 days at 20–21 °C, 1369 (92%) are
    from May to September. Two kinds of day, and few between them; the mean
    of all 42 439, 10.4 °C, falls in the dip.

### 4. 1500 days with error bars, against the whole record { #sample }

<!-- 0:22 · 10 min -->

A count n from a random sample moves from one sample to the next by about √n: the error bar of a count. The expected count of a bin is its share of the whole record × 1500.

```python title="sample.py"
import math
import random
import matplotlib.pyplot as plt
from fetch import rows

good = [int(row["TMAX"]) / 10 for row in rows if row["TMAX"].strip()
        and row["TMAX_ATTRIBUTES"].split(",")[1] == ""]
random.seed(7)                            # the same 1500 days on every run
days = random.sample(good, 1500)

def tally(values):                        # 63 bins of 1 °C, from −27 to 36 °C
    counts = [0] * 63
    for value in values:
        counts[math.floor(value) + 27] += 1
    return counts

counts = tally(days)
expected = [n / len(good) * 1500 for n in tally(good)]
print("1 to 2 °C:", counts[28], "±", round(math.sqrt(counts[28]), 1), "days, expected", round(expected[28], 1))
full = [i for i in range(63) if counts[i] > 0]     # bins with days
fig, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for ax in axs:
    ax.stairs(expected, range(-27, 37), color="0.6", label="all 42 439 days, scaled to 1500")
    ax.errorbar([i - 26.5 for i in full], [counts[i] for i in full],
                yerr=[math.sqrt(counts[i]) for i in full], fmt="o", markersize=3, label="1500 days drawn")
    ax.set_xlabel("Daily maximum temperature (°C)")
axs[0].set_ylabel("Days per bin of 1 °C")
axs[0].legend(frameon=False)
axs[1].set_yscale("log")
axs[1].set_ylim(0.5, 150)
fig.savefig("results/sample.svg")
```

```text
$ python sample.py
51041 rows, 1881-01-01 to 2025-08-24
1 to 2 °C: 64 ± 8.0 days, expected 71.3
```

![Two panels of the same 1500 days drawn from the 42 439: on the left a linear count axis from 0 to 80, on the right a logarithmic one from 0.5 to 150; each bin of 1 °C with days is a point at its count with an error bar of √n, the grey steps are the whole record scaled to 1500 days; the points scatter around the steps, the log axis shows the tails below −10 °C and above 30 °C, where bins hold 1 to 10 days](img/s07/sample.svg)

**Notice:** the bin 1–2 °C holds 64 ± 8.0 days against 71.3 expected: the bar, from 56 to 72, reaches the expected count. The log axis spreads the tails, where a bin holds 1 to 10 days.

**Ask the room:** how many of the points should miss the grey steps by more than one bar?

??? note "Answer"
    About one in three. Of the 38 bins with 10 days or more, 27 lie within
    one bar and 36 within two; the two beyond two bars are 11–12 and
    12–13 °C (24 and 25 days against 34.0 and 35.2). With seeds 0 to 199
    the bin 1–2 °C holds 51 to 91 days, standard deviation 7.6, near
    √71.3 = 8.4.

### 5. Two panels on one time axis: the summer of 2022 with its gaps { #gaps }

<!-- 0:32 · 10 min -->

An empty field is kept as `float("nan")`, "not a number": Matplotlib draws no line to or from it, so a gap stays a gap.

```python title="gaps.py"
import datetime
import math
import matplotlib.pyplot as plt
from fetch import rows

dates, values = [], []
for row in rows:
    if "2022-06-01" <= row["DATE"] <= "2022-10-31":
        dates.append(datetime.date.fromisoformat(row["DATE"]))
        text = row["TMAX"].strip()
        values.append(int(text) / 10 if text else float("nan"))   # nan: no line
months = [6, 7, 8, 9, 10]
measured = [sum(1 for d, v in zip(dates, values) if d.month == m and not math.isnan(v))
            for m in months]
print("days:", len(dates), " measured per month, June to October:", measured)

fig, (top, bottom) = plt.subplots(2, 1, sharex=True, figsize=(8, 5), layout="constrained")
top.plot(dates, values, "o-", markersize=2)
top.set_ylabel("Daily maximum (°C)")
bottom.bar([datetime.date(2022, m, 15) for m in months], measured, width=25)
bottom.set_ylim(0, 31)
bottom.set_ylabel("Days measured")
bottom.set_xlabel("Date, 2022")
fig.autofmt_xdate()
fig.savefig("results/gaps.svg")
```

```text
$ python gaps.py
51041 rows, 1881-01-01 to 2025-08-24
days: 153  measured per month, June to October: [25, 9, 7, 0, 21]
```

![Vilnius, 1 June to 31 October 2022, two panels on one date axis: above, the daily maximum as dots joined only where neighbouring days were measured, short pieces in June, July and August, one dot alone at 28.1 °C on 29 August, nothing in September, values from 8 to 18 °C in October; below, the days measured per month as bars from zero: 25, 9, 7, 0 and 21](img/s07/gaps.svg)

`sharex=True` gives both panels one date axis; `fig.autofmt_xdate()` tilts the dates so they do not overlap. The bars start at zero (`set_ylim(0, 31)`): a count is read by the length of its bar.

**Notice:** 29 August, 28.1 °C, then nothing until 5 October; a day alone between two gaps shows only as a dot.

**Ask the room:** what would the upper panel show if the empty days were left out instead of kept as `nan`?

??? note "Answer"
    A straight line from 28.1 °C on 29 August to 14.2 °C on 5 October,
    across 36 days nobody measured: 15 September would read about 22 °C.
    The line would be drawn, not measured; the lower panel says how many
    days stand behind each month.

### 6. Income and life expectancy of 142 countries on a linear and a log axis { #log-axis }

<!-- 0:42 · 9 min -->

On a logarithmic axis every factor of ten takes the same length. `s=` is the area of a point, so the area follows the population.

```python title="countries.py"
import csv
import statistics
import urllib.request
import matplotlib.pyplot as plt

URL = "https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv"
with urllib.request.urlopen(URL) as response:
    rows = list(csv.DictReader(response.read().decode().splitlines()))
rows = [row for row in rows if row["year"] == "2007"]
income = [float(row["gdpPercap"]) for row in rows]
life = [float(row["lifeExp"]) for row in rows]
area = [int(row["pop"]) / 2e6 for row in rows]      # area of a point: the population
print(len(rows), "countries,", round(min(income)), "to", round(max(income)), "US$")
print("half of them below", round(statistics.median(income)), "US$")

fig, (linear, log) = plt.subplots(1, 2, sharey=True, figsize=(10, 4), layout="constrained")
for ax in (linear, log):
    ax.scatter(income, life, s=area, alpha=0.5)
    ax.set_xlabel("GDP per person (US$, inflation-adjusted)")
linear.set_ylabel("Life expectancy at birth (years)")
log.set_xscale("log")
fig.savefig("results/countries.svg")
```

```text
$ python countries.py
142 countries, 278 to 49357 US$
half of them below 6124 US$
```

![Life expectancy at birth against GDP per person for 142 countries in 2007, the area of each point following the population, two panels with one y-axis, life expectancy from 39.6 to 82.6 years: on the linear x-axis, 0 to 50 000 US$, half the countries crowd into the leftmost eighth and the cloud bends; on the log x-axis, from 300 to 50 000 US$, the countries spread out and rise along one slope](img/s07/countries.svg)

The file holds 1704 rows, the columns `country`, `continent`, `year`, `lifeExp`, `pop`, `gdpPercap`; one row per country every five years, 1952–2007.

**Notice:** half of the 142 countries lie below 6124 US$, the first eighth of the range of incomes on the linear axis; on the log axis 1000 to 10 000 US$ takes the same length as 10 000 to 100 000.

**Ask the room:** which country gains more years from 1000 US$ more a person: one at 1000 US$, or one at 30 000?

??? note "Answer"
    The one at 1000: for it 1000 more doubles the income, a long step to
    the right where the points rise steeply. At 30 000 it is 3% more, a
    step too short to see. A log axis shows effects that go with the
    factor, not with the amount.

### 7. Library card { #card }

<!-- 0:51 · 3 min -->

A figure (`fig`) holds one or more panels; each panel is an Axes (`ax`), with its own axes, marks and labels. `plt.subplots(1, 2)` gives the figure and a list of two Axes: `axs[0]` is the left one, `axs[1]` the right.

| Call | What it does |
|--|--|
| `urllib.request.urlretrieve(address, name)` | downloads the file at the address and saves it under the name |
| `[int(row["TMAX"]) / 10 for row in measured]` | a list built in one line, one item per row; an `if` at its end keeps only some rows |
| `fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")` | a figure of 8 × 4.5 inches with one Axes; the labels kept inside the figure |
| `fig, axs = plt.subplots(2, 1, sharex=True)` | two Axes, one above the other, with one x-axis (`sharey=True`: one y-axis) |
| `counts, edges, bars = ax.hist(values, bins=range(-27, 37))` | a histogram with these edges; it returns the counts and the edges |
| `ax.stairs(counts, edges)` | counts drawn as steps over given edges |
| `ax.errorbar(x, y, yerr=bars, fmt="o")` | points with a bar of ± `bars` at each |
| `ax.plot(x, y, "o-")` | a line through the points, a dot at each; no line to or from a `nan` |
| `ax.bar(x, heights, width=25)` | bars, from zero |
| `ax.scatter(x, y, s=area)` | points only, each of area `area` |
| `ax.set_xlabel(...)`, `ax.set_ylabel(...)` | what an axis shows, with its unit |
| `ax.set_ylim(0, 31)` | the range of the y axis |
| `ax.set_xscale("log")`, `ax.set_yscale("log")` | a log axis: each factor of ten the same length |
| `ax.legend(frameon=False)` | the `label=` of each mark, without a frame |
| `fig.autofmt_xdate()` | dates on the x axis tilted |
| `fig.savefig("results/name.svg")` | the figure into a file; the name's ending picks SVG or PNG |
| `float("nan")`, `math.isnan(v)` | "not a number", for a value nobody measured; the test for it |

---

## Part 3 · The problem { #part-3 }

### 8. Which bin width and which chart tell a visitor how long to wait? { #problem }

<!-- 0:54 · 50 min: predict 5, solve 25, check 10, hand in 10 -->

The file: 272 eruptions of the Old Faithful geyser in Yellowstone, two
columns, `eruptions` (how long the eruption lasted, min) and `waiting`
(the wait from it to the next eruption, min, in whole minutes), at
`https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv`
(W. Härdle, 1991, R's data set `faithful`; source in "Before the
session"). Work in pairs, in `analysis`; any tools, an LLM too. The hand-in
is a bin width and a chart, each with its reason.

1. **Predict**, before any code: a sketch of the histogram of the 272
   waits, and the bin width at which you expect its shape to show. Write
   both into `AI_USE.md`, after `Predicted:`.
2. **Solve.** One script, `faithful.py`, that fetches the file, prints the
   count, the lowest and highest wait and the file's step, and draws the
   waits at three widths: the file's step, the library's ten default bins,
   and one width you choose. It saves the one figure that answers the
   visitor, with labelled axes, units and the bin width stated: a
   histogram of `waiting`, or `waiting` against `eruptions`, the length of
   the eruption before it, whichever you can defend. Then the result
   line: the width, the chart and the wait it gives.
3. **Check the machine's work.**
    - **Verify**, the result against its specification:
        - the count, 272, and the bars added up: 272 again;
        - the range: 43 to 96 min.
    - **Validate**, the specification against the question:
      the chosen width against the file's step and against the default:
      what a width below 1 min does to every other bin, how many eruptions
      a bin of 1 min holds, and where the ten default edges fall.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in.** `faithful.py`, `environment.yml`, `AI_USE.md`, and the one
   result line. The figure is not handed in: the script makes it again.

??? tip "Hint 1"
    Try widths of 20, 10 and 5 min from 40: `bins=range(40, 101, 10)` gives
    the edges 40, 50, …, 100.

??? tip "Hint 2"
    A visitor who has just watched an eruption knows how long it lasted. A
    second figure: `waiting` against `eruptions`, one point per eruption.

??? note "One solution"
    ```python title="faithful.py"
    import csv
    import statistics
    import urllib.request
    import matplotlib.pyplot as plt

    URL = "https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv"
    with urllib.request.urlopen(URL) as response:
        rows = list(csv.DictReader(response.read().decode().splitlines()))
    waits = [float(row["waiting"]) for row in rows]        # minutes to the next eruption
    lengths = [float(row["eruptions"]) for row in rows]    # minutes the eruption lasted
    values = sorted(set(waits))                            # set: each value once; sorted: in order
    step = min(b - a for a, b in zip(values, values[1:]))
    print(len(waits), "eruptions; waits from", min(waits), "to", max(waits), "min; step", step, "min")

    fig, axs = plt.subplots(1, 3, sharey=True, figsize=(10, 3.2), layout="constrained")
    for ax, bins in zip(axs, [range(40, 101), 10, range(40, 101, 5)]):
        counts, edges, bars = ax.hist(waits, bins=bins)
        width = round(edges[1] - edges[0], 1)
        print("width", f"{width:g}", "min:", int(sum(counts)), "in all,", [int(n) for n in counts])
        ax.set_xlabel(f"Wait (min), bins of {width:g} min")
    axs[0].set_ylabel("Eruptions")
    fig.savefig("results/faithful_bins.svg")

    short = [w for w, e in zip(waits, lengths) if e < 3]
    long = [w for w, e in zip(waits, lengths) if e >= 3]
    print("r =", round(statistics.correlation(lengths, waits), 2))
    print("after < 3 min:", len(short), "waits, mean", round(statistics.mean(short), 1), "min")
    print("after >= 3 min:", len(long), "waits, mean", round(statistics.mean(long), 1), "min")
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.scatter(lengths, waits, s=10)
    ax.axvline(3, color="0.6", linewidth=1)
    ax.hlines([statistics.mean(short), statistics.mean(long)], [1.5, 3], [3, 5.2],
              color="C1", label="mean wait on each side of 3 min")
    ax.legend(frameon=False, loc="upper left")
    ax.set_xlabel("Length of an eruption (min)")
    ax.set_ylabel("Wait until the next eruption (min)")
    fig.savefig("results/faithful.svg")
    ```

    ```text
    $ python faithful.py
    272 eruptions; waits from 43.0 to 96.0 min; step 1.0 min
    width 1 min: 272 in all, [0, 0, 0, 1, 0, 3, 5, 4, 3, 5, 5, 6, 5, 7, 9, 6, 4, 3, 4, 7, 6, 0, 4, 3, 4, 3, 2, 1, 1, 2, 4, 5, 1, 7, 6, 8, 9, 12, 15, 10, 8, 13, 12, 14, 10, 6, 6, 2, 6, 3, 6, 1, 1, 2, 1, 0, 1, 0, 0, 0]
    width 5.3 min: 272 in all, [16, 28, 26, 24, 9, 23, 62, 55, 23, 6]
    width 5 min: 272 in all, [1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11, 1]
    r = 0.9
    after < 3 min: 97 waits, mean 54.5 min
    after >= 3 min: 175 waits, mean 80.0 min
    ```

    ![The 272 waits of Old Faithful in three histograms with one count axis: bins of 1 min, ragged, 0 to 15 eruptions each; ten default bins of 5.3 min from 43 to 96 min; bins of 5 min from 40 to 100 min, two groups, one near 50 to 60 min and a taller one near 75 to 85 min](img/s07/faithful_bins.svg)

    ![The wait until the next eruption against the length of the eruption, 272 points in two clouds: eruptions of 1.6 to 2.9 min followed by waits of 43 to 71 min, eruptions of 3.1 to 5.1 min followed by waits of 64 to 96 min; a grey line at 3 min, and the mean wait on each side, 54.5 and 80.0 min, as orange lines](img/s07/faithful.svg)

    Bins of 20 min from 40 give 77, 103, 92: one broad hump. Bins of 10 min
    give 21, 56, 26, 77, 80, 12: two groups. Bins of 5 min show the two
    groups with room to see their shape. Bins of 1 min are the file's step:
    each bin is one whole minute and holds 0 to 15 eruptions, ragged; below
    1 min every other bin is empty. The ten default bins are 5.3 min wide,
    a width nobody chose: their edges fall between whole minutes, so a bin
    holds five or six of the possible values.

    The histogram says the wait is about 55 or about 80 min; the scatter
    says which: the length of the eruption just seen predicts the wait
    (r = 0.90).

    The check log in `AI_USE.md`:

    ```text
    - Tool: (its name, what it was given, the date).
    - Predicted: two peaks, near 50 and 80 min, seen at bins of about 5 min.
    - Verified: 272 eruptions, the bars add up to 272 at each width; waits 43 to 96 min, step 1 min.
    - Validated: bins of 5 min; at the file's step, 1 min, each bin holds 0 to 15 eruptions; the ten default bins are 5.3 min wide, their edges between whole minutes.
    ```

    The result line: "Bins of 5 min; after an eruption shorter than 3 min
    wait about 55 min, after a longer one about 80 min (97 and 175
    eruptions, r = 0.90)."

**With your own project data:** the same question on your file: the step of your main column, three widths, and the one you can defend.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' figures { #discuss }

<!-- 1:44 · 15 min -->

Three pairs show their figure and read their result line.

**Ask the room:** which bin width, and why?

??? note "Answer"
    A width between the file's step and the shape: 1 min is the step, and
    the counts of 0 to 15 per bin are mostly noise; 20 min (77, 103, 92)
    melts the two groups into one hump. 5 or 10 min shows both groups.
    Edges on whole minutes give every bin the same number of possible
    values.

**Ask the room:** which chart answers a visitor who has just watched an eruption?

??? note "Answer"
    The wait against the length of the eruption. The histogram offers two
    answers, about 55 and about 80 min; the length of the eruption just
    seen picks one: after one shorter than 3 min, 54.5 min on average
    (97 eruptions), after a longer one 80.0 min (175).

**Ask the room:** which of the checks found something in the machine's first answer?

??? note "Answer"
    Most often the width: a call with no `bins=` draws ten bins of 5.3 min,
    a number taken from the range (96 − 43) ÷ 10, not from the data's step.
    A script that imports pandas stops in `analysis` with
    `ModuleNotFoundError`: the environment holds Matplotlib only.

A bin width is chosen against the data's step and its count, and stated on the axis; the chart follows the question the reader has.

---

## Optional, if the room is fast { #optional }

### 10. The days of 20 °C or more, 2005–2009, on an axis from 88 and from 0 { #lie-factor }

<!-- — · 10 min -->

A bar is read by its length, so its axis starts at zero. The lie factor measures how far a figure exaggerates: the effect shown ÷ the effect in the data, where an effect is the change ÷ the starting value.

```python title="warm.py"
import matplotlib.pyplot as plt
from fetch import rows

years = [2005, 2006, 2007, 2008, 2009]
warm = [0, 0, 0, 0, 0]                    # days of 20 °C or more, per year
for row in rows:
    year = int(row["DATE"][:4])
    if (year in years and row["TMAX"].strip()
            and row["TMAX_ATTRIBUTES"].split(",")[1] == "" and int(row["TMAX"]) >= 200):
        warm[years.index(year)] += 1
print(warm)
high, low = max(warm), min(warm)
shown = ((high - 88) - (low - 88)) / (low - 88)   # the change the bars show, axis at 88
data = (high - low) / low                         # the change in the numbers
print("shown", round(shown, 2), " data", round(data, 3), " lie factor", round(shown / data, 1))

fig, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
for ax, bottom in zip(axs, [88, 0]):
    ax.bar(years, warm)
    ax.set_ylim(bottom, 100)
    ax.set_xlabel("Year")
axs[0].set_ylabel("Days of 20 °C or more")
fig.savefig("results/warm.svg")
```

```text
$ python warm.py
51041 rows, 1881-01-01 to 2025-08-24
[96, 97, 96, 90, 93]
shown 3.5  data 0.078  lie factor 45.0
```

![The days of 20 °C or more in Vilnius, 2005 to 2009: 96, 97, 96, 90 and 93, as bars twice; on the left the axis runs from 88 to 100 and the bar of 2008 looks a quarter as tall as that of 2006; on the right the axis runs from 0 to 100 and the five bars look nearly equal](img/s07/warm.svg)

From 88 the bars of 2006 and 2008 are 9 and 2 units long: (9 − 2) ÷ 2 =
3.5. In the numbers, (97 − 90) ÷ 90 = 0.078. The lie factor is 3.5 ÷ 0.078
= 45; with the axis from 0 it is 1.0. Tufte (1983): below 0.95 or above
1.05 distorts.

### 11. Your project: one figure of its main column { #project }

In your own repository: one figure of the project's main column, made by
one script from the raw file, with units on both axes, the bin width
stated, and the values left out counted and printed. The script stands in
the project's folder and runs there, in today's `analysis`.

Then one line, `- matplotlib-base`, under `dependencies:` in the project's
`environment.yml`, and a commit of the script with that file. No
`environment.yml` there yet: `cp ~/figures-s06/environment.yml .` in the
project's folder.

---

## Aims practised

- ♻️ **Reproducibility:** every figure comes from one script that fetches its data from a public address, with a seed for the random sample and the date of the file written down.
- 📁 **Data and files:** a file read before it is drawn: empty fields kept as gaps, flagged values counted and left out, the bin width set against the file's step.
- ⚙️ **Automation:** a figure is made again by running its script, not by hand; the machine's code is checked by three numbers.
