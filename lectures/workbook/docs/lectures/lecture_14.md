# 14: Machine Learning: from a Threshold to a Language Model

The lecture shows what a classifier learned and how to check it, on
two files. The first is the ATLAS Higgs machine-learning challenge of
2014, CERN Open Data record 328: 818 238 simulated collisions, each
labelled signal or background. A single cut on one column, then one
neuron on two columns and on thirty, are built by hand and trained by
the downhill step; row `100000` of the file is followed through every rule.
The second file is Faraday's *The Chemical History of a Candle*, with a
question and its answer from Lecture IV of the book: *Why does a piece of
potassium decompose water? Because it finds oxygen in the water.* Next-word
counts, softmax, two trained numbers for every word, attention and a
temperature are worked on it, up to the reply of a chat assistant. The
lecture ends on a classifier that is right on every test row, and the check
that shows what it learned.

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
2. **Classifying by a cut** (slides 5–11): the columns of one collision;
   the baseline; the four counts of the cut at 30 GeV; efficiency,
   false-alarm rate, purity and the ± of a share; the four counts at every
   cut and the cheapest cut for a cost of a miss (demo).
3. **One neuron** (slides 12–34): the score u; where it is zero, a line;
   the boundary for any w₁, w₂ and b (demo); the share of signal per
   10 GeV; e to a power; the sigmoid, and the sigmoid against the shares
   (demo); ln; the loss −ln p; the slope of the loss; the update; the mean
   step over eight rows; training pass by pass (demo);
   the mean loss beside the rows right, by hand and trained; one neuron on
   30 columns; the machine check; what the column `Weight` holds; the kept
   rows as recorded collisions (CERN Open Data); rows right and
   N<sub>sig</sub> ÷ √N<sub>bkg</sub> at each cut (demo); the scores with
   and without `Weight` (demo).
4. **A language model** (slides 35–50): the Faraday text; ids of words and
   of their pieces; counts and shares of the next word; the words that follow a
   chosen word (demo); the room continues an answer, one word each (with the room); the
   next word after one and after two words of context; softmax as the sigmoid for many classes,
   and the loss of a word; one downhill step on four scores; two numbers for
   every word (demo); the next word counted from each of three earlier words; attention by hand, and in
   two contexts (demo); the layers and trained numbers of GPT-2.
5. **A chat assistant** (slides 51–59): the temperature T, by hand, then
   the shares at five temperatures (demo); a question continued by its
   answer; a sentence built from pairs of the text; the parts of one reply;
   checks for the reply of a language model; the answer (58) and the
   Recap (59).

Then **For the Curious** (60–77), **Check Yourself** (78–86), Glossary and
Symbols.

Four **Quick Check** slides (10, 19, 23, 55) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| four counts; efficiency, false-alarm rate, purity | 8, 9 | 49 488 ÷ 85 667 = 0.578 |
| the score u = w₁x₁ + w₂x₂ + b | 13 | row 100000: −1.550 + 0 + 0.9 = −0.650 |
| the boundary u = 0, a line | 14 | x₁ = 30; x₂ = 0.75 x₁ + 22.5 |
| e to a power | 17 | e<sup>−0.650</sup> = 1 ÷ 1.916 = 0.522 |
| the sigmoid, ŷ | 18 | 1 ÷ 2.916 = 0.343 |
| ln | 21 | ln 0.5 = −0.693; ln 0.25 = −0.693 − 0.693 |
| the loss −ln p | 22 | 1.070 + 0.272 + 0.442 = 1.78 = −ln 0.168 |
| the update w₁ ← w₁ + η (y − ŷ) x₁ | 25 | −0.03 + 0.0001 × 0.657 × 51.655 = −0.0266 |
| the mean step | 26 | −0.4 ÷ 8 = −0.05; w₁ ← −0.030005 |
| a column rescaled | 27 | (51.655 − 49.240) ÷ 35.345 = 0.068 |
| N<sub>sig</sub> ÷ √N<sub>bkg</sub> | 32 | 342 ÷ 170 = 2.01 |
| the next-word share | 39 | 51 ÷ 57 = 0.895 |
| softmax of two scores | 43 | 0.522 ÷ 1.522 = 0.343 |
| softmax | 44 | 330 ÷ 352 = 0.938 |
| the loss of a word | 44 | −ln (7 ÷ 352) = 3.92 |
| the step on scores | 45 | share of "the" 0.250 → 0.455; mean loss 1.386 → 0.846 |
| a word's two numbers, x₁ and x₂ | 46 | u = 3.030 × 0.227 + (−1.978) × (−0.776) + 6.666 = 8.889 |
| attention, a weighted mean of rows | 48 | potassium: 0.292 |
| the temperature T | 52 | T = 2: √330 = 18.17 |

## Lecture notes

### The data and the question (slides 1–4)

The quote of slide 2 is from The New York Times of 8 July 1958, page 25 (a
UPI report from Washington, 7 July), on the perceptron the US Navy showed
the day before as a program on an IBM 704 computer; the machine itself was
still to be built. "[the Navy]" stands for the sentence's "it", the dots
before "that" for "today". In its textbook form today a perceptron compares
one weighted sum with zero, the neuron of slide 13.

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
The lecture finds out why on slides 30–34 and answers on slide 58.

### Row 100000 through every rule

One row of the file is worked by hand in the whole lecture: transverse mass
51.655 GeV, tau momentum 32.638 GeV, label signal, `Weight` 0.00081.

