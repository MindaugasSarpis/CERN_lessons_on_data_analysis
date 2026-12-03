# Seminar 9 · Snakemake

**Paired lecture:** 09 Hardware, Fitting, Reproducibility · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Is Warsaw getting warmer faster than Vilnius, and can one command rebuild the answer from the stations' files?

Everything is typed in VS Code: the files in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). In the blocks, a line that starts with `$` is typed in the terminal,
without the `$`; every other line is what comes back; `...` stands for lines
left out. Snakemake prints a header (date, platform, folders) before its
work; the blocks leave it out.

**If time runs short:** leave out section 5 (changing the years); Part 3
keeps its 50 minutes.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda and for
      the data. A new `analysis` environment with pandas, Matplotlib and
      Snakemake downloads about 250 MB on Windows and 105 MB on a Mac;
      adding Snakemake to the `analysis` of Seminar 8 downloads much less.
      Nothing else from earlier seminars is needed.
    - **Snakemake comes from bioconda**, a conda channel for science tools
      built on conda-forge: the one package of the course not on
      conda-forge itself. Part 1 adds the channel to the environment
      (`conda config --env --append channels bioconda`), so that
      `environment.yml` names it and rebuilds the environment elsewhere.
    - **No file is handed out.** The workflow downloads the daily records
      of two stations from NOAA when it runs: Vilnius, `LH000026730.csv`
      (6.1 MB), and in Part 3 Warsaw-Okęcie, `PLM00012375.csv`.
    - **Terms:** GHCN-Daily, NOAA NCEI, "for free and unrestricted use in
      research, education, and other non-commercial activities" (WMO
      Resolution 40); cite Menne et al. 2012, *Global Historical
      Climatology Network - Daily (GHCN-Daily)*, Version 3.35, NOAA NCDC,
      [doi:10.7289/V5D21VHZ](https://doi.org/10.7289/V5D21VHZ), accessed
      1 December 2026.
    - **The numbers:** every output on this page was printed on 1 December
      2026 with Snakemake 9.27.2; the fits use the complete years up to
      2024, so they print the same on the day. If NOAA's address does not
      answer, show the outputs on this page; a student who has the file from
      a neighbour copies it into `data/raw/`, and Snakemake skips the
      download. Part 3 has a question for that case that needs only the
      Vilnius file. A download gives up after 60 s.
    - **Tested:** the whole page on Linux, and Part 1's environment with
      conda; the install resolves the same versions for Windows and macOS.
      Try sections 1 to 5 on a Windows laptop in Git Bash before the
      session. If a rule fails on a student's Windows laptop, they pair
      with a neighbour on macOS or Linux; the same page in WSL2 is the
      fallback for the next session.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell).

---

## Part 1 · Set up { #part-1 }

### 1. Make the folder and the environment `analysis` with Snakemake { #start }

<!-- 0:00 · 12 min -->

Snakemake runs an analysis written as rules: each rule names its input
files, its output file and the script that makes one from the other. It
lives in the conda environment of the analysis.

1. In VS Code, **View** > **Terminal**. Make the folder, with a folder
   `scripts` in it, and go into it.

    ```text
    $ mkdir -p ~/weather-s09/scripts
    $ cd ~/weather-s09
    ```

2. **File** > **Open Folder...** > `weather-s09` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer shows `scripts`.

3. **With the `analysis` of Seminar 8:** go on to step 4. **Without it:**
   make it. At `Proceed ([y]/n)?` press `Enter`.

    ```text
    $ conda create -n analysis python=3.14
    ...
    #     $ conda activate analysis
    ```

4. Switch it on.

    ```text
    $ conda activate analysis
    ```

