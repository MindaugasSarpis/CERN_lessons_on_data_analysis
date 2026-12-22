# 14: Machine Learning: from a Threshold to a Language Model

What did a classifier learn, and how can one tell? The lecture answers on
two files. The first is the ATLAS Higgs machine-learning challenge of
2014, CERN Open Data record 328: 818 238 simulated collisions, each
labelled signal or background. A single cut on one column, then one
neuron on two columns and on thirty, are built by hand and trained by
the downhill step. The second file is Faraday's *The Chemical History of a
Candle*: next-word counts, then softmax, a temperature and attention, the
pieces of a language model. It ends on a classifier that is right on
every test row, and the check that shows what it learned.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Describing Data and Probability](lecture_7.md) (the 2 × 2 table
and the weighted mean), [Uncertainty of a Measurement](lecture_8.md) (the
± of a share), [Fitting by Gradient Descent](lecture_9.md) (the valley and
the step), [A Signal on a Background, and How a Collaboration Checks It](lecture_10.md)
(signal and background), [Algorithms and Data
Structures](lecture_12.md) (a dict of counts and N²), From a Laptop to the
Grid (a cut's kept share; a
graphics card as many small multiply-adds).
**Used later in:** the presentations (the check log of `AI_USE.md`).

## What the lecture covers

1. **The data and the question** (slides 1–4): the ATLAS challenge file;
   "always background" against a classifier right on all 100 000 test
   rows.
2. **Classifying by a cut** (slides 5–12): the columns of one collision;
   the baseline; the four counts of the cut at 30 GeV; efficiency,
   false-alarm rate, purity and the ± of a share; the four counts at every
   cut (demo); the cheapest cut for two costs of a miss.
3. **One neuron** (slides 13–33): the score u; where it is zero, a line;
   the boundary for any w₁, w₂ and b (demo); the share of signal per
   10 GeV; e to a power; the sigmoid; ln; the loss −ln p; the slope of the
   loss; the update; the mean step over eight rows; training pass by pass;
   the mean loss beside the rows right, by hand and trained; one neuron on
   30 columns; the machine check; what the column `Weight` holds; the kept
   rows as recorded collisions (CERN Open Data); the scores with and
   without `Weight` (demo).
4. **Next-word counts** (slides 34–41): from two classes to many; the
   Faraday text; words become ids; which word follows which; the words
   that follow a chosen word (demo); the room as a next-word model (with
   the room); one word of context is not enough.
5. **A language model** (slides 42–55): softmax; the shares at five
   temperatures (demo); the temperature T; what each earlier word says;
   attention as a weighted mean; fixed weights and attention in a second
   context; the mean loss against the score of a pair (demo); pretraining;
   the number of parameters; instruction tuning; five runs of one prompt;
   what an LLM is not.
6. **The answer** (slide 56), **Recap** (57), **For the Curious** (58–71),
   **Check Yourself** (72–78), Glossary and Symbols.

Four **Quick Check** slides (10, 20, 23, 46) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| four counts; efficiency, false-alarm rate, purity | 8, 9 | 49 488 ÷ 85 667 = 0.578 |
| the score u = w₁x₁ + w₂x₂ + b | 14 | row 100007: −0.313 + 3.152 − 0.9 = 1.939 |
| the boundary u = 0, a line | 15 | x₂ = 0.75 x₁ + 22.5 |
| e to a power | 18 | e<sup>−1.939</sup> = 1 ÷ 6.95 = 0.144 |
| the sigmoid, ŷ | 19 | 1 ÷ 1.144 = 0.874 |
| ln | 21 | ln 0.5 = −0.693; ln 0.25 = −0.693 − 0.693 |
| the loss −ln p | 22 | 0.134 + 0.245 + 1.421 = 1.80 = −ln 0.166 |
| the update w₁ ← w₁ + η (y − ŷ) x₁ | 25 | −0.03 + 0.0001 × 0.657 × 51.655 = −0.0266 |
| the mean step | 26 | −0.4 ÷ 8 = −0.05; w₁ ← −0.030005 |
| a column rescaled | 27 | (51.655 − 49.240) ÷ 35.345 = 0.068 |
| N<sub>sig</sub> ÷ √N<sub>bkg</sub> | 32 | 342 ÷ 170 = 2.01 |
| the next-word share | 38 | 63 ÷ 64 = 0.98 |
| softmax | 43 | 45 ÷ 69 = 0.652 |
| the temperature T | 45 | T = 0.5: 2025 ÷ 2385 = 0.849 |
| attention, a weighted mean of rows | 48 | wood: 0.337 |

## Lecture notes

### The data and the question (slides 1–4)

