# The Seminars: How They Work

Every lecture is paired with a **hands-on seminar** of the same number, from
Seminar 1 with Lecture 1 to Seminar 14 with Lecture 14. A seminar takes
about two hours (Seminar 4, the first Python, 15 minutes more), all of it in
class: there is no homework, and no session needs a file from an earlier
one. The seminars practise the course's four aims:
🔧 tool-agnosticism, ♻️ reproducibility, ⚙️ automation, 📁 efficient work
with data and files.

## One question per seminar { #questions }

The daily record of the Vilnius station since 1881 is used in Seminars 1, 2,
6, 9, 11 and 14; the others use other open data.

| Seminar | The question | New in this session | Folder |
|--|--|--|--|
| [1 · Data](seminar_01.md) | Do NOAA's daily record and the State Data Agency's table give the same July for Vilnius? | VS Code, its Hex Editor, a README | `vilnius-s01` |
| [2 · Inside a Computer](seminar_02.md) | How large is the Vilnius record: as text, zipped, as a spreadsheet file, and open in a spreadsheet? | a logic simulator, the process list | `inside-a-computer` |
| [3 · Command Line](seminar_03.md) | For how long was NASA's web server silent in August 1995? | the shell, a script `rebuild.sh` | `log-seminar` |
| [4 · Python](seminar_04.md) | By how much did the Arctic's December sea ice change per decade? | Python, conda | `co2-s04` |
| [5 · Git and GitHub](seminar_05.md) | Your partner proposes a change to your repository: what exactly does it change, and do you take it? | Git, GitHub | `s05` |
| [6 · Visualisation](seminar_06.md) | Which bin width and which chart tell a visitor how long to wait for the next eruption of Old Faithful? | Matplotlib | `figures-s06` |
| [7 · pandas](seminar_07.md) | Was the ozone over New York in the summer of 1973 higher on hot days? | pandas | `seminar-07` |
| [8 · NumPy](seminar_08.md) | How sure is a number, and how do you check the ± a program hands you? | NumPy | `uncertainty-s08` |
| [9 · SciPy](seminar_09.md) | How fast has Vilnius warmed, with what ±, and does the tool change the answer? | SciPy | `fit-seminar` |
| [10 · Signal and Background](seminar_10.md) | How many D⁰ decays are in the LHCb file, and what is their mass? | uproot, for ROOT files | `peak-s10` |
| [11 · Snakemake](seminar_11.md) | Has the warming around the Baltic Sea sped up since 1990, and can one command rebuild the answer? | Snakemake | `workflow-seminar` |
| [12 · Algorithms](seminar_12.md) | Which two airports of Germany are nearest to each other, and how many distances did it take to find them? | `bisect` and `time`, from Python's standard library | `algorithms` |
| [13 · Computing](seminar_13.md) | How long does this laptop need for one month and for one year of New York taxi trips, and do four processes help? | `multiprocessing`, pyarrow for Parquet files | `computing-s13` |
| [14 · scikit-learn](seminar_14.md) | How well does an LLM find the daily maxima that NOAA flagged in the Vilnius record? | scikit-learn | `ml-seminar` |

In Seminars 8, 9 and 10 the showcase answers the question above, and the
pairs then solve a second one on other data: Newcomb's timing of light (8), the
periods of exoplanets (9), the J/ψ in CMS events (10).

- **Every seminar stands on its own.** It starts in a new, empty folder and
  hands out no file: the data are typed from the page or fetched from a
  public address, with the source, and the licence where one is named, on
  the page.
- **Installs are part of the session:** VS Code in Seminar 1; Git in
  Seminar 3, on Windows with Git Bash; Miniforge and the Python extension of
  VS Code in Seminar 4; a GitHub account in Seminar 5.
  Whoever missed one follows [Setup](../setup.md) or, for Seminar 4,
  [Install Python and Git](install_python_git.md).
- **The terminal**, from Seminar 3: zsh on macOS and Git Bash on Windows, in
  the terminal of VS Code. The lines typed are the same in both.
- **Git**, installed in Seminar 3, is used in Seminar 5, in Seminar 11 (a
  commit and a fresh clone on the same laptop) and in the project steps that
  commit or clone.

## The conda environments { #environments }

Seminars 1 to 3 need no Python and make no environment. After that there
are two, `analysis` for the seminars and `project` for a student's project:

