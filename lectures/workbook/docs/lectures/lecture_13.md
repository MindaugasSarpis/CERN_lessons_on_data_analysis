# 13: From a Laptop to the Grid

How does the data of one collision get from the detector to a plot on a
laptop? The lecture follows one file of LHCb's masterclass, 91 583 pairs of
a kaon and a pion, back along that path. It opens on a cut on the column
`PT` that keeps 4% of the candidates and loses 89% of the D⁰; then it
builds the trigger that makes such choices 40 million times a second, the
chips it runs on, and the four counts that describe any cut; then work
shared between cores, timed, with Amdahl's law; then work shared between
machines: bandwidth, the shortest possible round trip, the batch system and the
Worldwide LHC Computing Grid.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Inside a Computer](lecture_2.md) (cores and latencies),
[Describing Data and Probability](lecture_7.md) (the 2 × 2 table),
[Uncertainty of a Measurement](lecture_8.md) (the ± of a share),
[A Signal on a Background, and How a Collaboration Checks It](lecture_10.md)
(signal and background in a window),
[Reproducible Workflows and Tests](lecture_11.md) (a graph of steps with independent
branches, here run as jobs at the same time),
[Algorithms and Data Structures](lecture_12.md) (steps and log₂).
**Used later in:** [Machine Learning: from a Threshold to a Language
Model](lecture_14.md) (a threshold as a choice; a graphics card as many small multiply-adds).

## What the lecture covers

1. **The data and the opening** (slides 1–4): the LHCb masterclass file;
   a cut on `PT` that keeps 3649 of 91 583 candidates.
2. **The trigger** (slides 5–27): bunches cross every 25 ns; one second of
   LHCb in bytes; the rate after each trigger level (demo); a laptop CPU
   and a graphics card; the FPGA; four kinds of chips; the trigger chains
   of ATLAS, CMS and LHCb; the column `PT` and its histogram; the D⁰ peak with its window
   and sidebands; a cut moved from 0 to 10 000 MeV/c (demo); the cut at
   6000 as four counts; efficiency, false-alarm rate, purity; the ± of a
   kept share, the ± of the yield and its significance z; purity, z and
   the ± at every cut (demo); what a selection leaves no mark of.
3. **Many cores** (slides 28–45): parallel and sequential work; 32
   numbers added in pairs (with the room, then the demo); log₂ N rounds;
   the sum as a loop; the machine check; four ways to time it; where four
   processes become faster (demo); a run of 100 s on 12 cores; Amdahl's
   law; f from the times of one and two processes, and the times it
   predicts for four and eight; speed-up against cores (demo).
4. **Many machines** (slides 46–58): size ÷ bandwidth; one terabyte; the
   shortest possible round trip to CERN; the round trip, measured (live); a file in
   packets (demo); the batch system; the WLCG (the CERN slide); the time to copy the data
   and to send the job (demo); Amdahl's law on 1.4 million cores;
   the grid at work (clip); the answer: what the cut at 6000 changes.
5. **Recap** (59), **For the Curious** (60–74), **Check Yourself**
   (75–81), Glossary and Symbols.

Five **Quick Check** slides (9, 14, 33, 45, 51) state a task; the
answer appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| rate = 1 ÷ the time between crossings | 6 | 1 s ÷ 25 ns = 40 MHz |
| efficiency, false-alarm rate, purity from the four counts | 20–22 | 2423 ÷ 21 735 = 11.1%; 574 ÷ 33 377 = 1.7%; 2423 ÷ 2997 = 81% |
| the ± of a kept share, n ÷ N ± √n ÷ N (recall) | 23 | 3.984 ± 0.066% |
| the ± of a yield, with the sidebands' own ± | 24 | 2423 ± 61, 2.5% |
| significance z = N<sub>sig</sub> ÷ the scatter of a window without D⁰ (recall) | 25 | 2423 ÷ 35.5 = 68; without the cut 80 |
| rounds of pairs, log₂ N (recall) | 30–33 | 32 numbers: 5 rounds; 91 583: 17 |
| speed-up and Amdahl's law, f | 38–45, 56 | f = 0.95 on 12 cores: 7.74; ceiling 20 |
| time = size ÷ bandwidth; time = distance ÷ speed | 47–49 | 0.31 s; 8.23 ms one way |

## Lecture notes

### The data and the opening (slides 1–4)

