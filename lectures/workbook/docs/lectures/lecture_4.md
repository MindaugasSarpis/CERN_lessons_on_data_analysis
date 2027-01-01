# 4: Python and Environments

Why a script and not a spreadsheet? The lecture answers on NOAA's monthly
CO₂ record of Mauna Loa, 825 months from March 1958. A spreadsheet's
`AVERAGE` of the column `sdev` gives −1.99 ppm, because it counts the 196
marks `-9.99`; a script with one `if` gives 0.51 ppm from 629 months. Then
one program grows line by line, from one value to the rise of CO₂ per
decade: 8.64 ppm from 1959 to 1969, 26.34 ppm from 2015 to 2025, three
times as fast. The last part puts the program's functions into a module
and Python itself into an environment written down as `environment.yml`.

The slides are schematic: code with its output, figures, demos, a formula
with its numbers. The section **Lecture notes** below says in full
sentences what the slides leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (a file as bytes and text;
the fraction bar); [Inside a Computer](lecture_2.md) (floating-point
numbers); [The Command Line](lecture_3.md) (a typed command, `PATH`, a
script; the remainder).
**Used later in:** Git and GitHub (the folder under
Git; a script built of this lecture's constructs); Data Visualisation (a
loop that counts); Describing Data and Probability (the running total as
Σ); [Fitting by Gradient Descent](lecture_9.md) (a rate as a slope);
Reproducible Workflows and Tests (pins in `environment.yml`); Algorithms
and Data Structures (a loop with a step counter).

## What the lecture covers

1. **The data and the question** (slides 1–4): the monthly CO₂ file of
   Mauna Loa; the yearly means of 1959 and 2025 and the rise of the first
   and the last ten years.
2. **A spreadsheet and a script** (slides 5–10): the mean of `sdev` with and
   without its marks (demo); the 65 536 rows of the old `.xls` format and
   the 15 841 cases left out of England's figures; spreadsheet errors in
   published research.
3. **Steps of a program** (slides 11–39): a typed command starts
   Python; a name for a value; a list; a number read from a file is text;
   `float()`; `count = count + 1`; `for`; three students run the loop (with
   the room); the mean as total ÷ count; the loop turn by turn (demo); the
   twelve months of 1959; `if`; the mean of `sdev` with and without the
   `if` (demo); a file read line by line; the `#` lines and the header
   skipped; 825 rows in one list; `//` and `%`; the functions used so far;
   `def`; a ten-year step along the yearly means (demo); a rate as
   difference ÷ time; the machine check, and the 22 and 83 months of its
   first and last decade.
4. **Modules and environments** (slides 40–54): a module and `import`; a
   second script on the same module; a traceback through two files (demo);
   where `import` looks; a package; an environment; activation and `PATH`
   (live); the machine's script in `analysis` (demo); `environment.yml`;
   two CMS Open Data records that name their software; the answer; the
   recap.
5. **For the Curious** (55–59), **Check Yourself** (60–66), Glossary.

Five **Quick Check** slides (10, 17, 28, 36, 51) state a task; the answer
appears on a click.

## Mathematics used for the first time

No new symbol: each expression is written in words and numbers.

| Notion | Slides | The number |
|--|--|--|
| the accumulating loop and the mean, total ÷ count | 19–22 | 1.70 ÷ 5 = 0.34 ppm; 3791.78 ÷ 12 = 315.98 ppm |
| a rate, difference ÷ time | 34–36 | 8.64 ÷ 10 = 0.86 and 26.34 ÷ 10 = 2.63 ppm per year |
| the remainder (recalled) | 30 | 825 = 68 × 12 + 9 |

## Lecture notes

### The data and the question (slides 1–4)

