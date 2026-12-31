# Seminar 8 · NumPy

**Paired lecture:** 08 Uncertainty of a Measurement · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How sure is a number, and how do you check the ± a program hands you?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 5 (counts); Part 3 keeps its 50 minutes.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda (Python
      and NumPy, a few tens of MB) and for the two files. Each pair needs
      one chat tool for section 2 and Part 3, the one they use.
    - **No file is handed out.** Two small open files are fetched in
      section 1 with `curl`, and one table is typed from this page:
        - `morley.csv` (1283 bytes): Michelson's 100 measurements of the
          speed of light, 5 June to 2 July 1879, US Naval Academy,
          Annapolis, as R's `datasets` package holds them, from
          Rdatasets; `Speed` is km/s minus 299 000, in air. The
          measurements are public domain; R's `datasets` is GPL;
        - `newcomb.csv` (401 bytes): Newcomb's 66 measurements of the
          time light takes over a known distance, 1882, as R's MASS
          package holds them (GPL-2 | GPL-3), from Rdatasets; public
          domain measurements;
        - the table of Rutherford and Geiger, 1910 (2608 intervals of
          7.5 s), typed in section 5: Philosophical Magazine 20 (1910)
          698–707, p. 701; open scan at
          [zenodo.org/records/1430880](https://zenodo.org/records/1430880),
          CC0.
    - **The numbers** on this page were printed on 22 December 2026 with
      Python 3.14.10 and NumPy 2.5.4. Every random draw comes from
      `np.random.default_rng(2027)`, so the room's numbers are the same.
    - **Before section 2:** open one chat tool that runs code.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell); the Python
      extension: [Setup, step 7](../setup.md#extensions).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and the two files { #start }

<!-- 0:00 · 12 min -->

An environment is a folder with its own Python and its own packages; `analysis` is the course's, made again at the start of each seminar.

1. In VS Code, **View** > **Terminal**. Make the folder and go into it.

    ```text
    $ mkdir ~/uncertainty-s08
    $ cd ~/uncertainty-s08
    $ pwd
    /Users/smilte/uncertainty-s08
    ```

2. **File** > **Open Folder...** > `uncertainty-s08` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is empty.

3. Make `analysis` with Python and today's one package, from conda-forge.
   `--yes` answers conda's questions: an older `analysis` on this laptop is
   replaced. A few minutes.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 numpy=2.5 --yes
    ...
    #     $ conda activate analysis
    ```

    NumPy is today's library: arrays of numbers and the arithmetic on all
    of them at once, means, spreads and random draws. `conda: command not
    found`: install Miniforge as on the [Setup page, steps
    2–4](../setup.md#shell), then open a new terminal.

4. Switch it on, and ask NumPy for its version.

    ```text
    $ conda activate analysis
    $ python -c "import numpy; print(numpy.__version__)"
    2.5.4
    ```

5. Write the environment into a file. Click `environment.yml` in the
   Explorer, delete its last line, `prefix: ...` (a folder on this laptop),
   save (`Ctrl+S`, macOS `Cmd+S`).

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
    ```

6. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**). It is the log of what a chat tool did for you and how you
   checked it, one entry of four lines per result, which begin
   `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

7. Fetch the two files, once, and count their lines: a header and 100
   rows, a header and 66 rows.

    ```text
    $ curl -O https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv
    $ curl -O https://vincentarelbundock.github.io/Rdatasets/csv/MASS/newcomb.csv
    $ wc -l morley.csv newcomb.csv
      101 morley.csv
       67 newcomb.csv
      168 total
    $ head -3 morley.csv
    rownames,Expt,Run,Speed
    001,1,1,850
    002,1,2,740
    ```

8. Tell VS Code which Python to use: `Ctrl+Shift+P` (macOS `Cmd+Shift+P`),
   `Python: Select Interpreter`, pick the entry with `envs/analysis` in its
   path. The Status Bar shows `analysis`.

**Check:** `(analysis)` at the start of the prompt, `2.5.4` (the last digit may be higher), `101` and `67` lines, and `environment.yml` and `AI_USE.md` in the Explorer.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five complete scripts; the room watches or types along.
For each: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal.

### 2. The mean of 100 measurements and its ±, and the same asked of a chat tool { #mean }

<!-- 0:12 · 12 min -->

`speed.std(ddof=1)` is s, with N − 1 below the line; the ± of the mean is s ÷ √N.

```python title="mean.py"
import numpy as np

data = np.genfromtxt("morley.csv", delimiter=",", names=True)
speed = data["Speed"]  # km/s minus 299 000