5. Add the channel bioconda to this environment, after conda-forge, then
   install Snakemake with pandas and Matplotlib for the scripts (already
   there with Seminar 8's environment). At `Proceed ([y]/n)?` press `Enter`.

    ```text
    $ conda config --env --append channels bioconda
    $ conda install pandas=3.1 matplotlib-base=3.11 snakemake-minimal=9
    ...
      added / updated specs:
        - matplotlib-base=3.11
        - pandas=3.1
        - snakemake-minimal=9
    ...
    Proceed ([y]/n)?
    ```

    `--env`: the channel is written into this environment only;
    `--append`: after conda-forge, which keeps the first say.

6. Ask which Snakemake answers, and write the environment into a file.

    ```text
    $ snakemake --version
    9.27.2
    $ conda env export --from-history -f environment.yml
    ```

7. Click `environment.yml` in the Explorer, delete its last line,
   `prefix: ...` (a folder on this laptop), and save. The packages may
   stand in another order; with the environment of Seminar 8 its lines are
   there too.

    ```text
    name: analysis
    channels:
      - conda-forge
      - bioconda
      - nodefaults
    dependencies:
      - python=3.14
      - pandas=3.1
      - matplotlib-base=3.11
      - snakemake-minimal=9
    ```

**Check:** `(analysis)` at the start of the prompt, `9.27.2` from
`snakemake --version` (the last numbers may be higher), and `- bioconda`
and `- snakemake-minimal=9` in `environment.yml`.

---

## Part 2 · Showcase { #part-2 }

The lecturer builds one workflow in four steps; the room watches and may
type along. Each step adds a rule to the file `Snakefile` (no extension) in
`weather-s09`, and a script to `scripts/`.

### 2. One rule downloads the station's file { #download }

<!-- 0:12 · 8 min -->

A rule says which file it makes and how. Snakemake runs a rule only when
its output is missing or out of date. `LH000026730` is the code of the
Vilnius station in NOAA's GHCN-Daily, the daily records of weather
stations worldwide; its file holds every day since 1881.

`Snakefile`:

```python
rule download:
    output: "data/raw/LH000026730.csv"
    script: "scripts/download.py"
```

`scripts/download.py`:

```python
import urllib.request

url = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily"
       "/access/LH000026730.csv")
with urllib.request.urlopen(url, timeout=60) as answer:       # give up after 60 s
    open(snakemake.output[0], "wb").write(answer.read())
```

`snakemake.output[0]` is the output the rule names: the script does not
repeat the file name. Run it, then run it again.

```text
$ snakemake -c 1
...
Job stats:
job         count
--------  -------
download        1
total           1
...
localrule download:
    output: data/raw/LH000026730.csv
    reason: Missing output files: data/raw/LH000026730.csv
...
1 of 1 steps (100%) done
$ snakemake -c 1
...
Nothing to be done (all requested files are present and up to date).
```

`-c 1`: use one core.

**Notice:** the second run does nothing: the file the rule makes is there.

**Ask the room:** how would you make Snakemake download the file again?

??? note "Answer"
    Delete `data/raw/LH000026730.csv` and run `snakemake -c 1` again, or
    run `snakemake -c 1 --forceall`, which runs every rule whatever is
    there.

---

### 3. A second rule makes the yearly means from the first rule's file { #yearly }

<!-- 0:20 · 9 min -->

A rule's input is another rule's output: that is how Snakemake knows the
order of the steps.

Add to `Snakefile`:

```python
rule yearly:
    input: "data/raw/LH000026730.csv"
    output: "results/yearly_means.csv"
    script: "scripts/yearly.py"
```

`scripts/yearly.py`:

```python
import pandas as pd

df = pd.read_csv(snakemake.input[0], usecols=["DATE", "TAVG"], parse_dates=["DATE"])
df["temp"] = df["TAVG"] / 10                       # the file stores tenths of °C
by_year = df.groupby(df["DATE"].dt.year)["temp"]
table = pd.DataFrame({"mean": by_year.mean(), "days": by_year.count()})
table = table[table["days"] >= 350]                # years with at least 350 measured days
table.round(3).to_csv(snakemake.output[0], index_label="year")
print(len(table), "years, from", table.index.min(), "to", table.index.max())
```

Ask Snakemake for the file you want:

```text
$ snakemake -c 1 results/yearly_means.csv
...
Job stats:
job       count
------  -------
yearly        1
total         1
...
localrule yearly:
    input: data/raw/LH000026730.csv
    output: results/yearly_means.csv
    reason: Missing output files: results/yearly_means.csv
134 years, from 1881 to 2024
...
1 of 1 steps (100%) done
```

Snakemake made the folder `results` itself. `results/yearly_means.csv`
starts:

```text
year,mean,days
1881,5.607,365
1882,8.063,365
```

**Notice:** only `yearly` ran; the download was already done.

**Ask the room:** 2025 is not among the 134 years. Why?

??? note "Answer"
    The file of 1 December 2026 ends on 24 August 2025: 2025 has fewer than
    350 measured days, and the rule of `yearly.py` keeps only years with at
    least 350.

---

### 4. The fit and the figure, and a rule that asks for both { #fit }

<!-- 0:29 · 10 min -->

The first rule of a `Snakefile` is what `snakemake` makes when no file is
named; a rule `all` with only an `input:` asks for the final results.

`Snakefile`, the whole file now:

```python
FIRST, LAST = 1991, 2024                          # the years of the fit

rule all:
    input: "results/fit.txt", "results/fit.svg"

rule download:
    output: "data/raw/LH000026730.csv"
    script: "scripts/download.py"

rule yearly:
    input: "data/raw/LH000026730.csv"
    output: "results/yearly_means.csv"
    script: "scripts/yearly.py"

rule fit:
    input: "results/yearly_means.csv"
    output: "results/fit.txt"
    params: first=FIRST, last=LAST
    script: "scripts/fit.py"

rule figure:
    input: "results/yearly_means.csv"
    output: "results/fit.svg"
    params: first=FIRST, last=LAST
    script: "scripts/figure.py"
```

`scripts/fit.py`, a straight line by least squares with its ± from the
scatter of the years around it:

```python
import numpy as np
import pandas as pd

t = pd.read_csv(snakemake.input[0], index_col="year")
t = t.loc[snakemake.params.first:snakemake.params.last]
x, y = t.index.to_numpy() - snakemake.params.first, t["mean"].to_numpy()
a, b = np.polyfit(x, y, 1)                         # slope per year, intercept
s = np.sqrt(np.sum((y - (a * x + b)) ** 2) / (len(x) - 2))   # scatter around the line
sa = s / np.sqrt(np.sum((x - x.mean()) ** 2))      # the slope's ±
line = (f"{snakemake.params.first}-{snakemake.params.last}, {len(x)} years: "
        f"{10 * a:+.2f} ± {10 * sa:.2f} °C per decade (scatter {s:.2f} °C)")
open(snakemake.output[0], "w", encoding="utf-8").write(line + "\n")
print(line)
```

`scripts/figure.py`:

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

t = pd.read_csv(snakemake.input[0], index_col="year")
t = t.loc[snakemake.params.first:snakemake.params.last]
a, b = np.polyfit(t.index, t["mean"], 1)
fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(t.index, t["mean"], "o")
ax.plot(t.index, a * t.index + b)
ax.set_xlabel("year")
ax.set_ylabel("yearly mean (°C)")
fig.savefig(snakemake.output[0])
```

```text
$ snakemake -c 1
...
Job stats:
job       count
------  -------
figure        1
fit           1
all           1
total         3
...
localrule fit:
    input: results/yearly_means.csv
    output: results/fit.txt
    reason: Missing output files: results/fit.txt
1991-2024, 34 years: +0.55 ± 0.11 °C per decade (scatter 0.64 °C)
...
3 of 3 steps (100%) done
```

![The yearly means of Vilnius, 1991 to 2024, with the fitted line](img/s09/fit_1991.svg)

The chain Snakemake built from the rules:

```mermaid
graph LR
    A[data/raw/LH000026730.csv] -->|yearly| B[results/yearly_means.csv]
    B -->|fit| C[results/fit.txt]
    B -->|figure| D[results/fit.svg]
    N((NOAA)) -->|download| A
```

**Notice:** nobody told Snakemake the order: it follows each input back to
the rule that makes it.

**Ask the room:** the lecture found −0.56 ± 0.77 °C per decade from ten
years of one station; here +0.55 ± 0.11 from 34 years. Why is the ± so
much smaller?

??? note "Answer"
    More years over a longer span: the ± of a slope falls faster than
    1/√N, since the far years pull hardest on the line (twice the years,
    about 2.8 times smaller). 34 years against 10 make the ± about six times
    smaller for the same scatter: 0.77 against 0.11.

---

### 5. Change the years, and only the fit and the figure run again { #change }

<!-- 0:39 · 8 min -->

Snakemake remembers what made each file: the inputs, the parameters, the
script. A change to any of them makes the files after it out of date.

In `Snakefile`, change the first line to `FIRST, LAST = 1961, 2024` and
save. First ask what would run (`-n`, a dry run), then run it.

```text
$ snakemake -n
...
Job stats:
job       count
------  -------
figure        1
fit           1
all           1
total         3
...
rule fit:
    input: results/yearly_means.csv
    output: results/fit.txt
    reason: Params have changed since last execution: ... before: 1991 now: 1961
...
This was a dry-run (flag -n). The order of jobs does not reflect the order of execution.
$ snakemake -c 1
...
1961-2024, 64 years: +0.39 ± 0.06 °C per decade (scatter 0.85 °C)
...
3 of 3 steps (100%) done
```

**Notice:** the download and the yearly means did not run: nothing they
read has changed.

**Ask the room:** which rules run if you edit `scripts/yearly.py`?

??? note "Answer"
    `yearly` ("Code has changed since last execution"), then `fit` and
    `figure`, whose input it rewrites. The download does not.

---

### 6. Library card { #card }

<!-- 0:47 · 5 min -->

The parts of Snakemake used above, one line each.

| Part | What it does |
|--|--|
| `rule name:` | one step of the workflow |
| `input:`, `output:` | the files a rule reads and writes; an input that is another rule's output sets the order |
| `params: first=FIRST` | a value passed to the script; a change reruns the rule |
| `script: "scripts/fit.py"` | the Python file that does the step |
| `snakemake.input[0]`, `snakemake.output[0]`, `snakemake.params.first` | inside the script: the rule's files and values |
| `rule all:` with only `input:` | the first rule: what `snakemake` makes when no file is named |
| `"data/raw/{station}.csv"`, `snakemake.wildcards.station` | a wildcard: one rule for many files (Part 3) |
| `expand("results/{station}_fit.txt", station=STATIONS)` | the list of files, one per value |
| `snakemake -c 1` | run what is missing or out of date, on one core |
| `snakemake -c 1 results/yearly_means.csv` | make this file and what it needs, nothing else |
| `snakemake -n` | a dry run: show what would run, and why |
| `snakemake -c 1 --forceall` | run every rule again |

---

## Part 3 · The problem { #part-3 }

### 7. Is Warsaw getting warmer faster than Vilnius? { #problem }

<!-- 0:52 · 50 min: predict 5, solve 25, check 10, hand in 10 -->

The data: the daily records of Vilnius (`LH000026730`) and of
Warsaw-Okęcie (`PLM00012375`) in GHCN-Daily, at the same address with the
station's code in the file name (terms and citation under "Before the
session"). The years: 1991 to 2024.

Work in pairs. Any tools are allowed, an LLM too; what counts is the
prediction, the checks and the answer in your own words.

1. **Predict**, before any code, on paper: faster in Warsaw, in Vilnius,
   or the same, and by how much. One reason.
2. **Solve.** Make the rules work for any station, so that one
   `snakemake -c 1` downloads both files and writes one fit per station.
   Then compare the two slopes.
3. **Check the machine's work.**
    - The units: open one `_yearly.csv`: are the means around 8 °C, not
      80?
    - The years: does each fit say `34 years`?
    - The rebuild: delete `results/`, run `snakemake -c 1` again: the same
      two lines? Does the download run again?
    - Against your prediction: if the answer differs, write why.
4. **Hand in** the difference of the two slopes with its ± and two
   sentences in your own words: what it means, and how sure it is.

??? tip "Hint 1: a wildcard"
    Write the station code as `{station}` in the file names of a rule,
    `"data/raw/{station}.csv"`, and the same name in every file of the
    rule. In the script, `snakemake.wildcards.station` is the code.

??? tip "Hint 2: one rule asks for both stations"
    ```python
    STATIONS = ["LH000026730", "PLM00012375"]       # Vilnius, Warsaw-Okęcie

    rule all:
        input: expand("results/{station}_fit.txt", station=STATIONS)
    ```

??? tip "Hint 3: the ± of a difference"
    Two independent slopes a₁ ± σ₁ and a₂ ± σ₂: their difference is
    a₂ − a₁ ± √(σ₁² + σ₂²).

??? note "One solution"
    `Snakefile`:

    ```python
    STATIONS = ["LH000026730", "PLM00012375"]       # Vilnius, Warsaw-Okęcie
    FIRST, LAST = 1991, 2024

    rule all:
        input: expand("results/{station}_fit.txt", station=STATIONS)

    rule download:
        output: "data/raw/{station}.csv"
        script: "scripts/download.py"

    rule yearly:
        input: "data/raw/{station}.csv"
        output: "results/{station}_yearly.csv"
        script: "scripts/yearly.py"

    rule fit:
        input: "results/{station}_yearly.csv"
        output: "results/{station}_fit.txt"
        params: first=FIRST, last=LAST
        script: "scripts/fit.py"
    ```

    `scripts/download.py`, the station from the wildcard:

    ```python
    import urllib.request

    url = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily"
           f"/access/{snakemake.wildcards.station}.csv")
    with urllib.request.urlopen(url, timeout=60) as answer:   # give up after 60 s
        open(snakemake.output[0], "wb").write(answer.read())
    ```

    `yearly.py` and `fit.py` stay as they are. In the folder of Part 2 the
    Vilnius file is already there, yet Snakemake downloads it again:
    `download.py` has changed ("Code has changed since last execution").
    Without a network, `snakemake -c 1 --rerun-triggers mtime` judges by
    the files' times only and keeps it.

    ```text
    $ snakemake -c 1
    ...
    $ cat results/*_fit.txt
    1991-2024, 34 years: +0.55 ± 0.11 °C per decade (scatter 0.64 °C)
    1991-2024, 34 years: +0.81 ± 0.12 °C per decade (scatter 0.70 °C)
    ```

    The first line is Vilnius (`LH…`), the second Warsaw (`PLM…`). The
    difference: 0.81 − 0.55 = 0.26 °C per decade, ± √(0.11² + 0.12²) =
    0.16.

    Handed in: *Since 1991 Warsaw has warmed by 0.81 ± 0.12 °C per decade,
    Vilnius by 0.55 ± 0.11; the difference, 0.26 ± 0.16 °C per decade, is
    1.6 times its ±. Both are clearly warming; whether Warsaw warms faster
    cannot be told from 34 years.*

**If NOAA does not answer in Part 3:** ask the same of one station and
two periods, which needs only the Vilnius file: did Vilnius warm faster
in 1991–2024 than in 1961–1990? Run the fit once with `FIRST, LAST =
1961, 1990` and once with `1991, 2024`, keeping each `results/fit.txt`
under another name. One solution: +0.14 ± 0.21 °C per decade against
+0.55 ± 0.11, a difference of 0.41 ± 0.24, 1.7 times its ±.

**With your own project data:** write the steps of your own analysis as
rules: the raw file, one script per step, one output per script, and a
rule `all` that asks for the final result. Then delete the results and
rebuild.

---

## Part 4 · Show and discuss { #part-4 }

### 8. Compare the answers of two or three pairs { #discuss }

<!-- 1:42 · 15 min -->

Two or three pairs show their two slopes, the difference with its ±, and
read their two sentences.

**Ask the room:** is Warsaw getting warmer faster than Vilnius?

??? note "Answer"
    Not shown: 0.26 ± 0.16 °C per decade is 1.6 times its ±; a difference
    that size turns up by chance about one time in nine. Both stations are
    clearly warming: Vilnius by five times its ±, Warsaw by almost seven.

**Ask the room:** you add Tallinn (`EN000026038`) to `STATIONS`. Which
rules run?

??? note "Answer"
    `download`, `yearly` and `fit` for Tallinn only, then `all`: three new
    files. Vilnius and Warsaw are up to date. (Tallinn, 1991–2024:
    +0.56 ± 0.12 °C per decade.)

**Ask the room:** a classmate sends you only `results/` from their laptop.
What do you need to check their numbers?

??? note "Answer"
    The `Snakefile`, `scripts/` and `environment.yml`: with them, one
    `snakemake -c 1` downloads the data and makes every result again. The
    results themselves can always be made again.

With the steps written as rules, the `Snakefile` lists where each file
comes from, and `snakemake -c 1` makes all of them again.

---

## Optional, if the room is fast { #optional }

### 9. Kaunas and Tallinn through the same rules { #more-stations }

<!-- — · 10 min -->

Add Kaunas (`LH000026629`) and Tallinn (`EN000026038`) to `STATIONS` and
run `snakemake -c 1`: four slopes from one command.

??? note "One solution"
    ```text
    $ snakemake -c 1
    ...
    $ for f in results/*_fit.txt; do echo "$f: $(cat $f)"; done
    results/EN000026038_fit.txt: 1991-2024, 34 years: +0.56 ± 0.12 °C per decade (scatter 0.68 °C)
    results/LH000026629_fit.txt: 1991-2024, 34 years: +0.58 ± 0.12 °C per decade (scatter 0.66 °C)
    results/LH000026730_fit.txt: 1991-2024, 34 years: +0.55 ± 0.11 °C per decade (scatter 0.64 °C)
    results/PLM00012375_fit.txt: 1991-2024, 34 years: +0.81 ± 0.12 °C per decade (scatter 0.70 °C)
    ```

    Tallinn, Kaunas and Vilnius agree within their ±; Warsaw lies 1.4 to
    1.6 times the ± of a difference above them.

---

## Aims practised

- ♻️ **Reproducibility:** every result is made by a rule from the raw
  files; deleting `results/` and running `snakemake -c 1` makes the same
  numbers again.
- ⚙️ **Automation:** Snakemake finds the order of the steps and runs only
  what is missing or out of date: after a change of the years, two rules of
  five.
- 📁 **Files:** raw data in `data/raw/`, never edited; one script per step;
  every result in `results/`, written by a script and deleted at will.
- 🔧 **Tool-agnostic:** the steps are plain Python scripts that also run
  without Snakemake; the rules only say what each reads and writes.