The quote of slide 2 is from The New York Times of 8 July 1958, on the
perceptron the US Navy showed that day ("[the Navy]" stands for the
sentence's "it"). The machine computed one weighted sum and compared it
with zero, the neuron of slide 14.

Record 328 holds one row per simulated proton–proton collision as the
ATLAS detector would record it. The record page: signal, "events in which
Higgs bosons (with a fixed mass of 125 GeV) were produced"; background,
"other known processes that can produce events with at least one electron
or muon and a hadronic tau, mimicking the signal". The file has 35
columns: `EventId`; 30 quantities, 13 derived (`DER_…`) and 17 primary
(`PRI_…`); `Weight`; `Label` (`s` or `b`); `KaggleSet`; `KaggleWeight`.
`-999.0` stands where a quantity cannot be computed for that collision, in
11 columns: `DER_mass_MMC` on 124 602 rows (15.2%), the three columns of
the leading jet on 327 371 (40.0%), the seven that need two jets on
580 253 (70.9%); 223 574 rows have no mark.

`KaggleSet` splits the rows as the challenge used them:

| `KaggleSet` | the record page's word | rows | background | signal | on the slides |
|--|--|--|--|--|--|
| `t` | training | 250 000 | 164 333 | 85 667 | the training rows |
| `b` | public leaderboard | 100 000 | 65 975 | 34 025 | the test rows |
| `v` | private leaderboard | 450 000 | 296 317 | 153 683 | not used |
| `u` | unused | 18 238 | 12 053 | 6 185 | not used |

The slides never use the letters: `b` means both "test" in `KaggleSet`
and "background" in `Label`. The first 250 000 rows are the training rows;
the 100 000 test rows lie singly among the `v` and `u` rows, from row
250 001 to the end of the file.

The opening's second rule (slide 4) is the best single cut over the 31
columns `DER_…`, `PRI_…` and `Weight`, found on the training rows: `Weight`
below a value between 0.0057 and 0.0195. It labels every test row right.
The lecture finds out why on slides 30–33 and answers on slide 56.

### Classifying by a cut (slides 5–12)

The two columns of the lecture, both defined on every row: x₁ =
`DER_mass_transverse_met_lep`, the transverse mass, a mass computed from
the lepton and the missing momentum (0.0 to 968.7 GeV; on the training
rows mean 49.240, standard deviation s = 35.345); x₂ = `PRI_tau_pt`, the
tau momentum across the beam (20.0 to 764.4 GeV; mean 38.707, s = 22.412). Of 45 pairs of ten
columns without a mark, these two give one neuron the most rows right. A W
boson decaying to a lepton and a neutrino gives a transverse mass up to
about 80 GeV, which is why the background piles up there.

A feature is a column given to the rule; the label is the column it has
to produce; the classifier is the rule. The baseline is the accuracy of a
rule that ignores the features: "always background" is right on 164 333
of 250 000 training rows (0.657) and on 65 975 of 100 000 test rows
(0.660). An accuracy means something only beside its baseline.

The four counts of a cut sit in the course's 2 × 2 layout: the truth in
the rows (signal, background, all), the decision in the columns (kept,
removed, all). Efficiency (also called sensitivity or recall) and
false-alarm rate are read along a row; purity down a column. The table is
also called a confusion matrix.

The ± of a share n ÷ N is √n ÷ N × √(1 − share). For a small share the
last factor is 1 and √n ÷ N is enough; n cannot exceed N, so a large share
scatters less. Efficiency at 30 GeV: 49 488 ÷ 85 667 = 0.5777; √49 488 ÷
85 667 = 0.0026; × √(1 − 0.5777) = × 0.650: ± 0.0017. Checked on the
training rows shuffled and cut into 50 blocks of 5000: their efficiencies
scatter by 0.0115; the rule gives 0.0119 for one block, √n ÷ N alone
0.0184. Blocks in file order scatter by 0.0140: neighbouring rows are not
independent draws.

The cut "signal if x₁ < cut" at seven values (training rows):

| cut (GeV) | signal kept | signal lost | false alarms | background rejected | efficiency | false-alarm rate | purity | right |
|--|--|--|--|--|--|--|--|--|
| 20 | 36 818 | 48 849 | 27 611 | 136 722 | 0.430 | 0.168 | 0.571 | 173 540, 69.4% |
| 28.4 | 47 743 | 37 924 | 37 520 | 126 813 | 0.557 | 0.228 | 0.560 | 174 556, 69.8% |
| 30 | 49 488 | 36 179 | 39 419 | 124 914 | 0.578 | 0.240 | 0.557 | 174 402, 69.8% |
| 40 | 59 531 | 26 136 | 51 603 | 112 730 | 0.695 | 0.314 | 0.536 | 172 261, 68.9% |
| 60 | 73 445 | 12 222 | 80 761 | 83 572 | 0.857 | 0.491 | 0.476 | 157 017, 62.8% |
| 66.7 | 76 506 | 9 161 | 93 490 | 70 843 | 0.893 | 0.569 | 0.450 | 147 349, 58.9% |
| 70 | 77 798 | 7 869 | 100 421 | 63 912 | 0.908 | 0.611 | 0.437 | 141 710, 56.7% |

In steps of 0.1 GeV the most rows are right at 28.4 GeV; no single cut on
any of the 30 columns reaches 69.3% on the test rows. The cost of a cut
is signal lost × the cost of a miss + false alarms × the cost of a false
alarm. With both costs 1 the cheapest cut is 28.4 GeV (75 444); with a
miss costing 5 it is 66.7 GeV (5 × 9161 + 93 490 = 139 295). A trigger,
which loses a collision for ever, prices a miss high; a claimed discovery
prices a false alarm high.

### One neuron (slides 13–33)

The score u = w₁x₁ + w₂x₂ + b is a weighted mean without the division: w₁
and w₂ are weights (per GeV), b the bias, the constant term of a line, u
has no unit. The subscripts count columns, not rows. With w₁ = −0.03, w₂ =
0.04, b = −0.9 row 100007 (x₁ = 10.418, x₂ = 78.800 GeV) gets u = 1.939.
Where u = 0 the neuron changes its answer: −0.03 x₁ + 0.04 x₂ − 0.9 = 0
is the line x₂ = 0.75 x₁ + 22.5. With w₂ = 0, w₁ = −0.03, b = 0.9 the
line is upright at x₁ = 30 GeV: the cut is a neuron. Doubling all three
numbers leaves the line in place and doubles every u. This tilted neuron
is right on 180 403 training rows (72.2%): signal kept 41 739, lost
43 928, false alarms 25 669, rejected 138 664.

A step answers 0 or 1; the counted share of signal per 10 GeV of x₁ falls
smoothly from 0.59 to 0.09, so the neuron should answer with a number
between 0 and 1. The sigmoid, 1 ÷ (1 + e<sup>−u</sup>), does: at u = −2,
0, 2 it gives 0.12, 0.50, 0.88; its output ŷ ("y hat") is the neuron's
probability that the row is signal. e = 2.718…; a negative power is 1
divided by the positive power, so e<sup>−u</sup> is never negative and
1 + e<sup>−u</sup> never below 1. The function is written as a word
because σ is the width of a Gaussian.

ln p is the power of e that gives p: e<sup>−0.693</sup> = 0.5, so ln 0.5 =
−0.693. The ln of a product is the sum of the ln's; each factor of 10 lost
in p adds −2.30. The loss of a row is −ln p, where p is the probability
the neuron gives the true label: ŷ for a signal row, 1 − ŷ for a
background row. Three rows through the tilted neuron: 100007 (signal) ŷ
= 0.874, loss 0.134; 100001 (background) ŷ = 0.217, p = 0.783, loss
0.245; 100000 (signal) ŷ = 0.242, loss 1.421. The probability that all
three labels come out right is 0.874 × 0.783 × 0.242 = 0.166, and −ln
0.166 = 1.80, the sum of the three losses: the best weights make the
product largest, the minus turns that into the smallest loss, and the
downhill step can find it. The mean loss over the 250 000 training rows
is 0.567.

Counting wrong rows gives no direction: on the first eight rows with w₁ =
−0.03, w₂ = 0, the count reads 3, 2, 3, 4, 3, 2, 3, 4, 5 as b moves from 0
to 5, flat between jumps at b = 0.31, 0.41, 0.51, 0.87, 1.55, 2.06, 2.44,
4.87 (b = 0.03 × x₁ of each row). The mean loss has a slope everywhere and
its lowest point, 0.5680, at b = 0.805.

The update is read off two nudges on row 100000 at the cut of 30 GeV (w₁
= −0.03, w₂ = 0, b = 0.9: ŷ = 0.343, loss 1.070). Raising w₁ by 0.0001
moves the loss from 1.06983 to 1.06644: a slope of −33.9, and (y − ŷ) x₁
= 0.657 × 51.655 = 33.9. Raising w₂ by 0.0001 gives −21.4, and 0.657 ×
32.638 = 21.4. The slope of the loss in a weight is minus the miss times
that weight's input; the step goes against it: w ← w + η (y − ŷ) x, and
b ← b + η (y − ŷ). With η = 0.0001: w₁ = −0.0266, w₂ = 0.0021, b =
0.9001; ŷ rises to 0.400, the loss falls to 0.916. Why: three rates
multiplied, 51.655 × 0.2254 × (−2.915) = −33.93 (For the Curious).

The mean step (slide 26): many rows at once. From the cut at 30 GeV each of
the first eight rows asks for its own step in w₁, the miss times x₁:

| row | label | x₁ (GeV) | ŷ | y − ŷ | (y − ŷ) x₁ | (y − ŷ) x₂ |
|--|--|--|--|--|--|--|
| 100000 | s | 51.655 | 0.343 | 0.657 | 33.9 | 21.4 |
| 100001 | b | 68.768 | 0.238 | −0.238 | −16.4 | −10.0 |
| 100002 | b | 162.172 | 0.019 | −0.019 | −3.0 | −0.6 |
| 100003 | b | 81.417 | 0.176 | −0.176 | −14.3 | −4.0 |
| 100004 | b | 16.915 | 0.597 | −0.597 | −10.1 | −16.8 |
| 100005 | b | 13.550 | 0.621 | −0.621 | −8.4 | −33.3 |
| 100006 | s | 28.862 | 0.509 | 0.491 | 14.2 | 14.2 |
| 100007 | s | 10.418 | 0.643 | 0.357 | 3.7 | 28.1 |
| mean | | | | −0.018 | −0.05 | −0.12 |

The slope of a mean of losses is the mean of their slopes, so the step for
the mean loss uses the mean of the column: w₁ ← −0.03 + 0.0001 × (−0.05) =
−0.030005. The rows pull in both directions and little is left. In GeV one
step size serves the three numbers badly: the step for w₁ is multiplied by
tens of GeV, the step for b by 1. With η = 0.0001 the mean loss over all
250 000 rows goes from 0.5759 to 0.5701 in 20 000 passes.

Training (slide 27): each column is first rescaled, minus its mean on the
training rows and divided by its standard deviation s there, so that both
have mean 0 and standard deviation 1: x₁ of row 100000 becomes (51.655 − 49.240) ÷ 35.345 = 0.068. One
pass is the mean step over the 250 000 training rows, with η = 0.5. From
all three numbers 0 the mean loss goes 0.693 (= −ln 0.5), 0.663 after one
pass, 0.640 after two, 0.572 after 10, 0.557 after 20, 0.5527 after 100 and
the same after 1000. The trained numbers on the rescaled columns are
−0.907, 0.451 and −0.800; per GeV w₁ = −0.907 ÷ 35.345 = −0.0257, w₂ =
0.451 ÷ 22.412 = 0.0201, b = −0.800 + 0.907 × 49.240 ÷ 35.345 − 0.451 ×
38.707 ÷ 22.412 = −0.316. The test rows are never used for a step: they
measure the neuron afterwards.

The trained neuron beside the one set by hand (slide 28), counted with the
rounded numbers:

| | by hand | trained |
|--|--|--|
| w₁, w₂, b | −0.03, 0.04, −0.9 | −0.0257, 0.0201, −0.316 |
| mean loss, training rows | 0.567 | 0.553 |
| training rows right | 180 403 (72.2%) | 178 914 (71.6%) |
| test rows right | 72 302 | 71 727 |
| training rows with u > 1 | 21 353 | 6949 |
| their mean ŷ | 0.85 | 0.82 |
| their counted share of signal | 0.66 | 0.63 |

The downhill step lowers the loss; nothing in it counts wrong rows, and
here the neuron with the lower loss has 1489 fewer training rows right. A
row on the right side of the line counts as right whether ŷ is 0.51 or
0.99, while the loss charges for the number. The 21 353 rows with u > 1 by
hand get ŷ = 0.85 on average and 0.66 of them are signal: too sure. Under
the trained numbers the loss of these rows falls from 0.92 to 0.70 each,
4775 in sum; the loss of all other rows rises by 1265; in total it falls by
3510, which is 0.014 a row.

The figure of slide 28 sorts the training rows by u into seven groups and
sets the mean ŷ of a group beside its counted share of signal:

| u of the trained neuron | rows | mean ŷ | counted share |
|--|--|--|--|
| below −3 | 3892 | 0.027 | 0.193 |
| −3 to −2 | 25 025 | 0.092 | 0.083 |
| −2 to −1 | 80 060 | 0.186 | 0.141 |
| −1 to 0 | 79 268 | 0.386 | 0.421 |
| 0 to 1 | 54 806 | 0.583 | 0.617 |
| 1 to 2 | 5472 | 0.789 | 0.643 |
| above 2 | 1477 | 0.933 | 0.578 |

From −3 to 1 (239 159 rows) the two differ by at most 0.05; at both ends
the neuron is too sure. A lower loss does not promise probabilities that
match the counts: with one line this is as close as the loss can get
("The Shares One Line Cannot Follow", For the Curious).

One neuron on all 30 columns (slide 29): the same rescaling and the same
update for 31 numbers, η = 0.5, 3000 passes (with η = 1 the loss rises at
pass 2): mean loss 0.6931, 0.6425, 0.5486 (10), 0.5069 (100), 0.4975 (1000
and 3000). Training rows right 187 560 (75.0%); test rows 75 058 (signal
kept 18 223, lost 15 802, false alarms 9140, rejected 56 835). Row 100000:
the 30 products add to 0.492, the largest +1.599 (`DER_mass_jet_jet`),
+0.911 (`DER_deltar_tau_lep`), −0.490 (`PRI_jet_num`), −0.440
(`DER_mass_vis`); b = −0.911; u = −0.419; ŷ = 0.397, a signal row called
background.

The −999.0 marks enter this sum as numbers. Two other ways, each trained
again: the mark replaced by the column's mean over the training rows that
have a value, 75 096 test rows right; the same with three added columns of
0 and 1 (no `DER_mass_MMC`, no leading jet, no second jet), 75 202. The ± of
75 058 rows right is √75 058 × √(1 − 0.751) = 137 rows. The neurons are
judged on the same rows, so between two of them only the rows that change
side scatter: with the three columns 1216 rows become right and 1072 become
wrong, +144 ± √2288 = +144 ± 48; with the mean alone 2362 and 2324, +38 ±
68.

`Weight`: on the signal rows it takes four values (0.000461025,
0.000461282, 0.000814480, 0.005720683), on the background rows it runs
from 0.019533 to 2.386316. Added over a set of rows it gives the number of
recorded collisions the set stands for: 691.99 for all signal rows,
410 999.85 for all background rows. Signal is 34.2% of the rows and 0.17%
of the collisions. One cut, `Weight` below 0.01, labels all 818 238 rows
right. Leakage is an input that exists only because the label is known: a
recorded collision has no `Weight`. The same neuron given `Weight` as a
31st column: its weight there is −11.1 (the next largest 0.76), the mean
loss 0.131 and still falling; 94 150 test rows right after 1000 passes,
95 091 after 3000 (signal kept 33 379, lost 646, false alarms 4263,
rejected 61 712). The gap in `Weight` is 0.024 of the column's spread, so
the slow update needs many passes to use it; a cut finds it at once.

The kept rows as recorded collisions (slide 32, the lecture's CERN slide):
`Weight` is how a result is counted, and never what a rule may read. The
rows of the file are not in the proportion of recorded collisions, so a
share counted in rows says nothing about how many Higgs bosons a selection
of real data would hold. The test rows a rule keeps, added by weight:

| rule | rows kept | signal among them | N<sub>sig</sub> | N<sub>bkg</sub> | signal among collisions | N<sub>sig</sub> ÷ √N<sub>bkg</sub> |
|--|--|--|--|--|--|--|
| keep all | 100 000 | 0.340 | 692 | 411 000 | 0.17% | 1.08 |
| x₁ < 30 GeV | 35 529 | 0.553 | 397 | 51 366 | 0.77% | 1.75 |
| one neuron, 30 columns, ŷ > 0.5 | 27 363 | 0.666 | 342 | 28 889 | 1.2% | 2.01 |

N<sub>sig</sub> and N<sub>bkg</sub> are sums of `KaggleWeight`: `Weight`
multiplied by 8.21 on the signal and 8.14 on the background test rows, so
that these 100 000 rows alone stand for all 692 and 411 000 collisions. By
`Weight` itself the last row is 41.6 and 3547.1, the same 1.2%. A count of
28 889 scatters by √28 889 = 170, so the 342 signal collisions stand 2.0
times that scatter above the background. The cut on ŷ that makes this ratio
largest is 0.41 (2.05), with 74 688 test rows right against 75 058 at 0.5:
the most rows right and the best search are two different aims.

The expression holds because N<sub>bkg</sub> comes from the simulation and
is taken as known. A background measured in sidebands has a ± of its own,
which joins the root ([A Signal on a Background](lecture_10.md)). The
simulation is not exact either: the 9140 background rows that make 28 889
scatter by √(sum of the squared weights) = 404, more than the 170, so these
test rows alone do not carry a claim; more simulated rows do.

### The machine check (slides 30, 31 and 33)

By kind ([Course map of the checks](../checks.md)): verification, the
prompt asked five times (84.1 to 84.2%) and one sentence set against its
code ("300 iterations at most" over `max_iter=500`, run 2); validation,
the baseline on the same rows, the columns a recorded collision has, and
which rows chose the cut (the test rows, in three of five runs).

The question as a student types it: "Train a classifier for signal
against background and report the accuracy", with
`atlas-higgs-challenge-2014-v2.csv.gz` attached. Run on 22 December 2026
in five new chats of an assistant that runs Python. All five ran code,
used scikit-learn's `HistGradientBoostingClassifier` (boosted trees: many
small cuts added up) on the 30 `DER_` and `PRI_` columns, treated
`-999.0` as missing, trained on the file's own `t` rows, gave the
"always background" baseline, and left `Weight` and `KaggleWeight` out of
the inputs because "the weights are derived from the label, so using them
would leak the answer" (run 2). The expectation written before the runs
(`Weight` among the inputs, 99 to 100%, no baseline) did not happen.

| Run | Test rows | Accuracy | Always background | Also reported |
|--|--|--|--|--|
| 1 | `b` + `v`, 550 000 | 84.2% | 65.9% | ROC area 0.910; 84.8% on the training rows; weighted by `KaggleWeight` 93.3% against 99.8% for "always background"; 150 trees, one run, seed 0 |
| 2 | `b` + `v`, 550 000 | 0.842 | 0.659 | ROC area 0.911; weighted 93.3% against 99.8%; AMS about 4.99 with a cut at 0.83 "picked on the test set, so treat 4.99 as optimistic"; "300 iterations at most", while its code sets `max_iter=500` |
| 3 | `b` 100 000, then `v` 450 000 | 0.841, 0.842 | 0.660, 0.659 | ROC area 0.909, 0.911; 0.851 on the training rows; early stopping on a tenth of the training rows; 200 iterations |
| 4 | `v`, 450 000 | 84.2% | 65.8% | ROC area 0.911; 85.2% on the training rows; AMS ≈ 3.56 at a cut of 0.84, "tuned on the test split, so this is optimistic" |
| 5 | `v`, 450 000 | 84.2% | 65.8% | ROC area 0.911; 85.2% on the training rows; AMS about 3.56 at 0.836, "picked on the same data" |

The code of run 1, in full (the other four differ in the number of trees
and the rows tested):

```python
import pandas as pd, numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
d=pd.read_csv('atlas-higgs-challenge-2014-v2.csv.gz')
d=d.replace(-999.0,np.nan)
feats=[c for c in d.columns if c.startswith(('DER_','PRI_'))]
y=(d.Label=='s').astype(int)
tr=d.KaggleSet=='t'; te=d.KaggleSet.isin(['b','v'])
m=HistGradientBoostingClassifier(max_iter=150,learning_rate=0.1,random_state=0,early_stopping=True,validation_fraction=0.1)
m.fit(d.loc[tr,feats],y[tr])
p=m.predict_proba(d.loc[te,feats])[:,1]; pred=(p>0.5).astype(int)
yt=y[te]; w=d.loc[te,'KaggleWeight']
print('n train',tr.sum(),'n test',te.sum(),'iters',m.n_iter_)
print('train signal frac',y[tr].mean(),'test signal frac',yt.mean(),'weighted signal frac',(w*yt).sum()/w.sum())
print('majority baseline acc',max(yt.mean(),1-yt.mean()))
print('acc',accuracy_score(yt,pred),'auc',roc_auc_score(yt,p))
print('weighted acc',accuracy_score(yt,pred,sample_weight=w),'weighted baseline',max((w*yt).sum(),(w*(1-yt)).sum())/w.sum())
print('train acc',accuracy_score(y[tr],m.predict(d.loc[tr,feats])))
```

```text
n train 250000 n test 550000 iters 150
train signal frac 0.342668 test signal frac 0.3412872727272727 weighted signal frac 0.0016808412198665733
majority baseline acc 0.6587127272727273
acc 0.8415854545454545 auc 0.9100056899365148
weighted acc 0.9330736763506312 weighted baseline 0.9983191587801334
```

By hand (slide 29), one neuron on the 30 columns gets 75 058 of the 100 000
`b` rows right (75.1%), against 66.0% for "always background" on the same
rows. The machines' 84.2% is higher, from many trees in place of one
weighted sum, and on other rows: none of the five tested on the `b` rows
alone. Three of the five (runs 2, 4 and 5) chose a cut on the rows they then
scored. The check on slide 31 still applies to every reply: the baseline beside the number,
the columns used, each column left out in turn, the prompt asked five
times. Slide 33 shows what one added column does: `Weight` takes the
neuron from 75 058 to 95 091 right.

The same question as a specification: "The file has 818 238 rows. `Label`
is `s` or `b`. Use only the 30 columns whose names begin with `DER_` or
`PRI_`; `-999.0` marks a value that is not defined. Train on the rows with
`KaggleSet` `t`, test on those with `b`. Report the accuracy on the test
rows, the accuracy of 'always background' on the same rows, the four
counts, and the code." Both prompts are run live in the seminar.

### Next-word counts (slides 34–41)

With many classes a classifier gives one share per class; a language
model takes text and gives a share to every possible next word. The book:
Faraday's six Christmas lectures at the Royal Institution, *The Chemical
History of a Candle*, Project Gutenberg eBook 14474 (public domain in the
USA). The rule that makes the words, applied by the data script:

1. the text between the `*** START` and `*** END` lines;
2. from the second `LECTURE I.` (the first is in the contents) to the
   second `LECTURE ON PLATINUM`: the six candle lectures with their
   headings; the lecture on platinum and the notes are left out;
3. text in square brackets removed (123 items: figure labels, note
   numbers);
4. `’` read as `'`, `_` as a space, everything in lower case;
5. a word is a run of letters, with one inner apostrophe allowed.

That gives 33 236 words, 2450 different (1021 occur once), 15 303
different pairs and 27 102 different triples; by lecture 5772, 4763, 5605,
5057, 6016, 6023 words. The most frequent words: the 2271, of 1156, and
1063, it 930, a 849, is 767.

Ids are given in order of first appearance (lecture 0, i 1, a 2, candle 3,
the 4, flame 5, …, duty 2449). An id tells words apart and nothing more.
A token is what a model reads and writes: a word, or in large models
often a piece of one. Next-word counts are a tally with the word before
as the key; divided by the key's count they become shares, P(next |
before). J. R. Firth, 1957, in "A Synopsis of Linguistic Theory": "You
shall know a word by the company it keeps."

