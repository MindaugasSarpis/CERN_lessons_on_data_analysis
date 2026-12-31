# P9 · Uncertainty of a Measurement: the numbers

Checked 17 December 2026 for the brief
`docs/superpowers/specs/2027-briefs/P9-09-uncertainty-of-a-measurement.md`.
Script: `figures/src/data2027/p9_09_uncertainty_of_a_measurement.py`, run with
the canonical environment in isolated mode:

```bash
~/micromamba/envs/figures/bin/python -I figures/src/data2027/p9_09_uncertainty_of_a_measurement.py
```

It reads four files from `~/claude_sessions/data-cache/course2027/p9/`
(fetching any that are missing), stops if a SHA-256 differs from the one
recorded here, and writes `lectures/content/data2027/p9.json` (every number:
value, unit, how, the brief's value and whether it agrees, and for a
published number its address and the quoted line),
`p9_michelson.json` (the 100 runs with `Expt`, date and temperature, for
`MeanSpread`) and `p9_rutherford.json` (the 1910 table, its four parts, the
expected bars by Poisson's expression and by 100 000 simulated sets). Two
runs give byte-identical output (checked with `cmp` on 17 Dec 2026). Every
random number is a NumPy `default_rng(2027)` draw, stored in the JSON files;
the demo components replay the stored draws, so the notes, the page and the
screen show one run. Only numpy is used (2.5.0 in `figures`); no package was added.

Everything under "generated" below this file's marker is rewritten by the
script on every run; the text above it is kept.

## Data sets

| Data set | Address | Licence (from the source's own page) | Bytes | Rows | SHA-256 |
|--|--|--|--|--|--|
| Michelson 1879, R `morley` | https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv | R package `datasets`, "License: Part of R" (R's DESCRIPTION); R FAQ 2.11: "R is released under the GNU General Public License (GPL), version 2 or version 3". Rdatasets README: "I made a good faith effort to determine the license under which the actual data … were distributed, but I was unable to find a definitive answer." Measurements of 1879: public domain. | 1283 | 100 (+ header `rownames,Expt,Run,Speed`) | `a351aa18c2cc85e25c3f8f2496ac4af35e87c7c0b79304422337f3957df110de` |
| Newcomb 1882, MASS `newcomb` | https://vincentarelbundock.github.io/Rdatasets/csv/MASS/newcomb.csv | MASS 7.3-66 on CRAN: "License: GPL-2 \| GPL-3"; measurements of 1882: public domain | 401 | 66 (+ header `rownames,dat`) | `fa1289ffe98f14d79cc26758999a4b68f63e6821fc1c0b700be193490bbefb9e` |
| Michelson's paper, "Experimental Determination of the Velocity of Light Made at the U.S. Naval Academy, Annapolis" (text and table) | https://www.gutenberg.org/cache/epub/11753/pg11753.txt (ebook #11753, page images from Case Western Reserve University) | Project Gutenberg License; public domain in the US | 97 564 | 100 table rows | `5b58495b9c65c6b56c727981552ef12de165dc74d1ffb1e079ff5c4e7099cabc` |
| Rutherford, Geiger, Bateman, "The probability variations in the distribution of α particles", Phil. Mag. 20 (1910) 698–707, doi:10.1080/14786441008636955 | https://zenodo.org/records/1430880/files/article.pdf | Zenodo record 1430880: licence `cc-zero` (CC0), access `open` (Zenodo API, 17 Dec 2026); published 1910 | 460 566 | 15 (table typed into the script; the scan is SHA-checked) | `01204acbf0898ef9b3cbe75b1a4281592413e2755096c0863999bbd914127021` |

Help pages read the same day (not data, the source of the reference values
and of the column meanings):
`https://vincentarelbundock.github.io/Rdatasets/doc/datasets/morley.html`,
`…/doc/MASS/michelson.html`, `…/doc/HistData/Michelson.html`,
`…/doc/MASS/newcomb.html`.

### What the files are, checked against the originals

- **`morley.csv` is Michelson's own table, row by row.** The column
  "Velocity of light in air, in kilometers" of the paper's table, minus
  299 000, equals `Speed` for all 100 rows in the same order (asserted by the
  script). The first row is June 5 1879, the last July 2.
- **Each of the 100 values is a "set" of ten readings**, not one reading:
  "This was repeated till ten observations were taken, when the mirror was
  stopped, temperature noted, and beats counted. This was called a set of
  observations. Usually five such sets were taken morning and evening."
- **The five `Expt` blocks are not Michelson's experiments** (facts item 3).
  Blocks of 20 rows span June 5–13, June 13–17, June 17–20, June 21–24,
  June 26–July 2; the boundaries between Expt 1 and 2 and between Expt 2 and
  3 fall between two sets of the same day (June 13, June 17). The HistData
  help page: "Stigler (1977) … divided the 100 measurements into 5 sets of 20
  each." So "blocks of 20 consecutive runs" is right, "experiments" (R's
  `morley` help page, the design) is not; slides 42, 43, 52 must not say
  "experiments".
- **The 1910 table is verified entry by entry** against the scan (p. 701):
  the Sum row 57 203 383 525 532 408 273 139 45 27 10 4 0 1 1, 10097
  particles, 2608 intervals, average 3·87. The four printed parts I–IV are
  typed too; the script asserts that they add up to the Sum row and that
  their printed totals (3179/792, 2334/596, 2373/632, 2211/588) and averages
  (4·01, 3·92, 3·75, 3·76) follow.

## Published numbers and quotes (opened 17 Dec 2026)

| Number | Value | Source | Quoted line |
|--|--|--|--|
| *c* | 299 792 458 m/s, exact | https://physics.nist.gov/cgi-bin/cuu/Value?c | "299 792 458 m s-1 … (exact) … Source: 2022 CODATA". "Exact since 1983": not on that page, not checked (UNVERIFIED as a date). |
| reference on `morley`'s scale | 734.5 (299 734.5 km/s) | MASS `michelson` help; HistData `Michelson` help | MASS: "The currently accepted value, on this scale of measurement, is 734.5." HistData: "The "true" value is taken to be 734.5, arrived at by taking the "true" speed of light in a vacuum to be 299,792.5 km/sec, and adjusting for the velocity in air." |
| Michelson's final result | 299 852; +12; 299 864; +80; 299 944 ± 51 km/s; "299940" | Gutenberg #11753 | "The mean value of V from the tables is 299852 / Correction for temperature +12 / Velocity of light in air 299864 / Correction for vacuo 80 / Velocity of light in vacuo 299944±51" and "The final value of the velocity of light from these experiments is then--299940 kilometers per second" |
| his ± | ± 51 km/s, constant errors plus probable error | Gutenberg #11753 | "the total constant error, in the most unfavorable case, where the errors are all in the same direction, would be .00015. Adding to this the probable error of the result, .00002, we have for the limiting value of the error of the final result ±.00017. This corresponds to an error of ±51 kilometers." |
| his scatter numbers | mean 299 852; "Average difference from mean 60"; "Probable error ± 5" | Gutenberg #11753 | as quoted; the file gives a mean absolute deviation of 61.2 and 0.6745 × 7.90 = 5.33 |
| dates, place | June 5 – July 2, 1879; U.S. Naval Academy, Annapolis; letter dated "Washington, February 20, 1880" | Gutenberg #11753 | "The first of the final series of observations was made on June 5." |
| path | 1986.23 ft = 605.40 m between the mirrors (1210.8 m there and back) | Gutenberg #11753 | "1986.23. True distance between mirrors." |
| vacuum correction → n of air | 80 ÷ 299 864: n − 1 = 2.668 × 10⁻⁴ | Gutenberg #11753 | "The correction for the velocity of light in vacuo is found by multiplying the speed in air by the index of refraction of air, at the temperature of the experiments. … This correction, in kilometers, is +80." |
| refractive index of standard air | n − 1 = 2.763 to 2.805 × 10⁻⁴ for λ = 0.65 to 0.45 µm | https://refractiveindex.info/?shelf=other&book=air&page=Ciddor (Ciddor, Appl. Opt. 35, 1566, 1996) | "n−1 = 0.05792105/(238.0185−λ⁻²) + 0.00167917/(57.362−λ⁻²)"; "Standard air: dry air at 15 °C, 101.325 kPa and with 450 ppm CO2 content." |
| 1910 setup | polonium, zinc sulphide screen, microscope, chronograph tape keyed by hand, 5 days, 7·5 s | Zenodo 1430880 | "The source of radiation was a small disk coated with polonium, which was placed inside an exhausted tube, closed at one end by a zinc sulphide screen. The scintillations were counted in the usual way by means of a microscope on an area of about one sq. mm. of screen. During the time of counting (5 days) … The scintillations were recorded on a chronograph tape by closing an electric circuit by hand at the instant of each scintillation." "… for successive intervals of 7·5 seconds." The paper does not say which of the two authors counted. |
| 1910 "4 particles" | 532 against 508: +4.7% | Zenodo 1430880 | "The difference is most marked for four α particles, where the observed number is nearly 5 per cent. larger than the theoretical." |
| Higgs boson mass | 125.09 ± 0.21 (stat) ± 0.11 (syst) GeV, ATLAS + CMS, 2015 | https://pdglive.lbl.gov/DataBlock.action?node=S126M ; https://arxiv.org/abs/1503.07589 | pdgLive ("2026 release"), H MASS: "125.09 ±0.21 ±0.11 … AAD 2015B LHC pp, 7, 8 TeV", among the entries used for "125.13 ±0.11 OUR AVERAGE Error includes scale factor of 1.5." arXiv abstract: "m_H = 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV". |
| Newcomb's reference | 33.02 (time = 24.8 + value ÷ 1000 µs) | MASS `newcomb` help | "The given values divided by 1000 plus 24.8 give the time in millionths of a second for light to traverse a known distance. The 'true' value is now considered to be 33.02." |
| The quote | "It is better to be vaguely right than exactly wrong." | https://www.gutenberg.org/cache/epub/18440/pg18440.txt, Carveth Read, *Logic: Deductive and Inductive*, ch. XXII § 2 | "Even in reasoning upon some subjects, it is a mistake to aim at an unattainable precision. It is better to be vaguely right than exactly wrong." The text lists "First Edition, June 1898 (Grant Richards)" and later editions up to 1920; that the sentence stands in the 1898 edition itself is not checked. |

## Disagrees with the brief

1. **Slide 12, the squared deviations row by row.** The brief's rows (854.4,
   1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, …) are computed with the
   unrounded mean 10 097 ÷ 2608 = 3.871549, but the slide writes 3.8715 in
   the step. With 3.8715 the rows are 854.3, 1673.8, 1341.5, 398.7, 8.8,
   519.6, 1236.8, 1360.5, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6. The sum
   is 9636.0 either way. Fix: write 854.3 + 1673.8 + … on the slide, or write
   the mean as 3.87155. (Section 12, issue 9 of the brief says the slide uses
   3.8715 "for both": then the second term is 1673.8, not 1673.9.)
2. **Slide 26, "one width out: 25.2 × 0.61 = 15.3".** 25.2 × 0.61 = 15.37,
   which rounds to 15.4. The curve's value is 15.31 (25.25 × 0.6065). Fix:
   "25.2 × 0.607 = 15.3" (15.30). The other per-bin values (25.2, 3.4, 0.28)
   agree.
3. **Slide 20 and `PropagateBand`, the two changes.** From the four-digit
   rate shown, 1 ÷ 0.5213 − 1 ÷ 0.5162 = −0.01895 (−0.0190) and
   1 ÷ 0.5111 − 1 ÷ 0.5162 = +0.01933 (+0.0193). The brief's −0.0189 and
   +0.0194 are the differences of the rounded rows (1.9183 − 1.9372,
   1.9566 − 1.9372). The rows themselves agree. A component that computes
   the change from its inputs prints −0.0190 and +0.0193; the slide table
   must say which it shows. The result 1.937 ± 0.019 s is unchanged.
4. **Refractive index (D1, facts item 1).** Ciddor's formula for standard
   air, scaled by density to the table's mean temperature (76.4 °F =
   24.7 °C, from the 100 sets) at 101 325 Pa, gives n − 1 = 2.67 to
   2.71 × 10⁻⁴ for λ = 0.65 to 0.45 µm, not 2.7 to 2.9 × 10⁻⁴; Michelson's
   own +80 km/s gives 2.668 × 10⁻⁴. So *c* ÷ n = 299 711.1 to 299 712.5 km/s,
   22 to 23 km/s under 299 734.5 (brief: 299 705 to 299 712, 22 to 29).
   With the brief's own n − 1 = 2.9 × 10⁻⁴, *c* ÷ n is 299 705.5, which
   rounds to 299 706, not 299 705. Humidity (ignored here) lowers n − 1
   slightly, which only strengthens the point: 734.5 is not *c* ÷ n.
