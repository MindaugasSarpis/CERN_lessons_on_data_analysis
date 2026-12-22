# Seminar 11 · Snakemake

**Paired lecture:** 11 Reproducible Workflows and Tests · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Has the warming around the Baltic Sea sped up since 1990, and can one command rebuild the answer from an empty folder?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the files in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out. Snakemake prints
a header (date, platform, folders) and a line per job; the blocks leave
most of it out.

**If time runs short:** read section 6's recorded run instead of running it live; Part 3 keeps its 45 minutes.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda and for
      the data. The environment of Part 1 downloads 166 MB, then 15 MB for
      Snakemake, on Linux; Windows and macOS download other builds of the
      same versions. The project's environment (section 9) takes its packages
      from the ones already on the laptop and downloads the rest: 137 MB on
      Linux if there is none.
    - **Snakemake comes from bioconda**, a conda channel for science tools
      built on conda-forge: the one package of the course not on
      conda-forge itself. Part 1 adds the channel to the environment
      (`conda config --env --append channels bioconda`), so that
      `environment.yml` names it. Graphviz (the command `dot`, which draws
      the workflow) is on conda-forge.
    - **No file is handed out.** The workflow downloads every file when it
      runs:
        - GISTEMP v4, NASA GISS, the global monthly temperature,
          `https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv`
          (12 890 bytes): a US government work, no licence named; cite
          GISTEMP Team, GISS Surface Temperature Analysis (GISTEMP),
          version 4, with the date of access, and Lenssen et al. 2024,
          J. Geophys. Res. Atmos. 129, e2023JD040179;
        - HadCRUT5 5.2.0.0, Met Office Hadley Centre and the Climatic
          Research Unit, the global monthly series, the address in
          section 2 (89 710 bytes on 22 December 2026): Open Government
          Licence v3, © British Crown Copyright, Met Office; cite Morice et
          al. 2021, J. Geophys. Res. Atmos. 126, e2019JD032361;
        - the daily records of six stations of NOAA's GHCN-Daily, 2.7 to
          6.1 MB each, about 27 MB: Helsinki-Vantaa `FIE00142080`, Tallinn
          `EN000026038`, Liepāja `LG000026406`, Kaunas `LH000026629`,
          Vilnius `LH000026730`, Warsaw-Okęcie `PLM00012375` (and, in
          section 12, Reykjavík `IC000004030`). They are the stations of
          the region whose daily mean temperature (`TAVG`) has every year
          from 1991 to 2024. A US government work, no licence named; cite
          Menne et al. 2012, [doi:10.7289/V5D21VHZ](https://doi.org/10.7289/V5D21VHZ),
          with the date of access.
    - **The numbers:** every output on this page was printed on 22
      December 2026 with conda 26.11.0, Python 3.14.11, NumPy 2.5.5,
      pandas 3.1.2, Matplotlib 3.11.2, Snakemake 9.27.2 and Graphviz
      14.1.2. The station fits use complete years up to 2024, so they print
      the same on the day; the two global trends of section 2 move in their
      last digit when NASA or the Met Office add a month. Times and the
      order of the jobs differ per run and per laptop.
    - **If an address does not answer:** `data.giss.nasa.gov` did not
      answer from a workstation on 17 December 2026, twice, and did on 22
      December. If it does not answer in the room, read section 2's
      recorded run and go on with section 3: the stations come from
      another host. A student without the station files copies them from a
      neighbour into `data/raw/` under the names the rules use
      (`data/raw/Vilnius.csv`); Snakemake then skips the downloads. A
      download gives up after 60 s.
    - **Section 6** needs one coding agent that can read and change the
      files of a folder (VS Code's chat in agent mode, or the one the room
      uses).
    - **Tested:** the whole page on Linux, from an empty folder, with an
      environment made by Part 1's lines in conda 26.11.0; the lines of
      sections 9 and 11 on a small project of four scripts. Not yet run on
      Windows or macOS: try sections 1 to 5 on a Windows laptop in Git Bash
      before the session, `-c 4` and `dot` included, and write the date
      here. If a rule fails on a student's Windows laptop, they pair with a
      neighbour on macOS or Linux; the same page in WSL2 is the fallback for
      the next session.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell).

---

## Part 1 · Set up { #part-1 }

### 1. A new folder under Git, and the environment `analysis` with Snakemake { #start }

<!-- 0:00 · 12 min -->

Snakemake runs an analysis written as rules: each rule names its input files, its output file and the script that makes one from the other.

1. In VS Code, **View** > **Terminal**. Make the folder, with a folder
   `scripts` in it, go into it and put it under Git.

    ```text
    $ mkdir -p ~/workflow-seminar/scripts
    $ cd ~/workflow-seminar
    $ git init
    Initialized empty Git repository in /Users/smilte/workflow-seminar/.git/
    ```

2. **File** > **Open Folder...** > `workflow-seminar` (in your home
   folder) > **Open**, then **View** > **Terminal**. The Explorer shows
   `scripts`.