NOAA's Global Monitoring Laboratory publishes the monthly mean CO₂ in dry
air at Mauna Loa Observatory, Hawaii, in ppm (molecules of CO₂ per million
molecules of air), at
`https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv`. The data
from March 1958 to April 1974 are C. D. Keeling's, of the Scripps
Institution of Oceanography; NOAA has measured since May 1974. The file of
16 December 2026, fetched on 21 December 2026 (SHA-256
`6b9fb4b2…52a6`, 38 894 bytes), has 867 lines: 41 lines of notes that
start with `#`, one header, `year,month,decimal date,average,deseasonalized,ndays,sdev,unc`,
and 825 months to November 2026. NOAA adds a row a month and revises recent
months; the file fetched on 17 December 2026 had 40 notes and 824 months.

The file's terms: "These data are made freely available to the public and
the scientific community"; NOAA asks for the citation "Dr. Xin Lan,
NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps
Institution of Oceanography (scrippsco2.ucsd.edu/)".

The file marks what it does not know with negative numbers: `-1` in
`ndays` (195 rows), `-9.99` in `sdev` (196 rows), `-0.99` in `unc` (194
rows); `average` has no marks. Every Scripps month has `sdev` −9.99; two
NOAA months were interpolated, December 1975 and April 1984. After the
eruption of Mauna Loa in November 2022 the months December 2022 to June
2023 (and 1–4 July 2023) come from a site at the Maunakea Observatories.

The opening figure shows the 825 monthly means, with the yearly means of
1959 (315.98 ppm), 1969 (324.62), 2015 (401.01) and 2025 (427.35): a rise
of 8.6 ppm in the first ten years and 26.3 ppm in the last ten. At the
pace of the first ten years, 0.864 ppm a year, the 66 years from 1959 would
have brought 57 ppm and a mean of 373 ppm in 2025; it was 427.35, 54 ppm more. The zigzag
is the year: plants of the northern hemisphere take CO₂ up in summer.

### A spreadsheet and a script (slides 5–10)

Opened in a spreadsheet, each line of the file takes one row: the notes
rows 1–41, the header row 42, the months rows 43–867, `sdev` in column G.
`=AVERAGE(G43:G867)` adds all 825 cells, the 196 marks too, and gives
−1638.20 ÷ 825 = −1.99 ppm: a spread below zero, with no warning. The marks
add 196 × (−9.99) = −1958.04, the 629 measured months +319.84.
`AVERAGEIF` over the cells above zero gives 0.51 ppm from 629. For the
twelve months of 1974 (rows 233–244): −37.32 ÷ 12 = −3.11 with the marks,
2.64 ÷ 8 = 0.33 without. A spreadsheet keeps a formula and its number; it
does not keep why the cells below zero were left out. A script keeps that
rule as a line.

The old `.xls` format numbers its rows with 16 bits: 2¹⁶ = 65 536 rows.
`.xlsx` uses 20 bits, 1 048 576 rows. Public Health England's statement of
4 October 2020 says that 15 841 positive cases of 25 September to
2 October were left out of the daily figures because a file reached its
"maximum file size"; the press (The Register, 5 October 2020) named the
`.xls` row limit.

Ziemann, Eren and El-Osta (Genome Biology 17, 2016, 177) found gene names
turned into dates, `SEPT2` into `2-Sep`, in 704 of 3597 papers with gene
lists. Between April and October 2019 the HUGO Gene Nomenclature Committee
(HGNC) renamed 27 human genes so that spreadsheets would not read them as
dates: `SEPT2` is now `SEPTIN2`, `MARCH1` is `MARCHF1`. The dates are those
of HGNC's database. The number is the one its coordinator gave The Verge
(6 August 2020, "some 27 genes"); the database gives the same count for
`SEPT1`–`SEPT12`, `SEPT14`, `MARCH1`–`MARCH11`, `MARC1`, `MARC2` and `DEC1`,
without the pseudogene `SEPT13`. The rule is in HGNC's guidelines (Bruford
and others, Nature Genetics 52, 2020, 754–758), which give no number.
Herndon, Ash and Pollin (PERI working
paper 322, 2013) found that Reinhart and Rogoff's 2010 spreadsheet averaged
rows 30 to 44 instead of 30 to 49; with the two other problems corrected as well, the
growth of countries with debt above 90% of GDP is 2.2% a year, not −0.1%.