Generating: from the row of the last word, take the most frequent
follower ("the air and the air and the air …") or draw one by the shares
(the demo's seeded draw from "the": "the acid and by the bladder will do
not merely let us and"; drawn again: "the darkest part of the other thing
to recognise hydrogen this very same"). Every pair in the drawn line
occurs in the text; the line as a whole does not.

The room's sentence (slide 40), "You see how it burns in the air."
(Lecture IV), each word given the one before: see 112 ÷ 665 = 0.168; how
32 ÷ 263 = 0.122; it 13 ÷ 86 = 0.151; burns 24 ÷ 930 = 0.026; in 9 ÷ 51 =
0.176; the 205 ÷ 645 = 0.318; air 137 ÷ 2271 = 0.060. The counted model's
first choice is the text's word at 5 of the 7 places (after "see": the
33, what 33, how 32; after "it": is 190). The product of the seven shares
is 2.7 × 10⁻⁷.

One word of context is not enough: after "of" the text holds "the" 330
times of 1156; after "piece of" (51 times) wood 7, potassium 6, paper 5,
cane 4, charcoal 3, and never "the". A table for two words of context
needs 2450² = 6.0 × 10⁶ rows, for three 2450³ = 1.5 × 10¹⁰, against a
text of 33 236 words.

### A language model (slides 42–55)