5. **D1, the origin of 734.5: not explained by Michelson's paper.** The 1880
   paper's own corrections are +12 (temperature) and +80 (vacuum), 92 km/s,
   to 299 944 ± 51; undoing them from *c* gives 299 700.5 on the file's
   scale, not 299 734.5. The brief's 299 910 ± 50 (and its "1882 revision
   took 34 km/s off") is not in the paper; Wikipedia's Michelson article says
   "Michelson published his result of 299,910 ± 50 km/s in 1879", with no
   primary source opened. *c* − 734.5 − 299 000 = 57.96 km/s and
   299 910 − 299 852.4 = 57.6 km/s are both computed, but the link is
   UNVERIFIED: Stigler 1977, Table 6 could not be opened (Project Euclid
   answered every request with an Incapsula block page on 17 Dec 2026, tried
   by curl and by fetch). By the brief's own rule ("If the paper does not
   explain the 58 km/s, use the left column"), the left column applies:
   59.9 km/s, 7.6 standard errors (7.59), 3.9 with the blocks (3.90), 3.4,
   15.2, 76 for N = 20, 400, 10 000 (all computed). If the right column is
   kept, its "c minus the 58 km/s of Michelson's own corrections" is not
   supported; the HistData wording ("adjusting for the velocity in air") is
   what the sources say.
6. **Publication year (data card row "Who made it").** The paper's letter
   of transmittal is dated "Washington, February 20, 1880"; the R help pages
   cite it as Michelson (1882), Astronomic(al) Papers 1, with pages 135–8
   (`morley`) or 109–145 (HistData). Which year the printed volume bears is
   not settled by any page opened (UNVERIFIED).
7. **Seeded numbers (facts item 10), Python seed 2027.** These are draws;
   the brief's values came from another seed or generator. Slide 32: spread
   of 2000 simulated sums 5.03 (brief 4.93, "with the kit's seed"). Slide 38:
   spreads of 1000 means 80.6, 38.9, 19.1, 17.1, 7.90 for N = 1, 4, 16, 20,
   100 (brief 79.5, 39.5, 19.6, 18.0, 7.9); the spread of 1000 means is itself
   uncertain by about 1 ÷ √1998 = 2.2%, so both sets are consistent with
   79.0, 39.5, 19.8, 17.7, 7.9. Slide 39: 40 of the first 50 intervals hold
   852.4, and 68.4% of 2000 (brief 31 of 50, 68.6%). The figure script and
   the components now replay the script's stored draws, and the notes quote them.
8. **Seminar example 5 depends on the order of draws.** The brief's 1.625
   and 2.403 s come out only when the σ = 0.1 draw uses the same generator
   after the σ = 0.0051 line (one script, one `rng`); a fresh
   `default_rng(2027)` gives 1.622 and 2.396. The page must print the code
   exactly as run. Over seeds 0–19 the 16th percentile lies in 1.622–1.627
   and the 84th in 2.392–2.402 s ("stable to 0.005" holds for the first, the
   second spans 0.011).
9. **The room's total (slide 11 note, section 4).** "50 doubles in 300
   rolls, expected within about ± 7" is √50 = 7.1, the root rule; the
   actual scatter of a total of doubles is √(300 × 1/6 × 5/6) = 6.5 (and 5.3,
   6.5, 7.5, 9.1 for 20, 30, 40, 60 students, against the brief's 6, 7, 8,
   10). Not wrong for the slide's purpose (it checks the root rule), but the
   note's "If asked" should say the same 0.91 applies to the total.
10. **Michelson's "about ± 50 km/s" (slide 47's If asked, facts item 4)**:
    verified as ± 51 km/s for 299 944 in vacuo, which the paper calls "the
    limiting value of the error of the final result" (constant errors in the
    same direction plus the probable error). The 299 910 ± 50 is not
    verified (item 5).
