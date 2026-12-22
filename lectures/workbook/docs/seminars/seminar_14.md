# Seminar 14 · scikit-learn

**Paired lecture:** 14 Machine Learning: from a Threshold to a Language Model · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How well does an LLM find the daily maxima that NOAA flagged in the Vilnius record?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything is typed in VS Code: the scripts in the editor, the commands in
its terminal (zsh on macOS, Git Bash on Windows; the lines are the same in
both). A line that starts with `$` is typed without the `$`; every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 5 (rows seen and rows not seen); its calls are on the library card.

??? info "Before the session"
    - **Room:** Miniforge and VS Code with its Python extension on every
      laptop (the [Setup](../setup.md) page), internet for conda (Python,
      pandas and scikit-learn: about 150 MB, less when conda has them
      already) and for the data. Each pair needs one chat tool for section
      4 and Part 3, the one they use.
    - **No file is handed out.** The data come from public addresses:
        - the ATLAS Higgs machine-learning challenge 2014, CERN Open Data
          record 328,
          [doi:10.7483/OPENDATA.ATLAS.ZBP2.M5T8](https://doi.org/10.7483/OPENDATA.ATLAS.ZBP2.M5T8),
          CC0 1.0, one file `atlas-higgs-challenge-2014-v2.csv.gz`,
          65 630 848 bytes, downloaded once in section 1 (sections 2–6
          read it from the folder). The page is built on the whole file:
          the 100 000 test rows lie singly among rows 250 001 to 818 238,
          so no early stop of the download holds them. Time the download
          on the room's network the day before; on a slow network, one
          download per pair. If the record page does not answer on the
          day, the same file is served at
          `https://opendata.cern.ch/eos/opendata/atlas/higgs-challenge-2014/atlas-higgs-challenge-2014-v2.csv.gz`
          (the same server; a second host with the same checksum is still
          to be found);
        - the daily record of the Vilnius station since 1881,
          `LH000026730.csv` (6.1 MB, read by Part 3's script each time it
          runs): NOAA NCEI, GHCN-Daily, version 3.35 by its readme. No
          licence is named (a US government work; not CC0); NOAA asks for
          the citation Menne et al. 2012,
          [doi:10.7289/V5D21VHZ](https://doi.org/10.7289/V5D21VHZ), with
          the date of access; "In most cases, electronic downloads of the
          data are free."
    - **The numbers** on this page were printed on 22 December 2026 with
      Python 3.14.10, pandas 3.1.1, scikit-learn 1.9.1. Another version of
      scikit-learn may move the last digit of the trees' scores.
    - **Before section 4:** open one chat tool that runs code.
    - **Missing a tool?** VS Code: [Setup, step 1](../setup.md#vscode);
      `conda` (Miniforge): [Setup, steps 2–4](../setup.md#shell); the Python
      extension: [Setup, step 7](../setup.md#extensions).
    - **Keys** are written for Windows, macOS in brackets. Paths are shown
      for a Mac (`/Users/smilte/...`); Git Bash shows `/c/Users/smilte/...`.

---

## Part 1 · Set up { #part-1 }

### 1. A new folder, the file, the environment `analysis` and its list { #start }

<!-- 0:00 · 12 min -->

The download comes first, so that it runs while the environment is made.

1. In VS Code, **View** > **Terminal**. Make the folder and go into it.

    ```text
    $ mkdir ~/ml-seminar
    $ cd ~/ml-seminar
    $ pwd
    /Users/smilte/ml-seminar
    ```

2. **File** > **Open Folder...** > `ml-seminar` (in your home folder) >
   **Open**, then **View** > **Terminal**. The Explorer on the left is empty.

3. Start the download of the challenge file (65.6 MB). `-L` follows the
   record's redirect, `-O` keeps the file's own name.

    ```text
    $ curl -L -O https://opendata.cern.ch/record/328/files/atlas-higgs-challenge-2014-v2.csv.gz
    ```

4. In a second terminal (the **+** of the terminal panel), make `analysis`
   with Python and the packages of today, from conda-forge. `--yes`
   answers conda's questions: an older `analysis` on this laptop is
   replaced. A few minutes.

    ```text
    $ conda create -n analysis -c conda-forge python=3.14 pandas=3.1 scikit-learn=1.9 --yes
    ...
    #     $ conda activate analysis
    ```

    scikit-learn is today's library: classifiers, their scores and the
    four counts, all with the same calls `fit`, `predict` and `score`.
    `conda: command not found`: install Miniforge as on the
    [Setup page, steps 2–4](../setup.md#shell), then open a new terminal.

5. Switch it on, and ask scikit-learn for its version.

    ```text
    $ conda activate analysis
    $ python -c "import sklearn; print(sklearn.__version__)"
    1.9.1
    ```

6. Write the environment into a file. Click `environment.yml` in the
   Explorer, delete its last line, `prefix: ...` (a folder on this laptop),
   save (`Ctrl+S`, macOS `Cmd+S`). The packages may stand in another order.

    ```text
    $ conda env export --from-history > environment.yml
    ```

    ```yaml title="environment.yml"
    name: analysis
    channels:
      - conda-forge
    dependencies:
      - python=3.14
      - pandas=3.1
      - scikit-learn=1.9
    ```

7. Make an empty file `AI_USE.md` in the Explorer (right-click > **New
   File...**). It is the log of what a chat tool did for you and how you
   checked it, one entry of four lines per result, which begin
   `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

8. Tell VS Code which Python to use: `Ctrl+Shift+P` (macOS `Cmd+Shift+P`),
   `Python: Select Interpreter`, pick the entry with `envs/analysis` in its
   path. The Status Bar shows `analysis`.

9. When the download has finished, check the file: the same 64 digits as
   below, or the file is not the record's.

    ```text
    $ shasum -a 256 atlas-higgs-challenge-2014-v2.csv.gz
    f370a6c17b2c8f552fb4620385cf8667f9943a5b1afb3f7c6ead84510d04a8dc  atlas-higgs-challenge-2014-v2.csv.gz
    ```

**Check:** `(analysis)` at the start of the prompt, `1.9.1` (the last digit may be higher), the 64 digits above, and `environment.yml` and `AI_USE.md` in the Explorer.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs five complete scripts; the room watches or types along.
For each: in the Explorer, right-click > **New File...**, the name above the
code, paste, save, run it in the terminal. Each script reads the whole
file again (about 5 s).

The file has one row per simulated collision: 30 measured or derived
quantities (`DER_…`, `PRI_…`), `Weight`, `Label` (`s` signal, `b`
background) and `KaggleSet`, which the challenge used to split the rows:
`t` the 250 000 training rows, `b` the 100 000 test rows. `-999.0` stands
where a quantity cannot be computed for that collision.

### 2. A baseline and one neuron on 30 columns { #baseline }

<!-- 0:12 · 9 min -->

A classifier's accuracy means something only beside the accuracy of a rule that ignores the columns.

```python title="baseline.py"
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("atlas-higgs-challenge-2014-v2.csv.gz")
print(data.shape)
cols = [c for c in data.columns if c.startswith(("DER_", "PRI_"))]
train = data[data["KaggleSet"] == "t"]       # the training rows
test = data[data["KaggleSet"] == "b"]        # the test rows
y_train = train["Label"] == "s"              # True for signal
y_test = test["Label"] == "s"
print(len(cols), "columns;", len(train), "training rows,", len(test), "test rows")

base = DummyClassifier(strategy="most_frequent").fit(train[cols], y_train)
print("always background:", round(base.score(test[cols], y_test), 4))
neuron = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
neuron.fit(train[cols], y_train)
right = (neuron.predict(test[cols]) == y_test).sum()
print("one neuron, 30 columns:", round(neuron.score(test[cols], y_test), 4),
      "=", right, "rows right")
```

```text
$ python baseline.py
(818238, 35)
30 columns; 250000 training rows, 100000 test rows
always background: 0.6597
one neuron, 30 columns: 0.7506 = 75059 rows right
```

`DummyClassifier(strategy="most_frequent")` always answers the most
frequent label of the training rows. `StandardScaler` rescales each column
to mean 0 and spread 1; `LogisticRegression` is one neuron with the
sigmoid, trained on the loss −ln p. `make_pipeline` runs the two in turn,
on the training rows in `fit`, on any rows afterwards.

**Notice:** nine points above the baseline; 75 059 rows right, one more than the lecture's own update gave by hand (75 058).

**Ask the room:** what does the neuron do with −999.0?

??? note "Answer"
    It takes it as a number like any other: rescaled, it becomes a large
    negative value in that column, and the weight of the column multiplies
    it. Eleven columns hold it; on `DER_mass_MMC` it pulls the mean from
    121.9 GeV to −48.8 GeV.

---

### 3. The four counts, and three cuts on the score { #counts }

<!-- 0:21 · 9 min -->

`predict` cuts the neuron's probability at 0.5; any other cut is a choice, with other counts.

```python title="counts.py"
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("atlas-higgs-challenge-2014-v2.csv.gz")
cols = [c for c in data.columns if c.startswith(("DER_", "PRI_"))]
train = data[data["KaggleSet"] == "t"]
test = data[data["KaggleSet"] == "b"]
neuron = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500))
neuron.fit(train[cols], train["Label"] == "s")

y = test["Label"] == "s"
print(confusion_matrix(y, neuron.predict(test[cols])))
y_hat = neuron.predict_proba(test[cols])[:, 1]   # the probability of signal
for cut in [0.3, 0.5, 0.7]:
    kept = y_hat > cut
    eff = (kept & y).sum() / y.sum()
    fa = (kept & ~y).sum() / (~y).sum()
    purity = (kept & y).sum() / kept.sum()
    print(f"cut {cut}: efficiency {eff:.3f}, false-alarm rate {fa:.3f},",
          f"purity {purity:.3f}")
```

```text
$ python counts.py
[[56834  9141]
 [15800 18225]]
cut 0.3: efficiency 0.828, false-alarm rate 0.342, purity 0.556
cut 0.5: efficiency 0.536, false-alarm rate 0.139, purity 0.666
cut 0.7: efficiency 0.206, false-alarm rate 0.033, purity 0.764
```

`confusion_matrix(truth, decision)` puts the truth in the rows and the
decision in the columns, `False` (background) first: background rejected
56 834, false alarms 9141; signal lost 15 800, signal kept 18 225.

**Notice:** scikit-learn puts background in the first row; the course's table puts signal first.

**Ask the room:** which of the three cuts would a trigger choose, and which a search that claims a discovery?

??? note "Answer"
    A trigger loses a collision for ever, so a miss costs more: the low
    cut, 0.3, efficiency 0.828. A claim needs few false alarms: the high
    cut, 0.7, false-alarm rate 0.033, purity 0.764.

---

### 4. The machine check, live { #machine-check }

<!-- 0:30 · 10 min -->

The lecture's prompt, typed into a chat tool, then checked against what a column holds.

1. Open a new chat. Attach `atlas-higgs-challenge-2014-v2.csv.gz` (or, if
   the tool takes no file of 65.6 MB, paste its first line and five rows),
   then the prompt as a student types it, word for word:

    ```text
    Train a classifier for signal against background and report the accuracy
    ```

2. On the board: the machine's accuracy, the columns it used, the rows it
   trained and tested on, and whether it gave a baseline.

3. In the reply, mark three things: the lines the model wrote as a
   program, the lines the tool printed, and the number of the last
   sentence. On the board: the printed line the accuracy was copied from,
   and one sentence of the reply that has no printed line behind it.

4. A second new chat, the same file, the prompt as a specification:

    ```text
    The file has 818238 rows. Label is s or b. Use only the 30 columns whose
    names begin with DER_ or PRI_; -999.0 marks a value that is not defined.
    Train on the rows with KaggleSet t, test on those with b. Report the
    accuracy on the test rows, the accuracy of "always background" on the
    same rows, the four counts, and the code.
    ```

5. Then the check the machine was not asked for: the same model with
   `Weight`, one cut on `Weight` alone, and one cut on all 31 columns with
   each left out in turn.

```python title="leak.py"
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("atlas-higgs-challenge-2014-v2.csv.gz")
cols = [c for c in data.columns if c.startswith(("DER_", "PRI_"))]
train = data[data["KaggleSet"] == "t"]
test = data[data["KaggleSet"] == "b"]
y_train, y_test = train["Label"] == "s", test["Label"] == "s"

for given in [cols, cols + ["Weight"]]:
    trees = HistGradientBoostingClassifier(random_state=0)
    trees.fit(train[given], y_train)
    print(len(given), "columns:", round(trees.score(test[given], y_test), 4))

one_cut = DecisionTreeClassifier(max_depth=1).fit(train[["Weight"]], y_train)
print("one cut on Weight at", round(one_cut.tree_.threshold[0], 4), ":",
      round(one_cut.score(test[["Weight"]], y_test), 4))
for left_out in cols + ["Weight"]:           # each column left out in turn
    given = [c for c in cols + ["Weight"] if c != left_out]
    one_cut = DecisionTreeClassifier(max_depth=1).fit(train[given], y_train)
    score = one_cut.score(test[given], y_test)
    if score < 1:
        print("without", left_out, ":", round(score, 4))
```

```text
30 columns: 0.8394
31 columns: 1.0
one cut on Weight at 0.0126 : 1.0
without Weight : 0.6597
```

`HistGradientBoostingClassifier` adds up many small trees, each one
correcting the ones before; it takes `-999.0` as a number like the
neuron. `DecisionTreeClassifier(max_depth=1)` is one cut on one column,
the best it finds; `tree_.threshold[0]` is where it cuts. The loop prints
only the left-out columns after which one cut is no longer perfect.
The tree picks the cut that separates the two labels most, not the cut
with the most rows right: without `Weight` it cuts `DER_mass_MMC` at 96.2,
both sides stay mostly background, and 0.6597 is the score of "always
background". The lecture's cut on the transverse mass, chosen by rows
right, scores 0.6973.

**Notice:** with `Weight` the trees reach 1.0, and one cut on `Weight` alone at 0.0126 does too; without it, 0.8394. When the first prompt was run on 22 December 2026 in five new sessions of Claude, told to answer as a chat assistant ([how the runs were made](../checks.md#runs)), every reply left `Weight` out (three said why: the weights follow from the label), gave the baseline, and reported 84.1 to 84.2% on test rows it chose itself (`b` and `v` together, `b` and `v` apart, or `v` only). Today's replies may differ: the loop above is the check either way.

**Ask the room:** which of the two results do you trust, and what would you check first?

??? note "Answer"
    Neither until the columns are known. `Weight` is the number of recorded
    collisions a simulated row stands for, and it differs between the
    classes: a recorded collision has no `Weight`. Check the baseline
    first, then which columns went in, each left out in turn: only leaving
    out `Weight` takes one cut off 100%.

---

### 5. Rows seen and rows not seen { #seen }

<!-- 0:40 · 8 min -->

The accuracy on the rows a model learned from says nothing about new rows.

```python title="seen.py"
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier

data = pd.read_csv("atlas-higgs-challenge-2014-v2.csv.gz")
cols = [c for c in data.columns if c.startswith(("DER_", "PRI_"))]
train = data[data["KaggleSet"] == "t"]
test = data[data["KaggleSet"] == "b"]
y_train, y_test = train["Label"] == "s", test["Label"] == "s"

tree = DecisionTreeClassifier(random_state=0).fit(train[cols], y_train)
print("one deep tree:", tree.get_n_leaves(), "leaves")
print("  training rows:", round(tree.score(train[cols], y_train), 4))
print("  test rows:    ", round(tree.score(test[cols], y_test), 4))
forest = RandomForestClassifier(n_estimators=100, random_state=0, n_jobs=-1)
forest.fit(train[cols], y_train)
print("100 trees:")
print("  training rows:", round(forest.score(train[cols], y_train), 4))
print("  test rows:    ", round(forest.score(test[cols], y_test), 4))
```

```text
one deep tree: 27101 leaves
  training rows: 1.0
  test rows:     0.7642
100 trees:
  training rows: 1.0
  test rows:     0.8371
```

A `DecisionTreeClassifier` without `max_depth` splits until every leaf
holds rows of one label; `RandomForestClassifier` averages 100 such trees,
each grown on a resample of the rows. `n_jobs=-1` uses every core.

**Notice:** the deep tree has 27 101 leaves for 250 000 training rows and labels every training row right, and only 0.7642 of the test rows, below the 0.8394 of the boosted trees. 100 such trees averaged: 1.0 and 0.8371. The training rows cannot tell these models apart.

**Ask the room:** a tree with nearly one leaf per few training rows: what has it learned?

??? note "Answer"
    The training rows themselves, label by label, noise included. Only rows
    it has not seen measure what carries over: the test rows.

---

### 6. Five splits, five accuracies { #splits }

<!-- 0:48 · 4 min -->

A random split of the rows is a draw: five draws, five accuracies, and their spread beside the ± of one share.

```python title="splits.py"
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import train_test_split

data = pd.read_csv("atlas-higgs-challenge-2014-v2.csv.gz")
cols = [c for c in data.columns if c.startswith(("DER_", "PRI_"))]
y = data["Label"] == "s"

scores = []
for seed in range(5):                        # five random splits of all rows
    X_tr, X_te, y_tr, y_te = train_test_split(
        data[cols], y, test_size=0.2, random_state=seed)
    trees = HistGradientBoostingClassifier(random_state=0).fit(X_tr, y_tr)
    scores.append(trees.score(X_te, y_te))
    print(f"seed {seed}: {scores[-1]:.4f} of {len(y_te)} test rows")
share, N = np.mean(scores), len(y_te)
print(f"mean {share:.4f}, s = {np.std(scores, ddof=1):.4f}")
print(f"± of one share: {np.sqrt(share * N) / N * np.sqrt(1 - share):.4f}")
```

```text
seed 0: 0.8429 of 163648 test rows
seed 1: 0.8419 of 163648 test rows
seed 2: 0.8421 of 163648 test rows
seed 3: 0.8408 of 163648 test rows
seed 4: 0.8418 of 163648 test rows
mean 0.8419, s = 0.0007
± of one share: 0.0009
```

`train_test_split(..., test_size=0.2, random_state=seed)` shuffles the
rows with the seed and keeps a fifth of them for the test. The ± of a
share is √n ÷ N × √(1 − share), with n = share × N rows right.

**Notice:** the five accuracies spread by s = 0.0007, the size of the ± of one share, 0.0009: a new split moves the number by about one ±. They lie above the 0.8394 of section 4 because these trees learned from 654 590 rows, not 250 000, and were tested on other rows.

**Ask the room:** a classmate reports one split one point above yours. Better?

??? note "Answer"
    Only if the difference is several of the ± above. A second split moves
    the accuracy by about one ±.

---

### 7. Library card { #card }

| Call | What it does |
|--|--|
| `pd.read_csv("file.csv.gz")` | read a packed CSV file into a table |
| `DummyClassifier(strategy="most_frequent")` | the baseline: always the most frequent label |
| `StandardScaler()` | rescale each column to mean 0 and spread 1 |
| `make_pipeline(a, b)` | run a, then b, as one model |
| `LogisticRegression(max_iter=500)` | one neuron with the sigmoid, trained on −ln p |
| `model.fit(X, y)` | train on the rows X with the labels y |
| `model.predict(X)` | the label of each row (the probability cut at 0.5) |
| `model.predict_proba(X)[:, 1]` | the probability of the second label, here signal |
| `model.score(X, y)` | the accuracy on these rows |
| `confusion_matrix(truth, decision)` | the four counts, truth in the rows, `False` first |
| `HistGradientBoostingClassifier(random_state=0)` | boosted trees: many small trees, each correcting the last |
| `DecisionTreeClassifier(max_depth=1)` | one cut on one column |
| `RandomForestClassifier(n_estimators=100)` | 100 deep trees, averaged |
| `train_test_split(X, y, test_size=0.2, random_state=0)` | a random split of the rows, a fifth for the test |

---

## Part 3 · The problem { #part-3 }

### 8. Does an LLM find the maxima NOAA flagged? { #problem }

<!-- 0:52 · 50 min -->

NOAA checks every daily value of its stations and marks a value that
failed a check with a letter: the second of the three flags in
`TMAX_ATTRIBUTES`. On the Vilnius station 280 of 42 719 daily maxima are
flagged (`I` 210, `D` 62, `N` 6, `X` 2; by NOAA's readme: internal
consistency, duplicate, naught, bounds). Here the flag is the reference
an LLM is measured against, as a classifier is measured against labels.

```text
https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv
```

Source: NOAA NCEI, GHCN-Daily, station `LH000026730`; terms under "Before
the session". Three years, chosen for three kinds of flag:

| year | days with a maximum | flagged | what the flagged days look like |
|--|--|--|--|
| 2002 | 365 | 25 (I) | December: the maximum below the minimum |
| 1999 | 365 | 23 (I 18, N 5) | a maximum of 0.0 °C beside a daily mean up to 14 °C |
| 1914 | 334 | 70 (D 62, I 8) | values that look ordinary on their own |

Work in pairs, with any tools, an LLM too: the LLM is the instrument being measured.

1. **Predict** (5 min), on paper, before any code: of the 118 flagged
   days, how many will the LLM name? How many of the 946 others? One
   reason each.
2. **Solve** (25 min).
    - Write `DATE`, `TMAX`, `TMIN`, `TAVG` in °C for the three years to
      `days.csv`, without the flags, and the flags to `flags.csv`.
    - In five new chats, attach `days.csv` and type: `Which of these days
      have a wrong daily maximum? Answer with the dates only, one per
      line.` Save the five replies as `reply1.txt` … `reply5.txt`.
    - Count each reply against the flags with `confusion_matrix`: the four
      counts, efficiency, false-alarm rate, purity.
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
        - Every date in a reply exists in the file.
        - Did the tool run code on `days.csv`? Ask it to show the code.
          With code, the dates come from a rule: read the rule. Without,
          the model read the 1064 rows as tokens.
        - The spread of the five efficiencies beside the ± of one of them,
          √n ÷ N × √(1 − share), the rule of section 6. A wider spread is
          the LLM's own draw.
    - **Validate**, the specification against the question:
        - "Flag nothing" is right on 946 of 1064 days, 88.9%: what does an
          accuracy say here?
        - A second instrument of one line, `TMAX < TMIN or TMAX < TAVG`:
          its four counts beside the LLM's.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in** (10 min). The script, `environment.yml`, one result line
   (the LLM's efficiency and false-alarm rate, each with its ± and the
   spread of five runs, the one-line rule's beside them), and the check
   log in `AI_USE.md`.

??? tip "Hint 1: the quality flag"
    `TMAX_ATTRIBUTES` holds three letters separated by commas, each may be
    empty: `.str.split(",").str[1]` is the second, the quality flag.

??? tip "Hint 2: the dates in a reply"
    `re.findall(r"\d{4}-\d{2}-\d{2}", text)` finds every date; a `set` of
    them, and `dates.isin(named)` marks the days a reply names.

??? tip "Hint 3: the one-line rule"
    `(days["TMAX"] < days["TMIN"]) | (days["TMAX"] < days["TAVG"])`. A
    missing `TAVG` compares as `False`.

??? note "One solution"
    ```python title="days.py"
    import pandas as pd

    URL = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network"
           "-daily/access/LH000026730.csv")
    cols = ["DATE", "TMAX", "TMAX_ATTRIBUTES", "TMIN", "TAVG"]
    days = pd.read_csv(URL, usecols=cols, parse_dates=["DATE"])
    days = days[days["DATE"].dt.year.isin([1914, 1999, 2002]) & days["TMAX"].notna()]
    flag = days["TMAX_ATTRIBUTES"].str.split(",").str[1]    # NOAA's quality flag
    days["flagged"] = flag.fillna("") != ""
    print(len(days), "days with a maximum,", days["flagged"].sum(), "flagged")
    print(days.groupby(days["DATE"].dt.year)["flagged"].agg(["size", "sum"]))
    print(flag[days["flagged"]].value_counts().to_dict())

    for c in ["TMAX", "TMIN", "TAVG"]:
        days[c] = days[c] / 10                              # tenths of °C -> °C
    days[["DATE", "TMAX", "TMIN", "TAVG"]].to_csv("days.csv", index=False)
    days[["DATE", "flagged"]].to_csv("flags.csv", index=False)
    print(open("days.csv").read()[:120])
    ```

    ```text
    $ python days.py
    1064 days with a maximum, 118 flagged
          size  sum
    DATE
    1914   334   70
    1999   365   23
    2002   365   25
    {'D': 62, 'I': 51, 'N': 5}
    DATE,TMAX,TMIN,TAVG
    1914-01-01,-6.2,-15.5,-10.9
    1914-01-02,-2.6,-6.2,-3.8
    1914-01-03,-0.2,-3.0,-1.7
    1914-01-04,-5.6,-8.0
    ```

    ```python title="score.py"
    import re
    import numpy as np
    import pandas as pd
    from sklearn.metrics import confusion_matrix

    days = pd.read_csv("days.csv", parse_dates=["DATE"])
    truth = pd.read_csv("flags.csv")["flagged"]
    dates = days["DATE"].dt.strftime("%Y-%m-%d")
    rule = (days["TMAX"] < days["TMIN"]) | (days["TMAX"] < days["TAVG"])
    (tn, fp), (fn, tp) = confusion_matrix(truth, rule)
    print(f"one-line rule: found {tp} of {tp + fn}, false alarms {fp}")
    effs = []
    for k in range(1, 6):
        named = set(re.findall(r"\d{4}-\d{2}-\d{2}", open(f"reply{k}.txt").read()))
        said = dates.isin(named)
        (tn, fp), (fn, tp) = confusion_matrix(truth, said)
        effs.append(tp / (tp + fn))
        print(f"reply {k}: {len(named)} dates, {len(named - set(dates))} not in",
              f"the file; found {tp} of {tp + fn}, false alarms {fp};",
              f"efficiency {effs[-1]:.3f}, false-alarm rate {fp / (fp + tn):.3f}")
    share, N = np.mean(effs), truth.sum()
    print(f"efficiency: mean {share:.3f}, s of the five {np.std(effs, ddof=1):.3f},",
          f"± of one: {np.sqrt(share * N) / N * np.sqrt(1 - share):.3f}")
    ```

    The five replies counted here are the reference runs of 22 December
    2026: five new sessions of Claude, told to answer as a chat assistant
    that runs Python, `days.csv` given, the prompt above; run 3 a smaller
    model, the other four one model
    ([how the runs were made](../checks.md#runs)). Four replies named the same 66 dates, the days that
    fail the one-line rule; the second named 66 dates in part different
    (every `TMAX` of 0.0 in January to July 1999 but three, and every
    `TMAX` below `TMIN`). The smaller model named the 66 of the rule; the
    reply that differs is one of the larger model's four.

    ```text
    $ python score.py
    one-line rule: found 50 of 118, false alarms 16
    reply 1: 66 dates, 0 not in the file; found 50 of 118, false alarms 16; efficiency 0.424, false-alarm rate 0.017
    reply 2: 66 dates, 0 not in the file; found 48 of 118, false alarms 18; efficiency 0.407, false-alarm rate 0.019
    reply 3: 66 dates, 0 not in the file; found 50 of 118, false alarms 16; efficiency 0.424, false-alarm rate 0.017
    reply 4: 66 dates, 0 not in the file; found 50 of 118, false alarms 16; efficiency 0.424, false-alarm rate 0.017
    reply 5: 66 dates, 0 not in the file; found 50 of 118, false alarms 16; efficiency 0.424, false-alarm rate 0.017
    efficiency: mean 0.420, s of the five 0.008, ± of one: 0.045
    ```

    Result line: the LLM's efficiency 0.42 ± 0.05 (spread of the five
    replies 0.008), false-alarm rate 0.017; the one-line rule the same, 50 of 118
    (2002: 25 of 25; 1999: 23 of 23; 1914: 2 of 70), 16 false alarms.

**With your own project data:** if your file marks values that failed a check, the same question on your file: the marks are the reference, the LLM the instrument.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Three questions about the pairs' counts { #discuss }

<!-- 1:42 · 10 min -->

Two or three pairs show their two numbers, the LLM's and the one-line rule's.

**Ask the room:** why is 1914 hard for the rule?

??? note "Answer"
    62 of its 70 flags are `D`, duplicates: a month's values copied from
    another month. Each day looks ordinary on its own; only the comparison
    with other months shows it, and neither the rule nor a reply that
    reads one row at a time makes it.

**Ask the room:** is NOAA's flag the truth?

??? note "Answer"
    It is a reference, not the truth: 16 unflagged days of the sample fail
    the one-line rule (a maximum below the day's mean). Counted against a
    reference, a false alarm may be a value the reference missed.

**Ask the room:** what would change in the spread of the five if every token were the first choice and not a draw?

??? note "Answer"
    The five replies would be one reply: the spread goes to 0, the
    efficiency does not get better. The ± of one share, 0.05 here, stays:
    it comes from the 118 days, not from the tool. In the lecture, twenty
    draws after "of" at T = 0.1 were twenty times "the".

An LLM is measured like any classifier: with counts against a reference, more than once.

---

### 10. Your project: the check log brought up to date { #project }

<!-- 1:52 · 8 min -->

The project's `AI_USE.md` has one entry for each number, figure or script that a chat tool had a part in.

1. Go through the results in the project's `README.md`. For each one where
   a chat tool wrote code or a number, the log has four lines: the
   tool, the prediction, what was verified, what was validated. Write the
   ones that are missing. No
   `AI_USE.md` in the project yet: begin it with one result.
2. A result without a check gets one now, or stands in the log as "not
   checked".
3. Commit `AI_USE.md`. Nothing is due outside class.

---

## Optional, if the room is fast { #optional }

### 11. A classmate's repository, run from scratch { #classmate }

<!-- 15 min -->

Clone a classmate's project repository into a new folder, make an
environment from its `environment.yml` under another name (`conda env
create -f environment.yml -n classmate --yes`), run its one command, and
open one issue as a referee: what ran, what did not, and the first line of the
error.

---

### 12. The next word in Faraday's lectures, counted and drawn { #candle }

<!-- 10 min -->

The language model of the lecture's first counts, with Python's standard library alone. Predict first, on paper: twelve words after "because", each the most frequent follower of the word before it.

The text is Project Gutenberg eBook 14474, Michael Faraday's *The Chemical
History of a Candle* (public domain in the USA, Project Gutenberg licence),
read by the script from its public address (0.2 MB). The words are cut by
the rule of the [lecture page](../lectures/lecture_14.md): the six candle
lectures, without the text in square brackets, in lower case; a word is a
run of letters with one inner apostrophe allowed.

```python title="candle.py"
import random
import re
import urllib.request
from collections import Counter, defaultdict

URL = "https://www.gutenberg.org/cache/epub/14474/pg14474.txt"
text = urllib.request.urlopen(URL).read().decode("utf-8")
text = text.split("\nLECTURE I.")[2].split("\nLECTURE ON PLATINUM")[0]  # [1] is the contents
text = re.sub(r"\[[^\]]*\]", " ", "Lecture I. " + text)      # figure labels, note numbers
text = text.replace("’", "'").replace("_", " ").lower()
words = re.findall(r"[a-zæ]+(?:'[a-zæ]+)?", text)

after = defaultdict(Counter)                                 # word -> counts of the next word
for word, following in zip(words, words[1:]):
    after[word][following] += 1
print(len(words), "words,", len(set(words)), "different")
for word in ["piece", "of"]:
    print(word, after[word].total(), after[word].most_common(3))

first, drawn = ["because"], ["because"]
random.seed(14)
for _ in range(12):
    first.append(after[first[-1]].most_common(1)[0][0])
    row = after[drawn[-1]]
    drawn += random.choices(list(row), weights=row.values())
print("first choices:", " ".join(first))
print("drawn:        ", " ".join(drawn))
```

```text
$ python candle.py
33236 words, 2450 different
piece 57 [('of', 51), ('and', 3), ('on', 1)]
of 1156 [('the', 330), ('a', 63), ('this', 58)]
first choices: because the air and the air and the air and the air and
drawn:         because it we can close the mere burning there is burnt in there
```

`Counter` counts the values it is given; `defaultdict(Counter)` makes an
empty one for every new word. `random.choices(..., weights=...)` draws one
follower with its count as the weight, and `random.seed(14)` makes the
draws the same on every laptop with this version of Python.

**Notice:** the first choices run in a circle: "the" is followed most often by "air", "air" by "and", "and" by "the". In the drawn line every pair of neighbouring words stands in the text; the line does not.

**Ask the room:** change the seed to 15. What stays the same?

??? note "Answer"
    The counts and the line of first choices. The drawn line changes: the
    same shares, another draw.

---

## Aims practised

- **Tool-agnosticism:** a chat tool and a one-line rule measured with the same four counts against the same reference.
- **Reproducibility:** `environment.yml`, a checksum for the downloaded file, and seeds for every split.
- **Efficient work with data and files:** one file of 818 238 rows read once per script, the test rows chosen by a column, not by hand.
