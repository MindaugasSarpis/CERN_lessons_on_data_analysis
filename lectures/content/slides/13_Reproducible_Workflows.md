---
layout: cover
title: "Reproducible Workflows & Automation"
---

# Dr. Mindaugas Šarpis

# Best Research and Data Analysis Practices from CERN

## Reproducible Workflows & Automation

##### <span class="aims-badge">♻️ reproducibility · ⚙️ automation · 🔧 tool-agnostic · 📁 data & files</span>

<!--
Speaker: the project folder holds scripts that clean, plot and fit the pendulum
table. They were run by hand. Today they become one pipeline that anyone can
rebuild with one command. (~1 min)
-->

---
hideInToc: true
layout: quote
---

# An article about computational science in a scientific publication is not the scholarship itself, it is merely **advertising** of the scholarship. The actual scholarship is the complete software development environment and the complete set of instructions which generated the figures.

<div class="note-text" style="text-align: right; margin-top: 1.5rem;">— J. Buckheit and D. Donoho (1995), after Jon Claerbout</div>

---
hideInToc: true
---

# Delete `results/`: Which Commands **Rebuild It**?

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 🍎 **macOS · zsh**

```text
% rm -r results
% ls results
ls: results: No such file or directory
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🪟 **Windows · PowerShell**

```text
PS> Remove-Item -Recurse results
PS> Test-Path results
False
```

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

## ✍️ **On paper, in one minute**

The plot and `report.md` are gone. Write down every command that brings them back, in order, and everything that has to be installed first.

</div>

<!--
Speaker: Lecture 1 set the rule for a finished project: delete data/processed/
and results/, then rebuild both with one command. Delete the folder live in the shell of your laptop, then give the
room one minute. Collect two or three answers and write them on the board,
in the order given. Most lists miss the order of the scripts, the pandas
version, and the g that was typed into the report by hand. (~3 min)
-->

---
hideInToc: true
---

# Learning **Objectives**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary card-glass pad-compact">

⌨️ Give a script a **command line** with `argparse` and keep its parameters in a **config file**

</div>

<div class="card card-secondary card-glass pad-compact">

📦 Build an **environment** for a project and write its versions into `requirements.txt`

</div>

<div class="card card-success card-glass pad-compact">

⚙️ Rebuild every result with **one command** that reruns only what is out of date

</div>

<div class="card card-warning card-glass pad-compact">

🧪 Write a **test** with `pytest` and read what a failed test says

</div>

<div class="card card-accent card-glass pad-compact">

🧭 Draw the pipeline as a **diagram written as text**

</div>

<div class="card card-info card-glass pad-compact">

🌍 Say what continuous integration, containers and **FAIR** add when a project leaves your laptop

</div>

</div>

<!--
Speaker: six abilities, one example. Every command and every output on the
slides comes from the pendulum table of the project folder. (~1 min)
-->

---
layout: section
hideInToc: true
---

# From Steps by Hand to a **Pipeline**

The lists on paper are the analysis as it stands: commands in an order written nowhere, and a number typed into the report by hand.

<!--
(~1 min)
-->

---
hideInToc: true
---

# The Analysis **So Far**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📁 **The project folder**

```text
analysis-project/
├── data/
│   ├── raw/pendulum.csv
│   └── processed/pendulum.csv
├── scripts/
│   ├── clean.py
│   ├── plot.py
│   └── fit.py
├── results/
│   ├── pendulum_plot.png
│   └── report.md
└── README.md
```

</div>

<div class="card card-secondary card-glass pad-compact">

## ⌨️ **How a result is made**

```text
python scripts/clean.py
python scripts/plot.py
python scripts/fit.py
g = 9.84 +- 0.06 m/s^2
```

The same lines in both shells; on macOS the program is `python3`. Then `results/report.md` is opened in the editor and the number is typed in.

`plot.py` draws the figure and is named after its stage. Each script names its files in the code. The order of the three commands is in nobody's files.

</div>

</div>

<!--
Speaker: this is the folder of the first weeks with three scripts in it. Set
it beside the lists on the board: these three lines are the best answer, and
the order, the packages and the typed number are written nowhere. Run the
three commands live. (~2 min)
-->

---
hideInToc: true
---

# What Breaks When It Is Done **by Hand**

| **What happens** | **Cause** | **Remedy** |
| --- | --- | --- |
| A second data file arrives: three scripts are edited | File names are typed into the code | A command line |
| `No module named 'scipy'` on another laptop | The packages are written down nowhere | An environment file |
| The report shows the *g* from before a change | A step was not rerun | One command that knows the order |
| 9.84 is typed into the report as 9.48 | A number is copied by hand | A script writes the report |
| The plot looks right and is wrong | Nothing checks the result | Tests |

<!--
Speaker: ask who has met each row. The third row is the dangerous one: nothing
fails, and the report is wrong. (~2 min)
-->

---
hideInToc: true
---

# What **Reproducible** Means

<div class="card card-info card-glass pad-compact mt-sm">

A result is **reproducible** when another person, on another computer, at a later time, gets the same result from the same data with the same analysis.

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact table-compact">

## 🧾 **What has to be the same**

| It must be the same | Written down in |
| --- | --- |
| The data | `data/raw/`, source and checksum in the README |
| The code and its parameters | `scripts/`, `config.json`, under Git |
| Python and the packages | `requirements.txt` |
| The order of the steps | `run_all.py` |

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔎 **Two words, two claims**

- **Reproducible**: the same data and the same analysis give the same result
- **Replicable**: new data, taken independently, lead to the same conclusion

The first is a property of a project folder. It can be reached in an afternoon. The second is a property of the physics.

</div>

</div>

<!--
Speaker: "another person, another computer, a later time" are the three tests.
The later time is the hardest: the other person is you in a year, with a new
laptop. (~2 min)
-->

---
hideInToc: true
---

# The Pipeline as a **Diagram**

```mermaid {scale: 0.72}
flowchart LR
    raw[raw/pendulum.csv] --> clean([clean.py])
    clean --> table[processed/pendulum.csv]
    table --> plot([plot.py]) --> png[pendulum_plot.png]
    table --> fit([fit.py]) --> json[fit.json]
    table --> report([report.py])
    png --> report
    json --> report
    report --> md[report.md]
```

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **Boxes and arrows**

A box is a file. A rounded box is a script. An arrow into a script means *is read by*. An arrow out of a script means *writes*.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🧱 **Four stages**

Clean, plot, fit, report. A stage reads files and writes one file. If a file at the tail of an arrow changes, everything downstream of it is out of date.

</div>

</div>

<!--
Speaker: follow one path with the finger: raw file, clean.py, the table, fit.py,
fit.json, report.py, the report. Then ask: plot.py is edited, which files are
out of date? The picture and the report. Not the fit. (~2 min)
-->

---
hideInToc: true
---

# Diagrams as **Text**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## ✏️ **The source of that diagram**

```text
flowchart LR
    raw[raw/pendulum.csv] --> clean([clean.py])
    clean --> table[processed/pendulum.csv]
    table --> plot([plot.py]) --> png[pendulum_plot.png]
    table --> fit([fit.py]) --> json[fit.json]
    table --> report([report.py])
    png --> report
    json --> report
    report --> md[report.md]
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔤 **The signs**

- `flowchart LR`: left to right. `TD` is top down
- `name[text]` is a box, `name([text])` a rounded box, `name{text}` a diamond
- `-->` is an arrow
- A name is given once and used again: `table`, `report`

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The language is **Mermaid**. In a Markdown file the lines go into a code block marked `mermaid`. GitHub draws the diagram in the README. The preview of VS Code draws it once the extension *Markdown Preview Mermaid Support* is installed.

</div>

<!--
Speaker: nine lines of text against a drawing program. The text lives in the
README, next to the sentence that explains it. Type the first three lines live
in the README and open the preview. (~3 min)
-->

---
hideInToc: true
---

# The Project Folder, **Extended**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📁 **The same folders, five new entries**

```text
analysis-project/
├── data/raw/            as received, never edited
├── data/processed/      written by clean.py
├── scripts/             clean.py  plot.py  fit.py  report.py
├── results/             the plot, fit.json, report.md
├── tests/               new: checks of the scripts
├── config.json          new: the parameters
├── requirements.txt     new: the packages and versions
├── run_all.py           new: the one command
├── .gitignore           what Git leaves out
└── README.md            gains a section: how to rebuild
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🧭 **What stays as it was**

- `data/raw` is read and never written
- Scripts write only into `data/processed` and `results`
- The names say what is inside

## ➕ **What is added**

Everything new is plain text and small. Together the new entries hold what was in the head of the person who ran the scripts.

</div>

</div>

<!--
Speaker: the layout is the one of Lecture 4 and Seminar 4: data/raw,
data/processed, scripts, results, README.md. Nothing moves and nothing is
renamed. Point at the five new lines: each holds something that so far was
in the head of the person who ran the scripts. (~2 min)
-->

---
layout: section
hideInToc: true
---

# A Script with a **Command Line**

The diagram names every file a stage reads and writes; the scripts still have those names typed into their code.

<!--
Speaker: first remedy. The file names leave the code and become arguments, the
way cp takes the two names it works on. (~1 min)
-->

---
hideInToc: true
---

# File Names Typed into the **Code**

<div class="card card-warning card-glass pad-compact mt-sm">

## 📄 **`scripts/clean.py`, the file names in the code**

```python
"""Clean the pendulum table: data/raw -> data/processed."""
import pandas as pd

RAW = "data/raw/pendulum.csv"
OUT = "data/processed/pendulum.csv"