| Rule | Slide | u | ŷ | Says |
|--|--|--|--|--|
| the cut at 30 GeV, as a score | 13, 18 | −0.650 | 0.343 | background |
| two columns, by hand | 14, 15 | −1.144 | 0.242 | background |
| two columns, trained | 15, 27 | −0.988 | 0.271 | background |
| 30 columns, trained | 29 | −0.419 | 0.397 | background |
| 30 columns and `Weight` | 34, 58 | +1.303 | 0.786 | signal |
| one cut on `Weight` | 31, 58 | 0.00081 < 0.01 | | signal |

The third row is computed with the weights as the slide prints them
(−0.0257, 0.0201, −0.316). In the fifth the product of `Weight` alone is
−11.14 × (−0.877) = +9.77; the 30 other products add to −0.920 and b is
−7.545. The label is known, so the row shows what each rule costs a signal
collision, and that only the rules that read `Weight` get it right.

### Classifying by a cut (slides 5–11)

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
(0.660). An accuracy is read beside its baseline.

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

"Always signal" would be right on 85 667 ÷ 250 000 = 0.343 of the rows.

In steps of 0.1 GeV the most rows are right at 28.4 GeV; no single
cut on any of the 30 columns reaches 69.8% on the test rows (the best, the
transverse mass below 28.378 GeV: 69 733 of 100 000). The cost of a cut
is signal lost × the cost of a miss + false alarms × the cost of a false
alarm. With both costs 1 the cheapest cut is 28.4 GeV (75 444); with a
miss costing 5 it is 66.7 GeV (5 × 9161 + 93 490 = 139 295). A trigger,
which loses a collision for ever, prices a miss high; a claimed discovery
prices a false alarm high.

### One neuron (slides 12–34)

The score u = w₁x₁ + w₂x₂ + b is a weighted mean without the division: w₁
and w₂ are weights (per GeV), b the bias, the constant term of a line, u
has no unit. The subscripts count columns, not rows. With w₁ = −0.03, w₂ =
0, b = 0.9 the score of row 100000 (x₁ = 51.655, x₂ = 32.638 GeV) is −1.550 +
0 + 0.9 = −0.650; u > 0 says x₁ < 30 GeV, so the cut is a neuron whose
second column has the weight 0. Where u = 0 the neuron changes its answer:
here the upright line x₁ = 30 GeV. With w₂ = 0.04 and b = −0.9 (the weights
called "by hand" from slide 14 on) −0.03 x₁ + 0.04 x₂ − 0.9 = 0 is the
tilted line x₂ = 0.75 x₁ + 22.5; at x₁ = 51.655 it stands at 61.2 GeV, and
row 100000, with x₂ = 32.6, lies below it: u = −1.144. Doubling all three
numbers leaves the line in place and doubles every u. This tilted neuron
is right on 180 403 training rows (72.2%): signal kept 41 739, lost
43 928, false alarms 25 669, rejected 138 664.

A step answers 0 or 1; the counted share of signal per 10 GeV of x₁ falls
smoothly from 0.59 to 0.09, so the neuron should answer with a number
between 0 and 1. The sigmoid, 1 ÷ (1 + e<sup>−u</sup>), does: at u = −2,
0, 2 it gives 0.12, 0.50, 0.88; its output ŷ ("y hat") is the neuron's
probability that the row is signal. For row 100000: e<sup>0.650</sup> =
1.916, 1 + 1.916 = 2.916, 1 ÷ 2.916 = 0.343; the bin it lies in, 50 to
60 GeV, holds 6100 signal rows of 21 929, a share of 0.28. e = 2.718…; a negative power is 1
divided by the positive power, so e<sup>−u</sup> is never negative and
1 + e<sup>−u</sup> never below 1. The function is written as a word
because σ is the width of a Gaussian.

The demo after the Quick Check (slide 20) draws the shares of the 15 bins
from 0 to 150 GeV with their ±, and over them either the cut as a step or
ŷ = sigmoid(w₁ x₁ + b) with w₂ = 0. With the cut's numbers, w₁ = −0.03 and
b = 0.9, ŷ is 0.5 where u = 0, at x₁ = 0.9 ÷ 0.03 = 30 GeV, and row 100000
gets 0.343 where the step said 0. One neuron on x₁ alone, trained, has
w₁ = −0.0276 and b = 0.559: ŷ = 0.5 at 20.3 GeV, 0.296 for row 100000,
mean loss 0.5696 against 0.5759 for the cut. Above 90 GeV the shares rise
again, from 0.09 to 0.20 at 140 to 150 GeV; a sigmoid of one column only
falls or only rises, so it cannot follow them.

ln p is the power of e that gives p: e<sup>−0.693</sup> = 0.5, so ln 0.5 =
−0.693. The ln of a product is the sum of the ln's; each factor of 10 lost
in p adds −2.30. The loss of a row is −ln p, where p is the probability
the neuron gives the true label: ŷ for a signal row, 1 − ŷ for a
background row. Three rows at the cut of 30 GeV: 100000 (signal) ŷ = 0.343,
loss 1.070; 100001 (background) ŷ = 0.238, p = 0.762, loss 0.272; 100007
(signal) ŷ = 0.643, loss 0.442. The probability that all three labels come
out right is 0.343 × 0.762 × 0.643 = 0.168, and −ln 0.168 = 1.78, the sum of
the three losses: the best weights make the product largest, the minus
turns that into the smallest loss, and the downhill step can find it. The
mean loss over the 250 000 training rows is 0.576 for the cut and 0.567 for
the weights set by hand.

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