The file is the LHCb collaboration's masterclass file, CERN Open Data
record 401 ("LHCb event file for real measurement", DOI
10.7483/OPENDATA.LHCb.E7EJ.JUWR, CC0 1.0): `MasterclassData.root`,
1 289 541 bytes, written out as `D0_KPi.csv`, its four filled columns as
text, 91 583 rows and 3.9 MB. `M` is the mass of the kaon–pion pair in
MeV/c², `PT` the momentum across the beam in MeV/c, `TAU` the decay time in
ns, `IPCHI2` a number without unit; 49 rows have `TAU` = −100.0, the
file's mark for a time that could not be computed. The portal says the
candidates were "pre-selected using loose criteria"; school students use
the file to measure the D⁰ lifetime.

The opening: 3649 candidates have `PT` above 6000 MeV/c, 4% of the file;
of the 21 735 D⁰ under the peak, 2423 survive, so 89% are lost. The
question is put in the note and answered on slide 58.

### The trigger (slides 5–27)

Bunches of protons cross every 25 ns, 40 million times a second; each
crossing is one picture of the detector. In 2022–2026 about 30 million
of these a second held collisions at LHCb, and the detector read all of them out:
at most 40 Tbit/s, 5 TB a second, about 170 kB a crossing (LHCb's Allen paper,
2020; at nominal luminosity about 4 TB/s, LHCb, JINST 19 (2024) P05065). A laptop disk of 1 TB would be full after 0.2 s. After its two
software levels LHCb wrote about 10 GB a second to storage (LHCb, arXiv:2502.09557,
2025): one byte in 500.

A trigger decides, crossing by crossing, what is stored. In the run of
2022–2026, ATLAS: its first level, on FPGAs, accepted up to 100 kHz "at a fixed latency … below
2.5 µs"; its software level wrote about 3 kHz (ATLAS, JINST 19 (2024)
P06029): 1 in 400, then 1 in 33, overall 1 in 13 333. CMS: up to 110 kHz
"within a fixed latency of about 4 µs", then about 5 kHz in Run 3 (CMS,
CERN-EP-2023-136). LHCb: about 500 graphics cards reconstructed
every crossing with collisions and kept about 1 MHz of 30 MHz ("reduces
the event rate from 30 MHz to approximately 1 MHz", with tunings
"typically between 0.5 and 1.5 MHz"), and CPUs then selected what was
written. The looser a first level, the more the next must reject: ATLAS
at 1 in 40 would pass 1 MHz, and its software would then have to keep 1 in
333 to write the same 3 kHz.