3. Make `analysis` with Python, pandas, Matplotlib and Graphviz from
   conda-forge. `--yes` answers conda's questions: an older `analysis` on
   this laptop is replaced. A few minutes.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 pandas=3.1 matplotlib-base=3.11 graphviz=14 --yes
    ...
    #     $ conda activate analysis
    ```

4. Switch it on, add the channel bioconda to this environment, after
   conda-forge, and install Snakemake from it.

    ```text
    $ conda activate analysis
    $ conda config --env --append channels bioconda
    $ conda install snakemake-minimal=9 --yes
    Channels:
     - conda-forge
     - bioconda
    ...
    ```

    `--env`: the channel is written into this environment only;
    `--append`: after conda-forge, which keeps the first say.

5. Ask which Snakemake and which Graphviz answer, and write the
   environment into a file.

    ```text
    $ snakemake --version
    9.27.2
    $ dot -V
    dot - graphviz version 14.1.2 (20260126.1125)
    $ conda env export --from-history > environment.yml
    ```

6. Click `environment.yml` in the Explorer, delete its last line,
   `prefix: ...` (a folder on this laptop), and save (`Ctrl+S`, macOS
   `Cmd+S`). The packages may stand in another order.

    ```yaml title="environment.yml"
    name: analysis
    channels:
      - conda-forge
      - bioconda
    dependencies:
      - python=3.14
      - pandas=3.1
      - graphviz=14
      - matplotlib-base=3.11
      - snakemake-minimal=9
    ```

7. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**): the log of what a chat tool did for you and how you checked
   it, one entry of four lines per result, which begin `- Tool:`,
   `- Predicted:`, `- Verified:`, `- Validated:`.

**Check:** `(analysis)` at the start of the prompt, `9.27.2` and `14.1.2` printed (the last numbers may be higher), and `- bioconda` in `environment.yml`.

---

## Part 2 · Showcase { #part-2 }

The lecturer builds one workflow in four steps, then hands it to a machine; the room watches and may type along. Each step changes the file `Snakefile` (no extension) and adds scripts to `scripts/`.

### 2. The lecture's chain as three rules { #chain }

<!-- 0:12 · 8 min -->

A rule names its input, its output and its script; `{team}` in a file name is a wildcard, filled from the name of the file asked for, so one rule downloads both teams' files.

`Snakefile`:

```python
TEAMS = {"gistemp": "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv",
         "hadcrut5": "https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/"
                     "diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv"}

rule download:
    output: "data/raw/{name}.csv"
    params: url=lambda wildcards: TEAMS[wildcards.name]
    script: "scripts/download.py"

rule anomalies:
    input: "data/raw/{team}.csv"
    output: "results/{team}_anomalies.csv"
    script: "scripts/anomalies.py"

rule trend:
    input: expand("results/{team}_anomalies.csv", team=TEAMS)
    output: "results/trends.txt"
    script: "scripts/trend.py"