| | `analysis` | `project` |
|--|--|--|
| For | the seminar of the day | your own project |
| Made in | Part 1 of each page from [Seminar 4](seminar_04.md#start) on, by the `conda create` line there | [Seminar 11, section 9](seminar_11.md#project-env), from the `environment.yml` in the project's folder |
| Holds | Python and the packages of the day; an older `analysis` is replaced (Seminar 13 adds to it instead) | the packages the project's scripts import |
| Used in | Seminars 4 to 14 | the project steps of Seminars 11, 12 and 13 |

The packages come from conda-forge, with one exception: Snakemake, in
Seminar 11, comes from the channel bioconda. From Seminar 4 on, each session
writes its environment into `environment.yml`.

## How a page works

A seminar has four parts. **Set up** makes the day's folder and, from
Seminar 4 on, the environment. In the **Showcase** the lecturer runs three
to five examples from the page, with what to notice and questions for the
room; one of them puts a question to a chat tool or a coding agent and checks
what comes back. A card of the tools or calls used closes it. Then **the
problem**, worked on in pairs with any tools, an LLM included: predict,
solve, check the machine's work, hand in. Hints and a worked solution are
folded under it. In **Show and discuss** a few pairs show their answer. Near
the top, "If time runs short" names what to leave out. The **▶ Steps**
button (bottom right) shows the page one step at a time.

## The check log, `AI_USE.md` { #check-log }

Each session's folder has a file `AI_USE.md` (in Seminar 5 it is in the
repository `temp-2024`), with one entry of four lines per result:

```text
- Tool: its name, what it was given, the date.
- Predicted: the value expected before asking, with a reason.
- Verified: the check, its number.
- Validated: the check, its number.
```

**Verified** sets the result against its specification: the rows counted,
the unit, a few values by hand. **Validated** sets the specification against
the question: a second source, a reference, the prediction. A kind that was
not checked is written "not checked". The project has its own `AI_USE.md` in
the same form. The [Course map of the checks](../checks.md) lists the
checks of the lectures.

## The folder of a seminar

The folders are named in the table above. Seminar 11 ends with this layout:

```text
workflow-seminar/
|- Snakefile            # the rules: what each step reads and writes
|- environment.yml      # the conda environment `analysis`
|- AI_USE.md            # the check log
|- data/
|  |- raw/              # the files as downloaded
|- scripts/             # the Python scripts that the rules run
|- results/             # yearly means, fits, the table and the figures, made by the rules
|- dag.svg              # the workflow as a picture
|- .gitignore           # keeps data/ and results/ out of Git
```

Deleting `results/` and running `snakemake -c 4` makes the yearly means, the
fits, the table, the figures and the test result again.
The project's one command, written in the same seminar, uses the same two
folders, `data/raw` and `results`.

## Seminars and your project

| | **The seminars** | **Your project** |
|--|--|--|
| What | One hands-on session per lecture on open data | One project of your own, developed through the course in a GitHub repository |
| Topic | Set by the page | **Your choice**: the question and the data |
| Continuity | Each seminar starts from an empty folder | Developed through the course, one step per project section |
| Assessed | No | Yes, the whole grade: the repository, a one-page report, a short video, a presentation after the last lecture (see [Lecture 1](../lectures/lecture_1.md)) |

Every page has a line "With your own project data": the seminar's method,
applied to your own project. Twelve pages also have a step for the project.

**In the session:** one mean with its ± ([8](seminar_08.md#project)); one fit
([9](seminar_09.md#project)); the environment `project` and one command that
runs every step ([11](seminar_11.md#project)); a test with a known answer and
the exact versions ([12](seminar_12.md#project)); the one command run in a
fresh clone and timed ([13](seminar_13.md#project)); the check log brought up
to date ([14](seminar_14.md#project)).

**Optional:** a question, a source and `AI_USE.md`
([1](seminar_01.md#project)); `environment.yml`, the check log and a first
script ([4](seminar_04.md#project)); the repository on GitHub
([5](seminar_05.md#project)); one figure ([6](seminar_06.md#project)); five
checks of the table ([7](seminar_07.md#project)); the procedure and three
checks, written before the result is looked at
([10](seminar_10.md#project)).

The project steps of Seminars 6 to 9 run in `analysis` and add their library
to the project's `environment.yml`, from which Seminar 11 makes `project`.
The project steps of a seminar not held are not expected: the project is
graded on the four aims as far as the lectures given have taken them.
Nothing is due outside class until the day of the presentation, when the
repository, the report and the video are due.