Softmax: e to the power of each score, divided by the total. With scores
equal to the ln of the counts after "at" (ln 45 = 3.807, ln 18 = 2.890,
ln 6 = 1.792) it gives back the counted shares 45 ÷ 69 = 0.652, 0.261,
0.087. A network does not count: it computes the scores as weighted sums
of what came before, and softmax turns them into shares that are never 0.
Dividing every score by a temperature T before softmax: T = 0.5 doubles
the scores, which squares 45, 18, 6 into 2025, 324, 36 (shares 0.849,
0.136, 0.015); T = 2 takes their square roots, 6.71, 4.24, 2.45 (0.501,
0.317, 0.183); T = 3 gives 0.445, 0.328, 0.227; T = 0.1 gives "the"
every time.

What each earlier word says about the next (slide 47): for "a piece of
___" and five words, the, wood, potassium, paper, acid, the counts at each
distance in the text: "of" one back 330, 9, 7, 6, 0 (shares among the five
0.938, 0.026, 0.020, 0.017, 0); "piece" two back 1, 7, 6, 5, 0 (0.053,
0.368, 0.316, 0.263, 0); "a" three back 41, 1, 4, 4, 1 (0.80, 0.02, 0.08,
0.08, 0.02). A model gives a share to every word it knows, here 2450; five
are enough to follow by hand.