The quick check of slide 10 uses `ndays`: in 1974 four months hold −1 and
eight add to 189 days; `AVERAGE` gives (189 − 4) ÷ 12 = 15.4 days, a
number that does not look wrong. Without the marks: 189 ÷ 8 = 23.6 days.

### Steps of a program (slides 11–39)

A typed command starts a program: `python rise.py` makes the shell start
`python`, which reads the text file `rise.py` from the top and runs it
line by line; what it prints comes back to the terminal.

A name is put on a value with `=`: the right side is worked out first,
then the name goes on the result. `print(…)` is the first function: named
steps that take their input in brackets; `print` writes it to the terminal.
`len(year_1959)` is a function that also gives a result back, 12, and the
line goes on with that number in its place. A list holds values in order; positions
count from 0, so `year_1959[4]` is May, 318.29 ppm. A line read from a file
is text: `"315.71"` is six characters, stored as the bytes 33 31 35 2E 37
31. `line.split(",")` is a method, a function that belongs to the text,
and cuts the line into 8 texts. `"315.71" + "1"` joins texts into
`315.711`; `float("315.71") + 1` is the number 316.71; `float("average")`
stops with `ValueError`. With April 1958's value, `"315.71" + "317.45"`
joins two texts into `'315.71317.45'`, and `float("315.71") +
float("317.45")` adds two numbers, 633.16. A text and a number do not mix:
`"315.71" + 1` stops with `TypeError: can only concatenate str (not "int")
to str`, `float("315.71") + "317.45"` with `TypeError: unsupported operand
type(s) for +: 'float' and 'str'`. A value has a type: `str`, `float`,
`int`.

`count = count + 1` is not an equation: the right side uses the value
`count` has now, then the name goes on the new value. `for value in
cells:` runs its indented block once for each item. The room runs that
loop on five values with three roles (slide 20): the reader, `total` and
`count`; the totals are 0.31, 0.68, 0.92, 1.23, 1.70 and the count 5, so
the mean is 1.70 ÷ 5 = 0.34 ppm. On the twelve months of 1959 the running
totals reach 3791.78, and 3791.78 ÷ 12 = 315.98 ppm. `total = sum(year_1959)`, `count =
len(year_1959)`, `mean = total / count` give the same after `round(mean,
2)`, a function of two inputs: the number and how many decimals to keep. Unrounded, the second running total is
632.0699999999999 and the mean 315.9816666666667 from the loop,
315.9816666666666 from `sum`: a float holds the nearest binary fraction,
and `sum` adds with compensation (since Python 3.12; the course uses 3.14).

`if value < 0:` runs its block only when the condition is `True`;
`continue` skips the rest of the loop's block and takes the next item.
The rule for the mark comes from the file's header, lines 33–35: "Missing
months have been interpolated, for NOAA data indicated by negative stdev
and uncertainty. We have no information for SIO data about Ndays, stdv,
unc so that they are also indicated by negative numbers".

`open` hands a loop one line at a time: 867 lines. Skipping the lines that
start with `#` leaves 826; `int(parts[0])` then stops on the header with
`ValueError: invalid literal for int() with base 10: 'year'`; skipping the
header too leaves 825 rows. January 1974 is line 41 + 1 + 10 + 15 × 12 + 1
= 233. `rows.append(...)` collects each row as a list of year, monthly
mean and `sdev`: `825 [1958, 315.71, -9.99] [2026, 429.18, 0.55]`.

825 months in rows of twelve make 68 full rows and 9 left over: `825 //
12` and `825 % 12`. By calendar year the record is 10 months of 1958, 67
full years and 11 months of 2026. A script that cuts the list every twelve
items mixes two years in each piece; `yearly_mean` selects the twelve rows
of one year instead.