The chips. A CPU core is fast and runs any program, step after step. A
graphics card (its chip is the GPU) has thousands of simple cores that do
one step on many numbers at once; a program hands it an array and one
operation, after the data is copied to the card. An FPGA has no program
that runs: a loaded file wires its logic blocks into one circuit, every
block works at every tick of the clock, and the answer comes after the
same delay every time, which is what a first trigger level must promise.
An ASIC is wired once, for good. Apple's M2 Pro has 12 CPU cores and
16 GB shared; Nvidia's RTX 4090 has 16 384 CUDA cores and 24 GB of its
own (the makers' pages).

`PT`, transverse momentum, is the part of a particle's momentum across the
beam; the axes of the plots write it p<sub>T</sub>, as physics papers do. The beams carry none across their own line, so all of it comes from
the collision; the products of a heavy particle's decay carry more. In the
file (the histogram of slide 17, its count axis logarithmic) the median is
3049 MeV/c, the mean 3449 and the largest 64 510; 233 candidates lie above
12 000 MeV/c. The D⁰ alone, counted as the window minus 1.2 times the
sidebands, averages 4155 MeV/c, the sidebands 3226.

The window and sidebands are the ones of the lecture on a signal on a
background: window 1841–1889 MeV/c² (48 wide), sidebands 1816–1836 and
1894–1914 (40 together), a candidate counted in a region when lo ≤ M < hi.
55 112 are seen in the window; the sidebands hold 14 496 + 13 318 =
27 814; the background expected in the window is 27 814 × 48 ÷ 40 =
33 376.8, rounded to 33 377; N<sub>sig</sub> = 21 735; signal to background 0.65.
The rule for every count of a cut: N<sub>bkg</sub> is rounded to whole candidates
first, and every ratio is computed from the rounded counts.

The four counts of the cut at 6000 MeV/c, truth in the rows and the
cut's decision in the columns: D⁰ kept 2423, removed 19 312; random pairs
kept 574 (sidebands 256 + 222 = 478, × 48 ÷ 40 = 573.6), removed 32 803.
Efficiency (also called sensitivity or recall) is read along the D⁰ row,
2423 ÷ 21 735 = 11.1%; the false-alarm rate along the other row, 574 ÷
33 377 = 1.7% (in a detector: the fake rate); purity down the kept column,
2423 ÷ 2997 = 81%, against 39% before the cut. Signal to background is
largest near 7000 MeV/c (4.44; 4.28 at 6500, 4.41 at 7250, 4.19 at 7500).

The ± of a kept share: 3649 ÷ 91 583 = 0.03984; √3649 = 60.4; 60.4 ÷
91 583 = 0.00066: 3.984 ± 0.066%. The full rule multiplies by √(1 −
share) = 0.98, giving 3.984 ± 0.065%; for a small share the factor is
close to 1.

The ± of the yield (slide 24). Both numbers in "seen minus expected" are
counts. Seen in the window after the cut: 2997 ± √2997 = 2997 ± 54.7. The
sidebands hold 478 ± √478 = 478 ± 21.9, and a factor scales the ± with
the value: 478 × 48 ÷ 40 = 573.6 ± 26.2. Independent uncertainties add in
squares: √(54.7² + 26.2²) = 60.7, so N<sub>sig</sub> = 2423 ± 61, 2.5% of the
yield. Without the cut the same steps give 21 735 ± 308, 1.4%: the cut
removes most of the background and still makes the yield less precise,
because it leaves only 11% of the D⁰. As a share of the 21 735 the ± of
60.7 is 0.28%, the efficiency 11.15 ± 0.28%, leaving out that 21 735 has a
± of its own and contains the 2423.

The significance z (slide 25) asks another question: how far is the yield
above what a window without any D⁰ would give? Random pairs alone, 574
expected, scatter by √574 = 24.0; the 574 itself is known only to ± 26.2,
because it comes from the sidebands. Together √(24.0² + 26.2²) = 35.5,
and z = 2423 ÷ 35.5 = 68. Without the cut the same two parts are
√33 377 = 183 and 1.2 × √27 814 = 200, together √(183² + 200²) = 271, and
z = 21 735 ÷ 271 = 80. The short
form N<sub>sig</sub> ÷ √N<sub>bkg</sub>, 2423 ÷ 24.0 = 101, leaves out the ± of the expected
background. It holds only when the background is known much better than
√N<sub>bkg</sub>, for example from a simulation many times larger than the data.
With these sidebands the full scatter is √(N<sub>bkg</sub> + 1.2 × N<sub>bkg</sub>) =
√(2.2 N<sub>bkg</sub>), so the short form is too large by √2.2 = 1.48.

| Cut (MeV/c) | Kept share | Efficiency | Purity | z | ± of N<sub>sig</sub> |
|--|--|--|--|--|--|
| none | 100% | 100% | 39.4% | 80 | 1.4% |
| 3 000 | 53.1% | 74.6% | 51.2% | 88 | 1.4% |
| 4 000 | 18.3% | 40.2% | 69.6% | 95 | 1.5% |
| 6 000 | 3.98% | 11.1% | 80.8% | 68 | 2.5% |
| 7 000 | 2.26% | 6.4% | 81.6% | 53 | 3.3% |
| 10 000 | 0.55% | 1.29% | 73.1% | 19 | 8.0% |

No row is the best in every column. In steps of 250 MeV/c the purest
selection is at 7000 (81.6%), the largest z at 3750 (95.7), the smallest ±
of the yield at 3000 (1.38%, against 1.42% without a cut). The cut at 6000
is none of the three: it is chosen for the size of the file, 3649 rows
instead of 91 583, 25 times fewer.

What a selection removed leaves no mark (slide 27): 69 candidates have
`PT` below 2500 MeV/c (68 between 2250 and 2500, one at 755.3), 25 184
between 2500 and 2750. The portal names no requirement on `PT`; the step
in the counts is what the file shows. Every share in this lecture is a
share of candidates that were already triggered and selected.

### Many cores (slides 28–45)

Work is parallel when each step needs only its own input (is `PT` above
6000 for this row), sequential when each step needs the one before (1%
interest a month: 100 € → 112.68 € after 12 months). A sum looks
sequential, but added in pairs it splits: 32 numbers take 5 rounds instead
of 31 additions in a row, 91 583 numbers 17 rounds (2¹⁶ = 65 536 <
91 583 ≤ 2¹⁷ = 131 072; log₂ 91 583 = 16.48), a billion 30.

The loop over the column (slide 34) is one process on one core: 0.63 ms
for 91 583 additions, 6.9 ns a row. The loop starts from 0.0, so it makes
one addition more than the 91 582 of the table of rounds on slide 32. The
time is the smallest of five runs on an AMD
Ryzen 7 9800X3D with 16 logical cores, under WSL2 with Python 3.14.4,
22 December 2026 (the course's
workstation, timed while other programs used less than one core; the
lecturer's laptop gives its own numbers with `--measure`, below). The
processes are started with Python's method `forkserver`; another start
method has another fixed price. Four
processes started each time take 14.4 ms, 23 times the loop; four already
running 2.87 ms; one NumPy
array operation 0.011 ms. The fixed price of splitting, the overhead, is
starting the processes, sending the numbers and collecting the results.
Repeated over the rows, the work grows and the price stays: at 30
passes four processes are still slower (22.8 ms against 20.3), from 100
passes (9 158 300 additions) faster (32.7 ms against 66.6). The two
sums differ in the last digits: 315 863 189.718998 row by row,
315 863 189.7190018 in four parts, because floats are rounded after each addition.

Amdahl's law (Gene Amdahl, 1967): if a share f of the work splits over a
number of cores and the rest does not, the run on several cores takes
(1 − f) + f ÷ cores of the one-core time, and the speed-up is one over
that. A run of 100 s with 95 s that split: 12 cores give 5 + 7.92 = 12.92 s,
7.74 times; 16 384 cores 19.98 times; no number of cores more than 20.
f can be measured (slide 42). The sum repeated 1000 times, as one program
started with one process and then with two: 633 ms and 330 ms. Two
processes remove half of the part that splits, so that part is
2 × (633 − 330) = 606 ms, the rest 27 ms, f = 606 ÷ 633 = 0.957; the law
gives 8.15 on 12 cores and at most 23.3. That f is close to the 0.95 of
the run of 100 s by chance; another laptop, or the same one under another
load, gives its own.

How well is f known? The demo of slide 37 timed the same 1000 passes as a
loop with no process started: 637 ms, where this program with one process
took 633 ms. Two timings of the same work differ by a few milliseconds.
With 637 in place of 633 the part that splits is 2 × (637 − 330) = 614 ms,
the rest 23 ms, f = 614 ÷ 637 = 0.964 and the ceiling 1 ÷ 0.036 = 28. Four
milliseconds on the one-core time move the ceiling from 23 to 28: a
ceiling is 1 ÷ (1 − f), and 1 − f is a small difference of two large
times.

A law is checked on times it was not fitted to (slide 43):

| Processes | Predicted | Measured |
|--|--|--|
| 4 | 27 + 606 ÷ 4 = 178.5 ms | 178 ms |
| 8 | 27 + 606 ÷ 8 = 102.8 ms | 107 ms, 4% longer |

The figure under the table has two panels. Left: the run time the law
gives, 27 + 606 ÷ processes, as a curve, with the times of one and two
processes as hollow points (they gave the 27 and the 606, so they lie on
the curve by construction) and the times of four and eight as filled
points, one per click. Right: measured minus predicted for the same
points: 0 and 0, then 178 − 178.5 = −0.5 ms and 107 − 102.8 = +4.2 ms. On
the left panel 4 ms cannot be seen against 600; the right panel is where
"above, on or under" is read.

A longer time lies above the predicted one on a plot of run time and under
the curve on a plot of speed-up: 5.92 on eight processes, where the
predicted time gives 633 ÷ 102.8 = 6.16. On four the measured 3.56 lies
just above the predicted 633 ÷ 178.5 = 3.55. The demo of slide 44 draws
the curve with f rounded to 0.957, as slide 42 prints it, and reads 3.54
and 6.15 there. On its logarithmic axes the point at 8 sits on the curve
to the eye (the gap is under 2 px); the table beside the plot shows the
difference. With the loop's 637 ms as the one-core time the law predicts
23 + 614 ÷ 8 = 99.8 ms for eight processes, and 107 ms is 7% longer
instead of 4%: longer in both cases, by an amount that depends on a few
milliseconds. The law has no term that grows with the number of processes;
starting eight costs more than starting two, and the machine has 8 cores
that share one memory.

### The machine check (slides 35–36)

By kind ([Course map of the checks](../checks.md)): verification, a
stopwatch on one machine and the two sums compared; validation, whether
the sum was the part to make faster: reading the file takes 93 to 96% of
the run, which all three runs said unasked.

The question as a student types it: the loop pasted with the line that
reads the column, then "Make this sum faster with multiprocessing.", with
`D0_KPi.csv` given. Run on 22 December 2026 in three new sessions of
Claude, told to answer as a chat assistant that may run Python, run 3 with
a smaller model than runs 1 and 2
([how the runs were made](../checks.md#runs)). All three ran code, and none offered
multiprocessing as faster:

| Run | The loop | A pool of processes on the sum | What it proposed |
|--|--|--|--|
| 1 | 1 ms of a 100 ms script; parsing 93 ms | 124–134 ms for the whole script with 2, 4, 8 processes | read the file as bytes and split each line: 23 ms; a byte-range pool on the parsing, 47–74 ms, still slower |
| 2 | 4.7 ms; parsing about 100 ms | 22–100 ms for the sum alone | `sum(pt)` (0.5 ms), `math.fsum`, or NumPy |
| 3 | about 1 ms of 99 ms; parsing 95 ms | 22–32 ms | `math.fsum`; a byte-range pool on the parsing, about 2 times faster on a quiet machine |

The expected failure (code offered as faster, tens of times slower when
timed) did not happen. The slide shows what did: the machines measured,
and moved the question to reading the file. The check still applies: one
process and four, timed on one machine, the smallest of five, and the two
sums compared. On the course's workstation it confirms the three answers
(slide 36).

The three answers in full, as the runs gave them (the paths are of each
run's own folder):

??? note "Run 1"
    Multiprocessing is the wrong tool for the loop as you wrote it. A small change to how the file is read is faster, and it needs no extra processes.

    **Where the time goes** (91,583 rows, `PT` sum = 315863189.719; best of 5 on this 16-core machine):

    | Step | Time |
    |---|---|
    | Whole script | 0.100 s |
    | Parsing the CSV with `csv.DictReader` and `float()` | 0.093 s |
    | The `for v in pt: total += v` loop | 0.001 s |

    The loop you want to speed up is about 1% of the runtime. Parsing the CSV is the other 93%.

    **Multiprocessing on the sum.** I split the list into chunks and ran `Pool(n).map` over them. That was slower than the original: 0.124 s with 2 workers, 0.127 s with 4 and 0.134 s with 8, against 0.100 s. Starting the pool and pickling the lists costs more than the 1 ms of work saved.

    **What does help:** skip `DictReader`, read the file as bytes, split each line and pick the PT column.

    ```python
    def pt_sum(path):
        with open(path, "rb") as f:
            i = f.readline().decode().strip().split(",").index("PT")
            return sum(float(line.split(b",")[i]) for line in f)

    print(pt_sum("D0_KPi.csv"))   # 315863189.719
    ```

    This takes 0.023 s, about 4.4x faster than your version, and gives the same sum. It assumes no quoted fields containing commas, which holds for this file (M, PT, TAU, IPCHI2 are plain numbers).

    **If you still want multiprocessing,** it has to parallelise the parsing, since that is the real cost. I split the file into byte ranges, one per worker. Each worker skips the partial line at the start of its range, reads through the line that crosses its end, and sums its own PT values. I wrote it in `/tmp/mc13/run1/par.py`.

    | Workers | Time |
    |---|---|
    | 1 | 0.074 s |
    | 2 | 0.056 s |
    | 4 | 0.051 s |
    | 8 | 0.047 s |

    - It does give the same sum (315863189.7189 to 315863189.7190, differing only in the last float digits).
    - It is still slower than the single-process version above (0.023 s), because it uses the same `split`-and-`float` parsing but pays for process startup.
    - My first version of this had a bug. It skipped the first data row and came out short by 3000.95, and I fixed it before timing. Hand-written chunk boundaries are easy to get wrong.

    **Recommendation:** use the `pt_sum` version above. Multiprocessing starts to pay off when the file is hundreds of MB or the per-row work is heavier. For a 3.7 MB file, the startup cost outweighs the gain. If numpy or pandas is an option, `np.loadtxt` or `pd.read_csv(..., usecols=["PT"])` would also be fast. I didn't test them: pandas isn't installed here, and I didn't check numpy.

    Scripts: `/tmp/mc13/run1/bench.py` (timings and the pool-over-chunks version) and `/tmp/mc13/run1/par.py` (byte-range parallel parse).

??? note "Run 2"
    I'd advise against multiprocessing for this sum. I measured it, and it makes the script slower.

    **What I measured** (D0_KPi.csv: 91,583 rows, 16 cores, total = 315863189.719):

    | step | time |
    |---|---|
    | reading the CSV and parsing PT (`csv.DictReader` + `float`) | ~100 ms |
    | your `for` loop sum | 4.7 ms |
    | built-in `sum(pt)` | 0.5 ms |
    | `math.fsum(pt)` | 1.0 ms |
    | `multiprocessing.Pool(2)` | ~90-100 ms |
    | `multiprocessing.Pool(4)` | ~22-24 ms |
    | `multiprocessing.Pool(8)` | ~39-42 ms |

    The pool timings are for the sum only, after the data is already loaded. They include starting the workers and sending each chunk of floats to them, and that costs far more than the 5 ms of adding. Adding 91k floats takes milliseconds. Even with perfect parallelism you could save at most about 4 ms, and the pool overhead is 20-100 ms.

    **Where the time goes:** about 95% of the runtime is reading and parsing the file, not the addition. To speed that up, cut the parsing cost.

    **Faster options**

    1. Same code, but use the built-in sum, about 10 times faster than the loop:
    ```python
    import csv
    pt = [float(row["PT"]) for row in csv.DictReader(open("D0_KPi.csv"))]
    print(sum(pt))        # 315863189.719
    ```
    Use `math.fsum(pt)` if you want a correctly rounded result and don't mind it being 2 times slower. Summing 91k floats in order can drift in the last digits.

    2. Numpy, which also speeds up the load (0.016 s measured, against 0.10 s for `csv` plus `float`):
    ```python
    import numpy as np
    pt = np.loadtxt("D0_KPi.csv", delimiter=",", skiprows=1, usecols=1)  # PT is column 1
    print(pt.sum())
    ```
    (`pandas.read_csv("D0_KPi.csv")["PT"].sum()` works too.) The numpy sum took about 0.05 ms.

    **If you still want multiprocessing** (say the file grows to hundreds of millions of rows), the pattern is to have each worker read and parse its own slice of the file. Only a single float comes back from each worker, so you aren't pickling a big list between processes. At this size (3.7 MB) it will not pay off. I'd expect it to start winning once the parsing takes seconds, not tens of milliseconds.

    My benchmark script is `/tmp/mc13/run2/bench.py`. Timings vary a little from run to run. Pool(2) ranged from 90 to 100 ms and Pool(4) from 22 to 24 ms across my two runs.

??? note "Run 3"
    Short answer: multiprocessing does not make this sum meaningfully faster on this file. The file is 91,583 rows (3.7 MB). The sum itself takes about 1 ms; reading and parsing the CSV takes about 95 ms of the 99 ms total. Only the parsing is worth parallelising.

    Measurements (best of 5, Python 3.14, 16 cores):
    - Original script (parse + sum): 0.096 to 0.099 s. Result 315863189.718998.
    - Serial sum of the already-parsed list: about 0.001 s.
    - Pool(2/4/8) summing chunks of that list: 0.022 to 0.032 s. Slower than the serial sum, because pool startup and pickling the list cost more than the addition.
    - Pool(2/4/8) parsing and summing byte ranges of the file in workers: 0.037 to 0.045 s on a quiet run, about 2x faster. Under load (load average 15 on 16 cores) the same code took about 0.10 s, so the gain disappears when the machine is busy. Four workers was as good as 8 or 16 in my runs.

    Correctness: the byte-range split covers all 91,583 rows exactly once (checked against csv.DictReader). The parallel result differs from the original loop by about 2e-6 (relative 1e-14), because the summation order changes. math.fsum gives 315863189.719, the exact value. Python 3.12+ built-in sum() on floats also uses compensated summation and returns 315863189.719.

    Recommendation: for a 3.7 MB file, use the one-liner `total = math.fsum(float(r["PT"]) for r in csv.DictReader(open(path)))`. Use multiprocessing only if the file is large enough that parsing takes seconds, and then split by byte ranges, as in the script, rather than pickling a list to the workers.

    Proposed code (tested; prints the total and its timing):

    ```python
    import csv, math, os, sys, time
    from multiprocessing import Pool

    PATH = sys.argv[1] if len(sys.argv) > 1 else "/tmp/mc13/run3/D0_KPi.csv"

    def pt_column_and_ranges(path, workers):
        size = os.path.getsize(path)
        with open(path, "rb") as f:
            col = f.readline().decode().strip().split(",").index("PT")
            start = f.tell()
            bounds = [start + (size - start) * i // workers for i in range(workers + 1)]
            for i in range(1, workers):
                f.seek(bounds[i]); f.readline(); bounds[i] = f.tell()
        return col, [(bounds[i], bounds[i + 1]) for i in range(workers)]

    def sum_range(args):
        path, col, lo, hi = args
        total = 0.0
        with open(path, "rb") as f:
            f.seek(lo)
            for line in f:
                total += float(line.split(b",")[col])
                if f.tell() >= hi:
                    break
        return total

    if __name__ == "__main__":
        workers = 4
        col, ranges = pt_column_and_ranges(PATH, workers)
        with Pool(workers) as pool:
            parts = pool.map(sum_range, [(PATH, col, lo, hi) for lo, hi in ranges])
        print(repr(math.fsum(parts)))
    ```

    Files written (all under /tmp/mc13/run3/): sum_pt_parallel.py (the proposed script), bench_sum.py (the benchmark). D0_KPi.csv was read only; not modified.

    Note: the machine was under heavy load during the runs (load average 15), so the parallel timings are noisy. Re-run on a quiet machine before quoting a speedup.

The same question as a specification, run live in the seminar: "This
loop adds 91 583 floats, the column `PT` of `D0_KPi.csv`. Would splitting
it over processes make it faster? Give the code, time one process and
four on the same machine, the smallest of five runs each, and say from
how much work four processes win."

### Many machines (slides 46–58)

Bandwidth is bytes per second: a link of 100 Mbit/s carries 12.5 MB/s
(8 bits to the byte), so the file takes 3 926 142 ÷ 12 500 000 = 0.31 s
and a terabyte 80 000 s, 22 hours (2.2 hours at 1 Gbit/s, 80 s at
100 Gbit/s; a petabyte at 100 Gbit/s 22 hours again). Light in glass
fibre travels at about 200 000 km/s (the core's refractive index is about
1.45: 299 792 km/s ÷ 1.4475 = 207 000 km/s), so the 1645 km from Vilnius
to CERN along the surface take 8.23 ms one way and 16.5 ms there and back,
whatever the bandwidth. `ping cern.ch` from the course's workstation on
22 December 2026: 41.9 to 42.1 ms, mean 42.0 ms; a cable does not run
straight and every router adds a little. A read from memory takes about
100 ns, 420 000 times less. A program that asks for the 91 583 rows one at
a time waits 91 583 × 42 ms = 3846 s, 64 minutes; one request for the
whole file takes 0.042 + 0.314 = 0.36 s. A file travels as packets of
about 1500 bytes, 2618 for this one; asked for row by row it travels in
91 583 packets, one per answer, each with about 43 bytes of the file
(3 926 142 ÷ 91 583 = 42.9). The demo draws routers on the line from
Vilnius to CERN and prints no number of them: none was counted.

A batch system shares a cluster: a job script names the commands, cores,
memory and time it needs; the job waits in a queue, starts on a free node
and writes its output to a log file; a job that passes its limits is
stopped. Slurm is common at universities, HTCondor at CERN. The Worldwide
LHC Computing Grid joins "about 1.4 million computer cores and 1.5
exabytes of storage from over 170 sites in 42 countries", runs "over 2
million tasks per day" for more than 12 000 physicists
(home.cern/science/computing/grid). Tier 0 is the CERN Data Centre
(450 000 cores, 10 000 servers): the raw data's first copy and the first
reconstruction; fifteen Tier 1 centres keep second copies and reprocess;
about 170 Tier 2 sites, mostly universities, simulate and analyse
(wlcg-public.web.cern.ch/tiers). A catalogue says which site holds which
file, and each job is sent to a site that has its input: a job script of
a few kilobytes moves in under a second, a petabyte in 22 hours.

The demo of slide 55 sets the two ways side by side for one piece of
work, reading every byte and summing a column, split into jobs that run
at the same time. Copying the data first costs a round trip and
size × 8 ÷ bandwidth; sending the job costs a round trip and the 1769 bytes
of a job script (`root_to_csv.py`, the script that wrote the CSV), and a
second round trip brings the answer back. Each job then reads its share
at 124 MB/s, the rate of reading this file and summing `PT` in plain
Python on one core (31.7 ms for 3 926 142 bytes, 31 December 2026). For
1 PB at 100 Gbit/s one job reads for 93 days either way; 10 000 jobs read
for 13 minutes each, so the job sent to the data is done in 13 minutes and
the copied data in 22.4 hours, 22.2 of them the copy. For the 3.9 MB file
both ways take under half a second. The model has no queue: a real site
adds a wait that depends on how busy it is.

What do 1.4 million cores do for one job (slide 56)? With f = 0.95 Amdahl's
law gives 1 ÷ (0.05 + 0.95 ÷ 1 400 000) = 20.0, no more than 16 384 cores
gave. The law's denominator is a sum of two terms, (1 − f) and f ÷ cores.
When they are equal, 1 − f = f ÷ cores, which is about 1 ÷ 1 400 000 =
0.000 000 7 because f is then next to 1; the sum is twice that, and the
speed-up is 1 ÷ (2 ÷ 1 400 000) = 700 000, half the number of cores (slide 65, For the Curious). So
half of what the cores could give needs a part that does not split of
0.7 s in a run of a million seconds. The law
bounds one job, whatever its f. The grid finishes about 2 000 000 jobs a day, 23 a
second, because the jobs need nothing from each other: splitting the
events of a data set into files, one job a file, leaves next to nothing
that must wait.

The answer (slide 58): the cut at 6000 buys a file 25 times smaller and a
purity of 81% against 39%; it costs 89% of the D⁰, z falls from 80 to 68
and the ± of the yield grows from 1.4% to 2.5% (the slide's table: no cut
against cut).

The path of one collision to the file is drawn on slide 61, the first of
For the Curious, as it ran in 2022–2026: 30 MHz of crossings with
collisions; about 500 graphics cards kept about 1 in 30; a second software level; about 10 GB a second to
storage; Tier 0; the grid; the masterclass file of 91 583 rows and 3.9 MB;
a laptop that fetches it in 0.36 s and sums it in a millisecond. The file's
collisions were recorded in 2011 (the portal's masterclass page: "during
2011 data taking"; LHCb's masterclass proceedings, PoS(FFP14)228, say "the
LHCb 2012 data set"), when LHCb's first level was hardware: "below
1.1 MHz", then software that stored "∼ 3 kHz" (JINST 8 (2013) P04022).

### For the Curious (slides 60–74)

Slide 62 is the table of the cuts 0, 3000, 4000, 6000, 7000 and 10 000
side by side, the numbers of the demo on slide 26. The mean of the first 10 000 rows' `PT`
(3474.8) and of the other 81 583 (3445.8) average 3460.3, not the mean of
all rows, 3448.9: sums and counts merge from parts, means do not.
The High-Luminosity LHC starts in June 2030 (CERN's schedule of 2025);
CMS's first level will keep up to 750 kHz within 12.5 µs (PoS(ICHEP2020)884),
ATLAS's 1 MHz within up to 10 µs (ATLAS Phase-II TDAQ TDR,
CERN-LHCC-2017-020). Google's Willow chip has 105 qubits (December 2024).
The web: Tim Berners-Lee's proposal of March 1989; the first server and
browser running at CERN by the end of 1990; the software in the public
domain on 30 April 1993; the first website restored at info.cern.ch in
2013 (home.cern, "The birth of the Web" and its short history).

??? info "For the lecturer"

    **Props for slide 30:** 32 cards with 3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3
    2 3 8 4 6 2 6 4 3 3 8 3 2 7 9 5, one on each of the first 32 seats
    before the lecture; the same numbers on one sheet for the lone adder; a
    phone as a stopwatch. Expected: 155, 5 rounds against 31 additions.
    With fewer than 33 people or little time: the first 16 cards, sum 80,
    4 rounds against 15 additions. Seated version: neighbours add their two
    numbers, write the sum on one card and pass it along the row; a row of
    eight ends with one card after 3 rounds, and four rows add their four
    cards at the front in 2 more. If the lone adder wins, that is the
    overhead of slide 36, seen in the room.

    **Before the lecture:** run
    `~/micromamba/envs/figures/bin/python -I figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py --measure`
    on the lecture's laptop; it waits for a quiet machine (close the other programs) and rewrites
    `p13_overhead.json` and `p13_amdahl.json`, which the demos of slides 37
    and 44 read; the numbers of slides 34–37 and 42–44 follow from them and
    are printed at the end of the run. It keeps the recorded ping unless
    `--ping` is given. Record `ping -c 4
    cern.ch` on macOS and `ping cern.ch` in Git Bash and replace the lines
    of slide 50. Run the student's prompt of slide 35 on the room's own
    chat tools (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine row if the answer differs.

    **Skip list, in this order:** `PacketRoute` (slide 52, 3 min; its
    numbers are on 47, 48, 50 and 51); the clip of slide 11 (2 min; its Ask
    moves to slide 10); slide 56 (1.5 min); slide 15 (2 min).

    **Minutes:** the notes of slides 1–59 add up to 125 min: inside the
    band of 105–145, above the 110–118 the plan aimed at. Without the first
    two items of the skip list it is 120 min.

    **A Business School block:** slide 3, read as "one column of 91 583
    numbers, 3.9 MB, from CERN Open Data record 401"; then slides 28–57;
    then the Recap's rows Cores and Machines. Slides 10–14 (the chips) can
    open the block: 73.5 min without them, 83 with them.

## Check yourself

1. 1 in 400.
2. An FPGA.
3. 40%.
4. 5.
5. 10.
6. 80 s.

## Paired seminar

[Seminar 13 · Computing](../seminars/seminar_13.md): a run time measured,
the smallest of five; the lecture's prompt run live; one step vectorised;
the ± of the kept share by resampling, split over processes; CSV against
Parquet on a month of New York taxi trips; then a problem on twelve months
of green-taxi trips. It ends with each student's project run in a fresh
clone, and timed.
