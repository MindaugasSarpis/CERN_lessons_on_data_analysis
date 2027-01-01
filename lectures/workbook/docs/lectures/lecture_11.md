# 11: Reproducible Workflows and Tests

Two teams, NASA's and the Met Office's, each with its own method and code,
measure how much warmer the Earth's surface is than it was. Their trends
from 1970 to 2025 differ by 0.0046 °C per decade, printed at the opening
without a ±, at the end with one: ± 0.0016. The lecture builds that number
as a chain of files that one command makes again; tests the chain with
answers known without a computer; writes down the environment it ran in, and
rebuilds it in a fresh clone; and ends on what can be shared with others,
and what cannot because it describes people.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [The Command Line](lecture_3.md) (a script, exit status,
checksum), [Python and Environments](lecture_4.md) (`environment.yml`),
[Git and GitHub](lecture_5.md) (commit, clone),
[Describing Data and Probability](lecture_7.md) (the mean),
[Uncertainty of a Measurement](lecture_8.md) (| |, the size of a number;
±, and the ± of two independent numbers added or subtracted, restated on
slides 51–52), [Fitting by Gradient Descent](lecture_9.md) (a slope), A Signal on a
Background (a known answer, an independent analysis).
**Used later in:** the Algorithms seminar (a test with a known answer added to the project's chain),
From a Laptop to the Grid (independent steps side by side), the Machine Learning seminar (a classmate's repository rebuilt),
the presentations.

## What the lecture covers

1. **Opening** (slides 1–5): the two files, GISTEMP v4 and HadCRUT5, one slide each; the
   two trends and their difference, in the file one command rebuilds.
2. **A Chain of Files** (slides 6–23): one mean by two written procedures
   (with the room); the procedure as a script; the five steps; the two
   downloads and their checksums; a byte sum by hand (demo); the rows each
   table drops; the baseline of a reference period; both series moved to
   1961–1990 (demo); the trend and its line; `rebuild.sh`; results deleted
   and rebuilt (live); the seed of a step that draws at random (demo); out-of-date
   steps (demo); the chain as rules.
3. **Tests** (slides 24–36): the mean of four years by hand; `assert`; a
   test that fails on a correct function; the size of a difference and a
   tolerance chosen by the room (demo); the comparison as code; which test
   stops a wrong mean; a test with a known answer; four tests
   on a trend function with a planted mistake (demo); the seven tests of
   the chain; the machine check, its checks as verification and
   validation.
4. **Environments** (slides 37–45): Python 3.12 changed the last digit of
   a mean; two packages asked for, 80 to 86 installed; the version one line
   installs, by date (demo); an environment made from the file alone; a
   fresh clone (live); what goes into Git; a preserved ATLAS search run again.
5. **Sharing Data with Others** (slides 46–53): FAIR on the two files; what counts as
   personal data (with the room); reproducible, replicable, robust,
   generalisable; the yearly difference of the two teams, with a line from
   four start years (demo); the ± of the difference of the two trends, as if
   independent and then from the yearly differences; the difference with its ±.
6. **Recap** (54), **For the Curious** (55–68), **Check Yourself**
   (69–76), Glossary and Symbols.

Four **Quick Check** slides (13, 22, 34, 41) state a task; the answer
appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the files pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| a checksum: the sum of the bytes, its last byte | 10, 11 | 1865 = 7 × 256 + 73: checksum 73 |
| the baseline: the mean of a reference period | 14 | 2.99 ÷ 30 = 0.0997 °C |
| a series moved to another baseline | 15, 16 | 2024: 1.28 − 0.0997 = 1.18 °C |
| a trend and the rise it gives | 17 | 0.2021 × 5.5 = 1.11 °C from 1970 to 2025 |
| a tolerance: \|result − expected\| ≤ tolerance | 28, 29 | \|1.0474999999999999 − 1.0475\| = 2.2 × 10⁻¹⁶ ≤ 10⁻⁹ |
| a known answer | 31, 32 | a line of 0.20 °C per decade in, 0.20 out |
| a seed: the number random draws start from | 20 | seed 2027 twice: ± 0.0094 and one checksum |
| the ± of a difference from the same years | 52 | 0.0087 × 0.0196 ÷ 0.1053 = 0.0016 °C per decade, not √(0.0087² + 0.0086²) = 0.0122 |

## Lecture notes

### The data and the question (slides 1–5)

Two files, fetched on 17 December 2026 and committed with their checksums
(the course's repository keeps them in `figures/data/p12/`; the number in a
folder's name is the lecture's id, not its week):

- **GISTEMP v4**, NASA Goddard Institute for Space Studies,
  `https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv`:
  12 890 bytes, one title line, a header and 147 rows (1880–2026), 19
  columns: the year, the twelve months, the yearly mean `J-D`, and four
  other means. Anomalies in °C from the mean of 1951–1980. `***` marks a
  value not available: `Dec` and `J-D` of 2026, and `D-N` and `DJF` of 1880
  (no December 1879). sha256 `013cf13e…`. The page states no licence; it
  asks for the citation GISTEMP Team, GISS Surface Temperature Analysis
  (GISTEMP), version 4, with the date of access, and Lenssen et al. (2024),
  J. Geophys. Res. Atmos. 129, e2023JD040179.
- **HadCRUT5** 5.2.0.0, Met Office Hadley Centre and the Climatic Research
  Unit of the University of East Anglia, the global monthly summary series,
  `https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv`:
  89 673 bytes, a header and 2121 months (January 1850 to September 2026),
  4 columns (time, anomaly, the lower and upper end of its 95% interval).
  Anomalies from the mean of 1961–1990. sha256 `0374543a…`. Open
  Government Licence v3, © British Crown Copyright, Met Office; cite
  Morice et al. (2021), J. Geophys. Res. Atmos. 126, e2019JD032361. The
  annual file in the same folder gives the 95% interval of each year that
  slide 50 draws as a band.

Both addresses are replaced in place every month and past values are
revised: the same address will serve another file next month. That is why
the copies are kept, never edited, with their date.

The opening object (slide 5) is the end of the lecture shown first,
`results/trends.txt`, which one command rebuilds (slide 19 does it with the
room watching): +0.2021 ± 0.0087 and +0.2067 ± 0.0086 °C per decade, a difference
of 0.0046, to which the file gives no ± (slides 51–52 give it). The question,
asked aloud and left open: what must another person have to get this line
on their own laptop?

### A Chain of Files (slides 6–23)

The two procedures (slide 7) differ in one sentence. A ("add the six
values, divide by 6") meets `***` and leaves the reader to decide; B ("add
the values that are numbers, divide by how many you added") gives
7.33 ÷ 5 = 1.47 from everyone. A gives 1.22 from those who skip the mark
and divide by 6, 1.47 from those who repair the procedure, and nothing
from those who stop. For the whole year, the same choice gives 1.31 (÷ 11)
or 1.20 (÷ 12); NASA's own `J-D` column writes `***`, its `D-N` column
(December to November) 1.29. A script (slide 8) is a procedure with
nothing left open.

The chain (slide 9): `yearly_gistemp.py` and `yearly_hadcrut.py` make one
row per year from each raw file; `baseline.py` moves both to 1961–1990 and
keeps the years in both tables; `trend.py` fits the line through
1970–2025 and writes `trends.txt`; `plot.py` draws the figure. Each step
reads files and writes one; nothing is typed by hand in between.

A checksum (slides 10, 11) is a short number computed from every byte of a
file. The sum of the bytes is one that can be done by hand: the row of
December 2024 with its line end has 38 bytes summing to 1865 = 7 × 256 +
73, so its checksum is 73; one digit changed (1884487 → 1884488) gives 1866
and 74. Two different files can share a byte sum; sha256, the checksum
used, gives 64 hexadecimal digits that two different files practically
never share. Equal checksums: equal files.

The yearly tables (slide 12) say what they dropped: GISTEMP's 2026 (its
`J-D` is `***`), HadCRUT5's 2026 (nine months only; HadCRUT5 marks nothing,
it simply has fewer rows). 146 years are in both tables, 1880–2025.

The baseline (slides 14–16). Zero on an anomaly axis is not 0 °C but the
mean of thirty chosen years: 1951–1980 for NASA, 1961–1990 for the Met
Office. On NASA's scale 1961–1990 were 0.0997 °C warmer, so the same year
gets a smaller number from the Met Office: 2024 is 1.28 °C in GISTEMP and
1.19 °C in HadCRUT5. Moved to 1961–1990 (each series minus its own mean
over those years: 0.0997 and 0.0080), 2024 is 1.18 in both; the mean
difference over all years falls from 0.083 to 0.009 °C. Moving a baseline
shifts a whole line; it cannot tilt it, so both trends stay the same in
both states. HadCRUT5's mean over its own reference period is 0.008 °C and
not 0, because each team sets its zero month by month and place by place.

The trend (slide 17) is the slope of the least-squares line through
1970–2025: +0.2021 °C per decade for GISTEMP, 1.11 °C over the 5.5
decades. Its ± (0.0087) is computed from the scatter of the years about
the line; neighbouring years are not independent, so the published
uncertainty of such a trend is larger. The largest misses: 2024, 0.26 °C
above the line; 1993, 0.16 °C below, after the eruption of Pinatubo in
June 1991.

`rebuild.sh` (slide 18) runs the five steps in order and then the tests;
`set -e` on its first line stops it at the first step that fails, so a
later step never reads an old file.

A step that draws at random (slide 20) breaks "rebuild, the same checksum",
unless it names its seed. The example is a second way to the ± of GISTEMP's
trend: draw 56 of the 56 years at random, each put back, so that a year may
come twice; fit the line to the drawn years; do it 1000 times. The scatter
of the 1000 slopes is the ±. Two runs without a seed drew other years (1982,
1972, 1974, … and 2004, 2017, 1970, …), gave ± 0.0101 and ± 0.0099 and wrote
files with different checksums; six such runs, recorded on 31 December 2026,
gave 0.0090 to 0.0101. With the seed 2027 both runs drew 1976,
1995, 1970, …, gave ± 0.0094 and the same checksum (`ba818f81bce68d1b…`). A
computer's random numbers come from a rule, each from the one before, and
the seed is where the rule starts (slide 60 runs such a rule by hand: 7 → 6
→ 1 → 8 → …; a number becomes a year by the whole part of number ÷ 16 × 56,
so 1 gives 3.5, 3, and 1973). A seed makes the digits repeat; the ± is no
more accurate for it: seed 1 gives 0.0098. A ± from 1000 draws is itself
uncertain by about 1 ÷ √2000 = 2%, 0.0002, which is the size of these
differences. All of them lie a little above the 0.0087 of slide 17, which
takes the scatter as the same in every year; the last 14 years scatter more
about the line, 0.12 °C against 0.09 to 0.10. The program is
`figures/data/p12/trend_resampled.py` in the course's repository.

Out of date (slides 21, 22): a step
whose input was saved after its output. After a new `gistemp.csv`,
`yearly_hadcrut.py` does not rerun; the other four do. A rule (slide 23)
writes one arrow of the diagram as input, output and script; Snakemake
and Make read such rules, draw the chain and run only what is out of
date. The seminar does this.

### Tests (slides 24–34)

A test compares a result with a number known from outside the code. The
mean of 2021–2024 in GISTEMP, (0.85 + 0.89 + 1.17 + 1.28) ÷ 4 = 4.19 ÷ 4 =
1.0475, comes from a pencil. `assert` stops a script with an error when
its statement is false; the line count `assert len(rows) == 146` stops if
the unfinished 2026 is kept (147).

On Python 3.12 and later, `assert mean(four) == 1.0475` fails with
`AssertionError: 1.0474999999999999`: 0.85 has no exact form in bits
(stored as 0.84999999999999997780), the four values are each a hair off,
and their sum is rounded once more. The function is right; `==` asks for
more digits than a floating-point number holds. The comparison that
works asks for the size of the difference, |result − expected|, to be at
most a tolerance (slides 28, 29). On slide 28 the room drags the
tolerance along a logarithmic axis: at 0 (`==`) and up to 2.2 × 10⁻¹⁶
both codes fail; from there to 0.35 the right mean passes and a mean that
divides by N − 1 (1.3967, 0.35 off) is stopped; from 0.35 on both pass.
The code uses 10⁻⁹, far above the rounding and far below the last digit
written (0.0001 °C): a tolerance above that digit lets through a miss that
the written number would show.

A test that has never failed may be checking nothing (`assert True`;
`assert mean(v) == mean(v)`): break the code once, see the test stop it,
put the line back (slide 30).

Nobody knows the true trend of the Earth, so the real series cannot test
`trend`. A series made from a chosen slope can (slide 31). Four tests on
made-up series (slide 32): a line of 0.20 °C per decade must give 0.20; a
constant must give 0; the same line shifted up must give 0.20; a series
with a missing year must give 0.20. Three planted mistakes:

| Mistake | Tests passed | GISTEMP trend |
|--|--|--|
| none | 4 of 4 | +0.2021 |
| per year, not per decade | 1 of 4 (the constant) | +0.0202 |
| no constant term | 2 of 4 (constant 0.135, shifted line 0.227) | +0.1556 |
| the position used as the year | 3 of 4 (only the missing year catches it: 0.205) | +0.2021 |

The third mistake gives the right trend on the real table, because no year
is missing there, and shows only on a table with a gap.

`test_trend.py` (slide 33) has seven tests: the four above and three on
the files (146 rows in `gistemp.csv`, 146 in `anomalies.csv`, GISTEMP's
trend 0.2021 within 0.00005, half the last digit written). With `***`
read as 0.0, the first file test stops the rebuild with
`AssertionError: 147`, exit status 1; the final trend does not show it,
because `baseline.py` keeps only the years in both tables.

### The machine check (slides 35–36)

By kind ([Course map of the checks](../checks.md)): verification, a known
answer (a series against itself plus 0.10 gives 0.00) and the same
subtraction by hand (1.18 and 1.18); validation, the reference period of
each number. A test (slides 24–34) is a verification kept in the
repository and run on every rebuild.

The question as a student types it: "By how much do GISTEMP and HadCRUT5
differ in 2024?", with the two files of 17 December 2026 given. Run on
22 December 2026 in three new sessions of Claude, told to answer as a chat
assistant that may run Python, run 3 with a smaller model than runs 1 and
2 ([how the runs were made](../checks.md#runs)), and
once with no file. All three runs with the files ran code (each tried
pandas first, which was not installed, and rewrote the script with the
standard library); none gave the plain subtraction.

| Run | As published | On 1961–1990 | Further |
|--|--|--|--|
| 1 | 1.28 and 1.19, 0.09 apart | 1.182 and 1.179, +0.003 | four periods: +0.011 (1951–1980), +0.003, +0.024 (1981–2010), +0.029 (1991–2020) |
| 2 | 1.28 and 1.19, 0.09 apart | 1.18 and 1.18, +0.001 | +0.009 (1951–1980), +0.022 (1981–2010), −0.067 (1880–1900) |
| 3 | 1.28 and 1.19, about 0.09 apart | 1.1822 and 1.1795, 0.003 | about 0.03 on 1991–2020 |
| no file | from memory, no code: 1.28 on 1951–1980; 1.53 on 1850–1900 | — | "about 0.05–0.06" on 1850–1900, from two remembered numbers |

By hand (slides 15, 16): both on 1961–1990, 1.180 and 1.179, 0.001 °C
apart. All three runs with the files found the two reference periods in
the data unasked (GISTEMP's mean over 1951–1980 is 0.000, HadCRUT5's over
1961–1990 is 0.008) and moved both series. Their small differences come
from how each made the baseline: runs 1 and 3 averaged the monthly values
of the period, run 2 the yearly ones. All three then added that the
difference is "0.00 to 0.03" depending on the period chosen, which is
true: the two series do not drift by the same amount, so the difference in
one year depends on the period both are moved to.

The three checks of slide 36: a known answer (a series compared with a
copy of itself moved by 0.10 must differ by nothing on any baseline; a
method that reports 0.10 has measured the baseline); the subtraction by
hand on 1961–1990, 1.18 and 1.18 °C; which period each number is on.

The run from memory answers a different question: it names two remembered
numbers on two baselines and a third from a press release, ran no code,
and says so.

**The same question as a specification:** "Two files are attached.
GISTEMP v4, `GLB.Ts+dSST.csv`: anomalies in °C relative to 1951–1980;
line 1 is a title; use the column `J-D`; `***` means not available.
HadCRUT.5.2.0.0, global monthly: anomalies relative to 1961–1990; a year
counts with 12 months. Move both to 1961–1990 by subtracting each series'
own mean over those 30 years. Give the two means subtracted, the two
values for 2024, their difference and the code. Then run the same code on
GISTEMP and on a copy with 0.10 added to every value, and give that
difference." Run once on 22 December 2026: means 0.099667 and 0.007991
subtracted; 2024 1.180333 and 1.179458; difference 0.000875 °C; GISTEMP
against its copy plus 0.10: exactly 0.0. Its script, in full:

??? note "The machine's code for the specification, as it ran"
    ```python
    import csv, sys
    from collections import defaultdict

    def load_gistemp(path):
        """Annual J-D anomalies {year: value}; '***' skipped."""
        out = {}
        with open(path) as f:
            lines = f.read().splitlines()[1:]          # line 1 is a title
        for row in csv.DictReader(lines):
            v = row["J-D"].strip()
            if v and v != "***":
                out[int(row["Year"])] = float(v)
        return out

    def load_hadcrut(path):
        """Annual mean of the 12 monthly values; only years with all 12 months count."""
        months = defaultdict(list)
        with open(path) as f:
            for row in csv.DictReader(f):
                months[int(row["Time"][:4])].append(float(row["Anomaly (deg C)"]))
        return {y: sum(v) / 12 for y, v in months.items() if len(v) == 12}

    def rebase(series, y0=1961, y1=1990):
        base = [series[y] for y in range(y0, y1 + 1)]
        assert len(base) == 30                          # KeyError above if a year is missing
        m = sum(base) / 30
        return m, {y: v - m for y, v in series.items()}

    def diff_2024(a, b):
        ma, ra = rebase(a)
        mb, rb = rebase(b)
        return ma, mb, ra[2024], rb[2024], ra[2024] - rb[2024]

    g = load_gistemp("GLB.Ts+dSST.csv")
    h = load_hadcrut("HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv")

    ma, mb, ga, hb, d = diff_2024(g, h)
    print(f"GISTEMP mean 1961-1990 subtracted : {ma:.6f}")
    print(f"HadCRUT mean 1961-1990 subtracted : {mb:.6f}")
    print(f"2024 GISTEMP (1961-1990 base)     : {ga:.6f}")
    print(f"2024 HadCRUT (1961-1990 base)     : {hb:.6f}")
    print(f"2024 difference GISTEMP - HadCRUT : {d:.6f}")
    print(f"HadCRUT complete years: {min(h)}-{max(h)}, 2025 in it: {2025 in h}, 2026 in it: {2026 in h}")

    g_shift = {y: v + 0.10 for y, v in g.items()}
    ma2, mb2, a2, b2, d2 = diff_2024(g, g_shift)
    print(f"\nGISTEMP vs GISTEMP+0.10: means {ma2:.6f} / {mb2:.6f}, 2024 {a2:.6f} / {b2:.6f}")
    print(f"difference: {d2!r}  ({d2:.6f})")
    ```

    ```text
    GISTEMP mean 1961-1990 subtracted : 0.099667
    HadCRUT mean 1961-1990 subtracted : 0.007991
    2024 GISTEMP (1961-1990 base)     : 1.180333
    2024 HadCRUT (1961-1990 base)     : 1.179458
    2024 difference GISTEMP - HadCRUT : 0.000875
    HadCRUT complete years: 1850-2025, 2025 in it: True, 2026 in it: False

    GISTEMP vs GISTEMP+0.10: means 0.099667 / 0.199667, 2024 1.180333 / 1.180333
    difference: 0.0  (0.000000)
    ```

??? note "The three answers to the student's question, in full"
    **Run 1.** Short answer: on their published numbers the two datasets
    differ by about 0.09 °C in 2024, but that is almost all a baseline
    difference. Put on the same baseline, they differ by only about 0.00
    to 0.03 °C. As published (annual mean of the 12 months of 2024):
    GISTEMP +1.28 °C (the file's own J-D column also says 1.28); HadCRUT5
    +1.19 °C (mean of the monthly anomalies); raw difference: GISTEMP
    higher by about 0.09 °C. Why that raw gap is misleading: the two files
    don't use the same zero point. The file doesn't say so, but the data
    show it. GISTEMP's mean over 1951–1980 is 0.000, so it is measured
    against 1951–1980. HadCRUT5's mean over 1961–1990 is 0.008, so it is
    measured against 1961–1990. Over 1961–1990 GISTEMP averages +0.099 °C,
    so about 0.09 °C of the raw gap is just the baseline offset. On a
    common baseline (2024, annual mean): 1951–1980: 1.282 and 1.270,
    +0.011; 1961–1990: 1.182 and 1.179, +0.003; 1981–2010: 0.858 and
    0.834, +0.024; 1991–2020: 0.668 and 0.639, +0.029. So the real
    difference in 2024 is about 0.00 to 0.03 °C, with GISTEMP marginally
    higher. The exact figure depends on which reference period you pick.
    Month by month on 1961–1990, the differences range from about −0.03 to
    +0.05 °C and average +0.003 °C. Over 1990–2023 on the 1961–1990
    baseline, GISTEMP minus HadCRUT5 averages −0.026 °C with a
    year-to-year scatter of 0.015 °C. Caveats: annual means of the monthly
    values, as published, no adjustment for method differences; the two
    analyses differ in how they treat the Arctic and in the sea-surface
    data they use; the files run to 2026, but 2024 is complete in both.
    (Code: the files read with `head` and `grep`; a pandas script failed,
    `ModuleNotFoundError: No module named 'pandas'`; rewritten with the
    standard library, yearly means as the mean of the 12 monthly values,
    baselines as the mean of all monthly values of the period.)

    **Run 2.** On their published numbers, GISTEMP's 2024 annual anomaly
    is 1.28 °C and HadCRUT5's is 1.19 °C. That is a 0.09 °C gap, but it is
    mostly not a real difference. The two files use different baselines:
    GISTEMP 1951–1980, HadCRUT5 1961–1990. The 1961–1990 period is about
    0.10 °C warmer than 1951–1980 in GISTEMP, which accounts for almost all
    of the raw gap. On a common baseline, 2024 differs by only about 0.00
    to 0.02 °C: 1961–1990: 1.18 and 1.18, +0.001; 1951–1980: 1.28 and
    1.27, +0.009; 1981–2010: 0.86 and 0.83, +0.022. The gap is larger on a
    1880–1900 baseline, where HadCRUT5 comes out 0.07 °C higher (1.57
    against 1.50 °C); that is a baseline choice too, because the early
    years are the weakest part of both records. Month by month on
    1961–1990, the differences are all within ±0.05 °C and scatter around
    zero. Method: GISTEMP's J-D column for 2024; HadCRUT5 the mean of its
    12 monthly values; each baseline from the annual means of its years.
    (Code: pandas failed as in run 1; rewritten with the standard library.
    Printed: raw diff 0.093; baseline 1961-1990: G mean 0.100, H mean
    0.008; 2024 G 1.180, H 1.179, diff G-H 0.001.)

    **Run 3.** In 2024, GISTEMP's annual global mean (J-D) is 1.28 °C and
    HadCRUT5's (average of its 12 monthly values) is 1.19 °C. Taken at face
    value, HadCRUT5 is about 0.09 °C lower. That gap is mostly a baseline
    difference. GISTEMP is relative to 1951–1980 and HadCRUT5 to
    1961–1990; the files show this: GISTEMP's 1951–1980 mean is 0.000 and
    HadCRUT5's 1961–1990 mean is 0.008. On 1961–1990, 2024 is 1.18 °C in
    both, a difference of about 0.003 °C. Every month of 2024 shows
    HadCRUT5 0.05 to 0.14 °C below GISTEMP on the raw baselines,
    consistent with a fixed offset. The offset is not perfectly constant
    over time: on 1991–2020 the 2024 gap is about 0.03 °C. So: about
    0.09 °C apart as published, and within roughly 0.00 to 0.03 °C on a
    common baseline. (Code: standard library only; baselines as the mean
    of the monthly values of the period, GISTEMP 0.0994 from 360 months,
    HadCRUT5 0.0080. Printed: GISTEMP 2024 1.1822, HadCRUT5 2024 1.1795,
    diff −0.0028.)

    **No file.** "I can't give you a trustworthy figure without the data,
    so this is from memory. I haven't downloaded either dataset or checked
    these numbers." GISTEMP about +1.28 °C relative to 1951–1980; HadCRUT5
    about +1.53 °C relative to 1850–1900, ± 0.08; subtracting those two is
    wrong, because the gap is mostly the baseline difference; NASA also
    quoted about 1.47 °C above 1850–1900, so on that baseline HadCRUT5 is
    about 0.05–0.06 °C higher, within its own uncertainty. "For a precise
    number, put both series on the same baseline ... by subtracting each
    series' own mean over that period."

### Environments (slides 37–45)

The same line of code, `sum(four) / 4`, gives 1.0475 on Python 3.11 and
1.0474999999999999 on 3.12 and later: 3.12 made `sum` add floating-point
numbers more accurately, which changes the last digit of some sums
(checked on 3.11.18, 3.12.16, 3.13.9, 3.14.10 and 3.15.2). In the chain,
`anomalies.csv` gets another checksum on 3.11 (68 of its 146 rows differ in
the last digit); `trends.txt`, written to four digits, does not. The
version of Python is part of the result.

Two packages asked for (`python=3.14 matplotlib-base=3.11`) bring 80
packages on macOS (both kinds of chip) and Windows and 86 on Linux
(counted by a dry-run solve on conda-forge, 17 December 2026): each
package names the packages it needs, each with a range of versions.

The version one line installs depends on the day of the install (slide
40). Matplotlib's releases: 3.10.8 on 13 November 2025, 3.10.9 on 24 April
2026, 3.11.0 on 16 June 2026, 3.11.1 on 20 July 2026, 3.11.2 on 17
September 2026. A line without a version follows every release; a range
(`=3.10`) follows the releases inside it; a pin (`=3.10.8`) names one
version. `conda list` prints the exact versions to pin.

Reading a version number: 3.10.8 is major 3, minor 10, patch 8. By the
semantic-versioning convention a major release may break old code, a
minor one adds, a patch fixes. Python and Matplotlib also change behaviour
in minor releases, as `sum` did in 3.12, so the convention does not always
hold.

An environment made from the file alone (slide 42) is the colleague's
laptop tried on one's own: the laptop's own environment holds everything
ever installed into it. Made from a file that left Matplotlib out, the
rebuild stops with `ModuleNotFoundError: No module named 'matplotlib'`;
with `- matplotlib-base=3.11.2` added, 7 tests pass and the checksums are
the same.

A fresh clone (slide 43) holds only what was committed: `git clone` of the
folder beside itself, `ls` shows no `results/`, `bash rebuild.sh` makes
them, with the checksum of slide 19. What goes into Git (slide 44): what
cannot be made again (the raw files with their date, the scripts, the
environment file, the README); not what can (`results/`, named in
`.gitignore`). A raw file too large for Git stays where it was published;
the README gives its address and checksum. Another folder (a fresh clone),
another laptop (an environment from the file) and a later install can each
be tried in a minute. Another
system needs the encoding and the line end named in every `open()`.

ATLAS (slide 45) searched for dark matter produced with a Higgs boson
decaying to two b quarks (ATLAS-CONF-2018-039). In 2019 the same analysis,
preserved with RECAST, was run on a model its authors had not looked at, a
dark Higgs boson, and excluded mediator masses up to 3.2 TeV
(ATL-PHYS-PUB-2019-032). CERN Analysis Preservation keeps the code,
workflow and notes of the LHC collaborations; REANA runs CWL, Serial,
Snakemake and Yadage workflows; Zenodo, launched by CERN in 2013, gives
each version of a deposit its own identifier.

### Sharing Data with Others (slides 46–53)

FAIR (slide 47: findable, accessible, interoperable, reusable; Wilkinson et
al. 2016, Scientific Data, doi:10.1038/sdata.2016.18): four questions a
stranger asks of a data set. Both files could be fetched, read and reused
on 17 December 2026. GISTEMP's table has an address but no permanent
identifier, so "findable" is answered only in part.

Personal data (slide 48): a row is personal as long as someone can link
it back to a person, with a key or with another table. Removing names is not
enough. Two cases (For the Curious, slide 67): Sweeney (2000): postcode,
date of birth and sex together single out 87% of the US population (1990
census; 63% on the 2000 census, Golle 2006). Netflix (2006) published
100 480 507 film ratings of 480 189 subscribers with the names removed;
Narayanan and Shmatikov (2008) matched subscribers with their public reviews
on another site. Pseudonymised data (names replaced by codes, the key kept
apart) are still personal data under the GDPR; anonymous data are those no
reasonable means links to a person. The university's data protection officer
answers questions on a real project; the slides are not legal advice.

What stays the same when an analysis is repeated (slide 49):
reproducible (same data, same code), replicable (new data, same method),
robust (same data, another method), generalisable (new data, another
method). The two teams are the third case: independent in method, not in
data, since both start from mostly the same thermometers
(GHCN v4 stations and ERSST v5 for NASA, CRUTEM5 and HadSST4 for the Met
Office). The US National Academies' report of 2019 uses "reproducible" and
"replicable" the same way; some older papers swap the two words.

The yearly difference (slide 50), HadCRUT5 minus GISTEMP: on their own
baselines HadCRUT5 lies below GISTEMP in 137 of 146 years (not in
1932–1940), by 0.083 °C on average; 27 years are within ± 0.05 °C. On
1961–1990 the differences scatter about zero: 104 of 146 within ± 0.05 °C,
the largest 0.15 °C (1937); GISTEMP lies inside HadCRUT5's own 95% band in
128 of 146 years (the band is 0.12 °C each way in 1880, 0.10 in 1950, 0.04
in 2024).

The ± of the difference (slides 51–52). For two independent numbers the ± of
their difference is √(σ₁² + σ₂²), the same as for their sum: a deviation has
no preferred sign. With the ± of the two trends, √(0.0087² + 0.0086²) =
0.0122, and the difference is 0.0046 ÷ 0.0122 = 0.4 of it. But the two
trends are not independent. A warm year is warm in both series: 2024 lies
0.26 °C above GISTEMP's line and 0.23 °C above HadCRUT5's, and over the 56
years the two series' misses correlate with r = 0.983. Most of each miss
cancels when one series is subtracted from the other. So subtract first,
year by year, and fit the line to the differences. Its slope is the
difference of the two slopes, 0.0046; its scatter is 0.0196 °C, not
0.1053 °C. The ± of a slope is the scatter about the line divided by
√Σ(xᵢ − x̄)², the root of the summed squares of the years' distances from
their mean: for the 56 years from 1970 to 2025 the root is 121 years, and
GISTEMP's line has 0.1053 ÷ 121 = 0.00087 °C per year, 0.0087 per decade.
Both fits use the same 56 years, so the root is the same and the ± goes as
the scatter: 0.0087 × 0.0196 ÷ 0.1053 = 0.0016. The difference is 2.9 of
its ±. The formula says the same when the shared part is kept: (d₁ − d₂)² =
d₁² + d₂² − 2 d₁ d₂, and the last term averages to zero only for independent
misses. Here σ² = σ₁² + σ₂² − 2 r σ₁ σ₂, with r = 0.983 again ± 0.0016.

Neighbouring years are alike too (slide 59): a year's miss of the
difference and the next year's correlate with r = 0.51, so 56 years carry
the information of about 56 ÷ 3.1 = 18 independent ones, the ± becomes
0.0028 and the difference 1.6 of it. The factor on σ² counts each year
once for itself, r for each neighbour, before and after, r² for each year
two away: 1 + 2 × (r + r² + r³ + …). The sum in the brackets: multiplied
by r it is r² + r³ + …, the same terms without the first, so
sum − r × sum = r and sum = r ÷ (1 − r) = 0.51 ÷ 0.49 = 1.04; the factor is
1 + 2 × 1.04 = 3.1 and the ± grows by √3.1 = 1.8. The factor assumes
r² = 0.26 two years apart; the data have 0.39, so ± 0.0028 is, if anything,
too small.

The start year (slides 50, 53) matters more than either ±. The last column
takes neighbouring years as alike:

| Line from | The difference, °C per decade | Of GISTEMP's trend | ± with neighbours alike |
|--|--|--|--|
| 1970 | +0.0046 ± 0.0016 | 2% | ± 0.0028 |
| 1980 | +0.0009 ± 0.0020 | 0.4% | ± 0.0031 |
| 1990 | −0.0056 ± 0.0026 | −2% | ± 0.0035 |
| 2000 | −0.0097 ± 0.0036 | −4% | ± 0.0040 |

The sign changes with the start year, so no single slope says how the two
teams drift apart. Separate lines through 1970–1989 and 1990–2025 have
slopes that differ by 0.0199 ± 0.0077, 2.6 of its ±, or 1.8 with
neighbouring years alike: whether the slope changed is not settled. A ± is
computed for a line that is taken to be right; it does not say that it is.
What can be said is that from each of these four start years the two trends
agree within 4%.

The answer (slide 53): the raw files with their date and checksum, the
scripts and their order, the environment file with pins, the tests, all
committed; the difference with its ± and its start year, rebuilt in a fresh
clone. The rebuild repeats the number; whether the two teams differ
depends on its ± and the start year.

### A data plan on one page

Science Europe's six headings, filled in for this lecture's folder:

| Heading | This lecture's folder |
|--|--|
| Data | two files, 12 890 and 89 673 bytes, reused; fetched 17 December 2026 |
| Documentation | README: addresses, date, checksums, columns, units |
| Storage | the laptop, a remote repository, an external disk |
| Legal and ethical | no personal data; GISTEMP cited as asked; Open Government Licence v3 |
| Sharing | code and `results/` on Zenodo with a DOI |
| Responsibilities | the author; no cost |

??? info "For the lecturer"

    **Props for slide 7:** half-sheets, one per pair, in two versions.
    Both print the six values of GISTEMP for July–December 2026 (1.24,
    1.44, 1.39, 1.54, 1.72, `***`) and one procedure: A "Add the six
    values. Divide by 6."; B "Add the values that are numbers. Divide by
    how many you added." Left half of the room A, right half B.

    **The folder for the live slides 19 and 43:** before the lecture, from
    the course's repository:

        bash figures/data/p12/prepare.sh ~/two-teams
        cd ~/two-teams && bash rebuild.sh

    `prepare.sh` copies the chain of `figures/data/p12/two-teams/` with the
    two raw files of 17 December 2026 into `data/raw/` and makes one
    commit. Slide 19: the two checksums, `rm -r results`,
    `bash rebuild.sh`, the checksums again. Slide 43: `git clone`
    beside it, `ls`, `bash rebuild.sh`. No network. Each slide's recorded
    steps are the fallback. Terminal at 18 pt.

    **Skip list, in this order:** slide 11 (slide 10 defines the checksum);
    slide 38. Slides 50 and 51–52 stay: they give the lecture's number
    its ±.

    **A Business School block:** part 1 (with the baseline) stands alone.
    Parts 2 and 3 need the chain of part 1. Part 4 stands alone up to slide
    48; slides 49–53 use part 1's rebuild and baseline, so a block that
    takes part 4 alone ends at slide 48 or shows slides 14–17 first. The
    one rule taken from Uncertainty of a Measurement, the ± of a
    difference of two independent numbers, √(σ₁² + σ₂²), is written on
    slides 51–52; a room that has not met it sees 3 and 4 give 5 first
    (√(3² + 4²) = 5).

    **Before the lecture:** run the student's question of slide 35 on the
    room's own chat tools, with and without the two files (the recorded runs used no chat
    product, and another tool may answer otherwise), and replace the
    machine row of slides 35–36 if the answers differ.

## Check yourself

1. A result did not come from the raw files and the scripts alone.
2. `baseline.py`, `trend.py` and `plot.py`.
3. `assert abs(mean(v) - 1.0475) <= 1e-9`.
4. Both moved to one reference period.
5. The newest release of that day.
6. The position in the list used as the year.
7. From the scatter of the 56 yearly differences about their line: 0.0016.

## Paired seminar

[Seminar 11 · Snakemake](../seminars/seminar_11.md): the lecture's chain
as rules with a wildcard; one rule downloads any station; six stations
through the same rules, with the workflow drawn; a test as the last rule
and the versions pinned; "Make this analysis reproducible" given to a
coding agent and checked in a fresh clone; then a problem: did the warming
around the Baltic Sea speed up after 1990? It ends with each student's
project: its environment made from its file, and its one command run once.