A function is known by what goes in and what comes out (slide 31): `len` of
a list gives 12; `float("315.71")` a number from a text; `int("1958")` a
whole number; `"1958,3".split(",")` the list `['1958', '3']`; `round(315.9817,
2)` gives 315.98. The function this question needs takes the rows and a year
and gives that year's mean; Python does not come with it. `def` names the block and its inputs, `return` hands
the result back; a year the file lacks ends in `ZeroDivisionError`. In the call
`yearly_mean(rows, 1959)` the name `year` stands for 1959: all 825 rows are
looked at, 12 pass the `if`, `total` ends at 3791.78 and `count` at 12, and
`return` hands back 315.98. With 2025 the same lines give 5128.19, 12 and 427.35.

Slide 33 draws the 67 yearly means and a step on them: a run of ten years
from the mean of a start year, then a riser to the mean ten years later.
From 1959 the step rises 324.62 − 315.98 = 8.64 ppm, from 1987 363.88 −
349.31 = 14.57 ppm, from 2015 427.35 − 401.01 = 26.34 ppm. 8.64 and 26.34
are the smallest and the largest rise among the 57 start years the record
allows, 1959 to 2015. A wider step rises more: 20 years from 1959 give
336.84 − 315.98 = 20.86 ppm, less than the ten years from 2015. Two steps
of different width are compared by the rise over the time it took.

A rate is a difference divided by the time it took. Round numbers first:
(325 − 316) ppm ÷ 10 years = 0.9 ppm per year. Then (324.62 − 315.98) ÷ 10
= 0.86 and (427.35 − 401.01) ÷ 10 = 2.63 ppm per year; back through the
expression, 0.86 × 10 = 8.6 ppm and 2.63 × 10 = 26.3 ppm, the brackets of
the opening figure. 20.86 ÷ 20 = 1.04 ppm per year for the 20 years from
1959. 26.34 ÷ 8.64 = 3.05. Over the whole record: (427.35 −
315.98) ÷ 66 = 1.69 ppm per year.

### The machine check (slides 37–39)

By kind ([Course map of the checks](../checks.md)): verification, the 825
rows and one year by hand (315.98 ppm); validation, what a decade is (120
months, not 22 or 83) and what a rise is (the difference of two yearly
means, 8.64 ppm, or a line fitted inside ten years, 8.1 ppm).

The question as a student types it: "Python for the rise of CO2 per
decade", with `co2_mm_mlo.csv` given. Run on 21 December 2026 in three
new sessions of Claude, told to answer as a chat assistant that may run
Python, run 3 with a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code and read
825 rows.

| Run | Imports | What it led with | Decades | Hand numbers |
|--|--|--|--|--|
| 1 | NumPy, pandas, Matplotlib | a line fitted to `deseasonalized` inside each calendar decade: 8.10 ppm per decade (1960s) to 26.15 (2020s, 83 months); and the change of the decade means, 4.64 for the 1960s | `(df.year // 10) * 10`: 22 months in the 1950s, 83 in the 2020s | 2015 → 2025: 26.34; 1960 → 1970: 8.77 |
| 2 | NumPy, pandas, Matplotlib | the same fits, 8.10 and 26.15; the decade means' change, 4.6 and 21.1 | `(d["year"] // 10) * 10`: 22 and 83 months | 8.64 and 26.34 printed as a "rolling check" |
| 3 | NumPy, `csv` | one line through all 825 months of `deseasonalized`: 16.74 ppm per decade ("about 17"); per-decade fits 8.10 to 26.15 | 1960s to 2020s, the 2020s of 83 months | yearly means 1959 = 315.98, 2025 = 427.35 |