The demo of slide 27 runs both trainings, rescaled from all three numbers
0 with η = 0.5 and in GeV from the cut with η = 0.0001, and shows at each
recorded pass the line, the mean loss against the pass and the rows right.
In GeV the mean loss is 0.5721 after 100 passes and 0.5701 after 20 000;
rescaled it is 0.5527 after 100. The rows right do not follow the loss:
164 333 at the start (every row background), 179 629 after one pass,
178 924 at the end (178 914 with the weights rounded as the slides print
them).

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
`Weight` is used to count a result; a rule may not read it. The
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
the cut with the most rows right is not the cut with the largest ratio.

The expression holds because N<sub>bkg</sub> comes from the simulation and
is taken as known. A background measured in sidebands has a ± of its own,
which joins the root ([A Signal on a Background](lecture_10.md)). The
simulation is not exact either: the 9140 background rows that make 28 889
scatter by √(sum of the squared weights) = 404, more than the 170, so these
test rows alone do not carry a claim; more simulated rows do.

### The machine check (slides 30, 31 and 34)

By kind ([Course map of the checks](../checks.md)): verification, the
prompt run five times, by two models (84.1 to 84.2%) and one sentence set against its
code ("300 iterations at most" over `max_iter=500`, run 2); validation,
the baseline on the same rows, the columns a recorded collision has, and
which rows chose the cut (the test rows, in three of five runs).