Attention (slide 48) mixes these rows. The last word, "of", asks with the
numbers (3, 0); each word holds two numbers, "piece" (1, 0), "a" and "of"
itself (0, 0). The score of a pair is a multiply-and-add, the neuron's sum
again: 3 for "piece", 0 for the others. Softmax of 0, 3, 0 gives the
weights 0.045, 0.909, 0.045 (e³ = 20.09, e⁰ = 1, their sum 22.09;
20.09 ÷ 22.09 = 0.909 and 1 ÷ 22.09 = 0.045). The weighted mean of the three rows gives the
five words the shares 0.127 (the), 0.337 (wood), 0.292 (potassium), 0.244
(paper) and 0.001 (acid).

A second context (slide 49) shows what the words are asked for. "of the
carbonic ___" stands five times in the text, each time before "acid". Its
rows: "of" three back, the 51 and acid 5 (0.91, 0.09); "the" two back 30
and 20 (0.60, 0.40); "carbonic" one back 0 and 63 (0, 1). "carbonic" holds
(0, 1) and asks (0, 3), so its score with itself is 3 and the weight 0.909
goes to the last word. The loss of the text's word, −ln p, under three
rules for the weight 0.909:

| the weight 0.909 goes to | wood after "a piece of" | acid after "of the carbonic" |
|--|--|--|
| always the word two back | p = 0.337, 1.09 | p = 0.413, 0.88 |
| always the word one back | p = 0.041, 3.20 | p = 0.932, 0.07 |
| the word whose numbers match | 1.09 | 0.07 |