Run 1, in full: "CO2 at Mauna Loa rose by about 8–9 ppm in the 1960s and
about 24–26 ppm per decade in the 2010s and 2020s. The rise per decade has
roughly tripled since 1958." It kept the 196 interpolated months (the
`average` column has no marks), printed a table per calendar decade
(months, first and last value, decade mean, the fitted slope, the change
of the decade mean) and the change of the yearly mean over 1960 → 1970,
…, 2010 → 2020 and 2015 → 2025 (8.77, 13.08, 15.69, 15.26, 20.39, 24.11,
26.34 ppm), and saved a figure. Its caveats: the 1950s hold 22 months and
the 2020s stop at November 2026; the decade means' change runs lower than
the slope.

Run 2, in full: "CO2 at Mauna Loa rose about 8 ppm per decade in the
1960s and about 26 ppm per decade in the 2020s so far. The rise per decade
has roughly tripled since the 1960s." Its table: 1950s 22 months, slope
8.78; 1960s 8.10; 1970s 12.38; 1980s 16.06; 1990s 15.75; 2000s 20.39;
2010s 24.28; 2020s 83 months, 26.15 ppm per decade; then the change of the
decade means (4.6, 10.6, 14.8, 14.9, 18.2, 21.6, 21.1) and "10-year rise
starting 1959: 8.64 ppm; starting 2015: 26.34 ppm", with the yearly means
315.98 and 427.35. It warned that the 1950s and the 2020s are partial
decades.

Run 3, in full: "CO2 has risen about 17 ppm per decade on average since
1958 (linear fit of the deseasonalized monthly series). The rate has
grown: about 8 ppm/decade in the 1960s, about 16 in the 1980s, about 24 in
the 2010s and about 26 in the 2020s so far." It added the change of the
decade means of complete years (10.57, 14.80, 14.93, 18.19, 21.64 ppm),
left the 2020s out of that table as incomplete, and a "sensitivity" of
18.84 ppm per decade without the interpolated months. It printed the
yearly means of 1959 (315.98) and 2025 (427.35).

Why 8.1 and 8.64 differ: the line is fitted to the 120 months of 1960 to
1969, and 8.10 ppm is how far it climbs in ten years; 8.64 ppm is the
yearly mean of 1969 minus that of 1959. The years and the method are not the
same, nor is the column (`deseasonalized` for the line, `average` by hand), and the prompt named neither. Run 1's difference of yearly means from
1960 to 1970 is 8.77 ppm.

None read the `#` lines as data (pandas with `comment="#"`, or the lines
filtered by hand). The machine's numbers are right for what each script
computed; the scripts chose the decades and the method themselves.
`// 10 * 10` cuts the record at 1960, 1970, …: 1958 // 10 = 195 and 195 × 10
= 1950, the group's name. The first group holds 10 + 12 = 22
months and the last 6 × 12 + 11 = 83, the same kind of error as cutting the list every
twelve items (slide 30). The check on slide 38: the rows read (825), the
months in each group (120 for a decade), and one year by hand (3791.78 ÷
12 = 315.98 ppm for 1959, 5128.19 ÷ 12 = 427.35 ppm for 2025).

Why the short group matters (slide 39): the 22 months of the 1950s have the
mean 315.643 ppm, the 120 of the 1960s 320.287 ppm, a change of 4.64 ppm. A
mean stands in the middle of its months. The middle of March 1958 to
December 1959 is 1 February 1959, 22 ÷ 2 = 11 months before the end of
1959; that of the 1960s is 1 January 1965, 120 ÷ 2 = 60 months after it:
11 + 60 = 71 months, not the 120 of ten years. Runs 1 and 2 gave this
change, 4.64 and 4.6 ppm, as the change of the decade means. 4.64 ÷ 71 × 120 = 7.8 ppm in 120 months;
by hand, from the yearly mean of 1959 to that of 1969, 8.64 ppm.

### Modules and environments (slides 40–54)

A module is a `.py` file of functions, here `co2.py` with `read_rows` and
`yearly_mean`; it prints nothing. `import co2` runs it once and gives its
functions under the name `co2`: `co2.read_rows`. `rise.py` prints `825 8.64
26.34`; `sdev_mean.py`, the loop with the `if` on the third item of each
row, prints `629 0.51`, and without the `if` `825 -1.99`, the sheet's
`AVERAGE`.