```

`params: url=...` looks up the address for the script; `expand` writes one
file name per team. In each script, `snakemake.input[0]` and
`snakemake.output[0]` are the rule's files: the script does not repeat
their names.

??? note "`scripts/download.py`"
    ```python
    import urllib.request

    with urllib.request.urlopen(snakemake.params.url, timeout=60) as answer:   # give up after 60 s
        data = answer.read()
    open(snakemake.output[0], "wb").write(data)
    print(f"{snakemake.wildcards.name}: {len(data)} bytes")
    ```

??? note "`scripts/anomalies.py`: complete years, each minus its mean over 1961–1990"
    ```python
    import pandas as pd

    if snakemake.wildcards.team == "gistemp":     # a title line, then Year,Jan,...,Dec; *** = missing
        t = pd.read_csv(snakemake.input[0], skiprows=1, na_values="***", index_col="Year")
        months = t.loc[:, "Jan":"Dec"]
        year = pd.DataFrame({"mean": months.mean(axis=1), "months": months.count(axis=1)})
    else:                                         # Time 1850-01, Anomaly (deg C)
        t = pd.read_csv(snakemake.input[0])
        by_year = t.groupby(t["Time"].str[:4].astype(int))["Anomaly (deg C)"]
        year = pd.DataFrame({"mean": by_year.mean(), "months": by_year.count()})
    year = year[year["months"] == 12]             # complete years only
    offset = year.loc[1961:1990, "mean"].mean()   # the mean of 1961-1990 becomes zero
    anomaly = (year["mean"] - offset).round(4).rename("anomaly")
    anomaly.to_csv(snakemake.output[0], index_label="year")
    print(f"{snakemake.wildcards.team}: {len(year)} years, {offset:.3f} °C subtracted")
    ```

??? note "`scripts/line.py`: the least-squares line, used by every fit of the page"
    ```python
    import numpy as np


    def fit(years, values):
        """The least-squares line: its slope and the slope's ±, in °C per decade."""
        x, y = np.asarray(years, dtype=float), np.asarray(values, dtype=float)
        a, b = np.polyfit(x, y, 1)                               # slope per year, intercept
        s = np.sqrt(np.sum((y - (a * x + b)) ** 2) / (len(x) - 2))   # scatter around the line
        return 10 * a, 10 * s / np.sqrt(np.sum((x - x.mean()) ** 2))
    ```

??? note "`scripts/trend.py`"
    ```python
    import pandas as pd
    from line import fit

    lines = []
    for path in snakemake.input:
        t = pd.read_csv(path, index_col="year").loc[1970:2025]
        slope, error = fit(t.index, t["anomaly"])
        lines.append(f"{path}: {slope:+.4f} ± {error:.4f} °C per decade, {len(t)} years")
    open(snakemake.output[0], "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    ```

Ask for the last file, on two cores (`-c 2`):

```text
$ snakemake -c 2 results/trends.txt
...
Job stats:
job          count
---------  -------
download         2
anomalies        2
trend            1
total            5
...
hadcrut5: 89710 bytes
...
gistemp: 12890 bytes
...
gistemp: 146 years, 0.099 °C subtracted
hadcrut5: 176 years, 0.008 °C subtracted
...
results/gistemp_anomalies.csv: +0.2020 ± 0.0087 °C per decade, 56 years
results/hadcrut5_anomalies.csv: +0.2067 ± 0.0086 °C per decade, 56 years
...
5 of 5 steps (100%) done
```

The lecture's chain read GISTEMP's yearly column, rounded to 0.01 °C, and
printed +0.2021; the mean of the twelve months moves the fourth digit.

**Notice:** the two downloads start in the same second; `trend` waits for both `anomalies` jobs.

**Ask the room:** which rules can run at the same time, and which must wait?

??? note "Answer"
    The two downloads share nothing, so they run side by side, and so do
    the two `anomalies` jobs, each as soon as its own file is in. `trend`
    needs both anomaly files: it runs last, alone. Snakemake reads this
    from the file names, not from the order of the rules in the file.

??? note "Recorded run, if `data.giss.nasa.gov` does not answer"
    22 December 2026, Linux, the lines above: `hadcrut5: 89710 bytes`,
    `gistemp: 12890 bytes` (the same bytes as the copy of 17 December 2026,
    sha256 `013cf13e…`), five jobs, `+0.2020 ± 0.0087` and
    `+0.2067 ± 0.0086 °C per decade`, the offsets 0.099 and 0.008 °C. Read
    it, then go on with section 3.

---

### 3. One rule downloads any station { #download }

<!-- 0:20 · 6 min -->

GHCN-Daily, at NOAA, keeps one file per weather station at one address plus the station's code; the dictionary of addresses grows, the rule stays.

In `Snakefile`, under `TEAMS`, the stations and one dictionary of every
address; in `rule download`, `TEAMS` becomes `ADDRESSES`. `{city: ... for
city, code in STATIONS.items()}` builds a dictionary in one line, one pair
per station; `|` joins two dictionaries.

```python
GHCN = "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/"
STATIONS = {"Helsinki": "FIE00142080", "Tallinn": "EN000026038",
            "Liepaja": "LG000026406", "Kaunas": "LH000026629",
            "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}
ADDRESSES = TEAMS | {city: GHCN + code + ".csv" for city, code in STATIONS.items()}

rule download:
    output: "data/raw/{name}.csv"
    params: url=lambda wildcards: ADDRESSES[wildcards.name]
    script: "scripts/download.py"
```

The city names are written without ā and ę: they become file names. Ask
for Vilnius's file, then ask again, then ask for the trends again.

```text
$ snakemake -c 1 data/raw/Vilnius.csv
...
localrule download:
    output: data/raw/Vilnius.csv
    reason: Missing output files: data/raw/Vilnius.csv
    wildcards: name=Vilnius
...
Vilnius: 6119696 bytes
...
1 of 1 steps (100%) done
$ snakemake -c 1 data/raw/Vilnius.csv
...
Nothing to be done (all requested files are present and up to date).
$ snakemake -c 2 results/trends.txt
...
Nothing to be done (all requested files are present and up to date).
```

**Notice:** `wildcards: name=Vilnius`: Snakemake read the station from the file name; the `Snakefile` changed, the teams' files did not, and nothing of them runs again.

**Ask the room:** what does `snakemake -c 1 data/raw/Riga.csv` do?

??? note "Answer"
    The rule matches any name, but the dictionary knows eight:

    ```text
    $ snakemake -c 1 data/raw/Riga.csv
    ...
    InputFunctionException in rule download in file ".../workflow-seminar/Snakefile", line 10:
    Error:
      KeyError: 'Riga'
    Wildcards:
      name=Riga
    ```

    Riga is left out on purpose: its daily mean temperature in GHCN-Daily
    stops in 2004.

---

### 4. Six stations through the same rules, and the workflow as a picture { #stations }

<!-- 0:26 · 10 min -->

A rule's input is another rule's output: that is how Snakemake knows the order; a rule `all` at the top, with only an `input:`, names the final file.

In `Snakefile`, under `ADDRESSES`, the years of the fits and `rule all`
(above `rule download`); at the end, three new rules:

```python
FIRST, LAST = 1991, 2024                          # the years of the station fits

rule all:
    input: "results/summary.svg"
```

```python
rule yearly:
    input: "data/raw/{station}.csv"
    output: "results/{station}_yearly.csv"
    script: "scripts/yearly.py"

rule fit:
    input: "results/{station}_yearly.csv"
    output: "results/{station}_fit.csv"
    params: first=FIRST, last=LAST
    script: "scripts/fit.py"

rule summary:
    input:
        yearly=expand("results/{station}_yearly.csv", station=STATIONS),
        fits=expand("results/{station}_fit.csv", station=STATIONS)
    output: "results/summary.svg"
    params: first=FIRST, last=LAST
    script: "scripts/summary.py"
```

`scripts/yearly.py` makes the mean of each year with at least 350 measured
days; `scripts/fit.py` the line of section 2's `line.py` through the years
1991 to 2024; `scripts/summary.py` the figure: a row of stripes per
station, one stripe per year, red warmer than the station's own mean, blue
colder, and on the right each slope with its ±.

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
    import pandas as pd
    from line import fit

    first, last = snakemake.params.first, snakemake.params.last
    station = snakemake.wildcards.station
    t = pd.read_csv(snakemake.input[0], index_col="year").loc[first:last]
    slope, error = fit(t.index, t["mean"])
    table = pd.DataFrame({"station": [station], "years": [len(t)],
                          "slope": [slope], "error": [error]})   # °C per decade
    table.round(2).to_csv(snakemake.output[0], index=False)
    print(f"{station}: {slope:+.2f} ± {error:.2f} °C per decade, {len(t)} years")
    ```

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

Before running it, ask for the workflow as a picture: `--dag` writes the
jobs and their arrows in Graphviz's language, and `dot` draws them.

```text
$ snakemake --dag | dot -Tsvg > dag.svg
Building DAG of jobs...
```

Open it (macOS `open dag.svg`, Windows `start dag.svg`):

![The jobs of the workflow as boxes with arrows: six columns, one per station from Helsinki to Warsaw, each a download box over a yearly box over a fit box; Vilnius's download box is dashed, every other box solid; arrows from every yearly and every fit box meet in one box, summary, and an arrow leads from it to a box all](img/s12/dag.svg)

A dashed box is up to date: only Vilnius's download, from section 3. Then
run it on four cores.

```text
$ snakemake -c 4
...
Job stats:
job         count
--------  -------
download        5
yearly          6
fit             6
summary         1
all             1
total          19
...
Execute 4 jobs...
...
Warsaw: +0.81 ± 0.12 °C per decade, 34 years
Kaunas: +0.58 ± 0.12 °C per decade, 34 years
Helsinki: +0.46 ± 0.12 °C per decade, 34 years
Vilnius: +0.55 ± 0.11 °C per decade, 34 years
Tallinn: +0.56 ± 0.12 °C per decade, 34 years
Liepaja: +0.46 ± 0.12 °C per decade, 34 years
...
19 of 19 steps (100%) done
...
Elapsed time: 0:00:10.405757
```

![Left: six rows of coloured stripes, Helsinki, Tallinn, Liepaja, Kaunas, Vilnius and Warsaw from top to bottom, one stripe per year from 1991 to 2024, from dark blue at 2 °C below the station's mean to dark red at 2 °C above it; the early years mostly blue, 1996 and 2010 blue in every row, the years since 2018 mostly red. Right: the slope of each station with its error bar, between 0.46 and 0.58 °C per decade, Warsaw at 0.81, every bar far from the grey line at zero](img/s12/stations.svg)

**Notice:** the six columns of the picture never meet until `summary`: the work splits by station, and only the last step needs all of it.

**Ask the room:** Warsaw's point lies right of the others. Does Warsaw warm faster than Vilnius?

??? note "Answer"
    Yes, from 1991 to 2024. As two independent slopes it would not show:
    0.81 − 0.55 = 0.26 °C per decade with a ± of √(0.12² + 0.11²) = 0.16,
    1.6 times its ±. But the two fits use the same 34 years, and a warm
    year is warm in both cities (the distances of the two stations' years
    from their own lines have r = 0.93), so the squares do not add.
    Subtract year by year, then fit the line to the differences:

    ```pycon
    >>> import sys; sys.path.append("scripts")
    >>> import pandas as pd
    >>> from line import fit
    >>> def yearly(station):
    ...     return pd.read_csv(f"results/{station}_yearly.csv", index_col="year")["mean"].loc[1991:2024]
    ...
    >>> d = yearly("Warsaw") - yearly("Vilnius")
    >>> slope, error = fit(d.index, d)
    >>> print(f"{slope:+.2f} ± {error:.2f} °C per decade, {len(d)} years")
    +0.26 ± 0.05 °C per decade, 34 years
    ```

    The same 0.26, now 5.6 times its ±. The fit shows that the difference
    of the two records grows; it cannot say whether the cause is the
    climate or a change at one station. That every station warms is shown
    as well: each slope is at least 3.8 times its ± from zero (Helsinki
    and Liepāja, 0.46 ± 0.12).

---

### 5. A test as the last rule, and the versions written down { #test }

<!-- 0:36 · 8 min -->

A test is a script that stops with an error when a known answer comes out wrong; as a rule, it stops the whole run.

`scripts/test_fit.py`, two tests: a series made to rise 0.20 °C per decade
must give 0.20, and Vilnius's slope of section 4 must stay 0.55.

```python
import pandas as pd
from line import fit

years = list(range(1991, 2025))
slope, error = fit(years, [0.02 * (y - 1991) for y in years])   # 0.20 °C per decade exactly
assert abs(slope - 0.20) <= 1e-9, slope

t = pd.read_csv(snakemake.input.vilnius, index_col="year").loc[1991:2024]
slope, error = fit(t.index, t["mean"])
assert abs(slope - 0.55) <= 0.005, slope                        # the slope of section 4

open(snakemake.output[0], "w").write("2 tests passed\n")
print("2 tests passed")
```

In `Snakefile`, `rule all` asks for the test too, and the rule comes at
the end; `line.py` is its input, so a change to it runs the test again.

```python
rule all:
    input: "results/summary.svg", "results/tests.txt"
```

```python
rule test:
    input: "scripts/line.py", vilnius="results/Vilnius_yearly.csv"
    output: "results/tests.txt"
    script: "scripts/test_fit.py"
```

```text
$ snakemake -c 4
...
2 tests passed
...
2 of 2 steps (100%) done
```

Now break `line.py` once: in its last line, `return 10 * a, ...` becomes
`return a, ...` (the slope per year, not per decade). Save and run.

```text
$ snakemake -c 4
...
    reason: Updated input files: scripts/line.py
Traceback (most recent call last):
  File ".../test_fit.py", line 9, in <module>
    assert abs(slope - 0.20) <= 1e-9, slope
           ^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 0.02000000000000023
...
Exiting because a job execution failed. Look above for error messages
...
WorkflowError:
At least one job did not complete successfully.
```

Put the `10 * ` back; `snakemake -c 4` prints `2 tests passed` again. Then
ask conda for the exact versions in the environment:

```text
$ conda list "^(python|pandas|matplotlib-base|graphviz|snakemake-minimal)$"
...
# Name                     Version          Build               Channel
graphviz                   14.1.2           h8b86629_0          conda-forge
matplotlib-base            3.11.2           py314h9124352_2     conda-forge
pandas                     3.1.2            np2py314h9e1d7c2_1  conda-forge
python                     3.14.11          heae1dce_100_cp314  conda-forge
snakemake-minimal          9.27.2           pyhdfd78af_0        bioconda
```

and write them into `environment.yml` (the builds, the third column,
differ per system, so they stay out):

```yaml title="environment.yml"
name: analysis
channels:
  - conda-forge
  - bioconda
dependencies:
  - python=3.14.11
  - pandas=3.1.2
  - graphviz=14.1.2
  - matplotlib-base=3.11.2
  - snakemake-minimal=9.27.2
```

**Notice:** the broken `line.py` stopped the run at the test; the six `fit` jobs did not run again.

**Ask the room:** the fits use `line.py` too. Did the broken version reach `results/Vilnius_fit.csv`?

??? note "Answer"
    No, and that is a gap, not a safeguard: `line.py` is an input of
    `rule test` only, so Snakemake saw no reason to rerun the fits. Had the
    test not been there, the fits would have stayed on the old `line.py`
    while the file on disk said something else. The fix: name
    `"scripts/line.py"` as an input of every rule whose script imports it.

---

### 6. The machine check, live: "Make this analysis reproducible" { #machine-check }

<!-- 0:44 · 8 min -->

A machine's claim that something is reproducible is checked the way the lecture checks any result: in a fresh clone, from its own instructions.

1. Open the coding agent in `workflow-seminar` and give it one line:
   *Make this analysis reproducible.* Read its list of changes aloud.
2. Commit what it left, clone it into a new folder, make an environment
   from its file, and run its one command.

    ```text
    $ git add -A
    $ git commit -m "Made reproducible by the agent"
    $ git clone . ../check
    $ cd ../check
    $ conda env create -f environment.yml -n check --yes
    $ conda activate check
    ```

    then the command it named.
3. The room lists, on the board, what stops or what is not what it
   seems.

**Notice:** the agent's own words say how it tested; the clone says what is true.

**Ask the room:** which line of its answer would you check first, and how?

??? note "Recorded run, 22 December 2026 (Claude, started by a coding tool, with file and shell access; one session)"
    How the session was started: [how the runs were made](../checks.md#runs).

    **What it said:** it added `run.sh` (the one command), `README.md`,
    `.gitignore` (`.snakemake/`, `__pycache__/`), `data/raw.sha256` (the
    fingerprint of each of the 8 raw files), `scripts/checksums.py` and
    `scripts/verify_raw.py`; it changed `Snakefile` (`rule all` now also
    asks for `results/trends.txt` and a new rule `verify_raw`),
    `scripts/download.py` (stops if a download differs from its
    fingerprint) and `scripts/summary.py` (fixed ids and no date inside
    the SVG, so two runs give the same bytes). "I tested it with
    `~/micromamba/envs/p12sem`, which has the same package versions as
    `environment.yml`, not by creating a fresh `analysis` environment. I
    did not make any git commits."

    **What the clone did:** `./run.sh` ran 27 jobs and exited 0 with the
    same numbers (+0.2020 and +0.2067; Vilnius +0.55 ± 0.11;
    `2 tests passed`). The room's list:

    - **It ran in another environment.** `run.sh` calls
      `conda run -n analysis` whenever the active environment is not named
      `analysis`: the environment `check`, made from the file, was never
      used.
    - **On a laptop that also has micromamba**, `run.sh` picks it first
      and stops: `critical libmamba The given prefix does not exist`.
    - **The data and the results went into Git**, about 27 MB:
      `.gitignore` leaves out neither `data/` nor `results/`. The clone
      downloaded all eight files again anyway
      (`reason: Code has changed since last execution`).
    - **The fingerprints stop the rebuild the day a file grows.** NOAA adds
      days to the station files: with one fingerprint changed, the run
      stops at the download with `Vilnius.csv: the data differ from the
      pinned snapshot in data/raw.sha256`. Pinning the data is right; the
      copy that was pinned has to be kept somewhere a fresh clone finds it.
    - **Its test was its own environment**, as it said: the one claim the
      clone had to check.

    Not seen in this run: an absolute path, an install without versions
    (the pins of section 5 were already there), a file left out of Git.

---

### 7. Library card { #card }

<!-- 0:52 · read during Part 3 -->

The parts of Snakemake and conda used above, one line each.

| Part | What it does |
|--|--|
| `rule name:` | one step of the workflow |
| `input:`, `output:` | the files a rule reads and writes; an input that is another rule's output sets the order |
| `"data/raw/{name}.csv"`, `snakemake.wildcards.name` | a wildcard: one rule for every name, filled from the file name asked for |
| `expand("results/{station}_fit.csv", station=STATIONS)` | the list of file names, one per station |
| `params: url=lambda wildcards: ADDRESSES[wildcards.name]` | a value that depends on the wildcard: each job gets its own |
| `input: yearly=..., fits=...`, `snakemake.input.fits` | named inputs, read by name in the script |
| `script: "scripts/fit.py"`, `snakemake.input[0]`, `snakemake.output[0]` | the Python file that does the step, and the rule's files inside it |
| `rule all:` with only `input:` | the first rule: what `snakemake` makes when no file is named |
| `rule test:` in `rule all` | a test as a step: a failed `assert` stops the run |
| `snakemake -c 4` | run what is missing or out of date, up to four jobs at once |
| `snakemake -c 1 data/raw/Vilnius.csv` | make this file and what it needs, nothing else |
| `snakemake -n` | a dry run: show what would run, and why |
| `snakemake --dag \| dot -Tsvg > dag.svg` | the jobs as a picture: dashed up to date, solid to run |
| `conda config --env --append channels bioconda` | a second channel, for this environment only |
| `conda list "^(python\|pandas)$"`, `- pandas=3.1.2` | the exact versions, written into `environment.yml` |

---

## Part 3 · The problem { #part-3 }

### 8. Did the warming speed up after 1990? { #problem }

<!-- 0:52 · 45 min: predict 5, solve 20, check 12, hand in 8 -->

The data: the six station files of Part 2, already in `data/raw/`
(GHCN-Daily; terms and citation under "Before the session"). The years:
1961 to 1990 against 1991 to 2024, for every station.

Work in pairs. Any tools are allowed, an LLM too; what counts is the
prediction, the checks and the answer in your own words.

1. **Predict** (5 min), on paper, before any code: was the warming per
   decade faster after 1990, slower, or the same, and by how much? One
   reason.
2. **Solve** (20 min). Make the years a wildcard, so that one
   `snakemake -c 4` writes a fit per station and per period, and a table
   of the two slopes of each station and their difference with its ±.
3. **Check the machine's work** (12 min).
    - **Verify**, the result against its specification:
        - By hand, for Vilnius: the difference of its two slopes and the ±
          of the difference, from the two fit files.
        - One test with a known answer for the new step, seen to fail once
          (break the code, run, put it back).
        - `rm -r results`, then `snakemake -c 4`: the same table?
        - A `.gitignore` with `data/`, `results/`, `.snakemake/` and
          `__pycache__/`; a commit; `git clone . ../check`; in it,
          `snakemake -c 4`: the same number for Vilnius?
    - **Validate**, the specification against the question:
      read off your table: does the difference have the sign you predicted,
      for Vilnius and for the other five stations?

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (8 min): the `Snakefile` with `scripts/`, the pinned
   `environment.yml`, one result line (the Vilnius difference with its ±),
   and the entry in `AI_USE.md`. Its line `Verified:` names the fresh clone
   rebuilt by `snakemake -c 4` and the Vilnius difference it printed, equal
   to the one by hand.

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

??? tip "Hint 3: the ± of a difference, and a known answer for it"
    Two independent slopes a₁ ± σ₁ and a₂ ± σ₂ (two periods share no year):
    their difference is a₂ − a₁ ± √(σ₁² + σ₂²). With σ₁ = 0.3 and σ₂ = 0.4
    the ± is 0.5 (a 3-4-5 triangle): a test whose answer is known without a
    computer.

??? note "One solution"
    `Snakefile`: `FIRST, LAST` give way to `PERIODS`; `fit` and `summary`
    take the period from the file name; a new rule `compare` makes the
    table. The rules `download`, `anomalies`, `trend`, `yearly` and `test`
    stay as they are.

    ```python
    PERIODS = ["1961-1990", "1991-2024"]

    rule all:
        input:
            "results/compare.csv", "results/tests.txt",
            expand("results/summary_{period}.svg", period=PERIODS)
    ...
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

    `scripts/fit.py`: four lines change.

    ```python
    period = snakemake.wildcards.period                # "1961-1990"
    first, last = map(int, period.split("-"))
    ...
    table = pd.DataFrame({"station": [station], "period": [period], "years": [len(t)],
    ...
    print(f"{station} {period}: {slope:+.2f} ± {error:.2f} °C per decade, {len(t)} years")
    ```

    `scripts/summary.py`: one line changes.

    ```python
    first, last = map(int, snakemake.wildcards.period.split("-"))
    ```

    `scripts/line.py`, at the end:

    ```python
    def difference(a1, s1, a2, s2):
        """The difference a2 - a1 of two independent slopes, and its ±."""
        return a2 - a1, np.sqrt(s1 ** 2 + s2 ** 2)
    ```

    `scripts/compare.py`:

    ```python
    import pandas as pd
    from line import difference

    fits = pd.concat(pd.read_csv(f) for f in snakemake.input)
    t = fits.pivot(index="station", columns="period", values=["slope", "error"])
    before, after = "1961-1990", "1991-2024"
    diff, error = difference(t["slope", before], t["error", before], t["slope", after], t["error", after])
    table = pd.DataFrame({"before": t["slope", before], "after": t["slope", after],
                          "difference": diff, "error": error})
    table["ratio"] = table["difference"] / table["error"]   # the difference in units of its ±
    table.round(2).to_csv(snakemake.output[0])
    print(table.round(2))
    ```

    `scripts/test_fit.py`: `from line import difference, fit`, a third
    test before the last two lines, and `3 tests passed`.

    ```python
    d, e = difference(0.10, 0.30, 0.60, 0.40)       # 0.3, 0.4 and 0.5: a 3-4-5 triangle
    assert abs(d - 0.50) <= 1e-9 and abs(e - 0.50) <= 1e-9, (d, e)
    ```

    ```text
    $ snakemake -n
    ...
    job        count
    -------  -------
    fit           12
    test           1
    compare        1
    summary        2
    all            1
    total         17
    ...
    $ snakemake -c 4
    ...
    Helsinki 1961-1990: +0.06 ± 0.32 °C per decade, 20 years
    3 tests passed
    Tallinn 1961-1990: +0.19 ± 0.22 °C per decade, 30 years
    Warsaw 1961-1990: +0.29 ± 0.24 °C per decade, 21 years
    ...
    Vilnius 1961-1990: +0.14 ± 0.21 °C per decade, 30 years
    ...
              before  after  difference  error  ratio
    station
    Helsinki    0.06   0.46        0.40   0.34   1.17
    Kaunas      0.18   0.58        0.40   0.24   1.65
    Liepaja     0.29   0.46        0.17   0.24   0.70
    Tallinn     0.19   0.56        0.37   0.25   1.48
    Vilnius     0.14   0.55        0.41   0.24   1.73
    Warsaw      0.29   0.81        0.52   0.27   1.94
    ...
    17 of 17 steps (100%) done
    ```

    No download and no yearly mean ran: their files and scripts did not
    change. The test runs again because `line.py` changed.

    **The test seen to fail:** with `s1 + s2` in place of
    `np.sqrt(s1 ** 2 + s2 ** 2)`:

    ```text
    $ snakemake -c 4
    ...
    AssertionError: (0.5, 0.7)
    ...
    ```

    **The rebuild:** `rm -r results`, `snakemake -c 4`: 23 jobs, no
    download, the same `results/compare.csv` byte for byte.

    **The fresh clone:**

    ```text
    $ printf "data/\nresults/\n.snakemake/\n__pycache__/\n" > .gitignore
    $ git add -A
    $ git commit -m "Fits per period, the table, three tests"
    $ git clone . ../check
    $ cd ../check
    $ ls
    AI_USE.md  dag.svg  environment.yml  scripts  Snakefile
    $ snakemake -c 4
    ...
    job         count
    --------  -------
    download        6
    yearly          6
    fit            12
    test            1
    compare         1
    summary         2
    all             1
    total          29
    ...
    $ grep Vilnius results/compare.csv
    Vilnius,0.14,0.55,0.41,0.24,1.73
    ```

    By hand, Vilnius: 0.55 − 0.14 = 0.41 °C per decade, ±
    √(0.21² + 0.11²) = 0.24. Helsinki and Warsaw have fewer than 30 years
    before 1990: the figure shows their missing years as gaps.

    ![Six rows of stripes from 1961 to 1990: Helsinki's and Warsaw's rows have a gap from 1964 to 1972, Helsinki's also in 1986; 1987 is dark blue in every row and 1989 and 1990 red. Right: the six slopes of 1961 to 1990 between 0.06 and 0.29 °C per decade, with error bars from 0.21 to 0.32 that cross zero for four of them (all but Liepaja and Warsaw)](img/s12/stations_1961-1990.svg)

    Handed in: *Vilnius warmed by 0.14 ± 0.21 °C per decade from 1961 to
    1990 and by 0.55 ± 0.11 since 1991, a difference of 0.41 ± 0.24, 1.7
    times its ±. Every station's slope is larger after 1990, by 0.17 to
    0.52 °C per decade, but no station alone shows it at twice its ±.*

**If NOAA does not answer in Part 3:** the problem uses the files of Part
2; only the fresh clone downloads again. A pair without them copies
`data/raw/` from a neighbour, and in the clone copies them into
`data/raw/` before `snakemake -c 4`.

**With your own project data:** write the steps of your own analysis as
rules, with a wildcard where the same steps run on several files (runs,
samples, detectors), one test with a known answer as the last rule, and a
rule `all` that asks for the final result. Then clone it and rebuild it
with `-c 4`.

---

## Part 4 · Show, discuss, and the project step { #part-4 }

### 9. Your project's environment, made from its file { #project-env }

<!-- 1:37 · 3 min -->

`analysis` is replaced at almost every seminar; your project keeps an environment of its own, `project`, made from the file in its repository.

1. In the terminal, `cd` into the project's folder and open its
   `environment.yml`. Under `dependencies:` stands every package that the
   project's scripts import. The file below lists those of Seminars 6 to 9;
   no `environment.yml` in the project yet: type this one.

    ```yaml title="environment.yml, in the project's folder"
    name: project
    channels:
      - conda-forge
    dependencies:
      - python=3.14
      - numpy=2.5
      - pandas=3.1
      - matplotlib-base=3.11
      - scipy=1.18
    ```

    If the one command will be a `Snakefile`, two more lines: `- bioconda`
    under `channels:`, after conda-forge, and `- snakemake-minimal=9` under
    `dependencies:`.

2. Make the environment, and leave it running during section 10.
   `-n project` names it, whatever name the file gives.

    ```text
    $ conda env create -f environment.yml -n project --yes
    ```

### 10. Two or three tables, and a fresh clone on the projector { #discuss }

<!-- 1:40 · 8 min -->

Two or three pairs show their table and read their two sentences; one
pair runs `snakemake -n` in its fresh clone on the projector.

**Ask the room:** did the warming speed up after 1990?

??? note "Answer"
    In every one of the six stations the slope since 1991 is larger, by
    0.17 to 0.52 °C per decade; each difference is 0.7 to 1.9 times its ±,
    so no station alone settles it.

**Ask the room:** six stations agree. Is that six times as sure as one?

??? note "Answer"
    No. Neighbouring stations share their weather: a cold year is cold in
    all of them, so their slopes rise and fall together. The correlation
    of the yearly means, 1961 to 2024 (Reykjavík from section 12):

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

**Ask the room:** a classmate sends you only `results/` from their laptop. What do you need to check their numbers?

??? note "Answer"
    The `Snakefile`, `scripts/` and the pinned `environment.yml`, in a
    repository you can clone: with them, one `snakemake -c 4` downloads the
    data and makes the yearly means, the fits, the table, the figures and
    the test result again.

---

### 11. Your project: its one command { #project }

<!-- 1:48 · 12 min -->

One command runs every step the project has so far, in the project's own environment.

1. In the project's folder, write `rebuild.sh`, or open the one from
   Seminar 3 and keep its lines (the fetch, the bytes, the lines, the
   SHA-256): `set -e` on its first line, `mkdir -p data/raw results` (Git keeps no empty folders), the line
   that fetches the data, then the scripts of the weeks before, one after
   the other. No script yet: it ends after the data. A `Snakefile` does the
   same.

2. Switch the environment on and run it.

    ```text
    $ conda activate project
    $ bash rebuild.sh
    ```

    `ModuleNotFoundError: No module named 'scipy'` names a package that
    `environment.yml` does not list: add its line, then

    ```text
    $ conda env update -n project -f environment.yml
    $ bash rebuild.sh
    ```

3. In the project's `README.md`, under "How to rebuild", the three lines
   another person types:

    ```text
    conda env create -f environment.yml -n project
    conda activate project
    bash rebuild.sh
    ```

4. Commit `rebuild.sh`, `environment.yml`, `README.md` and every script
   that `rebuild.sh` runs: `git status` lists the ones still missing.

**Check:** the run ends without an error, and `git status` shows nothing left to commit.

Three things are still to come, each in the project step of a later
seminar: a test with a known answer and the exact versions
([Seminar 12](seminar_12.md#project)), the command run in a fresh clone
([Seminar 13](seminar_13.md#project)), the check log brought up to date
([Seminar 14](seminar_14.md#project)).

---

## Optional, if the room is fast { #optional }

### 12. A seventh station: only its jobs run { #seventh }

<!-- — · 8 min -->

Snakemake remembers what made each file; a new station adds new files, and the stations already done stay done.

In the `Snakefile` of Part 3, add Reykjavík at the top of `STATIONS`:

```python
STATIONS = {"Reykjavik": "IC000004030",
            "Helsinki": "FIE00142080", "Tallinn": "EN000026038",
            "Liepaja": "LG000026406", "Kaunas": "LH000026629",
            "Vilnius": "LH000026730", "Warsaw": "PLM00012375"}
```

```text
$ snakemake -n
...
job         count
--------  -------
download        1
yearly          1
fit             2
compare         1
summary         2
all             1
total           8
...
$ snakemake -c 4
...
Reykjavik 1961-1990: +0.20 ± 0.30 °C per decade, 16 years
Reykjavik 1991-2024: +0.29 ± 0.09 °C per decade, 34 years
...
$ grep Reykjavik results/compare.csv
Reykjavik,0.2,0.29,0.09,0.31,0.29
```

**Notice:** 8 jobs, not 33: Reykjavík's download, yearly means and two fits, then the table and both figures, whose inputs changed.

**Ask the room:** where will Reykjavík's point lie, and will its stripes look like the others?

??? note "Answer"
    ![Seven rows of stripes from 1991 to 2024, Reykjavik at the top: its stripes do not follow the Baltic rows, 2010 is red there and 2020 pale, and its slope, 0.29 °C per decade with the shortest error bar, lies left of all the others](img/s12/stations_reykjavik.svg)

    +0.29 ± 0.09 °C per decade, the slowest of the seven. Its years differ
    from the Baltic ones: 2010, cold around the Baltic, was warm in
    Reykjavík, and 2020, the warmest Baltic year, was ordinary there. An
    island in the North Atlantic has other weather, and the sea around it
    warms more slowly than land. Its ± is the smallest: its years scatter
    least around the line.

---

## Aims practised

- ♻️ **Reproducibility:** raw data in `data/raw/`, never edited; every
  result is made by a rule from the raw files, tested by a rule, and
  rebuilt the same in a fresh clone with the versions pinned in
  `environment.yml`.
- ⚙️ **Automation:** one set of rules runs every station and both
  periods; Snakemake finds the order, runs independent jobs side by side
  and only what is missing or out of date: after a seventh station, 8 jobs
  of 33.
- 🔧 **Tool-agnosticism:** the steps are plain Python scripts that also run
  without Snakemake; the rules only say what each reads and writes, and a
  `rebuild.sh` does the same job for a short chain.
