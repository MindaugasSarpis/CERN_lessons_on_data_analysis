# Seminar 13 · Computing

**Paired lecture:** 13 From a Laptop to the Grid · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How long does this laptop need for one month and for one year of New York taxi trips, and do four processes help?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**Times differ per laptop, and from run to run.** Every time on this page
was measured on the course's workstation (AMD Ryzen 7 9800X3D, 16 logical
cores, Linux under Windows), while other programs ran on it; the room's
times will differ, and the comparisons are what carry over.

**If time runs short:** leave out section 5 (resampling over processes);
its idea is the lecture's Amdahl slides, its calls are on the library card.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda (pandas,
      NumPy and pyarrow, about 100 MB when conda has none of them) and for
      the data: about 70 MB for one pair over the session. Each pair needs
      one chat tool for section 3 and Part 3, the one they use.
    - **No file is handed out.** The scripts fetch their data from public
      addresses:
        - the lecture's file, `D0_KPi.csv` (3.9 MB, 91 583 rows): the
          LHCb collaboration's masterclass file, CERN Open Data record 401,
          [doi:10.7483/OPENDATA.LHCb.E7EJ.JUWR](https://doi.org/10.7483/OPENDATA.LHCb.E7EJ.JUWR),
          licence Creative Commons Zero v1.0 Universal, written out as
          text by the course; fetched from the course's site in section 1;
        - the New York taxi trips, sections 6 and 8: NYC Taxi and Limousine
          Commission (TLC), Trip Record Data
          ([its page](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)),
          one Parquet file per month; the AWS Registry of Open Data lists
          it with the licence "http://www1.nyc.gov/home/terms-of-use.page",
          the City of New York's terms of use.
    - **The outputs** on this page were printed on 22 December 2026
      with Python 3.14.11, pandas 3.1.2, NumPy 2.5.5 and pyarrow 26.0.1
      from conda-forge, in a new environment made as in section 1. The
      sums, counts and shares print the same everywhere; the times do not.
    - **Before section 3:** open one chat tool that runs code.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell); the Python
      extension: [Setup, step 7](../setup.md#extensions).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis`, the cores and the download speed { #start }

<!-- 0:00 · 15 min -->

An environment is a folder with its own Python and its own packages; `analysis` is the course's, made at the start of each seminar.

1. In VS Code, **View** > **Terminal**. Make the folder and go into it.

    ```text
    $ mkdir ~/computing-s13
    $ cd ~/computing-s13
    $ pwd
    /Users/smilte/computing-s13
    ```

2. **File** > **Open Folder...** > `computing-s13` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is empty.

3. Add today's packages to `analysis` from conda-forge, or make it if this
   laptop has none. `conda env list` shows whether it is there. A few
   minutes.

    - `analysis` is in the list:

        ```text
        $ conda install -n analysis -c conda-forge python=3.14 pandas numpy pyarrow --yes
        ```

    - it is not:

        ```text
        $ conda create -n analysis -c conda-forge python=3.14 pandas numpy pyarrow --yes
        ```

    The last step of today runs in your project's own environment. If the
    list does not show `project` ([Seminar 11, section
    9](seminar_11.md#project-env) makes it), start this line now, in a
    second terminal, in the project's folder; it runs during Part 2.

    ```text
    $ conda env create -f environment.yml -n project --yes
    ```

    pyarrow is today's library: it reads and writes Parquet, a file format
    that stores a table column by column, compressed. pandas calls it.
    `multiprocessing` and `time` come with Python.

4. Switch it on; ask for the versions and the number of cores.

    ```text
    $ conda activate analysis
    $ python -c "import pyarrow, pandas; print(pyarrow.__version__, pandas.__version__)"
    26.0.1 3.1.2
    $ python -c "import os; print(os.cpu_count())"
    16
    ```

    `os.cpu_count()` counts logical cores: a core that runs two threads
    counts twice. Write the number on paper.

5. Fetch the lecture's file. `-O` keeps its name. Write down the number
   under `Dload`, the bytes a second.

    ```text
    $ curl -O https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis/2027/workbook/data/D0_KPi.csv
      % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                     Dload  Upload   Total   Spent    Left  Speed
    100 3834k  100 3834k    0     0  10.3M      0 --:--:-- --:--:-- --:--:-- 10.3M
    $ head -3 D0_KPi.csv
    M,PT,TAU,IPCHI2
    1880.649,3000.9534,0.00041271152,1299.1675
    1860.6599,2803.4126,0.0001864154,0.34182164
    ```

    curl's `k` is 1024 bytes and its `M` 1024 × 1024: 3834k is the file's
    3 926 142 bytes, and 10.3M is 10.8 million bytes a second. The
    columns: `M` the mass of a kaon–pion pair in MeV/c², `PT` its momentum
    across the beam in MeV/c, `TAU` the decay time in ns, `IPCHI2` a number
    without unit.

6. Write the environment into a file. Click `environment.yml` in the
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
      - pandas
      - numpy
      - pyarrow
    ```

    A list made by `conda install` into an older `analysis` holds that
    environment's earlier packages too.

7. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**): the log of what a chat tool did for you and how you checked
   it, one entry of four lines per result, which begin `- Tool:`,
   `- Predicted:`, `- Verified:`, `- Validated:`.

8. Tell VS Code which Python to use: `Ctrl+Shift+P` (macOS `Cmd+Shift+P`),
   `Python: Select Interpreter`, the entry with `envs/analysis` in its
   path.

**Check:** `(analysis)` at the start of the prompt; `environment.yml`, `AI_USE.md` and `D0_KPi.csv` in the Explorer; the number of cores and the `Dload` speed on paper.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five complete scripts; the room watches or types along.
For each: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal.

### 2. The sum of `PT`, five times { #noise }

<!-- 0:15 · 10 min -->

`time.perf_counter()` reads a clock in seconds; the difference of two readings is the time between them. A time has noise, so a step is run five times and the smallest kept.

```python title="sum_pt.py"
import csv
import time

with open("D0_KPi.csv") as f:
    pt = [float(row["PT"]) for row in csv.DictReader(f)]



def loop_sum(values):
    total = 0.0
    for v in values:
        total += v
    return total


times = []
for run in range(5):
    start = time.perf_counter()
    total = loop_sum(pt)
    times.append(time.perf_counter() - start)
print("five times (ms):", [round(1000 * t, 3) for t in times])
print("smallest:", round(1000 * min(times), 3), "ms; sum:", total)

first, rest = pt[:10000], pt[10000:]
for name, part in [("first 10 000", first), ("other", rest)]:
    print(name, "rows:", len(part), "sum:", round(sum(part), 3),
          "mean:", round(sum(part) / len(part), 1))
print("mean of all rows:", round((sum(first) + sum(rest)) / len(pt), 1))
print("mean of the two means:",
      round((sum(first) / len(first) + sum(rest) / len(rest)) / 2, 1))
```

```text
$ python sum_pt.py
five times (ms): [0.602, 0.627, 0.583, 0.574, 0.617]
smallest: 0.574 ms; sum: 315863189.718998
first 10 000 rows: 10000 sum: 34748053.368 mean: 3474.8
other rows: 81583 sum: 281115136.351 mean: 3445.8
mean of all rows: 3448.9
mean of the two means: 3460.3
```

The file is read once, outside the clock; only the loop is timed. The
function `loop_sum` adds the values one after another, as the lecture's
slide "The Sum of the PT Column as a Loop" does.

**Notice:** The five times lie between 0.574 and 0.627 ms; the smallest, 0.574 ms for 91 583 rows, is 6.3 ns a row. The two sums add up to the whole and the two counts to 91 583, so the mean of all rows, 3448.9, follows from the parts. The mean of the two means, 3460.3, does not: the first part has 10 000 rows, the second 81 583.

**Ask the room:** a job splits the rows over four processes and each returns its mean. How does the job get the mean of all rows?

??? note "Answer"
    Each process returns its sum and its count, not its mean; the job adds
    the four sums and divides by the four counts added. Four means can be
    merged only weighted by their counts, which is the same thing. Part 3
    uses this.

---

### 3. The machine check, live { #machine-check }

<!-- 0:25 · 12 min -->

The lecture asked a machine to make this sum faster with processes. Here the room asks a chat tool, and times the answer on the same laptop.

1. Open a new chat. Attach `D0_KPi.csv`, paste `sum_pt.py`, and type the
   question as a student types it:

    ```text
    Make this sum faster with multiprocessing.
    ```

2. Save its code as `machine_1.py` and run it. A script that starts
   processes stops with an error, or starts itself again and again, when
   its main lines are not under `if __name__ == "__main__":`. Write its
   time and its sum on the board, beside `sum_pt.py`'s.

3. A second new chat, the same file, and the question as a specification:

    ```text
    This loop adds 91 583 floats, the column PT of D0_KPi.csv. Would
    splitting it over processes make it faster? Give the code, time one
    process and four on the same machine, the smallest of five runs each,
    and say from how much work four processes win.
    ```

4. Save, run, the same two numbers on the board. Each pair writes its entry
   into `AI_USE.md`, four lines: the tool, the prediction, what was verified
   (the two times and the two sums), what was validated (is the sum the slow
   part of the run?), or "not checked".

One version of what the machines write, the sum split into four chunks,
timed on the same laptop:

```python title="pool_sum.py"
import csv
import time
from multiprocessing import Pool


def chunk_sum(chunk):
    total = 0.0
    for v in chunk:
        total += v
    return total


if __name__ == "__main__":
    with open("D0_KPi.csv") as f:
        pt = [float(row["PT"]) for row in csv.DictReader(f)]
    size = len(pt) // 4 + 1
    chunks = [pt[i:i + size] for i in range(0, len(pt), size)]
    one, four = [], []
    for run in range(5):
        start = time.perf_counter()
        total = chunk_sum(pt)
        one.append(time.perf_counter() - start)
        start = time.perf_counter()
        with Pool(4) as p:
            parts = p.map(chunk_sum, chunks)
        four.append(time.perf_counter() - start)
    print("one process:  ", round(1000 * min(one), 3), "ms, sum", total)
    print("four processes:", round(1000 * min(four), 3), "ms, sum", sum(parts))
```

```text
$ python pool_sum.py
one process:   0.585 ms, sum 315863189.718998
four processes: 18.975 ms, sum 315863189.7190018
```

The reference: the first prompt, run on 22 December 2026 in three new
sessions of Claude, told to answer as a chat assistant that runs Python;
run 3 a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code, and none offered processes
as faster.

| Run | The loop | A pool of processes on the sum | What it proposed |
|--|--|--|--|
| 1 | 1 ms of a 100 ms script | 124–134 ms for the whole script | read the file as bytes: 23 ms |
| 2 | 4.7 ms | 22–100 ms for the sum alone | `sum(pt)` or NumPy |
| 3 | about 1 ms of 99 ms | 22–32 ms | split the reading of the file, not the sum |

**Notice:** Four processes take 18.975 ms, 32 times the loop's 0.585 ms: the time goes to starting them and sending them the numbers. The two sums differ in the last digits, .718998 against .7190018, from the order of the additions. The function `chunk_sum` stands at the top level of the file and the main lines under `if __name__ == "__main__":`: each new process imports the file to find the function, and the guard keeps it from starting processes of its own.

**Ask the room:** which of the two answers do you trust, and what would you check first?

??? note "Answer"
    The one that was timed on this laptop against the loop, with the two
    sums printed. Check the sums first (they may differ in the last digits,
    from the order of the additions; a larger difference is a lost or
    doubled chunk), then the two times, each the smallest of five.

---

### 4. One step vectorised { #vectorised }

<!-- 0:37 · 6 min -->

`numpy.loadtxt` reads a column into an array; `pt.sum()` adds it in compiled code, and `pt > 6000` compares every element at once.

```python title="vectorised.py"
import time
import numpy as np

pt = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=1)
times = []
for run in range(5):
    start = time.perf_counter()
    total = pt.sum()
    times.append(time.perf_counter() - start)
best = min(times)
print(len(pt), "values; sum:", total)
print("smallest of five:", round(1000 * best, 4), "ms,",
      round(1e9 * best / len(pt), 2), "ns per row")
print("kept by PT > 6000:", (pt > 6000).sum())
```

```text
$ python vectorised.py
91583 values; sum: 315863189.719
smallest of five: 0.0111 ms, 0.12 ns per row
kept by PT > 6000: 3649
```

`usecols=1` is the second column, `PT`; `skiprows=1` skips the header.
`(pt > 6000)` is an array of `True` and `False`, and `.sum()` counts the
`True`.

**Notice:** 0.0111 ms, 52 times faster than the loop's 0.574 ms, on one process; 3649 kept, as on the lecture's slides. The sum prints as 315863189.719: NumPy adds in pairs, as the room did with the cards, and its rounding differs from the loop's.

**Ask the room:** the array is faster than the loop and needs no extra process. When would processes still help?

??? note "Answer"
    When each step takes long and the steps are independent: a fit per
    file, a simulation per seed, a file per month. Then the fixed price of
    starting processes is small beside the work. Section 5 has such a job.

---

### 5. A job worth splitting: the ± of the kept share by resampling { #pool }

<!-- 0:43 · 12 min -->

Resampling draws 91 583 rows from the file with replacement, many times; the spread of the kept share over the draws is its ±. Each draw is independent of the others, so the draws split over processes.

```python title="resample.py"
import time
from multiprocessing import Pool
import numpy as np

pt = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=1)


def kept_share(seed):
    rng = np.random.default_rng(seed)
    draw = rng.choice(pt, size=len(pt), replace=True)   # 91 583 rows, with replacement
    return (draw > 6000).mean()


if __name__ == "__main__":
    share = (pt > 6000).mean()
    rule = np.sqrt(share * len(pt)) / len(pt) * np.sqrt(1 - share)
    times = {}
    for processes in [1, 2, 4]:
        start = time.perf_counter()
        with Pool(processes) as p:
            shares = p.map(kept_share, range(2000))
        times[processes] = time.perf_counter() - start
        print(f"processes: {processes}, time: {times[processes]:.2f} s")
    print(f"kept share {100 * share:.3f}%; spread of 2000 draws "
          f"{100 * np.std(shares, ddof=1):.4f}%; the rule {100 * rule:.4f}%")
    split = (times[1] - times[4]) / 0.75
    rest = times[1] - split
    f = split / times[1]
    print(f"split {split:.2f} s, rest {rest:.2f} s, f = {f:.3f}")
    print(f"predicted on 2: {rest + split / 2:.2f} s, measured {times[2]:.2f} s")
```

```text
$ python resample.py
processes: 1, time: 1.46 s
processes: 2, time: 0.70 s
processes: 4, time: 0.38 s
kept share 3.984%; spread of 2000 draws 0.0630%; the rule 0.0646%
split 1.44 s, rest 0.02 s, f = 0.986
predicted on 2: 0.74 s, measured 0.70 s
```

`np.random.default_rng(seed)` makes a random generator from a number, so a
draw can be repeated; `Pool(processes).map(f, range(2000))` calls `f` on
each of the 2000 seeds, spread over the processes, and returns the results
in order. The rule is the course's ± of a share: √n ÷ N × √(1 − share).

**Notice:** One process 1.46 s, two 0.70 s, four 0.38 s. The 2000 shares spread by 0.0630%; the rule gives 0.0646%. From one and four processes: (1.46 − 0.38) ÷ 0.75 = 1.44 s split, the rest 0.02 s, f = 0.986; on two processes the law predicts 0.74 s, and 0.70 s was measured.

**Ask the room:** with 16 processes, how long would it take, by the f just measured?

??? note "Answer"
    The law: 0.02 + 1.44 ÷ 16 = 0.11 s, 13 times faster than one process.
    Measured on the same machine: 0.22 s on 16 processes, 0.26 s on 8,
    0.37 s on 4, 1.47 s on 1. The 16 logical cores of this machine are 8
    physical cores that run two threads each, and each process starts by
    reading the file: the part that does not split grows with the number of
    processes, which the law with one f leaves out.

---

### 6. CSV against Parquet on one month of taxi trips { #parquet }

<!-- 0:55 · 10 min -->

The TLC publishes every taxi trip of New York, one Parquet file per month and kind of taxi. January 2024, yellow taxis: one row per trip, 19 columns (pick-up and drop-off time, distance in miles, fare, tip, total).

```python title="taxi_formats.py"
import os
import time
import urllib.request
import pandas as pd

URL = ("https://d37ci6vzurychx.cloudfront.net/trip-data/"
       "yellow_tripdata_2024-01.parquet")
start = time.perf_counter()
urllib.request.urlretrieve(URL, "yellow_2024-01.parquet")
print("download:", round(time.perf_counter() - start, 1), "s,",
      os.path.getsize("yellow_2024-01.parquet"), "bytes")


def timed(label, read):
    start = time.perf_counter()
    table = read()
    print(f"{label}: {time.perf_counter() - start:.2f} s, {table.shape}")
    return table


trips = timed("read_parquet", lambda: pd.read_parquet("yellow_2024-01.parquet"))
trips.to_csv("yellow_2024-01.csv", index=False)
print("CSV:", os.path.getsize("yellow_2024-01.csv"), "bytes")
timed("read_csv", lambda: pd.read_csv("yellow_2024-01.csv"))
timed("read_parquet, two columns", lambda: pd.read_parquet(
    "yellow_2024-01.parquet", columns=["trip_distance", "total_amount"]))
```

```text
$ python taxi_formats.py
download: 0.6 s, 49961641 bytes
read_parquet: 0.11 s, (2964624, 19)
CSV: 310608360 bytes
...: DtypeWarning: Columns (6: store_and_fwd_flag) have mixed types. Specify dtype option on import or set low_memory=False.
read_csv: 1.00 s, (2964624, 19)
read_parquet, two columns: 0.01 s, (2964624, 2)
```

`urlretrieve` saves a file from an address; `read_parquet(columns=[...])`
reads only the columns named, which Parquet stores apart from the others.

**Notice:** The same table: 49 961 641 bytes as Parquet, 310 608 360 as CSV, 6.2 times more. Parquet is read in 0.11 s, CSV in 1.00 s; two columns of Parquet in 0.01 s. pandas warns about column 6: a CSV file keeps no types, so pandas guesses each column's type from its text.

**Ask the room:** the download took 0.6 s. What does the size ÷ the speed of section 1 give, and why do the two differ?

??? note "Answer"
    49 961 641 bytes at section 1's 10.8 million bytes a second would take
    4.6 s; the download took 0.6 s, 83 million bytes a second. The speed of one
    download is not the speed of the link: a small file spends much of its
    time on the start (a round trip to ask, and a connection that speeds up
    over several round trips), and the two files came from different
    servers. The taxi files come from a content delivery network, with
    copies on servers near the user.

---

### 7. Library card { #card }

<!-- 1:05 · read during Part 3 -->

Every call of the examples and of the solution below, one line each.

| Call | What it does |
|--|--|
| `time.perf_counter()` | a clock in seconds; the difference of two readings is the time between them |
| `os.cpu_count()` | the number of logical cores |
| `csv.DictReader(f)` | the rows of a CSV file, each a dictionary by column name |
| `with Pool(4) as p:` | four worker processes, closed at the end of the block |
| `p.map(f, items)` | `f` called on every item, spread over the workers; the results in order |
| `if __name__ == "__main__":` | the lines run only when the file is run, not when a worker imports it |
| `np.loadtxt(path, delimiter=",", skiprows=1, usecols=1)` | one column of a CSV file as an array |
| `pt.sum()`, `(pt > 6000).sum()`, `(pt > 6000).mean()` | the sum; how many are above 6000; their share |
| `rng = np.random.default_rng(seed)` | a random generator that repeats for the same seed |
| `rng.choice(pt, size=len(pt), replace=True)` | a draw of as many values, with replacement |
| `np.std(values, ddof=1)` | the spread of the values (the standard deviation) |
| `urllib.request.urlretrieve(URL, name)` | a file from an address, saved under a name |
| `pd.read_parquet(path_or_URL)` | a Parquet file as a table |
| `pd.read_parquet(path, columns=["a", "b"])` | only the columns named |
| `table.to_csv(name, index=False)` | the table as a CSV file |
| `pd.read_csv(name)` | a CSV file as a table |
| `table.shape` | (rows, columns) |

---

## Part 3 · The problem { #part-3 }

### 8. Green taxis in 2024: the longest mean trip, and how long for every month { #problem }

<!-- 1:05 · 40 min -->

New York's green taxis serve the boroughs outside central Manhattan. The
TLC's files for them begin in August 2013; one per month, the latest
October 2026, 159 files on 17 December 2026. A month of 2024 is about
1.3 MB and 55 000 trips; the column `trip_distance` is the distance in
miles. The address of a month (`MM` = `01` to `12`):

```text
https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-MM.parquet
```

Source: NYC Taxi and Limousine Commission, Trip Record Data; the twelve
files of 2024 are 15 920 032 bytes together; the licence under "Before the
session".

**Which month of 2024 had the longest mean trip, what is the mean over the
year, and how long would this laptop need for every month since the files
begin, with one process and with four?**

Work in pairs, with any tools, an LLM too: the work is the idea and the checks, not the typing.

1. **Predict** (5 min), on paper, before any code: the time to download
   the twelve files at your speed of section 1; whether four processes will
   be faster for twelve files of 1.3 MB; the year's mean distance, to one
   digit.
2. **Solve** (20 min). One function for one month that returns its number
   of rows, the sum of `trip_distance`, and how many rows have a distance
   of 0 or above 100 miles (the file has no mark for a doubtful value).
   The twelve months with one process and with four, each timed, the
   smallest of three. A table: month, rows, mean distance.
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
        - The LLM's parallel version timed against the plain one.
        - The twelve counts added, against the number of rows of all twelve
          files read together.
        - f from the times on one process and on four, by the lecture's
          steps (there two processes removed half of the part that splits;
          four remove three quarters): the part that splits =
          (time on 1 − time on 4) ÷ 0.75; f = that part ÷ the time on 1.
          The largest speed-up it allows: 1 ÷ (1 − f).
    - **Validate**, the specification against the question:
        - Which mean is meant: the year's mean from the sums and counts,
          against the mean of the twelve monthly means. They differ: say
          why (section 2).
        - The result against your prediction; where they differ, which was
          wrong, and why.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (5 min). The script (it prints the table, the two times, f
   and the estimate for all months), `environment.yml`, one result line
   (the month of the longest mean trip, the year's mean, the time for all
   months on one process and on four), and the check log in `AI_USE.md`.

??? tip "Hint 1: twelve addresses"
    `URL.format(m)` with `URL = "...green_tripdata_2024-{:02d}.parquet"`
    writes the month with two digits: `{:02d}` makes 1 into `01`.
    `pd.read_parquet` reads straight from the address, and
    `columns=["trip_distance"]` fetches the one column.

??? tip "Hint 2: the function for the pool"
    `Pool.map` sends the function to the workers by its name: it must
    stand at the top level of the file, not inside another function, and
    the lines that start the pool go under `if __name__ == "__main__":`.
    Let it return numbers, not the table: sending a table back costs time.

??? tip "Hint 3: the estimate for all months"
    The time per file is the time for twelve ÷ 12. All 159 files take
    about 159 times that, on one process and on four. The 2024 files are
    smaller than those of 2014 and 2015, so the estimate is low; say so in
    the result line.

??? note "One solution"
    ```python title="green_2024.py"
    import time
    from multiprocessing import Pool
    import pandas as pd

    URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-{:02d}.parquet"


    def month(m):
        trips = pd.read_parquet(URL.format(m), columns=["trip_distance"])
        d = trips["trip_distance"]
        kept = d[(d > 0) & (d <= 100)]
        return (m, len(d), d.sum(), int((d == 0).sum()), int((d > 100).sum()),
                len(kept), kept.sum())


    if __name__ == "__main__":
        times = {}
        for processes in [1, 4]:
            runs = []
            for run in range(3):
                start = time.perf_counter()
                with Pool(processes) as p:
                    table = p.map(month, range(1, 13))
                runs.append(time.perf_counter() - start)
            times[processes] = min(runs)
        table = pd.DataFrame(table, columns=["month", "rows", "sum", "zero",
                                             "over_100", "rows_kept", "sum_kept"])
        table["mean"] = table["sum"] / table["rows"]
        table["mean_kept"] = table["sum_kept"] / table["rows_kept"]
        print(table[["month", "rows", "mean", "zero", "over_100", "mean_kept"]]
              .round(2).to_string(index=False))
        print("longest mean trip: month", table.loc[table["mean"].idxmax(), "month"],
              "| without 0 and over 100 miles: month",
              table.loc[table["mean_kept"].idxmax(), "month"])
        print("rows:", table["rows"].sum(), "| year's mean:",
              round(table["sum"].sum() / table["rows"].sum(), 2),
              "| mean of the monthly means:", round(table["mean"].mean(), 2))
        print("one process:", round(times[1], 2), "s; four:", round(times[4], 2), "s")
        split = (times[1] - times[4]) / 0.75
        f = split / times[1]
        print(f"f = {f:.2f}, ceiling {1 / (1 - f):.1f}")
        files = 159                                   # August 2013 to October 2026
        print(f"all {files} months: {times[1] / 12 * files:.0f} s on one process,",
              f"{times[4] / 12 * files:.0f} s on four")
    ```

    ```text
    $ python green_2024.py
     month  rows  mean  zero  over_100  mean_kept
         1 56551 31.49  2870        46       2.76
         2 53577 17.67  2846        26       2.79
         3 57457 13.52  3021        20       2.76
         4 56471 12.09  3196        13       2.81
         5 61003 14.61  3105        20       2.94
         6 54748 13.99  2729        16       3.02
         7 51837 11.28  2986        12       3.04
         8 51771 19.71  2688        16       3.27
         9 54440 18.41  2780        16       3.26
        10 56147 11.40  2598        13       3.02
        11 52222 27.14  2753        23       2.87
        12 53994 13.49  3002        14       2.82
    longest mean trip: month 1 | without 0 and over 100 miles: month 8
    rows: 660218 | year's mean: 17.02 | mean of the monthly means: 17.07
    one process: 1.34 s; four: 0.42 s
    f = 0.92, ceiling 12.6
    all 159 months: 18 s on one process, 6 s on four
    ```

    January has the longest mean trip, 31.49 miles, but a mean of 17 to 31
    miles is not a taxi ride in New York: 46 of January's trips are listed
    as over 100 miles (the longest 201 421.68), and they pull the mean up.
    Without the trips of 0 miles and over 100 miles, the means lie between
    2.76 and 3.27 miles, and August is the longest; the median of each
    month, which such trips do not move, lies between 1.79 and 1.98 miles.
    The twelve counts add up to 660 218. The year's mean from the sums and
    counts is 17.02, the mean of the twelve monthly means 17.07: the months
    have between 51 771 and 61 003 trips, and a mean of means weighs each
    month the same. One process 1.34 s, four 0.42 s: f = 0.92 (the script
    uses the unrounded times), at most 12.6 times faster; all 159 months
    about 18 s on one process and 6 s on four, at the size of the 2024
    files. Most of the time is waiting for the network, which splits well
    over processes.

**With your own project data:** the one step that takes longest, timed the smallest of five, and whether its parts are independent.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' times { #discuss }

<!-- 1:45 · 8 min -->

Two or three pairs show their table and their result line.

**Ask the room:** whose four processes were slower than one, and what was the fixed price?

??? note "Answer"
    Starting the processes, sending them the function and the month, and
    sending the results back. For twelve files of 1.3 MB read over the
    network the waiting splits well; on a slow connection, the four
    downloads share one link, and the gain shrinks.

**Ask the room:** f across the room's laptops. Why does it differ?

??? note "Answer"
    The part that splits here is mostly waiting for the network, not
    computing: f depends on the connection as much as on the cores. A
    laptop with more cores gains nothing when the link is full.

**Ask the room:** whose mean of means differed from the mean, and by how much?

??? note "Answer"
    The year's mean is 17.02 miles, the mean of the twelve monthly means
    17.07: 0.05 miles. A difference appears whenever the months hold
    different numbers of trips; the mean from sums and counts is the
    year's. Pairs that removed the trips over 100 miles first got about
    3 miles for both: the choice of rows moves the answer far more than
    the way of averaging.

A time is reported with the machine, the date and how it was taken (the smallest of how many runs); a speed-up with the times on one process and on several.

---

### 10. Your project: a fresh clone, and one time { #project }

<!-- 1:53 · 7 min -->

A clone holds only what is committed: if the one command runs there, the repository is complete. In the project's folder, with everything committed:

```text
$ conda activate project
$ git clone . ../project-check
$ cd ../project-check
$ time bash rebuild.sh
```

`time` prints how long the command took: `real` in Git Bash, `total` in
zsh. A run that stops at a missing file names what to commit, or what
`rebuild.sh` has to fetch: commit it in the project's folder, delete the
clone (`rm -rf ../project-check`) and clone again. No `rebuild.sh` yet: time
the script that makes your main number.

Go back to the project's folder (`cd -`) and write three lines in its
`README.md`, committed:

1. The one command that rebuilds the analysis, and its time in the clone.
2. Its slowest step, timed with `time.perf_counter()`, the smallest of five.
3. The machine (cores, memory) and the date.

---

## Optional, if the room is fast { #optional }

### 11. A job in the background, and why its log stays empty { #background }

<!-- — · 10 min -->

`&` at the end of a line runs it in the background and gives the prompt back; `>` sends what it prints into a file, the log.

A job of an hour runs in the background while the terminal stays free;
its log is how it reports. Here the job is `resample.py` of section 5.

1. Start it in the background and read the log at once. `[1]` is the
   job's number in this terminal, then its process id; yours differs.

    ```text
    $ python resample.py > resample.log &
    [1] 356311
    $ cat resample.log
    ```

    The log is empty, though the job has been at work for a second.

2. Wait for it to end (the terminal reports the job done), then read the
   log again.

    ```text
    $ wait
    $ cat resample.log
    processes: 1, time: 1.46 s
    processes: 2, time: 0.71 s
    processes: 4, time: 0.39 s
    kept share 3.984%; spread of 2000 draws 0.0630%; the rule 0.0646%
    split 1.43 s, rest 0.03 s, f = 0.977
    predicted on 2: 0.75 s, measured 0.71 s
    ```

3. The same with `-u`, and the log read two seconds after the start.

    ```text
    $ python -u resample.py > resample.log &
    [1] 357933
    $ cat resample.log
    processes: 1, time: 1.48 s
    ```

Python collects what it prints into a file and writes it in blocks of
several kilobytes, so a short log stays empty until the job ends; `-u`
writes each line at once. A batch system's job writes its log the same way.

**Notice:** the same script gives f = 0.977 here and 0.986 in section 5: a time, and anything worked out from it, varies from run to run.

---

## Aims practised

- ♻️ **Reproducibility:** each number comes from one script that fetches
  its data from a public address; a time names the machine, the date and
  the smallest of how many runs.
- 🔧 **Tool-agnosticism:** the same sum by a loop, by four processes, by an
  array; the same table as CSV and as Parquet; a chat tool's code timed
  against them.
- ⚙️ **Automation:** `green_2024.py` with another year or the yellow taxis
  runs the same checks.
- 📁 **Efficient work with data & files:** Parquet reads one column of
  2.9 million rows without reading the others.