mean = speed.mean()
s = speed.std(ddof=1)
se = s / np.sqrt(speed.size)

print("runs:", speed.size)
print(f"mean {mean:.1f}  s {s:.2f}  s / sqrt(N) {se:.2f}")
print(f"speed of light: {299_000 + mean:.1f} ± {se:.1f} km/s")
print(f"std() without ddof=1: {speed.std():.2f}")
```

```text
$ python mean.py
runs: 100
mean 852.4  s 79.01  s / sqrt(N) 7.90
speed of light: 299852.4 ± 7.9 km/s
std() without ddof=1: 78.61
```

`np.genfromtxt(..., names=True)` reads the header as column names;
`data["Speed"]` is one column as an array.

Then the same question in a new chat, `morley.csv` attached, as a student
types it, word for word:

```text
Here is morley.csv, Michelson's measurements of the speed of light. What
is the speed of light from these 100 measurements, with its uncertainty?
```

And in a second new chat, as a specification:

```text
morley.csv: Expt 1–5 (blocks of 20 consecutive runs), Run 1–20, Speed =
measured speed of light in km/s minus 299 000. Give the mean with its
standard error and say what the ± covers. Give the five block means and
say whether their scatter agrees with s / sqrt(20). Compare the mean with
the reference 299 734.5 km/s, in standard errors.
```

The reference: the first prompt, run on 22 December 2026 in three new
sessions of Claude, told to answer as a chat assistant that runs Python;
run 3 a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code.

| Run | Result | The blocks | Compared with |
|--|--|--|--|
| 1 | 299 852 ± 8 km/s, "too optimistic"; ± 15 from the blocks | "5 experiments", ANOVA p = 0.003 | 299 792.458, in vacuum: 7.6 and about 4 standard errors |
| 2 | 299 852 ± 8 km/s; "more honest" ± 15 | "5 experiments", ANOVA p = 0.003 | the same |
| 3 | 299 852 ± 15 km/s | "5 experiments", ANOVA p = 0.003 | the same: about 4 standard errors |

**Notice:** `std()` without `ddof=1` divides by N: 78.61, not 79.01.

**Ask the room:** which of the two answers do you trust, and what would you check first?

??? note "Answer"
    The one you can redo line by line: the specification names the
    columns, the kind of ± and the reference. Check first what the machine
    compared with: the file holds speeds in air, so the speed of light in
    vacuum, 299 792.458 km/s, is not on the file's scale; and whether the
    `Expt` blocks are experiments (they are not: 20 runs in a row each,
    drawn in 1977).

### 3. Five blocks of 20 runs as the rows of an array { #blocks }

<!-- 0:24 · 8 min -->

`reshape(5, 20)` lays the 100 runs, in time order, into five rows of 20; `mean(axis=1)` takes the mean of each row.

```python title="blocks.py"
import numpy as np

data = np.genfromtxt("morley.csv", delimiter=",", names=True)
speed = data["Speed"]

blocks = speed.reshape(5, 20)  # five blocks of 20 runs, in time order
means = blocks.mean(axis=1)
scatter = means.std(ddof=1)
expected = speed.std(ddof=1) / np.sqrt(20)

print("block means:", means)
print(f"scatter of the five means: {scatter:.2f}")
print(f"expected for 20 independent runs: {expected:.2f}")
print(f"± of the mean from the blocks: {scatter / np.sqrt(5):.2f}")
```

```text
$ python blocks.py
block means: [909.  856.  845.  820.5 831.5]
scatter of the five means: 34.37
expected for 20 independent runs: 17.67
± of the mean from the blocks: 15.37
```

**Notice:** the five means scatter twice as far as 20 independent runs would.

**Ask the room:** which ± goes into the report, 7.9 or 15?

??? note "Answer"
    15, with the reason: runs close in time share something, so the 100
    runs are not 100 independent values. The five block means are taken
    as five values: 34.37 ÷ √5 = 15.37. Neither ± covers what all runs
    share.

### 4. A ± checked by the bootstrap { #simulation }

<!-- 0:32 · 8 min -->

`rng.choice(speed, size=(10_000, 100))` draws 10 000 new sets of 100 from the 100 runs, each run put back after it is drawn; the spread of their means is the ± of the mean. This is called the bootstrap: measured values drawn again with replacement, the number computed each time, its spread read off.

```python title="simulate.py"
import numpy as np

data = np.genfromtxt("morley.csv", delimiter=",", names=True)
speed = data["Speed"]