With the header test taken out of `co2.py`, `python rise.py` stops with a
traceback of two frames, read from the last line up: what went wrong
(`ValueError` on `'year'`), where (`co2.py`, line 9, the `int` call), and
who called it (`rise.py`, line 3).

`import` looks in three places, in order: the script's own folder, the
standard library that comes with Python (`math`, `csv`), and the packages
installed in the environment. A new environment made with
`conda create -n analysis -c conda-forge python=3.14` holds 23 conda
packages on Linux (21 December 2026, Python 3.14.11), and among the Python
packages only pip. Miniforge's own environment, `base`, holds 114 (conda,
mamba and pip among them; a dry run of the specs of Miniforge3 26.11.1-0 on
Linux, 31 December 2026), and no NumPy either. `import co2` stops at the
first place, `import math` at the second; `import numpy` searches all three
and ends with `ModuleNotFoundError`. A package is files with a name, a version and a list of
what it needs. uproot, a package of the Scikit-HEP project that reads and
writes ROOT files without ROOT, is version 5.7.9 on conda-forge and needs
`awkward`, `cramjam`, `numpy`, `fsspec`, `packaging`, `python-xxhash` and
`typing_extensions`; added to a Python-only environment on Linux it brings
21 packages, 29.5 MB to download. conda, the package manager, installs
packages from a channel; Miniforge is an installer for Python and conda,
set to the channel conda-forge.

One folder of packages can hold one version of each. uproot 5.7.9 needs
`awkward` 2.4.6 or later, uproot 4.3.7 needs `awkward` from 1 to below 2
(their records on conda-forge, 1 January 2027), so an old analysis written
for the one and a new one written for the other cannot share a folder.
Asked for uproot 5.7.9 together with `awkward` 1.10, the installer answers
that the two packages are incompatible. Each analysis needs its own folder.