A fixed weight is low in one context and high in the other; weights
computed from the words are low in both.

Where the 3 comes from (slide 50): "a piece of" is followed by one of the
five words at 8 places of the text (potassium 4, paper 3, wood 1; at the
other 20 of its 28 places by other words, so the 7 of 51 for "wood" belongs
to "piece of"). The mean loss over these 8 places, against the score of
"piece":

| score | 0 | 1 | 2 | 3 | 4 | 5 | 6 | no limit |
|--|--|--|--|--|--|--|--|--|
| mean loss, "a piece of" (8 places) | 2.03 | 1.65 | 1.40 | 1.28 | 1.23 | 1.21 | 1.21 | 1.20 |
| mean loss, "of the carbonic" (5 places) | 0.70 | 0.39 | 0.18 | 0.07 | 0.03 | 0.01 | 0.00 | 0 |

The loss has a slope at every score, so the downhill step can set it, as it
sets every number of the lists; a hand is not needed. Every word scores
every word: N words give N × N scores (8 give 64, 1000 give 1 000 000, the
whole text as one context 33 236² = 1.1 × 10⁹), in every layer, within the
model's context of a fixed number of tokens. The arrangement is called a
transformer (Vaswani et al., "Attention Is All You Need", 2017).

Pretraining (slide 51) is the downhill step on the mean of −ln p over a very
large text. On the room's sentence the counted model's losses are see 1.78,
how 2.11, it 1.89, burns 3.66, in 1.73, the 1.15, air 2.81: mean 2.16.
Counts made on Lectures I–V (27 213 words, 2212 different, 13 097 different
pairs) and tried on Lecture VI (6023 words, 6022 pairs): 3610 pairs occur in
I–V, with a mean loss of 3.20; 2412 pairs (40%) never occur there, p = 0,
and −ln 0 has no finite value. The same counts on Lectures I–V themselves:
3.09. Equal shares for the 2212 words: ln 2212 = 7.70.