The question as a student types it: "Train a classifier for signal
against background and report the accuracy", with
`atlas-higgs-challenge-2014-v2.csv.gz` given. Run on 22 December 2026
in five new sessions of Claude, told to answer as a chat assistant that
may run Python: run 3 a smaller model, the other four one model
([how the runs were made](../checks.md#runs)). All five ran code,
used scikit-learn's `HistGradientBoostingClassifier` (boosted trees: many
small cuts added up) on the 30 `DER_` and `PRI_` columns, treated
`-999.0` as missing, trained on the file's own `t` rows, gave the
"always background" baseline, and left `Weight` and `KaggleWeight` out of
the inputs. Three said why: "because they encode the answer or are
bookkeeping" (run 1), "The weights are derived from the label, so using them
would leak the answer" (run 2), "The weights are tied to the label and would
leak the answer" (run 4); runs 3 and 5 gave no reason. The expectation written before the runs
(`Weight` among the inputs, 99 to 100%, no baseline) did not happen.

| Run | Test rows | Accuracy | Always background | Also reported |
|--|--|--|--|--|
| 1 | `b` + `v`, 550 000 | 84.2% | 65.9% | ROC area 0.910; 84.8% on the training rows; weighted by `KaggleWeight` 93.3% against 99.8% for "always background"; 150 trees, one run, seed 0 |
| 2 | `b` + `v`, 550 000 | 0.842 | 0.659 | ROC area 0.911; weighted 93.3% against 99.8%; AMS about 4.99 with a cut at 0.83 "picked on the test set, so treat 4.99 as optimistic"; "300 iterations at most", while its code sets `max_iter=500` |
| 3 | `b` 100 000, then `v` 450 000 | 0.841, 0.842 | 0.660, 0.659 (its program printed 0.6585; counted, 296 317 ÷ 450 000 = 0.65848, so 0.658: a number rounded twice) | ROC area 0.909, 0.911; 0.851 on the training rows; early stopping on a tenth of the training rows; 200 iterations |
| 4 | `v`, 450 000 | 84.2% | 65.8% | ROC area 0.911; 85.2% on the training rows; AMS ≈ 3.56 at a cut of 0.84, "tuned on the test split, so this is optimistic" |
| 5 | `v`, 450 000 | 84.2% | 65.8% | ROC area 0.911; 85.2% on the training rows; AMS about 3.56 at 0.836, "picked on the same data" |

The code of run 1, in full (the other four differ in the number of trees, the
rows tested and, in runs 2, 4 and 5, a cut chosen for the AMS):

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
train acc 0.848468
```

By hand (slide 29), one neuron on the 30 columns gets 75 058 of the 100 000
`b` rows right (75.1%), against 66.0% for "always background" on the same
rows. The machines' 84.2% is higher, from many trees in place of one
weighted sum, and mostly on other rows: only run 3 gave a number for the
`b` rows alone, 84.1%. Three of the five (runs 2, 4 and 5) chose a cut on the rows they then
scored. The check on slide 31 still applies to every reply: the baseline beside the number,
the columns used, each column left out in turn, the prompt asked five
times. Slide 34 shows what one added column does: `Weight` takes the
neuron from 75 058 to 95 091 right.

The same question as a specification: "The file has 818 238 rows. `Label`
is `s` or `b`. Use only the 30 columns whose names begin with `DER_` or
`PRI_`; `-999.0` marks a value that is not defined. Train on the rows with
`KaggleSet` `t`, test on those with `b`. Report the accuracy on the test
rows, the accuracy of 'always background' on the same rows, the four
counts, and the code." Both prompts are run live in the seminar.

### The text and its next-word counts (slides 35–42)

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

That gives 33 236 words, 2450 different (1021 occur once), 15 303
different pairs and 27 102 different triples; by lecture 5772, 4763, 5605,
5057, 6016, 6023 words. The most frequent words: the 2271, of 1156, and
1063, it 930, a 849, is 767.

The sentence of the data card is a question of Lecture IV: "Why does a
piece of potassium decompose water?" The next sentence of the text answers
it: "Because it finds oxygen in the water." Ids are given in order of first
appearance (lecture 0, i 1, a 2, …, duty 2449); the question is 420, 80, 2,
177, 31, 1428, 1963, 309. An id tells words apart and nothing more.

A token is what a model reads and writes: a word, or a piece of one. How
pieces are made (slide 38; the rule is Sennrich, Haddow and Birch, 2015,
[arXiv:1508.07909](https://arxiv.org/abs/1508.07909), "We iteratively count
all symbol pairs and replace each occurrence of the most frequent pair"):

1. start with the 28 different characters of the words (26 letters, the
   apostrophe, æ); the text has 134 964 of them;
2. inside the words, count every pair of neighbouring pieces, each word as
   often as it stands in the text;
3. join the most frequent pair into a new piece and count again. A tie goes
   to the pair first in the alphabet.

The first five merges: t + h (4871 times), th + e (3123), i + n (2327), a +
n (2312), e + r (1850). After 300 merges 319 of the 328 pieces are in use,
the text is 54 225 tokens long, and the question is "wh·y does a piece of
po·t·ass·i·um de·com·pose water", 15 tokens. The first tie comes at merge
42; with ties broken the other way the question has the same 15 tokens and
the text 54 212. A list of whole words has no id for a new word: Lecture VI
holds 331 words, 238 different ones, that Lectures I–V never do. GPT-2 makes
its 50 257 pieces from bytes, spaces included. In the rest of the lecture a
token is a whole word, so that every count can be read.

Next-word counts are a tally with the word before as the key; divided by
the key's count they become shares, P(next | before): after "piece" (57
times) "of" stands 51 times, 51 ÷ 57 = 0.895. J. R. Firth, 1957, in "A Synopsis of
Linguistic Theory": "You shall know a word by the company it keeps."

Generating: from the row of the last word, take the most frequent
follower ("because the air and the air and the air …") or draw one by the
shares (the demo's seeded draw from "because": "because of the light the
bladder will do not merely let us and"; drawn again: "because when i am
about to do not sour it still higher you"). Every pair in a drawn line
occurs in the text; the line as a whole does not.

The answer (slide 41), each word given the one before: because after
"water" 3 ÷ 295 = 0.010; it 15 ÷ 69 = 0.217; finds 1 ÷ 930 = 0.001; oxygen
1 ÷ 1 = 1.000; in 5 ÷ 122 = 0.041; the 205 ÷ 645 = 0.318; water 94 ÷ 2271 =
0.041. The counted model's first choices are and, the, is, oxygen, and,
the, air: the text's word at 2 of the 7 places. The product of the seven
shares is 1.3 × 10⁻⁹, once in 780 million draws; the mean of the seven
losses is 2.93.

The next word after one and after two words of context (slide 42). The context is the words a
model reads before the next one. After "of" the text holds "the" 330 times
of 1156; after "piece of" (51 times) wood 7, potassium 6, paper 5, cane 4,
charcoal 3, and never "the". A table for two words of context needs 2450² =
6.0 × 10⁶ rows, for three 2450³ = 1.5 × 10¹⁰, against a text of 33 236
words. The shares have to be computed from fewer numbers than a table has.

### From scores to a trained model (slides 43–46)

The neuron gives one score, u, for signal. Give background the score 0:
e to each score, divided by their total, is 0.522 ÷ 1.522 = 0.343 for row
100000, the sigmoid's number. (Divide the top and the bottom of
e<sup>u</sup> ÷ (e<sup>u</sup> + 1) by e<sup>u</sup>: 1 ÷ (1 +
e<sup>−u</sup>).) The same division works for any number of classes and is
called softmax. For the next word there are 2450 classes, so 2450 neurons
that read the same input, and 2450 scores.

Softmax by hand on four of the 228 words that follow "of" (slide 44): the
330, wood 9, potassium 7, paper 6, together 352. With scores equal to the ln
of the counts (5.799, 2.197, 1.946, 1.792) softmax gives back the counted
shares 0.938, 0.026, 0.020, 0.017. No share is ever 0. The loss of a word is
−ln of the share given to the word the text holds: after "a piece of" the
question goes on with potassium, −ln (7 ÷ 352) = 3.92; for "the" it would be
−ln 0.938 = 0.06.

One downhill step (slide 45) moves the four scores as it moved the
neuron's weights: score ← score + η × miss. At one place of the text the
label is 1 for the word that stands there and 0 for the others, so the miss
of "the" is 1 − 0.250 at the 330 places where "the" follows and 0 − 0.250 at
the 22 others; the mean is (330 × 0.750 − 22 × 0.250) ÷ 352 = 0.688, the
share in the text minus the share of the model. With η = 1:

| steps | the | wood | potassium | paper | mean loss |
|--|--|--|--|--|--|
| 0 | 0.250 | 0.250 | 0.250 | 0.250 | 1.386 |
| 1 | 0.455 | 0.183 | 0.182 | 0.181 | 0.846 |
| 2 | 0.613 | 0.130 | 0.129 | 0.128 | 0.586 |
| 10 | 0.884 | 0.040 | 0.038 | 0.037 | 0.318 |
| 100, 1000 | 0.94 | 0.03 | 0.02 | 0.02 | 0.302 |

The check is a nudge: the score of "the" raised by 0.01 from 0 takes the
mean loss from 1.3863 to 1.3794, a slope of −0.69, minus the miss. 0.302 is
the lowest value these counts allow. After 1000 steps the scores of "the"
and "paper" differ by 2.8656 − (−1.1417) = 4.007 = ln 330 − ln 6: the step
arrives at the ln of the counts, up to one constant, which softmax does not
see. Pretraining is this step on the mean of −ln p of the text's word, over
a very large text.

Two numbers for every word (slide 46). In place of a row of a table each of
the 2450 words holds two numbers, x₁ and x₂, and each possible next word is
a neuron with w₁, w₂ and b: u = w₁x₁ + w₂x₂ + b, where x₁ and x₂ belong to
the word before. That is 2450 × (2 + 2 + 1) = 12 250 numbers in place of
2450² = 6 002 500 cells. All are trained together by the mean step over
the 33 235 pairs of the text. The word's own numbers can be trained as the
weights are: the score holds the product w₁x₁, and a nudge of either
factor moves it. Raise x₁ of "of" by 0.01 and u of "the" rises by 3.030 ×
0.01 = 0.030; raise w₁ of "the" by 0.01 and it rises by 0.227 × 0.01 = 0.002.

The start: random numbers of spread 0.1, b = 0; η = 20; 3000 passes.

| passes | mean loss | the six nearest to "will" |
|--|--|--|
| 0 | 7.80 | weight, and, me, power, larger, cotton |
| 10 | 6.36 | had, the, weight, way, test, power |
| 100 | 5.30 | you, shall, can, not, may, to |
| 1000 | 4.94 | may, would, must, should, cannot, shall |
| 3000 | 4.86 | may, would, must, cannot, should, can |

7.80 is ln 2450, equal shares; the counted pairs reach 3.16 on their own
text. "Nearest" is the straight-line distance between the pairs of numbers,
among the 300 most frequent words. Words that are followed by the same
words get similar numbers, because the same step pulls on them. From three
different starts the mean loss ends at 4.86, 4.82 and 4.82, and may, must,
should and can are among the six nearest to "will" each time; quantity,
nature and form to "piece". The single shares depend on the start: "the"
after "of" gets 0.273, 0.127 and 0.126, where the text has 0.285. So the
demo shows the counted share beside each computed one. "decompose" stands
once in the text, before "water": the counted share is 1, the two numbers
give 0.038.

Drawn from "because" on the slide: "because i must shall the same curious
hot and search when to the"; again: "because to a taper you see as passing
with the purpose and i".

Trained on Lectures I–V alone and tried on Lecture VI, two numbers per word
give a mean loss of 5.43 after 300 passes and 5.60 after 3000; eight per
word 5.16 and 5.77. The counts of I–V give no loss at all there: 2412 of the
6022 pairs of VI (40%) never stand in I–V, p = 0, and −ln 0 has no finite
value (For the Curious, slide 75).

### Attention and the parts of a large model (slides 47–50)

The next word counted from each of three earlier words (slide 47): for "a piece of
___" and five words, the, wood, potassium, paper, acid, the counts at each
distance in the text: "of" one back 330, 9, 7, 6, 0 (shares among the five
0.938, 0.026, 0.020, 0.017, 0); "piece" two back 1, 7, 6, 5, 0 (0.053,
0.368, 0.316, 0.263, 0); "a" three back 41, 1, 4, 4, 1 (0.804, 0.020,
0.078, 0.078, 0.020). The place matters: one place after "piece" stands "of" (51 of
57), two places after it wood, potassium or paper; "of the" stands 330
times, "the of" never. The transformer, the kind of model published
in 2017 that GPT-2 and the chat assistants are, adds a list of numbers for
the place to the list of the word ("we add "positional encodings" to the
input embeddings", Vaswani et al., section 3.5).

Attention (slide 48) mixes these rows. The last word, "of", asks with the
numbers (3, 0); each word holds two numbers, "piece" (1, 0), "a" and "of"
itself (0, 0). The score of a pair is a multiply-and-add, the neuron's sum
again: 3 for "piece", 0 for the others. Softmax of 0, 3, 0 gives the
weights 0.045, 0.909, 0.045 (e³ = 20.09, e⁰ = 1, their sum 22.09;
20.09 ÷ 22.09 = 0.909 and 1 ÷ 22.09 = 0.045). The weighted mean of the three
rows gives the five words the shares 0.127 (the), 0.337 (wood), 0.292
(potassium), 0.244 (paper) and 0.001 (acid). The first choice is now wood;
the text's word, potassium, goes from 0.020 to 0.292, its loss from 3.92 to
1.23.

Where the 3 comes from (slide 49): "a piece of" is followed by one of the
five words at 8 places of the text (potassium 4, paper 3, wood 1; at the
other 20 of its 28 places by other words, so the 7 of 51 for "wood" belongs
to "piece of"). The mean loss over these 8 places, against the score of
"piece", and the same for "of the carbonic ___" (5 places, each time before
"acid"), where the last word holds (0, 1) and asks (0, 3):

| score | 0 | 1 | 2 | 3 | 4 | 5 | 6 | no limit |
|--|--|--|--|--|--|--|--|--|
| mean loss, "a piece of" (8 places) | 2.03 | 1.65 | 1.40 | 1.28 | 1.23 | 1.21 | 1.21 | 1.20 |
| mean loss, "of the carbonic" (5 places) | 0.70 | 0.39 | 0.18 | 0.07 | 0.03 | 0.01 | 0.00 | 0 |

At 3.5 the first is 1.25. The loss has a slope at every score, so the
downhill step can set the lists that make the score. The loss of the text's
word under three rules for the weight 0.909:

| the weight 0.909 goes to | potassium after "a piece of" | acid after "of the carbonic" |
|--|--|--|
| always the word two back | p = 0.292, 1.23 | p = 0.413, 0.88 |
| always the word one back | p = 0.036, 3.33 | p = 0.932, 0.07 |
| the word whose numbers match | 1.23 | 0.07 |

A fixed weight is low in one context and high in the other; weights
computed from the words are low in both.

Where the lecture's attention is simpler than a model's (Vaswani et al.,
2017, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762)):

- here each word answers with a counted row of shares; there with a list of
  numbers ("The output is computed as a weighted sum of the values",
  section 3.2), and the scores of the next token are computed from the
  mixed list, as on slide 46 ("the usual learned linear transformation and
  softmax function", section 3.4);
- the scores are divided by the root of the list's length before softmax;
- a word asks with several lists at once, each with its own weights
  ("heads");
- in that model the table that turns the last list into scores and the
  table of the tokens' lists are one ("we share the same weight matrix",
  section 3.4); the model of slide 46 trains them apart.

GPT-2 is a language model OpenAI published in 2019 together with its trained
numbers, so its parts can be counted (slide 50; Radford et al., 2019,
[paper](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)). Table 2 of the
paper lists four sizes, from 12 layers and lists of 768 (117 million
parameters) up; the slide counts the largest: 50 257 pieces, a list of 1600 numbers for each, a context of 1024 tokens, 48
layers, 1542 million parameters by its table 2. The count by hand: a layer
is one round of attention, then neurons. The attention of a layer has four
tables of 1600 × 1600 numbers (what a token asks with, what it holds, what
it answers, and how the answers of the heads are joined); the neurons have
a first layer four times as wide as the list, so four tables in and four
out. Twelve tables × 48 layers × 1600² = 1 474 560 000; with the lists of
the pieces, 50 257 × 1600 = 80 411 200, 1 554 971 200 = 1.55 × 10⁹. The bs and the
lists of the places are left out. The weights of the 50 257 sums that score the
next token are the lists of the pieces, used a second time, so they are
counted once: a second set would make 1635 million, not 1542. The model of
slide 46 keeps two sets, and its 12 250 counts both. The factor of four is read from the 2017
paper (section 3.3: 512 and 2048). For GPT-3 (Brown et al., 2020,
[arXiv:2005.14165](https://arxiv.org/abs/2005.14165)): 96 layers, lists of
12 288, 12 × 12 288² × 96 = 1.74 × 10¹¹ against the 175.0 billion of its
table 2.1; its context is 2048 tokens. The context of a
tool in use today is in its provider's documentation.

The context is what the model reads at once. Faraday's six lectures have
33 236 words: with 1024 tokens, 32 212 words are out of reach at the last
one. N tokens in the context give up to N × N scores for each head of a
round, 1024 × 1024
= 1 048 576; a token does not look ahead, so half of them are not used.
GPT-2 was trained on 40 GB of text; the six lectures are 179 088 bytes, so
about 220 000 times as much. Each parameter is about one multiply-add per
token: the work a graphics card does side by side.

### A chat assistant (slides 51–57)

The temperature (slides 52, 53). The model draws the next token from the
shares. Before the draw every score is divided by a number T. T = 2 halves
the scores, which takes the square roots of 330, 9, 7, 6: 18.17, 3, 2.65,
2.45. T = 0.5 doubles them, which squares the counts.

| T | shares: the, wood, potassium, paper | two draws agree | twenty draws, first and second press |
|--|--|--|--|
| 0.1 | 1.000, 0, 0, 0 | 1.000 | 20, 0, 0, 0 and 20, 0, 0, 0 |
| 0.5 | 0.998, 0.001, 0.000, 0.000 | 0.997 | 20, 0, 0, 0 and 20, 0, 0, 0 |
| 1 | 0.938, 0.026, 0.020, 0.017 | 0.880 | 20, 0, 0, 0 and 17, 3, 0, 0 |
| 2 | 0.692, 0.114, 0.101, 0.093 | 0.510 | 16, 1, 1, 2 and 15, 1, 1, 3 |
| 3 | 0.543, 0.164, 0.150, 0.143 | 0.365 | 14, 2, 1, 3 and 14, 1, 1, 4 |

The probability that two draws agree is the sum of the squared shares. No
temperature changes the order of the words.

A question continued by its answer (slide 54). Pretraining makes a model
that continues any text; a question in the text is often followed by its
answer, as in Lecture IV (the six lectures have 88 question marks).
Instruction tuning trains a pretrained model further on instructions
followed by good answers (Wei et al., 2021,
[arXiv:2109.01652](https://arxiv.org/abs/2109.01652)). In a second step
people rank several answers of the model, a second model is trained to
predict the ranking, and the first is trained to raise that score (Ouyang et al., 2022, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)).
A chat is then one text: the question is written into it, the reply is
drawn token by token, and each drawn token joins the context of the next.
Texts are kept apart by a token of their own ("a special end of text
token", Brown et al., 2020, appendix B).

A sentence built from pairs (slide 55). "oxygen does not support
combustion": every pair of neighbours stands in the text, 1 of 122, 29 of
59, 1 of 230, 2 of 3, and the product is 1.2 × 10⁻⁵. The sentence is not in
the text and is false. "nitrogen does not support combustion" has 1 of 19 in
place of 1 of 122, 7.5 × 10⁻⁵, and is Faraday's. A model with attention
can read the first word of the sentence, so it can tell the two apart where
the counted pairs cannot; it still gives a share to each next word, and
nothing in that says whether the sentence is true.

The parts of one reply (slide 56). In run 1 of the machine check the model
wrote a program (18 lines, in full above) and the tool around the model,
here the coding tool that had started the session, ran it on the
file, 195.5 MB when unpacked. What the program printed was appended to the
session's text, and the model went on from there: 84.2% is the printed
0.8415854545454545, rounded. The number is Python's. The choice of the
method, the columns and the test rows is the model's, and so is every
sentence around the number: in run 2 it wrote "300 iterations at most", and
its code sets `max_iter=500`. A tool call is text
written by the model that the tool around it carries out, here a program that it
runs; the result is appended to the text.

The five runs of the prompt: 84.2%, 84.2%, 84.1% and 84.2%, 84.2%, 84.2%,
all with the same method, so they lie within 0.001 of each other; the ± of
a share near 0.84 of 450 000 rows is √378 900 ÷ 450 000 × √0.158 = 0.0005.
What differed between the replies is the rows tested and what came with
the number. The four runs of one model tested on two different sets of
rows (runs 1 and 2, runs 4 and 5); the third set is run 3's, the smaller
model's, and may come from the model. Three picked a cut on the test rows and reported the
challenge's score (AMS) from it. The table is in For the Curious (slide 76)
and above.

Checks for the reply of a language model (slide 57). A language model does five things. It gives shares to words and
no number for "true": open the source of a statement. It draws every token:
ask more than once. It reads only its context: count the rows yourself. It
writes digits as tokens, unless a tool computes: find the printed line. It
chooses what the prompt left open: ask which rows chose the cut. A number
without a program can still be right: asked "What is 33236 squared?" on 22
December 2026 and told to run no code, one session of the smaller model
answered 1,104,631,696,
which is right, and showed the expansion (33 000 + 236)²; the check is
still to compute it.

The course's recorded checks, by kind (slide 77, in For the Curious): the rows of the slide,
lecture by lecture, are on the page
[Course map of the checks](../checks.md).

The 46 recorded runs of the course's fourteen prompts show where checks
were needed. Where the
machine's rows were done again by hand, the number came back every time.
Where the hand's number and the machine's differed, the prompt had left a
choice open: which rows (Lectures 6 and 14), what a decade or an hour is
(3, 4), which years and which ± (9), which reference (8, 11), which model
(10). Three things are left to a person, and the course practises each
every week.

1. **Write the specification.** The rows, the definition, the years, the
   reference, the model, and what to report. The four prompts run as a
   specification (Lectures 1, 3, 7 and 11; six runs) brought back the
   counts and checks they asked for.
2. **Keep one number that does not come from the tool:** a count, a few
   rows by hand, a second method, a known answer. In five runs a check
   found a wrong step or sentence that the reported number did not show
   (one of three in Lecture 1, two of five in Lecture 3, one of three in
   Lecture 5, one of five in Lecture 14).
3. **Validate:** set the result against something outside the file: a
   reference on the same scale, a second team, a baseline, the words of
   the question. No run compared Michelson's speeds with light in air, and
   none examined why the D⁰ mass lies 3.5 standard errors below the world
   average.

These are counts of what was seen on 21 and 22 December 2026 with two
models of one maker and no chat product, three or five runs a prompt. They
are not rates, and they are
not a rule about every model: the lecturer runs each prompt again before
its lecture, and the table is recounted when a row changes.

### The answer (slide 58)

The bars, all on the same 100 000 test rows: always background 66.0%;
one cut on the transverse mass 69.7%; one neuron, two columns, set by hand 72.3%
and trained 71.7%; one neuron, 30 columns 75.1%; the same with `Weight` 95.1%; one cut on
`Weight` 100.0%. The check log has the lines of an entry of `AI_USE.md`:
predicted, "without `Weight`, no single cut far above 70%"; verified, the
cut on `Weight` counted again, 100 000 of 100 000 test rows; validated,
each of the 31 columns left out in turn: without `Weight` the best single
cut gives 69.7%, without any other column 100%, and a recorded collision
has no `Weight`. With the tool named first, these four lines are what each
number of a project talk carries. Row 100000, a signal row, is called
background by every rule without `Weight` (ŷ = 0.34, 0.24, 0.27, 0.40) and
signal by both rules that read it.

### For the Curious (slides 60–77)

- **Three rates (61).** For row 100000 at the cut of 30 GeV: u changes by
  x₁ = 51.655 per unit of w₁; ŷ by ŷ (1 − ŷ) = 0.2254 per unit of u; the
  loss by −1 ÷ ŷ = −2.915 per unit of ŷ. The product, −33.93, is the
  nudge's slope: the chain rule.
- **The loss from the probability of all labels (62).** The labels of N
  rows all right has the probability p₁ × p₂ × … × p<sub>N</sub>; its ln is the sum
  of the ln's; the loss is minus their mean.
- **The cheapest cut for two costs of a miss (63).** The table behind the
  cost sliders of slide 11: at 20, 30, 40, 60 and 70 GeV the cost with both
  errors at 1, and with a miss at 5.
- **A mass window (64).** The share of signal per bin of `DER_mass_MMC`
  (rows with a value): 0.02 below 60 GeV, 0.09, 0.17, 0.28, 0.44, 0.59,
  0.68, 0.69, 0.63 in the bins from 60 to 150 GeV, 0.45 (150–170), 0.16
  (170–200), 0.05 above 200. One cut (signal above 107.8 GeV) is right on
  169 722 training rows (67.9%); the window 110 to 155 GeV on 187 984
  (75.2%; on the test rows 75 370). Three neurons make it: "above 110",
  "above 155", and an output neuron "the first and not the second": a
  hidden layer of two. −999.0 lies below both cuts.
- **XOR (65).** The toolkit's scene `xor-ridge`: four corner points,
  signal where exactly one input is 1; one neuron cannot separate them,
  two hidden neurons can (loss 0.696 → 0.003). In the scene's labels h₁
  and h₂ are the outputs of the two hidden neurons.
- **Backward (66).** The update of a hidden neuron's weight multiplies one
  rate per link from the loss back to that weight: backpropagation.
- **The perceptron rule (67).** The perceptron, named by Rosenblatt in 1958,
  has the step as its output; with the same update a weight moves only on a
  row labelled wrong.
- **The ROC curve (68).** Efficiency against false-alarm rate, one point
  per cut; the demo draws the curve beside the two histograms and moves
  the point with the cut.
- **The ATLAS challenge and hls4ml (69).** The challenge ran on Kaggle from
  May to September 2014; 1785 teams took part (Adam-Bourdarios et al.,
  2015). hls4ml is "a Python package for machine learning inference in
  FPGAs" (its page, version 1.3.1): it turns a trained network, neurons
  whose outputs are the inputs of other neurons, into firmware for an FPGA,
  a chip whose circuit is loaded from a file. In the example of the hls4ml
  paper (Duarte et al., 2018) an answer takes about 100 ns, four crossings of
  the LHC; the circuit is built to take in new collisions before the earlier
  answers are out, so it can keep up with 40 million crossings a second.
- **−999.0 in a mean (70).** `DER_mass_MMC` averages −48.8 GeV with the
  marks and 121.9 GeV without.
- **What one line cannot follow (71).** The counted share of signal beside
  the trained neuron's mean ŷ. By tau momentum: 0.20, 0.36, 0.49, 0.57 up to
  60 GeV, then 0.55, 0.56, 0.53 and 0.54 above 150 GeV, while ŷ rises from
  0.25 to 0.89. By transverse mass: down from 0.59 to 0.09 at 90 to 100 GeV,
  then up again, 0.12 (110–120), 0.17 (130–140), 0.25 (150–200) and 0.34
  above 200 GeV, while ŷ falls to 0.01. u is a sum of straight terms, so ŷ
  can only rise or only fall along a column. A share that levels off or
  turns needs more than one neuron: a hidden layer.
- **A large share (72)** and **the straight line's update (73)**: on
  their slides, with their numbers.
- **Attention in a second context (74).** "of the carbonic ___": the rows
  are "of" three back, the 51 and acid 5 (0.91, 0.09); "the" two back 30 and
  20 (0.60, 0.40); "carbonic" one back 0 and 63 (0, 1). "carbonic" holds (0,
  1) and asks (0, 3), so its score with itself is 3 and the weight 0.909
  goes to the last word. The table of the losses is above.
- **Two and eight numbers per word (75).** The model of slide 46 trained on
  Lectures I–V alone (27 213 words, 13 097 different pairs) and tried on
  Lecture VI. After 1000 passes: two per word 4.88 on I–V and 5.48 on VI,
  eight 4.13 and 5.36. More numbers and more passes fit the text they were
  trained on better; on the lecture they never saw, 3000 passes are worse
  than 300. A model is judged on text no step has seen.
- **Five runs of the prompt (76)**: on its slide. The winning entry of the
  2014 challenge had an AMS of 3.806 on the `v` rows (Adam-Bourdarios et al.,
  2015, Table 2). That can be set beside the 3.56 of runs 4 and 5, which used
  `v` alone; not beside run 2's 4.99, on `b` + `v`, where it was not checked
  whether the weights were rescaled.
- **The course's recorded checks, by kind (77)**: on its slide; the
  section on the chat assistant above traces its rows.

??? info "For the lecturer"

    **Before the lecture:** run the student's prompt of slide 30 in five
    new chats on the room's own chat tools, with the file attached (the
    recorded runs used no chat product, and another tool may answer
    otherwise). If the
    answers differ, slides 30, 31, 56, 57, 76 and 77 and the table above
    change together. Open the address of slide 32.

    **The room, slide 41** ("The Room Continues an Answer, One Word Each"): no props.
    Rows of seats take turns; before each click one row agrees on the next
    word of the answer and says it aloud; the click shows the text's word
    and the counted model's. Two scores on the board: the room's places
    right of 7 and the counted model's 2. The sentence, "Because it finds
    oxygen in the water." (Lecture IV), is on no earlier slide: the data
    card shows the question alone, and the demo `NextWordCounts` shows the first
    two sentences of Lecture I and, for four of its buttons, other sentences of
    Lectures III, V and VI. This page
    names the sentence in its first lines: ask the room to leave the page
    closed until slide 42.

    **Skip list, in this order** (also in the cover slide's note): slide 50,
    the layers and trained numbers of GPT-2 (2 min; say its sentence on the context on slide 56);
    slide 39, counts and shares of the next word (1.5 min; the demo of slide 40 shows
    the same counts); slide 53, the shares at five temperatures (3 min; slide
    52 says that a reply is drawn); slide 33, rows right at each cut (1.5 min;
    slide 32 gives N<sub>sig</sub> ÷ √N<sub>bkg</sub>); the press on the cost of a miss on
    slide 11 (1 min). 116.5 min without them.

    **A Business School block** takes slides 1–34 alone. Slides 35–59 need
    u = w₁x₁ + w₂x₂ + b (slide 13, for slide 46), e and ln (slides 17 and
    21), the loss −ln p (slide 22) and the update (slide 25, for slide 45):
    five slides, 14 min, before slide 35.

## Check yourself

1. Four points above "always background".
2. Both rise: 0.58 → 0.86 and 0.24 → 0.49; fewer rows are right.
3. u = −1.5; ŷ = 0.18; background.
4. 2.30 (p = 0.1).
5. 0.50, down from 0.66 at T = 1.
6. Which columns it was given, each left out in turn.
7. 0.045, 0.045, 0.909: e³ ÷ (e⁰ + e⁰ + e³) = 20.09 ÷ 22.09.
8. The 0.8416 of the output.

## Paired seminar

[Seminar 14 · scikit-learn](../seminars/seminar_14.md): the "always
background" baseline and one neuron on 30 columns; the four counts at three
cuts on the score; the lecture's prompt run live; rows the model has seen
and rows it has not; five splits and their five accuracies; then a problem:
how well does an LLM find the daily maxima that NOAA flagged in the Vilnius
record? It ends with the check log of each student's project brought up to
date.