df = pd.read_csv(RAW, sep=";", decimal=",")     # ; between values, decimal comma
df = df[df["nr"].notna()]                       # the mean line has no row number
df = df.drop(columns="nr")                      # bookkeeping, not a measurement
df["length_cm"] = df["length_cm"].astype(int)
df.to_csv(OUT, index=False, float_format="%.2f", lineterminator="\n")
print(f"{len(df)} rows written to {OUT}")
```

</div>

<div class="card card-primary card-glass pad-compact mt-sm">

## 🔁 **A second file arrives**

`pendulum_run2.csv` means editing `RAW` and `OUT`, and Git records a change of the code though the method is the same. File names are **arguments**.

</div>

<!--
Speaker: the script is correct, and it wrote the same 97 bytes as the script
of Lecture 4, in zsh and in PowerShell. Without float_format and
lineterminator it would write 95 bytes on a Mac, 105 on Windows. The only
complaint is RAW and OUT: the last row of Lecture 12's table "Two Scripts,
Two Files". And nobody else can call it: a program that wants this cleaning
for another file cannot ask for it, because the script knows one input and
one output. (~2 min)
-->

---
hideInToc: true
---

# The Words of a **Command**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **`show_args.py`**

```python
import sys

print(sys.argv)
```

## ▶️ **Run with four more words**

```text
python show_args.py raw.csv out.csv --dpi 300
['show_args.py', 'raw.csv', 'out.csv', '--dpi', '300']
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **What Python receives**

- The shell cuts the line at the spaces
- Python gets the words as a list of strings, `sys.argv`
- `sys.argv[0]` is the name of the script
- `'300'` is a string, not a number
- Nothing says which word is the input and which the output
- A word that is missing shows up later, as an `IndexError`

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The script handed out in Lecture 4, `clean_pendulum.py`, reads its two file names this way: its last line is `sys.exit(main(sys.argv[1:]))`, and `main` counts the words itself. The module `argparse`, which comes with Python, does that and adds what is missing: names, types, defaults, a help text and error messages.

</div>

<!--
Speaker: run it live with other words; zsh and PowerShell cut the line the
same way. The room has typed commands with arguments since the shell lecture,
and has passed clean_pendulum.py two file names since Lecture 4. This is the
other side of it. (~2 min)
-->

---
hideInToc: true
---

# **argparse**: Arguments with Names

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: auto minmax(0, 1fr);">

<div class="card card-primary card-glass pad-compact">

## 📄 **`scripts/clean.py`, its `main()`**

```python
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", help="file as received")
    parser.add_argument("out", help="cleaned CSV file to write")
    args = parser.parse_args()

    table = clean(args.raw)
    table.to_csv(args.out, index=False, float_format="%.2f",
                 lineterminator="\n")
    print(f"{args.out}: {len(table)} rows")
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **Line by line**

- `ArgumentParser`: describes the command
- `add_argument`: a word after the script name
- `parse_args()`: reads `sys.argv`

</div>

</div>

<div class="card card-success card-glass pad-compact mt-sm">

```text
python scripts/clean.py data/raw/pendulum.csv data/processed/pendulum.csv
data/processed/pendulum.csv: 9 rows
```

</div>

<!--
Speaker: the two file names of the old script are now args.raw and args.out.
Nothing else changed; the cleaning itself is the function clean().
float_format keeps 17.90, lineterminator sets LF everywhere: 97 bytes,
SHA-256 be05af03..., on every system. add_argument("raw") names the first
word after the script name; parse_args() returns args.raw and args.out. Run the command, then run it with another output name.
Check the checksum live (zsh: shasum -a 256; PowerShell: Get-FileHash): the
same be05af03 in both shells. (~3 min)
-->

---
hideInToc: true
---

# Help and Error Messages from **argparse**

<div class="card card-primary card-glass pad-compact mt-sm">

## ❓ **`--help` is written by argparse**

```text
python scripts/clean.py --help
usage: clean.py [-h] raw out

Clean the raw pendulum file: write a plain CSV table.

positional arguments:
  raw         file as received
  out         cleaned CSV file to write
...
```

</div>

<div class="card card-warning card-glass pad-compact mt-sm">

## ⚠️ **A missing argument gets a message, not a traceback**

```text
python scripts/clean.py data/raw/pendulum.csv
usage: clean.py [-h] raw out
clean.py: error: the following arguments are required: out
```

</div>

<!--
Speaker: nobody wrote this help text. It is put together from the three help
strings and from the first line of the file. In six months it is the first
thing to type. (~2 min)
-->

---
hideInToc: true
---

# **Options**: a Name, a Type, a Default

<div class="card card-primary card-glass pad-compact mt-sm">

## 📄 **`scripts/plot.py`**

```python
    parser.add_argument("table", help="cleaned CSV file")
    parser.add_argument("out", help="PNG file to write")
    parser.add_argument("--dpi", type=int, default=150,
                        help="dots per inch (default: 150)")
```

```text
python scripts/plot.py data/processed/pendulum.csv poster.png --dpi 300
poster.png: 9 points
python scripts/plot.py data/processed/pendulum.csv poster.png --dpi high
usage: plot.py [-h] [--dpi DPI] table out
plot.py: error: argument --dpi: invalid int value: 'high'
```

</div>

<div class="card card-secondary card-glass pad-compact mt-sm table-compact">

| Kind | Written as | Must be given | Used for |
| --- | --- | --- | --- |
| Positional argument | `raw`, `out` | yes | the files a stage reads and writes |
| Option | `--dpi 300` | no, it has a default | a setting that is rarely changed |
| Help | `-h`, `--help` | no | added by argparse |

</div>

<!--
Speaker: plot.py draws the pendulum table: nine points,
both axis labels with units, 150 dpi, which is now the default of --dpi. It
reads the table with pandas, draws a smaller figure with a grid, and takes
its file names as arguments in place of names typed in the code.
type=int turns the string '300' into the number 300 and refuses
'high'. Without --dpi the value is 150: the picture is 720 by 480 pixels, with
300 it is 1440 by 960. (~2 min)
-->

---
hideInToc: true
---

# One Function Does the **Cleaning**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **`scripts/clean.py`, its top**

```python
"""Clean the raw pendulum file: write a plain CSV table."""
import argparse
import pandas as pd

def clean(path):
    """Return the measurements in the raw file as a table."""
    raw = pd.read_csv(path, sep=";", decimal=",")
    rows = raw[raw["nr"].notna()]      # the mean line has no number
    table = rows[["length_cm", "t10_s"]]
    return table.astype({"length_cm": int})   # was text: "mean"
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🧹 **The four hand edits**

- `sep`, `decimal`: the two replacements
- `notna()`: drops the mean line
- two columns: `nr` goes
- `astype`: `length_cm` was text

</div>

</div>

<div class="note-text mt-sm"><code>clean()</code> takes a path, returns a table: no print, no file written. <code>main()</code> does those.</div>

<!--
Speaker: the four edits shown live in Lecture 2 with Find and Replace are now
four lines that can be run again on the next file. A function that only
computes can be called from anywhere: from main(), from the Python prompt,
from a test. The word mean made pandas read length_cm as text. Show raw.dtypes live: nr is
float64, length_cm is text, t10_s is float64. (~3 min)
-->

---
hideInToc: true
---

# Run as a Command, Import as a **Module**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **The last two lines of `clean.py`**

```python
if __name__ == "__main__":
    main()
```

- Run as `python scripts/clean.py …`: Python sets `__name__` to `"__main__"`, and `main()` runs
- Imported from another file: `__name__` is `"scripts.clean"`, and `main()` does not run

</div>

<div class="card card-secondary card-glass pad-compact">

## 🐍 **Imported at the Python prompt**

```text
>>> from scripts.clean import clean
>>> clean("data/raw/pendulum.csv").head(3)
   length_cm  t10_s
0         20   9.02
1         30  11.05
2         40  12.61
```

`scripts.clean` is the file `scripts/clean.py`. The dot stands for the folder.

</div>

</div>

<div class="card card-warning card-glass pad-compact mt-md">

⚠️ Without the two lines the import itself would run `main()`. It stops with `error: the following arguments are required: raw, out`, because the importing program was started with other words.

</div>

<div class="note-text mt-sm">A file that can be imported is a <strong>module</strong>. <code>import math</code> and <code>import pandas</code> work the same way on files that others wrote.</div>

<!--
Speaker: start python in the project folder and type the two lines. The prompt
must be started in the project folder, because the import looks for scripts/
there. (~2 min)
-->

---
hideInToc: true
---

# **Docstrings**

<div class="card card-primary card-glass pad-compact mt-sm">

## 📄 **`scripts/fit.py`**

```python
def g_from_slope(slope):
    """Return g in m/s^2 from the slope of T^2 against L in s^2/m."""
    return 4 * math.pi**2 / slope
```

</div>

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-secondary card-glass pad-compact">

## 📖 **`help()` shows it**

```text
>>> from scripts.fit import g_from_slope
>>> help(g_from_slope)
Help on function g_from_slope in module scripts.fit:

g_from_slope(slope)
    Return g in m/s^2 from the slope of T^2 against L in s^2/m.
>>> g_from_slope(4.0)
9.869604401089358
```

</div>

<div class="card card-info card-glass pad-compact">

## ✍️ **One sentence**

- First statement, in triple quotes
- What is returned, from what, in which units
- The file's: the `--help` text

</div>

</div>

<div class="note-text mt-sm">T = 2π√(L/g) gives T² = (4π²/g)·L, so g = 4π²/slope; 4 s²/m gives g = π² = 9.8696 m/s².</div>

<!--
Speaker: a docstring is the first statement of a function or a file. The
docstring of the file becomes the text of --help via description=__doc__.
The units are the part that is forgotten. Is the length in cm or in m?
The docstring says s^2/m, so metres. A wrong unit here is a factor of 100 in
g. (~2 min)
-->