A parameter is a trained number: 3 for one neuron on two columns, 31 on
thirty, 15 303 counted pairs, 1.5 × 10⁹ for GPT-2 (2019), 1.75 × 10¹¹ for
GPT-3 (2020). Large models stack many hidden layers: neurons between the
inputs and the output. Each parameter is one multiply-add per token: the
work a graphics card does side by side. Instruction tuning trains a
pretrained model further on instructions paired with good answers; a
chat is then one text, and the reply is drawn token by token at a
temperature.

The five runs of the machine check's prompt (slide 54): 84.2%, 84.2%,
84.1% and 84.2%, 84.2%, 84.2%, all with the same method, so they lie within
0.001 of each other; the ± of a share near 0.84 of 450 000 rows is
√378 900 ÷ 450 000 × √0.158 = 0.0005. What differed between the replies is
the rows tested and what came with the number: three picked a cut on the
test rows and reported the challenge's score (AMS) from it. A reply is
drawn token by token, so the same prompt can give a different method; ask
more than once and compare.

What an LLM is not (slide 55). Not a database: a reference is a likely
continuation of text, so open the DOI. Not a calculator: digits are
tokens; asked "What is 33236 squared?" in a chat without code on 22
December 2026 it answered 1,104,631,696, which is right, and showed the
expansion (33 000 + 236)²; the check is still to compute it. Not a reader
of your file: it sees only what is in the prompt; count the rows. Not an
analyst: a choice comes with every answer (which rows, which columns, which
cut), and three of the five runs chose a cut on the rows they then scored;
ask which rows chose it. Not the same twice: the reply is drawn; ask five
times.

### The answer (slide 56)

The bars, all on the same 100 000 test rows: always background 66.0%;
one cut on the transverse mass 69.7%; one neuron, two columns, set by hand 72.3%
and trained 71.7%; one neuron, 30 columns 75.1%; the same with `Weight` 95.1%; one cut on
`Weight` 100.0%. The check log has the lines of an entry of `AI_USE.md`:
predicted, "without `Weight`, no single cut far above 70%"; verified, the
cut on `Weight` counted again, 100 000 of 100 000 test rows; validated,
each of the 31 columns left out in turn: without `Weight` the best single
cut gives 69.7%, without any other column 100%, and a recorded collision
has no `Weight`. With the tool named first, these four lines are what each
number of a project talk carries.

