# Seminar 9 · Snakemake

**Paired lecture:** 09 Hardware, Fitting, Reproducibility · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Has the warming around the Baltic Sea sped up since 1990, and can one command rebuild the answer for every station?

Everything is typed in VS Code: the files in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). In the blocks, a line that starts with `$` is typed in the terminal,
without the `$`; every other line is what comes back; `...` stands for lines
left out. Snakemake prints a header (date, platform, folders) before its
work; the blocks leave it out.

**If time runs short:** leave out section 5 (adding Reykjavík); Part 3
keeps its 50 minutes.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda and for
      the data. A new `analysis` environment with pandas, Matplotlib,
      Snakemake and Graphviz downloads about 250 MB on Windows and 130 MB
      on a Mac; adding Snakemake and Graphviz to the `analysis` of
      Seminar 8 downloads about 35 MB.
    - **Snakemake comes from bioconda**, a conda channel for science tools
      built on conda-forge: the one package of the course not on
      conda-forge itself. Part 1 adds the channel to the environment
      (`conda config --env --append channels bioconda`), so that
      `environment.yml` names it and rebuilds the environment elsewhere.
      Graphviz (the command `dot`, which draws the workflow) is on
      conda-forge.
    - **No file is handed out.** The workflow downloads the daily records
      of seven stations of NOAA's GHCN-Daily when it runs, 2.7 to 6.1 MB
      each, about 31 MB per laptop: Helsinki-Vantaa `FIE00142080`, Tallinn
      `EN000026038`, Liepāja `LG000026406`, Kaunas `LH000026629`, Vilnius
      `LH000026730`, Warsaw-Okęcie `PLM00012375` and, in section 5,
      Reykjavík `IC000004030`. They are the stations of the region whose
      daily mean temperature (`TAVG`) has every year from 1991 to 2024;
      Riga's stops in 2004, Stockholm's and Oslo's start in 1996.
    - **Terms:** GHCN-Daily, NOAA NCEI, free for research and education
      (WMO Resolution 40); cite Menne et al. 2012, [doi:10.7289/V5D21VHZ](https://doi.org/10.7289/V5D21VHZ),
      accessed 7 December 2026.
    - **The numbers:** every output on this page was printed on 7 December
      2026 with Snakemake 9.27.2, Python 3.14.10, pandas 3.1.2,
      Matplotlib 3.11.2 and Graphviz 14.1.2; the fits use complete years
      up to 2024, so they print the same on the day. Times and the order
      of the jobs differ per run and per laptop. If NOAA's address does
      not answer, show the outputs and figures on this page; a student who
      has the files from a neighbour copies them into `data/raw/` under the
      names the rules use (`data/raw/Vilnius.csv`), and Snakemake skips the
      downloads. Part 3 downloads nothing new. A download gives up after
      60 s.
    - **Tested:** the whole page on Linux, from an empty folder, with an
      environment made by Part 1's lines in conda 26.10. The install
      resolves the same versions for Windows and for macOS (Apple silicon
      and Intel) in a dry run; it has not been run there. Try sections 1
      to 4 on a Windows laptop in Git Bash before the session, `-c 4` and
      `dot` included. If a rule fails on a student's Windows laptop, they
      pair with a neighbour on macOS or Linux; the same page in WSL2 is the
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
   install Snakemake and Graphviz with pandas and Matplotlib for the
   scripts (already there with Seminar 8's environment). At
   `Proceed ([y]/n)?` press `Enter`.

    ```text
    $ conda config --env --append channels bioconda
    $ conda install pandas=3.1 matplotlib-base=3.11 snakemake-minimal=9 graphviz=14
    ...
      added / updated specs:
        - graphviz=14
        - matplotlib-base=3.11
        - pandas=3.1
        - snakemake-minimal=9
    ...
    Proceed ([y]/n)?
    ```

    `--env`: the channel is written into this environment only;
    `--append`: after conda-forge, which keeps the first say.

6. Ask which Snakemake and which Graphviz answer, and write the
   environment into a file.

    ```text
    $ snakemake --version
    9.27.2
    $ dot -V
    dot - graphviz version 14.1.2 (20260126.1125)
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
    dependencies:
      - python=3.14
      - matplotlib-base=3.11
      - graphviz=14
      - pandas=3.1
      - snakemake-minimal=9
    ```

**Check:** `(analysis)` at the start of the prompt, `9.27.2` from
`snakemake --version` and `14.1.2` from `dot -V` (the last numbers may be
higher), and `- bioconda` and `- snakemake-minimal=9` in `environment.yml`.

---

## Part 2 · Showcase { #part-2 }

The lecturer builds one workflow in four steps; the room watches and may
type along. Each step changes the file `Snakefile` (no extension) in
`weather-s09`, and adds a script to `scripts/`.

### 2. One rule downloads any station: a wildcard in the file name { #download }

<!-- 0:12 · 8 min -->

A rule says which file it makes and how; Snakemake runs it only when that
file is missing or out of date. `{station}` in a file name is a wildcard:
Snakemake fills it from the name of the file you ask for. GHCN-Daily, at
NOAA, holds the daily records of weather stations worldwide, one file per
station code; the dictionary `STATIONS` gives each city its code.

`Snakefile`:

```python
STATIONS = {"Helsinki": "FIE00142080", "Tallinn": "EN000026038",
            "Liepaja": "LG000026406", "Kaunas": "LH000026629",
            "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}

rule download:
    output: "data/raw/{station}.csv"
    params: code=lambda wildcards: STATIONS[wildcards.station]
    script: "scripts/download.py"
```

`params: code=...` looks up the station's code for the script. The
city names are written without ā and ę: they become file names.

The script `scripts/download.py` fetches the station's file from NOAA and
writes it to `snakemake.output[0]`, the file the rule makes: the script does
not repeat its name.

??? note "`scripts/download.py`"
    ```python
    import urllib.request

    url = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily"
           f"/access/{snakemake.params.code}.csv")
    with urllib.request.urlopen(url, timeout=60) as answer:       # give up after 60 s
        open(snakemake.output[0], "wb").write(answer.read())
    ```

Ask for Vilnius's file, then ask again.

```text
$ snakemake -c 1 data/raw/Vilnius.csv
...
Job stats:
job         count
--------  -------
download        1
total           1
...
localrule download:
    output: data/raw/Vilnius.csv
    jobid: 0
    reason: Missing output files: data/raw/Vilnius.csv
    wildcards: station=Vilnius
...
1 of 1 steps (100%) done
...
$ snakemake -c 1 data/raw/Vilnius.csv
...
Nothing to be done (all requested files are present and up to date).
```

`-c 1`: use one core.

**Notice:** `wildcards: station=Vilnius`: Snakemake read the station from
the file name; the second run does nothing, the file is there.

**Ask the room:** what does `snakemake -c 1 data/raw/Riga.csv` do?

??? note "Answer"
    The rule matches any name, but the dictionary knows six:

    ```text
    $ snakemake -c 1 data/raw/Riga.csv
    ...
    Error:
      KeyError: 'Riga'
    Wildcards:
      station=Riga
    ```

    Riga is left out on purpose: its daily mean temperature in GHCN-Daily
    stops in 2004.

---

### 3. Six stations through the same rules, four jobs at a time { #yearly }

<!-- 0:20 · 10 min -->

A rule's input is another rule's output: that is how Snakemake knows the
order. A rule `all` at the top, with only an `input:`, asks for the final
files; `expand` writes one name per station.

In `Snakefile`, under `STATIONS`, the years of the fits; above
`rule download`, `rule all`; below it, two new rules:

```python
FIRST, LAST = 1991, 2024                          # the years of the fits

rule all:
    input: expand("results/{station}_fit.csv", station=STATIONS)

rule yearly:
    input: "data/raw/{station}.csv"
    output: "results/{station}_yearly.csv"
    script: "scripts/yearly.py"

rule fit:
    input: "results/{station}_yearly.csv"
    output: "results/{station}_fit.csv"
    params: first=FIRST, last=LAST
    script: "scripts/fit.py"
```

??? note "`Snakefile`, the whole file now"
    ```python
    STATIONS = {"Helsinki": "FIE00142080", "Tallinn": "EN000026038",
                "Liepaja": "LG000026406", "Kaunas": "LH000026629",
                "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}
    FIRST, LAST = 1991, 2024                          # the years of the fits

    rule all:
        input: expand("results/{station}_fit.csv", station=STATIONS)

    rule download:
        output: "data/raw/{station}.csv"
        params: code=lambda wildcards: STATIONS[wildcards.station]
        script: "scripts/download.py"

    rule yearly:
        input: "data/raw/{station}.csv"
        output: "results/{station}_yearly.csv"
        script: "scripts/yearly.py"

    rule fit:
        input: "results/{station}_yearly.csv"
        output: "results/{station}_fit.csv"
        params: first=FIRST, last=LAST
        script: "scripts/fit.py"
    ```

`scripts/yearly.py` makes the mean of each year with at least 350
measured days; `scripts/fit.py` a straight line by least squares with its ±
from the scatter of the years around it, per decade.

??? note "`scripts/yearly.py`"
    ```python
    import pandas as pd

    df = pd.read_csv(snakemake.input[0], usecols=["DATE", "TAVG"], parse_dates=["DATE"])
    df["temp"] = df["TAVG"] / 10                       # the file stores tenths of °C
    by_year = df.groupby(df["DATE"].dt.year)["temp"]
    table = pd.DataFrame({"mean": by_year.mean(), "days": by_year.count()})
    table = table[table["days"] >= 350]                # years with at least 350 measured days
    table.round(3).to_csv(snakemake.output[0], index_label="year")
    ```

??? note "`scripts/fit.py`"
    ```python
    import numpy as np
    import pandas as pd

    first, last = snakemake.params.first, snakemake.params.last
    station = snakemake.wildcards.station
    t = pd.read_csv(snakemake.input[0], index_col="year").loc[first:last]
    x, y = t.index.to_numpy() - first, t["mean"].to_numpy()
    a, b = np.polyfit(x, y, 1)                         # slope per year, intercept
    s = np.sqrt(np.sum((y - (a * x + b)) ** 2) / (len(x) - 2))   # scatter around the line
    sa = s / np.sqrt(np.sum((x - x.mean()) ** 2))      # the slope's ±
    fit = pd.DataFrame({"station": [station], "years": [len(x)],
                        "slope": [10 * a], "error": [10 * sa]})   # °C per decade
    fit.round(2).to_csv(snakemake.output[0], index=False)
    print(f"{station}: {10 * a:+.2f} ± {10 * sa:.2f} °C per decade, {len(x)} years")
    ```

Run it on four cores:

```text
$ snakemake -c 4
...
Job stats:
job         count
--------  -------
download        5
yearly          6
fit             6
all             1
total          18
...
Execute 4 jobs...

[Mon Dec  7 17:01:30 2026]
localrule download:
    output: data/raw/Warsaw.csv
...
[Mon Dec  7 17:01:30 2026]
localrule download:
    output: data/raw/Liepaja.csv
...
[Mon Dec  7 17:01:30 2026]
localrule download:
    output: data/raw/Tallinn.csv
...
[Mon Dec  7 17:01:30 2026]
localrule download:
    output: data/raw/Helsinki.csv
...
[Mon Dec  7 17:01:31 2026]
Finished jobid: 18 (Rule: download)
1 of 18 steps (6%) done
Execute 1 jobs...

[Mon Dec  7 17:01:31 2026]
localrule yearly:
    input: data/raw/Warsaw.csv
    output: results/Warsaw_yearly.csv
...
Warsaw: +0.81 ± 0.12 °C per decade, 34 years
...
Tallinn: +0.56 ± 0.12 °C per decade, 34 years
...
Vilnius: +0.55 ± 0.11 °C per decade, 34 years
...
Helsinki: +0.46 ± 0.12 °C per decade, 34 years
Liepaja: +0.46 ± 0.12 °C per decade, 34 years
...
Kaunas: +0.58 ± 0.12 °C per decade, 34 years
...
18 of 18 steps (100%) done
...
Elapsed time: 0:00:04.108610
$ cat results/Vilnius_fit.csv
station,years,slope,error
Vilnius,34,0.55,0.11
```

`-c 4`: up to four jobs at once. Vilnius is not downloaded again: its file
is there from section 2.

**Notice:** four downloads start in the same second, and Warsaw's yearly
means start as soon as Warsaw's file is in, while the other downloads still
run.

**Ask the room:** the same 18 jobs with `snakemake -c 1`: how long?

??? note "Answer"
    About 11 s on the laptop of this page, against 4 s with `-c 4`. The
    six stations share nothing until the end, so their jobs split across
    the cores; the downloads mostly wait for the network, and four waits
    overlap. The order of the jobs differs from run to run; the results
    do not.

---

### 4. One figure from all stations, and the workflow as a picture { #fit }

<!-- 0:30 · 9 min -->

A rule can read the outputs of every station: `input:` takes lists, named
`yearly=` and `fits=` so the script can tell them apart. In the figure, each
row is a station, each stripe a year, red warmer than the station's own
mean, blue colder; on the right, each slope with its ±.

In `Snakefile`, `rule all` now asks for the figure only:

```python
rule all:
    input: "results/summary.svg"
```

and at the end of the file, a new rule:

```python
rule summary:
    input:
        yearly=expand("results/{station}_yearly.csv", station=STATIONS),
        fits=expand("results/{station}_fit.csv", station=STATIONS)
    output: "results/summary.svg"
    params: first=FIRST, last=LAST
    script: "scripts/summary.py"
```

`scripts/summary.py` draws the stripes of every station on the left and
the slopes with their ± on the right, into `results/summary.svg`.

??? note "`scripts/summary.py`"
    ```python
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    first, last = snakemake.params.first, snakemake.params.last
    fits = pd.concat(pd.read_csv(f) for f in snakemake.input.fits)
    fig, (left, right) = plt.subplots(1, 2, sharey=True, figsize=(9, 3.5),
                                      width_ratios=[3, 1], layout="constrained")
    edges = np.arange(first, last + 2) - 0.5           # one stripe per year
    for row, f in enumerate(snakemake.input.yearly):
        t = pd.read_csv(f, index_col="year")["mean"].reindex(range(first, last + 1))
        stripes = left.pcolormesh(edges, [row - 0.4, row + 0.4], [t - t.mean()],
                                  cmap="RdBu_r", vmin=-2, vmax=2)
    bar = fig.colorbar(stripes, ax=left, location="left", label="°C from the station's mean")
    bar.solids.set(rasterized=False, edgecolor="face")  # a vector colour bar, no seams
    left.set_yticks(range(len(fits)), fits["station"])
    left.invert_yaxis()
    left.set_xlabel("year")
    right.errorbar(fits["slope"], range(len(fits)), xerr=fits["error"], fmt="o", capsize=3)
    right.axvline(0, color="grey", linewidth=0.8)      # zero: no warming
    right.set_xlabel("°C per decade")
    fig.savefig(snakemake.output[0])
    ```

Before running it, ask Snakemake for the workflow as a picture: `--dag`
writes the jobs and their arrows in Graphviz's language, and `dot` draws
them into an SVG file.

```text
$ snakemake --dag | dot -Tsvg > dag.svg
Building DAG of jobs...
```

Open it:

=== "macOS"

    ```text
    $ open dag.svg
    ```

=== "Windows"

    ```text
    $ start dag.svg
    ```

![The jobs of the workflow as boxes with arrows: six columns, one per station from Helsinki to Warsaw, each a dashed download box over a dashed yearly box over a dashed fit box; arrows from every yearly and every fit box meet in one solid box, summary, and an arrow leads from it to a solid box, all](img/s09/dag.svg)

A dashed box is up to date; a solid one will run. Then run it, and open
`results/summary.svg` the same way.

```text
$ snakemake -c 4
...
Job stats:
job        count
-------  -------
summary        1
all            1
total          2
...
localrule summary:
...
    output: results/summary.svg
...
2 of 2 steps (100%) done
```

![Left: six rows of coloured stripes, Helsinki, Tallinn, Liepaja, Kaunas, Vilnius and Warsaw from top to bottom, one stripe per year from 1991 to 2024, from dark blue at 2 °C below the station's mean to dark red at 2 °C above it; the early years are mostly blue, 1996 and 2010 blue in every row, the years since 2018 mostly red. Right: the slope of each station with its error bar, between 0.46 and 0.58 °C per decade, Warsaw at 0.81, every bar far from the grey line at zero](img/s09/stations.svg)

**Notice:** the six columns of the picture never meet until `summary`: the
work splits by station, and only the last step needs all of it.

**Ask the room:** Warsaw's point lies right of the others. Does Warsaw
warm faster than Vilnius?

??? note "Answer"
    Not shown: 0.81 − 0.55 = 0.26 °C per decade, with a ± of
    √(0.12² + 0.11²) = 0.16, so 1.6 times its ±; a difference that size
    turns up by chance about one time in nine. That every station warms is
    shown: each slope is at least 3.8 times its ± from zero (Helsinki and
    Liepāja, 0.46 ± 0.12).

---

### 5. Add a station, and only its jobs and the figure run { #change }

<!-- 0:39 · 8 min -->

Snakemake remembers what made each file: its inputs, parameters and
script. A new station adds new files; the stations already done stay done.

In `Snakefile`, add Reykjavík at the top of `STATIONS` and save:

```python
STATIONS = {"Reykjavik": "IC000004030",
            "Helsinki": "FIE00142080", "Tallinn": "EN000026038",
            "Liepaja": "LG000026406", "Kaunas": "LH000026629",
            "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}
```

First ask what would run (`-n`, a dry run), then run it.

```text
$ snakemake -n
...
Job stats:
job         count
--------  -------
download        1
yearly          1
fit             1
summary         1
all             1
total           5
...
rule summary:
...
    reason: Input files updated by another job: results/Reykjavik_fit.csv, results/Reykjavik_yearly.csv; Set of input files has changed since last execution
...
This was a dry-run (flag -n). The order of jobs does not reflect the order of execution.
$ snakemake -c 4
...
Reykjavik: +0.29 ± 0.09 °C per decade, 34 years
...
5 of 5 steps (100%) done
```

**Notice:** 5 jobs, not 23: Reykjavík's download, yearly means and fit,
then the figure, whose list of inputs has changed. Drawn with `--dag`
before the run, only Reykjavík's column and the bottom are solid.

**Ask the room:** before opening `results/summary.svg`: where will
Reykjavík's point lie, and will its stripes look like the others?

??? note "Answer"
    ![The same figure with Reykjavik as a seventh row at the top: its stripes do not follow the Baltic rows, 2010 is red there and 2020 pale, and its slope, 0.29 °C per decade with the shortest error bar, lies left of all the others](img/s09/stations_reykjavik.svg)

    +0.29 ± 0.09 °C per decade, the slowest of the seven. Its years differ
    from the Baltic ones: 2010, cold around the Baltic, was warm in
    Reykjavík, and 2020, the warmest Baltic year, was ordinary there. An
    island in the North Atlantic has other weather, and the sea around it
    warms more slowly than land. Its ± is the smallest: its years scatter
    least around the line.

---

### 6. Library card { #card }

<!-- 0:47 · 5 min -->

The parts of Snakemake used above, one line each.

| Part | What it does |
|--|--|
| `rule name:` | one step of the workflow |
| `input:`, `output:` | the files a rule reads and writes; an input that is another rule's output sets the order |
| `"data/raw/{station}.csv"`, `snakemake.wildcards.station` | a wildcard: one rule for every station, filled from the file name asked for |
| `expand("results/{station}_fit.csv", station=STATIONS)` | the list of file names, one per station |
| `params: first=FIRST`, `snakemake.params.first` | a value passed to the script; a change reruns the rule |
| `params: code=lambda wildcards: STATIONS[wildcards.station]` | a value that depends on the wildcard: each job gets its own |
| `input: yearly=..., fits=...`, `snakemake.input.fits` | named inputs, read by name in the script |
| `script: "scripts/fit.py"`, `snakemake.input[0]`, `snakemake.output[0]` | the Python file that does the step, and the rule's files inside it |
| `rule all:` with only `input:` | the first rule: what `snakemake` makes when no file is named |
| `snakemake -c 4` | run what is missing or out of date, up to four jobs at once |
| `snakemake -c 1 data/raw/Vilnius.csv` | make this file and what it needs, nothing else |
| `snakemake -n` | a dry run: show what would run, and why |
| `snakemake --dag`, piped into `dot -Tsvg > dag.svg` | the jobs as a picture: dashed up to date, solid to run |

---

## Part 3 · The problem { #part-3 }

### 7. Did the warming speed up after 1990? { #problem }

<!-- 0:52 · 50 min: predict 5, solve 25, check 10, hand in 10 -->

The data: the station files of Part 2, already in `data/raw/` (GHCN-Daily;
terms and citation under "Before the session"); nothing new is downloaded.
The years: 1961 to 1990 against 1991 to 2024, for every station.

Work in pairs. Any tools are allowed, an LLM too; what counts is the
prediction, the checks and the answer in your own words.

1. **Predict**, before any code, on paper: was the warming per decade
   faster after 1990, slower, or the same, and by how much? One reason.
2. **Solve.** Make the years a wildcard, so that one `snakemake -c 4`
   writes a fit per station and per period, and a table of the two slopes
   of each station and their difference with its ±.
3. **Check the machine's work.**
    - By hand, for Vilnius: the difference of its two slopes and the ± of
      the difference, from the two fit files.
    - The years: does each fit say 30 or 34 years? Which stations have
      fewer, and where does the figure of 1961–1990 show why?
    - The rebuild: `snakemake -n` after your change: does any download or
      yearly mean run again? Delete `results/`, run `snakemake -c 4`: the
      same table?
    - Against your prediction: if the answer differs, write why.
4. **Hand in** the difference for Vilnius with its ±, the table of all
   stations, and two sentences in your own words: what it means, and how
   sure it is.

??? tip "Hint 1: the years as a wildcard"
    Write the period into the file name, `"results/{station}_{period}_fit.csv"`,
    with periods such as `"1961-1990"`. In the script, the years come from
    the wildcard:

    ```python
    first, last = map(int, snakemake.wildcards.period.split("-"))
    ```

??? tip "Hint 2: two wildcards in one list, one kept for later"
    ```python
    PERIODS = ["1961-1990", "1991-2024"]

    expand("results/{station}_{period}_fit.csv", station=STATIONS, period=PERIODS)
    ```

    In a rule whose own output has `{period}`, double braces keep it as a
    wildcard while `expand` fills the stations:
    `expand("results/{station}_{{period}}_fit.csv", station=STATIONS)`.

??? tip "Hint 3: the ± of a difference"
    Two independent slopes a₁ ± σ₁ and a₂ ± σ₂: their difference is
    a₂ − a₁ ± √(σ₁² + σ₂²).

??? note "One solution"
    `Snakefile`: `FIRST, LAST` give way to `PERIODS`; `fit` and `summary`
    take the period from the file name, and a new rule `compare` makes the
    table.

    ```python
    STATIONS = {"Reykjavik": "IC000004030",
                "Helsinki": "FIE00142080", "Tallinn": "EN000026038",
                "Liepaja": "LG000026406", "Kaunas": "LH000026629",
                "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}
    PERIODS = ["1961-1990", "1991-2024"]

    rule all:
        input:
            "results/compare.csv",
            expand("results/summary_{period}.svg", period=PERIODS)

    rule download:
        output: "data/raw/{station}.csv"
        params: code=lambda wildcards: STATIONS[wildcards.station]
        script: "scripts/download.py"

    rule yearly:
        input: "data/raw/{station}.csv"
        output: "results/{station}_yearly.csv"
        script: "scripts/yearly.py"

    rule fit:
        input: "results/{station}_yearly.csv"
        output: "results/{station}_{period}_fit.csv"
        script: "scripts/fit.py"

    rule summary:
        input:
            yearly=expand("results/{station}_yearly.csv", station=STATIONS),
            fits=expand("results/{station}_{{period}}_fit.csv", station=STATIONS)
        output: "results/summary_{period}.svg"
        script: "scripts/summary.py"

    rule compare:
        input: expand("results/{station}_{period}_fit.csv", station=STATIONS, period=PERIODS)
        output: "results/compare.csv"
        script: "scripts/compare.py"
    ```

    `scripts/fit.py`: three lines change, the rest stays.

    ```python
    period = snakemake.wildcards.period                # "1961-1990"
    first, last = map(int, period.split("-"))
    ...
    fit = pd.DataFrame({"station": [station], "period": [period], "years": [len(x)],
                        "slope": [10 * a], "error": [10 * sa]})   # °C per decade
    ...
    print(f"{station} {period}: {10 * a:+.2f} ± {10 * sa:.2f} °C per decade, {len(x)} years")
    ```

    `scripts/summary.py`: one line changes.

    ```python
    first, last = map(int, snakemake.wildcards.period.split("-"))
    ```

    `scripts/compare.py`:

    ```python
    import numpy as np
    import pandas as pd

    fits = pd.concat(pd.read_csv(f) for f in snakemake.input)
    t = fits.pivot(index="station", columns="period", values=["slope", "error"])
    before, after = "1961-1990", "1991-2024"
    table = pd.DataFrame({
        "before": t["slope", before], "after": t["slope", after],
        "difference": t["slope", after] - t["slope", before],
        "error": np.sqrt(t["error", before] ** 2 + t["error", after] ** 2)})
    table["ratio"] = table["difference"] / table["error"]   # the difference in units of its ±
    table.round(2).to_csv(snakemake.output[0])
    print(table.round(2))
    ```

    ```text
    $ snakemake -n
    ...
    Job stats:
    job        count
    -------  -------
    fit           14
    compare        1
    summary        2
    all            1
    total         18
    ...
    $ snakemake -c 4
    ...
    Vilnius 1961-1990: +0.14 ± 0.21 °C per decade, 30 years
    ...
    Reykjavik 1961-1990: +0.20 ± 0.30 °C per decade, 16 years
    ...
    Warsaw 1961-1990: +0.29 ± 0.24 °C per decade, 21 years
    ...
    Helsinki 1961-1990: +0.06 ± 0.32 °C per decade, 20 years
    ...
               before  after  difference  error  ratio
    station
    Helsinki     0.06   0.46        0.40   0.34   1.17
    Kaunas       0.18   0.58        0.40   0.24   1.65
    Liepaja      0.29   0.46        0.17   0.24   0.70
    Reykjavik    0.20   0.29        0.09   0.31   0.29
    Tallinn      0.19   0.56        0.37   0.25   1.48
    Vilnius      0.14   0.55        0.41   0.24   1.73
    Warsaw       0.29   0.81        0.52   0.27   1.94
    ...
    ```

    No download and no yearly mean ran: their files and scripts did not
    change. After `rm -r results`, `snakemake -c 4` runs 25 jobs, still
    without a download, and writes the same table.

    By hand, Vilnius: 0.55 − 0.14 = 0.41 °C per decade, ±
    √(0.21² + 0.11²) = 0.24. Reykjavík, Helsinki and Warsaw have fewer than
    30 years before 1990: the figure shows their missing years as gaps.

    ![Seven rows of stripes from 1961 to 1990: Reykjavik's row starts only in 1975, Helsinki's and Warsaw's have a gap from 1964 to 1972, Helsinki's also in 1986; 1987 is dark blue in every Baltic row and 1989 and 1990 red. Right: the seven slopes of 1961 to 1990 between 0.06 and 0.29 °C per decade, with error bars from 0.21 to 0.32 that reach zero or cross it for five of them](img/s09/stations_1961-1990.svg)

    Handed in: *Vilnius warmed by 0.14 ± 0.21 °C per decade from 1961 to
    1990 and by 0.55 ± 0.11 since 1991, a difference of 0.41 ± 0.24, 1.7
    times its ±. Every station's slope is larger after 1990, by 0.09 to
    0.52 °C per decade, but no station alone shows it at twice its ±.*

**If NOAA does not answer in Part 3:** nothing changes; the problem uses
the files of Part 2. A pair without them copies `data/raw/` from a
neighbour.

**With your own project data:** write the steps of your own analysis as
rules, with a wildcard where the same steps run on several files (runs,
samples, detectors): the raw files, one script per step, one output per
script, and a rule `all` that asks for the final result. Then delete the
results and rebuild with `-c 4`.

---

## Part 4 · Show and discuss { #part-4 }

### 8. Compare the answers of two or three pairs { #discuss }

<!-- 1:42 · 15 min -->

Two or three pairs show their table and read their two sentences.

**Ask the room:** did the warming speed up after 1990?

??? note "Answer"
    In every one of the seven stations the slope since 1991 is larger, by
    0.09 to 0.52 °C per decade; each difference is 0.3 to 1.9 times its ±,
    so no station alone settles it.

**Ask the room:** seven stations agree. Is that seven times as sure as
one?

??? note "Answer"
    No. Neighbouring stations share their weather: a cold year is cold in
    all of them, so their slopes rise and fall together. The correlation
    of the yearly means, 1961 to 2024:

    ```pycon
    >>> import pandas as pd
    >>> def yearly(station):
    ...     return pd.read_csv(f"results/{station}_yearly.csv", index_col="year")["mean"].loc[1961:2024]
    ...
    >>> for a, b in [("Vilnius", "Kaunas"), ("Helsinki", "Warsaw"), ("Vilnius", "Reykjavik")]:
    ...     print(a, b, round(yearly(a).corr(yearly(b)), 2))
    ...
    Vilnius Kaunas 0.98
    Helsinki Warsaw 0.87
    Vilnius Reykjavik 0.23
    ```

    The six Baltic stations are close to one measurement made six times.
    Reykjavík, with its own weather, is a second one, and it shows almost
    no change: 0.09 ± 0.31.

**Ask the room:** a classmate sends you only `results/` from their laptop.
What do you need to check their numbers?

??? note "Answer"
    The `Snakefile`, `scripts/` and `environment.yml`: with them, one
    `snakemake -c 4` downloads the data and makes every result again. The
    results themselves can always be made again.

With the steps written as rules, the `Snakefile` lists where each file
comes from, Snakemake runs the stations side by side, and `snakemake -c 4`
makes all of them again.

---

## Optional, if the room is fast { #optional }

### 9. A station of your choice { #more-stations }

<!-- — · 10 min -->

NOAA's list of stations gives each code; add one to `STATIONS` and run.
Klaipėda, as an example:

```text
$ curl -s https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt | grep KLAIPEDA
LH000026509  55.7331   21.0667    6.0    KLAIPEDA                               26509
```

The list is 11 MB. Not every station has a daily mean temperature for
every year: the fit says how many years it found.

??? note "One solution"
    In the `Snakefile` of Part 3, `"Klaipeda": "LH000026509",` added to
    `STATIONS`:

    ```text
    $ snakemake -c 4
    ...
    Klaipeda 1991-2024: +0.50 ± 0.13 °C per decade, 33 years
    Klaipeda 1961-1990: +0.55 ± 0.27 °C per decade, 24 years
    ...
    $ grep Klaipeda results/compare.csv
    Klaipeda,0.55,0.5,-0.05,0.3,-0.17
    ```

    Eight jobs: Klaipėda's download, yearly means and two fits, the table
    and both figures. 1993 has no measured day, and 1961–1963 and
    1970–1972 are missing; with 24 years before 1990, Klaipėda shows no
    speed-up: −0.05 ± 0.30.

---

## Aims practised

- ♻️ **Reproducibility:** raw data in `data/raw/`, never edited; every
  result in `results/` is made by a rule from the raw files, so deleting
  `results/` and running `snakemake -c 4` makes the same numbers again.
- ⚙️ **Automation:** one set of rules runs every station; Snakemake finds
  the order of the steps, runs independent jobs side by side and only what
  is missing or out of date: after adding a station, 5 jobs of 23.
- 🔧 **Tool-agnosticism:** the steps are plain Python scripts that also run
  without Snakemake; the rules only say what each reads and writes.