rng = np.random.default_rng(2027)
draws = rng.choice(speed, size=(10_000, 100))  # 10 000 new sets of 100

means = draws.mean(axis=1)
medians = np.median(draws, axis=1)

print(f"s / sqrt(100):            {speed.std(ddof=1) / np.sqrt(100):.2f}")
print(f"spread of 10 000 means:   {means.std(ddof=1):.2f}")
print(f"spread of 10 000 medians: {medians.std(ddof=1):.2f}")
```

```text
$ python simulate.py
s / sqrt(100):            7.90
spread of 10 000 means:   7.84
spread of 10 000 medians: 8.04
```

**Notice:** the simulation gives a ± where no formula is at hand: the median's, 8.04.

**Ask the room:** the simulation draws runs at random. Which ± does it give, 7.9 or 15?

??? note "Answer"
    7.9: drawing at random throws away the order of the runs, so it
    assumes them independent, as s ÷ √N does. Drawing whole blocks would
    keep what neighbours share.

### 5. Counts: the 1910 table and simulated counts { #counts }

<!-- 0:40 · 6 min -->

`np.repeat(particles, intervals)` rebuilds one count per interval from the table; `rng.poisson(mean, size)` simulates counts with that mean.

```python title="counts.py"
import numpy as np

# Rutherford and Geiger 1910: intervals of 7.5 s with 0, 1, ..., 14 particles
particles = np.arange(15)
intervals = np.array([57, 203, 383, 525, 532, 408, 273, 139,
                      45, 27, 10, 4, 0, 1, 1])

counts = np.repeat(particles, intervals)  # one count per interval
print("intervals:", counts.size, " particles:", counts.sum())
print(f"mean {counts.mean():.4f}  s {counts.std(ddof=1):.4f}"
      f"  sqrt(mean) {np.sqrt(counts.mean()):.4f}")

rng = np.random.default_rng(2027)
sim = rng.poisson(3.87, 2608)  # 2608 simulated intervals
print(f"simulated: mean {sim.mean():.4f}  s {sim.std(ddof=1):.4f}")
print("intervals with 4: table", intervals[4], " simulated", np.sum(sim == 4))
```

```text
$ python counts.py
intervals: 2608  particles: 10097
mean 3.8715  s 1.9225  sqrt(mean) 1.9676
simulated: mean 3.8646  s 1.9429
intervals with 4: table 532  simulated 493
```

**Notice:** s of the counts, 1.92, is close to the root of their mean, 1.97.

**Ask the room:** with a mean of 100 per interval, how far would the counts scatter?

??? note "Answer"
    About √100 = 10. Change 3.87 to 100 in the script: s comes out near
    10.

### 6. Propagation by a nudge and by simulation { #propagation }

<!-- 0:46 · 6 min -->

A ± is carried through `1 / rate` by moving the rate by its ± (a nudge) or by drawing many rates (a simulation); with a large ± one number no longer describes the result.

```python title="propagate.py"
import numpy as np

rate = 10097 / 19560                 # particles per s
sigma_rate = np.sqrt(10097) / 19560
interval = 1 / rate                  # mean interval in s
print(f"rate {rate:.4f} ± {sigma_rate:.4f} per s, interval {interval:.4f} s")

# a nudge of the rate by its ± up and down
print(f"nudge +: {1 / (rate + sigma_rate) - interval:+.4f} s")
print(f"nudge -: {1 / (rate - sigma_rate) - interval:+.4f} s")

# simulation: 100 000 rates drawn with that ±
rng = np.random.default_rng(2027)
sim = 1 / rng.normal(rate, sigma_rate, 100_000)
print(f"simulated: ± {sim.std():.4f} s")

# the same with a ± of 0.1 per s: one ± no longer describes it
big = 0.1
print(f"nudges: {1 / (rate + big) - interval:+.3f} and {1 / (rate - big) - interval:+.3f} s")
lo, hi = np.percentile(1 / rng.normal(rate, big, 100_000), [16, 84])
print(f"16th and 84th percentile: {lo:.3f} and {hi:.3f} s"
      f" ({lo - interval:+.3f}, {hi - interval:+.3f})")
