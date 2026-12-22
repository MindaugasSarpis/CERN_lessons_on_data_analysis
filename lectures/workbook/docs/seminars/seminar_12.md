# Seminar 12 · Algorithms

**Paired lecture:** 12 Algorithms and Data Structures · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Which two airports of Germany are nearest to each other, and how many distances did it take to find them?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out the second half of section 5 (selection sort timed against `sorted`); its numbers are in the lecture.

??? info "Before the session"
    - **Room:** VS Code and Miniforge on every laptop (the
      [Setup](../setup.md) page, steps 1–4); internet for conda (Python
      alone: about 30 MB) and for the two data files. Each pair needs one
      chat tool for section 7 and Part 3, the one they use.
    - **No file is handed out.** The data come from two public addresses:
        - GHCN-Daily's station list, `ghcnd-stations.txt` (11.4 MB),
          `https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt`:
          NOAA National Centers for Environmental Information. A US
          government work: no licence named; not CC0. Cite Menne et al.
          (2012), doi:10.7289/V5D21VHZ, with the access date; NOAA: "In
          most cases, electronic downloads of the data are free."
        - OurAirports' airport list, `airports.csv` (12.8 MB),
          `https://davidmegginson.github.io/ourairports-data/airports.csv`:
          OurAirports (ourairports.com/data): "All data is released to the
          Public Domain, and comes with no guarantee of accuracy or fitness
          for use."
    - **The numbers** on this page were printed on 21 December 2026 with
      Python 3.14 from conda-forge, on the station list of that day
      (133 041 lines, the same file as on 17 December) and the airport list
      of that day (86 585 rows; it changes daily). The times were taken on
      a Linux laptop with other work running: your times differ, the
      counts do not.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      Miniforge: [Setup, steps 2–4](../setup.md#git-python).

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and its file { #start }

<!-- 0:00 · 10 min -->

Today's library is Python's standard library (`time`, `bisect`, `statistics`, `collections`): the environment holds Python alone.

1. Make the folder and go into it; then **File** > **Open Folder...** >
   `algorithms` > **Open**, and **View** > **Terminal**.

    ```text
    $ mkdir ~/algorithms
    $ cd ~/algorithms
    ```

2. Make `analysis` with Python alone, from conda-forge, and switch it on.
   `--yes` answers conda's questions: an older `analysis` is replaced.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 --yes
    ...
    $ conda activate analysis
    $ python --version
    Python 3.14.11
    ```

3. Write the environment into a file; delete its last line, `prefix: ...`,
   and save.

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

4. Make an empty file `AI_USE.md`: the log of what a chat tool did for you
   and how you checked it, one entry of four lines per result, which
   begin `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

5. The last step of today runs in your project's own environment. If
   `conda env list` does not show `project` ([Seminar 11, section
   9](seminar_11.md#project-env) makes it), start this line now, in a second
   terminal, in the project's folder; it runs during Part 2.

    ```text
    $ conda env create -f environment.yml -n project --yes
    ```

### 2. The station list, fetched and read { #stations }

<!-- 0:10 · 5 min -->

A module that fetches the file once and gives every script the lines and the ids: an id is the first 11 characters of a line.

```python title="stations.py"
# stations.py: GHCN-Daily's station list, fetched once, read into lines and ids
import os
import urllib.request

URL = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt"
if not os.path.exists("ghcnd-stations.txt"):
    urllib.request.urlretrieve(URL, "ghcnd-stations.txt")

lines = open("ghcnd-stations.txt").read().splitlines()
ids = [line[:11] for line in lines]
```

```python title="count.py"
import stations

print(len(stations.ids))
print(stations.lines[41655])
```

```text
$ python count.py
133041
LH000026730  54.6331   25.1000  156.0    VILNIUS                        GSN     26730
```

**Check:** the number of lines (133 041 on 21 December 2026; the file grows: write down today's), and Vilnius on line 41 656, which Python numbers 41 655.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five examples; the room watches or types along. Each
script sits beside `stations.py` and starts with `import stations`.

### 3. A scan and its time { #scan }

<!-- 0:15 · 8 min -->

A loop with a counter and a clock: `time.perf_counter()` read before and after.

```python title="scan.py"
import time
import stations

ids = stations.ids
wanted = "LH000026730"

start = time.perf_counter()
steps = 0
for station in ids:
    steps = steps + 1
    if station == wanted:
        break
print("loop: ", steps, "steps", round((time.perf_counter() - start) * 1000, 3), "ms")

start = time.perf_counter()
place = ids.index(wanted)
print("index:", place + 1, "     ", round((time.perf_counter() - start) * 1000, 3), "ms")
print("in:   ", wanted in ids, "LH000026731" in ids)
```

```text
$ python scan.py
loop:  41656 steps 2.373 ms
index: 41656       0.752 ms
in:    True False
```

**Notice:** `index` and `in` are the same scan, written shorter, and faster because they run inside Python's compiled code; `in` for an id that is not there reads all 133 041.

**Ask the room:** which id costs a scan the most?

??? note "Answer"
    An id that is not in the list: every one of the 133 041 is read. Of
    the ids that are there, the last, `ZI000067991`.

### 4. Halving with `bisect`, and the order it trusts { #bisect }

<!-- 0:23 · 10 min -->

`bisect.bisect_left(lst, x)` halves a sorted list and gives the place where `x` is or would go; it does not check that the list is sorted.

```python title="halving.py"
import bisect
import time
import stations

ids = list(stations.ids)
print("sorted?", ids == sorted(ids))

breaks = 0
for place in range(1, len(ids)):
    if ids[place] < ids[place - 1]:
        breaks = breaks + 1
print("places out of order:", breaks)


def missed(lst):
    count = 0
    for station in stations.ids:
        place = bisect.bisect_left(lst, station)
        if place == len(lst) or lst[place] != station:
            count = count + 1
    return count


print("not found, the file as it comes:", missed(ids))
ids.sort()
print("not found, after sorting:", missed(ids))

start = time.perf_counter()
place = bisect.bisect_left(ids, "LH000026730")
print(place + 1, ids[place], round((time.perf_counter() - start) * 1e6, 1), "µs")
```

```text
$ python halving.py
sorted? False
places out of order: 8
not found, the file as it comes: 1321
not found, after sorting: 0
41656 LH000026730 2.8 µs
```

The lecture's loop stops when it reads the wanted id; `bisect_left` always
halves to the end. On a list that is out of order the two land on
different ids, so they miss different numbers: 1192 in the lecture, 1321
here.

**Notice:** no error, only wrong answers: 1321 ids that are in the file are reported as not there.

**Ask the room:** how would you have noticed without the second run?

??? note "Answer"
    Only by a check: `ids == sorted(ids)` once, or the same search by a
    second method (a scan, a set) on a sample. Halving itself cannot tell.

### 5. Sorting by a column: the two ends, the median, a percentile { #sort }

<!-- 0:33 · 12 min -->

A list of tuples sorts by the first value, then the second; the elevation is characters 32–37 of a line, the name 42–71.

```python title="ends.py"
import statistics
import stations

rows = []
for line in stations.lines:
    rows.append((float(line[31:37]), line[41:71].strip(), float(line[12:20]), float(line[21:30])))
rows.sort()
print(rows[:3])

real = [row for row in rows if row[0] != -999.9]
print("marks:", len(rows) - len(real), "real:", len(real))
print("lowest: ", real[0])
print("highest:", real[-1])

values = [row[0] for row in real]
n = len(values)
print("median:", (values[n // 2 - 1] + values[n // 2]) / 2, statistics.median(values))
quarter = n // 4                       # 0.25 × n places: a whole number here
print("25th percentile:", (values[quarter - 1] + values[quarter]) / 2)
print("mean without the marks:", round(sum(values) / n, 1))
everything = [row[0] for row in rows]
print("mean with the marks:   ", round(sum(everything) / len(everything), 1))
```

```text
$ python ends.py
[(-999.9, 'ABBOTSFORD', 49.0167, -122.3333), (-999.9, 'ABBOTSLEA', -31.0667, 150.05), (-999.9, 'ABBOTTS', -26.4, 118.4)]
marks: 4737 real: 128304
lowest:  (-350.0, 'GHOR SAFI', 31.033, 35.467)
highest: (5033.0, 'KAZBEK MOUNTAIN', 42.7, 44.517)
median: 269.4 269.4
25th percentile: 106.4
mean without the marks: 496.2
mean with the marks:    443.0
```

The lecture's selection sort, typed, against Python's `sorted` on the same
elevations. For each place `start`, the inner loop scans the places after it
for the smallest value; `x, y = y, x` swaps two values (step by step: the
slide "Selection Sort in Python", under "For the Curious" in the lecture):

```python title="sort_time.py"
import random
import time
import stations

elevations = [float(line[31:37]) for line in stations.lines]


def selection_sort(values):
    for start in range(len(values) - 1):
        smallest = start
        for later in range(start + 1, len(values)):
            if values[later] < values[smallest]:
                smallest = later
        values[start], values[smallest] = values[smallest], values[start]


for n in [1000, 2000, 4000]:
    sample = random.Random(2027).sample(elevations, n)
    start = time.perf_counter()
    selection_sort(list(sample))
    mine = time.perf_counter() - start
    start = time.perf_counter()
    sorted(sample)
    theirs = time.perf_counter() - start
    print(n, round(mine, 3), "s  sorted:", round(theirs, 5), "s")
```

```text
$ python sort_time.py
1000 0.008 s  sorted: 8e-05 s
2000 0.034 s  sorted: 0.00019 s
4000 0.137 s  sorted: 0.00037 s
```

**Notice:** the mark `-999.9` comes first, 4737 times. The hand-written sort takes about four times as long for twice the values; `sorted` barely moves. The largest value, 5033.0 m at 42.7 N, 44.517 E, is the summit of Mount Kazbek, not a weather station: the station on the mountain stands at about 3650 m.

**Ask the room:** from your own time for 4000 values: how long would the hand-written sort take for all 133 041?

??? note "Answer"
    (133 041 ÷ 4000)² = 1106 times your time for 4000. Here 1106 × 0.137 s
    = 152 s, two and a half minutes; the lecture, from 0.14 s on its
    laptop: 155 s. `sorted` takes about 0.02 s.

### 6. A dict keyed by id, and a tally { #dict }

<!-- 0:45 · 10 min -->

A dict built in one line, `{key: value for ...}`; a tally by hand, then by `collections.Counter`, which counts as pandas' `value_counts()` does.

```python title="tally.py"
import collections
import time
import stations

station = {line[:11]: line for line in stations.lines}
print(station["LH000026730"])

counts = {}
for line in stations.lines:
    code = line[:2]
    if code not in counts:
        counts[code] = 0
    counts[code] = counts[code] + 1
print(len(counts), "codes; LH:", counts["LH"])
print(sum(1 for count in counts.values() if count == 1), "codes with one station")
print(collections.Counter(line[:2] for line in stations.lines).most_common(5))

keys = stations.ids[::1331][:100]       # 100 ids, spread over the file
start = time.perf_counter()
for repeat in range(1000):
    for key in keys:
        station[key]
print("100 000 dict lookups:", round(time.perf_counter() - start, 4), "s")
start = time.perf_counter()
for key in keys:
    stations.ids.index(key)
print("100 list lookups:    ", round(time.perf_counter() - start, 4), "s")
```

```text
$ python tally.py
LH000026730  54.6331   25.1000  156.0    VILNIUS                        GSN     26730
218 codes; LH: 22
40 codes with one station
[('US', 78570), ('AS', 17088), ('CA', 9906), ('BR', 5989), ('MX', 5249)]
100 000 dict lookups: 0.0058 s
100 list lookups:     0.0507 s
```

**Notice:** the codes are FIPS, not ISO: `AS` is Australia, `LH` Lithuania. The code is the file's label, not a border: one of the 22 `LH` lines, SOVETSK, lies in Kaliningrad, Russia.

**Ask the room:** 1000 times more lookups in the dict than in the list, and still eight times faster: why?

??? note "Answer"
    A dict computes the bucket from the key: about one comparison a
    lookup. `index` scans on average half of the 133 041 ids.

### 7. The machine check, live { #machine }

<!-- 0:55 · 12 min -->

The lecture's prompt, run now and checked. First the 2000 ids: 1000 drawn from the list, 1000 more with their last character changed, shuffled.

```python title="make2000.py"
import random
import stations

rng = random.Random(2027)
kept = rng.sample(stations.ids, 1000)
changed = [s[:-1] + {"9": "0", "Z": "A", "z": "a"}.get(s[-1], chr(ord(s[-1]) + 1))
           for s in rng.sample(stations.ids, 1000)]
wanted = kept + changed
rng.shuffle(wanted)
open("ids2000.txt", "w").write("\n".join(wanted) + "\n")
print(len(wanted), "ids,", len(set(wanted)), "different")
```

```text
$ python make2000.py
2000 ids, 1994 different
```

Give a chat tool `ids2000.txt` and `ghcnd-stations.txt` with the prompt
"Find which of these 2000 station ids are in GHCN's station list.", save
its script as `machine.py` and run it here. Then the same search two ways:

```python title="two_ways.py"
import time
import stations

wanted = open("ids2000.txt").read().split()

start = time.perf_counter()
found = [s for s in wanted if s in stations.ids]          # in on a list: a scan
print("list:", len(found), round(time.perf_counter() - start, 3), "s")

start = time.perf_counter()
known = set(stations.ids)
found = [s for s in wanted if s in known]                 # in on a set: one bucket
print("set: ", len(found), round(time.perf_counter() - start, 4), "s")
```

```text
$ python two_ways.py
list: 1403 0.976 s
set:  1403 0.0069 s
```

On 21 December 2026 three new sessions of Claude, told to answer as a chat
assistant that runs Python ([how the runs were made](../checks.md#runs)),
all built a set of the station ids first; two answered 1403, one led with
1397, the number of different ids (six ids stand twice among the 2000).

**Notice:** what the machine chose, a list or a set, and whether it said why; and which of the two counts it led with.

**Ask the room:** what would 2 million ids against this list cost each way?

??? note "Answer"
    A list: up to 2 000 000 × 133 041 ≈ 2.7 × 10¹¹ comparisons, about
    16 minutes at the rate above (1000 times the 2000 ids). A set: about
    2 000 000 lookups, about 0.1 s, plus 0.005 s to build it.

### 8. Library card { #card }

| Call | What it does |
|--|--|
| `time.perf_counter()` | a clock in seconds; read it before and after |
| `ids.index(x)` | the place of `x` in the list: a scan |
| `x in ids` | `True` or `False`: a scan on a list, one bucket on a set or dict |
| `sorted(rows)`, `rows.sort()` | a new sorted list; the list sorted in place |
| `bisect.bisect_left(lst, x)` | halving: the place where `x` is or would go in a sorted list |
| `statistics.median(values)` | the middle of the sorted values |
| `{line[:11]: line for line in lines}` | a dict built in one line |
| `station["LH000026730"]` | a value found by its key |
| `set(ids)` | the ids as a set: keys only, each once |
| `collections.Counter(keys).most_common(5)` | a tally, its five largest counts |
| `urllib.request.urlretrieve(url, name)` | a file saved from an address |
| `csv.DictReader(open(path))` | the rows of a CSV file as dicts, keyed by the header |

---

## Part 3 · The problem { #part-3 }

### 9. Which two airports of Germany are nearest to each other? { #problem }

<!-- 1:07 · 35 min -->

The file: OurAirports' `airports.csv`, one row per airport, heliport or
airfield of the world, 86 585 rows and 19 columns on 21 December 2026, at
`https://davidmegginson.github.io/ourairports-data/airports.csv` (public
domain; source in "Before the session"). The columns used:
`iso_country` (an ISO code: Germany is `DE`), `type`, `name`,
`latitude_deg`, `longitude_deg`. Work in pairs, in `analysis`; any tools,
an LLM too.

```text
$ curl -O https://davidmegginson.github.io/ourairports-data/airports.csv
```

The distance between two points, typed from the page (it is not the lesson):

```python title="geo.py"
# geo.py: the distance in km between two points given in degrees
import math


def distance_km(lat1, lon1, lat2, lon2):
    # the haversine formula: the distance along the Earth's surface, radius 6371 km
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))
```

1. **Predict** (5 min). Germany has 1435 rows. Before any code: how many
   distances for all pairs, and how many seconds, from the rate of
   `rate.py`? Write both into `AI_USE.md`, after `Predicted:`.

    ```python title="rate.py"
    import time
    from geo import distance_km

    start = time.perf_counter()
    for repeat in range(100000):
        distance_km(51.0, 10.0, 51.1, 10.2)
    seconds = time.perf_counter() - start
    print(round(seconds, 3), "s for 100 000 distances:", round(100000 / seconds), "a second")
    ```

    ```text
    $ python rate.py
    0.034 s for 100 000 distances: 2957745 a second
    ```

2. **Solve** (18 min). The nearest pair, with the count of distances
   printed beside the answer. All pairs first.
3. **Check the machine's work** (7 min).
    - **Verify**, the result against its specification:
        - The count of distances against the prediction.
        - The same code on Lithuania's 77 rows (`LT`; this file uses ISO
          codes, the station list FIPS) against a search by eye: 2926
          distances, the nearest 0.92 km apart.
        - Whether it imported a package that is not in `analysis`.
    - **Validate**, the specification against the question:
      which rows it counted. The column `type` holds heliports and closed
      airfields too. Count again with airports only (`small_airport`,
      `medium_airport`, `large_airport`).

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (5 min). The script, `environment.yml`, `AI_USE.md`, and one
   result line: the pair, the distance, the rows counted and why, the
   number of distances and the seconds, and what all 86 585 rows would
   cost (86 585 × 86 584 ÷ 2 = 3.75 × 10⁹ distances).

??? tip "Hint 1"
    The pairs loop of selection sort: for each row, every row after it.
    `range(first + 1, len(rows))` gives each pair once.

??? tip "Hint 2"
    Sort the rows by latitude and compare a row only with the rows less
    than 0.1° of latitude further on (one degree is 111 km): the nearest
    pair is far closer than 11 km. `break` leaves the inner loop.

??? note "One solution"
    All pairs:

    ```python title="nearest.py"
    import csv
    import time
    from geo import distance_km


    def nearest(rows):
        best, pair, count = None, None, 0
        for first in range(len(rows)):
            for second in range(first + 1, len(rows)):
                a, b = rows[first], rows[second]
                d = distance_km(float(a["latitude_deg"]), float(a["longitude_deg"]),
                                float(b["latitude_deg"]), float(b["longitude_deg"]))
                count = count + 1
                if best is None or d < best:
                    best, pair = d, (a["name"], b["name"])
        return best, pair, count


    rows = list(csv.DictReader(open("airports.csv", encoding="utf-8")))
    print(len(rows), "rows")
    for country in ["LT", "DE"]:
        chosen = [row for row in rows if row["iso_country"] == country]
        start = time.perf_counter()
        best, pair, count = nearest(chosen)
        print(country, len(chosen), "rows,", count, "distances,", round(time.perf_counter() - start, 2), "s")
        print("  ", pair, round(best, 3), "km")
    kinds = ["small_airport", "medium_airport", "large_airport"]
    airports = [row for row in rows if row["iso_country"] == "DE" and row["type"] in kinds]
    best, pair, count = nearest(airports)
    print("DE airports only:", len(airports), "rows,", count, "distances;", pair, round(best, 2), "km")
    ```

    ```text
    $ python nearest.py
    86585 rows
    LT 77 rows, 2926 distances, 0.0 s
       ('Paluknys Heli Base', 'Paluknys Airfield') 0.924 km
    DE 1435 rows, 1028895 distances, 0.71 s
       ('Frankfurt am Main Accident Hospital Roof Helipad (CHX2)', 'Frankfurt am Main Accident Hospital Roof Helipad') 0.081 km
    DE airports only: 841 rows, 353220 distances; ('Teck Glider Field', 'Nabern-Teck Airfield') 0.5 km
    ```

    Sorted by latitude, compared within 0.1°:

    ```python title="band.py"
    import csv
    from geo import distance_km

    rows = [row for row in csv.DictReader(open("airports.csv", encoding="utf-8"))
            if row["iso_country"] == "DE"]
    points = sorted((float(row["latitude_deg"]), float(row["longitude_deg"]), row["name"]) for row in rows)
    best, pair, count = None, None, 0
    for first in range(len(points)):
        for second in range(first + 1, len(points)):
            if points[second][0] - points[first][0] > 0.1:     # 0.1° of latitude: 11 km
                break
            d = distance_km(points[first][0], points[first][1], points[second][0], points[second][1])
            count = count + 1
            if best is None or d < best:
                best, pair = d, (points[first][2], points[second][2])
    print(len(points), "rows,", count, "distances;", pair, round(best, 3), "km")
    ```

    ```text
    $ python band.py
    1435 rows, 33125 distances; ('Frankfurt am Main Accident Hospital Roof Helipad (CHX2)', 'Frankfurt am Main Accident Hospital Roof Helipad') 0.081 km
    ```

    All 1435 rows: two entries of one hospital helipad in Frankfurt, 81 m
    apart, one place under two names. Airports only: Teck Glider Field and
    Nabern-Teck Airfield, 0.50 km. The latitude band finds the same pair
    from 33 125 distances instead of 1 028 895.

    The check log in `AI_USE.md`:

    ```text
    - Tool: (its name, what it was given, the date).
    - Predicted: 1435 × 1434 ÷ 2 = 1 028 895 distances, about 0.35 s at 3 million a second.
    - Verified: the script counted 1 028 895; Lithuania 2926 and 0.92 km, as by eye. Answer 81 m, all rows.
    - Validated: the 81 m are two rows of one helipad; airports only: 0.50 km, 353 220 distances.
    ```

**With your own project data:** the slowest step of your analysis, in the project's own environment: [section 13](#slowest).

---

## Part 4 · Show and discuss { #part-4 }

### 10. Three questions about the pairs' answers { #discuss }

<!-- 1:42 · 10 min -->

Two or three pairs show their pair, their count and their check log.

**Ask the room:** which rows did you count, and did the machine ask?

??? note "Answer"
    All 1435 rows give a helipad entered twice, 81 m apart; airports only
    give 0.50 km. Both answers are right for their rows; the question did
    not say which.

**Ask the room:** whose count of distances is below 1 028 895, and is the answer the same?

??? note "Answer"
    A count below all pairs means a shortcut: a latitude band (33 125) or
    rows left out. The band gives the same pair; rows left out may not.

**Ask the room:** what in `airports.csv` is not known?

??? note "Answer"
    The elevation, in feet, is empty on 15 094 rows. Two rows of one
    place show that a row is not always one airport.

Count the steps before running a program: all pairs of N rows are N (N − 1) ÷ 2.

---

### 11. Your project: a test with a known answer, and its versions { #project }

<!-- 1:52 · 8 min -->

A test compares one number of the analysis with the same number found another way, by hand or by another program.

1. In the project's folder, `conda activate project`. No `rebuild.sh` there
   yet: write one whose lines run the scripts you have ([Seminar 11,
   section 11](seminar_11.md#project)).

2. A script `test_known.py` with one number of your data that you know
   without your program. This one is for Michelson's `morley.csv`; put your
   file, your column and your two numbers in.

    ```python title="test_known.py"
    import pandas as pd

    t = pd.read_csv("data/raw/morley.csv")
    # wc -l: 101 lines, one of them the header
    assert len(t) == 100, len(t)
    mean = t["Speed"].head(5).mean()
    by_hand = (850 + 740 + 900 + 1070 + 930) / 5
    assert abs(mean - by_hand) <= 1e-9, mean
    print("2 tests passed")
    ```

    The count is compared exactly, the mean within a tolerance, as in
    Lecture 11: 4.19 ÷ 4 came out as 1.0474999999999999.

3. Make `python test_known.py` the last line of `rebuild.sh` and run it.
   `ModuleNotFoundError: No module named 'pandas'`: add `- pandas=3.1` to
   `environment.yml`, then `conda env update -n project -f environment.yml`.
   Then type a wrong number into the test and run again: the run stops
   with an `AssertionError` that shows the value found. Put the number back.

    ```text
    $ bash rebuild.sh
    ...
    2 tests passed
    ```

4. Read the exact versions of the packages you import, write them into
   `environment.yml` (`- pandas=3.1.2`), and commit the test, `rebuild.sh`
   and that file.

    ```text
    $ conda list "^(python|numpy|pandas|matplotlib-base|scipy)$"
    ...
    matplotlib-base            3.11.2           py314h9124352_2     conda-forge
    numpy                      2.5.5            py314hd3a7d6b_1     conda-forge
    pandas                     3.1.2            np2py314h9e1d7c2_1  conda-forge
    python                     3.14.11          heae1dce_100_cp314  conda-forge
    scipy                      1.18.1           py314hd3a7d6b_5     conda-forge
    ```

---

## Optional, if the room is fast { #optional }

### 12. The nearest pair of weather stations in Finland { #finland }

```python title="finland.py"
import stations
from geo import distance_km

points = sorted((float(line[12:20]), float(line[21:30]), line[:11], line[41:71].strip())
                for line in stations.lines if line.startswith("FI"))
best, pair, count = None, None, 0
for first in range(len(points)):
    for second in range(first + 1, len(points)):
        a, b = points[first], points[second]
        d = distance_km(a[0], a[1], b[0], b[1])
        count = count + 1
        if best is None or d < best:
            best, pair = d, (a[2], a[3], b[2], b[3])
print(len(points), "stations,", count, "distances;", round(best * 1000), "m")
print(pair)
```

```text
$ python finland.py
922 stations, 424581 distances; 24 m
('FIE00144961', 'LIPERI LENTOASEMA VERTAILUMITT', 'FIE00144877', 'LIPERI JOENSUUN LENTOASEMA')
```

922 stations, 424 581 distances: two ids 24 m apart at one airfield. With
the latitude band of Hint 2: 11 909 distances, the same pair. In the
Netherlands one pair is 0 km apart: one place under two ids.

### 13. Your project: the slowest step { #slowest }

In the project's folder, with `project` switched on, time each step of the
analysis that the one command runs (the rows read, the table cleaned, the
fit, the figures, the tests) with `time.perf_counter`, once on all rows and
once on half of them. One line of the README names the slowest step, its two
times and how its cost grows with the number of rows: twice the rows take about twice as long for N, a little
more than twice for N log₂ N, about four times for N².

---

## Aims practised

- ⚙️ **Automation:** a search, a sort and a tally written once, run on 133 041 lines in a second.
- 📁 **Data and files:** a file read at both ends of its sort: the mark `-999.9`, a summit in place of a station, an id out of order.
- ♻️ **Reproducibility:** a second method run beside the first, and the counts written down before the times.
