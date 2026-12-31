# Seminar 4 · Python

**Paired lecture:** 04 Python and Environments · **Format:** a showcase, then a problem, in class

<!-- ~135 min: the length pnpm timing:check reads -->

**Today's question:** By how much did the Arctic's December sea ice change per decade?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 8 (the environment made again from its file); its commands are on the library card.

??? info "Before the session"
    - **Room:** VS Code on every laptop, on Windows with Git Bash
      (Seminars 1 and 3). Miniforge is installed in section 1 and VS Code's
      Python extension in section 2. Internet for Miniforge (about 90 MB),
      for conda (Python alone: about 30 MB) and for the two data files. Each
      pair needs one chat tool for section 7 and Part 3, the one they use.
    - **No file is handed out.** The data come from two public addresses:
        - the monthly mean CO₂ at Mauna Loa, `co2_mm_mlo.csv` (39 kB),
          `https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv`:
          NOAA Global Monitoring Laboratory, and C. D. Keeling, Scripps
          Institution of Oceanography, to April 1974. Its header: "These
          data are made freely available to the public and the scientific
          community"; NOAA asks for the citation "Dr. Xin Lan, NOAA/GML
          (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps
          Institution of Oceanography (scrippsco2.ucsd.edu/)";
        - the December sea-ice extent of the Arctic, Part 3
          (`N_12_extent_v4.0.csv`, 2.3 kB),
          `https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv`:
          NSIDC Sea Ice Index, Version 4 (G02135),
          [doi:10.7265/a98x-0f50](https://doi.org/10.7265/a98x-0f50). No
          licence is named; NSIDC: "As a condition of using these data, you
          must cite the use of this data set." Citation: Fetterer, F.,
          Knowles, K., Meier, W. N., Savoie, M., Windnagel, A. K. &
          Stafford, T. (2025). Sea Ice Index. (G02135, Version 4).
          National Snow and Ice Data Center.
    - **The numbers** on this page were printed on 21 December 2026 with
      Python 3.14.11 from conda-forge, on NOAA's file of 16 December 2026
      (825 months, to November 2026). NOAA adds a row a month: the counts
      of sections 4 to 6 grow by one, and the means of the last months can
      move in the second decimal. The sea-ice file gains the row of 2026 in
      January 2027.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      Git Bash: [Setup, step 3](../setup.md#git-python). An install of
      today that fails: [Install Python and Git](install_python_git.md#troubleshooting).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. Miniforge and conda in the terminal of VS Code { #miniforge }

<!-- 0:00 · 10 min -->

Miniforge is an installer for Python and conda, the package manager, set to the channel conda-forge.

1. If `conda --version` answers `command not found`, install Miniforge and
   let the shell find conda.

    === "macOS"

        In the terminal of VS Code:

        ```text
        $ cd ~
        $ curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
        $ bash Miniforge3-$(uname)-$(uname -m).sh -b
        $ ~/miniforge3/bin/conda init zsh
        ```

    === "Windows"

        The first line in PowerShell, the second in Git Bash:

        ```text
        $ winget install --id CondaForge.Miniforge3 -e
        $ ~/miniforge3/Scripts/conda.exe init bash
        ```

2. Close the terminal (bin icon) and open a new one: **View** >
   **Terminal**.

    ```text
    $ conda --version
    conda ...
    ```

**Check:** `(base)` at the start of the prompt, and `conda` followed by its version number.

### 2. A new folder, the environment `analysis` and its file { #start }

<!-- 0:10 · 15 min -->

An environment is a folder with its own Python and its own packages; `analysis` is the course's, made at the start of each seminar.

1. Make the folder and go into it.

    ```text
    $ mkdir ~/co2-s04
    $ cd ~/co2-s04
    $ pwd
    /Users/smilte/co2-s04
    ```

2. **File** > **Open Folder...** > `co2-s04` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is
   empty.

3. Make `analysis` with Python alone, from conda-forge. Today's library is
   Python's standard library, which comes with Python. `--yes` answers
   conda's questions: an older `analysis` on this laptop is replaced.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 --yes
    ...
    #     $ conda activate analysis
    ```

4. Switch it on, and ask which `python` answers.

    === "macOS"

        ```text
        $ conda activate analysis
        $ type python
        python is /Users/smilte/miniforge3/envs/analysis/bin/python
        $ python --version
        Python 3.14.11
        ```

    === "Windows"

        ```text
        $ conda activate analysis
        $ type python
        python is /c/Users/smilte/miniforge3/envs/analysis/python
        $ python --version
        Python 3.14.11
        ```

    Activation puts the folder of `analysis` first on `PATH`; the shell
    takes the first folder that holds `python`.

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
    ```

6. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**). It is the log of what a chat tool did for you and how you
   checked it, one entry of four lines per result, which begin
   `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

7. **Extensions** (`Ctrl+Shift+X`, macOS `Cmd+Shift+X`), search **Python**,
   the one by Microsoft: **Install**. Then tell VS Code which Python to use:
   `Ctrl+Shift+P` (macOS `Cmd+Shift+P`), `Python: Select Interpreter`, pick
   the entry with `envs/analysis` in its path.

**Check:** `(analysis)` at the start of the prompt, a path that ends in `envs/analysis/bin/python` (Git Bash: `envs/analysis/python`), and `environment.yml` and `AI_USE.md` in the Explorer.

### 3. Three lines at the `>>>` prompt { #prompt }

<!-- 0:25 · 5 min -->

`python` alone starts the interpreter: it reads one line, runs it, prints the result.

```pycon
$ python
>>> cells = [0.31, 0.37, 0.24, 0.31, 0.47]
>>> sum(cells) / len(cells)
0.33999999999999997
>>> round(sum(cells) / len(cells), 2)
0.34
>>> exit()
```

The five values are the `sdev` of May to September 1974 at Mauna Loa, in ppm.

**Check:** `0.34`, and the `$` prompt back after `exit()`.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five examples; the room watches or types along. For each
script: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal.

### 4. The CO₂ file fetched, its lines counted { #count }

<!-- 0:30 · 8 min -->

`curl -O` saves a file from an address under its own name; a loop with three counters says what the file holds.

```text
$ curl -O https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv
...
$ ls
AI_USE.md  co2_mm_mlo.csv  environment.yml
```

```python title="count_lines.py"
lines = 0
comments = 0
rows = 0
for line in open("co2_mm_mlo.csv"):
    lines = lines + 1
    if line.startswith("#"):
        comments = comments + 1
        continue
    if line.startswith("year"):
        continue
    rows = rows + 1
print(lines, comments, rows)
```

```text
$ python count_lines.py
867 41 825
```

**Notice:** 41 lines of notes, one header, 825 months: the file says what it is before its data.

**Ask the room:** a spreadsheet opens this file. On which row does March 1958 stand?

??? note "Answer"
    Row 43: a sheet gives each line of the file one row, so the 41 notes
    and the header come first.

### 5. The mean of `sdev` with and without the mark, by column name { #dictreader }

<!-- 0:38 · 10 min -->

`csv.DictReader` reads lines of comma-separated values and gives each row as a dictionary: the header's names are the keys.

```python title="sdev_mean.py"
import csv

lines = []
for line in open("co2_mm_mlo.csv"):
    if not line.startswith("#"):
        lines.append(line)

values = []
for row in csv.DictReader(lines):
    values.append(float(row["sdev"]))
print(len(values), round(sum(values) / len(values), 2))

kept = []
for value in values:
    if value < 0:
        continue
    kept.append(value)
print(len(kept), round(sum(kept) / len(kept), 2))
```

```text
$ python sdev_mean.py
825 -1.99
629 0.51
```

**Notice:** the first mean takes the 196 marks `-9.99` as data and gives a spread below zero; the `if` keeps 629 months.

**Ask the room:** where is the rule "negative means no information" written?

??? note "Answer"
    In the file's own header, lines 33–35: "Missing months have been
    interpolated, for NOAA data indicated by negative stdev and
    uncertainty. We have no information for SIO data about Ndays, stdv,
    unc so that they are also indicated by negative numbers". The script
    holds it as one line, `if value < 0:`.

### 6. A module used by three scripts { #module }

<!-- 0:48 · 12 min -->

A module is a `.py` file of functions; a script brings it in with `import` and calls its functions after a dot.

```python title="co2.py"
# co2.py: read NOAA's monthly CO2 file

def read_rows(path):
    rows = []
    for line in open(path):
        if line.startswith("#"):
            continue
        if line.startswith("year"):
            continue
        parts = line.split(",")
        rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
    return rows


def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count
```

```python title="rise.py"
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
first = co2.yearly_mean(rows, 1969) - co2.yearly_mean(rows, 1959)
last = co2.yearly_mean(rows, 2025) - co2.yearly_mean(rows, 2015)
print(len(rows), round(first, 2), round(last, 2))
```

```python title="cycle.py"
import co2

rows = co2.read_rows("co2_mm_mlo.csv")
for year in [1959, 2025]:
    values = []
    for row in rows:
        if row[0] == year:
            values.append(row[1])
    print(year, round(max(values) - min(values), 2))
```

```text
$ python rise.py
825 8.64 26.34
$ python cycle.py
1959 4.96
2025 6.14
```

**Notice:** 8.64 ppm in the ten years from 1959, 26.34 ppm in the ten years to 2025: 0.86 and 2.63 ppm per year. The yearly cycle, highest month minus lowest, grew from 4.96 to 6.14 ppm.

**Ask the room:** `yearly_mean(rows, 2026)`: what does it give today, and is it a yearly mean?

??? note "Answer"
    The mean of the 11 months of 2026 in the file, without December: the
    function counts what it finds, so a part-year looks like a year. A
    year the file does not have at all (1950) ends in `ZeroDivisionError`.

### 7. The machine's script, run here { #machine }

<!-- 1:00 · 10 min -->

The lecture's prompt asked live: "Python for the rise of CO2 per decade", with `co2_mm_mlo.csv` attached. The answer saved as `machine_rise.py` and run in `analysis`.

On 21 December 2026, in three new sessions of Claude, told to answer as a
chat assistant that runs Python ([how the runs were made](../checks.md#runs)),
all three answers imported NumPy, two also pandas and Matplotlib. The
first, run here:

```text
$ python machine_rise.py co2_mm_mlo.csv
Traceback (most recent call last):
  File "…/co2-s04/machine_rise.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

Then the same question as a specification, in a new chat: "Write a Python
script that uses only the standard library, for the file co2_mm_mlo.csv.
Lines that start with # are comments; the next line is the header
year,month,decimal date,average,deseasonalized,ndays,sdev,unc. Use the
column average (ppm). Negative values in ndays, sdev and unc mean unknown.
Compute the mean of each calendar year that has 12 months, then the rise
from 1959 to 1969 and from 2015 to 2025. Print the number of data rows read
and the four yearly means."

**Notice:** the script ran in the Python that session was given, which has NumPy; here it stops on line 2. The script is the same; the environment is not.

**Ask the room:** which of the two scripts do you trust, and what do you check first?

??? note "Answer"
    Neither before a check. First the rows read (825); then how many
    months each group holds (a "decade" cut at 1960, 1970, … holds 22
    months at the start and 83 at the end); then one year by hand:
    3791.78 ÷ 12 = 315.98 ppm for 1959.

### 8. The environment written down and made again { #rebuild }

<!-- 1:10 · 5 min -->

`environment.yml` makes the same environment on another laptop, or a copy on this one.

```text
$ conda env create -n analysis-copy -f environment.yml
...
$ conda activate analysis-copy
$ python rise.py
825 8.64 26.34
$ conda activate analysis
$ conda env remove -n analysis-copy --yes
```

**Notice:** the copy was made from five lines of text and prints the same three numbers.

**Ask the room:** what would `environment.yml` need for the machine's script to run?

??? note "Answer"
    The packages it imports under `dependencies:`, `- numpy`, `- pandas`
    and `- matplotlib`, and the environment made again from the file.

### 9. Library card { #card }

| Call | What it does |
|--|--|
| `for line in open(path):` | one line of the file at a time, as text |
| `line.startswith("#")` | `True` if the text begins with `#` |
| `line.split(",")` | the text cut at each comma, a list of texts |
| `float("315.71")`, `int("1958")` | a number from its text |
| `rows.append(x)` | adds one item at the end of a list |
| `len(x)`, `sum(x)`, `max(x)`, `min(x)` | count, total, largest, smallest |
| `round(x, 2)` | `x` to two decimals |
| `def f(a, b): ... return r` | a function: named steps, inputs, a result |
| `import co2` | the module `co2.py` of the same folder |
| `csv.DictReader(f, skipinitialspace=True)` | rows as dictionaries; drops the spaces after each comma |
| `reader.fieldnames` | the header's names, as Python reads them |
| `conda create -n analysis -c conda-forge python=3.14` | a new environment |
| `conda activate analysis`, `type python` | switch it on; which `python` answers |
| `conda env export --from-history > environment.yml` | the environment written down |
| `conda env create -f environment.yml` | the environment made from its file |

---

## Part 3 · The problem { #part-3 }

### 10. How much did the Arctic's December sea ice change per decade? { #problem }

<!-- 1:15 · 50 min -->

The file: NSIDC's Sea Ice Index, the extent of the Arctic sea ice in
December, one row a year from 1978, in million km²:
`https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv`
(source and citation in "Before the session"). Work in pairs, in
`analysis`; any tools, an LLM too.

```text
$ curl -O https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv
...
$ head -3 N_12_extent_v4.0.csv
year, mo,source_dataset, region, extent,   area
1978, 12,    NSIDC-0051,      N,  13.67,  10.90
1979, 12,    NSIDC-0051,      N,  13.34,  10.63
```

1. **Predict** (5 min). The sign and a size of the change per decade, with
   one reason, before any code. Write it into `AI_USE.md`,
   after `Predicted:`.
2. **Solve** (30 min). A script and a function in a module, run in
   `analysis`: the change of the December extent per decade, in million
   km² per decade.
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
        - The rows read and the rows used: 48 and 47.
        - The first ten Decembers by hand, from the file: their mean, and
          from how many values.
        - The unit and the sign of your answer.
    - **Validate**, the specification against the question:
      what "per decade" is taken to mean. Two single years against two
      ten-year means: 1979 to 1989 and 2015 to 2025 as single years, per
      decade.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (5 min). The script with its module, `environment.yml`, one
   result line (the change per decade with its unit), and `AI_USE.md`.

??? tip "Hint 1"
    The header has spaces after its commas. Print `reader.fieldnames`
    first: `['year', ' mo', 'source_dataset', ' region', ' extent', '   area']`.
    `csv.DictReader(f, skipinitialspace=True)` gives the keys `year`, `mo`,
    `source_dataset`, `region`, `extent`, `area`.

??? tip "Hint 2"
    `float("  13.67")` works as it is: `float` drops the spaces around a
    number.

??? tip "Hint 3"
    Count the rows before the mean, and print the smallest value read.

??? note "One solution"
    The first try, with a plain `DictReader`:

    ```python title="first_try.py"
    import csv

    f = open("N_12_extent_v4.0.csv")
    reader = csv.DictReader(f)
    print(reader.fieldnames)
    for row in reader:
        print(row["extent"])
    ```

    ```text
    $ python first_try.py
    ['year', ' mo', 'source_dataset', ' region', ' extent', '   area']
    Traceback (most recent call last):
    ...
    KeyError: 'extent'
    ```

    The module and the script:

    ```python title="ice.py"
    # ice.py: read NSIDC's December sea-ice extent file
    import csv


    def read_extent(path):
        rows = []
        for row in csv.DictReader(open(path), skipinitialspace=True):
            rows.append([int(row["year"]), float(row["extent"])])
        return rows


    def mean_of(rows, first, last):
        total = 0.0
        count = 0
        for row in rows:
            if row[0] < first:
                continue
            if row[0] > last:
                continue
            if row[1] < 0:
                continue
            total = total + row[1]
            count = count + 1
        return total / count, count
    ```

    ```python title="change.py"
    import ice

    rows = ice.read_extent("N_12_extent_v4.0.csv")
    extents = []
    used = []
    for row in rows:
        extents.append(row[1])
        if row[1] >= 0:
            used.append(row[1])
    print("rows read", len(rows), "used", len(used))
    print("smallest", min(extents))
    early, n1 = ice.mean_of(rows, 1978, 1987)
    late, n2 = ice.mean_of(rows, 2016, 2025)
    print("1978-1987", round(early, 2), "from", n1)
    print("2016-2025", round(late, 2), "from", n2)
    change = late - early
    print("change", round(change, 2), "in 38 years;", round(change / 38 * 10, 2), "per decade")
    ```

    ```text
    $ python change.py
    rows read 48 used 47
    smallest -9999.0
    1978-1987 13.35 from 9
    2016-2025 11.73 from 10
    change -1.61 in 38 years; -0.42 per decade
    ```

    `return total / count, count` hands back two results; `early, n1 = ...`
    names them in the same order.

    −0.42 million km² per decade: the middles of the two ten-year windows,
    1978–1987 and 2016–2025, are 38 years apart. December
    1987 is `-9999`, the file's mark for a month with no value; with it the
    first ten give −987.89. Single years scatter: 1979 to 1989 gives
    +0.05, 2015 to 2025 −0.82 million km² per decade.

    The check log in `AI_USE.md`:

    ```text
    - Tool: (its name, what it was given, the date).
    - Predicted: down, about 0.5 million km2 per decade (thinner ice each year).
    - Verified: 47 of 48 rows used; the first ten Decembers by hand, 13.35 from 9 values, the mark of 1987 left out. Answer -0.42 million km2 per decade.
    - Validated: ten-year means, not single years: 1979 to 1989 gives +0.05, 2015 to 2025 gives -0.82.
    ```

**With your own project data:** the same question on your file: the rows read, the marks it holds, and the change per unit of time of one column.

---

## Part 4 · Show and discuss { #part-4 }

### 11. Three questions about the pairs' numbers { #discuss }

<!-- 2:05 · 10 min -->

Two or three pairs show their number and their check log.

**Ask the room:** who had about −988, and which line let the mark in?

??? note "Answer"
    A mean over the first ten rows that kept 1987's `-9999`. The fix is
    one line, `extent >= 0`, as the rule for `-9.99` in the CO₂ file.

**Ask the room:** who met `KeyError: 'extent'`, and what did `fieldnames` show?

??? note "Answer"
    `' extent'` with a space in front: the header has spaces after its
    commas. `skipinitialspace=True`, or the key `' extent'`.

**Ask the room:** why do two single Decembers and two ten-year means give different rates?

??? note "Answer"
    One December scatters by a few tenths of a million km² from the next;
    a mean of ten scatters less. +0.05 and −0.82 from single years,
    −0.42 from the means.

A script records the rule for the mark and which rows it read; `environment.yml` records the Python it ran on.

---

## Optional, if the room is fast { #optional }

### 12. Your project: an environment, a log and a first script { #project }

In your project's folder: `environment.yml` (the same export line as
section 2), `AI_USE.md` with today's check log, and a first script
that prints the rows read from your data file and how many marks it found.
Nothing in this seminar depends on it.

---

## Aims practised

- ⚙️ **Automation:** a script and a module turn a file into its numbers with one command.
- ♻️ **Reproducibility:** `environment.yml` makes the same environment on another laptop; the check log records how an answer was checked.
- 📁 **Data and files:** a file's notes, header and marks read before its numbers.