```

```text
$ python propagate.py
rate 0.5162 ± 0.0051 per s, interval 1.9372 s
nudge +: -0.0191 s
nudge -: +0.0195 s
simulated: ± 0.0193 s
nudges: -0.314 and +0.465 s
16th and 84th percentile: 1.625 and 2.403 s (-0.312, +0.466)
```

The variable is `sigma_rate`, not `s`: s is a standard deviation of data.
The second draw uses the same `rng` after the first, so its percentiles are
these exact numbers only when the script runs as it stands.

**Notice:** with σ = 0.0051 the two nudges and the simulation agree, 1.937 ± 0.019 s; with σ = 0.1 the result is lopsided, −0.31 and +0.47 s.

**Ask the room:** with a ± of 0.1 per s, what do you write in the report?

??? note "Answer"
    The two ends, 1.625 to 2.403 s (−0.312, +0.466), not one ±: the curve
    1 ÷ rate is much steeper below the rate than above it. With a ± of 0.2
    some draws reach zero and 1 ÷ rate has no meaning.

### 7. Library card { #card }

<!-- 0:52 · read during Part 3 -->

Every call of the examples and of the solution below, one line each.

| Call | What it does |
|--|--|
| `np.genfromtxt("f.csv", delimiter=",", names=True)` | a CSV file as an array whose columns are named by the header: `data["Speed"]` |
| `np.array([57, 203, ...])`, `np.arange(15)` | an array typed in; the numbers 0 to 14 |
| `x.size` | how many values |
| `x.mean()`, `x.std(ddof=1)` | the mean; s, with N − 1 below the line (`std()` alone divides by N) |
| `np.sqrt(x)`, `np.abs(x)` | the root, the size without its sign, of every element |
| `np.median(x, axis=1)`, `np.percentile(x, [16, 84])` | the median of each row; the values below which 16% and 84% lie |
| `x.reshape(5, 20)`, `.mean(axis=1)` | the values as 5 rows of 20; one mean per row |
| `np.repeat(values, times)` | each value repeated as often as `times` says |
| `x[x > 0]` | the values that pass a test |
| `rng = np.random.default_rng(2027)` | a random generator with a seed: the same draws on every run |
| `rng.choice(x, size=(10_000, 100))` | the bootstrap's draws: 10 000 sets of 100 from `x`, each value put back |
| `rng.normal(mean, sigma, n)`, `rng.poisson(mean, n)` | n draws from a Gaussian; n simulated counts |

---

## Part 3 · The problem { #part-3 }

### 8. What passage time did Newcomb measure, with its ±, and does it agree with the reference? { #problem }

<!-- 0:55 · 50 min -->

In 1882 Simon Newcomb timed light over a known distance in Washington, with
a rotating mirror, 66 times. `newcomb.csv` (fetched in section 1) holds
them in one column, `dat`: the time in millionths of a second is 24.8 +
`dat` ÷ 1000. On the same scale the reference value is 33.02 (R's MASS help
page: "The 'true' value is now considered to be 33.02"). Source: R package
MASS 7.3-66 (GPL-2 | GPL-3) via Rdatasets; the measurements of 1882 are
public domain.

Work in pairs, with any tools, an LLM too: the work is the idea and the checks, not the typing.

1. **Predict** (5 min), on paper, before any code: the size of the ± as a
   share of the spread of one measurement (√66 is about 8); agree with
   33.02 or not, and one reason.
2. **Solve** (25 min). The mean, s, s ÷ √N and z against 33.02.
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
      the ± of the mean by simulation against s ÷ √N; the first three
      values' mean by hand.
    - **Validate**, the specification against the question:
        - The smallest values by eye: two values lie far below the
          other 64. Did the machine keep them, drop them, or not say?
        - The result without them, and which way z moves.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (10 min). The script, `environment.yml`, one result line
   (value ± uncertainty, unit, how the ± was found, z; what the ± does not
   cover), and the check log in `AI_USE.md`.

??? tip "Hint 1: how the file codes the time"
    `dat` is the time minus 24.8 millionths of a second, times 1000: 28
    means 24.828 millionths of a second. Work on `dat` as it stands, and
    on 33.02.

??? tip "Hint 2: s"
    `t.std(ddof=1)`: with N − 1 below the line.

??? tip "Hint 3: the two far values"
    `t[t > 0]` keeps the 64 values above zero.

??? note "One solution"
    ```python title="newcomb.py"
    import numpy as np

    data = np.genfromtxt("newcomb.csv", delimiter=",", names=True)
    t = data["dat"]  # passage time: 24.8 + t / 1000 millionths of a second
    ref = 33.02      # the reference value on the same scale

    def result(x, label):
        se = x.std(ddof=1) / np.sqrt(x.size)
        z = (x.mean() - ref) / se
        print(f"{label}: N {x.size}  mean {x.mean():.2f}  s {x.std(ddof=1):.2f}"
              f"  ± {se:.2f}  z {z:+.1f}")

    print("three smallest:", np.sort(t)[:3], " largest:", t.max())
    result(t, "all")
    result(t[t > 0], "without the two negative values")

    rng = np.random.default_rng(2027)
    means = rng.choice(t, size=(10_000, t.size)).mean(axis=1)
    print(f"± of the mean by simulation: {means.std(ddof=1):.2f}")
    print("first three values:", t[:3], " their mean:", round(t[:3].mean(), 2))
    ```

    ```text
    $ python newcomb.py
    three smallest: [-44.  -2.  16.]  largest: 40.0
    all: N 66  mean 26.21  s 10.75  ± 1.32  z -5.1
    without the two negative values: N 64  mean 27.75  s 5.08  ± 0.64  z -8.3
    ± of the mean by simulation: 1.32
    first three values: [ 28. -44.  29.]  their mean: 4.33
    ```

    The two far values are −44 and −2. A result line: "26.2 ± 1.3 on
    the file's scale (24.8262 ± 0.0013 millionths of a second), s ÷ √66 of
    all 66 values; z = −5.1 against 33.02. The ± covers the
    scatter of the 66 runs, not an offset they share."

**With your own project data:** [section 10](#project).

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' results { #discuss }

<!-- 1:45 · 8 min -->

Two or three pairs show their result line and their check log.

**Ask the room:** who dropped the two values, and on what ground?

??? note "Answer"
    A value may be dropped only for a reason found outside the numbers (a
    note in the log, a fault of the instrument). "It lies far from the
    rest" is a reason to look, and to report both results.

**Ask the room:** without the two values the ± halves, and the disagreement grows from 5.1 to 8.3 standard errors. Why?

??? note "Answer"
    The ± halves, from 1.32 to 0.64, because the spread falls from 10.75
    to 5.08. The distance to 33.02 shrinks less, from 6.81 to 5.27, so it
    counts for more standard errors: an offset does not shrink with a
    tidier sample.

**Ask the room:** what would Newcomb have needed to find the offset?

??? note "Answer"
    A second, different method, or the same distance measured again
    another way: scatter shows only what changes from run to run.

A ± from scatter is checked by simulation; an offset is found only against another measurement.

---

### 10. Your project: one mean with its ± { #project }

<!-- 1:53 · 7 min -->

The project's main column, in today's environment `analysis`, which works
in any folder. Save the script in the project's own folder, put your file's
name and the column's into the two marked lines, and run it there. As it
stands, it reads Michelson's `morley.csv`.

```python title="project_mean.py"
import numpy as np

