# Seminar 7 · pandas

**Paired lecture:** 07 Describing Data and Probability · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** Was the ozone over New York in the summer of 1973 higher on hot days, and what do 37 empty cells do to the answer?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 6 (the tables of counts and *r*); Part 3 keeps its 50 minutes.

??? info "Before the session"
    - **Room:** VS Code and Miniforge on every laptop (the
      [Setup](../setup.md) page, steps 1–4); internet for conda and for the
      two tables. Each pair
      needs one chat tool for section 3 and Part 3, the one they use.
    - **No file is handed out.** The scripts read two public tables:
        - Palmer penguins, `penguins.csv` (15 241 bytes, 344 rows, 8
          columns),
          `https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv`:
          Kristen Gorman and the Palmer Station Long Term Ecological
          Research programme, packaged by Horst, Hill and Gorman
          (`palmerpenguins`, doi:10.5281/zenodo.3960218); CC0.
        - New York air quality, May to September 1973, R's `airquality`
          via Rdatasets, `airquality.csv` (3315 bytes, 153 rows, 7
          columns),
          `https://vincentarelbundock.github.io/Rdatasets/csv/datasets/airquality.csv`.
          R's documentation: "The data were obtained from the New York
          State Department of Conservation (ozone data) and the National
          Weather Service (meteorological data)." No licence is stated for
          the data; Rdatasets: "My understanding is that these datasets
          are free to re-distribute."
    - **The numbers** on this page were printed on 21 December 2026 with
      Python 3.14.10 and pandas 3.1.1 from conda-forge, on the two files of
      that day (`penguins.csv`: SHA-256 `f204db2c…7a93`, the same file as on
      17 December).
    - **Part 3's script** was written by Claude, told to answer as a chat
      assistant that runs Python, asked the question of Part 3 on 21
      December 2026 ([how the runs were made](../checks.md#runs)); six
      mistakes were then planted in it by hand.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      Miniforge: [Setup, steps 2–4](../setup.md#git-python).

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the environment `analysis` and its file { #start }

<!-- 0:00 · 12 min -->

Today's library is pandas: tables of rows and named columns, read from a file in one line.

1. Make the folder and go into it; then **File** > **Open Folder...** >
   `seminar-07` > **Open**, and **View** > **Terminal**.

    ```text
    $ mkdir ~/seminar-07
    $ cd ~/seminar-07
    ```

2. Make `analysis` with Python, Matplotlib and pandas, from conda-forge,
   and switch it on. `--yes` answers conda's questions: an older
   `analysis` is replaced.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 matplotlib pandas --yes
    ...
    $ conda activate analysis
    $ python -c "import pandas; print(pandas.__version__)"
    3.1.1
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
      - matplotlib
      - pandas
    ```

4. Make an empty file `AI_USE.md`: the log of what a chat tool did for you
   and how you checked it, one entry of four lines per result, which
   begin `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

**Check:** `python -c "import pandas; print(pandas.__version__)"` prints a version (3.1.1 or later).

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five examples; the room watches or types along. Every
script sits in `seminar-07` and reads `penguins.csv`, which the first one
saves.

### 2. The table read from its address, and the NA of each column { #read }

<!-- 0:12 · 8 min -->

`read_csv` reads a CSV file into a table, a `DataFrame`; `isna` marks every missing cell.

```python title="read.py"
import os
import urllib.request
import pandas as pd

URL = ("https://raw.githubusercontent.com/allisonhorst/"
       "palmerpenguins/main/inst/extdata/penguins.csv")
if not os.path.exists("penguins.csv"):
    urllib.request.urlretrieve(URL, "penguins.csv")

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)
df = pd.read_csv("penguins.csv")
print(df.shape)
print(df.dtypes)
print(df.head())
print(df.isna().sum())
```

```text
$ python read.py
(344, 8)
species                  str
island                   str
bill_length_mm       float64
bill_depth_mm        float64
flipper_length_mm    float64
body_mass_g          float64
sex                      str
year                   int64
dtype: object
  species     island  bill_length_mm  bill_depth_mm  flipper_length_mm  body_mass_g     sex  year
0  Adelie  Torgersen            39.1           18.7              181.0       3750.0    male  2007
1  Adelie  Torgersen            39.5           17.4              186.0       3800.0  female  2007
2  Adelie  Torgersen            40.3           18.0              195.0       3250.0  female  2007
3  Adelie  Torgersen             NaN            NaN                NaN          NaN     NaN  2007
4  Adelie  Torgersen            36.7           19.3              193.0       3450.0  female  2007
species               0
island                0
bill_length_mm        2
bill_depth_mm         2
flipper_length_mm     2
body_mass_g           2
sex                  11
year                  0
dtype: int64
```

**Notice:** the file writes `NA`; `read_csv` turned it into a missing value, `NaN`, without being told, and the columns with an `NA` became numbers (`float64`) all the same. pandas counts the rows from 0: row 4 of the file is `3`.

**Ask the room:** a file that wrote `-999` for a missing mass: what would `read_csv` do with it?

??? note "Answer"
    Read it as the number −999, a mass like any other, and every mean
    would take it in. `pd.read_csv("file.csv", na_values=["-999"])` names
    the mark, and the cell becomes `NaN`.

### 3. The mean bill length, from a chat tool and from the page { #machine }

<!-- 0:20 · 9 min -->

The lecture's machine check, run live: the same question, then the counts that say which mean it is.

Give a chat tool `penguins.csv` with the prompt "What is the mean bill
length?", then with the specification: "The file penguins.csv has 344
rows; a missing value is written NA. Take the column bill_length_mm
(millimetres). Give its mean over the rows where it is not NA, to two
decimals, the number of rows used and the number left out, and show the
code." Then:

```python title="mean.py"
import pandas as pd

df = pd.read_csv("penguins.csv")
bill = df["bill_length_mm"]
print(bill.agg(["count", "mean", "std"]))
print("NA set to 0:", bill.fillna(0).mean())
print(df.dropna(subset=["bill_length_mm"]).shape)
print(df.dropna().shape)
print("complete rows:", df.dropna()["bill_length_mm"].mean())
```

```text
$ python mean.py
count    342.000000
mean      43.921930
std        5.459584
Name: bill_length_mm, dtype: float64
NA set to 0: 43.66656976744186
(342, 8)
(333, 8)
complete rows: 43.9927927927928
```

On 21 December 2026 three new sessions of Claude, told to answer as a chat
assistant that runs Python ([how the runs were made](../checks.md#runs)),
answered the short prompt with 43.92 mm, and each said that 2 rows are
`NA` and the mean is over 342; the specification gave the same, with a
script.

**Notice:** three counts, three means: 342 → 43.92, 344 → 43.67, 333 → 43.99 mm. `.mean()` skips a missing value without a word; `dropna()` without `subset=` drops every row with any `NA`, and 9 measured bills with them. `std` divides by N − 1.

**Ask the room:** which of the answers do you trust, and what would you check first?

??? note "Answer"
    The one that states its count. Check the count first: 344 − 2 = 342,
    and 15 021.3 ÷ 342 = 43.92. A mean of 43.99 comes from 333 rows: the
    script dropped the birds without a sex as well.

### 4. Five checks, each a line with a count { #checks }

<!-- 0:29 · 7 min -->

Each rule of the lecture's five checks is one line of pandas, and each prints a count.

```python title="checks.py"
import pandas as pd

df = pd.read_csv("penguins.csv")
print("rows twice:", df.duplicated().sum())
print(df["species"].value_counts())
print(df["year"].value_counts().sort_index())
mass = df["body_mass_g"].dropna()
print("masses outside 2000-7000 g:", (~mass.between(2000, 7000)).sum())
print(df.describe().round(1))
```

```text
$ python checks.py
rows twice: 0
species
Adelie       152
Gentoo       124
Chinstrap     68
Name: count, dtype: int64
year
2007    110
2008    114
2009    120
Name: count, dtype: int64
masses outside 2000-7000 g: 0
       bill_length_mm  bill_depth_mm  flipper_length_mm  body_mass_g    year
count           342.0          342.0              342.0        342.0   344.0
mean             43.9           17.2              200.9       4201.8  2008.0
std               5.5            2.0               14.1        802.0     0.8
min              32.1           13.1              172.0       2700.0  2007.0
25%              39.2           15.6              190.0       3550.0  2007.0
50%              44.4           17.3              197.0       4050.0  2008.0
75%              48.5           18.7              213.0       4750.0  2009.0
max              59.6           21.5              231.0       6300.0  2009.0
```

**Notice:** a zero is a result: it is written down with its rule. `describe` gives each column's count first: 342 measurements, 344 years.

**Ask the room:** `between(2000, 7000)` passes every mass. Was the rule made from the data?

??? note "Answer"
    It must not be: the limits come from what an adult penguin can
    weigh, written before the count. A rule made from the smallest and
    largest values found (2700 and 6300 g) passes every file by
    construction.

### 5. A summary table by species { #groups }

<!-- 0:36 · 8 min -->

`groupby` splits the rows by a column and computes the same numbers for each group.

```python title="groups.py"
import pandas as pd

df = pd.read_csv("penguins.csv")
flipper = df.groupby("species")["flipper_length_mm"]
print(flipper.agg(["count", "mean", "std", "median"]).round(1))
print(df["body_mass_g"].quantile([0.25, 0.5, 0.75]))
```

```text
$ python groups.py
           count   mean  std  median
species                             
Adelie       151  190.0  6.5   190.0
Chinstrap     68  195.8  7.1   196.0
Gentoo       123  217.2  6.5   216.0
0.25    3550.0
0.50    4050.0
0.75    4750.0
Name: body_mass_g, dtype: float64
```

**Notice:** all 342 flippers: mean 200.9 mm, s = 14.1 mm; each species alone has s of 6.5 to 7.1 mm. `quantile` interpolates between neighbours, where the lecture counts share × N places along the sorted values; here both rules give 3550, 4050 and 4750 g.

**Ask the room:** why is s of all birds twice the s of any one species?

??? note "Answer"
    The three species lie at different places: Adelie near 190 mm,
    Gentoo near 217 mm. Mixed together, the values lie far from their
    common mean, 200.9 mm, which lies between the groups.

### 6. Two columns together: a table of counts, and r { #tables }

<!-- 0:44 · 8 min -->

`crosstab` counts the rows for each pair of values of two columns; `normalize` turns the counts into conditional probabilities.

```python title="tables.py"
import pandas as pd

df = pd.read_csv("penguins.csv")
species, island = df["species"], df["island"]
print(pd.crosstab(species, island, margins=True, margins_name="all"))
print(pd.crosstab(species, island, normalize="columns").round(2))
print(pd.crosstab(species, island, normalize="index").round(2))
print("r, all birds:", round(df["bill_length_mm"].corr(df["bill_depth_mm"]), 2))
gentoo = df[df["species"] == "Gentoo"]
print("r, Gentoo:   ", round(gentoo["bill_length_mm"].corr(gentoo["bill_depth_mm"]), 2))
```

```text
$ python tables.py
island     Biscoe  Dream  Torgersen  all
species                                 
Adelie         44     56         52  152
Chinstrap       0     68          0   68
Gentoo        124      0          0  124
all           168    124         52  344
island     Biscoe  Dream  Torgersen
species                            
Adelie       0.26   0.45        1.0
Chinstrap    0.00   0.55        0.0
Gentoo       0.74   0.00        0.0
island     Biscoe  Dream  Torgersen
species                            
Adelie       0.29   0.37       0.34
Chinstrap    0.00   1.00       0.00
Gentoo       1.00   0.00       0.00
r, all birds: -0.24
r, Gentoo:    0.64
```

**Notice:** `normalize="columns"` divides by each island's count: P(Adelie | Dream) = 56 ÷ 124 = 0.45. `normalize="index"` divides by each species' count: P(Dream | Adelie) = 56 ÷ 152 = 0.37. Over all birds *r* = −0.24; within the Gentoo +0.64.

**Ask the room:** which of the two normalised tables answers "where do the Adelie live"?

??? note "Answer"
    The second, divided by rows: of 152 Adelie, 29% on Biscoe, 37% on
    Dream, 34% on Torgersen. The first answers "who lives on Dream".

### 7. Library card { #card }

<!-- 0:52 · 3 min -->

| Call | What it does |
|--|--|
| `pd.read_csv(path, na_values=["-999"])` | a table from a CSV file; `NA` and empty cells become `NaN`, and so does each mark in `na_values` |
| `df.shape`, `df.dtypes`, `df.head()` | rows and columns; each column's type; the first five rows |
| `df.isna().sum()` | the missing cells of each column |
| `df.dropna(subset=["col"])` | the rows where `col` has a value (without `subset`: the rows with no `NaN` at all) |
| `s.fillna(0)` | every missing value replaced by 0 |
| `s.agg(["count", "mean", "std"])` | several numbers of one column; `count` leaves `NaN` out, `std` divides by N − 1 |
| `s.value_counts()` | how many rows hold each value |
| `s.between(2000, 7000)` | `True` where the value lies in the range, ends included |
| `df.duplicated().sum()` | the rows equal to an earlier row |
| `df.describe()` | count, mean, std, min, quartiles and max of each numeric column |
| `df.groupby("col")["x"].agg([...])` | the same numbers for each group |
| `s.quantile([0.25, 0.5, 0.75])` | percentiles, interpolated between neighbours |
| `pd.crosstab(a, b, margins=True, normalize=...)` | a table of counts of two columns; shares by column or by row |
| `a.corr(b)` | *r* of two columns, rows with a `NaN` left out |
| `pd.set_option("display.width", 120)` | wider printed tables |

---

## Part 3 · The problem { #part-3 }

### 8. Was the ozone higher on hot days? { #problem }

<!-- 0:55 · 50 min -->

The table: daily air quality in New York, 1 May to 30 September 1973,
R's `airquality` via Rdatasets,
`https://vincentarelbundock.github.io/Rdatasets/csv/datasets/airquality.csv`
(source and licence in "Before the session"). 153 rows, 7 columns:
`rownames` (the row number, added by Rdatasets), `Ozone` (parts per
billion, ppb: the mean from 13:00 to 15:00 at Roosevelt Island), `Solar.R`
(sunlight), `Wind` (miles per hour), `Temp` (the day's highest, in degrees
Fahrenheit, at LaGuardia Airport), `Month`, `Day`. A missing value is an
empty cell. Work in pairs, in `analysis`; any tools, an LLM too.

The script below was written by Claude, told to answer as a chat assistant
that runs Python, asked
"Was the ozone over New York in the summer of 1973 higher on hot days?
Write me a short pandas script (about 25 lines) that answers it from
airquality.csv". Then **six mistakes were planted in it by hand**. Copy it
into `ozone_hot.py`.

```python title="ozone_hot.py"
import pandas as pd

URL = ("https://vincentarelbundock.github.io/"
       "Rdatasets/csv/datasets/airquality.csv")
df = pd.read_csv(URL)

print("rows:", len(df), "| missing Ozone:", df["Ozone"].isna().sum(),
      "| missing Temp:", df["Temp"].isna().sum())

d = df.fillna({"Ozone": 0})                  # keep every day
print("days used:", len(d))

# the summer's mean ozone per day
monthly = df.groupby("Month")["Ozone"].mean()
print("mean ozone per day:", round(monthly.mean(), 1), "ppb")

# hot = a day above 30 degrees
cut = 30
d["hot"] = d["Temp"] > cut
print(d.groupby("hot")["Ozone"].agg(["count", "mean", "median"]).round(1))

# how likely is high ozone (above 60 ppb) on a hot day?
high = d["Ozone"] > 60
print("P(high ozone | hot):", round((high & d["hot"]).sum() / high.sum(), 2))

r = df["Temp"].corr(df["Ozone"])
print("r:", round(r, 2), "so heat drives ozone")
```

```text
$ python ozone_hot.py
rows: 153 | missing Ozone: 37 | missing Temp: 0
days used: 153
mean ozone per day: 40.7 ppb
      count  mean  median
hot                      
True    153  31.9    21.0
P(high ozone | hot): 1.0
r: 0.7 so heat drives ozone
```

1. **Predict** (5 min). On paper, before any code: is the ozone higher or
   lower on hot days, and by what factor? How many of the 153 days have
   an ozone value? Write both into `AI_USE.md`, after
   `Predicted:`.
2. **Solve** (25 min). Find the six mistakes, with any tools; correct the
   script so that it prints the mean ozone on hot days and on the other
   days, each with its count of days, and the two conditional
   probabilities with their counts.
3. **Check the machine's work** (10 min). For each mistake: the check that
   exposes it and its number.
    - **Verify**, the result against its specification:
      a count (how many days went into each mean), five rows by hand
      (`df.head()`, the hot days among them), a unit (what 30 means in this
      column), each printed label against the line that computes it.
    - **Validate**, the specification against the question:
      which mean the question asks for, and what *r* alone can show.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (10 min). The corrected script, `environment.yml`,
   `AI_USE.md`, and one result line: the two means with their counts.

??? tip "Hint 1"
    The empty cells by month, May to September:
    `df["Ozone"].isna().groupby(df["Month"]).sum().tolist()` gives
    `[5, 21, 5, 5, 1]`. And the range of `Temp`: `df["Temp"].min()`,
    `.max()` give 56 and 97. In which unit is 56 a cold day?

??? tip "Hint 2"
    °F to °C: (°F − 32) × 5 ÷ 9; 80 °F = 26.7 °C, 30 °C = 86 °F. And the
    two conditionals in one table:

    ```python
    d = df.dropna(subset=["Ozone"])
    print(pd.crosstab(d["Ozone"] > 60, d["Temp"] >= 80, margins=True))
    ```

    ```text
    Temp   False  True  All
    Ozone                  
    False     58    27   85
    True       1    30   31
    All       59    57  116
    ```

    P(high | hot) is divided by a column total, P(hot | high) by a row
    total.

??? tip "Hint 3"
    *r* with `corr`: `df["Wind"].corr(df["Ozone"])`. What else goes with a
    hot day in New York in summer?

??? note "One solution"
    The six planted mistakes, each with the number that exposes it:

    | Planted mistake | Its number | The right number |
    |--|--|--|
    | the empty cells filled with 0 before the means (`fillna`) | mean ozone 31.9 ppb | 42.1 ppb from 116 days |
    | "a hot day is above 30" with `Temp` read as °C | 153 of 153 days hot (the coldest day is 56 °F) | 80 °F = 26.7 °C: 73 of 153 days |
    | N quoted as `len(df)`, "days used: 153" | 153 | 116 days with an ozone value |
    | the mean of the five monthly means given as the mean per day | 40.7 ppb | 42.1 ppb (June has 9 measured days of 30) |
    | P(hot \| high ozone) printed as P(high ozone \| hot) | 30 ÷ 31 = 0.97 (once the hot days are right) | 30 ÷ 57 = 0.53 |
    | "heat drives ozone" from *r* = 0.70 alone | – | sunlight and wind go with both: *r* of ozone with wind −0.60 |

    By kind: the first, second, third and fifth fail a verification (two
    counts, a unit, a label that its code does not compute); the fourth and
    the sixth fail a validation (which mean is meant, what *r* can show).

    What the machine wrote before the mistakes were planted, apart from
    them: it dropped the days without ozone and said so (116 days), and
    found the same 62.4 and 22.6 ppb; but it called a day hot when it was
    above the median of the days used (79 °F), a threshold chosen from the
    data after looking at them, and it reported Spearman's rank
    correlation, 0.77, as "r" (the lecture's *r* is 0.70). Its own answer
    named the confounding: "sunlight and stagnant air raise both".

    ```python title="ozone_hot.py, corrected"
    import pandas as pd

    URL = ("https://vincentarelbundock.github.io/"
           "Rdatasets/csv/datasets/airquality.csv")
    df = pd.read_csv(URL)

    print("rows:", len(df), "| missing Ozone:", df["Ozone"].isna().sum(),
          "| missing Temp:", df["Temp"].isna().sum())

    d = df.dropna(subset=["Ozone"]).copy()       # days with an ozone value
    print("days used:", len(d))
    print("mean ozone per day:", round(d["Ozone"].mean(), 1), "ppb")
    print(d["Month"].value_counts().sort_index().tolist())

    # hot = at least 80 degrees Fahrenheit (26.7 degrees Celsius)
    cut = 80
    df["hot"] = df["Temp"] >= cut
    d["hot"] = d["Temp"] >= cut
    print("hot days:", df["hot"].sum(), "of", len(df))
    print(d.groupby("hot")["Ozone"].agg(["count", "mean", "median"]).round(1))

    high = d["Ozone"] > 60
    print("P(high ozone | hot):", round((high & d["hot"]).sum() / d["hot"].sum(), 2))
    print("P(hot | high ozone):", round((high & d["hot"]).sum() / high.sum(), 2))
    print("r with Temp:", round(d["Temp"].corr(d["Ozone"]), 2),
          "| r with Wind:", round(d["Wind"].corr(d["Ozone"]), 2))
    ```

    ```text
    $ python ozone_hot.py
    rows: 153 | missing Ozone: 37 | missing Temp: 0
    days used: 116
    mean ozone per day: 42.1 ppb
    [26, 9, 26, 26, 29]
    hot days: 73 of 153
           count  mean  median
    hot                       
    False     59  22.6    20.0
    True      57  62.4    63.0
    P(high ozone | hot): 0.53
    P(hot | high ozone): 0.97
    r with Temp: 0.7 | r with Wind: -0.6
    ```

    The result line: 62.4 ppb on the 57 hot days with a value (at least
    80 °F), 22.6 ppb on the 59 others; medians 63 and 20 ppb. About 2.8
    times higher. That hot days have more ozone is what the table shows;
    that heat causes it, it does not: sunny, still days are hot as well.

    The check log in `AI_USE.md`:

    ```text
    - Tool: ozone_hot.py, written by Claude, told to answer as a chat assistant that runs Python, 21 December 2026; six mistakes planted by hand.
    - Predicted: higher on hot days, about twice; about 120 days with ozone.
    - Verified: d["Ozone"].notna().sum(), 116 days with ozone; the counts in the groupby table, 57 hot, 59 not. Answer 62.4 and 22.6 ppb.
    - Validated: the mean over days, 42.1 ppb, not over months, 40.7; r with wind -0.60, so heat is not shown to be the cause.
    ```

**With your own project data:** the five checks of section 4 on your own table, each with its count, and the mark your file uses for a missing value, named and counted.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' answers { #discuss }

<!-- 1:45 · 13 min -->

Two or three pairs show one mistake each and the check that found it.

**Ask the room:** June has 9 measured days of 30. What does leaving June's gaps out do to a summer mean?

??? note "Answer"
    The mean of all 116 measured days is 42.1 ppb, and June counts 9 times
    in it. The monthly means weighted by the days of each month give
    40.9 ppb; the plain mean of the five monthly means gives 40.7. Three
    answers, three rules for the gaps: the count says which one was used.

    ```text
           count  mean  days
    Month                   
    5         26  23.6    31
    6          9  29.4    30
    7         26  59.1    31
    8         26  60.0    31
    9         29  31.4    30
    ```

**Ask the room:** which mistake did the machine's own first version not make, and which did it make?

??? note "Answer"
    It dropped the empty cells and said so, and it read `Temp` as
    Fahrenheit. It chose "hot" as above the median, a threshold taken
    from the data, and it gave a rank correlation under the name *r*.

**Ask the room:** P(hot | high ozone) = 0.97 and P(high ozone | hot) = 0.53. Which one answers "on a hot day, should I expect high ozone"?

??? note "Answer"
    The second: it counts among the hot days. Almost every high-ozone day
    is hot, but only about half the hot days have high ozone.

A mean is reported with its count and its treatment of the empty cells.

---

## Optional, if the room is fast { #optional }

### 10. Your project: the five checks { #project }

In your own repository: the five checks of section 4 on your project's
table, each with its rule written first and its count after it, in the
README; the table's mark for a missing value named and counted. The script
that prints the counts stands in the project's folder and runs there, in
today's `analysis`.

Then one line, `- pandas`, under `dependencies:` in the project's
`environment.yml`, and a commit of the script, the README and that file. No
`environment.yml` there yet: `cp ~/seminar-07/environment.yml .` in the
project's folder.

---

## Aims practised

- ♻️ **Reproducibility:** a rule written before the count, and the count written down, zeros included.
- 📁 **Data and files:** a file's mark for a missing value read, named and counted before any mean.
- 🔧 **Tool-agnosticism:** a chat tool's script checked by counts and units that any tool can print.