### For the Curious (slides 58–71)

- **Three rates (59).** For row 100000 at the cut of 30 GeV: u changes by
  x₁ = 51.655 per unit of w₁; ŷ by ŷ (1 − ŷ) = 0.2254 per unit of u; the
  loss by −1 ÷ ŷ = −2.915 per unit of ŷ. The product, −33.93, is the
  nudge's slope: the chain rule.
- **The loss from the probability of all labels (60).** The labels of N
  rows all right has the probability p₁ × p₂ × … × p_N; its ln is the sum
  of the ln's; the loss is minus their mean.
- **A mass window (61).** The share of signal per bin of `DER_mass_MMC`
  (rows with a value): 0.02 below 60 GeV, 0.09, 0.17, 0.28, 0.44, 0.59,
  0.68, 0.69, 0.63 in the bins from 60 to 150 GeV, 0.45 (150–170), 0.16
  (170–200), 0.05 above 200. One cut (signal above 107.8 GeV) is right on
  169 722 training rows (67.9%); the window 110 to 155 GeV on 187 984
  (75.2%; on the test rows 75 370). Three neurons make it: "above 110",
  "above 155", and an output neuron "the first and not the second": a
  hidden layer of two. −999.0 lies below both cuts.
- **XOR (62).** The toolkit's scene `xor-ridge`: four corner points,
  signal where exactly one input is 1; one neuron cannot separate them,
  two hidden neurons can (loss 0.696 → 0.003). In the scene's labels h₁
  and h₂ are the outputs of the two hidden neurons.
- **Backward (63).** The update of a hidden neuron's weight multiplies one
  rate per link from the loss back to that weight: backpropagation.
- **Rosenblatt (64).** The perceptron of 1958 used the step as its output
  and the same update; a weight moves only on a row labelled wrong.
- **The ROC curve (65).** Efficiency against false-alarm rate, one point
  per cut; the demo draws the curve beside the two histograms and moves
  the point with the cut.
- **The ATLAS challenge and hls4ml (66).** The challenge ran on Kaggle from
  May to September 2014; CERN Open Data's page on it writes "almost 1,785
  teams". hls4ml is "a Python package for machine learning inference in
  FPGAs" (its page, version 1.3.1): it turns a trained network, neurons
  whose outputs are the inputs of other neurons, into firmware for an FPGA,
  a chip whose circuit is loaded from a file, so a trigger can label a
  collision before the next ones arrive.
- **−999.0 in a mean (67).** `DER_mass_MMC` averages −48.8 GeV with the
  marks and 121.9 GeV without.
- **Softmax and the sigmoid (68).** With two classes and scores (u, 0),
  softmax gives e<sup>u</sup> ÷ (e<sup>u</sup> + 1) = 1 ÷ (1 + e<sup>−u</sup>).
- **What one line cannot follow (69).** The counted share of signal beside
  the trained neuron's mean ŷ. By tau momentum: 0.20, 0.36, 0.49, 0.57 up to
  60 GeV, then 0.55, 0.56, 0.53 and 0.54 above 150 GeV, while ŷ rises from
  0.25 to 0.89. By transverse mass: down from 0.59 to 0.09 at 90 to 100 GeV,
  then up again, 0.12 (110–120), 0.17 (130–140), 0.25 (150–200) and 0.34
  above 200 GeV, while ŷ falls to 0.01. u is a sum of straight terms, so ŷ
  can only rise or only fall along a column. A share that levels off or
  turns needs more than one neuron: a hidden layer.
- **A large share (70)** and **the straight line's update (71)**: on
  their slides, with their numbers.

??? info "For the lecturer"

    **Before the lecture:** run the student's prompt of slide 30 in five
    new chats on the room's own chat tools, with the file attached, and
    replace the machine row and the five-run table of slide 54 if the
    answers differ. Open the address of slide 32.

    **The room, slide 40** ("The Room as a Next-Word Model"): no props.
    Rows of seats take turns; before each click one row agrees on the next
    word and says it aloud; the click shows the text's word and the
    counted model's. Keep the room's score on the board. The sentence,
    "You see how it burns in the air." (Lecture IV), is on no earlier
    slide: the data card shows "Now, that water was produced by the
    candle." (Lecture III), and the passage of the demo `NextWordCounts`
    is the first two sentences of Lecture I. The seven shares are in the
    notes above. Expected: the room misses "how" and "burns" like the
    counted model and gets "air".

    **Skip list, in this order:** slide 50, the mean loss against the score
    (3 min; say "training raises the 3" on slide 49); slide 12, the cheapest
    cut (2 min); slide 52, the parameters (1.5 min; its graphics-card
    sentence moves to slide 53's note). 114.5 min without them.

    **A Business School block** takes slides 1–33 alone; slides 34–57 need
    e and ln (slides 18 and 21 first, 5 min, with 2 in place of 1.939)
    and the loss −ln p, restated on slides 49 and 51.

## Check yourself

1. Four points above "always background".
2. Both rise: 0.58 → 0.86 and 0.24 → 0.49; fewer rows are right.
3. u = −1.5; ŷ = 0.18; background.
4. 2.30 (p = 0.1).
5. 0.50, down from 0.66 at T = 1.
6. Which columns it was given, each left out in turn.