An environment is a folder with its own Python and its own packages. `PATH`
is the list of folders the shell searches for a program, the first one
first, written as one text with a `:` between folders; `echo $PATH | tr ':'
'\n'` prints it a folder a line. In `(base)` it begins with Miniforge's `bin`,
then `condabin`, then the system's folders such as `/usr/local/bin`. `conda
activate analysis` puts `envs/analysis/bin` in the place of `bin`; the rest
of the list stays, and nothing is copied. `type python` then shows the
environment's `python`. The two lists on slide 48 were recorded on Linux with
zsh and conda 26.11.0 on 22 December 2026; `…` stands for Miniforge's folder.
In Git Bash the environment's folder is `…/envs/analysis`, without `bin`.

The machine's first script, run in `analysis`, stops at its second line with
`ModuleNotFoundError: No module named 'numpy'`: it ran in the
Python that session was given, which had NumPy. There are two ways out,
and both run. Change the script: rewritten with the standard library only,
as `rise.py`, which imports only `co2.py` from its own folder, it prints
`825 8.64 26.34`. Or change the environment: the script imports NumPy,
pandas and Matplotlib, and `conda install numpy pandas matplotlib` adds the
three and what they need, 115 packages on Linux; the machine's script then
runs on to its fitted lines. The second way changes the environment, and
`environment.yml` records it.

`conda env export --from-history > environment.yml` writes down what was
asked for: `python=3.14` from conda-forge, and after that install also
`pandas`, `numpy` and `matplotlib`, not the 115. After deleting its last
line, `prefix:`, `conda env create -f environment.yml` makes an environment
from the same list on another laptop. The list holds Python at 3.14; the
other three names carry no version, so a later rebuild takes the newest
versions of that day, which may differ. A version written into the line, as
in `python=3.14`, holds it.

CMS Open Data record 6004 (`/DoubleMuParked/Run2012B-22Jan2013-v1/AOD`,
2012, 8 TeV, 29 308 627 events in 2 279 files, 8.65 TB, CC0) names the
release it was made with, `CMSSW_5_3_7_patch5`, and the release and
container image to read it, `CMSSW_5_3_32` in
`cmssw_5_3_32-slc6_amd64_gcc472`. Record 30522
(`/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD`, 2016, 13
TeV, 45 235 604 events in 29 files, 42 GB, CC0) was made with
`CMSSW_10_6_26`, and "their analysis does not require the use of CMSSW or
CMS open data environments. They can be analysed with common ROOT and
Python tools." CMS's getting-started page for NanoAOD names the
Scikit-HEP project, "particularly uproot and awkward". Both records read
through `opendata.cern.ch/api/records/<id>` on 21 December 2026.

The answer: a folder of five text files, `co2.py`, `rise.py`,
`sdev_mean.py`, `environment.yml` and the data, rebuilds both numbers with
one command each. A sheet can work out the rise too; the folder adds which
lines are read, the rule for the mark and the Python they ran on.

The card on slide 53 was recorded on 1 January 2027 on Linux: a new install
of conda 26.11.1 and a folder with only these five files. `conda env create
-f environment.yml` installed 138 packages, among them Python 3.14.11, NumPy
2.5.5, pandas 3.1.2 and Matplotlib 3.11.2; after `conda activate analysis`
the two scripts printed `825 8.64 26.34` and `629 0.51`. The scripts need
only Python; the three packages are there for the machine's script.

??? info "For the lecturer"

    **Props for slide 20:** five cards with 0.31, 0.37, 0.24, 0.31, 0.47;
    two sheets labelled `total` and `count`; a marker. Three volunteers:
    the reader, `total`, `count`.

    **Before the lecture:** the environment `analysis` exists on the
    laptop (`conda create -n analysis -c conda-forge python=3.14`), and
    the terminal starts in `(base)` for slide 48. The recorded output on
    that slide's two clicks is the fallback; it was recorded on Linux, with
    the folder of Miniforge cut to `…`. On the lecturer's Mac and in Git
    Bash the lists are not yet recorded: run the two lines once there.
    Press one ▶ (slide 19) before the lecture so that the browser's Python
    is loaded.

    **Answer slide, live:** the two commands of slide 53 may be typed from
    a folder made by the seminar's steps; the recorded card stays.

    **Machine check:** run the student's prompt on the room's own chat
    tools before the lecture (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine row of slide 37 if
    the answer differs. The same question as a specification, for the
    seminar: "Write a Python script that uses only the standard library,
    for the file co2_mm_mlo.csv. Lines that start with # are comments; the
    next line is the header year,month,decimal date,average,deseasonalized,ndays,sdev,unc.
    Use the column average (ppm). Negative values in ndays, sdev and unc
    mean unknown. Compute the mean of each calendar year that has 12
    months, then the rise from 1959 to 1969 and from 2015 to 2025. Print
    the number of data rows read and the four yearly means."

    **Skip list, in this order:** slide 9 (2.5 min); slide 30 (2 min; the
    remainder is a recall); the demo to leave out first, slide 44 (3 min;
    the room has met a traceback on slide 27). The machine check and the
    CERN slide stay.

    **A Business School block:** the front, Part 1 and slides 11–25 stand
    alone as "a spreadsheet, a script, and reading code value by value"
    (54 min); slides 45–51 stand alone after slide 12 as "packages and
    environments" (17 min).

## Check yourself

1. 825: `AVERAGE` counts every cell, the marks too.
2. The text `315.711`.
3. `count` = 2, `total` = 0.68.
4. 2.63 ppm per year.
5. The last line.
6. The folder of the environment is now first on `PATH`.

## Paired seminar

[Seminar 4 · Python](../seminars/seminar_04.md): Miniforge and the
environment `analysis`; the CO₂ file counted and averaged with and without
its mark; a module used by three scripts; the lecture's prompt run in
`analysis`; `environment.yml` made into a copy of the environment; then a
problem on NSIDC's December sea-ice extent of the Arctic.