11. **Newcomb (facts item 11): not verified.** The distance (7442 m or
    7443.73 m) was not found in a source opened today. Neither reproduces
    33.02: d ÷ *c* gives 23.8 and 29.6 on the file's scale, and with air
    (Michelson's n) 30.5 and 36.2; 33.02 corresponds to a vacuum path of
    7444.75 m. The Solve numbers (26.21, 10.75, 1.32, z = −5.1; without −44
    and −2: 27.75, 5.08, 0.64, z = −8.3) and the bootstrap ± 1.32 agree.

Agree, among others: every number of section 1.1 (mean 852.4, s 79.01,
7.90, bins, 67/97/100, block means, 34.37, 15.37, per-block s, first 20
against the other 80, z = 2.88, 0.39%, the windows 55.7, 34.5, 32.4),
section 1.2 (3.8715, 9636.0, 1.92, 1.97, 0.5162 ± 0.0051, 1.937 ± 0.019,
Poisson's 15 expected values, 8 of 12 bars with both the expression and the
100 000-set average, 20.2 and 22.5), the dice shares and tallies, the
Gaussian areas, For the Curious 2 (70.65, 70.63, 68.3), the PDG entry and
its 0.24 and 0.15, and every Check Yourself answer.

Bateman's printed "Theoretical values" row ends "1 4 1" for 12, 13, 14
particles, where the expression gives 1.3, 0.4, 0.1: the decimal points of
the last two seem lost in print. Use the computed row, not the printed one.

## Added after the review of 22 December 2026

- **Four references** (`ref4.*`): the R packages' 734.5 is not derived in
  any source opened, so it no longer stands alone. Offsets of the mean:
  117.9 (734.5), 140.4 (*c* ÷ 1.00027 = 299 712, air at 24.7 °C, green
  light), 151.9 (*c* − 80 − 12), 59.9 km/s (*c* in vacuum, another scale).
  The + 12 is not about the air: Michelson's paper adds it for the thermal
  expansion of the micrometer screw, brass scale and steel tape, and the
  table's values lack it. *c* − 80 and *c* ÷ n agree to 0.6 km/s.
- **The four parts of the 1910 table** (`parts.*`): the paper, p. 702: "For
  convenience the tape was measured up in four parts, the results of which are
  given separately in horizontal columns I. to IV." They are separate
  stretches of one tape, so separate counts; that I to IV follow the tape in
  time is likely and not stated. P. 699: "in order to correct for the decay,
  the polonium was moved daily closer to the screen". Parts I and II against
  III and IV: 3.972 ± 0.053 and 3.757 ± 0.055 (the review writes 0.054;
  √5513 ÷ 1388 = 0.0535 rounds to 0.053), z = 2.78, 0.54% of cases.
- **Sums of neighbouring runs** (`pairs.*`): the review's middle term, +3341,
  is the average over all 99 neighbouring pairs; over the 50 pairs whose sums
  scatter by 137.0 it is 2 × 3108 = 6215 (÷ 49), r = 0.50, and 12 553 + 6215 =
  18 768 = 137.0² exactly.
- **The bars of 1910 in their own ±** (`rg.dev_in_own_root`): the bars drawn are
  ± √count, so the count at 8 lies 3.4 of its bars from the line; in roots
  of the expected 68.0 it is 2.8 (the review's number).
- **PDG scale factor**: section 5.2.2 of the introduction to the Review of
  Particle Physics, 2024, read; the quote is in `blocks.factor`.
- **Higgs boson mass, 2012**: both abstracts read on arXiv, 22 December 2026.

<!-- generated -->

## Data sets (generated)

| Key | Address | Licence | Bytes | Rows | SHA-256 |
|--|--|--|--|--|--|
| morley | https://vincentarelbundock.github.io/Rdatasets/csv/datasets/morley.csv | R package `datasets` ("License: Part of R"; R is released under the GNU GPL, version 2 or version 3, R FAQ 2.11); the measurements of 1879 are public domain. Rdatasets README: "I made a good faith effort to determine the license ... but I was unable to find a definitive answer." | 1283 | 100 | `a351aa18c2cc85e25c3f8f2496ac4af35e87c7c0b79304422337f3957df110de` |
| newcomb | https://vincentarelbundock.github.io/Rdatasets/csv/MASS/newcomb.csv | R package MASS 7.3-66, "License: GPL-2 | GPL-3" (CRAN page); the measurements of 1882 are public domain. | 401 | 66 | `fa1289ffe98f14d79cc26758999a4b68f63e6821fc1c0b700be193490bbefb9e` |
| michelson1880 | https://www.gutenberg.org/cache/epub/11753/pg11753.txt | Project Gutenberg License (public-domain text, US); paper dated Washington, February 20, 1880. | 97564 | 100 | `5b58495b9c65c6b56c727981552ef12de165dc74d1ffb1e079ff5c4e7099cabc` |
| rutherford1910 | https://zenodo.org/records/1430880/files/article.pdf | Zenodo record 1430880, licence cc-zero (CC0), access open; published 1910, public domain. | 460566 | 15 | `01204acbf0898ef9b3cbe75b1a4281592413e2755096c0863999bbd914127021` |

## Every number (generated)

| Name | Value | Unit | How | From | Brief | Agrees |
|--|--|--|--|--|--|--|
| `michelson.rows` | 100 | rows | rows of morley.csv | computed: morley.csv | 100 | yes |
| `michelson.first_row` | 001,1,1,850 | text | first data line of morley.csv | computed: morley.csv |  |  |
| `michelson.paper_table_equals_file` | True | bool | Speed + 299000 equals the column 'Velocity of light in air, in kilometers' of Michelson's table (Gutenberg #11753), row by row, all 100 in the same order | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `michelson.mean` | 852.4 | km/s − 299 000 | mean of Speed | computed: morley.csv | 852.4 | yes |
| `michelson.mean_full` | 299852 | km/s | 299 000 + mean | computed: morley.csv | 299852.4 | yes |
| `michelson.s` | 79.0105 | km/s | standard deviation, N − 1 | computed: morley.csv | 79.01 | yes |
| `michelson.s_ddof0` | 78.6145 | km/s | standard deviation dividing by N (numpy std() default) | computed: morley.csv | 78.61 | yes |
| `michelson.se` | 7.90105 | km/s | s ÷ √100 | computed: morley.csv | 7.90 | yes |
| `michelson.min_max_median` | 620, 1070, 850 | km/s − 299 000 | smallest, largest, median | computed: morley.csv | 620, 1070, 850 | yes |
| `michelson.mean_abs_dev` | 61.24 | km/s | mean of |value − mean| (Michelson printed 60, rounded to tens) | https://www.gutenberg.org/cache/epub/11753/pg11753.txt |  |  |
| `michelson.set_definition` | 10 | observations per set | each of the 100 values is one 'set' of ten micrometer readings | https://www.gutenberg.org/cache/epub/11753/pg11753.txt |  |  |
| `michelson.probable_error` | 5.32926 | km/s | 0.6745 × s ÷ √100 (the probable error of the 19th century): Michelson printed 'Probable error ± 5' | computed: morley.csv | 5 | yes |
| `slide5.first4` | 850, 740, 900, 1070 | km/s − 299 000 | the first four runs | computed: morley.csv | 850, 740, 900, 1070 | yes |
| `slide5.first4_sum` | 3560 | km/s | sum of the first four | computed: morley.csv | 3560 | yes |
| `slide5.first4_mean` | 890 | km/s − 299 000 | mean of the first four | computed: morley.csv | 890.0 | yes |
| `slide5.first4_deviations` | -40, -150, 10, 180 | km/s | run − 890 | computed: morley.csv | −40, −150, 10, 180 | yes |
| `slide5.first4_ss` | 56600 | (km/s)² | sum of squared deviations | computed: morley.csv | 56600 | yes |
| `slide5.first4_var` | 18866.7 | (km/s)² | ÷ (4 − 1) | computed: morley.csv | 18866.7 | yes |
| `slide5.first4_s` | 137.356 | km/s | square root | computed: morley.csv | 137.4 | yes |
| `slide6.bins_50` | 1, 1, 6, 12, 27, 28, 10, 11, 3, 1 | measurements per 50 km/s | bins of 50 km/s from 600, left edge included | computed: morley.csv | 1, 1, 6, 12, 27, 28, 10, 11, 3, 1 | yes |
| `slide23.marks` | 615.368, 694.379, 773.389, 852.4, 931.411, 1010.42, 1089.43 | km/s − 299 000 | x̄ + k s for k = −3 … +3 | computed: morley.csv | 615.4, 694.4, 773.4, 852.4, 931.4, 1010.4, 1089.4 | yes |
| `slide23.bin_counts_at_marks` | 1, 1, 12, 28, 10, 3, 1 | measurements | count of the 50 km/s bin that holds each mark | computed: morley.csv | 1, 1, 12, 28, 10, 3, 1 | yes |
| `slide23.bin_beside_centre` | 27 | measurements | the bin left of the centre's bin (800–850) | computed: morley.csv | 27 | yes |
| `slide28.inside_1_2_3_s` | 67, 97, 100 | of 100 | values with |x − x̄| < k s | computed: morley.csv | 67, 97, 100 | yes |
| `slide29.outside_2s` | 620, 650, 1070 | km/s − 299 000 | the values beyond 2 s | computed: morley.csv | 620, 650, 1070 | yes |
| `slide22.z_1070_740_850_620` | 2.75443, -1.42278, -0.0303797, -2.94177 |  | (x − 852.4) ÷ 79.0 with the slide's rounded inputs | computed: arithmetic on the brief's stated inputs | 2.75, −1.42, −0.03, −2.94 | yes |
| `slide22.z_1070_unrounded` | 2.75406 |  | (1070 − x̄) ÷ s, unrounded inputs | computed: morley.csv | 2.75 | yes |
| `slide24.heights` | 0.606531, 0.135335, 0.011109 | of the top | e^(−z²/2) for z = 1, 2, 3 | computed: arithmetic on the brief's stated inputs | 0.61, 0.14, 0.011 | yes |
| `slide24.e_powers` | 1.64872, 7.38906, 90.0171 |  | e^0.5, e^2, e^4.5 | computed: arithmetic on the brief's stated inputs | 1.649, 7.39, 90.0 | yes |
| `slide26.sqrt_2pi` | 2.50663 |  | √(2π) | computed: arithmetic on the brief's stated inputs | 2.507 | yes |
| `slide26.top_density` | 0.0050499 | per km/s | 1 ÷ (79.0 × √(2π)) | computed: arithmetic on the brief's stated inputs | 0.005049 | **no** |
| `slide26.curve_per_bin` | 25.2495, 15.3146, 3.41715, 0.280497 | values per 50 km/s bin | top × 100 × 50 × e^(−z²/2), z = 0, 1, 2, 3 | computed: arithmetic on the brief's stated inputs | 25.2, 15.3, 3.4, 0.28 | yes |
| `slide26.top_slide_arith` | 198.053, 0.00504915, 25.2458 |  | 79.0 × 2.507; its inverse; × 100 × 50 | computed: arithmetic on the brief's stated inputs | 198.053, 0.005049, 25.2 | yes |
| `slide26.one_width_slide_arith` | 15.372 | values per bin | 25.2 × 0.61 as on the slide | computed: arithmetic on the brief's stated inputs | 15.3 | **no** |
| `slide26.one_width_fixes` | 15.2964, 15.3141 | values per bin | 25.2 × 0.607; 25.25 × 0.6065 | computed: arithmetic on the brief's stated inputs |  |  |
| `height.mark_counts` | 28, 12, 10, 1, 3, 1, 1 | measurements | the bins holding x̄ + k s, k = 0, −1, +1, −2, +2, −3, +3 | computed: arithmetic on the brief's stated inputs | 28, 12, 10, 1, 3, 1, 1 | yes |
| `height.mark_roots` | 5.2915, 3.4641, 3.16228, 1, 1.73205, 1, 1 | measurements | √n of each | computed: arithmetic on the brief's stated inputs | 5.3, 3.5, 3.2, 1.0, 1.7, 1.0, 1.0 | yes |
| `height.top_per_bin` | 39.8942, 25.2495, 13.2981 | values per 50 km/s bin | 100 × 50 ÷ (σ √(2π)), σ = 50, 79.0, 150 | computed: arithmetic on the brief's stated inputs | 39.9, 25.2, 13.3 | yes |
| `slide27.areas_1_2_3` | 68.2689, 95.45, 99.73 | % | erf(z ÷ √2) | computed: arithmetic on the brief's stated inputs | 68.3, 95.4, 99.7 | yes |
| `slide27.area_1_96` | 95.0004 | % | erf(1.96 ÷ √2) | computed: arithmetic on the brief's stated inputs | 95.0 | yes |
| `slide27.area_2_9` | 99.6268 | % | erf(2.9 ÷ √2) | computed: arithmetic on the brief's stated inputs | 99.6 | yes |
| `slide27.ends_z1` | 773.389, 931.411 | km/s − 299 000 | x̄ ∓ s | computed: morley.csv | 773.4, 931.4 | yes |
| `slide29.expected_beyond_2` | 4.55003 | of 100 values | 100 × (1 − 0.9545) | computed: arithmetic on the brief's stated inputs | 4.6 | yes |
| `slide46.beyond` | 31.7311, 4.55003, 0.26998, 0.373163 | % | 100 × (1 − erf(|z| ÷ √2)), |z| = 1, 2, 3, 2.9 | computed: arithmetic on the brief's stated inputs | 31.7, 4.6, 0.27, 0.4 | yes |
| `slide31.mean_square` | 25 |  | (49 + 1 + 1 + 49) ÷ 4 | computed: arithmetic on the brief's stated inputs | 25 | yes |
| `slide33.sqrt_3_4` | 5 |  | √(3² + 4²) | computed: arithmetic on the brief's stated inputs | 5 | yes |
| `slide32.presets` | 1.41421, 111.723, 10.0499 |  | √(σ₁² + σ₂²) for (1, 1), (79, 79), (10, 1) | computed: arithmetic on the brief's stated inputs | 1.41, 111.7, 10.05 | yes |
| `slide34.sum_two` | 111.723 | km/s | √(79.0² + 79.0²) | computed: arithmetic on the brief's stated inputs | 111.7 | yes |
| `slide34.sum_two_sq` | 12482 | (km/s)² | 79.0² + 79.0² | computed: arithmetic on the brief's stated inputs | 12482 | yes |
| `slide35.s_sqrtN` | 111.723, 158, 790 | km/s | 79.0 × √N for N = 2, 4, 100 | computed: arithmetic on the brief's stated inputs | 111.7, 158.0, 790 | yes |
| `slide36.790_over_100` | 7.9 | km/s | 790 ÷ 100 | computed: arithmetic on the brief's stated inputs | 7.9 | yes |
| `slide38.s_over_sqrtN` | 79.0105, 55.8689, 39.5053, 19.7526, 17.6673, 7.90105, 3.95053, 0.790105 | km/s | s ÷ √N, N = 1, 2, 4, 16, 20, 100, 400, 10 000 | computed: morley.csv | 79.0, 55.9, 39.5, 19.8, 17.7, 7.9, 3.95, 0.79 | yes |
| `slide40.runs_needed` | 400, 10000 | runs | 100 × 2², 100 × 10² | computed: arithmetic on the brief's stated inputs | 400, 10000 | yes |
| `slide51.printed_se` | 7.901054781905178 | text | repr of s ÷ √100 as Python prints it | computed: morley.csv |  |  |
| `ref.c` | 299792 | km/s | speed of light in vacuum (exact) | https://physics.nist.gov/cgi-bin/cuu/Value?c | 299792.458 | yes |
| `ref.file_scale` | 299734 | km/s | the 'true' value on the file's scale, 734.5 + 299 000 | https://vincentarelbundock.github.io/Rdatasets/doc/MASS/michelson.html ; https://vincentarelbundock.github.io/Rdatasets/doc/HistData/Michelson.html | 299734.5 | yes |
| `ref.c_minus_ref` | 57.958 | km/s | c − 299 734.5 | computed: arithmetic on the brief's stated inputs | 58 | yes |
| `open.mean_minus_ref` | 117.9 | km/s | x̄ − 734.5 | computed: morley.csv | 117.9 | yes |
| `open.z_ref_se` | 14.9221 |  | (x̄ − 734.5) ÷ (s ÷ √100) | computed: morley.csv | 14.9 | yes |
| `open.z_ref_slide_arith` | 14.9241 |  | 117.9 ÷ 7.9 as on slide 41 | computed: morley.csv | 14.9 | yes |
| `open.z_ref_blocks` | 7.67001 |  | (x̄ − 734.5) ÷ 15.37 | computed: morley.csv | 7.7 | yes |
| `open.z_ref_blocks_slide_arith` | 7.65584 |  | 117.9 ÷ 15.4 as on slide 43 | computed: morley.csv | 7.7 | yes |
| `open.z_ref_N` | 6.67335, 14.9221, 29.8441, 149.221 |  | 117.9 ÷ (s ÷ √N), N = 20, 100, 400, 10 000 (the band demo) | computed: morley.csv | 6.7, 14.9, 29.8, 149 | yes |
| `open.band_pm` | 17.6673, 7.90105, 3.95053, 0.790105 | km/s | s ÷ √N for the band demo's chips | computed: morley.csv | 18, 7.9, 4.0, 0.79 | yes |
| `open.mean_minus_c` | 59.942 | km/s | 299 000 + x̄ − c (design's left column) | computed: morley.csv | 59.9 | yes |
| `open.z_c` | 7.58658, 3.89954, 3.39282, 15.1732, 75.8658 |  | (x̄ − c) ÷ 7.90, ÷ 15.37, ÷ s/√N for N = 20, 400, 10 000 (D1 left column) | computed: morley.csv | 7.6, 3.9, 3.4, 15.2, 76 | yes |
| `exit.rounded` | 299852, 118 | km/s | the exit object's rounded value and distance | computed: morley.csv | 299852, 118 | yes |
| `blocks.means` | 909, 856, 845, 820.5, 831.5 | km/s − 299 000 | means of Expt 1–5 (20 consecutive runs each) | computed: morley.csv | 909.0, 856.0, 845.0, 820.5, 831.5 | yes |
| `blocks.s_of_means` | 34.3719 | km/s | s of the five block means | computed: morley.csv | 34.37 | yes |
| `blocks.se_from_blocks` | 15.3716 | km/s | 34.37 ÷ √5 | computed: morley.csv | 15.37 | yes |
| `blocks.expected_scatter` | 17.6673 | km/s | s ÷ √20 | computed: morley.csv | 17.67 | yes |
| `blocks.s_each` | 104.926, 61.1641, 79.1069, 60.0417, 54.2193 | km/s | s within each block | computed: morley.csv | 104.9, 61.2, 79.1, 60.0, 54.2 | yes |
| `blocks.se_each` | 23.4622, 13.6767, 17.6888, 13.4257, 12.1238 | km/s | s ÷ √20 within each block | computed: morley.csv | 23.5, 13.7, 17.7, 13.4, 12.1 | yes |
| `blocks.expt_is_consecutive` | True | bool | Expt = 1…5 in blocks of 20 rows, Run = 1…20 within each | computed: morley.csv |  |  |
| `blocks.date_spans` | June 5 – June 13, June 13 – June 17, June 17 – June 20, June 21 – June 24, June 26 – July 2 | dates 1879 | first and last date of each block of 20 rows in Michelson's table | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `blocks.boundaries_inside_a_day` | between Expt 1 and 2 (June 13), between Expt 2 and 3 (June 17) |  | block boundaries that fall between two sets of the same day in Michelson's table | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `compare.first20` | 909, 23.4622 | km/s | mean and s ÷ √20 of runs 1–20 | computed: morley.csv | 909.0, 23.5 | yes |
| `compare.other80` | 838.25, 64.5093, 7.21236 | km/s | mean, s, s ÷ √80 of runs 21–100 | computed: morley.csv | 838.25, 64.5, 7.21 | yes |
| `compare.diff` | 70.75 | km/s | 909.0 − 838.25 | computed: morley.csv | 70.75 | yes |
| `compare.combined` | 24.5457 | km/s | √(se₁² + se₂²), unrounded | computed: morley.csv | 24.5 | yes |
| `compare.z` | 2.88238 |  | difference ÷ combined, unrounded | computed: morley.csv | 2.88 | yes |
| `compare.slide45` | 70.7, 24.5782, 2.87653 |  | slide 45 arithmetic from the rounded 909.0, 838.3, 23.5, 7.2 | computed: morley.csv | 70.7, 24.6, 2.9 | yes |
| `compare.beyond_z` | 0.394687 | % | two-sided Gaussian share beyond |z| = 2.88 | computed: morley.csv | 0.39 | yes |
| `compare.block1_vs_4` | 3.27391, 0.00106071, 0.0106071 |  | z of block 1 against block 4; two-sided share beyond it; × 10 pairs | computed: morley.csv | 3.3, 0.0011, 0.011 | yes |
| `rolling.windows_scatter` | 97, 55.7183, 85, 34.5087, 81, 32.3608 | windows, km/s | every window of N neighbouring runs: count and s of the window means, N = 4, 16, 20 | computed: morley.csv | 97, 55.7, 85, 34.5, 81, 32.4 | yes |
| `michelson.paper_final` | 299852, 12, 299864, 80, 299944, 51 | km/s | Michelson's 'Final Result': mean, + temperature, in air, + vacuum, in vacuo ± limit | https://www.gutenberg.org/cache/epub/11753/pg11753.txt | 299852, 12, 299864, 80, 299944, 51 | yes |
| `michelson.paper_final_rounded` | 299940 | km/s | Michelson's quoted final value | https://www.gutenberg.org/cache/epub/11753/pg11753.txt |  |  |
| `michelson.paper_dates` | June 5, July 2 | 1879 | first and last date of the table | https://www.gutenberg.org/cache/epub/11753/pg11753.txt | June 5, July 2 | yes |
| `michelson.paper_letter_date` | Washington, February 20, 1880 | text | date of the transmittal letter | https://www.gutenberg.org/cache/epub/11753/pg11753.txt |  |  |
| `michelson.distance_mirrors` | 1986.23, 605.403 | feet, m | 1986.23 ft × 0.3048 m/ft | https://www.gutenberg.org/cache/epub/11753/pg11753.txt | 1986.23, 605 | yes |
| `michelson.light_path_round_trip` | 1210.81 | m | twice the distance between the mirrors | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `michelson.temp_F` | 58, 76.39, 90 | °F | lowest, mean, highest of the table's column 'Temperature, Fahr.' | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `michelson.temp_C_mean` | 24.6611 | °C | (mean °F − 32) × 5 ÷ 9 | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `air.n_minus_1_from_paper` | 0.000266788 |  | Michelson's vacuum correction ÷ speed in air, 80 ÷ 299 864 | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `air.c_over_n_paper` | 299712 | km/s | c ÷ (1 + 80 ÷ 299 864) | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `air.c_minus_michelson_corrections` | 299700 | km/s | c − (12 + 80): c on the scale of the file by the inverse of Michelson's own corrections | computed: Michelson's table and text (Gutenberg #11753) |  |  |
| `air.n_minus_1_std_15C` | 0.000280533, 0.000277838, 0.000276324 |  | Ciddor (1996) standard air at λ = 0.45, 0.55, 0.65 µm | https://refractiveindex.info/?shelf=other&book=air&page=Ciddor |  |  |
| `air.n_minus_1_at_mean_temp` | 0.000271433, 0.000268824, 0.00026736 |  | the same scaled by density to the table's mean temperature at 101 325 Pa (ideal gas; humidity ignored); the brief's range is 2.7 to 2.9 × 10⁻⁴ | computed: arithmetic on the brief's stated inputs |  |  |
| `air.c_over_n_range` | 299711, 299712 | km/s | c ÷ n for the largest and smallest n − 1 above | computed: arithmetic on the brief's stated inputs | 299705, 299712 | **no** |
| `air.c_over_n_brief_range` | 299706, 299712 | km/s | c ÷ 1.00029, c ÷ 1.00027 (the brief's range of n − 1) | computed: arithmetic on the brief's stated inputs | 299705, 299712 | **no** |
| `rg.table` | 57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1 | intervals | Sum row of the table, p. 701, for 0 … 14 particles | https://zenodo.org/records/1430880/files/article.pdf (Phil. Mag. 20, 1910, p. 701) | 57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1 | yes |
| `rg.parts_check` | True | bool | the four parts I–IV add up to the Sum row; their printed particle and interval totals (3179/792, 2334/596, 2373/632, 2211/588) and averages (4·01, 3·92, 3·75, 3·76) follow from them | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.particles` | 10097 | particles | Σ particles × intervals | computed: 1910 table (rate 10 097 ÷ 19 560) | 10097 | yes |
| `rg.intervals` | 2608 | intervals | Σ intervals | computed: 1910 table (rate 10 097 ÷ 19 560) | 2608 | yes |
| `rg.mean` | 3.87155 | particles per interval | 10 097 ÷ 2608 | computed: 1910 table (rate 10 097 ÷ 19 560) | 3.8715 | yes |
| `rg.sq_dev_rows` | 854.345, 1673.84, 1341.46, 398.744, 8.78452, 519.593, 1236.83, 1360.46, 767.003, 710.141, 375.585, 203.262, 0, 83.3295, 102.587 | particles² | intervals × (n − 3.8715)², row by row | computed: 1910 table (rate 10 097 ÷ 19 560) | 854.4, 1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6 | **no** |
| `rg.sq_dev_rows_exact_mean` | 854.367, 1673.9, 1341.53, 398.789, 8.77781, 519.548, 1236.77, 1360.42, 766.985, 710.127, 375.579, 203.259, 0, 83.3286, 102.586 | particles² | intervals × (n − 10 097 ÷ 2608)², unrounded mean | computed: 1910 table (rate 10 097 ÷ 19 560) | 854.4, 1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6 | yes |
| `rg.sq_dev_sum` | 9635.97 | particles² | sum of the rows (mean 3.8715) | computed: 1910 table (rate 10 097 ÷ 19 560) | 9636.0 | yes |
| `rg.sq_dev_sum_exact` | 9635.97 | particles² | the same with the unrounded mean | computed: 1910 table (rate 10 097 ÷ 19 560) | 9636.0 | yes |
| `rg.var` | 3.69619 | particles² | 9636.0 ÷ 2607 | computed: 1910 table (rate 10 097 ÷ 19 560) | 3.696 | yes |
| `rg.s` | 1.92255 | particles | s of the 2608 counts (np.repeat(...).std(ddof=1)) | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.9225 | yes |
| `rg.sqrt_mean` | 1.96763 | particles | √3.8715 | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.9676 | yes |
| `rg.time` | 19560, 326 | s, min | 2608 × 7.5 s | computed: 1910 table (rate 10 097 ÷ 19 560) | 19560, 326 | yes |
| `rg.sqrt_particles` | 100.484 | particles | √10 097 | computed: 1910 table (rate 10 097 ÷ 19 560) | 100.5 | yes |
| `rg.rate` | 0.516207, 0.00513721, 0.995185 | per s, per s, % | 10 097 ÷ 19 560; √10 097 ÷ 19 560; ratio | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.5162, 0.0051, 1.0 | yes |
| `rg.interval` | 1.93721, 0.0192788 | s | 1 ÷ rate; σ_rate ÷ rate² | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.937, 0.019 | yes |
| `rg.interval_slide_arith` | 1.93723 | s | 1 ÷ 0.5162 | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.9372 | yes |
| `rg.paper_7_5_s` | True | bool | the interval is 7.5 s = 1/8 minute | https://zenodo.org/records/1430880/files/article.pdf |  |  |
| `rg.paper_setup` | True | bool | source, screen, microscope, tape, hand key | https://zenodo.org/records/1430880/files/article.pdf |  |  |
| `rg.paper_4_is_5pc_high` | 4.72441 | % | 532 ÷ 508 − 1; the paper: 'nearly 5 per cent. larger' | https://zenodo.org/records/1430880/files/article.pdf | 5 | yes |
| `rg.expected_poisson` | 54.3144, 210.281, 407.057, 525.313, 508.444, 393.693, 254.034, 140.501, 67.9943, 29.2493, 11.324, 3.98558, 1.28587, 0.382945, 0.105899 | intervals | 2608 × e^(−x̄) x̄ⁿ ÷ n!, x̄ = 3.8715 | computed: 1910 table (rate 10 097 ÷ 19 560) | 54.3, 210.3, 407.1, 525.3, 508.4, 393.7, 254.0, 140.5, 68.0, 29.2, 11.3, 4.0, 1.3, 0.4, 0.1 | yes |
| `rg.theoretical_printed` | 54, 210, 407, 525, 508, 394, 254, 140, 68, 29, 11, 4, 1, 4, 1 | intervals | Bateman's 'Theoretical values' row as printed; 12, 13, 14 print 1, 4, 1 against 1.3, 0.4, 0.1 computed | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `ftc1.share_0` | 0.0208261 |  | e^(−3.8715) | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.0208 | yes |
| `rg.bar4` | 23.5561, 23.0651 | intervals | 532 − 508.4; √532 | computed: 1910 table (rate 10 097 ÷ 19 560) | 23.6, 23.1 | yes |
| `rg.bars_within_root_poisson` | 8 | of 12 | bars 0…11 with |n − expected| ≤ √n, Poisson expression | computed: 1910 table (rate 10 097 ÷ 19 560) | 8 | yes |
| `rg.bar4_scatter` | 20.2317, 22.5487 | intervals | √(508.4 × (1 − 508.4 ÷ 2608)); √508.4 | computed: 1910 table (rate 10 097 ÷ 19 560) | 20.2, 22.5 | yes |
| `rg.expected_sim_100k` | 54.3312, 210.354, 407.009, 525.316, 508.375, 393.784, 253.97, 140.553, 67.9793, 29.2234, 11.3086, 3.98941, 1.27962, 0.38399, 0.10802 | intervals | average bars of 100 000 simulated sets of 2608 intervals (each interval Binomial(100 000, 3.8715e-5); drawn as multinomial sets, the same distribution), seed 2027 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.expected_binomial_exact` | 54.3104, 210.273, 407.053, 525.319, 508.454, 393.7, 254.036, 140.499, 67.9913, 29.2467, 11.3224, 3.98479, 1.28552, 0.382811, 0.105853 | intervals | 2608 × Binomial(100 000, 3.8715e-5) pmf (the limit of the average) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.bars_within_root_sim` | 8 | of 12 | bars 0…11 with |n − simulated average| ≤ √n | computed: 1910 table (rate 10 097 ÷ 19 560) | 8 | yes |
| `slide14.two_sets_bar4` | 537, 512 | intervals | bar at 4 in two simulated sets of 2608 (seed 2027; the demo replays these sets) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.two_sets_s` | 1.92209, 1.93165 | particles | s of each simulated set | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.avg1000_bar4` | 508.748, 20.4087 | intervals | bar at 4 over 1000 simulated sets: average and spread (seed 2027) | computed: 1910 table (rate 10 097 ÷ 19 560) | 508, 20 | yes |
| `slide14.avg1000_noise` | 0.645378 | intervals | spread ÷ √1000: the ± left on the average | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.6 | yes |
| `slide14.mean100_s` | 10.0455 | particles | s of 2608 simulated counts at mean 100 (seed 2027) | computed: 1910 table (rate 10 097 ÷ 19 560) | 10 | yes |
| `slide14.mean16_s` | 4.01182 | particles | s of 2608 simulated counts at mean 16 | computed: 1910 table (rate 10 097 ÷ 19 560) | 4 | yes |
| `slide14.sets_bar4` | 537, 512, 522, 522, 488 | intervals | bar at 4 in the five stored sets at mean 3.8715: set1, set2 and rows 0 to 2 of the 1000 sets (seed 2027) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.sets_s` | 1.92209, 1.93165, 1.98346, 1.97137, 1.97562 | particles | s of each of the five stored sets at mean 3.8715 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.avg100k_bar4` | 508.375, 20.3014 | intervals | bar at 4 over the 100 000 sets of rg.expected_sim_100k: average and spread between sets | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.root_reach` | 8, 7, 10, 8, 8, 8 | of 12 | bars 0…11 with |n − average of 100 000 sets| ≤ √n: the 1910 table, then the five stored sets | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.mean100` | 10.0455, 10.0339, 100.453, 100.075, 65, 137, 104.043, 10.046 | particles; intervals | mean 100: s of the two stored sets (m100, then a second set drawn after m16); their means; smallest and largest count of the first; average and spread of the bar at 100 over 100 000 multinomial sets (pmf 0…199) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.mean16` | 4.01182, 3.9988, 258.735, 15.253 | particles; intervals | mean 16: s of the two stored sets (m16, then a second set); average and spread of the bar at 16 over 100 000 multinomial sets (pmf 0…59, divided by its sum) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.mean1` | 0.997142, 1.00397, 959.424, 24.538 | particles; intervals | mean 1: s of the two stored sets (drawn last in the binomial stream); average and spread of the bar at 1 over 100 000 multinomial sets (pmf 0…14) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide14.mean1_bars` | 1004, 925, 485, 145, 37, 12, 0, 0, 0, 947, 971, 467, 172, 44, 5, 2, 0, 0 | intervals | mean 1: the bars 0…8 of the first stored set, then of the second | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `ftc2.mean100_set` | 1822, 69.862 | of 2608, % | counts from 90 to 110 in the first stored set at mean 100 (the opening state of slide 57's demo) | computed: arithmetic on the brief's stated inputs |  |  |
| `ftc2.mean100_set2_avg` | 1856, 71.1656, 70.6734 | of 2608, %, % | counts from 90 to 110 in the second stored set at mean 100; the share of the same counts in the average of the 100 000 sets (slide 57's demo after "simulate" and after "average") | computed: arithmetic on the brief's stated inputs |  |  |
| `slide15.counts` | 100.484, 23.0651, 7.54983 |  | √10 097, √532, √57 | computed: 1910 table (rate 10 097 ÷ 19 560) | 100, 23, 7.5 | yes |
| `slide17.share` | 0.0218558, 0.00289488, 2.18558, 0.289488 |  | 57 ÷ 2608; √57 ÷ 2608; the same in % | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.0219, 0.0029, 2.19, 0.29 | yes |
| `slide17.share_full_rule` | 0.989012, 0.00286307 |  | √(1 − share); √n ÷ N × √(1 − share) | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.99, 0.0029 | yes |
| `slide18.quick` | 3, 6, 0.5 | %, parts, % | 36 ÷ 1200; √36; √36 ÷ 1200 | computed: arithmetic on the brief's stated inputs | 3.00, 6, 0.50 | yes |
| `slide19.rate_slide_arith` | 0.516207, 0.00513804 | per s | 10 097 ÷ 19 560; 100.5 ÷ 19 560 | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.5162, 0.0051 | yes |
| `slide20.nudge_4digit` | 1.93723, 1.91828, -0.0189524, 1.95656, 0.0193306 | s | from the four-digit rate 0.5162 and σ 0.0051: interval, at +σ, change, at −σ, change | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.9372, 1.9183, −0.0189, 1.9566, 0.0194 | **no** |
| `slide20.nudge_rounded_rows` | -0.0189, 0.0194 | s | the changes as differences of the four-decimal rows (1.9183 − 1.9372, 1.9566 − 1.9372) | computed: arithmetic on the brief's stated inputs | −0.0189, 0.0194 | yes |
| `slide20.nudge_sigma_005` | 1.76616, 2.145, -0.171073, 0.207769 | s | σ = 0.05 at 0.5162 | computed: arithmetic on the brief's stated inputs | 1.766, 2.145, −0.171, 0.208 | yes |
| `slide20.nudge_rate_02` | -0.12433, 0.130836 | s | rate 0.2, σ 0.0051 | computed: arithmetic on the brief's stated inputs | −0.124, 0.131 | yes |
| `ftc5.slopes` | -3.14384, -3.68155, -3.74562, -3.75287 | s² | (interval at rate + h − interval at rate) ÷ h, h = 0.1, 0.01, 0.001; then −1 ÷ rate² | computed: 1910 table (rate 10 097 ÷ 19 560) | −3.14, −3.68, −3.75, −3.75 | yes |
| `ftc5.sigma_interval` | 0.019125 | s | 3.75 × 0.0051 | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.019 | yes |
| `ftc6.product_rule` | 1.11803, 0.995185, 0.980898 | % | √(1.0² + 0.5²); rate's relative ±; 0.019 ÷ 1.937 | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.1, 1.0, 1.0 | yes |
| `ftc3.root_vs_n` | 50, 20, 10, 5, 1 | % | √n ÷ n | computed: arithmetic on the brief's stated inputs | 50, 20, 10, 5, 1 | yes |
| `ftc4.share_half` | 0.0818535, 0.574456, 0.0470213 |  | √67 ÷ 100; √0.33; product | computed: arithmetic on the brief's stated inputs | 0.0819, 0.574, 0.047 | yes |
| `ftc7.middle_terms` | 24, -24, -24, 24 |  | 2 × first × second | computed: arithmetic on the brief's stated inputs | 24, −24, −24, 24 | yes |
| `ftc10.two_counts` | 260, 16.1245, 14.2478 |  | 57 + 203; √260; √203 | computed: arithmetic on the brief's stated inputs | 260, 16.1, 14 | yes |
| `ftc2.mean100` | 70.6516, 70.6282, 68.2689 | % | Poisson(100) from 90 to 110; Gaussian(100, 10) from 89.5 to 110.5; from 90 to 110 | computed: arithmetic on the brief's stated inputs | 70.65, 70.63, 68.3 | yes |
| `slide11.shares` | 16.1506, 32.3011, 29.071, 15.5045, 6.97278 | % | Binomial(10, 1/6) for 0, 1, 2, 3, 4 or more doubles | computed: arithmetic on the brief's stated inputs | 16.2, 32.3, 29.1, 15.5, 7.0 | yes |
| `slide11.tallies30` | 4.84517, 9.69033, 8.7213, 4.65136, 2.09184 | students | 30 × share | computed: arithmetic on the brief's stated inputs | 4.8, 9.7, 8.7, 4.7, 2.1 | yes |
| `slide11.mean_and_scatter` | 1.66667, 1.17851, 1.29099, 0.912871 | doubles | 10 ÷ 6; √(10 × 1/6 × 5/6); √1.67; √(5/6) | computed: arithmetic on the brief's stated inputs | 1.67, 1.18, 1.29, 0.91 | yes |
| `slide11.room_totals` | 33.3333, 5.7735, 50, 7.07107, 66.6667, 8.16497, 100, 10 | doubles | room total and √total for 20, 30, 40, 60 students | computed: arithmetic on the brief's stated inputs | 33, 6, 50, 7, 67, 8, 100, 10 | yes |
| `slide11.room_totals_binomial_sd` | 5.27046, 6.45497, 7.45356, 9.12871 | doubles | binomial scatter of the room total: √(rolls × 1/6 × 5/6) | computed: arithmetic on the brief's stated inputs |  |  |
| `slide13.sqrt50` | 7.07107 |  | √50 | computed: arithmetic on the brief's stated inputs | 7.1 | yes |
| `slide32.sim_sum_spread` | 5.02843 |  | s of 2000 sums of N(0, 3) + N(0, 4), seed 2027 | computed: arithmetic on the brief's stated inputs | 4.93 | **no** |
| `slide32.max_abs_z` | 4.2274 |  | largest |z| of the 2 × 2000 stored draws | computed: arithmetic on the brief's stated inputs |  |  |
| `slide32.stored_spreads` | 3.03228, 4.00316, 5.02843, 1.01076, 1.00079, 1.4243, 79.8501, 79.0624, 112.52, 10.1076, 1.00079, 10.1597 |  | from the stored four-decimal draws: s of the first, the second and their sum for (3, 4), (1, 1), (79, 79), (10, 1) | computed: arithmetic on the brief's stated inputs |  |  |
| `slide38.spread_of_1000_means` | 80.6329, 38.8644, 19.1312, 17.1107, 7.89982 | km/s | 1000 means of N draws with replacement, N = 1, 4, 16, 20, 100, seed 2027 | computed: morley.csv | 79.5, 39.5, 19.6, 18.0, 7.9 | **no** |
| `slide38.first_draw_n4` | 890, 810, 840, 890 | km/s − 299 000 | the four values of the first draw at N = 4 (marked in the demo's upper panel) | computed: arithmetic on the brief's stated inputs |  |  |
| `slide38.means_range_n100` | 829.5, 878.8 | km/s − 299 000 | smallest and largest of the 1000 means of 100 draws (the demo's zoomed axis is x̄ ± 5 × 7.9) | computed: arithmetic on the brief's stated inputs |  |  |
| `slide39.hold` | 40, 68.4 | of 50, % | means of 20 draws ± s ÷ √20 that hold x̄: first 50 of 2000, and share of 2000 (seed 2027) | computed: morley.csv | 31, 68.6 | **no** |
| `slide39.per_set_1` | 40, 35, 35, 36, 33, 34, 30, 35, 32, 34, 34, 34, 34, 38, 35, 39, 37, 33, 33, 40, 35, 29, 34, 37, 29, 36, 33, 33, 40, 32, 42, 27, 30, 27, 32, 35, 40, 33, 31, 32 | of 50 | intervals mean ± s ÷ √20 that hold x̄, in each of the 40 sets of 50 (the 2000 means in order) | computed: morley.csv |  |  |
| `slide39.per_set_2` | 49, 48, 49, 49, 49, 47, 49, 45, 49, 47, 46, 49, 47, 48, 50, 48, 48, 47, 47, 48, 47, 49, 49, 49, 50, 49, 48, 48, 50, 49, 50, 45, 43, 48, 47, 50, 49, 49, 46, 49 | of 50 | the same with ± 2 s ÷ √20 | computed: morley.csv |  |  |
| `slide39.running_1` | 75, 344, 701, 1368 | intervals | ± 1: intervals that hold x̄ among the first 100, 500, 1000, 2000 | computed: morley.csv |  |  |
| `slide39.running_2` | 49, 97, 1923, 96.15 | intervals, % | ± 2: intervals that hold x̄ among the first 50, 100, 2000; the share of 2000 | computed: morley.csv |  |  |
| `slide39.set_ranges` | 27, 42, 43, 50 | of 50 | fewest and most intervals that hold x̄ in a set of 50: ± 1, then ± 2 | computed: morley.csv |  |  |
| `slide39.spread_of_2000_means` | 17.1762, 794, 903 | km/s | s of the 2000 means of 20 draws; the smallest and the largest mean | computed: morley.csv |  |  |
| `slide39.gauss_expected` | 34.1345, 47.725 | of 50 | 50 × the Gaussian share within ± 1 and ± 2 | computed: morley.csv |  |  |
| `slide42.shuffled_means` | 865.5, 872.5, 843, 827, 854, 866, 840, 856.5, 837, 862.5, 860, 848.5, 864.5, 847, 842 | km/s − 299 000 | the five block means of the first, second and third shuffled order (default_rng(2027).permutation(100)) | computed: arithmetic on the brief's stated inputs |  |  |
| `slide42.shuffled_scatter` | 18.1087, 13.1786, 9.44325 | km/s | s of the five block means in the first three shuffled orders | computed: arithmetic on the brief's stated inputs |  |  |
| `slide42.shuffled_1000` | 17.3996, 1 | km/s, of 1000 | 1000 shuffled orders: the root mean square of the scatter of the five block means; how many reach the scatter in the order measured, 34.37 | computed: arithmetic on the brief's stated inputs |  |  |
| `ref4.refractive_index` | 1.00027 |  | Ciddor's standard air at 0.55 µm scaled to the table's mean temperature: how many times slower light is in that air than in vacuum | computed: morley.csv |  |  |
| `ref4.values` | 734.5, 711.888, 700.458, 792.458 | km/s − 299 000 | 734.5 (the R packages); c ÷ 1.00026882; c − 80 (Michelson's step between air and vacuum) − 12 (his correction for the expansion of screw, scale and tape, which the file's values lack); c in vacuum | computed: morley.csv |  |  |
| `ref4.michelson_air` | 712.458, 0.56989 | km/s − 299 000, km/s | c − 80, Michelson's own step between air and vacuum; minus c ÷ 1.00026882 | https://www.gutenberg.org/cache/epub/11753/pg11753.txt |  |  |
| `ref4.slide_air` | 1.00027, 299712, 140.4, 17.7722, 9.11688 | , km/s, km/s, ,  | the slide's rounding: c ÷ 1.00027 to whole km/s; x̄ minus it; ÷ 7.9; ÷ 15.4 | computed: morley.csv |  |  |
| `ref4.offsets` | 117.9, 140.512, 151.942, 59.942 | km/s | x̄ minus each of the four | computed: morley.csv |  |  |
| `ref4.z_se` | 14.9221, 17.7839, 19.2306, 7.58658 |  | ÷ (s ÷ √100) = 7.90 | computed: morley.csv |  |  |
| `ref4.z_blocks` | 7.67001, 9.14103, 9.88462, 3.89954 |  | ÷ 15.37, the ± from the block means | computed: morley.csv |  |  |
| `root.one_roll` | 0.833333, -0.166667, 0.115741, 0.0231481, 0.138889, 0.138889 | doubles, doubles² | one roll counted as 1 or 0: distance of a double and of no double from the mean 1/6; 1/6 × (5/6)²; 5/6 × (1/6)²; their sum, the mean of the squares; 1/6 × 5/6 | computed: arithmetic on the brief's stated inputs |  |  |
| `root.ten_rolls` | 1.38889, 1.17851, 1.29099 | doubles², doubles, doubles | 10 × 0.1389; its root; √(10 ÷ 6) | computed: arithmetic on the brief's stated inputs |  |  |
| `root.moment` | 3.8715e-05, 0.999961, 3.87135e-05, 3.87135, 1.96757 |  | one moment of 100 000: chance 3.8715 ÷ 100 000; 1 − chance; chance × (1 − chance); × 100 000; its root | computed: arithmetic on the brief's stated inputs |  |  |
| `root.room_s` | 1.17851, 0.154746 | doubles | expected s of the counts of doubles of 30 students, and about how far it varies from room to room (÷ √(2 × 29)) | computed: arithmetic on the brief's stated inputs |  |  |
| `pairs.neighbours` | 12553.2, 6215.1, 18768.3, 136.998, 0.4954 | (km/s)², (km/s)², (km/s)², km/s,  | the 50 pairs of runs 1+2, 3+4, …: first² + second², 2 × first × second and (first + second)² of their deviations, added over the pairs ÷ 49; the scatter of the 50 sums; r of first and second | computed: morley.csv |  |  |
| `pairs.shuffled` | 12612.7, -138.204, 12474.4, 111.689, -0.0109579 | (km/s)², (km/s)², (km/s)², km/s,  | the same with the runs in the first stored shuffled order | computed: morley.csv |  |  |
| `pairs.shuffled_1000` | 111.778, 0 | km/s, of 1000 | the 1000 shuffled orders: root mean square of the scatter of the 50 sums; how many reach the neighbours' 137.0 | computed: morley.csv |  |  |
| `pairs.shuffled_spread` | 8.05434, 85.5055, 131.618, 113.645, 119.459 | km/s | the same 1000 numbers: their s, the smallest, the largest; the second and the third order | computed: morley.csv |  |  |
| `days.count` | 18, 1, 10 | days, runs, runs | days of measuring; fewest and most runs in a day | computed: morley.csv |  |  |
| `days.within_s` | 62.4738 | km/s | √(Σ (run − mean of its day)² ÷ (100 − 18)): the scatter within a day | computed: morley.csv |  |  |
| `days.names` | June 5, June 7, June 9, June 10, June 12, June 13, June 14, June 17, June 18, June 20, June 21, June 23, June 24, June 26, June 27, June 30, July 1, July 2 | 1879 | the days, in order | computed: morley.csv |  |  |
| `days.means` | 850, 898, 958, 955, 740, 940, 849, 831.25, 806.667, 856, 791, 892, 808, 865, 793.333, 852.5, 825, 857.5 | km/s − 299 000 | mean of each day | computed: morley.csv |  |  |
| `days.z` | -0.0384161, 1.63212, 3.77964, 2.32255, -3.11623, 4.43411, -0.1721, -0.957541, -1.79312, 0.182224, -3.10792, 1.41737, -1.58917, 0.285225, -2.3159, 0.00320134, -0.877167, 0.163268 |  | (mean of the day − 852.4) ÷ (62.47 ÷ √runs) | computed: morley.csv |  |  |
| `days.beyond_3` | 4, 10 | of 18 | days with |z| > 3; with |z| > 1 | computed: morley.csv |  |  |
| `parts.totals` | 5513, 1388, 4584, 1220 | particles, intervals | parts I and II; parts III and IV | https://zenodo.org/records/1430880/files/article.pdf (p. 702; p. 699 for the daily move) |  |  |
| `parts.per_interval` | 3.9719, 0.0534939, 3.75738, 0.0554961 | particles per interval | particles ÷ intervals; √particles ÷ intervals | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.diff` | 0.214525, 0.0770806, 2.78313 |  | difference; combined ±; z, unrounded | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.slide_arith` | 0.215, 0.0770876, 2.78859 |  | the slide's rounded steps | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.beyond` | 0.53838, 0.511026 | % | Gaussian share beyond |z| = 2.78 (unrounded) and beyond 2.8 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.other_pairings` | 0.778392, 0.942812 |  | z of the two other ways to pair the four parts | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.each` | 4.01389, 0.0711902, 3.91611, 0.0810595, 3.75475, 0.0770782, 3.7602, 0.0799681 | particles per interval | each part I to IV: its mean and √particles ÷ intervals | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `parts.weighted_back` | 3.87155 | particles per interval | the two means, each times its intervals, ÷ 2608: the mean of the whole table | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.dev_in_own_root` | 0.353498, -0.51612, -1.2268, -0.0137883, 1.02427, 0.70381, 1.15172, -0.131715, -3.42555, -0.427897, -0.413806, 0.005295 |  | (count − average of 100 000 sets) ÷ √count, 0 to 11 particles: how many of its own bars a count lies from the line | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.dev_in_expected_root` | 0.362076, -0.507019, -1.19006, -0.0137842, 1.0478, 0.716401, 1.19409, -0.130986, -2.78707, -0.411297, -0.389129, 0.00530202, -1.1312, 0.994095, 2.71396 |  | the same ÷ √(expected), 0 to 14 particles | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `rg.last_three` | 2, 1.77471, 0.276411 | intervals, intervals,  | 12 to 14 particles together: counted; expected (Poisson's expression); the chance of no interval with 12 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `slide26.file_against_curve` | 3.91152, -0.843661, -1.35497 |  | √15.3; the bins one width out, 12 and 10, in roots of the 15.3 expected | computed: arithmetic on the brief's stated inputs |  |  |
| `blocks.factor` | 1.94551, 15.14, 15.405, 1.83051 |  | 34.37 ÷ 17.67; χ² of the five block means about their mean (4 degrees of freedom), whose √(χ² ÷ 4) is the same number; 7.9 × 1.95; 32.4 ÷ 17.7 | https://pdg.lbl.gov/2024/reviews/rpp2024-rev-rpp-intro.pdf (section 5.2.2) |  |  |
| `compare.enlarged` | 1.48156, 1.47384 |  | z of the first 20 runs against the other 80 with both ± × 1.95: unrounded; from the slide's rounded numbers | computed: morley.csv |  |  |
| `compare.weighted` | 844.358, 6.89398 | km/s − 299 000, km/s | the weighted mean of the two, weights 1 ÷ σ², if their ± are taken as they stand | computed: morley.csv |  |  |
| `higgs2012.values` | 126, 0.4, 0.4, 125.3, 0.4, 0.5 | GeV | ATLAS: mass, statistical, systematic; CMS: the same | https://arxiv.org/abs/1207.7214 (Phys. Lett. B 716 (2012) 1-29) ; https://arxiv.org/abs/1207.7235 (Phys. Lett. B 716 (2012) 30) |  |  |
| `higgs2012.totals` | 0.565685, 0.640312 | GeV | √(0.4² + 0.4²); √(0.4² + 0.5²) | computed: arithmetic on the brief's stated inputs |  |  |
| `higgs2012.z` | 0.819288, 0.85703, 0.813953 |  | 0.7 ÷ √(σ₁² + σ₂²), unrounded; √(0.57² + 0.64²); 0.7 ÷ 0.86 | computed: arithmetic on the brief's stated inputs |  |  |
| `higgs2012.weights` | 3.125, 2.43902, 56.1644, 43.8356 | GeV⁻², % | 1 ÷ σ²; each ÷ their sum | computed: arithmetic on the brief's stated inputs |  |  |
| `higgs2012.combined` | 699.36, 5.56402, 125.693, 0.423941 | , , GeV, GeV | Σ weight × mass; Σ weight; the weighted mean; 1 ÷ √(Σ weight) | computed: arithmetic on the brief's stated inputs |  |  |
| `combine.equal_sigma` | 125.65, 0.4, 0.4 | GeV | CMS's σ set to ATLAS's 0.566: the weighted mean (the midpoint), its σ; 0.566 ÷ √2 | computed: arithmetic on the brief's stated inputs | 125.65, 0.40, 0.40 | yes |
| `combine.cms_sigma_2` | 125.948, 0.544331, 92.5926 | GeV, GeV, % | CMS's σ set to 2.0: the weighted mean, its σ, ATLAS's share of the weight | computed: arithmetic on the brief's stated inputs | 125.95, 0.54, 93 | yes |
| `combine.cms_sigma_02` | 125.378, 0.188562 | GeV | CMS's σ set to 0.2 (the slider's lower end): the weighted mean, its σ | computed: arithmetic on the brief's stated inputs | 125.38, 0.19 | yes |
| `sem.ex1` | 852.4, 79.0105, 7.90105, 78.6145 | km/s | mean, std(ddof=1), ÷ √size, std() | computed: morley.csv | 852.4, 79.01, 7.90, 78.61 | yes |
| `sem.ex2` | 909, 856, 845, 820.5, 831.5, 34.3719, 15.3716, 17.6673 | km/s | reshape(5, 20).mean(axis=1); std(ddof=1); ÷ √5; s ÷ √20 | computed: morley.csv | 909.0, 856.0, 845.0, 820.5, 831.5, 34.37, 15.37, 17.67 | yes |
| `sem.ex3_means` | 7.83755 | km/s | rng = default_rng(2027); draws = rng.choice(speed, size=(10_000, 100)); draws.mean(axis=1).std(ddof=1) | computed: morley.csv | 7.9 | yes |
| `sem.ex3_medians` | 8.04377 | km/s | np.median(draws, axis=1).std(ddof=1), the same draws | computed: morley.csv |  |  |
| `sem.ex4_table` | 3.87155, 1.92255, 1.96763 | particles | np.repeat(particles, intervals): mean, std(ddof=1), np.sqrt(mean) | computed: 1910 table (rate 10 097 ÷ 19 560) | 3.8715, 1.9225, 1.9676 | yes |
| `sem.ex4_poisson` | 3.86465, 1.94292, 493 | particles, particles, intervals | default_rng(2027).poisson(3.87, 2608): mean, std(ddof=1), intervals with 4 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `sem.ex5_nudge` | -0.0190888, 0.0194726, 0.0192904 | s | unrounded rate: nudge +σ, nudge −σ; rng = default_rng(2027); (1 / rng.normal(rate, sigma_rate, 100_000)).std() | computed: 1910 table (rate 10 097 ÷ 19 560) | −0.0191, 0.0195, 0.0193 | yes |
| `sem.ex5_sigma01_nudge` | -0.314377, 0.465444 | s | σ_rate = 0.1: nudges | computed: 1910 table (rate 10 097 ÷ 19 560) | −0.314, 0.465 | yes |
| `sem.ex5_sigma01_percentiles` | 1.62508, 2.40284, -0.312129, 0.465632 | s | np.percentile(1 / rng.normal(rate, 0.1, 100_000), [16, 84]) with the same rng, drawn after the σ = 0.0051 line; minus 1 ÷ rate | computed: 1910 table (rate 10 097 ÷ 19 560) | 1.625, 2.403, −0.312, 0.466 | yes |
| `sem.ex5_sigma01_percentiles_fresh_rng` | 1.62198, 2.39574 | s | the same with a fresh default_rng(2027) (not drawn after the first line) | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `sem.ex5_sigma01_seed_range` | 1.62195, 1.62717, 2.39162, 2.40245 | s | range of the two percentiles over seeds 0–19 | computed: 1910 table (rate 10 097 ÷ 19 560) |  |  |
| `sem.ex5_sigma01_std_range` | 0.451367, 0.462053 | s | range of std() of the simulated intervals over seeds 0–19 (why the page prints percentiles) | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.45, 0.46 | yes |
| `sem.ex5_sigma02_nonpositive` | 0.492526 | % | share of N(rate, 0.2) at or below zero | computed: 1910 table (rate 10 097 ÷ 19 560) | 0.5 | yes |
| `newcomb.rows` | 66 | rows | rows of newcomb.csv | computed: newcomb.csv | 66 | yes |
| `newcomb.extremes` | -44, 40 | coded | smallest, largest | computed: newcomb.csv | −44, 40 | yes |
| `newcomb.all` | 26.2121, 10.7453, 1.32266, -5.14712 | coded (ns − 24 800) | mean, s, s ÷ √66, z against 33.02 | computed: newcomb.csv | 26.21, 10.75, 1.32, −5.1 | yes |
| `newcomb.positive` | 64, 27.75, 5.08343, 0.635429, -8.29361 | coded | data[data > 0]: count, mean, s, s ÷ √64, z | computed: newcomb.csv | 64, 27.75, 5.08, 0.64, −8.3 | yes |
| `newcomb.boot_se` | 1.31707 | coded | std of 10 000 means of 66 draws with replacement, seed 2027 | computed: newcomb.csv | 1.32 | yes |
| `newcomb.first3` | 28, -44, 29, 4.33333 | coded | first three values of newcomb.csv and their mean | computed: newcomb.csv |  |  |
| `newcomb.ref` | 33.02 | coded | the 'true' value on the file's scale | https://vincentarelbundock.github.io/Rdatasets/doc/MASS/newcomb.html | 33.02 | yes |
| `newcomb.ref_time_and_vacuum_distance` | 24.833, 7444.75 | µs, m | 24.8 + 33.02 ÷ 1000; c × that time | computed: newcomb.csv |  |  |
| `newcomb.distance_7442` | 24.8238, 23.84, 24.8305, 30.4627, 299764 | µs, coded, µs, coded, km/s | d ÷ c; on the file's scale; × n (Michelson's 1 + 80 ÷ 299 864); on the scale; d ÷ Newcomb's mean time (speed, the optional exercise); the distance itself is UNVERIFIED | computed: newcomb.csv |  |  |
| `newcomb.distance_7443.73` | 24.8296, 29.6106, 24.8362, 36.2349, 299833 | µs, coded, µs, coded, km/s | d ÷ c; on the file's scale; × n (Michelson's 1 + 80 ÷ 299 864); on the scale; d ÷ Newcomb's mean time (speed, the optional exercise); the distance itself is UNVERIFIED | computed: newcomb.csv |  |  |
| `cern.higgs` | 125.09, 0.21, 0.11 | GeV | ATLAS + CMS 2015 combined, stat, syst | https://pdglive.lbl.gov/DataBlock.action?node=S126M ; https://arxiv.org/abs/1503.07589 | 125.09, 0.21, 0.11 | yes |
| `cern.pdg_average` | 125.13, 0.11 | GeV | PDG 'OUR AVERAGE', 2026 release, error includes scale factor 1.5 | https://pdglive.lbl.gov/DataBlock.action?node=S126M |  |  |
| `cern.higgs_total` | 0.0562, 0.237065 | GeV², GeV | 0.21² + 0.11²; its root | computed: arithmetic on the brief's stated inputs | 0.0562, 0.24 | yes |
| `slide50.four_times` | 0.105, 0.11, 0.152069 | GeV | 0.21 ÷ 2; 0.11; √(0.105² + 0.11²) | computed: arithmetic on the brief's stated inputs | 0.105, 0.11, 0.15 | yes |
| `quote.read` | It is better to be vaguely right than exactly wrong. | text | Carveth Read, Logic: Deductive and Inductive, ch. XXII § 2; first edition June 1898 (Grant Richards) | https://www.gutenberg.org/cache/epub/18440/pg18440.txt |  |  |
| `check.answers` | 30, 2, 10, -4, 95.45, 4, 0.2 |  | Check Yourself 1, 2, 3, 4, 6, 7 (rate, ±) | computed: arithmetic on the brief's stated inputs | 30, 2, 10, −4, 95.4, 4.00, 0.20 | yes |
| `check.q5` | 0.2, 0.632456, 1, 0.35 | mm | Check Yourself 5: 50.0 ± 0.8 (stat) ± 0.6 (syst) mm, 16 times the data: 0.8 ÷ √16; √(0.2² + 0.6²) (the answer); the total now; (0.8 + 0.6) ÷ 4 (a wrong option) | computed: arithmetic on the brief's stated inputs | 0.20, 0.63, 1.0, 0.35 | yes |

## Disagrees with the brief, as flagged by the script (generated)

- `slide26.top_density`: computed 0.0050499, brief 0.005049 (1 ÷ (79.0 × √(2π)))
- `slide26.one_width_slide_arith`: computed 15.372, brief 15.3 (25.2 × 0.61 as on the slide)
- `air.c_over_n_range`: computed 299711, 299712, brief 299705, 299712 (c ÷ n for the largest and smallest n − 1 above)
- `air.c_over_n_brief_range`: computed 299706, 299712, brief 299705, 299712 (c ÷ 1.00029, c ÷ 1.00027 (the brief's range of n − 1))
- `rg.sq_dev_rows`: computed 854.345, 1673.84, 1341.46, 398.744, 8.78452, 519.593, 1236.83, 1360.46, 767.003, 710.141, 375.585, 203.262, 0, 83.3295, 102.587, brief 854.4, 1673.9, 1341.5, 398.8, 8.8, 519.5, 1236.8, 1360.4, 767.0, 710.1, 375.6, 203.3, 0, 83.3, 102.6 (intervals × (n − 3.8715)², row by row)
- `slide20.nudge_4digit`: computed 1.93723, 1.91828, -0.0189524, 1.95656, 0.0193306, brief 1.9372, 1.9183, −0.0189, 1.9566, 0.0194 (from the four-digit rate 0.5162 and σ 0.0051: interval, at +σ, change, at −σ, change)
- `slide32.sim_sum_spread`: computed 5.02843, brief 4.93 (s of 2000 sums of N(0, 3) + N(0, 4), seed 2027)
- `slide38.spread_of_1000_means`: computed 80.6329, 38.8644, 19.1312, 17.1107, 7.89982, brief 79.5, 39.5, 19.6, 18.0, 7.9 (1000 means of N draws with replacement, N = 1, 4, 16, 20, 100, seed 2027)
- `slide39.hold`: computed 40, 68.4, brief 31, 68.6 (means of 20 draws ± s ÷ √20 that hold x̄: first 50 of 2000, and share of 2000 (seed 2027))