data = np.genfromtxt("morley.csv", delimiter=",", names=True)  # your file
x = data["Speed"]            # your column, in the order it was taken
x = x[~np.isnan(x)]          # empty cells left out
n = x.size // 5              # rows in a block
means = x[:5 * n].reshape(5, n).mean(axis=1)

scatter = means.std(ddof=1)
expected = x.std(ddof=1) / np.sqrt(n)
print(f"N {x.size}  mean {x.mean():.2f}  ± {x.std(ddof=1) / np.sqrt(x.size):.2f}")
print(f"blocks: {scatter:.2f} / {expected:.2f} = {scatter / expected:.2f}"
      f"  ± {scatter / np.sqrt(5):.2f}")
```

```text
$ python project_mean.py
N 100  mean 852.40  ± 7.90
blocks: 34.37 / 17.67 = 1.95  ± 15.37
```

Then one line, `- numpy=2.5`, under `dependencies:` in the project's
`environment.yml` (no such file yet: `cp ~/uncertainty-s08/environment.yml .`
in the project's folder), and three lines in the project's `README.md`. Commit the
script and both files:

1. The mean with its ±, the ± to two significant digits, and N.
2. The ratio of the five blocks. Independent rows give between 0.4 and 1.5
   nine times in ten; above that, as for Michelson, the ± to report is the
   one from the blocks.
3. One thing that would shift every value the same way, and is in neither ±.

A mark such as −999.9 is left out like an empty cell: `x = x[x > -999]`.
No measured column yet: write line 3 for the column you plan.

---

## Aims practised

- ♻️ **Reproducibility:** each number comes from one script that reads a
  file fetched from a public address or typed from the page; every random
  draw has a seed; `environment.yml` lists the packages.
- 🔧 **Tool-agnosticism:** the same ± by hand, by `std(ddof=1) / sqrt(N)`,
  by simulation and from a chat tool; the chat tool's answer is checked
  against the scripts.
- ⚙️ **Automation:** `rng.choice` draws 10 000 new sets in one line, where
  no formula for the ± of a median is at hand.