---
hideInToc: true
---

# **Exit Codes**

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 🍎 **macOS · zsh**

```text
% python3 scripts/clean.py
usage: clean.py [-h] raw out
clean.py: error: … required: raw, out
% echo $?
2
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🪟 **Windows · PowerShell**

```text
PS> python scripts/clean.py
usage: clean.py [-h] raw out
clean.py: error: … required: raw, out
PS> $?
False
PS> $LASTEXITCODE
2
```

</div>

</div>

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: 2fr 3fr;">

<div class="card card-accent card-glass pad-compact table-compact">

| What happened | Code |
| --- | --- |
| The script ran to its end | 0 |
| An exception stopped it | 1 |
| argparse refused the command line | 2 |

</div>

<div class="card card-info card-glass pad-compact">

Every program ends with an exit code: 0 for success, anything else for failure. zsh keeps it in `$?`. PowerShell keeps it in `$LASTEXITCODE`; its own `$?` says only True or False. `clean_pendulum.py` of Lecture 4 uses the same numbers: `return 2` for a wrong command line, `return 1` for a missing file.

</div>

</div>

<!--
Speaker: the exit code is how programs talk to each other without a person
reading the screen. Run the line in both shells if two laptops are at hand. A
script that prints "error" and ends with 0 has told the next program that all
is well. In your own script, sys.exit("no data") prints the message and ends
with code 1. (~2 min)
-->

---
hideInToc: true
---

# Parameters in a **Config File**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 2fr 3fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **`config.json`**

```json
{
  "swings": 10,
  "through_origin": false
}
```

JSON writes a dict as text: names in double quotes, numbers, strings, `true` and `false`, lists in `[ ]`. The module `json` comes with Python.

</div>

<div class="card card-secondary card-glass pad-compact">

## 📄 **`scripts/fit.py` reads it**

```python
    with open(args.config) as f:
        config = json.load(f)

    g, g_error = fit_g(table["length_cm"] / 100,
                       table["t10_s"] / config["swings"],
                       config["through_origin"])
```

`json.load` returns the dict `{'swings': 10, 'through_origin': False}`.

</div>

</div>

<div class="card card-success card-glass pad-compact mt-md">

```text
python scripts/fit.py data/processed/pendulum.csv config.json results/fit.json
results/fit.json: g = 9.84 +- 0.06 m/s^2
```

</div>

<!--
Speaker: the config file is one more input of the stage, so it is one more
positional argument. The period is the time of 10 swings divided by 10, and the
length in metres is the length in cm divided by 100. (~2 min)
-->

---
hideInToc: true
---

# The Intercept Changes the **Result**

<div class="card card-primary card-glass pad-compact mt-sm table-compact">

| `through_origin` | Model fitted | Slope in s²/m | *g* in m/s² |
| --- | --- | --- | --- |
| `false` | T² = slope · L + intercept | 4.014 ± 0.025 | **9.84 ± 0.06** |
| `true` | T² = slope · L | 4.024 ± 0.009 | **9.81 ± 0.02** |

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## ⚖️ **Both can be defended**

The theory has no intercept. A free intercept allows for a length measured to the wrong point. The fitted intercept is 0.008 ± 0.016 s², which agrees with zero. The reported number depends on the choice, so the choice is written into a file and not kept in memory.

</div>

<div class="card card-info card-glass pad-compact table-compact">

## 🗂️ **What goes where**

| A value that is | Goes into |
| --- | --- |
| a file to read or write | a positional argument |
| a setting of one script | an option, `--dpi` |
| a choice that changes the result | `config.json` |
| a constant of the method, 4π² | the code |

</div>

</div>

<div class="note-text mt-sm">Both fits are unweighted: the uncertainty comes from the scatter of the nine points. YAML and TOML are other formats for such a file; JSON needs no installed package.</div>

<!--
Speaker: change false to true in config.json, run the fit again, and read the
new number. Nothing in the code was touched, and git diff shows one changed
line in config.json. (~3 min)
-->

---
hideInToc: true
---

# *g* by **Method**

<div class="card card-primary card-glass pad-compact mt-sm table-compact">

## 🧮 **Five fits of the same nine rows**

| Where | Method | The ± comes from | Intercept | *g* in m/s² |
| --- | --- | --- | --- | --- |
| Lecture 9 | weighted mean of the nine *g*ᵢ | 0.1 s and 0.1 cm assumed | none | 9.805 ± 0.042 |
| Lecture 10 | weighted fit of T² against L | 0.1 s assumed | fixed at 0 | 9.806 ± 0.042 |
| Lecture 10 | weighted fit of T² against L | 0.1 s assumed | free | 9.845 ± 0.090 |
| `fit.py`, `true` | unweighted fit | the scatter of the points | fixed at 0 | 9.810 ± 0.023 |
| `fit.py`, `false` | unweighted fit | the scatter of the points | free | 9.836 ± 0.062 |

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔍 **The intercept moves the value**

Free or fixed at 0: 9.84 against 9.81, by either kind of fit. The weights move the uncertainty: 0.062 becomes 0.090. The nine points scatter less than 0.1 s per timing would predict, so the scatter gives the smaller ±. Lecture 9 saw the same: all nine error bars crossed the result.

</div>

<div class="card card-info card-glass pad-compact">

## 🧾 **Which one is *g*?**

Each is right for its method, and none is right without it. The first two agree to 0.001: the same analysis, up to a linear approximation. A number in a report therefore comes with its method, and the method sits in `config.json`, under Git.

</div>

</div>

<!--
Speaker: every number of the table was computed again from the cleaned table
of the project. The two choices are the intercept, written in config.json, and
the uncertainty of each timing, which fit.py does not use. Ask the room which
row their report shows. (~3 min)
-->

---
hideInToc: true
---

# Results as **Data**

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: minmax(0, 1fr) minmax(0, 2fr);">

<div class="card card-primary card-glass pad-compact">

## 🤖 **For programs: `results/fit.json`**

```json
{
  "g": 9.836,
  "g_error": 0.062,
  "points": 9,
  "through_origin": false
}
```

</div>

<div class="card card-info card-glass pad-compact">

## 📄 **`scripts/report.py` reads it**

```python
g = f"{fit['g']:.2f} ± {fit['g_error']:.2f} m/s²"
```

</div>

</div>

<div class="card card-secondary card-glass pad-compact mt-sm">

## 👤 **For people: the end of `results/report.md`**

```md
| 90 | 19.10 |
| 100 | 20.01 |

![Time of 10 swings against length](pendulum_plot.png)

A straight-line fit of T² against L gives g = 9.84 ± 0.06 m/s².
```

</div>

<!--
Speaker: the fit writes its numbers into a file; whoever needs them reads the
file. report.py also writes the table, one line per row with
lines.append(f"| {row.length_cm} | {row.t10_s:.2f} |"). Open results/report.md
with the preview. It is the report.md of
the project folder, now with its table and its last sentence written by a
script. Nobody typed 9.84. (~2 min)
-->

---
layout: section
hideInToc: true
---

# **Environments**

Every stage now takes its files as arguments and writes its numbers into a file; on a laptop without pandas, none of them starts.

<!--
Speaker: second remedy. The scripts are in the folder. The packages they need
are somewhere on the laptop, in versions nobody wrote down. (~1 min)
-->

---
hideInToc: true
---

# A New pandas Version Changes the **Result**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **A script that changes one value**

```python
import pandas as pd

