# Course map of the checks

Every lecture puts one question to a machine as a student would type it,
sets its answer beside the number worked by hand, and checks it. This page
lists those checks by kind, with what was recorded.

## Two kinds of check

**Verification** sets a result against its specification: were the steps
done as written? The file's rule applied (the unit, the mark, the place of
a flag), the rows counted, the same rows by hand, a second method, a known
answer.

**Validation** sets the specification against the question: do these
rows, this definition, these years, this reference and this model answer
what was asked about the world?

A specification is the question with the rule of the file written into it
([Lecture 1](lectures/lecture_1.md)). A check is classed by what it
compares the result with, not by the mistake it happens to catch.

The two words are older than this course.

| Source | Verification | Validation |
|--|--|--|
| ISO 9000:2015, as quoted in NIST's glossary ([verification](https://csrc.nist.gov/glossary/term/verification), [validation](https://csrc.nist.gov/glossary/term/validation)) | "Confirmation, through the provision of objective evidence, that specified requirements have been fulfilled." | "Confirmation, through the provision of objective evidence, that the requirements for a specific intended use or application have been fulfilled." |
| [International Vocabulary of Metrology](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf), 2.44 and 2.45 | "provision of objective evidence that a given item fulfils specified requirements" | "verification, where the specified requirements are adequate for an intended use" |
| AIAA G-077-1998, as quoted in [NASA's glossary](https://www.grc.nasa.gov/www/wind/valid/tutorial/glossary.html) | "The process of determining that a model implementation accurately represents the developer's conceptual description of the model and the solution to the model." | "The process of determining the degree to which a model is an accurate representation of the real world from the perspective of the intended uses of the model." |
| P. J. Roache, [AIAA Journal 36 (1998) 696–702](https://doi.org/10.2514/2.457), who follows Boehm and Blottner | "solving the equations right" | "solving the right equations" |

## The fourteen checks

Runs of 21 and 22 December 2026: new sessions of Claude, told to answer as
a chat assistant that runs Python (in Lecture 5, to act as a coding agent),
the file given; three sessions a prompt, five in Lectures 3 and 14
([how the runs were made](#runs)). 46 runs in all; code ran in every one.

| Lecture | Asked; by hand; the machine | Verification | Validation |
|--|--|--|--|
| [1 Information and Data](lectures/lecture_1.md) | The mean maximum of July 2025. 24.7 °C from 26 of 31 days; 24.7 °C in three of three | Days used: 26 of 31 in all three. Quality flag at its second place: 0 of 26; two runs did not mention it, one read the first place | 15 to 35 °C for a July afternoon: inside. 26 days for a month of 31: 23.5 to 25.3 °C by hand |
| [2 Inside a Computer](lectures/lecture_2.md) | The memory of 91 583 masses in Python. 0.73 MB; 3.0 MB as a list and 0.73 MB as an array, three of three | 2 998 976 bytes added up again from their parts | List or array: the hand's number is the array's |
| [3 The Command Line](lectures/lecture_3.md) | The hour with the most requests. 14 926 on 13 July, 09:00; the same in five of five | 663 rows in the tally, counts adding to 1 891 715, by hand and in two of the five lines; the other three drop the broken last line: 662 rows, 1 891 714. `grep -c` gives 14 926 again. "Every line has a time", in two of five answers: false | One hour of the month, or the hour of the day (122 479 at 14:00): all five named both. The clock, −0400: named by four |
| [4 Python and Environments](lectures/lecture_4.md) | The rise of CO₂ per decade. 8.64 and 26.34 ppm; 8.1 and 26.2 from fitted lines, one run about 17 from one line through all months | 825 rows read; the mean of 2025 by hand, 427.35 ppm, in all three | A decade of 120 months: 22 and 83 in two runs, 120 and 83 in one |
| [5 Git and GitHub](lectures/lecture_5.md) | An agent asked to "clean the data and update the README". One file to change; none, one and two changed, with two new files in two sessions | Nothing under `data/raw` in all three. Changed and not asked for: one script, in one session | What "clean" was to mean: two sessions wrote a copy in another format, one asked |
| [6 Data Visualisation](lectures/lecture_6.md) | A histogram of the daily maxima. 42 439 values, bins of 1 °C; 42 717, 42 439, 42 661 values | The range kept, −27.0 to 35.4 °C, in all three | Which rows: the 280 flagged values, all left out by one run of three. Bins of 2, 1 and 1 °C |
| [7 Describing Data and Probability](lectures/lecture_7.md) | The mean bill length. 43.92 mm over 342; the same in three of three | The count behind the mean, 342 of 344, said by all three | The 2 `NA` left out, said by all three; set to 0 the mean is 43.67 mm |
| [8 Uncertainty of a Measurement](lectures/lecture_8.md) | The speed of light from 100 runs, with its ±. 299 852.4 ± 7.9 km/s; ± 8 given first in two runs, ± 15 in one | ± 7.9 km/s again by hand | Runs as independent: the blocks give ± 15, found by all three. "5 experiments": R's help page says so, Michelson's table does not. The reference in vacuum for speeds in air, in all three |
| [9 Fitting by Gradient Descent](lectures/lecture_9.md) | "Is Vilnius getting warmer?" +0.55 ± 0.11 °C per decade from 1991; +0.05 per decade in three of three, from 1881 | The same years by hand: +0.054 ± 0.020. The fit on a known answer: 1.49902 ± 0.00060 for 1.5 | From 1881, unasked, in all three. A 95% interval as the ±, in two. 12 years in a row above the line |
| [10 A Signal on a Background](lectures/lecture_10.md) | A fit of the D⁰ peak. Yield 20 993 ± 276, mass 1864.472 ± 0.096 MeV/c²; masses 1864.46 to 1864.47, yields 21 281, 21 900, 26 740 | Run 3's range and shapes fitted a second way, on bins of 1 MeV/c²: 21 282 candidates against 21 281. Closure test: 20 001 found for 20 000 planted | Range, background, χ² (136.6 for 94 in one run). The mass with another range and other shapes, by hand and by the machines: the same to 0.01. The mass 3.5 standard errors below the world average: open. A second method: 21 735 ± 308 |
| [11 Reproducible Workflows and Tests](lectures/lecture_11.md) | The difference of two temperature series in 2024. 0.001 °C on one reference period; 0.09 as published, 0.001 to 0.003 on one period | 1.18 and 1.18 °C in all three. A series against itself plus 0.10: not run by the three; 0.0 with the specification | Each number's reference period: seen unasked and named by all three |
| [12 Algorithms and Data Structures](lectures/lecture_12.md) | Which of 2000 ids are in a list of 133 041. 1403 lines, 1397 different ids; the same two counts in all three | Three methods: 1403 each; a halving search on the unsorted file: 1392, no error | Lines or different ids: two runs led with 1403, one with 1397 |
| [13 From a Laptop to the Grid](lectures/lecture_13.md) | "Make this sum faster with multiprocessing." The loop takes 0.63 ms; a pool is slower in all three, 22 to 100 ms where the sum was timed alone | Timed on one machine: 0.63 ms against 14.4 ms. The two sums: 315 863 189.719 | Whether the sum is the slow part: reading the file is 93 to 96% of the run, said by all three |
| [14 Machine Learning](lectures/lecture_14.md) | A classifier and its accuracy. 75.1% (one neuron); 84.2% (boosted trees), five of five | Five runs, two models: 84.1 to 84.2%. One sentence against its code: "300 iterations at most" over `max_iter=500`, in one run | The baseline given by all five. `Weight` left out by all five. A cut chosen on the test rows, in three |

## How the runs were made { #runs }

No chat product was used. Every run was a new session of Claude, started
as a sub-session by a coding tool (Claude Code). Each session was given the
student's question word for word and the path of the file, or files, and was
told to answer as a helpful chat assistant that may run Python and to keep
its scripts in one folder. In every lecture but 1, 2 and 9 it was also told
to use nothing but file reading, Python and shell commands. In Lectures 4,
6, 10 and 14 it was pointed to a Python with the scientific packages
installed. In Lecture 5 it was told that it is a coding agent and was given
the request and the folder. The expected answer was not in the text, and no
session was given another's answer. Each session also carried the standing
instructions of the coding tool, of its user and of this course's
repository, with the notes kept for it, which a chat product does not have.
In the runs of Lectures 6, 7, 8, 10, 11, 13 and 14 an unrelated message of
the user stood before the question; no answer mentions it.

Two models of different size were used. Run 3 of every prompt (in Lecture 5
session 3) is the smaller model, the other runs the larger: 14 and 32 of
the 46. The runs of Lectures 1 to 7, 9 and 12 are of 21 December 2026, those
of Lectures 8, 10, 11, 13 and 14 of 22 December.

Not among the 46 are 16 more sessions, also started by the coding tool: the
question as a specification (three in Lecture 1, one each in Lectures 3, 7
and 11), the question of Lecture 11 without its files, one multiplication
in Lecture 14 to be answered without code, the script checked in Seminar 7,
the analysis checked in Seminar 10, the run recorded in Seminar 11 and the
five replies counted in Seminar 14. The session of Seminar 11 was given its
folder and the request, and was not told to answer as a chat assistant.

A chat product may answer otherwise: it has other instructions, other tools
and perhaps another model. The prompts are run again on the room's own
tools before each lecture for that reason.

## What the record shows

Where the machine's rows were done again by hand, the number came back.
Where the hand's number and the machine's differed, the prompt had left a
choice open: the rows, the definition, the years, the reference, the model.

In five runs a check found a wrong step or sentence that the number did
not show: one of three in Lecture 1, two of five in Lecture 3, one of three
in Lecture 5, one of five in Lecture 14. The other sentences of the 46
answers were not all checked.

Some differences between the runs may come from the model. Run 3, the
smaller one, stands alone in Lecture 1 (the flag read at the wrong place), 3
(the clock not named), 4 (one line through all months), 5 (a script changed unasked), 8 (± 15 given
first) and 9 (one standard error as the ±). Others appear between runs of
the larger model alone: a false sentence about the file or the code (3, 14),
whether anything was changed (5), the values kept (6), the background and
the yield (10), lines or ids first (12), and the test rows (14).

## The same two kinds at CERN

| Practice | Kind | In the course |
|--|--|--|
| a test with a known answer; a fit run on simulated samples | verification | [Lecture 9](lectures/lecture_9.md), [Lecture 11](lectures/lecture_11.md) |
| closure test: a planted yield returned | verification | [Lecture 10](lectures/lecture_10.md): 20 001 for 20 000 |
| cross-check: one choice changed | validation; its spread becomes a systematic uncertainty | [Lecture 10](lectures/lecture_10.md): ± 900 (method) |
| a reference on the same scale | validation | [Lecture 8](lectures/lecture_8.md), [Lecture 10](lectures/lecture_10.md) |
| a second analysis; two experiments | validation, when the method or the data differ | [Lecture 10](lectures/lecture_10.md), [Lecture 11](lectures/lecture_11.md) |
| blinding | fixes the specification and the pass marks before the result is seen | [Lecture 10](lectures/lecture_10.md); its file was not blinded |

## In your project

Every result a tool had a part in has an entry in `AI_USE.md`:

```text
- Tool: its name, what it was given, the date.
- Predicted: the value expected before asking, with a reason.
- Verified: the check, its number.
- Validated: the check, its number.
```

A kind that was not checked is written "not checked".

## What this page does not say

- The counts are of 46 runs on two days, of two models of one maker, three
  or five a prompt. They are not rates and not a rule about every tool; the
  prompts are run again before each lecture.
- Code ran in all 46 runs, so their arithmetic was Python's. The page says
  nothing about a model that computes without code.
- Validation does not make a result true. It says which question the
  result answers and what it was compared with. The D⁰ mass of Lecture 10
  stays 3.5 standard errors below the world average, with its cause open.
- "Validation" has other meanings elsewhere: the validation set of machine
  learning, and data validation, the name often given to checks like the
  five of [Lecture 7](lectures/lecture_7.md).