table = pd.DataFrame({"t10_s": [9.02, 11.05]})
table["t10_s"][0] = 9.20
print(pd.__version__, table["t10_s"][0])
```

</div>

<div class="card card-warning card-glass pad-compact">

## 💻 **Its output in pandas 2.3.3 and 3.0.6**

```text
2.3.3 9.2
```

```text
3.0.6 9.02
```

Both print a warning as well. The number is what differs.

</div>

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔍 **What changed**

In pandas 3 line 4 writes into a temporary copy, and the table keeps 9.02. In pandas 2 it wrote into the table. The code is the same.

</div>

<div class="card card-info card-glass pad-compact">

## 📅 **And code that stops working**

`to_csv(..., line_terminator="\n")` runs in pandas 1.4. In pandas 2.3 and 3.0 it ends with `TypeError: … unexpected keyword argument 'line_terminator'`.

</div>

</div>

<div class="note-text mt-sm">A result depends on the data, the code and the versions of the packages. The first two are in the project folder.</div>

<!--
Speaker: both outputs were produced on one laptop, in two environments. "It
works on my laptop" is a statement about three things, and only two of them are
in the folder so far. (~3 min)
-->

---
hideInToc: true
---

# What Do the Scripts **Need**?

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 🔎 **Ask the scripts**

```text
% grep -hE "^(import|from)" scripts/*.py | sort -u
PS> Select-String "^(import|from)" scripts/*.py -Raw |
>>   Sort-Object -Unique
from pathlib import Path
from scipy.optimize import curve_fit
import argparse
import json
import math
import matplotlib.pyplot as plt
import pandas as pd
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 📦 **Standard library and installed packages**

- **Come with Python**, the standard library: `argparse`, `json`, `math`, `pathlib`
- **Installed with pip**: `pandas`, `matplotlib`, `scipy`
- Each of those needs further packages: pandas needs NumPy

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The regular expression of Lecture 4: lines that start with `import` or `from`. `grep -h` and `-Raw` leave out the file names; `sort -u` and `-Unique` drop repeated lines. On the four stage scripts both shells print these seven lines; the scripts of Lecture 4 add `import csv` and `import sys`. A laptop has many more packages, installed over a semester. An empty environment shows which ones the project needs.

</div>

<!--
Speaker: three installed packages for four scripts. On your laptop pip list
shows dozens. The question is which of them this project uses, and in which
version. (~2 min)
-->

---
hideInToc: true
---

# A Virtual **Environment**

<div class="card card-info card-glass pad-compact mt-sm">

A **virtual environment** is a folder, `.venv` in the project, with its own `python` and packages. What is installed while it is active goes there only.

</div>

<div class="card card-primary card-glass pad-compact mt-sm table-compact">

| | 🍎 macOS · zsh | 🪟 Windows · PowerShell |
| --- | --- | --- |
| Create it, once | `python3 -m venv .venv` | `python -m venv .venv` |
| Activate it, in every new terminal | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| Leave it | `deactivate` | `deactivate` |

</div>

<div class="grid-2 mt-sm gap-md">

<div class="card card-secondary card-glass pad-compact">

## ✅ **Is it active?**

```text
(.venv) % which python
…/analysis-project/.venv/bin/python
(.venv) PS> (Get-Command python).Source
…\analysis-project\.venv\Scripts\python.exe
```

The prompt starts with `(.venv)`.

</div>

<div class="card card-accent card-glass pad-compact">

## 🖥️ **In VS Code**

**Python: Select Interpreter** in the Command Palette, then the entry with `.venv`. New terminals activate it.

</div>

</div>

<!--
Speaker: venv comes with Python, nothing is installed for it. Create and
activate live. Each project gets its own .venv. If a VS Code terminal does not
show (.venv), activate by hand; from here on the command is python on every
system. which (zsh) and Get-Command (PowerShell) print where a program
is found. If PowerShell answers that running scripts is disabled, the laptop
has a stricter policy than the PowerShell 7 default:
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned, once. (~3 min)
-->

---
hideInToc: true
---

# An Empty Environment Is a **Test**

<div class="card card-primary card-glass pad-compact mt-sm">

```text
pip list
Package Version
------- -------
pip     25.2
python scripts/clean.py data/raw/pendulum.csv data/processed/pendulum.csv
Traceback (most recent call last):
  File "…/analysis-project/scripts/clean.py", line 4, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
pip install pandas matplotlib scipy pytest
Successfully installed contourpy-1.4.0 cycler-0.12.1 … scipy-1.18.1 six-1.17.0
```

</div>

<div class="grid-2 mt-sm gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🧪 **What the error shows**

The script never said that it needs pandas. The empty environment is the other laptop, tried on this one.

</div>

<div class="card card-info card-glass pad-compact">

## 🔢 **The packages pip adds**

pip also fetches what each one needs: NumPy for pandas, Pillow for Matplotlib.

</div>

</div>

<!--
Speaker: the same commands in both shells, with (.venv) in the prompt. On the
old laptop pandas was there, so nobody noticed. pytest is for the tests.
The traceback is the same one a colleague would send by e-mail. Here
it appears before the folder is sent. The line of pip install is shortened: it
lists all 17 packages. (~2 min)
-->

---
hideInToc: true
---

# **requirements.txt**: the Versions, Written Down

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **`pip freeze > requirements.txt`**

```text
contourpy==1.4.0
cycler==0.12.1
...
matplotlib==3.11.2
numpy==2.5.3
packaging==26.3
pandas==3.0.6
...
pytest==9.1.1
python-dateutil==2.9.0.post0
scipy==1.18.1
six==1.17.0
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 📌 **Pinned versions**

- `pip freeze`: every installed package, `==` its exact version
- `>` writes the list into a file

## 🔁 **On another laptop**

```text
pip install -r requirements.txt
```

In a new environment: the same 17 versions, in 12 s.

## 📁 **In Git, and not in Git**

`requirements.txt`, 17 lines, goes into Git. `.venv/`, 300 MB, does not: it is rebuilt from the file.

</div>

</div>

<!--
Speaker: the file is the environment written as text. The folder .venv can be
deleted at any time. Open requirements.txt in the editor: 17 lines; the
versions are those of the day of the installation. (~3 min)
-->

---
hideInToc: true
---

# What the File Fixes, and What It **Does Not**

<div class="card card-primary card-glass pad-compact mt-sm table-compact">

## 🧪 **The four scripts, run with two sets of versions**

| | Older versions | The versions of `requirements.txt` |
| --- | --- | --- |
| pandas, NumPy, Matplotlib, SciPy | 2.3.3, 2.3.5, 3.10.7, 1.16.2 | 3.0.6, 2.5.3, 3.11.2, 1.18.1 |
| `pendulum.csv`, `fit.json`, `report.md` | the same bytes | the same bytes |
| `pendulum_plot.png` | 20 868 bytes | 21 965 bytes |

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-success card-glass pad-compact">

## ✅ **Fixed by the file**

The versions of all 17 packages. With them the picture is the same file as well: 21 965 bytes on every run. Without them the two pictures look alike, and 1.8 % of their pixel values differ.

</div>

<div class="card card-warning card-glass pad-compact">

## ⚠️ **Not fixed by the file**

- Python itself: write the version into the README, here 3.13
- The operating system: on Windows pandas and pytest ask for two packages more, `tzdata` and `colorama`
- Libraries that are not Python packages

</div>

</div>

<div class="note-text mt-sm">The numbers of this analysis did not depend on the versions. The five lines at the start of this section did. Which case a project is in is not known until it is tried.</div>

<!--
Speaker: the honest result: here the numbers survived a change of every
version, and the picture did not. Pinning is cheap, and finding out later which
version made a difference is not. (~2 min)
-->

---
hideInToc: true
---

# **conda**, **uv** and the Same Idea

<div class="card card-primary card-glass pad-compact mt-sm table-compact">

| Tool | The packages are installed by | The file in Git | It also fixes |
| --- | --- | --- | --- |
| venv&nbsp;+&nbsp;pip | `pip install -r requirements.txt` | `requirements.txt` | nothing more |
| conda | `conda env create -f environment.yml` | `environment.yml` | Python, other libraries |
| uv | `uv pip install -r requirements.txt` | `requirements.txt` | nothing more. It is faster |

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 📄 **`environment.yml` for this project**

```yaml
name: pendulum
channels:
  - conda-forge
dependencies:
  - python=3.13
  - pip
  - pip:
      - -r requirements.txt
```

</div>

<div class="card card-info card-glass pad-compact">

## ⏱️ **Tried on one laptop**

- conda built this environment in 26 s, Python included
- uv installed the 17 packages in 2 s, pip in 12 s
- All three give the same versions of the packages

One tool per project. venv and pip come with Python, so `requirements.txt` is the form every laptop can use. conda and uv are installed separately.

</div>

</div>

<!--
Speaker: the idea is one: an empty place, a file with versions, a command that
fills the place from the file. The tools differ in speed and in how much they
fix. (~2 min)
-->

---
hideInToc: true
---

# Recommended **Extensions** for the Editor

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **`.vscode/extensions.json`**

```json
{
  "recommendations": [
    "ms-python.python",
    "bierner.markdown-mermaid"
  ]
}
```

Each entry is the identifier of an extension. It is shown on the page of the extension in the Extensions view.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🖥️ **What VS Code does with it**

- Whoever opens the folder is asked whether to install the recommended extensions
- The command **Extensions: Show Recommended Extensions** lists them
- Nothing is installed without a click

## 📁 **Where it lives**

In the folder `.vscode` of the project, under Git, next to the scripts it serves.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

♻️ It is `requirements.txt` for the editor: what the setup needs, written in a file inside the project. The two extensions here run Python files and draw the diagram of the README. The project works without them, in any editor.

</div>

<!--
Speaker: the project does not depend on VS Code. This file only saves the next
person the search for the two extensions. (~1 min)
-->

---
layout: section
hideInToc: true
---

# One **Command**

The packages and their versions are written down; the order of the four commands is still in someone's head.

<!--
Speaker: third remedy. The four commands and their order go into a file, and
the file decides what has to run. (~1 min)
-->

---
hideInToc: true
---

# Four Commands, in **Order**

```mermaid {scale: 0.6}
flowchart LR
    raw[raw/pendulum.csv] --> clean([clean.py])
    clean --> table[processed/pendulum.csv]
    table --> plot([plot.py]) --> png[pendulum_plot.png]
    table --> fit([fit.py]) --> json[fit.json]
    config[config.json] --> fit
    table --> report([report.py])
    png --> report
    json --> report
    report --> md[report.md]
```

<div class="card card-primary card-glass pad-compact mt-sm">

```text
python scripts/clean.py data/raw/pendulum.csv data/processed/pendulum.csv
data/processed/pendulum.csv: 9 rows
python scripts/plot.py data/processed/pendulum.csv results/pendulum_plot.png
results/pendulum_plot.png: 9 points
python scripts/fit.py data/processed/pendulum.csv config.json results/fit.json
results/fit.json: g = 9.84 +- 0.06 m/s^2
python scripts/report.py … results/fit.json results/pendulum_plot.png results/report.md
results/report.md: 19 lines
```

</div>

<div class="note-text mt-sm">A shell script with these four commands reruns everything, every time. Here that takes 2 s. When one stage takes an hour, it should run only when its result is out of date.</div>

<!--
Speaker: config.json has joined the diagram as one line of its source, an
arrow from config.json to fit, and git diff of the README shows exactly that
line. The commands are long, and that is fine, because nobody will type them
again. Ask: plot.py was edited, which of the four have to run? The room answers
from the diagram. The computer needs a rule. (~2 min)
-->

---
hideInToc: true
---

# When Is a File **Out of Date**?

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📐 **The rule**

A file that is made from other files is **out of date** when

1. it does not exist, or
2. one of the files it is made from was changed after it was written.

The files it is made from are its inputs **and the script** that writes it.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🕒 **The time is already stored**

```text
% ls -l results
PS> Get-ChildItem results
… 10:03 fit.json
… 10:02 pendulum_plot.png
… 10:04 report.md
```

Every file carries the time of its last change, and both shells print it. Nothing has to be recorded by hand.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The rule needs only what the diagram says: which files each stage reads and which file it writes. Applied to the stages in order, it reruns a stage exactly when something upstream of it has changed.

</div>

<div class="note-text mt-sm">The listing is shortened: both commands also print the size and the date, and <code>ls -l</code> the permissions and the owner.</div>

<!--
Speaker: the script counts as an input. A changed script gives another result
even when the data did not change. This is the point most hand-made procedures
miss. (~2 min)
-->

---
hideInToc: true
---

# The Rule, **Worked**

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: 2fr 3fr;">

<div class="card card-primary card-glass pad-compact table-compact">

## 🕒 **Last changed**

| File | Time |
| --- | --- |
| `data/raw/pendulum.csv` | 09:40 |
| `config.json` | 09:50 |
| `scripts/clean.py` | 09:55 |
| `scripts/fit.py` | 09:58 |
| `scripts/report.py` | 10:00 |
| `data/processed/pendulum.csv` | 10:01 |
| `results/pendulum_plot.png` | 10:02 |
| `results/fit.json` | 10:03 |
| `results/report.md` | 10:04 |
| `scripts/plot.py` | **10:15** |

</div>

<div class="card card-secondary card-glass pad-compact table-compact">

## 🧮 **Stage by stage**

| Output | Newest thing it is made from | Verdict |
| --- | --- | --- |
| the table, 10:01 | `clean.py`, 09:55 | up to date |
| the plot, 10:02 | `plot.py`, 10:15 | **rerun** |
| `fit.json`, 10:03 | the table, 10:01 | up to date |
| `report.md`, 10:04 | the plot, just rewritten | **rerun** |

The plot was not out of date when the report was written. It became newer than the report in step 2. The order of the stages carries a change downstream.

</div>

</div>

<!--
Speaker: do the four comparisons with the room before showing the right-hand
card. The files were given exactly these times and the rule was run: it reran
the plot and the report. (~3 min)
-->

---
hideInToc: true
---

# run_all.py: the **Stages** as a Table

<div class="card card-primary card-glass pad-compact mt-sm">

```python
"""Rebuild every result that is out of date: python run_all.py"""
import os
import subprocess
import sys
RAW = "data/raw/pendulum.csv"
TABLE = "data/processed/pendulum.csv"
PLOT = "results/pendulum_plot.png"
FIT = "results/fit.json"
REPORT = "results/report.md"
# One line per stage: the script, what it reads, what it writes.
STAGES = [
    ("scripts/clean.py", [RAW], TABLE),
    ("scripts/plot.py", [TABLE], PLOT),
    ("scripts/fit.py", [TABLE, "config.json"], FIT),
    ("scripts/report.py", [TABLE, FIT, PLOT], REPORT),
]
```

</div>

<div class="note-text mt-sm">Each stage script takes its inputs first, its output last: one line builds its command.</div>

<!--
Speaker: this file sits at the top of the project folder, next to the README.
The list is the diagram once more: four stages, each with its arrows in and
its arrow out.
Compare the four lines with the four commands two slides back: the same words,
in a table. (~2 min)
-->

---
hideInToc: true
---

# run_all.py: the **Rule** as a Function

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

```python
def out_of_date(output, sources):
    """True if output is missing or older than a source."""
    if not os.path.exists(output):
        return True
    built = os.path.getmtime(output)
    for source in sources:
        if os.path.getmtime(source) > built:
            return True
    return False
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **The two cases of the rule**

- Lines 3 and 4: the output does not exist
- Lines 5 to 8: a source is newer than the output
- Otherwise the output is up to date

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

## 🕒 **`os.path.getmtime` is the time of the last change**

```text
>>> os.path.getmtime("results/fit.json")
1791126899.169393
```

The number is the seconds since 1 January 1970: here 4 October 2026, 18:14:59. Two such numbers are compared with `>`. A larger number is a later time.

</div>

<!--
Speaker: nine lines, and every one of them is Python from the first weeks: a
function, an if, a for loop, a comparison of two floats. (~2 min)
-->

---
hideInToc: true
---

# run_all.py: the **Loop**

<div class="card card-primary card-glass pad-compact mt-sm">

```python
for script, inputs, output in STAGES:
    if out_of_date(output, [script] + inputs):
        os.makedirs(os.path.dirname(output), exist_ok=True)
        command = [sys.executable, script] + inputs + [output]
        done = subprocess.run(command)
        if done.returncode != 0:
            sys.exit(f"{script} failed, stopped")
    else:
        print(f"{output}: up to date", flush=True)
```

</div>

<div class="grid-2 mt-sm gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔍 **The new pieces**

- `[script] + inputs`: the script is a source too
- `os.makedirs`: creates `results/`
- `sys.executable`: the active Python
- `subprocess.run`: runs a command, waits

</div>

<div class="card card-warning card-glass pad-compact">

## 🚦 **The exit code decides**

`done.returncode` is the exit code of the stage. If it is not 0, the loop stops: no later stage reads the output of a failed one.

</div>

</div>

<!--
Speaker: the command list is exactly sys.argv of the stage. For the fit it is
python, scripts/fit.py, the table, config.json, fit.json. flush=True prints
the line at once, so the lines appear in the order of the stages. The whole
file has 40 lines. (~3 min)
-->

---
hideInToc: true
---

# What `run_all.py` Reruns, **Case by Case**

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 1️⃣ **Nothing is built yet**

```text
python run_all.py
data/processed/pendulum.csv: 9 rows
results/pendulum_plot.png: 9 points
results/fit.json: g = 9.84 +- 0.06 m/s^2
results/report.md: 19 lines
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 2️⃣ **Run again at once**

```text
python run_all.py
data/processed/pendulum.csv: up to date
results/pendulum_plot.png: up to date
results/fit.json: up to date
results/report.md: up to date
```

</div>

<div class="card card-accent card-glass pad-compact">

## 3️⃣ **After an edit of `plot.py`**

```text
python run_all.py
data/processed/pendulum.csv: up to date
results/pendulum_plot.png: 9 points
results/fit.json: up to date
results/report.md: 19 lines
```

</div>

<div class="card card-success card-glass pad-compact">

## 4️⃣ **After `through_origin` is set to `true`**

```text
python run_all.py
data/processed/pendulum.csv: up to date
results/pendulum_plot.png: up to date
results/fit.json: g = 9.81 +- 0.02 m/s^2
results/report.md: 19 lines
```

</div>

</div>

<div class="note-text mt-sm">In case 4 the report now reads g = 9.81 ± 0.02 m/s². One line of <code>config.json</code> was edited and one command was typed.</div>

<!--
Speaker: run all four live. In case 4 open the report afterwards: the sentence
has the new number, and nobody typed it. Set the parameter back and run once
more. (~3 min)
-->

---
hideInToc: true
---

# The Proof: Delete and **Rebuild**

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);">

<div class="card card-primary card-glass pad-compact">

## 🗑️ **Everything that was made, deleted**

```text
% rm -r data/processed results
PS> rm -r data/processed, results
python run_all.py
data/processed/pendulum.csv: 9 rows
results/pendulum_plot.png: 9 points
results/fit.json: g = 9.84 +- 0.06 m/s^2
results/report.md: 19 lines
git status
On branch main
nothing to commit, working tree clean
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **What Git has just checked**

- The results were committed before
- After the rebuild: the same bytes
- The picture too: versions pinned

## 🔢 **The same check by checksum**

```text
% shasum -a 256 results/report.md
PS> (Get-FileHash results/report.md).Hash
1bf0d728…fb3f
```

Equal before and after, in both shells.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-sm">

✅ The answer to the paper at the start: `python run_all.py`. `data/processed` and `results` can be deleted; `data/raw`, `scripts` and `config.json` cannot.

</div>

<!--
Speaker: this is the acceptance test of the whole lecture. Do it live, in the
shell of your laptop, and set it beside the lists on the board. Lines after
the delete are the same in both shells; git status --short between the delete
and the rebuild lists the three results as D, deleted. In PowerShell rm is
Remove-Item and -r is -Recurse. PowerShell writes the
checksum in upper case. (~3 min)
-->

---
hideInToc: true
---

# **Make**: the Rule in a Makefile

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: minmax(0, 5fr) minmax(0, 3fr);">

<div class="card card-primary card-glass pad-compact">

## 📄 **`Makefile`**

```makefile
RAW    = data/raw/pendulum.csv
TABLE  = data/processed/pendulum.csv
PLOT   = results/pendulum_plot.png
FIT    = results/fit.json
REPORT = results/report.md

$(REPORT): $(TABLE) $(FIT) $(PLOT) scripts/report.py
	python scripts/report.py $(TABLE) $(FIT) \
	    $(PLOT) $(REPORT)

$(TABLE): $(RAW) scripts/clean.py
	python scripts/clean.py $(RAW) $(TABLE)

$(PLOT): $(TABLE) scripts/plot.py
	python scripts/plot.py $(TABLE) $(PLOT)

$(FIT): $(TABLE) config.json scripts/fit.py
	python scripts/fit.py $(TABLE) config.json $(FIT)
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **One rule per file**

- Before the colon: the file to make
- After it: its sources
- Below, after a **Tab**: the command

```text
% touch scripts/plot.py
% make -n
python scripts/plot.py …
python scripts/report.py …
```

`make -n` prints the commands, runs nothing. Spaces in place of the Tab: `*** missing separator.  Stop.`

</div>

</div>

<!--
Speaker: make builds the first rule and whatever it needs, by the rule of the
file times. Make was written at Bell Labs in 1976 to rebuild programs from
their source files; a file with data is rebuilt by the same rule. The
make -n run is on macOS, in zsh. The Makefile and run_all.py say the same thing. Run on the same
project, make produced the same four files with the same checksums. touch sets
the time of a file to now without changing it. (~3 min)
-->

---
hideInToc: true
---

# Make on **Windows**, and Larger Pipelines

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## 🪟 **Where `make` is**

- macOS: comes with the developer tools that also bring Git
- Windows: not there. PowerShell does not include it, and neither does Python

On Windows it has to be installed separately. `run_all.py` needs nothing but the Python the project uses anyway, and it runs the same in zsh and in PowerShell.

</div>

<div class="card card-secondary card-glass pad-compact">

## 📈 **When the pipeline grows**

- **Snakemake**: rules like those of Make, written in a Python dialect. One rule serves a hundred input files, and stages can be sent to a cluster
- Some tools, DVC among them, compare the **content** of files, by a checksum, and not their times

## ⚠️ **The limit of file times**

A freshly cloned folder has new times on every file. They no longer say what was built from what. Here that does no harm: the cleaned table is not in Git, so a fresh copy runs all four stages.

</div>

</div>

<!--
Speaker: nobody in this room needs Snakemake for the project. The name is for
the day a pipeline has fifty inputs. (~2 min)
-->

---
layout: section
hideInToc: true
---

# **Tests**

One command rebuilds the same bytes every time; the same bytes are not yet shown to be the right ones.

<!--
Speaker: fourth remedy. The pipeline now gives the same result every time. That
says nothing about whether the result is right. (~1 min)
-->

---
hideInToc: true
class: fill
---

# A Wrong Result That Ran **Without an Error**

<div class="fig-fill grid-2 mt-sm gap-md">

<div class="card card-success card-glass pad-compact">

## ✅ **`clean.py` as it is**

<img class="fig" src="/figures/viz_workflows_pendulum_plot.svg" alt="Time of 10 swings against length: nine points on a curve that flattens">

</div>

<div class="card card-warning card-glass pad-compact">

## ❌ **`decimal=","` left out**

<img class="fig" src="/figures/viz_workflows_pendulum_plot_decimal_comma.svg" alt="The same plot with the times read as text: nine points on a straight line">

</div>

</div>

<!--
Speaker: let the room look at the right-hand picture first and ask what is
wrong. The points lie on a straight line, and T grows as the square root of L.
The labels of the y axis give it away: 9,02 and 11,05 are texts. (~2 min)
-->

---
hideInToc: true
---

# The Times Read as **Text**

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 🔍 **What happened**

- pandas reads `9,02` as text
- `clean.py`: exit code 0, writes `20,"9,02"`
- `plot.py`: exit code 0; Matplotlib places texts at equal steps, in the order they come

</div>

<div class="card card-secondary card-glass pad-compact">

## 💥 **Where it is noticed**

- Two stages later, in `fit.py`: `TypeError: unsupported operand type(s) for /: 'str' and 'int'`
- The message names neither the comma nor `clean.py`

</div>

</div>

<!--
Speaker: every stage ended with exit code 0, so run_all.py went on. With a
plot as the last stage, nothing would have been noticed. (~1 min)
-->

---
hideInToc: true
---

# A Test States a Fact with **assert**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## ✔️ **`assert`**

```text
>>> assert 2 + 2 == 4
>>> assert 2 + 2 == 5
Traceback (most recent call last):
  …
AssertionError
```

`assert` is followed by an expression. If it is true, nothing happens. If it is false, the program stops with an `AssertionError`.

</div>

<div class="card card-secondary card-glass pad-compact">

## 📓 **Facts known without the script**

From the lab notebook and from the raw file opened in the editor:

- There are nine measurements. The line with the mean is not one
- The cleaned table has the columns `length_cm` and `t10_s`
- The first time is 9.02 s, a number

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

A **test** is a small function that calls a piece of the analysis and asserts one such fact about what comes back. It is written once and run by the computer every time. The fact comes from outside the code: from the notebook, from the theory, or from a case worked by hand.

</div>

<!--
Speaker: looking at the output is also a test, done once, by a person, on a
good day. An assert is the same look, written down. (~2 min)
-->

---
hideInToc: true
---

# The First **Test File**

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **`tests/test_clean.py`**

```python
from scripts.clean import clean

RAW = "data/raw/pendulum.csv"


def test_nine_measurements():
    assert len(clean(RAW)) == 9


def test_two_columns():
    table = clean(RAW)
    assert list(table.columns) == ["length_cm", "t10_s"]


def test_decimal_comma_is_read():
    table = clean(RAW)
    assert table["t10_s"].iloc[0] == 9.02
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🔍 **How it is built**

- Line 1 imports the function under test. This is why `clean.py` is a module
- Each test is a function without arguments. It calls `clean` and asserts one fact
- The name of the test says which fact
- `.iloc[0]` is the first value of the column

## 🏷️ **Two rules for names**

The file is named `test_….py`, and each function `test_…`. That is how the tests are found.

</div>

</div>

<!--
Speaker: three facts from the previous slide, three functions. The folder tests
sits at the top of the project, next to scripts. (~2 min)
-->

---
hideInToc: true
---

# Running **pytest**

<div class="card card-primary card-glass pad-compact mt-sm">

```text
python -m pytest
============================= test session starts ==============================
platform darwin -- Python 3.13.9, pytest-9.1.1, pluggy-1.6.0
rootdir: …/analysis-project
collected 3 items
tests/test_clean.py ...                                                  [100%]
============================== 3 passed in 0.21s ===============================
```

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🔍 **What pytest does**

- Finds the files `test_*.py`
- Runs every function `test_*`
- One dot per test passed
- Exit code 0 if all passed, 1 if not

</div>

<div class="card card-info card-glass pad-compact">

## ⌨️ **`python -m pytest`, from the project folder**

The project folder is on the search path of `import`, so `from scripts.clean import …` is found. The bare `pytest`: `No module named 'scripts'`.

</div>

</div>

<!--
Speaker: pytest was installed with pip into the environment. Run it. Three dots, 0.21 seconds. From now on this is typed after
every change of clean.py. VS Code shows the same tests under the flask icon of
the Activity Bar. (~2 min)
-->

---
hideInToc: true
---

# Reading a **Failure**

<div class="card card-warning card-glass pad-compact">

## ❌ **`decimal=","` taken out of `clean.py`**

```text
tests/test_clean.py ..F                                                  [100%]
=================================== FAILURES ===================================
__________________________ test_decimal_comma_is_read __________________________

    def test_decimal_comma_is_read():
        table = clean(RAW)
>       assert table["t10_s"].iloc[0] == 9.02
E       AssertionError: assert '9,02' == 9.02

tests/test_clean.py:17: AssertionError
========================= 1 failed, 2 passed in 0.24s ==========================
```

</div>

<div class="grid-3 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 1️⃣ **Which test**

`..F`: the third. Its name is in the line of underscores: the decimal comma is not read.

</div>

<div class="card card-secondary card-glass pad-compact">

## 2️⃣ **Which line**

The line marked `>`, line 17 of the test file.

</div>

<div class="card card-accent card-glass pad-compact">

## 3️⃣ **Which values**

The line marked `E`: the text `'9,02'` on the left, the number 9.02 on the right.

</div>

</div>

<!--
Speaker: break clean.py live, run pytest, read the three parts aloud, put the
argument back, run again. The other two tests still pass: nine rows and two
columns are right even with the comma unread. One test per fact. (~3 min)
-->

---
hideInToc: true
---

# Floats in a **Test**

<div class="card card-warning card-glass pad-compact mt-sm">

## ❌ **Compared with `==`**

```python
period = table["t10_s"].iloc[0] / 10
assert period == 0.902
```

```text
E   assert np.float64(0.9019999999999999) == 0.902
```

Neither 9.02 nor 0.902 has an exact float: the division lands on the neighbour of `0.902`.

</div>

<div class="card card-success card-glass pad-compact mt-sm">

## ✅ **Compared with a tolerance**

```python
assert period == pytest.approx(0.902)
```

`pytest.approx(0.902)`: 0.902 ± 9.0 × 10⁻⁷, one part in a million. The test passes.

</div>

<div class="note-text mt-sm">A <strong>computed</strong> number is compared with a tolerance; a wider one: <code>pytest.approx(9.81, abs=0.06)</code>.</div>

<!--
Speaker: this is 0.1 + 0.2 again, met in the room's own data. The file needs
import pytest at its top. The 9.02 of the first test was only read from the
file: for all nine times of the table the float that was read equals the
float that is typed, and == holds. The first period of the table is the example. (~2 min)
-->

---
hideInToc: true
---

# A Test with a **Known Answer**

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: auto minmax(0, 1fr);">

<div class="card card-primary card-glass pad-compact">

## 📄 **`tests/test_fit.py`**

```python
import math
import numpy as np
import pytest
from scripts.fit import fit_g, g_from_slope
...
def test_fit_recovers_known_g():
    length = np.array([0.2, 0.4, 0.6, 0.8, 1.0])   # m
    period = 2 * math.pi * np.sqrt(length / 9.81)  # s, no noise
    g, g_error = fit_g(length, period)
    assert g == pytest.approx(9.81)
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🎯 **Data made from the answer**

- Five periods from the formula, with g = 9.81 put in
- The fit gives 9.809999983527122; `approx` accepts it

## 🔍 **Not tested here**

The division by 100 and by the number of swings, in `main()`

</div>

</div>

<div class="note-text mt-sm">Both files together: <code>5 passed in 0.49s</code>.</div>

<!--
Speaker: the ... hides the first test of the file, test_g_from_slope: the
slope 4 s^2/m belongs to g = pi^2. fit_g returns the g that was put into the
data; a mistake in that function would show here. This is how fits are
checked in particle physics as well: simulated
events with a known mass go through the same code as the data, and the code
must return that mass. (~3 min)
-->

---
hideInToc: true
---

# What to **Test** in an Analysis

<div class="grid-2 mt-md gap-md">

<div class="card card-success card-glass pad-compact">

## ✅ **Worth a test**

- The cleaning: the number of rows, the columns, that numbers are numbers
- Values that cannot be: a time below zero, a length of 0
- A formula, on an input with a known answer
- A fit, on data made from a known answer
- Every mistake that was found once: first the test that fails, then the repair

</div>

<div class="card card-warning card-glass pad-compact">

## ❌ **Not worth a test**

- The colours and the fonts of a plot
- The wording of a label
- That pandas reads a CSV file: pandas has its own tests
- A number that changes on every run by design

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

A test checks logic that has a right answer. It does not check taste. Five tests of this kind took one page of code, and they run in half a second. They are run before every commit and before every result that leaves the laptop.

</div>

<!--
Speaker: the fifth line on the left is the habit that matters most. A mistake
that was found by accident gets a test, so that it cannot come back unseen.
(~2 min)
-->

---
hideInToc: true
---

# `run_all.py` Runs the **Tests** First

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **Three lines more in `run_all.py`, before the loop**

```python
tests = subprocess.run([sys.executable, "-m", "pytest", "-q"])
if tests.returncode != 0:
    sys.exit("tests failed, nothing rebuilt")
```

```text
python run_all.py
.....                                              [100%]
5 passed in 0.45s
data/processed/pendulum.csv: up to date
results/pendulum_plot.png: up to date
results/fit.json: up to date
results/report.md: up to date
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🚦 **The exit code of pytest decides**

- pytest ends with 0 only if every test passed
- With the comma mistake in `clean.py` the command ends with `1 failed, 4 passed` and `tests failed, nothing rebuilt`
- No result is written by code that fails its tests

`-q` is the short output: one line of dots.

</div>

</div>

<!--
Speaker: run it with the broken clean.py once more. Nothing in results/ is
touched. (~2 min)
-->

---
layout: section
hideInToc: true
---

# Beyond **One Laptop**

The tests run before every rebuild, on this laptop; another person, another computer and a later time are still untried.

<!--
Speaker: the project now rebuilds on this laptop. (~1 min)
-->

---
hideInToc: true
---

# What Goes into **Git**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 2fr 1fr;">

<div class="card card-primary card-glass pad-compact table-compact">

## 📁 **Each kind of file**

| Files | In Git | Reason |
| --- | --- | --- |
| `scripts/`, `tests/`, `run_all.py`, `config.json` | yes | written by hand |
| `requirements.txt`, `README.md`, `.vscode/extensions.json` | yes | by hand or `pip freeze` |
| `data/raw/pendulum.csv` | yes | 130 bytes, ours to share |
| `results/` | if small | `git status` checks a rebuild |
| `data/processed/` | no | rebuilt by one command |
| `.venv/`, `__pycache__/`, `.pytest_cache/` | no | 300 MB, tied to one folder |

</div>

<div class="card card-secondary card-glass pad-compact">

## 📄 **`.gitignore`**

```text
.venv/
__pycache__/
.pytest_cache/
data/processed/
```

One pattern per line: Git neither lists nor adds these files.

</div>

</div>

<!--
Speaker: the rule is short: what a person wrote goes in, what a command can
make again stays out. The small results are the exception, kept as the record
to compare a rebuild with. A raw file that is large, or not yours to pass on,
stays out as well; the README then says where to fetch it and gives its
checksum. (~2 min)
-->

---
hideInToc: true
---

# The README's **How to Rebuild**, for the Pipeline

<div class="grid-2 mt-sm gap-md" style="grid-template-columns: minmax(0, 6fr) minmax(0, 7fr);">

<div class="card card-secondary card-glass pad-compact">

## 📄 **Lecture 4: one step per file**

```md
1. The cleaned pendulum table,
   97 bytes, SHA-256 `be05af03…`:
   `python scripts/clean_pendulum.py`
2. `D0_valid.csv`: one line
   per shell
```

Right for one script. Four stages would need four lines in the right order, and no line says which packages they import.

</div>

<div class="card card-primary card-glass pad-compact">

## 📄 **Today: an environment, then one command**

```md
## How to rebuild

Needs Python 3.13.
Once, in the project folder:

- zsh: `python3 -m venv .venv`, then
  `source .venv/bin/activate`
- PowerShell: `python -m venv .venv`, then
  `.venv\Scripts\Activate.ps1`
- Both: `pip install -r requirements.txt`

Every time: `python run_all.py`.
Table: 97 bytes, SHA-256 `be05af03…`.
```

</div>

</div>

<div class="card card-info card-glass pad-compact mt-sm">

🧪 Tested on a fresh copy, with the lines of one shell only: `5 passed`, four stages, `report.md` with the checksum `1bf0d728…` in zsh and in PowerShell.

</div>

<!--
Speaker: the section of Lecture 4 named one script and its checksum. The
pipeline replaces its first line; the D0 line stays below it. On a fresh copy
the first run of the tests took 5 s, the next 0.5 s. A fresh git clone, built
this way, ends with git status clean. The section passes when someone else
follows it on another laptop without asking a question. (~2 min)
-->

---
hideInToc: true
---

# **Continuous Integration**

<div class="grid-2 mt-md gap-md" style="grid-template-columns: 3fr 2fr;">

<div class="card card-primary card-glass pad-compact">

## 📄 **`.github/workflows/rebuild.yml`**

```yaml
name: rebuild
on: [push]

jobs:
  rebuild:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt
      - run: python run_all.py
```

</div>

<div class="card card-secondary card-glass pad-compact">

## 🤖 **A server follows the README**

- After every `git push`, GitHub starts a fresh Linux machine
- It copies the project, installs Python 3.13, runs the two lines of How to rebuild
- An exit code other than 0: a red cross on the commit

</div>

</div>

<div class="note-text mt-sm">This is <strong>GitHub Actions</strong>. It needs the project on GitHub. GitLab has the same service with a file named <code>.gitlab-ci.yml</code>.</div>

<!--
Speaker: the fresh-copy test of How to rebuild, done by a machine after every
push, without anyone remembering to do it. The name says it: every change is
integrated and checked at once, not at the end. The file is YAML, a format like JSON with indentation in place of
braces. (~2 min)
-->

---
hideInToc: true
---

# **Docker**: the Operating System in a Container

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 📄 **`Dockerfile`**

```dockerfile
FROM python:3.13-slim
WORKDIR /project
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "run_all.py"]
```

A **container image**: a small Linux system with Python, the packages and the project. `docker build` makes it, `docker run` starts it wherever Docker is.

</div>

<div class="card card-secondary card-glass pad-compact">

## 🎯 **What it is for**

- Software that pip cannot install: compiled libraries, the analysis frameworks of the experiments
- The same system on a laptop, on a cluster and in continuous integration
- An analysis that must still run in ten years

## ⚖️ **What it costs**

Docker must be installed; the image holds a whole system: 300 MB for this project's packages alone.

</div>

</div>

<div class="note-text mt-md">Code in Git, packages in <code>requirements.txt</code>, Python in the README: a container fixes the layer below, the operating system.</div>

<!--
Speaker: named so that the word is known when it comes up. Nobody needs it for
a project of four scripts: for four Python scripts, requirements.txt is
enough. This Dockerfile is shown as an example and was not
built for the slides. (~2 min)
-->

---
hideInToc: true
---

# Large Data: a **Pointer** in Git

<div class="grid-2 mt-md gap-md">

<div class="card card-warning card-glass pad-compact">

## ⚠️ **Why not the file itself**

Git keeps every version of every file, in every copy of the project. `D0_KPi.csv` has 3 926 142 bytes. Each changed version adds to the history, and every `git clone` downloads all of it. A detector dataset has gigabytes.

</div>

<div class="card card-primary card-glass pad-compact">

## 📄 **What Git LFS commits in its place**

```text
version https://git-lfs.github.com/spec/v1
oid sha256:25c3c97299ea844f27308fde…c1505136
size 3926142
```

Three lines: the format, the SHA-256 of the file, its size. The file itself is kept on a separate server and fetched by its hash.

</div>

</div>

<div class="grid-2 mt-md gap-md">

<div class="card card-secondary card-glass pad-compact">

## 🧰 **Git LFS and DVC**

**Git LFS** is an extension of Git, and GitHub supports it. **DVC** does the same with storage of your choice and can also record pipelines. Both replace the file by its checksum.

</div>

<div class="card card-info card-glass pad-compact">

## 📌 **For data that is already published**

No tool is needed. The README gives the address and the DOI of the record and the checksum of the file. The hash is the identity of the file.

</div>

</div>

<!--
Speaker: the three lines are what git lfs pointer prints for this file. The
hash is its SHA-256: 25c3c972 at the start, c1505136 at the end. (~2 min)
-->

---
hideInToc: true
---

# **FAIR**: Data That Others Can Use

<div class="grid-2 gap-md mt-md">

<div class="card card-primary card-glass pad-compact">

## 🔍 **Findable**

- A persistent identifier: a DOI
- A description that search engines can read
- An entry in a catalogue

</div>

<div class="card card-secondary card-glass pad-compact">

## 🌐 **Accessible**

- Fetched by its identifier over an open protocol such as HTTPS
- The description stays online even when the data is withdrawn

</div>

<div class="card card-accent card-glass pad-compact">

## 🔗 **Interoperable**

- Open formats: CSV, JSON, Markdown, PNG, ROOT
- Columns with names and units
- Common vocabularies: ISO 8601 dates, SI units

</div>

<div class="card card-success card-glass pad-compact">

## ♻️ **Reusable**

- A licence that says what is allowed
- Provenance: where the data came from and what was done to it
- The conventions of the field

</div>

</div>

<div class="note-text mt-sm">Wilkinson et al., <em>The FAIR Guiding Principles for scientific data management and stewardship</em>, Scientific Data 3, 160018 (2016). The principles were written for data. The same four questions can be asked of code.</div>

<!--
Speaker: FAIR is the standard that funders and journals now ask for. It does
not say "open": data can be FAIR and need a login. It says that a stranger, or
a program, can find out what the data is and how to get it. (~2 min)
-->

---
hideInToc: true
---

# FAIR, Checked on **Two Cases**

<div class="grid-2 mt-md gap-md">

<div class="card card-primary card-glass pad-compact">

## 🏛️ **The LHCb file, record 401**

- **F**: the DOI 10.7483/OPENDATA.LHCb.E7EJ.JUWR and a page on the CERN Open Data portal
- **A**: one file of 1 289 541 bytes, over HTTPS, without a login
- **I**: a ROOT file, read by free software
- **R**: the licence CC0, a sentence on how the events were selected, a pointer to the analysis code

</div>

<div class="card card-secondary card-glass pad-compact">

## 📁 **The pendulum project, today**

- **F**: a README. Missing: a DOI and a public address
- **A**: nothing yet. Missing: a public repository
- **I**: CSV, JSON and Markdown, with units in the column names
- **R**: provenance, pinned versions, one command, tests, and a `LICENSE` file, as Lecture 4 asks

</div>

</div>

<div class="card card-info card-glass pad-compact mt-md">

The project folder already serves I and R. The other two need a public place: a repository on GitHub or GitLab, and for a finished version an archive such as **Zenodo**, which stores a copy and gives it a DOI.

</div>

<!--
Speaker: the room has used record 401 since Lecture 2, from the receiving
end: its DOI and its licence are what Lecture 4 asks the README to name. The
right card is the same check on their own work. (~3 min)
-->

---
hideInToc: true
---

# **Recap** — You Can Now…

<div class="stack-tight mt-sm">

<div class="card card-success card-glass pad-compact">

✅ Turn a script with file names in its code into a command with **arguments, options and a help text**

</div>

<div class="card card-success card-glass pad-compact">

✅ Keep the parameters of an analysis in a **config file** and its numbers in a result file

</div>

<div class="card card-success card-glass pad-compact">

✅ Build a **virtual environment**, pin its versions in `requirements.txt` and rebuild it elsewhere

</div>

<div class="card card-success card-glass pad-compact">

✅ State when a file is **out of date** and rebuild a pipeline with **one command**

</div>

<div class="card card-success card-glass pad-compact">

✅ Write a **test** from a fact you know, run pytest and read a failure

</div>

<div class="card card-success card-glass pad-compact">

✅ Draw a pipeline in **Mermaid** and say what CI, Docker, Git LFS and **FAIR** are for

</div>

</div>

<!--
Speaker: the "you can now" beat. Ask which of the six the room would add to its
own project first. (~1 min)
-->

---
hideInToc: true
---

# The Four **Aims**, Answered

<div class="grid-2 mt-sm gap-md">

<div class="card card-primary card-glass pad-compact">

## 🔧 **Tool agnosticism**

*Lecture 1: "A file anyone can open."* `run_all.py` and a Makefile state one rule; CSV, JSON, Markdown and Mermaid are plain text; the lines run in zsh and in PowerShell.

</div>

<div class="card card-secondary card-glass pad-compact">

## ♻️ **Reproducibility**

*"If someone else, or future you, cannot rebuild your result, it is not yet a result."* `requirements.txt`, `config.json` and How to rebuild: a fresh copy gives the same bytes.

</div>

<div class="card card-accent card-glass pad-compact">

## ⚙️ **Automation**

*"Do it once by hand, twice by script."* `run_all.py` tests, finds what is out of date and runs it. Nobody types 9.84 into the report.

</div>

<div class="card card-success card-glass pad-compact">

## 📁 **Efficient work with data & files**

*"Knowing which file is which."* `data/raw` is never written, `results` is deleted at will, and the README holds the checksum.

</div>

</div>

<div class="card card-info card-glass pad-compact mt-sm">

🗑️ **Delete `results/`. Now what?** `python run_all.py`: five tests pass, the three stages that write into `results/` run, `git status` is clean. The rule of Lecture 1 holds for this folder.

</div>

<div class="note-text mt-sm">Lecture 1 asked: <em>"I send you only 9.84. How do you check it?"</em> The answer: send this folder.</div>

<!--
Speaker: this is the last scheduled lecture, so this slide closes the course.
The four cards are the aims of Lecture 1, each with a sentence of it;
under each is the file that now makes it true. Point at each file with the
project open in VS Code, then read the last card: the question of the first
slide, answered. The last line goes back to Ben's 9.84 of Lecture 1: an
unweighted line with a free intercept, which is fit.py with through_origin
false, the method written down in fit.py and config.json.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# Check **Yourself**

Questions on this lecture, for after it. They are not part of the lecture time.

---
hideInToc: true
---

<MCQ
  question="Last changed: raw data 08:10, `clean.py` 08:20, `plot.py` 08:25, the table 08:30, the plot 08:31, `fit.json` 08:32, the report 08:33, `fit.py` 08:50, all other files 08:00. Which stages does `run_all.py` run?"
  :options="[
    'All four, because a script was edited',
    'Only the fit, because only <code>fit.json</code> is older than its script',
    'The fit and the report',
    'None, because every output exists'
  ]"
  :correct="2"
  explanation="The table and the plot are newer than everything they are made from. fit.json (08:32) is older than fit.py (08:50), so the fit runs. Its new output is then newer than the report, so the report runs as well."
/>

---
hideInToc: true
---

<MCQ
  question="A script is started as `python scale.py data.csv --factor 2.5`. Inside, without argparse, what is `sys.argv[3]`?"
  :options="[
    'The number 2.5',
    'The string <code>2.5</code>',
    'The string <code>--factor</code>',
    'Nothing: the list has only three entries'
  ]"
  :correct="1"
  explanation="sys.argv is the list of words: scale.py, data.csv, --factor, 2.5. Counting starts at 0, so entry 3 is the last word, and every entry is a string. With argparse, type=float would turn it into the number 2.5."
/>

---
hideInToc: true
---

<MCQ
  question="A test contains `assert 0.1 * 3 == 0.3` and fails. Which line is the right repair?"
  :options="[
    '<code>assert 0.1 * 3 == pytest.approx(0.3)</code>',
    '<code>assert round(0.1 * 3) == 0.3</code>',
    '<code>assert 0.1 * 3 = 0.3</code>',
    'Remove the test: floats cannot be tested'
  ]"
  :correct="0"
  explanation="0.1 * 3 is 0.30000000000000004, because 0.1 has no exact float. pytest.approx(0.3) accepts values within one part in a million of 0.3. round(0.1 * 3) is 0, and a single = is not a comparison."
/>

---
hideInToc: true
---

<MCQ
  question="`pip install requests` in an empty environment installs 5 packages. `pip freeze > requirements.txt` then writes how many lines, and why?"
  :options="[
    '1, the package that was asked for',
    '5, each with <code>==</code> and its version',
    '6, because pip itself is listed',
    '0, until the file is added to Git'
  ]"
  :correct="1"
  explanation="pip freeze lists every installed package with its exact version, whether it was asked for or came as a dependency. pip itself is left out. In the lecture four packages were asked for and the file had 17 lines."
/>

---
hideInToc: true
---

<MCQ
  question="`data/processed` and `results` are deleted, then `python run_all.py` runs. `git status` reports that `results/pendulum_plot.png` is modified, and nothing else. What is the most likely cause?"
  :options="[
    'The raw data file was changed',
    'The fit gave another value of g',
    'A package, for example Matplotlib, has another version than at the last commit',
    'Git cannot compare pictures, so it always reports them as modified'
  ]"
  :correct="2"
  explanation="The text results have the same bytes, so the data and the numbers are unchanged. A picture drawn by another version of Matplotlib differs in some pixels. Git compares bytes and reports any difference, for pictures as for text. Installing from requirements.txt gives the old picture back."
/>

---
hideInToc: true
---

<MCQ
  question="Which of these is most worth a test?"
  :options="[
    'The shade of blue of the points in the plot',
    'That the cleaned table has as many rows as there are measurements in the lab notebook',
    'The resolution of the saved picture',
    'The wording of the axis label'
  ]"
  :correct="1"
  explanation="A test is for logic with a right answer that comes from outside the code: a count, a formula on a known input, a value that cannot be. The look of a plot is a choice, not a correctness question."
/>

---
hideInToc: true
---

<MCQ
  question="In PowerShell, `python scripts/clean.py` is run without its two file names. Which line then prints the exit code, 2?"
  :options="[
    '<code>echo $?</code>',
    '<code>$?</code>',
    '<code>$LASTEXITCODE</code>',
    '<code>sys.exit()</code>'
  ]"
  :correct="2"
  explanation="PowerShell keeps the exit code of the last program in $LASTEXITCODE. Its own $? holds only True or False, here False. echo $? is the zsh form, and sys.exit() is Python, not a shell command."
/>
